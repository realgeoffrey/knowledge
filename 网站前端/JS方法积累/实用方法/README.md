# JS实用方法

## 目录
1. [根据UA或浏览器特性判断](#根据ua或浏览器特性判断)

    1. [判断所在系统](#原生js判断所在系统)
    1. [判断Android版本号](#原生js判断android版本号)
    1. [判断iOS版本号](#原生js判断ios版本号)
    1. [判断移动平台](#原生js判断移动平台)
    1. [判断ie6、7、8、9版本](#原生js判断ie6789版本)
    1. [判断ie所有版本](#原生js判断ie所有版本)
1. [`键-值`操作](#键-值操作)

    1. [判断是否存在某cookie](#原生js判断是否存在某cookie)
1. [事件相关](#事件相关)

    1. [绑定、解绑事件](#原生js绑定解绑事件)
    1. [阻止冒泡和阻止浏览器默认行为](#原生jsjquery阻止冒泡和阻止浏览器默认行为)
    1. [事件代理](#原生js事件代理)
    1. [实现判断按下具体某按键](#原生jsjquery实现判断按下具体某按键)
    1. [拖拽和放下](#原生js拖拽和放下)
    1. [触摸屏模拟点击事件（消除「延时300毫秒后才触发click事件」，使点击事件提前触发）](#原生js触摸屏模拟点击事件消除延时300毫秒后才触发click事件使点击事件提前触发)
    1. [判断事件在浏览器是否存在](#原生js判断事件在浏览器是否存在)
    1. [根据滚动方向执行函数](#原生js根据滚动方向执行函数)
1. [数字操作](#数字操作)

    1. [科学计数法转换成字符串的数字](#原生js科学计数法转换成字符串的数字)
    1. [不同进制数互相转换](#原生js不同进制数互相转换)
    1. [选取范围内随机值](#原生js选取范围内随机值)
    1. [选取范围内多个随机值](#原生js选取范围内多个随机值)
    1. [阿拉伯数字转中文](#原生js阿拉伯数字转中文)
1. [字符串操作](#字符串操作)

    1. [转化为码元/码点、反转字符串、字符串长度、所占字节数](#原生js转化为码元码点反转字符串字符串长度所占字节数)
    1. [字符串匹配、替换](#原生js字符串匹配替换)
    1. [分割字符串](#原生js分割字符串)
    1. [数字增加分隔符](#原生js数字增加分隔符)
    1. [产生随机数](#原生js产生随机数)
    1. [判断版本号是否在某个版本区间（纯数字）](#原生js判断版本号是否在某个版本区间纯数字)
    1. [判断检索内容是否在被检索内容的分隔符间](#原生js判断检索内容是否在被检索内容的分隔符间)
    1. [格式化文件大小](#原生js格式化文件大小)
    1. [单词首字母大写](#原生js单词首字母大写)
    1. [文件扩展名/文件后缀](#原生js文件扩展名文件后缀)
1. [数组操作](#数组操作)

    1. [数组去重（项为对象）](#原生js数组去重项为对象)
    1. [数组去重](#数组去重)
    1. [数组删去某值](#数组删去某值)
    1. [数组的某项插入某位置](#数组的某项插入某位置)
    1. [声明某长度并设定值的数组](#声明某长度并设定值的数组)
1. [JSON数据处理](#json数据处理)

    1. [2个JSON对象的深比较，返回2个JSON的属性并集](#2个json对象的深比较返回2个json的属性并集)
1. [功能](#功能)

    1. [用请求图片作log统计](#原生js用请求图片作log统计)
    1. [验证邮箱有效性](#原生js验证邮箱有效性)
    1. [创建兼容的XHR对象](#原生js创建兼容的xhr对象)
    1. [动态添加脚本、样式](#原生js动态添加脚本样式)
    1. [获取星座](#原生js获取星座)
    1. [加入收藏夹](#原生js加入收藏夹)
    1. [从字符串中获取绝对路径](#原生js从字符串中获取绝对路径)
    1. [不传递请求头的Referrer进行跳转](#原生js不传递请求头的referrer进行跳转)
    1. [格式化接口返回的数据](#原生js格式化接口返回的数据)
    1. [判断是否支持WebP](#原生js判断是否支持webp)
    1. [执行方法的前/后进行开/关loading](#原生js执行方法的前后进行开关loading)
    1. [点击下载](#原生js点击下载)
    1. [写入剪切板](#原生js写入剪切板)
    1. [React组件业务类似Promise.all的效果](#react组件业务类似promiseall的效果)
    1. [判断是否有循环引用](#原生js判断是否有循环引用)
1. [DOM相关](#dom相关)

    1. [DOM展示或消失执行方法（IntersectionObserver）](#原生jsdom展示或消失执行方法intersectionobserver)
    1. [判断是否为`Node`、是否为`Element`](#原生js判断是否为node是否为element)
    1. [输入框光标位置的获取和设置](#原生js输入框光标位置的获取和设置)
    1. [文本选区覆盖某DOM的文本范围](#原生js文本选区覆盖某dom的文本范围)
    1. [针对WAP的阻止滚动冒泡（仅DOM）](#原生js针对wap的阻止滚动冒泡仅dom)
    1. [获取滚动条宽度（或高度）](#原生js获取滚动条宽度或高度)
    1. [展示页面帧数](#原生js展示页面帧数)
    1. [默认图组件](#react默认图组件)
    1. [溢出文本的省略](#原生js溢出文本的省略)
    1. [九宫格抽奖](#九宫格抽奖)
1. [任务执行](#任务执行)

    1. [sleep](#sleep)
    1. [轮询](#原生js轮询)
    1. [节流函数](#原生js节流函数)
    1. [用`setTimeout`模拟`setInterval`](#原生js用settimeout模拟setinterval)
    1. [`requestAnimationFrame`的递归](#原生jsrequestanimationframe的递归)
    1. [`requestAnimationFrame`模拟`setTimeout`和`setInterval`](#原生jsrequestanimationframe模拟settimeout和setinterval)
1. [算法思路](#算法思路)

    1. [判断对象是否为空](#原生js判断对象是否为空)
    1. [无缝轮播](#无缝轮播)
    1. [获取某一位的数字](#获取某一位的数字)
1. [Node.js相关](#nodejs相关)

    1. [确保文件夹存在](#确保文件夹存在)
1. [其他](#其他)

    1. [Office文件预览](#office文件预览)
1. <details>

    <summary>jQuery方法</summary>

    1. 延迟异步加载

        1. [滚动加载](#jquery滚动加载)
        1. [图片延时加载（lazyload）](#jquery图片延时加载lazyload)
    1. [节点跟随屏幕滚动而相对静止](#jquery节点跟随屏幕滚动而相对静止)
    1. [弹出toast](#jquery弹出toast)
    1. [全选、取消全选](#jquery全选取消全选)
    1. [点击指定区域以外执行函数](#jquery点击指定区域以外执行函数)
    1. [hover展示内容并且可跨越间隙到内容](#jquery-hover展示内容并且可跨越间隙到内容)
    1. [启动、暂停CSS动画](#jquery启动暂停css动画)
    1. [获取`HTTP response header`信息](#jquery获取http-response-header信息)
    1. [修复HTML标签`placeholder`属性无效](#jquery修复html标签placeholder属性无效)
    1. [模拟手机旋转（使页面都以「横屏」展示）](#jquery模拟手机旋转使页面都以横屏展示)

    >大部分情况下，jQuery内容适用于Zepto。
    </details>

---
## 根据UA或浏览器特性判断
>UA 和 `navigator.platform` 可能被精简或伪装。下面只按常见格式推测，判断能否调用某项 API 时，优先检测该功能。更全面的解析可用[bowser](https://github.com/lancedikson/bowser)。

### *原生JS*判断所在系统
```js
/**
 * 判断所在系统
 * @param {String} [ua = window.navigator.userAgent] - 用户代理
 * @param {String} [pf = window.navigator.platform] - 系统平台类型
 * @returns {String} os - 系统名：'iOS'|'Android'|'Windows Phone'|'macOS'|'Win2000'|'WinXP'|'Win2003'|'WinVista'|'Win7'|'Win10'|'Windows'|'Unix'|'Linux'
 */
function detectOS (ua = window.navigator.userAgent, pf = window.navigator.platform) {
  let os = ''

  if (/iPhone|iPad|iPod|iOS/.test(ua)) {    // iPadOS 使用桌面版 UA 时可能被识别为 macOS
    os = 'iOS'
  } else if (/Android/.test(ua)) {
    os = 'Android'
  } else if (/\bWindows Phone/.test(ua)) {
    os = 'Windows Phone'
  } else {
    if (pf === 'Mac68K' || pf === 'MacPPC' || pf === 'Macintosh' || pf === 'MacIntel') {    // pf.includes('Mac')
      os = 'macOS'
    } else if (pf === 'Win32' || pf === 'Windows') {
      if (/Windows NT 5\.0\b/.test(ua) || /Windows 2000/.test(ua)) {
        os = 'Win2000'
      } else if (/Windows NT 5\.1\b/.test(ua) || /Windows XP/.test(ua)) {
        os = 'WinXP'
      } else if (/Windows NT 5\.2\b/.test(ua) || /Windows 2003/.test(ua)) {
        os = 'Win2003'
      } else if (/Windows NT 6\.0\b/.test(ua) || /Windows Vista/.test(ua)) {
        os = 'WinVista'
      } else if (/Windows NT 6\.1\b/.test(ua) || /Windows 7/.test(ua)) {
        os = 'Win7'
      } else if (/Windows NT 10\.0\b/.test(ua) || /Windows 10/.test(ua)) {
        os = 'Win10' // 沿用旧分类。Windows 11 的 UA 也可能是 Windows NT 10.0
      } else {
        os = 'Windows'
      }
    } else if (pf === 'X11') {
      os = 'Unix'
    } else if (/Linux/.test(pf)) {
      os = 'Linux'
    }
  }

  return os
}
```
>旧项目常用 `/AppleWebKit.*Mobile/.test(navigator.userAgent)` 粗略判断移动端。做响应式布局优先看视口宽度，判断输入方式可用 `matchMedia("(pointer: coarse)")` 检测主要指针的精度。

### *原生JS*判断Android版本号
```js
function versionAndroid (ua = window.navigator.userAgent) {
  return ua.match(/\bAndroid\s+(\d+(?:\.\d+)*)/i)?.[1] || '';
}
```

### *原生JS*判断iOS版本号
```js
function versionIOS (ua = window.navigator.userAgent) {
  return ua.match(/\bCPU (?:iPhone )?OS (\d+(?:_\d+)*)/i)?.[1] || ''; // e.g. 17_4_1
}
```

### *原生JS*判断移动平台
```js
// 判断移动平台（微信、QQ、微博、QQ空间、UC浏览器）
function platform (ua = window.navigator.userAgent) {
  let platform

  if (/MicroMessenger/.test(ua)) {
    platform = 'wx'
  } else if (/QQ\//.test(ua)) {
    platform = 'qq'
  } else if (/\bWeibo|__weibo__\d/.test(ua)) {
    platform = 'weibo'
  } else if (/Qzone\//.test(ua)) {
    platform = 'qzone'
  } else if (/UCBrowser/.test(ua)) {
    platform = 'uc'
  } else {
    platform = 'other'
  }

  return platform
}
```

### *原生JS*判断ie6、7、8、9版本
>HTML条件注释法仅支持ie9-。

```js
/**
 * 判断ie6、7、8、9版本
 * @param {Number|String} [num] - ie版本号。可填6、7、8、9；若为空则只要是ie6~9则返回1
 * @returns {Number} - 0 或 1
 */
function isIE(num) {
    var dom = document.createElement('b');

    if (num != null && !/^[6-9]$/.test(String(num))) return 0;
    dom.innerHTML = '<!--[if IE' + (num == null ? '' : ' ' + num) + ']><i></i><![endif]-->';

    return dom.getElementsByTagName('i').length;
}
```

### *原生JS*判断ie所有版本
```js
/**
 * 判断ie所有版本
 * @returns {Number|Boolean} - IE 或旧版 Edge 的版本号，其他浏览器返回 false
 */
function detectIE() {
    var ua = window.navigator.userAgent;

    var msie = ua.indexOf('MSIE ');
    if (msie > 0) {

        /* ie10- 返回版本号 */
        return parseInt(ua.substring(msie + 5, ua.indexOf('.', msie)), 10);
    }

    var trident = ua.indexOf('Trident/');
    if (trident > 0) {
        var rv = ua.indexOf('rv:');

        /* ie11 返回版本号 */
        return parseInt(ua.substring(rv + 3, ua.indexOf('.', rv)), 10);
    }

    var edge = ua.indexOf('Edge/');
    if (edge > 0) {

        /* 旧版 EdgeHTML 浏览器，和 IE 是不同产品。Chromium 版 Edge 通常用 Edg/ */
        return parseInt(ua.substring(edge + 5, ua.indexOf('.', edge)), 10);
    }

    /* 其他浏览器 返回false */
    return false;
}
```

---
## `键-值`操作

### *原生JS*判断是否存在某cookie
>只检查当前文档能通过 `document.cookie` 读取的条目。`HttpOnly` 或不匹配当前域、路径的 cookie 读不到。

```js
function hasCookie (checkKey) {
  checkKey = checkKey.toString()

  var cookieArr = document.cookie.split(/;\s*/),
    tempArr, key, value

  for (var i = 0, len = cookieArr.length; i < len; i++) {
    if (cookieArr[i] !== '') {
      tempArr = cookieArr[i].split('=')
      key = tempArr.shift()
      value = tempArr.join('=')

      if (key === checkKey) {
        /* 操作value */

        return true
      }
    }
  }

  return false
}
```
>全面操作cookie：[js操作cookie](../废弃代码/README.md#原生js操作cookie)。

---
## 事件相关

### *原生JS*绑定、解绑事件
```js
var eventUtil = {

    /**
     * 绑定事件
     * @param {Object} dom - DOM对象
     * @param {String} type - 事件名
     * @param {Function} handle - 处理函数
     */
    addHandler: function (dom, type, handle) {
        if (typeof dom.addEventListener === 'function') {   /* DOM2级，除ie8- */
            dom.addEventListener(type, handle, false);
        } else if (dom.attachEvent) { /* 旧 IE */
            dom.attachEvent('on' + type, handle);   // 注意：传入的参数和this的兼容
        } else {    /* DOM0级，最早期的浏览器都支持 */
            dom['on' + type] = handle;
        }
    },

    /**
     * 解绑事件
     * @param {Object} dom - DOM对象
     * @param {String} type - 事件名
     * @param {Function} handle - 处理函数
     */
    removeHandler: function (dom, type, handle) {
        if (typeof dom.removeEventListener === 'function') {
            dom.removeEventListener(type, handle, false);
        } else if (dom.detachEvent) {
            dom.detachEvent('on' + type, handle);   // 注意：传入的参数和this的兼容
        } else if (dom['on' + type] === handle) {
            dom['on' + type] = null;
        }
    }
};
```

### *原生JS*、jQuery阻止冒泡和阻止浏览器默认行为
>`preventDefault()` 要在可取消的事件、非 `passive` 的监听器里使用。原生 `addEventListener` 回调里只写 `return false` 不起作用。

1. 阻止冒泡

    1. *原生JS*

        ```js
        function stopBubble(e) {
            if (e && e.stopPropagation) {
                e.stopPropagation();
            } else {
                window.event.cancelBubble = true;
            }
        }
        ```
    2. jQuery

        ```js
        $('...').on('...', function (e) {
            e.stopPropagation();
        });
        ```
2. 阻止默认行为

    1. *原生JS*

        ```js
        function stopDefault(e) {
            if (e && e.preventDefault) {
                e.preventDefault();
            } else {
                window.event.returnValue = false;
            }
        }
        ```
    2. jQuery

        ```js
        $('...').on('...', function (e) {
            e.preventDefault();
        });
        ```
3. 阻止冒泡 && 阻止默认行为

    1. *原生JS*

        ```js
        function returnFalse(e) {
            if (e && e.stopPropagation) {
                e.stopPropagation();
                e.preventDefault();
            } else {
                window.event.cancelBubble = true;
                window.event.returnValue = false;
            }
        }
        ```
    2. jQuery

        ```js
        $('...').on('...', function () {

            return false;
        });
        // 或简写：$('...').on('...', false);
        ```

### *原生JS*事件代理
```js
// dom 是列表容器，按钮里可能还有图标、文字等子元素
dom.addEventListener('click', function (e) {
  if (!(e.target instanceof Element)) return
  const button = e.target.closest('button[data-id]')
  if (!button || button === dom || !dom.contains(button)) return
  console.log(button.dataset.id)
})
```

### *原生JS*、jQuery实现判断按下具体某按键
1. `KeyboardEvent.key`

    >[MDN：KeyboardEvent.key values](https://developer.mozilla.org/zh-CN/docs/Web/API/UI_Events/Keyboard_event_key_values)、[W3C:KeyboardEvent.key](https://www.w3.org/TR/uievents-key/)。

    1. *原生JS*

        ```js
        function checkKey(e) {
            var event = e || window.event,
                key = event.key;

            if (key === 'Enter') {   /* 查询键值表 例：'Enter' -> 换行 */
                /* 具体操作... */

                /* 阻止冒泡&阻止默认行为 */
                if (e && e.stopPropagation) {
                    e.stopPropagation();
                    e.preventDefault();
                } else {
                    window.event.cancelBubble = true;
                    window.event.returnValue = false;
                }
            }
        }


        /* 使用测试 */
        eventUtil.addHandler(document.getElementById('test'), 'keydown', checkKey);  // 上面绑定事件
        ```
    2. jQuery

        ```js
        $(输入框选择器).on('keydown', function (e) {
            if (e.key === 'Enter') {   /* 查询键值表 例：'Enter' -> 换行 */
                /* 具体操作... */

                return false;   // 阻止冒泡&阻止默认行为
            }
        });
        ```
2. ~~`KeyboardEvent.which/keyCode/charCode`~~（已废弃）

    1. *原生JS*

        ```js
        function checkKeyCode(e) {
            var event = e || window.event,
                keyCode = event.keyCode || event.charCode;  /* 获取键值 */

            if (keyCode === 13) {   /* 查询键值表 例：13 -> 换行 */
                /* 具体操作... */

                /* 阻止冒泡&阻止默认行为 */
                if (e && e.stopPropagation) {
                    e.stopPropagation();
                    e.preventDefault();
                } else {
                    window.event.cancelBubble = true;
                    window.event.returnValue = false;
                }
            }
        }


        /* 使用测试 */
        eventUtil.addHandler(document.getElementById('test'), 'keydown', checkKeyCode);  // 上面绑定事件
        ```
    2. jQuery

        ```js
        $(输入框选择器).on('keydown', function (e) {
            if (e.which === 13) {   /* 查询键值表 例：13 -> 换行 */
                /* 具体操作... */

                return false;   // 阻止冒泡&阻止默认行为
            }
        });
        ```
>线上查询：[keycode.info](http://keycode.info/)。

### *原生JS*拖拽和放下
1. 按下（`mousedown`、`touchstart`）记录指针和元素各自的起点，绑上 `mousemove` 或 `touchmove`。
2. 拖动时更新元素位置。`元素新位置 = 元素起点 + 当前指针位置 - 指针起点`。
3. 在祖先节点监听 `mouseup`、`mouseleave` 或 `touchend`、`touchcancel`，结束时解绑移动事件。

>下面用定位元素的 `left`、`top` 控制位置，假设父容器就是 `offsetParent`，拖动元素没有外边距，拖动过程中容器尺寸不变。触屏示例按单指拖动处理。

1. PC端的鼠标事件

    ```js
    function Drag(dom, parentDom) {
        var maxX = Math.max(0, parentDom.clientWidth - dom.offsetWidth),
            maxY = Math.max(0, parentDom.clientHeight - dom.offsetHeight),
            domX, domY, beginX, beginY;

        /* 绑定事件 */
        function _addHandler(dom, type, handle) {
            if (typeof dom.addEventListener === 'function') {
                dom.addEventListener(type, handle, false);
            } else if (dom.attachEvent) {
                dom.attachEvent('on' + type, handle);
            } else {
                dom['on' + type] = handle;
            }
        }

        /* 解绑事件 */
        function _removeHandler(dom, type, handle) {
            if (typeof dom.removeEventListener === 'function') {
                dom.removeEventListener(type, handle, false);
            } else if (dom.detachEvent) {
                dom.detachEvent('on' + type, handle);
            } else {
                dom['on' + type] = null;
            }
        }

        /* 阻止冒泡&阻止默认行为 */
        function _returnFalse(e) {
            if (e && e.stopPropagation) {
                e.stopPropagation();
                e.preventDefault();
            } else {
                window.event.cancelBubble = true;
                window.event.returnValue = false;
            }
        }

        /* 拖拽开始 */
        function actBegin(e) {
            e = e || window.event;

            domX = dom.offsetLeft;
            domY = dom.offsetTop;

            beginX = e.clientX; // 或e.pageX/Y（ie不兼容）
            beginY = e.clientY;

            _addHandler(parentDom, 'mousemove', actMove);

            _returnFalse(e); // 阻止冒泡、阻止默认行为
        }

        /* 拖拽移动 */
        function actMove(e) {
            e = e || window.event;

            var finalX = e.clientX - beginX + domX,
                finalY = e.clientY - beginY + domY;

            if (finalX > maxX) {
                finalX = maxX;
            } else if (finalX < 0) {
                finalX = 0;
            }
            if (finalY > maxY) {
                finalY = maxY;
            } else if (finalY < 0) {
                finalY = 0;
            }

            /* 具体移动（使用left、top） */
            // requestAnimationFrame(function () {
                dom.style.left = finalX + 'px';
                dom.style.top = finalY + 'px';
            // });

            _returnFalse(e); // 阻止冒泡、阻止默认行为
        }

        /* 拖拽取消 */
        function cancel(e) {
            _removeHandler(parentDom, 'mousemove', actMove);

            _returnFalse(e); // 阻止冒泡、阻止默认行为
        }

        /* 绑定事件 */
        _addHandler(dom, 'mousedown', actBegin);
        _addHandler(parentDom, 'mouseup', cancel);
        _addHandler(parentDom, 'mouseleave', cancel);

        this.stop = function () {
            _removeHandler(dom, 'mousedown', actBegin);
            _removeHandler(parentDom, 'mouseup', cancel);
            _removeHandler(parentDom, 'mouseleave', cancel);
            _removeHandler(parentDom, 'mousemove', actMove);
        };
    }


    /* 使用测试 */
    var dom = document.getElementById('j-rect');
    var action = new Drag(dom, dom.offsetParent);

    // action.stop();
    ```

    [CodePen demo](https://codepen.io/realgeoffrey/pen/GVNPeN)
2. WAP端的touch事件

    ```js
    function Drag(dom, parentDom) {
        var maxX = Math.max(0, parentDom.clientWidth - dom.offsetWidth),
            maxY = Math.max(0, parentDom.clientHeight - dom.offsetHeight),
            domX, domY, beginX, beginY;

        /* 拖拽开始 */
        function actBegin(e) {
            domX = dom.offsetLeft;
            domY = dom.offsetTop;

            beginX = e.touches[0].pageX;
            beginY = e.touches[0].pageY;

            parentDom.addEventListener('touchmove', actMove, { passive: false });

            /* 阻止冒泡、阻止默认行为 */
            e.stopPropagation();
            e.preventDefault();
        }

        /* 拖拽移动 */
        function actMove(e) {
            var finalX = e.touches[0].pageX - beginX + domX,
                finalY = e.touches[0].pageY - beginY + domY;

            if (finalX > maxX) {
                finalX = maxX;
            } else if (finalX < 0) {
                finalX = 0;
            }
            if (finalY > maxY) {
                finalY = maxY;
            } else if (finalY < 0) {
                finalY = 0;
            }

            /* 具体移动（使用left、top） */
            requestAnimationFrame(function () {
                dom.style.left = finalX + 'px';
                dom.style.top = finalY + 'px';
            });

            /* 阻止冒泡、阻止默认行为 */
            e.stopPropagation();
            e.preventDefault();
        }

        /* 拖拽取消 */
        function cancel(e) {
            parentDom.removeEventListener('touchmove', actMove, false);

            /* 阻止冒泡、阻止默认行为 */
            e.stopPropagation();
            e.preventDefault();
        }

        /* 绑定事件 */
        dom.addEventListener('touchstart', actBegin, { passive: false });
        parentDom.addEventListener('touchend', cancel, false);
        parentDom.addEventListener('touchcancel', cancel, false);

        this.stop = function () {
            dom.removeEventListener('touchstart', actBegin, false);
            parentDom.removeEventListener('touchend', cancel, false);
            parentDom.removeEventListener('touchcancel', cancel, false);
            parentDom.removeEventListener('touchmove', actMove, false);
        };
    }


    /* 使用测试 */
    var dom = document.getElementById('j-rect');
    var action = new Drag(dom, dom.offsetParent);

    // action.stop();
    ```

### *原生JS*触摸屏模拟点击事件（消除「延时300毫秒后才触发click事件」，使点击事件提前触发）
```js
/* 旧版移动浏览器的兼容思路。普通按钮优先用 click，保留键盘操作，避免一次触摸重复触发 */

var start_x, start_y;

document.getElementById('...').addEventListener('touchstart', function (e) {
    start_x = e.changedTouches[0].clientX;
    start_y = e.changedTouches[0].clientY;
}, false);

document.getElementById('...').addEventListener('touchend', function (e) {
    var end_x = e.changedTouches[0].clientX,
        end_y = e.changedTouches[0].clientY;

    if (Math.abs(end_x - start_x) > 5 || Math.abs(end_y - start_y) > 5) {
        /* 触发滑动事件要做的事情（如：什么都不做） */
    } else {
        /* 触发点击事件要做的事情 */
    }
}, false);

/* 还要处理浏览器默认点击事件（如：`<a>`） */
```

### *原生JS*判断事件在浏览器是否存在
```js
/**
 * 判断DOM节点是否支持某事件
 * @param {String} eventName - 事件名
 * @param {Object} [element] - 用来检查的元素
 * @returns {Boolean} isSupported
 */
function isEventSupported(eventName, element) {
    var tagNames = {
            'select': 'input',
            'change': 'input',
            'submit': 'form',
            'reset': 'form',
            'error': 'img',
            'load': 'img',
            'abort': 'img'
        },
        isSupported;

    element = element || document.createElement(tagNames[eventName] || 'div');
    eventName = 'on' + eventName;

    isSupported = eventName in element;

    if (!isSupported) {
        if (!element.setAttribute) {    /* 若节点没有setAttribute方法，则改用div节点进行测试 */
            element = document.createElement('div');
        }
        if (element.setAttribute && element.removeAttribute) {
            element.setAttribute(eventName, '');
            isSupported = typeof element[eventName] === 'function';

            if (element[eventName] !== undefined) { /* 内存回收 */
                element[eventName] = undefined;
            }
            element.removeAttribute(eventName); /* 内存回收 */
        }
    }

    element = null; /* 内存回收 */

    return isSupported;
}
```

>更全面的性能监听：[stats.js](https://github.com/mrdoob/stats.js/)。

### *原生JS*根据滚动方向执行函数
```js
/**
 * 根据滚动方向执行对应的回调
 * @constructor
 * @param {object} [dom = window] - 监听滚动的DOM
 * @param {Function} [up] - 向上滚动的回调
 * @param {Function} [down] - 向下滚动的回调
 * @param {Function} [left] - 向左滚动的回调
 * @param {Function} [right] - 向右滚动的回调
 */
function ScrollDirection ({dom = window, up = () => {}, down = () => {}, left = () => {}, right = () => {}} = {}) {
  let beforeV // 垂直滚动高度
  let beforeH // 水平滚动高度
  if (dom === window) {
    beforeV = window.scrollY
    beforeH = window.scrollX
  } else {
    beforeV = dom.scrollTop
    beforeH = dom.scrollLeft
  }

  const handleScroll = () => {
    let afterV  // 垂直滚动高度
    let afterH  // 水平滚动高度
    if (dom === window) {
      afterV = window.scrollY
      afterH = window.scrollX
    } else {
      afterV = dom.scrollTop
      afterH = dom.scrollLeft
    }

    const gapV = afterV - beforeV
    const gapH = afterH - beforeH

    if (gapV > 0) {
      down()
    } else if (gapV < 0) {
      up()
    }

    if (gapH > 0) {
      right()
    } else if (gapH < 0) {
      left()
    }

    beforeV = afterV
    beforeH = afterH
  }

  dom.addEventListener('scroll', handleScroll, false)

  this.stop = () => {
    dom.removeEventListener('scroll', handleScroll, false)
  }
}


/* 使用测试 */
var a = new ScrollDirection({
  up: () => {console.log('up')},
  down: () => {console.log('down')},
  left: () => {console.log('left')},
  right: () => {console.log('right')}
})
var b = new ScrollDirection({
  dom: document.getElementById('j-div'), up: () => {console.log('dom up')}, down: () => {console.log('dom down')}
})

// a.stop()
// b.stop()
```

---
## 数字操作

### *原生JS*科学计数法转换成字符串的数字
>先去掉小数点，再按指数移动小数点的位置。只改变表示方式，无法恢复 `Number` 已丢失的精度。下面假设指数在合理范围内，避免生成过长的字符串。

```js
function eToString(number) {
    const str = String(number);
    const match = /^([+-]?)(\d+)(?:\.(\d*))?[eE]([+-]?\d+)$/.exec(str);
    if (!match) return str;

    const [, sign, integer, fraction = "", exponent] = match;
    const digits = integer + fraction;
    const point = integer.length + Number(exponent);
    if (point <= 0) return sign + "0." + "0".repeat(-point) + digits;
    if (point >= digits.length) return sign + digits + "0".repeat(point - digits.length);
    return sign + digits.slice(0, point) + "." + digits.slice(point);
}

console.assert(eToString(-1.2e-7) === "-0.00000012");
console.assert(eToString("12.3e-1") === "1.23");
console.assert(eToString("3.4e-0") === "3.4");
```

### *原生JS*不同进制数互相转换
```js
/**
 * 不同进制（2至36进制）换算（10个阿拉伯数字+26个字母）
 * @param {String} operand - 转换数（2进制仅使用0~1、8进制仅使用0~7、10进制仅使用0~9、16进制仅使用0~9和a~f，等）
 * @param {Number} fromRadix - 转换数的进制数（2~36）
 * @param {Number} toRadix - 结果的进制数
 * @returns {String|Boolean|Number} - 转换后的数值；进制数不在2~36：false；操作数与进制数不匹配：NaN
 */
function numConvert (operand, fromRadix, toRadix) {
  if (![fromRadix, toRadix].every(n => Number.isInteger(n) && n >= 2 && n <= 36)) return false
  if (typeof operand !== "string" || !/^[+-]?[0-9a-z]+$/i.test(operand)) return NaN

  // 整串 parseInt('102', 2) 只读到 '10' 就停了，所以逐位检查
  let value = 0n
  for (const char of operand.replace(/^[+-]/, '')) {
    const digit = parseInt(char, 36)
    if (digit >= fromRadix) return NaN
    value = value * BigInt(fromRadix) + BigInt(digit)
  }
  return (operand.startsWith('-') ? -value : value).toString(toRadix)
}

console.assert(numConvert('ff', 16, 2) === '11111111')
console.assert(Number.isNaN(numConvert('102', 2, 10)))
console.assert(Number.isNaN(numConvert('2', 2, 10)))
```

### *原生JS*选取范围内随机值
>可以直接用库：[chancejs](https://github.com/chancejs/chancejs)，e.g. `chance.integer({ min: -20, max: 20 })`、`chance.floating({ min: 0, max: 100, fixed: 8 })`。

>注意：
>
>以下针对一般大小的数值区间。先看随机数能否取到两端，再选取整方式。直接四舍五入，首尾两个整数分到的区间往往只有中间的一半。

```js
/**
 * 选取范围内随机值（仅整数）
 * @param {Number} min - 下限（或上限）
 * @param {Number} max - 上限（或下限）
 * @returns {Number} - 上下限区间内的随机值（闭区间，[下限, 上限]）
 */
function randomFrom(min, max) {
    if (min > max) [min, max] = [max, min];
    return Math.floor(Math.random() * (max - min + 1)) + min;
}
```
><details>
><summary><code>Math.random()</code>返回<code>[0,1)</code>。</summary>
>
>e.g. 想等概率取 `2、3、4`。先把 `[0, 1)` 乘 3 得 `[0, 3)`，向下取整得 `0、1、2`，再加 2 就行。乘的是整数个数 `max - min + 1`。
>
>假设别的语言给的随机数是 `r`，两端开闭不同，公式也要跟着变。
>
>- `[0, 1)` 或 `(0, 1)`，用 `Math.floor(r * (max - min + 1)) + min`。
>- `(0, 1]`，用 `Math.ceil(r * (max - min + 1) + min - 1)`。
>- `[0, 1]`，`Math.round(r * (max - min) + min)` 能覆盖两端，但通常不等概率。
></details>

```js
/**
 * 选取范围内的随机数（结果也可能是整数）
 * @param {Number} min - 下限（或上限）
 * @param {Number} max - 上限（或下限）
 * @returns {Number} - 理论区间 [下限, 上限)，浮点舍入时可能得到上限。两端相同时返回该值
 */
function randomFromDec(min, max) {
    if (min > max) [min, max] = [max, min];
    return Math.random() * (max - min) + min;
}
```

><details>
><summary>获取小数位</summary>
>
>```js
>// 获取小数位（小数点后数字个数）
>function getDecimalPlaces(num) {
>  const [mantissa, exponent = 0] = String(num).toLowerCase().split('e')
>  const digits = mantissa.split('.')[1]?.length ?? 0
>  return Math.max(0, digits - Number(exponent))
>}
>```
></details>

><details>
><summary>mock数值</summary>
>
>```js
>import Decimal from 'decimal.js'
>
>// 返回随机数，toDecimalPlaces 保留小数位数
>export function randomNum(num = 0, toDecimalPlaces = getDecimalPlaces(num)) {
>  return Decimal(randomFromDec(0, num)).toDecimalPlaces(toDecimalPlaces).toNumber()
>}
>// 获取小数位（小数点后数字个数）
>function getDecimalPlaces(num) {
>  const [mantissa, exponent = 0] = String(num).toLowerCase().split('e')
>  const digits = mantissa.split('.')[1]?.length ?? 0
>  return Math.max(0, digits - Number(exponent))
>}
>// 选取范围内随机值（仅小数）
>function randomFromDec(min, max) {
>  if (min > max) [min, max] = [max, min]
>  return Math.random() * (max - min) + min
>}
>```
></details>

### *原生JS*选取范围内多个随机值
>从整数区间里不放回地抽取，按升序返回。例子要先列出整个范围，适合较小的区间。

```js
/**
 * 选取范围内多个随机值
 * @param {Number} min - 下限（或上限）
 * @param {Number} max - 上限（或下限）
 * @param {Number} [num = 1] - 返回随机数的数量
 * @returns {Array|Boolean} - 上下限区间内的num个随机值组成的数组（闭区间，[下限, 上限]） 或 false（错误）
 */
function randomsFrom(min, max, num = 1) {
  if (![min, max, num].every(Number.isSafeInteger) || num <= 0) return false;
  if (min > max) [min, max] = [max, min];

  const count = max - min + 1;

  if (num > count || count > 0xffffffff) return false;
  const arr = Array.from({ length: count }, (_, index) => index + min);

  if (num === count) {
    return arr;
  } else {
    const outs = [];
    while (num > outs.length) {
      outs.push(...arr.splice(Math.floor(Math.random() * arr.length), 1));
    }
    return outs.sort((a, b) => a - b);
  }
}
```

### *原生JS*阿拉伯数字转中文
```js
function intToChinese(num = 0) {
  if (!Number.isSafeInteger(num)) throw new RangeError("请传入安全整数");
  if (num === 0) return "零";

  const digits = "零一二三四五六七八九";
  const units = ["", "十", "百", "千"];
  const groups = ["", "万", "亿", "万亿"];
  const str = String(Math.abs(num));
  let result = "";
  let needZero = false;

  // 从右往左每四位一组，再从最高组开始读
  for (let i = Math.floor((str.length - 1) / 4); i >= 0; i--) {
    const end = str.length - i * 4;
    const part = str.slice(Math.max(0, end - 4), end);
    if (Number(part) === 0) {
      needZero = true;
      continue;
    }

    for (let j = 0; j < part.length; j++) {
      const n = Number(part[j]);
      if (n === 0) {
        needZero = true;
      } else {
        if (needZero && result) result += "零";
        result += digits[n] + units[part.length - j - 1];
        needZero = false;
      }
    }
    result += groups[i];
    needZero = false; // 本组末尾的 0 不读
  }
  return (num < 0 ? "负" : "") + result.replace(/^一十/, "十");
}

console.assert(intToChinese(0) === "零");
console.assert(intToChinese(-12) === "负十二");
console.assert(intToChinese(10001) === "一万零一");
console.assert(intToChinese(100000001) === "一亿零一");
```

---
## 字符串操作

### *原生JS*转化为码元/码点、反转字符串、字符串长度、所占字节数
>Unicode 给字符编号。`\uXXXX` 写一个 UTF-16 码元，`\u{...}` 写一个码点。e.g. `'💩'.codePointAt(0)` 得 `128169`，大于 `0xffff`，要两个码元，所以 `'💩'.length === 2`。

1. 转化为UTF-16 escape（码元）序列

    ```js
    // 转化为 UTF-16 escape 序列
    function toUtf16Escape (words) {
      return Array.from({ length: words.length }, (_, i) => {
        return '\\u' + words.charCodeAt(i).toString(16).padStart(4, '0')
      }).join('')
    }


    /* 使用测试 */
    console.log(toUtf16Escape('💩'), toUtf16Escape('哈'), toUtf16Escape('©'), toUtf16Escape('𦤎'), toUtf16Escape('👩‍👩‍👧‍👦'))
    // => \ud83d\udca9 \u54c8 \u00a9 \ud85a\udd0e \ud83d\udc69\u200d\ud83d\udc69\u200d\ud83d\udc67\u200d\ud83d\udc66
    ```
2. 转化为Unicode code point escape（码点）序列

    ```js
    // 转化为 Unicode code point escape 序列
    function toCodePointEscape (words) {
      return [...words].map((word) => {
        return '\\u{' + word.codePointAt(0).toString(16) + '}'
      }).join('')
    }


    /* 使用测试 */
    console.log(toCodePointEscape('💩'), toCodePointEscape('哈'), toCodePointEscape('©'), toCodePointEscape('𦤎'), toCodePointEscape('👩‍👩‍👧‍👦'))
    // => \u{1f4a9} \u{54c8} \u{a9} \u{2690e} \u{1f469}\u{200d}\u{1f469}\u{200d}\u{1f467}\u{200d}\u{1f466}
    ```

3. 按code point反转字符串

    ```js
    // 按 code point 反转字符串
    function reverseWords (words) {
      return Array.from(words).reverse().join('')

      // 或：return [...words].reverse().join('');
    }


    /* 使用测试 */
    console.log(reverseWords('💩哈©👩‍👩‍👧‍👦𦤎')) // => 𦤎👦‍👧‍👩‍👩©哈💩
    ```

4. 按字素簇（grapheme cluster，接近用户感知的字符）反转字符串

    ```js
    // 按视觉字符反转字符串
    function reverseGraphemeWords (words) {
      return [...new Intl.Segmenter('zh', { granularity: 'grapheme' }).segment(words)]
        .map(({ segment }) => segment)
        .reverse()
        .join('')
    }


    /* 使用测试 */
    console.log(reverseGraphemeWords('💩哈©👩‍👩‍👧‍👦𦤎')) // => 𦤎👩‍👩‍👧‍👦©哈💩
    ```

5. 字符串的Unicode code point（码点）长度

    ```js
    // 字符串的Unicode code point（码点）长度（接近MySQL utf8mb4下`VARCHAR(M)`/`CHAR_LENGTH()`的字符数限制）
    function codePointLength (words) {
      return [...words].length
    }


    /* 使用测试 */
    console.log(codePointLength('💩哈©𦤎'))  // => 4
    console.log(codePointLength('👩‍👩‍👧‍👦'))      // => 7
    ```
6. 字符串的字素簇数量（不代表显示宽度）

    ```js
    function graphemeLength (words) {
      return [...new Intl.Segmenter('zh', { granularity: 'grapheme' }).segment(words)].length
    }


    /* 使用测试 */
    console.log(graphemeLength('💩哈©𦤎'))  // => 4
    console.log(graphemeLength('👩‍👩‍👧‍👦'))      // => 1
    ```
7. 所占字节数

    ```js
    /**
     * 所占字节数
     *
     * UTF-8 用一至四个字节表示一个 Unicode 标量值。D800~DFFF 是代理码点，不能单独编码为 UTF-8
     * 000000 - 00007F(128个代码)      0zzzzzzz(00-7F)                             一个字节
     * 000080 - 0007FF(1920个代码)     110yyyyy(C2-DF) 10zzzzzz(80-BF)             两个字节
     * 000800 - 00D7FF
     * 00E000 - 00FFFF(61440个代码)    1110xxxx(E0-EF) 10yyyyyy 10zzzzzz           三个字节
     * 010000 - 10FFFF(1048576个代码)  11110www(F0-F4) 10xxxxxx 10yyyyyy 10zzzzzz  四个字节
     *
     * UTF-16 在基本多文种平面内使用一个码元，补充平面使用一对代理码元。这里不计 BOM
     * 000000 - 00D7FF、00E000 - 00FFFF  两个字节
     * 010000 - 10FFFF  四个字节
     * e.g. <input maxlength="3">：字符是65535以内的占用1，超过65535占用2。因此可以输入上限：'aaa'、'哈哈哈'、'𦤎1'、'💩1'
     *
     * GBK风格近似长度：0~127编号是1个字节，其他UTF-16码元按2个字节计算（不等同于真实GBK/GB18030编码）
     *
     * @param {String} str
     * @param {String} [charset='gbk'] utf-8、utf-16；其他值按GBK风格近似长度计算
     * @return {Number}
     */
    function sizeofByte (str, charset = 'gbk') {
      const normalizedCharset = charset.toLowerCase()

      if (normalizedCharset === 'utf-8' || normalizedCharset === 'utf8') {
        return new TextEncoder().encode(str).length
      }

      if (normalizedCharset === 'utf-16' || normalizedCharset === 'utf16') {
        return str.length * 2
      }

      return str.replace(/[^\x00-\x7f]/g, 'aa').length
    }


    /* 使用测试 */
    console.log(sizeofByte('𦤎'), sizeofByte('💩'), sizeofByte('哈'), sizeofByte('©'), sizeofByte('👩‍👩‍👧‍👦')) // => 4 4 2 2 22
    ```

### *原生JS*字符串匹配、替换
```js
/**
 * 字符串匹配并替换一个字符串
 * @param {String} key - 被匹配内容
 * @param {String} sentence - 原始字符串
 * @param {String} prefix - 匹配处增加的前缀
 * @param {String} suffix - 匹配处增加的后缀
 * @param {String} [keyReplace = key] - 替换内容
 * @returns {String} - 匹配后的字符串
 */
function highlightWords ({ key, sentence, prefix = '', suffix = '', keyReplace = key }) {
  if (!key) return sentence
  // 只按字面量搜索。用回调返回替换内容，避免 $&、$' 等被二次解析
  return sentence.replaceAll(key, () => prefix + keyReplace + suffix)
}


/* 使用测试 */
highlightWords({
  key: 'abc',
  sentence: 'abc123aabbccabc123',
  prefix: '<span style="color: red;">',
  suffix: '</span>',
  keyReplace: '被选中'
})
```

### *原生JS*分割字符串
```js
/**
 * 按码点分割字符串，等价于 Array.from(str)。split("") 按 UTF-16 码元分割，会拆开代理对
 * @param  {String} str
 * @return {Array} resultArray - 分割字符串后的数组
 */
function split (str) {
  const resultArray = []

  for (let i = 0, len = str.length; i < len; i++) {
    if (str.codePointAt(i) <= 0xffff) {
      resultArray.push(str[i])
    } else {
      resultArray.push(str[i] + str[i + 1])
      i++
    }
  }

  return resultArray
}


/* 使用测试 */
console.log(split('💩1a💩哈。.↑'))  // => ["💩", "1", "a", "💩", "哈", "。", ".", "↑"]
```

### *原生JS*数字增加分隔符
```ts
// 每n位数添加一个分隔符
export function numberSeparator({
  num,
  gap = 3,
  separator = ","
}: {
  num: number;
  gap?: number;
  separator?: string;
}): string {
  if (!Number.isInteger(gap) || gap < 1) throw new RangeError("gap 必须是正整数");
  const strSplit = num.toString().split("."); // 假设 num 转成字符串后不使用科学计数法
  const integer = strSplit[0];
  const decimal = strSplit[1] ? `.${strSplit[1]}` : "";

  const reg = new RegExp(`\\B(?=(\\d{${gap}})+(?!\\d))`, "g");
  return integer.replace(reg, () => separator) + decimal;
}


/* 使用测试 */
numberSeparator({ num: 12345.123 })  // -> '12,345.123'
```

### *原生JS*产生随机数
>下面返回指定长度的随机字符串，用于模拟数据。`Math.random()` 不适合生成密码、令牌等安全敏感的值。

```js
/**
 * 随机数产生
 * @param {Number} length - 随机数长度
 * @param {String} [charset = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'] - 随机数的字符
 * @returns {String} - 随机数
 */
function random (length, charset = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789') {
  const chars = Array.from(charset)
  if (!Number.isInteger(length) || length < 0 || !chars.length) throw new RangeError("长度或字符集无效")
  return Array.from({ length }, () => {
    return chars[Math.floor(Math.random() * chars.length)]
  }).join('')
}
```

### *原生JS*判断版本号是否在某个版本区间（纯数字）
```js
/**
 * 判断版本号是否在某个版本区间（纯数字）
 * @param {Number|String} version - 判断的版本号
 * @param {Number|String} base - 版本区间或版本（如：123 或 123- 或 -123 或 123-456）
 * @param {String} [separator = '-'] - 版本区间
 * @returns {Boolean} - 是否在区间
 */
function isVersionIncluded (version, base, separator = '-') {
  version = String(version)
  base = String(base)

  if (!/^\d+$/.test(version) || !separator) return false
  const parts = base.split(separator)
  if (parts.length === 1) return version === base
  if (parts.length !== 2 || !parts.some(Boolean)) return false

  const [min, max] = parts
  if (!parts.every(part => part === '' || /^\d+$/.test(part))) return false
  const value = BigInt(version)
  return (!min || value >= BigInt(min)) && (!max || value <= BigInt(max))
}


/* 使用测试 */
console.log(isVersionIncluded(123, '123'), '=> true')
console.log(isVersionIncluded(123, '-22'), '=> false')
console.log(isVersionIncluded(123, '-222'), '=> true')
console.log(isVersionIncluded(123, '123-'), '=> true')
console.log(isVersionIncluded(123, '124-'), '=> false')
console.log(isVersionIncluded(123, '1-122'), '=> false')
console.log(isVersionIncluded(123, '123-200'), '=> true')
console.log(isVersionIncluded('asd', '123-200'), '=> false')
console.log(isVersionIncluded('1', '5-6'), '=> false')
console.log(isVersionIncluded('12px', '1-20'), '=> false')
```

### *原生JS*判断检索内容是否在被检索内容的分隔符间
```js
/**
 * 判断key是否存在以separator分割的str当中
 * @param {Number|String} key - 检索内容
 * @param {Number|String} str - 被检索内容
 * @param {String} [separator = '|'] - str的分隔符
 * @returns {Boolean} flag
 */
function isKeyInStr(key, str, separator) {
    separator = separator || '|';

    var flag = false,
        strArr, i;

    key = key.toString();
    str = str.toString();

    strArr = str.split(separator);

    for (i = 0; i < strArr.length; i++) {
        if (key === strArr[i]) {
            flag = true;

            break;
        }
    }

    return flag;
}


/* 使用测试 */
isKeyInStr('d','abc|d|efg123','|')  // -> true
```

### *原生JS*格式化文件大小
```js
/**
 * 格式化文件大小
 */
function fileSize (bytes = 0) {
  if (!Number.isSafeInteger(bytes) || bytes < 0) throw new RangeError("请传入非负的安全整数")
  if (bytes === 0) {
    return '0B'
  }

  const units = ['B', 'KiB', 'MiB', 'GiB', 'TiB', 'PiB'] // 每级相差 1024 倍
  const rate = 1024 // 换算关系
  const exponent = Math.min( // 所在单位
    Math.floor(Math.log(bytes) / Math.log(rate)),
    units.length - 1
  )
  let value = bytes / (rate ** exponent)  // 值

  // 精确位数
  value = (exponent === 0 || value >= 1000)
    ? Math.round(value)
    : value.toPrecision(3)

  return value + units[exponent]  // 值 + 单位
}


/* 使用测试 */
fileSize(1536) // '1.50KiB'
```

### *原生JS*单词首字母大写
```js
function upperCaseWord(str) {

    return str.replace(/\b[a-zA-Z]/g, function (match) {

        return match.toUpperCase();
    });
}
```

### *原生JS*文件扩展名/文件后缀
```js
/**
 * 返回文件扩展名/文件后缀（注意，没有进行 toLowerCase ）：简单实现Node.js的 path.extname，未处理非一般文件名的情况
 * @param {String} filename - 文件名字符串
 * @param {Boolean} [needSeparator = true] - 返回内容是否包含分隔符.
 * @returns {String} - 文件扩展名
 */
function getFileExtension(filename, needSeparator = true) {
  const firstDotIndex = filename.indexOf('.');
  const lastDotIndex = filename.lastIndexOf('.');

  if (filename === '..' || (filename.startsWith('.') && firstDotIndex === lastDotIndex) || firstDotIndex === -1) {
    // 处理特殊情况
    return '';
  }

  return filename.slice(needSeparator ? lastDotIndex : lastDotIndex + 1);
}


/* 使用测试 */
const path = require('node:path');
console.log(`期望输出："${path.extname('')}"。`, getFileExtension('') === path.extname(''));
console.log(`期望输出："${path.extname('.')}"。`, getFileExtension('.') === path.extname('.'));
console.log(`期望输出："${path.extname('ABC.')}"。`, getFileExtension('ABC.') === path.extname('ABC.'));
console.log(`期望输出："${path.extname('ABC')}"。`, getFileExtension('ABC') === path.extname('ABC'));
console.log(`期望输出："${path.extname('.ABC')}"。`, getFileExtension('.ABC') === path.extname('.ABC'));
console.log(`期望输出："${path.extname('1.ABC')}"。`, getFileExtension('1.ABC') === path.extname('1.ABC'));
console.log(`期望输出："${path.extname('1.2.3.a.b.ABC')}"。`, getFileExtension('1.2.3.a.b.ABC') === path.extname('1.2.3.a.b.ABC'));
console.log(`期望输出："${path.extname('.ABC.md')}"。`, getFileExtension('.ABC.md') === path.extname('.ABC.md'));
```

---
## 数组操作

### *原生JS*数组去重（项为对象）
```js
/**
 * 获取对象指定深度属性（https://lodash.com/docs#get）
 * @param {Object} source - 要处理的对象
 * @param {Array} path - 路径深度
 * @returns result - 属性值
 */
function get(source, path) {
  let result = source;
  for (const key of path) {
    if (result != null && Object.hasOwn(result, key)) {
      result = result[key];
    } else {
      return undefined;
    }
  }
  return result;
}

/**
 * 数组去重（项为对象）
 * @param {Array} arr - 要处理的数组
 * @param {Array} path - 路径深度
 * @returns 去重后的数组
 */
function deduplicateArray (arr, path = []) {
  if (path.length > 0) {
    const seen = new Set(); // 缺少路径的项按 undefined 去重，只保留第一个
    return arr.filter((data) => {
      const id = get(data, path);
      if (seen.has(id)) {
        return false;
      } else {
        seen.add(id);
        return true;
      }
    });
  } else {
    return Array.from(new Set(arr));
  }
}


/* 使用测试 */
deduplicateArray( // [id从1到4的对象]
  [
    { id: 1, text: "aaaaa" },
    { id: 2, text: "bbbb" },
    { id: 3, text: "cccc" },
    { id: 1, text: "dddd" },
    { id: 4, text: "eeee" }
  ],
  ["id"]
);
deduplicateArray([1, 2, 3, 1, 4]);    // [1, 2, 3, 4]
```

### 数组去重
>来自：[JavaScript 数组去重](https://github.com/hanzichi/underscore-analysis/issues/9)。下面各方法对 `NaN` 的处理不同。`indexOf(NaN)` 总返回 `-1`，第一种 `filter` 写法会把所有 `NaN` 去掉。用 `===` 两两比较则会保留多个 `NaN`，用 `Set` 会留下一个。

1. **留第一次**。新数组里还没有这项才放进去。e.g. `[1, 2, 1]` 得 `[1, 2]`。

    1. 使用`Array.prototype.indexOf`、`Array.prototype.filter`

        ```js
        function uniqueArr (arr) {
          return arr.filter((item, index, array) => array.indexOf(item) === index)
        }
        ```
    2. 不使用~~Array.prototype.indexOf~~、~~Array.prototype.filter~~

        ```js
        function uniqueArr(arr) {
            var newArr = [],
                i, j, iLen, jLen, item;

            for (i = 0, iLen = arr.length; i < iLen; i++) {
                item = arr[i];

                for (j = 0, jLen = newArr.length; j < jLen; j++) {
                    if (newArr[j] === item) {
                        break;
                    }
                }

                if (j === jLen) {
                    newArr.push(item);
                }
            }

            return newArr;
        }
        ```
    >时间复杂度：O(n^2)。
2. **留最后一次**。后面还有相同的值就跳过当前项。e.g. `[1, 2, 1]` 得 `[2, 1]`。

    ```js
    function uniqueArr(arr) {
        var newArr = [],
            len = arr.length,
            i, j;

        for (i = 0; i < len; i++) {
            for (j = i + 1; j < len; j++) {
                if (arr[i] === arr[j]) {    // 若发现相同元素，则i自增并且进入下一个数的循环比较
                    i += 1;
                    j = i;
                }
            }

            newArr.push(arr[i]);
        }

        return newArr;
    }
    ```
    >时间复杂度：O(n^2)。
3. **先排序**。复制后排序，第一项留下，后面只留和前一项不同的值。前提是排序能把相同值排到一起，必要时自己写比较函数。

    ```js
    function uniqueArr (arr) {
      return arr.concat().sort().filter((item, index, array) => !index || item !== array[index - 1])
    }
    ```
    >时间复杂度：O(n) + 数组排序。
4. 用对象（哈希表）去重。适合同一类型的数字或字符串，混用时 `1` 和 `"1"` 都变成键 `"1"`。

    ```js
    function uniqueArr (arr) {
      const obj = Object.create(null)

      return arr.filter((item) => Object.hasOwn(obj, item) ? false : (obj[item] = true))
    }
    ```
    >时间复杂度：O(n)。
5. ES6的`Set`

    ```js
    function uniqueArr(arr) {
        return Array.from(new Set(arr));
        // 或：return [...new Set(arr)];
    }
    ```

### 数组删去某值
1. 使用`Array.prototype.splice`：

    ```js
    function reduceArr(arr, delValue) {
        arr = arr.slice();

        // 从后往前删除，避免漏掉相邻项。删除 undefined 时也不会读到数组末尾之外
        for (var i = arr.length - 1; i >= 0; i--) {
            if (arr[i] === delValue) {
                arr.splice(i, 1);
            }
        }

        return arr;
    }
    ```
2. 使用新数组保存：

    ```js
    function reduceArr(arr, delValue) {
        var newArr = [],
            i, len;

        for (i = 0, len = arr.length; i < len; i++) {
            if (arr[i] !== delValue) {
                newArr.push(arr[i]);
            }
        }

        return newArr;
    }
    ```
3. 使用`Array.prototype.filter`（数组空位不遍历）：

    ```js
    function reduceArr (arr, delValue) {
      return arr.filter((value) => value !== delValue)
    }
    ```
4. leetcode解法：[移除元素](../../数据结构与算法/LeetCode记录/README.md#移除元素)

### 数组的某项插入某位置
```js
/**
 * 移动数组的项，从一个位置插入至另一个位置（不是调换位置）
 * @param {Array} arr - 数组
 * @param {Number} from - 原数组起始位置
 * @param {Number} to - 原数组插入位置
 * @param {Boolean} [isLeft = false] - 是否插入左边（默认：插入右边）
 * @returns {Array} arr - 移动元素后的数组
 */
function switchArr ({ arr, from, to, isLeft = false }) {
  arr = arr.slice()

  if (isLeft) {
    if (from < to - 1) {
      arr.splice(to - 1, 0, ...arr.splice(from, 1))
    } else if (from >= to + 1) {
      arr.splice(to, 0, ...arr.splice(from, 1))
    }
  } else {
    if (from > to + 1) {
      arr.splice(to + 1, 0, ...arr.splice(from, 1))
    } else if (from < to) {
      arr.splice(to, 0, ...arr.splice(from, 1))
    }
  }

  return arr
}
```

### 声明某长度并设定值的数组
>e.g. 声明arr：长度为n，值为下标（或某固定值）。`new Array(n)` 只有空位，直接 `.map` 不会执行回调。一般用 `Array.from({ length: n }, (_, i) => i)`。填固定值可用 `fill`，传对象时每一项会共用同一个对象

1. 直接创建并循环赋值

    1. 字面量

        ```js
        var n = 55;

        var arr = [],
            i;

        for (i = 0; i < n; i++) {
            arr[i] = i;
        }
        ```
    2. `Array`构造函数：

        ```js
        var n = 55;

        var arr = new Array(n),
            i, len;

        for (i = 0, len = arr.length; i < len; i++) {
            arr[i] = i;
        }
        ```
2. `Array.prototype.map`赋值

    1. `Array.apply`、`Array`构造函数：

        ```js
        var n = 55

        var arr = Array.apply(null, new Array(n)).map((item, index) => index)
        ```
    2. `Array`构造函数、`join`、`split`：

        ```js
        var n = 55

        var arr = new Array(n + 1).join().split('').map((item, index) => index)
        ```
    3. `Object.keys`、`Array`构造函数、`toString`、`split`：

        ```js
        var n = 55

        var arr = Object.keys(new Array(n + 1).toString().split('')).map((item, index) => index)
        ```
3. ES6的`Array.from`

    ```js
    var n = 55

    var arr = Array.from({ length: n }, (value, index) => index)
    ```
4. 长度短、值固定时直接写数组字面量。

---
## JSON数据处理

### 2个JSON对象的深比较，返回2个JSON的属性并集
>这里只处理[JSON](../../前端内容/基础知识.md#json)，不用兼容 JS 的所有数据类型和循环引用。

1. 若一方缺少属性，直接标记不同，不再深入另一方的子属性。

    ```js
    // 2个JSON对象的深比较，返回2个JSON的属性并集，属性值相同的返回 theSameFlag，不相同的返回 differentFlag（一方缺失属性的直接返回 differentFlag）
    function diffJSON1(obj1, obj2, theSameFlag = true, differentFlag = false) {
      // 【性能优化】如果引用相同 或 基本数据类型完全相等，直接返回 theSameFlag
      if (Object.is(obj1, obj2)) return theSameFlag;

      // 如果有一方不是对象/数组（基本数据类型），因为上面已经做过相等比较了，走到这里必然是不相等的，直接返回 differentFlag
      if (!isObject(obj1) || !isObject(obj2)) {
        return differentFlag;
      }

      // 【边界优化】如果一个是数组，一个是纯对象，类型不匹配，直接返回 differentFlag，没必要再去对比里面的 key
      if (Array.isArray(obj1) !== Array.isArray(obj2)) {
        return differentFlag;
      }

      // 初始化容器（此时 obj1 和 obj2 类型必定一致，要么都是数组，要么都是对象）
      const result = Array.isArray(obj1) ? [] : Object.create(null); // 也能保存名为 __proto__ 的键

      // 获取 keys/index 的并集
      const keys = new Set([...Object.keys(obj1), ...Object.keys(obj2)]);

      // 递归
      keys.forEach((key) => {
        result[key] = Object.hasOwn(obj1, key) && Object.hasOwn(obj2, key)
          ? diffJSON1(obj1[key], obj2[key], theSameFlag, differentFlag)
          : differentFlag;
      });

      return result;
    }
    // 判断是否为非null的对象或数组
    function isObject(val) {
      return val !== null && typeof val === "object";
    }
    ```
2. 严格保留并集结构（对象合并属性，数组按最大长度补全结构，若一方有值，则继续深入分析）

    ```js
    // 2个JSON对象的深比较，返回2个JSON的属性并集，属性值相同的返回 theSameFlag，不相同的返回 differentFlag。（严格保留并集结构。若对象和数组对比时，则都作为对象；若数据值不同时，则保留的优先级：对象>数组>基本数据类型）
    function diffJSON2(obj1, obj2, theSameFlag = true, differentFlag = false) {
      // 同一个对象也继续展开，避免丢失子属性

      const isObj1 = isObject(obj1);
      const isObj2 = isObject(obj2);

      // 2. 只有两边都是原始值时才直接比较
      if (!isObj1 && !isObj2) return Object.is(obj1, obj2) ? theSameFlag : differentFlag;

      // 3. 【容器类型推断】决定当前层级是数组还是对象
      let isArrayResult = false;
      if (isObj1 && isObj2) {
        isArrayResult = Array.isArray(obj1) && Array.isArray(obj2);
      } else {
        // 单边缺失时，跟随存在的那个数据的结构
        isArrayResult = isObj1 ? Array.isArray(obj1) : Array.isArray(obj2);
      }

      // 4. 【结构补全核心】如果一方缺失，强行塞入空对象或空数组，以保证提取 keys 时不会报错，且能继续递归
      const safeObj1 = isObj1 ? obj1 : isArrayResult ? [] : {};
      const safeObj2 = isObj2 ? obj2 : isArrayResult ? [] : {};

      const result = isArrayResult ? [] : Object.create(null);

      // 5. 【获取并集】对象获取属性并集，数组获取最大索引并集（`{0:'',1:''}`与`['','']`算等价）
      const keys = new Set([...Object.keys(safeObj1), ...Object.keys(safeObj2)]);

      // 6. 递归
      keys.forEach((key) => {
        const left = Object.hasOwn(safeObj1, key) ? safeObj1[key] : undefined;
        const right = Object.hasOwn(safeObj2, key) ? safeObj2[key] : undefined;
        result[key] = diffJSON2(left, right, theSameFlag, differentFlag);
      });

      return result;
    }
    // 判断是否为非null的对象或数组
    function isObject(val) {
      return val !== null && typeof val === "object";
    }
    ```

```js
// 测试数据
const json1 = {
  a: "a",
  b: "b",
  d: [1, 2, 3],
  e: { 0: 1, 1: 2, 2: 3 },
  f: [
    1,
    2,
    3,
    { g: [1, 2, 3] },
    {
      g2: {
        0: 1,
        1: 2,
        2: 3,
        a: 1,
        b: 2,
        c: { g4: { 0: 1, 1: 2, 2: 3 } },
      },
    },
  ],
  h: { a: 1, b: 2, c: 3 },
  i: 1,
};

const json2 = {
  a: "a",
  c: "c",
  d: { 0: 1, 1: 2, 2: 3 },
  e: [1, 2, 3],
  f: {
    0: 1,
    1: 2,
    2: 3,
    3: { g: { 0: 1, 1: 2, 2: 3 } },
    4: { g2: [1, { g3: { 0: 1, 1: 2, 2: 3, a: 1, b: 2, c: 3 } }] },
  },
  h: 1,
  i: { a: 1, b: 2, c: 3 },
};
```

---
## 功能

### *原生JS*用请求图片作log统计
```js
var sendLog = (function () {
    if (typeof Date.now !== 'function') {
        Date.now = function () {
            return new Date().getTime();
        };
    }

    var _unique = (function () {    /* 产生唯一标识 */
        var time = Date.now() + '_',
            i = 0;

        return function () {
            i += 1;

            return time + (i - 1); // 保留字符串拼接。time + i - 1 会把带下划线的字符串转成 NaN
        }
    }());

    var run = function (url) {
        var data = window['imgLogData'] || (window['imgLogData'] = {}),
            img = new Image(),
            uid = _unique();

        data[uid] = img;    // 防止img被垃圾处理

        img.onload = img.onerror = function () {    /* 成功或失败后销毁对象 */
            img.onload = img.onerror = null;
            img = null;
            delete data[uid];
        };

        var target = new URL(url, document.baseURI);
        target.searchParams.set('_cache', uid); // 同时处理已有查询参数和 hash
        img.src = target.href;
    };

    return run;
}());


/* 使用测试 */
sendLog('统计url');
```

### *原生JS*验证邮箱有效性
>来自：[Stack Overflow: Validate email address in JavaScript?](http://stackoverflow.com/questions/46155/validate-email-address-in-javascript#answer-46181)。

```js
function validateEmail(email) {

    return /^(([^<>()[\]\\.,;:\s@\"]+(\.[^<>()[\]\\.,;:\s@\"]+)*)|(\".+\"))@((\[[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\])|(([a-zA-Z\-0-9]+\.)+[a-zA-Z]{2,}))$/.test(email);
}
```

>正则只能初步核对格式，不能证明邮箱存在或收件人有权使用。需要确认时，通过验证邮件完成。

>匹配中国大陆手机号码的正则表达式：[ChinaMobilePhoneNumberRegex](https://github.com/VincentSit/ChinaMobilePhoneNumberRegex)。

### *原生JS*创建兼容的XHR对象
>现代浏览器直接用 `new XMLHttpRequest()`。下面的 ActiveX 分支是旧版 IE 的兼容写法。

```js
function createXHR() {
    if (typeof XMLHttpRequest !== 'undefined') {    // ie7+和其他浏览器

        return new XMLHttpRequest();
    } else if (typeof ActiveXObject !== 'undefined') {
        if (typeof createXHR.activeXString !== 'string') {
            var versions = ['MSXML2.XMLHttp.6.0', 'MSXML2.XMLHttp.3.0', 'MSXML2.XMLHttp'],
                i, len;

            for (i = 0, len = versions.length; i < len; i++) {
                try {
                    new ActiveXObject(versions[i]);
                    createXHR.activeXString = versions[i];
                    break;
                } catch (e) {
                    // 跳过
                }
            }
        }

        return new ActiveXObject(createXHR.activeXString);   // 返回ActiveXObject对象
    } else {// 全部不支持，抛出错误
        throw new Error('don\'t support XMLHttpRequest');
    }
}


/* 使用测试 */
var xhr = createXHR();

xhr.onreadystatechange = function () {  // 或DOM2级、ie事件绑定方式
    if (xhr.readyState === 4) {
        console.log(xhr.getResponseHeader('Content-Type'), xhr.getAllResponseHeaders());

        if ((xhr.status >= 200 && xhr.status < 300) || xhr.status === 304) {
            console.log(xhr.responseText);
        } else {
            console.log('请求失败：' + xhr.status);
        }

        // xhr.abort();
        // xhr = null;
    }
};
xhr.open('GET', './data.json', true);
xhr.setRequestHeader('Accept', 'application/json');
xhr.send(null);
```

### *原生JS*动态添加脚本、样式
1. 动态添加脚本

    1. 异步（JS文件地址）

        1. 创建 `<script>` 并指定 `src`。JSONP 也会这样加载脚本，还需要和服务端约定回调。

            >动态插入的外部经典脚本默认异步。插入前设 `dom.async = false`，脚本会按添加顺序执行。`dom.defer` 仍是 `false`，也不会等 DOM 解析完。

            ```js
            const newScript = document.createElement('script')
            const appendPlace = document.getElementsByTagName('body')[0] || document.getElementsByTagName('head')[0]

            newScript.src = 'JS文件地址'

            appendPlace.appendChild(newScript)
            ```

        2. <details>

            <summary>（文档未加载完成时）直接<code>document.write</code></summary>

            >加载完成后再调 `document.write`，可能隐式调用 `document.open`，清空当前文档。

            ```js
            document.write('<script src="JS文件地址"><\/script>');
            ```
            </details>
    2. 同步（JS代码文本）

        >没写 `src` 的经典脚本，设置 `text` 后插入页面就执行。它是单独一段脚本，不能直接读当前函数的局部变量。jQuery 的 AJAX 加载脚本也用过这种方式。

        ```js
        var newScript = document.createElement('script')
        var appendPlace = document.getElementsByTagName('body')[0] || document.getElementsByTagName('head')[0]

        try {
            newScript.appendChild(document.createTextNode('JS代码文本'))
        } catch (e) {
            newScript.text = 'JS代码文本'  // ie8-，Safari老版本
        }

        appendPlace.appendChild(newScript)  // 在页面的全局环境中同步执行经典脚本，仍受 CSP 限制

        // 上面代码同步执行完毕再执行下面的代码
        ```

        - <details>

            <summary>旧写法（同步 XHR 会阻塞主线程，已不推荐）</summary>

            ```js
            /**
             * 同步加载JS脚本
             * @param {String} url - JS文件的相对路径或绝对路径
             * @returns {Boolean} - 是否加载成功
             */
            function syncLoadJS(url) {
              var xmlHttp, appendPlace, newScript;

              if (window.ActiveXObject) {
                /* ie */
                try {
                  xmlHttp = new ActiveXObject("Msxml2.XMLHTTP");
                } catch (e) {
                  xmlHttp = new ActiveXObject("Microsoft.XMLHTTP");
                }
              } else if (window.XMLHttpRequest) {
                xmlHttp = new XMLHttpRequest();
              }

              xmlHttp.open("GET", url, false); // 采用同步加载
              xmlHttp.send(null); // 同步请求，网络错误可能直接抛出异常

              /* 4 表示请求结束，仍要检查响应状态 */
              if (xmlHttp.readyState === 4) {
                /* status 为 0 也可能是请求失败，304 没有新的响应体 */
                if (xmlHttp.status >= 200 && xmlHttp.status < 300 && xmlHttp.responseText) {
                  newScript = document.createElement("script");
                  appendPlace = document.getElementsByTagName("body")[0] || document.getElementsByTagName("head")[0];

                  try {
                    newScript.appendChild(document.createTextNode(xmlHttp.responseText));
                  } catch (e) {
                    newScript.text = xmlHttp.responseText;
                  }

                  appendPlace.appendChild(newScript);

                  return true;
                } else {
                  return false;
                }
              } else {
                return false;
              }
            }
            ```
            </details>
2. 动态添加样式

    >增删 `<style>`、`<link>` 和行内样式都会影响 CSSOM，进而影响渲染。

    1. 添加`<style>`

        ```js
        var newStyle = document.createElement('style');

        newStyle.type = 'text/css';

        try {
            newStyle.appendChild(document.createTextNode('CSS代码文本'));
        }
        catch (e) {
            newStyle.styleSheet.cssText = 'CSS代码文本';  // ie
        }

        document.getElementsByTagName('head')[0].appendChild(newStyle);
        ```
    2. 添加`<link>`

        >通常将样式表的 `<link>` 添加到 `<head>`。依赖样式加载结果时，插入前先绑定 `load` 和 `error` 事件。

        ```js
        var newLink = document.createElement('link');

        newLink.rel = 'styleSheet';
        newLink.type = 'text/css';

        newLink.href = 'CSS文件地址';

        document.getElementsByTagName('head')[0].appendChild(newLink);
        ```
    3. 添加`style`内嵌样式

        ```js
        var oneDom = document.getElementById('节点id');

        oneDom.style.cssText += '; background-color: yellow;'
        ```

    >`<style>` 里写完整规则，如 `div { background-color: yellow; }`。行内 `style.cssText` 只写声明，不带选择器和花括号。

### *原生JS*获取星座
```js
/**
 * 获取星座
 * @param {String|Number} birthday - 年月日（8位，如：'19900220'或19900220） 或 空字符串
 * @returns {String} constellation - 星座 或 空字符串
 */
function getConstellation (birthday) {
  birthday = birthday.toString()

  var constellation = ''

  if (/^\d{8}$/.test(birthday)) {
    var month = birthday.slice(4, 6)
    var day = birthday.slice(6, 8)
    const date = new Date(birthday.slice(0, 4) + '-' + month + '-' + day + 'T00:00:00Z')
    if (Number.isNaN(date.getTime()) || date.getUTCDate() !== Number(day)) return ''
    var conStr = '摩羯水瓶双鱼白羊金牛双子巨蟹狮子处女天秤天蝎射手摩羯'
    var dayArr = [20, 19, 21, 20, 21, 22, 23, 23, 23, 24, 23, 22]

    constellation = conStr.substr(month * 2 - (day < dayArr[month - 1] ? 2 : 0), 2)

    if (constellation) {
      constellation += '座'
    }
  }

  return constellation
}
```

>月份格式化为英文缩写：
>
>```js
>/**
> * 月份格式化
> * @param {Number} month - 月份编号：0：1月、11：12月
> * @returns {String} - 月份英文缩写
> */
>function monthFormat (month) {
>  const monthArr = ['Jan.', 'Feb.', 'Mar.', 'Apr.', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']
>  return monthArr[month]
>}
>
>
>/* 使用测试 */
>monthFormat(new Date().getMonth())
>```

### *原生JS*加入收藏夹
>下面保留旧浏览器写法。现代桌面浏览器通常需要用户自己按 Ctrl+D 或 Command+D 添加书签。

```js
function addFavorite(url, title) {  /* url必须带有协议头 */
    if (window.external && 'addFavorite' in window.external) {
        window.external.addFavorite(url, title);
    } else if (window.sidebar && window.sidebar.addPanel) {
        window.sidebar.addPanel(url, title);
    } else if (window.opera && window.print) {
        this.title = title;
        return true;
    } else {
        alert('加入收藏失败，请使用 ' + (navigator.userAgent.toLowerCase().indexOf('mac') !== -1 ? 'Command/Cmd' : 'Ctrl') + ' + D 进行添加。');
    }
}


/* 使用测试 */
addFavorite(window.location.href, '收藏名字');
```

### *原生JS*从字符串中获取绝对路径
>现代浏览器可直接用 `new URL(url, document.baseURI).href`。`document.baseURI` 会考虑文档里的 `<base href>`。

```js
function getAbsoluteUrl(url) {
    var domA;

    if (typeof url === 'undefined') {

        return window.location.href;
    } else {
        domA = document.createElement('a');
        domA.href = url;

        return domA.href;
    }
}
```

### *原生JS*不传递请求头的Referrer进行跳转
>HTTP 请求头的拼法是 `Referer`。直接跳转可用 `<a href="目标地址" rel="noreferrer">打开</a>`。要新开窗口，增加 `target="_blank"`，`noreferrer` 同时具有 `noopener` 的效果。以下假设目标地址可信，并在用户点击时调用。

```js
// 不发送referrer的当前页面跳转
function noreferrerOpen (link) {
  const linkElement = document.createElement('a')
  linkElement.href = link
  linkElement.rel = 'noreferrer'
  linkElement.target = '_self'
  linkElement.click()
}


// 不发送referrer的新窗口打开
function noreferrerOpenNew (link) {
  // 浏览器可能阻止弹窗。noreferrer 会断开 opener，不能依赖返回值操作新窗口
  window.open(link, '_blank', 'noreferrer')
}
```

### *原生JS*格式化接口返回的数据
根据业务要求进行：数据结构转化（如：提取属性）、数据填补默认字段。

1. 数据结构转化

    ```js
    // 按keyName提取
    function groupArrayByKey(arr, keyName) {
      return arr.reduce((acc, current) => {
        if (!acc[current[keyName]]) {
          acc[current[keyName]] = [];
        }
        acc[current[keyName]].push(current);
        return acc;
      }, Object.create(null)); // 分组名也可能叫 constructor
    }


    /* 使用测试 */
    groupArrayByKey(
      [
        { classId: "1", name: "张三", age: 16 },
        { classId: "1", name: "李四", age: 15 },
        { classId: "2", name: "王五", age: 16 },
        { classId: "3", name: "赵六", age: 15 },
        { classId: "2", name: "孔七", age: 16 },
      ],
      "classId",
    )
    console.assert(groupArrayByKey([{ classId: "constructor" }], "classId").constructor.length === 1)
    console.assert(Object.keys(groupArrayByKey([], "classId")).length === 0)
    ```
2. 数据填补默认字段

    下面假设每项都是普通对象，直接修改原对象，只给缺失或值为 `undefined` 的字段补默认值。默认值是对象时，各项会共用它。

    ```js
    /**
     * 每项都添加 键-值（默认值）
     * @param {Array|Object} data - 要处理的数据
     * @param {Object} [params = {}] - 要添加的键-值的对象。键是要添加的键，值是添加键的默认值
     * @returns {Array|Object} 处理好的数据
     */
    function formatData(data, params = {}) {
      if (isObjEmpty(params)) {
        return data;
      }

      // 是数组
      if (Array.isArray(data)) {
        return data.map((item) => {
          // 需要添加键-值
          for (let [key, value] of Object.entries(params)) {
            if (typeof item[key] === "undefined") {
              item[key] = value;
            }
          }

          return item;
        });
      }
      // 是对象
      else {
        // 需要添加键-值
        for (let [key, value] of Object.entries(params)) {
          if (typeof data[key] === "undefined") {
            data[key] = value;
          }
        }

        return data;
      }
    }

    // 是否是空对象
    const isObjEmpty = (obj) => {
      if (obj !== Object(obj)) {    /* 参数不是对象 */
        throw new TypeError("参数不是对象");
      } else if (typeof Object.keys === "function") {
        return Object.keys(obj).length === 0;
      } else {                      /* 兼容性，ie9- */
        for (let one in obj) {
          if (Object.prototype.hasOwnProperty.call(obj, one)) {
            return false;
          }
        }
        return true;
      }
    };


    /* 使用测试 */
    formatData(
      [{}, { 参数1: "有值" }],
      { 参数1: "默认值", 参数2: false, 参数3: { a: "默认值" } }
    )
    formatData(
      { 参数1: "有值" },
      { 参数1: "默认值", 参数2: false, 参数3: { a: "默认值" } }
    )
    ```

### *原生JS*判断是否支持WebP
1. 同步判断 Canvas 能否导出 WebP

    ```js
    function checkWebp () { // 浏览器能解码 WebP，不一定能把 Canvas 编码成 WebP
      try {
        return (document.createElement('canvas').toDataURL('image/webp').indexOf('data:image/webp') === 0)
      } catch (err) {
        return false
      }
    }
    ```

    [CodePen demo](https://codepen.io/realgeoffrey/pen/zMxadK)
2. 异步判断是否能解码指定的 WebP 图片

    ```js
    // 'feature' can be one of 'lossy', 'lossless', 'alpha' or 'animation'.
    // 'callback(feature, result)' will be passed back the detection result (in an asynchronous way!)
    function checkWebpFeature (feature, callback) {
      const kTestImages = {
        lossy: 'UklGRiIAAABXRUJQVlA4IBYAAAAwAQCdASoBAAEADsD+JaQAA3AAAAAA',
        lossless: 'UklGRhoAAABXRUJQVlA4TA0AAAAvAAAAEAcQERGIiP4HAA==',
        alpha: 'UklGRkoAAABXRUJQVlA4WAoAAAAQAAAAAAAAAAAAQUxQSAwAAAARBxAR/Q9ERP8DAABWUDggGAAAABQBAJ0BKgEAAQAAAP4AAA3AAP7mtQAAAA==',
        animation: 'UklGRlIAAABXRUJQVlA4WAoAAAASAAAAAAAAAAAAQU5JTQYAAAD/////AABBTk1GJgAAAAAAAAAAAAAAAAAAAGQAAABWUDhMDQAAAC8AAAAQBxAREYiI/gcA'
      }

      const img = new Image()
      img.onload = function () {
        const result = (img.width > 0) && (img.height > 0)
        callback(feature, result)
      }
      img.onerror = function () {
        callback(feature, false)
      }
      img.src = 'data:image/webp;base64,' + kTestImages[feature]
    }


    /* 使用测试 */
    checkWebpFeature('lossless', function (feature, result) {
      console.log(result) // => true/false
    })
    ```

- 纯HTML方式

    ```html
    <picture>
      <source srcset="WebP图片地址" type="image/webp">
      <img src="非WebP图片地址">
    </picture>
    ```

    >包上 `<picture>` 后，`xx > img` 选不中图片，改成 `xx > picture > img`。

### *原生JS*执行方法的前/后进行开/关loading
```js
async function loadingFetch (func) {
  console.log('loading 开始')
  try {
    return await func() // 等请求结束再关 loading，结果和错误都交给调用方
  } finally {
    console.log('loading 结束')
  }
}

loadingFetch(() => new Promise((resolve, reject) => {
  setTimeout(() => reject(new Error('请求失败')), 1000)
})).catch(console.error)

loadingFetch(() => 42).then(console.log) // 同步返回的值也会先经过 await
```

### *原生JS*点击下载
`<a href="文件资源地址" download="文件名.文件类型">下载</a>`

1. `download` 适用于同源地址、Blob URL、Data URL。普通跨源地址可能直接跳转。
2. 没写文件名或扩展名，浏览器会参考 `Content-Disposition`、`Content-Type`、URL 末段、Data URL 开头或 Blob 的 `type`。
3. 响应头 `Content-Disposition: inline` 表示可预览，`attachment` 提示下载。也可以先取 Blob，再决定预览还是下载。

下面的下载示例都靠 `<a>` 的 `download`。要把跨源文件读成 Blob 或 Data URL，得先通过[CORS](../../HTTP相关/README.md#corscross-origin-resource-sharing跨域资源共享)拿到响应。

1. 下载文件（利用文件URL，支持设置文件名）

    >跨源读取需要文件服务器返回合适的 CORS 响应头。示例约定完整文件返回 `200`。

    ```js
    function getBlob(fileUrl, filename) {
      return new Promise((resolve, reject) => {
        const xhr = new XMLHttpRequest();
        xhr.open('GET', fileUrl, true);
        xhr.responseType = 'blob';
        xhr.onloadend = () => {
          // 若CORS报错，则status值不会满足条件
          if (xhr.status === 200 && xhr.response instanceof Blob) {
            const link = document.createElement('a');
            link.href = URL.createObjectURL(xhr.response); // Blob URL。也可以用Data URL（base64）
            // Blob URL和Data URL都不包含原http链接的任何响应头，所以文件名已无法从href的响应头中获取（只能依赖手动设置download=filename）

            link.download = filename ?? ''; // 若没有加download，则就是直接打开链接的逻辑（预览），a的href类似于window.open等

            link.style.display = 'none';
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);

            setTimeout(() => URL.revokeObjectURL(link.href), 0); // 先让浏览器处理点击，再释放 Blob URL

            resolve(xhr)
          } else {
            reject(xhr)
          }
        };
        xhr.send();
      })
    }
    ```

    >`XMLHttpRequest` 或 `FileReader` 成功、失败、终止都可能触发 `loadend`，别用它判断成功。

    ><details>
    ><summary>Data URL（base64）方案</summary>
    >
    >```js
    >// 替换上面 xhr.onloadend 中的 if / else
    >if (xhr.status === 200 && xhr.response instanceof Blob) {
    >  const reader = new window.FileReader()
    >  reader.onerror = () => reject(reader.error)
    >  reader.onabort = () => reject(new Error('已取消读取'))
    >  reader.addEventListener('load', () => {
    >    if (typeof reader.result !== 'string' || !reader.result) return reject(new Error('未读到文件'))
    >    const link = document.createElement('a');
    >    link.href = reader.result;
    >    // Blob URL和Data URL都不包含原http链接的任何响应头，所以文件名已无法从href的响应头中获取（只能依赖手动设置download=filename）
    >    link.download = filename ?? ''; // 若没有加download，则就是直接打开链接的逻辑（预览），a的href类似于window.open等。但base64大概率会超过浏览器导航栏输入长度
    >    link.style.display = 'none';
    >    document.body.appendChild(link);
    >    link.click();
    >    document.body.removeChild(link);
    >
    >    resolve(xhr)
    >  })
    >  reader.readAsDataURL(xhr.response)
    >} else {
    >  reject(xhr)
    >}
    >```
    ></details>

    - 把下载地址直接通过`a`标签打开

        ```js
        const link = document.createElement('a');
        link.href = 下载地址;
        link.target = '_blank';
        link.style.display = 'none';
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        ```
2. 下载文本（把JS字符串变成文本文件下载）

    >Blob。代码生成文本内容再创建下载。

    ```js
    /**
     * 下载文本
     * @param {String} content - 保存的字符串内容
     * @param {String} filename - 文件名（包括后缀）
     */
    function textDownload (content, filename) {
      // 创建隐藏的可下载链接
      const eleLink = document.createElement('a')
      eleLink.download = filename ?? ''
      eleLink.style.display = 'none'

      // 字符内容转变成Blob实例
      const blob = new window.Blob([content], { type: 'text/plain;charset=utf-8' })
      // 创建Blob URL
      const url = URL.createObjectURL(blob)

      eleLink.href = url

      // 触发下载
      document.body.appendChild(eleLink)
      eleLink.click()
      document.body.removeChild(eleLink)

      // 释放Blob URL
      setTimeout(() => URL.revokeObjectURL(url), 0)
    }


    /* 使用测试 */
    textDownload('内容字符串', '文件名.文件类型')
    ```
3. 下载图片（利用Canvas）

    >1. Canvas 保证能导出 PNG。JPEG、WebP 等要看浏览器支持，不支持指定格式时 `toDataURL` 会退回 PNG。
    >2. 跨源图片需要服务端允许 CORS，且要在设置 `src` 前设置 `crossOrigin`。

    ```js
    /**
     * 下载图片
     * @param {String} imgSrc - 图片地址
     * @param {String} [filename = 'image.png'] - 文件名（包括后缀）
     */
    function imageDownload (imgSrc, filename = 'image.png') {
      let img = new Image()
      img.onload = function () {
        download(img)
        img.onload = img.onerror = null
        img = null
      }
      img.onerror = function () {
        // 若CORS报错，则触发error事件
        img.onload = img.onerror = null
        img = null
      }
      img.crossOrigin = 'Anonymous'
      img.src = imgSrc

      // 下载逻辑
      function download (domImg) {
        // Canvas上绘制图像
        const canvas = document.createElement('canvas')
        canvas.width = domImg.naturalWidth
        canvas.height = domImg.naturalHeight
        const context = canvas.getContext('2d')
        context.drawImage(domImg, 0, 0)

        // 图片转Data URL（Base64）地址
        const type = /\.jpe?g$/i.test(filename) ? 'image/jpeg'
          : /\.webp$/i.test(filename) ? 'image/webp' : 'image/png'
        const base64 = canvas.toDataURL(type)
        if (base64.startsWith('data:image/png') && !/\.png$/i.test(filename)) {
          filename = filename.replace(/\.[^.]+$/, '') + '.png'
        }

        // 创建隐藏的可下载链接
        const eleLink = document.createElement('a')
        eleLink.download = filename
        eleLink.style.display = 'none'
        eleLink.href = base64
        // Blob URL和Data URL都不包含原http链接的任何响应头，所以文件名已无法从href的响应头中获取（只能依赖手动设置download=filename）

        // 触发下载
        document.body.appendChild(eleLink)
        eleLink.click()
        document.body.removeChild(eleLink)
      }
    }


    /* 使用测试 */
    imageDownload('图片地址', '图片文件名.png')
    ```

### *原生JS*写入剪切板
```ts
async function clipboard (text: string | number): Promise<string> {
  text = String(text);
  try {
    await navigator.clipboard.writeText(text);
  } catch {
    const input = document.createElement("textarea");
    input.value = text;
    document.body.appendChild(input);
    try {
      input.select();
      // 旧接口被禁用时可能只返回 false
      if (!document.execCommand("copy")) throw new Error("复制失败");
    } finally {
      input.remove();
    }
  }
  return text;
}

clipboard("写入的内容~")
  .then(text => console.log(`已复制 ${text}`))
  .catch(err => console.warn("复制失败", err))
```
>1. `navigator.clipboard.writeText` 需要安全上下文，浏览器还可能要求用户操作或授权。建议在点击回调里调用，并处理拒绝。`execCommand("copy")` 已废弃，仅作为旧环境的兼容尝试。
>2. 可以使用[clipboard.js](https://github.com/zenorocha/clipboard.js)。

### React组件业务类似Promise.all的效果
>这里等三个条件各满足一次。`show` 从 `true` 变回 `false`，已经完成的 Promise 不会回到等待状态。若要求三个条件此刻同时成立，应直接检查当前值。

```tsx
import React, { useEffect, useState, useRef } from "react";
import { notification, Button } from "antd";

// 模拟异步请求
function sleep(ms: number) {
  return new Promise<void>((resolve) => setTimeout(resolve, ms));
}

export default function Demo(props: { show: boolean }) {
  const resolveFunc1 = useRef<Function>(() => {});
  const resolveFunc2 = useRef<Function>(() => {});
  const resolveFunc3 = useRef<Function>(() => {});

  // 若3个方法均被调用，则ready被赋值
  const [ready, setReady] = useState<any>(null);

  useEffect(() => {
    Promise.all([
      new Promise((resolve1) => {
        resolveFunc1.current = resolve1;
      }),
      new Promise((resolve2) => {
        resolveFunc2.current = resolve2;
      }),
      new Promise((resolve3) => {
        resolveFunc3.current = resolve3;
      }),
    ]).then((data) => {
      setReady(data);
    });
  }, []);

  useEffect(() => {
    if (ready) {
      const info = JSON.stringify(ready);
      console.log(info);
      notification.open({ message: info });
    }
  }, [ready]);

  // 以下模拟3个方法被调用成功

  const [asyncSelfShow, setAsyncSelfShow] = useState<boolean>(false);
  useEffect(() => {
    // 1. 模拟异步返回
    let active = true;
    sleep(2000).then(() => {
      if (!active) return;
      resolveFunc1.current({ a: 1 });

      setAsyncSelfShow(true);
    });
    return () => { active = false; };
  }, []);

  const { show } = props;
  useEffect(() => {
    // 2. 参数传入满足
    show && resolveFunc2.current({ b: 2 });
  }, [show]);

  const [selfShow, setSelfShow] = useState<boolean>(false);

  return (
    <div>
      <h3>ready: {JSON.stringify(ready)}</h3>

      <p>props.show: {show ? "true" : "false"}</p>
      <p>asyncSelfShow： {asyncSelfShow ? "true" : "false"}</p>
      <p>
        selfShow: {selfShow ? "true" : "false"}
        <br/>
        <Button
          onClick={() => {
            // 3. 组件自身状态变化
            resolveFunc3.current({ c: 3 });

            setSelfShow(value => !value);
          }}
        >
          setSelfShow{!selfShow ? "true" : "false"}
        </Button>
        </p>
    </div>
  );
}
```

### *原生JS*判断是否有循环引用
```js
// 检查可枚举自有字符串键构成的引用路径。
function hasCircularReference(obj, ancestors = new WeakSet()) {
  // 基本数据类型
  if (obj === null || (typeof obj !== "object" && typeof obj !== "function")) {
    return false;
  }

  if (ancestors.has(obj)) {
    return true;
  } else {
    ancestors.add(obj);

    for (const key of Object.keys(obj)) {
      if (hasCircularReference(obj[key], ancestors)) {
        return true;
      }
    }
    ancestors.delete(obj); // 兄弟属性可以共享同一个对象
    return false;
  }
}
```

---
## DOM相关

### *原生JS*DOM展示或消失执行方法（IntersectionObserver）
>这里的「展示」按元素与根区域的交叉比例判断，不检测透明度和遮挡。首次观察也会回调，初始位置在区域外时会执行 `hide`。

1. class写法：

    ```ts
    /**
     * DOM展示或消失执行方法（IntersectionObserver）
     * @constructor
     * @param {Object} target - 观察的目标元素
     * @param {Function} [show = () => {}] - 展示时调用
     * @param {Function} [hide = () => {}] - 消失时调用
     * @param {Number} [threshold = 0.01] - 交叉比例
     * @param {Boolean} [once = false] - 是否仅执行一次，否则执行无数次（仅针对展示。若为true，则展示一次后，展示、消失方法均不再执行）
     * @param {Object} [root = null] - 观察的相对物。null: viewport；祖先元素
     */
    export class DisplayDom {
      io: IntersectionObserver | undefined;

      constructor({
        target,
        show = () => {},
        hide = () => {},
        threshold = 0.01,
        once = false,
        root = null,
      }: {
        target: Element;
        show?: Function;
        hide?: Function;
        threshold?: number;
        once?: boolean;
        root?: Element | Document | null;
      }) {
        const thresholdSafe = Math.max(Math.min(threshold, 1), 0.01); // 取值在[0.01, 1]
        let visible: boolean | undefined;
        try {
          this.io = new window.IntersectionObserver(
            (entries) => {
              for (const entry of entries) {
                const next = entry.isIntersecting && entry.intersectionRatio >= thresholdSafe;
                if (next === visible) continue;
                visible = next;
                if (visible) {
                  show();
                  if (once) {
                    this.stop();
                    return;
                  }
                } else {
                  hide();
                }
              }
            },
            { threshold: [thresholdSafe], root },
          );

          this.io.observe(target); // 开始观察
        } catch (error) {
          console.error(
            error,
            `\n检查目标元素和参数。若浏览器不支持 IntersectionObserver，可考虑 polyfill: https://github.com/w3c/IntersectionObserver`,
          );
        }
      }

      stop() {
        this.io?.disconnect();
      }
    }

    /* 使用测试 */
    const target = document.getElementById("asd");
    if (!target) throw new Error("找不到目标元素");
    var a = new DisplayDom({
      target,
      show: () => { console.log('show') },
      hide: () => { console.log('hide') }
    })

    // a.stop()
    ```
2. 构造函数写法：

    ```js
    /**
     * DOM展示或消失执行方法（IntersectionObserver）
     * @constructor
     * @param {Object} target - 观察的目标元素
     * @param {Function} [show = () => {}] - 展示时调用
     * @param {Function} [hide = () => {}] - 消失时调用
     * @param {Number} [threshold = 0.01] - 交叉比例
     * @param {Boolean} [once = false] - 是否仅执行一次，否则执行无数次（仅针对展示。若为true，则展示一次后，展示、消失方法均不再执行）
     * @param {Object} [root = null] - 观察的相对物。null: viewport；祖先元素
     */
    function DisplayDom ({ target, show = () => {}, hide = () => {}, threshold = 0.01, once = false, root = null } = {}) {
      threshold = Math.max(Math.min(threshold, 1), 0.01)  // 取值在[0.01, 1]
      let visible
      try {
        const io = new window.IntersectionObserver(
          (entries) => {
            for (const entry of entries) {
              const next = entry.isIntersecting && entry.intersectionRatio >= threshold
              if (next === visible) continue
              visible = next
              if (visible) {
                show()
                if (once) {
                  this.stop()
                  return
                }
              } else {
                hide()
              }
            }
          },
          { threshold: [threshold], root }
        )

        io.observe(target)    // 开始观察

        this.stop = () => {
          io.disconnect()
        }
      } catch (error) {
        console.error(error.message, `\n检查目标元素和参数。若浏览器不支持 IntersectionObserver，可考虑 polyfill: https://github.com/w3c/IntersectionObserver`)
      }
    }


    /* 使用测试 */
    var a = new DisplayDom({
      target: document.getElementById('asd'),
      show: () => { console.log('show') },
      hide: () => { console.log('hide') }
    })

    // a.stop()
    ```

### *原生JS*判断是否为`Node`、是否为`Element`
>在浏览器中判断，来自同源 iframe 的节点优先用所属窗口的构造函数。只检查 `nodeType`、`nodeName` 也会让同名属性的普通对象通过。`Element` 包括 HTML 和 SVG 等元素。

```js
// 判断是否为Node
function isNode(o) {
  const win = o?.ownerDocument?.defaultView ?? o?.defaultView ?? window;
  return o instanceof win.Node;
}

// 判断是否为Element
function isElement(o) {
  const win = o?.ownerDocument?.defaultView ?? window;
  return o instanceof win.Element;
}
```

### *原生JS*输入框光标位置的获取和设置
>适用于 `textarea` 和类型为 `text`、`search`、`tel`、`url`、`password` 的 `input`。索引和长度按 UTF-16 码元计算。

```js
var cursorPosition = {

    /**
     * 获取光标位置和选中长度
     * @param {Object} dom - 标签input或textarea的DOM对象
     * @returns {Object} - {光标起始位置,选中长度}
     */
    get: function (dom) {
        var start = 0,  // 光标起始位置
            selLen = 0, // 光标选中长度
            sel, ieSel;

        if ('selectionStart' in dom) {
            start = dom.selectionStart;
            selLen = dom.selectionEnd - start;
        } else if (document.selection) {    /* ie */
            sel = document.selection.createRange();
            selLen = sel.text.length;

            if (dom.nodeName.toLowerCase() === 'textarea') {
                ieSel = document.body.createTextRange();
                ieSel.moveToElementText(dom);
            } else {
                ieSel = dom.createTextRange();
            }

            ieSel.setEndPoint('EndToEnd', sel);
            start = ieSel.text.length - selLen;
        }

        return {start: start, select: selLen};
    },

    /**
     * 设置光标起始位置和选中长度
     * @param {Object} dom - 标签input或textarea的DOM对象
     * @param {Number} start - 光标起始位置
     * @param {Number} len - 选中长度
     * @returns {Number} end - 结束位置（start+len）
     */
    set: function (dom, start, len) {
        var valueLen = dom.value.length,
            end, ieSel;

        /* 初始化start */
        start = parseInt(start, 10);
        if (!start || start < 0) {
            start = 0;
        } else if (start > valueLen) {
            start = valueLen;
        }

        /* 初始化len */
        len = parseInt(len, 10);
        if (!len || len < 0) {
            len = 0;
        }

        /* 初始化end */
        end = start + len;
        if (end > valueLen) {
            end = valueLen;
        }

        if (valueLen !== 0) {
            if (dom.setSelectionRange) {
                dom.setSelectionRange(start, end);
                dom.focus();
            } else {    /* ie */
                ieSel = dom.createTextRange();
                ieSel.moveStart('character', -valueLen);
                ieSel.moveEnd('character', -valueLen);
                ieSel.moveStart('character', start);
                ieSel.moveEnd('character', len);
                ieSel.select();
            }
        } else {
            if (dom.setSelectionRange) {
                dom.focus();
            } else {    /* ie */
                ieSel = dom.createTextRange();
                ieSel.select();
            }
        }

        return end;
    }
};


/* 使用测试 */
$(输入框选择器).on('mouseup keyup', function () {
    console.log(cursorPosition.get(this));
});

console.log(cursorPosition.set(输入框dom, 起始位置, 选中长度));
```

[CodePen demo](https://codepen.io/realgeoffrey/pen/BXQvbZ)

### *原生JS*文本选区覆盖某DOM的文本范围
```js
/**
 * 文本选区覆盖某DOM文本范围
 * @param {Object} dom - DOM对象
 * @returns {Boolean} 是否成功
 */
function selectElement (dom) {
  if (window.getSelection && dom) {  // ie9+
    let sel = window.getSelection()
    if (!sel) return false
    sel.removeAllRanges()
    let range = document.createRange()
    range.selectNodeContents(dom)
    sel.addRange(range)
    return true
  } else {
    return false
  }
}
```

### *原生JS*针对WAP的阻止滚动冒泡（仅DOM）
>1. 元素的 `scroll` 事件不冒泡，也不能取消。用 `stopPropagation`、`preventDefault` 都拦不住滚动本身。
>2. 内层容器滚动到边界后，外层接着滚动，叫滚动链。可在内层滚动容器上设置 `overscroll-behavior-y: contain`。下面保留旧版 iOS 的兼容思路。

```html
<style>
    .bounce {
        overflow-y: scroll;
        overscroll-behavior-y: contain;
        -webkit-overflow-scrolling: touch;  /* 旧版 iOS 的惯性滚动 */

        height: 80px;
    }
</style>

<div class="bounce" id="j-bounce">
    a<br>
    b<br>
    c<br>
    d<br>
    e<br>
    f<br>
    g<br>
</div>

<script>
const ScrollStopPropagation = function (dom) {
  const _stopPropagation = function () {
    const startTopScroll = dom.scrollTop  // 滚动高度
    const domHeight = dom.clientHeight
    const contentHeight = dom.scrollHeight
    if (contentHeight <= domHeight + 1) return

    /*
     * 在触摸开始时，若发现滚动区域已经处于极限状态时，则手工设置 scrollTop 的值，
     * 将滚动内容向边缘方向偏移 1px（这实际上改变了滚动区域的极限状态），
     * 尝试让滚动留在内层容器。这个兼容技巧不会阻止事件冒泡。
     */
    if (startTopScroll <= 0) {
      dom.scrollTop = 1
    } else if (startTopScroll + domHeight >= contentHeight) {
      dom.scrollTop = contentHeight - domHeight - 1
    }
  }

  dom.addEventListener('touchstart', _stopPropagation, false)

  this.stop = () => {
    dom.removeEventListener('touchstart', _stopPropagation, false)
  }
}

/* 使用测试 */
const a = new ScrollStopPropagation(document.getElementById('j-bounce'))


// a.stop()
</script>
```

[CodePen demo](https://codepen.io/realgeoffrey/pen/oKYJOg)

>参考：[ScrollFix](https://github.com/joelambert/ScrollFix)。

### *原生JS*获取滚动条宽度（或高度）
>这里测量占用布局空间的宽度，覆盖在内容上方的滚动条可能得到 `0`。在 `document.body` 创建后调用。

```js
function getScrollBarWidth() {
    var dom = document.createElement('div');

    dom.style.cssText = 'position: absolute; visibility: hidden; overflow: scroll; border: 0; width: 100px; height: 100px;';

    document.body.appendChild(dom);

    var barWidth = dom.offsetWidth - dom.clientWidth;

    document.body.removeChild(dom);

    return barWidth;
}
```

### *原生JS*展示页面帧数
>按 `requestAnimationFrame` 的回调次数估算频率，和实际画面提交到屏幕的帧数可能不同。也可用 DevTools 的 Rendering 面板查看。

```js
/**
 * 展示fps
 * @constructor
 * @param {Object} [dom] - 展示的DOM
 */
function ShowFPS (dom) {
  let fps = 0
  let before = performance.now()
  const show = function (fps) {
    dom.innerHTML = 'fps: ' + fps
  }

  let father
  if (!dom) {
    dom = document.createElement('span')
    dom.style.cssText = 'position: fixed; top: 0px; background: white; color: black; z-index: 1;'

    father = document.getElementsByTagName('body')[0] || document.getElementsByTagName('head')[0]
    father.appendChild(dom)
  }

  const self = this

  this.id = requestAnimationFrame(function repeatShow () {
    const now = performance.now()
    fps += 1
    if (now - before >= 1000) {
      show(Math.round(fps * 1000 / (now - before)))
      before = now
      fps = 0
    }

    self.id = requestAnimationFrame(repeatShow)
  })

  this.stop = () => {
    cancelAnimationFrame(this.id)

    if (father) {
      dom.remove()
    } else {
      dom.innerHTML = ''
    }
  }
}


/* 使用测试 */
var a = new ShowFPS();

// a.stop();
```

>1. **FrameTime** 看两帧间隔，**FPS** 看每秒多少帧。e.g. 60Hz 屏幕约每 16.7ms 刷新一次，一帧花 30ms 就可能错过一次刷新。
>2. 滚动时看 FPS 和卡顿率。平均帧率高也可能突然掉帧。连续错过刷新，或帧率降到 18～24 以下，画面容易显得不连贯。
>3. 静态页面不需要持续重绘，反复刷新容易发热耗电。

### *React*默认图组件
1. <details>

    <summary>class组件</summary>

    ```tsx
    import React, { Component } from "react";

    interface PropsType {
      src: string;
      defaultImage: string;
      className?: string;
      classNameForError?: string;
      style?: React.CSSProperties;
      onClick?: () => void;
      alt?: string;
    }

    export default class TheImage extends Component<PropsType> {
      state = {
        isError: !this.props.src,
      };

      componentDidUpdate(prevProps: PropsType) {
        // 检测到图片有更新，需要重新加载
        if (prevProps.src !== this.props.src) {
          if (this.props.src && this.state.isError) {
            this.setState({
              isError: false,
            });
          }
          if (!this.props.src && !this.state.isError) {
            this.setState({
              isError: true,
            });
          }
        }
      }

      render() {
        const {
          src,
          defaultImage,
          className = "",
          classNameForError = "",
          style,
          onClick,
          alt,
        } = this.props;

        return (
          <img
            src={this.state.isError ? defaultImage : src}
            className={
              this.state.isError ? `${classNameForError} ${className}` : className
            }
            style={style}
            onClick={() => {
              onClick?.();
            }}
            onError={() => {
              this.setState({
                isError: true,
              });
            }}
            alt={alt ?? `图${src}`}
          />
        );
      }
    }
    ```
    </details>
2. hook函数组件

    ```tsx
    import React, { useEffect, useState } from "react";

    interface PropsType {
      src: string;
      defaultImage: string;
      className?: string;
      classNameForError?: string;
      style?: React.CSSProperties;
      onClick?: () => void;
      alt?: string;
    }

    export default function TheImage(props: PropsType) {
      const {
        src,
        defaultImage,
        className = "",
        classNameForError = "",
        style,
        onClick,
        alt,
      } = props;

      const [isError, setIsError] = useState(!src);

      useEffect(() => {
        setIsError(!src);
      }, [src]);

      return (
        <img
          src={isError ? defaultImage : src}
          className={isError ? `${classNameForError} ${className}` : className}
          style={style}
          onClick={() => {
            onClick?.();
          }}
          onError={() => {
            setIsError(true);
          }}
          alt={alt ?? `图${src}`}
        />
      );
    }
    ```

<details>
<summary>使用测试</summary>

```tsx
/* 使用测试 */
<TheImage
  src={this.state.switch ? 'https://placehold.co/100/?text=true': '1'}
  defaultImage="https://placehold.co/100/?text=default"
  style={{ width: "100px", height: "100px" }}
  className='abc'
  classNameForError='abc-error'
  onClick={() => {
    this.setState({
      switch: !this.state.switch
    })
  }}
/>
```
</details>

### *原生JS*溢出文本的省略
```html
<style>
  p {
    font-size: 12px; /* 注意：太大的字体，一行撑起的scrollHeight可能超过line-height */
    height: 40px;
    line-height: 20px;
  }
</style>

<p id="container">
  123我是文本abc。123我是文本abc。123我是文本abc。123我是文本abc。123我是文本abc。123我是文本abc。123我是文本abc。123我是文本abc。123我是文本abc。123我是文本abc。123我是文本abc。123我是文本abc。123我是文本abc。</p>

<script>
  const container = document.getElementById('container');
  const defaultText = container.textContent.trim();
  const chars = Array.from(new Intl.Segmenter('zh', { granularity: 'grapheme' }).segment(defaultText),
    item => item.segment);

  function setEllipsis() {
    // 每次从全文开始测量，容器变宽后可以恢复全文
    container.textContent = defaultText;
    if (container.scrollHeight <= container.clientHeight) return;

    const more = document.createElement('button');
    more.type = 'button';
    more.textContent = '...';
    more.setAttribute('aria-label', '展开全文');
    more.onclick = () => {
      container.textContent = defaultText;
      container.style.height = 'auto';
      window.removeEventListener('resize', setEllipsis);
    };

    // 省略按钮也占宽度，保留按钮一起测。这里只处理纯文本
    let low = 0, high = chars.length;
    const text = document.createTextNode('');
    container.replaceChildren(text, more);
    while (low < high) {
      const mid = Math.ceil((low + high) / 2);
      text.data = chars.slice(0, mid).join('');
      if (container.scrollHeight <= container.clientHeight) low = mid;
      else high = mid - 1;
    }
    text.data = chars.slice(0, low).join('');
  }

  window.addEventListener('resize', setEllipsis)
  setEllipsis()
</script>
```

>可参考：[Ant Design：Typography排版的`ellipsis`](https://ant.design/components/typography-cn#typography-demo-ellipsis-controlled)、[element-ui：Table 表格的`show-overflow-tooltip`](https://github.com/ElemeFE/element/blob/master/packages/table/src/table-body.js#L250-L283)。

### 九宫格抽奖
>canvas实现的抽奖插件（大转盘、九宫格、老虎机）：[lucky-canvas](https://github.com/buuing/lucky-canvas)。

1. 缓动函数触发回调，可以设置最终触发回调命中的index

    假设从第 1 格出发，一圈 `n` 格，目标是第 `pos` 格。先转 `lap` 圈，再走 `pos - 1` 步，共 `lap * n + pos - 1` 步。改变每一步的间隔就能控制快慢，到达目标后只回调一次。
2. 用 TypeScript 封装，直接修改 DOM。下例按节点顺序移动，九宫格的格子要按预期的轮播顺序排列。

    ```ts
    type initData = {
      // 主容器
      container: Element;
      // 子级轮播的class名，若没传，则轮播用子级所有li标签
      subClass?: string;
      // 子级激活后添加的class名
      currentClass?: string;
      // 每走一格的时间(ms)
      speed?: number;
      // 循环的圈数
      lap?: number;
      // 动画结束回调
      callback?: Function;
    };

    export default class SlotMC {
      private domlist: NodeListOf<Element>;
      private container: Element;
      private currentClass: string;
      private speed: number;
      private lap: number;
      private callback: Function;
      private playing: boolean;
      private length: number;
      private index = 0;

      constructor(object: initData) {
        if (!object.container) {
          throw new Error("没有指定 container 参数");
        }
        if (!object.subClass) {
          this.container = object.container;
          this.domlist = this.container.querySelectorAll('li');
        } else {
          this.container = object.container;
          this.domlist = this.container.querySelectorAll(`.${object.subClass.toString()}`);
        }
        this.currentClass = object.currentClass || 'current';
        this.speed = object.speed ?? 70;
        this.lap = object.lap ?? 3;
        if (!Number.isInteger(this.lap) || this.lap < 1 || !Number.isFinite(this.speed) || this.speed <= 0) {
          throw new RangeError("圈数要用正整数，每格的时间要大于 0");
        }
        this.callback = object.callback || function () {}; // 结束后的回调函数

        this.playing = false;
        this.length = this.domlist.length;
        if (!this.length) throw new Error("没有找到轮播节点");
      }

      public hit(pos: number) {
        if (this.playing) return;
        if (!Number.isInteger(pos) || pos < 1 || pos > this.length) {
          throw new RangeError("目标位置超出范围");
        }
        this.playing = true;
        this.domlist.forEach(node => node.classList.remove(this.currentClass));
        this.index = 0;
        this.domlist[0].classList.add(this.currentClass);

        let step = 0;
        const total = this.lap * this.length + pos - 1;
        const loop = () => {
          // 前后各半圈慢些，中间按正常速度
          const slow = Math.min(step, total - step - 1) < this.length / 2;
          setTimeout(() => {
            this.domlist[this.index].classList.remove(this.currentClass);
            step++;
            this.index = step % this.length;
            this.domlist[this.index].classList.add(this.currentClass);
            if (step < total) {
              loop();
            } else {
              this.playing = false;
              this.callback.call(this, pos);
            }
          }, slow ? this.speed * 3 : this.speed);
        };
        loop();
      }
    }
    ```

    <details>
    <summary>使用测试</summary>

    ```html
    <!-- 使用测试 -->
    <style>
      .current {
        background-color: red;
      }
    </style>

    <ul id="j-ul">
      <li >不包含</li>
      <li class="box">1</li>
      <li class="box">2</li>
      <li class="box">3</li>
      <li class="box">4</li>
      <li class="box">5</li>
      <li class="box">6</li>
      <li class="box">7</li>
      <li class="box">8</li>
      <li class="box">9</li>
      <li class="box">...</li>
      <li class="box">第n个</li>
      <li >不包含</li>
    </ul>

    <script type="module">
    // 先把上面的 TypeScript 编译为 ES 模块 SlotMC.js
    import SlotMC from "./SlotMC.js";
    let sl = new SlotMC({
      container: document.getElementById('j-ul'),
      subClass: 'box'
    });
    sl.hit(2);
    // 动画结束后可以继续调用 sl.hit(n)
    </script>
    ```
    </details>

---
## 任务执行

### sleep
1. 要求：

    延时一段时间之后执行剩余代码。
2. 实现方式：

    1. `async-await`、`Promise`、`setTimeout`

        ```js
        function sleep (ms) {
          return new Promise((resolve) => setTimeout(resolve, ms))
        }

        async function demo () {
          // 使用
          console.time(1)
          await sleep(1000) // 延时执行
          console.timeEnd(1)
          console.time(2)
          await sleep(1000) // 延时执行
          console.timeEnd(2)
        }

        demo()
        ```

    - 支持取消的sleep：

        ```ts
        type CancelablePromise = Promise<string> & { cancel: (reason?: unknown) => void };

        function sleep(timeout: number): CancelablePromise {
          let rejectFunc: (reason?: unknown) => void;
          let timer: ReturnType<typeof setTimeout>;
          const promise = new Promise<string>((resolve, reject) => {
            rejectFunc = reject;
            timer = setTimeout(() => {
              resolve("done");
            }, timeout);
          }) as CancelablePromise;
          promise.cancel = function (reason = new Error("已取消等待")) {
            rejectFunc(reason);
            clearTimeout(timer);
          };

          return promise;
        }
        ```
    2. `Promise`、`setTimeout`

        ```js
        function sleep (ms) {
          return new Promise((resolve) => setTimeout(resolve, ms))
        }

        // 使用
        console.time(1)
        sleep(1000).then(() => {    // 延时执行
          console.timeEnd(1)
          console.time(2)
          sleep(1000).then(() => {  // 延时执行
            console.timeEnd(2)
          })
        })
        ```
    3. `setTimeout`

        ```js
        // 使用
        console.time(1)
        setTimeout(() => {  // 延时执行
          console.timeEnd(1)
          console.time(2)
          setTimeout(() => {  // 延时执行
            console.timeEnd(2)
          }, 1000)
        }, 1000)
        ```

    4. <details>

        <summary>JS 循环会占住主线程，页面可能卡死</summary>

        ```js
        function sleep (ms) {
          ms += new Date().getTime()
          while (new Date() < ms) {}
        }

        // 使用
        console.time(1)
        sleep(1000) // 延时执行
        console.timeEnd(1)
        console.time(2)
        sleep(1000) // 延时执行
        console.timeEnd(2)
        ```
        </details>

### *原生JS*轮询
>e.g. `retries: 1`，第1次失败后还可以再试1次。若约好过1秒再试，结果等了半秒整个轮询就超时了，这时还得清掉重试的定时器。已经发出去的请求要另外取消。

```ts
// 提供给 参数taskFn 返回 `失败的、值为CANCEL_TOKEN 的Promise实例`
export const CANCEL_TOKEN = new Error("主动结束整个轮询的标志");

interface Options<T> {

  // 轮询执行方法(参数1：轮询第几次，起始为1)
  //   若返回 Promise.resolve，则执行成功、整个轮询成功结束；
  //   若返回 Promise.reject，则执行失败：
  //     主动结束整个轮询 约定：返回 `失败的、值为CANCEL_TOKEN 的Promise实例`；
  //     若 轮询重试次数用完 或 主动结束整个轮询 或 整个轮询超时，则整个轮询失败结束，否则继续轮询。
  taskFn: (num: number) => Promise<T>;

  // 首次请求失败后，最多再试几次，默认 5 次
  retries?: number;
  // 重试间隔（毫秒），默认：1000ms
  retryInterval?: number;

  // 整个轮询超时时间（毫秒），若不传则没有整体超时时间
  masterTimeout?: number;
  // 重试回调(参数1：剩余重试次数, 参数2：本次错误信息)
  progressCallback?: (retriesRemain: number, err: unknown) => void;
}

// 轮询执行（轮询无法在外部终止，只能在 传参taskFn 返回Promise实例处理）
export const promisePoller = <T>(options: Options<T>): Promise<T> => {
  const { taskFn, retries = 5, retryInterval = 1000, masterTimeout, progressCallback } = options;

  if (!Number.isInteger(retries) || retries < 0) {
    return Promise.reject(new RangeError("重试次数必须是非负整数"));
  }

  let timeout: ReturnType<typeof setTimeout>;
  return new Promise<T>((resolve, reject) => {
    const errors: unknown[] = [];
    let stopped = false;
    let retryTimer: ReturnType<typeof setTimeout>;

    if (masterTimeout !== undefined) {
      timeout = setTimeout(() => {
        stopped = true;
        clearTimeout(retryTimer);
        reject([...errors, "轮询总时间超时"]);
      }, masterTimeout);
    }

    async function poll(attempt: number) {
      if (stopped) return;
      try {
        resolve(await taskFn(attempt));
      } catch (err) {
        if (stopped) return; // 已发出的请求可能在超时后才返回
        if (err === CANCEL_TOKEN) {
          reject([...errors, "主动结束整个轮询"]);
          return;
        }
        errors.push(err);
        if (attempt > retries) {
          reject(errors);
          return;
        }
        await progressCallback?.(retries - attempt + 1, err);
        if (stopped) return;
        retryTimer = setTimeout(() => poll(attempt + 1).catch(reject), retryInterval);
      }
    }

    poll(1).catch(reject);
  }).finally(() => clearTimeout(timeout)); // 重试回调自己报错也要清掉总定时器
};


/* 使用测试 */
promisePoller({
  taskFn: async (num: number) => {
    console.log(`执行第${num}次`);
    await delay(200);
    if (Math.random() < 0.5) {
      // 失败
      return Promise.reject(new Error(`执行第${num}次失败`)); // 或： throw new Error(`执行第${num}次失败`)
    } else if (Math.random() < 0.5) {
      // 成功
      return num;
    } else {
      // 主动结束整个轮询
      return Promise.reject(CANCEL_TOKEN);  // 或： throw CANCEL_TOKEN
    }
  },
})
  .then((data) => console.log('整个轮询成功', data))
  .catch((err) => console.error('整个轮询失败', err));

function delay(ms: number) {
  return new Promise((resolve, reject) => {
    if (Math.random() < 0.5) {
      setTimeout(() => {
        reject('delay 随机失败')
      }, ms);
    } else {
      setTimeout(() => {
        resolve('delay 随机成功')
      }, ms);
    }
  });
}
```
>参考：[promise-poller](https://github.com/joeattardi/promise-poller)。

- 实现：轮询获取分页接口的所有数据（必须加上请求次数上限）

    >e.g. 导出1001条数据，每页1000条。第2页请求失败，只导出前1000条就提示成功，怎么知道少了1条？所以没取完就报错。若第1页正常返回`total: 0`，才是确实没数据。
    >
    >若翻页时刚好删了1条又新增1条，光看总数也发现不了。要保证导出的就是点按钮那一刻的数据，后端得按同一份快照、固定顺序分页。

    ```js
    async function pollingPaging(maxFetchTimes = 5) {
      if (!Number.isInteger(maxFetchTimes) || maxFetchTimes < 1) {
        throw new RangeError("请求次数上限必须是正整数");
      }
      const list = [];
      const pageSize = 1000;
      let total;
      for (let current = 1; current <= maxFetchTimes; current++) {
        // 哪一页失败就把错误传给调用方，避免把半份数据当成全量结果
        const res = await 后台接口({ current, pageSize });
        if (!Array.isArray(res.list)) throw new TypeError("分页结果必须是数组");
        if (current === 1) {
          total = res.pagination.total;
          if (!Number.isSafeInteger(total) || total < 0) throw new Error("总条数不对");
        } else if (res.pagination.total !== total) {
          throw new Error("翻页时总条数变了，请重新获取");
        }
        list.push(...res.list);
        if (list.length === total) return { list, pagination: { current, pageSize, total } };
        if (!res.list.length || list.length > total) throw new Error("分页数据和总条数对不上");
      }
      throw new Error(`已请求 ${maxFetchTimes} 次，数据还没取完`);
    }
    ```

    <details>
    <summary>使用测试（第1页取完，刚好有人删了1条）</summary>

    ```js
    async function 后台接口({ current }) {
      return current === 1
        ? { list: Array.from({ length: 1000 }, (_, i) => i + 1), pagination: { total: 1001 } }
        : { list: [], pagination: { total: 1000 } };
    }
    pollingPaging().then(
      () => console.assert(false, '不能把第1页当成全部数据'),
      err => console.assert(err.message.includes('总条数变了'))
    );
    ```
    </details>

### *原生JS*节流函数
>`atBegin` 为 `true` 时立即执行，间隔内的调用忽略。设为 `false` 时等间隔结束，使用这段时间里最后一次传入的参数。

```ts
class Throttle<T extends any[]> {
  constructor(func: (...args: T) => void, delay: number = 300, atBegin: boolean = true) {
    this.delay = delay;
    this.atBegin = atBegin;
    this.func = func;
  }

  private delay: number;
  private atBegin: boolean;
  private func: (...args: T) => void;

  private timer: ReturnType<typeof setTimeout> | undefined;
  private latest?: T;

  // 刷新执行
  public flush: (...args: T) => void = (...args: T) => {
    if (!this.atBegin) this.latest = args;
    if (this.timer !== undefined) return;
    this.timer = setTimeout(() => {
      this.timer = undefined;
      const last = this.latest;
      this.latest = undefined;
      if (last) this.func(...last);
    }, this.delay);
    if (this.atBegin) this.func(...args);
  };

  // 取消执行
  public cancel: () => void = () => {
    clearTimeout(this.timer);
    this.timer = undefined;
    this.latest = undefined;
  };

  // 判断是否节流中
  public isPending: () => boolean = () => {
    return this.timer !== undefined;
  };
}


/* 使用测试 */
const a = new Throttle((a: number, b: string)=>{})
a.flush(1, '');a.flush(1, '');
a.isPending();
a.cancel()
```

### *原生JS*用`setTimeout`模拟`setInterval`
>这里先安排下一次，再调用 `func`。若要等异步请求结束再开始计时，需在 `await func()` 之后安排下一次，并检查等待期间是否已经停止。

```js
/**
 * 用setTimeout模拟setInterval
 * @constructor
 * @param {Function} func - 循环执行函数
 * @param {Number} ms - 间隔毫秒
 */
function SetInterval(func, ms) {
  let timeoutId;

  if (typeof func === "function") {
    timeoutId = setTimeout(function cb() {
      timeoutId = setTimeout(cb, ms);

      func();
    }, ms);
  }

  this.stop = function () {
    clearTimeout(timeoutId);
  };
}


/* 使用测试 */
var count = 0;
var a = new SetInterval(function () {
  console.log(++count);

  if (count === 3) {
    a.stop();
  }
}, 1000);

// a.stop();
```

### *原生JS*`requestAnimationFrame`的递归
```js
/**
 * 每一帧都执行一次func
 * @constructor
 * @param {Function} func - 执行的函数
 */
function RepeatRAF(func) {
  let requestId;

  if (typeof func === "function") {
    requestId = requestAnimationFrame(function cb() {
      requestId = requestAnimationFrame(cb);

      func();
    });
  }

  this.stop = function () {
    cancelAnimationFrame(requestId);
  };
}


/* 使用测试 */
var count = 0;
var a = new RepeatRAF(function () {
  console.log(++count);

  if (count === 3) {
    a.stop();
  }
});

// a.stop();
```

### *原生JS*`requestAnimationFrame`模拟`setTimeout`和`setInterval`
>只有浏览器调度动画帧时才检查时间。后台标签页可能暂停执行，重新显示时也不会补齐错过的次数。

1. 模拟`setTimeout`

    ```js
    function SetTimeout(func, ms) {
      const start = performance.now();

      let requestId;

      if (typeof func === "function") {
        requestId = requestAnimationFrame(function cb() {
          if (performance.now() - start >= ms) {
            func();
          } else {
            requestId = requestAnimationFrame(cb);
          }
        });
      }

      this.stop = function () {
        cancelAnimationFrame(requestId);
      };
    }

    /* 使用测试 */
    var a = new SetTimeout(function () {
      console.log(1);
    }, 1000);

    // a.stop();
    ```
2. 模拟`setInterval`

    ```js
    function SetInterval(func, ms) {
      let start = performance.now();

      let requestId;

      if (typeof func === "function") {
        requestId = requestAnimationFrame(function cb() {
          requestId = requestAnimationFrame(cb);

          if (performance.now() - start >= ms) {
            func();
            start = performance.now();
          }
        });
      }

      this.stop = function () {
        cancelAnimationFrame(requestId);
      };
    }

    /* 使用测试 */
    var count = 0;
    var a = new SetInterval(function () {
      console.log(++count);

      if (count === 3) {
        a.stop();
      }
    }, 100);

    // a.stop();
    ```

---
## 算法思路

### *原生JS*判断对象是否为空
>这里的「空」指没有自有可枚举的字符串键。要连同 Symbol 键和不可枚举属性一起检查，用 `Reflect.ownKeys(obj).length === 0`。`Map`、`Set` 看 `size`。

```js
function isObjEmpty(obj) {
  if (obj !== Object(obj)) {  /* 参数不是对象 */
    throw new TypeError("参数不是对象");
  } else if (typeof Object.keys === "function") {
    return Object.keys(obj).length === 0;
  } else {                    /* 兼容性，ie9- */
    for (var one in obj) {
      if (Object.prototype.hasOwnProperty.call(obj, one)) {
        return false;
      }
    }
    return true;
  }
}
```

### 无缝轮播
一共 `n` 项，中间显示 `i` 项，两侧各露出 `m` 项。横向轮播举个例子，纵向同理。

1. **首尾各补 `m + i` 项**。把末尾 `n - (m + i) + 1` 到 `n` 项复制到最前，把开头 `1` 到 `m + i` 项复制到最后。

    e.g. `n = 5`，`i = 1`，`m = 1`，排成 `4 5 | 1 2 3 4 5 | 1 2`。初始向左挪两项，对准原来的 `1`。

    往后播到末尾的副本 `1`，关掉过渡，瞬间切回原来的 `1`。反向播到开头的副本 `5`，就切回原来的 `5`。每次切换正好挪 `n` 项，两边画面一样。
2. 也可以不复制，直接移动整个 DOM。
3. 还可以改变单项的堆叠层级。

### 获取某一位的数字
>以下假设 `num` 是非负安全整数，`index` 为非负整数，`radix` 是 2~36 的整数。超出实际位数时返回 0。

1. 字符串化后获取那一位的字符

    ```js
    /**
     * 获取某一位的数字
     * @param {Number} num - 操作数
     * @param {Number} [index = 0] - 获取从右向左第index位置上的数字（若是10进制，则0：个位；1：十位；2：百位...）
     * @param {Number} [radix = 10] - 进制
     * @returns {Number} - 数字（十进制表示）
     */
    function getIndexNumber(num, index = 0, radix = 10) {
      const str = num.toString(radix);
      const digit = str[str.length - 1 - index];
      return digit === undefined ? 0 : parseInt(digit, radix); // parseInt(undefined, 36) 会把 undefined 当作合法数字串
    }
    ```
2. 算术

    ```js
    /**
     * 获取某一位的数字
     * @param {Number} num - 操作数
     * @param {Number} [index = 0] - 获取从右向左第index位置上的数字（若是10进制，则0：个位；1：十位；2：百位...）
     * @param {Number} [radix = 10] - 进制
     * @returns {Number} - 数字（十进制表示）
     */
    function getIndexNumber(num, index = 0, radix = 10) {
      return Math.floor(num / Math.pow(radix, index)) % radix;
    }
    ```

<details>
<summary>数学公式</summary>

从右往左，个位记为 $k=0$。取 $d$ 进制数 $x$ 的第 $k$ 位，先除以 $d^k$ 向下取整，再对 $d$ 取余。

$x_k = \lfloor\frac{x}{d^k}\rfloor \bmod d$。e.g. 十进制 `345` 取十位，先算 `floor(345 / 10) = 34`，再算 `34 % 10 = 4`。
</details>

- <details>

    <summary>使用测试</summary>

    ```js
    /* 使用测试 */
    console.log(getIndexNumber(1, 0), 1);
    console.log(getIndexNumber(1, 1), 0);
    console.log(getIndexNumber(1, 2), 0);
    console.log("----");
    console.log(getIndexNumber(123456, 0), 6);
    console.log(getIndexNumber(123456, 1), 5);
    console.log(getIndexNumber(123456, 2), 4);
    console.log(getIndexNumber(123456, 3), 3);
    console.log(getIndexNumber(123456, 4), 2);
    console.log(getIndexNumber(123456, 5), 1);
    console.log(getIndexNumber(123456, 6), 0);
    console.log("----");
    console.log(getIndexNumber(0b101, 0, 2), 1);
    console.log(getIndexNumber(0b101, 1, 2), 0);
    console.log(getIndexNumber(0b101, 2, 2), 1);
    console.log(getIndexNumber(0b101, 3, 2), 0);
    console.log("----");
    console.log(getIndexNumber(0b101101, 0, 2), 1);
    console.log(getIndexNumber(0b101101, 1, 2), 0);
    console.log(getIndexNumber(0b101101, 2, 2), 1);
    console.log(getIndexNumber(0b101101, 3, 2), 1);
    console.log(getIndexNumber(0b101101, 4, 2), 0);
    console.log(getIndexNumber(0b101101, 5, 2), 1);
    console.log(getIndexNumber(0b101101, 6, 2), 0);
    console.log(getIndexNumber(0b101101, 7, 2), 0);
    console.log("----");
    console.log(getIndexNumber(0x4567890abcdef, 0, 16), 15);
    console.log(getIndexNumber(0x4567890abcdef, 1, 16), 14);
    console.log(getIndexNumber(0x4567890abcdef, 2, 16), 13);
    console.log(getIndexNumber(0x4567890abcdef, 3, 16), 12);
    console.log(getIndexNumber(0x4567890abcdef, 4, 16), 11);
    console.log(getIndexNumber(0x4567890abcdef, 5, 16), 10);
    console.log(getIndexNumber(0x4567890abcdef, 6, 16), 0);
    console.log(getIndexNumber(0x4567890abcdef, 7, 16), 9);
    console.log(getIndexNumber(0x4567890abcdef, 8, 16), 8);
    console.log(getIndexNumber(0x4567890abcdef, 9, 16), 7);
    console.log(getIndexNumber(0x4567890abcdef, 10, 16), 6);
    console.log(getIndexNumber(0x4567890abcdef, 11, 16), 5);
    console.log(getIndexNumber(0x4567890abcdef, 12, 16), 4);
    console.log(getIndexNumber(0x4567890abcdef, 13, 16), 0);
    ```
    </details>

---
## Node.js相关

### 确保文件夹存在
```js
const fs = require("node:fs");

// 中间目录不存在时一并创建。目录已存在也算成功，同名文件或权限不足时抛错
function validateFolder(pathWay) {
  fs.mkdirSync(pathWay, { recursive: true });
  return true;
}
```

---
## 其他

### Office文件预览
>该方式会把文件地址交给外部预览服务，只适合可公开访问的文档。不要传包含凭据、临时授权参数或内部资料的地址。

```js
`https://view.officeapps.live.com/op/view.aspx?src=${encodeURIComponent('线上公开的word、ppt、excel文件地址')}`
// https://www.microsoft.com/en-us/microsoft-365/blog/2013/04/10/office-web-viewer-view-office-documents-in-a-browser
```

---
### jQuery方法

#### jQuery滚动加载
1. 以**放置在底部的节点与屏幕的相对距离**作为是否滚动到底部的判断：

```html
<!--
data-next：加载内容标识（-1：去除滚动加载功能；0：单次不加载）
data-status：是否正在加载（'ready'：不在加载中、可以进行加载；'busy'：加载中、不允许加载）
-->
<div class="j-load" data-next="1" data-status="ready">放置在底部的标记节点，内容添加在此节点前面</div>

<script>
    var scrollLoadObj = {
        namespace: '', /*事件命名空间 */
        loadMore: function (next) { /*加载逻辑 */
            var $load = $('.j-load'),
                newNext = 0;

            next = parseInt(next, 10);

            if (!isNaN(next) && next !== -1 && $load.length >= 1) {
                if ($load.attr('data-status') === 'ready' && next !== 0) {
                    $load.attr('data-status', 'busy');

                    $.ajax({
                        url: '',
                        dataType: 'json',
                        data: {
                            id: next
                        }
                    }).done(function (data) {
                        /* 删除重复内容 */
                        /* 其他具体操作 */

                        newNext = data.next;

                        $load.attr('data-next', newNext);
                    }).fail(function () {
                        console.log('网络错误');
                    }).always(function () {
                        $load.attr('data-status', 'ready');

                        if (Number(newNext) === -1) {   /* 约定 -1 表示没有下一页 */
                            $(window).off('scroll' + '.' + scrollLoadObj.namespace);
                            /* $load.hide(); */
                        } else {
                            scrollLoadObj.autoLoadMore(newNext);
                        }
                    });
                }
            } else {
                $(window).off('scroll' + '.' + scrollLoadObj.namespace);
                /* $load.hide(); */
            }
        },
        autoLoadMore: function (next) { /* 若html小于视窗则触发加载 */
            if ($('html').outerHeight(true) <= $(window).height()) {
                scrollLoadObj.loadMore(next);
            }
        },
        init: function () {
            if (typeof Date.now !== 'function') {
                Date.now = function () {
                    return new Date().getTime();
                };
            }

            scrollLoadObj.namespace = Date.now();

            $(function () {
                var $load = $('.j-load'),
                    scrollSetTimeoutId;

                scrollLoadObj.autoLoadMore($load.attr('data-next'));

                $(window).on('scroll' + '.' + scrollLoadObj.namespace, function () {
                    clearTimeout(scrollSetTimeoutId);

                    scrollSetTimeoutId = setTimeout(function () {
                        if ($load.length && $load.offset().top <= $(window).scrollTop() + $(window).height()) {  /* 节点顶部在屏幕底部以上 */
                            scrollLoadObj.loadMore($load.attr('data-next'));
                        }
                    }, 200);
                });
            });
        }
    };


    /* 使用测试 */
    scrollLoadObj.init();
</script>
```
2. 以**文档是否滚动到底部**作为是否滚动到底部的判断：

```html
<!--
data-next：加载内容标识（-1：去除滚动加载功能；0：单次不加载）
data-status：是否正在加载（'ready'：不在加载中、可以进行加载；'busy'：加载中、不允许加载）
-->
<div class="j-load" data-next="1" data-status="ready">不作为标记节点，仅作为内容添加容器</div>

<script type="text/javascript">
    var scrollLoadObj = {
        namespace: '', /* 事件命名空间 */
        loadMore: function (next) { /* 加载逻辑 */
            var $load = $('.j-load'),
                newNext = 0;

            next = parseInt(next, 10);

            if (!isNaN(next) && next !== -1 && $load.length >= 1) {
                if ($load.attr('data-status') === 'ready' && next !== 0) {
                    $load.attr('data-status', 'busy');

                    $.ajax({
                        url: '',
                        dataType: 'json',
                        data: {
                            id: next
                        }
                    }).done(function (data) {
                        /* 删除重复内容 */
                        /* 其他具体操作 */

                        newNext = data.next;

                        $load.attr('data-next', newNext);
                    }).fail(function () {
                        console.log('网络错误');
                    }).always(function () {
                        $load.attr('data-status', 'ready');

                        if (Number(newNext) === -1) {   /* 约定 -1 表示没有下一页 */
                            $(window).off('scroll' + '.' + scrollLoadObj.namespace);
                        } else {
                            scrollLoadObj.autoLoadMore(newNext);
                        }
                    });
                }
            } else {
                $(window).off('scroll' + '.' + scrollLoadObj.namespace);
            }
        },
        autoLoadMore: function (next) { /* 若html小于视窗则触发加载 */
            if ($('html').outerHeight(true) <= $(window).height()) {
                scrollLoadObj.loadMore(next);
            }
        },
        init: function () {
            if (typeof Date.now !== 'function') {
                Date.now = function () {
                    return new Date().getTime();
                };
            }

            scrollLoadObj.namespace = Date.now();

            $(function () {
                var $load = $('.j-load'),
                    scrollSetTimeoutId;

                scrollLoadObj.autoLoadMore($load.attr('data-next'));

                $(window).on('scroll' + '.' + scrollLoadObj.namespace, function () {
                    clearTimeout(scrollSetTimeoutId);

                    scrollSetTimeoutId = setTimeout(function () {
                        if ($(window).height() + $(window).scrollTop() >= $(document).height()) {  /* 文档滚动到底部 */
                            scrollLoadObj.loadMore($load.attr('data-next'));
                        }
                    }, 200);
                });
            });
        }
    };


    /* 使用测试 */
    scrollLoadObj.init();
</script>
```

>Zepto默认：没有`deferred`的对象、没有`outerHeight`方法。

#### jQuery图片延时加载（lazyload）
>1. [lazysizes](https://github.com/aFarkas/lazysizes)
>2. vue的某个懒加载库：[vue-lazyload](https://github.com/hilongjw/vue-lazyload)。

```html
<img src="默认图地址" data-src="真实图地址" data-error="真实图错误后的默认图地址" class="j-img-1">
<img src="默认图地址" data-src-user="真实图地址" data-error-user="真实图错误后的默认图地址" class="j-img-2">

<script>
    /**
     * 图片延时加载
     * @constructor
     * @param {String} className - 触发的类名
     * @param {String} [dataSrc = 'data-src'] - img标签上存放「真实地址」的属性
     * @param {Function} func - 图片加载成功后回调函数，this和参数为图片DOM
     * @param {String} [dataError = 'data-error'] - img标签上存放「真实地址加载失败后显示的地址」的属性
     * @param {Function} errorFunc - 图片加载失败后回调函数，this和参数为图片DOM
     */
    function ImgLazyLoad(className, dataSrc, func, dataError, errorFunc) {
        if (typeof Date.now !== 'function') {
            Date.now = function () {
                return new Date().getTime();
            };
        }

        var _timeoutId,
            _namespace = Date.now(), /* 事件命名空间 */
            _lazyLoad = function (domArr, className, dataSrc, func, dataError, errorFunc) { /* 图片延时加载 */
                dataSrc = dataSrc || 'data-src';
                dataError = dataError || 'data-error';

                $.each(domArr, function (index, value) {
                    var $this = $(value);

                    var srcReal = $this.attr(dataSrc),
                        srcError = $this.attr(dataError),
                        newImg = new Image();

                    if (srcReal) {
                        $this.removeClass(className); // 先移出候选列表，防止滚动时重复请求

                        newImg.onerror = function () {
                            if (srcError) {
                                $this.attr('src', srcError)
                                    .removeAttr(dataError);
                            }

                            $this.removeClass(className);

                            if (typeof errorFunc === 'function') {
                                errorFunc.call(value, value);
                            }

                            /* 防止内存泄露 */
                            newImg.onload = null;
                            newImg.onerror = null;
                            newImg = null;
                        };

                        newImg.onload = function () {
                            $this.attr('src', srcReal).removeAttr(dataSrc);
                            newImg.onload = newImg.onerror = null;
                            if (typeof func === 'function') {
                                func.call(value, value);
                            }
                        };
                        // complete 为 true 时也可能加载失败，统一由 load 和 error 判断
                        newImg.src = srcReal;
                    } else {
                        if (srcError) {
                            $this.attr('src', srcError)
                                .removeAttr(dataError);
                        }

                        $this.removeClass(className);

                        if (typeof errorFunc === 'function') {
                            errorFunc.call(value, value);
                        }

                        /* 防止内存泄露 */
                        newImg = null;
                    }
                });
            },
            _getImgArr = function (className, offset) { /* 获取屏幕内dom数组 */
                var $all = $('.' + className),
                    screenTop = $(window).scrollTop(),
                    screenBottom = screenTop + $(window).height(),
                    domArr = [];

                if (typeof offset !== 'number') {
                    offset = 50;
                }

                $all.each(function (index, element) {
                    var elemTop = $(element).offset().top,
                        elemBottom = elemTop + $(element).height(); /* jQuery可以用outerHeight */

                    if (elemTop <= screenBottom + offset && elemBottom >= screenTop - offset) {  /* 节点顶部在屏幕底部以上 && 节点底部在屏幕顶部以下 */
                        domArr.push(element);
                    }
                });

                return domArr;
            },
            _run = function (className, func) {    /* 触发 */
                clearTimeout(_timeoutId);
                _timeoutId = setTimeout(function () {
                    _lazyLoad(_getImgArr(className), className, dataSrc, func, dataError, errorFunc);
                }, 200);
            },
            _init = function (className, func) {
                _run(className, func);

                $(window).on('scroll' + '.' + _namespace, function () {
                    _run(className, func);
                });
            };

        this.stop = function () {    /* 解绑事件绑定 */
            clearTimeout(_timeoutId);
            $(window).off('scroll' + '.' + _namespace);
        };

        _init(className, func);
    }


    /* 使用测试 */
    var a = new ImgLazyLoad('j-img-1'),
        b = new ImgLazyLoad(
            'j-img-2',
            'data-src-user',
            function (e) {
                console.log('成功', this, this === e);
            },
            'data-error-user',
            function (e) {
                console.log('失败', this, this === e);
            }
        );

    // a.stop();
    // b.stop();
</script>
```

[CodePen demo](https://codepen.io/realgeoffrey/pen/gVLZyg)

>滚动事件代理可以代理在`window`或监控图片加载的滚动节点上。

---
#### jQuery节点跟随屏幕滚动而相对静止
1. `fixed`：

```html
<style>
    .z-affix-top {
        width: 宽度;
        position: fixed;
        left: ;
        margin-left: ;
        top: ;
    }
    .z-affix-bottom {
        width: 宽度;
        position: absolute;
        left: ;
    }
</style>

<script>
    /**
     * 跟随屏幕滚动而相对静止（fixed），当到达底部某距离时「恢复」滚动
     * @constructor
     * @param {Object} $target - 跟屏目标的jQuery对象
     * @param {Number} topOffset - 触发添加topClass的距文档顶部的距离
     * @param {String} topClass - 跟随屏幕的类，要规定节点的宽度、位置（fixed）
     * @param {Number} [bottomOffset = 0] - 触发添加bottomClass的距文档底部的距离
     * @param {String} [bottomClass = ''] - 触底的类，要规定节点的宽度、位置（absolute），top由代码计算获得
     */
    function FollowFixed($target, topOffset, topClass, bottomOffset, bottomClass) {
      if (typeof Date.now !== 'function') {
        Date.now = function () {
          return new Date().getTime();
        };
      }

      var _namespace = Date.now(),  // 事件命名空间
        _isIE = function (num) {    // 判断ie版本
          var dom = document.createElement('b');

          dom.innerHTML = '<!--[if IE ' + num + ']><i></i><![endif]-->';

          return dom.getElementsByTagName('i').length;
        },
        _followFixed = function () {
          var scollTop = $(window).scrollTop(),
            documentHeight = $(document).height(),
            targetHeight = $target.height();   // jQuery可以用outerHeight

          if (scollTop >= topOffset) {    // 滚动距离超过topOffset
            if (!$target.hasClass(bottomClass)) {   // 没有添加bottomClass
              if (documentHeight - ($target.offset().top + targetHeight) > bottomOffset) {    // 节点底部距离文档底部距离 > bottomOffet
                requestAnimationFrame(function () {
                  $target.removeClass(bottomClass).addClass(topClass)
                    .removeAttr('style');
                });
              } else if (bottomClass) {   // 超过bottomOffet,并且bottomClass存在
                requestAnimationFrame(function () {
                  $target.removeClass(topClass).addClass(bottomClass)
                    .css('top', documentHeight - $target.offsetParent().offset().top - targetHeight - bottomOffset);
                });
              }
            } else {    // 添加了bottomClass
              if (scollTop < $target.offset().top) {  // 滚动小于节点
                requestAnimationFrame(function () {
                  $target.removeClass(bottomClass).addClass(topClass)
                    .removeAttr('style');
                });
              }
            }
          } else {
            requestAnimationFrame(function () {
              $target.removeClass(topClass + ' ' + bottomClass)
                .removeAttr('style');
            });
          }
        };

      if (!_isIE(6)) {
        bottomOffset = bottomOffset || 0;
        bottomClass = bottomClass || '';

        _followFixed();

        $(window).on('scroll' + '.' + _namespace, _followFixed);
      }

      this.stop = function () {
        $target.removeClass(topClass + ' ' + bottomClass);
        $(window).off('scroll' + '.' + _namespace);
      };
    }


    /* 使用测试 */
    var a = new FollowFixed($('.target'), $('.target').offset().top, 'z-affix-top', 200, 'z-affix-bottom');

    // a.stop();
</script>
```

[CodePen demo](https://codepen.io/realgeoffrey/pen/LwbMKE)

2. `margin-top`：

```html
<div class="clearfix">
    <div class="father">
        可有可无的、带margin或不带margin的节点
        <div class="target">target内容</div>
        可有可无的、带margin或不带margin的节点，ie6、7下可能需要触发hasLayout
    </div>
    <div class="dependent">
        父级的兄弟节点
    </div>
</div>

<script>
    /**
     * 跟随屏幕滚动而相对静止（margin-top变化）
     * @constructor
     * @param {String} target - 目标节点
     * @param {String} father - 目标节点的父级节点
     * @param {String} dependent - 目标节点的父级节点的兄弟参照物（跟随不超过此参照物）
     */
    function FollowMarginTop(target, father, dependent) {
      if (typeof Date.now !== 'function') {
        Date.now = function () {
          return new Date().getTime();
        };
      }

      var namespace = Date.now(), /* 事件命名空间 */
        $target = $(target),
        startOffset = $target.offset().top,
        targetMarginTop = parseInt($target.css('margin-top'), 10) || 0,
        prevMarginBottom = parseInt($target.prev().css('margin-bottom'), 10) || 0,
        defaultMarginTop = Math.max(targetMarginTop, prevMarginBottom),
        maxMarginTop = $(dependent).height() - $(father).height() + defaultMarginTop; // jQuery可以用outerHeight

      $(window).on('scroll' + '.' + namespace, function () {
        var marginTop = $(window).scrollTop() - startOffset + defaultMarginTop;

        if (marginTop > defaultMarginTop) {
          if (marginTop > maxMarginTop) {
            marginTop = maxMarginTop;
          }
        } else {
          marginTop = defaultMarginTop;
        }

        requestAnimationFrame(function () {
          $target.css({ 'margin-top': marginTop });
        });
      });

      this.stop = function () {
        $target.css({ 'margin-top': targetMarginTop });
        $(window).off('scroll' + '.' + namespace);
      };
    }


    /* 使用测试 */
    var a = new FollowMarginTop('.target', '.father', '.dependent');

    // a.stop();
</script>
```

[CodePen demo](https://codepen.io/realgeoffrey/pen/xvRmov)

#### jQuery弹出toast
>下例把传入的内容当 HTML 解析，只传可信模板。要展示用户输入，用 `.text()` 写入纯文本。样式里的嵌套规则、`rem()` 换算按原项目的预处理器配置编译后再使用。

1. jQuery

```html
<style>
    .样式类 {
        position: fixed;
        _position: absolute;
        left: 50%;
        top: 50%;
        margin-top: -30px;
        margin-left: -450px;
        width: 900px;
        text-align: center;

        p {
            display: inline-block;
            *display: inline;
            *zoom: 1;
            max-width: 840px;
            _width: 840px;
            padding: 15px 30px;
            line-height: 30px;
            font-size: 14px;
            color: #fff;
            word-wrap: break-word;
            background-color: rgba(0, 0, 0, .7);
            filter: progid:DXImageTransform.Microsoft.Gradient(startColorStr=#70000000, endColorStr=#70000000)\9;
            *zoom: 1;
        }
    }
</style>
<script>
    function alertToast() {
        if ($('.j-pop-toast').length === 0) {
            $('body').append('<div class="j-pop-toast 样式类" style="display: none;"><p></p></div>');
        }

        var $toast = $('.j-pop-toast'),
            $text = $toast.children('p'),
            self = alertToast,
            textArr = [],
            i, text;

        clearTimeout(self.setTimeoutId);

        for (i = 0; i < arguments.length; i++) {
            textArr.push(arguments[i]);
        }

        text = textArr.join('<br>');

        $text.html(text);

        setTimeout(function () {
            $toast.fadeIn(1000);
        }, 0);

        self.setTimeoutId = setTimeout(function () {
            $toast.fadeOut(1000);
        }, 2500);
    }


    /* 使用测试 */
    alertToast('<span style="color: red;">red</span>', '哈哈');
</script>
```
2. Zepto

```html
<style>
    .样式类 {
        transition: 1s;
        position: fixed;
        left: 50%;
        top: 50%;
        margin-left: rem(-230);
        margin-top: rem(-49);
        width: rem(460);
        text-align: center;

        p {
            display: inline-block;
            max-width: rem(460);    /*box-sizing: border-box;*/
            min-width: rem(166);
            padding: rem(29) rem(30);
            line-height: rem(40);
            font-size: rem(28);
            color: #fff;
            word-wrap: break-word;
            background-color: rgba(0, 0, 0, .7);
            border-radius: rem(4);
        }
        &.z-hidden {
            visibility: hidden;
            opacity: 0;
        }
    }
</style>
<script>
    function alertToast() {
        if ($('.j-pop-toast').length === 0) {
            $('body').append('<div class="j-pop-toast z-hidden 样式类"><p></p></div>');
        }

        var $toast = $('.j-pop-toast'),
            $text = $toast.children('p'),
            self = alertToast,
            textArr = [],
            i, text;

        clearTimeout(self.setTimeoutId);

        for (i = 0; i < arguments.length; i++) {
            textArr.push(arguments[i]);
        }

        text = textArr.join('<br>');

        $text.html(text);

        setTimeout(function () {
            $toast.removeClass('z-hidden');
        }, 0);

        self.setTimeoutId = setTimeout(function () {
            $toast.addClass('z-hidden');
        }, 2500);
    }


    /* 使用测试 */
    alertToast('<span style="color: red;">red</span>', '哈哈');
</script>
```

#### jQuery全选、取消全选
```html
<div id="j-form">
  <label for="all">
    <input id="all" type="checkbox" name="all">
    全选
  </label>

  <br>

  <label for="1">
    <input id="1" type="checkbox" name="ones" value="1">
    1
  </label>
  <label for="2">
    <input id="2" type="checkbox" name="ones" value="2">
    2
  </label>
  <label for="3">
    <input id="3" type="checkbox" name="ones" value="3">
    3
  </label>
  <label for="a">
    <input id="a" type="checkbox" name="ones" value="a">
    a
  </label>
  <label for="b">
    <input id="b" type="checkbox" name="ones" value="b">
    b
  </label>
</div>

<a href="#" id="j-submit">提交</a>

<script>
  var $allInput = $('#j-form').find('[name="all"]')
  var $oneInput = $('#j-form').find('[name="ones"]')

  $allInput.on('click', function () {
    $oneInput.prop('checked', this.checked)
  })

  $oneInput.on('click', function () {
    var flag = true

    $oneInput.each(function () {
      if (!this.checked) {
        flag = false

        return false
      }
    })

    $allInput.prop('checked', flag)
  })

  // 提交
  $('#j-submit').on('click', function () {
    var arr = []

    $('#j-form').find('[name="ones"]').each(function (index, item) {
      if (item.checked) {
        arr.push($(item).val())
      }
    })

    var data = arr.join(',')

    console.log(data)
  })
</script>
```

#### jQuery点击指定区域以外执行函数
1. jQuery

```js
/**
 * 点击指定区域以外执行函数（一次性）
 * @param {Object} $dom - jQuery节点
 * @param {Function} callback - 回调函数
 * @param {Number} [limit] - 自动失效时间，若没有传或传0则不会自动失效
 * @param {String|Number} [namespace = Date.now()] - 事件命名空间
 */
function beyongOneAct($dom, callback, limit, namespace) {
    if (typeof Date.now !== 'function') {
        Date.now = function () {
            return new Date().getTime();
        };
    }

    namespace = namespace || Date.now();

    if (limit) {
        setTimeout(function () {
            $(document).off('click.' + namespace);
        }, limit);
    }

    $(document).on('click.' + namespace, function (e) {
        if (!$dom.is(e.target) && $dom.has(e.target).length === 0) {    /* 点击不在指定区域内 */
            $(document).off('click.' + namespace);

            if (typeof callback === 'function') {
                callback();
            }
        }
    });
}


/* 使用测试 */
beyongOneAct(
  $('.dom1,#dom2'),
  function () {
    console.log('点击区域外');
  },
  1000
);
```

[CodePen demo](https://codepen.io/realgeoffrey/pen/WVoLVM)

2. Zepto

```js
/**
 * 点击指定区域以外执行函数（一次性）
 * @param {Object} $dom - jQuery节点
 * @param {Function} callback - 回调函数
 * @param {Number} [limit] - 自动失效时间，若没有传或传0则不会自动失效
 * @param {String|Number} [namespace = Date.now()] - 事件命名空间
 */
function beyongOneAct($dom, callback, limit, namespace) {
    if (typeof Date.now !== 'function') {
        Date.now = function () {
            return new Date().getTime();
        };
    }

    namespace = namespace || Date.now();

    if (limit) {
        setTimeout(function () {
            $(document.body).off('click.' + namespace);
        }, limit);
    }

    $(document.body).on('click.' + namespace, function (e) {
        var withinArea = false,
            i;

        for (i = 0; i < $dom.length; i++) {
            if ($dom.get(i) === e.target || $dom.eq(i).has(e.target).length !== 0) {
                withinArea = true;
                break;
            }
        }

        if (!withinArea) {    /* 点击不在指定区域内 */
            $(document.body).off('click.' + namespace);

            if (typeof callback === 'function') {
                callback();
            }
        }
    });
}


/* 使用测试 */
beyongOneAct(
  $('.dom1,#dom2'),
  function () {
    console.log('点击区域外');
  },
  1000
);
```

[CodePen demo](https://codepen.io/realgeoffrey/pen/BXQMbq)

#### jQuery hover展示内容并且可跨越间隙到内容
```html
<div class="j-box">
    <div class="j-trigger">
        hover
    </div>

    <div class="j-bullet" style="display: none;">
        展示内容
    </div>
</div>

<script type="text/javascript">
    var globalObj = {setTimeoutId: ''};

    $(document).on('mouseenter', '.j-trigger', function () {
        clearTimeout(globalObj.setTimeoutId);

        $(this).closest('.j-box').find('.j-bullet').show();
    }).on('mouseleave', '.j-trigger', function () {
        clearTimeout(globalObj.setTimeoutId);

        globalObj.setTimeoutId = setTimeout(function () {
            $('.j-bullet').hide();
        }, 500);
    }).on('mouseenter', '.j-bullet', function () {
        clearTimeout(globalObj.setTimeoutId);
    }).on('mouseleave', '.j-bullet', function () {
        globalObj.setTimeoutId = setTimeout(function () {
            $('.j-bullet').hide();
        }, 100);
    });
</script>
```

[CodePen demo](https://codepen.io/realgeoffrey/pen/QeGYPP)

#### jQuery启动、暂停CSS动画
```html
<style>
    .dom.z-hover {
        animation: func 1s infinite;
    }
    @keyframes func {

    }
</style>

<div class="dom j-dom-1">...</div>
<div class="dom j-dom-2">...</div>

<script>
    /**
     * hover触发animation
     * @constructor
     * @param {String} selector - 选择器
     * @param {String} hoverClass - 类名
     */
    function AnimationHover(selector, hoverClass) {
        if (typeof Date.now !== 'function') {
            Date.now = function () {
                return new Date().getTime();
            };
        }

        var _isStop = false, // 停止动画flag
            _namespace = Date.now(), // 事件命名空间
            _init = function (selector, hoverClass) {
                $(document).on('mouseenter' + '.' + _namespace, selector, function () {
                    $(this).addClass(hoverClass);

                    _isStop = false;
                }).on('mouseleave' + '.' + _namespace, selector, function () {
                    _isStop = true;
                }).on('animationiteration' + '.' + _namespace, selector, function () {
                    if (_isStop) {
                        $(this).removeClass(hoverClass);

                        _isStop = false;
                    }
                });
            };

        _init(selector, hoverClass);

        this.stop = function () {
            $(selector).removeClass(hoverClass);

            $(document).off('mouseenter' + '.' + _namespace + ' ' + 'mouseleave' + '.' + _namespace + ' ' + 'animationiteration' + '.' + _namespace, selector);
        }
    }


    /* 使用测试 */
    var a = new AnimationHover('.j-dom-1', 'z-hover');
    var b = new AnimationHover('.j-dom-2', 'z-hover');

    // a.stop;
    // b.stop;
</script>
```

[CodePen demo](https://codepen.io/realgeoffrey/pen/MNbZzB)

#### jQuery获取`HTTP response header`信息
>下面另发一次 `HEAD` 请求，只能读到这次响应允许脚本访问的头，不含 `Set-Cookie`。同步请求会阻塞页面，改用返回的 Promise 接结果。

```js
/**
 * 获取HTTP response header信息
 * @param {String} [requestName] - 响应头字段名，不区分大小写
 * @returns {Promise} 成功时得到字段值、null（未找到）或全部可读的响应头
 */
function getResponseHeaders(requestName) {
    return $.ajax({
        type: 'HEAD',
        url: window.location.href
    }).then(function (data, status, xhr) {
        return requestName ? xhr.getResponseHeader(requestName) : xhr.getAllResponseHeaders();
    });
}

getResponseHeaders('Content-Type').done(console.log).fail(console.error);
```

#### jQuery修复HTML标签`placeholder`属性无效
>旧版浏览器的兼容写法。直接把提示写入 `value` 可能随表单一起提交，还会混淆同名的真实输入。现代浏览器直接设置 `placeholder`，并保留表单标签。

```js
/**
 * 修复HTML标签`placeholder`属性无效
 * @param {Object} [$dom = $('input, textarea')] - jQuery节点
 */
function fixPlaceholder($dom) {
    $dom = $dom || $('input, textarea');

    if (!('placeholder' in document.createElement('input'))) {
        $dom.each(function (index, element) {
            var placeText = $(element).attr('placeholder');

            if ($(element).val() === '') {
                $(element).val(placeText);
            }

            $(this).on('focus', function () {
                if ($(this).val() === placeText) {
                    $(this).val('');
                }
            }).on('blur', function () {
                if ($(this).val() === '') {
                    $(this).val(placeText);
                }
            });
        });
    }
}
```

#### jQuery模拟手机旋转（使页面都以「横屏」展示）
```html
<style>
    .dom {
        position: fixed;
        top: 0;
        left: 0;
    }
    .z-reversal {
        top: 50%;
        left: 50%;
        /*margin: 0;*/
        -webkit-transform: translate(-50%, -50%) rotate(90deg);
        transform: translate(-50%, -50%) rotate(90deg);
    }
</style>

<div class="dom" id="j-dom-1">...</div>
<div class="dom" id="j-dom-2">...</div>

<script type="text/javascript">
    /**
     * 横屏展示
     * @constructor
     * @param {String} selector - 选择器
     * @param {String} className - 旋转类
     */
    var ReversalAct = function (selector, className) {
        if (typeof Date.now !== 'function') {
            Date.now = function () {
                return new Date().getTime();
            };
        }

        var _setTimeoutId1 = '',
            _setTimeoutId2 = '',
            _namespace = Date.now(),
            _resizeEvent = 'onorientationchange' in window ? 'orientationchange' : 'resize',
            _portraitFunc = function (selector, className) {    /* 屏幕高度>宽度（竖屏），增加「顺时针旋转90度的类」 */
                var $dom = $(selector);

                if ($(window).height() > $(window).width()) {
                    $dom.addClass(className);
                } else {
                    $dom.removeClass(className);
                }
            },
            _resizeFunc = function (selector) {   /* 设置高宽的值（边长较长的一边设置为宽度，较短的设置为高度） */
                var wHeight = $(window).height(),
                    wWidth = $(window).width(),
                    i;

                if (wHeight > wWidth) {
                    i = wHeight;
                    wHeight = wWidth;
                    wWidth = i;
                }

                $(selector).css({'width': wWidth + 'px', 'height': wHeight + 'px'});
            },
            _bindEvent = function (selector, className) {
                $(window).on('resize' + '.' + _namespace, function () {
                    clearTimeout(_setTimeoutId2);

                    _setTimeoutId2 = setTimeout(function () {
                        _resizeFunc(selector);
                    }, 500);
                }).on(_resizeEvent + '.' + _namespace, function () {
                    clearTimeout(_setTimeoutId1);

                    _setTimeoutId1 = setTimeout(function () {
                        _portraitFunc(selector, className);
                    }, 500);
                });
            },
            _init = function (selector, className) {
                _bindEvent(selector, className);
                _resizeFunc(selector);
                _portraitFunc(selector, className);
            };

        _init(selector, className);

        this.stop = function () {
            $(window).off('resize' + '.' + _namespace)
                .off(_resizeEvent + '.' + _namespace);

            $(selector).removeClass(className)
                .removeAttr('style');
        };
    };


    /* 使用测试 */
    var a = new ReversalAct('#j-dom-1, #j-dom-2', 'z-reversal');

    // a.stop();
</script>
```
>若对不是全屏的节点使用旋转函数，则需要给节点设置：`width: 宽度 !important;height: auto !important;`。
