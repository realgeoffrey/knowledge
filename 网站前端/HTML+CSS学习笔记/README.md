# HTML+CSS学习笔记

>或许，样式的未知问题多借助AI之力来完成任务和学习了。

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
>2. 浏览器管理渲染队列、切换线程要留 4～6ms，JS 和渲染尽量控制在 10～12ms。
>3. e.g. JS 3～4ms，渲染 7～8ms，其余留给浏览器。
></details>

1. 像素渲染管道：

    `CSS/JS` -> `requestAnimationFrame` -> `Style（计算样式）` >> `Render Tree（渲染树）`：`Layout（布局）` -> `Paint（绘制）` -> `Composite（渲染层合并）` -> `requestIdleCallback`（若当前帧还有剩余时间）

    >前一步变了，后面往往要跟着重做。能从越靠后的步骤开始，工作就越少。

    ![浏览器每一帧](./images/one-frame.png)

    1. `CSS/JS`：

        用 CSS（`animation` + `@keyframes`、`transition`）、JS 或 Web Animation API 改变画面。

        >1. JS 动画是命令式，通常多花些资源。CSS 动画是声明式，浏览器可以自动优化。
        >
        >    1. CSS的`animation`相关事件：
        >
        >        `animationstart`、`animationend`、`animationcancel`、`animationiteration`
        >    2. CSS的`transition`相关事件：`transitionend`
        >2. 动画就是按顺序**平滑**地改颜色、大小、间距、`transform` 等样式。
    2. `Style`：

        根据CSS选择器，生成完整的CSSOM。
    3. `Layout`：

        具体计算每个节点最终在屏幕上显示的大小和位置。
    4. `Paint`：

        >耗费性能最大的工作。

        把文字、颜色、图片、边框、阴影等画成像素，通常分多层（composite layers）绘制。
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

        背景色、阴影、边框等外观变了要重绘。

        1. 只改合成属性的元素，可考虑单独放一层。
        2. 浏览器通常只重绘层里失效的区域。
    3. `composite`：

        每次reflow、repaint后浏览器还需要层合并再输出到屏幕上。

    >即使没做动画，改到影响布局的样式也会触发回流、重绘。
