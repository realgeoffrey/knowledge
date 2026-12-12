# Rust学习笔记

## 目录
1. [核心软件](#核心软件)
1. [笔记](#笔记)
1. [语法](#语法)

---
### 核心软件
- `rustup` 管工具链，`rustc` 编译，`rustfmt` 格式化代码。
- `cargo` 管构建和依赖（dependencies）。Rust 的编译单元叫 crate，一个 Cargo 包（package）可含多个 crate。

### 笔记
1. 源文件以 `.rs` 结尾。文件、目录、函数和变量习惯用小写字母加下划线，如 `hello_world.rs`。
1. 普通可执行程序从 `fn main() {}` 开始。`println!("hello")` 的 `!` 表示调宏（macro），普通函数写 `函数名(参数)`。
1. Rust 是**静态类型**语言，编译时就得确定类型。编译器通常能根据值和用法推断，拿不准再标类型。
1. 通常**预先编译**（ahead-of-time compilation）。`rustc main.rs` 默认在当前工作目录生成可执行文件。对方平台和目标架构兼容、动态库齐全，就能直接跑，不用装 Rust。
1. Cargo 项目常用命令

    1. `cargo new 文件夹名` 建项目。`cargo build` 构建，`cargo run` 构建并运行。默认产物在 `target/debug/`，加 `--release` 生成优化版，放 `target/release/`。
    1. `cargo check` 查编译错误，通常会创建构建目录，但不生成最终可执行文件。`cargo check --release` 用发布配置检查。
    1. `cargo update` 在 `Cargo.toml` 的约束内更新依赖并写入 `Cargo.lock`。例如 `"1.2.3"` 默认允许 `>=1.2.3, <2.0.0`，而 `"0.2.3"` 允许 `>=0.2.3, <0.3.0`。[Cargo 版本规则](https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html#default-requirements)
    1. `cargo doc --open` 构建当前包和依赖的文档，在浏览器打开当前包的文档。
1. Rust 基于表达式。语句（statement）执行操作，表达式（expression）算出值。代码块正常执行到末尾时，值取最后一个没加分号的表达式。`{ 1 + 2 }` 得 3，`{ 1 + 2; }` 最后是语句，块的值就成了 `()`。
1. 所有权

    1. **谁负责释放？** 每个值都有所有者（owner），默认独占。所有者离开作用域，值就被丢弃。共享数据可用 `Rc<T>`，跨线程共享可用 `Arc<T>`，最后一个强引用释放时才丢弃内部值。
    1. **赋值后旧变量还能用吗？** 赋值、按值传参、返回值都看类型。
        - `String` 会移动（move）。新所有者离开作用域时释放字符串的堆内存。
        - 实现 `Copy` 就复制，原变量还能用。整数、浮点数、`bool`、`char` 都是。元组看每一项，`(i32, i32)` 可以，`(i32, String)` 不行。结构体还要求所有字段实现 `Copy`，自身没实现 `Drop`。
    1. **只想用一下？** 传 `&值` 借用（borrowing），所有权还在调用方。

        1. 同一处数据可同时有多个共享借用 `&T`，或一个独占的可变借用 `&mut T`。后者允许修改，这样能避免数据竞争（data race）。
        2. 看借用的使用区间。前一个借用用完了，即使还在同一代码块，也能开始新的借用。
        3. <details>

            <summary>引用必须总是有效的</summary>

            ```rust
            fn dangle() -> &String { // dangle 返回一个字符串的引用
                let s = String::from("hello"); // s 是一个新字符串

                &s // 返回字符串 s 的引用
            } // 这里 s 离开作用域并被丢弃。其内存被释放。
              // 报错
            ```

            ```rust
            fn no_dangle() -> String {
                let s = String::from("hello");

                s   // 所有权被移动出去，所以没有值被释放。没有错误
            }
            ```
            </details>

        - `&变量[开始索引..结束索引]` 取左闭右开的切片。数组按元素索引，字符串按 UTF-8 字节索引；越界或切在一个字符的编码中间会 panic。
1. 模块系统

    1. Cargo 用包（package）构建、测试、分享 crate。`Cargo.toml` 描述构建目标。每包至少一个 crate，最多一个库，可有多个二进制目标。
    1. crate 是一棵模块树，也是最小编译单元。
        - 二进制目标默认从 `src/main.rs` 开始，其他目标可放 `src/bin/`。用 `main` 作入口，编译成命令行程序、Web 服务等。
        - 库默认从 `src/lib.rs` 开始，无需 `main`，提供函数等供其他项目使用。
    1. 路径（path）指明模块、结构体、函数等在哪。`mod` 声明模块，`use` 把路径引入当前作用域。模块和函数默认私有，用 `pub` 公开。

### 语法
1. `let`变量

    1. 变量默认是不可改变的（immutable）

        ```rust
        let apples = 5;         // 不可变（默认）
        apples = 6;             // 报错


        let mut bananas = 5;    // 可变
        bananas = 6;            // 正确（变量值变化），但是类型不能改变
        bananas = '7';          // 报错
        ```
    2. 隐藏（Shadowing）

        再写一次 `let`，同名新变量就遮住旧变量，值和类型都能换。离开内层作用域，外层的名字又能用了。

        ```rust
        let x = 5;

        let x = x + 1;          // 隐藏（前一个同名变量的值没有变化，是隐藏了）

        {
            let x = x * 2;      // 隐藏（前一个同名变量的值没有变化，是隐藏了）
            println!("12: {}", x);
        }
        {
            let x = "字符串";     // 隐藏（前一个同名变量的值没有变化，是隐藏了）
            println!("字符串: {}", x);
        }

        println!("6: {}", x);
        ```
1. `const`常量

    `const` 总是不可变，不能加 `mut`，必须标类型、用常量表达式赋值。任何作用域都能声明，包括不能用 `let` 的全局作用域。命名习惯用大写字母加下划线。

    ```rust
    const THREE_HOURS_IN_SECONDS: u32 = 60 * 60 * 3;
    ```
1. `println!("{} {x} {}", y, y+1);`，变量可以写在`{}`里或后面参数，表达式只能写在后面参数。`{}`按顺序匹配后面的参数。
1. 数据类型

    1. 标量（scalar）有整数、浮点数、布尔值和字符。单引号写 `char`，双引号写字符串。
    2. 复合类型（compound）有元组（tuple）和数组（array）。元组用 `.0` 取第一项，也可解构。数组用 `[0]` 取第一项。空元组叫单元（unit），值和类型都写 `()`，没返回其他值时隐式返回它。

    - 结构体struct

        ```rust
        // 先定义结构体
        struct User {
          active: bool,      // 字段（field）
          username: String,
          email: String,
          sign_in_count: u64,
        }

        fn main() {
            // 再使用
            let mut user1 = User {
                active: true,
                username: String::from("someusername123"),
                email: String::from("someone@example.com"),
                sign_in_count: 1,
            };

            user1.active = false;
        }
        ```

        若可变，则整个实例都是可变的；Rust 并不允许只将某个字段标记为可变。

        使用字段初始化简写语法（field init shorthand）。

        结构体更新语法 `..旧实例` 放在最后。未显式赋值的字段按类型复制或移动。若移动了字段，旧实例不能再整体使用，未移动的字段仍可访问。

        - 元组结构体

            ```rust
            struct Color(i32, i32, i32);

            fn main() {
                let black = Color(0, 0, 0);
            }
            ```
        - 类单元结构体（unit-like structs）

            ```rust
            struct AlwaysEqual;

            fn main() {
                let subject = AlwaysEqual;
            }
            ```
    - 枚举

        枚举的每个变体可以携带不同的数据。无字段变体直接写作 `Message::Quit`；元组变体按函数形式构造，如 `Message::Write(text)`；具名字段变体写作 `Message::Move { x, y }`。

        像impl定义结构体的方法一样，`impl`可以定义枚举的方法。

        标准库的 `Option<T>` 用 `Some(T)` 或 `None` 表示值是否存在。`Result<T, E>` 用 `Ok(T)` 或 `Err(E)` 表示成功或失败；在返回兼容 `Result` 的函数中，`结果?` 会取出成功值，遇到错误则提前返回。[可恢复错误与 Result](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html)
1. 函数（function）用 `fn` 声明，参数逐个标类型。返回值类型写在 `->` 后，所有返回路径都要匹配。函数体末尾的表达式就是返回值，提前返回用 `return`。
1. 方法（method）

    结构体可以有多个 `impl`（implementation）块。块里的函数叫关联函数（associated functions），带接收者的叫方法。trait 里也能用 `fn` 声明方法。

    - 第一个参数 `self` 取得实例，`&self` 共享借用，`&mut self` 可变借用。`rect.width` 取字段，`rect.width()` 调方法。
    - 不用实例的关联函数按类型调，如 `let sq = Rectangle::square(3);`。`::` 也用于模块路径。返回类型里的 `Self` 指 `impl` 对应的类型。

    <details>
    <summary>e.g.</summary>

    ```rust
    struct Rectangle {
        width: u32,
        height: u32,
    }

    impl Rectangle {
        fn area(&self) -> u32 {
            self.width * self.height
        }
    }
    // 允许多个
    impl Rectangle {
        // 允许与字段同名
        fn width(&self) -> bool {
            self.width > 0
        }
        fn can_hold(&self, other: &Rectangle) -> bool {
            self.width > other.width && self.height > other.height
        }
        // 不是方法
        fn square(size: u32) -> Self {
            Self {
                width: size,
                height: size,
            }
        }
    }

    fn main() {
        let rect1 = Rectangle {
            width: 30,
            height: 50,
        };
        let rect2 = Rectangle {
            width: 10,
            height: 40,
        };

        println!(
            "The area of the rectangle is {} square pixels.",
            rect1.area()
        );

        if rect1.width() {
            println!("The rectangle has a nonzero width; it is {}", rect1.width);
        }

        println!("Can rect1 hold rect2? {}", rect1.can_hold(&rect2));

        let sq = Rectangle::square(3);
        println!("{}", sq.width)
    }
    ```
    </details>
1. `if 条件 { 表达式1 } else { 表达式2 }` 取执行分支的值，可接 `else if`。普通条件必须是 `bool`，不会像 Ruby 或 JavaScript 那样自动转换。各分支经允许的隐式转换后，类型要能统一。

    例如 `let s: &[i32] = if flag { &[1] } else { &[1, 2] };`。两个数组的长度不同，引用都能转成切片引用 `&[i32]`。
1. `match`

    `match 表达式 { 值1 => 返回值, 值2 => { 其他语句; 返回值 } }` 能匹配任意类型，结果取命中分支的值。跟 `if` 一样，各分支类型要能统一。

    1. 必须穷尽可能的值。`Option<T>` 用 `Some(x)` 和 `None` 就能覆盖。
    2. 用变量名接剩余情况。用不着值就写 `_`，返回单元值写 `_ => ()`。
    3. 只关心一种模式时用 `if let`。

        <details>

        <summary>e.g.</summary>

        ```rust
        let mut count = 0;
        match coin {
            Coin::Quarter(state) => println!("State quarter from {state:?}!"),
            _ => count += 1,
        }
        ```

        等价于

        ```rust
        let mut count = 0;
        if let Coin::Quarter(state) = coin {
            println!("State quarter from {state:?}!");
        } else {
            count += 1;
        }
        ```
        </details>
1. 循环`loop`、`while`、`for-in`

    1. `break` 退出当前循环；`continue` 跳到当前循环的下一次迭代。
    2. `loop` 可以用 `break 表达式` 返回值，例如 `let answer = loop { break 42; };`。`while` 和 `for` 循环的值是 `()`，不支持带值的 `break`。
    3. 循环标签可指定跳出的目标，例如给外层循环标记 `'outer: loop` 后，内层可用 `break 'outer;` 退出外层循环。
