# HTML+CSS学习笔记

>遇到不熟悉的样式问题，可以先把页面简化成能复现问题的最小示例，再借助 AI 分析，用浏览器验证。

## 目录
1. [经验总结](#经验总结)

    1. [渲染性能（rendering performance）](#渲染性能rendering-performance)
    1. [水平居中、垂直居中](#水平居中垂直居中)
    1. [自适应宽度布局](#自适应宽度布局)
    1. [`flex`优雅解决布局、自适应问题](#flex优雅解决布局自适应问题)
    1. [组件样式使用方案（如：React、Vue）](#组件样式使用方案如reactvue)
    1. [样式隔离方案](#样式隔离方案)
    1. [经验技巧](#经验技巧)
    1. [Tips](#tips)
1. [CSS](#css)

    1. [CSS选择器](#css选择器)
    1. [CSS继承](#css继承)
    1. [CSS盒模型](#css盒模型)
    1. [`margin`合并](#margin合并)
    1. [BFC（Block Formatting Context）块级格式上下文](#bfcblock-formatting-context块级格式上下文)
    1. [层叠上下文（stacking context）](#层叠上下文stacking-context)
    1. [媒体查询](#媒体查询)
    1. [块级元素的`width`](#块级元素的width)
    1. [使元素强制表现为`block`的CSS设置](#使元素强制表现为block的css设置)
    1. [换行属性](#换行属性)
    1. [CSS的小数、百分比](#css的小数百分比)
    1. [`em`、`%`](#em)
    1. [`line-height`](#line-height)
    1. [`<img>`的`src`属性](#img的src属性)
    1. [安全区域适配](#安全区域适配)
    1. [滚动条](#滚动条)
    1. [`@font-face`](#font-face)
    1. [`text-align: justify;`](#text-align-justify)
    1. [CSS渐变](#css渐变)
    1. [裁剪属性](#裁剪属性)
    1. [`table-layout`](#table-layout)
    1. [横竖屏切换（模拟手机屏幕旋转）](#横竖屏切换模拟手机屏幕旋转)
1. [HTML + CSS](#html--css)

    1. [禁用`<a>`的鼠标、键盘事件](#禁用a的鼠标键盘事件)
    1. [网页图标favicon的兼容写法](#网页图标favicon的兼容写法)
1. [CSS标准](#css标准)

    1. [选择器类型](#选择器类型)
    1. [CSS变量（CSS Custom properties，CSS variables）](#css变量css-custom-propertiescss-variables)

---
## 经验总结

### 渲染性能（rendering performance）

><details>
><summary>每一帧耗时</summary>
>
>1. 以 60 帧/秒算，一帧只有约 16.67ms（1000ms / 60）。
>2. 刷新率为 120Hz 时，一帧只有约 8.33ms。留给 JS 和渲染的时间还要扣掉浏览器自身的开销。
>3. e.g. 以 60 帧/秒为目标，先试着把 JS 和渲染合计控制在 10ms 左右，再用实际设备测量。
></details>

1. 像素渲染管道：

    `CSS/JS 改动` → `Style（计算样式）` → `Layout（布局）` → `Paint（绘制）` → `Composite（合成）`。

    >这是简化的流程。`requestAnimationFrame` 适合在下一次重绘前更新动画，`requestIdleCallback` 在浏览器有空闲时安排低优先级任务，不能假定每帧都有空闲时间。

    ![浏览器每一帧](./images/one-frame.png)

    1. `CSS/JS`：

        用 CSS（`animation` + `@keyframes`、`transition`）、JS 或 Web Animation API 改变画面。

        >1. CSS 和 JS 都能做动画。性能要看每帧改动哪些属性、影响多少元素，以及能否由合成线程处理。
        >
        >    1. CSS的`animation`相关事件：
        >
        >        `animationstart`、`animationend`、`animationcancel`、`animationiteration`
        >    2. CSS 的 `transition` 相关事件：`transitionrun`、`transitionstart`、`transitionend`、`transitioncancel`。过渡中途取消时不会再触发 `transitionend`。
        >2. 动画就是按顺序**平滑**地改颜色、大小、间距、`transform` 等样式。
    2. `Style`：

        解析样式表得到 CSSOM。计算样式时，浏览器为需要更新的元素匹配规则，按层叠、继承等规则确定各属性的计算值。
    3. `Layout`：

        根据样式和内容计算受影响的盒子的大小和位置。
    4. `Paint`：

        记录背景、文字、图片、边框、阴影等的绘制操作，随后通过栅格化生成像素。大面积或复杂阴影可能很耗时，具体瓶颈要靠测量。
    5. `Composite`：

        各层画完，浏览器按顺序合成一幅画面。

>初次算大小和位置叫 `Layout`，重新算叫 `reflow`。初次绘制叫 `Paint`，重画叫 `repaint`。

2. `reflow`、`repaint`：

    >CSS属性触发reflow、repaint、composite的情况：[CSS Triggers](https://csstriggers.com/)。

    1. `reflow`（重排）：

        动画改了布局，浏览器每帧都要检查哪些元素受影响，重新算大小和位置。

        1. 遇到 reflow，先看 JS 有没有反复读写布局。
        2. 改一个元素可能牵连整棵 DOM 树。
    2. `repaint`（重绘）：

        背景色、阴影、边框颜色等外观变化可能只需重绘。若改变边框宽度，还可能影响布局。

        1. 只改合成属性的元素，可考虑单独放一层。
        2. 浏览器通常只重绘层里失效的区域。
    3. `composite`：

        每次reflow、repaint后浏览器还需要层合并再输出到屏幕上。

    >即使没做动画，读写样式的顺序也会影响性能。浏览器通常会合并多次修改，等到需要布局结果时再计算。
3. 创建 composite layers（层、渲染层、复合层），让 GPU 参与合成。

    >GPU（图形处理器）擅长图形涉及的数学和几何计算，能分担 CPU 的工作。

    1. 提示浏览器把普通元素提升到单独一层

        1. 检查出性能瓶颈后，可在动画前短暂设置 `will-change: transform;`，动画结束后移除。
        2. `transform: translateZ(0);`（hack方式）。

        >这些写法不保证元素会独立成层，还可能改变层叠上下文和定位参照。
    2. 可能单独成层的元素（取决于浏览器实现和设备）：

        1. 使用加速视频解码的`<video>`元素。
        2. 拥有3D（WebGL）上下文或加速的2D上下文的`<canvas>`元素。
        3. 旧浏览器中的 Flash 等插件。
    3. 其他可能影响分层的情况：

        1. `transform 3D`或`perspective`。
        2. 下层兄弟节点已单独成层时，上面的元素即使没设硬件加速样式，也可能为了维持层叠顺序单独成层。
        3. 对自己的`opacity`做CSS动画或使用一个动画变换的元素。
        4. 拥有加速CSS过滤器的元素。
        5. 某个后代节点已单独成层。

    >CSS 的层叠上下文与浏览器合成层不是一一对应的。元素即使单独成层，内容改变时仍可能重绘。
4. 动画优先改下面这些属性

    元素单独成层后，改这些属性有机会只做 composite，省掉 paint。

    1. 位置：`transform: translate(xpx, ypx);`
    2. 缩放：`transform: scale(x, y);`
    3. 旋转：`transform: rotate(xdeg);`
    4. 倾斜：`transform: skew(xdeg,ydeg);`
    5. 透明：`opacity: x;`
5. 渲染性能优化方法：

    >参考：[渲染性能](https://developers.google.com/web/fundamentals/performance/rendering/)。

    1. 优化JS的执行效率

        1. DOM 操作拆成小任务，分几帧做完。
        2. 连续动画期间避免大面积回流、重绘和复杂 JS 计算。
        3. JS 动画用 `requestAnimationFrame`（或 [velocity动画库](https://github.com/julianshapiro/velocity)），少用 `setTimeout`、`setInterval`。
        4. 大量纯计算可放到 `Web Worker`，DOM 读写仍留在主线程。
        5. 多个状态样式一起切换时可改 class，连续变化的值也可直接更新样式。关键是避免在多次写入之间反复读取布局。
    2. 缩小样式计算的范围和降低复杂度

        1. 降低样式选择器的复杂度、提升[选择器性能](#css选择器)。

            ><details>
            ><summary>可以使用基于class的方式，如：BEM</summary>
            >
            >1. `block-name__element-name--modifier-name--modifier-val`（[CSS-Tricks: BEM 101](https://css-tricks.com/bem-101/)）
            >2. `block-name__element-name_modifier-name_modifier-val`（[bem.info naming](https://bem.info/en/methodology/naming-convention/)）
            ></details>
        2. 少让无关元素跟着重算样式，元素越多，计算量越大。
    3. 避免大规模、复杂的layout与reflow

        1. 避免强制同步布局

            >强制同步布局（forced synchronous layouts）：使用JS强制浏览器提前执行layout。

            **先读后写**。先批量读属性，尽量复用上一帧的布局结果，再统一改样式、类名。

            ><details>
            ><summary>e.g.</summary>
            >
            >```js
            >const items = document.querySelectorAll('.item');
            >const panel = document.querySelector('.panel');
            >
            >// bad：前一项改了宽度，下一次读 offsetWidth 时可能被迫重新布局
            >items.forEach(item => {
            >    item.style.width = panel.offsetWidth + 'px';
            >});
            >
            >// good：假设各项用同一宽度，且它们的变化不应影响测量值
            >const width = panel.offsetWidth;
            >items.forEach(item => {
            >    item.style.width = width + 'px';
            >});
            >```
            ></details>
        2. 避免布局抖动

            >布局抖动（layout thrashing）：快速多次进行强制同步布局。
        3. 新增一批节点时，可在文档外组织好后一次插入。临时隐藏再显示也会影响布局，要留意焦点和滚动位置。
        4. `position: absolute/fixed;` 脱离普通流，可减少回流影响。
        5. 用 [`flex`](./弹性盒子（Flexbox）.md) 等原生布局代替 JS 反复测量和设宽，具体耗时用实际页面比较。
    4. 简化绘制的复杂度、减小绘制区域

        合理划分层，动静分离，可避免大面积重绘。
    5. 优先使用层（composite layers）来统一操作动画，并控制层数量

        先在 Performance 中看动画每帧做了什么。

        1. 只需移动、缩放或淡入淡出时，优先尝试 `transform`、`opacity`。
        2. 若确实需要提前准备合成层，再考虑给少量动画元素加 `will-change`。
        3. 避免滥用层提升、避免创建过多层（更多的层需要更多的内存和更复杂的管理）。
        4. 3D 硬件加速可能让 Chrome 多建层。试着调整 `z-index`，看能否减少多余的层。
    6. 根据交互选择[函数防抖或节流](../JS学习笔记/README.md#函数防抖函数节流)。

        >滚动会触发高频率重新渲染，scroll事件的处理函数也会被高频率触发。

        1. 避免使用运行时间过长的事件处理程序，它们会阻塞页面的滚动渲染。
        2. 输入停顿后再搜索可用防抖，滚动过程中隔一段时间更新统计可用节流。
        3. 要跟随滚动更新画面，可记录最新位置，在 `requestAnimationFrame` 中统一写样式。回调和滚动事件可能同频，单靠它不能把更新频率降到每 100ms 一次。
6. 经验：

    1. 追查性能问题、优化动画时：
        1. 打开**Layer Borders**、**Paint Flashing**选项；
        2. 使用Chrome [Performance](https://developers.google.com/web/tools/chrome-devtools/evaluate-performance/timeline-tool)工具检查。
    2. 优先在目标用户中性能较低的设备上调试。

        1. 逐步移除样式和嵌套结构，用真机定位问题。旧机型中，旋转变换和内嵌滚动同时出现时尤其要检查触摸和裁剪区域。
        2. 有些低版本机型会有类似ie6的CSS问题，包括**CSS3的厂商前缀（`-webkit-`等）**、**层叠关系（`z-index`）**，并且要更注意**渲染性能（层产生）**。
    3. 字体模糊、抖动或图像有锯齿时，先检查图片分辨率、页面缩放和元素最终位置，再比较分层前后的效果。
    4. `transform: translate()` 的位移落在设备像素之间时，文字、细线可能模糊，百分比位移也可能产生小数。
    5. <details>

        <summary>制作动画，最好从设计师那里获得 动画demo + 动效参数文档（对象、变化属性、时机时长、缓动函数）。</summary>

        ![动效参数文档](./images/motion-design-parametric-document-1.png)

        >一份清晰的标注文档，能将动效的细节参数跟开发更好的明确下来；开发也能够减少动画流程记忆，加快动画开发效率。

        </details>

    - Windows 给 `微软雅黑` 等字体做 Hint 时，可能出现模糊、笔画高低不平。[如何在 Windows 上享受更棒的字体渲染  | 实用技巧](https://sspai.com/post/52557)

        我曾用替换字体、调大字号或取消粗体来改善显示。具体字号还受字体版本、系统缩放和渲染方式影响。

        >**分辨率低**或**字太小**时，Windows 用 Hint 调整笔画，让字更清楚。
        >
        >是否调整要看字体里的 GASP 表。表不完善，反而可能调错。

### 水平居中、垂直居中
>以下按横排文字、Flex 主轴为 `row` 举例。垂直居中要留出可分配的高度，e.g. 父级设 `height: 120px`。绝对定位的子级不会撑开父级。`left: 50%`、`top: 50%` 相对包含块，`translate(-50%, -50%)` 通常相对元素自身的边框盒。
1. 水平居中

    1. 内容宽度确定

        ```css
        .son {
            width: 200px;
            margin: 0 auto;
        }
        ```
    2. 内容宽度不确定

        1. 父级`display: flex; justify-content: center;`；或父级`display: flex;`，单子级`margin: 0 auto;`。

            >兼容ie11+。

            ```scss
            .father {
                display: flex;
                justify-content: center;
            }

            /* 或 */

            .father {
                display: flex;

                .son {  /* 单子级的margin左右占满父级 */
                    margin: 0 auto;
                }
            }
            ```
        2. 子级`display: table; margin: 0 auto;`。

            >兼容ie8+。

            ```css
            .son {
                display: table;
                margin: 0 auto;
            }
            ```
        3. 父级`position: relative;`，子级`position: absolute; left: 50%; transform: translateX(-50%);`。

            >兼容ie9+。

            ```scss
            .father {
                position: relative;

                .son {
                    position: absolute;
                    left: 50%;
                    transform: translateX(-50%);
                    -ms-transform: translateX(-50%);
                }
            }
            ```
        4. 父级`text-align: center;`，子级`display: inline-block;`。

            ```scss
            .father {
                text-align: center;
                font-size: 0;

                .son {
                    display: inline-block;
                    *display: inline;
                    *zoom: 1;

                    font-size: 16px; /* 父级字号为 0，这里恢复文字大小 */
                }
            }
            ```
2. 垂直居中

    1. 内容高度确定

        父级`position: relative;`，子级`position: absolute; top: 50%; margin-top: 负一半高度;`。
    2. 内容高度不确定

        1. 父级`display: flex; align-items: center;`。

            >兼容ie11+。

            ```scss
            .father {
                display: flex;
                align-items: center;
            }
            ```
        2. 父级`display: table-cell; vertical-align: middle;`，子级`display: inline-block;`。

            ```scss
            .father { /* （为兼容低版本ie）不能是float或absolute，可以在外嵌套float或absolute */
                display: table-cell;
                vertical-align: middle;

                /* ie6/7需要：height/font-size = 1.14 */
                *height: 114px;
                *font-size: 100px;

                .son {  /* （为兼容低版本ie）必须是行内元素 */
                    display: inline-block;
                    *display: inline;
                    *zoom: 1;
                    /*vertical-align: middle;*/
                }
            }
            ```

            [CodePen demo](https://codepen.io/realgeoffrey/pen/RXoEyW)
        3. 父级`position: relative;`，子级`position: absolute; top: 50%; transform: translateY(-50%);`。

            >兼容ie9+。

            ```scss
            .father {
                position: relative;

                .son {
                    position: absolute;
                    top: 50%;
                    transform: translateY(-50%);
                    -ms-transform: translateY(-50%);
                }
            }
            ```
        4. 辅助参考元素`display: inline-block; vertical-align: middle; height: 100%;`，子级`display: inline-block; vertical-align: middle;`。

            1. 伪元素：

                >兼容ie8+。

                ```scss
                .father {
                    height: 120px;
                    font-size: 0;

                    &:before {
                        content: "";
                        display: inline-block;
                        vertical-align: middle;
                        height: 100%;
                    }
                    .son {
                        display: inline-block;
                        vertical-align: middle;

                        font-size: 16px;
                    }
                }
                ```
            2. 额外元素：

                ```html
                <style>
                    .father {
                        height: 120px;
                        font-size: 0;
                    }
                    span {
                        display: inline-block;
                        *display: inline;
                        *zoom: 1;
                        vertical-align: middle;
                        height: 100%;
                    }
                    .son {
                        display: inline-block;
                        *display: inline;
                        *zoom: 1;
                        vertical-align: middle;

                        font-size: 16px;
                    }
                </style>

                <div class="father">
                    <span></span>
                    <div class="son">垂直居中</div>
                </div>
                ```
3. 水平、垂直居中

    1. 内容高度、宽度确定

        父级`position: relative;`，子级`position: absolute; top: 50%; left: 50%; margin-top: 负一半高度; margin-left: 负一半宽度;`。
    2. 内容高度、宽度不确定

        1. 父级`display: table-cell; text-align: center; vertical-align: middle;`，子级`display: inline-block;`。

            ```scss
            .father {
                display: table-cell;
                text-align: center;
                vertical-align: middle;

                /* ie6/7需要：height/font-size = 1.14 */
                *height: 114px;
                *font-size: 100px;

                .son {
                    display: inline-block;
                    *display: inline;
                    *zoom: 1;
                    /*vertical-align: middle;*/
                }
            }
            ```
        2. 父级`position: relative;`，子级`position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);`。

            >兼容ie9+。

            ```scss
            .father {
                position: relative;

                .son {
                    position: absolute;
                    top: 50%;
                    left: 50%;
                    transform: translate(-50%, -50%);
                    -ms-transform: translate(-50%, -50%);
                }
            }
            ```
        3. 父级`display: flex; justify-content: center; align-items: center;`。

            >兼容ie11+。

            ```css
            .father {
                display: flex;
                justify-content: center;
                align-items: center;
            }
            ```

### 自适应宽度布局
1. [`flex`实现](./弹性盒子（Flexbox）.md#flex布局实践)
2. <details>

    <summary><code>float</code></summary>

    >先排左右浮动栏，中间栏仍在普通流中，用左右 `margin` 给浮动栏留位置。下面统一假设左栏宽 120px、右栏宽 180px，外层用 [clearfix](./实现具体业务.md#清除浮动) 包住浮动。

    1. 中间内容自适应，两边固定（中间栏在 DOM 中排最后）

        ```html
        <style type="text/css">
            .float-l {
                float: left;
                _display: inline;
                width: 120px;
            }
            .float-r {
                float: right;
                _display: inline;
                width: 180px;
            }
            .middle {
                margin-left: 120px;
                margin-right: 180px;
            }
        </style>

        <div class="clearfix">
            <div class="float-l">左边内容</div>
            <div class="float-r">右边内容</div>
            <div class="middle">中间内容</div>
        </div>
        ```

        >中间栏放在两个浮动栏之后。若给中间栏加 `clear: both`，它就会排到两栏下方。
    2. 中间内容自适应，两边固定（中间栏在 DOM 中排最前）

        >所谓的「双飞翼布局」。

        ```html
        <style type="text/css">
            .middle-out,
            .float-l,
            .float-r {
                float: left;
                _display: inline;
            }
            .middle-out {
                width: 100%;
            }
            .middle-in {
                margin: 0 180px 0 120px;
            }
            .float-l {
                width: 120px;
                margin-left: -100%;
            }
            .float-r {
                width: 180px;
                margin-left: -180px;
            }
        </style>

        <div class="clearfix">
            <div class="middle-out">
                <div class="middle-in">
                    中间内容
                </div>
            </div>
            <div class="float-l">左边内容</div>
            <div class="float-r">右边内容</div>
        </div>
        ```

        >中间外层占满一行，左栏用 `-100%` 退回行首，右栏用自身宽度的负值贴到行尾。内层左右留出两栏的宽度。视口太窄时还要考虑改成上下布局。
    3. 中间与两边内容都自适应

        ```html
        <style type="text/css">
            .float-l {
                float: left;
                _display: inline;
            }
            .float-r {
                float: right;
                _display: inline;
            }
            .middle {
                display: table-cell;
                *display: inline-block;
                width: 9999px;
                *width: auto;
            }
        </style>

        <div class="clearfix">
            <div class="float-l">左边内容</div>
            <div class="float-r">右边内容（没有足够空间则整体换行）</div>
            <div class="middle">中间内容（没有足够空间则整体换行）</div>
        </div>
        ```

        >两侧宽度由内容决定，中间栏放最后，利用表格单元格占据剩余空间。若内容的最小宽度已经放不下，可能整体换到下面。
    </details>
3. `table`（legacy）

    父级 `display: table; width: 100%;`，子级 `display: table-cell;`。自动表格布局还要考虑各列内容的最小宽度。

### [`flex`](./弹性盒子（Flexbox）.md#flex语法)优雅解决布局、自适应问题
1. 不使用`flex`导致不方便处理的问题：

    1. 栅格系统
    2. [自适应宽度布局](#自适应宽度布局)
    3. [水平居中、垂直居中](#水平居中垂直居中)

        >[图标和文字并排垂直水平居中](./实现具体业务.md#图标和文字并排垂直水平居中)
    4. [粘性页脚](./实现具体业务.md#粘性页脚)
    5. [多列等高](./实现具体业务.md#多列等高)
2. `flex`具体解决方案：[`flex`布局实践](./弹性盒子（Flexbox）.md#flex布局实践)。

### 组件样式使用方案（如：React、Vue）
除了引入.css文件（或CSS预处理器文件）之外，其他支持：

1. 局部作用域、CSS类模块：[css modules](https://github.com/css-modules/css-modules)

    >可以与CSS预处理器配合使用。

    构建时给类名加上组件独有的标记，避免污染全局。也能写全局样式，或用 composition 组合其他类。
2. CSS in JS/CSS-in-JS方案：

    在 JS 中定义样式。具体方案可能在运行时插入样式，也可能构建时提取为 CSS 文件。

    1. [styled-components](https://github.com/styled-components/styled-components)

        用带样式的组件包装 HTML 元素或已有组件，生成类名并应用对应样式。
    2. [emotion](https://github.com/emotion-js/emotion)
    3. 直接使用内联样式也很常见，e.g. React 写 `<div style={styles.div1} />`，Vue 写 `<div :style="stylesDiv"></div>`，两处都可传样式对象。
3. 原子化CSS（Atomic CSS）：[tailwindcss](https://github.com/tailwindlabs/tailwindcss)、[unocss](https://github.com/unocss/unocss)

    将常用样式做成工具类，组合类名完成布局。一个类可设置一个或多个相关属性。

>随着CSS发展，比如嵌套、`&`等已经在原生CSS支持了，可能简单的情况下不需要CSS预处理器。

### 样式隔离方案
1. 利用命名规则避开冲突。是约定规则，容易出纰漏。

    1. BEM（以及变种）
    2. Sass/Less/Stylus等CSS预处理器

        用嵌套写出带父级限定的选择器。预处理器本身不会隔离同名类。
2. 通过构建工具或运行时生成标识

    1. CSS Modules

        通过编译生成不冲突的hash类名。
    2. CSS in JS

        根据具体方案生成类名或插入样式。全局选择器和可继承的属性仍可能影响组件。
    3. vue scoped

        编译时给节点和对应选择器加标记，如 `<div class="a" data-v-039c5b43>`、`.a[data-v-039c5b43] {}`。子组件根节点还会受父组件的 scoped 样式影响。
3. 浏览器原生支持

    1. Shadow DOM

        外部的普通选择器不能直接匹配影子树内部节点。`color` 等可继承属性和默认继承的 CSS 自定义属性仍可从宿主传入。
    2. `<iframe>`

        有独立的文档和样式表，父页面的样式可设置 `<iframe>` 元素本身，不会直接选择其文档内部的节点。

### 经验技巧
1. 命名间隔

    >`-`短横线隔开式（kebab-case）、小驼峰式（camelCase）、大驼峰式（PascalCase）、`_`。

    1. HTML的class和id：`-`。
    2. 图片命名：`_`。
    3. 其他文件（除了.vue组件文件）：`-`。
    4. JS相关：

        1. JS的变量和函数：小驼峰式（构造函数：大驼峰式）。
        2. .vue组件文件：大驼峰式或`-`（且需要2个以上单词）。

            >页面文件（如：nuxt的pages）：按照路由访问命名（习惯用`-`）。
2. 大小写

    1. CSS 普通属性名和预定义关键字通常不区分 ASCII 大小写。

        >字符串和作者自定义的名字要分别看。e.g. `content: "A"` 与 `content: "a"` 显示不同，`@keyframes` 名称也区分大小写。
    2. CSS选择器：

        1. HTML 元素的标签名、属性名通常不区分 ASCII 大小写。
        2. 标准模式下，类名、ID 和 `data-*` 的属性值区分大小写。属性选择器可用 `[data-mode="abc" i]` 忽略 ASCII 大小写。
    3. CSS变量：区分大小写。
    4. HTML标签：不区分大小写。
    5. HTML标签的属性名和属性值：

        1. 属性名不区分大小写；

            >自定义属性的属性名也不区分大小写。
        2. 属性值看具体定义。e.g. `type="TEXT"` 和 `type="text"` 对 `<input>` 等价。
        3. `class`、`id`、`data-*` 等属性值区分大小写。
    6. JS相关：

        1. 在 HTML 文档的 HTML 元素上，`getAttribute()` 等会把属性名转换成 ASCII 小写。SVG、XML 要另看。
        2. JS 属性名区分大小写，e.g. `input.readOnly` 对应 HTML 的 `readonly` 属性。

3. 引号使用

    1. HTML 属性值习惯用双引号。省略时值不能为空，也不能含空白、引号、反引号、`=`、`<`、`>` 等字符。
    2. CSS 按属性的语法写。e.g. `content: "展开";` 的文本要加引号，`font-family: "Open Sans", sans-serif;` 中字体族名可加引号，通用族名 `sans-serif` 不加。
    3. JS代码的字符串：

        单引号`'`
4. CSS命名规范

    1. BEM（以及变种）

        1. `block-name__element-name--modifier-name--modifier-val`
        2. `is-状态`

        >1. `--modifier`：仅包括多种外观的不同样式，如：size、type、color、font。
        >2. `is-状态`：仅包括JS控制状态显示的不同样式，如：active、disabled、show。

        - `j-`：仅给JS使用的选择器，意味着不会有样式添加到这个选择器上。

        >其他CSS模块化理论：OOCSS、SMACSS。
    2. <details>

        <summary><del>已过时的方案</del></summary>

        1. 布局`.g-`（grid）

            将页面分割为几个大块的布局，一般来说是页面最外层的类名。
        2. 模块`.m-`（module）

            可重复使用的较大的整体。
        3. 元件`.u-`（unit）

            不可再分的较为小巧的个体，通常被重复用于各种模块中。
        4. 状态`.z-`（zhuangtai）

            为状态类样式加入前缀，统一标识，方便识别，只作为后代选择器使用（如：`.z-hover`或`.z-active`）。
        5. 样式区分`.i-`（icon）

            同一批内容的不同样式（如：仅背景不同的几个按钮），可以用`.i-1`、`.i-2`区分样式。

            >若在模块上，则可以使用**选择器扩展**而不加前缀`.i-`，如：`.m-xxx`扩展内容`.m-xxx-1`、`.m-xxx .btn`扩展内容`.m-xxx .btn-1`。
        6. JS功能`.j-`（JS）

            仅作为JS锚点使用，不添加任何CSS样式。

        >- 皮肤`.s-`（skin）
        >
        >    把皮肤型的样式抽离出来。
    </details>
5. 经验

    1. （标签）语义化：让机器可以读懂内容

        >先用纯HTML标签语义化结构，再加入CSS满足样式，最后加入交互。

        1. 去掉或丢失样式能够让页面呈现出清晰的结构。
        2. 标题、正文、导航等语义有助于搜索引擎理解页面结构。
        3. 方便其他设备解析（如：屏幕阅读器、盲人阅读器、移动设备）以特殊方式渲染网页。
        4. 便于团队开发和维护，更具可读性、减少差异化。
    2. 嵌套看 HTML 的内容模型。e.g. 在允许放 `<div>` 的位置，`<a href="…">` 可以包住 `<div>`，但不能再嵌套 `<a>`、按钮等交互内容。把元素设成 `display: block` 也不会改变这些规则。
    3. 用父节点的class去管理子节点。
    4. 移动端给按钮留足可点击区域和间距，避免图标看得见却点不中。
6. CSS编码规范

    绝大部分同意 [fex-team:styleguide](https://github.com/fex-team/styleguide/blob/master/css.md#css编码规范)。

    >可以设置为IDEs的**Reformat Code**的排版样式。
7. CSS注释方式

    CSS 注释用 `/* … */`。下面的旧做法把说明写进伪元素，会占用 `::before`，也会作为样式参与解析。

    ```css
    :root:before {
      content: "author: 重构; design: 设计师; update: 更新时间;";
      display: none;
    }
    ```

### Tips
1. 限定布局宽度，让内容决定布局高度。
2. `<a target="_blank">`新开页面，能不能通过`window.opener`拿到原窗口？

    1. 现代浏览器默认带有`rel="noopener"`的效果，新页面中`window.opener === null`。需要保留这种联系时，可以显式写`rel="opener"`。
    2. `window.open(地址, '_blank')`默认会保留`opener`。要断开这层联系，写`window.open(地址, '_blank', 'noopener')`。

    ><details>
    ><summary>以前用Chrome任务管理器看的进程分配（未显式设置rel）</summary>
    >
    >![Chrome任务管理器图](./images/chrome-task-1.png)
    >
    >2个页面是否在同一个进程，由浏览器决定，不能根据有没有`opener`来判断。
    ></details>
3. 若还希望浏览器跳转时不带上来源地址，用`rel="noreferrer"`或`window.open(地址, '_blank', 'noreferrer')`。

    >包含`noopener`的效果，另外HTTP请求不发送`Referer`，新页面的`document.referrer`为`''`。
4. （SEO）对不想宣传的链接，在`<a>`中添加`rel="nofollow"`。

    ><details>
    ><summary>如何标记付费链接、用户发布的链接等</summary>
    >
    >1. 评论、论坛等用户生成的链接可标 `rel="ugc"`。
    >2. 广告或付费链接优先标 `rel="sponsored"`。
    >3. `nofollow` 是给搜索引擎的提示。目标页面仍可能通过其他入口被发现，不能靠它阻止收录。
    ></details>
5. 404和5xx错误需要制作页面。
6. 普通非替换浮动元素的 `width: auto` 按收缩适应宽度计算（shrink-to-fit）。可近似理解为 `min(max(最小内容宽度, 可用宽度), 最大内容宽度)`，不能只看某个子节点的宽度。

    >旧版 IE 处理浮动、长单词和 `hasLayout` 时可能有差异。
7. `inline`、`inline-block` 之间的缝，常是标签间的空白符按字号占了宽度。

    1. 要保持横排又不留空白，可让父级 `display: flex` 或去掉标签间的空白符。
    2. 也可给父级设 `font-size: 0`，子级再恢复字号，注意文字和 `em` 尺寸也会受影响。
8. 加载 CSS 文件时，不一定马上请求里面所有背景图。

    浏览器通常等元素用到对应的 `background` 才请求图片。预加载、缓存和隐藏方式都会影响请求，不能凭它判断用户是否看到了背景。
9. 复杂内容按需创建，减少初始页面中参与布局和交互的节点：

    1. `<script type="text/template"></script>`
    2. `<template></template>`，需要时克隆 `template.content` 再插入页面。模板内容已解析，只是尚未显示。
    3. `<textarea style="display:none;"></textarea>`
10. WAP 等支持伪元素的页面，用 `:before/after` 加装饰，少写标签。
11. `content` 可放装饰性的符号。按钮名、`展开/收起`、`楼主` 等有实际含义的文字写在 HTML 里，避免样式失效或辅助技术读不到。
12. 单选`<input type="radio">`、多选`<input type="checkbox">`按钮开关自定义样式：

    用 `<label>` 的 `for` 关联 `<input>` 的 `id`。点击 label 就能切换选中状态。可用 `appearance: none` 自绘外观，或视觉隐藏原控件，用 `input:checked + 兄弟节点` 画选中样式。保留键盘焦点和 `:focus-visible` 提示。
13. 输入框只填数字，先区分“数字串”和“数值”：

    1. 验证码等要保留前导 0：`<input type="text" inputmode="numeric" pattern="[0-9]+" required>`。前者提示键盘类型，`pattern` 参与校验，不会阻止粘贴。
    2. 需要做加减运算：`<input id="amount" type="number" min="0" max="100" step="0.01" required>`。这个类型不支持 `pattern`，可用 `valueAsNumber` 读取数值。
    3. <details>

        <summary>e.g. 离开输入框时将数值限制在 0～100，保留两位小数（jQuery）</summary>

        ```js
        $('#amount').on('change', function () {
            const value = this.valueAsNumber;
            if (!Number.isFinite(value)) return; // 空值等由表单校验提示

            const amount = Math.max(0, Math.min(value, 100));
            this.value = amount.toFixed(2);
        });
        ```
        </details>
14. `<datalist>`为`<input>`的输入值添加建议（`<input>`的`list`绑定`<datalist>`的`id`）

    <details>
    <summary>e.g.</summary>

    ```html
    <input list="标记"/>
    <datalist id="标记">
      <option value="建议值1">
      <option value="建议值2">
    </datalist>
    ```
    </details>
15. 旧项目中 Android 2.3 若有渲染问题，可试着给出错节点加 `position: relative` 并比较效果。这是特定版本的排查手段。
16. 避免：

    1. 图片按显示尺寸和 DPR 选取合适的分辨率，避免把很小的位图强行放大。
    2. 避免无必要的 `<iframe>`，嵌入文档和子资源有额外开销。是否可缓存还要看响应头等条件。
17. 超出内容区域的内容：

    1. 用绝对定位把内容设置在外部

        若只需显示区域内的部分，可让包裹容器同时设 `position: relative; overflow: hidden;`，让绝对定位的子级相对它定位并接受裁剪。
    2. ~~大背景模式~~
18. `CSS.supports('display', 'grid')` 或 `CSS.supports('(display: grid)')` 判断浏览器是否接受某个声明，实际布局还要结合上下文。

    >`CSS.supports('--变量名', '非空任意值')`可判断是否支持CSS变量。
19. 切图时`<img>`外嵌套一层标签，好应对可能要在图片上添加东西的需求。
20. 透明的空`<div>`也能触发鼠标事件。e.g. 在按钮上面盖一层透明的`<div>`，看得到按钮，点到的却是`<div>`。

    >点不动时，先看下节点有没有宽高，再用`document.elementFromPoint(e.clientX, e.clientY)`看下点到了谁。若上面那层仅做展示，可以给它设置`pointer-events: none;`。
21. 为什么 `border` 能画三角形？把盒子的 `width`、`height`、`padding` 都设成0，边框内沿就缩成一个点。e.g. 四边都给10px实线，只让上边有颜色，其他三边透明，就得到一个尖朝下的三角形。

    某些边设为`border-width`不为`0`、`border-right-color`为`transparent`可以制造一些形状。
22. CSS的阴影相关属性

    | 属性 | 适用对象 | 跟随透明度 | 多重阴影 | 内部阴影 |
    |---|---|---|---|---|
    | `box-shadow` | 任何元素 | ❌ | ✅ | ✅`inset` |
    | `text-shadow` | 文本内容 | ❌ | ✅ | ❌ |
    | `filter: drop-shadow()` | 元素及其渲染内容 | ✅ | 可串联多个函数 | ❌ |

    **盒子轮廓用 `box-shadow`，透明图片等要跟随不透明部分的形状时用 `filter: drop-shadow()`。** 串联的滤镜依次作用，后一个也会处理前一个产生的阴影。
23. 视口里**增删节点**时，浏览器可能自动调整滚动位置，尽量让顶部内容留在原位。
24. 若 `position: fixed` 的后代以视口为包含块，中间祖先的 `overflow: hidden` 通常裁不到它。祖先建立固定定位包含块后，裁剪关系也会改变。

    只想按指定形状裁剪，可试 `clip-path`，还要检查是否影响其他后代和层叠顺序。
25. `position: fixed` 通常相对视口定位。祖先的以下属性取非 `none` 值时，定位参照可能换成该祖先。

    1. `transform`
    2. `filter`
    3. `perspective`（`-webkit-perspective`）
26. `position: absolute`超出浏览器可能导致Android出现滚动条（虽然不能滚动）

    尝试用`position: fixed`替代。
27. 字体高度抖动

    可能和设置在父级的`line-height`有关，尝试把`line-height`改到设置在包裹文字的节点。
28. （针对某些iOS机型，）`animation`和`transition`两种动画方式共用有兼容问题
29. `<label>` 关联 `<input>` 后，点击 label 默认聚焦或激活 input。用 `preventDefault` 可取消。

    >[MDN：label](https://developer.mozilla.org/zh-CN/docs/Web/HTML/Element/label)
30. 当`<a>`元素没有文本值但`href`属性有链接时显示链接：`a[href^="http"]:empty::before { content: attr(href); }`

---
## CSS

### CSS选择器
1. 权重

    1. 选择器权重（specificity）。先看声明的来源、重要性和层叠层等，再比较选择器权重。以下按权重从低到高列出：

        >比较时依次看 ID 数、类等的数量、元素等的数量。前一项相等才比后一项，不向前进位。旧版浏览器出现过[计数溢出的反例](http://www.zhangxinxu.com/wordpress/2012/08/256-class-selector-beat-id-selector/)。

        1. **1级**：

            元素选择器（type selectors）、伪元素选择器（pseudo-elements）。
        2. **2级**：

            类选择器（class selectors）、伪类选择器（pseudo-classes）、属性选择器（attribute selectors）。
        3. **3级**：

            ID选择器（ID selectors）。

        - 通配符 `*` 和组合符（空格、`>`、`+`、`~`）不增加权重。逗号分隔的选择器列表，按实际匹配的选择器中权重最大的算。
        - `:is()`、`:not()`、`:has()` 本身不加权重，取参数里权重最大的选择器。e.g. `a:not(#home, .active)` 是 `(1, 0, 1)`。`:where()` 连参数一起算作 0。
        - `style` 属性里的普通声明优先于作者样式表里的普通声明。`!important` 改变的是声明的重要性，不给选择器加权重。
    2. 原则：

        1. 对同一元素的同一属性，先排除不匹配的规则。以同一文档里的作者样式表为例，暂不考虑动画和过渡：

            1. 重要声明优先于普通声明。
            2. 看 `@layer`。普通声明中，后声明的层优先，未分层的优先于分层的。重要声明的层顺序相反。
            3. 同一层里，应用**选择器权重大的**。权重相等时，若用了 `@scope`，再比较到作用域根的距离。最后才看**样式表中的出现顺序**，靠后的胜出。

            - 常见误区：

                1. 普通后代选择器中，祖先离目标元素近，不会因此有更高的优先级。

                    ><details>
                    ><summary>e.g.</summary>
                    >
                    >```html
                    ><style>
                    >    /* 权重相同，仅取决于样式的文档顺序 */
                    >    .a p {color: red;}
                    >    .b p {color: blue;}
                    >
                    >    /* `body h1`与`html h1`权重相同，仅取决于样式的文档顺序 */
                    ></style>
                    >
                    ><div class="a">
                    >    <div class="b">
                    >        <p>.a -> .b -> p(blue)</p>
                    >    </div>
                    ></div>
                    ><div class="b">
                    >    <div class="a">
                    >        <p>.b -> .a -> p(blue)</p>
                    >    </div>
                    ></div>
                    >```
                    ></details>
                2. 外部样式表与 `<style>` 的先后，看文档中 `<link>` 和 `<style>` 的排列。

                    >比较出现顺序时，不看 CSS 文件下载完成的时间，也不看样式标签离目标元素有多近。
        2. 优先级基于形式，而不是结果。

            >e.g. `[id=foo]`依然是属性选择器优先级（2级），而不是~~ID选择器优先级（3级）~~。
        3. 继承的值不与直接作用在子元素上的声明竞争。父级 `color` 即使有 `!important`，子级自己指定的普通 `color` 仍能生效。

            ><details>
            ><summary>e.g.</summary>
            >
            >```html
            ><style>
            >  #parent {
            >    color: red !important;
            >  }
            >  .son {
            >    color: blue
            >  }
            ></style>
            >
            ><div id="parent">
            >  parent(red)
            >  <div class="son">
            >    son(blue)
            >  </div>
            ></div>
            >```
            ></details>
2. 性能

    >CSS选择器对性能的影响源于**浏览器匹配选择器和文档元素时所消耗的时间**。

    1. 许多选择器可按**从右向左**理解匹配过程。

        1. 只要当前选择符的左边还有其他选择符，样式系统就会继续向左移动，直到找到和规则匹配的元素或因为不匹配而退出。
        2. e.g. `.card > p` 可先找 `p`，再检查父元素是否有 `card` 类。最右侧的选择器会影响候选数量。

        >从右往左匹配，能更早排除不符合的节点。[Stack Overflow: Why do browsers match CSS selectors from right to left?](https://stackoverflow.com/questions/5797014/why-do-browsers-match-css-selectors-from-right-to-left)
    2. 不同选择器没有跨页面、跨浏览器通用的性能排名。要看候选元素数量、DOM 结构、样式失效范围等。

        >只需匹配直接子级时用 `>`。若样式重算确实耗时，可在开发者工具的 Performance 中查看选择器匹配次数和耗时。
    3. 首屏样式表优先用 `<link>`，避免层层 `@import` 推迟资源发现。旧 IE 的 CSS 表达式（CSS expression）也会增加执行开销。
    4. 移除空CSS规则、合理使用`display`、不滥用`float`、不滥用Web字体。
3. [类型](#选择器类型)

### CSS继承
>1. 初始值（initial value）由 CSS 规范定义。即使是可继承属性，也能在任意元素上显式设置为 `initial`。
>2. user agent stylesheet：浏览器默认样式表，不同浏览器不同。
>3. user style sheets：用户自定义的 CSS。
>4. author style sheets：开发人员定义的CSS，内联样式（inline css）、内部样式（internal css，embedded css）、外部样式（external css）。

1. 继承属性

    可继承属性没指定值，就用父元素的计算值（computed value）。根元素没父级，用初始值（initial value）。

    ><details>
    ><summary>子节点自己写了有效的属性值，就优先用自己的。语法错了，这条声明不生效。</summary>
    >
    >```html
    ><style>
    >  .father {
    >    font-family: fantasy;
    >  }
    >  .son1 {
    >    font-family: "存在/不存在字体"; /* 不会使用父级继承属性，尽管这个字体不存在 */
    >  }
    >  .son2 {
    >    font-family: 语法错误导致本行CSS不生效 11; /* 语法错误，程序删除本行错误语句。继承父级 */
    >  }
    >  .son3 {
    >    /* 继承父级 */
    >  }
    ></style>
    >
    ><div class="father">
    >  father
    >  <div class="son1">
    >    son1，若设置了属性值，则不会使用父级继承属性，尽管这个字体不存在
    >  </div>
    >  <div class="son2">
    >    son2，语法错误，程序删除本行错误语句。继承父级
    >  </div>
    >  <div class="son3">
    >    son3，继承父级
    >  </div>
    ></div>
    >```
    ></details>
2. 非继承属性

    若元素的一个非继承属性没有指定值（user agent stylesheet也算已经指定值了），则取该属性的初始值。

- 特殊CSS属性（值）：

    1. `inherit`

        取父元素对应属性的计算值，可用于可继承和非继承属性。父元素自己的值也可能来自更上层。
    2. `initial`

        将属性设置为其初始值（初始值不是user agent stylesheet，初始值由官方CSS规范定义）。

        >e.g. `div { display: initial; }` 会得到 `inline`。若想回到浏览器给 `div` 的默认 `block`，要看 `revert`。
    3. `unset`

        若该属性默认可继承，则值为`inherit`；否则值为`initial`。
    4. `revert`

        在作者样式中，回退到用户或浏览器样式等较低来源。若只想撤销当前 `@layer` 的影响，可用 `revert-layer`。
    5. `all: inherit/initial/unset/revert`

        将该元素所有属性（除了`unicode-bidi`、`direction`和`--`开头的自定义属性）重置为：`inherit/initial/unset/revert`。

### CSS盒模型
1. 一个元素可能生成一个、多个或零个盒子。普通矩形盒子由外到内有四层边界：

    外边距边（margin）、边框边（border）、内填充边（padding）、内容边（content）。
2. `box-sizing`值：

    >以指定了 `width` 且没有其他尺寸限制的普通块为例。下面算的是**边框盒宽度**，不包括左右外边距。

    1. `content-box`（默认）

        边框盒宽度 = `width` + 左右 padding + 左右 border。
    2. `border-box`

        `width` 包括内容、左右 padding 和左右 border。若 padding 和 border 相加已大于 `width`，内容宽度只能降到 0，边框盒仍会比 `width` 大。
    3. ~~`padding-box`~~

        （已废弃）
3. [margin合并](#margin合并)

>ie低版本盒模型比较特殊。

### `margin`合并
1. 横排文字下，同一块级格式化上下文里，普通流块盒的上下外边距可能合并。常见于相邻兄弟、父级与首尾子级，也可能是空块自身的上下外边距。

    1. e.g. 父级顶部有边框、内边距，或首个块子级前有行盒，会隔开父子的上外边距。底部合并还受父级高度、最小高度等限制。
    2. 浮动盒、绝对定位盒与相邻盒的外边距不合并，Flex、Grid 子项间也不合并。
    3. 合并时，取最大正值加最小负值，缺的一方按 0 算。e.g. `20px` 与 `12px` 合成 `20px`，`20px` 与 `-8px` 合成 `12px`。
2. 容器建立独立的BFC后，其外边距与子元素的外边距不合并；同一BFC内相邻块的外边距仍可能合并。

>ie6、7触发[haslayout](../兼容至ie6/README.md#haslayout)会影响margin合并的发生。

### BFC（Block Formatting Context）块级格式上下文

- <details>

    <summary>W3C定义</summary>

    1. 浮动、绝对定位、`inline-block`、`table-cell`、`table-caption`，以及 `overflow` 计算值为 `hidden`、`auto`、`scroll` 的块级盒子，都会为内容创建 BFC。
    2. BFC 里的块从上往下排。间距看 margin，相邻的垂直外边距可能合并。
    3. 从左往右排时，盒子的左外边缘贴容器左边，从右往左则贴右边。旁边有浮动也一样，除非盒子自己建了新 BFC。
    </details>

1. BFC 是一块独立的布局区域。e.g. 普通块容器加 `display: flow-root` 后，子元素的外边距不会与容器合并，计算容器的自动高度时也会计入内部浮动。
2. 建立 BFC 的常用写法

    1. `float: left / right;`
    2. 普通块容器设 `overflow: hidden / auto / scroll;`。单独设 `overflow: clip` 只裁剪，不会因此建立 BFC。
    3. `display: flow-root / inline-block / table-cell / table-caption;`（`flex`和`inline-flex`建立弹性格式化上下文）
    4. `position: absolute / fixed;`

>调试 ie6、7 的旧页面还要留意 [hasLayout](../兼容至ie6/README.md#haslayout)，两者规则有区别。

### 层叠上下文（stacking context）
>参考：[张鑫旭：深入理解CSS中的层叠上下文和层叠顺序](http://www.zhangxinxu.com/wordpress/2016/01/understand-css-stacking-context-order-z-index/)。

1. 满足以下任意条件则形成**层叠上下文**：

    1. 根元素`<html>`。
    2. **`z-index`属性值不为~~auto~~的`position: relative/absolute;`定位元素。**
    3. `position: fixed/sticky;`，即使`z-index: auto;`也会形成层叠上下文。
    4. `z-index`属性值不为~~auto~~的`flex`或`grid`子项。
    5. `opacity`属性值`< 1`的元素。
    6. `transform`属性值不为~~none~~的元素。
    7. `will-change`指定的属性改成非初始值能形成层叠上下文，则提前形成。e.g. `will-change: opacity;`可以，`will-change: width;`不行。
    8. 旧版 iOS WebKit 中，`-webkit-overflow-scrolling: touch` 也曾影响分层。
    9. `filter`属性值不为~~none~~的元素。
    10. `mix-blend-mode`属性值不为~~normal~~的元素。
    11. `perspective`属性值不为~~none~~的元素。
    12. `isolation: isolate`。
    13. `clip-path`、`backdrop-filter` 或独立的 `translate`、`rotate`、`scale` 等取非 `none` 值。
    14. `contain` 含 `layout` 或 `paint`，如 `contain: paint`。
2. 层叠顺序（stacking order）

    两个元素重叠时，不能只比较它们各自的 `z-index`。

    1. 找到它们最近的共同**层叠上下文**。
    2. 沿两条分支分别看在这个上下文中参与绘制的盒子或子层叠上下文。先看绘制层次，在同一层次再比较 `z-index` 和绘制顺序。
    3. e.g. 兄弟定位元素 A、B 的 `z-index` 分别为 1、2。即使 A 里面的浮层设为 999，它仍被限制在 A 这一层。用 `showModal()` 打开的 `<dialog>` 则进入浏览器顶层，另当别论。

        >[CodePen demo](https://codepen.io/realgeoffrey/pen/oNNeNLJ)
3. `z-index`使用注意

    1. 应该只给堆叠在一起的节点设置此属性。
    2. 我习惯先用较小的层级（如 1～4）。若数值越加越大，先检查是不是被祖先的层叠上下文限制了。

- 分层实践

    先确定不同层的绘制顺序，每层内部再单独排序。重叠处上层后绘制，透明部分仍能看到下层。

    ```html
    <main class="main">
      <section class="layer layer--1">
        第一层，内部再排序也不会跑到第二层上面。
      </section>
      <section class="layer layer--2">
        第二层，重叠处后绘制。
      </section>
    </main>
    ```

    ```scss
    .main {
      position: relative;
      height: 240px;
    }
    .layer {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;

      pointer-events: none;     /* 父级容器鼠标事件穿透 */

      > * {
        pointer-events: auto;   /* 子级恢复 */
      }

      &.layer--1 {
        z-index: 1;
      }
      &.layer--2 {
        z-index: 2;
      }
    }
    ```

### 媒体查询
>参考：[MDN：使用媒体查询](https://developer.mozilla.org/zh-CN/docs/Web/Guide/CSS/Media_queries)。

1. CSS样式中`@media`、`@import`
2. HTML标签中`<style>`、`<link>`、`<source>`等的`media`属性
3. JS中`window.matchMedia`（返回`MediaQueryList`对象），`MediaQueryList`对象的`change`事件和`matches`等属性

    ><details>
    ><summary>e.g.</summary>
    >
    >```js
    >const mql = window.matchMedia('(prefers-color-scheme: dark)')
    >function updateTheme() {
    >  console.log(mql.matches ? '深色' : '浅色')
    >}
    >updateTheme() // change 不负责第一次读取
    >mql.addEventListener('change', updateTheme)
    >// 不再监听时：mql.removeEventListener('change', updateTheme)
    >```
    ></details>

### 块级元素的`width`
1. `auto`（默认）：

    普通流中的非替换块，暂不考虑最小、最大宽度。**内容宽度 = 包含块宽度 - 左右 margin、padding 和 border**。此时左右的 `auto` 外边距按 0 算。

    >当块级width为默认的auto时，设置负的水平margin会使width增加。
2. `100%`：

    宽度取包含块宽度的 100%。`content-box` 把它分给内容区，`border-box` 把它分给边框盒。两者都不包括 margin。

    >e.g. 包含块宽 300px，子级左右各有 10px 外边距、8px 内边距和 2px 边框。`width: auto` 时内容宽 260px。`width: 100%` 配 `content-box` 时边框盒宽 320px，换成 `border-box` 后宽 300px，外边距仍要另算。

### 使元素强制表现为`block`的CSS设置
1. `float: left/right;`
2. `position: absolute/fixed;`

>这些设置会让行内盒的外部显示类型块化，内部布局仍可保留。e.g. `inline-flex` 会变成 `flex`。外部表现为块级，也不代表 `width: auto` 就填满整行。

### 换行属性
1. 单词内断字

    >`word-break`、`overflow-wrap` 默认为 `normal`。下面以允许自动换行的英文长单词为例，中文等文字的正常断行位置不同。

    1. `word-break: break-all;` 本行放不下，直接断字。
    2. `overflow-wrap: break-word;`（属性别名 `word-wrap`）先整词换行，下一行也放不下才断字。
    3. `overflow-wrap: anywhere;` 也可断开长单词，计算 `min-content` 宽度时还会考虑这些断行机会，常用于 Flex 或 Grid 里的长 URL。

    >1. 用户输入、长度不定的内容可加 `word-wrap: break-word;` 防溢出。
    >2. 也可设在 `<body>` 上让子级继承。ie10 及以下会影响 `text-overflow`，别全局加。
2. `white-space` 决定空白怎么处理、内容怎么换行。`<br>` 会强制换行，表格里的换行符指文本中的换行。

    | 值 | 空格和制表符 | 文本换行符 | 到达宽度极限 |
    | :--- | :--- | :--- | :--- |
    | `normal`（默认） | 连续的合并为一个 | 当做空格 | 换行 |
    | `nowrap` | 连续的合并为一个 | 当做空格 | 不换行 |
    | `pre` | 保留 | 换行 | 不换行 |
    | `pre-wrap` | 保留 | 换行 | 换行 |
    | `pre-line` | 连续的合并为一个 | 换行 | 换行 |
3. `text-overflow` 决定溢出处怎么显示。`clip`（默认）截断，`ellipsis` 显示省略号。

    >单行省略通常配合 `overflow: hidden;`、`white-space: nowrap;`。
4. Flex 容器里主轴排不下，看 `flex-wrap`。

    1. `nowrap`（默认）：不换行。
    2. `wrap`：沿侧轴换行，默认横排 `row` 时第一行在上方。
    3. `wrap-reverse`：反转换行方向，同样条件下第一行在下方。
5. `word-spacing` 调整词间空白。
6. `letter-spacing` 调整字符间距。

### CSS的小数、百分比
1. 浏览器布局支持小数CSS像素；绘制边界和读取DOM尺寸时要区分单位与精度。

    1. `getBoundingClientRect().width` 可返回小数，并包含变换对包围盒的影响。`offsetWidth` 返回布局宽度的整数 CSS 像素，不随 `transform: scale()` 改变。
    2. 绘制边界可能对齐到设备像素，结果与设备像素比和缩放有关。

2. 多个浮动子节点的百分比宽度近似合计100%时，边缘可能有细小误差

    <details>
    <summary>旧项目的 12 列浮动栅格，百分比保留六位小数。若仍换行，先看 padding、border、margin 是否另占了宽度。</summary>

    ```css
    .col-1, .col-2, .col-3, .col-4, .col-5, .col-6, .col-7, .col-8, .col-9, .col-10, .col-11, .col-12 {
        float: left;
    }
    .col-1 {width: 8.333333%;}
    .col-2 {width: 16.666667%;}
    .col-3 {width: 25%;}
    .col-4 {width: 33.333333%;}
    .col-5 {width: 41.666667%;}
    .col-6 {width: 50%;}
    .col-7 {width: 58.333333%;}
    .col-8 {width: 66.666667%;}
    .col-9 {width: 75%;}
    .col-10 {width: 83.333333%;}
    .col-11 {width: 91.666667%;}
    .col-12 {width: 100%;}
    ```
    </details>
3. 使用`rem`，因为换算成`px`而四舍五入或向下取整可能导致切图问题的解决方案：

    1. 切图四周多给2px透明距离（1倍图多给2px、2倍图多给4px、3倍图多给6px，以此类推）。
    2. 内容填色的图片用`width: 100%;`。
    3. 内容的间隙多设置一些`padding`，再用`负margin`中和。

### `em`、`%`
1. `em`单位：

    在 `padding` 等属性中，`1em` 等于本元素的计算字号。用在 `font-size` 自身时按父级字号计算。媒体查询中的 `em`、`rem` 看初始字号，不跟随页面的 `html { font-size: … }`。

    ><details>
    ><summary>若font-size的单位为<code>em</code>，用从父级继承的font-size值乘以倍数</summary>
    >
    >e.g.
    >```css
    >.father {
    >    font-size: 10px;
    >}
    >.son {
    >    font-size: 2em; /* 20px：继承的font-size * 2 */
    >    padding: 2em;   /* 40px：自己的font-size * 2 */
    >}
    >```
    ></details>
2. `%`单位：

    ><details>
    ><summary>包含块（containing block）</summary>
    >
    >包含块不一定是父元素。以下按常见的横排布局讨论。普通流中的块通常看最近块容器的内容区，绝对定位常看最近定位祖先的内边距盒。
    ></details>

    1. 乘以包含块的`width`：

        `margin`、`padding`（包括上下方向）、`left`、`right`、`width`、`max-width`、`min-width`、`text-indent`。
    2. 乘以包含块的`height`：

        `top`、`bottom`、`height`、`max-height`、`min-height`。普通流里，若包含块的高度由内容撑开，子级 `height: 100%` 通常按 `auto` 处理。
    3. 乘以继承的`font-size`：

        `font-size`
    4. 乘以节点自己的`font-size`：

        `line-height`
    5. 乘以节点自己的`line-height`：

        `vertical-align`
    6. 相对元素的参考盒：

        >x 轴按自身宽度算，y 轴按自身高度算。也能用 `calc`，e.g. `calc(100% - 50px)`。

        `border-radius` 通常按边框盒，`translate`、`transform-origin` 按变换参考盒，`clip-path` 看选定的几何盒。`background-size` 看背景定位区域（默认是内边距盒），`border-image-width` 看边框图像区域。
    7. 乘以主轴长度（`flex`）：

        `flex-basis` 看 Flex 容器的内部主轴尺寸。`grid-template-columns`、`grid-auto-columns`、`column-gap` 的百分比通常看容器自身内容区的宽度，对应的 `rows`、`row-gap` 看高度。尺寸不确定时还需看各自的布局规则。
    8. 特殊：

        1. `background-position`

            百分比值会同时应用于元素和图像。

            ><details>
            ><summary>e.g.</summary>
            >
            >1. `50% 50%`会把图片的（50%, 50%）这一点与框的（50%, 50%）处对齐，相当于设置了`center center`。
            >2. `0% 0%`相当于`left top`。
            >3. `100% 100%`相当于`right bottom`。
            ></details>
        2. `border-image-slice`

            相对于图片尺寸。
        3. `filter` 的 `brightness(150%)`、`zoom: 150%` 等表示比例，不能当成某个盒子的宽或高。
    9. 节点自己是`position: absolute;`：

        通常找最近的 `position` 非 `static` 的祖先，例如 `relative`、`absolute`、`sticky`。`transform` 等也可建立包含块。若都没有，则使用初始包含块。
    10. 节点自己是`position: fixed;`：

        通常相对于视口。祖先的 `transform`、`perspective`、`filter` 等取非 `none` 值时，也可能成为它的包含块。

    >继承的是计算值，百分比是否已换算成长度看属性。`line-height: 150%` 会先按当前字号算成长度，`text-indent: 10%` 等则可把百分比传给后代。

### `line-height`
- 值的不同情况：无单位数字、带单位值、百分比、`normal`

    其中的`em`、`%`、`无单位数字`，都是相对于元素自身最终的font-size值的倍数。

    - `line-height`是继承属性：

        1. `em`和`%`是计算出具体px再向后继承（其子节点的line-height=父级给的具体px）。
        2. 无单位数字继承的是系数。子级行高 = 继承的系数 × 自己的 `font-size`。

1. 单行文本情况下：

    1. 普通非替换行内元素的 `line-height` 参与计算行盒高度。行内图片、其他字号的文字和 `vertical-align` 都可能把这一行撑高。
    2. 只有一行普通文字时，块容器的自动内容高度通常等于该行行盒高度。显式设置 `height` 后，文字仍按 `line-height` 排版，放不下时可能溢出。
2. 元素高度表现为：

    **内容区域（content area） + 行间距（vertical spacing） = 行高（line-height）**

    >行间距可为负。行高小于字形所需空间时，上下两行的文字可能重叠，单独减小行高并不会自动裁掉文字。

>图文对齐可先试 `vertical-align: middle`，它按基线和字体的 x 高度计算。若想按两个盒子的中心对齐，可用 `display: flex; align-items: center;`。

### `<img>`的`src`属性

1. 默认图可放在外层容器上，或先给 `<img>` 一个有效的占位地址，避免 `src=""`。
2. 透明图片会透出 `<img>` 的背景。头像等占位图放在 [JS延时加载-图片lazyload](../JS方法积累/实用方法/README.md#jquery图片延时加载lazyload) 前当默认图，别放背景里。
3. 只使用 `src` 存放地址的旧项目，可用下面的规则隐藏空图。有 `srcset` 或 `<picture>` 时，即使没有 `src` 也可能已有可用图片。

    ```css
    img[src=""] {   /* ie8+ */
        visibility: hidden; /* 属性为空隐藏 */
    }
    img:not([src]) {    /* ie9+ */
        visibility: hidden; /* 属性不存在隐藏 */
    }
    ```
4. 直接保存图片通常得到浏览器选中的资源，CSS 的裁剪、滤镜等不写入原文件。使用响应式图片时，可从 `img.currentSrc` 查看实际选中的地址。
5. `<img>` 地址为空或出错，浏览器可能显示灰框和错误图标。监听 `error` 换成默认图，见 [默认图组件](../JS方法积累/实用方法/README.md#react默认图组件)。

- `<img>`CSS相关特性：

    1. 设置 `<img>` 等[可替换元素](https://developer.mozilla.org/zh-CN/docs/Web/CSS/Replaced_element)内部图像的位置和缩放方式：`object-position`、`object-fit`。

        >类似于针对背景图的位置、拉升：`background-position`、`background-size`（当`background-repeat: no-repeat`时）。
    2. `<img>` 默认 `display: inline`，但有图片原始宽高，看起来像 `inline-block`。
    3. `<img>`可以设置`vertical-align`来指定与其他行内元素的垂直对齐方式。

        >`vertical-align`用来指定`inline`、`inline-block`、`table-cell`元素的垂直对齐方式。

### 安全区域适配
1. iOS

    iPhone 安全区域（[Apple: Layout — Safe areas](https://developer.apple.com/design/human-interface-guidelines/layout#Safe-areas)）就是下图蓝色区域，内容不会被圆角（corners）、刘海（sensor housing）、小黑条（Home Indicator）挡住。

    ![iPhone 安全区域示意图](./images/safe-area-1.png)

    - 针对iPhone X之后的全面屏：

        1. 设置`viewport-fit=cover`

            `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`
        2. 用 CSS 环境变量为边缘的内容留出空间

            1. `safe-area-inset-left`：安全区域距离左边边界距离
            2. `safe-area-inset-right`：安全区域距离右边边界距离
            3. `safe-area-inset-top`：安全区域距离顶部边界距离
            4. `safe-area-inset-bottom`：安全区域距离底部边界距离

            - `constant(变量名)`、`env(变量名)`进行使用

                >`env()` 是 CSS 的标准写法。`constant()` 是 iOS 11 早期的旧写法，iOS 11.2 起改用 `env()`。

        <details>
        <summary>e.g.</summary>

        ```html
        <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
        ```

        ```css
        .bottom-bar {
            box-sizing: content-box;
            min-height: 60px; /* 内容至少 60px，底部安全距离另加 */

            padding-bottom: 0;
            padding-bottom: constant(safe-area-inset-bottom); /* 旧版 iOS */
            padding-bottom: env(safe-area-inset-bottom, 0px);

            padding-left: 12px;
            padding-right: 12px;
            padding-left: max(12px, env(safe-area-inset-left, 0px));
            padding-right: max(12px, env(safe-area-inset-right, 0px));
        }
        ```
        </details>
2. Android

    1. 先确认浏览器或 WebView 是否已经避开刘海、系统栏等区域。若宿主已留白，页面不要重复补。
    2. 页面延伸到系统栏下方时，可先检查 `env()` 的实际值。若 WebView 没提供所需数据，让客户端按当前窗口获取各边的 inset，约定好单位，换算成 CSS px 后再设置。旋转或窗口大小变化时同步更新。

### 滚动条
1. `overflow-x`、`overflow-y` 相同可合写为 `overflow`。一边是 `hidden/scroll/auto` 时，另一边的 `visible` 会算成 `auto`。
2. 视口的滚动行为通常由根元素 `<html>` 的 `overflow` 决定。若根元素两个方向均为 `visible`，普通 HTML 文档中 `<body>` 的 `overflow` 也可传给视口。
3. JS 获取文档的滚动距离：

    1. 当前纵向滚动距离用 `window.scrollY` 或 `document.scrollingElement.scrollTop`。文档内容的总高度看 `document.scrollingElement.scrollHeight`。
    2. jQuery：`$(window).scrollTop()`或`$(document).scrollTop()`；Zepto：`$(window).scrollTop()`
4. 传统滚动条会占用可用宽高，覆盖式滚动条通常不占。可用 `scrollbar-gutter: stable` 给传统滚动条预留位置（[JS 获取滚动条宽度或高度](../JS方法积累/实用方法/README.md#原生js获取滚动条宽度或高度)）。

    >针对右边滚动条：（除了`<html>`的）DOM的滚动条，可以设置`margin-right: -某px;`（[`width: auto;`](#块级元素的width)）[使滚动条向右移动、移出此DOM容器（`padding-right: 某px;`可以产生与滚动条的间隔）](./实现具体业务.md#滚动条在容器外部)。
5. iOS 上滚到边界可能出现回弹，露出容器外的内容。可在支持的浏览器中试 `overscroll-behavior: none`。只需要裁剪时，再考虑给外层设置 `overflow: hidden`。

### `@font-face`
>用 [www.iconfont.cn](https://www.iconfont.cn/) 生成字体图标。每个图标对应一个 Unicode 码位，也能用已有文字的码位。

1. 加载

    1. `@font-face`的`src`中加载的字体地址受跨域的约束，若想跨域加载字体，则需设置CORS。
    2. 一般在排版用到某个字形且匹配到相应 `@font-face` 时才需要加载字体。`unicode-range`、本地字体、缓存和预加载都会影响请求。旧版 IE 等浏览器的加载时机有差异。
    3. 下面保留兼容早期浏览器的多格式写法。现代项目可优先提供 WOFF2，`src` 会按顺序尝试可用的来源。

        >参考：[iconfont：代码应用](https://www.iconfont.cn/help/detail?spm=a313x.7781069.1998910419.d8d11a391&helptype=code)。

        ```html
        <style>
        @font-face {
          font-family: "某字体族名";
          src: url('iconfont.eot'); /* IE9 */
          src: url('iconfont.eot?#iefix') format('embedded-opentype'), /* IE6-IE8 */
          url('iconfont.woff2') format('woff2'),
          url('iconfont.woff') format('woff'),
          url('iconfont.ttf') format('truetype'), /* chrome, firefox, opera, Safari, Android, iOS 4.2+ */
          url('iconfont.svg#某字体族名') format('svg'); /* iOS 4.1- */
        }

        .iconfont {
          font-family: "某字体族名" !important;
        }
        .icon-xx:before {
          content: "\e625";
        }
        </style>


        <!-- 使用 -->
        <i class="iconfont">&#xe625;</i>
        或
        <i class="iconfont icon-xx"></i>
        ```

        ><details>
        ><summary><code>font-family</code>设置值时，在列表末尾应该添加至少一个通用字体族名。</summary>
        >
        >`font-family` 默认 [继承](#css继承)。子级一旦指定字体，即使全找不到也不会回头用父级的列表。末尾加上通用字体族，e.g. `font-family: 字体族名, 通用字体族名;`，否则可能用浏览器默认字体。
        >
        >- CSS的通用字体族名：
        >
        >    1. `serif`
        >
        >        带衬线字体，笔画结尾有特殊的装饰线或衬线。
        >    2. `sans-serif`
        >
        >        无衬线字体，即笔画结尾是平滑的字体。
        >    3. `monospace`
        >
        >        等宽字体，即字体中每个字宽度相同。
        >    4. `cursive`
        >
        >        草书字体。这种字体有的有连笔，有的还有特殊的斜体效果。因为一般这种字体都有一点连笔效果，所以会给人一种手写的感觉。
        >    5. `fantasy`
        >
        >        主要是那些具有特殊艺术效果的字体。
        >    6. `system-ui`
        >
        >        从浏览器所处平台处获取的默认用户界面字体。
        >    7. `math`
        >
        >        针对显示数学相关字符的特殊样式问题而设计的字体：支持上标和下标、跨行括号、嵌套表达式和具有不同含义的 double struck glyph。
        >    8. `emoji`
        >
        >        专门用于呈现 Emoji 表情符号的字体。
        >    9. `fangsong`
        >
        >        一种汉字字体，介于宋体和楷体之间。这种字体常用于某些政府文件。
        ></details>
2. 加入了字体后的使用方式

    1. CSS：

        `content: "\e625";`，反斜杠后跟 1～6 位十六进制数。若后面紧跟另一个十六进制字符，可用空格结束转义。
    2. HTML：

        `&#xe625;` 或 `&#58917;`，分别用十六进制和十进制表示同一个码位。

        ><details>
        ><summary>HTML的字符实体（character entity）：<code>&名字;</code>或<code>&#序号;</code>（序号：<code>x16进制数</code>或<code>10进制数</code>）</summary>
        >
        >用于显示保留字符（否则将被解释为HTML代码）和不可见字符。[官方实体清单](https://html.spec.whatwg.org/multipage/named-characters.html)。
        ></details>
    3. JS：

        1. 写文本：`dom.textContent = '\ue625'`，也可用 `'\u{e625}'` 或 `String.fromCodePoint(0xe625)`。
        2. 已知的 HTML 字符引用可写成 `dom.innerHTML = '&#xe625;'`，分号保留。不要把不可信文本拼进 `innerHTML`。
        3. `\xNN` 只表示两位十六进制数，不能表示这里的图标。旧式八进制转义在严格模式和 ES 模块中不可用。

            >数字数量有限制：[Unicode](../程序员的自我修养/README.md#unicode)。

### `text-align: justify;`
`text-align`：定义行内内容（如：文字）如何相对它的块父元素对齐。并不控制块元素自己的对齐，只控制它的行内内容的对齐。

1. `text-align: justify;` 让行内内容两端对齐。默认不拉伸段落末行和强制换行前的那一行。
2. `text-align-last` 调整这些行的对齐方式。
3. 若要末行也两端对齐，可写 `text-align: justify; text-align-last: justify;`。`justify-all` 的支持情况要单独确认。

>不推荐中文的文章用这个属性值，建议用默认或者`text-align: start;`；对固定的文本可以使用这个属性，达到设计稿效果。

### CSS渐变
CSS渐变是以CSS背景图的形式展示，但没有内在尺寸（没有固定大小、也没有宽高比），其实际大小取决于其填充元素大小。

1. 可以添加在[CSS背景图](https://developer.mozilla.org/en-US/docs/Web/CSS/image)能添加的地方。

    如 `background-image`、`border-image-source`、`mask-image`、`shape-outside` 等。`cursor` 的自定义光标语法需要 URL，不能直接填 `linear-gradient()`。
2. 作为CSS背景图属性的属性值

    >如：`background-image: linear-gradient(#e66465, #9198e5);`。

    1. [`linear-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/linear-gradient)
    2. [`repeating-linear-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/repeating-linear-gradient)
    3. [`radial-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/radial-gradient)
    4. [`repeating-radial-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/repeating-radial-gradient)
    5. [`conic-gradient()`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/gradient/conic-gradient)
    6. [`repeating-conic-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/repeating-conic-gradient)

- 文字渐变：

    ```css
    .gradient-text {
        color: #946200; /* 回退文字颜色 */
    }
    @supports (background-clip: text) or (-webkit-background-clip: text) {
        .gradient-text {
            background-color: #946200;
            background-image: linear-gradient(to right, #946200, #c23b00);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
    }
    ```

### 裁剪属性
1. `clip-path`

    >~~`clip`~~ 已废弃。

    裁剪出元素的可显示区域。区域内的部分显示，区域外的隐藏。

    >`clip-path` 不改变元素在布局中占用的位置。裁剪区域外的部分不显示，通常也不能成为指针事件的目标。
2. `object-fit`

    决定图像、视频等内容如何放进元素的内容盒。`contain` 等比缩放并完整显示，可能留白。`cover` 等比缩放并铺满，多出的部分被裁剪。位置用 `object-position` 调整。
3. `background-clip`

    指定背景的绘制范围，e.g. 边框盒、内边距盒、内容盒或文字。只裁剪背景，不裁剪子节点。

### `table-layout`
1. `auto`（默认）

    1. 浏览器结合各列的内容和宽度设置计算列宽。没写宽度的列不一定等宽。
    2. 遇到长串不能换行的内容，表格可能超过指定宽度。
2. `fixed`

    >通常配合明确的表格宽度，如 `table-layout: fixed; width: 100%;`。`width: auto` 时不要依赖固定布局。

    1. 优先用 `<col>` 指定的列宽，其次看首行对应的 `<th>`、`<td>`。
    2. 未指定宽度的列平分剩余空间。若已指定的列宽总和比表格宽，表格仍可能加宽。
    3. 后续行的内容不参与列宽计算。过长时另设换行或省略规则。

>`<table>`（`display: table;`）里的 `<td>`、`<th>`（`display: table-cell;`）默认垂直居中，用 `vertical-align` 调整。

### 横竖屏切换（模拟手机屏幕旋转）
>1. `transform: rotate()` 只旋转画面，原有布局宽高和滚动方向不会自动对调。
>2. 部分 Android 或低端机旋转后，内嵌滚动条（`overflow: hidden/auto;`）会出问题。试试去掉容器的 `border-radius`，或给兄弟节点加 `z-index`。有的 WebView 会把横竖轴弄反，没法兼顾**旋转和内嵌滚动**。
>
>- 其他解决方案：使用按钮（控制翻页或JS滚动）替代内嵌滚动条；使用`touchmove`实现滑动页面。

1. 媒体查询控制横竖屏添加旋转属性

    ```css
    .dom {
        position: fixed;
        top: 50%;
        left: 50%;
        width: 100vw;
        height: 100vh;
        transform: translate(-50%, -50%);
    }
    @media (orientation: portrait) {
        .dom {
            width: 100vh;
            height: 100vw;
            transform: translate(-50%, -50%) rotate(90deg);
        }
    }
    ```
2. 旋转使用的媒体查询：

    >要求：页面没有滚动条，内容都在一屏视口内；设计稿只有一份，但要适应各种分辨率机型。

    1. `orientation` 比较视口宽高，宽大于高为 `landscape`，否则为 `portrait`。它不直接读取传感器，软键盘也可能影响结果。
    2. 竖屏下模拟横屏时，原视口高度对应旋转前的内容宽度。浏览器工具栏会伸缩时，可按需用 `dvh`、`dvw`，并检查安全区域。
3. 用JS方法控制：[模拟手机旋转](../JS方法积累/实用方法/README.md#jquery模拟手机旋转使页面都以横屏展示)。

---
## HTML + CSS

### 禁用`<a>`的鼠标、键盘事件
1. `pointer-events: none` 让指针命中下方元素。带 `href` 的链接仍可通过 Tab 聚焦、Enter 激活，脚本也可触发事件。
2. 暂时不能跳转时，可以省略 `href`，同时移除相关监听器和 `tabindex`。若点击是执行操作，直接用 `<button disabled>`。

```html
<a>下一页（已是最后一页）</a>
<button type="button" disabled>提交</button>
```

>`aria-disabled="true"` 只表达禁用状态，不会替代码阻止事件。

### 网页图标favicon的兼容写法
>参考：[张鑫旭：详细介绍HTML favicon尺寸 格式 制作等相关知识](https://www.zhangxinxu.com/wordpress/2019/06/html-favicon-size-ico-generator/)。

```html
<link rel="apple-touch-icon" sizes="180x180" href="/favicon-180x180.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="mask-icon" href="/favicon.svg" color="#fff">

<!--<link rel="manifest" href="/site.webmanifest">--><!-- PWA -->
<!--<meta name="msapplication-TileColor" content="#2b5797">-->
<!--<meta name="theme-color" content="#ffffff">-->
```

>完整favicon制作：<https://realfavicongenerator.net/>。

---
## CSS标准

>所有标准 CSS 属性、伪类、伪元素、数据类型、功能表记以及 @ 规则：[MDN：CSS 参考](https://developer.mozilla.org/zh-CN/docs/Web/CSS/Reference)。

### 选择器类型
1. CSS选择器

    >来自：[阮一峰：CSS选择器笔记](http://www.ruanyifeng.com/blog/2009/03/css_selectors.html)。参考：[W3C:selectors](https://www.w3.org/TR/selectors/#selectors)。

    1. 基本选择器

        1. `*` 通配，选所有元素。
        2. `E` 按标签名选。
        3. `.className` 按 class 选。
        4. `#idName` 按 id 选。
    2. 关系选择器

        1. `E1,E2` 同时选 E1 和 E2。

        >下面 4 种是派生选择器，按 E2 和 E1 的位置关系选 E2。

        2. `E1 E2` 后代，隔几层都行。
        3. `E1>E2` 子级，只隔一层。
        4. `E1+E2` 紧跟着 E1 的下一个兄弟元素 E2。
        5. `E1~E2` 在 E1 之后的所有兄弟元素 E2。
        >6. `A || B` 是规范中的列组合符，B 在 A 指定的表格列中。浏览器支持有限，使用前先确认。
    3. 属性选择器

        >属性值建议统一加双引号，含空格或特殊字符时尤其要加。

        1. `[attrName]` 有这个属性，值不限。
        2. `[attrName=val]` 值正好是 `val`。
        3. `[attrName~=val]` 按空白分词，其中一个词是 `val`。
        4. `[attrName|=val]` 等于 `val` 或以 `val-` 开头。常用在 lang 上，e.g. `en`、`en-us`、`en-gb`。
        5. `[attrName^=val]` 以 `val` 开头。
        6. `[attrName$=val]` 以 `val` 结尾。
        7. `[attrName*=val]` 包含字符串 `val`。
        8. `[上面的写法 i]` 在右方括号前加空格和 `i` 或 `I`，忽略 ASCII 字母大小写。
        >9. `[上面的写法 s]` 换成 `s` 或 `S`，区分 ASCII 字母大小写。
    4. 伪元素选择器 `::`（Pseudo-elements）。为兼容旧写法，`before`、`after`、`first-line`、`first-letter` 也接受单冒号。

        选中元素的特定部分，HTML 里不用另写标签。

        1. `::before` 在内容前插入生成的内容。
        2. `::after` 在内容后插入生成的内容。
        3. `::first-line` 第一行。
        4. `::first-letter` 第一个字母。
        5. `::backdrop`
        6. `::cue`
        7. `::cue-region`
        8. `::file-selector-button`
        9. `::grammar-error`
        10. `::marker`
        11. `::part()`
        12. `::placeholder`
        13. `::selection`
        14. `::slotted()`
        15. `::spelling-error`
    5. 伪类选择器`:`（Pseudo-classes）

        用于指定所选元素的特殊状态。

        1. 普通伪类

            1. `:link` 未访问的链接。
            2. `:visited` 访问过的链接。
            3. `:active` 正在激活，e.g. 鼠标按下还没松开。
            4. `:hover` 鼠标悬停。
            5. `:focus` 获得焦点。
            6. `:lang(val)` 语言匹配 `val`。
        2. 与用户界面有关的伪类

            1. `:enabled` 可用。
            2. `:disabled` 禁用。
            3. `:checked` 选中的 `radio`、`checkbox` 或 `<option>`。
        3. 结构性伪类

            1. `:root` 文档根元素，HTML 文档里就是 `<html>`。
            2. `:nth-child(num)` 从前往后数第 num 个子元素，从 1 开始。
            3. `:nth-last-child(num)` 倒数第 num 个子元素，从 1 开始。
            4. `:nth-of-type(num)` 只看同标签的子元素，从前往后数第 num 个。
            5. `:nth-last-of-type(num)` 同标签的子元素，倒数第 num 个。
            6. `:first-child` 第一个子元素，等同 `:nth-child(1)`。
            7. `:last-child` 最后一个子元素，等同 `:nth-last-child(1)`。
            8. `:first-of-type` 同标签里的第一个，等同 `:nth-of-type(1)`。
            9. `:last-of-type` 同标签里的最后一个，等同 `:nth-last-of-type(1)`。
            10. `:only-child` 唯一的子元素，等同 `:first-child:last-child` 或 `:nth-child(1):nth-last-child(1)`。
            11. `:only-of-type` 同标签里唯一的子元素，等同 `:first-of-type:last-of-type` 或 `:nth-of-type(1):nth-last-of-type(1)`。
            12. `:empty` 匹配没有子元素和非空文本节点的元素。注释不影响匹配，实际浏览器中一个空格也可能使它不再匹配。
            13. `:not(selector)` 排除匹配的元素。现代浏览器可写 `:not(.a, .b)`。多重否定通常不易读。
            14. `:target` URL 片段标识符指向的元素，通常按 id 匹配。
        4. 其他（部分为规范草案中的选择器，使用前检查目标浏览器支持情况）

            1. `:fullscreen`
            1. `:dir()`
            1. `:is(h1, h2)` 匹配列表中的任一项。
            1. `:where(h1, h2)` 匹配范围相同，权重为 0。
            1. `:has(> img)` 匹配含直接子元素 `<img>` 的元素。`h2:has(+ p)` 匹配后面紧跟 `<p>` 的 `<h2>`。
            1. `:any-link`
            1. `:autofill`
            1. `:blank`
            1. `:current`
            1. `:default`
            1. `:defined`
            1. `:future`
            1. `:focus-visible`
            1. `:focus-within`
            1. `:host`
            1. `:host()`
            1. `:host-context()`
            1. `:indeterminate`
            1. `:in-range`
            1. `:invalid`
            1. `:left`
            1. `:local-link`
            1. `:modal`
            1. `:nth-col()`
            1. `:nth-last-col()`
            1. `:optional`
            1. `:out-of-range`
            1. `:past`
            1. `:picture-in-picture`
            1. `:placeholder-shown`
            1. `:paused`
            1. `:playing`
            1. `:read-only`
            1. `:read-write`
            1. `:required`
            1. `:right`
            1. `:scope`
            1. `:state()`
            1. ~~`:target-within`~~ 可改用 `:has(:target)` 查找目标的祖先。
            1. `:user-invalid`
            1. `:valid`
2. <details>

    <summary>jQuery专有选择器</summary>

    >来自：[jQuery:Selectors](https://api.jquery.com/category/selectors/)。

    jQuery 支持许多 CSS 选择器，并提供扩展语法。实际可用范围还与版本及浏览器有关。

    >jQuery 专有选择器不属于 CSS 规范，不能直接用原生 `document.querySelectorAll` 加速。尽量先用标准选择器，再用 `filter`、`not`、`has`、`eq` 等方法筛选。

    1. `[attrName!=val]`

        匹配没有 `attrName` 属性，或有该属性但值不等于 `val` 的元素。
    2. `:first`

        匹配文档顺序的第一个元素。
    3. `:last`

        匹配文档顺序的最后一个元素。
    4. `:eq(num)`

        按匹配结果的索引取一个元素，`0` 为第一个，`-1` 为倒数第一个。
    5. `:even`

        匹配文档顺序的偶数元素，索引为0、2、4…。
    6. `:odd`

        匹配文档顺序的奇数元素，索引为1、3、5…。
    7. `:gt(num)`

        匹配索引大于（不包括等于）num的元素，0位第一个，-1为倒数第一个。
    8. `:lt(num)`

        匹配索引小于（不包括等于）num的元素，0位第一个，-1为倒数第一个。
    9. `:button`

        匹配`button, [type=button]`的元素。
    10. `:file`

        匹配 `input[type="file"]`。
    11. `:image`

        匹配`[type=image]`的元素。
    12. `:input`

        匹配`input, textarea, select, button`的元素。
    13. `:password`

        匹配`[type=password]`的元素。
    14. `:radio`

        匹配`[type=radio]`的元素。
    15. `:reset`

        匹配`[type=reset]`的元素。
    16. `:submit`

        匹配`[type=submit]`的元素。
    17. `:text`

        匹配文本输入框，包括省略 `type` 的 `<input>`。
    18. `:selected`

        匹配选中的元素（适用于`<option>`）。
    19. `:parent`

        匹配一个包含任意子元素的元素。注意：文本节点也被看作子元素。
    20. `:contains(val)`

        匹配含有「val」字符串（区分大小写）的元素，可以是后代包含。
    21. `:animated`

        匹配正在执行 jQuery 动画的元素，不用于判断 CSS 动画状态。
    22. `:has(selector)`

        e.g. `$('div:has(p)')` 选出含有 `<p>` 后代的 `<div>`。现代 CSS 也有 `:has()`，还支持 `+` 等相对选择器。
    23. `:header`

        匹配`h1, h2, h3, h4, h5, h6`的元素。
    24. `:hidden`

        匹配隐藏的元素。
    25. `:visible`

        按是否有布局盒判断，`visibility: hidden`、`opacity: 0` 的元素仍可能匹配 `:visible`。它不能判断元素是否出现在视口中。

    </details>

### CSS变量（CSS Custom properties，CSS variables）
1. 变量名：

    以 `--` 开头，区分大小写。常用字母、数字、短横线等，名称要符合 CSS 自定义属性的标识符语法。
2. 定义、使用：

    像普通属性一样声明在元素上，参与层叠。未注册的自定义属性默认向后代继承，常在 `:root` 定义全局值。用 `@property` 注册时还可指定值的语法、是否继承和初始值。

    ```css
    :root {
      /* 全局定义 */
      --main-color: red;
      --main-bg: rgb(255, 255, 255);
      --logo-border-color: rebeccapurple;
      --header-height: 68px;
      --content-padding: 10px 20px;
      --base-line-height: 1.428571429;
      --transition-duration: .35s;
      --external-link: "external link";
    }

    p {
      /* 局部定义 */
      --padding: calc(2vh + 20px);
      --main-color: blue; /* 嵌套作用域：局部定义的变量会覆盖全局定义的变量 */
    }

    p a {
      /* 使用 */
      color: var(--main-color2, yellow); /* --main-color2 未定义，文字为黄色 */
      background-color: var(--padding, yellow); /* --padding 是长度，不能当颜色 */
      display: inline-block;
      height: var(--header-height);
    }
    ```

    >`var()` 的备用值用于变量缺失或处于无效状态（如循环引用）等情况。这里 `--padding` 有值，代入后才发现它不符合 `background-color` 的语法。此时不会改用 `yellow`，也不会重新挑选前面被覆盖的声明。未注册变量的这个例子中，背景色按初始值 `transparent` 处理。
3. 用法

    1. 只能用作CSS属性值，不可以用作~~CSS属性名~~

        ```css
        .foo {
          --side: margin-top;

          /* ❌无效 */
          var(--side): 20px;
        }
        ```
    2. 变量值类型

        1. 字符串：`content: var(--external-link) " ↗";` 可把两段文本依次显示。`var()` 写进引号里就只是普通文字。
        2. 数值：

            1. 无单位数字不能直接拼上单位，可用 `calc()` 乘以带单位的值。

                ```css
                .foo {
                  --size: 20;

                  /* ❌无效，解析为：font-size: 20 px; */
                  font-size: var(--size)px;

                  /* ✅有效 */
                  margin-top: calc(var(--size) * 1px);
                }
                ```

                >[`calc`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/calc) 可嵌套，能用 `var()`、不同单位的值和无单位数字做加减乘除，注意各运算符的空格、单位限制。
            2. 要用作长度时，变量值直接写 `20px`，加了引号就成了字符串。

                ```css
                /* ❌无效 */
                .foo {
                  --foo: '20px';
                  font-size: var(--foo);
                }

                /* ✅有效 */
                .foo {
                  --foo: 20px;
                  font-size: var(--foo);
                }
                ```
