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

            >先看哪些 loader 耗时。任务太轻，启动进程、传递模块内容的开销可能比省下的时间还多。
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

            >e.g. 用 `exclude: /node_modules/` 减少 `babel-loader` 处理的文件。webpack 仍然会解析依赖，未转译且目标浏览器不支持的包要单独纳入转换范围。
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

        >HTTP/1.1 下，大量小文件容易排队。HTTP/2 可以在一个连接上并发请求多个资源，拆包时仍要看请求数和依赖链。e.g. 详情页的代码可以推迟加载，首屏必需的代码拆成好几轮串行请求，反而可能更慢。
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
        >2. `@babel/plugin-transform-runtime` 默认复用 helper。应用要补全局 API，再按 [Babel 版本配置 polyfill](../Babel学习笔记/README.md#babel与polyfill的区别)。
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
>webpack 是模块打包工具。从入口找依赖，组织模块，生成文件。插件通过钩子参与这个过程。

1. 这些文件都可以作为 **模块（module）** 处理。常见的有 `脚本（js、jsx、tsx、coffee）`、`样式（css、scss、sass、less）`、`模板（html、tpl）`、`JSON`、`图片`、`字体`。

    webpack 能直接解析 JS、JSON，webpack 5 还内置了资源模块（Asset Modules）。e.g. 把图片的规则设成 `type: "asset/resource"`，就能输出图片文件，导出它在页面上使用的 URL。

    - 哪些写法能把文件带进依赖图？

        JS 里可以用 CommonJS、ES Module、AMD。样式里的 `@import`、`url()` 可以交给 `css-loader`，HTML 里的 `<img src="">` 可以交给 `html-loader`。模板里写了一个路径，还得看有没有对应的处理规则。

        >`import list from "./list.js"` 取的是默认导出。`require("./list.js")` 取到什么，得看模块格式和互操作方式。e.g. 拿到的是 ES 模块的命名空间对象时，默认导出在 `.default` 上。
2. 从 `entry` 出发，顺着每个模块的依赖往下找，得到依赖图（dependency graph），最后打成一个或多个bundle。中间有两处常要自己处理。

    1. loader

        负责转换模块内容。多个loader串起来，上一个的输出就是下一个的输入，最后交回webpack。

        1. loader 可以分为 `pre`、`normal`、`inline`、`post` 四类。先跑 `pitch`，顺序是 `post` → `inline` → `normal` → `pre`。再反过来执行实际转换。
        2. inline loader 跳过配置里的其他 loader：`!`（跳过 `normal`）、`!!`（跳过 `pre`、`normal`、`post`）、`-!`（跳过 `pre`、`normal`）。
        3. loader 可以同步返回结果，也可以异步回调。
        4. e.g. 同一条规则写 `use: ["a-loader", "b-loader", "c-loader"]`，三个 loader 都定义了 `pitch`。

            - 正常情况，依次执行 `a.pitch`、`b.pitch`、`c.pitch`，读取源文件，再依次执行 `c`、`b`、`a`。
            - 若 `b.pitch` 返回了一段代码，就直接把它交给 `a` 转换。`c.pitch`、读取源文件、`c` 和 `b` 的正常转换都跳过了。

        >[webpack: loaders](https://webpack.docschina.org/loaders/)。
    2. Plugin

        插件可以写成[一个包含`apply`方法的Class（构造函数）](https://github.com/webpack/webpack/blob/main/lib/webpack.js#L71C1-L79)，在构建的某个阶段挂钩子。e.g. 输出文件前，拿到这次生成的资源，再添加一份清单。

        ```js
        // webpack 5，保存为 BasicPlugin.cjs
        class BasicPlugin {
          apply(compiler) {
            const { Compilation, sources } = compiler.webpack;
            compiler.hooks.thisCompilation.tap("BasicPlugin", compilation => {
              compilation.hooks.processAssets.tap({
                name: "BasicPlugin",
                stage: Compilation.PROCESS_ASSETS_STAGE_SUMMARIZE
              }, assets => {
                const files = Object.keys(assets).sort();
                compilation.emitAsset("files.json", new sources.RawSource(JSON.stringify(files)));
              });
            });
          }
        }

        module.exports = BasicPlugin;
        ```

        在 CommonJS 配置文件里 `const BasicPlugin = require("./BasicPlugin.cjs")`，再把 `new BasicPlugin()` 加到 `plugins` 数组。每次构建输出的 `files.json` 列出执行这个钩子时已有的资源，不含清单自己。

        - webpack 用 [Tapable](https://github.com/webpack/tapable) 定义和触发钩子。和[Node.js 的 EventEmitter](https://nodejs.org/api/events.html#class-eventemitter)一样，都是先注册回调，再在相应的时机调用。不同的钩子还规定了同步或异步、串行或并行等执行方式。
3. 打包后产物

    1. chunk

        webpack把要一起打包的模块组织成chunk。入口、动态 `import()` 都可能产生chunk。一个chunk可以输出多个文件，e.g. JS和抽出来的CSS。

        1. 入口和同步依赖通常放在初始 chunk 中。提取公共依赖后，启动一个入口可能要加载多个 chunk。
        2. 动态 `import()` 默认形成异步加载点。两个页面都动态引入同一个模块时，可能共用一个 chunk。模块已随入口加载时，也可能不用额外下载。
    2. vendor

        >使用`SplitChunksPlugin`进行自动化选择某些资源避免重复依赖。

        把不常变的第三方库从业务代码里拆出来。搭配按内容生成的文件名和 HTTP 缓存策略，改业务代码时，浏览器就有机会复用已下载的 vendor 文件。
    3. dll

        >`DllPlugin`和`DllReferencePlugin`配合设置动态链接库（还需要在html中插入），指定资源避免重复依赖。

        把不常变的依赖单独打包。DllPlugin生成 `manifest.json`，业务构建用DllReferencePlugin引用。依赖没变，就能省掉重复构建，也方便浏览器缓存。

    >vendor 常用来改善浏览器缓存。DLL 还多了一次独立构建，依赖或构建配置变了要记得重新生成 DLL 和清单。

    4. bundle

        通常把打包输出的 JS 文件叫 bundle。e.g. 入口打出 `main.js`，按需加载的详情页另打出 `detail.js`，不用再把它们合成一个文件。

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

        1. 下面这种浏览器产物里，`__webpack_require__` 根据模块 ID 执行模块并返回导出值。开启作用域提升等优化后，有的模块可以直接内联。
        2. 浏览器加载新模块得走网络。把小模块合在一个bundle里，一次请求就能拿到多个模块。
        3. 同一份 webpack 运行时里，再次加载相同 ID 的模块可以直接取缓存的 `exports`。不同运行时各有自己的缓存。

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

    4. Dependency：依赖对象。e.g. 一条 `import` 语句会产生相应的依赖记录。
    5. Module：模块。webpack 以它为单位构建依赖图。
    6. Chunk：打算一起加载的一组模块。它和最终的输出文件没有一一对应的要求。
    7. Loader：资源内容转换器，其实就是实现从内容A转换B的转换器
    8. Plugin：webpack构建过程中，会在特定的时机广播对应的事件，插件监听这些事件，在特定时间点介入编译过程

#### 流程概括
从启动到输出，大致经历下面几个阶段。构建不同模块、执行异步插件时，部分工作可以并行。

1. 初始化参数：

    从配置文件和Shell语句中读取与合并参数，得出最终的参数；
2. 开始编译：

    根据配置创建 Compiler，让插件注册钩子。单次构建用 `compiler.run()`，持续监听用 `compiler.watch()`。
3. 确定入口：

    根据配置中的`entry`找出所有的入口文件；
4. 编译模块：

    从入口开始，用匹配的loader转换模块，找出它依赖谁。对依赖重复这一步，得到模块内容和依赖图。

    >遍历AST集合过程中，识别`require/import`之类的导入语句，确定模块对其他资源的依赖关系。
5. 输出资源：

    根据入口和模块的依赖关系组织 chunk，做分包、压缩等优化，生成待输出的资源。webpack 5 的插件可以在 `processAssets` 钩子里处理这些资源。
6. 输出完成：

    根据配置确定输出路径和文件名，写入输出文件系统。开发服务器可以把产物放在内存中。

- plugin通过钩子在对应阶段介入，调用webpack的API修改构建结果。

#### 动态加载（按需加载，代码分割，异步组件，路由/组件 懒加载）
1. 要按需加载，通常用 `import()`。下面也保留一个旧版 AMD 的写法。

    1. [React通过`<React.Suspense>`、`React.lazy`配合`import()`进行代码分离（动态加载）](../React学习笔记/README.md#代码分割动态加载)
    2. <details>

        <summary>Vue 2 的异步组件（两种写法任选一种）</summary>

        ```js
        Vue.component(
          'async-webpack-example',
          // 这个动态导入会返回一个 `Promise` 对象。
          () => import('./my-async-component')
        )


        Vue.component('async-webpack-example', function (resolve) {
          // 这个特殊的 `require` 语法将会告诉 webpack：
          //   把依赖放到异步加载的 chunk 里，加载完成后调用 resolve
          require(['./my-async-component'], resolve)
        })
        ```
        </details>
    3. 基于路由的动态加载
2. 实现原理

    1. 构建阶段的**代码分离（Code Splitting）**：

        webpack 看到 `import("./detail.js")`，默认把这处当作异步加载点。用 Babel 转换源码时，要让 webpack 还能看到 `import()`。`@babel/core` 从 7.8.0 起就能解析这个语法，不用单独装 `@babel/plugin-syntax-dynamic-import`。
    2. 页面运行至**动态加载**部分时：

        `import()` 返回 Promise。以 webpack 4 默认的浏览器输出为例，运行时先检查 chunk 是否已加载。没加载就创建 `<script>` 请求文件。文件执行时把 chunk ID 和模块工厂函数交给 `window.webpackJsonp.push(...)`，运行时注册模块，再执行要导入的模块。加载失败时 Promise 会被拒绝。

        - e.g. webpack 4 产物里的注册过程可以简化成这样。

            ```js
            (window.webpackJsonp = window.webpackJsonp || []).push([
              ["detail"],
              {
                "./src/detail.js": function (module) {
                  module.exports = "详情页";
                }
              }
            ]);
            ```

        - <details>

            <summary>webpack 5 输出文件中加载 script 的部分（以 JSONP 方式为例）</summary>

            ```js
            var inProgress = {};
            var dataWebpackPrefix = "webpack5-demo:";

            // loadScript function to load a script via script tag
            // url: __webpack_require__.p + __webpack_require__.u(chunkId)
            // done: loading结束方法
            // key: "chunk-" + chunkId
            // chunkId: chunk 的标识，可能是数字，也可能是字符串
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
    module.exports = {
      devServer: { hot: true },
    };
    ```

    >webpack-dev-server v4 起默认开启 HMR，并自动应用 `HotModuleReplacementPlugin`。[webpack HMR 配置](https://webpack.js.org/configuration/dev-server/#devserverhot)
2. 流程

    1. 启动 webpack-dev-server，浏览器加载页面，开发服务器的客户端通过 WebSocket 接收通知。
    2. 修改本地文件，webpack 重新构建。以 webpack 5 默认的 Web 输出为例，除了新的编译 hash，还会生成两类更新文件。

        1. `*.hot-update.json` 更新清单，记录哪些 chunk 要更新、哪些 chunk 和模块已被移除。
        2. `*.hot-update.js` 更新内容，包含变更模块的新代码。
    3. 客户端收到新的 hash，通知 HMR 运行时检查更新。运行时根据**当前正在运行的版本**找到更新清单，再按需下载对应的更新文件。
    4. 从变更模块往引用它的模块找，看谁能接受这次更新，e.g. `module.hot.accept()`。一路找到入口也没人接受时，默认可能退回到刷新整个页面。`hot: "only"` 可以关闭这种回退。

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
分析依赖图，把条件允许的模块合到同一个作用域，省掉一层层函数包装和部分模块加载调用。多个入口复用同一份代码，还要看分包配置。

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

    1. 优先保留 ES Module 的静态语法。webpack 5.109.0 起也能合并部分导出可静态分析的 CommonJS 模块。
    2. 生产模式默认开启。其他模式可配置 `optimization.concatenateModules: true`。

#### 文件监听工作原理
1. 默认使用文件系统的变更通知。共享目录等环境收不到通知时，可设置 `watchOptions.poll: 毫秒` 按指定间隔轮询。

    webpack 从入口解析依赖，并监听构建所依赖的文件。
2. 连续保存几次，没必要每次都重新构建。`watchOptions.aggregateTimeout` 控制等多久（毫秒），把这段时间的变更合起来处理。

#### webpack-dev-server自动刷新原理
1. webpack-dev-server 默认把客户端作为额外的入口依赖加进构建。浏览器里的客户端通过 WebSocket 收到变更通知。

    HMR 可以只替换模块，`liveReload` 则刷新整个页面。要让 `devServer.liveReload` 生效，需要关闭 `hot`，或用 `devServer.watchFiles` 额外指定要监听的文件。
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

    >先顺着入口走一遍。`index → a → b → c`，最先打印的是 `c` 的日志。`b` 没给 `exports` 赋值，所以 `a` 里打印 `b` 得到 `{}`。回到 `index` 又加载了一次 `c`，这次直接取缓存，不会再打印一遍。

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

        >不同的输出选项支持的占位符不同。e.g. webpack 5 的 `output.filename` 可以写成 `"[name].[contenthash].js"`。

        1. `[name]` 取 chunk 名，入口 chunk 通常用入口名。
        2. `[fullhash]` 对应这次编译，`[chunkhash]` 对应 chunk，`[contenthash]` 对应文件内容。旧配置的 `output.filename` 里还会见到 `[hash]`。
        3. 资源模块的 `output.assetModuleFilename` 还可以用 `[ext]` 取原文件扩展名、`[path]` 取原文件所在的相对路径。
3. `module`：定义模块（文件）的处理方式

    1. `.rules`（数组，每一项是一个对象）

        >`rules` 可以命中多条规则；要让一组子规则只采用第一个匹配项，可使用 `oneOf`。同一条规则中 `use` 的执行顺序见下文。

        loader，接受源文件，返回转化后的module。处理webpack无法解析的文件。

        1. `.test`：指定匹配规则。

            webpack根据正则表达式，来确定应该查找哪些文件，并将其提供给指定的loader。
        2. `.use`：指定使用的loader、参数（字符串或数组）。

            >`use`执行有顺序之分，数组逆序链式执行。执行完毕一个loader之后，返回的内容再传入下一个loader进行执行。
4. `plugins`：注册插件，在构建过程的各个阶段扩展 webpack 的行为

    >插件可以注册在不同的钩子上。e.g. 生成清单的插件要看到其他插件生成的文件，就要看它们分别在哪个钩子、哪个 `stage` 执行。

    用于bundle文件的优化、资源管理、环境变量注入。作用于整个构建过程。进行任何loader无法处理的事情。

    1. 在编译时替换代码中的标识符，例如 `new webpack.DefinePlugin({ APP_NAME: JSON.stringify('demo') })`。

        `DefinePlugin` 在构建时直接替换代码。浏览器拿到的已经是替换后的值，改服务器的环境变量不会改掉已发布的 JS。只注入可公开的值，别把整个 `process.env` 打进去。
5. `mode`：使用相应环境的内置优化

    `none`、`development`、`production`（默认）
6. 监听文件从而重新构建

    1. `watch`
    2. `watchOptions`：监听参数
7. `devServer`

    [webpack-dev-server](https://github.com/webpack/webpack-dev-server) 用 `webpack-dev-middleware` 提供编译后的资源，默认放在内存里。确实需要同时写入磁盘，可以设置 `devServer.devMiddleware.writeToDisk: true`。

    1. `static`（替代 ~~`contentBase`~~）
    2. `hot`（webpack-dev-server v4 起自动应用 HMR 插件）：[热更新](#热更新hot-module-replacementhmr模块热替换)

        >客户端通过 WebSocket 收到更新通知。能否局部更新取决于模块或其父模块是否接受该更新；例如 JS 模块也可以通过 `module.hot.accept()` 接受更新。
8. `resolve`

    1. `.alias`：定义路径的别名

        1. 普通别名

            ```js
            // webpack.config.cjs
            const path = require("node:path");
            module.exports = {
              resolve: { alias: { xyz: path.resolve(__dirname, "path/to") } }
            };
            ```

            ```js
            // 业务代码
            import Test1 from 'xyz/file.js'; // 解析到 path/to/file.js
            import Test2 from '../xyz/file.js'; // 不匹配
            ```
        2. 精准匹配别名（`「名字」$`）

            ```js
            // webpack.config.cjs
            const path = require("node:path");
            module.exports = {
              resolve: { alias: { xyz$: path.resolve(__dirname, "path/to/file.js") } }
            };
            ```

            ```js
            // 业务代码
            import Test2 from 'xyz'; // 精确匹配，所以 path/to/file.js 被解析和导入
            import Test3 from 'xyz/file.js'; // 非精确匹配，触发普通解析
            ```
    2. `.extensions`（数组）在允许省略扩展名时，按顺序尝试补后缀。直接赋值会覆盖默认数组。webpack 5 写 `extensions: [".ts", "..."]` 可以先试 `.ts`，再试默认后缀。

- 可以导出配置数组，一次运行多个 webpack 任务（如前后端构建）。独立配置可并行编译，需要指定顺序时可用配置项 `dependencies`。

    ```js
    module.exports = [配置1, 配置2]
    ```

</details>

>CSS 和图片想放在不同目录，HTML 和 CSS 又都要引用同一张图，路径怎么写？先分清输出目录和浏览器访问路径。

以 webpack 5 为例，假设 `src/` 下有 `index.js`、`index.html`、`main.css`、`logo.png`。JS 里 `import "./main.css"`，HTML 里写 `<img src="./logo.png">`，CSS 里写 `background: url("./logo.png")`。源文件里都按图片相对于当前文件的位置写。

安装 `webpack`、`webpack-cli`、`html-webpack-plugin`、`html-loader`、`mini-css-extract-plugin` 和 `css-loader` 作为开发依赖。下面用 CommonJS 的 `webpack.config.cjs`。

```js
const path = require("node:path");
const HtmlWebpackPlugin = require("html-webpack-plugin");
const MiniCssExtractPlugin = require("mini-css-extract-plugin");

module.exports = {
  mode: "production",
  entry: "./src/index.js",
  output: {
    path: path.resolve(__dirname, "dist"),
    publicPath: "/demo/",
    assetModuleFilename: "img/[contenthash][ext]",
  },
  module: {
    rules: [
      { test: /\.png$/i, type: "asset/resource" },
      { test: /\.html$/i, loader: "html-loader" },
      { test: /\.css$/i, use: [MiniCssExtractPlugin.loader, "css-loader"] },
    ],
  },
  plugins: [
    new HtmlWebpackPlugin({ template: "./src/index.html" }),
    new MiniCssExtractPlugin({ filename: "css/[name].[contenthash].css" }),
  ],
};
```

`npx webpack --config webpack.config.cjs` 构建后，HTML 在 `dist/`，CSS 在 `dist/css/`，图片在 `dist/img/`。这里假设服务器把 `dist/` 挂在 `/demo/` 下，HTML 和 CSS 最终都请求 `/demo/img/文件名.png`。部署到站点根目录时，把 `publicPath` 改成 `"/"` 再构建。

### [Rollup](https://github.com/rollup/rollup)、[vite](https://github.com/vitejs/vite)与webpack对比
选工具时先看项目要交付什么。e.g. 发布库要看输出格式和依赖怎么处理，开发页面还要看启动速度、热更新和已有插件能否复用。

1. Rollup：

    1. 以 ES Module 为基础，方便做 tree shaking。可用 [@rollup/plugin-commonjs](https://github.com/rollup/plugins/tree/master/packages/commonjs) 处理 CommonJS 依赖。
    2. 同一份库可以分别输出 CommonJS、ES Module 或供 `<script>` 使用的 IIFE。多个入口或动态 `import()` 要拆成多个 chunk 时，不能直接用 IIFE、UMD 输出。
    3. 适合做库。要开发整个 Web 应用，还得考虑开发服务器、HMR 和资源处理等配套能力。
2. webpack

    1. 通过 loader 和 plugin 处理各种资源，适合多入口、有定制构建需求的项目。
    2. 产物可能带上模块加载、缓存、异步加载等运行时代码。要看这些代码实际占了多少，可以对照上面的[输出文件](#分析输出文件)。
    3. 配置多了，排查问题也得看某个文件命中了哪些规则，依次经过哪些 loader，有没有插件改过输出。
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
    2. 常用于现代浏览器上的单页应用（SPA）等。项目大了，先测启动、页面首次加载和热更新各要多久。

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
