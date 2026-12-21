### [whistle](https://github.com/avwo/whistle)使用
Whistle 用规则匹配经过代理的请求，再按规则处理。e.g. 同一个页面，测试环境和本机表现不一样，先看两次请求命中了哪些规则。[官方快速上手](https://wproxy.org/docs/getting-started.html)

>开始前记下测试设备原来的代理设置。结束时停用临时规则、恢复代理，移除仅供这次测试的证书信任。导出会话前检查 URL、Cookie、授权头和正文里的敏感信息。

1. 启动

    ```shell
    whistle run     # 前台启动

    whistle start   # 后台启动
    whistle stop    # 后台停止
    whistle restart # 后台重启
    whistle status  # 后台运行信息展示

    # w2是whistle命令的简写

    # 启动参数示例：指定端口（默认 8899）和请求超时（毫秒）
    w2 start -p 8899 -t 30000
    ```
    启动后，将测试浏览器的 HTTP 代理指向运行 Whistle 的主机和端口；本机调试默认使用 `127.0.0.1:8899`。
2. 配置原则

    1. 相同协议规则的默认优先级从上到下，即前面的规则优先级匹配高于后面。

    2. 当同一请求同时匹配 `host` 和 `proxy` 时，默认只有 `host` 生效。[proxy 规则说明](https://wproxy.org/docs/rules/proxy.html)
    3. 部分相同协议会匹配及合并所有可以匹配的规则。
    4. 建议：

        ```text
        127.0.0.1 xxx.com/dev node.xxx.com/dev xxx.com/node/dev

        proxy://127.0.0.1:12639 xxx.com/gtimg/

        htmlPrepend://路径 xxx.com

        10.175.102.200 xxx.com excludeFilter://*/gtimg/

        proxy://127.0.0.1:12639?host=9.68.155.53 xxx.com

        # 因为优先级的原因，若要低优先级的先匹配，则可以把高优先级的规则改为与低优先级一致的规则
        proxy://127.0.0.1:12639?host=9.97.141.32 xxx.com/proxy?g_tk
        # 127.0.0.1 xxx.com # host优先级高于proxy，此行规则会优先于上一行
        proxy://127.0.0.1:12639?host=127.0.0.1 xxx.com # 同一种规则，越上面的越优先
        ```
3. **Rules**

    >`#`为注释符号。

    1. 设置hosts、代理转发

        ```text
        # 不带IP地址
        请求域名 host://指向域名

        # 带IP地址（IP地址均为指向地址）
        请求域名 指向的IP地址:端口号
        指向的IP地址:端口号 请求域名
        ```

        ```text
        # 访问 127.0.0.1 转发到 10.172.26.172
        host://10.172.26.172 127.0.0.1

        # 访问 localhost 转发到 10.172.26.172
        host://10.172.26.172 localhost

        # SwitchyOmega 的 不代理的地址列表 需要设置 <-loopback> 才能代理 127.0.0.1 和 localhost
        # 手机浏览器暂时没有找到能代理 127.0.0.1 和 localhost 的方式
        ```
    2. 代理转发

        ```text
        URL proxy://127.0.0.1:「端口号」?host=「IP地址」    # URL通过 本地映射「端口号」的应用 去转发「IP地址」
        ```
    3. 本地替换

        >“本地”指运行 Whistle 的那台电脑。下文以 macOS 的 `/Users/用户名/` 为例，Linux 常见的是 `/home/用户名/`，按文件实际的绝对路径填写。

        ```text
        URL file:///Users/username/test  # macOS
        URL file:///home/username/test   # Linux
        URL file://E:\xx\test            # Windows的路径分隔符可以用 \ 或者 /
        ```

        1. 若文件替换之后，还需要解决CORS问题，则增加resCors协议：

            ```text
            URL file:///Users/username/test
            URL resCors://{变量名1}
            ```

            Values 添加变量名1，填入测试页面的实际来源：

            ```text
            origin: https://app.example.com
            ```
    4. 往`content-type`为`html`的响应内容的前面或后面添加文本内容

        ```text
        URL htmlPrepend://文件路径
        URL htmlAppend://文件路径
        ```
    5. 在页面**末尾**注入内容HTML、JS、CSS内容

        ```text
        # macOS
        URL html:///Users/xxx/test/test.html
        URL js:///Users/xxx/test/test.js
        URL css:///Users/xxx/test/test.css

        # Windows的路径分隔符可以用 \ 或者 /
        URL html://E:\xx\test\test.html
        URL js://E:\xx\test\test.js
        URL css://E:\xx\test\test.css
        ```
    6. 在响应的body**开头**或**末尾**注入HTML内容（可以注入`<script>`、`<link>`）

        >因为是插入至响应的body，因此URL要具体到某一个html文件才行，否则会导致所有请求都添加一遍HTML内容。

        1. 开头

            ```text
            URL resPrepend://{变量名}
            ```
        2. 末尾

            ```text
            URL resAppend://{变量名}
            ```

        在**Values**设置的`变量名`为HTML内容，可以写入：HTML文本、`<script>`作为JS、`<link>`作为CSS。

        >外部脚本的地址需要能从测试设备访问；手机上的 localhost 指手机本身。

        ><details>
        ><summary>e.g.</summary>
        >
        >```html
        ><!--在Values中写入vconsole-->
        ><script src="//res.wx.qq.com/mmbizwap/zh_CN/htmledition/js/vconsole/3.0.0/vconsole.min.js"></script>
        ><script>new VConsole()</script>
        >
        ><!--在Values中写入eruda-->
        ><script src="//cdn.jsdelivr.net/npm/eruda"></script>
        ><script>eruda.init()</script>
        >
        ><!--在Values中写入style-->
        ><style>
        >a {color: red;}
        ></style>
        >
        ><!--在Values中写入HTML内容-->
        ><p>这是whistle插入内容</p>
        >```
        ></details>
    7. log信息

        1. 获取页面的`console`和错误信息

            ```text
            URL log://
            ```
        2. 加载完毕后运行脚本（并且获取页面的`console`和错误信息）

            ```text
            # 在Values设置的'变量名'作为加载完成后输出的JS内容
            URL log://{变量名}

            # 本地JS脚本
            URL log://E:\xx\test\test.js
            URL log:///Users/xxx/test/test.js
            ```
    8. **Weinre**查看页面结构

        ```text
        域名 weinre://任意值做为id
        ```
    9. excludeFilter

        前面的规则，排除一下路径。

        ```text
        URL 匹配规则 excludeFilter://*/xx/xxx/  # 匹配的规则，排除后面的路径
        ```
    10. resType

        修改响应头的`content-type`（[MIME类型](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Basics_of_HTTP/MIME_types)）。

        ```text
        URL resType://「text/plain、text/html、image/png、等」
        ```
    11. ignore

        忽略指定协议的匹配规则。

        ```text
        pattern ignore://protocol1|protocol2|protocolN

        // 忽略所有规则
        pattern ignore://*
        ```

    - 所有协议均支持以下[匹配模式](https://wproxy.org/docs/rules/pattern.html)

        1. 域名（端口号、请求协议）
        2. 路径
        3. 正则

            `/reg/`或`/reg/i`

            >支持所有情况。
        4. 精确匹配（`$`开头）
        5. 通配符匹配（`^`、`$`、`*`）

            1. 通配域名匹配：

                ```test
                # 匹配二级域名以 .com 结尾的所有url，如: test.com, abc.com，但不包含 *.xxx.com
                *.com file:///Users/xxx/test
                //*.com file:///Users/xxx/test

                # 匹配 test.com 的子域名，不包括 test.com
                # 也不包括诸如 *.xxx.test.com 的四级域名，只能包含: a.test.com，www.test.com 等test.com的三级域名
                *.test.com file:///Users/xxx/test
                //*.test.com file:///Users/xxx/test

                # 如果要配置所有子域名生效，可以使用 **
                **.com file:///Users/xxx/test
                **.test.com file:///Users/xxx/test
                ```

4. **Values**

    配置resPrepend、log等协议中添加的`{变量名}`的HTML内容或JS脚本。

    - [操作值](https://wproxy.org/docs/rules/operation.html)

        1. 可以内嵌多行操作值

            1. 这种内嵌值位置可以在Rules里面任意放置，格式如下：

                `` ``` 「keyName」 ``

                `content`

                `` ``` ``
            2. 这样可以在Rules里面的任意位置引用该内容：

                ```text
                pattern protocol://{「keyName」}
                ```
5. **Network**

    查看右边`log->console`抓取的页面console信息（需要设置**Rules**的log协议）。

- HTTPS 抓包：在 Whistle 的 HTTPS 对话框下载当前实例的根证书，并在测试客户端安装、信任。打开 `Enable HTTPS (Capture Tunnel Traffic)` 后，可查看通过代理的 HTTPS 请求。本地开发服务若仅支持 HTTP，还需要将测试域名的 HTTPS 请求映射到该 HTTP 服务。[HTTPS 对话框](https://wproxy.org/docs/gui/https.html)
