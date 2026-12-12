### 监控系统（上报设计）
>开源监控系统 [sentry](https://docs.sentry.io/) 支持前端等多种环境。

- 先统一上报口径，尤其是性能指标的起止点和单位。
- 约定异常怎么告警、通知谁。
- 统一日志格式。

    - [前端日志输出规范（Native）](../前端日志输出规范（Native）/README.md)
- 按堆栈聚合相似错误，抽样、去重，标出缺失值和异常值。

    >报错可能短时间集中爆发。重复记录和极端值会拉偏统计，信息不全又没法定位。

1. 前端

    1. 上报内容

        1. 性能分析

            - 文档导航看 `PerformanceNavigationTiming` 的 `responseStart`、`loadEventEnd` 等。业务路由、首屏内容、宿主启动各算各的。[浏览器性能 API 示例](../../前端内容/标准库文档.md#performance) · [首屏渲染完成判断](../首屏渲染完成判断/README.md)
            - 每份文档按同一口径初始化一次 `web-vitals` 的 `onLCP`、`onINP`、`onCLS`。多次进后台或开启 `reportAllChanges`，同一指标可能上报多次。服务端按指标名和 `metric.id` 留最新的完整 `value`，怕乱序就加递增序号。从后退缓存恢复会生成新实例。按版本、路由、设备分组算 p75，标明有效样本数。**没交互就没 INP，别填 0。** [web-vitals 作者文档](https://github.com/GoogleChrome/web-vitals)
            - SPA 单次切页可在支持的浏览器用 web-vitals v6 的 `{ reportSoftNavs: true }`。按 `navigationId`、`navigationURL` 归属，延迟上报时 `location.href` 可能已经是下一页。文档和分段数据分开存。对比升级前后，注明口径、浏览器覆盖率和没识别的路由占比。[Chrome 软导航采集示例](https://developer.chrome.com/docs/web-platform/soft-navigations)
            - `requestAnimationFrame` 间隔能看前台调度抖动，读数受后台节流、屏幕刷新率影响。查掉帧录 Performance 的 Frames 轨道，查慢交互拆开看输入、处理、呈现。[Performance 面板](https://developer.chrome.com/docs/devtools/performance/reference)
        2. 用户行为
            1. PV、UV、访问时段、访问时长

                - SPA 切页成功记一次 PV。自己监听时，片段变化看 `hashchange`，前进后退看 `popstate`。`pushState`、`replaceState` 本身都不触发这两个事件，要在实际切页处记录、去重。
            2. 记录设备、浏览器及语言、活跃时段、页面版本等特征。

                - 按要求脱敏，保证传输安全。
            3. 按 uid 染色（标记），串起同一用户的上报。

                1. 看操作顺序、跨页跳转和热力图。
                2. [rrweb](https://github.com/rrweb-io/rrweb)录屏
            4. 业务曝光、点击上报。

            - 关键操作怎么串起来？

                >e.g. 从哪个活动页来 → 点哪个按钮跳转 → 有没有点付费。像后端做全链路监控一样，压缩后先缓存在 sessionStorage，随下次上报带上。跨页可在 URL 带不含敏感信息的链路标识。
        3. 错误上报

            1. JS代码运行错误

                - 浏览器在 `window` 监听 `error`、`unhandledrejection`。Node.js 只记录致命异常、保留默认退出行为，用 `uncaughtExceptionMonitor`。
                - React的错误边界
                - 异步错误（异步代码内`try-catch`）
            2. 静态资源加载错误

                在资源元素监听 `error`，或在 window 捕获阶段统一监听。
            3. 接口请求的 报错、状态码、响应时间

                封装或拦截请求，统一上报。

            - 合并相似错误信息，过滤异常数据

            >[白屏问题](../白屏问题/README.md)
        4. 资源监控

            记录 JS、CSS、图片、字体、视频、音频的类型、大小、加载耗时和成败。

            >[`performance.getEntriesByType("resource")`](https://developer.mozilla.org/en-US/docs/Web/API/Performance/getEntriesByType) 取缓冲区已有的计时条目，时间相对 `performance.timeOrigin`。跨源字段可能受 `Timing-Allow-Origin` 限制。资源能不能用，还得看元素的 `load`、`error` 或请求结果。
    2. 实现细节

        1. 上报方式：[`XMLHttpRequest`、`fetch`、`navigator.sendBeacon`、`<img src>`](../../前端内容/基础知识.md#浏览器发起网络请求方式)
        2. 别让监控拖慢业务和首屏。

            1. 加载时机

                - 页面先挂一个只存参数的函数。SDK 异步加载完再替换它，补处理之前的调用。

                1. 路由变化、请求等要立即监听的逻辑先加载。
                2. 静态资源监控、性能上报等延后异步加载。
            2. 前台按数量或时间分批发。`visibilitychange` 进入 `hidden` 时再发余下的。每条事件用固定 ID，接收端去重。`sendBeacon()` 返回 `true` 只代表浏览器接受入队。客户端记入队失败数，接收端核对实收量。[Beacon](https://www.w3.org/TR/beacon/)

                联调时打开 Network 的 Preserve log，切到别的标签页再回来，再切走一次。看首次隐藏有没有发出、第二次是否只发新事件。用事件 ID 核对接收日志。再测离线和接收失败，确认看板说明缺数怎么算。

            - SDK 出错别影响业务，必要处用 `try-catch`。
            - 减少上报数据类型，压缩上报数据。
        3. 插件化，功能可拔插，按需加载。
        4. 离线日志

            App 本地保留一份日志。弱网失败等网络恢复再补报，排查单个用户的问题时也可引导上传。
2. 后端

    1. 监控、告警：接口稳定性，错误码、耗时、QPS 的变化。自动扩缩容。
    2. 微服务的 全链路监控（问题链路排障，服务间调用关系）

        ><https://github.com/open-telemetry/docs-cn>

- 结构：

    1. 数据采集
    2. 日志上报
    3. 数据整理、储存、可视化、配置，用户数据追踪系统

        1. **指标**算什么？e.g. 时长、比率、次数。按维度分组后求和、平均等。
        2. **维度**按什么分组？e.g. 性别、年龄、地区、时间、渠道、页面类别。

        >ElasticSearch、Kibana

>先从统计里找到出问题的页面，再查日志里的堆栈和关键字。真机复现，定位原因后和上下游一起修。
