### gulp使用

>Gulp 把读取、处理、写入文件这几步用流串起来。下面两个例子都用 Gulp 4，各有自己的 `package.json` 和 `gulpfile`。

#### [仅图片压缩](./gulpNew)
进入 `gulpNew/`，运行 `npm install`，把原图放到 `images/dev/`。刚拉下来的目录里只有 `.gitkeep`，直接跑任务看不到压缩效果。

1. `npm run gulp` 跑一次 `runImage`，压缩后的图片放到 `images/release/`。
2. `npm run gulpWatch` 开始监听，默认不先压缩。新增、修改、删除匹配的文件都会触发 `runImage`。删掉原图后，任务只会重新处理剩下的图片，之前生成的同名文件还在。
3. `npm run gulpWebp` 跑 `runImageWebp`，把支持的图片转成 WebP。

>注意[这里的写法](./gulpNew/gulpfile.mjs)。`gulp-imagemin@8` 只替换文件内容，`a.jpg` 转成 WebP 后写出来仍叫 `a.jpg`，还会覆盖上一步的同名压缩图。想保留两份，就把转换结果写到单独的目录，确认格式后再改扩展名。不能转换的图片可能会原样写出。

#### [完整使用](./gulp)
进入 `gulp/` 后，先确认 Node.js 版本和架构，再运行 `npm install`。这个旧示例的 `gulp-sass@4` 依赖原生扩展 `node-sass@4`。例如，`node-sass@4.14.1` 为 x64 的 Node.js 14 提供预编译文件。Node.js 14 已停止维护，这里只说明旧项目的版本搭配。[gulp-sass 依赖](https://github.com/dlmanning/gulp-sass/blob/v4.1.1/package.json) · [node-sass 支持的环境](https://github.com/sass/node-sass/releases/tag/v4.14.1)

1. <details>

    <summary>本地任务（<a href="./gulp/package.json">package.json</a>）</summary>

    1. `npm run gulp` 并行执行压图、编译样式、处理 JS 等任务。各自从 `dev/` 读取文件，写到对应的 `release/`。
    2. `npm run gulp -- browserSync` 以 `./browserSync/` 为静态目录启动开发服务器，页面端口设为 3000，管理界面端口设为 3001。

        >本例只给 `./browserSync/` 下匹配的文件绑定了 `change` 事件。改了 `./scss/dev/` 里的文件，浏览器不会因此自动刷新。
    3. `npm run gulp -- delRelease` **删除各个 `release/` 下匹配的文件和目录**，执行前先确认里面没有手工维护的文件。
    4. `npm run gulp -- watch` 监听各个 `dev/`，有变化再跑对应任务。

    >安装失败先看报错的是哪一个包。非 macOS 平台跳过可选依赖 [fsevents](https://github.com/strongloop/fsevents) 通常不影响安装。`node-sass` 找不到匹配的二进制文件就要核对版本和架构。确认是 npm 源连不上，再检查 registry 或用 [nrm](https://github.com/Pana/nrm) 切换到可信的源。
    </details>
2. 任务配置见 [gulpfile.js](gulp/gulpfile.js)。

    >[BrowserSync](https://browsersync.io/docs/gulp) 的客户端脚本需要连接开发服务器，才能接收刷新通知。
3. `watch` 只监听源文件。把 `node_modules/` 也算进去会增加开销，把输出目录算进去还可能反复触发构建。
4. [.eslintrc.js](gulp/.eslintrc.js) 配置 ESLint。
5. [.babelrc](gulp/.babelrc) 配置 Babel。
6. [.editorconfig](gulp/.editorconfig) 统一编辑器的缩进、换行等设置。
7. [spritesmith](https://github.com/twolfson/gulp.spritesmith) 用的 Handlebars 模板

    1. [pc.handlebars](gulp/pc.handlebars)
    2. [wap.handlebars](gulp/wap.handlebars)
