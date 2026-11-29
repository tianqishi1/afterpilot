# Roadmap

定位：电商售后 B2B——ROI 可直接算（每单人工成本 × 自动化率），成本账本天然支持按结果计费。
版本遵循 SemVer；每个里程碑附测试 + 评测门禁 + [CHANGELOG](CHANGELOG.md) + GitHub Release。

## v0.2.0（商业化前置）

- [ ] 真实平台适配器：淘宝/抖店/拼多多**官方 API**（先沙箱后生产；禁止 RPA 绕过平台协议）
- [ ] 种子商家试点工具包：1-2 家中小商家接入手册 + 试点期人工兜底 SOP
- [ ] KB 检索升级可选混合召回（BM25 基线不动，ADR 记录取舍）

## v0.3.0

- [ ] 按有效解决核算的计费导出（对账口径与商家确认）
- [ ] 多店铺租户隔离加固与 PG 生产强化
- [ ] 评测基线月度刷新 + judge 校准漂移检查

## 已完成

- [x] v0.1.0：确定性状态机 + MCP 工具、资金硬规则 + 审批 + 幂等、chaos 不双退款、三层评测门禁、κ>=0.7 judge 校准、trace/成本账本、零构建控制台、shadow/canary/回滚演练、AI-native 边界系统（AGENTS.md + 7 ADR）、需求规格模板与 badcase 回流入口

反馈与 badcase：[docs/badcases/](docs/badcases/)；决策记录：[docs/decisions/](docs/decisions/)；需求入口：[docs/specs/](docs/specs/)。
