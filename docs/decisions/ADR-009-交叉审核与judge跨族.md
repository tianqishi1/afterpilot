# ADR-009: 交叉审核门禁 + judge 跨族默认

- 状态: 已采纳
- 日期: 2026-11-30

## 背景
原 judge 默认 qwen-plus 与 main 同族甚至同模型；方案阶段无跨 agent 审核；评测与代码同作者。

## 决策
1. judge 默认跨族：dash 端点主模型 qwen 系 → judge 默认 deepseek-v3（DashScope 兼容模式托管）；
   可选 JUDGE_BASE_URL/JUDGE_API_KEY 换独立端点；judge 输出记录 judge_model 与同族标记。
2. 合并前门禁链：G0/G1 方案交叉审核（spec-only，≥2 独立族）→ G2 实现自测 → G3 独立 diff 评审
   → G4 评测（用例作者独立 + holdout 密封）→ G5 CI + 风险分层人审 → G6 灰度/护栏。
   编排载体可以是 agent-base 自编排或外部 agent（codex exec / qoder CLI，经 eval-pipeline CLIAdapter）。
3. 同族 judge 无 κ≥0.7 人工校准证据不得作为 CI 信任依据。

## 理由
角色分离不够，必须模型族分离 + 工件级交接切断共享盲区；judge 是裁判不是第二个作者。

## 演进 / 失效条件
MODEL_JUDGE 显式指定同族模型时必须在 PR 描述附校准证据；checklist/族矩阵变更 = L2。
