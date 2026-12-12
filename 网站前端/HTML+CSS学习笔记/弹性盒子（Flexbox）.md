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
>3. 默认的`direction: ltr`如下所示从左到右，若是`direction: rtl`则左右相反。
>4. `writing-mode`属性也会影响排版顺序。

1. Flex容器：设置为`display: flex;`（自己为块级）或`display: inline-flex;`（自己为行内）的元素。

    >1. 只决定子元素的排版方向和空隙展示类型。
    >2. flex子项的`float`、`clear`、`vertical-align`不影响其在容器内的布局；子项自身仍可建立多列布局。

    1. `flex-direction`：决定主轴的方向。

        1. `row`（默认）：水平方向，起点在左端。
        2. `row-reverse`：水平方向，起点在右端。
        3. `column`：垂直方向，起点在上沿。
        4. `column-reverse`：垂直方向，起点在下沿。
    2. `flex-wrap`：一条主轴排不下的情况，如何换行。

        1. `nowrap`（默认）：不换行。

            >子项排在同一条flex行内，其内部的文字仍可换行。
        2. `wrap`：换行，第一行在上方。
        3. `wrap-reverse`：换行，第一行在下方。

    - `flex-flow` 合写 `flex-direction` 和 `flex-wrap`，默认 `row nowrap`。两个值都能单独写。

    3. `align-content` 管**各行**在侧轴上怎么排。`nowrap` 无效，`wrap` 或 `wrap-reverse` 时即使只排出一行也能生效。

        >假设侧轴的方向为从上到下，起点就是上、终点就是下。

        1. `stretch`（默认）把侧轴剩余空间平分给各行。行里每个子项是否跟着拉伸，看下面的 `align-items`。
        2. `flex-start`：与侧轴的起点对齐。
        3. `flex-end`：与侧轴的终点对齐。
        4. `center`：侧轴的居中。
        5. `space-between` 首尾贴边，行间平分剩余空间。只有一行或剩余空间为负时按 `safe flex-start` 对齐。
        6. `space-around`：每行两侧分得相同空间，行间距是首尾空白的两倍。
    4. `justify-content`：子项在主轴上的对齐方式（与轴的方向有关）。

        >假设主轴的方向为从左到右，起点就是左、终点就是右。

        1. `flex-start`（默认）：起点对齐。
        2. `flex-end`：终点对齐。
        3. `center`：居中。

            >容器能横向滚动时，`justify-content: center` 可能让左边内容溢出、滚不回来。试试在外面再包一层。
        4. `space-between` 首尾贴边，子项之间等距。
        5. `space-around` 每项两侧留白相等，项间距是边缘留白的两倍。

    - `place-content` 合写 `align-content` 和 `justify-content`，默认 `normal normal`。只写一个常用对齐值，两者共用。

    5. `align-items` 管**每行里的子项**在侧轴上怎么排。

        >假设侧轴的方向为从上到下，起点就是上、终点就是下。

        1. `normal`（默认）
        2. `stretch` 拉伸。高度没设或为 `auto` 就撑满这一行，写了高度按指定值，仍受 `min-height`、`max-height` 限制。
        3. `flex-start`：起点对齐。
        4. `flex-end`：终点对齐。
        5. `center`：居中。
        6. `baseline`：子项的第一行文字的基线对齐。
    6. `gap` 依次写 `row-gap`、`column-gap`，只写一个值，行列共用。可用长度或百分比。
