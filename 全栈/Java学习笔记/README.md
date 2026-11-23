# Java学习笔记

## 目录

| 学习路径 | 阅读顺序 |
| --- | --- |
| 入门 | [认识 Java](#java-概览) → [用 JDK 21 跑第一个程序](#环境配置与运行) |
| 语言 | [类型和值](#基本类型与引用类型) → [控制流](#语句表达式与控制流) → [面向对象](#面向对象) → [异常与资源关闭](#异常处理try-catch-finallythrowthrows) |
| 常用 API | [泛型](#泛型) → [集合与 Stream](#集合与-stream) → [时间与 I/O](#时间文本与-io) → [并发](#多线程与共享状态) |
| 读框架代码 | [注解与反射](#注解反射) → [Bean 的创建、注入与使用](#bean-的创建注入与使用) → [容器生命周期与代理](#容器生命周期与代理) |
| 写后端 | [构建与依赖](#构建与依赖管理) → [JDBC](#jdbc-与数据库访问演进) → [Spring Boot 请求流程](#spring-boot-学习顺序) · [项目目录结构](#spring-boot-项目目录结构) |
| 访问数据库 | [MyBatis 映射与动态 SQL](#mybatis-访问数据库) → [MyBatis-Plus 通用 CRUD](#mybatis-plus-与-mybatis-的区别) |
| 看系统协作 | [微服务调用](#spring-cloud-微服务协作) → [缓存](#数据库缓存) → [消息交付与延时任务](#消息队列) → [定时调度](#定时任务) |
| 读懂默认行为 | [约定大于配置](#约定大于配置) |
| 查问题 | [后端排障](#后端排障速查) · [测试回归](#测试与回归) · [常见库](#常见库组件与运维术语) |

## Java 概览

### 版本演进

| 写法 | 含义 |
| --- | --- |
| J2SE 1.2～1.4、J2SE 5.0 | Java 6 起，J2SE 改称 Java SE |
| Java 8、JDK 1.8、`1.8.0_202`、8u202 | 均指 Java 8，后两种还注明更新号 202 |
| Java 9 及以后 | 首段是主版本号，如 `21.0.11` 属于 Java 21 |

Oracle 的长期支持版本有 8、11、17、21、25，支持期限因发行商而异。

### 平台体系

| 平台 | 用途 |
| --- | --- |
| Java SE | 标准版，包括语言、虚拟机（JVM）和标准库 |
| Java EE / Jakarta EE | 企业应用规范，如 Servlet、Persistence 和 Validation。Java EE 的后继是 Jakarta EE。 |
| Java ME | 面向资源有限的嵌入式和移动设备。 |

### 运行体系：JDK / JRE / JVM

| 名称 | 职责 |
| --- | --- |
| JDK | 开发工具包，含运行环境和 `javac`、`java`、`jar`、`javadoc`、`jcmd` 等工具。JDK 9 起可用 `jshell` |
| JRE | 运行环境，含 JVM 和类库。旧项目常单独安装 Java 8 JRE |
| JVM | 执行字节码。HotSpot 用即时编译器（JIT）编译热点代码，用垃圾收集器（GC）回收不可达对象 |

`javac` 将 `.java` 编译为 `.class`。JVM 按类路径在目录或 JAR 中查找类和资源。跨平台运行时，字节码、依赖和本地组件都须与目标环境兼容。

JVM 先**加载**类定义，再**链接**。链接包括验证字节码、准备静态字段的默认值和解析符号引用。解析可以推迟，类在需要时才[初始化](#类对象构造器与初始化)。类的身份由二进制名和定义它的类加载器共同决定。

| 报错 | 先查什么 |
| --- | --- |
| `ClassNotFoundException` | `Class.forName` 等调用找不到类时，核对类名和运行时类路径 |
| `NoClassDefFoundError` | 运行时缺少依赖，或该类此前初始化失败 |
| `ExceptionInInitializerError` | 静态字段初始化器或静态块抛出的原始异常 |
| `UnsupportedClassVersionError` | 当前 JDK 是否支持该字节码版本 |
| `NoSuchMethodError` | 运行时与编译时的依赖版本是否一致 |

### 环境配置与运行

将程序以 UTF-8 保存为 `Hello.java`，在当前目录编译运行。

```java
package demo;

public class Hello {
    public static void main(String[] args) {
        System.out.println("你好，Java");
    }
}
```

```sh
mkdir -p out
javac -encoding UTF-8 -d out Hello.java
java -cp out demo.Hello
```

`-d` 指定编译输出目录，`javac` 按包名创建子目录。`-cp` 指定运行时类路径。启动类使用含包名的完整类名，类名之后的参数传给 `main` 的 `args`。

JDK 11 起可直接运行 `java Hello.java`。用新版编译器时，`javac --release 8` 可将语法、字节码和标准库 API 限定在 Java 8。

| 环境 | 核对方法 |
| --- | --- |
| Shell | `JAVA_HOME` 指向 JDK 目录，`$JAVA_HOME/bin` 放在 `PATH` 前面。用 `java -version` 和 `javac -version` 核对版本 |
| macOS | `/usr/libexec/java_home -V` 列出已注册的 JDK，`/usr/libexec/java_home -F -v 21` 显示 JDK 21 路径 |
| SDKMAN! | `sdk list java` 列出版本，`sdk install java <版本>` 安装。用 `sdk use java <版本>` 临时切换，用 `sdk default java <版本>` 设为默认 |
| IDE 与 Maven | 核对 IDEA 的项目 SDK 和 Cursor 的 `java.configuration.runtimes`。用 `./mvnw -v` 或 `mvn -v` 查看 Maven 实际使用的 JDK |

两个 IDE 共用输出目录时，若 `.class` 文件互相覆盖，可关闭 Cursor 的 `java.autobuild.enabled`。热替换见[构建与依赖管理](#构建与依赖管理)。

## Java SE 基础

### 基本类型与引用类型

变量和表达式有编译期类型。类、接口、数组和类型变量都允许空引用。

| 基本类型 | 定义 | 包装类 |
| --- | --- | --- |
| `byte`、`short`、`int`、`long` | 依次为 8、16、32、64 位有符号整数 | `Byte`、`Short`、`Integer`、`Long` |
| `float`、`double` | IEEE 754 的 binary32、binary64 浮点数 | `Float`、`Double` |
| `char` | 16 位无符号 UTF-16 代码单元 | `Character` |
| `boolean` | 取值为 `true` 或 `false`，宽度由实现决定，不能与数值互转 | `Boolean` |

在基本类型之间，`==` 比较数值或布尔值。在引用之间，`==` 判断是否指向同一对象或同时为 `null`。`Object.equals` 默认按引用比较，`String.equals` 按字符序列比较。`Objects.equals` 允许空引用，非空时仍遵循对象的 `equals` 规则。

`equals` 须满足自反、对称、传递和一致性，与 `null` 比较为 `false`。重写时也须重写 `hashCode`。相等对象哈希值相同，反之未必。用作 `HashMap` 键时，参与比较的字段须稳定。

#### 数值转换与浮点数

十进制整数默认 `int`，小数默认 `double`。`1L` 是 `long`，`1.0F` 是 `float`。

`byte → short → int → long → float → double` 可逐级拓宽，`char` 可拓宽为 `int` 及其后各类型。`int → float`、`long → float/double` 可能损失精度。整数收窄到更少位数时只保留低位，结果可能改变符号。

二元算术按 `double`、`float`、`long`、`int` 的顺序统一类型。移位结果取左操作数提升后的类型。

赋值时，取值在目标范围内的 `int` 常量可直接赋给 `byte`、`short` 或 `char`。传参时没有这项隐式转换。复合赋值会把运算结果转回左侧类型，因此 `byte` 变量可写 `b += 1`，直接赋值 `b = b + 1` 则需要显式转换。

整数除法向零截断，除数为零时抛出 `ArithmeticException`。浮点除零可得无穷大或 `NaN`，用 `Double.isNaN` 检测后者。`+0.0 == -0.0` 成立，`Double.compare` 可区分两者。

整数加减乘溢出会回绕，可用 `Math.addExact` 等检测。金额等需要精确十进制表示的值可用字符串构造 `BigDecimal`，除法必要时指定精度和舍入方式。`equals` 同时比较数值和标度，`compareTo` 只比较数值。

#### 包装类型和字符串

装箱将基本值转为包装对象，拆箱取出基本值。拆箱 `null` 会抛出 `NullPointerException`。解析整数字符串时，`Integer.parseInt` 返回 `int`，`Integer.valueOf` 返回 `Integer`。

`Integer.valueOf(int)` 至少缓存 `-128` 到 `127`。两个包装对象用 `equals` 比较值，包装整数与基本类型整数用 `==` 比较时会拆箱。无返回值的任务可用 `Callable<Void>`。`void.class` 等于 `Void.TYPE`。

`char` 字面量用单引号，`String` 字面量用双引号。连续的 `+` 从左到右结合，只要当前运算的一侧是字符串，就执行拼接。字符串不可变，循环追加可用 `StringBuilder`。

`"\n"` 是换行符，`"\\n"` 含反斜杠和 `n`。源码先处理 `\uXXXX` 转义。Java 15 起的文本块以 `"""` 加换行开头。

`length()` 数 UTF-16 代码单元，`codePointCount` 数码点。基本多文种平面以外的码点占两个代码单元。

#### 变量、值、引用与内存

| 变量 | 初值与归属 |
| --- | --- |
| 局部变量 | 只在块内有效，读取前须赋值 |
| 方法、构造器、Lambda、`catch` 参数 | 进入时取得参数值 |
| 实例字段、数组元素 | 属于对象，默认值为数值零、`'\u0000'`、`false` 或 `null` |
| 静态字段 | 同一运行时类型共享，默认值同上 |

变量作用域与对象生命周期相互独立。局部变量遮蔽字段时可用 `this.name`。作用域重叠的局部变量不能同名，嵌套类型可另行声明。

JVM 栈帧保存调用信息和局部变量，堆中的对象字段和数组元素也可保存基本值。HotSpot 的逃逸分析和标量替换能省去部分对象分配。

Java 按值传参。传入对象时，形参复制的是引用。修改对象时，调用方也能看到变化。给形参重新赋值时，调用方仍指向原对象。返回对象时传递的也是引用值。

Java 10 起，局部变量可用 `var` 推断静态类型，循环变量和资源变量也适用。单独的 `null` 或数组初始化列表不能提供类型，数组可用 `new int[]{1, 2}` 指明元素类型。字段、方法形参和返回类型须显式声明。Java 11 起 Lambda 形参可用 `var`。

#### 数组

数组具有固定长度，通过 `length` 字段读取，下标从 0 开始。按长度创建数组时，元素取得相应类型的默认值。数组变量可以指向另一数组。

`new int[3][]` 只创建外层，元素默认为 `null`，内层数组可长短不一。

`clone()` 和 `Arrays.copyOf` 都是浅复制，内层数组仍共享。`System.arraycopy` 按范围复制到已有数组。比较元素用 `Arrays.equals`，嵌套数组用 `Arrays.deepEquals`。

引用类型数组支持协变，`String[]` 可以赋给 `Object[]`。写入元素时按数组实际的组件类型检查，不兼容会抛出 `ArrayStoreException`。

稀疏矩阵只需保存行列数和非零项的 `(行, 列, 值)`。

#### 常量、事实不可变与 `final`

- `final` 变量只能赋值一次。`final List<String>` 固定引用，列表仍可能改变。`List.copyOf` 固定列表结构，可变元素仍可修改。
- 以常量表达式初始化的 `final` 基本类型或字符串变量是编译期常量。调用方可能将常量值编入自己的字节码，常量改值后须重编译调用方。
- 空白 `final` 没有初始化器。静态字段可在静态块赋值，实例字段可在实例块或构造器赋值。每条正常构造路径都须赋值。
- Lambda、局部类和匿名类只能捕获 `final` 或事实不可变（effectively final）的局部变量与参数。未声明 `final` 的变量，只要在每条执行路径上都遵守 `final` 的赋值限制，就满足捕获条件。外部字段按成员规则访问。

### 语句、表达式与控制流

- 条件须能求出 `boolean` 值。`&&` 和 `||` 从左向右短路求值，左侧已能决定结果时跳过右侧。
- `break` 退出循环或 `switch`，`continue` 进入下一轮。赋值、自增减、方法调用和对象创建可成句。
- 增强 `for` 遍历数组和 `Iterable`。遍历 `Map` 可用 `entrySet()` 等视图。给循环变量赋值不会替换元素。删除元素可用 `Iterator.remove()`，不支持时先收集再删除。
- 常量 `switch` 可用 `byte`、`short`、`char`、`int` 及其包装类、字符串和枚举。冒号分支可贯穿，箭头分支独立。Java 14 起，`switch` 表达式须穷尽取值，箭头块用 `yield` 给出结果。按类型匹配见[密封类型与模式匹配](#密封类型与模式匹配)。

### 方法

方法签名取决于方法名、类型形参和形参类型。仅改返回类型、参数名、访问级别或 `throws` 不能构成重载。

`void` 方法可用 `return;` 提前结束。有返回值的方法须返回兼容值，或以抛异常等方式退出。静态方法宜用类名调用。

编译器先匹配无需装拆箱的固定参数，再允许装拆箱，最后尝试可变参数。在首个有匹配的阶段选择最具体的方法。如果存在多个同样适用的重载而无法确定最具体者，调用有歧义。参数较少的重载可补上默认值，委托参数完整的重载执行。

可变参数必须位于形参列表末尾，方法内按数组处理，如 `int... nums` 的类型是 `int[]`。省略可变实参时得到空数组。直接传入对应类型的数组时按固定参数匹配，也可以传入空引用。

#### Javadoc

| 标签 | 内容 |
| --- | --- |
| `@param`、`@return` | 参数约束、返回值含义和可空性。`void` 省略 `@return` |
| `@throws` | 抛出该异常的条件 |
| `@see`、`{@link ...}` | 相关类型、方法或文档 |
| `@since`、`@deprecated` | 引入版本、弃用理由及替代方案。弃用时同时标注 `@Deprecated` |
| `@apiNote`、`@implSpec`、`@implNote` | 用法、实现约束及实现细节。须注册自定义标签 |

用 `javadoc -d docs UserRepository.java` 或构建工具生成文档。

### 面向对象

#### 类、对象、构造器与初始化

各对象有自己的实例字段，静态成员属于类。类体可声明成员类型。`this.field` 访问本对象字段，`super.field`、`super.method()` 访问父类成员。

构造器与类同名，无返回类型，不被继承。`new` 调用构造器并返回对象引用。

- 普通类未写构造器才有默认构造器。`this(...)` 委托本类，`super(...)` 委托父类。除 `Object` 外，两者都省略时会调用 `super()`，它须可访问。
- JDK 21 要求显式构造器调用是首条语句。Java 25 起可先校验、计算参数，或在限制下给本类无初始化器的实例字段赋值。
- 首次创建实例、调用类声明的静态方法、读写其非常量静态字段，都会触发该类初始化。先处理本类静态常量，再初始化父类及声明默认方法的父接口，最后按源码顺序运行其余静态初始化。读取编译期常量或取得类字面量不会触发初始化。
- 实例字段先取默认值。JDK 21 沿继承链从父到子逐层执行，每层按源码顺序运行字段初始化器和实例块，再执行构造器余下语句。`this(...)` 不会重复执行本层初始化器。父构造器若调用子类重写的方法，子类字段可能仍是默认值。可用 `return;` 提前结束。

#### 包、`import` 与访问控制

`package` 声明顶级类型所属的包。子包独立，具名包无法引用默认包类型。常规 `javac` 工程每个源文件最多有一个公开顶级类型，文件名须与它同名。同包测试可访问包级 API。

`import` 允许用简单名称引用其他包的类型，`import static` 允许用简单名称引用静态成员。普通编译单元隐式导入 `java.lang.*`。`包名.*` 只查该包，歧义可写全名。Java 25 支持 `import module java.base;`。

| 修饰符 | 顶级类型 | 成员或构造器 |
| --- | --- | --- |
| `public` | 可用 | 所属类型须可访问。跨命名模块还须能读取目标模块，且包已向访问方导出 |
| `protected` | 不可用 | 同包或跨包子类可访问。跨包访问实例成员时，接收者类型须为该子类或其子类型 |
| 省略 | 同包可访问 | 同包可访问 |
| `private` | 不可用 | 仅声明所在的顶级类型及其嵌套类型可访问 |

导入只影响名称解析，访问仍受修饰符、模块和类加载器约束。跨包子类可用 `super(...)` 调 `protected` 构造器，不能直接 `new Parent(...)`。匿名子类另有规则。

#### 封装、继承与多态

`private` 隐藏字段，公开方法在修改前做校验。继承表达“是一种”（is-a），组合表达“拥有”（has-a）。类单继承，可实现多个接口，`private` 成员不被继承。

| 同名场景 | 选择方式 |
| --- | --- |
| 重载 | 编译器按实参和[重载规则](#方法)选择签名 |
| 重写 | 编译期确定可调用的声明，运行时按实际类型选实现 |
| 字段或静态方法隐藏 | 按接收者的编译期类型或类型名选择 |

用 `@Override` 检查重写。重写可收窄返回类型和受检异常、放宽权限。构造器和 `private` 方法不能重写，`final` 方法不能重写或隐藏。

子类引用赋给父类型变量叫向上转型。向下转型可能抛出 `ClassCastException`，静态类型不可能兼容时编译失败。

Java 16 起，`instanceof` 类型模式可在匹配成功的作用域中绑定变量，如 `animal instanceof Dog dog`。`null` 不匹配。若静态类型已保证泛型实参，目标类型可以带具体实参，如从 `List<Integer>` 检查是否为 `ArrayList<Integer>`。

#### 抽象类、接口与 Lambda

| 比较项 | 抽象类 | 接口 |
| --- | --- | --- |
| 用途 | 共享状态、构造和实现 | 定义行为，可扩展多个接口 |
| 字段与构造器 | 可有实例字段和构造器 | 字段隐式为 `public static final`，须初始化 |
| 方法 | 可有抽象、实例和静态方法 | 抽象、`default`、`static` 方法默认公开，Java 9 起可有私有方法 |
| 实例 | 具体子类 | 实现类、匿名类，函数式接口还可用 Lambda 或方法引用 |

具体类须补齐抽象方法。默认方法优先取类实现，其次取更具体的接口实现。冲突时须重写，可用 `直接父接口.super.方法()` 指定实现。

函数式接口只有一个抽象方法契约，不能为 `sealed`。与 `Object` 公开实例方法同签名的不计数。可用 `@FunctionalInterface` 校验。

Lambda 的参数和返回类型由目标函数式接口决定。`Runnable` 表示无参、无返回值的任务，`Function<T, R>` 把输入映射为结果，`Predicate<T>` 判断条件，`Consumer<T>` 接收输入并执行操作。[集合与 Stream](#集合与-stream)

| 方法引用 | 参数来源 |
| --- | --- |
| `this::handle`、`obj::handle`、`super::handle` | 接收者已绑定，参数传给方法 |
| `Integer::valueOf` | 参数传给静态方法 |
| `String::length` | 首个参数是接收者 |
| `ArrayList::new`、`String[]::new` | 构造参数或数组长度 |

`obj::handle` 创建时即对 `obj` 求值，为空就抛异常。`x -> obj.handle(x)` 执行时才访问 `obj`。Lambda 沿用外围的 `this`，匿名类有自己的 `this`。

#### 嵌套类型、局部类型与匿名类

| 类型 | 使用方式 |
| --- | --- |
| 非静态成员类 `Inner` | `outer.new Inner()` 创建实例，`Outer.this` 指向外部实例 |
| 静态成员类 `Nested` | `new Outer.Nested()` |
| 成员接口、枚举、注解接口、记录 | 隐式为 `static`，用 `Outer.Type` 引用 |
| 普通局部类 | 作用域内可用 `new Local()` |
| 局部普通接口、枚举、记录 | 隐式为 `static`，不能捕获局部变量。注解接口只可声明在顶级或类型体内 |
| 匿名类 | `new Runnable() { ... }` |

局部类和匿名类能访问作用域中的外部实例，捕获局部变量须遵守[final 规则](#常量事实不可变与-final)。

#### 关键字修饰符

| 修饰符 | 用途 |
| --- | --- |
| `static` | 成员属于类型 |
| `abstract`、`final` | 前者留待具体类实现，后者限制继承或重写 |
| `sealed`、`permits` | 限定直接子类型，见[密封类型与模式匹配](#密封类型与模式匹配) |
| `volatile`、`synchronized` | 分别保证字段更新可见、同锁的方法或同步块互斥 |
| `transient` | 默认序列化跳过该字段 |
| `native` | 由 JNI 等机制实现方法 |

修饰符不可重复。字段不能兼有 `final` 和 `volatile`。`abstract` 方法与 `private`、`static`、`final`、`native`、`synchronized`、`strictfp` 互斥。Java 17 起始终采用严格浮点语义。

#### 枚举

- `enum` 声明一组固定的命名实例，常量可用 `==` 比较。`values()` 按声明顺序返回全部常量，`valueOf` 按名称精确匹配，找不到时抛出 `IllegalArgumentException`。
- 枚举继承 `Enum<本枚举>`，可实现接口，也可有字段、私有构造器和泛型方法。各常量可向构造器传参，也可在自己的类体中重写方法。`getDeclaringClass()` 返回枚举类型。
- `ordinal()` 取声明位置，`name()` 取名称，`toString()` 可供展示。持久化宜用稳定业务码。`EnumSet` 用于保存一组枚举常量，`EnumMap` 以枚举为键。

#### 记录 record

记录（Java 16 起）用一组固定组件表示数据。组件写在记录名后的圆括号中，如 `record Point(int x, int y) {}`。每个组件都有私有 `final` 字段和同名访问器。编译器提供规范构造器、`equals`、`hashCode` 和 `toString`。记录隐式为 `final`，可实现接口、声明泛型和静态成员。

紧凑构造器省略形参列表，可在构造器体内校验或调整组件参数。构造器体正常结束时，编译器将参数写入对应字段。其他构造器须通过 `this(...)` 委托到规范构造器。

记录的不可变性限于组件字段本身。列表组件可用 [List.copyOf](#常量事实不可变与-final) 固定结构。数组等可变组件可在构造器和访问器中进行防御性复制。数组组件默认按引用比较，改按内容比较要同时调整 `equals` 和 `hashCode`。

#### 密封类型与模式匹配

Java 17 起，`sealed` 用 `permits` 列出直接子类型。都在同一源文件时可省略 `permits`。子类型须在同一命名模块，未命名模块中须同包。

直接子类型须为 `final`、`sealed` 或 `non-sealed`，记录和枚举可隐式满足。`non-sealed` 允许该分支自由继承。

Java 21 的记录模式通过访问器读取组件，可直接绑定变量，也可嵌套匹配，如 `obj instanceof Point(int x, int y)`。

模式 `switch` 按顺序匹配分支，`when` 可为模式增加条件。具体模式或带条件的模式须排在覆盖它们的分支前。对于密封类型，覆盖所有可能子类型即可省略 `default`。`case null` 处理空引用，缺少该分支时，传入 `null` 会抛出 `NullPointerException`。

### 异常处理：`try-catch-finally`、`throw`、`throws`

`throw` 抛出异常。`Error`、`RuntimeException` 及子类是非受检异常，其余 `Throwable` 须捕获或用 `throws` 声明。自定义受检异常可继承 `Exception`，非受检异常可继承 `RuntimeException`。

- 静态初始化器不能传播受检异常。具名类的实例初始化器若传播受检异常，须显式声明构造器，且每个构造器的 `throws` 都要覆盖它。
- `catch` 从具体到一般排列。`catch (IOException | SQLException e)` 共用处理逻辑，候选类型不能有继承关系。转为领域异常时用 `cause` 保留原异常。
- `finally` 通常在返回或传播异常前执行。其中的 `return` 或 `throw` 会覆盖先前结果。JVM 直接终止时可能跳过它。

| 异常 | 检查什么 |
| --- | --- |
| `NullPointerException` | 空引用访问成员或数组、对 `null` 拆箱 |
| `ArrayIndexOutOfBoundsException` | 下标是否在 0 到数组长度减 1 之间 |
| `ClassCastException` | 实际类型是否与目标兼容 |
| `NumberFormatException` | 输入是否符合数值格式 |
| `IllegalArgumentException` / `IllegalStateException` | 参数是否合法 / 当前状态是否允许操作 |
| `UnsupportedOperationException` | 对象是否支持此操作，如只读列表增删 |
| `ArithmeticException` | 整数除零或计算违反精度约束 |

#### 资源关闭 try-with-resources

`try` 的圆括号中可声明实现 `AutoCloseable` 的资源。退出代码块时按声明的逆序关闭资源，即使中途返回或抛出异常也会关闭。后续资源打开失败时，先前已打开的资源同样会关闭。

若代码块与关闭操作都抛出异常，代码块的异常向外传播，关闭异常保存在其中，可通过 `getSuppressed()` 查看。Java 9 起，已有的 `final` 或 effectively final 资源变量可直接写成 `try (resource) { ... }`。常见用途包括关闭[文件流](#时间文本与-io)和 [JDBC 资源](#jdbc-与数据库访问演进)。

### 常用 API 与进阶主题

#### 泛型

泛型用类型形参描述多个类型共用的声明，编译器据此检查实参、返回值和赋值是否兼容。`E`、`T`、`K`、`V` 通常代表元素、类型、键和值。

##### 类型形参、边界与推断

类、接口和记录的类型形参写在类型名之后，如 `class Box<T>`。方法和构造器也可声明独立的类型形参，分别写在返回类型或构造器名之前。记录的规范构造器不能自带类型形参。

多个上界须把类放首位，如 `<T extends Number & Comparable<T>>`。类型实参可用 `Integer`、`int[]` 等引用类型或 `?`。枚举、注解接口、匿名类和 `Throwable` 的子类不能声明类型形参。

`<>` 根据目标类型和构造器实参推断。`var names = new ArrayList<>()` 因缺少线索得到 `ArrayList<Object>`。

##### 不变性、通配符与 PECS

泛型实参具有不变性。即使 `Integer` 是 `Number` 的子类型，`List<Integer>` 也不能赋给 `List<Number>`。按 PECS 原则，提供元素的参数用上界 `? extends T`，接收元素的参数用下界 `? super T`。多个参数或返回值需要共享类型约束时，使用同一个命名形参。

| 参数类型 | 读取 | 可写入 |
| --- | --- | --- |
| `List<T>` | `T` | 兼容 `T` 的值 |
| `List<?>` | `Object` | 仅 `null` |
| `List<? extends Number>` | `Number` | 仅 `null` |
| `List<? super Integer>` | `Object` | `Integer` 或 `null` |

列表可拒绝 `null`，能否修改见[集合与 Stream](#集合与-stream)。每个 `?` 可指不同类型。交换 `List<?>` 内的元素，可用接收 `List<T>` 的方法捕获类型。

##### 类型擦除与常见限制

参数化类型擦除为对应的原始类型，类型变量取最左上界，无界 `T` 擦除为 `Object`。编译器按需插入强制转换，并在重写涉及的签名经擦除后不一致时生成桥接方法，确保调用仍能到达重写的实现。

- `m(List<String>)` 与 `m(List<Integer>)` 擦除后同签名，无法重载。`new T()`、`T.class`、`List<String>.class` 也不合法。
- 无界通配符保留了运行时可检查的类型。`instanceof List<?>` 可以检查对象是否为列表，`new List<?>[10]` 可以创建列表数组。
- 原始类型、未经检查的强制转换和泛型可变参数可能造成堆污染，使变量引用与声明的泛型类型不符的对象。读取元素时可能因编译器插入的转换而抛出 `ClassCastException`。[反射](#反射reflection)能读取声明中的泛型信息，通常无法还原实例的类型实参。

#### 集合与 Stream

| 需求 | 实现与用法 |
| --- | --- |
| 按下标访问，允许重复 | 用 `ArrayList`，用 `new ArrayList<>(source)` 建可修改副本 |
| 去重 | `HashSet` 不保证顺序，`LinkedHashSet` 保留插入顺序。`add` 返回是否新增 |
| 按键查值 | 用 `HashMap` 或 `LinkedHashMap`，按键排序用 `TreeMap`。`put` 替换同键旧值，`entrySet()` 遍历键值对 |
| 队列或栈 | `ArrayDeque` 拒绝 `null`。队列用 `offer`、`poll`、`peek`，栈用 `push`、`pop` |
| 修改列表 | `Arrays.asList` 与数组共享元素，大小固定。`Collections.unmodifiableList` 返回只读视图。`List.of` 和 `List.copyOf` 生成不可修改列表，拒绝 `null` |

哈希键须遵守[相等性约定](#基本类型与引用类型)。`TreeSet` 和 `TreeMap` 以排序的比较结果为准，结果为 0 的元素或键视为相同。比较须满足传递性，通常与 `equals` 一致。

Stream 按流水线处理元素。`filter` 保留满足条件的元素，`map` 转换元素，`distinct` 按相等性去重。这些中间操作由终结操作触发，一条流只能消费一次。`peek` 可能被优化掉。避免在流操作中修改数据源或让并行流写共享容器。并行归约须满足结合律。

`Stream.toList()`（Java 16+）保留已有顺序，结果不可修改。`Collectors.toList()` 也不保证可修改。要修改则用 `toCollection(ArrayList::new)`。`toMap` 遇重复键默认抛异常，可传合并函数。每键多项可用 `groupingBy`。

#### 时间、文本与 I/O

`LocalDate` 表示日期，`LocalDateTime` 表示无时区的本地日期时间，`Instant` 表示时间线上的时刻。将时刻转为本地日期须指定时区，可写作 `instant.atZone(zoneId).toLocalDate()`。

跨夏令时，`ZonedDateTime.plusDays(1)` 按日历加一天，`Duration.ofHours(24)` 是固定时长。测试用 `Clock.fixed(...)` 固定时间。

`Path` 表示路径。二进制用字节流，文本用 `Reader` 或 `Writer`，并指定编码，如 `StandardCharsets.UTF_8`。小文件用 `Files.readString`，大文件用 `Files.newBufferedReader` 或 `Files.lines` 逐行读，用 [try-with-resources](#资源关闭-try-with-resources) 关闭。

#### 多线程与共享状态

| 需求 | API 或规则 |
| --- | --- |
| 提交任务 | `Runnable` 无返回值，`Callable<V>` 可返回值或抛受检异常。`ExecutorService.submit` 返回 `Future` |
| 关闭执行器 | `shutdown()` 拒收新任务，`awaitTermination` 等待终止。JDK 21 可用 try-with-resources 等任务结束 |
| 取消任务 | 成功取消的排队任务不再启动。任务已启动时，`Future.cancel(false)` 允许继续执行，`cancel(true)` 尝试中断，任务须配合退出。捕获 `InterruptedException` 却无法上抛时，通常应恢复本线程的中断标记。 |
| 可见性 | 同一 `volatile` 字段的写先行发生于（happens-before）后续读，同一监视器的解锁亦先行于后续加锁。`Future.get()` 返回后可见任务中的修改 |
| 原子性 | `volatile` 不保证读、改、写整体原子，多个线程执行 `count++` 可能丢失更新。单变量计数可用 `AtomicInteger.incrementAndGet()`。需原子执行的检查和更新可用同一把锁保护 |
| 定时执行 | 进程内用 `ScheduledExecutorService`。日历调度和跨实例协调见[定时任务](#定时任务) |

JDK 21 用 `Executors.newVirtualThreadPerTaskExecutor()` 为每个任务建虚拟线程，适合阻塞 I/O。[连接池](#jdbc-事务与连接池)或 `Semaphore` 可限并发。CPU 密集任务受核数限制。

JDK 21 在 `synchronized` 内阻塞会占用载体线程。JDK 24 的 JEP 491 解除了多数此类限制。

### 注解、反射

注解为程序元素附加元数据。反射允许运行中的程序检查类型和成员、读取运行期注解，并构造对象或调用方法。这些机制可用于[Spring 核心容器](#spring-framework-核心容器)的组件注册和依赖注入。

#### 注解（Annotation）

注解用于编译检查、代码生成和运行期配置。用 `@interface` 声明，元素无参，可用 `default` 指定默认值，类型限于基本类型、`String`、`Class`、枚举、注解或它们的一维数组。只为名为 `value` 的元素赋值时，可省略元素名。

| 元注解 | 要点 |
| --- | --- |
| `@Target` | 限定标注位置，如类型、字段、方法或参数。Java 21 省略时适用于所有声明，含类型形参（Java 8 除外）。若要标注泛型实参的类型使用位置，须指定 `TYPE_USE`。 |
| `@Retention` | `SOURCE` 只留在源码。`CLASS`（默认）通常写入 class 文件。`RUNTIME` 还支持反射。局部变量和 Lambda 形参的声明注解不写入 class 文件 |
| `@Inherited` | `getAnnotation` 可查父类上带此标记的注解。`getDeclaredAnnotation` 只查本类 |
| `@Repeatable` / `@Documented` | 分别允许重复标注、纳入 API 文档 |

#### 反射（Reflection）

| 需求 | API 与边界 |
| --- | --- |
| 获取类型 | 类字面量 `.class` 表示指定类型，`getClass()` 返回对象的实际类型，`Class.forName(name)` 按名查找且默认初始化。要跳过初始化，可向重载传 `false` 或用 `loader.loadClass(name)`。基本类型与 `void` 也有类字面量 |
| 判断类型 | `type.isInstance(value)` 检查实例类型。`target.isAssignableFrom(source)` 判断两类型相同或源类型可拓宽为目标引用类型 |
| 查找成员 | `getFields()`、`getMethods()` 含继承的公开成员，`getConstructors()` 查本类公开构造器。`getDeclaredField`、`getDeclaredMethod` 和 `getDeclaredConstructor` 查本类声明，重载须匹配形参类型 |
| 调用或取值 | `Constructor.newInstance` 构造对象，`Field.get` / `set` 读写字段，`Method.invoke` 调用方法。静态成员目标可传 `null`，基本类型结果装箱，`void` 返回 `null` |
| 泛型、数组与代理 | `getGenericType`、`getGenericSuperclass` 配合 `ParameterizedType` 读泛型声明。`Array.newInstance` 建数组，`Proxy.newProxyInstance` 配合 `InvocationHandler` 创建接口代理 |

二进制名（如 `Outer$Inner`）和定义类的加载器决定运行时类型。加 `-parameters` 保留方法形参名。

`trySetAccessible()` 尝试放宽访问检查。`exports` 公开 API，`opens` 或 `--add-opens` 开放深度反射。

类、方法或字段缺失时分别抛 `ClassNotFoundException`、`NoSuchMethodException`、`NoSuchFieldException`。无权调用抛 `IllegalAccessException`。目标异常由 `InvocationTargetException` 包装，用 `getCause()` 取出。

`MethodHandles.lookup()` 按调用方权限查找带类型的方法或字段访问句柄。

## 后端工程与数据中间件

### 构建与依赖管理

#### Maven 项目与依赖

`pom.xml` 用 `groupId:artifactId:version` 标识项目，声明依赖、插件和模块。`packaging` 决定制品类型和默认绑定的插件目标，常用 `jar`、`war`、`pom`。

`parent` 指定父 POM，`modules` 列出参与构建的模块。模块互相调用须声明依赖。`build/plugins` 声明插件，`pluginManagement` 提供默认版本和配置。插件目标可由生命周期默认绑定、`executions` 或命令行触发。[示例 pom.xml](./pom.xml)

| 目录 | 内容 |
| --- | --- |
| `src/main/java` | 业务源码 |
| `src/main/resources` | 应用配置和资源文件 |
| `src/test/` | 测试源码和资源 |
| `target/` | 编译、测试和打包的产物 |

POM 用 `${属性名}` 引用属性，资源文件替换占位符需开启资源过滤（filtering）。`maven.compiler.release` 指定 [javac 的目标版本](#环境配置与运行)。

| Scope | 主代码编译 | 测试 | 主程序运行 | 示例 |
| --- | --- | --- | --- | --- |
| `compile` | ✓ | ✓ | ✓ | 默认，通用库 |
| `provided` | ✓ | ✓ | 由环境提供 | 容器的 Servlet API |
| `runtime` | — | ✓ | ✓ | JDBC 驱动 |
| `test` | — | ✓ | — | JUnit |
| `system` | ✓ | ✓ | 由环境提供 | 本机 `systemPath` |
| `import` | — | — | — | 导入 BOM |

`dependencies` 引入库，`dependencyManagement` 统一管理版本。用 `type=pom` 和 `scope=import` 导入 BOM 后，仍需声明要用的库。同层 BOM 为同一依赖指定不同版本时，先导入的优先，也可显式覆盖。附加制品用 `type` 和 `classifier` 指定，例如 `test-jar` 通常对应 `tests`。

`provided`、`test` 依赖不传给下游。`optional` 由下游自行引入，`exclusions` 只排除当前路径上的依赖。未统一管理版本时，优先选路径最短的依赖，路径同长时选先声明的。用 `mvn dependency:tree -Dverbose` 查看结果。报 `NoSuchMethodError` 时，查运行时加载了哪个同名类。

#### Maven 仓库与发布

用户设置（默认 `~/.m2/settings.xml`）优先于全局设置。`-s` 指定用户文件，`-gs` 指定全局文件。在本目录运行 `mvn -s settings.xml help:effective-settings` 可查看 Maven 3.x 合并后的配置。[示例 settings.xml](./settings.xml)

| 配置 | 作用 |
| --- | --- |
| `repositories` / `pluginRepositories` | 依赖与插件下载源，中央仓库 ID 为 `central` |
| `mirrors` / `mirrorOf` | Maven 按仓库 ID 匹配镜像，每个仓库选一个。`central` 匹配中央仓，`*` 匹配所有仓，`*,!repoId` 排除指定仓。 |
| `servers` / `proxies` | 凭证按实际访问的目标 ID 匹配，可用 `${env.变量}` 注入。代理有独立 ID |
| `distributionManagement` | 远程发布目标，快照优先用 `snapshotRepository`，其余用 `repository` |

下载失败先查本地仓，再查企业镜像能否访问上游。快照可更新，release 发布后应保持不变。`-U` 会检查快照更新，并重试此前未找到的 release。

#### Maven 生命周期与命令速查

`clean`、`default` 和 `site` 是三套独立的生命周期。指定阶段（phase）时，同一生命周期内的前置阶段会依次执行。具体操作由绑定在阶段上的插件目标（goal）完成。

`mvnw` 和 `mvnw.cmd` 按 `.mvn/wrapper/maven-wrapper.properties` 的 `distributionUrl` 选择 Maven 版本。运行 Maven 的 JDK 由环境决定，构建用的 JDK 可用 Toolchains 指定。

| 命令 | 用途 |
| --- | --- |
| `mvn -v` | 查 Maven 与运行它的 JDK |
| `mvn compile` / `mvn test` | 编译主代码 / 编译测试并跑单测 |
| `mvn package` / `mvn clean verify` | 打包 / 清理后验证，Failsafe 通常绑定 `integration-test`、`verify` |
| `mvn install` / `mvn deploy` | 安装到本地仓 / 发布到远程仓 |
| `mvn -pl app -am verify` | 验证 `app` 和上游模块，`-amd` 选下游，`-N` 禁止递归 |
| `mvn help:effective-pom -Dverbose` / `mvn help:active-profiles` | 查看 POM 合并结果及配置来源 / 列出已激活的构建 profile |

- `-Pdev` 激活 Maven profile，Spring 运行 profile 独立。Maven 3.9+ 支持 `MAVEN_ARGS`，`.mvn/maven.config` 自该版本起每行写一个参数。`MAVEN_OPTS`、`.mvn/jvm.config` 配运行 Maven 的 JVM。
- 多模块构建由 reactor 按依赖、插件和扩展关系排序，无先后约束时按 `modules` 顺序。单独构建下游模块时，可先对上游执行 `install`，或用 `-pl app -am` 一起构建。
- `-DskipTests` 跳过 Surefire 测试，Failsafe 3.6.0 起用 `-DskipITs` 跳过集成测试。`-Dmaven.test.skip=true` 也跳过测试编译。
- 本地与 CI 统一 Wrapper、JDK、构建阶段和 profile。固定依赖、插件版本及 `project.build.outputTimestamp` 有助于复现构建。Maven 3 可用 `${revision}` 统一版本，发布时按需用 Flatten Maven Plugin。
- IDEA 同步项目模型与依赖。HotSwap 通常替换方法体，修改签名、字段、Bean 或配置通常要重启。

#### Gradle 命令速查

`settings.gradle(.kts)` 声明项目，`build.gradle(.kts)` 声明插件和依赖。用 `./gradlew`（Windows 用 `gradlew.bat`）按项目指定的 Gradle 版本构建。

使用 `java-library` 时，`api` 依赖也对下游编译可见，`implementation` 供本项目编译和运行，`runtimeOnly` 仅在运行时需要。用 `implementation(platform("组:制品:版本"))` 导入 BOM 后，再声明所需的库。

| 命令 | 用途 |
| --- | --- |
| `./gradlew classes` / `./gradlew test` | 编译并处理主资源 / 跑测试 |
| `./gradlew build` | 构建并检查，JAR 通常在 `build/libs/` |
| `./gradlew dependencies --configuration runtimeClasspath` | 查运行时依赖，子项目用 `:app:dependencies` |
| `./gradlew dependencyInsight --dependency mysql-connector-j --configuration runtimeClasspath` | 查版本选择和来源 |

### JDBC 与数据库访问演进

JDBC 通过驱动访问数据库。MySQL 驱动 `com.mysql:mysql-connector-j` 可由 BOM 管理版本。用 Maven 的 `runtime` 或 Gradle 的 `runtimeOnly` 引入后，Java 会通过服务发现机制加载驱动。

| 对象 | 用法 |
| --- | --- |
| `DriverManager` / `DataSource` | 取连接，后者可由连接池实现 |
| `Connection` | 表示数据库会话，管理提交、回滚和隔离 |
| `PreparedStatement` | `?` 绑定值，序号从 1 开始。动态表名、列名和排序方向从白名单选。驱动可在客户端模拟或服务器预编译 |
| `ResultSet` | `next()` 前进到下一行，读 `getLong` 等基本类型后用 `wasNull()` 区分 SQL `NULL` |
| `SQLException` | 查 SQLState、厂商错误码和异常链 |

查询时，先从连接创建 `PreparedStatement`，用 `setXxx(序号, 值)` 绑定参数，再用 `executeQuery()` 取得结果集。`ResultSet.next()` 返回 `false` 表示没有下一行。用 [try-with-resources](#资源关闭-try-with-resources) 按结果集、语句、连接的顺序关闭资源。

#### JDBC 事务与连接池

ACID 指原子性、一致性、隔离性和持久性。新连接默认自动提交。对 `SELECT` 而言，关闭结果集才算语句执行完毕。

多条 SQL 要一起提交，应在同一连接上先调用 `setAutoCommit(false)`，成功时 `commit()`，失败时显式 `rollback()`。事务中途切换自动提交模式会提交当前事务。直接关闭连接如何处理未完成的事务，取决于驱动。

开始事务前用 `setTransactionIsolation` 设置隔离级别。下表列出 JDBC 的最低保证，数据库可提供更强的隔离。

| `Connection.TRANSACTION_*` 级别 | 最低保证 |
| --- | --- |
| `READ_UNCOMMITTED` | 可脏读（读到未提交值）、不可重复读（其他事务提交后，同一行两次读值不同）及幻读（同一条件两次匹配集合不同） |
| `READ_COMMITTED` | 防脏读 |
| `REPEATABLE_READ` | 再防不可重复读 |
| `SERIALIZABLE` | 再防幻读 |

InnoDB 默认为可重复读。在此级别，同一事务内的普通一致性读复用首次一致性读的快照，也能看到自己写入的数据。锁定读和更新按当前状态执行，锁范围取决于条件与索引。

- 用 `executeUpdate()` 返回的影响行数判断是否更新了目标行。批量操作用 `addBatch()` 和 `executeBatch()`。`SUCCESS_NO_INFO` 表示成功但行数未知。收到 `BatchUpdateException` 时，部分语句可能已成功，驱动也可能继续执行。要保证整批原子性，应放在同一事务中，失败时回滚。
- 对池化连接调用 `close()` 会将它归还连接池。连接、语句和结果集宜在同一线程内使用。长事务会占用连接，多实例上限可按 `实例数 × maximumPoolSize` 估算。HikariCP 的 `connectionTimeout` 只限定借连接的等待时间，查询和事务超时另行配置。维护参数有 `minimumIdle`、`idleTimeout`、`maxLifetime` 和 `keepaliveTime`。
- [Spring 事务](#spring-事务与回滚)负责划定提交与回滚的应用边界。同一 `DataSource` 的 `JdbcTemplate` 与 MyBatis-Spring 复用事务连接。手写 JDBC 用 `DataSourceUtils.getConnection` / `releaseConnection`，直接向原始池取连接会另借一条。

Spring JDBC（`JdbcTemplate`、`JdbcClient`）管理资源、绑定参数并转换异常。[MyBatis](#mybatis-访问数据库)映射 SQL 与对象，[MyBatis-Plus](#mybatis-plus-与-mybatis-的区别)扩展通用 CRUD。JPA / Hibernate 管理实体与关联，需核对 SQL 和查询次数。[Spring Boot](#spring-boot-整合与启动)按依赖和条件配置装配组件。

### Spring Boot 学习顺序

启动类创建应用上下文。使用 Spring MVC 和 MyBatis 的 Web 应用通常按以下顺序处理数据库请求。

```text
HTTP → Servlet 容器 / Filter → DispatcherServlet / Interceptor
     → Controller（绑定、校验）→ Service（业务、事务）
     → Mapper → JDBC / DataSource → 数据库 → 返回值处理 → HTTP 响应
```

#### Spring Boot 整合与启动

`SpringApplication.run` 准备环境并创建应用上下文。启动类上的 `@SpringBootApplication` 声明配置类、启用自动配置，并从当前包扫描组件。Servlet MVC 应用通常会装配 Tomcat 和 `DispatcherServlet`。上下文刷新后，`ApplicationRunner` 接收解析后的命令行参数，`CommandLineRunner` 接收原始参数。

- **运行环境与依赖。** Spring Boot 3.x 和 4.x 的最低 Java 版本为 17。Servlet MVC 应用在 Boot 3.x 常用 `spring-boot-starter-web`，4.x 用 `spring-boot-starter-webmvc`，旧名称自 4.0 起弃用。需要参数校验时引入 `spring-boot-starter-validation`，使用 MyBatis 时引入对应的 Starter 和数据库驱动。[构建与依赖管理](#构建与依赖管理) · [MyBatis 与驱动配置](#mybatis-访问数据库)
- **自动配置的生效条件。** `@ConditionalOnClass` 检查类是否存在，`@ConditionalOnProperty` 检查配置项，`@ConditionalOnMissingBean` 检查是否缺少指定 Bean。用 `--debug` 或 Actuator 的 `conditions` 查看条件匹配结果。实体、Mapper 和配置对象各有扫描规则。
- **配置绑定与优先级。** 单个值用 `@Value` 注入。一组配置用 `@ConfigurationProperties` 绑定，再用 `@ConfigurationPropertiesScan` 或 `@EnableConfigurationProperties` 注册。常见来源从低到高依次为包内通用配置、包内环境专用配置（profile）、包外通用配置、包外环境专用配置、环境变量、JVM 属性和命令行参数。同一位置的 `.properties` 优先于 YAML。Actuator 的 `env` 可查值的来源，`configprops` 可查绑定结果。
- **打包与运行。** 普通 JAR 从外部 classpath 加载依赖。Boot 可执行 JAR 将应用类和依赖分别放入 `BOOT-INF/classes/`、`BOOT-INF/lib/`，可用 `java -jar` 启动。Maven 用 `repackage` 打包，仅导入 BOM 时还需配置插件执行。Gradle 用 `bootJar`。同时发布两种 JAR 时用 `classifier` 区分。部署 WAR 前先核对容器版本。
- Flyway 或 Liquibase 管理数据库迁移，Docker Compose 启动本地依赖，测试可用 Testcontainers 配合 `@ServiceConnection`。生产环境将配置放在包外，限制 Actuator 访问，设置健康探针、优雅停机和日志脱敏。使用 AOT 或 Native Image 时还要检查反射和代理兼容性。[排障](#后端排障速查)

#### Spring Boot 项目目录结构

##### Maven 基础布局与启动类

Maven 从项目根目录的 `pom.xml` 读取依赖与构建配置，默认从 `src/main/java/` 编译 Java 源码。Spring Boot 应用通常把标注 `@SpringBootApplication` 的启动类放在应用根包，在 `main` 方法中调用 `SpringApplication.run`。默认组件扫描覆盖启动类所在包及其子包。

```text
项目根目录/
├── pom.xml
└── src/
    ├── main/
    │   ├── java/        # 启动类和应用源码
    │   └── resources/   # 随应用打包的配置和其他资源
    └── test/
        ├── java/        # 测试类，包名通常与被测类对应
        └── resources/   # 测试专用配置和数据
```

- **应用配置。** 自定义配置写入 `src/main/resources/` 或其 `config/` 子目录下的 `application.properties` 或 `application.yaml`。部署时，工作目录下的 `./config/application.properties` 可覆盖包内同名配置项。自定义启动横幅放在 `src/main/resources/banner.txt`。资源和测试目录按实际内容创建。
- **SQL 映射。** Mapper 接口放在 Java 源码目录。使用 XML 时，映射文件可集中在 `src/main/resources/mapper/`。原生 MyBatis Starter 可通过 `mybatis.mapper-locations=classpath:/mapper/*.xml` 指定位置。MyBatis-Plus 的默认路径为 `classpath*:/mapper/**/*.xml`，可通过 `mybatis-plus.mapper-locations` 调整。

应用根包下面的包名和层数由项目决定。常见做法是按技术职责分包，或按业务功能分包。

##### 方案一：按技术层分包（package by layer）

按技术层分包把职责相同的类放在一起，适合业务较少的 CRUD 服务。典型调用顺序是 Controller → Service → Mapper。各包随功能建立。

```text
应用根包/
├── Application.java    # 启动类
├── controller/         # HTTP 路由、参数绑定和响应
├── service/            # 业务规则和事务边界
├── mapper/             # MyBatis 数据访问接口
├── entity/             # 与数据库记录对应的实体
└── config/             # 声明 Bean、定制 MVC 等 Java 配置
```

**按需添加的包**

| 包 | 何时添加 | 作用 |
| --- | --- | --- |
| `aspect/` | 多个方法需要统一记录日志、统计耗时时 | 集中放置由 Spring 管理的 `@Aspect` 切面。切点选定方法，`@Before` 在调用前执行，`@Around` 可在 `proceed()` 前后计时，并将原方法的结果返回给调用方。 |
| `handler/` | 需要统一处理异常，或需要在写库时自动填充字段时 | 集中放置框架回调。Spring MVC 选用匹配的 `@ExceptionHandler` 将异常转为 HTTP 响应。MyBatis-Plus 调用 `MetaObjectHandler` 的插入或更新回调，为声明了填充策略的字段赋值。 |
| `common/` | 多处共享同一种类型时 | 存放共用类型，如 Controller 和异常处理器共用的响应体 `Result`。 |
| `util/` | 需要复用某项通用操作时 | 存放工具类。例如 `RedisUtil` 将 Redis 的读写细节封装成 `set`、`get` 和 `delete` 方法，写入时还可以指定过期时间。 |
| `service/impl/` | 已拆分业务接口与实现，且实现类需要集中管理时 | 存放业务接口的实现类，调用方通过接口使用业务能力。 |

##### 方案二：按业务功能分包（package by feature）

按业务分包将同一功能的 Controller、Service、实体和数据访问接口放进同一个包，例如 `order/`、`customer/`。这种布局适合多个业务模块独立迭代的项目，一项功能的修改通常集中在对应包内。模块变大时可在包内再分层。测试代码通常沿用相同的包结构。

##### Service 实现与全局异常处理放在哪里

- 业务服务可以直接声明为 `@Service` 类。需要对外定义业务接口时，接口和实现类可同放在 `service/` 中。
- 全局异常处理类标注 `@RestControllerAdvice`，按异常类型定义 `@ExceptionHandler` 方法。类放在组件扫描范围内即可，常用位置有 `handler/` 和 `web/advice/`。

##### Entity、DAO、Mapper 和 Repository 怎么区分

| 名称 | 职责 |
| --- | --- |
| Entity（实体类） | 表示具有标识的对象。MyBatis 能把查询结果映射为普通 Java 对象，JPA 用 `@Entity` 标记持久化实体。 |
| DAO（数据访问对象） | 封装 SQL、JDBC 和映射细节，向调用方提供读写数据的方法。 |
| MyBatis Mapper（数据访问接口） | 把 Java 方法映射到 SQL，把执行结果映射回 Java 类型。Mapper 可以直接承担 DAO 的职责。 |
| Repository（仓储） | 从业务视角定义领域对象的存取操作。在领域驱动设计中，通常以聚合根为存取单位。Spring Data 提供声明式仓储接口。 |

**何时单独定义 Repository。** Mapper 能返回业务所需的完整对象时，Service 可直接调用它。多个用例需要协调多个 Mapper、组装同一个聚合时，Repository 可以集中维护组装规则。

Mapper 也可继承自定义的仓储接口，为继承的方法绑定 SQL，业务层按父接口类型注入 Mapper 代理。使用 Starter 默认扫描时，只给子接口加 `@Mapper`。采用 `@MapperScan` 时，可设置 `annotationClass = Mapper.class` 限定扫描范围。MyBatis-Plus 的 `BaseMapper<T>` 提供通用读写方法，按 `IRepository<T>` 注入时须另有实现该接口的 Bean。

#### Spring Framework 核心容器

##### Bean 的创建、注入与使用

**Bean 是由 Spring 容器管理的 Java 对象。** 容器可以按注册的定义创建 Bean，也可以接收已有实例。

- **控制反转（Inversion of Control，IoC）**　应用把对象的创建、装配和生命周期管理交给容器，由容器协调对象之间的依赖关系。
- **依赖注入（Dependency Injection，DI）**　这是 Spring 实现 IoC 的主要方式。使用方声明需要的依赖，容器找到匹配的 Bean，通过构造器、方法或字段提供给使用方。使用方拿到引用后直接调用方法。

###### 注册与创建

| 实例从哪里来 | 创建方式 |
| --- | --- |
| 类的构造器 | 容器根据 Bean 定义选择构造器，解析参数并创建实例。也可用 `AutowireCapableBeanFactory.createBean` 显式创建并装配新实例，该调用不会自动将它注册为可查找的 Bean |
| 工厂方法 | 容器调用静态工厂方法，或调用已有工厂对象的实例方法，取得返回对象。`@Bean` 和 XML 的 `factory-method` 都支持这种方式 |
| 创建函数 | 编程式注册时传入 `Supplier` 或使用函数式 Bean 注册 API，由回调提供实例 |
| `FactoryBean` | 注册工厂对象，由它的 `getObject()` 提供产品。框架集成也可通过工厂提供接口代理或从外部系统取得的对象 |
| 已有实例 | `registerSingleton` 直接登记已初始化的对象。调用方负责装配和销毁，登记操作本身只保存实例 |

**Bean 定义的注册入口**

- **扫描与声明**　`@ComponentScan` 识别 `@Component` 及其派生注解，包括 `@Service`、`@Repository`、`@Controller` 和自定义组件注解。引入 Jakarta Inject 时也可扫描 `@Named`。配置类通过 `@Bean` 方法声明 Bean，XML 通过 `<bean>` 声明。
- **导入与自动配置**　`@Import` 导入类、选择器或注册器，`@ImportResource` 导入 XML 等定义资源。Spring Boot 自动配置按条件提供定义，`@Conditional` 和 `@Profile` 控制定义何时生效。
- **编程与框架注册**　可用 `AnnotationConfigApplicationContext.register`、`GenericApplicationContext.registerBean` 或注册表的 `registerBeanDefinition` 显式登记。扩展可通过 `ImportBeanDefinitionRegistrar`、`BeanDefinitionRegistryPostProcessor` 或 Spring 7 起的 `BeanRegistrar` 批量注册。MyBatis Mapper、Spring Data Repository 由各自的扫描器或注册器登记代理。

###### 依赖注入

| 依赖交到哪里 | 注入方式 |
| --- | --- |
| 构造器参数 | 必需依赖优先通过构造器声明。只有一个构造器时可省略注解，有多个时可用 `@Autowired` 或 `@Inject` 指定。Lombok 生成的构造器遵循相同规则 |
| 工厂方法参数 | 容器在执行 `@Bean` 方法或 XML 指定的工厂方法前解析参数，可将其他 Bean 作为创建依赖传入 |
| 实例字段 | `@Autowired`、`@Inject` 或 `@Resource` 直接填充字段，发生在构造器执行之后 |
| setter 或普通实例方法 | `@Autowired`、`@Inject` 可标注 setter 或多参数方法。`@Resource` 的方法注入用于单参数属性 setter |
| 容器回调或外部对象 | `ApplicationContextAware`、`BeanFactoryAware` 通过回调取得容器设施。外部实例可交给 `AutowireCapableBeanFactory.autowireBean` 注入依赖。若用 `@Configurable` 自动装配外部实例，须引入 `spring-aspects`，对目标类启用 AspectJ 编织，并通过 `@EnableSpringConfigured` 或对应 XML 启用装配切面。两种方式都只装配已有实例 |

**怎样选择依赖**

- **显式指定**　XML 用 `constructor-arg` 或 `property` 配合 `ref` 引用指定 Bean，也支持按名称、类型或构造器自动装配。Java 配置可通过构造器或 setter 显式传递已取得的依赖。
- **按类型选一个**　`@Autowired`、`@Inject` 按类型匹配，泛型、`@Qualifier` 和 `@Named` 可缩小范围。`@Primary` 标记首选，Spring 6.2 起可用 `@Fallback` 标记后备候选。按 `@Priority` 区分时，数值最小者优先，最高优先级须唯一。
- **按名称选择**　按类型注入时，字段名或形参名也可参与候选匹配。Spring 6.1 起，依赖 Java 形参名匹配须用 `-parameters` 编译。`@Resource` 显式指定名称时按该名称查找，省略时先查字段名或 setter 属性名，默认名称未命中才按类型匹配。
- **可缺省或取全部**　可选依赖用 `Optional<T>`、`@Nullable`，或在字段、方法上用 `@Autowired(required = false)`。允许缺失仍要求单值候选可确定。全部匹配项可注入数组、`List<T>`、`Set<T>` 或以 Bean 名为键的 `Map<String, T>`。数组和列表可用 `@Order` 或 `Ordered` 排序。
- **取配置值**　单个属性用 `@Value` 注入或通过 `Environment` 读取。一组属性用 `@ConfigurationProperties` 绑定，配置对象注册为 Bean 后可按类型注入。

###### 获取与使用

| 使用入口 | 怎么用 |
| --- | --- |
| 直接使用已注入的引用 | 业务代码调用引用上的方法。注入集合可逐个调用，注入映射可按 Bean 名选择。事务、异步和缓存采用代理模式时，调用须经过代理才会触发增强 |
| 按需获取 | 注入 `ObjectFactory<T>`、`ObjectProvider<T>` 或 Jakarta `Provider<T>`，调用 `getObject()` 或 `get()` 时再解析。`ObjectProvider` 还可用 `getIfAvailable()` 容忍缺失、`getIfUnique()` 容忍缺失或歧义，或用 `orderedStream()` 按序遍历 |
| 延迟代理与方法查找 | 注入点上的 `@Lazy` 延迟解析目标。作用域代理在调用时定位当前作用域中的实例。`@Lookup` 或 XML 的 `lookup-method` 使容器通过子类重写方法，每次调用时查找 Bean。使用方须由容器通过构造器创建，且该方法可被重写 |
| 主动查容器 | `BeanFactory` 或 `ApplicationContext` 的 `getBean` 可按名称、类型或两者查找，`getBeanProvider` 返回按需查找入口。`ApplicationContext` 也可按类型或注解批量查找。按普通名称取 `FactoryBean` 得到产品，名称加 `&` 前缀取得工厂本身 |
| 在配置、表达式或框架中使用 | 配置类优先通过 `@Bean` 方法参数引用其他 Bean。开启方法代理的 `@Configuration` 中，直接调用可拦截的 `@Bean` 方法也由容器解析。支持 Bean 引用的 SpEL 可按名访问 Bean，框架也可自动调用已注册的监听器、处理器等回调 Bean |
| 测试替换 | 普通单测通过构造器或 setter 传入替身。Spring Framework 6.2 起，容器测试可用 `@TestBean`、`@MockitoBean` 替换 Bean，或用 `@MockitoSpyBean` 包装原实例 |

**创建时机与实例复用**　应用上下文通常在启动时创建非延迟单例。Bean 定义上的 `@Lazy` 把创建推迟到首次需要该实例时。默认 `singleton` 在同一容器中为每个 Bean 定义共享一个实例。`prototype` 每次向容器获取时创建新实例，单例直接注入它只解析一次。容器交付 prototype 实例后，由使用方负责释放其资源。Web 作用域可按请求、会话、Servlet 应用或 WebSocket 会话复用实例，也可注册自定义 `Scope`。

##### 容器生命周期与代理

`BeanFactory` 提供 Bean 的创建和获取，`ApplicationContext` 在此基础上提供环境信息和事件机制。容器完成依赖注入后执行 `@PostConstruct` 等初始化回调，适用时在销毁前执行 `@PreDestroy`。应用事件可用 `@EventListener` 监听。

`BeanFactoryPostProcessor` 调整 Bean 定义，`BeanPostProcessor` 处理实例，也能创建代理。Spring 表达式语言 SpEL 可计算缓存键或权限条件。

AOP 可在业务方法前后记录日志、统计耗时或管理事务。切点选方法，`@Before`、`@AfterReturning`、`@Around` 等通知决定何时执行。代理只能拦截经过它的调用，类内 `this.xxx()` 和直接 `new` 都会绕过代理。JDK 代理暴露接口，CGLIB 要求类可继承、方法可重写。AspectJ 编译期或加载期织入需另行配置。Boot 3.x 的 AOP Starter 为 `spring-boot-starter-aop`，4.x 为 `spring-boot-starter-aspectj`。

#### Java Web 与 Servlet

Tomcat 监听端口、管理 Servlet 的生命周期，把 HTTP 请求交给 `HttpServlet`。Context Path 是应用路径前缀。部署 WAR 时要选择兼容容器，Boot 2 使用 `javax.servlet`，Boot 3 起使用 `jakarta.servlet`。

Filter 在 Servlet 前后处理编码、日志和 CORS。Spring Security 通过 Filter 链完成认证授权。排查跨域问题时，查看预检 `OPTIONS` 请求和响应头。Listener 监听应用、请求或 Session 的生命周期，`JSESSIONID` Cookie 可让后续请求关联到同一会话。

#### Spring MVC 处理请求

`DispatcherServlet` 通过 `HandlerMapping` 匹配请求与处理方法，再由 `HandlerAdapter` 调用 Controller。`WebMvcConfigurer` 用于定制 MVC，可注册在处理器前后执行的 Interceptor。`@RequestMapping` 可设公共前缀，`@GetMapping`、`@PostMapping` 限定 HTTP 方法。`consumes` 匹配请求的媒体类型，`produces` 参与决定响应的媒体类型。

| 数据 | Controller 中的写法 |
| --- | --- |
| 路径、查询参数、表单 | `@PathVariable` 读取路径变量，`@RequestParam` 读取参数，`@ModelAttribute` 将参数绑定到对象 |
| 请求头、Cookie、上传文件 | 分别用 `@RequestHeader`、`@CookieValue`、`@RequestPart` / `MultipartFile`。上传时检查大小、类型和保存路径 |
| JSON 请求体 | `@RequestBody` 通过 `HttpMessageConverter` 把 JSON 转成对象。使用 Jackson 或 Fastjson / Fastjson2 时，核对转换器及字段、日期、未知属性的处理规则 |
| 响应 | `@RestController` 将返回值写入响应体，`ResponseEntity` 可指定状态和响应头。用 `ModelAndView` 返回视图，用响应 DTO 或 VO 限定对外字段 |

- **参数校验**。请求对象用 `@NotNull`、`@NotBlank`、`@Positive` 声明约束，`@Valid` 可触发对象校验并用于级联校验，`@Validated` 可指定分组。Bean Validation 2.0 用 `javax.validation`，3.0 起用 `jakarta.validation`。对象校验失败可抛出 `MethodArgumentNotValidException`，紧跟参数的 `BindingResult` 可接收相应错误。Framework 6.1+ 内建 MVC 方法校验，失败可抛出 `HandlerMethodValidationException`。Controller 类上加 `@Validated` 时，方法校验走 AOP。
- **错误响应**。多个 Controller 可共用 `@RestControllerAdvice` 中的 `@ExceptionHandler`。返回 RFC 9457 `ProblemDetail` 时，媒体类型是 `application/problem+json`，可附业务码、字段错误和 trace ID，堆栈留在日志。设置 `spring.mvc.problemdetails.enabled=true` 可让 Boot 以此格式处理内建异常。遇到 405 检查 HTTP 方法，415 检查媒体类型，500 查看服务端异常。

**响应体与 HTTP 状态。** REST 接口可直接返回资源对象。客户端约定统一格式时，Controller 和异常处理器可共用包含 `code`、`msg`、`data` 的响应类型。响应体里的业务码与 HTTP 状态分别设置。固定的成功状态可用 `@ResponseStatus` 声明，按执行结果选择状态可用 `ResponseEntity`，标准错误响应可用 `ProblemDetail` 指定状态和详情。业务操作的提交与回滚由 [Service 事务](#spring-事务与回滚)管理。

#### 对象命名与分层

- DTO 是跨层或跨服务传输数据的对象。`Req`、`Resp` 表示请求和响应，`Cmd`、`Query` 表示写入意图和查询条件。BO 组织业务数据，PO 映射持久化数据，DO 可指领域对象或数据对象。
- VO 在接口里可指展示对象，在 DDD 里指值对象。值对象按属性判等，通常不可变，如金额和币种。实体以业务身份识别，JPA 用 `@Entity` 标记持久化实体。
- `adapter` 对接外部协议，`app` 编排用例，`domain` 描述领域规则，`infra` 提供基础设施。Converter 做转换，Assembler 做组装，Facade 提供简化入口，`Impl` 表示接口实现。

领域驱动设计（DDD）在限界上下文内建立模型。聚合根是外部访问聚合的入口，负责维护聚合内部的一致性，Repository 按聚合存取。防腐层（ACL）在外部模型和本领域模型之间转换。跨多个领域对象、难以归入单个对象的业务规则可放在领域服务中。

#### Spring 事务与回滚

一个业务操作涉及多次数据库写入且需要一起提交时，通常在 Service 方法上声明 `@Transactional`。在默认代理模式下，调用必须经过 Spring 代理，事务配置才会生效。类内自调用沿用当前事务。需要新的事务边界时，可调用另一个 Bean 的事务方法，或使用 `TransactionTemplate`。

| 传播方式 | 调用时已有事务 | 调用时无事务 |
| --- | --- | --- |
| `REQUIRED`（默认） | 加入 | 新建 |
| `REQUIRES_NEW` | 挂起原事务，另开独立事务，JDBC 通常另借连接 | 新建 |
| `NESTED` | 支持时创建保存点 | 新建 |
| `SUPPORTS` | 加入 | 无事务 |
| `NOT_SUPPORTED` | 挂起，按无事务执行 | 无事务 |
| `MANDATORY` | 加入 | 抛异常 |
| `NEVER` | 抛异常 | 无事务 |

- **回滚规则**　默认遇到向外抛出的 `RuntimeException` 或 `Error` 会回滚。受检异常可用 `rollbackFor` 纳入，例外用 `noRollbackFor` 指定。Framework 6.2+ 可用 `@EnableTransactionManagement(rollbackOn = ALL_EXCEPTIONS)` 调整全局默认值。捕获异常后正常返回通常会尝试提交。若内层已将共享事务标记为 rollback-only，外层提交时仍会回滚，并可能收到 `UnexpectedRollbackException`。
- **隔离与连接**　隔离级别和超时通常在新事务中生效。`DEFAULT` 沿用数据库的隔离级别，`readOnly` 的约束取决于实现。JDBC 本地事务绑定线程和数据源，多数据源时需让路由、`transactionManager` 与 [Mapper](#mybatis-访问数据库) 使用同一目标数据源。`@Async` 切换线程后需单独划定事务，响应式事务通过 Reactor 上下文传递。[JDBC 隔离与 InnoDB 锁](#jdbc-事务与连接池)
- **锁与外部调用**　固定更新顺序、缩短持锁时间可减少死锁，死锁回滚后按需重试整笔事务。远程 HTTP 调用宜放在本地事务外。跨库原子提交可用 XA / JTA，Saga 用补偿实现最终一致。`@TransactionalEventListener` 默认在 `AFTER_COMMIT` 阶段回调，可靠交付可用事务发件箱。[消息队列](#消息队列)

#### MyBatis 访问数据库

MyBatis 为 Mapper 接口创建代理。调用方法时，代理查找注解或 XML 中的 SQL，绑定参数并通过 JDBC 执行。写方法可以返回影响行数，查询方法可以返回映射后的对象或集合。

| 环节 | 机制与配置 |
| --- | --- |
| 接入 | `org.mybatis.spring.boot:mybatis-spring-boot-starter` 需显式选版本，3.0 系列对应 Boot 3.2–3.5，4.0 系列对应 Boot 4.0+。MySQL 驱动 `com.mysql:mysql-connector-j` 可由 Boot BOM 管理。在 `spring.datasource.*` 中配置连接，凭证放在包外 |
| 注册与会话 | 用 `@Mapper` 或 `@MapperScan` 注册接口。`mybatis.mapper-locations` 指定 XML 路径，`namespace` 对应接口全名，语句 `id` 对应方法名。`SqlSessionTemplate` 在同一事务中复用同一工厂的会话 |
| 参数与条件 | `@Param` 命名参数，`#{name}` 通过 JDBC 占位符绑定值。`${name}` 会直接拼接 SQL，表名、列名和排序方向需从白名单选择。动态 SQL 用 OGNL 表达式判断条件，`<if>` 和 `<choose>` 选择片段，`<foreach>` 展开集合，`<bind>` 定义变量。集合为空时，应按业务语义返回空结果或拒绝操作，避免漏掉过滤条件 |
| 结果映射 | `resultType` 指定单行的 Java 类型或别名，即使返回集合也填写元素类型。列别名可对齐属性名，如 `product_id AS productId`。嵌套对象和集合用 `resultMap` 中的 `association`、`collection` 配置。自定义转换用 `TypeHandler`。回填数据库生成的主键时，启用 `useGeneratedKeys` 并用 `keyProperty` 指定接收属性 |
| 缓存 | 一级缓存默认按 `SESSION` 复用结果，查询可能返回同一对象。更新或提交会清空缓存，设为 `STATEMENT` 可限制在单条语句内。二级缓存按 namespace 跨会话共享。读写分属不同 namespace 时，需共享缓存或关闭二级缓存，否则写入未必会清除旧结果。多实例还需协调失效 |
| 查询与批量写入 | 慢查询先查参数、执行计划和索引，再看锁等待与连接池。避免循环触发 N+1 查询，按事务时长控制写入批次。按 ID 倒序翻页可用 `WHERE id < #{lastId} ORDER BY id DESC LIMIT #{size}`。按时间排序时加唯一 ID 区分同一时刻的记录，索引应匹配过滤和排序。XML 中的 `<` 写成 `&lt;` |

在 Mapper XML 中，`<if>` 仅在条件成立时插入 SQL 片段。`<where>` 在内部有筛选条件时生成 `WHERE`，并移除开头多余的 `AND` 或 `OR`。

**并发更新**　把写入条件放进同一条 SQL。扣减量经校验大于零时，`UPDATE product SET stock = stock - #{n} WHERE id = #{id} AND stock >= #{n}` 只在库存充足时扣减。影响一行表示扣减成功，影响零行表示商品不存在或库存不足。若同一事务中已有其他写入，业务方法可抛出符合回滚规则的异常，让它们一起回滚。更新依赖先前读到的状态时，可用版本号检查，或在短事务中用 `SELECT ... FOR UPDATE` 锁定记录。[MVC 异常处理](#spring-mvc-处理请求) · [测试与回归](#测试与回归)

**请求重试**　客户端超时后可复用同一 `Idempotency-Key`。服务端为已认证的调用方身份和键建立联合唯一约束，将请求指纹、业务写入和可重放的结果置于同一事务。重复请求触发唯一约束时，退出事务后读取原结果。同键异参可返回 409。调用支付服务也要传幂等键并保存状态，结果未知时查询或对账。

#### MyBatis-Plus 与 MyBatis 的区别

MyBatis-Plus 在 MyBatis 上增加通用单表操作。它用实体元数据推导 SQL，默认将驼峰属性映射到下划线列名。表名不符合约定时用 `@TableName` 指定，数据库自增主键用 `@TableId(type = IdType.AUTO)` 声明。

| 场景 | MyBatis | MyBatis-Plus |
| --- | --- | --- |
| 单表增删改查 | 在 Mapper 注解或 XML 中编写 SQL | 接口继承 `BaseMapper<T>` 后可用 `selectById`、`insert`、`updateById`、`deleteById` |
| 可选筛选与排序 | 用 `<if>` 拼入条件，在 SQL 中写 `ORDER BY` | `LambdaQueryWrapper` 用 getter 定位列。`eq` 匹配等值，`ge(minQuantity != null, Order::getQuantity, minQuantity)` 按需加入数量下限，`orderByDesc` 降序排列。构造后传给 `selectList` |
| 数据库分页 | 按数据库方言写分页 SQL，需要总数时另查 `COUNT` | 配置 `PaginationInnerInterceptor` 后用 `selectPage(new Page<>(1, 20), wrapper)` 分页，可按需查询总数 |
| 联表与聚合 | 手写 `JOIN`、`GROUP BY`，将结果映射到 DTO | 同一个 Mapper 可混用通用 CRUD 与自定义 XML |

- **仓储与业务接口**　业务 Service 管理规则与事务，可直接调用 Mapper。Plus 3.5.9 重构后，单独封装通用 CRUD 仓储时可实现 `IRepository<T>`。在 3.5.15 中，`CrudRepository` 是抽象类，具体子类标注 `@Repository` 并纳入扫描即可注入。已有项目也可通过 `IService<T>` 与 `ServiceImpl<M, T>` 提供 `save`、`getById` 等方法。调用方能使用哪些方法取决于注入点声明的接口。
- **Starter 与拦截器**　Boot 3 用 `com.baomidou:mybatis-plus-spring-boot3-starter`，Boot 4 用同组的 `mybatis-plus-spring-boot4-starter`（Plus 3.5.13 起）。两者均含 MyBatis 集成依赖。分页拦截器要注册到 `MybatisPlusInterceptor`，3.5.9 起还需匹配的解析模块，Java 17+ 可用 `mybatis-plus-jsqlparser`。
- **写入行为**　`@TableLogic` 让通用删除方法更新删除标记，通用查询过滤已删除行。`@Version` 配合乐观锁插件校验旧版本，业务层须检查更新行数。插入时自动填充字段可结合 `@TableField(fill = FieldFill.INSERT)` 与 `MetaObjectHandler`。

#### Spring Cloud 微服务协作

Spring Boot、Spring Cloud 发布系列（release train）和 Spring Cloud Alibaba 的版本需符合兼容表，由 BOM 统一管理依赖版本。

| 能力 | 机制与排查入口 |
| --- | --- |
| 发现与配置 | 服务发现按应用名查找可用实例。在 Nacos、Eureka 或部署平台中核对注册信息、实例健康状态和端口。使用 Nacos 时还要核对命名空间和分组。配置未生效时，查 Nacos Config 或 Spring Cloud Config 的配置标识、环境、优先级和刷新状态。Nacos 在同一命名空间和分组内用 dataId 标识配置。 |
| 服务调用 | OpenFeign 的 `@FeignClient` 和 HTTP Service Clients 的 `@HttpExchange` 声明 HTTP 接口。Dubbo 用 `@DubboReference` 引用远程服务，Triple 可配合 Protobuf IDL 跨语言调用。调用失败时依次查服务发现、连接、超时和响应。 |
| 网关 | Gateway 按路径、域名或请求头路由，也可鉴权、限流。灰度发布把部分流量分给新版本，泳道按标签或环境引导整条调用链。 |
| 容错 | LoadBalancer 选择服务实例，Sentinel 和 Resilience4j 提供限流、熔断能力。排查时核对规则的作用范围、触发条件和降级方式。设置调用链总超时，临时故障只重试幂等或已去重的调用。 |

OpenFeign 已进入功能完备阶段。`@Retryable` 的属性取决于导入的是 Spring Retry 还是 Spring Framework 7。

### 数据库、缓存

数据库用条件更新和约束保证并发写入符合业务规则。旁路缓存（Cache-aside）在读请求未命中时查库并回填，写请求在数据库事务提交后删除缓存。并发读可能在删除后回填旧值。过期时间（TTL）限制旧值的存留时间，回填时校验版本可防止旧值覆盖新值。需要可靠发送缓存失效通知时，可用[事务发件箱](#消息队列)。[数据库笔记](../数据库使用/README.md)

| 缓存问题 | 典型现象 | 处理方式 |
| --- | --- | --- |
| 穿透 | 反复查询不存在的数据，每次都查库 | 短期缓存空值 |
| 击穿 | 热点键到期，大量请求同时查库 | 只允许一个请求重建缓存 |
| 雪崩 | 大量键同时到期，数据库负载骤增 | 错开到期时间 |

排查时看命中率、回源请求量、过期和淘汰的键数。

Caffeine 提供本地缓存，Lettuce 是 Redis 客户端，JetCache 可组合两级缓存。Redisson 分布式锁的租约过期后，原持有者可能仍在执行，关键写入需校验版本或依靠数据库约束。

多租户应用用服务端验证过的租户标识隔离 SQL 查询范围、缓存键和配置。租户上下文存入 `ThreadLocal` 时，在 `finally` 中清理，避免线程复用时带入上一次请求的租户标识。

### 消息队列

事务发件箱（transactional outbox）把业务变更和待发送事件写入同一数据库事务，提交后由转发器发布事件。

1. 转发器按事件 ID 发布。确认消息代理已接收并成功路由后，再把事件标记为已发送。发布成功后、标记前宕机可能导致重发。
2. 消费者在同一事务中提交业务结果和去重记录，提交后再确认消息（ACK）或提交消费位点（offset）。调用外部系统时，用幂等键防止重复执行。

发布端和消费端的交付语义需分别判断，包括至多一次、至少一次和恰好一次。短暂失败时退避重试，超过上限后转死信或人工处理。

| 要点 | RabbitMQ | Kafka |
| --- | --- | --- |
| 路由与顺序 | Exchange 将消息路由到队列，重投递和并发消费会改变处理顺序 | 分区日志按 offset 排序，同业务键通常进同一分区 |
| 确认 | Publisher confirm 确认发布，消费者 ACK 确认处理。未路由的消息也可能收到正向 confirm，AMQP 0-9-1 用 `mandatory` 和 `basic.return` 发现这类消息。NACK 后是否重入队或转死信取决于参数和配置。 | 传统消费组提交下一条待消费的 offset。业务已提交但 offset 未提交时，消息会被重读。Kafka 4.2 起，share group 可用于生产，支持同一分区并发消费、逐条确认和统计投递次数。 |
| 延时 | 固定延时可用 TTL + DLX。按延时档位分队列，避免短 TTL 消息等待队头先过期。4.4 起 quorum queue 可用 `x-opt-delivery-time` 指定毫秒时间戳 | 普通 Topic 的单条记录延时需业务配合 |

### 定时任务

**到期任务**有三种常见触发方式。[消息队列延时投递](#消息队列)在到期后交付消息，Redis ZSET 按到期时间排列任务，数据库可按 `(status, expire_at, id)` 索引定期扫描到期记录。执行时按记录 ID、当前状态和到期时间做条件更新，检查影响行数，防止重复投递或并发操作覆盖已完成的状态变更。ZSET 方案需要恢复已领取但未完成的任务。

RabbitMQ 的 TTL + DLX 有两次投递。首次发布确认只覆盖进入延时队列这一步。到期转发时，默认策略可能因目标队列不可用而丢消息。可为源 quorum queue 配置 DLX、`dead-letter-strategy=at-least-once` 和 `overflow=reject-publish`，也可定期查库，补做遗漏的到期任务。

**周期调度**在进程内可用 `@Scheduled` 或 `ScheduledExecutorService`，批处理或集群调度可用 Quartz、XXL-JOB。多实例部署时，通过统一调度或协调领取避免重复执行。可重试的任务需保证幂等，重启后需要补跑的任务需持久化执行状态。

在 Spring 扫描的配置类上加 `@EnableScheduling` 开启调度。`@Scheduled` 的 `cron` 有六个字段，第一位是秒，`zone` 指定时区。`fixedDelay` 从上次执行结束后计时，`fixedRate` 按计划开始时间的间隔调度。延迟默认以毫秒计，`@Scheduled(fixedDelay = 5000)` 表示上次执行结束 5 秒后再次执行。[Cron 表达式](../../工具使用/Cron表达式/README.md)

Boot 自动配置的平台线程调度器默认单线程，可调 `spring.task.scheduling.pool.size`。Java 21+ 启用 `spring.threads.virtual.enabled=true` 时，虚拟线程调度器忽略池大小，`fixedDelay` 仍共用一条调度线程。

## 约定大于配置

工具按默认目录、名称或类型查找资源。遵循约定时可省略相应配置，偏离约定时需显式指定。

### Java 基础（约定大于配置）

- **对象属性**。JavaBeans 按公开的 getter、setter 识别属性。`getQuantity()` 对应属性 `quantity`，底层字段可以另取名。
- **类路径资源**。普通类路径应用中，`Class.getResource` 的相对路径从该类所在包查找，以 `/` 开头的路径从类路径根查找。
- **JDBC 驱动**。支持自动注册的 JDBC 驱动加入运行时类路径后，`DriverManager` 按 JDBC URL 选驱动，通常可省略 `Class.forName`。

### Spring Framework（约定大于配置）

- **Bean 注册与命名**。`@ComponentScan` 省略包名时从配置类所在包向下扫描。`@Service` 等组件的默认 Bean 名按 JavaBeans 规则从类名推导，通常是类名首字母小写。`@Bean` 默认以方法名命名。
- **构造器注入**。Spring 4.3 起，Bean 只有一个构造器时可省略 `@Autowired`。[Bean 的创建、注入与使用](#bean-的创建注入与使用)

### Spring MVC（约定大于配置）

- **请求参数按名绑定**。编译时用 `-parameters` 保留形参名后，`@PathVariable long id` 可匹配路径模板中的 `{id}`。名称不同时，在注解中显式指定。对查询参数，声明方式决定参数缺失时的行为。

  | 参数声明 | 省略 `page` 时的默认行为 |
  | --- | --- |
  | `@RequestParam(defaultValue = "1") int page` | 使用默认值 1 |
  | `@RequestParam int page` | 缺少必填参数，返回 400 |
  | `int page` | 基本类型无法接收 `null`，返回 500 |

- **表单绑定**。表单对象参数可省略 `@ModelAttribute`，MVC 按名称把表单字段绑定到对象属性。JSON 请求体用 `@RequestBody`。
- **返回值**。普通 `@Controller` 方法返回的字符串默认是视图名。`@RestController` 方法返回的字符串会直接写入响应体。

### MyBatis（约定大于配置）

- **Mapper 与 SQL**。注册 Mapper 接口时，MyBatis 会尝试加载类路径下同包同名的 XML 文件。XML 的 `namespace` 是接口全名，语句 `id` 是方法名。XML 位于其他目录时，可通过 MyBatis-Spring 的 `mapperLocations` 指定。
- **SQL 参数**。单个未标注 `@Param` 的普通 Java 对象可按属性名取值，如 `#{productId}`。多个普通参数可按顺序用 `#{param1}`、`#{param2}` 引用，也可用 `@Param("id")` 命名后写 `#{id}`。
- **结果映射**。简单查询的同名列和属性会自动匹配。下划线列名可通过 SQL 别名对应驼峰属性名，也可开启 `mapUnderscoreToCamelCase` 统一映射。原生 MyBatis 默认关闭该选项。

### MyBatis-Plus（约定大于配置）

- **表名与列名**。MyBatis-Plus 3.5.x 默认把驼峰形式的实体名和属性名转换为下划线形式的表名和列名。异名时用 `@TableName`、`@TableField` 指定，Lambda 查询沿用该映射。
- **主键生成**。名为 `id` 的属性默认被识别为主键。对 `Long id`，插入时若值为空，默认由 `ASSIGN_ID` 策略赋值。数据库自增主键可标注 `@TableId(type = IdType.AUTO)`。
- **通用 SQL**。已注册的 Mapper 接口继承 `BaseMapper<T>` 后，`insert`、`selectById` 等单表操作无需手写 SQL。自定义联表查询仍可用 Mapper XML。

### Spring Boot（约定大于配置）

- **启动类与扫描范围**。`@SpringBootApplication` 默认从所在包向下扫描组件，因此启动类通常放在业务根包。常规 `@SpringBootTest` 从测试类所在包向上查找主配置。
- **自动装配**。Boot 根据类路径依赖和已有 Bean 选择自动配置。独立 Servlet 应用保留 MVC Starter 的默认依赖时，Boot 启动内嵌 Tomcat 并注册 `DispatcherServlet`。自行声明 `DataSource` 后，Boot 会跳过默认数据源的创建。
- **按环境读取配置**。通用值放在 `application.yaml` 或 `application.properties`。激活 `dev` 后，同位置的 `application-dev.yaml` 可覆盖通用值。`@ConfigurationProperties` 按配置前缀绑定属性，配置键 `max-items` 可对应属性 `maxItems`。
- **Mapper 扫描范围**。数据源明确时，MyBatis Starter 默认注册启动包及子包中带 `@Mapper` 的接口。显式使用 `@MapperScan` 会替代默认扫描，扫描范围需覆盖本项目和外部模块中用到的 Mapper。MyBatis-Spring 2.0.4 起，省略包名时从声明该注解的类所在包向下扫描。

### Maven 构建（约定大于配置）

- **源码与资源**。主源码放 `src/main/java`，测试源码放 `src/test/java`。生产用的 Mapper XML 放 `src/main/resources`，按默认布局进入主 JAR。`src/test/resources` 中的资源只在测试类路径上可见。
- **打包**。`packaging` 默认为 `jar`。`mvn package` 按默认生命周期依次完成编译、单测和打包。构建 WAR 时声明 `<packaging>war</packaging>`。
- **测试发现**。`mvn test` 时，Surefire 按类名模式发现单测，如 `*Test`，默认把结果写入 `target/surefire-reports/`。绑定 Failsafe 后，匹配 `*IT` 等模式的集成测试可随 `mvn verify` 运行。

## 后端排障速查

先确定故障环境、实例和时间段，再比较并发数、吞吐量、延迟和错误率。用 `traceId` 找同一请求的日志，用 span 看各步骤耗时。SkyWalking 可查调用链，MDC（Mapped Diagnostic Context）可把上下文写入日志。异步调用丢失链路信息时，查上下文是否随任务传递。

| 现象 | 检查顺序 |
| --- | --- |
| 启动失败、依赖或环境不符 | 用 `mvn -v` 查 JDK，`dependency:tree` 查版本，`help:effective-pom` 查配置，Boot 的 `--debug` 查自动配置。[构建](#构建与依赖管理) · [启动](#spring-boot-整合与启动) |
| 400、404、405、415 或跨域失败 | 400 查请求参数，404 查路径，405 查 HTTP 方法，415 查 `Content-Type`。跨域失败查 CORS 预检。[Spring MVC](#spring-mvc-处理请求) |
| 500、502、503、504 | 500 查应用内部异常，502 查上游响应，503 查服务可用性，504 查网关等待上游是否超时。[微服务协作](#spring-cloud-微服务协作) |
| SQL 成功却未回滚 | 查调用是否经过代理、异常是否符合回滚规则、是否切线程、事务管理器与数据源是否配对。[Spring 事务](#spring-事务与回滚) |
| P99 升高 | 约 99% 的请求耗时不超过 P99。跨实例统计时，先合并直方图再计算分位数。沿调用链查 SQL、锁、连接池、下游服务和缓存。[数据库笔记](../数据库使用/README.md) |
| 普遍超时，CPU 不高 | 查连接池等待时间、执行器队列和拒绝的任务数。`jcmd <PID> Thread.print` 查看平台线程。JDK 21 可用 `jcmd <PID> Thread.dump_to_file -format=json threads.json` 获取含虚拟线程的快照。[连接池](#jdbc-事务与连接池) |
| OOM 或 GC 后存活堆持续增长 | 读异常消息和 GC 日志，区分堆、元空间、本地内存和线程资源。JFR 查分配和 GC，堆转储查对象引用链。采集前确认性能影响和存储权限，转储可能含业务数据。 |
| 消息积压、重复或丢失 | 按发布确认 → 处理耗时 → ACK 或 offset → 重试和死信检查。[消息确认与去重](#消息队列) |

### 测试与回归

| 验证范围 | 测试入口 |
| --- | --- |
| 业务规则 | JUnit 单测覆盖数值精度、临界值、空输入和异常分支。 |
| HTTP 接口约定 | `@WebMvcTest` + MockMvc 验证参数校验、响应状态码和错误体结构。[Spring MVC](#spring-mvc-处理请求) |
| 数据与消息 | `@SpringBootTest` + Testcontainers 验证事务回滚和重复消费的幂等性。随机端口 HTTP 测试中，服务端事务独立于测试线程，结束后需清理服务端写入。[Spring 事务](#spring-事务与回滚) · [消息去重](#消息队列) |

## 名词解析

### 常见库、组件与运维术语

| 读代码时遇到 | 用途 |
| --- | --- |
| Lombok、MapStruct | Lombok 生成 getter、构造器等成员。MapStruct 在编译期生成模型映射。用 import 区分 MapStruct 与 MyBatis 的 `@Mapper`。[Mapper](#mybatis-访问数据库) |
| Hutool、Guava | 前者常用于日期和 I/O，后者常用于不可变集合和缓存。[常用 API](#常用-api-与进阶主题) |
| EasyExcel、FreeMarker | EasyExcel 读写 Excel，官方仓库于 2025 年归档。FreeMarker 用 `${...}` 插值渲染邮件、文档或页面。 |
| Hessian、OkHttp | Hessian 是二进制序列化协议，OkHttp 是 HTTP 客户端。[服务间调用](#spring-cloud-微服务协作) |
| MinIO、对象存储 | 按 bucket 和 object key 定位文件。MinIO 提供 S3 兼容接口，可签发临时访问 URL。 |
