# 服务端相关

## 目录
1. [接口契约与分层](#接口契约与分层)
1. [前端与服务端配合细节](#前端与服务端配合细节)
1. [服务器日志查看](#服务器日志查看)
1. [接口错误排查](#接口错误排查)
1. [后端导出文件到浏览器（如：excel）](#后端导出文件到浏览器如excel)

---
### 接口契约与分层

会写页面后，顺着请求往后追。数据写到哪？能再读出来吗？没权限能拦住吗？换台机器还能跑吗？哪一步说不清就补哪一步。

1. **接口怎么约？** 写路径、方法、鉴权、字段和错误码。给一组请求和响应，更容易发现对空值、枚举、重复提交的理解不同。
1. **谁来校验？** 页面只做即时反馈。客户端不可信，入口验格式、身份和访问范围，Service 验业务状态和权限，数据库保唯一性和引用完整性。
1. **超时能重试吗？** 超时也可能已经写入。同一次创建重试时复用幂等键，服务端按调用方、操作和键去重，核对参数再返回原结果。把余额加 1，盲目重试可能加两次。禁用按钮只能少点几次。
1. **幂等就不会覆盖别人的修改吗？** 你把数量改成 10，别人又改成 12。你的旧请求重发一次，数量可能退回 10。要保住别人的修改，提交时带上读到的版本号，服务端校验版本再更新。
1. **旧页面还能用吗？** 昨天打开的页面今天仍会发请求。加字段看旧调用方能否忽略，加枚举看有没有兜底。改含义先让新旧读写共存，迁移后核对数据和调用流量，再撤旧路径。
1. **怎么查错？** 稳定错误码给程序和日志，文案给用户，内部异常别原样返回。跨服务和后台任务用同一个关联 ID。

### 前端与服务端配合细节
1. 开发方式

    1. **并行优先**　一起定接口，后端出文档。前端按文档 mock 或调用后端的 mock API，真实接口就绪就关 mock。
    2. **串行**　后端提前一个版本交付 API 和文档。
    3. **一个人写两端**　定契约 → 跑通后端最小接口 → 前端对接 → 联调 CORS、Cookie / Token、代理、环境变量。纯展示可先 mock，验收用真实接口。改字段要改两端，查全其他引用。
2. 分页加载、滚动加载

    >[分页加载在线mock](./分页加载在线mock.md)

    1. **跳到第 N 页**　用页码或偏移量。首页是 1，每页 10 条，第 3 页就跳过 20 条，`offset = (current - 1) * pageSize`。
        - `total` 是筛选后的总条数，能算总页数、判断越界。`hasNext` 只回答还有没有下一页。
        - `<el-table>` 带展开行或 `children` 时，`<el-pagination>` 的 `total` 通常只算父行，跟第一层数组对齐。
    2. **接着取下一批**　一般从已知游标续取。
        - 普通列表由前端保存上次返回的游标，下次原样带回。换排序或筛选条件就重置列表和游标，给这轮查询一个新编号。旧请求晚回来，编号不符就丢弃，别把两个列表拼到一起。
        - 推荐流要排除推过的内容或「不感兴趣」的项目，可让后端用 Redis 按用户或 session 记进度。若发出响应就推进进度，断网重试可能跳过一批。要支持重试，可让同一请求编号取回同一批结果。

    >- 若用分页加载的服务端接口实现滚动加载
    >
    >    1. 前面插入或删除一条，偏移量就可能错位，导致重读或漏读。按 `created_at, id` 等确定顺序，用这组键做游标就不怕偏移移动，但排序键本身变化仍会影响结果。
    >    2. <details>
    >
    >        <summary>前端也可以给页码分页封装一个无参数的「加载更多」方法，在方法内部维护进度</summary>
    >
    >        请求页码独立于已展示的条数。接口返回 `hasNext`，成功后才推进页码。失败时保留原页码，供用户重试。这里 `items` 是 ID 数组，`Set` 能直接去重。若返回对象，两个对象即使 ID 相同也可能是不同引用，要按 ID 合并。
    >
    >        ```js
    >        let arr = [] // 已展示的 ID
    >        const size = 10
    >        let nextPage = 1
    >        let hasNext = true
    >        let pending = null
    >
    >        // 模拟页码接口。接入实际接口时替换该函数。
    >        async function requestPage(page, pageSize) {
    >          const total = 111
    >          const start = (page - 1) * pageSize
    >          const count = Math.max(0, Math.min(pageSize, total - start))
    >          return {
    >            items: Array.from({ length: count }, (_, i) => start + i + 1),
    >            hasNext: start + count < total,
    >          }
    >        }
    >
    >        async function loadMore() {
    >          if (pending) return pending
    >          if (!hasNext) return arr
    >
    >          pending = requestPage(nextPage, size)
    >            .then(page => {
    >              arr = [...new Set([...arr, ...page.items])]
    >              hasNext = page.hasNext
    >              nextPage += 1
    >              return arr
    >            })
    >            .finally(() => { pending = null })
    >          return pending
    >        }
    >
    >        loadMore().then(console.log, console.error)
    >        ```
    >        </details>
3. 服务端文档要求

    API 文档要区分必填、可选和可为 `null`。必填字段必须出现；可选字段可以省略。空字符串 `""`、空数组 `[]`、空对象 `{}`、`null` 各有含义，按字段类型和契约返回。
4. 扁平化的需要

    不同接口返回同一类对象，尽量统一 ID 的类型和同名字段的含义（如：[normalizr](https://github.com/paularmstrong/normalizr)）。

    <details>
    <summary>前端扁平化存数据。按类别分 store，按 ID 存对象，另用数组记展示顺序。</summary>

    e.g. 热门和最新列表都有同一篇文章。文章内容只存一份，两份列表各记自己的顺序。后面的请求只返回了部分字段，就合并已返回的字段。若接口返回完整快照，已删除的字段也要同步移除。

    ```js
    // articles的store（内聚）
    const articles = {}
    articles.all = Object.create(null)  // 按 ID 存文章内容
    articles.hot = {  // 热门列表
      sequence: [], // 按展示顺序保存文章 ID
      hasMore: true // 是否继续请求
    }
    articles.new = {  // 最新列表
      sequence: [], // 按展示顺序保存文章 ID
      hasMore: true // 是否继续请求
    }
    articles.flattenData = (data) => { // 扁平化数据：把单项数据全部保存在同一个地方
      articles.all[data.id] = { ...articles.all[data.id], ...data }
    }
    articles.changeSequence = (data) => { // 写入某业务的展示顺序
      const list = articles[data.category]

      if (data.refresh) {
        list.sequence = data.sequence
      } else {
        list.sequence = [...new Set(list.sequence.concat(data.sequence))] // 跨页重复 id 保留首次展示位置
      }
    }


    // 返回的数据里有文章和用户，这里只演示文章
    function handleData (arr, category) {  // 处理数据
      articles.changeSequence({  // 写入对应列表的展示顺序
        category: category,
        refresh: false,
        sequence: arr.map((data) => {
          articles.flattenData(data.articles)

          return data.articles.id  // 返回articles的id用于保存顺序
        })
      })

      console.log(category, JSON.parse(JSON.stringify(articles)))  // 打印
    }

    // 针对articles.hot的第一次请求
    const data1 = [
      { articles: { id: '1', data: 'articles第一个数据' }, users: { id: 'a', data: 'users第I个数据' } },
      { articles: { id: '20', data: 'articles第二个数据' }, users: { id: 'b', data: 'users第II个数据' } },
      { articles: { id: '300', data: 'articles第三个数据' }, users: { id: 'c', data: 'users第III个数据' } },
      { articles: { id: '4000', data: 'articles第四个数据' }, users: { id: 'd', data: 'users第IV个数据' } }
    ]
    handleData(data1, 'hot')

    // 针对articles.hot的第二次请求
    const data2 = [
      { articles: { id: '5000', data: 'articles第五个数据' }, users: { id: 'E', data: 'users第V个数据' } },
      { articles: { id: '600', data: 'articles第六个数据' }, users: { id: 'F', data: 'users第VI个数据' } },
      { articles: { id: '70', data: 'articles第七个数据' }, users: { id: 'G', data: 'users第VII个数据' } },
      { articles: { id: '8', data: 'articles第八个数据' }, users: { id: 'H', data: 'users第VIII个数据' } },
      { articles: { id: '1', data: 'articles第一的覆盖内容' }, users: { id: 'a', data: 'users第I个的覆盖内容' } }
    ]
    handleData(data2, 'hot')

    // 针对articles.new的第一次请求
    const data3 = [
      { articles: { id: '5000', data: 'articles第五的覆盖内容' }, users: { id: 'E', data: 'users第V的覆盖内容' } },
      { articles: { id: '8', data: 'articles第八的覆盖内容' }, users: { id: 'H', data: 'users第VIII的覆盖内容' } },
      { articles: { id: '300', data: 'articles第三的覆盖内容' }, users: { id: 'c', data: 'users第III的覆盖内容' } },
      { articles: { id: '20', data: 'articles第二的覆盖内容' }, users: { id: 'b', data: 'users第II的覆盖内容' } }
    ]
    handleData(data3, 'new')

    console.log(articles.hot.sequence.length, articles.new.sequence.length) // 8 4
    console.log(articles.all['5000'].data) // articles第五的覆盖内容
    ```
    </details>
5. 接口请求失败：幂等操作遇到暂时性故障可退避、限次重试；其他写操作先确认结果

    1. 提示用户（针对必要展示的信息）

        让用户知道失败原因并能重新加载。连接中断显示网络错误，资源不存在时才展示 404 状态。

        >需要请求数据的应用都需要设计404和网络错误等容错页面。
    2. 增量加载失败时保留已展示的数据和游标，在列表末尾给出重试入口。只有收到明确的末页标记才展示“没有更多”。
6. 错误展示

    字段错就标到输入框，版本冲突保留草稿，断网后能查写入状态。

    前后端可约定 `application/problem+json`。`type` 稳定区分业务问题，`title`、`detail` 给用户看，`instance` 标识这一次。HTTP 状态码与报文一致，堆栈、SQL 只进有权限的日志。[RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html)
7. 交互很长，后端也没更熟悉需求或给不出整套联调数据时，前端怎么 mock？

    1. **先走主流程**　分阶段弄清需求，跟后端确认几个接口、各传什么。用合成数据给全 `method`、`path` 参数、`query`、`request body` 和成功、失败的 `response body`。共享日志去掉令牌、个人信息和生产请求正文。
    2. **只换请求层**　页面照常调真实请求方法，mock 只换网络层或 service。开关集中到配置文件，开发、测试环境按需开启，生产环境别让 URL 参数切到 mock。通用配置管 HTTP 错误、耗时、慢请求和超时概率，业务失败写在对应接口里。
    3. **能稳定复现**　平时可固定 500ms。回归时直接指定「第一次响应晚于第二次」或「写入后丢了响应」，别碰运气。
    4. **按页面补数据**
        - 分页试空列表、1 条、刚好一页、超过一页，覆盖首、中、末页和无下一页。
        - 字段试空值、长文本、特殊字符、XSS 字符串、中英混排、超大数、小数精度、负数、0 和跨日、月、年、时区。
        - 枚举全走一遍，检查状态变化前、中、后，含不可操作和空状态。
        - 接口会返回、页面不该依赖的字段填 `__MOCK_UNUSED_FIELD__`。能看到这个值，或它影响了逻辑，就得查前端。

### 服务器日志查看
>可在物理机、VPS、Docker 容器或 Kubernetes 集群中查看日志。

1. HTTP Server日志

    1. nginx

        1. `nginx -t` 检查配置；`nginx -T` 同时输出主配置和包含的配置文件，按运行实例使用相同的 `-c` 参数；
        2. 根据配置文件查找日志存放地点（`access_log`、`error_log`）；
        3. 查看日志文件。
2. 服务端应用程序日志

    1. pm2

        1. `pm2 list`获得进程列表；
        2. `pm2 info 「进程id或name」`获取进程信息；
        3. `pm2 logs 「进程id或name」`查看进程日志。
    2. Docker

        1. `docker ps`获取容器信息；
        2. `docker logs -f --tail 「数字」 「容器ID」`查看Docker日志。
    3. Kubernetes

        1. `kubectl get namespace`查看所有命名空间；
        2. `kubectl get pod -n 「namespace名字」 | grep 「筛选关键字」`查看所有某命名空间的pod；
        3. `kubectl logs 「pod名字」 -n 「namespace名字」 -c 「container名字」 -f --tail 「数字」`查看pod日志。

### 接口错误排查
顺着请求链路排查：域名 -（DNS -> 服务器地址） -> HTTP Server（如：nginx、Apache Tomcat） -> 服务端应用程序（逻辑、IO）。

- 出错维度、链路：

    1. 判断是否发送到指定服务器地址

        如：域名解析、网络问题、本机的hosts/DNS（缓存）。
    2. 已发送到指定服务器地址，查看出错位置的**日志**

        1. HTTP server错误

            如：nginx日志。
        2. 服务端应用程序错误

            如：Node.js、Golang跑的服务端程序日志。
        3. 运维相关问题

            如：磁盘满了、硬盘坏了、数据库出问题、其他各种问题的信息。

1. 前端查错

    1. 控制台报 CORS 错误，先看 Network 里发了哪些请求。`OPTIONS` 预检没通过，浏览器不会发这次实际请求。实际请求已发出，只是脚本读不到响应时，服务端可能已写入。重试前先核对写入结果。
    2. 根据HTTP Response查询

        1. Headers
        2. Body

            1. 根据错误信息去匹配API文档给出的类型错误。
            2. nginx 标记可作为线索；结合代理和上游日志判断错误由哪一层产生。

                ><details>
                ><summary>e.g.</summary>
                >
                >```html
                ><html>
                ><head><title>413 Request Entity Too Large</title></head>
                ><body>
                ><center><h1>413 Request Entity Too Large</h1></center>
                ><hr><center>nginx/1.19.0</center>
                ></body>
                ></html>
                >```
                ></details>
2. 服务端查错

    >若有错误信息，则方便直接定位出错点；若没有错误信息，则需要顺着链路查询。

    1. [查看服务器日志](#服务器日志查看)
    2. 进入服务器或容器内：

        1. 在宿主机 `curl` 已发布的宿主机端口，确认端口映射和容器服务是否可达。
        2. 进入容器内，`curl` 依赖的 API，确认从该容器的网络环境能否访问。
        3. 在宿主机或容器内通用查询：

            1. [查看端口、网络连接和进程](../../工具使用/命令行备忘/README.md#查看端口网络连接和进程)
            2. [查看磁盘空间占用](../../工具使用/命令行备忘/README.md#查看磁盘空间占用)

    - 日志平台截断了异常，就按请求 ID、实例和时间段查原始日志。要复现扣款、发消息等有副作用的操作，用隔离环境和测试数据。

### 后端导出文件到浏览器（如：excel）
1. 后端边生成边下载

    后端分批读取数据，边生成边写入 HTTP 响应，设置正确的 `Content-Type` 和 `Content-Disposition: attachment`。

    >逐批处理可控制服务端内存。大文件要确认生成库支持流式写入，并考虑慢客户端下载时的背压、代理缓冲与超时。前端若用 `await response.blob()`，要等响应体全部读完才拿到文件。能直接下载时，可让浏览器处理附件。

    >文件名有中文，用 `filename` 给出英文备用名，`filename*` 传 UTF-8 编码后的文件名，如 `Content-Disposition: attachment; filename="orders.xlsx"; filename*=UTF-8''%E8%AE%A2%E5%8D%95.xlsx`。跨域用脚本读取这个头时，服务端还要通过 `Access-Control-Expose-Headers` 暴露 `Content-Disposition`。
2. 生成后放到对象存储

    按权限生成报表，上传到 OSS（Object Storage Service）等对象存储的私有空间。下载时再核权限，返回短期签名链接。链接转发后，别人也能在有效期内下载。每次都要验身份，就让后端鉴权后再传文件。

    >可以提前生成、留底，直接从云存储下载能减轻服务端压力，但有费用。复用前核对租户、数据权限和筛选条件。两位店长选同一天，也不能共用跨店报表。敏感报表别进 CDN 共享缓存。
3. 浏览器生成文件

    前端取回 JSON，在浏览器里生成文件。

    >数据少时，前端自己定格式，后端省事。每次都得重新取 JSON 再生成，速度看接口和浏览器性能。
