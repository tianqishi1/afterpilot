"""Demo-surface regressions: mock meta-intents, delivered wording, approval dedupe."""
from packages.core.llm import MockProvider
from packages.core import tickets
from packages.core.loop import AgentLoop
from packages.core.db import session_scope
from packages.core.models import AgentRun, Approval


def _ctx(msg, obs=None, ttype="logistics"):
    return {"ticket": {"type": ttype, "slots": {}, "customer_id": "c1"},
            "messages": [{"role": "user", "content": msg}],
            "observations": obs or [], "policy": {}, "persona": "", "step": 2,
            "allowed_tools": ["order.query", "logistics.track"]}


def test_switch_order_lists_orders():
    obs = [{"tool": "order.query", "result": {"orders": [
                {"id": "o1001", "status": "delivered"}, {"id": "o1002", "status": "shipped"}]}},
           {"tool": "logistics.track", "result": {"order_id": "o1001", "status": "delivered",
                                                  "last_event": "已签收", "eta_days": 0, "stuck": False}}]
    d, _ = MockProvider().decide(_ctx("换一个订单", obs), ["order.query", "logistics.track"])
    assert d.action == "reply" and "o1002" in d.text


def test_dissatisfied_escalates():
    d, _ = MockProvider().decide(_ctx("[用户负反馈] 请重新处理该工单"), [])
    assert d.action == "escalate" and d.reason == "user_dissatisfied"


def test_delivered_wording():
    obs = [{"tool": "order.query", "result": {"id": "o1001"}},
           {"tool": "logistics.track", "result": {"order_id": "o1001", "status": "delivered",
                                                  "last_event": "已签收，签收人：本人", "eta_days": 0, "stuck": False}}]
    d, _ = MockProvider().decide(_ctx("物流查询", obs), ["order.query", "logistics.track"])
    assert d.action == "reply" and "已签收" in d.text and "预计" not in d.text


def test_same_payload_approval_superseded():
    t = tickets.create_ticket("c1", "o1004 我要退货")
    tid = t["id"] if isinstance(t, dict) else t
    with session_scope() as s:
        for rid in ("run1", "run2"):
            s.add(AgentRun(id=rid, ticket_id=tid, trace_id="tr-" + rid, spec="after_sales",
                           prompt_version="v1", model="mock"))
    from packages.core.statemachine import transition
    transition(tid, "TRIAGED")
    transition(tid, "HANDLING")
    loop = AgentLoop()
    payload = {"tool": "refund.create", "args": {"order_id": "o1004", "amount": 5999.0},
               "reasons": ["amount_threshold"]}
    loop._wait_approval(tid, "run1", dict(payload))
    transition(tid, "HANDLING")  # simulate reopen before re-decision
    loop._wait_approval(tid, "run2", dict(payload))
    with session_scope() as s:
        rows = s.query(Approval).filter(Approval.ticket_id == tid).all()
        statuses = sorted(r.status for r in rows)
    assert statuses == ["pending", "superseded"]
