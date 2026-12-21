### 原生JS宽高（以横轴为例）

普通块元素的宽度，先看要把哪部分算进去。

| 属性 | 量的是哪一段 |
| --- | --- |
| `clientWidth` | 内容和内边距，扣掉占位的垂直滚动条 |
| `offsetWidth` | 布局边框盒的整数宽度，含内边距、边框和占位的滚动条 |
| `scrollWidth` | 包括横向溢出内容的滚动区域。没溢出时通常等于 `clientWidth` |

e.g. `offsetWidth` 为 220，两边边框各 2，右侧滚动条占 16，则 `clientWidth = 220 - 2 × 2 - 16 = 200`。

这三个属性都返回整数。若要看元素经过 `transform` 后的外接矩形宽度，取 `getBoundingClientRect().width`，结果可以带小数。e.g. 宽度为 220 的盒子单独做 `scale(0.5)`，`offsetWidth` 仍是 220，外接矩形宽度是 110。

- `clientLeft` 通常是左边框宽度。滚动条在左侧且占位时，还要加上它的宽度。
- `offsetLeft` 从 `offsetParent` 的左内边距边缘量到元素第一个布局盒的左边框外缘，忽略 CSS 变换。`body` 和没有布局盒的元素返回 0。其他元素没有 `offsetParent` 时，从初始包含块的原点量。
- `scrollLeft` 可读写。常见的从左往右布局，右滚时增大。从右往左布局，左滚时可能为负。

读布局视口宽度（不含滚动条），标准模式用 `document.documentElement.clientWidth`，怪异模式用 `document.body.clientWidth`。标准模式下，文档的 `document.documentElement.scrollWidth` 至少等于布局视口宽度。

参考：[CSSOM View 规范](https://drafts.csswg.org/cssom-view/#extensions-to-the-element-interface)。
