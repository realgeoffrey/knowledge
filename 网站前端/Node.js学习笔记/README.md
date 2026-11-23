# Node.js学习笔记

## 目录
1. [安装](#安装)

    1. [nvm更新Node.js版本](#nvm更新nodejs版本)
    1. [n更新Node.js版本](#n更新nodejs版本)
1. [npm](#npm)

    1. [一个项目中同时安装、使用同个依赖包的不同版本](#一个项目中同时安装使用同个依赖包的不同版本)
    1. [依赖管理（npm、yarn、pnpm）](#依赖管理npmyarnpnpm)
1. [CommonJS规范](#commonjs规范)
1. [原理机制](#原理机制)

    1. [Node.js的运行机制](#nodejs的运行机制)
    1. [Node.js的`事件循环（event loop）`](#nodejs的事件循环event-loop)
    1. [特性](#特性)
    1. [Node.js核心模块（需要`require`引入？）](#nodejs核心模块需要require引入)
    1. [Node.js全局变量](#nodejs全局变量)
    1. [Tips](#tips)
1. [工具使用](#工具使用)

    1. [Egg.js](#eggjs)
    1. [Koa](#koa)
    1. [express](#express)
    1. [pm2](#pm2)

---
## 安装

### nvm更新Node.js版本
>新安装的话，推荐使用[fnm](https://github.com/Schniz/fnm)。

1. macOS或Linux的[nvm](https://github.com/nvm-sh/nvm)

    >旧版 Node.js 可能没有 macOS arm64 官方包。Apple Silicon 必须跑 x64 时，先装 Rosetta，再开[Rosetta模式](https://support.apple.com/en-hk/HT211861)。<https://github.com/nvm-sh/nvm/issues/2350>
    >
    >- 临时终端用 `arch -x86_64 zsh`，`exit` 退出。
    >- App 在“应用程序”里右键 → 显示简介 → 勾选“使用 Rosetta 打开”。用完取消勾选。

    ```shell
    nvm list-remote
    nvm install v新版本号
    nvm use v新版本号
    nvm alias default v新版本号

    nvm list
    nvm uninstall v旧版本号 # 先切换到其他版本，再卸载旧版本
    ```

    >安装的全局软件包位置：`/Users/「用户名」/.nvm/versions/node/v「版本号」/lib/node_modules`
2. <details>

    <summary>Windows的<a href="https://github.com/coreybutler/nvm-windows">nvm-windows</a></summary>

    >先用 `where.exe node` 看当前命中哪个安装路径。已有独立安装的 Node.js 时，备份需要保留的配置，通过原安装程序卸载，避免和 nvm-windows 管理的路径冲突。

    ```shell
    nvm node_mirror https://npmmirror.com/mirrors/node/    # 设置node源
    nvm npm_mirror https://npmmirror.com/mirrors/npm/      # 设置npm源

    nvm list available
    nvm install 新版本号
    nvm use 新版本号

    nvm list
    nvm uninstall 旧版本号      # 确认已切换、旧版本不再使用后再卸载
    ```
    </details>

>不同 Node.js 版本的全局包目录可能不同。切换后用 `npm root -g`、`npm list -g --depth=0` 看一下，缺什么再装什么。

3. 项目接受哪些 Node.js 版本？本地用哪一个？

    在 `package.json` 的 **`engines`** 声明项目接受的 Node 版本范围。CI 要另配检查才会强制执行。

    ```json
    {
      "engines": {
        "node": ">=24 <25"
      }
    }
    ```

    >npm 在 `.npmrc` 设 `engine-strict=true`（或 `npm config set engine-strict true`），安装时版本不符就报错。Yarn Berry（v2+）默认不因 `engines` 失败，配置名也不同。

    **`.nvmrc`** 给本地选具体版本。用[nvm-sh/nvm](https://github.com/nvm-sh/nvm)时，在项目根目录写好版本号，以后直接 `nvm use` 或 `nvm install`。nvm-windows 不支持这个文件，要写 `nvm use <版本号>`。

    ```shell
    # .nvmrc 选择 engines 范围内的主版本（精确复现时写完整的 x.y.z 版本号）
    echo "24" > .nvmrc

    nvm install   # 按 .nvmrc 安装（若尚未安装）
    nvm use       # 按 .nvmrc 切换
    ```

    >`engines` 定范围，`.nvmrc` 选版本，两者不会自动同步。只写 `24`，两台机器选到的补丁版本仍可能不同。

### [n](https://github.com/tj/n)更新Node.js版本

<details>
<summary>安装 n 并切换 Node.js 版本</summary>

>不支持Windows。

1. 安装

    ```shell
    npm install -g n

    # 或：brew、curl
    ```
2. 切换版本

    ```shell
    n ls


    # 安装最新的长期支持正式发布版本
    n lts

    # 安装最新正式发布版本
    n latest

    # 安装指定版本
    n 新版本号


    # 展示已经安装的版本，并选择使用哪个版本
    n


    # 删除指定版本
    n rm 旧版本号

    # 删除当前版本之外的所有版本
    n prune

    # 删除当前版本安装的node和npm
    n uninstall
    ```
</details>

---
### npm
npm（Node Package Manager）。

1. `npm`CLI

    >命令后加 `-h` 或 `--help` 看参数，加 `--verbose` 看详细日志。默认日志放在 npm 缓存目录下的 `_logs/`，用 `npm config get cache` 看缓存目录。

    1. 制作

        1. 登录

            `npm login`
        2. 初始化`package.json`

            `npm init`（采用默认值可用 `npm init -y`）

            - 修改初始化信息

                ```shell
                npm set init-author-name "名字"
                npm set init-author-email "邮箱"
                npm set init-license "MIT"
                ```

                >初始化信息会存放在`~/.npmrc`文件里。
        3. 调试开发

            `npm link`、`npm unlink`

            1. 在本地包目录运行 `npm link`，把包链接到全局位置。如果包提供了 `bin`，也会链接对应命令。
            2. 在使用方项目运行 `npm link 包名`，把全局链接接到项目的 `node_modules`。包名用本地包 `package.json` 的 `name`，包含作用域。

            >在使用方项目直接运行 `npm link ../本地包目录` 是上面两步的简写，也会经过全局链接。

            3. 调试完，在使用方执行 `npm unlink --no-save 包名`，保留原有依赖声明。如果原本依赖已发布的版本，再执行 `npm install` 恢复。确认其他项目不用这个全局链接后，再执行 `npm unlink -g 包名`。
        4. 发布

            先看 `npm pack --dry-run` 列出的文件，核对包名、版本、发布源，再用 `npm publish [--tag <tag名>]` 发布。

            >1. 发布时指定 tag，默认通常为 `latest`。一个 tag 同时只指向一个版本，用 `dist-tag` 调整。移走或删除 tag，旧版本可能就没有 tag 了。
            >2. 注意：设置源为npm的网站（`https://registry.npmjs.org/`）才可以推送到官方npm。
            >3. 交互式发布按 npm 登录流程完成双因素认证。自动化发布可使用受支持的 [trusted publishing](https://docs.npmjs.com/trusted-publishers/)。
        5. 「下线」

            >npm 公共仓库允许新包在发布后 72 小时内撤回，前提是没有其他包依赖它。超过 72 小时，还须同时满足上周下载量少于 300 且只有一名维护者等条件。[npm 撤回政策](https://docs.npmjs.com/policies/unpublish/)

            `npm deprecate <pkg>[@<version>] "<message>"` 会在安装时提示弃用，原版本仍可下载。
        6. 打印登录名

            `npm whoami`
        7. 登出

            `npm logout`
    2. 查看信息

        1. 查看模块官方信息

            `npm view [<@scope>/]<pkg>[@<version>] [<field>[.subfield]...]`

            - `npm view <pkg> versions`：展示所有版本
        2. 查看已安装的模块和依赖

            `npm list [[<@scope>/]<pkg> ...]`

            >仅查看顶层依赖：`npm list --depth=0`
        3. 查看已安装模块是否需要升级

            `npm outdated [[<@scope>/]<pkg> ...]`
        4. 查看、添加、删除 npm 包的发布标签

            >latest 是常用默认标签，也可设置 next、beta 等标签。标签名不能与有效的 semver 范围冲突。

            下面是命令格式。把尖括号里的内容换成实际值，方括号表示可选。添加、删除标签会修改仓库里的发布信息。

            ```text
            npm dist-tag ls [<pkg>]                     # 打印所有标签
            npm dist-tag add <pkg>@<version> [<tag>]    # 让指定标签指向这个版本
            npm dist-tag rm <pkg> <tag>                 # 删除一个标签，版本依然保留
            ```
    3. 安装

        >依赖声明、锁文件和安装策略都会影响 `node_modules` 的布局。别依赖某个间接依赖刚好被装在顶层。

        - <details>

            <summary>npm 本身损坏了怎么办？</summary>

            优先用原来的 Node.js 版本管理器或安装程序恢复配套的 npm。<https://github.com/npm/cli/releases> 上的源码压缩包不等同于装好依赖、配置好命令入口的 npm，直接覆盖 `node_modules/npm` 可能连 `npm`、`npx` 都用不了。
            </details>

        1. 安装包

            安装的版本号受version和tag影响。安装到本地或全局的`node_modules`。包声明了 bin 时，全局安装会把对应命令链接到全局 bin 目录。

            1. 安装方式

                1. `npm install`安装所在目录的`package.json`文件描述内容

                    >CI 中可用 [`npm ci`](https://docs.npmjs.com/cli/v11/commands/npm-ci/) 按已提交的锁文件干净安装。它会清理已有 `node_modules`，依赖声明与锁文件不一致时会报错。

                    >若生成锁文件时用了 `--legacy-peer-deps`、`--install-links` 等影响依赖树的参数，CI 也要使用相同的设置。

                    `package.json` 里的版本范围约束**允许装哪些版本**。已有满足范围的锁定版本时，`npm install` 通常直接复用。下面先只看正式版。

                    1. `*`、`x` 匹配任意正式版。`latest` 是标签，维护者可以移动它。
                    2. `1`、`1.x` 匹配 `>=1.0.0 <2.0.0`，`^1.2.3` 则从 `1.2.3` 起。
                    3. `1.2`、`1.2.x` 匹配 `>=1.2.0 <1.3.0`，`~1.2.3` 则从 `1.2.3` 起。
                    4. `1.2.3` 只匹配这一个版本。

                    >`主版本号.次版本号.补丁号`，详细定义查看[Semantic](http://semver.org/lang/zh-CN/)。

                    - npm的版本号限制逻辑

                        >可以使用官方工具验证：<https://semver.npmjs.com/>

                        1. `*`、`x` 是通配符，默认不匹配预发布版本。
                        2. `^` 后写完整版本号时，**保持从左到右第一个非零数字及其左边的数字不变**。
                        3. `~` 后写完整版本号时，**允许补丁升级**。只写主版本时，`~1` 也允许次版本升级。

                        | 指定版本 | `^` 支持范围 | `~` 支持范围 |
                        | ------- | ---------------- | ---------------- |
                        | `1.0.0` | `>=1.0.0 <2.0.0` | `>=1.0.0 <1.1.0` |
                        | `0.1.0` | `>=0.1.0 <0.2.0` | `>=0.1.0 <0.2.0` |
                        | `0.0.1` | `=0.0.1`         | `>=0.0.1 <0.1.0` |

                        4. `>`、`>=`、`<`、`<=`
                        5. `||` 表示满足任意一组范围即可，e.g. `^1.2.3 || ^2.0.0`。

                        - 带预发布后缀的版本号（如 `-beta`、`-alpha`、`-rc`）：

                            可以指定 `3.0.0-beta.1`。想用范围选预发布版，同一组比较条件里得有主、次、补丁号都相同的预发布版本。e.g. `>=0.13.0-0` 匹配 `0.13.0-beta.1` 和 `0.13.1`，却不匹配 `0.13.1-beta.1`。

                            ![npm版本](./images/npm.png)
                2. `npm install [<@scope>/]<name>[@<tag>]`

                    >指定版本就装那一版，指定标签就跟标签，写 semver 范围就按范围选。npm 11 用裸包名新增依赖还会看 `engines.node`，结果可能和显式 `@latest` 不同。[npm install](https://docs.npmjs.com/cli/v11/commands/npm-install/)

                    1. 没有后缀，沿用已有的依赖声明，新增时按默认规则选择。
                    2. `@内容`

                        1. 具体版本号
                        2. 标签
                        3. 版本范围：`>`、`>=`、`<`、`<=` + 版本号，查找安装范围

                            >e.g. `npm install npm-devil@">=0.0.1 <0.0.5"`
                3. 参数

                    1. `--force`、`-f`：解除多项保护（如允许某些依赖冲突），不能保证重新下载所有包。
                    2. `--save`、`-S`：安装信息保存到`package.json`的`dependencies`（执行时依赖插件）。
                    3. `--save-dev`、`-D`：安装信息保存到`package.json`的`devDependencies`（开发时依赖插件）。
                    4. `--save-optional`、`-O`：安装信息保存到`package.json`的`optionalDependencies`。
                    5. `--no-save` 不把这次安装写入 `package.json` 和 `package-lock.json`。
                    6. `--save-exact`、`-E` 保存精确版本。e.g. 新增依赖 `npm install foo@1.2.3`，这次装 `1.2.3`，默认通常写入 `^1.2.3`。要写成 `1.2.3`，再加 `-E`。
            2. 作用域

                1. 本地安装供项目 `require` 或 `import`，也能在 `npm run` 脚本里直接用包提供的命令。
                2. 全局安装常用于命令行工具。项目里要引用的包，仍要写进项目依赖。
        2. 升级

            `npm update [-g] [<pkg>...]`

            在 `package.json` 允许的范围内更新到最新版本。改动写进 `package-lock.json`，声明范围通常不变。

            | 命令 | `npm update` | `npm install <pkg>@latest或@版本` |
            |------------------|---------------------------------|-------------------------------------------|
            | 依据             | 只按package.json里已有版本范围升级（如^1.2.0） | 按 `latest` 标签或指定的版本安装，可能超出原范围 |
            | package.json     | 默认保留原范围，`--save` 可更新 | 默认保存这次指定或解析得到的版本范围 |
            | package-lock.json| 会更新解析结果 | 会更新解析结果 |
            | 风险             | 不会超出你定的范围，相对稳 | 可能跨major，有破坏性变更风险 |

            - 升级npm自己

                通过版本管理器安装或更新 Node.js 时会随附兼容的 npm。单独升级 npm 前先核对其 engines 要求。
        3. 卸载

            `npm uninstall [<@scope>/]<pkg>... [--no-save]`。默认也会移除依赖声明并更新锁文件。
        4. 重装npm

            使用原先的版本管理器或官方安装程序重新安装对应的 Node.js 版本，可恢复随附的 npm。
        5. 验证缓存（垃圾收集不需要的数据、验证缓存的完整性）

            `npm cache verify`

            > - 除非回收磁盘空间，否则不要使用以下清空npm缓存
            >
            >    `npm cache clean -f`

        - `package-lock.json`

            首次 `npm install` 生成，`npm update` 更新。它记下实际装了什么。下次安装时，锁定版本还满足依赖声明就复用，不满足才更新。

            >用了锁文件就提交它。决定禁用时，在 `.npmrc` 写 `package-lock=false` 并提交配置。

            1. `version`：版本号
            2. `resolved`：软件包位置
            3. `integrity`：校验码

            - **库自己的锁文件约束谁？**

                1. 约束开发者和 CI。提交锁文件能让大家装到一致的版本。没提交，就得靠精确版本和测试把关。
                2. 别的项目安装这个库时，npm、Yarn、pnpm 都忽略库里的 `package-lock.json`。实际版本看宿主项目的锁文件、库的 `dependencies` 和依赖布局。开发与用户环境可能不同，需要缩窄范围时可用 `~` 或固定版本。
        6. 安全审计（检测并修复依赖中的已知安全漏洞）

            1. `npm audit`：扫描依赖树，检查并报告已知安全漏洞
            2. `npm audit fix --dry-run`：预览`npm audit fix`将执行的变更，不实际安装或修改lock文件
            3. `npm audit fix`：尝试在现有依赖约束内应用修复并更新锁文件；部分问题需要人工处理
            4. `npm audit fix --force` 允许超出声明范围，可能跨主版本。先看受影响的依赖链，修复后核对锁文件、重跑测试，再用 `npm audit` 复查。
    4. 执行脚本

        1. `npm run 「package.json中scripts字段的命令」 -- 「添加脚本后面的参数」`

            非`-`开头的参数可以忽略`--`而传递。e.g. `npm run gulp runCss`等价于：`npm run gulp -- runCss`

            >命令先查本地 `node_modules/.bin`，再查 `$PATH`。
        2. [npx](https://docs.npmjs.com/cli/v11/commands/npm-exec/)

            npm 7 起，`npx` 由 `npm exec` 实现。先用本地匹配的版本，没有就可装到 npm 缓存，把 bin 临时加进本次命令的 PATH。下次能复用缓存。
        3. `npm exec -- <命令> [参数]`：用 `--` 区分 npm 的参数与要执行的命令。
        4. `npm init <initializer>` 会执行对应的初始化包。以下箭头表示两侧命令等价：

           ```shell
           npm init foo -> npm exec create-foo
           npm init @usr/foo -> npm exec @usr/create-foo
           npm init @usr -> npm exec @usr/create
           npm init @usr@2.0.0 -> npm exec @usr/create@2.0.0
           npm init @usr/foo@2.0.0 -> npm exec @usr/create-foo@2.0.0
           ```
   5. 对比

        [`npm diff --diff=「<pkg>@<version>或本地路径」 --diff=「<pkg>@<version>或本地路径」 [多个文件或文件夹]`](https://docs.npmjs.com/cli/commands/npm-diff)：前者为参考系，后者为改动结果。
2. [`package.json`](https://docs.npmjs.com/cli/v9/configuring-npm/package-json)字段

    包描述、说明文件。

    >npm、yarn、pnpm等，不同的包管理器配置不同。

    1. `name`

        包名，可以和 Git 仓库名不同。新包用小写、不含空格的名字，e.g. `my-lib`、`@scope/my-lib`。
    2. `version`

        版本号`x.x.x`。

        >`npm version [<newversion> | major | minor | patch | premajor | preminor | prepatch | prerelease | from-git]` 更新 `version`。在 Git 仓库里默认还会创建提交、打标签。只想改版本文件时，可以加 `--no-git-tag-version`。
    3. `dependencies`

        生产环境依赖。

        >[node_modules 困境](https://zhuanlan.zhihu.com/p/137535779)。

        1. `npm install` 默认尽量把依赖放外层，遇到同名不同版本就往里放。
        2. 代码找依赖方向相反，从引用处往外找，找到就停。

        <details>
        <summary>e.g.</summary>

        1. 项目依赖逻辑：

            ```text
            .
            └── package.json
                .dependencies
                ├── A.v1
                |   .dependencies
                |   ├── B.v1
                |   ├── C.v1
                |   └── D.v1
                └── B.v2
                    .dependencies
                    ├── A.v2
                    └── C.v2
                        .dependencies
                        ├── A.v3
                        |   .dependencies
                        |   └── D.v1
                        └── D.v2
            ```
        2. `npm install` 后一种可能的布局。下面用 `A.v1` 表示装在 `A/` 里的包是 v1，版本号不在目录名里。

            ```text
            .
            ├── node_modules/
            |   ├── A.v1/
            |   |   └── node_modules/
            |   |       └── B.v1/
            |   ├── B.v2/
            |   |   └── node_modules/
            |   |       ├── A.v2/
            |   |       ├── C.v2/
            |   |       |   └── node_modules/
            |   |       |       └── A.v3/
            |   |       |           └── node_modules/
            |   |       |               └── D.v1/   # 注意，D.v1又安装了一遍
            |   |       └── D.v2/   # 注意，是C.v2引用D.v2，但安装在这里
            |   ├── C.v1/
            |   └── D.v1/
            |
            └── package.json
            ```
        </details>
    4. `devDependencies`

        开发、测试依赖。

        1. 从 registry 安装一个库，通常不会安装这个库的 `devDependencies`。
        2. 在项目本身执行 `npm install` 时，`NODE_ENV=production` 默认会省略开发依赖。也可以显式指定 `--omit=dev`。这些依赖仍会被解析并记入锁文件。
        3. e.g. 构建阶段还得用 TypeScript，就在这个阶段用 `npm ci --include=dev` 装上开发依赖，部署时再按运行需求选择。
    5. `peerDependencies`

        声明插件与宿主库的兼容范围。例如 React 组件库可将 React 声明为 peer，同时在开发依赖中安装测试使用的版本。[npm package.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/#peerdependencies)

        | 版本 | npm v3～v6 | npm v7+ |
        | --- | --- | --- |
        | 安装过程 | 使用者安装 peer，缺失或版本不兼容时警告 | 默认尝试解析并安装非可选 peer |
        | 冲突处理 | 检查警告并调整宿主或插件版本 | 无法解析依赖树时可能报 ERESOLVE；使用 --legacy-peer-deps 会忽略 peer 约束 |

    | 字段 | 安装时的用途 | 常见例子 |
    | --- | --- | --- |
    | dependencies | 随使用方安装，供运行时引用 | HTTP 客户端 |
    | devDependencies | 开发项目自身时安装 | 构建工具、测试框架 |
    | peerDependencies | 要求插件所在位置能解析到兼容的宿主版本 | React、webpack |

    >前端产物包含哪些模块由引用关系和打包配置决定。peer 约束也不保证整棵依赖树只含一个版本。

    - e.g. 应用 A 安装了插件 B，B 又要用宿主库 C。B 怎么声明对 C 的依赖？

        1. B 自己使用 C，不需要和 A 共享同一个实例，就把 C 放在 B 的 `dependencies`。版本范围冲突时，A 和 B 可能各装一份。
        2. B 要接入 A 使用的那份 C，就在 B 的 `peerDependencies` 写明兼容范围，A 安装满足要求的 C。发布前用相应的宿主版本测试。
        3. B 没声明 C，在本地能用，可能只是 C 碰巧被提升到了上层。换一个项目安装就可能报找不到模块。

    6. `peerDependenciesMeta`

        e.g. B 只有启用某个功能时才需要 C，就在 `peerDependencies` 声明兼容范围，再设 `"peerDependenciesMeta": { "c": { "optional": true } }`。npm 不会自动安装这个可选的 peer，B 也得等启用该功能时再加载它。
    7. `optionalDependencies`

        允许找不到或装不上也继续安装的包，放进 `optionalDependencies`。它会覆盖 `dependencies` 里的同名项，写一处就够。
    8. `overrides`

        可以重写项目依赖的依赖，及其依赖树下某个依赖的版本号，进行包的替换。overrides 支持任意深度的嵌套。

        >npm 只读取根项目的 overrides。Yarn 使用根 package.json 的 [resolutions](https://yarnpkg.com/configuration/manifest#resolutions)。现代 pnpm 可在根 pnpm-workspace.yaml 中声明 overrides，旧版项目也常用 package.json 的 pnpm.overrides。
    9. `bundleDependencies`

        执行 `npm pack` 或发布时把这些依赖一起打进包里，使用者不用再单独下载。
    10. `main`

        用包名加载时的主入口。`exports` 和 `main` 都没写时，传统 CommonJS 目录解析会尝试 `index.js` 等文件。

        >Node.js 同时看到 `exports` 和 `main`，优先用 `exports`。e.g. 只写了 `"exports": { ".": "./dist/index.js" }`，外面可以 `import "my-lib"`，直接 `import "my-lib/dist/index.js"` 却会报 `ERR_PACKAGE_PATH_NOT_EXPORTED`。文件确实存在，也要看这个子路径有没有对外开放。

        - 其他工具还会读取自己的入口字段，Node.js 不会依次尝试下面几个字段。

            1. `module` 常用来给打包工具指定 ES Module 入口。
            2. `unpkg` 给 [unpkg.com](https://unpkg.com/) 指定入口。
            3. `jsdelivr` 给 [www.jsdelivr.com](https://www.jsdelivr.com/) 指定入口。
    11. `browser`

        支持这个字段的打包工具可以用它指定浏览器入口，也可以按模块替换依赖。是否生效、先读哪个字段，要看工具的解析配置。
    12. [`scripts`](https://docs.npmjs.com/cli/using-npm/scripts)

        可执行脚本，用`npm run 脚本名`执行。

        - `scripts` 钩子通常自动触发，也能用 `npm run` 单独执行。`--ignore-scripts` 可跳过自动触发。

            1. 自定义脚本钩子（配对机制）

                执行顺序：运行`npm run <name>`时，自动按`pre<name>` → `<name>` → `post<name>` 顺序执行。

                边界处理：`pre/post`缺失则静默跳过，核心脚本`<name>`缺失则直接报错。

                >兼容性：Yarn@2+ 已废弃对自定义脚本的`pre/post`自动触发支持。
            1. 内置命令钩子（自动触发）

                `npm install/publish/pack` 等内置命令会触发对应的 `pre<event>`、`post<event>` 或 `prepare`、`prepublishOnly`、`dependencies` 等特殊钩子。

                执行方式：在对应的 npm 生命周期节点由系统自动触发。

        >若执行时打印不出信息，则尝试执行时添加`--foreground-scripts`。[As of npm@7 these scripts run in the background. To see the output, run with: `--foreground-scripts`](https://docs.npmjs.com/cli/v10/using-npm/scripts#life-cycle-scripts).

    >`scripts`中命令能使用的环境变量：
    >
    >    1. npm 提供部分包信息，如 `npm_package_name`、`npm_package_version`。需要其他字段时可从 `npm_package_json` 指向的文件读取。
    >    2. `npm_config_名字` 可以拿到部分 npm 配置，键名里的 `-` 会转成 `_`。并非 `.npmrc` 的所有内容都会传给脚本。

    13. `config`

        配置仅`scripts`中命令能使用的环境变量，用法：`process.env.npm_package_config_键名`。

        ><details>
        ><summary>e.g.</summary>
        >
        >`package.json`
        >
        >```json
        >{
        >  "config": { "xx": "any thing" },
        >  "scripts": { "start": "node server.js" }
        >}
        >```
        >
        >`server.js`
        >
        >```js
        >console.log(process.env.npm_package_config_xx)
        >```
        >
        >没有手工设置这个环境变量时，`npm run start` 打印 `any thing`，直接 `node server.js` 打印 `undefined`。
        ></details>
    14. `files`

        用文件、目录或 glob 模式指定打包范围。e.g. `"files": ["dist"]`，`package.json`、README、LICENSE 等文件仍会随包发布。发版前用 `npm pack --dry-run` 确认产物和类型声明有没有漏掉。
    15. `bin`

        `{ 新增的命令: 对应的可执行文件路径 }`
    16. `man`

        `man`说明文档路径。
    17. `directories: { bin: 路径, man: 路径 }`

        多命令、多说明文档。
    18. `engines`

        该仓库在哪个版本的Node.js（、npm、yarn、等）上运行。

        >e.g. `"engines": { "node": ">=0.10.3 <15" }`。
    19. `os`

        支持运行的操作系统。
    20. `cpu`

        支持运行的 CPU 架构。
    21. `private`

        设置为`true`，则无法`npm publish`，用于避免不小心公开项目。
    22. `publishConfig`

        发布时的配置（覆盖`.npmrc`）。
    23. `workspaces`

        工作区相关。
    24. `description`

        描述，也作为在npm官网被搜索的内容。
    25. `repository`

        源码仓库地址。多个包共用一个仓库时，还可以用 `directory` 标明当前包相对于仓库根目录的位置。

        ><details>
        ><summary>e.g. Monorepo 里的一个子包。包就在仓库根目录时去掉 directory。</summary>
        >
        >```json
        >{
        >  "repository": {
        >    "type": "git",
        >    "url": "https://github.com/用户名/仓库名.git",
        >    "directory": "packages/文件夹名"
        >  }
        >}
        >```
        ></details>
    26. `keywords`

        在npm官网被搜索的关键字。
    27. `author`

        仓库作者。
    28. `contributors`

        仓库贡献者。
    29. `license`

        软件许可证。常用许可证可以写 SPDX 标识，e.g. `"license": "MIT"`。
    30. `homepage`

        主页。
    31. `bugs`

        链接到软件包的问题跟踪器，最常用的是GitHub的issues页面。
    32. `funding`

        捐款。

    - 其他依赖库需要使用的特有属性，可以在相应的依赖库文档中找到如何使用它们：

        1. `eslintConfig`
        2. `babel`
        3. `browserslist`

            支持哪些浏览器（及其版本）。
        4. `gitHooks`
        5. `lint-staged`
        6. `sideEffects`

            >webpack
        7. `exports`（上面 `main` 部分提到的 Node.js 包入口配置）
        8. `types`
        9. `jest`
        10. `husky`
        11. `「依赖库相关名字」`
3. 包的制作-使用

    1. 制作：

        可按 CommonJS 或 ES modules 编写，入口与扩展名、package.json 的 type 保持一致。
    2. 使用：

        1. 在 Node.js 环境下使用（`require` 或 `import`）

            >如：`vue-cli`。
        2. 在浏览器环境下使用

            1. 用打包工具（`webpack`、`browserify`、`rollup`）打包成能够在浏览器运行的JS代码。
            2. 直接制作可兼容在浏览器环境运行的代码。

            >如：`Vue.js`。
    - 作用域的包

        `@scope/project-name`
4. [`.npmrc`](https://docs.npmjs.com/cli/configuring-npm/npmrc)

    `npm config set xxx=yyy` 默认写用户配置，`--location=project` 写项目配置，`--location=global` 写全局配置。查生效值用 `npm config get xxx`。

    >`npm config ls -l`查看所有已有配置和默认配置。

    - 常用：`package-lock`、`registry`、`audit`
    - 注释：`;`或`#`。
    - 通常按命令行参数、`npm_config_` 开头的环境变量、配置文件的顺序取值。配置文件优先级从高到低如下，全局安装时不读取项目 `.npmrc`。

        1. per-project config file (/path/to/my/project/.npmrc)
        2. per-user config file (~/.npmrc)
        3. global config file ($PREFIX/etc/npmrc)
        4. npm builtin config file (/path/to/npm/npmrc)
    - 布尔配置通常可以用 `--no-配置名` 关闭。
    - 登录凭据要限定到对应的 registry 主机或路径。项目 `.npmrc` 可以用 `${NPM_TOKEN}` 引用环境变量，别把真实令牌提交到仓库。

>项目中使用某个开源库时，要考虑它的License和文件大小（若使用webpack打包，则可以使用[webpack-bundle-analyzer](https://github.com/webpack-contrib/webpack-bundle-analyzer)进行分析）。

#### 一个项目中同时安装、使用同个依赖包的不同版本
>很容易导致ts类型的冲突，需要额外处理全局类型问题。

1. npm aliases（npm：6.9.0+）

    >[pnpm aliases](https://pnpm.io/zh/aliases)也类似。

    1. 安装带别名的指定仓库：

        `npm install 「别名」@npm:「[<@scope>/]<pkg>[@<version>]」 --save`
    2. 会写入package.json的依赖：

        ```json
        {
          "dependencies": {
            "chalk4": "npm:chalk@4",
            "chalk5": "npm:chalk@5"
          }
        }
        ```
    3. 在 ES 模块里按别名导入，分别写 `import chalk4 from "chalk4"`、`import chalk5 from "chalk5"`。
2. 也可以写包装模块，让它依赖指定版本并导出功能。调用方只认公共入口，不用猜 `node_modules` 的目录结构。
3. Monorepo

    各工作区可声明不同版本。物理布局及依赖提升取决于包管理器和配置。

#### 依赖管理（npm、yarn、pnpm）
1. npm

    npm 根据依赖声明、锁文件和缓存解析依赖树，获取缺少的包，再按安装策略布置到 node_modules。

    1. npm@2-

        依赖几层，`node_modules` 就嵌套几层。
    2. npm@3+

        尽量把依赖提升（hoist）到顶层 `node_modules`。同名包在顶层只能放一个版本，冲突的版本仍往里放。`package-lock.json` 记录实际布局。

        - **幽灵依赖**。别的包把 A 带到顶层，我没声明 A 却能用。下次安装布局一变就可能找不到。
        - **依赖分身**。同一个版本在不同子目录里装了多份，运行时可能拿到不同实例。

        >e.g. 执行 `npm i npm-package-i@0.0.13 vue-eslint-parser@9.4.2`，观察 `eslint-plugin-vue`。它可能装在 `node_modules/npm-package-i/node_modules/`，没有提升到顶层。
2. yarn

    Yarn Classic 默认使用 node_modules 和依赖提升。现代 Yarn 默认使用 Plug'n'Play，通过映射表解析依赖，也可配置 nodeLinker 使用 node_modules。

    >Yarn Classic 的 `yarn.lock` 还记录下载来源、子依赖等信息。它不逐项记录包在 `node_modules` 下的实际路径。
3. pnpm

    `pnpm install` 从按内容存储的 store 把文件导入项目的虚拟 store（`node_modules/.pnpm`）。导入方式可以是写时复制、硬链接或复制。项目通过软链接找到这些包。

    1. hard link（硬链接）

        同一文件系统可用硬链接。e.g. `ln A B` 后，A、B 两个名字对应同一个 inode（索引节点），指向同一份数据。删任一名字，另一个仍能访问。

        >项目文件与 store 中的文件也能这样共享 inode。不同版本的包里，内容相同的文件可以复用。
    2. symbolic link（软链接）

        >`ln -s A B`

        项目通过 `node_modules` 下的软链接找到 `.pnpm` 里的直接依赖，包与包之间的依赖也靠软链接连接。

    >独立链接布局让项目直接看到自己声明的依赖，提升配置、不同的 peer 组合也会影响实际可见性和包实例数量。

    ![pnpm-install.png](./images/pnpm-install.png)

    - 部署工具若不能保留软链接，可评估 pnpm 的 hoisted 布局。避免直接编辑 node_modules 中的文件，需修改依赖时可使用包管理器的 patch 功能。

---
### [CommonJS规范](../JS模块化方案/README.md#commonjs规范)

`require()` 同步加载模块。起初 `exports === module.exports`，所以 `exports.name = value` 能导出属性。要整体换成函数或新对象，给 `module.exports` 赋值。只改 `exports` 改的是局部变量。

```js
// sum.cjs
module.exports = (a, b) => a + b;

// main.cjs
const sum = require('./sum.cjs');
console.log(sum(2, 3)); // 5
```

同一个 CommonJS 模块缓存里，解析到同一个文件名的普通模块通常只求值一次。两个目录都写 `require("foo")`，若各自找到了不同的 `node_modules/foo`，就可能拿到两个实例。循环依赖期间，调用方也可能读到尚未初始化完成的导出。[Node.js CommonJS 模块](https://nodejs.org/api/modules.html)

- 同一份 `sum.cjs`，换成 ES Module 怎么用？

    ```js
    // main.mjs
    import sum from "./sum.cjs";
    console.log(sum(2, 3)); // 5
    ```

    1. `.cjs` 明确用 CommonJS，`.mjs` 明确用 ES Module。`.js` 看最近一层 `package.json` 的 `"type": "commonjs"` 或 `"type": "module"`。没明确指定时，新版 Node.js 还可能根据语法判断。相对路径用 `import` 时把扩展名写全。
    2. ES Module 默认导入 CommonJS，取得的是 `module.exports`。能不能用命名导入，取决于 Node.js 能否静态识别出这个名字。
    3. 反过来，CommonJS 可以用 `import("./lib.mjs")` 异步加载 ES Module。如果**整个依赖图都没有顶层 `await`**，也可以用 `require()` 同步加载 ES Module。这个能力在 Node.js 20.19.0、22.12.0 和 23.0.0 起的各条版本线默认开启。通常返回模块命名空间对象，默认导出在 `.default` 上。依赖图里有顶层 `await` 就用 `import()`。


---
## 原理机制

### Node.js的运行机制
1. [V8](https://v8.dev/)引擎（JS引擎）解析应用程序输入的JS脚本。

    >大量同步计算会占用事件循环线程。常见例子包括复杂正则匹配和大型 JSON 的编解码。
    >
    >1. 使用正则表达式时注意ReDoS（Regular expression Denial of Service，正则表达式拒绝服务攻击）风险。
    >2. `JSON.parse/stringify`随着输入参数线性增加执行时间。
2. 解析后的代码，能够与操作系统进行交互。

    >以文件读取为例：JS 调用 node:fs → Node.js 的原生绑定 → libuv → 操作系统。
3. [libuv](https://github.com/libuv/libuv) 负责事件循环和异步 I/O。网络 I/O 通常靠操作系统通知，部分文件操作用线程池。主线程在[Event Loop（事件循环）](#nodejs的事件循环event-loop)里执行回调。
4. V8引擎再将结果返回给应用程序。

>回调里检查 `err`，Promise 在 `try` 里 `await`、用 `catch` 处理拒绝，流用 `pipeline` 统一处理错误。出错时也要关闭资源。

![Node.js系统图](./images/nodejs-system-1.png)

- <details>

    <summary>Node.js依赖项</summary>

    1. 类库

        1. V8
        2. libuv
        3. llhttp
        4. c-ares
        5. OpenSSL
        6. zlib
    2. 工具

        1. npm
        2. gyp
        3. gtest
    </details>

### Node.js的`事件循环（event loop）`
与[浏览器的`事件循环（event loop）`](../JS学习笔记/README.md#浏览器的事件循环event-loop)类似。由libuv引擎实现。

```text
main
 ↓
                 # libuv 事件循环阶段
                 ┌─────────────────────────────────┐
              ┌─>│  timers(setTimeout,setInterval) │
              │  └─────────────┬───────────────────┘
              │  ┌─────────────┴───────────────────┐
              │  │pending callbacks(OS,delayed I/O)│
              │  └─────────────┬───────────────────┘
              │  ┌─────────────┴───────────────────┐
              │  │   idle, prepare(Node.js core)   │
check         │  └─────────────┬───────────────────┘    ┌────────────┐
event loop ─→ │  ┌─────────────┴───────────────────┐    │ incoming:  │
              │  │           poll(a lot)           │<───┤connections,│
              │  └─────────────┬───────────────────┘    │ data, etc. │
              │  ┌─────────────┴───────────────────┐    └────────────┘
              │  │       check(setImmediate)       │
              │  └─────────────┬───────────────────┘
              │  ┌─────────────┴───────────────────┐
              └──┤         close callbacks         │
 ↓               └─────────────────────────────────┘
over
```

>从 Node.js 20（libuv 1.45.0）起，timers 只在 poll 之后运行。上图用来看阶段，旧版 poll 前后都可能跑 timers。

1. main

    启动入口文件，运行主函数。
2. event loop

    检查系统中是否有异步任务，决定是否进入事件循环。

    1. 各阶段依次处理回调。受系统上限、I/O 状态和回调耗时影响，一轮未必清空队列。
    2. poll 阶段

        1. 有 I/O 回调就依次执行，直到队列耗尽或达到系统限制。
        2. 队列为空且有 setImmediate() 回调时，进入 check。否则可以等待 I/O，等待时间受定时器等条件限制。
        3. 同一个 I/O 回调里同时排入 `setImmediate()` 和 `setTimeout(fn, 0)`，通常先到 check 跑 immediate。写在入口顶层就别依赖先后顺序。[Node.js 事件循环](https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick)
3. over

    当没有维持事件循环的活动句柄、请求或待处理的回调时，进程可自然退出。

![Node.js事件循环图](./images/node-event-loop-1.webp)

4. 微任务

    `process.nextTick` 有自己的队列。Promise 回调和 `queueMicrotask` 共用微任务队列。两边谁先跑，要看在哪儿排队。[Node.js 微任务顺序](https://nodejs.org/api/process.html#when-to-use-queuemicrotask-vs-processnexttick)

    | 排队位置 | 先执行 |
    | --- | --- |
    | 普通事件循环回调、CommonJS 入口顶层 | 清空 `process.nextTick` 队列，再处理 Promise 回调和 `queueMicrotask` |
    | 直接运行的 ES 模块、`import()` 加载的模块顶层 | 模块本身就在微任务里，Promise 回调和 `queueMicrotask` 先于 `process.nextTick` |
    | CommonJS 入口顶层用 `require()` 同步加载 ES 模块 | 模块顶层排入的 `process.nextTick` 先执行 |

    e.g. 把下面的代码分别保存为 `main.cjs` 和 `main.mjs`，直接用 Node.js 运行。前者打印 `tick → promise → queue`，后者打印 `promise → queue → tick`。

    ```js
    process.nextTick(() => console.log("tick"));
    Promise.resolve().then(() => console.log("promise"));
    queueMicrotask(() => console.log("queue"));
    ```

    >一直在回调里递归排入 `process.nextTick`，I/O 回调就可能迟迟等不到执行。

### 特性
1. 单线程

    ><details>
    ><summary>尽量不用同步方法，尽量不阻塞进程</summary>
    >
    >高开销的同步方法：
    >
    >1. `crypto`加密
    >
    >    1. `crypto.randomBytes`（同步版本）
    >    2. `crypto.randomFillSync`
    >    3. `crypto.pbkdf2Sync`
    >    - 同时你应当非常小心对加密和解密给予大数据输入的情况。
    >2. `zlib`压缩
    >
    >    1. `zlib.inflateSync`
    >    2. `zlib.deflateSync`
    >3. `fs`文件系统
    >4. `child_process`子进程
    >
    >    1. `child_process.spawnSync`
    >    2. `child_process.execSync`
    >    3. `child_process.execFileSync`
    ></details>

    一个事件循环线程能处理多个连接。JS 跑太久，其他请求的回调就得等。重计算可交给 `worker_threads`，部分文件操作由 libuv 线程池处理。
2. 非阻塞I/O

    回调函数异步执行，通过事件循环检查已完成的I/O进行依次处理。

    >1. 阻塞I/O、非阻塞I/O的区别：阻塞调用会占用调用线程直到操作返回；非阻塞调用允许该线程继续处理其他工作。
    >2. I/O主要指由[libuv](https://github.com/libuv/libuv)支持的，与系统磁盘和网络之间的交互。
    >3. 核心 API 常用错误优先回调（Error-first Callback）。第一个参数放错误，成功时为 `null`。
    >
    >    `EventEmitter`类事件函数不属于此范畴。
3. 事件驱动

    用事件驱动（事件循环）来完成服务器的任务调度。

>1. 长连接很多、时间大多花在等 I/O 上的应用，可以用少量事件循环线程处理大量请求。把大段同步计算放到 `async` 函数里，照样会阻塞当前线程。
>2. `http.createServer()` 不会自动把 URL 映射到磁盘文件。哪些请求交给路由，静态文件从哪个目录读，都要由应用或前面的 Web 服务器决定。

### Node.js[核心模块](https://nodejs.org/api/)（需要`require`引入？）
>核心模块随 Node.js 提供，可用 `import` 或 `require`。`require` 从 Node.js 14.18.0 / 16.0.0 起支持 `node:` 前缀，`node:test` 等模块必须带上。

1. `http`：HTTP 请求相关 API

    1. 请求和响应都可以按流处理。如果自己把每个 `chunk` 拼起来，仍会占用整份内容的内存。
    2. Node.js 把 HTTP 消息解析成头和主体。e.g. 即使 `Content-Type` 是 `application/json`，也要自己读完请求体、解码、解析 JSON，或交给中间件处理。

    ><details>
    ><summary>e.g. 先运行服务端，再分别运行两个客户端。三段代码放在不同的 .cjs 文件里。</summary>
    >
    >1. Node.js原生处理POST/GET请求
    >
    >    ```js
    >    const http = require("http");
    >
    >    http
    >      .createServer((req, res) => {
    >        const chunks = [];
    >        let size = 0;
    >        res.setHeader("Content-Type", "text/plain; charset=utf-8");
    >        req.on("error", () => res.destroy());
    >        res.on("error", console.error);
    >        req.on("data", chunk => {
    >          if (res.writableEnded) return;
    >          size += chunk.length; // 未调用 setEncoding，按字节计数
    >          if (size > 64 * 1024) {
    >            res.statusCode = 413;
    >            res.end("请求体超过 64 KiB");
    >            return;
    >          }
    >          chunks.push(chunk);
    >        });
    >        req.on("end", () => {
    >          if (res.writableEnded) return;
    >          const body = Buffer.concat(chunks).toString("utf8");
    >          const text = `收到 ${req.method} 请求\nURL 是 ${req.url}`;
    >          res.end(req.method === "POST" ? `${text}\n请求体是 ${body}` : text);
    >        });
    >      })
    >      .on("error", console.error)
    >      .listen(3000, "127.0.0.1");
    >    ```
    >2. Node.js原生发起POST请求
    >
    >    ```js
    >    const http = require("http");
    >
    >    const req = http.request(
    >      "http://127.0.0.1:3000/",
    >      {
    >        method: "POST",
    >        headers: {
    >          "Content-Type": "application/json; charset=UTF-8",
    >        },
    >      },
    >      (res) => {
    >        res.on("error", console.error);
    >        res.setEncoding("utf8");
    >        let body = "";
    >        res.on("data", (chunk) => {
    >          body += chunk;
    >        });
    >        res.on("end", () => {
    >          // 响应体接收完成
    >          console.log(body);
    >        });
    >      }
    >    );
    >
    >    req.on("error", (e) => {
    >      console.warn(e);
    >    });
    >
    >    req.write(JSON.stringify({ a: "发起的请求body" })); // 保证：发起请求的body和请求头匹配
    >    req.end();
    >    ```
    >3. Node.js原生发起GET请求
    >
    >    ```js
    >    const http = require("http");
    >
    >    const req = http.request(
    >      "http://127.0.0.1:3000/",
    >      {
    >        method: "GET",
    >      },
    >      (res) => {
    >        res.on("error", console.error);
    >        res.setEncoding("utf8");
    >        let body = "";
    >        res.on("data", (chunk) => {
    >          body += chunk;
    >        });
    >        res.on("end", () => {
    >          // 响应体接收完成
    >          console.log(body);
    >        });
    >      }
    >    );
    >
    >    req.on("error", (e) => {
    >      console.warn(e);
    >    });
    >
    >    req.end();
    >    ```
    ></details>
2. `http2`
3. `https`
4. `fs`：以标准POSIX函数为模型的方式与文件系统进行交互

    同一次重命名有三种写法，选一种跑即可。相对路径从 `process.cwd()` 算起，先在临时目录准备 `before.json`，注意已有的 `after.json` 文件可能被覆盖。多数文件操作都提供回调、同步（`Sync` 结尾）、Promise（`node:fs/promises`）接口。

    ><details>
    ><summary>e.g.</summary>
    >
    >```js
    >// 异步（结果在回调；若出错，则回调函数第一个参数不为null或undefined）
    >require('fs').rename('before.json', 'after.json', err => {
    >  if (err) {
    >    return console.error(err)
    >  }
    >  //完成
    >})
    >
    >
    >// 同步（阻塞线程，直到文件操作结束。结果在执行语句返回。需要try-catch等方式处理错误）
    >try {
    >  require('fs').renameSync('before.json', 'after.json')
    >  //完成
    >} catch (err) {
    >  console.error(err)
    >}
    >
    >
    >// Promise
    >require("fs").promises
    >  .rename("before.json", "after.json")
    >  .then(() => {
    >    console.log('succeeded');
    >  })
    >  .catch((error) => {
    >    console.error('failed' ,error);
    >  });
    >```
    ></details>

    - 尽量选择使用**流**读写文件的内容

        >`readFile` 读完才给数据，大文件要占一整份内存。`writeFile` 的回调也要等整份数据写完。想边读边处理就用流。

        - 导出文件需求：

            1. 后端给 JSON，前端生成文件并[创建下载](../JS方法积累/实用方法/README.md#原生js点击下载)。一次 `JSON.stringify` 整个对象要占相应内存，能逐条生成时可用 NDJSON。
            2. 后端直接返回文件，前端请求下载文件（get请求）

                1. 可选择先在服务端生成文件，也可直接把生成的数据流交给响应；
                2. 已保存的文件可用可读流传给前端。
5. `events`：事件触发器

    >`EventEmitter`类：`require('events')`

    1. 使用 EventEmitter 接口的对象通过 on/emit 订阅和触发事件。Node.js 也支持 EventTarget。
    2. `emit()` 默认按注册顺序同步调用监听器。监听器是 `async` 函数时，`emit()` 也不会等它返回的 Promise 完成。
    3. `error` 事件要特别处理。没有对应的监听器时，`emit("error", err)` 会抛出异常。
6. `path`：处理文件路径

    >e.g. 当前文件所在目录的相对位置：`require('path').resolve(__dirname, '../../xx/xxx.txt')`
7. `stream`：数据流

    流把文件、网络数据分块传。e.g. 边读文件边处理，不用等整个文件进内存。

    1. 经典 Node.js stream 继承 EventEmitter。Web Streams 使用另一套接口。
    2. `fs`、`http`、`process` 等已有流接口。自己实现新类型的流时再直接用 `stream`。
    3. 流类型：可读（Readable）、可写（Writable）、可读可写（Duplex）、可修改或转换数据（Transform）。

    >可读流接可写流，用 `node:stream/promises` 的 `pipeline` 处理背压、结束和错误。手动写时，`write()` 返回 `false` 就先停，等 `drain` 再继续。
8. `readline`：用于一次一行地读取可读流中的数据

>`Buffer` 存字节，stream 负责传递、处理数据，有方向、状态和缓冲大小。

9. `buffer`：缓冲区

    `Buffer`用于表示固定长度的字节序列。是JS`Uint8Array`的子类，并使用涵盖额外用例的方法对其进行扩展。

    >小块 Buffer 可能共享内存池。Buffer.from(arrayBuffer) 与源共享底层字节，Buffer.from(buffer) 则复制内容。
10. `string_decoder`：字符串解码器

    提供了用于将`Buffer`对象解码为字符串（以保留编码的多字节UTF-8和UTF-16字符的方式）的API。
11. `os`：提供了与操作系统相关的实用方法和属性
12. `util`：提供常用函数的集合，用于弥补核心JavaScript的功能过于精简的不足
13. `process`：进程

    `require("node:process") === process`
14. `child_process`：衍生子进程

    `spawn()` 可以启动其他程序。`fork()` 专门启动 Node.js 子进程，并建立 IPC 通道，父子进程可以通过 `send()` 和 `message` 事件通信。各进程有独立的内存和 V8 实例。

    >由于需要额外的资源分配，因此不建议衍生大量的Node.js子进程。
15. `cluster`：集群（运行多个Node.js实例）

    创建共享服务器端口的子进程。为了充分利用多核系统，有时需要启用一组Node.js进程去处理负载任务。
16. `worker_threads`：工作线程（单个Node.js实例中并行运行多个应用程序线程）
17. `crypto`：加密

     OpenSSL的哈希、HMAC、加密、解密、签名、以及验证功能的一整套封装。
18. `zlib`：提供`Gzip、Deflate/Inflate、Brotli`的压缩功能

    >压缩和解压缩是围绕`stream`流API构建的。
19. `dgram`：数据报

    对UDP datagram sockets（UDP的数据报套接字）的一层封装。
20. `net`：用于创建基于流的TCP或IPC的服务器（`net.createServer`）与客户端（`net.createConnection`）
21. `dns`：解析域名
22. `url`：解析URL。
23. `querystring`：解析和格式化URL查询字符串
24. `tls`：基于 OpenSSL 提供传输层安全协议（TLS）相关 API
25. `module`：模块

    e.g. ES 模块中用 `import { createRequire } from "node:module"`，再用 `const require = createRequire(import.meta.url)` 创建相对于当前文件解析的 `require`。
26. `timers`

    >定时器 API 和浏览器相似，底层用 Node.js 自己的事件循环。

    1. 定时器函数是全局的，所以不需要调用 ~~`require('node:timers')`~~ 来使用该API。
    2. 提供了一组可返回Promise对象的可供选择的定时器函数：`require('node:timers/promises')`。
27. `perf_hooks`：性能钩子

    实现w3c的Performance API的子类。
28. `assert`：断言
29. `repl`：REPL（交互式解释器）

    - 终端使用Node.js的REPL：

        1. `_`

            打印最后一次操作结果（不执行语句、没有副作用）。
        2. `.help`、`.editor`、`.break`、`.clear`、`.load`、`.save`、`.exit`
        3. 可以直接使用系统模块，不需要`require`引入。

            >e.g. REPL中`http === require('http')`。
30. `v8`：V8的api
31. `vm`：在 V8 上下文中编译、运行代码。上下文不能提供安全隔离，别用它执行不受信任的代码。
32. `console`控制台

    `require("node:console").Console === console.Console`
33. `inspector`：与V8调试器交互
34. `tty`：终端

    >在大多数情况下，没有必要或不可能直接使用此模块。
35. C++相关

    1. C++ addons
    2. C/C++ addons with Node-API
    3. C++ embedder API

- 其他功能（稳定性以所用 Node.js 版本为准）

    1. `wasi`：实现WebAssembly系统接口规范
    2. `diagnostics_channel`：诊断通道
    3. `trace_events`：跟踪事件
    4. `async_hooks`：异步钩子去跟踪异步资源
    5. `Corepack`：管理包管理器版本的独立工具；从 Node.js 25 起需单独安装
    6. `require('crypto').webcrypto`：实现Web Crypto API规范
    7. `require('node:stream/web')`：Web Streams API
    8. `node:test`：内置测试运行器，引入时要带 `node:` 前缀。

- 弃用

    1. ~~`domain`~~
    2. ~~`punycode`~~

### Node.js[全局变量](https://nodejs.org/api/globals.html)
用 globalThis 访问全局对象。模块顶层声明属于当前模块作用域。

1. CommonJS 模块内提供的变量

    1. `require`
    2. `exports`
    3. `module`
    4. `__filename`：当前正在执行的脚本所在文件夹的绝对路径+文件名。
    5. `__dirname`：当前正在执行的脚本所在文件夹的绝对路径。

    >用 ES Module 读同目录的文件，可以把 `new URL("./data.json", import.meta.url)` 直接交给 `fs.readFile`。从 Node.js 20.11.0、21.2.0 起，本地 `file:` 模块还可用 `import.meta.filename`、`import.meta.dirname`。
2. `process`：描述当前Node.js进程状态的对象，提供了一个与操作系统的简单接口。

    1. `process.cwd()`：进程当前工作目录的绝对路径，可由 `process.chdir()` 改变。
3. `Buffer`：固定长度的字节序列。

    >虽然`Buffer`在全局作用域内可用，但仍然建议通过`import/require`语句显式地引用它：`const { Buffer } = require('node:buffer')`。

    可以将buffer视为整数数组：数组的每一项都是整数，并代表一个数据字节。
4. `setImmediate/clearImmediate`
5. 类似于浏览器的全局对象`window`所包含的全局变量

    1. `setTimeout/clearTimeout`、`setInterval/clearInterval`
    2. `console`
    3. `URL`、`URLSearchParams`
    4. `Error`

        >未捕获的异常默认让进程以非零状态退出。想在退出前同步记录且保留默认行为，监听 `uncaughtExceptionMonitor`。未处理的 Promise 拒绝还看 `--unhandled-rejections` 配置。
        >
        >1. 将未捕获的异常同步追加到当前目录的日志文件
        >
        >    ```js
        >    const { appendFileSync } = require('node:fs')
        >    const { inspect } = require('node:util')
        >    process.on('uncaughtExceptionMonitor', err => {
        >      appendFileSync('fatal.log', inspect(err) + '\n')
        >    })
        >    ```
        >2. `unhandledRejection` 可以观察未处理的 Promise 拒绝。默认 `--unhandled-rejections=throw` 模式下，注册这个监听器会改变进程的默认报错行为。别装一个空监听器把异常吞掉，尽量在发起操作的地方 `await` 并处理错误。
    5. 调试时可以在代码里加 `debugger` 语句。有调试器连接时，程序可以在这里暂停。

        1. `node inspect 脚本.js`：命令行调试
        2. `node --inspect 脚本.js`：与Chrome配合调试（默认监听 `127.0.0.1:9229`。远程调试可用 [SSH 隧道](https://nodejs.org/en/learn/getting-started/debugging#enabling-remote-debugging-scenarios) 转发本地端口，避免将调试器暴露到公网）

            >提示端口占用时，macOS、Linux 下可用 `lsof -nP -iTCP:9229 -sTCP:LISTEN` 查监听进程。确认是自己的旧服务，就从启动它的终端或进程管理器正常停止。也可以给新服务换个端口，e.g. `--inspect=127.0.0.1:9230`。

            - `--inspect-brk`：在用户脚本开头暂停，等待调试器。
    6. `Blob`
    7. `Event`、`EventTarget`
    8. `TextDecoder`、`TextEncoder`
    9. `WebAssembly`
    10. `AbortController`、`AbortSignal`
    11. `BroadcastChannel`
    12. `queueMicrotask`

        将微任务放入队列以便调用回调。
    13. `MessageChannel`、`MessageEvent`、`MessagePort`
    14. `performance`
    15. `structuredClone`
    16. `DOMException`

### Tips
1. 服务端开发注意点：

    1. 相对于客户端，服务端要处理大量并发的请求。

        同一事件循环上的 JS 回调依次执行，但发出的数据库请求可能同时在途。连接池大小和数据库容量仍会限制吞吐量。
    2. 基本数据库的使用，以及如何在Node.js中使用。

        如：MySQL、Redis、MongoDB、等。
    3. 异常处理、错误报警

        I/O 失败时，按 API 处理同步异常、`await` 拒绝、回调 `err` 或流 `error`。用 `console` 记日志或接监控告警。
1. 与浏览器JS的区别

    两边的全局变量、模块系统和 API 不同。自己部署服务能选 Node.js 版本，访客用什么浏览器、开源程序被装到什么环境就未必能控制。
1. Node.js运行环境退出（命令行执行完毕后自动退出）：

    活跃的服务器、被引用的定时器及待完成的 I/O 可维持进程运行。仅创建一个永远 pending 的 Promise 通常不会维持事件循环。
1. 每个 HTTP 请求应有明确的结束路径。错误发生时若响应头尚未发送，可写入错误状态；已发送部分响应时应交给框架错误处理或结束连接。
1. [CLI命令行](https://nodejs.org/api/cli.html)（`man node`）

    ```shell
    node [options] [v8-options] [-e string | script.js | -] [--] [arguments ...]
    node inspect [-e string | script.js | - | <host>:<port>] ...
    node [--v8-options]
    ```

    1. 不带参数执行以启动交互式解释器。
    2. `-` 从标准输入读脚本，后续参数传给脚本。
    3. `--` 结束 Node 选项。若还没给脚本或用 `-e/-p`，接下来第一个参数当文件名，其余参数传给脚本。

    >`node -e "「js代码文本」"`：eval执行字符串；`node -p "「js代码文本」"`：eval执行字符串（`-e`）并打印。
1. 抓包Node.js发起的http/https请求

    1. 本机全局代理到抓包软件、或用Proxifier等软件转发到抓包软件
    2. <details>

        <summary>或 代码设置Node.js发起请求时通过代理转发</summary>

        1. Node.js的`host`和`port`参数

            ```js
            const http = require("http");
            const req = http.request(
              {
                port: "8899",      // 代理端口
                host: "127.0.0.1", // 代理地址

                path: "http://127.0.0.1:8080/", // 访问地址
                method: "POST",
                headers: {
                  "Content-Type": "application/json; charset=UTF-8",
                },
              },
              (res) => {
                res.setEncoding("utf8");
                let body = "";
                res.on("data", (chunk) => {
                  body += chunk || "";
                });
                res.on("end", () => {
                  console.log(body); // body是POST请求后返回的响应body
                  // 响应体接收完成
                });
              }
            );

            req.on("error", (e) => {
              console.warn(e);
            });

            req.write(JSON.stringify({ a: "发起的请求body" })); // 保证：发起请求的body和请求头匹配
            req.end();
            ```
        2. [axios](https://github.com/axios/axios)的`proxy`参数
        3. 旧项目中的 [request](https://github.com/request/request) 也提供 `proxy` 参数。
        </details>
1. 最外层`return`语句

    CommonJS 文件外有函数包装，顶层 `return` 只结束当前模块，其他任务照跑。ES 模块顶层写 `return` 是语法错误。
1. Node.js可以用ES6 Module规范运行文件

    `.mjs` 是 ES 模块，`.cjs` 是 CommonJS。`.js` 通常看最近的 `package.json` 的 `type`，建议显式写明。Node.js 20.19.0 / 22.7.0 起，类型不明确时默认检测 ESM 专属语法。[模块判定规则](https://nodejs.org/api/packages.html#syntax-detection)

---
## 工具使用

### [Egg.js](https://github.com/eggjs/egg)

> 以下内容适用于 Egg 3.x 的经典 Loader + CommonJS 项目，使用前先确认项目版本。

1. Egg 基于 Koa，增加了目录约定、Loader、插件、配置、生命周期、多进程和日志等能力。

    - Application：承载具体业务，是最终启动单元。
    - Framework：应用的运行底座，可聚合团队通用能力。
    - Plugin：可复用能力，可提供 Service、中间件、配置和扩展。

    插件安装在 `dependencies` 中，由 `config/plugin.js` 开启，业务参数写在配置文件中。下面用 `egg-example` 代指已安装的插件，两个文件分别配置。

    ```js
    // config/plugin.js
    exports.example = {
      enable: true,
      package: 'egg-example',
    };

    // config/config.default.js
    exports.example = {
      endpoint: 'https://example.com',
    };
    ```

2. 推荐目录：

    ```text
    egg-project
    ├── config
    │   ├── config.default.js
    │   ├── config.local.js
    │   ├── config.unittest.js
    │   ├── config.prod.js
    │   └── plugin.js
    ├── app.js
    ├── agent.js
    ├── app
    │   ├── router.js
    │   ├── controller
    │   ├── service
    │   ├── middleware
    │   ├── extend
    │   └── schedule
    └── test
    ```

    Router 和 Controller 只属于应用；Service、中间件和扩展可由应用、框架或插件提供。

3. 运行环境与配置：

    ```text
    环境优先级：显式传给 Loader 的 env → config/env → EGG_SERVER_ENV → NODE_ENV
    配置加载：config.default.js → config.{env}.js → EGG_APP_CONFIG
    ```

    `NODE_ENV` 默认映射：未设置 → `local`、`test` → `unittest`、`production` → `prod`。代码通过 `app.config.env` 获取最终环境。

    自定义服务器环境：`NODE_ENV=production EGG_SERVER_ENV=sit npm start`

    - 本地复用测试环境配置，并叠加本地参数（以 macOS、Linux 为例，假设启动脚本沿用传入的环境变量）。

        ```js
        const { spawn } = require('node:child_process');

        const targetEnv = 'test3';
        const localOverrides = {    // 比如原本的 config.local.js 内容
          example: { timeout: 1000 },
        };

        spawn('npm', ['run', 'dev'], {
          stdio: 'inherit',
          env: {
            ...process.env,
            EGG_SERVER_ENV: targetEnv,
            EGG_APP_CONFIG: JSON.stringify(localOverrides),
          },
        });
        ```

        加载结果：`config.default.js → config.test3.js → localOverrides`。

        - 先确认启动脚本和 `config/env` 没有另行指定环境。切换配置也会切换数据库、队列等连接，先核对实际指向。
        - `localOverrides` 必须可 JSON 序列化，不要覆盖 `env`。
        - 当前环境是 `test3`，不会加载 `config.local.js` 或 `plugin.local.js`。
        - 如需保留完整的 `local` 语义，应在 `config.local.js` 中显式组合目标配置。

4. Loader：

    ```text
    加载单元：插件 → 底层框架 → 上层框架 → 应用
    App Worker 的主要加载顺序：plugin → config → extend → app.js
                            → service → middleware → controller → router
    ```

    - `agent.js` 由 Agent 进程加载。`app.js` 是 App Worker 的启动文件。
    - `app/extend` 的同名属性由后加载层覆盖。
    - `app/service` 出现同路径 Service 时启动报错。
    - 同名中间件文件由后加载层覆盖，但最终执行列表中不能重复。
    - 文件名会转为驼峰 API，如 `user_info.js` → `ctx.service.userInfo`。

5. 请求处理：

    - Router：定义 method、URL 和 Controller 映射。
    - Controller：校验输入、调用 Service、组织响应。
    - Service：处理业务逻辑、数据库和第三方服务调用。

    ```js
    // app/router.js
    module.exports = app => {
      app.router.get('/users/:id', app.controller.user.show);
    };
    ```

    ```js
    // app/controller/user.js
    const { Controller } = require('egg');

    class UserController extends Controller {
      async show() {
        const { id } = this.ctx.params;
        if (!/^\d+$/.test(id)) this.ctx.throw(400, 'invalid user id');

        const user = await this.ctx.service.user.find(id);
        if (!user) this.ctx.throw(404, 'user not found');

        this.ctx.body = user;
      }
    }

    module.exports = UserController;
    ```

    ```js
    // app/service/user.js，先用一条本地数据试路由
    const { Service } = require('egg');

    class UserService extends Service {
      async find(id) {
        return id === '1' ? { id, name: 'Alice' } : null;
      }
    }

    module.exports = UserService;
    ```

    e.g. `GET /users/1` 返回用户，`GET /users/2` 找不到用户，返回 404。`GET /users/abc` 的 id 格式不对，在 Controller 就返回 400，不会调用 Service。

    请求数据放在 `ctx`，不要写入 `app`。跨 Worker 或多机共享状态应使用外部存储。

6. 中间件：

    ```js
    // app/middleware/request_time.js
    module.exports = options => {
      return async function requestTime(ctx, next) {
        const start = Date.now();
        try {
          await next();
        } finally {
          ctx.set(options.header, `${Date.now() - start}ms`);
        }
      };
    };

    // config/config.default.js
    exports.middleware = ['requestTime'];
    exports.requestTime = {
      header: 'X-Response-Time',
      match: '/users',
    };
    ```

    `middleware` 数组决定启用和执行顺序。进入中间件时先 `coreMiddleware`，后 `appMiddleware`。`match` 和 `ignore` 不能同时设置。

    >再请求 `GET /users/1`，成功响应会多一个 `X-Response-Time` 头。这里量到的是等待下游中间件执行的时间，不包含浏览器接收完整响应的时间。

7. 生命周期与定时任务：

    ```text
    configWillLoad → configDidLoad → didLoad → willReady
    → didReady → serverDidReady → beforeClose
    ```

    耗时初始化放进异步生命周期，`beforeClose` 释放资源。定时任务放 `app/schedule`。`worker` 表示**每台机器**选一个 Worker 跑。整个集群只想跑一次，要用分布式锁、消息队列或独立调度平台。

8. 日志、安全与部署：

    - 请求使用 `ctx.logger`，应用级任务使用 `app.logger`，Agent 使用 `agent.logger`。
    - 不记录密码、Token、完整 Cookie 或未经脱敏的个人信息。
    - 保持安全插件开启，不全局关闭 CSRF；限制请求体、上传文件和批量操作大小。
    - SQL 使用参数化查询；出站请求使用域名白名单，防止 SSRF。
    - `npm run dev` 默认使用 `local`，`npm test` 使用 `unittest`。
    - 生产环境显式设置 `NODE_ENV=production EGG_SERVER_ENV=prod`。
    - 容器中以前台模式运行，并通过 `SIGTERM` 优雅退出。

### [Koa](https://github.com/koajs/koa)
关键点：级联（洋葱模型）、通过 `ctx` 在中间件间传递数据、用 `ctx.body` 设置响应体。

1. 级联（Cascading）。调用 `next()` 进入下游中间件，等下游执行完，再回到上游。中间件链正常结束后，Koa 根据 `ctx` 发送响应。

    ```js
    const Koa = require('koa')
    const app = new Koa()

    // 单次请求按①②③④⑤⑥执行，最后发送响应

    app.use(async (ctx, next) => {
      // ①
      await next()
      // ⑥
    })

    app.use((ctx, next) => {
      // ②
      return next().then(() => {
        // ⑤
      })
    })

    app.use((ctx, next) => {
      // ③
      return next()
    })

    app.use(async ctx => {
      // ④
      ctx.body = "OK"
    })

    app.use(async ctx => {
      // 前一个中间件没有执行`next`，因此后面的中间件不再被执行
    })

    app.listen(3000, '127.0.0.1')
    ```

    >1. 只写 `next()`，下游异步任务还没做完，请求就可能返回。要等它完成，用 `await next()` 或 `return next()`。
    >2. 是否继续由当前中间件决定。匹配到路由的处理函数也可以调用 next()。
    >3. 不允许一个中间件中执行多次`next`（[koa-compose源码](https://github.com/koajs/compose/blob/master/index.js#L36)）。

    - e.g. 最外层记日志，中间层做鉴权，最内层处理业务。请求进来按顺序执行，`await next()` 返回时顺序倒过来。外层就能读到下游写的结果、记录耗时，也能用 `try-catch` 统一接住下游异常。想换鉴权方式，改对应那层即可。
2. `const app = new Koa()`实例

    1. `app.context`

        各请求的 `ctx` 共用的原型，适合挂数据库连接池等共享服务。
    2. `app.env`

        获取`NODE_ENV`的值（默认：`'development'`）
    3. `app.use(async (上下文, next) => {})`

        使用中间件
    4. `app.callback()`

        返回一个函数，用于`http.createServer()`的第一个参数
    5. `app.listen(数字)`

        创建并返回HTTP服务器

        - <details>

            <summary>语法糖</summary>

            等价于：

            ```js
            const http = require('http');
            const Koa = require('koa');
            const app = new Koa();
            http.createServer(app.callback()).listen(数字);
            ```
            </details>
    6. `app.on('error', (err, ctx) => {})`

        >[koa的错误处理](https://github.com/koajs/koa/blob/master/docs/error-handling.md)。

        请求链里抛错或返回的 Promise 拒绝（含 `await next()` 传回的错误），Koa 默认触发 `app` 的 `error` 事件。脱离请求链的异步任务自己处理错误。
    7. `app.keys = `

        设置签名的cookie密钥

    - 其他

        1. `app.maxIpsCount`

            从代理 ip 消息头读取的最大ip数（默认：`0`，表示无限）
        2. `app.middleware`

            所有用到的中间件的引用（数组）。
        3. `app.proxy = `

            设为 `true` 后，Koa 会信任代理转发的 IP、协议、主机名等信息。只在应用入口受控、可信代理会清理或重写相关请求头时开启。代理层数固定时，还可用 `maxIpsCount` 限制读取的 IP 数量。
        4. `app.proxyIpHeader`

            代理 ip 消息头（默认：`'X-Forwarded-For'`）
        5. `app.subdomainOffset`

            `.subdomains`忽略的偏移量（默认：`2`）
        6. `app.emit(事件名[, ...args])`

            发起一个`EventEmitter`事件。
        7. `app.request`
        8. `app.response`
3. 上下文（context）

    每个请求有自己的 `ctx`，同一次请求的中间件共用它。`app.context` 上的对象会被所有请求共享，所以当前用户等信息放到 `ctx.state`。

    ```js
    // 假设已有连接池 db 和查询用户的方法 getCurrentUser
    app.context.db = db

    app.use(async (ctx, next) => {
      ctx.state.user = await getCurrentUser(ctx.db, ctx)
      await next()
    })

    app.use(ctx => {
      ctx.body = ctx.state.user?.name ?? '未登录'
    })
    ```

    - HTTP响应的内容：所有中间件执行结束之后的`ctx.body`值

    1. `.request`

        Koa的`Request`

        1. `.header` === `.request.header` === `.headers` === `.request.headers`
        1. `ctx.header` 和 `ctx.headers` 只提供 getter。要写**响应头**用 `ctx.set(头名, 值)`，修改请求头不会把它发给客户端。
        1. `.method` === `.request.method`
        1. `.method=` === `.request.method=`
        1. `.request.length`
        1. `.url` === `.request.url`
        1. `.url=` === `.request.url=`
        1. `.originalUrl` === `.request.originalUrl`
        1. `.origin` === `.request.origin`
        1. `.href` === `.request.href`
        1. `.path` === `.request.path`
        1. `.path=` === `.request.path=`
        1. `.query` === `.request.query`

            >e.g. 请求 `/?q=a%252Fb`，`ctx.querystring` 是 `q=a%252Fb`，`ctx.query.q` 已经是 `a%2Fb`。再调用一次 `decodeURIComponent` 就变成了 `a/b`，含义变了。
        1. `.query=` === `.request.query=`
        1. `.querystring` === `.request.querystring`
        1. `.querystring=` === `.request.querystring=`
        1. `.request.body`（由请求体解析中间件提供，Koa 核心不解析请求体）
        1. `.request.search`
        1. `.request.search=`
        1. `.host` === `.request.host`
        1. `.hostname` === `.request.hostname`
        1. `.request.URL`
        1. `.request.type`
        1. `.request.charset`
        1. `.fresh` === `.request.fresh`
        1. `.stale` === `.request.stale`
        1. `.socket` === `.request.socket`
        1. `.protocol` === `.request.protocol`
        1. `.secure` === `.request.secure`
        1. `.ip` === `.request.ip`
        1. `.ips` === `.request.ips`
        1. `.subdomains` === `.request.subdomains`
        1. `.is()` === `.request.is()`
        1. `.accepts()` === `.request.accepts()`
        1. `.acceptsEncodings()` === `.request.acceptsEncodings()`
        1. `.acceptsCharsets()` === `.request.acceptsCharsets()`
        1. `.acceptsLanguages()` === `.request.acceptsLanguages()`
        1. `.request.idempotent`
        1. `.get(请求头名)` === `.request.get(请求头名)`获取请求头中某个请求头的值
    2. `.response`

        Koa的`Response`

        1. `.response.header` === `.response.headers`
        1. `.body` === `.response.body`
        1. `.body=` === `.response.body=`
        1. `.response.socket`
        1. `.status` === `.response.status`
        1. `.status=` === `.response.status=`
        1. `.message` === `.response.message`
        1. `.message=` === `.response.message=`
        1. `.length` === `.response.length`
        1. `.length=` === `.response.length=`
        1. `.type` === `.response.type`
        1. `.type=` === `.response.type=`
        1. `.headerSent` === `.response.headerSent`
        1. `.redirect()` === `.response.redirect()`
        1. `.attachment()` === `.response.attachment()`
        1. `.response.get()`
        1. `.set()` === `.response.set()`
        1. `.append()` === `.response.append()`
        1. `.remove()` === `.response.remove()`
        1. `.lastModified` ≈ `.response.lastModified`
        1. `.lastModified=` === `.response.lastModified=`
        1. `.etag` ≈ `.response.etag`
        1. `.etag=` === `.response.etag=`
        1. `.response.is()`
        1. `.response.vary()`
        1. `.response.flushHeaders()`
    3. `.state`

        推荐的命名空间，用于通过中间件传递信息。

        ```js
        // 前面的中间件设置
        ctx.state.属性1 = 值

        // 后面的中间件读取
        ctx.state.属性1
        ```
    4. `.app`

        应用程序实例引用（`const app = new Koa()`）。
    5. `.cookies`

        >使用[cookies](https://github.com/pillarjs/cookies)模块。

        1. `.cookies.get(名[, options])`
        2. `.cookies.set(名[, 值 [, options]])`
    6. `.throw([状态[, 信息[, properties]]])`

        抛出错误（可以被`try-catch`捕获处理）
    7. `.assert(值[, status[, 信息[, properties]]])`

        当 `!值` 成立时抛出类似 `.throw()` 的错误。`0`、空字符串、`null`、`undefined` 等都会触发。

        e.g. `ctx.assert(ctx.state.user, 401, 'User not found. Please login!');`
    8. `.req`

        Node.js 原生的请求对象（HTTP/1.x 下是 `http.IncomingMessage`）。
    9. `.res`

        Node.js 原生的响应对象（HTTP/1.x 下是 `http.ServerResponse`）。

        - Koa 默认负责发送响应。直接操作下面的属性和方法可能让中间件无法再改状态、响应头或响应体。

            1. ~~`res.statusCode`~~
            2. ~~`res.writeHead()`~~
            3. ~~`res.write()`~~
            4. ~~`res.end()`~~
    10. ~~`.respond`~~

        是否绕过Koa的`Response`。
4. 调试模式

    运行前添加环境变量：`DEBUG=koa*`

### [express](https://github.com/expressjs/express)
1. 路由按注册时的路径与 HTTP 方法匹配。普通中间件可结束响应，或调用 next() 把控制交给后续匹配项。
2. 错误处理中间件放在路由后，保留四个参数 `(err, req, res, next)`。Express 4 的异步拒绝手动传 `next(err)`，Express 5 会自动转发处理函数返回的 Promise 拒绝。如果响应头已经发出，错误处理中间件里用 `return next(err)` 交给后面的错误处理逻辑，别再写一份错误响应。[Express 错误处理](https://expressjs.com/en/guide/error-handling/)

- express 与 koa 对比

    | 区别 | express | koa |
    | :--- | :--- | :--- |
    | 中间件模型 | next() 继续匹配，不能用 await next() 等待下游完成 | await next() 等待下游返回 |
    | 捕获错误 | next(err) 进入后续错误处理中间件 | 上游可用 try/catch 包住 await next() |
    | 响应机制 | res.send()、res.json() 或 res.end() 结束响应 | 通常由框架在中间件链完成后发送 ctx.body |
    | 内置能力 | 路由、静态文件、请求体解析等 | 路由和请求体解析通常由独立中间件提供 |

### [pm2](https://github.com/Unitech/pm2)
让应用在后台运行，管理进程、重启策略和日志。Node.js 网络应用还能用 cluster 模式让多个进程分担请求。

1. [`pm2` CLI](https://pm2.keymetrics.io/docs/usage/pm2-doc-single-page/)

    `pm2` +

    1. `start`、`stop`、`restart`、`startOrRestart`、`delete`、`reload` + 执行文件、进程名/进程id/all、配置脚本（.js、.json、.yml）

        1. `start 执行文件或配置脚本`

            1. `-- 「参数，以空格分隔」`

                传递进执行脚本。只能用在命令行最后，`--`之后的所有内容都将当做是参数。
            2. `--node-args="「参数」"`

                >相同：`--interpreter-args="「参数」"`。

                传递给Node.js的`node`运行命令（不是~~传递进执行脚本~~），如：`--inspect`。
            3. `--log 「合并日志路径」`

                1. `--output 「标准输出日志路径」`
                2. `--error 「标准错误日志路径」`
            4. `-i 「进程数：max、-1、数字」`

                cluster模式。

                1. `--merge-logs`

                    当多进程使用同一个进程名时，不用进程id区分log文件（同名的多进程写到同一个log文件）。
            5. `--watch`

                监听文件变化并重启应用。开了监听，单独 `pm2 stop 应用名` 后改文件仍可能触发重启。要一起停掉监听，用 `pm2 stop 应用名 --watch`。

                1. `--ignore-watch="「文件或文件夹」"`
            6. `--interpreter=bash/python/ruby/coffee/php/perl/node`

                使用其他语言的解释器时，可以在配置文件里设 `exec_mode: "fork"`、`interpreter: "解释器路径"`。
            7. `--max-memory-restart 「数字」K/M/G`

                PM2 默认约每 30 秒检查一次内存，超过阈值后重载或重启应用。进程实际占用可能暂时超过这个数值。
            8. `--restart-delay 「毫秒数」`，e.g. `--restart-delay 3000` 表示延迟 3 秒重启。
            9. `--time`

                每行log前缀添加时间戳
            10. `--env 「环境名」`

                使用配置脚本中的`env_「环境名」`的环境变量配置。不传则默认使用配置脚本中`env`的环境变量配置。

                ><details>
                ><summary>e.g.</summary>
                >
                >配置文件里单个应用的相关字段。默认 `DEBUG` 是 `this`，传 `--env xx` 时覆盖成 `that`。
                >
                >```json
                >{
                >  "env": { "DEBUG": "this" },
                >  "env_xx": { "DEBUG": "that" }
                >}
                >```
                ></details>
            11. `--cron 「cron格式」`

                cron形式的自动重启配置
            12. `--no-daemon`

                不使用pm2自己的守护进程运行——前台运行（pm2默认后台运行，start后命令行就退出）。

        2. `stop all或进程名或进程id或执行文件或配置脚本`
        3. `restart all或进程名或进程id或执行文件或配置脚本`
        4. `startOrRestart 配置脚本`，启动还没运行的应用，重启已在运行的应用。
        5. `delete all或进程名或进程id或执行文件或配置脚本`，停止并从 PM2 列表移除。`stop` 则保留列表项。
        6. `reload all或进程名或进程id或配置脚本`

            cluster 模式的 `reload` 依次重启各进程。应用要正确报告就绪、排空请求才能减少中断。重载超时可能回退到 `restart`。
        7. `start/stop/restart/startOrRestart/delete/reload 配置脚本 --only 「进程名」`

            仅对某一个进程进行操作。

        >若使用配置脚本，则命令行参数大部分会被忽略（除了部分参数，如：`--env`、`--only`、等）。

        - 命令行参数都可以用配置脚本设置，参考：[pm2: Attributes available](https://pm2.keymetrics.io/docs/usage/application-declaration/#attributes-available)。
    2. `ecosystem/init`

        初始化`ecosystem.config.js`文件。
    3. `list/ls/l/status`
    4. `monit`
    5. `logs`

        1. `「进程名」`
        2. `--json`
        3. `--format`
    6. `reloadLogs`

        重载所有logs。
    7. `flush`

        清空所有logs。
    8. `describe 「进程id或进程名」`
    9. `show 「进程id或进程名」`
    10. `ping`

        检查 PM2 守护进程能否响应。没在运行时，这条命令还会启动它。
    11. `kill`

        停止 PM2 守护进程及其管理的应用。之后再运行需要守护进程的命令会启动新的守护进程。

        >只想停止某个应用时，用 `pm2 stop 应用名`，避免影响同一个 PM2 管理的其他应用。
    12. 系统重启或pm2自己的重启

        >重启信息记录在：`$HOME/.pm2/dump.pm2`。

        1. `startup` 生成开机启动配置，按提示完成系统服务注册。
        2. `save` 保存当前要恢复的进程列表。增删应用后需要重新保存。
        3. `unstartup` 移除开机启动配置。
        4. `resurrect` 手动恢复上次保存的进程列表。
    13. `serve 「文件路径，默认：./」 「端口号，默认：8080」`

        静态服务。
    14. `install 「模块名」`

        1. `pm2 install typescript` -> `pm2 start app.ts --watch`
    15. `update`

        更新在内存中运行的pm2。

        >先在全局更新`npm install pm2@latest -g`，然后再更新在内存中运行的pm2。
    16. `deploy`

        部署、发布。
