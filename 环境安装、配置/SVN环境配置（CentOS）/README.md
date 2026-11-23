### SVN环境配置（CentOS）

>历史环境记录：CentOS Linux 已停止维护，新环境请使用仍受支持的发行版；SVN 本身仍可用，但新项目也可优先评估 Git。

1. 安装 Subversion（历史命令需要可用的 CentOS 软件源）

    ```shell
    sudo yum install subversion
    ```
2. 创建仓库

    由管理员准备专用的非 root 系统账户，用作仓库所有者并运行 svnserve。确保该账户可写 /home/svn，并以此账户创建两个仓库（目录名尚未使用）：

    ```shell
    umask 077
    svnadmin create /home/svn/one
    svnadmin create /home/svn/two
    ```
    `/home/svn/one` 和 `/home/svn/two` 是服务端的仓库目录。编辑项目文件要用第 6 步检出的工作副本。

3. 配置仓库

    针对每个仓库单独配置，分别修改每个仓库conf目录下面的三个配置文件（**authz**、**passwd**、**svnserve.conf**）
    1. 修改**authz**文件，这个配置文件里面可以设置用户组和用户目录权限

        ```ini
        [groups]
        # harry_and_sally = harry,sally
        # harry_sally_and_joe = harry,sally,&joe
        admin = user1,user2
        # [/foo/bar]
        # harry = rw
        # &joe = r
        # *=
        [/]
        @admin = rw
        *  =
        ```

        >`[groups]` 把 `user1` 和 `user2` 加入 `admin` 组。`[/]` 指当前仓库的根目录，`@admin = rw` 给该组读写权限，`* =` 不给其他用户权限。
    2. 修改**passwd**文件，设置访问当前仓库的用户和密码。将两个占位符分别替换为独立的强密码。该文件保存明文，权限设为 600，由运行 svnserve 的账户持有。

        ```ini
        [users]
        user1 = <user1 的密码>
        user2 = <user2 的密码>
        ```
    3. 修改**svnserve.conf**文件，开启权限控制等功能

        在已有的 `[general]` 节中启用以下配置项，注释说明保留行首的 `#`。

        ```text
        [general]
        ### These options control access to the repository for unauthenticated
        ### and authenticated users.  Valid values are "write", "read",
        ### and "none".
        #匿名访问的权限，可以是read,write,none,默认为read
        anon-access = none
        #使授权用户有写权限
        auth-access = write
        ### The password-db option controls the location of the password
        ### database file.  Unless you specify a path starting with a /,
        ### the file's location is relative to the directory containing
        ### this configuration file.
        ### If SASL is enabled (see below), this file will NOT be used.
        ### Uncomment the line below to use the default password file.
        #密码数据库的路径
        password-db = passwd
        ### The authz-db option controls the location of the authorization
        ### rules for path-based access control.  Unless you specify a path
        ### starting with a /, the file's location is relative to the the
        ### directory containing this file.  If you don't specify an
        ### authz-db, no path-based access control is done.
        ### Uncomment the line below to use the default authorization file.
        #访问控制文件
        authz-db = authz
        ### This option specifies the authentication realm of the repository.
        ### If two repositories have the same authentication realm, they should
        ### have the same password database, and vice versa.  The default realm
        ### is repository's uuid.
        #认证命名空间，subversion会在认证提示里显示，并且作为凭证缓存的关键字
        # 此处保留默认 realm（仓库 UUID），两个仓库各用自己的密码文件。
        ```

        >节名和配置项从行首开始写，避免缩进被当作上一项的续行。
4. 启动和关闭服务

    1. 启动服务

        ```shell
        svnserve -d --foreground -r /home/svn
        ```

        以仓库所有者身份执行，终端保持打开。`-r` 指定两个仓库的父目录，所以访问路径从 `one` 或 `two` 开始。服务默认用 TCP 3690，只在本机验证时可加 `--listen-host 127.0.0.1`。
    2. 停止服务

        在启动服务的终端按 Ctrl+C 即可停止本次启动的实例。
5. 访问仓库项目

    >以下 `svn://` 示例仅用于受信任的内网。上面的 `passwd` 管登录，`authz` 管读写权限，默认的内置认证不会加密传输中的代码。跨不可信网络访问时，先在服务端配置好 HTTPS 或 SSH 隧道，核对登录账号对应的仓库权限，再使用相应的检出地址。只把地址改成 `svn+ssh://` 并不会沿用这里的 `passwd` 账号。

    将下面的 IP地址 替换为服务器地址，两个仓库分别为 `svn://IP地址/one` 和 `svn://IP地址/two`。
6. SVN客户端操作

    在客户端选一个可写目录，检出工作副本，按提示输入对应密码：

    ```shell
    svn checkout --username user1 svn://IP地址/one abc
    cd abc
    ```

    以下命令按需使用。`svn delete` 会从工作副本移除文件，提交后才影响仓库。`svn commit` 后面的 `.` 包含当前目录和子目录里待提交的改动，提交前先用 `svn status` 核对范围。

    ```shell
    svn add 新建的文件
    svn delete 已受版本控制的文件
    svn status
    svn commit -m "信息" .
    svn update
    ```

    `svn update -r 版本号` 让当前工作副本同步到指定版本，仓库里的最新版本不会跟着回退。想再同步到最新版本，执行 `svn update`。

参考：[Subversion 手册：svnserve 配置](https://svnbook.red-bean.com/en/1.7/svn.serverconfig.svnserve.html)、[svnserve 启动选项](https://svnbook.red-bean.com/en/1.7/svn.ref.svnserve.html)。
