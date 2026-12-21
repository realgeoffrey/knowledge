# 还原设计稿

## 目录
1. [适配布局（与设计师协作思路）](#适配布局与设计师协作思路)
1. [各端还原设计稿方案（响应式方案）](#各端还原设计稿方案响应式方案)

---
### 适配布局（与设计师协作思路）
1. 先和设计师定一个基准宽度。

    >1. 移动端先对齐单位，e.g. 按 iOS 的 375pt、Android 的 360dp 或网页的 375 CSS px 出稿。
    >2. 区分布局宽度与导出图片宽度。e.g. 基准宽度为 375，按 2 倍出图就是 750px。PC 端还要约定画板宽度、内容区最大宽度和两边留白。
2. 页面可用宽度比设计稿宽或窄，哪些固定，哪些跟着变？

    1. 左右布局用 flex。图片等固定宽度，另一边拉伸填满剩余空间。居中和栅格布局也可以用 flex。
    2. 普通页面的 `padding`、`margin`、`border`、`font-size` 和图片尺寸一般固定，大屏另算。
    3. 要按设计稿等比还原，再换算尺寸。

        1. 按比例换算：`稿中长度 × 可用宽度 / 设计稿总宽`。e.g. 750px 宽的稿，120px 的图在 375 CSS px 宽的页面上显示为 60 CSS px。换算过就不用再除以 DPR。
        2. 限制最大放大倍数，e.g. 内容区最宽 480，公式为 `稿中长度 × Math.min(可用宽度, 480) / 设计稿总宽`，375 和 750 两种稿都能用。
        3. 允许小数时保留计算精度。必须按整数分配时，先向下取整，再把余数分给部分项。e.g. 100px 分 3 份可取 33px、33px、34px。

    - [响应式页面解决方案](../HTML+CSS学习笔记/响应式相关.md#响应式页面解决方案)
3. 特殊机型、系统或版本的效果，让设计师单独出稿，或约定好开发时怎么处理。

    1. 弹窗要一屏放下，先看宽高比。横屏、折叠屏展开或屏幕接近正方形时，按宽度放大可能放不下。

        1. 整个弹窗滚动。

            >参考：[Ant Design: modal](https://ant.design/components/modal-cn)实现。
        2. 只让内容区滚动。
        3. 宽高各算一个缩放倍数，取较小的。

            如：`稿中长度 × Math.min(可用宽度 / 弹窗设计宽度, 可用高度 / 弹窗设计高度)`。可用尺寸要先扣掉安全区和预留间距。
    2. 旋转、折叠、分屏后，窗口宽高可能改变。

        1. Web 页面优先让 CSS 随可用空间重新布局。需要 JS 计算时，监听窗口或容器的尺寸变化。
        2. 客户端也可把新的可用尺寸通知前端。若宿主要销毁并重建视图，先考虑如何保留输入内容和滚动位置。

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

    >上面列的是部分机型竖屏时的逻辑宽度，分屏或显示缩放后要看实际窗口。

    e.g. 按 375pt 宽出稿，24pt 的图标给 `@2x`、`@3x` 两份，分别为 48px、72px。UIKit 可用 Auto Layout 约束视图间的关系。
2. Android

    >手机、平板、折叠屏的可用宽度不同，按当前窗口的 dp 宽度适配。

    e.g. 按 360dp 宽出稿，图片给 `1x`、`1.5x`、`2x`、`3x`、`4x`，对应 `mdpi`、`hdpi`、`xhdpi`、`xxhdpi`、`xxxhdpi`。Android View 可用 `ConstraintLayout`，字号通常用 `sp`。

>系统按显示密度选图。Android 缺对应倍图时，会选最匹配的资源再缩放，可能用更高倍图。见 [Android屏幕密度适配](https://developer.android.com/training/multiscreen/screendensities)。

- 用各端的逻辑单位还原布局。若要求跟随宽度等比缩放，再做比例换算。

    1. 微信小程序用 rpx（responsive pixel）。默认屏幕宽 `750rpx`，相当于 CSS 的 `100vw`。
    2. iOS、Android、React Native、Hippy、Flutter（可利用[flutter_screenutil](https://github.com/OpenFlutter/flutter_screenutil)）

        沿用上面的公式，`设计稿中某长度 × 设备视口宽度 / 设计稿总宽`。
    3. 前端页面

        >CSS 的 `px` 不会按视口宽度等比变化，仍可配合媒体查询、flex、grid 做响应式布局。

        rem+vw：[响应式页面解决方案](../HTML+CSS学习笔记/响应式相关.md#响应式页面解决方案)

        - 大屏

            先确定内容区是否要等比放大。需要时可用 rem 或 vw，正文保留可读的字号范围。第三方组件也要检查，通过传参或自定义 class 调整样式。
