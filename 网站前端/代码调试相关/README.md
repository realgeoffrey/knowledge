# 代码调试相关

## 目录
1. [前端调试方式](#前端调试方式)

    1. [JS](#js)
    1. [PC端](#pc端)

        1. [Node.js调试](#nodejs调试)
    1. [WAP端](#wap端)

        1. [WebView调试](#webview调试)
        1. [其他语言2Native调试](#其他语言2native调试)
        1. [其他调试方法](#其他调试方法)
    1. [浏览器调试（以Chrome为主）](#浏览器调试以chrome为主)
1. [服务端调试](#服务端调试)

---
## 前端调试方式

### JS
1. 展示：`console.log/info/warn/error`（`alert`）

    >`console.log(obj)` 之后改了obj，再展开控制台里的对象，看到的可能已经是改后的值。留意提示「Value below was evaluated just now」。

    - 更好的展示：

        1. 缩进：`console.groupCollapsed/group`至`console.groupEnd`
        2. 表格：`console.table`
2. 调用栈：`console.trace`
3. 执行时间：`console.time`至`console.timeEnd`

- 监控告警

    根据错误日志，找到错误根源。

    1. 根据错误堆栈定位源码

        >记录发布版本、出错文件、行号和列号，用同一次构建的 source map 还原。若版本对不上，可能跳到无关代码。
    2. 记录报错环境（系统、App 版本、浏览器或 WebView 版本）

        >先比较各版本的出错比例，再选相同环境复现。User-Agent 可能被精简，只能作为线索。

### PC端
>1. 应用暴露了兼容 [Chrome DevTools Protocol](https://github.com/chromedevtools/devtools-protocol) 的调试目标后，可用 Chrome 的 [DevTools](https://developers.google.com/web/tools/chrome-devtools/) 连接。具体能用哪些面板，还取决于目标实现了哪些接口。
>2. Safari 的「开发」菜单可检查应用开放调试的 `WKWebView` 或 JavaScriptCore 的 `JSContext`。[WebKit 检查机制](https://webkit.org/blog/13936/enabling-the-inspection-of-web-content-in-apps/)

1. Sources 在源码行号处打断点，或在代码里加 `debugger`。暂停后看 Call Stack 找调用者，看 Scope 核对变量的值。
2. Elements 选中节点，右键选 Break on，可在子树修改、属性修改或节点移除时暂停，反查是哪段脚本改了 DOM。

#### Node.js调试

- 基本原则：

    1. 先用日志确认流程：`console.log/info/warn/error`、`console.trace`、`console.time/timeEnd`；复杂项目优先用已有logger（如Egg.js的`ctx.logger`、`app.logger`）。
    2. 断点调试用Node.js Inspector：`node --inspect app.js`会立即执行并开放本地调试端口；`node --inspect-brk app.js`会在用户代码执行前暂停。默认监听`127.0.0.1:9229`，换端口用`--inspect=9230`或`--inspect-brk=9230`。
    3. 启动命令管环境变量、`ts-node`、Babel/TypeScript转译、`nodemon` 和Egg.js插件。Chrome/Edge DevTools、Cursor/VS Code、WebStorm作为Inspector客户端连上进程，项目代码和 `node_modules` 里的依赖都能调试。
    4. 不要把Inspector绑定到公网或`0.0.0.0`；远程调试优先走SSH隧道。

1. Cursor/VS Code调试Node.js项目

    - 优先用 JavaScript Debug Terminal（JavaScript 调试终端）。也可在 VS Code 命令面板运行 `Debug: Toggle Auto Attach`，选 `smart` 或 `always` 后新建集成终端。按平时的命令启动，单文件用 `node xxx.js`，Egg.js 用 `npm run dev`。

        > 需要指定Node版本时，先在终端执行`nvm use 版本号`，或在固定配置里按需加`runtimeVersion`。

    - <details>

        <summary>需要固定配置时，再建<code>.vscode/launch.json</code></summary>

        ```json
        {
          "version": "0.2.0",
          "configurations": [
            {
              "type": "node",
              "request": "launch",
              "name": "Node: 当前文件",
              "program": "${file}",
              "cwd": "${workspaceFolder}",
              "console": "integratedTerminal",
              "skipFiles": ["<node_internals>/**"]
            },
            {
              "type": "node",
              "request": "launch",
              "name": "npm: dev",
              "runtimeExecutable": "npm",
              "runtimeArgs": ["run", "dev", "--", "--inspect"],
              "cwd": "${workspaceFolder}",
              "console": "integratedTerminal",
              "autoAttachChildProcesses": true,
              "skipFiles": ["<node_internals>/**"]
            },
            {
              "type": "node",
              "request": "attach",
              "name": "Attach: 9229",
              "port": 9229,
              "restart": true,
              "skipFiles": ["<node_internals>/**"]
            }
          ]
        }
        ```

        用法：

        1. `Node: 当前文件`：适合普通`.js`脚本、临时复现和工具脚本。若依赖TypeScript/Babel转译、ESM loader、环境变量或框架启动流程，改用项目真实启动命令。
        2. `npm: dev`：适合`"dev": "egg-bin dev"`这类能接收Inspector参数的脚本。VS Code实际执行`npm run dev -- --inspect`；`egg-bin dev`会启动master、agent、worker，`autoAttachChildProcesses`用于跟随子进程。业务断点用`--inspect`，启动阶段断点改用`--inspect-brk`。

            ```json
            {
              "scripts": {
                "dev": "egg-bin dev"
              }
            }
            ```

            普通Node项目如果是`"dev": "node app.js"`，不要用`npm run dev -- --inspect`，因为`--inspect`会被当成应用参数。应改成真实调试脚本，并把`runtimeArgs`改成`["run", "debug"]`；调启动阶段时用`debug:brk`：

            ```json
            {
              "scripts": {
                "debug": "node --inspect app.js",
                "debug:brk": "node --inspect-brk app.js"
              }
            }
            ```

        3. `Attach: 9229`：连接已启动的Inspector进程。先用`node --inspect app.js`、`node --inspect-brk app.js`、`egg-bin dev --inspect`，或对Egg.js使用`npm run dev -- --inspect`暴露端口；端口不是`9229`就同步修改`port`。Egg.js业务断点优先用`npm: dev`，手动attach时按终端打印的worker端口连接。

        - 需要固定 Node 版本时，在启动配置里加 `runtimeVersion`，版本号填 nvm 或 nvs 已安装的版本。`attach` 连接现有进程，不能借此改变它的 Node 版本。
        - `request: "launch"`的调试端口由启动命令决定；`port`主要用于`request: "attach"`。
        - 要进入依赖库代码时，不要把`node_modules`加入`skipFiles`。断点变灰时，先确认连到真正执行业务代码的进程，再看运行文件路径、构建产物和 source map 是否匹配。
        </details>

1. WebStorm（JetBrains）调试Node.js

    - 无配置最快路径：

        1. 服务端Node调试：先让进程以Inspector模式启动，例如`node --inspect app.js`、`egg-bin dev --inspect`，或按需改用`--inspect-brk`。
        2. 终端、Run 窗口或 Debug 控制台出现 `Debugger listening on ws://…` 后，用 IDE 提供的链接连接调试器。链接不可用时，按下文的 `Attach to Node.js/Chrome` 配置填入实际主机和端口。

    - <details>

        <summary>固定配置入口：<code>Run</code> -> <code>Edit Configurations</code> -> <code>+</code>。也可以从<code>package.json</code>脚本旁直接运行/调试，生成临时npm配置后按需保存</summary>

        1. `Node.js`配置：由WebStorm直接启动Node入口文件，适合单文件脚本、临时复现、Express/Koa这类入口明确的项目。

            调试当前文件：打开目标`.js`/`.mjs`/`.cjs`后，右键选择「Debug 文件名」。需要复用时保存临时配置；切换文件后需重新右键调试，或修改配置里的`JavaScript file`。

            - `Name`：`Node: 当前文件`或具体文件名。
            - `Node runtime`：选择项目Node版本（本机用nvm时，选择对应版本的`~/.nvm/versions/node/.../bin/node`）。
            - `Node parameters`：一般留空；需要loader、require时再填。
            - `Working directory`：项目根目录。
            - `JavaScript file`：要调试的入口文件，如`app.js`、`scripts/test.js`。
            - `Application parameters`：传给脚本的参数，没有就留空。

            如果依赖TypeScript/Babel转译、框架上下文或环境变量，不要直接调当前文件，改用`npm`配置运行项目真实命令。

        2. `npm`配置：由WebStorm执行`npm run xxx`，适合Egg.js、Vite、Next.js或封装过环境变量/插件加载的开发命令。原则是沿用原命令，只加必要的调试参数。

            - `Name`：`npm: dev`。
            - `package.json`：项目根目录的`package.json`。
            - `Command`：`run`或`run-script`。
            - `Scripts`：`dev`。
            - `Arguments`：如果`dev`是`egg-bin dev`这类支持调试参数的脚本，普通业务断点填`-- --inspect`，等价于`npm run dev -- --inspect`；调启动阶段才填`-- --inspect-brk`。
            - `Node runtime`：选择项目Node版本。
            - `Node Options`：一般留空，不要把`--inspect`/`--inspect-brk`填在这里调npm自身。

            普通Node项目如果`dev`是`node app.js`，不要用`npm run dev -- --inspect`；改成`"debug": "node --inspect app.js"`或`"debug:brk": "node --inspect-brk app.js"`，再调试对应脚本。

        3. `Attach to Node.js/Chrome`配置：WebStorm只连接已经带Inspector启动的Node进程，适合手动终端、Docker、远程机器、框架多进程场景。

            - `Host`：本机一般填`127.0.0.1`。
            - `Port`：填终端`Debugger listening`打印的端口，默认常见是`9229`。
            - 热重启框架或`nodemon`：勾选自动重连。

            启动命令示例：`node --inspect app.js`、`node --inspect-brk app.js`、`egg-bin dev --inspect`；`npm run dev -- --inspect`仅适用于`egg-bin dev`等支持调试参数的脚本。本机用nvm时，先在启动终端`nvm use`到项目版本；`Attach`只连接端口，不选择Node版本。

        </details>

### WAP端

#### WebView调试
1. 使用页面模拟调试，如：[eruda](https://github.com/liriliri/eruda)、[vConsole](https://github.com/Tencent/vConsole)。
2. 针对**已开启调试功能的APP**连接对应的调试工具：

    >连接电脑后，Android WebView 用 Chrome DevTools，iOS 的 WKWebView 用 Safari 的「开发」菜单。

    1. Android

        用数据线连接已开启「USB 调试」的手机，在设备上确认这台电脑的调试授权。电脑端 Chrome 打开 `chrome://inspect/#devices`，勾选 Discover USB devices，在对应页面下点 inspect。

        >远程调试连接的是设备上实际运行的 WebView。打开桌面 DevTools 不会更新设备的渲染引擎，排查 CSS 兼容性时应核对设备端 WebView 版本。[Chrome 远程调试文档](https://developer.chrome.com/docs/devtools/remote-debugging/webviews)

        - 能在列表里看到的调试目标包括

            1. Android 版 Chrome 中打开的页面
            2. 用 ~~<http://debugx5.qq.com/>~~（已失效）打开TBS内核调试功能的[腾讯X5内核WebView](https://x5.tencent.com/)（如：Android的QQ、QQ浏览器、旧版微信）
            3. App 中已启用网页调试的 WebView。若只有 Chrome 标签页，先确认 App 已打开目标页面，再检查调试包的 WebView 配置。

        >仍找不到设备时，在 Android SDK 的 platform-tools 目录使用 [Android Debug Bridge (adb)](https://developer.android.google.cn/studio/releases/platform-tools.html?hl=zh-cn#downloads)。运行 `adb devices` 看连接状态。`unauthorized` 时在手机上确认授权，列表为空时优先检查数据线和 USB 调试设置。

        >App 没开放 WebView 调试时，可以先看页面内日志或 Logcat。需要打断点时，用开启了网页调试的测试包。
    2. iOS

        在 iOS 的 Safari 高级设置中打开「网页检查器」，连接并信任 Mac。Mac 端 Safari 开启开发者功能后，在「开发」菜单中依次选择设备和目标页面。

        - 可以检查的页面包括

            1. Safari 中打开的页面
            2. App 允许检查的 `WKWebView`。从 iOS 16.4 起可通过 `isInspectable` 控制，别只凭 Debug 或 Release 判断能否连接。

        >App没开放WebView远程调试时，页面内的vConsole等工具能看日志或样式，没法直接连调试器打断点。要调试，找开发同事拿开启调试的包。旧工具有~~[spy-debugger](https://github.com/wuchangming/spy-debugger)~~、~~[ios-webkit-debug-proxy](https://github.com/google/ios-webkit-debug-proxy)~~。

        >应用侧日志还可以在 Xcode 的调试控制台查看。
3. 使用抓包工具查看请求、Map请求，如：[Charles](../../工具使用/Charles使用/README.md#charles使用)、[whistle](../../工具使用/whistle使用/README.md#whistle使用)。

    >tips：
    >
    >1. 命中本地强缓存时，浏览器可能不会发出网络请求。调试时打开 DevTools，勾选 Network 的 Disable cache 再刷新。如果仍没请求，再看是否由 Service Worker 返回。
    >2. 明文 HTTP 和 HTTPS 证书信任是两项配置。Android App 以 API 28 及以上为目标时默认禁用明文流量，以 API 24 及以上为目标时默认不信任用户安装的 CA。仅在获授权的测试设备和调试包中配置所需信任，别把调试证书带到正式包里。

#### 其他语言2Native调试
>1. iOS用Xcode模拟器运行客户端调试APP（Xcode文档：<https://developer.apple.com/documentation/xcode>）
>
>    升级 Xcode 后项目无法运行，先核对项目要求的 SDK 和模拟器运行时。需要并存多个版本时，可安装[旧版本 Xcode](https://developer.apple.com/download/all/?q=xcode)或使用 [XcodesApp](https://github.com/RobotsAndPencils/XcodesApp)。
>2. Android用真机安装APK调试APP（Android Studio文档：<https://developer.android.com/studio/intro>）

1. Android（真机）

    1. adb端口代理

        1. `adb reverse tcp:「手机端口号」 tcp:「PC端口号」`

            设备访问本机对应 TCP 端口时，连接转发到电脑指定的 TCP 端口。
        2. `adb forward tcp:「PC端口号」 tcp:「手机端口号」`

            电脑访问本机对应 TCP 端口时，连接转发到设备指定的 TCP 端口。
    2. debugger

        1. JS日志、断点：

            若目标提供可转发的调试端口，先确认 `adb forward` 已建立映射，再到 `chrome://inspect/#devices` 配置网络目标 `localhost:「PC端口号」`。
        2. 客户端日志：

            1. `adb logcat`

                或：`adb shell`之后`logcat | grep 「筛选内容」`。
            2. Android Studio的logcat（需要安装SDK）
    3. 元素查看

        1. Android Studio的[Layout Inspector](https://developer.android.com/studio/debug/layout-inspector)

            结束选择Stop inspector。
    4. 性能调试

        >[检查 GPU 渲染速度和过度绘制](https://developer.android.com/topic/performance/rendering/inspect-gpu-rendering?hl=zh-cn)。

        1. 「开发人员选项」 -> 「GPU呈现模式分析」：

            1. 「在屏幕上显示为条形图」
            2. Android Studio的[Profiler](https://developer.android.com/studio/profile/android-profiler)

                - [测试界面性能](https://developer.android.com/training/testing/performance)

                    ```shell
                    # 需要打开了「GPU呈现模式分析」为「在adb shell dumpsys gfxinfo中」
                    adb shell dumpsys gfxinfo 「PACKAGE_NAME」
                    adb shell dumpsys gfxinfo 「PACKAGE_NAME」 framestats
                    ```
        2. 「开发人员选项」 -> 「调试GPU过度绘制」
        3. [PerfDog](https://perfdog.qq.com/)（全平台）

    - Android Studio编译APK（Android Application Package）

        1. 在 Android Studio 选好运行配置和目标设备（真机或模拟器），点 Run。默认配置会先构建再安装、启动，通常无需每次手动 Make。

            >普通 app 模块构建的调试包常见于 `app/build/outputs/apk/debug/app-debug.apk`。目录和文件名随模块、构建变体而变。

            1. 旧版菜单中 `Make Module`、`Make Project` 分别构建模块、项目。Gradle 会按输入和输出判断哪些任务需要重跑。
            2. Clean Project 清理已有产物，清理后要再次构建。怀疑增量构建结果有问题时再尝试全量重建。
        2. 只生成 APK 不需要连接设备。需要分发测试包时，用生成 APK 的构建选项，并核对选中的构建变体。

        - 若出问题，可以考虑：

            1. 根据报错核对项目使用的 SDK 目录和版本，打开 SDK Manager 安装缺少的组件。
            2. 目录存在却仍提示组件损坏，先在 SDK Manager 里检查安装状态，按需重新安装对应版本并重新同步 Gradle。
            3. 项目依赖 NDK 时，检查模块 `build.gradle` 或 `build.gradle.kts` 的 `ndkVersion`，确认 SDK Tools 中安装了对应版本的 NDK（Side by side）。

        - <details>

            <summary>Gradle</summary>

            1. 一个自动化的项目构建工具，用来帮助开发人员自动构建项目。
            2. Project -> Gradle Scripts -> 查看 build.gradle 配置文件。

            >Gradle优势：
            >
            >1. `Apache Ant`可以自动化打包逻辑。
            >2. `Apache Maven` 提供约定的构建生命周期和依赖管理，可通过插件扩展。
            >3. `Gradle` 能管理依赖、编排构建任务，还可用 Kotlin 或 Groovy 自定义脚本。
            </details>
2. iOS（Simulator）

    >Xcode 可以并行构建彼此独立的任务。项目间有依赖时，先检查依赖关系，再对比编译耗时。

    1. Xcode模拟器构建运行App

        Run（Command + R）会先构建再运行。Run Without Building 尝试复用已有产物，刚改的代码可能还没编进去。

        >安装到 Simulator 之前，先确认应用是为相应模拟器平台和架构构建的。即使同为 Apple Silicon 上的 arm64，真机构建产物也不能直接当模拟器构建产物使用。仅看 `.app` 或 `.ipa` 后缀无法判断能否运行。
    2. debugger

        1. JS日志、断点：

            Safari的网页检查器（自动显示JSContext、自动暂停连接到JSContext）

            >调试 H5 页面时，选择对应的 WebView。只在调试独立的 JSContext 时考虑开启自动检查或暂停，避免页面切换时频繁弹出检查器。
        2. 客户端日志：

            Xcode底部
    3. 元素查看

        1. Xcode的Debug View Hierarchy

            检查视图层次时应用可能暂停，结束后点击 Continue program execution。
    4. 性能调试

        1. （基础）Xcode -> Show the Debug navigator -> debug gauges
        2. （进阶）Xcode -> Product -> Profile
        3. [PerfDog](https://perfdog.qq.com/)（全平台）

    - Simulator

        >若模拟器的快捷键无效，先检查焦点、硬件键盘连接和当前版本的菜单快捷键。

        1. 代理到whistle（端口8899，或其他任意代理）

            1. Simulator内安装whistle证书

                只在自己的测试模拟器中使用。确认本机服务地址、端口和证书来源，调试结束后移除调试证书并恢复原代理设置。
            2. Simulator设置http请求发送到8899

                1. 方法一：设置系统代理为8899，Simulator设置走系统代理
                2. 方法二：利用Proxifier V2（可代理PC所有应用到指定地址和端口）

                    - <details>

                        <summary>安装、配置Proxifier V2</summary>

                        1. Proxies

                            HTTPS 127.0.0.1:8899

                            ![配置选项-Proxies](./images/proxifier-1.png)
                        2. Rules

                            `Simulator; "Xcode Server Builder"; "MobileSafari"; "com.apple.WebKit.Networking"; `（针对部分APP需要+`「APP包名，如："com.tencent.QQKSong"」;`）

                            ![配置选项-Rules](./images/proxifier-2.png)
                        3. 电脑同意权限并重启
                        </details>
        2. 关注顶部的操作

            ![Simulator](./images/simulator-1.png)

            1. 软键盘开启：

                Simulator -> I/O -> Keyboard -> 取消选择：Connect Hardware Keyboard

                >断开硬件键盘后，点输入框可调出模拟器的软键盘。
            2. 模拟定位：

                Simulator -> Features -> Location

                ![Simulator](./images/simulator-2.png)
            3. 复制-粘贴：

                Simulator -> Edit -> Automatically Sync Pasteboard

                >若失败，则：[Copy/Paste not working in XCode 13 Simulators with M1 Macbook Pro](https://stackoverflow.com/questions/71569778/copy-paste-not-working-in-xcode-13-simulators-with-m1-macbook-pro/73878520#73878520)（非M1亲测也可）。旧版模拟器的问题也可以换一个较新的运行时复现对比。

- 客户端可能走其他通信协议。先确认协议，再选对应的调试工具。
- 前端组件最终由客户端组件渲染。在客户端工具里看组件名有没有前端标识，就能辅助判断它来自哪里。

#### 其他调试方法
1. Android真机调试：

    1. 开发人员选项

        >来自：[配置设备上的开发者选项](https://developer.android.com/studio/debug/dev-options)。

        - 打开方便调试

            1. 「显示触摸操作」
            2. 「指针位置」
            3. 「“仅充电”模式下允许ADB调试」
            4. 「保持唤醒状态」
            5. 「演示模式」
        - 可选

            1. 「显示布局边界」：会展示Native渲染边界，方便区分WebView的H5与Native内容，也可判断布局是否合理
            2. 「最小宽度」：设置手机的宽度dp
            3. 「GPU呈现模式分析」：渲染时间展示
            4. 「调试GPU过度绘制」：重复渲染展示
    2. 需要重复测试权限请求时，先在系统设置里核对并重置对应权限。「清除数据」会删除 App 本地数据，还可能无法重置由系统或其他 App 保存的选择。
    3. 连接手机后，电脑识别不到设备

        1. 在 `chrome://inspect/#devices` 确认已勾选 Discover USB devices，再刷新。
        2. 切换一下「USB 调试」的开关（或「撤销 USB 调试授权」后重新授权）

        - 如果 `adb devices` 能看到设备，Chrome 却只找不到某个 App 的页面，优先核对 WebView 是否允许调试。
2. 其他策略

    1. App 内不便查看的信息，优先在调试包中写到本地日志。确需上报时先去掉凭据、个人信息和业务敏感字段。
    2. 测试包中的调试入口

        1. 在已限制访问的测试环境中，可用 URL 查询参数控制调试面板的显示。

            >e.g. `xxx?debug=1`。参数或手势只是显示开关，不能用作身份验证。正式包中移除调试代码及相关依赖。
        2. WAP 端也可以用手势切换调试面板。下面假设测试包已经引入 eruda 且页面已加载，两次检测到至少四个触点时初始化。

            ><details>
            ><summary>e.g.</summary>
            >
            >```js
            >let count = 0
            >let active = false
            >function wapConsole(event) {
            >  if (event.touches.length < 4) {
            >    active = false
            >    return
            >  }
            >  if (active) return
            >  active = true
            >  if (++count < 2) return
            >  eruda.init()
            >  for (const type of events) document.removeEventListener(type, wapConsole)
            >}
            >const events = ['touchstart', 'touchend', 'touchcancel']
            >for (const type of events) document.addEventListener(type, wapConsole)
            >```
            ></details>

### 浏览器调试（以Chrome为主）

>Chrome的DevTools文档：<https://developer.chrome.com/docs/devtools/overview/>

#### Network面板

1. Network的Filter支持普通字符串、正则（前后加`/`）、属性过滤（`key:value`）、负向过滤（前缀`-`）和界面上的Invert反转。

    1. 按路径筛选时可直接写 `a/b/c/d`，排除它用 `-a/b/c/d`。多个条件用空格分隔，要同时满足，如 `method:GET status-code:404`。
    2. 排除单个条件可写 `-main.css`、`-status-code:404` 或 `-/api|xhr/`。勾选 Invert 时会对每个条件分别取反。e.g. `method:GET status-code:404` 反选后，留下方法不是 GET 且状态码不是 404 的请求。
    3. 要匹配多个候选项中的任意一个，用正则 `/api|xhr/`。多级路径里的 `/` 怕和分隔符混淆，可写成 `\x2F`，如 `/a\x2Fb\x2Fc\x2Fd|e\x2Ff/`。

        不要写成`a/b/c/d | e/f`；`|`只有在`/.../`正则里才是OR。

#### Console面板
>下面是 Chrome DevTools 控制台提供的辅助方法，在普通页面脚本里不能直接使用。
>来自：[Chrome Developers:Console Utilities API reference](https://developer.chrome.com/docs/devtools/console/utilities/)。

1. `$0`、`$1`、`$2`、`$3`、`$4`

    依次返回最近 5 个在 Elements 中检查的 DOM 节点或在 Memory 中选中的堆对象。`$0` 是最近选中的一个。
2. `monitor(函数)`、`unmonitor(函数)`

    传入函数本身，调用它时输出函数名和参数。e.g. `monitor(fn)` 开始，`unmonitor(fn)` 停止。
3. `monitorEvents(「DOM」[, 事件名或事件名数组])`、`unmonitorEvents(「DOM」[, 事件名或事件名数组])`

    观察/取消观察DOM的事件，若观察的DOM事件被触发，则输出事件名、事件对象。
4. `copy(「值或变量名」)`

    把值的字符串表示复制到系统剪贴板。e.g. `copy($0.outerHTML)` 复制选中元素的 HTML。
5. `getEventListeners(「DOM」)`

    获取直接注册在指定对象上的事件监听器，按事件类型分组。若代码用了事件委托，还要查看绑定监听器的祖先节点。

---
## [服务端调试](../../全栈/服务端相关/README.md#接口错误排查)
