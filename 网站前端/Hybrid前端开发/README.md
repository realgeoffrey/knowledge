# Hybrid前端开发

## 目录
1. [WebView相关](#webview相关)

    1. [Native提供给Hybrid宿主环境（WebView）](#native提供给hybrid宿主环境webview)
    1. [WebView的前端处理](#webview的前端处理)
    1. [前端-客户端协议方案（前端方向）](#前端-客户端协议方案前端方向)
    1. [WebView性能](#webview性能)
1. [其他语言2Native](#其他语言2native)

---
>狭义 Hybrid App 指 App 里嵌 WebView 跑网页。广义还包括其他语言调用 Native 等混合方案。

>以 React Native 为例，旧架构的 Bridge 常把参数序列化后异步传给原生侧，JSI 则让 JS 引擎与 C++ 直接交互。JS 可同步调用暴露的方法，具体接口仍可设计成异步。
>
>WebView 里的网页有自己的运行环境。即使 App 内部用了 JSI，网页和宿主之间仍要约定如何发消息、回调和报错。只看 `postMessage` 这个名字，无法判断底层实现。

## WebView相关

><details>
><summary>WebView种类</summary>
>
>1. iOS：
>
>    官方：[WKWebView](https://developer.apple.com/documentation/webkit/wkwebview)、~~[UIWebView](https://developer.apple.com/documentation/uikit/uiwebview)~~
>2. Android：
>
>    1. 官方：[WebView](https://developer.android.com/reference/android/webkit/WebView)
>    2. 第三方方案如 [X5](https://x5.tencent.com/)、[AgentWeb](https://github.com/Justson/AgentWeb) 等。要区分浏览器内核与 WebView 的封装库。
></details>

### Native提供给Hybrid宿主环境（WebView）
><details>
><summary>JS引擎：一个专门处理JS脚本的虚拟机</summary>
>
>在常见的系统 WebView 中：
>
>1. Android 的 Chromium WebView 用 [V8](https://github.com/v8/v8)。
>2. iOS 的 WKWebView 用 [JavaScriptCore](https://developer.apple.com/documentation/javascriptcore)。
>
>>还有其他JS引擎：SpiderMonkey、Rhino、Hermes等。
></details>

Native 提供 WebView，前端用 HTML、CSS、JS 写业务。

>小程序还可能把逻辑层与渲染层分开运行，由宿主传递消息。实际线程和渲染方式要看具体平台。

1. 互相调用：

    1. Native 调用页面定义好的 JS 方法。Android WebView 可用 `evaluateJavascript`，iOS WKWebView 可用 `evaluateJavaScript`。
    2. 页面通过宿主提供的对象或消息处理器调用 Native，也可发起约定的自定义 URL Scheme 跳转（`myscheme://客户端定义路径`）。
2. 资源访问机制

    1. 包内资源随 App 一起发布，按宿主约定的地址加载。

        - 旧项目可见 `file:///android_asset/fonts/myFont.ttf`。Android 也可用 `WebViewAssetLoader` 把包内文件映射到应用约定的 HTTPS 地址，避免 `file:` 页面的来源和访问限制。
    2. 线上资源优先用 HTTPS。
    3. 增量替换机制（不依赖发包更新）

        1. 客户端读取资源清单（manifest），比较版本，下载变更的资源。
        2. 校验通过后切换到新版本。入口 HTML 和它引用的 JS、CSS 要对应，下载失败或资源不全时继续用旧版本。
    4. URL 限制与跨域

        1. 加载页面和处理重定向时，客户端都要解析地址，核对协议、主机和端口。第三方页面不要共用有敏感权限的桥。
        2. 页面跨域取数先看服务端的 CORS 设置。确需 Native 代请求时，只开放约定好的业务接口，限制目标、参数和返回字段，避免提供任意 URL 的请求代理。
3. 页面在客户端内打开方式

    1. 针对产品功能性页面：

        用客户端约定的本地入口加载 HTML，JS、CSS、图片等也一起打包。

        - 先确认本地页面的来源和接口允许的来源是否一致，跨域处理见上文。
    2. 针对运营活动页面：

        用远程`URL`方式请求。
4. 身份验证机制

    让受信的业务页面建立自己的会话，e.g. 由服务端设置 `Secure`、`HttpOnly` 的会话 Cookie，按业务确定 `SameSite`。写入 WebView 的 Cookie 后再加载依赖登录态的首个页面。不要把长期有效的 token 直接挂到 `window` 上。

    >注入登录cookie时应核对白名单主机及cookie的Domain范围。cookie按域名、路径等条件匹配，不按端口隔离。
5. 开发测试

    1. 调试包可提供本地资源与测试环境资源之间的切换入口。核对时分别记录资源版本和客户端版本。

### WebView的前端处理
1. 与Native通信方式：

    >1. 先约定参数和返回值。很多桥只收 JSON 字符串，也有能直接接收对象、数组等值的接口。函数不能直接放进 JSON，常用请求 ID 或约定的回调名关联异步结果。
    >2. 普通网页没有通用、可靠的 API 判断任意 App 是否安装。可由宿主按平台允许的范围提供查询能力。
    >3. 识别运行环境可参考 UA、注入对象、客户端回调。真正调用时仍要检查桥是否就绪、方法是否可用，不能拿 UA 当授权依据。
    >4. 桥用于网页与当前宿主通信。自定义 URL Scheme 既可由宿主拦截，也可交给系统打开其他 App。iOS Universal Links 和 Android App Links 则把网站地址与 App 关联起来。
    >5. 调用发出不代表操作完成，涉及业务结果时要等宿主回调。

    1. `桥协议`。Native 先注册接口，页面再按约定调用。

        >1. iOS WKWebView 注册名为 `app` 的消息处理器后，页面可用 `window.webkit.messageHandlers.app.postMessage({ method: 'getVersion' })`。
        >2. Android 可用 `WebViewCompat.addWebMessageListener` 限制允许的来源。旧项目也常用 `addJavascriptInterface` 注入对象，注意它会暴露给页面中的各个 frame，不能只检查顶层页面的 URL。
        >3. 如果方法为 `undefined`，也可能是脚本尚未注入或客户端版本过低。等约定的就绪事件后再检测一次，并准备不可用时的处理。
    2. `自定义 URL Scheme`。用户点击链接时发起跳转，由宿主拦截或系统分发。浏览器和 WebView 对自动跳转、子 frame 和非用户触发的行为可能有限制。

        ><details>
        ><summary><code>URL Scheme</code></summary>
        >
        >网页用 Scheme 唤起 App，e.g. `myscheme://my.hostxxxxxxx`。Android 在 AndroidManifest.xml 声明对应的 intent filter，iOS 在 URL Types 注册。自定义 Scheme 可能被多个 App 注册，接收方要校验参数和当前用户的操作权限。未安装时如何在安装后恢复目标页面，需要另做延迟深链方案。
        ></details>

        >1. 客户端也能监听 `console`、`alert` 等。它们容易与日志、页面弹窗混在一起，正式通信优先使用约定的消息接口。
        >2. 有些App会设置允许跳转的其他App的白名单或黑名单（记录其他APP的Scheme），如：微信白名单。
        >3. 页面隐藏、计时器延迟等只能作为提示，不能据此确认目标 App 已经打开。
        >4. 跨App使用`自定义URL Scheme`，其后面的字符串要产生的行为仅目的App能理解。
        >5. 短时间内多次触发 Scheme，可能只传到最后一次，e.g. 连续改 `window.location.href`。
        >6. 想“关闭 WebView 后再执行某功能”，别等 WebView 关了才跳转。和异步 `XMLHttpRequest` 一样，跳转可能来不及发出。试试先用桥协议通知客户端。

        1. JS触发

            1. iOS 旧项目中用过 `<iframe>` 或 `window.location.href` 尝试跳转。实际是否允许取决于系统、浏览器、宿主和用户操作。
            2. iOS 9+ 支持 Universal Links（通用链接）。关联域名后，已安装的 App 可以接管符合条件的链接，没安装就在浏览器打开原网址。还要看打开来源和用户选择。

                >需要HTTPS域名配置、iOS设置等其他端配合。

                >参考：[通用链接（Universal Links）的使用详解](http://www.hangge.com/blog/cache/detail_1554.html)、[Supporting universal links in your app](https://developer.apple.com/documentation/xcode/supporting-universal-links-in-your-app)、[Support Universal Links](https://developer.apple.com/library/content/documentation/General/Conceptual/AppSearch/UniversalLinks.html#//apple_ref/doc/uid/TP40016308-CH12-SW2)。
            3. Android 还可用经过域名验证的 App Links。自定义 Scheme 在不同浏览器和 WebView 中的处理不同，要从实际入口测试。

            - <details>

                <summary>Scheme 唤起 App 后，页面一直没隐藏就跳到落地页或下载地址。这只能推测是否安装。</summary>

                1. 方法一：在用户点击时先监听页面隐藏，再尝试跳转。

                    ```js
                    function openApp(scheme, fallback) {
                      // scheme 和 fallback 都来自业务配置
                      function cleanup() {
                        clearTimeout(timer);
                        document.removeEventListener('visibilitychange', onVisibilityChange);
                        window.removeEventListener('pagehide', cleanup);
                      }

                      function onVisibilityChange() {
                        if (document.hidden) cleanup();
                      }

                      const timer = setTimeout(() => {
                        cleanup();
                        if (!document.hidden) location.href = fallback;
                      }, 2000);

                      document.addEventListener('visibilitychange', onVisibilityChange);
                      window.addEventListener('pagehide', cleanup);
                      location.href = scheme;
                    }
                    ```
                2. 方法二：

                    >旧做法还会看定时器是否晚执行。浏览器退到后台、主线程忙等都会让定时器变慢，不能据此判断是否安装了 App。

                    ```js
                    // 尝试跳转URL Scheme
                    location.href = '自定义URL Scheme';    // 若支持则也可以用`<iframe>`

                    const delay = 2000;         // 按实际情况设置2~5秒

                    const start = Date.now();
                    setTimeout(function () {
                      if (Date.now() - start < delay + 100 && !document.hidden) { // 仅按时间和可见性尝试回退
                        location.href = '落地页/下载地址';
                      }
                    }, delay);
                    ```
                </details>

            >iOS 企业内部分发曾用 [`itms-services://?action=download-manifest&url=网站链接.plist`](https://support.apple.com/zh-cn/guide/deployment/depce7cefc4d/web)。普通应用按平台提供商店页或落地页，并在实际入口验证能否打开。
        2. <details>

            <summary>旧项目实测：通过 WebView 中的应用宝页面下载或打开其他 App</summary>

            >参考：[关于微信中直接调起 Native App 的调研报告](https://blog.csdn.net/lixuepeng_001/article/details/78043418)。

            1. iOS：应用宝页面支持跳转至目标APP的App Store
            2. Android：应用宝页面支持下载/打开目标APP

                1. 这里测的腾讯系 App 能判断目标 App 是否安装，其他 App 不行。
                2. `android_schema` 给目标 App 传参。腾讯系 App 打开时带上参数，其他 App 会先触发一次。

                - 打开目标 App 不用装应用宝。下载走应用宝，会先要求安装它。

            >聊天里直接点 URL，可能拉不起 App，分享出去也可能只有纯文本。点分享卡片或扫码打开，页面权限通常更多。

            - 拼接应用宝下载/打开目标APP的链接：

                1. 应用宝主链接：`https://a.app.qq.com/o/simple.jsp?`
                2. 跳转参数（search值，在`?`后面，用`&`分割）:

                    1. APP包名：`pkgname=` + `com.xx.xxx`
                    2. 渠道包链接（可选）：`ckey=` + `CK1234567890123`
                    3. 目标APP内打开路径（可选）：`android_schema=` + `自定义URL Scheme://具体跳转路径`

                        >嵌套的 Scheme 若有自己的 `?`、`&`、`#`，要把整个参数值用 `encodeURIComponent` 编码一次，避免被外层地址拆开。

                e.g. `https://a.app.qq.com/o/simple.jsp?pkgname=com.xx.xxx&ckey=xxxx&android_schema=xxxx://xx`
            </details>

        - 落地页按钮方案

            1. 方案一：

                只放一个「打开 App」按钮。先用 Scheme 唤起，页面没隐藏就跳下载地址。

                >e.g. <https://kg.qq.com/>
            2. 方案二：

                一个按钮仅「打开App」，一个按钮仅「下载App」

                ><details>
                >
                ><summary>e.g. 支付宝App</summary>
                >
                >1. pc端下载页：<https://render.alipay.com/p/yuyan/180020040001212700/>
                >2. 移动端下载页： <https://d.alipay.com>（去除打开App按钮的下载页：<https://d.alipay.com/?nojump=true>）
                ></details>

            -  「下载App」考虑是否跳转到应用中心App（支持更新、下载、打开，但一个时刻仅支持其中一种功能）
    3. 给 Native 提供回调入口。下面保留按全局回调名返回 JSON 字符串的约定，假设封装只初始化一次。

        ><details>
        ><summary>对于动态创建的全局回调函数，要注意同名覆盖问题</summary>
        >
        >e.g.
        >
        >```js
        >let localCounter = 0
        >
        >function invokeJSBridge(method, arg, { hasCallback = true, timeout = 5000 } = {}) {
        >  return new Promise((resolve, reject) => {
        >    if (typeof window.客户端定义方法 !== 'function') {
        >      reject(new Error('桥尚未就绪或当前环境不支持'))
        >      return
        >    }
        >
        >    // 同一毫秒也可能连续调用同一个方法
        >    const name = hasCallback ? `__appCallback_${++localCounter}` : ''
        >    let timer
        >    function cleanup() {
        >      clearTimeout(timer)
        >      if (name) delete window[name]
        >    }
        >
        >    if (hasCallback) {
        >      window[name] = (res) => {
        >        cleanup()
        >        try {
        >          resolve(JSON.parse(res))
        >        } catch (e) {
        >          reject(e)
        >        }
        >      }
        >      timer = setTimeout(() => {
        >        cleanup()
        >        reject(new Error('等待客户端回调超时'))
        >      }, timeout)
        >    }
        >
        >    try {
        >      window.客户端定义方法(method, JSON.stringify(arg ?? {}), name)
        >      if (!hasCallback) resolve() // 只表示调用已发出
        >    } catch (e) {
        >      cleanup()
        >      reject(e)
        >    }
        >  })
        >}
        >
        >invokeJSBridge('getVersion', {})
        >  .then(res => console.log(res)) // 业务成功与否按响应中的约定字段判断
        >  .catch(err => console.error(err))
        >```
        ></details>

    >超时只表示页面停止等待，Native 可能仍在处理。客户端回调前要确认页面还是发起调用的页面、回调仍存在。也可约定一个固定回调入口，客户端把请求 ID 原样传回来，再查表找到对应的 Promise。

    4. 若由客户端提供本地 WebSocket 服务，也要校验连接来源和调用权限。
    5. 使用 `react-native-webview` 时，RN 给 `<WebView>` 配置 `onMessage`，页面调用 `window.ReactNativeWebView.postMessage(JSON.stringify(data))`，RN 从 `event.nativeEvent.data` 取得字符串。
2. 根据WebView的[错误处理机制](../JS学习笔记/README.md#错误处理机制)统计用户在WebView遇到的bug。
3. [WebView调试](../代码调试相关/README.md#webview调试)
4. 分享到其他App

    1. JS 触发分享。自家 App 可走桥协议，跨 App 可用目标 App 支持的自定义 URL Scheme。
    2. 带分享信息参数去访问目标App提供的分享URL。
5. [响应式页面解决方案](../HTML+CSS学习笔记/响应式相关.md#响应式页面解决方案)
6. 多个页面要共用半屏弹窗，e.g. 接口返回同一错误码，统一弹提示。

    1. 提前注入弹窗 DOM 和逻辑，用时调用。
    2. 用时再注入并调用。
    3. 单独做半屏弹窗页，盖在原页面上。
    4. 用 Bridge 或 Scheme 唤起客户端弹窗。

### 前端-客户端协议方案（前端方向）
1. JS 统一封装调用入口，处理平台、App 差异和环境是否就绪。

    1. 支持：主动调用、事件通知、URL scheme
    2. 支持：新App低成本接入
2. 统一入参、回调参数和 Promise 返回值的结构。

    1. 约定方法名、参数、请求 ID、响应和协议版本。除了静态类型，收到消息时还要校验实际数据。
    2. 约定未注册接口、参数错误、取消等错误码。若客户端崩溃或页面销毁，未必收得到回调。
    3. JS 处理同步异常、回调解析错误和超时。会改变业务状态的操作，超时后先查询结果，避免重复提交。
3. 接口文档，如何根据代码自动生成（jsdoc、typedoc）

    1. 调试页可以边改示例边运行，参考 [ant-design](https://github.com/ant-design/ant-design) 用的 [sandpack](https://github.com/codesandbox/sandpack)。
4. 三端怎么同步协议变更？

    前端、iOS、Android 选一端维护协议，自动生成三端接口代码。
5. 监控接口成功率，异常时上报、告警。
6. 把这些步骤接入工程流程。

### WebView性能
>参考：[WebView性能、体验分析与优化](https://tech.meituan.com/2017/06/09/webviewperf.html)。

1. 常见移动端实现方式（同一个 App 也能混用）

    1. Native App 体验流畅，开发成本高，更新要发包。
    2. WebView的页面

        1. 一套页面跨平台，开发快、成本低。
        2. 冷启动还要初始化 WebView、加载资源、解析和执行脚本。按[前端「增量」原则](../前端内容/README.md#前端增量原则)拆分首屏工作后，再测是否达到体验目标。
        3. 远程页面和包内页面的更新方式不同，涉及下载执行代码时还要核对应用商店的审核要求。

    ![原生实现 VS. 页面实现](./images/webview-1.png)

    3. Native容器方案

        e.g. Weex、RN。JS 用 Vue、React 维护虚拟节点，经 Bridge 或 JSI 和 Native 通信，由 Native 渲染组件。

    >原生组件方案可复用系统控件，自绘方案更方便统一不同平台的视觉效果。性能和更新方式都要结合实际业务判断。

    4. 自绘方案

        客户端给画布，框架自己画 UI，省去通过 Bridge 把渲染指令逐条转给原生控件的开销。

        >e.g. Flutter 由 Widget 描述界面，渲染对象参与布局和绘制，再由引擎渲染。不同版本和平台可见 Impeller、Skia 等后端。
2. WebView启动流程

    ![WebView启动流程](./images/webview-2.png)

    1. 常见瓶颈是**初始化 WebView**。启动时可能卡顿、页面加载慢，保留实例又占内存。
    2. 分别测冷启动、复用 WebView 时的耗时。记录点击入口、WebView 就绪、开始导航、首屏可见和可以交互的时间，区分容器初始化、网络和页面渲染各占多少。
    3. 前端先做 [网站性能优化](../前端内容/README.md#网站性能优化)。启动、复用等优化要和 Native 一起做。[WebView性能、体验分析与优化](https://tech.meituan.com/2017/06/09/webviewperf.html)

---
## 其他语言2Native
前端通过桥（`其他语言2Native`）调用原生代码，App 再通过桥（`Native2其他语言`）回调前端。

如：Dart2Native、React Native2Native、Weex2Native。

1. [其他语言2Native调试](../代码调试相关/README.md#其他语言2native调试)
2. [适配布局（与设计师协作思路）](../还原设计稿/README.md#适配布局与设计师协作思路)
