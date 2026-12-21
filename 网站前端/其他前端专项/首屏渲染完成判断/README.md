### 首屏渲染完成判断
>“首屏好了”指主体看得见、DOM 已更新、图片加载完，还是业务要求的内容全到齐？先定标准。

看首屏最大的候选内容何时绘制，用 [Largest Contentful Paint（LCP）](https://web.dev/articles/lcp)。它记录视口内符合条件的最大图片或文本块何时绘制。e.g. 商品主图是 LCP 元素，主图画出来了，价格接口还没回。要判断「能下单了没」，得单独约定业务就绪条件。

1. 知道哪些业务内容必须就绪

    首屏主体末尾放个标记节点。在 `MutationObserver` 或组件挂载回调里用 `performance.now()` 记录 DOM 更新时间。还依赖异步数据或图片，就等齐再打点。**回调执行了，不能证明像素已经上屏。**
2. 通用估算，分开看 DOM 和图片

    >参考：<https://gitee.com/hoholove/study-code-snippet/blob/master/FIRST_SCREEN_TIME/index.js>

    >节点刚插入时宽高可能为 0，后面才被内容撑开。所以先记候选，布局稳定后再筛一遍。排除不关心的标签、透明和尺寸太小的节点，嵌套节点只算一次。

    1. DOM 什么时候更新？

        1. 页面开始渲染前，用 `MutationObserver` 监听 `document` 的 `childList` 和 `subtree`。回调里筛出首屏候选节点，用 `performance.now()` 记下相对本页时间起点的时刻。
        2. 约定 n 秒后停止观察。只留仍在首屏的节点，取最晚的记录。
    2. 图片什么时候加载完？

        自己创建的图片，先监听 `load`、`error`，再设 `src`。接手已有的 `<img>`，挂好监听还要查 `complete`，避免漏掉已加载的图片。**加载失败也可能是 `true`。** e.g. 对有明确地址和尺寸的商品照片，再看 `naturalWidth` 是否大于 0。同一张只记一次，失败和超时分开报。

        要看解码是否完成，可以等 `img.decode()`，记得处理失败。要看下载何时完成，按 `img.currentSrc` 找资源计时记录。同一 URL 可能有多条，用 `initiatorType`、请求时机核对。缺记录或对不上，标记计时不完整。都能对上才取最晚的 `responseEnd`。这时资源收完了，解码和绘制可能还没结束。[W3C Resource Timing](https://www.w3.org/TR/resource-timing/#resources-included)
