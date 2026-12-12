# [webpack](https://github.com/webpack/webpack)学习笔记

## 目录
1. [webpack性能优化](#webpack性能优化)
1. [原理](#原理)

    1. [流程概括](#流程概括)
    1. [动态加载（按需加载，代码分割，异步组件，路由/组件 懒加载）](#动态加载按需加载代码分割异步组件路由组件-懒加载)
    1. [热更新（hot module replacement，HMR，模块热替换）](#热更新hot-module-replacementhmr模块热替换)
    1. [tree shaking](#tree-shaking)
    1. [scope hoisting（作用域提升）](#scope-hoisting作用域提升)
    1. [文件监听工作原理](#文件监听工作原理)
    1. [webpack-dev-server自动刷新原理](#webpack-dev-server自动刷新原理)
1. [分析输出文件](#分析输出文件)
1. [`webpack.config.js`配置](#webpackconfigjs配置)
1. [Rollup、vite与webpack对比](#rollupvite与webpack对比)

---
### webpack性能优化
0. 升级Node.js、webpack版本
1. 开发优化体验

    1. 多进程多实例：

        1. 构建：

            [thread-loader](https://github.com/webpack-contrib/thread-loader)、~~[happypack](https://github.com/amireh/happypack)~~
        2. 压缩：

            1. ~~[webpack-parallel-uglify-plugin](https://github.com/gdborton/webpack-parallel-uglify-plugin)~~（旧方案）
            2. 压缩插件（~~[uglifyjs-webpack-plugin](https://github.com/webpack-contrib/uglifyjs-webpack-plugin)~~、[terser-webpack-plugin](https://github.com/webpack-contrib/terser-webpack-plugin)）开启`parallel`参数
    2. 分包

        1. vendor

            优化产物缓存
        2. dll

            优化产物缓存、优化构建缓存。预编译资源模块
    3. 构建缓存

        >webpack 5 的 `cache: { type: 'filesystem' }` 可跨进程复用构建结果，默认写入项目的 `node_modules/.cache/webpack`。

        1. loader缓存

            1. [babel-loader](https://github.com/babel/babel-loader)开启`cacheDirectory`缓存参数
        2. 压缩缓存

            旧版压缩插件有自己的 `cache` 选项。[terser-webpack-plugin v5](https://github.com/webpack-contrib/terser-webpack-plugin/releases/tag/v5.0.0) 起改为遵循 webpack 的 `cache` 配置。
        3. plugin缓存

            ~~[hard-source-webpack-plugin](https://github.com/mzgoddard/hard-source-webpack-plugin)~~（webpack5 已内置 filesystem cache，优先使用 webpack 自带缓存）
    4. 减少文件搜索范围

        1. 优化`rule.include/exclude`配置（限制loader作用文件夹范围）

            >e.g. 不解析`node_modules`
        2. 优化`resolve.modules`配置（减少模块搜索层级，避免上溯父目录）
        3. 优化`resolve.mainFields`配置（减少依赖库入口文件搜索逻辑）
        4. 优化`resolve.extensions`配置（减少文件后缀搜索范围）
        5. 合理使用`resolve.alias`（减少某些确认依赖库的引用搜索）
        6. 优化`module.noParse`配置（忽略对部分没采用模块化的文件的递归解析处理）
    5. 开启自动刷新

        1. 优化`watchOptions.ignored: /node_modules/`配置（忽略自动刷新的文件监听）
        2. 优化`watchOptions.aggregateTimeout/poll`配置（减少重新构建的频率）
        3. （webpack5/webpack-dev-server 新版本删除）`devServer.inline`已不再使用，默认基于 websocket 等机制更新
    6. 开启热更新
    7. 开启[Scope Hoisting](#scope-hoisting作用域提升)

        webpack.optimize.ModuleConcatenationPlugin
2. 产物优化（自动）

    1. 分包（vendor或dll）

        >HTTP/1考虑分包总量尽量少，有利于减少HTTP排队耗时；HTTP/2+考虑分包尽量细粒度，不太关注数量，有利于更新频率降低和缓存命中。
    2. 压缩JS、CSS
    3. 图片压缩

        [imagemin](https://github.com/imagemin) + [image-webpack-loader](https://github.com/tcoopman/image-webpack-loader)
    4. [tree shaking](#tree-shaking)

        1. 无用JS删除（主要依赖可静态分析的 ES Module；CommonJS 因动态特性支持有限，不能按 ESM 的效果预期）
        2. 无用CSS删除：

            1. [purgecss](https://github.com/FullHuman/purgecss) + [mini-css-extract-plugin](https://github.com/webpack-contrib/mini-css-extract-plugin)

                >实现原理：PurgeCSS 从配置的内容文件中提取候选名称，与 CSS 选择器匹配。运行时拼接的类名可能需要加入 `safelist`。
            2. [uncss](https://github.com/uncss/uncss)

                >实现原理：UnCSS 用 jsdom 加载页面、PostCSS 解析样式表，再通过 `document.querySelector` 检查选择器是否匹配页面。
    5. [动态加载](#动态加载按需加载代码分割异步组件路由组件-懒加载)
    6. 动态polyfill

        [polyfill-server](https://github.com/Financial-Times/polyfill-service)：根据请求ua返回需要的polyfill

        >其他polyfill的缺点：
        >
        >1. ~~babel-polyfill~~：已废弃；Babel 7.4+ 推荐直接引入 `core-js/stable` 等所需 polyfill
        >2. `@babel/plugin-transform-runtime`：主要复用 helper、避免污染全局；若要补齐目标环境缺失的内置对象/原型方法，需要结合 `core-js`、`@babel/preset-env` 的 `useBuiltIns` 等策略
        >3. 自己写：重复造轮子，维护问题

- 分析

    1. 打包速度分析

        1. 粗粒度：webpack的`stats`配置
        2. 细粒度：[speed-measure-webpack-plugin](https://github.com/stephencookdev/speed-measure-webpack-plugin)
    2. 打包产物体积分析：[webpack-bundle-analyzer](https://github.com/webpack-contrib/webpack-bundle-analyzer)

        >先看谁引进来的、占了多少、gzip后还剩多少。再看能省哪一块。
        >
        >1. 同一个库打进来好几个版本？先看能不能统一版本。
        >2. 只用一个方法？按需引入，或选提供ESM、正确标记 `sideEffects` 的库，方便tree shaking。
        >3. 库本身就大？看能否换小一点的，e.g. moment换dayjs。
        >4. 偶尔才用？用到时再 `import()`。

---
### 原理
>webpack: module building system.一种基于事件流的编程范例，一系列的插件运行。

1. 所有文件都当作是**模块（module）**：`脚本（js、jsx、tsx、coffee）`、`样式（css、scss、sass、less）`、`模版（html、tpl）`、`JSON`、`图片`、`字体`。

    webpack自身只理解JS和JSON文件，使用`loader（加载器）`，从`entry`出发，递归查找所有类型的文件转换为module。

    - 能使用各种方式表达依赖关系

        CommonJS、ES6 Module、AMD、CSS的`@import`、样式的`url()`、HTML的`<img src="">`。都会被解析进 webpack 依赖图，再由运行时代码按目标环境输出；不是简单全部转成 CommonJS。

        >```js
        >import list from './list';
        >// 等价于：
        >var list = require('./list');
        >```
2. 从 `entry` 出发，顺着每个模块的依赖往下找，得到依赖图（dependency graph），最后打成一个或多个bundle。中间有两处常要自己处理。

    1. loader

        负责转换模块内容。多个loader串起来，上一个的输出就是下一个的输入，最后交回webpack。

        1. 四个阶段：`pre` -> `normal` -> `inline` -> `post`
        2. inline loader跳过其他阶段loader：`!`（跳过`normal`）、`!!`（跳过`pre`、`normal`、`post`）、`-!`（跳过`pre`、`normal`）
        3. 同步loader、异步loader
        4. Webpack会从左到右执行每个loader上的`pitch`方法（如果有）

            `pitch loader`的熔断效果：pitch loader中如果存在非`undefeind`返回值的话，那么上述图中的整个loader chain会发生熔断效果。

        >官网可查看官方各loader的功能和实现原理：[webpack: loaders](https://webpack.docschina.org/loaders/)。
    2. Plugin

        插件可以写成[一个包含`apply`方法的Class（构造函数）](https://github.com/webpack/webpack/blob/main/lib/webpack.js#L71C1-L79)，在构建的某个阶段挂钩子。e.g. 输出文件前，拿到这次生成的资源，再添加一份清单。

        ```js
        class BasicPlugin{
          // 在构造函数中获取用户给该插件传入的配置
          constructor(options){}

          // Webpack 会调用 plugin实例 的 apply 方法传入 compiler 对象
          apply(compiler){
            // 监听 compilation、等各种事件
            compiler.plugin('compilation',function(compilation) {
              // webpack 会将上下文信息以参数或this (compiler 对象) 形式传递给钩子回调，
              // 在回调中可以调用 上下文对象的方法 或 直接修改上下文对象属性，对原定的流程产生 side effect
              // 如：
              //   compilation.addModule：添加模块，可以在原有的 module 构建规则之外，添加自定义模块
              //   compilation.emitAsset：直译是“提交资产”，功能可以理解将内容写入到特定路径
              //   compilation.addEntry：添加入口，功能上与直接定义 entry 配置相同
              //   module.addError：添加编译错误信息
            })
          }
        }

        // 导出 Plugin
        module.exports = BasicPlugin;
        ```

        - Webpack中的plugin机制——compiler，基于[Tapable](https://github.com/webpack/tapable)实现，与打包流程解耦。

            Tapable本质上是提供更方面创建自定义事件和触发自定义事件的库（类似于：[Nodejs的EventEmitter](https://nodejs.org/api/events.html#class-eventemitter)）。
3. 打包后产物

    打包过程：chunk -> bundle。vendor、dll是有特殊缓存逻辑的bundle。

    1. chunk

        webpack把要一起打包的模块组织成chunk。入口、动态 `import()` 都可能产生chunk。一个chunk可以输出多个文件，e.g. JS和抽出来的CSS。

        1. entry及entry触达到的模块，组合成一个chunk
        2. 使用动态引入语句引入的模块，各自组合成一个chunk

        >每次修改一个module时，webpack会生成两部分：`manifest.json`（新的编译hash和所有的待更新chunks目录）、更新后的chunks（.js）。
    2. vendor

        >使用`SplitChunksPlugin`进行自动化选择某些资源避免重复依赖。

        独立于经常改动的业务代码，额外提取出chunk成为单独的bundle用于用户缓存（分包）。第三方库。每次构建时都需要进行构建。
    3. dll

        >`DLLPlugin`和`DLLReferencePlugin`配合设置动态链接库（还需要在html中插入），指定资源避免重复依赖。

        把不常变的依赖单独打包。DllPlugin生成 `manifest.json`，业务构建用DllReferencePlugin引用。依赖没变，就能省掉重复构建，也方便浏览器缓存。

    >vendor和dll二选一即可。

    4. bundle

        多个chunk的最终合并产出物。

        ><details>
        ><summary>引用仓库</summary>
        >
        >1. 若引用仓库，则会按照仓库设置好的路径引用仓库文件（package.json的字段）。
        >2. 若引用仓库中某文件，则会按照该文件的引用链路去引用仓库文件。
        >3. 仓库中没有被引用到的文件不会打包进最终bundle。
        >
        >    e.g. 只用防抖，试试 `import debounce from 'lodash/debounce'`，跟 `import { debounce } from 'lodash'` 用[webpack-bundle-analyzer](https://github.com/webpack-contrib/webpack-bundle-analyzer)对比体积。也可以直接用[lodash.debounce](https://www.npmjs.com/package/lodash.debounce)。
        ></details>

        <details>
        <summary>bundle中的<code>__webpack_require__</code></summary>

        1. bundle能直接运行在浏览器中的原因在于输出的文件中通过`__webpack_require__`函数定义了一个可以在浏览器中执行的加载函数来模拟Node.js中的`require`语句。
        2. 浏览器加载新模块得走网络。把小模块合在一个bundle里，一次请求就能拿到多个模块。
        3. 做了缓存优化：执行加载过的module不会再执行第二次，执行结果会缓存在内存中，当某个module第二次被访问时会直接去内存中读取被缓存的返回值。

        ```js
        // e.g.
        function __webpack_require__(moduleId) {
            // 1.首先会检查模块缓存
            if(installedModules[moduleId]) {
                return installedModules[moduleId].exports;
            }

            // 2. 缓存不存在时，创建并缓存一个新的模块对象，类似Node中的new Module操作
            var module = installedModules[moduleId] = {
                i: moduleId,
                l: false,
                exports: {},
                children: []
            };

            // 3. 执行模块，类似于Node中的：
            // result = compiledWrapper.call(this.exports, this.exports, require, this, filename, dirname);
            modules[moduleId].call(module.exports, module, module.exports, __webpack_require__);

            module.l = true;

            // 4. 返回该module的输出
            return module.exports;
        }
        ```
        </details>
4. 名词解析

    1. Entry：编译入口，webpack编译的起点
    2. Compiler：编译管理器，webpack启动后会创建compiler对象，该对象一直存活直到结束退出

    >1. compiler对象代表了完整的webpack环境配置，启动时一次性建立，配置好所有可操作的设置
    >2. compilation对象代表了一次资源版本构建，当检测到文件变化就触发一个新的compilation

    3. Compilation管理一次编译

        >e.g. 开了 `watch: true`，先后触发两轮重新编译。Compiler还是同一个，每轮各建一个Compilation。

        这次的依赖图、转换后的模块、chunk和待输出的资源，都放在这次的Compilation里。

        - 在编译阶段，模块会被：

            1. 加载（loaded）
            2. 封存（sealed）
            3. 优化（optimized）
            4. 分块（chunked）
            5. 哈希（hashed）
            6. 重新创建（restored）
    4. Dependence：依赖对象，webpack基于该类型记录模块间依赖关系
    5. Module：webpack内部所有资源都会以“module”对象形式存在，所有关于资源的操作、转译、合并都是以“module”为基本单位进行的
    6. Chunk：编译完成准备输出时，webpack会将module按特定的规则组织成一个一个的chunk，这些chunk某种程度上跟最终输出一一对应
    7. Loader：资源内容转换器，其实就是实现从内容A转换B的转换器
    8. Plugin：webpack构建过程中，会在特定的时机广播对应的事件，插件监听这些事件，在特定时间点介入编译过程

#### 流程概括
Webpack的运行流程是一个串行的过程，从启动到结束会依次执行以下流程：

1. 初始化参数：

    从配置文件和Shell语句中读取与合并参数，得出最终的参数；
2. 开始编译：

    （用上一步得到的参数初始化Compiler对象，）加载所有配置的`plugin`，执行对象的run方法（开启监听事件），开始执行编译；
3. 确定入口：

    根据配置中的`entry`找出所有的入口文件；
4. 编译模块：

    从入口开始，用匹配的loader转换模块，找出它依赖谁。对依赖重复这一步，得到模块内容和依赖图。

    >遍历AST集合过程中，识别`require/import`之类的导入语句，确定模块对其他资源的依赖关系。
5. 输出资源：

    根据入口和module之间的依赖关系，组装成一个个包含多个module的`Chunk`，再把每个Chunk转换成一个单独的文件加入到输出列表；

    >这步是可以修改输出内容的最后机会。
6. 输出完成：

    根据配置确定输出的路径和文件名，把文件内容写入到文件系统。

- plugin通过钩子在对应阶段介入，调用webpack的API修改构建结果。

#### 动态加载（按需加载，代码分割，异步组件，路由/组件 懒加载）
1. 代码使用 ES6 Module的`import()` 或 特别约定的`require` 来告诉webpack支持动态加载

    1. [React通过`<React.Suspense>`、`React.lazy`配合`import()`进行代码分离（动态加载）](../React学习笔记/README.md#代码分割动态加载)
    2. <details>

        <summary>Vue的异步组件</summary>

        ```js
        Vue.component(
          'async-webpack-example',
          // 这个动态导入会返回一个 `Promise` 对象。
          () => import('./my-async-component')
        )


        Vue.component('async-webpack-example', function (resolve) {
          // 这个特殊的 `require` 语法将会告诉 webpack：
          //   自动将你的构建代码切割成多个包，这些包会通过 Ajax 请求加载
          require(['./my-async-component'], resolve)
        })
        ```
        </details>
    3. 基于路由的动态加载
2. 实现原理

    1. 构建阶段的**代码分离（Code Splitting）**：

        当Webpack构建项目时，它会根据代码分离**配置**将module分组为不同的块（①构建安装使用`@babel/plugin-syntax-dynamic-import`babel配置，②代码遇到`import()`或其他）。每个块都是一个独立的文件，可以被异步加载。
    2. 页面运行至**动态加载**部分时：

        以 webpack 4 的 Web 输出为例：先检查缓存，未命中时创建 `<script>` 加载 chunk（JSONP），chunk 写入 `window.webpackJsonp`并被webpack的module加载体系（`__webpack_require__`）引入执行。返回Promise实例。

        - 动态module的代码存放在`window.webpackJsonp`：

            ```js
            // window.webpackJsonp
            [
              0: [
                ["模块1"],
                {./src/templates/basic/模块1.js: ƒ}
              ],
              1: [
                ["模块2"],
                {./src/templates/basic/模块2.js: ƒ}
              ],
              push: f webpackJsonpCallback(data)
            ]
            ```

        - <details>

            <summary>输出文件中的 实现动态加载方法（JSONP原理）</summary>

            ```js
            var inProgress = {};
            var dataWebpackPrefix = "wepack5-demo:";

            // loadScript function to load a script via script tag
            // url: __webpack_require__.p + __webpack_require__.u(chunkId)
            // done: loading结束方法
            // key: "chunk-" + chunkId
            // chunkId: 路径名、文件名、后缀 组成的字符串
            __webpack_require__.l = (url, done, key, chunkId) => {
              // 使用缓存
              if (inProgress[url]) {
                inProgress[url].push(done);
                return;
              }
              var script, needAttach;
              if (key !== undefined) {
                var scripts = document.getElementsByTagName("script");
                for (var i = 0; i < scripts.length; i++) {
                  var s = scripts[i];
                  if (
                    s.getAttribute("src") == url ||
                    s.getAttribute("data-webpack") == dataWebpackPrefix + key
                  ) {
                    script = s;
                    break;
                  }
                }
              }
              if (!script) {
                needAttach = true;
                script = document.createElement("script");

                script.charset = "utf-8";
                script.timeout = 120;
                if (__webpack_require__.nc) {
                  script.setAttribute("nonce", __webpack_require__.nc);
                }
                script.setAttribute("data-webpack", dataWebpackPrefix + key);
                script.src = url;
              }
              inProgress[url] = [done];
              var onScriptComplete = (prev, event) => {
                // avoid mem leaks in IE.
                script.onerror = script.onload = null;
                clearTimeout(timeout);
                var doneFns = inProgress[url];
                delete inProgress[url];
                script.parentNode && script.parentNode.removeChild(script);
                doneFns && doneFns.forEach((fn) => fn(event));
                if (prev) return prev(event);
              };
              var timeout = setTimeout(
                onScriptComplete.bind(null, undefined, { type: "timeout", target: script }),
                120000,
              );
              script.onerror = onScriptComplete.bind(null, script.onerror);
              script.onload = onScriptComplete.bind(null, script.onload);
              needAttach && document.head.appendChild(script);
            };
            ```
            </details>

#### 热更新（hot module replacement，HMR，模块热替换）
1. 配置

    ```js
    devServer: {
      hot: true,
    },
    ```

    >webpack-dev-server v4 起默认开启 HMR，并自动应用 `HotModuleReplacementPlugin`。[webpack HMR 配置](https://webpack.js.org/configuration/dev-server/#devserverhot)
2. 流程

    1. 服务启动（webpack-dev-server）：

        1. Bundle server（文件服务器，express）
        2. HMR Server（服务端服务，包含websocket）
        3. HMR Runtime（客户端服务，包含websocket）
    2. 浏览器加载页面之后，浏览器端的HMR Runtime 与 服务端的HMR Server 建立websocket连接。
    3. 本地文件变化 -> 通知webpack增量构建，产生：

        1. hash值
        2. manifest.json（包含所有发生变更的module列表）
        3. chunk（.js，增量修改内容）
    4. 产生的hash值通过websocket通知浏览器端的HMR Runtime
    5. 浏览器端的HMR Runtime对比新旧的hash值，若不一致，则ajax获取manifest确定需要改动的module和chunk，再通过JSONP去Bundle server获取最新资源

#### [tree shaking](https://webpack.docschina.org/guides/tree-shaking)
打包时去掉没用到的代码。e.g. a.js导出了`fn1`、`fn2`，整个项目只用到`fn1`，那么能不能把`fn2`去掉？

1. webpack怎么知道`fn2`没被用到？知道了就一定会删掉？

    1. 静态分析。优先用ES6 Module，`import { fn1 } from './a.js'`一看就知道用了谁。

        >webpack 5也能分析部分CommonJS写法。e.g. 用`exports.fn1`、`exports.fn2`分别导出2个函数，函数里都没用到`this`。用webpack 5.106.2生产模式打包试了下
        >
        >1. `const fn1 = require('./a.js').fn1`，再调用`fn1()`，`fn2`被删了。
        >2. 直接调用`require('./a.js').fn1()`，`fn2`还在。想下若`fn1`里用了`this.fn2()`，这2种调用方式的`this`还一样吗？
    2. `optimization.usedExports: true`标记用到了哪些**导出**。所以可能在打包产物中看到`/* unused harmony export fn2 */`，下面还跟着`fn2`的代码。
    3. `optimization.minimize: true`开启压缩，压缩工具（如terser）再删掉没用到、去掉后也不影响执行结果的代码。

        >`mode: 'production'`默认开启以上2项。`optimization.minimizer`数组配置**用哪些压缩工具**，开发模式下只配这个数组，依然没开压缩。
2. 写代码时注意

    0. 尽量保留ES6 Module（注意babel、TypeScript在交给webpack之前有没有转成CommonJS）。
    1. 若连`fn1`也没用到，能不能把**整个a.js**都去掉？

        >假设a.js还执行了`window.addEventListener(...)`，把文件去掉，事件也没人监听了（副作用）。

        在package.json中配置`"sideEffects": false`，表示包内所有文件都可以在没用到导出时跳过。若只有部分文件有副作用，就把它们列出来（如`"sideEffects": ["./a.js", "*.css"]`，漏掉CSS可能导致样式也被删了）。
    2. `调用函数`标记无副作用（允许删除这条`调用函数`逻辑）

        1. `/*#__PURE__*/`被放到函数调用之前，用来标记是无副作用的（传到函数中的入参是无法被刚才的注释所标记，需要单独每一个标记才可以）。
        2. webpack开启`optimization.innerGraph: true`
    3. 自己写库时，尽量按功能拆分模块。若只有a.js要监听事件，就不用为了这一个监听把其他文件都标记成有副作用。

#### scope hoisting（作用域提升）
分析依赖图，把条件允许的模块合到同一个作用域，省掉一层层函数包装。要避免同一份代码被重复打包。

><details>
><summary>e.g.</summary>
>
>1. 未开启：
>
>    ```js
>    [
>      (function (module, __webpack_exports__, __webpack_require__) {
>        var __WEBPACK_IMPORTED_MODULE_0__util_js__ = __webpack_require__(1);
>        console.log(__WEBPACK_IMPORTED_MODULE_0__util_js__["a"]);
>      }),
>      (function (module, __webpack_exports__, __webpack_require__) {
>        __webpack_exports__["a"] = ('Hello,Webpack');
>      })
>    ]
>    ```
>2. 开启后：
>
>    ```js
>    [
>      (function (module, __webpack_exports__, __webpack_require__) {
>        var util = ('Hello,Webpack');
>        console.log(util);
>      })
>    ]
>    ```
></details>

1. 使用

    1. ES6 Module的静态语法
    2. 生产模式默认开启。其他模式可配置 `optimization.concatenateModules: true`。

#### 文件监听工作原理
1. 默认使用文件系统的变更通知。共享目录等环境收不到通知时，可设置 `watchOptions.poll: 毫秒` 按指定间隔轮询。

    webpack 从入口解析依赖，并监听构建所依赖的文件。
2. 连续保存几次，没必要每次都重新构建。`watchOptions.aggregateTimeout` 控制等多久（毫秒），把这段时间的变更合起来处理。

#### webpack-dev-server自动刷新原理
1. （默认）往要开发的网页中注入代理客户端代码（websocket），通过代理客户端去刷新整个页面。

    会为每个chunk中都注入代理客户端的代码（因为不确定页面会加载哪些chunk，索性粗暴解决）。
2. （webpack5/webpack-dev-server 新版本已删除）旧版可把要开发的网页装进一个`<iframe>`中，通过刷新`<iframe>`去看到最新效果。

>其他方法：借助浏览器扩展去通过浏览器提供的接口刷新。

---
### 分析输出文件
1. <details>

    <summary>源文件、配置文件</summary>

    1. `webpack.config.js`

        ```js
        // "webpack": "^5.76.2",
        // "webpack-cli": "^5.0.1"
        module.exports = {
          entry: "./src/index.js",
          output: {
            filename: "main.js",
            path: require("path").resolve(__dirname, "dist"),
          },
          mode: "development",
          module: {},
          plugins: [],
          devtool: false,
        };
        ```
    2. 源文件

        ```js
        // ./src/index.js
        const a = require("./a");

        require("./c");

        console.log("index.js");

        module.exports = function Index() {
          return a;
        };
        ```

        ```js
        // ./src/a.js
        const b = require("./b");
        console.log(b);

        const d = require("./d");
        console.log(d);

        module.exports = {
          fileName: "a..js",
        };
        ```

        ```js
        // ./src/b.js
        require("./c");

        console.log("b..js");
        ```

        ```js
        // ./src/c.js
        console.log("i am a not export c..js");
        ```

        ```js
        // ./src/d.js
        console.log("d..js");

        exports.fileName = "d..js";
        ```
    </details>

2. 输出文件

    ```js
    (() => {
      // webpackBootstrap
      var __webpack_modules__ = {
        "./src/a.js": (module, __unused_webpack_exports, __webpack_require__) => {
          const b = __webpack_require__("./src/b.js");
          console.log(b);

          const d = __webpack_require__("./src/d.js");
          console.log(d);

          module.exports = {
            fileName: "a..js",
          };
        },

        "./src/b.js": (
          __unused_webpack_module,
          __unused_webpack_exports,
          __webpack_require__
        ) => {
          __webpack_require__("./src/c.js");

          console.log("b..js");
        },

        "./src/c.js": () => {
          console.log("i am a not export c..js");
        },

        "./src/d.js": (__unused_webpack_module, exports) => {
          console.log("d..js");

          exports.fileName = "d..js";
        },

        "./src/index.js": (
          module,
          __unused_webpack_exports,
          __webpack_require__
        ) => {
          const a = __webpack_require__("./src/a.js");

          __webpack_require__("./src/c.js");

          console.log("index.js");

          module.exports = function Index() {
            return a;
          };
        },
      };

      // The module cache
      var __webpack_module_cache__ = {};

      // The require function
      function __webpack_require__(moduleId) {
        // Check if module is in cache
        var cachedModule = __webpack_module_cache__[moduleId];
        if (cachedModule !== undefined) {
          return cachedModule.exports;
        }
        // Create a new module (and put it into the cache)
        var module = (__webpack_module_cache__[moduleId] = {
          // no module.id needed
          // no module.loaded needed
          exports: {},
        });

        // Execute the module function
        __webpack_modules__[moduleId](module, module.exports, __webpack_require__);

        // Return the exports of the module
        return module.exports;
      }

      // startup
      // Load entry module and return exports
      // This entry module is referenced by other modules so it can't be inlined
      var __webpack_exports__ = __webpack_require__("./src/index.js");
    })();
    ```

### [`webpack.config.js`配置](https://webpack.docschina.org/configuration/)
>只需要大概明白Webpack原理和核心概念去判断选项大致属于哪个大模块下，再去查详细的使用文档。
>
>- 想让源文件加入到构建流程中去被Webpack控制，配置`entry`。
>- 想自定义输出文件的位置和名称，配置`output`。
>- 想自定义寻找依赖模块时的策略，配置`resolve`。
>- 想自定义解析和转换文件的策略，配置`module`，通常是配置`module.rules`里的Loader。
>- 其它的大部分需求可能要通过Plugin去实现，配置`plugins`。

<details>
<summary><del>简单实践的配置</del></summary>

1. `entry`：定义整个编译过程的起点

    1. 单入口：`string`
    2. 多入口：`Record<string, string>`
2. `output`：定义整个编译过程的终点

    1. 占位符（[webpack: Template strings](https://webpack.docschina.org/configuration/output/#template-strings)）

        >所有输出名字的地方都可以用。

        1. `[name]`：entry名
        2. `[hash]`：hash值
        3. `[ext]`：资源后缀名
        4. `[path]`：路径
3. `module`：定义模块（文件）的处理方式

    1. `.rules`（数组，每一项是一个对象）

        >`rules` 可以命中多条规则；要让一组子规则只采用第一个匹配项，可使用 `oneOf`。同一条规则中 `use` 的执行顺序见下文。

        loader，接受源文件，返回转化后的module。处理webpack无法解析的文件。

        1. `.test`：指定匹配规则。

            webpack根据正则表达式，来确定应该查找哪些文件，并将其提供给指定的loader。
        2. `.use`：指定使用的loader、参数（字符串或数组）。

            >`use`执行有顺序之分，数组逆序链式执行。执行完毕一个loader之后，返回的内容再传入下一个loader进行执行。
4. `plugins`：注册插件，在构建过程的各个阶段扩展 webpack 的行为

    >每个plugin都会绑定各种webpack生命周期钩子进行执行plugin内某些具体内容，用户一般不用关注各plugins之间执行顺序。

    用于bundle文件的优化、资源管理、环境变量注入。作用于整个构建过程。进行任何loader无法处理的事情。

    1. 在编译时替换代码中的标识符，例如 `new webpack.DefinePlugin({ APP_NAME: JSON.stringify('demo') })`。

        若项目代码中要使用的Node.js的环境变量，建议都用此方式注入后再使用，而不要直接使用由webpack额外处理的Node.js环境变量。
5. `mode`：使用相应环境的内置优化

    `none`、`development`、`production`（默认）
6. 监听文件从而重新构建

    1. `watch`
    2. `watchOptions`：监听参数
7. `devServer`

    [webpack-dev-server](https://github.com/webpack/webpack-dev-server)、webpack-hot-middleware、webpack-dev-middleware，可以写入内存中（而不是写入磁盘、看不见文件）编译并serve资源来提高性能。

    1. `static`（替代 ~~`contentBase`~~）
    2. `hot`（webpack-dev-server v4 起自动应用 HMR 插件）：[热更新](#热更新hot-module-replacementhmr模块热替换)

        >客户端通过 WebSocket 收到更新通知。能否局部更新取决于模块或其父模块是否接受该更新；例如 JS 模块也可以通过 `module.hot.accept()` 接受更新。
8. `resolve`

    1. `.alias`：定义路径的别名

        1. 普通别名

            ```js
            // webpack
            alias: {
              xyz: path.resolve(__dirname, 'path/to/file.js')
            }


            // 使用
            import Test1 from 'xyz/file.js'; // 匹配
            import Test2 from '../xyz/file.js'; // 不匹配
            ```
        2. 精准匹配别名（`「名字」$`）

            ```js
            // webpack
            alias: {
              xyz$: path.resolve(__dirname, 'path/to/file.js')
            }


            // 使用
            import Test2 from 'xyz'; // 精确匹配，所以 path/to/file.js 被解析和导入
            import Test3 from 'xyz/file.js'; // 非精确匹配，触发普通解析
            ```
    2. `.extensions`（数组）：能够使用户在引入module时不带扩展，自动查找数组中的后缀（若赋值则覆盖默认数组）

- 可以导出配置数组，一次运行多个 webpack 任务（如前后端构建）。独立配置可并行编译，需要指定顺序时可用配置项 `dependencies`。

    ```js
    module.exports = [配置1, 配置2]
    ```

>还未找到满足 css和img放置指定地点 且 html和css都能正确引入图片路径 的配置方案。

</details>

### [Rollup](https://github.com/rollup/rollup)、[vite](https://github.com/vitejs/vite)与webpack对比
App级别的复杂应用（开发、打包）——webpack/Rspack 等。JS库级别的应用（打包）——Rollup。现代浏览器快速开发体验（开发）——Vite。

1. Rollup：

    1. 打包结果文件很小，几乎没多余代码（Tree Shaking）；执行很快；可方便输出CommonJS、ES6 Module、IIFE（用于`<script>`引用）等格式；支持基于多入口和动态 `import()` 的代码分离。
    2. 功能不如webpack完善，配置、使用更加简单。
    3. 原生只支持ES6 Module格式的代码才可以打包（可以用插件[@rollup/plugin-commonjs](https://github.com/rollup/plugins/tree/master/packages/commonjs)导入CommonJS代码）。
    4. 适合纯JS的库或组件。

    - 优点：产物格式极为干净，产物结果对 tree shaking 非常友好。
    - 缺点：面向完整 Web App 的工程能力弱于 webpack/Vite 这类上层工具；CommonJS支持依赖插件且无法做到完全等价；开发服务器、HMR、资源处理等通常交给 Vite 等工具封装。
2. webpack

    1. 拥有强大、全面的功能、高度可配置，更好的社区。
    2. 针对各种类型的文件（loader支持）。可以处理多个入口文件和复杂的依赖关系。可以高度定制和扩展Webpack的功能。
    3. 在进行资源打包时会产生很多冗余的代码（webpack内部结构、模块化方案、`__webpack_require__`）。
    4. 适合复杂项目。

    - 最大优点：扩展能力极强，能够支持几乎所有的构建场景。
    - 缺点：黑盒化严重，调试能力差，业务碰到构建相关的问题，几乎都很难自行排查；性能问题。
3. vite（`/vit/`）

    1. 存在开发和构建之间的不一致性

        1. 开发时，浏览器用原生ESM加载源码。Vite按需转换源码，提前处理依赖。依赖预构建默认用的工具，Vite 7是esbuild，Vite 8是Rolldown。

            ><details>
            ><summary>Vite通过在一开始将应用中的模块区分为<strong>依赖</strong>和<strong>源码</strong>两类，改进了开发服务器启动时间。</summary>
            >
            >1. 依赖
            >
            >    依赖平时很少改。像组件库，可能拆成上百个模块，还混有CommonJS、UMD。
            >
            >    预构建时转成ESM，合并小模块，减少首次加载的请求数。
            >
            >    利用HTTP头的`Cache-Control: max-age=31536000,immutable`进行强缓存。
            >2. 源码
            >
            >    JSX、CSS、Vue/Svelte组件要转换，改得又频繁。
            >
            >    e.g. 首页和详情页按路由懒加载。只打开首页，Vite先转换浏览器请求的模块，等进详情页再处理对应的源码。
            >
            >    利用HTTP的`304 Not Modified`进行协商缓存。
            ></details>

            所以冷启动时，不用等所有页面打完包才能看首页。
        2. 生产环境中，Vite 7 默认使用 Rollup，Vite 8 改用 Rolldown 打包。[Vite 8 发布说明](https://vite.dev/blog/announcing-vite8)

            >1. 因为每个模块引用都需要 ES Module 网络请求，网络请求开销大，所以生产环境仍使用打包方式。
            >2. Vite 需要兼顾插件生态、产物优化和浏览器兼容性，不能只用 esbuild 的速度作为唯一目标。
    2. 适用于中小型项目，特别是基于现代浏览器的单页应用（SPA）或中小型网站开发。

    - 模块一多、网络一慢，开发时的请求开销就明显了。开发和生产走的流程有差异，上线前还得验一次生产包。

>4. [esbuild](https://github.com/evanw/esbuild)
>
>    **Go**编写的**快速**JS、TS打包器，支持CommonJS（是rollup的很好替代品）。
>5. [Parcel](https://github.com/parcel-bundler/parcel)
>
>    **零配置**的打包工具，适用于小型项目、静态网页或需要快速上手的场景。
>6. [Bun](https://github.com/oven-sh/bun)
>
>    用Zig写的**JS运行时**，和Node.js、Deno同类。内置打包、转译、任务执行和npm客户端。替换Node.js前，先验证项目依赖和线上环境。
>7. [Turbopack](https://turbo.build/pack/docs)
>
>    用**Rust**写的JS、TS增量打包器。计算结果能缓存到函数级别。改一个文件，只重新算受影响的部分。
>8. Rspack
>
>    **Rust**编写的Web构建工具，意在用更快、更直接的方式取代Webpack。
>9. ~~Grunt~~
>
>    用 `Gruntfile.js` 把任务和依赖关系写好，执行任务时自动先跑它依赖的任务。常用任务有现成插件。
>
>    >缺点是集成度不高，要写很多配置后才可以用，无法做到开箱即用。
>9. ~~gulp~~
>
>    基于流的自动化构建工具（是Grunt的加强版，增加了监听文件、读写文件、流式处理的功能）。
>
>    >缺点是和Grunt类似，集成度不高，要写很多配置后才可以用，无法做到开箱即用。
>9. ~~Fis3~~
>
>    集成了Web开发中的常用构建功能，一个完整解决方案。
>
>    >已不再更新维护，不支持新版本Node.js。
>9. ~~Browserify~~
>
>    模块打包工具，把CommonJS模块化代码打包成浏览器能运行的代码。
