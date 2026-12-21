### 水印合成
>参考：[谈谈前端水印实现的几种方式](https://developer.aliyun.com/article/859086)、[从破解某设计网站谈前端水印(详细教程)](https://juejin.cn/post/6900713052270755847)

**页面上看得见水印，下载的图也带水印吗？** 看水印加在页面上，还是已经画进了文件里。

1. 前端合成水印图

    预览方便，服务端省去合成的开销。处理大图要看设备的内存和计算能力。

    1. 只在页面展示

        在目标区域叠一层水印，或把水印图设为背景。水印图可由后端返回，也可用 Canvas、SVG 生成。叠在内容上方，留意透明度。纯装饰层可设 `pointer-events: none`、`user-select: none` 和 `aria-hidden="true"`，别挡住点击、选字和读屏。

        >页面叠层不会改动原图。用 `MutationObserver` 监听节点变化可以补回误删的水印，不能保证原图不外泄。
    2. 下载的文件也要带水印

        用 Canvas 先画原图，再画水印。调用 `toBlob` 导出合成图，检查回调里是否拿到 Blob。下载按钮得指向这份文件。默认导出 PNG，不能靠它保留 GIF 动画。

        >原图跨源时，在设 `src` 前设好 `img.crossOrigin = 'anonymous'`，图片服务也要[允许当前源读取](../../HTTP相关/README.md#corscross-origin-resource-sharing跨域资源共享)。直接把没通过跨源授权的图片画进去，页面可能看得见，导出却会抛 `SecurityError`。
2. 后端返回水印图

    如果客户端不该拿到原图，先在服务端合成，只下发带水印的版本。预览、缩略图和下载接口都要检查原图权限。

    >Node.js图片处理库：[gm](https://github.com/aheckmann/gm)、[images](https://github.com/zhangyuanwei/node-images)、[jimp](https://github.com/jimp-dev/jimp)

- 暗水印/隐水印

    将标识嵌入图像像素或变换系数，尽量减少可见变化；之后用相应算法检测或提取标识。能否经过缩放、裁剪或重新压缩后仍被识别，取决于嵌入方式。
