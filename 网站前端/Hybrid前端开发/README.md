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

>随着技术的发展，有新的技术替代`桥协议`，如：JSI、等。
>
>1. `桥协议` 让 JS 和 C++ **异步传消息**，发送前序列化，收到后反序列化。
>2. JSI 把 C++ 的类型、对象、函数映射到 JS。JS 能同步调用 C++ 方法，直接传多种类型的数据，少了来回序列化的开销。也能接其他 JS 引擎。
>- 看见 `postMessage` 只能知道怎么发消息。底层既可能走桥协议，也可能用 JSI。
>
>约定：本篇内容中描述`桥协议`的部分，都可以用这些新技术替代。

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
>    2. 第三方：[X5](https://x5.tencent.com/)、[AgentWeb](https://github.com/Justson/AgentWeb)、等
></details>

### Native提供给Hybrid宿主环境（WebView）
><details>
><summary>JS引擎：一个专门处理JS脚本的虚拟机</summary>
>
>手机中的JS引擎：
>
>1. Android运用的JS引擎：Google的[V8](https://github.com/v8/v8)。
>2. iOS运行的JS引擎：Apple的[JavaScriptCore](https://developer.apple.com/documentation/javascriptcore)。
>
>>还有其他JS引擎：SpiderMonkey、Rhino、Hermes等。
></details>

Native 提供 WebView，前端用 HTML、CSS、JS 写业务。

>小程序是WebView+Native的双线程模型。

1. 互相调用：

    1. Native调用WebView的JS方法（`window.前端定义方法`）
    2. WebView调用`桥协议`（`window.客户端定义方法`）、或触发`自定义URL Scheme`（`myscheme://客户端定义路径`）
2. 资源访问机制

    1. 以本地协议`file`方式访问Native内部资源。

        - 字体等静态资源可放客户端本地，e.g. `file:///android_asset/fonts/myFont.ttf`。
    2. 以远程`URL`方式访问线上资源（http/https）。
    3. 增量替换机制（不依赖发包更新）

        1. Native包内下载、解压线上的打包资源，再替换旧资源。
        2. ~~manifest~~
    4. URL限定，限制访问、跨域问题的解决方案

        1. 可以限制WebView的能发起的请求内容。
        2. 可以替代WebView进行会触发跨域的AJAX请求。
3. 页面在客户端内打开方式

    1. 针对产品功能性页面：

        用 `file` 打开客户端包里的 HTML，JS、CSS、图片等也一起打包。

        - 本地页面直接请求可能跨域，可让客户端接口代理请求。
    2. 针对运营活动页面：

        用远程`URL`方式请求。
4. 身份验证机制

    Native创建WebView时，根据客户端登录情况注入跟登录有关的信息（session_id或token）至WebView（可注入到全局对象或cookie）。

    >注入登录cookie时应核对白名单主机及cookie的Domain范围。cookie按域名、路径等条件匹配，不按端口隔离。
5. 开发测试

    1. 提供**切换成线上资源请求方式**的功能，用代理工具代理成本地资源。

### WebView的前端处理
1. 与Native通信方式：

    >1. `桥协议`（JSI没有这个限制）都是以**字符串**（数据用JSON字符串）的形式交互，向客户端传递：
    >
    >    1. 全局的方法名 -> 客户端调用`window.方法名(JSON数据)`
    >    2. 匿名函数 -> 客户端调用`(匿名函数(JSON数据))`
    >2. WebView无法判断是否安装了其他App。
    >3. 要判断是否在某个 App 内，看注入的全局方法、客户端回调或 `navigator.userAgent`。
    >4. `桥协议` 只在 App 内用。`自定义URL Scheme` 由系统处理，能跨 App 分享。iOS **通用链接**用和 App 关联的 HTTP(S) 地址。
    >5. 桥协议、URL Scheme 传消息都要时间，时效要求高时要留意。JSI 能同步调用，具体看接口。
    >6. 客户端能否拦截跳转、全局方法调用等操作，要提前和客户端确认。

    1. `桥协议` 由 Native 往 WebView 的 `window` 注入方法，页面调用它触发 Native 操作。

        >1. 客户端注入方式：javascript伪协议方式`javascript: 代码`。
        >2. 注入JS代码可以在创建WebView之前（`[native code]`）或之后（全局变量JS注入）。
        >- 若注入的方法为`undefined`，则认为不在此App内部。
    2. `自定义URL Scheme` 靠 Native 拦截跳转。e.g. 设 `<iframe>`、`<img>` 的 `src`，点 `<a href>`，或给 `window.location.href` 赋值。

        ><details>
        ><summary><code>URL Scheme</code></summary>
        >
        >网页用 Scheme 唤起 App，e.g. `myscheme://my.hostxxxxxxx`。客户端用 DeepLink、Deferred Deeplink 处理。Android 在 AndroidManifest.xml 注册 Scheme，iOS 在 App 属性里配置。
        ></details>

        >1. 客户端还能拦截 `console`、`alert` 等。相比注入全局变量，拦截逻辑可藏在客户端，不会被页面重写。
        >2. 有些App会设置允许跳转的其他App的白名单或黑名单（记录其他APP的Scheme），如：微信白名单。
        >3. 除了增加回调函数且被客户端调用，否则无法准确判定是否在此App内部。
        >4. 跨App使用`自定义URL Scheme`，其后面的字符串要产生的行为仅目的App能理解。
        >5. 短时间内多次触发 Scheme，可能只传到最后一次，e.g. 连续改 `window.location.href`。
        >6. 想“关闭 WebView 后再执行某功能”，别等 WebView 关了才跳转。和异步 `XMLHttpRequest` 一样，跳转可能来不及发出。试试先用桥协议通知客户端。

        1. JS触发

            1. iOS 8 及以前可用 `<iframe src="自定义URL Scheme">` 或 `window.location.href="自定义URL Scheme"`。iOS 9+ 用后者。
            2. iOS 9+ 支持 Universal Links（通用链接）。关联域名后，已安装的 App 可以接管符合条件的链接，没安装就在浏览器打开原网址。还要看打开来源和用户选择。

                >需要HTTPS域名配置、iOS设置等其他端配合。

                >参考：[通用链接（Universal Links）的使用详解](http://www.hangge.com/blog/cache/detail_1554.html)、[Supporting universal links in your app](https://developer.apple.com/documentation/xcode/supporting-universal-links-in-your-app)、[Support Universal Links](https://developer.apple.com/library/content/documentation/General/Conceptual/AppSearch/UniversalLinks.html#//apple_ref/doc/uid/TP40016308-CH12-SW2)。
            3. Android支持`<iframe src="自定义URL Scheme">`和`window.location.href="自定义URL Scheme"`跳转

            - <details>

                <summary>Scheme 唤起 App 后，页面一直没隐藏就跳到落地页或下载地址。这只能推测是否安装。</summary>

                1. 方法一（推荐）：

                    ```js
                    // 尝试跳转URL Scheme
                    location.href = '自定义URL Scheme'; // 若支持则也可以用`<iframe>`

                    const delay = 2000; // 按实际情况设置2~5秒

                    const timer = setTimeout(() => {
                      location.href = '落地页/下载地址';

                      removeEventListener();
                    }, delay);

                    // visibilitychange 事件方法（webkitvisibilitychange - webkitHidden，mozvisibilitychange - mozHidden）
                    function clearFunc1() {
                      if (document.hidden) {
                        clearTimeout(timer);

                        removeEventListener();
                      }
                    }

                    // pagehide 事件方法
                    function clearFunc2() {
                      clearTimeout(timer);

                      removeEventListener();
                    }

                    function removeEventListener() {
                      document.removeEventListener('visibilitychange', clearFunc1);
                      window.removeEventListener('pagehide', clearFunc2);
                    }

                    // 若检测到隐藏页面，则阻止跳转落地页/下载地址（认为App已安装、已成功跳转URL Scheme）
                    document.addEventListener('visibilitychange', clearFunc1);
                    window.addEventListener('pagehide', clearFunc2);
                    ```
                2. 方法二：

                    >浏览器退到后台时，定时器可能变慢。主线程忙也会让回调晚执行。

                    ```js
                    // 尝试跳转URL Scheme
                    location.href = '自定义URL Scheme';    // 若支持则也可以用`<iframe>`

                    const delay = 2000;         // 按实际情况设置2~5秒

                    const start = Date.now();
                    setTimeout(function () {
                      if (Date.now() - start < delay + 100) {  // 还在这个页面，认为没有安装App
                        location.href = '落地页/下载地址';
                      }
                    }, delay);
                    ```
                </details>

            >落地页跳转App下载地址，除了iOS的企业包要注意用[`itms-services://?action=download-manifest&url=网站链接.plist`](https://support.apple.com/zh-cn/guide/deployment/depce7cefc4d/web)之外，其他情况都可以直接打开下载地址。
        2. <details>

            <summary>在WebView中通过应用宝页面<strong>下载/打开</strong>其他APP</summary>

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

                        >若有一些特殊字符，则可以用`encodeURIComponent`转义属性名和属性值。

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
    3. WebView提供给Native调用的全局回调函数（或匿名函数）。

        ><details>
        ><summary>对于动态创建的全局回调函数，要注意同名覆盖问题</summary>
        >
        >e.g.
        >
        >```js
        >let _localCounter = 1 // 同一个方法名快速请求时，可能 Date.now() 还没有变化
        >
        >function invokeJSBridge (method, arg, { hasCallback = true } = {}) {
        >  return new Promise((resolve, reject) => {
        >    if (typeof window.客户端定义方法 === 'function') {
        >      let callbackName = ''
        >
        >      // 创建客户端回调
        >      if (hasCallback) {
        >        callbackName = `${method}CallbackName_${_localCounter}`
        >        _localCounter += 1
        >
        >        window[callbackName] = (res) => {    // fixme: 增加定时器处理长时间未被客户端回调的方法
        >          try {
        >            resolve({ result: 'ok', data: JSON.parse(res) })
        >          } catch (e) {
        >            resolve({ result: 'error', data: res })
        >          }
        >          window[callbackName] = null
        >        }
        >      }
        >
        >      // 调用客户端方法
        >      window.客户端定义方法( // 桥协议
        >        method, // 方法名
        >        JSON.stringify(arg || {}),  // 传参
        >        callbackName  // 回调
        >      )
        >
        >      // 无客户端回调时直接完成
        >      if (!hasCallback) {
        >        resolve({ result: 'ok', data: '' })
        >      }
        >    } else {
        >      reject(arg)
        >    }
        >  })
        >}
        >
        >
        >/* 使用测试 */
        >invokeJSBridge('方法名', '参数')
        >  .then((res) => {  // 是客户端、且调用成功&&客户端执行回调
        >    // 根据res处理客户端执行之后业务
        >  })
        >  .catch((res) => { // 不是客户端
        >    // 非客户端业务
        >  })
        >```
        ></details>

    >接口可加「透传数据」。前端调用时多传一个参数，客户端异步回调时原样带回来。

    4. 以 全双工通讯协议 作为桥梁通信，如：前端的websocket，客户端启动在后台的通信服务。
    5. RN前端和`<WebView>`组件通信：`postMessage`。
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

    0. 协议规范（强类型）
    1. 客户端返回的错误码规则（错误码决定错误类型，如：调用未注册接口、导致crash、参数问题）
    2. js错误兜底（`try-catch`、超时时间），错误码处理（如：提示版本问题、提示升级、静默失败无反馈）
3. 接口文档，如何根据代码自动生成（jsdoc、typedoc）

    1. 调试页可以边改示例边运行，参考 [ant-design](https://github.com/ant-design/ant-design) 用的 [sandpack](https://github.com/codesandbox/sandpack)。
4. 三端怎么同步协议变更？

    前端、iOS、Android 选一端维护协议，自动生成三端接口代码。
5. 监控接口成功率，异常时上报、告警。
6. 把这些步骤接入工程流程。

### WebView性能
>参考：[WebView性能、体验分析与优化](https://tech.meituan.com/2017/06/09/webviewperf.html)。

1. 移动端技术演进：Native -> Hybrid -> Native容器 -> 自绘

    1. Native App 体验流畅，开发成本高，更新要发包。
    2. WebView的页面

        1. 一套页面跨平台，开发快、成本低。
        2. 性能不及原生应用（因为要初始化WebView，[前端「增量」原则](../前端内容/README.md#前端增量原则)决定）
        3. 不依赖Native发包更新（注意避免违反苹果的热更新条款）

    ![原生实现 VS. 页面实现](./images/webview-1.png)

    3. Native容器方案

        e.g. Weex、RN。JS 用 Vue、React 维护虚拟节点，经 Bridge 或 JSI 和 Native 通信，由 Native 渲染组件。

    >Native 容器方便快速开发、动态更新。Flutter 这类自绘方案在性能、跨端一致性上有优势，动态更新的选择少些。

    4. 自绘方案

        客户端给画布，框架自己画 UI，省去通过 Bridge 把渲染指令逐条转给原生控件的开销。

        >e.g. Flutter 用 Skia 渲染时，在系统给的 2D 画布（`Canvas`）上画 Widget。少依赖 WebView 和原生控件，Android、iOS 更容易保持一致。
2. WebView启动流程

    ![WebView启动流程](./images/webview-2.png)

    1. 常见瓶颈是**初始化 WebView**。启动时可能卡顿、页面加载慢，保留实例又占内存。
    2. App 打开 WebView，要先启动浏览器内核，再建立连接。
    3. 前端先做 [网站性能优化](../前端内容/README.md#网站性能优化)。启动、复用等优化要和 Native 一起做。[WebView性能、体验分析与优化](https://tech.meituan.com/2017/06/09/webviewperf.html)

---
## 其他语言2Native
前端通过桥（`其他语言2Native`）调用原生代码，App 再通过桥（`Native2其他语言`）回调前端。

如：Dart2Native、React Native2Native、Weex2Native。

1. [其他语言2Native调试](../代码调试相关/README.md#其他语言2native调试)
2. [适配布局（与设计师协作思路）](../还原设计稿/README.md#适配布局与设计师协作思路)
