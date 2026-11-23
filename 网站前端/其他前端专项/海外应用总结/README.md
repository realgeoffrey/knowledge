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
3. 日期格式、时区和偏移量、历法、每周从哪天开始

    >[dayjs](https://github.com/iamkun/dayjs)
4. 数字标点（如：小数分隔符，千位分隔符）
5. 货币单位
6. 字符集
7. 复数规则（zero、one、two、few、many、other）

    >[js-lingui](https://github.com/lingui/js-lingui)
8. 性别问题
9. 序数（1st、2nd、3rd、4th 等）
10. 安全性和敏感性（文化、宗教与民族、地缘政治、节日、手势含义、当地法律法规、颜色含义、数字忌讳）

    >过滤跟地区走，同一地区的各语言都要处理。e.g. 某项目只在 taiwan 地区把「国家」换成「地区」，简体、繁体、英文都要改，其他地区不动。
11. 词汇的上下文（如：某一个词汇有多重含义）、大小写含义变化的词

| 问题领域 | [ICU](https://github.com/unicode-org/icu) 能做什么 | 还要给它什么，或自己做什么 |
| :--- | :--- | :--- |
| 日期、时间、时区、历法 | 按指定时区和历法格式化 | 明确是同一时刻、当地钟点，还是只有日期。见[多时区](./多时区/README.md) |
| 数字、货币、百分比 | 处理分组、小数位、符号等 | 指定币种。切换语言不会换汇 |
| 复数、序数 | 按语言和数字选类别 | 译文要有对应分支 |
| 字符集 | 做编码转换、规范化等 | 确认源编码，检查字体有没有对应的字形 |
| 语法性别 | MessageFormat 的 `select` 能按传入的值选分支 | 提供数据和译文，不能指望它从人名猜性别 |
| 文字长度、高度 | 不负责页面排版 | 用真实译文试换行、截断和行高 |
| 书写顺序（RTL） | 处理双向文本 | 页面方向、布局和图标另看 |
| 地区用词、文化习惯、合规要求 | 不替业务做判断 | 按地区维护术语表和审核规则 |

>[ICU与国际化（i18n）](./ICU与国际化（i18n）/README.md)

### 书写顺序
>阿拉伯文、希伯来文、波斯文等从右往左写。

0. HTML 先定整页方向

    >只改书写方向，`float`、绝对定位等布局可能还得单独调。

    先用 `<html dir="rtl">` 或 `<html dir="ltr">` 定方向。布局优先写 `margin-inline-start`、`padding-inline-end`、`text-align: start`。[W3C 书写方向指南](https://www.w3.org/International/questions/qa-html-dir)
1. CSS 设置左右翻转（镜像）

    以前把父级整体 `scaleX(-1)`，文字和部分图标再翻回来。页面看起来反过来了，DOM 和键盘焦点顺序却没变。只翻需要换向的图标更省事。

    ```html
    <nav dir="rtl" lang="ar">
      <button type="button"><span class="back" dir="ltr" aria-hidden="true">←</span> السابق</button>
    </nav>
    ```

    ```css
    .back { display: inline-block; margin-inline-end: .5em; }
    [dir="rtl"] .back { transform: scaleX(-1); }
    ```

    >具体参考：[苹果指南](https://developer.apple.com/cn/design/human-interface-guidelines/right-to-left)、[Material Design 指南](https://www.mdui.org/design/usability/bidirectionality.html)、[微软指南](https://learn.microsoft.com/zh-cn/windows/apps/design/globalizing/design-for-bidi-text)。
2. 老项目里也试过在创建虚拟 DOM 时换样式

    以前的页面写死了 `left/right` 和两边的 margin、padding、border 等，可在构建时配合 [rtlcss](https://github.com/MohammadYounes/rtlcss) 处理。RN 等跨端项目先看客户端 SDK 已经处理了哪些属性。

    >下面是旧思路，`isRtl`、`getRTLStyle` 由项目提供。自动 JSX 运行时不一定调用 `React.createElement`。已经跟随方向变化的逻辑属性、Flex 布局别再换一遍。e.g. `flex-direction: row` 下，RTL 的 `flex-start` 已在右边。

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
            2. 给泰文等单独调行高。查内容有没有纵向溢出时，比较 `dom.scrollHeight` 和 `dom.clientHeight`，后者不含边框。

                - 还可先找出 `font-size`、泰文音标和渲染高度的关系，再用上面的办法兜底。
- 双向文本（Bi-directional text）混排问题

    LTR 和 RTL 混排时，内存里存的顺序和屏幕上看到的可能不同。Unicode 双向算法（[Unicode Bidirectional Algorithm](https://unicode.org/reports/tr9/)，Bidi）决定怎么排。

    - 先看常见的三类。中英文、阿拉伯文字母等强类型字符有明确方向。数字等弱类型、空格和部分标点等中性字符的显示位置还要看上下文。
    - e.g. 英文页面显示用户昵称和订单号。昵称可能是阿拉伯文，后面的数字、冒号跟谁排？

    ```html
    <p dir="ltr"><bdi dir="auto">ليلى</bdi>: 3 orders</p>
    <p dir="rtl" lang="ar">رقم الطلب: <bdi dir="ltr">SKU-42</bdi></p>
    ```

    用 `<bdi>` 把这段文字和周围隔开。昵称方向未知，用 `dir="auto"`。订单号确定从左往右读，就写明 `dir="ltr"`。

    >只能传纯文本时，方向未知的片段可用 FSI（U+2068）开头、PDI（U+2069）结尾。方向已知就把开头换成 LRI（U+2066）或 RLI（U+2067）。不要手动把字符倒过来存。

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
    >        一个页面用多个词条，同一个词条也可能被多页引用。改译文前先看会影响哪些页面。
    >    3. 审核词条和译文，自动检查敏感词
    >    4. 按项目（APP）区分权限，按页面区分权限
    >    5. 按平台、语言校验占位符。e.g. 译文能否编译、`{name}` 有没有丢、`plural` 有没有兜底分支。
3. 运行时热更新

    旧语言包随应用发布，更新失败还能用。重启 App、切语言时拉新译文，不用重装 App 或重建 H5。

- 按国家/地区

    1. 构建时用文件后缀区分地区，e.g. `.th.tsx/scss/js`。

        >这个项目把印尼、马来西亚、泰国、菲律宾、越南和中东分别记作 `id`、`ms`、`th`、`ph`、`vi`、`me`。别直接把这些后缀传给 `Intl`。e.g. `ms-MY` 里的 `ms` 是马来语，`MY` 才是马来西亚。越南语在越南可写 `vi-VN`。

        语言包小可以一起打包，量大时按语言加载，留一份兜底。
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
