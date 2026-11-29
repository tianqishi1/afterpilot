# ADR-001: MVP 用 DB 租约队列，不引入 Redis

- 状态: 已采纳

- 背景：方案原稿写 Redis 做队列/缓存/限流。
- 决策：MVP 队列 = jobs 表 + 租约（sqlite 原子 UPDATE..RETURNING；postgres FOR UPDATE SKIP LOCKED）。

  租约过期自动回收 => 崩溃安全（chaos 测试验证）。缓存/限流 MVP 用进程内实现。

- 理由：少一个外部依赖 = 少一类生产故障面；单机吞吐足够（售后工单 QPS 低）。
- 演进：多 worker 跨机扩容时换 Redis Stream / SQS，queue.py 接口不变。
