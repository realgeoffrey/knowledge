# demo

## 目录

1. [【无废话】2小时带小白快速入门SpringBoot！](#无废话2小时带小白快速入门springboot)
    - [Spring 与 Spring Boot 的区别](#spring-与-spring-boot-的区别)
    - [Spring Boot 项目笔记](#spring-boot-项目笔记)

---

### [【无废话】2小时带小白快速入门SpringBoot！](https://www.bilibili.com/video/BV1Nb7W6pE4N)

0. Spring 与 Spring Boot 的区别

    这里的 Spring 指 **Spring Framework**。它用 IoC 容器管理 Bean、注入依赖，还提供 AOP、事务管理和 Spring MVC。**Spring Boot 建立在 Spring Framework 之上**，通过 Starter、自动配置和统一的启动入口，减少搭建和运行 Spring 应用时的重复工作。

    **同一个接口，换成 Spring Boot 后要改什么？**

    下面的 Controller 在两种项目中可以原样使用。

    ```java
    @RestController
    public class HelloController {
        @GetMapping("/hello")
        public String hello() {
            return "ok";
        }
    }
    ```

    收到 `GET /hello` 请求后，两边都由 Spring MVC 的 `DispatcherServlet` 把请求交给 `hello()`，再将 `ok` 写入响应体。主要差别在于**应用启动前，开发者需要配置哪些组件**。

    | 环节 | 直接使用 Spring MVC（以外部 Tomcat 为例） | 使用 Spring Boot（以默认内嵌 Tomcat 为例） |
    | --- | --- | --- |
    | 引入依赖 | 引入 `spring-webmvc`，按需选择 JSON、日志等依赖并协调版本 | Web Starter 成组引入 MVC、Jackson、Tomcat 和日志依赖。Boot 的 parent 或 BOM 统一管理清单内的版本 |
    | 注册 Web 入口 | 用 `web.xml` 或 `AbstractAnnotationConfigDispatcherServletInitializer` 注册 `DispatcherServlet` | Boot 启动内嵌 Tomcat 并自动注册 `DispatcherServlet` |
    | 找到 Controller | 用 `@ComponentScan` 或 XML 指定扫描范围 | `@SpringBootApplication` 默认扫描启动类所在包及其子包 |
    | 启用 MVC | 用 `@EnableWebMvc` 或 `<mvc:annotation-driven/>` 启用 MVC 的默认配置 | Boot 自动配置 MVC、消息转换器和静态资源映射，通常省去 `@EnableWebMvc` |
    | 启动与部署 | 常见做法是打成 WAR，部署到外部 Tomcat 的 `webapps/` | 在 IDE 运行 `main`，或用 `spring-boot-maven-plugin` 打成可执行 JAR 后运行 `java -jar demo.jar` |
    | 修改端口 | 修改外部 Tomcat 的 `server.xml` | 在 `application.properties` 中写 `server.port=9090`，或启动时传入 `--server.port=9090` |

    端口就是**约定优于配置**的例子。Boot 内嵌的 Tomcat 默认监听 `8080`，需要换端口时才写 `server.port`。

    上表对比的是两种常见部署方式。Spring Framework 没有限定打包格式。Boot 的 Servlet 应用也可以扩展 `SpringBootServletInitializer`、将容器依赖设为 `provided`，再打成 WAR 部署到兼容的外部容器。两种方式都可以把配置放在包外。

    **Starter、组件扫描和自动配置各做什么？**

    - **Starter 引入依赖**。Spring MVC 项目在 Boot 3.x 常用 `spring-boot-starter-web`，在 Boot 4.x 推荐用 `spring-boot-starter-webmvc`。
    - **组件扫描找到业务类**。Spring 扫描到 `@RestController`、`@Service` 等注解后，将对应的类注册为 Bean。上例的 `HelloController` 要在扫描范围内。
    - **自动配置按条件创建组件**。Boot 根据类路径、配置项和已有 Bean 判断哪些配置生效。例如，`@ConditionalOnClass` 检查所需的类是否存在，`@ConditionalOnMissingBean(DataSource.class)` 检查是否缺少 `DataSource` 类型的 Bean。已有自定义数据源时，即使名称不同，这条默认配置也会跳过。启动时加 `--debug` 可以查看条件评估报告。

    **接入数据库后，哪些配置还要自己写？**

    以 Spring MVC + MyBatis + MySQL 为例，直接使用 Spring 时，通常在 `@Configuration` 类或 XML 中配置 `DataSource`、`SqlSessionFactoryBean`、Mapper 扫描和事务管理器，再用 `@EnableTransactionManagement` 或 `<tx:annotation-driven/>` 启用声明式事务。

    使用 Boot 时，需另加与 Boot 版本匹配的 `mybatis-spring-boot-starter` 和 MySQL 驱动，提供 `spring.datasource.url`、`spring.datasource.username` 和 `spring.datasource.password`。满足条件后，Boot 配置数据源和事务管理器，MyBatis Starter 创建 `SqlSessionFactory` 并扫描 `@Mapper` 接口。开发者仍要编写 SQL、实现业务逻辑，并用 `@Transactional` 标明哪些操作需要一起提交或回滚。

    <details>
    <summary>排查配置问题时可查的类名（以 Spring Boot 3.x 为例）</summary>

    | 配置项 | 直接使用 Spring 时的常见配置 | 在条件评估报告中查找 |
    | --- | --- | --- |
    | Web 入口与容器 | `web.xml` 或 Java 初始化类、外部 Tomcat | `DispatcherServletAutoConfiguration`、`ServletWebServerFactoryAutoConfiguration` |
    | MVC 与 JSON | `spring-mvc.xml` 或 Java 配置、`MappingJackson2HttpMessageConverter` | `WebMvcAutoConfiguration`、`HttpMessageConvertersAutoConfiguration` |
    | 数据源与 MyBatis | `DataSource`、`SqlSessionFactoryBean`、`MapperScannerConfigurer` | `DataSourceAutoConfiguration`、MyBatis Starter 提供的 `MybatisAutoConfiguration` |
    | JDBC 事务 | 事务管理器、`@EnableTransactionManagement` | `DataSourceTransactionManagerAutoConfiguration`、`TransactionAutoConfiguration` |
    | 错误处理 | 容器的 `<error-page>` 或自定义异常解析器 | `ErrorMvcAutoConfiguration` 提供默认的 `BasicErrorController` |

    </details>

    **其他常用功能**

    - **配置与调试**　Boot 默认读取 `application.properties` 或 `application.yml`，支持多环境配置、环境变量、命令行参数和 `@ConfigurationProperties` 绑定。开发时可加 `spring-boot-devtools`，让应用在类文件变化后自动重启。
    - **日志、错误处理与测试**　默认 Starter 使用 Logback，MVC 应用提供 `/error` 处理常见错误。测试时可用 `@SpringBootTest` 加载应用上下文，或用 `@WebMvcTest` 单独测试 MVC 层。
    - **集成与监控**　按需引入 Spring Data、Spring Security 等项目的 Starter，可以简化数据访问和安全配置。引入 `spring-boot-starter-actuator` 可获得健康检查和运行指标。
    - **单体与微服务**　两种架构都可以用 Boot。Boot 负责启动每个应用，多个服务之间需要服务发现、集中配置或负载均衡时，可按需引入 Spring Cloud 的相应组件。

1. @SpringBootApplication（等价于 @SpringBootConfiguration + @EnableAutoConfiguration + @ComponentScan）

    它标记应用配置类，开启自动配置，并默认扫描该类所在包及子包下的 `@Component`、`@Controller` 等组件。类名没有要求。对于使用默认 Servlet Web starter 的独立应用，启动时会自动配置 Spring MVC 并启动内置 Tomcat。

    启动类可以放在不同的包里，但放在哪里会影响默认扫描范围。 所以，最省事的做法是把启动类放在业务代码的共同父包里。否则，应用即使启动成功，也可能漏掉某个 Controller，导致对应接口返回 404。
1. controller

    `@RestController` 组合了 `@Controller` 和 `@ResponseBody`。处理请求的方法可以直接返回响应体，Spring MVC 根据返回类型和协商出的媒体类型选择消息转换器。例如，返回字符串 `"ok"` 通常得到纯文本，返回对象并选用 JSON 转换器时才会序列化为 JSON。

    @RequestMapping("前缀")：映射请求路径前缀，可限定 method、consumes、produces。类上写前缀，方法上写具体路径。

    `@GetMapping`、`@PostMapping`、`@PutMapping`、`@DeleteMapping`、`@PatchMapping` 分别匹配 GET、POST、PUT、DELETE、PATCH 请求。例如，`@PutMapping` 等价于 `@RequestMapping(method = RequestMethod.PUT)`。

    查询参数可以写成 `@RequestParam(name = "param1", defaultValue = "") String param1`。路径 `/user/{id}` 用 `@PathVariable("id") long userId` 绑定，注解中显式指定名称后，Java 形参可以另取名。JSON 请求体用 `@RequestBody` 接收。

    @Resource @Autowired ：注入的是 Bean（如 mapper、service、DataSource），不是“数据库”。@Resource 属于 jakarta.annotation，@Autowired 属于 Spring。
1. service

    - 三层结构：请求 -> controller -> service -> mapper -> DB -> 再原路返回响应

        Controller 接收请求，Service 处理业务，Mapper 读写数据库。Mapper 可以返回实体对象，Controller 根据接口约定选择要返回的字段。

    采用“接口 + 实现类”时，在组件扫描范围内的实现类上加 `@Service`，Controller 就可以通过构造器注入该接口。需要让多次数据库操作一起提交或回滚时，可在实现类对应的公共业务方法上加 `@Transactional`。

    - impl文件夹

        @Service
1. entity 实体类

    MyBatis-Plus 默认识别名为 `id` 的主键。若表由数据库自增发号，可在字段上标注 `@TableId(type = IdType.AUTO)`。只写 `@TableId` 会沿用全局主键策略。字段名与列名不符合默认映射规则时，用 `@TableField("数据库列名")` 指定对应列。

    Jackson 的 `@JsonFormat` 控制 JSON 格式，例如用 `@JsonFormat(pattern = "yyyy-MM-dd")` 指定日期字段的格式。
1. 环境配置

    激活 `dev` 环境时，在 `application.properties` 中写 `spring.profiles.active=dev`，在 `application.yaml` 中写 `spring.profiles.active: dev`。要激活 `prod`，将示例中的 `dev` 换成 `prod`。
1. Mybatis、Mybatis-Plus 持久层 mapper

    @TableName("表名") 定义实体类对应数据库表名

    MyBatis Spring Boot Starter 默认在启动类所在包及子包中查找标有 `@Mapper` 的接口，并将其注册为可注入的 Bean。

1. 配置 config

    1. Mybatis配置

        Mapper 分布在多个包时，可以在配置类上用 `@MapperScan({"com.example.order.mapper", "com.partner.mapper"})` 指定扫描范围。显式配置会替代 Starter 的默认扫描，因此要覆盖所有需要扫描的 Mapper 包。按包扫描时，接口可以省略 `@Mapper`。

        @Configuration：标记当前类是配置类，可配合 @Bean 注册组件。

    @Component
1. lombok

    @Data：生成所有字段的 getter/setter、toString()、equals()、hashCode()，以及 RequiredArgsConstructor（对无 final/@NonNull 字段的类等价于无参构造）。

    @NoArgsConstructor 无参

    @AllArgsConstructor 有参
1. handler

    @RestControllerAdvice
1. aspect

    @Aspect：标记一个类是切面。

    @Before：切面里的一个通知（Advice）方法——表示"在目标方法执行之前执行"这段逻辑。e.g. `@Before("execution(* com.example.demo.controller.*.*(..))")`。还有 @Around @After @AfterReturning @AfterThrowing
- RBAC（Role-Based Access Control，基于角色的访问控制） 通过角色来管理权限。它回答的是“这个用户可以做什么？”

    用户 → 角色 → 权限（权限 = 资源 + 操作）。例如，在订单系统里：

    角色	拥有的权限

    客服	查看订单

    财务	查看订单、审批退款

    核心是用户-角色、角色-权限两条关联关系；复杂场景再加角色继承（RBAC1）和互斥约束（RBAC2）。
- 权限管理系统：一套完整的系统，含认证、授权、菜单/资源管理、数据权限、组织架构、审计日志等。

    RBAC 只是其中“授权”部分常用的一种模型。二者在角色、权限、用户-角色/角色-权限上重合；认证、数据权限、组织、审计等超出 RBAC。若只做“用户 → 角色 → 菜单/按钮”，基本就是 RBAC 的落地。
- 认证：你是谁，登录验证身份。授权：你能做什么，权限判断操作范围

### 1
