# [TypeScript](https://github.com/microsoft/TypeScript) 学习笔记

TypeScript 给 JS 加静态类型检查。编译后，接口、类型别名和类型断言都会被擦除。接口响应有没有漏字段、页面里能否找到指定元素，运行时还得自己判断。[官方手册：基础](https://www.typescriptlang.org/docs/handbook/2/basic-types.html)

按 **TypeScript 7.0、`strict: true`** 讲。除标了配套文件名的例子，代码块可单独看。“报错”和 `@ts-expect-error` 是故意留的反例。[项目配置与类型检查](#项目配置与类型检查) · [TypeScript 7.0 发布说明](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/)

## 目录
1. [类型](#类型)

    1. [数据类型](#数据类型)
    1. [类](#类)
    1. [接口（Interfaces）](#接口interfaces)
    1. [类型别名（Type Alias）](#类型别名type-alias)
    1. [字面量类型](#字面量类型)
    1. [枚举（Enum）](#枚举enum)
    1. [泛型（Generics）](#泛型generics)
    1. [内置工具类型（Utility Types）](#内置工具类型utility-types)
    1. [内置字符串操作类型](#内置字符串操作类型)
1. [语法](#语法)

    1. [类型推论（Type Inference）](#类型推论type-inference)
    1. [类型断言（Type Assertion）](#类型断言type-assertion)
    1. [`satisfies`（类型校验）](#satisfies类型校验)
    1. [类型保护/类型守卫（Type Guards）](#类型保护类型守卫type-guards)
    1. [联合类型（Union Types）](#联合类型union-types)
    1. [交叉类型（Intersection Types）](#交叉类型intersection-types)
    1. [`表达式!`](#表达式)
    1. [`typeof 值`](#typeof-值)
    1. [`keyof 数据类型`（索引类型查询）](#keyof-数据类型索引类型查询)
    1. [`类型[键名]`（索引访问类型）](#类型键名索引访问类型)
    1. [`in`](#in)
    1. [装饰器（Decorators）](#装饰器decorators)
    1. [`readonly`](#readonly)
    1. [映射修饰符（mapping modifiers）`+`、`-`](#映射修饰符mapping-modifiers-)
    1. [`this`](#this)
    1. [`类型1 extends 类型2 ? 类型3 : 类型4`（条件类型）](#类型1-extends-类型2--类型3--类型4条件类型)
    1. [`infer`](#infer)
    1. [`...`展开类型](#展开类型)
    1. [`///`（三斜线指令，triple-slash directives）](#三斜线指令triple-slash-directives)
    1. [`namespace`（命名空间）](#namespace命名空间)
        1. [命名空间和模块的区别](#命名空间和模块的区别)
    1. [模块化](#模块化)
    1. [`名字.d.ts`（声明文件）](#名字dts声明文件)
    1. [协变与逆变](#协变与逆变)
    1. [注释指令](#注释指令)
1. [工程实践](#工程实践)

    1. [项目配置与类型检查](#项目配置与类型检查)
    1. [前端示例：校验接口响应](#前端示例校验接口响应)
    1. [声明的类型空间和值空间](#声明的类型空间和值空间)
    1. [采用 TypeScript 的收益与成本](#采用-typescript-的收益与成本)

---

## 类型

### 数据类型

原始值用小写类型。大写的 `Number`、`String` 等还接受包装对象。实例写类名（`const today: Date = new Date()`），函数写参数和返回值。[官方手册：日常类型](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html)

1. 基本数据类型

    1. `number`，包含整数、浮点数、`NaN` 和正负无穷。
    2. `string`
    3. `boolean`
    4. `symbol`
    5. `bigint`。整数字面量写成 `1n`，算术运算时不能与 `number` 混用。
    6. `undefined`
    7. `null`

    开启 `strictNullChecks` 后，`string | null` 不接受 `undefined`，要用就得写进联合类型。`undefined` 也能赋给 `void`。关掉检查，空值可以赋给 `string`，运行时照样可能报错。

    **能省略和能填 `undefined` 是两回事。**

    - 参数 `a?: number` 可省也可传 `undefined`。`a: number | undefined` 必须占一个位置。
    - 对象 `{ a?: number }` 接受 `{}`，`{ a: number | undefined }` 要求有 `a` 这个键。
    - 开启 `exactOptionalPropertyTypes` 后，`a?: number` 写入时只能填数字，读取时仍可能缺失。想允许显式写入 `undefined`，用 `a?: number | undefined`。[配置说明](https://www.typescriptlang.org/tsconfig/exactOptionalPropertyTypes.html)

2. `void`

    函数声明返回 `void`，可以不写 `return`、直接 `return` 或 `return undefined`。开启 `strictNullChecks` 后不能 `return null`。**回调**写成 `() => void`，只表示调用方丢弃结果，所以传入的函数可以有返回值。[官方手册：返回类型 void](https://www.typescriptlang.org/docs/handbook/2/functions.html#return-type-void)

    ```ts
    const collected: number[] = []
    const collect: (n: number) => void = n => collected.push(n)
    const result = collect(1) // result 的静态类型是 void，push 在运行时返回新长度
    ```

    `Promise<void>` 只关心完成，`Promise<undefined>` 还约定兑现值是 `undefined`。TS 5.1 起，显式返回 `undefined` 的函数可省略 `return`。[TS 5.1 发布说明](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-1.html#easier-implicit-returns-for-undefined-returning-functions)

    ```ts
    function a(): Promise<void> {
      return new Promise<void>(resolve => resolve())
    }

    function b(): Promise<undefined> {
      return Promise.resolve(undefined)
    }
    ```

3. `never`

    1. 表示永不存在的值的类型

        >e.g. 总是抛出异常或一直循环的函数可以标注为 `never`。遍历联合类型的全部分支后，剩余分支中的变量也会被收窄为 `never`。
    2. 互斥的原始类型取交叉，或从联合类型中筛掉所有成员，都会得到 `never`。对象属性冲突的情况见[交叉类型](#交叉类型intersection-types)。

        >e.g. `number & string`、`Extract<string | number, boolean>`。

    `never` 能赋给任意类型（包括 `undefined`、`null`），反过来只有 `never` 能赋给它。

    ><details>
    ><summary>抛错函数与 never 的赋值规则</summary>
    >
    >```ts
    >// 抛错或一直循环，调用方都得不到正常返回值
    >function error (message: string): never {
    >  throw new Error(message)
    >}
    >
    >// 推断的返回值类型为never
    >function fail () {
    >  return error('Something failed')
    >}
    >
    >// 抛错或一直循环，调用方都得不到正常返回值
    >function infiniteLoop (): never {
    >  while (true) {
    >  }
    >}
    >
    >
    >// 变量
    >let x: never
    >let y: number
    >let z: undefined
    >
    >x = 123        // 报错，number 类型不能转为 never 类型
    >x = undefined  // 报错，undefined 类型不能转为 never 类型
    >x = (() => { throw new Error('exception')})() // never 类型可以赋值给 never 类型
    >y = (() => { throw new Error('exception')})() // never 类型可以赋值给 number 类型
    >z = (() => { throw new Error('exception')})() // never 类型可以赋值给 undefined 类型
    >```
    ></details>
4. `any`

    `any` 跳过大部分检查，还会传给后续表达式。除 `never` 等少数情况，几乎什么类型都能接收它。`noImplicitAny` 能查出推不出类型的未标注参数，管不到显式的 `any`。
5. `unknown`

    任何值都可以赋给 `unknown`。可以直接做 `typeof`、相等性比较等检查。要调用它或读取业务属性，需要先缩小范围。`?.` 只能处理空值。它无法证实某个属性存在。

    ```ts
    function readMessage(input: unknown): string | undefined {
      if (typeof input === 'object' && input !== null && 'message' in input) {
        return typeof input.message === 'string' ? input.message : undefined
      }
    }
    ```

    `strict` 默认开启 `useUnknownInCatchVariables`。`catch (err)` 里的 `err` 是 `unknown`，先判断 `err instanceof Error` 再读 `err.message`。
6. `Object`、`{}`、`object` 区别（以下开启 `strictNullChecks`）

    1. `Object` 描述 `toString` 等公共成员。字符串、数字等原始值也能赋给它。对象若自己声明了不兼容的同名成员，赋值仍可能失败。
    2. `{}` 表示没有要求任何特定成员。任何非空值都可以赋给它，包括 `0`、空字符串和有属性的对象。
    3. `object` 接受非原始值，例如对象、数组、函数。有了这个类型，编译器仍然不知道对象有哪些业务属性。[官方手册：object](https://www.typescriptlang.org/docs/handbook/2/functions.html#object)

        ><details>
        ><summary>用 object 注解后可以访问哪些成员</summary>
        >
        >```ts
        >let obj1: object
        >
        >obj1 = []
        >
        >obj1.toString()  // 允许访问Object.prototype上的属性
        >obj1.a()         // 报错，只允许使用Object.prototype上的属性
        >obj1.length      // 报错，只允许使用Object.prototype上的属性
        >
        >
        >let obj2: { a(): void }
        >
        >obj2 = { a: () => {} }
        >
        >obj2.toString()  // 允许访问Object.prototype上的属性
        >obj2.a()         // 允许访问定义的属性a
        >obj2.length      // 报错，声明的类型中没有 length
        >```
        ></details>
7. 对象类型

    1. 用`接口`定义。

        1. 必需属性（`属性名: 数据类型`）必须存在且类型兼容。已有变量可以有额外的属性，直接赋值或传参的对象字面量还会接受额外属性检查。
        2. 可选属性（`属性名?: 数据类型`）。
        3. 只读属性（`readonly 属性名: 数据类型`）限制通过这个类型重新赋值。可选性另外用 `?` 表示。若值是对象，内部可写的属性仍可修改。

            >`const` 限制变量重新绑定，`readonly` 限制属性写入。
        4. 索引签名 `[key: string]: T` 要求所有字符串键（含已知属性）的值都兼容 `T`。也可只管数字键 `[key: number]` 或一类键 ``[key: `data-${string}`]``。

            >不能用`in`替代`:`。

            1. 当对象同时有固定属性和动态键时，宽泛的字符串索引可能让拼写错误通过检查。例如，把子选择器放到单独的属性后，编译器就能发现拼错的 CSS 属性。

                <details>
                <summary>给嵌套 CSS 的选择器单独设一个属性</summary>

                ```ts
                // 错误示范：
                interface NestedCSS1 {
                  color?: string;
                  [selector: string]: string | undefined | NestedCSS1;
                }
                const example1: NestedCSS1 = {
                  color: 'red',
                  colorxxx: 'red',      // 无法检查出错误

                  '.subclass': {
                    color: 'blue',
                    colorxxx: 'red'     // 无法检查出错误
                  },
                };


                // 取而代之，把`索引签名`分离到自己的属性里，如命名为nest（或children、subnodes、等）：
                interface NestedCSS2 {
                  color?: string;
                  nest?: {
                    [selector: string]: NestedCSS2;
                  };
                }
                const example2: NestedCSS2 = {
                  color: 'red',

                  nest: {
                    '.subclass': {
                      color: 'blue',
                      colorxxx: 'red'   // 报错，未知属性 colorxxx
                    }
                  }
                }
                ```
                </details>
            2. 旧 JS 把表单状态和字段放在同一层，可用交叉类型描述。但下面的 `isValid` 既要是布尔值，又得满足字符串索引签名，写不出符合要求的对象字面量。新表单直接把字段放进 `fields: Record<string, FieldState>`。

                <details>
                <summary>用交叉类型描述已有表单对象</summary>

                ```ts
                type FieldState = {
                  value: string;
                };

                type FormState = { isValid: boolean } & { [fieldName: string]: FieldState };

                // 将它用于从某些地方获取的 JavaScript 对象
                declare const foo: FormState;

                const isValidBool = foo.isValid;
                const somethingFieldState = foo['something'];

                const bar: FormState = { isValid: true }; // 报错，布尔值不符合 FieldState
                ```
                </details>

        ><details>
        ><summary>给接口添加可选、只读和动态属性</summary>
        >
        >```ts
        >interface Person {
        >  name: string
        >
        >  func(): string
        >
        >  score?: number   // 可省略，读取时为 number | undefined
        >
        >  readonly id: number
        >
        >  // 索引签名：描述对象的属性
        >  [任意名: string]: string | (() => string) | number | undefined | boolean // 覆盖 name、func、score、id
        >}
        >
        >let tom: Person = {
        >  name: 'Tom',
        >
        >  func(){ return '' },
        >
        >  id: 1,
        >
        >  xx: 22
        >}
        >
        >tom.id = 2   // 报错，readonly
        >tom.x = 'x'
        >tom.xx = 'xx'
        >tom.xxx = 1n // 报错，bigint 不在索引签名的值类型内
        >```
        ></details>
    2. `: 类型别名`、`: { 属性: 数据类型, }`（内联类型注解）

        `{ [key: string]: T }` 和 `Record<string, T>` 都表示字符串键对应 `T`。值未知可用 `unknown`。开启 `noUncheckedIndexedAccess` 后，查 `Record<string, number>` 中没声明过的键，得到 `number | undefined`。[配置说明](https://www.typescriptlang.org/tsconfig/noUncheckedIndexedAccess.html)

        ><details>
        ><summary>字符串、数字和枚举键的映射</summary>
        >
        >```ts
        >type 数据类型 = string
        >enum 状态 { 草稿, 已发布 }
        >
        >type A ={
        >  [key: string]: 数据类型;
        >}
        >type A2 ={
        >  [key in string]: 数据类型;
        >}
        >
        >type B ={
        >  [key in 0|1]: 数据类型;       // 不能用`:`替代`in`
        >}
        >type C ={
        >  [key in 状态]: 数据类型;  // 不能用`:`替代`in`
        >}
        >```
        ></details>
    3. `: 类名`

        类名用在类型位置时描述**实例**的成员。要表示构造函数及静态成员，用 `typeof 类名`。

        ><details>
        ><summary>比较类的实例类型和对象字面量</summary>
        >
        >```ts
        >class A {
        >  a: number = 2;
        >  aa?: number = 2;
        >  b: () => void = () => {};
        >  bb?: () => void = () => {};
        >
        >  c() {}
        >  cc?() {}
        >
        >  static d: any;
        >}
        >
        >let a1: A = new A();
        >let a2: A = { a: 1, b() {}, c() {} };
        >let a3: A = {};                       // 报错，需要a、b、c属性
        >```
        ></details>

    - 额外属性检查（Excess Property Checks）

        **缺必填项**总会报错。**多写属性**则看传法，直接传对象字面量或给有类型的变量赋字面量会查多余属性，先存进变量再传通常只看结构。[官方手册：额外属性检查](https://www.typescriptlang.org/docs/handbook/2/objects.html#excess-property-checks)

        ><details>
        ><summary>传入对象变量与直接传入字面量</summary>
        >
        >```ts
        >function logName(something: { name: string }) {
        >  console.log(something.name);
        >}
        >
        >const person = { name: 'matt' };
        >const animal = { name: 'cow', diet: 'vegan, but has milk of own specie' };
        >const noName = { note: `I don't have a name property` };
        >
        >logName(person); // ok
        >logName(animal); // ok
        >logName(noName); // Error: 没有 `name` 属性
        >
        >logName({ name: 'matt' });                          // ok
        >logName({ name: 'matt', job: 'being awesome' });    // Error: 对象字面量只能指定已知属性，`job` 属性在这里并不存在。
        >logName({});                                        // 报错，缺少必需属性 name
        >```
        ></details>
8. 数组类型

    1. `数据类型[]`

        ><details>
        ><summary>对象数组和联合类型数组</summary>
        >
        >```ts
        >let arr1: (number | string)[] = [1, "1"];
        >let arr2: { name: string; age: number }[] = [
        >  { name: "", age: 0 },
        >  { name: "1", age: 1 },
        >];
        >
        >class A {
        >  name: string = "";
        >  age: number = 0;
        >  sex?: boolean = true;
        >}
        >
        >let arr3: A[] = [
        >  { name: "", age: 0, sex: false },
        >  { name: "1", age: 1 },
        >];
        >```
        ></details>
    2. 泛型 `Array<T>`，与 `T[]` 等价

        >e.g. `let arr: Array<number | string> = [1, '1']`

        - `ReadonlyArray<数据类型>`

            也可写作 `readonly T[]`。通过这个只读引用访问数组时，类型检查会阻止写入元素和调用 `push` 等方法。同一数组仍可通过可写引用修改。

            ><details>
            ><summary>通过只读引用访问同一个数组</summary>
            >
            >```ts
            >let a: number[] = [1, 2, 3, 4]
            >let ro: ReadonlyArray<number> = a  // 允许，普通数据类型 赋值给 ReadonlyArray
            >
            >ro[0] = 12      // 报错
            >ro.push(5)      // 报错
            >ro.length = 100 // 报错
            >
            >let b: number[] = ro               // 报错，ReadonlyArray赋值给一个普通数组也是不可以的
            >let c: number[] = [...ro]          // 复制得到新数组，可以写入且不影响原数组
            >```
            ></details>
    3. 用`接口`定义

        用数字索引签名描述按下标访问的元素。这种接口也接受对应的类数组对象。若要使用 `length`、`map` 等成员，应使用数组类型或显式声明这些成员。

        ```ts
        interface NumberArray {
          [任意名: number]: number | string
        }

        let arr: NumberArray = [1, '1']
        ```
    4. 元组（Tuple）

        1. 规定`数组`每一项的数据类型：

            1. 默认按约定个数初始化。第二项可省写 `[string, number?]`，后面任意多个数字写 `[string, ...number[]]`。
            2. 固定长度元组用越界字面量下标会报错。即使 `push` 增加了实际长度，类型也没变。`readonly [string, number]` 连 `push` 都不允许。
        2. 用字面量下标取指定位置的类型，例如 `[string, number][0]` 得到 `string`。用 `[number]` 则得到所有元素类型的联合。

        ><details>
        ><summary>元组的长度、下标与 push</summary>
        >
        >```ts
        >let arr1: [string, number] = ['string', 1]
        >arr1.push(2)
        >arr1[2]                                          // 报错，固定元组没有下标 2
        >arr1.push(true)                                  // 报错，只能添加联合类型
        >
        >let arr2: [string, number] = ['string', 1, '啊'] // 报错，直接赋值不能多于约定长度
        >
        >let arr3: [string, number] = ['string']          // 报错，直接赋值不能少于约定长度
        >
        >type A = [number, string]
        >type B = A[0]                                    // -> number
        >```
        ></details>

    - 将`索引签名`设置为只读

        ><details>
        ><summary>让数字索引只读</summary>
        >
        >```ts
        >interface ReadonlyStringArray {
        >  readonly [任意名: number]: string;
        >}
        >
        >let myArray: ReadonlyStringArray = ["Alice", "Bob"];
        >myArray[2] = "Mallory"; // error。readonly
        >```
        ></details>

    >元组编译后是普通 JavaScript 数组。[官方手册：元组](https://www.typescriptlang.org/docs/handbook/2/objects.html#tuple-types)
9. 函数类型（方法类型）

    1. 参数、返回值都能标类型。返回值通常看函数体就能推断，回调参数还可看上下文。e.g. `[1, 2].map(n => n * 2)` 里的 `n` 是 `number`。
    2. 函数类型可写 `(x: number) => string`，也可以用接口、别名或内联对象写调用签名。笼统写 `Function` 会放过任意参数，返回 `any`。
    3. 可用可选、默认和剩余参数。带默认值的别再加 `?`。后面还有必填项时，用 `f(undefined, required)` 占位并触发默认值。
    4. 调用时必须满足签名要求的参数个数。剩余参数可以用数组类型接收任意数量的同类参数，或用元组限制位置和数量。
    5. 回调类型看**调用方会传什么**。`(value: string, index: number) => void` 的实现可以只用 `value`。写 `index?: number` 就表示调用方可能不传索引，回调要处理 `undefined`。
    6. 构造签名描述能用 `new` 调用的值。对象类型中写成 `new (参数): 实例类型`，类型表达式可以写成 `new (参数) => 实例类型`。

        ><details>
        ><summary>用构造签名描述 Point</summary>
        >
        >```ts
        >class Point {
        >  constructor(public x: number) {}
        >}
        >interface PointConstructor {
        >  new (x: number): Point
        >}
        >type PointFactory = new (x: number) => Point
        >
        >const makePoint: PointConstructor = Point
        >const AnotherPoint: PointFactory = makePoint
        >const point = new AnotherPoint(1) // Point
        >```
        ></details>
    7. 函数类型的[协变与逆变](#协变与逆变)

    ><details>
    ><summary>用声明、表达式和接口描述函数</summary>
    >
    >```ts
    >// 函数声明
    >
    >// 可选参数
    >function sum1 (x: number, y?: number): string {
    >  return String(x + (y ?? 0)) // 未传 y 时加 0，也保留 y = 0 的情况
    >}
    >
    >// 默认参数
    >function sum2 (x: number = 1, y: number = 2): string { // 参数要使用默认参数：不传 或 传`undefined`
    >  return x + y + ''
    >}
    >
    >// 剩余参数
    >function sum3 (x: number, ...items: number[]): string {
    >  return x + items.reduce((a, b) => a + b, 0) + ''
    >}
    >
    >
    >// 函数表达式
    >
    >// 类型推论
    >let mySum1 = function (x: number, y: number) { // 推断返回类型为 string
    >  return x + y + ''
    >}
    >
    >// 显式定义（不是类型推论）
    >let mySum2: (xx: number, yy: number) => string = function (x: number, y: number): string { // 定义的参数名和实现的函数参数名不用一致
    >  return x + y + ''
    >}
    >
    >// 接口（或 类型别名）
    >interface mySum {
    >  // 描述方法（没有属性名）
    >  (xx: number, yy: number): string   // 定义的参数名和实现的函数参数名不用一致
    >  // 还可以继续定义属性，成为 方法-对象 混合类型： a: string; b(): void
    >}
    >let mySum3: mySum  // 显式定义（不是类型推论）
    >mySum3 = function (x, y) { // 类型推论
    >// 或：mySum3 = function (x: number, y: number): string {    // 显式定义（不是类型推论）
    >  return x + y + ''
    >}
    >
    >// 内联类型注解
    >function identity<T>(arg: T): T {
    >    return arg;
    >}
    >let myIdentity: {<T>(arg: T): T} = identity;
    >```
    ></details>

    >重载签名、对象类型中的方法、`declare class` 的方法以及抽象方法都只写签名。普通函数的实现则要写函数体。

    - 支持：重载

        1. 优先从最前面的函数定义开始匹配，因此若多个函数定义有包含关系，则需优先把精确的定义写在前面。
        2. 调用者只能看到列出的重载签名。紧接在最后一个重载后面的**实现签名**负责检查函数体，不能用来匹配调用。
        3. 实现签名需要兼容每个重载。如果参数个数和返回类型都相同，只是输入有几种类型，通常可直接用联合类型。这样也能接收类型已经是联合的变量。

        ><details>
        ><summary>为字符串和数字提供重载签名</summary>
        >
        >```ts
        >// 函数声明
        >function reverse1(x: number): number;
        >function reverse1(x: string): string;
        >
        >function reverse1(x: number | string): number | string {
        >  if (typeof x === "number") {
        >    return Number(x.toString().split("").reverse().join(""));
        >  } else {
        >    return x.split("").reverse().join("");
        >  }
        >}
        >
        >
        >// 函数表达式
        >interface FuncType  {
        >  (a: number): number;
        >  (a: string): string;
        >};
        >
        >const a: FuncType = <T extends string | number>(a: T): T => a
        >```
        ></details>

        >编译后只保留一个函数体。若要对不同输入采取不同操作，由实现中的 JavaScript 条件分支负责。[官方手册：重载](https://www.typescriptlang.org/docs/handbook/2/functions.html#function-overloads)
10. 内置对象类型

    1. 浏览器环境

        浏览器项目可设 `"lib": ["ES2022", "DOM"]`。`ES2022` 声明 `Date`、`Promise` 等，`DOM` 声明 `document`、`HTMLElement`、`Window` 等。TS 6.0 起，`DOM` 已包含 `DOM.Iterable` 和 `DOM.AsyncIterable` 的声明。`lib` 只让编译器认识这些 API，旧浏览器缺的功能还得另补。[配置说明](https://www.typescriptlang.org/tsconfig/lib.html)

        ```ts
        const email = document.querySelector('input[name="email"]')
        // 带属性的选择器只推断为 Element | null。检查后才能安全读取输入框的值。
        if (email instanceof HTMLInputElement) {
          console.log(email.value)
        }
        ```

    2. Node.js 环境

        `process`、`Buffer` 的声明来自 `@types/node`。按 Node 主版本安装，e.g. Node.js 22 用 `npm install -D @types/node@22`。TS 6.0 起 `types` 默认是 `[]`，需要全局声明的项目还要设 `"types": ["node"]`。[TS 6.0 发布说明](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html#types-now-defaults-to-)

- 返回Promise类型

    `Promise<T>` 只约定兑现值。`.catch()` 的拒绝原因默认是 `any`，想先检查再用，写 `.catch((reason: unknown) => …)`。

    ><details>
    ><summary>Promise 的兑现值和拒绝原因</summary>
    >
    >```ts
    >function a(): Promise<number | string> {  // 兑现值可以是数字或字符串
    >  return new Promise((resolve, reject) => {
    >    const random = Math.random();
    >    if (random < 0.3) {
    >      resolve(1);               // number
    >    } else if (random < 0.6) {
    >      resolve("1");             // string
    >    } else {
    >      reject(false);            // 拒绝原因不受兑现值类型约束
    >    }
    >  });
    >}
    >
    >function b(): Promise<string> {
    >  return Promise.resolve(123);  // 报错，要求 string
    >}
    >
    >function c(): Promise<string> {
    >  return Promise.reject(123);   // 拒绝路径不会产生 string 兑现值
    >}
    >```
    ></details>

### 类

`const a: Animal = new Animal(...)` 里，前一个 `Animal` 是实例类型，后一个是构造函数。

1. 访问修饰符（Access Modifiers）

    规定类的属性或方法在类型检查中的访问权限。如果需要 JavaScript 运行时也强制私有性，可使用 `#age` 这样的私有字段。[官方手册：成员可见性](https://www.typescriptlang.org/docs/handbook/2/classes.html#member-visibility)

    1. `public`（默认）成员可以在类内外访问。
    2. `private` 成员可以在声明它的类中访问，包括通过该类的其他实例读取。类外和子类中直接用点语法访问会报错。

        >`private constructor` 允许类内部创建实例（例如静态工厂方法），禁止外部直接 `new` 或继承。
    3. `protected` 成员可在声明类及其子类内访问，例如子类方法中的 `this.sex`。类外通过实例直接访问会报错。

        ><details>
        ><summary><code>protected constructor</code> 允许类内部构造实例，也允许子类调用 <code>super()</code>。外部不能直接 <code>new</code> 基类。</summary>
        >
        >e.g.
        >
        >```ts
        >class Person {
        >  protected constructor () {}
        >}
        >
        >class Employee extends Person {
        >  constructor () {
        >    super()
        >  }
        >}
        >
        >let john = new Person()     // 报错，Person 的构造函数是 protected，外部不能直接调用
        >let howard = new Employee()
        >```
        ></details>

    ><details>
    ><summary>从类内、类外及子类访问成员</summary>
    >
    >```ts
    >class Animal {
    >  public constructor (name: string, age: number, sex: boolean) {
    >    this.name = name
    >    this.age = age // 类的只读属性在构造函数里初始化
    >    this.sex = sex
    >  }
    >
    >  public name: string
    >  // 开启 strictPropertyInitialization 后，非可选且类型不含 undefined 的普通字段需要初始化。
    >  private readonly age: number = 100   // 类的只读属性在声明时默认赋值
    >  protected sex: boolean
    >
    >  public getName (): string {
    >    return this.name
    >  }
    >
    >  private getAge (): number {
    >    return this.age
    >  }
    >
    >  protected getSex (): boolean {
    >    return this.sex
    >  }
    >}
    >
    >let a = new Animal('Jack', 5, true)
    >a.name = 'Tom'
    >console.log(a.age)               // 报错，private
    >console.log(a.sex)               // 报错，protected
    >console.log(a.getName())
    >console.log(a.getAge())          // 报错，private
    >console.log(a.getSex())          // 报错，protected
    >
    >class Cat extends Animal {
    >  constructor (name: string, age: number, sex: boolean) {
    >    super(name, age, sex)
    >
    >    console.log(this.name)
    >    console.log(this.age)        // 报错，private
    >    console.log(this.sex)
    >    console.log(super.getName())
    >    console.log(super.getAge())  // 报错，private
    >    console.log(super.getSex())
    >  }
    >}
    >
    >let b = new Cat('Jacky', 10, false)
    >b.name = 'Tomy'
    >console.log(b.age)               // 报错，private
    >console.log(b.sex)               // 报错，protected
    >console.log(b.getName())
    >console.log(b.getAge())          // 报错，private
    >console.log(b.getSex())          // 报错，protected
    >```
    ></details>

    - 参数属性

        在构造函数参数前加 `public`、`protected`、`private` 或 `readonly`，会同时声明并初始化同名实例属性。

        ><details>
        ><summary>用参数属性初始化实例</summary>
        >
        >```ts
        >// 两种写法都将构造参数保存为实例属性
        >
        >class A1 {
        >  private a: string
        >  protected readonly b: number
        >
        >  constructor (临时属性1: string, 临时属性2: number) {
        >    this.a = 临时属性1
        >    this.b = 临时属性2
        >  }
        >}
        >
        >class A2 {
        >  constructor (private a: string, protected readonly b: number) { }
        >}
        >```
        ></details>

    - 子类重写成员（override）

        1. 公有成员重写后仍须为 `public`。
        2. 基类的 `private` 成员只能在声明类内访问。子类不能重新声明同名成员。
        3. `protected` 可保持或放宽到 `public`。`override` 核对基类是否有该成员，`noImplicitOverride` 要求重写具体成员时显式标记。
2. `typeof 类名`

    取类构造函数的类型，包含静态成员、`prototype` 以及构造信息。对于有公开构造函数的具体类，这个类型可以直接作为 `new` 的目标。

    ><details>
    ><summary>区分 Greeter 实例与构造函数</summary>
    >
    >```ts
    >class Greeter {
    >  static staticGreeting = 'Hello, there'
    >  greeting: string = 'welcome'
    >
    >  greet () {
    >    return Greeter.staticGreeting
    >  }
    >}
    >
    >let greeter1: Greeter // 实例（实例属性/方法、类.prototype.属性/方法）
    >greeter1 = new Greeter()
    >console.log(greeter1.greet(), greeter1.greeting)
    >
    >let greeterMaker: typeof Greeter  // 类（静态属性/方法、`prototype`）
    >greeterMaker = Greeter
    >greeterMaker.staticGreeting = 'Hey there'
    >
    >let greeter2: Greeter
    >greeter2 = new greeterMaker()
    >console.log(greeter2.greet(), greeter2.greeting)
    >
    >type A = keyof typeof Greeter  // -> 'prototype' | 'staticGreeting'
    >type B = keyof Greeter         // -> 'greeting' | 'greet'
    >```
    ></details>
3. `abstract`

    抽象类、抽象方法。

    1. TS 禁止直接 `new` 一个抽象类，可用它作为基类或类型注解。
    2. 抽象类可以同时包含抽象成员和有实现的方法。

        抽象方法仅允许出现在抽象类中。
    3. 具体子类必须实现所有尚未实现的抽象成员。抽象子类可以留给后续的具体子类实现。

    >下面的 `Animal` 负责保存名字，并通过抽象方法 `sayHi` 让每种动物提供自己的问候语。

    ><details>
    ><summary>由具体子类实现抽象方法</summary>
    >
    >```ts
    >abstract class Animal {    // 抽象类
    >  public name: string
    >
    >  public constructor (name: string) {
    >    this.name = name
    >  }
    >
    >  public abstract sayHi (): void // 抽象方法
    >  public func () {}        // 抽象类中允许存在非抽象方法
    >}
    >
    >class Cat extends Animal {  // 具体子类，实现抽象方法
    >  public sayHi (): void {
    >    console.log(`Meow, My name is ${this.name}`)
    >  }
    >}
    >
    >let cat: Cat = new Cat('Tom')
    >cat.sayHi()
    >```
    ></details>
4. `implements`

    `class C implements I` 只检查实例是否符合接口，一般看公开成员。它不推断方法参数，也不补可选属性。要查构造函数或静态方法，用带 `new` 或静态成员的接口接收**类本身**，见前面的 `PointConstructor`。[官方手册：implements](https://www.typescriptlang.org/docs/handbook/2/classes.html#implements-clauses)

    ><details>
    ><summary>用 implements 检查类的实例成员</summary>
    >
    >```ts
    >interface Alarm {
    >  alert(num: number): void;  // 接口上的属性 被class实现必须是public
    >}
    >
    >interface Light {
    >  lightOn(str: string): boolean;
    >
    >  lightOff?(): void;
    >}
    >
    >class Car1 implements Light {
    >  public lightOn(str: string) {
    >    console.log("Car1 light on", str, this.x1, this.x2);
    >    return true;
    >  }
    >
    >  protected x1() {}
    >  private x2() {}
    >}
    >
    >class Car2 extends Car1 implements Alarm, Light {
    >  alert(num: number) {
    >    console.log("Car2 alert", num);
    >  }
    >
    >  public override lightOn(str: string) {
    >    console.log("Car2 light on", str, this.xx1, this.xx2);
    >    return true;
    >  }
    >
    >  lightOff() {
    >    console.log("Car2 light off");
    >  }
    >
    >  protected xx1() {}
    >  private xx2() {}
    >}
    >```
    ></details>

- 类型兼容性

    1. 比较实例类型时按实例成员的结构匹配。比较构造函数或静态成员，要使用 `typeof 类名`。
    2. 目标类型含 `private` 成员时，对应成员须来自同一份声明。`protected` 成员也要看继承关系。子类可以重写基类的 `protected` 方法，仍能赋给基类类型。无关的类各自声明同名的 `protected` 方法则不行。[官方手册：类的兼容性](https://www.typescriptlang.org/docs/handbook/type-compatibility.html#classes)

### 接口（Interfaces）

`interface` 列出对象要提供的成员。按结构检查时可以多给，直接写对象字面量还会查多余属性，方便发现拼错的配置项。[对象类型与多余属性检查](https://www.typescriptlang.org/docs/handbook/2/objects.html#excess-property-checks)

```ts
interface Alarm {
  alert(): void;
}

function testAlarm(alarm: Alarm) {
  alarm.alert();
}

const device = { alert() {}, lightOn() {} };
testAlarm(device);
// @ts-expect-error 直接传入的字面量中多了 Alarm 未声明的 lightOn
testAlarm({ alert() {}, lightOn() {} });
```

接口可以同时写属性、调用签名和索引签名。`[index: number]: string` 只管数字下标。还要 `length`、`map` 等成员，直接用 `string[]` 或 `readonly string[]`。

<details>
<summary>例：一个可以调用、也有属性和方法的计数器</summary>

```ts
interface Counter {
  (start: number): string;
  interval: number;
  reset(): void;
}

function getCounter(): Counter {
  let count = 0;
  function counter(start: number) {
    count += start;
    return String(count);
  }
  counter.interval = 123;
  counter.reset = () => { count = 0; };
  return counter;
}

const c = getCounter();
c(10);          // "10"
c.reset();
c.interval = 5;
```

</details>

- `interface B extends A` 要求 `B` 能赋给 `A`，同名属性也得兼容。可同时继承多个接口、类的实例类型或成员已知的对象别名。类用 `implements` 检查实例是否符合这些要求。
- 同一作用域的同名接口会合并。普通属性的类型和修饰符要一致，同名方法可重载。与同名类合并能补实例类型，方法仍要自己实现。[声明合并](https://www.typescriptlang.org/docs/handbook/declaration-merging.html#merging-interfaces)

```ts
type Named = { name: string };
interface Alarm { alert(): void }
interface LightableAlarm extends Alarm, Named { lightOn(): void }
interface LightableAlarm { lightOff(): void } // 给同一个接口补充成员

const deskAlarm: LightableAlarm = {
  name: "desk", alert() {}, lightOn() {}, lightOff() {},
};
```

<details>
<summary>例：接口继承带有私有成员的类</summary>

`Button` 从 `Control` 继承的 `state` 符合要求。另一个类自己声明的同名字段不行，来源不同。

```ts
class Control {
  private state = 0;
  isActive() { return this.state > 0; }
}
interface SelectableControl extends Control {
  select(): void;
}
class Button extends Control implements SelectableControl {
  select() {}
}

// @ts-expect-error 两个 state 来自不同的私有声明
class ImageControl implements SelectableControl {
  private state = 0;
  isActive() { return this.state > 0; }
  select() {}
}
```

</details>

### 类型别名（Type Alias）

`type` 给原始类型、对象、函数、元组、联合类型等起别名。同一作用域不能重复定义同名别名。`type Name = string` 后，两者仍能互相赋值。[类型别名与接口](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#differences-between-type-aliases-and-interfaces)

```ts
type Name = string;
type NameResolver = () => string;
type NameOrResolver = Name | NameResolver;

function getName(value: NameOrResolver): Name {
  return typeof value === "string" ? value : value();
}
```

别名可以在属性中递归引用自身。表示有限树或链表时，需要允许叶子或末尾节点结束。

```ts
type Tree<T> = { value: T; left?: Tree<T>; right?: Tree<T> };
type LinkedList<T> = { value: T; next: LinkedList<T> | null };

const names: LinkedList<string> = { value: "Lin", next: null };
```

`A & B` 要同时满足两边，`A`、`B` 也可以是接口。同名属性冲突时，交叉类型可能到赋值才报错，接口 `extends` 在继承处就检查。[接口继承与交叉类型](https://www.typescriptlang.org/docs/handbook/2/objects.html#interface-extension-vs-intersection)

```ts
interface Named { name: string }
type User = Named & { age: number };
type Bad = { id: string } & { id: number };
type BadId = Bad["id"]; // never，值须同时是 string 和 number
```

### 字面量类型

字符串、数字、布尔值和 bigint 的字面量可以直接用作类型。用 `|` 列出允许的取值，也可以让对象的某个字段标识不同分支。

```ts
type Easing = "ease-in" | "ease-out" | "ease-in-out";
type FontSize = 12 | 16 | 24;
type Result = { ok: true; value: string } | { ok: false; error: Error };

function getMessage(result: Result) {
  return result.ok ? result.value : result.error.message;
}
```

模板字面量类型可将前缀、后缀与已有联合类型组合。在多个位置插入联合类型时，结果包含每个位置取值的所有组合。[模板字面量类型](https://www.typescriptlang.org/docs/handbook/2/template-literal-types.html)

```ts
type Locale = "en" | "zh";
type Message = "welcome" | "footer";
type MessageID = `${Locale}_${Message}`;
// "en_welcome" | "en_footer" | "zh_welcome" | "zh_footer"
```

### 枚举（Enum）

普通 `enum` 同时产生类型和运行时对象。数字默认从 `0` 递增，也能手动指定数字或字符串。紧跟字符串或运行时计算结果的成员要显式赋值。[枚举](https://www.typescriptlang.org/docs/handbook/enums.html)

```ts
enum Level { Low, Normal = 3, High }
enum Direction { Up = "UP", Down = "DOWN" }

console.log(Level.Low, Level.Normal, Level.High); // 0 3 4
console.log(Level[4]);                           // "High"
console.log(Direction.Up);                      // "UP"
type LevelName = keyof typeof Level;            // "Low" | "Normal" | "High"
```

- 数字枚举能从名字查值，也能从值反查名字。值重复时反查到最后一个。`Object.keys(Level)` 包含名字和数字键（字符串形式）。字符串枚举只能从名字查值。
- `Read = 1 << 1` 编译时可算，`Random = Math.random()` 要等运行时。TS 5.0 起，含计算成员的枚举也能按成员收窄。[TS 5.0 枚举变更](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html#all-enums-are-union-enums)
- 数字枚举能赋给 `number`。反过来，数值常量枚举能拒绝未列出的数字字面量，却可能接受宽泛的 `number`。接口返回的状态码仍要校验范围。

```ts
enum Status { Ready, Waiting }
const ready: Status = Status.Ready;
// @ts-expect-error 这个数字枚举的成员值只有 0、1
const missing: Status = 3;

function isStatus(value: number): value is Status {
  return value === Status.Ready || value === Status.Waiting;
}
```

<details>
<summary>常数枚举、外部枚举、通过命名空间增加方法</summary>

- `const enum` 只允许编译期可计算的成员。`tsc` 默认内联成员访问并移除枚举声明。单独开启 `preserveConstEnums` 会保留本地枚举对象。开启 `isolatedModules` 或文末的 `verbatimModuleSyntax` 时，`tsc` 会保留本地枚举对象和成员访问。
- `declare enum` 描述外部已有的枚举对象。声明本身没有 JavaScript 产物，程序读取成员时需要有真实对象。
- `declare const enum` 可让消费者内联外部成员。启用 `isolatedModules` 或 `verbatimModuleSyntax` 时不能访问外部常数枚举成员。库公开这种声明还可能使编译时内联值与运行时依赖版本不一致。[常数枚举的跨项目限制](https://www.typescriptlang.org/docs/handbook/enums.html#const-enum-pitfalls)
- 在普通枚举之后声明同名 `namespace`，可向枚举对象增加方法。

```ts
export {} // 把当前文件标记为模块
enum Weekday { Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday }
namespace Weekday {
  export function isBusinessDay(day: Weekday) {
    return day !== Weekday.Saturday && day !== Weekday.Sunday;
  }
}
Weekday.isBusinessDay(Weekday.Monday); // true
```

</details>

前端项目也常用 `as const` 对象存放一组协议值。对象能直接在运行时遍历，用索引访问类型即可得到值的联合。

```ts
const Direction = { Up: "UP", Down: "DOWN" } as const;
type DirectionValue = (typeof Direction)[keyof typeof Direction]; // "UP" | "DOWN"
const initial: DirectionValue = "UP";
```

### 泛型（Generics）

`identity<T>(arg: T): T` 用同一个 `T` 把输入和输出连起来。可以自己指定 `T`，也可以让编译器从实参推断。[泛型](https://www.typescriptlang.org/docs/handbook/2/generics.html)

```ts
function identity<T>(arg: T): T { return arg; }

const title = identity("首页");             // "首页"
const count = identity<number>(1);         // number
const stringIdentity = identity<string>;   // (arg: string) => string
```

- 类型参数写在调用签名上，每次调用各选各的。写在接口名上，使用接口时就定了，之后共用。类型别名也能带参数，e.g. `LinkedList<T>`。

```ts
interface GenericCall { <T>(arg: T): T }
interface FixedCall<T> { (arg: T): T }

const anyIdentity: GenericCall = value => value;
const numberIdentity: FixedCall<number> = value => value;
anyIdentity("a");
anyIdentity(2);
numberIdentity(2);
```

<details>
<summary>例：同一类型参数出现多次时，显式选择要允许的元素类型</summary>

```ts
function combine<T, U>(first: T, second: U, rest: Array<T | U>): Array<T | U> {
  return [first, second, ...rest];
}
combine<string, number>("a", 2, ["aa", 22]);
combine<"a", 2>("a", 2, ["a", 2]);
// @ts-expect-error 推断到的元素类型是 "a" | 2，无法放入 "aa" 或 22
combine("a", 2, ["aa", 22]);
```

</details>

- `T extends { length: number }` 要求有数值型 `length`，`Page<T = string>` 给 `T` 设默认值。约束也能引用其他类型参数，下面让返回类型跟着属性名变。

```ts
type Page<T = string> = { items: T[]; total: number };
function getProperty<T, K extends keyof T>(obj: T, key: K): T[K] {
  return obj[key];
}
const settings = { theme: "dark", fontSize: 16 };
const size = getProperty(settings, "fontSize"); // number
// @ts-expect-error settings 没有 zoom 属性
getProperty(settings, "zoom");
```

- 类上的 `T` 供实例使用。不同 `T` 的实例共享静态成员，所以静态成员用不了这个 `T`。静态方法可以另声明自己的类型参数。

```ts
class Box<T> {
  constructor(readonly value: T) {}
  static of<U>(value: U) { return new Box(value); }
}
const countBox = Box.of(42); // Box<number>
```

- TS 5.0 的 `const` 类型参数能保留直接传入的对象或数组字面量，适合从选项列表推导允许值。变量类型已经拓宽就恢复不了。[const 类型参数](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html#const-type-parameters)

```ts
function options<const T extends readonly string[]>(values: T): T {
  return values;
}
const tabs = options(["home", "settings"]); // readonly ["home", "settings"]
type Tab = (typeof tabs)[number];           // "home" | "settings"
```

### 内置工具类型（Utility Types）

工具类型从已有类型推导出新类型，常用于给表单、请求参数、回调等建模。它们在编译后被擦除。[内置工具类型](https://www.typescriptlang.org/docs/handbook/utility-types.html)

**调整对象属性**

| 写法 | 用途 |
| --- | --- |
| `Partial<T>` | 将顶层属性改为可选，常用于表示局部更新。 |
| `Required<T>` | 去掉顶层属性的可选标记。 |
| `Readonly<T>` | 将顶层属性改为只读，不会冻结运行时对象。 |
| `Record<K, V>` | 把键 `K` 映射到值类型 `V`。有限键联合会逐个检查键是否齐全。 |
| `Pick<T, K>` | 选取 `T` 的指定属性，`K` 必须是 `T` 的键。 |
| `Omit<T, K>` | 移除指定键的类型信息，运行时对象仍保有原字段。 |

```ts
interface Todo { title: string; completed: boolean; description?: string }
type TodoPatch = Partial<Todo>;
type FullTodo = Required<Todo>;
type TodoPreview = Pick<Todo, "title" | "completed">;
type NewTodo = Omit<Todo, "completed">;

const patch: TodoPatch = { completed: true };
const labels: Record<"open" | "done", string> = { open: "进行中", done: "已完成" };
```

`Partial` 只改一层。`Partial<{ theme: { color: string } }>` 可省 `theme`，但提供 `theme` 就必须填 `color`。用映射类型可写成下面这样。

```ts
type MyPartial<T> = { [K in keyof T]?: T[K] };
type MyRequired<T> = { [K in keyof T]-?: T[K] };
type MyReadonly<T> = { readonly [K in keyof T]: T[K] };
```

**筛选联合成员**

`Extract<T, U>` 留下 `T` 中能赋给 `U` 的成员，`Exclude<T, U>` 去掉这些成员。`string` 不能赋给 `"done"`，所以 `Exclude<string, "done">` 仍是 `string`。`NonNullable<T>` 去掉 `null` 和 `undefined`。

```ts
type Result = { ok: true; data: string } | { ok: false; error: Error };
type Failure = Extract<Result, { ok: false }>; // { ok: false; error: Error }
type Pending = Exclude<"idle" | "busy" | "done", "done">; // "idle" | "busy"
type Present = NonNullable<string | null | undefined>;   // string
```

**从函数与构造函数提取类型**

`Parameters<F>` 取参数元组，`ReturnType<F>` 取返回类型。`F` 要有具体签名，不能只写 `Function`。有重载时取最后一个公开签名。

浏览器的 `window.setTimeout` 返回 `number`。要跨环境保存定时器句柄，用 `ReturnType<typeof setTimeout>`，跟着项目声明走。

```ts
function format(value: number, digits: number) { return value.toFixed(digits); }
type FormatArgs = Parameters<typeof format>; // [value: number, digits: number]
type Formatted = ReturnType<typeof format>;  // string
// @ts-expect-error Function 没有提取返回类型所需的调用签名
type Invalid = ReturnType<Function>;

class Point { constructor(public x: number, public y: number) {} }
type Coordinates = ConstructorParameters<typeof Point>; // [x: number, y: number]
type PointInstance = InstanceType<typeof Point>;        // Point
```

**异步结果与 this**

- `Awaited<T>` 像 `await` 一样逐层解开 Promise 和兼容的 thenable，联合类型逐项解开。`PromiseLike<T>` 只要求兼容的泛型 `then` 方法，`Promise<T>` 还要求标准 Promise 的其他成员。[Awaited](https://www.typescriptlang.org/docs/handbook/utility-types.html#awaitedtype)

```ts
type Loaded = Awaited<boolean | Promise<Promise<string>>>; // boolean | string
async function loadItems() { return [{ id: 1, title: "首页" }]; }
type Items = Awaited<ReturnType<typeof loadItems>>; // { id: number; title: string }[]
```

- `ThisParameterType<F>` 提取显式声明的 `this` 参数类型，未声明时得到 `unknown`。`OmitThisParameter<F>` 给出移除该参数后的调用签名。运行时要固定接收者，可用 `bind`。
- 对象字面量的上下文类型里加 `ThisType<T>`，方法里的 `this` 就按 `T` 检查。需开 `noImplicitThis`（含在 `strict` 中）。运行时仍看调用方式。

```ts
function toHex(this: number) { return this.toString(16); }
type Receiver = ThisParameterType<typeof toHex>; // number
const toHex15: OmitThisParameter<typeof toHex> = toHex.bind(15);
toHex15(); // "f"

type Methods = { increment(): void } & ThisType<{ count: number }>;
const methods: Methods = {
  increment() { this.count += 1; },
};
const counter = { count: 0, ...methods };
counter.increment();
```

**指定泛型的推断来源**

`NoInfer<T>`（TS 5.4）只检查，不参与推断。下面只从选项推断 `T`，避免把填错的默认值也算成合法选项。[NoInfer](https://www.typescriptlang.org/docs/handbook/utility-types.html#noinfertype)

```ts
function selectDefault<T extends string>(options: readonly T[], value: NoInfer<T>): T {
  if (!options.includes(value)) throw new Error("无效选项");
  return value;
}
selectDefault(["light", "dark"], "dark");
// @ts-expect-error "auto" 不在第一个参数给出的允许值中
selectDefault(["light", "dark"], "auto");
```

### 内置字符串操作类型

`Uppercase<S>`、`Lowercase<S>` 改整串大小写，`Capitalize<S>`、`Uncapitalize<S>` 只改首字符。标准库用 `intrinsic` 声明，编译器实现，不随区域设置变。运行时的字符串还得用 JS 方法改。[内置字符串操作类型](https://www.typescriptlang.org/docs/handbook/2/template-literal-types.html#intrinsic-string-manipulation-types)

```ts
type Greeting = "Hello, world" | "Hi";
type ShoutyGreeting = Uppercase<Greeting>;            // "HELLO, WORLD" | "HI"
type CacheKey<S extends string> = `ID-${Uppercase<S>}`;
type MainID = CacheKey<"my_app">;                     // "ID-MY_APP"
type EventName = `on${Capitalize<"click" | "focus">}`; // "onClick" | "onFocus"
```

---

## 语法

### 类型推论（Type Inference）

类型注解省略时，TS 可以根据初始值、候选元素和表达式所在的位置推断类型。[官方手册：类型推论](https://www.typescriptlang.org/docs/handbook/type-inference.html)

1. `let title = '首页'` 还能改，推成 `string`。换成 `const` 就保留 `'首页'`。对象可写属性、普通数组元素通常也会拓宽。
2. 多个候选取能容纳所有元素的类型。e.g. `[1, 2, 'guest']` 推成 `(number | string)[]`。
3. 上下文类型。表达式所在的位置可以提供预期类型，例如事件回调的参数来自 `addEventListener` 的签名。

    ```ts
    document.addEventListener('keydown', event => {
      console.log(event.key); // event 推断为 KeyboardEvent
    });
    ```

`noImplicitAny` 会拦下没标类型又缺上下文的普通函数参数。局部变量可以先声明再推断，e.g. `let value; value = 'ok'; value.toUpperCase();` 能通过。[官方说明：后续赋值对类型推断的影响](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-2-1.html#improved-any-inference)

### 类型断言（Type Assertion）

`值 as 类型` 只改编译器的判断，运行时值不变。`.ts` 也可写 `<类型>值`，`.tsx` 为避免和 JSX 混淆，写 `as`。[官方手册：类型断言](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#type-assertions)

- 两个类型差太远，直接断言通常会报错。`as unknown as T` 能绕过检查，运行时仍可能出错。

    ```ts
    const numericId = 42;
    // @ts-expect-error number 和 string 没有足够重叠
    const wrong = numericId as string;
    const forced = numericId as unknown as string; // 静态类型是 string，实际值仍是 42
    ```

- `const` 断言（const assertions）

    `as const` 保留字面量类型，对象字面量的属性变只读，数组字面量变只读元组。它不冻结对象，属性引用的外部可变数组仍能改。[官方说明：const 断言](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-4.html#const-assertions)

    ><details>
    ><summary>观察 as const 对对象和数组的推断</summary>
    >
    >```ts
    >const x1 = 'x1';        // -> 'x1'
    >let x2 = 'x2';          // -> string
    >let x3 = 'x3' as const; // -> 'x3'
    >
    >const obj1 = { key: 'value' }           // -> { key: string }
    >const obj2 = { key: 'value' } as const  // -> { readonly key: 'value' }
    >
    >const arr1 = [1,2,3]            // -> number[]
    >const arr2 = [1,2,3] as const   // -> readonly [1,2,3]
    >```
    ></details>

### `satisfies`（类型校验）

TS 4.9+ 可用 `表达式 satisfies 目标类型` 检查配置。下面直接写对象字面量，`Record<Page, string>` 规定必须有哪些键、值是什么类型，漏写或多写键都会报错。`satisfies` 检查是否符合约定，`as const` 让路径保留字面量类型。去掉 `as const`，这里的 `routes.home` 就是 `string`。[官方说明：satisfies](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html#the-satisfies-operator)

```ts
type Page = 'home' | 'help';
const routes = {
  home: '/',
  help: '/help',
} as const satisfies Record<Page, string>;

type HomePath = typeof routes.home; // -> '/'
```

### 类型保护/类型守卫（Type Guards）

条件、赋值、提前返回都能让 TS 排除一些可能的类型。TS 能看懂的运行时检查就叫类型守卫。[官方手册：类型收窄](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)

1. 类型判断

    `typeof 变量 === 'string'` 等。`typeof null` 也等于 `'object'`，访问可能为 `null` 的对象前要单独排除 `null`。

    ><details>
    ><summary>用 typeof 区分字符串和数字</summary>
    >
    >```ts
    >function test(input: string | number) {
    >  if (typeof input === 'string') {
    >    // 这里 input 的类型「收紧」为 string
    >  } else {
    >    // 这里 input 的类型「收紧」为 number
    >  }
    >  // 这里 input 仅能访问此联合类型的所有类型里共有的属性/方法
    >}
    >```
    ></details>
2. 实例判断

    `变量 instanceof 构造函数` 检查原型链。右侧需要运行时存在的值，`interface` 会在编译时擦除。

    ><details>
    ><summary>用 instanceof 区分两个类的实例</summary>
    >
    >```ts
    >class Foo { foo = 1; }
    >class Bar { bar = 2; }
    >
    >function test(input: Foo | Bar) {
    >  if (input instanceof Foo) {
    >    // 这里 input 的类型「收紧」为 Foo
    >  } else {
    >    // 这里 input 的类型「收紧」为 Bar
    >  }
    >  // 这里 input 仅能访问此联合类型的所有类型里共有的属性/方法
    >}
    >```
    ></details>
3. 属性判断

    `属性名 in 对象` 检查对象及其原型链。某个成员若将该属性声明为可选，它可能同时出现在两个分支。

    ><details>
    ><summary>用 in 检查成员是否存在</summary>
    >
    >```ts
    >interface Foo {
    >  foo: string;
    >}
    >
    >interface Bar {
    >  bar: string;
    >}
    >
    >function test(input: Foo | Bar) {
    >  if ('foo' in input) {
    >    // 这里 input 的类型「收紧」为 Foo
    >  } else {
    >    // 这里 input 的类型「收紧」为 Bar
    >  }
    >  // 这里 input 仅能访问此联合类型的所有类型里共有的属性/方法
    >}
    >```
    ></details>
4. 字面量相等判断

    `变量 === 字面量` 或 `变量 !== 字面量`。

    ><details>
    ><summary>用字面量比较排除一个成员</summary>
    >
    >```ts
    >type Foo = 'foo' | 'bar' | 'unknown';
    >
    >function test(input: Foo) {
    >  if (input !== 'unknown') {
    >    // 这里 input 的类型「收紧」为 'foo' | 'bar'
    >  } else {
    >    // 这里 input 的类型「收紧」为 'unknown'
    >  }
    >  // 这里 input 仅能访问此联合类型的所有类型里共有的属性/方法
    >}
    >```
    ></details>

5. 自定义类型保护

    `参数名 is 类型` 要保证两头都对。返回 `true` 时属于该类型，返回 `false` 时能排除它。显式谓词写错，编译器也会信。

    ```ts
    interface Fish { swim(): void }
    interface Bird { fly(): void }

    function isFish(pet: Fish | Bird): pet is Fish {
      return 'swim' in pet && typeof pet.swim === 'function';
    }

    function move(pet: Fish | Bird) {
      if (isFish(pet)) {
        pet.swim();
      } else {
        pet.fly();
      }
    }
    ```

    TS 5.5 起，简单守卫能自动推断类型谓词。别写返回类型，别改参数，只留一个明确的 `return`，返回能区分类型的布尔条件。[官方说明：推断类型谓词](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-5.html#inferred-type-predicates)

    ```ts
    const isString = (input: unknown) => typeof input === 'string';
    const names = ['Ada', null, 'Lin'].filter(isString); // -> string[]
    const scores = [0, undefined, 8].filter(n => n !== undefined); // -> number[]，保留 0
    ```

    对校验失败就抛错的函数，可以写 `asserts 参数名 is 类型`。调用正常返回后，后面的语句就能使用收窄后的类型。

    ```ts
    function assertInput(el: Element | null): asserts el is HTMLInputElement {
      if (!(el instanceof HTMLInputElement)) throw new Error('找不到输入框');
    }

    const el = document.querySelector('#search');
    assertInput(el);
    console.log(el.value); // el 是 HTMLInputElement，el.value 是 string
    ```

### 联合类型（Union Types）

`A | B` 满足任一就行，也可以都满足。收窄前，只能做两边都允许的操作。赋值和类型守卫都能收窄。

```ts
function getLength(value: string | number) {
  return typeof value === 'string' ? value.length : String(value).length;
}

let id: string | number = 42;
id.toFixed();           // 这里是 number
id = 'guest';
id.toUpperCase();       // 这里是 string，声明类型仍允许以后赋 number
```

- 可辨识联合（Discriminated Unions）

    各车型用同一个属性、不同字面量区分。`switch` 按它分支，剩下的值赋给 `never`。以后新增车型却漏写分支，这行就会报错。

    ><details>
    ><summary>按车型分支并检查是否遗漏</summary>
    >
    >```ts
    >// 可辨识：vType
    >interface Motorcycle {
    >  vType: "motorcycle"; // discriminant
    >  make: number; // year
    >}
    >
    >interface Car {
    >  vType: "car"; // discriminant
    >  transmission: 200 | 300;
    >}
    >
    >interface Truck {
    >  vType: "truck"; // discriminant
    >  capacity: number; // in tons
    >}
    >
    >// 联合类型
    >type Vehicle = Motorcycle | Car | Truck;
    >
    >function evaluatePrice(vehicle: Vehicle) {
    >  // 类型保护
    >  switch (vehicle.vType) {
    >    case "car":
    >      return vehicle.transmission * Math.PI;
    >    case "truck":
    >      return vehicle.capacity * Math.PI;
    >    case "motorcycle":
    >      return vehicle.make * Math.PI;
    >    default:
    >      const invalidVehicle: never = vehicle;
    >      throw new Error(`Unknown vehicle: ${invalidVehicle}`);
    >  }
    >}
    >```
    ></details>

> 多行书写联合类型时，第一个成员前也可以添加 `|`，例如 `type Id = | number | string;`。

### 交叉类型（Intersection Types）

`A & B` 表示一个值必须同时满足 `A` 和 `B` 的要求。

1. 没有值能同时满足 `number` 和 `string`，因此 `number & string` 为 `never`。
2. 对象类型取交叉，要同时满足各自的属性要求。只在一边出现的可选属性仍可省略。

    ><details>
    ><summary>交叉类型对对象成员的要求</summary>
    >
    >```ts
    >interface A {
    >  a: number;
    >}
    >interface B {
    >  b: string;
    >}
    >type C = {
    >  c: boolean;
    >};
    >
    >const aa: A & B & C & { d: number } = {
    >  a: 1,
    >  b: "",
    >  c: false,
    >  d: 1,
    >};
    >```
    ></details>

3. 对联合类型取交叉，可以留下两者共有的成员。例如 `type X = string & (1 | '2' | true)` 得到 `'2'`。
4. 同名属性要同时满足两边。JS 对象展开时后面会覆盖前面，交叉类型没有这个规则。

    ```ts
    type Item = { id: number } & { id: string }
    type Id = Item['id'] // id 的类型为 never，Item 本身没有化简为 never

    type Shape = { kind: 'circle' } & { kind: 'square' }
    // 用于区分成员的 kind 取值互斥，整个 Shape 化简为 never
    ```

### `表达式!`

开启 `strictNullChecks` 后，后缀 `!` 只从类型中去掉 `null` 和 `undefined`。`document.querySelector('#save')!.classList` 找不到元素仍会抛错。可能缺失时用条件判断或可选链。

```ts
const button = document.querySelector('#save');
button?.classList.add('ready'); // 找不到按钮就跳过
if (button) {
  button.addEventListener('click', () => console.log('保存'));
}
```

### `typeof 值`

JS 表达式里的 `typeof value` 返回字符串（e.g. `'string'`）。TS 类型位置上的 `typeof` 取变量或属性的类型，e.g. `ReturnType<typeof fn>` 取 `fn` 的返回类型。[官方手册：typeof 类型运算符](https://www.typescriptlang.org/docs/handbook/2/typeof-types.html)

><details>
><summary>查询函数、类和字面量的类型</summary>
>
>```ts
>function foo(x: number): Array<number> {
>  return [x];
>}
>type F = typeof foo; // -> (x: number) => number[]
>
>
>class A {
>  a = '';
>  constructor() {
>    console.log("I'm A");
>  }
>}
>
>const a: A = { a: "" };
>
>type A2 = A;        // -> A的实例类型
>type A3 = typeof a; // -> a的类型（ === A的实例类型）
>type A4 = typeof A; // -> 类 A 的构造函数及静态成员的类型
>
>let a1: A2 = { a: "" };
>
>let a2: A3 = { a: "" };
>
>let a3: A4 = A;
>
>let a4: A4 = class B extends A {
>  constructor() {
>    super();
>    console.log("I'm B");
>  }
>};
>
>new a3(); // => I'm A
>new a4(); // => I'm A I'm B
>```
>
>```ts
>const foo1 = 'Hello World';
>let bar1: typeof foo1;
>// bar1 仅能被赋值 'Hello World'
>bar1 = 'Hello World';      // ok
>// @ts-expect-error 只接受特定字面量
>bar1 = 'anything else';
>
>
>let foo2 = 'Hello World';
>let bar2: typeof foo2;
>bar2 = 'anything else';    // ok
>
>
>let foo3 = 'Hello World' as const
>let bar3: typeof foo3;
>// bar3 仅能被赋值 'Hello World'
>bar3 = 'Hello World';      // ok
>// @ts-expect-error 只接受特定字面量
>bar3 = 'anything else';
>```
></details>

### `keyof 数据类型`（索引类型查询）

`keyof T` 取可用的键（`string`、`number` 或 `symbol`）。`keyof (A | B)` 只取双方共有的键。[官方手册：keyof](https://www.typescriptlang.org/docs/handbook/2/keyof-types.html)

<details>
<summary>查询对象、数组与索引签名的键</summary>

```ts
interface Person {
  name: string;
  age: number;
  location?: string;
}

type K1 = keyof Person;                        // -> "name" | "age" | "location"
type K2 = keyof Person[];                      // -> number | "length" | "push" | "pop" | "concat" | ...
type K3 = keyof { [任意名: string]: Person };   // -> string | number （JS 会将数字属性键转为字符串，obj[0] 与 obj["0"] 等价）

const a = { 'b': 1, 'c': '2', 3: 3, '4': 4 };
type K4 = keyof typeof a;                      // -> 'b' | 'c' | 3 | '4'
```

- 用 `T[keyof T]` 获取对象各属性值类型的联合。对于 `as const` 声明的配置对象，可以直接派生值的字面量联合。

    ```ts
    const obj1 = {
      key1: "value1",
      key2: "value2"
    } as const;                 // 关键，若不加`as const`，则 Obj1Values1和Obj1Values2 -> string

    interface Interface1 {
      key1: "value1";
      key2: "value2";
    }

    class Class1 {
      key1 = "value1" as const; // 关键，若不加`as const`，则 Class1Values -> string
      key2 = "value2" as const;
    }


    type ValueOf<T> = T[keyof T];
    type Obj1Values1 = ValueOf<typeof obj1>;                // -> "value1" | "value2"

    type Obj1Values2 = (typeof obj1)[keyof (typeof obj1)];  // -> "value1" | "value2"

    type Interface1Values = Interface1[keyof Interface1]    // -> "value1" | "value2"

    type Class1Values = Class1[keyof Class1]                // -> "value1" | "value2"

    ```
</details>

### `类型[键名]`（索引访问类型）

在类型位置，用 `T[K]` 查询键 `K` 对应的属性值类型。键也可以是联合类型，查询结果是各属性类型的联合。[官方手册：索引访问类型](https://www.typescriptlang.org/docs/handbook/2/indexed-access-types.html)

1. `Person["name"]` 取出属性 `name` 的值类型。
2. `数组类型[number]` 取出元素类型，对元组可得到各位置元素类型的联合。
3. `{ [key: string]: V }[string]` 得到字符串索引签名的值类型 `V`。

注意区分**查询类型**和**读取值**。即使开启 `noUncheckedIndexedAccess`，类型 `string[][number]` 仍是 `string`。对 `const names: string[] = []` 读取 `names[0]`，推断结果才是 `string | undefined`。

><details>
><summary>从属性、方法和数组中提取类型</summary>
>
>```ts
>interface Person {
>  name: string;
>  age: number;
>  location: string;
>}
>type P1 = Person["name"];          // -> string
>type P2 = Person["name" | "age"];  // -> string | number
>
>type P3 = string["charAt"];        // -> (pos: number) => string
>type P4 = string[]["push"];        // -> (...items: string[]) => number
>type P5 = string[][0];             // -> string
>
>type A = [...{a: string; b: number;}[], boolean]
>type B = A[number]                 // -> boolean | {a: string; b: number;}
>```
></details>

<details>
<summary>从已有响应类型挑选页面所需的部分属性</summary>

```ts
interface TaskResponse {
  stTask: {
    uId: number;
    uType: number;
    uState: number;
    strRewardId: string;
    stNormal: { stRewardProgress: { vctNode: number[]; total: number } };
  };
}

type Task = TaskResponse['stTask'];
type Progress = Task['stNormal']['stRewardProgress'];
type TaskView = Pick<Task, 'uId' | 'uType' | 'uState' | 'strRewardId'> & {
  stNormal: { stRewardProgress: Pick<Progress, 'vctNode'> };
};

const data: { stTask: TaskView } = {
  stTask: {
    uId: 0, uType: 0, uState: 0, strRewardId: '',
    stNormal: { stRewardProgress: { vctNode: [] } },
  },
};
```
</details>

### `in`

`[P in K]` 按 `K` 的每个成员生成属性，`[P in keyof T]` 就是遍历 `T` 的键。运行时写 `'key' in obj` 才是查属性在不在。

```ts
type Keys = 'a' | 'b';
type Flags = { [P in Keys]: boolean }; // -> { a: boolean; b: boolean }

enum Direction { Up, Down }
type ByValue = { [P in Direction]: boolean };              // 键为 0 和 1
type ByName = { [P in keyof typeof Direction]: boolean };  // 键为 'Up' 和 'Down'
```

TS 4.1+ 可用 `as` 重命名映射后的键。把键映射为 `never`，该键就会从结果中移除。[官方手册：映射类型](https://www.typescriptlang.org/docs/handbook/2/mapped-types.html#key-remapping-via-as)

```ts
type PublicFields<T> = {
  [P in keyof T as P extends `_${string}` ? never : P]: T[P];
};
type Card = PublicFields<{ title: string; _cache: number }>; // -> { title: string }
```

### 装饰器（Decorators）

`@表达式` 要算出一个装饰器函数。TS 有两套调用约定，先看项目是否开了 `experimentalDecorators`。[TS 5.0 装饰器说明](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html#decorators) · [旧版实验性装饰器手册](https://www.typescriptlang.org/docs/handbook/decorators.html)

| | TS 5.0+ 的标准提案语义 | 旧版实验性语义 |
| --- | --- | --- |
| 配置 | `experimentalDecorators` 关闭或省略 | `experimentalDecorators: true` |
| 适用位置 | 类、方法、字段、getter/setter、`accessor` | 类、方法、属性、访问器以及构造函数或方法的参数 |
| 方法装饰器收到的参数 | 原方法和 `context`，例如 `context.name` | `target`、属性键和属性描述符 |
| 元数据选项 | 不支持 `emitDecoratorMetadata` | 可配合 `emitDecoratorMetadata` 发出类型元数据 |

下面是标准提案语义的方法装饰器。装饰器在定义类时执行，返回的新函数在调用方法时执行。

```ts
function trimResult<This>(
  method: (this: This) => string,
  _context: ClassMethodDecoratorContext<This, (this: This) => string>,
) {
  return function (this: This) {
    return method.call(this).trim();
  };
}

class Page {
  @trimResult
  title() { return ' 首页 '; }
}

new Page().title(); // -> '首页'
```

同一处叠写 `@f()`、`@g()`，先从上往下求值（`f()` → `g()`），再从下往上调用返回的装饰器（`g` → `f`）。

### `readonly`

`readonly` 可标属性、数组和元组。类里只有 getter 的属性自动只读。构造函数可写 `public readonly id: string`，普通函数则在参数类型里标只读。

```ts
interface Config {
  readonly options: { pageSize: number };
}

function total(scores: readonly number[]) {
  // scores.push(0); // 报错，readonly number[] 没有 push 方法
  return scores.reduce((sum, score) => sum + score, 0);
}

const config: Config = { options: { pageSize: 20 } };
config.options.pageSize = 50; // 属性 options 的引用只读，内部 pageSize 仍可写
```

`Readonly<T>`、`ReadonlyArray<T>` 只做静态检查。运行时想浅冻结对象，用 `Object.freeze`。

### 映射修饰符（mapping modifiers）`+`、`-`

在 `readonly` 或 `?` 前加 `-` 表示去掉该修饰符，加 `+` 表示添加。`+` 可以省略，e.g. `+?` 和 `?` 都把属性改为可选。

```ts
// 去掉只读标记
type CreateMutable<Type> = {
  -readonly [Property in keyof Type]: Type[Property];
};

// 去掉可选标记
type Concrete<Type> = {
  [Property in keyof Type]-?: Type[Property];
};
```

### `this`

1. 返回类型 `this` 表示调用者的具体实例类型，子类也能保留自己的类型，常用于链式调用。
2. 函数参数列表开头可以写 `this: 类型`，显式约束函数的调用接收者。这个参数在生成 JS 时会被擦除。箭头函数捕获外层 `this`。

```ts
class Counter {
  value = 0;
  increment(): this {
    this.value += 1;
    return this;
  }
}
class Resettable extends Counter {
  reset() { this.value = 0; }
}
new Resettable().increment().reset();

function readValue(this: HTMLInputElement) {
  return this.value;
}
const input = document.createElement('input');
readValue.call(input);
```

### `类型1 extends 类型2 ? 类型3 : 类型4`（条件类型）

`类型1` 能赋给 `类型2` 就取 `类型3`，否则取 `类型4`。`T extends U` 中，裸类型参数 `T` 遇到联合类型会逐项判断再合并。要整体判断，写 `[T] extends [U]`。[官方手册：条件类型](https://www.typescriptlang.org/docs/handbook/2/conditional-types.html#distributive-conditional-types)

><details>
><summary>比较联合类型逐项判断与整体判断</summary>
>
>```ts
>type Type1 = number | boolean;
>
>type W<T> = T extends Type1 ? "yes" : string;
>
>type W1 = W<number>;                               // -> 'yes'
>type W2 = W<1>;                                    // -> 'yes'
>type W3 = W<W1>;                                   // -> string
>type W4 = W<number | boolean | string>;            // -> 'yes' | string，简化为 string
>
>type OnlyNumbers<T> = T extends number ? T : never;
>type Part = OnlyNumbers<1 | 'x'>;                  // -> 1
>type AllNumbers<T> = [T] extends [number] ? true : false;
>type Whole = AllNumbers<1 | 'x'>;                  // -> false
>
>
>class A {
>  a = 0;
>}
>interface B extends A {
>  b: string;
>}
>interface C extends B {
>  c: boolean;
>}
>
>type Z<T> = T extends B ? "B+" : Type1;
>type Z1a = Z<A>;                                   // -> Type1
>type Z1c = Z<C>;                                   // -> 'B+'
>type Z2 = Z<{ a: 1; b: "" }>;                      // -> 'B+'
>type Z3 = Z<{ a: "1"; b: "" }>;                    // -> Type1
>
>
>type Type2 = { a: number; b: string };
>
>type X<T> = T extends Type2 ? true : false;
>
>type X1 = X<{ a: number }>;                        // -> false
>type X2 = X<{ a: number; b: string }>;             // -> true
>type X3 = X<{ a: number; b: string; c: number }>;  // -> true
>```
></details>

<details>
<summary><code>extends</code>关键字含义总结</summary>

1. 表示继承/拓展的含义

    1. `class` `extends` `class/abstract class`
    2. `interface` 可扩展具有静态已知成员的对象类型，例如其他接口、类的实例类型或对象类型别名
2. 表示约束的含义

    泛型约束`<类型名 extends 数据类型>`
3. 在条件类型中判断可赋值性

    条件类型`类型1 extends 类型2 ? 类型3 : 类型4`（可以有`infer`）
</details>

### `infer`

`infer` 在条件类型的 `extends` 匹配模式中声明待推断的类型变量。匹配成功时，可在 `?` 分支引用它。

><details>
><summary>推断函数参数和数组元素的类型</summary>
>
>```ts
>// 整句表示为：若`T`能赋值给 `(arg: infer P) => unknown`，则结果是`(arg: infer P) => unknown`类型中的参数`P`，否则返回为`T`
>type ParamType<T> = T extends (arg: infer P) => unknown ? P : T;
>
>
>interface User {
>  name: string;
>  age: number;
>}
>
>type Func = (user: User) => void;
>
>type Param = ParamType<Func>; // Param = User
>type AA = ParamType<string>; // string
>```
>
>```ts
>// 获取数组的项值类型
>type ElementOfArray<ArrayType extends readonly unknown[]> = ArrayType extends readonly (infer ElementType)[] ? ElementType : never;
>```
></details>

### `...`展开类型

在元组类型中，`...` 可以展开数组或元组类型，也可以和 `infer` 配合匹配元组的开头或末尾。

1. 元组

    ```ts
    type A = [number, ...string[]]  // 元组第一项是number，后面项是string（后面可为空）

    const a: A = [1, 's']
    const b: A = [1]
    ```
2. 元组 + 类型变量/泛型变量

    ```ts
    type MyConcat<T extends readonly unknown[], U extends readonly unknown[]> = [...T, ...U]

    type result = MyConcat<[1, 2], [3, 4]>  // -> [1, 2, 3, 4]
    ```
3. 元组 + 类型变量/泛型变量 + `infer`

    ```ts
    // 匹配已知非空的元组，支持 as const 推断的只读元组
    type FirstOfArray<T extends readonly unknown[]> = T extends readonly [infer L, ...unknown[]] ? L : never
    type result1 = FirstOfArray<[1, 2, 3]>   // -> 1


    // 匹配元组尾项。普通数组可能为空，无法保证有尾项
    type LastOfArray<T extends readonly unknown[]> = T extends readonly [...unknown[], infer R] ? R : never
    type result2 = LastOfArray<[1, 2, 3]>   // -> 3
    ```

### `///`（三斜线指令，triple-slash directives）

三斜线指令写在文件顶部，前面可以有注释或其他三斜线指令。出现在语句或声明之后时，它只是普通注释。

| 指令 | 用途 |
| --- | --- |
| `/// <reference path="./globals.d.ts" />` | 按路径纳入另一个文件，常见于旧式全局声明 |
| `/// <reference types="node" />` | 引用已安装的类型包，例如 `@types/node` |
| `/// <reference lib="es2018.promise" />` | 引入指定的内置库声明，例如 `Promise.prototype.finally` |

源码依赖用 `import`，环境声明在 `tsconfig.json` 选 `lib`。`amd-module`、`amd-dependency`、`no-default-lib` 常见于旧代码，TS 7.0 已移除 AMD 输出。[三斜线指令](https://www.typescriptlang.org/docs/handbook/triple-slash-directives.html) · [TypeScript 7.0 发布说明](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/)

### `namespace`（命名空间）

命名空间能嵌套，同一作用域内同名会合并。`命名空间.成员` 只能访问已导出的成员。下例的 `format` 让 `Labels` 生成运行时对象，`type Id` 和参数注解会擦除。

```ts
export {} // 把当前文件标记为模块
namespace Labels {
  export type Id = number;
  const prefix = "item";
  export function format(id: Id) {
    return `${prefix}-${id}`;
  }
}

Labels.format(3); // "item-3"
// Labels.prefix; // 类型错误，prefix 仅在命名空间内部可见
```

#### 命名空间和模块的区别

脚本顶层的 `namespace` 可成为全局名字，常见于全局库声明。开启 `isolatedModules` 或文末的 `verbatimModuleSyntax` 后，含运行时代码的命名空间要写在模块中，所以示例开头加了 `export {}`。这里的 `export function format` 只把方法挂到 `Labels` 上。要给其他模块导入，需再写 `export namespace Labels`。前端应用通常用 ES 模块拆文件，动态 `import()` 按需加载。[命名空间与模块](https://www.typescriptlang.org/docs/handbook/namespaces-and-modules.html)

### 模块化

顶层有 `import` 或 `export` 就有模块作用域，空的 `export {}` 也算。其余文件看 `moduleDetection`、模块模式和后缀等。设为 `"force"` 后，所有非声明源文件都当模块，避免脚本顶层名字与其他全局声明冲突。[模块](https://www.typescriptlang.org/docs/handbook/2/modules.html) · [moduleDetection](https://www.typescriptlang.org/tsconfig/moduleDetection.html)

* `import type`、`export type` 整句擦除。`class` 只当类型用时可写 `import type`。要 `new` 或 `instanceof`，就得导入运行时的类。

```ts
// user.ts
export interface User { id: number }
export const guest: User = { id: 0 };
```

```ts
// main.ts，与 user.ts 同目录
import { guest, type User } from "./user.js";

const current: User = guest; // 生成的 JS 保留 guest 导入
console.log(current.id);
```

* **谁加载 JS，配置就跟谁走。**
  * 打包器处理浏览器项目，可用 `module: "ESNext"`、`moduleResolution: "Bundler"`。
  * Node.js 直接加载 `tsc` 输出，两项都用 `"NodeNext"`。在 `package.json` 设 `"type": "module"` 或用 `.mts` 标记 ESM。
  * Node 原生 ESM 的相对导入要带扩展名。上例写输出路径 `./user.js`，TS 检查时能找到 `user.ts`。`paths` 不会改写输出路径。[模块解析与扩展名替换](https://www.typescriptlang.org/docs/handbook/modules/reference.html#file-extension-substitution) · [按宿主选择编译选项](https://www.typescriptlang.org/docs/handbook/modules/guides/choosing-compiler-options.html)

* **CommonJS** 用 `module.exports = value` 导出整个值，声明文件就写 `export = value`，TS 用 `import value = require("包名")` 导入。声明写准了，才能检查参数、给出补全。[CommonJS 与 ES 模块互操作](https://www.typescriptlang.org/docs/handbook/modules/appendices/esm-cjs-interop.html)

### `名字.d.ts`（声明文件）

声明文件描述环境或 JS 库**已经提供**的类型、变量、函数、类和枚举。它不会创建运行时对象。[声明文件入门](https://www.typescriptlang.org/docs/handbook/declaration-files/introduction.html)

| 需要描述的内容 | 写法 |
| --- | --- |
| 全局值 | `declare const BUILD_ID: string`；可重新赋值的绑定可用 `declare let` |
| 全局函数 | `declare function render(id: string): void`；有多个调用签名时可写重载 |
| 类与枚举 | `declare class Player { play(): void }`、`declare enum Mode { Read, Write }` |
| 接口与别名 | `interface Options { debug?: boolean }`、`type Id = string` |
| 带成员的全局对象 | `declare namespace SDK { function init(): void }` |
| 自己的模块 | 在声明文件顶层用 `export` 描述实际导出的类型和值 |

**给 `window` 补类型**。另一个脚本可能设置 `window.buildId`，在模块形式的 `.d.ts` 里用 `declare global` 扩展 `Window`。属性加 `?`，提醒调用方可能还没设值。

```ts
// globals.d.ts
export {};

declare global {
  interface Window {
    buildId?: string;
  }
}
```

全局脚本形式的 `.d.ts` 可直接写 `interface Window { buildId?: string }`。两种写法都得让项目读到文件，e.g. 放进 `include` 覆盖的 `src/`。[全局扩充](https://www.typescriptlang.org/docs/handbook/declaration-merging.html#global-augmentation)

**描述模块或静态资源。** 下面假设打包器将 JPG 的默认导出处理成 URL 字符串。在一个按脚本处理、没有顶层导入导出的 `.d.ts` 中，可以这样描述这一约定：

```ts
// assets.d.ts
declare module "*.jpg" {
  const url: string;
  export default url;
}
```

同样写 `declare module "包名" { … }`，放进模块文件就是给已有模块补成员（**模块扩充**）。声明只管类型，加载静态资源还得靠打包器。[环境模块与模块扩充](https://www.typescriptlang.org/docs/handbook/modules/reference.html#ambient-modules)

**找类型声明**。先看包的 `package.json` 里有没有 `types` 或通过 `exports` 暴露类型，缺了再找 `@types/包名`。TS 6.0 起 `compilerOptions.types` 默认 `[]`。Node 项目要用 `process` 等全局名字，装 `@types/node` 并把 `"node"` 写进 `types`。普通模块导入仍按模块解析规则查找。[发布声明文件](https://www.typescriptlang.org/docs/handbook/declaration-files/publishing.html) · [TS 6.0 的 types 默认值](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#types-now-defaults-to)

### 协变与逆变

`HTMLButtonElement` 能赋给 `HTMLElement`，记作 `B → A`。套一层 `F` 再看赋值方向。

- **协变**，`F<B> → F<A>`。
- **逆变**，`F<A> → F<B>`。
- **双变**，两个方向都行。
- **不变**，单凭 `B → A` 推不出任一方向。

能处理任意元素的函数当然能处理按钮，反过来就不行。`strictFunctionTypes` 下，普通函数的参数逆变，返回值通常协变。方法、构造器声明的参数保留双变。[严格函数类型](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-2-6.html#strict-function-types)

```ts
type Handler<T> = (element: T) => void;
const showId: Handler<HTMLElement> = element => console.log(element.id);
const disable: Handler<HTMLButtonElement> = button => { button.disabled = true; };

const onButton: Handler<HTMLButtonElement> = showId;
// @ts-expect-error 普通元素可能没有 disabled 属性
const onElement: Handler<HTMLElement> = disable;

const createElement: () => HTMLElement = () => document.createElement("button");
```

即使开了 `strict`，`B[]` 也能赋给 `A[]`。两者指向同一数组，后者却能写入缺少 `B` 成员的元素。只读时用 `readonly A[]`（`ReadonlyArray<A>`），可变、只读数组都能传。[只读数组](https://www.typescriptlang.org/docs/handbook/2/objects.html#the-readonlyarray-type)

```ts
class A { a() {} }
class B extends A { b() {} }

const children: B[] = [new B()];
const readOnly: readonly A[] = children;
// readOnly.push(new A()); // 类型错误，readonly A[] 没有 push
const base: A[] = children;
base.push(new A()); // 类型检查通过，写入的是同一个数组
for (const child of children) {
  child.b(); // 第二次迭代会在运行时抛出 TypeError
}
```

### 注释指令

| 指令 | 作用 |
| --- | --- |
| `// @ts-expect-error` | 下一行预期有类型错误。若错误消失，指令自身会报错，适合验证 API 拒绝某种输入 |
| `// @ts-ignore` | 抑制下一行的 TypeScript 诊断，错误消失后也不会提示 |
| `// @ts-check` | 写在 JS 文件顶部，单独启用该文件的类型检查 |
| `// @ts-nocheck` | 写在 JS 或 TS 文件顶部，跳过当前文件的语义检查 |

例如给输入框更新函数写一条负例，以免重构后意外允许传入数字。[TS 3.9 的预期错误指令](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-9.html#-ts-expect-error-comments)

```ts
function setQuery(text: string) { return text.trim(); }
// @ts-expect-error 查询条件只接受字符串
setQuery(42);
```

## 工程实践

### 项目配置与类型检查

浏览器项目用打包器输出 JS 时，配置放根目录，源码放 `src/`。老项目先核对 `tsconfig.json` 和 TS 版本。

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022", "DOM"],
    "module": "ESNext",
    "moduleResolution": "Bundler",
    "verbatimModuleSyntax": true,
    "strict": true,
    "noEmit": true
  },
  "include": ["src"]
}
```

在安装了 TypeScript 的项目中运行以下命令：

```sh
npx tsc --version
npx tsc -p tsconfig.json --noEmit
npx tsc -p tsconfig.json --showConfig
```

* `tsc` 从当前目录往上找 `tsconfig.json`。`-p` 指定配置文件或目录，不能同时传源文件。TS 6.0 起，在有配置的目录执行 `tsc src/main.ts` 会报 TS5112。只查单文件可用 `tsc --ignoreConfig --strict --noEmit src/main.ts`。[TS 6.0 命令行变更](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#specifying-command-line-files-when-tsconfigjson-exists-is-now-an-error)
* `target` 定输出语法和默认库，`lib` 选 API 声明（`ES2018.Promise` 有 `Promise.prototype.finally`，`DOM` 有 `document`）。两者都不装 polyfill。打包器的兼容目标另设。[target](https://www.typescriptlang.org/tsconfig/target.html) · [lib](https://www.typescriptlang.org/tsconfig/lib.html)
* `verbatimModuleSyntax` 要求用 `import type` 或 `import { type User }` 等写法标出纯类型导入。生成 JS 时，`import type { User } from "./user.js"` 整句移除，`import { type User } from "./user.js"` 则留下 `import {} from "./user.js"`，仍会加载模块。若有意依赖模块的副作用，直接写 `import "./user.js"` 更清楚。
* `strict` 不含以下两项。`noUncheckedIndexedAccess` 提醒下标可能读到 `undefined`，`exactOptionalPropertyTypes` 要求可选属性显式允许 `undefined` 才能写入它。[索引访问检查](https://www.typescriptlang.org/tsconfig/noUncheckedIndexedAccess.html) · [精确可选属性](https://www.typescriptlang.org/tsconfig/exactOptionalPropertyTypes.html)
* `noEmit: true` 只查类型，适合交给打包器输出。用 `tsc` 输出时，类型报错也可能生成文件，想拦住就设 `noEmitOnError: true`。[noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html)
* `extends` 复用配置，`references` 让 `tsc --build` 按依赖顺序构建。浏览器和 Node 可分设 `lib`、`types`、模块模式和 `include`。`rootDir` 管输出结构，`files`、`include` 和依赖关系等决定源文件范围。[项目引用](https://www.typescriptlang.org/docs/handbook/project-references.html)

```text
my-project/
├── src/                  # 浏览器端代码
├── server/               # 由 Node.js 加载的代码
├── tsconfig.base.json    # 公共选项
├── tsconfig.client.json  # 浏览器项目，include 指向 src/
├── tsconfig.server.json  # 服务端项目，include 指向 server/
└── tsconfig.json         # 只作构建入口时，设置 files: [] 并列出 references
```

根配置只有 `files: []` 和 `references` 时，`tsc -p tsconfig.json` 会漏掉子项目错误。构建全部用 `npx tsc -b`，只查浏览器项目用 `npx tsc -p tsconfig.client.json --noEmit`。

**后缀**。普通源码 `.ts`，声明 `.d.ts`，JSX 组件用 `.tsx`（e.g. `UserCard.tsx`，还要配置 `jsx`）。ESM 用 `.mts` 和 `.d.mts`，CommonJS 用 `.cts` 和 `.d.cts`。导入路径大小写要对。遇到 TS1128（预期声明或语句），先查报错处及前面的括号、JSX 标签和语法。[JSX](https://www.typescriptlang.org/docs/handbook/jsx.html) · [模块文件格式](https://www.typescriptlang.org/docs/handbook/modules/reference.html#module-format-detection)

### 前端示例：校验接口响应

`await fetch("/api/me")` 遇到 404 也可能返回 `Response`。头像组件要显示昵称，先用 `response.ok` 检查状态码（200–299），再把 JSON 当 `unknown` 校验 `name`。[Fetch 标准](https://fetch.spec.whatwg.org/#ok-status) · [类型收窄](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)

```ts
type Profile = { name: string };

async function readProfile(response: Response): Promise<Profile> {
  if (!response.ok) throw new Error(`读取用户资料失败：HTTP ${response.status}`);
  const data: unknown = await response.json();
  if (typeof data !== "object" || data === null ||
      !("name" in data) || typeof data.name !== "string") {
    throw new Error("用户资料缺少字符串字段 name");
  }
  return { name: data.name };
}
```

### 声明的类型空间和值空间

`class Player` 作类型指实例，作值指构造函数。`declare class Player` 也能这样用，但构造函数要由外部提供。[声明合并](https://www.typescriptlang.org/docs/handbook/declaration-merging.html#basic-concepts)

| 声明 | 命名空间 | 类型 | 值 |
| --- | :---: | :---: | :---: |
| `class`、`enum` | | ✓ | ✓ |
| `interface`、`type` | | ✓ | |
| `function`、变量 | | | ✓ |
| `namespace` | ✓ | | 含运行时声明或语句时可作值 |

能当值用，未必生成 JS 对象。普通枚举会生成，`const enum` 的成员通常直接内联。

### 采用 TypeScript 的收益与成本

* 参数、返回值和联合类型写清 API 约定，方便补全、跳转、重构。CI 跑类型检查能提前发现漏分支、传错参数、拼错属性。
* 代价是维护声明和配置，类型越复杂越难读、越难查。网络、表单、存储里的数据仍要在运行时校验。
* 逐步迁移可先开 `allowJs`，用 `checkJs` 或单文件 `// @ts-check` 检查 JS。改成 `.ts` 后，拿不准的输入先用 `unknown`，用到再收窄。[从 JavaScript 迁移](https://www.typescriptlang.org/docs/handbook/migrating-from-javascript.html)

**延伸阅读**　[TypeScript 入门教程](https://github.com/xcatliu/typescript-tutorial) · [TypeScript 使用手册中文翻译](https://github.com/zhongsp/TypeScript) · [TypeScript Deep Dive 中文版](https://github.com/jkchao/typescript-book-chinese)