3. 创建 composite layers（层、渲染层、复合层），让 GPU 参与合成。

    >GPU（图形处理器）擅长图形涉及的数学和几何计算，能分担 CPU 的工作。

    1. 提示浏览器把普通元素提升到单独一层

        1. `will-change: transform;`（现代浏览器优先）。
        2. `transform: translateZ(0);`（hack方式）。

        >有些情况无法互相替代。
    2. 自带单独层的元素：

        1. 使用加速视频解码的`<video>`元素。
        2. 拥有3D（WebGL）上下文或加速的2D上下文的`<canvas>`元素。
        3. Flash等混合插件。
    3. 其他提升至单独层的方法：

        1. `transform 3D`或`perspective`。
        2. 下层兄弟节点已单独成层时，上面的元素即使没设硬件加速样式，也可能为了维持层叠顺序单独成层。
        3. 对自己的`opacity`做CSS动画或使用一个动画变换的元素。
        4. 拥有加速CSS过滤器的元素。
        5. 某个后代节点已单独成层。

    >有时，虽然提升元素，却仍需要repaint。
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
        4. 把耗时长的JS代码放到`Web Worker`中去做。
        5. 用操作class替代~~直接操作CSS属性~~。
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
            >/* bad：强制同步布局，可能产生布局抖动 */
            >dom.forEach(function (elem) {
            >    if (window.scrollY < 200) { // 计算读取layout
            >        elem.style.opacity = 0.5;   // JS写入样式
            >    }
            >});
            >
            >/* good：先读后写 */
            >if (window.scrollY < 200) { // 计算读取layout
            >    /* 批量JS写入样式 */
            >    dom.forEach(function (elem) {
            >        elem.style.opacity = 0.5;
            >    });
            >}
            >```
            ></details>
        2. 避免布局抖动

            >布局抖动（layout thrashing）：快速多次进行强制同步布局。
        3. 在文档外改好 DOM 再插入或替换。也可先设 `display: none;`，改完再恢复显示。
        4. `position: absolute/fixed;` 脱离普通流，可减少回流影响。
        5. 使用[`flex`](./弹性盒子（Flexbox）.md)布局（对于相同数量的元素、视觉外观，flex布局的时间更少）。
    4. 简化绘制的复杂度、减小绘制区域

        合理划分层，动静分离，可避免大面积重绘。
    5. 优先使用层（composite layers）来统一操作动画，并控制层数量

        若元素仅改变composite，则将其提升至单独的层。

        1. 只使用`transform/opacity`来实现动画效果。
        2. 用`will-change/translateZ`属性把动画元素提升到单独的层中。
        3. 避免滥用层提升、避免创建过多层（更多的层需要更多的内存和更复杂的管理）。
        4. 3D 硬件加速可能让 Chrome 多建层。试着调整 `z-index`，看能否减少多余的层。
    6. 对用户输入、滚动事件进行[函数防抖](../JS学习笔记/README.md#函数防抖函数节流)处理

        >滚动会触发高频率重新渲染，scroll事件的处理函数也会被高频率触发。

        1. 避免使用运行时间过长的事件处理程序，它们会阻塞页面的滚动渲染。
        2. 避免在事件处理程序中修改样式属性。
        3. 对事件处理程序去抖动（debounce），存储事件对象的值，然后在`requestAnimationFrame`回调函数中修改样式属性。
6. 经验：

    1. 追查性能问题、优化动画时：
        1. 打开**Layer Borders**、**Paint Flashing**选项；
        2. 使用Chrome [Performance](https://developers.google.com/web/tools/chrome-devtools/evaluate-performance/timeline-tool)工具检查。
    2. 低性能设备（Android）优先调试。

        1. （除了**CSS3旋转属性**与**内嵌滚动条**同时出现无法解决）样式问题都可以像处理ie6问题一样通过真机试验出解决方案。
        2. 有些低版本机型会有类似ie6的CSS问题，包括**CSS3的厂商前缀（`-webkit-`等）**、**层叠关系（`z-index`）**，并且要更注意**渲染性能（层产生）**。
    3. 字体模糊或抖动、图像锯齿等，可以考虑交由GPU处理。
    4. `transform: translate`进行非整数平移时，会产生模糊（注意百分比可能会计算成非整数）。
    5. <details>

        <summary>制作动画，最好从设计师那里获得 动画demo + 动效参数文档（对象、变化属性、时机时长、缓动函数）。</summary>

        ![动效参数文档](./images/motion-design-parametric-document-1.png)

        >一份清晰的标注文档，能将动效的细节参数跟开发更好的明确下来；开发也能够减少动画流程记忆，加快动画开发效率。

        </details>

    - Windows 给 `微软雅黑` 等字体做 Hint 时，可能出现模糊、笔画高低不平。[如何在 Windows 上享受更棒的字体渲染  | 实用技巧](https://sspai.com/post/52557)

        前端解决方案（避免Hint导致以上问题）：替换字体、提升`font-size`、去除粗体。如：微软雅黑，≥17px的粗体，≥14的非粗体。

        >**分辨率低**或**字太小**时，Windows 用 Hint 调整笔画，让字更清楚。
        >
        >是否调整要看字体里的 GASP 表。表不完善，反而可能调错。

### 水平居中、垂直居中
1. 水平居中

    1. 内容宽度确定

        ```css
        .son {
            width: 宽度;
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

                    font-size: ;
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

                        font-size: ;
                    }
                }
                ```
            2. 额外元素：

                ```html
                <style>
                    .father {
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

                        font-size: ;
                    }
                </style>

                <div class="father">
                    <span></span>
                    <div class="son"></div>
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

    >`float` 能填进**后面节点**的水平 `margin`。后面的 `padding`、前面节点的水平 `margin` 都填不进去。

    1. 中间内容自适应，两边固定（中间内容最后加载）

        ```html
        <style type="text/css">
            .float-l {
                float: left;
                _display: inline;
                width: 左边块宽度;
            }
            .float-r {
                float: right;
                _display: inline;
                width: 右边块宽度;
            }
            .middle {
                margin-left: 大于等于左边块宽度;
                margin-right: 大于等于右边块宽度;
            }
        </style>

        <div class="clearfix">
            <div class="float-l">左边内容</div>
            <div class="float-r">右边内容</div>
            <div class="middle">中间内容</div>
        </div>
        ```

        >1. DOM结构不能颠倒，需要中间结构放最后;
        >2. 节点上能设定`clear: both;`。
    2. 中间内容自适应，两边固定（中间内容最先加载）

        >所谓的「双飞翼布局」。

        ```html
        <style type="text/css">
            .main-out,
            .float-l,
            .float-r {
                float: left;
                _display: inline;
            }
            .middle-out {
                width: 100%;
            }
            .middle-in {
                margin: 0 大于等于右边块宽度 0 大于等于左边块宽度;
            }
            .float-l {
                width: 左边块宽度;
                margin-left: -100%;
            }
            .float-r {
                width: 右边块宽度;
                margin-left: -左边块宽度;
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

        >1. DOM结构不能颠倒，需要中间结构放最前;
        >2. 节点上能设定`clear: both;`。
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

        >1. DOM结构不能颠倒，需要中间结构放最后;
        >2. 节点上能设定`clear: both;`;
        >3. 完全由内容决定布局；
        >4. 第一块内容要给第二块内容留下足够空间，否则第二块放不下会整个换行；第一块+第二块要给第三块留下足够空间，否则第三块放不下会整个换行。
    </details>
3. `table`（legacy）

    父`display: table;`，子`display: table-cell;`（子项会划分父级剩余空间）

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

    CSS由JS生成而不是~~在外部文件（.css文件或CSS预处理器文件）中定义~~。

    1. [styled-components](https://github.com/styled-components/styled-components)

        生成随机类名的某HTML标签的新组件（在运行时解析样式并动态插入样式）。
    2. [emotion](https://github.com/emotion-js/emotion)
    3. 模板 内联样式（如：react`<div style=styles.div1>; const styles = {div1:{}}`、vue`<div :style="stylesDiv">; data () { return {stylesDiv:{}} }`）
3. 原子化CSS（Atomic CSS）：[tailwindcss](https://github.com/tailwindlabs/tailwindcss)、[unocss](https://github.com/unocss/unocss)

    CSS样式库，一个个类名代表一个个CSS属性，拼凑的各类名替代拼凑的各CSS属性。

>随着CSS发展，比如嵌套、`&`等已经在原生CSS支持了，可能简单的情况下不需要CSS预处理器。

### 样式隔离方案
1. 利用命名规则避开冲突。是约定规则，容易出纰漏。

    1. BEM（以及变种）
    2. Sass/Less/Stylus等CSS预处理器

        利用样式嵌套。
2. 通过编译生成，依赖构建期打包

    1. CSS Modules

        通过编译生成不冲突的hash类名。
    2. CSS in JS

        构建生成不冲突的样式，随机类名方案、内联样式方案。
    3. vue scoped

        通过编译生成hash的DOM属性和对应样式，如：`<div class="a" data-v-039c5b43>`，`.a[data-v-039c5b43] {}`。
3. 浏览器原生支持

    1. Shadow DOM

        浏览器原生CSS沙箱支持。
    2. `<iframe>`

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

    1. CSS属性名和属性值：不区分大小写。

        >`content`的属性值区分大小写。`font-family`的属性值不区分大小写。
    2. CSS选择器：

        1. 大部分不区分大小写；
        2. `类选择器`、`ID选择器`、`自定义属性的属性选择器的属性值`区分大小写。
    3. CSS变量：区分大小写。
    4. HTML标签：不区分大小写。
    5. HTML标签的属性名和属性值：

        1. 属性名不区分大小写；

            >自定义属性的属性名也不区分大小写。
        2. 大部分属性值不区分大小写；
        3. `class`、`id`、`value`、`自定义属性`等的属性值区分大小写。
    6. JS相关：

        1. `attribute`不区分大小写（`.attributes`、`.getAttribute/setAttribute/removeAttribute/hasAttribute/toggleAttribute`）
        2. `property`的属性名是固定的，不因为`attributes`而改变。

3. 引号使用

    1. HTML标签的`attribute`的值、CSS样式属性的值（如：`content`、`font-family`、`quotes`）：

        >除了有空格之外，都允许不加引号。建议：HTML标签的`attribute`的值都添加，CSS样式属性的值都不添加。

        双引号`"`
    2. JS代码的字符串：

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
        2. 有利于SEO（爬虫依赖于标签来确定上下文和各个关键字的权重）。
        3. 方便其他设备解析（如：屏幕阅读器、盲人阅读器、移动设备）以特殊方式渲染网页。
        4. 便于团队开发和维护，更具可读性、减少差异化。
    2. 合理减少层级嵌套，行内元素不要嵌套块级元素（如：`<a>`不嵌套`<div>`）。
    3. 用父节点的class去管理子节点。
    4. 有些WAP端（如：Android各奇葩机型）页面的点击按钮制作大一些，否者难以点击触发JS效果。
