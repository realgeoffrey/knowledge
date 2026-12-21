# JS废弃代码

>保留旧项目里的写法，方便维护时对照。每段代码单独使用。新项目可先看各节末尾的替代方案。

## 目录
1. [原生JS方法](#原生js方法)

    1. 可用[moment](https://github.com/moment/moment/)（或[dayjs](https://github.com/iamkun/dayjs)、[date-fns](https://github.com/date-fns/date-fns)）替代

        1. [格式化日期](#原生js格式化日期)
        1. [获取年龄](#原生js获取年龄)
        1. [倒计时显示](#原生js倒计时显示)
        1. [倒计时组件](#vuereact倒计时组件)
    1. 可用[lodash](https://github.com/lodash/lodash)、[jQuery](https://github.com/jquery/jquery)或ES6或其他库替代

        1. [多异步返回后才执行总回调函数（利用jQuery的`$.ajax`）](#原生js多异步返回后才执行总回调函数利用jquery的ajax)
        1. [对象合二为一（改变第一个参数）](#原生js对象合二为一改变第一个参数)
        1. [通过类名获取DOM](#原生js通过类名获取dom)
    1. 可用[js-cookie](https://github.com/js-cookie/js-cookie)替代

        1. [操作cookie](#原生js操作cookie)
    1. 可用`URL`、`URLSearchParams`替代

        1. [获取URL相关信息](#原生js获取url相关信息)
        1. [在URL末尾修改search键-值](#原生js在url末尾修改search键-值)
    1. 可用js原生替代

        1. [实现类似jQuery的`$('html,body').animate({'scrollLeft': 像素, 'scrollTop': 像素}, 毫秒);`](#原生js实现类似jquery的htmlbodyanimatescrollleft-像素-scrolltop-像素-毫秒)
1. [函数模板](#函数模板)
1. <details>

    <summary><a href="#polyfill">Polyfill</a></summary>

    1. [`requestAnimationFrame`和`cancelAnimationFrame`](#原生jsrequestanimationframe和cancelanimationframe的polyfill)
    1. [`Date.now`](#原生jsdatenow的polyfill)
    1. [`Array.isArray`](#原生jsarrayisarray的polyfill)
    1. [`Array.prototype.map`](#原生jsarrayprototypemap的polyfill)
    1. [`Function.prototype.bind`](#原生jsfunctionprototypebind的polyfill)
    1. [`String.prototype.trim`](#原生jsstringprototypetrim的polyfill)
    1. [`String.prototype.repeat`](#原生jsstringprototyperepeat的polyfill)
    1. [`Number.isNaN`](#原生jsnumberisnan的polyfill)
    1. [`Number.isFinite`](#原生jsnumberisfinite的polyfill)
    1. [`Number.isInteger`](#原生jsnumberisinteger的polyfill)
    1. [`Number.isSafeInteger`](#原生jsnumberissafeinteger的polyfill)
    </details>

---
## 原生JS方法

### *原生JS*格式化日期
```ts
// 毫秒时间戳（数字或数字字符串） -> 本地时间 yyyy.MM.dd
export function formatTimestamp(timestamp: number | string): string {
  if (typeof timestamp === 'string' && !timestamp.trim()) return '';
  const date = new Date(Number(timestamp));
  if (Number.isNaN(date.getTime())) return '';
  const month = date.getMonth() + 1;
  const day = date.getDate();
  return `${date.getFullYear()}.${month >= 10 ? month : `0${month}`}.${day >= 10 ? day : `0${day}`}`;
}


/* 使用测试 */
formatTimestamp(new Date(2020, 8, 9).getTime()) // '2020.09.09'
```

```js
var format = {
  date: function (dateObj, fmt) {    /* 格式化日期 */
    var o = {
        'q+': Math.floor((dateObj.getMonth() + 3) / 3), // 季度
        'M+': dateObj.getMonth() + 1, // 月
        'd+': dateObj.getDate(), // 日
        'h+': dateObj.getHours() % 12 === 0 ? 12 : dateObj.getHours() % 12, // 12小时制
        'H+': dateObj.getHours(), // 24小时制
        'm+': dateObj.getMinutes(), // 分
        's+': dateObj.getSeconds(), // 秒
        'S': dateObj.getMilliseconds(), // 毫秒
      },
      week = {
        '0': '日',
        '1': '一',
        '2': '二',
        '3': '三',
        '4': '四',
        '5': '五',
        '6': '六',
      },
      i;

    /* [{y:'7'},{yy:'17'},{yyy+:'017'},{yyyy+:'2017'}] */
    if (/(y+)/.test(fmt)) {
      fmt = fmt.replace(RegExp.$1, (dateObj.getFullYear() + '').substring(4 - RegExp.$1.length));
    }
    /* [{E:'一'},{EE:'周一'},{EEE+:'星期一'}] */
    if (/(E+)/.test(fmt)) {
      fmt = fmt.replace(RegExp.$1, ((RegExp.$1.length > 1) ? (RegExp.$1.length > 2 ? '星期' : '周') : '') + week[dateObj.getDay() + '']);
    }
    for (i in o) {
      if (new RegExp('(' + i + ')').test(fmt)) {
        fmt = fmt.replace(RegExp.$1, (RegExp.$1.length === 1) ? (o[i]) : (('00' + o[i]).substr(('' + o[i]).length)));
      }
    }

    return fmt;
  },
};


/* 使用测试 */
var a = format.date(new Date(), 'yyyy-MM-dd HH:mm:ss S毫秒 EEE 季度q');
```

>格式化日期可用 [moment](https://github.com/moment/moment/)、[dayjs](https://github.com/iamkun/dayjs) 或 [date-fns](https://github.com/date-fns/date-fns)。

### *原生JS*获取年龄
```js
/**
 * 获取年龄
 * @param {String|Number} birthday - 年月日（8位，如：'19900220'或19900220） 或 空字符串
 * @returns {String} 周岁（未满一周岁返回 '0'），日期无效或在未来则返回空字符串
 */
function getAge (birthday) {
  birthday = String(birthday)

  var age = -1

  if (/^\d{8}$/.test(birthday)) {
    var year = Number(birthday.slice(0, 4))
    var month = Number(birthday.slice(4, 6))
    var day = Number(birthday.slice(6))
    var birth = new Date(0)
    birth.setFullYear(year, month - 1, day)
    if (year === 0 || birth.getFullYear() !== year || birth.getMonth() + 1 !== month || birth.getDate() !== day) return ''
    var now = new Date()
    var nowYear = now.getFullYear()
    var nowMonth = now.getMonth() + 1
    var nowDay = now.getDate()

    if (nowMonth < 10) {
      nowMonth = '0' + nowMonth
    }
    if (nowDay < 10) {
      nowDay = '0' + nowDay
    }

    age = Math.floor((parseInt('' + nowYear + nowMonth + nowDay, 10) - parseInt(birthday, 10)) / 10000)
  }

  if (age >= 0) {
    age = age.toString()
  } else {
    age = ''
  }

  return age
}
```

>处理日期可用 [moment](https://github.com/moment/moment/)、[dayjs](https://github.com/iamkun/dayjs) 或 [date-fns](https://github.com/date-fns/date-fns)。

### *原生JS*倒计时显示
1. 统一输出

    ```js
    /**
     * 显示倒计时，统一输出
     * @constructor
     * @param {Object} data
     * @param {Number} data.deadline - 到期的毫秒时间戳
     * @param {Object} [data.dom] - 输出节点，若不是节点则console.log输出
     * @param {Function} [data.callback] - 到点后的回调函数
     * @param {Number} [data.leftSec = 0] - 提前到期的秒数
     * @param {Boolean} [data.completeZero = false] - 是否个位数补0
     * @param {String} [data.dType = ' '] - 「天」后面的文字
     * @param {String} [data.hType = ' '] - 「时」后面的文字
     * @param {String} [data.mType = ' '] - 「分」后面的文字
     * @param {String} [data.sType = ''] - 「秒」后面的文字
     */
    function CountDown (data) {
      const _dTypeSend = (typeof data.dType !== 'undefined') && data.dType !== ''
      const _hTypeSend = (typeof data.hType !== 'undefined') && data.hType !== ''
      const _mTypeSend = (typeof data.mType !== 'undefined') && data.mType !== ''
      const _sTypeSend = (typeof data.sType !== 'undefined') && data.sType !== ''
      const _isElement = ((o) => {  /* 是否为Element */
        return typeof HTMLElement === 'object' ? o instanceof HTMLElement : !!o && typeof o === 'object' && o !== null && o.nodeType === 1 && typeof o.nodeName === 'string'
      })(data.dom)

      const _formatNum = (number) => {    /* 格式化数字格式 */
        if (number < 10 && data.completeZero) {
          return '0' + number
        } else {
          return number.toString()
        }
      }

      const _SetInterval = function (func, millisecond) {  /* 周期执行 */
        let _setIntervalId

        if (typeof func === 'function') {
          _setIntervalId = setTimeout(function self () {
            _setIntervalId = setTimeout(self, millisecond)

            func()
          }, millisecond)
        }

        this.stop = () => {
          clearTimeout(_setIntervalId)
        }
      }

      const _print = (time) => {  /* 输出 */
        const day = _formatNum(Math.floor((time / (24 * 60 * 60))))
        const hour = _formatNum(Math.floor((time / (60 * 60)) % 24))
        const minute = _formatNum(Math.floor((time / 60) % 60))
        const second = _formatNum(time % 60)
        let text

        if (day != 0 || _dTypeSend) {
          text = day + data.dType + hour + data.hType + minute + data.mType + second + data.sType
        } else if (hour != 0 || _hTypeSend) {
          text = hour + data.hType + minute + data.mType + second + data.sType
        } else if (minute != 0 || _mTypeSend) {
          text = minute + data.mType + second + data.sType
        } else {
          text = second + data.sType
        }

        if (_isElement) {
          data.dom.textContent = text
        } else {
          console.log(text)
        }
      }

      if (!_dTypeSend) {
        data.dType = ' '
      }
      if (!_hTypeSend) {
        data.hType = ' '
      }
      if (!_mTypeSend) {
        data.mType = ' '
      }
      if (!_sTypeSend) {
        data.sType = ''
      }

      function tick () {
        const time = Math.max(0, Math.ceil((data.deadline - Date.now()) / 1000))
        _print(time)
        if (time <= (data.leftSec || 0)) {
          obj.stop()
          if (typeof data.callback === 'function') {
            data.callback()
          }
        }
      }

      const obj = new _SetInterval(tick, 1000)
      this.stop = obj.stop
      tick() // 初始化时就输出一遍，已到期则立即停止
    }


    /* 使用测试 */
    var a = new CountDown({
      deadline: Date.now() + 10000,
      dom: document.getElementById('j-test'),
      callback: () => {
        console.log('完成')
      },
      leftSec: 1,
      completeZero: false,
      dType: '',
      hType: '小时',
      mType: '分',
      sType: '秒'
    })

    // a.stop();
    ```
2. 分开输出

    ```js
    /**
     * 显示倒计时，单独输出每一个位数（秒个位、秒十位、分个位、分十位、时个位、时十位、天）
     * @constructor
     * @param {Number} deadline - 到期的毫秒时间戳
     * @param {Function} [callback] - 到点后的回调函数
     * @param {Array} [DOMList] - 展示的DOM集合，前7个项有效（若存在，则从最小的时间开始展示；若不存在，则console.log）
     */
    function CountDown ({ deadline, callback = () => {}, DOMList = [] } = {}) {
      /* 周期执行 */
      const SetInterval = function (func, millisecond) {
        let setIntervalId

        if (typeof func === 'function') {
          setIntervalId = setTimeout(function self () {
            setIntervalId = setTimeout(self, millisecond)

            func()
          }, millisecond)
        }

        this.stop = () => {
          clearTimeout(setIntervalId)
        }
      }

      /* 秒数 -> 天、时、分、秒 */
      const formatSeconds = (seconds) => {
        const secondArr = (seconds % 60).toString().split('')
        const secondObj = {
          second0: secondArr.pop(), // 秒的个位数
          second00: secondArr.pop() || '0'  // 秒的十位数
        }

        const minuteArr = (Math.floor(seconds / 60) % 60).toString().split('')
        const minuteObj = {
          minute0: minuteArr.pop(), // 分的个位数
          minute00: minuteArr.pop() || '0'  // 分的十位数
        }

        const hourArr = (Math.floor(seconds / 3600) % 24).toString().split('')
        const hourObj = {
          hour0: hourArr.pop(), // 时的个位数
          hour00: hourArr.pop() || '0'  // 时的十位数
        }

        const dayObj = {
          day: (Math.floor(seconds / (3600 * 24))).toString() // 天的所有
        }

        return { ...secondObj, ...minuteObj, ...hourObj, ...dayObj }
      }

      const timeMapDom = [ // 映射 DOM和时间 的顺序
        'second0',  // 第一个DOM -> 'second0'
        'second00',
        'minute0',
        'minute00',
        'hour0',
        'hour00',
        'day'
      ]

      /* 输出 */
      const print = (time) => {
        const timeObj = formatSeconds(time)

        if (DOMList.length > 0) {
          DOMList.slice(0, timeMapDom.length).forEach((value, index) => { // 最多输出7项
            requestAnimationFrame(() => {
              value.innerText = timeObj[timeMapDom[index]]
            })
          })
        } else {
          console.log(timeObj)
        }
      }

      function tick () {
        const time = Math.max(0, Math.ceil((deadline - Date.now()) / 1000))
        print(time)
        if (time === 0) {
          obj.stop()
          if (typeof callback === 'function') {
            callback()
          }
        }
      }

      const obj = new SetInterval(tick, 1000)
      this.stop = obj.stop
      tick()
    }


    /* 使用测试 */
    var a = new CountDown({
      deadline: Date.now() + 10000,
      callback: function () {
        console.log('完成')
      },
      DOMList: [
        document.getElementById('j-7'),
        document.getElementById('j-6'),
        document.getElementById('j-5'),
        document.getElementById('j-4'),
        document.getElementById('j-3'),
        document.getElementById('j-2'),
        document.getElementById('j-1')
      ].slice(0, Math.floor(Math.random() * 8))  // 0~7
    })

    // a.stop();
    ```

>格式化日期可用 [moment](https://github.com/moment/moment/)、[dayjs](https://github.com/iamkun/dayjs) 或 [date-fns](https://github.com/date-fns/date-fns)。

### *vue/react*倒计时组件
1. vue

    [vue-timer-countdown](https://github.com/realgeoffrey/vue-timer-countdown)
2. react

    [react-time-countdown](https://github.com/realgeoffrey/react-time-countdown)

### *原生JS*多异步返回后才执行总回调函数（利用jQuery的`$.ajax`）
```js
/**
 * 异步函数都成功返回后，执行func。任一请求失败则不调用func，重复的URL只保留最后返回的结果
 * @param {Function} func
 * @param {...String} url - AJAX请求的地址
 */
function multiCallback(func, url) {
    if (typeof func === 'function' && arguments.length >= 2) {
        var urlLength = arguments.length - 1,
            handle = function () {
                var self = handle;

                if (self.count === urlLength) {
                    func.call(undefined, self.result);
                }
            };

        handle.count = 0;
        handle.result = Object.create(null);

        for (var i = 1; i <= urlLength; i++) {
            (function (url) {
                $.ajax({
                    url: url,
                    dataType: 'json',
                    data: {}
                    /*,
                     // Zepto默认：没有deferred的对象，用参数模式替代
                     success: function (data) {
                         handle.result[url] = data;
                         handle.count += 1;
                         handle();
                     }
                    */
                }).done(function (data) {
                    handle.result[url] = data;
                    handle.count += 1;
                    handle();
                });
            }(arguments[i]));
        }
    } else {

        return false;
    }
}
```

>等多个请求都成功，可用 `Promise.all` 配 `await`。旧 jQuery 项目用 Deferred 的 `$.when($.ajax()...).done(成功后方法)`。

### *原生JS*对象合二为一（改变第一个参数）
```js
// 仅处理无循环引用的普通对象和数组。跳过继承的属性和下面3个特殊键。
function extend(target, options) {
    var copy, name;

    for (name in options) {
        if (!Object.prototype.hasOwnProperty.call(options, name) ||
            name === '__proto__' || name === 'constructor' || name === 'prototype') continue;
        copy = options[name];

        if (Object.prototype.toString.call(copy) === '[object Array]') {
            target[name] = extend([], copy);
        } else if (Object.prototype.toString.call(copy) === '[object Object]') {
            var current = Object.prototype.hasOwnProperty.call(target, name) ? target[name] : null;
            target[name] = extend(Object.prototype.toString.call(current) === '[object Object]' ? current : {}, copy);
        } else {
            target[name] = copy;
        }
    }

    return target;
}
```

>1. 浅复制用 lodash 的 `_.assign(object, [sources])` 或 jQuery 的 `$.extend(对象1, 对象2)`。
>2. 递归合并用 `_.merge(object, [sources])` 或[deepmerge](https://github.com/KyleAMathews/deepmerge)。

### *原生JS*通过类名获取DOM
```js
/**
 * 通过类名获取一组元素
 * @param {String} className - 空格分隔的类名，如 "btn btn-primary"
 * @param {Object} [parentDom = document] - 父级DOM
 * @returns {HTMLCollection|NodeList|Array} - 第一种方式返回动态集合，其余两种返回静态结果
 */
function getElementsByClassName(className, parentDom) {
    parentDom = parentDom || document;

    className = className.replace(/(^\s+)|(\s+$)/g, ''); // 去除前后空格
    if (!className) return [];

    if (parentDom.getElementsByClassName) {  /* ie9+ */

        return parentDom.getElementsByClassName(className);
    } else if (parentDom.querySelectorAll && /^[a-zA-Z_][\w-]*(?:\s+[a-zA-Z_][\w-]*)*$/.test(className)) {

        className = '.' + className.split(/\s+/).join('.');

        return parentDom.querySelectorAll(className);
    } else {
        var doms = parentDom.getElementsByTagName('*'),
            nameArr = className.split(/\s+/),
            nameLen = nameArr.length,
            domArr = [],
            i, len, j, classes;

        for (i = 0, len = doms.length; i < len; i++) {  /* 遍历所有标签 */
            classes = ' ' + doms[i].className.replace(/\s+/g, ' ') + ' ';
            for (j = 0; j < nameLen; j++) { /* 遍历类名 */
                if (classes.indexOf(' ' + nameArr[j] + ' ') === -1) {
                    break;
                }
            }

            if (j >= nameLen) {
                domArr.push(doms[i]);
            }
        }

        return domArr;
    }
}
```

>也可用jQuery的`$('.类名', parentDom)`，返回的是jQuery对象。

### *原生JS*操作cookie
>参考：[MDN：cookie](https://developer.mozilla.org/zh-CN/docs/Web/API/Document/cookie#一个小框架：一个完整支持unicode的cookie读取写入器)。

```js
var cookieFuc = {

    /**
     * 读取一个cookie的值
     * @param {String} key - 名
     * @returns {String|Null} - 值 或 null
     */
    getItem: function (key) {
        if (!key) return null;
        var prefix = encodeURIComponent(key) + '=';
        var pairs = document.cookie.split(/;\s*/);
        for (var i = 0; i < pairs.length; i++) {
            if (pairs[i].indexOf(prefix) === 0) {
                var value = pairs[i].slice(prefix.length);
                try { return decodeURIComponent(value); } catch (e) { return value; }
            }
        }
        return null;
    },

    /**
     * 新建或更新一个cookie
     * @param {String} key - 名
     * @param {String} value - 值
     * @param {Number|Date|String} [deadline] - 数字为有效秒数（0表示立即过期），Date或GMT字符串指定到期时间，不传则为会话cookie
     * @param {String} [path] - 路径。默认取当前文档所在目录
     * @param {String} [domain] - 域名。不传则仅限当前主机
     * @param {Boolean} [secure] - 是否「仅通过https协议传输」。默认：否
     * @param {String} [samesite] - Strict、Lax或None，设置None需同时设置Secure
     * @param {String} [priority] - 部分浏览器支持Low、Medium、High
     * @returns {Boolean} - 是否尝试写入，浏览器仍可能拒绝
     */
    setItem: function (key, value, deadline, path, domain, secure, samesite, priority) {
      if (!key || (window.location.protocol === 'http:' && secure) || (/^none$/i.test(samesite) && !secure)) {

        return false;
      } else {
        var expires = "";

        if (deadline != null) {
          switch (deadline.constructor) {
            case Number:
              expires = deadline === Infinity ? "; expires=Fri, 31 Dec 9999 23:59:59 GMT" : "; max-age=" + deadline;
              break;
            case String:
              expires = "; expires=" + deadline;
              break;
            case Date:
              expires = "; expires=" + deadline.toUTCString();
              break;
          }
        }

        document.cookie = encodeURIComponent(key) + "=" + encodeURIComponent(value) + expires + (domain ? "; domain=" + domain : "") + (path ? "; path=" + path : "") + (secure ? "; secure" : "") + (samesite ? "; samesite=" + samesite : "") + (priority ? "; priority=" + priority : "");

        return true;
      }
    },

    /**
     * 删除一个cookie
     * @param {String} key - 名
     * @param {String} [path] - 与写入时的路径一致
     * @param {String} [domain] - 与写入时的域名一致
     * @returns {Boolean} - 是否尝试删除
     */
    removeItem: function (key, path, domain) {
        if (!key || !this.hasItem(key)) {

            return false;
        } else {
            document.cookie = encodeURIComponent(key) + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT' + ( domain ? '; domain=' + domain : '') + ( path ? '; path=' + path : '');

            return true;
        }
    },

    /**
     * 检查一个cookie是否存在
     * @param {String} key - 名
     * @returns {Boolean} - 存在与否
     */
    hasItem: function (key) {
        return this.getItem(key) !== null;
    },

    /**
     * 返回cookie名字的数组
     * @returns {Array} - 名的数组 或 []
     */
    listItems: function () {
        if (!document.cookie) return [];
        var keys = document.cookie.split(/;\s*/);
        for (var i = 0; i < keys.length; i++) {
            var name = keys[i].split('=')[0];
            try { keys[i] = decodeURIComponent(name); } catch (e) { keys[i] = name; }
        }
        return keys;
    },

    /**
     * 尝试清除当前脚本可见且路径、域名匹配的cookie
     * @returns {Boolean} - 是否尝试删除
     */
    clear: function (path, domain) {
        var keys = this.listItems();
        for (var i = 0; i < keys.length; i++) {
            this.removeItem(keys[i], path, domain);
        }
        return keys.length > 0;
    }
};
```

>`document.cookie` 读不到 `HttpOnly` 的cookie，也不会返回路径和域名。删除时要知道原来的作用范围。常用的读写、删除操作可用[js-cookie](https://github.com/js-cookie/js-cookie)。

### *原生JS*获取URL相关信息
```js
/**
 * 获取URL相关信息
 * @param {String} [url = window.location.href] - URL
 * @returns {Object|Boolean} 匹配时返回分组结果，否则返回false。只拆分常见地址，不校验URL是否合法。
 */
function getLocation(url = window.location.href) {
  try {
    /* 为了方便阅读 */
    const protocolStr = /^(?:([A-Za-z]+):)?/.source
    const slashStr = /\/*/.source
    const hostnameStr = /([0-9A-Za-z.-]+)/.source
    const portStr = /(?::(\d+))?/.source
    const pathnameStr = /(\/[^?#]*)?/.source
    const searchStr = /(?:\?([^#]*))?/.source
    const hashStr = /(?:#(.*))?$/.source

    const regex = new RegExp(protocolStr + slashStr + hostnameStr + portStr + pathnameStr + searchStr + hashStr, 'g');
    const regexArr = regex.exec(url);
    if (!regexArr) return false
    const keyArr = [ 'href', 'protocol', 'hostname', 'port', 'pathname', 'search', 'hash' ];
    const location = { 'searchObj': Object.create(null) };

    keyArr.forEach(function (item, index) {
      location[item] = regexArr[index] || ''
    })

    const searchArr = location['search'].split('&')

    for (let i = 0; i < searchArr.length; i++) {
      if (searchArr[i] !== '') {
        const searchItem = searchArr[i].split('=')
        const key = searchItem.shift()
        const value = searchItem.join('=')
        if (!Object.prototype.hasOwnProperty.call(location['searchObj'], key)) {  // 用第一次出现的
          location['searchObj'][key] = value
        }
      }
    }

    return location
  } catch (e) {  // 解析失败
    return false
  }
}
```

>参考：[用正则表达式分析 URL](https://harttle.land/2016/02/23/javascript-regular-expressions.html)。

>解析当前地址可用 `new URL(location.href)`。

>1. 获取某search值：
>
>    ```js
>    /**
>     * 获取某search值
>     * @param {String} checkKey - search的key
>     * @param {String} [search = window.location.search] - search总字符串（不校验）
>     * @returns {String|Boolean} - search的value 或 不存在false
>     */
>    function getSearchValue (checkKey, search = window.location.search) {
>      checkKey = checkKey.toString()
>
>      if (search.slice(0, 1) === '?') {
>        search = search.slice(1)
>      }
>
>      for (let i = 0, searchArr = search.split('&'); i < searchArr.length; i++) {
>        if (searchArr[i] !== '') {
>          const tempArr = searchArr[i].split('=')
>          const key = decodeURIComponent(tempArr.shift().replace(/\+/g, ' '))
>          const value = tempArr.join('=')
>
>          if (key === checkKey) {
>
>            return decodeURIComponent(value.replace(/\+/g, ' '))
>          }
>        }
>      }
>
>      return false
>    }
>    ```
>
>    >取参数可用 `new URLSearchParams(location.search).get(键)`。上面的旧写法遇到格式不对的百分号编码会抛错，`URLSearchParams` 容错更好。用 `.get()` 没找到返回 `null`。
>2. 旧写法先给地址留好 `?` 和固定参数，追加参数时统一拼 `&参数=值`。
>
>    >`xxx/xxx?&a=1`可以正常解析
>
>    ```js
>    const api1 = 'xxx/xxx?'
>    const api2 = 'xxx/xxx?v=1.0'
>
>    // 使用时
>    const url1 = api1 + '&a=1' + '&b=2' + '&c=3'
>    const url2 = api2 + '&a=1' + '&b=2' + '&c=3'
>    ```

### *原生JS*在URL末尾修改search键-值
1. 批量修改（键、值需预先编码，同名参数只保留第一个）

    >对象转换为`a=1&b=2`：`Object.entries(对象).map((val) => val.join('=')).join('&')`。

    ```ts
    /**
     * 在URL末尾修改search键-值
     * @param {String} [url = window.location.href] - URL
     * @param {Object} searchObj - 修改的search键-值（若key-value的value设置为`false`，则删除这个key）
     * @returns {String} - 修改完毕的URL
     */
    function changeUrlSearch(url: string = window.location.href, searchObj: Record<string, string | false> = {}): string {
      if (Object.keys(searchObj).length === 0) {
        // 空对象不处理
        return url;
      }

      const hashIndex = url.includes("#") ? url.indexOf("#") : url.length; // "#"所在的字符串位置索引
      const urlWithoutHash = url.slice(0, hashIndex); // 去除hash后的url
      const searchIndex = urlWithoutHash.indexOf("?"); // "?"所在的字符串位置索引

      // 把原始search值写入对象
      const originalSearchObj: Record<string, string> = Object.create(null);
      if (searchIndex !== -1) {
        const search = urlWithoutHash.slice(searchIndex + 1); // search值（不包括 ?）

        // 写入已存在search的键-值
        const searchArr = search.split("&");
        for (let i = 0; i < searchArr.length; i++) {
          if (searchArr[i] !== "") {
            const searchItem = searchArr[i].split("=");
            const key = searchItem.shift() as string;
            const value = searchItem.join("="); // 兜底有些值包含"="
            if (!Object.prototype.hasOwnProperty.call(originalSearchObj, key)) {  // 用第一次出现的
              originalSearchObj[key] = value;
            }
          }
        }
      }

      // 合并原始search和新增search（同名覆盖）
      const newSearchObj: Record<string, string | false> = Object.assign(Object.create(null), originalSearchObj, searchObj);

      // 生成新的合并过后的search字符串
      const newSearch = Object.entries(newSearchObj)
        // 值为`false`的key被删除
        .filter(([key, value]) => {
          return value !== false;
        })
        .map((val) => {
          return val.join("=");
        })
        .join("&");

      const hash = url.slice(hashIndex); // 原始hash

      let urlWithoutSearch; // 去除search、hash后的url
      if (searchIndex !== -1) {
        urlWithoutSearch = urlWithoutHash.slice(0, searchIndex);
      } else {
        urlWithoutSearch = urlWithoutHash;
      }

      return urlWithoutSearch + (newSearch ? `?${newSearch}` : "") + hash;
    }
    ```
2. <details>

    <summary>单个修改</summary>

    ```js
    /**
     * 在URL末尾修改search键-值
     * @param {String} url - URL
     * @param {String} name - 名
     * @param {String|Boolean} value - 值（若传`false`则删除属性名）
     * @returns {String} - 添加完毕的URL
     */
    function changeUrlSearch (url, name, value) {
      if (!name) {
        return url
      }

      var hashIndex = url.includes('#') ? url.indexOf('#') : url.length
      var urlWithoutHash = url.slice(0, hashIndex)
      var hash = url.slice(hashIndex)
      var searchIndex = urlWithoutHash.indexOf('?')

      if (searchIndex === -1) {
        if (value === false) {
          return url
        }
        return urlWithoutHash + '?' + encodeURIComponent(name) + '=' + encodeURIComponent(value) + hash
      } else if (searchIndex === urlWithoutHash.length - 1) {
        if (value === false) {
          return url.slice(0, urlWithoutHash.length - 1) + hash
        }
        return urlWithoutHash + encodeURIComponent(name) + '=' + encodeURIComponent(value) + hash
      } else {
        const urlWithoutSearch = urlWithoutHash.slice(0, searchIndex)
        const search = urlWithoutHash.slice(searchIndex + 1)

        const originalSearchObj = Object.create(null)

        // 写入已存在search的键-值
        const searchArr = search.split('&')
        for (let i = 0; i < searchArr.length; i++) {
          if (searchArr[i] !== '') {
            const searchItem = searchArr[i].split('=')
            const key = searchItem.shift()
            const value = searchItem.join('=')
            if (!Object.prototype.hasOwnProperty.call(originalSearchObj, key)) {  // 用第一次出现的
              originalSearchObj[key] = value
            }
          }
        }

        let newSearch
        if (value === false) {
          delete originalSearchObj[encodeURIComponent(name)]
          newSearch = Object.entries(originalSearchObj)
            .map((val) => {
              return val.join('=')
            })
            .join('&')
        } else {
          const newSearchObj = Object.assign(Object.create(null), originalSearchObj, {
            [encodeURIComponent(name)]: encodeURIComponent(value)
          })
          newSearch = Object.entries(newSearchObj)
            .map((val) => {
              return val.join('=')
            })
            .join('&')
        }

        return urlWithoutSearch + (newSearch ? `?${newSearch}` : '') + hash
      }
    }
    ```
    </details>

>增删查询参数可用 `var a = new URLSearchParams('?s=url&a=1&b=2&c'); a.set('d', '4'); a.delete('b'); a.toString()`。

### *原生JS*实现类似jQuery的`$('html,body').animate({'scrollLeft': 像素, 'scrollTop': 像素}, 毫秒);`
```js
/**
 * 滚动到x、y轴指定位置
 * @param {Number} endX - 到达x轴像素
 * @param {Number} endY - 到达y轴像素
 * @param {Number} time - 所用毫秒
 */
function animateTo(endX, endY, time) {
    var scrollFromX = document.body.scrollLeft || document.documentElement.scrollLeft,
        scrollFromY = document.body.scrollTop || document.documentElement.scrollTop,
        scrollToX = endX > document.documentElement.scrollWidth ? document.documentElement.scrollWidth : endX,
        scrollToY = endY > document.documentElement.scrollHeight ? document.documentElement.scrollHeight : endY,
        i = 0,
        runEvery = 5,
        myself = animateTo;

    time = Math.max(1, Math.ceil(time / runEvery));

    clearInterval(myself.setIntervalId);

    myself.setIntervalId = setInterval(function () {
        i += 1;

        window.scrollTo((scrollToX - scrollFromX) / time * i + scrollFromX, (scrollToY - scrollFromY) / time * i + scrollFromY);

        if (i >= time) {
            clearInterval(myself.setIntervalId);
        }
    }, runEvery);
}
```
>1. 需要指定滚动时长时，可以用[velocity动画库](https://github.com/julianshapiro/velocity)。
>
>    如：滚动到某位置`$('html').velocity('scroll', {offset: y轴像素, duration: 毫秒});`。
>2. 原生 JS 支持平滑滚动，不能指定时长。
>
>    1. `window.scroll/scrollTo(横轴坐标, 纵轴坐标)` 或 `window.scroll/scrollTo({ left: 横轴坐标, top: 纵轴坐标, behavior: 'smooth'或'auto' })`
>    2. `window.scrollBy(相对横轴坐标, 相对纵轴坐标)` 或 `window.scrollBy({ left: 相对横轴坐标, top: 相对纵轴坐标, behavior: 'smooth'或'auto' })`

---
### 函数模板
1. 构造函数

    1. 普通版：

        ```js
        var OneConstructor = function () {
            /* 私有的内容 */
            var _para = {a: '私有的变量_para'},
                _func = function () {
                    console.log('私有的业务逻辑_func', _para);
                },
                _bindEvent = function () {  /* 绑定事件 */

                },
                _init = function () {   /* 初始化 */
                    _func();
                    _bindEvent();
                };

            _init();

            for (var _arr = [], _i = 0; _i < arguments.length; _i++) {
                _arr.push(arguments[_i]);
            }

            /* 公开的内容 */
            this.para = _arr;
            this.para_1 = {b: '公开的变量para_1（每个实例不共享）'};
            this.func_1 = function () {
                console.log('公开的业务逻辑func_1（每个实例不共享）');
            };
        };
        ```
    2. 修改构造函数的原型对象（所有实例都共享）：

        ```js
        var OneConstructor = (function () {
            /* 私有的内容 */
            var _para = {a: '私有的变量_para'},
                _func = function () {
                    console.log('私有的业务逻辑_func', _para);
                },
                _bindEvent = function () {  /* 绑定事件 */

                },
                _init = function () {   /* 初始化 */
                    _func();
                    _bindEvent();
                };

            function Constructor() {
                _init();

                for (var _arr = [], _i = 0; _i < arguments.length; _i++) {
                    _arr.push(arguments[_i]);
                }

                /* 公开的内容 */
                this.para = _arr;
                this.para_1 = {b: '公开的变量para_1（每个实例不共享）'};
                this.func_1 = function () {
                    console.log('公开的业务逻辑func_1（每个实例不共享）');
                };
            }

            /* 构造函数的原型对象上，每个实例共享 */
            Constructor.prototype = {
                para_2: {c: '公开的变量para_2（每个实例共享）'},
                func_2: function () {
                    console.log('公开的业务逻辑func_2（每个实例共享）');
                }
            };

            /* 原型对象添加constructor属性 */
            if (typeof Object.defineProperty === 'function') {

                /* 使属性：不可以改变描述符、不可以删除、不可以枚举、不可以被赋值运算符改变 */
                Object.defineProperty(Constructor.prototype, 'constructor', {
                    value: Constructor
                });
            } else {
                Constructor.prototype.constructor = Constructor;
            }

            return Constructor;
        }());
        ```
2. 模块模式（单例模式+私有变量和特权方法）

    ```js
    var singletonObj = (function () {
        /* 私有变量和私有方法，无法直接访问，只能由return的对象字面量访问 */
        var _para = {a: '私有变量'},
            _func = function () {
                console.log('私有方法');
            };

        /* 单例模式，可以访问私有内容 */
        return {
            get: function () {  /* 特权方法 */
                _func();

                return _para;
            },
            set: function (para) {  /* 特权方法 */
                _func();

                _para = para;
            },
            para: {b: '公开对象'},
            func: function () {
                console.log('公开方法');
            }
        }
    }());
    ```
    >单例模式：
    >```js
    >var singletonObj = {
    >   para: {},
    >   func: function () {}
    >};
    >```

---
## Polyfill

>以下是旧浏览器的兼容写法，只模拟常见用法。例如，`setTimeout` 只能估算下一帧的时间，回调参数用的是 Unix 毫秒时间戳，不能和原生 `requestAnimationFrame` 的时间戳混用。

### *原生JS*`requestAnimationFrame`和`cancelAnimationFrame`的Polyfill
>来自：[rAF.js](https://gist.github.com/paulirish/1579671)。

```js
(function () {
    var lastTime = 0,
        vendors = ['ms', 'moz', 'webkit', 'o'],
        x;

    for (x = 0; x < vendors.length && !window.requestAnimationFrame; ++x) {
        window.requestAnimationFrame = window[vendors[x] + 'RequestAnimationFrame'];
        window.cancelAnimationFrame = window[vendors[x] + 'CancelAnimationFrame'] || window[vendors[x] + 'CancelRequestAnimationFrame'];
    }

    if (!window.requestAnimationFrame) {
        window.requestAnimationFrame = function (callback, element) {
            var currTime = new Date().getTime(),
                timeToCall = Math.max(0, 16 - (currTime - lastTime)),
                id = window.setTimeout(function () {
                    callback(currTime + timeToCall);
                }, timeToCall);

            lastTime = currTime + timeToCall;

            return id;
        };
    }

    if (!window.cancelAnimationFrame) {
        window.cancelAnimationFrame = function (id) {
            clearTimeout(id);
        };
    }
}());
```

### *原生JS*`Date.now`的Polyfill
```js
if (typeof Date.now !== 'function') {
    Date.now = function () {
        return new Date().getTime();
    };
}
```
>`Date.now()` 直接取时间戳，省去 `new Date().getTime()` 创建的临时对象。

### *原生JS*`Array.isArray`的Polyfill
>来自：[MDN：Array.isArray](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/Array/isArray#Polyfill)。

```js
if (!Array.isArray) {
    Array.isArray = function (arg) {
        return Object.prototype.toString.call(arg) === '[object Array]';
    };
}
```

### *原生JS*`Array.prototype.map`的Polyfill
>来自：[MDN：Array.prototype.map](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/Array/map#Compatibility)。

```js
if (!Array.prototype.map) {
    Array.prototype.map = function (callback, thisArg) {
        'use strict';
        var T, A, k;

        if (this == null) {
            throw new TypeError(' this is null or not defined');
        }

        var O = Object(this);

        var len = O.length >>> 0;

        if (typeof callback !== 'function') {
            throw new TypeError(callback + ' is not a function');
        }

        T = thisArg;

        A = new Array(len);

        k = 0;

        while (k < len) {
            var kValue, mappedValue;

            if (k in O) {

                kValue = O[k];

                mappedValue = callback.call(T, kValue, k, O);

                A[k] = mappedValue;
            }

            k += 1;
        }

        return A;
    };
}
```

### *原生JS*`Function.prototype.bind`的Polyfill
>来自：[MDN：Function.prototype.bind](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/Function/bind#Compatibility)。

```js
if (!Function.prototype.bind) {
    Function.prototype.bind = function (oThis) {
        if (typeof this !== 'function') {
            throw new TypeError('Function.prototype.bind - what is trying to be bound is not callable');
        }

        var aArgs = Array.prototype.slice.call(arguments, 1),
            fToBind = this,
            fNOP = function () {
            },
            fBound = function () {
                return fToBind.apply(this instanceof fNOP
                        ? this
                        : oThis,
                    aArgs.concat(Array.prototype.slice.call(arguments)));
            };

        if (this.prototype && (typeof this.prototype === 'object' || typeof this.prototype === 'function')) {
            fNOP.prototype = this.prototype;
        }
        fBound.prototype = new fNOP();

        return fBound;
    };
}
```

### *原生JS*`String.prototype.trim`的Polyfill
>来自：[MDN：String.prototype.trim](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/String/Trim#兼容旧环境)。

```js
if (!String.prototype.trim) {
    String.prototype.trim = function () {
        'use strict';
        if (this == null) throw new TypeError('Cannot convert null or undefined to object');
        return String(this).replace(/^[\s\uFEFF\xA0]+|[\s\uFEFF\xA0]+$/g, '');
    };
}
```

### *原生JS*`String.prototype.repeat`的Polyfill
>来自：[MDN：String.prototype.repeat](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/String/repeat#填充)。

```js
if (!String.prototype.repeat) {
  String.prototype.repeat = function (count) {
    'use strict';
    if (this == null) {
      throw new TypeError('can\'t convert ' + this + ' to object');
    }
    var str = '' + this;
    count = +count;
    if (count != count) {
      count = 0;
    }
    count = count < 0 ? Math.ceil(count) : Math.floor(count);
    if (count < 0) {
      throw new RangeError('repeat count must be non-negative');
    }
    if (count == Infinity) {
      throw new RangeError('repeat count must be less than infinity');
    }
    if (str.length == 0 || count == 0) {
      return '';
    }
    // 确保 count 是一个 31 位的整数。这样我们就可以使用如下优化的算法。
    // 这里沿用2014年旧版实现的长度上限，并非规范规定的最大值。
    if (str.length * count >= 1 << 28) {
      throw new RangeError('repeat count must not overflow maximum string size');
    }
    var rpt = '';
    for (; ;) {
      if ((count & 1) == 1) {
        rpt += str;
      }
      count >>>= 1;
      if (count == 0) {
        break;
      }
      str += str;
    }
    return rpt;
  };
}
```

### *原生JS*`Number.isNaN`的Polyfill
>来自：[MDN：Number.isNaN](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/Number/isNaN#Polyfill)。

```js
Number.isNaN = Number.isNaN || function (value) {
  return typeof value === 'number' && isNaN(value);
};
```

### *原生JS*`Number.isFinite`的Polyfill
>来自：[MDN：Number.isFinite](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/Number/isFinite#Polyfill)。

```js
Number.isFinite = Number.isFinite || function (value) {
  return typeof value === 'number' && isFinite(value);
};
```

### *原生JS*`Number.isInteger`的Polyfill
>来自：[MDN：Number.isInteger](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/Number/isInteger#Polyfill)。

```js
Number.isInteger = Number.isInteger || function (value) {
  return typeof value === 'number' && isFinite(value) && Math.floor(value) === value;
};
```

### *原生JS*`Number.isSafeInteger`的Polyfill
>来自：[MDN：Number.isSafeInteger](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/Number/isSafeInteger#Polyfill)。

```js
// 如果环境中没有Number.isInteger，需先引入上一段。
Number.isSafeInteger = Number.isSafeInteger || function (value) {
  return Number.isInteger(value) && Math.abs(value) <= 9007199254740991; // 2^53 - 1，兼容没有 MAX_SAFE_INTEGER 的环境
};
```
