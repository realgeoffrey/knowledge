# Java学习笔记

## 目录

| 主题 | 章节 |
| --- | --- |
| Java 入门 | [平台与运行环境](#java-概览) · [编译与运行](#环境配置与运行) |
| 语言基础 | [类型](#基本类型与引用类型) · [控制流](#语句表达式与控制流) · [方法](#方法) · [面向对象](#面向对象) · [异常与资源](#异常处理try-catch-finallythrowthrows) |
| 常用 API | [泛型](#泛型) · [集合与 Stream](#集合与-stream) · [时间与 I/O](#时间文本与-io) · [并发](#多线程与共享状态) · [注解与反射](#注解反射) |
| 构建与数据访问 | [Maven](#maven-项目与依赖) · [Gradle](#gradle-命令速查) · [JDBC](#jdbc-与数据库访问演进) |
| SSM | [Spring 容器](#spring-framework-核心容器) · [Spring MVC](#spring-mvc-处理请求) · [MyBatis](#mybatis-访问数据库) · [MyBatis-Plus](#mybatis-plus-与-mybatis-的区别) |
| Spring Boot | [整合与启动](#spring-boot-整合与启动) · [项目结构](#spring-boot-项目目录结构) · [微服务](#spring-cloud-微服务协作) |
| 中间件与调度 | [数据库与缓存](#数据库缓存) · [消息队列](#消息队列) · [定时任务](#定时任务) |
| 工程速查 | [默认约定](#约定大于配置) · [排障](#后端排障速查) · [测试](#测试与回归) · [术语](#名词解析) |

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

- **编译与加载**　`javac` 把 `.java` 编译为 `.class`。JVM 按类路径在目录和 JAR 中查找类与资源。跨平台运行要求字节码、依赖和本地组件均与目标环境兼容。
- **类的生命周期**　JVM 加载类后进行链接，包括验证字节码、为静态字段准备默认值、解析符号引用。解析可以推迟，类按需初始化。
- **类的身份**　由类的二进制名和定义它的类加载器共同决定。

| 错误 | 排查重点 |
| --- | --- |
| `ClassNotFoundException` | `Class.forName` 等动态加载失败，核对类名与运行时类路径 |
| `NoClassDefFoundError` | 运行时缺少依赖，或类先前初始化失败 |
| `ExceptionInInitializerError` | 查静态字段初始化器或静态块抛出的原始异常 |
| `UnsupportedClassVersionError` | 运行时是否支持该字节码版本 |
| `NoSuchMethodError` | 编译与运行时依赖版本是否一致 |

### 环境配置与运行

- **编译**　源码统一用 UTF-8，`javac -encoding` 指定源码编码。`-d` 指定输出目录，编译器按包名生成子目录。`--release` 同时约束目标版本的语法、字节码和标准库 API。
- **运行**　`java -cp` 指定类路径，以含包名的完整类名启动。传统入口 `main` 为公开静态方法，返回 `void`，通过 `String[]` 接收类名后的参数。JDK 11 起，`java` 可直接接收单个 `.java` 文件名并运行源码。`System.out.println` 向标准输出写入一行。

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

`==` 比较基本类型的数值或布尔值。比较引用时，指向同一对象或同为 `null` 才相等。

`Object.equals` 默认比较引用，`String.equals` 比较字符序列。`Objects.equals` 允许 `null`，非空时按对象的 `equals` 比较。

`equals` 须满足自反、对称、传递和一致性，与 `null` 比较为 `false`。重写时须同时重写 `hashCode`。相等对象哈希值相同，反之未必。用作 `HashMap` 键时，参与比较的字段须稳定。

#### 数值转换与浮点数

十进制整数默认 `int`，小数默认 `double`。后缀 `L`、`F` 分别指定 `long`、`float`。

- **拓宽与收窄**　`byte → short → int → long → float → double` 可逐级拓宽，`char` 可拓宽为 `int` 及其后各类型。`int → float`、`long → float/double` 可能丢失精度。整数收窄只保留低位，符号可能改变。
- **运算类型**　二元算术按 `double`、`float`、`long`、`int` 的优先顺序统一类型。移位结果取左操作数提升后的类型。
- **赋值与传参**　`int` 常量在目标范围内可直接赋给 `byte`、`short`、`char`，传参时不能隐式收窄。运算结果需收窄时，复合赋值自动转回左侧类型，普通赋值须显式转换。
- **除法**　整数相除向零截断，除零抛出 `ArithmeticException`。浮点除零可能得到无穷大或 `NaN`，后者用 `Double.isNaN` 检测。正负零用 `==` 比较相等，`Double.compare` 可区分。
- **溢出**　整数加减乘溢出会回绕，可用 `Math.addExact` 等检测。
- **十进制精度**　用字符串构造 `BigDecimal` 可保留精确十进制值，除法按需指定精度和舍入方式。`equals` 比较数值和标度，`compareTo` 只比较数值。

#### 包装类型和字符串

- **装箱与拆箱**　装箱把基本值转为包装对象，拆箱取出基本值。拆箱 `null` 抛出 `NullPointerException`。
- **整数包装类**　解析整数字符串时，`Integer.parseInt` 返回 `int`，`Integer.valueOf` 返回 `Integer`。`Integer.valueOf(int)` 至少缓存 `-128` 到 `127`。包装对象用 `equals` 比较值，包装整数与基本整数用 `==` 比较时会拆箱。
- **`Void`**　无返回值任务可用 `Callable<Void>`，`void.class` 等于 `Void.TYPE`。
- **字面量与拼接**　`char` 用单引号，`String` 用双引号。`+` 左结合，每一步只要一侧为字符串就拼接。字符串不可变，循环追加可用 `StringBuilder`。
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

Java **按值传参**。传对象时复制引用，修改对象对调用方可见，改写形参不影响调用方的引用。返回对象也传递引用值。

Java 10 起，`var` 可推断局部变量的静态类型，包括循环和资源变量。单独的 `null` 或数组初始化列表不足以推断类型。用初始化列表时，须在列表前写 `new`、元素类型和 `[]`。字段、方法形参和返回类型须显式声明。Java 11 起，Lambda 形参可用 `var`。

#### 数组

- 数组长度固定，用 `length` 读取，下标从 0 开始。按长度创建时，元素取类型默认值。数组变量可改指另一数组。
- 创建多维数组时可只指定外层长度，内层方括号留空，内层引用默认为 `null`。内层数组可长短不同。
- `clone()` 和 `Arrays.copyOf` 都是浅复制，内层数组仍共享。`System.arraycopy` 按范围复制到已有数组。`Arrays.equals` 比较元素，`Arrays.deepEquals` 递归比较嵌套数组。
- 引用类型数组支持**协变**，子类型数组可赋给父类型数组变量。写入时检查实际组件类型，不兼容则抛出 `ArrayStoreException`。
- 稀疏矩阵只需保存行列数和每个非零项的行、列、值。

#### 常量、事实不可变与 `final`

- `final` 变量只能赋值一次。引用固定后，对象仍可能改变。`List.copyOf` 固定列表结构，可变元素仍可修改。
- 由常量表达式初始化的 `final` 基本类型或字符串变量是**编译期常量**。常量值可能编入调用方字节码，改值后须重编译调用方。
- **空白 `final`** 没有初始化器。静态字段可在静态块赋值，实例字段可在实例块或构造器赋值。每条正常构造路径都须赋值。
- Lambda、局部类和匿名类只能捕获 `final` 或**事实不可变**（effectively final）的局部变量和参数，即每条路径都遵守 `final` 的赋值限制。外部字段按成员规则访问。

### 语句、表达式与控制流

- 条件须能求出 `boolean` 值。`&&`、`||` 从左向右短路求值，左侧已决定结果时跳过右侧。
- `break` 退出循环或 `switch`，`continue` 进入下一轮循环。赋值、自增减、方法调用和对象创建可单独成句。
- 增强 `for` 遍历数组和 `Iterable`，遍历 `Map` 用 `entrySet()` 等视图。给循环变量赋值不会替换元素。删除元素用 `Iterator.remove()`，不支持时先收集再删除。
- 常量 `switch` 支持 `byte`、`short`、`char`、`int` 及其包装类，也支持字符串和枚举。冒号分支可贯穿，箭头分支独立。Java 14 起，`switch` 表达式须穷尽取值，箭头块用 `yield` 给出结果。

### 方法

方法签名由方法名、类型形参和形参类型决定。仅改返回类型、参数名、访问级别或 `throws` 不能重载。

`void` 方法可用 `return;` 提前结束。有返回值的方法须返回兼容值，或以抛异常等方式退出。静态方法宜用类名调用。

重载先匹配无需装拆箱的固定参数，再允许装拆箱，最后尝试可变参数。在首个匹配阶段选最具体的方法，无法唯一确定时调用有歧义。参数少的重载可补默认值，委托完整重载执行。

可变参数用 `...` 声明，须在末尾，方法内按数组处理。省略可变实参得到空数组。传对应类型的数组按固定参数匹配，也可传空引用。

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

- **默认构造器与委托**　普通类未声明构造器时才有默认构造器。`this(...)` 委托本类，`super(...)` 委托父类。除 `Object` 外，省略两者会调用 `super()`，它须可访问。
- **调用位置**　JDK 21 要求显式构造器调用位于首句。Java 25 起可在调用前校验、计算参数，或在限制下给本类无初始化器的实例字段赋值。
- **类初始化**　在首次创建实例、调用本类声明的静态方法或读写本类非常量静态字段时触发。读编译期常量、取类字面量均不触发。顺序为本类静态常量 → 父类及声明默认方法的父接口 → 其余静态初始化（按源码顺序）。
- **实例初始化**　字段先取默认值。JDK 21 从父到子逐层构造，每层按源码顺序运行字段初始化器和实例块，再执行构造器余下语句。`this(...)` 不重复运行本层初始化器。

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

Java 16 起，`instanceof` 的类型名后可声明变量，只在匹配成功的作用域内可用。`null` 不匹配。若静态类型已保证泛型实参，匹配的目标类型可带具体实参。

#### 抽象类、接口与 Lambda

| 比较项 | 抽象类 | 接口 |
| --- | --- | --- |
| 用途 | 共享状态、构造和实现 | 定义行为，可扩展多个接口 |
| 字段与构造器 | 可有实例字段和构造器 | 字段隐式为 `public static final`，须初始化 |
| 方法 | 可有抽象、实例和静态方法 | 抽象、`default`、`static` 方法默认公开，Java 9 起可有私有方法 |
| 实例来源 | 具体子类 | 实现类、匿名类。函数式接口还可用 Lambda 或方法引用 |

具体类须补齐抽象方法。默认方法优先取类实现，其次取更具体的接口实现。冲突时须重写，可用 `直接父接口.super.方法()` 指定实现。

函数式接口只有一个抽象方法契约，不能为 `sealed`。与 `Object` 公开实例方法同签名的不计数。可用 `@FunctionalInterface` 校验。

Lambda 用 `->` 分隔形参与函数体，参数和返回类型由目标函数式接口决定。`Runnable` 表示无参、无返回值的任务，`Function<T, R>` 将输入映射为结果，`Predicate<T>` 判断条件，`Consumer<T>` 接收输入并执行操作。

方法引用用 `::` 连接接收者或类型名与方法名，构造器引用以 `new` 结尾。

| 方法引用（`::`） | 参数来源 |
| --- | --- |
| 绑定实例方法 | 接收者已绑定（`this`、指定对象或 `super`），参数传给方法 |
| 静态方法 | 参数直接传给方法 |
| 未绑定的实例方法 | 首个参数是接收者，其余参数传给方法 |
| 构造器、数组创建 | `::new` 接收构造参数或数组长度 |

绑定实例方法引用时即对接收者求值，为 `null` 则抛异常。Lambda 执行时才访问接收者。Lambda 沿用外围的 `this`，匿名类有自己的 `this`。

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
- `ordinal()` 取声明位置，`name()` 取名称，`toString()` 可用于展示。持久化宜用稳定业务码。`EnumSet` 保存一组枚举常量，`EnumMap` 以枚举为键。

#### 记录 record

Java 16 起，记录用固定组件表示数据。组件列在记录名后的圆括号内，各有私有 `final` 字段和同名访问器。编译器提供规范构造器、`equals`、`hashCode`、`toString`。记录隐式为 `final`，可实现接口、声明泛型和静态成员。

紧凑构造器省略形参列表，可校验或调整组件参数，正常结束时由编译器将参数写入字段。其他构造器须经 `this(...)` 委托到规范构造器。

组件字段固定，引用的对象仍可变。`List.copyOf` 可固定列表结构。数组等可变组件可在构造器和访问器中防御性复制。数组组件默认按引用比较，改为按内容比较须同时调整 `equals` 和 `hashCode`。

#### 密封类型与模式匹配

Java 17 起，`sealed` 类型用 `permits` 列出直接子类型。所有直接子类型均在本源文件时可省略 `permits`。子类型须在同一命名模块，未命名模块中须同包。

直接子类型须为 `final`、`sealed` 或 `non-sealed`，记录和枚举可隐式满足。`non-sealed` 开放该分支的继承。

Java 21 的 `instanceof` 可使用记录模式。记录名后的括号按声明顺序匹配组件，通过访问器取值，可绑定变量或嵌套匹配。

模式 `switch` 按顺序匹配，`when` 可附加条件。具体或带条件的模式须排在覆盖它的分支前。密封类型的所有可能子类型均已覆盖时可省略 `default`。`case null` 处理空引用，未处理时传入 `null` 会抛出 `NullPointerException`。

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

在 `try` 的圆括号中声明 `AutoCloseable` 资源，退出时按声明逆序关闭。提前返回、抛出异常或后续资源打开失败，已打开的资源都会关闭。

代码块和关闭操作都抛异常时，保留代码块异常，通过其 `getSuppressed()` 读取关闭异常。Java 9 起可直接使用已有的 `final` 或事实不可变的资源变量。文件流和 JDBC 资源均适用。

### 常用 API 与进阶主题

#### 泛型

泛型用类型形参描述不同类型共用的声明，供编译器检查实参、返回值及赋值的兼容性。`E`、`T`、`K`、`V` 通常表示元素、类型、键、值。

1. **类型形参、边界与推断**

   类型形参写在尖括号内。类、接口和记录将它放在类型名后。方法和构造器可声明独立的类型形参，分别放在返回类型和构造器名前。记录的规范构造器不能另声明类型形参。

   类型形参用 `extends` 声明上界。多个上界用 `&` 连接，类上界须排首位。类型实参可为引用类型（含基本类型数组）或通配符 `?`。枚举、注解接口、匿名类和 `Throwable` 的子类不能声明类型形参。

   `<>` 根据目标类型和构造器实参推断类型。用 `var` 接收构造结果时没有目标类型，若构造器实参也未提供线索，无界类型形参推断为 `Object`。

2. **不变性、通配符与 PECS**

   **不变性**　类型实参之间的继承关系不会延伸至参数化类型。**PECS** 规定，提供元素用 `? extends T`，接收元素用 `? super T`。多个参数或返回值共享约束时，用同一命名形参。

   | 参数类型 | 读取类型 | 可写入的值 |
   | --- | --- | --- |
   | `List<T>` | `T` | 与 `T` 兼容的值 |
   | `List<?>` | `Object` | 仅 `null` |
   | `List<? extends T>` | `T` | 仅 `null` |
   | `List<? super T>` | `Object` | 与 `T` 兼容的值，包括 `null` |

   列表实现仍可禁止修改或拒绝 `null`。每个 `?` 可代表不同类型。在同一 `List<?>` 内交换元素，可用接受 `List<T>` 的方法捕获通配符类型。

3. **类型擦除与常见限制**

   参数化类型擦除为原始类型，类型变量擦除为最左上界，无界时为 `Object`。编译器按需插入强制转换。重写方法的签名擦除后不一致时，由桥接方法转调重写实现。

   - 擦除后签名相同的方法不能重载。不能直接实例化类型形参，也不能获取类型变量或具体参数化类型的类字面量。
   - 所有类型实参均为无界通配符的参数化类型可在运行时检查，可用于 `instanceof` 和创建数组。
   - 原始类型、未经检查的强制转换及泛型可变参数可能造成堆污染，使引用的实际对象与声明的泛型类型不符。读取时，编译器插入的转换可能抛出 `ClassCastException`。反射可读取声明的泛型信息，通常无法还原实例的类型实参。

#### 集合与 Stream

| 需求 | 实现与用法 |
| --- | --- |
| 按下标访问，允许重复 | `ArrayList` 可从已有集合构造可修改的副本 |
| 去重 | `HashSet` 不保证顺序，`LinkedHashSet` 保留插入顺序。`add` 返回是否新增 |
| 按键查值 | 用 `HashMap` 或 `LinkedHashMap`，按键排序用 `TreeMap`。`put` 替换同键旧值，`entrySet()` 遍历键值对 |
| 队列或栈 | `ArrayDeque` 拒绝 `null`。队列用 `offer`、`poll`、`peek`，栈用 `push`、`pop` |
| 修改列表 | `Arrays.asList` 与原数组共享元素，大小固定。`Collections.unmodifiableList` 返回只读视图。`List.of`、`List.copyOf` 返回不可修改的列表，拒绝 `null` |

哈希键须遵守 `equals` 与 `hashCode` 的约定。`TreeSet` 和 `TreeMap` 将比较结果为 0 的元素或键视为相同。排序须满足传递性，通常应与 `equals` 一致。

- **执行**　`filter`、`map`、`distinct` 是中间操作，分别用于筛选、转换和按相等性去重。终结操作才触发计算，流只能消费一次，`peek` 可能被优化掉。
- **并行**　遍历时避免修改数据源。并行流避免写共享容器，归约运算须满足结合律。
- **收集**　Java 16+ 的 `Stream.toList()` 保留流已有的顺序，返回不可修改的列表。`Collectors.toList()` 不保证可修改。需要可修改列表时，向 `Collectors.toCollection` 传入创建空 `ArrayList` 的工厂。`toMap` 遇重复键默认抛异常，可指定合并函数。每键保留多项用 `groupingBy`。

#### 时间、文本与 I/O

`LocalDate` 表示日期，`LocalDateTime` 表示无时区的本地日期时间，`Instant` 表示时间线上的时刻。时刻转本地日期须先用 `atZone` 指定时区，再用 `toLocalDate` 取日期。

跨夏令时，`ZonedDateTime.plusDays` 按日历加天，`Duration.ofHours` 表示固定小时数，一个日历日可能长于或短于 24 小时。测试用 `Clock.fixed` 固定时间。

`Path` 表示路径。二进制数据用字节流，文本用 `Reader` 或 `Writer` 并指定字符编码，UTF-8 对应 `StandardCharsets.UTF_8`。小文件可用 `Files.readString` 一次读取，大文件用 `Files.newBufferedReader` 或 `Files.lines` 逐行读取，并用 try-with-resources 关闭资源。

#### 多线程与共享状态

| 需求 | API 或规则 |
| --- | --- |
| 提交任务 | `Runnable` 无返回值，`Callable<V>` 可返回值或抛受检异常。`ExecutorService.submit` 返回 `Future` |
| 关闭执行器 | `shutdown()` 拒收新任务，`awaitTermination` 等待终止。JDK 21 可用 try-with-resources 等待任务结束 |
| 取消任务 | 成功取消的排队任务不会启动。对已启动的任务，`Future.cancel(false)` 允许其继续执行，`cancel(true)` 尝试中断，任务须配合退出。捕获 `InterruptedException` 后若无法上抛，通常应恢复当前线程的中断标记 |
| 可见性 | 同一 `volatile` 字段的写先行发生于（happens-before）后续读，同一监视器的解锁先行发生于后续加锁。`Future.get()` 返回后可见任务的修改 |
| 原子性 | `volatile` 不能使读、改、写整体原子化，并发自增可能丢失更新。单变量计数可用 `AtomicInteger.incrementAndGet()`，需要一起执行的检查和更新用同一把锁保护 |
| 定时执行 | 进程内调度用 `ScheduledExecutorService`。日历调度与跨实例协调见“定时任务” |

JDK 21 的 `Executors.newVirtualThreadPerTaskExecutor()` 为每个任务创建虚拟线程，适合阻塞 I/O。连接池或 `Semaphore` 可限制并发，CPU 密集型任务仍受核数限制。

JDK 21 中，虚拟线程在 `synchronized` 内阻塞时会占用载体线程。JDK 24 通过 JEP 491 解除了多数此类限制。

### 注解、反射

注解为程序元素附加元数据。反射可在运行时检查类型和成员、读取运行期注解、构造对象或调用方法。Spring 核心容器用这些机制注册组件、注入依赖。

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
| 获取类型 | `.class` 取得指定类型，基本类型与 `void` 也适用。`getClass()` 取实际类型。`Class.forName` 按名查找，单参数版本默认初始化。指定初始化参数为 `false` 或用 `ClassLoader.loadClass` 可跳过初始化 |
| 判断类型 | `isInstance` 检查对象是否为该类型的实例。`目标类型.isAssignableFrom(源类型)` 判断类型是否相同，或源类型能否拓宽为目标引用类型 |
| 查找成员 | `getFields()`、`getMethods()` 含继承的公开成员，`getConstructors()` 只查本类公开构造器。`getDeclaredField`、`getDeclaredMethod`、`getDeclaredConstructor` 只查本类声明，重载须匹配形参类型 |
| 调用或取值 | `Constructor.newInstance` 构造对象，`Field.get`、`Field.set` 读写字段，`Method.invoke` 调用方法。静态成员的目标对象可传 `null`，基本类型结果装箱，`void` 返回 `null` |
| 泛型、数组与代理 | `getGenericType`、`getGenericSuperclass` 配合 `ParameterizedType` 读取泛型声明。`Array.newInstance` 创建数组，`Proxy.newProxyInstance` 配合 `InvocationHandler` 创建接口代理 |

二进制名和定义类的加载器共同决定运行时类型。成员类的二进制名以 `$` 分隔外部类名和成员类名。编译时加 `-parameters` 可保留方法形参名。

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

- **版本管理**　`dependencyManagement` 统一管理依赖版本，也可用 `type=pom`、`scope=import` 导入 BOM，实际用到的库仍须在 `dependencies` 声明。同层 BOM 冲突时先导入者优先，可显式覆盖。
- **附加制品**　用 `type` 和 `classifier` 指定，`test-jar` 通常对应分类符 `tests`。
- **传递**　`provided`、`test` 不向下游传递，`optional` 由下游按需引入。`exclusions` 仅排除当前路径上的依赖。
- **仲裁**　未统一管理版本时，路径短者优先，同长取先声明者。用 `mvn dependency:tree -Dverbose` 核对。遇到 `NoSuchMethodError`，查运行时加载的同名类。

#### Maven 仓库与发布

Maven 3.x 的用户设置（默认 `~/.m2/settings.xml`）优先于全局设置。读取项目根目录的 `settings.xml` 须用 `-s` 指定，`-gs` 指定全局设置文件。`mvn help:effective-settings` 查看两者合并后的配置。

| 配置 | 作用 |
| --- | --- |
| `repositories` / `pluginRepositories` | 分别配置依赖和插件的下载源，中央仓库 ID 为 `central` |
| `mirrors` / `mirrorOf` | 按仓库 ID 匹配，每个仓库选一个镜像。`central` 匹配中央仓库，`*` 匹配全部，逗号分隔的规则可用 `!` 排除指定仓库 |
| `servers` / `proxies` | 凭证匹配实际访问的目标 ID，可用 `${env.变量}` 注入。代理有独立 ID |
| `distributionManagement` | 指定远程发布目标。快照优先用 `snapshotRepository`，其余用 `repository` |

下载失败先查本地仓库，再查企业镜像能否访问上游。快照可更新，release 发布后应保持不变。`-U` 检查快照更新，并重试此前未找到的 release。

#### Maven 生命周期与命令速查

`clean`、`default`、`site` 是独立的生命周期。指定阶段（phase）会依次执行同一生命周期的前置阶段和该阶段。具体操作由绑定的插件目标（goal）完成。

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
- 多模块构建由 reactor 按依赖、插件和扩展关系排序，无先后约束时按 `modules` 顺序。单独构建下游前可先 `install` 上游，或用 `-pl` 配合 `-am` 一起构建。
- `-DskipTests` 跳过 Surefire 测试，Failsafe 3.6.0 起用 `-DskipITs` 跳过集成测试。`-Dmaven.test.skip=true` 同时跳过测试编译。
- 本地和 CI 统一 Wrapper、JDK、阶段和 profile。固定依赖与插件版本及 `project.build.outputTimestamp` 有助于复现构建。Maven 3 可用 `${revision}` 统一版本，发布时按需用 Flatten Maven Plugin。
- IDEA 同步项目模型和依赖。HotSwap 通常可替换方法体，修改签名、字段、Bean 或配置通常须重启。

#### Gradle 命令速查

`settings.gradle(.kts)` 声明项目，`build.gradle(.kts)` 声明插件和依赖。`./gradlew`（Windows 用 `gradlew.bat`）按项目指定的 Gradle 版本构建。

使用 `java-library` 时，`api` 依赖对下游编译可见，`implementation` 供本项目编译和运行，`runtimeOnly` 仅在运行时需要。在 `implementation` 中用 `platform` 按组、制品名和版本导入 BOM，再声明所需依赖。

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
| `ResultSet` | `next()` 前进一行。用 `getLong` 等方法读取基本类型后，用 `wasNull()` 判断是否为 SQL `NULL` |
| `SQLException` | 检查 SQLState、厂商错误码和异常链 |

查询时从连接创建 `PreparedStatement`，用 `setXxx` 绑定值，依次传入参数序号和值，再用 `executeQuery()` 获取结果集。`ResultSet.next()` 返回 `false` 表示没有下一行。用 try-with-resources 依次关闭结果集、语句、连接。

#### JDBC 事务与连接池

ACID 指原子性、一致性、隔离性、持久性。新连接默认自动提交，`SELECT` 在结果集关闭后才算执行完毕。

同一事务共用一个连接。先用 `setAutoCommit(false)` 关闭自动提交，成功后 `commit()`，失败则显式 `rollback()`。中途切换自动提交模式会提交当前事务。直接关闭连接时，未完成事务的处理方式取决于驱动。

在事务开始前用 `setTransactionIsolation` 设置隔离级别。下表为 JDBC 的最低保证，数据库可提供更强隔离。

| `Connection.TRANSACTION_*` 级别 | 最低保证 |
| --- | --- |
| `READ_UNCOMMITTED` | 允许脏读（读到未提交值）、不可重复读（其他事务提交后，同一行两次读值不同）和幻读（同一条件两次匹配的行集合不同） |
| `READ_COMMITTED` | 防止脏读 |
| `REPEATABLE_READ` | 防止脏读和不可重复读 |
| `SERIALIZABLE` | 防止脏读、不可重复读和幻读 |

InnoDB 默认可重复读。此级别下，同一事务的普通一致性读复用首次一致性读的快照，也能看到本事务的写入。锁定读和更新按当前状态执行，锁范围取决于条件和索引。

- **写入结果**　用 `executeUpdate()` 返回的影响行数判断目标行是否更新。批处理用 `addBatch()`、`executeBatch()`。`SUCCESS_NO_INFO` 表示成功但行数未知。`BatchUpdateException` 允许部分成功，驱动也可能继续执行。要保证整批操作的原子性，须在同一事务内执行，失败则回滚。
- **连接池**　池化连接的 `close()` 会归还连接。连接、语句、结果集宜在同一线程使用。长事务持续占用连接，多实例上限约为实例数乘以 `maximumPoolSize`。
- **HikariCP**　`connectionTimeout` 限制借连接的等待时间，查询和事务超时另设。`minimumIdle`、`idleTimeout`、`maxLifetime`、`keepaliveTime` 分别配置最少空闲连接数、空闲超时、连接寿命和保活间隔。
- **Spring 事务**　由应用划定提交与回滚的边界。同一数据源的 `JdbcTemplate` 与 MyBatis-Spring 复用事务连接。手写 JDBC 用 `DataSourceUtils.getConnection` 和 `releaseConnection`。直接向原始连接池取连接会另借一条。

Spring JDBC 的 `JdbcTemplate`、`JdbcClient` 管理资源、绑定参数并转换异常。MyBatis 通常由开发者编写 SQL，MyBatis-Plus 扩展通用 CRUD。JPA（Jakarta Persistence）规定 Java 实体及其关联如何映射到关系数据库。Hibernate 是常用的 JPA 实现，可根据实体映射生成 SQL，调优时需核对生成的 SQL 和查询次数。Spring Boot 按依赖和条件装配组件。

### Spring Boot 学习顺序

**SSM** 由 Spring Framework、Spring MVC 和 MyBatis 组成，分别负责对象与依赖管理、Web 请求处理、SQL 映射与执行。Spring Boot 可用 Starter 和自动配置整合三者。

**SSM 数据库请求的典型顺序**　Servlet 容器与 Filter → `DispatcherServlet` 与 Interceptor → Controller 绑定并校验参数 → Service 处理业务与事务 → Mapper 通过 JDBC、`DataSource` 访问数据库 → MVC 处理返回值并响应。

#### Spring Boot 整合与启动

`SpringApplication.run` 准备环境并创建应用上下文。`@SpringBootApplication` 声明配置类、启用自动配置，并从启动类所在包扫描组件。Servlet MVC 应用通常装配 Tomcat 和 `DispatcherServlet`。上下文刷新后，`ApplicationRunner` 接收解析后的命令行参数，`CommandLineRunner` 接收原始参数。

- **环境与依赖**　Boot 3.x、4.x 均要求 Java 17 或更高版本。Servlet MVC 在 3.x 常用 `spring-boot-starter-web`，4.x 使用 `spring-boot-starter-webmvc`，旧名称自 4.0 起弃用。参数校验需引入 `spring-boot-starter-validation`，MyBatis 需引入对应 Starter 和数据库驱动。
- **自动配置**　`@ConditionalOnClass` 检查类是否存在，`@ConditionalOnProperty` 检查配置项，`@ConditionalOnMissingBean` 检查指定 Bean 是否缺失。`--debug` 或 Actuator 的 `conditions` 可查看条件匹配结果。实体、Mapper 和配置对象各有扫描规则。
- **配置绑定**　单值用 `@Value`。成组属性用 `@ConfigurationProperties`，通过 `@ConfigurationPropertiesScan` 或 `@EnableConfigurationProperties` 注册。Actuator 的 `env` 查来源，`configprops` 查绑定结果。
- **配置优先级**　常见来源从低到高依次为包内通用、包内 profile、包外通用、包外 profile、环境变量、JVM 属性、命令行参数。同一位置的 `.properties` 优先于 YAML。
- **打包与运行**　普通 JAR 通过外部 classpath 加载依赖。Boot 可执行 JAR 将应用类放在 `BOOT-INF/classes/`，依赖放在 `BOOT-INF/lib/`，用 `java -jar` 启动。Maven 用 `repackage` 打包，仅导入 BOM 时需另配插件执行。Gradle 用 `bootJar`。同时发布两种 JAR 时用 `classifier` 区分，部署 WAR 需核对容器版本。
- **开发与部署**　Flyway 或 Liquibase 管理数据库迁移，Docker Compose 启动本地依赖，Testcontainers 可配合 `@ServiceConnection` 提供测试依赖。生产配置放在包外，限制 Actuator 访问，配置健康探针、优雅停机和日志脱敏。使用 AOT 或 Native Image 时检查反射和代理兼容性。

#### Spring Boot 项目目录结构

1. **Maven 基础布局与启动类**

   Maven 从根目录的 `pom.xml` 读取依赖和构建配置。`src/main/java/` 放应用源码，`src/main/resources/` 放随应用打包的资源。`src/test/java/` 放测试类，通常与被测类同包。`src/test/resources/` 放测试配置和数据。资源、测试目录按需建立。

   启动类通常位于应用根包，标注 `@SpringBootApplication`，在 `main` 中调用 `SpringApplication.run`。默认组件扫描覆盖该包及其子包。

   - **应用配置**　`application.properties` 或 `application.yaml` 位于 `src/main/resources/` 或其 `config/` 子目录。部署时，工作目录中的 `./config/application.properties` 可覆盖包内同名配置项。自定义启动横幅放在 `src/main/resources/banner.txt`。
   - **SQL 映射**　Mapper 接口放在 Java 源码目录，XML 可集中在 `src/main/resources/mapper/`。MyBatis Starter 用 `mybatis.mapper-locations` 指定映射位置，该目录下的 XML 可用 `classpath:/mapper/*.xml` 匹配。MyBatis-Plus 默认为 `classpath*:/mapper/**/*.xml`，可用 `mybatis-plus.mapper-locations` 调整。

   根包下的包名和层数由项目决定，常按技术职责或业务功能组织。

2. **方案一：按技术层分包（package by layer）**

   按职责分包适合业务较少的 CRUD 服务，各层按需建包。MyBatis 项目的典型调用顺序为 Controller → Service → Mapper。`controller/` 负责路由、参数和响应，`service/` 管业务规则与事务，`mapper/` 放数据访问接口，`entity/` 放数据库实体，`config/` 声明 Bean 或定制 MVC。

   **按需添加的包**

   | 包 | 职责 |
   | --- | --- |
   | `dto/` | 放数据传输对象，用于接口请求、响应或服务间传输。例如 `UserCreateDTO` 接收注册时提交的用户名和密码。 |
   | `vo/` | 在接口层常放展示对象，用于限定返回给前端的字段。例如 `UserVO` 只返回用户 ID、昵称和脱敏后的手机号。 |
   | `filter/` | 放 Servlet 过滤器，在请求进入 `DispatcherServlet` 前和返回后做通用处理，例如记录请求路径和耗时。 |
   | `interceptor/` | 放 Spring MVC 拦截器。MVC 匹配到处理方法后，拦截器可在方法执行前读取其注解，例如获取操作名称并记入日志。 |
   | `aspect/` | Spring AOP 的 `@Aspect` 切面须注册为 Bean，可统一处理日志和计时。切点选定方法，`@Before` 在调用前执行，`@Around` 可在 `proceed()` 前后处理并返回原结果。 |
   | `exception/` | 放自定义异常类。例如 Service 在用户名已被占用时抛出 `UsernameAlreadyExistsException`，由全局异常处理器统一生成错误响应。 |
   | `handler/` | 放框架回调。MVC 按异常类型选择 `@ExceptionHandler` 生成响应。MyBatis-Plus 在插入或更新时调用 `MetaObjectHandler`，为已声明填充策略的字段赋值。 |
   | `common/` | 放多处共享的类型，包括 Controller 与异常处理器共用的响应类型。 |
   | `util/` | 放可复用的通用操作，封装底层读写和过期设置等细节。 |
   | `service/impl/` | 接口与实现分开且需集中管理时，存放实现类。调用方依赖业务接口。 |

3. **方案二：按业务功能分包（package by feature）**

   将同一功能的 Controller、Service、实体和数据访问接口放在同一包内，便于各模块独立迭代。一项功能的修改通常集中在对应包内。模块变大后可在包内分层，测试通常沿用相同的包结构。

4. **Service 实现与全局异常处理放在哪里**

   - 业务类可直接标注 `@Service`。需要定义业务接口时，接口和实现类可同放在 `service/` 中。
   - 全局异常处理类用 `@RestControllerAdvice`，按异常类型定义 `@ExceptionHandler` 方法。放在组件扫描范围内即可，常用 `handler/` 或 `web/advice/`。

5. **Entity、DAO、Mapper 和 Repository 怎么区分**

   有些项目用 `dao/` 归集持久化代码，把表示学生记录的实体 `Student` 和存取它的接口 `StudentRepository` 放在同一包。包名和接口后缀由项目约定，判断框架要看接口声明和映射配置。

   | 名称 | 职责 |
   | --- | --- |
   | Entity（实体类） | 以标识区分对象。MyBatis 可将结果映射为普通 Java 对象，JPA 用 `@Entity` 标记持久化实体。 |
   | DAO（数据访问对象） | 封装底层读写细节，可用 JDBC、MyBatis 或 JPA 实现。 |
   | MyBatis Mapper（数据访问接口） | 将 Java 方法映射到 SQL，执行结果映射回 Java 类型，可直接承担 DAO 职责。 |
   | Repository（仓储） | 从业务角度定义领域对象的存取操作。使用 Spring Data JPA 时，`StudentRepository` 可继承 `JpaRepository<Student, Long>`，直接使用 `findById`、`save` 等方法（`Long` 为主键类型）。 |

   Mapper 能返回完整业务对象时，Service 可直接调用。多个用例都需协调多个 Mapper、组装同一聚合时，可由 Repository 集中维护组装规则。

   Mapper 可继承自定义仓储接口，为继承的方法绑定 SQL，业务层按父接口注入代理。用 Starter 默认扫描时，仅在子接口标注 `@Mapper`。使用 `@MapperScan` 时，可用 `annotationClass = Mapper.class` 限定范围。`BaseMapper<T>` 提供通用读写方法，按 `IRepository<T>` 注入须有实现该接口的 Bean。

#### Spring Framework 核心容器

1. **Bean 的创建、注入与使用**

   Bean 是 Spring 容器管理的 Java 对象。容器可根据定义创建 Bean，也可接收已有实例。

   - **控制反转（IoC，Inversion of Control）**　容器负责对象的创建、装配、生命周期和依赖协调。
   - **依赖注入（DI，Dependency Injection）**　Spring 实现 IoC 的主要方式。使用方声明依赖，容器通过构造器、方法或字段注入匹配的 Bean，使用方直接调用所得引用。

   1. **注册与创建**

      | 实例来源 | 创建方式 |
      | --- | --- |
      | 构造器 | 容器选择构造器、解析参数并创建对象。`AutowireCapableBeanFactory.createBean` 可显式创建并装配新实例，该实例需另行注册才能按 Bean 查找。 |
      | 工厂方法 | 容器调用静态工厂方法或工厂对象的实例方法取得返回值。`@Bean` 与 XML 的 `factory-method` 均支持。 |
      | 创建函数 | 编程注册时传入 `Supplier`，或用函数式 Bean 注册 API，由回调提供实例。 |
      | `FactoryBean` | 注册工厂，由 `getObject()` 提供产品。产品也可以是接口代理或外部对象。 |
      | 已有实例 | `registerSingleton` 直接登记已初始化的对象，装配和销毁由调用方负责。 |

      **Bean 定义的注册入口**

      - **扫描与声明**　`@ComponentScan` 识别 `@Component` 及其派生注解，包括 `@Service`、`@Repository`、`@Controller` 和自定义组件注解。引入 Jakarta Inject 后也可扫描 `@Named`。配置类用 `@Bean` 声明 Bean，XML 用 `<bean>`。
      - **导入与自动配置**　`@Import` 导入类、选择器或注册器，`@ImportResource` 导入 XML 等定义资源。Boot 按条件提供自动配置，`@Conditional` 和 `@Profile` 控制定义何时生效。
      - **编程与框架注册**　显式注册可用 `AnnotationConfigApplicationContext.register`、`GenericApplicationContext.registerBean` 或注册表的 `registerBeanDefinition`。扩展可用 `ImportBeanDefinitionRegistrar`、`BeanDefinitionRegistryPostProcessor` 或 Spring 7 起的 `BeanRegistrar` 批量注册。MyBatis Mapper 和 Spring Data Repository 的代理由各自的扫描器或注册器登记。

   2. **依赖注入**

      | 注入位置 | 规则 |
      | --- | --- |
      | 构造器参数 | 必需依赖优先用构造器注入。单构造器可省略注解，多个构造器可用 `@Autowired` 或 `@Inject` 指定。Lombok 生成的构造器遵循同一规则。 |
      | 工厂方法参数 | 容器调用 `@Bean` 或 XML 指定的工厂方法前解析参数，可传入其他 Bean。 |
      | 实例字段 | 构造器执行后，容器用 `@Autowired`、`@Inject` 或 `@Resource` 填充字段。 |
      | setter 或实例方法 | `@Autowired`、`@Inject` 可标注 setter 或多参数方法。`@Resource` 方法注入限于单参数属性 setter。 |
      | 容器回调或外部对象 | `ApplicationContextAware`、`BeanFactoryAware` 通过回调取得容器设施。`AutowireCapableBeanFactory.autowireBean` 和 `@Configurable` 只向已有实例注入依赖。后者需引入 `spring-aspects`、对目标类启用 AspectJ 编织，并用 `@EnableSpringConfigured` 或相应 XML 启用装配切面。 |

      **怎样选择依赖**

      - **显式指定**　XML 用 `constructor-arg` 或 `property` 配合 `ref` 引用 Bean，也支持按名称、类型或构造器自动装配。Java 配置可通过构造器或 setter 显式传入依赖。
      - **按类型**　`@Autowired`、`@Inject` 按类型匹配，泛型、`@Qualifier`、`@Named` 可缩小范围。`@Primary` 标记首选，Spring 6.2 起可用 `@Fallback` 标记后备候选。按 `@Priority` 选择时，数值最小者优先且必须唯一。
      - **按名称**　按类型注入时也可匹配字段名或形参名。Spring 6.1 起，按 Java 形参名匹配需用 `-parameters` 编译。`@Resource` 指定名称时按名称查找，省略时先按字段名或 setter 属性名查找，默认名称未命中才按类型匹配。
      - **可选或多个依赖**　可选依赖用 `Optional<T>`、`@Nullable`，或在字段、方法上用 `@Autowired(required = false)`。单值依赖可缺失，存在多个候选时仍须能确定一个。注入全部匹配项可用数组、`List<T>`、`Set<T>` 或以 Bean 名为键的 `Map<String, T>`。数组和列表可用 `@Order` 或 `Ordered` 排序。
      - **配置值**　单值用 `@Value` 注入或通过 `Environment` 读取。成组属性用 `@ConfigurationProperties` 绑定，配置对象注册为 Bean 后可按类型注入。

   3. **获取与使用**

      | 入口 | 使用规则 |
      | --- | --- |
      | 已注入的引用 | 直接调用 Bean，集合可遍历，映射可按 Bean 名选择。事务、异步和缓存采用代理模式时，调用须经过代理才能触发增强。 |
      | 按需获取 | `ObjectFactory<T>`、`ObjectProvider<T>` 用 `getObject()`，Jakarta `Provider<T>` 用 `get()`，调用时才解析。`ObjectProvider` 的 `getIfAvailable()` 容许缺失，`getIfUnique()` 容许缺失或歧义，`orderedStream()` 按序遍历。 |
      | 延迟代理与方法查找 | 注入点的 `@Lazy` 延迟解析目标，作用域代理在调用时定位当前作用域实例。`@Lookup` 或 XML 的 `lookup-method` 由容器生成子类，每次调用时查找 Bean。使用方须由容器通过构造器创建，方法须可重写。 |
      | 主动查找 | `BeanFactory` 或 `ApplicationContext` 的 `getBean` 可按名、类型或两者查找，`getBeanProvider` 提供按需查找。`ApplicationContext` 还可按类型或注解批量查找。普通名称取得 `FactoryBean` 的产品，名称加 `&` 前缀取得工厂。 |
      | 配置、表达式与框架回调 | 配置类优先用 `@Bean` 方法参数引用其他 Bean。`@Configuration` 开启方法代理时，直接调用可拦截的 `@Bean` 方法也由容器解析。支持 Bean 引用的 SpEL 可按名访问 Bean，框架可自动调用已注册的监听器和处理器。 |
      | 测试替换 | 普通单测通过构造器或 setter 传入替身。Spring Framework 6.2 起，容器测试可用 `@TestBean`、`@MockitoBean` 替换 Bean，或用 `@MockitoSpyBean` 包装原实例。 |

      **创建时机与实例复用**　应用上下文通常在启动时创建非延迟单例，Bean 定义上的 `@Lazy` 将创建推迟到首次需要时。`singleton` 是默认作用域，每个定义在同一容器内共享一个实例。`prototype` 每次向容器获取都新建实例，直接注入单例时只解析一次，交付后由使用方释放资源。Web 作用域可按请求、会话、Servlet 应用或 WebSocket 会话复用实例，也可注册自定义 `Scope`。

2. **容器生命周期与代理**

   `BeanFactory` 负责创建和获取 Bean，`ApplicationContext` 还提供环境信息和事件机制。依赖注入后执行 `@PostConstruct` 等初始化回调，适用时在销毁前执行 `@PreDestroy`。`@EventListener` 监听应用事件。

   `BeanFactoryPostProcessor` 调整 Bean 定义，`BeanPostProcessor` 处理实例，也可创建代理。Spring 表达式语言（SpEL）可计算缓存键或权限条件。

   AOP 可统一处理日志、计时和事务。切点选择方法，`@Before`、`@AfterReturning`、`@Around` 等通知决定执行时机。类内自调用和直接用 `new` 创建对象都会绕过代理。JDK 代理暴露接口，CGLIB 要求类可继承、方法可重写。AspectJ 编译期或加载期织入需另行配置。Boot 3.x 的 AOP Starter 为 `spring-boot-starter-aop`，4.x 为 `spring-boot-starter-aspectj`。

#### Java Web 与 Servlet

Tomcat 监听端口、管理 Servlet 生命周期，将 HTTP 请求交给 `HttpServlet`。Context Path 是应用路径前缀。部署 WAR 须匹配容器版本，Boot 2 使用 `javax.servlet`，Boot 3 起使用 `jakarta.servlet`。

Filter 在 Servlet 前后处理编码、日志和 CORS。Spring Security 通过 Filter 链认证、授权。排查跨域问题时检查预检 `OPTIONS` 请求及响应头。Listener 监听应用、请求或 Session 的生命周期，`JSESSIONID` Cookie 将后续请求关联到同一会话。

#### Spring MVC 处理请求

`DispatcherServlet` 通过 `HandlerMapping` 匹配处理方法，由 `HandlerAdapter` 调用 Controller。`WebMvcConfigurer` 可定制 MVC，注册在处理器前后执行的 Interceptor。`@RequestMapping` 可设公共路径前缀，`@GetMapping`、`@PostMapping` 限定 HTTP 方法。`consumes` 匹配请求媒体类型，`produces` 参与决定响应媒体类型。

| 数据 | 处理方式 |
| --- | --- |
| 路径、查询参数和表单 | `@PathVariable` 读路径变量，`@RequestParam` 读参数，`@ModelAttribute` 将参数绑定到对象。 |
| 请求头、Cookie 和文件 | `@RequestHeader` 读请求头，`@CookieValue` 读 Cookie，`@RequestPart` 或 `MultipartFile` 接收上传内容。文件须检查大小、类型和保存路径。 |
| JSON 请求体 | `@RequestBody` 通过 `HttpMessageConverter` 将 JSON 转为对象。使用 Jackson、Fastjson 或 Fastjson2 时，核对转换器及字段、日期和未知属性的处理规则。 |
| 响应 | `@RestController` 将返回值写入响应体，`ResponseEntity` 设置状态和响应头，`ModelAndView` 返回视图。响应 DTO 或 VO 限定对外字段。 |

- **参数校验**　`@NotNull` 要求非空，`@NotBlank` 要求文本含非空白字符。`@Positive` 允许空值，必填正数还需 `@NotNull`。`@Valid` 触发对象或级联校验，`@Validated` 可指定分组。Bean Validation 2.0 用 `javax.validation`，3.0 起用 `jakarta.validation`。
- **校验失败**　对象校验可抛出 `MethodArgumentNotValidException`，紧随参数的 `BindingResult` 可接收错误。Framework 6.1 起，MVC 内建方法校验可抛出 `HandlerMethodValidationException`。类级 `@Validated` 让 Controller 的方法校验走 AOP。
- **错误响应**　多个 Controller 可共用 `@RestControllerAdvice` 中的 `@ExceptionHandler`。RFC 9457 的 `ProblemDetail` 使用 `application/problem+json`，可附业务码、字段错误和 trace ID，堆栈记入日志。`spring.mvc.problemdetails.enabled=true` 让 Boot 以此格式处理内建异常。遇到 405 查 HTTP 方法，415 查媒体类型，500 查服务端异常。

**响应体与 HTTP 状态**　REST 接口可直接返回资源对象。需要统一格式时，Controller 和异常处理器可共用含业务码、消息和数据的响应类型。业务码与 HTTP 状态分别设置。固定成功状态用 `@ResponseStatus`，动态状态用 `ResponseEntity`，标准错误可用 `ProblemDetail` 指定状态与详情。业务操作由 Service 事务管理提交和回滚。

#### 对象命名与分层

- DTO 跨层或跨服务传输数据。`Req`、`Resp` 表示请求与响应，`Cmd`、`Query` 表示写入意图与查询条件。BO 组织业务数据，PO 映射持久化数据，DO 可指领域对象或数据对象。
- VO 在接口中可指展示对象，在 DDD 中指值对象。值对象按属性判等，通常不可变。实体按业务身份识别。
- `adapter` 对接外部协议，`app` 编排用例，`domain` 定义领域规则，`infra` 提供基础设施。Converter 负责转换，Assembler 负责组装，Facade 提供简化入口，`Impl` 表示接口实现。

领域驱动设计（DDD）在限界上下文内建模。聚合根是外部访问聚合的入口，维护聚合内一致性，Repository 按聚合存取。防腐层（ACL）负责外部模型与本领域模型之间的转换。横跨多个领域对象且难以归入单个对象的业务规则可放在领域服务中。

#### Spring 事务与回滚

多次写入需要一起提交时，通常在 Service 方法上声明 `@Transactional`。默认代理模式下，只有经过代理的调用才应用事务配置。类内自调用沿用当前事务。需要新的事务边界时，可调用另一个 Bean 的事务方法，或使用 `TransactionTemplate`。

| 传播方式 | 已有事务 | 无事务 |
| --- | --- | --- |
| `REQUIRED`（默认） | 加入 | 新建 |
| `REQUIRES_NEW` | 挂起原事务，另开独立事务，JDBC 通常另借连接 | 新建 |
| `NESTED` | 支持时创建保存点 | 新建 |
| `SUPPORTS` | 加入 | 无事务 |
| `NOT_SUPPORTED` | 挂起，按无事务执行 | 无事务 |
| `MANDATORY` | 加入 | 抛异常 |
| `NEVER` | 抛异常 | 无事务 |

- **回滚条件**　`RuntimeException` 或 `Error` 传出事务方法时默认回滚。`rollbackFor` 可纳入受检异常，`noRollbackFor` 指定例外。Framework 6.2 起，`@EnableTransactionManagement` 的 `rollbackOn` 可设为 `ALL_EXCEPTIONS`，调整全局默认值。
- **捕获异常**　方法正常返回时通常尝试提交。若内层已将共享事务标为 rollback-only，外层提交时仍会回滚，并可能抛出 `UnexpectedRollbackException`。
- **隔离与连接**　隔离级别和超时通常在新事务中生效。`DEFAULT` 沿用数据库隔离级别，`readOnly` 的约束取决于实现。JDBC 本地事务绑定线程与数据源，多数据源时需确保路由、`transactionManager`、Mapper 指向同一目标。`@Async` 换线程后需单独划定事务，响应式事务通过 Reactor 上下文传递。
- **锁与外部调用**　固定更新顺序、缩短持锁时间可减少死锁。死锁回滚后按需重试整笔事务。远程 HTTP 调用宜放在本地事务外。跨库原子提交可用 XA/JTA，Saga 通过补偿实现最终一致。`@TransactionalEventListener` 默认在 `AFTER_COMMIT` 阶段回调，可靠交付可用事务发件箱。

#### MyBatis 访问数据库

MyBatis 为 Mapper 接口创建代理。代理按方法查找注解或 XML 中的 SQL，绑定参数并通过 JDBC 执行。写方法可返回影响行数，查询可返回映射后的对象或集合。

| 环节 | 机制与配置 |
| --- | --- |
| 接入 | `org.mybatis.spring.boot:mybatis-spring-boot-starter` 须显式选版本。3.0 系列对应 Boot 3.2–3.5，4.0 系列对应 Boot 4.0+。MySQL 驱动 `com.mysql:mysql-connector-j` 可由 Boot BOM 管理。`spring.datasource.*` 配置连接，凭证放在包外。 |
| 注册与会话 | `@Mapper` 或 `@MapperScan` 注册接口，`mybatis.mapper-locations` 指定 XML 路径。`namespace` 对应接口全名，语句 `id` 对应方法名。`SqlSessionTemplate` 在同一事务中复用同一工厂的会话。 |
| 参数与条件 | `@Param` 命名参数，`#{参数名}` 通过 JDBC 占位符绑定值，`${表达式}` 将结果直接拼入 SQL。动态表名、列名和排序方向须从白名单选择。动态 SQL 用 OGNL 判断条件，`<if>`、`<choose>` 选择片段，`<foreach>` 展开集合，`<bind>` 定义变量。集合为空时应按业务语义返回空结果或拒绝操作，避免丢失过滤条件。 |
| 结果映射 | `resultType` 指定单行 Java 类型或别名，返回集合时仍填元素类型。列名与属性名可用列别名对齐。`resultMap` 用 `association` 映射嵌套对象，`collection` 映射集合。`TypeHandler` 定制类型转换。`useGeneratedKeys` 配合 `keyProperty` 将数据库生成的主键回填到指定属性。 |
| 缓存 | 一级缓存默认为 `SESSION`，重复查询可能返回同一对象。更新或提交会清空缓存，`STATEMENT` 将范围限为单条语句。二级缓存按 namespace 跨会话共享。读写跨 namespace 时应共享缓存或关闭二级缓存，以免写入后读到旧值。多实例还须协调失效。 |
| 查询与批量写入 | 慢查询先查参数、执行计划和索引，再看锁等待、连接池。避免循环触发 N+1 查询，按事务时长控制写入批次。按 ID 降序翻页时，取小于上一页末条 ID 的记录，并按页大小限制行数。按时间翻页需加唯一 ID 区分同一时刻的记录。索引应匹配过滤和排序，XML 中的 `<` 写成 `&lt;`。 |

`<if>` 在条件成立时插入 SQL 片段。`<where>` 仅在存在筛选条件时生成 `WHERE`，并移除开头多余的 `AND` 或 `OR`。

**并发更新**　扣减量须为正。同一条 `UPDATE` 按记录标识检查当前值是否足够，再基于当前列值计算新值。按唯一标识更新时，影响一行表示成功，零行表示记录缺失或条件不满足。同一事务已有其他写入时，可抛出符合回滚规则的异常，一并回滚。依赖先前读取的状态时，可校验版本号，或在短事务中用 `SELECT … FOR UPDATE` 锁定记录。

**请求重试**　客户端超时后可复用 `Idempotency-Key`。服务端为已认证调用方与幂等键建立联合唯一约束，在同一事务内保存请求指纹、执行业务写入并保存可重放结果。重复请求触发唯一约束时，退出事务后读取原结果。同键异参可返回 409。调用外部服务时也需传递幂等键、记录状态，结果未知时查询或对账。

#### MyBatis-Plus 与 MyBatis 的区别

MyBatis-Plus 根据实体元数据生成常用单表 SQL，默认把驼峰属性映射为下划线列名。表名不符合约定时用 `@TableName` 指定，自增主键用 `@TableId` 指定 `IdType.AUTO`。

| 操作 | MyBatis | MyBatis-Plus |
| --- | --- | --- |
| 单表增删改查 | 在注解或 XML 中写 SQL。 | Mapper 继承 `BaseMapper<T>` 后可用 `selectById`、`insert`、`updateById`、`deleteById`。 |
| 筛选与排序 | `<if>` 选择条件，`ORDER BY` 排序。 | `LambdaQueryWrapper` 用 getter 定位列。`eq` 匹配等值，`ge` 匹配下限，布尔参数控制是否加入条件，`orderByDesc` 降序排列。条件对象传给 `selectList`。 |
| 分页 | 按数据库方言写分页 SQL，需要总数时另查 `COUNT`。 | 注册 `PaginationInnerInterceptor` 后，用 `selectPage` 传入 `Page` 和条件对象。`Page` 指定页码（从 1 开始）和每页条数，总数可按需查询。 |
| 联表与聚合 | 编写 `JOIN`、`GROUP BY`，结果映射到 DTO。 | 同一 Mapper 可同时使用通用 CRUD 和自定义 XML。 |

- **仓储与业务接口**　Service 管理业务规则与事务，可直接调用 Mapper。Plus 3.5.9 重构后，封装通用 CRUD 仓储可实现 `IRepository<T>`。3.5.15 中的 `CrudRepository` 为抽象类，具体子类标注 `@Repository` 并纳入扫描即可注入。已有项目也可用 `IService<T>` 和 `ServiceImpl<M, T>` 提供 `save`、`getById` 等方法。可用方法取决于注入点声明的接口。
- **Starter 与拦截器**　Boot 3 用 `com.baomidou:mybatis-plus-spring-boot3-starter`，Boot 4 用同组的 `mybatis-plus-spring-boot4-starter`（Plus 3.5.13 起），均含 MyBatis 集成依赖。分页拦截器须注册到 `MybatisPlusInterceptor`。3.5.9 起需另配匹配的解析模块，Java 17+ 可用 `mybatis-plus-jsqlparser`。
- **写入行为**　`@TableLogic` 让通用删除改写删除标记、通用查询过滤已删除行。`@Version` 配合乐观锁插件校验旧版本，业务层须检查影响行数。`@TableField` 的 `fill` 设为 `FieldFill.INSERT` 时，可配合 `MetaObjectHandler` 在插入时填充字段。

#### Spring Cloud 微服务协作

Spring Boot、Spring Cloud 发布系列（release train）和 Spring Cloud Alibaba 的版本须符合兼容表，通过 BOM 统一管理。

| 能力 | 机制与排查 |
| --- | --- |
| 发现与配置 | 服务发现按应用名查找可用实例。在 Nacos、Eureka 或部署平台核对注册信息、健康状态和端口。Nacos 还需核对命名空间和分组，同一命名空间和分组内由 dataId 标识配置。配置未生效时，查 Nacos Config 或 Spring Cloud Config 的配置标识、环境、优先级和刷新状态。 |
| 服务调用 | OpenFeign 的 `@FeignClient` 和 HTTP Service Clients 的 `@HttpExchange` 声明 HTTP 接口。Dubbo 用 `@DubboReference` 引用远程服务，Triple 配合 Protobuf IDL 可跨语言调用。调用失败依次查服务发现、连接、超时和响应。 |
| 网关 | Gateway 按路径、域名或请求头路由，也可鉴权、限流。灰度发布将部分流量分给新版本，泳道按标签或环境引导整条调用链。 |
| 容错 | LoadBalancer 选择实例，Sentinel 和 Resilience4j 提供限流、熔断。排查规则范围、触发条件和降级方式。设置调用链总超时，临时故障只重试幂等或已去重的调用。 |

OpenFeign 已进入功能完备阶段。`@Retryable` 的属性取决于注解来自 Spring Retry 还是 Spring Framework 7。

### 数据库、缓存

- **并发写入**　用数据库约束和条件更新保护业务规则。
- **旁路缓存（Cache-aside）**　读未命中时查库并回填。写入时先提交数据库事务，再删缓存。并发读仍可能回填旧值。过期时间（TTL）限制旧值存留时间，回填时校验版本可防止旧值覆盖新值。可靠发送失效通知可用事务发件箱。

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
| 到期任务 | 消息队列延时投递、Redis ZSET 按到期时间排序，或数据库按状态、到期时间和 ID 的联合索引定期扫描。用 ID、当前状态和到期时间作更新条件，检查影响行数，防止重复投递或并发操作覆盖已完成的状态变更。ZSET 还需恢复已领取但未完成的任务 |
| 周期任务 | 进程内用 `@Scheduled` 或 `ScheduledExecutorService`。批处理、集群调度可用 Quartz 或 XXL-JOB。多实例统一调度或协调领取，重试须幂等，重启补跑须持久化执行状态 |

**RabbitMQ 到期转发**　TTL + DLX 有两次投递。首次发布确认仅覆盖进入延时队列。到期转发若目标队列不可用，默认策略可能丢消息。可在源 quorum queue 配置 DLX、`dead-letter-strategy=at-least-once` 和 `overflow=reject-publish`，或定期查库补跑。

**Spring 调度**　在可扫描的配置类上用 `@EnableScheduling` 开启。`@Scheduled` 的 cron 有六个字段，首位为秒，`zone` 指定时区。`fixedDelay` 从上次结束后计时，`fixedRate` 按计划开始时间计间隔，默认时间单位为毫秒。

Boot 自动配置的平台线程调度器默认单线程，可调 `spring.task.scheduling.pool.size`。Java 21+ 开启 `spring.threads.virtual.enabled` 后，虚拟线程调度器忽略池大小，`fixedDelay` 仍共用一条调度线程。

## 约定大于配置

沿用工具或框架约定的目录、名称和类型，就能省去相应配置。

| 技术层 | 在 Java 后端项目中的职责 |
| --- | --- |
| Java SE | JDK 编译源码，JVM 执行字节码。JDBC 提供数据库访问接口。 |
| Jakarta EE | Servlet 定义请求和响应接口，Jakarta Validation 定义对象校验规则。 |
| SSM | Spring Framework 管理对象、依赖和事务，Spring MVC 处理 Web 请求，MyBatis 将 SQL 结果映射为对象。 |
| 数据访问 | Spring JDBC 简化 JDBC 调用，MyBatis-Plus 扩展 MyBatis 的单表操作。采用 JPA 时，常用 Hibernate 和 Spring Data JPA。 |
| Spring Boot | Starter 引入成组依赖，Boot 根据类路径、配置项和已有 Bean 自动装配。本章按 Boot 4.2 的 Servlet 应用核对，最低要求为 Java 17、Spring Framework 7.1 和 Servlet 6.1。 |

### 整个项目 · 源码、构建与测试

- **源码布局**　Maven 和 Gradle Java 插件都从 `src/main/java` 编译主源码，将 `src/main/resources` 打入普通 JAR。随应用发布的 Mapper XML 可放入资源目录。`src/test/java` 和 `src/test/resources` 供测试使用。
- **Maven 父项目**　`relativePath` 默认指向 `../pom.xml`，空元素跳过相对路径查找。Maven 4 还可在同一次构建中查找父项目。未找到匹配父坐标的项目时，再从仓库解析。
- **Maven 产物**　`packaging` 默认为 `jar`，构建 WAR 时指定 `war`。普通 JAR 项目执行 `mvn package` 会编译、运行单测，再生成 `target/${artifactId}-${version}.jar`。`build.directory` 改输出目录，`build.finalName` 改文件基本名。
- **Maven 测试**　Surefire 在 `test` 阶段按类名发现单测，默认模式含 `*Test`，报告写入 `target/surefire-reports/`。将 Failsafe 的 `integration-test` 和 `verify` 目标绑定到生命周期后，`mvn verify` 会运行并检查 `*IT` 等集成测试。
- **Gradle 构建**　Java 插件创建 `main` 和 `test` 两个源集，目录可在 `sourceSets` 中修改。`build` 依赖 `assemble` 和 `check`。前者通过 `jar` 生成普通 JAR，默认在 `build/libs/`。后者通过 `test` 运行单测。
- **Boot 打包**　Boot BOM 管理依赖版本。要生成 Boot 可执行 JAR，Maven 需执行 Boot 插件的 `repackage` 目标，Gradle 用 `bootJar` 任务。

### 整个应用 · 启动、扫描与配置

- **组件扫描**　`@SpringBootApplication` 启用自动配置，从启动类所在包向下扫描组件，因此启动类通常放在业务根包。单独用 `@ComponentScan` 时，默认从声明类所在包开始。
- **测试配置**　未提供主配置类或配置资源时，`@SpringBootTest` 从测试类所在包向上查找 `@SpringBootConfiguration`。嵌套的 `@Configuration` 可作为主配置，`@TestConfiguration` 用来补充测试配置。
- **配置文件**　默认读取 `application.properties`、`application.yaml` 或 `application.yml`。包内查类路径根目录及其 `config/`。包外查工作目录、`./config/` 及其一级子目录。同一位置的同名配置文件以 `.properties` 优先。
- **环境与覆盖**　按生效的 profile 读取 `application-{profile}.*`。没有激活的 profile 时使用默认 profile，通常为 `default`。默认位置中的应用配置文件按包内通用 → 包内 profile → 包外通用 → 包外 profile 依次覆盖。环境变量、JVM 系统属性和命令行参数也可覆盖文件中的配置。
- **搜索位置**　`spring.config.additional-location` 追加搜索位置，`spring.config.location` 替换默认位置。
- **Web 运行环境**　独立运行且保留 `spring-boot-starter-webmvc` 的默认依赖时，Boot 启动内嵌 Tomcat 11，注册 `DispatcherServlet`。端口默认是 `8080`，由 `server.port` 修改。MVC 与 WebFlux 的标准 Starter 同时存在时，Boot 默认选 MVC。

### Web 与数据访问 · 子系统默认行为

- **MVC 配置**　将 `WebMvcConfigurer` 注册为 Bean，可在 Boot 默认配置上追加定制。显式使用 `@EnableWebMvc` 后，由应用接管 MVC 配置，Boot 的 MVC 自动配置退让。
- **静态资源**　Boot MVC 默认用 `/**` 映射类路径下的 `META-INF/resources/`、`resources/`、`static/`、`public/` 及 ServletContext 根目录。`spring.web.resources.static-locations` 替换类路径资源位置，`spring.mvc.static-path-pattern` 改请求路径模式。
- **JDBC 与连接池**　驱动支持 JDBC 4 服务发现且运行时可见时，`DriverManager` 按 URL 选驱动，可省略 `Class.forName`。Boot 自动创建池化数据源时，优先选用类路径上的 HikariCP。没有显式连接信息时，Boot 尝试使用可用的嵌入式数据库。自行提供 `DataSource` 后，Boot 跳过默认数据源。
- **Mapper 扫描**　MyBatis Starter 能确定唯一候选数据源时，默认在 Boot 自动配置基础包及子包扫描 `@Mapper` 接口。多个数据源可用 `@Primary` 指定首选。已有 `MapperFactoryBean` 或 `MapperScannerConfigurer` 时，跳过默认扫描。
- **指定 Mapper 包**　`@MapperScan` 扫描指定包内的接口，可省略逐个标注 `@Mapper`。跨模块时，扫描范围须覆盖目标接口。MyBatis-Spring 2.0.4 起，省略包名时从声明类所在包向下扫描。
- **Mapper XML 路径**　MyBatis-Spring 用 `mapperLocations` 指定 XML 位置。使用 MyBatis Starter 时，配置键是 `mybatis.mapper-locations`。MyBatis-Plus Starter 默认读取 `classpath*:/mapper/**/*.xml`，用 `mybatis-plus.mapper-locations` 修改。

### 单个类与接口 · Bean、Mapper 与实体

- **Java 类与资源**　普通 Java 源文件可直接使用同包和 `java.lang` 中可访问的类型。普通类路径应用中，`Class.getResource` 从该类所在包解析相对路径，从类路径根解析以 `/` 开头的路径。
- **Bean 命名与作用域**　扫描到的组件默认按 JavaBeans 首字母规则从类名取名。`@Bean` 默认取方法名，可用 `name` 改名。默认作用域是 `singleton`，同一容器内同一 Bean 定义共享一个实例。通过 `@Scope` 指定 `prototype` 后，每次向容器取用时新建。
- **依赖注入**　Spring 4.3 起，唯一构造器可省略 `@Autowired`。单值依赖按类型匹配。候选有多个时，可用 `@Qualifier` 缩小范围，或用 `@Primary` 标记首选。
- **Mapper 接口**　注册接口时，MyBatis 尝试加载类路径下同包同名的 XML，`namespace` 对应接口全名。MyBatis-Plus 中，已注册的 Mapper 继承 `BaseMapper<T>` 即可使用通用单表方法，联表查询可自定义 SQL。
- **实体与表**　MyBatis-Plus 3.5.x 默认开启 `tableUnderline`，将驼峰类名转为下划线表名。单个实体可用 `@TableName` 指定表名。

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

- **Spring 事务**　启用声明式事务后，默认代理模式下，经过代理调用的 `@Transactional` 方法才会应用自身的事务规则。默认传播方式 `REQUIRED` 加入已有事务，无事务时新建。`RuntimeException` 或 `Error` 传出时默认回滚。
- **SQL 方法**　Mapper XML 的语句 `id` 对应接口方法名。单个普通对象参数未标 `@Param` 时，可按属性名取值。多个普通参数可用从 1 开始的 `paramN`，也可用 `@Param` 命名。

### 单个属性 · 命名、绑定与列映射

- **JavaBeans**　属性名由公开 getter 或 setter 推导，可与字段名不同。去掉前缀后，首字母通常小写。前两个字母均大写时保留原样。`boolean` 的读方法可用 `is` 或 `get`，`Boolean` 用 `get`。
- **Boot 配置绑定**　`@ConfigurationProperties` 类型通过扫描或显式注册成为 Bean 后，按前缀绑定配置。短横线分词的配置键可绑定到驼峰属性。
- **MyBatis 结果映射**　`autoMappingBehavior` 默认为 `PARTIAL`。简单结果映射中，未显式映射的列按名匹配属性。嵌套结果默认不自动映射属性，可在对应 `resultMap` 上用 `autoMapping` 单独开启。原生 MyBatis 默认关闭 `mapUnderscoreToCamelCase`，下划线列名可通过列别名或开启此项匹配驼峰属性。
- **MyBatis-Plus 字段**　3.5.x 默认开启 `mapUnderscoreToCamelCase`，驼峰属性对应下划线列名。`@TableField` 可指定列名，`exist = false` 排除非表字段。Lambda 查询沿用字段映射。
- **MyBatis-Plus 主键**　未标 `@TableId` 时，默认识别 `id` 属性。插入时，空的 `Long` 主键默认由 `ASSIGN_ID` 赋值。主键由数据库自增时，将 `@TableId` 的 `type` 设为 `IdType.AUTO`。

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

## 名词解析

### 常见库、组件与运维术语

| 名称 | 用途 |
| --- | --- |
| Lombok、MapStruct | Lombok 生成 getter、构造器等成员。MapStruct 在编译期生成模型转换代码。通过 `import` 区分 MapStruct 和 MyBatis 的 `@Mapper` |
| Hutool、Guava | Hutool 提供日期和 I/O 工具，Guava 提供不可变集合和缓存 |
| EasyExcel、FreeMarker | EasyExcel 读写 Excel，官方仓库于 2025 年归档。FreeMarker 用 `${...}` 插值渲染邮件、文档或页面 |
| Hessian、OkHttp | Hessian 是二进制序列化协议，OkHttp 是 HTTP 客户端 |
| MinIO、对象存储 | 按 bucket 和 object key 定位文件。MinIO 提供 S3 兼容接口，可签发临时访问 URL |
