# Hippy学习笔记
>针对 Hippy 2.x。下面记了当时项目里遇到的坑，涉及具体接口时以 `@hippy/react` 2.17.0 为例。不同 SDK、机型上的表现可能有差异。

## 目录
1. [Hippy](#hippy)
1. [hippy-react](#hippy-react)
1. [hippy流程和优化（前端）](#hippy流程和优化前端)
1. [Hippy与React Native对比](#hippy与react-native对比)

---
### [Hippy](https://github.com/Tencent/Hippy)
1. 运行demo、调试

    >来自：[前端调试](https://hippyjs.org/#/guide/debug)。

    1. 复现时切到对应的 2.x 发布标签，demo 和客户端 SDK 用同一版本。demo 的 `package.json` 里若有 `@hippy/*` 依赖写成 `latest`，先改成配套的 2.x 版本。
    2. 初次构建先安装依赖。e.g. 2.17.0 根目录的 `npm run init` 包括安装依赖、关联各包和构建。后面单独构建用 `npm run build`。
    3. 客户端demo运行

        1. iOS（/examples/ios-demo/）

            用 Xcode 打开示例工程，选好运行目标和模拟器后运行。
        2. Android（/examples/android-demo/）

            1. Android Studio安装SDK

                1. 复现旧项目时，先保留项目指定的 Gradle、Android Gradle Plugin 等版本。
                2. 用 SDK Manager 安装项目指定版本的工具。下面是当时的配置：

                    >参考：[Hippy/issues/39](https://github.com/Tencent/Hippy/issues/39)。

                    1. Android SDK Build-Tools：28.0.3
                    2. CMake：3.6.4111459
            2. 把 SDK、CMake 配到环境变量里。e.g. macOS 默认安装路径：

                ```shell
                export ANDROID_HOME="$HOME/Library/Android/sdk"
                export PATH="$ANDROID_HOME/cmake/3.6.4111459/bin:$ANDROID_HOME/platform-tools:$PATH"
                ```
            3. 遇到 `Task 'wrapper' not found in project`，先检查 Android Studio 打开的是不是含 `settings.gradle` 的工程根目录。`wrapper` 是根工程的任务，别在子工程里重复定义。

                若同步时报 `Task 'prepareKotlinBuildScriptModel' not found in project`，先看 Gradle 同步日志中更早的报错，检查 IDE、Gradle 和插件的版本是否匹配。加一个同名空任务解决不了版本不兼容的问题。
    4. 运行Hippy demo项目（/examples/hippy-react-demo/、/examples/hippy-vue-demo/）

        进对应的 demo 目录执行 `npm run hippy:dev`。早期 demo 若另有 `hippy:debug` 脚本，再另开一个终端运行 `npm run hippy:debug`。2.17.0 的这两个 demo 都只需前一条命令。

        1. Android调试（按步骤）：

            1. `adb reverse tcp:38989 tcp:38989`
            2. App点击：本地调试 -> 点击调试
            3. `chrome://inspect/#devices`打开Hippy debug tools for V8

                >根据<https://hippyjs.org/#/guide/debug?id=android>的要求，关闭`Discover USB devices`可以减少断连手机。
        2. iOS调试（按步骤）：

            1. 打开Safari，勾选：开发 -> 模拟器 xxx -> ️自动显示JSContext的网页检查器

                >调试H5页面时要关闭「️自动显示JSContext的网页检查器」，无效且影响页面切换性能。
            2. App点击：本地调试 -> 点击调试

                >若Safari没有调试信息，则重启App

        - 调试原理

            1. 开发时启动一个基于websocket的debugServer
            2. debugServer 用两条 socket 分别连手机和 Chrome。Android 执行 JS bundle 时，客户端拦截日志，封成 [CDP](https://chromedevtools.github.io/devtools-protocol/) 消息，经 debugServer 发给 Chrome。打断点时反过来，Chrome 经 debugServer 把指令发给客户端。

                - iOS通过类似的[safari调试协议](https://github.com/WebKit/webkit/tree/main/Source/JavaScriptCore/inspector/protocol)进行调试；或考虑把safari调试协议转化为CDP统一通过Chrome调试。
2. 前端使用：

    1. 构建工具

        webpack
    2. 网络请求

        1. `fetch`
        2. `WebSocket`
        3. `cookie`（NetworkModule）
    3. 定时器

        `setTimeout/clearTimeout`、`setInterval/clearInterval`
    4. 日志

        `console.log/warn/error`

        - `console`日志会输出到iOS和Android系统日志中（Hippy 2.10.0之前）。

            >同一条日志打印多次，先在调用处打断点，区分是前端调用了多次，还是客户端重复输出。
    5. 自定义字体

        `fontFamily`
    6. 二分法定位问题
3. Hippy 最后交给客户端渲染，iOS、Android 都要上真机测试。

    同一份代码，两端的文字截断、组件遮挡、事件冒泡都可能不一样。
4. 和 React Native 类似，JS 在独立的运行环境里执行，通过框架提供的接口和客户端交互。

    >前端把代码打成 JS bundle，交给客户端的 JS 引擎执行。这里 iOS 用 JSC，Android 用 V8。

    这里没有完整的浏览器 DOM，也没有 Node.js 的全套 API。引入第三方库前，看看它运行时是否依赖 `document`、`Buffer` 等。能补的 API 可以补，有些依赖真实 DOM 的库得换掉。

    1. React、Vue 共用一套终端组件

        hippy-react、hippy-vue 各自把组件的增删改转成 Hippy 的 UI 指令，交给 Native 渲染。
    2. 终端组件由 Android、iOS 各自实现，两端的差异仍然存在。

### hippy-react
hippy-react 基于 React 的协调器实现终端渲染。这里用 React 17，Hippy 组件从 `@hippy/react` 引入。

![hippy-react图](./images/hippy-react-1.png)

1. 组件

    >[组件文档](https://hippyjs.org/#/hippy-react/components) 讲得少，具体用法看 [demo](https://github.com/Tencent/Hippy/tree/master/examples/hippy-react-demo/src/components) 或 [源码](https://github.com/Tencent/Hippy/tree/master/packages/hippy-react/src/components)。

    `<Image>`、`<ListView>`、`<Modal>`、`<Navigator>`、`<RefreshWrapper>`、`<ScrollView>`、`<TextInput>`、`<Text>`、`<View>`、`<ViewPager>`

    >普通容器用 `<View>`，要滚动用 `<ScrollView>`。`<ScrollView>` 的 `style` 管外层视口，`contentContainerStyle` 管内层内容。文字用 `<Text>` 包起来，别直接放在 `<View>` 里。

    1. 前端组件最终由客户端组件呈现。

        用客户端工具查看视图层级时，可以先找名字以 `Hippy` 开头的组件。
    2. 把 Hippy 的根视图理解成一个有明确宽高的 flex 容器。内容超过**一屏**时，给需要滚动的区域加滚动组件。

        >页面不会像普通网页那样自动出现整页滚动条。

        1. `<ScrollView>`

            默认竖向滚动，`horizontal={true}` 改成横向滚动。没有列表项复用。

            1. 竖向滚动时要限制视口高度，e.g. 显式给 `height`，或在高度确定的父级里给 `flex: 1`。内容比视口高才有滚动距离。横向同理。
            2. 可以嵌套 `<ScrollView>`、`<ListView>`、`<ViewPager>` 等。内外滚动方向相同时，要在两端试一下谁响应手势。
        2. `<ListView>`

            这里用它做竖向长列表。支持横向列表的版本可以设 `horizontal={true}`，记得用 `getRowStyle` 指定每项宽度。终端按类型复用行视图，`getRowType` 区分视图类型，`getRowKey` 区分每一条数据。

            >终端复用视图，JS 仍要为各行维护虚拟 DOM。列表很长时，可考虑只传数据和模板给 Native 渲染。e.g. 项目里自定义的 `<ul nativeName="RapidListView" dataSource="数据"><li nativeName="RapidListViewItem">{模板}</li></ul>`。事件委托给父级 ul，模板用 clickTag 区分点击区域。用之前要在客户端注册这两个组件。
        3. `<RefreshWrapper>`

            包裹 `<ListView>`，支持下拉刷新。

            - 新版 `<ListView>` 自带下拉、上拉刷新（`renderPullHeader`/`onHeaderPulling`/`onHeaderReleased`、`renderPullFooter`/`onFooterPulling`/`onFooterReleased`），可省掉 `<RefreshWrapper>`。
        4. `<ViewPager>`

            支持：横向切换（类似Swiper）。

        - 普通 `<View>` 设置 `overflow` 只能控制超出的内容是否可见，做滚动还是用上面的组件。
    3. Tips（bug？）

        1. 以下是项目里遇到的兼容问题，尤其留意回调时机和先后次序。
        2. `<Image>`

            1. 给图片留出宽高，最直接的办法是显式设置 `width` 和 `height`。

                若是资源图且不知道高宽比例，可以用[`Image.getSize`](https://hippyjs.org/#/hippy-react/components?id=getsize)获取图片的宽高。
            2. 部分机型`onError`无法正常触发。

                可能是客户端对不同类型的图片地址采取的加载错误处理方案不同，如：http、base64、普通字符串、等。
            3. 图片的 `padding` 扩不到外面。想让点击范围大于图片，外面包一层，把 `padding` 和点击事件都给父级。
        3. `<Text>`

            1. Android:

                1. 当时用的 Android 客户端只有 `ellipsizeMode="tail"` 生效。记得同时设置 `numberOfLines`。
                2. 遇到标点符号或图文混排时，可能比预想的更早截断。
                3. 低版本Android机可能不支持`opacity`效果，可能导致整个文本渲染消失

                    试试用带透明度的字体颜色代替，e.g. `color: "rgba(0, 0, 0, 0.5)"`。
                4. 有时内容更新后，没设 `style` 的文字看起来像没渲染。试着显式设 `color`，先排除文字透明的问题。
            2. `<Text>` 支持 `ellipsizeMode`。自己拼 `...` 时要注意，中英文、标点、表情的宽度不同，按字符数截不一定刚好放得下。
            3. 文字直接放在其他组件里，有时只能看到首次渲染的值。用 `<Text>` 包起来。
            4. 文本不设 `lineHeight` 或 `height`，实际行高可能连祖父元素的高度、间距都带着变。

                若出现文字上下被截断的情况，则也试着设置大一些的`lineHeight`去解决。
            5. SDK 处理右对齐或阿拉伯语等从右到左的文字有问题时，外面包 `<View>`，试试 `flex-start/flex-end`。
            6. `fontStyle` 控制正体、斜体。下划线、删除线用 `textDecorationLine: "underline"` 或 `"line-through"`。若当前 SDK 效果不好，单行文字也可以包一层 `<View>`，用绝对定位模拟一条线。

                ```jsx
                <View style={{ alignSelf: "flex-start" }}>
                  <Text numberOfLines={1}>文案</Text>
                  <View style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 1, backgroundColor: "red" }} />
                </View>
                ```
            7. `numberOfLines` 限制最多显示几行。设成 3，只有一行字时也只占一行高，除非另设了高度。
            8. `lineHeight` 太小可能裁字。可以先试试 `fontSize` 的 1.2 倍，再根据实际字体调整。

                >和 CSS 对照着看。`font-size` 相同，换个 `font-family`，字形占的高度也可能不同。`line-height` 留给上下两边的间距可以是负数，导致相邻两行的字重叠。是否裁掉超出的部分，还要看容器怎么处理溢出。
        4. `<ViewPager>`

            >父级主轴是竖向时，`height`、`flexBasis` 都可能影响分页容器的高度。`flexBasis` 设的是参与伸缩前的主轴尺寸。

            1. 显式给 `height`，或在有剩余高度的父级里设 `flex: 1`，否则可能算出 0 高度。
            2. 切换途中改 `height`，遇到过卡在半路的情况。可以等 `onPageScrollStateChanged` 收到 `"idle"` 再改。之前试过延迟 300ms，遇到切换慢的机型就不准了。
            3. 至少有两页才有左右切换的效果。
            4. <details>

                <summary>制作普通的左右滑动切换，e.g.</summary>

                这里的 `pt`、路由事件和 `FriendsList` 是项目里的工具和组件。点标签时调 `setPage`，滑动翻页后在 `onPageSelected` 里同步标签。

                ```tsx
                import { useEffect, useState, useRef } from "react";
                import { pt, STATUS_BAR_HEIGHT } from "../utils";
                import { ScrollView, StyleSheet, Text, View, ViewPager } from "@hippy/react";
                import { event, getParameter } from "@tencent/kg-base";
                import FriendsList from "../components/FriendsCmp/FriendsList";

                const TAB_ARRAY: string[] = ["关注", "粉丝", "互关"];

                export default function Friends() {
                  // 强制刷新
                  const [show, setShow] = useState(true);
                  useEffect(() => {
                    if (show) return;
                    const timer = setTimeout(() => setShow(true), 0);
                    return () => clearTimeout(timer);
                  }, [show]);

                  const viewPager = useRef<ViewPager>(null);

                  const [tab, setTab] = useState<0 | 1 | 2>(
                    [0, 1, 2].indexOf(Number(getParameter("tab"))) === -1 ? 0 : (Number(getParameter("tab")) as 0 | 1 | 2)
                  );

                  useEffect(() => {
                    event.on("router.enter", () => {
                      setShow(false);
                    });
                    return () => {
                      event.off("router.enter");
                    };
                  }, []);

                  return (
                    <View style={styles.wrap}>
                      <View style={styles.svTabWrap}>
                        <ScrollView horizontal showsHorizontalScrollIndicator={false}>
                          <View style={{ width: pt(6) }} />
                          {TAB_ARRAY.map((value, index) => {
                            return (
                              <View
                                key={index}
                                onClick={() => {
                                  if (index !== tab) {
                                    viewPager.current?.setPage(index);
                                  }
                                }}
                                style={styles.tabWrap}
                              >
                                <Text style={tab === index ? styles.tabTextActive : styles.tabText}>{value}</Text>
                                {tab === index ? <View style={styles.active} /> : null}
                              </View>
                            );
                          })}
                        </ScrollView>
                      </View>

                      <ViewPager
                        ref={viewPager}
                        style={{ flex: 1 }}
                        initialPage={tab}
                        onPageSelected={({ position }) => {
                          setTab(position as 0 | 1 | 2);
                        }}
                      >
                        {TAB_ARRAY.map((value, index) => {
                          return (
                            <View key={index} style={{ flex: 1 }}>
                              {show ? <FriendsList tabIndex={index as 0 | 1 | 2} /> : null}
                            </View>
                          );
                        })}
                      </ViewPager>
                    </View>
                  );
                }

                const styles = StyleSheet.create({
                  wrap: {
                    flex: 1,
                    paddingTop: pt(92) - pt(35) + STATUS_BAR_HEIGHT
                  },
                  svTabWrap: {
                    height: pt(26)
                  },
                  tabWrap: {
                    paddingHorizontal: pt(14),
                    alignItems: "center"
                  },
                  tabText: {
                    lineHeight: pt(20),
                    fontSize: pt(14),
                    color: "rgba(0,0,0,0.4)",
                    height: pt(20)
                  },
                  tabTextActive: {
                    lineHeight: pt(20),
                    fontSize: pt(14),
                    color: "#000",
                    height: pt(20),
                    fontWeight: "bold"
                  },
                  active: {
                    width: pt(16),
                    height: pt(2),
                    borderRadius: pt(8),
                    backgroundColor: "#FF6D77",
                    marginTop: pt(4)
                  }
                });
                ```
                </details>
            5. `onPageSelected`

                当时 iOS 初始化时没触发 `onPageSelected`，Android 触发了。上面把 `tab` 的初始值传给 `initialPage`，不依赖首次回调。
        5. 大部分（但不是所有）组件都有`onLayout`

            组件挂载或布局改变时触发。`event.layout` 里有宽高（`width`、`height`）和相对父级的坐标（`x`、`y`）。

            1. 要滚到某个组件，先把它的位置换算到滚动内容的坐标系。判断是否曝光，还得知道视口大小和滚动距离。
            2. `onLayout` 异步触发，可能比渲染晚。前面的组件复杂时，后面的反而可能先触发。纯滚动不一定会改变布局，要另听 `onScroll`。
            3. 若组件本身不支持 `onLayout`，可以在内层或外层包一个 `<View>`，量这个 `<View>`。
        6. `<ListView>`

            1. 切换筛选条件、替换整批数据后，遇到过 `onEndReached` 不再触发的情况。

                确定要从头展示一份新列表时，可以换 `<ListView>` 的 `key` 让它重新挂载。这样也会丢失原来的滚动位置，正常翻页追加数据时别换。
            2. `getRowType` 的返回值要和两端 SDK 配套。早期版本遇到过客户端要字符串，[@hippy/react](https://www.npmjs.com/package/@hippy/react) 2.17.0 要数字。

                >会在客户端层面报错（非前端层面，因此safari不报错），类似：`Error setting property 'type' of ListViewItem with tag #153: JSON value '0' of type NSNumber cannot be converted to NSString`。
            3. 要一行排多个，不要指望给 `<ListView>` 设 `flexWrap` 就能自动分行。先把数据按列数分组，`renderRow` 里用 `flexDirection: "row"` 排这一组。
            4. `renderRow` 负责渲染已有的数据，滚到底加载下一页用 `onEndReached`。首批数据不满一屏时，Android 可能不触发触底回调，iOS 又可能触发多次。首屏主动加载，必要时补到满屏，记得用 `loading` 和 `hasMore` 防止重复请求和无限加载。
        7. `onScrollEndDrag` 只表示松手，后面还可能有惯性滚动。若触发 `onMomentumScrollBegin`，要等 `onMomentumScrollEnd` 才算停下。只听后一个事件，又会漏掉松手就停的情况。
        8. `<ScrollView>`

            1. 配合使用`contentContainerStyle`（在内层的内容容器生效）和`style`（在外层容器生效）

                - `<ScrollView>`会渲染里外2个容器：

                    1. flex相关样式可能要同时设置到`style`和`contentContainerStyle`上（尤其是在降级为H5页面时）

                        1. `style` 管外层视口。在高度确定的父级里设 `flex: 1`，占满剩余空间。

                            Android 上若遇到圆角裁剪问题，可以在外层再包一个设置了 `borderRadius` 和 `overflow: "hidden"` 的 `<View>`。
                        2. `contentContainerStyle` 管 `<ScrollView>` 的内层容器。设 `flexGrow: 1`，内容少就撑满剩余空间，多了照常滚动。也可只在不足一屏时设 `flex: 1`，但得自己判断高度。

                        ><details>
                        ><summary>e.g.</summary>
                        >
                        >内容不够一屏时，子项拉伸。超过一屏时，`<ScrollView>` 滚动。
                        >
                        >```jsx
                        >function Demo({ items }) {
                        >  return (
                        >    <View style={styles.container}>
                        >      <View style={{ width: 50, height: 100, backgroundColor: "red" }} />
                        >      <ScrollView style={styles.scrollviewStyle} contentContainerStyle={styles.scrollviewContentContainerStyle}>
                        >        {items.map(item => (
                        >          <View key={item.id} style={styles.viewStyle}><Text>{item.title}</Text></View>
                        >        ))}
                        >      </ScrollView>
                        >      <View style={{ width: 50, height: 100, backgroundColor: "red" }} />
                        >    </View>
                        >  );
                        >}
                        >
                        >const styles = StyleSheet.create({
                        >  container: {
                        >    flex: 1,
                        >    backgroundColor: "#a2a2a2",
                        >    alignItems: "center",
                        >  },
                        >  scrollviewStyle: {
                        >    flex: 1,
                        >    backgroundColor: "yellow",
                        >    width: 300,
                        >  },
                        >  scrollviewContentContainerStyle: {
                        >    alignItems: "center",
                        >    backgroundColor: "white",
                        >    padding: 10,
                        >
                        >    // 关键设置
                        >    flexGrow: 1, // 保留内容本来的高度，不足一屏才拉伸
                        >  },
                        >  viewStyle: {
                        >    height: 200,
                        >    backgroundColor: "pink",
                        >    width: 200,
                        >    marginVertical: 50,
                        >
                        >    // 关键设置
                        >    flexGrow: 1, // 子项先各占 200，再平分剩余高度
                        >  },
                        >});
                        >```
                        ></details>

                        3. `horizontal={true}` 时，`style` 或 `contentContainerStyle` 调不出左右间距，试着给子项加。
                    2. `<ScrollView>` 换成 `<View>` 时，原来有 `contentContainerStyle` 就可能还要嵌一层 `<View>`。

                        ><details>
                        ><summary>e.g.</summary>
                        >
                        >```jsx
                        ><ScrollView style={样式1} contentContainerStyle={样式2}>{内容}</ScrollView>;
                        >
                        >// 改成不滚动的容器，保留内外两层样式
                        ><View style={样式1}>
                        >  <View style={样式2}>{内容}</View>
                        ></View>;
                        >```
                        ></details>
            2. 获取滚动距离、内容总高度和视口高度

                >竖向滚动，不考虑额外的内容边距和回弹，最大滚动距离为 `Math.max(0, 内容总高度 - 视口高度)`。内容不足一屏时，最大滚动距离是 0。

                ```jsx
                class Demo extends React.Component {
                  contentOffsetY = 0;
                  contentSizeY = 0;
                  layoutMeasurementHeight = 0;

                  render() {
                    return (
                      <View
                        style={{ flex: 1 }}
                        onLayout={({ layout }) => { this.layoutMeasurementHeight = layout.height; }}
                      >
                        <ScrollView
                          style={{ flex: 1 }}
                          scrollEventThrottle={16}
                          onScroll={({ contentOffset }) => { this.contentOffsetY = contentOffset.y; }}
                        >
                          <View onLayout={({ layout }) => { this.contentSizeY = layout.height; }}>
                            {this.props.children}
                          </View>
                        </ScrollView>
                      </View>
                    );
                  }
                }
                ```
            3. 2.17.0 的 `<ScrollView>` 默认设了 `flexGrow: 1` 和 `flexShrink: 1`。可以在外面包 `<View>` 限制尺寸（我试过只改 `flex: 0`，没成功）。
            4. 实现随着内容高度变化而自适应滚动或不滚动

                ```jsx
                // 外层高度已确定，内容少时按实际高度展示，多时最多占满剩余高度
                <View style={{ flexShrink: 1 }}>
                  <ScrollView>{内容}</ScrollView>
                </View>;

                // 内容不够则收缩至实际高度，内容超过外层最大高度则内容滚动
                <View style={{ maxHeight: 123 }}>
                  <ScrollView>{内容}</ScrollView>
                </View>;
                ```
        9. 降级到 H5 时，同一个回调收到的参数可能不一样。先看一下两端实际传进来的对象。
        10. 注意组件嵌套过多导致的性能、渲染问题
        11. 列表里的 `key`

            1. 遇到 `componentDidMount` 触发两次，先看中间有没有卸载。即便组件类型没变，同一位置换了 `key`，React 也会卸载旧组件、挂载新组件。
            2. 需要区分同级列表项时，使用稳定且唯一的 `key={item.id}`。固定顺序的静态列表可用 `key={index}`，写成 `key="index"` 会使各项共用同一个键。
        12. 各组件转换为H5组件时，可能会多套一层节点，注意`padding`或`margin`翻倍问题
        13. React 支持 `render` 返回数组。旧项目里遇到过直接返回数组渲染异常，包一层 Fragment 后正常。

            <details>
            <summary>e.g.</summary>

            ```jsx
            // 直接返回数组
            function List() {
              return [1, 2, 3].map(item => <Text key={item}>{item}</Text>);
            }

            // 包一层 Fragment
            function ListWithFragment() {
              return (
                <>
                  {[1, 2, 3].map(item => <Text key={item}>{item}</Text>)}
                </>
              );
            }
            ```
            </details>
        14. 字符串展开

            ```tsx
            const chars = [..."字符串"]; // ["字", "符", "串"]
            const same = Array.from("字符串"); // 同样按 Unicode 码点拆开
            ```

            旧项目里遇到过展开后得到 `["字符串"]`。先看编译产物，若被转成 `[].concat("字符串")`，整个字符串就成了一项。检查 Babel 对可迭代对象的假设，或直接用 `Array.from`。这和 JSX、TSX 本身无关。
        15. `<TextInput>`

            1. 数字键盘用 `keyboardType="numeric"`，电话键盘用 `"phone-pad"`。键盘类型管输入方式，提交前仍要校验内容。
            2. 单行输入可以显式设 `multiline={false}`，这也是 2.17.0 的默认值。
            3. `onEndEditing` 表示结束编辑，`onBlur` 表示失去焦点。点击其他区域不一定会让输入框失焦。
            4. 用 `onChangeText` 取得字符串并保存。别假定 `onBlur` 一定会把输入内容传过来。
            5. Android：

                1. 部分机型上遇到过光标消不掉，设 `editable={false}` 才消失。
                2. `.blur()` 用来让输入框失焦。有些旧客户端调用后没反应。

                    当时的做法是先把 `editable` 设为 `false`，等渲染完再设回 `true`。同时改两次可能只渲染最后一次。

                    >页面有多个输入框时，焦点从一个切换到另一个也会触发 `onBlur`，此时软键盘不一定收起。
            6. iOS：

                1. 若软键盘弹起时页面没往上顶，可能挡住输入框。

                    利用`onKeyboardWillShow`事件获得软键盘弹起时高度，把输入框区域垫高；输入完毕之后再恢复高度。
            7. 书写方式：

                ```jsx
                function Input() {
                  const [data, setData] = React.useState("");
                  return (
                    <TextInput
                      multiline={false}
                      style={{
                        fontSize: 14,
                        height: 44, // 在目标机型上看一下文字有没有被裁掉
                        lineHeight: 38,
                        borderWidth: 1,
                        borderColor: "black",
                      }}
                      underlineColorAndroid="transparent"
                      onChangeText={setData}
                      value={data}
                    />
                  );
                }
                ```
        16. 条件渲染时，留意 `&&` 左边的值。

            >`show` 为布尔值 `false` 时，`show && <View />` 和 `false && <View />` 的结果都是 `false`，React 会跳过它。若左边是数字 `0`，表达式的结果也是 `0`，可能会被当成文字渲染。

            旧项目切换时遇到过多出空 `<Text>` 的情况。可以明确写成 `count > 0 ? <View /> : null`。
        17. 这里没有浏览器的 DOM。要动态显示一个浮层，可以把它放在 `new Hippy` 配置的 `entryPage` 组件里，由状态控制显隐。
        18. 同一段文字要分颜色、响应不同点击时，项目里试过 `<Text>` 嵌套。把每一段都包在 `<Text>` 里，别把裸字符串和子组件混在一起。这个写法依赖客户端支持，2.17.0 的 `TextProps` 类型也没声明支持嵌套。

            ```jsx
            import { Text } from "@hippy/react";

            <Text>
              <Text>文字1</Text>
              <Text
                style={{ color: "red" }}
                onClick={() => {
                  console.log('点到我了')
                }}
              >
                文字2
              </Text>
              <Text>文字3</Text>
            </Text>
            ```
        19. 列表项目曝光

            1. `<ListView>` 的 `onWillAppear` 表示刚露出，`onAppear` 表示整行出现。按业务要求选，2.17.0 会根据是否传了这些回调设置 Android 的 `exposureEventEnabled`。同一行滚出再滚入可能多次触发，若只记一次，用数据 id 去重。
            2. 用 `onLayout` 记下子项位置和视口高度，用 `onScroll` 记录滚动距离。e.g. 竖向滚动，子项相对内容顶部的位置是 `y`，高 `h`，视口高 `H`，向上滚了 `s`。只要 `y + h > s && y < s + H`，就有一部分落在视口内。
        20. 制作swiper

            1. 最基本的滑块

                1. `<ScrollView horizontal pagingEnabled>` 按视口宽度分页。每页宽度和滚动视口一致即可，不一定要占满屏幕。
                2. （可设置宽度）`<ViewPager>`
            2. 滚动时缩放、改变透明度的滑块

                1. 用横向 `<ScrollView>`

                    滚动时计算各项中心到视口中心的距离，按距离改缩放或透明度。停下后用 `scrollTo` 把最近的一项移到中间。

                    ><details>
                    ><summary>e.g.</summary>
                    >
                    >```tsx
                    >import { View, ScrollView } from "@hippy/react";
                    >import { useRef } from "react";
                    >
                    >export default function Slider({ children }: { children: React.ReactNode }) {
                    >  const ScrollViewRef = useRef<ScrollView | null>(null);
                    >  return (
                    >    <View style={{ height: 120 }}>
                    >      <ScrollView
                    >        horizontal={true}
                    >        scrollEventThrottle={16}
                    >        showsHorizontalScrollIndicator={false}
                    >        contentContainerStyle={{ paddingHorizontal: 16 }}
                    >        ref={ScrollViewRef}
                    >
                    >        onScroll={({ contentOffset }) => {
                    >          // 视口中心在内容里的横坐标为 contentOffset.x + 视口宽度 / 2
                    >        }}
                    >        onScrollBeginDrag={() => {
                    >          // 停止自动轮播
                    >        }}
                    >        onScrollEndDrag={() => {
                    >          // 若松手就停，补偿滚动并恢复轮播
                    >        }}
                    >        onMomentumScrollEnd={() => {
                    >          // 若有惯性滚动，等这里再处理，避免补偿两次
                    >        }}
                    >      >
                    >        {children}
                    >      </ScrollView>
                    >    </View>
                    >  );
                    >}
                    >```
                    ></details>
2. 模块

    >[模块文档](https://hippyjs.org/#/hippy-react/modules) 讲得少，具体用法看 [demo](https://github.com/Tencent/Hippy/tree/master/examples/hippy-react-demo/src/modules) 或 [源码](https://github.com/Tencent/Hippy/tree/master/packages/hippy-react/src/modules)。

    1. <a name="hippy-react-模块-动画组件"></a>动画组件

        让 `style` 里的某个属性随时间变化，JS 把动画配置交给终端执行。

        >循环动画在页面切到后台时可以先暂停，回来再恢复。组件卸载时记得销毁动画，清掉下一轮的定时器。

        1. `Animation`、`AnimationSet`

            1. 一个属性做一段动画用 `Animation`。同一个属性分几段变化，用 `AnimationSet` 把它们串起来。
            2. 多个属性同时变化，就给每个属性各配一个 `Animation` 或 `AnimationSet`，一起启动。

                多节点循环动画要**等这一轮全结束，再一起开始下一轮**。靠 `setTimeout` 估时容易跑偏。
            3. 组件重新渲染时，保留同一个动画实例，避免每次 `render` 都创建新动画。
            4. 销毁后要重播，就新建实例。`AnimationSet.destroy()` 还会销毁里面的子动画。

            - 有效执行顺序：

                1. `new Animation(配置)`
                2. 需要监听开始、结束等事件，先注册 `onAnimationStart`、`onAnimationEnd` 等回调。`.start()` 时才会注册到事件系统里。
                3. 需要调整配置时用 `.updateAnimation(配置)`，不能更换动画 `mode`。
                4. 把实例设到 `style` 对应的属性上，等视图更新后再 `.start()`。
                5. 按需 `.pause()`、`.resume()`。
                6. 不再使用时 `.destroy()`。

            ><details>
            ><summary>e.g.</summary>
            >
            >1. 单次播放
            >
            >    ```tsx
            >    import { View, Text, Animation } from "@hippy/react";
            >    import { useEffect, useState } from "react";
            >
            >    type AnimationOption = ConstructorParameters<typeof Animation>[0];
            >
            >    const DEFAULT = 1;
            >    const NEXT_VALUE = 0;
            >
            >    // 从0->1动画
            >    const animationConfig1: AnimationOption = {
            >      startValue: NEXT_VALUE,
            >      toValue: DEFAULT,
            >      duration: 3000,
            >      delay: 0,
            >      repeatCount: 0,
            >      mode: "timing",
            >      timingFunction: "ease-in-out",
            >    };
            >
            >    // 从1->0动画
            >    const animationConfig2: AnimationOption = {
            >      startValue: DEFAULT,
            >      toValue: NEXT_VALUE,
            >      duration: 3000,
            >      delay: 0,
            >      repeatCount: 0,
            >      mode: "timing",
            >      timingFunction: "ease-in-out",
            >    };
            >
            >    const DEFAULT_DEG = "90deg";
            >    const NEXT_VALUE_DEG = "0deg";
            >
            >    // 从90deg->0deg动画
            >    const animationConfigDeg_1: AnimationOption = {
            >      startValue: parseInt(DEFAULT_DEG, 10),
            >      toValue: parseInt(NEXT_VALUE_DEG, 10),
            >      valueType: "deg",
            >      duration: 3000,
            >      delay: 0,
            >      repeatCount: 0,
            >      mode: "timing",
            >      timingFunction: "ease-in-out",
            >    };
            >    // 从0deg->90deg动画
            >    const animationConfigDeg_2: AnimationOption = {
            >      startValue: parseInt(NEXT_VALUE_DEG, 10),
            >      toValue: parseInt(DEFAULT_DEG, 10),
            >      valueType: "deg",
            >      duration: 3000,
            >      delay: 0,
            >      repeatCount: 0,
            >      mode: "timing",
            >      timingFunction: "ease-in-out",
            >    };
            >
            >    export default function Demo2() {
            >      const [opacity, setOpacity] = useState<Animation | number>(DEFAULT);
            >      const [rotateY, setRotateY] = useState<Animation | string>(DEFAULT_DEG);
            >
            >      useEffect(() => {
            >        if (typeof opacity === "number") return;
            >        opacity.onAnimationEnd(() => setOpacity(Number(opacity.toValue)));
            >        opacity.start();
            >        return () => opacity.destroy();
            >      }, [opacity]);
            >
            >      useEffect(() => {
            >        if (typeof rotateY === "string") return;
            >        rotateY.onAnimationEnd(() => setRotateY(`${rotateY.toValue}deg`));
            >        rotateY.start();
            >        return () => rotateY.destroy();
            >      }, [rotateY]);
            >
            >      return (
            >        <>
            >          <View
            >            style={{
            >              backgroundColor: "red",
            >              width: 100,
            >              height: 100,
            >
            >              // 组件渲染不会取消动画设置的值
            >              opacity: opacity,
            >              transform: [{ rotateY }]
            >            }}
            >          />
            >          <Text
            >            onClick={() => {
            >              setOpacity(new Animation(animationConfig1));
            >              setRotateY(new Animation(animationConfigDeg_1));
            >            }}
            >          >
            >            opacity: 0 → 1 | rotateY: 90° → 0°
            >          </Text>
            >          <Text
            >            onClick={() => {
            >              setOpacity(new Animation(animationConfig2));
            >              setRotateY(new Animation(animationConfigDeg_2));
            >            }}
            >          >
            >            opacity: 1 → 0 | rotateY: 0° → 90°
            >          </Text>
            >        </>
            >      );
            >    }
            >    ```
            >2. 循环播放
            >
            >    1. 持续重复可以直接设 `repeatCount: -1`。2.17.0 运行时也识别 `"loop"`，但类型声明只接受数字。
            >    2. 若每轮结束后还要做其他事情，也可以单次播放，收到 `onAnimationEnd` 后再安排下一轮。下面两例在结束后等 1 秒，重置样式并创建新实例。
            >
            >
            >        1. `Animation`
            >
            >            ```tsx
            >            import { View, Animation } from "@hippy/react";
            >            import type { Style } from "@hippy/react";
            >            import React, { useEffect, useRef, useState } from "react";
            >
            >            type AnimationOption = ConstructorParameters<typeof Animation>[0];
            >
            >            // 透明度动画
            >            const opacity_DEFAULT = 0.4;
            >            const opacity_NEXT_VALUE = 0.8;
            >            const opacityConfig: AnimationOption = {
            >              startValue: opacity_DEFAULT,
            >              toValue: opacity_NEXT_VALUE,
            >              duration: 250,
            >              delay: 0,
            >              repeatCount: 0,
            >              mode: "timing",
            >              timingFunction: "ease-in-out",
            >            };
            >
            >            interface Props {
            >              children: React.ReactNode;
            >              style?: Style;
            >              callback?: () => void;
            >              // 起止值相同时只设置样式，不播放动画
            >              opacity?: { startValue?: number; toValue?: number; duration?: number };
            >            }
            >            export default function AnimationCmp(props: Props) {
            >              const { children, style, callback, opacity: opacityValues } = props;
            >
            >              // 透明度动画
            >              const startValue = opacityValues?.startValue ?? opacity_DEFAULT;
            >              const toValue = opacityValues?.toValue ?? opacity_NEXT_VALUE;
            >              const duration = opacityValues?.duration ?? opacityConfig.duration;
            >              const [opacity, setOpacity] = useState<Animation | number>(startValue);
            >              const [round, setRound] = useState(0);
            >              const onEnd = useRef(callback);
            >              useEffect(() => { onEnd.current = callback; }, [callback]);
            >
            >              useEffect(() => {
            >                if (startValue === toValue) {
            >                  setOpacity(startValue);
            >                  return;
            >                }
            >                setOpacity(new Animation({ ...opacityConfig, startValue, toValue, duration }));
            >              }, [startValue, toValue, duration, round]);
            >
            >              useEffect(() => {
            >                if (typeof opacity === "number") return;
            >                let timer: ReturnType<typeof setTimeout> | undefined;
            >                opacity.onAnimationEnd(() => {
            >                  timer = setTimeout(() => {
            >                    onEnd.current?.();
            >                    setRound(n => n + 1);
            >                  }, 1000);
            >                });
            >                opacity.start();
            >                return () => {
            >                  if (timer !== undefined) clearTimeout(timer);
            >                  opacity.destroy();
            >                };
            >              }, [opacity]);
            >
            >              return (
            >                <View style={[style ?? {}, { opacity }]}>
            >                  {children}
            >                </View>
            >              );
            >            }
            >            ```
            >        2. `AnimationSet`
            >
            >            ```tsx
            >            import { View, Animation, AnimationSet } from "@hippy/react";
            >            import type { Style } from "@hippy/react";
            >            import React, { useEffect, useRef, useState } from "react";
            >
            >            // 放大动画
            >            const scale_DEFAULT = 0;
            >            const scale_NEXT_VALUE = 1;
            >
            >            interface Props {
            >              children: React.ReactNode;
            >              style?: Style;
            >              callback?: () => void;
            >            }
            >
            >            export default function TheAnimation3(props: Props) {
            >              const { children, style, callback } = props;
            >
            >              // 放大动画
            >              const [scale, setScale] = useState<AnimationSet | number>(scale_DEFAULT);
            >              const onEnd = useRef(callback);
            >              useEffect(() => { onEnd.current = callback; }, [callback]);
            >              useEffect(() => {
            >                if (typeof scale !== "number") {
            >                  let timer: ReturnType<typeof setTimeout> | undefined;
            >                  scale.onAnimationEnd(() => {
            >                    timer = setTimeout(() => {
            >                      onEnd.current?.();
            >                      setScale(scale_DEFAULT);
            >                    }, 1000);
            >                  });
            >                  scale.start();
            >                  return () => {
            >                    if (timer !== undefined) clearTimeout(timer);
            >                    scale.destroy();
            >                  };
            >                } else {
            >                  setScale(
            >                    new AnimationSet({
            >                      virtual: false,
            >                      children: [
            >                        {
            >                          animation: new Animation({
            >                            startValue: scale_DEFAULT,
            >                            toValue: scale_NEXT_VALUE + 0.2,
            >                            duration: 250,
            >                            delay: 2500,
            >                            repeatCount: 0,
            >                            mode: "timing",
            >                            timingFunction: "ease-in-out",
            >                          }),
            >                          follow: false,
            >                        },
            >                        {
            >                          animation: new Animation({
            >                            startValue: scale_NEXT_VALUE + 0.2,
            >                            toValue: scale_NEXT_VALUE - 0.1,
            >                            duration: 250,
            >                            delay: 0,
            >                            repeatCount: 0,
            >                            mode: "timing",
            >                            timingFunction: "ease-in-out",
            >                          }),
            >                          follow: true,
            >                        },
            >                        {
            >                          animation: new Animation({
            >                            startValue: scale_NEXT_VALUE - 0.1,
            >                            toValue: scale_NEXT_VALUE + 0.05,
            >                            duration: 200,
            >                            delay: 0,
            >                            repeatCount: 0,
            >                            mode: "timing",
            >                            timingFunction: "ease-in-out",
            >                          }),
            >                          follow: true,
            >                        },
            >                        {
            >                          animation: new Animation({
            >                            startValue: scale_NEXT_VALUE + 0.05,
            >                            toValue: scale_NEXT_VALUE,
            >                            duration: 150,
            >                            delay: 0,
            >                            repeatCount: 0,
            >                            mode: "timing",
            >                            timingFunction: "ease-in-out",
            >                          }),
            >                          follow: true,
            >                        },
            >                      ],
            >                      repeatCount: 0,
            >                    })
            >                  );
            >                }
            >              }, [scale]);
            >
            >              return (
            >                <View style={[style ?? {}, { transform: [{ scale }] }]}>
            >                  {children}
            >                </View>
            >              );
            >            }
            >            ```
            >3. 传入新的 props，单次播放。这里用 `translateYValues` 的对象引用区分两次播放。父级每次渲染都传新对象就会重新播放，只在需要重播时再换对象。
            >
            >    ```tsx
            >    import { Animation, View } from "@hippy/react";
            >    import type { Style } from "@hippy/react";
            >    import React, { useCallback, useEffect, useLayoutEffect, useRef, useState } from "react";
            >
            >    // 生成稳定的函数（返回的同一函数）
            >    function usePersistCallback<T extends (...args: any[]) => any>(rawFunc: T) {
            >      const func = useRef(rawFunc);
            >
            >      useLayoutEffect(() => {
            >        func.current = rawFunc;
            >      });
            >
            >      return useCallback((...args: Parameters<T>): ReturnType<T> => {
            >        return func.current(...args);
            >      }, []);
            >    }
            >
            >    // 位移动画
            >    const translateYConfig = {
            >      duration: 500,
            >      delay: 0,
            >      repeatCount: 0,
            >      mode: "timing",
            >      timingFunction: "ease-in-out",
            >    } as const;
            >
            >    interface Props {
            >      children: React.ReactNode;
            >      style?: Style;
            >      callback?: () => void;
            >      // 起止值相同时只设样式，调用 errCallback
            >      errCallback?: () => void;
            >      translateYValues: { startValue: number; toValue: number };
            >    }
            >
            >    export default function TheAnimation(props: Props) {
            >      const { children, style, callback, errCallback, translateYValues } = props;
            >      const [translateY, setTranslateY] = useState<Animation | number>(translateYValues.startValue);
            >      const onEnd = usePersistCallback(() => callback?.());
            >      const onSkip = usePersistCallback(() => errCallback?.());
            >
            >      useEffect(() => {
            >        const { startValue, toValue } = translateYValues;
            >        if (startValue === toValue) {
            >          setTranslateY(startValue);
            >          onSkip();
            >          return;
            >        }
            >        setTranslateY(new Animation({ ...translateYConfig, startValue, toValue }));
            >      }, [translateYValues, onSkip]);
            >
            >      // 等实例绑定到视图后再开始。中途传入新配置或卸载时，销毁上一段动画。
            >      useEffect(() => {
            >        if (typeof translateY === "number") return;
            >        translateY.onAnimationEnd(() => {
            >          setTranslateY(Number(translateY.toValue));
            >          onEnd();
            >        });
            >        translateY.start();
            >        return () => translateY.destroy();
            >      }, [translateY, onEnd]);
            >
            >      return (
            >        <View style={[style ?? {}, { transform: [{ translateY }] }]}>
            >          {children}
            >        </View>
            >      );
            >    }
            >    ```
            ></details>

            - Tips（bug？）

                中途 `updateAnimation` 如果把 `startValue` 重设成原来的起点，画面可能跳回去。上例直接替换动画，如果要平滑衔接，得先确定当前的位置。
        2. [`setNativeProps`](https://hippyjs.org/#/style/setNativeProps?id=setnativeprops)

            直接更新终端视图，省掉一次 React 渲染。React 里的状态不会跟着变。后续 React 再更新同一个样式属性时，可能覆盖这里设置的值。

            ><details>
            ><summary>e.g.</summary>
            >
            >```tsx
            >import { View, UIManagerModule } from "@hippy/react";
            >import { useRef } from "react";
            >
            >export default () => {
            >  const ViewRef = useRef<View | null>(null);
            >
            >  return (
            >      <View
            >        style={{ width: 100, height: 100, backgroundColor: "red" }}
            >        ref={ViewRef}
            >        onClick={() => {
            >          ViewRef.current &&
            >            UIManagerModule.getElementFromFiberRef?.(ViewRef.current)?.setNativeProps?.({
            >              style: { backgroundColor: "blue" },
            >            });
            >        }}
            >      />
            >  )
            >}
            >```
            ></details>
    2. `AsyncStorage`

        异步、持久化的键值存储。e.g. `await AsyncStorage.setItem("tab", "1")`，再用 `await AsyncStorage.getItem("tab")` 读取。

        1. Hippy

            读写接口返回 Promise。应用内多个页面共用存储，键名最好加上业务前缀。
        2. H5

            `@hippy/react-web` 2.17.0 底层用 `window.localStorage`，对外仍返回 Promise。键不存在时，`getItem` 得到空字符串，原生 `localStorage.getItem` 则返回 `null`。
    3. `BackAndroid`

        监听 Android 返回操作，在交给系统处理前决定要不要拦截。

        1. 开启监听，保存返回值 `const subscription = BackAndroid.addListener(handleBack)`。

            >同一个处理函数只注册一次。注册了多个不同的函数，后注册的先执行。

            `handleBack` 同步返回 `true` 表示已处理，后面的监听函数不再执行。返回 `false` 继续找下一个监听函数，都没拦截才执行默认返回操作。
        2. 页面退出时用 `subscription.remove()`，或 `BackAndroid.removeListener(handleBack)`。

            >移除时要传注册时的同一个函数。临时写一个 `() => false`，移除不了之前的监听。

        - iOS 上 `BackAndroid` 不生效。要监听或拦截从屏幕边缘滑动返回的手势，得跟客户端约好怎么处理。
    4. `Clipboard`

        读取或写入剪贴板
    5. `ConsoleModule`

        提供了将前端日志输出到iOS终端日志和Android logcat的能力。（Hippy 2.10.0之后，`console`不再能输出至终端日志）
    6. `Dimensions.get("window")`、`Dimensions.get("screen")`

        前者取 Hippy Root View 尺寸，后者取屏幕尺寸。Android 旧版还要留意，`screen` 的 `statusBarHeight` 用物理像素，`window` 的用 dp，不能直接混算。

        - 按照设计稿等比例宽高：

            1. 自由放大缩小

                1. `width: 设计稿此物体宽 / 设计稿总宽 * Dimensions.get("window").width`
                2. `height: (设计稿此物体高 / 设计稿此物体宽) * 前面的width`
            2. 间距固定、单个物体占满：

                1. `width: Dimensions.get("window").width - 固定宽度`
                2. `height: (设计稿此物体高 / 设计稿此物体宽) * 前面的width`
            3. 间距固定、多个物品平均占满：

                1. `width: (容器宽度 - 左边距 - 右边距 - (个数 - 1) * 项间距) / 个数`
                2. `height: (设计稿此物体高 / 设计稿此物体宽) * 前面的width`

        >父级已满屏时，`position: "absolute"` 的子级设 `top: 0; bottom: 0;` 就能撑满高度，`left: 0; right: 0;` 撑满宽度，省得读 `Dimensions.get("window")`。

        - Tips（bug？）

            1. Android 全面屏的 `Dimensions.get('window').height`（横屏看 `width`）可能扣掉状态栏高度。

                >React Native 也碰到过。刘海、水滴、挖孔区域通常在状态栏，有的机型算窗口高度时扣掉了，实际页面却能画到那儿。

                网上有按窗口高宽比识别全面屏、统一加回状态栏高度的做法，我觉得不妥。尽量用 flex 布局。确实要尺寸，在最外层满屏 `<View>` 上用 `onLayout` 异步拿实际宽高。
    7. `ImageLoaderModule`

        对远程图片进行相应操作：获取图片大小、预加载图片。
    8. `NetInfo`

        获取网络状态
    9. `NetworkModule`

        网络相关的模块，目前主要是操作cookie。
    10. `PixelRatio`

        `PixelRatio.get()` 返回设备像素与逻辑像素之比。
    11. `Platform`

        判断平台
    12. `StyleSheet`（`.hairlineWidth`、`.create()`）

        `StyleSheet.create()` 组织样式，`StyleSheet.hairlineWidth` 可用来画细线。
    13. `UIManagerModule`

        提供了操作UI相关的能力。

    - 引入base64

        >项目若已经配了按体积把小图转成 base64 的规则，直接 `import` 即可。是否转换和体积上限取决于 webpack 配置。

        旧项目装了 `url-loader`，还可以显式指定 loader。e.g. `import defaultSource from "!!url-loader!./defaultSource.jpg"`。`!!` 会跳过配置文件里匹配到的其他 loader。
3. 自定义组件、自定义模块

    1. 自定义组件

        先在客户端注册组件，再用 `nativeName` 指定对应的名字。

        >e.g. `<div nativeName="LinearGradientView">`、`<ul nativeName="RapidListView" dataSource="数据"><li nativeName="RapidListViewItem">{模板}</li></ul>`
    2. 自定义模块

        1. 和客户端约好模块名、方法名、参数及返回值，在客户端实现并注册模块。
        2. 在 JS 层封装调用接口。e.g. `callNative("PlayerModule", "pause")`，要拿结果用 `await callNativeWithPromise("PlayerModule", "getState")`，记得处理调用失败的情况。
        3. 导出封装好的方法给业务用。
4. 与 Native 通信。`import { callNative, callNativeWithPromise } from "@hippy/react"` 引入的是 Bridge 接口。部分内置模块还可以由 C++ 直接向 JS 引擎暴露接口。

    >H5 和 Native 通信的做法见 [WebView 提供的通信接口](../Hybrid前端开发/README.md#native提供给hybrid宿主环境webview)。
5. 手势系统（点击事件、触屏事件）

    手势事件可以加在 `<View>` 等组件上。自己封装组件时，别忘了把要用的事件传到实际响应手势的节点上。

    1. 点击事件

        1. `onClick`：点击
        2. `onPressIn`：开始触屏
        3. `onPressOut`：结束触屏
        4. `onLongClick`：长按

        - 回调参数：

            ```js
            function handleClick(event) {
              // id 是目标控件的 id，currentTarget 是当前处理事件的节点
              console.log(event.name, event.id, event.currentTarget);
            }
            ```
    2. 触屏事件

        1. `onTouchDown`：开始触屏
        2. `onTouchMove`：移动手指（持续触发回调）
        3. `onTouchEnd`：结束触屏
        4. `onTouchCancel`：被中断触屏

            若触发`onTouchCancel`则不触发`onTouchEnd`。

        - 回调参数：

            ```js
            function handleTouch(event) {
              // 触点相对根视图的横坐标、纵坐标
              console.log(event.name, event.id, event.page_x, event.page_y);
            }
            ```

    - 事件

        1. 事件冒泡

            点击、触屏事件都可以从目标组件向父级冒泡，逐级触发回调。

            1. 冒泡阶段回调返回 `false`，继续向上冒泡。返回 `true`，停止冒泡。
            2. 没有返回布尔值时，看 Hippy 初始化的 `bubbles` 设置（2.10.1 起支持）。默认是 `false`，即当前回调处理完就停。
            3. 显式调用 `event.stopPropagation()` 会阻止继续传播，即使回调返回 `false`。

            >注意使用UI库时，某些组件是否进行事件冒泡拦截。e.g. 大部分`<Button>`的实现，点击事件不会继续向上冒泡。
        2. 事件捕获

            在事件名后加 `Capture`，e.g. `onClickCapture`、`onTouchDownCapture`。这里要给目标节点也加上对应的捕获回调，只给祖先加可能收不到。捕获时由外向内，调用 `stopPropagation()` 会阻止后续阶段。
        3. 事件拦截

            父级容器可以拦截子级的手势。留意这是终端在分发手势时做的，和 JS 回调里阻止冒泡是两回事。

            1. `onInterceptTouchEvent`：

                1. `true`：

                    1. 拦截所有手势事件（点击事件+触屏事件）。
                    2. 子组件已经在处理触摸，父级才设 `onInterceptTouchEvent={true}`，子组件会收到一次 `onTouchCancel`（若已注册）。
                2. `false`（默认）：不拦截
            2. `onInterceptPullUpEvent={true}` 用于拦截上滑。手指开始上滑后，后续触屏事件交给父级，子级仍可响应普通点击。旧版客户端上要实测是否生效。
        4. 事件穿透

            >事件穿透指上层视图盖住了下层，点击却落在下层。下面是当时项目里的表现。

            1. 上层节点没监听事件时，有时能点到下面的组件。
            2. 上层节点监听了事件，通常会接住点击。

            >布局复杂时，即使没加监听，也可能挡住下层。别直接套用网页里 `pointer-events: none` 的经验。

            - Hippy 根视图下还有 Native 视图时，当时测到：

                1. Android，若设置了监听事件，则不穿透，否则穿透
                2. iOS，设不设置监听事件，都不穿透

            - 需要控制命中区域时，可试试 `<View>` 的 `pointerEvents`，在项目用的 SDK 上分别验证父级和子级能否收到点击。
6. 终端事件

    ```jsx
    import { useEffect } from "react";
    import { HippyEventEmitter } from "@hippy/react";

    function useRotate() {
      useEffect(() => {
        const emitter = new HippyEventEmitter();
        // 监听终端发出的 rotate 事件
        const subscription = emitter.addListener("rotate", evt => console.log(evt));
        return () => subscription.remove();
      }, []);
    }
    ```

    1. `rotate`
    2. `dealloc`
    3. `destroyInstance`
    4. `onSizeChanged`

        部分 Android 机型一进页面就会触发 `onSizeChanged`，收到这个事件不一定是用户转了屏幕。
7. 样式

    >1. Hippy的还原设计稿方案，与客户端的方案基本一致：[适配布局（与设计师协作思路）](../还原设计稿/README.md#适配布局与设计师协作思路)。
    >2. 写法和 [React Native 样式](https://reactnative.dev/docs/style) 接近，支持的属性和取值有差异。
    >3. 注意属性值要求是`Number`还是`String`，要严格遵守，不能互换。
    >4. 部分属性仅支持部分组件。如：`backgroundImage`仅支持`<View>`、不支持 ~~`<Text>`~~。

    1. 长度单位

        尺寸通常写无单位的数字，表示 Android 的 dp 或 iOS 的 pt。这里的宽高不用百分比、`px/em/rem/vw/vh`。

        - 画一条细线：

            `1 / PixelRatio.get()` 对应一个物理像素的逻辑长度。`0.5` 在 2 倍屏上是一像素，换个像素比就未必了。不同端对小数的取整也可能不同。

            ```jsx
            import { View, PixelRatio, StyleSheet } from "@hippy/react";

            <View style={{ height: 1 / PixelRatio.get(), backgroundColor: "#ccc" }} />;
            // 或者用框架提供的细线宽度，值随设备变化
            <View style={{ height: StyleSheet.hairlineWidth, backgroundColor: "#ccc" }} />;
            ```
        - 响应式。按 375 宽的设计稿等比换算，窗口超过 480 后不再放大。窗口尺寸改变时，记得重新计算并触发渲染。

            ```ts
            import { Dimensions } from "@hippy/react";

            export function pt(p: number, needInteger = false) {
              const scale = Math.min(Dimensions.get("window").width, 480) / 375;
              const value = p * scale;
              return needInteger ? Math.round(value) : value;
            }
            ```

    >`left/right` 是物理方向，`start/end` 随排版方向变化。只有从左往右排时，水平方向的 `start` 才在左边。用逻辑方向前先确认客户端支持。

    2. 盒模型

        >类似 CSS 的 `box-sizing: border-box`。`width` 包含内容、左右 `padding` 和左右 `border`，不包含 `margin`。高度同理。

        1. `width`
        2. `height`
        3. `max/min`+`Width/Height`

            - Tips（bug？）

                1. `minWidth/minHeight`、`maxWidth/maxHeight` 限制的是组件自身尺寸。看起来没生效时，先用 `onLayout` 量一下父子节点，区分容器变大和内容溢出。
                2. 旧项目里遇到过加上子节点后，父级最小宽度像是又加了一遍 `padding`、`border`。`flexWrap` 换行时，还遇到过每行都像设了 `minHeight`。这几种组合要在两端单独验一下。
        4. `border`

            1. 宽度（`Number`）

                1. `borderWidth`

                    >仅能设置为相同数值。
                2. `borderTopWidth`
                3. `borderRightWidth`
                4. `borderBottomWidth`
                5. `borderLeftWidth`
            2. 颜色

                属性值为颜色字符串。

                1. `borderColor`
                1. `borderTopColor`
                1. `borderRightColor`
                1. `borderBottomColor`
                1. `borderLeftColor`
            3. `borderStyle`

                1. `'solid'`（默认）
                1. `'dotted'`
                1. `'dashed'`
        5. `padding`（`Number`）

            1. `padding`

                >仅能设置为相同数值。优先级最低。
            2. `paddingVertical`

                >仅能设置为相同数值。
            3. `paddingHorizontal`

                >仅能设置为相同数值。
            4. `paddingTop`
            5. `paddingRight`
            6. `paddingBottom`
            7. `paddingLeft`
        6. `margin`（`Number`）

            1. `margin`

                >仅能设置为相同数值。
            2. `marginVertical`

                >仅能设置为相同数值。
            3. `marginHorizontal`

                >仅能设置为相同数值。
            4. `marginTop`
            5. `marginRight`
            6. `marginBottom`
            7. `marginLeft`
    3. 布局（flex）

        这里默认用 flex 布局，省略 `display: "flex"`。

        >与CSS的[flex](../HTML+CSS学习笔记/弹性盒子（Flexbox）.md#flex语法)略有不同。

        1. Flex容器

            1. `flexDirection`：决定主轴的方向。

                1. `"row"` 沿水平方向排列，通常从左往右。CSS 的 `flex-direction` 默认是 `row`。
                2. `'column'`（默认）：垂直方向，起点在上沿。
            2. `flexWrap` 决定主轴方向排不下时是否换行，`"nowrap"` 不换行，`"wrap"` 换行。
            3. `justifyContent`：子项在主轴上的对齐方式（与轴的方向有关）。

                >默认 `"flex-start"`，从主轴起点开始排。
            4. `alignItems`：子项在侧轴上的对齐方式（与轴的方向有关）。

                默认 `"stretch"`。CSS 的 `align-items` 初始值是 `normal`，在 flex 布局中通常也表现为拉伸。
            5. `alignContent` 管多行在侧轴上的分布，要换行且侧轴有多余空间才容易看出效果。

                >Hippy 2.17.0 的布局引擎默认是 `"flex-start"`。旧客户端遇到过不生效的情况。`alignItems` 管的是各行内部的子项，代替不了 `alignContent`。
        2. Flex子项

            >伸缩看主轴，`alignSelf` 看侧轴。

            1. `flex` 用一个数字控制子项如何伸缩。

                1. `0`（默认）不伸也不缩，按指定的宽高或内容大小占位。

                    >内容太多时可能溢出父级。需要时用 `flexShrink: 1` 允许它缩小。
                2. 正整数。父级主轴尺寸确定、子项没另设基准值和最小、最大尺寸时，扣掉固定项和间距，按各自的 `flex` 比例分剩余空间。e.g. 剩下 300，两个子项分别设 `flex: 1`、`flex: 2`，各分到 100、200。

                    >这种情况下，`flex: n` 可以按 `flexGrow: n, flexShrink: 1, flexBasis: 0` 理解。

                3. `-1` 空间够时按原本尺寸占位，不够时参与收缩。收缩到能放下就停，仍受 `minWidth/minHeight` 限制。

                    适合可变元素后面紧跟着内容的情况。

                    >这里相当于 `flexGrow: 0, flexShrink: 1`。Web CSS 的 `flex` 不能写成负数。
                >只有一个子项需要占满主轴剩余空间时，给它设 `flex: 1`。侧轴尺寸没固定时，可用 `alignSelf: "stretch"` 拉伸。

            >在上面的条件下，都设 `flex: 1`，各项从 0 开始分，通常**一样大**。都设 `flexGrow: 1`，先按各自的基准尺寸占位，再平分剩余空间，最后**不一定一样大**。

            2. `flexGrow`：伸缩项目扩展的能力。

                默认：`0`。

                >与CSS的`flex-grow`表现一致。
            3. `flexShrink`：伸缩项目收缩的能力。

                默认：`0`（CSS的`flex-shrink`默认：`1`）。

                >与CSS的`flex-shrink`表现一致。

                - 上面是可变内容，下面固定。父级高度已确定时，让上面这部分可以收缩，内容超出后在里面滚动。

                    ```jsx
                    <View style={{ flex: 1 }}>
                      <View style={{ flexShrink: 1 }}>
                        <ScrollView>{内容}</ScrollView>
                      </View>
                      <Text>固定内容</Text>
                    </View>
                    ```
            4. `flexBasis`：伸缩基准值。

                >与CSS的`flex-basis`表现一致。
            5. `alignSelf`：单个子项覆盖父元素的`alignItems`。

                >与CSS的`align-self`表现一致。
            >无效属性：~~`order`~~
    4. 颜色

        >包括所有颜色，如：border、字体、background、阴影。

        1. rgb

            e.g. `'#f0f'`、`'#ff00ff'`、`'rgb(255, 0, 255)'`
        2. rgba

            e.g. `"#f0f8"` 的 alpha 约 0.53，`"#ff00ff80"` 和 `"rgba(255, 0, 255, 0.5)"` 的 alpha 约 0.5。八位十六进制颜色的最后两位表示 alpha，`00` 完全透明，`ff` 完全不透明。
        3. hsl

            e.g. `'hsl(0, 33%, 69%)'`
        4. hsla

            e.g. `'hsla(0, 33%, 69%, 0.5)'`
        5. `'transparent'`

            >没有`'none'`，只能用`'transparent'`覆盖回无背景色。
        6. 颜色名字，e.g. `"red"`。
    5. 字体

        1. `fontSize`
        2. `lineHeight`
        3. `color`
        4. `fontWeight`
    6. `transform: [{ 属性1: 值1 }, {属性2: 值2}]`

        >属性值是`object[]`。
    7. `backfaceVisibility`

        元素背面朝向观察者时是否可见。

        1. `'visible'`（默认）
        2. `'hidden'`
    8. 定位

        1. `position`

            1. `'relative'`（默认）
            2. `'absolute'`

                1. 以父级为参照定位。e.g. `left: 0, top: 0`，从父级 `border` 内沿量到子级 `margin` 外沿。

                    >网页里的绝对定位还要找包含块，不一定是直接父级。

            - 这里不支持 `position: "fixed"`。要固定在视口里，把浮层放到滚动内容外面。

                1. 浮层和滚动区域是兄弟节点

                    ```jsx
                    <View style={{ flex: 1 }}>
                      <ScrollView style={{ flex: 1 }}>{内容}</ScrollView>
                      <View style={{ position: "absolute", top: 0, left: 0, right: 0 }}>
                        <Text>固定在顶部</Text>
                      </View>
                    </View>
                    ```
                2. 浮层铺满父级，内容水平、垂直居中

                    ```jsx
                    <View style={{ flex: 1 }}>
                      <View style={{
                        position: "absolute", top: 0, bottom: 0, left: 0, right: 0,
                        justifyContent: "center", alignItems: "center"
                      }}>
                        <Text>水平、垂直居中</Text>
                      </View>
                    </View>
                    ```
            - 全屏居中、贴顶、贴底时，父级要在相应方向撑满屏幕，不一定是最外层。因为 `absolute` 相对父级定位，Android 还会裁掉超出父级的部分。
        2. `top`
        3. `right`
        4. `bottom`
        5. `left`
    9. `zIndex`

        同一父级下的节点，`zIndex` 相同时通常后写的盖在前面写的上面。想调整遮挡顺序，先找到这两块区域对应的兄弟节点。

        1. `0`（默认）

            >和 CSS 的 [层叠上下文](../HTML+CSS学习笔记/README.md#层叠上下文stacking-context) 略有不同。可以把每个 Hippy 组件都看成独立的层叠上下文，默认层叠顺序为 `0`。只有兄弟节点能直接比前后。
        2. `「整数」`
    10. `overflow`

        >普通 `<View>` 用 `overflow` 控制是否裁剪。`<ScrollView>` 内部也会设 `overflow: "scroll"`，只给普通 `<View>` 加这个样式，得不到完整的滚动功能。

        子元素超过父容器的宽度/高度后的显示情况。

        1. `"visible"` 显示超出的部分，iOS 上 `<View>` 默认如此。
        2. `"hidden"` 裁剪超出的部分，Android 上 `<View>` 默认如此。

            1. Android机型

                1. 父级通常会裁掉超出的子级。少数客户端组件要显式设 `overflow: 'hidden'` 才裁。

                    若要让子节点超出某一层显示，可以把它移到不受这层裁剪的共同祖先里。
                2. 但对于`border`等，父级还是需要`overflow: hidden`才能不被子级盖住。

                - 首项 `marginLeft: -x` 或末项 `marginRight: -y` 被裁，给父级补 `paddingLeft: x` 或 `paddingRight: y`。
    11. 背景

        >不能直接 ~~`background`~~，无效果。

        1. `backgroundImage`

            >1. 网络图片用完整地址。本地图片要经打包工具处理成客户端能识别的地址。
            >2. 仅针对`<View>`等。

            e.g. `backgroundImage: imageUri`。
        2. `backgroundPositionX`
        3. `backgroundPositionY`
        4. `backgroundColor`

        - 实现背景图某些效果

            1. 本地图片作背景。假定打包后图片地址为 `imageUri`，有以下几种写法：

                ```jsx
                <View style={{ width: 200, height: 100 }}>
                  <Image source={{ uri: imageUri }} style={{ position: "absolute", top: 0, left: 0, width: 200, height: 100 }} />
                  <Text>内部文字</Text>
                </View>
                ```

                或

                ```jsx
                <Image source={{ uri: imageUri }} style={{ width: 200, height: 100 }}>
                  <Text>内部文字</Text>
                </Image>
                ```

                或

                直接在父级 `<View>` 的 `style` 里设 `backgroundImage: imageUri`。
            2. 实现图片repeat效果

                `<Image>`的`resizeMode`（`cover`、`contain`、`stretch`、`repeat`、`center`）类似CSS的`object-fit`+`background-repeat`属性，但没有CSS那么多效果组合。

                ```jsx
                <Image
                  style={{ width: 200, height: 100 }}
                  source={{ uri: imageUri }}
                  resizeMode="repeat"
                />
                ```
    12. 外边框圆角（`Number`）

        1. `borderRadius`

            >仅能设置为相同数值。

            - Tips（bug？）

                1. 可能不支持`<Text>`。
                2. 项目里的 Android `<LinearGradientView>` 设 `borderRadius` 没生效，后来统一在外层设 `borderRadius` 和 `overflow: "hidden"`。
        2. `borderTopLeftRadius`、`borderTopRightRadius`、`borderBottomRightRadius`、`borderBottomLeftRadius`

            - Tips（bug？）

                1. Android 单独设置某个角时，遇到过 `overflow: "hidden"` 裁剪不对。
                2. Android 的 `<LinearGradientView>`（nativeName="LinearGradientView"）单独设某个角也可能无效。移到外层配合 `overflow: 'hidden'` 试试，仍要留意上一条的问题。
                3. iOS 上 4 个角的值不同时，遇到过 `backgroundColor` 渲染有问题。若能复现，可以考虑：

                    1. 切图处理
                    2. 用一个子节点设置`borderRadius`模拟

                        ```tsx
                        <View>
                          <View style={{ paddingBottom: 10, backgroundColor: "#eee" }}><Text>上半部分</Text></View>
                          <View style={{ marginTop: -10 }}>
                            <View style={{
                              borderRadius: 5,
                              height: 10,
                              backgroundColor: "#fff",
                              position: "absolute",
                              top: 0,
                              left: 0,
                              right: 0,
                            }} />
                            <View style={{ backgroundColor: "#fff", marginTop: 5 }}><Text>下半部分</Text></View>
                          </View>
                        </View>
                        ```

                ><details>
                ><summary>e.g. 也遇到过能正常单独设圆角的情况</summary>
                >
                >```js
                >const tag = {
                >  position:'absolute',
                >  top: -pt(1.5),
                >  left: -pt(1.5),
                >  height: pt(16),
                >  paddingHorizontal: pt(6),
                >  backgroundColor:'#EA392C',
                >
                >  borderTopLeftRadius: pt(8),
                >  borderBottomRightRadius: pt(8),
                >}
                >```
                ></details>
    13. `opacity`
    14. 阴影

        1. `boxShadow`+后缀

            >直接`boxShadow: '属性'`无效。

            ```js
            const shadowStyle = {
              boxShadowOpacity: 0.6,
              boxShadowRadius: 5,
              boxShadowOffsetX: 10,
              boxShadowOffsetY: 10,
              boxShadowSpread: 1, // 这里仅 iOS 支持
              boxShadowColor: "#4c9afa",
            };
            ```

            效果不好。若达不到要求，则改为切图实现。
        2. `textShadow`+后缀

            >直接`textShadow: '属性'`无效。

            `textShadowColor` 设颜色，`textShadowOffset` 设横、纵偏移，`textShadowRadius` 控制模糊半径。当时某些客户端偏移为 0 时看不到阴影，试过给一个很小的正数。

            ><details>
            ><summary>e.g.</summary>
            >
            >```js
            >const textShadow = {
            >  textShadowColor: "#fff",
            >  textShadowOffset: { width: 0.1, height: 0.1 },
            >  textShadowRadius: 5,
            >};
            >```
            ></details>

    - 样式写法

        1. 内联样式

            e.g. `<View style={{ width: 100, height: 100, backgroundColor: 'red' }}/>`。
        2. 外部样式

            <details>
            <summary>e.g.</summary>

            ```jsx
            // 定义样式
            import { ScrollView, StyleSheet, Text } from "@hippy/react";
            const styles = StyleSheet.create({
              itemStyle: {
                width: 100,
                height: 100,
                lineHeight: 100,
                borderWidth: 1,
                borderColor: '#4c9afa',
                fontSize: 80,
                margin: 20,
                color: '#4c9afa',
                textAlign: 'center'
              },
              verticalScrollView: {
                height: 300,
                width: 140,
                margin: 20,
                borderColor: '#eee',
                borderWidth: 1
              },
            });


            // 使用
            <ScrollView style={styles.verticalScrollView}>
              <Text style={styles.itemStyle}>1</Text>
              <Text style={styles.itemStyle}>2</Text>
              <Text style={styles.itemStyle}>3</Text>
            </ScrollView>
            ```
            </details>
8. <a name="hippy-react-无障碍"></a>无障碍

    组件属性`accessible`、`accessibilityLabel`。

    1. 一张卡片只有一个操作，可以把相关文字合并到父级的无障碍说明里。若里面还有单独的按钮，要保留各自的读屏焦点和操作。
    2. 想让读屏焦点只落在父级，给父级设 `accessible={true}` 和 `accessibilityLabel`，再给只用于展示的子级设 `accessible={false}`。
    3. Tips（bug？）

        1. Android：

            1. 旧客户端上遇到过只设 `accessible`、`accessibilityLabel` 还选不中，给可交互组件绑定实际的点击事件后才选中。

                >别为了让静态文字能被读出来就绑空的 `onClick`，可能让读屏用户误以为能点击，还会影响原来的事件冒泡。
            2. 父级设 `accessible={true}` 后，子级有时仍能被单独选中。
            3. 弹窗出现后，读屏焦点有时还能移到下层组件。要和客户端一起检查弹窗打开时的焦点限制和关闭后的焦点恢复。
        2. iOS：

            1. `<Text>` 通常能直接读出内容，可以设 `accessible={false}` 关闭。其他组件按需加 `accessible`、`accessibilityLabel`。
            2. 父级设 `accessible={true}` 后，子级不再单独选中，但仍能读出各自的 `accessibilityLabel`。
9. 异常捕获

    >这里记录全局兜底上报。能在调用处恢复的错误，仍在调用处处理。

    1. 监听未捕获的异常

        ```js
        global.Hippy.on('uncaughtException', (...args) => {
          // 此处可以做错误上报
          console.error('uncaughtException', ...args);
        });
        ```
    2. 监听未处理的 Promise 拒绝

        ```js
        global.Hippy.on('unhandledRejection', (reason) => {
          console.error('unhandledRejection', reason);
        });
        ```

### hippy流程和优化（前端）
1. 总流程与优化：

    下载 JS bundle、初始化 [JS 引擎](../前端内容/基础知识.md#js引擎) → V8/JSC 执行 bundle → JS 生成 UI 指令 → Native 创建、布局和绘制视图。Root View 建好时可能还是空的。统计首屏时，先约好算首帧、骨架屏，还是首屏业务内容展示出来的时间。

    >一次优化把首屏做到 1 秒内，bundle 从 500 KB 减到 150 KB。当时下载耗时 100～300ms，引擎初始化 150ms，执行 200～400ms，首屏接口 100～300ms。预下载、复用引擎能把部分耗时移到打开页面之前，并行的时间也别重复算。
2. <details>

    <summary>3层架构</summary>

    ![Hippy整体架构2.x](./images/hippy-architecture.png)

    1. 上层：UI（JS）层，Hippy-React或Hippy-Vue负责驱动UI指令生成
    2. 中层：[C++的HippyCore](https://hippyjs.org/#/structure/core)负责抹平平台差异性、提供高性能模块

        1. 定时器、日志等部分模块把 C++ 接口暴露给 JS 引擎，减少经 Bridge 编解码和传输数据的开销。

            ![hippy图](./images/hippy-bridge.png)
        2. 其他模块仍走 Bridge。
    3. 渲染层：Android/iOS负责提供终端底层模块、组件、并与布局引擎通信。
    </details>
3. 尝试优化点

    1. 请求层优化

        1. 预请求首屏数据，让客户端加载 JS bundle 时就发请求。

            1. Native 打开页面，根据约定好的页面标识和参数预请求数据。把取数和下载、执行 JS bundle 并行起来。

                >请求方法在客户端预先配置，别让 URL 任意指定。固定参数可以写在 Hippy 包的 JSON 里，动态参数另传。
            2. 客户端缓存请求结果，按用户和请求参数区分，设置有效期。
            3. 前端通过 Bridge 取缓存。请求还没结束就等结果，超时或失败再考虑补发。

                >`Promise.any([取缓存(), 发请求()])` 两边都会启动，其中一个先成功也不会取消另一个，可能向后台重复请求。
    2. JS bundle包加载耗时优化

        >包越大，低端机执行 JS bundle 越慢，先看包体积。

        1. webpack优化

            0. 分包（vendor 或 dll）

                >基础包、业务包每次都一起下载和执行，只拆文件省不了多少时间。基础包能预置或复用时才更有意义，还要处理两份包的版本匹配。
            1. [动态加载](https://hippyjs.org/#/guide/dynamic-import)

                安装 [@hippy/hippy-dynamic-import-plugin](https://github.com/hippy-contrib/hippy-dynamic-import-plugin)。在 webpack 配置中 `const HippyDynamicImportPlugin = require("@hippy/hippy-dynamic-import-plugin")`，把 `new HippyDynamicImportPlugin()` 加到 `plugins` 数组里。Hippy 2.2 起支持加载本地分包。若只加载远程分包，SDK 至少 2.5.5、插件至少 2.0.0，`output.publicPath` 配成分包所在的目录，业务里再用 `import()`：

                ```js
                import(/* webpackMode: "lazy", webpackChunkName: "asyncComponentFromHttp" */'./AsyncComponentHttp')
                  .then((component) => {
                    this.setState({
                      AsyncComponentFromHttp: component.default || component,
                    });
                  })
                  .catch(error => console.error("加载组件失败", error));
                ```

                >H5 的 webpack 产物可以往页面插入 `<script>` 加载分包。Hippy 没有浏览器 DOM，交给配套插件和客户端加载。远程包要限制来源、校验完整性，别把请求到的字符串直接交给 `eval` 或 `new Function`。旧客户端不支持分包时，可用 `import(/* webpackMode: "eager" */ "./组件")` 把模块打进当前包。

                1. <details>

                    <summary>（一般）基于路由</summary>

                    ```js
                    import Loadable from "react-loadable";
                    import IndexPage from "./pages/IndexPage";

                    const LabelPage = Loadable({
                      loader: () => {
                        return import(/* webpackChunkName:"LabelPage" */ "./pages/LabelPage");
                      },
                      loading: () => null
                    });

                    const routes = [
                      {
                        path: "/",
                        component: IndexPage,
                        title: "首页"
                      },
                      {
                        path: "/label",
                        component: LabelPage,
                        title: "分类歌单"
                      }
                    ];

                    export default routes;
                    ```
                    </details>
                2. <details>

                    <summary>（额外可以）基于组件内业务</summary>

                    ```js
                    import(/* webpackChunkName:"video" */ "./components/Video")
                      .then(({ default: Video }) => {
                        this.setState({ Video: Video });
                      })
                      .catch(error => console.error("加载视频组件失败", error));
                    ```
                    </details>
            2. [tree shaking](../webpack学习笔记/README.md#tree-shaking)、压缩
            - 利用[webpack-bundle-analyzer](https://github.com/webpack-contrib/webpack-bundle-analyzer)分析包体积
        2. 图片优先走 CDN。小图用 base64 能少发请求，代价是包变大。

            - <details>

                <summary>CDN图片也可以考虑预请求静态资源</summary>

                JS 一开始就调 `ImageLoaderModule.prefetch(地址)` 预取首屏图片。可在构建时收集地址，把调用插到产物开头。别一次把非首屏图片都请求了，抢了首屏的带宽。
                2. 构建时生成资源列表，客户端加载 JS 时并行请求图片。
                - 客户端已有图片缓存。加载图片不慢，就省掉预请求。
                </details>
        3. 检查数据编解码的依赖，只打包页面实际用到的协议和方法。
    3. JS Bundle运行时

        >先找瓶颈。本地用 Perfdog 等客户端工具，线上看性能监控。

        1. 减少不可见视图占用的内存

            移除不可见区域的视图能省内存，切回来得重新渲染。低端机还要看上屏时间。
        2. 避免组件层级过多导致渲染层级过深（内存占用）
        3. 避免复杂渲染（帧率下降、GPU占用率高）

        >背景、圆角、裁剪（`overflow: hidden`）、描边都可能拉高 iOS、Android 的 GPU 占用，iOS 还要看 [iOS离屏渲染](../程序员的自我修养/README.md#ios的离屏渲染)。

        4. 长列表`<ListView>`优化

            >终端复用了行，JS 仍在维护整张列表的虚拟 DOM。

            列表太长时，如果客户端支持前面的自定义 `RapidListView`，可以只给 Native 传数据和模板，省掉 JS 逐行渲染。
        5. 图片按实际显示尺寸和像素比裁剪、缩放。只压小文件，解码后像素数没变，内存占用未必能降下来。
        6. 动画要单独测帧率、内存和 GPU 占用。

            >特别关注：低端机。

            动画组件（`Animation`、`AnimationSet`）、Lottie组件。

            >Lottie 里旋转、透明度变化会增加 GPU 消耗。层级深、蒙层多也加重渲染负担，可以和设计同学一起精简。
        7. 预渲染

            1. 骨架屏
            2. 提前通知Native渲染无法交互的UI，然后并行渲染真实UI后上屏替换（有待斟酌）

        - [网站性能优化](../前端内容/README.md#网站性能优化)-JS代码性能优化（JS通用）

    - Native层优化

        1. 一级页和部分高优先级页面考虑作为APP的内置包，随版本发布。
        2. JS引擎初始化耗时优化

            1. 预加载。用掉一个 Hippy 实例就预建一个空闲 JS 引擎，下次打开页面直接用。

                >预建引擎能缩短等待时间，也多占内存。给空闲引擎池设上限，内存紧张时及时回收。
            2. 复用。一个 V8 isolate 里开多个 context（上下文），各有自己的全局对象。仍要清理业务注册的回调、定时器和共享的 Native 状态。
        3. 评估切换到 [Hermes](https://github.com/facebook/hermes)（[ˈhɜrmiz]）的适配成本。
        4. 评估引入自绘引擎 [Skia](https://github.com/google/skia)。后两项都涉及客户端改造。

>可参考：[全民 K 歌跨端体系建设](https://xie.infoq.cn/article/e284b3a19e7937dc209a3d345)。

### Hippy与React Native对比
>这里对比的是当时项目用的 Hippy 2.x 和同期 React Native。下面的包体积、滑动表现和内存数据只对应那组测试。

1. 同时支持 React 和 Vue 两种前端主流框架

    hippy-react、hippy-vue 都能生成 Hippy 的 UI 指令，复用终端组件。
2. 支持复用代码到 H5 页面

    React 项目可以通过 `@hippy/react-web` 把组件渲染到 H5 页面，仍要检查各端的 API 和事件参数。
3. 运行性能

    下面这组 ListView 测试里，Hippy 滑动时的帧耗时更低。换成自己的业务，得在相同设备、数据和构建模式下重测。
4. 包体积

    图里空 APK 引入框架后，Hippy 是 3.8M，React Native 是 7.5M。简单 ListView 的 JS bundle 分别是 275K、525K。安装包和 JS bundle 要分开看。
- 其他

    1. JS 与终端的通信

        直接向 JS 引擎暴露 C++ 接口可以减少编解码开销。React Native 也支持 JSI，比较时要看实际用的是哪一版架构、哪些模块。
    2. 把部分原先由 Android、iOS 各自实现的逻辑移到 C++ 层。

        e.g. 两端共用布局计算逻辑。
    3. 手势系统

        Hippy 在组件上绑定 `onClick`、`onTouchMove` 等回调。React Native 也能在组件上处理触摸事件，`PanResponder` 还帮忙把一连串触摸整理成手势状态。
    4. 样式

        这里的 Hippy 宽高用逻辑像素，盒模型类似 `box-sizing: border-box`，默认 flex 布局。
    5. 动画

        Hippy 把动画配置一次交给终端执行。React Native 若用 JS 驱动，每帧都要传更新。`Animated` 对支持的属性可以设 `useNativeDriver: true`，同样能提前把动画配置交给终端。

- [Hippy 官网](https://hippyjs.org/#/)当时的测试图：

    1. 一个空的APK，在引入后终端包大小对比：

        ![包体积-空](./images/hippy-vs-1.png)
    2. 在前端搭建了一个最简单的 ListView 后，前端打出的 JS 的包大小对比：

        ![包体积-listview](./images/hippy-vs-2.png)
    3. ListView 滑动时的帧耗时对比：

        ![渲染性能](./images/hippy-vs-3.png)
    4. 内存占用。图中 Hippy 从 25.3M 增加了 24.2M，React Native 从 33.7M 增加了 39.8M：

        ![内存占用](./images/hippy-vs-4.png)
