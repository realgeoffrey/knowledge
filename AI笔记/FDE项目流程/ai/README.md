# AI 实现补充

业务定义见 [spec](../spec/README.md)，执行边界见 [AGENTS](../AGENTS.md)。这里只保留代码之外仍有用的实现决定、工程命令和当前技术限制；没有实际需要就不新增文件。

## 按真实工程填写

- 工程入口、运行环境与安装/启动/构建/测试命令：依据实际构建文件与锁文件核定，不从模板猜测。
- 采用的技术与组件映射：复用相邻实现；数据结构与接口优先引用已有定义，不复制业务字段或 OpenAPI。
- 技术限制与恢复方式：只写当前适用且不能直接从代码得知的内容，不记录会议、任务过程或逐次测试结果。

## 检查命令

在项目根按影响选择：

```sh
python3 ai/scripts/check_context.py
python3 ai/scripts/sync_design.py --check
python3 -m unittest discover -s ai/scripts -p 'test_*.py'
node --test ai/scripts/test_*.cjs
```

- 改入口、链接、编号、目录，跑结构检查。
- 改设计 tokens、规范标记、页面登记，先改[design.md](../prototypes/design.md)，跑 `python3 ai/scripts/sync_design.py`，再加 `--check` 核对。
- 改 Python 工具，跑对应单测。改原型交互或共享脚本，跑 Node 测试，再实际操作受影响页面。

结构检查默认读取根入口及 `spec/`、`prototypes/`、`ai/` 的 Markdown。来源与人工待定文件仅核目标存在，不读正文；`--check-file <项目相对路径.md>` 可追加其他项目 Markdown，拒绝保护文件及符号链接绕过。

检查简单的单行内联链接和单行引用定义，核对已读 Markdown 的 ATX 标题及显式锚点。规格内形如 `[验收 AC-002](#ac-001)` 的内联链接会报编号不符。同时检查编号重复、页面登记、设计值及版本同步。

`spec/` 本地引用限目录内相对路径和锚点。法律法规须先核实官方页面正文，再将完整网址逐条登记到 `check_context.py` 的 `LEGAL_REFERENCE_URLS`。

填好规格再跑 `python3 ai/scripts/check_context.py --coverage`。`--coverage` 双向核对规格标题开头的 `REQ-数字` 和表格首格的 `AC-数字-数字`，允许反引号和省略行首竖线。只有占位符时默认检查可通过，启用覆盖检查会返回非零。

同组少一条反例或验收结果写反，编号仍可能齐全。在 Git 仓库中用 `git diff --unified=0 HEAD -- spec` 核对删改行，并用 `git status --short -- spec` 找出未跟踪的新文件。

远程页面内容、HTML 页内锚点、Mermaid 语法、布局和真实接口另行核对。图表变化须在本地实际渲染。临时工具和产物不入库。结果在当前对话说明。
