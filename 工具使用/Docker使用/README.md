## 目录
1. [Docker使用](#docker使用)
1. [在k8s中使用](#在k8s中使用)
1. [Docker优势、劣势](#docker优势劣势)

---
### [Docker](https://www.docker.com/)使用
>虚拟机有一套虚拟硬件，跑完整操作系统。Linux 容器共享 Docker Engine 所在的 Linux 内核。macOS 上这层内核由 Docker Desktop 的 Linux 虚拟机提供。

1. 仓库（Repository）存镜像（Image），用镜像启动容器（Container）。同一镜像能启动多个容器。
2. [Docker命令](https://docs.docker.com/reference)

    >支持 `--key=value` 或 `--key value`。下文单列的 `-a`、`-q` 等是上一条命令的可选参数，e.g. `docker ps -a`。清理资源前先用 `docker context ls` 核对目标，还要留意 `DOCKER_HOST`、`DOCKER_CONTEXT` 或命令行参数有没有切换到远程主机。

    1. 安装、启动

        ```shell
        # 受支持的 Linux 发行版，限开发、测试环境。macOS 可安装并启动 Docker Desktop
        # 在空目录下载，先核对脚本内容和来源，再预览安装步骤
        curl -fsSL https://get.docker.com/ -o get-docker.sh
        sh ./get-docker.sh --dry-run
        # 确认步骤适合当前环境，再去掉 --dry-run 安装（需要管理员权限）

        # 使用 systemd 的 Linux 上启动 Docker Engine（需要管理员权限）
        sudo systemctl start docker

        # 安装信息
        docker info
        ```

    - [Daemon配置文件](https://docs.docker.com/engine/reference/commandline/dockerd/)

        1. 地址（默认）：

            1. Linux：`/etc/docker/daemon.json`
            2. Windows：`%programdata%\docker\config\daemon.json`
            3. macOS：Docker Desktop -> Settings -> Docker Engine
        2. 配置项

            1. 镜像源：`"registry-mirrors" : ["镜像源地址"]`

                >`镜像源地址（registry mirrors）` 不等于 `Docker源地址（Docker Registry）`。

    2. 查看、操作镜像

        >联合文件系统（UnionFS），支持分层（layer）。

        ```shell
        # 查看本地镜像
        docker images
        -a      # 显示所有的镜像，包括中间层镜像
        -q      # 仅显示镜像ID


        # 删除本地镜像或标签。同一镜像有多个标签时，按标签删除只移除该标签
        docker rmi 「镜像ID或镜像名」
        -f      # 强制删除
        # 不影响远程仓库。停止的容器也可能仍引用这个镜像

        # 删除悬空镜像（没有仓库名或标签的镜像，`<none>`）
        docker image prune
        -f      # 不提示确认
        -a      # 删除所有未使用的镜像，而不仅仅是悬空的镜像
        --filter    # 过滤器


        # 搜索镜像，或去网站搜索，如：https://hub.docker.com/
        docker search 「关键字」

        # 拉取远程镜像到本地
        docker pull 「镜像名，如：Docker源地址/用户名/镜像名:tag名」


        # 查看镜像构建历史
        docker history 「镜像名或ID」


        # 使本地镜像增加镜像名、标签
        docker tag 「来源：Docker源地址/用户名/镜像名:tag名」 「目标：Docker源地址/用户名/镜像名:tag名」


        # 保存 镜像 到本地文件
        docker save --output=「地址/文件.tar」 「镜像名或ID」

        # 加载本地文件到镜像
        docker load --input=「地址/文件.tar」


        # 导出容器的文件系统，不含挂载卷里的数据。挂载点下导出的是被遮住的原目录内容
        docker export --output=「地址/文件.tar」 「容器ID或容器名」

        # 导入本地文件到镜像
        docker import 「地址/文件.tar 或 URL 或 -」 [「Docker源地址/用户名/镜像名:tag名」]
        ```

        >要搬运镜像，用 `save` 和 `load`，能保留镜像层和启动配置。`export` 和 `import` 搬的是容器文件系统，重新导入时不会自动恢复原来的镜像层、`CMD` 或 `ENTRYPOINT`。两种方式都不能代替卷备份。
    3. 用镜像启动一个容器

        >用镜像启动一个容器时，会在镜像层顶部新增一个**可写**的容器层。写入挂载路径的数据则保存到对应的挂载中。

        `docker run [「参数」] 「镜像名或ID」 [「命令」 [「命令参数」]]`

        >容器参数必须加在`run`和`镜像名或ID`之间。

        1. `-p=「[宿主机IP:]宿主机端口」:「容器端口」`

            省略宿主机 IP 默认绑定所有接口。仅供本机使用时写 `-p 127.0.0.1:1234:8080`。Docker Engine 28.0.0 之前，同一二层网段的其他主机仍可能访问。映射多个本机端口可写 `-p 127.0.0.1:1234:8080 -p 127.0.0.1:3333:3000`。[Docker 端口发布说明](https://docs.docker.com/engine/network/port-publishing/)

            ><details>
            ><summary>e.g.</summary>
            >
            >1. 容器里的 Web 服务监听 `0.0.0.0:4321`，启动容器时加 `-p 127.0.0.1:1234:4321`。宿主机的 hosts 写 `127.0.0.1 app.test`。
            >2. 在本机访问 `app.test:1234`，请求就到了容器的 4321 端口。hosts 只负责域名解析。想省掉 HTTP 端口号，还得在宿主机 80 端口配置反向代理转到 `127.0.0.1:1234`，或直接把容器端口发布到本机 80 端口。
            ></details>

            1. `-P`

                将 `EXPOSE` 等声明的端口发布到宿主机随机端口，用 `docker port 容器名` 查看映射。

            >同一个宿主机 IP 和 TCP 端口不能同时发布给两个容器。
        2. `-d`

            后台方式运行。
        3. `-e 「本地环境变量名」`或`-e 「环境变量名」=「值」`

            设置容器内环境变量。若没有 ~~`=`~~，则使用宿主环境的环境变量值；若没有 ~~`=`~~ 且宿主环境没有这个环境变量值，则不设置。
        4. `-it`

            保持标准输入打开（`-i`）并分配伪终端（`-t`）。以 shell 作为主进程时，退出它会使容器停止。

            >e.g. `docker run -it 「镜像名或ID」 /bin/bash或/bin/sh`
        5. `--rm`

            容器退出时自动删除容器及其关联的匿名卷。命名卷和绑定挂载的宿主机文件会保留。
        6. `-v=[「宿主机目录或文件 或 数据卷名字」:]「容器内目录或文件」`

            - `-v /data`：匿名卷。配合 `--rm` 使用时，退出容器就可能丢数据。
            - `-v my-data:/data`：命名卷。若 `my-data` 不存在则自动创建，下次启动容器挂载同名卷可继续用。
            - `-v /srv/data:/data`：绑定挂载宿主机的 `/srv/data`。
        7. `--volumes-from=「容器ID或容器名」`

            容器间共用数据卷。从另一个容器中挂载已创建好的数据卷。
        8. `--name=「容器名」`

            给运行的容器增加一个容器别名，容器ID和容器名均指向此容器。
        9. `--cidfile=「新文件路径」`

            尝试创建一个新文件，并将容器ID写入它。若文件已存在，将返回一个错误。Docker运行退出时，Docker将关闭此文件。
        10. `--pid=host`或`--pid=container:「容器ID或容器名」`

            进程管理。
        11. `--uts=host`
        12. `--ipc=「none|private|shareable|container:「容器ID或容器名」|host|""（默认）」`
        13. 网络

            1. `--link=「容器ID或容器名」`

                默认 bridge 上的旧式链接会在接收方容器中加入对端的 hosts 映射。使用自定义 bridge 网络时，同一网络内的容器可直接通过容器名或网络别名互访。[Docker 旧式链接说明](https://docs.docker.com/engine/network/links/)
            2. `--dns=`
            3. `--network=「none|bridge（默认）」|host|container:「容器ID或容器名」|「用户自定义」`

                网络连通性。
            4. `--network-alias=`
            5. `--add-host=`
            6. `--mac-address=`
            7. `--ip=`
            8. `--ip6=`
            9. `--link-local-ip=`
        14. `--restart=「no（默认）|on-failure[:max-retries]|always|unless-stopped」`
        15. `--security-opt`
        16. `-w=「容器内路径」`

            设置命令（`CMD`或替换命令）执行的路径（若容器内部不存在设置的路径，则新建）。
        17. `--entrypoint=「值」`

            覆盖镜像的ENTRYPOINT值。
        18. `--cap-add=「值」`、`--cap-drop=「值」`

            增加Linux能力、去除Linux能力。

    - **持久化存储**　挂载能让宿主机和容器共享数据。多个容器可挂同一个卷，一个容器也能挂多个卷。

        >没带 `--rm` 启动时，`docker stop` 会保留容器和卷。`docker export` 的 tar **不含卷数据**。卷要单独备份，试着恢复到新卷再核对。

        1. 命名数据卷（Named Volumes）

            `docker volume create/ls/inspect/rm/prune`

            >默认把空卷挂到已有文件的容器目录时，Docker 会先把这些文件复制到卷里。以后复用这个非空卷，即使换了镜像，挂载处看到的还是卷里的内容。
        2. 绑定挂载（Bind Mounts）

            - 源路径在 Docker 守护进程所在的主机上。挂载默认可写，只读配置文件可用 `-v /srv/app.conf:/app/app.conf:ro`。
            - 源路径不存在时，`--mount type=bind` 默认报错，`-v` 却会建目录。**要挂文件，先在宿主机建好文件。**
            - 挂载期间，目标位置看到的是宿主机内容。容器目录原内容被遮住了，用同一镜像另起一个不挂载的容器就能看到。

        - 对比

            |  | Named Volumes | Bind Mounts |
            | :--- | :--- | :--- |
            | Host Location | Docker chooses | You control |
            | Mount Example (using `-v`) | `「my-volume」:/usr/local/data` | `「/path/to/data」:/usr/local/data` |
            | Populates new volume with container contents | yes | no |
            | Supports Volume Drivers | yes | no |

        3. tmpfs mounts（Linux）
        4. named pipes（Windows）

        >[Docker: storage](https://docs.docker.com/storage/)

    4. 容器操作

        >互相隔离，每个容器都有一个属于自己的文件系统、网络、进程树。

        1. 查看、启动/关闭/删除

            ```shell
            # 获取当前运行的容器信息（PORTS 宿主机端口 -> 容器内端口）
            docker ps
            -a      # 显示所有的容器，包括未运行的
            -q      # 仅显示容器ID


            # 默认删除已停止的容器，容器可写层的数据也会删除
            docker rm 「容器ID或容器名」
            -f      # 强制终止并删除运行中的容器，进程没有正常退出的机会

            # 删除所有停止的容器
            docker container prune
            -f      # 不提示确认
            --filter    # 过滤器


            # 启动容器
            docker start 「容器ID或容器名」

            # 停止容器。-t 指定等待秒数，超时后强制终止。没另设超时时，Linux 容器默认 10 秒，Windows 容器默认 30 秒
            docker stop 「容器ID或容器名」

            # 强制直接关闭容器
            docker kill 「容器ID或容器名」

            # 容器停止但尚未删除时，仍可用 docker cp 拷贝容器可写层里的文件

            # 重启容器（无论容器是否已启动）
            docker restart 「容器ID或容器名」
            ```
        2. 进入容器shell

            ```shell
            # 在运行中的容器里另起一个 shell，退出它通常不影响主进程。镜像里要有对应的 shell
            docker exec -it 「容器ID或容器名」 /bin/sh

            # 连接到容器主进程的标准输入、输出和错误；若主进程是交互式 shell，exit 会停止容器
            docker attach 「容器ID或容器名」
            ```
        3. 查看：

            1. 容器日志

                ```shell
                docker logs 「容器ID或容器名」
                -t      # 展示时间戳
                -f      # 持续输出容器的新日志
                --tail=「数字」 # 最后n条日志
                ```
            2. 容器底层基础信息

                ```shell
                docker inspect 「容器ID或容器名」
                ```
            3. 容器资源使用情况

                ```shell
                docker stats [「容器ID或容器名」]
                ```
            4. 容器进程信息

                ```shell
                docker top 「容器ID或容器名」
                ```
        4. 拷贝内容

            >容器不运行也可以正常拷贝。

            ```shell
            docker cp 「容器ID或容器名」:「文件路径」 「宿主机保存路径」   # 容器 -> 宿主机
            docker cp 「宿主机文件路径」 「容器ID或容器名」:「保存路径」   # 宿主机 -> 容器
            ```
    5. 容器网络

        >Linux 上默认 bridge 网络通常使用宿主机的 docker0 网桥；Docker Desktop 的 Linux 网桥位于虚拟机内。

        `docker network create/connect/disconnect/inspect/ls/prune/rm`

        1. 默认配置下，同一 bridge 网络内的容器可直接通信；不同 bridge 网络间可通过已发布的宿主机端口通信。
        2. 将容器设置在网络上的两种方法：

            1. 在开始时分配它

                `docker run` + `--network=「网络名」`
            2. 连接现有的容器

                `docker network connect 「网络名」 「容器ID或容器名」`

        >[Docker: network](https://docs.docker.com/network/)。

    - 批量清理未使用的资源

        ```shell
        # 默认清理已停止的容器、未使用的自定义网络、悬空镜像和未使用的构建缓存
        docker system prune
        -f      # 不提示确认
        -a      # 删除所有未使用的镜像，而不仅仅是悬空的镜像
        --filter    # 过滤器
        --volumes   # 同时清理未被容器引用的数据卷，范围取决于 Engine API 版本
        ```

        **用 `--volumes` 前先查客户端实际用的 API 版本和要保留的卷。** Docker Engine 23.0 引入的 API 1.42 起，只清理未被容器引用的匿名卷。API 1.41 及更早版本还可能删掉未引用的命名卷，包括删数据库容器后留下的数据卷。[Docker Engine API 版本记录](https://docs.docker.com/reference/api/engine/version-history/#v142-api-changes)

    6. 新建、提交镜像

        >[Docker Hub](https://hub.docker.com/) 是 Docker 官方公共镜像注册中心。[Harbor](https://github.com/goharbor/harbor) 是开源的企业级镜像注册中心，可自建私有仓库。

        - 登录、登出

            ```shell
            # 登录
            docker login [「Docker源地址」]  # 交互登录；自动化可用 --username 和 --password-stdin

            # 登出
            docker logout [「Docker源地址」]


            # 登录配置文件为 ~/.docker/config.json，可能含凭据，请勿公开其内容。
            ```

        1. 根据容器创建新镜像

            >最好用Dockerfile方式替代。

            ```shell
            # 根据一个已存在的容器创建一个新的镜像（不包括安装在容器内的数据卷中包含的任何数据）
            docker commit 「容器ID或容器名」 [「新的镜像名」[:「tag，如：1.0.0」]]
            -m="「描述信息」"        # Commit message
            -a="「作者」"           # 作者
            -c="「Dockerfile指令」" # Apply Dockerfile instruction to the created image
            ```
        2. 推送镜像到远程仓库

            ```shell
            # 推送到 Docker Hub 时使用有推送权限的个人或组织命名空间，如 `账户名/镜像名:标签`
            docker push 「镜像名，如：Docker源地址/用户名/镜像名:tag名」
            ```

    - Dockerfile

        包含一系列命令的文件，用于自动构建镜像。

        1. `docker build [「参数」] 「路径（如：.） 或 URL 或 -」`

            通过Dockerfile和构建上下文（context）构建镜像；BuildKit 可并行构建互不依赖的阶段。

            1. `-f 「文件路径」`

                默认取构建上下文根目录的 `Dockerfile`。e.g. 在项目根目录执行：

                ```shell
                docker build ./backend                   # 用 ./backend/Dockerfile
                docker build -f ./Dockerfile ./backend    # 用项目根目录的 Dockerfile
                ```

                >两种写法的构建上下文都是 `./backend`，所以 `COPY . .` 的来源相同。
            2. `-t 「用户名/镜像名[:「tag，如：1.0.0」]」`

                创建镜像的名字。可以同时添加多个：`-t xx -t xx`。
            3. `--target 「多阶段构建的名字」`

                将指定阶段作为最终镜像。BuildKit 仅构建该阶段及其依赖阶段。
            4. `--build-arg 「名」=「值」`

                传入 Dockerfile 用 `ARG` 声明的构建参数。`ARG` 默认不会变成容器的环境变量，但值可能留在镜像历史或构建元数据里。令牌、密码等用 BuildKit 的 secret 挂载传给需要它的 `RUN`，别写进 `ARG`、`ENV` 或镜像文件。

            - 构建上下文

                `docker build 「路径」`以该目录为构建上下文；`.dockerignore`排除的文件不供普通 `COPY` 或 `ADD` 使用。
        2. `.dockerignore`

            默认读构建上下文根目录的 `.dockerignore`。上例要排除 `node_modules`，可以写进 `./backend/.dockerignore`。若还为指定的 Dockerfile 配了同名的 `.dockerignore` 文件（e.g. `Dockerfile.dockerignore`），后者优先。
        3. 指令书写

            ```shell
            # 解析器指令（Parser directives），需要在文本最前面书写
            # 「`syntax`或`escape`」=「值」

            # 注释会在执行命令前被删除

            # 指令不区分大小写。惯例是将它们大写以更轻松地将它们与参数区分开

            # 同一阶段会保留文件系统变更；单条 RUN 中的 cd 不会改变下一条 RUN 的工作目录，可用 WORKDIR 设置

            # 指令语法：INSTRUCTION arguments

            FROM        # 来源的基础镜像（最基本镜像：scratch） 或 （多阶段构建的）之前阶段
                        # 单个Dockerfile文件可以包含多个FROM指令从而进行多阶段构建
                        # + `as 「名字」`用于指定多阶段构建的某一阶段名字，作用：
                        #   1. `docker build`+`--target=「名字」`设置为最终阶段
                        #   2. `COPY --from=「名字」`指定复制来源为此构建内容
                        #   3. 之后阶段`FROM`之前阶段

            RUN         # 镜像构建的时候需要运行的命令
                        # 是在镜像中进行操作，不是在构建上下文

            LABEL       # 向镜像添加元数据

            EXPOSE      # 声明容器监听的端口；-P 发布声明的端口，-p 可显式发布任意容器端口
                        # 可以设置多个：e.g. `EXPOSE 8080 3000`或多个EXPOSE指令

            ENV         # 构建时，设置环境变量。e.g. `ENV xx=「值」`
                        # 定义后使用：`${变量名}`或`$变量名`。`\`转义的不会去使用变量：`\${xx}`或`\$xx`
                        # 一个ENV命令结束后的下一条才能使用之前设置的环境变量
                        # 构建时存在 且 镜像启动的容器也会保留（环境变量）

            ARG         # `docker build` + `--build-arg 「名」=「值」`传入的键-值
                        # e.g. 定义：ARG key1[=「默认值」]；使用：$key1
                        # 仅构建时存在，不会保留到容器中（不写入环境变量）

            ADD         # 添加文件；默认自动解包可识别的本地 tar 归档（含受支持的压缩格式）

            COPY        # 将文件拷贝到镜像中。从 构建上下文 向 镜像 操作
                        # `--from=「多阶段构建的序号（从0开始）或名字，其他镜像」`：
                        #   用某个多阶段构建的内容 或 其他镜像内容 替代docker build的构建上下文

                        # 不太支持在Dockerfile内进行判断文件（夹）是否存在后进行复制操作，最好是在外部创建构建上下文的时候就确定文件（夹）已经存在：
                        #   https://stackoverflow.com/questions/31528384/conditional-copy-add-in-dockerfile
                        # 添加的同名文件夹会合并，同名文件以之后操作的覆盖之前的

            VOLUME      # 声明容器内的卷挂载点；宿主机源路径在运行时指定

            WORKDIR     # 设置当前工作目录。若提供了相对路径，则相对于前一条WORKDIR指令的路径
                        # 建议仅用绝对路径；建议替代难以维护的`cd`，如：`RUN cd ... && ...`

            ONBUILD     # 其他镜像使用当前镜像时（FROM），触发的指令

            USER

            STOPSIGNAL

            HEALTHCHECK

            SHELL

            CMD         # 默认命令，或提供给 exec 形式 ENTRYPOINT 的默认参数。镜像名后的命令和参数会替换 CMD
                        # 主进程退出，容器就停止。一次性任务执行完即可退出，长期运行的服务让服务进程在前台运行

            ENTRYPOINT  # 指定这个容器启动时运行的命令。exec 形式会接收运行时参数；shell 形式会忽略 CMD 或运行时追加的参数
            ```

            1. Docker 镜像的文件系统由**只读**层叠加而成。`RUN`、`COPY`等可产生文件系统层，`CMD`等仅改变镜像配置。

                需清理的临时文件应在创建它们的同一条 `RUN` 中删除，避免留在前一层。

                ><details>
                ><summary>e.g.</summary>
                >
                >```dockerfile
                >FROM python:3.13-slim
                >WORKDIR /app
                >COPY . .
                >CMD ["python", "app.py"]
                >```
                ></details>
            2. 镜像上方是每个容器自己的**可写层**。没挂载的路径，增删改文件都记在这一层。
        4. 多阶段构建

            多阶段构建时，可将编译产物复制到独立的运行时阶段，让编译器和中间文件留在构建阶段。
        5. 多服务执行

            优先把服务拆成多个容器，用自定义网络和共享卷连接。确实要在一个容器里跑多个服务，可让 `CMD` 启动脚本或 supervisord 等守护进程。

    7. 扫描镜像

        >使用 [Docker Scout](https://docs.docker.com/scout/quickstart/) 检查镜像中软件包的已知漏洞。

        1. 在已开启 Scout 分析的 Docker Hub 仓库中，推送镜像后会触发分析。
        2. 或 主动运行命令

            ```shell
            # 扫描镜像
            docker scout cves 「镜像名」
            ```

### 在k8s中使用
Docker 把服务和依赖打成镜像，方便创建和管理容器。Kubernetes（K8s）负责编排、部署、服务发现、负载均衡和扩缩容。

1. **调度谁？** 最小单位是 Pod。一个 Pod 像一台逻辑主机，里面一个或多个容器共享 IP 和端口空间。
2. **请求去哪儿？** Pod 重建后 IP 可能变，Service 给它们一个稳定入口。默认的 `ClusterIP` 供集群内访问。要对外提供服务，还得配置相应的入口，e.g. 负载均衡器。
3. **跑几份？** HPA 可以按指标调整副本数。按 CPU 利用率扩缩容，要能获取资源指标，还得给相关容器设置 `resources.requests.cpu`，作为计算利用率的基准。按 QPS 扩缩容，则要另行提供相应的指标。

### Docker优势、劣势
| 好处 | 限制 |
| --- | --- |
| 共享内核，比完整虚拟机轻，容器通常几秒就能启动 | 高负载、资源密集型应用仍有开销。需要完整虚拟化的系统级任务不一定适合 |
| 镜像能固定库、工具和配置版本，减少开发、测试、生产的环境差异 | 内核和 CPU 架构要兼容。跨架构可用多平台镜像或模拟 |
| 每个容器有独立用户空间 | 资源和内核仍共享。一个容器耗尽内存会影响其他容器，漏洞也可能波及宿主机。复杂网络要另配和维护 |
| 镜像可重复构建和分发，配合编排系统按负载增减副本 | 容器删掉，可写层的数据也跟着消失。要保留就用数据卷或网络存储 |