2. Flex子项：Flex容器内的子元素。

    >[MDN：控制Flex子元素在主轴上的比例](https://developer.mozilla.org/zh-CN/docs/Web/CSS/CSS_Flexible_Box_Layout/Controlling_Ratios_of_Flex_Items_Along_the_Main_Ax)。

    1. `flex-grow` 决定子项在 `flex-basis` 之外还能分到多少主轴空间。默认 `0` 不放大。

        1. 都是 `1`，平分**剩余空间**。
        2. 一个是 `2`，其他是 `1`，前者分到的剩余空间是其他各项的 2 倍。
    2. `flex-shrink` 管主轴空间不够时怎么缩，默认 `1`。

        - 按「`flex-shrink` × 子项内部 flex 基础尺寸」的比例分摊缺口，仍受最小尺寸等约束。同一行还参与收缩的系数之和小于 1 时，本轮最多分摊「初始缺口 × 该和」，所以还可能溢出。

            1. 都是 `1`，各项等比例缩小。
            2. 一个是 `0`，其他是 `1`，前者不缩。
            3. 基础尺寸相同、没碰到尺寸限制时，`flex-shrink: 2` 缩掉的长度是 `flex-shrink: 1` 的 2 倍。
            4. e.g. 150px 容器只放一个 200px 子项，差 50px。设 `flex-shrink: 0.5`，没其他限制就只缩 `50 × 0.5 = 25px`，最后宽 175px。
    3. `flex-basis` 是伸缩前的主轴基础尺寸，用来算还剩多少、差多少。默认 `auto`，横向看 `width`，纵向看 `height`。

    - `flex` 依次合写 `flex-grow`、`flex-shrink`、`flex-basis`。整个属性不写和只写部分值，结果不一样。

        1. 初始值 `0 1 auto`。下面省略 basis 时按规范写成 `0`，浏览器常展开为 `0%`，容器主轴尺寸不确定时两者可能不同。
        2. `auto` 等于 `1 1 auto`，`none` 等于 `0 0 auto`。
        3. 单值。数字当 grow，e.g. `flex: 2` 对应 `2 1 0`。基础尺寸当 basis，e.g. `flex: 20px` 对应 `1 1 20px`。
        4. 双值。第一个是 grow。第二个是数字就当 shrink，e.g. `flex: 2 3` 对应 `2 3 0`。给基础尺寸就当 basis，e.g. `flex: 2 20px` 对应 `2 1 20px`。
        5. 三值全写，e.g. `flex: 2 3 20px;`。

    4. `align-self` 单独调整某个子项。默认 `auto` 跟随父级 `align-items`，也可设 `stretch`、`flex-start`、`flex-end`、`center`、`baseline`。
    5. `order`：子项的排列顺序。数值越小，排列越靠前（整数值、允许负值），默认：`0`。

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

        >算剩余空间，除了 `flex-basis` 还要扣掉 margin。

        1. `「正数或负数」`
        2. `auto` 吸收剩余空间。多个 auto 外边距一起平分。

            - 只有一个子项，设 `margin: auto` 就能**水平垂直居中**。空位都给了 margin，`justify-content` 和 `align-items` 就没空间可分。
    - <details>

        <summary>明明能收缩，为什么子项还撑破容器？试试 <code>min-width: 0</code> 或 <code>min-height: 0</code>。</summary>

        ```html
        <div class="parent"><!-- flex父级 -->
          <div class="child"><!-- flex子级，默认`min-height/width: auto`。若flex子级的内容超过flex子级，则不会产生滚动条、会溢出。需要.child设置`min-height/width:0`（或`height/width: 任意`）才能不溢出、才能够产生滚动条 -->
            很长的内容很长的内容很长的内容...
            <!-- 注意嵌套flex项情况，每个子级都要这么设置 -->
          </div>
        </div>
        ```

        >主轴上的最小尺寸默认是 `auto`，可能按内容算出下限。即使开了 `flex-shrink` 也缩不过这个下限。

        </details>
    - `visibility: hidden/collapse`针对Flex子项效果完全一致

- 子项自己也能设 `display: flex;`，继续排它的子级。

>测试flex效果的网站：[1](https://demo.agektmr.com/flexbox/)、[2](https://the-echoplex.net/flexyboxes/)、[3](https://codepen.io/justd/pen/yydezN)。

### `flex`布局实践
>参考：[Solved by Flexbox](https://magic-akari.github.io/solved-by-flexbox/)。

1. 栅格系统

    <details>
    <summary>充满剩余空间的子级添加：<code>flex-grow: 1;</code>；占用固定宽度的子级添加固定宽度或父级百分比宽度。</summary>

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
      <div class="son" style="flex-grow: 1">  <!-- 填补剩余空间 -->
        auto
      </div>
      <div class="son" style="width: 40px;">  <!-- 固定宽度 -->
        width: 40px
      </div>
      <div class="son" style="width: 50%;"> <!-- 父级百分比宽度 -->
        width: 50%
      </div>
    </div>
    ```
    </details>
2. 一边固定宽度，一边自适应宽度的：

    <details>
    <summary>固定的子级添加：<code>flex-shrink: 0; width: 固定宽度;</code>；自适应的子级添加：<code>flex-grow: 1;（overflow: hidden;）</code>。</summary>

    >可以用`flex-basis: 固定宽度; overflow: hidden;`替代`width: 固定宽度`。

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
        overflow: hidden;   /* 内容不超过父级空间 */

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
        min-height: 100vh; /* 最小高度是屏幕高度 */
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
        align-items: center;    // 水平居中：justify-content: center;

        height: 最大高度;
      }
      .son {
        display: block;
        display: -webkit-box;
        overflow: hidden;
        text-overflow: ellipsis;
        -webkit-box-orient: vertical;
        -webkit-line-clamp: 行数;

        line-height: 最大高度 / 行数;
        max-height: 最大高度;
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
