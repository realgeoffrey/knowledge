# demo

## 目录

1. [【无废话】2小时带小白快速入门SpringBoot！](#无废话2小时带小白快速入门springboot)
1. [一小时带你从0到1实现一个SpringBoot项目开发](#一小时带你从0到1实现一个springboot项目开发)

---

### [【无废话】2小时带小白快速入门SpringBoot！](https://www.bilibili.com/video/BV1Nb7W6pE4N)

0. <details>
    <summary>Spring 提供应用开发的基础能力，Spring Boot 在此基础上简化配置、整合和启动</summary>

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

    **仍需自己做的事**包括编写接口、业务逻辑和 SQL，以及用 `@Transactional` 等方式划定事务边界。

    </details>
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

    把 `-Xmx512m`、`-XX:…` 和 `-Dkey=value` 写在 `-jar` 之前，JVM 才会应用这些设置。jar 文件名之后的参数传给应用，Spring Boot 默认将 `--key=value` 加入应用配置。在 jar 文件名之后写 `-Xmx512m`，JVM 的堆大小会沿用原设置。

    同一个端口属性，命令行参数 `--server.port=8081` 优先于 JVM 系统属性 `-Dserver.port=8081`，其次是环境变量 `SERVER_PORT=8081`，再其次是应用配置文件。`--server.port=0` 表示随机端口，实际端口看启动日志。

    默认情况下，Spring Boot 会在进程的工作目录及其 `config/` 子目录中查找 `application.properties`、`application.yml` 或 `application.yaml`。要追加其他目录，可传 `--spring.config.additional-location=file:./settings/`。同一位置的 `application-prod.yml` 在激活 `prod` 时覆盖 `application.yml` 的同名属性。按默认加载顺序，jar 外的普通配置也能覆盖 jar 内的环境专用配置。

1. 运行与停止

    - 前台按 `Ctrl+C` 会触发 shutdown hook，关闭 Spring 容器并执行 Bean 的 `@PreDestroy` 方法。Boot 3.4 起内嵌 Web 服务器默认优雅停机，在超时前等待进行中的请求完成。Boot 3.0–3.3 可用 `server.shutdown=graceful` 启用该行为。
    - 临时后台运行可用 `nohup java -jar target/demo-0.0.1-SNAPSHOT.jar > app.log 2>&1 &`。长期运行时可用 systemd、Docker 或 K8s 管理进程。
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
