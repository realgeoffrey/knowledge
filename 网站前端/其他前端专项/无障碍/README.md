### 无障碍

#### 键盘和读屏检查

优先用原生控件，输入框配可见标签。点标签，能聚焦输入框或勾选复选框吗？[W3C 表单标签示例](https://www.w3.org/WAI/tutorials/forms/labels/)

1. **放下鼠标。** 用 `Tab`、`Shift+Tab` 走一遍，顺序对吗？焦点看得见吗？只用键盘能操作吗？
2. **打开读屏。** 名称、角色、状态都要听得出来。只听到「按钮」「编辑框」，先查可访问名称。
3. **走完整页。** 查标题层级、图标按钮用途。信息图要有等价替代文本，装饰图用 `alt=""`。弹窗打开、校验失败、结果更新后再走一遍。[W3C 快速检查](https://www.w3.org/WAI/test-evaluate/easy-checks/)

>按了 Tab 却不知道焦点在哪儿？先查 [CSS reset](../../初始化模板/cssReset.scss#L33) 有没有清掉 `outline`。保留浏览器的焦点框，或用 `:focus-visible` 补一个在当前背景下看得清的。

e.g. 用键盘改收货地址，分两次试。

1. 打开模态框，焦点移入框内。正着、反着按 Tab，焦点都留在框内。按 Esc 关闭后，焦点通常回到「修改地址」按钮。
2. 提交失败，给出「邮编应为 6 位数字」等具体提示。用 `aria-invalid="true"` 标出出错的输入框，`aria-describedby` 指向提示的 `id`。焦点移回来，能听到哪里错、怎么改吗？改对后清掉错误状态。

#### 读屏工具

| 平台 | 工具 |
| --- | --- |
| Android / iOS | TalkBack / VoiceOver（旁白）。手机可设置辅助功能快捷键，方便开发时切换。 |
| Windows | NVDA、JAWS |
| macOS / ChromeOS | VoiceOver（旁白）/ ChromeVox |

Web 开发可查 [MDN 无障碍](https://developer.mozilla.org/zh-CN/docs/Web/Accessibility)、[Vue 无障碍指南](https://cn.vuejs.org/guide/best-practices/accessibility.html)及 [React 输入框与标签](https://react.dev/reference/react-dom/components/input#providing-a-label-for-an-input)。跨端控件见 [React Native 无障碍](https://reactnative.dev/docs/accessibility)和本仓库的 [Hippy React 实践](../../Hippy学习笔记/README.md#hippy-react-无障碍)。
