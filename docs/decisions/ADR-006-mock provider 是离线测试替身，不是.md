# ADR-006: mock provider 是离线测试替身，不是"假 Agent"

- 状态: 已采纳

- loop/工具/策略/审批/checkpoint/评测在 mock 与 openai provider 下完全同构；mock 只替换"模型决策"。
- 用途：无 API key 也能完整运行/演示/跑评测与 chaos；接真实模型只改 MODEL_PROVIDER=openai。
- 纪律：对外指标报告必须标注 provider；mock 指标只代表流程正确性，不代表模型质量。
