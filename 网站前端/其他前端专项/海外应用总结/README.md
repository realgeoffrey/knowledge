# 海外应用总结

## 目录
1. [语言问题（翻译）](#语言问题翻译)
1. [书写顺序](#书写顺序)
1. [翻译系统](#翻译系统)
1. [其他](#其他)
1. [多时区](./多时区/README.md)
1. [ICU与国际化（i18n）](<./ICU与国际化（i18n）/README.md>)

---
### 语言问题（翻译）
1. 文字长短不一、文字高度不一
2. 书写顺序，`ltr`、`rtl`（整个界面布局习惯跟随书写顺序变化，关注用户交互体验）
3. 时间问题：日期显示，时区（偏移量），历法，周起始日

    >[dayjs](https://github.com/iamkun/dayjs)
4. 数字标点（如：小数分隔符，千位分隔符）
5. 货币单位
6. 字符集
7. 复数规则（zero、one、two、few、many、other）

    >[js-lingui](https://github.com/lingui/js-lingui)
8. 性别问题
9. 序数（1st、2nd、3rd、4th、等）
10. 安全性和敏感性（文化、宗教与民族、地缘政治、节日、手势含义、当地法律法规、颜色含义、数字忌讳）

    >过滤跟地区走，同一地区的各语言都要处理。e.g. 某项目只在 taiwan 地区把「国家」换成「地区」，简体、繁体、英文都要改，其他地区不动。
11. 词汇的上下文（如：某一个词汇有多重含义）、大小写含义变化的词

| 问题领域 | [ICU](https://github.com/unicode-org/icu)能解决吗？ | 解决方案/备注 |
| :--- | :--- | :--- |
| 日期/时间/时区/历法 | ✅ 完美 | "DateFormat, TimeZone, Calendar" |
| 数字/货币/百分比 | ✅ 完美 | "NumberFormat, Currency" |
| 复数规则/序数 | ✅ 完美 | "PluralRules, MessageFormat" |
| 字符集 | ✅ 完美 | Unicode 支持 |
| 语法性别 (文本内) | ✅ 完美 | MessageFormat (select) |
| 文字长度/高度 | ❌ 不能 | 靠 CSS 弹性布局、UI 设计规范 |
| 书写顺序 (RTL) | ⚠️ 仅数据 | ICU 提供算法，CSS 负责界面翻转 |
| 政治/地缘敏感词 | ❌ 不能 | 靠内容审查、CMS 术语表、自定义业务逻辑 |
| 颜色/禁忌/法律 | ❌ 不能 | 靠设计系统 (Design System) 和 法务合规 |

>[ICU与国际化（i18n）](./ICU与国际化（i18n）/README.md)

### 书写顺序
>阿拉伯文、希伯来文，波斯文 等从右至左的语言文字。

0. HTML全局设置整个DOM

    >只改书写方向，`float`、绝对定位等布局可能还得单独调。

    先用 `<html dir="rtl">` 或 `<html dir="ltr">` 定方向。布局优先写 `margin-inline-start`、`padding-inline-end`、`text-align: start`。[W3C 书写方向指南](https://www.w3.org/International/questions/qa-html-dir)
1. CSS设置左右翻转（镜像）

    1. 父级整体：`transform: scaleX(-1)`
    2. 子级的文字、某些图标等，再翻转回去：`transform: scaleX(-1)`、`text-align: right`

        可以写一个组件，包裹需要翻转回去的节点。

    ```html
    <!-- e.g. 利用 transform 实现全局镜像（左右颠倒） -->
    <div style="transform: scaleX(-1)">
      <!-- 文字向右对齐，重置镜像 -->
      <p style="transform: scaleX(-1); text-align: right;">
        居右 على الرغم من أن لديه بعض الصعوبات على سبيل المثال
        <br>، بعض الرجل يمكن أن مجرد فتح devtools وإزالة أو تغيير قسم
        'لانغ'. لمنع هذا ، أوصي بوضعه في المتغير.
      </p>

      <!-- 镜像（左右颠倒） -->
      <div>
        镜像的内容123
      </div>
    </div>
    ```

    >具体参考：[苹果指南](https://developer.apple.com/cn/design/human-interface-guidelines/right-to-left)、[Material Design 指南](https://www.mdui.org/design/usability/bidirectionality.html)、[微软指南](https://learn.microsoft.com/zh-cn/windows/apps/design/globalizing/design-for-bidi-text)。
2. 劫持创建虚拟DOM的函数，对样式统一镜像修改

    >若是RN等，则可以考虑这一块由客户端SDK完成。

    e.g. 交换 `left/right`、两边的 margin、padding、border、borderRadius 和 flex 的 `flex-start/flex-end`，模拟 `direction: rtl;`。类似 [rtlcss](https://github.com/MohammadYounes/rtlcss)。

    >若布局已经使用逻辑属性并继承了 `dir`，应避免再次手工交换左右。

    ```js
    // e.g. 仅演示调用 React.createElement 的旧式 JSX 转换；自动 JSX 运行时使用独立入口
    const oldCreateElement = React.createElement;

    export default function rtlReactHook() {
      if (!React._rtlHooked) {
        React.createElement = (type, props, ...children) => {
          if (isRtl && props && props.style) {
            // RTL样式统一镜像处理
            props = { ...props, style: getRTLStyle(props.style) };
          }
          return oldCreateElement(type, props, ...children);
        };
        React._rtlHooked = true;
      }
    }
    ```
3. 细节注意

    1. 动画、绝对定位的数值是否考虑取负值
    2. 方向敏感的图标要逐个看。RTL 下右箭头表示后退，左箭头表示前进，可能要重做图标。
    3. 留意文字长度（如：阿拉伯文أَبْجَدِيَّة عَرَبِيَّة宽度较长）、留意文字高度（如：泰文อักษรไทย高度较高）

        >有点类似兼容颜文字。

        - 针对文字高度问题，解决方案：

            1. 不写死 `line-height`、`height`，或用 `min-height`，让文字撑开。

                >代价是不能保证和设计稿一样高。
            2. 泰文等单独加大行高。也可在 `dom.scrollHeight`（内容高度）超过 `dom.offsetHeight`（容器高度）时再调。

                - 还可先找出 `font-size`、泰文音标和渲染高度的关系，再用上面的办法兜底。
- 双向文本（Bi-directional text）混排问题

    LTR 和 RTL 混排时，内存里存的顺序和屏幕上看到的可能不同。Unicode 双向算法（[Unicode Bidirectional Algorithm](https://unicode.org/reports/tr9/)，Bidi）决定怎么排。

    - unicode 定义来三种类型的字符，

        1. 强类型有方向，也影响前后字符。e.g. 中英文 ltr、阿拉伯文 rtl。
        2. 弱类型主要是数字和相关符号，方向性比强类型弱。
        3. 中性字符看上下文定方向，e.g. 大部分标点、空格。

    ```text
    ar 1 times

    1 ar times // error

    // 强转换 ltr Mark
    U+200E
    ar &lrm; 1 times

    // U+202B direction rtl

    // 隔离 Isolate,避免受到其他字符影响
    // <bdi>
    &#x2066; ar &#x2069; 1 times

    // 覆盖 Override 展示内存方向
    // <bdo>
    // 强制将字符按内存顺序从左向右展示
    &#x202d; ar 1 times
    ```

### 翻译系统
>这个项目里，下载 App 时定**国家/地区**，构建和运行时都要区分。一个地区能配多种**语言**，用户在 App 内只能切语言。

1. 构建时调翻译系统接口，把译好的 JSON 文件拉到本地。
2. 代码只引用词条 id，展示时从语言包取译文。id 可以是原文，也可以是有含义的名字。

    1. ~~先写代码，后翻译~~

        从代码提取词条，整理成资源文件或上传翻译平台。翻完再下载到应用。

        >最早用 Excel 收集词条，翻完再手动填回代码。
    2. 先录词条，开发和翻译并行

        1. 需求方先在平台录入词条。
        2. 开发创建 id 并写进代码，翻译人员同时在平台翻译。

        >开发和翻译能**并行**，但要和需求方提前约好词条格式。复杂的复数、性别分支需要培训。只做变量替换会丢掉这些能力，也可像 i18next 那样分开翻译单复数。

    >- 翻译系统细节
    >
    >    1. 各角色权限划分：
    >
    >        开发接入 id、构建、发布、验证。产品和运营录词条、审核权限。翻译人员负责译文。
    >    2. 支持词条的复用：
    >
    >        翻译词条 <-多对多-> 页面（需求）
    >    3. 审核词条、翻译机制；敏感词自动化校验
    >    4. 按项目（APP）区分权限，按页面区分权限
    >    5. 不同平台、语言的占位符校验、替换
3. 运行时热更新

    旧语言包随应用发布，更新失败还能用。重启 App、切语言时拉新译文，不用重装 App 或重建 H5。

- 按国家/地区

    1. 构建时用文件后缀区分地区，e.g. `.th.tsx/scss/js`。

        >id->Indonesia、ms->Malaysia、th->Thailand、ph->Philippines、vi->Vietnam、me->Middle East。

        语言包可以都打包在一起（一般也不会很大）。
    2. 构建或运行时读取 App 的地区、语言环境变量，用 if-else 处理差异。

### 其他
1. 海外资源CDN加速，如：<https://www.akamai.com>

    >按目标地区选 CDN，降低访问延迟。
1. 系统部署
1. 海外支付体系的建设

    >按当地习惯接支付。e.g. 东南亚 GrabPay、GoPay，欧洲 SEPA，中东 Mada。
1. 合规性要求

    >数据处理和隐私保护要看当地法规，e.g. 欧盟 GDPR、加州 CCPA、新加坡 PDPA。
1. 网络差的地区，优先看弱网加载、压缩、缓存、离线支持和渐进式加载（Progressive Loading）。
1. 分地区看页面加载时间、API 响应时间、错误率和用户行为。
1. 社交媒体

    WhatsApp、Instagram、Facebook、TikTok、X（Twitter）
1. 地图软件
1. 节假日，风俗对业务的影响
