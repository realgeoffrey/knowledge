### SCSS使用
>来自：[Sass](https://www.sasscss.com/docs/)。

- 预编译工具

    1. 图形化编译工具可用 [Koala](http://koala-app.com/index-zh.html)。
    2. 新项目用 Dart Sass 的 [`sass`](https://github.com/sass/dart-sass) 包。~~[node-sass](https://github.com/sass/node-sass)~~ 已停止维护，用 `gulp-sass` 等工具也要确认底层是 Dart Sass。

1. 以下示例分别编译。变量、函数、mixin 先定义再用，`@extend` 可以写在目标选择器前。变量重新赋值后，后面的引用用新值。
2. 变量以`$`开头

    1. 正常使用

        ```scss
        $name: red;

        a {
            color: $name;
        }
        ```
    2. 变量用在**选择器**、**属性名**或原样输出的 CSS 里，写成 `#{$变量名}`。

        ```scss
        $name: name;
        $attr: color;
        $font-size: 12px;
        $line-height: 20px;

        a.#{$name} {
            #{$attr}: #fff;
            font: #{$font-size}/#{$line-height} sans-serif;
        }
        ```

    变量有全局、局部作用域。Sass 变量在编译时求值，CSS 自定义属性由浏览器计算。要把 Sass 变量写进自定义属性，e.g. `:root { --font-size: #{$font-size}; }`。
3. 嵌套，引用父级`&`

    1. 正常使用

        ```scss
        .name {
            color: #fff;

            span {
                color: #fff;
            }

            &:hover {
                color: #fff;
            }

            &_suffix {
                color: #fff;
            }
        }
        ```
    2. 嵌套属性，`font` 下的 `weight`、`family` 分别编译成 `font-weight`、`font-family`。

        ```scss
        a {
            color: #f00;

            font: {
                weight: bold;
                family: fantasy;
            }

            span {
                color: red;
            }
        }
        ```
4. `@include`引入`@mixin`

    1. 不带参数

        ```scss
        @mixin a {
            color: red;
        }
        @mixin b {
            .name2 {
                @include a;
            }
        }

        .name1 {
            @include b;
        }
        ```
    2. 带参数

        ```scss
        @mixin c($para1,$para2: 5px) {
            color: $para1;
            font-size: $para2;
        }

        .name3 {
            @include c(#fff);
        }
        .name4 {
            @include c(#fff, 10px);
        }
        ```
    3. 参数数量不定

        ```scss
        @mixin d($para...) {
            box-shadow: $para;
        }

        .name5 {
            @include d(0 4px 5px #666, 2px 6px 10px #999);
        }
        ```
    4. 使用`&`

        ```scss
        @mixin d($para) {
            font-size: $para;

            [data-dpr="2"] & {
                font-size: $para * 2;
            }
        }

        a {
            @include d(10px);
        }
        /*
        a {
            font-size: 10px
        }
        [data-dpr="2"] a {
            font-size: 20px
        }
        */
        ```

        >这里选择器匹配的是带 `data-dpr="2"` 的祖先。属性需要由页面设置，浏览器不会根据 DPR 自动添加。普通 `initial-scale=1` 页面无需因为 DPR 是 2 就把字号加倍。
5. 继承`@extend`

    `.name` 里写 `@extend .clearfix`，生成的选择器就多了 `.name`。e.g. `.clearfix, .name`。它会改写选择器，声明的先后顺序看 `.clearfix` 在哪里定义。

    1. 正常情况

        ```scss
        .clearfix {
            display: flow-root;
        }

        .name {
            @extend .clearfix;
        }
        ```
    2. `%` 占位选择器只供继承，自身不输出。下例生成 `a.abc span`，仍要求 `.abc` 用在 `<a>` 上。

        ```scss
        a%name span {
            color: #fff;
        }

        .abc {
            @extend %name;
        }
        ```
6. 引入文件 `@use`、`@forward`

    同一目录下建 3 个文件：

    ```scss
    // _sizes.scss
    $gap: 8px;
    ```

    ```scss
    // _theme.scss
    @forward "sizes";
    ```

    ```scss
    // main.scss
    @use "theme";

    .card {
        padding: theme.$gap; // 8px
    }
    ```

    >`@use` 通常写在文件开头，默认按文件名建立命名空间。同一次编译中同一模块只加载一次。`@forward` 把公开成员转给使用者，若 `_theme.scss` 自己也要用 `sizes.$gap`，还要写 `@use "sizes";`。

    - 旧写法 `@import`：Dart Sass 1.80.0 起弃用 Sass 的 `@import` 和已有模块对应写法的全局内置函数。原生 CSS 的 `@import` 仍有效。

        ```scss
        @import "../css/1.css";     // 保留为 CSS @import
        @import "../scss/1.scss";   // 在编译时引入 Sass 文件
        ```
7. 算术`+` `-` `*` `/`

    >除法用 `math.div()`。相同单位相除会约掉单位，无单位数字乘 `1px` 可得到带单位的数值。
    >
    >```scss
    >@use "sass:math";
    >
    >a {
    >    font-size: 20 * 1px;           // 20px
    >    width: math.div(20px, 2);      // 10px
    >    line-height: math.div(20px, 2px); // 10，无单位
    >}
    >```
    >
    >>旧代码的 `(20px / 2)` 会触发除法弃用提示。CSS 自身的斜杠仍可用，e.g. `font: 16px/1.5 sans-serif;`。Dart Sass 不支持 `#112233 + #aabbcc` 这样的颜色相加。
8. 注释

    ```scss
    // 不出现在 CSS 中
    /* 通常保留，压缩输出时去掉 */
    /*! 压缩输出时也保留 */
    ```
    >Dart Sass 按 UTF-8 读文件。中文注释保存为 UTF-8 即可。[Sass 源文件编码](https://sass-lang.com/documentation/syntax/parsing/#input-encoding)
9. 函数 `@function` 用 `@return` 返回值。`@mixin` 则在 `@include` 处生成样式。

    ```scss
    @function func($para) {
        @return $para * 2rem; // 参数约定为无单位数字
    }

    .name {
        font-size: func(0.5); // 1rem
    }
    ```
10. `math.unit()` 返回单位字符串，旧写法为 `unit()`。

    ```scss
    @use "sass:math";

    @debug math.unit(100);       // ""
    @debug math.unit(100px);     // "px"
    @debug math.unit(3em);       // "em"
    @debug math.unit(3rem);      // "rem"
    @debug math.unit(3vw);       // "vw"
    @debug math.unit(3vh);       // "vh"
    ```
11. `math.is-unitless()` 判断数值是否没有单位，旧写法为 `unitless()`。

    ```scss
    @use "sass:math";

    @debug math.is-unitless(100);   // true
    @debug math.is-unitless(100px); // false
    ```
12. `@if` `@for` `@each` `@while`

    ><details>
    ><summary>e.g. <code>through</code> 包含结束值，换成 <code>to</code> 就不包含。</summary>
    >
    >```scss
    >@for $i from 1 through 4 {
    >  .s#{$i} {
    >    width: $i * 25%; // .s1 到 .s4 分别宽 25%、50%、75%、100%
    >  }
    >}
    >```
    ></details>
