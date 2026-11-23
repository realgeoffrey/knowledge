# 概念速通（邪修）

## 目录
1. [Spring Boot邪修](#spring-boot邪修)

    1. [Spring Boot](#spring-boot)
    1. [分布式事务](#分布式事务)
    1. [幂等](#幂等)
    1. [幂等键](#幂等键)
    1. [Spring Cloud](#spring-cloud)
    1. [Spring 动态代理](#spring-动态代理)
    1. [序列化](#序列化)
    1. [用 IDEA 从数据表生成代码](#用-idea-从数据表生成代码)
    1. [Spring](#spring)
    1. [线程池 ThreadPool](#线程池-threadpool)
    1. [Redis](#redis)
    1. [多线程](#多线程)
    1. [MyBatis](#mybatis)
    1. [java岗位学习](#java岗位学习)
1. [微服务](#微服务)
1. [消息队列](#消息队列)

    1. [RabbitMQ](#rabbitmq)
    1. [Kafka](#kafka)
    1. [RocketMQ](#rocketmq)


---

## Spring Boot邪修

>1. 学东西不要钻牛角尖。先用起来。
>2. 学以致用。以公司的用人标准进行学习，拿实际项目练手。
>3. 用为主，理解为辅。要把技术抽象出来理解

### Spring Boot

**Starter 引入依赖，自动配置按条件注册 Bean。** 连接数据库通常要引入 JDBC Starter 和驱动，再配置连接地址、用户名和密码。

1. 启动时，两个 Map 各存什么？

    - `@SpringBootApplication` 组合了 `@SpringBootConfiguration`、`@ComponentScan` 和 `@EnableAutoConfiguration`，默认扫描启动类所在包及其子包。
    - `beanDefinitionMap` 存 **Bean 定义**。带 `@Service` 的 `UserService` 默认注册为 `userService`，对应的 `BeanDefinition` 记录类、作用域、是否懒加载等。
    - `singletonObjects` 存**初始化后的单例**，如 `userService → 实例或代理`。非懒加载单例通常在启动时完成创建、注入和初始化，原定义仍保留。
    - `getBean("userService")` 按名称查找。`getBean(UserService.class)` 按类型查找，需能确定唯一候选。
2. 三层各管什么？

    - **Controller**（`@RestController`）接收 HTTP 请求、校验参数、组装响应。
    - **Service**（`@Service`）处理业务，常用 `@Transactional` 划定事务边界。
    - **Mapper / DAO** 读写数据库，如 MyBatis 的 `@Mapper` 接口、Spring Data JPA 的 Repository 接口。
3. 一次请求的路径

    以 Spring MVC 查询用户为例，客户端 → Nginx（可选）→ `DispatcherServlet` → Controller → Service → Mapper → 数据库。

    返回时，可将 Entity 转为 DTO / VO，再用 Jackson 序列化为 JSON。比如只返回 ID 和昵称，避免泄露密码哈希。
4. 其他速通点

    - **IoC** 把对象交给容器创建和管理。**DI** 是实现方式之一，如通过构造器向 Service 注入 Mapper。
    - **AOP** 将事务、日志等逻辑与业务分离。Spring Boot 默认用 CGLIB 代理。有接口时，可设 `spring.aop.proxy-target-class=false` 改用 JDK 动态代理。见 [Spring 动态代理](#spring-动态代理)。
    - **自动配置** Spring Boot 3 从 `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` 读取候选类。`@ConditionalOnClass` 检查类是否存在，`@ConditionalOnMissingBean` 检查是否缺少对应的 Bean。
    - **作用域** 默认为 singleton，同一容器内每个 Bean 定义对应一个实例。prototype 每次获取都新建实例。Web 环境还有 request 和 session。
    - **常用注解** `@Value` / `@ConfigurationProperties` 读配置，`@RequestMapping` 系列映射请求，`@RequestBody` / `@ResponseBody` 处理请求体和响应体。`@ControllerAdvice` 配合 `@ExceptionHandler` 统一处理异常。
    - **配置优先级**（从高到低）命令行参数 > JVM 系统属性（`-D`）> 环境变量 > `application-{profile}.yml` > `application.yml`。假设两个文件在同一目录，且对应的 profile 已激活。

### 分布式事务

1. 什么时候需要？

    - **先看能否用本地事务。** 若下单和扣库存共用一个数据库事务，通常用 Spring 的 `@Transactional` 就够了。
    - 若两个服务各自提交，回滚订单也无法自动恢复已扣库存，需要协调提交或补偿。
2. 方案速览

    | 对比项 | 2PC | 3PC | TCC | 事务消息（RocketMQ） |
    | --- | --- | --- | --- | --- |
    | 协调目标 | 原子提交 | 在特定条件下减少阻塞 | 统一确认或释放预占资源 | 按本地事务结果决定是否投递 |
    | 主要代价 | 可能长时间持锁 | 多一轮通信，依赖网络条件 | 需实现三个业务动作 | 需支持回查，消费可能延迟或重复 |
    | 典型场景 | 支持 XA 的跨库写入 | 工程中少见 | 冻结资金、预占库存 | 下单成功后异步发通知 |
3. 2PC（两阶段提交）

    - **Prepare** 写入后，协调者询问各方能否提交。投赞成票的参与者记录可恢复的准备状态，持锁等待决定。
    - **Commit / Rollback** 全票赞成才能提交。有人反对就回滚，超时未收齐票也可回滚。协调者记录决定并通知各方。
    - **阻塞在哪？** 投赞成票后，参与者不能自行回滚。若联系不上协调者，也查不到最终决定，就可能一直持锁。
4. 3PC（三阶段提交）

    - **CanCommit**（询问能否提交）→ **PreCommit**（预提交）→ **DoCommit**（正式提交）。
    - 在网络延迟有界、无分区等条件下，预提交配合超时和恢复协议可减少阻塞。网络分区时，各方仍可能做出不同决定。
5. TCC（Try-Confirm-Cancel）

    - **两个阶段，三个动作。** 第一阶段用 Try 冻结一件商品。第二阶段用 Confirm 扣减库存，或用 Cancel 解冻。
    - 各动作可用短事务完成。两阶段之间用业务字段记录预占状态，无需长期持锁。
    - **空回滚**指 Try 执行前就收到 Cancel。记录取消状态，拦住迟到的 Try，避免资源被永久占用（**悬挂**）。各动作按事务分支保证**幂等**，防止重复扣减或释放。
6. 事务消息（RocketMQ）

    - 生产者先发**半消息**（消费者暂不可见），收到 Broker 确认后再下单。订单事务提交就通知 Broker 投递，回滚就撤销消息。
    - **事务结果没传到怎么办？** Broker 回查生产者，生产者按业务 ID 查持久化记录。超过回查上限仍未确认的消息可能被丢弃，需对账补发。
    - **可投递不代表消费成功。** 消费端要保证[幂等](#幂等)，失败时重试，重试耗尽后处理死信。
7. 本地消息表 / 最大努力通知

    - **本地消息表（Outbox）** 在同一事务中写入订单和待发消息。后台投递后，收到 MQ 确认再标记为已发送。标记前宕机可能导致重复投递。
    - **最大努力通知**常用于第三方回调。发送失败后重试次数有限，接收方漏收时可查单或对账。
8. 如何选型？

    ```mermaid
    flowchart LR
        A[多处写入] --> B{能放进同一个本地事务吗？}
        B -->|能| C[本地事务]
        B -->|不能| D{必须跨资源原子提交吗？}
        D -->|是| E[评估 XA 或调整事务边界]
        D -->|否| F{业务怎么协调？}
        F -->|预占再确认/释放| G[TCC]
        F -->|分步提交+补偿| H[Saga]
        F -->|下游异步处理| I[事务消息或本地消息表]
    ```

    - **XA** 要求各资源都支持 XA，且业务能接受持锁等待。普通 HTTP 调用不会自动加入 XA 事务。**Seata AT** 第一阶段就提交本地事务，普通查询可能读到中间状态。
    - **Saga** 各步独立提交，失败时补偿已完成的步骤。如订酒店失败，就申请退机票。中间状态可见，补偿也可能失败。
    - **异步通知**可用事务消息或本地消息表。前者要能可靠回查事务结果，后者需自行投递和重试。
9. 三条铁律

    1. **重复消费只生效一次。** 将去重记录和业务更新放在同一事务中，提交后再确认消费成功。
    2. **对账后要能纠错。** 定期查找已支付却仍显示待付款的订单，核实后更新状态。
    3. **优先缩小事务边界。** 能用本地事务，就省去跨服务协调。

### 幂等

**同一个操作执行多次，和执行一次的业务效果相同。** 看购物车里某件商品的数量，假设初始为 1。

| 操作 | 执行一次 | 再执行一次 | 幂等吗？ |
| --- | --- | --- | --- |
| 把数量设为 2 | 2 | 2 | 是 |
| 把数量加 1 | 2 | 3 | 否 |

**为什么重试要考虑幂等？** 下单时，服务端已经创建了订单，但响应在途中丢了。客户端只知道请求超时，直接重试就可能多下一单。

### 幂等键

**幂等键（Idempotency Key）用来识别同一次业务操作。** 用户点一次「下单」，客户端生成一个键。超时重试沿用原键，用户主动再买一单就换新键，哪怕商品和数量完全相同。

1. **首次下单**。客户端在请求头带上 `Idempotency-Key: abc123`。服务端把键存入订单表，对 `(用户 ID, 幂等键)` 加唯一约束。订单创建成功，订单号为 `1001`。
2. **超时重试**。同一用户带原键重试，唯一约束能防止并发请求插入两笔订单。服务端查到原订单，核对商品、数量等下单参数，一致就返回订单号 `1001`，不一致就拒绝复用该键。
3. **再买一单**。客户端换用 `Idempotency-Key: def456`，服务端可以创建新订单 `1002`。

### Spring Cloud

1. 是什么

    - Spring Cloud 提供微服务开发工具。拆分单体应用后，可按需选用组件，实现**服务发现、服务调用、故障处理和统一入口**。
    - 先选与 Spring Boot 兼容的 Spring Cloud 版本系列，再用 `spring-cloud-dependencies` BOM 管理依赖版本。若用 Spring Cloud Alibaba，还需核对三者的兼容性。
2. 订单服务如何调用库存服务？

    库存服务注册 → 订单服务按服务名找实例 → 客户端负载均衡选一台 → 发HTTP请求。写起来像调本地方法，超时重试时还得防止重复扣库存。
3. 组件对照

    | 能力 | 常见组件 | 说明 |
    | --- | --- | --- |
    | 注册与发现 | Nacos / Consul / Eureka | 维护服务名与实例地址的映射 |
    | 负载均衡 | Spring Cloud LoadBalancer | 客户端从列表中选择实例 |
    | 服务调用 | Spring Cloud OpenFeign / Spring HTTP Service Clients | 用接口和注解声明 HTTP 请求 |
    | 熔断与降级 | Sentinel / Resilience4j | 故障时暂时阻断调用，可配合降级逻辑 |
    | 网关 | Spring Cloud Gateway | 统一路由，可配置鉴权、限流、日志 |
    | 配置中心 | Spring Cloud Config / Nacos Config / Apollo | 集中管理配置，运行时刷新取决于客户端接入方式 |

    - 比如用 Nacos 发现服务，用 OpenFeign 按服务名调用，由 Spring Cloud LoadBalancer 选择实例。老项目中的 Ribbon、Hystrix、Zuul 分别负责负载均衡、熔断和网关。
4. 两个易错点

    - **熔断看结果，限流看流量。** 失败或慢调用占比太高，先停一停，再放少量请求试试。限流管的是单位时间放多少请求。要返回什么兜底数据，另做降级。
    - **注册与发现**分别指登记和查找实例。服务方登记 `ip:port`，调用方查询或订阅实例列表。不同注册中心的健康检查和列表更新方式各异。

### Spring 动态代理

**Spring 代理**可在调用 Bean 的业务方法前后管理事务、记录日志。

启用事务管理后，给 `UserService` 的公开方法 `save()` 加上 `@Transactional`。默认传播方式是 `REQUIRED`，有事务就加入，没有就新建。下面以 Controller 调用前没有事务为例。

```text
Controller → 代理开启事务 → UserService.save() → 代理提交或回滚这个新事务
```

- **何时回滚？** 方法向外抛出 `RuntimeException` 或 `Error` 时默认回滚。受检异常默认不回滚，可用 `rollbackFor` 指定。
- **`catch` 了就一定会提交吗？** 另一个 Service 通过代理调用 `save()`，两者共用一个事务。若 `save()` 抛出运行时异常，内层事务拦截器已将事务标为只能回滚，外层即使捕获异常，提交时仍会收到 `UnexpectedRollbackException`。
- **为什么类内调用不生效？** 默认代理模式下，`this.save()` 绕过代理，`save()` 的事务规则不单独生效。外层事务仍有效。

### 序列化

用户对象转成 JSON `{"id":42}`，方便存或传，叫**序列化**。按约定的字段和类型还原对象，叫**反序列化**。Java类转JSON无需实现 `Serializable`。

### 用 IDEA 从数据表生成代码

- **表 → Java 类。** 在支持数据库工具的 IntelliJ IDEA 中，打开 Database 窗口并连接数据库。右键单击表，选 Tools → Scripted Extensions → Generate POJOs，再选输出目录。
- **表 → Entity、Mapper、Service。** 用 MyBatis-Plus 代码生成器指定数据源、表名、包名和输出目录。生成后核对主键、字段类型和命名映射，再补充业务逻辑。

### Spring

Spring 容器管理的对象叫 **Bean**。读代码时，先看有哪些 Bean，再看它们如何装配。

- `@Component` 标记候选组件，`@ComponentScan` 扫描并注册符合条件的 Bean 定义。若类不在扫描范围内，可指定扫描包或用 `@Import` 导入。
- `@Controller`、`@Service`、`@Repository` 都基于 `@Component`，分别标记控制层、业务层和数据访问层。启用持久层异常转换后，`@Repository` 组件抛出的特定异常可转为 `DataAccessException`。
- 第三方对象常通过 `@Configuration` 类中的 `@Bean` 方法注册。`@Conditional` 指定注册条件。
- `@Autowired` 先按类型匹配。若只需一个 Bean 却有多个候选，用 `@Qualifier` 缩小范围，或用 `@Primary` 指定首选。
- `@Resource` 未指定 `name` 时，先按字段名或属性名查找，找不到再按类型匹配。指定 `name` 后只按该名称查找。

- **两种后处理器**

    - `BeanFactoryPostProcessor` 在普通 Bean 实例化前读取或修改 **Bean 定义**（`BeanDefinition`）。
    - `BeanPostProcessor` 在初始化前后处理 **Bean 实例**，如在初始化后返回 AOP 代理。

### 线程池 ThreadPool

每个任务开一个平台线程，线程可能太多。换成线程池，队列也可能撑爆内存（OOM）。所以**线程上限、队列容量、拒绝策略**要一起看。见[连交 7 个任务时，哪些先跑](#多线程)。

### Redis

1. 是什么

    - Redis 是以内存为主的键值存储，支持 string、hash、list、set、zset、bitmap、HyperLogLog、stream 等。
    - 同一实例的大多数命令由主线程串行执行。单次 `INCR` 是原子操作，`GET` 和 `SET` 之间可能插入其他命令。
    - **持久化**可用 RDB 快照、AOF 日志，或两者并用。TTL 控制键何时**过期**。过期键视为不存在，访问时或后台定期检查时再删除并回收内存。
    - **淘汰**由内存压力触发。超过 `maxmemory` 后，Redis 按 `maxmemory-policy` 处理。设为 `noeviction` 时，需要额外内存的写入可能报错。

2. 使用场景

    - 多个服务实例可共享缓存、Session 和计数器。用 set 去重，用 stream 做消息队列。zset 可做排行榜，也可将延迟任务按执行时间排序。
    - 固定窗口限流可用 Lua 脚本执行 `INCR`，仅在计数变为 1 时设置 `EXPIRE`。若分开发送，客户端中途宕机可能导致计数器永不过期。

3. 分布式锁

    - **加锁** 用 `SET lock:order:42 <本次请求的唯一值> NX PX 30000`。键不存在时才写入，有效期 30 秒。返回 `OK` 才算成功。
    - **解锁或续期**时，用 Lua 原子执行校验和后续操作。只有唯一值匹配，才能删除锁或续期。
    - **锁过期后，代码可能仍在执行。** 异步复制时，主从切换也可能丢锁。扣库存仍需在数据库端防止超卖和重复扣减。
    - 用 MyBatis 扣库存时，假设 `sku_id` 唯一，先校验 `qty` 为正整数。同一事务内先插入扣减记录（订单明细 ID 唯一），再执行以下更新。影响 1 行才提交，更新 0 行就回滚整个事务。订单明细 ID 冲突时，先核对原记录的商品和数量，不能重复扣减。

      ```sql
      UPDATE inventory
      SET stock = stock - #{qty}
      WHERE sku_id = #{skuId} AND stock >= #{qty}
      ```

4. 常见坑

    - **大 key** 看值占多少内存、集合里有多少元素。**热 key** 看访问多不多。一个很短的计数器也可能是热 key。
    - 遍历大哈希用 `HSCAN`，遍历整个库的键用 `SCAN`，避免一次 `HGETALL` 或 `KEYS *` 拖慢其他请求。从游标 `0` 开始，下一轮传回上次返回的游标。即使这批为空，也要等游标回到 `0` 才算结束。结果可能重复。
    - **穿透**。反复查压根不存在的数据。短暂缓存空值，或用布隆过滤器。
    - **击穿**。一个热点缓存过期，大量请求一起查库。只让一个请求去重建。
    - **雪崩**。一批缓存一起过期，或整个缓存服务挂了。错开过期时间，限流、降级。
    - **Cache Aside**。读不到缓存就查库、回填。写时先提交事务再删缓存，删除失败要重试，缓存要有TTL。并发读还可能把旧值填回去，要强一致就直接读权威数据源。

### 多线程

先看 `ThreadPoolExecutor` 如何接收任务，再定队列容量。

1. 七个参数

    - **核心线程数** `corePoolSize`。核心线程默认按需创建，不因空闲超时而回收。
    - **最大线程数** `maximumPoolSize`。工作线程数上限，不低于核心数。
    - **等待队列** `workQueue`。暂存任务，或用 `SynchronousQueue` 直接移交给等待的线程。
    - **线程工厂** `threadFactory`。创建线程时可命名，方便查日志和线程栈。
    - **拒绝策略** `handler`。决定线程池饱和或关闭时如何处理新任务。
    - **空闲时间和单位** `keepAliveTime` / `unit`。默认只回收超出核心数的空闲线程。超时时间为正时，可用 `allowCoreThreadTimeOut(true)` 让核心线程也超时回收。

2. 提交任务的顺序

    不到核心线程数就开线程，到了先排队。队满再为新任务开线程，开到上限就走拒绝策略。

    **先提交不一定先执行。** 核心2、上限4、`ArrayBlockingQueue` 容量2。空池连交7个任务，都没跑完。1、2各开一个线程，**3、4排队，5、6却能开新线程直接跑**，7被拒绝。

    `LinkedBlockingQueue` 默认容量为 `Integer.MAX_VALUE`。持续过载时，线程数可能还没超过核心数，排队的任务就已耗尽内存（OOM）。

3. 四种拒绝策略

    | 策略 | 行为 |
    | --- | --- |
    | `AbortPolicy`（默认） | 向调用方抛出 `RejectedExecutionException` |
    | `CallerRunsPolicy` | 由提交线程执行，减慢提交速度。线程池关闭后丢弃 |
    | `DiscardPolicy` | 静默丢弃新任务 |
    | `DiscardOldestPolicy` | 移除队头任务再重试提交。线程池已关闭则丢弃新任务。`SynchronousQueue` 没有队头，不宜搭配 |

4. 实践要点

    - `newFixedThreadPool` / `newSingleThreadExecutor` 的队列近似无界，`newCachedThreadPool` 的线程上限为 `Integer.MAX_VALUE`。要控制资源，可用 `ThreadPoolExecutor` 指定线程上限、队列容量和拒绝策略。
    - 耗时差异大的任务可分池执行。监控队列长度、活跃线程数、等待时间和拒绝次数。
    - 估算平台线程数时，CPU 密集型可先取可用核数，I/O 密集型可试 `核数 × (1 + 等待时间 / 计算时间)`，再结合下游容量和压测调整。
    - `shutdown()` 不收新任务，已交的继续跑。用 `awaitTermination` 限时等，检查返回值。`shutdownNow()` 返回排队的任务，尝试中断正在跑的。任务忽略中断，还会继续跑。

### MyBatis

1. 整合配置

    - Spring Boot 项目引入 `mybatis-spring-boot-starter` 和数据库驱动。用 `spring.datasource.*` 配置数据源，按需配置 XML 路径 `mybatis.mapper-locations` 和类型别名扫描包 `mybatis.type-aliases-package`。
    - 用 `@Mapper` 标记接口，或用 `@MapperScan` 扫描指定包。注入的 Mapper 是代理。XML 中，`namespace` 填接口全限定名，语句 `id` 填方法名。如 `com.example.UserMapper.findById` 对应 `namespace="com.example.UserMapper"` 和 `<select id="findById">`。

2. 占位符 `#{}` 与 `${}`

    - **用 `#{}` 绑定值。** MyBatis 默认用 `PreparedStatement`。`WHERE id = #{id}` 先转为 `WHERE id = ?`，再单独传值。MySQL 分页也可用 `LIMIT #{offset}, #{size}`。Mapper 方法有多个参数时，可用 `@Param("offset") long offset, @Param("size") int size` 明确参数名。
    - **动态列名和排序方向用白名单。** `ORDER BY #{column}` 无法绑定列名。可用 `<choose>` 在 `ORDER BY created_at DESC` 和 `ORDER BY id ASC` 中选择。
    - `${}` 直接拼接 SQL 文本。只拼接服务端白名单映射出的固定片段，切勿将请求参数原样传给 `${column}`。

3. MyBatis-Plus

    - MyBatis-Plus Starter 要与 Spring Boot 版本匹配，无需再引入原生 MyBatis Starter。Spring Boot 3 用 `mybatis-plus-spring-boot3-starter`，扩展配置前缀为 `mybatis-plus.`。
    - Mapper 继承 `BaseMapper<T>` 即可做单表增删改查。用 `LambdaQueryWrapper` 配合 `User::getName` 等方法引用构建条件。复杂关联、子查询和动态 SQL 可写在 XML 中。
    - 在 `MybatisPlusInterceptor` 中注册分页插件 `PaginationInnerInterceptor`。从 3.5.9 起需单独引入匹配的解析器模块，如 `mybatis-plus-jsqlparser`。用 `userMapper.selectPage(new Page<User>(1, 10), wrapper)` 查第 1 页（每页 10 条），再用 `getRecords()` 取数据。

### java岗位学习

1. Java 基础
2. SQL
3. Spring Boot
4. 开发规范
5. 项目开发（分析原型 → 设计数据库 → 编码 → 自测 → 合并代码 → 上线）
6. Linux 基础
7. Spring Cloud
8. Git
9. AI 辅助编程
10. Bug 复现、定位、修复与回归测试
11. ECS 云服务器部署与运维

## 微服务

**微服务 = 按业务拆分，独立部署，通过网络通信。**

1. 以订单服务调用库存服务为例

    1. **拆服务**：用 Spring Boot 分别搭建订单和库存服务，按需选用 [Spring Cloud](#spring-cloud) 组件做服务治理。
    2. **找服务**：Nacos 管注册、发现和配置，LoadBalancer 从多个库存实例中选一个。
    3. **调服务**：Gateway 统一接收外部请求、鉴权和路由。订单服务用 OpenFeign 发 HTTP 请求，或用 Dubbo 发起 RPC 调用。
    4. **保护服务**：Sentinel 做限流、熔断和降级，SkyWalking 追踪调用链，定位慢请求和故障。
    5. **保一致性**：下单和扣库存可用 Seata 协调[分布式事务](#分布式事务)。发通知等操作可交给消息队列（MQ）异步处理，解耦、削峰。

2. 主要特点

    1. **独立部署**：接口和数据约定不变时，改库存逻辑只需发布库存服务。
    2. **技术多样性**：各服务可按需选择语言和数据库。
    3. **可扩展性**：库存查询压力大，就多部署几个库存实例。
    4. **容错性**：用超时、熔断和降级隔离故障，避免拖垮整条调用链。
    5. **敏捷性**：支持敏捷开发和持续集成/持续部署（CI/CD），新功能的迭代和发布更快、更灵活。

3. 主要挑战

    1. **服务间协调**：调用链变长，需要定义好接口契约、超时与重试策略，并配合链路追踪定位问题。
    2. **数据一致性**：订单和库存各自提交事务时，可用 Saga 在失败后补偿，达到最终一致。
    3. **服务发现与负载均衡**：实例扩缩容后，要让调用方及时找到可用实例。可用 Nacos、Eureka 等注册中心，也可用部署平台的服务发现能力。
    4. **运维复杂度**：部署单元、日志、监控和配置成倍增加，需要网关、配置中心与可观测性体系支撑。

4. Dubbo

    **Dubbo 在架构上分为数据面和控制面。** 数据面是真正跑业务的服务进程，控制面是治理入口，负责下发规则和提供可视化。

    1. 数据面

        1. **Dubbo Consumer** 引用服务，**Dubbo Provider** 暴露服务，二者进程间基于 **RPC 协议**通信。
        2. 一次调用的路径：Consumer 从 Nacos 等注册中心订阅 Provider 地址列表 → 客户端负载均衡选一个实例 → 直接发起 RPC → 按结果或异常做重试、容错。

    2. 控制面

        1. 是服务治理的**抽象入口**，由一系列**可选组件**构成，负责 Dubbo 集群的**服务发现、流量管控策略、可视化监测**。
        2. 常见组件：ZooKeeper / Nacos 存放实例与元数据，Kubernetes / Istio 提供容器与网格侧的服务发现，Dubbo Admin 提供可视化控制台（Console）。
        3. 服务发现、流量管控等**治理数据流**由控制面下发到数据面；业务调用链本身不经过控制面转发，控制面短暂不可用时，客户端通常仍可通过缓存地址调用存活实例。

    3. 和 Spring Cloud 的分工

        1. Dubbo 主要解决 **RPC 调用 + 服务治理**，网关、配置中心、链路追踪等仍需另行选型，不要指望一个框架全包。
        2. 除默认 Dubbo 协议外还支持 Triple（兼容 gRPC），跨语言或需要 HTTP/2 流式通信时优先选 Triple。

5. **接入 Dubbo 和 Nacos**。

    1. 准备两个 Spring Boot Web 项目和本地 Nacos 2.x（示例未开启鉴权）。两个项目都在 `pom.xml` 的 `<dependencies>` 中加入以下依赖，在各自启动类的 `@SpringBootApplication` 旁加 `@EnableDubbo`。实现类和控制器分别放在各自启动类所在包或子包中。

        `@EnableDubbo` 来自 `org.apache.dubbo.config.spring.context.annotation`，其余两个 Dubbo 注解来自 `org.apache.dubbo.config.annotation`。

        ```xml
        <dependency>
            <groupId>org.apache.dubbo</groupId>
            <artifactId>dubbo-spring-boot-starter</artifactId>
            <version>3.3.0</version>
        </dependency>
        <dependency>
            <groupId>org.apache.dubbo</groupId>
            <artifactId>dubbo-nacos-spring-boot-starter</artifactId>
            <version>3.3.0</version>
        </dependency>
        ```

        库存服务的 `application.properties` 如下。订单服务把应用名改为 `order-service`，端口改为 `8081`。Dubbo 自动注册和发现服务，无需手写 Nacos 客户端代码。

        ```properties
        dubbo.application.name=stock-service
        dubbo.registry.address=nacos://127.0.0.1:8848
        server.port=8080
        ```

    2. **共享接口**。放在两个项目都依赖的 `api` 模块中。

        ```java
        public interface StockService {
            int available(long skuId);
        }
        ```

    3. **库存服务用 `@DubboService` 暴露接口**。

        ```java
        @DubboService
        public class StockServiceImpl implements StockService {
            @Override
            public int available(long skuId) {
                return 10; // 模拟查库存
            }
        }
        ```

    4. **订单服务用 `@DubboReference` 引用接口**。调用时只需写 `stockService.available(1001L)`。

        ```java
        @RestController
        public class OrderController {
            @DubboReference
            private StockService stockService;

            @GetMapping("/stock")
            public int stock() {
                return stockService.available(1001L);
            }
        }
        ```

    5. **验证**。先启动库存服务，再启动订单服务。执行 `curl http://localhost:8081/stock`，预期返回 `10`。

6. **什么时候拆？** 业务边界清晰、需要独立发布或扩容、团队能承担运维成本时再拆。否则优先考虑单体或模块化单体。

## 消息队列

**生产者发送消息 → 消息中间件（Broker）保存并分发 → 消费者处理并确认。** 双方可以在不同时间、以不同速度工作。

订单支付成功后，订单服务发布 `order.paid` 事件。积分和通知服务各收一份（**发布订阅**），多个积分服务实例分摊任务（**竞争消费**）。

- **解耦**　新增订阅方，订单服务无需增加调用。
- **异步**　用户可以先看到支付结果，积分稍后到账。必须立即拿到结果的步骤仍需同步完成。
- **削峰**　高峰期先排队，低峰期再消化。每秒进 1000 条、处理 800 条，持续 1 分钟就会积压 1.2 万条。

**可靠性要看整条链路。** Broker 确认接收后，消费者仍可能处理失败。允许重投时，积分服务可以用事件 ID 作为[幂等键](#幂等键)，同一支付事件收到多次也只加一次积分。

| 常见问题 | 处理方法 |
| --- | --- |
| 订单已提交，消息没发出 | 用本地消息表（Outbox），订单和待发消息在同一事务中写入，后台重试直到收到发送确认 |
| Broker 宕机 | 用持久化应对重启，用多副本降低单节点故障导致的数据丢失风险 |
| 消费时宕机 | 先确认再写库，宕机可能漏处理。先提交再确认，宕机可能收到重投。把事件 ID 去重和业务更新放在同一事务里，提交后再确认 |
| 支付和退款乱序 | 按订单 ID 分到同一队列或分区，按业务顺序发送并串行处理。用事件 ID 去重，区分同一订单的不同事件 |
| 消息反复失败 | 短暂故障可退避重试，次数耗尽后转入死信队列，告警、排查、修复后再补发 |
| 积压持续增长 | 对比生产和消费速率，先查慢查询、下游限流和热点，再决定限流或扩容 |

- AMQP协议

    AMQP 是消息通信协议。RabbitMQ 常用的 AMQP 0-9-1 模型中，生产者把消息发给交换机（Exchange），交换机按绑定规则（Binding）路由到队列（Queue），消费者从队列取消息。

### RabbitMQ

**适合任务分发和按规则路由的业务通知。** 积分、通知各建一个队列，同一服务的实例共享队列。

- **路由**　`direct` 精确匹配路由键，`fanout` 广播到所有绑定队列，`topic` 按模式匹配，`headers` 按消息头匹配。比如 `order.*` 匹配 `order.paid`，`order.#` 还能匹配 `order.cn.paid`。
- **确认**　publisher confirm 确认 Broker 接收，`mandatory` 配合退回处理发现未路由消息。消费者处理成功后手动 `ack`，消息出队。
- **延迟**　消息在等待队列中过期（TTL），再由死信交换机（DLX）转发到业务队列。**过期了，不等于马上就能消费。** e.g. 同一等待队列里，前一条等 30 分钟，后一条只等 1 分钟。后一条过期后，可能还得等排到队首才转发。

### Kafka

**适合高吞吐的日志、埋点和流处理。** 主题（Topic）按分区（Partition）追加写入，分区内有序。

- **并行**　普通消费组（Consumer Group）内，一个分区同时只分给一个消费者。只订阅一个有 3 个分区的主题，加到 4 个消费者也会有 1 个空闲。共享组（Share Group）允许多个消费者分担同一分区的消息。
- **回放**　普通消费组按分区提交下次要读的位置（offset）。例如处理完 0～9，提交 10。提交位移不会删掉消息，保留期内可重置位移重读。位移差（lag）可用来观察积压。

### RocketMQ

**适合定时关单和需要协调本地事务与消息发送的交易场景。**

- **延迟消息**　下单时发送延迟消息，30 分钟后检查订单，仅在仍未支付时关闭。
- **[事务消息](#分布式事务)**　先发消费者不可见的半消息，再执行本地事务。成功则提交消息，失败则回滚。结果不明时，Broker 回查生产者。下游消费仍需重试和幂等。
