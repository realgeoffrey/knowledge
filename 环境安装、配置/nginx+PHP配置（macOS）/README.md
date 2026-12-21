### nginx+PHP配置（macOS）

>以下以 Homebrew 安装的 nginx 和 PHP 为例。macOS 从 Monterey（12）起不再预装 PHP。[PHP 手册](https://www.php.net/manual/en/install.macosx.bundled.php)

1. 安装 nginx 和 PHP，PHP-FPM 随 Homebrew 的 `php` 软件包提供。

    ```shell
    brew install nginx php
    brew --prefix        # 配置文件位于此前缀下的 etc/nginx/nginx.conf
    brew --prefix nginx  # nginx 安装位置
    ```
2. 核对 PHP-FPM 监听地址

    看 `$(brew --prefix)/etc/php/主版本.次版本/php-fpm.d/www.conf` 的 `listen`，跟 nginx 的 `fastcgi_pass` 对齐。下例用 `127.0.0.1:9000`，若改用 Unix 套接字，nginx 对应写 `unix:/路径`。

    `brew services start php` 启动，`brew services list` 看状态，`brew services stop php` 停止。修改已运行的 PHP-FPM 的 `www.conf` 后用 `brew services restart php`，只重载 nginx 不会让 PHP-FPM 更换监听地址。
3. nginx

    1. 配置nginx

        1. `vi "$(brew --prefix)/etc/nginx/nginx.conf"`：

            ```text
            worker_processes  1;

            error_log  /tmp/nginx_error.log;

            events {
                worker_connections  1024;
            }

            http {
                include       mime.types;
                default_type  application/octet-stream;

                sendfile        on;

                keepalive_timeout  65;

                server {
                    listen       127.0.0.1:8080;
                    server_name  localhost;
                    root 文件夹路径;     # 如：/Users/Geoffrey/www

                    location / {
                        index index.php index.html index.htm;
                        try_files $uri $uri/ =404;
                        #try_files $uri $uri/ /index.php?$query_string;
                    }

                    location ~* \.php$ {
                        try_files $uri =404;
                        include fastcgi_params;
                        fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
                        fastcgi_pass 127.0.0.1:9000;
                    }

                    error_page   500 502 503 504  /50x.html;
                    location = /50x.html {
                        root   html;
                    }
                }

                include servers/*.conf;
            }
            ```
        2. `vi "$(brew --prefix)/etc/nginx/servers/域名.conf"`：

            1. 静态文件虚拟主机。若还要运行 PHP，将 `root` 放到 `server` 层，在 `location /` 添加 `index index.php index.html index.htm;`，并用上例的 PHP 处理块替换下面返回 404 的规则。这样访问 `/` 时会优先查找 `index.php`。

                ```text
                # servers/域名1.conf

                server {
                    listen       127.0.0.1:8080;
                    server_name  域名1;

                    location / {
                        root 文件夹路径;     # 如：/Users/Geoffrey/www/dev.me
                    }
                    location ~* \.php$ { return 404; }
                }
                ```
            2. 代理转发

                ```text
                # servers/域名2.conf

                server {
                    listen       127.0.0.1:8080;
                    server_name  域名2;

                    location / {
                        proxy_pass http://域名3:端口号;
                    }

                }
                ```
    2. 启动nginx

        - 本机调试用 `127.0.0.1:8080`。只写 `listen 8080;` 会监听所有 IPv4 接口，`server_name localhost;` 只管匹配站点。
        - 局域网联调，只给要共享的站点加 `listen 电脑的局域网IP:8080;`。防火墙只放行测试设备，客户端按[目录页](../README.md)设置 hosts。
        - `nginx -t` 检查配置位置和语法，通过后 `brew services start nginx`。重载用 `nginx -t && nginx -s reload`，停止用 `brew services stop nginx`。
4. 绑定 hosts，验证页面

    1. `sudo vi /etc/hosts` 加 `127.0.0.1 域名`，访问 `http://域名:8080/`。
    2. 默认站点的 `root` 目录下建 `check.php`，写 `<?php echo 'PHP OK';`。访问 `http://localhost:8080/check.php` 应只显示 `PHP OK`。验证完删掉这个文件。

- 静态页面能打开，`check.php` 返回 502？先看上面配置的 `/tmp/nginx_error.log`。连不上上游，核对 PHP-FPM 是否运行、`listen` 和 `fastcgi_pass` 是否一致。返回 404，则先检查所访问站点的 `root` 下有没有 `check.php`，nginx 的 `try_files` 会先检查这个文件。
