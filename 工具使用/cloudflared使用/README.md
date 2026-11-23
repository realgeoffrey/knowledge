### cloudflared使用

用 cloudflared 临时分享本地网页。先在本机打开页面，确认要演示的功能能跑通。Quick Tunnel 不支持 SSE，页面能打开也不代表依赖 SSE 的流式回复能正常显示。

>```shell
># macOS 首次使用，先安装：
>brew install cloudflared
>```

1. 选择分享方式

    保持本地服务运行，另开一个终端窗口。将命令中的 `8080` 换成实际端口，**以下两条命令只运行一条**。

    > 隧道会转发整个端口下的请求。分享前，请确认该端口上的其他页面和接口也可以让访客访问。

    1. 公开分享

        任何拿到链接的人都能访问。

        ```shell
        cloudflared tunnel --url http://127.0.0.1:8080
        ```

    2. 邮箱验证

        先用 `cloudflared --version` 检查版本。`--allowed-mail` 需要 **2026.9.2 或更高版本**。Homebrew 安装的旧版可用 `brew upgrade cloudflared` 升级。需要限制访问时，别去掉这个参数改成公开分享。

        将 `alice@example.com` 换成访客的邮箱。

        ```shell
        cloudflared tunnel --url http://127.0.0.1:8080 --allowed-mail 'alice@example.com'
        ```

        - 按需选择下表中的写法，替换 `--allowed-mail` 后的值。多个邮箱或域名用英文逗号分隔；保留单引号，避免 `*` 被终端展开。

            | 允许谁访问 | `--allowed-mail` 后的值 |
            | --- | --- |
            | 指定一人 | `'alice@example.com'` |
            | 指定多人 | `'alice@example.com,bob@example.com'` |
            | 同一邮箱域的所有人 | `'*@example.com'` |
            | 两个邮箱域的所有人 | `'*@example.com,*@example.org'` |
            | 一个邮箱域加一位访客 | `'*@example.com,bob@example.org'` |

            - 使用时注意：

                1. **子域名需单独列出。** `*@example.com` 不包含 `@dev.example.com`，要同时允许两者，写成 `'*@example.com,*@dev.example.com'`。
                2. **通配符只能替代整个用户名。** 唯一支持的通配写法是 `*@域名`，其中 `*` 必须独占 `@` 前的全部内容。
                3. **非公开分享建议逐个列出邮箱。** 写成 `*@qq.com` 时，任何拿到链接的 QQ 邮箱用户都能通过验证。

                - 以下写法不支持：

                    | ❌写法 | 原因 |
                    | --- | --- |
                    | `'abc*@example.com'` | `*` 不能只替代用户名的一部分，无法匹配 `abcdef@example.com` |
                    | `'*@*.example.com'` | 不支持对域名使用通配符 |
                    | `'*@*'` | 不支持完全通配 |
                    | 正则表达式 | 不支持 |

                    以上写法不会按预期生效，访客将无法通过验证。
2. 分享链接

    1. 从终端输出中复制以 `.trycloudflare.com` 结尾的临时 HTTPS 地址。如果要分享的是子路径（如本地访问地址为 `http://127.0.0.1:8080/album`），在生成的地址后追加 `/album`。
    2. 先用浏览器无痕窗口打开完整链接。选择邮箱验证时，确认没登录的访客会先看到验证页，再把链接发给访客。访客输入获准的邮箱和邮件中的一次性验证码即可访问，无需注册 Cloudflare 账号。
3. 停止分享或更换名单

    分享期间请保持本地服务和 cloudflared 运行。结束分享时，在运行 cloudflared 的终端窗口按 `Ctrl+C`，旧链接随即失效。

    如需更换访客名单，请先停止分享，修改 `--allowed-mail` 后重新运行，再将**新链接**发给访客。
