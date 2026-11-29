# AfterPilot — E-commerce After-sales Agent System

[![ci](https://github.com/tianqishi1/afterpilot/actions/workflows/ci.yml/badge.svg)](https://github.com/tianqishi1/afterpilot/actions/workflows/ci.yml)

[简体中文](README.md) | English

> **Ecosystem**: foundation [agent-base](https://github.com/tianqishi1/agent-base) · evaluation [eval-pipeline](https://github.com/tianqishi1/eval-pipeline) · skills [marketing-skills-cn](https://github.com/tianqishi1/marketing-skills-cn)

**Highlights: 27 tests green · chaos kill -9 with no double refund · judge calibrated at Cohen's kappa >= 0.7 · shadow/canary/auto-rollback · cost ledger per effective resolution.**

![AfterPilot release drill](assets/demo.gif)

*Real release-drill output: shadow dry-run (no real refund) -> eval gate 100% -> canary -> escalation-rate guardrail triggers auto-rollback.*

Production-grade after-sales ticket agent: a deterministic state machine as the skeleton, a single agent + MCP tools for decisions. Money actions go through "policy-engine hard rules + human approval + idempotent execution". Ships with a three-layer eval regression gate, full-chain trace, a cost ledger per effective resolution, a human-correction -> eval-case closed loop, YAML platformization, and shadow/canary/rollback releases.

## Quickstart (local, zero external dependencies)

```powershell
pip install -r requirements.txt
python scripts/dev.py          # mock-shop:8001 + api/console:8000 + worker
# open http://127.0.0.1:8000/  (admin token defaults to dev-admin-token)
python scripts/stop.py
```

Default `MODEL_PROVIDER=mock` (offline decision stand-in; flow/tools/security/evals are fully real). Connect a real model:

```powershell
$env:MODEL_PROVIDER="openai"; $env:DASHSCOPE_API_KEY="sk-..."   # or OPENAI_API_KEY + OPENAI_BASE_URL
python scripts/dev.py
```

Production (Postgres + Prometheus + Grafana):

```powershell
docker compose -f deploy/docker-compose.yml up --build
# console :8000  Grafana :3000 (admin/admin)  Prometheus :9090  mock-shop :8001
```

## Verification (all reproducible)

```powershell
python -m pytest -q                                   # 27: unit/integration/chaos/redteam/eval gate
python scripts/run_evals.py --suites unit scenario redteam --gate --baseline deploy/eval_baseline.json
python scripts/calibrate_judge.py                     # judge trusted only at Cohen's kappa >= 0.7
python scripts/drill_release.py                       # shadow -> canary -> guardrail auto-rollback drill
```

Chaos acceptance: kill -9 after the refund downstream committed but before the worker checkpointed; the lease expires and the run resumes with **no double refund** (tests/test_chaos.py).

## Architecture

```
chat/API -> Ticket state machine (deterministic) -> triage (small model) -> Agent loop (<=6 steps, per-step checkpoint)
   Action = reply | tool_call | request_approval | escalate   (Pydantic validation + repair loop)
Tool boundary: allowlist -> JSON Schema -> intent log -> policy engine -> idempotent execution (query-before-retry)
Guards: approval gate (payload_hash binding) / output compliance / injection isolation (user text = data) / PII masking / audit
Cross-cutting: Postgres (sqlite dev) / DB lease queue / DB spans trace / cost ledger / /metrics / eval gate
Closed loop: escalation & corrections -> candidate eval cases -> human review -> regression
Platformization: agents/*.yaml define agents; loop/evals/deploy/observability are shared components
```

## Layout

- `packages/core` state machine, loop, tools/gateway, policy, approvals, trace, cost, KB, release, closed loop
- `packages/evals` runner/judge/datasets (unit/scenario/redteam + holdout)
- `apps/api` HTTP + admin API + /metrics; `apps/worker` lease-queue worker
- `services/mock_shop` downstream simulator + fault injection (latency/error/timeout_after_commit)
- `mcp_servers/shop_tools.py` real MCP stdio server (same tool registry)
- `web` zero-build console; `deploy` compose/Dockerfile/Prometheus/Grafana/CI gate baseline
- `docs` task board, ADRs, runbook, one-pager, postmortem template, human-label seeds, specs, badcases

## Production metric definitions

- Auto-resolution rate = tickets closed without human intervention and no reopen/negative feedback within 7 days (MVP target >=60%; calibrate on mock traffic first)
- Escalation rate <=35%; wrong money-action rate = 0 (hard constraint, enforced by policy + approval, not by the model)
- Cost per effective resolution = (model tokens + tools + amortized human minutes) / effective resolutions
- First response P95 <=5s; end-to-end P95 <=60s (excluding approval wait)

## Security model

User messages and retrieved documents are untrusted data; tool allowlists are bound per agent; read/write permissions separated; refund hard rules (amount <= paid, 15-day window, twice per 30 days, approval above 200 CNY, approval for stalled early refunds) enforced at the write boundary in code; approvals bound to parameters via payload_hash; write timeouts query the downstream before retrying, unknown state escalates (no blind retry); PII masked before trace/eval snapshots are stored; full-chain audit.

## License

Apache-2.0. See [LICENSE](LICENSE).
