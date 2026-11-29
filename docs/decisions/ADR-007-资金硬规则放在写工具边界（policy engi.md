# ADR-007: 资金硬规则放在写工具边界（policy engine），不放在 prompt

- 状态: 已采纳

- 模型输出（含被注入后的输出）永远无法绕过：allowlist -> schema -> intent log -> policy -> 幂等执行。
- 超阈值/超政策 => NeedsApproval => 人工审批；审批凭 payload_hash 绑定，改参数即失效。
- 超时但可能已执行 => query-before-retry；仍未知 => intent=unknown => 转人工，禁止盲重试。
