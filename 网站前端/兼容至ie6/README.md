# 兼容至ie6

>要兼容老 ie，从切第一张页面就开始测。等页面做完再修错位，改动会大得多。
>
>下面保留的是旧项目里的写法。复现时记下浏览器版本和文档模式，特别是 `DOCTYPE`、兼容性视图和 `X-UA-Compatible`。ie8 起可用 `document.documentMode` 看当前文档模式，同一浏览器不同模式下的表现可能不同。

## 目录
1. [兼容ie的手段](#兼容ie的手段)
1. [haslayout](#haslayout)
1. [ie6的bug调试](#ie6的bug调试)

---
### 兼容ie的手段
1. 根据不同的ie版本进行操作（hack）

    1. CSS 属性 hack（旧项目常见写法，不能单凭它们精确识别版本）：

        1. ie6：`_`(在属性之前)。
        2. ie6、ie7：`*`(在属性之前)。
        3. ie6、ie7、ie8(部分ie9、ie10)：`\9`（在属性结束、分号之前）。
        4. ie8、ie9、ie10、ie11：`\0`（在属性结束、分号之前）。
    2. HTML条件注释法：

        >ie5～9 的文档模式支持条件注释，ie10 标准模式起不再支持。下面按各版本默认模式举例。`lt` 小于，`lte` 小于或等于，`gt` 大于，`gte` 大于或等于，还可用 `()`、`!`、`&`、`|`。

        1. ie9-按条件执行（非ie浏览器和ie10+都当做注释不执行）：

            ```html
            <!--[if lt IE 8]>
            ie6、ie7
            <![endif]-->

            <!--[if IE 8]>
            ie8
            <![endif]-->

            <!--[if gte IE 8]>
            ie8、ie9
            <![endif]-->
            ```
        2. 非ie浏览器和ie10+都无差别执行，ie9-按条件执行：

            ```html
            <!--[if gte IE 8]><!-->
            ie8、ie9、ie10+、其他非ie
            <!--<![endif]-->

            <!--[if !IE]><!-->
            ie10+、其他非ie
            <!--<![endif]-->
            ```
    3. JS判断：

        >能直接检测需要的功能，就先检测功能。旧项目必须区分版本时，再看条件注释、文档模式和 `navigator.userAgent`，兼容性视图可能改变 UA。

        1. [HTML条件注释法判断ie6、7、8、9版本](../JS方法积累/实用方法/README.md#原生js判断ie6789版本)。
        2. [用户代理判断ie所有版本](../JS方法积累/实用方法/README.md#原生js判断ie所有版本)。

    ><details>
    ><summary>当时怎么选 PNG 图片格式</summary>
    >
    >1. 这里把每个通道 8 位的 RGB 图称为 PNG-24，带 alpha 通道的 RGBA 图称为 PNG-32。有的切图工具也把后者叫“透明 PNG-24”。
    >2. 当时测过的一批图，gulp 压缩后的 PNG-32、PNG-24 和 PNG-8 大小接近。换了图片内容、颜色数量或压缩参数，结果会变。
    >3. 纯透明区域通常容易压缩，但图片解码后仍要占内存。ie6 的半透明问题另看下面第 5 条。
    >4. 判断png类型：`file 文件名`
    >
    >    ```shell
    >    file *
    >    # 输出：
    >    /png-24.png:    PNG image data, 宽 x 高, 8-bit/color RGB, non-interlaced
    >    /png-32.png:    PNG image data, 宽 x 高, 8-bit/color RGBA, non-interlaced
    >    /png-8.png:     PNG image data, 宽 x 高, 8-bit colormap, non-interlaced
    >    ```
    ></details>
2. ie6/7替换写法：

    1. ie6 的浮动项与浮动方向同侧的 margin 可能加倍，可试 `_display: inline`。

        ```css
        .item {
            float: left;
            margin-left: 10px;
            _display: inline;
        }
        ```
    2. `display: inline-block`：

        ```css
        display: inline-block;
        *display: inline;
        *zoom: 1;
        ```
    3. `.clearfix:after {content: ""; display: table; clear: both;}`

        ```css
        .clearfix {*zoom: 1;}
        ```
3. ie6 中，内容可能把设得很小的 `height` 撑高，尤其是只有几像素高的装饰条：

    - `_overflow: hidden;`（尤其对于设置背景的节点）
4. 兼容至 ie6，让 `position: absolute` 的元素铺满已定位且尺寸明确的父容器。以下假设子项没有额外的边框、内外边距。

    - `top: 0; bottom: 0; left: 0; right: 0; _height: 100%; _width: 100%;`
5. ie6 直接显示带 alpha 通道的 PNG 时，半透明区域可能出现灰底。

    1. 单纯压缩不会让 ie6 支持半透明。只需全透明或不透明时，可以另出一张 GIF。背景固定时，也可预先把图片与背景合成。
    2. 需要保留半透明时，旧项目用过 `AlphaImageLoader` 滤镜或下面的 JS 插件：

        ><details>
        ><summary>内部插件</summary>
        >
        >``` html
        ><!--[if IE 6]>
        ><script src="js/pngfilter.js"></script>
        ><script>
        >    DD_belatedPNG.fix('.j-png');
        ></script>
        ><![endif]-->
        >```
        >插件用 div 盖透明背景图模拟圆角，单边可能短 1px。切图时左右各多留 1px 背景。
        ></details>
6. ie6不支持`max-height`、`min-height`、`max-width`、`min-width`：

    用 `_height`、`_width` 给 ie6 另设值。内容可能把盒子撑大，这种写法只能在部分场景近似最小尺寸，不能实现上限。
7. ie6字体渲染的高度和其他浏览器不同，`line-height`可能会渲染小一些：

    - 不处理，否则都要细微调节ie6的行高。
8. ie6的`text-decoration: underline;`的位置与其他主流浏览器不同：

    1. 不处理。
    2. 用`border-bottom`替代。
9. ie6的`:hover`效果：

    - 仅支持`<a>`且`href`属性要赋值

        `<a href="#"></a>`
10. ie6查看网页出现乱码、或脚本报错位置异常时，要检查实际文件编码与声明的编码是否一致：

    - 若项目统一用**UTF-8**，应以该编码保存HTML/CSS/JS，并检查服务器响应头与页面的编码声明。
11. ie6的`<tr>`、`<tbody>`不支持`border`：

    把 `border` 写在 `td` 或单元格内部的元素上。ie6 不支持 `>` 子选择器，内部元素可直接加 class。
12. ie6的`width`、`height`、`line-height`写在`<td>`上时，内容超过后设置的限制无效：

    1. 给 `<table>` 同时设 `table-layout: fixed; width: 100%;`，再给第一行各 `<td>` 或 `<th>` 设宽度。
    2. 把 `width`、`height`、`line-height` 移到 `<td>` 的子级。
13. ie6的`<table>`、`<tr>`、`<td>`，用JS增加有背景色的class无效：

    - 要有原始的`background`值，才可以在添加class之后改变background值。
14. ie6下`<tr>`没有`:hover`效果：

    1. 用JS制作（mouseenter、mouseleave）。
    2. 若只是装饰，允许旧环境不显示悬停效果，保留主要功能。
15. ie6浮动元素的中间有注释会导致出现重复字符：

    删除浮动元素之间的注释，再检查重复字符是否消失。
16. ie6 连写 class 或 id 时可能只认最后一个，e.g. `.a.b`、`.a#b`、`#a#b`。避开**多类选择器**。

    - 用`_`CSS属性hack，对ie6中平稳退化。
17. ie6 不支持 `position: fixed;`，按需求降级：

    1. 允许元素跟随页面滚动，改成 `position: absolute;`。若要求始终贴着视口，则还需随滚动更新位置。
    2. 用JS插件：

        ><details>
        ><summary>内部插件</summary>
        >
        >``` html
        ><script src="js/jquery.js"></script>
        ><script src="js/ks.gototop.js"></script><!-- 依赖jQuery-->
        >
        ><script>
        >    ue.gototop({
        >        relative: $('.content-wrapper'),    // 相对定位的对象
        >        target: $('#j-sidenav'),    // gototop对象，必须设置具体width
        >        top: 270,    // 上下位置二选一，若按底部定位则改用 bottom
        >        left: 25,    // 左右位置二选一，若按右侧定位则改用 right
        >        scrollTop: 123,     // y轴滚动条滚动到这个位置显示gototop对象，默认：0
        >        fade: false,    // 是否开启针对ie6取消渐隐渐现，默认：开启
        >        btn: $('#btn'),    // 到达scrollTop位置以内会隐藏
        >        onscroll: function () {    // 滚动页面回调函数
        >        }
        >    });
        ></script>
        >```
        ></details>
18. ie6 的 `<input>` 尽量少加复杂样式。

    - `<input>`设`display: block;`会跟父级上下有1px间距，用`float`解决。
19. ie6/7不支持`:focus`：

    1. 用JS制作，又因为`<input>`问题多，在`<input>`外嵌套一层`<div>`，对其进行CSS样式修改。
    2. 平稳退化。
20. ie6/7 下，父级的 `overflow: hidden` 没有裁掉子级时，先检查定位和浮动。

    1. 相对定位仍在普通流中。若子级设了 `position: relative` 或 `absolute`，可给父级也设 `position: relative`，再检查裁剪效果。
    2. 子级浮动时，先看父级高度是否包住浮动，可用前面的 clearfix。
21. 若ie6/7下内置滚动条无法滚动，给产生滚动条的容器添加`position: relative;`（应该也是截断文档流问题）。
22. ie6的`z-index`使用：

    - 从两个节点往上找最近的共同祖先。给它下面对应的两个兄弟节点设 `position: relative/absolute;`，再比 `z-index`（可只设一边）。
23. ie6修改`absolute`的盒子为`display: none`会改变父级的高度：

    1. 父节点设定`height`，增加`overflow: hidden;`和`position: relative;`。
    2. 先`show()`出替换的内容，再`hide()`被替换的内容。
24. ie6的`a:hover`之后添加派生选择器CSS效果：

    >e.g. `a:hover .class{}`

    - 先在 `a:hover{}` 里用 `zoom: 1;` 等触发重绘或重排，再用派生选择器控制子项显隐。

    >若仍不能稳定切换显隐，可在 `mouseenter` 时加 class，`mouseleave` 时移除。
25. ie6 里 hover 后高度变了，可能是某条样式触发了 **hasLayout**。试试在 hover 前就触发。
26. ie6/7的`text-decoration`会被`overflow: hidden;`截断。
27. ie6/7/8 不支持标准 `opacity`，旧项目可用 ie 专有滤镜：

    1. 整个节点透明：

        1. ie6/7

            ```css
            filter: alpha(opacity=50);
            *zoom: 1;
            ```

        2. 现代浏览器

            `opacity: 0.5;`
    2. 仅仅背景透明，不影响子项内容：

        1. ie6/7/8/9

            ```css
            filter: progid:DXImageTransform.Microsoft.Gradient(startColorStr=#80000000, endColorStr=#80000000)\9;
            *zoom: 1;
            ```

            >- `startColorStr`是起色点，`endColorStr`是终色点（用于渐变色），两个值相同则单色；
            >值按 `#AARRGGBB` 排列，前两位是透明度通道，后六位是 RGB。`#80000000` 约为半透明黑色。与 CSS 的八位颜色 `#RRGGBBAA` 顺序不同。
        2. ie9+

            1. `background: rgba(0, 0, 0, .5);`
            2. ie9 标准模式用 `rgba()` 时，注意不要再叠加前面的渐变滤镜。GIF 只能做到某种颜色完全透明，不能替代半透明背景。
28. 老 ie 环境不一定有 `console`。ie8、ie9 未打开开发者工具时，直接调 `console.log()` 也可能报错。调试时可以这样写：

    ```js
    function log(msg) {
        if (window.console && window.console.log) {
            window.console.log(msg);
        } else {
            alert(msg);
        }
    }
    ```
29. ie6 子级比父级宽时，样式可能跟着乱。e.g. 只设了 `padding-top`，底部也多出一样的间距。

    - 计算好子节点不要超过父节点宽度。
30. ie6 下 [qrcode.js](https://github.com/davidshimjs/qrcodejs) 用 table 模拟二维码。先显示节点，再调用生成方法，生成后可以隐藏。
31. ie6 下绝对定位的文本不设宽度时，曾遇到只剩父级一半宽度的情况。先看 `left`、`right` 留下多少可用宽度，如 `left: 50%` 时其他浏览器也可能只剩一半。

    1. 此文字的节点设置`width固定值`。
    2. `white-space: nowrap;`强制文本不换行。
32. ie6的`负margin`有些情况需要多设置一些，因为可能出现子节点内容超过设定值的情况。
33. ie6 的兄弟节点（如 `<img>` 和其他 `inline`、`inline-block` 元素）设了 `overflow: hidden;` 等样式，基线可能对不齐。

    1. `vertical-align: top; margin-top: 2px;`（偏移量按实际效果调整）。
    2. 只对ie6进行hack操作，`_vertical-align: baseline; _margin-top: 某px;`或`_vertical-align: -某px;`。
34. ie6 重渲染 `absolute/float` 节点时，`margin-left`、`margin-top` 可能让位置跑偏。

    - 用`padding`、`margin-right`、`margin-bottom`替代。
35. ie6 里 JS 加载慢时，调用的函数可能还没加载。碰到偶发的调用失败，先查加载顺序。
36. ie6下，父级为`float`，其子级要根据内容宽度自适应：

    - ~~子级为 `display: block;`，若要设置 `height` 就必须设置 `width`，否则会导致子级铺满父级。~~
    - **子级或子级包裹的内容设置为`display: inline-block; *display: inline; *zoom: 1;`，可以仅设置`height`，不用设定`width`。**
37. 别把 `.jpg` 直接改后缀成 `.png`。ie6 可能打不开，还会堵住后面的图片加载。
38. ie6下因为hover或改变视窗大小或改变DOM位置而导致元素高度变化（甚至移动到看不见地方）：

    - 从父级开始逐层往上试 `zoom: 1;`。还不行，给设了高度的祖先加 `overflow: hidden;`。有时一路试到最外层才管用。
39. ie6下父级设置`height`、`width`，当子级超过限制后，会把父级撑大（没有`overflow: hidden;`情况）。
40. ie6 无法打开 HTTPS 链接时，旧项目曾检查 Internet 选项里的 TLS 1.0 开关。

    >TLS 1.0 已弃用。查旧页面的布局问题时，可在隔离的测试环境使用本地副本，不要为兼容 ie6 降低线上站点的 TLS 要求。
41. 旧版 ie 中，`document.getElementById` 和 CSS 对大小写的处理可能随文档模式变化。统一 ID 的大小写，避免把 `Main` 和 `main` 当作两个不同的名字使用。
42. ie6/7的`document.getElementById`会获取`name`属性匹配的节点（如：表单节点或其他节点）：

    - 不要让节点的`name`属性与其他节点ID相同。
43. ie6/7/8/9的节点在Flash上可能需要添加`background`才可以点击到。

### haslayout

hasLayout 是 ie6/7 用来决定**谁管尺寸和位置**的私有标记。

有 layout，自己管自身和后代的尺寸、定位。没有就往上找，交给最近有 layout 的祖先。

>早期 ie 为了节省计算开销，只让部分元素负责布局。

1. 查看haslayout

    1. 可以用JS读取某DOM对象是否拥有布局（只读）：

        `某DOM.currentStyle.hasLayout;`，返回true：拥有，返回false：不拥有。

    2. 打开 **IE Developer Toolbar** 的 *Show Default Style Values*，查看只读标记。

        `haslayout = -1` 表示有，`haslayout = 0` 表示没有。
2. 默认拥有布局的元素：

    ```html
    html, body
    table, tr, th, td
    img
    hr
    input, select, textarea, button
    iframe, embed, object
    ```
3. 触发haslayout

    有些元素天生有 hasLayout。其余只能用下面的 CSS 间接触发，不能直接设这个标记。

    1. ie6/7：

        1. `float: left/right;`
        2. `display: inline-block;`
        3. `position: absolute;`
        4. `width: 除了auto之外任何值;`
        5. `height: 除了auto之外任何值;`
        6. `zoom: 除了normal之外任何值;`
        7. `writing-mode: tb-rl;`
    2. ie7独有

        1. `min-height: 任意值;`
        2. `min-width: 任意值;`
        3. `max-height: 除了none之外任意值;`
        4. `max-width: 除了none之外任意值;`
        5. `overflow: 除了visible之外任意值，仅用于块级元素;`
        6. `overflow-x: 除了visible之外任意值，仅用于块级元素;`
        7. `overflow-y: 除了visible之外任意值，仅用于块级元素;`
        8. `position: fixed;`
>
>`hasLayout` 是旧 ie 的内部机制，BFC 是 CSS 的布局概念。两者在包住浮动、影响外边距合并等方面表现相似，规则不能一一对应。ie8、ie9 标准模式已不再用 `hasLayout` 决定布局。

### ie6的bug调试
1. 先在 Chrome 试。能复现就先修，只有 ie 出错再往下查。
2. 从 ie9 往 ie8、ie7 试，找能复现的最高版本，用开发者工具看断点、调用栈、控制台。
3. 真只剩 ie6，就在虚拟机装 Windows XP 和 IE6DevToolBar，用 **二分法** + `alert` 找出错行，Charles 辅助抓包。再加点耐心和运气。
