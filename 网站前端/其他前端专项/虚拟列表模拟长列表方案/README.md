### 虚拟列表模拟长列表方案

接口分了页，怎么越滚节点还越多？**滚动加载**只管何时取下一页，**虚拟列表**才管哪些行留在 DOM 里。两者能一起用。节点少了，取回的数据仍可能占内存。[Vue 的长列表性能说明](https://vuejs.org/guide/best-practices/performance.html#virtualize-large-lists)

#### H5 等高行怎么算

竖向列表从第 0 行算起，每行等高（含间距）。行高和可视区高度都大于 0，行数和上下缓冲的行数都是非负整数。拖滚动条可能一下跨几百行，所以每次按当前位置重算整个区间，只增删一行会错。

```js
// 返回 [start, end)，可直接用于 rows.slice(start, end)
function visibleRange(count, rowHeight, scrollTop, viewportHeight, buffer = 2) {
  const maxTop = Math.max(0, count * rowHeight - viewportHeight);
  const top = Math.min(Math.max(0, scrollTop), maxTop);
  const start = Math.max(0, Math.floor(top / rowHeight) - buffer);
  const end = Math.min(count, Math.ceil((top + viewportHeight) / rowHeight) + buffer);
  return [start, end];
}

visibleRange(0, 40, 0, 80);       // [0, 0)，空列表
visibleRange(100, 40, 80, 80, 0); // [2, 4)，底边刚好贴着行 4，行 4 不可见
visibleRange(100, 40, 85, 80, 0); // [2, 5)，行 2 和行 4 都只露出一部分
visibleRange(100, 40, 3920, 80);  // [96, 100)，底部保留上方两行缓冲
```

怎么让滚动条保持正确的总高度？

- **留在文档流。** 顶部空出 `start * rowHeight`，底部空出 `(count - end) * rowHeight`，中间正常排版。
- **脱离文档流。** 容器撑到 `count * rowHeight`，渲染区绝对定位到顶部，再下移 `start * rowHeight`。

行高不固定怎么办？先估算没渲染过的行高，渲染后用实测值替换，累加后定位首尾行。e.g. 上方有张图片加载后把那一行撑高了 30px，要保持眼前这行的位置，就得让滚动位置也补上这 30px。浏览器已经自动补过的别重复加。尺寸变了重算偏移，滚动时区间边界变了才更新节点。`requestAnimationFrame` 把 DOM 更新放到绘制前，仅包一层通常不会降低滚动回调频率。[MDN 滚动事件说明](https://developer.mozilla.org/en-US/docs/Web/API/Document/scroll_event#scroll_event_throttling)

#### 类 RN（前端维护逻辑，客户端上屏）

1. 前端按上面的方法算区间，只把区间内的视图描述交给客户端。
2. 排查内存时两边分开看。Native 可能已经复用原生视图，JS 却还一次建了整张表的视图描述。
3. 如果慢在 JS 建节点或跨端传输，且 Native 组件支持，可以只传数据和行模板，让客户端按需生成行。
