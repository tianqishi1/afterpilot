# ADR-003: 检索基线 = BM25（CJK char-bigram），pgvector 为演进项

- 状态: 已采纳

- 理由：政策 KB 规模小（数十文档），BM25 可解释、零依赖、评测可复现；向量检索收益需评测证明后再加。
- 契约：kb.search 返回 {slug, version, snippet, score}，换实现不改工具接口。compose 已用 pgvector 镜像预留。
