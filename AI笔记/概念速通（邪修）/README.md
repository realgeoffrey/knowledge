# 概念速通（邪修）

## 目录

1. [Spring Boot](#spring-boot)
1. [分布式事务](#分布式事务)
1. [Spring Cloud](#spring-cloud)
1. [Spring 动态代理](#spring-动态代理)
1. [序列化](#序列化)
1. [用 IDEA 从数据表生成代码](#用-idea-从数据表生成代码)
1. [Spring](#spring)
1. [线程池 ThreadPool](#线程池-threadpool)
1. [Redis](#redis)
1. [多线程](#多线程)
1. [MyBatis](#mybatis)
1. [学习](#学习)

---

>1. 学东西不要钻牛角尖。先用起来，再从具体用法里提炼原理。
>2. 学以致用。以公司的用人标准进行学习，拿实际项目练手。
>3. 用为主，理解为辅。要把技术抽象出来理解

### Spring Boot

**Starter 帮你把相关依赖一次引进来，自动配置帮你按条件装好常用的 Bean。** 比如接数据库，引入 JDBC Starter 和数据库驱动后，通常还要配连接地址、用户名和密码。

1. 启动时，两个 Map 分别存什么？

    - `@SpringBootApplication` 组合了 `@SpringBootConfiguration`、`@ComponentScan` 和 `@EnableAutoConfiguration`。默认从标注它的类所在的包往下扫描组件。
    - 以标了 `@Service` 的 `UserService` 为例。扫描到它时，Spring 把**怎么创建 Bean** 记进 `beanDefinitionMap`。默认名称是 `userService`，对应的 `BeanDefinition` 记录了类、作用域、是否懒加载等信息。
    - 默认的非懒加载单例通常在启动时完成创建、依赖注入和初始化。`singletonObjects` 缓存的是**最终对外提供的单例**，如 `userService → 实例或代理`。原来的定义仍在。
    - 取 Bean 可以按名字 `getBean("userService")`，也可以按类型 `getBean(UserService.class)`。按类型取单个 Bean 时，要能确定唯一候选。
2. 三层各管什么？

    - **Controller**（`@RestController`）接 HTTP 请求，校验参数、组装响应。
    - **Service**（`@Service`）处理业务逻辑，常在这里用 `@Transactional` 划定事务边界。
    - **Mapper / DAO** 负责读写数据库，例如 MyBatis 的 `@Mapper` 接口、Spring Data JPA 的 Repository 接口。
3. 一次请求的路径

    以查询用户的 Spring MVC 接口为例，客户端 → Nginx（可选）→ `DispatcherServlet` → Controller → Service → Mapper → 数据库。

    返回时，可以把映射数据库记录的 Entity 转成对外的 DTO / VO，再由 Jackson 等序列化成 JSON。比如用户表里有密码哈希，返回给前端的对象只保留 ID 和昵称。
4. 其他速通点

    - **IoC** 把对象的创建和管理交给容器。**DI** 是实现方式之一，比如通过构造器把 Mapper 注入 Service。
    - **AOP** 把事务、日志等通用逻辑放到业务方法之外。Spring Boot 的 AOP 自动配置默认使用 CGLIB，有接口时可设 `spring.aop.proxy-target-class=false` 使用 JDK 动态代理。见 [Spring 动态代理](#spring-动态代理)。
    - **自动配置** 以 Spring Boot 3 为例，候选类列在 `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` 中。`@ConditionalOnClass` 判断类是否存在，`@ConditionalOnMissingBean` 判断容器里是否缺少相应的 Bean。
    - **作用域** 常见的有 singleton（默认，每个容器内每个 Bean 定义共享一个实例）、prototype（每次向容器获取时新建），Web 环境还有 request 和 session。
    - **常用注解** 包括读配置的 `@Value` / `@ConfigurationProperties`、映射请求的 `@RequestMapping` 系列、处理请求体和响应体的 `@RequestBody` / `@ResponseBody`。统一处理异常可用 `@ControllerAdvice` 配合 `@ExceptionHandler`。
    - **配置优先级** 从高到低依次为命令行参数 > JVM 系统属性（`-D`）> 操作系统环境变量 > `application-{profile}.yml` > `application.yml`。这里只比较这几项，假设两个文件在同一目录且对应的 profile 已激活。

### 分布式事务

1. 什么时候才需要？

    - **先看写入能不能放进同一个本地事务。** 比如下单和扣库存都由同一数据库事务处理，通常用 Spring 的 `@Transactional` 就够了。
    - 如果订单和库存在两个服务里各自提交，订单服务的本地事务回滚，库存服务已经扣掉的库存不会自动恢复。此时才需要考虑怎么协调提交或补偿。
2. 方案速览

    | 对比项 | 2PC | 3PC | TCC | 事务消息（RocketMQ） |
    | --- | --- | --- | --- | --- |
    | 协调目标 | 原子提交 | 在特定假设下减少阻塞 | 统一确认或释放预占资源 | 本地事务结果与消息是否投递相符 |
    | 主要代价 | 可能长时间持锁 | 多一轮通信，依赖网络条件 | 要实现三个业务动作 | 要能回查，消费可能延迟或重复 |
    | 典型场景 | 支持 XA 的跨库写入 | 工程中少见 | 冻结资金、预占库存 | 下单成功后异步发通知 |
3. 2PC（两阶段提交）

    - **Prepare** 业务写入执行后，协调者问各参与者能否提交。投赞成票的参与者要记下可恢复的准备状态，保留必要的锁，等最终决定。
    - **Commit / Rollback** 协调者收齐赞成票才能决定提交。有人反对就回滚，超时仍没收齐也可以决定回滚。协调者记录决定后通知各方执行。
    - **阻塞在哪？** 已投赞成票的参与者如果联系不上协调者、又查不到最终决定，就不能擅自回滚，可能一直持锁。
4. 3PC（三阶段提交）

    - **CanCommit**（询问能否提交）→ **PreCommit**（预提交）→ **DoCommit**（正式提交）。
    - 多一轮预提交，配合超时和恢复协议，在网络延迟有界、无分区等前提下减少阻塞。网络分区时，各方仍可能做出不一致的决定。
5. TCC（Try-Confirm-Cancel）

    - **两个阶段，三个动作。** 第一阶段 Try 把一件库存从「可用」转为「冻结」。第二阶段二选一，Confirm 扣掉冻结的这一件，Cancel 把它转回可用。
    - 每个动作可用短事务完成。两阶段之间靠业务字段保留库存，避免一直持有数据库锁。
    - **空回滚** 指 Try 没执行就收到了 Cancel。此时记下取消状态，拦住迟到的 Try，避免资源被永久占住（**悬挂**）。各动作还要按事务分支做**幂等**，重试不能重复扣减或释放。
6. 事务消息（RocketMQ）

    - 以「下单成功才发通知」为例。生产者发**半消息**（消费者暂时看不到），收到 Broker 确认后再执行下单事务。事务提交就通知 Broker 投递，回滚就撤销消息。
    - **结果没传到怎么办？** Broker 会回查生产者。生产者要能凭业务 ID 从持久化记录查出这笔事务的结果。回查有上限，长期无法确认的消息可能被丢弃，要能对账补发。
    - **消息可投递不等于下游已处理成功。** 消费端要做幂等和失败重试，重试耗尽后还要排查、处理死信。
7. 本地消息表 / 最大努力通知

    - **本地消息表（Outbox）** 把订单和待发消息写进同一个本地事务。后台任务投递，收到 MQ 确认后标记已发送。若在标记前宕机，重启后可能重复投递。
    - **最大努力通知** 常用于第三方回调。通知方失败后有限次重试，接收方漏收时可主动查单或对账。
8. 选型判定

    ```mermaid
    flowchart TD
        A[多处写入] --> B{能放进同一个本地事务吗？}
        B -->|能| C[本地事务]
        B -->|不能| D{必须跨资源原子提交吗？}
        D -->|是| E[评估 XA 或调整事务边界]
        D -->|否| F{业务怎么协调？}
        F -->|先预占再确认或释放| G[TCC]
        F -->|分步提交且可以补偿| H[Saga]
        F -->|下游可异步处理| I[事务消息或本地消息表]
    ```

    - **XA** 要求各参与资源支持 XA，并能接受持锁等待。普通 HTTP 调用不会自动加入 XA 事务。**Seata AT** 在第一阶段已本地提交，普通查询可能读到中间状态。
    - **Saga** 允许每步先提交，失败后用业务操作补偿已完成的步骤。例如订酒店失败，就申请退掉已订的机票。中间状态可见，补偿也可能失败。
    - **异步通知** 可以选支持事务回查的 MQ，也可以选本地消息表。前者要能可靠查到事务结果，后者要自己负责投递和重试。
9. 三条铁律

    1. **重复消费不重复生效。** 用去重表时，把去重记录和本地业务更新放在同一事务里，提交后再确认消费成功。
    2. **对账要能修复差异。** 例如定期查出已支付但仍待付款的订单，核实后补处理。
    3. **优先缩小事务边界。** 能用一个本地事务解决，就少一次跨服务协调。

### Spring Cloud

1. 是什么

    - Spring Cloud 提供一组微服务开发工具和集成方案。单体拆成多个服务后，**怎么找到彼此、怎么调用、怎么应对故障、怎么统一入口**，都可以按需选组件解决。
    - 先选与 Spring Boot 兼容的 Spring Cloud 版本系列，再用 `spring-cloud-dependencies` BOM 统一管理依赖版本。用到 Spring Cloud Alibaba 时，还要核对它与前两者的兼容性。
2. 一条主线

    以订单服务调用库存服务为例，库存服务注册实例 → 订单服务按服务名发现实例 → 客户端负载均衡选一个 → 发起 HTTP 请求。代码写起来像调本地方法，实际要处理网络超时，重试扣库存还要防止重复扣减。
3. 组件对照

    | 能力 | 常见组件 | 说明 |
    | --- | --- | --- |
    | 注册与发现 | Nacos / Consul / Eureka | 维护服务名与实例地址的对应关系 |
    | 负载均衡 | Spring Cloud LoadBalancer | 客户端从实例列表里选一个 |
    | 服务调用 | Spring Cloud OpenFeign / Spring HTTP Service Clients | 用接口和注解声明 HTTP 请求 |
    | 熔断与降级 | Sentinel / Resilience4j | 根据调用情况暂时阻断请求，可配合降级逻辑 |
    | 网关 | Spring Cloud Gateway | 统一路由，可配置鉴权、限流、日志 |
    | 配置中心 | Spring Cloud Config / Nacos Config / Apollo | 集中管理配置，运行时刷新还要看客户端怎么接入 |

    - 例如用 Nacos 做服务发现，OpenFeign 按服务名调用，配上 Spring Cloud LoadBalancer 选实例。老项目里的 Ribbon、Hystrix、Zuul 分别对应负载均衡、熔断、网关。
4. 两个易错点

    - **熔断看调用结果，限流看流量。** 下游失败率或慢调用比例达到阈值时，熔断器暂时阻断调用，之后再放少量请求探测恢复情况。限流则控制一定时间内放行多少请求。返回兜底数据等降级行为需要另行设计。
    - **注册是登记实例，发现是查找实例。** 服务方登记 `ip:port` 等信息，消费方查询或订阅实例列表。不同注册中心维护健康状态和更新列表的方式各有不同。

### Spring 动态代理

可以把代理想成 Spring 给 Bean **套的一层壳**。调用经过这层壳时，Spring 就能在业务方法前后管事务、记日志。

在启用事务管理的 Spring 应用里，给 `UserService` 的公开方法 `save()` 标上 `@Transactional`。默认传播方式是 `REQUIRED`，外层已有事务就加入，没有就像下面这样新开一个。

```text
Controller → 代理开启事务 → UserService.save() → 代理提交或回滚这个新事务
```

- **什么情况回滚？** 默认情况下，方法向外抛出 `RuntimeException` 或 `Error` 会触发回滚。受检异常默认不触发回滚，可用 `rollbackFor` 指定。
- **为什么同类调用没生效？** 默认代理模式下，`this.save()` 绕过了代理，`save()` 上的事务规则不会单独生效。外层已有的事务仍在。

### 序列化

把对象编码成便于传输或存储的格式叫**序列化**，按约定的格式把数据还原成对象叫**反序列化**。例如服务端把用户对象转成 JSON 文本 `{"id":42}`，客户端再把它解析成自己的对象。双方约定好字段和类型即可，Java 类不必实现 `Serializable` 才能转 JSON。

### 用 IDEA 从数据表生成代码

- **表 → Java 类。** 在支持数据库工具的 IntelliJ IDEA 中，打开 Database 窗口，连接数据库，右键选中的表，依次选 Tools → Scripted Extensions → Generate POJOs，再选输出目录。
- **表 → Entity、Mapper、Service。** 可用 MyBatis-Plus 代码生成器，指定数据源、表名、包名和输出目录，按模板生成骨架。生成后检查主键、字段类型和命名映射，业务逻辑仍要自己写。

### Spring

Spring 容器管理的对象叫 **Bean**。看懂一个项目，先弄清哪些对象交给了容器、它们又是怎么装配起来的。

- `@Component` 把类标记为候选组件。`@ComponentScan` 扫描到符合条件的类后注册 Bean 定义。类在默认扫描范围之外时，可以显式指定扫描包或用 `@Import` 导入。
- `@Controller`、`@Service`、`@Repository` 都基于 `@Component`，分别标明控制层、业务层、数据访问层。启用持久层异常转换后，Spring 可把 `@Repository` Bean 抛出的受支持异常转成 `DataAccessException`。
- 也可以在 `@Configuration` 类里用 `@Bean` 方法注册对象，常用于第三方类。`@Conditional` 决定满足什么条件才注册。
- `@Autowired` 先按类型找候选。注入单个 Bean 有多个候选时，可用 `@Qualifier` 缩小范围，或用 `@Primary` 标出首选。
- 在 Spring 中，`@Resource` 未指定 `name` 时，默认先按字段名或属性名查找，没有同名 Bean 才按类型匹配。显式指定 `name` 时就按该名称查找。

- **两种后处理器**

    - `BeanFactoryPostProcessor` 在普通 Bean 实例化前读取或修改 **Bean 定义**（`BeanDefinition`）。
    - `BeanPostProcessor` 在初始化前后处理 **Bean 实例**，例如在初始化后返回 AOP 代理。

### 线程池 ThreadPool

每来一个任务就新建一个平台线程，流量一大，线程数就可能失控。线程池能复用线程，但如果只限制线程数，排队的任务仍可能耗尽内存（OOM）。要一起考虑**最多开多少线程、允许积压多少任务、超出后怎么办**。

### Redis

1. 是什么

    - Redis 是以内存为主的键值存储。值可以是 string、hash、list、set、zset 等数据结构，还支持 bitmap、HyperLogLog、stream 等。
    - 同一实例的大多数命令由主线程串行执行。一次 `INCR` 是原子的，分两次发 `GET` 和 `SET`，中间却可能插入别人的操作。
    - **持久化** 可用 RDB 快照、AOF 日志，也可以两者并用。**过期** 由 TTL 控制，键到期后读取时视为不存在，内存通过访问时删除和后台定期检查回收。
    - **淘汰** 由内存压力触发。超过 `maxmemory` 后，Redis 按 `maxmemory-policy` 处理。用 `noeviction` 时，需要新增内存的写入可能报错。

2. 使用场景

    - 多个服务实例可以共享同一份状态，例如缓存、Session、计数器。排行榜常用 zset，去重可用 set，消息队列可用 stream，延迟任务可用 zset 按执行时间排序。
    - 用计数器做固定窗口限流时，可在一段 Lua 脚本里执行 `INCR`，仅在计数变成 1 时设 `EXPIRE`。分开发送时，如果客户端在两条命令之间宕机，计数器可能一直不过期。

3. 分布式锁

    - **加锁** 用 `SET lock:order:42 <本次请求的唯一值> NX PX 30000`。键不存在时才写入，同时设置 30 秒过期，返回 `OK` 才算拿到锁。
    - **解锁或续期** 时，用 Lua 把「校验唯一值」和「删除或延长有效期」合成一次原子操作，避免动到别人新拿的锁。
    - **锁过期，代码还可能在跑。** 主从异步复制时，切主也可能丢锁。扣库存要在数据库端同时防超卖、防重复扣减。
    - 以 MyBatis 扣库存为例，先校验购买数量 `qty` 是正整数。在同一事务里，先插入扣减记录（订单明细 ID 唯一），再执行下面的更新。唯一键冲突时不再扣减，更新行数为 0 时回滚整个事务。

      ```sql
      UPDATE inventory
      SET stock = stock - #{qty}
      WHERE sku_id = #{skuId} AND stock >= #{qty}
      ```

4. 常见坑

    - **大 key** 单次操作重，**热 key** 访问过于集中。大哈希上的 `HGETALL` 或大库上的 `KEYS *` 会拖慢同一实例的其他请求。遍历键可用 `SCAN` 分批处理，结果可能重复。
    - **穿透** 是反复查不存在的数据，可短时缓存空值或用布隆过滤器。**击穿** 是热点缓存失效，大量请求同时查库，可让一个请求重建缓存。**雪崩** 是大量缓存集中失效或缓存服务不可用，可分散过期时间、限流降级。
    - **Cache Aside** 读缓存未命中就查库并回填，写入时先提交数据库事务再删缓存。删除失败要重试，并给缓存设 TTL。并发读仍可能把旧值写回，要求强一致的读要直接查权威数据源。

### 多线程

看懂 `ThreadPoolExecutor`，先记住它接任务时的顺序，再看队列选多大。

1. 七个参数

    - **核心线程数** `corePoolSize`。默认按需创建核心线程，空闲时不因超时而回收。
    - **最大线程数** `maximumPoolSize`。池内工作线程数上限，不能小于核心数。
    - **等待队列** `workQueue`。暂存任务，也可以用 `SynchronousQueue` 把任务直接交给等待接手的线程。
    - **线程工厂** `threadFactory`。负责创建线程，常用来给线程起名，方便查日志和线程栈。
    - **拒绝策略** `handler`。线程池饱和或关闭后，处理无法接收的新任务。
    - **空闲时间和单位** `keepAliveTime` / `unit`。默认只回收超出核心数的空闲线程。空闲超时设为正数后，可用 `allowCoreThreadTimeOut(true)` 让核心线程也超时回收。

2. 提交任务的顺序

    线程池运行时，工作线程数小于核心数就新建线程。达到核心数后先尝试入队，入队失败再尝试**为这个任务新建一个线程**，已达最大线程数就触发拒绝策略。

    **举个例子。** 核心数 2、最大数 4，使用容量为 2 的 `ArrayBlockingQueue`。从空池连续提交 7 个任务，假设期间没有任务完成。第 1、2 个各开一个线程，第 3、4 个排队，第 5、6 个各开一个新线程直接执行，第 7 个触发拒绝策略。可见，**先提交的任务不一定先执行**。

    `LinkedBlockingQueue` 不传容量时上限是 `Integer.MAX_VALUE`，实际很难装满。持续过载时，任务可能在队列里堆到 OOM，线程数却一直没超过核心数。

3. 四种拒绝策略

    | 策略 | 行为 |
    | --- | --- |
    | `AbortPolicy`（默认） | 抛 `RejectedExecutionException`，调用方感知失败 |
    | `CallerRunsPolicy` | 未关闭时由提交线程自己执行，减慢提交速度。已关闭则丢弃 |
    | `DiscardPolicy` | 静默丢弃新任务 |
    | `DiscardOldestPolicy` | 未关闭时移除队头任务再重试提交。已关闭则丢弃新任务。别搭配没有队头可丢的 `SynchronousQueue` |

4. 实践要点

    - `newFixedThreadPool` / `newSingleThreadExecutor` 的队列近似无界，`newCachedThreadPool` 的最大线程数是 `Integer.MAX_VALUE`。需要控制资源时，显式配置 `ThreadPoolExecutor` 的线程上限、队列容量和拒绝策略。
    - 耗时差异大的任务可分池隔离。监控队列长度、活跃线程数、等待时间和拒绝次数。
    - 平台线程数可先粗估。CPU 密集型从可用核数附近起步，I/O 密集型可试 `核数 × (1 + 等待时间 / 计算时间)`，再结合下游容量和压测调整。
    - `shutdown()` 停止接收新任务，让已提交的任务继续执行。用 `awaitTermination` 限时等待并检查返回值。`shutdownNow()` 返回尚未开始的排队任务，并尝试中断正在执行的任务。任务不响应中断，就可能继续跑。

### MyBatis

1. 整合配置

    - Spring Boot 项目引入 `mybatis-spring-boot-starter` 和数据库驱动。用 `spring.datasource.*` 配数据源，按需用 `mybatis.mapper-locations` 指定 XML 位置、`mybatis.type-aliases-package` 指定类型别名扫描包。
    - 在接口上标 `@Mapper`，或用 `@MapperScan` 指定扫描包。注入的 Mapper 是代理。用 XML 映射时，`namespace` 写接口全限定名，语句 `id` 写方法名。比如 `com.example.UserMapper.findById` 对应 `namespace="com.example.UserMapper"` 和 `<select id="findById">`。

2. 占位符 `#{}` 与 `${}`

    - **值用 `#{}` 绑定。** 默认使用 `PreparedStatement`，`WHERE id = #{id}` 会变成 `WHERE id = ?`，再单独传值。MySQL 的分页参数也可以绑定，如 `LIMIT #{offset}, #{size}`。
    - **动态列名和排序方向用白名单。** `ORDER BY #{column}` 不能把参数变成列名。可用 `<choose>` 从预先写好的 `ORDER BY created_at DESC` 和 `ORDER BY id ASC` 中选一条。
    - `${}` 会把文本直接拼进 SQL。确实要用时，只拼服务端白名单映射出的固定片段，别把请求参数原样放进 `${column}`。

3. MyBatis-Plus

    - 选用与 Spring Boot 版本匹配的 MyBatis-Plus Starter，避免再引入原生 MyBatis Starter。例如 Spring Boot 3 对应 `mybatis-plus-spring-boot3-starter`，扩展配置前缀是 `mybatis-plus.`。
    - Mapper 继承 `BaseMapper<T>` 就有常用的单表增删改查方法。用 `LambdaQueryWrapper` 和 `User::getName` 这类方法引用拼条件。复杂关联、子查询或动态 SQL 可以放到 XML 里写。
    - 分页时，在 `MybatisPlusInterceptor` 中注册 `PaginationInnerInterceptor`。从 3.5.9 起需单独引入匹配的解析器模块（如 `mybatis-plus-jsqlparser`）。调用 `userMapper.selectPage(new Page<User>(1, 10), wrapper)` 查第一页，每页 10 条，用返回对象的 `getRecords()` 取当前页数据。

### 学习

1. Java 基础
2. SQL
3. Spring Boot
4. 开发规范
5. 项目开发（分析原型图 → 设计数据库 → 编码 → 自测 → 合并代码 → 上线）
6. Linux 基础
7. Spring Cloud
8. Git
9. AI 辅助编程
10. 复现、定位和修复 Bug，做回归验证
11. ECS 云服务器的部署与运维
