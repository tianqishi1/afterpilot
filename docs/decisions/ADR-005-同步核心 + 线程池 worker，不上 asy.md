# ADR-005: 同步核心 + 线程池 worker，不上 async

- 状态: 已采纳

- 理由：售后链路 IO 次数少（<=6 步）、并发低；同步代码的 checkpoint/幂等推理更简单、测试更确定。

  FastAPI sync endpoint 走 threadpool，worker 多线程 + DB 租约。

- 演进：高并发时迁 async + 连接池，loop 接口不变。
