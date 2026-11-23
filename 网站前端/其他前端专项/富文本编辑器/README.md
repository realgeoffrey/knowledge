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

    早期实现可看 [wangEditor](https://github.com/wangeditor-team/wangEditor) 的旧版本。

    >`document.execCommand` 已废弃。有些老项目保留它，是因为浏览器能把这些编辑操作记进撤销历史。直接改 DOM 时，要自己验证撤销、重做能否按预期工作。
2. `contenteditable` + `getSelection()` + `Range`，自己处理选区和插入位置。
3. 自己维护文档模型，把内容和选区的变化映射到 DOM。
4. Canvas

    如：[腾讯文档](https://docs.qq.com/)

从内置命令到自己用 Canvas 排版，能定制的越多，要自己管的也越多，e.g. 选区、输入法、无障碍。

### 我的富文本编辑器实现（`contenteditable` + `document.execCommand`）
>富文本编辑器（rich text editor）在浏览器里就能做到所见即所得（what you see is what you get，WYSIWYG）。

1. 标签和样式

    1. 粘贴列表时，检查 `<li>` 有没有包在 `<ol>` 或 `<ul>` 里。编辑器本身嵌在 `<li>` 里，还要试试插入、回车、退格，看看列表层级会不会跑到编辑区外面。
    2. CSS reset 可能清掉 `<em>` 的斜体、`<ol>` 的编号、`<ul>` 的项目符号。要在 [富文本内重载开启它们的默认效果](../../初始化模板/cssReset.scss#L63-L79) 或自定义样式。
    3. 富文本表格常用 `cellspacing`、`border`、`bordercolor`。全局写 `border: 0;` 会盖掉表格边框，所以 [不要重置`table,tbody,tfoot,thead,tr,th,td`的`border`属性](../../初始化模板/cssReset.scss#L26-L27)。
2. 编辑 `contenteditable="true"` 里的内容

    1. 老项目要把当前段落改成二级标题，可试 `document.execCommand('formatBlock', false, 'h2')`。

        >只想让字小一点，给段落加样式。用了 `<h6>`，读屏时这段就成了六级标题。
    2. 嵌入 `contenteditable="false"` 的节点，文字不能改，原有交互还能用，e.g. `<a>` 能跳转，悬停出现手型。整块不好删，可以另加点击删除。
    3. 不可编辑的卡片可以用上面的节点，也可以动态生成一张卡片图插入 `<img>`。
3. 怎么插入内容

    1. 使用原生[`document.execCommand`](https://developer.mozilla.org/zh-CN/docs/Web/API/Document/execCommand)操作`contenteditable="true"`的DOM内容（或`document.designMode === 'on'`的整个文档、`某iframe.contentDocument.designMode === 'on'`的整个`<iframe>`）。

        >如：[pell](https://github.com/jaredreich/pell)。

        同一个命令在不同浏览器里生成的标签和 `style` 可能不同。把内容存下来，重新打开，再检查显示结果。

        - <details>

            <summary>老项目里常见的编辑结果</summary>

            1. `<b>`或`<strong>`
            2. `<i>`或`<em>`
            3. `<u>`
            4. `<strike>`或`<s>`
            5. `<pre>`、`<blockquote>`、`<h1>`~`<h6>`、`<p>` 等块级标签
            6. `<ul>`、`<ol>`、`<li>`
            7. `<img>`
            8. `<a>`
            9. `<hr>`
            10. `<sub>`、`<sup>`
            11. `<font>`

            </details>

            >e.g. 插入整张表格，可把清洗后的 HTML 交给 `document.execCommand('insertHTML', false, html)`。别假定每种标签都有对应的编辑命令。
    2. 自己修改、插入 DOM 实现编辑。

        >如：[quill](https://github.com/quilljs/quill)。

        除了添加标签和`style`之外，还会额外添加`class`和DOM（需自定义样式）。

- 做完怎么验？

    1. **复制、粘贴。** 从网页和办公软件粘贴带链接、图片和嵌套列表的内容。插入和回显前用可靠的 HTML 清洗工具限制标签、属性和 URL 协议。服务端也要校验。
    2. **选区。** 选中半句话，点工具栏加粗。焦点移到按钮上，原来的选区还在吗？编辑区没重建时可保存、恢复 `Range`。重建过就按文档里的位置重新定位。
    3. **输入法。** 用拼音选词，按回车确认时别误提交。在 `compositionstart` 到 `compositionend` 之间避免重写整个编辑区。
    4. **撤销、重做。** 输入、粘贴、改格式，再逐步撤销和重做。除了内容，也看光标位置。换目标浏览器再走一遍。
