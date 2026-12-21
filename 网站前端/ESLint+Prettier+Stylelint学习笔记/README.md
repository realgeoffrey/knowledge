# ESLint+Prettier+Stylelint学习笔记

## 目录
1. [ESLint](#eslint)
1. [Prettier](#prettier)
1. [Stylelint](#stylelint)
1. [区别和配合使用](#区别和配合使用)

---
### [ESLint](https://github.com/eslint/eslint)
>本节以 ESLint v8 的 `.eslintrc*` 为主。v9 默认使用 flat config，还能把环境变量 `ESLINT_USE_FLAT_CONFIG` 设为 `false` 切回旧配置。v10 已移除旧配置支持。[ESLint v10 迁移说明](https://eslint.org/docs/latest/use/migrate-to-10.0.0)

1. [CLI命令](https://eslint.org/docs/latest/use/command-line-interface)

    ```shell
    eslint source/1.js             # 只检查
    eslint --fix --ext .js,.ts .   # 递归检查当前目录，能自动修的直接改文件
    eslint --print-config source/1.ts  # 看这个文件最终用了哪些配置
    ```
2. 配置文件

    1. 旧配置的优先级（降序）

        1. 内联配置

            1. `/* eslint-disable */`、`/* eslint-enable */`

                1. 从这里开始，忽略全部或指定规则的报告（代码本身还得能解析）

                    1. `/* eslint-disable */`
                    2. `/* eslint-disable 规则名1[, 规则名2] */`

                - 恢复之前禁用的规则

                    1. `/* eslint-enable */`
                    2. `/* eslint-enable 规则名1[, 规则名2] */`

                2. 忽略当前行

                    1. `/* eslint-disable-line */` 或 `// eslint-disable-line`
                    2. `/* eslint-disable-line 规则名1[, 规则名2] */` 或 `// eslint-disable-line 规则名1[, 规则名2]`
                3. 忽略下一行

                    1. `/* eslint-disable-next-line */` 或 `// eslint-disable-next-line`
                    2. `/* eslint-disable-next-line 规则名1[, 规则名2] */` 或 `// eslint-disable-next-line 规则名1[, 规则名2]`
            2. `/* global */`
            3. `/* eslint */`
            4. `/* eslint-env */`
        2. 命令行选项

            1. `--global`
            2. `--rule`
            3. `--env`
            4. `-c/--config` 指定配置文件。旧配置下只想用这个文件，可加 `--no-eslintrc` 关闭默认查找。flat config 下 `-c` 已会替代默认查找，单独关闭查找用 `--no-config-lookup`。
        3. 项目级配置

            同一条命令检查两个文件，为什么用的规则可能不同？先看从哪一级目录开始找配置。

            - 旧版 `.eslintrc*` 从每个被检查文件所在目录逐级往上找，遇到 `root: true` 或文件系统根目录就停。
            - flat config 只找一份 `eslint.config.*`。v9 默认从执行命令的目录向上找，v10 从每个被检查文件所在目录向上找。配置数组里有多项匹配时，按顺序合并，后面的同名规则优先。

            - 旧配置在同一个目录只取优先级最高的一个文件（降序）

                1. .eslintrc.js(输出一个配置对象)
                2. .eslintrc.cjs
                3. .eslintrc.yaml
                4. .eslintrc.yml
                5. .eslintrc.json（ESLint的JSON文件允许JavaScript风格的注释）
                6. package.json（在package.json里创建一个eslintConfig属性，在那里定义你的配置）
            - 不同目录的旧配置会逐级合并，同名规则以离被检查文件近的为准。
    2. 忽略文件

        旧配置默认读执行命令的目录下的 `.eslintignore`，不会自动读 `.gitignore`。想改用后者，可加 `--ignore-path .gitignore`。

        flat config 不读 `.eslintignore`。要忽略任意层级的 `temp.js`，在配置数组中单独放一项 `{ ignores: ["**/temp.js"] }`。只写 `temp.js` 会漏掉子目录里的文件。

        >忽略语法和[.gitignore](https://git-scm.com/docs/gitignore#_pattern_format)类似。
    3. 配置内容

        >优先级从高到低：
        >
        >```text
        >/* eslint-disable */ 内联注释（noInlineConfig:true 可全部禁用）
        >    > --rule CLI 参数
        >        > overrides 最后一项 > overrides 前面项
        >            > 当前配置文件 rules
        >                > extends 最后一项 rules > extends 前面项 rules
        >                    > 父级目录配置文件（逐层向上，遇到 root:true 停止；若始终没有 root:true，则一直找到系统根目录）
        >
        >plugins 本身不影响优先级，只是注册规则，规则还是靠 rules/extends 启用
        >```

        1. `root: true/false`是否不再向上搜索配置文件
        2. `extends: [ 配置名 或 plugin:缩写插件名/插件自定义的配置名 或 文件路径 ]`继承另一个配置文件的所有配置，extends后面的项优先级更高

            1. 可以省略配置名称中的`eslint-config-`前缀，e.g. `airbnb`会被解析为`eslint-config-airbnb`。
            2. 可以是基于配置文件的绝对或相对路径。e.g. `"./node_modules/coding-standard/eslintDefaults.js"`、`require.resolve('仓库名/导出的文件路径')`。
            3. `eslint:recommended`或`eslint:all`。
        3. `plugins: []`添加扩展功能的npm包

            1. 可以省略包名中的`eslint-plugin-`前缀，e.g. `react`是`eslint-plugin-react`的缩写。
            2. 插件作用

                1. 自定义规则，以验证你的代码是否符合某个期望，以及如果不符合该期望该怎么做。
                2. 自定义配置。
                3. 自定义环境。
                4. 自定义处理器，从其他类型的文件中提取JS代码，或在提示前对代码进行预处理。
        4. `overrides: []`针对glob模式进行精细化配置，匹配的文件和规则优先级高于其他配置，overrides后面的项优先级更高

            1. 必须包含`files`字段。
            2. glob在项目级配置中是相对于当前配置文件，在`--config`命令行配置中相对于命令执行目录。
        5. `env: { 环境名 或 缩写插件名/插件自定义的环境名: true/false, }`是否开启环境提供预设的全局变量

            `browser`、`node`、`commonjs`、`shared-node-browser`、`es6`、`es2016` 到 `es2024`（以 v8.57 为例）、`worker`、`amd`、`mocha`、`jasmine`、`jest`、`phantomjs`、`protractor`、`qunit`、`jquery`、`prototypejs`、`shelljs`、`meteor`、`mongo`、`applescript`、`nashorn`、`serviceworker`、`atomtest`、`embertest`、`webextensions`、`greasemonkey`
        6. `globals: { 全局变量名: "writable或readonly或off" }`
        7. `rules: { 规则名 或 缩写插件名/插件自定义的规则名: 值 或 [ 值, 额外选项 ] }`

            `"off"`、`"warn"`、`"error"` 也可分别写成 `0`、`1`、`2`。默认只有警告时退出码为 `0`，有错误时为 `1`。加 `--max-warnings 0`，有警告也会以 `1` 退出。
        8. `noInlineConfig: true/false`是否禁用所有内联配置注释
        9. `reportUnusedDisableDirectives: true/false`报告不需要的eslint-disable内置注释
        10. `parserOptions`指定解析器选项

            >下面是旧配置使用默认解析器 Espree 时的选项。flat config 把 `ecmaVersion`、`sourceType` 放在 `languageOptions` 下，默认解析最新支持的语法，`.js`、`.mjs` 按模块解析，`.cjs` 按 CommonJS 解析。

            1. `.ecmaVersion` 可写 `3`、`5`（默认）、`6` 及以上支持的版本号、`2015` 及以上支持的年份，或 `"latest"`。部分 `env` 也会设置语法版本。
            1. `.sourceType` 默认 `"script"`。要用静态 `import`、`export`，设为 `"module"`，语法版本至少为 `6`。
            1. `.allowReserved` 在 `ecmaVersion: 3` 时允许使用保留字作为标识符
            1. `.ecmaFeatures`想使用哪些额外的语言特性的对象

                1. `.globalReturn: true/false`是否允许全局范围内的return语句
                1. `.impliedStrict: true/false`是否启用全局严格模式
                1. `.jsx: true/false`是否启用jsx
        11. `processor: 处理器名 或 缩写插件名/插件自定义的处理器名`
        12. `parser: 解析器名`

            `espree`（默认）、`@babel/eslint-parser`、`@typescript-eslint/parser`
        13. `ignorePatterns`忽略文件

            1. glob在项目级配置中是相对于当前配置文件，在`--config`命令行配置中相对于命令执行目录。
            2. 不能在`overrides`属性中使用`ignorePatterns`。
            3. `.eslintignore` 的规则优先于 `ignorePatterns`。没找到 `.eslintignore`，也没指定 `--ignore-path` 时，才会去读 `package.json` 的 `eslintIgnore`。
        14. `settings: {}`插件plugins使用来指定应该在其所有规则rules中共享的信息
    4. 缓存文件`.eslintcache`

        `eslint --cache .` 第一次检查文件并写缓存，以后可以复用文件和配置都没有变化的检查结果。缓存里也可能有报错，生成了缓存不代表检查通过。

        1. 默认写到执行命令的目录。用 `--cache-location 路径` 指定位置。Node.js API 对应 `cache: true` 和 `cacheLocation`。
        2. 不带 `--cache` 再检查文件，会删除默认位置的 `.eslintcache`。从 `--stdin` 读代码不走这套文件缓存。

### [Prettier](https://github.com/prettier/prettier)
1. CLI命令

    ```shell
    prettier --check "src/**/*.js"  # 0 表示都符合格式，1 表示有差异，2 表示运行出错
    prettier --write "src/**/*.js"  # 直接改写匹配的文件
    ```

    ><details>
    ><summary>不要忘记 glob 周围的引号（<code>'</code>、<code>"</code>）。引号确保 Prettier CLI 扩展 glob 而不是你的 shell，这对于跨平台使用很重要。（对于其他命令同样适用，是该把解析通配符等字符串交给命令，还是交给Shell）</summary>
    >
    >e.g. `prettier "**/*.{vue,js}"` 和 `prettier **/*.{vue,js}` 的匹配范围为何可能不同？
    >
    >1. Shell看到引号，直接把引号内字符串传递给命令（prettier），命令根据自己的规则（如.prettierignore等）解析这个字符串；
    >1. 没有引号时，Shell 可能先展开通配符，递归匹配取决于 Shell 及其选项（例如 Bash 的 `globstar`）：
    >
    >    >当 Shell 在命令行中遇到特定的保留字符（元字符）且这些字符没有被转义或引用时，才会触发展开机制。具体展开机制略。
    >
    >    1. 展开`**/*.{vue,js}`为`**/*.vue **/*.js`
    >    2. 分别扫描`**/*.vue`与`**/*.js`最终分别输出所有匹配的路径
    >
    >        1. 如果展开的参数总长度超过系统上限，命令会因 `Argument list too long` 启动失败。
    >    3. 把扫描出的所有路径传递给命令（prettier）
    ></details>
2. 配置文件

    1. 项目级配置

        从要格式化的文件所在目录逐级向上查找，遇到第一个配置文件即停止，找不到则一直到文件系统根目录。[Prettier 配置文件](https://prettier.io/docs/configuration)

        同一目录也只用一份配置。以支持 TypeScript 配置的 Prettier 3 为例，按下面的顺序查找。

        1. `package.json` 或 `package.yaml` 里的 `prettier` 字段
        2. `.prettierrc`（JSON 或 YAML）
        3. `.prettierrc.json`、`.prettierrc.yml`、`.prettierrc.yaml`、`.prettierrc.json5`
        4. `.prettierrc.js`、`prettier.config.js` 及对应的 `.ts` 文件。按 `package.json` 的 `type` 选择 `module.exports` 或 `export default`。
        5. `.prettierrc.mjs`、`prettier.config.mjs` 及对应的 `.mts` 文件，用 `export default`。
        6. `.prettierrc.cjs`、`prettier.config.cjs` 及对应的 `.cts` 文件，用 `module.exports`。
        7. `.prettierrc.toml`

        >TypeScript 配置还要求运行 Prettier 的 Node.js 支持加载它。不同目录可使用各自最近的配置，父目录的 Prettier 配置不会自动合并。
    2. 忽略文件

        Prettier 3 的 CLI 默认读执行命令的目录下的 `.prettierignore` 和 `.gitignore`。Prettier 2 默认只读前者。

        >忽略语法和[.gitignore](https://git-scm.com/docs/gitignore#_pattern_format)一致。

    - 配置规则

        [prettier: options](https://prettier.io/docs/options)

3. 让 Prettier 跳过下一个语法节点。Markdown 还支持在顶层按范围跳过，开始和结束注释之前都要留一个空行。

    ```text
    # JS
    // prettier-ignore

    # JSX
    {/* prettier-ignore */}

    # HTML
    <!-- prettier-ignore -->
    <!-- prettier-ignore-attribute -->
    <!-- prettier-ignore-attribute (mouseup) -->

    # CSS
    /* prettier-ignore */

    # markdown
    <!-- prettier-ignore -->

    <!-- prettier-ignore-start -->
    内容范围

    <!-- prettier-ignore-end -->

    # YAML
    # prettier-ignore

    # GraphQL
    # prettier-ignore

    # Handlebars
    {{! prettier-ignore }}
    ```

### [Stylelint](https://github.com/stylelint/stylelint)
1. 配置内容

    默认向上查找到第一份配置就停，不会逐层合并父目录的配置。用 `--config 路径` 可以直接指定配置文件。想确认某个文件用了哪些规则，跑 `stylelint test.css --print-config`。

    1. `extends` 引用已有配置，可以写包名或配置文件路径。数组里同名规则以后面的为准，当前配置里的 `rules` 还能再覆盖它们。
    2. `overrides` 给部分文件单独配置。每项必须有 `files`，e.g. `["components/**/*.css"]`，相对于配置文件所在目录匹配。
2. 忽略文件

    默认在执行命令的目录找 `.stylelintignore`。要改用 `.gitignore`，加 `--ignore-path .gitignore`。

    >忽略语法和[.gitignore](https://git-scm.com/docs/gitignore#_pattern_format)一致。
3. [忽略代码](https://stylelint.io/user-guide/ignore-code)

    `/* stylelint-disable */` 到 `/* stylelint-enable */` 之间暂停检查。只跳过一行可用 `/* stylelint-disable-line */` 或 `/* stylelint-disable-next-line */`，还能指定规则名，e.g. `/* stylelint-disable-next-line color-no-hex */`。

### 区别和配合使用
1. 区别：

    1. ESLint 检查 JS 等代码，Stylelint 检查样式。e.g. JS 里定义了没用过的变量，CSS 里写了不存在的属性，都可以用相应的规则查出来。
    2. Prettier 负责排版，e.g. 缩进、换行、尾逗号。格式检查通过了，仍可能有未使用的变量。
2. 配合使用：

    1. `eslint-config-prettier` 关闭和 Prettier 冲突的 ESLint 规则，自己不运行 Prettier。想在 `eslint` 的结果里看到格式问题，可用 [eslint-plugin-prettier](https://github.com/prettier/eslint-plugin-prettier)。旧配置把 `plugin:prettier/recommended` 放到 `extends` 最后，既启用 `prettier/prettier` 规则，也引入了 `eslint-config-prettier`。
    2. 用 [`husky`](https://github.com/typicode/husky) 或 [`simple-git-hooks`](https://github.com/toplenboren/simple-git-hooks) 在 `pre-commit` 时运行 [`lint-staged`](https://github.com/okonet/lint-staged)，把匹配的暂存文件路径追加到检查命令后面。

    >[demo](./demo) 用的是 ESLint 7、Prettier 2 和 Husky 4。[.eslintrc.js](./demo/.eslintrc.js) 把格式问题设成了警告。升级到 `eslint-config-prettier@8` 及以上时要去掉单独的 `prettier/@typescript-eslint`，这部分规则已合并进 `prettier`。

    **为什么只提交一个文件，别的文件也被改了？** [package.json](./demo/package.json) 里 `lint:js` 和 `lint:ts` 都写了 `--fix` 和 `.`，追加文件名后仍会扫描当前目录。要只处理暂存的 JS 和 TS，可以保留这两个全量检查脚本，把 `lint-staged` 的值改成 `{ "*.{js,ts}": "eslint --fix" }`。
