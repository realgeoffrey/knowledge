# [OpenTelemetry](https://opentelemetry.io)

## 目录
1. [OpenTelemetry](#opentelemetry-1)

---
### OpenTelemetry
>参考：[OpenTelemetry 官方中文文档](https://opentelemetry.io/zh/docs/)、[追踪中的核心概念](https://opentelemetry.io/docs/concepts/signals/traces/)。

1. **OpenTelemetry（OTel）管哪段？**

    应用和基础设施产生的运行数据叫遥测（telemetry）。靠这些数据判断系统内部发生了什么，就是可观测性（observability）。常看三类信号，追踪（traces）、指标（metrics）和日志（logs）。

    OTel 提供与厂商无关的标准、API、SDK 和 Collector，负责生成、采集、处理和导出数据。应用可直接导出，也能先交给 Collector。OTLP 是传输协议之一。数据存储、查询和展示交给后端，如 Prometheus 存指标、Jaeger 存追踪。

    ![OpenTelemetry范畴](./images/1.png)

    - [opentelemetry-specification](https://github.com/open-telemetry/opentelemetry-specification) 规定数据模型和采集、处理、导出方式。
    - [opentelemetry-proto](https://github.com/open-telemetry/opentelemetry-proto) 用 [Protocol Buffers](https://github.com/protocolbuffers/protobuf) 定义 OTLP 消息和服务接口。
2. **拿一次提交订单讲**

    提交一次订单，客户端可能因超时发了两次请求。查每次请求经过哪些服务，看 trace。查库存、写订单各算一步，每一步可以记成一个 span。要把两次请求跟同一笔订单对上，还要看业务单号。

    | 想知道什么 | 看哪里 |
    | --- | --- |
    | 属于同一条链路吗？ | 同一 trace 的一个或多个 span 共用 Trace ID。Span ID 标识当前操作，Parent ID 指向父 span，根 span 没有父级 |
    | 哪两步并行？ | 对照时间轴，看哪些 span 有重叠。父 span 也可能包含子 span 的耗时，不能把所有耗时直接相加 |
    | 谁产生的数据？ | resource 标识实体，如 `service.name` 指服务名。一个资源可关联多个 span、指标和日志 |
    | 做了什么？ | span 有名字、起止时间，可带属性和事件。attribute 是键值对，如 `http.request.method=GET`，方便索引和检索 |
    | 哪一刻发生了什么？ | span event 直接记在所属 span 上，有名称、时间戳和可选属性。日志能单独记，也可带 Trace ID、Span ID 关联具体操作 |
    | 跨服务怎么接上？ | context 传当前 span、baggage 等。e.g. 用 W3C Trace Context 时，发送方把追踪上下文写进 HTTP 请求头 `traceparent`，接收方提取后创建子 span |
    | 要捎带业务信息吗？ | baggage 可跨服务传键值对。要在后端搜到还得在埋点里显式记成属性，别传凭据等敏感信息 |

    **指标看整体**。机器看 CPU、内存、磁盘、网络，RPC 看延迟和错误率，业务看用户数、访问数、订单数。Prometheus 采集、监控、告警，Grafana 展示，Jaeger 和 Zipkin 查分布式追踪，Sentry 监控实时错误。

    **采样省上报和存储**。每秒 1000 条新链路，各按 1/1000 概率采样，长期平均每秒选 1 条，单秒内可能多也可能少。
3. **APM（Application Performance Monitoring，应用性能监控）怎么排查下单变慢？**

    1. 看指标，确认从什么时候开始变慢，影响了哪些接口。
    2. 找同一时段的慢请求，对比正常链路。是查库存多等了 2 秒，还是写订单慢？
    3. 如果慢在库存服务，用 Trace ID 找对应日志，看是连接池排队、慢查询还是调用重试。
    4. 修复后用相近的流量复测，对照延迟和错误率，再决定要不要调整告警。
