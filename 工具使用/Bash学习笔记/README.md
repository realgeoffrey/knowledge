# Bash学习笔记

## 目录
1. [模式扩展（globbing）](#模式扩展globbing)
1. [命令行](#命令行)
1. [转义符`\`](#转义符)
1. [字符串](#字符串)
1. [变量](#变量)
1. [算术运算](#算术运算)
1. [脚本（script）](#脚本script)
1. [条件判断](#条件判断)
1. [循环](#循环)
1. [函数](#函数)
1. [数组](#数组)
1. [启动Bash](#启动bash)
1. [文件描述符](#文件描述符)
1. [set / shopt / trap](#set--shopt--trap)

---
>Linux一切皆文件。

>macOS 自带 `/bin/bash` 是 **3.2**；Linux / Homebrew 多为 **4+/5+**。文中标 **4+** 的语法在 3.2 可能不可用。写脚本可用 `#!/usr/bin/env bash`，并用 `echo $BASH_VERSION` 确认版本。

### 模式扩展（globbing）
>Bash 先按引号、空白、操作符等把命令拆成词，再做各种展开。下面的变量、命令替换、算术等都属于 Shell 展开，其中**文件名扩展**才叫 globbing。
>
>e.g. `x='a b'`，`printf '<%s>\n' "$x"` 打印一行 `<a b>`。去掉双引号写成 `printf '<%s>\n' $x`，默认会拆成两个参数，打印两行。

1. `$变量名`或`${变量名}`

    >加花括号`{}`是为了帮助解释器识别变量的边界。e.g. `echo "${first}__${last}"`。若写成 `"$first__$last"`，Bash 会查找名为 `first__` 的变量。

    1. `${!变量名}`

        间接取值。e.g. `name=city; city=Shanghai`，`"$name"` 得到 `city`，`"${!name}"` 再取 `city` 的值，得到 `Shanghai`。
    2. `${!字符串*}`或`${!字符串@}`：

        列出以给定字符串开头的变量名。e.g. `printf '%s\n' "${!BASH@}"`。
    3. `${#变量名}`：

        获取字符串长度。
    4. `${变量名:开始:长度}`：

        提取子字符串。开始可负，省略长度则取到末尾。Bash 4.2 起，字符串的负长度表示结束位置从末尾倒数。

        >负偏移必须写成 `${变量名: -1}`（冒号后有空格）或 `${变量名:(-1)}`。~~`${变量名:-1}`~~ 是「变量空则取默认值 1」，不是取末字符。
    5. 字符串**头部**（`#`）、**尾部**（`%`）、**任意位置**（`/`）的模式匹配

        检查字符串开头、尾部、任意位置，是否匹配给定的模式（支持`*`、`?`、`[]`、等通配符）。若匹配成功，则删除匹配的部分，返回剩下的部分。原始变量不会发生变化。

        1. `${变量名#pattern}`、`${变量名%pattern}`：

            删除最短匹配（非贪婪匹配）的部分，返回剩余部分。
        2. `${变量名##pattern}`、`${变量名%%pattern}`、`${变量名/pattern}`或`${变量名/pattern/}`：

            删除最长匹配（贪婪匹配）的部分，返回剩余部分。

        - `${变量名/#pattern/替换内容}`、`${变量名/%pattern/替换内容}`、`${变量名/pattern/替换内容}`：

            最长匹配（贪婪匹配）进行替换（仅第一个匹配）。
        - `${变量名//pattern/替换内容}`

            最长匹配（贪婪匹配）进行替换所有匹配。
    6. 改变大小写（**4+**）

        1. `${变量名^^}`：

            转为大写。
        2. `${变量名,,}`：

            转为小写。
    7. 把变量当一个参数传给命令时，用双引号包住。这样能保留空值、连续空格和换行，也能避免变量里的 `*` 被展开成文件名。

        >e.g. `a="1  2 3"; echo $a; echo "$a"`
2. `$(命令)`或`` `命令` ``

    取命令的标准输出，去掉末尾所有换行。若要保留中间的空白并作为一个参数传递，写成 `"$(命令)"`。

    ><details>
    ><summary>e.g.</summary>
    >
    >```shell
    >echo "Today is $(date). A fine day."    # 先计算出`date`，再传给`echo`。
    >res=$(date '+%F') && export res       # 取值成功才导出
    >```
    ></details>

    `res=$(命令)` 返回命令替换的退出状态。写成 `export res=$(命令)` 或 `local res=$(命令)`，看见的却是 `export` 或 `local` 的状态。取值失败也可能得到 `0`。函数里先 `local res`，下一行再赋值、查结果。[Bash 手册](https://www.gnu.org/software/bash/manual/html_node/Simple-Command-Expansion.html)

    - 可以嵌套

        >e.g. `printf '%s\n' "$(basename "$(pwd)")"`
3. `$((运算))`

    扩展成运算的结果。
4. `<(命令)`、`>(命令)`（进程替换）

    扩展成文件描述符路径（如 `/dev/fd/63`）或 FIFO 路径，给只认文件的命令用。

    >e.g. `diff <(sort a) <(sort b)`
5. `~`

    1. `~`：当前用户的主目录
    2. `~用户名`：用户名的主目录
    3. `~+`：当前所在的目录，等同于`pwd`
    4. `~-`：上一次所在的目录，等同于`$OLDPWD`（`cd -`）
6. **文件名扩展**。Bash 把未加引号的通配模式换成匹配的路径名。没有匹配时，默认原样保留模式，开 `nullglob` 就去掉这个词，开 `failglob` 则报错。

    1. `?`

        匹配文件名中的一个字符，不能跨过路径分隔符 `/`。
    2. `*`

        匹配文件名中的零个或多个字符，同样不能跨过 `/`。

        1. 默认情况下，`*`、`?`、`[]` 都匹配不到文件名开头的 `.`。要匹配隐藏文件，可显式写出开头的 `.`，或开启 `dotglob`。
        2. 一层子目录：`ls */*.txt`。二层子目录：`ls */*/*.txt`
        3. 零个或多个子目录`ls **/*.txt`（**4+**，需先 `shopt -s globstar`）

            >把模式交给 CLI 自己匹配时，用引号包住（如 `'**/*.txt'`），具体匹配规则由该工具决定。
    3. `[多个字符]`

        代表括号之中的任意一个字符。

        - `[!多个字符]`或`[^多个字符]`：表示匹配不在方括号里面的一个字符。
    4. `[开始字符-结束字符]`

        匹配连续的范围中的一个字符。

        - `[!开始字符-结束字符]`：表示匹配不在方括号里面连续的范围中的一个字符。
    5. `[[:「模式名」:]]`

        以下以 C locale 为例，其他 locale 的字符分类可能不同。

        1. `[[:alnum:]]`：匹配任意英文字母与数字
        2. `[[:alpha:]]`：匹配任意英文字母
        3. `[[:blank:]]`：空格和 Tab 键。
        4. `[[:cntrl:]]`：ASCII 码 0–31 和 127 的控制字符。
        5. `[[:digit:]]`：匹配任意数字 0-9。
        6. `[[:graph:]]`：A-Z、a-z、0-9 和标点符号。
        7. `[[:lower:]]`：匹配任意小写字母 a-z。
        8. `[[:print:]]`：ASCII 码 32–126 的可打印字符。
        9. `[[:punct:]]`：标点符号（可打印字符中除字母、数字、空格以外的部分）。
        10. `[[:space:]]`：空格、Tab、LF（10）、VT（11）、FF（12）、CR（13）。
        11. `[[:upper:]]`：匹配任意大写字母 A-Z。
        12. `[[:xdigit:]]`：16进制字符（A-F、a-f、0-9）。

        - 字符类的第一个方括号`[]`后面，可以加上感叹号`!`，表示否定。

            >e.g. `[![:digit:]]`匹配所有非数字
    6. 量词语法（需先 `shopt -s extglob`）

        1. `?(匹配内容)`：匹配零个或一个模式。
        2. `*(匹配内容)`：匹配零个或多个模式。
        3. `+(匹配内容)`：匹配一个或多个模式。
        4. `@(匹配内容)`：只匹配一个模式。
        5. `!(匹配内容)`：匹配给定模式以外的任何内容。

        >e.g. `ls abc+(.txt|.php)`

    - 相关 `shopt`：`extglob` 开启量词语法；`nullglob` 无匹配变空；`failglob` 无匹配报错；`dotglob` 匹配点文件；`nocaseglob` 忽略大小写。
7. **花括号展开**。先列出所有给定的值，不检查对应的文件是否存在。

    1. `{字符,字符[,字符]}`

        分别扩展成大括号里面的所有值，各个值之间使用逗号`,`分隔（`,`前后不能有空格）。

        1. 大括号可以嵌套

            >e.g. `echo {j{p,pe}g,png} # jpg jpeg png`
        2. 大括号也可以与其他模式联用，并且总是先于其他模式进行扩展。

            >e.g. `echo /bin/{cat,b*}` 先展开成 `echo /bin/cat /bin/b*`，再匹配 `/bin/b*`。最终只执行一次 `echo`。
    2. `{开始字符..结束字符}`

        扩展成一个连续序列。

        >**4+** 还支持步长与补零：`{1..10..2}`、`{00..03}`（3.2 的 `{00..03}` 会变成 `0 1 2 3`）。

### 命令行
1. 进入命令行环境以后，用户会看到Shell的提示符

    1. 提示符往往是一串前缀，最后以一个美元符号`$`结尾，用户可以在这个符号后面输入各种命令。
    2. 根用户 `root` 的提示符常以 `#` 结尾。提示符可以自定义，要确认当前身份，用 `id -un`。
2. 多命令行执行

    >没有逗号 ~~`,`~~ 的多命令行执行语法。

    1. `;`

        依次执行多个命令。默认情况下，前一条失败也会继续。若后一步依赖前一步成功，改用 `&&`。
    2. `&&`

        若前一个命令运行成功（退出码：`0`），则继续运行下一个命令。
    3. `||`

        若前一个命令运行失败（退出码：`非0`），则继续运行下一个命令。
3. 快捷键：

    1. `Ctrl + C`：终端通常向前台进程组发送 `SIGINT`，程序可以捕获或忽略它。
    2. `Ctrl + D`：在空行表示输入结束（EOF）。在 Bash 提示符下通常会退出当前 Shell，在 `cat` 等待输入时则结束输入。
4. 当在前台运行某个作业时，Shell的Session被该作业占据；可以在命令后面加上`&`实现后台运行

    1. `「命令」 &`

        后台运行。若「命令」产生输出，则会将脚本输出内容显示在Shell的Session上，会影响Session的操作。
    2. `「命令」 > 「文件地址」 2>&1 &`

        后台运行。所有的标准输出、错误输出都将被重定向到「文件地址」中。

        ><details>
        ><summary>命令解析</summary>
        >
        >1. `> 「文件地址」`：将脚本的标准输出重定向到「文件地址」，不打印在屏幕上。
        >2. `2>&1`：将标准出错重定向到标准输出，由于我们的标准输出已经重定向到了「文件地址」，所以标准出错也会输出到「文件地址」。
        ></details>

    >`&` 只把作业放到后台。终端关闭后作业能否继续，取决于是否收到 SIGHUP 以及程序如何处理它。

    3. `nohup`

        `nohup` 让命令忽略挂断信号 `SIGHUP`。是否放到后台运行仍由 `&` 决定。

        1. `nohup 「命令」 &`

            后台运行。若标准输出连着终端，`nohup` 会把它追加到当前目录的 `nohup.out`，写不了时再尝试 `$HOME/nohup.out`。
        2. `nohup 「命令」 > 「文件地址」 2>&1 &`

            后台运行。所有的标准输出、错误输出都将被重定向到「文件地址」中。

    >杀死后台进程：先找到进程id然后`kill`：[查看端口、网络连接和进程](../命令行备忘/README.md#查看端口网络连接和进程)。

### 转义符`\`
1. 转义：

    在未加引号的文本中，反斜杠使下一字符按字面解释（换行见下条）。要写换行、回车、制表符，可用 ANSI-C 引号，如 `$'\n'`、`$'\r'`、`$'\t'`。
2. Bash单个命令一般都是一行，用户按下回车键（换行符），就开始执行。

    有些命令比较长，写成多行会有利于阅读和编辑，这时可以在每一行的结尾（换行符）加上反斜杠`\`，Bash就会将下一行跟当前行放在一起解释（命令行、脚本均适用）。

### 字符串
普通变量的值按字符串保存。Bash 也支持数组和整数属性（`declare -i`）。

1. 引号

    1. 单引号`''`

        单引号用于保留字符的字面含义，各种特殊字符在单引号里面，都会变为普通字符：上面的 `模式扩展` 以及`\`、等（不可打印字符还是可以按效果展示）。

        - 由于反斜杠`\`在单引号里面变成了普通字符，所以若单引号之中，还要使用单引号，则不能使用转义，需要在外层的单引号前面加上一个美元符号`$`，然后再对里层的单引号转义。

            >e.g. `echo $'it\'s'`
    2. 双引号`""`

        除了`$`、`` ` ``、`\`之外，大部分特殊字符在双引号里面，都会失去特殊含义，变成普通字符（不可打印字符还是可以按效果展示）。

        - 用双引号包住命令替换，保留输出中间的空格、制表符和换行。末尾的换行仍会被命令替换去掉。

            >e.g. `echo "$(cal)"`

2. here document

    1. `<<EOF` 中的 `EOF` 未加引号，正文会进行变量展开、命令替换和算术展开。正文中的引号通常按字面保留，不能靠它们阻止 `$变量名` 展开。

        ```shell
        cat <<EOF
        # 任意内容，可换行
        EOF
        ```
    2. 若要逐字保留正文，把开始标记放在引号中。两端标记的文字必须相同，结束标记单独占一行。

        ```shell
        cat <<'EOF'
        # 任意内容，可换行
        # 变量替换取消，$变量名或${变量名}原样输出
        EOF
        ```

    >`<<` 把正文接到命令的标准输入。e.g. `cat` 原样输出，换成 `wc -l` 就数正文有几行。
3. here string

    `<<<` 把一个字符串送到命令的标准输入，末尾补一个换行。

    ```shell
    $ cat <<< 'hi there'
    # 这两条命令读到的内容一样
    $ printf '%s\n' 'hi there' | cat
    ```

### 变量
>变量名区分大小写。下文的「变量名」「数组名」等中文是占位符；实际名称可用英文字母、数字和下划线，不能以数字开头。

1. 环境变量

    >Bash 启动外部程序时，把已导出的变量传给它。e.g. 在 CI 脚本里 `export NODE_ENV=production`，随后启动的 Node.js 进程就能读到。子进程改自己的环境变量，不会改到父进程。

    ```shell
    # 设置
    export 「已有的自定义变量名」
    export 「自定义变量名」=「值」
    ```

    >仅支持字符类型。

    - <details>

        <summary>常用环境变量和 Bash 自身的变量</summary>

        >多数工具约定：`XXX_HOME` 指向安装根目录，再把 `$XXX_HOME/bin` 接到 `PATH` 前面。

        1. 路径与身份（几乎每条命令都依赖）

            1. `PATH`：找可执行文件的目录列表，冒号分隔；靠前的优先。`command not found` 或用错版本，先查它。
            2. `HOME`：用户主目录；`~` 就是它。
            3. `PWD`：当前工作目录（`pwd` 读它）。
            4. `OLDPWD`：上一次 `cd` 之前的目录（`cd -` 用它）。
            5. `USER` / `LOGNAME`：当前用户名。
            6. `SHELL`：登录 Shell，如 `/bin/bash`、`/bin/zsh`。
            7. `TMPDIR`：临时文件目录。Linux 常落到 `/tmp`；macOS 常是 `/var/folders/.../T/`。
            8. `CDPATH`：`cd` 额外搜索的目录。用得少，配错会让 `cd` 跳到意外位置。
        2. 常用工具环境变量（装了对应工具才配，开发里改得最多）

            约定：根目录用 `*_HOME`，命令能否直接敲靠 `PATH`。

            1. `JAVA_HOME`：JDK 根目录。Maven、Gradle、Tomcat、不少 IDE 读它，而不是猜 `PATH` 里的 `java`。
            2. `MAVEN_HOME` / `M2_HOME`：Maven 根目录；`PATH` 再加 `$MAVEN_HOME/bin`。
            3. `HTTP_PROXY` / `HTTPS_PROXY` / `ALL_PROXY`：HTTP(S) / 全局代理。大小写支持随工具而异。curl 的 HTTP 代理只认小写 `http_proxy`。
            4. `NO_PROXY`：不走代理的主机，如 `localhost,127.0.0.1,.local`。
            5. `NVM_DIR`：nvm 根目录，用来切换 Node 版本。
            6. `NODE_ENV`：`development` / `production` 等，很多 Node 框架读它。
            7. `HOMEBREW_PREFIX`：Homebrew 前缀。Apple Silicon 一般是 `/opt/homebrew`，Intel 一般是 `/usr/local`。
            8. `SDKMAN_DIR`：SDKMAN 根目录，常用来管 Java / Maven / Gradle 版本。
            9. `VIRTUAL_ENV`：当前 Python venv 根目录（激活后自动设置）。
            10. `PYTHONPATH`：额外的 Python 模块搜索路径。
            11. `CONDA_PREFIX` / `CONDA_DEFAULT_ENV`：当前 conda 环境。
            12. `GOROOT` / `GOPROXY`：Go 安装目录 / 模块代理（国内常用 `https://goproxy.cn,direct`）。`GOPATH` 是旧工作区，新项目多用 modules。
            13. `DOCKER_HOST` / `KUBECONFIG`：Docker 守护进程地址 / kubectl 的 kubeconfig 路径。
            14. `AWS_PROFILE` / `AWS_REGION`：AWS CLI 的配置档与默认区域。
            15. `CARGO_HOME` / `RUSTUP_HOME`：Rust 工具链。
            16. `CLASSPATH`：旧式手动指定 `.class`/`.jar` 搜索路径。现在项目多用 Maven/Gradle，一般不手改。

            ```text
            # 典型写法（zsh/bash 都适用）
            export JAVA_HOME=/path/to/jdk
            export PATH=$JAVA_HOME/bin:$PATH
            export MAVEN_HOME=/path/to/maven
            export PATH=$MAVEN_HOME/bin:$PATH
            export http_proxy=http://127.0.0.1:7890
            export https_proxy=$http_proxy
            export NO_PROXY=localhost,127.0.0.1
            ```
        3. 语言、终端、编辑器、历史

            1. `LANG` / `LC_ALL` / `LC_*`：语言、编码、排序、日期格式。`LANG` 提供默认值，单项 `LC_*` 可覆盖它，`LC_ALL` 优先级最高。
            2. `TERM`：终端类型，影响颜色、清屏、光标。
            3. `EDITOR` / `VISUAL`：`git commit`、`crontab -e` 等打开的编辑器。
            4. `PAGER`：长输出分页器，默认常是 `less`。
            5. `HISTFILE` / `HISTSIZE` / `HISTFILESIZE`：命令历史文件路径、内存条数、文件条数。
            6. `MANPATH`：`man` 手册搜索路径。
        4. 提示符

            1. `PS1`：主提示符（平时看到的 `$` / `%`）。
            2. `PS2`：续行提示符（未写完就回车，默认 `>`）。
            3. `PS4`：`set -x` 跟踪时每行前面的前缀（默认 `+`）。
            4. `PS3`：`select` 菜单的提示符，很少用。
        5. 脚本里常用

            1. `IFS`：词分割用的分隔符，默认空格、Tab、换行。改它会影响 `"$@"` 以外的未加引号展开。
            2. `PIPESTATUS`：管道里每个命令的退出码数组。`$?` 是整条管道的退出码，默认取最后一个命令，开启 `pipefail` 后取最右侧的非零值。
            3. `REPLY`：`read` 没指定变量时写入这里；`select` 也会用。
            4. `RANDOM`：每次读取得到 0–32767 的随机整数。
            5. `SECONDS`：Shell 启动后经过的秒数。
            6. `BASH` / `BASH_VERSION`：Bash 可执行文件路径、版本。
        6. 进程与会话

            1. `SSH_AUTH_SOCK`：SSH 客户端通过这个套接字联系 `ssh-agent`。直接使用本地私钥时可以不用 agent。
            2. `SHLVL`：Shell 嵌套层数。再开一层 `bash`/`zsh` 会 +1。
            3. `HOSTNAME`：主机名。
            4. `PPID`：父进程 PID。
            5. `UID` / `EUID`：真实 / 有效用户 ID。
            6. `BASHPID`（**4+**）：当前 Bash 进程 PID（子 Shell 里与 `$$` 可能不同）。
        7. 行号，调用栈（排查脚本时才用）

            - `LINENO` 是当前行号。`FUNCNAME` 是函数调用栈，`BASH_SOURCE` 是脚本调用栈。下标 0 看当前，1 看调用方，依次往上。
            - **谁在哪一行调了这个函数？** `${FUNCNAME[$i]}` 在 `${BASH_SOURCE[$i+1]}` 的第 `${BASH_LINENO[$i]}` 行被调用。
        </details>
2. 自定义变量

    未导出的变量在当前 Shell 及其创建的子 Shell 环境（如 `( 命令 )`）中可读。另行启动的 `bash 脚本` 或其他程序只能通过环境继承已导出的变量。

    ```shell
    # 设置
    「变量名」=「值」
    ```

    >支持字符串和数组。函数单独定义。

- 删除变量（环境变量 + 自定义变量）

    ```shell
    unset 「变量名」 # 删除变量
    「变量名」=''    # 变量值为空，变量还存在
    「变量名」=      # 变量值为空，变量还存在
    ```

`export`、`env`、`printenv`可以查看所有环境变量；`set`、`declare`可以查看所有 环境变量+自定义变量。

- 特殊变量

    1. `$?`或`${?}`

        >每个命令执行完毕都有`退出码`（exit status）。

        返回**上一个**命令的`退出码`，用来判断上一个命令是否执行成功。若返回值是`0`，则表示上一个命令执行成功；否则表示上一个命令执行失败。
    2. `$$`或`${$}`

        返回 Bash 自身的进程 ID。在 `( 命令 )` 创建的子 Shell 中，`$$` 仍是外层 Bash 的 PID。
    3. `$_`或`${_}`

        返回上一个命令的最后一个参数。
    4. `$!`或`${!}`

        返回最近一个后台执行的异步命令的进程ID。
    5. `$-`或`${-}`

        返回当前启用的单字母 Shell 选项，也反映通过 `set` 更改的选项。
    6. `$0`或`${0}`

        返回当前Shell的名称（在命令行直接执行时）或 脚本名（在脚本中执行时）。
    7. 参数相关

        1. `$1` 或 `${1}` 取第一个参数。第 10 个起必须写 `${10}`，`$10` 会被读成 `${1}0`。`$#` 或 `${#}` 看参数个数。
        2. `"$@"`（`"${@}"`）逐个传，保留空字符串、空格和通配符。
        3. `"$*"`（`"${*}"`）把所有参数连成一个词，用 `IFS` 的首字符分隔，默认空格。

        >e.g. 传入 `"a b"`、`"c"`，`"$@"` 仍是两个参数，`"$*"` 变成 `"a b c"` 一个参数。不加引号的 `$*` 和 `$@` 还会分词、展开文件名。

- 变量默认值

    **带冒号，没设或为空都算缺。去掉冒号，只有没设才算缺。** e.g. `x=""` 时，`${x:-guest}` 得 `guest`，`${x-guest}` 仍是空串。

    | 想做什么 | 没设或为空算缺 | 只看有没有设 | 缺时 | 不缺时 |
    | --- | --- | --- | --- | --- |
    | 取默认值 | `${x:-guest}` | `${x-guest}` | 返回 `guest`，不改 x | 返回 x 的值 |
    | 设默认值 | `${x:=guest}` | `${x=guest}` | 赋值 `x=guest` 并返回 | 返回 x 的值 |
    | 有值才替换 | `${x:+yes}` | `${x+yes}` | 返回空串 | 返回 `yes` |
    | 缺了就报错 | `${x:?信息}` | `${x?信息}` | 打印信息并中断非交互脚本，省略信息用默认提示 | 返回 x 的值 |

    - 位置参数（`$1`、`${11}` 等）也能取默认值、判断是否存在或报错，但不能用 `:=` 或 `=` 给它赋值。

        ```shell
        # 没传第一个参数，或传了空字符串
        name=${1:-guest}   # name 取 guest，$1 不变
        # ${1:=guest}      # 尝试给 $1 赋值时会报 cannot assign in this way
        ```

<a name="算数运算"></a>

### 算术运算
1. `((运算))`

    >~~`$[运算]`~~ 是以前的语法，也可以做整数运算，不建议使用。

    `(( ))` 不打印结果。表达式的值非零，退出码为 `0`，值为零，退出码为 `1`。

    ```shell
    ((foo = 5 + 5)) && echo '非零，条件成立'
    echo "$foo"    # 10
    ((foo - 10))    # 结果为 0，条件不成立，foo 仍是 10
    echo "$?"      # 1（按默认设置，未开启 set -e）
    ```

2. `$((运算))`

    这是算术展开，结果作为文本放入所在命令，退出码由该命令决定。除零等展开错误会阻止该命令执行。

- `((运算))`、`$((运算))` 的语法：

    1. 变量值是简单整数时，通常直接写变量名。默认情况下，算术表达式中未定义或值为空的变量名按 `0` 计算。
    2. 会自动忽略内部空格
    3. 可以用圆括号`()`改变运算顺序

        >e.g. `((a=(5**2) * 3)) && echo $a # 75`
    4. 动态计算变量

        ```shell
        $ foo=hello
        $ hello=3
        $ echo $(( foo + 2 ))
        5
        ```

        - 变量里存的是表达式时，加不加 `$` 可能影响运算顺序：

            ```shell
            foo=1+2
            echo $(( foo * 3 ))   # 9，先算出 foo 的值 3，再乘 3
            echo $(( $foo * 3 ))  # 7，先展开成 1+2 * 3
            ```
    5. 数值的进制

        1. `「数字」`：

            十进制。
        2. `0「数字」`：

            八进制。
        3. `0x「数字」`：

            十六进制。
        4. `「进制数」#「数字」`：

            按指定进制解读。e.g. 月份 `08` 直接参与运算会被当成非法的八进制数。已知是十进制数字串时，写 `month=08; echo $((10#$month))`，输出 `8`。

            >e.g. `echo $((4#10)) # 4`
    6. 支持的算术运算符：

        1. `+`
        2. `-`
        3. `*`
        4. `/`
        5. `%`
        6. `**`：指数
        7. `++`、`--`（前缀：先运算后返回值；后缀：先返回值后运算）

        Bash 算术只做**整数**（除法向 0 截断）；要小数用 `bc`/`awk`。
    7. 位运算

        1. `<<`：

            位左移运算，把一个数字的所有位向左移动指定的位。
        2. `>>`：

            位右移运算，把一个数字的所有位向右移动指定的位。

            >无 ~~`>>>`~~ 无符号右移动。
        3. `&`：

            位的“与”运算，对两个数字的所有位执行一个AND操作。
        4. `|`：

            位的“或”运算，对两个数字的所有位执行一个OR操作。
        5. `~`：

            位的“否”运算，对一个数字的所有位取反。
        6. `^`：

            位的异或运算（exclusive or），对两个数字的所有位执行一个异或操作。
    8. 赋值运算

        `=`、`+=`、`-=`、`*=`、`/=`、`%=`、`<<=`、`>>=`、`&=`、`|=`、`^=`
    9. `,`

        多个运算，返回值以最后一个运算为准。
    10. 逻辑运算

        `$((逻辑运算))`：若逻辑表达式为真，则返回`1`，否则返回`0`。`((逻辑运算))`：若逻辑表达式为真，则执行成功（退出码：`0`），否则执行不成功（退出码：`1`）。

        1. `<`：

            小于
        2. `>`：

            大于
        3. `<=`：

            小于或相等
        4. `>=`：

            大于或相等
        5. `==`：

            相等
        6. `!=`：

            不相等
        7. `&&`：

            逻辑与
        8. `||`：

            逻辑或
        9. `!`：

            逻辑否
        10. `expr1?expr2:expr3`：

            三元运算符。若表达式expr1的计算结果为非 ~~`0`~~ 值（算术真），则执行表达式expr2，否则执行表达式expr3。

### 脚本（script）
Shell 按顺序执行文本里的命令。默认一条命令失败，脚本通常还会继续，直到执行完或遇到 `exit`。

1. shebang行

    ```shell
    #!/bin/sh
    # 或者
    #!/bin/bash
    ```

    第一行以 `#!` 开头，后面可留空格，再写解释器路径。

    - 数组、`[[ ]]` 等 Bash 专有语法要用 Bash。只用 POSIX sh 语法可写 `#!/bin/sh`。
    - Bash 没装在 `/bin/bash`？写 `#!/usr/bin/env bash`，`env` 会沿当前 `PATH` 找第一个匹配项。Node、Python 或自定义解释器也能这样找。
    - 写好 shebang 并有执行权限，可以直接 `./脚本`。也能显式 `bash ./脚本`，此时 shebang 及其运行参数都被忽略。
2. **脚本里改了变量，执行完还在吗？**

    - `source ./脚本` 或 `. ./脚本` 在当前 Shell 跑，读得到自定义变量，改动也会留下。常用来重载配置、加载外部库的函数。
    - `./脚本` 或 `bash ./脚本` 另开进程，继承导出的环境变量，改动不会带回来。

    - 加载外部库的例子

        ><details>
        ><summary>e.g.</summary>
        >
        >```shell
        >#!/bin/bash
        >
        >source ./lib.sh     # 外部库
        >
        >function_from_lib   # 外部库的变量名（函数名）
        >```
        ></details>
3. 脚本文件的执行权限

    读入文件并执行其内容。

    1. `source`（`.`）或`bash`（或其他Shell）：不需要拥有该文件的执行权限
    2. 直接运行`./脚本`：需要当前用户拥有该文件的执行权限（`chmod +x 「文件」`，不必 `777`）
4. 外部命令名不含 `/` 时，Shell 按 `$PATH` 查找

    >e.g. `脚本名` 按 `$PATH` 查找，`./脚本名` 指定当前目录。作为参数传给命令的文件由该命令解释，如 `cat 文件` 读取当前目录的文件。

- 脚本指令

    1. `shift 「非负整数，默认1」`

        移除前 N 个位置参数，剩下的依次前移。e.g. `shift` 后，原来的 `$2` 变成 `$1`。`shift 0` 不改变参数，N 超过 `$#` 时执行失败。

        ><details>
        ><summary>e.g.</summary>
        >
        >```shell
        >#!/bin/bash
        >
        ># 若输入3个参数：1 2 3
        >echo "一共输入了 $# 个参数"     # 3
        >
        >while [ "$#" -gt 0 ]; do
        >  echo "剩下 $# 个参数"
        >  echo "参数：$1"
        >  shift
        >done
        >
        >echo "剩下 $# 个参数"        # 0
        >```
        ></details>
    2. `getopts`

        在 `while` 里逐个读短选项，遇到第一个非选项参数或 `--` 就停。下面 `b` 后的冒号表示 `-b` 要带值，开头的冒号让脚本自行处理错误。`shift` 后留下位置参数。

        ```shell
        while getopts ':ab:h' opt; do
          case $opt in
            a) flag=1 ;;
            b) arg=$OPTARG ;;
            h) echo usage; exit 0 ;;
            :) echo "缺参数: -$OPTARG" >&2; exit 2 ;;
            \?) echo "未知: -$OPTARG" >&2; exit 2 ;;
          esac
        done
        shift $((OPTIND - 1))
        ```
    3. `--`配置项参数终止符

        是否识别选项由接收参数的命令决定。支持 `--` 的命令会将后续参数当作操作数，即使它们以 `-` 开头。

        >e.g. 新建一个名字为`-l`的文件：`touch -- -l`。
    4. `exit 「退出码，默认上一个命令的退出码」`终止当前脚本的执行，并向Shell返回一个指定退出码

        >退出码只能在`0~255`取值，大于255会`%256`。

        1. 执行正常：`0`
        2. 非零状态的含义由命令决定。e.g. `grep` 没找到匹配行时返回 `1`，不一定是运行出错。Bash 常见状态如下。

            1. `1`：发生错误
            2. `2`：用法不对
            3. `126`：找到命令但无法执行
            4. `127`：命令没有发现
            5. 若脚本被信号`N`终止，则退出码：`128 + N`
            6. `130`：进程被 `SIGINT`（信号 2）终止，常见于按下 `Ctrl + C`

### 条件判断
1. `test`

    >进行文件操作时，最好确认好所在的文件夹，如：`[[ -d $dir_name ]] && cd -- "$dir_name" && pwd`。

    ```shell
    # 写法一
    test 「expression」

    # 写法二
    [ 「expression」 ]      # 空格是必须的

    # 写法三
    [[ 「expression」 ]]    # 空格是必须的。支持正则判断
    ```

    条件为真返回 `0`，条件为假返回 `1`。表达式出错时可能返回 `2`，例如 `[[ ... =~ ... ]]` 收到无效正则。

    1. 文件判断

        >文件名最好放在双引号中。

        1. `-e` / `-a`：存在（`-a` 旧）
        2. `-f`：普通文件；`-d`：目录；`-h`/`-L`：符号链接；`-b`/`-c`/`-p`/`-S`：块设备/字符设备/FIFO/套接字
        3. `-r` `-w` `-x`：可读/写/执行；`-s`：大小 > 0；`-t fd`：fd 是终端
        4. `-N`：自上次读后被改过；`-O`/`-G`：属主是 euid / 属组是 egid
        5. `f1 -nt f2` / `-ot` / `-ef`：较新 / 较旧 / 同一设备上的同一 inode

        ```shell
        [ -f 「文件名」 ]
        [ 「文件名1」 -nt 「文件名2」 ]
        ```
    2. 字符串判断

        1. `[ 「字符串」 ]` / `-n`：非空；`-z`：空
        2. `=` / `==`：相等；`!=`：不等。`[[ $value == *.txt ]]` 用通配模式匹配，`[[ $value == "$expected" ]]` 逐字比较。
        3. `[[ a < b ]]`：Bash 4.1 起按 locale 排序，旧版本按 ASCII 排序。`[ ]` 中用 `<` 或 `>` 时需转义，Bash 的 `test` 按 ASCII 排序。

        ```shell
        [ -n 「字符串」 ]
        [ 「字符串1」 = 「字符串2」 ]
        ```
    3. 整数判断

        `-eq -ne -lt -le -gt -ge`。整数比较优先 `((a > b))`；不要用 `[ 3 > 2 ]`（那是重定向）。

        ```shell
        [ 「数字1」 -eq 「数字2」 ]
        ```
    4. 正则判断（仅`[[  ]]`支持）

        可把 POSIX 扩展正则存进变量，匹配时直接展开 `$pattern`。给展开加引号（`"$pattern"`）会按字面匹配。默认可匹配字符串的一部分，整串匹配用 `^` 和 `$`。`BASH_REMATCH[0]` 是完整匹配，第一个括号捕获在 `BASH_REMATCH[1]`。[Bash 手册](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html)

        ```shell
        pattern='^v([0-9]+)$'
        if [[ v42 =~ $pattern ]]; then
          printf '%s\n' "${BASH_REMATCH[1]}"  # 42
        fi
        ```
    5. 逻辑运算

        1. `&&` 或 `-a`（`[` 里 `-a`/`-o` 易踩坑，推荐多个 `[` 加 `&&`/`||`）
        2. `||` 或 `-o`
        3. `!`
    - `test`命令内部使用圆括号`()`必须使用引号或转义
    - `[[ ]]` 是关键字：不做词分割/glob，可用 `&&` `||` `()`；`[` 是命令，空格和 `]` 不能省
2. `if`

    ```shell
    # elif 可以有多个，else 也可以不写
    n=3
    if ((n > 0)); then
      echo '正数'
    elif ((n < 0)); then
      echo '负数'
    else
      echo '零'
    fi

    # 单行写法，注意 then、else 和 fi 前的分号
    if ((n == 0)); then echo '零'; else echo '非零'; fi
    ```

    1. `if`、`elif`、`while`、`until` 后面可以跟命令。条件看退出码，`0` 为真，非 `0` 为假。命令按顺序执行时，看最后执行的那条命令。

        >e.g. `true` 和 `false` 本身就是命令，退出码分别为 `0`、`1`。在 `if false; then ...; fi` 里，`then` 后面的命令不会执行。
    2. 与`(())`配合

        >e.g. 返回真：`if (( 3 > 2 ))`、`if (( 1 ))`。返回假：`if (( 3 < 2 ))`、`if (( 0 ))`
3. `case`

    ```shell
    file='notes.txt'
    case "$file" in
      *.txt|*.md) echo '文本' ;;
      *.png)      echo '图片' ;;
      *)          echo '其他' ;;
    esac

    # 单行
    case "$file" in *.txt) echo 'txt' ;; *) echo '其他' ;; esac
    ```

    >`;;` 表示命中并执行后就结束。Bash 4+ 可以用 `;;&` 继续测试下一个模式，用 `;&` 则直接执行下一分支的命令。

    - 匹配模式可以使用各种通配符：

        1. `a)`：匹配a。
        2. `a|b)`：匹配a或b。
        3. `[[:digit:]])`：匹配一个数字字符。
        4. `???)`：匹配3个字符的单词。
        5. `*.txt)`：匹配.txt结尾。
        6. `*)`：匹配任意输入，通常放到最后兜底。

### 循环
1. `while`

    ```shell
    # 多行
    while 「condition」; do
      「commands」
    done

    # 单行
    while 「condition」; do 「commands」; done
    ```
2. `until`

    与`while`相反，只要不符合条件，就执行。

    ```shell
    # 多行
    until 「condition」; do
      「commands」
    done

    # 单行
    until 「condition」; do 「commands」; done
    ```
3. `for`

    ```shell
    # 多行
    for (( 「expression1 初始化条件」; 「expression2 决定循环结束条件」; 「expression3 每次循环后执行」 )); do
      「commands」
    done

    # 单行
    for (( 「expression1」; 「expression2」; 「expression3」 )); do 「commands」; done


    # 若循环体不使用 continue，可改写为
    (( 「expression1」 ))
    while (( 「expression2」 )); do
      「commands」
      (( 「expression3」 ))
    done
    ```

    - 3个语句都可以省略

        >e.g. `for (( ;; )); do 「commands」; done`
4. `for-in`

    ```shell
    # 多行
    for 「variable」 in 「list」; do
      「commands」
    done

    # 单行
    for 「variable」 in 「list」; do 「commands」; done
    ```

    1. e.g.

        ```shell
        # 列表由数组产生，保留空元素、空格和通配符
        words=('one word' '' '*')
        for word in "${words[@]}"; do
          printf '[%s]\n' "$word"
        done

        # 列表由通配符产生。默认无匹配时会留下字面的 ./*.png
        for path in ./*.png; do
          [[ -f $path ]] || continue
          ls -l -- "$path"
        done
        ```
    2. `in 「list」`可以省略，默认等于`"$@"`（脚本或函数的参数值）
5. `select`

    ```shell
    # 多行
    select 「variable」 in 「list」; do
      「commands」
    done

    # 单行
    select 「variable」 in 「list」; do 「commands」; done
    ```
    `select` 给 `list` 各项编号，省略 `in 「list」` 就用 `"$@"`。用户输入编号后，`variable` 存选中的内容，`REPLY` 存输入原文。直接回车会重显菜单。执行完 `commands` 继续等下一次选择。

- `break` 退出当前循环（`while`、`until`、`for-in`、`for`、`select`），接着执行循环后的语句。
- `continue` 只结束这一轮，接着跑下一轮。

- 按行读文件。`for line in $(cat file)` 会按 `IFS` 分割，再展开文件名通配符。用 `IFS= read -r` 保留空格和反斜杠，`|| [[ -n $line ]]` 也处理末尾没有换行的一行。

    ```shell
    while IFS= read -r line || [[ -n $line ]]; do
      printf '%s\n' "$line"
    done < file
    ```

### 函数
```shell
fn() {  # 不能跟形参
  # 参数用：$「正整数」、$#、$@、$*
  local x=1   # 局部变量，仅在本函数及其调用的函数中可见
  return 0    # 只能返回 0–255 的退出码，不是字符串；要「返回字符串」用 stdout + $(fn)
  # return之后不再执行
}

# 或

function fn() {
  : # 函数体的占位命令
}


# 调用时，直接写函数名，参数跟在函数名后面
fn 参数1 参数2
```

1. 直接调用函数时在当前 Shell 执行。放在命令替换、后台作业或管道的子 Shell 中时，对变量的修改留在子 Shell

    >`source ./脚本`在当前Shell执行，`bash ./脚本`（或其他Shell）在新建的一个子Shell执行。

    - 函数里给变量赋值，不写 `local` 时，会沿调用关系找最近的同名变量（动态作用域）。找不到才新建全局变量。

        ```shell
        x=global
        change() { x=changed; }
        outer() {
          local x=local
          change
          echo "$x"  # changed，change 改了 outer 的局部变量
        }
        outer
        echo "$x"    # global
        ```
2. 同名执行优先级：

    Bash 读命令时先展开别名（非交互脚本默认不展开）。通常按函数 → 内建命令 → `$PATH` 查找。用 `type -a test` 看同名定义，用 `builtin test` 指定内建命令。
3. 删除一个函数

    `unset -f 「函数名」`
4. 查看函数

    ```shell
    # 查看所有函数以及定义
    declare -f

    # 查看某函数以及定义
    declare -f 「函数名」
    ```

### 数组
1. 写入数组

    ```shell
    # Bash 索引数组从 0 开始
    ARRAY[0]=value1
    ARRAY[1]=value2

    # 数组一次性赋值。可以指定下标
    ARRAY=(value1 value2 ... valueN)
    array=([2]=c [0]=a [1]=b)
    names=(hatter [5]=duchess alice)    # [0]=hatter [5]=duchess [6]=alice

    # 可以使用通配符。没有匹配文件时，默认会得到一个字面量元素 *.mp3
    mp3s=( *.mp3 )
    ```

    1. 未赋值的下标不计入元素数量。显式赋值为空字符串的元素仍计入。
    2. 对 Bash 索引数组，`foo=A` 只改 `foo[0]`，`"$foo"` 也只读 `foo[0]`。如果只设置了 `foo[5]`，它不会自动成为 `foo[0]`。

        ```shell
        declare -a foo
        foo=A
        echo ${foo[0]}      # A
        echo $foo           # A
        ```
2. 读取数组

    ```shell
    # 读取单个元素
    echo ${数组[下标]}

    # 读取所有元素
    echo ${数组[@]}
    echo ${数组[*]}
    ```

    - 双引号`""` 与 `${数组[@]}`和`${数组[*]}`的关系

        1. `"${数组[@]}"` 逐个传递元素，保留元素内的空格和空字符串。
        2. `"${数组[*]}"` 用 `IFS` 的首字符连接各元素，作为一个参数传递。
        3. `${数组[@]}`、`${数组[*]}` 不加引号传参时，还会分词和展开文件名，空元素可能丢失。

        ```shell
        # "${数组[@]}"
        activities=( swimming "water skiing" canoeing "white-water rafting" surfing )
        for act in "${activities[@]}"; do
          printf '%s\n' "$act"
        done

        # swimming
        # water skiing
        # canoeing
        # white-water rafting
        # surfing
        ```

        ```shell
        # "${数组[*]}"
        activities=( swimming "water skiing" canoeing "white-water rafting" surfing )
        for act in "${activities[*]}"; do
          printf '%s\n' "$act"
        done

        # swimming water skiing canoeing white-water rafting surfing
        ```

        ```shell
        # ${数组[@]} 或 ${数组[*]}
        activities=( swimming "water skiing" canoeing "white-water rafting" surfing )
        for act in ${activities[@]}; do # 或 *
          printf '%s\n' "$act"
        done

        # swimming
        # water
        # skiing
        # canoeing
        # white-water
        # rafting
        # surfing
        ```

        - 拷贝一个数组的方式：`数组2=( "${数组1[@]}" )`
        - 新增元素：`数组2=( "${数组1[@]}" "a b c" )`、`数组2=( "a b c" "${数组1[@]}" )`
3. 数组的长度（元素数量）

    ```shell
    echo ${#数组名[*]}
    echo ${#数组名[@]}
    ```
4. 数组的所有元素序号

    ```shell
    echo ${!数组名[@]}
    echo ${!数组名[*]}
    ```
5. 数组的元素提取

    ```shell
    echo ${数组名[@]:下标数:长度}   # 长度默认之后的所有
    ```
6. 数组末尾添加元素

    `+=`

    ```shell
    items+=("一个元素")
    items+=("元素1" "元素2")
    ```
7. 删除数组

    1. 删除元素

        `unset '数组名[下标]'`
    2. 删除数组

        `unset 数组名`
    3. 设置为空字符串

        不会把元素删除，只是把值设置为空字符串，查看元素序号还是能看到空字符串元素的下标。

        ```shell
        数组名[下标]=''
        数组名[下标]=
        ```

- 关联数组（**4+**）

    关联数组使用字符串而不是整数作为数组索引。

    ```shell
    declare -A colors           # 必须先声明为关联数组，才能用字符串作为索引
    colors["red"]="#ff0000"
    ```

8. 查看所有数组

    ```shell
    declare -p -a  # 查看索引数组及其定义
    declare -p -A  # 查看关联数组及其定义（4+）
    ```
### 启动Bash
开一个 Shell 就是一次会话（Session）。为什么改了 `~/.bashrc`，脚本里却没生效？先看 Bash 怎么启动。

>以下顺序针对`bash`。若使用其他shell时（如：`zsh`等。查看或设置：[Shell 类型与登录 Shell](../命令行备忘/README.md#shell-类型与登录-shell)），则执行启动脚本的顺序和文件会变化，详情可查看：[关于Linux下Bash与Zsh启动档的载入顺序研究](https://blog.miniasp.com/post/2021/07/26/Bash-and-Zsh-Initialization-Files)、[Zsh/Bash startup files loading order (.bashrc, .zshrc etc.)
](https://shreevatsa.wordpress.com/2008/03/30/zshbash-startup-files-loading-order-bashrc-zshrc-etc/)。

1. **登录 Bash（login shell）**　登录系统时常见，也能用 `bash --login` 启动。`--noprofile` 跳过下面的 profile。
    1. 先读全局 `/etc/profile`。发行版升级可能覆盖它，别直接改。有些发行版还会加载 `/etc/profile.d/*.sh`，这时要改所有用户的环境可在这里加脚本。
    2. 再按 `~/.bash_profile` → `~/.bash_login` → `~/.profile` 找，**只读第一个存在且可读的文件**。个人配置常放 `~/.bash_profile`。Bourne shell 和 Korn shell 也用 `~/.profile`。
    3. 退出交互式登录 Bash 时，若有 `~/.bash_logout` 就执行它，可清临时文件、记会话时长。
2. **交互式非登录 Bash（non-login shell）**　如在终端再输 `bash`。部分发行版先读 `/etc/bash.bashrc`，个人配置读 `~/.bashrc`。`--norc` 跳过，`--rcfile 「文件名」` 换成指定文件。登录配置里也常会主动加载 `~/.bashrc`。
3. **普通非交互脚本**　默认跳过 `~/.bashrc`。设了 `BASH_ENV` 才会读它指定的文件。

### 文件描述符
1. 概念

    在类 Unix 系统里，进程打开文件、目录、管道、终端、套接字或设备，拿到的非负整数编号就是**文件描述符**（file descriptor，FD）。
2. 标准文件描述符

    1. `0`：标准输入（stdin）
    2. `1`：标准输出（stdout）
    3. `2`：标准错误（stderr）

    默认情况下，三者都连接到当前终端；其中 `stderr` 与 `stdout` 分离，便于单独处理错误信息。
3. 常见重定向

    1. `<文件` 或 `0<文件`：让 FD `0` 从「文件」读取。
    2. `>文件` 或 `1>文件`：让 FD `1` 写入「文件」，若文件已存在则先截断（文件还在，但长度被重置，通常为0，内容被清空）。
    3. `>>文件` 或 `1>>文件`：让 FD `1` 追加写入「文件」。
    4. `2>文件`：让 FD `2` 写入「文件」。

    - `n>文件`、`n>>文件`、`n<文件`：显式操作编号为 `n` 的 FD。
4. FD 复制与关闭

    1. `n>&m`：让 FD `n` 指向与 FD `m` 相同的目标。
    2. `n<&m`：让 FD `n` 指向与 FD `m` 相同的输入源。
    3. `n>&-`、`n<&-`：关闭 FD `n`。

    - `2>&1` 让 `stderr` 指向**此刻**的 `stdout`。从左往右读。

        1. `cmd >log 2>&1` 先把输出送到 `log`，错误再跟过去，两者都进文件。
        2. `cmd 2>&1 >log` 错误先指向原来的输出（通常是终端），然后只有标准输出改到 `log`。
5. Bash 常见写法

    1. `&>文件` 或 `>&文件`：把 `stdout` 与 `stderr` 一并重定向到「文件」。
    2. `<>文件`：以可读可写方式打开「文件」。
    3. `exec 3<>文件`：把「文件」打开到 FD `3`，之后可用 `read -u 3` 读取，或用 `echo ... >&3` 写入。
    4. `exec` 配合重定向时，修改的是当前 Shell 自身的 FD，而不是仅对某个子命令生效。
6. 丢弃输出

    1. `/dev/null` 可以理解为一个“黑洞文件”，写进去的内容会直接消失。
    2. `cmd >/dev/null 2>&1`

        1. `>/dev/null`：先把标准输出 `1` 丢到 `/dev/null`
        2. `2>&1`：再把标准错误 `2` 指向标准输出 `1` 当前指向的位置

        因为这时 `1` 已经指向 `/dev/null`，所以 `2` 也会一起被丢弃。

        ```shell
        ls not-exist >/dev/null 2>&1
        ```

        上面这条命令即使报错，终端也不会显示任何信息。
7. 查看与限制

    1. `ulimit -n`：查看当前进程最多可同时打开多少个文件描述符。
    2. 这里的“文件”不只是普通文件，也包括管道、套接字、终端等。
    3. 若程序打开了太多 FD，且没有及时关闭，就可能报错：`Too many open files`。

### set / shopt / trap
1. `set` 常用（`set -o 名` 开，`set +o 名` 关；`$-` 里有短选项字母）

    | 短 | 长 | 作用 |
    | --- | --- | --- |
    | `-e` | `errexit` | 命令或管道失败时退出。`if`、`while` 等的条件、`&&` 和 `\|\|` 列表中最后一项之前的命令等除外 |
    | `-u` | `nounset` | 用未定义变量就报错 |
    | `-x` | `xtrace` | 展开后打印命令 |
    | `-n` | `noexec` | 只解析不执行（查语法） |
    | `-C` | `noclobber` | `>` 不覆盖已有文件 |
    | `-f` | `noglob` | 关 glob |
    | | `pipefail` | 管道退出码取最右一个非 0，全成功才 0 |
    | `-a` | `allexport` | 新建或修改的变量和函数都加上导出属性 |

    脚本开头常见 `set -euo pipefail`。留意 `i=0` 后单独执行 `((i++))`，虽然 `i` 已变成 `1`，表达式取的是旧值 `0`，退出码为 `1`，`set -e` 可能让脚本在这里退出。只想计数，可写 `i=$((i + 1))`。
2. `shopt` 查看，`-s` 开启，`-u` 关闭。常用 `extglob`、`nullglob`、`failglob`、`dotglob`、`nocasematch`。4+ 支持 `globstar`。4.2+ 的 `lastpipe` 可在关闭作业控制时，让前台管道最后一段在当前 Shell 执行。
3. `trap 'cmds' SIGNAL...` 注册信号处理或钩子。`kill -l` 列信号，`trap - SIGNAL` 恢复默认，`trap '' INT` 忽略 INT。
    - `EXIT` 脚本结束，`DEBUG` 命令执行前，`RETURN` 函数返回时。
    - `ERR` 命令失败时触发，例外跟 `-e` 类似，无需开启 `-e`。函数继承要开 `set -E` 或 `errtrace`。