6. CSS编码规范

    绝大部分同意[fex-team:tyleguide](https://github.com/fex-team/styleguide/blob/master/css.md#css编码规范)。

    >可以设置为IDEs的**Reformat Code**的排版样式。
7. CSS注释方式

    除了普通注释之外，还可以把注释内容放在根元素的伪元素中：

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
    ><summary>告诉搜索引擎「不要跟踪此网页上的链接」或「不要跟踪此特定链接」</summary>
    >
    >1. 可以用于阻止在PR值高的网站上以留言等方式添加链接从而提高自身网站排名的行为，以改善搜索结果的质量，防止垃圾链接的蔓延。
    >2. 网站站长也可对其网页中的付费链接使用nofollow来防止该链接降低搜索排名。
    >3. 对一些重要度低的网页内容使用nofollow，还可以使搜索引擎以不同的优先级别来抓取网页内容。
    ></details>
5. 404和5xx错误需要制作页面。
6. 没有设置宽度的`float`元素，其宽度等于子节点宽度：

    1. 主流浏览器等于最外层子节点宽度。
    2. ie6等于所有子节点中最大的宽度。
7. `inline`、`inline-block` 之间的缝，常是标签间的空白符按字号占了宽度。

    1. 把`inline`、`inline-block`节点设置为`block`。
    2. 给父级节点设置`font-size: 0;`（可用此方法排查是否是空格造成的）。
8. 加载 CSS 文件时，不一定马上请求里面所有背景图。

    浏览器通常等节点用到对应的 `background` 才请求 URL。可借这个请求上报用户操作，但节点隐藏时也可能加载，不能凭请求判断用户真看到了背景。
9. 使用动态DOM加载，替代内容的`display: none;`（免去构建复杂的DOM）：

    1. `<script type="text/template"></script>`
    2. `<template></template>`
    3. `<textarea style="display:none;"></textarea>`
10. WAP 等支持伪元素的页面，用 `:before/after` 加装饰，少写标签。
11. `content` 可放固定的 `：`、`展开/收起` 等。像 `楼主` 这样跟业务走的文字放在内容里。
12. 单选`<input type="radio">`、多选`<input type="checkbox">`按钮开关自定义样式：

    用 `<label>` 的 `for` 关联 `<input>` 的 `id`。点击 label 就能切换选中状态。隐藏原控件外观，用 `input:checked + 兄弟节点` 画选中样式，不用 JS。
13. 输入框仅输入数字的：

    1. `<input type="number" pattern="[0-9]*" onchange="处理函数">`
    2. <details>

        <summary>处理函数（jQuery）</summary>

        ```js
        $(输入框).on('change', function () {
            const $this = $(this);
            let val = $this.val();

            val = parseFloat(val.split('.').slice(0, 2).join('.'));  // 去除多余的小数点（type="text"才有用）

            if (Number.isNaN(val)) {    // 去除无效输入
                val = 默认值;
            } else {    // 处理最小最大值
                val = Math.max(Math.min(val, 最大值), 最小值);
            }

            if (val.toString().split('.')[1] && val.toString().split('.')[1].length > 小数位数) {  // 保留小数位数
                val = val.toFixed(小数位数);
            }

            $this.val(val);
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
15. Android2.3出现渲染问题可以在渲染错误的节点上添加`position: relative;`（类似ie6的haslayout）。
16. 避免：

    1. 避免~~放大、缩小图片~~，使用原始大小展现。
    2. 避免使用不可缓存且增加额外HTTP请求的 ~~<iframe>~~。
17. 超出内容区域的内容：

    1. 用绝对定位把内容设置在外部

        超出内容区的绝对定位元素包在 `overflow: hidden;` 的父级里，别直接放在 `<body>` 下。
    2. ~~大背景模式~~
18. `CSS.supports(CSS语句[, 值])`判断浏览器是否支持一个给定CSS语句。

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
    | `filter: drop-shadow()` | 图片、SVG、等有alpha通道的元素 | ✅ | ❌ | ❌ |

    **用`filter: drop-shadow`（图像本身形状和alpha通道的阴影）替代`box-shadow`（盒阴影）**
23. 视口里**增删节点**时，浏览器可能自动调整滚动位置，尽量让顶部内容留在原位。
24. `overflow: hidden`无法处理`position: fixed`的子孙节点。

    `clip-path`可以裁剪大部分情况下的子孙节点（如：`position: fixed`的子孙节点）。
25. `position: fixed` 通常相对视口定位。祖先设了下面这些属性时，定位参照可能换成该祖先。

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

    1. 优先级（从低到高）：

        >低等级的权重值叠加再多，也无法大于高等级的权重值（一个[反例](http://www.zhangxinxu.com/wordpress/2012/08/256-class-selector-beat-id-selector/)）。

        1. **1级**：

            元素选择器（type selectors）、伪元素选择器（pseudo-elements）。
        2. **2级**：

            类选择器（class selectors）、伪类选择器（pseudo-classes）、属性选择器（attribute selectors）。
        3. **3级**：

            ID选择器（ID selectors）。
        4. **4级**

            `style`内嵌样式（HTML标签的`style`属性值）。
        5. **5级**

            `!important`。

        - 不改变权重：

            `*`、关系符号（`,`、` `、`>`、`+`、`~`）、`:not()`。
    2. 原则：

        1. 元素应用属性值规则：

            1. 应用**权重大的**。
            2. 权重相等，应用**文档顺序最后的**（外联与内联之间也按文档顺序排列）。

            - 不影响应用：

                1. ~~元素在文档的位置、选择器间的距离。~~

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
                2. ~~样式相对于元素的位置。~~

                    >无视样式距离元素的相对位置（外联与内联），仅取决于样式与样式之间的文档顺序。
        2. 优先级基于形式，而不是结果。

            >e.g. `[id=foo]`依然是属性选择器优先级（2级），而不是~~ID选择器优先级（3级）~~。
        3. 继承祖先元素的样式，优先级永远低于目标元素。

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

    1. 样式系统**从右向左**进行规则匹配

        1. 只要当前选择符的左边还有其他选择符，样式系统就会继续向左移动，直到找到和规则匹配的元素或因为不匹配而退出。
        2. 选择器最右边的选择符是决定效率的**关键选择器**，越具体的关键选择器，其性能越高。

        >从右往左匹配，能更早排除不符合的节点。[Stack Overflow: Why do browsers match CSS selectors from right to left?](https://stackoverflow.com/questions/5797014/why-do-browsers-match-css-selectors-from-right-to-left)
    2. 效率（从高到低）

        1. ID选择器
        2. 类选择器
        3. 元素选择器
        4. 相邻兄弟选择器（`+`）
        5. 子元素选择器（`>`）
        6. 后代元素选择器（` `）
        7. 通配符选择器（`*`）
        8. 属性选择器
        9. 伪类选择器、伪元素选择器

        >最右边是标签名时，候选元素可能很多。只需查父级就用 `>`，省得一路往上找。最右边是 ID 或 class 时，候选通常少些。
    3. 避免使用 ~~@import~~，只用`<link>`；避免使用~~CSS表达式（CSS expression）~~。
    4. 移除空CSS规则、合理使用`display`、不滥用`float`、不滥用Web字体。
3. [类型](#选择器类型)

### CSS继承
>1. 初始值：该默认值由官方CSS规范定义（对于继承属性，初始值只能被用于没有指定值的根元素上；对于非继承属性，初始值可以被用于任意没有指定值的元素上）
>2. user agent stylesheet：浏览器默认样式表，不同浏览器不同。
>3. ~~user style sheets：用户自定义的CSS。~~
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

        将属性设置为其父元素对应属性的计算值（仅一层父级，不会再向上继承祖先级），可用于：`继承属性/非继承属性`。
    2. `initial`

        将属性设置为其初始值（初始值不是user agent stylesheet，初始值由官方CSS规范定义）。

        >在继承属性上，初始值可能是意外的（因为是针对文档根元素）。应该使用`inherit/unset/revert`关键字替代。
    3. `unset`

        若该属性默认可继承，则值为`inherit`；否则值为`initial`。
    4. `revert`

        >CSS4。
    5. `all: inherit/initial/unset/revert`

        将该元素所有属性（除了`unicode-bidi`、`direction`和`--`开头的自定义属性）重置为：`inherit/initial/unset/revert`。

### CSS盒模型
1. 每个元素都被表示为一个矩形的盒子，盒子有四个边：

    外边距边（margin）、边框边（border）、内填充边（padding）、内容边（content）。
2. `box-sizing`值：

    >以宽度为例。

    1. `content-box`（默认）

        布局所占宽度 = width + padding左右 + border左右
    2. `border-box`

        布局所占宽度 = width = content + padding左右 + border左右
    3. ~~`padding-box`~~

        （已废弃）
3. [margin合并](#margin合并)

>ie低版本盒模型比较特殊。

### `margin`合并
1. 普通流中，父子或兄弟块元素**垂直方向**上相邻的外边距可能合成一个（collapsed margin）。

    1. 毗邻：是指没有被**非空内容**、**padding**、**border**或**clear**分隔开。
    2. `float: left/right`、`position: absolute/fixed` 脱离普通流。flex 子项的外边距也不合并。
2. 容器建立独立的BFC后，其外边距与子元素的外边距不合并；同一BFC内相邻块的外边距仍可能合并。

>ie6、7触发[haslayout](../兼容至ie6/README.md#haslayout)会影响margin合并的发生。

### BFC（Block Formatting Context）块级格式上下文

- <details>

    <summary>W3C定义</summary>

    1. 浮动、绝对定位、`inline-block`、`table-cell`、`table-caption`，以及 `overflow` 计算值为 `hidden`、`auto`、`scroll` 的块级盒子，都会为内容创建 BFC。
    2. BFC 里的块从上往下排。间距看 margin，相邻的垂直外边距可能合并。
    3. 从左往右排时，盒子的左外边缘贴容器左边，从右往左则贴右边。旁边有浮动也一样，除非盒子自己建了新 BFC。
    </details>

1. BFC 是一块独立的布局区域。e.g. 容器建了 BFC，子元素的 margin 就不会和容器的合并。
2. 建立 BFC 的常用写法

    1. `float: left / right;`
    2. `overflow: hidden / auto / scroll;`
    3. `display: flow-root / inline-block / table-cell / table-caption;`（`flex`和`inline-flex`建立弹性格式化上下文）
    4. `position: absolute / fixed;`

>ie6、7不支持BFC，但是有[haslayout](../兼容至ie6/README.md#haslayout)。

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
    8. `-webkit-overflow-scrolling`属性值为`touch`的元素。
    9. `filter`属性值不为~~none~~的元素。
    10. `mix-blend-mode`属性值不为~~normal~~的元素。
    11. `perspective`属性值不为~~none~~的元素。
    12. `isolation`属性值为`isolate`的元素。
2. 层叠顺序（stacking order）

    `z-index`

    - 比较2个元素的层叠顺序：

        1. 上溯找到此2个元素同时最接近的祖先元素；
        2. 此祖先元素分别向2个元素搜索到的第一个**层叠上下文**元素进行对比层叠顺序（`z-index`）

        >[CodePen demo](https://codepen.io/realgeoffrey/pen/oNNeNLJ)
3. `z-index`使用注意

    1. 应该只给堆叠在一起的节点设置此属性。
    2. 尽量在页面中不要使`z-index`的数值`> 4`，否则就要考虑是否过度使用此属性。

- 分层实践

    不同层之间的层叠顺序已先确定，高`z-index`层内部所有内容均会遮盖低`z-index`层内部所有内容。层内部可以再继续分层。

    ```html
    <main class="main">
      <section class="layer layer--1">
        内部再进行z-index排序，不会影响外层.layer的排序（layer--1的内容永远会被layer--2层遮盖）
      </section>
      <section class="layer layer--2">
        内部再进行z-index排序，不会影响外层.layer的排序（layer--1的内容永远会被layer--2层遮盖）
      </section>
    </main>
    ```

    ```scss
    .main {
      position: relative;
      /* 高、宽 */
    }
    .layer {
      position: absolute;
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
    >var mql = window.matchMedia('(prefers-color-scheme: dark)') // 深色方案
    >
    >mql.addEventListener('change', function () {
    >  console.log(this.matches, this)
    >})
    >```
    ></details>

### 块级元素的`width`
1. `auto`（默认）：

    换算具体值为：**本元素width = 父级width - 本元素（margin + padding + border）水平值**。

    >当块级width为默认的auto时，设置负的水平margin会使width增加。
2. `100%`：

    父级的px为自己的px。

### 使元素强制表现为`block`的CSS设置
1. `float: left/right;`
2. `position: absolute/fixed;`

>意味着有以上CSS属性的行内标签可以当做块级标签使用。

### 换行属性
1. 单词内断字

    >`word-break`、`overflow-wrap` 默认都是 `normal`。单词放不下就整个移到下一行，还放不下就溢出。

    1. `word-break: break-all;` 本行放不下，直接断字。
    2. `overflow-wrap: break-word;`（别名 `word-wrap`）先整词换行，下一行也放不下才断字。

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
    2. `wrap`：换行，第一行在上方。
    3. `wrap-reverse`：换行，第一行在下方。
5. `word-spacing` 调整词间空白。
6. `letter-spacing` 调整字符间距。

### CSS的小数、百分比
1. 浏览器布局支持小数CSS像素；绘制边界和读取DOM尺寸时要区分单位与精度。

    1. `getBoundingClientRect().width`可返回小数，`offsetWidth`返回整数CSS像素。
    2. 绘制边界可能对齐到设备像素，结果与设备像素比和缩放有关。

2. 多个浮动子节点的百分比宽度近似合计100%时，边缘可能有细小误差

    <details>
    <summary>设置百分比宽度时，用百分比小数点后<strong>六位</strong>的四舍五入值可以兼容大多数浏览器</summary>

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

    相对于节点自己的font-size的倍数（先计算出自己的font-size最终值）。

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
    >包含块不一定是父元素。常见布局下，`static/relative` 看父级块容器，`absolute` 找最近的定位祖先（如 `relative/absolute/fixed`），`fixed` 通常看视口。
    ></details>

    1. 乘以包含块的`width`：

        `margin`、`padding`、`left`、`right`、`width`、`max-width`、`min-width`、`text-indent`、`grid-template-columns`、`grid-auto-columns`、`column-gap`
    2. 乘以包含块的`height`：

        `top`、`bottom`、`height`、`max-height`、`min-height`、`grid-template-rows`、`grid-auto-rows`、`row-gap`
    3. 乘以继承的`font-size`：

        `font-size`
    4. 乘以节点自己的`font-size`：

        `line-height`
    5. 乘以节点自己的`line-height`：

        `vertical-align`
    6. 乘以节点自己的`width/height`：

        >x 轴按自身宽度算，y 轴按自身高度算。也能用 `calc`，e.g. `calc(100% - 50px)`。

        `border-radius`、`background-size`、`translate`、`transform-origin`、`zoom`、`clip-path`、`border-image-width`
    7. 乘以主轴长度（`flex`）：

        `flex-basis`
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
        3. `filter`系列函数
    9. 节点自己是`position: absolute;`：

        离它最近（就近原则）的`positon: relative/absolute/fixed;`的祖先元素；若没有，则相对于视口。
    10. 节点自己是`position: fixed;`：

        相对于视口。

    >若某个元素设置了百分比的属性，则后代元素继承的是这个元素计算后具体的px值。

### `line-height`
- 值的不同情况：无单位数字、带单位值、百分比、`normal`

    其中的`em`、`%`、`无单位数字`，都是相对于元素自身最终的font-size值的倍数。

    - `line-height`是继承属性：

        1. `em`和`%`是计算出具体px再向后继承（其子节点的line-height=父级给的具体px）。
        2. 无单位数字继承的是系数。子级行高 = 继承的系数 × 自己的 `font-size`。

1. 单行文本情况下：

    1. 行内元素的高度由`line-height`决定。
    2. 块级元素的高度先由`height`决定，若没有设置`height`再由`line-height`决定（ie6是`line-height`优先决定）。
2. 元素高度表现为：

    **内容区域（content area） + 行间距（vertical spacing） = 行高（line-height）**

    >1. 内容区域（鼠标选中后的高度）：只与`font-size`、`font-family`有关，与 ~~`line-height`~~ 无关。
    >2. 行间距：摇摆不定，可以为负值，仅为达成以上等式而变化。若行高小于内容区域，则行间距是负数，此时文字被裁切，上下行间部分重合。

>ie6以及部分浏览器不能用line-height控制图片与文字的对齐位置，使用其他垂直居中方式（如：使用`display: flex; align-items: center;`）。

### `<img>`的`src`属性

1. 不要用**空的`<img>`加上背景来用作默认图**，必须用其他标签来替代。
2. 透明图片会透出 `<img>` 的背景。头像等占位图放在 [JS延时加载-图片lazyload](../JS方法积累/实用方法/README.md#jquery图片延时加载lazyload) 前当默认图，别放背景里。
3. 隐藏没有`src`属性或`src`属性为空的`<img>`：

    ```css
    img[src=""] {   /* ie8+ */
        visibility: hidden; /* 属性为空隐藏 */
    }
    img:not([src]) {    /* ie9+ */
        visibility: hidden; /* 属性不存在隐藏 */
    }
    ```
4. （PC或WAP）下载保存的图片，与图片的`style`、节点属性等无关，仅与图片资源本身有关。
5. `<img>` 地址为空或出错，浏览器可能显示灰框和错误图标。监听 `error` 换成默认图，见 [默认图组件](../JS方法积累/实用方法/README.md#react默认图组件)。

- `<img>`CSS相关特性：

    1. 设置`<img>`中[可替换元素](https://developer.mozilla.org/zh-CN/docs/Web/CSS/Replaced_element)的位置、拉升：`object-position`、`object-fit`。

        >类似于针对背景图的位置、拉升：`background-position`、`background-size`（当`background-repeat: no-repeat`时）。
    2. `<img>` 默认 `display: inline`，但有图片原始宽高，看起来像 `inline-block`。
    3. `<img>`可以设置`vertical-align`来指定与其他行内元素的垂直对齐方式。

        >`vertical-align`用来指定`inline`、`inline-block`、`table-cell`元素的垂直对齐方式。

### 安全区域适配
1. iOS

    iPhone 安全区域（[Apple: Layout — Safe areas](https://developer.apple.com/design/human-interface-guidelines/layout#Safe-areas)）就是下图蓝色区域，内容不会被圆角（corners）、刘海（sensor housing）、小黑条（Home Indicator）挡住。

    ![Chrome任务管理器图](./images/safe-area-1.png)

    - 针对iPhone X之后的全面屏：

        1. 设置`viewport-fit=cover`

            `<meta name="viewport" content="其他..., viewport-fit=cover">`
        2. 使用iOS11新特性CSS变量

            1. `safe-area-inset-left`：安全区域距离左边边界距离
            2. `safe-area-inset-right`：安全区域距离右边边界距离
            3. `safe-area-inset-top`：安全区域距离顶部边界距离
            4. `safe-area-inset-bottom`：安全区域距离底部边界距离

            - `constant(变量名)`、`env(变量名)`进行使用

                >iOS的专属CSS方法，包括：
                >
                >    1. iOS11~11.2：`constant`
                >    2. iOS11.2+：`env`、`min`、`max`

        <details>
        <summary>e.g.</summary>

        ```html
        <meta name="viewport" content="width=device-width, viewport-fit=cover">
        ```

        ```css
        height:60px;                                          /* 兼容其他 */
        height:calc(60px + constant(safe-area-inset-bottom)); /* iOS < 11.2 */
        height:calc(60px + env(safe-area-inset-bottom));      /* iOS >= 11.2 */


        padding-bottom: 0;
        padding-bottom: constant(safe-area-inset-bottom);
        padding-bottom: env(safe-area-inset-bottom);

        padding-left: max(12px, env(safe-area-inset-left))    /* iOS >= 11.2 */
        padding-right: min(12px, env(safe-area-inset-right))  /* iOS >= 11.2 */
        ```
        </details>
2. Android

    1. 针对Android的刘海屏、水滴屏等问题，写个固定值笼统处理。
    2. Android 各机型、App 差异大。要精确适配，让客户端取安全区域高度，传给页面设样式。

### 滚动条
1. `overflow-x`、`overflow-y` 相同可合写为 `overflow`。一边是 `hidden/scroll/auto` 时，另一边的 `visible` 会算成 `auto`。
2. 默认滚动条均来自`<html>`（而不是`<body>`）

    因此，除去默认滚动条应在`<html>`上设置`overflow`值。
3. JS获取文档滚动高度为：

    1. `document.body.scrollTop || document.documentElement.scrollTop`
    2. jQuery：`$(window).scrollTop()`或`$(document).scrollTop()`；Zepto：`$(window).scrollTop()`
4. 滚动条会占用容器的可用高度或宽度（[JS获取滚动轴宽度（或高度）](../JS方法积累/实用方法/README.md#原生js获取滚动条宽度或高度)）。

    >针对右边滚动条：（除了`<html>`的）DOM的滚动条，可以设置`margin-right: -某px;`（[`width: auto;`](#块级元素的width)）[使滚动条向右移动、移出此DOM容器（`padding-right: 某px;`可以产生与滚动条的间隔）](./实现具体业务.md#滚动条在容器外部)。
5. 能滚动的DOM（父`overflow`值非 ~~`hidden`~~）在iOS有额外滚动距离的效果，导致被遮盖的节点被显露：

    可以在父级设置`overflow: hidden`阻止滚动，从而规避需要被遮盖的节点被显露。

### `@font-face`
>用 [www.iconfont.cn](https://www.iconfont.cn/) 生成字体图标。每个图标对应一个 Unicode 码位，也能用已有文字的码位。

1. 加载

    1. `@font-face`的`src`中加载的字体地址受跨域的约束，若想跨域加载字体，则需设置CORS。
    2. 加载字体时机：

        1. ie8：定义了`@font-face`，就会去下载字体，不论实际有没有应用该字体。
        2. Firefox、ie9+：定义了`@font-face` 且 页面有元素应用了该字体，就会去下载，不论该元素是否有文本内容。
        3. Chrome、Safari：定义了`@font-face` 且 页面有元素应用了该字体 且 该元素有文本内容，才会去下载字体。
    3. 兼容多种浏览器的兼容写法：

        >参考：[iconfont：代码应用](https://www.iconfont.cn/help/detail?spm=a313x.7781069.1998910419.d8d11a391&helptype=code)。

        ```html
        <style>
        @font-face {
          font-family: "某字体族名";
          src: url('iconfont.eot'); /* IE9 */
          src: url('iconfont.eot?#iefix') format('embedded-opentype'), /* IE6-IE8 */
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

        `content: "\16进制数";`
    2. HTML：

        `&#x16进制数;`或`&#10进制数;`

        ><details>
        ><summary>HTML的字符实体（character entity）：<code>&名字;</code>或<code>&#序号;</code>（序号：<code>x16进制数</code>或<code>10进制数</code>）</summary>
        >
        >用于显示保留字符（否则将被解释为HTML代码）和不可见字符。[官方实体清单](https://html.spec.whatwg.org/multipage/named-characters.html)。
        ></details>
    3. JS：

        `dom.innerHTML =`

        1. `'&#x16进制数;'`或`'&#10进制数;'`（都可省去`;`）；
        2. `'\u4位16进制数'`或`'\u{16进制数}'`或`'\x2位16进制数'`或`'\3位8进制数'`。

            >数字数量有限制：[Unicode](../程序员的自我修养/README.md#unicode)。

### `text-align: justify;`
`text-align`：定义行内内容（如：文字）如何相对它的块父元素对齐。并不控制块元素自己的对齐，只控制它的行内内容的对齐。

1. `text-align: justify;`：文字向两侧对齐，但对最后一行无效。
2. `text-align-last`：文本中最后一行对齐规则。
3. `text-align: justify-all;`：和`justify`一致，且最后一行也是文字向两侧对齐。

>不推荐中文的文章用这个属性值，建议用默认或者`text-align: start;`；对固定的文本可以使用这个属性，达到设计稿效果。

### CSS渐变
CSS渐变是以CSS背景图的形式展示，但没有内在尺寸（没有固定大小、也没有宽高比），其实际大小取决于其填充元素大小。

1. 可以添加在[CSS背景图](https://developer.mozilla.org/en-US/docs/Web/CSS/image)能添加的地方。

    如：`background-image`、`list-style-image`、`border-image-source`、`cursor`、`mask-image`、`shape-outside`、`mask-border-source`、等。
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
    background-image: linear-gradient(to right, rgb(255, 254, 184), rgb(247, 190, 61));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    ```

### 裁剪属性
1. `clip-path`

    >~~`clip`~~ 已废弃。

    裁剪出元素的可显示区域。区域内的部分显示，区域外的隐藏。

    >被裁剪过的元素，其BFC占用的位置不会变化，只是把裁剪区域外的元素内容隐藏、透明了。裁剪区域外对其他元素而言是透明的，堆叠会直接显示其他元素。
2. `object-fit`

    对可替换元素（如：`<img>`、`<video>`）的拉升，超出容器部分被裁剪掉。
3. `background-clip`

    背景运用到哪里（如：背景延伸到`border`、`padding`、`content`、文字），和裁剪无关。

### `table-layout`
1. `auto`（默认）

    1. 在`<td>`或`<th>`上设置的宽度为“建议宽度”，但内容优先。
    2. 没有设置宽度的项平分父级余下的宽度。若所有项都设定宽度则所有项内容占满之后按（某个逻辑）比例分父级余下的宽度。
    3. 内容撑开`<table>`
2. `fixed`

    >整个表格在首行被下载后就被解析和渲染。更快完成渲染，性能更优。

    1. 第一行`<th>`或`<td>`（或第一行`<col>`、`<colgroup>`）宽度决定所有行宽度。设置的宽度为强制宽度，忽略内容宽度。
    2. 没有设置宽度的项平分父级余下的宽度。若所有项都设定宽度则所有项按比例分父级余下的宽度。
    3. 内容不撑开`<table>`

>`<table>`（`display: table;`）里的 `<td>`、`<th>`（`display: table-cell;`）默认垂直居中，用 `vertical-align` 调整。

### 横竖屏切换（模拟手机屏幕旋转）
>1. 旋转效果的节点，若要增加内嵌滚动条，则不能在此节点上增加`border-radius`，否者滚动条横竖轴颠倒。
>2. 部分 Android 或低端机旋转后，内嵌滚动条（`overflow: hidden/auto;`）会出问题。试试去掉容器的 `border-radius`，或给兄弟节点加 `z-index`。有的 WebView 会把横竖轴弄反，没法兼顾**旋转和内嵌滚动**。
>
>- 其他解决方案：使用按钮（控制翻页或JS滚动）替代内嵌滚动条；使用`touchmove`实现滑动页面。

1. 媒体查询控制横竖屏添加旋转属性

    ```css
    @media (orientation: portrait) {
        .dom {
            transform: rotate(90deg);
        }
    }
    @media (orientation: landscape) {
        .dom {

        }
    }
    ```
2. 旋转使用的媒体查询：

    >要求：页面没有滚动条，内容都在一屏视口内；设计稿只有一份，但要适应各种分辨率机型。

    1. 因为浏览器都有头尾栏，所以要额外扩展横竖屏的媒体查询范围（大、小两方面都要扩展）。
    2. 竖屏（`orientation: portrait`）根据`width`，横屏（`orientation: landscape`）根据`height`。
3. 用JS方法控制：[模拟手机旋转](../JS方法积累/实用方法/README.md#jquery模拟手机旋转使页面都以横屏展示)。

---
## HTML + CSS

### 禁用`<a>`的鼠标、键盘事件
1. `pointer-events: none;`穿透`<a>`的鼠标事件（包括点击和hover等，因为点击不到所以JS事件也不会触发）。
2. 不设置`href`属性，可以忽略键盘索引（tab键无法切换到）。

```html
<a style="pointer-events: none;">禁用鼠标和键盘的链接</a>
```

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
        >6. `A || B` 列选择器，B 在 A 指定的表格列中。跨列的元素属于跨过的每一列。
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
    4. 伪元素选择器`::`（或`:`向下兼容）（Pseudo-elements）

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
            3. `:checked` 选中的 `radio`（单选框）或 `checkbox`（复选框）。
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
            12. `:empty` 没有子元素，也没有文本节点。
            13. `:not(selector)` 排除匹配 selector 的元素，selector 里别再嵌套 `:not`。
            14. `:target` URL 片段标识符指向的元素，通常按 id 匹配。
        4. 其他

            1. `:fullscreen`
            1. `:dir()`
            1. `:is()`
            1. `:where()`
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
            1. `:target-within`
            1. `:user-invalid`
            1. `:valid`
2. <details>

    <summary>jQuery专有选择器</summary>

    >来自：[jQuery:Selectors](https://api.jquery.com/category/selectors/)。

    jQuery兼容CSS所有选择器，并进行了扩展。

    >jQuery 专有选择器不属于 CSS 规范，不能直接用原生 `document.querySelectorAll` 加速。尽量先用标准选择器，再用 `filter`、`not`、`has`、`eq` 等方法筛选。

    1. `[attrName!=val]`

        匹配「attrName」属性不等于「val」的元素。
    2. `:first`

        匹配文档顺序的第一个元素。
    3. `:last`

        匹配文档顺序的最后一个元素。
    4. `:eq(num)`

        匹配文档顺序的第num个元素，0位第一个，-1为倒数第一个。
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

        匹配`['type=file']`的元素。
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

        匹配`[type=text]`的元素。
    18. `:selected`

        匹配选中的元素（适用于`<option>`）。
    19. `:parent`

        匹配一个包含任意子元素的元素。注意：文本节点也被看作子元素。
    20. `:contains(val)`

        匹配含有「val」字符串（区分大小写）的元素，可以是后代包含。
    21. `:animated`

        匹配此时处于动画进度中的元素。
    22. `:has(selector)`

        匹配符合「selector」选择器的元素。
    23. `:header`

        匹配`h1, h2, h3, h4, h5, h6`的元素。
    24. `:hidden`

        匹配隐藏的元素。
    25. `:visible`

        匹配显示的元素。

    </details>

### CSS变量（CSS Custom properties，CSS variables）
1. 变量名：

    以`--`开头，大小写敏感，不能包含 ~~`$`~~、~~`[`~~、~~`^`~~、~~`(`~~、~~`%`~~ 等字符。
2. 定义、使用：

    变量必须定义在某个选择器内部，嵌套作用域。

    ```css
    :root {
      /* 全局定义 */
      --main-color: red;    /* 必须定义在某个选择器内部 */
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
      color: var(--main-color2, yellow);   /* 因为变量未定义，因此 background:yellow */
      /* 第二个参数表示变量未定义时的默认值（不包括变量值不合法）。参数内部不处理逗号和空格 */

      background: var(--padding, yellow);  /* 因为变量的值不合法，因此 background这里未赋值 */

      height: var(--header-height);
    }
    ```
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

        1. 字符串：可以与其他字符串拼接
        2. 数值：

            1. 不可以与单位连用，要用`calc`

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
            2. 若变量值带有单位，则不能写成字符串。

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
