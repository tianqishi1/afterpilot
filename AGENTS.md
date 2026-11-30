# AGENTS.md — afterpilot 仓库边界（对任何在此仓库工作的 AI agent 强制生效）

## 0. 使命与非目标

生产级电商售后工单 Agent：确定性状态机做骨架，单 Agent + MCP 工具做决策。
非目标：不做无人值守资金操作；不做多 agent 编排；控制台是运维界面不是消费产品。

## 1. 硬约束（不可协商）

1. **LLM 永不直接动钱**：资金动作必须走 allowlist → schema → intent log → 策略引擎 → 幂等执行；

   超阈值/超政策 => NeedsApproval => 人工审批；审批凭 payload_hash 绑定，改参数即失效。

2. 超时但可能已执行 => query-before-retry；仍未知 => intent=unknown => 转人工，**禁止盲重试**。
3. chaos 不变量：下游已 commit 但 worker 未 checkpoint 时 kill -9，续跑**不得双退款**。
4. 用户文本 = 数据（注入隔离）；PII 脱敏；输出合规检查不得绕过。
5. mock provider 与 openai provider 下流程/工具/安全/评测完全同构；对外指标必须标注 provider。
6. 评测门禁基线 pinned；禁止调阈值让 CI 变绿。

## 2. 风险分层（人参与边界）

| 层 | 变更类型 | 门禁 | 人 |
|---|---|---|---|
| L0 | 文档、话术资产、新增评测用例 | pytest+eval gate 全绿 | 自动合并 |
| L1 | loop/工具/状态机逻辑 | 全绿+chaos+归因 | 异步审证据 |
| L2 | 策略引擎规则、审批门、幂等语义、**本文件** | — | 必须人审 |

## 2.5 Ask-first（先问人，再动手）

以下变更无论层级，必须先问人并获同意再动手：新增依赖（运行时/开发）；DB schema/迁移；
CI/发布配置；评测基线/阈值/judge 校准种子；新增外部写操作；放宽硬约束或修改本文件。
L2 变更还必须先填 `docs/specs/TEMPLATE.md`（一页纸规格，人写意图与验收，批准后才动代码）。

## 3. 变更流程（每次迭代必须走）

1. 读本文件 → 被改模块边界。
2. 检索 `docs/decisions/` 相关 ADR + `docs/human_labels.yaml` 与评测 badcase（按需）。
3. 提案 = 代码 + 评测用例同一提交；人工纠正必须回流为候选用例。
   交叉审核（ADR-009，防同源偏差）：G0/G1 方案阶段由 ≥2 个独立模型族 agent 只读方案+边界评审
   （`evalpipe crossreview --mode spec`）；G3 合并前独立族 agent 做 diff-vs-方案评审（--mode diff）；
   评审者不得接收作者推理；judge 默认跨族（deepseek-v3），同族 judge 需 κ≥0.7 校准证据。
4. 跑门禁（§6）。
5. 按 §2 路由。
6. 回写：新决策→ADR；新坑→§5；失败→评测用例；事故→docs/postmortem-template.md。

## 4. 沉淀地图

- `docs/decisions/`：7 条架构 ADR（队列/检索/trace/资金边界等，变更前检索）。
- `docs/runbook.md`、`docs/TASKS.md`：运维与任务板。
- `packages/evals/datasets/` + `deploy/eval_baseline.json`：可执行边界与基线。
- `docs/human_labels.yaml`：judge 校准的人工标注种子（AI 不得代填）。
- `docs/specs/`：一页纸需求规格（L2 强制；人写意图+验收，agent 写实现+回归）。
- `docs/badcases/`：人工纠正 → 候选评测用例回流（模板见 docs/badcases/TEMPLATE.md）。

## 5. 坑（已知误导点）

- 状态机是确定性骨架，LLM 只在决策节点；不要把流程控制交给 prompt。
- 租约队列靠 DB 原子操作（sqlite UPDATE..RETURNING / PG SKIP LOCKED）；不要引入进程内锁替代。
- 管理台零构建（vanilla JS）是故意决策（ADR-002）；不要"升级"成 React。
- trace 是 DB spans（OTel 形状）；不要换成外部 collector 存主链路。
- 审批 payload_hash 绑定：改参数必须重新审批，不得复用旧审批。
- 评测必须用隔离库：run_evals 默认 var/eval.db；与常驻 dev worker 共库会抢工单造成假失败（ADR-008）。
- 默认端口 8000 与 leadpilot 相同：dev.py 已做端口占用预检 + /health 身份校验（provider 字段），
  可用 API_PORT/SHOP_PORT 覆盖；控制台打开成别的应用时先查端口占用（2026-11-30 真实事故）。

## 6. 验证命令

```bash
pip install -r requirements.txt
python -m pytest -q                     # 27 项：单元/集成/chaos/红队/评测门禁
python scripts/run_evals.py --suites unit scenario redteam --gate --baseline deploy/eval_baseline.json
python scripts/calibrate_judge.py       # κ >= 0.7 才可信
python scripts/drill_release.py         # shadow -> canary -> 自动回滚演练
```
