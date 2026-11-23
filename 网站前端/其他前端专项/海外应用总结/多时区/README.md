# 多时区

## 目录
1. [多时区的一些问题解决方案](#多时区的一些问题解决方案)

---

### 多时区的一些问题解决方案
><details>
><summary>时区（Time Zone） !== 偏移量（Offset）</summary>
>
>1. 时区包含一个地区的历史时间规则和夏令时信息。用 [`IANA时区标识符，如"America/New_York"`](https://www.iana.org/time-zones) 表示。
>2. 偏移量只说某一刻当地比 UTC 早或晚多少，e.g. `'+0800'`、`'GMT-0800'`。
>
>同一个时区，夏天和冬天的偏移量可能不同。只知道偏移量，也推不出时区。
></details>

>[一文读懂全球化系统中的日期时间处理问题](https://mp.weixin.qq.com/s/0FM16km2qLUAaMyu4yf_6A)

1. 各地要看到**同一时刻**，怎么存？

    1. 存时间戳。换时区不改变它代表的时刻。
    2. 方案二：包含偏移量的时间字符串（e.g. `"2019-06-10T14:48:05.123+09:00"`、`"2019-06-10T14:48:05.123Z"`、`'Mon, 25 Dec 1995 13:30:00 GMT+0800'`、`'2008-01-02 01:00:00 +0530'`）
    - 同一个时间戳，用 `new Date(传参)` 后按本地时间显示，看到的钟点可能不同。
2. 各地都要显示**同一个钟点**，e.g. 选了 1 点，换个地区打开也要显示 1 点。

    1. 存不带时区、偏移量的字符串，e.g. `2012-11-04T01:00:00`。双方约好按固定时区或偏移量（如服务端时区、UTC+0）理解，显示时不换算。
    2. 接口只能传时间戳，客户端就按约定偏移后存，取出时反向偏移。JS 和请求参数都能改，服务端不能盲信客户端算出的值。

        e.g. 客户端在 UTC+8，2024-05-28 零点的时间戳是 `x`。要存成 UTC+0 的同日零点，传 `y = x + 8*1000*60*60`。直接 `new Date(y)` 在 UTC+8 显示早上 8 点。要显示零点，先 `new Date(y - 8*1000*60*60)`，再按约定标注 UTC 字段。

    - 这里的 1 点按双方约定的时区或偏移量解释，别跟着客户端系统时区走。

    ><details>
    ><summary>e.g. Vue中使用Element UI日期选择器处理时区</summary>
    >
    >0. 前、后端以某个确定时区或偏移量为准
    >1. 包一层 `<el-date-picker>`，参数照传。输入时把后端的值换成选择器显示的时间，输出时反向换回，前后端的值保持一致。
    >
    >    注意：以下示例基于Vue 2和Element UI。Vue 3和Element Plus的API略有不同，但思路一致。
    >
    >    1. <details>
    >
    >        <summary>实现</summary>
    >
    >        ```vue
    >        <template>
    >          <!-- 使用v-bind="$attrs"和v-on="$listeners"传递所有参数。ref传递给父级引用的ref -->
    >          <DatePicker
    >            ref="innerComponent"
    >            v-bind="$attrs"
    >            :value="originalValue"
    >            :defaultValue="originalDefaultValue"
    >            :popper-class="originalPopperClass"
    >            @input="
    >              originalValue = arguments[0];
    >              $emit('input', filterValueOutput(arguments[0], $attrs));
    >            "
    >            @change="$emit('change', filterValueOutput(arguments[0], $attrs))"
    >            v-on="otherListeners"
    >          >
    >            <!-- 传递插槽 -->
    >            <template v-for="(slotFunc, name) in $scopedSlots" #[name]="slotProps">
    >              <slot :name="name" v-bind="slotProps" />
    >            </template>
    >          </DatePicker>
    >        </template>
    >
    >        <script>
    >        import { DatePicker } from 'element-ui';
    >        import { valueEquals } from './utils';  // 来自：https://github.com/ElemeFE/element/blob/master/packages/date-picker/src/picker.vue#L308-L340
    >
    >        export default {
    >          components: { DatePicker },
    >          inheritAttrs: false, // 禁止将根元素的属性自动应用到根元素上
    >          props: {
    >            // 传入传出值（DatePicker的原生参数）
    >            value: {},
    >
    >            // 相同兼容处理的默认值（DatePicker的原生参数）
    >            defaultValue: {},
    >
    >            // 为了解决today问题，目前只能把today样式初始化掉，因此用了该插件不会有today的样式
    >            popperClass: {
    >              type: String,
    >              default: "",
    >            },
    >
    >            // 当DatePicker输出时，经过这个函数后输出
    >            filterValueOutput: {
    >              type: Function,
    >              // 输出, 组件入参
    >              default(val, attrs) {
    >                return val;        // todo：正向偏移逻辑
    >              },
    >            },
    >            // 参数输入给本组件时，经过这个函数后输入DatePicker
    >            filterValueInput: {
    >              type: Function,
    >              // 输入, 组件入参
    >              default(val, attrs) {
    >                return val;        // todo：逆向偏移逻辑
    >              },
    >            },
    >          },
    >          data() {
    >            return {
    >              parentRefName: undefined,
    >              parentRefPath: undefined,
    >              originalValue: this.filterValueInput(this.value, this.$attrs),
    >            };
    >          },
    >          computed: {
    >            otherListeners() {
    >              const { input, change, ...others } = this.$listeners;
    >              return others;
    >            },
    >            originalDefaultValue() {
    >              return this.filterValueInput(this.defaultValue, this.$attrs);
    >            },
    >            originalPopperClass() {
    >              return `${this.popperClass} ilk-date-picker-popper-class`;
    >            },
    >          },
    >          watch: {
    >            value: {
    >              handler(val, oldVal) {
    >                if (!valueEquals(val, oldVal)) {
    >                  this.originalValue = this.filterValueInput(val, this.$attrs);
    >                }
    >              },
    >            },
    >          },
    >          mounted() {
    >            // 将内部组件的引用暴露给外部
    >            const refSlot = findThisFromParentRefs(this.$parent.$refs, this)
    >            if (!refSlot) return
    >            this.parentRefName = refSlot.refName
    >            this.parentRefPath = refSlot.refArrayIndex
    >            changeParentRef(
    >              this.$parent.$refs,
    >              refSlot.refName,
    >              refSlot.refArrayIndex,
    >              this.$refs.innerComponent
    >            )
    >          },
    >          beforeDestroy() {
    >            // 清除引用以防内存泄漏
    >            if (!this.parentRefName) return
    >            clearParentRef(
    >              this.$parent.$refs,
    >              this.parentRefName,
    >              this.parentRefPath,
    >              this.$refs.innerComponent
    >            )
    >          }
    >        };
    >
    >        /**
    >         * 在父组件的 $refs 中查找当前实例（$refs的属性值指向：单个组件 或 v-for产生的一维实例数组）
    >         * @returns {{ refName: string, refArrayIndex: number|null }} refArrayIndex 为 null 表示 refs[refName] 整项即 self；为 number 表示一维数组下标
    >         */
    >        function findThisFromParentRefs(parentRefs, self) {
    >          for (const refName of Object.keys(parentRefs)) {
    >            const vm = parentRefs[refName]
    >            if (vm === self) return { refName, refArrayIndex: null }
    >            if (Array.isArray(vm)) {
    >              const refArrayIndex = vm.indexOf(self)
    >              if (refArrayIndex !== -1) return { refName, refArrayIndex }
    >            }
    >          }
    >          return null
    >        }
    >
    >        // 将父级组件的 $refs 中指定位置替换为内层组件实例
    >        function changeParentRef(refs, refName, refArrayIndex, selfRef) {
    >          if (refArrayIndex === null) {
    >            refs[refName] = selfRef
    >          } else {
    >            refs[refName][refArrayIndex] = selfRef
    >          }
    >        }
    >
    >        // 销毁前清理引用
    >        function clearParentRef(refs, refName, refArrayIndex, selfRef) {
    >          if (refArrayIndex === null) {
    >            if (refs[refName] === selfRef) {
    >              refs[refName] = undefined
    >            }
    >          } else {
    >            const arr = refs[refName]
    >            if (Array.isArray(arr) && arr[refArrayIndex] === selfRef) {
    >              arr[refArrayIndex] = undefined
    >            }
    >          }
    >        }
    >        </script>
    >
    >        <style lang="less">
    >        // 去除.today样式
    >        .ilk-date-picker-popper-class {
    >          .el-date-table td.today span {color: inherit;font-weight: inherit}
    >          .el-date-table td.today.end-date span, .el-date-table td.today.start-date span {color: inherit}
    >          .el-date-table td.selected span {color: #fff}
    >
    >          .el-month-table td.today .cell {color: inherit;font-weight: inherit}
    >          .el-month-table td.today.end-date .cell, .el-month-table td.today.start-date .cell {color: inherit}
    >          .el-year-table td.today .cell {color: inherit;font-weight: inherit}
    >
    >          .el-date-table td.current:not(.disabled) span {color: #fff;}
    >          .el-year-table td.current:not(.disabled) .cell, .el-month-table td.current:not(.disabled) .cell {color: #409EFF;}
    >          .el-year-table td.disabled .cell, .el-month-table td.disabled .cell {color: #c0c4cc;}
    >        }
    >        // 隐藏「此刻」
    >        .ilk-date-picker-popper-class {
    >          &.el-date-picker .el-picker-panel__link-btn:first-child {
    >            display: none;
    >          }
    >        }
    >        </style>
    >        ```
    >        </details>
    >    2. 注意
    >
    >        1. `picker-options` 和前端初值都要做同样的偏移，不能直接用本地 `Date`。
    >        2. 示例去掉了 `.today` 样式，隐藏「此刻」按钮。
    >        3. 没经过选择器的后端值，显示前也要偏移。
    >
    >            ```js
    >            import moment from 'moment-timezone';
    >
    >            // 支持 时间戳、不包含偏移量的时间字符串（'YYYY-MM-DDTHH:mm:ss.SSS'）、包含偏移量的时间字符串（'YYYY-MM-DDTHH:mm:ss.SSSZ'）
    >            function format(date, type = 'YYYY-MM-DD HH:mm:ss', config = { name: '', utcOffset: '' }) {    // config:{ name: 'America/New_York', utcOffset: 'UTC-04:00' }
    >              const { name, utcOffset } = config;
    >              // 时间戳0也有意义。若用!date判断，就变成当前时间了。
    >              if (date == null || date === '') date = Date.now();
    >              if (name) return moment.tz(date, name).format(type);
    >              if (utcOffset) {
    >                if (typeof date === 'string' && !/(?:[+-]\d{2}:?\d{2}|Z)$/i.test(date)) {
    >                  // 没带偏移量，传入几点就是目标偏移量下的几点
    >                  return moment.utc(date).utcOffset(utcOffset, true).format(type);
    >                }
    >                return moment(date).utcOffset(utcOffset).format(type);
    >              }
    >              return moment(date).format(type);
    >            }
    >
    >            console.assert(format(0, undefined, { name: 'UTC' }) === '1970-01-01 00:00:00');
    >            ```
    ></details>

    - 夏令时（Daylight Saving Time，DST，夏时制）。以纽约为例

        1. 往前拨（2025-03-09），`01:59:59`的下一秒是`03:00:00`。当天选不到凌晨2点半。
        2. 往回拨（2012-11-04），`01:59:59`的下一秒又回到`01:00:00`。当天选凌晨1点，选的是第1次还是第2次？

        ><details>
        ><summary>因此要根据所选日期、时间算偏移量，不能把今天的偏移量缓存下来给其他日期用。</summary>
        >
        >e.g. 美国某地在`2025年03月9日的02:00`进行夏令时切换：
        >
        >![夏令时](./images/DST1.png)
        >![夏令时](./images/DST2.gif)
        ></details>

- 各种相关时间表达方式能够获取的信息

    1. `2012-11-04T01:00:00` 只知道钟点，没有时区和偏移量。
    2. `2012-11-04T01:00:00-04:00` 多了偏移量，能确定时刻，推不出时区。
    3. 时间戳确定时刻。选定时区或偏移量，才知道显示几点，e.g. 按本地时间或 UTC+0 显示。
    4. 时间戳 + 时区（e.g. `America/New_York`），可以算出当地钟点和当时的偏移量。

        >有夏令时的地区，偏移量要按这个时间戳算。

        <details>
        <summary>e.g.</summary>

        ```js
        // 时间戳（等价于Date对象）：moment.tz(时间戳或Date对象, 时区) 等价于 moment(时间戳或Date对象).tz(时区)
        moment.tz(1741505400000,'America/New_York').format() ===
        moment(1741505400000).tz('America/New_York').format()
        ```
        </details>
    5. `2012-11-04T01:00:00-04:00` + 时区，和上一条一样。带偏移量的字符串已经能确定时间戳。

        <details>
        <summary>e.g.</summary>

        ```js
        // 包含偏移量的时间字符串：moment.tz(包含偏移量的时间字符串, 时区) 等价于 moment(包含偏移量的时间字符串).tz(时区)
        moment.tz('2025-03-09T02:30:00-05:00','America/New_York').format() ===
        moment('2025-03-09T02:30:00-05:00').tz('America/New_York').format()
        ```
        </details>
    6. `2012-11-04T01:00:00` + 纽约时区，还差 **是哪一次凌晨 1 点**。Moment Timezone 默认取第一次。要第二次，把偏移量也传进去。

        <details>
        <summary>e.g.</summary>

        ```js
        const zone = 'America/New_York';
        const first = moment.tz('2012-11-04T01:00:00', zone);
        const second = moment.tz('2012-11-04T01:00:00-05:00', zone);
        first.format();  // '2012-11-04T01:00:00-04:00'
        second.format(); // '2012-11-04T01:00:00-05:00'
        console.assert(second.valueOf() - first.valueOf() === 3600000);

        // 再看选了一个不存在的凌晨2点半会怎样
        const str = '2025-03-09T02:30:00';
        const a = moment.tz(str, zone); // 当作纽约的2点半，往后顺延1小时
        a.format(); // '2025-03-09T03:30:00-04:00'

        // 若直接用moment(str)，就取决于本机时区。这里指定是上海的2点半
        const shanghai = moment.tz(str, 'Asia/Shanghai');
        shanghai.clone().tz(zone).format(); // '2025-03-08T13:30:00-05:00'（时间戳不变）
        const b = shanghai.clone().tz(zone, true); // 强行保留时间刻度
        b.format(); // '2025-03-09T02:30:00-05:00'（纽约当天没有这个时间）

        const c = moment(str + '-05:00');
        // 展示不同，时间戳却相同。连写2个===，第1次比较完就变成布尔值了。
        console.assert(a.valueOf() === b.valueOf() && b.valueOf() === c.valueOf());
        ```
        </details>

    >只看同一时刻，带偏移量的时间字符串、时间戳、`Date` 对象等价。

    ><details>
    ><summary>moment的相关方法</summary>
    >
    >1. `moment(...)` 按本地时间显示。没带偏移量就当本地时间，带了就转成本地时间。
    >2. `moment.utc(...)` 按 UTC 显示。没带偏移量就当 UTC，带了就转成 UTC。
    >3. `moment.parseZone(...)` 保留输入的固定偏移量。没带偏移量就当 UTC。
    >4. （[moment-timezone](https://github.com/moment/moment-timezone)）`moment.tz(...)`可以解析特定时区的输入。
    ></details>
