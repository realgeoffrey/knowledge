# [Babel](https://github.com/babel/babel)学习笔记

## 目录
1. [Babel与polyfill的区别](#babel与polyfill的区别)

---
>可阅读：[Babel Handbook](https://github.com/jamiebuilds/babel-handbook)。

### Babel与polyfill的区别
>参考：[Babel polyfill 知多少](https://zhuanlan.zhihu.com/p/29058936)。

e.g. 老浏览器看不懂箭头函数，也没有 `Promise`，这两个问题分别怎么解决？

1. **语法交给 Babel**。装了 `@babel/core` 还得配转换插件或预设。e.g. `@babel/preset-env` 根据目标环境（`targets` 或 Browserslist）决定要不要把箭头函数转成旧写法（[编译器编译原理](../程序员的自我修养/README.md#编译器编译原理)）。默认不会给浏览器补全局对象或原型方法。
2. **缺的 API 用 polyfill 补**。运行时按需补全局对象（`Set`、`Map`、`Promise`）、原型方法（`includes`、`padStart`、`finally`）或静态方法（`Array.from`、`Object.assign`）。`Proxy` 的完整语义还得靠引擎支持。

e.g. [这个 Gulp 例子](../gulp使用/gulp/.babelrc) 只配了 `@babel/preset-env`。即使 `() => Promise.resolve(1)` 里的箭头函数被转了，浏览器没实现 `Promise`，运行时照样会报错。

- Babel 7 的 `@babel/preset-env` 可以配 `useBuiltIns: "usage"`，构建时根据代码用到的 API 和目标环境插入相应的 `core-js` 导入。项目要安装 `core-js`，`corejs` 选项写到实际使用的次版本，e.g. `"3.42"`。
- Babel 8 移除了预设里的这两个选项。要达到上面的效果，单独配置 `babel-plugin-polyfill-corejs3`，对应的选项是 `method: "usage-global"` 和 `version: "3.42"`。

>自己的应用可以统一补。写第三方库要小心，改了全局对象或原型，别人的代码也会受影响。

- [`@babel/plugin-transform-runtime`](https://babeljs.io/docs/babel-plugin-transform-runtime) 默认从 `@babel/runtime` 引入辅助函数。插件装在开发依赖里，发布的代码还引用 `@babel/runtime` 就得把它放进运行时依赖。
- 旧版 Babel 转换 `function*`、`async function` 后，生成的代码可能还要靠 `regeneratorRuntime` 跑。
