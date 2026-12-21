# MCP笔记

## 目录
1. [定义](#定义)
1. [相关产物](#相关产物)
1. [生命周期](#生命周期)
1. [分层](#分层)
1. [角色](#角色)
1. [原语](#原语)
1. [JSON-RPC 示例](#json-rpc-示例)

    1. [2026-07-28 的 HTTP 调用怎样联调](#2026-07-28-的-http-调用怎样联调)
    1. [2025-11-25 的完整交互](#2025-11-25-的完整交互)
1. [模型何时调用 MCP 工具](#模型何时调用-mcp-工具)

---

### 定义

e.g. 我让IDE查一条工单。它怎么知道有哪些工具，查工单要传什么参数，结果又怎么拿回来？**MCP（Model Context Protocol，模型上下文协议）** 约定了这套交互，用JSON-RPC 2.0传消息。同一个服务端可以接入Claude Desktop、Cursor等宿主。

宿主决定什么时候调模型、开放哪些工具。服务端还得校验我有没有权限看这条工单。

>先分版本。`2026-07-28` 每次请求都带版本和能力，`2025-11-25` 先握手。下面保留两版报文，字段和方法别混用。[新版变更](https://modelcontextprotocol.io/specification/2026-07-28/changelog) · [旧版 schema](https://modelcontextprotocol.io/specification/2025-11-25/schema) · [旧版 schema.ts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/schema/2025-11-25/schema.ts)

### 相关产物

1. **[SDK](https://modelcontextprotocol.io/docs/sdk)**：各语言分仓实现，封装传输、生命周期与原语。
2. **[Inspector](https://github.com/modelcontextprotocol/inspector)**：可视化调试 MCP 服务器与消息流。
3. **[servers](https://github.com/modelcontextprotocol/servers)**：官方参考服务器集合。
4. **[registry](https://github.com/modelcontextprotocol/registry)**：社区驱动的服务器注册与发现。
5. **[llms.txt](https://modelcontextprotocol.io/llms.txt)**：文档索引，便于工具/模型按需拉取规范页面。

### 生命周期

**2026-07-28**：已知服务端支持新版时，客户端可直接发业务请求。每个请求都在 `params._meta` 中携带协议版本和客户端能力。[新版版本协商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)

用stdio连上一个不知道版本的服务端，兼容两版的客户端先发 `server/discover`。[stdio 兼容流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)

- 探测成功，选双方都支持的版本。
- 收到 `UnsupportedProtocolVersionError`，从返回的版本里选一个兼容的重试，没有交集就报错。
- 只有探测超时或错误无法识别为新版，才退回旧版 `initialize`。

**2025-11-25** 分为 **初始化**、**运行**、**关闭** 三阶段。[旧版生命周期](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)

1. **握手**。客户端先发 `initialize`，带上 `protocolVersion`。服务端返回能力、`serverInfo` 和版本（支持就原样返回，否则给另一个版本）。客户端不支持就断开，接受就必须发 `notifications/initialized`。
    - 等初始化响应时，客户端应只发ping。等就绪通知时，服务端应只发ping或日志通知。
2. **后续HTTP请求**必须带 `MCP-Protocol-Version`，值取协商结果。缺这个头且无从判断时，服务端应按 `2025-03-26` 处理。版本非法或不支持必须回 `400`。
3. **关闭**。
    - stdio先关子进程stdin，超时再发 `SIGTERM`，必要时才发 `SIGKILL`。服务端也能关闭stdout后退出。
    - HTTP若分配了会话ID，用完应带上它发DELETE。服务端可回 `405` 表示不支持。无论如何，退出时都要关闭剩余连接，包括SSE流。

### 分层

1. **数据层**：生命周期、能力声明，以及工具、资源、提示词等方法的请求与响应。

    例如，客户端用 `tools/list` 发现工具，再用 `tools/call` 指定工具名和实参。两版都保留这两个方法，但报文字段有变化，见下文示例。

2. **传输层**：

    承载 JSON-RPC。stdio 每行一条 UTF-8 消息，服务端 stdout 专供协议报文，普通日志可写 stderr。Streamable HTTP 可返回 JSON 或 SSE 事件流。

    1. 标准输入输出 (stdio) 机制
    2. 可流式 HTTP (Streamable HTTP) 机制

    下表按 [2025-11-25 传输规范](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)。

    | 评估维度        | stdio 传输机制                               | Streamable HTTP 传输机制                                 |
    |----------------|--------------------------------------------|---------------------------------------------------------|
    | 应用场景        | 本地工具集成、CLI 脚本、同物理机或容器内通信       | 远程 API 代理、云端微服务、多用户并发访问的数据源               |
    | 进程与生命周期   | 由客户端作为子进程启动，生命周期与客户端进程强绑定   | 独立运行的 Web 服务或守护进程，具备独立的生命周期               |
    | 并发与多路复用   | 一个客户端连接一个子进程，可用请求 ID 匹配多个在途请求 | 独立服务可处理多个客户端，每条客户端消息用独立 POST 发送 |
    | 会话状态追踪机制 | 通过该子进程与管道关联 | 服务端可选发放 `MCP-Session-Id`，该会话的后续请求必须携带。带此 ID 的请求若收到 `404`，客户端必须丢弃旧 ID，发送不带会话 ID 的 `initialize` 重建会话 |
    | 容错与重连能力   | 管道断裂后需重启子进程并重新初始化 | 服务端可选择支持 SSE 续传，此时客户端可用 `Last-Event-ID` 恢复原流 |
    | 安全模型与授权   | 子进程以启动账号的权限运行，文件和网络访问取决于实际隔离配置 | 服务端须检查 `Origin`，存在且非法时返回 `403`。受保护服务还需身份验证与授权 |

**2026-07-28 的HTTP变动**。去掉协议会话ID和SSE断点续传。跨调用状态可把服务端给的句柄当工具参数传。订阅用 `subscriptions/listen` 建立长POST响应流。[新版传输规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

>流断了，工单可能已经建好。先按业务操作ID查结果，再按工具的幂等约定决定是否重试。重发要换新的JSON-RPC请求ID。

### 角色

1. **宿主（Host）**。e.g. 我用的IDE。它管模型、工具和交互，决定哪些操作要我确认。
2. **客户端（Client）**。嵌在IDE里，通常每个服务端各连一个。把调用转成JSON-RPC请求，处理响应和通知。
3. **服务端（Server）**。提供文件、数据或操作能力，本地、远程都行。需要我补信息时，双方都支持就能用elicitation。

### 原语

下表按 **2025-11-25** 的能力提供方排列。方法列同时列出请求和通知，例如 `roots/list` 由 Server 请求，`notifications/roots/list_changed` 由 Client 通知。

| 能力提供方           | 核心能力类别            | JSON-RPC 典型方法与通知                                   | 功能定位与系统职责描述                                           |
|----------------------|----------------------|-------------------------------------------------------|--------------------------------------------------------------|
| Server 提供给 Client  | Tools (工具)          | tools/list, tools/call                                | 暴露可产生副作用的执行动作，供模型发现与调用。 |
|                      | Resources (资源)      | resources/list, resources/read                        | 暴露只读或可订阅的状态与配置，供拉取长上下文或 RAG。 |
|                      | Prompts (提示词)      | prompts/list, prompts/get                              | 暴露可复用模板与工作流预设，统一交互口径。 |
| Client 提供给 Server  | Sampling (采样)       | sampling/createMessage                                 | Server 经宿主调用模型，无需自持厂商 API 密钥。 |
|                      | Elicitation (请求用户输入) | elicitation/create, notifications/elicitation/complete | 表单可收集非敏感输入。密码、令牌等须经 URL 模式在站外处理，完成通知仅适用于 URL 模式。 |
|                      | Roots (根路径)        | roots/list, notifications/roots/list_changed           | Server 从 Client 获取工作范围（`file://` URI），实际文件访问边界由权限或沙盒执行。 |
| Server 提供给 Client  | 日志 (Logging)        | logging/setLevel, notifications/message                | Client 设日志级别，Server 向宿主推送运行信息。 |
| 基础实用工具 (双向)     | 长任务 (Tasks)        | tasks/get, tasks/result, tasks/cancel                  | 实验能力：双方按声明的支持范围查询状态、取回结果或取消任务。 |

**通知**有 `method`、没 `id`，接收方不能回JSON-RPC响应。旧版Streamable HTTP接受通知POST（如 `notifications/initialized`）后，仍须回HTTP `202 Accepted`，响应体为空。

>收到列表变更通知就能重新调 `*/list`。结果有 `nextCursor`，下次把它当 `cursor` 继续翻页。

**2026-07-28** 的 `tools/call`、`resources/read`、`prompts/get` 允许中途补信息。收到 `resultType: "input_required"` 时，下面两项至少有一项。下次请求换新ID。[多轮请求](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

- 有 `requestState` 就原样传回。
- 有 `inputRequests` 就在 `inputResponses` 逐项回答。

这一版也弃用了Roots、Sampling、Logging，Tasks移到官方扩展。[新版原语变更](https://modelcontextprotocol.io/specification/2026-07-28/changelog)

### JSON-RPC 示例

**2026-07-28** 可以直接列工具。下面是请求体，HTTP POST 还须设置 `Content-Type: application/json`、`Accept: application/json, text/event-stream`、`MCP-Protocol-Version: 2026-07-28` 和 `Mcp-Method: tools/list`。成功的列表响应含 `resultType: "complete"`、`tools`、`ttlMs` 与 `cacheScope`。[新版工具规范](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list",
  "params": {
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "example-client", "version": "1.0.0" }
    }
  }
}
```

#### 2026-07-28 的 HTTP 调用怎样联调

调用 `tools/call` 时，使用与 `tools/list` 相同的 HTTP 端点和传输头。将 `Mcp-Method` 设为 `tools/call`，`Mcp-Name` 设为正文 `params.name` 中的工具名。`params._meta` 仍要带上，实参按 `tools/list` 公布的 `inputSchema` 填到 `params.arguments`。[Streamable HTTP 请求头](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

e.g. 若工具的 `region` 参数标了 `"x-mcp-header": "Region"`，传入 `"region": "cn-east"` 时，请求头也要带 `Mcp-Param-Region: cn-east`。参数仍保留在请求体里。没有传这个参数，或值为 `null`，就不发对应的参数头。

>传「华东」呢？正文仍是 `"region": "华东"`，请求头写 `Mcp-Param-Region: =?base64?5Y2O5Lic?=`。`Mcp-Name` 或 `Mcp-Param-*` 的值包含非 ASCII 字符、控制字符、首尾空白，或本身就以 `=?base64?` 开头、以 `?=` 结尾时，先将 UTF-8 字节做 Base64 编码，再包上这对标记。

如果工具声明了 `outputSchema`，服务端返回的成功结果必须包含符合该 schema 的 `structuredContent`。保留序列化为文本的副本有助于兼容只读文本的客户端。JSON-RPC 的 `id` 用来匹配请求和响应。[工具结果与结构化输出](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

调不通就按顺序查。[传输与版本回退](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility) · [工具错误处理](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#error-handling)

1. **HTTP 400**。先看 JSON-RPC 错误码。`-32022` 是协议版本不支持。`-32020` 是请求头校验失败，逐一核对请求头里的版本、方法、工具名和正文。若 `Mcp-Param-*` 缺失或不匹配，重新调 `tools/list`，检查参数定义有没有变。
2. **方法名还是工具名错了？** `-32601` 表示找不到 RPC 方法，检查 `method`，e.g. `tools/call`。方法找得到，`params.name` 指向的工具却不存在，查这个服务端的 `tools/list`。
3. **工具跑了，业务成功了吗？** 先看顶层 `error`。有 `result` 再看 `resultType`，`input_required` 表示还要补信息。拿到 `complete` 后仍要看 `isError` 和业务结果。

#### 2025-11-25 的完整交互

这版先握手，再列工具、调工具。下面每个代码块是一条消息，实际发送时去掉 `jsonc` 里的注释。请求和响应靠相同的 `id` 配对。

**1. 客户端发 `initialize`。**

```jsonc
// 请求
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-11-25", // 协议版本协商
    "capabilities": { // 能力发现（客户端支持能力）
      "elicitation": {}
    },
    "clientInfo": { // 客户端身份
      "name": "example-client",
      "version": "1.0.0"
    }
  }
}
```

```jsonc
// 响应
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "protocolVersion": "2025-11-25",
    "capabilities": { // 能力发现（服务端支持能力）
      "tools": {
        "listChanged": true
      },
      "resources": {}
    },
    "serverInfo": { // 服务器身份（代码里`new McpServer({ name: "example-server", version: "1.0.0" })`设置）
      "name": "example-server", // 服务端实现的名称，工具调用使用 tools/list 返回的工具名
      "version": "1.0.0"
    }
  }
}
```

**2. 客户端接受协商版本，发 `notifications/initialized`。** 通知没有 `id`，不用等一条 JSON-RPC 响应。

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/initialized"
}
```

**3. 发 `tools/list`，查服务端提供了哪些工具。**

```jsonc
// 请求
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/list"
}
```

```jsonc
// 响应
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "tools": [
      {
        "name": "calculator_arithmetic",
        "title": "Calculator",
        "description": "Perform mathematical calculations",
        "inputSchema": {
          "type": "object",
          "properties": {
            "expression": {
              "type": "string",
              "description": "Mathematical expression to evaluate (e.g. '2 + 3 * 4', 'sin(30)', 'sqrt(16)')"
            }
          },
          "required": ["expression"]
        }
      },
      {
        "name": "weather_current", // 调用时用这个名字，在同一服务端内唯一
        "title": "Weather Information", // 用户可读的显示名称，客户端可向用户展示
        // 说明工具能做什么、何时使用，帮助模型选工具
        "description": "Get current weather information for any location worldwide",
        "inputSchema": { // 定义预期输入参数的 JSON 模式：类型校验、必需/可选参数说明
          "type": "object",
          "properties": { // 参数名、类型、描述等（如默认值、枚举）
            "location": {
              "type": "string",
              "description": "City name, address, or coordinates (latitude,longitude)"
            },
            "units": {
              "type": "string",
              "enum": ["metric", "imperial", "kelvin"],
              "description": "Temperature units to use in response",
              "default": "metric"
            }
          },
          "required": ["location"] // 必填参数
        }
      }
    ]
  }
}
```

**4. 发 `tools/call`，用上一步返回的工具名和参数定义查天气。**

```jsonc
// 请求
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "weather_current", // 服务器命名空间中工具的唯一标识符
    "arguments": { // 与工具 inputSchema 对应的实参
      "location": "San Francisco",
      "units": "imperial"
    }
  }
}
```

```jsonc
// 响应
{
  "jsonrpc": "2.0",
  "id": 3,
  "result": {
    "content": [ // 工具返回内容对象数组
      {
        "type": "text", // 内容类型
        "text": "Current weather in San Francisco: 68°F, partly cloudy with light winds from the west at 8 mph. Humidity: 65%"
      }
    ]
  }
}
```

工具执行失败（如天气 API 返回错误）可用 `result.isError: true` 和 `content` 说明原因。调用未知工具、请求结构错误等协议问题则返回 JSON-RPC 顶层 `error`。[旧版工具错误处理](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#error-handling)

`notifications/tools/list_changed`（收到后客户端通常会再发 `tools/list`）：

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/tools/list_changed"
}
```

### 模型何时调用 MCP 工具

宿主可以直接调工具，也可以让模型选。要让模型选对，工具的 `name` 和 `description` 得写清做什么、什么时候用、参数什么意思。[工具规范](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

>三个名字容易混。`mcpServers` 里的键可用作显示名或前缀，`serverInfo.name` 标识服务端实现。调 `tools/call` 时，`params.name` 填这个服务端在 `tools/list` 里公布的工具名。
