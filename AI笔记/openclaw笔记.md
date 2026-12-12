# OpenClaw 笔记

| 项目 | 什么时候用 | 记忆和隔离 |
| --- | --- | --- |
| [OpenClaw](https://github.com/openclaw/openclaw)（TypeScript，MIT） | 自托管，多渠道、多插件。Gateway把WhatsApp、Telegram、Slack等消息分给智能体。 | `MEMORY.md` 记长期事实和决定，`memory/YYYY-MM-DD.md` 记当天的事。工具沙盒默认关，开启后仍要管宿主权限和挂载。 |
| [QwenPaw（原 CoPaw）](https://github.com/agentscope-ai/QwenPaw)（Python，Apache-2.0） | 用AgentScope接钉钉、飞书、QQ、Discord、iMessage等。本机、云上都能跑，支持多智能体、工作区和Skills。 | ReMe管理可编辑、检索的Markdown记忆。Tool Guard查调用，File Guard护敏感路径，可配系统沙盒。 |
| [nanobot](https://github.com/HKUDS/nanobot)（Python，MIT） | 想自己改个轻量助手。网关接Web UI、终端和聊天应用，支持MCP。 | 跨会话记忆可用Dream整理。工作区范围、shell进程沙盒分开配。 |
| [NanoClaw](https://github.com/nanocoai/nanoclaw)（TypeScript，MIT） | 宿主按会话调度容器。WhatsApp、Telegram、Slack、Discord适配器按需装。默认Claude Agent SDK，也可选Codex、Cursor、OpenCode。 | 各组独立工作区和记忆。默认容器隔离，实际边界看镜像和挂载。 |
| [ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw)（Rust，MIT或Apache-2.0） | 想部署单个二进制，模型、工具、记忆可换。支持Discord、Telegram、Matrix、邮件、CLI。 | SQLite和嵌入检索。默认受监督，按风险控制操作，可另配系统沙盒。 |
| [memU](https://github.com/NevaMind-AI/memU)（Python） | 给已有智能体共享跨会话、跨设备的记忆。要完整助手看[memUBot](https://github.com/NevaMind-AI/memUBot)。 | 用Wiki整理、索引和检索记忆，也能从任务里提炼Markdown技能。隔离看宿主和存储后端。 |

>memU的README标Apache-2.0，[许可原文](https://github.com/NevaMind-AI/memU/blob/main/LICENSE.txt)第2条措辞有改动。

1. OpenClaw 流程图

    消息 → Gateway选会话 → 智能体组装上下文、调模型（需要时调工具，把结果交还模型）→ Gateway从原渠道回复。[网关架构](https://docs.openclaw.ai/concepts/architecture) · [智能体循环](https://docs.openclaw.ai/concepts/agent-loop)

    ```mermaid
    flowchart TB
        %% 定义颜色样式
        classDef layerL1 fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,color:#000
        classDef layerL2 fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#000
        classDef layerL3 fill:#e8f5e9,stroke:#388e3c,stroke-width:2px,color:#000
        classDef layerL4 fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px,color:#000
        classDef highlightNode fill:#fff9c4,stroke:#fbc02d,stroke-width:2px,color:#000
        classDef defaultNode fill:#fff,stroke:#999,stroke-width:1px,color:#333

        subgraph L1["1. 用户接入层 (User Access Layer)"]
            direction LR
            User((用户))
            Gateway["Gateway Control Plane<br/>(网关控制平面)<br/>WhatsApp, Telegram, ..."]
            Canvas["设备节点 (Nodes)<br/>可按设备能力提供 Canvas 等功能"]

            User -- "1.发送消息/交互" --> Gateway
            User -- "2.查看/操作 UI" --> Canvas
            Gateway <--> Canvas
        end
        class L1 layerL1

        subgraph L2["2. 智能体核心 (Agent Core)"]
            direction LR
            subgraph CoreService["OpenClaw 核心服务 (Local / Self-hosted)"]
                direction LR
                Context["上下文组装 (Context Engine)<br/>-------------------<br/>• 当前会话历史<br/>• 工作区记忆文件<br/>• 可用工具与技能说明"]
                Decision(("决策与推理循环<br/>(Decision Loop)"))

                Context <--> Decision
            end
            LLM{"多模型路由与容灾<br/>(Model Failover)<br/>Claude, DeepSeek, GPT, ..."}

            Decision -- "调用模型，可按配置轮换凭据或切换备用模型" --> LLM
            LLM -- "回复文本或工具调用请求" --> Decision
        end
        class L2 layerL2

        subgraph L3["3. 执行与能力生态 (Execution & Capability Layer)"]
            direction LR
            Tools["执行工具 (Tools)<br/>-------------------<br/>• 可配置沙盒执行<br/>• 节点命令受权限与审批控制<br/>(system.run)"]
            Skills["技能与插件 (Skills & Plugins)<br/>-------------------<br/>• SKILL.md 提供使用说明<br/>• 插件可注册工具和渠道"]
            Auto["主动触发引擎<br/>(Cron / Event / Webhook)"]
        end
        class L3 layerL3

        subgraph L4["4. 响应与持续性 (Response & Persistence)"]
            DB[("持久化存储<br/>会话历史、工作区记忆文件")]
        end
        class L4 layerL4

        %% 层级间核心连线
        Gateway -- "3.转发请求" --> Decision

        Decision -- "4.调用" --> Tools
        Tools -- "返回工具结果" --> Decision
        Skills -. "提供技能说明" .-> Context
        Skills -. "插件注册工具" .-> Tools
        Auto -- "唤醒会话或发起运行" --> Gateway

        Decision -. "持久化记忆/状态" .-> DB
        DB -. "读取会话与记忆" .-> Context

        Decision -- "5.返回最终响应" --> Gateway
        Gateway -- "6.向原渠道投递回复" --> User

        %% 节点基础样式应用
        class User,Gateway,Context,Decision,Tools,Auto,DB defaultNode
        %% 高亮显示节点、模型与扩展能力
        class Canvas,LLM,Skills highlightNode
    ```

    图中的沙盒只在启用时隔离工具执行，Tailscale 用于远程访问 Gateway。工作区 Markdown 文件保存长期记忆，搜索索引帮助检索。[沙盒](https://docs.openclaw.ai/gateway/sandboxing) · [Tailscale](https://docs.openclaw.ai/gateway/tailscale) · [记忆](https://docs.openclaw.ai/concepts/memory)
