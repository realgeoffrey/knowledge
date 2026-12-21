# IDEs' Setting

## 目录
1. [Cursor](#cursor)
1. [Visual Studio Code](#visual-studio-code)
1. [JetBrains](#jetbrains)
1. [IntelliJ IDEA](#intellij-idea)
1. [WebStorm](#webstorm)

---

### Cursor
>继承Visual Studio Code。

1. [settings-cursor.json](./settings-cursor.json)
2. [keybindings-cursor.json](./keybindings-cursor.json)
3. AI配置相关

    1. [Rules](https://cursor.com/cn/docs/context/rules) 写项目背景和长期约束，启用后放进模型上下文，省去每次跟 Agent 聊天都重复交代。`.mdc` 的 `description`、`globs`、`alwaysApply` 决定何时应用，也可手动 `@`。Commands 是手动输入 `/` 触发的常用提示模板，如写测试、重构。

        | 放哪儿 | Rules | Commands |
        | --- | --- | --- |
        | 项目 | `.cursor/rules/` | `.cursor/commands/` |
        | 用户 | Cursor 设置或 `~/.cursor/rules/` | `~/.cursor/commands/` |

    ><details>
    ><summary>哪些配置会作用于 Tab 补全？</summary>
    >
    >Rules 作用于 Agent 聊天。Tab 有自己的 hook，例如 `beforeTabFileRead` 可控制补全读取文件，`afterTabFileEdit` 可在接受 Tab 编辑后执行脚本。[Cursor Hooks 文档](https://cursor.com/docs/hooks)
    ></details>

    2. 其他配置也分项目和用户。下表写的是项目路径，在前面加 `~/` 就是用户路径。

        | 配置 | 路径 |
        | --- | --- |
        | Agent Skills | `.agents/skills/`、`.cursor/skills/`、`.claude/skills/`、`.codex/skills/` |
        | Hooks | `.cursor/hooks.json`，脚本放 `.cursor/hooks/` |
        | Subagents | `.cursor/agents/`、`.claude/agents/`、`.codex/agents/` |
        | MCP（模型上下文协议） | `.cursor/mcp.json` |

        >关闭「Include third-party Plugins, Skills, and other configs. Automatically import agent configs from other tools」后，不加载 `.claude/`、`.codex/` 等第三方配置，`.agents/` 仍会加载。

        >MCP 用 `npx` 起本地服务时，Node 版本看启动时的 `PATH`。另一个终端 `nvm use` 只改那个 Shell。要固定版本，在启动配置写 Node 绝对路径，重启服务。
    3. 怎么选

    | Cursor 功能 | 自动生效 | 可手动调用 | 核心角色 |
    | --------- | ----- | ------- | ------ |
    | AGENTS.md | 根目录管全项目，子目录可细化 | 否 | 项目说明、开发约定、构建和测试方法 |
    | Rules（`*.mdc`） | 始终、按文件、Agent 判断或仅手动 | `@` | 格式、安全、合规等长期约束 |
    | Skills | 按上下文加载 | `/` | 复用任务流程，按需加载指令、工具定义、审查标准和输出格式 |
    | Commands | 否 | `/` | 手动调用常用模板 |
    | Hooks | 事件触发 | 否 | 指定时机执行脚本 |
    | Subagents | 主 Agent 委派 | `/名称` | 隔离上下文，并行处理专项任务 |
    | MCP | Agent 调用已启用的工具 | 可提示 Agent 调用 | 访问数据库、浏览器等，能力看服务提供的工具和权限 |

    4. Plugins 把 [rules、commands、skills、hooks、subagents、MCP](https://cursor.com/cn/docs/reference/plugins) 打包分发，配置跟着项目或用户级插件安装路径走。私用插件直接复制到 `~/.cursor/plugins/local/某plugin`，无需公开发布。

    >与claude code的扩展基本一致：<https://code.claude.com/docs/zh-CN/features-overview>

    >不同 AI 可能互读 `~/` 下的 `.agents`、`.claude`、`.codex`、`.copilot`、`.cursor`、`.qoder` 等配置。<https://github.com/vercel-labs/skills> 可跨 Agent 查找、安装、更新和删除 Skills，如 `npx skills add https://github.com/obra/superpowers --skill '*' -a qoder -g`。也可用 <https://cli.github.com/manual/gh_skill>。

### Visual Studio Code
1. [settings-vscode.json](./settings-vscode.json)
2. [keybindings-vscode.json](./keybindings-vscode.json)

    - ![文件: 比较活动文件与剪贴板](./images/compare.png)

    - IDE读取[jsconfig.json和tsconfig.json](https://www.typescriptlang.org/zh/tsconfig/)进行[JS语言服务](https://github.com/microsoft/TypeScript/wiki/JavaScript-Language-Service-in-Visual-Studio)。

        为什么 IDE 能跳转，运行却找不到模块？e.g. `tsconfig.json` 的 `paths` 把 `@/*` 映射到 `./src/*`，编辑器能找到 `@/utils`，`tsc` 输出的导入路径仍是 `@/utils`。打包工具或运行环境也得能解析这个别名。

        >旧项目可能还配了 `baseUrl`。从 TypeScript 4.1 起，`paths` 可以单独使用，路径相对声明它的配置文件解析。`baseUrl` 在 6.0 弃用，7.0 移除。迁移时把原来的基准目录写进映射值。

### JetBrains
通过 JetBrains Account 或离线激活码激活许可证。[JetBrains 激活说明](https://www.jetbrains.com/help/idea/register.html)

### IntelliJ IDEA
1. [Backup and Sync](https://plugins.jetbrains.com/plugin/20868-backup-and-sync)
1. 或手动导出、导入配置（如：我的[settings-IDEA.zip](./settings-IDEA.zip)）。

### WebStorm
1. 在线同步设备可以用：

    ><https://www.jetbrains.com/help/idea/sharing-your-ide-settings.html>。

    1. [Backup and Sync](https://plugins.jetbrains.com/plugin/20868-backup-and-sync) JetBrains账号间同步（2022.3+默认这个）。
    2. 或手动导出、导入配置（如：我的[settings-webstorm.zip](./settings-webstorm.zip)）。
    3. 或 [~~Settings Repository (Deprecated)~~](https://plugins.jetbrains.com/plugin/7566-settings-repository-deprecated-)设置外部同步仓库（如：我的[JetBrainsSettingsRepository](https://github.com/realgeoffrey/JetBrainsSettingsRepository)）。

<details>
<summary>调整内存、处理终端乱码和索引异常</summary>

2. 调整 IDE 的最大堆内存，打开 **Help → Change Memory Settings**，修改后保存并重启。要调整其他 JVM 参数，再用 **Help → Edit Custom VM Options**。

>~~IDE has its own language plugins. or using 3rd part pack: Chinese Language Pack：please go to [jetbrains-in-chinese](https://github.com/pingfangx/jetbrains-in-chinese) (or [WebStorm-Chinese](https://github.com/ewen0930/WebStorm-Chinese), [PhpStorm-Chinese](https://github.com/ewen0930/PhpStorm-Chinese), or [PyCharm-Chinese](https://github.com/ewen0930/PyCharm-Chinese)).~~

3. （Windows）Terminal的vi乱码解决办法：

    在Git安装目录下的etc目录下的bash.bashrc文件（如：`C:\Program Files\Git\etc\bash.bashrc`），最后一行添加：

    ```text
    export LANG="zh_CN.UTF-8"
    export LC_ALL="zh_CN.UTF-8"
    ```
4. 搜不到文件时，先检查搜索范围、目录是否被排除、索引是否建完。怀疑缓存损坏，再用 **File → Invalidate Caches… → Invalidate and Restart**。保留 Local History，重启后等索引重建。

</details>
