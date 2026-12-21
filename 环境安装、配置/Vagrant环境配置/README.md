### Vagrant环境配置

1. 从官网安装 [Vagrant](https://developer.hashicorp.com/vagrant/install) 和与该版本兼容的 [VirtualBox](https://developer.hashicorp.com/vagrant/docs/providers/virtualbox)。以下示例使用 Linux 客户机。
2. 选择 Vagrant Box：

    - 在 [HCP Vagrant Registry](https://portal.cloud.hashicorp.com/vagrant/discover) 选择支持 VirtualBox 且与主机 CPU 架构匹配的 box，记下发布者、名称和版本。
    - 维护旧的 PuPHPet 项目时，使用项目已有的 Vagrantfile 和配套脚本。
3. 创建配置文件 **Vagrantfile**

    在主机进入空项目目录，换上选好的 `发布者/名称`。这一步只生成 Vagrantfile，首次启动才按需下载 box。

    ```shell
    vagrant init 发布者/名称
    ```

4. 设置端口映射：

    端口、共享目录和主机名都写在 Vagrantfile 的 `Vagrant.configure("2") do |config|` 和对应的 `end` 之间。

    ```ruby
    config.vm.network "forwarded_port", guest: 80, host: 8080, host_ip: "127.0.0.1"
    ```

    主机 8080 要空闲。客户机里还要安装、启动 Web 服务，并让它监听客户机网卡的 80 端口。若只监听客户机里的 `127.0.0.1:80`，从主机访问 `http://127.0.0.1:8080` 转发过来的请求就到不了它。

    局域网联调时，`host_ip` 换成主机的局域网 IP，主机防火墙放行测试设备访问 TCP 8080。其他设备访问 `http://主机局域网IP:8080`。[转发端口文档](https://developer.hashicorp.com/vagrant/docs/networking/forwarded_ports)
5. 设置共享文件夹：

    主机项目目录先建 `shares`。box 已有 Web 服务账户就按实际用户和组选下例。若首次启动才安装服务，先省略 `owner`、`group`，建好账户再补上并执行 `vagrant reload`。

    1. Apache（例如 CentOS 的 `apache` 用户和组）：

        ```ruby
        config.vm.synced_folder "shares", "/srv/shares", owner: "apache", group: "apache"
        ```
    2. Nginx（例如 Ubuntu 的 `www-data` 用户和组）：

        ```ruby
        config.vm.synced_folder "shares", "/srv/shares", owner: "www-data", group: "www-data"
        ```

    >1. 第一个参数是主机共享目录，支持绝对路径（如 `E:/vagrant_ubuntu/shares/`）或相对于项目根目录的路径。
    >2. 第二个参数为客户机里的共享目录的绝对路径。
    >3. `owner` 和 `group` 指定属主和属组，文件与目录的权限取决于共享方式和挂载选项。[共享目录文档](https://developer.hashicorp.com/vagrant/docs/synced-folders/basic_usage)

    >共享目录只负责把主机的文件交给客户机。要从浏览器访问，还得把客户机里的站点根目录指向 `/srv/shares` 下可公开的目录，e.g. `/srv/shares/public`。

    如需设置客户机主机名，在 **Vagrantfile** 中加入：

    ```ruby
    config.vm.hostname = "myCentOS7"
    ```
6. 启动与管理虚拟机

    在主机项目目录执行。首次启动按需下载 box，创建虚拟机，再跑配置好的 provisioner（环境初始化脚本）。

    ```shell
    vagrant up --provider=virtualbox
    ```

    - 改端口、共享目录后，主机执行 `vagrant reload` 重启并应用。初始化脚本也要重跑就加 `--provision`。[reload 文档](https://developer.hashicorp.com/vagrant/docs/cli/reload)
    - 只关机、留磁盘，用 `vagrant halt`，下次 `vagrant up`。
    - 确定要删虚拟机才用 `vagrant destroy`。**先备份只在虚拟机磁盘里的数据**。基础 box 和主机项目文件仍保留。[destroy 文档](https://developer.hashicorp.com/vagrant/docs/cli/destroy)
7. 登录客户机

    在主机项目目录执行 `vagrant ssh`。Windows 的 Vagrant 官方安装包附带 SSH 客户端；若所用终端与它不兼容，请安装适用于该终端的 OpenSSH 客户端。[SSH 文档](https://developer.hashicorp.com/vagrant/docs/cli/ssh)
8. 排查内核更新后 VirtualBox 共享目录挂载失败

    若报错涉及 `vboxsf`，先在客户机确认当前运行的内核及其匹配的内核开发包与编译工具。对于使用 Oracle 安装程序安装 Guest Additions、并提供 `rcvboxadd` 的 Linux 客户机，可在客户机执行：

    ```shell
    sudo rcvboxadd setup
    ```

    若增强包来自发行版，按该发行版的方法修复模块。确认模块构建成功后，回到主机项目目录执行 `vagrant reload`，检查共享目录能否挂载。[Oracle Guest Additions 文档](https://docs.oracle.com/en/virtualization/virtualbox/7.1/user/guestadditions.html)
9. 团队共用环境，在 Vagrantfile 里用 `config.vm.box_version` 固定 box 版本，额外安装步骤写进 provisioner 脚本。两者一起交给团队，在兼容主机上跑 `vagrant up --provider=virtualbox`。
