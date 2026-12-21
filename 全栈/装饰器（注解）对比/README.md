# 装饰器（注解）对比

## 目录
1. [总览](#总览)
1. [JS 装饰器](#js-装饰器)
1. [TS 装饰器](#ts-装饰器)
1. [Java 注解](#java-注解)
1. [Python 装饰器](#python-装饰器)
1. [Rust 属性与过程宏](#rust-属性与过程宏)

---
## 总览
看到 `@` 或 `#[...]`，先问两件事。谁读它？什么时候生效？

| 语言 | 谁做了什么 |
| --- | --- |
| JS / TS | 类定义求值时，装饰器可替换方法、加初始化逻辑或注册信息。JS 这里按 TC39 提案讲，运行时支持要看编译链。TS 还要分新旧两套 |
| Java | 注解只记元数据。编译器检查 `@Override`、`@SuppressWarnings`，注解处理器可生成代码。框架能用反射读 `RUNTIME` 注解 |
| Python | 定义函数或类时，把装饰器返回的对象绑回原名。可以包装原对象，也能换掉它 |
| Rust | 编译期处理 `#[...]`、`#![...]`。内置属性影响编译，工具属性交给工具，过程宏可生成或替换代码 |

日志、权限、事务、缓存、校验、注册、路由、序列化映射、依赖注入、ORM、AOP 都可能用到这些写法。只想在函数前后加逻辑，也可用普通高阶函数。核心业务步骤留在明处。

## JS 装饰器
1. 本节按 TC39 Stage 3 类装饰器提案讨论。阅读现有项目时，先看实际负责生成 JS 的编译器及装饰器配置；同样的 `@logged` 在旧版编译链上可能收到另一组参数。[TC39 Decorators](https://github.com/tc39/proposal-decorators)
1. 执行/处理时机：TS/Babel 场景通常编译到 JS 后运行；语义上是在类定义求值期间调用。
1. 行为能力：

    - 方法装饰器可以返回替换方法。字段装饰器收到的第一个参数是 `undefined`，可以返回一个函数，在字段初始化时接收并转换初始值。
    - 可以读取 `context.kind`、`context.name`。类成员的上下文还提供 `context.static` 和 `context.private`。
    - 可以用 `context.addInitializer()` 注入初始化逻辑。
    - 可以用装饰器工厂传参，如 `@logged('prefix')`。

1. 常见用法：类元编程、注册、校验、初始化。
1. 多个装饰器：

    ```js
    function log(name) {
      return function (method) {
        return function (...args) {
          console.log(name);
          return method.call(this, ...args);
        };
      };
    }

    class Service {
      @log('a')
      @log('b')
      method() { console.log('method'); }
    }
    new Service().method(); // a → b → method
    ```

    在空目录里把示例存成 `demo.js`。装好 Node.js 后，用 TypeScript 5.9.3 编译，再运行生成的文件。

    ```bash
    npm init -y
    npm install --save-dev typescript@5.9.3
    npx tsc --allowJs --target es2022 --outDir build demo.js
    node build/demo.js
    ```

    输出依次为 `a`、`b`、`method`。这里没有开启 `experimentalDecorators`。

    定义类时，先从上往下求值，依次调用 `log('a')`、`log('b')`。再从下往上应用装饰器，`b` 先包原方法，`a` 再包 `b` 的结果。调用方法时从最外层开始，所以先打印 `a`。

## TS 装饰器
先看谁把 TS 编成 JS，再看 `experimentalDecorators`。[TypeScript 5.0 文档](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html#decorators)

| 对比 | 新版（TS 5.0+） | 旧版实验装饰器 |
| --- | --- | --- |
| 开关 | 无需开启 | `experimentalDecorators: true` |
| 目标 | 类、字段、方法、getter、setter、自动访问器 `accessor` | 类和类成员，也支持参数装饰器，常见于依赖注入框架 |
| 方法装饰器接收 | `(value, context)` | `target`、`propertyKey`、`descriptor` |
| 元数据 | 不兼容 `emitDecoratorMetadata` | 可配 `emitDecoratorMetadata`、`reflect-metadata` 或运行时注册表 |

1. 新版按前面 JS 的规则在类定义时执行。返回值看装饰目标，方法可替换，字段可转换初始值。也可给工厂传参，如 `@logged('prefix')`。
1. 新版方法装饰器怎么保留原来的调用？

    ```ts
    function logged<This, Args extends unknown[], Return>(
      method: (this: This, ...args: Args) => Return,
      context: ClassMethodDecoratorContext<This, (this: This, ...args: Args) => Return>,
    ) {
      return function (this: This, ...args: Args) {
        console.log(`enter ${String(context.name)}`);
        return method.call(this, ...args);
      };
    }

    class Service {
      private total = 0;

      @logged
      save(amount: number) {
        this.total += amount;
        return this.total;
      }

      submit() { return this.save(2); }
    }

    console.log(new Service().submit());
    ```

    在独立空目录存成 `demo.ts`。以下写法适用于 TS 5.x、6.x。装好 Node.js 和 TypeScript，先用 `tsc --version` 核对版本，再跑 `tsc --target es2022 --strict demo.ts && node demo.js`。

    - 先输出 `enter save`，再输出 `2`。类上的方法被换了，所以 `this.save` 也会打印日志。包装器用 `method.call(this, ...args)` 保留接收者、参数和返回值。
    - 加 `--experimentalDecorators --noEmit` 再查，`@logged` 会报签名错误，旧版收到的是原型、键和描述符。[TypeScript 5.0 装饰器](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html#decorators)

1. Angular、Nest、TypeORM 等项目迁移前，先确认框架支持哪一套，别混写。显式标参数和返回类型，避免退成 `any`。

    **容器怎么知道构造器要什么？** 旧项目可能靠参数装饰器或 `Reflect.getMetadata("design:paramtypes", Service)`。TS 5.2 起，新版可把自己写入的值放进 `context.metadata`，再从类的 `Symbol.metadata` 取。运行环境缺这个 symbol 要在类求值前补齐。它不会自动生成构造器类型列表。

    依赖这份列表就保留旧编译配置，或按框架要求显式传依赖标识。验证时真从容器取服务、调方法。[TypeScript 5.2 装饰器元数据](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-2.html#decorator-metadata)

## Java 注解
1. 语法：`@Annotation`、`@Annotation(value)`、`@Annotation(key = value)`。
1. 作用对象：类、字段、方法、参数、构造器、类型使用等。
1. 处理时机取决于读取方。例如编译器检查 `@Override`，框架可在运行时用反射读取注解。保留策略决定注解在哪些阶段可见。
1. 行为能力：注解本身不改变业务逻辑；真正读取和执行规则的是编译器、注解处理器、框架或反射代码。
1. 常见用法：

    - 编译检查：`@Override`。
    - 过时提示：`@Deprecated`。
    - 抑制警告：`@SuppressWarnings`。
    - 编译期代码生成或校验：Lombok、MapStruct、Dagger。
    - 运行期框架配置：Spring、JUnit、Jackson。
    - 字节码/AOP：框架结合代理或字节码增强，让注解“看起来会执行逻辑”。

1. 基本示例：

    ```java
    @Override
    public String toString() {
        return "user";
    }
    ```

    `@Override` 不包装方法，只让编译器检查“确实覆盖了父类/接口方法”。

1. Spring 默认代理模式下也试一次 `this.save()`。启用事务管理，调用方没开事务，同一 Bean 的 `submit()` 无注解，只有公共方法 `save()` 标 `@Transactional`。让 `save()` 返回 `TransactionSynchronizationManager.isActualTransactionActive()`。从容器取 Bean，分别走两条路。[Spring 声明式事务](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html)

    | 调用路径 | 预期结果 | 原因 |
    | --- | --- | --- |
    | 测试 → 注入的 Bean → `save()` | `true` | 调用经过代理，事务拦截器开启事务 |
    | 测试 → 注入的 Bean → `submit()` → `this.save()` | `false` | 进入目标对象后直接自调用，绕过事务拦截器 |

    >测试方法本身别标 `@Transactional`，否则进 Bean 前就可能已经有事务，两条路都返回 `true`，看不出区别。

    若 `submit()` 已开事务，两条路都可能是 `true`。自调用仍沿用外层事务，`save()` 写了 `REQUIRES_NEW` 也不会新开。想独立提交，就把 `save()` 挪到另一个注入的 Bean，经代理调用。让内层写入成功、外层随后回滚，看内层数据还在不在。

    外层事务挂起时还占着 JDBC 连接，内层通常得再借一条。并发大时，要给[内层事务留出连接](../Java学习笔记/README.md#spring-事务与回滚)。

1. 自定义注解：

    ```java
    import java.lang.annotation.ElementType;
    import java.lang.annotation.Retention;
    import java.lang.annotation.RetentionPolicy;
    import java.lang.annotation.Target;

    @Target({ElementType.FIELD, ElementType.PARAMETER})
    @Retention(RetentionPolicy.RUNTIME)
    public @interface Label {
        String value();
        boolean required() default true;
    }

    class User {
        @Label("用户名")
        String name;
    }
    ```

1. 元注解：

    - `@Target`：限定注解使用位置，如 `TYPE`、`FIELD`、`METHOD`、`PARAMETER`、`CONSTRUCTOR`、`TYPE_USE`。
    - `@Retention`：`SOURCE` 在编译后丢弃。上面的 `Label` 若省略 `@Retention`，默认按 `CLASS` 写入类文件，运行时用反射查字段却拿不到。标为 `RUNTIME` 后，才可用 `User.class.getDeclaredField("name").getAnnotation(Label.class)` 读取标在 `name` 字段上的注解。
    - `@Documented`：进入 Javadoc。
    - `@Inherited`：查询类上的注解时可沿父类向上查找，不包括已实现的接口，也不适用于方法或字段。
    - `@Repeatable`：允许同一位置重复使用同类注解。

1. 注解元素规则：

    - 元素写成无参数方法，可有 `default`。
    - 返回值只能是基本类型、`String`、`Class`、枚举、注解，或这些类型的一维数组。
    - 元素名为 `value` 且其他元素有默认值时，可省略 `value =`。

## Python 装饰器
1. 函数、方法、类上都可写 `@decorator` 或 `@decorator(args)`。定义时执行装饰器表达式，返回原对象、包装函数或新类，结果绑回原名。
1. 常见于日志、鉴权、缓存、路由、注册。还有描述符 `@property`、方法绑定 `@classmethod` 和 `@staticmethod`、数据类 `@dataclass`、缓存 `@functools.cache`。
1. 展开来看，下面两种写法等价。

    ```py
    def log(fn):
        print(f"装饰 {fn.__name__}")
        return fn

    @log
    def run():
        pass

    # 近似等价于：
    def run():
        pass
    run = log(run)
    ```

1. 多个装饰器分两步。装饰器表达式从**上到下**求值，再把求值得到的装饰器从**下到上**应用到函数。[Python 函数定义](https://docs.python.org/3.13/reference/compound_stmts.html#function-definitions)

    ```py
    def mark(name):
        print(f"evaluate {name}")

        def decorate(fn):
            print(f"apply {name}")
            return fn

        return decorate

    @mark("a")
    @mark("b")
    def f():
        pass

    # 定义 f 时输出：evaluate a → evaluate b → apply b → apply a
    ```

1. 装饰器工厂：`@decorator(args)` 会先调用工厂，返回真正的装饰器。下面仅对可安全重试的同步操作处理超时，`times` 包含首次调用。

    ```py
    from functools import wraps

    def retry(times):
        if times < 1:
            raise ValueError("times must be at least 1")

        def deco(fn):
            @wraps(fn)
            def wrapper(*args, **kwargs):
                for attempt in range(1, times + 1):
                    try:
                        return fn(*args, **kwargs)
                    except TimeoutError:
                        if attempt == times:
                            raise
            return wrapper
        return deco
    ```

1. 注意点：

    - 包装函数会改变 `__name__`、`__doc__` 等元信息，通常用 `functools.wraps(fn)` 保留。
    - 给 `async def` 函数写重试装饰器时，包装器也用 `async def`，并在 `try` 里写 `return await fn(*args, **kwargs)`。调用协程函数只得到协程对象，协程里的超时异常会在 `await` 时传播到包装器。[Python 协程](https://docs.python.org/3.13/library/asyncio-task.html#coroutines)
    - 装饰器可以有副作用，如注册路由、写入全局表、修改类属性。
    - 类型标注可用 `ParamSpec`、`TypeVar` 保留参数和返回类型，但运行期不自动校验类型。

## Rust 属性与过程宏
1. 语法：外部属性 `#[...]`、内部属性 `#![...]`。
1. 作用对象：crate、模块、类型、函数、字段、语句等。
1. 执行/处理时机：编译期。
1. 行为能力：内置属性影响编译；过程宏能生成或替换代码；不是所有 `#[...]` 都是宏。
1. 常见用法：条件编译、lint、测试、derive、代码生成。
1. 基本示例：

    ```rust
    #[derive(Debug, Clone)]
    struct User {
        id: u64,
    }

    #[cfg(test)]
    mod tests {}
    ```

1. 两种位置：

    - 外部属性 `#[...]`：作用在后面的 item、语句或表达式上。
    - 内部属性 `#![...]`：作用在包含它的 crate、模块或函数体上。

1. 属性分类：

    - 内置属性：`#[derive]`、`#[test]`、`#[cfg]`、`#[allow]`、`#[deprecated]`、`#[inline]`、`#[repr]` 等。
    - 工具属性：`#[rustfmt::skip]`、`#[clippy::...]` 等，由工具解释。
    - 过程宏属性：`#[route(...)]`、`#[tokio::main]` 这类由宏展开。
    - derive 辅助属性：如 Serde 中常见的 `#[serde(rename = "...")]`，通常配合 `#[derive(...)]` 读取。

1. 过程宏三类：

    - 函数式过程宏：使用方式是 `my_macro!(...)`；作用是消费 token，生成 token。
    - derive 宏：`#[derive(MyTrait)]` 保留原来的结构体、枚举或联合体，在它后面追加生成的实现等 item。
    - 属性宏：使用方式是 `#[my_attr(...)] item`；作用是读取属性参数和目标 item，并用返回 token 替换目标 item。

1. 与 Java 注解的关键差异：

    - Java 注解处理器也能在编译期生成新源码。Rust 属性宏直接接收目标 item 的 token，用返回值替换它。
    - Rust 没有 Java 那种普遍运行期反射模型；很多能力在编译期完成。
    - 看到 `#[derive(Debug)]`，`derive` 是内置属性，`Debug` 这项要求生成对应的 trait 实现。
