### 前端自动化测试

e.g. 改了「满100减10」，哪里最容易出错，就测哪里。

| 测哪层 | 怎么验 | 工具 |
| --- | --- | --- |
| 单元 | 传99、100、101，分别算出多少钱？ | [Jest](https://github.com/jestjs/jest)、[Mocha](https://github.com/mochajs/mocha) |
| 组件 | 选中优惠券，页面金额变了吗？取消后恢复了吗？ | [React Testing Library](https://github.com/testing-library/react-testing-library)、[Vue Test Utils](https://github.com/vuejs/test-utils)、[Storybook 交互测试](https://storybook.js.org/docs/writing-tests/interaction-testing) |
| 端到端（E2E） | 浏览器走完下单流程，订单金额和测试环境的真实接口对得上吗？ | [Cypress](https://github.com/cypress-io/cypress)、[Puppeteer](https://pptr.dev/) |

按角色、名称或标签找控件。异步结果出现再断言，也要试[表单的键盘和读屏操作](../无障碍/README.md)。[Testing Library 查询说明](https://testing-library.com/docs/queries/about/)

>拦截请求返回固定数据，能测交互和渲染。要验接口联调，得连测试环境。

#### 看覆盖率时查什么

[nyc](https://github.com/istanbuljs/nyc)能看哪些语句、分支、函数和行跑过了（早期工具有~~[istanbul](https://github.com/gotwarlost/istanbul)~~）。**满100这条分支跑到了，有没有断言应付90？** [单元测试与测试规范要点](../../../全栈/单元测试与测试规范要点/README.md)
