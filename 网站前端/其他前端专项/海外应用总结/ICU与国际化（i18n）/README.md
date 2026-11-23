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

    e.g. 2024 年 1 月 12 日，美国常写成 1/12/2024，英国常写成 12/01/2024。数字缩写（万、K、M）、复数规则也在这里。
3. **ICU** 读取 Unicode 字符，查 CLDR 数据，按规则算出结果。

    >Chrome（V8）、Safari（JavaScriptCore）和 Node.js 等环境通常已内置 ICU。支持哪些语言和格式，还得看构建时带了哪些数据。
4. **`Intl`** 是 JS 调用这些功能的接口。

    >ECMA-402 规定 `Intl` 的接口和行为，ICU 是常见实现。各环境的版本、语言数据可能不同。
- `intl-messageformat` 再封装 `Intl`，实现 ICU MessageFormat。

### [intl-messageformat](https://formatjs.github.io/docs/intl-messageformat)
`intl-messageformat` 解析 [ICU MessageFormat](https://unicode-org.github.io/icu/userguide/format_parse/messages/) 字符串，把**数量、性别、状态**等变量填进符合当地语法的句子。

>代码给数据，译文决定怎么说。

下面用 `intl-messageformat`。装好同名包，先在模块里引入一次。

```js
import { IntlMessageFormat } from 'intl-messageformat';
```

1. 占位符语法

    1. `{key, type, format}`。只替换内容时写 `{key}` 就行。

        1. `key` 对应传给 `.format()` 的属性名，`{0}` 也可以对应数组下标。
        2. `type` 决定怎么处理值。`number`、`date`、`time` 格式化数字、日期、时间。`select` 按字符串精确匹配，`plural`、`selectordinal` 分别按基数、序数选分支。
        3. `format` 可指定数字、日期等的格式。选分支时，这个位置写各个分支，记得留 `other` 兜底。
    2. [富文本标签](https://formatjs.github.io/docs/intl-messageformat#formatvalues-method)默认由 `.format()` 里的同名函数处理。

        标签不能带属性，写成 `<em class="red">` 会报错。`<br/>` 按普通字符串处理。成对的 `<em>…</em>` 没提供 `em` 函数也会报错。

        ```js
        new IntlMessageFormat('我是 <em>{name}</em>', 'zh-CN')
          .format({ name: '小明', em: chunks => '「' + chunks.join('') + '」' });
        // -> '我是 「小明」'
        ```

    >`{key}` 里放人名、数字、文件名等动态数据。固定名词也是句子的一部分，拆出去可能破坏语序。
    >
    >怎么判断该不该拆？先问这个词要不要翻译，再问换个值后，句子其他地方要不要跟着改。任一答案是「要」，就留在译文里。e.g. 要变格的名词、随宾语变化的法语动词。
2. 单引号怎么转义？

    ASCII 单引号紧挨着 `{` 等语法字符时，可以把它括起来按字面输出。连续写两个单引号 `''` 输出一个。英语 `It's` 中的单引号后面是字母，会原样保留。

    ```js
    new IntlMessageFormat("'{name}' = {name}, ''", 'en-US').format({ name: 'Ann' });
    // -> "{name} = Ann, '"
    ```

><details>
><summary>e.g. 6种可选的type</summary>
>
>>可以使用<https://devpal.co/icu-message-editor/>测试。
>
>1. number
>
>    [Number Skeletons](https://unicode-org.github.io/icu/userguide/format_parse/numbers/skeletons.html)（数字骨架）
>
>    下面用 `en-US`。百分比传比例，`0.75` 显示为 `75%`。紧凑格式还会把千、万等数量级缩写出来。
>
>    ```js
>    new IntlMessageFormat(
>      `Almost {pctBlack, number, ::percent} of them are black.`,
>      'en-US'
>    ).format({ pctBlack: 0.75 });
>    // -> 'Almost 75% of them are black.'
>    ```
>
>    ```js
>    new IntlMessageFormat(
>      `The price of this bagel is {num, number, ::sign-always compact-short currency/GBP}`,
>      'en-US'
>    ).format({ num: 1000 });
>    // -> 'The price of this bagel is +£1K'
>    ```
>2. date
>
>    可用预定义格式（`short`、`medium`、`long`、`full`），也可以给自定义格式起个名字。下面把 `shanghai` 写进第三个参数。
>
>    ```js
>    new IntlMessageFormat('开售日期为 {start, date, shanghai}', 'zh-CN', {
>      date: { shanghai: {
>        year: 'numeric', month: 'long', day: 'numeric', timeZone: 'Asia/Shanghai'
>      } }
>    }).format({ start: 1705024329653 });
>    // -> '开售日期为 2024年1月12日'
>    ```
>3. time
>
>    `zh-CN` 决定怎么写日期和时间，不能用来指定时区。同一毫秒时间戳在 UTC 是 01:52，在上海是 09:52。见[多时区](../多时区/README.md)。
>
>    ```js
>    new IntlMessageFormat('优惠券 {expire, time, shanghai} 到期', 'zh-CN', {
>      time: { shanghai: {
>        hour: '2-digit', minute: '2-digit', hourCycle: 'h23', timeZone: 'Asia/Shanghai'
>      } }
>    }).format({ expire: 1705024329653 });
>    // -> '优惠券 09:52 到期'
>    ```
>4. select
>
>    按传入的字符串精确匹配，e.g. `male`、`female`、`yes`、`no`。
>
>    分支输出可以是字面字符串，也可以嵌套其他占位符。
>
>    >e.g. 后台传 `male`，匹配 `male`。传来其他未列出的值时走 `other`。各语言可以按需要写不同的分支。
>
>    ```js
>    new IntlMessageFormat(
>      `Hello. {gender, select,
>      male {He will respond shortly.}
>      female {She will respond shortly.}
>      other {They will respond shortly.}
>      }`,
>      'en-US'
>    ).format({ gender: 'male' })
>    // -> 'Hello. He will respond shortly.'
>    ```
>
>    ```js
>    // 嵌套参数
>    new IntlMessageFormat(
>      `{isTaxed, select,
>      yes {An additional {tax, number, percent} tax will be collected.}
>      other {No taxes apply.}
>      }`,
>      'en-US'
>    ).format({ isTaxed: 'yes', tax: 0.4 })
>    // -> 'An additional 40% tax will be collected.'
>    ```
>5. plural
>
>    按 CLDR 的基数规则选。e.g. 同一个 1，英语选 one，中文选 other。其他常见正整数在英语里选 other，中文都选 other。
>
>    分支输出可以是字面字符串，也可以嵌套其他占位符。
>
>    先拿原值匹配 `=value`。没命中，才用「原值减 `offset`」按语言选 `zero`、`one`、`two`、`few`、`many`、`other`，缺少对应分支就走必填的 `other`。
>
>    `#` 显示减过 `offset` 的数值，即使命中了精确分支也一样。没写 `offset` 时按 0 算。
>
>    ```js
>    new IntlMessageFormat(
>      `{numPhotos, plural,
>          =0 {You have no photos.}
>          one {You have one photo.}
>          other {You have # photos.}
>        }`,
>      'en-US'
>    ).format({ numPhotos: 1 }); // 换成 zh-CN，1 走 other，0 仍会命中 =0
>    // -> 'You have one photo.'
>    ```
>
>    ```js
>    const likes = new IntlMessageFormat(
>      `{count, plural, offset:1
>        =0 {No likes.}
>        =1 {You liked this.}
>        one {You and # other person liked this.}
>        other {You and # other people liked this.}
>      }`, 'en-US'
>    );
>    likes.format({ count: 1 }); // 'You liked this.'
>    likes.format({ count: 2 }); // 'You and 1 other person liked this.'
>    likes.format({ count: 4 }); // 'You and 3 other people liked this.'
>    ```
>
>    >这里假设有赞时包括你自己。传 2，既没命中 `=0` 也没命中 `=1`，减掉你自己还剩 1 人，所以英语走 `one`。
>6. selectordinal
>
>    按 CLDR 的序数规则选。英语整数末位 1、2、3 分别选 one、two、few，末两位 11、12、13 例外，选 other（21st、112th）。中文都选 other。[CLDR 各语言规则](https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html)
>
>    分支输出可以是字面字符串，也可以嵌套其他占位符。
>
>    同样先匹配 `=value`，再走 CLDR 分类。`other` 必填。
>
>    下面没设 `offset`，`#` 就显示传入的数字。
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
>    ).format({ year: 1 }); // 英文用 1st、2nd。换成中文还要把译文换成「第 1」等写法。
>    // -> 'It's my cat's 1st birthday!'
>    ```
></details>

3. 库关系

    1. `@formatjs/icu-messageformat-parser` 把消息字符串解析成抽象语法树（AST），通常只有写库才直接用。
    2. `intl-messageformat` 用上面的解析器拿到 AST，再结合变量和格式化规则生成字符串。纯 JS、Node.js 直接用它。
    3. `@formatjs/intl` 封装 `intl-messageformat`，统一日期、时间、数字、相对时间等 API。Angular、Svelte、原生 JS 都能用。
    4. `react-intl` 再封装 `@formatjs/intl`，提供 React 组件 `<FormattedMessage />` 和 Hook `useIntl`，处理 Context 传递和重渲染。
    5. ~~`vue-intl`~~ 是 FormatJS 早期的 Vue 2 适配器，已废弃。Vue 项目常用 `vue-i18n`，它有自己的消息语法。

### vue-i18n
[vue-i18n@8（for Vue 2）](https://github.com/kazupon/vue-i18n)、[vue-i18n@latest（for Vue 3）](https://github.com/intlify/vue-i18n)

1. vue-i18n 默认有自己的[消息语法](https://vue-i18n.intlify.dev/guide/essentials/syntax.html)。下面按 Vue 3 和 vue-i18n 11 的组合式 API 举例。

    1. 复数用管道符 `|`。默认选择规则下，两段常写单数和其他，三段常写 0、1、其他。项目可以自定义规则，别把它和 ICU 的 CLDR 分类混在一起。

        ```js
        // 组件 setup 中，t 来自 useI18n()。词条 key 的值为 "值1 | 值2 | 值3"
        t('key', 0) // -> 值1
        t('key', 1) // -> 值2
        t('key', 5) // -> 值3
        ```

        >在模板里可以写 `$t('key', 5)`。Vue 2 的 vue-i18n 8 项目选复数常用 `$tc('key', 5)`。
    2. 变量插值支持 `{key}`、`{0}`。用 `@:其他key` 引用词条，字面量可写 `{'@'}`、`{'|'}`、`{'{'}`。
    3. 默认语法不能直接套用 ICU 的 `select`、`selectordinal`、`{key, number, percent}` 及单引号转义规则。要插入组件，见[翻译内容中包含HTML标签](#翻译内容中包含html标签)。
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

    dateFormatter.format(1705024329653)  // '2024年1月12日 09:52'
    ```

4. `Intl.DisplayNames`

    统一显示语言、地区、脚本、日历、货币、日期时间字段的本地名称。

    ```js
    const displayNames = new Intl.DisplayNames('zh-CN', { type: 'region' });

    displayNames.of('US')  // '美国'
    displayNames.of('GB')  // '英国'
    ```

5. `Intl.DurationFormat`

    时长格式化。新接口在旧环境可能不存在，使用前可查 `typeof Intl.DurationFormat === 'function'`。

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

            `{0}` 和 `{1}` 看不出开闭关系。译者调整语序时，容易漏掉一边或把两边调反。
        1. `$t('将文件拖到此处，或{0}').解决xss().replace('{0}', "<em>{{ $t('点击上传') }}</em>")`

            句子被分割，语序被破坏，翻得不自然。不适用于语序变化强烈的语言
        1. `$t('将文件拖到此处，或{0}点击上传').解决xss().split('{0}')[0]` + `<em>` +`$t('将文件拖到此处，或{0}点击上传').解决xss().split('{0}')[1]` + `</em>`

            代码可读性差，译者也看不出分隔符用来干什么。
1. 用组件插值，译文决定位置，代码决定渲染什么。普通文本由框架转义，链接地址、富文本等仍要单独校验。

    1. [react-i18next](https://github.com/i18next/react-i18next)的`<Trans>` 或 [react-intl](https://formatjs.github.io/docs/react-intl)的`<FormattedMessage>`
    2. [vue-i18n](https://github.com/intlify/vue-i18n)的`<i18n-t>`

</details>

><details>
><summary>e.g. 以 Vue 3 的 vue-i18n 为例</summary>
>
>1. 译文包含 HTML，再用 `innerHTML` 插入，样式、结构也跟着进了语言包。老项目需要保留这种写法时，在插值后清洗最终 HTML，限制允许的标签和属性。可用 [DOMPurify](https://github.com/cure53/DOMPurify)、[vue-dompurify-html](https://github.com/LeSuisse/vue-dompurify-html)。
>
>    ```js
>    // 译文为「将文件拖到此处，或<em>点击上传</em>」
>    const safeHTML = DOMPurify.sanitize(t('uploadHintHTML'), {
>      ALLOWED_TAGS: ['em'], ALLOWED_ATTR: [],
>      ALLOW_DATA_ATTR: false, ALLOW_ARIA_ATTR: false
>    });
>    ```
>2. 用 `<i18n-t>` 插入组件。e.g. 「点击上传」本身是个能独立操作的按钮。把按钮放在哪儿交给译者，点击后做什么交给代码。
>
>    ```js
>    // main.js，应用已创建为 app，挂载前注册
>    import { createI18n } from 'vue-i18n';
>
>    const i18n = createI18n({
>      legacy: false,
>      locale: 'zh',
>      messages: {
>        zh: { hint: '将文件拖到此处，或{action}。', uploadButton: '点击上传' },
>        en: { hint: '{action} or drop a file here.', uploadButton: 'Choose a file' }
>      }
>    });
>    app.use(i18n);
>    ```
>
>    ```vue
>    <template>
>      <i18n-t keypath="hint" scope="global" tag="p">
>        <template #action>
>          <button type="button" @click="$emit('choose')">{{ $t('uploadButton') }}</button>
>        </template>
>      </i18n-t>
>    </template>
>    ```
>
>    父组件监听 `choose` 打开文件选择器。切到英文，按钮从句末移到句首，事件还在。
></details>

- 总结

    1. 只改整句话的颜色、字号，样式加在外层即可，译文里不用写 HTML。
    2. 要加独立控件，给插槽起清楚的名字，让译者能移动它。给译者看按钮文案和页面上下文，两个词条一起校对。
    3. 若只给句中的某个词加粗，拆成两个词条可能丢掉变格、语气等信息。能用富文本消息时，让译者保留整句，代码把成对标签映射到组件。

### 翻译输入输出case问题
同一句话换种语言，语序、语法、标点都可能变。下面这些写法容易把中文或英文的习惯写死。`$t` 代表项目里的翻译方法，标有 ICU 的例子用上面的 `IntlMessageFormat`。

1. "拼积木"式拼接

    不同语言的**语序和书写方向**不同。拆成几段翻，译者还会丢掉**上下文**。

    ```js
    // ❌ 错误示例
    const msg = $t('删除') + ' ' + itemName;    // 还有多余空格问题
    const msg2 = $t('共') + count + $t('条');   // 数量、语序和量词都写死了

    // ✅ 正确示例
    $t('删除{itemName}', { itemName })
    $t('共{count}条', { count })
    ```

    >交给译者一整句，方便按目标语言调整语序。
2. 肢解句子

    1. 为了插链接、加粗，把一句话拆成几段。

        除了语序问题，拼 HTML 还有 **XSS 风险**。

        ```js
        // ❌ 把链接和中文都写死在参数里
        $t('点击{action}查看详情', { action: '<a href="...">这里</a>' })
        ```

        如果整段都是链接，直接用 `<a>` 包住「查看详情」这条译文即可。句子里还有别的内容，见[翻译内容中包含HTML标签](#翻译内容中包含html标签)。

    2. 一个变量决定了整句话的语气，却只翻译了其中一个词。

        ```js
        // ❌ 把「已」或「未」单独翻译
        $t('{status}付款', { status: $t('已') })
        ```

        ```js
        // ✅ ICU，整句交给译者
        const statusText = new IntlMessageFormat(
          `{status, select,
            paid {订单 {id} 已付款}
            pending {请为订单 {id} 付款}
            other {请查看订单 {id} 的付款状态}
          }`, 'zh-CN'
        );
        statusText.format({ status: 'pending', id: 'A101' }); // '请为订单 A101 付款'
        ```

        >变量决定句式时，让译者**能改整句**。
3. 嵌套翻译（在占位符中又包含翻译）

    1. **变格**。德语、俄语、波兰语、芬兰语等语言里，同一个名词作主语、宾语或用属格时，形式可能不同。

        e.g. 俄语的「文件夹」单独写是 `папка`，用在「删除文件夹」里是 `Удалить папку`。把两个词条拼起来，第二个词的词尾就错了。

        ```js
        // ❌ 让译者单独翻「文件夹」
        $t('删除{item}', { item: $t('文件夹') })
        // ✅ 词条里保留名词，把用户起的名字传进去
        $t('删除文件夹 {folderName}', { folderName: 'photos' })
        ```

    2. **性和数的配合**。法语 `Le fichier a été supprimé.`（文件已删除）和 `La photo a été supprimée.`（照片已删除），末尾多了一个 `e`。这里的过去分词随主语变化。

        ```js
        // ❌ 把「已删除」固定成一个词条
        $t('{item}{status}', { item: $t('照片'), status: $t('已删除') })
        // ✅ 文件和照片分开翻
        $t('文件已删除')
        $t('照片已删除')
        ```

    >如果内层词条换个位置就得变形，让译者翻整句。需要根据数据选句式，也可用 ICU 的 `select`。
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
    function formatTypeList(list, locale) {
      return new Intl.ListFormat(locale, { style: 'long', type: 'conjunction' }).format(list);
    }

    const types = ['jpg', 'png'];
    formatTypeList(types, 'zh-CN'); // 'jpg和png'
    formatTypeList(types, 'en-US'); // 'jpg and png'
    formatTypeList(types, 'fr-FR'); // 'jpg et png'

    // locale 跟着当前界面的语言切换
    $t('仅支持上传{typeList}类型文件', { typeList: formatTypeList(types, locale) });
    ```
    </details>

    >标点交给译者随整句调整。列表连接可用 `Intl.ListFormat`。
5. 手动 Replace 占位符

    `String.prototype.replace` 传字符串做匹配时只替换第一次。换成 `replaceAll` 也解决不了复数、嵌套和数字格式问题。
6. 占位符看不出含义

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
    3. 变量会改变句式吗？用 `select` 时，每个分支能不能独立翻译？有没有 `other` 兜底？
    4. 占位符里有没有又套一层 `$t`？
    5. 数量、序数、日期等有没有交给 `plural`、`selectordinal`、`number`、`date`、`time`？
    6. 标签能不能交给 `<i18n-t>` 或 ICU 的富文本功能，避免拼 HTML？
