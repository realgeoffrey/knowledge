### Node.js脚手架（TypeScript+pm2或nodemon+--inspect）
期望用 TypeScript 写 Node.js 服务。修改代码，PM2 或 nodemon 自动重启进程，Chrome DevTools 重新连上同一个调试端口。

>这是旧项目的 CommonJS 配置，用 TypeScript 4、`ts-node` 9 和 Node.js 14 的类型声明。`@types/node` 只提供类型，不会安装 Node.js。Node.js 14 已停止维护。这个例子发布时可以先编译再跑 JS，省去启动时编译的开销。新版 Node.js 虽能直接擦除部分 TS 类型，但不会读取 `tsconfig.json` 做转换，也不会做类型检查。

- 文件结构

    ```text
    .
    ├── src/
    |   └── index.ts
    ├── logs/（用 PM2 时创建）
    ├── tsconfig.json
    ├── pm2.json 或 nodemon.json
    └── package.json
    ```

1. package.json

    ```json
    {
      "scripts": {
        "dev:pm2": "pm2 start pm2.json",
        "stop:pm2": "pm2 delete pm2.json",
        "dev:nodemon": "nodemon src/index.ts",
        "build": "tsc"
      },
      "devDependencies": {
        "@types/node": "14",
        "nodemon": "2",
        "pm2": "4",
        "ts-node": "9",
        "typescript": "4"
      }
    }
    ```
2. 配置文件

    两种启动方式共用 `tsconfig.json`。`ts-node/register` 负责在加载 `.ts` 文件时编译，`npm run build` 则把编译结果写到 `dist/`。

    ```json
    {
      "compilerOptions": {
        "target": "ES2020",
        "module": "CommonJS",
        "rootDir": "src",
        "outDir": "dist",
        "sourceMap": true,
        "noEmitOnError": true
      },
      "include": ["src/**/*.ts"]
    }
    ```

    e.g. 在 `src/index.ts` 放一个能一直跑的例子，方便下断点，改一下 `message` 就能验证重启效果。

    ```ts
    const message: string = "hello"
    setInterval(() => console.log(process.pid, message), 3000)
    ```

    1. pm2.json

        ```json
        {
          "apps": [{
            "name": "ts-inspect-demo",
            "script": "./src/index.ts",
            "interpreter": "node",
            "node_args": ["--inspect=127.0.0.1:9229", "-r", "ts-node/register"],

            "error_file": "./logs/pm2-err.log",
            "out_file": "./logs/pm2-out.log",
            "log_date_format": "YYYY-MM-DD HH:mm ZZ",
            "exec_mode": "fork",
            "instances": 1,
            "watch": ["src"],
            "env": {
              "NODE_ENV": "development"
            }
          }]
        }
        ```
    2. nodemon.json

        ```json
        {
          "restartable": "rs",
          "ignore": [
            ".git",
            "node_modules/**/node_modules"
          ],
          "verbose": true,
          "execMap": {
            "ts": "node --inspect=127.0.0.1:9229 --require ts-node/register"
          },
          "watch": [
            "src/"
          ],
          "ext": "js,json,ts"
        }
        ```
3. 在项目目录执行 `npm install` 安装开发依赖，下面两种启动方式选一种，避免争用调试端口。

    - `npm run dev:pm2` 在后台启动。看 `logs/pm2-out.log`，停止并从 PM2 列表移除这个示例用 `npm run stop:pm2`。
    - `npm run dev:nodemon` 在前台启动，按 `Ctrl+C` 停止。

    在 Chrome 打开 `chrome://inspect`，点击 `Open dedicated DevTools for Node`。修改并保存 `src/index.ts`，观察进程号和输出的内容是否变化。调试器可以执行进程里的代码，调试端口只监听本机。要从入口开始单步调试，把 `--inspect` 换成 `--inspect-brk`，保留后面的地址和端口。

    1. ~~安装Chrome插件[NIM](https://github.com/june07/NIM)（Visual Studio Code默认支持）~~

        >~~参考：[Stack Overflow: Can I get node --inspect to open Chrome automatically](https://stackoverflow.com/questions/41398970/can-i-get-node-inspect-to-open-chrome-automatically#answer-46262271)。~~

>全套Node.js脚手架：[scaffolding-node（TypeScript+pm2+--inspect+ESLint+Prettier+simple-git-hooks+lint-staged）](https://github.com/realgeoffrey/scaffolding-node)。

P.S. 也可以直接依赖[IDE的debug配置](../代码调试相关/README.md#nodejs调试)，支持TypeScript+自动重启+IDE内查看调试。就不需要以上部分配置和Chrome。
