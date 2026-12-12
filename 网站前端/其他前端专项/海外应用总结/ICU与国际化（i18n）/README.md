# ICU与国际化（i18n）

## 目录
1. [ICU的国际化技术栈](#icu的国际化技术栈)
1. [intl-messageformat](#intl-messageformat)
1. [vue-i18n](#vue-i18n)
1. [`Intl`例子](#intl例子)
1. [翻译内容中包含HTML标签](#翻译内容中包含html标签)
1. [翻译输入输出case问题](#翻译输入输出case问题)

---
>ICU（International Components for Unicode）是处理各地语言习惯的 C/C++、Java 库。能做文本分段（Text Boundary Analysis / Break Iterator）、排序和检索（Collation）、Unicode 规范化（Normalization）、音译（Transliteration）、双向排版（BiDi）、日期/数字/列表格式化和消息格式化（Message Formatting）。


### [ICU](https://github.com/unicode-org/icu)的国际化技术栈
e.g. 同一个日期，为什么美国先写月，英国先写日？从底往上看。

1. **Unicode** 定义字符和编码，给汉字、Emoji、拉丁字母等分配码点（Code Point）。日期怎么写不归它管。
2. **CLDR**（Common Locale Data Repository）存各地的习惯。

    XML 数据里有日期格式（美国 `MM/DD/YYYY`，英国 `DD/MM/YYYY`）、数字格式（中文用 `万`，英文用 `Million`）、复数规则等。
3. **ICU** 读取 Unicode 字符，查 CLDR 数据，按规则算出结果。

    >Chrome（V8）、Safari（JavaScriptCore）和 Node.js 通常已经内置 ICU，不用另装一份。完整 ICU 有百万行级别的代码，编译后数据包通常有 20～30MB。
4. **`Intl`** 是 JS 调用这些功能的接口。

    >ECMA-402 规定 `Intl` 的接口和行为，ICU 是常见实现。各环境的版本、语言数据可能不同。
- `intl-messageformat` 再封装 `Intl`，实现 ICU MessageFormat。

### [intl-messageformat](https://formatjs.github.io/docs/intl-messageformat)
`intl-messageformat` 解析 [ICU MessageFormat](https://unicode-org.github.io/icu/userguide/format_parse/messages/) 字符串，把**数量、性别、状态**等变量填进符合当地语法的句子。

>代码给数据，译文决定怎么说。

1. 占位符语法

    1. 语法定界符：`{`、`}`、`'`、`#`、`<标签>`（不被逃逸标志`'`覆盖）
    1. `{key, type, format}`

        1. `key`：替换的对象属性名
        1. `type`（可选）：类型，决定如何处理该值

            1. `number`、`date`、`time` 按 CLDR 规则格式化数字、日期、时间。
            1. `select` 按字符串精确选分支，和语言无关。
            1. `plural` 按基数选分支，`selectordinal` 按序数选，都用 CLDR 规则。
        1. `format`（可选）：格式化选项，根据`type`不同而不同
    1. `{数字}`替换的数组下标
    1. 支持[部分 HTML/XHTML/XML 规范](https://formatjs.github.io/docs/intl-messageformat#formatvalues-method)

        1. HTML标签上的任何属性会被忽略（报错）
        2. 不支持自闭标签，其被视为字符串字面量
        3. 所有标签都必须在`format`有对应的值（否则报错）

            >e.g. `new IntlMessageFormat('我是 <em>{name1}</em>', 'en-US').format({ name1: 1, em: (chunks) => '<em>' + chunks + '</em>' })`
    >`{key}` 里放人名、数字、文件名等动态数据。固定名词也是句子的一部分，拆出去可能破坏语序。
    >
    >怎么判断该不该拆？先问这个词要不要翻译，再问换个值后，句子其他地方要不要跟着改。任一答案是「要」，就留在译文里。e.g. 要变格的名词、随宾语变化的法语动词。
2. 逃逸标志`'`（以`'`结尾 或 覆盖到句子最后）

    主要转义`{`、`}`、`'`、`#`、`<标签>`。若需要输出单引号，则需要2个单引号`''`。

    >e.g. `...'{param1}`、`...'{param1}'`、`...'{param1}' {param2}` ：param1 都不是key

><details>
><summary>e.g. 6种可选的type</summary>
>
>>可以使用<https://devpal.co/icu-message-editor/>测试。
>
>1. number
>
>    [Number Skeletons](https://unicode-org.github.io/icu/userguide/format_parse/numbers/skeletons.html)（数字骨架）
>
>    格式化结果随语言地区变化。
>
>    ```js
>    new IntlMessageFormat(
>      `Almost {pctBlack, number, ::percent} of them are black.`,
>      '语言地区'
>    ).format({pctBlack: 1000})
>    // -> 'Almost 100,000% of them are black.'
>    ```
>
>    ```js
>    new IntlMessageFormat(
>      `The price of this bagel is {num, number, ::sign-always compact-short currency/GBP}`,
>      '语言地区'
>    ).format({num: 1000})
>    // -> 'The price of this bagel is +£1000'
>    ```
>2. date
>
>    使用预定义格式（`short`、`medium`、`long`、`full`）或自定义格式。
>
>    格式化结果随语言地区变化。
>
>    ```js
>    new IntlMessageFormat(
>      `Sale begins {start, date, medium}`,
>      '语言地区'
>    ).format({start: 1705024329653})
>    // -> 'Sale begins 2024年1月12日'
>    ```
>3. time
>
>    使用预定义格式（`short`、`medium`、`long`、`full`）或自定义格式。
>
>    格式化结果随语言地区变化。
>
>    ```js
>    new IntlMessageFormat(
>      `Coupon expires at {expire, time, short}`,
>      '语言地区'
>    ).format({expire: 1705024329653})
>    // -> 'Coupon expires at 09:52'
>    ```
>4. select
>
>    按字符串精确匹配，e.g. `male`、`female`、`yes`、`no`。各语言的分支逻辑相同。
>
>    分支输出可以是字面字符串，也可以嵌套其他占位符。
>
>    ```yaml
>    # messages_zh.yaml
>    friend_add_image: >
>        您好，您的朋友{friend}现在在线。
>        {gender, select,
>        female {她}
>        male {他}
>        other {他们}}
>        向系统添加了新映像。
>    ```
>
>    ```js
>    format('friend_add_image', { friend: 'Ann', gender: 'female' });
>    ```
>
>    ```js
>    new IntlMessageFormat(
>      `Hello. {gender, select,
>      male {He will respond shortly.}
>      female {She will respond shortly.}
>      other {They will respond shortly.}
>      }`,
>      '语言地区'
>    ).format({gender: 'male'})
>    // -> 'Hello. He will respond shortly.'
>    ```
>
>    ```js
>    // 嵌套参数
>    new IntlMessageFormat(
>      `嵌套信息。{isTaxed, select,
>      yes {An additional {tax, number, percent} tax will be collected.}
>      other {No taxes apply.}
>      }`,
>      '语言地区'
>    ).format({isTaxed: "yes", tax: 0.4})
>    // -> '嵌套信息。An additional 40% tax will be collected.'
>    ```
>5. plural
>
>    按 CLDR 的基数规则选。e.g. 同一个 1，英语选 one，中文选 other。其他常见正整数在英语里选 other，中文都选 other。
>
>    分支输出可以是字面字符串，也可以嵌套其他占位符。
>
>    先看 `=value` 是否精确命中，再按 CLDR 选 `zero`、`one`、`two`、`few`、`many`、`other`。`other` 必填。
>
>    在分支输出中，`#`表示原始数字值的占位符。
>
>    `offset`减去逻辑。
>
>    ```js
>    new IntlMessageFormat(
>      `{numPhotos, plural,
>          =0 {You have no photos.}
>          one {You have one photo.}
>          other {You have # photos.}
>        }`,
>      'en-US'
>    ).format({numPhotos: 1}) // 若是中文，则都会跑到other分支
>    // -> 'You have one photo.'
>    ```
>
>    ```text
>    { count, plural, offset:1
>      =0 {没有人点赞}
>      =1 {你点赞了}
>      one {你和另外 # 人点赞了}
>      other {你和另外 # 个人点赞了}
>    }
>    // 若count传入4：
>    // 1. 首先检查精确匹配（=4）。此时使用的是原始值。
>    // 2. 若没有精确匹配，则从原始值中减去 offset，使用减去后的值来查找 CLDR 类别（one, few, other）。
>    // - 在子消息中，# 代表的是减去后的值（无论是否精确匹配）。
>    // 则输出：你和另外 3 个人点赞了
>    ```
>6. selectordinal
>
>    按 CLDR 的序数规则选。英语整数末位 1、2、3 分别选 one、two、few，末两位 11、12、13 例外，选 other（21st、112th）。中文都选 other。[CLDR 各语言规则](https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html)
>
>    分支输出可以是字面字符串，也可以嵌套其他占位符。
>
>    同样先匹配 `=value`，再走 CLDR 分类。`other` 必填。
>
>    在分支输出中，`#`表示原始数字值的占位符。
>
>    ```js
>    new IntlMessageFormat(
>      `It's my cat's {year, selectordinal,
>        one {#st}
>        two {#nd}
>        few {#rd}
>        other {#th}
>      } birthday!`,
>      'en-US'
>    ).format({year: 1})  // 若是中文，则都会跑到other分支
>    // -> 'It's my cat's 1st birthday!'
>    ```
></details>

3. 库关系

    1. `@formatjs/icu-messageformat-parser` 把消息字符串解析成抽象语法树（AST），通常只有写库才直接用。
    2. `intl-messageformat` 用上面的解析器拿到 AST，再结合变量和格式化规则生成字符串。纯 JS、Node.js 直接用它。
    3. `@formatjs/intl` 封装 `intl-messageformat`，统一日期、时间、数字、相对时间等 API。Angular、Svelte、原生 JS 都能用。
    4. `react-intl` 再封装 `@formatjs/intl`，提供 React 组件 `<FormattedMessage />` 和 Hook `useIntl`，处理 Context 传递和重渲染。
    5. ~~`vue-intl`~~ 是 FormatJS 早期的 Vue 2 适配器，已废弃。Vue 项目常用 `vue-i18n`，它和 FormatJS 无关。

### vue-i18n
[vue-i18n@8（for Vue 2）](https://github.com/kazupon/vue-i18n)、[vue-i18n@latest（for Vue 3）](https://github.com/intlify/vue-i18n)

1. vue-i18n 默认有自己的 [语法规则](https://vue-i18n.intlify.dev/guide/essentials/syntax.html)，只支持部分 ICU Message 写法。

    1. plural

        管道符`|`

        ```js
        // key: "值1 | 值2 | 值3" // 2个值：singular | plural。或 3个值： zero | one | other
        $t('key', 0) // -> 值1
        $t('key', 1) // -> 值2
        $t('key', 5) // -> 值3
        ```
    1. 变量插入

        支持 `{key}`、`{0}`，还可用 `@:其他key` 引用词条。`@` 转义写 `{'@'}`。
    1. 不支持 ~~select~~、~~selectordinal~~
    1. 只有`{key}`写法，没有 ~~`{key,type,format}`~~ 写法
    1. `'`没有~~逃逸效果~~
    1. 需要转义的字符`@`、`|`、`{`（转义：`{'@'}`、`{'|'}`、`{'{'}`）
    1. 不支持 HTML/XHTML/XML 规范（当做普通字符）
1. vue-i18n@9.3+的`messageCompiler`（[Custom Message Format](https://vue-i18n.intlify.dev/guide/advanced/format)）、vue-i18n@8的`formatter`（[自定义格式](https://kazupon.github.io/vue-i18n/zh/guide/formatting.html#自定义格式)）可以配置自定义消息模式，设置为ICU Message语法

    >最好一开始就选好。改用 ICU MessageFormat 后，原来的管道符 `|`、`@:` 引用等可能失效，得一起改。

### `Intl`例子
1. `Intl.ListFormat`

    列表格式化，根据语言地区自动选择合适的连接词和格式。

    >别用 `.join(固定分隔符)`。中文用「和」，英语用「and」，还有的语言用逗号。

    ```js
    function formatList (list, options) {
        const formatter = new Intl.ListFormat('zh-CN'/* 语言地区 */, {
            style: 'long',  // 'long' | 'short' | 'narrow'
            type: 'conjunction',  // 'conjunction'（和） | 'disjunction'（或） | 'unit'
            ...options
        });
        return formatter.format(list);
    };

    formatList(['jpg', 'png'])   // -> jpg和png
    ```
2. `Intl.Collator`

    字符串比较，根据语言地区的排序规则进行比较。

    ```js
    const collator = new Intl.Collator('sv'/* 语言地区 */);

    ['z', 'ö'].sort(collator.compare)  // ['z', 'ö']
    ```
3. `Intl.DateTimeFormat`

    日期、时间格式化，根据语言地区自动选择合适的格式。

    ```js
    const dateFormatter = new Intl.DateTimeFormat('zh-CN', {
        dateStyle: 'medium',  // 'full' | 'long' | 'medium' | 'short'
        timeStyle: 'short',
        timeZone: 'Asia/Shanghai'
    });

    dateFormatter.format(new Date())  // '2024年1月12日 09:52'
    ```

4. `Intl.DisplayNames`

    统一显示语言、地区、脚本、日历、货币、日期时间字段的本地名称。

    ```js
    const displayNames = new Intl.DisplayNames('zh-CN', { type: 'region' });

    displayNames.of('US')  // '美国'
    displayNames.of('GB')  // '英国'
    ```

5. `Intl.DurationFormat`

    时长格式化。

    ```js
    const durationFormatter = new Intl.DurationFormat('zh-CN', {
        style: 'long'
    });

    durationFormatter.format({ hours: 2, minutes: 30 })  // '2小时30分钟'
    ```

6. `Intl.NumberFormat`

    数字格式化（货币符号、百分比、科学计数法、单位）。

    ```js
    const numberFormatter = new Intl.NumberFormat('zh-CN', {
        style: 'currency',
        currency: 'CNY',
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });

    numberFormatter.format(1000)  // '¥1,000.00'
    ```
7. `Intl.PluralRules`

    复数格式化，根据数字值返回对应的复数类别。

    ```js
    const pluralRules = new Intl.PluralRules('ru');  // 俄语

    pluralRules.select(1)   // 'one'
    pluralRules.select(2)   // 'few'
    pluralRules.select(5)   // 'many'
    ```
8. `Intl.RelativeTimeFormat`

    相对时间格式化，生成"2小时前"、"3天后"等相对时间表达。

    ```js
    const rtf = new Intl.RelativeTimeFormat('zh-CN', {
        numeric: 'auto',  // 'always' | 'auto'
        style: 'long'     // 'long' | 'short' | 'narrow'
    });

    rtf.format(-2, 'hour')  // '2小时前'
    rtf.format(3, 'day')    // '3天后'
    ```

9. `Intl.Segmenter`

    把文本切成字、词或句子。中日文不靠空格分词，尤其用得上。

    ```js
    const segmenter = new Intl.Segmenter('zh-CN', { granularity: 'word' });
    const segments = segmenter.segment('你好世界');

    Array.from(segments).map(s => s.segment)  // ['你好', '世界']
    ```

### 翻译内容中包含HTML标签
>1. 以下用字符串`replace` 简化表示 ICU MessageFormat；假设`$t`是翻译方法
>2. 直接用 `innerHTML` 插入未经处理的译文有 XSS 风险。
>3. 选方案先看译者能否看到整句、调整语序，再看有没有 XSS 风险，机翻或人译会不会误改占位符、标签。

e.g. 要给「点击上传」加标签，`将文件拖到此处，或<em>点击上传</em>`。

<details>

<summary>几种方式分析</summary>

1. 不依赖组件库方式：

    1. ⍻XSS风险高

        1. **（直接翻译）`$t('将文件拖到此处，或<em>点击上传</em>')`**

            整段当翻译 key，改个标签也要重翻。

            >机翻可能改坏标签和占位符。人工翻译要先约定好哪些符号不能改。
    1. × 用占位符代替标签，XSS 风险低些，翻译仍容易出错。

        1. `$t('将文件拖到此处，或{0}点击上传{1}').解决xss().replace('{0}', '<em>').replace('{1}', '</em>')`

            占位符作为HTML标签语义不明，不适用于从右至左书写的语言
        1. `$t('将文件拖到此处，或{0}').解决xss().replace('{0}', "<em>{{ $t('点击上传') }}</em>")`

            句子被分割，语序被破坏，翻得不自然。不适用于语序变化强烈的语言
        1. `$t('将文件拖到此处，或{0}点击上传').解决xss().split('{0}')[0]` + `<em>` +`$t('将文件拖到此处，或{0}点击上传').解决xss().split('{0}')[1]` + `</em>`

            码可读性差，占位符作为分隔符语义不明。不适用于语序变化强烈的语言
1. ⍻依赖组件库方式（无XSS风险，解耦翻译和结构，但写法复杂）：

    1. [react-i18next](https://github.com/i18next/react-i18next)的`<Trans>` 或 [react-intl](https://formatjs.github.io/docs/react-intl)的`<FormattedMessage>`
    2. [vue-i18n](https://github.com/intlify/vue-i18n)的`<i18n-t>`

</details>

><details>
><summary>e.g. 以Vue3的vue-i18n为例</summary>
>
>1. ⍻直接翻译包含HTML标签字符串，再innerHTML插入（可以使用[DOMPurify](https://github.com/cure53/DOMPurify)、[vue-dompurify-html](https://github.com/LeSuisse/vue-dompurify-html)降低XSS风险）：
>
>
>    ```vue
>    // 翻译内容
>    createI18n({
>      locale: 'zh',
>      messages: {
>        zh: {
>          message: {
>            welcomeHTML1: '你好，<em style="color: red;">{name1}</em>，我是 <em style="color: blue;">{name2}</em>。拉或<em>上传</em>', // × 原文中包含标签，不推荐。应该要分离内容和样式
>            welcomeHTML2: '你好，{name1}，我是 {name2}。拉或{upload}'  // ⍻ 变量`{key}`里应该只放动态数据（如：人名、数字、文件名），不要放句子结构的一部分
>          },
>        },
>      },
>    })
>
>    <p v-dompurify-html="$t('message.welcomeHTML1', { name1: 'Jack', name2: 'Geo' })"/>
>    <p v-dompurify-html="$t('message.welcomeHTML2', { name1: `<em style='color: red;'>Jack</em>`, name2: `<em style='color: blue;'>Geo</em>`, upload: '<em>上传</em>' })"/>
>    <!-- 输出：
>      <p>你好，<em style="color: red;">Jack</em>，我是 <em style="color: blue;">Geo</em>。拉或<em>上传</em></p>
>    -->
>
>    dompurify.sanitize(t('message.welcomeHTML1', { name1: 'Jack', name2: 'Geo' }))  // 输出字符串
>    dompurify.sanitize(t('message.welcomeHTML2', { name1: `<em style='color: red;'>Jack</em>`, name2: `<em style='color: blue;'>Geo</em>`, upload: '<em>上传</em>' }))  // 输出字符串
>    ```
>2. ⎷利用`<i18n-t>`组件
>
>    ```vue
>    // 翻译内容
>    createI18n({
>      locale: 'zh',
>      messages: {
>        zh: {
>          message: {
>            welcome: '你好，{name1}，我是 {name2}。拉或{upload}',
>            upload: '上传'
>          },
>        },
>      },
>    })
>
>    <i18n-t keypath="message.welcome" tag="p"><!-- 若是Vue2的vue-i18n，则仅修改这里为`<i18n path="message.welcome" tag="p">` -->
>      <template #name1>
>        <em style="color: red;">{{ data.yourName }}</em>
>      </template>
>      <template #name2>
>        <em style="color: blue;">{{ data.myName }}</em>
>      </template>
>      <template #upload>
>        <em>{{ $t('message.upload') }}</em>
>      </template>
>    </i18n-t>
>    <!-- 输出：
>      <p>你好，<em style="color: red;">{{ data.yourName }}</em>，我是 <em style="color: blue;">{{ data.myName }}</em>。拉或<em>{{ $t('message.upload') }}</em></p>
>    -->
>    ```
></details>

- 总结（按`vue-i18n`默认的消息模式举例）：

    1. × 把 HTML 写进译文，有 XSS 风险，改样式还得改译文。

        e.g. `你好，<em style="color: red;">{name1}</em>，我是 <em style="color: blue;">{name2}</em>。拉或<em>上传</em>`, `{ name1: 'Jack', name2: 'Geo' }`
    2. ⍻ 把「上传」塞进 `{upload}`，译者就没法调整整句语序。占位符只放人名、数字、文件名等数据。

        e.g. `你好，{name1}，我是 {name2}。拉或{upload}`, `{ name1: "<em style='color: red;'>Jack</em>", name2: "<em style='color: blue;'>Geo</em>", upload: '<em>上传</em>' }`
    3. ⎷ 用 `<i18n-t>` 等组件保留完整译文。多写一点组件代码，不能只输出字符串。

### 翻译输入输出case问题
同一句话换种语言，语序、语法、标点都可能变。下面这些写法容易把中文或英文的习惯写死。

1. "拼积木"式拼接

    不同语言的**语序和书写方向**不同。拆成几段翻，译者还会丢掉**上下文**。

    ```js
    // ❌ 错误示例
    const msg = $t('删除') + ' ' + itemName;    // 还有多余空格问题
    const msg2 = $t('共') + count + $t('条');   // 语序问题：阿拉伯语是"条共3"

    // ✅ 正确示例
    $t('删除{itemName}', { itemName: x })
    $t('共{count}条', { count: x })
    ```

    >交给译者一整句，方便按目标语言调整语序。
2. 肢解句子

    1. 为了插链接、加粗，把一句话拆成几段。

        除了语序问题，拼 HTML 还有 **XSS 风险**。

        ```js
        // ❌ 错误示例
        $t('点击{action}查看详情', { action: '<a href="...">这里</a>' })  // XSS风险，语序破坏

        // ⚠️ 示例（使用ICU的HTML标签功能）
        $t('点击<action>这里</action>查看详情', { action: (chunks) => `<a href="...">${chunks}</a>` })   // 语序ok，但依然有XSS风险

        // ✅ 正确示例（使用vue-i18n的<i18n-t>组件）
        // 翻译：'点击{action}查看详情'
        // <i18n-t keypath="message.clickToView" tag="span">
        //   <template #action>
        //     <a href="...">{{$t('这里')}}</a> /* ⚠️ 这里嵌套翻译了，也有问题 */
        //   </template>
        // </i18n-t>
        ```

        >能不插就不插。需要保留标签时，看 [翻译内容中包含HTML标签](#翻译内容中包含html标签)。

    2. 占位符不仅是动态数据，还错误地包含句子结构的一部分。

        ```js
        // ❌ 错误示例（连词不是“动态数据”，而是“句子结构”的一部分）
        $t(`{conjunction, select, when {当} and {且}}我来了`, { conjunction: 'when或and' })

        // ✅ 正确示例（若变量是句子结构的一部分，则只能包含完整句子）
        $t(`{conjunction, select,
          when {当我来了}
          and  {且我来了}
        }`, { conjunction: 'when或and' })
        // ✅ 正确示例（再包含动态数据）
        $t(`{conjunction, select,
          when {当{name}来了}
          and  {且{name}来了}
        }`, { conjunction: 'when或and', name: '雷锋' })
        ```

        >变量决定句式时，让译者**能改整句**。
3. 嵌套翻译（在占位符中又包含翻译）

    1. **变格**。德语、俄语、波兰语、芬兰语等语言里，同一个名词作主语、宾语或用属格时，形式可能不同。

        ```js
        // ❌ 错误示例（俄语）
        $t('删除{fileName}', { fileName: $t('文件') })
        // 问题：俄语中"文件"作为宾语需要变格，但嵌套翻译无法处理

        // ✅ 正确示例
        $t('删除文件{fileName}', { fileName: 'document.pdf' })
        // 翻译人员可以在完整句子中正确处理变格
        ```

    2. **性别/阴阳性问题**：在法语中，"删除"(supprimé / supprimée) 这个词的拼写需要根据宾语的词性变化。

        ```js
        // ❌ 错误示例（法语）
        $t('{action}成功', { action: $t('删除') })
        // 问题：法语中"删除"需要根据宾语性别变化，但嵌套无法传递上下文

        // ✅ 正确示例
        $t('删除{fileName}成功', { fileName: 'document.pdf' })
        // 翻译人员可以在完整句子中正确处理性别变化
        ```

    >只要有一种语言需要变格、配合性别或调整语序，就别嵌套 `$t()`。翻译整句，性别等分支交给 ICU 的 `select`。
4. 硬编码标点符号

    1. 冒号写死，英文界面可能出现全角冒号，中文出现半角冒号。
    2. 语序：某些语言（如法语）在冒号前需要加空格。
    3. 特殊标点：西班牙语的疑问句前面有一个倒问号`¿`。

    ```js
    // ❌ 错误示例
    $t('名称') + ':' + value
    $t('确认删除') + '?'

    // ✅ 正确示例
    $t('名称：{value}', { value })
    $t('确认删除？')
    ```

    <details>
    <summary>e.g. 列表连接的多语言实现</summary>

    ```js
    function formatList (list, options) {	// formatList(['jpg', 'png'])   // -> jpg和png（取决于浏览器实现）
        const formatter = new Intl.ListFormat('zh-CN'/* 语言地区 */, { style: 'long', type: 'conjunction', ...options });
        return formatter.format(list);
    };

    $t('仅支持上传{typeList}类型文件', { typeList: formatList(typeList) })
    ```
    </details>

    >标点交给译者随整句调整。列表连接可用 `Intl.ListFormat`。
5. 手动 Replace 占位符

    `String.prototype.replace` 只换字符串。要嵌套占位符、格式化数字和日期、处理复数，用 ICU。
6. 占位符key的命名未语义化

    ```js
    // ✅ 正确示例
    $t('你好，{cityName}', { cityName: '厦门' })
    $t('共{totalCount}条记录，已选择{selectedCount}条', { totalCount: 10, selectedCount: 3 })

    // 👎🏻 错误示例
    $t('你好，{0}', ['厦门'])                    // 数字索引不语义化
    $t('你好，{item}', { item: '厦门' })         // 通用名称不明确
    $t('共{count1}条记录，已选择{count2}条', { count1: 10, count2: 3 })  // 命名不清晰
    ```

    >key 取有含义的名字，译者才知道要填什么。
7. 忽略ICU的格式化能力

    1. 数字、日期、时间用 ICU 的 `number`、`date`、`time`，按语言和地区格式化。
    2. 逻辑里写复数

        1. 中文只有 other，英语有 one、other，俄语和波兰语还分 few、many，小数另算，阿拉伯语有六类。类别名不能当固定数值区间。
        2. 用 `{count, plural, ...}`，免得每种语言各写一套 if/else。

- 翻译前检查

    1. 交给译者的是不是完整的一句（Translation Unit）？
    2. 占位符有没有取名，里面放的是不是人名、数字、文件名等动态数据？e.g. `{name}` 比 `{0}` 清楚。
    3. 遇到 `when`、`if`、`and`、`or` 等会改变句式的变量，有没有用 `select`，让每个分支都能独立翻译？
    4. 占位符里有没有又套一层 `$t`？
    5. 数量、序数、日期等有没有交给 `plural`、`selectordinal`、`number`、`date`、`time`？
    6. 标签能不能交给 `<i18n-t>` 或 ICU 的富文本功能，避免拼 HTML？
