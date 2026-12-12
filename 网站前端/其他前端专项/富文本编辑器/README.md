# 富文本编辑器
>天坑。

## 目录
1. [富文本编辑器实现方式](#富文本编辑器实现方式)
1. [我的富文本编辑器实现（`contenteditable` + `document.execCommand`）](#我的富文本编辑器实现contenteditable--documentexeccommand)

---
>富文本、纯文本、markdown。

### 富文本编辑器实现方式
>[罗龙浩：富⽂本编辑器的技术演进](https://static001.geekbang.org/con/44/pdf/3673881710/file/富文本编辑器的技术演进-罗龙浩.pdf)

1. `contenteditable` + `document.execCommand`

    如：[wangEditor](https://github.com/wangeditor-team/wangEditor)

>`document.execCommand` 已废弃，老项目要留意浏览器兼容性。

2. `contenteditable` + `getSelection` + `Range`
3. DOM实现
4. Canvas

    如：[腾讯文档](https://docs.qq.com/)

从内置命令到自己用 Canvas 排版，能定制的越多，要自己管的也越多，e.g. 选区、输入法、无障碍。

### 我的富文本编辑器实现（`contenteditable` + `document.execCommand`）
>富文本编辑器（rich text editor）在浏览器里就能做到所见即所得（what you see is what you get，WYSIWYG）。

1. 标签、样式注意：

    1. 检查输入的标签有没有闭合，也别把编辑器嵌在 `<li>` 里。

        用户插入单独的 `<li>`，没包 `<ol>` 或 `<ul>`，它可能「越级」到和祖先 `<li>` 同级。
    2. CSS reset 可能清掉 `<em>` 的斜体、`<ol>` 的编号、`<ul>` 的项目符号。要在 [富文本内重载开启它们的默认效果](../../初始化模板/cssReset.scss#L63-L79) 或自定义样式。
    3. 富文本表格常用 `cellspacing`、`border`、`bordercolor`。全局写 `border: 0;` 会盖掉表格边框，所以 [不要重置`table,tbody,tfoot,thead,tr,th,td`的`border`属性](../../初始化模板/cssReset.scss#L26-L27)。
2. 针对`contenteditable="true"`的DOM内容：

    1. 整个块级元素修改，可用：`document.execCommand('formatBlock', false, '<块级标签名>')`，再设置元素的样式。

        >如：「小字体」的块级内容，就可以用`document.execCommand('formatBlock', false, '<h6>')`，然后设置`h6`的小字体样式。
    2. 嵌入 `contenteditable="false"` 的节点，文字不能改，原有交互还能用，e.g. `<a>` 能跳转，悬停出现手型。整块不好删，可以另加点击删除。
    3. 不可编辑的卡片可以用上面的节点，也可以动态生成一张卡片图插入 `<img>`。
3. 实现方式：

    1. 使用原生[`document.execCommand`](https://developer.mozilla.org/zh-CN/docs/Web/API/Document/execCommand)操作`contenteditable="true"`的DOM内容（或`document.designMode === 'on'`的整个文档、`某iframe.contentDocument.designMode === 'on'`的整个`<iframe>`）。

        >如：[pell](https://github.com/jaredreich/pell)。

        原生命令主要加标签和 `style`。在编辑器里定制这些标签的样式即可。

        - <details>

            <summary><code>document.execCommand</code>原生支持添加的标签</summary>

            1. `<b>`或`<strong>`
            2. `<i>`或`<em>`
            3. `<u>`
            4. `<strike>`或`<s>`
            5. `<pre>`、`<blockquote>`、`<h1>`~`<h6>`、`<p>`、等块级标签
            6. `<ul>`、`<ol>`、`<li>`
            7. `<img>`
            8. `<a>`
            9. `<hr>`
            10. `<sub>`、`<sup>`
            11. `<table>`
            12. `<font>`
            13. `<small>`、`<big>`
            </details>

            >插其他标签、整段 DOM 或带 `style`、`class` 的 HTML，用 `document.execCommand('insertHTML', false, 'HTML内容')`。
    2. 自己修改、插入 DOM 实现编辑。

        >如：[quill](https://github.com/quilljs/quill)。

        除了添加标签和`style`之外，还会额外添加`class`和DOM（需自定义样式）。

- 总结：

    1. 插入自定义 HTML 前，按标签和属性白名单过滤，防止 XSS。
    2. 复制-粘贴监控。
    3. 聚焦点的储存。
    4. 浏览器兼容性。
