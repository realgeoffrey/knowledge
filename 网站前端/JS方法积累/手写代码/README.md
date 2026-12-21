# JS手写代码

>题目可参考：<https://bigfrontend.dev/zh>。

## 目录
1. 原生代码实现

    1. [手写`Object.create`](#手写objectcreate)
    1. [手写`instanceof`或`Object.prototype.isPrototypeOf`](#手写instanceof或objectprototypeisprototypeof)
    1. [手写`new`](#手写new)
    1. [手写`Promise`、`Promise.prototype.then/catch/finally`](#手写promisepromiseprototypethencatchfinally)
    1. [手写`Promise.resolve/reject/all/any/race/allSettled`](#手写promiseresolverejectallanyraceallsettled)
    1. [手写`Function.prototype.call/apply`](#手写functionprototypecallapply)
    1. [手写`Function.prototype.bind`](#手写functionprototypebind)
    1. [手写`Array.prototype.reduce`](#手写arrayprototypereduce)
    1. [手写`JSON.stringify`](#手写jsonstringify)
1. 功能

    1. [深复制（深拷贝）](#深复制深拷贝)
    1. [柯里化](#柯里化)
    1. [防抖函数、节流函数](#防抖函数节流函数)
    1. [小数加法](#小数加法)
    1. [大数加法](#大数加法)
    1. [`loadScript`（类似webpack实现`import()`的JSONP+缓存）](#loadscript类似webpack实现import的jsonp缓存)
    1. [`loadScript`支持超时重试](#loadscript支持超时重试)
    1. [函数组合compose、pipe](#函数组合composepipe)
1. 模拟实现

    1. [实现Koa的洋葱模型compose](#实现koa的洋葱模型compose)
    1. [实现`memo`](#实现memo)
    1. [实现`EventEmitter`（不返回取消方法）](#实现eventemitter不返回取消方法)
    1. [实现`EventEmitter`（返回取消方法）](#实现eventemitter返回取消方法)
    1. [调度器任务并发（单任务插入）](#调度器任务并发单任务插入)
    1. [调度器任务并发（多任务插入）](#调度器任务并发多任务插入)
    1. [多任务同时执行且按顺序输出结果](#多任务同时执行且按顺序输出结果)
    1. [任务队列链式调用和取消](#任务队列链式调用和取消)
1. 代码题

    1. [解压字符串](#解压字符串)
    1. [HEX转换为RGBA](#hex转换为rgba)
    1. [n从1开始，每个操作可以对n加1或加倍，如果要使n是任意数，最少需要几个操作](#n从1开始每个操作可以对n加1或加倍如果要使n是任意数最少需要几个操作)
    1. [实现`_.get(object, path, [defaultValue])`](#实现_getobject-path-defaultvalue)
    1. [洗牌算法shuffle](#洗牌算法shuffle)
    1. [对角线打印二维数组](#对角线打印二维数组)
    1. [添加千位分隔符](#添加千位分隔符)
    1. [下划线转驼峰](#下划线转驼峰)
    1. [判断同花顺](#判断同花顺)
    1. [模版字符串替换](#模版字符串替换)
    1. [将二维数组两两拼接](#将二维数组两两拼接)
    1. [拆分一维数组](#拆分一维数组)
1. DOM相关

    1. [遍历所有元素](#遍历所有元素)
    1. [DOM转JSON](#dom转json)
1. react自定义Hook

    1. [`useDebounce`（值）](#usedebounce值)
    1. [`useTimeout`](#usetimeout)
    1. [`useScroll`](#usescroll)
    1. [`useClickOutside`](#useclickoutside)
    1. [`useHover`（`useFocus`一样）](#usehoverusefocus一样)
    1. [`useIsFirstRender`](#useisfirstrender)
    1. [`usePrevious`](#useprevious)
    1. [`useUpdateEffect`](#useupdateeffect)
    1. [`useToggle`](#usetoggle)
    1. [`useArray`](#usearray)
    1. [`usePersistCallback`](#usepersistcallback)
    1. [`useCountdown`](#usecountdown)

---
### 手写`Object.create`
```js
function create(proto, propertiesObject) {
  if (proto !== null && typeof proto !== "object" && typeof proto !== "function") {
    throw new TypeError("Prototype must be an object or null");
  }

  const obj = { __proto__: proto }; // 对象字面量语法，可直接设置 null 原型
  if (propertiesObject !== undefined) Object.defineProperties(obj, propertiesObject);

  return obj;
}
```

### 手写`instanceof`或`Object.prototype.isPrototypeOf`
这里只模拟普通构造函数的原型链判断，假设 `constructor.prototype` 是对象。原生 `instanceof` 还会处理绑定函数和自定义的 `Symbol.hasInstance`。
```js
function myInstanceof(obj, constructor) {
  if (obj === null || (typeof obj !== "object" && typeof obj !== "function")) { return false; }

  // 取对象的原型，避免 __proto__ 被同名属性遮蔽
  let proto = Object.getPrototypeOf(obj);

  // 沿着原型链向上查找，直到找到构造函数的原型或到达原型链的顶部（null）
  while (proto) {
    if (proto === constructor.prototype) {
      return true;
    }
    proto = Object.getPrototypeOf(proto);
  }
  return false;
}
```

### 手写`new`
```js
// 演示具有对象原型且可用 apply 调用的普通构造函数。
function myNew(constructor, ...args) {
  // 创建一个以 constructor.prototype 为原型的空对象
  const obj = Object.create(constructor.prototype);

  // 调用构造函数（obj绑定到this上）
  const value = Reflect.apply(constructor, obj, args);

  // 若构造函数返回是 对象，则返回；否则返回obj
  return (value !== null && typeof value === "object") || typeof value === "function" ? value : obj;
}
```

### 手写`Promise`、`Promise.prototype.then/catch/finally`
先登记回调，拿到结果后再把回调放进微任务队列。若登记时已经有结果，直接排进微任务队列。这里只演示状态变化和链式调用，省略子类、宿主对未处理拒绝的报告等细节。

```js
class MyPromise {
  status = "pending";
  value;
  callbacks = [];

  constructor(executor) {
    if (typeof executor !== "function") throw new TypeError("executor 必须是函数");
    this.run(executor);
  }

  run(executor) {
    // 即使 resolve 收到的 Promise 还在等结果，之后再调 reject 也无效
    let called = false;
    const reject = (reason) => {
      if (called) return;
      called = true;
      this.settle("rejected", reason);
    };
    const resolve = (value) => {
      if (called) return;
      called = true;
      try {
        if (value === this) throw new TypeError("不能用自身解决 Promise");
        const then = value != null && (typeof value === "object" || typeof value === "function")
          ? value.then : undefined;
        if (typeof then === "function") {
          queueMicrotask(() => this.run((ok, fail) => Reflect.apply(then, value, [ok, fail])));
        } else {
          this.settle("fulfilled", value);
        }
      } catch (error) {
        this.settle("rejected", error);
      }
    };

    try {
      executor(resolve, reject);
    } catch (error) {
      reject(error);
    }
  }

  settle(status, value) {
    this.status = status;
    this.value = value;
    this.callbacks.forEach(callback => queueMicrotask(callback));
    this.callbacks = [];
  }

  then(onFulfilled, onRejected) {
    return new MyPromise((resolve, reject) => {
      const callback = () => {
        const ok = this.status === "fulfilled";
        const handler = ok ? onFulfilled : onRejected;
        if (typeof handler !== "function") {
          if (ok) resolve(this.value);
          else reject(this.value);
          return;
        }
        try {
          resolve(handler(this.value));
        } catch (error) {
          reject(error);
        }
      };

      if (this.status === "pending") this.callbacks.push(callback);
      else queueMicrotask(callback);
    });
  }

  catch(onRejected) {
    return this.then(undefined, onRejected);
  }

  static resolve(value) {
    if (value instanceof MyPromise) return value;
    return new MyPromise(resolve => resolve(value));
  }

  finally(onFinally) {
    if (typeof onFinally !== "function") return this.then();
    // 清理成功，继续传原来的值或错误。清理失败，改传清理时的错误。
    return this.then(
      value => MyPromise.resolve(onFinally()).then(() => value),
      reason => MyPromise.resolve(onFinally()).then(() => { throw reason; }),
    );
  }
}

let finish;
const p = new MyPromise(resolve => { finish = resolve; });
p.then(() => console.log(1));
finish();
console.log(0);
queueMicrotask(() => console.log(2)); // 依次输出 0、1、2

new MyPromise((resolve, reject) => reject("X"))
  .finally(() => {})
  .catch(reason => console.assert(reason === "X"));
```

### 手写`Promise.resolve/reject/all/any/race/allSettled`
>下面按普通 `Promise` 演示。组合方法先把输入展开成数组，假设遍历能正常结束。空输入时，`all`、`allSettled` 成功并得到 `[]`，`any` 以 `AggregateError` 拒绝，`race` 一直处于 pending。组合方法提前结束不会自动取消其余任务。

1. `Promise.resolve`

    ```js
    Promise.myResolve = function (value) {
      if (value instanceof Promise && value.constructor === Promise) {
        return value;
      }
      return new Promise((resolve) => {
        resolve(value);
      });
    };
    ```
2. `Promise.reject`

    ```js
    Promise.myReject = function (reason) {
      return new Promise((resolve, reject) => {
        reject(reason);
      });
    };
    ```
3. `Promise.all`

    ```js
    Promise.myAll = function (iterable) {
      return new Promise((resolve, reject) => {
        const promises = [...iterable]; // 将可迭代对象转换为数组
        const results = Array.from({length: promises.length}); // 存储所有 Promise 对象的完成信息
        let fulfilledCount = 0;

        if (promises.length === 0) {
          resolve(results);
        }

        promises.forEach((promise, index) => {
          Promise.resolve(promise).then(
            (result) => {
              results[index] = result;
              fulfilledCount++;

              if (fulfilledCount === promises.length) {
                resolve(results); // 所有 Promise 对象都解析时，解析结果数组
              }
            },
            (error) => {
              reject(error); // 任何一个 Promise 对象被拒绝时，立即拒绝并返回原因
            },
          );
        });
      });
    };
    ```
4. `Promise.any`

    ```js
    Promise.myAny = function (iterable) {
      return new Promise((resolve, reject) => {
        const promises = [...iterable]; // 将可迭代对象转换为数组
        const errors = Array.from({length: promises.length}); // 存储所有 Promise 对象的失败信息
        let rejectedCount = 0;

        if (promises.length === 0) {
          reject(new AggregateError([], "All promises were rejected"));
        }

        promises.forEach((promise, index) => {
          Promise.resolve(promise).then(
            (result) => {
              resolve(result); // 只要有一个 Promise 解析，立即解析结果
            },
            (error) => {
              errors[index] = error;
              rejectedCount++;

              if (rejectedCount === promises.length) {
                reject(new AggregateError(errors, "All promises were rejected")); // 所有 Promise 对象都被拒绝时，拒绝并返回一个 AggregateError 对象
              }
            },
          );
        });
      });
    };
    ```
5. `Promise.race`

    ```js
    Promise.myRace = function (iterable) {
      return new Promise((resolve, reject) => {
        const promises = [...iterable]; // 将可迭代对象转换为数组

        promises.forEach((promise) => {
          Promise.resolve(promise).then(
            (result) => {
              resolve(result); // 只要有一个 Promise 解析，立即解析结果
            },
            (error) => {
              reject(error); // 只要有一个 Promise 被拒绝，立即拒绝并返回原因
            },
          );
        });
      });
    };
    ```
6. `Promise.allSettled`

    ```js
    Promise.myAllSettled = function (iterable) {
      return new Promise((resolve, reject) => {
        const promises = [...iterable]; // 将可迭代对象转换为数组
        const results = Array.from({length:promises.length}); // 存储所有 Promise 对象的完成信息或失败信息
        let settledCount = 0;

        if (promises.length === 0) {
          resolve([]);
        }

        promises.forEach((promise, index) => {
          Promise.resolve(promise)
            .then(
              (result) => {
                results[index] = { status: "fulfilled", value: result }; // 存储解析的结果
              },
              (err) => {
                results[index] = { status: "rejected", reason: err }; // 存储拒绝的原因
              },
            )
            .finally(() => {
              settledCount++; // 增加已经解析或拒绝的 Promise 对象数量

              if (settledCount === promises.length) {
                resolve(results); // 所有 Promise 对象都解析或拒绝时，解析并返回结果数组
              }
            });
        });
      });
    };
    ```

### 手写`Function.prototype.call/apply`
>把函数临时挂到对象上，可以模拟方法调用。这里假设传入的是可扩展的普通对象。原始值、`null`、`undefined` 和不可扩展对象交给 `Reflect.apply`，让被调函数按自身的严格模式处理 `this`。

1. `Function.prototype.call`

    ```js
    Function.prototype.myCall = function (context, ...args) {
      if (context == null || Object(context) !== context || !Object.isExtensible(context)) {
        return Reflect.apply(this, context, args);
      }

      const uniqueKey = Symbol();
      Object.defineProperty(context, uniqueKey, { value: this, configurable: true });
      try {
        return context[uniqueKey](...args);
      } finally {
        delete context[uniqueKey]; // 即使被调函数抛错也要清理
      }
    };
    ```
2. `Function.prototype.apply`

    ```js
    Function.prototype.myApply = function (context, args) {
      // 省略、传 null 或 undefined 都表示无参数。其他值按类数组对象的 length 和索引读取
      return Reflect.apply(this, context, args ?? []);
    };
    ```

### 手写`Function.prototype.bind`
>用 `new.target` 区分构造调用和普通调用。这里只模拟绑定 `this`、预置参数和 `new` 的行为。普通包装函数仍有自己的 `prototype`，`name`、`length` 等也和原生绑定函数不同。包装函数可以被 `extends` 继承，原生绑定函数通常没有可供继承的 `prototype`。

```js
Function.prototype.myBind = function (context, ...args) {
  const func = this; // 当前函数
  if (typeof func !== "function") throw new TypeError("需要传入函数");

  function BoundFunction(...innerArgs) {
    const allArgs = [...args, ...innerArgs];
    if (new.target) {
      // 构造调用忽略绑定的 this，保留预置参数
      return Reflect.construct(func, allArgs, new.target === BoundFunction ? func : new.target);
    }
    return Reflect.apply(func, context, allArgs);
  }

  Object.defineProperty(BoundFunction, Symbol.hasInstance, {
    value: function (obj) {
      // 继承此方法的子类应检查自己的原型链
      return this === BoundFunction
        ? obj instanceof func
        : Function.prototype[Symbol.hasInstance].call(this, obj);
    },
  });

  return BoundFunction;
};
```

### 手写`Array.prototype.reduce`
```javascript
Array.prototype.myReduce = function (callback, current) {
  "use strict";
  if (this === null || this === undefined) { throw TypeError("Array receiver is null or undefined"); }
  const arr = Object(this);
  const integerLength = Math.trunc(+arr.length) || 0;
  const length = Math.min(Math.max(integerLength, 0), Number.MAX_SAFE_INTEGER);
  if (typeof callback !== "function") { throw TypeError("callback must be a function"); }

  let i = 0;
  if (arguments.length < 2) {
    while (i < length && !(i in arr)) i++;
    if (i === length) throw TypeError("Reduce of empty array with no initial value");
    current = arr[i++];
  }

  for (; i < length; i++) {
    if (i in arr) current = callback(current, arr[i], i, arr);
  }

  return current;
};
```

### 手写`JSON.stringify`
>e.g. 订单号`9007199254740993n`，直接`JSON.stringify`会报错。若先转成`Number`，就变成了`9007199254740992`，查到的可能是别人的订单。所以这里约定前后端用字符串传订单号，下面的使用测试也只给这次`JSON.stringify`传`replacer`。

```js
// 模拟普通对象、数组和原始值。省略包装对象、通用 replacer 和缩进参数
function stringify(data, stack = new WeakSet(), key = "") {
  // 每个位置只调用一次 toJSON，即使它返回自身。最外层的 key 是空字符串
  if (data !== null && (typeof data === "object" || typeof data === "function")) {
    const toJSON = data.toJSON;
    if (typeof toJSON === "function") data = Reflect.apply(toJSON, data, [key]);
  }
  // 本例约定长整数存成十进制字符串，避免转 Number 时丢位
  if (typeof data === "bigint") return JSON.stringify(String(data));

  // String
  if (typeof data === "string") { return JSON.stringify(data); } // 复用字符串转义

  // Number
  if (data !== data) { return "null"; }  // NaN
  if (data === Infinity || data === -Infinity) { return "null"; }
  if (typeof data === "number") { return `${data}`; }

  // Boolean
  if (typeof data === "boolean") { return `${data}`; }

  // null
  if (data === null) { return "null"; }

  // 顶层无法表示的值返回 undefined，由上一层决定是跳过还是补 null
  if (typeof data !== "object") return undefined;
  if (stack.has(data)) throw new TypeError("Converting circular structure to JSON");

  stack.add(data);
  try {
    const items = [];
    if (Array.isArray(data)) {
      const length = data.length;
      for (let i = 0; i < length; i++) {
        items.push(stringify(data[i], stack, String(i)) ?? "null");
      }
      return "[" + items.join(",") + "]";
    }

    for (const name of Object.keys(data)) {
      const value = stringify(data[name], stack, name);
      if (value !== undefined) items.push(JSON.stringify(name) + ":" + value);
    }
    return "{" + items.join(",") + "}";
  } finally {
    stack.delete(data); // 只检查当前路径。同一个对象可以出现在两个并列属性中
  }
}
```

<details>
<summary>使用测试</summary>

```js
function l2() {}
var l3 = function () {};
var l4 = () => {};
var obj = {
  a: null,
  b: undefined,
  c: false,
  d: 4,
  e: "e",
  f: Symbol("f"),
  g: 9007199254740993n,
  h: {
    h1: 8,
    h2: Symbol("h2"),
    h3: undefined,
    h4: () => {},
  },
  i: ["i", 9, Symbol("i"), undefined, () => {}],
  j: new Date(),
  k: /^[abcdefghijk]*/gim,
  l: {
    l0: console.log,
    l1: l2.bind(),
    l2: l2,
    l3: l3,
    l4: l4,
    l5: function () {},
    l6() {},
    l7: () => {},
    l8: (_) => "l8",
    l9: (_) => ({}),
    l10: (a) => a,
    l11: (a) => ({ a }),
  },

  m: new Set(["m", 13, ["m", 13]]),
  n: new Map([
    [1, { n: 1 }],
    [{ n: 1 }, 14],
  ]),
};
const replacer = (key, value) => typeof value === "bigint" ? String(value) : value;
// obj.h.h5 = obj;
// obj.i.push(obj)

const json = JSON.stringify(obj, replacer);
console.assert(stringify(obj) === json);
console.assert(BigInt(JSON.parse(json).g) === obj.g);
const skip = { toJSON() { return undefined; } };
console.assert(stringify({ skip, list: [skip] }) === '{"list":[null]}');
```
</details>

---
### 深复制（深拷贝）
下面复制普通对象、数组、`Date`、`RegExp`、`Map` 和 `Set`。保留循环引用和共享引用，`Map` 的键和值都复制。只处理自有可枚举属性（包括 Symbol 键），读取 getter 后复制它的值。函数沿用原引用，自定义类的私有字段等不在例子范围内。

```js
function cloneDeep(obj, weakmap = new WeakMap()) {
  // 函数保留原引用，复制源码拿不到闭包里的变量
  if (obj === null || typeof obj !== "object") return obj;
  if (weakmap.has(obj)) return weakmap.get(obj);

  let newObj;
  if (Array.isArray(obj)) {
    newObj = new Array(obj.length); // 保留末尾的空位
  } else if (obj instanceof Date) {
    newObj = new Date(obj.getTime());
  } else if (obj instanceof RegExp) {
    newObj = new RegExp(obj.source, obj.flags);
    newObj.lastIndex = obj.lastIndex;
  } else if (obj instanceof Map) {
    newObj = new Map();
  } else if (obj instanceof Set) {
    newObj = new Set();
  } else {
    newObj = Object.getPrototypeOf(obj) === null ? Object.create(null) : {};
  }

  // 先缓存再递归。集合里也可能放着它自己
  weakmap.set(obj, newObj);
  if (obj instanceof Map) {
    for (const [key, value] of obj) {
      newObj.set(cloneDeep(key, weakmap), cloneDeep(value, weakmap));
    }
  } else if (obj instanceof Set) {
    for (const value of obj) newObj.add(cloneDeep(value, weakmap));
  }

  for (const key of Reflect.ownKeys(obj)) {
    if (!Object.prototype.propertyIsEnumerable.call(obj, key)) continue;
    Object.defineProperty(newObj, key, {
      value: cloneDeep(obj[key], weakmap),
      enumerable: true,
      writable: true,
      configurable: true,
    });
  }
  return newObj;
}
```

<details>
<summary>使用测试</summary>

```js
function l2() {}
var l3 = function () {};
var l4 = () => {};
var obj = {
  a: null,
  b: undefined,
  c: false,
  d: 4,
  e: "e",
  f: Symbol("f"), // structuredClone不支持
  g: 7n,
  h: { h: 8 },
  i: ["i", 9],
  j: new Date(),
  k: /^[abcdefghijk]*/gim,
  l: {
    // structuredClone不支持
    l0: console.log,
    l1: l2.bind(),
    l2: l2,
    l3: l3,
    l4: l4,
    l5: function () {},
    l6() {},
    l7: () => {},
    l8: (_) => "l8",
    l9: _ => ({}),
    l10: (a) => a,
    l11: (a) => ({ a }),
  },

  m: new Set(["m", 13, ['m', 13]]),
  n: new Map([
    [1, { n: 1 }],
    [{ n: 1 }, 14],
  ]),
};
obj.h.h2 = obj;

obj.n.set(obj.h, obj.m);
obj.m.add(obj);
const copy = cloneDeep(obj);
console.assert(copy !== obj && copy.h.h2 === copy);
console.assert(copy.n.get(copy.h) === copy.m && copy.m.has(copy));
console.assert(copy.m !== obj.m && copy.n !== obj.n);

const add = x => y => x + y;
console.assert(cloneDeep({ plusOne: add(1) }).plusOne(2) === 3);
```
</details>

### 柯里化
1. 柯里化

    ```js
    function curry(fn) {
      return function curried(...args) {
        // 实参个数达到原函数的形参个数，则直接执行原函数
        if (args.length >= fn.length) { // 注意：fn.length的形参计算规则（针对默认值的参数之前，不包含剩余参数，形参的解构仅算一个参数数量）
          return fn.apply(this, args);
        }
        // 否则返回一个新的函数，继续接收剩余的参数
        else {
          return function (...remainingArgs) {
            return curried.apply(this, [...args, ...remainingArgs]);
          };
        }
      };
    }
    ```
2. 支持占位符的柯里化

    ```js
    // 支持占位符
    function curry(fn, placeholder = curry.placeholder) {
      return function curried(...args) {
        // 实参个数达到原函数的形参个数 && 都不是占位符，则直接执行原函数
        if (args.length >= fn.length && args.slice(0, fn.length).every((arg) => arg !== placeholder)) {
          return fn.apply(this, args);
        }
        // 否则返回一个新的函数，继续接收剩余的参数
        else {
          return function (...remainingArgs) {
            return curried.apply(
              this,
              args
                .map((arg) => arg === placeholder && remainingArgs.length ? remainingArgs.shift() : arg) // null、undefined 也是传入的实参
                .concat(remainingArgs)
            );
          };
        }
      };
    }

    curry.placeholder = Symbol("_"); // 定义占位符
    ```

    <details>
    <summary>使用测试</summary>

    ```js
    const _ = curry.placeholder;

    const fn = curry(function (a, b, c, d, e) {
      return [a, b, c, d, e];
    });

    // 验证 输出全部都是 [1, 2, 3, 4, 5]
    console.log(fn(1, 2, 3, 4, 5, _, _));
    console.log(fn(1, 2, 3, 4, 5));
    console.log(fn(_, 2, 3, 4, 5)(1));
    console.log(fn(1, _, 3, 4, 5)(2));
    console.log(fn(1, 2, 3, 4, 5));
    console.log(fn(1, 2, 3, _, 5)(4));
    console.log(fn(1, _, 3)(_, 4)(2)(5));
    console.log(fn(_, 2)(_, _, 4)(1)(3)(5));
    console.log(fn(_, 2)(_, 3, _, _)(1)(4)(5));
    console.log(fn(1, 2, _, _)(3)(4)(5));
    console.log(fn(1, _, _)(_, 3)(2)(4)(5));
    console.log(fn(1, 2)(3, 4, 5));
    console.log(fn(_, _)(_, _, 3, 4, 5)(1, 2));
    console.log(fn(_, _)(_, _, 3, 4, 5, _, _, _)(1, 2));
    console.log(fn(_, 2, 3, 4, 5)()(1, _, _, _, 6, _, 7));
    ```
    </details>

### 防抖函数、节流函数
1. 防抖函数

    ```js
    function debounce(func, delay) {
      let timeoutId;

      return function (...args) {
        clearTimeout(timeoutId);

        timeoutId = setTimeout(() => {
          func.apply(this, args);
        }, delay);
      };
    }
    ```

    ><details>
    ><summary>一段时间内，第一次调用执行方法 1，再调用执行方法 2。</summary>
    >
    >```js
    >function execute2(fn1, fn2, timeout) {
    >  let flag = false;
    >
    >  return function (...args) {
    >    if (!flag) {
    >      fn1.apply(this, args); // 第一次执行的函数
    >      flag = true;
    >      setTimeout(() => {
    >        flag = false;
    >      }, timeout);
    >    } else {
    >      fn2.apply(this, args); // 后续执行的函数
    >    }
    >  };
    >}
    >```
    ></details>
2. 节流函数

    1. 解法一

        第一次立即执行。间隔内再次调用，记住最后一次调用的参数和 `this`，等间隔结束再执行。

        ```js
        function throttle(func, wait) {
          let timer = null;
          let pending = null;

          function invoke(context, args) {
            timer = setTimeout(() => {
              timer = null;
              if (pending) {
                const last = pending;
                pending = null;
                invoke(last.context, last.args);
              }
            }, wait);
            return func.apply(context, args);
          }

          return function (...args) {
            if (timer === null) return invoke(this, args);
            pending = { context: this, args };
          };
        }
        ```
    2. 解法二

        简版。第一次立即执行，间隔内的调用直接忽略，不重新计时。

        ```js
        function throttle(fn, delay) {
          let lastTime = -Infinity;

          return function (...arg) {
            const nowTime = performance.now();
            if (nowTime - lastTime >= delay) {
              lastTime = nowTime;
              return fn.apply(this, arg);
            }
          };
        }
        ```

### 小数加法
`0.29 * 100` 得到 `28.999999999999996`。手写时可以先对齐小数位，去掉小数点，按整数加完再把小数点放回去。位数较多或需要保留末尾的 0 时，传原始字符串。已经转成 `Number` 丢失的精度无法恢复。

```js
// 传普通十进制数或字符串，结果用字符串保留小数位，支持负数
function decimalSum(...nums) {
  const parts = nums.map(num => {
    const str = String(num);
    if (!/^[+-]?\d+(\.\d+)?$/.test(str)) throw new TypeError("请传普通十进制数");
    return str.split(".");
  });
  const places = Math.max(0, ...parts.map(([, fraction = ""]) => fraction.length));
  const sum = parts.reduce((total, [integer, fraction = ""]) => {
    return total + BigInt(integer + fraction.padEnd(places, "0"));
  }, 0n);

  if (!places) return String(sum);
  const sign = sum < 0n ? "-" : "";
  const digits = String(sum < 0n ? -sum : sum).padStart(places + 1, "0");
  return sign + digits.slice(0, -places) + "." + digits.slice(-places);
}

console.assert(decimalSum("0.29", "-0.28") === "0.01");
console.assert(decimalSum("-1.2", "0.25") === "-0.95");
```

要处理科学计数法，可以直接用 decimal.js。传原始字符串，例如 `new Decimal("1e-7").plus("0.29").toFixed(7)` 得到 `"0.2900001"`。

### 大数加法
><https://bigfrontend.dev/zh/problem/add-BigInt-string>

只处理非负十进制整数。超过安全整数范围时传字符串，避免先转 `Number` 丢失精度。

```js
function bigIntSum(...nums) {
  const result = [];

  // [12,34,567] -> [['1','2'], ['3','4'], ['5','6','7']]
  const numsArr = nums.map((num) => {
    const digits = String(num);
    if (!/^\d+$/.test(digits)) throw new TypeError("请传非负十进制整数");
    return digits.split("");
  });

  let carry = 0; // 进位

  while (
    numsArr.some((numArr) => {    // 还有没有处理完毕的数字
      return numArr.length > 0;
    }) ||
    carry
  ) {
    const sum = numsArr.reduce((pre, numArr) => {
      return pre + Number(numArr.pop() || 0);
    }, carry);

    result.push(sum % 10);
    carry = Math.floor(sum / 10);
  }

  return result.reverse().join("").replace(/^0+(?=\d)/, "") || "0";
}
```

### `loadScript`（类似webpack实现`import()`的JSONP+缓存）
这里只演示动态插入经典脚本、复用同一地址的加载结果。`load` 只能说明脚本加载完成，不能保证业务代码没抛错。JSONP 还需要服务端返回调用约定回调的代码。

```js
// 缓存已加载的脚本（以[加载地址src, Promise实例]存储）
const loadedScripts = new Map();

function loadScript(src) {
  // 如果已经加载过，则直接返回缓存的Promise
  if (loadedScripts.has(src)) {
    return loadedScripts.get(src);
  }

  // 创建一个新的Promise
  const promise = new Promise((resolve, reject) => {
    // 插入经典脚本
    const script = document.createElement("script");
    script.src = src;

    // 当脚本加载成功时，解析Promise
    script.onload = () => {
      resolve(script);
    };

    // 当脚本加载失败时，拒绝Promise
    script.onerror = () => {
      script.remove();
      reject(new Error(`加载脚本失败: ${src}`));
    };

    document.head.append(script);
  });

  // 将Promise存储到缓存中
  loadedScripts.set(src, promise);
  promise.catch(() => loadedScripts.delete(src)); // 失败后允许再次加载
  return promise;
}
```

<details>
<summary><del><code>loadScript</code>（JSONP+缓存+错误重试、超时重试）</del></summary>

>移除 `<script>` 或清掉监听器不保证终止已经发起的加载，超时重试可能让脚本执行多次。仅用于允许重复执行的脚本。

```js
// 缓存已加载的脚本（以[加载地址src, Promise实例]存储）
const loadedScripts = new Map();

function loadScript(src, reTryTimes = 5, timeout = 1000) {
  // 如果已经加载过，则直接返回缓存的Promise
  if (loadedScripts.has(src)) {
    return loadedScripts.get(src);
  }

  // 创建一个新的Promise
  const promise = new Promise((resolve, reject) => {
    let jsonp = new Jsonp(reTryTimes, timeout);

    // 创建一个可取消的jsonp（参数：重试次数, 超时时间）
    function Jsonp(times, ms) {
      let timeoutId;
      // 超时重试（假设，超时之后脚本不会执行 或 执行多次无副作用，因为动态加载的<script>不能被外界终止）
      if (times > 0 && ms > 0) {
        timeoutId = setTimeout(() => {
          jsonp.cancel();
          jsonp = new Jsonp(times - 1, ms); // 或传超时间：0（仅支持超时一次）
        }, timeout);
      }

      const now = Date.now();

      // JSONP
      let script = document.createElement("script");
      script.src = src;

      // 当脚本加载成功时
      script.onload = () => {
        clearTimeout(timeoutId);
        resolve(script);
      };

      // 当脚本加载失败时
      script.onerror = () => {
        clearTimeout(timeoutId);
        // 错误重试：若 能重试 && 在超时时间内，则重试
        if (times > 0 && Date.now() - now < ms) {
          jsonp.cancel();
          jsonp = new Jsonp(times - 1, ms); // 或传剩余时间：ms - (Date.now() - now)
        } else {
          reject(new Error(`加载脚本失败: ${src}`));
        }
      };

      document.head.append(script);

      return {
        cancel: () => {
          script.onload = script.onerror = null;
          document.head.removeChild(script); // 或：script.remove()
          script = null;
        },
      };
    }
  });

  // 将Promise存储到缓存中
  loadedScripts.set(src, promise);
  return promise;
}
```
</details>

### `loadScript`支持超时重试
这里每次给 `import()` 限定等待时间，`retryTimes` 表示首次尝试之外的重试次数。`Promise.race` 超时不会取消导入。再次导入同一个 URL 可能复用之前的加载结果，模块执行时抛出的错误也会被缓存，所以重试不保证重新请求或执行。

```js
const loadScript = async (modulePath, timeoutMs = 10000, retryTimes = 3) => {
  if (!Number.isInteger(retryTimes) || retryTimes < 0) throw new RangeError("重试次数必须是非负整数");
  for (let i = 0; i <= retryTimes; i++) {
    let timer;
    try {
      const timeout = new Promise((_, reject) => {
        timer = setTimeout(() => reject(new Error("模块加载超时")), timeoutMs);
      });
      return await Promise.race([import(modulePath), timeout]);
    } catch (error) {
      if (i === retryTimes) throw error;
    } finally {
      clearTimeout(timer);
    }
  }
};
```

### 函数组合compose、pipe
>compose：<https://leetcode.cn/problems/function-composition/description/>；pipe：<https://bigfrontend.dev/zh/problem/what-is-composition-create-a-pipe>。

>`compose([f, g])` 先 g 后 f，`pipe([f, g])` 先 f 后 g。最先执行的函数可接多个参数，后面的只接上一步的返回值。

1. 解法一

    ```js
    function compose(functions) {
      if (functions.length === 0) {
        return (arg) => arg;
      }
      const first = functions[functions.length - 1];
      const rest = functions.slice(0, -1);
      return function (...arg) {
        const firstValue = first(...arg);

        return rest.reduceRight((preValue, curFunc) => {
          return curFunc(preValue); // 返回值
        }, firstValue);
      };
    }
    ```
2. 解法二

    ```js
    function compose(functions) {
      if (functions.length === 0) {
        return (arg) => arg;
      }
      return functions.reduceRight((preFunc, curFunc) => {
        return (...arg) => curFunc(preFunc(...arg));    // 返回方法
      });
    }

    function pipe(functions) {
      return compose([...functions].reverse()); // 不改动传入的数组
    }
    ```

---
### 实现Koa的洋葱模型compose
```js
class Koa {
  middlewares = [];

  use(fn) {
    this.middlewares.push(fn); // 先收集中间件
    return this;
  }

  listen(...args) {
    console.log("启动");
    // require("node:http")
    //   .createServer(() => {
    const fn = compose(this.middlewares); // 组合中间件
    const ctx = {};
    return fn(ctx, (ctx, next) => {
      console.log(ctx, "last", next);
      return next();
    });
    // })
    // .listen(...args);
  }
}

// 参考 koa-compose 的调度思路：https://github.com/koajs/compose/blob/master/index.js
function compose(middlewares) { // 返回一个中间件（可以继续被当做普通中间件使用）
  // if (!Array.isArray(middlewares))
  //   throw new TypeError("Middleware stack must be an array!");
  // for (const fn of middlewares) {
  //   if (typeof fn !== "function")
  //     throw new TypeError("Middleware must be composed of functions!");
  // }

  return function (context, lastNext) {
    // ②创建指针（用于：保证一个中间件只能调用一次next）
    let index = -1;

    function dispatch(i) {
      // ②处理一个中间件调用多次next（避免破坏洋葱模型）
      if (i <= index) { return Promise.reject(new Error("next() called multiple times"));}
      index = i;

      // ①
      let fn = middlewares[i];

      if (i === middlewares.length) {
        // ③每一次调用compose 且 这个compose最后一个中间件调用next
        fn = lastNext;
      }
      if (!fn) {
        // ④（所有中间件中）最后一个中间件回调不存在 或 最后一个中间件继续调用next后的函数执行，会导致fn为假
        return Promise.resolve();
      }
      try {
        // ①每个中间件调用next时，就是调用下一个中间件（把下一个中间件的方法体替换掉上一个中间件的next函数）
        return Promise.resolve(fn(context, dispatch.bind(null, i + 1)));
      } catch (err) {
        return Promise.reject(err);
      }
    }

    // 执行第一个中间件
    return dispatch(0);
  };
}
```

<details>
<summary>使用测试</summary>

```js
const app = new Koa();

// 模拟请求等待时间ms；errorRate报错率：多少概率return Error请求失败
function sleep(ms, errorRate = 0) { // 默认不出错，调大可测试失败分支
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (Math.random() < errorRate) return reject(new Error('请求失败'))
      resolve()
    }, ms)
  })
}

// 按照①②③④⑤⑥执行后输出

app.use(async (ctx, next) => {
  console.log("①", ctx);
  ctx.a1 = "a1";
  await next();
  console.log("⑥", ctx);
  ctx.a6 = "a6";
});

app.use(async (ctx, next) => {
  await sleep(1000);
  console.log("②", ctx);
  ctx.a2 = "a2";
  return next().then(async () => {
    await sleep(1000);
    console.log("⑤", ctx);
    ctx.a5 = "a5";
  });
});

app.use((ctx, next) => {
  console.log("③", ctx);
  ctx.a3 = "a3";
  return next();
});

app.use(async (ctx, next) => {
  await sleep(1000);
  console.log("④", ctx);
  ctx.a4 = "a4";
});

app.use(async (ctx, next) => {
  // 前一个中间件没有执行`next`，因此后面的中间件不再被执行
  console.log("无", ctx);
});

app.listen(3001).catch(console.error);
```
</details>

### 实现`memo`
><https://bigfrontend.dev/zh/problem/implement-general-memoization-function>

默认按 `this` 和各个实参逐层查 `Map`，避免 `1` 和 `"1"`、`["a,b"]` 和 `["a", "b"]` 等共用一个缓存项。对象按引用区分，修改对象内容不会自动清缓存。传 `resolver` 时用它的返回值作键。
```js
function memo(func, resolver) {
  const cache = new Map();
  const result = Symbol("result");

  return function (...props) {
    const keys = resolver ? [resolver.apply(this, props)] : [this, ...props];
    let node = cache;
    for (const key of keys) {
      if (!node.has(key)) node.set(key, new Map());
      node = node.get(key);
    }
    if (!node.has(result)) node.set(result, func.apply(this, props));
    return node.get(result);
  };
}
```

### 实现`EventEmitter`（不返回取消方法）
```js
class EventEmitter {
  // 事件名: 回调列表
  events = Object.create(null); // 事件名映射到回调列表

  // 订阅事件
  on(eventName, callback) {
    if (!this.events[eventName]) {
      this.events[eventName] = [];
    }
    this.events[eventName].push(callback);
  }

  // 订阅单次事件
  one(eventName, callback) {
    if (!this.events[eventName]) {
      this.events[eventName] = [];
    }

    let fired = false;
    const onceCallback = (...data) => {
      if (fired) return;
      fired = true;
      this.off(eventName, onceCallback);
      callback(...data);
    };
    onceCallback.originCallback = callback; // 用于unsubscribe
    this.events[eventName].push(onceCallback);
  }

  // 取消订阅事件
  off(eventName, callback) {
    if (!this.events[eventName]) {
      return;
    }

    if (callback) {
      this.events[eventName] = this.events[eventName].filter((cb) => {
        return !(cb === callback || cb.originCallback === callback);    // .originCallback：one相关
      });
    } else {
      this.events[eventName] = [];
    }
  }

  // 发布事件
  emit(eventName, ...data) {
    if (!this.events[eventName]) {
      return;
    }

    this.events[eventName].forEach((callback) => callback(...data));
  }
}
```

### 实现`EventEmitter`（返回取消方法）
><https://bigfrontend.dev/zh/problem/create-an-Event-Emitter>

```js
class EventEmitter {
  events = Object.create(null);

  subscribe(eventName, callback) {
    if (!this.events[eventName]) {
      this.events[eventName] = new Map();
    }

    const key = Symbol();
    this.events[eventName].set(key, callback);

    return {
      release: () => {
        this.events[eventName].delete(key);
      },
    };
  }

  emit(eventName, ...args) {
    if (!this.events[eventName]) {
      return;
    }
    // 以发布时的订阅列表为准，回调中新订阅的方法下一轮再执行
    for (const callback of [...this.events[eventName].values()]) {
      callback(...args);
    }
  }
}
```

### 调度器任务并发（单任务插入）
```js
// 请实现一个调度器，这个调度器保证任务的并发数为2
// 测试时先放入下面解法中的 Scheduler 类

const task = (duration, order) => {
  return function () {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve(order);
      }, duration);
    });
  };
};

// 开始测试
const scheduler = new Scheduler();
scheduler.add(task(100, 1)).then(res => console.log(res));
scheduler.add(task(500, 2)).then(res => console.log(res));
scheduler.add(task(300, 3)).then(res => console.log(res));
scheduler.add(task(50, 4)).then(res => console.log(res));
// 结果应该为1, 3, 4, 2
```

1. 解法

    ```js
    class Scheduler {
      tasks = []; // 待执行任务队列
      runningCount = 0; // 当前正在运行的任务数

      constructor(maxCount = 2) {
        if (!Number.isInteger(maxCount) || maxCount < 1) throw new RangeError("并发数必须是正整数");
        this.maxCount = maxCount; // 最大并发任务数
      }

      add(task) {
        return new Promise((resolve, reject) => {
          this.tasks.push(async () => {
            try {
              resolve(await task());
            } catch (error) {
              reject(error);
            } finally {
              this.runningCount--;
              queueMicrotask(() => this.schedule()); // 同步抛错时避免递归调度
            }
          });

          // 启动执行
          this.schedule();
        });
      }

      schedule() {
        while (this.runningCount < this.maxCount && this.tasks.length > 0) {
          this.runningCount++;

          this.tasks.shift()(); // 取出队列中的任务、执行
        }
      }
    }
    ```

### 调度器任务并发（多任务插入）
给一组 URL 和并发上限 `max`，返回 Promise。最多同时请求 `max` 个，结果按输入顺序排。请求可用 `fetch` 模拟。

```js
batchFetch(urls, 10).then(data => console.log(data)); // 按 urls 顺序返回每一项的状态和结果
```

1. 解法

    ```js
    async function batchFetch(urls, max) {
      if (!Number.isInteger(max) || max < 1) throw new RangeError("并发数必须是正整数");
      const result = [];
      // 先复制一份。第1个请求还没结束时，外面可能已经把原数组重新排序了
      const entries = urls.slice().entries();

      // 共用一个迭代器，谁先空闲谁拿下一项
      async function worker() {
        for (const [index, url] of entries) {
          try {
            const value = await task(1000 * Math.random(), url);
            result[index] = { status: "fulfilled", value };
          } catch (reason) {
            result[index] = { status: "rejected", reason };
          }
        }
      }

      await Promise.all(Array.from({ length: Math.min(max, urls.length) }, worker));
      return result;
    }
    ```

    <details>
    <summary>使用测试</summary>

    ```js
    const task = (duration, order) => {
      return new Promise((resolve, reject) => {
        setTimeout(() => {
          if (Math.random() < 0.5) {
            resolve(order);
            console.log("执行成功", order);
          } else {
            reject(order);
            console.log("执行失败", order);
          }
        }, duration);
      });
    };

    const urls = Array.from({ length: 10 }, (_, i) => i);
    batchFetch(urls, 2)
      .then((data) => {
        console.assert(data.length === 10 && data.every((item, i) =>
          (item.status === 'fulfilled' ? item.value : item.reason) === i
        ));
      });
    urls.reverse(); // 不影响已经交给batchFetch的任务
    ```
    </details>

### 多任务同时执行且按顺序输出结果
多个任务尽早并行启动。后面的任务先完成，也得等前面的结果输出后再输出。

```js
async function batchTasks(...tasks) {
  // 启动时就接住失败，否则等第 1 项时，第 2 项可能已经报错了
  const results = tasks.map(async task => {
    try {
      return ["完成输出->", await task()];
    } catch (error) {
      return ["失败输出->", error];
    }
  });

  for (const result of results) {
    console.log(...await result);
  }
}
```

<details>
<summary>使用测试</summary>

```js
// 注意：执行2次才返回Promise
const task = (duration, order) => {
  return function () {
    return new Promise((resolve, reject) => {
      console.log("开始执行：", order);
      setTimeout(() => {
        Math.random() > 0.5 ? resolve(order) : reject(order);
        console.log("执行完成 >", order, "。等待输出");
      }, duration);
    });
  };
};

batchTasks(task(10, 1), task(1000, 2), task(10, 3), task(5000, 4));
```
</details>

### 任务队列链式调用和取消
可以链式添加任务。`wait`、`waitFirst` 的时间单位都是秒，`cancel()` 撤销最后添加且尚未开始的一项。

```
// 实现一个 arrange 函数,可以进行时间和工作调度
// [ > ... ] 表示调用函数后的打印内容
// arrange('William').execute();
// > William is notified

// arrange('William').do('commit').execute();
// > William is notified
// > Start to commit

// arrange('William').wait(5).do('commit').execute();
// > William is notified
// 等待 5 秒
// > Start to commit

// arrange('William').waitFirst(5).do('push').execute();
// 等待 5 秒
// > William is notified
// > Start to push
```

1. 解法

    ```js
    class Task {
      taskQueue = [];
      running = false;
      order = 0;

      // 同一轮链式调用结束后再启动，给 waitFirst 和 cancel 留出调整队列的机会
      execute() {
        if (this.running) return this;
        this.running = true;
        queueMicrotask(async () => {
          try {
            while (this.taskQueue.length) {
              const task = this.taskQueue.shift();
              await task.run();
            }
          } finally {
            this.running = false;
          }
        });
        return this;
      }

      add(run, first = false) {
        const task = { run, order: this.order++ };
        if (first) this.taskQueue.unshift(task);
        else this.taskQueue.push(task);
        return this.execute();
      }

      arrange(name) {
        return this.add(() => console.log(`${name} is notified`));
      }

      do(sth) {
        return this.add(() => console.log(`Start to ${sth}`));
      }

      wait(seconds, first = false) {
        return this.add(() => new Promise(resolve => {
          setTimeout(resolve, seconds * 1000);
        }), first);
      }

      waitFirst(seconds) {
        return this.wait(seconds, true);
      }

      cancel() {
        // 最后添加的任务可能在队首（waitFirst），也可能在队尾
        const queue = this.taskQueue;
        if (queue.length && queue[0].order > queue[queue.length - 1].order) queue.shift();
        else queue.pop();
        return this;
      }
    }
    ```

    <details>
    <summary>使用测试</summary>

    ```js
    // 每条调用链用自己的队列，互不影响
    const arrange = name => new Task().arrange(name);

    // arrange('William')//.execute();  // 已实现，加不加.execute()都一样执行
    // > William is notified

    // arrange('William').do('commit')//.execute();
    // > William is notified
    // > Start to commit

    // arrange('William').wait(5).do('commit')//.execute();
    // > William is notified
    // 等待 5 秒
    // > Start to commit

    // arrange('William').waitFirst(5).do('commit')//.execute();
    // 等待 5 秒
    // > William is notified
    // > Start to commit

    // arrange("will")
    //   .wait(0.5)
    //   .wait(1)
    //   .cancel()
    //   .cancel()
    //   .do("1好")
    //   .do("2好")
    //   .cancel()
    //   .wait(1.5)
    //   .wait(2)
    //   .do("3好")
    //   .do("4好")
    //   // .execute()
    ```
    </details>

---
### 解压字符串
><https://bigfrontend.dev/zh/problem/uncompress-string>

给定一个压缩过后的字符串，请恢复其原始状态。

```
uncompress('3(ab)') // 'ababab'
uncompress('3(ab2(c))') // 'abccabccabcc'
```

- `k(内容)` 表示把括号里的内容重复 `k` 次，`k` 是正整数。嵌套时先展开里层。
- 测试用例的输入均为有效字符串，原始字符串中不存在数字

1. 解法一

    栈保存嵌套的部分（有先进后出就用栈）。

    ```js
    function uncompress(str) {
      // 遇见 "(" 就入栈，遇见 ")" 就出栈，栈可以解决嵌套问题
      const stack = [];

      let currentStr = "";
      let repeatTimes = 0;

      for (let char of str) {
        // 解析数字
        if (char >= "0" && char <= "9") {
          repeatTimes = repeatTimes * 10 + Number(char);
        }
        // 将当前的字符串和数字分别入栈，并重置当前的数字和字符串
        else if (char === "(") {
          stack.push([currentStr, repeatTimes]);
          currentStr = "";
          repeatTimes = 0;
        }
        // 出栈，获取之前保存的数字和字符串
        else if (char === ")") {
          let [prevStr, prevRepeatTimes] = stack.pop();

          // 将重复的字符串追加到之前的字符串后面
          currentStr = prevStr + currentStr.repeat(prevRepeatTimes);
        }
        // 普通字符，追加到当前字符串后面
        else {
          currentStr += char;
        }
      }

      return currentStr;
    }
    ```
2. 解法二

    正则匹配，递归处理非嵌套的部分。

    ```js
    function uncompress(str) {
      // 仅解决非嵌套的
      const result = str.replace(
        /(\d+)\(([^()]*)\)/g, // 先匹配内部不再含括号的部分
        (_, multiplier, subString) => {
          return subString.repeat(multiplier);
        },
      );

      // 解决了非嵌套的之后，产生新的非嵌套内容，递归再次尝试正则匹配
      return result.includes("(") ? uncompress(result) : result;
    }
    ```

### HEX转换为RGBA
><https://bigfrontend.dev/zh/problem/convert-HEX-color-to-RGBA>

把 CSS 十六进制[颜色码](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value)转成 `rgba(...)`，e.g. `#fff` 转成 `rgba(255,255,255,1)`。

```
hexToRgb('#fff')      // 'rgba(255,255,255,1)'
hexToRgb('#12A8')     // 'rgba(17,34,170,0.53)'
hexToRgb('#12AB3480') // 'rgba(18,171,52,0.5)'
```

- 接受带 `#` 的 3、4、6、8 位十六进制字符串。3 位和 4 位写法将每位数字重复一次，4 位和 8 位写法的最后一个通道表示 Alpha。[CSS Color 4](https://www.w3.org/TR/css-color-4/#hex-notation)
- Alpha 缺省为 `1`。题面写的是“最多两位小数，round up if needed”。下面按四舍五入处理，`0x80 / 255` 输出 `0.5`。如果业务约定一律向上取整，两份解法都应将 `Math.round` 换为 `Math.ceil`，同一输入会得到 `0.51`。

1. 解法一

    ```js
    function hexToRgb(hex) {
      // 三、四、六、八值语法
      if (typeof hex !== "string" || !/^#([A-Fa-f0-9]{3}|[A-Fa-f0-9]{4}|[A-Fa-f0-9]{6}|[A-Fa-f0-9]{8})$/.test(hex)) {
        throw new Error("无效的hex");
      }

      // 去除 #
      hex = hex.replace("#", "");

      let r, g, b, a;

      if (hex.length === 3 || hex.length === 4) {
        r = parseInt(hex[0] + hex[0], 16);
        g = parseInt(hex[1] + hex[1], 16);
        b = parseInt(hex[2] + hex[2], 16);
        a = hex.length === 4 ? parseInt(hex[3] + hex[3], 16) : 255;
      } else {
        r = parseInt(hex.slice(0, 2), 16);
        g = parseInt(hex.slice(2, 4), 16);
        b = parseInt(hex.slice(4, 6), 16);
        a = hex.length === 8 ? parseInt(hex.slice(6, 8), 16) : 255;
      }

      const alpha = Math.round(a * 100 / 255) / 100;
      return `rgba(${r},${g},${b},${alpha})`;
    }
    ```
2. 解法二

    ```js
    function hexToRgb(hex) {
      // 三、四、六、八值语法
      if (typeof hex !== "string" || !/^#([A-Fa-f0-9]{3}|[A-Fa-f0-9]{4}|[A-Fa-f0-9]{6}|[A-Fa-f0-9]{8})$/.test(hex)) {
        throw new Error("无效的hex");
      }

      // 去除 #
      hex = hex.replace("#", "");

      const [r, g, b, a = 255] = hex
        // 三、四值语法翻倍
        .split("")
        .reduce((acc, current) => `${acc}${hex.length < 6 ? current.repeat(2) : current}`, "",)

        .match(/../g)
        .map((hex) => parseInt(hex, 16));

      const alpha = Math.round(a * 100 / 255) / 100;
      return `rgba(${r},${g},${b},${alpha})`;
    }
    ```

### n从1开始，每个操作可以对n加1或加倍，如果要使n是任意数，最少需要几个操作
><https://www.nowcoder.com/questionTerminal/56983ced1a9547948928c1813d6ba4f0>

1. 解法一

    假设 `n` 是正的安全整数。二进制最高位的 `1` 已经有了。后面每增加一位，先加倍，再看这一位是否还要加 1。倒着看，奇数只能先减 1，偶数可以直接除以 2。

    ```js
    function minimumStep(n = 1) {
      // 转化为二进制，那么从0b1到0b1xxx，左移1位是x2，+1是+1
      const binary = n.toString(2);
      let zeroCount = 0;
      let oneCount = 0;
      for (let str of binary.slice(1)) {
        if (str === "0") {
          // 末尾添一个 0 需要 1 步：×2
          zeroCount++;
        } else {
          // 末尾添一个 1 需要 2 步：先 ×2 再 +1
          oneCount++;
        }
      }

      return zeroCount + oneCount * 2;  // 若题目改成从0开始，则这里额外：+1
    }
    ```
2. 解法二

    动态规划。

    ```js
    function minimumStep(n) {
      // dp[i]：到达数量i的最少步骤
      const dp = new Array(n + 1);
      dp[1] = 0;    // 若题目改成从0开始，则这里：dp[1]=1

      for (let i = 2; i <= n; i++) {
        if (i % 2 === 0) {
          dp[i] = Math.min(dp[i - 1] + 1, dp[i / 2] + 1);
        } else {
          dp[i] = dp[i - 1] + 1;
        }
      }

      return dp[n];
    }
    ```

### 实现`_.get(object, path, [defaultValue])`
><https://bigfrontend.dev/zh/problem/implement-lodash-get>

这里处理 `a.b[0]` 或键名数组等简单路径。遇到中间值是 `null`、`undefined` 时提前返回默认值，最后一级只有 `undefined` 才用默认值。
```js
function get(source, path, defaultValue = undefined) {
  const props = Array.isArray(path)
    ? path
    : path.replace(/\[(\d+)\]/g, ".$1").replace(/^\./, "").split(".");

  let result = source;
  for (const key of props) {
    if (result == null) return defaultValue;
    result = result[key];
  }

  return result === undefined ? defaultValue : result;
}
```

### 洗牌算法shuffle
```js
function shuffle(arr) {
  for (let i = 0, len = arr.length; i < len; i++) {
    // i位置的数和[i, len-1]位置的数调换，保证每个数在任一位置的概率相同
    const swapIndex = Math.floor(Math.random() * (len - i) + i);

    // 元素交换
    [arr[swapIndex], arr[i]] = [arr[i], arr[swapIndex]];
  }
}
```

### 对角线打印二维数组
><https://blog.csdn.net/qiyei2009/article/details/80295930>

```js
// 从右向左
function rtl(arr) {
  const result = [];

  const row = arr[0]?.length ?? 0; // 行长度
  const column = arr.length; // 列长度

  // i、_i 是列下标，j 是行下标
  for (let i = row - 1; i >= 0; i--) {
    for (let j = 0, _i = i; j <= column - 1 && _i <= row - 1; j++, _i++) {
      result.push(arr[j][_i]);
    }
  }

  // i 是列下标，j、_j 是行下标
  for (let j = 1; j <= column - 1; j++) {
    for (let i = 0, _j = j; i <= row - 1 && _j <= column - 1; i++, _j++) {
      result.push(arr[_j][i]);
    }
  }

  return result;
}
```

```js
// 从左向右
function ltr(arr) {
  const result = [];

  const row = arr[0]?.length ?? 0; // 行长度
  const column = arr.length; // 列长度

  // i、_i 是列下标，j 是行下标
  for (let i = 0; i <= row - 1; i++) {
    for (let j = 0, _i = i; j <= column - 1 && _i >= 0; j++, _i--) {
      result.push(arr[j][_i]);
    }
  }

  // i 是列下标，j、_j 是行下标
  for (let j = 1; j <= column - 1; j++) {
    for (let i = row - 1, _j = j; i >= 0 && _j <= column - 1; i--, _j++) {
      result.push(arr[_j][i]);
    }
  }

  return result;
}
```

<details>
<summary>使用测试</summary>

```js
const arr = [
  [1, 2, 3, 4, 5 ],
  [6, 7, 8, 9, 10],
  [11,12,13,14,15]
];

console.log(rtl(arr), [5, 4, 10, 3, 9, 15, 2, 8, 14, 1, 7, 13, 6, 12, 11]);
console.log(ltr(arr), [1, 2, 6, 3, 7, 11, 4, 8, 12, 5, 9, 13, 10, 14, 15]);
```
</details>

>来回变化顺序遍历：[对角线遍历](../../数据结构与算法/LeetCode记录/README.md#对角线遍历)。

### 添加千位分隔符
><https://bigfrontend.dev/zh/problem/add-comma-to-number>

1. 解法一

    正则匹配替换。

    ```js
    function addComma(num) {
      let str = num.toString();

      // 开头(符号 n个数字)(3个数字)
      const reg = /^([+-]?\d+)(\d{3})/;

      // 多次匹配
      while (reg.test(str)) {
        str = str.replace(reg, "$1,$2");
      }

      return str;
    }
    ```
2. 解法二

    字符串分割：符号、整数部分、小数部分。

    ```js
    function addComma(num) {
      let numStr = num.toString();

      // 符号
      let symbol = "";
      if (numStr[0] === "-" || numStr[0] === "+") {
        symbol = numStr[0];
        numStr = numStr.slice(1);
      }

      // 小数点后
      let fraction = numStr.split(".")[1] ?? "";
      numStr = numStr.split(".")[0];

      // 整数处理
      let integer = "";
      while (numStr.length > 3) {
        integer = "," + numStr.slice(-3) + integer;
        numStr = numStr.slice(0, numStr.length - 3);
      }
      if (numStr) {
        integer = numStr + integer;
      }

      return symbol + integer + (fraction ? `.${fraction}` : "");
    }
    ```

### 下划线转驼峰
><https://bigfrontend.dev/zh/problem/convert-snake_case-to-camelCase>

连续、开头和结尾的下划线要保留，e.g. `__`、`_a`、`a_`。

1. 解法一

    正则。

    ```js
    function snakeToCamel(str) {
      // 左边只检查位置，不消耗字符。e.g. a_b_c 中的 b 还要用于判断第二个下划线
      return str.replace(/(?<=[^_])_([^_])/g, (_, after) => {
        return after.toUpperCase();
      });
    }
    ```
2. 解法二

    ```js
    function snakeToCamel(str) {
      // 第一个字一定不会被处理
      let result = str[0] ?? "";

      for (let i = 1; i < str.length; i++) {
        if (
          // 不是连续的下划线
          str[i] === "_" &&
          str[i - 1] !== "_" &&
          str[i + 1] !== "_" &&
          // 不是结尾
          i < str.length - 1
        ) {
          result += str[i + 1].toUpperCase();
          i++;
        } else {
          result += str[i];
        }
      }
      return result;
    }
    ```

### 判断同花顺
假设从 52 张牌里选 5 张，A 可算最小或最大。`A2345`、`10JQKA` 都算顺子，`QKA23` 不算。

```js
function isStraightFlush(arr) {
  // 每种花色定义：1~13 14~26 27~39 40~52
  if (arr.length !== 5 || !Array.from(arr).every(n => Number.isInteger(n) && n >= 1 && n <= 52)) return false;

  // 判断同花
  for (let i = 1; i < arr.length; i++) {
    if (color(arr[i - 1]) !== color(arr[i])) {
      return false;
    }
  }

  // 判断顺子
  arr = [...arr].sort((a, b) => a - b); // 不改变原数组
  const length = arr.length;
  let i = 0;
  if (
    (arr[0] === 1 || arr[0] === 14 || arr[0] === 27 || arr[0] === 40) &&
    (arr[length - 1] === 13 ||
      arr[length - 1] === 26 ||
      arr[length - 1] === 39 ||
      arr[length - 1] === 52)
  ) {
    i = 1; // 跳过第一个，因为已和最后一个位置形成连张
  }
  for (i = i + 1; i < length; i++) {
    if (arr[i - 1] + 1 !== arr[i]) {
      return false;
    }
  }

  return true;
}

function color(num) {
  if (num <= 13) {
    return "color 1";
  } else if (num <= 26) {
    return "color 2";
  } else if (num <= 39) {
    return "color 3";
  } else if (num <= 52) {
    return "color 4";
  }
}
```

### 模版字符串替换
`templateReplace("${name} is ${year} years old", { name: "aa", year: 12 })` 得到 `"aa is 12 years old"`。

```js
function templateReplace(str, obj) {
  return str.replace(/\$\{(.*?)}/g, (_, $1) => {  // *?非贪婪模式
    const key = $1.trim(); // 只替换自有属性，不执行模板里的代码
    return Object.hasOwn(obj, key) ? obj[key] ?? "" : "";
  });
}
```

### 将二维数组两两拼接
从每个子数组里各取一项，按子数组的顺序拼成一组，列出所有组合（笛卡尔积）。

```
例如输入
[[1,2],[3,4],[5,6]]
输出
[[1,3,5],[1,3,6],[1,4,5],[1,4,6],[2,3,5],[2,3,6],[2,4,5],[2,4,6]]
```

1. 解法

    从右往左递归。先算出后面几组的所有组合，再把当前组的每个元素依次放到这些组合的最前面。

    ```js
    function concatenateArrays(arrays) {
      // 辅助函数，用于对两个数组进行拼接
      function concat(a, b) {
        const result = [];
        for (const x of a) {
          for (const y of b) {
            result.push([x, ...y]);
          }
        }
        return result;
      }

      // 递归函数，将数组进行两两拼接
      function helper(start) {
        if (start === arrays.length) return [[]]; // 空组合，方便在前面添加第一项

        return concat(arrays[start], helper(start + 1));
      }

      return helper(0);
    }
    ```

### 拆分一维数组
下面假设 `arr` 是没有空位的数组，`n` 是每组的最大长度，必须为正整数。

1. 解法一

    ```js
    /**
     * 分割数组，并以嵌套数组形式返回
     * @param {Array} arr - 数组
     * @param {Number} n - 每组最多包含的项数
     * @returns {Array} result - 如：[[0, 1, 2], [3, 4, 5], [6]]
     */
    function divideArr(arr, n) {
      let temp = [];
      const result = arr.reduce((pre, current) => {
        temp.push(current);

        if (temp.length >= n) {
          pre.push(temp);
          temp = [];
        }

        return pre;
      }, []);

      if (temp.length !== 0) {
        result.push(temp);
      }

      return result;
    }
    ```
2. 解法二

    ```js
    function divideArr(arr, n) {
      const result = [];
      let temp = [];

      for (let i = 0; i < arr.length; i++) {
        temp.push(arr[i]);

        if (temp.length >= n) {
          result.push(temp);
          temp = [];
        }
      }

      if (temp.length !== 0) {
        result.push(temp);
      }

      return result;
    }
    ```

---
### 遍历所有元素
1. 解法一

    dom.children遍历，队列实现层序遍历

    ><https://bigfrontend.dev/zh/problem/Traverse-DOM-level-by-level>

    ```js
    function flatten(root) {
      if (root === null) { return []; }

      const result = [];

      const queue = [root];
      while (queue.length > 0) {
        const head = queue.shift();
        result.push(head);
        queue.push(...head.children);
      }

      return result;
    }
    ```
2. 解法二

    [`document.createNodeIterator(root[, whatToShow[, filter]])`](https://developer.mozilla.org/zh-CN/docs/Web/API/Document/createNodeIterator)

    ```js
    function getNode(root) {
      const result = [];

      const it = document.createNodeIterator(root, NodeFilter.SHOW_ELEMENT); // 按文档顺序遍历，和上面的层序不同
      let node = it.nextNode();
      while (node) {
        result.push(node);
        node = it.nextNode();
      }
      return result;
    }
    ```

### DOM转JSON
这里保留元素名和子元素，忽略属性、文本和注释。返回的是普通对象，需要 JSON 字符串时再调用 `JSON.stringify`。

```js
function dom2Json(node) {
  if (!node?.tagName) { return; }

  const obj = {};
  obj.tagName = node.tagName.toLowerCase(); // 其他要加什么属性，直接：obj.xx = node.xx
  obj.children = [];
  node.childNodes.forEach((child) => {
    const obj2 = dom2Json(child);
    obj2 && obj.children.push(obj2);
  });
  return obj;
}
```

---
### `useDebounce`（值）
><https://bigfrontend.dev/zh/react/useDebounce>

```ts
import { useEffect, useState } from "react";

export function useDebounce<T>(value: T, delay: number): T {
  const [debouncedValue, setDebouncedValue] = useState<T>(() => value); // value 本身也可能是函数

  useEffect(() => {
    const timeoutId = setTimeout(() => {
      setDebouncedValue(() => value);
    }, delay);

    return () => {
      clearTimeout(timeoutId);
    };
  }, [value, delay]);

  return debouncedValue;
}
```

### `useTimeout`
><https://bigfrontend.dev/zh/react/usetimeout>

1. `delay` 变了，重新计时。
2. 只有回调变了，沿用原来的计时。

```ts
import { useEffect, useLayoutEffect, useRef } from "react";

export function useTimeout(callback: (...props: any[]) => any, delay: number) {
  const callbackRef = useRef(callback);
  useLayoutEffect(() => { callbackRef.current = callback; }, [callback]);

  useEffect(() => {
    const id = setTimeout(() => callbackRef.current(), delay);
    return () => clearTimeout(id);
  }, [delay]);
}
```

### `useScroll`
滚动后更新x、y。若列表一开始隐藏，等接口返回后才展示，怎么监听它的滚动？

>渲染时读到的`ref.current`还可能是`null`，等到DOM挂载后才指向列表。修改`ref.current`又不会触发渲染，所以用回调ref把节点存到state，节点变了再绑定。

```js
import { useEffect, useState } from "react";

export function useScroll(dom) {
  const [pos, setPos] = useState([0, 0]);

  useEffect(() => {
    if (!dom) return;
    function handleScroll() {
      setPos([dom.scrollLeft, dom.scrollTop]);
    }

    handleScroll();
    dom.addEventListener("scroll", handleScroll);
    return () => dom.removeEventListener("scroll", handleScroll);
  }, [dom]);

  return pos;
}
```

```jsx
// 用回调 ref 把节点存进 state，条件渲染、替换节点时也能重新绑定
function List({ show, children }) {
  const [node, setNode] = useState(null);
  const [x, y] = useScroll(node);
  return show && <div ref={setNode} style={{ height: 200, overflow: "auto" }}>
    {x}, {y}{children}
  </div>;
}
```

### `useClickOutside`
><https://bigfrontend.dev/zh/react/useclickoutside>

```js
import { useEffect, useRef } from "react";

export function useClickOutside(callback) {
  const ref = useRef(null);

  useEffect(() => {
    const click = ({ target }) => {
      if (target && ref.current && !ref.current.contains(target)) {
        callback();
      }
    };

    document.addEventListener("mousedown", click);

    return () => {
      document.removeEventListener("mousedown", click);
    };
  }, [callback]); // 监听器引用了 callback，换回调时要解除旧监听再绑定

  return ref;
}
```

### `useHover`（`useFocus`一样）
><https://bigfrontend.dev/zh/react/useHover>

```ts
import { type Ref, useCallback, useRef, useState } from "react";

export function useHover<T extends HTMLElement>(): [Ref<T>, boolean] {
  const [isHovered, setIsHovered] = useState(false);
  const handleMouseEnter = useCallback(() => setIsHovered(true), []);
  const handleMouseLeave = useCallback(() => setIsHovered(false), []);

  const ref = useRef<T | null>(null);
  const callbackRef = useCallback(
    (node: T | null) => {
      if (ref.current) {
        ref.current.removeEventListener("mouseenter", handleMouseEnter);
        ref.current.removeEventListener("mouseleave", handleMouseLeave);
      }

      ref.current = node;
      setIsHovered(false); // 节点移除时不一定触发 mouseleave

      if (ref.current) {
        ref.current.addEventListener("mouseenter", handleMouseEnter);
        ref.current.addEventListener("mouseleave", handleMouseLeave);
      }
    },
    [handleMouseEnter, handleMouseLeave]
  );

  return [callbackRef, isHovered];
}
```

<details>
<summary>其他解法（只适用于挂载时已存在且后续不替换的节点）</summary>

```ts
import { type Ref, useEffect, useRef, useState } from "react";

export function useHover<T extends HTMLElement>(): [Ref<T>, boolean] {
  const ref = useRef<T>(null);
  const [isHovering, setHovering] = useState(false);

  useEffect(() => {
    const element = ref.current;

    const setTrue = () => {
      setHovering(true)
    };
    const setFalse = () => {
      setHovering(false)
    };

    element?.addEventListener("mouseenter", setTrue);
    element?.addEventListener("mouseleave", setFalse);

    return () => {
      // setHovering(false);
      element?.removeEventListener("mouseenter", setTrue);
      element?.removeEventListener("mouseleave", setFalse);
    };
  }, []); // 修改 ref.current 不会触发渲染，节点会更换时用上面的回调 ref
  return [ref, isHovering];
}
```
</details>

### `useIsFirstRender`
><https://bigfrontend.dev/zh/react/useIsFirstRender>

下面是用 ref 记录挂载状态的练习。React 建议避免在渲染时读写 `ref.current`。若目的是跳过首次 Effect，见下文 `useUpdateEffect`。

```ts
import { useEffect, useRef } from "react";

export function useIsFirstRender(): boolean {
  const isFirst = useRef(true);

  useEffect(() => {
    isFirst.current = false;
  }, []);

  return isFirst.current;
}
```

<details>
<summary>旧写法（不推荐，渲染过程中改了 ref，重复渲染时结果可能不一致）</summary>

```ts
import { useRef } from "react";

export function useIsFirstRender(): boolean {
  const isFirstRender = useRef(true);

  if (isFirstRender.current) {
    isFirstRender.current = false;
    return true;
  }

  return false;
}
```
</details>

### `usePrevious`
><https://bigfrontend.dev/zh/react/usePrevious>

第一次返回 `undefined`，之后返回上一次 Effect 记录的值。这里的“上一次”按提交计算，两次传入相同的值也会记录。不要依赖渲染时读取 `ref.current` 来决定界面，影响界面的历史值更适合用 state 管理。

```ts
import { useEffect, useRef } from "react";

export function usePrevious<T>(state: T): T | undefined {
  const ref = useRef<T | undefined>(undefined);

  useEffect(() => {
    ref.current = state;
  });

  return ref.current;
}
```

### `useUpdateEffect`
><https://bigfrontend.dev/zh/react/useUpdateEffect>

跳过挂载，更新时才执行。开发环境根节点开启 StrictMode 后，挂载时会额外执行一次清理和建立。

```ts
import { type DependencyList, type EffectCallback, useEffect, useRef } from "react";

export function useUpdateEffect(effect: EffectCallback, deps?: DependencyList) {
  const mounted = useRef(false);

  useEffect(() => {
    if (mounted.current) return effect();
  }, deps);

  // 放在上一个 Effect 后面，重新挂载时也从 false 开始
  useEffect(() => {
    mounted.current = true;
    return () => { mounted.current = false; };
  }, []);
}
```

### `useToggle`
><https://bigfrontend.dev/zh/react/useToggle>

```ts
import { useReducer } from "react";

export function useToggle(isOn?: boolean): [boolean, () => void] {
  const [onState, toggle] = useReducer((state) => !state, !!isOn);

  return [onState, toggle];
}
```

### `useArray`
><https://bigfrontend.dev/zh/react/useArray>

```ts
import { useCallback, useMemo, useState } from "react";

type UseArrayActions<T> = {
  value: T[];
  push: (item: T) => T;
  removeByIndex: (index: number) => void;
};

export function useArray<T>(initialValue: T[]): UseArrayActions<T> {
  const [value, setValue] = useState<T[]>(initialValue);

  const push = useCallback((item: T): T => {
    setValue((prev) => [...prev, item]);
    return item;
  }, []);
  const removeByIndex = useCallback((index: number) => {
    setValue((prev) => {
      const copy = prev.slice();
      copy.splice(index, 1);
      return copy;
    });
  }, []);

  return useMemo(
    () => ({ value, push, removeByIndex }),
    [value, push, removeByIndex]
  );
}
```

### `usePersistCallback`
```ts
import { useCallback, useLayoutEffect, useRef } from "react";

// 返回引用稳定的函数，调用时转给最近一次提交后保存的回调
export function usePersistCallback<T extends (...args: any[]) => any>(rawFunc: T) {
  const func = useRef(rawFunc);
  useLayoutEffect(() => { func.current = rawFunc; }, [rawFunc]);

  return useCallback((...args: Parameters<T>):ReturnType<T> => {
    return func.current(...args);
  }, []);
}
```

<details>
<summary>使用测试</summary>

```ts
// 在组件或自定义 Hook 顶层调用，返回的函数在事件处理程序中使用
function useLogAction(label: string) {
  return usePersistCallback((id: number) => {
    console.log(label, id);
  });
}
```
</details>

### `useCountdown`
用 Hook 倒计时。`deadlineTime` 是截止时间的毫秒时间戳，显示为 `00:00:00`，结束时执行一次回调。

```ts
import { useEffect, useLayoutEffect, useRef, useState } from "react";

export const useCountdown = (
  deadlineTime: number,
  props?: { onComplete?: () => void },
) => {
  const { onComplete } = props || {};
  const refOnComplete = useRef(onComplete);
  const completed = useRef<number | null>(null);
  useLayoutEffect(() => { refOnComplete.current = onComplete; }, [onComplete]);

  const [leftTime, setLeftTime] = useState(() => deadlineTime - Date.now());

  useEffect(() => {
    let timeoutId = 0;

    function countdown() {
      const leftTime = deadlineTime - Date.now();

      setLeftTime(leftTime < 0 ? 0 : leftTime);

      if (leftTime > 0) {
        completed.current = null;
        timeoutId = window.setTimeout(countdown, leftTime % 1000 || 1000);
      } else if (completed.current !== deadlineTime) {
        completed.current = deadlineTime; // 开发环境重复建立 Effect 时避免再次通知
        refOnComplete.current?.();
      }
    }

    countdown();

    return () => {
      window.clearTimeout(timeoutId);
    };
  }, [deadlineTime]);

  return formatTime(leftTime); // 建议放到渲染层去format
};

function formatTime(ms: number) {
  const total = Math.ceil(Math.max(0, ms) / 1000);
  return [Math.floor(total / 3600), Math.floor(total / 60) % 60, total % 60]
    .map(n => String(n).padStart(2, "0"))
    .join(":");
}

console.assert(formatTime(59600) === "00:01:00");
console.assert(formatTime(3599600) === "01:00:00");
```
