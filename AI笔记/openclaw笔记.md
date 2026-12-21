# OpenClaw 笔记

| 项目 | 什么时候用 | 记忆和隔离 |
| --- | --- | --- |
| [OpenClaw](https://github.com/openclaw/openclaw)（TypeScript，MIT） | 自托管，多渠道、多插件。Gateway 把 WhatsApp、Telegram、Slack 等渠道的消息分给智能体。 | `MEMORY.md` 记长期事实和决定，`memory/YYYY-MM-DD.md` 记当天的事。工具沙盒默认关闭，开启后仍要留意宿主机权限和目录挂载。 |
| [QwenPaw（原 CoPaw）](https://github.com/agentscope-ai/QwenPaw)（Python，Apache-2.0） | 用 AgentScope 接钉钉、飞书、QQ、Discord、iMessage 等。本机、云上都能跑，支持多智能体、工作区和 Skills。 | 用 ReMe 管理、检索 Markdown 记忆文件。Tool Guard 检查工具调用，File Guard 保护敏感路径，还可以配置系统沙盒。 |
| [nanobot](https://github.com/HKUDS/nanobot)（Python，MIT） | 想自己改个轻量助手。网关接 Web UI、终端和聊天应用，支持 MCP。 | 可用 Dream 整理跨会话记忆。工作区范围和 Shell 进程的沙盒可以分开配。 |
| [NanoClaw](https://github.com/nanocoai/nanoclaw)（TypeScript，MIT） | 宿主按会话调度容器。WhatsApp、Telegram、Slack、Discord 适配器按需装。默认用 Claude Agent SDK，也可选 Codex、Cursor、OpenCode。 | 各组有独立的工作区和记忆。默认用容器隔离，实际边界看镜像和挂载。 |
| [ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw)（Rust，MIT 或 Apache-2.0） | 想部署单个二进制，模型、工具、记忆可换。支持 Discord、Telegram、Matrix、邮件、CLI。 | 用 SQLite 存储，支持向量检索。默认受监督，按风险控制操作，可另配系统沙盒。 |
| [memU](https://github.com/NevaMind-AI/memU)（Python） | 给已有的智能体加上跨会话、跨设备的记忆。要完整的助手可以看 [memUBot](https://github.com/NevaMind-AI/memUBot)。 | 用 Wiki 整理、索引和检索记忆，也能从任务里提炼 Markdown 技能。隔离看宿主和存储后端。 |

>memU 的 README 标注为 Apache-2.0，[许可原文](https://github.com/NevaMind-AI/memU/blob/main/LICENSE.txt)第 2 条的措辞有改动。

1. OpenClaw 流程图

    e.g. 在聊天里问一句「上次决定用哪个方案？」消息到 Gateway，先找到对应的智能体和会话。智能体组装上下文，必要时调工具查记忆，把查到的内容交给模型。最后由 Gateway 把答复发回原渠道。[网关架构](https://docs.openclaw.ai/concepts/architecture) · [智能体循环](https://docs.openclaw.ai/concepts/agent-loop)

    ```mermaid
    flowchart TB
        classDef access fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,color:#000
        classDef agent fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#000
        classDef tool fill:#e8f5e9,stroke:#388e3c,stroke-width:2px,color:#000
        classDef memory fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px,color:#000
        classDef model fill:#fff9c4,stroke:#fbc02d,stroke-width:2px,color:#000

        User((用户)) -->|1. 发送消息| Gateway["Gateway 网关<br/>选择智能体和会话"]
        Auto["定时任务、Webhook"] -.-> Gateway
        Gateway <-.-> Nodes["设备节点<br/>可提供 Canvas"]
        Gateway -->|2. 转发请求| Context["组装上下文"]
        DB[("会话历史<br/>工作区记忆文件")] -.-> Context
        Skills["工具和技能说明"] -.-> Context
        Context --> Loop("智能体循环")
        Loop <-->|3. 请求与回复| LLM["模型<br/>可配置故障切换"]
        Loop <-->|4. 调用与结果| Tools["工具<br/>按需执行"]
        Loop -->|5. 返回最终答复| Out["Gateway 网关"]
        Out -->|6. 发回原渠道| Back((用户))

        class User,Gateway,Nodes,Out,Back access
        class Context,Loop agent
        class Auto,Skills,Tools tool
        class DB memory
        class LLM model
    ```

    沿实线看一次对话。模型直接给出答案，就从第 3 步到第 5 步。模型要求调工具，就把第 4 步的结果交回第 3 步，这两步可能重复几次。

    - 技能里的 `SKILL.md` 写明什么时候用、怎么用。插件可以注册工具和消息渠道。
    - Gateway 跑在宿主机上，可以通过 Tailscale 远程访问。开启沙盒后，哪些工具在沙盒里执行取决于配置。
    - 在设备节点上执行 `system.run`，还要看 Gateway 的命令策略和节点上的执行审批。

    >找不到上次的决定，先看有没有写进对应工作区的记忆文件，再看当前会话能不能读取、索引能不能检索到。[沙盒](https://docs.openclaw.ai/gateway/sandboxing) · [Tailscale](https://docs.openclaw.ai/gateway/tailscale) · [记忆](https://docs.openclaw.ai/concepts/memory)
