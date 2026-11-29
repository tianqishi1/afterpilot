# ADR-002: 管理台零构建（vanilla JS），不上 React/Vite

- 状态: 已采纳

- 理由：控制台是运维界面而非消费级产品；零构建 = 无 node 供应链/构建故障面，compose 镜像更小。
- 演进：如需组件化再迁 React，API 契约不变。
