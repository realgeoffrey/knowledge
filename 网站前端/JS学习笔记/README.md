# JS学习笔记

## 目录
1. [性能原理](#性能原理)

    1. [函数](#函数)
    1. [变量、`this`](#变量this)
    1. [闭包（closure）](#闭包closure)
    1. [动态执行JS脚本（执行字符串）](#动态执行js脚本执行字符串)
    1. [欺骗JS词法作用域](#欺骗js词法作用域)
    1. [原型](#原型)
    1. [继承](#继承)
    1. [内存机制](#内存机制)
    1. [内存泄漏](#内存泄漏)
    1. [深复制（深拷贝）实现思路](#深复制深拷贝实现思路)
    1. [数据类型转换](#数据类型转换)
    1. [`||`和`&&`和`??`](#和和)
    1. [浏览器的`事件循环（event loop）`](#浏览器的事件循环event-loop)
    1. [定时器 && 重绘函数](#定时器--重绘函数)
1. [功能归纳](#功能归纳)

    1. [判断数据类型](#判断数据类型)
    1. [循环遍历](#循环遍历)
    1. [异步循环遍历](#异步循环遍历)
    1. [跨域请求](#跨域请求)
    1. [浏览器文档间的数据交互（文档与`<iframe>`、文档与`window.open()`的新窗口）](#浏览器文档间的数据交互文档与iframe文档与windowopen的新窗口)
    1. [Web Storage && cookie && IndexedDB](#web-storage--cookie--indexeddb)
    1. [错误处理机制](#错误处理机制)
    1. [预加载](#预加载)
    1. [判断对象、方法是否定义](#判断对象方法是否定义)
    1. [浏览器缓存](#浏览器缓存)
1. [编程技巧](#编程技巧)

    1. [JS代码风格规范（coding style guide）](#js代码风格规范coding-style-guide)
    1. [编程实践（programming practices）](#编程实践programming-practices)
    1. [函数防抖、函数节流](#函数防抖函数节流)
    1. [自执行匿名函数（拉姆达，λ，lambda）](#自执行匿名函数拉姆达λlambda)
    1. [Tips](#tips)
1. [事件相关](#事件相关)

    1. [事件绑定](#事件绑定)
    1. [事件流（event flow）](#事件流event-flow)
    1. [WAP端相关](#wap端相关)
1. [DOM操作](#dom操作)

    1. [获取位置信息](#获取位置信息)
    1. [节点与视口距离关系](#节点与视口距离关系)
    1. [节点是否在首屏](#节点是否在首屏)
    1. [判断滚动定位](#判断滚动定位)
    1. [进行文档滚动](#进行文档滚动)
    1. [DOM相对位置](#dom相对位置)
    1. [DOM修改](#dom修改)
    1. [`Node`与`Element`](#node与element)
    1. [`attribute`与`property`](#attribute与property)
    1. [jQuery相关](#jquery相关)

---
## 性能原理

### 函数
1. 每个函数都是一个`Function`对象，像普通对象一样拥有**属性**和**方法**。

    1. 函数拥有

        1. `length`：希望接收的命名参数个数（计数到`默认参数`或`剩余参数`之前的形参）
        2. `name`：函数名
        3. `prototype`：普通函数声明会创建这个自有属性，供 `new` 设置实例原型使用。

            箭头函数和 `bind` 生成的函数通常没有自有的 `prototype`。箭头函数不能用 `new`。绑定函数能否用 `new`，看被绑定的函数能不能构造实例。
    2. 以下属性已废弃或不属于标准，建议避免使用。

        1. `arguments.callee` 在非严格模式、简单参数列表的函数中指向函数自身。严格模式或使用了默认参数、剩余参数、解构时，读取会抛出 `TypeError`。
        2. `函数对象.caller` 在部分非严格模式函数中能取到调用方。严格模式函数上不能这样读取。
        3. `arguments.caller` 不是标准属性。
2. 没写 `return` 时，普通函数直接调用默认返回 `undefined`，`new` 默认返回 `this`。
3. 创建函数的方式：

    >函数也是值。

    1. 函数声明（函数语句）

        `function 名字 (多个参数) {/* 函数体 */}`

        >函数名绑定在所在作用域。

    >赋值右侧的函数、用作实参的函数、箭头函数都属于表达式。

    2. 函数表达式（function expression）

        1. `var 名字 = function 内部名字 (多个参数) {/* 函数体 */}`（或`var 名字 = (多个参数) => {/* 函数体 */}`）
        2. `(function 内部名字 (多个参数) {/* 函数体 */}())`（或`((多个参数) => {/* 函数体 */})()`）

        >函数名绑定在函数表达式内部函数体中。

    >脚本解析时就能识别声明和表达式。函数声明可提前调用，`var f = function () {}` 只提升 `var f`，执行到赋值时 `f` 才是函数。

    3. ~~构造函数~~

        `var 名字 = new Function([多个参数, ]函数体字符串);`

        >`Function(...)` 与 `new Function(...)` 相同。调用构造函数时才解析函数字符串，可能妨碍引擎优化。自由变量从全局找，`this` 仍看调用方式和函数自身的严格模式。
4. [匿名函数](#自执行匿名函数拉姆达λlambda)、[箭头函数](../前端内容/标准库文档.md#箭头函数)

    可以赋给变量、用作回调或返回值，也可以立即调用。

    ><details>
    ><summary>给函数表达式起个内部名字，方便在调用栈里区分多个 <code>anonymous</code>。</summary>
    >
    >e.g.
    >
    > ```js
    > var func1 = function func2() { // 其中函数名`func2`只能在函数体内部使用。
    >    console.log(typeof func1);  // => function
    >    console.log(typeof func2);  // => function
    > };
    >
    > func1();
    >
    > console.log(typeof func1);     // => function
    > console.log(typeof func2);     // => undefined
    > ```
    ></details>
5. 实例化（`new`）一个构造函数

    >1. 同一个构造函数能创建多个独立实例。
    >2. 普通函数声明可以用作构造函数；箭头函数、对象方法简写和异步函数不能用 `new` 调用。

    1. 一般情况下，写在 `this` 上的属性归实例，写在 `构造函数.prototype` 上的属性由实例共享。构造函数里的 `var` 和函数声明只在函数内可见。
    2. <details>

        <summary>构造函数另返回一个普通对象时，<code>new 构造函数() instanceof 构造函数</code> 可能为 <code>false</code>。</summary>

        ```js
        class Foo {
          constructor () {
            return Object.create(null)
          }
        }
        console.log(new Foo() instanceof Foo)   // => false


        function Foo2 () {
          return {}
        }
        console.log(new Foo2() instanceof Foo2) // => false
        ```
        </details>

    >1. `new Func`等价于：`new Func()`。
    >2. `new Obj().func()`等价于：`(new Obj()).func()`（先新建实例，再调用实例的方法/原型链上方法）。
    >3. `new Obj.func()`等价于：`new (Obj.func)()`、`new (Obj.func)`、`new Obj.func`（新建实例）。

    - <details>

        <summary><code>new</code>一个构造函数执行的步骤</summary>

        e.g. `var newObj = new Func(para1, para2);`。这里假设 `Func` 是普通构造函数，`Func.prototype` 是对象。完整语义用 `Reflect.construct(Func, [para1, para2])`。

        1. 创建一个空对象（假设为obj）：

            `var obj = {};`
        2. 设置obj的`[[Prototype]]`指向构造函数的原型对象：

            `obj.__proto__ = Func.prototype;`（或`Object.setPrototypeOf(obj, Func.prototype);`）

        >第一、二步骤也可以用`var obj = Object.create(Func.prototype);`替代。

        3. 使用obj作为上下文调用构造函数，并传入参数：

            `var result = Func.apply(obj, [para1, para2]);`
        4. `Func` 返回对象（含函数）就用它，否则用 `obj`。
        </details>
6. <a name="函数-参数"></a>参数

    1. 形参已声明，函数体顶层不能再用 `let` 或 `const` 声明同名变量（`var` 可以）。
    2. **参数默认值**

        1. 默认值惰性求值。e.g. `function f(x = g()) {}` 只在调用 `f()` 或 `f(undefined)` 时执行 `g()`，传 `null` 不执行。
        2. 从左到右求值，能用前面已初始化的参数，看不到函数体内的变量和函数。带默认值的参数列表不能重名。

            ><details>
            ><summary>e.g.</summary>
            >
            >```js
            >function f1(y1 = x1) {     // 参数作用域中，x1没有定义，向父级作用域取值，取不到则报错
            >  let x1 = 'x1'
            >  console.log(y1)
            >}
            >f1()                       // ReferenceError: x1 is not defined
            >
            >
            >let x2 = 'outer x2'
            >function f2(y2 = x2) {     // 参数作用域中，x2没有定义，向父级作用域取值
            >  let x2 = 'x2'
            >  console.log(y2)
            >}
            >f2()                       // => 'outer x2'
            >
            >
            >let x3 = 'outer x3'
            >function f3(x3, y3 = x3) { // 参数作用域中，x3是传参定义的值，不向父级作用域取值
            >  console.log(y3)
            >}
            >f3()                       // => undefined
            >f3(3)                      // => 3
            >
            >
            >let x4 = 'outer x4'
            >function f4(x4 = x4) {     // 参数作用域中，实际执行类似let x = x，暂时性死区导致报错
            >
            >}
            >f4()                       // ReferenceError：x4 尚未初始化
            >```
            ></details>
    3. 可选参数多时，放进对象里解构，给参数和属性分别设默认值。

        >e.g. `function func ({ para1 = 'default', para2 } = {}) {}`
    4. 一次调用能传多少个参数取决于引擎。数组很大时，避免直接 `fn(...arr)` 或 `fn.apply(null, arr)` 展开所有元素。

    - 想方便扩展，可以只合并可选参数，也可以合并全部参数。

        ```js
        // 方便扩展
        function func1 (必填1, 必填2, { 可选1 = '默认值1' } = {}) {}
        function func2 ({ 必填1, 必填2, 可选1 = '默认值1' } = {}) {}

        // 不方便扩展
        function func3 (必填1, 必填2, 可选1 = '默认值1') {}
        ```
7. [变量、`this`](#变量this)的取值

- 根据函数字符串重新创建函数：[动态执行JS脚本（执行字符串）](#动态执行js脚本执行字符串)

- 其他函数相关概念

    1. 函数防抖、函数节流。

        e.g. [防抖函数、节流函数](../JS方法积累/手写代码/README.md#防抖函数节流函数)
    2. 柯里化（currying）

        把 `f(a, b, c)` 拆成 `f(a)(b)(c)`。每次只传一个参数，没传完就返回接收下一个参数的函数。e.g. [柯里化](../JS方法积累/手写代码/README.md#柯里化)
    3. 惰性函数（Lazy Function）

        第一次调用时判断条件，选定实现并替换自己。以后直接用选好的实现，省去重复判断。
    4. 仅执行一次函数

        ```js
        // e.g.
        function a(func) {
          let called = false;   // 利用闭包
          return function () {
            if (!called) { called = true; func.apply(this, arguments); }
          };
        }
        ```

### 变量、`this`
1. `变量`（[词法作用域](../程序员的自我修养/README.md#词法作用域动态作用域)）

    1. <details>

        <summary>变量从哪找，看函数写在哪。</summary>

        1. ES5

            函数调用会创建函数作用域，函数表达式也适用。ES5 的 `catch (e)` 另有自己的异常参数作用域。

            >内部可以按词法嵌套访问外部作用域中的绑定，外部不能直接访问函数的局部绑定。
        2. ES6

            在ES5的基础上，增加块级作用域概念（[`let`、`const`](../前端内容/标准库文档.md#letconst)）。
        </details>

        >把函数交给别人调用，改的是调用位置和时机，作用域不变。
    2. 从当前作用域向外一层层找，最远找到全局。

        >1. 为未声明的名字赋值时，非严格模式通常在全局对象上创建属性；严格模式（包括 ES 模块）抛出 `ReferenceError`。
        >2. 读取未声明的变量会抛出 `ReferenceError`。`typeof 未声明的变量` 是例外，返回 `"undefined"`。若已有 `let` 等声明、变量尚在暂时性死区，连 `typeof` 也会报错。
    3. 找到同名变量或函数就停，内层「遮蔽」外层。

        >浏览器经典脚本的顶层 `var` 通常可通过 `window.某变量` 访问。顶层 `let`、`const` 和模块变量不会因此成为 `window` 的属性。
    4. 产生[闭包](#闭包closure)

        <details>
        <summary>e.g. 词法作用域</summary>

        ```js
        function foo () {
          console.log(a)
        }

        function bar () {
          var a = 2
          foo()
        }

        var a = 1
        bar() // => 1

        // JS是词法作用域的流程：执行 foo 函数，先从 foo 函数内部查找是否有局部变量 a，如果没有，就根据书写的位置（声明位置），查找上面一层的代码，也就是 a 等于 1，所以结果会打印 1。
        // 假设使用动态作用域：执行 foo 函数，依然是从 foo 函数内部查找是否有局部变量 a。如果没有，就从调用函数的作用域，也就是 bar 函数内部查找 a 变量，所以结果会打印 2。
        ```
        </details>

        回调里的变量也按声明位置查找。
    5. 声明

        >在[JS的预编译](../前端内容/基础知识.md#js的预编译)阶段进行提升（hoisting）。

        0. [`let`、`const`](../前端内容/标准库文档.md#letconst)
        1. 变量声明（`var`）

            `var a = 2` 只提升声明 `var a`，赋值 `a = 2` 留在原地。即使这行没执行到，声明也生效。

            ><details>
            ><summary>e.g.</summary>
            >
            >```js
            >(function () {
            >    console.log(a);    // undefined
            >    var a = 2;
            >    console.log(a);    // 2
            >})();
            >
            >// 等价于：
            >(function () {
            >    var a;
            >    console.log(a);    // undefined
            >    a = 2;
            >    console.log(a);    // 2
            >})();
            >```
            ></details>

            1. 浏览器经典脚本顶层用 `var` 新建的全局属性不可配置。非严格模式下，给未声明的名字赋值新建的全局属性通常可配置。函数里的局部变量不挂到全局对象上。
            2. 重复的 `var` 声明会被忽略，赋值照常执行。

            >建议：总是把所有变量声明都放在函数顶部，而不是散落在各个角落。
        2. 函数声明

            1. 函数声明提升后就能调用。
            2. 避免在 `if` 等块内声明函数。ES6 严格模式下只在块内可见，非严格模式下还可能影响块外的同名变量。
        3. 函数表达式（Function expressions）声明

            `var a = function () {...};` 只提升 `var a`。赋值前调用 `a()` 会报 `TypeError`。

            ><details>
            ><summary>e.g.</summary>
            >
            >```js
            >// 以下两次调用分开测试，第一处抛错后不会再往下执行
            >foo() // TypeError: foo is not a function
            >bar() // ReferenceError: bar is not defined
            >
            >var foo = function bar () {}
            >```
            ></details>
        4. 同名的变量声明和函数声明（不是函数表达式）

            在允许重复声明的同一作用域里，先看函数声明，再看实际执行的赋值。

            1. 重复声明函数，后面的覆盖前面的。`var a;` 不改变已有的值。
            2. 执行到 `var a = 1;` 时，`a` 就变成 `1`。即使函数声明写在后面也一样。

            ><details>
            ><summary>e.g.</summary>
            >
            >```js
            >var a1 = 1;
            >function a1() {}
            >console.log(a1);    // 1
            >
            >function b2() {}
            >var b2 = 1;
            >console.log(b2);    // 1
            >
            >var c3;
            >function c3() {}
            >console.log(c3);    // function
            >
            >function d4() {}
            >var d4;
            >console.log(d4);    // function
            >```
            ></details>

        >建议：先声明再使用；把函数声明紧接着放在变量声明之后。

    - 变量命名规范（包含：方法名、类名等所有变量名）

        1. 常用英文字母、数字、`_` 和 `$`，不能以数字开头。

            >还可以使用符合 Unicode 标识符规则的字符，如汉字。
        2. 不能使用~~关键字~~、~~保留字~~

            - `undefined`不是保留关键字。

                全局的 `window.undefined`、`global.undefined` 只读。局部变量仍可叫 `undefined`，会遮蔽全局值。`void 0` 始终得到 `undefined`。

            >[MDN：关键字](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Lexical_grammar#关键字)。
        3. 区分大小写
        >一般推荐的多个单词隔断方式：小驼峰、大驼峰；（表示常数：）全大写+单词用`_`分割。
2. `this`（函数调用方式）

    >下文示例按浏览器里的非严格模式经典脚本执行，顶层 `this` 是 `window`。Node.js 的 CommonJS 文件顶层 `this` 是初始的 `module.exports`，ES 模块的顶层 `this` 是 `undefined`。

    1. 非箭头函数

        >`this`取值类似于[动态作用域](../程序员的自我修养/README.md#词法作用域动态作用域)。

        普通函数的 `this` 看调用方式。

        1. 直接调用 `f()` 或立即执行 `(function () {}())`，非严格模式下是全局对象，严格模式下是 `undefined`。
        2. 方法调用 `obj1.obj2.func()`，看最后一个点左边的对象，这里是 `obj1.obj2`。
        3. `call`、`apply` 可以指定本次调用的 `this`，`bind` 则返回绑定了 `this` 的新函数（见 [this替代](../前端内容/标准库文档.md#this替代)）。

            严格模式下，传什么就用什么。非严格模式下，对象原样用，原始值会被包装，没传或传 `null`、`undefined` 则用全局对象。
        4. 构造函数实例化（如：`new RegExp()`）

            `this`：新实例对象

            >`new (func.bind(传入的值))()`的`this`是新实例对象，而不是 ~~`bind`传入的值~~。

        已经 `bind` 过的函数，普通调用时再用 `call`、`apply` 或 `bind` 也换不掉原来的 `this`。用 `new` 时忽略绑定的 `this`，已绑定的参数仍生效。

        <details>
        <summary>e.g.</summary>

        ```js
        var x = "global";

        function windowTest() {
          console.log(this.x);
          console.log(_test());
          console.log(
            (function () {
              return this.x;
            })(),
          );

          function _test() {
            return this.x;
          }
        }

        /* window：方法没有对象调用（直接函数调用、立即调用的函数表达式，且与作用域无关） */
        windowTest(); // => global => global => global
        console.log("------------------");
        var obj1 = {
          x: 1,
          test1: function () {
            var that = this;

            return function () {
              console.log(this.x);
              console.log(that.x);
            };
          },
          test2: function () {
            console.log(this.x);
          },
        };
        obj1.test1()(); // => global => 1
        console.log("------------------");

        var { test1 } = obj1;
        test1()(); // => global|global
        console.log("------------------");

        setTimeout(obj1.test1(), 0); // => global => 1
        setTimeout(obj1.test2, 0); // => global

        /* 上级对象：函数作为某个对象的方法调用 */
        var obj2 = {};
        obj2.x = 2;
        obj2.func = windowTest;
        obj2.func(); // => 2 => global => global
        console.log("------------------");

        /* 新实例对象：构造函数 */
        function Test() {
          this.x = 3;
          console.log(this.x);
          console.log(_test());
          console.log(
            (function () {
              return this.x;
            })(),
          );

          function _test() {
            return this.x;
          }
        }

        var obj3 = new Test(); // => 3 => global => global
        console.log("------------------");

        /* 传入的指定对象：apply或call调用 */
        var obj4 = { x: 4 };
        obj2.func.call(obj4); // => 4 => global => global
        console.log("------------------");
        ```
        </details>

        ><details>
        ><summary>把 <code>window.open</code> 挂到另一个对象上，调用时换了 <code>this</code>，可能报 <code>Illegal invocation</code>。</summary>
        >
        >```js
        >// e.g.
        >const a = {
        >  b: window.open
        >}
        >
        >a.b()           // TypeError: Illegal invocation
        >a.b.call({})    // TypeError: Illegal invocation
        >a.b.call(null)  // 正常
        >```
        ></details>
    2. 箭头函数

        箭头函数没有自己的 `this`，按[词法作用域](../程序员的自我修养/README.md#词法作用域动态作用域)往外找最近一层的 `this`。e.g. `a.bar()` 返回的箭头函数沿用 `bar` 的 `this`，即 `a`。把 `bar` 取出来再调用，结果就可能变了。

        ><details>
        ><summary>e.g.</summary>
        >
        >```js
        >var a = {
        >  foo: () => { // 箭头函数
        >    return () => {
        >      console.log(this)
        >    }
        >  },
        >  bar () {     // 非箭头函数（简写的方法）
        >    return () => {
        >      console.log(this)
        >    }
        >  }
        >}
        >
        >a.foo()()        // => 全局对象
        >a.bar()()        // => a
        >
        >var b = a.bar
        >b()()            // => 全局对象
        >
        >
        >var foo1 = () => {console.log(this)}       // 箭头函数
        >var foo2 = function () {console.log(this)} // 非箭头函数
        >
        >var obj2 = {
        >  foo1: foo1,
        >  foo2: foo2
        >}
        >
        >var obj1 = {
        >  obj2: obj2
        >}
        >
        >obj1.obj2.foo1() // => 全局对象
        >obj1.obj2.foo2() // => obj2
        >
        >
        >var c = {
        >  d: {
        >    e: () => {
        >      console.log(this)
        >    }
        >  }
        >}
        >
        >c.d.e()          // => 全局对象
        >```
        ></details>

    - 回调函数里的`this`

        1. 回调函数是非箭头函数：取决于回调函数在代码实现逻辑里如何被调用。

            e.g. 浏览器中，`window.setTimeout` 调用普通回调时指定的 `this` 是 `window`，严格模式下也一样。`addEventListener` 调用普通监听函数时，`this` 是 `event.currentTarget`。两者都假设回调未绑定 `this`。
        2. 回调函数是箭头函数：与箭头函数一致。

<details>
<summary>e.g.</summary>

```js
function F() {
  this.func = function () {
    console.log("1");
  };

  func = function () {
    console.log("2");
  };

  return;
}

F.func = function () {
  console.log("3");
};
F.prototype.func = function () {
  console.log("4");
};

var func = function () {
  console.log("5");
};

function func() {
  console.log("6");
}

func(); // => 5
var a = new F();
a.func(); // => 1
func(); // => 2
new F.func(); // => 3
new F().func(); // => 1
new new F().func(); // => 1  === new (new F()).func();
```
</details>

### 闭包（closure）
>闭包依赖[词法作用域](../程序员的自我修养/README.md#词法作用域动态作用域)。

1. 函数和它创建时的词法环境合起来就是闭包。
2. 外层函数返回后，内部函数还能读写外层变量。记住的是同一个变量，值改了，下次读到的也跟着变。

- 产生效果：

    1. 用闭包封装私有变量和方法，只对外提供指定的读写入口（特权方法）。
    2. 只要闭包仍可访问，之后还会用到的数据就会保留。长期持有捕获大对象的回调可能增加内存占用。

><details>
><summary>e.g.</summary>
>
>下面几个循环分别运行。关键在于回调读的是同一个变量，还是每轮循环单独创建的变量。
>
>```js
>for (var i = 0; i < 3; i++) {
>    // 所有回调共享同一个 i
>    setTimeout(function () {
>        console.log(i);         // => 3 => 3 => 3（闭包作用：每个结果都同一个值）
>    }, 0);
>}
>
>for (var i = 0; i < 3; i++) {
>    // 每次立即调用都创建一个新的形参 para
>    (function (para) {
>        setTimeout(function () {
>            console.log(para);  // => 0 => 1 => 2（结果是传入进匿名函数的参数）
>        }, 0);
>    }(i));
>}
>
>for (var i = 0; i < 3; i++) {
>    // 每轮创建一个新的块级变量 num
>    let num = i;
>    setTimeout(function () {
>        console.log(num);       // => 0 => 1 => 2
>    }, 0);
>}
>
>// 把 let 写在 for 的初始化位置，每轮有自己的 i
>for (let i = 0; i < 3; i++) {
>    setTimeout(function () {
>        console.log(i);        // => 0 => 1 => 2
>    }, 0);
>}
>
>// i 每轮独立，但回调读的是共享的 var num
>for (let i = 0; i < 3; i++) {
>    var num = i;
>    setTimeout(function () {
>        console.log(num);        // => 2 => 2 => 2
>    }, 0);
>}
>
>// 把 let 声明移到循环外，回调就又共享同一个 j 了
>let j; // 或`var j`
>for (j = 0; j < 3; j++) {
>    setTimeout(function () {
>        console.log(j);        // => 3 => 3 => 3
>    }, 0);
>}
>```
></details>

### 动态执行JS脚本（执行字符串）
1. 字符串转换为执行的JS代码：

    1. 浏览器：`eval`、`new Function`、`setTimeout/setInterval`
    2. Node.js：`eval`、`new Function`、`vm`模块

    ```js
    // 只用于演示。不要执行不可信的字符串，Node.js 的 vm 也不能安全隔离不可信代码

    var a = 'console.log("aa")';
    var b = 'console.log("bb")';
    var c = 'console.log("cc")';
    var d = 'console.log("dd")';

    // 以下均会执行字符串内容
    eval(a);
    new Function(b)();
    setTimeout(c, 0);   // Node.js已不支持第一个参数传字符串
    const timer = setInterval(d, 1000); // 仅浏览器，结束时调用 clearInterval(timer)
    ```

    ```js
    // Node.js

    var e = 'console.log("ee")';
    const vm = require("node:vm");
    const script = new vm.Script(e);
    script.runInThisContext();
    ```
2. 根据函数源码重新创建函数：`` eval(`(${func.toString()})`) ``或`new Function("return " + func.toString())()`

    >`func.toString()` 只给出源码，不带原来的闭包、绑定的 `this` 和额外添加的属性。即使能重新创建，执行结果也可能不同。下面只说明思路，不能通用地复制函数。

    ```js
    function cloneFunction(func) {
      const funcStr = func.toString();
      try {
        // 或：return new Function("return " + funcStr)();
        return eval("(" + funcStr + ")"); // 不支持：`a={b(){}};`中`a.b`方法（以及后面catch还报错的）
      } catch {
        try {
          // 或：return new Function("return function " + funcStr)();
          return eval("(function " + funcStr + ")"); // 不支持：任何native code方法（包括.bind新创建的函数）
        } catch {
          return func; // 暂不处理、直接返回：任何native code方法（包括.bind新创建的函数）
        }
      }
    }
    ```

### 欺骗JS词法作用域
`eval`、`with` 能在运行时改变变量查找结果，会妨碍 JIT 优化。尽量避免，尤其别执行不可信的字符串。

1. `eval`

    直接调用 `eval(字符串)` 能访问调用处的局部变量。下面只在调用处和传入的代码都处于非严格模式时输出 `1 3`。严格模式下，`eval` 内声明的 `var b` 留在内部，外面仍输出 `1 2`。间接调用如 `(0, eval)(字符串)` 则在全局作用域执行。

    ```js
    // e.g.
    function foo (str, a) {
      eval(str)         // 改变词法作用域
      console.log(a, b)
    }

    var b = 2
    foo('var b = 3', 1) // => 1 3
    ```

    - 浏览器里给 `setTimeout/setInterval` 传字符串、给 `new Function` 传函数体字符串，也会动态执行代码，但它们从全局找变量。
    - 从 ECMAScript 2025 起，后续脚本的全局`let`、`const`或`class`声明可以遮蔽非严格`eval`创建的同名全局`var`。原值仍可通过`globalThis`访问。若同名全局词法声明已存在，`eval`再尝试创建全局`var`仍会抛出`SyntaxError`。
2. `with`

    严格模式下使用 `with` 会报语法错误。下面假设外层没有声明 `a`，代码在非严格模式下执行。

    ```js
    // e.g.
    function foo (obj) {
      with (obj) { // 为形参obj创建作用域
        a = 2      // 作用域中查找变量a并赋值（若查找不到则向上查找，顶层也找不到则创建一个全局变量）
      }
    }

    var o1 = { a: 1 }
    foo(o1)
    console.log(o1.a)    // => 2

    var o2 = {}
    foo(o2)
    console.log(o2.a, a) // => undefined 2
    ```

### 原型
1. 构造函数、原型对象、实例、原型链

    1. 普通构造函数 `F` 自带 `F.prototype`。默认有 `F.prototype.constructor === F`。实例共享的方法就放在这里。
    2. 通常 `Object.getPrototypeOf(new F()) === F.prototype`。注意区分 `F` 自身的原型 `Object.getPrototypeOf(F)`。

        >用 `Object.getPrototypeOf(对象)` 读取原型，用 `Object.setPrototypeOf(对象, 原型对象)` 修改。下面例子中的 `对象.__proto__` 是旧写法，可能被同名属性遮蔽，`Object.create(null)` 也不继承这个访问器。

    3. 读属性先查自己，再顺着 `[[Prototype]]` 往上找，找到就停，查到 `null` 就到头了。普通的 `{}` 经过 `Object.prototype`，`Object.create(null)` 直接到头。

        ```js
        Object.getPrototypeOf(Object) === Function.prototype
        Object.getPrototypeOf(Function.prototype) === Object.prototype
        Object.getPrototypeOf(Object.prototype) === null
        ```

    <details>
    <summary>e.g.</summary>

    ```js
    var A = function () {};
    var a = new A();

    console.log('原型与构造函数：', A.prototype.constructor === A)
    console.log('实例与原型：', a.__proto__ === A.prototype)
    console.log('实例与构造函数:', a.__proto__.constructor === A)

    /*
     若a.constructor无定义，则向上查找a.__proto__.constructor；
     若依然没有定义，则继续向上查找a.__proto__.__proto__.constructor；
     ...
     直到原型链终点。
    */

    console.log(a.__proto__.__proto__ === Object.prototype)
    console.log(a.__proto__.__proto__.__proto__ === null)
    ```
    </details>
2. 整个替换 `prototype` 后，可补上指回构造函数的 `constructor`。

    ```js
    var A = function () {};

    A.prototype = {
        other: '...'
    };

    if (typeof Object.defineProperty === 'function') {

        // 和普通构造函数的默认 constructor 一样，可写、可配置、不可枚举
        Object.defineProperty(A.prototype, 'constructor', {
            value: A,
            writable: true,
            configurable: true
        });
    } else {
        A.prototype.constructor = A;
    }
    ```
3. 通过**原型链**实现**继承**

- 创建不继承 `Object.prototype` 的空对象

    `Object.create(null)`或`Object.setPrototypeOf({}, null)`

    >`{}`等价于：`Object.create(Object.prototype)`

### 继承
1. 继承原理

    1. 子类继承父类属性：在子类构造函数体内调用父类构造函数。
    2. 子类继承父类原型链：

        1. `Son.prototype = Object.create(Father.prototype)` 只连接原型链。写成 `new Father()` 会多执行一次父类构造函数，还会把实例属性放到子类原型上。
        2. 使用ES6的`class-extends`则自动实现
2. 继承方式

    1. ES6：`class-extends`

        `super()` 先让父类创建实例，子类再给 `this` 加属性。因此也**能继承原生构造函数**。

        ```js
        class Father {
          constructor (...args) {   // 可省略
            // this.
          }

           父类方法 () {}
        }

        class Son extends Father {
          constructor (...args) {   // 可省略
            super(...args)
            // this.
          }

          子类方法 () {}
        }


        /* 使用测试 */
        Son.__proto__  === Father                       // => true
        Son.prototype.__proto__ === Father.prototype    // => true


        var father1 = new Father('父para')
        var son1 = new Son('子para1', '子para2')

        son1.__proto__.__proto__ === father1.__proto__  // => true
        ```
    2. ES5模拟：寄生组合式继承

        先创建子类实例，再调用父类给 `this` 加属性。这样拿不到某些原生构造函数创建的内部状态。

        ```js
        /* 父类定义： */
        function Father(fatherPara) {
            // 函数内用 var 声明的局部变量，需要通过闭包才能在外部间接访问

            /* 父类属性 */
            this.父类属性 = fatherPara;
        }

        /* 父类原型链 */
        Father.prototype.父类原型链方法 = function () {};


        /* 子类定义： */
        function Son(sonPara1, sonPara2) {
            /* 子类继承父类属性 */
            Father.call(this, sonPara1);

            /* 子类属性 */
            this.子类属性 = sonPara2;
        }

        /* 子类继承父类原型链 */
        Son.prototype = Object.create(Father.prototype, {
            constructor: { value: Son, writable: true, configurable: true }
        });

        // 若还要继承父类的静态方法，可在 ES6 环境补上这一行
        // Object.setPrototypeOf(Son, Father);

        /* 子类原型链 */
        Son.prototype.子类原型链方法 = function () {};


        /* 使用测试 */
        // 仅执行上面的 Object.setPrototypeOf 后，Object.getPrototypeOf(Son) === Father 才为 true
        Son.prototype.__proto__ === Father.prototype;   // => true


        var father1 = new Father('父para');
        var son1 = new Son('子para1', '子para2');

        son1.__proto__.__proto__ === father1.__proto__  // => true
        ```

        ><details>
        ><summary>「子类继承父类原型链」可改为的不使用<code>Object.create</code>方式</summary>
        >
        >```js
        >(function (subType, superType) {
        >    function _object(o) {
        >        function F() {}
        >        F.prototype = o;
        >        return new F();
        >    }
        >
        >    var prototype = _object(superType.prototype);
        >    prototype.constructor = subType;
        >    subType.prototype = prototype;
        >}(Son, Father));
        >```
        ></details>

### 内存机制
1. JS自动完成内存分配、[回收](../前端内容/基础知识.md#垃圾回收)。
2. [变量](../前端内容/基础知识.md#js数据类型)在内存中的存储

    下文用栈、堆示意值复制与对象共享。ECMAScript 规定可观察的行为，实际存储位置和优化策略由引擎决定。

    1. 栈内存（stack）：

        函数调用时入栈，返回时出栈。调用层次过深可能栈溢出。函数返回后，闭包仍能访问它捕获的变量。
    2. 堆内存（heap）：

        可以把对象想成存放在堆里。多个变量可以引用同一个对象，垃圾回收器会回收不再可达的对象。
3. 变量的值传递

    给变量赋值、给函数传参都是**值传递**。原始值直接复制，对象则复制指向它的引用。

    1. 引用赋值与浅复制

        1. `const b = a` 复制引用，两个变量指向同一对象。
        2. `const b = {...a}` 浅复制自有可枚举属性。`b.x = 1` 不改 `a.x`，但若 `b.obj === a.obj`，改 `b.obj.x` 两边都能看见。
    2. 引用数据类型的深复制（深拷贝）

        1. 递归复制需要独立修改的对象和数组。对于同一对象的多次引用，要考虑在副本里保留这种关系。
        2. 深复制通常比浅复制花费更多时间和内存。支持哪些类型，看具体实现。

    - 数组（对象）的值传递

        >对于数组`arr`或对象`obj`。

        1. 清空数组（对象）

            1. 不改变原始数组（对象）

                `arr = []   // （新赋值一个空数组）`

                >对象：`obj = {}   // （新赋值一个空对象）`
            2. 改变原始数组（对象）

                `arr.length = 0`或`arr.splice(0, arr.length)`

                >对象：遍历属性并`delete`
        2. 在函数里修改副本，避免改动调用方传入的数组或对象

            >下面的浅复制只隔离第一层，改嵌套对象的属性仍会影响原数据。

            1. 浅复制：

                1. `arr = [...arr]`（ES6的展开元素）

                    >对象：`obj = {...obj}`
                2. `[...arr] = arr`（ES6的解构赋值的剩余参数）

                    >对象：`({...obj} = obj)`
                3. `arr = arr.slice()`或`arr = arr.concat()`或`arr = Array.from(arr)`

                    >对象：`obj = Object.assign({}, obj)`（不推荐用：~~`obj = Object.create(obj)`~~）
                4. 一层[循环遍历](#循环遍历)赋值
            2. [深复制（深拷贝）](#深复制深拷贝实现思路)。
4. <details>

    <summary>存储、值传递步骤举例</summary>

    ```js
    // e.g.
    var a = 'test1';            // i
    var b = {'key': 'test1'};   // ii
    var c = a;                  // iii
    c = 'test2';                // iv
    var d = b;                  // v
    d['key'] = 'test2';         // vi
    ```

    1. 进入作用域时，新声明的 `var a`、`b`、`c`、`d` 初始化为 `undefined`。执行到第 i 行，给 `a` 赋值 `'test1'`。
    2. 第 ii 行创建对象，`b` 保存对它的引用。
    3. 第 iii 行把 `a` 的值复制给 `c`，两者都是 `'test1'`。
    4. 第 iv 行给 `c` 重新赋值，`c` 是 `'test2'`，`a` 仍是 `'test1'`。
    5. 第 v 行把 `b` 的值复制给 `d`，两个变量引用同一个对象，`b === d`。
    6. 第 vi 行修改这个对象的 `key`，所以 `b.key` 和 `d.key` 都是 `'test2'`。
    </details>

### 内存泄漏
> 内存泄漏指程序已不再需要的数据仍被保留，长期占用内存。

- 常见的引用来源。对象是否可回收，取决于从垃圾回收根是否仍能到达它：

    1. 全局变量仍引用的对象通常会长期保留。用[严格模式（`"use strict"`）](../前端内容/标准库文档.md#严格模式)避免意外创建全局变量。
    2. 可达的闭包可能保留其引用的数据，及时释放不再需要的回调。
    3. 被遗忘的定时器或事件监听的回调函数：不使用时及时清除。
    4. 开发者工具可能为展开查看而保留输出的对象，排查泄漏时需考虑这类引用。

1. 被删节点和自身监听器互相引用，仍可回收。如果 `window`、`document` 上的回调还引用它，销毁时记得解绑。

    >jQuery 的 `empty` 清后代，`remove` 连自身也删。两者会清掉被删节点的 jQuery 事件和数据（data、promise 等）。`detach` 保留这些数据。
2. <details>

    <summary>删除 DOM 后，清掉对节点和后代的引用，e.g. 变量设为 <code>null</code>。</summary>

    ![内存泄漏图](./images/memory-leak-1.gif)

    ```js
    var refA = document.getElementById('refA');
    var refB = document.getElementById('refB');
    document.body.removeChild(refA);  // 尽管删除了，但DOM#refA不能GC回收，因为存在变量refA对它的引用

    refA = null;  // 将变量refA对DOM#refA引用释放，但因为子元素的间接引用，还是无法回收DOM#refA

    // 变量refB对DOM#refA的间接引用(变量refB引用了DOM#refB，而DOM#refB属于DOM#refA)

    refB = null;  // 将变量refB对DOM#refB的引用释放，DOM#refA和DOM#refB就可以被GC回收
    ```

    1. 黄色是指直接被JS变量所引用，在内存里。
    2. 红色是指间接被JS变量所引用，DOM#refA被DOM#refB间接引用，因此即使变量refA被清空，也没DOM被回收。
    3. DOM#refB由于属于parentNode，只要引用它的变量不释放，它所有的父元素（图中红色部分）都不会被删除。
    </details>

>引擎修了一些泄漏 bug，业务代码仍可能留住不再用的对象。Node.js 里这类问题尤其隐蔽。

- 关于内存优化的重要性

    1. 减少OOM（Out Of Memory，内存不足），提高应用稳定性
    2. 减少卡顿，提高应用流畅度
    3. 减少内存占用，提高应用后台运行时的存活率
    4. 减少异常发生和代码逻辑隐患

- 内存泄漏的排查

    1. Chrome DevTools

        1. 在 Performance 面板勾选 Memory，录制几次相同的操作，如反复打开、关闭弹窗。看每次回收后内存能否降到原来的水平。
        2. 在 Memory 面板选 Heap snapshot，操作前后各拍一份快照。打开后一份，选 Comparison 和前一份比较，找出数量持续增加的对象。
        3. 选中实例，在 Retainers 里顺着引用往上找。e.g. 已关闭的弹窗还被 `window` 上的事件回调引用，就检查关闭时有没有解绑。

        >Shallow size 是对象本身占用的内存，Retained size 是该对象不可达后连同它独占的数据可释放的内存。`performance.memory` 已废弃，单次读数也不足以判断泄漏。
    2. Node.js

        在相同负载下定期比较 `process.memoryUsage()`。`heapUsed` 看 V8 堆的使用量，`rss` 看整个进程的常驻内存。需要定位具体对象时，可在测试环境用 `require("node:v8").writeHeapSnapshot()` 拍快照，导入 Memory 面板比较。拍快照会阻塞主线程，还需要额外内存。

### 深复制（深拷贝）实现思路
>参考：[深入剖析JavaScript的深复制](http://jerryzou.com/posts/dive-into-deep-clone-in-javascript/)。

1. 递归复制（按业务支持的数据类型实现）

    >深复制要处理的坑：循环引用、各种引用数据类型、执行性能。

    >[lodash](https://github.com/lodash/lodash)直接使用：深拷贝`_.cloneDeep()`、深合并`_.merge()`、深对比`_.isEqual()`。
2. 针对**仅能够被JSON直接表示的数据结构（对象、数组、数值、字符串、布尔值、null）**：

    `JSON.parse(JSON.stringify(obj))`。循环引用、未经处理的 `BigInt` 会抛错，日期通常变成字符串，非有限数值变成 `null`。`undefined`、函数、Symbol 值出现在对象属性中会被跳过，出现在数组里会变成 `null`。同一对象被引用两次，复制后会得到两个独立对象。
3. [`structuredClone(value[, { transfer }])`](https://developer.mozilla.org/zh-CN/docs/Web/API/structuredClone)

    [结构化克隆算法](https://developer.mozilla.org/zh-CN/docs/Web/API/Web_Workers_API/Structured_clone_algorithm)支持循环引用、`Map`、`Set` 和 `Date`。遇到函数等不支持的类型会抛错。用 `transfer` 转移 `ArrayBuffer` 后，原缓冲区会分离。
>不考虑原型链。

4. `Proxy` 可以拦截对象操作。代理与目标共享底层数据，创建代理本身不会生成深拷贝。

### 数据类型转换
>参考：[阮一峰：数据类型转换](http://javascript.ruanyifeng.com/grammar/conversion.html)、[ecma-262等于比较](https://262.ecma-international.org/#sec-islooselyequal)。

1. 强制转换

    1. `Number(参数)`

        1. 基本数据类型（primitive）：

            e.g.

            ```js
            Number('123')       // 123
            Number('123a')      // NaN
            Number('')          // 0

            Number(true)        // 1
            Number(false)       // 0

            Number()            // 0

            Number(undefined)   // NaN

            Number(null)        // 0

            // Number(Symbol(123)) 会抛出 TypeError

            Number(123n)        // 123，超出安全整数范围时可能损失精度
            ```

            >数字分隔符（numeric separator）：只在**数字字面量的数字之间**加`_`提升可读性，`_`不参与数值。
            >
            >| 场景 | 合法 | 非法 / 注意 |
            >| :--- | :--- | :--- |
            >| 十进制整数、小数、指数 | `1_000_000`、`1_000.00_1`、`1e1_0` | 不能连续或开头结尾：`1__000`、`100_`（`_100` 会被当成标识符） |
            >| 其他进制 | `0b1010_0001`、`0o12_34`、`0xA0_B0` | 不能紧贴进制前缀：`0b_1010`、`0o_123`、`0x_FF` |
            >| 小数点、指数符号 | `1_000.00_1`、`1e1_0` | 不能紧贴`.`、`e/E`或指数正负号：`1_.0`、`1._0`、`1_e3`、`1e_3`、`1e+_3` |
            >| `BigInt` | `1_000n` | 不能紧贴`n`：`100_n` |
            >| 字符串 / JSON | 不属于字符串数字格式 | `Number('1_000') // NaN`、`parseInt('1_000', 10) // 1`、`JSON.parse('1_000')`报错 |

            >`Number` 和 `parseInt` 都能跳过开头的空白。`parseInt('12px', 10)` 读到 `p` 就停，得到 `12`。`Number('12px')` 要求整串能转成数值，结果是 `NaN`。
        2. 引用数据类型（reference/object）：

            先将对象转换为原始值，再按该原始值转换成数值。例如普通数组通常先得到逗号连接的字符串，`Number(["5"])` 为 `5`。

            e.g.

            ```js
            Number([5])             // 5
            Number([])              // 0
            Number([undefined])     // 0

            Number([1, 2, 3])       // NaN
            Number({})              // NaN
            ```

            - `Number(对象)` 优先调用可用的 `[Symbol.toPrimitive]("number")`。没有这个方法时，依次尝试可调用的 `valueOf`、`toString`，取第一个原始值；都得不到原始值则抛出 `TypeError`。
    2. `String(参数)`

        >显式 `String(Symbol("a"))` 得到 `"Symbol(a)"`，在模板字符串中直接插入这个 Symbol 会抛出 `TypeError`。

        1. 基本数据类型：

            1. 数值：

                转为相应的字符串
            2. 字符串：

                原来的值
            3. 布尔值：

                ```js
                String(true)        // 'true'
                String(false)       // 'false'
                ```
            4. `undefined`：

                `String(undefined)  // 'undefined'`
            5. `null`：

                `String(null)       // 'null'`
            6. `Symbol`：

                ```js
                String(Symbol())    // 'Symbol()'
                String(Symbol(1))   // 'Symbol(1)'
                String(Symbol('a')) // 'Symbol(a)'
                ```
            7. `BigInt`：

                `String(1n)         // '1'`
        2. 引用数据类型：

            普通数组默认用逗号连接各项，普通对象默认得到 `"[object Object]"`；自定义转换方法会改变结果。

            ```js
            // e.g.
            String([1, 2, 3])                  // '1,2,3'
            String([1, [2], [3, [4, [5, 6]]]]) // '1,2,3,4,5,6'
            String({a: 1})                     // '[object Object]'
            ```

            - `String(对象)`具体规则：

                优先调用可用的 `[Symbol.toPrimitive]("string")`。没有这个方法时，依次尝试可调用的 `toString`、`valueOf`，取第一个原始值；都得不到原始值则抛出 `TypeError`。
    3. `Boolean(参数)`

        | 数据类型 | 转换为`true`的值 | 转换为`false`的值 |
        | :--- | :--- | :--- |
        | Undefined | 无 | `undefined` |
        | Boolean | `true` | `false` |
        | Number | 除零和 `NaN` 外的数值（包括无穷大） | `0`、`-0`、`+0`、`NaN` |
        | String | 任何非空`String`类型的值 | `''` |
        | Symbol | 任何`Symbol`类型的值 | 无 |
        | BigInt | 任何非零`BigInt`类型的值 | `0n` |
        | Null | 无 | `null` |
        | Object（引用数据类型） | 除浏览器历史特例 `document.all` 外的对象（包括包装对象） | `document.all` |

        >`数组.filter(Boolean)`等价于`数组.filter((item)=>Boolean(item))`简化筛选逻辑。
2. 自动转换

    1. 触发情况：

        1. **运算数的数据类型**与**运算符的预期**不符。
        2. 不同类型的数据互相运算。
        3. 对非布尔值类型的数据求布尔值。
        4. 对非数值类型的数据使用一元运算符（`+`、`-`）

            <details>
            <summary>e.g.</summary>

            ```js
            'a' + + 'a';        // 'a' + (+ 'a') -> 'a' + NaN -> 'aNaN'
            + '123';            // 123
            - [123];            // -123
            1 + undefined       // NaN
            '1' + undefined     // '1undefined'
            ```
            </details>
    2. 行为：

        各运算符使用规范里的抽象转换步骤，它们与显式的 `Number()`、`String()` 在 Symbol、BigInt 等边界上有区别。

        1. 自动转换为`Boolean`：

            1. `if`、`while`、`for`等条件语句。
            2. `条件运算 ? 表达式1 : 表达式2`。
            3. `!!条件运算`。
        2. 自动转换为`String`：

            主要发生在加法运算时：当一个值为字符串，另一个值为非字符串，则后者转为字符串。
        3. 自动转换为`Number`：

            算术运算通常先转换为数值，二元算术一般要求双方同为 `Number` 或同为 `BigInt`。一元 `+` 不接受 `BigInt`。

        - `+`加法运算：

            1. 对象先按默认提示转为原始值。
            2. 只要有一方是字符串，就按字符串拼接；隐式转字符串遇到 `Symbol` 会抛错。
            3. 否则转换为数值并相加，混用 `Number` 和 `BigInt` 或尝试把 `Symbol` 转成数值都会抛出 `TypeError`。
3. `==` 的常见比较规则（`!=` 对结果取反）：

    1. 同类型按严格相等比较：对象比较身份，`NaN == NaN` 为 `false`。
    2. `null == undefined` 为 `true`，两者与其他类型通常不相等（浏览器历史特例为 `document.all`）。
    3. 布尔值先转成 `0` 或 `1` 再比较。字符串与 Number 比较时转为 Number，与 BigInt 比较时尝试解析成 BigInt，例如 `"01" == 1n` 为 `true`。
    4. Number 与 BigInt 比较数学值，例如 `1 == 1n` 为 `true`，`1.5 == 1n` 为 `false`。
    5. 对象与字符串、数值或 Symbol 比较时，先按默认提示把对象转为原始值，再比较。两个独立的空数组不相等，但 `[] == 0` 为 `true`。

### `||`和`&&`和`??`
都从左往右算，能确定结果就停（短路）。返回的是操作数。连着写时，找不到符合条件的就返回最后一个。

| 运算 | 什么时候停 | e.g. |
| --- | --- | --- |
| `a \|\| b` | 第一个转成布尔值为真的值 | `0 \|\| 5` 得 `5` |
| `a && b` | 第一个转成布尔值为假的值 | `0 && 5` 得 `0` |
| `a ?? b` | 第一个既非 `null` 也非 `undefined` 的值 | `0 ?? 5` 得 `0` |

放进 `if` 判断时，`||` 有一个真就满足，`&&` 要全真才满足。

`??` 和 `||`、`&&` 混用时必须加括号。e.g. `a ?? b || c` 会报语法错误。`a` 为 `0` 时，`a ?? (b || c)` 返回 `0`，`(a ?? b) || c` 返回 `c`。

### 浏览器的`事件循环（event loop）`
>参考：[阮一峰：再谈Event Loop](http://www.ruanyifeng.com/blog/2014/10/event-loop.html)、[What the heck is the event loop anyway?（Philip Roberts）](https://www.youtube.com/watch?v=8aGhZQkoFbQ)、[Tasks, microtasks, queues and schedules](https://jakearchibald.com/2015/tasks-microtasks-queues-and-schedules/)。

>不是在ECMAScript中定义，而是在[HTML Standard](https://html.spec.whatwg.org/#event-loops)中定义。

1. 浏览器主线程按顺序处理用户交互、DOM 更新等任务。当前调用栈里的同步代码要跑完，排队的任务才能执行。这样省去了多个线程同时改 DOM 的同步问题，但计算太久会卡住页面。

    - 哪些工作能放到主线程以外？

        1. **Web Worker** 在独立线程中执行脚本，可与主线程交换消息，无法直接访问页面 DOM。

            >1. 主线程和 Worker 用 `postMessage`（或 `MessageChannel`）发消息，监听 `message` 接收。默认用[结构化克隆算法](https://developer.mozilla.org/zh-CN/docs/Web/API/Web_Workers_API/Structured_clone_algorithm)深复制数据。
            >2. 在浏览器tab没有被激活时（inactive），定时器间隔的最小值会提升、进程执行会变慢。Worker 也可能随页面生命周期被挂起，不能保证后台执行频率。
        2. 浏览器负责协调网络、定时器、I/O 和页面渲染；其中一些工作可在主线程之外进行。

            >DOM 属性修改立即生效。浏览器通常在后续渲染机会统一更新画面，频率取决于显示器和页面状态。
2. 任务类型

    1. 同步执行（synchronous）

        在当前调用栈里直接执行，函数返回后才继续下一句。
    2. 异步任务（asynchronous）：

        1. 异步操作让调用方先继续执行。结果就绪后，宿主按相应 API 的规则调度任务或微任务来运行回调。

            >异步 API 的实现可以使用线程、系统 I/O 或事件通知；任务类型和工作线程没有一一对应关系。
        2. 浏览器调度回调时，常见两种方式。

            1. macrotask（task，宏任务）一般包括:

                1. I/O、UI交互

                    e.g. 浏览器处理用户点击时，调用注册的监听器。自己用 `dispatchEvent` 派发事件时，则会同步调用监听器。
                2. `setTimeout`、`setInterval`

                    延迟结束后排入定时器任务源。
                3. 网络响应可产生网络任务；`fetch` 返回的 Promise 上注册的回调在微任务中运行。
                4. 脚本的执行时机依加载方式而定，动态插入的内联经典脚本可同步执行。
            2. microtask（微任务）一般包括

                1. `Promise`（`Promise.prototype.then/catch/finally(回调)`的回调）

                    `new Promise(executor)` 会同步调用 executor。组合方法接受可迭代对象及其中的值或 Promise，不会调用数组里的普通函数。已落定 Promise 的 `.then()` 回调仍在微任务中执行。
                2. `async` 函数在首个 `await` 之前同步执行并返回 Promise。

                    >生成器（generators）是中断-恢复同步运行-中断，不是异步任务。

                    `await` 先求值右侧表达式，再暂停当前函数。等该值对应的 Promise 落定，以微任务恢复执行；拒绝时在暂停处抛出。

                    ><details>
                    ><summary>e.g. 下面三个例子分别执行。</summary>
                    >
                    >```js
                    >async function func () {
                    >  await // 同步执行，等待 Promise 落定后，以微任务恢复执行
                    >    new Promise((resolve) => {
                    >        console.log('a')       // 同步
                    >        resolve()
                    >    })
                    >    .then(() => {console.log('then1')}) // 异步microtask
                    >    .then(() => {console.log('then2')}) // 异步microtask
                    >
                    >    console.log('b')     // 等待await完成（microtask）
                    >}
                    >
                    >func()
                    >console.log('c')
                    >// => a c then1 then2 b
                    >```
                    >
                    >```js
                    >var obj = {
                    >  a () {
                    >    console.log('a')
                    >    return obj
                    >  },
                    >  b () {
                    >    console.log('b')
                    >  }
                    >}
                    >
                    >async function func () {
                    >  await // 同步执行，等待 Promise 落定后，以微任务恢复执行
                    >    obj.a() // 同步
                    >      .b()  // 同步
                    >
                    >  console.log('d')  // 等待await完成（microtask）
                    >}
                    >
                    >func()
                    >console.log('c')
                    >// =>a b c d
                    >```
                    >
                    >```js
                    >var obj = {
                    >  a () {
                    >    console.log('a')
                    >    return obj
                    >  },
                    >  b () {
                    >    console.log('b')
                    >    return Promise.resolve()
                    >  }
                    >}
                    >
                    >async function func () {
                    >  await // 同步执行，等待 Promise 落定后，以微任务恢复执行
                    >    obj.a() // 同步
                    >      .b()  // 同步
                    >      .then(() => {console.log('then1')}) // 异步microtask
                    >      .then(() => {console.log('then2')}) // 异步microtask
                    >
                    >  console.log('d')  // 等待await完成（microtask）
                    >}
                    >
                    >func()
                    >console.log('c')
                    >// =>a b c then1 then2 d
                    >```
                    ></details>
                3. `for await...of` 每轮都会等待 `next()` 的结果，再通过微任务恢复执行。循环体内的同步代码仍按顺序运行。
                4. `MutationObserver`
                5. `queueMicrotask`

    3. 浏览器渲染相关的异步任务

        1. 渲染更新期间

            浏览器执行 `requestAnimationFrame` 回调并计算交叉状态。若状态变化，`IntersectionObserver` 的回调由单独的任务异步通知。
        2. 渲染后若还有空闲时间：

            `requestIdleCallback`
3. 浏览器主线程上的一轮事件循环

    1. **取一个任务**（macrotask）。定时器、用户交互等可分属不同队列。浏览器选一个队列，取其中最早可运行的任务。同步代码依次执行到栈空，再清除当前任务标记。没有可运行的任务就往下走。
    2. **清空微任务**（microtask）。按入队顺序执行，期间新加的也要跑完。一直追加就可能耽误绘制和用户输入。任务结束是检查微任务的时机之一，脚本或回调结束、执行栈清空时也可能检查。
    3. **有渲染机会才更新页面**。这取决于刷新率、页面是否可见、当前负载。然后进入下一轮。

    ![事件循环图](./images/event-loop-1.png)
4. `try` 结束后才运行的定时器回调，抛错时外层 `try` 已经接不住了。Promise 拒绝用 `.catch()` 处理，或在 `try` 里 `await`。

    ```js
    try {
      setTimeout(()=>{
        throw new Error('定时器回调出错')        // 回调执行时，外层 try 已经结束
      })
    } catch (e) {}


    try {
      Promise.resolve().then(() => { throw new Error('出错了') }) // then 返回的 Promise 被拒绝
    } catch (e) {}


    new Promise((resolve, reject) => {
      Promise.resolve().then(() => { throw new Error('出错了') }) // 内层的拒绝没有传给外层，外层一直 pending
    }).catch(()=>{})


    async function func1 () {
      Promise.resolve().then(() => { throw new Error('出错了') }) // 没有 return 或 await，func1 本身仍成功
    }
    func1().catch(()=>{})


    async function func2 () {
      await Promise.resolve().then(() => { throw new Error('出错了') }) // 拒绝传给 func2 返回的 Promise
    }
    func2().catch(()=>{})
    ```

    - 解决办法：可以在异步回调内部再包一层`try-catch`，或Promise实例后添加`.catch`
5. JS的异步编程方式：

    1. 回调函数（可能产生回调地狱）
    2. 事件监听（观察者模式）
    3. Promise
    4. Generator 配合驱动它的函数，每次异步操作结束后调用 `next` 或 `throw`
    5. async-await

### 定时器 && 重绘函数
1. 定时器（`setInterval`、`setTimeout`）

    >不适合制作动画。

    延迟时间到达后，浏览器将定时器任务排队；主线程繁忙时，回调会推迟执行。

    1. `setInterval/clearInterval`：

        1. 重复调度回调，直到取消。每次注册都有自己的定时器 ID，同一个函数可以独立注册多次。
        2. 同一线程上的同步回调依次执行。若回调发出异步请求，下一次调用可能在上一次请求完成前开始。
    2. `setTimeout/clearTimeout`:

        [用setTimeout模拟setInterval](../JS方法积累/实用方法/README.md#原生js用settimeout模拟setinterval)。若要让两次请求串行，可在上一次请求完成后再设置下一次定时器。

    - `setImmediate/clearImmediate`：

        >旧版 IE 支持，现代浏览器中不要依赖它。

        Node.js 在事件循环的 check 阶段执行 `setImmediate`。在入口脚本里与 `setTimeout(func, 0)` 一起调度，先后顺序不固定。在同一个 I/O 回调里调度，则 `setImmediate` 先执行。

    >`setInterval`、`setTimeout`有最短延迟时间、最长延迟时间：
    >
    >1. HTML 规定，当定时器嵌套层级大于 5 时，小于 4 ms 的延迟提升至 4 ms。后台标签页还可能受到额外节流。[HTML 定时器规范](https://html.spec.whatwg.org/multipage/timers-and-user-prompts.html#timers)
    >2. 延迟参数按有符号 32 位整数处理，避免一次传入超过 `2 ** 31 - 1` ms 的延迟。
2. 重绘函数（`requestAnimationFrame/cancelAnimationFrame`）

    >[递归调用](../JS方法积累/实用方法/README.md#原生jsrequestanimationframe的递归)。

    1. 浏览器在更新渲染的过程中、下一次绘制前执行回调。

        60 Hz 屏幕的刷新间隔约为 16.67 ms，实际回调频率会随刷新率、页面可见性和主线程负载变化。
    2. 替代执行时机无法保证的`setTimeout`、`setInterval`进行动画操作，提升渲染性能：

        1. 每次调用只安排一次回调，连续动画要在回调里安排下一帧。用回调收到的时间戳计算进度，避免高刷新率屏幕上动画跑得过快。尽量先读布局、再集中写样式，交错读写仍可能触发多次布局。
        2. 浏览器通常会暂停后台标签页的动画帧回调。前台页面中，元素位于视口外并不会自动取消回调。
        3. 同一帧可以执行多个动画帧回调。回调运行在主线程上，耗时过长会推迟绘制。

- 空闲函数（`requestIdleCallback`、`cancelIdleCallback`）

    在浏览器空闲时期依次调用函数。

    >1. 浏览器在预估有空闲时间时调度回调，可用参数 `deadline.timeRemaining()` 查询剩余时间。
    >2. 第二个参数是可选的配置对象，如 `{ timeout: 1000 }`。超时后会排队执行回调，主线程繁忙时仍可能推迟。

---
## 功能归纳

### 判断数据类型
1. `Object.prototype.toString.call(值);`（或`apply`）

    1. 没有跨帧问题。
    2. 返回形如 `'[object 标签]'` 的字符串，标签不一定是构造函数名。e.g. `new TypeError()` 对应 `'[object Error]'`。

        >对象可以通过 `Symbol.toStringTag` 自定义标签，因此结果不能单独证明对象类型。通常自定义类型返回`'[object Object]'`，`undefined/null`返回对应名字。

        1. `undefined` 或 不填 -> `'[object Undefined]'`
        2. `null` -> `'[object Null]'`
        3. Boolean实例（包括：基本包装类型） -> `'[object Boolean]'`
        4. Number实例（包括：基本包装类型） -> `'[object Number]'`
        5. String实例（包括：基本包装类型） -> `'[object String]'`
        6. Symbol实例（包括：基本包装类型） -> `'[object Symbol]'`
        7. BigInt实例（包括：基本包装类型） -> `'[object BigInt]'`
        8. Object实例 -> `'[object Object]'`
        9. 自定义类型实例 -> `'[object Object]'`
        10. Array实例 -> `'[object Array]'`
        11. 普通函数、类 -> `'[object Function]'`，异步函数 -> `'[object AsyncFunction]'`
        12. Date实例 -> `'[object Date]'`
        13. RegExp实例 -> `'[object RegExp]'`
        14. <details>

            <summary>Error类型实例 -> <code>'[object Error]'</code></summary>

            `Error`、`EvalError`、`RangeError`、`ReferenceError`、`SyntaxError`、`TypeError`、`URIError`
            </details>
        15. Map实例 -> `'[object Map]'`
        16. Set实例 -> `'[object Set]'`
        17. WeakMap实例 -> `'[object WeakMap]'`
        18. WeakSet实例 -> `'[object WeakSet]'`
        19. Promise实例 -> `'[object Promise]'`
        20. 生成器函数 -> `'[object GeneratorFunction]'`
        21. `window` -> `'[object Window]'`
        22. `document` -> `'[object HTMLDocument]'`

            >参考：[MDN：HTML 元素接口](https://developer.mozilla.org/zh-CN/docs/Web/API/Document_Object_Model#HTML_元素接口)。

            HTML 元素继承自 `HTMLElement`。e.g. `document.createElement('div')` 对应 `'[object HTMLDivElement]'`。
        23. HTMLCollection实例（DOM集合） -> `'[object HTMLCollection]'`
        24. NodeList实例（`DOM.childNodes`或`document.querySelectorAll`等返回） -> `'[object NodeList]'`
        25. `arguments` -> `'[object Arguments]'`
        26. `Math` -> `'[object Math]'`
        27. `JSON` -> `'[object JSON]'`
        28. `WebAssembly` -> `'[object WebAssembly]'`
        29. <details>

            <summary>「TypedArrays」实例 -> <code>'[object 构造函数名]'</code></summary>

            Int8Array、Uint8Array、Uint8ClampedArray、Int16Array、Uint16Array、Int32Array、Uint32Array、Float16Array、Float32Array、Float64Array、BigInt64Array、BigUint64Array
            </details>
        30. ArrayBuffer实例 -> `'[object ArrayBuffer]'`
        31. DataView实例 -> `'[object DataView]'`

        ><details>
        ><summary>直接读未声明的变量会报错，可先用 <code>typeof</code> 判断。</summary>
        >
        >`if (typeof 变量 !== 'undefined' && Object.prototype.toString.call(变量) === '[object 某]') {}`
        ></details>
2. `typeof 值`

    1. 没有跨帧问题。
    2. 返回一个表示值类型的字符串。

        1. 字符型 -> `'string'`
        2. 布尔型 -> `'boolean'`
        3. 数值型 -> `'number'`
        4. Symbol型 -> `'symbol'`
        5. BigInt型 -> `'bigint'`
        6. `undefined` -> `'undefined'`
        7. 函数 -> `'function'`

            >包括：类。
        8. 引用对象型 -> `'object'`

            >所有基本包装类型都返回`'object'`。
        9. `null` -> `'object'`

        >1. 因为`typeof null`返回`'object'`，因此要特别判断一下null。
        >2. ~~ie8-的DOM节点的方法返回不是function，而是`object`，因此只能用`方法名 in DOM`检测DOM是否拥有某方法。~~
3. `对象 instanceof 构造函数或类`

    >普通构造函数 `F` 可用 `Object.prototype.isPrototypeOf.call(F.prototype, 对象)` 检查原型链。绑定函数、定义了 `Symbol.hasInstance` 的对象等另有规则。

    1. 不同窗口通常有各自的内置构造函数。用当前窗口的 `Array` 判断另一个窗口创建的数组，可能得到 `false`。传入原窗口的构造函数就可以判断。

        >```js
        >/* 跨帧：浏览器的帧（frame）里的对象传入到另一个帧中，两个帧都定义了相同的构造函数或类 */
        >A实例 instanceof A构造函数或类; // true
        >A实例 instanceof B构造函数或类; // false
        >```
    2. 普通构造函数的默认判断方式

        沿对象原型链查找 `构造函数.prototype`，找到返回 `true`，否则返回 `false`。绑定函数会交给原函数判断。
        >e.g. `new Number() instanceof Object; // true`
    3. 自定义的 `Symbol.hasInstance` 可以改变 `instanceof` 的判断方式。跨窗口判断数组可用 `Array.isArray`。
4. `属性名 in 对象`

    判断对象或对象的整条原型链（`[[Prototype]]`）上是否拥有属性名，不读取属性值。

    >1. `对象.hasOwnProperty(属性名)`仅检查在当前实例对象，不检测其原型链。
    >
    >    推荐 `Object.hasOwn(对象, 属性名)`。兼容旧环境用 `Object.prototype.hasOwnProperty.call(对象, 属性名)`，对象没有原型或有同名属性时也能用。
    >2. ie8-的DOM对象并非继承自Object对象，因此没有hasOwnProperty方法。

- Chrome的DevTools的控制台执行`queryObjects(构造函数)`，返回当前执行环境的构造函数创建的所有实例。

### 循环遍历
><details>
><summary>约定</summary>
>
>`obj`为对象实例，`arr`为数组实例。
></details>

>1. 在 `while`、`do-while`、`for`、`for-in`、`for-of` 里，`continue` 跳过本轮，`break` 退出循环。`break` 也能退出 `switch`。
>
>    三元表达式里不能写 `continue` 或 `break`，e.g. `(i > 5) ? alert(i) : continue` 会报错，改用 `if`。
>2. `forEach`、`map`、`filter` 的 `return` 只结束当前回调。想提前停，`some` 遇真就停，`every` 遇假就停。
>3. `$.each/$dom.each` 用 `return true` 继续，用 `return false` 跳出。

- 尽量不要在`for-in`、`for-of`、Array遍历方法中改变原数组项或值

    1. 若仅是删减项，则可以用`Array.prototype.filter`。
    2. 若是更复杂的情况，则可以用`Array.prototype.reduce`（最方便）或`for`（需要创建一个新变量保存结果，可能性能好些）。

1. 原生JS

    - 遍历对象的属性

        看键和值用 `Object.keys/values/entries`，只取自有、可枚举的字符串键对应的内容。看所有自有键用 `Reflect.ownKeys`，只取字符串键或 Symbol 键分别用 `Object.getOwnPropertyNames`、`Object.getOwnPropertySymbols`。

        要区分数据属性和访问器属性，用 `Object.getOwnPropertyDescriptor(obj, key)` 或 `Object.getOwnPropertyDescriptors(obj)`。直接读取属性值可能会调用 getter。

        ><details>
        ><summary>e.g.</summary>
        >
        >```js
        >const obj = {
        >  a: 'obj\'s a',
        >  [Symbol('b')]: 'obj\'s b'
        >}
        >Object.defineProperties(obj, {
        >  c: {
        >    value: 'obj\'s c',
        >    enumerable: true
        >  },
        >  d: {
        >    value: 'obj\'s d',
        >    enumerable: false
        >  },
        >  [Symbol('e')]: {
        >    value: 'obj\'s e',
        >    enumerable: true
        >  },
        >  [Symbol('f')]: {
        >    value: 'obj\'s f',
        >    enumerable: false
        >  }
        >})
        >
        >const arr = ['arr\'s a']
        >arr[Symbol('b')] = 'arr\'s b'
        >Object.defineProperties(arr, {
        >  c: {
        >    value: 'arr\'s c',
        >    enumerable: true
        >  },
        >  d: {
        >    value: 'arr\'s d',
        >    enumerable: false
        >  },
        >  [Symbol('e')]: {
        >    value: 'arr\'s e',
        >    enumerable: true
        >  },
        >  [Symbol('f')]: {
        >    value: 'arr\'s f',
        >    enumerable: false
        >  }
        >})
        >
        >
        >// 输出：可枚举 && !属性名是Symbol类型
        >console.info('\n for-in')  // for-in还会遍历整条原型链上的属性：可枚举 && !属性名是Symbol类型。
        >for (const i in obj) {
        >  console.log(i, obj[i])
        >}
        >for (const i in arr) {
        >  console.log(i, arr[i])
        >}
        >
        >console.info('\n Object.entries')
        >console.log(Object.entries(obj))
        >console.log(Object.entries(arr))
        >
        >console.info('\n Object.values')
        >console.log(Object.values(obj))
        >console.log(Object.values(arr))
        >
        >console.info('\n Object.keys')
        >console.log(Object.keys(obj))
        >console.log(Object.keys(arr))
        >
        >
        >// 输出：(可枚举 || 不可枚举) && !属性名是Symbol类型
        >console.info('\n Object.getOwnPropertyNames')
        >console.log(Object.getOwnPropertyNames(obj))
        >console.log(Object.getOwnPropertyNames(arr))
        >
        >
        >// 输出：属性名是Symbol类型
        >console.info('\n Object.getOwnPropertySymbols')
        >console.log(Object.getOwnPropertySymbols(obj))
        >console.log(Object.getOwnPropertySymbols(arr))
        >
        >
        >console.info('\n JSON.stringify')
        >// 输出：可枚举 && !属性名是Symbol类型
        >console.log(JSON.stringify(obj))
        >// 输出：数组的项（当做对象添加的属性不返回）
        >console.log(JSON.stringify(arr))
        >
        >
        >console.info('\n ...展开')
        >// 输出：可枚举
        >console.log({ ...obj })
        >// 输出：数组的项（当做对象添加的属性不返回）
        >console.log([...arr])
        >
        >
        >// 输出：所有键名
        >console.info('\n Reflect.ownKeys')
        >console.log(Reflect.ownKeys(obj))
        >console.log(Reflect.ownKeys(arr))
        >
        >
        >console.info('\n Map数据类型的遍历')
        >// 输出：Map的所有项
        >for (const i of new Map([['a', 'Map\'s a'], [Symbol('b'), 'Map\'s b']])) {
        >  console.log(i)
        >}
        >```
        ></details>

    1. <details>

        <summary><code>while</code>、<code>do-while</code></summary>

        ```js
        while (继续循环的条件) {

        }
        ```

        ```js
        do {

        } while (继续循环的条件);
        ```
        </details>
    2. <details>

        <summary><code>for</code></summary>

        ```js
        for (执行一次; 继续循环的条件; 每执行一次后执行) {

        }
        ```
        </details>
    3. <details>

        <summary><code>for-in</code></summary>

        遍历对象自身和原型链上的可枚举字符串键，不含 Symbol 键。同名键只出现一次，自己的不可枚举属性也会遮蔽原型上的同名属性。

        ```js
        /* i 为字符串，数组里除索引外，还可能有其他可枚举的属性名 */
        for (var i in obj或arr) {

        }
        ```

        >`for-in` 还没访问到的键被删了就跳过，遍历中新加的键不保证会访问。用 `obj[key]` 读到的是当时的值。
        >
        >e.g.
        >```js
        >var originObj1 = { a: "aa", b: "bb" };
        >for (const key in originObj1) {
        >  originObj1[key + key] = originObj1[key] + originObj1[key];
        >  console.log(key, originObj1); // => 'a' {a: "aa", b: "bb", aa: "aaaa"} => 'b' {a: "aa", b: "bb", aa: "aaaa", bb: "bbbb"}
        >}
        >
        >var originObj2 = { a: "aa", b: "bb", c: "cc" };
        >for (const key in originObj2) {
        >  delete originObj2[key];
        >  console.log(key, originObj2); // => 'a' {b: "bb", c: "cc"} => 'b' {c: "cc"} => 'c' {}
        >}
        >
        >var originObj3 = { a: "aa", b: "bb", c: "cc" };
        >for (const key in originObj3) {
        >  delete originObj3.b;
        >  console.log(key, originObj3); // => 'a' {a: "aa", c: "cc"} => 'c' {a: "aa", c: "cc"}
        >}
        >
        >
        >const originArr1 = ["a", "b"];
        >for (const key in originArr1) {
        >  originArr1.unshift(key + "<-" + key);
        >  originArr1.push(key + "->" + key);
        >  console.log(key, originArr1); // => 0 ["0<-0", "a", "b", "0->0"] => 1 ["1<-1", "0<-0", "a", "b", "0->0", "1->1"]
        >}
        >
        >const originArr2 = ["a", "b", "c"];
        >for (const key in originArr2) {
        >  originArr2.splice(1, 1);
        >  console.log(key, originArr2); // => 0 ["a", "c"] => 1 ["a"]
        >}
        >```
        </details>
    4. <details>

        <summary><code>for-of</code></summary>

        依次取出迭代器产出的值。e.g. 数组默认给出元素，`Map` 默认给出 `[键, 值]`。

        ```js
        /* i 为本轮迭代得到的值 */
        for (let i of 可迭代对象) {

        }
        ```

        >若在`for-of`中改变原数组，则会影响遍历的项和顺序。且任何时候直接使用原数组会展示修改后的当前值。
        >
        >```js
        >// e.g.
        >var originArr = ['a', 'b', 'c']
        >for (let item of originArr) {
        >  originArr.pop()
        >  console.log(item, originArr) // => 'a' ['a', 'b'] => 'b' ['a']
        >}
        >```
        </details>
    5. Array方法

        ><details>
        ><summary>回调里修改原数组会影响后续遍历。e.g. 删掉一项，后面的项就往前挪。</summary>
        >
        >```js
        >// e.g.
        >var originArr = ['a', 'b', 'c']
        >originArr.forEach((item, index, arr) => {
        >  originArr.pop()
        >  console.log(index, arr, originArr)   // => 0 ['a', 'b'] ['a', 'b'] => 1 ['a'] ['a']
        >})
        >```
        ></details>

        下面七个方法都可传 `回调函数(当前值, 索引, 数组整体)` 和可选的 `thisArg`。遍历开始前就确定长度，之后追加到原长度之外的项不会被访问。

        >空位和显式写入的 `undefined` 有区别。假设原型上没有对应索引，前五个方法跳过空位，`map` 在结果里保留空位。`find`、`findIndex` 仍会访问空位，取到 `undefined`。

        1. `Array.prototype.forEach()`

            对数组的每个元素执行一次提供的函数。
        2. `Array.prototype.map()`

            数组中的每个元素调用提供的函数，组成新的数组。
        3. `Array.prototype.filter()`

            使用提供的函数测试所有元素，并创建包含所有通过测试的元素的新数组。
        4. `Array.prototype.every()`

            测试是否所有元素都通过。遇到不通过的就返回 `false`，空数组返回 `true`。
        5. `Array.prototype.some()`

            测试是否有元素通过。遇到通过的就返回 `true`，空数组返回 `false`。
        6. `Array.prototype.find()`

            返回第一个通过测试的元素，找不到返回 `undefined`。
        7. `Array.prototype.findIndex()`

            返回第一个通过测试的元素的索引，找不到返回 `-1`。

        >`reduce` 从左往右、`reduceRight` 从右往左累积，写法为 `arr.reduce((累计值, 当前值, 索引, 数组) => 新累计值, 初始值)`。省略初始值时，用遍历方向上的第一个有效元素作累计值，从下一个有效元素开始调用回调。空数组或只有空位的数组此时会抛出 `TypeError`。
2. jQuery

    1. <details>

        <summary><code>$.each</code></summary>

        ```js
        /* index 是索引或属性名，item 是对应的值。遍历 jQuery 元素集合时，item 是 DOM 元素 */
        $.each(obj或arr或$dom, function (index, item) {

        });
        ```
        </details>
    2. <details>

        <summary><code>$dom.each</code></summary>

        ```js
        /* index为jQuery对象的索引，item为当前项的值（不是jQuery对象，是DOM对象，与this相同） */
        $dom.each(function (index, item) {

        });
        ```
        </details>
    3. `$.grep`

        类似`Array.prototype.filter`

### 异步循环遍历
想让一个异步任务完成后再开始下一个，关键是把启动任务的代码放在等待之后。

1. 想串行执行，把 `await` 放进 `while`、`do-while`、`for`、`for-in`、`for-of` 的循环体。

    <details>
    <summary>e.g. </summary>

    ```js
    var asyncFunc = (ms = 1000) => new Promise((resolve) => setTimeout(resolve, ms)) // 模拟异步操作

    async function func () {
      console.log('start')

      for (const i of [1, 2]) {   // while、do-while、for、for-in、for-of 同理
        await asyncFunc()    // 一项完成才会进行下一项，全部完成才会执行for之后代码。
        console.log(i)
      }

      console.log('end')
    }

    func()

    console.log('outside')

    // => start => outside =>（异步） => 1 => 2 => end
    ```
    </details>
2. Array方法配合`async-await`（或`Promise`）的执行顺序：

    1. 回调内部加 `async`：各项各自返回 Promise。

        `forEach` 忽略返回值，`map` 收集返回值。`await Promise.all(arr.map(asyncFunc))` 等全部成功，结果按输入顺序排。某一项拒绝时，`Promise.all` 会拒绝，已开始的其他任务仍会继续。`filter`、`every` 会把异步回调返回的 Promise 当真值，哪怕它最终得到 `false`。

        <details>
        <summary>e.g. </summary>

        ```js
        var asyncFunc = (ms = 1000) => new Promise((resolve) => setTimeout(resolve, ms)) // 模拟异步操作

        function func () {
          console.log('start');

          ([1, 2]).forEach(async (item) => {  // forEach、map、filter、every 同理
            console.log('array start', item)
            await asyncFunc()
            console.log('array end', item)
          })

          console.log('end')
        }

        func()

        console.log('outside')

        // => start => array start 1 => array start 2 => end => outside =>（异步：） array end 1 => array end 2
        ```
        </details>
    2. 无效：方法外部加`await`（e.g. `await arr.map(()=>{})`）：

        `await arr.map(asyncFunc)` 等待的是数组本身，恢复执行时数组中的 Promise 仍可能未完成。
    3. 利用`Array.prototype.reduce`串联。示例会记录前一项的失败并继续；最后一项的结果或异常由返回的 Promise 传给调用方。

        ```js
        const chainingAsyncRun = (callbackArr) => {
          return callbackArr.reduce(async (prevPromise, currentCallback) => {
            try {
              await prevPromise;
            } catch (e) {
              console.error(e);
            }
            return currentCallback();
          }, Promise.resolve());
        };
        ```
        <details>
        <summary>使用测试</summary>

        ```js
        /* 使用测试 */
        var funcArr = [
          () => {
            return new Promise((resolve, reject) => {
              setTimeout(() => {
                console.log(1);
                resolve(1);
              }, 500);
            });
          },

          () => {
            console.log(2);
          },
          () => {
            return new Promise((resolve, reject) => {
              setTimeout(() => {
                console.log(3);
                reject(new Error(3));
              }, 1000);
            });
          },
          () => {
            return new Promise((resolve, reject) => {
              setTimeout(() => {
                console.log(4);
                resolve(4);
              }, 1000);
            });
          },
          () => {
            console.log(5);
          },
        ];

        chainingAsyncRun(funcArr);
        ```
        </details>

    - 改用`while`、`do-while`、`for`、`for-in`、`for-of`等实现异步效果。
    - 使用第三方库，能够控制每一项之间的执行细节（并行、串行、等）：[async](https://github.com/caolan/async)、[bluebird](https://github.com/petkaantonov/bluebird)。

- 实现一个同时只能执行1个任务的[调度器](../JS方法积累/手写代码/README.md#调度器任务并发单任务插入)

### 跨域请求
><details>
><summary>浏览器同源策略（协议、域名、端口号，必须完全相同）限制</summary>
>
>用 XMLHttpRequest、Fetch 跨源时，先分清卡在哪一步。
>
>1. 请求没发出去。e.g. HTTPS 页面请求 HTTP 资源被拦截，或旧浏览器直接拒绝跨源请求。
>2. 请求发出去了，浏览器按 CORS 规则禁止脚本读取响应。
></details>

1. [CORS](../HTTP相关/README.md#corscross-origin-resource-sharing跨域资源共享)（服务端需要支持）

    >1. 浏览器按 CORS 响应头判断脚本能否读取跨源响应；需要预检的请求只有预检通过才会发送实际请求。
    >2. `jQuery.support.cors = true` 无法给浏览器补上跨源请求能力，也不能替代服务端的 CORS 配置。
2. JSONP（json with padding）（服务端需要支持）

    经典 `<script>` 可以跨源加载。页面用 **GET** 请求数据，服务端返回 `指定的回调名(数据)`，脚本在当前页面执行。只接入可信服务，新接口优先用 CORS。

    ><details>
    ><summary>jQuery在它的<code>AJAX</code>方法中封装了<code>JSONP</code>功能</summary>
    >
    >```js
    >$.ajax({
    >    url: '接口地址',
    >    dataType: 'jsonp',
    >    jsonp: 'callback',  // 传递回调函数名的查询参数名。要指定函数名，用 jsonpCallback
    >    data: {},
    >    success: function (data) {
    >        // data为跨域请求获得的服务端返回数据
    >    }
    >})
    >```
    ></details>
3. WebSocket

    >浏览器允许跨源建立 WebSocket 连接，不按 Fetch 的 CORS 流程预检。服务端要支持 WebSocket，握手时核对 `Origin`，并单独做身份验证和授权。
4. 其他方式

    1. 图片地址

        只能发送GET请求，无法访问服务器的响应文本。可以通过 `load` 或 `error` 得知图片是否加载成功。常用来[统计](../JS方法积累/实用方法/README.md#原生js用请求图片作log统计)。
    2. 通过代理服务器转发请求

        页面请求自己的同源接口，由服务器向约定的上游请求数据并返回。若代理和页面也跨源，仍需配置 CORS。
    3. 通过[浏览器文档间的数据交互](#浏览器文档间的数据交互文档与iframe文档与windowopen的新窗口)

        >e.g. A页面不存在同源策略问题，B页面存在同源策略问题，可通过A页面传递信息给B页面。

>解决浏览器显示`Script error`错误：①引用资源添加`<script src="CDN地址" crossorigin="anonymous"></script>` 且 ②CDN地址资源响应头包含`Access-Control-Allow-Origin: 请求头的Origin值 或 *`。

### 浏览器文档间的数据交互（文档与`<iframe>`、文档与`window.open()`的新窗口）
>没有父子关系的同源页面也可用 `BroadcastChannel` 通信，前提是位于同一存储分区。

1. 同源且持有对方窗口引用时，可以直接操作文档。

    ><details>
    ><summary>跨源窗口之间可以直接访问哪些内容？</summary>
    >
    >1. 可以持有对方的窗口引用，访问有限的属性和方法，如 `closed`、`postMessage`。
    >2. 无法获取DOM、`cookie`、`Web Storage`、`IndexedDB`。仅允许调用部分方法（白名单）。
    ></details>

    历史代码可能通过设置 `document.domain` 放宽同站子域间的部分 DOM 访问限制。该机制已弃用，也不会合并 Web Storage 或 IndexedDB。跨源窗口可使用下文的 `postMessage`。

    1. 与`<iframe>`通信：

        ```js
        // 父窗口调用`<iframe>`的window对象
        var newIframe = document.getElementById('new-iframe').contentWindow;    // 或：window.frames[0]


        // `<iframe>`调用父窗口的window对象
        var father = parent;
        ```
    2. 与`window.open()`的新窗口通信：

        ```js
        // 父窗口调用新打开窗口的window对象
        var newWin = window.open('某URL');


        // 新打开窗口调用父窗口的window对象
        var father = window.opener;
        ```
2. `postMessage`（或`MessageChannel`）文档间通信

    >1. 可以跨源通信。发送方指定目标源，接收方核对消息来源和数据格式。
    >2. ie8、ie9仅支持与`<iframe>`，ie10+支持与`<iframe>`、`window.open()`的新窗口。

    ```js
    // 发送方（也可以发给自己）
    目标window对象.postMessage(信息内容, '目标窗口的确切源');


    // 接收方先核对 e.origin、e.source 和 e.data 的结构，再处理消息。
    window.addEventListener('message', function (e) {
        if (e.origin !== 约定的发送方源 || e.source !== 约定的发送方窗口) return;
        if (typeof e.data !== 'string') return; // 假设约定只接收字符串
        console.log(e.data);
    });
    // 对象通常经过结构化克隆，接收方拿到的对象和发送方原对象不共享引用
    ```
3. 其他方式

    1. 父窗口改变`<iframe>`的hash，`<iframe>`通过监听hash变化的`hashchange`事件获取父窗口信息

        >1. 不受同源政策限制。
        >2. ie8+支持。若只改变hash值，页面不会重新刷新。

        ```js
        // 父窗口改变`<iframe>`的hash值
        document.getElementById('new-iframe').src = '除了hash值，url不变';


        // `<iframe>`窗口监听hash变化，以hash变化当做信息的传递
        window.onhashchange = function () {
            var message = window.location.hash;
            // ...
        };
        ```
    2. 通过监听`window.name`传递信息

        >以下是历史做法。现代浏览器会在跨站导航时清空 `window.name`，不能依赖它在不同站点间传递数据。

        1. 父窗口打开一个子窗口，载入一个不同源的网页，该网页将信息写入`window.name`属性。
        2. 子窗口跳回一个与主窗口同域的网址（文档间访问`window.name`遵循同源策略）。
        3. 主窗口可以读取子窗口的`window.name`值作为信息的传递。

### Web Storage && cookie && IndexedDB
>1. 浏览器会在符合条件的 HTTP 请求中附带 cookie，常用于向服务端传递会话标识。
>2. 浏览器端可用 cookie、Web Storage、IndexedDB、Cache API 等保存数据。Service Worker 可以操作缓存，终止后内存里的变量不会保留。

1. Web Storage（`localStorage`、`sessionStorage`）

    1. 客户端保存，不参与服务器通信。
    2. 键和值都按字符串存。要存普通 JSON 数据可先 `JSON.stringify`，读取时用 `JSON.parse`，注意 `getItem` 找不到键会返回 `null`。
    3. 本地调试建议通过 HTTP 服务访问。直接打开本地文件时，浏览器对存储区的处理可能不同。
    4. 配额由浏览器管理；空间不足时写入会抛出 `QuotaExceededError`。
    5. 拥有方便的API

        同步。

        1. `localStorage` 的存储区通常按源共享，`sessionStorage` 还按顶层浏览上下文（如标签页）隔离。两者都提供：

            `setItem`、`getItem`、`removeItem`、`clear`、`key` 方法和 `length` 属性。`key(i)` 取第 i 个键，不要依赖遍历顺序。
        2. 存储区内容改变时，其他共享该存储区的文档会收到 `storage` 事件，发起修改的窗口收不到。`setItem` 写入相同的值也不触发事件。
    6. 区别

        1. `localStorage`

            1. 同源且处于同一存储分区的页面共享。
            2. 没有内置过期时间，关闭浏览器后通常仍保留。用户清理数据或浏览器的存储策略都可能使其失效。
            3. 应用场景：保存主题、语言等可重新设置的偏好。
        2. `sessionStorage`

            1. 同源且同会话（tab窗口）共享。
            2. 刷新页面后仍保留，关闭标签页通常结束会话。若新窗口保留了 `opener`，最初可能复制一份打开方的同源 `sessionStorage`，之后两边各自修改。
            3. 应用场景：在同一个标签页里保存分步填写的表单草稿。
2. cookie

    1. 客户端保存（JS 添加或响应头设置）。浏览器按域、路径、Secure、SameSite 等规则及请求的凭据模式决定是否发送，HTTPS 会加密传输。

        >1. `Domain` 可设为当前主机名或允许的父域，不能指定无关域名或公共后缀。
        >2. 省略 `Domain` 产生仅匹配当前主机的 cookie。显式指定合法的 `Domain` 时，匹配该域及其子域。
    2. 读取时是 `名1=值1; 名2=值2` 这样的字符串。值里有空格、逗号、分号等字符时，写入前用 `encodeURIComponent`，读出后按相同约定用 `decodeURIComponent`。
    3. 浏览器可按用户设置或隐私策略限制 cookie 的读写，尤其是第三方 cookie。
    4. 单条 cookie 的大小通常限制在约 4 KiB，每域可保存的数量因浏览器而异。

        >cookie 太多时，nginx 等可能返回 `400 Bad Request - request header or cookie too large`。减少请求携带的 cookie，或调大服务端请求头上限。
    5. 原生的cookie接口不友好，需要自己[封装操作cookie](../JS方法积累/废弃代码/README.md#原生js操作cookie)。

        同步。

        1. JS的`document.cookie`：

            1. 一次 `document.cookie` 赋值或一个 `Set-Cookie` 响应头设置一条 cookie；同一响应可包含多个 `Set-Cookie` 头。

                `名=值[; expires=HTTP 日期字符串（GMT）][; max-age=相对时间（秒）][; domain=域名][; path=路径][; secure][; samesite=Strict或Lax或None][; priority=low或medium或high]`

                >1. 服务端用 `Set-Cookie` 设置 `HttpOnly`，`document.cookie` 就不能读、改、删这条 cookie。
                >2. `Secure` 限制 cookie 经 HTTPS 发送。普通 HTTP 站点设置或更新 `Secure` cookie 无效。
                >3. `SameSite` 控制跨站请求是否能携带 cookie。设置 `SameSite=None` 还要设置 `Secure`，仍受浏览器的第三方 cookie 策略限制。
                >4. `priority`是Chrome的提案。
                >5. `max-age` 和 `expires` 同时设置，前者优先。都不设就是会话 cookie，通常随会话结束而清除。部分 App 退到后台或息屏就清除。浏览器还会限制最长有效期，e.g. Chrome 为 400 天。
            2. 读取当前文档可访问且非 `HttpOnly` 的 cookie：

                展示所有cookie`名1=值1[; 名2=值2]`（无法查看其他信息）。
            3. 删 cookie 要对上 `名称`、`domain`、`path`，将 `Max-Age` 设为 `0` 或把 `Expires` 设为过去的时间。默认只匹配当前主机，默认路径从当前 URL 的目录推算。
        2. 支持 Cookie Store API 的安全上下文可用 `cookieStore.addEventListener("change", handler)` 监听可见 cookie 的更改。[Cookie Store 规范](https://cookiestore.spec.whatwg.org/)
    6. 域和路径决定 cookie 的匹配范围。

        >例如，`a.b.c.com` 可在路径匹配时读取具有 `Domain=b.c.com` 且非 `HttpOnly` 的 cookie。由 `b.c.com` 设置且省略 `Domain` 的 cookie 则仅对 `b.c.com` 有效。
    7. 服务端从 cookie 取 `session_id`，找到对应的 session，就能认出同一客户端并保持状态。

    ><details>
    ><summary>僵尸cookie（<a href="https://en.wikipedia.org/wiki/Zombie_cookie">zombie cookie</a>）</summary>
    >删掉后还会自动恢复。e.g. 从 Flash shared object、HTML5 localStorage 等本地备份里读出来再写回 cookie。
    ></details>
3. IndexedDB

    1. 客户端保存，不参与服务器通信。
    2. 记录值须支持结构化序列化；函数和 DOM 节点无法存入。[IndexedDB 规范](https://w3c.github.io/IndexedDB/#value-construct)

        1. 不属于~~关系型数据库~~（不支持~~SQL查询语句~~），更接近NoSQL数据库。
        2. 对象仓库按键值对存记录，主键唯一。用 `add` 插入重复主键会报错。
        3. IndexedDB不仅可以储存字符串，还可以储存二进制数据（ArrayBuffer实例和Blob实例）。
    3. ie10+。
    4. 可用空间取决于源的配额和设备可用空间，不能假定每个数据库有固定容量。
    5. 异步。支持事务。

        复杂的API。
    6. 同源且处于同一存储分区的页面共享。
    7. 持久化本地存储。

>隐私浏览通常允许临时写入，存储配额和访问策略由浏览器决定。结束隐私会话后通常会清除数据。

### 错误处理机制
>1. 抛错后沿当前调用栈往外找 `catch`。`catch` 再抛错就继续往外找。一路没人处理，浏览器会报告错误，可监听 `window` 的 `error`。
>2. 没接住的错误会中断当前 `<script>` 或 `try` 块，其他脚本仍可执行。异步回调另起调用栈。

1. 原生错误类型

    >来自：[MDN：Error](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/Error)。

    常见的有 `Error`、`EvalError`、`RangeError`、`ReferenceError`、`SyntaxError`、`TypeError`、`URIError` 和 `AggregateError`。e.g. `Promise.any` 的所有候选项都失败时，拒绝原因是 `AggregateError`。

    `Error.isError(值)`（ECMAScript 2026）可以识别跨执行环境的错误对象，例如由另一个`<iframe>`创建的`Error`，不受`instanceof Error`的原型判断限制。

    >建议 `throw new Error('错误说明')`。常见引擎会在创建 `Error` 时记录调用栈，直接抛出字符串或普通对象不会自动附上这些信息。
2. 自定义错误

    ```js
    // ES5 和 ES6 两种写法分别运行。ES5 例子只模拟原型链，不会通过 Error.isError 判断
    function MyError(message) {
        this.stack = (Error.call(this, message)).stack;
        this.message = message || '默认信息';
        this.name = 'MyError';
    }
    MyError.prototype = Object.create(Error.prototype, {constructor: {value: MyError}});
    ```

    ```js
    // ES6的class-extends
    class MyError extends Error {
        constructor(message = '默认信息') {
            super(message);
            this.name = 'MyError';
        }
    }
    ```
3. 手动抛出错误

    ```js
    // 分别执行，每次 throw 都会中断当前的执行流程
    throw 'Error'                  // 抛出字符串
    throw 100                      // 抛出数值
    throw true                     // 抛出布尔值
    throw { message: 'An Error' }  // 抛出对象
    throw new Error('An Error')    // 抛出Error类型错误，参数是字符串
    ```
4. 处理代码中抛出的错误

    >脚本自身解析失败时，其中的 `try` 块不会执行。若是在已运行的代码中解析新输入（如 `JSON.parse`），抛出的 `SyntaxError` 可以捕获。

    1. `try-catch-finally`

        1. `try` 后至少跟一个 `catch` 或 `finally`，也可以都跟。
        2. `catch` 能接住 `try` 内同步调用抛出的错误，也能接住 `await` 的 Promise 拒绝。处理后没再抛，错误就不会继续往外传。
        3. `try { setTimeout(() => { throw Error() }, 0) } catch (e) {}` 接不住回调里的错误。在回调里捕获，或监听 `window` 的 `error`。

        ><details>
        ><summary>离开前先执行 <code>finally</code>。如果里面也写了 <code>return</code>，之前抛的错还会传出去吗？</summary>
        >
        >1. 正常结束、抛错、`return`、`break`、`continue` 都会先走 `finally`。它正常结束就接着做原来的事（包括继续抛出未捕获的错误）。
        >
        >    1. 如果它自己执行了上述跳转，就以它为准。
        >
        >        ```js
        >        (function () {
        >          try {
        >            throw new Error("哦豁");
        >          } catch (ex) {
        >            console.error("内层", ex.message);
        >            throw ex;
        >          } finally {
        >            console.log("最终");
        >            return; // 覆盖上面的 throw，调用方收不到异常
        >          }
        >        })();
        >
        >        // => 内层, 哦豁, 最终 （不会抛出错误）
        >        ```
        ></details>

    2. `window`的`error`事件

        1. 页面脚本未捕获的同步异常会触发 `window` 的 `error` 事件。未处理的 Promise 拒绝由 `unhandledrejection` 报告。
        2. 传参

            1. `window.onerror`方法会传入多个参数：`message`、`fileName`、`lineNumber`、`columnNumber`、`errorObject`。
            2. `window.addEventListener('error', (event) => {})`只会传入一个参数。
        3. 去掉控制台的异常显示

            1. `window.onerror`，若方法返回`true`，则浏览器不再显示错误信息。
            2. `window.addEventListener('error', (event) => {})`，若回调函数调用`event.preventDefault()`，则浏览器不再显示错误信息。

        - 提前注册在另一个脚本中的监听器可以收到后续经典脚本的语法错误。HTTP 错误状态需在请求处理逻辑中检查。

        >控制台输入的同步错误代码无法被`window`的`error`事件捕获，代码中、控制台输入的异步错误代码可以被捕获。

        ```js
        window.addEventListener('error', (event) => {
          /* code */

          event.preventDefault() // 浏览器不再显示错误信息
        })


        /**
         * window错误处理
         * @param {String} msg - 错误信息提示
         * @param {String} url - 错误出现url
         * @param {Number} line - 错误出现行数字
         * @param {Number} column - 错误出现列数字
         * @param {Object} error - 错误对象
         * @returns {Boolean} - true：不显示错误信息|false：显示
         */
        window.onerror = function (msg, url, line, column, error) {
          /* code */

          return true            // 浏览器不再显示错误信息
        }
        ```
    3. 资源加载错误的监听

        可以监听各资源的错误情况，包括：`<script>`、`<link>`、`<img>`、媒体资源、等。

        >浏览器通常不会对 `<iframe>` 触发加载失败的 `error` 事件，加载失败也可能触发 `load`。要判断子页面是否准备好，可让它主动发送 `postMessage`。

        ```js
        window.addEventListener('error', function (event) {
          // 资源加载报错（event.target：错误资源的DOM）
          if (event.target instanceof Element) {
            const log = {
              type: "resourceError",
              fileName: event.target.currentSrc || event.target.src || event.target.href,
              tagName: event.target.tagName,
            };
            console.log("静态资源加载报错", log); // 进行上报
          }
          // js 执行报错
          else {
            console.log("JS执行报错", event);
          }
        }, true)    // 资源加载的 error 不冒泡，在 window 上监听要使用捕获阶段
        ```
    4. `window`的`unhandledrejection`事件

        Promise 的拒绝在浏览器检查时仍未被处理，会触发 `unhandledrejection`。可从 `event.reason` 取拒绝原因。出于隐私考虑，跨源脚本产生的拒绝可能不会触发该事件。

        ```js
        window.addEventListener('unhandledrejection', (event) => {
          /* code */

          event.preventDefault()  // 浏览器不再显示错误信息
        })


        window.onunhandledrejection = function (event) {
          /* code */

          event.preventDefault()  // 浏览器不再显示错误信息。或：return false
        }
        ```
    5. 图像的`onerror`事件

        >1. 只要图像的src属性中的URL不能返回能被识别的图像格式，就会触发图像的`error`事件。
        >2. 事件不冒泡。已插入页面的 `<img>` 加载失败时，可以像上面那样在 `window` 的捕获阶段监听。
        >3. 给 `Image` 实例或 `<img>` 注册的 `error` 回调会收到 `Event` 对象。

        1. `<img>`的`error`事件

            ```html
            <img src="错误地址" onerror="func();">
            ```
        2. `Image`实例的属性

            ```js
            var img = new Image();  // 或document.createElement('img');

            img.onerror = function (event) {
                /* code */
            };

            img.src = '错误地址';
            ```
5. 运用策略
    >能就地处理的，同步用 `try-catch`，Promise 用 `.catch()` 或 `.then()` 的第二个参数。全局监听 `error` 和 `unhandledrejection`，收集遗漏的异常和拒绝。

    1. 非客户端页面

        在加载业务 JS 之前监听 `error` 和 `unhandledrejection`，分别收集异常和未处理的 Promise 拒绝。
    2. 客户端内嵌页面

        1. 在加载JS之前配置好`window`的`error`。
        2. 客户端回调函数嵌套一层`try-catch`，提示**哪个方法发生错误等额外信息**。

            >Native 调用 WebView 中的 JS 时，能拿到哪些错误信息取决于容器和调用方式。
        3. 为了避免 JS 还没加载好就调用回调函数，可在页面初始化完成后通知 Native，再由 Native 发起调用。

    >抛错时说明失败原因，捕获后按业务需要恢复、提示或上报。

    - 压缩后的 JS 用 SourceMap 定位到源码行。可限制只有指定 IP 能访问 SourceMap。
    - 尽量避免~~静默错误~~（`try-catch`的`catch`没有任何处理，也没有任何提示）

        `catch` 里要么补救，要么把错误暴露出来（打印、上报或重新抛出），别悄悄吞掉。

### 预加载
浏览器可以提前解析域名、建立连接或下载资源。预加载也会占用带宽，优先给当前页很快要用、但浏览器发现得晚的资源。

1. `<link>`预加载

    1. `<link rel="preload" href="./cover.webp" as="image">`

        `as` 指明用途，浏览器据此设置请求方式和优先级。预加载只取资源，仍需用 `<img>` 等实际使用。两次请求的 URL、用途和跨源凭据模式要匹配，才便于复用。

        >预加载字体还要对齐 CORS 模式，即使同源也要加 `crossorigin`。e.g. `<link rel="preload" href="./text.woff2" as="font" type="font/woff2" crossorigin>`。
    2. 其他资源提示

        1. `<link rel="prefetch" href="资源">`

            提示浏览器在条件允许时提前获取后续页面可能用到的资源，能否复用还取决于缓存策略。
        2. ~~`<link rel="prerender" href="页面地址">`~~

            已废弃。支持 Speculation Rules 的浏览器可按规则预渲染可能打开的页面。
        3. `<link rel="dns-prefetch" href="域名">`

            解析DNS。
        4. `<link rel="preconnect" href="域名">`

            提前为目标源建立连接，可能包括 DNS 解析和传输层、TLS 握手。
2. 实现预加载图片

    1. JS

        ```js
        var img = new Image();  // 或document.createElement('img');

        img.onload = function () {
            console.log('加载成功');
        };
        img.onerror = function () {
            console.log('加载失败');
        };
        img.src = '图片地址';
        ```

        >`img.complete` 不能判断是否命中缓存。加载失败、没设置 `src` 等情况下也可能为 `true`。
    2. CSS、HTML

        1. `background-image`

            背景图是否请求取决于样式是否生效、元素是否生成布局盒等条件。`display: none` 的元素通常不会请求背景图，`opacity: 0` 或 `visibility: hidden` 的元素仍可能请求。
        2. `<img>`

            普通 `<img>` 即使设置了 `display: none`，也可能发出请求。`loading="lazy"` 等设置会影响加载时机。

><details>
><summary>e.g. 预加载字体、图片、音频、视频，并显示进度条</summary>
>
>音视频只等到元数据可用，`preload="auto"` 是给浏览器的提示。这里统计已成功或已失败的资源项数，不能据此判断所有文件都下载完毕。
>
>```vue
><template>
>  <div>
>    loading:{{ completedNumber }}/{{ resourceNumber }}
>
>    <!-- 字体 -->
>    <span class="font-sample">0123456789</span>
>
>    <!-- 图片 -->
>    <img
>      v-for="img of imgArray"
>      :key="img"
>      :src="img"
>      @load="loadHandler"
>      @error="loadHandler"
>    >
>
>    <!-- 音频/视频 （loadeddata、loadedmetadata） -->
>    <audio
>      v-for="audio of audioArray"
>      :key="audio"
>      :src="audio"
>      preload="auto"
>      @loadedmetadata="loadHandler"
>      @error="loadHandler"
>    />
>    <video
>       v-for="video of videoArray"
>       :key="video"
>       :src="video"
>       preload="auto"
>       @loadedmetadata="loadHandler"
>       @error="loadHandler"
>     />
>  </div>
></template>
>
><script>
>import img1 from '@/assets/images/图1.png'
>import img2 from '@/assets/images/图2.png'
>import img3 from '@/assets/images/图3.png'
>import img4 from '@/assets/images/图4.png'
>
>export default {
>  data () {
>    return {
>      imgArray: [
>        img1,
>        img2,
>        img3,
>        img4
>      ],
>
>      audioArray: [
>        '音频地址1',
>        '音频地址2',
>        '音频地址3'
>      ],
>
>      videoArray: [
>        '视频地址1',
>        '视频地址2'
>      ],
>
>      completedNumber: 0
>    }
>  },
>  computed: {
>    resourceNumber () {
>      return this.imgArray.length + this.audioArray.length + this.videoArray.length + 1  // 1：字体
>    }
>  },
>  mounted () {
>    document.fonts.load('16px "字体族名"', '0123456789')
>      .catch(error => console.error(error))
>      .finally(() => { this.completedNumber++ })
>  },
>  methods: {
>    // 每个元素只计一次，避免媒体已收到元数据后又报错时重复计数
>    loadHandler (event) {
>      const el = event.currentTarget
>      if (el.dataset.counted) return
>      el.dataset.counted = "1"
>      this.completedNumber++
>    }
>  }
>}
></script>
>
><style scoped>
>  @font-face {
>    font-family: "字体族名";
>    src: url("~@/assets/font/字体族名.woff") format("woff");
>  }
>  .font-sample {
>    font-family: 字体族名;
>    visibility: hidden;
>  }
>  img, audio, video {
>    display: none;
>  }
></style>
>```
></details>

### 判断对象、方法是否定义
>下面的 `typeof` 判断能处理未声明的变量，但不能绕过 `let`、`const` 等声明的暂时性死区。

1. 判断对象方法是否可以执行

    ```js
    /* 对象已经定义 && 对象不等于null && 对象方法存在 */
    if (typeof obj !== 'undefined' && obj !== null && typeof obj.func === 'function') {
        /* 对象方法已定义 可执行 */
    }
    ```
2. 判断全局对象方法是否可以执行

    ```js
    /* window的子对象存在 && 对象方法存在 */
    if (window.obj && typeof window.obj.func === 'function') {
        /* 对象方法已定义 可执行 */
    }
    ```
3. 判断是否需要重新定义

    ```js
    /* 对象不存在 || 对象等于null || 对象方法不存在 */
    if (typeof obj === 'undefined' || obj === null || typeof obj.func !== 'function') {
        /* 对象或对象方法没有定义 需重新定义 */
    }
    ```
4. 变量已定义

    ```js
    /* 变量已定义 && 变量不等于null */
    if (typeof a !== 'undefined' && a !== null) {
        /* 对象已定义 可操作 */
    }
    ```

### 浏览器缓存
>[深入理解浏览器的缓存机制](https://juejin.cn/post/6844904023665934349)。

1. [HTTP定义的缓存机制](../HTTP相关/README.md#http缓存)
2. 数据缓存

    >因为保存在客户端，因此都不应该保存用户的隐私数据。

    Web Storage（`localStorage`、`sessionStorage`）、cookie、IndexedDB、等。
3. 其他缓存机制（不推荐）

    1. HTML的`<meta>`设置缓存情况：

        以下是历史写法。缓存策略应由服务器发送 HTTP 响应头。`no-cache` 要求复用前验证，`no-store` 要求不存储响应。

        ```html
        <meta http-equiv="pragma" content="no-cache">
        <meta http-equiv="cache-control" content="no-cache">
        <meta http-equiv="expires" content="0">
        ```
    2. `<html>` 的 `manifest` 应用程序缓存（AppCache，已废弃，现代浏览器可用 Service Worker 配合 Cache API 实现离线缓存）

        ```html
        <html manifest=".manifest文件/.appcache文件">
        ```

---
## 编程技巧

### JS代码风格规范（coding style guide）
1. 严格模式`use strict`

    写在经典脚本或函数体开头。ES 模块和类的主体默认就是严格模式。

    >1. 拼接多个经典脚本时，若合并后的脚本以 `"use strict"` 开头，后续代码也会在严格模式下执行。写在其他语句后面则可能只是一条字符串表达式。
    >2. 可以用`(function () {'use strict';/* 执行内容 */}());`匿名函数方式使用严格模式。
2. 全等`===`（不全等`!==`）与等号`==`（不等`!=`）的区别

    >[JS比较表](https://dorey.github.io/JavaScript-Equality-Table/)。

    1. `==` 和 `!=` 按[相等比较规则](#数据类型转换)判断，类型不同时可能发生转换。e.g. `0 == false` 为 `true`，`0 == null` 为 `false`。
    2. `===` 和 `!==` 都不做类型转换。类型不同，前者返回 `false`，后者返回 `true`。

        >`NaN` 是唯一不严格等于自己的值。`+0` 和 `-0` 严格相等。

        `Array` 和 TypedArray 的 `indexOf/lastIndexOf`、`switch-case` 都按 `===` 比较，找不到 `NaN`。

    - `Array` 和 TypedArray 的 `includes`、`Map` 的键、`Set` 的值按 SameValueZero 比较，认得 `NaN`，不区分 `+0` 和 `-0`。

    - `Object.is(NaN, NaN)` 为 `true`，`Object.is(+0, -0)` 为 `false`。

    >1. 建议：都用`===`或`!==`进行比较。
    >2. `>=`、`<=` 不能拆成 `>`、`<` 和 `==` 的组合。e.g. `null >= 0` 为 `true`，`null > 0 || null == 0` 却为 `false`。
3. 三元运算符应当仅仅用在条件赋值语句中，而不要作为`if`语句的替代：

    1. `var a = condition ? '1' : '2';`
    2. ~~`condition ? func1() : func2();`~~
4. 命名

    1. 变量命名的前缀应当是**名词**，函数命名的前缀应当是**动词**。
    2. 约定函数名：

        1. `can`、`has`、`is`开头的返回值是布尔型。
        2. `get`开头的返回是非布尔型。
        3. `set`开头的执行保存动作。
    3. 常量用大写字母和下划线分割，如：`MAX_COUNT`。
    4. 构造函数用大驼峰命名法（Pascal Case），首字母大写（以非动词开头），单词首字母大写：

        1. `var a = new Person();   // 构造函数`
        2. `var b = getPerson();    // 普通函数`
    5. 不要用多行的字符串写法

        ><details>
        ><summary>e.g.</summary>
        >
        >```js
        >/* 不提倡的多行写法 */
        >var a = 'abc\
        >def';
        >
        >
        >/* 一般写法 */
        >var b = 'abc' +
        >    'def';
        >```
        ></details>
    6. 对象的属性、方法，与变量、方法命名规则相同。
    7. 开头的下划线 `_` 只是私有命名约定。要限制类外访问，可用 `#` 声明私有字段或方法。
5. 使用字面量替代构造函数（普通函数）的[数据创建方式](../前端内容/基础知识.md#数据创建方式)

    >好处：
    >1. 代码更少。
    >2. 避免混淆不同参数的含义。e.g. `new Array(3)` 创建长度为 3 的稀疏数组，`[3]` 只有一项。
    >3. `new String('a')` 得到包装对象，`'a'` 是字符串原始值。

    1. 对象

        e.g.

        ```js
        /* 不提倡的构造函数写法 */
        var a1 = new Object();
        a1.attr1 = '...';
        var a2 = new Object({attr1: '...'});


        /* 提倡的字面量写法 */
        var b = {attr1: '...'};
        ```
    2. 数组

        e.g.

        ```js
        /* 不提倡的构造函数写法 */
        var arr1 = new Array('a', 'b');


        /* 提倡的字面量写法 */
        var arr2 = ['a', 'b'];
        ```
    3. 字符串

        e.g.

        ```js
        /* 不提倡的构造函数写法 */
        var str1 = new String('a');


        /* 提倡的字面量写法 */
        var str2 = 'a';
        ```

    - 其他数据类型
6. 注释规范

    1. 单行注释：`//`后不空格

        - 使用场景：

            1. 代码上方独占一行，缩进与备注内容一致，注释前必须空一行。
            2. 代码尾部（至少一个缩进）。
            3. 被注释的大段代码。
    2. 多行注释：`/*`和`*`后空一格

        - 使用场景：

            1. 代码上方独占多行，缩进与备注内容一致，注释前必须空一行。
            2. 作用：

                1. 难以理解的代码。
                2. 可能被误认为错误的代码。
                3. 浏览器特性hack。
    3. 函数注释规范（使用部分[JSDoc](https://jsdoc.app/)）

        >[@param](https://jsdoc.app/tags-param)、[@returns](https://jsdoc.app/tags-returns)。

        ```js
        /**
         * 方法描述
         * @constructor - （是否构造函数）
         * @param {Number} param1 - 参数描述，限制值为：1 描述|2 描述|3 描述
         * @param {Object|String|Boolean|Function|Array} param2 - 参数描述
         * @param {*} [param3] - 任意类型、可选参数
         * @param [param4 = 'default'] - 可选参数拥有默认值
         * @param {Object} param5 - 对象
         * @param {Object|String|Boolean|Function|Array} param5.param5_1 - 对象的属性描述
         * @param {...Number} param6 - 剩余的数值参数
         * @returns {Object|Undefined} result - 参数描述
         */
        function func(param1, param2, param3, param4, param5, ...param6) {
            // param5.param5_1

            return { param1, param2, param3, param4, param5, param6 };
        }
        ```

        >jsdoc中类型的注释，大部分都可以用ts定义。
7. JS编程风格总结（programming style）

    >参考：[阮一峰：JavaScript 编程风格](http://javascript.ruanyifeng.com/grammar/style.html)。

    1. 表示区块起首的大括号，不要另起一行。
    2. 调用函数时，函数名与左括号之间没有空格。
    3. 所有其他语法元素与左括号之间，都有一个空格。
    4. 不要省略句末的分号。
    5. 不要使用`with`语句。
    6. 不要使用「相等」（`==`）运算符，只使用「严格相等」（`===`）运算符（同理仅使用`!==`，不使用`!=`）。
    7. 不要将不同目的的语句，合并成一行。
    8. 所有变量声明都放在函数的头部。
    9. 所有函数都在使用之前定义。
    10. 避免使用全局变量；*若不得不使用，则用大写字母表示变量名。*
    11. 只需指定原型可用 `Object.create()`，还要执行构造函数初始化实例时用 `new`。
    12. 构造函数的函数名，采用首字母大写；其他函数名，一律首字母小写。
    13. 不要使用自增（`++`）和自减（`--`）运算符，用`+= 1`和`-= 1`替代。
    14. 不省略大括号。
8. JS编码规范

    绝大部分同意[fex-team:styleguide](https://github.com/fex-team/styleguide/blob/master/javascript.md#javascript编码规范)。

    >可以设置为IDEs的**Reformat Code**的排版样式。
9. 用户体验

    1. 平稳退化（优雅降级）：当浏览器不支持或禁用了JS功能后，访问者也能完成最基本的内容访问。

        1. 为JS代码预留出退路（`<a>`添加`href`属性，用JS事件绑定去拦截浏览器默认行为）

            `<a href="真实地址" class="j-func">...</a>`

            >`href="真实地址"`也是为了SEO。
        2. ~~javascript伪协议~~

            `<a href="javascript: func();">...</a>`
        3. ~~内嵌事件处理程序~~

            `<a href="#" onclick="func();return false;">...</a>`
    2. 渐进增强：先完成基本通用功能，再追加额外功能。
    3. 向后兼容：确保老版本浏览器基本可用，使之虽不能支持某些功能，但仍能基本访问。

        1. 能力检测：`if (typeof func === 'function') { func(); }`。
        2. 怪癖检测：`try-catch`。
        3. 浏览器嗅探技术（用户代理`navigator.userAgent`检测）。
    4. 资源分离：把样式表、脚本分离出HTML。

        1. 使用外部资源。
        2. 不在HTML内嵌：事件处理程序、javascript伪协议。
        3. 对只为DOM增添的内容，转移到外部资源中动态创建。
    5. 性能优化[从URL输入之后](../前端内容/README.md#页面解析渲染步骤)就开始考虑。

        1. 关于「性能」的写法建议，更多的是一种编程习惯（微优化）：写出更易读、性能更好的代码。
        2. 在解决页面性能瓶颈时，要从URL输入之后就进行[网站性能优化](../前端内容/README.md#网站性能优化)；避免在处理网页瓶颈时进行~~微优化~~。

### 编程实践（programming practices）
1. UI层的松耦合

    1. 不要~~用JS修改CSS样式~~，JS仅修改class（任何时刻，CSS中的样式都可以修改，而不必更新JS）。

        >特例：根据页面重新定位，可以用JS设定位置（如：`top`、`left`等）。
    2. 将HTML从JS中抽离，避免增加跟踪文本和结构性问题的复杂度。可以使用模板引擎，如：[handlebars.js](https://github.com/wycats/handlebars.js)。
2. 避免使用全局变量

    >任何来自函数外的数据都应当以参数形式传进函数：将函数与其外部环境隔离开。

    1. 单全局变量

        只留一个不与内置 API 重名的全局对象，其他变量、方法都挂到它下面。
    2. 零全局变量（立即调用的函数表达式）

        隔离代码。

        ```js
        (function (win) {
            'use strict';   // 严格模式可以避免给未声明的名字赋值时意外创建全局属性

            var doc = win.document;
            /* 代码 */
        }(window));
        ```
3. 事件处理程序

    1. 把事件逻辑（与用户行为相关的代码）与应用逻辑（与应用相关的功能性代码）隔离开。
    2. 不要分发事件：

        只让事件处理函数接触 `event`。先处理默认行为和冒泡，再把业务需要的数据传进去。
4. 将配置数据从代码中分离

    配置数据：URL、展示内容、重复的值、设置、任何可能发生变更的值。

### 函数防抖、函数节流
>都是用来限制某个函数在一定时间内执行次数的技巧。

1. 防抖（debounce）

    每次触发都重新计时。e.g. 搜索框停输 300ms 才查一次。也可以第一次立即查，停满 300ms 后才允许下次触发。
2. 节流（throttle）

    两次执行至少隔一段时间。e.g. 一直滚动页面，每 300ms 最多处理一次。

- 竞争冒险（race hazard、竞态条件、竞争条件、race condition）

    输入 `a` 再输入 `ab`，后发的请求先回来，旧结果就可能盖掉新结果。快速切换按钮也一样。防抖能少发请求，**只采用最新请求的结果**才能防止旧结果覆盖。

    React 连续更新计数也要当心旧值。`const [count, setCount] = useState(0)` 后，连续两次 `setCount(count + 1)` 可能都在设 `1`。改用 `setCount(prev => prev + 1)`。

### 自执行匿名函数（拉姆达，λ，lambda）
立即调用的函数表达式（IIFE，Immediately Invoked Function Expression）。

>表达式可以有名字，也可以匿名。块作用域可以隔离局部变量，IIFE 还可直接返回初始化结果。

1. 写法：

    >用括号把 `function` 放在表达式位置，后面就能跟 `()` 立即调用。

    ```js
    /* 建议方式 */
    ;(function () {}())
    ;(function () {})()
    ;(() => {})()       // 箭头函数

    /* 不推荐方式 */
    ;[function () {}()]

    ~function () {}()
    !function () {}()
    ;+function () {}()
    ;-function () {}()

    delete function () {}()
    typeof function () {}()
    void function () {}()

    var f = function () {}()

    1, function () {}()
    1 ^ function () {}()
    1 > function () {}()
    ```
    >`new function () {}()` 是构造调用，创建并返回实例，和这里的普通函数调用含义不同。

2. 把 `i` 传给立即调用的函数，每次创建一个独立的形参，回调就能记住这一轮的值。

    ><details>
    ><summary>e.g.</summary>
    >
    >```js
    >for (var i = 0; i < 3; i++) {
    >    // 所有回调共享同一个 i
    >    setTimeout(function () {
    >        console.log(i);         // => 3 => 3 => 3（闭包作用：每个结果都同一个值）
    >    }, 0);
    >}
    >
    >for (var i = 0; i < 3; i++) {
    >    // 每次立即调用都创建一个新的形参 para
    >    (function (para) {
    >        setTimeout(function () {
    >            console.log(para);  // => 0 => 1 => 2（结果是传入进匿名函数的参数）
    >        }, 0);
    >    }(i));
    >}
    >```
    ></details>
3. 可以添加函数名：`(function 内部名字 () { console.log(内部名字); }())`

    1. 方便从调用栈里识别这个函数。
    2. 可以在函数内部按名字引用自身。

- 前端模块化的实现方案之一

### Tips
1. `var a = b = c = 1;` 只声明了 `a`。

    赋值从右向左，先给 `c` 赋值，再给 `b`，最后给 `a`。若 `b`、`c` 未声明，非严格模式下通常会创建全局属性，严格模式下会报错。要声明三个局部变量，可写 `var a = 1, b = 1, c = 1;`。
2. `var a = a || {};`执行顺序：

    <details>
    <summary>等价于：</summary>

    ```js
    /* 不是传参情况 */
    var a;

    if (!a) { // 也包含 NaN、0n 等假值
        a = {};
    }


    /* 传参情况 */
    function func(b) {
        if (!b) {
            b = {};
        }
    }
    ```
    </details>

    1. 声明提前`var a;`。
    2. 右侧的表达式`a || {}`先执行：根据规则先判断a的值是否为真，若a为真，则返回a；若a不为真，则返回{}。
    3. 最后再将结果赋值给`a`。

    ><details>
    ><summary>变量未声明，<code>var a = b || {};</code> 和 <code>if (c) {}</code> 仍会报 <code>ReferenceError</code>。可先用 <code>typeof</code> 检查。</summary>
    >
    >1. `var a = (typeof b !== 'undefined' && b) || {};`
    >2. `if (typeof c !== 'undefined' && c) {}`
    ></details>
3. `if`、`while`之类的判断语句中用赋值操作：

    （大部分是误用）赋值的内容Boolean后为假会导致条件判断为假：`if(a = false){/* 不执行 */}`。

    >判断语句内只判断整体返回值是`true`还是`false`，与里面执行内容无关（尽管对其语法有所限制）。
4. 逗号操作符`,`对每个操作对象求值（从左至右），然后返回最后一个操作对象的值。

    1. `(0, obj.func)()`相当于`0; var tmp = obj.func; tmp();`

        ```js
        const obj = {
          func () {
            console.log(this)
          }
        }

        obj.func();     // obj
        (0, obj.func)() // 浏览器非严格模式下是 window，严格模式下是 undefined
        // 返回最后一个操作对象的值，返回一个方法
        ```
    2. `if(var a = 1, b = 2, c = 3, false){/* 不执行 */}`（已语法报错）：

        >`var a, b` 里的逗号分隔两项声明，`let`、`const` 同理。这里没有逗号运算。
    3. `var a = [10, 20, 30, 40][1, 2, 3]; // 40`：

        1. `[10, 20, 30, 40]`被解析为数组；
        2. `[1, 2, 3]`被解析为属性调用，逗号操作符取最后一个值为结果。

        因此结果为数组`[10, 20, 30, 40]`的`[3]`属性值：`40`。
5. `{a: 'b'} + 1; // 1`：

    大括号视为代码块，没有返回值。需要给大括号加上小括号，表明为一个值：`({a: 'b'}) + 1; // [object Object]1`。
6. 判断DOM是否支持某属性：

    若要判定一个属性是否被DOM所支持，新建一个DOM来判断：`if('属性' in document.createElement('某标签')){...}`。

    >在DOM中随意添加一个属性，`此属性 in 此DOM`永远为真，不可以判断是否此DOM存在此属性（或方法）。
7. `eval`（尽量不用`eval`）

    1. `eval` 只把字符串原始值当代码解析，其他值原样返回。

        >下面第一行传入函数对象，第二行传入包含函数声明的字符串。

        ```js
        eval(function a() {});   // function a() {}（但没有声明）
        eval('function b() {}'); // undefined（声明成功）
        ```

        >1. `if` 条件里的 `function` 是函数表达式，函数对象为真，名字不会声明到外层。
        >2. 浏览器里的 `setTimeout`、`setInterval` 也能执行字符串代码。
    2. 非严格模式下直接调用 `eval`，里面的 `var` 和函数声明可在外层生效。`let`、`const` 以及严格模式下的声明只在 `eval` 内有效。

        >[MDN：eval](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/eval#direct_and_indirect_eval)
8. 获取数组中最大最小值：

    1. `Math.min(...[1, 2, 3])`或`Math.min.apply(null, [1, 2, 3])`
    2. `Math.max(...[1, 2, 3])`或`Math.max.apply(null, [1, 2, 3])`
9. 获取CSS的样式：

    1. `dom.style`：仅`style`内嵌样式。
    2. `window.getComputedStyle(dom[, 伪元素字符串])` 返回实时、只读的样式对象。读取的是解析值（resolved value），部分布局属性会给出实际使用值。

        >`window.getComputedStyle(dom[, 伪元素字符串])`获取的是只读对象，不允许任何方式设置（包括 ~~`setProperty`~~）。
10. 设置CSS的`style`内嵌样式：

    1. `cssText`（ie8-返回时不包含最后一个`;`）：

        1. 添加：`dom.style.cssText += '; 样式: 属性; 样式: 属性'`
        2. 替换：`dom.style.cssText = '样式: 属性; 样式: 属性'`

        >若赋值错误，则去除无效样式、保留有效的赋值内容。同名属性的重要性相同时，后面的有效声明覆盖前面的。
    2. 添加某个`style`内嵌样式属性：`dom.style.某属性名 = '值'`或`dom.style.setProperty('某属性名','值')`。
    3. 删除某个`style`内嵌样式属性：`dom.style.某属性名 = ''`或`dom.style.setProperty('某属性名','')`或`dom.style.removeProperty('某属性名')`。

    >若赋值错误，则保持赋值前的值。
11. 页面离开、关闭或刷新时

    >上报少量统计数据可监听 `document` 的 `visibilitychange`。当 `document.visibilityState === 'hidden'` 时调用 `navigator.sendBeacon(地址, 数据)`。切换标签页也会触发，注意去重。返回 `true` 只表示已排队。

    1. `beforeunload`

        有未保存的修改时再注册，保存后解绑。页面发生过用户交互，浏览器才可能显示离开确认框，文案由浏览器决定。移动端切后台后被系统关闭，事件可能根本不触发。

        ```js
        function confirmLeave(e) {
          e.preventDefault();
          e.returnValue = true; // 兼容旧浏览器
        }
        // 有未保存的修改时
        window.addEventListener('beforeunload', confirmLeave);
        // 保存成功后再执行 window.removeEventListener('beforeunload', confirmLeave);
        ```
    2. `unload`

        已废弃，页面进入往返缓存或进程被关闭时可能不触发。需要处理页面离开可监听 `pagehide`，关键数据要在使用过程中及时保存。
12. 有 `id` 的 HTML 元素可能通过 `window[id]` 访问。遇到重名、内置属性或同名窗口时，结果未必是预期元素，建议用 `document.getElementById(id)`。

    ><details>
    ><summary>e.g.</summary>
    >
    >```html
    ><div id="j-dom"></div>
    >
    ><script>
    >  document.getElementById('j-dom') === window['j-dom']  // 当window原本没有j-dom属性时成立
    ></script>
    >```
    ></details>
13. 页面后退

    `history.back()` 尝试回到上一条历史记录，没有上一条就不动。`document.referrer` 不能判断能否后退。

    >1. 若是新打开的窗口（`target="_blank"`），则会出现`document.referrer`有值，但`history.back()`已后退到底。
    >2. 若是`history.pushState/replaceState`改变路由，则不改变`document.referrer`（可能初始`document.referrer === ''`）。
    >3. 来源策略可能省略来源，哪怕当前窗口有上一条记录，`document.referrer` 也可能是空字符串。
14. `encodeURIComponent/decodeURIComponent` 处理 URI 的单个组成部分，如查询参数的键或值。`encodeURI/decodeURI` 用于完整 URI，会保留有特殊用途的分隔符。~~`escape/unescape`~~ 已废弃。

    1. `encodeURIComponent`

        转义除了以下字符之外的所有字符：`英文字母` `0~9` `(` `)` `.` `!` `~` `*` `'` `-` `_`
    2. `encodeURI`

        转义除了以下字符之外的所有字符：`英文字母` `0~9` `(` `)` `.` `!` `~` `*` `'` `-` `_` `;` `,` `/` `?` `:` `@` `&` `=` `+` `$` `#`
15. URL携带JSON数据：

    手动拼接查询参数时，值用 `encodeURIComponent(JSON.stringify(数据))`，取出原始参数值后再解码、解析。用 `URLSearchParams` 时它已负责编码和解码，不要重复处理。

    ```js
    const params = new URLSearchParams();
    params.set("data", JSON.stringify({ text: "a+b & c" }));
    const data = JSON.parse(new URLSearchParams(params.toString()).get("data"));
    console.log(data.text); // a+b & c
    ```

    >浏览器会规范化 URL。e.g. 路径里的中文转成 UTF-8 字节再做百分号编码（RFC 3986）。请求和 `window.location.href` 用的是编码后的地址，`decodeURI(window.location.href)` 未必能还原原始输入。
16. 解析 HTML 时遇到阻塞解析的经典脚本，脚本能访问前面已解析的标签，后面的还没创建。带 `defer` 的外部经典脚本和默认的模块脚本在文档解析后执行，`async` 脚本则要看加载时机。

    ```html
    <!-- document、document.documentElement、document.head 出现 -->
    <html>
      <head></head>
      <body> <!-- document.body出现 -->
        某id的DOM <!-- 某id的DOM出现 -->
      </body>
    </html>
    ```
17. 判断浏览器标签是否在激活状态

    1. `document.hidden`：当前文档是否被隐藏
    2. `document.visibilityState` 表示当前文档的可见状态（`'visible'` 或 `'hidden'`）。
    3. `document`的`visibilitychange`事件：当前文档切换**隐藏/显示**时触发

        >`window` 的 `focus/blur` 事件表示窗口获得或失去焦点。切到并排的另一个窗口时，页面仍可能可见。
    4. `document.hasFocus()`：当前文档是否获得焦点
18. 处理多次引入同个全局对象的冲突

    >参考：[jQuery的防冲突（noConflict）](https://github.com/jquery/jquery/blob/master/src/exports/global.js#L7-L25)。

    1. 先备份全局对象到局部变量；
    2. 再需要时把备份对象赋值回给全局。

    <details>
    <summary>e.g.</summary>

    ```js
    (() => {
      // ①备份原先全局对象到局部变量，用于将来noConflict时覆盖
      var backups = window.myGlobalVariable

      var _myGlobalVariable = {} // 主要功能

      // ②防冲突方法
      // 全局对象回退至上一个版本（若上一个版本未定义，则回退至undefined）
      // 该方法返回当前版本
      _myGlobalVariable.noConflict = function () {
        if (window.myGlobalVariable === _myGlobalVariable) { // 若 全局对象 === 本地变量，则 回退原来的全局对象
          window.myGlobalVariable = backups
        }

        return _myGlobalVariable
      }

      // 定义完对象后写入全局对象
      window.myGlobalVariable = _myGlobalVariable
    })()


    /* 使用测试 */
    // 假设引入2次上面的.js文件（可以是不同版本或相同版本）

    console.log(window.myGlobalVariable)            // 第二次引入的对象

    var a = window.myGlobalVariable.noConflict()
    console.log(a)                                  // 第二次引入的对象
    console.log(window.myGlobalVariable)            // 第一次引入的对象

    var b = window.myGlobalVariable.noConflict()
    console.log(b)                                  // 第一次引入的对象
    console.log(window.myGlobalVariable)            // undefined

    console.log(a)                                  // 第二次引入的对象
    ```
    </details>
19. 对异步加载的功能，可以用`push`的方式处理异步加载问题

    ```html
    <script src="a.js" async></script><!-- 可以在任意地方异步插入 -->

    <script>
    window.a = window.a || []   // 要在插入数据之前执行

    window.a.push({ i: 1 }) // 插入数据1
    window.a.push({ ii: 2 }) // 插入数据2
    </script>
    ```

    ```js
    // a.js
    (() => {
      // 主要功能
      const _a = {
        push (val) {  // 添加要处理的数据：_a.push(数据)
          console.log(val)
        }
      }

      if (window.a instanceof Array) {  // 若是数组，则说明加载.js之前插入了数据，直接处理
        for (let i = 0; i < window.a.length; i++) {
          _a.push(window.a[i])
        }
      }

      // 全局变量赋值
      window.a = _a
    })()
    ```
20. 兼容特殊浏览器、PC与WAP加载不同资源的方案

    1. 不同页面URL入口。
    2. 引入资源前，根据UA判断是否加载特殊资源。

        >1. 引入资源：[同步/异步加载资源](../JS方法积累/实用方法/README.md#原生js动态添加脚本样式)
        >2. UA判断：[判断所在系统](../JS方法积累/实用方法/README.md#原生js判断所在系统)、[判断移动平台](../JS方法积累/实用方法/README.md#原生js判断移动平台)、[判断ie所有版本](../JS方法积累/实用方法/README.md#原生js判断ie所有版本)
    3. 把特殊资源打包进总体代码，再根据UA判断引入。
    4. 服务端根据HTTP请求的UA判断输出不同页面加载不同资源（BFF层）。
21. 前端无法获取~~电脑文件系统中文件的绝对路径~~

    `<input type="file">`只能获得`C:\fakepath\文件名.文件类型`。

    >`<input type="file" accept="image/png" />` 只提示选择 PNG。文件类型可能由扩展名推断，改个后缀就可能选进来，不能据此判断文件内容。
22. `dom1.contains(dom2)`判断dom2是否为dom1的后代节点（若`dom1 === dom2`，则返回`true`）。
23. 分享图最好用没有透明度的图，大部分app会在图片后面加上占位颜色

    同一个APP的Android、iOS效果可能不一致，不同APP实现效果更可能不一致。
24. 获取页面内静态资源数量：

    1. [`performance.getEntriesByType("resource")`](https://developer.mozilla.org/en-US/docs/Web/API/Performance/getEntriesByType)取得性能时间线里现有的 `PerformanceResourceTiming` 记录。还可能包含 Fetch、XHR 等请求，且缓冲区有容量限制

        - 跨源限制和缓存会影响可见字段，不能只凭传输大小判断成败。
    2. `document.querySelectorAll` 查询 `<link>`、`<script>`、`<img>` 等元素，只能统计当前 DOM 里的标签数。

        - 若资源的`load`/`error`事件触发则加载完成/加载失败。

    - DevTools的Network面板
25. GitHub、Google 文档等页面会监听 Command/Ctrl+A，只选正文。

    >可以通过「停用JavaScript」来验证。

---
## 事件相关

>1. 事件：用户或浏览器执行某种动作，如：`click`、`load`。
>2. 事件处理程序（事件处理函数、事件监听器）：当某个事件触发之后响应的函数。
>3. 事件对象：触发DOM事件产生的对象，包含与事件有关的所有信息。

### 事件绑定

><details>
><summary>约定</summary>
>
>1. 以点击事件`click`为例。
>2. `funcAttr`、`func0`、`funcIe`、`func2`为已经定义的方法。
></details>

1. 原生JS

    >参考：[JavaScript 事件绑定机制](http://www.cnblog.me/2016/05/08/javascript-event-binding/)、[理解Javascript中的事件绑定与事件委托](https://segmentfault.com/a/1190000006667581)。

    1. HTML事件处理程序（冒泡）

        `<div onclick="funcAttr()"></div>`（不能同个事件监听多个处理程序）

        <details>
        <summary>移除或修改绑定事件</summary>

        1. 事件处理程序设置为空方法或修改方法：

            `funcAttr = function () {};`、`funcAttr = function () {/* 修改方法 */};`
        2. 移除或修改DOM元素的事件绑定属性：

            `dom.removeAttribute('onclick');`、`dom.setAttribute('onclick', '(function () {/* 修改方法 */} ())');`
        </details>

    >本质上，DOM0级事件处理程序等于HTML事件处理程序。因此可以互相覆盖、移除绑定的事件处理程序。

    2. DOM0级事件处理程序（冒泡）

        `dom.onclick = func0;`（不能同个事件监听多个处理程序）

        <details>
        <summary>移除或修改绑定事件</summary>

        `dom.onclick = null;`、`dom.onclick = function () {/* 修改方法 */};`
        </details>
    3. IE事件处理程序（冒泡）

        `dom.attachEvent('onclick', funcIe);`（旧 IE 可监听多个，不要依赖调用顺序。解绑时要传回同一个函数引用。）

        <details>
        <summary>移除绑定事件</summary>

        `dom.detachEvent('onclick', funcIe);`
        </details>
    4. DOM2级事件处理程序（冒泡、捕获）

        >ie8-不兼容。

        `dom.addEventListener('click', func2, false);`（同一阶段可按注册顺序触发多个监听器，解绑要保留函数引用）

        <details>
        <summary>移除绑定事件</summary>

        `dom.removeEventListener('click', func2, false);`
        </details>

    - [兼容各浏览器的绑定、解绑事件](../JS方法积累/实用方法/README.md#原生js绑定解绑事件)
2. jQuery（冒泡）

    >来自：[jQuery:Events](http://api.jquery.com/category/events/)。

    1. `on`（`one`类似）

        >旧版 jQuery 靠在 DOM 元素上附加数据来管理事件，`<object>`、`<embed>`、`<applet>` 等元素受限。

        <details>
        <summary>移除绑定事件</summary>

        `off`
        </details>
    2. <details>

        <summary>其他</summary>

        1. 一系列`on`的事件绑定快捷方法:

            `click`、`dblclick`、`contextmenu`、`keydown`、`keyup`、`keypress`、`mousedown`、`mouseup`、`mousemove`、`mouseenter`、`mouseleave`、`mouseover`、`mouseout`、`hover`、`blur`、`focus`、`focusin`、`focusout`、`select`、`change`、`submit`、`ready`、`resize`、`scroll`
        2. 由`on`或`off`实现的：（废除或不推荐）

            1. 绑定：~~`bind`~~、~~`live`~~、~~`delegate`~~
            2. 解绑：~~`unbind`~~、~~`die`~~、~~`undelegate`~~
        </details>

- 移除绑定：

    绑定就是把回调加进队列，解绑就是移出。事件触发时按顺序调用队列里的回调。

    1. HTML事件处理程序、DOM0级事件处理程序，用赋值覆盖解绑。
    2. `attachEvent/detachEvent` 要传同一个函数。重写一遍相同代码，得到的也是另一个函数。

        ><details>
        ><summary>ie的<strong>handle</strong>中<code>this</code>指向<code>window</code>的兼容方式</summary>
        >
        >1. 处理**handle**（传入方法不改变）
        >
        >    `var handler = function () { return funcIe.apply(dom, arguments); };`，绑定和解绑都传 `handler`。
        >2. 修改`funcIe`
        >
        >    1. `funcIe.bind(dom)`（需要`bind`的[polyfill](../JS方法积累/废弃代码/README.md#原生jsfunctionprototypebind的polyfill)）。
        >    2. 如果只需要事件目标，可从事件对象里取。发生冒泡时，事件目标和绑定监听器的元素可能不同。
        >
        >        ```js
        >        function funcIe(e) {
        >            e = e || window.event;                 // 事件对象
        >            var _this = e.srcElement || e.target;  // 触发的DOM
        >
        >            /* funcIe代码 */
        >        }
        >        ```
        ></details>
    3. `removeEventListener` 要在同一目标上使用相同的事件类型、回调对象和 `capture` 值。匿名函数也可解绑，保存注册时的函数引用即可。[DOM 规范](https://dom.spec.whatwg.org/#dom-eventtarget-removeeventlistener)
    4. jQuery的`on/off`（以及其他绑定解绑方法）：

        1. 写具体**handle**时解绑具体**handle**。
        2. 不写**handle**时解绑对象下某事件的所有方法。
        3. 还可以对事件添加**namespace**。
        4. 若要移除元素上所有的代理事件，而不移除任何非代理事件，使用特殊值`'**'`。

            e.g. `$dom.off('click', '**');   // 解绑$dom代理到子节点的click事件，但不解绑$dom自己的click事件`
- JS的自定义事件

    1. 原生JS：

        >来自：[MDN：CustomEvent](https://developer.mozilla.org/zh-CN/docs/Web/API/CustomEvent/CustomEvent)。

        ```js
        // 监听自定义事件
        dom.addEventListener('事件名', function (e) { console.log(e.detail); }, false)

        // 创建自定义事件
        var event = new CustomEvent('事件名', { bubbles: true, detail: { id: 1 } }) // bubbles、cancelable、composed 默认为 false

        // 触发
        dom.dispatchEvent(event)
        ```

        ><details>
        ><summary>或<code>Event</code></summary>
        >
        >来自：[MDN：Event](https://developer.mozilla.org/zh-CN/docs/Web/API/Event/Event)。
        >
        >```js
        >// 监听自定义事件
        >dom.addEventListener('事件名', function (e) { console.log(e.type); }, false)
        >
        >// 创建自定义事件
        >var event = new Event('事件名', { bubbles: true }) // 也可以设置 cancelable、composed，没有 CustomEvent 的 detail 参数
        >
        >// 触发
        >dom.dispatchEvent(event)
        >```
        ></details>
    2. `jQuery`：

        ```js
        $('选择器').on('自定义事件', function () {})
        $('选择器').trigger('自定义事件')
        ```

### 事件流（event flow）
1. 类型：

    1. 捕获（capture）：

        从外层向目标元素传递。
    2. 冒泡（bubbling）：

        >事件的 `bubbles` 表示是否冒泡。可查 [DOM-Level-3-Events](https://www.w3.org/TR/DOM-Level-3-Events/) 和 [media相关事件](https://html.spec.whatwg.org/multipage/media.html#mediaevents)。

        从目标元素到外层元素的过程。
2. DOM标准事件流触发顺序：

    ![事件流图](./images/event-flow-1.png)

    1. 先按**捕获**顺序依次执行节点注册**捕获**的事件。
    2. 处于目标

        1. 目标上先调用捕获监听器，再调用非捕获监听器；每组按注册顺序执行。
        2. `stopPropagation()` 阻止继续传播，`stopImmediatePropagation()` 还会阻止后续监听器。要取消默认行为，事件必须可取消，并且在非 `passive` 监听器中调用 `preventDefault()`。
        3. 建议仅在**需要在事件到达目标之前截获它的情况**才设置捕获的事件处理程序。

        >两组监听器在目标上读取的 `event.eventPhase` 都是 `Event.AT_TARGET`。[DOM 规范](https://dom.spec.whatwg.org/#concept-event-dispatch)
    3. 若事件允许冒泡，再从父节点向外依次调用非捕获监听器。

    >旧 IE 的 `attachEvent` 接口仅支持非捕获监听器。

### WAP端相关
1. WAP端点透bug

    >1. 是否有触摸事件取决于设备和浏览器。带触摸屏的电脑也可能触发。
    >2. 触摸事件包括 `touchstart`、`touchmove`、`touchend`、`touchcancel` 等。
    >3. Zepto用`touch`一系列事件封装成`tap`事件。

    1. 点透现象：

        e.g. 用 Zepto 的 `tap` 或原生 `touchstart` 关掉弹层，原位置正好有链接。随后到来的 `click` 落在链接上，页面就跳走了。这叫「点透」。
    2. 原因

        >早期移动浏览器为了分清单击和双击缩放，先等约 300ms，看有没有第二次点击。

        触摸顺序一般是 `touchstart` → `touchmove`（有移动时）→ `touchend` → `click`。Zepto 的 `tap` 在触摸结束后触发，比延迟的 `click` 早。
    3. 解决方法：

        1. 普通按钮和链接优先用 `click`。避免在同一操作上同时处理 `tap`、`touchend` 和 `click`，导致一次触摸处理多次。
        2. 设置 `<meta name="viewport" content="width=device-width, initial-scale=1.0">`。现代移动浏览器在适配屏幕宽度的页面上通常无需等待双击。保留用户缩放能力。
        3. 在需要的控件上用 `touch-action: manipulation` 允许平移和双指缩放，禁用双击缩放。
        4. 旧项目可能使用 [fastclick.js](https://github.com/ftlabs/fastclick) 或[模拟点击事件](../JS方法积累/实用方法/README.md#原生js触摸屏模拟点击事件消除延时300毫秒后才触发click事件使点击事件提前触发)，在 `touchend` 时模拟 `click`，再阻止稍后的真实点击。新项目先确认目标浏览器是否仍有延迟。
2. WAP端使用`:active`

    1. Android系统的浏览器大部分直接使用CSS伪类即可。
    2. 旧版 iOS Safari 的兼容写法是 `document.body.addEventListener('touchstart', function () {}, true);`。
    3. <details>

        <summary><del>JS添加类的方法模拟</del></summary>

        ```html
        <style>
            .d:active,
            .d.active { }
        </style>

        <script type="text/javascript">
            var selector = '.a,.b .c,.d';   /* 选择器字符串 */

            $(document.body).on('touchstart', selector, function () {
                $(this).addClass('active');
            }).on('touchmove touchend touchcancel', selector, function () {
                $(this).removeClass('active');
            });
        </script>
        ```
        </details>

    - 先在目标浏览器测试 `:active`，确认有问题再加兼容处理。
3. WAP端播放

    >大部分`<video>`、`<audio>`同理。

    1. 播放事件

        >参考：[MDN：HTMLMediaElement 事件](https://developer.mozilla.org/zh-CN/docs/Web/API/HTMLMediaElement#events)。

        1. 正在播放

            `timeupdate`事件：当`媒体.currentTime`改变（拉动进度或播放中）。

            >iOS手动设置`currentTime`值之后，当播放时，可能会回溯一段时间开始播放。
            >
            >e.g. `dom.currentTime = 10 // currentTime先被设置为10；若开始播放，则倒退至9.n开始播放`
        2. 开始播放

            1. `play` 事件在 `paused` 从 `true` 变为 `false` 时触发，此时可能还在等数据。
            2. `playing` 事件表示实际开始或恢复播放，包括缓冲结束后继续播放。
        3. 暂停播放

            `pause`事件
        4. 完成一轮播放

            >开启 `loop` 后通常不触发 `ended`，`timeupdate` 也未必碰巧落在 `媒体.duration`。不能靠这两种方式判断循环结束。

            （非`loop`属性模式下的）`ended`事件（伴随`pause`事件）。

        - 判断播放状态用 `playing`、`pause` 等事件。`timeupdate` 也可能因拖动进度条而触发。

        >各机型/浏览器对视频事件、API的处理不同，甚至某些Android机型会要求：只有触发在视频区域内的事件才可执行视频的API。
    2. 自动播放

        1. JS代码模拟

            ```html
            <video id="j-video" src="视频地址" playsinline controls></video>
            <button id="j-play" hidden>点击播放</button>

            <script>
              const video = document.getElementById('j-video')
              const button = document.getElementById('j-play')

              async function playVideo() {
                try {
                  await video.play()
                  button.hidden = true
                } catch (error) {
                  button.hidden = false
                  if (error.name !== 'NotAllowedError') console.error(error)
                }
              }

              button.addEventListener('click', playVideo)
              playVideo()
            </script>
            ```
        2. `autoplay` 属性模式

            >`<video autoplay muted playsinline controls>` 可尝试静音内联播放。浏览器可能阻止自动播放，保留控件方便用户手动播放。
    3. 循环播放

        1. JS代码模拟

            `ended`事件中触发`媒体.play()`。
        2. `loop`属性模式
    4. 内嵌播放

        >因为全屏播放完`<video>`会白屏，故可以在父级添加封面图片背景。

        ```html
        <video id="j-video"
               webkit-playsinline
               playsinline
               x5-video-player-type="h5">
          您的浏览器不支持 video 标签
        </video>

        <script>
          var video = document.getElementById('j-video')

          // QQ浏览器去除 x5-video-player-type 属性
          if (/QQBrowser/.test(window.navigator.userAgent)) {
            video.removeAttribute('x5-video-player-type')
          }
        </script>
        ```
    5. 播放控件（内嵌播放）

        1. `controls`属性模式
        2. <details>

            <summary><del>JS代码模拟</del></summary>

            >兼容性差。

            ```html
            <style>
              .video-wrap {
                position: relative;
                width: 320px;
                height: 500px;
                background: red;
              }
              .video-wrap video {
                max-width: 100%;
                max-height: 100%;
              }
              .icon {
                position: absolute;
                top: 0;
                width: 100%;
                height: 50%;
                background: yellow;
              }
            </style>

            <div id="j-video-wrap" class="video-wrap">
              <video id="j-video"
                     webkit-playsinline
                     playsinline
                     x5-video-player-type="h5"
                     style="width: 1px;height: 1px;">
                您的浏览器不支持 video 标签
              </video>

              <div id="j-start-icon" class="icon">
                封面图（初始点击）
              </div>
              <div id="j-play-icon" class="icon" style="pointer-events: none;display: none;">
                播放按钮
              </div>
            </div>

            <script>
             var video = document.getElementById('j-video')
             var start = document.getElementById('j-start-icon')
             var play = document.getElementById('j-play-icon')

             if (/QQBrowser/.test(window.navigator.userAgent)) { // QQ浏览器去除 x5-video-player-type 属性
               video.removeAttribute('x5-video-player-type')
             }

             function touchstartFunc () {
               start.style.display = 'none'
               video.setAttribute('src', '视频地址')    // 替代preload="none"
               video.removeAttribute('style')
               video.play()

               setTimeout(function () {
                 /* 点击播放 */
                 document.getElementById('j-video-wrap').addEventListener('touchstart', function () {
                   if (video.paused) { // 播放
                     video.play()
                     play.style.display = 'none'
                   } else {  // 暂停
                     video.pause()
                     play.style.display = 'block'
                   }
                 }, false)

                 /* 视频播放结束 */
                 video.addEventListener('ended', function () {
                   // video.play()
                   play.style.display = 'block'
                 }, false)

                 start.removeEventListener('touchstart', touchstartFunc, false)
               }, 0)
             }

             start.addEventListener('touchstart', touchstartFunc, false)
            </script>
            ```
            >[CodePen demo](https://codepen.io/realgeoffrey/pen/mNOavr)
            </details>
    - 播放视频问题：

        1. 无法操作客户端自定义播放控件：

            1. 一般手机有两种播放方式：

                1. 全屏模式
                2. 内联模式（浏览器支持其中一种）：

                    1. `webkit-playsinline playsinline`内联模式。

                        >针对iOS的UC或QQ浏览器，可以添加[iphone-inline-video](https://github.com/bfred-it/iphone-inline-video)。
                    2. `x5-video-player-type="h5"`在底部的全屏内联模式（同层播放）。

                        >[Android的腾讯X5内核WebView](https://x5.tencent.com/tbs/guide/video.html)特有。
            2. 无法操作全屏模式

                1. 无法改变全屏播放方向以及控件内容

                    DOM属性`x5-video-orientation="landscape或portrait"`、`x5-video-player-fullscreen="true"`无法解决。
                2. 有些浏览器在全屏模式中，不触发任何video事件

                    >无法自定义loading。
            3. 关闭`controls`模式，部分浏览器依然出现播放按钮
            4. 无法控制内联模式类型（内联模式/在底部的全屏内联模式）
        2. 部分旧版 Android 浏览器会把视频放在独立图层上，页面元素可能无法覆盖它。
        3. 打开全屏会触发window的`scroll`事件。

            横竖屏切换时，屏幕宽高可能已对调，`getBoundingClientRect` 读到的却还是原位置。
        4. 播放（`.play()`）是异步行为。

---
## DOM操作
>以纵轴、标准模式下的普通块元素为例。横轴见[原生JS宽高](./原生JS宽高.md)。

>[pretext](https://github.com/chenglou/pretext) 不读 DOM 就能估算长文本折行后的尺寸，避免为测量触发重排（Reflow）。

### 获取位置信息
1. DOM节点

    1. 节点高度：

        1. 内容区和内边距，不含边框和占位的水平滚动条。

            `dom.clientHeight`

            >jQuery：`$dom.innerHeight()`
        2. 布局边框盒，包括内边距、边框和占位的水平滚动条。

            `dom.offsetHeight`（忽略 `transform`。需要变换后外接矩形的高度时用 `dom.getBoundingClientRect().height`。）

            >jQuery：`$dom.outerHeight()`

        >`clientHeight` 和 `offsetHeight` 返回整数，jQuery 的 `innerHeight()` 和 `outerHeight()` 可能返回小数。
    2. 节点内容高度：

        `dom.scrollHeight`（元素内容高度的度量，包括由于溢出导致的视图中不可见内容。）
    3. 节点内滚动距离：

        `dom.scrollTop`

        >jQuery：`$dom.scrollTop()`
    4. 节点顶部相对视口顶部距离：

        `dom.getBoundingClientRect().top`

        >jQuery：`$dom.offset().top - $(window).scrollTop()`

    5. 节点顶部相对文档顶部的距离

        `dom.getBoundingClientRect().top + window.scrollY`

        >jQuery：`$dom.offset().top`
2. 文档和视口

    1. 视口高度：

        `document.documentElement.clientHeight` 不含水平滚动条，`window.innerHeight` 包含水平滚动条。

        >jQuery：`$(window).height()`
    2. 文档内容高度：

        `document.scrollingElement.scrollHeight`（标准模式下 `document.scrollingElement` 是 `document.documentElement`。）

        >jQuery：`$(document).height()`
    3. 文档滚动高度：

        `window.scrollY` 或 `document.scrollingElement.scrollTop`

        >jQuery：`$(window).scrollTop()`

>1. 还可以使用[`IntersectionObserver`](../前端内容/标准库文档.md#intersectionobserver)判断节点和视口（或祖先节点）相交程度。
>2. Zepto没有`innerHeight`和`outerHeight`，改为`height`。

### 节点与视口距离关系
1. `getBoundingClientRect`

    ><details>
    ><summary>视口高度</summary>
    >
    >`document.documentElement.clientHeight`
    ></details>

    1. 节点**顶部**在**视口底部**以上

        `dom.getBoundingClientRect().top <= 视口高度`

        >jQuery：`$dom.offset().top <= $(window).scrollTop() + $(window).height()`
    2. 节点**底部**在**视口顶部**以下

        `dom.getBoundingClientRect().bottom >= 0`

        >jQuery：`$dom.offset().top + $dom.outerHeight() >= $(window).scrollTop()`
    3. 节点与视口有面积重叠

        还要检查水平方向，并排除仅边缘相接和尺寸为零的情况。

        <details>
        <summary>e.g.</summary>

        ```js
        function isInViewport(dom) {
          const viewPortHeight = document.documentElement.clientHeight;
          const viewPortWidth = document.documentElement.clientWidth;

          const rect = dom.getBoundingClientRect()
          const { top, bottom, left, right, width, height } = rect;

          // 边界框与视口重叠且面积大于零；没有判断其他元素的遮挡。
          return (
            width > 0 && height > 0 &&
            top < viewPortHeight && bottom > 0 &&
            left < viewPortWidth && right > 0
          );
        }
        ```
        </details>
2. [`IntersectionObserver`](../前端内容/标准库文档.md#intersectionobserver)判断节点和视口（或祖先节点）相交程度。

><details>
><summary>某dom跟随屏幕滚动而相对静止</summary>
>
>1. 判断：要处理的节点顶部相对视口顶部距离（`dom.getBoundingClientRect().top`）。
>
>    1. 若≤0，则处理dom（具体实现：[节点跟随屏幕滚动而相对静止](../JS方法积累/实用方法/README.md#jquery节点跟随屏幕滚动而相对静止)）。
>    2. 若>0，则恢复dom的文档流。
>2. 从文档顶部到要处理的位置用`<div>`包裹，对这个额外包裹的`<div>`进行`IntersectionObserver`处理。
>
>    1. 若消失，则处理dom。
>    1. 若展示，则恢复dom的文档流。
></details>

### 节点是否在首屏
1. 距离文档顶部、左边距离

    ```js
    // 沿 offsetParent 累加布局位置。假设没有嵌套滚动、变换或特殊定位
    function getToTop(dom) {
      let realTop = dom.offsetTop;
      let realLeft = dom.offsetLeft;
      let parent = dom.offsetParent;
      while (parent !== null) {
        realTop += parent.offsetTop + parent.clientTop;
        realLeft += parent.offsetLeft + parent.clientLeft;
        parent = parent.offsetParent;
      }

      const domHeight = dom.offsetHeight;
      const domWidth = dom.offsetWidth;

      return {
        top: realTop,
        bottom: realTop + domHeight,
        left: realLeft,
        right: realLeft + domWidth,
      };
    }
    ```

    <details>
    <summary><code>getBoundingClientRect</code>实现</summary>

    >`getBoundingClientRect()` 反映当前布局和 CSS 变换；嵌套滚动、定位和变换都可能使它与累加 `offsetTop` 的结果不同。

    ```js
    // 获取距离顶部距离（对fixed处理：加上浏览器滚动距离，就好像fixed内容跟随视口滚动、与视口距离相对不变化）
    function getToTop(dom) {
      const scrollTop = window.scrollY;
      const scrollLeft = window.scrollX;

      const rect = dom.getBoundingClientRect();
      const { top, bottom, left, right } = rect;

      return {
        top: scrollTop + top,
        bottom: scrollTop + bottom,
        left: scrollLeft + left,
        right: scrollLeft + right,
      };
    }
    ```
    </details>
2. DOM 节点是否在首屏内

    以下按当前布局推算页面未滚动时的情况。遇到固定定位、懒加载导致的布局变化等，最好在首屏实际展示时记录位置。

    ```js
    function isFirstScreen(dom) {
      const viewPortHeight = document.documentElement.clientHeight;
      const viewPortWidth = document.documentElement.clientWidth;

      const { top, bottom, left, right } = getToTop(dom);

      // 按文档坐标与初始视口比较，排除零面积的边界框。
      return (
        bottom > top && right > left &&
        top < viewPortHeight &&
        bottom > 0 &&
        left < viewPortWidth &&
        right > 0
      );
    }
    ```

### 判断滚动定位
>也可以在首尾各放一个标记节点，看它是否进入容器可视区。

1. DOM节点

    1. 内容滚动到底部：

        `dom.scrollHeight - dom.clientHeight - dom.scrollTop <= 1`（普通自上而下的滚动容器；预留 1 CSS 像素容差以处理小数滚动量。）
    2. 内容滚动到顶部：

        `dom.scrollTop === 0`
2. 文档

    ><details>
    ><summary>视口高度、文档滚动高度、文档内容高度</summary>
    >
    >1. 视口高度:
    >
    >    `document.documentElement.clientHeight`
    >2. 文档滚动高度：
    >
    >    `window.scrollY`
    >3. 文档内容高度：
    >
    >    `document.scrollingElement.scrollHeight`
    ></details>

    1. 滚动到底部：

        `文档内容高度 - 视口高度 - 文档滚动高度 <= 1`（同样预留 1 CSS 像素容差）
    2. 滚动到顶部：

        `文档滚动高度 === 0`

### 进行文档滚动
1. 支持动画过渡效果（smooth）：

    1. 滚动到使DOM进入视口：[`dom.scrollIntoView()`](https://developer.mozilla.org/zh-CN/docs/Web/API/Element/scrollIntoView)
    2. `dom或window.scroll/scrollTo(横轴坐标, 纵轴坐标)` 或 `dom或window.scroll/scrollTo({ left: 横轴坐标, top: 纵轴坐标, behavior: 'smooth'或'auto' })`

        >`dom或window.scrollBy(相对横轴坐标, 相对纵轴坐标)` 或 `dom或window.scrollBy({ left: 相对横轴坐标, top: 相对纵轴坐标, behavior: 'smooth'或'auto' })`
2. 其他滚动写法

    1. `window.location.hash = '#锚点'`
    2. `dom.scrollTop = 纵轴坐标`

        >`dom.scrollLeft = 横轴坐标`

        - 整个文档滚动：

            `document.scrollingElement.scrollTop = 纵轴坐标`

            >`document.scrollingElement.scrollLeft = 横轴坐标`

- `behavior: 'auto'` 取决于滚动容器的 `scroll-behavior` 样式。明确指定 `'smooth'` 请求平滑滚动，指定 `'instant'` 立即定位。页面视口的 `scroll-behavior` 写在根元素上，浏览器可以忽略此样式。

### DOM相对位置
1. DOM点击事件的定位（原生JS）

    1. PC端`MouseEvent`

        `e.`（`e`为传入事件处理程序的第一个参数）或`window.event.`：

        1. `pageX/Y`（ie8-不支持）

            距离文档的左边缘/上边缘。
        2. `clientX/Y`

            距离浏览器窗口。
        3. `screenX/Y`

            距离屏幕。
        4. `offsetX/Y`

            距离目标元素自身填充边界。
        5. `movementX/Y`

            当前 `mousemove` 相对上一次 `mousemove` 的位移。各浏览器的单位可能不同，也可以用两次 `clientX/Y` 相减。
        6. `x/y`

            等价于：`clientX/Y`。
    2. WAP端`TouchEvent`

        `e.touches[0]` 取仍在屏幕上的触点。`touchend` 时最后一根手指已经抬起，`touches` 可能为空，改从 `e.changedTouches` 取本次离开的触点。以下属性都在触点对象上。

        1. `pageX/Y`
        2. `clientX/Y`
        3. `screenX/Y`
2. <details>

    <summary>相对偏移（jQuery）</summary>

    1. `$dom.offset()`

        返回：相对于文档的距离（可以设置）。
    2. `$dom.position()`

        返回元素外边距盒相对 `offsetParent` 内边距盒的位置。
    3. `$dom.offsetParent()`

        返回：相对于**距离该元素最近（就近原则）的且被定位过的祖先元素**的jQuery对象。
    4. `$dom.scrollLeft/Top()`

        返回：当前滚动条的位置（可以设置）。
    </details>

### DOM修改
1. 用 HTML 或文本覆盖：

    `innerHTML` 解析 HTML 并替换子节点，`outerHTML` 替换元素自身。写入纯文本用 `textContent`；`innerText` 的读写还涉及渲染文本和换行规则。
2. 用新的DOM插入或覆盖旧的DOM：

    >若要被添加的DOM（newDom）已存在于页面上，则会移动该DOM到目标容器元素下。

    1. 插入：

        `parentNode.append/prepend/appendChild(newDom)`、`parentNode.insertBefore(newDom, oldDom)`、`oldDom.before(newDom)`
    2. 替换：

        `oldDom.replaceWith(newDom)`、`parentNode.replaceChild(newDom, oldDom)`
3. 删除DOM：

    `parentNode.removeChild(oldDom)`、`oldDom.remove()`
4. 创建DOM：

    `document.createElement(标签名)`

### `Node`与`Element`

- Node根据`nodeType`属性区分节点类型：

    1. `1 === Node.ELEMENT_NODE`

        `Element`

        >`Element`继承了`Node`。
    2. `3 === Node.TEXT_NODE`

        文本节点。属性是 `Attr` 节点（`nodeType === 2`）。
    3. `7 === Node.PROCESSING_INSTRUCTION_NODE`
    4. `8 === Node.COMMENT_NODE`

        注释
    5. `9 === Node.DOCUMENT_NODE`

        `document`
    6. `10 === Node.DOCUMENT_TYPE_NODE`

        文档类型节点，如：`<!DOCTYPE html>`
    7. `11 === Node.DOCUMENT_FRAGMENT_NODE`

        `DocumentFragment`
- [判断是否为`Node`、是否为`Element`](../JS方法积累/实用方法/README.md#原生js判断是否为node是否为element)

### `attribute`与`property`
1. 先分清操作的是标签还是对象。

    1. `attributes` 写在 HTML 标签上，检查元素时能看到。

        >1. `.attributes`展示此DOM对象的所有`attribute`
        >2. `.getAttribute/setAttribute/removeAttribute/hasAttribute/toggleAttribute`操作`attribute`
    2. `properties`：DOM对象的属性。

    >前进、后退时，浏览器可能通过往返缓存恢复整个页面，也可能重新加载并恢复部分表单值、滚动位置。任意自定义 DOM 属性没有跨加载的持久化保证。
2. 很多[标准属性](https://developer.mozilla.org/zh-CN/docs/Web/HTML/Attributes)都映射到 DOM 对象的 `properties`，名字和值未必一样。

    1. 某些`property`值等于`attribute`值，修改其中之一另一个也随之改变：

        1. 有几个`property`是直接反映`attribute`，如：`rel`、`id`
        2. 异名映射，如 `htmlFor` 对 `for`，`className` 对 `class`，`dataset` 对 `data-*`。
    2. 很多`property`所映射的`attribute`是带有**限制**或**变动**

        1. `type`的值被限制在已知值（即`<input>`的合法类型，如：`text`、`checkbox`等）。
        2. `getAttribute('href')` 保留标签上的写法，`a.href` 给出完整 URL。`src` 同理。
        3. 复选框的 `checked` 属性对应 `defaultChecked`。`input.checked` 是当前状态，点一下就可能与默认值不同。
        4. 布尔属性按是否存在判断。`disabled="false"` 仍然禁用控件；设置 `input.disabled = false` 会移除该属性。

- 判断一个标签的动态属性（DOM对象的`property`）

    >以下以复选框为例。

    ```html
    <input type="checkbox" checked="checked" id="j-input">

    <script>
      var $dom = $('#j-input');
      var dom = $dom.get(0);

      // ①
      // 两种方式都访问 DOM 对象的 checked 属性
      // 获取：真实效果的值
      // 设置：可以改变页面上显示效果、不会改变HTML上属性的值
      dom.checked; // 设置 dom.checked = true/false
      $dom.prop('checked'); // 设置 $dom.prop('checked', true/false);

      // ②
      // 获取：HTML上属性的值
      // 设置：改变默认选中状态。用户操作或给 dom.checked 赋值后，当前状态可能与默认状态不同
      $dom.attr('checked'); // 设置用 $dom.attr('checked', 'checked')，移除用 $dom.removeAttr('checked')

      // ③
      // 获取：HTML上属性的值
      // 布尔属性只看是否存在，setAttribute('checked', false) 仍会写入属性
      dom.getAttribute('checked'); // 移除用 dom.removeAttribute('checked')
    </script>
    ```

    - 若要判断、获取或设置，建议仅使用：

        1. 判断、获取：`dom.checked`，设置：`dom.checked = true/false`。
        2. 判断、获取：`$dom.prop('checked')`，设置：`$dom.prop('checked', true/false)`。
        3. 判断、获取：`$dom.is(':checked')`。

><details>
><summary>约定</summary>
>
>1. `dom`为JS对象，`$dom`为jQuery（或Zepto）对象。
>2. 大部分情况下，jQuery内容适用于Zepto。
></details>

### jQuery相关
1. 当变量是jQuery对象时，可用`$`作为开头命名，利于与普通变量区分

    ```js
    // e.g.
    var num = 1;
    var dom = $('div').get(0);
    var $dom = $('div');
    ```
2. 选择器
    1. `$('子', '父')` 与 `$('父').find('子')` 都在匹配的父元素中查找后代。两次查询分别返回 jQuery 对象，不能用 `===` 对比匹配结果。
    2. `$('父 子')` 也能用后代选择器表达这层关系。
3. 判断选择器选择到空内容

    jQuery 选择器返回类数组的 jQuery 对象；即使没有匹配项，对象本身也是真值。可检查长度或第一项：

    1. `if($(...).length > 0) {}    // 若无则为0`
    2. `if($(...)[0]) {}    // 若无则为undefined`
4. `on`绑定效率（事件代理、事件委托）

    >1. 事件代理：把原本需要绑定的事件委托给祖先元素，让祖先元素担当事件监听的职务。
    >
    >    1. 原理：DOM元素的事件冒泡。
    >    2. 好处：提高性能，避免~~批量绑定~~。
    >2. 委托要求事件能传播到监听目标。原生 `paste` 和表单 `reset` 都会冒泡。

    >e.g. `$(eventHandler).on(event, selector, func);`

    1. **绑定时看父节点**。`on` 只给当时选中的 `eventHandler` 绑定事件。后来改它的类名不影响绑定，新加的同类父节点也不会自动绑定。
    2. **冒泡时看子节点**。jQuery 从 `target` 往绑定节点找，途中匹配 `selector` 的就执行 `func`。新加的子节点也能匹配。
    3. 尽量绑在近一点的稳定父节点上。绑到 `$(document)` 路径长，每次要检查更多节点。
5. 旧项目会在主脚本加载失败时用 `document.write` 引入备用地址。此写法依赖 HTML 仍在解析，页面加载完后调用可能清空页面。新代码可监听脚本的 `error` 事件再动态插入备用脚本。

    ```html
    <script>
        window.jQuery || document.write('<script src="其他文件地址"><\/script>');
    </script>
    ```
6. `$dom.focus()`

    1. 直接调用，光标停留在文本开头或上一次光标停留的地方（Windows和macOS或不同浏览器效果不同）。
    2. 文本输入框聚焦后，可用 `dom.setSelectionRange(dom.value.length, dom.value.length)` 把光标移到末尾。

    [CodePen demo](https://codepen.io/realgeoffrey/pen/pMNqqV)
7. `$dom.data()` 从 HTML 的 `data-*` 读值并缓存。之后改 HTML 不会同步更新缓存，用 `.data()` 写缓存也不改 HTML。

    `$dom.removeData('key')` 只删缓存。再次调用 `$dom.data('key')` 会尝试读取 HTML 上的 `data-key`，不带参数的 `$dom.data()` 则不会重新扫描所有 `data-*`。

    >因为`<object>`、`<embed>`、`<applet>`不能绑定数据，所以它们不能使用`.data()`。
8. jQuery操作CSS样式：

    1. 给 `.css()` 传数字时，jQuery 4.0 起只为部分长度属性自动补 `px`。需要单位时直接写全，如 `.css('width', '20px')`，也可写 `.css('width', '+=10px')`。

        >旧版用 `jQuery.cssNumber` 标记不自动补 `px` 的属性，这个接口在 jQuery 4.0 已移除。
    2. 读取样式时注意返回值类型。

        >1. `.height/innerHeight/outerHeight()`返回`数字`。
        >2. `.css('height')`返回带`px`的`字符串`。
9. `$.proxy()`和原生JS的`Function.prototype.bind`类似，返回一个确定了`this`（和参数）的新方法

    >新方法的参数填补在原函数去除已设置参数的后面（与`Function.prototype.bind`一致）。

    - 额外的，jQuery确保即使绑定的函数经过`$.proxy()`处理，依然可以用原先的函数来正确地取消绑定

        <details>
        <summary>e.g.</summary>

        ```js
        var obj = {
          test: function () {
            console.log(this);
            $('#test').off('click', obj.test);  // 可以解绑$.proxy(obj, 'test')
          }
        };

        $('#test').on('click', $.proxy(obj, 'test'));
        ```
        </details>
