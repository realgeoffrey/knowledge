### 前端自动化测试

e.g. 改了「满 100 减 10」，恰好 100 元能减吗？200 元减一次还是两次？先约定一单只减一次。

| 测哪层 | 怎么验 | 工具 |
| --- | --- | --- |
| 单元 | 金额用分。传 `9999`、`10000`、`10001`、`20000`，应返回 `9999`、`9000`、`9001`、`19000`。 | [Jest](https://github.com/jestjs/jest)、[Mocha](https://github.com/mochajs/mocha) |
| 组件 | 100 元的订单，选券后应付 90 元，取消后恢复到 100 元。 | [React Testing Library](https://github.com/testing-library/react-testing-library)、[Vue Test Utils](https://github.com/vuejs/test-utils)、[Storybook 交互测试](https://storybook.js.org/docs/writing-tests/interaction-testing) |
| 端到端（E2E） | 用券下单，再打开订单详情。页面和测试环境接口里的应付金额都是 90 元吗？ | [Cypress](https://github.com/cypress-io/cypress)、[Puppeteer](https://pptr.dev/) |

按角色、名称或标签找控件。等应付金额更新后再断言，别写死等几秒。也要试[表单的键盘和读屏操作](../无障碍/README.md)。[Testing Library 查询说明](https://testing-library.com/docs/queries/about/)

>拦截请求返回固定数据，能测交互和渲染。要验接口联调，得连测试环境。

#### 看覆盖率时查什么

[nyc](https://github.com/istanbuljs/nyc)能看哪些语句、分支、函数和行跑过了（早期工具有~~[istanbul](https://github.com/gotwarlost/istanbul)~~）。**把 `>=` 改成 `>`，哪条测试会失败？** 只测门槛上下各一分，两个分支都能跑到，恰好 100 元的错误却漏了。见[单元测试的测点顺序](../../../全栈/单元测试与测试规范要点/README.md#测点顺序)。
