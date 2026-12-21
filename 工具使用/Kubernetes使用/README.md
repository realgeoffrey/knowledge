### [Kubernetes](https://github.com/kubernetes/kubernetes)使用
1. [`kubectl`CLI](https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands)

    >先用 `kubectl config current-context` 核对当前上下文，`kubectl config get-contexts` 查看它关联的集群、用户和默认命名空间。`-n` 只选命名空间，不切换集群。

    1. 查看指定命名空间中属于 `all` 类别的常用资源（如 Pod、Service、Deployment，另查 ConfigMap 等资源）：

        `kubectl get all -n 「namespace名字」`
    1. 查看所有命名空间：

        `kubectl get namespace`
    2. 查看 Pod 信息

        ```shell
        kubectl get pod     # 当前命名空间；加 -A 查看所有命名空间

        kubectl get pod -n 「namespace名字」 | grep 「筛选关键字」 # 按输出整行筛选
        kubectl get pod -n 「namespace名字」 -l app=web   # 只查带 app=web 标签的 Pod

        kubectl describe pod 「pod名字」 -n 「namespace名字」 # 获取某一个pod详情
        ```
    3. 查看容器日志

        ```shell
        kubectl logs 「pod名字」 -n 「namespace名字」 -c 「container名字」  # 查看指定容器的日志
        # 末尾加 --previous 查看同一 Pod 内该容器上一次终止的日志（若仍保留），查不到已被替换的旧 Pod
        # 加 -f 持续输出新日志，加 --tail=100 查看最后 100 行
        ```
    4. 在运行中的容器里启动交互式 shell

        `kubectl exec -it 「pod名字」 -n 「namespace名字」 -c 「container名字」 -- bash`

        单容器 Pod 可省略 `-c 「container名字」`。镜像只有 `sh` 时改用 `-- sh`。有些精简镜像连 `sh` 也没有，这时先用 `describe` 和 `logs` 排查。
