# 弹性盒子（Flexbox）

## 目录
1. [`flex`语法](#flex语法)
1. [`flex`布局实践](#flex布局实践)

---
>`flex`适合一维布局，`grid`适合二维布局。

### `flex`语法
> 参考：[Flex 布局教程：语法篇](http://www.ruanyifeng.com/blog/2015/07/flex-grammar.html)、[写给自己看的display: flex布局教程](https://www.zhangxinxu.com/wordpress/2018/10/display-flex-css3-css/)。

![flex图](./images/flex-1.png)

>1. 主轴：main axis。
>2. 侧轴（交叉轴）：cross axis。
>3. 下面的上下左右以 `writing-mode: horizontal-tb`、`direction: ltr` 为例。`direction: rtl` 时行内方向反过来。
>4. 换成竖排文字，行内方向和块方向也会跟着 `writing-mode` 改变。

1. Flex容器：设置为`display: flex;`（自己为块级）或`display: inline-flex;`（自己为行内）的元素。

    >1. `flex` 与 `inline-flex` 决定容器自身怎样参与外部布局。两者内部都按 Flexbox 布局。
    >2. flex子项的`float`、`clear`、`vertical-align`不影响其在容器内的布局；子项自身仍可建立多列布局。

    1. `flex-direction`：决定主轴的方向。

        1. `row`（默认）：沿行内方向，从左到右。
        2. `row-reverse`：沿行内方向反排，从右到左。
        3. `column`：沿块方向，从上到下。
        4. `column-reverse`：沿块方向反排，从下到上。
    2. `flex-wrap`：一条主轴排不下的情况，如何换行。

        1. `nowrap`（默认）：不换行。

            >子项排在同一条flex行内，其内部的文字仍可换行。
        2. `wrap`：沿侧轴换行。`row` 时第一行在上，`column` 时第一列在左。
        3. `wrap-reverse`：交换侧轴起点和终点，换行顺序反过来。

    - `flex-flow` 合写 `flex-direction` 和 `flex-wrap`，默认 `row nowrap`。两个值都能单独写。

    3. `align-content` 管**各行**在侧轴上怎么排。`nowrap` 无效，`wrap` 或 `wrap-reverse` 时即使只排出一行也能生效。

        >假设侧轴的方向为从上到下，起点就是上、终点就是下。

        1. `normal`（初始值）在这里表现为 `stretch`，把侧轴剩余空间平分给各行。行里的子项是否跟着拉伸，看下面的 `align-items`。
        2. `flex-start`：与侧轴的起点对齐。
        3. `flex-end`：与侧轴的终点对齐。
        4. `center`：侧轴的居中。
        5. `space-between` 首尾贴边，行间平分剩余空间。只有一行或剩余空间为负时按 `safe flex-start` 对齐。
        6. `space-around`：每行两侧分得相同空间，行间距是首尾空白的两倍。
        7. `space-evenly`：各行之间和首尾分到的空间相等。
    4. `justify-content`：子项在主轴上的对齐方式（与轴的方向有关）。

        >假设主轴的方向为从左到右，起点就是左、终点就是右。

        1. `flex-start`：起点对齐。初始值 `normal` 在 Flexbox 主轴上也是这个效果。
        2. `flex-end`：终点对齐。
        3. `center`：居中。

            >若子项总宽超过容器，`center` 可能让起点一侧的内容滚不回来。可用 `justify-content: safe center`，放得下就居中，放不下就靠起点。也可用下文的 `inline-flex` 外包一层。
        4. `space-between` 首尾贴边，子项之间等距。
        5. `space-around` 每项两侧分到的空间相等，项间分到的空间是边缘的两倍。
        6. `space-evenly` 每两项之间和首尾分到的空间相等。

        >以上是在子项伸缩、主轴 `auto` 外边距分配完之后，再分配剩余空间。`gap` 已占用的间距另算。

    - `place-content` 合写 `align-content` 和 `justify-content`，默认 `normal normal`。只写一个常用对齐值，两者共用。

    5. `align-items` 管**每行里的子项**在侧轴上怎么排。

        >假设侧轴的方向为从上到下，起点就是上、终点就是下。

        1. `normal`（初始值）在这里表现为 `stretch`。
        2. `stretch` 拉伸。以侧轴竖直为例，高度为 `auto` 且上下外边距不是 `auto` 时，子项会尽量撑满这一行，仍受 `min-height`、`max-height` 限制。
        3. `flex-start`：起点对齐。
        4. `flex-end`：终点对齐。
        5. `center`：居中。
        6. `baseline`：子项的第一行文字的基线对齐。
    6. `gap` 依次写 `row-gap`、`column-gap`，只写一个值，行列共用。可用长度或百分比。e.g. `gap: 8px 12px`，主轴为 `row` 时行间距 8px，同一行子项间距 12px。主轴为 `column` 时，同一列子项间距 8px，列间距 12px。
2. Flex子项：容器中参与正常流的直接子盒。绝对定位的子元素不参与伸缩。直接写在容器里的非空白文本也会生成匿名子项。

    >[MDN：控制Flex子元素在主轴上的比例](https://developer.mozilla.org/zh-CN/docs/Web/CSS/CSS_Flexible_Box_Layout/Controlling_Ratios_of_Flex_Items_Along_the_Main_Ax)。

    1. `flex-grow` 决定同一行的子项如何分配主轴上的**正剩余空间**。默认 `0`，不放大。以下例子都没碰到最小、最大尺寸限制。

        1. 都是 `1`，平分**剩余空间**。e.g. 容器宽 300px，两项基础宽度 80px、120px，不计边框、内外边距和 `gap`，剩余 100px，各加 50px，最后分别宽 130px、170px。
        2. 一个是 `2`，其他是 `1`，前者分到的剩余空间是其他各项的 2 倍。
        3. 放大系数之和小于 1 时，可能分不完。e.g. 容器宽 300px，只放一个 `flex: 0.5 1 100px` 的子项，只分到 `200 × 0.5 = 100px`，最后宽 200px。
    2. `flex-shrink` 管主轴空间不够时怎么缩，默认 `1`。

        - 按「`flex-shrink` × 子项内部 flex 基础尺寸」的比例分摊缺口，仍受最小尺寸等约束。同一行还参与收缩的系数之和小于 1 时，本轮最多分摊「初始缺口 × 该和」，所以还可能溢出。

            1. 都是 `1`，按内部基础尺寸的比例缩小。e.g. 容器宽 240px，两项基础宽度分别为 200px、100px，共差 60px，分别缩掉 40px、20px。
            2. 一个是 `0`，其他是 `1`，前者不缩。
            3. 基础尺寸相同、没碰到尺寸限制时，`flex-shrink: 2` 缩掉的长度是 `flex-shrink: 1` 的 2 倍。
            4. e.g. 150px 容器只放一个 200px 子项，差 50px。设 `flex-shrink: 0.5`，没其他限制就只缩 `50 × 0.5 = 25px`，最后宽 175px。
    3. `flex-basis` 是伸缩前的主轴基础尺寸。默认 `auto`，横向看 `width`，纵向看 `height`。对应尺寸也是 `auto` 时再根据内容计算。百分比相对容器的内部主轴尺寸，若这个尺寸不确定，百分比按 `content` 处理。

    - `flex` 依次合写 `flex-grow`、`flex-shrink`、`flex-basis`。整个属性不写和只写部分值，结果不一样。

        1. 初始值 `0 1 auto`。下面省略 basis 时按规范写成 `0`，浏览器常展开为 `0%`，容器主轴尺寸不确定时两者可能不同。
        2. `auto` 等于 `1 1 auto`，`none` 等于 `0 0 auto`。
        3. 单值。数字当 grow，e.g. `flex: 2` 对应 `2 1 0`。基础尺寸当 basis，e.g. `flex: 20px` 对应 `1 1 20px`。
        4. 双值。第一个是 grow。第二个是数字就当 shrink，e.g. `flex: 2 3` 对应 `2 3 0`。给基础尺寸就当 basis，e.g. `flex: 2 20px` 对应 `2 1 20px`。
        5. 三值全写，e.g. `flex: 2 3 20px;`。

    4. `align-self` 单独调整某个子项。默认 `auto` 跟随父级 `align-items`，也可设 `stretch`、`flex-start`、`flex-end`、`center`、`baseline`。
    5. `order`：数值越小越靠前，允许负整数，默认 `0`。相同时按源码顺序排列。`order` 和反向排列只改视觉顺序，不能靠它们修正阅读顺序或键盘焦点顺序。

        ><details>
        ><summary>e.g. </summary>
        >
        >```html
        ><!-- 九宫格 -->
        ><style>
        >  ul {
        >    display: flex;
        >    flex-wrap: wrap;
        >
        >    width: 300px;
        >    height: 300px;
        >
        >    background-color: pink;
        >    padding: 0;
        >  }
        >
        >  li {
        >    width: 100px;
        >    height: 100px;
        >
        >    box-shadow: 0 0 5px red;
        >  }
        ></style>
        >
        ><ul>
        >  <li style="order: 1">1</li>
        >  <li style="order: 2">2</li>
        >  <li style="order: 3">3</li>
        >  <li style="order: 6">4</li>
        >  <li style="order: 9">5</li>
        >  <li style="order: 8">6</li>
        >  <li style="order: 7">7</li>
        >  <li style="order: 4">8</li>
        >  <li style="order: 5">9（空白）</li>
        ></ul>
        >```
        ></details>

    - `margin`：控制子项的间距。

        >算剩余空间时，要计入子项的外部尺寸和 `gap`。参与伸缩计算时，`auto` 外边距先按 0 处理。

        1. 正外边距占用空间，负外边距可能使子项重叠。相邻 Flex 子项的外边距不会合并。
        2. 主轴上的 `auto` 外边距平分本行伸缩后剩下的正空间。侧轴上有 `auto` 外边距时，子项在这一轴的对齐由外边距处理。

            - 只有一个子项，且两个方向都有空位时，`margin: auto` 就能**水平垂直居中**。
    - <details>

        <summary>明明能收缩，为什么子项还撑破容器？试试 <code>min-width: 0</code> 或 <code>min-height: 0</code>。</summary>

        ```html
        <style>
          .parent { display: flex; width: 240px; }
          .label { flex: 0 0 60px; }
          .child { flex: 1; min-width: 0; }
          .content { white-space: nowrap; overflow-x: auto; }
        </style>

        <div class="parent">
          <div class="label">标题</div>
          <div class="child">
            <div class="content">很长的内容很长的内容很长的内容很长的内容</div>
          </div>
        </div>
        ```

        >主轴上的最小尺寸默认是 `auto`。子项的 `overflow` 为 `visible` 时，内容可能撑高这个下限。例中 `min-width: 0` 允许 `.child` 缩到 180px，真正滚动的是里面的 `.content`。
        >
        >若直接让子项 `overflow: auto`，它在主轴上的自动最小尺寸通常已经是 0。嵌套时要沿父级逐层找出是哪一个子项缩不下去。纵向主轴同理，容器高度受限时可用 `min-height: 0`。

        </details>
    - `visibility: hidden` 隐藏子项并保留位置。规范中 `collapse` 会撤去它在主轴上的占位，留下对行侧轴尺寸的影响。部分浏览器把它当 `hidden` 处理。若要完全移出布局，用 `display: none`。

- 子项自己也能设 `display: flex;`，继续排它的子级。

>测试flex效果的网站：[1](https://demo.agektmr.com/flexbox/)、[2](https://the-echoplex.net/flexyboxes/)、[3](https://codepen.io/justd/pen/yydezN)。

### `flex`布局实践
>参考：[Solved by Flexbox](https://magic-akari.github.io/solved-by-flexbox/)。

1. 栅格系统

    <details>
    <summary>自适应项分配剩余空间，固定项用 <code>flex: 0 0 40px</code>，百分比项用 <code>flex: 0 0 50%</code>。</summary>

    ```html
    <style>
      .father {
        display: flex;
      }
      .son {
        box-shadow: 0 0 1px 1px red inset;
      }
    </style>

    <div class="father">
      <div class="son" style="flex: 1 1 0; min-width: 0;">  <!-- 填补剩余空间 -->
        auto
      </div>
      <div class="son" style="flex: 0 0 40px; min-width: 0;">  <!-- 固定宽度 -->
        40px
      </div>
      <div class="son" style="flex: 0 0 50%; min-width: 0;"> <!-- 父级百分比宽度 -->
        50%
      </div>
    </div>
    ```
    </details>
2. 一边固定宽度，一边自适应宽度的：

    <details>
    <summary>固定项用 <code>flex-shrink: 0; width: 50px;</code>，自适应项用 <code>flex-grow: 1; min-width: 0;</code>。</summary>

    >也可用 `flex: 0 0 50px; min-width: 0;` 固定主轴尺寸。只写 `flex-basis: 50px` 时仍允许收缩。

    ```html
    <style>
      .father {
        display: flex;
      }
      .son1 {
        flex-shrink: 0; /* 当空间不足时，不缩小 */
        width: 50px; /* 固定宽度 */

        background: red;
      }
      .son2 {
        flex-grow: 1; /* 填补剩余空间 */
        min-width: 0;
        overflow-wrap: anywhere; /* 长单词也允许换行 */

        background: blue;
        margin-left: 10px;
      }
    </style>

    <div class="father">
      <div class="son1">固定宽度的，不能被挤压、也不自适应增加宽度</div>
      <div class="son2">自适应宽度的，占据剩下的所有内容</div>
    </div>
    ```
    </details>
3. 粘性页脚

    <details>
    <summary><code>&lt;body></code>添加：<code>display: flex; min-height: 100vh; flex-direction: column;</code>；主要内容添加：<code>flex-grow: 1;</code>。</summary>

    ```html
    <style>
      .body {
        display: flex;
        margin: 0;
        min-height: 100vh; /* 旧浏览器回退 */
        min-height: 100dvh; /* 随可见视口高度变化 */
        flex-direction: column; /* 主轴的方向为垂直方向 */
      }

      .main {
        flex-grow: 1; /* 填补剩余空间 */
      }
    </style>

    <body class="body">
      <header>页头</header>
      <main class="main">主要内容<br></main>
      <footer>页脚</footer>
    </body>
    ```
    </details>
4. 水平居中并且可以内部水平滚动：

    <details>
    <summary>父级添加：<code>overflow-x: auto; text-align: center;</code>；子级添加：<code>display: inline-flex; align-items: center;</code>。</summary>

    ```html
    <style>
      .father {
        overflow-x: auto; /* 内嵌滚动条 */
        text-align: center; /* 子级行内元素居中 */
      }
      .son {
        display: inline-flex; /* 子级设置为行内元素 */
        align-items: center;
      }

      img {
        border: 2px solid blue;
      }
    </style>

    <div class="father">
      <div class="son">
        1到无数个：<img src="https://placehold.co/200">
      </div>
    </div>
    ```
    </details>
5. 内部图片高宽小于等于父级，且水平垂直居中、不拉伸：

    <details>
    <summary>父级添加：<code>display: flex; align-items: center; justify-content: center;</code>；子级图片添加：<code>max-width: 100%; max-height: 100%;</code>。</summary>

    ```html
    <style>
      .father {
        display: flex;
        align-items: center;
        justify-content: center;

        width: 400px;
        height: 400px;
        background-color: pink;
      }

      img {
        max-width: 100%;
        max-height: 100%;
      }
    </style>

    <div class="father">
      <img src="https://placehold.co/500x100">
    </div>
    ```
    </details>
6. <details>

    <summary>全屏居中并且可以内部滚动。</summary>

    1. 水平滚动

        ```html
        <style>
          body {
            overflow: hidden;
          }

          .fixed {
            /* 全屏蒙层 */
            position: fixed;
            left: 0;
            top: 0;
            right: 0;
            bottom: 0;

            /* 水平滚动 */
            overflow-x: auto;
            overflow-y: hidden;

            background: red;
          }

          .father {
            text-align: center; /* 子级行内元素居中 */

          }

          .son {
            display: inline-flex; /* 子级设置为行内元素 */
            min-height: 100vh;
            align-items: center;
          }

          img {
            border: 2px solid blue;
          }
        </style>

        <div class="fixed">
          <div class="father">
            <div class="son">
              1到无数个：<img src="https://placehold.co/100">
            </div>
          </div>
        </div>
        ```
    2. 垂直滚动

        ```html
        <style>
          body {
            overflow: hidden;
          }

          .fixed {
            /* 全屏蒙层 */
            position: fixed;
            left: 0;
            top: 0;
            right: 0;
            bottom: 0;

            /* 垂直滚动 */
            overflow-x: hidden;
            overflow-y: auto;

            background: red;
          }

          .father {
            text-align: center; /* 子级行内元素居中 */

          }

          .son {
            display: inline-flex; /* 子级设置为行内元素 */
            min-height: 100vh;
            align-items: center;

            justify-content: center;
            flex-direction: column;
          }

          img {
            border: 2px solid blue;
          }
        </style>

        <div class="fixed">
          <div class="father">
            <div class="son">
              1到无数个：<img src="https://placehold.co/100">
            </div>
          </div>
        </div>
        ```
    </details>
7. 最后一个子项居右

    <details>
    <summary>最后一个子项设置：<code>margin-left: auto;</code>。</summary>

    ```html
    <style>
      .father {
        display: flex;
      }
      .last {
        margin-left: auto;
      }
    </style>

    <div class="father">
      <div>son1</div>
      <div>son2</div>
      <div>son3</div>
      <div class="last">son4</div>
    </div>
    ```
    </details>
8. 固定高度内文字单行或多行自动垂直居中

    <details>
    <summary>父级添加：<code>display: flex; align-items: center; height: 最大高度;</code>；子级添加：<code>多行文本超出宽度则显示省略号</code>。</summary>

    ```html
    <style>
      .father {
        display: flex;
        align-items: center; /* 若还要水平居中，加 justify-content: center; */

        height: 60px;
      }
      .son {
        display: block;
        display: -webkit-box;
        overflow: hidden;
        text-overflow: ellipsis;
        -webkit-box-orient: vertical;
        -webkit-line-clamp: 3;

        line-height: 20px; /* 60px / 3 行 */
        max-height: 60px;
        min-width: 0;
        overflow-wrap: anywhere;
      }
    </style>

    <div class="father">
      <div class="son">
        任一长度的文字内容，会自动垂直居中。
        任一长度的文字内容，会自动垂直居中。
        任一长度的文字内容，会自动垂直居中。
      </div>
    </div>
    ```
    </details>
9. 居中

    <details>
    <summary>子项添加：<code>margin: auto;</code>。</summary>

    ```html
    <style>
      .parent {
        display: flex;
        height: 300px; /* 随便填 */
      }
      .child {
        margin: auto; /* Magic! */
      }
    </style>

    <div class="parent">
      <div class="child">上下左右居中的模块</div>
    </div>
    ```
    </details>

>骰子的[CodePen demo](https://codepen.io/realgeoffrey/pen/OKbrrp)（`flex-direction`、`flex-wrap: wrap;`、`justify-content`、`align-content`、`align-self`）
