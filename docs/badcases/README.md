# docs/badcases — 人工纠正回流（常态化入口）

每一次真实人工纠正（用户 / 试点 / 评审）→ 候选评测用例 → 人工审 → 并入评测集 → CI 门禁。
纠正不是口头承诺，而是可执行的回归边界——这是 agent 时代的需求管理形态。

## 流程

1. **记录**：复制 [TEMPLATE.md](TEMPLATE.md) → `YYYY-MM-DD-简短标题.md`，填输入 / 实际 / 期望 / 归因。
2. **审核**：人确认期望行为正确（judge 校准种子 human_labels 不得 AI 代填）。
3. **并入**：转成对应套件的评测 / 测试用例，先跑确认失败，修复后通过，门禁全绿。
4. **沉淀**：涉及架构决策 → `docs/decisions/` 新 ADR；事故 → postmortem。

## 本仓库回归入口

已有闭环：`packages/evals/datasets/` + `docs/human_labels.yaml`（judge 校准种子，AI 不得代填）+ 控制台闭环页。本目录是统一登记入口；审核后并入对应套件并跑 `python scripts/run_evals.py --suites unit scenario redteam --gate --baseline deploy/eval_baseline.json`。
