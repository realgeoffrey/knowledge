# 概念速通

## 目录

1. [spring boot](#spring-boot)
1. [分布式事务](#分布式事务)
1. [springcloud](#springcloud)
1. [springboot动态代理](#springboot动态代理)

---

### spring boot

#### 1. 启动时到底"扫描成了什么 map"
- `@SpringBootApplication` = `@ComponentScan` + `@EnableAutoConfiguration` + `@SpringBootConfiguration`，默认扫描启动类所在包及子包下的组件。
- 第一步不是直接 new 对象，而是**注册 BeanDefinition**：存进 `beanDefinitionMap`，key = beanName，value = BeanDefinition（类信息、作用域、是否懒加载、构造参数等）。
- 第二步才是**实例化**：默认单例 + 非懒加载，所以启动时就把对象建好，放进 `singletonObjects`，key = beanName，value = 对象实例。
- 因此取 Bean 有两种方式：按名字 `getBean("userService")`、按类型 `getBean(UserService.class)`；`@Autowired` 走的是按类型匹配（多个候选可用 `@Qualifier` / `@Primary`）。
- 注意：map 的 key 是 **beanName**（如 `userService`），注册阶段的 value 是 **BeanDefinition**，实例化后 `singletonObjects` 里才是对象。

#### 2. 三层结构
- **controller**：接 HTTP 请求，做参数校验、组装返回；`@RestController`。
- **service**：业务逻辑、事务边界；`@Service`、`@Transactional`。
- **mapper / dao**：持久层，写 SQL 或调用 ORM；MyBatis 用 `@Mapper`，JPA 用 `Repository`。
- **entity**：与表结构对应的对象（`@Entity` / POJO）；对外一般再用 DTO / VO，避免直接暴露表结构。
- 依赖方向单向：controller → service → mapper → DB，不要反向调用。

#### 3. 一次请求的路径
nginx → controller → service → mapper → DB；返回时 entity → DTO/VO → JSON（Jackson 序列化）。

#### 4. 其他速通点
- **IoC**：对象的创建和生命周期交给容器；**DI**：依赖由容器注入，不自己 `new`。
- **AOP**：`@Aspect` + 切点，事务/日志/权限常用；Spring Boot 默认用 CGLIB，有接口也可配置 JDK Proxy。**同类内部直接互调不走代理**，被调方法的事务注解不生效，外层已有的事务仍在。
- **自动配置**：`@EnableAutoConfiguration` 读取 `META-INF/spring/….AutoConfiguration.imports`，配合 `@ConditionalOnClass`、`@ConditionalOnMissingBean` 等条件装配。
- **作用域**：singleton（默认）、prototype、request、session。
- **常用注解**：`@Configuration` / `@Bean`、`@Component`、`@Value` / `@ConfigurationProperties`、`@RequestMapping` 家族、`@RequestBody` / `@ResponseBody`、`@ControllerAdvice` 全局异常。
- **常见配置优先级**（配置文件在同一目录）：命令行参数 > 环境变量 > `application-{profile}.yml` > `application.yml`。

### 分布式事务

#### 1. 边界：什么时候才需要
- **单机单库**：通常用 `@Transactional`，靠数据库 ACID，不叫分布式事务。
- **跨库 / 跨服务**：多处写入需要协调一致时，才考虑分布式事务。
- 第一原则：**能在一个库内解决的，绝不引入分布式事务**（先拆边界、再谈协议）。

#### 2. 方案速览

| | 2PC | 3PC | TCC | 事务消息 MQ |
| --- | --- | --- | --- | --- |
| 一致性 | 原子提交 | 有条件的原子提交 | 业务层协调 | 最终一致 |
| 阻塞 | 可能长时间持锁 | 有条件地减少阻塞 | 预占业务资源 | 不等下游消费 |
| 侵入性 | 低 | 低 | 高（三套接口） | 低 |
| 开销 | 两阶段协调 | 多一轮通信 | 预占 + 确认或释放 | 异步投递 + 回查 |
| 依赖 | 支持两阶段提交（如 XA） | 支持三阶段协议 | 自研 / Seata TCC | MQ 支持事务消息（RocketMQ） |
| 落地 | 跨库事务（如 Seata XA） | 工程中少见 | 支付 / 资金 / 库存预占 | 订单 / 通知类最常见 |

#### 3. 2PC（两阶段提交）
- 角色：**协调者** + 多个**参与者**。
- 阶段一 **Prepare**：询问并执行但不提交，写 undo/redo 日志、**占住资源锁**，返回 yes/no。
- 阶段二 **Commit/Rollback**：全 yes 才提交，有一个 no 就全回滚。
- 缺陷：**同步阻塞**。协调者失联或二阶段断网时，已 Prepare 的参与者可能一直持锁，等恢复后按同一决定提交或回滚。

#### 4. 3PC（三阶段提交）
- **CanCommit**（询问能否提交）→ **PreCommit**（预提交）→ **DoCommit**（正式提交）。
- 改进：多了预提交阶段，配合**超时和恢复协议**，在网络延迟有界、无分区等前提下减少阻塞。
- 局限：网络分区下仍可能**导致不一致**，还多一轮 RPC。
- 结论：**教材和面试常见，工程上少用**。

#### 5. TCC（Try-Confirm-Cancel）
- 业务层两阶段、三个动作：**Try 预占资源**（冻结金额 / 预扣库存）→ **Confirm 确认**（真正扣减）或 **Cancel 释放**（解冻回滚）。
- 用**业务字段预占资源**，避免长时间持有数据库锁；代价是每个服务都要写三套接口。
- 三个必须处理的坑：**空回滚**（Try 没执行就来了 Cancel）、**悬挂**（Cancel 先到、Try 后到）、**幂等**（重复 Confirm/Cancel）。
- 适用：支付、账务、机票/酒店库存预占等**能预占、能释放**的场景。

#### 6. 事务消息（RocketMQ）
- 解决：「**本地事务**」和「**发消息**」的最终一致性。
- 流程：① 发**半消息**（对消费者不可见）→ ② 执行本地事务 → ③ 按结果 commit（可见）/ rollback（丢弃）→ ④ 结果未知时 Broker **回查**生产者本地事务状态。
- 关键点：**不保证下游消费成功** → 消费端必须幂等，并配重试 + 死信队列。
- 前提：MQ 支持事务消息；业务能接受最终一致；本地事务状态可查询。

#### 7. 本地消息表 / 最大努力通知
- **本地消息表**：业务表和消息表同库同事务落库，再由定时任务扫描投递，失败重试。
- **最大努力通知**：有限次数重试 + 对账，可能丢，适合支付回调、第三方通知。

#### 8. 选型判定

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

#### 9. 三条铁律
1. **消费端必须幂等**（唯一键 / 状态机 / 去重表）——比选哪个协议更重要。
2. **必须有对账与补偿兜底**（定时扫描差异并修复），没有兜底的“最终一致”就是“最终不一致”。
3. **优先缩小事务边界**：能落一个库就一个库，分布式事务是最后手段。

### springcloud

#### 1. 是什么
- 一组**微服务治理组件 + 自动配置**，包括官方实现和第三方集成（Netflix / Alibaba 等）。
- 解决的问题：单体拆成多服务后，**怎么找到彼此、怎么调、怎么扛住故障、怎么统一入口**。
- 按需引入 starter，不必全开；**Spring Cloud 版本必须和 Spring Boot 对齐**。

#### 2. 一条主线
注册（谁在线）→ 发现（拿 ip:port）→ 负载均衡（选一个）→ 调用（像调本地方法）。另有熔断/限流（别被打垮）、网关（统一入口）、配置中心（集中改配置）。

#### 3. 组件对照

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

#### 4. 两个易错点
- **熔断 ≠ 限流**：熔断 = 下游失败率超阈值，**快速失败 + 降级**（别打它了）；限流 = 自己扛不住，**少放些进来**（QPS 控制）。
- **注册是上报，发现是获取实例列表**：服务启动上报 `ip:port` + 心跳；消费方拉取实例列表并在本地缓存，配合负载均衡选实例。

### springboot动态代理

#### 1. 用“明星 + 经纪人”理解
- 你写的 `UserService` = **明星本人**；Spring = **经纪公司**。
- 要不要配**经纪人（代理对象）**，看这个 Bean 有没有命中已启用的增强规则。
  - **事务** → 开启事务管理后，给公开方法 `save()` 加上 `@Transactional`。
  - **日志** → 用 `@Aspect` 声明日志切面，切点按包名匹配，`UserService` 没写增强注解也能被代理。
- 假设外层没有事务，别人通过 `@Autowired` 拿到经纪人，调用 `userService.save()` 时就这么走。
  ```text
  你 → 经纪人.save() →【开事务】→ 明星.save() →【提交 / 回滚】→ 返回
  ```
  你只写了一行调用。如果还命中了日志切点，经纪人就顺手把日志也记了。
- “动态”指代理类由 Spring 在**运行时生成**，你不用手写 `UserServiceProxy.java`。Spring AOP 就靠代理在方法前后加逻辑。

#### 2. 一个类只配一个经纪人吗？
- **同一个类，两个 Bean** → 注册成两个单例 Bean，都命中切点，就各有一个代理实例。
- **同一个 Bean，多处注入** → 同一容器里，一个单例 Bean 被代理后，各处拿到的都是同一个代理。
- 代理和目标是**两个不同实例**。调用方找经纪人，经纪人再找本人。

#### 3. 启动时的关键一步：BeanPostProcessor
1. 扫描注解，注册 `BeanDefinition`（此时还没有对象）。
2. 实例化原始对象（target）。
3. `BeanPostProcessor` 判断要加哪些增强。
   - 事务、缓存、切面 → `AbstractAutoProxyCreator` 的子类匹配增强规则，按需创建代理。
   - `@Async` → 用 `@EnableAsync` 开启异步后，默认由 `AsyncAnnotationBeanPostProcessor` 给已有代理加异步增强，或新建代理。
4. 单例 Bean → 有代理就把代理放进 `singletonObjects`，否则放原始对象。`prototype` 不进这个缓存。

- 调试时用 `AopUtils.isJdkDynamicProxy(bean)` / `AopUtils.isCglibProxy(bean)` 判断代理方式。

#### 4. 两种代理方式

| | JDK 动态代理 | CGLIB |
| --- | --- | --- |
| 原理 | `Proxy.newProxyInstance` 生成实现**接口**的代理类 | 生成目标类的**子类**，重写方法 |
| `final` 限制 | 走接口调用，目标实现方法是 `final` 也能拦截 | `final` 类不能继承，`final` 方法不能重写 |
| `@Transactional` 方法 | 代理接口声明的 `public` 方法 | 可重写的 `public` 方法，Spring 6.0 起默认也支持 `protected` 和包可见方法 |

- Spring Boot 2.x 起，AOP 自动配置默认用 **CGLIB**。
- 设 `spring.aop.proxy-target-class=false` → 有合适接口时优先用 **JDK**，没接口的普通类仍用 **CGLIB**。
- JDK 代理按**接口**注入，按实现类注入可能找不到 Bean。

#### 5. 一次调用链
调用方 → 代理对象 → 拦截器链（事务 / 日志 / 权限 / 缓存）→ 目标方法 → 返回。

#### 6. 高频坑
- **同类内部调用不走代理**。`this.a()` 或直接 `a()` 不会触发 `a()` 上的 `@Transactional` / `@Async`，外层已有的事务仍在。
  - **优先拆 Bean** → 把 `a()` 放到另一个 Bean，通过注入的代理调用。
  - 用 `AopContext.currentProxy()` → 先在配置类上加 `@EnableAspectJAutoProxy(exposeProxy = true)`，当前线程还得经由该代理进入，否则会抛 `IllegalStateException`。
- **方法能不能拦截**？`private` / `static` 都不行，`final` 看代理方式（见上表）。
- **事务何时回滚**？默认抛出 `RuntimeException` / `Error` 时回滚，受检异常默认不回滚。
- 代理不改变作用域。`prototype` 直接注入单例时，也只在创建单例时注入一次。
