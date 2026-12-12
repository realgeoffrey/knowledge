# Web服务器

## 目录
1. [NGINX](#nginx)
1. [Caddy](#caddy)

---


- 选型建议

    - **新建静态站或简单反代，自己管公网 HTTPS**，可用 Caddy，默认自动签发、续期证书。
    - **已有 NGINX 模板、面板和部署流程，或需要入口缓存、限流**，可沿用 NGINX，直接用 `proxy_cache`、`limit_req`。
    - **中国大陆部署**，两者备案要求相同。CDN 或云负载均衡已管公网 HTTPS，源站自动续证的好处就小了。

### [NGINX](https://github.com/nginx/nginx)

> 本例使用这台 Mac 上 `/opt/homebrew` 下的 NGINX、已有的 `pages` 目录和本机 `5173` 端口上的服务。命令使用绝对路径，以便和运行实例使用同一套安装。

1. 访问入口

    | 入口 | 用途 |
    | --- | --- |
    | `http://localhost:8088/` | 读取 `/Users/Geoffrey/www/pages/index.html`，其他路径直接读取目录下的对应文件 |
    | `http://127.0.0.1:8088/` | 将请求转发到 `http://127.0.0.1:5173/`，保留请求路径和查询参数 |

    两个入口共用 `8088` 端口，仅监听本机回环地址，NGINX 按请求的 `Host` 选择站点。 [NGINX 请求处理](https://nginx.org/en/docs/http/request_processing.html)

1. 本地配置

    主配置 `/opt/homebrew/etc/nginx/nginx.conf` 的 `http` 块已包含 `include servers/*;`。打开现有的 `app-local.conf`，将内容替换为下方配置。 [Homebrew NGINX](https://formulae.brew.sh/formula/nginx)

    ```sh
    nano /opt/homebrew/etc/nginx/servers/app-local.conf
    ```

    ```nginx
    map $http_upgrade $app_local_connection {
        default upgrade;
        ''      close;
    }

    server {
        listen 127.0.0.1:8088;
        listen [::1]:8088;
        server_name localhost;
        root /Users/Geoffrey/www/pages;
        index index.html;

        location / {
            try_files $uri $uri/ =404;
        }
    }

    server {
        listen 127.0.0.1:8088;
        server_name 127.0.0.1;

        location / {
            proxy_pass http://127.0.0.1:5173;
            proxy_http_version 1.1;
            proxy_set_header Host $http_host;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection $app_local_connection;
        }
    }
    ```

    代理同时转发 WebSocket，供 Vite 热更新使用。 [NGINX WebSocket 代理](https://nginx.org/en/docs/http/websocket.html) [Vite WebSocket 配置](https://vite.dev/config/server-options#server-ws)

1. 重载并验证

    ```sh
    /opt/homebrew/bin/nginx -T 2>&1 \
      | grep -F -e 'nginx:' -e '# configuration file /opt/homebrew/etc/nginx/servers/app-local.conf:'
    ```

    输出确认包含 `app-local.conf`，且 NGINX 已运行时，校验并重载配置。

    ```sh
    /opt/homebrew/bin/nginx -t && /opt/homebrew/bin/nginx -s reload
    ```
1. 启动与停止

    - 执行 `/opt/homebrew/bin/nginx -t && /opt/homebrew/bin/brew services start nginx` 校验配置、启动服务并设置登录自启。
    - 执行 `/opt/homebrew/bin/nginx -t && /opt/homebrew/bin/brew services run nginx` 校验配置并临时启动服务。
    - 执行 `/opt/homebrew/bin/brew services stop nginx` 停止服务并取消登录自启。 [Homebrew 服务命令](https://docs.brew.sh/Manpage#services-subcommand)

### [Caddy](https://github.com/caddyserver/caddy)

>macOS 安装用 `brew install caddy`。

1. JSON 的 `handler` 对应 `http.handlers.*` 模块。 [官方模块清单](https://caddyserver.com/docs/json/apps/http/servers/routes/#handle)

    1. 静态文件

        在当前目录创建 `Caddyfile`，把 `/path/to/site` 改成包含 `index.html` 的目录。

        ```caddyfile
        http://127.0.0.1:8081 {
            bind 127.0.0.1
            root * /path/to/site
            file_server
        }
        ```

        或创建 `caddy.json`

        ```json
        {
            "apps": {
                "http": {
                    "servers": {
                        "site": {
                            "listen": ["127.0.0.1:8081"],
                            "automatic_https": {"skip": ["127.0.0.1"]},
                            "routes": [{
                                "match": [{"host": ["127.0.0.1"]}],
                                "handle": [{"handler": "file_server", "root": "/path/to/site"}]
                            }]
                        }
                    }
                }
            }
        }
        ```
    1. 反向代理

        将 `127.0.0.1:8081` 的请求转给本机 `1234` 端口的 Node.js 服务。与上面的静态站点示例按需二选一。

        ```caddyfile
        http://127.0.0.1:8081 {
            bind 127.0.0.1
            reverse_proxy 127.0.0.1:1234
        }
        ```

        或创建 `caddy.json`

        ```json
        {
            "apps": {
                "http": {
                    "servers": {
                        "site": {
                            "listen": ["127.0.0.1:8081"],
                            "automatic_https": {"skip": ["127.0.0.1"]},
                            "routes": [{
                                "match": [{"host": ["127.0.0.1"]}],
                                "handle": [{
                                    "handler": "reverse_proxy",
                                    "upstreams": [{"dial": "127.0.0.1:1234"}]
                                }]
                            }]
                        }
                    }
                }
            }
        }
        ```

    <details>
    <summary>多个站点共用端口</summary>

    `:2015`、`:443` 默认监听所有网卡。这里的 `localhost`、`127.0.0.1` 只匹配请求的 Host。

    >只给本机用，各站点加 `bind 127.0.0.1`，全局配置也改成 `servers 127.0.0.1:2015`、`servers 127.0.0.1:443`。否则匹配不上，`example`、`main` 两个名字不生效。JSON 配置直接在 `listen` 写全地址。

    ```caddyfile
    {
        servers :2015 {
            name example
        }
        servers :443 {
            name main
        }
    }
    127.0.0.1:2015, localhost:2015 {
        respond "Hello, world!"
    }
    localhost {
        reverse_proxy 127.0.0.1:5173
    }
    127.0.0.1 {
        file_server {
            root /Users/Geoffrey/www/pages
        }
    }
    ```

    or

    ```json
    {
      "apps": {
        "http": {
          "servers": {
            "example": {
              "listen": [":2015"],
              "routes": [
                {
                  "match": [{ "host": ["127.0.0.1", "localhost"] }],
                  "handle": [
                    {
                      "handler": "static_response",
                      "body": "Hello, world!"
                    }
                  ]
                }
              ]
            },
            "main": {
              "listen": [":443"],
              "routes": [
                {
                  "match": [{ "host": ["localhost"] }],
                  "handle": [
                    {
                      "handler": "reverse_proxy",
                      "upstreams": [{ "dial": "127.0.0.1:5173" }]
                    }
                  ]
                },
                {
                  "match": [{ "host": ["127.0.0.1"] }],
                  "handle": [
                    {
                      "handler": "file_server",
                      "root": "/Users/Geoffrey/www/pages"
                    }
                  ]
                }
              ]
            }
          }
        }
      }
    }
    ```
    </details>
1. 常用命令

    ```sh
    caddy help                               # 帮助
    caddy version                            # 版本
    caddy fmt --overwrite Caddyfile          # 格式化 Caddyfile
    caddy validate --config Caddyfile        # 校验配置（或.json类型）
    caddy run --config Caddyfile             # 前台启动，Ctrl+C 退出（或.json类型）
    caddy start --config Caddyfile           # 后台启动，与 run 二选一（或.json类型）
    caddy reload --config Caddyfile          # 平滑重载（或.json类型）
    caddy stop                              # 平滑停止
    caddy adapt --config Caddyfile --pretty   # 将 Caddyfile 转为 JSON 并打印
    ```

    启动后执行 `curl -fsS http://127.0.0.1:8081/`。 [命令文档](https://caddyserver.com/docs/command-line)
