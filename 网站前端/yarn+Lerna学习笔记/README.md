# [yarn](https://github.com/yarnpkg/yarn)+[Lerna](https://github.com/lerna/lerna)学习笔记

## 目录
1. [yarn](#yarn)
1. [Lerna](#lerna)
1. [Monorepo方案](#monorepo方案)
1. [仓库管理方案对比：Git Submodule、MultiRepo、MonoRepo](#仓库管理方案对比git-submodulemultirepomonorepo)

---
### yarn
>备注：本节主要记录 Yarn Classic（v1）。Yarn Berry（v2+）的配置文件、PnP 依赖解析和部分命令行为与 v1 有差异，使用前需按项目实际 Yarn 版本核对。

1. [`.yarnrc`](https://classic.yarnpkg.com/en/docs/yarnrc)

    ```text
    registry "https://mirrors.tencent.com/npm/"
    ```
2. [`yarn`CLI](https://classic.yarnpkg.com/en/docs/cli/)

    1. `yarn init`

        初始化`package.json`。

    >`package.json` 声明接受哪些版本，`yarn.lock` 记下实际解析到了哪些版本。`add`、`remove` 等命令会按需更新这两个文件。

    2. `yarn add 「包名」[@「version或tag」]`

        新增或更新某个依赖包。

        >默认加入dependencies。

        1. `--dev`或`-D`加入devDependencies
        2. `--peer`或`-P`加入peerDependencies

            e.g. 插件要求宿主提供某个版本范围的React，就写进 `peerDependencies`。安装时检查版本是否兼容，避免插件和宿主各用一份不兼容的React。
        3. `--optional`或`-O`加入optionalDependencies

        >e.g. 不指定版本，`yarn add foo` 这次解析到 `1.2.3`，默认写入 `package.json` 的通常是 `^1.2.3`，`yarn.lock` 里才是 `1.2.3`。显式指定了范围，Yarn Classic 会保留该范围。

        4. `--tilde` 或 `-T` 在上例中写入 `~1.2.3`，允许升级到 `1.2.4`，不含 `1.3.0`。
        5. `--exact` 或 `-E` 在上例中写入精确版本 `1.2.3`。

        - 安装指定不同路径的包

            1. `yarn add 「file:/path/to/local/folder或.tgz」`从本地文件系统安装
            2. `yarn add 「git路径」`
            2. `yarn add 「http路径」`
    3. `yarn remove 「包名」`

        移除某个依赖包。
    4. `yarn upgrade [「包名」[@「version或tag」]]`

        >仅指定包名时按 `package.json` 已声明的范围更新。显式指定版本或 tag（如 `yarn upgrade foo@^2.0.0`），也会更新 `package.json` 中的声明。[Yarn Classic `upgrade`](https://classic.yarnpkg.com/en/docs/cli/upgrade/)

        更新某个或所有依赖包。

        - 更新依赖包并更新`package.json`、`yarn.lock`

            >使用[syncyarnlock](https://github.com/vasilevich/sync-yarnlock-into-packagejson)。

            ```shell
            yarn global add syncyarnlock          # install syncyarnlock globally
            yarn upgrade [「包名」[@「version或tag」]] # update dependencies, updates yarn.lock
            syncyarnlock -s -k                    # updates package.json with versions installed from yarn.lock
            yarn install                          # updates yarn.lock with current version constraint from package.json
            ```

        - `yarn upgrade-interactive`

            交互式更新。
    5. `yarn global` +

        1. `add`、`remove`、`upgrade`、`upgrade-interactive`
        2. `bin`（打印bin安装的目录）、`dir`（打印packages安装的目录）
        3. `list`（打印已安装的packages）

        全局操作。
    6. `yarn outdated`

        检查过时的包依赖。
    7. `yarn`或`yarn install`

        >[yarn: install](https://classic.yarnpkg.com/en/docs/cli/install)。

        如果 `yarn.lock` 已经满足 `package.json`，就按锁定的版本安装。缺少锁文件或依赖声明变了，才需要重新解析相应的依赖。

        1. `--force`强制重新下载。
        2. `--flat` 每个包名只允许一个版本。不同依赖要求的版本有冲突时，要选一个版本并写入 `package.json` 的 `resolutions`，还得自己确认是否兼容。
        3. `--production` 跳过项目的 `devDependencies`。
        4. CI 里先提交 `yarn.lock`，再用 `yarn install --frozen-lockfile`。需要更新锁文件时直接报错，方便发现漏提交的变更。新版 Yarn 对应 `yarn install --immutable`。

        - 其他

            1. `yarn run env`列出脚本运行时可用的环境变量
            2. `yarn run`列出包里所有可运行的脚本
    8. `yarn [run]` + `「脚本名」 [「多个参数」]`

        执行`package.json`的`scripts`中的脚本。

        1. `--mutex 「file 或 network」`确保任意给定时间只有一个实例运行（并且避免冲突）。
        2. `--verbose`详细日志

        - 同一个 `yarn run build`，在哪儿找 `build`？

            1. Yarn Classic 先找当前包的 `scripts`，也能执行本地 `node_modules/.bin/` 里的命令。省掉 `run` 时，Yarn 内置命令优先。
            2. [新版 yarn run](https://yarnpkg.com/cli/run#details) 先找当前 workspace 的脚本，再找它依赖的包提供的命令。还没找到，且脚本名带 `:`（e.g. `build:docs`），整个项目又只有一个 workspace 定义了它，就到那个 workspace 执行。
    9. `yarn create 「包名」 [「参数」]`

        >类似`npx`功能。

        1. 先全局安装`create-「包名」`到最新版本；
        2. 再运行`create-「包名」 [「参数」]`（`「包名」`里package.json的`bin`命令）。

        >e.g. `yarn create react-app my-app`等价于`yarn global add create-react-app`+`create-react-app my-app`。该例仅用于说明`yarn create`机制；`create-react-app`已进入弃用/维护状态，新 React 项目优先使用 React 官方推荐框架或 Vite、Rsbuild 等现代构建工具。
    10. `yarn config` + `set`、`get`、`delete`、`list` + `--global`或`-g`

        设置或查看配置。

        >e.g. `yarn config get registry -g`、`yarn config set registry "https://mirrors.tencent.com/npm/" -g`
    11. 其他

        1. `yarn autoclean`
        2. `yarn bin`
        3. `yarn cache clean`
        4. `yarn check`
        5. `yarn generate-lock-entry`
        6. `yarn import`
        7. `yarn info`
        8. `yarn licenses`
        9. `yarn link`、`yarn unlink`
        10. `yarn list或ls [--depth=「数字」]`
        11. `yarn owner` + `list`、`add`、`remove`
        12. `yarn pack`

            创建依赖包的一个gzip压缩文件。
        13. `yarn tag`
        14. `yarn team`
        15. `yarn version`
        16. `yarn versions`
        17. `yarn why 「包名」`

            显示为什么安装软件包，详细说明哪些其他软件包依赖于它，或者是否明确标记为package.json清单中的依赖项。
        18. `yarn workspace`
        19. `yarn workspaces`
        20. `yarn login`、`yarn publish`、`yarn logout`

            发布相关。
        21. `yarn help`

### Lerna
>备注：Lerna 自 2022 年起由 Nx 团队维护，现代版本通常与 npm/yarn/pnpm workspaces、Nx 能力结合使用；下文的 `bootstrap`、`add`、`link` 在 v7 起默认移除，v9 起彻底移除。新版本由包管理器的 workspaces 安装、链接依赖。[Lerna 迁移说明](https://lerna.js.org/docs/legacy-package-management)

- 文件结构

    ```text
    .
    ├── packages/
    |   ├── 项目1
    |   └── 项目2
    ├── lerna.json
    └── package.json
    ```

1. `lerna.json`

    >下面保留旧版 `bootstrap` 的写法。示例为了说明字段加了注释，写入 JSON 时去掉注释。Lerna 9 项目还要去掉 `command.bootstrap`。

    ```jsonc
    {
      // 当前版本或 `independent`
      "version": "1.1.3",

      // 指定运行命令：`npm`（默认）或`yarn`
      "npmClient": "npm",

      // 计算哪些包有变化时，忽略匹配的文件。e.g. 只修正 README.md 的错字
      "ignoreChanges": ["ignored-file", "**/*.md"],

      "command": {
        "publish": {

          // 执行发布版本更新时的自定义提交消息
          "message": "chore(release): publish",

          // 发布用的registry
          "registry": "https://npm.pkg.github.com"
        },
        "bootstrap": {

          // 运行 lerna bootstrap 时跳过名称匹配的包
          "ignore": "component-*",

          // 该字符串数组中的参数将在 lerna bootstrap 命令期间直接传递给 npm install
          "npmClientArgs": ["--no-package-lock"],

          // 该通配符的数组会在 lerna bootstrap 运行时限制影响的范围
          "scope": []
        }
      },

      // 子包目录的 glob 模式
      "packages": ["packages/*"]
    }
    ```

>[Lerna官方文档](https://lerna.js.org/docs/introduction)

2. 初始化

    1. 固定模式（默认）

        `lerna init`，统一管理版本号。正常发版时只有需要发布的包跟进新版本，各包的版本号仍可能不一样。
    2. 独立模式

        `lerna init --independent`，各自独立管理版本号。
3. 发布

    先用 `lerna changed` 看有哪些包变了，再确认发布源、包名、版本和权限。直接运行 `lerna publish` 默认会走 `lerna version` 的流程，随后还会把待发布的包发到 registry。
4. 其他命令

    1. `lerna version`

        更新待发版的包的版本号。默认还会创建 Git 提交、打标签并推送到远端，这一步不上传 npm 包。
    2. `lerna bootstrap`

        将本地包链接在一起并安装剩余的包依赖项（旧版本常用；现代 Lerna/workspaces 项目通常交给包管理器安装和链接依赖）。
    3. `lerna list`

        列出本地包
    4. `lerna changed`

        列出自上次标记发布以来发生变化的本地包
    5. `lerna diff`

        自上次发布以来的所有包或单个包的区别
    6. `lerna exec`

        在每个包中执行任意命令
    7. `lerna run`

        在定义了该脚本的各个包里执行它。e.g. `lerna run build --scope packageB` 只选中 `packageB` 运行 `build`。
    8. `lerna add`

        向匹配的包添加依赖关系

        >建议改成：`yarn workspace 「包内的package.json的name」 add 「依赖库」`
    9. `lerna clean`

        删除所选子包的 `node_modules` 目录，保留根目录的 `node_modules`。
    10. `lerna import`

        将一个包导入到带有提交历史记录的Monorepo中
    11. `lerna link`

        将所有相互依赖的包符号链接在一起
    12. `lerna create`

        创建一个新的由lerna管理的包
    13. `lerna info`

        打印本地环境信息

### Monorepo方案
Monorepo把多个应用和公共库放在一个Git仓库。e.g. 改组件库时，顺手把用它的页面一起改了，一次提交就能看全。依赖、构建配置可以共用。代价是仓库变大，每次全量构建耗时，还要留意幽灵依赖。

1. Lerna + Yarn workspaces

    <details>
    <summary>使用</summary>

    >用 Yarn 安装和链接依赖，用 Lerna 管理版本和发布。下面的命令以 Yarn Classic 为例。

    1. 在根目录的 `package.json` 里配置 `{ "private": true, "workspaces": ["packages/*"] }`。各个子包写好自己的 `package.json`，再回到根目录执行 `yarn install`。

        e.g. `packages/a` 的 `name` 是 `packageA`，版本是 `1.2.3`。`packageB` 在 `dependencies` 里写 `"packageA": "^1.0.0"`，就能链接到本地的 `packageA`。若写的是 `^2.0.0`，本地版本不满足，Yarn Classic 会尝试从 registry 安装。新版 Yarn 还可以用 `workspace:` 协议指定本地依赖。

        >这里认的是 `package.json` 的 `name`，目录名可以不一样。旧项目用 `lerna bootstrap --npm-client yarn --use-workspaces`，这里直接用 `yarn install`。
    2. 清理环境

        ```shell
        lerna clean         # 删除各包下的node_modules（根目录的不删）
        ```
    3. 增加、去除依赖

        ```shell
        yarn workspace packageB remove packageA # 给packageB去除packageA
        yarn remove -W packageA                 # 从根 package 的依赖声明中移除 packageA
        # add 同理
        ```
    4. 执行scripts

        ```shell
        yarn script1                        # 在根目录执行该项目的 script1

        yarn workspace package1 run script1 # 在package1中执行script1

        yarn workspaces run script1         # 所有package均执行script1（若有任何package不存在script1则报错）
        ```
    </details>

    - 问题

        1. 根目录执行 `yarn install` 默认会安装整个项目的依赖。新版 Yarn 可以用 `yarn workspaces focus packageB` 只安装 `packageB` 及其所需的依赖。
        2. Yarn Classic 和 npm 3+ 默认会尽量把依赖提升到上层 `node_modules`，减少重复安装。

            >npm@2-会嵌套安装node_modules（每个依赖都会在各自的node_modules内完整安装自己的依赖，嵌套地狱）

            同一个包在根目录只能放一个版本，其他版本还得嵌套安装。同一版本也可能在不同子目录装好几份，带来两个问题。

            1. **幽灵依赖**（phantom dependencies）。A装了lodash，B没声明却也能用。哪天A不用了，B就可能跑不起来。
            2. **依赖分身**。同一版本装了多份，代码可能拿到不同的实例。

            >锁文件能固定解析结果，解决不了漏写依赖的问题。B 的代码用到了 lodash，就在 B 的 `package.json` 里声明它。
2. **pnpm**

    >[依赖管理（npm、yarn、pnpm）](../Node.js学习笔记/README.md#依赖管理npmyarnpnpm)。

    pnpm用内容寻址存储复用文件，常用硬链接、软链接组织依赖。默认隔离布局下，项目更难误用没声明的包。遇到不同的peer依赖组合，同一版本仍可能有不同实例。
3. [rush](https://rushjs.io/zh-cn/)
4. [nx](https://github.com/nrwl/nx)

### 仓库管理方案对比：Git Submodule、MultiRepo、MonoRepo
1. Git Submodule（Git子模块仓库）：

    >主仓库用 `gitlink` 记录子模块路径和具体的提交，`.gitmodules` 里配置路径、仓库地址等。刚克隆主仓库，可以用 `git submodule update --init --recursive` 检出它记录的版本。子模块推了新提交，主仓库也要提交新的引用，其他人才会跟着更新。

    1. 优点：方便项目回馈更改
    2. 缺点：协同开发**分支多**、子模块数量多，管理成本高
2. MultiRepo：

    1. 优点：模块划分清晰，每个模块都是**独立**的 repo，利于团队协作
    2. 缺点：由于依赖关系，所以版本号需要手动控制、调试麻烦、issue难以管理
3. Monorepo：

    ><https://monorepo.tools>

    1. 优点：跨包修改可以一起提交和评审，配好 workspaces 后，本地调试也不用逐个 `npm link` 或 `yarn link`。
    2. 缺点：仓库变大，全量构建、测试的成本更高。想只跑受影响的包，还得维护好依赖关系。e.g. 改了组件库，用到它的页面也要测。
