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

    H5、App 接入微信登录、支付、分享、[打开其他APP](https://developers.weixin.qq.com/doc/oplatform/Mobile_App/WeChat_H5_Launch_APP.html) 等功能。

>1. App、小程序、网站、公众号可绑定到同一开放平台账号，用 UnionID 认出同一个用户。
>2. 微信内的交互看公众平台，外部应用接微信看开放平台。

2. 微信[公众平台](https://mp.weixin.qq.com/)：

    公众号（服务号、订阅号）、小程序、小游戏、企业微信。

    1. 微信[JSSDK](https://developers.weixin.qq.com/doc/offiaccount/OA_Web_Apps/JS-SDK.html)：

        微信内的 H5 用它调硬件和微信功能。
    2. 开发小程序、小游戏。
3. 多端开发（e.g. uni-app）以小程序为基础，也可能用到开放平台、JSSDK。

- 字段概念

    >来自：[小程序登录](https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/login.html)。

    1. AppID 标识公众号、小程序、开放平台应用等。

        >微信开放平台的AppID无法用在微信公众号登录，只能作为客户端第三方登录使用。

        - AppSecret 是小程序密钥，在账号设置里生成后保存。
    2. OpenID 标识**某个 AppID 下的用户**。
    3. session_key（小程序会话密钥）

        小程序调 `wx.login` 拿临时 code，服务端换取 OpenID、session_key，再给客户端签发业务登录凭证。调用微信服务端 API 另用 access_token。

        >session_key 留在服务端做签名校验和加解密，不能发给前端。

        >e.g. 前端调用接口返回`rawData`和`signature`（`signature = sha1( rawData + session_key )`），只有后台有session_key，因此后台收到前端发来的2个值能校验真伪。
    4. UnionID 标识**同一个开放平台账号下的用户**。应用要先绑定到该账号。

        >e.g. 同一个用户在已绑定的 App、H5、公众号、小程序、小游戏里，UnionID 相同。

---
## 微信调试开发
1. 先查调用域名是否在接口允许的安全域名里。

    1. 在该域名实际调用，失败就看错误码，确认是不是权限问题。
    2. 基本权限，公众号申请appid之后就可以获得。高级权限，仅有内部app才可以申请获得。

    如：`WeixinJSBridge`。

    >一般不会有外部接口查询哪些域名支持哪些接口。
2. 引入对应的 SDK 文件。
3. 调用 `wx.config` 配置权限。
4. 要清微信 WebView 缓存或 cookie，我试过退出账号再登录。

    >现代版本Android微信也不是~~x5~~内核，而转用系统内置WebView内核。
5. 微信支付等提示`签名参数构造错`，尝试关闭代理后再试。
6. 若自定义CA证书有问题，则微信里可能就会拦截从而不发起请求（在其他APP可能只是提示证书有问题）。

    可能是操作系统问题或APP本身问题，尝试升级至最新版本。
7. 聊天里直接点 URL，可能拉不起 App，分享出来也只有纯文本。还要试试点分享卡片或扫码打开，页面权限可能不同。

### `WeixinJSBridge`
>`WeixinJSBridge`是底层的接口，建议使用官方封装的[JSSDK](https://developers.weixin.qq.com/doc/offiaccount/OA_Web_Apps/JS-SDK.html)。

1. `WeixinJSBridge.invoke("API名称", 参数对象, 回调函数)`
2. `WeixinJSBridge.on("事件名称", 回调函数)`

### 微信外部链接
遵守[《微信外部链接内容管理规范》](https://weixin.qq.com/cgi-bin/readtemplate?t=weixin_external_links_content_management_specification)，避免被封禁。

### 微信内访问第三方页面的网页授权
授权流程根据[《微信网页开发/网页授权》](https://developers.weixin.qq.com/doc/offiaccount/OA_Web_Apps/Wechat_webpage_authorization.html)进行。

>针对`A域名`发起微信登录授权到`B域名`，h5跳转登录授权页会弹出提示（iOS）——h5跳转`open.weixin.qq.com`前 iOS会拦截进行弹窗，可以用Node.js跳转登录授权页来去除弹出提示（iOS）。

---
## 小程序相关
1. 模拟器里有些限制、设置不生效，最后以真机为准。
2. 小程序10层路由问题

    [小程序无限层级路由方案](https://blog.51cto.com/u_15495832/5153304)、[小程序无限层级路由方案（无框架依赖）](https://juejin.cn/post/6844903732967276558)
3. https抓包能够抓到PC版微信小程序的请求包（Windows、macOS），抓不到手机版微信小程序的请求包（Android、iOS只能抓到静态资源）

### [taro](https://github.com/NervJS/taro)
1. 组件库

    1. `<Button>`的`hoverClass`要在没有`className`时才起作用（`<View>`的不受此限制）。
    2. `<Swiper>`动态改变配置会导致渲染错误（属性、内部滑块？），因此配置只能用固定不变的值。
2. 其他

    1. 有些样式写在`.scss`里会被框架删除，需要添加到`.tsx`模板上。

        e.g. `-webkit-box-orient: vertical;`
