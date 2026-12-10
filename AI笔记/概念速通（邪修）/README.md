# 概念速通（邪修）

## 目录

1. [spring boot](#spring-boot)
1. [分布式事务](#分布式事务)
1. [springcloud](#springcloud)
1. [spring 动态代理](#spring-动态代理)
1. [序列化](#序列化)
1. [idea反向生成数据表](#idea反向生成数据表)
1. [spring](#spring)
1. [线程池 ThreadPool](#线程池-threadpool)
1. [redis](#redis)
1. [多线程](#多线程)
1. [学习](#学习)

---

>1. 学东西不要钻牛角尖。用为主，理解为辅。要把技术抽象出来理解
>2. 学以致用。以公司的用人标准进行学习。

### spring boot

0. 把需要配置很多的spring，打包成starter工具包，安装即用
1. 启动时到底"扫描成了什么 map"

    - `@SpringBootApplication` = `@ComponentScan` + `@EnableAutoConfiguration` + `@SpringBootConfiguration`，默认扫描启动类所在包及子包下的组件。
    - 第一步不是直接 new 对象，而是**注册 BeanDefinition**：存进 `beanDefinitionMap`，key = beanName，value = BeanDefinition（类信息、作用域、是否懒加载、构造参数等）。
    - 第二步才是**实例化**：默认单例 + 非懒加载，所以启动时就把对象建好，放进 `singletonObjects`，key = beanName，value = 对象实例。
    - 因此取 Bean 有两种方式：按名字 `getBean("userService")`、按类型 `getBean(UserService.class)`；`@Autowired` 走的是按类型匹配（多个候选可用 `@Qualifier` / `@Primary`）。
    - 注意：map 的 key 是 **beanName**（如 `userService`），注册阶段的 value 是 **BeanDefinition**，实例化后 `singletonObjects` 里才是对象。
2. 三层结构

    - **controller**：接 HTTP 请求，做参数校验、组装返回；`@RestController`。
    - **service**：业务逻辑、事务边界；`@Service`、`@Transactional`。
    - **mapper / dao**：持久层，写 SQL 或调用 ORM；MyBatis 用 `@Mapper`，JPA 用 `Repository`。
    - **entity**：与表结构对应的对象（`@Entity` / POJO）；对外一般再用 DTO / VO，避免直接暴露表结构。
    - 依赖方向单向：controller → service → mapper → DB，不要反向调用。
3. 一次请求的路径

    nginx → controller → service → mapper → DB；返回时 entity → DTO/VO → JSON（Jackson 序列化）。
4. 其他速通点

    - **IoC**：对象的创建和生命周期交给容器；**DI**：依赖由容器注入，不自己 `new`。
    - **AOP**：`@Aspect` + 切点，事务/日志/权限常用；Spring Boot 默认用 CGLIB，有接口也可配置 JDK Proxy。**同类内部直接互调不走代理**，被调方法的事务注解不生效，外层已有的事务仍在。
    - **自动配置**：`@EnableAutoConfiguration` 读取 `META-INF/spring/….AutoConfiguration.imports`，配合 `@ConditionalOnClass`、`@ConditionalOnMissingBean` 等条件装配。
    - **作用域**：singleton（默认）、prototype、request、session。
    - **常用注解**：`@Configuration` / `@Bean`、`@Component`、`@Value` / `@ConfigurationProperties`、`@RequestMapping` 家族、`@RequestBody` / `@ResponseBody`、`@ControllerAdvice` 全局异常。
    - **常见配置优先级**（配置文件在同一目录）：命令行参数 > 环境变量 > `application-{profile}.yml` > `application.yml`。

### 分布式事务
1. 边界：什么时候才需要

    - **单机单库**：通常用 `@Transactional`，靠数据库 ACID，不叫分布式事务。
    - **跨库 / 跨服务**：多处写入需要协调一致时，才考虑分布式事务。
    - 第一原则：**能在一个库内解决的，绝不引入分布式事务**（先拆边界、再谈协议）。
2. 方案速览

    | | 2PC | 3PC | TCC | 事务消息 MQ |
    | --- | --- | --- | --- | --- |
    | 一致性 | 原子提交 | 有条件的原子提交 | 业务层协调 | 最终一致 |
    | 阻塞 | 可能长时间持锁 | 有条件地减少阻塞 | 预占业务资源 | 不等下游消费 |
    | 侵入性 | 低 | 低 | 高（三套接口） | 低 |
    | 开销 | 两阶段协调 | 多一轮通信 | 预占 + 确认或释放 | 异步投递 + 回查 |
    | 依赖 | 支持两阶段提交（如 XA） | 支持三阶段协议 | 自研 / Seata TCC | MQ 支持事务消息（RocketMQ） |
    | 落地 | 跨库事务（如 Seata XA） | 工程中少见 | 支付 / 资金 / 库存预占 | 订单 / 通知类最常见 |
3. 2PC（两阶段提交）

    - 角色：**协调者** + 多个**参与者**。
    - 阶段一 **Prepare**：询问并执行但不提交，写 undo/redo 日志、**占住资源锁**，返回 yes/no。
    - 阶段二 **Commit/Rollback**：全 yes 才提交，有一个 no 就全回滚。
    - 缺陷：**同步阻塞**。协调者失联或二阶段断网时，已 Prepare 的参与者可能一直持锁，等恢复后按同一决定提交或回滚。
4. 3PC（三阶段提交）

    - **CanCommit**（询问能否提交）→ **PreCommit**（预提交）→ **DoCommit**（正式提交）。
    - 改进：多了预提交阶段，配合**超时和恢复协议**，在网络延迟有界、无分区等前提下减少阻塞。
    - 局限：网络分区下仍可能**导致不一致**，还多一轮 RPC。
    - 结论：**教材和面试常见，工程上少用**。
5. TCC（Try-Confirm-Cancel）

    - 业务层两阶段、三个动作：**Try 预占资源**（冻结金额 / 预扣库存）→ **Confirm 确认**（真正扣减）或 **Cancel 释放**（解冻回滚）。
    - 用**业务字段预占资源**，避免长时间持有数据库锁；代价是每个服务都要写三套接口。
    - 三个必须处理的坑：**空回滚**（Try 没执行就来了 Cancel）、**悬挂**（Cancel 先到、Try 后到）、**幂等**（重复 Confirm/Cancel）。
    - 适用：支付、账务、机票/酒店库存预占等**能预占、能释放**的场景。
6. 事务消息（RocketMQ）

    - 解决：「**本地事务**」和「**发消息**」的最终一致性。
    - 流程：① 发**半消息**（对消费者不可见）→ ② 执行本地事务 → ③ 按结果 commit（可见）/ rollback（丢弃）→ ④ 结果未知时 Broker **回查**生产者本地事务状态。
    - 关键点：**不保证下游消费成功** → 消费端必须幂等，并配重试 + 死信队列。
    - 前提：MQ 支持事务消息；业务能接受最终一致；本地事务状态可查询。
7. 本地消息表 / 最大努力通知

    - **本地消息表**：业务表和消息表同库同事务落库，再由定时任务扫描投递，失败重试。
    - **最大努力通知**：有限次数重试 + 对账，可能丢，适合支付回调、第三方通知。
8. 选型判定

    ```mermaid
    flowchart TD
        A[跨库/跨服务写] --> B{必须跨库原子提交?}
        B -->|是| C[评估 XA 或调整事务边界]
        B -->|否| D{需要预占或分步补偿?}
        D -->|是| E[TCC / Saga + 对账]
        D -->|否| F{MQ 支持事务消息?}
        F -->|是| G[事务消息]
        F -->|否| H[本地消息表 + 定时重投]
    ```

    - 允许异步时，默认考虑**最终一致**（事务消息 / 本地消息表），占公司场景约 70%–80%。
    - 资金、支付、库存预占：**TCC**（10%–20%）。
    - 跨库原子提交、能接受持锁：**XA**。**Seata AT** 一阶段已本地提交，普通查询可能读到中间状态。
    - **3PC：一般不选**。
9. 三条铁律

    1. **消费端必须幂等**（唯一键 / 状态机 / 去重表）——比选哪个协议更重要。
    2. **必须有对账与补偿兜底**（定时扫描差异并修复），没有兜底的“最终一致”就是“最终不一致”。
    3. **优先缩小事务边界**：能落一个库就一个库，分布式事务是最后手段。

### springcloud

1. 是什么

    - 一组**微服务治理组件 + 自动配置**，包括官方实现和第三方集成（Netflix / Alibaba 等）。
    - 解决的问题：单体拆成多服务后，**怎么找到彼此、怎么调、怎么扛住故障、怎么统一入口**。
    - 按需引入 starter，不必全开；**Spring Cloud 版本必须和 Spring Boot 对齐**。
2. 一条主线

    注册（谁在线）→ 发现（拿 ip:port）→ 负载均衡（选一个）→ 调用（像调本地方法）。另有熔断/限流（别被打垮）、网关（统一入口）、配置中心（集中改配置）。
3. 组件对照

    | 能力 | 早期常见 | 常见选型 | 说明 |
    | --- | --- | --- | --- |
    | 注册中心 | Eureka | **Nacos** / Consul | 服务上报 `ip:port`，消费方拉列表；Nacos 兼配置中心 |
    | 负载均衡 | Ribbon | Spring Cloud LoadBalancer | **客户端**负载均衡，从列表挑一个；Ribbon 已停维护 |
    | 服务调用 | Feign | **OpenFeign** | 接口 + 注解，底层仍是 HTTP，常用 JSON |
    | 熔断降级 | Hystrix | **Sentinel** / Resilience4j | Hystrix 已停更 |
    | 网关 | Zuul | **Gateway** | 路由、鉴权、限流、日志统一收口 |
    | 配置中心 | Config | Nacos Config / Apollo | 集中管理 + 动态刷新 |

    - 常见组合：**Nacos + OpenFeign + Sentinel + Gateway + Seata**（可搭配 Spring Cloud Alibaba）。
    - Ribbon / Hystrix / Zuul 多见于老项目，Spring Cloud Netflix 仍支持 Eureka。
4. 两个易错点

    - **熔断 ≠ 限流**：熔断 = 下游失败率超阈值，**快速失败 + 降级**（别打它了）；限流 = 自己扛不住，**少放些进来**（QPS 控制）。
    - **注册是上报，发现是获取实例列表**：服务启动上报 `ip:port` + 心跳；消费方拉取实例列表并在本地缓存，配合负载均衡选实例。

### spring 动态代理

Spring 在运行时给你的对象**套一层壳（代理）**。调用先经过代理，它就能在业务方法前后帮你管事务、记日志。

比如给 `save()` 加上 `@Transactional`，你只管写入数据，代理负责事务。

```text
Controller → 代理开事务 → UserService.save() → 代理提交或回滚
```

同一个类里调 **`this.save()` 会绕过代理**，所以 `save()` 上的事务注解不生效，外层已有的事务仍在。

### 序列化
跨服务传递必须序列化

### idea反向生成数据表
idea支持数据库表反向生成 entity mapper service

### spring

Spring 容器管理的对象叫 **Bean**。容器负责创建 Bean、注入依赖并管理其生命周期。类似用map管理Bean对象。

- `@Component` 只是把类标记为**候选组件**，真正注册 Bean 的是 `@ComponentScan`（`@SpringBootApplication` 已包含）：扫描到先注册 **BeanDefinition**（beanName 默认类名首字母小写），之后才实例化成 Bean 放进容器。只扫启动类所在包及子包，第三方包的 `@Component` 不会自动生效。
- `@Controller`（控制层）、`@Service`（业务层）、`@Repository`（数据访问层）都是 `@Component` 的**派生注解**，用于分层语义；`@Repository` 还会把持久层异常转换成 Spring 的 `DataAccessException`。
- 注册 Bean 不止这一种方式：`@Bean`（配合 `@Configuration`）、`@Import`、`@Conditional` 等也能注册。
- 注入依赖时，`@Autowired` 按类型匹配，`@Resource` 默认先按名称匹配，找不到同名 Bean 再按类型匹配。

**两种后处理器**

- `BeanFactoryPostProcessor` 在普通 Bean 实例化前读取或修改 **Bean 定义**（`BeanDefinition`）。
- `BeanPostProcessor` 在初始化前后处理 **Bean 实例**，例如在初始化后返回 AOP 代理。

### 线程池 ThreadPool

避免 OOM：不要 `new Thread`，要用线程池。线程创建/销毁有系统开销，而且没有上限，任务一多直接把内存和线程数打满；线程池做的是**复用线程 + 排队 + 拒绝兜底**。

### redis

1. 是什么

    - 内存 key-value 存储，value 是**数据结构**：string、hash、list、set、zset（另有 bitmap、HyperLogLog、stream），不只是 map。
    - 命令单线程串行执行，单条命令原子；慢命令（`keys *`、大 key 的 `del` / `hgetall`）会阻塞所有请求，遍历用 `scan`。
    - 可持久化（RDB 快照 + AOF 日志）；内存满按 `maxmemory-policy` 淘汰；key 的 TTL 靠惰性删除 + 定期抽样，不是到期立刻回收。

2. 使用场景

    - 缓存（主要用途）、共享 session、计数器/限流（`INCR` + `EXPIRE`）、排行榜（zset）、去重（set / bitmap）、简单或延迟队列（list / stream / zset）、分布式锁。
    - 原笔记的“公共变量”即**跨进程共享状态**。

3. 分布式锁

    - 原子加锁：`SET key <唯一值> NX PX 30000`，不要 `SETNX` + `EXPIRE`。
    - 释放时先比对唯一值再删，比对 + 删除用 Lua；过期时间只是兜底，业务没跑完锁会先过期，需续期或缩短临界区。
    - 单机/主从不保证强一致（主从异步复制、Redlock 依赖时钟），锁只用来降低并发，正确性靠**幂等 + DB 唯一键/乐观锁**兜底。

4. 常见坑

    - 大 key / 热 key 拖慢单线程或打满带宽。
    - 穿透（缓存空值 / 布隆过滤器）、击穿（互斥重建 / 逻辑过期）、雪崩（TTL 随机抖动、多级缓存、限流降级）。
    - 与 DB 一致性用 Cache Aside：读 miss 回填；写先更库再删缓存，接受短暂不一致。

### 多线程

`ThreadPoolExecutor` 的七个参数共同决定：任务**先排队还是先扩线程**、最多扩到多少、满了怎么办。

1. 七个参数

    - **核心线程数** `corePoolSize`：常驻线程数，默认不回收（`allowCoreThreadTimeOut(true)` 才会超时回收）。
    - **最大线程数** `maximumPoolSize`：线程数上限，不能小于核心数。
    - **队列** `workQueue`：核心线程忙时任务先入队，**队列满了才扩到最大线程数**。
    - **线程工厂** `threadFactory`：创建线程，主要用来命名，便于日志和 `jstack` 定位业务。
    - **拒绝策略** `handler`：线程到上限且队列也满时的兜底。
    - **存活时间 + 单位** `keepAliveTime` / `unit`：超出核心数的那部分空闲线程多久回收。

2. 提交任务的顺序

    核心线程未满 → 新建核心线程；核心满 → 入队；队列满 → 扩到最大线程数；仍满 → 拒绝策略。

    所以**队列类型决定何时扩容**：`LinkedBlockingQueue` 不传容量就是无界（`Integer.MAX_VALUE`），永远填不满，最大线程数形同虚设，任务只会堆到 OOM。

3. 四种拒绝策略

    | 策略 | 行为 |
    | --- | --- |
    | `AbortPolicy`（默认） | 抛 `RejectedExecutionException`，调用方感知失败 |
    | `CallerRunsPolicy` | 提交任务的线程自己执行，天然形成反压 |
    | `DiscardPolicy` | 静默丢弃新任务 |
    | `DiscardOldestPolicy` | 丢队列里最老的，再尝试提交 |

4. 实践要点

    - 不用 `Executors` 的快捷工厂：`newFixedThreadPool` / `newSingleThreadExecutor` 用无界队列，`newCachedThreadPool` 最大线程数无上限。手动 `new ThreadPoolExecutor(...)` 并给队列设容量。
    - 按业务隔离线程池，慢任务和快任务别共用一个，避免互相拖死。
    - 线程数粗算：CPU 密集 ≈ 核数 + 1；IO 密集 ≈ 核数 × (1 + 等待时间 / 计算时间)，最终以压测为准。
    - 关闭用 `shutdown()` + `awaitTermination`，跑完存量再退出；`shutdownNow()` 会中断线程并丢弃队列中的任务。
    - 队列长度、活跃线程数、拒绝次数要打点监控，否则扩不扩容、限不限流都没有依据。

### 学习
1. java基础
2. SQL
3. spring boot
4. 开发规范
5. 开发项目：原型图分析、数据库设计、代码实现、功能自测、合并代码、上线
6. linux知识
7. spring cloud
8. git
9. ai编程
10. 改bug
11. ECS服务器
