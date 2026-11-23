# Vue.js学习笔记

## 目录
1. [Vue 3版本（core）（与Vue 2的区别）](#vue-3版本core与vue-2的区别)

    1. [Vue 3的组合式API](#vue-3的组合式api)
    1. [Vue 3最佳实践](#vue-3最佳实践)
1. [Vue 2版本（vue）](#vue-2版本vue)

    1. [模板插值](#模板插值)
    1. [指令 && 特殊attribute](#指令--特殊attribute)
    1. [组件](#组件)
    1. [单文件组件（Single-File Component，SFC）](#单文件组件single-file-componentsfc)
    1. [过渡/动画](#过渡动画)
    1. [插件（plugin）](#插件plugin)
    1. [组件选项](#组件选项)
    1. [全局API](#全局api)
    1. [Vue实例属性](#vue实例属性)
    1. [响应式系统](#响应式系统)
    1. [虚拟DOM系统](#虚拟dom系统)
    1. [SSR](#ssr)
    1. [Vue性能优化](#vue性能优化)
    1. [例子](#例子)
1. [Vue Router 4 / 5（Vue 3）](#vue-router4vue-3)
1. [vue-router@3(Vue 2)](#vue-router3vue-2)
1. [pinia（替代~~vuex~~）](#pinia替代vuex)

    1. [vuex](#vuex)
1. [create-vue（替代~~vue-cli~~）](#create-vue替代vue-cli)

    1. [vue-cli](#vue-cli)
1. [nuxt](#nuxt)
1. [element-ui例子](#element-ui例子)
1. [element-plus例子](#element-plus例子)
1. [jQuery与Vue.js对比](#jquery与vuejs对比)

---

>约定：文中的 `vm`（ViewModel）表示 Vue 实例。前半部分介绍 Vue 3，后半部分保留 Vue 2 的用法。Router、Pinia、Nuxt 等配套工具按各节标明的版本阅读。

## Vue 3版本（[core](https://github.com/vuejs/core)）（与Vue 2的区别）
> 2026-11-26 核对的是 Vue 3.5.46 稳定版。Vue 2 于 2023-12-31 停止官方维护，后文留作老项目对照。3.5 的响应式 props 解构靠单文件组件编译器，升级时一起核对 `vue` 和 `@vue/compiler-sfc`。[Vue Core 稳定发布](https://github.com/vuejs/core/releases/tag/v3.5.46) · [Vue 2 维护状态](https://v2.vuejs.org/eol/) · [迁移指南](https://v3-migration.vuejs.org/zh/)

1. Vue 3 用 `Proxy` 拦截对象的读、写、删除，用 getter/setter 跟踪 `ref.value`。渲染或执行副作用时读了哪个键，就跟踪哪个键，嵌套对象可等读到时再代理。通过代理新增属性、按下标替换数组项都能触发更新，直接改原对象则不能。[响应性详解](https://vuejs.org/guide/extras/reactivity-in-depth.html)
1. API风格

    1. 选项式API（Options API）

        >Vue 2、Vue 3支持。

        用 `data`、`methods`、`mounted` 等选项分开写。普通方法和钩子里用 `this` 访问组件的数据、计算属性和方法。

        > 普通组件用 `setup()` 接入组合式 API，也可以混用两种风格。单文件组件以组合式 API 为主时用 `<script setup>`。[setup()](https://cn.vuejs.org/api/composition-api-setup)

        > 两种 API 风格在 Vue 3 中都受支持。

    2. 组合式API（Composition API）

        >[Vue 2.7](https://v2.cn.vuejs.org/v2/guide/migration-vue-2-7.html#与-Vue-3-的行为差异)、Vue 3的内置功能。对于更老的Vue 2版本，安装[composition-api](https://github.com/vuejs/composition-api)后支持。

        用导入的函数声明状态、注册钩子，同一功能写在一起。`setup()` 里 `this` 是 `undefined`，`<script setup>` 里直接用顶层变量。

        Vue 2.7 也支持 `<script setup>`，底层仍用 getter/setter。对普通可扩展对象，2.7 里 `reactive(obj) === obj`，Vue 3 返回新代理。所以 2.7 新增属性、按下标替换数组项仍受 Vue 2 限制。[Vue 2.7 行为差异](https://v2.vuejs.org/v2/guide/migration-vue-2-7.html#Behavior-Differences-from-Vue-3)

        >[优势](https://cn.vuejs.org/guide/extras/composition-api-faq.html)
1. `:属性名`（等价于`v-bind:同名="同名"`、`:同名="同名"`）

    Vue 3.4+ 同名可简写，e.g. `<img :src>` 等价于 `<img :src="src">`。
1. 深度选择器

    | SFC 的 `<style scoped>` 写法 | 使用场景 |
    |---|---|
    | `>>>` | 旧版 vue-loader 支持。Sass 等预处理器可能无法解析。 |
    | `/deep/`、`::v-deep` 组合器 | 旧项目常见的别名。升级到 Vue 3 时改为函数形式。 |
    | `:deep(.child)` | Vue 3 推荐写法，如 `.card :deep(.title) { color: red; }` 可匹配卡片内子组件的标题。 |

    这些选择器由 SFC 工具链编译，与组件使用哪种 API 风格无关。[Vue 2 深度选择器](https://vue-loader.vuejs.org/guide/scoped-css.html#deep-selectors) · [Vue 3 组件样式](https://vuejs.org/api/sfc-css-features.html#deep-selectors)
1. 当同时存在于一个节点上时，`v-if`比`v-for`的优先级更高（与 Vue 2 相反）

    >按项过滤时，先用计算属性筛选数据，再遍历结果。要控制整个列表是否显示，把 `v-if` 放到外层容器上。

    <details>
    <summary><code>v-if</code> 读不到同一元素上 <code>v-for</code> 定义的别名</summary>

    ```vue
    <!-- Vue 3 反例：判断条件时还没有 todo 这个局部变量 -->
    <li v-if="!todo.isComplete" v-for="todo in todos">
      {{ todo.name }}
    </li>

    <!-- 需要逐项判断时也可这样分开写，key 放在 template 上 -->
    <template v-for="todo in todos" :key="todo.id">
      <li v-if="!todo.isComplete">{{ todo.name }}</li>
    </template>
    ```
    </details>
1. 内置组件

    1. `<Teleport to="body">` 把弹窗渲染到 body，组件父子关系、props、依赖注入都不变。目标容器通常要先存在。Vue 3.5+ 可用 `<Teleport defer to="#dialogs">` 等待同一轮挂载或更新中稍后出现的容器。若容器要等异步请求后才出现，用 `v-if` 等它就绪再挂载 Teleport。
    1. `<Suspense>` 首次渲染时等待子树的异步依赖（如 `async setup()`），期间显示 `#fallback`。普通 `onMounted()` 里的请求不会让它等待。Vue 3.5 仍标为实验性 API。[Suspense](https://vuejs.org/guide/built-ins/suspense.html)
1. 支持Fragments（片段）

    组件可以有多个根节点，e.g. `<template>多个节点</template>`。
1. `$attrs`、`inheritAttrs`区别

    | 特性 | Vue 2 | Vue 3 |
    |------|-------|-------|
    | `$attrs`是否包含`class`、`style` | ❌ 不包含 | ✅ 包含 |
    | 事件监听器存储位置 | `$listeners` | `$attrs`（已移除 ~~`$listeners`~~） |
    | 事件名 | `$listeners` 保留大小写和 `-` | 普通监听器以 `on` 开头，e.g. `@click` → `onClick`、`@save-draft` → `onSaveDraft` |
    | `inheritAttrs: false` | 关闭根元素自动透传，`class`、`style` 除外 | 连 `class`、`style` 一起关闭。两版都不改变 `$attrs` 内容 |
    | `$attrs` 包含什么 | props 没接收的普通 attribute | props、emits 没接收的 attribute 和监听器，e.g. `$attrs['data-id']`、`$attrs.onClick`。不含保留的 `key`、`ref` |

    - 多个根节点时，自己选一个绑定 `$attrs`。下例把 class、ARIA 属性和未声明事件的监听器都传给段落。

        ```vue
        <template>
          <p v-bind="$attrs">Hi!</p>
          <span>This is a child component</span>
        </template>
        ```

    - 模板用 `$attrs`，选项式用 `this.$attrs`，`setup(props, ctx)` 用 `ctx.attrs`，`<script setup>` 用 `useAttrs()`。都能读到最新值，要侦听变化就声明成 prop。[透传 Attributes](https://cn.vuejs.org/guide/components/attrs.html)
1. Vue 2 的 `$slots.name` 是普通插槽的 VNode 数组。Vue 2.6+ 可用 `$scopedSlots.name` 以函数形式访问普通插槽和作用域插槽。

    - Vue 3 移除了 `$scopedSlots`，两种插槽都从 `$slots` 取函数。
    - `<script setup>` 用 `useSlots()` 取插槽。渲染函数里调用 `slots.default?.()` 或 `slots.item?.({ item })` 拿到 VNode 数组。[插槽统一](https://v3-migration.vuejs.org/breaking-changes/slots-unification.html)
1. `v-model`

    > Vue 3.4+ 的 `defineModel()` 返回模型 ref。需要读取修饰符时可用数组解构。同一组件中，每个模型名只声明一次。
    >
    >```js
    >const [model, modifiers] = defineModel()
    >// 不读取修饰符时，上面一行可以写成 const model = defineModel()
    >```

    1. `v-model:xx`

        1. `v-model` 默认对应 `modelValue` prop 和 `update:modelValue` 事件。子组件可写 `defineModel()`。
        2. `v-model:xx` 对应 `xx` prop 和 `update:xx` 事件。子组件可写 `defineModel('xx')`。
    1. `v-model.修饰符`（文本框的 `.lazy` 会改为监听 `change`，自定义组件可读取修饰符并实现对应行为）

        1. defineModel

            ```js
            const [model, modifiers] = defineModel({
              type: String,
              set(value) {
                return modifiers.uppercase ? value.toUpperCase() : value
              }
            })
            // 父级写 <NameInput v-model.uppercase="name" /> 时，
            // 子级更新 model.value 会将大写字符串传回父级。
            ```
        2. 手动声明 props 时，默认模型从 `modelModifiers` 读取。父级传入 `.uppercase` 时，`props.modelModifiers?.uppercase` 为 `true`。
    1. `v-model:xx.修饰符`

        1. defineModel

            ```vue
            <!-- 父组件的模板片段 -->
            <UserName
              v-model:first-name.capitalize="first"
              v-model:last-name.uppercase="last"
            />
            ```

            ```vue
            <!-- 子组件读取修饰符 -->
            <script setup>
            const [firstName, firstNameModifiers] = defineModel('firstName')
            const [lastName, lastNameModifiers] = defineModel('lastName')

            console.log(firstNameModifiers) // { capitalize: true }
            console.log(lastNameModifiers) // { uppercase: true }
            </script>
            ```
        2. props、emits

            ```vue
            <!-- 子组件也可以显式声明 props 和事件 -->
            <script setup>
            const props = defineProps({
              firstName: String,
              lastName: String,
              firstNameModifiers: { default: () => ({}) },
              lastNameModifiers: { default: () => ({}) }
            })
            defineEmits(['update:firstName', 'update:lastName'])

            console.log(props.firstNameModifiers) // { capitalize: true }
            console.log(props.lastNameModifiers) // { uppercase: true }
            </script>
            ```

    父组件模板中，`<Child v-model="name" />` 会展开为 `<Child :model-value="name" @update:model-value="name = $event" />`。子组件可用以下任一种实现。

    ```vue
    <!-- Child.vue，Vue 3.4+ -->
    <script setup>
    const model = defineModel({ type: String, required: true })
    </script>
    <template>
      <input v-model="model" />
    </template>
    ```

    ```vue
    <!-- Child.vue，显式声明 prop 和事件 -->
    <script setup>
    const props = defineProps({ modelValue: { type: String, required: true } })
    const emit = defineEmits(['update:modelValue'])
    </script>
    <template>
      <input
        :value="props.modelValue"
        @input="emit('update:modelValue', $event.target.value)"
      />
    </template>
    ```

    具名模型也能传选项，e.g. `const title = defineModel('title', { type: String, required: true })`。子组件的 `default` 不会回填父级值为 `undefined` 的 ref。要两边初值一致，就在父级初始化。[组件 v-model](https://cn.vuejs.org/guide/components/v-model.html)
1. 在子组件上添加原生事件监听器，如`<SonCmp @click="方法">`

    | 特性 | Vue 2 | Vue 3 |
    |---|---|---|
    | 组件上的 `@click` | 默认监听子组件 `$emit` 的事件 | 声明在 emits 里就等子组件发出，否则默认透传到单个根元素 |
    | 父级监听子组件根元素的原生事件 | 加 `.native` | 已移除 `.native`，靠透传 |
    | 一次点击触发几次 | 每次 `$emit` 调一次监听器 | 没声明 `click`，根元素收到原生点击，子组件又 `$emit('click')`，父级就会收到两次 |

    封装按钮时二选一。自己控制触发时机，就声明 `emits: ['click']` 并发一次。直接听原生点击，就只透传。试一下，点一次计数应只加 1。[组件事件](https://vuejs.org/guide/components/events.html#declaring-emitted-events) · [透传事件监听器](https://vuejs.org/guide/components/attrs.html#v-on-listener-inheritance)
1. Vue 2 先 `Vue.component('MyButton', MyButton)`，再 `new Vue({ render: h => h(App) }).$mount('#app')`。Vue 3 在创建的应用内注册。要卸载就留着 `app`，`app.mount()` 返回的是根组件公开实例。[全局 API 迁移](https://v3-migration.vuejs.org/breaking-changes/global-api.html)

    ```js
    const app = createApp(App)
    app.component('MyButton', MyButton)
    app.mount('#app')
    // 页面退出时可调用 app.unmount()
    ```
1. Vue 3.4+ 的 `validator(value, props)` 能读其他已解析的 props。返回 `false` 只在开发环境报警，值照传。[Prop 校验](https://vuejs.org/guide/components/props.html#prop-validation)
1. 依赖注入

    1. `provide`可以直接提供响应式值，后代组件可以由此和提供者建立响应式的联系。

        ```js
        import { ref, provide } from 'vue'

        const count = ref(0)
        provide('key', count) // 注入时是 ref 对象，不会自动解包
        ```
    1. `inject( 名 )`、`inject( 名, 默认值 )`、`inject( 名, 工厂函数, true )`

        - 组件初始化时同步调用 `inject()`。祖先提供同名键，取最近的。Vue 3.3+ 用 `hasInjectionContext()` 判断当前能否注入。
    1. **全局**提供依赖`const app = createApp(根组件); app.provide( 名, 值 )`
    1. 需要限制注入方写入时，用 `readonly()` 包装响应式值，另提供修改它的方法。

        ```vue
        <script setup>
        import { ref, provide, readonly } from 'vue'

        const count = ref(0)
        provide('read-only-count', readonly(count))
        </script>
        ```

    ```vue
    <!-- 在供给方组件内 -->
    <script setup>
    import { provide, readonly, ref } from 'vue'
    const location = ref('North Pole')
    function updateLocation() {
      location.value = 'South Pole'
    }
    provide('location', {
      location: readonly(location),
      updateLocation
    })
    </script>
    ```

    ```vue
    <!-- 在注入方组件内 -->
    <script setup>
    import { inject } from 'vue'
    const { location, updateLocation } = inject('location')
    </script>
    <template>
      <button @click="updateLocation">{{ location }}</button>
    </template>
    ```
    - Vue 3.3+ 还可在 `app.runWithContext(() => inject('名'))` 的同步回调内取得该应用通过 `app.provide()` 提供的值。[应用上下文](https://vuejs.org/api/application.html#app-runwithcontext)
1. 在 `<script setup>` 中，将指令定义命名为 `vMyDirective`，即可在模板中使用 `v-my-directive`。

    1. 如果指令是从别处导入的，可以通过重命名来使其符合命名规范：

        ```vue
        <script setup>
        import { myDirective as vMyDirective } from './MyDirective.js'
        </script>
        ```

    > 自定义指令尽量写在元素上。写在组件上只作用于根节点，多根时会忽略并警告。也不能用 `v-bind="$attrs"` 把指令转给其他元素。

    2. **全局**注册自定义指令`const app = createApp(根组件); app.directive('自定义指令名', 钩子对象)`

    ><details>
    ><summary><code>钩子对象中的钩子函数</code></summary>
    >
    >```js
    >const myDirective = {
    >  // 在给元素设置属性和绑定事件监听器之前调用
    >  created(el, binding, vnode) {
    >    // 下面会介绍各个参数的细节
    >  },
    >  // 在元素被插入到 DOM 前调用
    >  beforeMount(el, binding, vnode) {},
    >  // 元素所在组件及其子节点都挂载后调用
    >  mounted(el, binding, vnode) {},
    >  // 绑定元素的父组件更新前调用
    >  beforeUpdate(el, binding, vnode, prevVnode) {},
    >  // 元素所在组件及其子节点都更新后调用
    >  updated(el, binding, vnode, prevVnode) {},
    >  // 绑定元素的父组件卸载前调用
    >  beforeUnmount(el, binding, vnode) {},
    >  // 绑定元素的父组件卸载后调用
    >  unmounted(el, binding, vnode) {}
    >}
    >```
    >
    >钩子函数参数：
    >```text
    >el：指令绑定到的元素。这可以用于直接操作 DOM。
    >
    >binding：一个对象，包含以下属性。
    >  value：传递给指令的值。例如在 v-my-directive="1 + 1" 中，值是 2。
    >  oldValue：之前的值，仅在 beforeUpdate 和 updated 中可用。无论值是否更改，它都可用。
    >  arg：传递给指令的参数 (如果有的话)。例如在 v-my-directive:foo 中，参数是 "foo"。
    >  modifiers：一个包含修饰符的对象 (如果有的话)。例如在 v-my-directive.foo.bar 中，修饰符对象是 { foo: true, bar: true }。
    >  instance：使用该指令的组件实例。
    >  dir：指令的定义对象。
    >vnode：代表绑定元素的底层 VNode。
    >
    >prevVnode：代表之前的渲染中指令所绑定元素的 VNode。仅在 beforeUpdate 和 updated 钩子中可用。
    >```
    ></details>
1. 用插件（Plugins）加全局功能，`app.use(插件, 选项)` 把选项传给 `install` 的第二个参数。

    常见用法

    1. 用 `app.component()`、`app.directive()` 注册全局组件、指令。
    2. 用 `app.provide()` 给整个应用提供依赖。
    3. 向`app.config.globalProperties`中添加一些全局实例属性或方法
    4. ~~app.mixin()~~（不推荐）
1. Vue 2全局功能注册在Vue上，Vue 3全局功能注册在app实例上
1. 模板过滤器已移除。展示派生值可用计算属性，带参数的格式化可在模板中调用方法。
1. `.sync` 已移除。`:title.sync="title"` 可改为 `v-model:title="title"`，子组件通过 `update:title` 通知父级。
1. `v-memo`（Vue 3.2+）可按依赖数组跳过子树更新，见本节末尾的性能优化示例。
1. Vue 2的[jsx](https://github.com/vuejs/jsx-vue2)与Vue 3的[jsx](https://github.com/vuejs/babel-plugin-jsx)有区别

    1. Vue 2 的渲染函数按用途拆分 VNode 数据，如 `createElement(Button, { props: { label }, on: { click: save } })`。常见分组还有 `attrs`、`domProps` 和 `nativeOn`。[Vue 2 渲染函数](https://v2.cn.vuejs.org/v2/guide/render-function.html)
    2. Vue 3 使用扁平对象，如 `h(Button, { label, onClick: save })`，相应的 JSX 为 `<Button label={label} onClick={save} />`。要转交一组属性时仍可用 `<Button {...attrs} />`。[Vue 3 渲染函数](https://cn.vuejs.org/api/render-function.html#h)
1. 接入外部状态管理时，可用 `shallowRef` 保存外部状态。它只跟踪 `.value`，不会把普通对象的内部字段转为响应式。外部系统更新后，替换整个 `.value`。若原地修改了内部字段且引用没变，可调用 `triggerRef`。

    1. `shallowRef()`、`shallowReactive()`、`shallowReadonly()` 分别是 `ref()`、`reactive()`、`readonly()` 的浅层版本。

        ```js
        const state = shallowRef({ count: 1 })

        // 不会触发更改
        state.value.count = 2

        // 会触发更改
        state.value = { count: 2 }
        ```

        ```js
        const state = shallowReactive({
          foo: 1,
          nested: {
            bar: 2
          }
        })

        // 更改状态自身的属性是响应式的
        state.foo++

        // ...但下层嵌套对象不会被转为响应式
        isReactive(state.nested) // false

        // 不是响应式的
        state.nested.bar++
        ```

        ```js
        const state = shallowReadonly({
          foo: 1,
          nested: {
            bar: 2
          }
        })

        // 更改状态自身的属性会失败
        state.foo++

        // ...但可以更改下层嵌套对象
        isReadonly(state.nested) // false

        // 这是可以通过的
        state.nested.bar++
        ```

        - 若要手动通知依赖，接着第一个例子写 `state.value.count++`、`triggerRef(state)`。若内部对象本来就是响应式代理，读取其属性时仍会收集该属性的依赖。
1. <details>

    <summary>虚拟DOM的diff算法不同</summary>

    1. Vue 2

        有 key 的子节点列表会从两端比对并复用节点。Vue 2 的模板编译器也会标记静态子树，使更新时可以跳过它们。[Vue 2 编译器源码](https://github.com/vuejs/vue/blob/v2.7.16/src/compiler/optimizer.ts)
    2. Vue 3

        1. 对有 key 的列表，先从首尾匹配。中间仍需重排时，在可复用的旧节点索引中找出最长递增子序列（LIS），保留这组节点的位置，移动其余需要重排的节点。
        2. 模板编译器可缓存静态节点，用 patch flag 标注文本、class 等动态部分。
        3. 编译器组织的区块（block）记录动态后代，更新时可直接访问这些节点。[Vue 3 渲染机制](https://vuejs.org/guide/extras/rendering-mechanism.html)
    </details>
1. Vue 2 和 Vue 3 的应用都可使用 TypeScript。Vue 2 早期核心源码使用 Flow，Vue 2.7 已包含 TypeScript 源码，Vue 3 核心用 TypeScript 编写。[Vue 2 的 TypeScript 支持](https://v2.vuejs.org/v2/guide/typescript.html)
1. 调试 Vue 3 可使用 [Vue DevTools](https://github.com/vuejs/devtools)，Vue 2 项目可使用 [DevTools v6](https://github.com/vuejs/devtools-v6)。同一浏览器装有多个版本时，可只启用当前项目需要的扩展。
1. 单文件组件（*.vue）

    1. 最多可以包含一个顶层`<template>`块
    1. 最多可以包含一个`<script>`块
    1. 最多可以包含一个`<script setup>`

        >这个脚本块将被预处理为组件的`setup()`函数
    1. 可以包含多个`<style>`标签
1. 命名空间组件

    ```vue
    <script setup>
    import * as Form from './form-components'
    </script>

    <template>
      <Form.Input>
        <Form.Label>label</Form.Label>
      </Form.Input>
    </template>
    ```
1. 样式

    1. `scoped`

        1. `<slot/>` 的内容归父组件，子组件的作用域样式默认管不到。用 `:slotted` 选中它。

            ```vue
            <style scoped>
            :slotted(div) {
              color: red;
            }
            </style>
            ```
        2. 单条规则要全局生效，用 `:global` 就行，省得另写一个 `<style>`。

            ```vue
            <style scoped>
            :global(.red) {
              color: red;
            }
            </style>
            ```
    2. `module`

        `<style module>` 编译成 CSS Modules，组件从 `$style` 取生成的 class。

        ```vue
        <template>
          <p :class="$style.red">This should be red</p>
        </template>

        <style module>
        .red {
          color: red;
        }
        </style>
        ```

        - 可以通过给 module attribute 一个值来自定义注入 class 对象的属性名：

            ```vue
            <template>
              <p :class="classes.red">red</p>
            </template>

            <style module="classes">
            .red {
              color: red;
            }
            </style>
            ```
        - 在 `setup()` 或 `<script setup>` 里用 `useCssModule()` 取 class。写了 `<style module="名称">` 就传同名参数 `useCssModule('名称')`。

            ```js
            import { useCssModule } from 'vue'

            // 在 setup() 作用域中...
            // 默认情况下，返回 <style module> 的 class
            useCssModule()

            // 具名情况下，返回 <style module="classes"> 的 class
            useCssModule('classes')
            ```
    3. `<style>` 中的 `v-bind()` 可将组件状态绑定到 CSS 属性。例如脚本声明 `const color = ref('red')` 后，`.label { color: v-bind(color); }` 会随之更新。表达式用引号包裹，如 `v-bind('theme.color')`。

### Vue 3的组合式API

>[Vue 3 API 参考](https://cn.vuejs.org/api/)

1. `<script setup>` 中的初始化代码在每个组件实例创建时执行一次，后续渲染由响应式依赖驱动。
1. `reactive()` 用于普通对象、数组及 Map、Set 等集合，不接受基本类型。`ref()` 可以保存任意值，在脚本中通过 `.value` 读写。
1. 普通 `ref()` 持有对象时会对其进行深层响应式转换，`reactive()` 默认也支持嵌套更新。

    通过代理给普通对象新增属性，之后读写它也能参与响应式更新。

    > Vue 2 中，给已观察的嵌套对象新增响应式属性需要 `Vue.set` 或 `vm.$set`，根级数据属性应预先在 `data` 中声明。Vue 3 可直接在响应式代理上新增属性。

    <details>
    <summary>e.g. </summary>

    ```js
    import { ref } from 'vue'
    const data = ref({  // reactive效果相同
      a: { b: { c: 1, d: [{ e: 1 }] } },
    })
    // 依次修改、替换和新增字段，保持 a.b.d 的结构，便于重复调用。
    function changeData() {
      data.value.a.b.d[data.value.a.b.d.length - 1].e = 2
      data.value.a.b.d.push({ e: 3 })
    }
    function changeData2() {
      data.value.a = { b: { c: 2, d: [{ e: 4 }] } }
    }
    function changeData3() {
      data.value.a.b = { c: 3, d: [{ e: 5 }] }
    }
    function changeData4() {
      data.value.a.f = 2
    }
    ```
    </details>
1. 什么情况下能省掉 ref 的 `.value`（自动解包）？

    1. `<script setup>` 的顶层绑定可直接用于模板。e.g. `const count = ref(0)` 在模板里写 `count + 1`。普通对象里的 ref 参与运算要加 `.value`，单独作为文本插值的最终结果时会自动解包。[模板中的 ref 解包](https://vuejs.org/guide/essentials/reactivity-fundamentals.html#caveat-when-unwrapping-in-templates)

        `<script setup>` 每个实例执行一次，里面创建的 ref 通常各用各的。从模块导入同一个 ref 就会共享它。

        1. `ref()`、`shallowRef()`、`customRef()`、`computed()` 和 `toRef()` 可返回 ref。`toRefs()` 和 Pinia 的 `storeToRefs()` 返回普通对象，属性值才是 ref。
        2. `reactive()`、`shallowReactive()`、`readonly()`、`shallowReadonly()` 返回代理。能否解包要看代理和容器类型。
    1. `ref`的自动解包逻辑

        1. `ref`对象作为`reactive()`返回对象的属性时，会自动解包

            <details>
            <summary>e.g. </summary>

            ```js
            const count = ref(0)
            const state = reactive({  // state.count 指向ref对象，作为reactive因此会自动解包
              count
            })

            console.log(state.count) // 0

            state.count = 1
            console.log(count.value) // 1

            const otherCount = ref(2)

            state.count = otherCount
            console.log(state.count) // 2
            // 原始 ref 现在已经和 state.count 失去联系
            console.log(count.value) // 1
            ```
            </details>
        1. `shallowReactive()`、`shallowReadonly()` 的 ref 属性不自动解包。
        1. 响应式数组按下标取出的 ref、响应式 `Map` 用 `get()` 取出的 ref 都需要显式读 `.value`。

            <details>
            <summary>e.g. </summary>

            ```js
            const books = reactive([ref('Vue 3 Guide')])
            // 这里需要 .value
            console.log(books[0].value)

            const map = reactive(new Map([['count', ref(0)]]))
            // 这里需要 .value
            console.log(map.get('count').value)
            ```
            </details>
        1. 在模板渲染上下文中，只有**顶级**的`ref`属性才会被解包

            若`ref`是文本插值的最终计算值（即`{{ }}`标签），则它将被解包。

            ```vue
            <script setup>
            import { ref } from 'vue'
            const count = ref(0)
            const object = { id: ref(1) }
            const { id } = object
            </script>

            <template>
              <p>{{ count + 1 }}</p>           <!-- 1，count 是顶层 ref -->
              <p>{{ object.id + 1 }}</p>       <!-- [object Object]1，普通对象内的 ref 参与运算 -->
              <p>{{ object.id.value + 1 }}</p> <!-- 2，显式读取后运算 -->
              <p>{{ object.id }}</p>           <!-- 1，ref 是文本插值的最终结果 -->
              <p>{{ id + 1 }}</p>              <!-- 2，id 是顶层 ref -->
            </template>
            ```
1. 响应式对象的整体替换

    1. `reactive()`、`shallowReactive()` 返回的代理

        >1. 重新给局部变量赋值不会通知依赖旧代理的代码。要沿用同一个代理，就修改它的属性。
        >2. 对同一个普通对象多次调用 `reactive()`，Vue 返回同一个代理。
        >3. 再对这个代理调用 `reactive()`，返回的仍是它自己。

        ```js
        const state = reactive({ a: 1, b: 2 })

        Object.assign(state, { a: 100, b: 200 })  // ✅ 更新已有代理上的属性，未列出的属性会保留

        // 如果改用 let 并重新给 state 赋值，已持有旧代理的代码仍指向旧对象。
        ```
    2. `ref()`、`shallowRef()` 返回的 ref

        >保留 ref 本身，给 `.value` 赋一个新对象，依赖它的代码就能读到新值。

        ```js
        const state = ref({ a: 1, b: 2 })

        state.value = { a: 100, b: 200 }          // ✅ 可以整体替换，响应式保留
        ```
1. 替换 `reactive()` 对象里的数组、对象属性

    >`ref` 持有深层响应式对象时也可以这样改，脚本里先取 `.value`。

    ```js
    const apiData = reactive({
      pagination: {
        current: 1,
        pageSize: 10,
        total: 0,
      },
      list: [],
    })

    // 数组可以直接赋值，Vue 会自动处理。
    apiData.list = [{ id: 1 }]
    // 对象属性也可以直接替换。若其他代码持有原 pagination 引用，则用 Object.assign 原地更新。
    apiData.pagination = { current: 1, pageSize: 10, total: 1 }
    ```
1. 解构时区分值、代理和编译器改写

    1. 从普通 `reactive()` 对象、`setup(props)` 的 props 或 `ref.value` 解构，只拿到当时的值。嵌套对象可能仍是代理，但父级换了对象，你拿着的还是旧引用。要跟着变，传 `() => state.field` 或 `toRef(state, 'field')`。
    2. Vue 3.5+ 编译器会改写同一 `<script setup>` 里从 `defineProps()` 直接解构出来的属性读取。传给组合式函数仍要写 `() => id`，`useDetail(id)` 只传当时的值。3.4 及以前默认用 `const props = defineProps(...)` 配合 `() => props.id`。[响应式 props 解构](https://vuejs.org/api/sfc-script-setup.html#reactive-props-destructure)
    3. Pinia 的 state 和 getter 可用 `storeToRefs(store)` 解构，action 可以直接从 store 解构。`defineModel()` 的数组解构则用于取得模型 ref 和修饰符。
1. `toRef(state, 'foo')` 和 `toRefs(state).foo` 都能跟踪源属性。源属性可写时，给 ref 赋值也会改到源对象。props 的只读约束仍然有效。Vue 3.3+ 可用 `toRef(() => props.foo)` 得到只读 ref，传给组合式函数。

    ```js
    const state = reactive({
      foo: 1,
      bar: 2
    })

    // 双向 ref，会与源属性同步
    const fooRef = toRef(state, 'foo')    // 不同于：const fooRef = ref(state.foo)，state.foo是一个纯数值

    // 更改该 ref 会更新源属性
    fooRef.value++
    console.log(state.foo) // 2

    // 更改源属性也会更新该 ref
    state.foo++
    console.log(fooRef.value) // 3


    const stateAsRefs = toRefs(state)   // 支持解构（保持响应式）： const {foo, bar} = stateAsRefs。通过 foo.value、bar.value 响应式访问
    // 这个 ref 和源属性已经“链接上了”
    state.foo++
    console.log(stateAsRefs.foo.value) // 4

    stateAsRefs.foo.value++
    console.log(state.foo) // 5
    ```

    - `toRefs()` 只处理调用时已有的可枚举属性。属性可能还没加，用 `toRef()`。

        ```js
        const state = reactive({
          foo: 1,
        })

        const fooRef = toRef(state, 'foo1') // 对目前不存在的属性设置toRef

        state.foo1 = 1 // 新增属性
        console.log('fooRef.value', fooRef.value) // 1

        fooRef.value++
        console.log('state.foo1', state.foo1) // 2


        const stateAsRefs = toRefs(state) // stateAsRefs 不会包含目前不存在的属性foo2

        state.foo2 = 1 // 新增属性
        console.log('stateAsRefs', stateAsRefs) // 不存在foo2
        ```
1. `toRaw`

    `toRaw(proxy)` 取回原对象，传普通对象就原样返回。`shallowRef(obj).value` 已保留原对象，通常不用再取。直接改原对象会绕过更新通知。[toRaw](https://vuejs.org/api/reactivity-advanced.html#toraw)
1. `markRaw`

    `markRaw(obj)` 标记并返回原对象，例如不希望被代理的第三方类实例。标记只作用于对象本身。若将它的某个普通子对象单独放进 `reactive()`，再读出来仍可能是代理，和原子对象做 `===` 比较就会得到 `false`。
1. `computed`

    > 返回计算属性 ref，按响应式依赖缓存结果。getter 应只计算并返回值，网络请求、DOM 修改等副作用放在侦听器或事件处理器中。

    1. Vue 3.4+ 的组合式写法可以在 getter 第一个参数中读取上一次结果，例如 `computed(previous => count.value <= 3 ? count.value : previous)`。首次计算时 `previous` 为 `undefined`。
    2. 可写计算属性：`computed({ get(previous) {/* 按需return */}, set(newValue) { /* 特殊设置给其他值 */ } })`

        >同样在 Vue 3.4+，选项式 `computed` 的 getter 要用**第二个**参数拿上次的结果，如 `get(_, previous) { … }`。Vue 2 也能写 `get` 和 `set`，但没有这个 `previous` 参数。
1. 侦听器

    1. `watch(source, (newValue, oldValue, onCleanup) => {}, options)` 可以侦听 ref（包括计算属性）、响应式对象、getter 或由这些来源组成的数组。默认先收集依赖，来源变化后才调用回调。

        ```js
        const obj1 = reactive({ count: 0 })
        const obj2 = ref({ count: 0 })


        // ❌不能直接侦听响应式对象的属性值，这里 watch() 得到的参数是一个 number，不是响应式对象
        watch(obj1.count, (count) => {console.log(`Count: ${count}`)})
        watch(obj2.value.count, (count) => {console.log(`Count: ${count}`)})


        // ✅需要用一个返回该属性的 getter 函数
        watch(
          () => obj1.count,
          (count) => {console.log(`Count: ${count}`)},
        )
        watch(
          () => obj2.value.count,
          (count) => {console.log(`Count: ${count}`)},
        )
        watch(
          () => obj2.value.count + obj1.count + 2,  // 任一依赖变化就重新求和，和变了才调用回调
          (count) => {console.log(`Count: ${count}`)},
        )
        ```

        - **直接传响应式对象，默认深层侦听**，改嵌套属性也会触发。传返回这个对象的 getter，默认要换个对象才触发。

            ```js
            const state = reactive({ someObject: { count: 0 } })

            watch(state.someObject, (newValue, oldValue) => {
              console.log('state.someObject1',newValue, oldValue)
              // 在嵌套的属性count变更时触发
              // 注意：`newValue` 此处和 `oldValue` 是相等的
              // 因为它们是同一个对象！

              // 替换 state.someObject 后，此监听器仍侦听旧对象，新对象的变化不会触发它
            })

            watch(
              () => state.someObject,
              (newValue, oldValue) => {
                console.log('state.someObject2', newValue, oldValue)
                // 仅当 state.someObject 被替换时触发（count变化不会触发）
              }
            )

            watch(
              () => state.someObject,
              (newValue, oldValue) => {
                console.log('state.someObject3', newValue, oldValue)
                // state.someObject 被替换时触发（`newValue`和`oldValue`不相等）
                // state.someObject.count 变化时也触发（`newValue`和`oldValue`相等）
              },
              { deep: true }
            )
            ```
        - Vue 3.5+ 可用数字指定 `deep` 最多往下遍历几层。

            >对象越大，遍历所有嵌套属性越费时。按需限制深度。
        - Vue 3.5+ 用 `watch(items, callback, { deep: 1 })` 侦听数组 ref 的整体替换、增删等变化。还要听元素内部字段，就加深或直接用字段的 getter。[数组侦听迁移](https://v3-migration.vuejs.org/breaking-changes/watch.html)
        - `immediate: true` 立即跑一次，`once: true`（Vue 3.4+）跑一次就停。两个一起用，立即执行就用完了这一次。
    1. `watchEffect`（类似：`watchPostEffect`、`watchSyncEffect`）

        默认立即执行一次，自动跟踪同步读取的依赖。`watchEffect(async () => …)` 只跟踪第一次 `await` 前读到的值，e.g. 下例的 `todoId.value`。`watch` 则只跟踪显式传入的来源，回调里额外读取的值不参与触发。

        ```js
        import { ref, watchEffect } from 'vue'

        const todoId = ref(1)
        const data = ref(null)
        const error = ref(null)

        watchEffect(async (onCleanup) => {
          const id = todoId.value
          const controller = new AbortController()
          onCleanup(() => controller.abort())
          error.value = null
          data.value = null
          try {
            const response = await fetch(`/api/todos/${id}`, { signal: controller.signal })
            if (!response.ok) throw new Error(`HTTP ${response.status}`)
            const todo = await response.json()
            if (!controller.signal.aborted) data.value = todo
          } catch (err) {
            if (!controller.signal.aborted) error.value = err
          }
        })
        ```
    1. 副作用清理

        侦听器重新运行前或停止时会执行已登记的清理函数，适合取消上一次请求、移除监听器或清除定时器。

        1. `onWatcherCleanup`（Vue 3.5+）

            在 `watchEffect` 函数或 `watch` 回调里同步调用，放在第一次 `await` 前。
        2. 也可以用 `onCleanup`，它是 `watch` 回调的第三个参数、`watchEffect` 函数的第一个参数。

            >参数 `onCleanup` 绑定到侦听器实例，没有 `onWatcherCleanup` 的同步限制。取消旧请求的清理仍应尽早注册，否则等待期间来源可能已经变化。

            ```js
            watch(id, (newId, oldId, onCleanup) => {
              // ...
              onCleanup(() => {
                // 清理逻辑
              })
            })

            watchEffect((onCleanup) => {
              // ...
              onCleanup(() => {
                // 清理逻辑
              })
            })
            ```
    1. 触发时机。默认 `flush: 'pre'` 的回调会批量执行，在父组件更新之后、所属组件 DOM 更新之前运行。

        读更新后的 DOM 用 `flush: 'post'` 或 `watchPostEffect()`。写入时立即响应，用 `flush: 'sync'` 或 `watchSyncEffect()`，同步回调不批处理。`watch(..., { immediate: true, flush: 'post' })` 的首次回调仍会立即执行，不能假定 DOM 已挂载。[侦听器](https://cn.vuejs.org/guide/essentials/watchers.html)
    1. 停止侦听器

        在 `setup()` 或 `<script setup>` 中同步创建，组件卸载时就会自动停止。数据来得晚，可以先建侦听器，回调里再判断数据是否就绪。Vue 3.5+ 的返回值还提供 `pause()`、`resume()`、`stop()`，直接调用返回值也能停止。

        ```js
        const data = ref(null)
        const stop = watchEffect(() => {
          if (data.value) console.log(data.value)
        })
        // 如需在组件卸载前停止，可调用 stop()。
        ```

        在定时器等异步回调中创建的侦听器，需要保存并调用其返回的停止函数。
1. `<script setup>` 里的 `defineProps`、`defineEmits`、`defineExpose`、`defineModel`、`defineOptions`、`defineSlots` 是编译器宏。无需导入，宏本身不能当函数传，返回值可以接住。e.g. `const props = defineProps(...)`、`const emit = defineEmits(...)`、`const model = defineModel()` 分别得到 props、发事件的函数和模型 ref。[SFC 编译器宏](https://vuejs.org/api/sfc-script-setup.html#defineprops-defineemits)

    `defineProps` 和 `defineEmits` 的运行时选项会提升到实例外，能用导入的定义。依赖实例 ref 或 computed 的逻辑放到实例处理函数里。公开实例方法用 `defineExpose({ focus })`。

    ```vue
    <script setup>
    const props = defineProps({ // 支持解构
      msg: String
    })
    console.log(props.msg)  // 此例将返回值绑定为 props
    </script>

    <template>
      <h2>{{ msg }} === {{ props.msg }}</h2> <!-- 可以直接用msg，也可以props.msg，都是响应式 -->
    </template>
    ```

    ```js
    const emit = defineEmits(['select'])
    function selectItem(id) {
      emit('select', id)
    }
    // 模板中也可直接调用 $emit('select', id)。
    ```

    ```js
    // 或者使用对象形式声明并校验事件（就算校验失败，也会触发事件并传参）
    const emit2 = defineEmits({
      // 没有校验
      click: null,

      // 校验 submit 事件
      submit: ({ email, password }) => {
        if (email && password) {
          return true
        } else {
          console.warn('Invalid submit event payload!')
          return false
        }
      }
    })

    function submitForm(email, password) {
      emit2('submit', { email, password })
    }
    ```

    ```vue
    <script setup>
      defineOptions({
        inheritAttrs: false
      })
    </script>
    ```

    `defineOptions()` 与 `defineSlots()` 自 Vue 3.3 起可用。`defineSlots<...>()` 通过类型参数描述插槽名及插槽参数，为 TypeScript 与 IDE 提供检查和补全。
1. 模板引用（组件、DOM）

    1. `useTemplateRef()`

        Vue 3.5+。首次挂载前引用为 `null`，通过 `v-if` 移除元素后也会回到 `null`。

        ```vue
        <script setup>
        import { useTemplateRef, onMounted } from 'vue'

        // 第一个参数必须与模板中的 ref 值匹配
        const input = useTemplateRef('my-input')
        const div2Ref = useTemplateRef('div2')

        onMounted(() => {
          input.value.focus()
          console.log(div2Ref.value)  // => 数组
        })
        </script>

        <template>
          <input ref="my-input" />
          <div v-for="item in 5" ref="div2" :key="item" />
        </template>
        ```
    1. `ref`

        ```vue
        <script setup>
        import { ref, onMounted } from 'vue'

        // 声明一个 ref 来存放该元素的引用
        // 必须和模板里的 ref 同名
        const myInput = ref(null)
        const div1 = ref([])

        onMounted(() => {
          myInput.value.focus()
          console.log(div1.value)  // => 数组
        })
        </script>

        <template>
          <input ref="myInput" />
          <div v-for="item in 4" ref="div1" :key="item" />
        </template>
        ```
    - 支持与`v-for`配合使用，对应的 ref 中包含的值是一个数组，它将在元素被挂载后包含对应整个列表的所有元素

        >ref 数组并不保证与源数组相同的顺序。
    - `:ref` 也能绑函数。组件每次更新时都会调用，首参是元素引用。

        `<input :ref="(el) => { /* 将 el 赋值给一个数据属性或 ref 变量 */ }">`

        卸载时再调一次，`el` 为 `null`。也可以直接绑组件方法。
    - 子组件的暴露信息

        1. 选项式组件默认公开实例上的数据和方法，可用 `expose: ['focus']` 限定对外接口。普通 `setup(props, { expose })` 中也可调用 `expose({ focus })`。
        2. `<script setup>` 的局部绑定默认私有。父组件通过模板引用调用子组件方法时，子级应使用 `defineExpose({ focus })` 显式公开。

            >在第一个 `await` 前调用 `defineExpose()`，确保父组件取得实例时就能访问这些属性和方法。
        - 公开实例上的顶层 ref 会自动解包，如下例中的 `b`。

            ```vue
            <script setup>
            import { ref } from 'vue'

            const a = 1
            const b = ref(2)

            defineExpose({
              a,    // 父级：子ref.value.a => 1
              b     // 父级：子ref.value.b => 2 （自动解包）
            })
            </script>
            ```
1. 生命周期钩子应当在组件初始化时被**同步**注册。

    钩子也能写在外部函数里，只要从 `setup()` 或 `<script setup>` 一路同步调用到它。

    ```js
    setTimeout(() => {
      onMounted(() => {
        // ❌ 异步注册时当前组件实例已丢失。这将不会正常工作
      })
    }, 100)
    ```

    - 组合式 API 直接在 `setup()` 中写实例初始化逻辑；若与选项式 API 共用，这段代码会在 `beforeCreate` 和 `created` 之前执行。

    `<script setup>`的同步代码、`onBeforeMount`、`onMounted`、`onBeforeUpdate`、`onUpdated`、`onBeforeUnmount`、`onUnmounted`，`onErrorCaptured`、`onRenderTracked`、`onRenderTriggered`、`onActivated`、`onDeactivated`、`onServerPrefetch`

    <details>

    <summary>生命周期图示</summary>

    ![vue 3生命周期图](./images/vue-lifecycle-vue3.png)
    </details>
1. <details>

    <summary>异步组件</summary>

    ```js
    import { defineAsyncComponent, hydrateOnVisible } from 'vue'
    import LoadingCard from './LoadingCard.vue'
    import ErrorCard from './ErrorCard.vue'

    const ReportCard = defineAsyncComponent({
      loader: () => import('./ReportCard.vue'),
      loadingComponent: LoadingCard,
      errorComponent: ErrorCard,
      delay: 200,
      timeout: 10000,
      hydrate: hydrateOnVisible({ rootMargin: '100px' })
    })
    ```

    纯客户端首次渲染 `<ReportCard />` 才调 loader，等待时可显示 LoadingCard。SSR 已有 HTML，3.5+ 用 `hydrateOnVisible` 等元素接近视口再激活，也可选 `hydrateOnIdle`、`hydrateOnMediaQuery`、`hydrateOnInteraction`。父级 `<Suspense>` 默认接管加载状态。要用组件自己的 loading/error/delay/timeout，设 `suspensible: false`。[异步组件与延迟激活](https://vuejs.org/guide/components/async.html) · [Suspense](https://vuejs.org/guide/built-ins/suspense.html)
    </details>
1. `unref(val)` 等价于 `isRef(val) ? val.value : val`。
1. `toValue()`（Vue 3.3+）还能调用 getter 取值。组合式函数要跟踪依赖，在 `watchEffect` 里调用 `toValue(source)`。[响应式工具](https://vuejs.org/api/reactivity-utilities.html#tovalue)
1. `<script setup>` 的顶层 `await` 经过编译器处理，恢复后仍可调用依赖当前组件实例的组合式函数，如 `useRoute()`。

    <details>

    <summary>e.g.</summary>

    ```vue
    <script setup>
    import { useRoute } from 'vue-router'

    await fetchUser() // ✅顶层await

    // 这里依然能工作！
    const route = useRoute()
    </script>
    ```

    ```js
    // ❌ 普通 setup() 函数
    export default {
      async setup() {
        // 此时 getCurrentInstance() 是有值的
        await someAsyncWork()

        // ❌ 此时 getCurrentInstance() 变成了 null
        // 下面这行代码会报错，或者无法获取正确的值
        const route = useRoute()
      }
    }
    ```

    ```vue
    <script setup>
    const myFunc = async () => {
      await someAsyncOp() // ❌非顶层await
      // ❌ 这里的上下文丢失了，编译器不会进入函数内部去注入恢复代码
      useRoute()
    }
    </script>
    ```
    </details>

    - SFC 顶层 `await` 会被编译为 `async setup()`。

        1. 在普通 Vue 客户端应用里，含 `async setup()` 的组件要放在祖先 `<Suspense>` 内。等异步初始化完成再显示组件，期间可用 `#fallback` 展示占位内容。
        2. 只想懒加载组件代码，单用 `defineAsyncComponent` 就行。[异步依赖](https://vuejs.org/guide/built-ins/suspense.html#async-dependencies)

            ```vue
            <Suspense>
              <template #default>
                <AsyncPanel />
              </template>
              <template #fallback>
                <div>Loading...</div>
              </template>
            </Suspense>
            ```

### Vue 3最佳实践
1. 新项目用组合式 API 写 SFC，可选 `<script setup>` 搭配 TypeScript。

    顶层变量和 `vMyDirective` 这类指令可直接用于模板。各实例单独创建状态，共享的才从模块导入。顶层宏的返回值可用，e.g. `defineEmits()` 返回的 `emit`。顶层 `await` 恢复后仍能访问当前实例。

2. 用Composables（组合式函数）替代~~mixins~~

    组合式函数常以 `use` 开头。依赖写在参数里，返回值自己命名，方便复用、推断类型和测试，也避免重名。

    ```js
    // composables/useCounter.js
    import { ref } from 'vue'
    export function useCounter(initialValue = 0) {
      const count = ref(initialValue)
      const increment = () => count.value++
      const decrement = () => count.value--
      return { count, increment, decrement }
    }
    ```
3. 状态要不要整体换？

    - 默认用 `ref`，什么值都能装。e.g. 换一页数据就写 `result.value = nextPage`。模板能解包顶层 ref，脚本要一直读 `someRef.value`，`const { value } = someRef` 只拿到当时的值。

    - 普通对象、数组、集合要保留同一个代理，逐项改，用 `reactive`。
        1. 数组、对象属性都能直接换，e.g. `proxy.属性 = 新数组`、`proxy.属性 = 新对象`。要保留原对象引用，用 `Object.assign(proxy.属性, 新对象)`。这只是浅合并，新对象没有的旧字段会保留。
        2. 持续跟踪属性，用 getter 或 `toRef`、`toRefs`。直接解构保留的是旧值或旧引用。
4. 使用 TypeScript 定义 Props 和 Emits

    在 `<script setup lang="ts">` 中可用类型参数声明 props / emits。下面为事件参数使用命名元组的写法需要 Vue 3.3+。

    ```ts
    const props = defineProps<{
      id: string
      disabled?: boolean
    }>()

    const emit = defineEmits<{
      change: [value: string]
      submit: []
    }>()
    ```
5. 状态管理：使用 Pinia 替代 Vuex

    只在一个组件里用的状态放组件内。要跨页共享、独立于组件生命周期，再用 Pinia。它的 API 贴近组合式 API，方便类型推断。
6. 多个字段分开绑定，用多个 `v-model:propName`，省得先装进对象再拆。
7. 性能优化

    1. 异步组件

        使用`defineAsyncComponent`延迟加载组件，减少初始包大小。

        ```js
        import { defineAsyncComponent } from 'vue'
        const AsyncComp = defineAsyncComponent(() => import('./Heavy.vue'))
        ```
    2. `v-memo`指令

        测过确实是大列表更新慢，再用固定长度的依赖数组跳过子树更新。`v-memo` 和 `v-for` 写在同一元素上。漏掉该行的渲染依赖，界面就可能停在旧值。

        ```vue
        <div v-for="item in list" :key="item.id" v-memo="[item.label, item.selected]">
          {{ item.label }} {{ item.selected ? '已选中' : '未选中' }}
        </div>
        ```
    3. `shallowRef`和`shallowReactive`

        大对象只关心外层变化时，省掉深层响应式处理。
    4. 合理使用`computed`和`watch`

        - 使用`computed`处理派生状态，而不是在模板中写复杂表达式
        - 要明确控制触发来源或比较新旧值，用 `watch`。依赖就是副作用里同步读到的值，可用 `watchEffect`。
        - 对于大型数据结构，使用`watch`的`deep`选项要谨慎，考虑使用`shallowRef`
        - 创建时就要跑，用 `immediate`。只跑一次用 `once`（3.4+）。详情页还要跟着 ID 变，就别开 `once`。
    5. 列表渲染优化

        - 对会排序、增删或带有组件状态的列表，使用稳定且在同级中唯一的 `key`，例如 `item.id`。
        - 避免在`v-for`中使用复杂计算，使用`computed`预处理
        - 对于超长列表，考虑虚拟滚动
    6. 路由懒加载

        路由记录可直接写 `component: () => import('./Detail.vue')`。Vue Router 在首次进入该路由时加载并缓存结果。[路由懒加载](https://router.vuejs.org/guide/advanced/lazy-loading.html)
8. 组件设计原则

    1. 每个组件只做一件事，复杂逻辑提取到 Composables。
    2. 组件名用 PascalCase，见名知意。
    3. 用 TypeScript 或运行时校验 props。
    4. 脚本里 `emit('saveDraft')`，父组件模板用 `@save-draft` 监听。
9. 一个实用的团队约定（Vue 2、Vue 3都一样）

    - 页面组件负责组装数据和交互流程
    - 业务组件负责可复用的界面片段
    - Composable 负责状态与副作用复用
    - 工具函数负责纯逻辑，不依赖 Vue 实例上下文

---

## Vue 2版本（[vue](https://github.com/vuejs/vue)）

> 本节适用于维护 Vue 2 项目。Vue 2 已于 2023 年 12 月 31 日结束官方维护，最终版本为 2.7.16。[官方说明](https://v2.vuejs.org/eol/)

- 心得

    1. 声明组件状态和常量

        >同一模块中的可变对象会被多个组件实例共享。需要各实例独立的对象或数组，应在组件的 `data()` 中新建并返回。

        1. 若是常量，则可以放在组件外，用`const` + 大写和下划线组成。
        2. 视图要用的状态先在 `data()` 声明，派生值用 `computed`。事后加的 `this.新属性 = 值` 只是普通实例属性，Vue 2 跟踪不到。[深入响应式原理](https://v2.cn.vuejs.org/v2/guide/reactivity.html)
    2. 注意内存泄漏（全局副作用）：

        1. 第三方实例、DOM 引用和定时器句柄可保存在实例上。组件销毁后，若全局监听器仍通过闭包引用组件，垃圾回收器就无法释放它。
        2. `beforeDestroy` 里移除手动注册的全局监听，清理定时器、订阅和第三方实例。`<keep-alive>` 缓存的组件可在 `deactivated` 暂停，`activated` 恢复。[避免内存泄漏](https://v2.cn.vuejs.org/v2/cookbook/avoiding-memory-leaks.html)
    3. 请求异步数据的业务结构：

        1. 由独立的 API 模块封装异步请求。
        2. 页面创建或用户交互时，由视图层发起请求。

            1. 需要跨组件共享数据时，可以使用 Vuex：

                1. 视图层用 `store.dispatch()` 分发 action，模板读取 store 的 state 或 getter。
                2. 在 `actions` 中调用 API 模块，拿到数据后 `commit` 对应的 mutation，由 mutation 修改 state。
                3. 返回的数据保存位置：

                    1. 多个组件共享的数据保存在 store 的 state 中。
                    2. 只有当前组件需要的数据，action 也可直接 `return` 给调用方，由组件保存在自己的 `data` 中。
            2. 不使用vuex、直接在view层引入API模块：

                返回的数据保存在Vue组件实例的`data`。
    4. 项目内文件的命名（以下为项目约定）：

        1. 图片文件用：`_`；（除了.vue）其他所有文件用：`-`
        2. .vue组件用：大驼峰式（PascalCase）或`-`短横线隔开式（kebab-case）
        3. 路由.vue组件用：按该网站当前已有的路由规范命名，如：`-`短横线隔开式（kebab-case）
    5. `props`、`data`、`methods`、`computed` 和声明的 `inject` 可通过 `this.名字` 访问，应避免重名。`provide` 声明供后代注入的值。框架自带的实例属性和方法通常以 `$` 开头，如 `vm.$el`、`vm.$data`、`vm.$watch`。

        能通过实例访问，与修改后是否触发渲染，是两个问题。组件渲染时会跟踪实际读取的响应式数据，相关值发生变化后，Vue 将 DOM 更新放入异步队列。
    6. 在需要访问组件 `this` 的选项中，用普通函数声明方法、计算属性或生命周期钩子。方法内部的箭头回调可以继承外层方法的 `this`。
    7. 浏览器会把 DOM 模板里的标签名和属性名转成小写。组件名和 prop 名采用短横线形式，e.g. `UserCard` 写成 `<user-card>`，`userId` 写成 `user-id`。

        `.vue` 文件、JS 字符串模板和 `<script type="text/x-template">` 里的模板交给 Vue 编译，能保留大小写。

        >[Vue 2 组件名大小写](https://v2.cn.vuejs.org/v2/guide/components-registration.html#组件名大小写)
    8. 调试时可以用 Vue Devtools 查看组件实例。DOM 上可能出现的 `__vue__` 属于内部实现，业务代码应通过组件的 `ref` 获取引用。

### 模板插值
双大括号——“Mustache”语法。

1. 支持JS表达式（单个），不支持~~语句~~、~~流控制~~。

    >简单判断一下，把内容写在 `return` 后面，能否作为一个表达式返回？

    <details>
    <summary>e.g.</summary>

    ```html
    <!-- 可行 -->
    {{ number + 1 }}
    {{ ok ? 'YES' : 'NO' }}
    {{ Array.from(words).reverse().join('') }}
    <div :id="'list-' + id"></div>
    <div :id="`list-${id}`"></div>

    <!--
    是语句，不是表达式
    {{ var a = 1 }}

    流控制不会生效，请使用三元运算符表达式
    {{ if ... }}

    不支持分号，无法添加多个表达式
    {{ message; 1 + 1 }}
    -->
    ```
    </details>

    - 双大括号~~不能在HTML attributes中使用~~。想要响应式地绑定一个attribute，应该使用`v-bind`。
2. Vue 2 模板能用组件里的名字和少数全局对象（如 `Math`、`Date`）。要用模块导入的函数，选项式 API 可把它挂到 `methods`。[模板语法](https://v2.cn.vuejs.org/v2/guide/syntax.html)
3. 作用域在所属Vue实例范围内。

    >在模板中使用Vue实例的属性/方法时，省去 ~~`this`~~。

    父级模板里的所有内容都是在父级作用域中编译的；子级模板里的所有内容都是在子级作用域中编译的。

    >作用域插槽中，父级模板仍在父级作用域编译，可通过 `v-slot` 的局部变量访问子级显式传出的值。Vue 2 的 `inline-template` 则会把包裹的内容作为子级自身的模板。
4. `v-slot`和`<slot>`

    父级使用 `<template #header="slotProps">` 提供内容，子级使用 `<slot name="header" :title="title"></slot>` 指定插入位置。父级可以在该插槽中读取 `slotProps.title`。
5. 用于条件、循环或插槽分组的 `<template>` 不生成额外 DOM 元素。
6. 直接在 `.html` 里写 DOM 模板时，组件名用短横线形式，原生 HTML 属性名会被浏览器转成小写。

    ><https://v2.cn.vuejs.org/v2/guide/components-registration.html#组件名大小写>

### 指令 && 特殊attribute
指令（directives）是 Vue 模板中带 `v-` 前缀的特殊 attribute。`:`、`@`、`#` 分别是 `v-bind:`、`v-on:`、`v-slot:` 的缩写。

>编译器将模板转换为渲染函数。组件执行渲染函数时记录读取的响应式依赖，之后相关数据变化才会触发更新。

1. `:`参数

    用于添加指令后的参数。

    - `某指令:[表达式]` 动态指令参数（Vue 2.6+）

        冒号后是动态参数名，e.g. `:[attrName]="value"` 里，`attrName` 为 `'title'` 就绑定 `title`，为 `null` 就移除绑定。表达式应返回字符串或 `null`。参数名中避免空格、引号，DOM 模板里还要避免大写字母。

        >e.g. `v-bind:[表达式]='xx'`（`:[表达式]='xx'`）、`v-on:[表达式]='xx'`（`@[表达式]='xx'`）、`v-slot:[表达式]`（`#[表达式]`）、`v-自定义指令:[表达式]`
2. `v-if`、`v-else`、`v-else-if`

    条件初次为假时，分支不会挂载。条件切换时，Vue 会移除失效分支并渲染新分支；同类型节点可能复用。由 `<keep-alive>` 缓存的组件可以停用并保留状态。

    - 在 Vue 2 中，同类节点还要看 `key` 才能判断能否复用。下面切换登录方式时，用户名和邮箱输入框分别重建，标签和密码框可以复用。Vue 3 会自动给不同条件分支生成不同的 `key`。

        ><details>
        ><summary>e.g.</summary>
        >
        >```vue
        ><template v-if="loginType === 'username'">
        >  <label>Username</label><!-- 复用 -->
        >  <input placeholder='username' key='username'><!-- 不复用（仅复用相同key值或无key值的DOM） -->
        >  <input type="password" placeholder="password"><!-- 复用 -->
        ></template>
        ><template v-else>
        >  <label>Email</label><!-- 复用 -->
        >  <input placeholder='address' key='email'><!-- 不复用 -->
        >  <input type="password" placeholder="password"><!-- 复用 -->
        ></template>
        >```
        ></details>
3. `v-for="值/(值, 键)/(值, 键, 索引) in/of JS表达式/整数"`

    ><details>
    ><summary>Vue 2 同一节点上 <code>v-for</code> 先执行，<code>v-if</code> 每轮判断一次</summary>
    >
    >```html
    ><!-- e.g. -->
    ><li v-for="li in lis" v-if="!li.isComplete">
    >  {{ li }} v-if在v-for循环的每一次都运行判断
    ></li>
    >```
    >
    >避免`v-if`和`v-for`同时用在同一个元素上，可用`<template>`分开。
    >
    >按项过滤时，可将 `visibleItems() { return this.lis.filter(li => !li.isComplete) }` 定义为计算属性，再遍历结果：
    >
    >```html
    ><li v-for="li in visibleItems" :key="li.id">
    >  {{ li }}
    ></li>
    >```
    ></details>

    - 对带局部状态的组件列表，给每项提供稳定且在同级唯一的 `key`。Vue 2.2+ 的开发版会提示组件使用 `v-for` 时缺少 `key`。
    - 尽可能在使用`v-for`时提供`key`属性（除非输出的DOM非常简单，或刻意重用DOM以获取性能提升）

        ><details>
        ><summary>e.g.</summary>
        >
        >```html
        ><div v-for="item in items" :key="item.id">
        >  <!-- 内容 -->
        ></div>
        >```
        ></details>
    - 在组件上使用 `v-for` 时，循环变量处于父级作用域，需要显式传给子级，例如 `<todo-item v-for="item in items" :key="item.id" :todo="item"></todo-item>`。

    >默认按位置复用同类型元素。列表换了顺序，输入框的值或子组件状态可能留在原位。给每项稳定的 `key`，节点就能跟着数据走。[列表渲染](https://v2.cn.vuejs.org/v2/guide/list.html)

4. `v-bind`（`v-bind:xx`缩写：`:xx`；`v-bind:[表达式]='xx'`缩写：`:[表达式]='xx'`）绑定DOM属性与JS表达式的结果

    >绑定是单向的。Vue 2 中，`:data-id="false"` 会移除这个 attribute。Vue 3 会保留 `data-id="false"`，要移除就传 `null` 或 `undefined`。`disabled` 等布尔属性以及 `value` 等 DOM property 有各自的处理规则。

    1. 绑定修饰符：

        1. <details>

            <summary><code>.sync</code>（Vue 2.3+）</summary>

            1. 仅为语法糖：`<my-component :foo.sync="bar"/>`

                >子组件发出 `update:foo` 时，父级用事件携带的新值更新 `bar`。

                等价于：`<my-component :foo="bar" @update:foo="val => bar = val"/>`

                - 若要达到效果（同步更新bar），还需要在组件中添加：

                    ```js
                    Vue.component('myComponent', {
                      props: ['foo'],
                      template: '<p @click="doIt">{{foo}}</p>',
                      methods: {
                        doIt () {
                          this.$emit('update:foo', 'new value') // 触发自己的事件（调用父级的回调函数），父级事件改变值，再传入子组件
                        }
                      }
                    })
                    ```
                >右侧必须可赋值，例如 `doc.title`。拼接结果 `doc.title + '!'` 无法写回。
            2. 同时设置多个prop的语法糖：`<my-component v-bind.sync="对象1"/>`（`对象1`假设有`属性1`、`属性2`）

                等价于：`<my-component :属性1.sync="对象1.属性1" :属性2.sync="对象1.属性2"/>`

                >不能将`v-bind.sync`用在一个字面量的对象上，错误：~~`v-bind.sync="{ title: doc.title }"`~~，必须是`v-bind.sync="对象变量"`。
            </details>
        2. `.prop`（绑定到DOM的`property`而不是HTML标签的 ~~`attribute`~~）
        3. `.camel`（将kebab-case（短横线隔开式）转换为camelCase（小驼峰式））
    2. 特殊的DOM属性：

        `:class`和`:style`指令可以和一般的`class attribute`和`style attribute`共存。

        1. 绑定`class`

            1. `:class="'a b'"`：`class="a b"`
            2. `:class="{ 'a': true, 'b': false }"`：`class="a"`

                `` :class="level ? `level-${level}` : ''" `` === `` :class="{ [`level-${level}`]: level }" ``
            3. `:class="['a', 'b']"`：`class="a b"`
            4. **`:class="[{ 'a': true, 'b': false }, { 'c': true }, 'd', ['e']]"`：`class="a c d e"`**
        2. 绑定`style`

            >1. 自动添加样式前缀。
            >2. CSS属性名可以用小驼峰式（camelCase）或`-`短横线隔开式（kebab-case，需用单引号包裹）命名。

            1. `:style="{ '属性名1': '属性值1', '属性名2': '属性值2' }"`
            2. `:style="[{ '属性名1': '属性值1' }, { '属性名2': '属性值2', '属性名3': '属性值3' }]"`

            - 多重值：渲染数组中最后一个被浏览器支持的值

                e.g. `:style="{ display: ['-webkit-box', '-ms-flexbox', 'flex'] }"`
        3. Vue 2 只有遇到 `false`、`null`、`undefined` 才移除 `disabled` 等原生布尔属性。空字符串、数字 `0`、字符串 `"false"` 都会禁用按钮。[Vue 2 属性处理源码](https://github.com/vuejs/vue/blob/v2.7.16/src/platforms/web/runtime/modules/attrs.ts)

        组件标签上的 `class`、`style` 会与根元素已有的类名、样式合并，即使指定 `inheritAttrs: false` 也一样。Vue 2 将它们单独处理，组件的 `$attrs` 中不含这两项。
    3. 传给子组件的 prop 是字符串还是表达式的值？

        <details>
        <summary>e.g.</summary>

        ```html
        <!-- 传递字符串 -->
        <my-component some-prop="1">传递字符串'1'</my-component>
        <my-component some-prop="a">传递字符串'a'</my-component>

        <!-- 传递表达式的值 -->
        <my-component :some-prop="1">传递表达式：1（Number）</my-component>
        <my-component :some-prop="'1'">传递表达式：'1'（String）</my-component>
        <my-component :some-prop="a">传递表达式：a（变量是什么类型就是什么类型）</my-component>
        ```
        </details>
    4. 不带参数的 `v-bind="对象"` 一次绑定对象里的多个属性。Vue 3.4+ 的 `:属性名` 是单个同名绑定的简写，用途不同。

        >Vue 2 中，单独声明的普通属性优先于 `v-bind="对象"` 的同名属性，与两者书写顺序无关。Vue 3 改为按书写顺序合并。[迁移指南](https://v3-migration.vuejs.org/breaking-changes/v-bind.html)

        <details>
        <summary>e.g.</summary>

        ```html
        <div id="test">
          <a v-bind="objs">绑定 title 和 href</a>
          <a v-bind="{ title: '帮助', href: '#help' }">帮助</a>
        </div>

        <script>
          const vm = new Vue({
            el: '#test',
            data: {
              objs: {
                title: 'My title',
                href: 'http://asd.asd'
              }
            }
          })
        </script>
        ```

        `v-bind="{...$props, ...$attrs}"`。Vue 2 的 `$props` 是声明接收的属性，短横线名转驼峰。`$attrs` 收其余属性（不含 class、style），保留原大小写和 `-`，**不受 `inheritAttrs` 影响**。
        </details>
5. `v-on`（`v-on:xx`缩写：`@xx`；`v-on:[表达式]='xx'`缩写：`@[表达式]='xx'`）事件监听

    >和原生DOM事件不一样，组件触发的事件没有~~冒泡机制~~，只能监听到直接子组件触发的事件。

    0. 绑定方法名，如 `@click="submit"`；或写内联表达式，如 `@click="submit(item)"`。

        >编译器看 `v-on` 的值。合法 JS 标识符或属性路径（`foo`、`foo.bar`、`foo['bar']`）指向处理方法，`foo()`、`count++` 则直接在事件发生时执行。
    1. 事件修饰符：

        1. `.stop` 阻止事件继续传播，`.prevent` 取消默认行为，`.capture` 在捕获阶段监听，`.self` 仅在事件目标为当前元素时执行，`.once` 只执行一次。`.passive` 告知浏览器监听器不会取消默认行为，适用于滚动相关的触摸事件，不能与 `.prevent` 合用。

            - 特殊：

                `.stop/prevent`：不带方法名的修饰符也有效果。`@click.stop`所有该节点的点击事件阻止冒泡，`@click.prevent`所有该节点的点击事件阻止默认行为。
        2. `.enter`、`.tab`、`.delete`、`.esc`、`.space`、`.up`、`.down`、`.left`、`.right`、`.数字键值`、[KeyboardEvent.key的短横线形式](https://developer.mozilla.org/zh-CN/docs/Web/API/UI_Events/Keyboard_event_key_values)、`Vue.config.keyCodes`自定义的键位别名

            键盘按键。`.数字键值` 和 `Vue.config.keyCodes` 是 Vue 2 的写法，Vue 3 已移除。迁移时用按键名，e.g. `@keyup.enter`、`@keyup.page-down`。

            - 系统按键：`.ctrl`、`.alt`、`.shift`、`.meta`

                系统键配合 `keyup` 时，触发那一刻还得按着系统键。e.g. 按住 `ctrl` 松开另一个键，才触发 `@keyup.ctrl`。只松开 `ctrl` 不行。
        3. `.left`、`.right`、`.middle`

            鼠标。
        4. `.native`

            监听组件根元素的原生事件，仅在父级引用子组件处添加。
        5. `.exact`

            只匹配指定的系统修饰键组合（Ctrl、Alt、Shift、Meta）。

        >- 可同时使用，但改变顺序会产生不同效果。
        >
        >    <details>
        >    <summary>e.g.</summary>
        >
        >    ```html
        >    <!-- Alt + C -->
        >    <input @keyup.alt.67="clear">
        >
        >    <!-- Ctrl + Click -->
        >    <div @click.ctrl="doSomething">...</div>
        >
        >    <!-- 会阻止所有点击的默认行为，该元素点击触发doThat -->
        >    <div @click.prevent.self="doThat">...</div>
        >
        >    <!-- 只会阻止该元素点击的默认行为，该元素点击触发doThat -->
        >    <div @click.self.prevent="doThat">...</div>
        >    ```
        >    </details>
    2. 在内联处理器中，`$event` 表示原生 DOM 事件，也可以是组件 `$emit` 传来的第一个参数。直接绑定方法名时，方法接收事件的参数；写成箭头函数时，在形参中接收。

        <details>
        <summary>e.g.</summary>

        ```html
        <div id="test">
          <button @click="report($event)">传入点击事件</button>
          <button @click="report(1, $event)">额外传入数字</button>
          <button @click="report">直接绑定方法</button>
          <button @click="e => report(1, e)">用形参接收事件</button>
        </div>

        <script>
          new Vue({
            el: '#test',
            methods: {
              report(...args) { console.log(...args) }
            }
          })
        </script>
        ```
        </details>
    3. 自定义事件

        在父组件的模板中用 `@事件名` 监听子组件 `this.$emit(事件名, ...参数)` 发出的通知。事件名必须匹配，使用短横线命名可避开 DOM 模板的大小写转换。

        >Vue 2 组件上的 `@click` 默认监听子组件发出的 `click`。若想直接监听根元素的原生事件，写 `@click.native`。包装组件也可把 `$listeners` 转给内部控件。
    4. 支持不带参数绑定（值为**事件-监听器**的键-值的对象）

        >不支持修饰符。

        e.g. `<button v-on="{ mousedown: doThis, mouseup: doThat }"/>`
6. `v-slot` 插槽。把 `v-slot:` 换成 `#` 就是简写，e.g. `#xx`、`#xx="变量"`、`#[表达式]`、`#[表达式]="变量"`。默认插槽的 `v-slot="变量"` 写成 `#default="变量"`。

    `v-slot` 从 Vue 2.6 起可用。具名插槽写在所引用子组件的直接子级 `<template>` 上。子组件通过 `<slot>` 指定内容出口。[Vue 2 插槽](https://v2.cn.vuejs.org/v2/guide/components-slots.html)

    >只有默认插槽，可直接在组件标签上写 `v-slot="slotProps"` 或 `#default="slotProps"`。混用具名插槽时，读取默认插槽参数的内容放进 `<template #default="slotProps">`，普通内容可以不包。

    0. 未使用的插槽内容

        1. 父级提供具名插槽后，只有子组件渲染对应的 `<slot name="名字">` 出口时，这部分内容才会出现。
        2. 使用显式 `<template #default>` 时，把属于默认插槽的内容都放在该模板内。

    >同一个组件调用中，每个插槽名应只提供一份内容。需要多段内容时，将它们放在同一个 `<template #名字>` 中。

    1. 后备内容

        1. 子组件的 `<slot>` 和 `<slot name="default">` 都渲染默认插槽。父级可以显式提供 `#default`，也可以直接在组件标签内书写默认内容。

            >`<slot>`默认`name`、`v-slot`默认插槽名都为：`default`。

            >默认插槽类似 React 的 `props.children`。父级提供内容，子级决定插入位置。
        2. 父级未提供可用内容时，显示 `<slot>` 内的后备内容，例如 `<slot>提交</slot>`。
    2. 具名插槽

        父级用 `<template v-slot:header>` 或 `<template #header>` 提供内容，子组件在 `<slot name="header">` 处渲染它。
    3. 作用域插槽

        父级模板要使用子组件的数据，子级在 `<slot>` 上传出属性，父级用 `v-slot` 接收。

        >`name` 保留给 Vue 选择插槽，不会传给插槽内容。

        1. 子组件的模板，在插槽出口上添加：

            `<slot 子组件属性1="字符串" :子组件属性2="表达式">`

            >`<slot>` 里的后备内容在子组件作用域中编译，直接用子组件的数据。
        2. 父级用 `v-slot="临时变量"` 读取子级在插槽出口处传出的值。

            `<template v-slot="临时变量">{{ 临时变量.子组件属性1 }}{{ 临时变量.子组件属性2 }}</template>`

            （`临时变量 === { 子组件属性1: '字符串', 子组件属性2: 表达式 }`）

            >`临时变量`支持解构。

    - `vm.$slots.名字` 提供普通插槽的 VNode 数组；Vue 2.6+ 还允许通过 `vm.$scopedSlots.名字` 以函数形式访问所有插槽。调用前应确认该插槽存在。

        >1. 父级用作用域插槽接收参数时，从 `vm.$scopedSlots` 取插槽函数，别依赖 `vm.$slots` 也有同名项。
        >2. `vm.$scopedSlots.名(参数)` 传入的对象，正是父级 `v-slot` 收到的临时变量。
        >
        >    e.g.
        >
        >    ```vue
        >    // 父级调用
        >    <Son>
        >      <template v-slot:name1="sonData">
        >        <div>
        >          父级使用子级显性提供的属性对应值：
        >          {{ sonData.a }}
        >          {{ sonData.b }}
        >        </div>
        >      </template>
        >    </Son>
        >
        >
        >    // Son子级调用
        >    vm.$scopedSlots.name1({ a: 'a', b: 'b' }) // 返回插槽内容对应的 VNode 数组
        >    ```

    - 嵌套与非嵌套

        `v-slot` 声明的内容交给它所写在的组件，或直接包着这层 `<template>` 的组件。下面的 `xx1` 传给 `Son1`，`xx2` 传给 `Son2`。

        ```vue
        <Son1>
          <template v-slot:xx1>
            传递给Son1的插槽，下面的内容也是插槽的一部分

            <slot>当前组件默认插槽的后备内容</slot>

            <Son2>
              <template v-slot:xx2>
                传递给Son2的插槽（不是Son1插槽的嵌套）

                <slot>这里也读取当前组件的默认插槽</slot>
              </template>
            </Son2>
          </template>
        </Son1>
        ```

        >两个 `<slot>` 都在当前组件的模板里，读的是**当前组件收到的插槽**。外面多包一层 `Son1` 或 `Son2` 不会改变它的作用域。

        - 利用这个规则可以**逐层转发插槽**。中间组件遍历收到的插槽名，为下一层声明同名插槽，再把下一层传来的插槽参数转回父级。

            ```vue
            // 父级
            <子级>
              <template v-slot:default>
                1
              </template>
              <template v-slot:xx="abc">
                2{{ abc }}
              </template>
            </子级>
            ```

            ```vue
            // 子级
            <div>
              ...
              <子子级>
                <!-- ①+②+③=传递插槽 -->
                <template v-for="(slotFunc, name) in $scopedSlots" v-slot:[name]="slotProps">
                  <slot :name="name" v-bind="slotProps" />  <!-- 用同名出口把 slotProps 传给父级 -->
                </template>

                <!-- 默认插槽的名称也是 default -->
              </子子级>
            </div>
            ```

    <details>
    <summary>e.g.</summary>

    ```vue
    <!-- 父级 -->
    <template>
      <div>
        <!-- 特例：被引用的子组件只使用默认插槽 -->
        <VSlotSon v-slot="临时变量">父级内容{{临时变量.xx}}</VSlotSon>
        <VSlotSon v-slot:default="临时变量">父级内容{{临时变量.xx}}</VSlotSon>
        <VSlotSon #default="临时变量">父级内容{{临时变量.xx}}</VSlotSon>

        <VSlotSon>
          <template v-slot:default>
            default 父级内容
          </template>
          <template v-slot:other1>
            other1 父级内容
          </template>
          <template v-slot:other2="sonData">
            other2 父级内容

            other2 父级使用子级显性提供的属性对应值：
            {{ sonData.someData }}
            {{ sonData.a }}
            {{ sonData.b }}
          </template>
        </VSlotSon>
      </div>
    </template>

    <script>
    import VSlotSon from '@/components/VSlotSon.vue'

    export default {
      components: {
        VSlotSon
      }
    }
    </script>
    ```

    ```vue
    <!-- 子级 VSlotSon.vue -->
    <template>
      <div>
        <slot xx="xxx">slot默认内容</slot>
        <br>
        <slot name="other1">other1 slot默认内容</slot>
        <br>
        <slot name="other2" :someData="obj" :a="obj.a" b="B!哈">other2 slot默认内容</slot>
        <br>
      </div>
    </template>

    <script>
    export default {
      data () {
        return {
          obj: { a: 'aaa', b: 'bbb' }
        }
      }
    }
    </script>
    ```
    </details>
7. `v-model`表单的双向绑定

    >表单的初始状态由 Vue 数据决定。勾选状态在数据里初始化，`<textarea>` 的初值也写在数据里。单选框、复选框和 `<option>` 上的 `value` 仍用来指定选项值。

    1. 表单修饰符：

        `.lazy` 等 `change` 再同步文本。`.trim` 去首尾空白。`.number` 用 `parseFloat()` 转数字，失败就保留原值，清空得到空字符串。对 `type="number"` 的输入框，Vue 2 要显式加 `.number`，Vue 3 自动应用该转换。[Vue 2 表单绑定](https://v2.cn.vuejs.org/v2/guide/forms.html)
    2. 仅针对部分元素：`<input>`、`<textarea>`、`<select>`、组件

        1. 文本类型的`<input>`、`<textarea>`会绑定`value`并侦听`input`事件
        2. 复选框和单选框通过 `checked` 和 `change` 同步。单个复选框默认绑定布尔值，可设 `true-value`、`false-value`；绑定数组时按选中状态增删该选项的值。单选框写入选中项的值。
        3. 单选 `<select>` 读取选中项的值；`<select multiple>` 绑定数组。两者均通过 `change` 更新。
        4. 组件默认使用 `value` prop 和 `input` 自定义事件。原生文件选择框的文件列表只读，应用 `@change` 并读取 `$event.target.files`。

    >双向绑定的目标必须可赋值，例如 `form.title` 或带 setter 的计算属性。

    3. <details>

        <summary>仅为语法糖</summary>

        1. 普通DOM

            `<input v-model="bar">`

            对于普通文本输入，核心行为相当于 `<input :value="bar" @input="bar = $event.target.value">`。Vue 还会处理输入法组字。

            >加 `.trim` 时，赋值前会调用 `$event.target.value.trim()`。[Vue 2 编译器实现](https://github.com/vuejs/vue/blob/v2.7.16/src/platforms/web/compiler/directives/model.ts)
        2. 组件

            `<my-input v-model="bar"/>`

            默认等价于 `<my-input :value="bar" @input="bar = $event"/>`。子组件可用 `model: { prop: 'checked', event: 'change' }` 改写这对名称。

            >子组件应发出新值。例如文本框发出 `this.$emit('input', e.target.value)`，父级可用 `v-model.trim` 处理收到的字符串。

            - 若要达到效果（双向数据绑定），还需要在组件中添加：

                ```js
                Vue.component('myInput', {
                  props: ['value'],
                  template: '<input :value="value" @input="updateValue($event)">',
                  methods: {
                    updateValue (e) {
                      this.$emit('input', e.target.value) // 触发自己的事件（调用父级的回调函数），父级事件改变值，再传入子组件
                    }
                  }
                })
                ```
        </details>
    4. 用 [IME](https://zh.wikipedia.org/wiki/输入法) 输入中文、日文、韩文等，拼字时 `v-model` 不更新。要实时拿到拼字内容，自己绑 `value` 并监听 `input`。
8. `v-once`只渲染元素和组件一次

    随后的重新渲染，元素/组件及其所有的子节点将被视为静态内容并跳过。这可以用于优化更新性能。
9. `v-text` 设置元素的整个 `textContent`，`{{ 表达式 }}` 可以只替换文本中的一部分。

    - 例如 `<span v-text="name"></span>` 渲染姓名；`<span>你好，{{ name }}</span>` 会保留问候语。两种写法都把动态值作为纯文本处理；字符串中的 `<b>` 或 `&nbsp;` 会原样显示。
10. `v-html` 将绑定字符串作为 HTML 插入元素

    ><details>
    ><summary>与其他插值（如：模板插值）的区别</summary>
    >
    >1. `v-html`：`innerHTML`。
    >2. `v-text` 写入 `textContent`，文本插值生成文本节点。
    >
    >    >`innerText`与`textContent`的区别：[MDN：textContent](https://developer.mozilla.org/zh-CN/docs/Web/API/Node/textContent#与innerText的区别)。
    ></details>

    - `v-html` 直接赋值 `el.innerHTML = 值`，不会把字符串当 Vue 模板编译。要组合、复用 UI 就用组件。

    >仅向 `v-html` 传入可信 HTML。需要展示用户提交的富文本时，应先用合适的 HTML 净化库按允许列表清洗，再渲染。[Vue 2 安全指南](https://v2.vuejs.org/v2/guide/security.html)
11. `v-pre`不编译

    >e.g. `<p v-pre>{{ 不编译 }}</p>`
12. `v-show`

    总是渲染出DOM，根据值切换`display`值。

    >不支持`<template>`、不支持`v-else`。
13. `v-cloak` 用于直接写在 HTML 中的模板，避免 Vue 接管前露出 `{{ … }}`。

    先让浏览器加载 `[v-cloak]` 对应的 CSS。挂载后 Vue 移除 `v-cloak`，内容就显示出来。单文件组件的模板在构建时已经编译，通常用不到它。

    >e.g.
    >
    >```html
    ><style>
    >  [v-cloak] { display: none; }
    ></style>
    ><div id="app" v-cloak>{{ message }}</div>
    ><script>
    >  // 已加载带模板编译器的 Vue 2
    >  new Vue({ el: '#app', data: { message: '加载完成' } })
    ></script>
    >```
14. `.`修饰符

    >用于指出一个指令应该以特殊方式绑定。

    使用在`v-on`、`v-bind`、`v-model`后添加。
15. `|` 将表达式的结果传给过滤器，多个过滤器可串联。

    Vue 2 只在文本插值 `{{ }}` 和 `v-bind` 表达式中解析过滤器语法。Vue 3 已移除过滤器，改用方法或计算属性。

    <details>
    <summary>e.g.</summary>

    ```html
    <div id="test">
      <p>{{ 1 | a | b }}</p>    <!-- 3 -->
      <p>{{ num | a | b }}</p>  <!-- 5 -->
      <p :title="num | a | b"></p>  <!-- title 为 5 -->
    </div>

    <script>
      // 局部
      const vm = new Vue({
        el: '#test',
        data: {
          num: 2
        },
        filters: {
          a: function (e) {
            return e * 2
          },
          b: function (e) {
            return e + 1
          }
        }
      })


      // 另一种写法：全局注册时，把下面两行放在 new Vue() 之前，省略局部 filters。
      Vue.filter('a', value => value * 2)
      Vue.filter('b', value => value + 1)
    </script>
    ```
    </details>
16. 自定义指令（在钩子函数中进行业务）

    >只有当所需功能只能通过直接的 DOM 操作来实现时，才应该使用自定义指令。

    `v-自定义指令名`（或`v-自定义指令名="表达式"`、`v-自定义指令名:参数`（`v-自定义指令名:[动态指令]`）、`v-自定义指令名.修饰符` 这些组合）

    ><details>
    ><summary>同一个节点可以添加多个不同参数/修饰符的同一个自定义指令名</summary>
    >
    >e.g. `<div v-observer:10="{ show: xx }" v-observer:20="{ show: yy }" />`：添加2个独立的自定义指令。
    ></details>

    ```js
    // 局部
    new Vue({
      // 在局部的模板内使用
      directives: {
        自定义指令名: 钩子对象,
      }
    })


    // 全局
    Vue.directive('自定义指令名', 钩子对象)
    ```

    ><details>
    ><summary><code>钩子对象中的钩子函数</code></summary>
    >
    >```js
    >const myDirective = {
    >  // 只调用一次，指令第一次绑定到元素时调用。在这里可以进行一次性的初始化设置
    >  bind (el, binding, vnode) {},
    >
    >  // 被绑定元素插入父节点时调用 (仅保证父节点存在，但不一定已被插入文档中)
    >  inserted (el, binding, vnode) {},
    >
    >  // 所在组件的 VNode 更新时调用，但是可能发生在其子 VNode 更新之前。指令的值可能发生了改变，也可能没有。但是你可以通过比较更新前后的值来忽略不必要的模板更新
    >  update (el, binding, vnode, oldVnode) {},
    >
    >  // 指令所在组件的 VNode 及其子 VNode 全部更新后调用
    >  componentUpdated (el, binding, vnode, oldVnode) {},
    >
    >  // 只调用一次，指令与元素解绑时调用
    >  unbind (el, binding, vnode) {}
    >}
    >```
    >
    >钩子函数参数：
    >```js
    >// 可以把副作用的内容绑定到`el`，方便钩子函数之间传递信息
    >el  //指令所绑定的元素，可以用来直接操作 DOM
    >
    >// 钩子对象的函数的第二个参数
    >binding: {
    >  name         // 指令名，不包括`v-`前缀
    >  value        // 指令的绑定值，例如：`v-my-directive="1 + 1"`中，绑定值为`2`
    >  oldValue     // 指令绑定的前一个值，仅在`update`和`componentUpdated`钩子中可用。无论值是否改变都可用
    >  expression   // 字符串形式的指令表达式。例如：`v-my-directive="1 + 1"`中，表达式为`"1 + 1"`
    >  arg          // 传给指令的参数，可选。例如：`v-my-directive:foo`中，参数为`"foo"`
    >  modifiers    // 一个包含修饰符的对象。例如：`v-my-directive.foo.bar`中，修饰符对象为`{ foo: true, bar: true }`
    >}
    >
    >vnode  // Vue 编译生成的虚拟节点
    >
    >oldVnode // 上一个虚拟节点，仅在 update 和 componentUpdated 钩子中可用
    >```
    ></details>
17. 特殊attribute

    1. `key`

        <details>
        <summary>同类节点没写 <code>key</code> 或 <code>key</code> 相同，尽量复用 DOM。换了 key 就找匹配节点移动，找不到才新建，旧节点没用上就销毁。</summary>

        `key` 帮助 Vue 在同一父节点下匹配新旧 VNode。

        1. 没写 `key` 的普通列表通常按位置更新，行内输入框的内容可能留在旧位置。
        2. 用稳定的业务 ID 作 `key`，排序时可找到对应节点并移动，删掉数据时也能移除对应节点。
        3. 同一位置只有一个组件时，主动换 `key` 可以重建实例、重置本地状态。使用 `<keep-alive>` 时还要考虑实例缓存。
        </details>

        >同级 `key` 必须唯一，重复会渲染出错。列表或相同标签、组件切换时尤其要注意，e.g. `v-for`、`v-if`、`<transition/>`、`<transition-group/>`。

        - `key`的取值：

            1. 数据可排序、插入或删除时，数组索引只表示位置，无法标识具体记录。对象遍历的属性名若本身就是稳定的业务标识，则可以作为 `key`。
            2. 别在每次渲染时用 `Math.random()` 生成 `key`。即使没有碰撞，同一条记录也会换键，输入框或子组件可能被重建。
            3. 在同一组兄弟节点中，优先用稳定、唯一的字符串或数字，如记录 ID。仅保存在客户端的新条目，可以在创建时分配一次 ID 并一直保留。

                <details>
                <summary>e.g.</summary>

                ```js
                let localCounter = 1

                function getLocalCounter () {
                  return localCounter++
                }


                // 拉到的每个数据加入唯一id
                const item1 = {}
                item1._id = getLocalCounter()
                ```
                </details>
            4. 已有稳定 ID 时，直接使用 ID；拼上数组索引会使同一项在移动后换键，丢失局部状态。
    2. `ref`

        被用来给原生DOM元素或子组件注册引用信息。引用信息注册在`vm.$refs`对象上。

        >1. 首次读取放在 `mounted`；若刚切换了 `v-if`，在 `this.$nextTick()` 之后读取更新后的引用。
        >2. `vm.$refs`不是响应式的，因此不应该在`template`或`computed`做数据绑定。
        >3. 对于不在循环中的元素，应分别命名；不要依赖重复名称的覆盖顺序。
        >4. Vue 2 将循环内同名的字符串引用收集到数组中；数组下标不应作为数据项移动后的稳定标识。

        1. 添加在原生DOM：指向DOM元素

            >替代原生JS获取DOM，如：~~`document.getElementById`~~。
        2. 添加在子组件：指向子组件Vue实例。
        3. 当与`v-for`一起使用时：指向包含 DOM元素或子组件Vue实例 的数组。
    3. `is`

        有效标签或动态组件。
    4. ~~`slot`~~（已废弃，用`v-slot`替代）

        父级向子组件引入内容。

        `<组件 slot="名字"/>`或`<template slot="名字"><组件/></template>` 改为 `<template v-slot:名字><组件/></template>`。
    5. ~~`slot-scope`、`scope`~~（已废弃，用`v-slot`替代）

        父级通过这个局部变量读取子组件传出的插槽参数。

        `<template slot-scope="临时变量"><组件/></template>` 改为 `<template v-slot="临时变量"><组件/></template>`。

- 针对`<template>`

    1. Vue 2 的 `<template>` 可以组合 `v-if`、`v-else-if`、`v-else`、`v-for`，也可以用 `v-slot` 声明插槽。在 `<template v-for>` 中，应给其实际子元素分别设置唯一 `key`。Vue 3 才把 `key` 移到 `<template>` 上。[迁移指南](https://v3-migration.vuejs.org/breaking-changes/key-attribute.html)
    2. 分组用的 `<template>` 不生成元素，因此需要实际元素的 `class`、`style`、DOM 事件和自定义指令应写在子元素上。

- <details>

    <summary>官方建议的顺序：<a href="https://v2.cn.vuejs.org/v2/style-guide/index.html#元素-attribute-的顺序推荐">元素特性的顺序</a></summary>

    1. 定义（提供组件的选项）

        - `is`
    2. 列表渲染（创建多个变化的相同元素）

        - `v-for`
    3. 条件渲染（元素是否渲染/显示）

        - `v-if`
        - `v-else-if`
        - `v-else`
        - `v-show`
        - `v-cloak`
    4. 渲染方式（改变元素的渲染方式）

        - `v-pre`
        - `v-once`
    5. 全局感知（需要超越组件的知识）

        - `id`
    6. 唯一的特性（需要唯一值的特性）

        - `ref`
        - `key`
        - `v-slot`
        - ~~`slot`~~
        - ~~`slot-scope`~~
        - ~~`scope`~~
    7. 双向绑定（把绑定和事件结合起来）

        - `v-model`
    8. 其它特性（所有普通的绑定或未绑定的特性）
    9. 事件（组件事件监听器）

        - `v-on`
    10. 内容（覆写元素的内容）

        - `v-html`
        - `v-text`
    </details>

### 组件
>普通有状态组件每挂载一次，就创建一个 Vue 实例。Vue 2 的函数式组件没有实例，也没有组件自己的 `this`。

1. 注册组件方式：

    >全局组件一般在创建根实例之前注册。局部注册的组件可在声明它的组件模板中使用。

    ```js
    // 局部
    new Vue({
      components: {
        '组件元素名': 对象 // 仅在此Vue实例中可用
      }
    })

    // 全局
    Vue.component('组件元素名', 对象)
    ```
2. 组件命名：

    >Vue 建议组件使用多词名称，以免与原生 HTML 元素冲突。注册浏览器原生自定义元素时，名称还必须含短横线；Vue 组件也可以使用 PascalCase 注册。

    1. JS 中注册组件常用 PascalCase 或短横线式，声明 prop 常用小驼峰式（camelCase）。
    2. 模板里引用组件和 prop 时，先看谁解析模板。

        1. 浏览器直接解析的 DOM 模板会把大写字母转为小写。用 `<my-card :user-id="id"></my-card>` 对应 `MyCard` 和 `userId`。
        2. JS 字符串模板和 `.vue` 文件能保留大小写，具体能否匹配取决于注册时的名字。

            <details>
            <summary>e.g.</summary>

            ```html
            <script>
            // 注册的组件（https://eslint.vuejs.org/rules/component-definition-name-casing）
            new Vue({
              components: {
                'kebab-cased-component': {},
                camelCasedComponent: {},
                PascalCasedComponent: {}
              }
            })
            </script>


            <!-- HTML必须是`-`短横线隔开式 -->
            1. <kebab-cased-component></kebab-cased-component>
            2. <camel-cased-component></camel-cased-component>
            3. <pascal-cased-component></pascal-cased-component>

            <!-- 在JS字符串模版、.vue组件额外可以使用（https://eslint.vuejs.org/rules/component-name-in-template-casing.html） -->
            1. 无
            2. <camelCasedComponent/>
            3. <pascalCasedComponent/>、<PascalCasedComponent/>
            ```
            </details>
3. 使用组件：

    1. `<组件名/>`

        >单文件组件和字符串模板可使用自闭合写法。浏览器先解析的 DOM 模板中，自定义组件必须写结束标签，例如 `<my-card></my-card>`。
    2. DOM 模板需保留合法的 HTML 嵌套，如表格中用 `<tr is="my-row"></tr>` 渲染行组件。
    3. 动态组件：`<component :is="表达式"/>`

        >`<component is="组件名字符串"/>` 也有效，只是固定渲染这个组件。需要按条件切换时用 `:is`。

        ```html
        <div id="test">
          <component :is="current1"></component>
          <component :is="current2"></component>
        </div>

        <script>
          const vm = new Vue({
            el: '#test',
            data: {
              current1: { template: '<p>111</p>' }, // 对象，则当作组件对象渲染
              current2: 'component2'                // 字符串，则搜索已注册的components
            },
            components: {
              component2: { template: '<p>222</p>' }
            }
          })
        </script>
        ```

        - 外层使用 `<keep-alive>` 可缓存切走的组件实例，切回时保留局部状态。缓存的实例仍会响应数据更新。
    4. `<keep-alive/>`

        把动态组件包在 `<keep-alive>` 中，切走时停用并缓存实例，切回时激活原实例。`include`、`exclude` 按组件名筛选，`max` 限制缓存个数。超出上限会淘汰最久未访问的实例。
4. 通信

    >日常父子通信可用 props 和事件，使数据的来源和修改位置清楚。需要调用输入框的聚焦方法等命令式操作时，可使用 `ref`。

    1. 父子组件间通信

        1. 父级传入 props，子级用 `vm.$emit` 通知父级发生了什么。是否修改数据、传回什么值，由父级决定。

            1. 父 -> 子：通过 `props` 传递数据；父级更新绑定值，子级也会收到新值。

                >已声明的 prop 由组件接收。其余普通 attribute 默认落到组件根元素；设置 `inheritAttrs: false` 后，可用 `v-bind="$attrs"` 将它们传给指定元素或内部组件。Vue 2 单独处理 `class` 和 `style`。

                1. 父级下次渲染时会按最新数据传入 props。子级直接给 prop 赋值，既违反单向数据流，改动也可能被父级覆盖。
                2. 根据用途选择写法。

                    1. 仅展示：直接在模板引用`props`。
                    2. 仅用作本地可编辑状态的初始值：`props` -> `data`。父级替换 prop 后，此本地字段不会自动同步。
                    3. 随传入的值变化而重新计算展示结果，用 `computed`。
                    4. 传入的值变化后要发请求、写日志等，用 `watch`。

                    <details>
                    <summary>e.g.</summary>

                    ```js
                    Vue.component(
                      'myComponent',
                      {
                        props: { father: { type: String, default: '' } },
                        data () {
                          return {
                            son1: this.father  // 取初始值；父级随后替换 father 时不跟随
                          }
                        },
                        computed: {
                          son2() {
                            return this.father.trim() // 按最新值派生展示文本
                          }
                        },
                        watch: {
                          father(data) { // 父级传来的值变化后记录日志
                            console.log(data)
                          }
                        },
                        template: '<div>{{ father }}-{{ son1 }}- {{ son2 }}</div>'
                      }
                    )
                    ```
                    </details>

                >对象和数组按引用传递。用 prop 初始化本地字段后，如果两者仍指向同一对象，修改内部属性仍会影响父级数据。

                ><details>
                ><summary>传递<code>Function</code>数据类型</summary>
                >
                >```vue
                ><template>
                >  <div>
                >    <Son
                >      :func-data="funcData"
                >      :func-methods="funcMethods"
                >    />
                >  </div>
                ></template>
                >
                ><script>
                >import Son from '@/components/Son'
                >
                >function f () {
                >  return '父级方法'
                >}
                >
                >export default {
                >  name: 'Father',
                >  components: {
                >    Son
                >  },
                >  data () {
                >    return {
                >      funcData () {
                >        console.log(f())   // 可访问定义所在模块的函数
                >        console.log(this)  // data 中的函数不会绑定到父实例；this 取决于调用方式
                >      }
                >    }
                >  },
                >  methods: {
                >    funcMethods () {
                >      console.log(f())     // 同样可以访问模块函数
                >      console.log(this)    // 会bind本组件上下文，this指向本组件（传递给子组件或其他bind都不改变this指向本组件）
                >    }
                >  }
                >}
                ></script>
                >```
                ></details>
            2. 子 -> 父：通过`vm.$emit`向上传递事件、参数

                >`vm.$listeners`包含了父作用域中的 (不含 .native 修饰器的) v-on 事件监听器。

                1. 在父级引用子组件处添加`@自定义事件1="父方法"`监听；

                    >若`自定义事件1`是原生事件，可以添加`.native`修饰符，监听组件根元素的原生事件（不再接收子组件的 ~~`vm.$emit`~~）。
                2. 在子组件方法体内添加`vm.$emit('自定义事件1', 参数)`向上传递。

                ><details>
                ><summary>要通知父组件，<code>this.$emit('事件名', e)</code> 和 <code>this.$listeners['事件名']?.(e)</code> 怎么选？</summary>
                >
                >| ​对比项​ | `this.$emit('事件名', e)` | `this.$listeners['事件名']?.(e)` |
                >|------------|-------------|--------------|
                >| ​通信方向​ | 子组件主动通知父组件（向上通信） | 子组件直接调用父组件方法（类似反向调用） |
                >| 事件监听 | 调用当前实例上为此事件注册的监听器 | 直接访问父级用 `v-on` 传入的监听器 |
                >| ​调试可见性​ | Vue DevTools可追踪事件流 | Vue DevTools无法追踪直接方法调用 |
                >| 返回值 | `$emit` 返回组件实例 | 监听器可能被合并或包装，不适合依赖其返回值 |
                >| 适用场景 | 通知父级发生了某事 | 包装组件一般用 `v-on="$listeners"` 整体转交监听器 |
                ></details>

        >（不推荐）可以传递组件的Vue实例，提供给父级或子级调用。

        2. 父 -> 子：触发子组件的方法

            1. 父级引用子组件通过`$refs`直接调用子组件的方法（`vm.$refs.子组件引用名.子组件的methods方法()`）。
            2. Vue 2 还可以在子组件实例上用 `$on` 注册事件，再由父组件通过 `$refs` 对这个实例调用 `$emit`。这种写法依赖组件实例，Vue 3 已移除 `$on`。
            3. 用 prop 表达目标状态，例如 `:open="showDialog"`。子组件要同步第三方控件时，再 `watch` 这个 prop。
    2. 非父子组件通信

        1. 祖孙组件间的通信

            1. `provide/inject` 可从最近的提供者向任意层后代传递数据。Vue 2 不会自动跟踪提供者对普通值的重新赋值；若传递的是已观察对象，读取其响应式属性仍会跟踪变化。

                >只需调用某个方法时，可以直接提供该方法，减少后代组件对祖先实例结构的依赖。
            2. 逐层传递

                1. 祖（`props`） -> 孙：逐层往下传递
                2. 孙（`vm.$emit`） -> 祖：逐层往上传递

                    <details>
                    <summary>e.g.</summary>

                    1. 祖辈

                        ```vue
                        <template>
                          <Emit1
                            @transmission="transmission"
                          />
                        </template>

                        <script>
                        import Emit1 from '@/components/Emit1'

                        export default {
                          name: 'Emit',
                          components: {
                            Emit1
                          },
                          methods: {
                            transmission (...data) {
                              console.log('transmission', ...data)
                            }
                          }
                        }
                        </script>
                        ```
                    2. 中间传递的子级

                        1. 新增方法名（传递参数列表）

                            ```vue
                            <template>
                              <Emit2
                                @transmission="transmission"
                              />
                            </template>

                            <script>
                            import Emit2 from '@/components/Emit2'

                            export default {
                              components: {
                                Emit2
                              },
                              methods: {
                                transmission (...data) {
                                  this.$emit('transmission', ...data)   // 传递参数列表
                                }
                              }
                            }
                            </script>
                            ```
                        2. 不增加方法名（将父级监听器直接传给孙组件，原样保留各参数）

                            ```vue
                            <template>
                              <Emit2 v-on="$listeners" />
                            </template>

                            <script>
                            import Emit2 from '@/components/Emit2'

                            export default {
                              components: {
                                Emit2
                              }
                            }
                            </script>
                            ```
                    3. 孙辈

                        ```vue
                        <template>
                          <button type="button" @click="$emit('transmission', 1, [], {a:3})">
                            Emit2按钮
                          </button>
                        </template>
                        ```
                    </details>
                3. `v-slot`和`<slot>`：逐层插槽

                    <details>
                    <summary>e.g.</summary>

                    ```vue
                    <!-- 祖辈 -->
                    <template>
                      <Son>
                        <template v-slot:next="sonData">
                          {{ sonData }}
                          <br>
                          祖辈信息
                        </template>
                      </Son>
                    </template>

                    <script>
                    import Son from '@/components/Son.vue'

                    export default {
                      components: {
                        Son
                      }
                    }
                    </script>
                    ```

                    ```vue
                    <!-- 中间子级 Son.vue -->
                    <template>
                      <SonSon>
                        <template v-slot:next="sonSonData">
                          {{ sonSonData }}
                          <br>
                          <slot name="next" son1="son1" son2="son2" />
                        </template>
                      </SonSon>
                    </template>

                    <script>
                    import SonSon from '@/components/SonSon.vue'

                    export default {
                      components: {
                        SonSon
                      }
                    }
                    </script>
                    ```

                    ```vue
                    <!-- 孙辈 SonSon.vue -->
                    <template>
                      <div>
                        孙辈
                        <br>
                        <slot name="next" sonson1="sonson1" sonson2="sonson2" />
                      </div>
                    </template>
                    ```
                    </details>
        2. 通用

            1. 多组件共享状态可用 [Vuex](#vuex)。Vue 2 项目用 Pinia 要选 2.x。[Pinia 迁移说明](https://pinia.vuejs.org/cookbook/migration-v2-v3.html)
            2. 在简单的场景下，可以使用一个空的Vue实例作为中央事件总线。

                ```js
                const bus = new Vue() // 将同一实例导出给发布者和订阅者

                // 组件 B 的选项
                const subscriber = {
                  created() { bus.$on('saved', this.onSaved) },
                  beforeDestroy() { bus.$off('saved', this.onSaved) },
                  methods: {
                    onSaved(id) { console.log(id) }
                  }
                }

                // 组件 A 在保存完成后触发；B 此时应已订阅
                bus.$emit('saved', 42)
                ```
            3. ~~其他能被任意地方调用的全局属性（如：cookie、Web Storage、window、等）~~
            4. ~~`postMessage`（或`MessageChannel`）~~

    - 组件的API来自三部分

        `<my-component :子属性="父属性" @父事件="父方法"><template v-slot:某名字="临时变量">插槽内容</template></my-component>`

        1. `props`：允许外部环境传递数据给组件。

            >`$attrs`、`inheritAttrs`
        2. `events`：允许从组件内触发外部环境的副作用。

            >`$listeners`

        >DOM 模板中的属性名和事件名会先被浏览器转为小写。为便于两种模板共用，同一个自定义事件在声明和监听时都写成短横线形式。

        >Vue 2 的 `$attrs`、`$listeners` 只读、浅层响应，跟着父级绑定更新。包装组件可直接转给内部组件。[Vue 2 实现](https://github.com/vuejs/vue/blob/v2.7.16/src/core/instance/render.ts)

        3. `slots`：允许外部环境将额外的内容组合在组件中。

            >`<slot>`、`$scopedSlots`、`$slots`
        - *ref直接引用*
5. 内置组件

    1. `<component/>`动态组件
    2. `<transition/>` 为单个元素或组件的进入、离开添加过渡。
    3. `<transition-group/>` 对列表项的增删与移动应用过渡，每个直接子项都要有唯一的 `key`。
    4. `<keep-alive/>`
    5. `<slot/>` 是标记插槽出口的模板元素。

- 杂项

    1. 父级引用组件时添加属性`ref="字符串"`，可以在Vue实例的`$refs`中访问子组件。
    2. 内联模板：

        引用组件时，添加`inline-template`DOM属性。包裹的内容当做子组件的模板，而不是分发内容。

        <details>
        <summary>e.g.</summary>

        ```vue
        <son-component inline-template>
          <div>
            直接作为 son-component 组件的template，
            并且可以直接使用 son-component 的属性渲染，如：{{ son的属性 }}
          </div>
        </son-component>
        ```
        </details>
    3. `<script type=text/x-template id="id名">`

        ```js
        Vue.component('组件名', {
          template: '#id名'
        })
        ```
    4. `v-once` 会保留首次渲染结果，适合预期之后不再变化的子树。
    5. 若组件内有多个`if-else`的展示逻辑，则尽量创建新的子组件，把每个子组件的逻辑放到子组件内部。
    6. 异步组件。

        ```js
        Vue.component(
          'async-webpack-example',
          // 这个动态导入会返回一个 `Promise` 对象。
          () => import('./my-async-component')
        )


        Vue.component('async-webpack-example', function (resolve) {
          // 这个特殊的 `require` 语法将会告诉 webpack：
          //   自动将你的构建代码切割成多个包，这些包会通过 Ajax 请求加载
          require(['./my-async-component'], resolve)
        })
        ```
    7. Vue 2.3+ 的异步组件工厂可返回含 `component`（Promise）、`loading`、`error`、`delay` 和 `timeout` 的对象，分别配置加载过程和失败状态。[动态组件与异步组件](https://v2.cn.vuejs.org/v2/guide/components-dynamic-async.html)
    8. 递归组件可通过自身 `name` 在模板内引用自己，并用 `v-if` 提供终止条件，例如仅在节点有子项时继续渲染。
    9. 两个文件相互导入组件时，若注册时拿到的组件尚未定义，可以让其中一边通过异步组件延迟解析。[处理边界情况](https://v2.cn.vuejs.org/v2/guide/components-edge-cases.html)

    - 包装组件：转发普通属性、事件和插槽，并显式公开需要的方法。

        >1. `vm.$attrs` 收集父级传入但未声明为 prop 的普通 attribute。Vue 2 的 `class` 和 `style` 单独处理，`inheritAttrs` 不影响 `$attrs` 的内容。
        >
        >    设 `inheritAttrs: false` 后，普通属性由包装组件决定传到哪里。`class` 和 `style` 仍合并到根元素。
        >2. `vm.$listeners` 收集父级传入的组件事件监听器，不含 `.native`。
        >
        >在 DOM 模板中，浏览器会先将属性名转为小写。
        >
        >3. `vm.$scopedSlots` 可按函数形式访问所有插槽（Vue 2.6+）。

        ```vue
        <template>
          <!-- 父级 ref 引用包装组件；内部组件单独保存在 innerComponent -->
          <BaseInput ref="innerComponent" v-bind="$attrs" v-on="$listeners">
            <!-- 传递插槽 -->
            <template v-for="(slotFunc, name) in $scopedSlots" #[name]="slotProps">
              <slot :name="name" v-bind="slotProps" />
            </template>
          </BaseInput>
        </template>

        <script>
        import BaseInput from './BaseInput.vue'

        export default {
          components: { BaseInput },
          inheritAttrs: false,
          methods: {
            // 假设 BaseInput 提供 focus()；父级可调用 this.$refs.field.focus()
            focus() {
              this.$refs.innerComponent.focus()
            }
          }
        }
        </script>
        ```

        >父级的 `ref` 由 Vue 管理。通过包装组件的公开方法调用内部实例，可避免在重排、切换条件或销毁组件时手动同步父级 `$refs`。[组件实例引用](https://v2.cn.vuejs.org/v2/guide/components-edge-cases.html) · [时区选择器的项目案例](../其他前端专项/海外应用总结/多时区/README.md#多时区的一些问题解决方案)

### 单文件组件（Single-File Component，SFC）
SFC 把模板、组件逻辑和样式放在同一份 `.vue` 文件中。构建工具会预编译模板，也可用 `src` 从独立文件引入脚本或样式：

```vue
<!-- MyComponent.vue -->
<template>
  <div class="message">模板会在构建时编译</div>
</template>

<script src="./my-component.js"></script>
<style src="./my-component.css"></style>
```

1. Vue 2 的普通有状态组件模板需要一个根元素。Vue 3 支持多个根节点（Fragment），此时要明确把透传属性绑定到哪个元素，例如 `<main v-bind="$attrs">`。
2. 递归组件要能停下来，e.g. 有子节点才继续渲染。Vue 2 用 `name` 引用自己。Vue 3 的 `<script setup>` 也能用文件名，e.g. 在 `TreeNode.vue` 里写 `<TreeNode />`。[树形组件示例](https://cn.vuejs.org/examples/#tree)
3. 样式引入

    1. 全局样式可以放入口 `import './assets/base.css'`、普通 `<style>` 或 `<style src="./base.css"></style>`。HTML 的 `<link rel="stylesheet">` 也参与层叠。共用基础样式放入口，路径别名、合并和分包看构建配置。

        <details>
        <summary>多处引入同一份 CSS 时会发生什么？</summary>

        同一份 base.css 从入口和 SFC 都引了，会不会去重？资源查询参数、预处理、分包和生产提取配置都有影响。对照构建产物和浏览器实际应用的规则看。
        </details>
    2. 局部样式

        1. `scoped` 给选择器和节点加同一标记，e.g. `.title` 变成 `.title[data-v-xxxx]`。父组件仍能给子组件的单个根元素做布局。插槽归提供内容的父组件，Vue 3 接收方用 `:slotted(.title)` 选中它。`v-html` 生成的节点没标记，从容器用深度选择器匹配。

            <details>
            <summary>Vue 2 的 scoped、深度作用选择器解析结果（vue-loader 15）</summary>

            ```css
            .card .title { color: navy; }
            /* 编译后类似 .card .title[data-v-xxxx] { color: navy; } */

            .card >>> .title { color: navy; }
            /* 编译后类似 .card[data-v-xxxx] .title { color: navy; } */
            ```

            后一条规则会匹配作用域内的 `.card` 下更深处的 `.title`，包括子组件内部的元素。vue-loader 15 也支持 `/deep/` 和 `::v-deep` 组合符，可用于无法解析 `>>>` 的预处理器。[vue-loader 的 Scoped CSS](https://vue-loader.vuejs.org/zh/guide/scoped-css.html)
            </details>

            <details>
            <summary>Vue 3 的 scoped、深度作用选择器解析结果</summary>

            ```css
            .card .title { color: navy; }
            /* 编译后类似 .card .title[data-v-xxxx] { color: navy; } */

            .card :deep(.title) { color: navy; }
            /* 编译后类似 .card[data-v-xxxx] .title { color: navy; } */
            ```

            深度选择器的参数是实际要匹配的选择器。直接引入需要作用域处理的独立样式文件可写 `<style scoped src="./card.css"></style>`。[Vue 3 单文件组件 CSS 功能](https://cn.vuejs.org/api/sfc-css-features.html)
            </details>
        2. `module`：`<style module>.title { color: navy; }</style>` 生成局部类名，模板用 `<h2 :class="$style.title">` 引用。可与同一组件的全局样式或 scoped 样式共存。[vue-loader 的 CSS Modules](https://vue-loader.vuejs.org/zh/guide/css-modules.html)
4. <details>

    <summary>Vue 2 手动挂载独立实例</summary>

    第三方控件只给一个容器时，可手动挂载组件，外层销毁时清理实例和节点。下例假定已有 `#other`。Vue 3 只想换 DOM 位置，用 `<Teleport to="#other">` 就能保留组件关系。

    ```js
    // 某单文件组件One.vue
    import Vue from 'vue'
    import store from '@/store'     // 若是nuxt，则直接使用实例上：vm.$store
    import router from '@/router'   // 若是nuxt，则直接使用实例上：vm.$router
    import OtherComponent from '@/components/Other.vue'

    export default {
      data () {
        return {
          text: '123',
          vm: null
        }
      },
      mounted () {
        // 新建一个Vue实例
        const OtherVue = Vue.extend(OtherComponent)  // 创建Vue子类，继续创建Vue实例需要再`new`创建好的子类
        this.vm = new OtherVue({  // 这里的选项会和 OtherComponent 的选项按各自规则合并
          store,  // 共享store。若是nuxt，则直接：store: this.$store
          router, // 共享router。若是nuxt，则直接：router: this.$router
          beforeDestroy () {    // 合并。先定义的钩子先执行，后定义的钩子后执行
            this.$el.remove()   // 删除dom自己
          },
          methods: {  // 合并。若属性名相同则后定义的覆盖先定义的
            changeFatherText: () => {
              this.text = Math.random() // this为当前的组件One.vue
            }
          },
          computed: {  // 合并。若属性名相同则后定义的覆盖先定义的
            myText: () => {
              return this.text  // this为当前的组件One.vue
            }
          },
          propsData: { title: '详情' } // 假设 OtherComponent 声明了 title prop
        }).$mount()

        document.getElementById('other').appendChild(this.vm.$el)
      },
      beforeDestroy () {
        this.vm.$destroy()
      }
    }
    ```
    </details>

- Vue 2 风格指南中的单文件组件命名约定（项目内保持一致）：

    1. 通用

        1. 两个及以上单词
        2. 大驼峰式（PascalCase）或`-`短横线隔开式（kebab-case）

            >选择一种方式后，应该在项目中始终仅使用这种方式，不要在同一个项目中混用两种命名方式。
    2. 基础组件名（以`Base`、`App`、`V`开头）

        用统一前缀标识项目中的基础按钮、输入框等展示组件，例如 `BaseButton.vue`。
    3. 单例组件名（以`The`开头）

        表达每个页面只出现一次的组件，例如 `TheHeader.vue`。这是命名约定，Vue 不限制实例数量或 prop。
    4. 紧密耦合的组件名（以完整父组件名开头）

        和父组件紧密耦合的子组件应该以父组件名作为前缀命名。

<a name="过渡动画"></a>

<details>
<summary><h3>过渡/动画</h3></summary>

>下面的「下一帧」指浏览器绘制前的时机。Vue 用 `requestAnimationFrame` 安排过渡类名的切换。`nextTick()` 只等待 Vue 完成这一轮 DOM 更新，不保证浏览器已经绘制。

- 插入、更新、移除DOM时，提供过渡/动画的操作

    1. 在CSS过渡/动画中自动应用class（可配合使用第三方CSS动画库，如：[animate.css](https://github.com/animate-css/animate.css)）
    2. 在过渡钩子函数中使用JS直接操作DOM（可配合使用第三方JS动画库，如：[velocity](https://github.com/julianshapiro/velocity)）

1. `<transition/>`（单元素或组件）

    它为当前唯一的直接子元素添加**进入/离开**过渡，本身不渲染额外的 DOM 元素。子组件应渲染可应用动画的单个根元素。

    1. 在 `<transition>` 的子节点上切换下列条件或改 `key` 触发过渡。封装时即使把 `<transition>` 当根节点，条件也放子节点上。Vue 2 从外面切换整个组件可能顺带触发内部过渡，Vue 3 已移除这行为。[过渡作为根节点](https://v3-migration.vuejs.org/breaking-changes/transition-as-root.html)

        1. `v-if`（`v-else`、`v-else-if`）
        2. `v-show`
        3. `<component :is="表达式"/>`
    2. 触发机制：

        1. 启用 CSS 过渡时，Vue 在进入/离开的不同阶段切换类名，并根据元素计算样式判断何时结束。CSS 控制插值与动画。
        2. 注册了 JavaScript 钩子时，Vue 在相应阶段调用它们。纯 JavaScript 动画可用 `:css="false"` 跳过 CSS 检测。
    3. 特殊的props（在`<transition/>`组件引用上添加）：

        1. `name`：用于自动生成CSS过渡/动画类名的前缀（默认：`'v'`）

            <details>
            <summary>进入/离开时如何切换 CSS 类</summary>

            >以下列出 Vue 2 的类名。Vue 3 将两个起始类改为 `v-enter-from` 和 `v-leave-from`，对应自定义属性改为 `enter-from-class` 和 `leave-from-class`。指定 `name="fade"` 后，把默认前缀 `v-` 换成 `fade-`。[Vue 2 过渡](https://v2.vuejs.org/v2/guide/transitions.html) · [Vue 3 过渡](https://cn.vuejs.org/guide/built-ins/transition.html)

            1. 进入过程

                1. `v-enter`：

                    >定义具体进入过渡的样式（若`v-enter-active`使用`animation 配合 @keyframes`，则可以不设置`v-enter`的样式）。

                    定义进入过渡的开始状态。存在时间：在元素插入之前开始；在元素插入之后的下一帧结束（与此同时`v-enter-to`被添加）。
                2. `v-enter-active`：

                    >定义进入过渡/动画的过程时间、延迟、曲线函数（CSS的`transition`或`animation 配合 @keyframes`）。

                    定义进入过渡/动画的整个状态。存在时间：在`v-enter`存在之后、且元素插入之前开始；在过渡/动画完成之后结束。
                3. `v-enter-to`：

                    >定义进入后的目标样式；与元素常态相同时可省略。

                    定义进入过渡的结束状态。存在时间：在元素插入之后下一帧开始 (与此同时`v-enter`被移除)；在过渡/动画完成之后结束。
            2. 离开过程

                1. `v-leave`：

                    >定义元素的初始状态（若和元素本身样式相同，则可以不设置`v-leave`的样式）。

                    定义离开过渡的开始状态。存在时间：在离开过程触发时开始；下一帧结束（与此同时`v-leave-to`被添加）。
                2. `v-leave-active`：

                    >定义离开过渡/动画的过程时间、延迟、曲线函数（CSS的`transition`或`animation 配合 @keyframes`）。

                    定义离开过渡/动画的整个状态。存在时间：在`v-leave`存在之后开始；在过渡/动画完成之后结束。
                3. `v-leave-to`：

                    >定义具体离开过渡的样式（若`v-leave-active`使用`animation 配合 @keyframes`，则可以不设置`v-leave-to`的样式）。

                    离开过程的下一帧，移除 `v-leave` 并添加 `v-leave-to`。过渡结束后移除 `v-leave-to`。`v-if` 会移除元素，`v-show` 则保留元素并隐藏它。
            </details>
        2. 自定义过渡/动画的类名

            >优先级高于普通的类名，主要用于和第三方CSS动画库配合，如：[animate.css](https://github.com/daneden/animate.css)。

            1. `enter-class`
            2. `enter-active-class`
            3. `enter-to-class`
            4. `leave-class`
            5. `leave-active-class`
            6. `leave-to-class`
        3. `type`：指定过渡事件类型（`'transition'`或`'animation'`。默认：自动检测出持续时间长的）
        4. `duration`：不根据过渡/动画的JS事件，而手动设置过渡/动画时间（毫秒）

            >e.g. `:duration="1000"`或`:duration="{ enter: 500, leave: 800 }"`
        5. `css`：是否使用CSS过渡/动画的class（默认：`true`。若`false`，则只触发过渡钩子）
        6. 过渡钩子事件：

            >建议对于仅使用JS过渡的`<transition/>`添加`:css="false"`。

            1. 进入过程

                1. `before-enter`
                2. `enter`（与CSS结合使用。当只用JS过渡时，在`enter`中必须调用函数的第二个参数`done`）
                3. `after-enter`
                4. `enter-cancelled`
            2. 离开过程

                1. `before-leave`
                2. `leave`（与CSS结合使用。当只用JS过渡时，在`leave`中必须调用函数的第二个参数`done`）
                3. `after-leave`
                4. `leave-cancelled`（仅适用于 `v-show`）
        7. `appear`：是否在初始渲染时使用过渡/动画（默认：`false`）

            - （可选）初始渲染时使用额外的类名、钩子事件（`:appear="true"`）

                1. 初始渲染的自定义过渡/动画的类名：

                    1. `appear-class`
                    2. `appear-active-class`
                    3. `appear-to-class`
                2. 初始渲染的过渡钩子事件：

                    1. `before-appear`
                    2. `appear`
                    3. `after-appear`
                    4. `appear-cancelled`
        8. `mode`：（当有子元素切换时，）控制进入/离开的过渡顺序（`'out-in'`：先离开后进入；`'in-out'`：先进入后离开。默认：同时进行）
    4. `<transition/>`内嵌的子元素切换：

        1. Vue 2 会复用同一类型、同一 `key` 的节点。切换两个同标签元素或同类型组件时，为分支指定不同的 `key`，即可触发替换和过渡。不同类型通常已能区分。
        2. Vue 3 为 `v-if/v-else` 分支自动生成不同的 key。若手动指定，分支间要保持不同。

>选择：仅渲染一个节点：`<transition/>`；渲染多个节点：`<transition-group/>`。

2. `<transition-group/>`

    >子元素必须添加 **`key`** 属性。

    1. 触发条件、触发机制与`<transition/>`类似。
    2. 特殊的props（在`<transition-group/>`组件引用上添加）：

        1. `tag`：外层包装元素。Vue 2 默认为 `span`，Vue 3 默认为片段；需要列表语义时可显式写 `tag="ul"`。
        2. `move-class`：用于自动改变定位时引用的类名（默认：`name`属性的值 + `'-move'`）

        - 除了 ~~`mode`~~ 无效之外，拥有与`<transition/>`相同的props

>自制可复用的过渡组件：把`<transition/>`或`<transition-group/>`作为根组件。

</details>

### 插件（plugin）
Vue 2 使用 `Vue.use(plugin, ...options)`。Vue 3 使用 `app.use(plugin, ...options)`，安装范围是当前应用。[Vue 2 插件](https://v2.vuejs.org/v2/guide/plugins.html) · [Vue 3 插件](https://cn.vuejs.org/guide/reusability/plugins.html)

```js
// 插件可以是带 install 方法的对象，也可以直接是安装函数。
const MyPlugin = {}
MyPlugin.install = function (Vue, options) { // 第一个参数是Vue构造器，第二个参数是Vue.use时传入的可选参数对象
  // 0. 插件可以包含所有Vue的全局设置

  // 1. 添加全局方法或属性
  Vue.myGlobalMethod = function () {
    // 逻辑...
  }

  // 2. 添加全局资源（Vue.directive、Vue.filter、Vue.component）

  // 3. 全局混入
  Vue.mixin({
    created: function () {
      // 逻辑...
    },
  })

  // 4. 添加实例方法（约定用`$`开头来命名原型自定义属性）
  Vue.prototype.$myMethod = function (methodOptions) {
    // 逻辑...
  }
}


// 安装插件处使用
Vue.use(MyPlugin, { /* 向MyPlugin传入的参数 */ })

// 同一 Vue 构造器会按插件对象/函数的身份去重。通常在 new Vue() 之前安装，
// 确保首批组件的创建、渲染等流程都能使用插件。
```

- 制作插件供Vue项目使用：

    1. 方案一：导出 包含`install`的对象 或 作为`install`的函数，这样引入者`Vue.use(插件)`就全局注册该插件。
    2. 方案二：导出具体的内容（组件、自定义指令、过滤器、混入），由引入者选择：

        1. 调用对应的全局注册API（如：`Vue.directive('自定义指令名', 导出的自定义指令对象)`）。
        2. 在项目本地插件内局部注册（如：`directives: { '自定义指令名': 导出的自定义指令对象 }`）。

    - 可以合起来导出：

        ```js
        import 组件名字 from './路径/组件名字.vue'

        组件名字.install = (Vue, options = {}) => {
          // 具体install注册组件的各种方式
        }

        export default 组件名字
        ```
        <details>
        <summary>同时导出安装函数和可按需注册的组件</summary>

        ```js
        import BaseButton from './BaseButton.vue'

        export { BaseButton }
        export default {
          install(Vue) {
            Vue.component('BaseButton', BaseButton)
          }
        }
        ```

        Vue 2 的调用方可使用默认导出配合 `Vue.use()`，也可只导入 `BaseButton` 并在组件内局部注册。发布为库时要确保构建产物暴露了约定的导出。
        </details>

### 组件选项
以下按 Vue 2 选项式 API 说明。`new Vue(options)` 创建实例，`Vue.extend(options)` 创建子类，`extends: Base` 与 `mixins: [mixinA, mixinB]` 合并选项。[Vue 2 API](https://v2.vuejs.org/v2/api/)

1. `props`（数组或对象）：声明组件接受的输入

    1. 数组：prop 名的列表。
    2. 对象：`{ prop名: 类型或验证选项 }`。

        - 验证方式：

            1. 内置构造器（如 `String`、`Number`、`Boolean`、`Function`、`Object`、`Array`、`Symbol`、`Date`）或自定义构造器（用 `instanceof` 判断）。`type: null` 表示不限制类型。
            2. 上面类型组成的数组
            3. 对象

                1. `type`：原生构造器、或`自定义构造函数`、或原生构造器和`自定义构造函数`的数组、或`null`
                2. `required`：是否必须（默认：`false`）
                3. `default`：值为 `undefined`（包括未传入）时使用默认值。对象或数组的默认值用工厂函数为每个实例分别创建。显式传入 `null` 会保留该值。

                    `Function` 类型直接把函数当默认值，e.g. `func: { type: Function, default(args) { return args }}`，不用再包一层 `default() { return (args) => args }`。

                    >在默认值工厂中避免依赖组件状态。Vue 3 中默认值工厂可接收原始 props，不能通过 `this` 访问实例。

                >未传 prop 且未设 `default` 时，声明为 `Boolean` 的 prop 默认为 `false`，其他类型通常为 `undefined`。例如 `disabled: Boolean`，写 `<MyButton disabled />` 得到 `true`，写 `:disabled="false"` 才传入布尔值 `false`。`disabled="false"` 传入的是字符串。
                >
                >若同时接受两种类型，顺序也有影响。对 `<MyButton disabled />`，`[Boolean, String]` 得到 `true`，`[String, Boolean]` 得到空字符串。

                >`required` 和 `default` 可以同时声明，但前者仍会在开发时提示缺少必传 prop。应根据组件接口决定是否必传。

                4. `validator(value)`：返回布尔值，开发环境对不合规的输入给出警告。验证器应保持纯函数。Vue 3.4+ 还把完整 props 作为第二个参数传入。

    >prop 从父传到子。要改值，子组件发事件让父组件改。数组和对象传的是引用，子组件改内部字段也会改到父级数据，接口要说清楚。[Vue 2 的 prop](https://v2.vuejs.org/v2/guide/components-props.html)
2. `propsData`（对象`{键:值}`）：创建实例时传递props。

    >限制：只用于`new`创建的实例中。

    常用于测试或手动实例化，传入的值与组件自己的 `props` 声明配合使用。
3. `data`（对象或方法）：数据

    >限制：组件的`data`是方法且返回一个数据对象。

    以`_`或`$`开头的属性不会被Vue实例代理，但可以使用`vm.$data`访问（e.g. `vm.$data._property`）。

4. `computed`（对象）：读取响应式依赖并返回派生值，客户端按依赖缓存结果。getter 应保持同步且无副作用。

    <details>
    <summary>只读计算属性使用 getter，可写计算属性同时提供 get 和 set</summary>

    只写 getter 时，计算属性只读。写了 setter 后，给计算属性赋值会调用 setter，由它更新源数据。setter 内再次给同一计算属性赋值会递归调用自身。

    >异步 getter 会返回 Promise，Vue 不会自动等待其结果。需要随输入发起异步请求时，可用 `watch`，将结果写回状态。

    ```js
    // e.g.
    const vm = new Vue({
      data: {
        firstName: 'firstname',
        lastName: 'lastname'
      },
      computed: {
        fullName: {
          // getter
          get: function () { // 首次读取时求值；依赖变更后，下次读取时重新计算
            return this.firstName + ' ' + this.lastName
          },
          // setter
          set: function (newValue) { // this.fullName被赋值时调用
            const names = newValue.split(' ')
            this.firstName = names[0]
            this.lastName = names[names.length - 1]
            // 这里不允许`this.fullName = 值`会导致死循环
          }
        }
      }
    })

    // 运行 vm.fullName = 'John Doe' 时，setter 会被调用，vm.firstName 和 vm.lastName 也会相应地被更新
    ```
    </details>

    若 getter 没有读取任何响应式依赖，例如只返回 `Date.now()`，客户端就没有可使缓存失效的依赖。

    ><details>
    ><summary>最佳实践​</summary>
    >
    >1. Getter 不应有副作用​
    >
    >    派生排序结果时，先复制数组再操作，例如 `[...this.rows].sort(compareRows)`。直接调用 `this.rows.sort()` 会修改源数组。
    >2. 避免直接修改计算属性值​
    >
    >    返回值由源状态推导。需要改值时修改源状态；可写计算属性的 setter 也应将输入转换为相应的源状态更新。
    ></details>

>要在模板中展示并随之更新的实例属性，先在 `props`、`data` 或 `computed` 中声明。实例创建后才添加的 `this.新变量名` 不会自动接入 Vue 2 的响应式系统。

5. `watch`（对象）：监听实例上的响应式属性或简单点分隔路径，用于执行副作用。需要监听表达式时，可向 `vm.$watch` 传入 getter。

    >支持副作用（改变其他值、异步操作、更改DOM、触发事件、路由跳转、日志记录、持久化写入）

    1. 键名可以是`属性1.子属性2`，来观察嵌套的属性值
    2. 值是对象情况：

        1. `handler`方法（支持`async-await`）
        2. 可以设置`immediate`参数（侦听开始后立即调用一次）
        3. 可以设置`deep`参数

            1. `deep: false`（默认）通常只侦听属性替换。Vue 2 侦听数组时，`push` 等变异方法也会触发回调。侦听对象时，用 `$set`、`$delete` 增删这个对象自身的属性也能触发回调。
            2. `deep: true`：遍历嵌套属性以收集依赖。原地修改对象时，回调的 `newValue`、`oldValue` 可能是同一引用。Vue 2 动态新增属性仍需 `$set`。
    3. 值是数组情况：逐一调用，e.g. `[方法1, 对象1, ...]`

    >还可以用`vm.$watch`（返回`unwatch`方法，取消观察）来观察属性改变。

>这些选项的**初始化**顺序是 `props` → `methods` → `data` → `computed` → `watch`。Vue 2.7 还会在 `props` 与 `methods` 之间调用 `setup()`。计算属性的 getter 通常等首次读取才执行。

6. `el`（CSS选择器字符串 或 HTMLElement实例）：挂载目标

    >限制：只用于`new`创建的实例中。

    实例化时提供 `el` 会立即挂载，也可以稍后调用 `vm.$mount()`。是否需要编译取决于模板是否已经预编译。

    >若`render`和`template`都不存在，挂载DOM元素的HTML会被提取出来用作模板，此时，必须使用 Runtime + Compiler 构建的 Vue 库。
7. `template`（字符串）：组件的字符串模板

    >限制：只在[完整版](https://v2.cn.vuejs.org/v2/guide/installation.html#对不同构建版本的解释)时可用（需要编译器；运行时的runtime版本没有编译器）。

    1. 直接使用字符串，例如 `template: '<div>{{ msg }}</div>'`。
    2. 以 `#` 开头的选择器（如 `template: '#row-template'`）使用所选元素的 innerHTML 作为模板，可搭配 `<script type="text/x-template" id="row-template">`。
8. `render(createElement)` 返回 VNode。[字符串模板的替代方案，可使用 JSX](https://v2.cn.vuejs.org/v2/guide/render-function.html)

    若组件是一个函数组件（`functional: true`），则渲染函数还会接收第二个`context`参数，为没有实例的函数组件提供上下文信息。

    >同时写了 `render` 和 `template` 时，优先使用 `render`。

    ><details>
    ><summary>e.g.</summary>
    >
    >```js
    >export default {
    >  render(createElement) {
    >    return createElement("h1", '标题内容');
    >  },
    >}
    >```
    ></details>

    - [Vue 2 的 JSX 转换工具](https://github.com/vuejs/jsx-vue2)

        1. **组件输入和事件。** Child 接收 `label`，发出 `save`。模板写 `<Child :label="label" @save="save" />`，Vue 2 JSX 分别放在 VNode 数据的 `props`、`on` 里。

            ```jsx
            export default {
              render() {
                return <Child {...{ props: { label: this.label }, on: { save: this.save } }} />
              }
            }
            ```

            React 组件的 JSX 常通过普通 props 传回调。Vue 3 的 VNode 属性结构也有变化，不能把 Vue 2 的 `on: { save: fn }` 原样移植。

        2. **属性合并。** Vue 2 模板中，显式声明的普通属性优先于对象形式的 `v-bind`；Vue 3 模板中同名普通属性按书写顺序覆盖。`class`、`style` 等有各自的合并规则。
        3. **插值与子节点。** 模板的 `{{ value }}` 会把值转为展示文本。编写渲染函数或 JSX 时，按用途显式构建文本、VNode 或子节点数组；例如展示对象可用 `JSON.stringify(item)`。

>Vue 2 客户端首次挂载时，先用 `render`，其次是 `template`，都没有时完整版可取挂载元素的外部 HTML 作为模板。常规挂载会用生成的根节点替换挂载元素。Vue 3 的 `app.mount()` 保留容器元素。

9. `renderError(createElement, error)` 在 `render` 报错时返回备用 VNode。

    >限制：只在dev环境下工作。

    `render`错误将会作为第二个参数传递到`renderError`。
10. `components`（对象）：局部注册组件（仅在此Vue实例中可用）

11. `filters`（对象）：过滤器方法

    方法内部没有代理 ~~`this`~~ 到Vue实例。

    >因为不会被Vue实例代理，所以可以和Vue实例代理的属性同名（`props`、`methods`、`data`、`computed`、`provide/inject`的属性，或`mixins/extends`传入的属性）。
12. `mixins`（`[组件选项1, 组件选项2,...]`）：混入

    mixin数组每一项中的属性，都会合并到组件本身的选项（e.g. mixin的`methods`/`data`/`watch`等，合并到组件的`methods`/`data`/`watch`）。

    1. 同名属性的处理

        1. 生命周期钩子和同名 `watch` 处理器会合并，mixin 的处理器先于组件自身的处理器执行。普通生命周期不会等待前一个处理器返回的 Promise。
        2. Vue 2 的 `data` 会递归合并普通对象，冲突值以组件为先。`methods`、`components` 等按名称合并，同名项以组件为先。Vue 3 的 `data` 合并改为浅合并。
    2. 作用域

        1. 局部：组件局部注册，仅在本组件内起作用，对子组件无效。
        2. 全局：`Vue.mixin`全局注册，将会影响之后创建的（之前的不受影响）Vue实例，包括第三方模板。

>Vue 2 在合并单个组件选项时先处理 `extends`，再按数组顺序处理 `mixins`，最后处理组件自身。每个选项有各自的合并策略。

>[不推荐在Vue 3中继续使用mixin](https://cn.vuejs.org/guide/reusability/composables.html#vs-mixins)。Vue 的 mixin、extend 和 React 的 mixin 有类似问题。mixin 还可依赖其他 mixin，来源难追。成员混在一起会重名，改名、删除时又牵连多个组件，业务越多越难拆。

13. `extends`（组件选项 或 Vue组件或Vue子类）：扩展、继承一个组件

    主要是为了便于扩展单文件组件。
14. `directives`（对象）：自定义指令
15. `provide`（对象 或 返回对象的方法）/`inject`（`Array<string> | { [本地绑定名: string]: provide名 | Symbol | {from: provide名, default: 初始值} }`）

    1. 祖先组件提供依赖，后代组件按键名注入，中间层无需用 props 逐层转交。

        1. 祖辈组件：`provide`写入
        2. 孙辈组件：从组件树中离自身最近（**就近原则**）匹配`provide`中读取到当前的`inject`值。
    2. `provide`/`inject`绑定并不是可响应的。然而，若传入了一个可监听的对象，则其对象的property可响应：

        1. 传递响应式对象

            1. 传递已经响应式的对象。接收方继续访问它的嵌套属性即可跟踪变化。若提供方直接传递当前的基本类型值，后续重新赋值不会自动传到接收方。

                ```js
                export default {
                  data() {
                    return {
                      info: { count: 0 }
                    };
                  },
                  provide() {
                    return {
                      info: this.info // 修改 info.count 可被接收方观察；整体替换 this.info 不会更新已注入的引用
                    };
                  }
                };
                ```
            2. `Vue.observable`创建

                ```js
                const state = Vue.observable({ count: 0 });

                export default {
                  provide() {
                    return {
                      state
                    };
                  },
                };
                ```
        2. 传递读取最新值的方法。后代在模板或计算属性里调用 `reactiveMessage()` 时，才会跟踪方法内部读取的 `this.message`。

            ```js
            export default {
              data() {
                return {
                  message: 'Hello from parent'
                }
              },
              provide() {
                return {
                  reactiveMessage: () => this.message // 使用函数返回响应式数据，getter
                }
              }
            }
            ```
    3. 需要引用提供者实例时使用 `provide() { return { ... } }`，在方法内读取 `this`。
    4. `inject` 可以用 `default` 指定缺少提供者时的回退值。每个接收方需要独立对象时使用工厂函数。
16. `methods`（对象）：可调用方法

    >模板中的 `{{ formatLabel(row) }}` 会在执行这段渲染代码时再次调用方法。事件监听 `@click="save"` 则在点击时执行。需要缓存有响应式依赖的派生结果时，用 `computed`。

><details>
><summary><code>methods</code>、生命周期钩子都能使用<code>async-await</code></summary>
>
>e.g.
>
>```js
>export default {
>  async mounted () {
>    await this.login()
>
>    console.log('登录成功后继续')
>  },
>  methods: {
>    login () {
>      return new Promise((resolve, reject) => {
>        shouldLogin(err => {
>          if (err) {
>            return reject(err)
>          }
>          resolve()
>        })
>      })
>    },
>
>    async openQuestion () {
>      await this.login()
>
>      console.log('登录成功后打开问题')
>    }
>  }
>}
>```
></details>

17. 生命周期钩子

    >`await` 只暂停当前钩子。普通生命周期钩子返回 Promise 后，Vue 会继续执行后续钩子，父子组件也照常挂载。需要等数据就绪才挂载子组件时，可用 `v-if` 控制。服务端渲染的 `serverPrefetch` 另有等待机制。

    1. `beforeCreate`

        >此时还不能依赖 `props`、`methods`、`data`、`computed` 等选项。Vue 2 在这个钩子之后解析 `inject`，初始化状态，再处理 `provide`。Vue 2.7 的 `setup()` 也在 `beforeCreate` **之后**调用，顺序与 Vue 3 不同。

    2. `created`

        >此时可读取已初始化的组件状态，挂载尚未开始。

    3. `beforeMount`

        客户端首次执行渲染函数之前调用，此时还没有挂载好的组件 DOM。
    4. `mounted`

        >同步子组件通常先于父组件挂载。若要在改变状态后读取最新 DOM，可在赋值后 `await this.$nextTick()`。它只等待已排队的 Vue DOM 更新；异步组件、网络请求和浏览器绘制有各自的时机。

        >页面初始数据不依赖 DOM 时，可在 `created` 中请求。若要在切页前完成取数，可在路由守卫或 Nuxt 提供的数据钩子中处理。

    5. `beforeUpdate`

        响应式数据已经变化，DOM 还没修补，可读取更新前的界面。
    6. `updated`

        >`updated` 在本组件因更新而完成 DOM 修补后调用。要读取某次特定状态变更后的 DOM，可在修改处等待 `this.$nextTick()`。
    7. `activated`

        >被 `<keep-alive>` 缓存的组件首次挂载及每次重新激活时调用，可在此处恢复轮询。
    8. `deactivated`

        >被 `<keep-alive>` 缓存的组件切走时调用，可在此处暂停轮询。停用期间实例仍保留在缓存中。
    9. `beforeDestroy`

        >此时实例仍可用。清除定时器、手动注册的全局事件监听器和订阅，销毁第三方控件。

    10. `destroyed`

        >调用时实例的子组件已销毁，渲染及侦听器已停止。手动绑定到 `window`、`document` 或外部事件总线上的监听器仍要自己移除。

        >`v-if` 移除组件、卸载父组件等操作会触发销毁钩子。浏览器关闭页面时无法依赖这些钩子执行。Vue 3 的对应名称是 `beforeUnmount` 和 `unmounted`。

    11. `errorCaptured`：捕获后代组件传播的错误。返回 `false` 可以阻止继续向上传播，错误回退界面应避免再次渲染出错的内容。

    <details>
    <summary>生命周期图示</summary>

    ![vue 2生命周期图](./images/vue-lifecycle-vue2.png)
    </details>
18. `parent`（Vue实例）：指定父组件
19. `name`（字符串）

    >限制：只有作为组件选项时起作用。

    允许组件模板递归地调用自身。

    >1. 用 `Vue.component(id, options)` 全局注册普通选项对象时，若未显式指定 `name`，Vue 2 会用注册名 `id` 补上。
    >2. 指定 `name` 后，警告和 vue-devtools 组件树里能看到组件名，省得猜 `<AnonymousComponent>` 是谁。
20. `delimiters`（`Array<string>`，默认值：`["{{", "}}"]`）：改变纯文本插入分隔符

    >限制：只在[完整版](https://v2.cn.vuejs.org/v2/guide/installation.html#对不同构建版本的解释)时可用。
21. `functional`（`boolean`）：函数式组件

    Vue 2 的函数式组件没有实例和本地 `data`，通过 `render(createElement, context)` 接收数据并返回虚拟节点。省去创建组件实例的开销。
22. `model`（`{ prop?: string, event?: string }`）：修改`v-model`默认使用的属性和事件

    默认：组件上的`v-model`会把`value`用作prop、把`input`用作event。
23. `inheritAttrs`（`boolean`，默认：`true`）

    Vue 2 默认把 props 没接收的普通属性传到根元素。设 `inheritAttrs: false` 后，用 `v-bind="$attrs"` 转给内部控件。`class`、`style` 仍合并到根元素，监听器取 `$listeners`。Vue 3 连同未声明的监听器一起收进 `$attrs`。
24. `comments`（`boolean`，默认：`false`）

    >限制：只在[完整版](https://v2.cn.vuejs.org/v2/guide/installation.html#对不同构建版本的解释)时可用。

    当设为 true 时，将会保留且渲染模板中的 HTML 注释。默认行为是舍弃它们。

- <details>

    <summary>官方建议的顺序：<a href="https://v2.cn.vuejs.org/v2/style-guide/index.html#组件-实例的选项的顺序推荐">组件/实例的选项的顺序</a></summary>

    1. 副作用（触发组件外的影响）

        - `el`
    2. 全局感知（要求组件以外的知识）

        - `name`
        - `parent`
    3. 组件类型（更改组件的类型）

        - `functional`
    4. 模板修改器（改变模板的编译方式）

        - `delimiters`
        - `comments`
    5. 模板依赖（模板内使用的资源）

        - `components`
        - `directives`
        - `filters`
    6. 组合（向选项里合并属性）

        - `extends`
        - `mixins`
    7. 接口（组件的接口）

        - `inheritAttrs`
        - `model`
        - `props/propsData`
    8. 本地状态（本地的响应式属性）

        - `data`
        - `computed`
    9. 事件（通过响应式事件触发的回调）

        - `watch`
        - 生命周期钩子（按照它们被调用的顺序）

            - `beforeCreate`
            - `created`
            - `beforeMount`
            - `mounted`
            - `beforeUpdate`
            - `updated`
            - `activated`
            - `deactivated`
            - `beforeDestroy`
            - `destroyed`
            - `errorCaptured`
    10. 非响应式的属性（不依赖响应系统的实例属性）

        - `methods`
    11. 渲染（组件输出的声明式描述）

        - `template/render`
        - `renderError`
    </details>

### 全局API

以下均为 Vue 2 入口。Vue 3 将应用配置和全局注册放到 `createApp()` 返回的应用上，工具函数如 `nextTick` 使用具名导入。

1. `new Vue(包含组件选项的对象)`

    创建一个Vue实例。
2. `Vue.extend(组件选项对象)`

    使用基础Vue构造器，创建一个`Vue子类`。

    >e.g. `const MyVue = Vue.extend({ props: ['title'] })` 创建子类，`new MyVue({ propsData: { title: '详情' } })` 创建该子类的实例。
3. `Vue.nextTick(回调函数)`或`Vue.nextTick().then(回调函数)`

    修改响应式数据后再调用。回调在这批 Vue DOM 更新完成后执行，不等待网络请求或浏览器绘制。
4. `Vue.set(响应式对象, 键/索引, 新值)`

    <details>
    <summary>用 setWithPath 按路径更新嵌套的响应式属性</summary>

    Vue 2 组件已在 `data()` 中声明 `form: {}` 时，可以用 `$set` 逐层补齐属性。下面的简化版支持点分隔的普通字段和数组索引，数字段表示数组下标。路径由业务代码给定，已有的中间节点应为普通对象或数组。

    ```js
    function setWithPath(target, path, value) {
      const keys = path.split('.')
      const isIndex = key => /^(0|[1-9][0-9]*)$/.test(key)
      if (!keys.every(key => /^[A-Za-z][A-Za-z0-9_]*$/.test(key) || isIndex(key))
          || keys.some(key => key in Object.prototype || key === 'prototype')) {
        throw new Error('路径含有无效字段')
      }

      let node = target
      for (let i = 0; i < keys.length; i++) {
        const key = keys[i]
        if (node === null || typeof node !== 'object' || Array.isArray(node) !== isIndex(key)) {
          throw new Error('字段与已有数据结构不匹配')
        }
        if (i === keys.length - 1) {
          Vue.set(node, key, value)
        } else {
          if (!Object.prototype.hasOwnProperty.call(node, key)) {
            Vue.set(node, key, isIndex(keys[i + 1]) ? [] : {})
          }
          node = node[key]
        }
      }
    }

    setWithPath(this.form, 'address.city', '上海')
    setWithPath(this.form, 'contacts.0.name', '小林')
    ```

    固定路径只有一处时可直接使用两次 `this.$set`；整体替换已声明的 `form` 也能触发更新，例如 `this.form = { ...this.form, address: { ...this.form.address, city: '上海' } }`。
    </details>
5. `Vue.delete(响应式对象, 键/索引)`
6. `Vue.directive('自定义指令名'[, 钩子对象 或 带参数回调函数])`

    注册或获取 **全局**自定义指令。
7. `Vue.filter('过滤器名'[, 带参数回调函数])`

    注册或获取 **全局**过滤器。
8. `Vue.component('组件名'[, 包含组件选项的对象 或 Vue组件或Vue子类])`

    注册或获取 **全局**组件。
9. `Vue.mixin(包含组件选项的对象)`

    注册 **全局**混入，影响注册之后所有创建的每个Vue实例。
10. `Vue.use(plugin, ...options)` 安装[插件](#插件plugin)。
11. `Vue.compile(template字符串模板)`

    将一个 template字符串模板 编译成 `包含render函数的对象`。

    >只在[完整版](https://v2.cn.vuejs.org/v2/guide/installation.html#对不同构建版本的解释)时可用。
12. `Vue.observable(对象)`（Vue 2.6+）

    让一个对象可响应。返回的对象可以直接用于渲染函数和计算属性内，并且会在发生变更时触发相应的更新；也可以作为最小化的跨组件状态存储器。
13. `Vue.version`

    提供字符串形式的Vue安装版本号。
14. `Vue.config`

    Vue 2 的全局配置对象。通常在创建根实例之前设置，具体配置何时生效取决于读取它的阶段。

    包含配置：`silent`、`optionMergeStrategies`、`devtools`、`errorHandler`、`warnHandler`、`ignoredElements`、`keyCodes`、`performance`、`productionTip`。

### Vue实例属性

以下为 Vue 2 实例 API。Vue 3 已移除 `$children`、`$listeners`、`$on/$once/$off`、`$set/$delete` 等，`$scopedSlots` 合入 `$slots`。组件仍可用 `$emit` 通知父级。

1. 实例属性

    `$data`、`$props`、`$el`、`$options`、`$root`、`$children`、`$slots`、`$scopedSlots`、`$refs`、`$isServer`、`$attrs`、`$listeners`

    >`$parent` 看的是运行时组件树。插槽的模板作用域归内容提供者，实际父级却可能是插槽容器或包装组件。用 props、事件、依赖注入，免得写死 `$parent.$parent`。
2. 实例方法/数据

    `$watch`、`$set`、`$delete`
3. 实例方法/事件

    `$on`、`$once`、`$off`、`$emit`
4. 实例方法/生命周期

    `$mount`、`$forceUpdate`、`$nextTick`、`$destroy`

### 响应式系统
1. Vue 2 初始化时，用 `Object.defineProperty` 给普通对象已有的可枚举自有属性加 getter/setter，数组则靠包装变异方法通知更新。Vue 3 的 `reactive()` 返回 Proxy，能跟踪代理上的属性增删、数组下标赋值。ref 靠 `.value` 的访问器收集和触发依赖。[Vue 2 响应式原理](https://v2.vuejs.org/v2/guide/reactivity.html) · [Vue 3 深入响应式系统](https://cn.vuejs.org/guide/extras/reactivity-in-depth.html)

    >1. Vue 2 可在对象交给 Vue 之前使用 `Object.freeze()` 表示这一层数据只读。冻结是浅层的，持有该对象的响应式属性本身仍可被替换。
    >
    >    <details>
    >    <summary>e.g.</summary>
    >
    >    `x: Object.freeze({ y: 1 })`：
    >
    >    1. `x`是响应式的。
    >    2. `x`指向的对象不是响应式的，无法通过`x.y = 2`去响应式修改。
    >    3. 若`x = { y: 2 }`指向新的响应式对象，之后`x.y = 3`会响应式触发视图更新。
    >    </details>
    >2. DOM 引用、计时器句柄等无需驱动视图的值，可保存在每个实例私有的字段中并在卸载时清理。真正供所有实例共享的不可变配置可放在模块作用域。
    >3. 在选项式 API 的 `data()` 中可通过 `this` 读取已解析的 props，也可先用局部变量计算相互关联的初值；此时 `data()` 正在创建的字段还没有挂载到实例上。
2. Vue 2 渲染时，watcher 记下这次读过的响应式数据。改到它们就排队更新，同一轮通常只重渲染组件一次。赋值后想读新 DOM，先 `await this.$nextTick()`。[虚拟 DOM 系统](#虚拟dom系统)
3. 以下操作专指 **Vue 2**。假设操作的是 `data` 中已经观察的属性、对象或数组，且模板依赖相关数据。Vuex 中的写入还应遵循 store 的 mutation 约定。

    1. 导致视图更新：

        1. 原数组的某些mutator方法：`push`、`pop`、`unshift`、`shift`、`reverse`、`sort`、`splice`
        2. 原属性赋值给任意类型的新值（`=`）

            - 原属性的属性值是原对象/原数组：

                1. 扩展原对象：`原对象 = Object.assign({}, 原对象, { 键: 新值 })`或`原对象 = { ...原对象, 键: 新值 }`
                2. 扩展原数组：`原数组 = [ 新值, ...原数组, 新值 ]`或`concat`等
                - 空对象/空数组赋值（`= []`、`= {}`）也是一次重新赋值操作

            - <details>

                <summary>能够正常渲染的情况</summary>

                ```vue
                <template>
                  <div>
                    <p>{{ a }}</p>        <!-- 能够正常渲染展示 -->
                    <p>{{ a.a1 }}</p>     <!-- 能够正常渲染展示 -->
                    <p>{{ a.a1 && a.a1.a2 }}</p> <!-- a1 尚不存在时也能正常渲染 -->
                    <a @click="handleClick0">handleClick0</a>
                    <a @click="handleClick1">handleClick1</a>
                    <a @click="handleClick2">handleClick2</a>
                  </div>
                </template>

                <script>
                export default {
                  data() {
                    return {
                      a: {},
                    };
                  },
                  methods: {
                    handleClick0() {
                      this.a = {};              // 赋值后，template能够正常渲染展示
                    },
                    handleClick1() {
                      this.a = { a1: 1 };       // 赋值后，template能够正常渲染展示
                    },
                    handleClick2() {
                      this.a = { a1: {a2: 2} }; // 赋值后，template能够正常渲染展示
                    },
                  },
                };
                </script>
                ```
                </details>
        3. `Vue.set(原对象/原数组, 键/索引, 新值)`：对嵌套的响应式对象新增属性，或按索引更新数组。Vue 实例和根 `$data` 上需要响应式的顶层字段须预先声明。
        4. `Vue.delete(原对象/原数组, 键/索引)`：原对象/原数组删除原属性
    2. 无法检测原对象/原数组变动：

        >Vue 2 不能直接检测普通对象属性的新增或删除。新增用 `Vue.set`，删除用 `Vue.delete`。若先直接赋值加了新属性，再对同名键调用 `Vue.set`，它仍不会变成响应式属性。此时可以整体替换对象。

        1. 原对象的**新**属性赋值（`=`）。

            >替代方法：`Vue.set(原对象, 键, 新值)`或`原对象 = Object.assign({}, 原对象, { 键: 新值 })`或`原对象 = { ...原对象, 键: 新值 }`
        2. 原数组

            1. 原数组按索引赋值（`=`），无论索引是否已存在。

                >替代方法：`Vue.set(原数组, 索引, 新值)`或`原数组.splice(索引, 1, 新值)`
            2. 直接修改数组的 `length`。

                >缩短数组可用 `原数组.splice(新长度)`。
            3. Vue 2 未包装 `copyWithin`、`fill` 等方法。可先复制数组并修改副本，再把结果赋回响应式属性。

### 虚拟DOM系统
>Vue 2 的虚拟 DOM 实现借鉴了 [Snabbdom](https://github.com/snabbdom/snabbdom)。

><details>
><summary>约定</summary>
>
>1. 虚拟节点 (virtual node，VNode)：Vue通过建立一个VNode反映真实DOM结构。
>2. 虚拟DOM（virtual DOM）：由Vue组件树建立起来的整个**VNode树**。
></details>

- 一般算法实现步骤：

    1. 用JS对象模拟DOM结构，生成虚拟DOM；
    2. 比较前后两棵虚拟DOM的差异；
    3. 把差异应用到真正的DOM结构。

1. 在底层的实现上，Vue将模板编译成虚拟DOM渲染函数。

    <details>
    <summary>e.g.</summary>

    ```js
    // 虚拟DOM的伪代码（对象实现的树形结构）
    let domNode = {
      tag: 'ul',
      attributes: { id: 'myId' },
      children: [
        // where the LI's would go
      ]
    }
    ```
    </details>
2. 组件更新时，渲染器比较新旧 VNode，并复用仍可匹配的 DOM 或组件实例。Vue 3 的模板编译器还会标记动态部分，使运行时能跳过部分比较。[Vue 3 渲染机制](https://cn.vuejs.org/guide/extras/rendering-mechanism.html)

><details>
><summary>虚拟DOM系统的辩证思考：<a href="https://svelte.dev/blog/virtual-dom-is-pure-overhead">Virtual DOM is pure overhead</a></summary>
>
>创建和比较 VNode 也耗时，复用节点能少改 DOM。快不快还得看改了多大范围，改一处文本和重写整块 `innerHTML` 代价就不同。
></details>

3. Vue 根据状态更新 DOM。

    手动改 DOM 不会同步改状态，下次渲染可能被覆盖。接图表、富文本编辑器时，Vue 管容器，第三方库管里面的节点，卸载时再清理。

- Vue实现原理

    模板 → 渲染函数 → VNode 树 → 浏览器中的 DOM。手写渲染函数时也可直接用 `h` 创建 VNode。

    1. `h`函数

        创建VNode的方法封装。
    2. VNode

        VNode 用 JS 对象描述要渲染的内容。组件、片段等 VNode 和真实 DOM 节点并非一一对应。

        1. 种类

            1. html/svg元素
            2. 组件
            3. 纯文本
            4. 注释节点
            5. Vue 3 还支持 Fragment（多个根节点）与 Teleport（将内容渲染到其他 DOM 容器）
    3. 渲染器（renderer）

        根据 VNode 将目标界面挂载到对应平台，或更新已经挂载的界面。在浏览器中，最终更新的是 DOM。

        1. `mount`（原本没有VNode）
        2. `patch`（原本有VNode）

            渲染器按节点类型和 `key` 等判断是否能够复用。一个新旧节点对无法复用时，旧节点被卸载并挂载新节点。对同级列表，稳定的 `key` 帮助算法识别移动、插入和删除。

### [SSR](https://v2.ssr.vuejs.org/zh/)
1. **客户端激活（hydration）。** 服务端输出首屏 HTML，可带上安全序列化的初始状态。浏览器解析 HTML，客户端用同一份状态跑渲染函数，生成 VNode，匹配现有 DOM 并绑事件。Nuxt 传来的数据用来恢复状态。

    <details>
    <summary>如何排查 hydration mismatch</summary>

    先对比服务端 HTML 和客户端**首次渲染**，哪儿不一样？

    1. 结构变了？看浏览器有没有修正无效 HTML，第三方脚本有没有提前改节点。
    2. 内容变了？查随机数、时区和浏览器存储。两端复用初始数据，或先渲染相同的占位，等 `mounted` 再显示浏览器专属内容。

    Vue 2 开发版可能重新渲染，Vue 3 会尝试修复节点，都有开销。[Vue 2 客户端激活](https://v2.ssr.vuejs.org/guide/hydration.html) · [Vue 3 SSR](https://cn.vuejs.org/guide/scaling-up/ssr.html)
    </details>

2. **哪些代码在服务端跑？** `beforeCreate`、`created`、`setup()` 都会跑。挂载、更新、卸载钩子只在客户端跑。访问 `window`、绑 DOM 事件、开需要手动清理的定时器放 `mounted`。服务端预取用 `serverPrefetch`（Vue 2.6+）或 Vue 3 的 `onServerPrefetch`。

    >服务端通常在同一进程处理多个请求。每个请求应创建独立的应用、路由和包含用户数据的 store，避免模块级可变单例把前一个用户的数据带入下一次渲染。

    >Nuxt 2 的页面可用 `asyncData`，也可按版本使用 `fetch` 钩子；Nuxt 3/4 可用 `useAsyncData` 或 `useFetch`，使服务端结果可供客户端激活复用。[Nuxt 数据请求](https://nuxt.com/docs/4.x/getting-started/data-fetching)

3. **接口依赖。** 独立请求可并行发起；依赖某个结果的请求，应取得结果后再调用对应函数。下面假设每个 `api*` 都是返回 Promise 的函数。

    ```js
    function apiFetch () {
      return Promise.all([
        apiA().then(a => Promise.all([apiAA(a), apiAB(a), apiAC(a)])),
        apiB(),
        apiC()
      ])
    }
    ```

    调用方可在整批请求的边界处理失败。若某个失败允许局部回退，再在对应请求处处理。

### Vue性能优化
先区分首屏加载慢与已加载后的交互慢，用浏览器性能面板或 Vue Devtools 记录一次具体操作，再对比优化前后结果。[Vue 性能指南](https://cn.vuejs.org/guide/best-practices/performance.html)

1. 减少不必要的更新。

    1. 在可重排列表中使用稳定、唯一的业务 `key`，使节点与对应的数据项匹配。每次渲染生成随机 key 会强制重建。
    2. 确认内容在组件生命周期内固定时，可用 `v-once`。
    3. Vue 3.2+ 的 `v-memo` 可按依赖数组跳过子树更新，适合测量后确认有开销的大列表；遗漏依赖会造成过期的视图。
    4. 与渲染无关的实例句柄可保存在非响应式字段中。Vue 2 的只读大数据可在观察前浅冻结。
    5. 保持 prop 稳定。例如每项只接收布尔值 `:active="item.id === activeId"`，切换选中项时多数子项的 prop 仍相同。
    6. 用 `computed` 缓存由响应式数据推导的值。Vue 3.4+ 在计算结果保持相同时，可减少对依赖它的副作用的触发；每次创建新对象可能失去这项收益。
    7. Vue 3 中，大量深层数据按不可变方式使用时，可用 `shallowRef` 并整体替换 `.value` 触发更新，或用 `shallowReactive` 跟踪根属性。
2. 把引用放进 `data` 不会自动释放资源。手动加的全局监听、定时器、第三方控件和无用请求要分别移除、销毁或取消。Vue 2 用 `beforeDestroy`，Vue 3 用 `beforeUnmount/onUnmounted`。
3. 长列表若只有少量行可见，可使用虚拟列表，只渲染可视区域及邻近的行。[vue-virtual-scroller](https://github.com/Akryum/vue-virtual-scroller)
4. 在大量重复的行中，减少只为转发数据而存在的组件层级。
5. 路由或较重的非首屏功能可用动态导入拆包，按需加载异步组件。
6. SSR 或静态预渲染可改善首屏内容出现时间。评估时也应计入服务端耗时、客户端脚本和激活开销。

- [网站性能优化](../前端内容/README.md#网站性能优化)-JS代码性能优化（JS通用）

### 例子
1. <details>

    <summary>使用 debounce 或 throttle</summary>

    这两个包装器都要计时。各实例单独建一个，免得互相覆盖输入。销毁时取消未执行的尾调用。[有状态的方法](https://vuejs.org/guide/essentials/reactivity-fundamentals.html#stateful-methods)

    ```vue
    <template>
      <div>
        <input v-model="msg" type="text" @input="handleInput($event.target.value)">
        {{ msg }}
      </div>
    </template>

    <script>
    import debounce from 'lodash.debounce'  // 或：import throttle from 'lodash.throttle'

    export default {
      data () {
        return {
          msg: ''
        }
      },
      created () {
        this.handleInput = debounce(value => this.$emit('search', value), 500)
      },
      beforeDestroy () {
        this.handleInput.cancel()
      }
    }
    </script>
    ```

    ```vue
    <template>
      <div>
        <div ref="referenceDom" style="position: fixed;">参照物DOM</div>
        ...
        <div ref="actDom">滚动需要判定的DOM</div>
        ...
      </div>
    </template>

    <script>
    import throttle from 'lodash.throttle'

    export default {
      data () {
        return {
          isTooHigh: false
        }
      },
      mounted () {
        this.scrollHandle = throttle(this.updatePosition, 400)
        window.addEventListener('scroll', this.scrollHandle, { passive: true })
        this.updatePosition()
      },
      beforeDestroy () {
        window.removeEventListener('scroll', this.scrollHandle)
        this.scrollHandle.cancel()
      },
      methods: {
        updatePosition () {
          const target = this.$refs.actDom.getBoundingClientRect()
          const reference = this.$refs.referenceDom.getBoundingClientRect()
          this.isTooHigh = target.bottom < reference.bottom
        }
      }
    }
    </script>
    ```
    </details>

---
### [vue-router@4](https://github.com/vuejs/router)(Vue 3)
这节的手写路由表适用于 Vue Router 4 和 5。Router 5 把文件路由插件并入主包。原来用 `unplugin-vue-router` 的 Vite 项目，升级后从 `vue-router/vite` 导入插件，移除 `unplugin-vue-router/client` 类型引用和旧插件依赖。直接用 IIFE 构建的项目还要核对 DevTools 依赖。[Vue Router 4 → 5](https://router.vuejs.org/guide/migration/v4-to-v5.html) · [Vue Router 3 → 4](https://router.vuejs.org/guide/migration/)

`props: true` 把路径参数传给页面组件。e.g. 从 `/users/1` 切到 `/users/2` 可能复用实例。侦听 `() => props.id`，设 `immediate: true`，首次和切换都取数。清理回调里取消上次请求。

```js
// main.js（Vue 3 + Vue Router 4 / 5）。App.vue 中用 <RouterView /> 渲染页面。
import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/users/:id', name: 'user', component: () => import('./UserPage.vue'), props: true },
  ],
})
createApp(App).use(router).mount('#app')
```

```vue
<!-- UserPage.vue，假设接口返回 { name: '…' } -->
<script setup>
import { ref, watch } from 'vue'

const props = defineProps({ id: { type: String, required: true } })
const user = ref(null)
const error = ref(null)

watch(() => props.id, async (id, _, onCleanup) => {
  const controller = new AbortController()
  onCleanup(() => controller.abort())
  user.value = error.value = null
  try {
    const res = await fetch(`/api/users/${encodeURIComponent(id)}`, { signal: controller.signal })
    if (!res.ok) throw new Error(`HTTP ${res.status}`)
    const data = await res.json()
    if (!controller.signal.aborted) user.value = data
  } catch (err) {
    if (!controller.signal.aborted) error.value = err
  }
}, { immediate: true })
</script>

<template>
  <p v-if="error">读取用户失败</p>
  <p v-else-if="user">{{ user.name }}</p>
  <p v-else>加载中…</p>
</template>
```

1. `useRouter()` 取路由器，`useRoute()` 取当前路由。传动态参数可用 `router.push({ name: 'user', params: { id: '2' } })`。若指定 `path`，就把参数写进完整路径，例如 `router.push('/users/2')`，另传的 `params` 会被忽略。
2. Router 4 / 5 的前置守卫可直接返回结果。`return false` 取消，返回路由地址重定向，返回 `true` 或 `undefined` 放行。单纯切换 `/users/:id` 的参数时不会再进该路由的 `beforeEnter`。需在切换前确认时，用 `onBeforeRouteUpdate`。确认后再取数，可像上例侦听 `props.id`。
3. `await router.push(...)` 成功时返回假值。守卫取消、被新导航取代、重复导航等会返回导航失败对象，可用 `isNavigationFailure(result)` 判断。守卫抛出的异常则用 `try…catch` 处理。

`createWebHistory()` 使用普通 URL。部署 SPA 时，服务器要让前端路由回退到应用入口，直接访问或刷新 `/users/1` 才能打开。API、静态资源按各自的规则处理，别把缺失的 JS 文件也回退成 HTML。无法配置回退时可用 `createWebHashHistory()`。[路由模式](https://router.vuejs.org/guide/essentials/history-mode.html)

<a name="vue-router3vue-2"></a>

<details>
<summary><h3><a href="https://github.com/vuejs/vue-router">vue-router@3</a>(Vue 2)</h3></summary>

1. 初始化

    ```js
    import Vue from 'vue'
    import VueRouter from 'vue-router'
    import App from './App.vue'
    import UserPage from './UserPage.vue'
    import NotFound from './NotFound.vue'

    Vue.use(VueRouter)
    const router = new VueRouter({
      mode: 'hash', // 浏览器中默认 hash，也可选 history
      routes: [
        { path: '/users/:id', name: 'user', component: UserPage, props: true },
        { path: '/members/:id', redirect: to => ({ name: 'user', params: to.params }) },
        { path: '*', component: NotFound }, // Router 3 的兜底路由放在末尾
      ],
    })
    new Vue({ router, render: h => h(App) }).$mount('#app')
    ```

    - 动态路径可用 `/users/:id?` 匹配可选参数，或用 JS 字符串 `'/users/:id(\\d+)'` 限制为数字。`alias` 保留访问时的 URL，`redirect` 会导航到目标地址。[Router 3 动态路由](https://v3.router.vuejs.org/guide/essentials/dynamic-matching.html)
    - 命名视图用 `components: { default: Main, sidebar: Sidebar }` 配置，各视图可分别指定 `props`。嵌套路由用 `children` 配置，在父组件的 `<router-view />` 中渲染。
    - `base` 指定应用的基路径，`scrollBehavior` 控制滚动位置，`parseQuery` 与 `stringifyQuery` 自定义查询串的解析和生成。`fallback` 是 Router 3 的布尔选项，控制不支持 HTML5 history 的浏览器是否退回 hash 模式。[Router 3 配置](https://v3.router.vuejs.org/api/#router-construction-options)
2. 内置组件

    1. `<router-link/>`：导航

        1. `to`：目标地址
        2. `replace`：（默认：`false`）是否使用`replace`替换`push`
        3. `tag`：（默认：`a`）生成其他标签名
        4. `append`：（默认：`false`）相对导航时将目标追加到当前路径
        5. `exact`：（默认：`false`）：是否精确激活
        6. `event`：（默认：`'click'`）：触发导航的事件
        7. `active-class`：（默认：`'router-link-active'`）：链接激活时使用的CSS类名
        8. `exact-active-class`：（默认：`'router-link-exact-active'`）：被精确匹配时应该激活的CSS类名
    2. `<router-view/>`：渲染路由匹配的组件（可嵌套）

        `name`：（默认：`'default'`）命名视图的名字
3. 注入后在组件中增加

    1. `$router`：路由器实例对象

        1. `app`：Vue根实例
        2. `mode`：路由模式
        3. `currentRoute`：`$route`
        4. `beforeEach/beforeResolve/afterEach(方法)`：导航守卫
        5. `go(数字)`
        6. `back()`
        7. `forward()`
        8. `push(路由字符串或对象[, 完成回调函数[, 失败回调函数]])`
        9. `replace(路由字符串或对象[, 完成回调函数[, 失败回调函数]])`

        >`router.push({ query: { page: '2' } })` 会用这份 query 生成新地址。要保留其他查询参数，写 `router.push({ query: { ...this.$route.query, page: '2' } })`。页面组件通常复用，浏览器无需整页刷新。

        10. `getMatchedComponents(location?)`
        11. `resolve(location, current?, append?)`
        12. `addRoute(route)`（3.5+），旧接口 `addRoutes(routes)` 已弃用。
        13. `onReady(callback, [errorCallback])`
        14. `onError(callback)`
    2. `$route`：当前激活的路由的状态信息

        1. `path`：绝对路径
        2. `params`：动态路由的路由参数对象
        3. `query`：查询参数对象
        4. `hash`：hash值
        5. `matched`：匹配到的路由数组
        6. `fullPath`：完整路径
        7. `name`：路由名称
        8. `redirectedFrom`：发生重定向时记录来源的完整路径（Router 3 中为字符串）。

        - <details>

            <summary>检测路由变化，可以在组件中<code>watch</code>注入的<code>$route</code>或使用额外的钩子（导航守卫）</summary>

            ```js
            new Vue({
              watch: {
                '$route' (to, from) {
                  // 对路由变化作出响应...
                }
              }
            })
            ```
            </details>
    3. 增加钩子：`beforeRouteEnter`、`beforeRouteUpdate`、`beforeRouteLeave`
4. 导航守卫

    ><details>
    ><summary>守卫接收三个参数<code>to, from, next</code></summary>
    >
    >1. `to`：即将进入的目标`$route`
    >2. `from`：正在离开的`$route`
    >3. `next`：Router 3 的前置守卫在每条执行分支中应调用一次。`next()` 放行，`next(false)` 取消，`next('/login')` 重定向。后置钩子 `afterEach` 没有 `next` 参数。
    ></details>

    1. 全局（通过router对象）

        1. `router.beforeEach((to, from, next) => next())`
        2. `router.beforeResolve((to, from, next) => next())`
        3. `router.afterEach((to, from) => {})`
    2. 路由配置中

        `beforeEnter (to, from, next) { next() }`
    3. 组件内新增钩子

        1. `beforeRouteEnter(to, from, next) { next(vm => vm.load()) }`。组件实例还没创建，不能用 `this`。若组件提供 `load()` 方法，可通过 `next` 的回调在实例创建后调用。
        2. `beforeRouteUpdate (to, from, next) { next() }`
        3. `beforeRouteLeave (to, from, next) { next() }`

    - 完整的导航解析流程

        1. 导航被触发；
        2. 在失活的组件里调用`beforeRouteLeave`守卫；
        3. 调用全局的`beforeEach`守卫；
        4. 在重用的组件里调用`beforeRouteUpdate`守卫；
        5. 在路由配置里调用`beforeEnter`；
        6. 解析异步路由组件；
        7. 在被激活的组件里调用`beforeRouteEnter`；
        8. 调用全局的`beforeResolve`守卫；
        9. 导航被确认；
        10. 调用全局的`afterEach`钩子；
        11. 触发DOM更新；
        12. 用创建好的实例调用`beforeRouteEnter`中的`next`回调函数。
5. 注意

    1. 同一路由记录仅参数变化时，页面实例通常复用，因而 `created`、`mounted` 不会重跑。需要响应参数变化时，可侦听具体参数或使用 `beforeRouteUpdate`。
    2. Router 3 按路由定义顺序匹配，e.g. `/users/new` 要写在 `/users/:id` 前面，兜底路由 `*` 放最后。Router 4 / 5 会按路径的匹配规则评分，兜底路由改用 `/:pathMatch(.*)*`。
    3. 嵌套子路由的 `path` 以 `/` 开头时按绝对路径匹配，组件仍渲染在父级的 `<router-view>` 里。

        ```js
        const route = {
          path: '/layout',
          name: 'layout',
          component: Layout,
          children: [
            {
              path: '/welcome1',            // 解析路径为：/welcome1
              name: 'Welcome',
              component: () => import(/* webpackChunkName: "default/welcome" */ '@/default/views/welcome/index'),
             },
            {
              path: 'welcome2',            // 解析路径为：/layout/welcome2
              name: 'WelcomeNested',
              component: () => import(/* webpackChunkName: "default/welcome" */ '@/default/views/welcome/index'),
             },
          ]
        }
        ```
</details>

### [pinia](https://github.com/vuejs/pinia)（替代~~vuex~~）

Vue 2 项目使用支持 Vue 2 的 Pinia 2.x。Pinia 3 起仅支持 Vue 3。下文 Pinia 示例使用 Vue 3，折叠区的 `new Vuex.Store()` 示例使用 Vue 2 + Vuex 3。[Pinia 迁移说明](https://pinia.vuejs.org/cookbook/migration-v2-v3.html)

1. `createPinia()`创建pinia实例
2. `defineStore(id, options)` 或 `defineStore(id, setup, options?)` 返回 `useStore`，调用 `useStore()` 才取得实例。同一 Pinia 中，`id` 是 store 的唯一标识。

    ```js
    // stores/session.js
    import { defineStore } from 'pinia'

    export const useSessionStore = defineStore('session', {
      state: () => ({ user: null }),
      getters: { isLoggedIn: state => state.user !== null },
      actions: { signOut() { this.user = null } },
    })
    ```

    ```js
    // main.js（SPA）
    import { createApp } from 'vue'
    import { createPinia } from 'pinia'
    import App from './App.vue'

    const app = createApp(App)
    app.use(createPinia())
    app.mount('#app')
    ```

    ```vue
    <!-- 组件中直接访问 state、getter 和 action -->
    <script setup>
    import { useSessionStore } from './stores/session.js'
    const session = useSessionStore()
    </script>
    <template>
      <button v-if="session.isLoggedIn" @click="session.signOut">退出登录</button>
    </template>
    ```

    SSR 中，每次请求都应创建独立的 app、router 和 Pinia 实例。组件外的代码可显式传入该请求的 Pinia，例如在应用工厂中注册守卫。[组件外使用 store](https://pinia.vuejs.org/core-concepts/outside-component-usage.html)

    ```js
    // pinia 和 router 均由当前请求的应用工厂创建
    router.beforeEach(to => {
      const session = useSessionStore(pinia)
      if (to.path !== '/login' && to.meta.requiresAuth && !session.isLoggedIn) return '/login'
    })
    ```

    >选项式 store 的字段都先在 `state()` 声明，初值可用 `null`。临时挂在 store 上的属性不参与订阅、重置和 SSR 序列化。Setup Store 要返回所有用作状态的 ref。[定义 state](https://pinia.vuejs.org/core-concepts/state.html)

    1. state

        1. 重置state为初始值

            1. 选项式API：store的`$reset()`方法将state重置为初始值

                ```js
                const store = useSessionStore()
                store.$reset()
                ```
            2. Setup Stores：需要创建自己的`$reset()`方法（未默认提供）

                ```js
                // stores/counter.js
                import { defineStore } from 'pinia'
                import { computed, ref } from 'vue'

                export const useCounterStore = defineStore('counter', () => {
                  const count = ref(0)
                  const doubleCount = computed(() => count.value * 2)
                  function increment() { count.value++ }
                  function $reset() { count.value = 0 }
                  return { count, doubleCount, increment, $reset }
                })
                ```

            - 默认的 `$reset()` 不会重置**插件**添加的 state。下面的插件适用于选项式 store 或已经实现了 `$reset()` 的 Setup Store，在原有重置逻辑之后清空 `hasError`。

                ```js
                import { toRef, ref } from 'vue'

                pinia.use(({ store }) => {
                  // 为了正确地处理 SSR，我们需要确保我们没有重写任何一个现有的值
                  if (!store.$state.hasOwnProperty('hasError')) {
                    const hasError = ref(false)
                    store.$state.hasError = hasError
                  }
                  store.hasError = toRef(store.$state, 'hasError')

                  // 确认将上下文 (`this`) 设置为 store
                  const originalReset = store.$reset.bind(store)

                  // 覆写其 $reset 函数
                  return {
                    $reset() {
                      originalReset()
                      store.hasError = false
                    },
                  }
                })
                ```
        2. 直接改变state

            `store.$patch(部分状态)` 合并对象，`store.$patch(state => { … })` 把多步修改合并成一次补丁。回调须同步执行，异步请求先在 action 里完成，再把结果写入 state。

            ```js
            // 仅更新列出的字段。此例假定这些字段均已在 state() 中声明。
            store.$patch({
              count: store.count + 1,
              age: 120,
              name: 'DIO',
            })

            store.$patch((state) => {
              state.items.push({ name: 'shoes', quantity: 1 })
              state.hasChanged = true
            })
            ```

            - 改变state的方式：

                1. 直接修改`store.count++`
                2. 对`storeToRefs`解构后通过`.value`修改响应式变量`count.value++`
                3. action暴露的方法
                4. `$patch(对象或方法)`
                5. `store.$state = 对象` 会通过 `$patch` 将值写入现有 state，保留原有响应式对象的身份。
                6. 直接修改`mapWritableState`的注入属性，`computed: {...mapWritableState(useCounterStore, ['count'])}`后`this.count++`
                - `$reset`重置为初始值
        3. 订阅state

            `const unsubscribe = store.$subscribe((mutation, state) => { … }, options)`。第二个参数可传 `flush`、`detached` 等选项。调用 `unsubscribe()` 可以主动退订。

            - `setup()` 里订阅的状态随组件卸载自动退订。想保留，第二个参数传 `{ detached: true }`。

            - `$subscribe((mutation, state) => …)` 里的 state 是新状态。`mutation.type` 区分直接赋值、对象补丁、函数补丁。Pinia 3 选项式 store 内置的 `$reset()` 用函数补丁重置，收到 `'patch function'`。Setup Store 则看自己怎么写 `$reset()`。[订阅状态](https://pinia.vuejs.org/core-concepts/state.html#subscribing-to-the-state) · [Pinia 3 实现](https://github.com/vuejs/pinia/blob/v3/packages/pinia/src/store.ts)
    2. getter

        1. 选项式 store 的 getter 第一个参数是 state。Setup Store 则直接用 `computed()` 定义 getter。
        2. 用 `this` 读取当前 store 的其他 getter 时，用普通方法，箭头函数无法绑定到 store。
        3. 依赖其他 store 时，在 getter 里调用它的 `useXxxStore()`，再读取它的 state 或 getter。

        ```js
        import { defineStore } from 'pinia'
        import { useOtherStore } from './other-store'

        export const useXXStore = defineStore('XX', {
          state: () => ({ localData: 0 }),
          getters: {
            otherGetter(state) {
              const otherStore = useOtherStore()
              return state.localData + otherStore.data
            },
            doubleCount: state => state.localData * 2,
            doublePlusOne() { // 普通方法里的 this 指向当前 store
              return this.doubleCount + 1
            },
          },
        })
        ```
    3. action

        1. 选项式 store 的 action 用普通方法，`this` 指向当前 store。Setup Store 用闭包访问自己的 ref，返回的函数会成为 action。
        2. 需要另一个 store 时，在 action 内调用 `useOtherStore()`。SSR 中放在首次 `await` 前，避免取到其他请求的实例。
        3. 可以异步（`async-await`）
        4. 订阅action

            ```js
            // 传递给它的回调函数会在 action 本身执行之前执行
            const unsubscribe = oneStore.$onAction(
              ({
                name, // action 名称
                store, // store 实例，等于`oneStore`
                args, // 传递给 action 的参数数组
                after, // 在 action 返回或解决后的钩子
                onError, // action 抛出或拒绝的钩子
              }) => {
                // 为这个特定的 action 调用提供一个共享变量
                const startTime = Date.now()
                // 在本次 action 开始前记录名称和参数。
                console.log(`Start "${name}" with params [${args.join(', ')}].`)

                // 这将在 action 成功并完全运行后触发。
                // 它等待着任何返回的 promise
                after((result) => {
                  console.log(
                    `Finished "${name}" after ${
                      Date.now() - startTime
                    }ms.\nResult: ${result}.`
                  )
                })

                // 如果 action 抛出或返回一个拒绝的 promise，这将触发
                onError((error) => {
                  console.warn(
                    `Failed "${name}" after ${Date.now() - startTime}ms.\nError: ${error}.`
                  )
                })
              } /* ,true ：此订阅器即便在组件卸载之后仍会被保留 */
            )

            // 手动删除监听器
            // 等到无需监听时再调用 unsubscribe()
            ```

            - `setup()` 里订阅的 action 也随组件卸载自动退订。想保留，第二个参数传 `true`。
3. `pinia实例.use(插件)`

    >先注册 `pinia.use(plugin)`，再在应用安装 Pinia 后创建 store。每创建一个新的 store 实例，插件都会收到一次该实例的上下文。多次获取同一实例会复用它。[Pinia 插件](https://pinia.vuejs.org/core-concepts/plugins.html)

    ```js
    // 插件：一个 接受上下文参数、可返回扩展对象 的方法
    export function myPiniaPlugin({
      pinia, // 用 `createPinia()` 创建的 pinia （每个插件共用）
      app, // 用 `createApp()` 创建的当前应用(仅 Vue 3)（每个插件共用）
      store, // 该插件想扩展的具体的每一个 store实例
      options, // 定义传给 `defineStore()` 的 store 的可选对象（选项式API的第二个参数对象 或 Setup Stores的第三个参数）
    }) {
      // 做一些副作用的事情，e.g. 本地存储
      // 可以直接写入 store（不推荐，推荐在return的对象中添加属性） 、 app

      store.属性1 = '值' // 不在return的话，不会自动加入customProperties，需要以下代码手动加入 // 若是新属性，则赋值修改，无法触发订阅
      if (import.meta.env.DEV) { // Vite 项目
          store._customProperties.add('属性1')
      }

      // 返回对象，其属性会添加到所有store
      return { 属性2: '值' } // 会被加入到customProperties（若是新属性，则赋值修改，无法触发订阅）
    }
    ```

    1. 在插件中，state变更或添加（包括调用`store.$patch()`）都是发生在 store 被激活之前，因此不会触发任何订阅函数

        >Store 创建 → 插件执行（若此时修改state，则不触发该Store的订阅）→ Store 激活（建立订阅机制）→ 后续状态变更开始触发该Store的订阅
    2. 若想给 store 添加新的 state 属性或者在服务端渲染的激活过程中使用的属性，则必须同时在两个地方添加它：

        >按下面的方式两个地方添加完毕后，新增的属性就跟初始化在state效果一样了，也支持修改后触发Store订阅。

        1. 添加到 store 上，然后才可以用 store.myState 访问它；
        2. 添加到 store.$state 上，然后你才可以在 devtools 中使用它，并且在 SSR 时被正确序列化(serialized)。

        ```js
        import { toRef, ref } from 'vue'

        pinia.use(({ store }) => {
          // 为了正确地处理 SSR，我们需要确保我们没有重写任何一个现有的值
          if (!store.$state.hasOwnProperty('hasError')) {
            const hasError = ref(false)
            // 在 `$state` 上设置变量，允许它在 SSR 期间被序列化。
            store.$state.hasError = hasError
          }
          // 我们需要将 ref 从 state 转移到 store
          // 这样的话,两种方式：store.hasError 和 store.$state.hasError 都可以访问并且共享的是同一个变量
          store.hasError = toRef(store.$state, 'hasError')

          // 在这种情况下，最好不要return `hasError`
          // 因为它将被显示在 devtools 的 `state` 部分
          // 如果我们返回它，devtools 将显示2次。
        })
        ```
    3. 添加路由器、第三方类实例等无需响应式代理的对象时，可先用 `markRaw()` 保留对象身份。字符串、数字等原始值无需包装。

        ```js
        import { markRaw } from 'vue'
        // 根据你的路由器的位置来调整
        import { router } from './router'

        pinia.use(({ store }) => {
          store.router = markRaw(router)
        })
        ```
    4. 可以在插件中使用 `store.$subscribe` 和 `store.$onAction`

- store 用 `reactive` 包装，读取时自动解包 `ref()`、`computed()` 等。解构 state 和 getter 用 `storeToRefs`，按 ref 读取。action 直接解构。

    ```vue
    // 组件已自动解包
    <script setup>
    import { useXXStore } from '@/stores/xx'
    const xxStore = useXXStore()

    // 自动解包
    console.log(xxStore.hello, xxStore.localData)
    </script>
    ```

    ```js
    // 插件已自动解包
    const sharedRef = ref('shared')
    pinia.use(({ store }) => {
      // 每个 store 都有单独的 `hello` 属性
      store.hello = ref('secret')
      // 自动解包
      store.hello // 'secret'

      // 所有的 store 都在共享 `shared` 属性的值
      store.shared = sharedRef
      store.shared // 'shared'
    })
    ```

4. 用 `storeToRefs` 解构 state 和 getter

    直接解构数值会拿到当时的值。`storeToRefs(store)` 把 state、getter 和插件提供的响应式属性转为 ref，跳过 action 和非响应式属性。action 可直接从 store 解构。

    ```vue
    <script setup>
    import { storeToRefs } from 'pinia'
    import { useCounterStore } from '../stores/counter'
    const store = useCounterStore()
    // 下面的代码同样会提取那些来自插件的属性的响应式引用
    // 但是会跳过所有的 action 或者非响应式（非 ref 或者 非 reactive）的属性
    const { count, doubleCount } = storeToRefs(store)
    // 名为 increment 的 action 可以被解构
    const { increment } = store
    increment()
    console.log(count.value, doubleCount.value) // 初值为 0 时，输出 1、2
    </script>
    ```
5. 作用于：选项式API

    1. `mapState`

        不区分state、getter。

        ```js
        import { mapState } from 'pinia'
        import { useCounterStore } from '../stores/counter'

        export default {
          computed: {
            // 可以访问组件中的 this.count
            // 与从 store.count 中读取的数据相同
            ...mapState(useCounterStore, ['count']),
            // 与上述相同，但将其注册为 this.myOwnName
            ...mapState(useCounterStore, {
              myOwnName: 'count',
              // 你也可以写一个函数来获得对 store 的访问权
              double: store => store.count * 2,
              // 它可以访问 `this`，但它没有标注类型...
              magicValue(store) {
                return store.doubleCount + this.count + this.double
              },
            }),
          },
        }
        ```
    1. `mapWritableState`

        返回能写回 store 的计算属性，适合在选项式组件里给 `v-model` 使用。映射时提供字段名，不能像 `mapState()` 那样传入自定义计算函数。

        ```js
        import { mapWritableState } from 'pinia'
        import { useCounterStore } from '../stores/counter'

        export default {
          computed: {
            // 可以访问组件中的 this.count，并允许设置它。
            // this.count++
            // 与从 store.count 中读取的数据相同
            ...mapWritableState(useCounterStore, ['count']),
            // 与上述相同，但将其注册为 this.myOwnName
            ...mapWritableState(useCounterStore, {
              myOwnName: 'count', // 不能传递函数
            }),
          },
        }
        ```
    1. `mapActions`

        ```js
        import { mapActions } from 'pinia'
        import { useCounterStore } from '../stores/counter'

        export default {
          methods: {
            // 访问组件内的 this.increment()
            // 与从 store.increment() 调用相同
            ...mapActions(useCounterStore, ['increment']),
            // 与上述相同，但将其注册为this.myOwnName()
            ...mapActions(useCounterStore, { myOwnName: 'increment' }),
          },
        }
        ```
    1. `mapStores`
    1. ~~`mapGetters`~~

- TypeScript 可推断 state 和多数 getter、action 的类型。选项式 getter 如果通过 `this` 引用其他 getter，应显式标注返回类型。
- 支持SSR

<a name="vuex"></a>

<details>
<summary><h4><a href="https://github.com/vuejs/vuex">vuex</a></h4></summary>

>store的概念：vuex提供的容器，state的集合。

Vuex 把多个组件共享的状态集中放进一个 store（唯一数据源），按约定修改。store 是**响应式的**，直接展示状态或通过 `computed` 依赖它的组件都会跟着更新。

![vuex流程图](./images/vuex-1.png)

1. `state`

    Vuex 约定通过 mutation 同步修改 state。开启严格模式后，在 mutation 外直接改动 state 会触发错误。

    1. 通过store的`state.state名`（或`state.module名.state名`）获取。
    2. 响应规则（和[Vue的响应式系统](#响应式系统)一致）

        >约定：原对象、原数组、原属性均为已存在的、响应式的数据。

        - 最好提前初始化所需的state（初始化的任何位置都被`Object.defineProperty`处理过，能够响应式更新）。

        1. 原数组的某些mutator方法：`push`、`pop`、`unshift`、`shift`、`reverse`、`sort`、`splice`
        2. 原属性赋值给任意类型的新值（`=`）
        3. 原对象/原数组添加**新**属性或修改原属性：

            1. `Vue.set(state或state.原对象/原数组, 键/索引, 新值)`
            2. `state.原对象 = Object.assign({}, state.原对象, { 键: 新值 })`
            3. `state.原对象 = { ...state.原对象, 键: 新值 }`
            4. `state.原数组 = 经过处理的新数组`
        4. 原对象/原数组删除原属性：Vue.delete(state或state.原对象/原数组, 索引/键)

    - <details>

        <summary><code>mapState</code></summary>

        返回对象，用于组件`computed`属性的简写（`data1 () { return this.$store.state.state1 }`）。

        ```js
        // 组件中
        import { mapState } from 'vuex'

        new Vue({
          computed: {
            ...mapState({
              // 不需要使用组件属性
              data1: 'state1',  // 等价于：data1: state => state.state1,

              // 需要使用组件属性
              data2 (state) {
                return state.state2 + this.组件属性
              }
            }),
            // 或
            ...mapState([ // computed使用与state属性相同名字可用数组
              'state1',
              'state2'
            ])
          },
        })
        ```
        </details>
2. `getters`

    由state或其他getter派生的值。

    1. `store.getters['getter名']` 读取全局 getter，按命名空间注册的 getter 用 `store.getters['命名空间/getter名']` 读取。
    2. getter 读取 state 或其他 getter，返回派生值。保持 getter 无副作用，把状态修改写进 mutation。
    3. 按属性访问 getter 时，结果像 `computed` 一样按依赖缓存。若 getter 返回一个函数，缓存的是函数本身。每次传参调用这个函数时仍要重新执行内部逻辑。

    - <details>

        <summary><code>mapGetters</code></summary>

        返回对象，用于组件`computed`属性的简写（`data1 () { return this.$store.getters['getters1'] }`）。

        ```js
        // 组件中
        import { mapGetters } from 'vuex'

        new Vue({
          computed: {
            ...mapGetters({
              data1: 'getters1',
              data2: 'getters2',
            }),
            // 或
            ...mapGetters([ // computed使用与getters属性相同名字可用数组
              'getters1',
              'getters2'
            ])
          }
        })
        ```
        </details>
3. `mutations`

    改变state的唯一方式。

    1. 用 `store.commit('mutation方法名'[, 参数])` 或 `store.commit({ type: 'mutation方法名'[, 参数的项: 值] })` 触发。带命名空间时，方法名写 `module名/mutation方法名`。
    2. 必须是同步函数。

        >返回的内容无效，使用时不会有返回值。
    3. 改变state使其保持与视图的响应——和[Vue的响应式系统](#响应式系统)一致。

    - <details>

        <summary><code>mapMutations</code></summary>

        返回对象，用于组件`methods`方法的简写（`method1 (data) { this.$store.commit('mutate1', data) }`）。

        ```js
        // 组件中
        import { mapMutations } from 'vuex'

        new Vue({
          methods: {
            ...mapMutations({ // 方法都可传参数。e.g. this.method1(参数)
              method1: 'mutate1',
              method2: 'mutate2',
            }),
            // 或
            ...mapMutations([ // methods使用与mutations方法相同名字可用数组
              'mutate1',
              'mutate2'
            ])
          }
        })
        ```
        </details>
4. `actions`

    action 可以发请求、分发其他 action。要修改 state 时，提交对应的 mutation。

    1. 用 `store.dispatch('action方法名'[, 参数])` 或 `store.dispatch({ type: 'action方法名'[, 参数的项: 值] })` 触发。带命名空间时，方法名写 `module名/action方法名`。
    2. 可以进行异步操作。

        >action 可以返回值或 Promise。想在调用方 `await store.dispatch(...)` 等到请求结束，action 里要 `return` 该 Promise，或在 `async` 方法内 `await` 它。
    3. 第一个参数对象包含：`state`、`getters`、`commit`、`dispatch`（，模块模式还有：`rootState`、`rootGetters`）。

    - <details>

        <summary><code>mapActions</code></summary>

        返回对象，用于组件`methods`方法的简写（`method1 (data) { this.$store.dispatch('act1', data) }`）。

        ```js
        // 组件中
        import { mapActions } from 'vuex'

        new Vue({
          methods: {
            ...mapActions({ // 方法都可传参数。e.g. this.method1(参数)
              method1: 'act1',
              method2: 'act2',
            }),
            // 或
            ...mapActions([ // methods使用与actions方法相同名字可用数组
              'act1',
              'act2'
            ])
          }
        })
        ```
        </details>

><details>
><summary>非模块模式使用vuex</summary>
>
>```js
>import Vue from 'vue'
>import Vuex from 'vuex'
>
>Vue.use(Vuex) // 注入
>
>export default new Vuex.Store({ // 导出Vuex实例
>  state: { // 暴露的state数据
>    state1: 0,
>    state2: 0
>  },
>
>  getters: { // 暴露的state计算数据
>    getters1: (state, getters) => { // 第一个参数是state对象，第二个参数是getters对象（只读）
>      return state.state1
>    },
>    getters2: (state, getters) => {
>      return state.state2 + getters['getters1']
>    },
>    getters3: (state, getters) => { // 缓存返回的函数，每次调用函数时重新计算
>      return () => state.state1 * 2
>    }
>  },
>
>  mutations: {  // 暴露的改变state的方法
>    mutate1 (state, 参数) { // 第一个参数是state对象，第二个参数是commit调用方法的第二个参数
>      // 仅同步操作
>      state.state1++
>    }
>  },
>
>  actions: {  // 暴露的触发mutations的方法（可异步操作，也可返回Promise实例，也可使用async-await，还可触发其他actions）
>    act1 (context, 参数) {  // context 提供当前模块的 state、getters、commit、dispatch 等
>      return new Promise((resolve, reject) => {
>        setTimeout(() => {
>          context.commit('mutate1', 参数)
>          resolve()
>        }, 0)
>      })
>    },
>    async act2 (context) {
>      await context.dispatch('act1', 123)  // 等待 act1 完成
>
>      console.log('act1完成后才往下继续执行')
>    }
>  }
>})
>
>
>// new Vue({ store: 上面导出的内容 })的实例中通过this.$store访问Vuex实例
>this.$store.state.state1            // 输出state
>this.$store.getters['getters1']     // 输出getters
>this.$store.getters['getters3']()   // 输出getters方法的值
>this.$store.commit('mutate1', 参数)  // 触发mutations
>this.$store.dispatch('act1', 参数)   // 触发actions
>```
></details>

5. 模块方式

    1. 模块内部

        >模块可通过 `rootState` 和 `rootGetters` 读取全局数据，需要更新时提交对应的 mutation。

        1. getters的第三个参数`rootState`是根state、第四个参数`rootGetters`是根getters。
        2. actions的第一个参数`context`的：`rootState`属性是根state、`rootGetters`属性是根getters。

        >使用其他模块的信息：`rootState.模块名.state属性`、`rootGetters['命名空间/getter名']`。

        3. **（组件使用）** state需要增加路径：store的`state.模块路径.state名`获取。
        4. 命名空间`namespaced`（主要针对getters、mutations、actions）

            >不使用`mapState`的直接使用states时，无论`namespaced`是`false/true`，都是相同的引用方式：`vm.$store.state.module名.state名`。

            1. `false`（默认）

                该层模块名不加入命名空间。若祖先也没有命名空间，组件按全局名称读取 getter、提交 mutation、分发 action。同名 mutation 或 action 可能触发多个处理器，同名 getter 会冲突。

                >读取该模块的 state，可用 `...mapState({ 名字: state => state.module名.state名 })`。
            2. `true`

                该层模块名加入命名空间。e.g. 父模块 `account` 开启，子模块 `profile` 未开启，state 路径仍是 `store.state.account.profile`，子模块 action 用 `store.dispatch('account/save')`。若两层都开启，则改用 `store.dispatch('account/profile/save')`。命名空间可传给 `mapState` 等辅助函数或 `createNamespacedHelpers`。

                - actions的定义内部

                    1. `commit` 和 `dispatch` 默认使用当前命名空间。
                    2. 添加`{ root: true }`至第三参数，表示针对根vuex：

                        1. `commit('mutation方法名 或 模块名/mutation方法名', 参数, { root: true })`
                        2. `dispatch('action方法名 或 模块名/action方法名', 参数, { root: true })`
    2. `store.registerModule(path, module)` 动态注册模块。嵌套路径用数组，例如 `['account', 'profile']`。`store.unregisterModule(path)` 只能卸载动态注册的模块。

- 若在`new`Vue实例时，把（已经`Vue.use(Vuex)`的）Vuex.Store实例通过`store`属性注入，则子组件内就能通过`vm.$store`访问此Vuex实例。

</details>

### [create-vue](https://github.com/vuejs/create-vue)（替代~~vue-cli~~）

新建 Vue 3 项目可运行 `npm create vue@latest`，按提示选择 TypeScript、Router、Pinia 等功能，再进入生成的目录运行 `npm install` 和 `npm run dev`。`npm run build` 生成生产构建。Vite 项目通过 `import.meta.env.VITE_API_URL` 读取显式对客户端公开的自定义变量，变量值会进入前端构建产物。[Vue 快速上手](https://cn.vuejs.org/guide/quick-start) · [Vite 环境变量](https://vite.dev/guide/env-and-mode)

<a name="vue-cli"></a>

<details>
<summary><h4><a href="https://github.com/vuejs/vue-cli">vue-cli</a></h4></summary>

快速构建Vue应用的脚手架，可以使用Vue官方或第三方模板来进行Vue应用的配置，主要包括webpack等工具的配置。Vue CLI 已进入维护模式；新项目优先使用 `create-vue` + Vite。

1. `public/` 中的普通静态文件按原样复制到输出目录。以 `public/images/foo.png` 为例：

    >1. 部署在站点根目录时，可用 `/images/foo.png`。部署在子目录时，`public/index.html` 中可写 `<img src="<%= BASE_URL %>images/foo.png">`，JS 中可用 `process.env.BASE_URL + 'images/foo.png'`。
    >2. 放到 `src/assets/` 的图片可用 `import` 引入，由 webpack 解析依赖、处理文件名和路径。
2. [环境变量](https://cli.vuejs.org/zh/guide/mode-and-env.html)

    1. 构建时：根据命令额外加载环境变量文件

        >已有进程环境变量的优先级高于 `.env` 文件。不带 `VUE_APP_` 前缀的自定义变量默认仅供构建配置读取。

        1. 各模式都加载 `.env`、`.env.local`（文件存在时）。
        2. 再看模式对应的 `.env.[mode]`、`.env.[mode].local`，同名变量以模式专用文件为准。
        3. `vue-cli-service serve` 默认用 `development`，`vue-cli-service build` 默认用 `production`，可用 `--mode` 指定其他模式。
    2. 客户端代码中可读取以 `VUE_APP_` 开头的变量。值在构建时写入前端产物，不能用来保存密钥。

        >除了`VUE_APP_`开头的环境变量之外，还有`NODE_ENV`和`BASE_URL`会自动添加到客户端页面。

        1. 在.js访问：`process.env.VUE_APP_API_URL`、`process.env.NODE_ENV`、`process.env.BASE_URL`
        2. 在 `public/index.html` 模板中访问：`<%= BASE_URL %>` 等模板变量。
</details>

### [nuxt](https://github.com/nuxt/nuxt)

Nuxt 2 用 Vue 2，Nuxt 3 / 4 用 Vue 3。后两版在 `<script setup>` 里用 `const { data } = await useFetch('/api/items')` 取首屏数据。SSR 时结果随页面传到客户端，激活时可复用。请求地址随路由参数变化时，可写 `useFetch(() => '/api/items/' + route.params.id)`，其中 `route` 来自 `useRoute()`。点击提交表单时可用 `$fetch`。[Nuxt 数据获取](https://nuxt.com/docs/4.x/getting-started/data-fetching)

<details>
<summary>Nuxt 2（Vue 2）项目的目录、配置、生命周期与部署</summary>

>Nuxt 2 按 `pages/` 中的页面文件生成路由。下列 `asyncData`、`<nuxt/>`、`store/` 等约定适用于 Nuxt 2。

1. 目录结构

    >大部分新增的方法都可以用`async-await`。

    1. `pages`：页面目录

        Vue单文件组件。目录中的`.vue`文件自动生成对应的路由配置和页面。

        <details>
        <summary>页面组件可用的选项及其作用范围</summary>

        1. `asyncData`（拥有上下文）

            首次 SSR 在服务端执行，之后通过 `<nuxt-link>` 切换页面时在客户端执行。Nuxt 会等 `asyncData` 完成再显示目标页面。

            >此时还不能通过 `this` 访问页面实例。可从参数中取 `params`、`query`、`store` 等，返回的对象会与页面的 `data()` 合并。渲染后可像其他 `data` 一样修改这些数据。
        2. `fetch`（Nuxt 2.12 起有新旧两种签名）

            老版页面钩子 `fetch(context)` 在创建实例前执行，通过 context 操作 store。2.12+ 页面和子组件都能写无参 `async fetch()`，用 `this` 更新已声明的 data。SSR 默认等它完成，客户端切页时用 `$fetchState.pending`、`$fetchState.error` 显示状态。[Nuxt 2 数据获取](https://nuxt.com/docs/2.x/getting-started/data-fetching)

            ><details>
            ><summary>旧式页面钩子里重定向或展示错误</summary>
            >
            >```js
            >// 某页面
            >export default {
            >  async fetch({ params, store, error }) {
            >    await store.dispatch('items/load', params.id)
            >    if (!store.state.items.current) {
            >      return error({ statusCode: 404, message: '找不到该条目' })
            >    }
            >  }
            >}
            >// 若业务要求更改地址，可在上面的钩子中从 context 取 redirect，
            >// 然后 return redirect(302, '/items')。
            >```
            ></details>

        >SSR 首次在服务端取数，`<nuxt-link/>` 切页后可在客户端再跑数据钩子。页面显示前必须拿到的数据用 `asyncData`，组件局部加载用新版 `fetch()`，操作 DOM 放 `mounted`。

        3. `head`（`this`指向本组件vue实例）

            >在非页面组件也完全有效，如：`components`（组件目录）、`layouts`（布局目录）。

            设置页面标题、描述等。若 `nuxt.config.js` 已有 `meta` 描述，页面中用相同的 `hid` 覆盖它，避免生成两条描述。
        4. `layout`（拥有上下文）

            引用 `layouts/` 目录中的布局文件。
        5. `middleware`

            引用`middleware`目录的中间件JS文件。
        6. `scrollToTop`

            控制导航到该页时是否滚动到顶部。Nuxt 2 默认在顶层页面间切换时回到顶部，嵌套子路由可显式设为 `true`。
        7. `transition`

            Vue的`<transition/>`组件配置。
        8. `validate`（拥有上下文）

            用于校验动态路由参数的有效性。`return false`则自动加载显示错误页面（加载layouts的error.vue，浏览器路由不会变化）。
        9. `watchQuery`

            默认只改查询串不会重新执行 `asyncData`。例如 `watchQuery: ['page']` 可在分页参数变化时重新取数。Nuxt 2.12+ 的无参数 `fetch()` 可在页面中使用 `watch: { '$route.query.page': '$fetch' }` 响应同一变化。[watchQuery](https://nuxt.com/docs/2.x/api/components/watchquery)
        10. `loading`
        </details>
    2. `assets`：待编译资源目录

        在组件中引用的图片、字体、样式等由 webpack 按配置处理。使用 SCSS 等预处理器还要安装相应依赖。

        - 引用方式：组件中HTML、ES6引用`~/assets/`

        >对于不需要编译的静态资源可以放在`static`目录。
    3. `static`：静态资源目录

        不需要webpack编译的静态资源。该目录下的文件会映射至项目根路径。

        - 引用方式：组件中HTML引用`/`

        >需随站点自行托管且不经打包的资源，可放到 `static/`。
    4. `components`：组件目录

        Vue单文件组件。提供给项目中所有组件使用。

        - 引用方式：组件中ES6引用`~/components/`
    5. `plugins`：Vue插件目录

        在 Vue 根实例创建前运行。SSR 时，服务端每次创建应用都会执行相应的插件函数，客户端初始化时也会执行。之后在同一应用内切换路由，不会重新运行插件。

        - 除了Vue原本就有的<code>Vue.use(<a href="#插件plugin">插件</a>)</code>，还可用nuxt特有的`export default 方法`（操作context、inject）

            ><details>
            ><summary>e.g.</summary>
            >
            >```js
            >// plugins/stat-plugin.js
            >export default (context, inject) => {
            >  // 组件中用 this.$stat()，asyncData 中用 context.$stat()
            >  inject('stat', () => {})
            >}
            >```
            ></details>
        - 引用方式：`nuxt.config.js`中加入`plugins`属性

            <details>
            <summary><code>nuxt.config.js</code>文件引用<code>plugins</code>目录下插件的方式</summary>

            ```js
            // nuxt.config.js
            export default {
              plugins: [
                '~/plugins/stat-plugin.js',                    // 服务端和客户端都运行
                { src: '~/plugins/map.js', mode: 'client' }   // 只在客户端运行，旧写法为 ssr: false
              ]
            }
            ```
            </details>
    6. `store`：状态目录

        >`store/` 中存在有效的 store 文件时，Nuxt 2 会启用 Vuex 并把 store 注入根实例。[Nuxt 2 Store](https://nuxt.com/docs/2.x/directory-structure/store)

        1. 创建

            1. 旧项目的经典模式（已弃用）：

                `store/index.js` 导出工厂函数，每次调用都创建新的 `Vuex.Store` 实例。

                <details>
                <summary>e.g.</summary>

                ```js
                // store/index.js
                import Vuex from 'vuex';

                export default () => {
                  return new Vuex.Store({
                    state: {
                      state1: 0
                    },

                    getters: {
                      state2(state, getters) {
                        return state.state1;
                      },
                      state3(state, getters) {
                        return state.state1 * getters['state2'];
                      },
                    },

                    mutations: {
                      mutate1(state, data) {
                        state.state1 += data;
                      }
                    },

                    actions: {
                      act1(context, data) {
                        context.commit('mutate1', data);
                      }
                    }
                  });
                };
                ```
                </details>
            2. 模块方式：

                `store/index.js` 为根模块，`store/module1.js` 等文件默认按文件名建立带命名空间的模块。按需导出 `state`、`getters`、`mutations`、`actions`。把 `state` 写成返回新对象的函数，避免不同 SSR 请求共用同一份状态。

                <details>
                <summary>e.g.</summary>

                ```js
                // store/index.js
                export const state = () => ({
                  num: 0
                });

                export const getters = {
                  num2(state, getters) {
                    return state.num;
                  },
                  num3(state, getters) {
                    return state.num * getters['num2'];
                  }
                };

                export const mutations = {
                  mutateNum(state, data) {
                    state.num += data;
                  }
                };

                export const actions = {
                  actNum(context, data) {
                    context.commit('mutateNum', data);
                  }
                };


                ```

                ```js
                // store/module1.js
                export const state = () => ({
                  state1: 0
                });

                export const getters = {
                  state1(state, getters, rootState, rootGetters) {
                    return state.state1 + rootState.num + rootGetters['num2'];
                  }
                };

                export const mutations = {
                  mutateState1(state, data) {
                    state.state1 += data;
                  }
                };

                export const actions = {
                  actState1(context, data) {
                    context.commit('mutateState1', data + context.rootState.num + context.rootGetters['num2']);
                  }
                };
                ```
                </details>
        2. 使用

            <details>
            <summary>组件里用 <code>vm.$store</code>。Nuxt 自动引入 <code>store/</code> 下的 JS，<code>index.js</code> 作根，其余文件作模块。</summary>

            ```vue
            <!--
            .vue组件中使用实例的$store：

            1. 根vuex
              this.$store.state.状态数据、
              this.$store.getters['状态计算数据']、
              this.$store.commit('mutation名', 第二个参数)、
              this.$store.dispatch('action名', 第二个参数)

            2. 模块vuex
              this.$store.state.模块名.状态数据、
              this.$store.getters['模块名/状态计算数据']、
              this.$store.commit('模块名/mutation名', 第二个参数)、
              this.$store.dispatch('模块名/action名', 第二个参数)
            -->
            <template>
              <div>
                <button @click="func1">{{ $store.state.num }}</button>
                <button @click="func2">{{ $store.getters['num2'] }}</button>

                <button @click="func3">{{ $store.state.module1.state1 }}</button>
                <button @click="func4">{{ $store.getters['module1/state1'] }}</button>
              </div>
            </template>

            <script>
              export default {
                methods: {
                  func1() {
                    this.$store.commit('mutateNum', 1);
                  },
                  func2() {
                    this.$store.dispatch('actNum', 1);
                  },
                  func3() {
                    this.$store.commit('module1/mutateState1', 1);
                  },
                  func4() {
                    this.$store.dispatch('module1/actState1', 1);
                  }
                }
              };
            </script>
            ```
            </details>
    7. `layouts`：布局目录

        默认布局为 `layouts/default.vue`，还可新增自定义布局。布局中的 `<nuxt/>` 指定页面显示位置。`layouts/error.vue` 是错误页面，不需要再放 `<nuxt/>`。

        >1. 可添加供所有页面使用的**通用组件**（另外：**静态**的自定义通用内容添加在根目录的`app.html`）。
        >
        >    页面默认使用 `layouts/default.vue`，指定 `layout: 'blog'` 时则使用 `layouts/blog.vue`。
        >2. `layouts/error.vue` 接收 `error` prop，用来定制错误视图。它本身不注册 `/error` 路由。

        - 引用方式：`pages`组件中加入`layout`属性

            <details>
            <summary><code>pages</code>目录下组件引用<code>layouts</code>目录下布局的方式</summary>

            ```vue
            <!-- layouts/布局文件名.vue -->
            <template>
              <div>
                ...
                <通用组件/>
                <nuxt/>
                ...
              </div>
            </template>
            ...
            ```

            ```js
            // pages/页面名.vue
            export default {
              layout: '布局文件名',
            }
            ```
            </details>
    8. `middleware`：中间件目录

        JS文件（拥有上下文）。在导航完成前执行中间件，可读取由插件注入的依赖。执行顺序：`nuxt.config.js` -> `layouts` -> `pages`。

        >可根据登录状态决定是否重定向。页面跳转只控制显示，接口仍需在服务端校验权限。

        - 引用方式：`nuxt.config.js`文件或`layouts`组件或`pages`组件中加入`middleware`属性

            <details>
            <summary><code>nuxt.config.js</code>文件或<code>layouts</code>或<code>pages</code>目录下组件引用<code>middleware</code>目录下中间件的方式</summary>

            ```js
            // middleware/auth.js，假设 store.state.user 保存当前用户
            export default function ({ store, route, redirect }) {
              if (!store.state.user && route.path !== '/login') {
                return redirect('/login')
              }
            }
            ```

            ```js
            // 按作用范围选一种注册方式。以下为全局注册（nuxt.config.js）
            export default {
              router: { middleware: ['auth'] }
            }
            ```

            ```js
            // 只用于某个布局或某个页面，写在相应 .vue 文件的 <script> 中
            export default {
              middleware: ['auth']
            }
            ```
            </details>
    9. 根目录中创建自定义文件夹，放置JS模块，提供给其他文件引用（如：`api`存放接口请求、`utils`存放通用方法）
    10. `.nuxt`：nuxt构建过程资源目录（不要修改、加入.gitignore）

        >`nuxt.config.js`的`buildDir`可修改。

    ><details>
    ><summary>别名</summary>
    >
    >1. `srcDir`：`~`或`@`
    >2. `rootDir`：`~~`或`@@`
    >
    >- 默认的`srcDir`等于`rootDir`
    ></details>
2. <details>

    <summary><code>nuxt.config.js</code>：配置文件</summary>

    1. `alias`

        配置引用别名。

        <details>
        <summary>e.g.</summary>

        ```js
        import { resolve } from 'path'
        export default {
          alias: {
            'images': resolve(__dirname, './assets/images'),
            'style': resolve(__dirname, './assets/style'),
            'data': resolve(__dirname, './assets/other/data')
          }
        }
        ```

        在上述 Nuxt 2 的 webpack 配置中，JS 直接使用别名，模板中的静态资源和样式里的资源可加 `~` 前缀：

        ```vue
        <template>
          <img src="~images/main-bg.jpg">
        </template>

        <script>
        import data from 'data/test.json'

        // etc.
        </script>

        <style lang="scss">
        @import '~style/variables.scss';
        @import '~style/utils.scss';
        @import '~style/base.scss';

        body {
          background-image: url('~images/main-bg.jpg');
        }
        </style>
        ```

        </details>
    1. `build`

        配置webpack构建。

        1. ~~`.vendor`~~（已废弃）：

            >Nuxt 2 使用 webpack 的分包机制处理公共依赖。以下 vendor 配置是旧工程写法。

            添加进公用插件`vendor.bundle.js`，避免每个页面都打包一次插件，以减少项目bundle的体积。

            <details>
            <summary>e.g.</summary>

            ```js
            module.exports = {
              build: {
                vendor: ['已安装插件名', '~/plugins/插件文件名']
              },
            }
            ```
            </details>

            >可用构建分析工具确认公共依赖进入了哪些 chunk，再决定是否需要调整分包。
        2. `.analyze`

            使用[webpack-bundle-analyzer](https://github.com/webpack-contrib/webpack-bundle-analyzer)分析并可视化构建后的打包文件。
        3. `.extend`

            为客户端和服务端的构建配置进行手工的扩展处理。
        4. `extractCSS`

            使用[extract-css-chunks-webpack-plugin](https://github.com/faceyspacey/extract-css-chunks-webpack-plugin)将各样式内容提取到各自单独的CSS文件中。因此能够缓存样式文件。

            1. `false`（默认）

                不单独提取 CSS，首屏 SSR 可把样式内联在 HTML 中，客户端也可随组件加载插入 `<style>`。
            2. `true`

                提取成独立 CSS 文件，可在 HTML 中通过 `<link>` 引用，也可在切页时按需加载。

            >若只想在生产构建时提取样式，可写 `extractCSS: process.env.NODE_ENV === 'production'`。
    2. `buildDir`

        配置`.nuxt`（默认）目录。
    3. `cli`

        修改CLI打印出的一些效果。

        <details>
        <summary>e.g.</summary>

        ```js
        export default {
          cli: {
            badgeMessages: ['Hello World!'],
            bannerColor: 'yellow'
          }
        }
        ```
        </details>
    4. `css`

        配置全局（所有页面都引用）的样式，包括文件、模块、第三方库。

        <details>
        <summary>e.g.</summary>

        ```js
        module.exports = {
          css: [
            'bulma',                    // 直接加载一个 Node.js 模块。（在这里它是一个 Sass 文件）
            '@/assets/css/main.css',    // 项目里要用的 CSS 文件
            '@/assets/css/main.scss'    // 项目里要使用的 SCSS 文件
          ],
        }
        ```
        </details>
    5. `components`

        >来自：[nuxt/components](https://github.com/nuxt/components)。

        Nuxt 2.13+ 设置 `components: true` 后，默认扫描 `components/`，模板中使用的组件可自动引入。
    6. `dev`

        配置开发/生产模式。
    7. `dir`

        配置代码结构路径。

        <details>
        <summary>e.g.</summary>

        ```js
        export default {
          // 默认：
          dir: {
            assets: 'assets',
            app: 'app',
            layouts: 'layouts',
            middleware: 'middleware',
            pages: 'pages',
            static: 'static',
            store: 'store'
          }
        }
        ```
        </details>
    8. `env`

        配置（客户端和服务端）环境变量（由`webpack.DefinePlugin`实现）。

        - 使用方式：

            1. `process.env.定义的值`
            2. `上下文.env.定义的值`

        >构建时会替换 `process.env.变量名`，`env` 的值可能打包进前端 JS。Nuxt 2.13+ 公开配置放 `publicRuntimeConfig`，仅服务端使用的凭据放 `privateRuntimeConfig`，也别通过 props、state 或接口返回给页面。[Nuxt 2 运行时配置](https://nuxt.com/docs/2.x/api/configuration/configuration-runtime-config)
    9. `extendPlugins`

        定制plugins。
    10. `generate`

        当运行`nuxt generate`命令或在编码中调用`nuxt.generate()`时，Nuxt.js 会使用 generate 属性的配置。
    11. `globalName`
    12. `head`

        >`hid`是标签（如：`<meta>`等）的唯一的标识编号，用于覆盖父组件相同标签（vue-meta中默认是`vmid`）。

        配置HTML的公共静态内容，可在`pages`组件内重置。

        >来自：[vue-meta](https://github.com/nuxt/vue-meta)，可以设置多种内容，包括CSS文件、JS文件、style内容等，可以设置`htmlAttrs`、`headAttrs`、`bodyAttrs`。
    13. `hooks`
    14. `ignore`
    15. `loading`

        配置加载组件。
    16. `loadingIndicator`

        配置内置加载器样式。
    17. `mode`

        旧配置 `mode: 'universal'` 开启 SSR，`mode: 'spa'` 关闭 SSR。后来的 Nuxt 2 项目用 `ssr: true`（默认）或 `ssr: false`。
    18. `modern`
    19. `modules`

        配置需要添加的nuxt模块。
    20. `modulesDir`
    21. `plugins`

        配置在Vue根应用的实例化前需要运行的JS插件。
    22. `render`
    23. `rootDir`

        配置根目录。
    24. `router`

        配置覆盖默认的`vue-router`配置。

        1. `base`
        2. `mode`：

            配置路由模式（`history`或`hash`）。

            <details>
            <summary>e.g.</summary>

            ```js
            module.exports = {
              router: {
                mode: 'hash' // 默认：'history'
              },
            };
            ```
            </details>
        3. `middleware`：

            配置全局中间件。

            <details>
            <summary>e.g.</summary>

            ```js
            module.exports = {
              router: {
                middleware: ['中间件文件名']
              },
            };
            ```
            </details>
        4. `extendRoutes`

            修改按 `pages/` 生成的路由表。若已有 `/`，直接修改对应记录，再追加一条同路径的路由并不能覆盖它。

            <details>
            <summary>e.g.</summary>

            ```js
            export default {
              router: {
                extendRoutes (routes, resolve) {
                  // 路由 / 指向 pages/a.vue
                  const home = routes.find(route => route.path === '/')
                  const component = resolve(__dirname, 'pages/a.vue')
                  if (home) home.component = component
                  else routes.unshift({ path: '/', component })

                  // 未配置兜底路由时，放在最后匹配其余地址
                  routes.push({
                    name: 'custom',
                    path: '*',
                    component: resolve(__dirname, 'pages/404.vue')
                  })
                }
              }
            }
            ```
            </details>
    25. `publicRuntimeConfig`、`privateRuntimeConfig`（Nuxt 2.13+）
    26. `server`
    27. `serverMiddleware`
    28. `srcDir`

        配置源码目录。
    29. `ssr`：是否在浏览器接管前渲染页面 HTML。
    30. `target`：部署目标，`'server'` 使用 Nuxt 服务，`'static'` 生成可静态托管的文件。
    31. `telemetry`
    32. `transition`

        配置过渡效果属性的默认值。
    33. `vue.config`
    34. `watch`

        允许监听自定义文件来重新启动服务器。
    35. `watchers`
    </details>
3. <details>

    <summary>上下文（nuxt特有）</summary>

    >来自：[nuxt: 上下文对象](https://nuxtjs.org/docs/internals-glossary/context/)。

    上下文对象存在于nuxt的生命周期中（如 `plugins`、`middleware`、页面的 `asyncData`、旧式 `fetch(context)`、`validate`，以及 `nuxtServerInit` 的第二个参数），包含属性：

    1. `app`
    2. `route`
    3. `store`
    4. `params`
    5. `query`
    6. `redirect`

        重定向到另一个地址。服务端可返回 HTTP 重定向响应，客户端则通过路由跳转。

        >`redirect('/error')` 会尝试匹配 `/error` 路由。若只需在原地址显示错误视图，可调用下面的 `error`。
    7. `error`

        在当前地址显示错误视图，如 `error({ statusCode: 404, message: '页面不存在' })`。可用 `layouts/error.vue` 自定义视图。
    8. `env`
    9. `isStatic`
    10. `isDev`
    11. `isHMR`
    12. `req`：服务端收到的请求。
    13. `res`：服务端响应对象。客户端没有 `req`、`res`，静态生成时也不能依赖真实访客的请求信息。
    14. `beforeNuxtRender`
    15. `from`

    >要在多个钩子里共用同一个方法，可在 `plugins` 中用 `inject` 注入，避免覆盖上下文已有的属性。
    </details>
4. 内置组件

    1. `<nuxt/>`

        仅在`layouts`组件中标识引入的`pages`组件。
    2. `<nuxt-child/>`

        仅在嵌套路由的`pages`组件中引入`pages`组件。
    3. `<nuxt-link/>`

        与`<router-link/>`类似。

        - 区别

            1. `<nuxt-link/>`

                默认会在链接进入视口且浏览器条件允许时预取目标页面资源，可按链接设置 `no-prefetch`。
            2. `<router-link/>`

                不会预加载`<router-link/>`指向的pages脚本。
    4. `<client-only>`（旧名 `<no-ssr>`）

        设置组件内部内容不在服务器渲染中呈现。
5. 流程

    <details>
    <summary>流程图</summary>

    ![nuxt流程图](./images/nuxt-1.png)
    </details>

    1. 首次 SSR 时，Nuxt 初始化应用并运行插件。若在 Vuex 根模块定义了 `nuxtServerInit`，会先等这个 action 完成，再运行路由中间件、校验和页面 `asyncData`。静态生成时，每个待生成的路由都会执行一次 `nuxtServerInit`。
    2. Vue 2 SSR 执行 `beforeCreate`、`created`，也可等待 `serverPrefetch`。Nuxt 2.12+ 的组件 `fetch()` 可以在服务端参与取数。
    3. 客户端接管服务端 HTML 时会创建自己的组件实例并执行挂载钩子，后续路由导航可复用已有组件。
6. 路由

    依据 `pages/` 自动生成路由表。`router.extendRoutes` 修改路由表，`generate.routes` 补充静态生成时要访问的具体地址。

    1. 动态路由：`.vue`文件或文件夹增加`_`前缀

        ```text
        pages/
        --| users/
        -----| _id.vue         # <- /users/id动态值
        -----| index.vue       # <- /users/
        # 或
        --| _num/
        -----| comments.vue    # <- /num动态值/comments
        -----| index.vue       # <- /num动态值/
        ```

        ><details>
        ><summary>静态化动态路由时，区分已生成的页面和 SPA 回退</summary>
        >
        >Nuxt 2.13+ 沿页面链接找动态地址，没链接的用 `generate.routes` 列出。静态服务器优先返回已生成的 HTML，其他地址按平台配置 SPA 回退页。[Nuxt 2 generate](https://nuxt.com/docs/2.x/api/configuration/configuration-generate)
        ></details>

        - <details>

            <summary>验证动态路由的参数</summary>

            ```js
            export default {
              validate({ params }) {
                return /^\d+$/.test(params.id); // 校验为数字
              },
            }
            ```
            </details>
    2. 嵌套路由：新增与`.vue`文件（父级）同名的文件夹存放子级，在父级内添加`<nuxt-child/>`展示子级

        >总是显示父级内容，其中`<nuxt-child/>`根据路由选择子级组件。

        ```text
        pages/
        --| users/
        -----| _id.vue         # 若路由为/users/id动态值，则父级内容的<nuxt-child/>指向此组件
        -----| index.vue       # 若路由为/users/，则父级内容的<nuxt-child/>指向此组件
        --| users.vue          # 父级内容
        ```

        - 在父、子组件中可根据 `this.$route.name` 判断当前匹配的路由。以上面的目录为例：

            1. `/users/` 对应 `users/index.vue`，路由名为 `users`。
            2. `/users/42` 对应 `users/_id.vue`，路由名为 `users-id`，`this.$route.params.id` 为 `'42'`。
    3. 动态嵌套路由：动态的父级嵌套动态的子级

    - 在组件中使用`<nuxt-link/>`进行路由跳转（与vue-router的`<router-link/>`一致）

    - 增删路由记录用 `router.extendRoutes`。若只是把用户引导到另一个地址，可在中间件或页面的 `asyncData` 中调用 `redirect`。
7. 视图

    1. `layouts`组件（可添加供所有页面使用的**通用组件**）
    2. `nuxt.config.js`的`head`属性
    3. 定制HTML模板

        在根目录添加`app.html`，可添加供所有页面使用的**静态**的自定义通用内容。

        <details>

        <summary><code>app.html</code></summary>

        ```html
        <!DOCTYPE html>
        <html {{ HTML_ATTRS }}>
          <head>
            {{ HEAD }}
          </head>
          <body {{ BODY_ATTRS }}>
            {{ APP }}
            其他自定义HTML内容
          </body>
        </html>
        ```
        </details>
8. 样式

    1. 共用的基础样式可在 `nuxt.config.js` 的 `css` 数组中引入；页面专属样式放入对应页面或组件的 SFC。需要限制选择器范围时使用 `<style scoped>`。[Nuxt 2 全局样式](https://nuxt.com/docs/2.x/api/configuration/configuration-css)
    2. 页面样式加载后，没加 `scoped` 就可能影响其他页面。是否独立提取、异步加载、去重看构建配置。构建生产包后，对比直接访问和切页时 Network 里的 CSS 请求。[Nuxt 2 构建配置](https://nuxt.com/docs/2.x/api/configuration/configuration-build)
9. 使用预处理器

    Nuxt 内置 [vue-loader](https://github.com/vuejs/vue-loader)。装好对应依赖，给 `<template>`、`<script>`、`<style>` 加 `lang` 就能用预处理器。

    <details>
    <summary>e.g.</summary>

    ```vue
    <!-- pug pug-plain-loader -->
    <template lang="pug">
      h1.red Hello {{ name }}!
    </template>

    <!-- coffeescript coffee-loader -->
    <script lang="coffee">
      export default data: ->
        { name: 'World' }
    </script>

    <!-- sass-loader（Dart Sass / sass） -->
    <style lang="sass">
      .red
        color: red
    </style>
    <style lang="scss">
      .red {
        color: red
      }
    </style>
    ```
    </details>
10. 错误页面

    `layouts/error.vue` 定制错误页面，通过 `error({ statusCode: 404, message: '找不到页面' })` 可在当前地址展示错误。如需一个能单独访问的 `/error` 路由，应另建 `pages/error.vue`。[Nuxt 2 布局与错误页面](https://nuxt.com/docs/2.x/directory-structure/layouts)
11. `nuxt` CLI

    1. `nuxt`：以开发模式启动一个基于vue-server-renderer的服务端

        >1. `--spa` 模式下数据请求在客户端执行。SSR 模式通常在服务端处理首屏，之后的客户端导航也能触发数据请求。
        >2. 添加`--port 端口号`：指定端口号。
    2. `nuxt build`：利用webpack编译应用，压缩JS、CSS（用于发布SSR或SPA）

        >`ssr: false` 使用客户端渲染，`nuxt build` 编译应用资源。生成可交给静态服务器的输出使用 `target: 'static'` 配合 `nuxt generate`。
    3. `nuxt start`：以生产模式启动一个基于vue-server-renderer的服务端（依赖`nuxt build`生成的资源）
    4. `nuxt generate`：预渲染生成静态化文件（用于发布预渲染的静态页面）

        >启用 SSR 时，生成器在构建期为发现或显式列出的路由取数并输出 HTML。动态地址也可预渲染，例如在 `generate.routes` 中提供 `/users/42`。

        ><details>
        ><summary>预渲染的好处和限制</summary>
        >
        >1. 生成后只需静态文件服务，线上无需为每次页面请求运行 Node.js 渲染页面。
        >2. HTML 可由浏览器或 CDN 缓存，实际效果取决于缓存策略。
        >3. 预渲染出来的正文可直接从 HTML 中读取，便于搜索引擎抓取。
        >
        >内容更新后要重新生成相应页面。因人而异的数据应在访问时获取，避免写入共用的静态文件。
        ></details>
    >增加`--help`参数查看nuxt命令可带参数。

    - 部署发布

        1. SSR

            `nuxt build` -> `nuxt start`
        2. 预渲染

            `nuxt generate`

            >生成的 HTML 和页面数据对应构建时的快照。浏览器接管页面后仍可响应交互，例如通过 `$fetch()` 刷新内容。
        3. SPA

            Nuxt 2 静态托管的 SPA 可设置 `ssr: false`、`target: 'static'` 后运行 `nuxt generate`。
12. 输出至生产环境的方案

    1. SSR：服务端渲染（与开发模式的SSR相同）。
    2. 静态化页面

        1. 已预渲染的 URL 应直接提供对应 HTML，线上须验证深层链接和刷新。
        2. 纯 SPA 若使用 history 模式，需配置服务器回退到入口。hash 模式的路由位于 `#` 后，静态服务器只处理入口地址。
</details>

---

>下面的 Element UI 示例面向 Vue 2，Element Plus 示例面向 Vue 3。迁移时需逐项核对组件的 prop、事件名和 `v-model` 绑定。

### [element-ui](https://github.com/ElemeFE/element)例子
>套了一层组件 A，别默认它和原组件 B 行为一致。先看 A 有没有漏传属性、事件或参数，再看有没有直接复制并改过 B 的源码。

1. <details>

    <summary>打开一个复杂的<code>el-dialog</code>或<code>el-drawer</code></summary>

    ```vue
    <!-- 父级。关闭动画结束后再销毁子组件 -->
    <MyCmp v-if="showDialog" @closed="showDialog = false" />
    ```

    ```vue
    <!-- 子级 MyCmp.vue -->
    <template>
      <el-dialog :visible.sync="dialogVisible" @closed="$emit('closed')"><!-- 或：el-drawer -->
        <el-button @click="dialogVisible = false">关闭</el-button>
      </el-dialog>
    </template>

    <script>
    export default {
      mounted() {
        this.dialogVisible = true;
      },
      data() {
        return {
          dialogVisible: false,
        };
      }
    };
    </script>
    ```
    </details>
2. <details>

    <summary><code>el-upload</code> 自动上传，限制文件个数、大小和后缀，处理 loading 状态</summary>

    >勾选多个文件时，若总数超过 `limit`，本次选择的整批文件都不会加入列表。后缀和大小检查便于及时提示用户，服务端还要自行校验。

    ```vue
    <template>
      <el-upload
        v-bind="$attrs"

        action="/api/upload"
        :auto-upload="true"
        :limit="limit"
        :accept="accept"
        :file-list="fileList"

        :before-upload="beforeUpload"
        :on-change="onChange"
        :on-error="onError"
        :on-remove="onRemove"
        :on-exceed="onExceed"
      >
        <el-button>选择文件</el-button>
        <span v-if="loading">上传中…</span>

        <div slot="tip" class="el-upload__tip">
          <p v-if="accept">支持的文件后缀: {{ accept }}（不区分大小写）</p>
          <p v-if="limitSize">单个文件大小限制：{{ limitSize }} MiB</p>
          <p v-if="limit">最大允许上传个数: {{ limit }}个</p>
        </div>
      </el-upload>
    </template>
    <script>
    export default {
      // 额外属性由 v-bind="$attrs" 传给 el-upload，已显式绑定的回调由本组件处理
      inheritAttrs: false,
      props: {
        limit: { // 最大允许上传个数（0：不限）
          type: Number,
          default: 0,
        },
        accept: {   // 支持文件后缀类型（以文件后缀名，加,分割，如：'.xls,.xlsx'，不区分大小写），若传空字符串则表示不限制
          type: String,
          default: '',
        },
        limitSize: {    // 单文件大小上限（MiB），0 表示不限制
          type: Number,
          default: 0,
        }
      },
      data() {
        return {
          fileList: [], // 上传的文件数组
          loading: false
        };
      },
      methods: {
        beforeUpload(file) {
          // 本组件的 accept 约定为逗号分隔的文件后缀，如 ".xls,.xlsx"。
          const suffixes = this.accept.toLowerCase().split(',').map(s => s.trim()).filter(Boolean)
          if (suffixes.length && !suffixes.some(suffix => file.name.toLowerCase().endsWith(suffix))) {
            this.$message.error('请选择支持的文件后缀：' + this.accept)
            return false
          }
          if (this.limitSize && file.size > this.limitSize * 1024 * 1024) {
            this.$message.error('单个文件不能超过 ' + this.limitSize + ' MiB')
            return false
          }
          return true
        },

        onError(err, file, fileList) {  // 文件上传网络错误 钩子（不需要在这个事件中修改文件列表）
          this.$message.error('文件上传失败');
        },
        onExceed(files, fileList) {      // 文件超出个数限制时 钩子（不需要在这个事件中修改文件列表）
          this.$message.warning(`当前限制选择 ${this.limit} 个文件，本次选择了 ${files.length} 个文件，共选择了 ${files.length + fileList.length} 个文件`);
        },

        onChange(file, fileList) {      // 添加文件 + on-success + on-error 钩子
          this.handleFileList(fileList);
        },
        onRemove(file, fileList) {      // 文件列表移除文件时 钩子
          this.handleFileList(fileList)
        },
        handleFileList(fileList) {
          this.fileList = fileList
          this.loading = fileList.some(file => file.status === 'ready' || file.status === 'uploading')
        }
      }
    };
    </script>
    ```
    </details>

    >[CodePen demo](https://codepen.io/realgeoffrey/pen/bNVXmMw)
3. <details>

    <summary>解决连续调用Message或Notification导致样式重叠</summary>

    1. 只有两条时，在第一条的 `onClose` 中安排下一条。这里等组件先从消息列表移除上一条，关闭动画可能还在进行。

        ```js
        this.$message({
          message: '已保存',
          onClose: () => this.$nextTick(() => this.$message('已完成同步')),
        })
        ```
    2. 短时间内的重复提示可用节流合并。以下写法每秒只显示第一条，其余丢弃。

        ```js
        import { Message } from 'element-ui';
        import throttle from 'lodash.throttle';
        const sendMessage1 = throttle(
          function (txt) { Message.error(txt); },
          1000,
          { trailing: false }
        );

        sendMessage1('请求失败')
        ```
    3. 消息条数不固定，又要逐条展示，可用队列。后来的消息先排队，轮到它时再取出。

        ```js
        import { Message } from 'element-ui'

        const pending = []
        let showing = false
        function enqueue(message) {
          pending.push(message)
          showNext()
        }
        function showNext() {
          if (showing || !pending.length) return
          showing = true
          Message({
            message: pending.shift(),
            onClose() {
              // 给上一条留出退出动画的时间，间隔按项目样式调整
              setTimeout(() => {
                showing = false
                showNext()
              }, 300)
            }
          })
        }
        ```
    </details>
4. <details>

    <summary>若大于4位小数则仅展示4位小数并支持hover展示完整，否则直接展示完整</summary>

    ```vue
    <template>
      <el-tooltip
        v-if="showTooltip(num)"
        :content="String(num)"
        :placement="placement"
      >
        <span>{{ showToDecimalPlaces4(num) }}</span>
      </el-tooltip>
      <span v-else>{{ num }}</span>
    </template>

    <script>
    import Decimal from "decimal.js";

    export default {
      props: {
        num: {
          type: [Number, String],
          default: "",
        },
        placement: {
          type: String,
          default: "bottom",
        },
      },
      methods: {
        showToDecimalPlaces4(number) {
          try {
            return Decimal(number).toFixed(4);
          } catch {
            return String(number);
          }
        },
        showTooltip(number) {
          // "1.2300" 原样显示，"1.23001" 才需要提示完整值
          if (!number) return false;
          try {
            return Decimal(number).dp() > 4 || /\.\d{5,}$/.test(String(number));
          } catch {
            return false;
          }
        },
      },
    };
    </script>
    ```
    </details>
5. <details>

    <summary>点击输入框打开弹窗，确定后回填，也可单独清空</summary>

    >Element UI 的 `readonly` 会隐藏内置的清空按钮。这里用后缀插槽放清空按钮，阻止点击冒泡，避免清空时又弹出输入框。

    ```vue
    <template>
      <el-input
        :value="text"
        readonly
        placeholder="请选择"
        @click.native="openPrompt"
      >
        <template #suffix>
          <el-button v-if="text" type="text" @click.stop="text = ''">清空</el-button>
          <el-button type="text" icon="el-icon-search" @click.stop="openPrompt">选择</el-button>
        </template>
      </el-input>
    </template>

    <script>
    export default {
      data() {
        return { text: '展示的文案' }
      },
      methods: {
        async openPrompt() {
          try {
            const { value } = await this.$prompt('请输入', '选择内容', {
              inputValue: this.text,
            })
            this.text = (value || '').trim()
          } catch (action) {
            if (action !== 'cancel' && action !== 'close') throw action
          }
        }
      }
    }
    </script>
    ```
    </details>

    >[CodePen demo](https://codepen.io/realgeoffrey/pen/xbwjamm)
6. <details>

    <summary>日期选择器，限制选择范围（含首尾，最多 15 个自然日）</summary>

    >如选 1 号，最晚可选 15 号。跨夏令时，一天未必正好 24 小时，这里用本地年月日计算相差的天数。若业务要求限制实际经过的时长，才直接比较时间戳。

    ```vue
    <template>
      <el-date-picker
        type="datetimerange"
        v-model="dateValue"
        :picker-options="timePickerOptions"
        @blur="firstDay = null"
        @change="firstDay = null"
      />
    </template>

    <script>
    // 取本地日历上的年月日，统一按 UTC 零点计算天数
    function dayIndex(date) {
      return Date.UTC(date.getFullYear(), date.getMonth(), date.getDate()) / 86400000
    }

    export default {
      data() {
        return {
          dateValue: null,
          firstDay: null,
          timePickerOptions: {
            onPick: ({ minDate, maxDate }) => {
              // 只选了一端时才限制另一端。选完或放弃后，下次可重新选起点
              this.firstDay = minDate && !maxDate ? dayIndex(minDate) : null
            },
            disabledDate: (time) => {
              return this.firstDay !== null && Math.abs(dayIndex(time) - this.firstDay) > 14
            },
          },
        }
      },
    }
    </script>
    ```

    >这里限制的是面板点选。提交前还要检查手动输入或程序回填的值。拿到两个有效的 `Date` 后，确认 `start <= end` 且 `dayIndex(end) - dayIndex(start) <= 14`。
    </details>

    >[CodePen demo](https://codepen.io/realgeoffrey/pen/NWQdavo)
7. <details>

    <summary>表单校验按 <code>el-form-item</code> 的 <code>prop</code> 对上 <code>el-form</code> 或 <code>el-form-item</code> 的 <code>rules</code>。validate、validateField、resetFields、clearValidate 都看这个字段。</summary>

    >`<el-form>` 只校验已挂载且指定 `prop` 的 `<el-form-item>`。`v-show` 隐藏的字段仍会校验，`v-if` 使字段销毁后就不再校验。动态增删字段后，要等 `this.$nextTick()` 完成再校验。
    >
    >`clearValidate()` 只清除校验状态，`resetFields()` 还会把已注册字段恢复到各自挂载时记录的初值。若表单先挂载再异步回填，重置后得到的可能是回填前的值。

    ```vue
    <!-- rules在form -->
    <el-form :model="formData" :rules="{ value1: [{ required: true, message: '请输入内容' }] }">
      <el-form-item prop="value1">
        <el-input v-model="formData.value1"/>
      </el-form-item>
    </el-form>
    ```

    ```vue
    <!-- rules在form-item -->
    <el-form :model="formData">
      <el-form-item prop="value1" :rules="[{ required: true, message: '请输入内容' }]">
        <el-input v-model="formData.value1"/>
      </el-form-item>
    </el-form>
    ```

    ```vue
    <!-- 动态匹配prop -->
    <el-form :model="formData">
      <el-form-item
        v-for="(item, index) in formData.arr"
        :key="item.key"
        :prop="'arr.' + index + '.value1'"
        :rules="{ required: true, message: '请输入内容' }"
      >
        <el-input v-model="item.value1"/>
      </el-form-item>
    </el-form>
    ```

    ```vue
    <!-- 表格排序后 $index 是显示位置。这里用原数组中的同一个 row 找到字段路径 -->
    <el-form :model="formData">
      <el-table :data="formData.tableData" row-key="id">
        <el-table-column>
          <template #default="{ row }">
            <el-form-item :prop="'tableData.' + formData.tableData.indexOf(row) + '.value1'" :rules="[{ required: true, message: '请输入内容' }]">
              <el-input v-model="row.value1"/>
            </el-form-item>
          </template>
        </el-table-column>
      </el-table>
    </el-form>
    ```

    >例中每行有唯一的 `id`，表格与表单共用行对象。若表格展示的是副本，按 `id` 找到原记录再绑定。分页时，未挂载的页不会随当前表单一起校验。
    </details>
8. 每个字段的规则可以是单个对象，也可以是数组。Element UI 按顺序校验该字段，遇到第一条失败的规则就停止该字段的校验，其他字段仍会校验。自定义 `validator` 可用的属性见 [async-validator](https://github.com/yiminghe/async-validator)。

    1. 规则指定了 `message` 时优先展示它，否则可在自定义 `validator` 中用 `callback(new Error('错误信息'))` 指定原因。采用回调写法时，每条执行路径都要调用一次 `callback`，通过时调用 `callback()`。
    2. 可动态增删规则。`validateField` 可指定一个或多个字段，回调按字段执行，`validate` 汇总整个表单的结果。

        <details>

        <summary>$refs.formRef.validate的ts形状</summary>

        ```ts
        // 验证失败时的错误字段对象类型(键为表单的 prop 名称，值为对应的错误信息数组)
        type ValidateError = Record<string, { message: string; field: string }[]>;
        // 传入 validate 的回调函数类型
        interface ValidateCallback {
          (isValid: boolean, invalidFields?: ValidateError): void; // 没有已注册字段时可能只回调 true
        }
        // $refs.formRef.validate 方法本身的类型形状 (使用函数重载)
        export interface ElFormValidateMethod {
          /**
          * 重载 1：传入 callback 的传统调用方式
          * @param callback 校验完成后的回调函数
          */
          (callback: ValidateCallback): void;

          /**
          * 重载 2：不传参数的 Promise 调用方式
          * @returns 返回一个 Promise，校验通过 resolve(true)，失败 reject(ValidateError)
          */
          (): Promise<boolean>;
        }
        ```

        ```ts
        // e.g.
        // 成功时逻辑类似于：
        function validate1(callback: ValidateCallback): void;
        function validate1(): Promise<boolean>;
        function validate1(callback?: ValidateCallback): void | Promise<boolean> {
          const isValid = true;
          const invalidFields: ValidateError = {};

          if (callback) {
            callback(isValid, invalidFields);
            return;
          }

          return Promise.resolve(true);
        }

        // 失败时逻辑类似于：
        function validate2(callback: ValidateCallback): void;
        function validate2(): Promise<boolean>;
        function validate2(callback?: ValidateCallback): void | Promise<boolean> {
          const isValid = false;
          const invalidFields: ValidateError = {
            name: [{ message: 'name is required', field: 'name' }],
          };

          if (callback) {
            callback(isValid, invalidFields);
            return;
          }

          return Promise.reject(invalidFields);
        }

        const validate: ElFormValidateMethod = validate1;
        validate(ok => console.log(ok));
        validate().then(console.log);
        ```
        </details>
    3. <details>

        <summary>实现：仅提示校验问题，但不阻塞提交</summary>

        1. `<el-input>` 的 `input` 或 `change` 事件触发后，可给 `<el-form-item>` 的 `error` 传入提示文案。

            >`error` 控制错误提示，提交时是否通过仍由 `rules` 决定。下一次校验可能覆盖手动设置的提示。
        2. `validator`函数内，用其他方式提示错误、总是通过校验

            e.g. 在组件的 `data()` 中定义规则，用箭头函数保留组件实例：`{ validator: (rule, value, done) => { if (value > 100) this.$message.warning('超过建议值'); done() }, trigger: 'blur' }`。提交时调用 `validate()` 也会执行这条规则。
        3. 若只想在输入时提醒一次，可在 `blur` 事件里做提示，提交时只校验真正影响提交的字段。

        >[CodePen demo](https://codepen.io/realgeoffrey/pen/xbGaBVY)
        </details>
9. `<el-tree>`已提供方法：①`仅选中的叶子` `getCheckedNodes(true)`、②`选中的叶子+全选的非叶子节点` `getCheckedNodes(false)`、③`选中的叶子+全选的非叶子节点+半选的非叶子节点` `getCheckedNodes(false,true)`、④`仅半选的非叶子节点` `getHalfCheckedNodes()`

    >若 `:check-strictly="true"`，父子节点的勾选互不影响。选中父节点并不表示子节点已全部选中，也不会因为只选中部分子节点就自动半选父节点。

    1. 只取选中的非叶子节点：从②中排除①。
    2. 只取没有已选祖先的选中节点：从②中排除已有祖先被选中的节点。多层树要逐级向上查找。

    >[CodePen demo](https://codepen.io/realgeoffrey/pen/PwPojyr)
10. `this.$msgbox.close()` 可关闭当前 `MessageBox` 并清空等待队列。它不会替用户执行确定或取消操作，相关 Promise 可能一直处于 pending 状态，不能依赖其回调做清理。

    >源码：<https://github.com/ElemeFE/element/blob/master/src/index.js#L200>、<https://github.com/ElemeFE/element/blob/master/packages/message-box/src/main.js#L208-L213>
11. <details>

    <summary>子组件按固定顺序展示表单的一部分，补全缺项并校验，父组件统一提交</summary>

    >此例约定父子组件共用同一个可修改的数组，每项的 `key` 唯一。子组件补项或改值会直接影响父组件。若弹窗取消时需要放弃修改，先复制列表和每个待编辑的对象，确定后再交给父组件。

    ```vue
    <!-- 父级 -->
    <template>
      <div>
        <p>数组顺序不固定，子组件按固定顺序展示：{{ form }}</p>
        <FormList ref="formListRef" :list="form.list" />
        <el-button @click="submit">校验并提交</el-button>
      </div>
    </template>

    <script>
    import FormList from './list.vue'
    export default {
      components: { FormList },
      data() {
        return {
          form: {
            // 子组件只编辑 a～d，提交时 e 仍是“保留”
            list: [{key:'a',value:1},{key:'b',value:''},{key:'c'},{key:'e',value:'保留'}]
          },
        }
      },
      methods: {
        submit() {
          this.$refs.formListRef.validate((ok) => {
            if (ok) {
              this.$message.success(JSON.stringify(this.form.list))
            }
          })
        },
      },
    }
    </script>
    ```

    ```vue
    <!-- 子级 list.vue -->
    <template>
      <!-- fieldModel 与 list 同步，供 el-form 按 prop（即 key）校验 -->
      <el-form ref="formRef" :model="fieldModel" :rules="rules" label-width="80px">
        <el-form-item
          v-for="item in orderedList"
          :key="item.key"
          :label="item.key"
          :prop="item.key"
        >
          <!-- 保留原输入，让校验器能看到负数、多位小数等非法值 -->
          <el-input v-model.trim="item.value" @blur="normalizeItemValue(item)" />
        </el-form-item>
      </el-form>
    </template>
    <script>
    /** 固定展示的 key 全集；父级 list 缺项时由子组件就地 push 补全 */
    const FIXED_KEYS = ['a', 'b', 'c', 'd']

    /** prop 名与 item.key 一致，对应 fieldModel 上的字段 */
    const FIELD_RULES = {
      a: [{ validator: myValidator, trigger: 'blur' }],
      b: [{ validator: myValidator, trigger: 'blur' }],
      c: [{ validator: myValidator, trigger: 'blur' }],
      d: [{ validator: myValidator, trigger: 'blur' }],
    }

    export default {
      props: {
        /** 父组件传入的 [{ key, value }]，顺序任意；子组件内按固定 key 顺序展示 */
        list: {
          type: Array,
          default: () => [],
        },
      },
      computed: {
        /** 先将 list 转成 key => item 的映射，避免 orderedList / fieldModel 各自重复扫描数组 */
        listMap() {
          return this.list.reduce((acc, item) => {
            if (item && item.key) {
              acc[item.key] = item
            }
            return acc
          }, Object.create(null))
        },
        /** 页面展示顺序固定为 FIXED_KEYS，从 props.list 中按 key 查找（缺项已由 ensureFixedKeys 补全） */
        orderedList() {
          return FIXED_KEYS.map((k) => this.listMap[k])
        },
        /** 从 list 归约为扁平对象，作为 el-form 的 model */
        fieldModel() {
          return FIXED_KEYS.reduce((acc, key) => {
            const item = this.listMap[key]
            acc[key] = item ? item.value : 0
            return acc
          }, {})
        },
        rules() {
          return FIELD_RULES
        },
      },
      watch: {
        /**
         * 初次执行、list 引用变化或 push、splice 等数组变更时补全 a～d。
         */
        list: {
          immediate: true,
          handler(val) {
            this.ensureFixedKeys(val)
            this.normalizeListValues(val)
            this.$nextTick(() => this.$refs.formRef && this.$refs.formRef.clearValidate())
          },
        },
      },
      methods: {
        /** 父级缺少 FIXED_KEYS 中某项时，追加 { key, value: 0 } */
        ensureFixedKeys(list) {
          if (!Array.isArray(list)) return
          FIXED_KEYS.forEach((k) => {
            if (!list.some((x) => x && x.key === k)) {
              list.push({ key: k, value: 0 })
            }
          })
        },
        // 只补空值。输入框返回字符串，合法数字转回来，非法输入留给 myValidator
        normalizeItemValue(item) {
          const v = item.value
          if (v == null || v === '') this.$set(item, 'value', 0)
          else if (typeof v === 'string' && !dayError(v)) item.value = Number(v)
        },
        normalizeListValues(list) {
          if (!Array.isArray(list)) return
          list.forEach(item => {
            if (item && FIXED_KEYS.includes(item.key)) this.normalizeItemValue(item)
          })
        },
        /** 暴露给父组件调用，由父组件决定提交后的行为 */
        async validate(callback) {
          this.normalizeListValues(this.list)
          await this.$nextTick() // 等 el-form 收到更新后的 fieldModel
          return this.$refs.formRef.validate(callback)
        },
      },
    }
    // 先看填的是什么。若一上来就转Number，'0x10'变成了16天，'0.50'也看不出填了2位小数
    function dayError(value) {
      if (value == null || value === '') return // 空值提交前补0
      const text = String(value)
      if (!/^-?(?:\d+|\d*\.\d+)$/.test(text)) return '须为十进制数字'
      if (text.startsWith('-')) return '不能为负数'
      if (/\.\d{2,}$/.test(text)) return '最多保留一位小数'
      if (text.includes('.') && !/\.[05]$/.test(text)) return '最小单位为 0.5 天'
      if (!Number.isSafeInteger(Number(text) * 2)) return '天数超出可精确表示的范围'
    }
    function myValidator(rule, value, callback) {
      const message = dayError(value)
      callback(message ? new Error(message) : undefined)
    }
    console.assert(!dayError('1.5') && dayError('0x10') && dayError('0.50') && dayError('0.4'))
    </script>
    ```
    </details>

- 避免问题

    1. 标量选项应使用唯一、类型一致的值。例如，数字 `6` 与字符串 `'6'` 匹配不到同一项。绑定对象时，给 `value-key` 指定能唯一识别记录的字段。

        >[CodePen demo](https://codepen.io/realgeoffrey/pen/MWMpxNW)

        >Element Plus 2.7.0 起，`<el-select>` 可配置空值语义。例如 `:empty-values="[null, undefined]"` 允许空字符串作为有效选项，`:value-on-clear="null"` 让清空操作写入 `null`。[Element Plus 空值配置](https://element-plus.org/zh-CN/component/select#空值配置-2-7-0)

        - 跨类型匹配（`number` / `string`，如 `1` 与 `'1'`、`0` 与 `'0'`）

            标量选项按 `===` 匹配。回显值和选项 `value` 类型不同，输入框可能只显示原始值，下拉列表里也选不中。

            **按这个顺序处理**

            1. 先和接口对齐。数字写 `:value="1"`，字符串写 `value="1"`。
            2. 回填 `form` 和提交前，统一转成枚举的类型。
            3. 接口返回的类型不一致时，可在回填前用 `String()` 查找对应选项，再把选项原有的 `value` 赋给 `v-model`。

                ```js
                function matchValue(options, raw) {
                  if (raw == null || raw === '') return null
                  const option = options.find(item => String(item.value) === String(raw))
                  return option ? option.value : null // 不能用 option.value || null，否则会丢失 0
                }
                ```

                等选项加载完成再匹配。多选时逐个转换，并按业务处理未匹配项。

                **前提**
                - 同一组选项中，不存在 `String()` 结果相同的两个 value。
                - `''`、`undefined`、`null` 视为空，不参与匹配。
    2. 远程搜索、分页时，若当前选项中没有回显值，可按值补取对应的 `{ value, label }` 再合并到选项中，避免只显示原始值。

        >[CodePen demo](https://codepen.io/realgeoffrey/pen/emNJOgp)
    3. 针对非自适应宽度的`<el-table>`，避免所有`<el-table-column>`都设置固定宽度，至少需要一个项不设置宽度或设置`min-width`。
    4. `<el-table>` 的 `row-key` 要能唯一、稳定地标识一行。选择列开启 `reserve-selection` 后，更新数据时靠它找回已选的行。
    5. `<el-input-number>`设置`max`、`min`、`precision`会直接“纠正”`value/v-model`绑定值，无论是不是`disabled`。

        >[CodePen demo](https://codepen.io/realgeoffrey/pen/VYZmYrB)
    6. 原生 `disabled` 控件通常不会响应用户点击。若要提示禁用原因，可在外层包一层元素来显示提示，避免依赖禁用控件的事件冒泡。

        >[CodePen demo](https://codepen.io/realgeoffrey/pen/KwpXvqZ)
    7. [element-ui的日期格式](https://element.eleme.cn/#/zh-CN/component/date-picker#ri-qi-ge-shi)与[moment的格式](https://momentjs.cn/docs/#/displaying/format/)是不同的，要注意

        e.g. 同样显示 `2025-03-08`，Element UI 用 `yyyy-MM-dd`，Element Plus 和 Moment 用 `YYYY-MM-DD`。`format` 控制输入框显示，`value-format` 控制绑定值的格式。
- 注意（feature？）

    1. `<el-input-number>` 正常输入后返回数值，`.trim` 只处理字符串，不能用来限制小数位数。需要时设置 `precision`。
    2. `<el-upload>` 的 `action` 必传。重写 `http-request` 也要传，建议和默认实现一样用它作上传地址。

        >源码：<https://github.com/ElemeFE/element/blob/master/packages/upload/src/upload.vue#L137-L156>
    3. `<el-upload>` 若已有文件数加上本次选择的文件数超过 `limit`，会触发 `on-exceed`，本批文件不会进入 `before-upload`。

        要用新文件替换旧文件，可先允许多选一个，上传成功后再从列表中移除旧文件。
    4. Element UI 用 `:current-page.sync="page"`、`:page-size.sync="size"` 同步页码和每页条数。父组件只在侦听计算属性 `pagination() { return [this.page, this.size] }` 时发请求，避免多个事件重复请求。第 1 页从每页 10 条改成 20 条也会重新取数。

        >[CodePen demo](https://codepen.io/realgeoffrey/pen/LEpqNjy)
    5. `<el-date-picker>` 用 `daterange` 或 `datetimerange` 时，面板上属于相邻月份的日期可能没有预期的选中样式。判断是否选中以绑定值为准。

### [element-plus](https://github.com/element-plus/element-plus)例子
1. 基本的 Form表单 - Table表格 - Pagination分页 交互

    >[CodeSandbox demo](https://codesandbox.io/p/github/realgeoffrey/vue3-element-plus-demo/master?file=/src/components/pagination/index.vue)

    >`<el-pagination>` 的 `total` 由业务传入。按父节点分页时传父节点总数，按明细分页时传明细总数。Vue 3 可用 `v-model:current-page` 和 `v-model:page-size` 同步分页状态。[Element Plus 分页](https://element-plus.org/zh-CN/component/pagination)

>日期范围选择器的 `default-time` 控制起止日期的默认时刻。Element UI 可传字符串数组，如 `['00:00:00', '23:59:59']`；Element Plus 传 `Date` 对象数组，如 `[new Date(2000, 0, 1, 0, 0, 0), new Date(2000, 0, 1, 23, 59, 59)]`。[Element UI DatePicker](https://github.com/ElemeFE/element/blob/dev/examples/docs/en-US/date-picker.md) · [Element Plus DatePicker](https://element-plus.org/en-US/component/date-picker#default-time-for-start-date-and-end-date)

### jQuery与Vue.js对比

<details>
<summary>编程模型与适用场景</summary>

1. 做的事情

    1. jQuery

        封装 DOM 查询、事件绑定、AJAX 等操作，通常先找到要修改的元素，再更新内容、属性或样式。
    2. Vue.js

        用响应式状态和模板声明视图。状态变化驱动 DOM 更新，`v-model` 把控件或组件的值与更新事件组合起来。
2. 优劣势对比

    1. jQuery

        1. 给已有页面局部添加交互时，可直接针对相应元素编写代码。能兼容哪些浏览器取决于 jQuery 版本。
        2. 同一状态影响多处 DOM 时，要自己同步各处的显示和事件处理，容易漏改。
    2. Vue.js

        1. 通过组件划分界面，在模板中声明状态与视图的关系，状态变化后由框架更新 DOM。
        2. Vue 2 可运行在支持 ES5 的浏览器中（IE9+，具体依赖另计）。Vue 3 的响应式系统依赖 Proxy，官方不支持 IE。
</details>
