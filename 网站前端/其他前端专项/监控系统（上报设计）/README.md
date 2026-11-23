### 监控系统（上报设计）
>开源监控系统 [sentry](https://docs.sentry.io/) 支持前端等多种环境。

- 先统一上报口径，尤其是性能指标的起止点和单位。
- 约定异常怎么告警、通知谁。
- 统一日志格式。

    - [前端日志输出规范（Native）](../前端日志输出规范（Native）/README.md)
- 按版本和堆栈聚合相似错误。原始次数、受影响的访问次数、保留的样本数分开记。

    >e.g. 一次打开页面连续报错 20 次，另 99 次打开都正常。错误数是 20，出错的访问占 1%。抽样只留了一条堆栈，也别把错误数算成 1。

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
            3. 按会话或操作分配临时标识，串起相关上报。

                1. 看操作顺序、跨页跳转和热力图。
                2. [rrweb](https://github.com/rrweb-io/rrweb) 记录 DOM 和变化，供回放。采集前屏蔽敏感区域和输入内容，联调时也查一下实际发出的数据。
            4. 业务曝光、点击上报。

            - 关键操作怎么串起来？

                >e.g. 从哪个活动页来 → 点哪个按钮跳转 → 有没有点付费。同一标签页内的同源页面可用 `sessionStorage` 暂存操作标识，完成或超时后清理。关联服务端请求时，保留对应的 [trace ID](../../../工具使用/OpenTelemetry/README.md)。
        3. 错误上报

            1. JS 运行错误

                - 浏览器在 `window` 监听 `error`、`unhandledrejection`。Node.js 只记录致命异常、保留默认退出行为，用 `uncaughtExceptionMonitor`。
                - React 错误边界展示备用界面时顺便上报。异步操作在 `await` 处捕获异常，或给 Promise 加 `.catch()`，别只在启动异步操作的地方套 `try-catch`。
            2. 静态资源加载错误

                在资源元素监听 `error`，或在 window 捕获阶段统一监听。
            3. 接口错误和响应时间

                统一封装请求，分开记网络失败、HTTP 错误和业务失败。e.g. `fetch` 收到 `404` 仍可能正常返回 `Response`，要查 `response.ok`。返回 `200`，还要看业务结果。

            >[白屏问题](../白屏问题/README.md)
        4. 资源监控

            记录 JS、CSS、图片、字体、视频、音频的类型、大小、加载耗时和成败。

            >[`performance.getEntriesByType("resource")`](https://developer.mozilla.org/en-US/docs/Web/API/Performance/getEntriesByType) 取缓冲区已有的计时条目，时间相对 `performance.timeOrigin`。跨源字段可能受 `Timing-Allow-Origin` 限制。资源能不能用，还得看元素的 `load`、`error` 或请求结果。
    2. 实现细节

        1. 上报方式：[`XMLHttpRequest`、`fetch`、`navigator.sendBeacon`、`<img src>`](../../前端内容/基础知识.md#浏览器发起网络请求方式)
        2. 别让监控拖慢业务和首屏。

            1. 加载时机

                1. 在入口脚本前先监听脚本异常、资源加载错误等容易错过的事件。需要记录的路由和请求也要在首次调用前接入。
                2. 先把必要字段存进有长度上限的队列。SDK 异步加载完再处理积压、聚合和发送。晚装的监听器收不到已经触发的 `error`。
            2. 前台按数量或时间分批发。`visibilitychange` 进入 `hidden` 时再发余下的。每条事件用固定 ID，接收端去重。`sendBeacon()` 返回 `true` 只代表浏览器接受入队。客户端记入队失败数，接收端核对实收量。[Beacon](https://www.w3.org/TR/beacon/)

                联调时打开 Network 的 Preserve log，切到别的标签页再回来，再切走一次。看首次隐藏有没有发出、第二次是否只发新事件。用事件 ID 核对接收日志。再测离线和接收失败，确认看板说明缺数怎么算。

            - SDK 出错别影响业务。上报接口从请求监控里排除，免得上报失败又触发上报。
            - 减少上报数据类型，压缩上报数据。
        3. 插件化，功能可拔插，按需加载。
        4. 离线日志

            App 本地保留一份日志。弱网失败等网络恢复再补报，排查单个用户的问题时也可引导上传。
2. 后端

    1. 监控接口错误率、耗时和 QPS。告警写清统计窗口、最小样本数和阈值，附上受影响的版本、路由和时间段。
    2. 微服务的[全链路监控](../../../工具使用/OpenTelemetry/README.md)。顺着一次请求看耗时花在哪个服务、哪次调用。

        ><https://github.com/open-telemetry/docs-cn>

- 结构：

    1. 数据采集
    2. 日志上报
    3. 数据整理、存储、可视化

        1. **指标**算什么？e.g. 时长、比率、次数。多个分组算总错误率，用总失败数除以总请求数，别直接平均各组的错误率。
        2. **维度**按什么分组？e.g. 版本、路由、时间、渠道、设备类型。

        >Elasticsearch、Kibana

>先从统计里找到出问题的页面，再查日志里的堆栈和关键字。真机复现，定位原因后和上下游一起修。
