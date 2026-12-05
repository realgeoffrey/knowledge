# Java学习笔记

## 目录

- [Java 概览](#java-概览)
  - [版本演进](#版本演进)
  - [平台体系](#平台体系)
  - [运行体系：JDK / JRE / JVM](#运行体系jdk--jre--jvm)
- [Java SE 基础](#java-se-基础)
  - [环境配置与运行](#环境配置与运行)
  - [基本类型与引用类型](#基本类型与引用类型)
    - [数值转换与浮点数](#数值转换与浮点数)
    - [包装类型和字符串](#包装类型和字符串)
  - [变量、值、引用与内存](#变量值引用与内存)
  - [常量、事实不可变与 final](#常量事实不可变与-final)
  - [包、import 与访问控制](#包import-与访问控制)
  - [关键字修饰符](#关键字修饰符)
  - [Javadoc](#javadoc)
  - [语句、表达式与控制流](#语句表达式与控制流)
  - [方法](#方法)
  - [数组](#数组)
  - [面向对象](#面向对象)
    - [类、对象、构造器与初始化](#类对象构造器与初始化)
    - [封装、继承与多态](#封装继承与多态)
    - [抽象类、接口与 Lambda](#抽象类接口与-lambda)
    - [枚举](#枚举)
    - [记录 record](#记录-record)
    - [嵌套类型、局部类型与匿名类](#嵌套类型局部类型与匿名类)
  - [异常处理：try-catch-finally、throw、throws](#异常处理try-catch-finallythrowthrows)
    - [资源关闭 try-with-resources](#资源关闭-try-with-resources)
  - [泛型](#泛型)
    - [类型形参、边界与推断](#类型形参边界与推断)
    - [不变性、通配符与 PECS](#不变性通配符与-pecs)
    - [类型擦除与常见限制](#类型擦除与常见限制)
  - [注解、反射](#注解反射)
    - [注解（Annotation）](#注解annotation)
    - [反射（Reflection）](#反射reflection)
  - [常用 API 与进阶主题](#常用-api-与进阶主题)
    - [集合与 Stream](#集合与-stream)
    - [时间、文本与 I/O](#时间文本与-io)
    - [多线程与共享状态](#多线程与共享状态)
- [后端工程与数据中间件](#后端工程与数据中间件)
  - [构建与依赖管理](#构建与依赖管理)
    - [Maven 项目与依赖](#maven-项目与依赖)
    - [Maven 仓库与发布](#maven-仓库与发布)
    - [Maven 生命周期与命令速查](#maven-生命周期与命令速查)
    - [Gradle 命令速查](#gradle-命令速查)
  - [JDBC 与数据库访问演进](#jdbc-与数据库访问演进)
    - [JDBC 事务与连接池](#jdbc-事务与连接池)
  - [Spring Boot 学习顺序](#spring-boot-学习顺序)
    - [Java Web 与 Servlet](#java-web-与-servlet)
    - [Spring Framework 核心容器](#spring-framework-核心容器)
      - [Spring 事务与回滚](#spring-事务与回滚)
    - [Spring MVC 处理请求](#spring-mvc-处理请求)
    - [MyBatis 访问数据库](#mybatis-访问数据库)
    - [Spring Boot 整合与启动](#spring-boot-整合与启动)
    - [Spring Cloud 微服务协作](#spring-cloud-微服务协作)
  - [数据库、缓存](#数据库缓存)
  - [消息队列](#消息队列)
  - [定时任务](#定时任务)
- [后端排障速查](#后端排障速查)
- [名词解析](#名词解析)
  - [主题索引](#主题索引)
  - [对象命名与分层](#对象命名与分层)
  - [常见库、组件与运维术语](#常见库组件与运维术语)

刚开始学 Java，可以从「环境配置与运行」跑通一个程序，再查类型、面向对象、异常和集合。接着学 Maven、JDBC 和 Spring Boot，沿订单示例追踪请求、业务和 SQL。遇到缓存、消息、定时任务或线上故障时，跳到相应章节。练习使用 JDK 21，接手工程时先核对构建配置和 CI 中的 Java 版本。

查语法和标准库时，选与项目版本对应的文档。[Java 21 语言规范](https://docs.oracle.com/javase/specs/jls/se21/html/index.html) · [Java SE 21 API](https://docs.oracle.com/en/java/javase/21/docs/api/index.html) · [廖雪峰 Java 教程](https://liaoxuefeng.com/books/java/introduction/index.html) · [韩顺平 Java 入门视频](https://www.bilibili.com/video/BV1fh411y7R8)

## Java 概览

### 版本演进

| 遇到的写法 | 含义 |
| --- | --- |
| J2SE 1.2～1.4、J2SE 5.0 | 历史命名。Java 6 起使用 Java SE（Java Platform, Standard Edition） |
| Java 8、JDK 1.8、`1.8.0_202`、8u202 | 同属 Java 8。后两者指第 202 号更新 |
| Java 9、17、21、25 | Java 9 起直接用整数表示主版本，例如 `21.0.11` 的主版本是 21 |

Oracle 将 Java 8、11、17、21、25 列为长期支持（LTS）版本。选择发行版时，以发行商的支持周期为准。[Oracle 支持路线图](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) · [JDK 下载](https://www.oracle.com/java/technologies/downloads/)

### 平台体系

| 平台 | 用途 |
| --- | --- |
| Java SE | Java 标准版，包括语言、JVM 规范与常用标准库 |
| Java EE / Jakarta EE | 企业级规范体系。Java EE 演进为 Jakarta EE，例如 Servlet、Persistence 和 Validation 规范。[Jakarta EE 规范](https://jakarta.ee/specifications/) |
| Java ME | 面向资源有限的嵌入式和移动设备。[Java ME](https://www.oracle.com/java/technologies/javameoverview.html) |

### 运行体系：JDK / JRE / JVM

| 名称 | 职责 |
| --- | --- |
| JDK | 开发套件，包含运行环境、编译器 `javac`、启动器 `java` 以及 `jar`、`javadoc`、`jcmd` 等工具。JDK 9 起还可用 `jshell` 试写表达式 |
| JRE | 运行环境，包括 JVM 和运行程序所需的标准类库。老项目文档常让你单独安装 Java 8 JRE，现代开发通常用 JDK |
| JVM | 加载并执行 `.class` 字节码。HotSpot 可以对热点代码做即时编译（JIT），并通过垃圾收集（GC）回收不可达对象占用的堆空间 |

`.java` 源码经 `javac` 编译成 `.class`，类和资源可打入 JAR。在常见的 classpath（类路径）启动方式中，类加载器从指定的目录或 JAR 查找类与资源。遇到 `ClassNotFoundException` 时先核对运行时依赖和类路径。跨平台运行需要目标 JVM 支持该字节码版本，并提供程序依赖的类库和本地组件。[JVM 规范](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html)

Java 后端有成熟的框架、驱动和中间件生态。系统的高并发、高性能和高可用通常分别看同时在途或处理的请求规模、延迟与吞吐、故障时的服务可用性，需要结合应用和基础设施一起评估。

## Java SE 基础

### 环境配置与运行

先检查 `java -version` 和 `javac -version`。练习使用 JDK 21，已有项目按构建配置和 CI 选择 JDK。用较新的 JDK 为旧版本编译时，用 `javac --release 8` 一起约束语法、字节码版本和标准库 API。[javac 手册](https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html)

可运行示例。将以下代码存为 UTF-8 编码的 `Hello.java`。

```java
package demo;

public class Hello {
    public static void main(String[] args) {
        String name = args.length == 0 ? "Java" : args[0];
        System.out.println("你好，" + name);
    }
}
```

```sh
mkdir -p out
javac -encoding UTF-8 -d out Hello.java
java -cp out demo.Hello Ada
```

输出 `你好，Ada`。`-d out` 让 `javac` 按包路径生成 `out/demo/Hello.class`，`-cp out` 指定类路径的起点，`demo.Hello` 是完整类名。JDK 11 起也可直接执行 `java Hello.java Ada`。[Java 启动器手册](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html)

| 要查什么 | 怎么查 |
| --- | --- |
| 本机 JDK | `JAVA_HOME` 指向 JDK 根目录，并把 `$JAVA_HOME/bin` 放在 `PATH` 前面。用 `java -version`、`javac -version` 确认 |
| macOS 的已注册 JDK | 执行 `/usr/libexec/java_home -V` 查看。用 `/usr/libexec/java_home -F -v 21` 查询 JDK 21 的路径 |
| SDKMAN! | `sdk list java` 列版本，`sdk install java <版本>` 安装，`sdk use java <版本>` 切换当前 shell，`sdk default java <版本>` 设置后续 shell 的默认版本 |
| IDE 与 Maven | 查看 IDEA 的项目 SDK、Cursor Java 扩展的 `java.configuration.runtimes`，以及 `./mvnw -v` 或 `mvn -v` 报告的实际 JDK |

同一工程由两个 IDE 自动编译且共用输出目录时，生成的 `.class` 可能被另一方覆盖。需要同时打开工程时，可关闭 Cursor 的 `java.autobuild.enabled`。调试中的热替换和重启见[构建与依赖管理](#构建与依赖管理)。

### 基本类型与引用类型

变量和表达式有编译期类型。基本类型变量保存数值、代码单元或布尔值，引用类型变量保存对象或数组的引用，也可以保存 `null`。

| 基本类型 | 宽度或定义 | 包装类 |
| --- | --- | --- |
| `byte`、`short`、`int`、`long` | 有符号二进制整数，分别为 8、16、32、64 位 | `Byte`、`Short`、`Integer`、`Long` |
| `float`、`double` | IEEE 754 binary32、binary64 | `Float`、`Double` |
| `char` | 16 位无符号 UTF-16 代码单元。一个 Unicode 码点可能占两个代码单元 | `Character` |
| `boolean` | `true` 或 `false`，规范未规定存储宽度，与数值类型无转换 | `Boolean` |

类、接口、数组和泛型类型变量都属于引用类型。比较对象身份用 `==`，按内容比较用 `equals`，双方可为 `null` 时可用 `Objects.equals(a, b)`。数组按内容比较用 `Arrays.equals`，需要比较嵌套数组时用 `Arrays.deepEquals`。[类型和变量](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html)

#### 数值转换与浮点数

- 十进制整数字面量通常是 `int`，需要 `long` 字面量时写 `1L`。浮点字面量通常是 `double`，需要 `float` 字面量时写 `1.0F`。
- 自动拓宽的整数路径为 `byte → short → int → long → float → double`，`char` 从 `int` 接入。`int → float`、`long → float`、`long → double` 可能丢精度。收窄一般要显式强转。整数收窄会保留低位，例如 `(short) 32768` 得到 `-32768`。
- 算术表达式中，`byte`、`short`、`char` 通常先提升到 `int`。二元数值提升再按操作数选 `double`、`float`、`long` 或 `int`。位移运算的结果看左操作数提升后的类型。
- `byte b = 127` 可隐式收窄，因为赋值场景允许范围内的整数常量表达式。方法调用没有此特例。`b += 1` 会隐式将运算结果转换回左值类型，普通赋值 `b = b + 1` 会报类型错误。
- `5 / 2` 得到 `2`，`5 / 2.0` 得到 `2.5`。整数除以零会抛出 `ArithmeticException`。浮点除以零可得到有符号无穷大或 `NaN`，检测 `NaN` 用 `Double.isNaN` 或 `Float.isNaN`。`+0.0 == -0.0` 成立，排序时 `Double.compare` 和 `Float.compare` 会区分正负零。
- 金额计算常用 `BigDecimal`，从十进制文本构造，如 `new BigDecimal("0.1")`。除法等操作要明确精度及舍入规则。`equals` 比较数值和标度（scale），`compareTo` 比较数值。[数值转换](https://docs.oracle.com/javase/specs/jls/se21/html/jls-5.html) · [BigDecimal API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/math/BigDecimal.html)

#### 包装类型和字符串

- 自动装箱把 `int` 等基本类型转成对应的包装对象，拆箱取回基本值。`null` 拆箱会抛出 `NullPointerException`。`Integer.parseInt("123")` 返回 `int`，`Integer.valueOf("123")` 返回 `Integer`。
- 两个 `Integer` 变量使用 `==` 比较的是引用。`Integer.valueOf(int)` 至少缓存 `-128` 到 `127`，因此用 `equals` 或 `Objects.equals` 做值比较。`boxed == 10` 会先把 `boxed` 拆箱。无结果的泛型可用 `Void`，如 `Callable<Void>`。代表 `void` 的反射对象是 `void.class`，等同 `Void.TYPE`。
- 单引号标注 `char`，双引号标注 `String`。`+` 遇到字符串时会拼接，运算从左到右，`"sum=" + 1 + 2` 得到 `"sum=12"`，`"sum=" + (1 + 2)` 得到 `"sum=3"`。
- `"\n"` 含一个换行符，`"\\n"` 含反斜杠和字母 `n`。`\uXXXX` 在 Java 源码的词法处理早期解析。多行 SQL 或 JSON 可用 Java 15 起正式支持的文本块 `"""`，起始分隔符后须换行。[词法结构](https://docs.oracle.com/javase/specs/jls/se21/html/jls-3.html) · [Integer API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Integer.html)

### 变量、值、引用与内存

| 变量类别 | 初始值与归属 |
| --- | --- |
| 局部变量 | 读取前必须明确赋值。正常块内的局部声明受块级作用域限制 |
| 方法、构造器、Lambda 和 `catch` 的参数 | 进入方法、代码块等时已绑定值。Java 方法没有 JavaScript 式的形参默认值，可用重载提供简写 |
| 实例字段 | 每个对象各有一份 |
| 静态字段 | 属于定义它的运行时类型。不同定义类加载器加载出的同名类有各自的字段 |
| 数组元素 | 数组对象中的一个位置 |

字段和数组元素的默认值是数字零（`char` 为 `'\u0000'`）、`false` 或 `null`。Java 的 `null` 表示没有对象引用。变量的作用域与对象的生命周期各自遵循自己的规则。局部变量遮蔽字段时可用 `this.name` 指定实例字段。重叠作用域的局部变量通常不能同名，嵌套类或接口内可重新声明同名变量。[默认值与变量](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html#jls-4.12) · [名字与作用域](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html#jls-6.4)

JVM 以栈帧描述方法调用和局部变量，以堆描述对象和数组。基本类型也可以出现在对象字段和数组元素中。HotSpot 的 JIT 还可能通过逃逸分析和标量替换消除对象分配。[JVM 运行时数据区](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html#jvms-2.5) · [HotSpot 优化](https://docs.oracle.com/en/java/javase/21/vm/java-hotspot-virtual-machine-performance-enhancements.html)

Java 的方法参数一律按值传递。引用类型的参数收到原引用的副本，所以通过它修改同一个对象的字段可以被调用方观察到，为参数重新赋值则不会改变调用方的变量。返回对象同样传递引用值。

`var` 自 Java 10 起可从初始化表达式推断局部变量类型，覆盖普通局部变量、`for` 及增强 `for`、资源变量等。Java 11 起也可用于隐式类型的 Lambda 形参。字段、方法形参和返回类型仍需显式声明。`var x = null`、`var a = {1, 2}` 无法推断，后者可写成 `var a = new int[]{1, 2}`。[局部变量声明](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.4) · [Lambda 表达式](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.27)

### 常量、事实不可变与 `final`

- `final` 变量只能赋值一次。`final List<String> names` 的引用固定，列表是否可修改仍取决于其实现。定义不可变对象时，还要控制可变组件的传入、保存和返回。
- 用常量表达式初始化的 `final` 基本类型或 `String` 变量就是编译期常量。跨类读取 `public static final int LIMIT = 3` 时，常量可能直接写入调用方字节码。修改常量后也要重新编译调用方。
- 先声明后赋值的 `final` 字段称为空白 final 字段。静态字段可以在静态初始化块赋值，实例字段可以在实例初始化块或构造过程中赋值。每条正常结束的构造路径都必须完成实例空白 final 字段的赋值。
- Lambda、局部类和匿名类捕获的外部局部变量与参数必须是 `final` 或 effectively final（事实不可变）。例如 `int limit; if (ok) limit = 10; else limit = 20;` 在每条分支上只赋值一次，后续可捕获。访问外部字段时适用的是成员访问规则。[final 变量](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html#jls-4.12.4)

### 包、`import` 与访问控制

- `package com.example.order;` 定义命名空间和包访问边界。子包 `com.example.order.web` 是独立的包。练习可以省略包声明，具名包中的代码无法引用默认包类型。
- 在常规 `javac` 工程里，一个源码文件可放多个顶级类型，最多一个 `public`，且文件名和公开类型名一致。生产代码和测试代码即使位于不同源码根，也可以声明同包来使用包访问权限。跨运行时模块时还需考虑模块和类加载边界。
- `import java.util.List;` 引入简单名称，`import static java.lang.Math.PI;` 引入静态成员。普通编译单元隐式导入 `java.lang.*`。`import com.example.*;` 只按需导入当前包可访问的类型。发生同名歧义时可用全限定名。
- `import` 影响编译期的名字解析。访问仍由类型及成员的可见性和模块边界决定。Java 25 起可用 `import module java.base;`，旧版本项目继续用普通导入。[包与模块](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html) · [Java 25 模块导入](https://docs.oracle.com/en/java/javase/25/language/module-import-declarations.html)

| 修饰符 | 顶级类型 | 成员或构造器的访问范围 |
| --- | --- | --- |
| `public` | 可以使用 | 所属类型可访问时，公开成员可访问。跨命名模块还需满足可读性和包导出 |
| `protected` | 不能使用 | 同包或跨包的子类语境。跨包通过实例访问时，接收者类型还必须是该子类或其下级类型 |
| 省略 | 包访问 | 同包可访问 |
| `private` | 不能使用 | 声明所在顶级类型的内部可访问，含其嵌套类型 |

跨包的子类可通过 `super(...)` 调用可访问的 `protected` 构造器。跨包直接 `new Parent(...)` 不能调用这个构造器，匿名子类的实例化有单独的规则。[访问控制](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html#jls-6.6)

### 关键字修饰符

| 要表达什么 | 用什么 |
| --- | --- |
| 属于类型的字段或方法，无需实例 | `static` |
| 子类补实现，或限制继承 | `abstract` 声明抽象类或方法，`final` 类不能派生子类，`final` 方法禁止重写或隐藏 |
| 指定允许的直接子类型 | `sealed` / `permits`（Java 17+）。直接子类型用 `final`、`sealed` 或 `non-sealed` 声明，记录和枚举可以隐式满足。直接子类型在同一源文件时可省略 `permits` |
| 控制可见性或互斥 | `volatile` 修饰字段，`synchronized` 可修饰方法或写成同步块 |
| 排除默认 Java 对象序列化中的字段 | `transient` |
| 声明由 JNI 等机制实现的本地方法 | `native` |

同一个声明不能重复修饰符。`abstract` 方法不能同时是 `private`、`static`、`final`、`native`、`synchronized` 或 `strictfp`。字段不能同时为 `final` 和 `volatile`。Java 17 起浮点表达式始终按严格浮点语义求值，旧代码里的 `strictfp` 不再改变求值方式。[类和修饰符](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html) · [浮点表达式](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.4)

### Javadoc

类型信息由方法签名提供，Javadoc 写入调用方需要知道的语义和限制。

| 标签 | 写什么 |
| --- | --- |
| `@param`、`@return` | 参数约束、返回语义和可空性。`void` 方法省略 `@return` |
| `@throws` | 哪种输入或状态会抛出异常 |
| `@see`、`{@link ...}` | 相关类型、方法和文档 |
| `@since`、`@deprecated` | 引入版本、弃用理由和替代方案 |
| `@apiNote`、`@implSpec`、`@implNote` | JDK 文档所用的自定义标签，分别说明使用、实现约束和实现细节。项目使用时需注册 |

可用 `javadoc -d docs UserRepository.java` 生成文档，或由构建工具和 CI 生成。`@Deprecated` 注解用于标记弃用，Javadoc 的 `@deprecated` 补充理由及迁移指引。[Javadoc 手册](https://docs.oracle.com/en/java/javase/21/docs/specs/man/javadoc.html)

### 语句、表达式与控制流

- `if`、`while`、`for` 等条件使用 `boolean`，`Boolean` 会拆箱，为 `null` 时抛出异常。Java 没有 JS 中把数字或字符串视为条件真假的规则。
- `break` 跳出循环或 `switch`，`continue` 进入下一次循环，`return` 结束方法，`throw` 抛出异常。赋值、自增减、方法调用和对象创建等可以用作表达式语句。
- 增强 `for` 支持数组和 `Iterable`。`Map` 通过 `entrySet()`、`keySet()` 或 `values()` 遍历。给循环变量重新赋值不替换原元素。遍历时需要删除集合元素，可用支持删除的 `Iterator.remove()`，或遍历后统一删。
- `switch` 的冒号分支默认向下贯穿，箭头分支在该条规则结束。`switch` 表达式自 Java 14 起正式可用，需要穷尽分支。箭头分支含代码块时可用 `yield` 产出值。
- 传统常量 `switch` 支持 `byte`、`short`、`char`、`int` 及其对应的包装类、`String` 和枚举。Java 21 起支持引用类型模式和 `case null`。当选择值为 `null` 且未声明 `case null`，`default` 不会兜底，仍抛 `NullPointerException`。类型模式从具体到一般排，避免前面的模式覆盖后面的分支。使用类型模式或 `case null` 时，把 `default` 放在它们之后。[switch 规则](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.11)

片段，放在方法中。`label` 为 `"middle"`。

```java
int level = 2;
String label = switch (level) {
    case 1 -> "low";
    case 2 -> "middle";
    default -> "unknown";
};
```

### 方法

- 非泛型方法签名由方法名和形参类型列表决定，泛型方法还涉及类型形参及其上界。返回类型、参数名、访问级别和 `throws` 不用于区分重载。
- `void` 方法可用 `return;` 提前返回。有返回类型的方法不能正常执行到末尾，路径应返回与声明的返回类型兼容的值，或通过抛异常等方式结束。
- 重载解析先按固定参数数量匹配，此时禁止装箱和拆箱。找不到适用方法时，第二阶段仍按固定参数数量匹配，但允许装箱和拆箱。前两阶段都找不到适用方法时才按可变参数方式匹配。每阶段从适用的方法中找最具体的。在同时有 `m(String)` 和 `m(Integer)` 时，`m(null)` 可能产生歧义。
- `int... nums` 必须放在最后，在方法体内是 `int[]`。直接传入 `new int[]{1, 2}` 属于固定参数数量调用，即使方法声明使用了可变参数。`sum()` 收到空数组，而 `sum((int[]) null)` 收到 `null`。
- 静态方法用 `类名.方法()` 表示，实例方法以对象为接收者。重载在编译期解析，重写的实例方法在运行期选实现。[方法声明](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.4) · [重载解析](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.12.2)

### 数组

- 用 `int[] nums = {10, 20, 30};` 声明并初始化，赋值时可用 `nums = new int[]{1, 2};`。`new int[3]` 按默认值初始化。创建后长度固定，取长度用 `nums.length`，下标范围为 `0` 到 `length - 1`。空数组长度为零，`null` 引用无法访问元素或长度。
- `new int[3][]` 只创建外层，里面三个引用初始为 `null`。内层数组可各有长度。复制外层时，内层数组仍被共享。
- `array.clone()` 和 `Arrays.copyOf(array, length)` 只复制元素值或引用。`System.arraycopy` 把指定范围写入已有目标数组。引用数组的协变允许 `Object[] items = new String[2];`，但写入 `items[0] = 1;` 会抛出 `ArrayStoreException`。
- 「稀疏数组」是存储方式。稀疏矩阵可保存形状与非零项的 `(行, 列, 值)` 来节省空间。[数组规范](https://docs.oracle.com/javase/specs/jls/se21/html/jls-10.html)

### 面向对象

#### 类、对象、构造器与初始化

| 类体结构 | 如何理解 |
| --- | --- |
| 实例字段、实例方法 | 通过对象使用。实例方法能访问 `this` |
| 静态字段、静态方法 | 属于类，通过类名使用 |
| 构造器 | 创建实例时执行。名称与类名相同，没有返回类型，也不被继承 |
| 实例字段初始化器和实例初始化块 | 在本类的构造过程中按声明顺序执行 |
| 静态字段初始化器和静态初始化块 | 在类初始化过程中执行 |
| 成员类型 | 直接声明在类体内的嵌套类型 |

字段、方法和成员类型是成员。构造器、初始化块和方法内的局部声明各有自己的语法及作用域。

- 一个普通类未声明任何构造器时，编译器会生成默认构造器。手写构造器后，如还需无参构造器就须明确声明。
- 构造器可重载。`this(...)` 委托给本类另一个构造器，不能有循环。`super(...)` 调用直接父类构造器。省略显式构造器调用时，除 `Object` 外默认调用 `super()`，父类无可访问的无参构造器时需显式匹配其参数。
- JDK 21 要求显式构造器调用是首条语句。Java 25 的正式语法允许在调用前校验、计算参数或在限制下给本类未带初始化器的实例字段赋值。调用前仍不能任意读取当前实例的字段或调用其实例方法。[Java 25 构造器规则](https://docs.oracle.com/en/java/javase/25/language/flexible-constructor-bodies.html)
- `new Child()` 等主动使用触发类初始化。各类会先处理自己的静态编译期常量，再初始化父类及继承链上声明默认方法的父接口，然后按源码顺序执行其余静态字段初始化器与静态块。读取编译期常量或取得 `Child.class` 不触发对应类初始化。
- 实例创建时先给整条继承链上的字段填默认值。按 JDK 21 的构造顺序，每层先完成父类构造，再执行本层实例字段初始化器、实例块，最后执行相应构造器的剩余语句。同一类委托构造时，这类初始化器不会重复执行。
- `this.field` 取当前对象的成员，常用来区分同名参数。`super.field` 或 `super.method()` 走父类视角。构造正常完成后，`new` 表达式的值是新创建对象的引用。构造器可用 `return;` 提前结束，无法像 JavaScript 构造器一样通过返回另一个对象来替换实例。[初始化顺序](https://docs.oracle.com/javase/specs/jls/se21/html/jls-12.html#jls-12.4)

#### 封装、继承与多态

封装用 `private` 字段和稳定的公开操作保护对象状态。涉及校验时，把校验放在能改变状态的操作中。返回内部集合时，先判断调用方需要只读视图还是脱离内部状态的拷贝。

继承表达可替换的 is-a 关系，组合表达 has-a 关系。Java 类只有一个直接父类，可以实现多个接口。`private` 成员不被继承，但同一顶级类型内的嵌套访问仍受前文的 `private` 规则约束。

| 同名场景 | 如何选择 |
| --- | --- |
| 同名方法、不同参数列表 | 重载。编译期根据适用性与最具体规则选择 |
| 子类覆盖继承来的实例方法 | 重写。编译期决定可调用的声明，运行期根据实际对象选实现 |
| 子类有同名字段或同签名静态方法 | 隐藏。按接收表达式的编译期类型或类型名解析 |

重写应标 `@Override`，返回类型可以更具体，访问权限不能缩小，受检异常的声明不能放宽。`private` 方法不能被重写，`final` 方法不能被重写或隐藏。构造器不属于重写范围。[重写规则](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.4.8)

可运行示例。存为 `DispatchDemo.java`，执行 `java DispatchDemo.java`，依次输出 `child`、`parent`。

```java
public class DispatchDemo {
    static class Parent {
        String name = "parent";
        String speak() { return "parent"; }
    }

    static class Child extends Parent {
        String name = "child";

        @Override
        String speak() { return "child"; }
    }

    public static void main(String[] args) {
        Parent p = new Child();
        System.out.println(p.speak());
        System.out.println(p.name);
    }
}
```

把子类对象赋给父类型变量是向上转型。向下转型时若对象类型不兼容，会抛出 `ClassCastException`，完全不兼容的类型在编译期就会被拒绝。`null instanceof Dog` 的结果为 `false`，Java 16 起可用 `if (animal instanceof Dog dog) { dog.bark(); }` 在成功分支内直接使用新变量。运行期仍按可检查的类型判断。Java 16 起，只要静态类型足以证明类型参数且转换不需要 unchecked cast，`items instanceof ArrayList<Integer>` 也可通过，例如 `items` 的声明类型是 `List<Integer>`。[instanceof 规则](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.20.2)

#### 抽象类、接口与 Lambda

| 用途 | 抽象类 | 接口 |
| --- | --- | --- |
| 建模 | 共享状态、构造过程和部分实现 | 约定能力与行为，可有多个实现 |
| 继承 | 可继承一个类、实现多个接口 | 可继承多个接口 |
| 字段、构造器 | 可有实例字段和构造器 | 无实例字段和构造器。字段隐式为 `public static final`，必须初始化 |
| 方法 | 可有抽象方法、普通实例方法、静态方法 | 抽象方法隐式为 `public`，可提供 `default`、`static`，Java 9 起也可有私有辅助方法 |
| 实例化 | 通过具体子类实例化 | 通过具体实现、匿名类实例化，函数式接口还可用 Lambda 或方法引用 |

具体类必须补齐未实现的抽象方法。类继承的实例方法优先于接口默认方法。多个默认方法冲突时，若不能由更具体的接口决定，具体类应重写，可在方法体中用 `某直接父接口.super.方法()` 明确调用其实现。接口设计还应约定参数、返回值、异常和状态变化等调用契约。[接口方法继承](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html#jls-9.4.1)

函数式接口有单一的抽象方法契约，可以用 `@FunctionalInterface` 校验。与 `Object` 的 `public` 实例方法有同样签名的方法不计入，`sealed` 接口也不能作为函数式接口。常见接口有 `Runnable`、`Predicate<T>`、`Function<T, R>` 和 `Consumer<T>`。可写 `x -> x.length()` 或匹配目标接口的 `String::length`。[函数式接口](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html#jls-9.8)

| 方法引用 | 调用时如何传参 |
| --- | --- |
| `this::handle`、`obj::handle`、`super::handle` | 接收者已经绑定，目标接口提供方法实参 |
| `Integer::valueOf` | 目标接口提供静态方法实参 |
| `String::length` | 目标接口的第一个参数作为实例接收者 |
| `ArrayList::new`、`String[]::new` | 调用匹配的构造器或创建指定长度的数组 |

`obj::handle` 在创建引用时求值并检查 `obj`，若为 `null` 会立即抛异常。`x -> obj.handle(x)` 则在 Lambda 执行时才访问接收者。方法引用本身不会调用 `handle`。[方法引用求值](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.13.3)

#### 枚举

- `enum Status { NEW, PAID }` 表达固定值集合，每个运行时枚举类型中的常量是单例，对比可用 `==`。`values()` 按声明顺序返回常量。`valueOf("PAID")` 按名称精确匹配，错误名称抛 `IllegalArgumentException`。
- 枚举隐式继承 `Enum<本枚举>`，可以实现接口，也可以添加字段、方法或指定私有构造器。枚举声明本身没有类型形参，其方法可以是泛型方法。
- 常量可携带业务码，如 `PAID("P")`，并可用独立类体重写行为。持久化优先使用稳定的业务码。`ordinal()` 依赖声明顺序，`name()` 依赖常量名，`toString()` 适合用于展示。
- `EnumSet<Status>`、`EnumMap<Status, V>` 是枚举专用的集合与映射。若常量有独立类体且需要查所属枚举类型，用 `getDeclaringClass()`。[枚举类规范](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.9) · [Enum API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Enum.html)

#### 记录 record

Java 16 起可用 `record Point(int x, int y) {}` 表达固定组件数据。默认有同名访问器 `x()`、规范构造器，以及基于组件的 `equals`、`hashCode` 和 `toString`。记录隐式为 `final`，可以实现接口、声明泛型和静态成员，不能添加组件之外的实例字段或实例初始化块。

片段，需 `import java.util.List;`。紧凑规范构造器可校验或归一化参数，组件赋值按编译器生成的逻辑完成。其他构造器须用 `this(...)` 委托到规范构造器。

```java
record Team(String name, List<String> members) {
    Team {
        name = name.strip();
        members = List.copyOf(members);
    }

    Team(String name) {
        this(name, List.of());
    }
}
```

记录只有浅不可变性。组件若持有可变对象，应判断是否需要防御性复制。数组组件默认按数组引用比较，若用作值对象，要同时考虑复制、`equals` 和 `hashCode` 的语义。Java 21 起可用 `obj instanceof Point(int x, int y)` 解构记录。[记录类规范](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.10) · [记录模式](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.30.1.2)

#### 嵌套类型、局部类型与匿名类

| 写在哪里 | 如何实例化或使用 |
| --- | --- |
| 非静态成员类 `class Inner {}` | 与外部实例关联。由外部代码通过 `outer.new Inner()` 创建，内部可用 `Outer.this` 访问外部实例 |
| 静态成员类 `static class Nested {}` | 通过 `new Outer.Nested()` 创建 |
| 成员接口、枚举、注解接口和记录 | 隐式 `static`，通过 `Outer.Type` 使用 |
| 普通局部类 | 在声明作用域内用 `new Local()`，可捕获外部局部变量，在实例上下文中可关联外部实例 |
| 局部普通接口、枚举、记录 | 隐式 `static`，不捕获外部局部变量。不能声明局部注解接口 |
| 匿名类 | `new Runnable() { public void run() { ... } }`。类没有名字或显式构造器，可捕获外部局部变量 |

普通局部和匿名类在实例上下文中也可能带外部实例。在捕获场景中，外部局部变量与参数要符合 [final 规则](#常量事实不可变与-final)。[内部类](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.1.3) · [局部类和接口](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.3)

### 异常处理：`try-catch-finally`、`throw`、`throws`

`Throwable` 下主要有 `Error` 和 `Exception`。`Error`、`RuntimeException` 及各自的子类属于非受检异常，编译器不强制捕获。其余是受检异常，例如 `IOException`。可能抛出受检异常的方法或构造器，通常须用 `catch` 处理，或在声明处用 `throws` 传播。静态初始化器不能传播受检异常。具名类的实例初始化若要传播，必须有显式构造器，且每个构造器都声明可传播的异常类型。[编译期异常检查](https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html#jls-11.2)

| 常见异常 | 首先检查 |
| --- | --- |
| `NullPointerException` | `null` 接收者、数组访问或拆箱 |
| `ArrayIndexOutOfBoundsException` | 下标是否超出数组长度 |
| `ClassCastException` | 实际对象类型是否支持目标类型 |
| `NumberFormatException` | 文本格式是否可解析 |
| `IllegalArgumentException` / `IllegalStateException` | 参数是否非法、对象当前状态是否允许操作 |
| `UnsupportedOperationException` | 调用的对象是否支持该操作，如对只读列表增删 |
| `ArithmeticException` | 是否整数除零或调用了有精确度约束的计算 |

- `throw new IllegalArgumentException("invalid id")` 在代码路径中抛出异常，`throws IOException` 写在声明处标记可传播的异常。
- 多个 `catch` 把子类写在父类前。`catch (IOException | SQLException e)` 可共用处理逻辑，分支类型不能互相继承。包装成另一异常时保留原异常作为 cause。
- 离开 `try` / `catch` 时通常会执行 `finally`，含正常返回和抛异常。`finally` 内自行 `return` 或抛异常会覆盖先前的返回或异常。JVM 被终止时也可能执行不到 `finally`。
- 自定义受检异常一般继承 `Exception`，希望调用方按业务需要自行决定是否处理时可继承 `RuntimeException`。非法参数、非法状态已有标准异常类型。

#### 资源关闭 try-with-resources

资源须实现 `AutoCloseable`。声明多个资源时按声明的逆序关闭。主体和关闭同时抛异常时，关闭异常可用主异常的 `getSuppressed()` 读取。Java 9 起也可以引用事先声明的 `final` 或 effectively final 资源变量。文件与 JDBC 等拥有明确关闭责任的资源适合使用此写法。[资源关闭语义](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.20.3)

片段。`path` 为 `Path`。该方法读完第一行后关闭 reader，包括读取出错的路径。

```java
String firstLine(Path path) throws IOException {
    try (BufferedReader reader = Files.newBufferedReader(path, StandardCharsets.UTF_8)) {
        return reader.readLine();
    }
}
```

### 泛型

泛型让编译器校验类型关系。`List<String> names = new ArrayList<>();` 只能写入与 `String` 兼容的值，读出时已是 `String`。`E`、`T`、`K` / `V` 常分别表示元素、类型、键和值。

#### 类型形参、边界与推断

| 写法 | 如何理解 |
| --- | --- |
| `class Box<T>`、`interface Repository<T, ID>`、`record Pair<K, V>(K key, V value) {}` | 类型声明自己的类型形参 |
| `static <T> T first(List<T> items)` | 泛型方法，类型形参放在返回类型前。静态方法需要自己的 `T` |
| `<T> Box(T value)` | 泛型构造器，所属类可以是非泛型类。记录的规范构造器不能声明一套泛型参数 |
| `<T extends Number & Comparable<T>>` | 多重上界。类上界写最前，其余为接口 |
| `new ArrayList<>()` | 菱形语法根据目标类型和实参推断，其前面用 `var` 且构造器没提供额外线索时，得到 `ArrayList<Object>` |

枚举、注解接口、匿名类和 `Throwable` 的子类不能声明自己的类型形参。类型实参使用引用类型或通配符，例如 `Box<Integer>`、`Box<int[]>` 和 `Box<?>`。`Box<int>`、`Box<void>` 无效。定义类型参数的上界用 `extends`，下界 `super` 用于通配符。[泛型类型](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html#jls-4.4) · [类的类型参数](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.1.2)

#### 不变性、通配符与 PECS

`List<Integer>` 不是 `List<Number>` 的子类型，否则可以经后者把 `Double` 写入原列表。PECS 表示读出的集合用 `extends`，待写入的集合用 `super`。当多个位置的类型必须一致时声明命名类型形参。

| 参数类型 | 读出 | 可传给 `add` |
| --- | --- | --- |
| `List<T>` | `T` | 与 `T` 兼容的值 |
| `List<?>` | `Object` | 只有 `null` |
| `List<? extends Number>` | `Number` | 只有 `null` |
| `List<? super Integer>` | `Object` | `Integer` 或 `null` |

表中是静态类型约束。列表实现还可以拒绝修改或拒绝 `null`。`List<?>` 的元素类型被捕获为一个未知但固定的类型。两个通配符未必是同一类型。若需对同一列表安全地取出再放回，例如交换两个元素，可将它传给以 `List<T>` 为参数的私有泛型方法，由编译器在调用处捕获类型。[通配符](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html#jls-4.5.1) · [捕获转换](https://docs.oracle.com/javase/specs/jls/se21/html/jls-5.html#jls-5.1.10)

片段，放在类体内，需 `import java.util.List;`。支持把 `List<Integer>` 中的元素追加到可修改的 `List<Number>`。

```java
static <T> void appendAll(List<? extends T> source, List<? super T> target) {
    for (T item : source) {
        target.add(item);
    }
}
```

#### 类型擦除与常见限制

编译器通常把参数化类型擦除成原始类型，把类型变量擦除为最左上界。例如 `List<String>` 擦除成 `List`，无界 `T` 擦除为 `Object`，`T extends Number & Comparable<T>` 擦除为 `Number`。编译器按需要插入强转或桥接方法，如让子类覆盖的 `String get()` 仍能响应父类擦除后的 `Object get()` 调用。

| 容易写错的例子 | 原因 |
| --- | --- |
| 同时声明 `m(List<String>)` 和 `m(List<Integer>)` | 擦除后签名相同 |
| `new T()`、`T.class`、`List<String>.class` | 运行期没有对应的具体类型或类字面量 |
| `obj instanceof List<String>`，且 `obj` 声明为 `Object` | 无法验证类型实参，可判断 `obj instanceof List<?>` |
| `new List<String>[10]` | 数组需在运行期检查元素类型，无法检查类型实参。`new List<?>[10]` 可以使用 |
| `new Box<?>();` | 通配符表示未知类型。创建实例需明确类型实参或用 `new Box<>()` 让编译器推断 |

原始类型、未经检查的转换和不当的泛型可变参数可能造成堆污染，例如将整数混进当作 `List<String>` 使用的对象，把错误延后到读取时暴露。新代码使用明确参数化类型或 `List<?>`。反射能读编译器保留的声明签名，例如 `List<String>` 字段的类型，通常不能从一个普通列表实例还原其创建时使用的类型实参。[类型擦除](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html#jls-4.6)

### 注解、反射

#### 注解（Annotation）

注解提供元数据。编译器可检查 `@Override`、`@FunctionalInterface` 等声明，注解处理器可生成代码，框架可读取运行期注解处理配置。自定义注解用 `@interface`，元素是无参声明，可用 `default` 给出默认值。元素类型可以是基本类型、`String`、`Class`、枚举、注解或这些类型的一维数组。仅填 `value` 时可用 `@Label("用户名")` 简写。

| 元注解 | 怎么查 |
| --- | --- |
| `@Target` | 标注位置，如 `TYPE`、`FIELD`、`METHOD`、`PARAMETER` 或 `TYPE_USE`。省略时适用于除类型形参声明外的声明语境 |
| `@Retention(SOURCE)` | 由源码工具或编译器使用 |
| `@Retention(CLASS)` | 默认策略，通常保存在 class 文件 |
| `@Retention(RUNTIME)` | 保留到运行期，标准反射可以读取类、字段、方法等对应注解。局部变量和 Lambda 形参的声明注解不写入 class 文件 |
| `@Inherited` | 仅通过类上的 `getAnnotation` 等查询继承自父类的注解。`getDeclaredAnnotation` 只读当前声明 |
| `@Repeatable`、`@Documented` | 允许重复标注、在 API 文档中记录注解 |

通过元注解先找目标和保留策略，再查谁读取它。[注解规范](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html#jls-9.6)

#### 反射（Reflection）

| 需求 | 常用 API |
| --- | --- |
| 获取类型 | `User.class`、`user.getClass()`、`Class.forName("com.example.User")`。`Class.forName` 默认初始化类，也可传 `false` 和指定加载器来避免触发初始化 |
| 判断运行期类型 | `type.isInstance(value)`、`target.isAssignableFrom(source)`。后者按类型同一性或引用拓宽判断，不做装箱或数值拓宽 |
| 查当前及继承的公开字段和方法 | `getFields()`、`getMethods()`。`getConstructors()` 查询本类公开构造器 |
| 查本类型声明的字段、方法、构造器 | `getDeclaredField`、`getDeclaredMethod`、`getDeclaredConstructor`，可查非公开声明。查重载时提供精确的形参类型 |
| 实例化、读取字段、调用方法 | `Constructor.newInstance`、`Field.get` / `set`、`Method.invoke`。静态成员的目标对象可以传 `null` |
| 声明元数据 | `getAnnotation`、`getGenericType`、`getGenericSuperclass` 和 `ParameterizedType.getActualTypeArguments` |
| 动态数组或接口代理 | `Array.newInstance`、`Proxy.newProxyInstance` 和 `InvocationHandler` |

- `loader.loadClass(name)` 的默认实现加载类型且不要求初始化。运行期类型由二进制名及定义它的类加载器共同确定。成员嵌套类型的二进制名包含 `$`，如 `Outer$Inner`。基本类型和 `void` 用 `int.class`、`void.class` 取得类型对象。
- `getDeclared...` 只负责查找。`trySetAccessible()` 会尝试放宽访问检查。受模块封装限制时返回 `false`。放宽其他命名模块私有成员的访问检查时，需要目标包向调用模块开放，导出公开 API 的 `exports` 本身不足以开放私有成员。部署排查时可见 `--add-opens`。查找不到类或成员会有 `ClassNotFoundException` / `NoSuchMethodException` / `NoSuchFieldException`，调用时权限不匹配可见 `IllegalAccessException`。
- `Method.invoke` 对基本类型结果装箱，`void` 返回 `null`。被调用的构造器或方法抛出的异常会包在 `InvocationTargetException` 中，可用 `getCause()` 取得原异常。方法形参名需要 class 文件保留相关信息，日常可用 `-parameters` 编译。
- 动态查找的类名、成员和参数在运行期校验。常规业务通常通过显式 API 或接口调用，反射适合扫描、映射、测试工具等需要运行期类型信息的场景。[Class API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Class.html) · [AccessibleObject API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/reflect/AccessibleObject.html)

遇到 `MethodHandles.lookup()` 时，可用它按调用方权限查找方法或字段访问句柄。句柄带有明确的方法类型。[MethodHandles API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/invoke/MethodHandles.html)

可运行示例。存为 `ReflectionDemo.java`，执行 `java ReflectionDemo.java`，输出 `用户名: Ada`。

```java
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.reflect.Field;

public class ReflectionDemo {
    public static void main(String[] args) throws ReflectiveOperationException {
        User user = new User("Ada");
        Field field = User.class.getDeclaredField("name");
        Label label = field.getAnnotation(Label.class);
        if (!field.trySetAccessible()) {
            throw new IllegalAccessException(field.getName());
        }
        System.out.println(label.value() + ": " + field.get(user));
    }
}

@Retention(RetentionPolicy.RUNTIME)
@interface Label {
    String value();
}

class User {
    @Label("用户名")
    private final String name;

    User(String name) {
        this.name = name;
    }
}
```

### 常用 API 与进阶主题

#### 集合与 Stream

| 需求 | 选用 | 常见边界 |
| --- | --- | --- |
| 有序、允许重复 | `List`、`ArrayList` | 按下标读取。需要可修改列表可用 `new ArrayList<>(source)` |
| 去重、检查成员 | `Set`、`HashSet`、`LinkedHashSet` | `add` 返回 `false` 表示已有该元素。`LinkedHashSet` 保留插入顺序 |
| 按键查值 | `Map`、`HashMap`、`LinkedHashMap`、`TreeMap` | 同键 `put` 会替换旧值。需同时读键和值时遍历 `entrySet()`。选用实现时注意顺序、比较规则与 `null` 支持 |
| 队列或栈 | `Queue`、`Deque`、`ArrayDeque` | `offer` 入队，`poll` 出队，`peek` 查看队首。作栈使用时用 `push` / `pop`。`ArrayDeque` 不接收 `null` |

哈希容器要求相等的键具有相同的 `hashCode`。使用自定义键时，应确保键留在容器期间，参与 `equals` 和 `hashCode` 的状态保持稳定。

| 列表来源 | 可修改性 |
| --- | --- |
| `new ArrayList<>()` | 可增删和替换 |
| `Arrays.asList(array)` | 固定大小，与数组共享元素修改 |
| `List.of(...)`、`List.copyOf(collection)` | 不支持增删或替换，拒绝 `null` 元素 |
| `Collections.unmodifiableList(list)` | 通过返回的视图不能修改，原列表的后续变化仍可见 |
| `stream.toList()` | Java 16 起支持，不允许增删或替换，流有既定元素顺序时，列表保留该顺序 |

流的中间操作如 `filter`、`map`、`distinct` 是惰性的，终结操作如 `toList()` 触发计算。流消费后须从数据源创建新流才能再次计算。需要可修改的结果时，用 `collect(Collectors.toCollection(ArrayList::new))`。从 JavaScript 迁移时可以按数据类型来读流，例如 `map` 把订单转成 ID，之后 `distinct` 按 ID 去重。[List API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/List.html) · [Stream API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Stream.html#toList())

可运行示例。存为 `OrderSummary.java`，执行 `java OrderSummary.java`，输出 `[9, 7]`。这个示例使用 Java 16 起的 `record` 和 `Stream.toList()`。

```java
import java.util.List;

public class OrderSummary {
    record Order(long id, long userId, boolean paid) {}

    public static void main(String[] args) {
        List<Order> orders = List.of(
                new Order(101, 7, false), new Order(102, 9, true),
                new Order(103, 7, true), new Order(104, 9, true));

        List<Long> userIds = orders.stream()
                .filter(Order::paid)
                .map(Order::userId)
                .distinct()
                .toList();

        System.out.println(userIds);
    }
}
```

#### 时间、文本与 I/O

- `LocalDate` 表示生日或账期日，`LocalDateTime` 表示无时区的当地日期时间，`Instant` 表示时间线上的时刻。把时刻显示为当地日期时明确 `ZoneId`。例如 `Instant.parse("2025-01-01T16:30:00Z").atZone(ZoneId.of("Asia/Shanghai")).toLocalDate()` 得到 `2025-01-02`。超时长度用 `Duration`。[java.time API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/package-summary.html)
- `String` 不可变。少量值用 `+` 拼接，在循环中不断追加时可用 `StringBuilder`。
- 二进制文件使用 `InputStream` / `OutputStream`，文本使用 `Reader` / `Writer` 或 `Files` 提供的文本 API，并明确编码。逐行读 UTF-8 可用 `Files.newBufferedReader(path, StandardCharsets.UTF_8)`，按前文的资源关闭规则管理 reader。

#### 多线程与共享状态

| 需求 | API 或规则 |
| --- | --- |
| 提交任务 | `Runnable` 无返回值，`Callable<V>` 可返回结果并声明受检异常。通过 `ExecutorService` 提交任务后，可用 `Future` 取结果或请求取消 |
| 停止接收任务 | `ExecutorService.shutdown()` 启动有序关闭，原有任务可继续。需要等待时用 `awaitTermination`。JDK 21 的 `ExecutorService` 支持 try-with-resources，其 `close()` 会等待任务结束 |
| 共享状态的可见性 | 对 `volatile` 字段的写入 happens-before 后续对同一字段的读取。`count++` 包含独立的读、改、写，仍可能丢失更新 |
| 原子性 | 单个计数可用 `AtomicInteger.incrementAndGet()`。涉及读余额再扣款等跨步骤不变式时，应让所有相关访问遵守同一套同步规则 |
| 延时和周期任务 | 进程内用 `ScheduledExecutorService`，日历时间或多实例协调见[定时任务](#定时任务) |

JDK 21 的虚拟线程适合大量等待 I/O 的任务，用 `Executors.newVirtualThreadPerTaskExecutor()` 可为每个任务开启一条虚拟线程。CPU 密集计算的吞吐仍取决于可用处理器。[ExecutorService API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/ExecutorService.html) · [Java 内存模型](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html#jls-17.4.5) · [JEP 444](https://openjdk.org/jeps/444)

## 后端工程与数据中间件

### 构建与依赖管理

#### Maven 项目与依赖

本节以 Maven 3.x 的最新稳定版为准，用 `mvn -v` 确认本机实际运行的版本。[Apache Maven 下载页](https://maven.apache.org/download.cgi)

[POM 示例](./pom.xml)展示 Java 8 编译目标、BOM、插件和可选测试配置。[settings.xml 示例](./settings.xml)展示镜像、仓库认证和代理。在本目录运行 `mvn -s settings.xml validate` 验证项目模型和配置能被读取。业务项目按自身的 JDK 和依赖版本配置编译目标。

| 文件或区域 | 查什么 |
| --- | --- |
| `pom.xml` | 项目坐标、依赖、插件、构建 profile、模块和发布目标 |
| `~/.m2/settings.xml`、`${maven.home}/conf/settings.xml` | 本地仓、镜像、认证、代理。用户配置与全局配置合并，冲突时用户配置优先 |
| `MAVEN_ARGS`、`MAVEN_OPTS` | 前者给 `mvn` 传额外命令行参数，后者给运行 Maven 的 JVM 传参数 |
| `.mvn/maven.config`、`.mvn/jvm.config` | 前者给 `mvn` 传参数，每个参数一行。后者配置运行 Maven 的 JVM |
| `mvnw`、`mvnw.cmd` | 用项目指定版本的 Maven。JDK 另由项目环境或 Toolchains 选择 |

项目目录里的 `settings.xml` 需要用 `-s` 显式选中。`-gs` 选择全局 settings，`-Pdev` 激活 Maven 构建 profile。Spring 的运行时 profile 独立设置。[Maven Settings](https://maven.apache.org/settings.html) · [项目级 Maven 配置](https://maven.apache.org/configure.html)

| POM 概念 | 怎么用 |
| --- | --- |
| `groupId:artifactId:version` | 项目或制品的坐标。`.pom` 文件提供制品元数据 |
| `packaging` | 本项目的制品类型及默认插件绑定，常见 `jar`、`war`、`pom` |
| `type`、`classifier` | 依赖的制品类别与附加标识。例如 `test-jar` 通常对应扩展名 `.jar`、分类器 `tests` |
| `dependencies` | 引入直接依赖，Maven 根据 scope 解析传递依赖和 classpath |
| `dependencyManagement` | 集中声明依赖版本等规则。使用某个库仍在 `dependencies` 中声明 |
| BOM | 在 `dependencyManagement` 中用 `type=pom`、`scope=import` 导入相关库的版本规则。构建插件另行管理 |
| `build/plugins`、`pluginManagement` | 前者声明项目使用的插件及其执行，后者提供版本和默认配置。执行来自生命周期绑定、`executions` 或命令行目标 |
| `parent`、`modules` | 前者继承父 POM，后者聚合子模块。模块间使用代码仍需声明依赖 |

普通属性通过 `${属性名}` 引用。`maven.compiler.release` 配合 Compiler Plugin 指定目标 Java 版本，编译器须支持该目标。JDK 9+ 的 `--release` 同时约束语言版本、字节码版本和目标版本公开 API。项目常见目录为 `src/main/java`、`src/main/resources` 和对应的 `src/test/`，构建产物默认在 `target/`。资源由插件复制，开启 filtering 时才会替换资源文件里的文本占位符。[Maven POM](https://maven.apache.org/pom.html) · [Compiler Plugin 的 release](https://maven.apache.org/plugins/maven-compiler-plugin/examples/set-compiler-release.html)

| Scope | 主代码编译 | 测试 | 主程序运行 | 常见用途 |
| --- | --- | --- | --- | --- |
| `compile`（默认） | ✓ | ✓ | ✓ | 通用库 |
| `provided` | ✓ | ✓ | 运行环境提供 | 外部 Servlet 容器提供的 Servlet API |
| `runtime` | — | ✓ | ✓ | JDBC 驱动 |
| `test` | — | ✓ | — | JUnit 等测试库 |
| `system` | ✓ | ✓ | 运行环境提供 | `systemPath` 指向本机的 JAR，影响可移植性 |
| `import` | — | — | — | 在 `dependencyManagement` 中导入 BOM |

`provided` 和 `test` 不向下游传递。`optional=true` 让下游按需自行声明该依赖，`exclusions` 排除从当前依赖引入的传递路径。固定版本依赖发生冲突时，直接声明的版本优先。依赖管理先约束传递依赖，剩余冲突按路径最近、同深度先声明处理。用 `mvn dependency:tree -Dverbose` 看 Maven 实际选了哪一版。不同坐标的 JAR 仍可能包含同名类，遇到 `NoSuchMethodError` 时也要检查运行时 classpath。[Maven 依赖机制](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html)

#### Maven 仓库与发布

| 配置 | 含义 |
| --- | --- |
| `repositories` / `pluginRepositories` | 分别声明依赖和插件的下载源。Super POM 默认中央仓的 ID 是 `central` |
| `mirrors` / `mirrorOf` | `mirrorOf` 匹配原仓 ID，`central` 只匹配同名仓，`*` 匹配所有仓，`*,!repoId` 排除指定仓。Maven 为每个仓选一个镜像 |
| `servers` | 按实际访问目标的 ID 选择凭证。走镜像匹配 `mirror.id`，直连匹配仓库 ID，发布匹配发布目标 ID |
| `proxies` | 网络出口配置。`proxy.id` 和仓库 ID 各自独立 |
| `distributionManagement` | `deploy` 的远程发布目标。快照优先走 `snapshotRepository`，未配置时使用 `repository` |

Maven 先检查本地仓，再按仓库配置解析远程制品。镜像不可用时 Maven 不会绕回同一个原仓。需要回源时由企业仓库代理处理。`SNAPSHOT` 允许更新，已发布的 release 应保持不变。修复代理、镜像或认证后可用 `-U` 提前重试缺失的 release 和更新快照。凭证可用 `${env.变量}` 注入。[Maven 镜像](https://maven.apache.org/guides/mini/guide-mirror-settings.html) · [POM 发布仓库](https://maven.apache.org/pom.html#Repository) · [CLI 参数](https://maven.apache.org/ref/current/maven-embedder/cli.html)

#### Maven 生命周期与命令速查

`clean`、`default` 和 `site` 是独立的生命周期。调用一个 phase 会执行同一生命周期的前置 phase，插件的 goal 负责具体动作。运行 `package` 不会顺带执行 `clean`。[Maven 生命周期](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html)

| 命令 | 做什么 |
| --- | --- |
| `mvn -v` | 查 Maven、Java 版本和 Maven 实际使用的 Java 路径 |
| `mvn compile` / `mvn test` | 编译主代码 / 编译测试并运行单测 |
| `mvn package` / `mvn verify` | 打包 / 打包后执行绑定的验证。Failsafe 集成测试通常绑定 `integration-test` 与 `verify` |
| `mvn clean verify` | 清理旧构建产物后完整验证 |
| `mvn install` / `mvn deploy` | 安装到本地仓 / 发布到远程仓。应用启动用 `java -jar` 等运行命令 |
| `mvn -pl app -am verify` | 在根目录验证 `app` 和所需上游模块。`-amd` 选下游，`-N` 禁止递归子模块 |
| `mvn dependency:tree -Dverbose` | 查依赖版本、传递路径和冲突 |
| `mvn help:effective-pom -Dverbose` | 查合并后的 POM 及配置来源 |
| `mvn -s settings.xml help:effective-settings` / `mvn help:active-profiles` | 查仓库、镜像配置或实际激活的 Maven profile |

- 多模块构建由 reactor 排序。除项目依赖，还考虑同一构建中的插件、插件依赖和构建扩展。无其他排序关系时使用 `<modules>` 顺序。同一 reactor 可直接使用上游结果。单独构建下游时，上游制品须能从本地或远程仓库解析。本地未发布的改动可先 `install`，或从根目录用 `-pl app -am`。[Maven 多模块指南](https://maven.apache.org/guides/mini/guide-multiple-modules.html)
- 从 Failsafe 3.6.0 起，命令行 `-DskipTests` 跳过 Surefire 测试，Failsafe 另用 `-DskipITs`。旧版 Failsafe 也可能读取 `-DskipTests`。`-Dmaven.test.skip=true` 额外跳过测试编译。[Failsafe 跳过测试](https://maven.apache.org/surefire/maven-failsafe-plugin/examples/skipping-tests.html)
- IDEA 同步 Maven 负责更新项目模型和依赖。检查与 CI 的差异时，使用项目 Wrapper、同一 JDK、构建阶段和 profile。编译产物更新后，正在跑的 JVM 可能仍需重启。调试器通常可 HotSwap 方法体。字段、签名、Bean 定义及配置改动通常靠重启或 DevTools 重启。[Spring Boot DevTools](https://docs.spring.io/spring-boot/reference/using/devtools.html)
- 要复现制品，固定 Maven、JDK、依赖和插件版本，避免动态区间，并按需配置 `project.build.outputTimestamp`。多模块可用 `${revision}` 统一版本。Maven 3 发布时按需使用 Flatten Maven Plugin 生成供消费者使用的 POM。[可复现构建](https://maven.apache.org/guides/mini/guide-reproducible-builds.html) · [CI Friendly Versions](https://maven.apache.org/guides/mini/guide-maven-ci-friendly.html)

#### Gradle 命令速查

`settings.gradle(.kts)` 声明项目和子项目，`build.gradle(.kts)` 配置插件与依赖。用 `./gradlew`（Windows 用 `gradlew.bat`）启动项目指定的 Gradle 版本。应用 Java 插件后可用下列任务。[Gradle Java 插件](https://docs.gradle.org/current/userguide/java_plugin.html) · [依赖诊断](https://docs.gradle.org/current/userguide/viewing_debugging_dependencies.html)

| 目的 | 命令 |
| --- | --- |
| 编译主代码并处理资源 | `./gradlew classes` |
| 运行测试 / 构建并执行检查 | `./gradlew test` / `./gradlew build`，JAR 通常在 `build/libs/` |
| 查运行时依赖树 | `./gradlew dependencies --configuration runtimeClasspath` |
| 查依赖版本如何选中 | `./gradlew dependencyInsight --dependency mysql-connector-j --configuration runtimeClasspath` |
| 查子项目依赖 | `./gradlew :app:dependencies --configuration runtimeClasspath` |

### JDBC 与数据库访问演进

JDBC 是 Java SE 的数据库访问 API。典型调用链是 `Java 程序 → JDBC API → 数据库驱动 → 数据库`。用 MySQL 时运行时依赖是 `com.mysql:mysql-connector-j`（Maven `runtime`、Gradle `runtimeOnly`），版本由兼容的 BOM 管理或显式指定。当前常见驱动可通过服务提供机制发现。[MySQL Connector/J 坐标](https://dev.mysql.com/doc/connector-j/en/connector-j-installing-maven.html) · [JDBC DriverManager](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/DriverManager.html)

| 对象 | 作用 |
| --- | --- |
| `DriverManager` / `DataSource` | 取得连接。`DataSource` 是否提供池化取决于实现 |
| `Connection` | 一次数据库连接，负责自动提交、提交和回滚 |
| `PreparedStatement` | 通过 `?` 绑定值并执行 SQL。驱动可能在客户端模拟，也可能在服务器上预编译 |
| `ResultSet` | 结果游标。用 `next()` 定位到下一行，再读取列 |
| `SQLException` | 数据库访问异常，可查看 SQLState、错误码和异常链 |

把例子保存为 `UserLookup.java`，用 JDK 21 编译。在可连接的 MySQL 数据库中创建 `app_user(id BIGINT PRIMARY KEY, name VARCHAR(100))`，添加 `id=1`、`name='Ada'`，设置 `DB_URL`（如 `jdbc:mysql://localhost:3306/app`）、`DB_USERNAME` 和 `DB_PASSWORD`。运行 `javac UserLookup.java` 编译，再用 `java -cp ".:$MYSQL_CONNECTOR_JAR" UserLookup` 启动（Windows 的 classpath 分隔符为 `;`），其中 `MYSQL_CONNECTOR_JAR` 是驱动 JAR 的路径。有该用户时输出 `Ada`，查不到时输出 `用户不存在`。

参数从 1 开始。`try-with-resources` 按逆序关闭游标、语句和连接。动态的表名、列名、排序方向应从固定白名单选择，`?` 用于 SQL 值。[JDBC PreparedStatement](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/PreparedStatement.html) · [Connector/J 预编译选项](https://dev.mysql.com/doc/connector-j/en/connector-j-connp-props-prepared-statements.html)

```java
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;

public class UserLookup {
    public static void main(String[] args) throws SQLException {
        String sql = "SELECT name FROM app_user WHERE id = ?";
        try (Connection conn = DriverManager.getConnection(
                    System.getenv("DB_URL"), System.getenv("DB_USERNAME"), System.getenv("DB_PASSWORD"));
             PreparedStatement query = conn.prepareStatement(sql)) {
            query.setLong(1, 1L);
            try (ResultSet rows = query.executeQuery()) {
                System.out.println(rows.next() ? rows.getString("name") : "用户不存在");
            }
        }
    }
}
```

#### JDBC 事务与连接池

- 新 JDBC 连接默认开启 `autoCommit`，每条语句在**完成**时独立提交。对 `SELECT`，JDBC 规定关联 `ResultSet` 关闭时语句完成。在进行中的事务里切换自动提交状态会提交该事务。[Connection.setAutoCommit](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/Connection.html#setAutoCommit(boolean))
- 多条 SQL 的本地事务在同一 `Connection` 上执行，先 `setAutoCommit(false)`，成功后 `commit()`，失败时显式 `rollback()` 再关闭连接。`executeUpdate()` 返回的受影响行数需要按业务检查。更新 0 行可能表示条件没匹配。`close()` 时仍有活动事务的结果取决于驱动。[Connection.close](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/Connection.html#close())
- 池化复用连接资源。调用池化连接的 `close()` 通常归还连接，池负责重置会话状态。别跨线程共享连接、语句或结果集。长事务会持续占用连接。估算 `实例数 × maximumPoolSize` 时，给数据库上的其他应用和运维操作留余量。
- `connectionTimeout` 是从 HikariCP 借连接的最大等待时间。SQL 查询超时由 JDBC、框架或数据库设置。`@Transactional(timeout=…)` 是新事务的时长预算，应用代码不会在到点时自动被中断。HikariCP 还常见 `minimumIdle`、`idleTimeout`、`maxLifetime` 和 `keepaliveTime`。[HikariCP 配置](https://github.com/brettwooldridge/HikariCP#configuration-knobs-baby) · [Spring 事务设置](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html)
- Spring 的本地 JDBC 事务中，`JdbcTemplate` 与按同一 `DataSource` 配置的 MyBatis-Spring Mapper 会复用事务连接。手写 JDBC 可用 `DataSourceUtils.getConnection` / `releaseConnection`。直接调用原连接池的 `getConnection()` 会另借连接。[Spring JDBC 事务管理](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/jdbc/datasource/DataSourceTransactionManager.html) · [MyBatis-Spring 事务](https://mybatis.org/spring/transactions.html)

| 数据访问方式 | 封装了什么 |
| --- | --- |
| 原生 JDBC | 驱动连接、SQL、参数绑定和结果读取，调用方管理资源和映射 |
| Spring JDBC（`JdbcTemplate`、`JdbcClient`） | 简化 JDBC 资源管理、异常和参数处理，SQL 由调用方控制 |
| MyBatis / MyBatis-Plus | Mapper 接口连接 SQL 与对象映射，Plus 提供常用 CRUD 和插件 |
| JPA / Hibernate | 通过实体与关联做对象关系映射，需要检查实际生成 SQL 和查询次数 |
| Spring Boot | 通过依赖和条件配置装配选定的数据源、连接池和数据访问框架 |

### Spring Boot 学习顺序

顺着一次 `POST /orders` 查代码，先看请求如何到达 Controller，再查 Service 的事务边界、Mapper 对应的 SQL、数据库结果和 HTTP 响应。以下以 Servlet MVC、MyBatis 和 MySQL 为例。

```text
HTTP → Servlet 容器 / Filter → DispatcherServlet / Interceptor
     → Controller（绑定并校验 DTO）→ Service（业务与事务）
     → Mapper → JDBC / DataSource → MySQL
     → 返回值处理 → HTTP 响应
```

#### Java Web 与 Servlet

| 概念 | 作用 |
| --- | --- |
| Tomcat | 常见 Servlet 容器，监听端口并管理 Web 应用和 Servlet 生命周期 |
| `HttpServlet` | 通过 `HttpServletRequest` / `HttpServletResponse` 处理 HTTP 请求和响应 |
| Filter / Listener | Filter 位于 Servlet 调用链，可做日志、编码、CORS 和安全。Listener 接收应用、请求或 Session 的生命周期事件 |
| Cookie / Session | Cookie 保存在客户端，服务端 Session 可用 `JSESSIONID` 等标识关联请求。身份和租户以服务端校验结果为准 |
| Context Path / WAR | 前者是 Web 应用的路径前缀，后者是可部署到兼容 Servlet 容器的归档 |

排查链路时先核对 URL、HTTP 方法、Header、Query、Body、`Content-Type` 和状态码。调试跨域时检查响应头。需要预检时，同时核对浏览器发出的 `OPTIONS`，认证和授权由安全层执行。对老项目先识别 `javax.servlet`，Spring Boot 3+ 的 Servlet 栈使用 `jakarta.servlet`。[Jakarta Servlet 规范](https://jakarta.ee/specifications/servlet/) · [Spring Boot 3.0 迁移](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide)

#### Spring Framework 核心容器

| 概念 | 怎么查 |
| --- | --- |
| IoC、DI、Bean | 控制反转将对象管理交给容器。依赖注入将依赖传给对象。容器管理的对象称为 Bean |
| `BeanFactory` / `ApplicationContext` | 前者提供基础 Bean 管理，后者还提供配置环境、事件等应用级能力 |
| 注册 Bean | `@Component`、`@Service`、`@Repository`、`@Controller` 由组件扫描注册。`@Configuration` + `@Bean` 适合自定义创建过程和第三方对象。老项目也可能用 XML 或 `FactoryBean` |
| 注入 Bean | 必需依赖优先构造器注入，单构造器可省 `@Autowired`。按类型有多个候选时用 `@Qualifier` 或 `@Primary`，无法消歧时可报 `NoUniqueBeanDefinitionException` |
| `@Resource` / `@Inject` | `@Resource` 以名称为主，未指定名称且默认名称找不到时可按类型匹配。`@Inject` 支持按类型注入，可配合 `@Named` |
| 作用域、生命周期 | 默认 `singleton` 每个容器每个 Bean 定义一份。`prototype` 每次请求该 Bean 可创建新实例。Web 环境常见 `request` / `session`。Bean 依次经历实例化、注入、初始化，容器关闭时管理适用的销毁回调 |

容器的单例语义与线程安全独立。Service 等共享 Bean 的每请求状态放在方法局部变量或合适作用域里。另可按需查 `@PostConstruct`、`@PreDestroy`、`@EventListener`、SpEL 和 `ConversionService`。[Spring 容器参考](https://docs.spring.io/spring-framework/reference/core/beans.html)

`BeanFactoryPostProcessor` 可在普通 Bean 实例化前调整 Bean 定义。`BeanPostProcessor` 在单个 Bean 初始化前后处理实例，代理也可在此阶段创建。[Spring 容器扩展点](https://docs.spring.io/spring-framework/reference/core/beans/factory-extension.html)

**AOP 与代理**

- 切点（pointcut）选择方法，通知（advice，例如 `@Before`、`@AfterReturning`、`@Around`）定义何时执行增强。Spring AOP 的 join point 是方法执行。日志、事务、指标等可通过代理统一处理。
- JDK 代理暴露接口，CGLIB 用子类代理。`final` 类不能使用 CGLIB 子类代理。`final`、`private` 等无法重写的方法也无法由该子类增强。经代理暴露的方法才会经过拦截器。同类 `this.xxx()` 和直接 `new` 的调用都不会经过该 Bean 代理。
- Spring Boot 3.x 的 AspectJ starter 是 `spring-boot-starter-aop`，Boot 4.x 使用 `spring-boot-starter-aspectj`。Spring 的代理式 AOP 与完整的 AspectJ 编译期或加载期织入是不同机制。[Spring 代理机制](https://docs.spring.io/spring-framework/reference/core/aop/proxying.html) · [Spring Boot 4.0 迁移](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide)

##### Spring 事务与回滚

这里的 `@Transactional` 指 Spring 默认代理模式中的**本地 JDBC 事务**。Service 是常见事务边界。通过已注入的 Service Bean 调用可被代理拦截的方法，事务管理器会按传播规则使用相应连接。换到 `@Async` 等其他线程需重新确定事务边界。响应式事务用 Reactor 上下文和对应的事务管理器。[Spring 声明式事务](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html)

| 规则 | 查什么 |
| --- | --- |
| 回滚 | 默认运行期异常和 `Error` 触发回滚，受检异常默认不触发回滚。`rollbackFor` / `noRollbackFor` 可改变规则。Spring Framework 6.2+ 可用 `@EnableTransactionManagement(rollbackOn = ALL_EXCEPTIONS)` 改全局默认 |
| 捕获异常 | 方法捕获异常后正常返回，代理通常尝试提交。如果共享事务已标记 rollback-only，提交时仍会回滚，外层可能收到 `UnexpectedRollbackException` |
| 自调用 | `this.xxx()` 绕过代理，内层事务参数不会生效，已存在的外层事务仍有效。需要不同事务边界时将方法放在另一个 Bean，或用 `TransactionTemplate` 显式管理 |
| `isolation` / `timeout` / `readOnly` | 隔离与超时通常在新事务生效，加入事务时遵循既有设置。`readOnly` 是事务子系统的提示，实际写入限制取决于实现和配置 |
| 多数据源 | 事务管理器与真正执行 SQL 的 `DataSource` 必须配对。可以显式指定 `@Transactional(transactionManager = "...")`。路由数据源应在获取事务连接前确定路由 |

| 传播行为 | 已有事务 | 没有事务 |
| --- | --- | --- |
| `REQUIRED`（默认） | 加入同一物理事务 | 新建事务 |
| `REQUIRES_NEW` | 挂起外层，独立提交或回滚。本地 JDBC 通常还要借一条连接 | 新建事务 |
| `NESTED` | 依赖事务管理器支持，JDBC 常用同一事务内的保存点 | 新建事务 |
| `SUPPORTS` | 加入 | 无实际事务执行 |
| `NOT_SUPPORTED` | 挂起，无实际事务执行 | 无实际事务执行 |
| `MANDATORY` | 加入 | 抛异常 |
| `NEVER` | 抛异常 | 无实际事务执行 |

脏读是读到未提交数据，不可重复读是同一行前后读出不同已提交值，幻读是同一查询条件前后匹配的行集合改变。`DEFAULT` 沿用数据库设置。下表是 SQL 标准规定的最低保证，数据库实现可能提供更强的保证。[JDBC 隔离级别](https://docs.oracle.com/javase/tutorial/jdbc/basics/transactions.html)

| 隔离级别 | 允许出现的现象 |
| --- | --- |
| `READ_UNCOMMITTED` | 脏读、不可重复读、幻读 |
| `READ_COMMITTED` | 不可重复读、幻读 |
| `REPEATABLE_READ` | 幻读 |
| `SERIALIZABLE` | 上述三种现象均避免 |

MySQL InnoDB 默认 `REPEATABLE READ`。同一事务的普通一致性读通常复用首次一致性读建立的快照，也能看到自身的修改。锁定读和写操作使用当前状态，锁范围取决于 SQL 条件和索引。[Spring 事务传播](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/tx-propagation.html) · [MySQL InnoDB 隔离级别](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html)

多个独立资源的协调需要单独设计。跨库原子提交取决于资源和协调器的 XA / JTA 支持。可接受最终一致性时，常用本地事务消息表（outbox）或 Saga。缩短本地数据库事务，避免长时间持锁等待远程 HTTP、支付等调用。

#### Spring MVC 处理请求

`DispatcherServlet` 是 MVC 的入口，`HandlerMapping` 匹配处理器，`HandlerAdapter` 调用 Controller。`@RequestMapping` 可统一声明路径前缀，`@GetMapping`、`@PostMapping` 等按 HTTP 方法声明路由。`consumes` 匹配请求内容类型，`produces` 参与响应的内容协商。[Spring MVC 注解式控制器](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller.html)

| 查什么 | 入口 |
| --- | --- |
| Path / Query / 表单 | `@PathVariable` 读路径模板，`@RequestParam` 读请求参数，`@ModelAttribute` 可将字段绑定到对象 |
| JSON / Header / Cookie | `@RequestBody` 用 `HttpMessageConverter` 读请求体。头和 Cookie 用 `@RequestHeader`、`@CookieValue` |
| 上传 | `MultipartFile`、`@RequestPart`。校验大小、文件类型和存储位置 |
| 输出 | `@RestController` 组合了 `@Controller` 与 `@ResponseBody`，JSON 常由 Jackson 处理。`ResponseEntity<T>` 还能设置状态码和头，传统视图可用 `ModelAndView` |
| 跨请求处理 | Servlet Filter 管较外层请求链。MVC `HandlerInterceptor` 贴近处理器。`WebMvcConfigurer` 定制 MVC。认证授权优先使用 Spring Security Filter 链 |
| HTTP 错误响应 | `@RestControllerAdvice` + `@ExceptionHandler` 将失败转换为稳定的状态码和响应体。记录业务错误码、字段错误或 trace ID，便于定位 |

- Bean Validation 2.0 使用 `javax.validation`，从 3.0 起迁移到 `jakarta.validation`。Spring Boot 3+ 的示例使用新包名。[Bean Validation 3.0 规范](https://jakarta.ee/specifications/bean-validation/3.0/jakarta-bean-validation-spec-3.0.html)
- Bean Validation 校验 DTO 中的 `@NotNull`、`@NotBlank`、`@Positive` 等约束。`@Valid` 触发级联校验，`@Validated` 支持分组。Spring MVC 6.1+ 可内建方法校验，例如 `@RequestParam @Min(1) int page`。非法输入通常返回 400。参数绑定失败、媒体类型不支持和服务异常可分别先查 400、415、500。
- 对象参数校验常见 `MethodArgumentNotValidException`，方法校验常见 `HandlerMethodValidationException`。`BindingResult` 紧跟对应参数时可接收该参数的绑定和校验错误。库存、权限和状态机等业务规则仍在 Service 判断。[Spring MVC 校验](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-validation.html)
- Controller 接收请求 DTO，Service 执行业务规则与事务，DAO / Mapper 访问数据。响应 DTO / View Object（VO）承载前端用到的字段，可避免持久化字段随接口直接暴露。Mapper、Repository、DTO、VO、Entity、DO 的具体命名以项目约定为准。

**下单练习的接口与事务**

片段适用于 Java 17+、Spring Boot 3.2–3.5 或 4.x 的 Servlet MVC 项目，需引入对应的 MVC Starter、`spring-boot-starter-validation`、匹配版本的 MyBatis Starter 和 MySQL 驱动。请求 DTO 通过 `@Valid` 校验，Service Bean 使用上节的本地 JDBC 事务。Mapper 接口和数据库准备见下一节。

```java
// @RestController 中的方法与请求 DTO。省略 import、类声明与构造器注入。
record CreateOrderRequest(@Positive long productId, @Positive int quantity) {}

@PostMapping("/orders")
@ResponseStatus(HttpStatus.CREATED)
void createOrder(@Valid @RequestBody CreateOrderRequest request) {
    orderService.create(request.productId(), request.quantity());
}
```

```java
// Spring 管理的 OrderService 方法，接收已校验的正数参数。
@Transactional
public void create(long productId, int quantity) {
    orderMapper.insert(productId, quantity);
    if (orderMapper.decreaseStock(productId, quantity) != 1) {
        throw new InsufficientStockException(productId);
    }
}
```

`InsufficientStockException` 继承 `RuntimeException`。异常先穿过 Service 代理触发回滚，随后由 `@RestControllerAdvice` 映射为 409。字段验证通过之后才进入 Controller 的方法体，因此数量为 0 时不会建订单或扣库存。[Spring MVC 异常处理](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-exceptionhandler.html) · [Spring 事务回滚](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/rolling-back.html)

| 验证场景 | 预期 |
| --- | --- |
| 正数、商品存在且库存充足 | `201`，新增一条订单，库存减少对应数量 |
| 数量为 0 | `400`，数据库保持请求前状态 |
| 商品存在但库存不足 | `409`，扣减 SQL 影响 0 行，先前插入的订单被回滚，库存保持原值 |

#### MyBatis 访问数据库

MyBatis 通过 Mapper 代理将接口方法映射到 SQL，绑定参数并把结果映射回 Java 对象。MyBatis-Spring 使用 `SqlSessionTemplate` 管理会话。同一 Spring 事务、同一 `SqlSessionFactory` 下可复用同一 `SqlSession`，事务管理器与它应配置同一 `DataSource`。[MyBatis-Spring 事务](https://mybatis.org/spring/transactions.html)

- Maven 项目依赖 `org.mybatis.spring.boot:mybatis-spring-boot-starter`，版本由项目按 Boot 兼容表选择。Starter 3.0 支持 Boot 3.2–3.5，4.0 支持 Boot 4.0+。连接 MySQL 需 `com.mysql:mysql-connector-j` 运行时依赖。优先按 Boot BOM 的受管版本选择驱动。[MyBatis Starter 兼容表](https://mybatis.org/spring-boot-starter/mybatis-spring-boot-autoconfigure/#Requirements)
- 配好 `spring.datasource.url`、`spring.datasource.username`、`spring.datasource.password`，账号凭证从环境或密钥管理注入。在 Mapper 接口上用 `@Mapper`，或在配置类统一 `@MapperScan`。使用 XML 时检查 `mybatis.mapper-locations`（如 `classpath*:mapper/**/*.xml`），`namespace` 对应接口全限定名，语句 `id` 对应方法名。
- `#{name}` 生成 JDBC 参数占位符并用 `TypeHandler` 绑定值。`${name}` 直接生成 SQL 文本，只允许固定白名单标识符等经过控制的片段。动态 SQL 的 `<if test>`、`<choose>`、`<foreach>`、`<bind>` 可用 OGNL。多参数用 `@Param` 给出稳定名称。[MyBatis XML 映射](https://mybatis.org/mybatis-3/sqlmap-xml.html) · [MyBatis 动态 SQL](https://mybatis.org/mybatis-3/dynamic-sql.html)

下单练习使用 `product(id, stock)` 与 `orders(id, product_id, quantity)` 两张支持事务的 InnoDB 表，`id` 是主键，订单 ID 由数据库生成。`product.stock` 是非负整数。库存更新用一条带条件的 SQL，避免先读后写的并发窗口。这里选择用注解绑定两条短 SQL。

```java
@Mapper
interface OrderMapper {
    @Insert("INSERT INTO orders (product_id, quantity) VALUES (#{productId}, #{quantity})")
    int insert(@Param("productId") long productId, @Param("quantity") int quantity);

    @Update("UPDATE product SET stock = stock - #{quantity} "
            + "WHERE id = #{productId} AND stock >= #{quantity}")
    int decreaseStock(@Param("productId") long productId, @Param("quantity") int quantity);
}
```

| 主题 | 常查项 |
| --- | --- |
| 结果与主键回填 | 简单列用 `resultType` 或别名，复杂映射用 `resultMap`、`association`、`collection`。枚举、JSON 或自定义类型用 `TypeHandler`。数据库生成主键可查 `useGeneratedKeys`、`keyProperty` |
| 一级缓存 | 默认 `localCacheScope=SESSION`，在同一 `SqlSession` 中相同查询可能取到同一个对象引用。更新、提交、回滚或清理会清缓存。可用 `STATEMENT` 缩短作用域 |
| 二级缓存 | 可按 Mapper namespace 配置、跨会话共享，`useCache` 控制此级。使用时要考虑更新失效与多实例一致性 |
| MyBatis-Plus | `BaseMapper` 提供通用 CRUD，Wrapper 构造条件，`Page` / `IPage` 配合分页拦截器。逻辑删除、乐观锁和自动填充要检查配置，自动填充通常看 `FieldFill` 与 `MetaObjectHandler` |
| 性能和排错 | 先核对实际 SQL、绑定参数、执行计划、索引、锁等待和连接池。循环查询注意 N+1，深分页检查 offset 成本，批量写入评估事务与批大小 |

[MyBatis 本地缓存](https://mybatis.org/mybatis-3/java-api.html#local-cache) · [MyBatis-Plus 配置](https://baomidou.com/reference/)

#### Spring Boot 整合与启动

`SpringApplication.run(...)` 准备环境并创建应用上下文，根据依赖和条件完成组件扫描、自动配置和 Bean 注册。Servlet MVC 项目常由 Boot 装配内嵌 Tomcat、注册 `DispatcherServlet`。`@SpringBootApplication` 组合了 `@SpringBootConfiguration`、`@EnableAutoConfiguration` 和 `@ComponentScan`。启动类通常放在项目的根包。JPA 实体、MyBatis Mapper 和 `@ConfigurationProperties` 的注册还要检查各自的扫描规则。[Boot 项目结构](https://docs.spring.io/spring-boot/reference/using/structuring-your-code.html)

`ApplicationRunner` 和 `CommandLineRunner` 在应用上下文刷新后、`SpringApplication.run` 返回前执行。它们分别接收解析后的 `ApplicationArguments` 和原始字符串参数。[Boot 启动回调](https://docs.spring.io/spring-boot/reference/features/spring-application.html)

| 目标 | 查什么 |
| --- | --- |
| 选依赖 | Starter 是一组依赖入口，BOM 管受支持组件的版本。Maven 可继承 `spring-boot-starter-parent` 或导入 `spring-boot-dependencies`，Gradle 可通过 `platform(...)` 使用 BOM |
| 选 Web 版本 | Spring Boot 3.x / 4.x 都要求 Java 17 起，具体 JDK 上限与工具版本看所用发布线。MVC 在 3.x 常用 `spring-boot-starter-web`，4.x 用 `spring-boot-starter-webmvc`，旧 `-web` 在 4.0 标记弃用 |
| 理解自动配置 | `@ConditionalOnClass`、`@ConditionalOnProperty`、`@ConditionalOnMissingBean` 根据依赖、属性或既有 Bean 决定哪些配置生效。用 `--debug` 或 Actuator `conditions` 排查 |
| 绑定配置 | 少量值可用 `@Value`，成组字段用 `@ConfigurationProperties` 并用 `@ConfigurationPropertiesScan` 或 `@EnableConfigurationProperties` 注册。环境变量、命令行和测试配置可覆盖 `application.yml` / `.properties` |
| 测试 | 单元测试覆盖业务规则，MVC / 数据层切片验证绑定和 SQL，`@SpringBootTest` 验证应用上下文与关键集成。包含数据库约束或真的事务回滚时用真实兼容数据库或 Testcontainers |
| 可观测性 | Actuator 提供健康、指标和条件分析。`env` / `configprops` 可查配置来源和绑定。限制生产端点的暴露与权限，日志用 trace ID 关联请求、SQL 和下游调用 |

[Boot 3.5 系统要求](https://docs.spring.io/spring-boot/3.5/system-requirements.html) · [Boot 4.0 迁移与 Starter](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide) · [Boot 外部化配置](https://docs.spring.io/spring-boot/reference/features/external-config.html)

常见配置优先级从低到高为包内通用文件 → 包内 profile 文件 → 包外通用文件 → 包外 profile 文件 → 环境变量 → JVM 系统属性 → 应用命令行参数。这个顺序描述默认搜索位置与常用来源。比如 `java -Dserver.port=8081 -jar app.jar --server.port=8082` 默认使用端口 `8082`。同一位置若两种格式均有同名属性，`.properties` 优先于 YAML。[Boot 外部化配置](https://docs.spring.io/spring-boot/reference/features/external-config.html)

- 普通库 JAR 的类和资源位于归档根目录，依赖通过外部 classpath 提供。Boot 可执行 JAR 将应用放到 `BOOT-INF/classes/`，依赖放到 `BOOT-INF/lib/`，使用 `java -jar app.jar` 启动。
- Maven 用 Boot 插件的 `repackage` 生成可执行 JAR，Gradle 用 `bootJar`。继承 Boot 父 POM 时，声明插件可复用父 POM 的执行配置。仅导入 BOM 时需自行管理插件版本并绑定 `repackage`。发布同模块的普通 JAR 和可执行 JAR 时可给后者配置 `classifier`。部署到外部 Servlet 容器时按项目版本配置兼容的 WAR。[Boot Maven 打包](https://docs.spring.io/spring-boot/maven-plugin/packaging.html) · [Boot Gradle 打包](https://docs.spring.io/spring-boot/gradle-plugin/packaging.html)
- Flyway / Liquibase 管数据库迁移。Docker Compose 可提供本地联调依赖。Testcontainers 与 `@ServiceConnection` 可用于测试。生产关注外置配置、健康检查、优雅停机与日志脱敏。AOT / Native Image 适合有明确启动时间和资源目标的项目，需留意反射和动态代理限制。

| 现象 | 先查 |
| --- | --- |
| 启动失败 | 沿 `Caused by` 找最具体错误，核对端口、配置、Bean 候选、数据源和依赖版本 |
| Bean / Mapper 注入失败 | 根包、`@ComponentScan`、`@MapperScan`、模块依赖、profile 和测试上下文 |

#### Spring Cloud 微服务协作

Spring Cloud 为多个应用提供服务发现、分布式配置、网关、调用和容错能力。升级前先查 Boot、Cloud release train 与 Spring Cloud Alibaba 的兼容表，并使用各自 BOM 管控相关版本。[Spring Cloud](https://spring.io/projects/spring-cloud) · [Spring Cloud Alibaba](https://sca.aliyun.com/)

| 概念 | 工具及排查入口 |
| --- | --- |
| 服务注册与发现 | Nacos、Eureka 或平台服务发现。检查 `spring.application.name`、命名空间 / group、实例健康、网络和实际端口 |
| 配置中心 | Nacos Config、Spring Cloud Config。检查 dataId、环境、属性优先级和刷新行为，必要时用 Actuator 看实际来源 |
| 服务间 HTTP / RPC | OpenFeign 用 `@FeignClient` 声明 HTTP 调用，Spring HTTP Service Clients 用 `@HttpExchange`。Dubbo 常用 `@DubboReference`，Triple 可配合 Protobuf IDL 做跨语言 RPC |
| 网关 | Spring Cloud Gateway 常按路径、域名或 Header 路由，可负责统一鉴权、限流和灰度。排查直连正常而网关失败时检查路由、发现、转发头和超时 |
| 负载和容错 | LoadBalancer 选择实例，Sentinel / Resilience4j 提供限流、熔断等能力。超时需协调调用链的总预算，重试只用于可重试且幂等或去重的操作 |

OpenFeign 在 Spring Cloud 已进入功能完备阶段，升级或新项目可同时查 HTTP Service Clients。排障时区分发现失败、连接失败、下游 HTTP 错误、超时和熔断。契约还需核对 Method、路径、Header、DTO 和错误语义。[Spring Cloud OpenFeign](https://docs.spring.io/spring-cloud-openfeign/reference/) · [Spring HTTP Service Clients](https://docs.spring.io/spring-framework/reference/integration/rest-clients.html#rest-http-service-client)

### 数据库、缓存

数据库、索引与执行计划见[数据库笔记](../数据库使用/README.md)。缓存侧先查 key、命中率与回源次数，再检查 TTL（到期失效）、内存压力触发的淘汰，以及缓存数据和数据库的更新时间。应用常在数据库提交后删除对应缓存，下一次读取再回源填充。更新失败、并发回填和消息重试都可能使数据暂时陈旧，需要按可容忍时长设计失效与重试。

不存在的 key 反复回源是穿透，单个热点 key 失效后集中回源是击穿，大量 key 同时失效引发的回源高峰是雪崩。可分别检查空值缓存、热点互斥重建和错开 TTL。分布式锁的租约可能先于持有者结束，关键写入还应有版本校验、数据库约束或幂等性。实现及客户端详见[名词解析](#名词解析)。

### 消息队列

| 要查什么 | RabbitMQ | Kafka |
| --- | --- | --- |
| 数据与顺序 | Exchange 路由到队列。重投递或并行消费会影响处理顺序 | Topic 由分区组成，顺序在分区内建立。同一业务 key 通常路由到同一分区 |
| 发布与消费进度 | publisher confirm 确认 Broker 接收，消费者 ACK 表示处理完成。NACK 后是否重入队或转死信取决于参数和队列配置 | 传统消费组提交下一条待消费的 offset。业务已提交、位点未提交时重启，记录可能重读 |
| 延时 | 固定档位可用队列 TTL + DLX。RabbitMQ 4.4 起 quorum queue 可用 `x-opt-delivery-time` 设置首次可投递时间 | 普通 Topic 没有生产者为单条记录设置首次可消费时间的原生机制 |

[RabbitMQ 发布与消费确认](https://www.rabbitmq.com/docs/confirms) · [RabbitMQ TTL](https://www.rabbitmq.com/docs/ttl) · [RabbitMQ quorum queue 延时消息](https://www.rabbitmq.com/docs/quorum-queues#delayed-messages) · [Kafka 交付语义](https://kafka.apache.org/44/design/design/)

Kafka 4.2 起生产可用的 share group 支持多个消费者协同读取同一分区，按记录确认并统计投递次数。需要按有序流处理时检查是否应使用传统消费组。[Kafka 4.2 升级说明](https://kafka.apache.org/42/getting-started/upgrade/#notable-changes-in-420)

发布端记录确认或发送结果。消费端在可持久化的业务操作成功后 ACK 或提交 offset，按业务唯一键或幂等键去重。对短暂失败设退避重试，超限转死信或人工处理。至多一次、至少一次和恰好一次要分别核对覆盖范围，Broker 的交付语义无法单独保证外部数据库或支付副作用恰好一次。

延时关单可按业务规模选择以下实现。RabbitMQ 旧版使用 TTL + 死信时，建议每个固定 TTL 一条等待队列。在同一队列里混合不同的单条消息 TTL，先到期的消息可能要等到队头才进入死信。[RabbitMQ TTL](https://www.rabbitmq.com/docs/ttl)

| 延时一次的实现 | 查什么 |
| --- | --- |
| MQ 延时消息 | 消费前重新核对订单状态和到期时间，处理迟到、重复投递与失败重试 |
| Redis ZSET | 用到期时间当 score，需要能恢复领取后、处理前宕机的任务 |
| 数据库扫描 | 保存 `expire_at`，定时按待支付状态和到期时间分批查询，索引匹配扫描条件 |

支付和关单可能同时发生。关单用带订单 ID、待支付状态和到期条件的原子 `UPDATE`，根据受影响行数判断此次调用是否实际转换了状态。提交后还必须可靠发布事件时，可在同一事务写入 outbox，再由独立任务重试发送。消费端仍按事件 ID 去重。

### 定时任务

| 需求 | 选择 |
| --- | --- |
| 进程内定期刷新或轮询 | Spring `@Scheduled` 或 JDK `ScheduledExecutorService` |
| 日批、对账、统一管理时间与执行记录 | Quartz、XXL-JOB 等，按实际部署核对集群协调、失败重试、补跑和时区 |
| 每笔订单到期后执行一次 | 按[消息队列](#消息队列)中的延时方案实现，持久化待执行状态 |

`cron` 按日历时间触发，可用 `zone` 明确时区。`fixedDelay` 从上次任务结束起计时。`fixedRate` 按计划的起始时刻间隔调度。Spring 的每个应用实例都可注册自己的 `@Scheduled` 任务，多实例只能产生一份结果时，要有统一调度或协调执行，并确保重试幂等。[Spring 调度](https://docs.spring.io/spring-framework/reference/integration/scheduling.html) · [Cron 表达式](../../工具使用/Cron表达式/README.md)

在 Spring Boot 项目中使用包含 Spring Context 的 `spring-boot-starter`，将 `Jobs.java` 放入启动类组件扫描范围。`@EnableScheduling` 启用调度。

```java
import org.springframework.context.annotation.Configuration;
import org.springframework.scheduling.annotation.EnableScheduling;
import org.springframework.scheduling.annotation.Scheduled;

@Configuration(proxyBeanMethods = false)
@EnableScheduling
public class Jobs {
    @Scheduled(fixedDelay = 5000)
    public void poll() {
        // 本次结束 5 秒后再调用。
    }
}
```

Spring Boot 自动配置的平台线程调度器默认一个线程，可用 `spring.task.scheduling.pool.size` 调整。Java 21+ 启用 `spring.threads.virtual.enabled=true` 时，Boot 自动配置的虚拟线程调度器忽略池大小参数，所有 `fixedDelay` 任务仍在同一调度线程上运行。进程内调度会随进程停止，跨重启补跑需要持久化记录。[Boot 调度配置](https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html)

## 后端排障速查

先确认请求进了哪个环境和服务实例，再用同一次请求的 `traceId` 串起网关、应用和下游调用。定位到具体层之后，看该层的输入、耗时、返回值和异常栈。

| 现象 | 优先检查 |
| --- | --- |
| 接口 400、404、405 或浏览器报跨域 | 核对网关路径、HTTP 方法、`Content-Type` 和请求体结构。确认请求卡在 Filter、参数绑定、校验还是 Controller。[Spring MVC](#spring-mvc-处理请求) |
| 依赖缺失、版本冲突或启错环境 | 用 `mvn -v` 确认实际 JDK，用 `dependency:tree` 和 `help:effective-pom` 看最终依赖与配置。Boot 用 `--debug` 查自动配置条件，核对激活的 profile 和配置来源。[构建与依赖管理](#构建与依赖管理) · [Spring Boot](#spring-boot-整合与启动) |
| SQL 执行成功却没回滚 | 查调用是否经过事务代理，异常是否触发回滚规则，数据访问是否使用同一事务管理器对应的数据源。更换线程后单独确认事务边界。[Spring 事务](#spring-事务与回滚) |
| 接口 P99 升高 | 按请求分段测耗时。查 SQL 执行计划、行锁等待、连接池等待、外部调用耗时和缓存命中率。例如列表搜索前置通配符可能让普通 B-tree 索引无法按前缀缩小扫描范围。[JDBC 与连接池](#jdbc-与数据库访问演进) · [数据库笔记](../数据库使用/README.md) |
| 大量接口一起超时，CPU 却不高 | 看线程栈是否集中在连接池借用、网络 I/O 或锁等待。结合连接池的活跃连接和等待线程、执行器的任务队列和拒绝数定位。用 `jcmd <PID> Thread.print` 或 `jstack` 查看线程转储。 |
| 堆使用量持续走高或出现 `OutOfMemoryError`（OOM） | 先读异常消息和 GC 日志。垃圾回收（GC）后存活堆仍持续增长时，用 `jcmd` 或 `jmap` 获取堆直方图或堆转储，检查对象分布和引用链，例如无上限的本地缓存。出现本地内存或线程分配异常时查对应资源。用 JFR（Java Flight Recorder）分析分配、GC、线程等事件。转储可能包含业务数据，采集前按现场要求确认影响和存储位置。[JDK 诊断工具 jcmd](https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html) |
| 消息积压、重读或丢失 | 按发布确认、业务处理、消费确认或位点提交逐环节定位，查重试和死信路由。注入同一业务键的重复消息，验证副作用只执行一次。[消息队列](#消息队列) |

回归验证按故障路径选。优惠券计算用单测覆盖边界值。数据库回滚后缓存是否残留，用真实数据库和 Redis 跑集成测试。消息死信验证实际投递、重试和最终去向。

## 名词解析

### 主题索引

| 读到的关键词 | 对应章节 |
| --- | --- |
| JDK、JRE、JVM、JIT（Just-In-Time Compilation）、字节码、classpath、类路径 | [JDK、JRE 与 JVM](#运行体系jdk--jre--jvm) |
| Maven、POM、`settings.xml`、私服、mirror、proxy、BOM（Bill of Materials）、`dependencyManagement`、`SNAPSHOT`、parent、modules、reactor、`${revision}`、`mvnw`、构建 profile | [构建与依赖管理](#构建与依赖管理) |
| JDBC（Java Database Connectivity）、`Connection`、`PreparedStatement`、`ResultSet`、`DataSource`、HikariCP、池化 | [JDBC 与数据库访问演进](#jdbc-与数据库访问演进) |
| IoC（Inversion of Control）、DI（Dependency Injection）、Bean、`BeanFactory`、`ApplicationContext`、AOP（Aspect-Oriented Programming）、`@Transactional`、传播、隔离、回滚 | [Spring Framework 核心容器](#spring-framework-核心容器) · [事务与回滚](#spring-事务与回滚) |
| WAR（Web Application Archive）、Tomcat、Servlet、Filter、Cookie、Session | [Java Web 与 Servlet](#java-web-与-servlet) |
| Controller、`DispatcherServlet`、Interceptor、`HttpMessageConverter`、Bean Validation、`@Valid`、`@Validated` | [Spring MVC 处理请求](#spring-mvc-处理请求) |
| MyBatis、MyBatis-Plus、`SqlSession`、OGNL、`#{}`、`${}`、`resultMap`、`IPage`、逻辑删除、`FieldFill`、`MetaObjectHandler` | [MyBatis 访问数据库](#mybatis-访问数据库) |
| JAR（Java Archive）、Boot 可执行 JAR、`repackage`、Starter、自动配置、运行 profile、Actuator、Docker Compose | [Spring Boot 整合与启动](#spring-boot-整合与启动) |
| Nacos、OpenFeign、`@FeignClient`、网关、负载均衡、限流、熔断 | [Spring Cloud 微服务协作](#spring-cloud-微服务协作) |
| Redis、缓存穿透、击穿、雪崩、TTL（Time To Live，存活时间）、InnoDB、索引 | [数据库与缓存笔记](../数据库使用/README.md) |
| MQ、Kafka、RabbitMQ、ACK、NACK、DLQ、offset、分区、延时任务 | [消息队列](#消息队列) |
| `cron`、`@Scheduled`、fixedDelay、fixedRate、XXL-JOB | [定时任务](#定时任务) · [Cron 表达式](../../工具使用/Cron表达式/README.md) |

### 对象命名与分层

| 名称 | 常见含义 |
| --- | --- |
| Controller、Service | Controller 接收请求、处理协议与调用业务。Service 执行业务规则、编排用例并确定事务边界。 |
| DTO（Data Transfer Object） | 跨接口或跨层传输的对象。常见后缀 `Req` / `Resp` 分别表示请求和响应。`Cmd` 偏写操作意图，`Query` 偏读取条件。 |
| VO | 接口中常指 View Object，按页面或接口需求提供字段。DDD 中常指 Value Object，以属性值判断相等，通常不可变，例如带币种的金额。 |
| BO（Business Object） | 用例或 Service 内部组织业务数据的对象，可组合持久化对象、接口返回和计算结果。 |
| PO（Persistent Object） | 持久化映射对象。按表映射时，实例通常对应一行，字段对应列。对外响应使用专用模型以控制可见字段。 |
| DO | 领域包里可指 Domain Object，含业务状态、行为或规则。数据访问包里可指 Data Object，通常用于表行映射。 |
| Entity | JPA 的 `@Entity` 表示持久化实体。DDD 的实体靠稳定的业务身份识别。一个类可以承担两种角色。 |
| DAO、Mapper、Repository | DAO（Data Access Object）封装数据访问。MyBatis Mapper 把方法与 SQL 绑定。Repository 在 DDD 按聚合存取，在 Spring Data 也是数据访问接口。 |
| Converter、Assembler、Facade、Impl | Converter / Assembler 负责模型转换或组装。Facade 提供简化入口。`Impl` 常标记接口的具体实现。 |
| `adapter`、`app`、`domain`、`infra` | 常见分包。适配层接 HTTP、RPC 或消息。应用层编排用例。领域层管业务规则。基础设施层落库、访问缓存和外部系统。 |

**DDD（Domain-Driven Design）** 用业务通用语言建模，并通过限界上下文界定同一模型适用的范围。聚合是一组共同维护业务不变式的对象，外部通过聚合根操作。难以自然归属实体或值对象的业务规则可放入领域服务。**ACL（Anti-Corruption Layer，防腐层）** 在外部系统或上下文之间翻译协议、字段和语义，例如把第三方的订单状态映射成内部状态。

### 常见库、组件与运维术语

| 名称 | 用途与读代码线索 |
| --- | --- |
| Jackson、Fastjson / Fastjson2 | JSON 序列化和反序列化。接口兼容性重点看字段名、日期格式、未知字段处理。MVC 的转换规则以实际注册的消息转换器为准。 |
| Lombok、MapStruct | Lombok 根据注解生成 getter、构造器等成员。MapStruct 在编译期生成对象映射实现。看到 MapStruct 的 `@Mapper` 时查 import，与 MyBatis 的同名注解区分。 |
| Hutool、Guava | Java 工具库。Hutool 覆盖日期、I/O 等通用操作。Guava 常见于不可变集合、缓存等。 |
| EasyExcel | Excel 读写库，用于存量项目的表格导入导出。官方仓库于 2025 年归档。[EasyExcel 项目仓库](https://github.com/alibaba/easyexcel) |
| Apache FreeMarker | Java 模板引擎，以 `${...}` 插值，可渲染邮件、文档或页面。 |
| SpEL | Spring Expression Language，Spring 表达式语言。注解里的缓存键、权限条件等可用它取参数或上下文值。 |
| Dubbo、Hessian、OkHttp | Dubbo 是 RPC 框架（例如 `@DubboReference`）。Hessian 是二进制序列化协议，也可单独使用。OkHttp 是 HTTP 客户端，可直接构造网络请求。 |
| `@Retryable` | 声明方法调用重试。先确认扣款、写库等操作的幂等性。Spring Retry 使用 `org.springframework.retry.annotation.Retryable`。Spring Framework 7 起提供 `org.springframework.resilience.annotation.Retryable`，配置属性有差别。[Spring Retry 项目说明](https://github.com/spring-attic/spring-retry) · [Spring Framework 重试](https://docs.spring.io/spring-framework/reference/core/resilience.html) |
| Caffeine、Lettuce、Redisson、JetCache | Caffeine 是进程内缓存。Lettuce 是 Redis 客户端。Redisson 提供基于 Redis 的分布式锁等能力。JetCache 可通过 `@Cached` 组合本地和远程缓存。 |
| 分布式锁 | 跨进程协调互斥。租约到期后，旧持有者可能仍在运行。关键写入用版本校验、数据库约束或业务幂等保护。 |
| 多租户 | 同一套服务按租户隔离数据与配置。服务端校验租户权限，SQL 和缓存键使用同一已验证的租户标识。线程池复用时，在 `finally` 清理承载上下文的 `ThreadLocal`。 |
| MinIO、对象存储 | 通过 bucket 和 object key 管理文件。MinIO 提供 S3 兼容接口，可按权限签发临时访问 URL。 |
| Sentinel | 流量防护组件，用于限流、熔断等。查规则生效范围、触发指标和降级行为。 |
| SkyWalking、traceId、MDC | SkyWalking 用于链路观测。traceId 串起跨服务调用。MDC（Mapped Diagnostic Context）把上下文字段带入日志，异步执行时需确认上下文传播。 |
| 灰度、泳道 | 灰度把选定比例或条件的流量发往新版本。泳道按标签或环境把一条调用链导向指定实例组。 |
| ACID | 事务的原子性、一致性、隔离性、持久性。 |
