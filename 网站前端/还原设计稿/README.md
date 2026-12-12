# 还原设计稿

## 目录
1. [适配布局（与设计师协作思路）](#适配布局与设计师协作思路)
1. [各端还原设计稿方案（响应式方案）](#各端还原设计稿方案响应式方案)

---
### 适配布局（与设计师协作思路）
1. 先和设计师定一个基准宽度。

    >1. 移动端看设计规范和常见机型，e.g. iOS 375、Android 360，或都用 375。
    >2. PC端，750px或1080px等的设计稿
2. 屏幕比设计稿宽或窄，哪些固定，哪些跟着变？

    1. 左右布局用 flex。图片等固定宽度，另一边拉伸填满剩余空间。居中和栅格布局也可以用 flex。
    2. 普通页面的 `padding`、`margin`、`border`、`font-size` 和图片尺寸一般固定，大屏另算。
    3. 要按设计稿等比还原，再换算尺寸。

        1. 按设计稿和设备视口比例进行换算：`设计稿中某长度 * (设备视口宽度 / 设计稿总宽)`。
        2. 可以设置最大放大倍数，如：`设计稿中某长度 * Math.min(设备视口宽度 / 设计稿总宽, 480 / 375)`
        3. 针对强依赖计算的场景，可以设置向下取整：`Math.floor(设计稿中某长度 * Math.min(设备视口宽度 / 设计稿总宽, 480 / 375))`。

    - [响应式页面解决方案](../HTML+CSS学习笔记/响应式相关.md#响应式页面解决方案)
3. 特殊机型、系统或版本的效果，让设计师单独出稿，或约定好开发时怎么处理。

    1. 弹窗要一屏放下，先看宽高比。横屏、折叠屏展开或屏幕接近正方形时，按宽度放大可能放不下。

        1. 整个弹窗滚动。

            >参考：[Ant Design: modal](https://ant.design/components/modal-cn)实现。
        2. 只让内容区滚动。
        3. 宽高各算一个缩放倍数，取较小的。

            如：`设计稿中某长度 * Math.min(设备视口宽度 / 设计稿总宽, 设备视口高度需要占用量 / 设计稿该内容高度)`
    2. 旋转、折叠后，视口变了要重新渲染。

        1. 客户端通知前端，前端按新宽高重算。
        2. 客户端直接销毁并重建前端视图。

### 各端还原设计稿方案（响应式方案）
><details>
><summary>可参考：<a href="https://www.strerr.com/screen.html">手机屏幕尺寸大全</a></summary>
>
>1. iOS屏幕宽度pt：
>
>    1. 320：iPhone SE(1st)
>    2. 375：iPhone 11 Pro、iPhone 12 Mini、iPhone 13 Mini
>    3. 390：iPhone 14
>    4. 393：iPhone 14 Pro
>    5. 414：iPhone 11 Pro Max
>    6. 428：iPhone 14 Plus
>    7. 430：iPhone 14 Pro Max
>2. Android屏幕宽度dp：
>
>    320、360、392、411、480，还可以在开发者设置里指定屏幕宽度。
></details>

1. iOS

    >iPhone宽度pt：320、375、390、414、428；iPad宽度pt：768+。

    按 375 宽出稿，图片给 `@2x`、`@3x`，用相对布局（flex）。
2. Android

    >各机型的dp总宽度范围很广，主要有：320~480、800+，最多的是360。

    按 360dp 宽出稿，图片给 `1x`、`1.5x`、`2x`、`3x`、`4x`，用约束布局（flex）。

>系统按显示密度选图。Android 缺对应倍图时，会选最匹配的资源再缩放，可能用更高倍图。见 [Android屏幕密度适配](https://developer.android.com/training/multiscreen/screendensities)。

- 设备无关的逻辑像素，能够像素级还原设计稿

    1. 微信小程序用 rpx（responsive pixel）。默认屏幕宽 `750rpx`，相当于 CSS 的 `100vw`。
    2. iOS、Android、React Native、Hippy、Flutter（可利用[flutter_screenutil](https://github.com/OpenFlutter/flutter_screenutil)）

        沿用上面的公式，`设计稿中某长度 × 设备视口宽度 / 设计稿总宽`。
    3. 前端页面

        >px不是响应式。

        rem+vw：[响应式页面解决方案](../HTML+CSS学习笔记/响应式相关.md#响应式页面解决方案)

        - 大屏

            建议宽高、间距、字号都用 rem 或 vw。第三方组件也要检查，通过传参或自定义 class 覆盖样式。
