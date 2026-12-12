# [Babel](https://github.com/babel/babel)学习笔记

## 目录
1. [Babel与polyfill的区别](#babel与polyfill的区别)

---
>可阅读：[Babel Handbook](https://github.com/jamiebuilds/babel-handbook)。

### Babel与polyfill的区别
>参考：[Babel polyfill 知多少](https://zhuanlan.zhihu.com/p/29058936)。

e.g. 老浏览器看不懂箭头函数，也没有 `Promise`，这两个问题分别怎么解决？

1. **语法交给 Babel**。构建时把箭头函数等新语法转成旧写法（[编译器编译原理](../程序员的自我修养/README.md#编译器编译原理)）。默认不会给浏览器补全局对象或原型方法。
2. **缺的 API 用 polyfill 补**。运行时按需补全局对象（`Set`、`Map`、`Promise`）、原型方法（`includes`、`padStart`、`finally`）或静态方法（`Array.from`、`Object.assign`）。`Proxy` 的完整语义还得靠引擎支持。

>自己的应用可以统一补。写第三方库要小心，改了全局对象或原型，别人的代码也会受影响。

- [`@babel/plugin-transform-runtime`](https://babeljs.io/docs/babel-plugin-transform-runtime) 默认从 `@babel/runtime` 引入辅助函数。插件装在开发依赖里，发布的代码还引用 `@babel/runtime` 就得把它放进运行时依赖。
- 旧版 Babel 转换 `function*`、`async function` 后，生成的代码可能还要靠 `regeneratorRuntime` 跑。
