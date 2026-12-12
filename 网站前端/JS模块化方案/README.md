# JS模块化方案

## 目录
1. [CommonJS规范](#commonjs规范)
1. [ES6 Module](#es6-module)
1. [CommonJS与ES6 Module对比](#commonjs与es6-module对比)
1. [JS模块规范](#js模块规范)

---
### CommonJS规范
>参考：[阮一峰：require() 源码解读](http://www.ruanyifeng.com/blog/2015/05/require.html)、[Node.js：Modules (CommonJS)](https://nodejs.org/api/modules.html)、[阮一峰：JavaScript 模块的循环加载](http://www.ruanyifeng.com/blog/2015/11/circular-dependency.html)。

一个模块就是一个Node.js文件。

>`node 文件名` 启动的入口是主模块，负责调度其他模块。按包加载时还可能用到 `package.json` 的 `main`。

- 概述（可对比ES6 Module）

    1. 执行到 `require` 才同步加载，后面的代码得等它返回。可以写在 `if` 里，运行时再决定要不要加载。
    2. 各模块有自己的作用域。用 `module.exports` 对外提供值，不必往 `window` 挂属性。
    3. 模块的加载逻辑：

        1. 模块包装函数提供 `exports`、`require`、`module`、`__filename`、`__dirname` 这几个局部变量。
        2. 以 a 加载 b 为例。

            1. 首次加载先缓存模块对象，再执行源码。

                `{ id: '...', exports: {...}, loaded: true/false, ... }`
            2. a 执行到 `require(b)` 就先跑 b。b 跑完，再接着跑 a。
            3. 下次直接读缓存。执行抛错会清掉该模块的缓存，下次重新加载。
            4. 「循环加载」（circular dependency）：

                b 又加载 a 时，a 还没跑完。b 只能拿到 a 此时已导出的内容。

                <details>
                <summary>e.g.</summary>

                ```js
                // 按①②③④⑤⑥的顺序执行


                // 入口
                ... // ①
                require('a模块'); // ②③④⑤执行后，②⑤导出a模块的内容2
                ... // ⑥


                // a模块
                ... // ②
                require('b模块'); // ③④执行后，③④导出b模块的内容
                ... // ⑤


                // b模块
                ... // ③
                require('a模块'); // ②导出a模块的内容1（因为a模块已经被引用过，所以直接使用a已经导出的内容，而不继续执行a的剩余代码）
                ... // ④
                ```
                </details>
        3. 没手动导出时，模块正常执行一次，`require` 返回默认的 `{}`。
    4. `require(a)` 拿到的是当时的 `module.exports`，遵循 JS 的[值传递](../JS学习笔记/README.md#内存机制)。用 `const` 或 `let` 接收即可（也可以用 `var`）。

        - 导出对象时，各模块拿到同一个对象。改属性，大家都看得到。
        - 模块内给局部变量重新赋值，不会改掉之前导出的值。换掉整个 `module.exports`，先前的调用者也还拿着旧值，之后 `require` 才拿到新值。

        ><details>
        ><summary>e.g.</summary>
        >
        >```js
        >// index1.js
        >let a = 1;
        >let b = {
        >  value: 1,
        >};
        >function add() {
        >  a++;
        >  b.value++;
        >}
        >// 导出的是module.exports
        >// `module.exports = xx`或`module.exports.a = xx`都是值传递
        >module.exports = { // 值传递：对象内存地址
        >  a,   // 值传递：1
        >  b,   // 值传递：b的内存地址
        >  add  // 值传递：add的内存地址
        >};
        >
        >
        >// index2.js
        >const obj = require("./index1");
        >
        >console.log(obj.a, obj.b); // => 1 { value: 1 }
        >obj.add();
        >console.log(obj.a, obj.b); // => 1 { value: 2 }
        >obj.a++;
        >obj.b.value++;
        >console.log(obj.a, obj.b); // => 2 { value: 3 }
        >```
        ></details>
    5. CommonJS 每个模块只导出一个值。想同时导出多个方法，可以把它们放在同一个对象上。
    6. 顶层 `this` 指向初始的 `module.exports`，重新赋值也不跟着变。
    7. Node.js 20.19 和 22.12 起，各版本线默认允许 `require()` 加载同步 ES 模块。依赖链有顶层 `await`，改用 `import()`。两种模块在初始化时互相加载，形成即时循环会报 `ERR_REQUIRE_CYCLE_MODULE`。可把环里的 `require()` 推迟到初始化后。[Node.js 模块加载](https://nodejs.org/api/modules.html#loading-ecmascript-modules-using-require) · [循环加载错误](https://nodejs.org/api/errors.html#err_require_cycle_module)
1. `module.exports`

    模块提供使用的`exports`值。

    - 允许用两种方式为导出赋值：

        1. `module.exports = 值`
        2. `module.exports.属性 = 值`

        >最初 `exports === module.exports`。`exports.a = 1` 改的是同一个对象。给任一变量另赋新对象，两者就分开了。最终导出的始终是 `module.exports`。
        >
        >    ```js
        >    // e.g.
        >    console.log(module.exports, exports, module.exports=== exports)   // => {} {} true
        >    exports = {}    // 或 module.exports = {}
        >    console.log(module.exports, exports, module.exports === exports)  // => {} {} false
        >    ```
        >-  原理：Node.js在运行时为每个模块创建一个包装函数（自执行匿名函数，作用域隔离）：
        >
        >    ```js
        >    // 参数会设置好引用关系，如：exports = module.exports
        >
        >    (function(exports, require, module, __filename, __dirname) {   // 因此模块内可以直接使用这5个变量
        >      // 模块逻辑...
        >    })(相关参数)
        >
        >    // 最后模块导出：return module.exports
        >    ```
2. `require(X)`

    加载模块。读取并执行一个JS文件（`.js`后缀可以省略），返回该模块的`module.exports`值（没有导出内容则为`{}`）。

    >1. 被引入的内容就可以被各种解构。
    >2. 文件名大小写要对。开发机可能不区分大小写，上线后就找不到文件。

    - <details>

        <summary>查找逻辑</summary>

        ![Node.js的require流程图](./images/nodejs-require-1.jpg)

        >官方解析：[Modules: All together](https://nodejs.org/api/modules.html#all-together)。

        1. 若 X 以 `/`（绝对路径） 或 `./`、`../`（相对路径） 开头，则

            1. 根据 X 所在的父模块，确定 X 的绝对路径；
            2. 先当**文件**找，命中就停。

                `X` -> `X.js` -> `X.json` -> `X.node`
            3. 没找到再当**目录**找，命中就停。

                `X/package.json的main字段` -> `X/index.js` -> `X/index.json` -> `X/index.node`
        2. 若 X 是核心模块（内置模块），则返回该模块，不再继续执行。

            >e.g. `require('http')`、`require('node:http')`

            Node.js ≥ v16.0.0 可加 `node:` 前缀加载核心模块，绕过 `require` 缓存。无需前缀的核心模块见 `require('node:module').builtinModules`。
        3. 若 X 不带路径且不是核心模块，则

            >当作安装在本地的模块。

            从调用模块所在目录往上找 `node_modules/X`。每层都先按文件、再按目录尝试，找到就停，最远到根目录。

            ><details>
            ><summary>e.g.</summary>
            >
            >1. 在`/home/xx/projects/foo.js`执行`require('bar')`：
            >
            >    1. 属于不带路径且不是核心模块，当作安装在本地的模块进行搜索；
            >    2. 依次搜索每一个目录，直到系统根目录：
            >
            >        ```text
            >        /home/xx/projects/node_modules/
            >        /home/xx/node_modules/
            >        /home/node_modules/
            >        /node_modules/
            >        ```
            >
            >        1. 搜索时，先将`bar`当作文件名，依次在`某某/node_modules/`尝试加载下面文件：
            >
            >            `bar`、`bar.js`、`bar.json`、`bar.node`
            >        2. 若都不成功，则说明`bar`可能是目录名，依次在`某某/node_modules/`尝试加载下面文件：
            >
            >            ```text
            >            bar/package.json（main字段）
            >            bar/index.js
            >            bar/index.json
            >            bar/index.node
            >            ```
            >    3. 都找不到则抛出`Error: Cannot find module 'bar'`。
            >2. `require('foo/bar')`与上面的查找类似，但是会认为`foo`是目录，`bar`是文件或目录
            >
            >    1. `./node_modules/foo/`
            >    2. `../node_modules/foo/`
            >    3. `../../node_modules/foo/`
            >    4. 直到系统根目录
            ></details>
        4. 抛出`Error: Cannot find module 'X'`。
        </details>

    - <details>

        <summary><code>require</code>实现逻辑模拟</summary>

        示例只处理路径形式的 CommonJS `.js` 和 `.json` 文件，可省略后缀。相对路径以调用 `require()` 的文件所在目录为基准。加载前写入缓存，让循环依赖能读到当时已导出的内容。[Node.js 模块文档](https://nodejs.org/api/modules.html#cycles)

        ```js
        // 执行`myRequire(filename)`逻辑：
        // 1. 将路径解析为绝对路径。若命中缓存，直接返回缓存中的 module.exports。
        // 2. 创建模块并放入缓存。按后缀加载：.js 用包装函数执行，.json 用 JSON.parse 解析。
        // 3. 加载成功则返回 module.exports，失败则移除此模块的缓存项并抛出原错误。

        const path = require("node:path");
        const fs = require("node:fs");
        const vm = require("node:vm");

        // 创建模块
        function Module(id) {
          this.id = id; // id：最终路径
          this.exports = {}; // exports：模块执行后的`module.exports`
        }

        // 返回查找到的最终文件路径
        function resolveFileName(filename, dirname) {
          const r = path.resolve(dirname, filename);
          // 文件路径是否存在，如果不存在，尝试添加 .js、.json 等后缀
          const isExists = fs.existsSync(r);
          if (isExists) {
            return r;
          } else {
            const keys = Object.keys(Module._extensions);
            for (let i = 0; i < keys.length; i++) {
              const ext = keys[i];
              const tryFileName = r + ext;
              if (fs.existsSync(tryFileName)) {
                return tryFileName;
              }
            }
            throw new Error("module not found!");
          }
        }

        // 执行模块
        function tryModuleLoad(module) {
          // 获取文件的后缀名
          const extname = path.extname(module.id);
          Module._extensions[extname](module); // 不同后缀执行不同的加载逻辑
        }

        // Node.js在运行时为每个模块创建一个包装函数（自执行匿名函数，作用域隔离）
        const wrapper = [
          "(function(exports, require, module, __filename, __dirname) {",
          "\n})",
        ];
        Module._extensions = {
          ".js"(module) {
            const scripts = fs.readFileSync(module.id, "utf8"); // 模块代码字符串
            const fnStr = wrapper[0] + scripts + wrapper[1];
            const fn = vm.runInThisContext(fnStr);
            const exports = module.exports; // exports 和 module.exports
            const dirname = path.dirname(module.id);
            const localRequire = (filename) => myRequire(filename, dirname);
            fn.call(
              exports, // this
              exports, localRequire, module, module.id, dirname,
            );
          },
          ".json"(module) {
            const scripts = fs.readFileSync(module.id, "utf8");
            module.exports = JSON.parse(scripts);
          },
        };
        Module._cache = {};

        function myRequire(filename, dirname = __dirname) {
          const id = resolveFileName(filename, dirname);
          const cacheModule = Module._cache[id];
          if (cacheModule) {
            return cacheModule.exports;
          }
          const module = new Module(id);
          Module._cache[id] = module;
          try {
            tryModuleLoad(module);
          } catch (err) {
            delete Module._cache[id];
            throw err;
          }

          return module.exports;
        }


        /* 使用测试
         * 在本脚本旁创建 nested/main.js，内容为 module.exports = require("./data");
         * 在同一子目录创建 nested/data.json，内容为 {"value":42}
         */
        const result = myRequire("./nested/main");
        console.log(result, result === myRequire("./nested/main")); // { value: 42 } true
        ```
        </details>

3. `module`

    - 当前模块对象。拥有以下属性：

        1. `module.id`：模块的识别符，通常是带有绝对路径的模块文件名。
        2. `module.filename`：模块的文件名，带有绝对路径。
        3. `module.loaded`：返回一个布尔值，表示模块是否已经完成加载。
        4. `module.parent`：返回一个对象，表示调用该模块的模块。
        5. `module.children`：返回一个数组，表示该模块要用到的其他模块。
        6. `module.exports`：表示模块对外输出的值。
        7. `module.paths`：返回一个数组，模块文件默认搜索目录（`某某/node_modules/`）。

    >所有模块都是Node.js内部`Module`构建函数的实例。

### ES6 Module
>参考：[阮一峰：Module 的语法](http://es6.ruanyifeng.com/#docs/module)、[阮一峰：Module 的加载实现](http://es6.ruanyifeng.com/#docs/module-loader)。

模块可以来自独立文件，也可以写在浏览器的 `<script type="module">` 中。

>Node.js 将 `.mjs` 识别为 ES 模块。浏览器通过模块脚本或模块导入来加载它们，响应需使用 JavaScript MIME 类型。

- 概述（可对比CommonJS）

    1. 预编译阶段进行模块加载（静态分析）：确定模块的依赖关系、输入和输出的变量。

        静态 `import` 和 `export` 只能写在模块顶层，写进 `if` 等语句块会报错。

        ><details>
        ><summary>预编译阶段无法解析<del>块级作用域</del>、<del>表达式</del>、<del>变量</del></summary>
        >
        >```js
        >// 报错（块级作用域）
        >if (x === 1) {
        >  import { foo } from 'module1';
        >} else {
        >  import { foo } from 'module2';
        >}
        >
        >// 报错（表达式）
        >import { 'f' + 'oo' } from 'my_module';
        >
        >// 报错（变量）
        >let module = 'my_module';
        >import { foo } from module;
        >```
        ></details>

        - **动态引入**可以在非模块顶层进行`import()`（返回Promise实例）
    2. 有自己单独作用域，不污染全局作用域，必须`export`才能输出给其他模块。在[严格模式](../前端内容/标准库文档.md#严格模式)下运行。

        >不推荐`window.属性`。
    3. 模块的加载逻辑：

        1. 静态导入先链接，再执行。没有循环和顶层 `await` 时，按源码里的导入顺序深度优先查找，先跑依赖，再跑引用它的模块。执行到 `import` 那一行时，依赖已经跑过了。
        2. 一个模块仅能执行一次，无论被多少模块引入。模块引用只是获得其他模块的引用地址。
        3. 「循环加载」（circular dependency）：

            1. 「循环加载」时忽略之前已经被依赖过的模块，最后加载最先出现的「循环加载」的模块。

                ><details>
                ><summary>e.g. 依赖顺序 <code>入口 → a → b → a</code>，同步执行顺序 <code>b → a → 入口</code>。</summary>
                >
                >e.g.
                >```js
                >// 按①②③④⑤⑥的顺序执行
                >
                >
                >// 入口
                >... // ⑤
                >import 'a模块'; // ①②③④执行后，③④导出的内容
                >... // ⑥
                >
                >
                >// a模块
                >... // ③
                >import 'b模块'; // ①②执行后，①②导出的内容
                >... // ④
                >
                >
                >// b模块
                >... // ①
                >import 'a模块'; // a模块尚未执行，导出绑定已建立
                >... // ②
                >```
                ></details>
            2. 循环依赖中，导入绑定已建立，读取时的结果取决于对应导出的初始化状态。

                1. 若`import`module实例，则module实例被声明。
                2. 若`import`内容为`var`，则初始化为 `undefined`，执行赋值语句后才有新值。
                3. 若`import`内容为`let/const`，则绑定在声明执行前处于暂时性死区，读取会抛出 `ReferenceError`。
                4. `function` 声明已初始化，即使模块主体还没执行也能调用。

                    <details>
                    <summary>e.g.</summary>

                    ```js
                    // a.mjs
                    import { bar } from './b.mjs'  // ①
                    console.log('a.mjs')
                    console.log(bar())
                    function foo1 () { return 'foo1' }  // 方法在执行①前就提升，从而有定义
                    var foo2 = () => 'foo2' // 不会提升
                    export { foo1, foo2 }


                    // b.mjs
                    import { foo1, foo2 } from './a.mjs'
                    console.log('b.mjs')
                    console.log(foo1())
                    try {console.log(foo2())} catch (e) {console.log(e)}
                    function bar () { return 'bar' }
                    export { bar }


                    // $ node a.mjs
                    b.mjs
                    foo1
                    TypeError: foo2 is not a function
                    a.mjs
                    bar
                    ```
                    </details>
                >1. 循环中任何模块都有可能在另一个模块完成初始化前读取其导出。
                >2. JS不关心是否发生了「循环加载」，只生成一个指向被加载模块的引用，引用那个被导出的变量。
        4. 模块内可以在静态 `import` 声明之前使用导入绑定，读取时仍受初始化顺序约束。
    4. `import`内容与原模块导出的变量是**动态绑定**

        1. `import`导入的内容不能赋值（类似于`const`）。
        2. 导入/导出的内容 的属性可以被任何模块（自己或其他模块）修改。
        3. 命名导入绑定到导出模块的变量。导出方给变量重新赋值后，导入方再次读取时会看到新值。

            >`import { a } from '模块'` 读到的是导出方此刻的 `a`。导入方不能重新给 `a` 赋值，但如果它是可变对象，就能改里面的属性。
        4. 导出变量后再给它赋值，导入方能看到新值吗？

            `export default obj` 导出当时的值。`export { obj as default }` 导出变量绑定，之后给 `obj` 重新赋值也能看到。

        ><details>
        ><summary>e.g.</summary>
        >
        >```js
        >// index.mjs
        >let a = 1;
        >let b = {
        >  value: 1,
        >};
        >let c = 1;
        >function add() {
        >  a++;
        >  b.value++;
        >  c++;
        >}
        >const obj = { // 值引用
        >  a,   // 值引用
        >  b,   // 值引用
        >  add  // 值引用
        >};
        >export default obj;    // 导出对象
        >export { c };          // 导出对象
        >
        >
        >// index2.mjs
        >import obj, { c } from "./index.mjs";
        >
        >console.log(obj.a, obj.b, c); // => 1 { value: 1 } 1
        >obj.add();
        >console.log(obj.a, obj.b, c); // => 1 { value: 2 } 2
        >obj.a++;
        >obj.b.value++;
        >// c++; // 不能修改import的变量
        >console.log(obj.a, obj.b, c); // => 2 { value: 3 } 2
        >```
        ></details>
    5. ES6 Module是一个多对象输出、多对象加载的模型：

        1. 输出任何模块内部的引用

            `export { A, B }`、`export { A as a, B }`、`export default A`、`export const A = { }`
        2. 加载模块中输出的任意引用

            `import A from ''`、`import * as A from ''`、`import { A, B } from ''`、`import { A as a, B } from ''`
    6. `this`指向`undefined`
    7. Node.js 的 ES 模块可以导入 CommonJS 模块。

        1. 支持：`import 外号变量 from '模块'`（等价支持`import {default as 外号变量} from '模块'`）、`import * as Module实例 from '模块'`、`import '模块'`
        2. Node.js 可通过静态分析识别部分具名导出。需要可靠读取 CommonJS 导出内容时，使用默认导入取得 `module.exports`。[Node.js 模块互操作说明](https://nodejs.org/api/esm.html#interoperability-with-commonjs)

    >浏览器使用 CORS 获取跨源模块。资源服务器返回允许当前源的 CORS 响应头时，`import` 和 `<script type="module">` 都可以加载该模块。

1. `export`

    模块可以导出多个内容，导出变量名不能重复（因此`default`只能导出一次）。

    >`default`可以当作导出的默认变量。

    1. `export 声明语句`
    2. `export {变量[, 变量]}`
    3. `export {变量 as 外号变量[, 变量 as 外号变量]}`

        >避免重命名；可以同一个变量使用多个外号变量。
    4. `export { A, B } from '模块'`、`export { A as a } from '模块'`、`export * from '模块'`

        >`export * from '模块'` 不含默认导出。要一起转发，再写 `export { default } from '模块'`。

        将其他模块的变量导入再导出，但本模块无法使用。

        ><details>
        ><summary>e.g.</summary>
        >
        >跨模块常量案例：
        >
        >```js
        >/* 单个常量文件 */
        >
        >// constants/db.js
        >export const db = {
        >  url: 'http://my.couchdbserver.local:5984',
        >  admin_username: 'admin',
        >  admin_password: 'admin password'
        >};
        >
        >// constants/user.js
        >export const users = ['root', 'admin', 'staff', 'ceo', 'chief', 'moderator'];
        >
        >
        >
        >/* 合并到文件 */
        >
        >// constants/index.js
        >export { db } from './db';
        >export { users } from './users';
        >
        >
        >
        >/* 要使用的文件引入 */
        >
        >// script.js
        >import { db, users } from './constants/index';
        >```
        ></details>

    >导出`default`和导出`{变量}`的区别：[Stack Overflow: When should I use curly braces for ES6 import?](https://stackoverflow.com/questions/36795819/when-should-i-use-curly-braces-for-es6-import/36796281#36796281)。

    5. 默认导出可写 `export default 表达式` 或 `export { 变量 as default }`。前者取值，后者保留绑定。

        ><details>
        ><summary>e.g.</summary>
        >
        >```js
        >/* 表达式 */
        >number + 1
        >function () {}
        >ok ? 'YES' : 'NO'
        >Array.from(words).reverse().join('')
        >
        >/*
        >是语句，不是表达式
        >var a = 1
        >
        >流控制不会生效，请使用三元运算符表达式
        >if ...
        >*/
        >```
        ></details>

    >不允许：~~`export 值或变量名或方法名或类名`~~。必须输出`接口名`（`声明` 或 大括号包裹的`{变量名或方法名或类名}`）。
2. `import`

    1. `import {导出的变量[, 导出的变量]} from '模块'`

        >不允许 ~~`import {default} from '模块'`~~，因为`default`是关键字，不能作为变量名；允许`import {default as 外号变量} from '模块'`。
    2. `import {导出的变量 as 外号变量[, 导出的变量 as 外号变量]} from '模块'`

        >避免重命名。

        - 语法不支持直接在导入时解构

            e.g. ~~`import { 变量: { 解构变量 } } from '模块'`~~、~~`import { 变量 as 外号变量 : { 解构变量 } } from '模块'`~~、等。
    3. `import 外号变量 from '模块'` === `import {default as 外号变量} from '模块'`

        >仅接受模块导出的`default`内容。

        ><details>
        ><summary>不能直接解构<code>default</code></summary>
        >
        >需要2行代码进行：
        >
        >```js
        >import x, { c } from "./x";
        >const { a, b } = x;
        >
        >
        >// ./x.js
        >export default {
        >  a: 'a',
        >  b: 'b'
        >}
        >export const c =  'c'
        >```
        ></details>
    4. `import * as Module实例 from '模块'`

        >用 `Module实例.导出的变量` 访问，包括 `Module实例.default`。导入方不能改写命名空间绑定或给这些属性重新赋值。
    5. `import '模块'`

        不引入模块里导出的内容，仅执行该模块代码。
    6. 导入属性（Import Attributes）和 JSON 模块（ECMAScript 2025）

        - 静态导入：`import data from './a.json' with { type: 'json' }`
        - 动态导入：`const { default: data } = await import('./a.json', { with: { type: 'json' } })`

        `type: 'json'`声明模块类型；解析后的 JSON 值是模块的默认导出。

><details>
><summary>使用ES6 Module前提</summary>
>
>1. 浏览器
>
>    1. 开启浏览器Module功能：
>
>        1. Chrome地址输入`chrome:flags`，打开`Experimental Web Platform`。
>        2. Firefox地址输入`about:config`，打开`dom.moduleScripts.enabled`。
>        3. Edge 地址输入`about:flags`，打开`Experimental JavaScript Features`。
>    2. 在`<script>`添加`type="module"`。
>2. Node.js
>
>    1. 运行`.mjs`后缀的文件名：`$ node 文件名.mjs`（Node.js 12以前要带`--experimental-modules`）
>    2. `.js`文件取决于`package.json`的`type: "module"`字段。
></details>

### CommonJS与ES6 Module对比
1. 语法差异

    1. CommonJS

        ```js
        const mod = require('module')
        const { namedExport } = require('module')

        exports.xxx = xxx;
        module.exports = xxx;
        ```
    2. ES6 Module

        ```js
        import defaultExport from 'module'
        import { namedExport } from 'module'

        export { namedExport };
        export default namedExport
        ```
2. 两种写法，主要看什么时候加载、拿到什么。

    | 问题 | CommonJS | ES6 Module |
    | --- | --- | --- |
    | 什么时候加载 | 执行到 `require` 同步加载，命中缓存就直接取 | 静态 `import/export` 写在顶层，先链接依赖。浏览器异步取文件，再按依赖顺序执行 |
    | 能按条件加载吗 | `if` 里直接 `require` | 动态 `import()` 返回 Promise |
    | 拿到什么 | 当时的 `module.exports`。对象按引用共享 | 导入方只读的绑定，导出方改值后能看到 |
    | 遇到循环 | 能读到已执行部分的导出 | 能拿到绑定，过早读未初始化的 `let/const` 会报错 |
    | 顶层 `this` | 最初的 `module.exports` | `undefined`，默认严格模式 |
    | 哪儿能用 | Node.js 各版本 | ES2015 新增，现代浏览器和受支持的 Node.js LTS 可用。老项目核对 Node 12 前后的支持、`package.json` 的 `type`、`.mjs` 或构建配置 |

    >Node.js 中，ES 模块默认导入可拿到 CommonJS 的 `module.exports`。反过来 `require(esm)` 要看版本，整条依赖链不能有顶层 `await` 或跨两种模块的即时循环。
    >
    >webpack 可利用静态模块关系做 tree shaking 和 scope hoisting。

### JS模块规范

![JS模块化方案图](./images/js-module-1.png)

1. CommonJS规范
2. ES6 Module

>webpack 下有的文件会混用 `require` 和 `export`。建议一个文件只用一套规范，尤其别在用 `import` 的 ES 模块里给 `module.exports` 赋值。

3. [UMD规范](https://github.com/umdjs/umd)的简单示例：

    ```js
    (function (root, factory) {
        if (typeof define === 'function' && define.amd) {
            // AMD. Register as an anonymous module.
            define(['b', 'c'], factory);
        } else if (typeof define === 'function' && define.cmd) {
            // CMD
            define(function(require, exports, module) {
                module.exports = factory(require('b'), require('c'))
            })
        } else if (typeof module === 'object' && module.exports) {
            // Node. Does not work with strict CommonJS, but
            // only CommonJS-like environments that support module.exports,
            // like Node.
            module.exports = factory(require('b'), require('c'));
        } else {
            // Browser globals (root is window)
            root.returnExports = factory(root.b, root.c);
        }
    }(typeof self !== 'undefined' ? self : this, function (b, c) {
        // Use b in some fashion.

        // Just return a value to define the module export.
        // This example returns an object, but the module
        // can return a function as the exported value.
        return {};
    }));
    ```

    >可以设置webpack的[`output.libraryTarget`](https://webpack.docschina.org/configuration/output/#output-librarytarget)为`'umd'`自动导出UMD规范的代码。
