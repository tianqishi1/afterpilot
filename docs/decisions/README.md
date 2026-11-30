# 决策沉淀（ADR）

**变更前检索本目录**（按关键词 grep 相关 ADR），不要全量加载；历史在 git，按需搜索。
新决策：复制 [TEMPLATE.md](TEMPLATE.md) 为 `ADR-NNN-短标题.md`，并登记下表。

| 编号 | 决策 | 状态 |
|---|---|---|
| ADR-001 | MVP 用 DB 租约队列，不引入 Redis | 已采纳 |
| ADR-002 | 管理台零构建（vanilla JS），不上 React/Vite | 已采纳 |
| ADR-003 | 检索基线 = BM25（CJK char-bigram），pgvector 为演进项 | 已采纳 |
| ADR-004 | Trace = DB spans（OTel 形状），Langfuse/collector 为导出适配器 | 已采纳 |
| ADR-005 | 同步核心 + 线程池 worker，不上 async | 已采纳 |
| ADR-006 | mock provider 是离线测试替身，不是"假 Agent" | 已采纳 |
| ADR-008 | 演示替身元意图契约 + 审批去重 + 评测隔离库 | 已采纳 |
| ADR-007 | 资金硬规则放在写工具边界（policy engine），不放在 prompt | 已采纳 |
| ADR-009 | 交叉审核门禁 + judge 跨族默认 | 已采纳 |
