# 环境安装、配置

## 目录
1. [nginx环境配置（Windows）](nginx环境配置（Windows）/README.md)
1. [nginx+PHP配置（macOS）](nginx+PHP配置（macOS）/README.md)

1. <details>

    <summary>其他（多为历史环境记录，使用前需确认系统版本仍受支持）</summary>

    1. [WAMP环境配置（Windows）](WAMP环境配置（Windows）/README.md)
    1. [LAMP环境配置（CentOS7.0）](LAMP环境配置（CentOS7.0）/README.md)
    1. [Laravel框架配置+LNMP环境配置（Ubuntu15.04）](Laravel框架配置+LNMP环境配置（Ubuntu15.04）/README.md)
    1. [SVN环境配置（CentOS）](SVN环境配置（CentOS）/README.md)
    1. [Vagrant环境配置](Vagrant环境配置/README.md)
    </details>

---

><details>
><summary>其他机器如何通过 hosts 访问电脑 A 上的本地站点？</summary>
>
>1. 电脑 A 上，nginx 监听局域网 IP 和端口，用 `server_name 域名B;` 匹配站点。防火墙放行测试机器对该端口的访问。
>2. 客户端的 hosts 写 `电脑A的局域网IP 域名B`。如果 A 自己也要访问，同样指向监听地址。nginx 也监听回环接口时，A 才可以填 `127.0.0.1`。
>3. hosts 只管 IP，端口写在地址里。80 用 `http://域名B/`，8080 用 `http://域名B:8080/`。
>4. 能访问 IP 却打开了另一个站点？nginx 先按监听地址和端口选一组站点，再按请求里的 `Host` 匹配 `server_name`。直接用 IP 访问，通常会落到这组站点的默认站点。验证域名配置时用域名访问。
></details>
