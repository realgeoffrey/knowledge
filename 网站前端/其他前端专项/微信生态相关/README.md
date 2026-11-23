# 微信生态相关

## 目录
1. [概念](#概念)
1. [微信调试开发](#微信调试开发)

    1. [`WeixinJSBridge`](#weixinjsbridge)
    1. [微信外部链接](#微信外部链接)
    1. [微信内访问第三方页面的网页授权](#微信内访问第三方页面的网页授权)
1. [小程序相关](#小程序相关)

    1. [taro](#taro)

---
### 概念
1. 微信[开放平台](https://open.weixin.qq.com/)：

    移动应用接微信登录、分享，网站应用接扫码登录等。符合条件的应用、公众号、小程序可以绑定到同一个开放平台账号。

    >e.g. 在微信内从 [H5 打开 App](https://developers.weixin.qq.com/doc/oplatform/Mobile_App/WeChat_H5_Launch_APP.html)，用开放标签 `wx-open-launch-app` 时，还要在开放平台关联要打开的移动应用。

2. 微信[公众平台](https://mp.weixin.qq.com/)：

    管理公众号（服务号、订阅号）、小程序等。以公众号里的 H5 为例，常用到两套能力。

    1. [网页授权](#微信内访问第三方页面的网页授权)识别访问页面的微信用户。
    2. [JSSDK](https://developers.weixin.qq.com/doc/offiaccount/OA_Web_Apps/JS-SDK.html) 调用扫码、分享等客户端能力。

    >e.g. 授权登录成功，却调不起扫一扫。先分开查公众号的网页授权域名和 JS 接口安全域名，配好一个不代表另一个也好了。
3. 多端开发（e.g. uni-app）时，先分清代码跑在哪一端。小程序里调小程序 API，微信内的 H5 调 JSSDK，App 接入微信能力再看开放平台。

- 字段概念

    >来自：[小程序登录](https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/login.html)。

    1. AppID 标识公众号、小程序、开放平台应用等。

        >公众号网页授权用公众号的 AppID。网站扫码登录、小程序登录各用对应应用的 AppID，不能混用。

        - AppSecret 是对应应用的密钥，留在服务端。别把它写进 H5 或小程序包。
    2. OpenID 标识**某个 AppID 下的用户**。
    3. session_key（小程序会话密钥）

        小程序调 `wx.login` 拿临时 code，服务端换取 OpenID、session_key，再给客户端签发业务登录凭证。调用微信服务端 API 另用 access_token。

        >`session_key` 留在服务端，别把它当业务登录凭证发给前端。
    4. UnionID 用来关联同一开放平台账号下不同应用里的同一个用户。

        >e.g. 同一用户的公众号 OpenID 和小程序 OpenID 通常不同。两端绑定了同一个开放平台账号，且都拿到 UnionID，才可以按它关联。没返回 UnionID 时，先用对应的 AppID 和 OpenID 识别该应用里的用户。

---
## 微信调试开发
1. 先查用的是哪个公众号的 AppID，页面域名有没有配置为 JS 接口安全域名，账号有没有要调的接口权限。
2. 引入 JSSDK。要签名的 URL 取实际打开的页面地址，保留查询参数，去掉 `#` 和后面的片段。重定向、SPA 切页后尤其要核对。
3. 服务端核对允许签名的页面，使用该公众号的 `jsapi_ticket` 生成签名。前端把返回的 `appId`、`timestamp`、`nonceStr`、`signature` 和所需的 `jsApiList` 传给 `wx.config`。
4. 在 `wx.ready` 里调用接口，`wx.error` 里查配置错误。e.g. 报签名错误，先比对前后端用的 URL、AppID、随机串和时间戳。
5. 配置成功，某个接口仍不能用，再查客户端版本、功能支持和接口返回值。微信支付还要按支付接口的要求单独核对参数。
6. 连请求都没发出时，先查 WebView 的网络和证书错误。记录系统、微信版本和进入页面的方式，别把某个版本的内核或缓存行为当固定规则。
7. 聊天里直接点 URL，可能拉不起 App，分享出来也只有纯文本。还要试试点分享卡片或扫码打开，页面权限可能不同。

### `WeixinJSBridge`
>`WeixinJSBridge`是底层的接口，建议使用官方封装的[JSSDK](https://developers.weixin.qq.com/doc/offiaccount/OA_Web_Apps/JS-SDK.html)。

1. `WeixinJSBridge.invoke("API名称", 参数对象, 回调函数)`
2. `WeixinJSBridge.on("事件名称", 回调函数)`

### 微信外部链接
遵守[《微信外部链接内容管理规范》](https://weixin.qq.com/cgi-bin/readtemplate?t=weixin_external_links_content_management_specification)，避免被封禁。

### 微信内访问第三方页面的网页授权
授权流程根据[《微信网页开发/网页授权》](https://developers.weixin.qq.com/doc/offiaccount/OA_Web_Apps/Wechat_webpage_authorization.html)进行。

1. 在公众号后台配置网页授权域名。发起授权时带上回调地址、所需的 `scope`，以及服务端生成的、和当前会话绑定的一次性 `state`。
2. 回调后先核对 `state`。用户拒绝、没有 `code` 或校验不通过，给出提示，别反复跳回授权页。
3. 服务端用 `code` 换网页授权凭证，按需取得用户标识，再建立自己的登录态。网页授权凭证、公众号普通接口凭证和业务登录凭证分开用。

>以前在 iOS 上从 H5 跳到授权页遇到过弹窗。回归时分开试直接打开、扫码和分享卡片，核对最终回调地址和授权结果。

---
## 小程序相关
1. 模拟器里有些限制、设置不生效，最后以真机为准。
2. 小程序的页面栈有上限，先看哪些页面要保留。

    - 从列表进详情，还要原样返回，用 `wx.navigateTo`。详情页切下一条，不需要留下刚才那条，可用 `wx.redirectTo` 替换当前页。去 tabBar 页面用 `wx.switchTab`。
    - 老项目里碰到过 10 层的限制。连续点进详情再逐级返回，检查页面栈和列表位置。

    [小程序无限层级路由方案](https://blog.51cto.com/u_15495832/5153304)、[小程序无限层级路由方案（无框架依赖）](https://juejin.cn/post/6844903732967276558)
3. PC 端和手机端用的网络环境可能不同。代理工具没看到请求，还要拿真机调试信息和服务端日志核对。

### [taro](https://github.com/NervJS/taro)
>下面是旧项目碰到的现象。复现时记下 Taro、目标端和基础库版本。

1. 组件库

    1. `<Button>` 加了 `className` 后，按下去看不到 `hoverClass` 的效果。先看按下时类名有没有变化，再查样式优先级。用同样的样式试 `<View>`，结果可能不同。
    2. `<Swiper>` 动态改配置后渲染异常。把改属性和增删滑块拆开试，记录当前页下标。老项目当时先固定配置避开了这个问题。
2. 样式

    e.g. `-webkit-box-orient: vertical;` 写在 `.scss` 里，构建后找不到。当时改成在 `.tsx` 里写内联样式。排查时对照编译产物，确认是哪一步改了 CSS。
