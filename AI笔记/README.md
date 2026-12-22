# AI 笔记

## 目录
1. [人和 Agent 的分工](#人做什么agent-做什么)
1. [从需求到交付](#从需求到交付)

    1. [我的 AI 编程行为规范](#我的-ai-编程行为规范)
    1. [反复让 AI 查问题为什么不收敛](#反复让-ai-查问题为什么不收敛)
    1. [长任务与并行](#长任务与并行)
1. [仓库上下文与复盘](#仓库上下文与复盘)
1. [客户现场的 FDE](#客户现场的-fde)
1. [开发 Agent 产品](#开发-agent-产品)
1. [AI辅助开发范式](#ai辅助开发范式)

---

## 人做什么，Agent 做什么

我定 **做什么、能动什么、怎么才算做完**。Agent 读代码、改、跑，碰到问题再接着改。

- 做个用完就丢的 demo，主要看效果，很少看代码（Vibe Coding）。
- 代码要上线，Agent 写完，我还得验关键流程、查问题、对结果负责（Agentic Engineering）。[Simon Willison 对两种用法的说明](https://simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/)

| 手上的任务 | 我会怎么用 AI | 何时需要人判断 |
| --- | --- | --- |
| 意图明确的局部编辑 | 用编辑器补全，直接看差异 | 建议改变了原有行为 |
| Bug、跨前后端的小功能 | 开放相关仓库和获授权的测试环境，一次跑通一条路径 | 接口、数据跟需求对不上 |
| 验收明确的独立长任务 | 给用例和预算，后台隔离运行，改完提交待审 | 预算用完、反复试没进展或下一步超出授权 |

换个任务，Agent 的表现可能差很多。OpenAI 在内部研究里估算，Agent 独立完成训练监控的成功率约为 79%，写推理和服务端代码约为 25%。我选工具也分任务看一次通过率、验收时间和返工量。[OpenAI 内部研究，2026-11](https://openai.com/index/research-acceleration-jagged-frontier/)

## 从需求到交付

### 我的 AI 编程行为规范

e.g. 客服导出订单。

1. **把能做、不能做的各说一句。** 能导出自己负责的客户订单，别人的一条也不能混进来。有歧义，让 AI 追问影响实现的地方。小 bug 给复现步骤和预期即可。[grill-me 的提问示例](https://github.com/mattpocock/skills/blob/main/docs/productivity/grill-me.md)
2. **先跟业务对一遍。** 按钮放哪看交互稿，能导谁的订单看规格。两边对不上，找负责人确认再同步。ChatGPT 起草，Codex、Cursor 在仓库实现。企业微信、会议和微盘资料可交给已授权的 WorkBuddy 整理，留出处和待确认项。[腾讯云联合服务说明，第五条](https://cloud.tencent.com/document/product/301/140217)
3. **怎么验？** 测试环境放两笔不同归属的订单。用客服账号导出，打开文件核对订单号。只能有自己那笔，直接请求另一笔也要被服务端拒绝。修 bug 先看测试在旧代码上失败，改完跑通再走真实入口。动了共享字段，顺带查列表、统计和旧数据。[Simon Willison 的实际运行验收](https://simonwillison.net/guides/agentic-engineering-patterns/agentic-manual-testing/)
4. **先审业务，再审代码和漏测的地方。** 权限、金额、迁移和异常恢复由人复核。发布、扣款、对外通知先核对授权对象和范围。[Superpowers 工作流](https://github.com/obra/superpowers)

>迁移接口，测试快全过了就能切流量吗？Anthropic 迁移 Messages API 时，Rust 版一度通过了约 98% 的测试，拿线上请求对照，新旧实现的输入处理结果却只有约四分之一能对上。e.g. 同一段 JSON，连 Emoji 的转义方式也要比。[Anthropic 迁移复盘，2026-11](https://www.anthropic.com/research/migrating-api-to-rust)

### 反复让 AI 查问题为什么不收敛

「找出所有问题」没有终点：每轮都能换个角度挑出新的 P2/P3，修完还可能产生新问题。**目标是判断这次变更能否带着可接受的风险合并，不是把问题清零。** AI 的意见和严重度都要核实。

- 只修有证据的问题：具体路径、可达输入、实际影响。只有确认的 P0/P1 能阻塞；其余记录、延后或写明理由驳回。严重度看影响和概率，修复成本只定优先级。
- 只审本次 diff 和相关路径；风格、类型、单测交给工具和 CI。修复取最小改动，先复现再验证；复查只看原问题和回归。
- 维护问题台账；阻断项已解决、测试通过、剩余风险有处置就结束。不能因为轮数到了就放行。
- 不数意见条数，看上线后漏掉的缺陷、返工和耗时。同类提醒出现两次，就写成测试、lint 或规格。

详细规则和提示词：[AI 审查规则](./AI审查规则.md)

### 长任务与并行

**Harness** 就是 Agent 工作时能用的工具、能看到的状态、权限和反馈。长任务先跑通现状，分段验证。换会话只交接目标、已验证的改动、卡在哪、下一步做什么。[Anthropic 长任务实践](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

调研、审查可以并行。多人同时改代码，先分好文件和接口，用独立 Git worktree，合并后跑集成测试。运行环境管目录、网络、凭证、预算，用户能随时取消。网页、Issue 和工具返回的文字只当资料，不能扩大授权。

## 仓库上下文与复盘

| 放在哪里 | 写什么 |
| --- | --- |
| `AGENTS.md` | 准确的启动与测试命令、非默认约定、相关文档入口。多工具共用正文时，分别确认实际加载范围。 |
| 规格与架构文档 | 已确认的业务规则、接口契约和关键取舍。每条规则保留一个权威出处，原型和实现引用它。 |
| Skill 与工具 | 多次复用、有明确触发场景的操作写成 Skill。需要连接外部数据或服务时，选已有 CLI、API 或 MCP 工具。[Agent Skills 规范](https://agentskills.io/specification) |
| 测试、lint、CI | 能机器判定的约束写成检查，让错误改动触发失败。 |

**`LESSONS.md` 记踩过、还可能再踩的坑。** e.g. 改审批状态名，统计漏算了旧订单。记下影响哪个模块、为什么漏、怎么防、证据在哪。搜全字段用法，补历史数据回归。已有可靠检查或规则过期就归档。客户规则写回规格，敏感证据只放受控链接。[Magpie 的复盘实例](https://github.com/yetone/magpie/blob/main/LESSONS.md)

换模型后，先用同一份代码和同一批任务，分别试试带上和去掉旧规则。看成功率、成本和耗时。有研究发现，上下文文件没普遍提高成功率，平均推理成本却涨了 20% 以上。Freehand 预印本里，少规定流程有利于几种前沿模型，较弱的模型反而更依赖原框架。[仓库上下文研究，2026-09 修订](https://arxiv.org/abs/2602.11988v3) · [Freehand，2026-12](https://arxiv.org/abs/2612.02442)

## 客户现场的 FDE

FDE（Forward Deployed Engineer，前线部署工程师）跟客户一起把业务流程做成能上线、能接手的系统。e.g. [AWS 与 OpenAI 的 FDE 实践](https://openai.com/index/openai-aws-reinvent-2026/)，工程师进客户自己的 AWS 环境一起交付。

怎么判断有没有用？

1. 跟一线走一遍，记耗时和常犯的错。
2. 接客户的数据、权限、接口。试点前后拿同类任务比耗时、错误率、人工接手率。
3. 交付时让接手人用自己的权限跑通一次，再处理一次失败。e.g. 导出中断了，能找到原任务、确认有没有生成文件、决定要不要重试吗？

`spec/` 放业务规则和验收预期，`ai/` 补实现细节。[FDE 项目流程模板](FDE项目流程/README.md) · [FDE 注意事项](FDE注意事项/README.md)

AI 让代码写得快，上线也一样快吗？一项覆盖 50 多万 GitHub 开发者的观察性研究里，提交量的估计增幅远大于发版量。先看时间花在需求澄清、设计验证、审查还是维护。[《Writing Code vs. Shipping Code》，2026-09 修订](https://www.mertdemirer.com/Papers/Demirer_Writing_vs_shipping_code.pdf)

## 开发 Agent 产品

用 Agent 写软件，验的是改完的软件。做 Agent 产品，同一个问题每次走的路都可能不同。分支能事先写清楚，用工作流。要让模型根据中间结果决定下一步查什么、用哪个工具，再用 Agent。跨系统的 Agent 需要协作再看 A2A。[工作流与 Agent](https://www.anthropic.com/research/building-effective-agents) · [A2A 协议](https://a2a-protocol.org/latest/)

- **权限**　服务端校验参数、用户、操作和资源。换无权账号试，工具要拒绝，数据也不能变。
- **恢复**　进度能看，任务能取消、接管。LangGraph 恢复时会从调用 `interrupt()` 的节点开头重跑。e.g. 把退款放在审批通过之后，首次发起前保存退款单号和幂等键。超时先查原单，确需重试时，在接口约定的有效期内沿用原键和原参数。最后查笔数和金额。[LangGraph 的中断与恢复](https://docs.langchain.com/oss/python/langgraph/interrupts) · [Stripe 幂等请求](https://docs.stripe.com/api/idempotent_requests)
- **检索增强生成（RAG）** 先从有权限看的资料里找依据，再让模型据此回答。制度答错了，先看找没找到现行条款，再看条款能不能推出答案。用同一批错例比关键词、数据库、向量或混合检索。检索和读缓存都要查当前权限。[微软 RAG 评估](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators) · [文档级权限](https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview)
- **评测**　拿真实任务和错例，在隔离环境多跑几次。该完成、该拒绝、该转人工的都要测，最后查业务数据。工具记录脱敏，换模型或工具后复测。每成功一单花多少？失败重试和人工返工也算进去。[Anthropic 的 Agent 评估方法](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

做作品集，一个小项目演示正常流程和失败恢复各一次。附启动方法、脱敏记录和评测结果，面试就讲一个错例，改了哪、怎么知道改对了。

---

### AI辅助开发范式

>记一下我这两年的用法和看到的变化。

1. 2026 年前，主要用 Cursor Tab 补全。
2. 2026 年开始，让 Agent 写独立功能，报错直接贴回去。后来把前后端放进同一个工作区，一人公司或 FDE 还可以放进整个项目的资料。
3. 产品用 AI 出需求文档和静态交互稿，设计师少了。一句话都能出动态网站、游戏 demo。但文档越来越难读，跟交互稿还经常对不上。**写代码快了，澄清需求反而慢了。**
4. 有些公司开始试端到端 Agent，给需求、用 grill-me 追问、反馈 bug，一直跑到做完。

以后还需要专职研发吗？会只剩产品经理，还是产品经理 + FDE？
