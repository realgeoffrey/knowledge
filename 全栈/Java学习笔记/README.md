# Java学习笔记

## 目录
1. [Java 概览](#java-概览)

    1. [版本演进](#版本演进)
    1. [平台体系](#平台体系)
    1. [运行体系：JDK / JRE / JVM](#运行体系jdk--jre--jvm)
    1. [环境配置与运行](#环境配置与运行)
1. [Java SE 基础](#java-se-基础)

    1. [基本类型与引用类型](#基本类型与引用类型)
    1. [语句、表达式与控制流](#语句表达式与控制流)
    1. [方法](#方法)
    1. [面向对象](#面向对象)
    1. [异常处理：`try-catch-finally`、`throw`、`throws`](#异常处理try-catch-finallythrowthrows)
    1. [常用 API 与进阶主题](#常用-api-与进阶主题)

        1. [泛型](#泛型)
        1. [集合与 Stream](#集合与-stream)
        1. [时间、文本与 I/O](#时间文本与-io)
        1. [多线程与共享状态](#多线程与共享状态)
    1. [注解、反射](#注解反射)
1. [后端工程与数据中间件](#后端工程与数据中间件)

    1. [构建与依赖管理](#构建与依赖管理)

        1. [Maven 项目与依赖](#maven-项目与依赖)
        1. [Gradle 命令速查](#gradle-命令速查)
    1. [JDBC 与数据库访问演进](#jdbc-与数据库访问演进)
    1. [Spring Boot 学习顺序](#spring-boot-学习顺序)

        1. [Spring Boot 整合与启动](#spring-boot-整合与启动)
        1. [Spring Boot 项目目录结构](#spring-boot-项目目录结构)
        1. [Spring Framework 核心容器](#spring-framework-核心容器)
        1. [Spring MVC 处理请求](#spring-mvc-处理请求)
        1. [MyBatis 访问数据库](#mybatis-访问数据库)
        1. [MyBatis-Plus 与 MyBatis 的区别](#mybatis-plus-与-mybatis-的区别)
        1. [Spring Cloud 微服务协作](#spring-cloud-微服务协作)
        1. [项目实战（视频笔记）](./demo/README.md)
    1. [数据库、缓存](#数据库缓存)
    1. [消息队列](#消息队列)
    1. [定时任务](#定时任务)
1. [约定大于配置](#约定大于配置)

    1. [整个项目 · 源码、构建与测试](#整个项目--源码构建与测试)
    1. [整个应用 · 启动、扫描与配置](#整个应用--启动扫描与配置)
    1. [Web 与数据访问 · 子系统默认行为](#web-与数据访问--子系统默认行为)
    1. [单个类与接口 · Bean、Mapper 与实体](#单个类与接口--beanmapper-与实体)
    1. [单个方法 · 请求、事务与 SQL 参数](#单个方法--请求事务与-sql-参数)
    1. [单个属性 · 命名、绑定与列映射](#单个属性--命名绑定与列映射)
1. [后端排障速查](#后端排障速查)

    1. [测试与回归](#测试与回归)
1. [名词解析](#名词解析)

---

## Java 概览

### 版本演进

- **平台命名**　1.2～1.4 和 5.0 称 J2SE，Java 6 起改称 Java SE。
- **版本号**　Java 8 也称 JDK 1.8，旧版用下划线或 `u` 标注更新号。Java 9 起，首段数字即主版本号。
- **长期支持（LTS）**　Oracle 的 LTS 版本有 8、11、17、21、25，支持期限因发行商而异。

### 平台体系

| 平台 | 职责 |
| --- | --- |
| Java SE | 标准版，包含语言、JVM 和标准库 |
| Java EE / Jakarta EE | 企业应用规范，覆盖 Servlet、Persistence（持久化）、Validation（校验）。Jakarta EE 承接 Java EE |
| Java ME | 面向资源受限的嵌入式和移动设备 |

### 运行体系：JDK / JRE / JVM

| 名称 | 职责 |
| --- | --- |
| JDK | 提供运行环境和开发工具，含 `javac`、`java`、`jar`、`javadoc`、`jcmd`。自 JDK 9 起提供交互式工具 `jshell` |
| JRE | 运行环境，包含 JVM 和类库。Java 8 项目常单独安装 JRE |
| JVM | 执行字节码。HotSpot 用 JIT 即时编译热点代码，用 GC 回收不可达对象 |

- **编译与加载**　`javac` 把 `.java` 编成 `.class`。JVM 沿类路径查目录和 JAR，找类和资源。换平台时，字节码、依赖、本地组件都得兼容。
- **生命周期**　加载 → 链接（验证字节码、给静态字段设默认值、解析符号引用）→ 按需初始化。解析可以推迟。
- **类的身份**　同名类由不同加载器定义，JVM 就当成两个类型。判断时看二进制名和定义它的加载器。

| 错误 | 排查重点 |
| --- | --- |
| `ClassNotFoundException` | `Class.forName` 等动态加载失败，核对类名与运行时类路径 |
| `NoClassDefFoundError` | 运行时缺少依赖，或类先前初始化失败 |
| `ExceptionInInitializerError` | 查静态字段初始化器或静态块抛出的原始异常 |
| `UnsupportedClassVersionError` | 运行时是否支持该字节码版本 |
| `NoSuchMethodError` | 编译与运行时依赖版本是否一致 |

### 环境配置与运行

- **编译**　`javac -encoding UTF-8` 指定源码编码，`-d` 指定输出目录，子目录按包名生成。`--release` 同时限制语法、字节码和标准库 API 版本。
- **运行**　`java -cp` 后跟类路径，再写含包名的类名和启动参数。JDK 11 起也能用 `java` 直接跑单个 `.java` 文件。
- **入口**　传统写法是 `public static void main(String[] args)`。`args` 接收类名后的参数，`System.out.println` 向标准输出写一行。

| 环境 | 配置与核对 |
| --- | --- |
| Shell | `JAVA_HOME` 指向 JDK，`$JAVA_HOME/bin` 放在 `PATH` 前部。用 `java -version`、`javac -version` 核对运行与编译版本 |
| macOS | `/usr/libexec/java_home` 的 `-V` 列出已注册 JDK，`-F -v` 按指定版本查路径，未匹配时返回失败 |
| SDKMAN! | `sdk list java` 列出版本。`sdk install java` 安装，`sdk use java` 在当前终端切换，`sdk default java` 设置默认版本，三者末尾均指定版本标识 |
| IDE 与 Maven | 核对 IDEA 项目 SDK、Cursor 的 `java.configuration.runtimes` 和 Maven 实际使用的 JDK（`./mvnw -v` 或 `mvn -v`） |

两个 IDE 共用输出目录时，自动编译可能相互覆盖 `.class`。需要时关闭 Cursor 的 `java.autobuild.enabled`。

## Java SE 基础

### 基本类型与引用类型

变量和表达式有编译期类型。类、接口、数组和类型变量允许 `null`。

| 基本类型 | 表示范围或格式 | 包装类 |
| --- | --- | --- |
| `byte`、`short`、`int`、`long` | 依次为 8、16、32、64 位有符号整数 | `Byte`、`Short`、`Integer`、`Long` |
| `float`、`double` | IEEE 754 的 binary32、binary64 | `Float`、`Double` |
| `char` | 16 位无符号 UTF-16 代码单元 | `Character` |
| `boolean` | `true` 或 `false`，宽度由实现决定，不能与数值互转 | `Boolean` |

- `==` 比较基本值。两个引用要指向同一对象或都为 `null` 才相等。
- `Object.equals` 默认也比引用，`String.equals` 比内容。可能为 `null` 就用 `Objects.equals`，非空时仍按对象的 `equals` 比。
- 重写 `equals` 要满足自反、对称、传递、一致，与 `null` 比为 `false`。同时重写 `hashCode`，相等的对象哈希值要相同，反过来不一定。放进 `HashMap` 后别改键里参与比较的字段，否则可能查不回来。

#### 数值转换与浮点数

十进制整数默认 `int`，小数默认 `double`。后缀 `L`、`F` 分别指定 `long`、`float`。

- **拓宽与收窄**　`byte → short → int → long → float → double` 可逐级拓宽，`char` 可拓宽为 `int` 及其后各类型。`int → float`、`long → float/double` 可能丢失精度。整数收窄只保留低位，符号可能改变。
- **运算类型**　二元算术按 `double`、`float`、`long`、`int` 的优先顺序统一类型。移位结果取左操作数提升后的类型。
- **赋值与传参**　`byte b = 1` 可以，传给 `byte` 形参的 `int` 常量却不会自动收窄。范围内的 `int` 常量也能赋给 `short`、`char`。`b += 1` 自动转回 `byte`，`b = b + 1` 得显式转换。
- **除法**　整数相除向零截断，除零抛出 `ArithmeticException`。浮点除零可能得到无穷大或 `NaN`，后者用 `Double.isNaN` 检测。正负零用 `==` 比较相等，`Double.compare` 可区分。
- **溢出**　整数加减乘溢出会回绕，可用 `Math.addExact` 等检测。
- **十进制精度**　用字符串构造 `BigDecimal`，除法按需指定精度和舍入。`1.0` 和 `1.00` 的 `compareTo` 为 0，`equals` 为 `false`，因为后者还比标度。

#### 包装类型和字符串

- **装箱与拆箱**　`int → Integer` 是装箱，反过来是拆箱。拆 `null` 会抛 `NullPointerException`。
- **整数**　解析 `"1"` 时，`Integer.parseInt` 返回 `int`，`Integer.valueOf` 返回 `Integer`。`Integer.valueOf(int)` 至少缓存 `-128` 到 `127`。两个包装对象比值用 `equals`，包装整数跟基本整数用 `==` 会拆箱。
- **`Void`**　无返回值任务可用 `Callable<Void>`，`void.class` 等于 `Void.TYPE`。
- **拼接**　`char` 用单引号，`String` 用双引号。`+` 从左算，碰到字符串就拼接。`1 + 2 + "3"` 得 `"33"`，`"1" + 2 + 3` 得 `"123"`。字符串不可变，循环追加用 `StringBuilder`。
- **转义与文本块**　字符串中，`\n` 表示换行，`\\n` 表示反斜杠和字母 n。源码先处理 `\uXXXX` 转义。Java 15 起，文本块以 `"""` 加换行开头。
- **长度**　`length()` 统计 UTF-16 代码单元，`codePointCount` 统计码点。基本多文种平面之外的码点占两个代码单元。

#### 变量、值、引用与内存

| 变量 | 归属与初值 |
| --- | --- |
| 局部变量 | 仅在块内有效，读取前须赋值 |
| 方法、构造器、Lambda、`catch` 参数 | 进入时取得参数值 |
| 实例字段、数组元素 | 属于对象，按类型默认为数值零、`'\u0000'`、`false` 或 `null` |
| 静态字段 | 同一运行时类型共享，默认值同实例字段 |

**作用域**独立于对象生命周期。局部变量遮蔽字段时，可用 `this` 访问实例字段。作用域重叠的局部变量不能同名，嵌套类型可另行声明。

JVM **栈帧**保存调用信息和局部变量，堆内的字段和数组元素也可存基本值。HotSpot 可通过逃逸分析和标量替换省去部分对象分配。

Java **按值传参**。传对象复制的是引用。方法里改 `user.name`，外面看得到。把形参改成 `user = null`，外面的引用还在。返回对象也传引用值。

Java 10 起，`var` 能推断局部变量的静态类型，循环、资源变量也适用。`var a = new int[]{1, 2}` 可以，右边只写 `{1, 2}` 或 `null` 不行。字段、方法形参和返回类型仍要明写。Java 11 起 Lambda 形参可用 `var`。

#### 数组

- 数组下标从 0 开始，`length` 固定，变量可以改指另一数组。按长度创建时元素取默认值。
- `new int[3][]` 只建外层，里面 3 个引用都是 `null`，之后每行可以不等长。
- `clone()` 和 `Arrays.copyOf` 都是浅复制，内层数组仍共享。`System.arraycopy` 按范围复制到已有数组。`Arrays.equals` 比较元素，`Arrays.deepEquals` 递归比较嵌套数组。
- **协变**　`Object[] a = new String[1]` 能编译。写 `a[0] = 1` 时才检查实际元素类型，抛 `ArrayStoreException`。
- 稀疏矩阵只需保存行列数和每个非零项的行、列、值。

#### 常量、事实不可变与 `final`

- `final` 变量只能赋值一次。引用固定后，对象仍可能改变。`List.copyOf` 固定列表结构，可变元素仍可修改。
- 由常量表达式初始化的 `final` 基本类型或字符串变量是**编译期常量**。常量值可能编入调用方字节码，改值后须重编译调用方。
- **空白 `final`** 没有初始化器。静态字段可在静态块赋值，实例字段可在实例块或构造器赋值。每条正常构造路径都须赋值。
- Lambda、局部类、匿名类只能捕获 `final` 或**事实不可变**（effectively final）的局部变量和参数。没写 `final`，但每条路径都符合它的赋值限制，也算。外部字段按成员规则访问。

### 语句、表达式与控制流

- 条件须能求出 `boolean` 值。`&&`、`||` 从左向右短路求值，左侧已决定结果时跳过右侧。
- `break` 退出循环或 `switch`，`continue` 进入下一轮循环。赋值、自增减、方法调用和对象创建可单独成句。
- 增强 `for` 遍历数组和 `Iterable`，遍历 `Map` 用 `entrySet()` 等视图。给循环变量赋值不会替换元素。删除元素用 `Iterator.remove()`，不支持时先收集再删除。
- 常量 `switch` 支持 `byte`、`short`、`char`、`int` 及其包装类，也支持字符串和枚举。冒号分支可贯穿，箭头分支独立。Java 14 起，`switch` 表达式须穷尽取值，箭头块用 `yield` 给出结果。

### 方法

方法签名由方法名、类型形参和形参类型决定。仅改返回类型、参数名、访问级别或 `throws` 不能重载。

`void` 方法可用 `return;` 提前结束。有返回值的方法须返回兼容值，或以抛异常等方式退出。静态方法宜用类名调用。

重载按顺序找匹配项。先看固定参数，不行再允许装拆箱，最后试可变参数。在首个匹配阶段选最具体的方法，选不出唯一一个就有歧义。少参数版本可补齐默认值，再调完整版本。

`...` 只能放最后，方法内当数组用。不传就收到空数组，直接传对应类型的数组按固定参数匹配，也能传空引用。

#### Javadoc

| 标签 | 说明 |
| --- | --- |
| `@param`、`@return` | 参数约束、返回值含义及可空性。`void` 省略 `@return` |
| `@throws` | 抛出异常的条件 |
| `@see`、`{@link ...}` | 相关类型、方法或文档 |
| `@since`、`@deprecated` | 引入版本、弃用理由及替代方案。弃用时同时标注 `@Deprecated` |
| `@apiNote`、`@implSpec`、`@implNote` | 分别说明用法、实现约束和实现细节，须注册自定义标签 |

用 `javadoc` 或构建工具生成文档，`javadoc -d` 指定输出目录。

### 面向对象

#### 类、对象、构造器与初始化

实例字段归对象，静态成员归类。类体可声明成员类型。`this` 访问本对象字段，`super` 访问父类字段和方法。

构造器与类同名，无返回类型，不被继承。`new` 调用构造器并返回对象引用。

- **调哪个构造器？** 普通类没写构造器才有默认构造器。`this(...)` 调本类的，`super(...)` 调父类的。除 `Object` 外，都没写就调 `super()`，它必须可访问。
- **写在哪？** JDK 21 要求显式调用放首句。Java 25 起，前面可校验、计算参数，或在限制下给本类没有初始化器的实例字段赋值。
- **类何时初始化？** 首次创建实例、调用本类声明的静态方法或读写本类非常量静态字段时。读编译期常量、取类字面量都不会触发。顺序是本类静态常量 → 父类及声明默认方法的父接口 → 其余静态初始化（按源码顺序）。
- **实例怎么初始化？** 字段先取默认值。JDK 21 从父到子，每层按源码顺序跑字段初始化器和实例块，再跑构造器剩余语句。`this(...)` 不会让本层初始化器再跑一次。

父构造器若调用子类重写的方法，子类字段可能仍是默认值。构造器可用 `return;` 提前结束。

#### 包、`import` 与访问控制

`package` 指定顶级类型所属包。子包独立，具名包不能引用默认包类型。同包测试可访问包级 API。常规 `javac` 工程每个源文件最多有一个公开顶级类型，文件须与它同名。

`import` 允许用简单名引用其他包的类型，`import static` 适用于静态成员。普通编译单元隐式导入 `java.lang.*`。`包名.*` 仅查该包，遇到歧义写全名。Java 25 支持模块导入 `import module`。

| 修饰符 | 顶级类型 | 成员或构造器 |
| --- | --- | --- |
| `public` | 可用 | 所属类型须可访问。跨命名模块还须能读取目标模块，且目标包已向访问方导出 |
| `protected` | 不可用 | 同包或跨包子类可访问。跨包访问实例成员时，接收者类型须为该子类或其子类型 |
| 省略 | 同包可访问 | 同包可访问 |
| `private` | 不可用 | 仅声明所在的顶级类型及其嵌套类型可访问 |

导入仅影响名称解析，访问仍受修饰符、模块和类加载器约束。跨包子类可用 `super(...)` 调 `protected` 构造器，不能直接用它创建父类实例。匿名子类另有规则。

#### 封装、继承与多态

用 `private` 隐藏字段，公开方法在修改前校验。继承表示“是一种”（is-a），组合表示“拥有”（has-a）。类单继承，可实现多个接口，`private` 成员不被继承。

| 同名情形 | 选择规则 |
| --- | --- |
| 重载 | 编译器按实参和重载规则选择签名 |
| 重写 | 编译期确定可调用的声明，运行时按对象实际类型选实现 |
| 字段或静态方法隐藏 | 按接收者的编译期类型或类型名选择 |

用 `@Override` 检查重写。子类可收窄返回类型和受检异常、放宽访问权限。构造器和 `private` 方法不能重写，`final` 方法不能重写或隐藏。

子类引用赋给父类型变量即向上转型。向下转型可能抛出 `ClassCastException`，静态类型不可能兼容时编译失败。

Java 16 起可写 `obj instanceof String s`，只在匹配成功的范围内用 `s`。`null` 不匹配。静态类型已保证泛型实参时，目标类型可带具体实参。

#### 抽象类、接口与 Lambda

| 比较项 | 抽象类 | 接口 |
| --- | --- | --- |
| 用途 | 共享状态、构造和实现 | 定义行为，可扩展多个接口 |
| 字段与构造器 | 可有实例字段和构造器 | 字段隐式为 `public static final`，须初始化 |
| 方法 | 可有抽象、实例和静态方法 | 抽象、`default`、`static` 方法默认公开，Java 9 起可有私有方法 |
| 实例来源 | 具体子类 | 实现类、匿名类。函数式接口还可用 Lambda 或方法引用 |

具体类须补齐抽象方法。默认方法优先取类实现，其次取更具体的接口实现。冲突时须重写，可用 `直接父接口.super.方法()` 指定实现。

函数式接口只有一个抽象方法契约，不能为 `sealed`。与 `Object` 公开实例方法同签名的不计数。可用 `@FunctionalInterface` 校验。

Lambda 用 `->` 分开参数和函数体。参数和返回类型看目标接口。`Runnable` 无参无返回值，`Function<T, R>` 把 T 转成 R，`Predicate<T>` 判断条件，`Consumer<T>` 接收输入并执行操作。

| 方法引用（`::`） | 参数来源 |
| --- | --- |
| 绑定实例方法 | 接收者已绑定（`this`、指定对象或 `super`），参数传给方法 |
| 静态方法 | 参数直接传给方法 |
| 未绑定的实例方法 | 首个参数是接收者，其余参数传给方法 |
| 构造器、数组创建 | `::new` 接收构造参数或数组长度 |

`obj::run` 创建时就取 `obj`，为 `null` 当场抛异常。`() -> obj.run()` 执行时才访问。Lambda 沿用外围的 `this`，匿名类有自己的 `this`。

#### 嵌套类型、局部类型与匿名类

| 类型 | 使用规则 |
| --- | --- |
| 非静态成员类 | 用外部实例的 `.new` 创建，`外部类名.this` 指向该实例 |
| 静态成员类 | 用外部类名限定后创建，无需外部实例 |
| 成员接口、枚举、注解接口、记录 | 隐式为 `static`，用外部类型名限定 |
| 普通局部类 | 在作用域内用 `new` 创建 |
| 局部普通接口、枚举、记录 | 隐式为 `static`，不能捕获局部变量。注解接口仅可声明在顶级或类型体内 |
| 匿名类 | 在 `new` 表达式中给出类体并创建实例 |

局部类和匿名类可访问作用域中的外部实例，只能捕获 `final` 或事实不可变的局部变量。

#### 关键字修饰符

| 修饰符 | 用途 |
| --- | --- |
| `static` | 成员属于类型 |
| `abstract`、`final` | 前者留待具体类实现，后者限制继承或重写 |
| `sealed`、`permits` | 限定直接子类型 |
| `volatile`、`synchronized` | 分别保证字段更新可见、同锁的方法或同步块互斥 |
| `transient` | 默认序列化跳过该字段 |
| `native` | 通过 JNI 等机制实现方法 |

修饰符不可重复。字段的 `final` 与 `volatile` 互斥。`abstract` 方法不能带 `private`、`static`、`final`、`native`、`synchronized` 或 `strictfp`。Java 17 起始终采用严格浮点语义。

#### 枚举

- `enum` 定义一组固定的命名实例，可用 `==` 比较。`values()` 按声明顺序返回所有常量，`valueOf` 按名称精确匹配，找不到时抛出 `IllegalArgumentException`。
- 枚举继承 `Enum<本枚举>`，可实现接口，声明字段、私有构造器和泛型方法。常量可传构造参数，在自身类体中重写方法。`getDeclaringClass()` 返回枚举类型。
- `name()` 取名称，`toString()` 可用于展示。`ordinal()` 是声明位置，调个顺序就变了，入库用稳定业务码。`EnumSet` 存枚举集合，`EnumMap` 用枚举作键。

#### 记录 record

Java 16 起可写 `record User(long id, String name) {}`。每个组件都有私有 `final` 字段和同名访问器，如 `user.id()`。编译器提供规范构造器、`equals`、`hashCode`、`toString`。记录隐式为 `final`，可实现接口、声明泛型和静态成员。

- 紧凑构造器省略参数列表，负责校验或调整参数，正常结束时编译器把参数写入字段。其余构造器须经 `this(...)` 调到规范构造器。
- 引用固定，对象仍可能变。列表可用 `List.copyOf` 固定结构，数组在构造和读取时都可复制。数组默认比引用，想比内容就一起改 `equals` 和 `hashCode`。

#### 密封类型与模式匹配

Java 17 起，`sealed` 类型用 `permits` 列出直接子类型。所有直接子类型均在本源文件时可省略 `permits`。子类型须在同一命名模块，未命名模块中须同包。

直接子类型须为 `final`、`sealed` 或 `non-sealed`，记录和枚举可隐式满足。`non-sealed` 开放该分支的继承。

Java 21 的 `instanceof` 可使用记录模式。记录名后的括号按声明顺序匹配组件，通过访问器取值，可绑定变量或嵌套匹配。

模式 `switch` 从上往下匹配。具体分支、带 `when` 条件的分支放在覆盖它们的分支前。穷尽密封类型的子类型可省 `default`。没写 `case null` 时，传 `null` 会抛 `NullPointerException`。

### 异常处理：`try-catch-finally`、`throw`、`throws`

`throw` 抛出异常。`Error`、`RuntimeException` 及其子类为非受检异常，其余 `Throwable` 必须捕获或用 `throws` 声明。自定义受检异常可继承 `Exception`，非受检异常可继承 `RuntimeException`。

- 静态初始化器不能传播受检异常。具名类的实例初始化器若传播受检异常，须显式声明构造器，且每个构造器的 `throws` 都要覆盖该异常。
- `catch` 按异常类型从具体到一般排列。用 `|` 可合并处理多个异常类型，各类型不能互为父子类。包装为领域异常时，用 `cause` 保留原异常。
- `finally` 通常在返回或传播异常前执行，其中的 `return` 或 `throw` 会覆盖先前结果。JVM 直接终止时可能跳过 `finally`。

| 异常 | 检查项 |
| --- | --- |
| `NullPointerException` | 通过空引用访问成员或数组，或对 `null` 拆箱 |
| `ArrayIndexOutOfBoundsException` | 下标小于 0 或大于等于数组长度 |
| `ClassCastException` | 实际类型与目标类型不兼容 |
| `NumberFormatException` | 输入不符合数值格式 |
| `IllegalArgumentException` / `IllegalStateException` | 参数不合法 / 当前状态不允许操作 |
| `UnsupportedOperationException` | 对象不支持所请求的操作 |
| `ArithmeticException` | 整数除零或计算违反精度约束 |

#### 资源关闭 try-with-resources

把文件流、JDBC 连接等 `AutoCloseable` 资源写进 `try (...)`。先开 A 再开 B，退出时先关 B 再关 A。即使提前返回、抛异常或 B 打开失败，A 也会关闭。

代码块和关闭操作都失败时，先看到代码块异常，用它的 `getSuppressed()` 查关闭异常。Java 9 起可直接用已有的 `final` 或事实不可变的资源变量。

### 常用 API 与进阶主题

#### 泛型

泛型让编译器检查参数、返回值和赋值是否匹配。`E`、`T`、`K`、`V` 常代表元素、类型、键、值。

1. **类型形参、边界与推断**

   类型形参 `<T>` 写在哪？类、接口和记录放在类型名后，泛型方法放在返回类型前，泛型构造器放在构造器名前。记录的规范构造器不能另声明类型形参。

   类型形参用 `extends` 声明上界。多个上界用 `&` 连接，类上界须排首位。类型实参可为引用类型（含基本类型数组）或通配符 `?`。枚举、注解接口、匿名类和 `Throwable` 的子类不能声明类型形参。

   `<>` 看目标类型和构造参数推断类型。`var list = new ArrayList<>()` 两头都没线索，无界形参就推成 `Object`。

2. **不变性、通配符与 PECS**

   `Integer` 是 `Number` 的子类，`List<Integer>` 却不能赋给 `List<Number>`。否则往后者放个 `Double`，前者就混进了小数。这就是**不变性**。

   **PECS**　从集合读 T 用 `? extends T`，往集合写 T 用 `? super T`。多个参数或返回值要约束成同一类型，就共用一个类型形参。

   | 参数类型 | 读取类型 | 可写入的值 |
   | --- | --- | --- |
   | `List<T>` | `T` | 与 `T` 兼容的值 |
   | `List<?>` | `Object` | 仅 `null` |
   | `List<? extends T>` | `T` | 仅 `null` |
   | `List<? super T>` | `Object` | 与 `T` 兼容的值，包括 `null` |

   列表实现仍可禁止修改或拒绝 `null`。每个 `?` 可代表不同类型。在同一 `List<?>` 内交换元素，可用接受 `List<T>` 的方法捕获通配符类型。

3. **类型擦除与常见限制**

   参数化类型擦除为原始类型，类型变量擦除为最左上界，无界时为 `Object`。编译器按需插入强制转换。重写方法的签名擦除后不一致时，由桥接方法转调重写实现。

   - 擦除后签名相同不能重载。不能直接 `new T()`，也不能写 `T.class`、`List<String>.class`。
   - 全部实参都是无界通配符时，可在运行时检查，如 `instanceof List<?>`，也能建 `new List<?>[3]`。
   - 原始类型、未检查的强转、泛型可变参数都可能造成堆污染。比如 `List<String>` 混进整数，读成字符串时才可能抛 `ClassCastException`。反射能读泛型声明，通常还原不了实例的类型实参。

#### 集合与 Stream

| 需求 | 实现与用法 |
| --- | --- |
| 按下标访问，允许重复 | `ArrayList` 可从已有集合构造可修改的副本 |
| 去重 | `HashSet` 不保证顺序，`LinkedHashSet` 保留插入顺序。`add` 返回是否新增 |
| 按键查值 | 用 `HashMap` 或 `LinkedHashMap`，按键排序用 `TreeMap`。`put` 替换同键旧值，`entrySet()` 遍历键值对 |
| 队列或栈 | `ArrayDeque` 拒绝 `null`。队列用 `offer`、`poll`、`peek`，栈用 `push`、`pop` |
| 修改列表 | `Arrays.asList` 返回与原数组共享存储的定长列表，调用 `set` 会改到数组，不能增删。`Collections.unmodifiableList` 返回只读视图，原列表的改动仍看得见。`List.of`、`List.copyOf` 返回不可修改的列表，拒绝 `null` |

`Arrays.asList(new int[]{1, 2})` 只有一个元素，类型是 `int[]`。要两个整数可写 `Arrays.asList(1, 2)`。

哈希键须遵守 `equals` 与 `hashCode` 的约定。`TreeSet` 和 `TreeMap` 将比较结果为 0 的元素或键视为相同。排序须满足传递性，通常应与 `equals` 一致。比如把 `new BigDecimal("1.0")` 和 `new BigDecimal("1.00")` 分别加入空的 `HashSet` 和按自然顺序排序的 `TreeSet`，前者留下两个，后者只有一个。

- `filter` 筛选、`map` 转换、`distinct` 按相等性去重。终结操作才触发计算，流只能消费一次，`peek` 可能被优化掉。
- 遍历时别改数据源。并行流避免写共享容器，归约运算要满足结合律。
- 想改结果列表，直接用 `Collectors.toCollection(ArrayList::new)`。Java 16+ 的 `Stream.toList()` 保留原有顺序，列表不可改。`Collectors.toList()` 也不保证能改。
- 遇到重复键，`toMap` 默认抛异常。要合并就传合并函数，全保留用 `groupingBy`。

#### 时间、文本与 I/O

- **时间**　`LocalDate` 是日期，`LocalDateTime` 是不带时区的本地日期时间。`Instant` 是时刻，转日期要先选时区，`instant.atZone(zone).toLocalDate()`。
- **加一天还是加 24 小时？** `ZonedDateTime.plusDays(1)` 按日历走，跨夏令时可能多或少一小时。`Duration.ofHours(24)` 固定 24 小时。测试可用 `Clock.fixed` 固定时间。
- **文件**　`Path` 表示路径。二进制用字节流，文本用 `Reader` 或 `Writer` 并指定编码，如 `StandardCharsets.UTF_8`。小文件用 `Files.readString`，大文件用 `Files.newBufferedReader` 或 `Files.lines` 逐行读，记得用 try-with-resources 关闭。

#### 多线程与共享状态

| 需求 | API 或规则 |
| --- | --- |
| 提交任务 | `Runnable` 无返回值，`Callable<V>` 可返回值或抛受检异常。`ExecutorService.submit` 返回 `Future` |
| 关闭执行器 | `shutdown()` 拒收新任务，`awaitTermination` 等待终止。JDK 21 可用 try-with-resources 等待任务结束 |
| 取消任务 | 取消成功，没开始的任务就不再启动。已开始的，`Future.cancel(false)` 允许继续跑，`cancel(true)` 尝试中断，还得任务配合。捕获 `InterruptedException` 又无法上抛时，通常要恢复中断标记 |
| 可见性 | 同一 `volatile` 字段的写先行发生于（happens-before）后续读，同一监视器的解锁先行发生于后续加锁。`Future.get()` 返回后可见任务的修改 |
| 原子性 | 两个线程都读到 1，再各写回 2，即使用了 `volatile`，也丢了一次自增。单变量计数用 `AtomicInteger.incrementAndGet()`，检查和更新要一起做就用同一把锁 |
| 定时执行 | 进程内调度用 `ScheduledExecutorService`。日历调度与跨实例协调见“定时任务” |

JDK 21 的 `Executors.newVirtualThreadPerTaskExecutor()` 为每个任务创建虚拟线程，适合阻塞 I/O。连接池或 `Semaphore` 可限制并发，CPU 密集型任务仍受核数限制。

JDK 21 中，虚拟线程在 `synchronized` 内阻塞时会占用载体线程。JDK 24 通过 JEP 491 解除了多数此类限制。

### 注解、反射

注解给代码加标记，反射让程序运行时能查类型、成员、运行期注解，创建对象或调方法。Spring 用它们注册组件、注入依赖。

#### 注解（Annotation）

注解用于编译检查、代码生成和运行期配置。用 `@interface` 声明，元素无参，可用 `default` 指定默认值。元素类型限于基本类型、`String`、`Class`、枚举、注解及其一维数组。只给 `value` 赋值时可省略元素名。

| 元注解 | 作用 |
| --- | --- |
| `@Target` | 限定注解可用的位置。省略时，Java 21 允许标注所有声明，包括类型形参。Java 8 允许标注类型形参以外的声明。标注泛型实参等类型使用位置须指定 `TYPE_USE` |
| `@Retention` | `SOURCE` 仅留在源码。`CLASS` 为默认值，通常写入 class 文件。`RUNTIME` 还可通过反射读取。局部变量和 Lambda 形参的声明注解不写入 class 文件 |
| `@Inherited` | `getAnnotation` 可查父类上带此标记的注解，`getDeclaredAnnotation` 只查本类 |
| `@Repeatable` / `@Documented` | 允许重复标注 / 将注解纳入 API 文档 |

#### 反射（Reflection）

| 需求 | API 与边界 |
| --- | --- |
| 获取类型 | `.class` 取指定类型（含基本类型和 `void`），`getClass()` 取实际类型。`Class.forName` 按名查，单参数版默认初始化，初始化参数传 `false` 或用 `ClassLoader.loadClass` 可跳过 |
| 判断类型 | `type.isInstance(obj)` 看对象是否为该类型的实例。`目标类型.isAssignableFrom(源类型)` 看类型是否相同或源类型能否拓宽到目标引用类型 |
| 查找成员 | `getFields()`、`getMethods()` 含继承的公开成员，`getConstructors()` 只查本类公开构造器。`getDeclaredField`、`getDeclaredMethod`、`getDeclaredConstructor` 只查本类声明，重载要匹配形参类型 |
| 调用或取值 | `Constructor.newInstance` 构造对象，`Field.get`、`Field.set` 读写字段，`Method.invoke` 调用方法。静态成员的目标对象可传 `null`，基本类型结果装箱，`void` 返回 `null` |
| 泛型、数组与代理 | `getGenericType`、`getGenericSuperclass` 配合 `ParameterizedType` 读取泛型声明。`Array.newInstance` 创建数组，`Proxy.newProxyInstance` 配合 `InvocationHandler` 创建接口代理 |

成员类的二进制名用 `$` 分隔，如 `Outer$Inner`。编译加 `-parameters` 可保留方法形参名。

`trySetAccessible()` 尝试放宽访问检查。模块用 `exports` 公开 API，用 `opens` 或 `--add-opens` 开放深度反射。

类、方法、字段缺失分别抛出 `ClassNotFoundException`、`NoSuchMethodException`、`NoSuchFieldException`。无权调用抛出 `IllegalAccessException`。目标异常由 `InvocationTargetException` 包装，可用 `getCause()` 读取。

`MethodHandles.lookup()` 按调用方权限查找带类型的方法或字段访问句柄。

## 后端工程与数据中间件

### 构建与依赖管理

#### Maven 项目与依赖

- **项目**　`pom.xml` 声明依赖、插件和模块，坐标为 `groupId:artifactId:version`。`packaging` 决定制品类型与默认插件目标，常用 `jar`、`war`、`pom`。
- **继承与聚合**　`parent` 指定父 POM，`modules` 列出构建模块。模块相互调用仍须声明依赖。
- **插件**　`build/plugins` 声明插件，`pluginManagement` 提供默认版本与配置。插件目标由生命周期默认绑定、`executions` 或命令行触发。

| 目录 | 内容 |
| --- | --- |
| `src/main/java` | 业务源码 |
| `src/main/resources` | 应用配置和资源 |
| `src/test/` | 测试源码和资源 |
| `target/` | 编译、测试和打包产物 |

POM 用 `${属性名}` 引用属性。替换资源文件中的占位符须开启资源过滤（filtering）。`maven.compiler.release` 指定 javac 的目标版本。

| 依赖范围（scope） | 主代码编译 | 测试 | 主程序运行 | 用途 |
| --- | --- | --- | --- | --- |
| `compile` | ✓ | ✓ | ✓ | 默认范围 |
| `provided` | ✓ | ✓ | 由环境提供 | 编译依赖运行环境提供的 API |
| `runtime` | — | ✓ | ✓ | 编译时无需引用的运行库 |
| `test` | — | ✓ | — | 测试专用 |
| `system` | ✓ | ✓ | 由环境提供 | 通过本机 `systemPath` 指定 |
| `import` | — | — | — | 导入 BOM |

- **版本管理**　`dependencyManagement` 管版本，`dependencies` 才引入依赖。导入 BOM 用 `type=pom`、`scope=import`。同层冲突先导入的优先，也可显式覆盖。
- **附加制品**　用 `type` 和 `classifier` 指定，`test-jar` 通常对应分类符 `tests`。
- **传递**　`provided`、`test` 不向下游传递，`optional` 由下游按需引入。`exclusions` 仅排除当前路径上的依赖。
- **仲裁**　未统一管理版本时，路径短者优先，同长取先声明者。用 `mvn dependency:tree -Dverbose` 核对。遇到 `NoSuchMethodError`，查运行时加载的同名类。

#### Maven 仓库与发布

Maven 3.x 用户设置（默认 `~/.m2/settings.xml`）优先于全局设置。项目根目录的文件要用 `-s settings.xml` 指定，`-gs` 指定全局文件。合并结果用 `mvn help:effective-settings` 看。

| 配置 | 作用 |
| --- | --- |
| `repositories` / `pluginRepositories` | 分别配置依赖和插件的下载源，中央仓库 ID 为 `central` |
| `mirrors` / `mirrorOf` | 按仓库 ID 匹配，每个仓库选一个镜像。`central` 匹配中央仓库，`*` 匹配全部，逗号分隔的规则可用 `!` 排除指定仓库 |
| `servers` / `proxies` | 凭证匹配实际访问的目标 ID，可用 `${env.变量}` 注入。代理有独立 ID |
| `distributionManagement` | 指定远程发布目标。快照优先用 `snapshotRepository`，其余用 `repository` |

下载失败先查本地仓库，再查企业镜像能否访问上游。快照可更新，release 发布后应保持不变。`-U` 检查快照更新，并重试此前未找到的 release。

#### Maven 生命周期与命令速查

`clean`、`default`、`site` 是三套独立的生命周期。指定阶段（phase）会从本套第一步跑到这一步，具体工作交给绑定的插件目标（goal）。所以 `mvn package` 会跑测试，却不会自动 `clean`。

`mvnw` 和 `mvnw.cmd` 按 `.mvn/wrapper/maven-wrapper.properties` 的 `distributionUrl` 选择 Maven 版本。环境决定运行 Maven 的 JDK，Toolchains 可指定构建用的 JDK。

| 命令 | 用途 |
| --- | --- |
| `mvn -v` | 查看 Maven 及其运行 JDK 的版本 |
| `mvn compile` / `mvn test` | 编译主代码 / 编译测试并运行单元测试 |
| `mvn package` / `mvn clean verify` | 打包 / 清理后验证。Failsafe 通常绑定 `integration-test`、`verify` |
| `mvn install` / `mvn deploy` | 安装到本地仓库 / 发布到远程仓库 |
| `mvn verify` 的模块选项 | `-pl` 选择模块，`-am` 包含上游，`-amd` 包含下游，`-N` 禁止递归 |
| `mvn help:effective-pom -Dverbose` / `mvn help:active-profiles` | 查看合并后的 POM 及配置来源 / 列出已激活的构建 profile |

- `-P` 后指定要激活的 Maven profile，与 Spring 运行 profile 独立。Maven 3.9+ 支持 `MAVEN_ARGS`，此版本起 `.mvn/maven.config` 每行写一个参数。`MAVEN_OPTS` 和 `.mvn/jvm.config` 配置运行 Maven 的 JVM。
- 多模块构建由 reactor 按依赖、插件和扩展关系排序，无约束时按 `modules` 顺序。构建下游前先 `install` 上游，或用 `-pl` 配合 `-am` 一起构建。
- `-DskipTests` 跳过 Surefire 测试，Failsafe 3.6.0 起用 `-DskipITs` 跳过集成测试。`-Dmaven.test.skip=true` 同时跳过测试编译。
- 本地和 CI 统一 Wrapper、JDK、阶段和 profile。固定依赖与插件版本及 `project.build.outputTimestamp` 有助于复现构建。Maven 3 可用 `${revision}` 统一版本，发布时按需用 Flatten Maven Plugin。
- IDEA 同步项目模型和依赖。HotSwap 通常可替换方法体，修改签名、字段、Bean 或配置通常须重启。

#### Gradle 命令速查

`settings.gradle(.kts)` 声明项目，`build.gradle(.kts)` 声明插件和依赖。`./gradlew`（Windows 用 `gradlew.bat`）按项目指定的 Gradle 版本构建。

`java-library` 的 `api` 对下游编译可见，`implementation` 供本项目编译和运行，`runtimeOnly` 仅运行时用。导入 BOM 可写 `implementation(platform("组:制品名:版本"))`，再声明所需依赖。

| 命令或任务 | 用途 |
| --- | --- |
| `./gradlew classes` / `./gradlew test` | 编译主代码并处理资源 / 运行测试 |
| `./gradlew build` | 构建并检查，JAR 通常位于 `build/libs/` |
| `dependencies` | 用 `--configuration runtimeClasspath` 查运行时依赖。查子项目时在任务名前加冒号分隔的项目路径 |
| `dependencyInsight` | 用 `--dependency` 指定依赖，配合 `--configuration runtimeClasspath` 查运行时版本选择及来源 |

### JDBC 与数据库访问演进

JDBC 通过驱动访问数据库。MySQL 驱动 `com.mysql:mysql-connector-j` 可由 BOM 管理版本。用 Maven 的 `runtime` 或 Gradle 的 `runtimeOnly` 引入，Java 通过服务发现机制加载驱动。

| 对象 | 用法 |
| --- | --- |
| `DriverManager` / `DataSource` | 获取连接，`DataSource` 可由连接池实现 |
| `Connection` | 表示数据库会话，管理提交、回滚和隔离 |
| `PreparedStatement` | `?` 绑定值，序号从 1 开始。动态表名、列名和排序方向须从白名单选取。驱动可在客户端模拟预编译，也可在服务端预编译 |
| `ResultSet` | `next()` 前进一行。`getLong` 读到 SQL `NULL` 也返回 0，紧接着用 `wasNull()` 区分。再读下一列，`wasNull()` 判断的就是下一列了 |
| `SQLException` | 检查 SQLState、厂商错误码和异常链 |

查询顺序是创建 `PreparedStatement` → `setXxx(序号, 值)` → `executeQuery()` → 循环调 `next()`，直到返回 `false`。用 try-with-resources 依次关闭结果集、语句、连接。

#### JDBC 事务与连接池

ACID 即原子性、一致性、隔离性、持久性。新连接默认自动提交，`SELECT` 到结果集关闭才算执行完。

1. 事务开始前用 `setTransactionIsolation` 设隔离级别。下表是 JDBC 的最低保证，数据库可以更严格。
2. 在同一连接上调 `setAutoCommit(false)`。中途切换自动提交模式会提交当前事务。
3. 业务步骤都成功才 `commit()`，中途失败就 `rollback()`。别靠关闭连接收尾，未完成的事务怎么处理取决于驱动。

>**`commit()` 时断线，钱扣了吗？** 可能没提交，也可能只丢了响应。此时再调 `rollback()` 也撤不回已经提交的修改。恢复连接后按原业务号查主库，结合幂等记录判断，别换个单号再扣一次。

| `Connection.TRANSACTION_*` 级别 | 最低保证 |
| --- | --- |
| `READ_UNCOMMITTED` | 允许脏读（读到未提交值）、不可重复读（其他事务提交后，同一行两次读值不同）和幻读（同一条件两次匹配的行集合不同） |
| `READ_COMMITTED` | 防止脏读 |
| `REPEATABLE_READ` | 防止脏读和不可重复读 |
| `SERIALIZABLE` | 防止脏读、不可重复读和幻读 |

InnoDB 默认可重复读。此级别下，同一事务的普通一致性读复用首次一致性读的快照，也能看到本事务的写入。锁定读和更新按当前状态执行，锁范围取决于条件和索引。

- **写入结果**　已支付订单再改成已支付，`executeUpdate()` 也可能返回 1。MySQL Connector/J 默认返回匹配行数。想知道这次是否刚付，用 `UPDATE orders SET status = 'PAID' WHERE id = ? AND status = 'PENDING'`，再看是否更新了 1 行。
- **批处理**　`addBatch()` 攒一批，`executeBatch()` 执行。`SUCCESS_NO_INFO` 表示成功但行数未知。抛 `BatchUpdateException` 时可能已有部分成功，驱动也可能继续执行。要么全成要么全撤，就放同一事务，失败回滚。
- **连接池**　池化连接的 `close()` 会归还连接。连接、语句、结果集宜在同一线程使用。长事务持续占用连接，多实例上限约为实例数乘以 `maximumPoolSize`。
- **HikariCP**　`connectionTimeout` 限制借连接的等待时间，查询和事务超时另设。`minimumIdle`、`idleTimeout`、`maxLifetime`、`keepaliveTime` 分别配置最少空闲连接数、空闲超时、连接寿命和保活间隔。
- **Spring 事务**　由应用划定提交与回滚的边界。同一数据源的 `JdbcTemplate` 与 MyBatis-Spring 复用事务连接。手写 JDBC 用 `DataSourceUtils.getConnection` 和 `releaseConnection`。直接向原始连接池取连接会另借一条。

用 `JdbcTemplate`、`JdbcClient`，Spring JDBC 帮忙管资源、绑参数、转异常。用 MyBatis，通常自己写 SQL，MyBatis-Plus 补通用 CRUD。用 JPA（Jakarta Persistence），按规范映射实体和关联，Hibernate 等实现能生成 SQL。调优还得看生成了什么、查了几次。

### Spring Boot 学习顺序

**SSM** 里，Spring Framework 管对象和依赖，Spring MVC 接请求，MyBatis 找到并执行 SQL。Boot 用 Starter 引入成组依赖，按条件自动配置这三者。

跟一次查库请求走。Servlet 容器和 Filter → `DispatcherServlet` 和 Interceptor → Controller 绑参数、做校验 → Service 管业务和事务 → Mapper 经 JDBC、`DataSource` 查库 → MVC 返回结果。

#### Spring Boot 整合与启动

启动时，`SpringApplication.run` 准备环境、创建应用上下文。上下文刷新后，`ApplicationRunner` 拿到解析过的命令行参数，`CommandLineRunner` 拿到原始参数。

- **先配依赖**　Boot 3.x、4.x 都要 Java 17+。Servlet MVC 在 3.x 常用 `spring-boot-starter-web`，4.0 起旧名弃用，改用 `spring-boot-starter-webmvc`。校验加 `spring-boot-starter-validation`，MyBatis 加对应 Starter 和数据库驱动。
- **为什么没装上？** `@ConditionalOnClass` 看有没有类，`@ConditionalOnProperty` 看配置，`@ConditionalOnMissingBean` 看缺不缺指定 Bean。用 `--debug` 或 Actuator 的 `conditions` 查匹配结果。实体、Mapper、配置对象各有扫描规则。
- **配置从哪来？** 单值用 `@Value`，成组用 `@ConfigurationProperties`，通过 `@ConfigurationPropertiesScan` 或 `@EnableConfigurationProperties` 注册。Actuator 的 `env` 查来源，`configprops` 查绑定结果。
- **怎么跑？** 普通 JAR 从外部 classpath 找依赖。Boot 可执行 JAR 用 `java -jar` 跑，类在 `BOOT-INF/classes/`，依赖在 `BOOT-INF/lib/`。两种 JAR 一起发布用 `classifier` 区分。
- **开发测试**　Flyway 或 Liquibase 管数据库迁移，Docker Compose 起本地依赖，Testcontainers 可搭配 `@ServiceConnection` 提供测试依赖。
- **上线**　配置放包外，限制 Actuator 访问，配置健康探针、优雅停机和日志脱敏。用 AOT 或 Native Image 要查反射和代理兼容性。

#### Spring Boot 项目目录结构

1. **Maven 基础布局与启动类**

   根目录 `pom.xml` 管依赖和构建。沿用 Maven 目录，资源和测试按需建。

   - **入口**　启动类放业务根包，标 `@SpringBootApplication`，在 `main` 中调 `SpringApplication.run`。默认扫描本包和子包。
   - **测试**　测试类通常与被测类同包，测试配置和数据放 `src/test/resources/`。
   - **配置**　如 `src/main/resources/application.properties`，部署时可用 `./config/application.properties` 覆盖同名项。启动横幅放 `src/main/resources/banner.txt`。
   - **映射**　Mapper 接口放 Java 源码目录，XML 可放 `src/main/resources/mapper/`。MyBatis Starter 配 `mybatis.mapper-locations=classpath:/mapper/*.xml`。

2. **方案一：按技术层分包（package by layer）**

   业务少的 CRUD 服务常按层分。`controller/` 管路由、参数和响应，`service/` 管业务和事务，`mapper/` 放数据访问接口，`entity/` 放数据库实体，`config/` 声明 Bean 或定制 MVC。

   **按需添加的包**

   | 包 | 职责 |
   | --- | --- |
   | `dto/` | 跨层、跨服务传数据。如 `UserCreateDTO` 收注册用户名和密码 |
   | `vo/` | 限定展示字段。如 `UserVO` 只返 ID、昵称、脱敏手机号 |
   | `filter/` | Servlet 过滤器，在 `DispatcherServlet` 前后记录请求路径、耗时 |
   | `interceptor/` | MVC 匹配处理方法后，拦截器可在执行前读方法注解，把操作名写进日志 |
   | `aspect/` | `@Aspect` 切面要注册成 Bean。`@Around` 可在 `proceed()` 前后计时，再返回原结果 |
   | `exception/` | 自定义异常。如用户名已占用，Service 抛 `UsernameAlreadyExistsException`，全局处理器返回错误 |
   | `handler/` | 框架回调。如 MVC 的 `@ExceptionHandler`，MyBatis-Plus 的 `MetaObjectHandler`（按填充策略在插入或更新时赋值） |
   | `common/` | 共享类型，如 Controller 和异常处理器共用的响应类型 |
   | `util/` | 通用操作，如封装底层读写和过期设置 |
   | `service/impl/` | 需要集中放实现类时再建，调用方依赖业务接口 |

3. **方案二：按业务功能分包（package by feature）**

   同一功能的 Controller、Service、实体和数据访问接口放一起。改功能时通常只动一个包，包大了再分层。测试沿用相同结构。

4. **Service 实现与全局异常处理放在哪里**

   - 业务类可直接标注 `@Service`。需要定义业务接口时，接口和实现类可同放在 `service/` 中。
   - 全局异常处理类用 `@RestControllerAdvice`，按异常类型定义 `@ExceptionHandler` 方法。放在组件扫描范围内即可，常用 `handler/` 或 `web/advice/`。

5. **Entity、DAO、Mapper 和 Repository 怎么区分**

   `dao/` 里可能既有学生实体 `Student`，也有存取它的 `StudentRepository`。判断用的什么框架，看接口声明和映射配置，光看名字猜不准。

   | 名称 | 职责 |
   | --- | --- |
   | Entity（实体类） | 靠标识区分。MyBatis 可映射到普通 Java 对象，JPA 用 `@Entity` 标记持久化实体 |
   | DAO（数据访问对象） | 封装读写，可用 JDBC、MyBatis 或 JPA 实现 |
   | MyBatis Mapper（数据访问接口） | Java 方法对应 SQL，结果映射回 Java 类型，可承担 DAO 职责 |
   | Repository（仓储） | 按业务定义对象怎么存取。如 Spring Data JPA 的 `StudentRepository` 继承 `JpaRepository<Student, Long>`，就有 `findById`、`save` 等方法。`Long` 是主键类型 |

   一个 Mapper 能查出完整业务对象，Service 直接调。多个用例都要找几个 Mapper 拼同一个聚合，再把组装规则放到 Repository。

   Mapper 可继承自定义仓储接口，为继承的方法绑定 SQL，业务层按父接口注入代理。用 Starter 默认扫描时，仅在子接口标注 `@Mapper`。使用 `@MapperScan` 时，可用 `annotationClass = Mapper.class` 限定范围。`BaseMapper<T>` 提供通用读写方法，按 `IRepository<T>` 注入须有实现该接口的 Bean。

#### Spring Framework 核心容器

1. **Bean 的创建、注入与使用**

   Spring 容器管的 Java 对象叫 Bean，既可由容器创建，也能登记现有实例。

   - **控制反转（IoC，Inversion of Control）**　对象何时创建、怎么组装、何时销毁，交给容器。
   - **依赖注入（DI，Dependency Injection）**　Spring 实现 IoC 的主要方式。比如 Service 声明需要哪个 Mapper，容器通过构造器、方法或字段传进来。

   1. **注册与创建**

      | 实例来源 | 创建方式 |
      | --- | --- |
      | 构造器 | 容器选构造器、解析参数并实例化。手动调 `AutowireCapableBeanFactory.createBean` 能创建并装配，另行注册后才能按 Bean 查找 |
      | 工厂方法 | `@Bean` 和 XML 的 `factory-method` 都能调静态方法或工厂对象的实例方法 |
      | 创建函数 | 编程注册时传 `Supplier`，或用函数式 Bean 注册 API，回调返回实例 |
      | `FactoryBean` | 注册工厂，`getObject()` 返回产品，可以是接口代理或外部对象 |
      | 已有实例 | `registerSingleton` 登记已初始化的对象，调用方负责装配和销毁 |

      **Bean 定义的注册入口**

      - **扫描与声明**　`@ComponentScan` 识别 `@Component` 及其派生注解，包括 `@Service`、`@Repository`、`@Controller` 和自定义组件注解。引入 Jakarta Inject 后也可扫描 `@Named`。配置类用 `@Bean` 声明 Bean，XML 用 `<bean>`。
      - **导入与自动配置**　`@Import` 导入类、选择器或注册器，`@ImportResource` 导入 XML 等定义资源。Boot 按条件提供自动配置，`@Conditional` 和 `@Profile` 控制定义何时生效。
      - **编程与框架注册**　显式注册可用 `AnnotationConfigApplicationContext.register`、`GenericApplicationContext.registerBean` 或注册表的 `registerBeanDefinition`。扩展可用 `ImportBeanDefinitionRegistrar`、`BeanDefinitionRegistryPostProcessor` 或 Spring 7 起的 `BeanRegistrar` 批量注册。MyBatis Mapper 和 Spring Data Repository 的代理由各自的扫描器或注册器登记。

   2. **依赖注入**

      | 注入位置 | 规则 |
      | --- | --- |
      | 构造器参数 | 必需依赖首选。单构造器可省注解，多个用 `@Autowired` 或 `@Inject` 指定。Lombok 生成的也一样 |
      | 工厂方法参数 | 调 `@Bean` 或 XML 工厂方法前解析参数，可传其他 Bean |
      | 实例字段 | 构造后用 `@Autowired`、`@Inject` 或 `@Resource` 填充 |
      | setter 或实例方法 | `@Autowired`、`@Inject` 可标 setter 或多参数方法。`@Resource` 只支持单参数属性 setter |
      | 容器回调 | 用 `ApplicationContextAware`、`BeanFactoryAware` 取得容器设施 |
      | 外部对象 | `AutowireCapableBeanFactory.autowireBean` 和 `@Configurable` 只向已有实例注入。后者还要引入 `spring-aspects`，对目标类启用 AspectJ 编织，用 `@EnableSpringConfigured` 或相应 XML 启用装配切面 |

      **怎样选择依赖**

      - **显式指定**　XML 用 `constructor-arg` 或 `property` 配合 `ref` 引用 Bean，也支持按名称、类型或构造器自动装配。Java 配置可通过构造器或 setter 显式传入依赖。
      - **按类型**　`@Autowired`、`@Inject` 按类型匹配，泛型、`@Qualifier`、`@Named` 可缩小范围。`@Primary` 标记首选，Spring 6.2 起可用 `@Fallback` 标记后备候选。按 `@Priority` 选择时，数值最小者优先且必须唯一。
      - **按名称**　按类型注入也能匹配字段名或形参名。Spring 6.1 起用 Java 形参名要加 `-parameters` 编译。`@Resource` 有指定名称就按名称找，否则先找字段名或 setter 属性名，默认名称没命中才按类型找。
      - **可选**　用 `Optional<T>`、`@Nullable`，或在字段、方法上标 `@Autowired(required = false)`。允许没有，单值依赖有多个候选时仍要能选出一个。
      - **全要**　注入数组、`List<T>`、`Set<T>` 或以 Bean 名为键的 `Map<String, T>`。数组和列表可用 `@Order` 或 `Ordered` 排序。
      - **配置值**　单值也可从 `Environment` 读。成组配置注册成 Bean 后按类型注入。

   3. **获取与使用**

      | 入口 | 使用规则 |
      | --- | --- |
      | 已注入的引用 | 直接调，集合可遍历，映射可按 Bean 名选。事务、异步、缓存用代理时，要经过代理才生效 |
      | 按需获取 | `ObjectFactory<T>`、`ObjectProvider<T>` 调 `getObject()`，Jakarta `Provider<T>` 调 `get()`。`ObjectProvider` 的 `getIfAvailable()` 允许缺失，`getIfUnique()` 还允许歧义，`orderedStream()` 按序遍历 |
      | 延迟代理 | 注入点的 `@Lazy` 延迟解析目标，作用域代理调用时才找当前作用域的实例 |
      | 方法查找 | `@Lookup` 或 XML 的 `lookup-method` 让容器生成子类，每次调用都查 Bean。使用方要由容器调构造器创建，方法要能重写 |
      | 主动查找 | `BeanFactory` 或 `ApplicationContext` 的 `getBean` 按名、类型或二者查找，`getBeanProvider` 按需查。`ApplicationContext` 还能按类型或注解批量查。普通名称取 `FactoryBean` 的产品，加 `&` 前缀取工厂 |
      | 配置和回调 | 优先用 `@Bean` 方法参数引用其他 Bean。`@Configuration` 开启方法代理时，直接调可拦截的 `@Bean` 方法也由容器解析。支持 Bean 引用的 SpEL 可按名访问，框架可自动调已注册的监听器和处理器 |
      | 测试替换 | 普通单测通过构造器或 setter 传入替身。Spring Framework 6.2 起，容器测试可用 `@TestBean`、`@MockitoBean` 替换 Bean，或用 `@MockitoSpyBean` 包装原实例。 |

      **用的是同一个对象吗？**

      - `singleton`（默认）在同一容器内每个定义共用一个实例。`ApplicationContext` 通常在启动时创建它。定义上标 `@Lazy` 后按需创建，若启动时就有别的单例直接依赖它，仍会一起创建。
      - `prototype` 每次向容器取都会新建，用完自己释放资源。直接注入单例只取一次，所以反复调这个单例，用的仍是同一个对象。
      - Web 可按请求、会话、Servlet 应用、WebSocket 会话复用，也可自定义 `Scope`。

2. **容器生命周期与代理**

   `BeanFactory` 负责创建和获取 Bean，`ApplicationContext` 还提供环境信息和事件机制。依赖注入后执行 `@PostConstruct` 等初始化回调，适用时在销毁前执行 `@PreDestroy`。`@EventListener` 监听应用事件。

   `BeanFactoryPostProcessor` 调整 Bean 定义，`BeanPostProcessor` 处理实例，也可创建代理。Spring 表达式语言（SpEL）可计算缓存键或权限条件。

   AOP 常管日志、计时和事务。切点选方法，通知选时机。`@Before` 在调用前，`@AfterReturning` 在正常返回后，`@Around` 包住调用。

   - **代理没生效？** 类内自调用和直接 `new` 都会绕过代理。JDK 代理暴露接口，CGLIB 要求类能继承、方法能重写。AspectJ 编译期或加载期织入要另配。
   - **Starter**　Boot 3.x 用 `spring-boot-starter-aop`，4.x 用 `spring-boot-starter-aspectj`。

#### Java Web 与 Servlet

Tomcat 监听端口、管理 Servlet 生命周期，将 HTTP 请求交给 `HttpServlet`。Context Path 是应用路径前缀。部署 WAR 须匹配容器版本，Boot 2 使用 `javax.servlet`，Boot 3 起使用 `jakarta.servlet`。

Filter 在 Servlet 前后处理编码、日志和 CORS。Spring Security 通过 Filter 链认证、授权。排查跨域问题时检查预检 `OPTIONS` 请求及响应头。Listener 监听应用、请求或 Session 的生命周期，`JSESSIONID` Cookie 将后续请求关联到同一会话。

#### Spring MVC 处理请求

`DispatcherServlet` 先让 `HandlerMapping` 找处理方法，再由 `HandlerAdapter` 调 Controller。用 `WebMvcConfigurer` 定制 MVC，可注册在处理器前后执行的 Interceptor。

路由先看 `@RequestMapping` 公共前缀，再看 `@GetMapping`、`@PostMapping` 等方法限制。`consumes` 匹配请求媒体类型，`produces` 参与决定响应媒体类型。

| 数据 | 处理方式 |
| --- | --- |
| 路径、查询参数和表单 | `@PathVariable` 读路径变量，`@RequestParam` 读参数，`@ModelAttribute` 将参数绑定到对象。 |
| 请求头、Cookie 和文件 | `@RequestHeader` 读请求头，`@CookieValue` 读 Cookie，`@RequestPart` 或 `MultipartFile` 接收上传内容。文件须检查大小、类型和保存路径。 |
| JSON 请求体 | `@RequestBody` 通过 `HttpMessageConverter` 将 JSON 转为对象。使用 Jackson、Fastjson 或 Fastjson2 时，核对转换器及字段、日期和未知属性的处理规则。 |
| 响应 | `@RestController` 将返回值写入响应体，`ResponseEntity` 设置状态和响应头，`ModelAndView` 返回视图。响应 DTO 或 VO 限定对外字段。 |

- **哪些字段允许改？** 修改资料的请求 DTO 只收昵称、头像等允许修改的字段。用户身份从登录态取，角色、余额别跟表单或 JSON 一起绑定到实体上。用 `@ModelAttribute` 做属性绑定时，也可用 `WebDataBinder.setAllowedFields(...)` 限定字段。
- **必填正数怎么写？** `@Positive` 允许 `null`，还要加 `@NotNull`。文本至少含一个非空白字符用 `@NotBlank`。`@Valid` 触发对象或级联校验，`@Validated` 可指定分组。Bean Validation 2.0 用 `javax.validation`，3.0 起用 `jakarta.validation`。
- **校验失败**　对象校验可抛 `MethodArgumentNotValidException`，紧跟参数的 `BindingResult` 可接收错误。Framework 6.1 起，MVC 内建方法校验可抛 `HandlerMethodValidationException`。类上标 `@Validated` 则走 AOP。
- **正常返回**　REST 可直接返回资源，也可跟异常处理器共用「业务码、消息、数据」格式。HTTP 状态另设，固定用 `@ResponseStatus`，动态用 `ResponseEntity`。提交和回滚归 Service 事务管。
- **错误响应**　RFC 9457 的 `ProblemDetail` 用 `application/problem+json` 返回状态和详情，可附业务码、字段错误和 trace ID。堆栈留在日志里。Boot 设 `spring.mvc.problemdetails.enabled=true` 后，内建异常也用这个格式。

#### 对象命名与分层

- DTO 跨层或跨服务传输数据。`Req`、`Resp` 表示请求与响应，`Cmd`、`Query` 表示写入意图与查询条件。BO 组织业务数据，PO 映射持久化数据，DO 可指领域对象或数据对象。
- VO 在接口中可指展示对象，在 DDD 中指值对象。值对象按属性判等，通常不可变。实体按业务身份识别。
- `adapter` 对接外部协议，`app` 编排用例，`domain` 定义领域规则，`infra` 提供基础设施。Converter 负责转换，Assembler 负责组装，Facade 提供简化入口，`Impl` 表示接口实现。

DDD 在限界上下文内建模。外部通过聚合根访问聚合，由它维护内部一致性，Repository 按聚合存取。防腐层（ACL）转换外部和本领域的模型。横跨多个对象、放在哪个都不合适的规则，可交给领域服务。

#### Spring 事务与回滚

几次写入要一起提交，通常在 Service 方法上标 `@Transactional`。默认走代理，类内自调用绕过事务拦截器。外层没事务，内层注解不会开启事务。外层已有事务，内层仍在这笔事务中执行。想让内层的事务规则生效，就调另一个 Bean 的事务方法，或用 `TransactionTemplate`。

| 传播方式 | 已有事务 | 无事务 |
| --- | --- | --- |
| `REQUIRED`（默认） | 加入 | 新建 |
| `REQUIRES_NEW` | 挂起原事务，保留原 JDBC 连接，通常再借一条连接开启独立事务 | 新建 |
| `NESTED` | 支持时创建保存点 | 新建 |
| `SUPPORTS` | 加入 | 无事务 |
| `NOT_SUPPORTED` | 挂起，按无事务执行 | 无事务 |
| `MANDATORY` | 加入 | 抛异常 |
| `NEVER` | 抛异常 | 无事务 |

- **为什么会等连接？** 池里只有 10 条连接，10 个外层事务各占一条，再一起调 `REQUIRES_NEW`，谁也借不到。按并发和嵌套层数预留连接，或限制外层并发。内层还得避开外层锁住的记录。
- **回滚条件**　`RuntimeException` 或 `Error` 传出事务方法时默认回滚。`rollbackFor` 可纳入受检异常，`noRollbackFor` 指定例外。Framework 6.2 起，`@EnableTransactionManagement` 的 `rollbackOn` 可设为 `ALL_EXCEPTIONS`，调整全局默认值。
- **捕获异常还能回滚吗？** 看在哪儿捕获。事务方法自己捕获异常后正常返回，代理通常会尝试提交。默认配置下，经代理调用另一个 `REQUIRED` 方法，若 `RuntimeException` 传出内层，事务拦截器就会把共享事务标为 rollback-only。外层即使捕获后正常返回，提交时仍会回滚并抛 `UnexpectedRollbackException`。
- **隔离与超时**　通常在新事务中生效。`DEFAULT` 沿用数据库隔离级别，`readOnly` 的约束看实现。
- **换线程、换库**　JDBC 本地事务跟线程和数据源走。多数据源要对齐路由、`transactionManager` 和 Mapper。`@Async` 换线程要单独划事务。响应式事务用 Reactor 上下文传递。
- **死锁**　固定更新顺序，少占锁。死锁回滚后按需重试整笔事务。
- **外部调用**　HTTP 调用尽量放在本地事务外。跨库要原子提交，可在各资源支持 XA 时用 JTA 协调。Saga 靠补偿达成最终一致。
- **提交后发消息**　`@TransactionalEventListener` 默认在 `AFTER_COMMIT` 回调，发布事件时没事务就不执行。回调时原事务已提交，不能再靠它提交新写入。要可靠投递，可在原事务里写入[事务发件箱](#消息队列)，提交后再由转发器发送。

#### MyBatis 访问数据库

调 Mapper 方法，实际调的是 MyBatis 代理。它找注解或 XML 里的 SQL，绑参数，交给 JDBC 执行。普通写入可返回影响行数，查询可返回对象或集合。

| 环节 | 机制与配置 |
| --- | --- |
| 接入 | `org.mybatis.spring.boot:mybatis-spring-boot-starter` 要写版本。3.0 系列配 Boot 3.2–3.5，4.0 系列配 Boot 4.0+。Boot BOM 可管 MySQL 驱动版本。`spring.datasource.*` 配连接，凭证放包外 |
| 注册与会话 | `@Mapper` 或 `@MapperScan` 注册接口。XML 的 `namespace` 是接口全名，语句 `id` 是方法名。`SqlSessionTemplate` 在同一事务复用同一工厂的会话 |
| 传参 | `@Param` 命名，`#{参数名}` 用 JDBC 占位符绑值。`${表达式}` 直接拼 SQL，动态表名、列名、排序方向只能从白名单选 |
| 动态 SQL | OGNL 判断条件，`<if>`、`<choose>` 选片段，`<bind>` 定义变量。`<where>` 有条件才加 `WHERE`，还会去掉开头多余的 `AND` 或 `OR`。`<foreach>` 展开集合，空集合要按业务返回空结果或拒绝操作，以免丢掉过滤条件 |
| 结果 | 查一行或一组，`resultType` 都填单行类型或别名。列别名可对齐属性名。`resultMap` 用 `association` 映射嵌套对象，`collection` 映射集合。`TypeHandler` 定制类型转换 |
| 自增主键 | `useGeneratedKeys` 配合 `keyProperty` 回填到指定属性 |
| 一级缓存 | 默认 `SESSION`，重复查询可能拿到同一对象，更新或提交会清空。`STATEMENT` 只管一条语句 |
| 二级缓存 | 默认只用一级缓存。全局 `cacheEnabled` 默认开启，还要在 Mapper 里用 `<cache/>` 或 `@CacheNamespace` 配置，才能在同一 namespace 跨会话共享。跨 namespace 读写要共享缓存或关掉二级缓存，否则可能读到旧值。多实例还要协调失效 |
| 慢查询 | 查参数、执行计划和索引，再看锁等待、连接池。避免循环查出 N+1 次。批量写入按事务时长控制批次 |
| 翻页 | ID 降序就取小于上页末条 ID 的一页。按时间排要加唯一 ID 区分同一时刻的记录。索引要匹配过滤和排序，XML 里的 `<` 写成 `&lt;` |

**扣库存，怎么知道扣成功了？**

- 数量必须为正。用同一条 `UPDATE` 按唯一标识查余量，够了才从当前值扣。影响 1 行才成功，0 行表示记录不存在或余量不够。要撤销同一事务里的其他写入，就抛符合回滚规则的异常。
- 依赖上次读到的状态，可校验版本号，或在短事务里用 `SELECT … FOR UPDATE` 锁记录。
- 扣库存、乐观锁都要马上看行数，用默认的 `ExecutorType.SIMPLE`。`ExecutorType.BATCH` 下 SQL 可能还在排队，`int` 返回占位值，`boolean` 甚至会是 `false`。等 `flushStatements()` 后再查每组 `BatchResult.getUpdateCounts()`。`SUCCESS_NO_INFO` 也不能证明只改了 1 行。

>e.g. 只剩 1 件库存，连续 2 次执行 `UPDATE product SET stock = stock - 1 WHERE id = 1 AND stock >= 1`。用 MyBatis 3.5.19 + H2 试了下，`SIMPLE` 依次返回 1、0。`BATCH` 两次拿到的都是同一个负数，调用 `flushStatements()` 后才看到 `[1, 0]`。这时若回滚，库存还是 1 件。

**超时再调，会不会扣两次？**

1. 客户端重试用同一个 `Idempotency-Key`。服务端给「已认证调用方 + 幂等键」加唯一约束。
2. 同一事务里存请求指纹、写业务数据、保存可重放的结果。
3. 重试撞到唯一约束，先退出事务再查原结果。参数相同就返回原结果，同键异参可返回 HTTP 409。
4. 调外部服务也要传幂等键、记状态。结果不明，先查单或对账。

#### MyBatis-Plus 与 MyBatis 的区别

MyBatis-Plus 根据实体生成常用单表 SQL。表名、列名和自增主键的默认规则见下文「约定大于配置」。

| 操作 | MyBatis | MyBatis-Plus |
| --- | --- | --- |
| 单表增删改查 | 在注解或 XML 中写 SQL。 | Mapper 继承 `BaseMapper<T>` 后可用 `selectById`、`insert`、`updateById`、`deleteById`。 |
| 筛选与排序 | `<if>` 选择条件，`ORDER BY` 排序。 | `LambdaQueryWrapper` 用 getter 定位列。`eq` 匹配等值，`ge` 匹配下限，布尔参数控制是否加入条件，`orderByDesc` 降序排列。条件对象传给 `selectList`。 |
| 分页 | 按数据库方言写分页 SQL，需要总数时另查 `COUNT`。 | 注册 `PaginationInnerInterceptor` 后，用 `selectPage` 传入 `Page` 和条件对象。`Page` 指定页码（从 1 开始）和每页条数，总数可按需查询。 |
| 联表与聚合 | 编写 `JOIN`、`GROUP BY`，结果映射到 DTO。 | 同一 Mapper 可同时使用通用 CRUD 和自定义 XML。 |

- **仓储与业务接口**　Service 管业务和事务，能直接调 Mapper。Plus 3.5.9 重构后，通用 CRUD 仓储可实现 `IRepository<T>`。3.5.15 的 `CrudRepository` 是抽象类，给具体子类标 `@Repository` 并纳入扫描即可注入。旧项目也可用 `IService<T>` 和 `ServiceImpl<M, T>` 提供 `save`、`getById` 等。能调哪些方法看注入点声明的接口。
- **Starter 与拦截器**　Boot 3 用 `com.baomidou:mybatis-plus-spring-boot3-starter`，Boot 4 用同组的 `mybatis-plus-spring-boot4-starter`（Plus 3.5.13 起），均含 MyBatis 集成依赖。分页拦截器须注册到 `MybatisPlusInterceptor`。3.5.9 起需另配匹配的解析模块，Java 17+ 可用 `mybatis-plus-jsqlparser`。
- **写入行为**　`@TableLogic` 让通用删除改写删除标记、通用查询过滤已删除行。`@Version` 配合乐观锁插件校验旧版本，业务层须检查影响行数。`@TableField` 的 `fill` 设为 `FieldFill.INSERT` 时，可配合 `MetaObjectHandler` 在插入时填充字段。

#### Spring Cloud 微服务协作

Spring Boot、Spring Cloud 发布系列（release train）和 Spring Cloud Alibaba 的版本须符合兼容表，通过 BOM 统一管理。

| 能力 | 机制与排查 |
| --- | --- |
| 发现与配置 | 按应用名找实例。查 Nacos、Eureka 或部署平台的注册信息、健康状态、端口。Nacos 还要对齐命名空间和分组，组内用 dataId 区分配置。Nacos Config 或 Spring Cloud Config 配置没生效，就查标识、环境、优先级和刷新状态 |
| 服务调用 | OpenFeign 的 `@FeignClient` 和 HTTP Service Clients 的 `@HttpExchange` 声明 HTTP 接口。Dubbo 用 `@DubboReference` 引用远程服务，Triple 配合 Protobuf IDL 可跨语言调用。调用失败依次查服务发现、连接、超时和响应。 |
| 网关 | Gateway 按路径、域名或请求头路由，也可鉴权、限流。灰度发布将部分流量分给新版本，泳道按标签或环境引导整条调用链。 |
| 容错 | LoadBalancer 选择实例，Sentinel 和 Resilience4j 提供限流、熔断。排查规则范围、触发条件和降级方式。设置调用链总超时，临时故障只重试幂等或已去重的调用。 |

OpenFeign 已进入功能完备阶段。`@Retryable` 的属性取决于注解来自 Spring Retry 还是 Spring Framework 7。

### 数据库、缓存

- **并发写入**　用数据库约束和条件更新保护业务规则。
- **旁路缓存（Cache-aside）**　读不到就查库回填。写时先提交数据库，再删缓存。要是读请求先查到旧值，等缓存删完才回填，旧值就回来了。设 TTL 限制存留时间，回填时校验版本，避免覆盖新值。失效通知要可靠投递可用事务发件箱。

| 缓存问题 | 现象 | 处理 |
| --- | --- | --- |
| 穿透 | 不存在的数据被反复查库 | 短期缓存空值 |
| 击穿 | 热点键过期，请求集中查库 | 同一键只允许一个请求重建 |
| 雪崩 | 大量键同时过期，数据库负载突增 | 错开过期时间 |

- **监控**　关注命中率、回源请求量、过期和淘汰的键数。
- **组件与锁**　Caffeine 提供本地缓存，Lettuce 连接 Redis，JetCache 可组合两级缓存。Redisson 锁租约到期后，原持有者可能仍在执行，关键写入需校验版本或依靠数据库约束。
- **租户隔离**　通过服务端验证的租户标识限定 SQL 范围、缓存键和配置。租户上下文存入 `ThreadLocal` 时，在 `finally` 中清理，避免线程复用时串租户。

### 消息队列

**事务发件箱（transactional outbox）** 把业务变更和待发事件写入同一数据库事务。

1. **发送**　事务提交后，转发器按事件 ID 发布，确认代理已接收并成功路由后，再标记已发送。发布成功后、标记前宕机，可能导致重发。
2. **消费**　去重记录和业务结果在同一事务提交，再确认消息（ACK）或提交消费位点（offset）。调用外部系统时，用幂等键避免重复执行。

交付语义有至多一次、至少一次和恰好一次，发布端与消费端需分别判断。短暂故障退避重试，超过上限后转死信或人工处理。

| 机制 | RabbitMQ | Kafka |
| --- | --- | --- |
| 路由与顺序 | Exchange 路由到队列。重投递、并发消费可能改变处理顺序 | 分区内按 offset 排序，同业务键通常进入同一分区 |
| 发布与消费确认 | Publisher confirm 确认发布，消费者 ACK 确认处理。未路由也可能收到正向 confirm，AMQP 0-9-1 用 `mandatory` 配合 `basic.return` 识别 | 传统消费组提交下一条待消费的 offset。业务已提交、位点未提交时会重读 |
| 重投与并发消费 | NACK 后是否重入队或转死信取决于参数和队列配置 | 4.2 起，share group 可用于生产，支持同分区并发消费、逐条确认和统计投递次数 |
| 延时 | 固定延时可用 TTL + DLX，按延时分队列以免短 TTL 消息被队头阻塞。4.4 起，quorum queue 可用 `x-opt-delivery-time` 指定毫秒时间戳 | 普通 Topic 的单条消息延时需业务实现 |

### 定时任务

| 任务 | 触发与执行 |
| --- | --- |
| 到期任务 | 消息队列延时投递、Redis ZSET 按到期时间排，或按「状态、到期时间、ID」联合索引定期扫库。更新时带上 ID、当前状态和到期时间，再查影响行数，免得重复投递或并发操作覆盖已完成的结果。ZSET 还要恢复已领未完成的任务 |
| 周期任务 | 进程内用 `@Scheduled` 或 `ScheduledExecutorService`。批处理、集群调度可用 Quartz 或 XXL-JOB。多实例统一调度或协调领取，重试须幂等，重启补跑须持久化执行状态 |

**RabbitMQ 到期转发**　TTL + DLX 要投两次。首次发布既要看 confirm，也要确认路由到了延时队列。即使入队成功，也不能保证到期转发成功。到期时目标队列不可用，默认策略可能丢消息。可给源 quorum queue 配 DLX、`dead-letter-strategy=at-least-once` 和 `overflow=reject-publish`，或定期查库补跑。

**Spring 调度**　在可扫描的配置类上用 `@EnableScheduling` 开启。`@Scheduled` 的 cron 有六个字段，首位为秒，`zone` 指定时区。`fixedDelay` 从上次结束后计时，`fixedRate` 按计划开始时间计间隔，默认时间单位为毫秒。

Boot 自动配置的平台线程调度器默认单线程，可调 `spring.task.scheduling.pool.size`。Java 21+ 开启 `spring.threads.virtual.enabled` 后，虚拟线程调度器忽略池大小，`fixedDelay` 仍共用一条调度线程。

## 约定大于配置

目录、名称和类型符合约定，就能少写配置。下面按 Boot 4.2 的 Servlet 应用核对，最低要求是 Java 17、Spring Framework 7.1、Servlet 6.1。

### 整个项目 · 源码、构建与测试

- **放哪儿？** Maven 和 Gradle Java 插件默认编译 `src/main/java`，把 `src/main/resources` 打进普通 JAR。测试用 `src/test/java`、`src/test/resources`。
- **父 POM**　Maven 的 `relativePath` 默认指向 `../pom.xml`，留空跳过相对路径。Maven 4 还能在本次构建里找父项目。坐标没匹配上再查仓库。
- **Maven 打包**　`packaging` 默认 `jar`，打 WAR 改 `war`。普通 JAR 跑 `mvn package`，编译、单测后得到 `target/${artifactId}-${version}.jar`。改目录用 `build.directory`，改文件基本名用 `build.finalName`。
- **Maven 测试**　Surefire 在 `test` 阶段找 `*Test` 等单测，报告在 `target/surefire-reports/`。绑定 Failsafe 的 `integration-test` 和 `verify` 目标后，`mvn verify` 会跑并检查 `*IT` 等集成测试。
- **Gradle**　Java 插件建 `main`、`test` 两个源集，目录在 `sourceSets` 改。`build` 包含 `assemble`（`jar` 打包到 `build/libs/`）和 `check`（`test` 跑单测）。
- **Boot 可执行 JAR**　BOM 只管版本。Maven 还要执行 Boot 插件的 `repackage`，Gradle 用 `bootJar`。

### 整个应用 · 启动、扫描与配置

- **向下扫组件**　`@SpringBootApplication` 声明配置类、启用自动配置，从启动类所在包向下扫描。单用 `@ComponentScan` 从声明类所在包开始。
- **向上找测试配置**　没给主配置类或资源时，`@SpringBootTest` 从测试类所在包往上找 `@SpringBootConfiguration`。嵌套 `@Configuration` 可作主配置，`@TestConfiguration` 补充配置。
- **读哪份配置？** `application.properties`、`application.yaml`、`application.yml` 都行。同一位置有 YAML 和 `.properties` 时，优先后者。包内找类路径根目录、`config/`，包外找工作目录、`./config/` 和它的一级子目录。
- **谁覆盖谁？** 后者覆盖前者。包内通用 → 包内 profile → 包外通用 → 包外 profile → 环境变量 → JVM 系统属性 → 命令行参数。profile 文件名是 `application-{profile}.*`，未激活时用默认 profile，通常为 `default`。
- **改位置**　`spring.config.additional-location` 追加，`spring.config.location` 替换默认位置。
- **Web**　独立运行并保留 `spring-boot-starter-webmvc` 默认依赖时，启动内嵌 Tomcat 11，注册 `DispatcherServlet`。默认端口 `8080`，用 `server.port` 改。MVC 和 WebFlux 标准 Starter 都在时，默认选 MVC。

### Web 与数据访问 · 子系统默认行为

- **MVC 配置**　注册 `WebMvcConfigurer` Bean 是补充默认配置。加 `@EnableWebMvc` 就由应用接管，Boot 退出 MVC 自动配置。
- **静态资源**　Boot MVC 默认用 `/**` 映射类路径下的 `META-INF/resources/`、`resources/`、`static/`、`public/` 及 ServletContext 根目录。`spring.web.resources.static-locations` 替换类路径资源位置，`spring.mvc.static-path-pattern` 改请求路径模式。
- **JDBC**　运行时有支持 JDBC 4 服务发现的驱动，`DriverManager` 就能按 URL 选驱动，省掉 `Class.forName`。Boot 建连接池首选可用的 HikariCP。没配连接信息就尝试嵌入式数据库。自己提供 `DataSource` 则跳过默认数据源。
- **Mapper 扫描**　有唯一候选数据源（多数据源可设 `@Primary`），MyBatis Starter 默认从 Boot 自动配置基础包向下扫 `@Mapper`。已有 `MapperFactoryBean` 或 `MapperScannerConfigurer` 就跳过默认扫描。
- **指定包**　`@MapperScan` 扫包内接口，省掉逐个标 `@Mapper`。跨模块也要覆盖目标接口。MyBatis-Spring 2.0.4 起，不写包名就从声明类所在包向下扫。
- **XML**　MyBatis-Spring 用 `mapperLocations`，Starter 用 `mybatis.mapper-locations`。MyBatis-Plus Starter 默认读 `classpath*:/mapper/**/*.xml`，用 `mybatis-plus.mapper-locations` 改。

### 单个类与接口 · Bean、Mapper 与实体

- **类和资源**　普通源文件可直接用同包和 `java.lang` 中能访问的类型。普通类路径应用里，`Class.getResource` 相对路径从本包找，以 `/` 开头从类路径根找。
- **Bean**　扫描组件按 JavaBeans 首字母规则从类名取名。`@Bean` 默认取方法名，用 `name` 改。默认 `singleton`，每次要新实例可设 `@Scope("prototype")`。
- **注入**　Spring 4.3 起，唯一构造器可省 `@Autowired`。单值按类型找，候选多就用 `@Qualifier` 筛选或 `@Primary` 设首选。
- **Mapper**　注册接口时，MyBatis 会尝试加载类路径下同包同名的 XML。
- **表名**　MyBatis-Plus 3.5.x 默认开 `tableUnderline`，如 `UserOrder` 对应 `user_order`。例外用 `@TableName`。

### 单个方法 · 请求、事务与 SQL 参数

Spring MVC 按 Java 形参名绑定时，编译需开启 `-parameters`。也可在注解中显式指定参数名。

| Controller 方法声明 | 默认行为与条件 |
| --- | --- |
| `@PathVariable` | 读取路径变量。 |
| `@RequestParam` | 读取查询参数或表单字段。默认必填，缺参返回 400。可用 `required = false`、`Optional` 或 `defaultValue` 声明为可选。 |
| 未标注的简单类型 | 无专用解析器时，按同名请求参数读取，默认非必填。`int` 无法接收空值，缺参通常返回 500。可改用包装类型，或用 `@RequestParam` 指定默认值。 |
| `@ModelAttribute` | 将请求参数、路径变量和请求头绑定到对象，同名时请求参数优先。无专用解析器的复杂参数默认采用此方式。 |
| `@RequestBody` | 按媒体类型选择转换器。Boot 4 MVC Starter 默认用 Jackson 3 处理 JSON。存在 Jakarta Validation 实现时，`@Valid` 可触发对象校验。 |
| 返回字符串 | `@Controller` 方法默认返回视图名。`@ResponseBody` 或 `@RestController` 将字符串写入响应体。 |

- **事务**　启用声明式事务且经默认代理调用时，`@Transactional` 默认 `REQUIRED`，有事务就加入，没有就新建。按默认异常规则，`RuntimeException` 或 `Error` 传出会触发回滚，受检异常通常不会。
- **SQL 参数**　单个普通对象没标 `@Param`，按属性名取。多个普通参数可用从 1 开始的 `paramN`，如 `param1`、`param2`，也可用 `@Param` 命名。

### 单个属性 · 命名、绑定与列映射

- **JavaBeans**　属性名看公开 getter 或 setter，可与字段名不同。去前缀后通常首字母小写，前两个字母都大写就保留。如 `getUserId()` 对应 `userId`，`getURL()` 对应 `URL`。`boolean` 可用 `is` 或 `get`，`Boolean` 用 `get`。
- **Boot**　`@ConfigurationProperties` 扫描或显式注册成 Bean 后按前缀绑定，`user-id` 能绑到 `userId`。
- **MyBatis**　`autoMappingBehavior` 默认 `PARTIAL`，简单结果中未显式映射的列按名找属性。嵌套结果默认不自动映射，可在对应 `resultMap` 上开 `autoMapping`。要把 `user_id` 映射成 `userId`，用列别名或开启 `mapUnderscoreToCamelCase`（原生默认关）。
- **MyBatis-Plus 3.5.x**　默认开 `mapUnderscoreToCamelCase`。`@TableField` 可指定列名，`exist = false` 排除非表字段。Lambda 查询沿用字段映射。
- **Plus 主键**　没标 `@TableId` 默认认 `id`。插入时 `Long` 主键为空，默认用 `ASSIGN_ID` 赋值。数据库自增用 `@TableId(type = IdType.AUTO)`。

## 后端排障速查

先锁定环境、实例和时间段，再对比并发数、吞吐量、延迟与错误率。用 `traceId` 串起请求日志，用 span 看分段耗时。SkyWalking 查调用链，MDC（Mapped Diagnostic Context）向日志写入上下文。异步链路中断时，检查上下文是否随任务传递。

| 现象 | 检查顺序 |
| --- | --- |
| 启动失败或依赖不符 | `mvn -v` 查 JDK，`dependency:tree` 查依赖版本，`help:effective-pom` 查生效配置，Boot 的 `--debug` 查自动配置 |
| 请求失败或跨域 | 400 查参数，404 查路径，405 查 HTTP 方法，415 查 `Content-Type`。跨域查 CORS 预检 |
| 服务端或网关报错 | 500 查应用异常，502 查上游响应，503 查服务可用性，504 查网关等待上游超时 |
| SQL 未回滚 | 查代理调用、异常回滚规则、线程切换及事务管理器与数据源的配对 |
| P99 升高 | 约 99% 的请求耗时不超过 P99。跨实例先合并直方图再算分位数。沿调用链查 SQL、锁、连接池、下游和缓存 |
| 普遍超时但 CPU 不高 | 查连接池等待、执行器队列和拒绝数。`jcmd` 指定目标 PID，`Thread.print` 查平台线程。JDK 21 的 `Thread.dump_to_file` 可用 `-format=json` 和输出路径保存含虚拟线程的快照 |
| OOM 或 GC 后存活堆持续增长 | 结合异常和 GC 日志区分堆、元空间、本地内存或线程资源。JFR 查分配与 GC，堆转储查引用链。采集前确认性能影响和存储权限，转储可能含业务数据 |
| 消息积压、重复或丢失 | 依次查发布确认、消费耗时、ACK 或 offset、重试和死信 |

### 测试与回归

| 范围 | 验证重点 |
| --- | --- |
| 业务规则 | JUnit 单测覆盖精度、临界值、空输入和异常分支 |
| HTTP 接口 | `@WebMvcTest` 配合 MockMvc 验证参数校验、状态码和错误体结构 |
| 数据与消息 | `@SpringBootTest` 配合 Testcontainers 验证事务回滚和重复消费的幂等性。随机端口 HTTP 测试中，服务端事务独立于测试线程，结束后需清理服务端写入 |

**回滚到底是谁做的？** 测试方法也标了 `@Transactional`，默认结束时就会回滚。要验 Service 自己能否回滚，可让测试方法不开事务，先准备并提交库存，再通过注入的 Bean 调下单方法。让它在扣库存成功后、写订单时抛出预期的运行时异常。调用结束后再查数据库，既要没有新订单，库存也得没变。

## 名词解析

### 常见库、组件与运维术语

| 名称 | 用途 |
| --- | --- |
| Lombok、MapStruct | Lombok 生成 getter、构造器等成员。MapStruct 在编译期生成模型转换代码。通过 `import` 区分 MapStruct 和 MyBatis 的 `@Mapper` |
| Hutool、Guava | Hutool 提供日期和 I/O 工具，Guava 提供不可变集合和缓存 |
| EasyExcel、FreeMarker | EasyExcel 读写 Excel，官方仓库于 2025 年归档。FreeMarker 用 `${...}` 插值渲染邮件、文档或页面 |
| Hessian、OkHttp | Hessian 是二进制序列化协议，OkHttp 是 HTTP 客户端 |
| MinIO、对象存储 | 按 bucket 和 object key 定位文件。MinIO 提供 S3 兼容接口，可签发临时访问 URL |
