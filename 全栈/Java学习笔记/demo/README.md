# demo

## 目录
1. [【无废话】2小时带小白快速入门SpringBoot！](#无废话2小时带小白快速入门springboot)
1. [一小时带你从0到1实现一个SpringBoot项目开发](#一小时带你从0到1实现一个springboot项目开发)

---

### [【无废话】2小时带小白快速入门SpringBoot！](https://www.bilibili.com/video/BV1Nb7W6pE4N)

0. <details>
    <summary>用 Spring Boot 能省哪些配置？</summary>

    以 Spring MVC + MyBatis 项目为例。

    | 环节 | 只用 Spring 时通常要做的事 | Spring Boot 简化了什么 |
    | --- | --- | --- |
    | 依赖管理 | 分别引入 MVC、JSON、日志等依赖，协调版本 | Web Starter 一次引入这些依赖，Boot 的 parent 或 BOM 统一管理版本 |
    | 组件扫描 | 用 `@ComponentScan` 或 XML 指定扫描范围 | `@SpringBootApplication` 默认扫描启动类所在包及子包 |
    | Web 配置 | 注册 `DispatcherServlet`，用 `@EnableWebMvc` 或 XML 启用 MVC | 自动注册 `DispatcherServlet`，启用 MVC 并配置 JSON 转换器 |
    | 配置文件 | 指定配置文件的位置和加载方式 | 默认读取 `application.properties` 或 `application.yml`，支持按环境加载 |
    | 数据库与事务 | 配置数据源、事务管理器，启用声明式事务 | 引入 JDBC Starter 和驱动，填写连接信息后，Boot 自动配置数据源和事务管理 |
    | MyBatis | 创建 `SqlSessionFactory`，配置 Mapper 扫描 | MyBatis Starter 根据数据源创建 `SqlSessionFactory`，默认扫描 `@Mapper` 接口 |
    | 启动部署 | 使用外部 Tomcat 时，需安装容器、配置端口、部署 WAR | 默认内嵌 Tomcat，运行 `main` 或 `java -jar demo.jar` 即可，改端口只需设置 `server.port` |

    接口、业务和 SQL 还得自己写。哪些操作要一起提交或回滚，用 `@Transactional` 等划清范围。

    </details>
1. `@SpringBootApplication` 组合了 `@SpringBootConfiguration`、`@EnableAutoConfiguration`、`@ComponentScan`。

    类名随意，位置很重要。启动类放在业务代码的共同父包里，默认才能扫到下面的 `@Component`、`@Controller` 等组件。漏了 Controller，应用能启动，接口却可能返回 404。默认 Servlet Web Starter 的独立应用会自动配置 MVC 并启动内嵌 Tomcat。
1. controller

    - `@RestController` = `@Controller` + `@ResponseBody`。MVC 按返回类型和协商出的媒体类型选转换器。返回 `"ok"` 通常是纯文本，返回对象并选中 JSON 转换器才转 JSON。
    - 类上写 `@RequestMapping("前缀")`，方法上写具体路径。还可限定 `method`、`consumes`、`produces`。
    - `@GetMapping`、`@PostMapping`、`@PutMapping`、`@DeleteMapping`、`@PatchMapping` 按 HTTP 方法匹配。如 `@PutMapping` 等价于 `@RequestMapping(method = RequestMethod.PUT)`。
    - 查询参数用 `@RequestParam(name = "param1", defaultValue = "") String param1`。没传和传 `?param1=` 都得到空串。要区分两者，可去掉 `defaultValue` 并写 `required = false`，默认绑定下没传得到 `null`。路径 `/user/{id}` 用 `@PathVariable("id") long userId`，写明 `id` 后形参可另取名。JSON 请求体用 `@RequestBody`。
    - `@Resource` 来自 jakarta.annotation，`@Autowired` 来自 Spring。注入的是 mapper、service、DataSource 等 Bean，数据库本身在应用外。
1. service

    Controller 接请求 → Service 处理业务 → Mapper 读写数据库。Mapper 可返回实体，Controller 按接口约定挑字段返回。

    接口和实现分开时，`impl/` 下的实现类标 `@Service` 并纳入扫描，Controller 就能用构造器注入接口。几次数据库操作要一起提交或回滚，就在实现类的公共业务方法上标 `@Transactional`。
1. entity 实体类

    MyBatis-Plus 默认识别名为 `id` 的主键。若表由数据库自增发号，可在字段上标注 `@TableId(type = IdType.AUTO)`。只写 `@TableId` 会沿用全局主键策略。字段名与列名不符合默认映射规则时，用 `@TableField("数据库列名")` 指定对应列。

    Jackson 的 `@JsonFormat` 控制 JSON 格式，例如用 `@JsonFormat(pattern = "yyyy-MM-dd")` 指定日期字段的格式。
1. 环境配置

    在通用的 `application.properties` 写 `spring.profiles.active=dev`，或在 `application.yaml` 写 `spring.profiles.active: dev`，就会加载开发环境的配置。别写进 `application-dev.yml` 让它自己激活自己。部署时可用环境变量 `SPRING_PROFILES_ACTIVE=prod` 切换，同一个 jar 无需重打包。
1. MyBatis、MyBatis-Plus 持久层 Mapper

    `@TableName("表名")` 是 MyBatis-Plus 的注解，指定实体对应的表。原生 MyBatis 在 SQL 里写表名。

    MyBatis Spring Boot Starter 默认在启动类所在包及子包中查找标有 `@Mapper` 的接口，并将其注册为可注入的 Bean。

1. 配置 config

    `@Configuration` 标配置类，用 `@Bean` 注册组件。Mapper 分散在不同包时可配 `@MapperScan({"com.example.order.mapper", "com.partner.mapper"})`，接口就能省 `@Mapper`。这会替代默认扫描，别漏掉其他 Mapper 包。
1. lombok

    `@Data` 为实例字段生成 getter，非 `final` 的还生成 setter，跳过静态字段。`final long id` 只有 `getId()`，普通实例字段 `String name` 有 `getName()`、`setName(...)`。还会生成 `toString()`、`equals()`、`hashCode()`。

    没手写构造器时，`@Data` 默认按 `@RequiredArgsConstructor` 处理。未初始化的 `final` 或 `@NonNull` 实例字段要从构造器传入，没这类字段才是无参。

    >e.g. 上面的 `final long id` 没赋初值，直接加 `@NoArgsConstructor` 会编译失败。可以给id初值。只有允许它默认为0时，才考虑 `@NoArgsConstructor(force = true)`。要全参构造器用 `@AllArgsConstructor`。
1. handler

    `@RestControllerAdvice` 配合 `@ExceptionHandler` 统一处理 Controller 抛出的异常。比如找不到订单时用 `ResponseEntity` 返回 404 和错误体。请求在进入 MVC 前就被 Spring Security 的 Filter 拦下，要查安全过滤器链里的认证和拒绝访问处理。
1. aspect

    启用 Spring AOP 后，给切面标 `@Aspect`，再用扫描范围内的 `@Component` 或配置类的 `@Bean` 注册。

    `@Before` 通知（Advice）在目标方法执行前运行，如 `@Before("execution(* com.example.demo.controller.*.*(..))")`。还有 `@Around`、`@After`、`@AfterReturning`、`@AfterThrowing`。

- 认证问「你是谁」，授权问「你能做什么」。RBAC（Role-Based Access Control）按角色授权。

    **用户 → 角色 → 权限（资源 + 操作）**。同一笔订单，客服能看，财务能看、还能审批退款。系统要维护用户和角色、角色和权限这两组关系。复杂时再加角色继承（RBAC1）或互斥约束（RBAC2）。

    页面可按权限显示菜单或按钮，服务端还得逐次校验权限和数据范围。比如两家店的客服都有「查订单」权限，A 店客服拿到 B 店的订单号，也不能查到 B 店的订单。

### [一小时带你从0到1实现一个SpringBoot项目开发](https://www.bilibili.com/video/BV1gm411m7i6)

在含有 `pom.xml` 的应用模块目录执行下面两条命令。示例假设项目继承 `spring-boot-starter-parent`，并在 `build/plugins` 中声明了 `org.springframework.boot:spring-boot-maven-plugin`。请将 jar 文件名换成 `target/` 下实际生成的名称。

```bash
mvn package
java -jar target/demo-0.0.1-SNAPSHOT.jar --server.port=8081
```

<details>
<summary>打包产物、启动参数与常见报错</summary>

1. `mvn package` 到底产出了什么

    `package` 先生成普通 jar，Boot 插件的 `repackage` 目标再把它打成可执行 jar。只导入 Boot BOM 的项目需要为插件指定与 Boot 一致的版本，并在插件的 `executions` 中添加包含 `<goals><goal>repackage</goal></goals>` 的 `execution`。

    `mvn package` 会走到单元测试和打包阶段。项目若另配 Failsafe 跑集成测试，用 `mvn verify` 才会走到集成测试和结果检查。

    默认配置下，`target/demo-0.0.1-SNAPSHOT.jar` 是可执行 jar，原来的普通 jar 保存在同目录的 `demo-0.0.1-SNAPSHOT.jar.original`。可执行 jar 的 `META-INF/MANIFEST.MF` 用 `Main-Class` 指向 Boot 的 `JarLauncher`（Boot 3.2 起默认在 `org.springframework.boot.loader.launch` 包），用 `Start-Class` 指向应用启动类。

    ```text
    demo-0.0.1-SNAPSHOT.jar
    ├── META-INF/MANIFEST.MF        # Main-Class: JarLauncher，Start-Class: 启动类
    ├── org/springframework/boot/loader/   # 启动器，负责加载嵌套 jar
    └── BOOT-INF/
        ├── classes/                # 自己的 class 与 src/main/resources
        └── lib/                    # 随应用打包的依赖 jar
    ```

    构建 Docker 镜像时，按 `BOOT-INF/layers.idx` 提取各层并分别 `COPY`，可以在只改应用代码时复用依赖层。把整个 jar 一次 `COPY` 进镜像会将它放在同一层。

1. 打包命令的常见变体

    | 命令 | 作用 |
    | --- | --- |
    | `mvn clean package` | 先清空 `target/` 再打包，避免残留旧文件 |
    | `mvn package -DskipTests` | 编译测试代码但不执行测试 |
    | `mvn package -Dmaven.test.skip=true` | 测试代码也不编译，速度更快 |
    | `mvn install` | 将产物安装到本地 Maven 仓库。默认可执行 jar 的业务类位于 `BOOT-INF/classes/`。若要让其他模块直接引用这些类，可把共享代码拆成普通 jar 模块 |
    | `mvn package -pl demo -am` | 从聚合项目根目录执行，构建 `demo` 子模块及其依赖的项目内模块 |
    | `mvn spring-boot:run` | 开发期直接运行，不产出 jar |

1. 参数分两层：JVM 参数写在 `-jar` 前，应用参数写在 jar 后

    ```bash
    java -Xms256m -Xmx512m -Duser.timezone=Asia/Shanghai \
      -jar target/demo-0.0.1-SNAPSHOT.jar \
      --server.port=8081 --spring.profiles.active=prod
    ```

    - `-Xmx512m`、`-XX:…`、`-Dkey=value` 放 `-jar` 前。把 `-Xmx512m` 放在 jar 名后，它就传给了应用，JVM 堆大小没变。Boot 默认把 `--key=value` 加入应用配置。
    - 同一个端口，优先级从高到低是 `--server.port=8081` → `-Dserver.port=8081` → `SERVER_PORT=8081` → 配置文件。`--server.port=0` 随机选端口，看启动日志。
    - Boot 默认会在工作目录和 `config/` 子目录找 `application.properties`、`application.yml`、`application.yaml`。追加目录用 `--spring.config.additional-location=file:./settings/`。同一位置启用 `prod` 时，`application-prod.yml` 覆盖 `application.yml` 的同名项。按默认顺序，jar 外的通用配置也能覆盖 jar 内的环境专用配置。

1. 运行与停止

    - 前台按 `Ctrl+C` 会触发 shutdown hook，关闭 Spring 容器并执行 Bean 的 `@PreDestroy` 方法。Boot 3.4 起内嵌 Web 服务器默认优雅停机，在超时前等待进行中的请求完成。Boot 3.0–3.3 可用 `server.shutdown=graceful` 启用该行为。
    - 临时后台运行可用 `nohup java -jar target/demo-0.0.1-SNAPSHOT.jar >> app.log 2>&1 &`，`>>` 追加日志，紧接着用 `echo $!` 记下进程号。长期运行时可用 systemd、Docker 或 K8s 管理进程。
    - Spring Boot 先打印 `Started DemoApplication`，随后执行 `ApplicationRunner` 和 `CommandLineRunner`。验证 Web 服务能否使用，可请求一个已知的业务接口并核对响应，或检查已配置的就绪探针。

1. 打包与运行时的常见问题

    | 报错 | 原因 |
    | --- | --- |
    | `no main manifest attribute` | 所选 jar 的清单缺少 `Main-Class`。核对构建日志中是否执行了 `repackage`，并确认启动的是可执行 jar |
    | `UnsupportedClassVersionError` | 运行时 Java 版本低于报错类的目标版本。Boot 3 至少需要 Java 17，可用 `java -version` 核对实际运行时 |
    | `Port 8080 was already in use` | 端口被占用，换端口或用 `lsof -i :8080` 找进程 |
    | 测试阶段报 `Unable to find a @SpringBootConfiguration` | Boot 从测试类所在包逐级向父包查找主配置类。可把测试类放在启动类所在包或其子包，也可显式指定 `@SpringBootTest(classes = DemoApplication.class)` |
    | jar 外的应用配置未生效 | 核对进程的工作目录，例如从项目根目录启动时，`./config/application.yml` 指向项目根目录下的文件 |
    | Spring MVC 静态文件返回 404 | 默认配置下，`src/main/resources/static/logo.png` 打包后可通过 `/logo.png` 访问。要提供 jar 外的文件，可在 `spring.web.resources.static-locations` 中配置 `file:./public/`。该属性会替换默认位置，需要保留的类路径目录也要一并列出 |

    以 `java -jar` 启动时，Java 会忽略命令行的 `-cp` 设置。Boot 的启动器会从 `BOOT-INF/lib/` 加载随包依赖。

</details>
