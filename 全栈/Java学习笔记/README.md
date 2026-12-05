# Java学习笔记

## 目录

| 学习路径 | 阅读顺序 |
| --- | --- |
| 入门 | [认识 Java](#java-概览) → [用 JDK 21 跑第一个程序](#环境配置与运行) |
| 语言 | [类型和值](#基本类型与引用类型) → [控制流](#语句表达式与控制流) → [面向对象](#面向对象) → [异常与资源关闭](#异常处理try-catch-finallythrowthrows) |
| 常用 API | [泛型](#泛型) → [集合与 Stream](#集合与-stream) → [时间与 I/O](#时间文本与-io) → [并发](#多线程与共享状态) |
| 读框架代码 | [注解与反射](#注解反射) → [Spring 容器与代理](#spring-framework-核心容器) |
| 写后端 | [构建与依赖](#构建与依赖管理) → [JDBC](#jdbc-与数据库访问演进) → [跟着订单学 Spring Boot](#spring-boot-学习顺序) |
| 看系统协作 | [微服务调用](#spring-cloud-微服务协作) → [缓存](#数据库缓存) → [消息与延时关单](#消息队列) → [定时调度](#定时任务) |
| 查问题 | [后端排障](#后端排障速查) · [测试回归](#测试与回归) · [常见库](#常见库组件与运维术语) |

[Java 21 语言规范](https://docs.oracle.com/javase/specs/jls/se21/html/index.html) · [Java SE 21 API](https://docs.oracle.com/en/java/javase/21/docs/api/index.html) · [廖雪峰 Java 教程](https://liaoxuefeng.com/books/java/introduction/index.html) · [韩顺平 Java 入门视频](https://www.bilibili.com/video/BV1fh411y7R8)

## Java 概览

### 版本演进

| 写法 | 含义 |
| --- | --- |
| J2SE 1.2～1.4、J2SE 5.0 | 旧称。Java 6 起称 Java SE |
| Java 8、JDK 1.8、`1.8.0_202`、8u202 | 同属 Java 8，后两者是第 202 号更新 |
| Java 9 及以后 | 整数为主版本，如 `21.0.11` 属于 21 |

Oracle 的长期支持版本有 8、11、17、21、25。各发行商支持期不同。[Oracle 支持路线图](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) · [JDK 下载](https://www.oracle.com/java/technologies/downloads/)

### 平台体系

| 平台 | 用途 |
| --- | --- |
| Java SE | 标准版，含语言、JVM、标准库 |
| Java EE / Jakarta EE | 企业规范，如 Servlet、Persistence、Validation。Java EE 演进为 Jakarta EE。[Jakarta EE 规范](https://jakarta.ee/specifications/) |
| Java ME | 资源有限的嵌入式与移动设备。[Java ME](https://www.oracle.com/java/technologies/javameoverview.html) |

### 运行体系：JDK / JRE / JVM

| 名称 | 职责 |
| --- | --- |
| JDK | 运行环境和 `javac`、`java`、`jar`、`javadoc`、`jcmd` 等工具。JDK 9 起可用 `jshell` |
| JRE | JVM 和运行所需类库，旧项目常单装 Java 8 JRE |
| JVM | 执行字节码。HotSpot 用 JIT 编译热点，用 GC 回收不可达对象 |

`javac` 将 `.java` 编译为 `.class`，类路径指定查找类和资源的目录与 JAR。跨平台运行需兼容字节码、依赖和本地组件。[JVM 规范](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html)

类先**加载**定义，再**链接**（验证、准备静态字段默认值、解析符号引用，可延后解析），最后在需要时[初始化](#类对象构造器与初始化)。类型身份取决于二进制名与定义类加载器。[类的生命周期](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-5.html)

| 报错 | 先查 |
| --- | --- |
| `ClassNotFoundException` | `Class.forName` 等找不到类，核对类名与运行时类路径 |
| `NoClassDefFoundError` | 缺失运行时依赖或该类此前初始化失败 |
| `ExceptionInInitializerError` | 静态字段初始化器或静态块中的根因 |
| `UnsupportedClassVersionError` | JDK 能否运行此版本字节码 |
| `NoSuchMethodError` | 运行时依赖版本与编译期是否一致 |

### 环境配置与运行

把以下代码存为 UTF-8 的 `Hello.java`。两条运行路径都输出 `你好，Ada`。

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

`-d out` 生成 `out/demo/Hello.class`，`-cp out` 从 `out` 查找 `demo.Hello`。JDK 11 起可直接执行 `java Hello.java Ada`。为 Java 8 编译时，`javac --release 8` 约束语法、字节码和标准库 API。[javac 手册](https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html) · [Java 启动器手册](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html)

| 环境 | 核对方法 |
| --- | --- |
| Shell | `JAVA_HOME` 指向 JDK，`PATH` 优先查 `$JAVA_HOME/bin`。用 `java -version`、`javac -version` 核对 |
| macOS | `/usr/libexec/java_home -V` 列出已注册 JDK，`/usr/libexec/java_home -F -v 21` 查 JDK 21 路径 |
| SDKMAN! | `sdk list java` 查版本，`sdk install java <版本>` 安装，`sdk use java <版本>` 切换，`sdk default java <版本>` 设默认版本 |
| IDE 与 Maven | 查 IDEA 项目 SDK、Cursor 的 `java.configuration.runtimes`、`./mvnw -v` 或 `mvn -v` |

两个 IDE 共用输出目录时可能互相覆盖 `.class`，可关 Cursor 的 `java.autobuild.enabled`。热替换见[构建与依赖管理](#构建与依赖管理)。

## Java SE 基础

### 基本类型与引用类型

变量和表达式有编译期类型。类、接口、数组和类型变量可声明为可空引用。

| 基本类型 | 定义 | 包装类 |
| --- | --- | --- |
| `byte`、`short`、`int`、`long` | 8、16、32、64 位有符号整数 | `Byte`、`Short`、`Integer`、`Long` |
| `float`、`double` | IEEE 754 binary32、binary64 | `Float`、`Double` |
| `char` | 16 位无符号 UTF-16 代码单元 | `Character` |
| `boolean` | `true` 或 `false`，宽度由实现决定，与数值类型无转换 | `Boolean` |

引用用 `==` 比身份，按值比较用 `equals`，可空时用 `Objects.equals`。重写 `equals` 要同时重写 `hashCode`。相等对象哈希值相同，允许冲突。`equals` 须自反、对称、传递、一致，且与 `null` 比较为 `false`。作 `HashMap` 键时，参与比较的字段须稳定。[类型和变量](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html) · [Object 契约](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Object.html) · [Map API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Map.html)

#### 数值转换与浮点数

- 十进制整数默认 `int`，小数默认 `double`，用 `1L` 和 `1.0F` 指定 `long`、`float`。
- 拓宽沿 `byte → short → int → long → float → double`，`char` 可拓宽到 `int` 及其后各类型。`int → float`、`long → float/double` 可能损失精度。整数收窄保留低位，`(short) 32768` 得 `-32768`。
- 二元算术依次择 `double`、`float`、`long`、`int`，移位结果由左操作数提升后的类型决定。`byte b = 127` 可收窄范围内的整型常量，传参无此特例。`b += 1` 隐式收窄，`b = b + 1` 的 `int` 结果无法直接赋给 `byte`。
- `5 / 2` 得 `2`，`5 / 2.0` 得 `2.5`。整数除零抛 `ArithmeticException`，浮点除零可得无穷大或 `NaN`，用 `Double.isNaN` 检测后者。`+0.0 == -0.0` 成立，`Double.compare` 能区分它们。
- 整数加减乘溢出会回绕，可用 `Math.addExact` 等检测。金额可用 `new BigDecimal("0.1")`，必要时为除法指定舍入。`equals` 比较数值与标度，`compareTo` 只看数值，如 `0.1` 与 `0.10`。[数值转换](https://docs.oracle.com/javase/specs/jls/se21/html/jls-5.html) · [BigDecimal API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/math/BigDecimal.html)

#### 包装类型和字符串

- 装箱把基本值变成包装对象，拆箱取回基本值，对 `null` 抛 `NullPointerException`。`Integer.parseInt("123")` 得 `int`，`Integer.valueOf("123")` 得 `Integer`。
- `Integer.valueOf(int)` 至少缓存 `-128` 到 `127`。比较两个包装值用 `equals`，`boxed == 10` 会拆箱。无结果的泛型可用 `Callable<Void>`，`void.class` 等于 `Void.TYPE`。[Integer API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Integer.html)
- 单引号写 `char`，双引号写 `String`。`"sum=" + 1 + 2` 得 `"sum=12"`，`"sum=" + (1 + 2)` 得 `"sum=3"`。字符串不可变，循环追加可用 `StringBuilder`。
- `"\n"` 含换行，`"\\n"` 含反斜杠和 `n`。源码先处理 `\uXXXX`。Java 15 起的文本块以 `"""` 加换行开头。[词法结构](https://docs.oracle.com/javase/specs/jls/se21/html/jls-3.html)
- `length()` 数代码单元，`codePointCount` 数 Unicode 码点。`"😀".length()` 为 2，码点数为 1。[String API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/String.html)

#### 变量、值、引用与内存

| 变量 | 初始值或归属 |
| --- | --- |
| 局部变量 | 块级作用域内，读前须赋值 |
| 方法、构造器、Lambda、`catch` 参数 | 进入时绑定值 |
| 实例字段、数组元素 | 属于对象，默认值为数值零、`'\u0000'`、`false` 或 `null` |
| 静态字段 | 运行时类型共享，默认值同上 |

变量作用域和对象生命周期各自独立。局部变量遮蔽字段时用 `this.name`。重叠作用域中的局部变量不能同名，嵌套类型可另行声明。[默认值与变量](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html#jls-4.12) · [名字与作用域](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html#jls-6.4)

JVM 用栈帧描述调用与局部变量，用堆描述对象与数组。基本值也可存于字段和数组中。HotSpot 的逃逸分析与标量替换可消除实际分配。[JVM 运行时数据区](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html#jvms-2.5) · [HotSpot 优化](https://docs.oracle.com/en/java/javase/21/vm/java-hotspot-virtual-machine-performance-enhancements.html)

方法按值传参。引用副本仍指向同一对象，重绑形参只改副本。返回对象也传引用值。

Java 10 起，`var` 推断局部变量的静态类型，含循环和资源变量。`var x = null` 与 `var a = {1, 2}` 无法推断，后者可写 `var a = new int[]{1, 2}`。字段、方法形参和返回类型须显式声明。Java 11 起 Lambda 形参可写 `var`，如 `(var x) -> x.length()`。[局部变量声明](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.4) · [Lambda 表达式](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.27)

#### 数组

- `int[] nums = {10, 20, 30};` 声明数组，`nums = new int[3];` 换成填默认值的新数组。数组长度固定，用 `nums.length` 读取，下标从 0 开始。
- `new int[3][]` 只创建外层，初始元素为 `null`，内层长度可不同。`clone()`、`Arrays.copyOf` 浅复制，内层引用仍共享。`System.arraycopy` 按范围复制到已有数组。用 `Arrays.equals` 比元素，嵌套数组用 `Arrays.deepEquals`。
- `Object[] items = new String[2];` 可编译，写 `items[0] = 1;` 会抛 `ArrayStoreException`。稀疏矩阵可只存形状与非零项 `(行, 列, 值)`。[数组规范](https://docs.oracle.com/javase/specs/jls/se21/html/jls-10.html)

#### 常量、事实不可变与 `final`

- `final` 变量只能赋值一次。`final List<String>` 固定引用，状态保护还需考虑可变组件。`List.copyOf` 固定列表结构，内部元素可能仍可变。[List API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/List.html)
- 常量表达式初始化的 `final` 基本类型或字符串是编译期常量。`public static final int LIMIT = 3` 可被内联，变更后要重编译调用方。
- 空白 `final` 没有初始化器。静态字段可在静态块赋值，实例字段可在实例块或构造器赋值，每条正常构造路径都须赋值。
- Lambda、局部类和匿名类只可捕获 `final` 或 effectively final 的外部局部变量与参数。`int limit; if (ok) limit = 10; else limit = 20;` 的每条路径只有一次赋值。外部字段按成员规则访问。[final 变量](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html#jls-4.12.4)

### 语句、表达式与控制流

- 条件用 `boolean`。`&&` 和 `||` 短路，可写 `name != null && !name.isBlank()`。
- `break` 退出循环或 `switch`，`continue` 进入下一轮。赋值、自增减、调用和对象创建可独立成句。
- 增强 `for` 遍历数组与 `Iterable`。`Map` 可遍历 `entrySet()` 等视图。重绑循环变量只改局部值。删除集合元素可用支持删除的 `Iterator.remove()`，或先收集再删除。
- 常量 `switch` 支持 `byte`、`short`、`char`、`int` 及包装类、字符串和枚举。冒号分支可贯穿，箭头分支独立执行。Java 14 起 `switch` 表达式须穷尽，箭头块用 `yield` 产生值。类型分支见[密封类型与模式匹配](#密封类型与模式匹配)。[switch 规则](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.11)

### 方法

- 签名看方法名、形参类型、类型形参。重载无法靠返回类型、参数名、访问级别或 `throws` 区分。
- `void` 可用 `return;` 提前结束。有返回类型的方法要返回兼容值，或以抛异常等方式结束。静态方法宜用类名调用。
- 编译期按固定参数且不装拆箱、固定参数且允许装拆箱、可变参数的顺序匹配，首个有候选的阶段取最具体方法。`m(String)` 与 `m(Integer)` 并存时，`m(null)` 有歧义。重载也可提供默认参数行为。
- `int... nums` 放在末尾，方法内是 `int[]`。传数组走固定参数匹配。`sum()` 收到空数组，`sum((int[]) null)` 收到 `null`。[方法声明](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.4) · [重载解析](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.12.2)

#### Javadoc

| 标签 | 内容 |
| --- | --- |
| `@param`、`@return` | 参数约束、返回语义、可空性。`void` 省略 `@return` |
| `@throws` | 抛异常的条件 |
| `@see`、`{@link ...}` | 关联类型、方法、文档 |
| `@since`、`@deprecated` | 引入版本、弃用理由、替代方案。弃用同时标 `@Deprecated` |
| `@apiNote`、`@implSpec`、`@implNote` | 用法、实现约束、实现细节。须注册自定义标签 |

用 `javadoc -d docs UserRepository.java` 或构建工具生成。[Javadoc 手册](https://docs.oracle.com/en/java/javase/21/docs/specs/man/javadoc.html)

### 面向对象

#### 类、对象、构造器与初始化

实例字段和方法属于对象，静态成员属于类。类体可声明成员类型。构造器与类同名，无返回类型且不被继承，`new` 得到新对象的引用。`this.field` 选本对象字段，`super.field` 或 `super.method()` 选父类成员。

- 普通类未写构造器时才生成默认构造器。`this(...)` 委托本类构造器，`super(...)` 调父类构造器。除 `Object` 外，省略时默认调用 `super()`，须确保它可访问。
- JDK 21 的显式构造器调用须为首条语句。Java 25 起允许先校验、计算参数或在限制下给本类无初始化器的实例字段赋值。[Java 25 构造器规则](https://docs.oracle.com/en/java/javase/25/language/flexible-constructor-bodies.html)
- `new Child()`、调用自身静态方法、读取非常量静态字段可触发类初始化。先处理自身静态常量，再初始化父类与声明默认方法的父接口，最后按源码顺序运行其余静态初始化。读取编译期常量或 `Child.class` 不触发类初始化。[类初始化](https://docs.oracle.com/javase/specs/jls/se21/html/jls-12.html#jls-12.4)
- 实例先填继承链的字段默认值。JDK 21 从父到子逐层按源码顺序执行实例字段初始化器和实例块，再执行构造器余下语句。`this(...)` 委托时本层初始化器只执行一次。父构造器调用可重写方法时，子类字段可能仍是默认值。构造器可用 `return;` 提前结束。[实例初始化](https://docs.oracle.com/javase/specs/jls/se21/html/jls-12.html#jls-12.5)

#### 包、`import` 与访问控制

- `package com.example.order;` 定义包访问边界，子包独立。具名包无法引用默认包类型。常规 `javac` 工程中，源码最多声明一个公开顶级类型，文件名须同名。测试可声明同包访问包级 API。
- `import java.util.List;` 引入简单名，`import static java.lang.Math.PI;` 引入静态成员。普通编译单元隐式导入 `java.lang.*`，`包名.*` 只查该包，歧义用全名解决。Java 25 正式支持 `import module java.base;`。[包与模块](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html) · [Java 25 模块导入](https://docs.oracle.com/en/java/javase/25/language/module-import-declarations.html)

| 修饰符 | 顶级类型 | 成员或构造器 |
| --- | --- | --- |
| `public` | 可用 | 所属类型可访问，跨命名模块还须模块可读且包已导出 |
| `protected` | 不可用 | 同包或跨包子类。跨包访问实例成员时，接收者类型须是该子类或其下级类型 |
| 省略 | 包访问 | 同包可访问 |
| `private` | 不可用 | 声明所在顶级类型内可访问，含嵌套类型 |

导入只影响编译期名称解析，访问还受上表、模块和类加载边界约束。跨包子类可用 `super(...)` 调用 `protected` 构造器，直接 `new Parent(...)` 无权限，匿名子类采用独立规则。[访问控制](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html#jls-6.6)

#### 封装、继承与多态

封装用 `private` 字段和带校验的公开操作维护对象约束。继承表达 is-a，组合表达 has-a。类单继承，可实现多个接口。`private` 成员不参与继承。

| 同名场景 | 选择方式 |
| --- | --- |
| 重载 | 编译期按实参和[重载规则](#方法)选签名 |
| 重写 | 编译期确定可调用声明，运行期按实际对象选实例方法 |
| 字段或静态方法隐藏 | 按接收者的编译期类型或类型名选成员 |

`@Override` 校验重写。返回类型和受检异常可收窄，访问权限可放宽。`private` 方法和构造器无重写关系，`final` 方法禁止重写或隐藏。[重写规则](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.4.8)

`java DispatchDemo.java` 依次打印 `child`、`parent`。

```java
public class DispatchDemo {
    static class Parent {
        String name = "parent";
        String speak() { return "parent"; }
    }

    static class Child extends Parent {
        String name = "child";
        @Override String speak() { return "child"; }
    }

    public static void main(String[] args) {
        Parent p = new Child();
        System.out.println(p.speak());
        System.out.println(p.name);
    }
}
```

子类赋给父类型变量是向上转型。向下转型可能抛 `ClassCastException`，静态类型不可能兼容时编译失败。Java 16 起可用 `if (animal instanceof Dog dog) { dog.bark(); }`，`null` 不匹配。静态类型能保证泛型实参时也可匹配具体参数类型，例如对 `List<Integer>` 检查 `items instanceof ArrayList<Integer>`。[instanceof 规则](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.20.2)

#### 抽象类、接口与 Lambda

| | 抽象类 | 接口 |
| --- | --- | --- |
| 用途 | 共享状态、构造与实现 | 定义行为契约 |
| 继承 | 单继承，可实现多个接口 | 可扩展多个接口 |
| 字段与构造 | 可有实例字段和构造器 | 字段隐式 `public static final`，须初始化 |
| 方法 | 抽象、实例、静态方法 | 隐式 `public` 的抽象方法、`default`、`static`，Java 9 起可有私有方法 |
| 实例化 | 具体子类 | 实现类、匿名类。函数式接口可用 Lambda 或方法引用 |

具体类补齐抽象方法。默认方法冲突时，类方法与更具体的接口优先。否则重写，并可用 `直接父接口.super.方法()` 指定实现。[接口方法继承](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html#jls-9.4.1)

函数式接口只有一个抽象方法契约，使用 `@FunctionalInterface` 验证。计数排除与 `Object` 的 `public` 实例方法同签名的方法，且接口不可为 `sealed`。`Runnable` 表示无参任务，`Function<String, Integer>` 可接收 `x -> x.length()` 或 `String::length`。`Predicate` 和 `Consumer` 分别用于 Stream 的过滤与消费。[集合与 Stream](#集合与-stream) · [函数式接口](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html#jls-9.8)

| 方法引用 | 参数来源 |
| --- | --- |
| `this::handle`、`obj::handle`、`super::handle` | 接收者已绑定，接口参数传给方法 |
| `Integer::valueOf` | 接口参数传给静态方法 |
| `String::length` | 首个参数是接收者 |
| `ArrayList::new`、`String[]::new` | 构造参数或数组长度 |

`obj::handle` 创建时求值，为空立即抛异常。`x -> obj.handle(x)` 执行时访问接收者。Lambda 沿用外围的 `this`，匿名类有自己的 `this`。[方法引用求值](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.13.3) · [Lambda 作用域](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.27.2)

#### 嵌套类型、局部类型与匿名类

| 类型 | 使用方式 |
| --- | --- |
| 非静态成员类 `Inner` | `outer.new Inner()`，内部用 `Outer.this` |
| 静态成员类 `Nested` | `new Outer.Nested()` |
| 成员接口、枚举、注解接口、记录 | 隐式 `static`，用 `Outer.Type` |
| 普通局部类 | 作用域内 `new Local()`，可捕获局部值及可用的外部实例 |
| 局部普通接口、枚举、记录 | 隐式 `static`，无局部捕获。注解接口须在顶级或类型体内声明 |
| 匿名类 | `new Runnable() { public void run() { ... } }`，可捕获局部值及可用的外部实例 |

局部捕获遵循 [final 规则](#常量事实不可变与-final)。[内部类](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.1.3) · [局部类和接口](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.3)

#### 关键字修饰符

| 修饰符 | 用途 |
| --- | --- |
| `static` | 成员属于类型 |
| `abstract`、`final` | 留待具体类实现，或限制继承和重写 |
| `sealed`、`permits` | 限定直接子类型，见[密封类型与模式匹配](#密封类型与模式匹配) |
| `volatile`、`synchronized` | 字段可见性、方法或同步块互斥 |
| `transient` | 字段跳过默认对象序列化 |
| `native` | 方法由 JNI 等机制实现 |

修饰符不可重复。`final` 字段不能同时为 `volatile`。`abstract` 方法不能同时为 `private`、`static`、`final`、`native`、`synchronized` 或 `strictfp`。Java 17 起始终使用严格浮点语义。[类和修饰符](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html) · [浮点表达式](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.4)

#### 枚举

- `enum Status { NEW, PAID }` 中常量用 `==` 比较。`values()` 按声明顺序返回，`valueOf("PAID")` 精确匹配，错误名称抛 `IllegalArgumentException`。
- 枚举隐式继承 `Enum<本枚举>`，可实现接口，带字段、私有构造器与泛型方法。常量可带业务码如 `PAID("P")`，也可用独立类体重写行为，所属类型用 `getDeclaringClass()` 获取。
- 持久化宜用稳定业务码。`ordinal()` 取声明顺序，`name()` 取常量名，`toString()` 可供展示。枚举集合和映射可用 `EnumSet<Status>`、`EnumMap<Status, V>`。[枚举类规范](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.9) · [Enum API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Enum.html)

#### 记录 record

Java 16 起可用 `record Point(int x, int y) {}`，自动生成访问器、规范构造器与按组件计算的 `equals`、`hashCode`、`toString`。记录隐式为 `final`，可实现接口、声明泛型与静态成员，实例字段由组件定义。

紧凑构造器处理参数，由编译器写入字段。其他构造器通过 `this(...)` 委托规范构造器。下例导入 `java.util.List`。

```java
record Team(String name, List<String> members) {
    Team {
        name = name.strip();
        members = List.copyOf(members);
    }

    Team(String name) { this(name, List.of()); }
}
```

记录是浅不可变的。`Team` 用 [List.copyOf](#常量事实不可变与-final) 固定列表结构。其他可变组件也要考虑输入和输出的防御性复制。数组组件默认按引用比较，按内容比较时须同时调整 `equals`、`hashCode`。[记录类规范](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.10)

#### 密封类型与模式匹配

- Java 17 起，`sealed` 与 `permits` 限定直接子类型。同源文件可省略 `permits`。直接子类型须同命名模块，未命名模块则须同包，并标记为 `final`、`sealed` 或 `non-sealed`。记录和枚举可隐式满足，`non-sealed` 重新开放分支。[密封类型](https://docs.oracle.com/en/java/javase/21/language/sealed-classes-and-interfaces.html)
- Java 21 可写 `obj instanceof Point(int x, int y)`，记录模式用访问器读取组件，支持嵌套解构。模式 `switch` 支持引用类型与 `case null`，`null` 无匹配会抛 `NullPointerException`。具体模式与带 `when` 的模式须排在覆盖它们的分支前。分支覆盖全部允许的子类型时可省略 `default`。[记录模式](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.30.1.2) · [switch 模式匹配](https://docs.oracle.com/en/java/javase/21/language/pattern-matching-switch.html)

JDK 21 类体片段。`label(new Paid(120))` 返回 `已付 120 分`。

```java
sealed interface Payment permits Pending, Paid {}
record Pending() implements Payment {}
record Paid(long cents) implements Payment {}

static String label(Payment payment) {
    return switch (payment) {
        case null -> "无状态";
        case Pending p -> "待支付";
        case Paid(long cents) when cents == 0 -> "免费";
        case Paid(long cents) -> "已付 " + cents + " 分";
    };
}
```

### 异常处理：`try-catch-finally`、`throw`、`throws`

`Error`、`RuntimeException` 及子类属于非受检异常，其余 `Throwable` 须捕获或声明。`throw` 抛异常，`throws` 声明可传播的异常。可继承 `Exception` 定义受检异常，继承 `RuntimeException` 定义非受检异常。[编译期异常检查](https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html#jls-11.2)

- 静态初始化器不能传播受检异常。具名类的实例初始化器若传播受检异常，须显式声明构造器，且每个都声明兼容异常。
- `catch` 从具体到一般排列。`catch (IOException | SQLException e)` 共用处理逻辑，候选类型须无继承关系。转换为领域异常时把原异常保留为 `cause`。
- `finally` 通常在返回或抛异常前执行。块中的 `return` 或 `throw` 会覆盖先前结果，JVM 直接终止时可跳过。

| 异常 | 先查 |
| --- | --- |
| `NullPointerException` | 空引用访问、数组、拆箱 |
| `ArrayIndexOutOfBoundsException` | 下标和长度 |
| `ClassCastException` | 实际类型能否转成目标类型 |
| `NumberFormatException` | 文本格式 |
| `IllegalArgumentException` / `IllegalStateException` | 参数约束 / 对象状态 |
| `UnsupportedOperationException` | 对象是否支持此操作，如只读列表增删 |
| `ArithmeticException` | 整数除零、精确计算约束 |

#### 资源关闭 try-with-resources

`AutoCloseable` 按声明逆序关闭，后续资源打开失败也会关闭已打开的资源。主体与关闭都失败时，用 `getSuppressed()` 取关闭异常。Java 9 起可引用已有 `final` 或 effectively final 的资源变量。文件和 JDBC 连接都用到此规则。[资源关闭语义](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.20.3) · [I/O](#时间文本与-io) · [JDBC](#jdbc-与数据库访问演进)

下例读首行后关闭文件，空文件返回 `null`。导入 `java.io`、`java.nio.file` 的对应类型及 `java.nio.charset.StandardCharsets`。

```java
String firstLine(Path path) throws IOException {
    try (BufferedReader reader = Files.newBufferedReader(path, StandardCharsets.UTF_8)) {
        return reader.readLine();
    }
}
```

### 常用 API 与进阶主题

#### 泛型

`List<String>` 把元素限定为 `String`。`E`、`T`、`K` / `V` 常指元素、类型、键和值。

##### 类型形参、边界与推断

- `class Box<T>`、`interface Repository<T, ID>`、`record Pair<K, V>(K key, V value) {}` 声明类型形参。`static <T> T first(List<T> xs)`、`<T> Box(T value)` 声明方法、构造器各自的形参，record 的规范构造器除外。
- `<T extends Number & Comparable<T>>` 的类上界放首位。实参可用引用类型或 `?`，如 `Integer`、`int[]`。枚举、注解接口、匿名类及 `Throwable` 的子类不能声明类型形参。
- `<>` 根据目标类型和实参推断。`var names = new ArrayList<>()` 缺少类型线索，得到 `ArrayList<Object>`。[泛型类型](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html#jls-4.4) · [类的类型参数](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.1.2)

##### 不变性、通配符与 PECS

不变性阻止把 `List<Integer>` 赋给 `List<Number>` 后写入 `Double`。PECS 用 `extends` 读、`super` 写，命名形参关联多个位置。

| 参数类型 | 读取 | 可写入 |
| --- | --- | --- |
| `List<T>` | `T` | 与 `T` 兼容的值 |
| `List<?>` | `Object` | 仅 `null` |
| `List<? extends Number>` | `Number` | 仅 `null` |
| `List<? super Integer>` | `Object` | `Integer` 或 `null` |

实现可拒绝 `null`，可修改性见[集合与 Stream](#集合与-stream)。不同的 `?` 可以指不同类型。交换同一 `List<?>` 的元素，可用接收 `List<T>` 的方法捕获类型。[通配符](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html#jls-4.5.1) · [捕获转换](https://docs.oracle.com/javase/specs/jls/se21/html/jls-5.html#jls-5.1.10)

放入类体并导入 `java.util.List`。可向可修改的 `List<Number>` 追加 `List<Integer>`。

```java
static <T> void appendAll(List<? extends T> source, List<? super T> target) {
    target.addAll(source);
}
```

##### 类型擦除与常见限制

`List<String>` 擦除为 `List`，类型变量擦除为最左上界，无界 `T` 擦除为 `Object`。编译器插入必要的强转和桥接，如让 `String get()` 覆盖擦除后的 `Object get()`。

- `m(List<String>)` 和 `m(List<Integer>)` 擦除后签名相同。`new T()`、`T.class`、`List<String>.class` 无效。
- 对 `Object` 可用 `instanceof List<?>`。列表数组可用 `new List<?>[10]`，创建泛型实例可用 `new Box<>()`。
- 原始类型、未检查的强转和泛型可变参数可能造成堆污染，如整数混入 `List<String>` 后读取才抛 `ClassCastException`。[反射](#反射reflection)可读泛型声明，通常无法恢复实例的类型实参。[类型擦除](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html#jls-4.6)

#### 集合与 Stream

| 需求 | 实现与用法 |
| --- | --- |
| 按下标、有重复 | `ArrayList`，用 `new ArrayList<>(source)` 创建可修改副本 |
| 去重 | `HashSet` 无顺序保证，`LinkedHashSet` 保留插入顺序，`add` 返回是否新增 |
| 按键查值 | `HashMap`、`LinkedHashMap` 或按键排序的 `TreeMap`，`put` 替换同键旧值，用 `entrySet()` 成对读取 |
| 队列或栈 | `ArrayDeque` 拒绝 `null`。队列用 `offer`、`poll`、`peek`，栈用 `push`、`pop` |
| 控制列表改动 | `Arrays.asList` 固定大小，与数组共享元素。`Collections.unmodifiableList` 是只读视图。`List.of`、`List.copyOf` 返回不可修改列表并拒绝 `null` |

哈希键见[相等性约定](#基本类型与引用类型)。`TreeSet` / `TreeMap` 按比较结果 `0` 判同一项，如 `BigDecimal` 的 `1.0` 和 `1.00`。比较需可传递，通常与 `equals` 一致。[List API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/List.html) · [Comparable API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Comparable.html)

- `filter`、`map`、`distinct` 惰性执行，终结操作触发计算，重算需新建流。`peek` 可能被优化掉。避免修改数据源，尤其别让并行流写入共享容器。并行归约需结合律。
- `Stream.toList()`（Java 16+）保留已有顺序，结果不可修改。`Collectors.toList()` 也不保证可修改，可显式用 `toCollection(ArrayList::new)`。`toMap` 遇重复键默认抛错，可传合并函数。每键多项用 `groupingBy`。[Stream API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Stream.html) · [Collectors API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Collectors.html)

运行 `java OrderSummary.java`，从已付款订单提取去重的用户 ID，输出 `[9, 7]`。

```java
import java.util.List;

public class OrderSummary {
    record Order(long userId, boolean paid) {}

    public static void main(String[] args) {
        var orders = List.of(new Order(7, false), new Order(9, true),
                new Order(7, true), new Order(9, true));
        var userIds = orders.stream().filter(Order::paid).map(Order::userId).distinct().toList();
        System.out.println(userIds);
    }
}
```

#### 时间、文本与 I/O

- `LocalDate` 表示日期，`LocalDateTime` 表示无时区当地时间，`Instant` 表示时刻。例如 `2025-01-01T16:30:00Z` 用 `instant.atZone(ZoneId.of("Asia/Shanghai")).toLocalDate()` 转为 `2025-01-02`。跨夏令时 `ZonedDateTime.plusDays(1)` 按日历加一天，`Duration.ofHours(24)` 是固定时长。测试可用 `Clock.fixed(...)`。[java.time API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/package-summary.html)
- 用 `Path` 表示路径。二进制用字节流，文本用 `Reader` / `Writer` 并明确编码，如 `StandardCharsets.UTF_8`。小文件可用 `Files.readString`，大文件用 `Files.newBufferedReader` 或 `Files.lines` 逐行读，用 [try-with-resources](#资源关闭-try-with-resources) 关闭。[Files API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html)

#### 多线程与共享状态

| 需求 | API 或规则 |
| --- | --- |
| 提交任务 | `Runnable` 无返回值，`Callable<V>` 有结果且可抛受检异常，`ExecutorService.submit` 返回 `Future` |
| 关闭与取消 | `shutdown()` 停止接单，`awaitTermination` 等退出，JDK 21 可用 try-with-resources 等任务结束。取消靠任务响应中断，无法向上抛 `InterruptedException` 时通常恢复中断标记 |
| 可见性 | 写 `volatile` 字段 happens-before 后续读，同一监视器解锁 happens-before 后续加锁。`Future.get()` 返回后可见任务中的操作 |
| 原子性 | `volatile count++` 仍可能丢更新，计数用 `AtomicInteger.incrementAndGet()`，检查余额再扣款等多步操作用同一把锁 |
| 定时 | 进程内用 `ScheduledExecutorService`，日历时间和跨实例协调见[定时任务](#定时任务) |

JDK 21 可用 `Executors.newVirtualThreadPerTaskExecutor()` 为每个任务开虚拟线程，适合阻塞 I/O。[连接池](#jdbc-事务与连接池)或 `Semaphore` 可限并发，CPU 密集任务仍受核数限制。JDK 21 在 `synchronized` 内阻塞会占住载体线程，JDK 24 的 JEP 491 解除了多数此类限制。[ExecutorService API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/ExecutorService.html) · [Java 内存模型](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html#jls-17.4.5) · [JEP 444](https://openjdk.org/jeps/444) · [JEP 491](https://openjdk.org/jeps/491)

### 注解、反射

读完注解和反射，可接着看 [Spring 核心容器](#spring-framework-核心容器)如何注册组件、注入依赖和创建代理。

#### 注解（Annotation）

注解用于编译检查（如 `@Override`）、代码生成和运行期配置。用 `@interface` 声明，元素无参、可用 `default`，支持基本类型、`String`、`Class`、枚举、注解及其一维数组。仅填 `value` 可写 `@Label("用户名")`。

| 元注解 | 要点 |
| --- | --- |
| `@Target` | 限定位置，如 `TYPE`、`FIELD`、`METHOD`、`PARAMETER` 或 `TYPE_USE`，省略时适用除类型形参外的声明 |
| `@Retention` | `SOURCE` 仅源码，`CLASS`（默认）通常进 class 文件，`RUNTIME` 可反射读取。局部变量与 Lambda 形参的声明注解不写入 class 文件 |
| `@Inherited` | 类上可通过 `getAnnotation` 查父类注解，`getDeclaredAnnotation` 只看当前声明 |
| `@Repeatable` / `@Documented` | 允许重复标注 / 写入 API 文档 |

[注解规范](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html#jls-9.6)

#### 反射（Reflection）

| 需求 | API 与边界 |
| --- | --- |
| 取类型 | `User.class`、`user.getClass()`、`Class.forName(name)`。后者默认初始化，重载传 `false` 或用默认的 `loader.loadClass(name)` 可跳过。基本类型和 `void` 也有 `.class` |
| 判类型 | `type.isInstance(value)`、`target.isAssignableFrom(source)`，后者按同一类型或引用拓宽判断 |
| 查成员 | `getFields()` / `getMethods()` 含公开继承成员，`getConstructors()` 查本类公开构造器。`getDeclaredField`、`getDeclaredMethod`、`getDeclaredConstructor` 查本类声明，重载需精确形参类型 |
| 调用或取值 | `Constructor.newInstance`、`Field.get` / `set`、`Method.invoke`。静态成员目标可传 `null`，基本类型结果装箱，`void` 返回 `null` |
| 泛型、动态构造 | `getGenericType`、`getGenericSuperclass`、`ParameterizedType` 查声明签名，`Array.newInstance` 建数组，`Proxy.newProxyInstance` 配合 `InvocationHandler` 代理接口 |

- 运行期类型由二进制名（如 `Outer$Inner`）和定义它的类加载器确定。保留方法形参名用 `-parameters`。
- `trySetAccessible()` 尝试放宽访问检查。`exports` 暴露模块的公开 API，`opens` / `--add-opens` 开放深度反射。查找失败见 `ClassNotFoundException`、`NoSuchMethodException`、`NoSuchFieldException`，调用无权限见 `IllegalAccessException`。目标异常由 `InvocationTargetException` 包装，用 `getCause()` 取出。
- `MethodHandles.lookup()` 按调用方权限查找带类型的方法或字段访问句柄。[Class API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Class.html) · [访问检查](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/reflect/AccessibleObject.html) · [MethodHandles API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/invoke/MethodHandles.html)

运行 `java ReflectionDemo.java`，从字段读取注解和值，输出 `用户名: Ada`。

```java
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;

public class ReflectionDemo {
    @Retention(RetentionPolicy.RUNTIME)
    @interface Label {
        String value();
    }

    static class User {
        @Label("用户名")
        private final String name = "Ada";
    }

    public static void main(String[] args) throws ReflectiveOperationException {
        var field = User.class.getDeclaredField("name");
        System.out.println(field.getAnnotation(Label.class).value() + ": " + field.get(new User()));
    }
}
```

## 后端工程与数据中间件

### 构建与依赖管理

#### Maven 项目与依赖

`pom.xml` 声明坐标（`groupId:artifactId:version`）、依赖、插件和模块。`packaging` 决定制品与默认插件绑定，常见 `jar`、`war`、`pom`。`parent` 继承 POM，`modules` 聚合模块，模块间调用仍需声明依赖。`build/plugins` 声明插件，`pluginManagement` 提供默认版本与配置，执行由阶段绑定、`executions` 或命令触发。[示例 pom.xml](./pom.xml) · [Maven POM](https://maven.apache.org/pom.html)

源码、资源、测试与产物默认放在 `src/main/java`、`src/main/resources`、`src/test/`、`target/`。POM 属性写 `${属性名}`，资源占位符需开启 filtering。`maven.compiler.release` 对应 [javac 的目标版本](#环境配置与运行)，示例目标为 Java 8。[Compiler Plugin 的 release](https://maven.apache.org/plugins/maven-compiler-plugin/examples/set-compiler-release.html)

| Scope | 主代码编译 | 测试 | 主程序运行 | 示例 |
| --- | --- | --- | --- | --- |
| `compile` | ✓ | ✓ | ✓ | 默认，通用库 |
| `provided` | ✓ | ✓ | 由环境提供 | 容器的 Servlet API |
| `runtime` | — | ✓ | ✓ | JDBC 驱动 |
| `test` | — | ✓ | — | JUnit |
| `system` | ✓ | ✓ | 由环境提供 | 本机 `systemPath` |
| `import` | — | — | — | 导入 BOM |

`dependencies` 引入库，`dependencyManagement` 管版本，用 `type=pom` 和 `scope=import` 导入 BOM，所需库仍需声明。同层 BOM 冲突时先声明者优先，可显式覆盖。`type`、`classifier` 可选附加制品，如 `test-jar` 通常对应 `tests`。

`provided`、`test` 不传递，`optional` 让下游自行选用，`exclusions` 剪掉当前传递路径。未受版本管理约束的冲突选最近、同深度选先声明者。用 `mvn dependency:tree -Dverbose` 查版本选择。`NoSuchMethodError` 还需查运行时同名类。[Maven 依赖机制](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html)

#### Maven 仓库与发布

用户 `~/.m2/settings.xml` 覆盖冲突的全局设置。`-s`、`-gs` 指定用户、全局文件。在本目录运行 `mvn -s settings.xml validate` 验证 Maven 3.x 示例，将 `validate` 换成 `help:effective-settings` 查合并结果。[示例 settings.xml](./settings.xml) · [Maven Settings](https://maven.apache.org/settings.html)

| 配置 | 作用 |
| --- | --- |
| `repositories` / `pluginRepositories` | 依赖与插件下载源，中央仓 ID 是 `central` |
| `mirrors` / `mirrorOf` | 按原仓 ID 选镜像，每个仓选一个。`central`、`*`、`*,!repoId` 分别匹配中央仓、所有仓、排除某仓 |
| `servers` / `proxies` | 凭证匹配实际访问或发布的 ID，代理 ID 独立。可用 `${env.变量}` 注入 |
| `distributionManagement` | 远程发布目标，快照优先用 `snapshotRepository`，其余用 `repository` |

先查本地仓，镜像失败查企业仓代理。快照可更新，release 应保持不变。`-U` 查更新的快照并重试缺失的 release。[Maven 镜像](https://maven.apache.org/guides/mini/guide-mirror-settings.html) · [POM 发布仓库](https://maven.apache.org/pom.html#Repository) · [CLI 参数](https://maven.apache.org/ref/current/maven-embedder/cli.html)

#### Maven 生命周期与命令速查

`clean`、`default`、`site` 独立，phase 会执行同周期的前置阶段，goal 是插件动作。`mvnw` / `mvnw.cmd` 固定 Maven 版本，JDK 由环境或 Toolchains 选择。[Apache Maven 下载页](https://maven.apache.org/download.cgi) · [Maven 生命周期](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html)

| 命令 | 用途 |
| --- | --- |
| `mvn -v` | 查 Maven 与运行它的 JDK |
| `mvn compile` / `mvn test` | 编译主代码 / 编译测试并跑单测 |
| `mvn package` / `mvn clean verify` | 打包 / 清理后验证，Failsafe 通常绑定 `integration-test`、`verify` |
| `mvn install` / `mvn deploy` | 安装到本地仓 / 发布到远程仓 |
| `mvn -pl app -am verify` | 验证 `app` 和上游模块，`-amd` 选下游，`-N` 禁止递归 |
| `mvn help:effective-pom -Dverbose` / `mvn help:active-profiles` | 查 POM 合并结果与来源 / 激活的构建 profile |

- `-Pdev` 激活 Maven profile，Spring 运行 profile 独立。Maven 3.9+ 支持 `MAVEN_ARGS`，`.mvn/maven.config` 自该版本起每行写一个参数。`MAVEN_OPTS`、`.mvn/jvm.config` 配运行 Maven 的 JVM。[项目级 Maven 配置](https://maven.apache.org/configure.html)
- reactor 按依赖、插件及扩展排序，无依赖关系时按 `modules`。独立构建下游须先解析上游制品，可先 `install` 或用 `-pl app -am`。[多模块指南](https://maven.apache.org/guides/mini/guide-multiple-modules.html)
- `-DskipTests` 跳过 Surefire 测试，Failsafe 3.6.0 起用 `-DskipITs` 跳过集成测试。`-Dmaven.test.skip=true` 也跳过测试编译。[Failsafe 跳过测试](https://maven.apache.org/surefire/maven-failsafe-plugin/examples/skipping-tests.html)
- 与 CI 对齐 Wrapper、JDK、阶段和 profile。固定依赖与插件版本，可用 `project.build.outputTimestamp` 复现制品。Maven 3 可用 `${revision}` 统一版本，发布时按需用 Flatten Maven Plugin。[可复现构建](https://maven.apache.org/guides/mini/guide-reproducible-builds.html) · [CI Friendly Versions](https://maven.apache.org/guides/mini/guide-maven-ci-friendly.html)
- IDEA 同步项目模型与依赖。HotSwap 通常替换方法体，修改签名、字段、Bean 或配置通常要重启。[Spring Boot DevTools](https://docs.spring.io/spring-boot/reference/using/devtools.html)

#### Gradle 命令速查

`settings.gradle(.kts)` 声明项目，`build.gradle(.kts)` 声明插件和依赖。`./gradlew`（Windows 为 `gradlew.bat`）固定版本。`java-library` 用 `api` 暴露编译依赖，`implementation` 用于内部编译和运行，`runtimeOnly` 仅运行。`implementation(platform("组:制品:版本"))` 导入 BOM，再声明库。[Gradle Java 插件](https://docs.gradle.org/current/userguide/java_plugin.html) · [Java Library 插件](https://docs.gradle.org/current/userguide/java_library_plugin.html) · [平台与 BOM](https://docs.gradle.org/current/userguide/platforms.html)

| 命令 | 用途 |
| --- | --- |
| `./gradlew classes` / `./gradlew test` | 编译并处理主资源 / 跑测试 |
| `./gradlew build` | 构建并检查，JAR 通常在 `build/libs/` |
| `./gradlew dependencies --configuration runtimeClasspath` | 查运行时依赖，子项目用 `:app:dependencies` |
| `./gradlew dependencyInsight --dependency mysql-connector-j --configuration runtimeClasspath` | 查版本选择和来源 |

[Gradle 依赖诊断](https://docs.gradle.org/current/userguide/viewing_debugging_dependencies.html)

### JDBC 与数据库访问演进

JDBC 经驱动访问数据库。MySQL 驱动 `com.mysql:mysql-connector-j` 用 Maven `runtime` 或 Gradle `runtimeOnly`，由服务机制加载，可用 BOM 管版本。[Connector/J 坐标](https://dev.mysql.com/doc/connector-j/en/connector-j-installing-maven.html) · [DriverManager API](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/DriverManager.html)

| 对象 | 用法 |
| --- | --- |
| `DriverManager` / `DataSource` | 取连接，后者可由连接池实现 |
| `Connection` | 表示数据库会话，管理提交、回滚和隔离 |
| `PreparedStatement` | `?` 绑定值，序号从 1 开始。动态表名、列名和排序方向从白名单选。驱动可在客户端模拟或服务器预编译 |
| `ResultSet` | `next()` 前进到下一行，读 `getLong` 等基本类型后用 `wasNull()` 区分 SQL `NULL` |
| `SQLException` | 查 SQLState、厂商错误码和异常链 |

[PreparedStatement API](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/PreparedStatement.html) · [Connector/J 预编译选项](https://dev.mysql.com/doc/connector-j/en/connector-j-connp-props-prepared-statements.html) · [ResultSet API](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/ResultSet.html)

在 MySQL 建表 `app_user(id BIGINT PRIMARY KEY, name VARCHAR(100))`，插入 `(1, 'Ada')`。设置 `DB_URL`（如 `jdbc:mysql://localhost:3306/app`）、`DB_USERNAME`、`DB_PASSWORD` 和驱动路径 `MYSQL_CONNECTOR_JAR`。执行 `javac UserLookup.java`、`java -cp ".:$MYSQL_CONNECTOR_JAR" UserLookup`（Windows 用 `;` 分隔）。[try-with-resources](#资源关闭-try-with-resources) 逆序关闭结果集、语句和连接。

```java
import java.sql.DriverManager;
import java.sql.SQLException;

public class UserLookup {
    public static void main(String[] args) throws SQLException {
        String sql = "SELECT name FROM app_user WHERE id = ?";
        try (var conn = DriverManager.getConnection(
                    System.getenv("DB_URL"), System.getenv("DB_USERNAME"), System.getenv("DB_PASSWORD"));
             var query = conn.prepareStatement(sql)) {
            query.setLong(1, 1L);
            try (var rows = query.executeQuery()) {
                System.out.println(rows.next() ? rows.getString("name") : "用户不存在");
            }
        }
    }
}
```

#### JDBC 事务与连接池

ACID 指原子性、一致性、隔离性、持久性。新连接默认自动提交，`SELECT` 在关闭结果集时完成。多条 SQL 用同一连接，先 `setAutoCommit(false)`，成功 `commit()`，失败显式 `rollback()`。事务中改变自动提交模式会提交，直接关闭的行为依实现。[ACID](https://dev.mysql.com/doc/refman/8.4/en/mysql-acid.html) · [Connection API](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/Connection.html)

开事务前用 `setTransactionIsolation`。下表是 JDBC 最低保证，数据库可更强。

| `Connection.TRANSACTION_*` 级别 | 最低保证 |
| --- | --- |
| `READ_UNCOMMITTED` | 可脏读（读到未提交值）、不可重复读（其他事务提交后，同一行两次读值不同）及幻读（同一条件两次匹配集合不同） |
| `READ_COMMITTED` | 防脏读 |
| `REPEATABLE_READ` | 再防不可重复读 |
| `SERIALIZABLE` | 再防幻读 |

InnoDB 默认可重复读。普通一致性读复用首次快照，也能看到本事务写入。锁定读和更新按当前状态执行，锁范围取决于条件与索引。[JDBC 隔离级别](https://docs.oracle.com/javase/tutorial/jdbc/basics/transactions.html) · [InnoDB 隔离级别](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html)

- `executeUpdate()` 的行数可校验条件写入，例如并发扣减时检查带余额条件的 `UPDATE` 是否更新成功。`addBatch()` / `executeBatch()` 批量执行，`SUCCESS_NO_INFO` 表示成功但行数未知。`BatchUpdateException` 可能含部分成功，驱动也可能继续执行。整批需原子性时用同一个事务，失败回滚。[BatchUpdateException API](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/BatchUpdateException.html)
- 池化连接的 `close()` 归还连接，连接、语句和结果集避免跨线程共享。长事务会占用连接，按 `实例数 × maximumPoolSize` 估上限。HikariCP 的 `connectionTimeout` 是借连接的等待时间，查询和事务超时单独配置。连接维护可查 `minimumIdle`、`idleTimeout`、`maxLifetime`、`keepaliveTime`。[HikariCP 配置](https://github.com/brettwooldridge/HikariCP#configuration-knobs-baby)
- [Spring 事务](#spring-事务与回滚)负责划定提交与回滚的应用边界。同一 `DataSource` 的 `JdbcTemplate` 与 MyBatis-Spring 复用事务连接。手写 JDBC 用 `DataSourceUtils.getConnection` / `releaseConnection`，直接向原始池取连接会另借一条。[Spring JDBC 事务管理](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/jdbc/datasource/DataSourceTransactionManager.html) · [MyBatis-Spring 事务](https://mybatis.org/spring/transactions.html)

Spring JDBC（`JdbcTemplate`、`JdbcClient`）封装资源、参数和异常处理，[MyBatis](#mybatis-访问数据库)映射 SQL 与对象，Plus 扩展 CRUD。JPA / Hibernate 管理实体与关联，需核对 SQL 和查询次数。[Spring Boot](#spring-boot-整合与启动)按依赖和条件配置装配组件。

### Spring Boot 学习顺序

启动时装配依赖，再追踪一笔 `POST /orders` 的处理流程。

```text
HTTP → Servlet 容器 / Filter → DispatcherServlet / Interceptor
     → Controller（绑定、校验）→ Service（业务、事务）
     → Mapper → JDBC / DataSource → MySQL → 返回值处理 → HTTP 响应
```

#### Spring Boot 整合与启动

`SpringApplication.run` 准备环境与上下文。根包的 `@SpringBootApplication` 启用配置、自动配置和扫描，Servlet MVC 常装配 Tomcat 和 `DispatcherServlet`。刷新后 `ApplicationRunner` 收解析参数，`CommandLineRunner` 收原始参数。[项目结构](https://docs.spring.io/spring-boot/reference/using/structuring-your-code.html) · [启动过程](https://docs.spring.io/spring-boot/reference/features/spring-application.html)

- **依赖**。练习用 Java 17+、MVC、`spring-boot-starter-validation`、[MyBatis 和驱动](#mybatis-访问数据库)。MVC Starter 在 Boot 3.x 常用 `spring-boot-starter-web`，4.x 用 `spring-boot-starter-webmvc`，旧名自 4.0 弃用。[构建与依赖管理](#构建与依赖管理) · [Boot 3.5 系统要求](https://docs.spring.io/spring-boot/3.5/system-requirements.html) · [Boot 4.0 迁移](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide)
- **装配条件**。`@ConditionalOnClass`、`@ConditionalOnProperty`、`@ConditionalOnMissingBean` 按类、属性和 Bean 决定是否启用。排查用 `--debug` 或 Actuator `conditions`。实体、Mapper、配置对象各有扫描规则。
- **配置**。少量值用 `@Value`，成组值用 `@ConfigurationProperties`，配合 `@ConfigurationPropertiesScan` 或 `@EnableConfigurationProperties` 注册。常用覆盖顺序从低到高为包内通用 → 包内 profile → 包外通用 → 包外 profile → 环境变量 → JVM 属性 → 命令行。同位置同名属性以 `.properties` 优先于 YAML。Actuator `env`、`configprops` 查来源和绑定。[外部化配置](https://docs.spring.io/spring-boot/reference/features/external-config.html)
- **打包与运行**。普通 JAR 依赖外部 classpath，可执行 JAR 内置 `BOOT-INF/classes/`、`BOOT-INF/lib/`，用 `java -jar` 启动。Maven 用 `repackage`，仅导入 BOM 时另配插件执行。Gradle 用 `bootJar`。双 JAR 用 `classifier` 区分，外部容器查 WAR 兼容性。[Maven 打包](https://docs.spring.io/spring-boot/maven-plugin/packaging.html) · [Gradle 打包](https://docs.spring.io/spring-boot/gradle-plugin/packaging.html)
- **交付**。Flyway / Liquibase 管迁移，Docker Compose 提供本地依赖，Testcontainers 可配 `@ServiceConnection`。生产配置外置，限制 Actuator 访问，配置健康探针、优雅停机与日志脱敏。AOT / Native Image 查反射、代理兼容性。[排障](#后端排障速查)

#### Spring Framework 核心容器

| 要看什么 | 代码入口 |
| --- | --- |
| IoC、DI | 容器管理并注入 Bean。`ApplicationContext` 在 `BeanFactory` 的基础上提供环境、事件 |
| 注册 | 扫描 `@Component`、`@Controller`、`@Service`、`@Repository`。用 `@Bean` 封装第三方对象，存量项目也可能用 XML 或 `FactoryBean` |
| 注入 | 必需依赖用构造器，单构造器省 `@Autowired`。同类型歧义用 `@Qualifier` 或 `@Primary`，失败查 `NoUniqueBeanDefinitionException`。`@Resource` 优先按名，默认名未命中可按类型回退。`@Inject` 可配 `@Named` |
| 作用域 | `singleton` 每容器每定义一份，请求状态放局部变量或 `request` / `session` 作用域。`prototype` 每次向容器取新实例 |
| 生命周期 | 实例化 → 注入 → 初始化 → 适用的销毁回调，查 `@PostConstruct` / `@PreDestroy`。应用事件查 `@EventListener` |
| 扩展 | `BeanFactoryPostProcessor` 调整定义，`BeanPostProcessor` 处理实例并可创建代理。SpEL 是 Spring 表达式语言，可计算注解中的缓存键或权限条件 |

[Spring 容器](https://docs.spring.io/spring-framework/reference/core/beans.html) · [容器扩展点](https://docs.spring.io/spring-framework/reference/core/beans/factory-extension.html) · [SpEL](https://docs.spring.io/spring-framework/reference/core/expressions.html)

AOP 用切点选择方法，用 `@Before`、`@AfterReturning`、`@Around` 等通知定义日志、指标和事务的执行时机。JDK 代理暴露接口，CGLIB 需类可继承、方法可重写。`this.xxx()` 和直接 `new` 绕过代理。AspectJ 编译期或加载期织入另行配置。Boot 3.x Starter 为 `spring-boot-starter-aop`，4.x 是 `spring-boot-starter-aspectj`。[Spring AOP 代理](https://docs.spring.io/spring-framework/reference/core/aop/proxying.html)

#### Java Web 与 Servlet

Tomcat 管端口与 Servlet 生命周期，`HttpServlet` 处理 HTTP。Context Path 是应用前缀，WAR 部署到兼容容器。Boot 2 使用 `javax.servlet`，Boot 3 起使用 `jakarta.servlet`。[Servlet 规范](https://jakarta.ee/specifications/servlet/) · [Boot 3.0 迁移](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide)

Filter 在 Servlet 外处理编码、日志和 CORS，认证授权用 Spring Security Filter 链。跨域查响应头、预检 `OPTIONS`。Listener 接收应用、请求或 Session 生命周期事件。`JSESSIONID` 可关联 Cookie 和会话。

#### Spring MVC 处理请求

`DispatcherServlet` 经 `HandlerMapping` 找路由，由 `HandlerAdapter` 调 Controller。Interceptor 可拦截处理器调用，`WebMvcConfigurer` 定制 MVC。`@RequestMapping` 可设前缀，`@GetMapping` / `@PostMapping` 限定方法，`consumes` 匹配请求类型，`produces` 参与响应协商。[MVC 控制器](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller.html)

| 数据 | 入口 |
| --- | --- |
| 路径、Query、表单 | `@PathVariable`、`@RequestParam`、`@ModelAttribute` |
| 头、Cookie、上传 | `@RequestHeader`、`@CookieValue`、`@RequestPart` / `MultipartFile`。上传检查大小、类型和路径 |
| JSON | `@RequestBody` 经 `HttpMessageConverter` 解码。Jackson、Fastjson / Fastjson2 是编解码库，兼容性查转换器、字段、日期与未知属性规则 |
| 响应 | `@RestController` 写响应体，`ResponseEntity` 控制状态与头，`ModelAndView` 返回视图。用响应 DTO / VO 限定字段 |

- **校验**。DTO 用 `@NotNull`、`@NotBlank`、`@Positive`，`@Valid` 级联，`@Validated` 选分组。Bean Validation 2.0 用 `javax.validation`，3.0 起用 `jakarta.validation`。Framework 6.1+ 内建 MVC 方法校验，Controller 类加 `@Validated` 则走 AOP。对象和方法校验异常分别查 `MethodArgumentNotValidException`、`HandlerMethodValidationException`，参数后的 `BindingResult` 接收对应错误。[Bean Validation 3.0](https://jakarta.ee/specifications/bean-validation/3.0/jakarta-bean-validation-spec-3.0.html) · [MVC 校验](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-validation.html)
- **错误**。`@RestControllerAdvice` / `@ExceptionHandler` 可返回 RFC 9457 `ProblemDetail`（`application/problem+json`），附业务码、字段错误与 trace ID，堆栈留日志。405 查方法，415 查内容类型，500 查服务端异常。Boot 可用 `spring.mvc.problemdetails.enabled=true` 处理内建异常。[MVC 错误响应](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html)

向 `POST /orders` 发 JSON `{"productId": 1, "quantity": 1}`。片段省略 import、外层类、注入和异常处理器。校验后进入 [Service 事务](#spring-事务与回滚)。

```java
// Controller
record CreateOrderRequest(@Positive long productId, @Positive int quantity) {}

@PostMapping("/orders")
@ResponseStatus(HttpStatus.CREATED)
void createOrder(@Valid @RequestBody CreateOrderRequest request) {
    orderService.create(request.productId(), request.quantity());
}
```

#### 对象命名与分层

- Controller 管协议，Service 管用例和事务，DAO 封装访问，Mapper 绑定 SQL。Repository 在 DDD 按聚合存取，在 Spring Data 也指数据接口。
- DTO 是传输对象。`Req`、`Resp`、`Cmd`、`Query` 对应请求、响应、写入意图、查询条件。BO 组织业务数据，PO 持久化映射，DO 可能指领域或数据对象。
- 接口 VO 可指展示对象。DDD 的 VO 是值对象，按属性判等且通常不可变，如金额与币种。DDD 实体靠业务身份识别，JPA 的 `@Entity` 标记持久化实体。
- `adapter`、`app`、`domain`、`infra` 分别负责适配、编排、领域规则和基础设施。Converter、Assembler、Facade、`Impl` 常指转换、组装、简化入口和实现。

DDD 用业务语言建模。限界上下文限定模型范围，聚合根维护不变式，如订单总额等于明细合计。ACL（防腐层）翻译跨上下文语义，如第三方订单状态。无明确归属的规则可放领域服务。

#### Spring 事务与回滚

Service 校验业务权限和状态，再由 [Mapper](#mybatis-访问数据库) 在同一事务插单、扣库存。

```java
// OrderService 注册为 @Service，参数已通过校验。
@Transactional
public void create(long productId, int quantity) {
    orderMapper.insert(productId, quantity);
    if (orderMapper.decreaseStock(productId, quantity) != 1) {
        throw new InsufficientStockException(productId);
    }
}
```

- **边界**。本地 JDBC 事务经 Bean 代理进入，绑定线程与数据源。自调用绕过内层事务注解，沿用当前事务上下文。独立边界可用另一 Bean 或 `TransactionTemplate`。`@Async` 需单独划定事务，响应式用 Reactor 上下文。多数据源先选 `transactionManager` 和路由，Mapper 须使用对应 `DataSource`。
- **异常**。默认对 `RuntimeException`、`Error` 回滚，受检异常可设 `rollbackFor`，也可用 `noRollbackFor` 细调。Framework 6.2+ 支持全局 `@EnableTransactionManagement(rollbackOn = ALL_EXCEPTIONS)`。捕获异常后正常返回通常尝试提交，已标记 rollback-only 时仍回滚，外层可能收到 `UnexpectedRollbackException`。
- **隔离与锁**。隔离和超时通常随新事务生效，`DEFAULT` 沿用数据库设置，`readOnly` 约束看实现。[JDBC 隔离与 InnoDB 锁](#jdbc-事务与连接池)
- **跨资源**。缩短持锁时间，固定更新顺序，死锁回滚后按需重试整笔事务。远程 HTTP 移出本地事务。跨库原子提交依赖 XA / JTA，Saga 通过补偿实现最终一致。`@TransactionalEventListener` 默认 `AFTER_COMMIT` 回调，可靠交付见[消息队列](#消息队列)。[死锁处理](https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks-handling.html) · [事务事件](https://docs.spring.io/spring-framework/reference/data-access/transaction/event.html)

| 传播 | 已有事务 | 无事务 |
| --- | --- | --- |
| `REQUIRED`（默认） | 加入 | 新建 |
| `REQUIRES_NEW` | 挂起并开启独立事务，JDBC 通常另借连接 | 新建 |
| `NESTED` | 支持时创建保存点 | 新建 |
| `SUPPORTS` | 加入 | 无事务 |
| `NOT_SUPPORTED` | 挂起后无事务 | 无事务 |
| `MANDATORY` | 加入 | 抛异常 |
| `NEVER` | 抛异常 | 无事务 |

[Spring 声明式事务](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html) · [事务传播](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/tx-propagation.html)

#### MyBatis 访问数据库

InnoDB 表 `product(id, stock)`、`orders(id, product_id, quantity)` 均以 `id` 为主键，订单 ID 由库生成，库存非负。扣减查条件更新行数，复杂改写可用版本号或短事务内的 `SELECT ... FOR UPDATE`。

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

库存充足返回 201，一起提交订单和扣减。数量为 0 返回 400，无写入。库存不足抛运行期异常 `InsufficientStockException` 触发回滚，再由 `@RestControllerAdvice` 的 `@ExceptionHandler(InsufficientStockException.class)` 映射为 409。库存为 1 时并发下两单各 1 件，预期只成功一单。[MVC 异常处理](#spring-mvc-处理请求) · [事务回滚](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/rolling-back.html) · [测试与回归](#测试与回归)

接口超时重试用 `Idempotency-Key`。用已验证调用方与键建唯一约束，同事务保存指纹、订单、可重放结果。撞键者在事务退出后读原结果，同键异参可返回 409。外部支付另传幂等键并保存状态，结果未知时查单或对账。[Stripe 幂等请求示例](https://docs.stripe.com/api/idempotent_requests)

| 检查项 | 要点 |
| --- | --- |
| 接入 | 显式指定 `org.mybatis.spring.boot:mybatis-spring-boot-starter` 版本，3.0 对应 Boot 3.2–3.5，4.0 对应 Boot 4.0+。驱动 `com.mysql:mysql-connector-j` 可由 Boot BOM 管理。配置 `spring.datasource.*`，凭证外置 |
| 注册与会话 | `@Mapper` 或 `@MapperScan`。XML 查 `mybatis.mapper-locations`、接口全名 `namespace`、方法名 `id`。`SqlSessionTemplate` 在同一 Spring 事务与工厂下复用会话 |
| 参数 | `@Param` 固定参数名，`#{name}` 用 JDBC 占位符绑定值，`${name}` 拼 SQL 片段，只接收白名单映射。OGNL 与 `<if>` / `<choose>` / `<foreach>` / `<bind>` 组织动态 SQL。空集合应显式给出空结果或拒绝操作 |
| 映射 | `resultType` / 别名用于简单映射，`resultMap`、`association`、`collection` 用于关联。自定义转换用 `TypeHandler`，主键回填查 `useGeneratedKeys` / `keyProperty` |
| 缓存 | 一级默认 `SESSION`，可能复用对象引用，更新或提交清空，可改 `STATEMENT`。二级按 namespace 跨会话共享，查失效与多实例一致性 |
| 性能 | 查绑定值、执行计划、索引、锁等待、连接池。避免循环触发 N+1，按事务时长控制批大小。深分页可改 `WHERE id < #{lastId} ORDER BY id DESC LIMIT #{size}`，时间同值用唯一 ID 排序，索引匹配过滤和排序。XML 里 `<` 写为 `&lt;` |
| MyBatis-Plus | `BaseMapper`、Wrapper、分页拦截器与 `Page` / `IPage`。启用逻辑删除、乐观锁和自动填充时查配置，填充入口常为 `FieldFill`、`MetaObjectHandler` |

[Starter 兼容表](https://mybatis.org/spring-boot-starter/mybatis-spring-boot-autoconfigure/#Requirements) · [MyBatis-Spring 事务](https://mybatis.org/spring/transactions.html) · [SQL 映射](https://mybatis.org/mybatis-3/sqlmap-xml.html) · [动态 SQL](https://mybatis.org/mybatis-3/dynamic-sql.html) · [本地缓存](https://mybatis.org/mybatis-3/java-api.html#local-cache) · [MySQL LIMIT](https://dev.mysql.com/doc/refman/8.4/en/limit-optimization.html) · [MyBatis-Plus](https://baomidou.com/reference/)

#### Spring Cloud 微服务协作

按 Boot、Cloud release train、Spring Cloud Alibaba 兼容表选版本，由 BOM 管理。[Spring Cloud](https://spring.io/projects/spring-cloud) · [Spring Cloud Alibaba](https://sca.aliyun.com/)

| 能力 | 排查入口 |
| --- | --- |
| 发现与配置 | Nacos、Eureka 或平台服务发现看应用名、命名空间 / group、实例健康和端口。Nacos Config / Spring Cloud Config 查 dataId、环境、优先级与刷新 |
| 调用 | HTTP 用 OpenFeign `@FeignClient` 或 HTTP Service Clients `@HttpExchange`。RPC 用 Dubbo `@DubboReference`，Triple 可配 Protobuf IDL 跨语言。按服务发现、连接、超时、响应定位失败 |
| 网关 | Gateway 按路径、域名或请求头路由，可鉴权、限流。灰度按比例或条件分流到新版本，泳道按标签或环境引导整条链路 |
| 容错 | LoadBalancer 选实例，Sentinel / Resilience4j 限流熔断。查规则范围、触发指标、降级行为。设调用链总超时，只重试暂时失败且幂等或已去重的调用 |

OpenFeign 已功能完备。`@Retryable` 查 import，Spring Retry 和 Framework 7 的注解属性不同。[OpenFeign](https://docs.spring.io/spring-cloud-openfeign/reference/) · [HTTP Service Clients](https://docs.spring.io/spring-framework/reference/integration/rest-clients.html#rest-http-service-client) · [Spring Retry](https://github.com/spring-attic/spring-retry) · [Framework 重试](https://docs.spring.io/spring-framework/reference/core/resilience.html)

### 数据库、缓存

库存写入由数据库条件和约束保证。Cache-aside 未命中则回源填充，写库提交后删键。旧读可能在删键后回填，用 TTL 限制旧值寿命或校验版本。可靠失效可用[事务 outbox](#消息队列)。[数据库笔记](../数据库使用/README.md) · [Redis Cache-aside](https://redis.io/docs/latest/develop/use-cases/cache-aside/)

- **回源压力**。穿透是反复读不存在的键，可缓存短期空值。击穿是热点到期，可互斥重建。雪崩是大量键同时到期，可错开 TTL。查命中率、回源量、到期和淘汰。
- **实现与隔离**。Caffeine 做本地缓存，Lettuce 访问 Redis，Redisson 提供分布式协调，JetCache 可组合本地和远程缓存。分布式锁租约到期后旧持有者可能继续执行，关键写入仍校验版本或数据库约束。用服务端验证的租户标识隔离 SQL、缓存键和配置，线程池复用时在 `finally` 清理 `ThreadLocal`。

### 消息队列

订单与待发送事件同事务写入 outbox，供异步通知或缓存失效。转发器按事件 ID 发布，确认 Broker 接收且路由成功后标记，期间宕机可重发。消费端同事务提交去重记录和业务结果，再 ACK 或提交 offset。外部副作用另用幂等键。核对各资源的交付语义（至多一次、至少一次、恰好一次）。短暂失败退避重试，超限转死信或人工处理。[事务 outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

| 要点 | RabbitMQ | Kafka |
| --- | --- | --- |
| 路由与顺序 | Exchange 路由队列，重投递和并发会改变处理顺序 | 分区日志按 offset 排序，同业务键通常进同一分区 |
| 确认 | Publisher confirm 和消费 ACK 分别确认两段。AMQP 0-9-1 用 `mandatory` 处理不可路由的 `basic.return`，正向 confirm 仍可能来自未路由消息。NACK 按参数、配置重入队或死信 | 传统消费组提交下一条待消费 offset，业务已提交但 offset 未提交时会重读。4.2 起 share group 可用于生产，同一分区可由多个消费者并发处理，支持逐条确认及统计投递次数 |
| 延时 | 固定档位用 TTL + DLX，按档分队列以免短 TTL 消息等队头。4.4 起 quorum queue 可用 `x-opt-delivery-time` 指定毫秒时间戳 | 普通 Topic 的单条记录延时需业务配合 |

[RabbitMQ 确认](https://www.rabbitmq.com/docs/confirms) · [TTL](https://www.rabbitmq.com/docs/ttl) · [quorum queue 延时](https://www.rabbitmq.com/docs/quorum-queues#delayed-messages) · [Kafka 交付语义](https://kafka.apache.org/44/design/design/) · [Kafka 4.2 升级](https://kafka.apache.org/42/getting-started/upgrade/#notable-changes-in-420)

### 定时任务

**延时关单**用 [MQ 延时](#消息队列)、Redis ZSET 按到期时间排队，或按 `(status, expire_at, id)` 索引扫库。ZSET 需恢复领取后未完成的任务。支付竞争或重复投递时，按订单 ID、待支付状态和到期时间更新，查影响行数。

**周期调度**。进程内用 `@Scheduled` 或 JDK `ScheduledExecutorService`，日批、对账或集群调度可用 Quartz、XXL-JOB。跨实例只需一个执行者时，用统一调度或协调领取，任务须可幂等重试。重启补跑要持久化状态。Spring `cron` 有六个字段（首位是秒），`zone` 指定时区。`fixedDelay` 从上次结束计时，`fixedRate` 按计划起始时间间隔。[Spring 调度](https://docs.spring.io/spring-framework/reference/integration/scheduling.html) · [Cron 表达式](../../工具使用/Cron表达式/README.md)

依赖 Spring Context，扫描配置类并用 `@EnableScheduling` 开启调度。延迟默认以毫秒计。

```java
@Configuration(proxyBeanMethods = false)
@EnableScheduling
class Jobs {
    @Scheduled(fixedDelay = 5000)
    public void poll() {
        // 执行本次轮询。
    }
}
```

Boot 自动配置的平台线程调度器默认单线程，可调 `spring.task.scheduling.pool.size`。Java 21+ 启用 `spring.threads.virtual.enabled=true` 时，虚拟线程调度器忽略池大小，`fixedDelay` 仍共用一条调度线程。[Boot 调度配置](https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html)

## 后端排障速查

确认环境、实例和时间窗。用并发数、吞吐、延迟和错误率缩小范围，再用 span 看各步骤耗时，用 `traceId` 串起请求日志。SkyWalking 可查链路，MDC（Mapped Diagnostic Context）将上下文写入日志，异步执行时检查上下文传播。[OpenTelemetry 可观测性](https://opentelemetry.io/docs/concepts/observability-primer/)

| 现象 | 检查顺序 |
| --- | --- |
| 启动失败、依赖或环境不符 | 用 `mvn -v` 查 JDK，`dependency:tree` 查版本，`help:effective-pom` 查配置，Boot 的 `--debug` 查自动配置。[构建](#构建与依赖管理) · [启动](#spring-boot-整合与启动) |
| 400、404、405、415 或跨域失败 | 分别查参数、路径、方法、`Content-Type` 和 CORS 预检。[Spring MVC](#spring-mvc-处理请求) |
| 500、502、503、504 | 分别查应用内部异常、上游无效响应、服务不可用和网关等待上游超时。[微服务协作](#spring-cloud-微服务协作) · [HTTP 状态码](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6) |
| SQL 成功却未回滚 | 查调用是否经过代理、异常是否符合回滚规则、是否切线程、事务管理器与数据源是否配对。[Spring 事务](#spring-事务与回滚) |
| P99 升高 | P99 是约 99% 请求的耗时上界。跨实例先聚合直方图，再求分位数。沿链路查 SQL、锁、连接池、下游和缓存。[数据库笔记](../数据库使用/README.md) · [Micrometer 分位数](https://docs.micrometer.io/micrometer/reference/concepts/histogram-quantiles.html) |
| 普遍超时，CPU 不高 | 查借连接等待、执行器队列和拒绝数。用 `jcmd <PID> Thread.print` 查平台线程。JDK 21 可用 `jcmd <PID> Thread.dump_to_file -format=json threads.json` 查含虚拟线程的快照。[连接池](#jdbc-事务与连接池) · [JDK 线程转储](https://docs.oracle.com/en/java/javase/21/core/virtual-threads.html) |
| OOM 或 GC 后存活堆持续增长 | 读异常消息和 GC 日志，区分堆、元空间、本地内存和线程资源。JFR 查分配和 GC，堆转储查对象引用链。采集前确认性能影响和存储权限，转储可能含业务数据。[jcmd](https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html) |
| 消息积压、重复或丢失 | 按发布确认 → 处理耗时 → ACK 或 offset → 重试和死信检查。[消息确认与去重](#消息队列) |

### 测试与回归

| 验证范围 | 测试入口 |
| --- | --- |
| 业务规则 | JUnit 单测覆盖金额舍入、临界值、空输入和异常分支。 |
| HTTP 合约 | `@WebMvcTest` + MockMvc 验证订单数量为 0 时返回 400、错误体结构符合约定。[订单请求](#spring-mvc-处理请求) |
| 数据与消息 | `@SpringBootTest` + Testcontainers 验证库存不足回滚、重放消息只更新一次。随机端口 HTTP 测试中，服务端事务独立于测试线程，结束后需清理服务端写入。[订单事务](#spring-事务与回滚) · [消息去重](#消息队列) |

[Spring Boot 测试](https://docs.spring.io/spring-boot/3.5/reference/testing/spring-boot-applications.html) · [Testcontainers 集成](https://docs.spring.io/spring-boot/3.5/reference/testing/testcontainers.html)

## 名词解析

### 常见库、组件与运维术语

| 读代码时遇到 | 用途 |
| --- | --- |
| Lombok、MapStruct | Lombok 生成 getter、构造器等成员。MapStruct 在编译期生成模型映射。用 import 区分 MapStruct 与 MyBatis 的 `@Mapper`。[Mapper](#mybatis-访问数据库) |
| Hutool、Guava | 前者常用于日期和 I/O，后者常用于不可变集合和缓存。[常用 API](#常用-api-与进阶主题) |
| EasyExcel、FreeMarker | EasyExcel 读写 Excel，官方仓库于 2025 年归档。FreeMarker 用 `${...}` 插值渲染邮件、文档或页面。[EasyExcel](https://github.com/alibaba/easyexcel) |
| Hessian、OkHttp | Hessian 是二进制序列化协议，OkHttp 是 HTTP 客户端。[服务间调用](#spring-cloud-微服务协作) |
| MinIO、对象存储 | 按 bucket 和 object key 定位文件。MinIO 提供 S3 兼容接口，可签发临时访问 URL。 |
