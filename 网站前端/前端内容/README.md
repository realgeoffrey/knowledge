# 前端概念

## 目录
1. [前端涉及内容](#前端涉及内容)
1. [前端工程化](#前端工程化)
1. [网站性能优化](#网站性能优化)
1. [页面解析、渲染步骤](#页面解析渲染步骤)
1. [前端「增量」原则](#前端增量原则)
1. [前端架构](#前端架构)
1. [前端项目中 文件、依赖库的精简](#前端项目中-文件依赖库的精简)

---
>1. 自己能攻克技术难题，带小组还要会分工、跟进度、早发现瓶颈，跟项目、产品、设计、测试、服务端说清问题。
>2. 看架构，得看整个项目的[前端工程化](#前端工程化)做得怎样。

### 前端涉及内容
![前端涉及内容图1](./images/fe-tech-1.png)

>更详细的线路图：[Frontend Roadmap](https://github.com/kamranahmedse/developer-roadmap/blob/master/readme.md#-frontend-roadmap)。

1. 在浏览器里，用户看到、操作的图形界面（GUI）就是 Web 应用的前端。
2. 加上 Node.js 和各种终端，前端还要把后端服务接到不同的人机界面上。

    ![前端涉及内容图2](./images/fe-tech-2.png)
3. 日常关心三件事，用户用起来快不快（性能），出错能否及时发现（监控告警），开发构建顺不顺（工具和流程）。

    - <details>

        <summary>重视监控系统</summary>

        >来自：[如何识别牛逼的前端工程师](https://zhuanlan.zhihu.com/p/22026860)。

        e.g. 后台发现订单量骤减。用户在哪一步没走下去？沿下单过程查前端监控。

        1. **进得来吗？** 对比各页 UV、可用性和加载耗时。
        2. **点得动吗？** 看每一步的点击量，找出从哪一步开始低于预期。
        3. **请求成功了吗？** 对照接口耗时、错误率和前端报错的位置、次数。

        上线前先按用户操作定好每一步的预期，再按模块分工埋点。前后端分开开发，只看服务端数据容易漏掉请求发出前的问题。
        </details>

- 行业趋势总结

    1. [狼叔：2022大前端总结和2023就业分析](https://github.com/i5ting/fe-2022-in-china)
    2. 未来前端的发展

        1. 移动端、跨平台开发

            React Native（RN）、Flutter、Ionic、~~Weex~~，小程序。
        2. Web 组件和微前端

            1. Shadow DOM、Custom Elements
            2. [qiankun](https://github.com/umijs/qiankun)、[single-spa](https://github.com/single-spa/single-spa)、webpack模块联邦（Module Federation）
        3. 低代码

            <https://github.com/alibaba/lowcode-engine>
        4. 性能优化

            1. webpack，替代webpack的一系列轮子
            2. 监控、分析
            3. 性能 API：`PerformanceNavigationTiming`
        5. 与人工智能结合

            TensorFlow.js（在浏览器中运行机器学习模型，支持图像、文本和声音等多种应用场景）、
              Brain.js（用 JavaScript 创建和训练神经网络）、
              ConvNetJS（在浏览器中训练神经网络，做图像分类等）、
              ml5.js（提供图像、文本、音频等任务的机器学习接口）。
        6. WebAssembly

### 前端工程化
[带你入门前端工程](https://github.com/woai3c/introduction-to-front-end-engineering)：

1. 接到新需求，进行需求评审后根据具体情况做技术选型。
2. 开发前需要统一规范。
3. 学会模块化、组件化，对于写代码很有好处。
4. 开发完，需要对代码进行测试。
5. 构建打包。
6. 部署上线。
7. 对项目进行监控，随时发现问题。
8. 根据项目运行情况决定是否要做性能优化。
9. 项目越来越复杂，需要重构以提高可维护性。
- 项目越来越大，可以考虑是否按业务边界拆分前端；多个团队需要独立交付时，可评估微前端。
- 不想自己管理服务器，可以考虑 Serverless。数据库也可以单独选用托管服务。


<details>

<summary><a href="https://github.com/fouber/blog/issues/10">张云龙：前端工程——基础篇</a></summary>

1. 第一阶段：库/框架选型

    >提升开发效率。（使用自动化工具也能够提升开发效率，如：浏览器自动刷新、IDEs）
2. 第二阶段：简单构建优化

    >提升运行性能。

    对代码进行压缩、校验，以页面为单位进行简单的资源合并。
3. 第三阶段：JS/CSS模块化开发

    >提升维护效率。

    **分而治之**

    1. [JS模块化方案](../JS模块化方案/README.md)：

        CommonJS/AMD/CMD/ES6 Module/UMD
    2. CSS模块化方案：

        Sass/Less/Stylus等CSS预处理器的`import`、`mixin`特性支持实现。

    - Monorepo方案
4. 第四阶段：前端工程化

    >优化部署、开发。

    1. CI/CD，融入：测试、校验、打包发布CDN等。
    2. 资源管理

        >这里把入口 HTML 和它引用的 JS、CSS、图片分开处理。入口要能及时更新，静态资源可按内容哈希做长期缓存。

        1. 静态资源管理系统 = 资源表 + 资源加载框架
        2. [大公司的静态资源优化方案](https://github.com/fouber/blog/issues/6)：

            1. 配置超长时间的强缓存 —— 节省带宽，提高性能
            2. 采用文件内容哈希（如：MD5/SHA 系列摘要）作为缓存更新依据 —— 精确的缓存控制
            3. 静态资源CDN部署 —— 优化网络请求
            4. 非覆盖式更新资源 —— 平滑升级
    3. 组件化开发

        >模块化开发的升华。

        1. 页面上的每个**独立的**可视/可交互区域视为一个组件；
        2. 每个组件对应一个**工程目录**，组件所需的各种资源都在这个目录下**就近维护**；
        3. 由于组件具有独立性，因此组件与组件之间可以**自由组合**；
        4. 页面只不过是组件的容器，负责组合组件形成功能完整的界面；
        5. 当不需要某个组件，或想要替换组件时，可以整个目录替换、删除。

>[从零开始构建 JavaScript 技术栈](https://github.com/wooo-on/js-stack-from-scratch)。

</details>

### 网站性能优化
>性能优化是一个[工程](#前端工程化)问题。先从用户操作到页面反馈，找出耗时最多的环节，改完再测。

先分清用户觉得哪儿慢。移动端和桌面端分别看真实访问的第 75 百分位，Core Web Vitals 的良好标准如下。[Web Vitals 指标说明](https://web.dev/articles/vitals)

| 用户看到的现象 | 指标 | 本地录制重点看 |
| --- | --- | --- |
| 主要内容出来晚 | LCP ≤ 2.5 秒 | 首字节、主图请求的开始和结束时间、渲染延迟 |
| 操作后反应慢 | INP ≤ 200 毫秒 | 输入延迟、事件处理耗时、到下一帧的等待时间 |
| 页面内容意外跳动 | CLS ≤ 0.1 | 哪些元素移动了、谁改变了它们的位置 |

>三个指标都达到上述标准才算通过。CLS 也会计入加载后的意外位移。间隔小于 1 秒的连续位移归入同一组，每组最长 5 秒，取分数最高的一组。

1. <details>

    <summary>URL输入：</summary>

    服务端（运维）对HTTP请求、资源发布和缓存、服务器配置的优化。

    1. 给 HTML、CSS、JS 等文本资源启用 gzip 或 Brotli 压缩。

        >在 Network 里看响应头有无 `Content-Encoding: gzip` 或 `Content-Encoding: br`。
    2. 优先开启使用[HTTP/3或HTTP/2](../HTTP相关/README.md#http协议迭代http3http2http1)（替代HTTP/1.1、HTTP/1.0）
    3. 减少DNS查找，设置合适的TTL值，避免重定向。
    4. 使用CDN。
    5. [静态资源和API分开域名放置](./基础知识.md#静态资源使用额外域名的原因)之前，先看静态资源请求有没有带多余的 cookie。若 cookie 设置在共同的父域，换一个子域名仍可能带上。浏览器会随请求带上符合域名、路径、Secure、SameSite 等条件的 cookie。
    6. 对资源进行缓存：

        1. 多页复用的 JS、CSS 适合独立缓存。少量首屏关键样式可内联，代价是随每份 HTML 重复传输。
        2. 使用[缓存相关HTTP头](../HTTP相关/README.md#http缓存)

            `Expires` `Cache-Control` `Last-Modified/If-Modified-Since` `ETag/If-None-Match`
        3. 静态资源 URL 带内容哈希，内容一改就换地址。可配 `Cache-Control: public, max-age=31536000, immutable`。

            >HTML 入口常变，用 `Cache-Control: no-cache` 配 `ETag`，缓存后每次复用前验证。先发新资源，再切入口。旧入口还有人用，就保留旧资源。

            [非覆盖式更新资源](https://github.com/fouber/blog/issues/6)。

            - 头像等文件路径固定时，可把版本号或更新时间放进查询参数。内容一变就换参数，并确认 CDN 的缓存键包含该参数。

                e.g. https://xxx.com/avatar/uid?t=更新时间
    </details>
2. 载入页面时，优化CRP（Critical Rendering Path，关键渲染路径，优先显示与用户操作有关内容）：

    1. 减少关键资源、减少HTTP请求：

        1. 资源合并、去重。
        2. SSR 或静态生成让浏览器从首份 HTML 发现正文和主图。看效果时对比首字节时间、LCP 和交互依赖的脚本。
        3. 非首屏资源延迟异步加载：

            1. 增量加载资源：

                1. 非首屏图片可用 `loading="lazy"` 并声明宽高，给图片预留空间。首屏主图应尽早加载。[图片的延迟加载（lazyload）](../JS方法积累/实用方法/README.md#jquery图片延时加载lazyload)。
                2. AJAX加载。

                    如：[滚动加载](../JS方法积累/实用方法/README.md#jquery滚动加载)、[IntersectionObserver判断DOM可见再发起异步加载](../JS方法积累/实用方法/README.md#原生jsdom展示或消失执行方法intersectionobserver)。
                3. 功能文件按需加载（模块化、组件化）。

                    [webpack的动态加载](../webpack学习笔记/README.md#动态加载按需加载代码分割异步组件路由组件-懒加载)
            2. 缓存适合复用的 AJAX 响应。

                e.g. 公共列表可由服务端设置 `Cache-Control` 和 `ETag`。过期后浏览器可带 `If-None-Match` 重新验证。用户私有数据要避免被共享缓存复用。
        4. 使用缓存替代每次请求。

            客户端可按需用 Web Storage（`localStorage`、`sessionStorage`）、IndexedDB 等，服务端可用 Redis 等。先约定数据过期和主动更新的时机。
        5. 当前页关键资源发现得晚，用 `preload`。下次跳转可能用到，用低优先级的 `prefetch`。[预加载](../JS学习笔记/README.md#预加载)
        6. 第三方经典脚本相互依赖用 `defer`，独立执行用 `async`。只给关键资源加[`<link>`预加载](../JS学习笔记/README.md#预加载)。
        - 其他

            1. 旧项目可见 CDN Combo，用一个请求指定多个文件，由服务端合并返回。构建时打包则是预先生成一个文件。
            2. ~~避免使用空链接的`<img>`、`<link>`、`<script>`、`<iframe>`（老版本浏览器依旧会请求）。~~
    2. 最小化字节：

        1. 压缩资源。

            >[webpack性能优化](../webpack学习笔记/README.md#webpack性能优化)
        2. 图片优化

            1. 压缩。
            2. 小图合并雪碧图。

                >雪碧图减少小图请求，但修改其中一个图标会使整张图的缓存失效。是否合并，应结合图标复用情况和实际传输大小判断。
            3. 合理使用：[Base64](../程序员的自我修养/README.md#base64)、WebP 或 AVIF、`srcset`属性、[不同ppi的设备使用不同分辨率的图片](../HTML+CSS学习笔记/响应式相关.md#不同ppi的设备使用不同分辨率的图片)。

                >1. 服务端（或CDN）处理图片资源，提供返回多种图片类型的接口（如：[七牛](https://developer.qiniu.com/dora/manual/3683/img-directions-for-use)）。
                >2. [判断浏览器是否支持WebP](../JS方法积累/实用方法/README.md#原生js判断是否支持webp)，对不同浏览器请求不同的图片类型。
                >3. 用 `<picture>` 中的 `<source type="…">` 提供不同格式，保留 `<img src="…">` 回退；用 `srcset` 和 `sizes` 帮助浏览器选择合适的图片宽度。
                >4. ~~`navigator.connection`（实验中的功能，兼容性差、不靠谱、基本没用）获取浏览器网络情况，从而在不同网络（2G/3G/4G/wifi）使用不同尺寸的图片。~~
    3. 缩短CRP长度：

        在 `<head>` 尽早声明首屏样式；需要 DOM 的外部经典脚本可在同处用 `defer` 加载，使下载与 HTML 解析并行。
    4. 用户体验：

        >占位能让用户知道页面正在加载。轮廓和实际内容大小接近时，还能减少布局偏移。

        1. <details>

            <summary>骨架屏</summary>

            1. 适用场景

                1. 当网络较慢或加载内容较多时：使用骨架屏向用户提供一个对即将出现内容的预期，解决等待加载过程中出现白屏或界面闪烁造成的割裂感。
                2. 当内容区域的布局排版固定时：常用于列表、详情头部等相对比较规则的页面。
                3. 当该模块信息暂时空缺，但需要提前占位时。
            2. 不适合场景

                1. 当内容布局和排版不固定时，轮廓和内容布局之间会有巨大差异，使用骨架屏不仅不能给用户顺畅和期待感，反而会造成落差。
                2. 当内容区域有空页面时，不建议使用骨架屏。
                3. 内容很快就出来，骨架屏可能一闪而过。耗时较长且能估计进度（如加载游戏资源），可显示进度条。请求超时或失败时，再提示原因并提供重试入口。
            </details>
        2. lazyload默认图
        3. loading图/进度条
3. 载入页面后进行的[页面解析、渲染](#页面解析渲染步骤)、线程执行性能：

    >页面脚本、事件处理、样式计算和布局通常共享渲染进程的主线程。主线程被长任务占用时，下一次交互反馈可能延迟。

    1. **JS代码性能优化（JS通用）**：

        1. 用 Performance 录制定位热点，再用相同输入比较优化前后的耗时。常见细节包括：

            1. 用直接表达数据形状的写法，如 `[3]` 表示一个数值元素，`Array(3)` 表示长度为 3 的稀疏数组。
            2. 在热点循环中复用查询到的 DOM 节点。缓存集合长度前，先确认循环期间集合不会增删。
            3. [闭包合理使用](../JS学习笔记/README.md#闭包closure)。
            4. [避免内存泄漏](../JS学习笔记/README.md#内存泄漏)（全局变量、闭包引用的变量、定时器、事件监听、DOM引用）。
            5. 已有字符串数组时可用 `parts.join('')`；少量片段用模板字符串或 `+` 即可。长字符串的性能取决于引擎和数据规模。
        2. 动态列表中可在稳定的父节点上代理会冒泡的事件，避免为每个新增条目重复绑定。
        3. [定时器取舍，合理使用重绘函数替代](../JS学习笔记/README.md#定时器--重绘函数)。
        4. `scroll`、`mousemove`、`touchmove` 触发频繁，回调别做耗时操作。可用[函数防抖、函数节流](../JS学习笔记/README.md#函数防抖函数节流)。
        5. 将布局读取和 DOM 写入分批处理。在循环中修改宽度后立刻读取 `offsetWidth`，可能反复触发同步布局。
        6. 可把耗时计算移到 `Web Worker`。Worker 不能直接操作页面 DOM，需把结果发回主线程。比较耗时时也要算上数据传递的开销。

            >[MDN：Web Workers可以使用的函数和类](https://developer.mozilla.org/zh-CN/docs/Web/API/Web_Workers_API/Functions_and_classes_available_to_workers)。
        7. 正则表达式尽可能准确地匹配目标字符串，以减少不必要的回溯。
        8. 针对在用框架，使用合理的特性实现业务逻辑。

            1. [vue性能优化](../Vue.js学习笔记/README.md#vue性能优化)
            2. [react性能优化](../React学习笔记/README.md#react性能优化)
        9. 长列表可只渲染可见项和前后少量缓冲项，滚动时更新。注意复用节点时别把上一项的输入状态带过来。
    2. CSS性能：

        1. [CSS选择器性能](../HTML+CSS学习笔记/README.md#css选择器)。
        2. [渲染性能](../HTML+CSS学习笔记/README.md#渲染性能rendering-performance)

            1. 样式缩小计算范围、降低复杂度。
            2. 减少重绘和重排。
            3. 在 Performance 面板里确认动画每帧有没有触发布局和绘制。
            4. 淡入淡出、移动、缩放等动画优先考虑 `opacity` 和 `transform`。能否只做合成还取决于图层等条件。
    3. HTML：

        1. 减少层级嵌套。
        2. 控制页面里同时存在的 DOM 节点数。链接的 `target="_blank"` 在现代浏览器中已隐含 `noopener`，显式写 `rel="noopener"` 可兼顾旧环境，主要作用是隔离 `window.opener`。
4. 客户端配合优化

    1. [WebView优化](../Hybrid前端开发/README.md#webview性能)：

        配合客户端开发落地优化方案。
    2. 客户端加载页面时，并行发起首屏数据请求。页面就绪后复用结果，避免重复请求。
    3. 离线包（内置包、缓存包，运行前已提前下载准备好）
    - [hippy流程和优化（前端）](../Hippy学习笔记/README.md#hippy流程和优化前端)

>- <details>
>
>    <summary>优先优化对性能影响大、导致瓶颈的部分</summary>
>
>    1. （本地纠错）DevTools：
>
>        - 或客户端的性能查看工具：[其他语言2Native调试](../代码调试相关/README.md#其他语言2native调试)
>
>        1. 用 Performance 面板找到长帧和长任务，再从调用栈判断时间花在脚本、样式计算、布局还是绘制。
>        2. Rendering、Layers查看CSS渲染情况。
>        3. 用 Memory 对比堆快照，用 Performance monitor 观察 JS 堆大小和 DOM 节点数的变化。
>    2. 以真实用户数据观察分布和变化，再用以下工具定位具体页面的问题
>
>        - 可从 [`performance.getEntriesByType('navigation')[0]`](./标准库文档.md#performance) 读取本次导航的各阶段时间。要取 `loadEventEnd`，需等 `load` 事件处理完再读。
>
>        1. [lighthouse](https://github.com/GoogleChrome/lighthouse)
>
>           DevTools的Lighthouse、Chrome的扩展程序[Lighthouse](https://chrome.google.com/webstore/detail/lighthouse/blipmdconlkpinefehnmjammfjpmpbjk)、Node.js全局安装[lighthouse](https://www.npmjs.com/package/lighthouse)并执行`lighthouse 域名`。
>        2. 分析网站：
>
>            1. google的性能分析[PageSpeed Insights](https://developers.google.com/speed/pagespeed/insights/)
>            2. W3C
>
>                1. [标签验证](https://validator.w3.org/)
>                2. [CSS验证](https://jigsaw.w3.org/css-validator/validator.html.zh-cn)
>                3. [链接测试](https://validator.w3.org/checklink)
>            3. [性能测试](https://gtmetrix.com/)
>    3. （依赖包分析）webpack的[webpack-bundle-analyzer](https://github.com/webpack-contrib/webpack-bundle-analyzer)分析包体积。
>    </details>
>- <details>
>
>    <summary>旧版 RAIL 模型的时间预算</summary>
>
>    下面是帮助分配时间的经验值。衡量真实用户体验时，看前面的 Core Web Vitals。
>
>    1. load
>
>        旧目标是约 1 秒内显示有用内容。记得注明网络和设备条件。
>    2. idle
>
>        把预取评论等后台工作拆成小段，给下一次输入留时间。`requestIdleCallback` 的 `deadline.timeRemaining()` 可能远小于 50 毫秒。
>    3. animations
>
>        60 Hz 屏幕每帧约 16.7 毫秒，120 Hz 约 8.3 毫秒。脚本、布局和绘制共享这段预算。[浏览器渲染性能](https://web.dev/articles/rendering-performance)
>    4. response
>
>        100ms内对用户的操作做出响应。
>    </details>

### 页面解析、渲染步骤
>参考：[全方位提升网站打开速度：前端、后端、新的技术](https://github.com/xitu/gold-miner/blob/master/TODO/building-a-shop-with-sub-second-page-loads-lessons-learned.md#前端性能)、[浏览器的工作原理：新式网络浏览器幕后揭秘](https://www.html5rocks.com/zh/tutorials/internals/howbrowserswork)。

![页面解析步骤图](./images/load-html-1.png)

><details>
><summary>约定</summary>
>
>1. 想知道节点是否已解析到，可在对应位置用 `console.log(!!document.querySelector('选择器'))` 打印当时的结果。
>2. 想知道用户什么时候看到新内容，在 Performance 面板录制时开启截图，对照各帧查看。
>3. 用 Network 的限速、请求阻止功能，或抓包工具（如 Charles）的断点，观察某个资源加载慢或失败时对后续解析和渲染的影响。
>4. 利用DevTools的Network中的Waterfall判断资源加载的开始时间、是否并行。
></details>

1. 解析HTML（parse HTML）

    浏览器可以在 HTML 字节陆续到达时开始解析，**增量式**构建 DOM。样式表解析后形成 CSSOM，供后续计算元素的样式。

    ><details>
    ><summary>总结</summary>
    >
    >1. 解析器按标记的先后顺序构造 DOM；因此同步脚本可访问它前面已经解析的节点。
    >2. HTML 解析与资源下载可以重叠：
    >
    >    1. 外部经典脚本的 `defer` 和 `async` 都允许并行下载，两者的执行时机不同。
    >    2. 主解析器等待脚本时，预加载扫描器可能提前发现后续 HTML 中写明的资源。
    >    3. JS 动态生成的资源地址通常要等相应代码运行后才会被发现。
    >3. 解析器遇到同步经典脚本时会暂停构造后续 DOM：
    >
    >    1. 如果前面有阻塞该脚本的样式表，脚本先等待样式表就绪。
    >    2. 然后执行脚本，脚本结束后再继续解析。
    >4. 浏览器获得足够的 DOM 和样式信息后即可开始渲染，因此首屏可能早于 `DOMContentLoaded` 出现。[关键渲染路径](https://web.dev/learn/performance/understanding-the-critical-path)
    ></details>

    1. 发现并解析样式表，生成 CSSOM。浏览器会结合 DOM 与样式规则计算各元素的最终样式（Recalculate Style）。

        1. 在 `<head>` 里声明且匹配当前媒体条件的样式表可能**阻塞渲染**。例如仅用于打印的 `media="print"` 样式表通常不会推迟屏幕首绘。
        2. 下载外部样式表时，HTML 解析通常可以继续。若后续同步脚本需要等待该样式表，解析会间接停在脚本处。

        >动态添加或修改样式也可能触发样式重算；如果几何尺寸改变，还需要重新布局。

        3. 多个外部样式表可并行下载，样式层叠仍遵循规则优先级和文档顺序。
        4. 样式重算的耗时取决于受影响的元素和规则数量，可在 Performance 面板查看。

        ><details>
        ><summary>增删或修改 <code>&lt;link&gt;</code>、<code>&lt;style&gt;</code>、行内样式，都会影响 CSSOM。</summary>
        >
        >以下代码可以实时在页面中编辑样式
        >```html
        ><style contenteditable style="display: block">
        >  a {
        >    color: red;
        >  }
        ></style>
        >
        ><a href="#">a标签</a>
        >```
        ></details>
    2. 加载并执行脚本。以下以解析器插入的同步经典脚本为例。

        1. 解析到JS，在脚本执行完之前，**阻塞解析HTML**（DOM构造被暂停）。

            >1. 解析到JS时，若该文件还在下载，则保持阻塞解析HTML，直到下载并执行完毕。
            >2. 外部经典脚本的`defer`或`async`使下载与解析并行；`async`脚本若在解析期间执行，仍会占用主线程。
        2. 如有阻塞该脚本的样式表，先等待其就绪。
        3. 执行脚本，访问、更改DOM和CSSOM。

            ><details>
            ><summary>同一个经典脚本元素已执行过，再改它的内容会重新执行吗？</summary>
            >
            >1. 已执行过的 `<script>`，修改其 `src` 或脚本文本、移除再插回页面，都不会让这个元素再执行一遍。
            >
            >    若创建新的经典脚本元素，即使用相同的 `src` 且命中 HTTP 缓存，加载成功后也会再次执行。
            >2. 通过 `document.createElement('script')` 创建的空脚本插入文档后，再设置有效的 `src`，仍可加载执行。用 `innerHTML` 插入的 `<script>` 不会这样执行。
            >3. 已经被浏览器执行到的`<script>`，一旦开始处理，修改元素内容或移除元素都不能可靠取消脚本。外部资源加载失败时会触发 `error`，其中的代码不会执行。
            ></details>
        4. 脚本执行完毕，继续解析 HTML、构造 DOM。

            >[`<script>`的加载和执行时机](./基础知识.md#script的加载和执行时机)。

    - 解析过程和事件顺序

        1. 开始解析HTML；
        2. 解析过程中可并行下载外部资源（CSS、JS、图片、媒体等）。
        3. 处理阻塞解析的经典脚本

            1. 外部脚本先等自身下载完成；
            2. 待阻塞该脚本的样式表就绪后执行。
        4. DOM 构造完毕，`document.readyState` 变成 `interactive`。

            处理完 `defer` 经典脚本和默认模块脚本后，`document` 触发 `DOMContentLoaded`。不直接等图片或 `async` 脚本，也不用等模块顶层 `await` 暂停后剩余的代码执行完。
        5. 等会推迟 `load` 的子资源（如普通图片、样式表和脚本）加载完成或失败后，`document.readyState` 变成 `complete`，随后 `window` 触发 `load`。

            >启用脚本时，`loading="lazy"` 的图片不会推迟 `load`。禁用脚本时，浏览器按普通图片加载。
2. 根据当时已有的 DOM 和 CSSOM 进行渲染，后续解析和样式变化仍可更新页面：

    Render Tree（渲染树）：Layout -> Paint -> Composite

    >1. `display: none`的元素及其后代不生成布局盒；`visibility: hidden`的元素仍占据布局空间。
    >2. `::before` 等伪元素可以生成参与布局和绘制的盒，但不会成为 DOM 子节点。

    - 每一帧需要哪些渲染步骤，取决于页面发生了什么变化

        >[渲染细节和性能](../HTML+CSS学习笔记/README.md#渲染性能rendering-performance)。

        改变元素宽度通常需要布局和绘制；已合成图层上的某些 `transform` 或 `opacity` 动画只需合成。静止页面无需每帧重新布局。

- 修改 DOM 后，读取结果与屏幕显示的时机：

    1. 显示 `alert` 对话框时，当前脚本会暂停，不能依赖弹窗前的 DOM 修改已经显示。
    2. 长时间占用主线程会延迟页面绘制和事件响应。
    3. `debugger` 的表现取决于是否接入调试器及断点设置。

    <details>
    <summary>e.g.</summary>

    ```html
    <div id="j-div-1">1</div>
    <div id="j-div-2">2</div>
    <div id="j-div-3">3</div>

    <script>
    const dom1 = document.querySelector('#j-div-1')
    dom1.onclick = () => {
      dom1.innerHTML = 'hello'
      console.log(dom1.innerHTML)  // 能打印出：'hello'

      alert()                      // 观察弹窗出现时是否已显示新文本
    }

    const dom2 = document.querySelector('#j-div-2')
    dom2.onclick = () => {
      dom2.innerHTML = 'hello'
      console.log(dom2.innerHTML)  // 能打印出：'hello'

      debugger                     // 有调试器时可在此暂停
    }

    const dom3 = document.querySelector('#j-div-3')
    dom3.onclick = () => {
      dom3.innerHTML = 'hello'
      console.log(dom3.innerHTML); // 能打印出：'hello'

      (function sleep (ms) {       // 演示主线程被占用的情况，页面会卡住约 3 秒
        ms += new Date().getTime()
        while (new Date() < ms) {}
      }(3000))
    }
    </script>
    ```
    </details>

### 前端「增量」原则
1. 网页通常不用先安装。用户访问到哪一页，浏览器就把那页需要的资源下载到本地运行，这就是「增量下载」。
2. 性能优化主要考虑什么时候下载、下多少、下次能不能复用。

    1. 加载相关：延迟加载、AJAX加载、按需加载、预加载、请求合并压缩等策略。
    2. 缓存相关：缓存更新、缓存共享、非覆盖式更新资源等方案。
    3. 复杂的BigRender、BigPipe、Quickling、PageCache等技术。

### 前端架构
1. [前端架构师需要考虑整个项目的工程化程度](https://www.zhihu.com/question/26187669/answer/140542149)

    工程化做得好不好，看改需求、部署、重构快不快，代码能不能测，出了 bug 能不能复现和定位。需求和接口常变，团队经验也不一样。先解决碰到的具体问题，重复出现再抽公共代码。

    1. **前后端说的是同一件事，字段名却不同**。前端按页面分，后端按业务和数据库分。在接口层把字段转成页面用的名字，下次接口再改，页面不用跟着改。
    2. **多个系统有同一套交互**。复用组件，省开发时间，也能保持风格一致。
    3. **同一业务要上多个端**。PC、微信小程序、微信内 H5、WAP、React Native、Weex、Cordova 可以先共用业务逻辑。PC 和手机交互差别大时，我会分开写界面，即使要多花点时间。
2. <details>

    <summary>哪些能力值得提前规划，免得每次做业务都从头开发？</summary>

    1. 预埋性能上报点，用秒开率、首屏时间对比优化前后。
    2. 监控区分到具体页面的数据
    3. 上报系统（页面级、功能组件级；特殊操作，如：营收）
    4. 与客户端交互方式和协议（互相监听事件、回调）

        一端起草协议，其他端同步生成代码。e.g. 用类似[flutter pigeon](https://pub.dev/packages/pigeon)的方案生成前端、iOS、Android 代码。
    5. 运营活动配置能力，降低活动研发成本

        （类似low-code）以组件维度开发，多个组件可以任意拼接后由运营人员配置发布，支持换肤、配置活动id（后台服务支持）。
    6. 抽奖配置系统，支持配置奖项内容、次数、用户频控、时间频控
    7. 客户端弹窗，按用户特征和展示频次配置投放条件
    8. 用户画像系统
    9. 发布相关的CI/CD，还包含发布内容的版本控制、灰度控制
    10. 开发调试效率
    11. 用户反馈系统（弥补监控）

    >这里对产品、运营不做特别区分。
    </details>

### 前端项目中 文件、依赖库的精简
1. 项目内文件（尤其是根目录文件）

    根目录里常见依赖、Git/SVN、CI/CD、IDE 的配置。先看文件名和谁在读它。流水线配置不明时，查构建任务或问维护人。
2. 删依赖前，查三处。

    1. 项目里搜完整包名，看代码有没有引用。
    2. 看依赖的 `package.json` 里 `bin` 提供了哪些命令。按命令名搜 `scripts` 和脚本文件。
    3. 查根目录配置和 `package.json` 的专用字段。确认不用了，连配置一起删。

    >幽灵依赖。项目直接用 A，却靠 npm 把别的包依赖的 A 提升上来。换个安装布局或删掉间接依赖就会失败。哪个包直接用 A，就在哪个包里声明。

    - 删 `package.json` 的 `scripts` 前，还要确认谁在跑 `npm run 命令`。除了本地开发和项目脚本，依赖库、CI/CD 里的启动和构建任务也可能调用。
