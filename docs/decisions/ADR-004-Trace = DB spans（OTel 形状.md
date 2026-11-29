# ADR-004: Trace = DB spans（OTel 形状），Langfuse/collector 为导出适配器

- 状态: 已采纳

- 理由：trace 必须与工单/审计同库可 join（"任一 trace 可还原决策现场"）；self-host Langfuse 需

  clickhouse+minio 等重依赖，MVP 不背。spans 表字段对齐 OTel span，导出器是纯增量。

- 演进：OTel SDK + Langfuse exporter；/metrics 已为 Prometheus 文本格式，Grafana 看板已 provision。
