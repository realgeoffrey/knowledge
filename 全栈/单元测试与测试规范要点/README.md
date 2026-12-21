# 单元测试与测试规范要点

这篇把 Kent Beck、Feathers、Fowler、Google SWE / TotT、P3C 等不同来源的做法放在一起。拿「满 100 减 10」举例。99、100、101 分别该付多少？把判断从 `if` 换成策略类，测试还过吗？下面的配比和覆盖率是经验值或手册建议。

## 目录
1. [关键词解释](#关键词解释)

    1. [原则与缩写](#原则与缩写)
    1. [策略与形态](#策略与形态)
    1. [写法与结构](#写法与结构)
    1. [测试替身（Test Double）](#测试替身test-double)
    1. [测点框架](#测点框架)
    1. [可测性与特殊手法](#可测性与特殊手法)
    1. [质量与流程](#质量与流程)
1. [好测试的标准](#1-好测试的标准)
1. [测试策略](#2-测试策略)
1. [单元测试怎么写](#3-单元测试怎么写)

    1. [边界](#边界)
    1. [结构](#结构)
    1. [替身](#替身)
    1. [测点顺序](#测点顺序)
    1. [数据与设计](#数据与设计)
    1. [P3C 补充（Java 团队常用）](#p3c-补充java-团队常用)
1. [覆盖率、Flaky、流程](#4-覆盖率flaky流程)
1. [红旗（危险信号）](#5-红旗危险信号)
1. [速记](#6-速记)
1. [主要出处（便于深挖）](#7-主要出处便于深挖)

---

## 关键词解释

### 原则与缩写

| 关键词 | 解释 |
|---|---|
| **Unit Test（单元测试）** | 隔离验证一小段逻辑。通常测方法或类，古典派也可测一段可观察行为。真实数据库、网络、文件另分套件 |
| **FIRST** | Fast 跑得快，Independent / Isolated 互不依赖，Repeatable 换环境也可重复，Self-validating 自动判定，Timely 及时写 |
| **AIR** | P3C 的 Automatic、Independent、Repeatable。靠断言判定，不靠 `System.out` 目测。用例不互调、不依赖顺序或外部环境 |
| **四支柱**（Khorikov） | 防回归、抗重构、反馈快、可维护。多测几层能发现协作问题，也可能跑得慢 |
| **测行为不测实现** | 看返回值、状态、异常和对外副作用。只换内部步骤，行为没变，测试就该通过 |
| **Clear / Complete / Concise / Resilient** | Google SWE / TotT 讲清晰、自洽、简洁、经得起改动。Fidelity / Resilience / Precision 看能不能抓缺陷、少误报、定位准 |
| **DAMP 与 DRY** | 测试偏重 Descriptive And Meaningful Phrases。关键输入宁可重复也要看得见，杂项交给 helper 去重。生产代码仍重 DRY |
| **Hermetic（密封）** | 测试自给自足，不依赖共享可变环境或执行顺序。范围越大越难做到 |

### 策略与形态

| 关键词 | 解释 |
|---|---|
| **测试金字塔** | Mike Cohn / Fowler 主张多写快单测，适量集成，少量 E2E。越往上通常越慢、越脆 |
| **冰淇淋甜筒** | E2E、UI 过多，单测太少，慢且难维护 |
| **沙漏** | 两头多，中间缺集成，容易漏掉协作问题 |
| **Testing Trophy** | Kent C. Dodds 从前端、JS 的投入回报看，静态检查 → 单测 → 集成（最多）→ 少量 E2E |
| **Testing Honeycomb** | Spotify 微服务重 Integration，启动本服务验证交互点。内部复杂逻辑才测 Implementation Detail，尽量避免依赖别的服务也跑对的 Integrated |
| **Feathers 规则** | 碰数据库、网络、文件，不能跟其他单测并行，或要改环境才能跑，任一命中就跟单测分套件 |
| **Google 测试尺寸** | Small 单进程、无阻塞 I/O，Medium 可多进程或用 localhost，Large 可跨机或连外部系统。尺寸按资源限制，范围看测了几层 |
| **E2E** | End-to-End 模拟用户走完整流程。慢、贵、容易不稳定，留给关键路径 |
| **集成测试** | 验证组件协作或真实依赖边界。一般比单测慢，比 E2E 窄。各团队定义不一，写清测到哪一层 |
| **契约测试（Contract Test）** | 验证双方约定的请求、响应或消息。消费者驱动契约（CDC）是其中一种。以 Pact 为例，消费者测试生成契约，提供方再用自己的实现验证它，能发现已覆盖交互中的不兼容改动。[Pact 验证流程](https://docs.pact.io/getting_started/how_pact_works) |

### 写法与结构

| 关键词 | 解释 |
|---|---|
| **SUT** | System Under Test，被测对象跑真实逻辑。慢、有副作用、难控制的依赖可用替身 |
| **AAA** | Arrange–Act–Assert，即准备 → 执行 → 断言。用 Given–When–Then 描述场景时，前提、动作和预期可以分别对应这三步。同一场景可有多条断言 |
| **一测一场景** | 失败时能马上说出哪条业务规则坏了 |
| **Happy Path** | 合法输入的成功路径，另补边界和失败场景 |
| **副作用（Side Effect）** | 返回值之外还能观察到什么，如写库、发消息、改状态、调外部 API |
| **魔法值** | 看不出含义的数字或字符串。取个能说明场景的名字 |
| **Fixture / Builder / Object Mother** | Fixture 是初始数据和环境。后两种用来构造测试数据，关键输入留在用例里 |
| **beforeEach / beforeAll** | 每条用例前初始化 / 整套前初始化一次。共享可变状态容易让用例互相影响，单测常用前者 |
| **表驱动 / 参数化** | 同一规则多组输入输出用表格或 JUnit `@ParameterizedTest`。无关场景分开写 |
| **状态验证和交互验证** | 看结果或状态更抗重构。只有调用本身属于契约时才 `verify` |
| **Sociable / Solitary** | 前者跟真实协作者一起跑，后者用 Stub、Fake 或 Mock 隔离协作者 |

### 测试替身（Test Double）

| 关键词 | 解释 |
|---|---|
| **Test Double** | 测试中替代真实依赖的统称（xUnit Patterns / Meszaros）。 |
| **Dummy** | 只占参数位置，不提供行为，如 `null`、空对象 |
| **Stub** | 预设返回值或异常，给被测对象提供间接输入。通常不查调用次数 |
| **Spy** | 记录调用，执行后查参数和次数。像能查询的 Stub，不一定包装真实对象。部分模拟另叫 partial mock |
| **Mock** | 事先约定期望调用、参数、次数。查得过细容易绑住实现 |
| **Fake** | 能跑的简化实现，如内存 Repository，只实现测试需要的行为 |
| **古典派（Detroit/Classical）** | 按行为划单元，隔离用例，保留真实协作，换掉会让用例互相干扰的共享依赖 |
| **伦敦派（London/Mockist）** | 隔离到类，常用 Mock 替换协作者。粒度细，也容易过度指定实现 |

### 测点框架

| 关键词 | 解释 |
|---|---|
| **BCDE** | P3C：**B**order 边界（循环边界、特殊值、时间点、顺序等）；**C**orrect 正确输入；**D**esign 结合设计/契约；**E**rror 非法与异常路径。 |
| **RIGHT-BICEP** | Pragmatic Unit Testing：结果是否 Right；边界；反向关系；交叉检查；错误条件；性能特征等。 |
| **CORRECT** | 边界口诀：Conformance 格式、Ordering 顺序、Range 范围、Reference 引用、Existence 有无、Cardinality 多少、Time 时间。 |
| **等价类 / 边界值** | 经典黑盒：每类代表值 + 边界内侧外侧；与 CORRECT / Border 互补。 |

### 可测性与特殊手法

| 关键词 | 解释 |
|---|---|
| **依赖注入（DI）** | 把数据访问对象、时钟、随机数生成器、客户端等通过构造器或方法参数传入，单测时就能换成替身。 |
| **Humble Object** | 难测的 UI/框架边界变薄，逻辑抽到可单测的纯模块。 |
| **特性化测试（Characterization）** | 记录遗留代码当前可观察的行为，为重构提供基线。可用普通断言，也可用 Golden Master / Approval 比对已确认的输出。 |
| **属性测试（Property-based）** | 用生成数据验证不变量（如「序列化再反序列化等价」）；补全手工用例盲区，不替代例证测试。 |
| **快照测试** | 将输出与已确认的快照比对，适合 UI 或结构化文档。时间戳等易变字段先固定，更新快照前逐项核对差异。 |

### 质量与流程

| 关键词 | 解释 |
|---|---|
| **覆盖率** | 行、语句或分支执行了多少。看分支、条件通常比只看行数更能发现漏测。断言弱，覆盖率再高也可能测了个寂寞 |
| **变异测试（Mutation）** | 对生产代码做小改动，看测试会不会失败。变异体存活，先查有没有漏测或断言过弱，再看改动前后的行为是否本就等价 |
| **Flaky** | 同样代码时过时不过。可先隔离（quarantine）保护主线，重试只能救急 |
| **TDD** | Red → Green → Refactor。可从内部单元往外做（Inside-out），也可从验收往里做（Outside-in、ATDD） |
| **TDD 三定律**（Uncle Bob） | 有失败测试才写生产代码。测试只写到刚好失败，生产代码只写到刚好通过 |
| **弱断言** | 只验非空、没抛异常或笼统捕获 `Exception`，证明不了具体行为 |
| **窄断言和宽断言** | 通常只验场景相关字段。整对象比较留给少数要固定契约结构的用例 |
| **伪单测** | 名叫单测，却要启动容器或真实中间件，慢且不稳 |
| **抗重构** | 行为没变，只改内部结构，测试仍通过 |
| **测试含逻辑** | 期望值直接写清楚，别拿分支、循环或复杂计算再实现一遍业务 |

---

## 1. 好测试的标准

「满 100 减 10」至少有两种改法。把 `>=` 误写成 `>`，100 元这条测试应该失败。把优惠计算拆到另一个类，结果没变，测试就该照常通过。前者防回归，后者抗重构。

用例还要跑得快、互相独立、结果稳定、自己判对错。看一眼输入和预期就懂规则，它也能当文档。

---

## 2. 测试策略

```text
        E2E / UI     ← 极少
      集成 / 服务     ← 适量
    单元 / 窄范围     ← 大量   （金字塔）
```

| 语境 | 经验配比 / 形态 |
|---|---|
| Google《Software Engineering at Google》第 11 章 | 窄范围单测、中范围集成、E2E 的用例数约 80%、15%、5%。Small、Medium、Large 另按资源划分 |
| 微服务（Spotify） | 多测本服务边界，少依赖其他服务同时在线 |
| 前端组件树（Dodds） | 多测组件真实协作，前面加静态检查，关键路径用 E2E |
| 套件划分 | 按 Feathers 规则分开外部依赖，CI 先跑快套件 |

---

## 3. 单元测试怎么写

### 边界

| 做 | 不做 |
|---|---|
| 测局部行为；真实 SUT，按需替换依赖 | 当联调；真实 DB/MQ/HTTP/墙钟/随机源 |
| 测试与生产目录分离（如 `src/test/java`） | 起重量级容器只验局部 if/else |
| 注入可控的时钟、随机数生成器 | 测试里靠 `sleep` 或读系统时钟碰运气 |

### 结构

- **AAA**　准备 100 元订单 → 触发一次结算 → 断言应付 90 元。别用生产代码里的优惠公式再算一次预期。
- 类名如 `XxxTest`，方法名用 `method_should_expected_when_state` 或行为句。`test1` 失败时看不出是哪条规则。
- 成功看结果或状态，失败查约定异常，对外发送消息可验交互。私有逻辑通过公开行为测，难测先改设计。

### 替身

| 通常替身 | 通常不 Mock |
|---|---|
| Repository、RPC、缓存、MQ、Clock、IO、随机源 | DTO、枚举、值对象、纯函数、SUT 自身 |

一个内存 Fake 能解决，就别堆 Mock。只有交互本身是契约时才 `verify`。

>e.g. 优惠没算对，看应付金额。支付超时重试，约定两次都带同一个幂等键，就查两次请求带的键。至于第二次会不会真的扣款，还得验证支付方如何处理重复请求。

### 测点顺序

主路径 → 边界（99、100、101 元分别付 99、90、91 元）→ 非法输入 → 依赖失败 → 副作用。用 CORRECT、BCDE、RIGHT-BICEP 查漏项。

**金额精确到分，就测门槛上下各一分。** 假设 `Price.payable(int amount)` 是已有的静态方法，入参和返回值都用分，满 100 元只减一次 10 元。在已引入 JUnit Jupiter（含 `junit-jupiter-params`）的项目里，每行参数独立跑一次。

```java
import static org.junit.jupiter.api.Assertions.assertEquals;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

class PriceTest {
    @ParameterizedTest
    @CsvSource({"9999, 9999", "10000, 9000", "10001, 9001", "20000, 19000"})
    void 满一百减十且只减一次(int amount, int expected) {
        int actual = Price.payable(amount);
        assertEquals(expected, actual);
    }
}
```

>单独试时，在同包建一个 `Price` 类，写 `static int payable(int amount) { return amount >= 10000 ? amount - 1000 : amount; }`。如果改成「每满 100 减 10」，前三行预期都不变。200 元这行才会变成付 180 元。

### 数据与设计

Builder 里放无关默认值，金额和门槛留在用例里。少用共享初始化。不好测就先注入依赖，或把逻辑从 UI、框架里拆出来。

### P3C 补充（Java 团队常用）

- 用例间禁止互相调用、禁止依赖执行顺序
- P3C 通常测到方法，最宽到类，跨类或跨系统算集成。古典派按行为划分，进程内多类协作可进快套件。跨进程或真实外部依赖仍按 Feathers 分开跑。
- 核心增量代码应及时补测并通过
- 为可测避免：构造器过重、过多全局/静态、过多外部依赖、过深嵌套条件（宜卫语句/策略等）

---

## 4. 覆盖率、Flaky、流程

只测 99.99 元和 100.01 元，`if (amount >= 10000)` 的两个分支都跑过了。把 `>=` 改错成 `>`，两条测试还是绿的。补上刚好 100 元这一条，分支覆盖率没变，漏掉的错误却能抓住了。

| 主题 | 共识 |
|---|---|
| 覆盖率 | P3C 推荐语句覆盖率达到 70%，核心模块语句与分支均达到 100%；勿为数字写空测 |
| 变异测试 | 检验断言是否真能抓缺陷；适合核心域补强 |
| Flaky | 先留住失败输入、随机种子和执行顺序。单独跑、整套跑、并行跑，逐项排查时钟、共享状态和外部依赖。临时隔离后也要继续跑并跟踪修复 |
| TDD | Red → Green → Refactor（可选但经典） |
| 补测步骤 | 契约/行为 → 测点清单 → AAA → 自检隔离、可读、有无逻辑/弱断言 |
| 遗留代码 | 先特性化/关键路径锁定，再重构；不必一次性追求高覆盖 |

---

## 5. 红旗（危险信号）

- **换顺序就失败**，查共享可变 Fixture、时钟和真实外部依赖。
- **一重构就红一片**，查私有方法、过多 `verify`、整对象断言。
- **改坏业务还是绿**，查弱断言、照抄业务逻辑算期望值、一条用例塞多个场景。
- **CI 越跑越慢**，查为局部判断起容器、E2E 过多、Flaky 全靠重试。

---

## 6. 速记

>给什么条件，做一次什么操作，应该看到什么结果？再反过来问，写错规则能抓住吗，只换写法还能过吗？

---

## 7. 主要出处（便于深挖）

| 主题 | 来源 |
|---|---|
| FIRST / TDD 定律 | Clean Code；Uncle Bob |
| Feathers 规则 | Michael Feathers，[A Set of Unit Testing Rules](https://www.artima.com/weblogs/viewpost.jsp?thread=126923) |
| 金字塔 | Cohn；Fowler bliki |
| 四支柱 / 古典vs伦敦 | Khorikov，[Unit Testing Principles, Practices, and Patterns 图解](https://khorikov.org/files/infographic.pdf) |
| Test Double 术语 | Meszaros *xUnit Test Patterns* |
| AIR / BCDE / 覆盖率建议 | [阿里巴巴 Java 开发手册（P3C，黄山版）](https://github.com/alibaba/p3c/blob/master/Java开发手册%28黄山版%29.pdf) |
| 经验配比、尺寸、清晰测试 | [*Software Engineering at Google*，第 11 章](https://abseil.io/resources/swe-book/html/ch11.html)；Testing Blog / TotT |
| Honeycomb | Spotify Engineering《Testing of Microservices》 |
| Trophy | Kent C. Dodds |
| RIGHT-BICEP / CORRECT | *Pragmatic Unit Testing* |
