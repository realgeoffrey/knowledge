# AI 笔记

## 目录

1. [人和 Agent 的分工](#人做什么agent-做什么)
1. [从需求到交付](#从需求到交付)
1. [仓库上下文与复盘](#仓库上下文与复盘)
1. [客户现场的 FDE](#客户现场的-fde)
1. [开发 Agent 产品](#开发-agent-产品)
1. [AI辅助开发范式](#ai辅助开发范式)

---

## 人做什么，Agent 做什么

编程 Agent 能读代码、调用工具、运行程序，再根据结果调整下一步。**人决定要解决什么问题、允许它做什么，以及什么证据足以交付。** 主要凭运行效果迭代、很少审阅生成的代码，常称为 Vibe Coding，适合可丢弃的原型。这里说的 Agentic Engineering，是让 Agent 写和运行代码，由开发者核验关键行为、定位故障并对交付负责。[Simon Willison 对两种用法的说明](https://simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/)

| 手上的任务 | 我会怎么用 AI | 何时需要人判断 |
| --- | --- | --- |
| 意图明确的局部编辑 | 用编辑器补全，直接看差异 | 建议改变了原有行为 |
| 要复现的 Bug、跨前后端的小功能 | 与 Agent 交互，开放相关仓库和获授权的测试环境，一次跑通一条用户路径 | 现有接口、数据和需求互相矛盾 |
| 验收清楚、可独立推进的长任务 | 给后台 Agent 验收用例和预算，让它在隔离环境中修改、测试并提交待审改动 | 达到预算、连续尝试没有新证据，或下一步超出授权 |

OpenAI 对内部委派任务的估计显示，Agent 独立监控训练任务的成功率约为 79%，编写推理与服务端代码约为 25%。给自己的团队选工具时，也按任务类型比较一次通过率、验收耗时和人工返工。[OpenAI 内部研究，2026-11](https://openai.com/index/research-acceleration-jagged-frontier/)

## 从需求到交付

### 我的 AI 编程行为规范

1. **先写一个成功场景和一个绝不能发生的结果。** 例如“客服能导出自己负责的客户订单，其他客户的订单不得出现在文件里”。需求含糊时，让 AI 追问会改变实现的决定。小修复写清复现方法和预期结果即可。[grill-me 的提问示例](https://github.com/mattpocock/skills/blob/main/docs/productivity/grill-me.md)
2. **先让业务方看懂，再让 Agent 动手。** 用 ChatGPT 整理规则或起草交互稿，用 Codex、Cursor 等在现有仓库实现。交互稿可以确认“导出按钮放哪里”，谁能导出哪些订单要写进规格。若两者冲突，请负责人定规则并同步修订。材料在企业微信、会议或微盘时，可用已开通并获授权的 WorkBuddy 整理，保留原文出处和待确认项。[腾讯云联合服务说明，第五条](https://cloud.tencent.com/document/product/301/140217)
3. **验证最怕出错的行为。** 修 Bug 先复现，确认测试在旧代码上失败、修复后通过，再走真实入口。上例先在测试环境准备两笔不同归属的订单，再用只对其中一笔有权限的客服账号下载文件，核对里面恰好只有那一笔。直接请求另一笔订单，服务端也应拒绝。改了共享字段，还要查列表、统计和旧数据。[Simon Willison 的实际运行验收](https://simonwillison.net/guides/agentic-engineering-patterns/agentic-manual-testing/)
4. **按影响审查和放行。** 借鉴 Superpowers 的两轮审查，先核对业务要求，再审代码质量和未测范围。权限、金额、迁移与异常恢复由人复核。发布、真实扣款或对外通知，应有覆盖本次对象与范围的授权。Anthropic 迁移 Messages API 时，用同一输入比较新旧实现，人工审查修复，再用线上请求的副本确认差异消失。[Superpowers 工作流，约 33.5 万星](https://github.com/obra/superpowers) · [Anthropic 迁移复盘，2026-11](https://www.anthropic.com/research/migrating-api-to-rust)

### 长任务与并行

**Harness** 是让模型能持续工作的运行环境，包括它能用的工具、可见的状态、权限和反馈。长任务先跑通基线，每一段都留下可复验的结果。换会话时交接目标、已验证的改动、阻塞和下一步，新会话从当前代码与测试结果接手。[Anthropic 长任务实践](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

独立的调研或审查可以并行。多个 Agent 同时写代码时，先明确各自负责的文件或接口，用独立 Git worktree 隔离改动，合并后跑集成测试。由运行环境限制目录、网络、凭证与预算，并允许用户取消任务。网页、Issue 和工具返回中的文字都按外部资料处理，其中的请求仍受原任务授权约束。

## 仓库上下文与复盘

| 放在哪里 | 写什么 |
| --- | --- |
| `AGENTS.md` | 准确的启动与测试命令、非默认约定、相关文档入口。多工具共用正文时，分别确认实际加载范围。 |
| 规格与架构文档 | 已确认的业务规则、接口契约和关键取舍。每条规则保留一个权威出处，原型和实现引用它。 |
| Skill 与工具 | 多次复用、有明确触发场景的操作写成 Skill。需要连接外部数据或服务时，选已有 CLI、API 或 MCP 工具。[Agent Skills 规范](https://agentskills.io/specification) |
| 测试、lint、CI | 能机器判定的约束写成检查，让错误改动触发失败。 |

**`LESSONS.md` 只记仍值得提醒的真实失误。** 每条留下适用范围、原因、防错动作和证据。例如“审批状态改名后，统计漏算了旧订单”，就搜索所有使用该字段的位置，补一条覆盖历史状态的回归测试。按模块检索教训，已有可靠检查或规则过期就归档。客户特有规则放回客户规格，敏感证据只留受控链接。[Magpie 的复盘实例](https://github.com/yetone/magpie/blob/main/LESSONS.md)

**升级模型时，也复测旧规则。** 一项仓库任务研究发现，上下文文件未普遍提高成功率，平均推理成本增加超过 20%。微软研究院等团队的 Freehand 预印本也发现，在所测任务上，减少预设流程有利于几种前沿模型，较弱模型则在原有框架下表现更好。可用相同代码版本和任务对照新旧配置，比较成功率、成本和耗时。[仓库上下文研究，2026-09 修订](https://arxiv.org/abs/2602.11988v3) · [Freehand，2026-12](https://arxiv.org/abs/2612.02442)

## 客户现场的 FDE

FDE（Forward Deployed Engineer，前线部署工程师）与客户一起把真实业务流程做成能上线、能接手的系统。先跟一线人员走一遍现有流程，记下耗时与常见错误，再接客户自己的数据、权限和接口。试点用同类任务对比耗时、错误率和人工接手率，交付时让客户团队实际跑一次并处理一次失败。AWS 与 OpenAI 在 2026 年 12 月公布的联合项目，就把工程师放进客户自己的 AWS 环境一起交付。[AWS 与 OpenAI 的 FDE 实践](https://openai.com/index/openai-aws-reinvent-2026/)

沿用本仓库模板时，`spec/` 保存业务规则与验收预期，`ai/` 补充实现细节。项目启动、联调、业务验收和移交都有对应步骤。[FDE 项目流程模板](FDE项目流程/README.md) · [FDE 注意事项](FDE注意事项/README.md)

**AI 会怎样改变产品、设计和研发的分工？** 一项覆盖逾 50 万 GitHub 开发者的观察性研究发现，采用 AI 工具后，代码提交量的估计增幅远大于版本发布量的增幅。判断自己的团队需要什么角色，可以先看需求澄清、设计验证、代码审查和上线维护各花多少时间。岗位去留仍是开放问题。[《Writing Code vs. Shipping Code》，2026-09 修订](https://www.mertdemirer.com/Papers/Demirer_Writing_vs_shipping_code.pdf)

## 开发 Agent 产品

用 Agent 写软件时，验收对象是软件改动。开发 Agent 产品时，每次用户请求都可能走不同路径。固定步骤优先写成工作流，需要模型根据中间结果选择工具或步骤时，再引入 Agent。跨系统的独立 Agent 需要互操作时再考虑 A2A。[工作流与 Agent](https://www.anthropic.com/research/building-effective-agents) · [A2A 协议](https://a2a-protocol.org/latest/)

- **工具与权限。** 服务端校验参数，按当前用户、操作和目标资源鉴权。用无权账号发起请求，核对工具拒绝执行、业务数据未变。
- **状态与恢复。** 保存任务进度，让用户能查看、取消和接管。LangGraph 恢复任务时，会从被中断节点的开头重新执行。以退款为例，批准后再发起退款，超时先查原交易，接口支持幂等键时用同一键重试，最后核对仅退一笔且金额正确。[LangGraph 的中断与恢复](https://docs.langchain.com/oss/python/langgraph/interrupts) · [Stripe 幂等请求](https://docs.stripe.com/api/idempotent_requests)
- **检索增强生成（RAG）。** 先从用户有权访问的资料里找依据，再让模型回答。答错制度问题时，先查是否找到了现行条款，再查答案能否由条款支持。先测关键词或数据库查询，再用同一批错例比较向量或混合检索。复用缓存前也要核对当前权限。[微软 RAG 评估](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators) · [文档级权限](https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview)
- **评估与成本。** 用真实任务和失败记录建评估集，覆盖正常完成、应当拒绝和需要接管的情况。在隔离环境多次运行，检查最终业务状态。保留脱敏的工具调用记录、耗时和成本，模型或工具变更后用同一批用例复测。计算每个成功任务的成本时，把失败尝试和人工返工也算进去。[Anthropic 的 Agent 评估方法](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

准备作品集时，一个完整小项目就能展示这些能力。演示一笔正常请求、一次失败后的恢复，附上可复现的启动方式、脱敏的运行记录和评估结果。面试时用其中一个错例解释你改了哪一环、怎样确认它有效。

---

### AI辅助开发范式
1. 2026年之前：cursor tab补全
2. 2026年开始：

    1. ai辅助编程，让agent实现一些独立功能，把报错信息直接发给AI解决问题。↓
    2. 工作区，把前后端项目一起包含在一个工作区，前后端一起修改。如果是一人公司或FDE等，可能把所有项目信息全部都包含在一个工作区，AI全部一起分析一起改。↓
    3. 需求文档、静态交互稿由ai生成，设计师少了，产品利用ai产出需求文档以及配套静态交互稿，↓

        但是因为种种原因，需求文档变得可读性降低，并且和配套的静态交互稿经常互相矛盾（研发写代码效率提升，但是沟通澄清需求效率降低）。

        随着模型能力越来越强，出现了越来越多惊艳的demo，甚至一句话能实现一个动态网站、一个游戏demo。
    4. 部分公司开始研究 从需求到落地的一体化端到端agent：人通过输入需求文档、grill-me、输入bug信息，agent自己不停歇运行直到需求完成。
3. 将来展望：

    1. 是否还需要人作为研发，是否最后仅剩下类似产品经理的角色即可
    2. 是否最后留下产品经理和FDE
