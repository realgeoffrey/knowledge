# HTTP相关

## 目录
1. [HTTP特点](#http特点)
1. [TCP/IP协议四层模型](#tcpip协议四层模型)
1. [TCP的三次握手、四次挥手](#tcp的三次握手四次挥手)
1. [输入URL后的HTTP流程-浏览器流程](#输入url后的http流程-浏览器流程)
1. [HTTP报文组成](#http报文组成)
1. [HTTP请求方法（HTTP request methods）](#http请求方法http-request-methods)
1. [HTTP状态码（HTTP status codes）](#http状态码http-status-codes)
1. [HTTP头（HTTP headers）](#http头http-headers)
1. [HTTP缓存](#http缓存)
1. [基于HTTP的功能追加的技术或协议](#基于http的功能追加的技术或协议)
1. [HTTPS相关](#https相关)

    1. [HTTPS](#https)
    1. [HTTP严格传输安全（HTTP strict transport security，HSTS）](#http严格传输安全http-strict-transport-securityhsts)
    1. [`Mixed Content`](#mixed-content)
1. [HTTP持久连接、WebSocket、服务器推送](#http持久连接websocket服务器推送)
1. [CORS（cross-origin resource sharing，跨域资源共享）](#corscross-origin-resource-sharing跨域资源共享)
1. [服务端验证用户状态](#服务端验证用户状态)

    1. [登录策略](#登录策略)
1. [HTTP协议迭代（HTTP/3、HTTP/2、HTTP/1）](#http协议迭代http3http2http1)
1. [其他网络概念](#其他网络概念)
1. [特殊的IP地址](#特殊的ip地址)

---
### HTTP特点
>HTTP（HyperText Transfer Protocol，超文本传输协议）是应用层协议。HTTP/1.x使用文本形式的起始行和头部，消息体可以是二进制数据。HTTP/2和HTTP/3使用二进制帧。`http`的默认端口为80，`https`为443。

1. 灵活可扩展

    1. 语义可扩展：可以按协议规则定义新的请求方法、状态码和字段。
    2. 传输形式的多样性：允许传输任意类型的数据对象（`Content-Type`设置类型）。
2. 可靠传输

    HTTP/1.x和HTTP/2通常使用TCP；HTTP/3使用基于UDP的QUIC可靠流。
3. client-server协议

    一次HTTP通信里，发请求的是客户端，回响应的是服务端。同一台机器换一次请求，角色也可能换。

    >C/S、B/S结构。
4. 无状态（[cookie](#服务端验证用户状态)弥补）

    通信过程不保存上下文信息，每次HTTP请求都是独立、无关的。
5. 连接复用（[持久连接](#http持久连接websocket服务器推送)）

    HTTP/1.0默认在一次响应后关闭连接，HTTP/1.1默认可在同一连接上连续处理多个请求。HTTP/2和HTTP/3还能在同一连接中并发处理多个流。

### TCP/IP协议四层模型
>TCP/IP协议族：利用IP进行通信时所必须用到的协议群的统称，是为使用互联网而开发制定的协议族。

1. 分层

    >- OSI模型 和 TCP/IP协议四层模型
    >
    >    OSI是一种理论下的模型，未被直接应用；TCP/IP已被广泛使用，成为网络互联事实上的标准。
    >
    >    ![OSI七层 与 TCP/IP四层 图](./images/0.png)

    ![TCP/IP通信传输流1图](./images/1.png)

    1. 应用层：HTTP、WebSocket、DNS、FTP（File Transfer Protocol，文件传输协议）

        决定了向用户提供应用服务时通信的活动。

        >TLS位于应用层和传输层中间；SSL 是历史名称，现代 HTTPS 使用 TLS。
    2. 传输层：TCP、UDP

        对上层应用层，提供处于网络连接中的两台计算机之间的数据传输。
    3. 网络层：IP

        数据包从我这台电脑到服务器，中间可能经过好几台路由器。网络层负责选路，把包往下一跳送。
    4. 数据链路层：

        具体怎么把数据送到下一跳？靠网卡（NIC）、驱动和网线、光纤等传输介质。
2. 发送端从应用层往下传递，接收端则往应用层上传递：

    1. 发送端在层与层之间传输数据时，每经过一层时会被添加该层所属的头部信息（封装，encapsulate）。
    2. 接收端在层与层传输数据时，每经过一层时会把对应的头部去除（解封装）。

    ![TCP/IP通信传输流2图](./images/2.png)
3. 与HTTP相关的协议

    1. 应用层：DNS（Domain Name System，域名系统）

        提供**域名**到**IP地址**之间的解析服务：通过域名查找IP地址、逆向通过IP地址反查域名。

        >多个域名可以解析到同一个IP。HTTP/1.1请求里的 `Host` 告诉服务器，我要访问其中哪个站点。
    2. 传输层：TCP（Transmission Control Protocol，传输控制协议）

        提供可靠的字节流服务（Byte Stream Service）：

        1. 字节流服务：为了方便传输，将大块数据分割成以报文段（segment）为单位的数据包进行管理。
        2. 可靠的：能够确认数据最终是否送达对方。序号、确认和重传用来保证有序交付；三次握手用于建立连接并同步初始序号。
    3. 网络层：IP（Internet Protocol，网际协议）

        把各种数据包经过中转传送给对方。使用ARP协议（Address Resolution Protocol）凭借MAC地址（Media Access Control Address）进行通信：

        1. IP地址指明了节点被分配到的地址，常变换。
        2. MAC地址是指网卡所属的固定地址，基本不会变化。

        - IPv4与IPv6的路由和寻址数量：

            1. IPv4

                `Math.pow(2, 32) === Math.pow(256, 4)`，如：`183.2.223.26`。
            2. IPv6

                `Math.pow(2, 128) === Math.pow(16, 32)`，如：`2001:0db8:86a3:08d3:1319:8a2e:0370:7344`。

                >在某些情况下，一个IPv6地址中间可能包含很长的一段`0`，可以把连续的一段`0`压缩为`::`。但为保证地址解析的唯一性，地址中`::`只能出现一次。
                >
                >e.g.
                >
                >```text
                >FF01:0:0:0:0:0:0:1101 → FF01::1101
                >0:0:0:0:0:0:0:1       → ::1
                >0:0:0:0:0:0:0:0       → ::
                >```

### TCP的三次握手、四次挥手
![TCP三次握手和四次挥手图](./images/3.png)

><details>
><summary>TCP协议头部的部分字段</summary>
>
>1. `sequence number`（`seq`）
>
>    资源的数据序列。
>2. `acknowledgement number`（`ack`）
>
>    发送此ACK的一方期望收到的下一个字节序号。每个数据字节各占一个序号，SYN和FIN也各占一个。
>3. `ACK`
>
>    `1`：应答域（acknowledgement number）有效；`0`：应答域无效。
>4. `SYN`
>
>    用来建立连接。`SYN=1,ACK=0`：请求连接；`SYN=1,ACK=1`：响应连接。
>5. `FIN`
>
>    自己数据已经传输完成，断开自己的连接。
></details>

1. 建立连接的三次握手

    1. 客户端发送`SYN=1,seq=客户端序号`的连接请求。
    2. 服务端接收请求，发送`SYN=1,seq=服务端序号,ACK=1,ack=客户端序号+1`的响应消息。
    3. 客户端接收消息，发送`ACK=1,ack=服务端序号+1`的确认消息。
2. 断开连接的四次挥手

    1. 主机A发送`FIN=1,seq=主机A序号`的断开信息。
    2. 主机B接收消息，发送`ACK=1,ack=主机A序号+1`的响应消息。
    3. 主机B发送`FIN=1,seq=主机B序号`的断开信息。
    4. 主机A接收消息，发送`ACK=1,ack=主机B序号+1`的响应消息。

><details>
><summary>设计原因</summary>
>
>1. **第三次握手能省吗？** 假设上一次连接早就断了，一个迟到的SYN才到服务端。服务端回SYN+ACK，客户端没打算再连，就不会回确认这次连接的ACK。收不到第三次握手，服务端就不会把它当成已建立的连接。
>2. **为什么断开常要四次？** TCP是全双工的。A发FIN，只代表A发完了。B先回ACK，手头的数据还能接着发。等B也发完了，再发FIN，A回ACK。若B也正好发完，ACK和FIN可以一起发。
></details>

### 输入URL后的HTTP流程-浏览器流程
1. 获取域名的IP地址

    DNS解析：浏览器自身DNS缓存 -> 操作系统DNS缓存 -> 本地hosts文件 -> 路由器DNS缓存 -> 宽带运营商。
2. 建立或复用连接

    HTTP/1.x、HTTP/2新建TCP连接时进行三次握手；HTTP/3使用QUIC握手。

    >关闭TCP链接要「四次挥手」。

    - HTTPS还需要TLS握手；QUIC在建立连接时集成TLS 1.3握手。
3. 浏览器发送HTTP请求，服务器响应

    服务器端接受请求，根据路径参数、经过后端处理之后，把结果的数据返回浏览器。

- [HTTP缓存](#http缓存)
- [页面解析渲染步骤](../前端内容/README.md#页面解析渲染步骤) -> [每一帧渲染流程](../HTML+CSS学习笔记/README.md#渲染性能rendering-performance)

### HTTP报文组成
以下是HTTP/1.x的文本报文格式。

1. request：

    ```text
    <method><空格><request-URI><空格><version><回车换行>    // 请求行
    <headers><回车换行>                                   // 请求头（可多行）
    <回车换行>                                            // 空行（CR+LF）
    <entity-body>                                       // 请求消息主体
    ```
2. response：

    ```text
    <version><空格><status code><空格><reason phrase><回车换行> // 状态行
    <headers><回车换行>                                       // 响应头（可多行）
    <回车换行>                                                // 空行（CR+LF）
    <entity-body>                                           // 响应消息主体
    ```

><details>
><summary>e.g.</summary>
>
>1. request
>
>    ```http
>    POST /home/ HTTP/1.1
>    Accept: */*
>    User-Agent: Mozilla/4.0 (compatible; MSIE 7.0; Windows NT 5.1; .NET CLR 2.0.50727)
>    Host: a.com
>    Content-Length: 11
>    Pragma: no-cache
>
>    {"info":""}
>    ```
>2. response
>
>    ```http
>    HTTP/1.1 200 OK
>    Server: nginx/1.9.15
>    Date: Tue, 27 Feb 2018 08:40:25 GMT
>    Content-Type: application/json;charset=UTF-8
>    Content-Length: 33
>    Cache-Control: max-age=0
>    Proxy-Connection: Close
>
>    {"errno":0,"errmsg":"","data":{}}
>    ```
></details>

>e.g. 后台存了 `{a:'x'}`，接口约定「没传的字段不改」。`JSON.stringify` 会把 `{a:undefined}` 转成 `{}`，所以a还是 `'x'`。想改成空字符串就传 `{a:''}`。传 `null` 也会保留这个字段，怎么处理看接口约定。

### HTTP请求方法（HTTP request methods）
>来自：[MDN：HTTP 请求方法](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Methods)。

1. GET：通常用来获取资源

    向指定的资源发出「显示」请求。使用GET方法应该只用在读取数据，而不应当被用于产生「副作用」的操作中。

><details>
><summary>GET与POST区别</summary>
>
>1. 幂等性、副作用
>
>    1. GET，语义上安全且幂等，服务器仍可记录访问日志等
>    2. POST，语义上不保证安全或幂等
>2. 浏览器
>
>    1. GET
>
>        1. URL可以被收藏，在导航栏会被保留成历史记录
>        2. 可以被HTTP缓存
>        3. 绝大部分HTML标签、CSS属性、等的地址只能是GET请求
>        4. 表单数据编码在查询字符串中
>    2. POST
>
>        1. 可以收藏URL，但书签不能保存并重放POST请求体
>        2. 响应满足特定条件时可缓存，见下文HTTP缓存
>        3. 常见方式是`<form method="post">`（`<button formmethod="">`或`<input formmethod="">`可以覆盖）或JS能发起POST请求
>        4. 通常直接发送请求体。`100 Continue`用于带`Expect: 100-continue`的协商，与POST方法没有固定对应关系
>3. 安全性
>
>    1. GET，参数在URL上暴露
>    2. POST，参数一般不在URL上暴露，而在请求消息主体中
>4. 编码类型（`enctype`）
>
>    1. GET，`application/x-www-form-urlencoded`。非ASCII字符可以经过编码后提交。
>    2. POST，表单支持`application/x-www-form-urlencoded`、`multipart/form-data`和`text/plain`，上传文件一般使用`multipart/form-data`。
>5. 语义
></details>

2. POST：提交数据

    向指定资源提交数据，请求服务器进行处理（如：提交表单或上传文件）。数据被包含在请求本文中。这个请求可能会创建新的资源或修改现有资源，或二者皆有。
3. PUT：修改数据

    向指定资源位置上传最新内容（文件）。
4. DELETE：删除资源（几乎用不到）

    请求删除指定资源位置的内容。
5. HEAD：获取资源的元信息

    与GET方法一样，都是向服务器发出指定资源的请求。只不过服务器将不传回资源的本文部分。在不必传输全部内容的情况下，获取关于该资源的信息（HTTP响应头）。
6. OPTIONS：列出可对资源实行的请求方法，用来跨域请求

    使服务器传回该资源所支持的所有HTTP请求方法。用「*」来替代资源名称，测试服务器功能是否正常运作。
7. TRACE：追踪请求-响应的传输路径

    回显服务器收到的请求，主要用于测试或诊断。
8. CONNECT：建立连接隧道，用于代理服务器

    HTTP/1.1协议中预留给能够将连接改为管道方式的代理服务器。通常用于SSL加密服务器的链接（经由非加密的HTTP代理服务器）。
9. PATCH：修改局部数据

    用于将局部修改应用到资源。
10. ~~LINK~~

    （已废弃）
11. ~~UNLINK~~

    （已废弃）

- 语义区别

    >1. 副作用
    >
    >     「安全」指客户端请求的是只读操作。服务端仍可记录日志等附带效果。
    >2. 幂等性（idempotence）
    >
    >     连续多次发送相同请求，其预期服务端效果与发送一次相同；响应可以不同。

    | 请求类型 | 幂等 | 语义上安全 | 请求消息主体 |
    | :--- | :--- | :--- | :--- |
    | GET | 幂等 | 是 | 一般不携带 |
    | POST | 不保证 | 否 | 可携带 |
    | PUT | 幂等 | 否 | 携带 |
    | DELETE | 幂等 | 否 | 一般不携带 |

### HTTP状态码（HTTP status codes）
>来自：[维基百科：HTTP状态码](https://zh.wikipedia.org/wiki/HTTP状态码)、[MDN：HTTP 响应代码](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Status)。

先看第一位。`1xx` 还在处理，`2xx` 成功，`3xx` 看跳转或缓存，`4xx` 先看请求，`5xx` 先看服务端。

- **提交订单后跳转，订单会不会再提交一次？** 浏览器会按 `Location` 再发请求。让它GET结果页用 `303`。若要原样保留POST和请求体，临时跳转用 `307`，永久跳转用 `308`。`302`、`301` 都可能把POST改成GET。
- **刷新页面，为什么没重新下载文件？** 先看是否直接用了本地缓存。若发了条件请求，服务端确认内容没变会回 `304`，浏览器复用缓存。
- **没登录还是没权限？** 登录过期了，`401`。登录了，普通用户想进管理后台，`403`。
- **网关报错，后端回了没？** 收到了无效响应，`502`。一直等不到响应，`504`。

>重定向时，请求头可能变化，cookie按新地址的域、路径和SameSite等规则重新匹配。[RFC 9110 §15.4.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.3)、[Chrome在302重定向时对原请求产生2次请求](http://www.cnblogs.com/lyzg/p/6237841.html)。

<details>
<summary>按状态码查含义</summary>

| 状态码 | 怎么理解 |
| --- | --- |
| 100 Continue | 目前没问题，继续发请求体，等最终响应。 |
| 101 Switching Protocols | 按 `Upgrade` 切换协议。e.g. HTTP/1.1升级到WebSocket。 |
| 102 Processing | 还在处理（WebDAV）。 |
| 200 OK | 请求成功。 |
| 201 Created | 已创建资源。新资源的地址看 `Location`。 |
| 202 Accepted | 已受理。e.g. 提交了导出任务，文件还不一定生成了。 |
| 203 Non-Authoritative Information | 代理改过源站返回的内容。 |
| 204 No Content | 处理成功，没有响应体。e.g. 删除成功，不用回传数据。 |
| 205 Reset Content | 处理成功，重置当前视图。e.g. 清空表单，方便再填一次。 |
| 206 Partial Content | 只返回请求的那段数据。e.g. 视频拖到一半，按 `Range` 取后面一段。 |
| 207 Multi-Status | 一次操作涉及多个资源，逐项看结果（WebDAV）。 |
| 208 Already Reported | 该资源前面已经列过，不再重复（WebDAV）。 |
| 226 IM Used | 按客户端指定的方式处理过资源。e.g. 增量更新。 |
| 300 Multiple Choices | 同一资源有多个版本可选。 |
| 301 Moved Permanently | 永久重定向，POST可能改成GET。 |
| 302 Found（Moved Temporarily） | 临时重定向，POST可能改成GET。 |
| 303 See Other | 去另一个地址取结果。e.g. 提交表单后GET结果页。 |
| 304 Not Modified | 协商缓存命中，沿用本地缓存，响应不带正文。 |
| 305 Use Proxy | 要求走指定代理，已废弃。 |
| 306 Switch Proxy | 已停用，编码保留。 |
| 307 Temporary Redirect | 临时重定向，保留请求方法和请求体。 |
| 308 Permanent Redirect | 永久重定向，保留请求方法和请求体。 |
| 400 Bad Request | 请求有问题。e.g. JSON少个括号。 |
| 401 Unauthorized | 缺少有效的认证凭证。e.g. 登录过期。 |
| 402 Payment Required | 为支付场景预留。 |
| 403 Forbidden | 服务端理解请求，但拒绝执行。e.g. 普通用户访问管理员接口。 |
| 404 Not Found | 找不到资源，或服务端不愿透露资源是否存在。 |
| 405 Method Not Allowed | 该资源不支持这个请求方法。看 `Allow` 允许哪些方法。 |
| 406 Not Acceptable | 找不到客户端能接受的响应格式。e.g. 只接受JSON，服务端只有XML且不愿忽略限制。 |
| 407 Proxy Authentication Required | 需要先通过代理认证。 |
| 408 Request Timeout | 服务端等太久，没收全请求。 |
| 409 Conflict | 请求和当前状态冲突。e.g. 注册的用户名已存在。 |
| 410 Gone | 资源已移除，预计不会恢复。 |
| 411 Length Required | 请求缺 `Content-Length`。 |
| 412 Precondition Failed | 请求带的前提条件没满足。e.g. `If-Match` 指定的版本已过期。 |
| 413 Request Entity Too Large | 请求体太大。e.g. 上传文件超限。 |
| 414 Request-URI Too Long | URI太长。e.g. URL上拼了大量查询参数。 |
| 415 Unsupported Media Type | 请求内容的格式或编码不支持。e.g. 接口收JSON，传了表单。 |
| 416 Requested Range Not Satisfiable | 请求的范围无法满足。e.g. 起点已超过文件末尾。 |
| 417 Expectation Failed | 满足不了 `Expect` 里的要求。 |
| 418 I'm a teapot | 「我是茶壶」。愚人节玩笑，现保留不用。 |
| [421 Misdirected Request](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.20) | 请求发到了不能处理这个目标的服务器。可换连接重试。 |
| 422 Unprocessable Entity | 格式看得懂，内容处理不了。e.g. 结束时间早于开始时间。 |
| 423 Locked | 资源被锁定（WebDAV）。 |
| 424 Failed Dependency | 依赖的操作失败了（WebDAV）。 |
| [425 Too Early](https://www.rfc-editor.org/rfc/rfc8470.html#section-5.2) | 服务端拒绝提前发送的数据。等握手完成后再发。 |
| 426 Upgrade Required | 需要先升级协议。看 `Upgrade`。 |
| 428 Precondition Required | 要求带上前提条件。e.g. 更新时必须带 `If-Match`，避免覆盖别人的改动。 |
| 429 Too Many Requests | 请求太频繁。若有 `Retry-After`，按提示等一等。 |
| 431 Request Header Fields Too Large | 请求头太大。e.g. cookie太长。 |
| 449 Retry With | 补齐信息再试（微软扩展）。 |
| 451 Unavailable For Legal Reasons | 受法律限制，无法访问。 |
| 500 Internal Server Error | 服务端处理请求时出错。 |
| 501 Not Implemented | 服务端没实现所需功能。e.g. 根本不认识这个方法。 |
| 502 Bad Gateway | 网关收到了无效的上游响应。 |
| 503 Service Unavailable | 服务暂时不可用。e.g. 过载、维护。 |
| 504 Gateway Timeout | 网关等上游响应超时。 |
| 505 HTTP Version Not Supported | 服务端不支持请求使用的HTTP主版本。 |
| 506 Variant Also Negotiates | 选出来的版本又要走内容协商，配置有问题。 |
| 507 Insufficient Storage | 存储空间不足（WebDAV）。 |
| 508 Loop Detected | 处理请求时发现循环依赖（WebDAV）。 |
| 509 Bandwidth Limit Exceeded | 带宽用量超限（非标准）。 |
| 510 Not Extended | 需要进一步扩展请求（历史扩展）。 |
| 511 Network Authentication Required | 先通过网络认证。e.g. 连上公共Wi-Fi后要登录。 |

</details>

### HTTP头（HTTP headers）
1. 作用：

    补充说明这次请求或响应。e.g. 传的是什么格式、能不能缓存。
2. 结构：

    HTTP/1.1中，一行写一个 `字段名: 值`，以CRLF结尾。字段名不区分大小写，值的分隔方式看具体字段。自定义头也不用特意加 `X-` 前缀。
3. 类型

    >具体内容：[MDN：HTTP 消息头](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Headers)、[rfc4229](https://tools.ietf.org/html/rfc4229)。

    1. 通用头部字段（general）

        >同时适用于请求和响应，但与最终消息主体中传输的数据无关的消息头。

        | 通用头部字段名 | 说明 |
        | :--- | :--- |
        | [Cache-Control](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Reference/Headers/Cache-Control) | 控制缓存的行为<br>`no-store`：最严格，不允许任何缓存<br>`no-cache`：使用缓存前必须服务端验证（协商缓存）<br>`private`：禁止CDN、代理缓存<br>`public`：静态资源常用<br>`s-maxage`：仅用于共享缓存<br>`must-revalidate`若缓存过期则必须重新验证<br>`immutable`：有效期内不必重新验证 |
        | Pragma | 仅有`Pragma: no-cache`一个值，与`Cache-Control: no-cache`效果一致，强制要求缓存服务器在返回缓存的版本之前将请求提交到源头服务器进行验证 |
        | Connection | 逐跳头部（控制不再转发给代理的头部）、持久连接的管理 |
        | Date | 创建报文的日期时间 |
        | Trailer | 报文末端的头部一览 |
        | Transfer-Encoding | 指定报文主体的传输编码方式 |
        | Upgrade | 升级为其他协议 |
        | Via | 代理服务器的相关信息。若这个请求经过了多个代理层，则Via头部就会有多个网关信息 |
        | Warning | 附加的警告信息 |
    2. 实体头部字段（entity）

        >同时适用于请求和响应，包含有关实体主体的更多信息。

        | 实体头部字段名 | 说明 |
        | :--- | :--- |
        | Allow | 资源可支持的HTTP请求方法 |
        | Content-Encoding | 实体主体适用的编码方式（如：gzip） |
        | Content-Language | 实体主体的语言（自然语言） |
        | Content-Length | 实体主体的大小（字节） |
        | Content-Location | 替代对应资源的URI |
        | Content-MD5 | 实体主体的报文摘要 |
        | Content-Range | 实体主体的位置范围，表示传输的Body数据在整体资源块中的字节范围 |
        | Content-Type | 实体主体的媒体类型（Multipurpose Internet Mail Extensions，MIME types）和编码格式。无论是前端还是后端发起，`Content-Type`必须要与传输的数据类型一一对应，否则解析失败 |
        | Expires | 实体主体过期的日期时间 |
        | Last-Modified | 资源的最后修改日期时间 |

        >Nginx请求体大小限制：
        >
        >1. 客户端 → 网关 → 某台Nginx → 应用，哪一层限制最小就看哪一层。一台Nginx限1MB，另一台限10MB，上传同一个2MB文件就可能偶发 `413`。
        >2. `client_max_body_size`限制客户端请求体大小，可配置于`http`、`server`或`location`，内层覆盖外层；默认为`1m`，`0`表示关闭检查，超过限制返回`413 Payload Too Large`。`client_body_buffer_size`只控制内存缓冲与临时文件，不是请求体上限。
        >3. 存在`Content-Length`时，直接按字节比较`Content-Length <= client_max_body_size`，不用加上请求行、请求头或TCP/TLS开销；使用分块传输，或HTTP/2、HTTP/3请求未提供`Content-Length`时，Nginx会按实际读取的请求体累计检查。
        >4. `multipart/form-data`的`Content-Length`还包含表单字段、分隔符和部件头，因此可上传文件会略小于限制值；文件转为Base64后通常增大约`1/3`。排查时应使用`nginx -T`确认目标URI命中的配置，并比对所有集群节点。
    3. 请求头部字段（request）

        >包含更多有关要获取的资源或客户端本身信息的消息头。

        | 请求头部字段名 | 说明 |
        | :--- | :--- |
        | Origin | 请求源 |
        | Accept | 用户代理可处理的媒体类型，表示客户端期望服务器返回的媒体格式 |
        | Accept-Charset | 优先的字符集，表示客户端期望服务器返回的内容的编码格式 |
        | Accept-Encoding | 优先的内容编码，表示客户端期望服务器返回的编码 |
        | Accept-Language | 优先的语言（自然语言），表示客户端期望服务器返回的语言 |
        | TE | 优先的传输编码 |
        | Authorization | 服务器要求客户端的认证信息（令牌），对响应头WWW-Authenticate的应答 |
        | Proxy-Authorization | 代理服务器要求客户端的认证信息（令牌） |
        | Expect | 用于请求发送之前向服务器询问许可 |
        | From | 用户的电子邮箱地址 |
        | Host | 请求资源的主机名（必须添加）。一般无法修改，由请求URL确定 |
        | If-Match | 比较实体标记（ETag），相同则服务器接受请求 |
        | If-None-Match | 比较实体标记（ETag），不同则服务器接受请求 |
        | If-Modified-Since | 比较资源的更新时间（Last-Modified），之后时间有更新则服务器接受请求 |
        | If-Unmodified-Since | 比较资源的更新时间（Last-Modified），之后时间没有更新则服务器接受请求 |
        | If-Range | 比较ETag或Last-Modified，相同则作为范围请求处理；反之，则返回全体资源 |
        | Range | 实体的字节范围请求。断点续传，它表示客户端请求资源的一部分时指定的请求字节范围 |
        | Max-Forwards | 最大传输逐跳数 |
        | Referer | 发起请求的页面的上一个页面的URL |
        | User-Agent | HTTP客户端程序的信息 |
        | Cookie | 客户端存在的cookie（一次发送所有相关cookie） |

        >形如`If-xxx`这种样式的请求头部字段，都可称为条件请求。服务器接收到附带条件的请求后，只有判断指定条件为真时，才会执行请求。
    4. 响应头部字段（response）

        >包含有关响应的补充信息，如其位置或服务器本身（名称和版本等）的消息头。

        | 响应头部字段名 | 说明 |
        | :--- | :--- |
        | Accept-Ranges | 是否接受字节范围请求 |
        | Age | 推算资源创建经过时间（秒） |
        | ETag | 资源的匹配信息 |
        | Location | 令客户端重定向至指定URI。302跳转时，Location为目标URL |
        | WWW-Authenticate | 服务器对客户端的认证信息。401 Unauthorized错误码返回时必须携带 |
        | Proxy-Authenticate | 代理服务器对客户端的认证信息 |
        | Retry-After | 服务器升级时，客户端的请求会直接给予503(Service Unavailable)错误，通过在响应头里面加入Retry-After字段告知客户端何时服务可以恢复正常访问 |
        | Server | HTTP服务器的安装信息 |
        | Vary | 代理服务器缓存的管理信息 |
        | Set-Cookie | 服务端设置客户端cookie（一次可发送多个cookie） |
        | Content-Security-Policy | 控制用户代理在一个页面上可以加载使用的资源 |
4. 缓存、代理是否转发

    1. 逐跳（hop-by-hop）

        只对单次转发有效，会因通过缓存或代理而不再转发。需提供`Connection`头部字段。

        `Connection`、`Keep-Alive`、`Proxy-Authenticate`、`Proxy-Authorization`、`Trailer`、`TE`、`Transfer-Encoding`、`Upgrade`
    2. 端到端（end-to-end）

        会转发给请求、响应对应的最终接收目标，且必须保存在由缓存生成的响应中。

        除了上面8个。

### HTTP缓存
>参考：[浏览器缓存知识小结及应用](http://www.cnblogs.com/lyzg/p/5125934.html)。

常见HTTP缓存主要存储GET响应。POST响应只有同时给出明确的新鲜期、且`Content-Location`等于请求目标URI时才可缓存，以供后续GET或HEAD使用。见[RFC 9110 §9.3.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.3)。

1. 强缓存（本地缓存，Freshness）

    浏览器加载资源时，先根据这个资源之前响应头的`Expires`、`Cache-Control`判断它是否命中强缓存（判断是否到了过期时间）。

    1. 命中状态码：

        `200 OK (from 某某 cache)`

        >Chrome的DevTools的Network会显示该资源的Request Headers：`Provisional headers are shown.`
    2. 利用之前HTTP response header返回的`Expires`和`Cache-Control`

        >响应含`Cache-Control: max-age`时忽略`Expires`；共享缓存优先使用`s-maxage`。

        1. `Expires`：

            绝对时间。HTTP/1.0提出。

            1. 浏览器第一次跟服务器请求一个资源，服务器在返回这个资源的同时，会返回一系列响应头；

                Expires响应头表示资源过期的绝对时间。
            2. 浏览器在接收到这个资源后，会把这个资源连同所有响应头一起缓存下来；
            3. 浏览器再请求这个资源时，先从缓存中寻找。找到这个资源后，拿出它的Expires跟当前的请求时间进行对比：

                1. 若请求时间在Expires之前，命中缓存，返回`200 OK (from 某某 cache)`，从本地缓存中读取资源，不会发请求到服务器。
                2. 若没有命中缓存，发请求到服务器，根据响应头更新这个资源的Expires。
            >缺陷：受限于系统时间，若更改则会缓存失效；浏览器与服务端两端的实际时间不一致，可能会造成缓存混乱。
        2. `Cache-Control`：

            可用`max-age`指定新鲜期，单位为秒。HTTP/1.1提出。

            1. 浏览器第一次跟服务器请求一个资源，服务器在返回这个资源的同时，会返回一系列响应头；

                例如`Cache-Control: max-age=60`表示响应的新鲜期为60秒；共享缓存转发的`Age`也要计入响应年龄。
            2. 浏览器在接收到这个资源后，会把这个资源连同所有响应头一起缓存下来；
            3. 浏览器再请求这个资源时，先从缓存中寻找。找到这个资源后，比较响应当前年龄与`max-age`设定的新鲜期：

                >若请求头设置`cache-control: max-age=0`，则忽略强缓存（本地缓存），直接进行协商缓存。

                1. 若请求时间在过期时间之前，命中缓存，返回`200 OK (from 某某 cache)`，从本地缓存中读取资源，不会发请求到服务器。
                2. 若没有命中缓存，发请求到服务器，根据响应头更新这个资源的Cache-Control。

    >建议：资源[配置超长时间的强缓存；采用文件内容哈希（如：MD5/SHA 系列摘要）作为缓存更新依据](https://github.com/fouber/blog/issues/6)，`.html`设置不缓存或协商缓存或超短时间强缓存。

    - 启发式缓存（Heuristic Freshness）

        >只有在服务端没有返回明确的缓存策略时才会激活浏览器的启发式缓存策略。

        若一个资源响应头未设置 ~~`Expires`~~、~~`Cache-Control`~~，但响应头有设置`Last-Modified`信息，则缓存可估算新鲜期；一种常见的启发式取值为`(响应头的Date - 响应头的Last-Modified) * 0.1`。
2. 协商缓存（Validation）

    若没有命中强缓存，浏览器发送一个请求到服务器，服务端根据这个资源的`If-Modified-Since`（`Last-Modified`）、`If-None-Match`（`ETag`）判断它是否命中协商缓存（判断缓存资源和服务端资源是否一致）。

    1. 命中状态码：

        `304 Not Modified`
    2. 利用之前HTTP response header返回的`Last-Modified`、`ETag`作为HTTP request head发起的`If-Modified-Since`、`If-None-Match`

        >请求包含`If-None-Match`时，服务器必须忽略`If-Modified-Since`，不能在ETag匹配后继续用修改时间否定缓存命中。见[RFC 9110 §13.1.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.3)。

        1. `Last-Modified`与`If-Modified-Since`：

            绝对时间。服务器时间。秒级。

            1. 浏览器第一次跟服务器请求一个资源，服务器在返回这个资源的同时，会返回一系列响应头；

                Last-Modified响应头表示这个资源在服务器上的最后修改时间。
            2. 浏览器在接收到这个资源后，会把这个资源连同所有响应头一起缓存下来；
            3. 浏览器再请求这个资源时，带上If-Modified-Since请求头（Last-Modified的值）；
            4. 服务器收到资源请求时，拿If-Modified-Since和资源在服务器上最后修改时间进行对比：

                1. 若没有变化，命中缓存，返回`304 Not Modified`，但不返回资源内容。浏览器从本地缓存中读取资源。
                2. 若没有命中缓存，则返回资源内容，根据响应头更新这个资源的Last-Modified。

            >分布式部署，多台机器的Last-Modified必须保持一致。
        2. `ETag`与`If-None-Match`：

            1. 浏览器第一次跟服务器请求一个资源，服务器在返回这个资源的同时，会返回一系列响应头；

                `ETag`可以理解为服务端给这份内容打的标记。强`ETag`（如`"v1"`）要求内容的字节一变，标记就得变。弱`ETag`（如`W/"v1"`）允许服务端把语义相同的内容当成同一版。

                >e.g. 同一份JSON，只改了缩进，强`ETag`要变，弱`ETag`可以不变。
            2. 浏览器在接收到这个资源后，会把这个资源连同所有响应头一起缓存下来；
            3. 浏览器再请求这个资源时，带上If-None-Match请求头（ETag的值）；
            4. 服务器收到资源请求时，拿If-None-Match和资源在服务器上生成新的ETag进行对比：

                1. 若匹配，GET/HEAD请求的缓存校验命中，返回`304 Not Modified`，但不返回资源内容。浏览器从本地缓存中读取资源；此时忽略`If-Modified-Since`。
                2. 若没有命中缓存，则返回资源内容，根据响应头更新这个资源的ETag。

    - 用`Last-Modified`还是`ETag`？

        1. `Last-Modified`精确到秒。1秒内改了2次文件，时间可能一样。反过来，只改了文件的修改时间，内容没变，也会重新下载。
        2. 若用文件内容的哈希值做`ETag`，就能区分以上2种情况。算哈希也有开销，静态文件可以在构建时算好。

            >多台机器部署同一个文件，若A、B机器各自生成的`ETag`不同，请求从A切到B就可能拿到`200`，白下了一遍。先看下同一份内容（相同编码）在各台机器上生成的标记是否一致。

        2个响应头可以同时返回。浏览器下次校验时若2个条件都带上了，优先用`If-None-Match`，忽略`If-Modified-Since`。

- 强缓存与协商缓存的联系：

    1. 相同：

        1. 若命中，则都是从客户端缓存中加载资源，而不是从服务器加载资源数据。
        2. 能否复用已存响应，还取决于请求方法、缓存指令及`Vary`等匹配条件。
    2. 区别：

        1. 强缓存不发请求到服务器，协商缓存会发请求到服务器。
        2. 用户行为影响缓存使用情况

            | 用户操作 | 强缓存 | 协商缓存 |
            | :--- | :---: | :---: |
            | 地址栏回车 | 有效 | 有效 |
            | 页面链接跳转 | 有效 | 有效 |
            | 新开窗口 | 有效 | 有效 |
            | 前进、后退 | 有效 | 有效 |
            | 刷新 | **无效❌** | 有效 |
            | 强制刷新 | **无效❌** | **无效❌** |

- webpack的分包机制，考虑代码更新频率和缓存的问题

### 基于HTTP的功能追加的技术或协议
1. AJAX

    异步加载，局部更新。
2. Comet

    延迟响应。
3. WebSocket

    1. 服务器可以主动推送。
    2. 持久连接。
4. HTTPS
5. SPDY或HTTP/2
6. WebDAV

---
## HTTPS相关

### HTTPS
1. HTTP不足

    1. 通信使用明文（不加密），内容可能会被窃听。
    2. 不验证通信方的身份，可能遭遇伪装。
    3. 无法证明报文的完整性，可能已遭篡改。

        >中间人攻击（Man-In-The-Middle attack，MITM）。
2. HTTPS（HTTP Secure） = HTTP + 通信加密 + 证书认证 + 完整性保护

    >HTTPS并非是应用层的一种新协议。只是HTTP通信接口部分由 TLS（历史上常笼统称 SSL）承载，在应用层和传输层中间添加加密、认证和完整性保护。

    1. 加密

        1. 对称密钥加密（Common key crypto system，共享密钥加密）

            加密和解密使用同一个密钥。通信双方需要安全地共享密钥，或通过密钥协商派生密钥，不必直接传输密钥本身。
        2. 非对称加密（Public-key cryptography，公开密钥加密）：

            >处理速度较慢、安全性很高。

            发送密文的一方使用对方的公开密钥进行加密，对方收到被加密信息后再使用自己的私有密钥进行解密。

            ><details>
            ><summary>设计逻辑</summary>
            >
            >e.g. 给对方发密文，用对方的公钥加密，对方用自己的私钥解密。公钥可以公开，私钥只留给自己。签名时，发送方用自己的私钥签，接收方用发送方的公钥验。
            ></details>

        - HTTPS中的密钥建立（以[TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html#section-2)为例）

            1. 客户端与服务器通过握手协商TLS版本、密码套件和密钥交换参数。
            2. 常见的证书认证中，双方用 `(EC)DHE` 交换临时公钥，各自算出共享秘密。服务器用证书对应的私钥签名，客户端验证证书和签名，确认服务器身份。
            3. 双方结合共享秘密与握手上下文派生对称流量密钥，不会直接发送会话密钥。
            4. 后续通信使用对称密钥保护。TLS 1.3也支持PSK（预共享密钥）握手；历史静态RSA密钥传输已从TLS 1.3移除，不能把“公钥加密会话密钥”当作通用HTTPS流程。
    2. 认证：公开密钥的证书。

        由发布机构CA保证。
    3. 完整：附加MAC（Message Authentication Code）报文摘要判断是否遭到篡改。

- 为什么不一直使用HTTPS

    1. TLS 会增加握手、加解密和证书校验成本；现代硬件和协议优化后开销已大幅降低，但高并发场景仍需容量规划。
    2. 证书可免费获取（如 Let's Encrypt），但仍有申请、续期、部署、私钥保护等运维成本。
- HTTPS也不一定安全，需要使用[HSTS](#http严格传输安全http-strict-transport-securityhsts)才能最大限度避免被劫持。
- 混用HTTPS与HTTP导致浏览器提示[`Mixed Content`](#mixed-content)。

### HTTP严格传输安全（HTTP strict transport security，HSTS）
一套互联网安全策略机制，强制浏览器使用HTTPS与网站进行通信（避免：先发出HTTP请求再30x重定向为HTTPS），以减少会话劫持风险。

1. 必要性：HTTPS也不够安全

    浏览器向网站发起一次HTTP请求，在得到一个要求重定向的响应后，发起一次30X重定向的HTTPS请求并得到最终的响应内容。在HTTP请求时，容易受到中间人攻击。
2. 开启HSTS方法：当客户端通过HTTPS发出请求时，在服务器返回的HTTP响应头中包含`Strict-Transport-Security`。

    <details>
    <summary><code>Strict-Transport-Security: max-age=秒数[; includeSubDomains][; preload]</code></summary>

    1. `max-age`（必选参数）：代表HSTS过期时间。
    2. `includeSubDomains`（可选参数）：若包含它，则意味着当前域名及其子域名均开启HSTS保护。
    3. `preload`（可选参数）：只有域名已加入到HSTS preload list时才需要使用到它。
    </details>
3. 效果（在有效期内、或域名在HSTS preload list内）

    1. 浏览器只能通过HTTPS发起相关域名（或包括子域名）的请求（若HTTP请求则会进行客户端内部307重定向为HTTPS请求）。
    2. 若浏览器发现当前连接不安全（网站证书有错误等），则显示错误，用户无法选择继续访问。
4. [HSTS preload list（浏览器预置HSTS域名列表）](https://github.com/chromium/hstspreload.org)，包含的域名硬编码进浏览器从而对这些域名默认开启HSTS保护。

>可以在Chrome地址栏输入`chrome://net-internals/#hsts`查看HSTS包含的域名情况。

### `Mixed Content`
`Mixed Content`（混合内容）：初始HTML内容通过安全的HTTPS连接加载（.html），但其他资源（如：样式表、脚本、图像、多媒体资源等）通过不安全的HTTP连接加载。

1. 现代浏览器按[可升级内容、阻止内容](https://www.w3.org/TR/mixed-content/#categories)处理混合内容，并可能显示警告或错误

    1. 可升级内容（自动将HTTP地址升级为HTTPS；升级失败则加载失败，不回退到HTTP）：

        1. 普通`<img>`的`src`（不含`srcset`、`<picture>`）
        2. `<audio>`的`src`
        3. `<video>`的`src`
        4. CSS的`background-image`

        >以不可信IP地址为主机的HTTP资源不会自动升级，而是直接阻止。见[升级算法](https://www.w3.org/TR/mixed-content/#upgrade-algorithm)。
    2. 阻止内容（返回网络错误，阻止加载）：

        1. `<script>`的`src`
        2. 样式表`<link>`的`href`
        3. 样式内的字体地址（如：`@font-face`）
        4. `<picture>`的子资源、使用`srcset`的图片
        5. `XMLHttpRequest`、`fetch`请求
        6. `<iframe>`的`src`
        7. `<object>`的`data`
        8. `navigator.sendBeacon`请求
2. 让页面中发起的HTTP请求自动转化为HTTPS请求进行发出（若资源没有https的资源，则考虑其他方案）：

    1. HTTP响应头：

        `Content-Security-Policy: upgrade-insecure-requests;`
    2. `.html`的`<meta>`

        `<meta http-equiv="Content-Security-Policy" content="upgrade-insecure-requests">`

---
### HTTP持久连接、WebSocket、服务器推送
1. HTTP持久连接（HTTP长连接，HTTP Persistent Connections，HTTP keep-alive，HTTP connection reuse）

    建立1条TCP连接，可以先后发多次HTTP请求，省得每次都重新建连。连接空闲久了，客户端或服务端都可能主动断开。

    1. HTTP/1.1默认使用持久连接，没有规定同一个客户端对同一台服务器最多只能开2个连接。
    2. HTTP/1.0需双方支持`Connection: Keep-Alive`。

    - 服务器发送事件（Server-Sent Event，SSE）

        服务端返回`Content-Type: text/event-stream`，通过这次响应持续推送消息，客户端用`EventSource`接收。单向指这条流只能从服务端推到客户端，客户端照样可以另发HTTP请求。

    >HTTP/1.1管线化（pipelining）允许在同一连接上连续发A、B、C三个请求，不用等A返回再发B。服务端要按A、B、C的顺序返回。e.g. 若B先处理完，还得等A。

2. WebSocket

    全双工通信协议。以HTTP/1.1为例，客户端发起升级请求，服务端同意后返回`101 Switching Protocols`，后续就在这条连接上收发WebSocket消息。

    1. 保持持久连接状态。
    2. 服务端能够主动推送。
    3. 头部信息小，减少通信量。
    4. 可以发送文本（`String`）、二进制数据（如`Blob`、`ArrayBuffer`）。
    5. 浏览器可以跨源发起连接。服务端收到握手请求后，要检查`Origin`是否允许，再按业务校验用户身份和权限。
    6. 协议标识符`ws`，默认端口`80`；加密协议标识`wss`，默认端口`443`。

        >e.g. `ws://example.com:80/some/path`、`wss://example.com:443/some/path`

    - 相关头

        1. 请求头：

            `Connection: Upgrade`、`Upgrade: websocket`、`Sec-WebSocket-Key`、`Sec-WebSocket-Version`、`Origin`（浏览器发起时）。
        2. 响应头：

            `Connection: Upgrade`、`Upgrade: websocket`、`Sec-WebSocket-Accept`

    ![websocket-http](./images/websocket-1.jpg)
3. 服务器推送

    HTTP/2曾支持**服务器推送**。e.g. 浏览器只请求 `index.html`，服务器顺便把 `style.css`、`example.png` 一起推过来。

    >省了一次往返，万一本地已经缓存了呢？白传了。多数主流浏览器已移除这项能力，现在更常用 `rel="preload"`、`103 Early Hints`。

    ![服务器推送](./images/server-push.png)

### CORS（cross-origin resource sharing，跨域资源共享）
>参考：[跨域资源共享 CORS 详解](http://www.ruanyifeng.com/blog/2016/04/cors.html)。

- 跨域请求发出去了，JS就一定读得到响应吗？分两种情况看。

    >ie10+支持。

    现代浏览器一旦发现`XMLHttpRequest`或`fetch`等请求跨源，会自动添加一些附加的头信息（如：`Origin`），有时还会多出一次附加的请求（非简单请求的`OPTIONS`请求）。

><details>
><summary>简单/非简单请求区分</summary>
>
>- 同时满足以下两个条件为简单请求，否则为非简单请求：
>
>    1. 请求方法：
>
>         `HEAD`或`GET`或`POST`。
>    2. 请求头仅包含（浏览器自动添加的其他请求头也可以是简单请求，如：`Origin`）：
>
>         1. `Accept`
>         2. `Accept-Language`
>         3. `Content-Language`
>         4. `Content-Type`仅限于`application/x-www-form-urlencoded`或`multipart/form-data`或`text/plain`
></details>

1. 简单请求（simple request）

    1. HTTP请求：

        请求头需要：`Origin`（来自的域）。
    2. 响应：

        1. 允许跨域，则响应头包含：

            1. `Access-Control-Allow-Origin`：值为请求头`Origin`的值或`*`，表明接受跨域请求

                >若请求的凭证模式为`include`，则`Access-Control-Allow-Origin`必须明确匹配请求的`Origin`，不能为`*`，且`Access-Control-Allow-Credentials`必须为`true`，否则脚本不能读取跨源响应。
            2. `Access-Control-Allow-Credentials`：（可选）是否允许脚本读取携带凭证的跨源响应

                >前端使用`xhr.withCredentials = true`或`fetch(url, { credentials: 'include', mode: 'cors' })`请求跨源API。cookie仍须符合目标域、路径、Secure、SameSite等规则：跨源不一定跨站，同站跨源请求也可携带`SameSite=Strict/Lax`的cookie；跨站fetch/XHR需要`SameSite=None; Secure`，且仍受浏览器第三方cookie策略限制。见[SameSite说明](https://web.dev/articles/samesite-cookies-explained)。
                >
                >若要让脚本读取带凭证的跨源响应，后台必须返回`Access-Control-Allow-Credentials: true`，且`Access-Control-Allow-Origin`明确匹配请求的`Origin`。简单请求可能在收到响应头前就已携带cookie发出；不返回这些响应头不能作为CSRF防护。见[Fetch规范](https://fetch.spec.whatwg.org/#cors-protocol-and-credentials)。
            3. `Access-Control-Expose-Headers`：（可选）CORS响应默认可读取7个基本字段（`Cache-Control`、`Content-Language`、`Content-Length`、`Content-Type`、`Expires`、`Last-Modified`、`Pragma`），其他允许暴露的字段需在此指定
        2. 不允许跨域：

            Network里能看到 `200` 和响应数据，JS却读不到？先看 `Access-Control-Allow-Origin` 是否允许当前源。CORS检查失败，XHR会触发 `onerror`。
2. 非简单请求（not-so-simple request）

    >e.g. 跨域POST一段 `application/json`。先看浏览器有没有发 `OPTIONS`，再看POST到底发出去了没。

    1. 预检请求（preflight）

        >浏览器自动问服务端「这个源能用这个方法、带这些请求头吗？」预检要返回2xx（如200、204），且响应头要明确允许这次请求。

        1. 没有命中预检缓存时，浏览器发 `OPTIONS`。

            请求头需要：`Origin`（来自的域）、`Access-Control-Request-Method`（需要进行跨域的请求方法）、`Access-Control-Request-Headers`（需要额外发送的头信息字段）。
        2. 响应：

            1. 允许跨域，则响应头包含：

                1. `Access-Control-Allow-Origin`：值为请求头`Origin`的值或`*`，表明接受跨域请求

                    >若后续请求的凭证模式为`include`，则`Access-Control-Allow-Origin`必须明确匹配请求的`Origin`，不能为`*`，且`Access-Control-Allow-Credentials`必须为`true`。
                2. `Access-Control-Allow-Methods`：服务器支持的所有跨域请求的请求方法
                3. `Access-Control-Allow-Headers`：（若HTTP请求头有`Access-Control-Request-Headers`则必须）服务器支持的所有跨域请求的请求头字段，以`,`分割
                4. `Access-Control-Allow-Credentials`：（可选）是否允许后续请求携带凭证并共享响应

                    >预检本身不带cookie。`include` 模式下，预检和实际响应都要返回第1、4项。预检通过才发实际请求，实际响应通过检查JS才能读。cookie仍受SameSite和第三方cookie策略限制。
                5. `Access-Control-Max-Age`：（可选）本次预检请求的有效期，单位秒（-1：禁用预检缓存）
            2. 不允许跨域：

                预检没通过，浏览器就不发实际请求，XHR触发 `onerror`。
    2. 预检通过后，浏览器发送实际请求。满足预检缓存条件时，后续匹配的请求可省去预检；实际响应仍须通过CORS检查。

---
### 服务端验证用户状态
HTTP是无状态协议，通过session-cookie或token判断客户端的用户状态。

>1. 认证：输入密码，验证身份。
>2. 授权：资源所有者 赋予 用户，指定范围的资源操作权限。如：web服务器的session机制、web浏览器的cookie机制、颁发授权令牌（token）等都是一个授权的机制。
>3. 鉴权：鉴定（session/cookie/token）合法性、有效性。

1. session-cookie

    >**同源认证**（因为利用cookie）解决方案。

    1. session（会话）

        登录后，服务端把「我是谁」等会话信息存到session，把对应的 `session_id` 交给浏览器。下次浏览器用cookie带上这个id，服务端就能查到我的会话，过期后再清理。
    2. cookie

        服务器生成，发送给客户端保存（`Set-Cookie`），再由客户端发送给服务器（`Cookie`）。cookie携带session_id（可以经过加密），能够匹配服务端的session。

    - 登录前后的 session_id 不能沿用同一个值。这叫会话固定（session fixation）防护。

        1. 还没登录时：

            请求未携带 session_id，服务端创建一个匿名 session，并用 `Set-Cookie` 写入 cookie。这时这个标识只代表「某个游客」，不代表某个已登录用户。匿名 session 里可以暂存购物车等数据。
        2. 认证成功时：

            服务端必须签发一个新的 session_id，作废原来的标识，再把已登录状态写在新 session 上。匿名 session 里还要用的数据（如购物车）拷到新 session。之后浏览器只用新 cookie。
        3. 为什么不能沿用旧的：

            登录前的 session_id 可能已经被别人拿到（别的子域种过父域 cookie、日志泄露、未设 `HttpOnly` 时被 XSS 读到）。若登录后继续用同一个值，持有旧标识的人就等于拿到了已登录会话。
        4. 一句话：

            匿名会话可以先有；一旦变成已登录用户，标识必须换新的。
2. token（令牌）

    >最简单的token组成：uid（用户唯一的身份标识）、time（当前时间的时间戳）、sign（签名，加盐后哈希）。

    调用API时带的**访问凭证**。也能和session一起用。e.g. 服务端验证第三方token，再给我签发本站的 `session_id`。

    1. [OAuth（Open Authorization）](https://datatracker.ietf.org/doc/html/rfc6749)

        >行业标准**授权**协议。

        主要用来授权**第三方应用**获取有限的网页权限。**登录平台**经过**用户**授权，为**第三方应用**颁发一个有时效性的token，**第三方应用**能够通过该token获取**登录平台**的部分资源。
    2. [JWT（JSON Web Token）](https://datatracker.ietf.org/doc/html/rfc7519)

        >**跨域认证**解决方案。

        JWT把用户声明等数据放在一段字符串里。服务端可以直接校验，少查一次会话。代价是发出去后，想改里面的权限、让它提前失效就麻烦了。

- <details>

    <summary>session、token对比：session和token的概念边界很模糊。<strong>用解析token的计算时间换取session的存储空间，从而减轻服务器的压力，减少频繁查询数据库session。</strong></summary>

    1. session：

        session_id存储在客户端的cookie，session数据存储在服务端，存储开销随用户量增加而增大。

        1. cookie的特性：http请求自动携带、同源同路径、未设置`HttpOnly`时JS可获取、容易受到CSRF攻击。登录会话cookie要设`HttpOnly`。
        2. session_id很短，请求响应体积小。
        3. （有状态）依赖服务端存储管理session（如：Redis），服务端方便删除、修改session。
    2. token：

        这里比较的是自包含token：数据随token保存在客户端，服务端可以不保存会话。普通签名JWT的载荷可直接解码，不提供保密性，不能存放秘密。

        1. 不一定依赖cookie，需要前后端配合使用token。
        2. 带的身份、权限越多，请求就越大。JWS用签名或MAC保证完整性，校验时还要检查相关声明。要保密得用JWE等加密格式。
        3. 自包含token难提前作废，通常把有效期设短。授权码和 `refresh_token` 另管，授权服务器保留哈希、代次等状态，才能作废和轮换。
        4. `id_token` 和发给资源服务器的 `access_token` 都可以用JWT。这里跨站交给业务应用的是一次性授权码，JWT不充当跨站会话。
    </details>

>`session_id` 或token一旦泄露，别人可能冒用我的登录态。即使做了设备、IP校验，也要把它们当凭证保管。

#### 登录策略
登录要分开看两件事：

- **怎样证明身份**：用户输入密码、确认Passkey，或在微信等平台完成认证。
- **怎样让应用记住这次登录**：认证成功后，应用建立自己的会话；多个应用之间还需要安全地传递认证结果。

先按场景找到对应流程，再阅读后面的实现细节：

| 场景 | 采用的流程 | 用户在哪里认证 |
| :--- | :--- | :--- |
| 单个应用自己处理登录 | 本系统直接登录，完成后建立本域会话 | 当前应用 |
| 多个自有应用免重复输入凭证 | 单点登录（SSO），通过OIDC授权码流程接入 | 统一登录系统 |
| 外部应用需要访问本方API | OAuth 2.0；还需要用户身份时叠加OIDC | 本方授权服务器 |
| 使用微信、Apple、Google或企业账号 | 三方身份登录，先接到统一登录系统 | 对方平台 |
| 手机确认PC端登录 | 扫码登录，以一次性票据关联两端 | 已登录手机端，或手机上的登录页 |
| 手机App希望减少输入手机号的步骤 | 运营商一键登录，失败时提供其他登录方式 | 运营商授权页及本方服务端 |

几个会反复出现的术语：

| 术语 | 在本文中的意思 |
| :--- | :--- |
| IdP（Identity Provider，身份提供方） | 负责认证用户并提供身份声明的系统 |
| OIDC（OpenID Connect） | 在OAuth 2.0之上提供身份认证；应用通过`id_token`核对用户身份 |
| PKCE | 让授权码与本次客户端发起的登录事务关联，减少授权码被截获后遭冒用的风险 |
| 凭证、会话与令牌受众 | 凭证用于证明请求身份；会话保存登录状态；受众表示令牌签发给谁使用 |

下文会按六个边界说明每种方式的适用范围：

| 边界 | 怎样理解 |
| :--- | :--- |
| 登录系统 | 负责认证、保存自己的登录会话，并决定各应用能得到哪些身份信息。密码、Passkey、短信和三方登录都在这里汇合。 |
| 三方系统 | 可能是给我们提供身份的微信、Apple或企业IdP，也可能是申请访问我们资源的外部应用。先确认它在本次流程中是哪种角色。 |
| 同应用 | 同一产品的Web、iOS、Android仍是不同客户端，各自持有会话；一个端登录，不代表其他端自动登录。 |
| 不同应用 | 即使属于同一公司，也要按信任边界隔离会话、权限和令牌受众。 |
| 同域名 | 本文指同一注册域及其子域，且协议相同，例如两个HTTPS子域都在`example.com`下。不设`Domain`的cookie只属于当前主机；设为`example.com`才可覆盖其子域。 |
| 不同域名 | 例如`example.com`与`example.cn`。不能共享cookie，需要跳转到登录系统，再把一次性授权码交回业务应用。 |

<details>
<summary>“注册域”与eTLD+1是什么</summary>

浏览器依据[Public Suffix List](https://publicsuffix.org/)识别公共后缀。eTLD+1表示公共后缀再加一级，例如`.com`对应`example.com`，`.co.uk`对应`example.co.uk`，`.github.io`对应`user.github.io`。

因此，`app1.example.com`与`app2.example.com`同属一个注册域；`user1.github.io`与`user2.github.io`则不属于同一个注册域。cookie的`Domain`不能设为`.com`等公共后缀。

</details>

新系统按[OAuth 2.0安全最佳实践（RFC 9700）](https://datatracker.ietf.org/doc/html/rfc9700)走授权码流程，配合[PKCE（RFC 7636）](https://datatracker.ietf.org/doc/html/rfc7636)，精确匹配 `redirect_uri`，长期令牌留在服务端。OAuth 2.1草案也纳入了这些约束，隐式授权和密码模式（ROPC）已废弃。

给用户登录，常用短信、微信、App一键取号或账密。给员工登录，常接企业微信、飞书、钉钉或企业IdP。自有应用可统一接OIDC，再各自建会话。老系统还可能用SAML 2.0。

优先考虑[Passkey（WebAuthn）](https://www.w3.org/TR/webauthn-3/)，保留密码等备选。短信验证码可能被钓鱼站中继，一键取号要防换卡和终端恶意软件。高价值系统别只靠其中一项。

1. 本系统直接登录

    用户在应用自身域名完成认证，服务端换发本域会话。适用范围：同应用 + 当前主机。

    1. 认证因子

        1. Passkey（首选）

            登录系统只存公钥，私钥留给认证器。同步型Passkey可在用户设备间端到端加密同步，硬件安全密钥则把私钥留在设备里。

            网页拿不到私钥，认证结果还绑定实际origin，在仿冒站确认也无法给本站签名。这里注册时要求用户验证（锁屏、生物识别或PIN），登录时也要检查验证结果，才能同时验证持有凭证和本人确认。

            1. 注册（已登录态，或注册流程中）：

                1. 服务端生成一次性 challenge，绑定当前会话后下发。
                2. 浏览器请求认证器创建可发现凭证（discoverable / resident key），并要求用户验证。仅当前主机使用时，RP ID 取完整主机名；同注册域多子域复用同一 Passkey 时，RP ID 取注册域（如 `example.com`）。公钥与凭证 ID 提交服务端。
                3. 服务端校验 challenge、origin、RP ID 后保存公钥，并作废 challenge。origin 须落在服务端白名单内。
            2. 登录：

                1. 服务端签发新的 challenge，绑定当前会话；用后即删，超时亦删。
                2. 浏览器按 RP ID 枚举该站可发现 Passkey，用户确认后认证器对 challenge 签名。
                3. 服务端以公钥校验签名、origin、RP ID、challenge 与用户验证标志；通过后按下方规则换发本域会话。
        2. 密码

            1. 仅经 HTTPS 提交凭证。
            2. 服务端以慢哈希校验，不明文存储、不直接比对明文。
            3. 通过后按下方规则换发本域会话。高价值操作可再要求 Passkey 或一次性验证码。
        3. 短信验证码

            1. 用户提交手机号；服务端生成短时验证码并下发，对号码与 IP 限频。
            2. 用户回传验证码；校验成功后立即作废。
            3. 按手机号定位或创建用户，再按下方规则换发本域会话。
    2. 登录态落地

        1. 无会话时，服务端创建匿名 session，经 `Set-Cookie` 写入 session_id。
        2. cookie 不设 `Domain`（仅当前主机），并设置 `Secure`、`HttpOnly`、`SameSite=Lax`。
        3. 认证成功后换发新的 session_id，作废匿名会话标识，将已登录状态写入新 session。此后同源请求携带新 cookie，服务端据此鉴权。
    3. 接入边界

        1. 登录系统：即本应用服务端，无独立认证中心。
        2. 三方系统：不向三方下发本 cookie，亦不接受三方传入的 session_id。
        3. 同应用：Web 使用本 cookie；同产品 App 独立登录，会话存于系统安全存储。将 Web 的 session_id 注入 App 等同于会话转移。
        4. 不同应用：邻子域亦不得读取本 cookie；需免二次输入时使用单点登录。
        5. 同域名：会话仅属当前主机。子域复用不得仅靠扩大 `Domain`，应改用单点登录。
        6. 不同域名：不适用；cookie 无法跨域传递。
2. 单点登录（Single Sign On，SSO）

    多个互信自有应用中，用户仅在登录系统认证一次；各应用仍各自签发会话，互不读取对方 cookie。

    父域cookie可以作为一种受限的捷径，但要同时满足两个条件：各主机使用同一注册域和协议，并且本来就属于同一信任边界。

    - 做法：认证成功后换发session_id，设置`Domain=example.com`，各子域用它查询同一份会话。旧标识必须作废，不能把子域预先植入的标识直接升级为已登录会话。
    - 代价：任一子域都能覆盖父域cookie，子域失陷可能影响其他站点。管理后台与面向用户的网站权限不同时，不使用这条捷径。

    其余场景使用OIDC授权码流程。登录系统只在自己的主机保存会话cookie，不设父域`Domain`，并设置`Secure`、`HttpOnly`、`SameSite=Lax`。

    这里使用Lax，是为了让业务站发起的跨站顶层GET跳转能带上已有登录cookie。若设为Strict，登录系统在这次跳转中收不到它，用户就可能被要求重新登录。

    1. 首次登录（业务站 `https://a.com`，登录系统 `https://login.company.com`，跨域）

        1. 用户访问 `a.com`，无本域会话。
        2. `a.com`后端为这次登录生成`state`、`nonce`和PKCE的`code_verifier`，写入本域短期HttpOnly cookie。再把`code_verifier`做SHA-256，将摘要的原始字节用无填充Base64URL编码，得到`code_challenge`。
        3. 浏览器顶层重定向至：

            `https://login.company.com/authorize?response_type=code&client_id=a&redirect_uri=https://a.com/callback&scope=openid&state=...&nonce=...&code_challenge=...&code_challenge_method=S256`
        4. 登录系统检查自身主机会话 cookie；缺失则展示登录页，以上文认证因子完成认证并写入 `login.company.com` 会话 cookie。认证仅发生在登录系统域。
        5. 登录系统确认用户可访问 `client_id=a`。自有应用可配置为跳过同意页。
        6. 重定向回 `https://a.com/callback?code=一次性授权码&state=...`。回跳仅含授权码与 `state`，不含 session_id 或 access_token。
        7. `a.com`后端核对`state`，再带着授权码、`code_verifier`和同一`redirect_uri`，向登录系统的token端点换取令牌。有后端密钥的机密客户端还要提交`client_secret`。这一步由服务端直连；换取成功后，授权码立即作废。
        8. 登录系统返回`id_token`，也可能附带`access_token`、`refresh_token`。`a.com`按下面的检查表验证身份令牌；任何检查失败，都不能建立登录会话。
        9. `a.com`按发行方与`sub`绑定本地用户，换发本域会话cookie；后续页面与接口使用这份本域会话。

        校验`id_token`时，至少保留以下检查。完整规则见[OIDC身份令牌校验](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation)。

        | 检查项 | 本例中的要求 |
        | :--- | :--- |
        | 签名与算法 | 只接受预先允许的算法，拒绝`alg=none`；按`kid`选择受信任登录系统的公钥验签 |
        | `iss`（发行方） | 必须是预期的登录系统 |
        | `exp`（过期时间） | 令牌仍在有效期内 |
        | `nonce`（本次认证的随机值） | 必须与本次登录事务保存的值一致 |
        | `aud`（受众） | 字符串时等于自己的`client_id`；数组时包含自己的`client_id` |
        | `azp`（获授权客户端） | 本例中`aud`为数组时，要求等于自己的`client_id` |

        `state`用于关联回跳与本次登录请求；`nonce`用于关联身份令牌与本次认证；PKCE让换取授权码的人还必须持有`code_verifier`。三者作用不同，不能互相替代。
    2. 第二应用免二次输入（`https://b.net`，不同应用、不同域名）

        1. `b.net` 无本域会话时，同流程重定向至登录系统。`client_id=b`，`redirect_uri` 为预先登记的 b 回调，不复用 a 的客户端。
        2. 浏览器访问 `login.company.com` 时携带登录系统 `SameSite=Lax` 会话 cookie；已登录则跳过凭证输入。
        3. 登录系统签发仅面向 b 的新授权码，回跳 `b.net`。
        4. `b.net` 换票并确认 `aud` 为 b，签发本域会话。
        5. `a.com` 与 `b.net` cookie 互不可见；面向 a 的令牌不得用作 b 的登录凭证。两侧仅共享登录系统中的 `sub`。
    3. 同域名另一应用（`app1.example.com` 与 `app2.example.com`）

        仍走上述跳转，登录系统部署于 `login.example.com`。三者同站，`SameSite=Lax` 会话 cookie 可在顶层跳转中携带。不得为省略跳转而让两应用直接共享同一会话 cookie。
    4. 同产品 App

        1. 禁止在内嵌 WebView 打开登录页。使用系统浏览器或系统认证会话（iOS ASWebAuthenticationSession、Android Custom Tabs）访问同一 authorize 端点。原生客户端单独登记 `client_id`，回调为已登记的私有 scheme 或 HTTPS 通用链接。见 [RFC 8252](https://datatracker.ietf.org/doc/html/rfc8252)。
        2. 系统浏览器已有登录系统会话时可免输密码。凭证留在系统浏览器，App 不可读取。
        3. 公开客户端不持有 `client_secret`，换票仅依赖 PKCE。本端会话存于系统安全存储。
        4. App 登录不使同设备浏览器或其他端自动登录。
    5. 静默登录与登出

        1. 第二应用可带 `prompt=none`：有会话则直接回授权码，否则返回 `login_required`，再发起交互式跳转。将 `prompt=none` 置于隐藏 iframe 依赖第三方 cookie，在 Safari 等环境会失败，默认使用顶层跳转。
        2. 只退出`a.com`时，登录系统的会话可能仍在。再次访问`a.com`，用户可能无需输入凭证就重新进入；这并不等于已经全局退出。
        3. 退出登录系统，各应用的本地会话还在。要马上退出，就通知各应用注销会话。通知失败，靠较短的本地会话有效期兜底。
    6. 接入边界

        1. 登录系统：独立部署；会话 cookie 仅属其主机；按 `client_id` 签发授权码，并公布校验 `id_token` 的公钥。
        2. 三方系统：不适用「自有应用免同意」；三方须单独注册客户端，见下一节。
        3. 同应用：各端各自走授权码流程，共享同一 `sub`，各持一份会话。
        4. 不同应用：一应用一 `client_id`、一精确回调、一本域会话；不共用客户端与令牌。
        5. 同域名：跳转流程与跨域相同；仅「本属同一站点」时可用父域 cookie 捷径。
        6. 不同域名：顶层跳转至登录系统，回传一次性授权码；禁止将长期令牌放入回跳 URL。
3. OAuth 2.0

    OAuth解决「允许第三方访问什么」。第三方要知道「谁登录了」，这里用OIDC，`scope` 带 `openid` 并校验 `id_token`。不能只拿到 `access_token` 就当登录成功。

    跳转、PKCE、授权码、服务端换票与单点登录相同；差异在于客户端身份、令牌类型与用途。

    1. 本方为登录系统，三方为客户端

        1. 三方单独注册 `client_id`、精确 `redirect_uri`、允许的 `scope`，不与自有应用共用客户端。有后端者为机密客户端，`client_secret` 仅存于其服务端；纯前端与原生 App 为公开客户端，仅使用 PKCE，禁止将 secret 写入安装包。
        2. 三方将浏览器顶层重定向至本方 authorize 端点；用户在本方域名认证。
        3. 本方展示同意页（列出拟授予的 `scope`）；用户同意后重定向至已登记回调，仅携带一次性授权码与 `state`。
        4. 三方服务端以授权码换取 access_token。若需认人，本方同时签发 `id_token`；三方按 OIDC 校验 `iss`、`aud`、`exp`、签名、`nonce`，以 `sub` 绑定本地用户后签发自身会话。
        5. 三方以 access_token 调用本方资源服务器；资源服务器验证签名，或向授权服务器查询令牌状态（内省），并核对有效期、`aud`、`scope`。`aud` 不符则拒绝。
        6. 授权码和refresh_token由授权服务器保存或跟踪，至少保存哈希与轮换代次，以便作废。refresh_token只放在三方后端；使用后作废旧值并换发新值。若旧值再次出现，作废整条令牌链。

            access_token与`id_token`可以是自包含JWT，但三方浏览器仍使用三方自己的会话cookie。本方不会向三方域名写入session cookie。
    2. 本方为客户端，三方为授权服务器

        即下一节三方身份登录。需要对方用户身份时走 OIDC；需要代用户调用对方 API 时保存对方 access_token 并遵守其 `scope`。对方令牌不是本方会话；校验身份后仍签发本方会话。
    3. 接入边界

        1. 登录系统：协议中的授权服务器。负责认证、同意、签发授权码与令牌；不负责写入三方域名 cookie。
        2. 三方系统：作为客户端接入；一三方一 `client_id`。令牌受众为约定资源，而非三方站点的登录 cookie。
        3. 同应用：同产品 Web 与 App 分别登记客户端。App 使用系统浏览器 + PKCE，禁止内嵌 WebView 收集密码。
        4. 不同应用：信任边界不同则按三方方式隔离客户端与令牌受众，不得因同属一组织而共用 access_token。
        5. 同域名：不因此改用共享 cookie；回调仍为预先登记的完整 URI，授权服务器逐字比对。
        6. 不同域名：常规场景。依赖顶层重定向与服务端换票，不依赖 cookie `Domain`。
4. 三方身份登录

    我在微信、Apple、Google、企业微信、飞书、钉钉或客户IdP完成认证。本方登录系统作为客户端，接收结果、绑定本地账号，再走单点登录。业务应用只接本方登录系统，各自建会话，不能直接拿第三方令牌当本站登录态。

    1. 流程

        1. 在对方平台登记应用，获取客户端标识；后端密钥仅存本方服务端。回调地址为本方登录系统 URI，预先登记。
        2. 业务应用先重定向至登录系统，携带自身 `client_id`、精确 `redirect_uri`、`state`、`nonce`、PKCE。登录系统将该授权请求存入短期会话，再展示三方选择。
        3. 登录系统生成面向三方的 `state`（及对方支持时的 PKCE），记录预期发行方，顶层重定向至对方授权端点。
        4. 用户在对方域名完成认证与同意。对方回跳本方登录系统回调，仅带一次性授权码；拒绝授权则无码，登录系统结束流程，不建会话、不向业务应用发码。
        5. 登录系统换票并核对面向三方的 `state`。多 IdP 共用回调时，仅使用事务中记录的发行方换票。OIDC 发行方（Apple、Google、支持 OIDC 的企业 IdP）校验 `id_token`；微信等 OAuth 接口则以 access_token 换取用户标识。
        6. 以「发行方 + 对方稳定用户 ID」查找绑定；命中则登录对应用户，未命中则进入绑定或注册。禁止按昵称、头像、邮箱展示名合并账号。
        7. 登录系统在自身主机写入会话，再按已保存的业务授权请求（`client_id`、`redirect_uri`）继续签发一次性授权码。三方令牌留存于登录系统，不交业务应用。
    2. 绑定标识

        1. 微信开放平台（同账号下的网站扫码、移动应用、小程序）：绑定 `unionid`。`openid` 仅在单一 AppID 内稳定。
        2. 公众号网页授权（微信内置浏览器）：先得该公众号 `openid`。公众号绑定至同一开放平台账号后，授权结果才含 `unionid`，方可与开放平台下其他应用对齐同一用户。
        3. Apple：绑定身份令牌中的 `sub`。邮箱可能为中继地址，且常仅首次授权返回，不得作主键。
        4. Google 等 OIDC：绑定 `id_token` 的 `sub`；不信任前端自报用户资料。
        5. 企业微信、飞书、钉钉：按应用类型选择绑定键。属企业内身份，非个人微信。

            1. 企业自建且可获取租户员工标识：企业微信 / 钉钉绑定 `userid`，飞书绑定 `user_id`。飞书 `user_id` 仅自建应用申请「获取用户 User ID」后可得；管理员可将其设为工号或邮箱前缀。离职再入职若复用同一值，会接管本地账号，须核对在职状态。
            2. 同一服务商多应用对齐用户：飞书用 `union_id`（`on_`；企业多个自建应用时，服务商即该企业），钉钉用 `unionId`，企业微信第三方应用用该服务商在此企业下的 `open_userid`。均不跨企业。
            3. 飞书 `open_id`（`ou_`）及钉钉 / 企业微信中仅属当前应用的标识，仅用于调用该应用接口；跨应用使用会被拒绝。
        6. 客户只提供SAML 2.0时，本方充当服务提供方（SP）。浏览器带着认证请求跳转客户IdP，对方再把签名断言提交到已登记的断言消费服务（ACS）。

            建立会话前，逐项检查：

            - 签名确实覆盖断言本身，受众与有效期符合预期。
            - `InResponseTo`对应本次请求。
            - `Destination`（或`Recipient`）指向已登记的ACS。
            - 断言ID只消费一次；使用NameID或双方约定的稳定字段识别用户。

            检查通过后才创建登录系统会话。每个客户分别配置IdP与回调白名单；对方支持OIDC时优先使用OIDC。
    3. 接入边界

        1. 登录系统：唯一对接三方之处；负责换票、绑定、签发自身会话。
        2. 三方系统：充当本次 IdP；仅交付授权码所换取的身份，不共享 cookie。
        3. 同应用：业务应用将「三方登录」入口指向本方登录系统，不持有三方密钥。
        4. 不同应用：统一经同一登录系统完成三方认证，本地用户仅一条绑定；禁止各应用分别申请三方客户端并各自绑定 `openid`。
        5. 同域名：三方回调集中于登录系统单一地址；业务子域不各自注册回调。
        6. 不同域名：三方平台登记的是登录系统域名。业务域不同不影响；登录系统认证后再向业务应用发授权码。新增业务域只需在本方登录系统登记，除非该域绕过登录系统直连三方。
5. 扫码登录

    PC展示二维码，手机上点「同意这台电脑登录」，PC就拿到自己的会话。手机cookie留在手机上。微信扫码走上一节的三方授权流程，不用这里的票据。

    1. 流程

        1. PC 未登录时向本域后端申请扫码票据。后端生成不可预测的 ticket，状态为待扫，TTL 约一至两分钟，并绑定该浏览器已有的临时会话。
        2. 页面将 ticket 编码为二维码，内容为登录系统确认地址或 App 可打开的链接；不含 session_id。
        3. PC 携带原临时会话轮询或订阅 ticket。无该临时会话则即使持有 ticket 亦无法兑换登录结果。
        4. 已登录手机端扫码打开确认页：展示应用名、PC 环境及 PC 屏上的短核对码；用户核对后确认。确认请求携带手机端登录态与 ticket。
        5. 手机点了确认，登录系统把 ticket 标为「已确认」，记下是哪个用户同意登录。此时 PC 还没拿到登录态。
        6. PC 用申请时的临时会话和已确认的 ticket 换取本域新 session_id。服务端在同一次操作里消费 ticket、作废旧 session_id、建立新会话。同一张票只能换一次，2个请求同时来，也只能有1个成功。
        7. 超时或手机端取消：PC 结束等待并更换二维码；旧 ticket 作废。
    2. 手机端尚未登录

        二维码打开手机浏览器，在登录系统完成认证，后续同上。PC 用原临时会话和已确认的 ticket 换取本端会话，不读取手机 cookie。
    3. 接入边界

        1. 登录系统：签发与消费 ticket，确认「已登录手机端同意 PC 该浏览器登录」。
        2. 三方系统：不消费本内部票据。三方登录走 OAuth 授权码；若微信扫码目的为微信身份，走三方身份登录。
        3. 同应用：典型为同产品 PC 站与手机 App，两端各持会话。
        4. 不同应用：已登录 App 可确认另一自有应用的 PC 登录，确认页须标明目标应用；登录系统按该应用客户端签发对应端会话，不得将 App 令牌交给 PC。
        5. 同域名：PC 与登录系统可同域；ticket 仍一次性，PC 会话 cookie 仍仅属 PC 主机。
        6. 不同域名：二维码指向登录系统域名；确认后由登录系统按单点登录将结果回交 PC 域。不得将手机域 cookie 设为 PC 父域。
6. 一键登录

    运营商（或封装移动 / 联通 / 电信网关的号码认证服务）基于当前设备蜂窝网络识别本机号码。结果仅为「已登记客户端的本机号」，不建立跨应用会话，亦不适用于 PC 浏览器。

    1. 流程

        1. 向服务商登记客户端包名与签名，或 iOS Bundle ID；H5 另须登记页面域名。未登记应用无法取号。
        2. 用户须走移动数据；纯 Wi-Fi 下常失败。
        3. 客户端拉起运营商授权页；用户同意后 SDK 返回一次性取号凭证（字段名因服务商而异，如 `loginToken`）。界面展示的号码不可直接采信。
        4. 业务服务端以该凭证与服务商密钥向服务商换取手机号。凭证一次性，不可转交其他应用再换。
        5. 服务端按手机号定位或创建用户，签发本客户端会话。
        6. 取号失败、用户拒绝或双卡无法判定时，回退短信验证码，校验成功后同样签发本端会话。
    2. 本机号码校验：业务已持有手机号，以同次取号证明当前设备号码与之一致；失败不发会话。
    3. 接入边界

        1. 登录系统：服务端以服务商返回的手机号完成认证并写本端会话；客户端不得自报号码即视为登录成功。
        2. 三方系统：无一键登录可用的对外授权码，亦非微信式三方身份；三方获取本方用户仍走 OAuth 2.0。
        3. 同应用：每个已登记安装包单独取号；其他设备须重新取号或改用短信。
        4. 不同应用：各自向服务商登记并各自取号；账号打通依赖用户中心同一手机号，禁止转发取号凭证。
        5. 同域名：PC 无运营商网关，不得因与 App 同域而使用一键登录；PC 改用扫码或短信。已登记 H5 可在蜂窝网络下取号，结果仅登录该 H5。
        6. 不同域名：各需取号的 H5 域名分别向服务商登记；登记本身不产生会话共享。

---
### HTTP协议迭代（HTTP/3、HTTP/2、HTTP/1）
![HTTP协议的发展图](./images/http-upgrade.webp)

1. [HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html)：基于QUIC的HTTP

    传输层使用QUIC协议（快速UDP网络连接）而不是~~TCP~~（建立连接慢；1个TCP连接的队头阻塞）。

    e.g. 同时下两张图。HTTP/2共用一条TCP连接，第一张图丢了一个包，排在后面的数据就得等。QUIC在UDP上做**多路复用**，每个流各自保证可靠、有序。若只丢了第一条流的数据，第二条流还能继续交付。

    >UDP自身无连接，但[QUIC仍需要握手](https://www.rfc-editor.org/rfc/rfc9000.html#section-7)：它合并传输与TLS 1.3加密握手以降低建连延迟；首次连接并非自动成为0-RTT，满足连接恢复条件时才可发送0-RTT早期数据。
2. [HTTP/2](https://www.rfc-editor.org/rfc/rfc9113.html)：为了更优异的表现

    与HTTP/1.1完全语义兼容，进一步减少网络延迟：

    1. **二进制协议**（二进制分帧层，frame）而不是~~文本协议~~。

        把请求、响应内容拆成多个二进制帧来传输，解析效率高；不同流的帧可以交错发送，各流内仍遵守帧顺序。
    2. **多路复用协议**。

        一个TCP连接可以承载多个并行的双向数据流（stream），对端可通过`SETTINGS_MAX_CONCURRENT_STREAMS`限制并发流数。移除了HTTP/1中顺序和阻塞的约束。

        >问题：
        >
        >1. TCP需要客户端-服务端三次握手建立连接。
        >2. 同一条TCP连接按序交付。丢了一个包，排在后面的其他流也得等它重传。
        >3. 一天的请求量没变，原来分批发的请求现在一起到，瞬时QPS会升高。
        >4. 并发流开得越多，每个流分到的带宽和服务端资源可能越少，同时发也可能一起超时。
    3. **压缩HTTP headers**。因为HTTP头在一系列请求中常常是相似的，其移除了重复和传输重复数据的成本。
    4. 其曾允许服务器通过**服务器推送**提前发送资源；该能力已从多数主流浏览器引擎移除，通常改用 `preload`、`preconnect`、`103 Early Hints` 等机制。

- HTTPS
- CORS、CSP

3. [HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112.html)：标准化的协议

    消除了大量歧义内容并引入了多项改进：

    1. 连接可以复用（HTTP持久连接，一次TCP握手成功后，可以多次传递HTTP请求），节省了多次打开TCP连接加载网页文档资源的时间。

        >问题：
        >
        >管线化能提前发请求，响应仍要按请求顺序回。前面一张大图没传完，后面的小图就得等，这就是队头阻塞。HTTP/1.1下常用多个域名分摊连接、合并小文件或内联CSS和小图来缓解。
    2. 增加管线化技术，允许在第一个应答被完全发送之前就发送第二个请求，以降低通信延迟。
    3. 支持响应分块。
    4. 引入额外的缓存控制机制。
    5. 引入内容协商机制，包括语言、编码、类型等。并允许客户端和服务器之间约定以最合适的内容进行交换。
    6. 凭借`Host`头，能够使不同域名配置在同一个IP地址的服务器上。

    - 1997年-2014年不断扩展

    ```http
    GET /static/img/header-background.png HTTP/1.1
    Host: developer.mozilla.org
    User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.9; rv:50.0) Gecko/20100101 Firefox/50.0
    Accept: */*
    Accept-Language: en-US,en;q=0.5
    Accept-Encoding: gzip, deflate, br
    Referer: https://developer.mozilla.org/zh-CN/docs/Glossary/Simple_header
    ```

    ```http
    200 OK
    Age: 9578461
    Cache-Control: public, max-age=315360000
    Connection: keep-alive
    Content-Length: 3077
    Content-Type: image/png
    Date: Thu, 31 Mar 2016 13:34:46 GMT
    Last-Modified: Wed, 21 Oct 2015 18:27:50 GMT
    Server: Apache

    (image content of 3077 bytes)
    ```
4. [HTTP/1.0](https://www.rfc-editor.org/info/rfc1945)：构建可扩展性

    >非官方标准。

    1. 协议版本信息现在会随着每个请求发送（`HTTP/1.0`被追加到了`GET`行）。

        ```http
        GET /mypage.html HTTP/1.0
        User-Agent: NCSA_Mosaic/2.0 (Windows 3.1)
        ```
    2. 状态码会在响应开始时发送，使浏览器能了解请求执行成功或失败，并相应调整行为（如更新或使用本地缓存）。

        ```http
        200 OK
        Date: Tue, 15 Nov 1994 08:12:31 GMT
        Server: CERN/3.0 libwww/2.17
        Content-Type: text/html
        <HTML>
        一个包含图片的页面
          <IMG SRC="/myimage.gif">
        </HTML>
        ```
    3. 引入了HTTP headers概念，无论是对于请求还是响应，允许传输元数据，使协议变得非常灵活，更具扩展性。

        在新HTTP headers的帮助下，具备了传输除纯文本HTML文件以外其他类型文档的能力（凭借`Content-Type`头）。

        ```http
        GET /myimage.gif HTTP/1.0
        User-Agent: NCSA_Mosaic/2.0 (Windows 3.1)
        ```

        ```http
        200 OK
        Date: Tue, 15 Nov 1994 08:12:32 GMT
        Server: CERN/3.0 libwww/2.17
        Content-Type: text/gif
        (这里是图片内容)
        ```
5. HTTP/0.9：单行协议

    >最初版本的HTTP协议并没有版本号，后来它的版本号被定位在0.9以区分后来的版本。

    1. 请求由单行指令构成，以唯一可用方法`GET`开头，其后跟目标资源的路径（一旦连接到服务器，协议、服务器、端口号这些都不是必须的）。

        ```http
        GET /mypage.html
        ```
    2. 响应也极其简单的：只包含响应文档本身。

        ```http
        <html>
          这是一个非常简单的 HTML 页面
        </html>
        ```

        只能传HTML文件。一旦出现问题，也只能返回包含问题描述的HTML文件。

### 其他网络概念
1. URI = URL + URN

    1. URI（Uniform Resource Identifier，统一资源标志符）

        标识一个资源。
    2. URL（Uniform Resource Locator，统一资源定位符）

        提供找到一个资源的地址。

    - URN（Uniform Resource Name，统一资源名称）

        （已不推荐使用）

    URI（URL）的结构：`scheme` `://` [`user:passwd@`] `host` [`:port`] `/path` [`?query`] [`#fragment`]

    >URL的锚点（`#fragment`）不会作为HTTP请求目标发送，但不能防止中间人攻击。HTTP页面仍可被篡改，注入的脚本可以读取[`location.hash`](https://html.spec.whatwg.org/multipage/nav-history-apis.html#dom-location-hash)并外传，因此仍需HTTPS保护页面与通信。
2. 协议（protocol）：

    计算机与网络设备要互相通信，双方就必须基于相同的方法，确定的规则就是协议。

    >如何探测到通信目标、由哪一边先发起通信、使用哪种语言进行通信、怎样结束通信等规则都需要事先确定。
3. 通信数据转发程序

    1. 代理

        有转发功能的应用程序，扮演着位于服务器和客户端「中间人」的角色，接收由客户端发送的请求并转发给服务器，同时也接收服务器返回的响应并转发给客户端。

        包括：缓存代理（先将资源保存在代理）、透明代理（不加工报文）、非透明代理。

        >每次通过代理服务器转发请求或响应时，会追加写入`Via`头信息。

        - 正向、反向代理：

            1. 正向代理：客户端的代理，proxy和client同属一个LAN，对server透明。
            2. 反向代理：服务端的代理，proxy和server同属一个LAN，对client透明。

            ![正向、方向代理图](./images/4.png)
    2. 网关（gateway）

        1. 转发其他服务器通信数据的服务器，接收从客户端发送来的请求时，就像本身拥有资源的源服务器一样处理请求。
        2. 把一种协议转成另一种协议的设备。如：语音网关。
    3. 隧道

        在相隔甚远的客户端和服务器两者之间进行中转，使双方保持安全连接的应用程序。
4. CDN（Content Delivery Network，内容分发网络）

    e.g. 上海的用户请求一张图，先由合适的CDN节点响应。节点缓存命中就直接返回，没缓存或需要重新验证时再去源站取，叫**回源**。

    - URL后面加 `?xx` 能不能绕过缓存？看CDN算缓存key时包不包含这个参数。若包含，每次都加新时间戳，缓存就很难命中。
    - 浏览器到CDN、CDN回源，两段都要配HTTPS，才能全程加密。
5. UDP（User Datagram Protocol，用户数据报协议）

    e.g. 连发两条消息，接收方怎么区分？UDP保留每条报文的边界，收到一条就是一条。TCP只提供连续的字节流，应用得自己约定长度或分隔符。

    | 区别 | TCP | UDP |
    | --- | --- | --- |
    | 连接 | 先三次握手，点对点 | 发数据前不用握手，可一对多 |
    | 交付 | 可靠、按序的字节流 | 尽力交付，可能丢失、重复、乱序 |
    | 流量控制、拥塞控制 | 协议提供 | UDP本身不提供，上层按需处理 |
    | 首部 | 至少20字节 | 8字节 |
    | 一问一答 | 包数还跟分段、确认、重传等有关 | 若各用一个数据报，就是两个 |

    视频通话里，上一帧过了播放时间，补回来也没用。这类场景常基于UDP，自己决定哪些数据值得重传。需要可靠、有序传输时，优先考虑TCP。

    >`ping` 通常发ICMP回显请求。能ping通，只说明收到了回显应答，不能据此判断某个TCP或UDP端口可用。

### 特殊的IP地址
1. `127.x.x.x`

    本地环回地址，主要用于测试或网络管理/路由更新，比物理接口稳定。

    - `127.0.0.1`

        只要使用这个地址发送数据，则数据包不会出现在网络传输过程中。
2. `10.x.x.x`、`172.16.x.x～172.31.x.x`、`192.168.x.x`

    私网地址，不与外网相连。
3. `255.255.255.255`

    广播地址（向网关获取本机IP地址）。
4. `0.0.0.0`

    源IP地址，发生在当设备启动时但又不知道自己IP地址的情况下。路由表中无法查询的包都将送至全零网络的路由。
