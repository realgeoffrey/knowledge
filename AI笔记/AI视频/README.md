# AI视频

## 目录
1. [真人实拍感 AI 短片试拍手册](#真人实拍感-ai-短片试拍手册)
    1. [拍摄前准备](#1拍摄前准备)
    1. [先做一个 5 秒的办公室镜头](#2先做一个-5-秒的办公室镜头)

        1. [先出单张剧照](#a先出单张剧照)
        1. [把选中的单张剧照作为视频首帧](#b把选中的单张剧照作为视频首帧)
        1. [有独立负面提示词栏时再用](#c有独立负面提示词栏时再用)
    1. [把方法转到双人走廊戏](#3把方法转到双人走廊戏)
    1. [按需要选工具](#4按需要选工具)
    1. [最省生成次数的排查顺序](#5最省生成次数的排查顺序)
    1. [推荐的制作流程](#推荐的制作流程)
1. [真人外貌还原的 MVP 拍摄清单](#真人外貌还原的-mvp-拍摄清单)

---

### 真人实拍感 AI 短片试拍手册

以[35 岁虚拟程序员四宫格](./images/35岁男程序员-四宫格.png)为例。先拍一个能看清脸、眼镜和动作的 5 秒镜头，再决定是否扩成一部短片。下文的张数、时长和机位是这次试拍的建议。社区经验没有统一对照实验，提示词也尚未在付费模型上实测。

#### 1　拍摄前准备

| 准备什么 | 最省事的做法 | 到哪一步使用 |
|---|---|---|
| 人脸与体型 | 从四宫格分别取正脸、侧脸、正面全身和背面全身。近景优先给清晰的正脸。转头镜头可另补一张同造型的 45° 半侧脸 | 生成人物在场景中的单张剧照 |
| 地点与光线 | 拍一张无人的办公室，保留窗户、台灯和桌面反射。走廊戏再拍一张从门口反望的空景 | 决定墙面、方向、透视和光源 |
| 电影首帧 | 每镜一张完整单画面，人物已在目标空间里，比例与视频一致。眼镜、手指、物件和阴影都先检查好 | 上传到图生视频的首帧位置 |
| 表演与动作 | 手机拍一段慢速排练，取景尽量接近目标机位。两人互动时手、脚和接触位置都要入画 | 给支持视频参考的模型指定动作或节奏 |
| 声音 | 留一段干净的房间底噪，另录键盘停止、衣料摩擦、鞋底落地、锁舌弹开 | 按画面中事件发生的帧剪入，统一空间感 |

![角色设定图 Character Reference Sheet](./images/35岁男程序员-四宫格.png/)

**全身照遮脸只是一种整理角色素材的方法。** 这张图左下角给服装、身材用，脸部看左上和右上。不要直接把空白脸或整张四宫格当开场画面。如果模型难以分辨不同格子的作用，先给单人正脸和环境图，衣服用文字补充。需要真实人物相似度时，优先采用本人授权的真实角度，AI 补出的侧脸只能作为设计参考。

社区有[将服装参考与人脸分开的做法](https://www.reddit.com/r/aifilmmaking/comments/1y2tugs/are_there_any_resources_to_properly_learn_this/)，也有[从四个角度组织人物资料的 GitHub 示例](https://github.com/Jango-AI-com/seedance-skill/blob/main/references/character-consistency.md)。[Runway 的人物参考指南](https://help.runwayml.com/hc/en-us/articles/40042718905875-Creating-with-Gen-4-Image-References)支持从单图起步。按镜头挑选参考，不必每次上传整套。

#### 2　先做一个 5 秒的办公室镜头

1. A　先出单张剧照

     下面按上传整张程序员四宫格来写。若只上传裁出的正脸照，把「上排两张肖像，下排仅参考身材和服装」改成「正脸照」。有办公室空景的话，放在第二张，供模型参考房间结构和窗户位置。

     ```text
     一张横向 16:9 真人剧情片剧照，完整单画面，只有一名男演员。
     人物长相依据参考图上排两张肖像，下排仅参考身材和服装。保留他的真实五官、
     短黑发和细框眼镜。藏青色棉质衬衫敞开，里面是米白T恤。

     傍晚的普通办公室。他坐在旧木桌前看笔记本电脑，双手自然落在键盘上。
     摄影机在桌子对面略偏右，坐姿眼睛高度，50mm 视角，中近景。
     人物偏画面左侧，画面右侧留出他稍后望向同事的空间。
     前景只有一小段虚焦的电脑边缘，远处能辨出半开的门。

     左侧窗户的柔和天光照亮近侧脸颊，另一侧自然暗下去。
     后方一盏暖台灯只照亮部分墙面。镜片有很淡的窗户反光，能看清眼睛。
     保留眼下细纹、自然肤色差异和肘部衣褶。克制的色彩，像现场摄影机截取的一帧。
     ```

     **检查首帧**　把图片缩到手机观看大小，再放大看眼镜腿、眼神、发际线、键盘上的手，以及袖口和桌面的接触阴影。任一处明显错误，先改静帧。参见[电影创作者讨论塑料感](https://www.reddit.com/r/aifilmmaking/comments/1yjtrh0/how_to_improve_photorealistic_cinematic_ai/)和[摄影师的现场光源测试](https://www.reddit.com/r/aifilmmaking/comments/1xi6qux/im_a_cinematographer_heres_how_i_light_in/)。

1. B　把选中的单张剧照作为视频首帧

     第一轮只测试克制的表演。镜头时长在工具界面设置，下面两段中英文选一段使用。

     ```text
     固定机位，一个连续镜头，自然速度。他停下打字，视线先移向画面右侧的人，
     头随后轻轻转过去。听了半拍，他嘴角浮起很浅的笑，轻点一下头。
     转头时，窗户在镜片上的反光随角度轻轻移动。最后留半秒静默。
     ```

     ```text
     A single locked-off shot in real time. He stops typing. His eyes shift first
     toward someone off screen right, followed by a small turn of his head.
     He listens for a beat, gives a faint smile and nods once. The window reflection
     slides gently across his glasses as he turns. Hold the final look for half a second.
     ```

     如果动作太密，先删掉点头，留下停手、抬眼和微笑。图生视频在已有首帧时应优先描述运动，见 [Runway 图生视频指南](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide)和 [Google 视频生成最佳实践](https://docs.cloud.google.com/gemini/platform/models/video/best-practice)。

1. C　有独立负面提示词栏时再用

     ```text
     3D render, waxy skin, airbrushed complexion, beauty filter, artificial rim light,
     oversharpened edges, frozen expression, changing eyeglass frames, facial warping
     ```

     [Google 的负面提示词指南](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide)建议列出要排除的现象。[Runway Gen-4 的指南](https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide)推荐正向描述。没有独立栏时直接从 B 开始，避免把一长串否定词塞进动作指令。

#### 3　把方法转到双人走廊戏

保留原有故事顺序，先用容易检查的三组镜头测试。每个剪辑点前后，都记录谁在画面哪侧、哪只手接触哪里、门轴在哪边、光从哪里来。原有三维动画可作节奏草图。若它让生成结果继承玩偶比例，改用真人慢速排练或仅提取深度、姿态信息。

| 镜头 | 首帧要先解决 | 图生视频动作词 |
|---|---|---|
| 迎面跑来 | 两人错开半步，鞋底和走廊尽头都可见 | 摄影机沿中线后退。右侧的人先迈出半步，左侧的人紧跟。鞋底踩实再蹬离，外套下摆和挂在胸前的相机稍迟摆动。 |
| 停下拉人 | 先用鞋尖碰到翘边的地毯做插入镜头，再切到一人已单膝撑地 | 左侧的人屈膝站稳，右手握住同伴左前臂，重心后移。同伴用右脚蹬地，借力站起。机位保持侧面，两人的手臂始终可见。 |
| 推门后回望 | 将侧面推背和门外回望拆开，预先确定门向外开 | 侧面镜头里，他掌心抵住她的肩胛，伸直手臂。她向前迈出两步跨过门槛，他停在门内。下一镜从门外拍，她站稳才回头。 |

**多模态参考模板**　用于支持多图和视频参考的界面。按实际上传顺序在界面里绑定素材，替换下文的标记。如果工具只支持一张首帧，就把每次切镜拆开生成。e.g.「推门后回望」先做门内侧面镜头，再用门外机位的首帧单独做回望。

```text
@图片1 只决定男主的五官、眼镜和衣着。@图片2 只决定同伴的长相和衣着。
@图片3 决定酒店走廊的空间、壁灯方向和影调。@视频1 只参考两人的站位、
手臂接触顺序、起身重心和速度。真人实拍，单一侧面中景，正常速度。
男主在左，同伴在右。男主先站稳，再握住同伴的左前臂，向后移重心。
同伴右脚踩稳地面，顺势站起。两人站稳后停留半秒。
```

使用两位自愿参与者轻缓排练，直接从单膝跪姿开始即可。先通过动作测试，再增加涌水、反光和衣物变湿等效果。将环境声延续到下一个切点，门锁扣合时压低门内的声音。参考[创作者的多图分工经验](https://www.reddit.com/r/aivideos/comments/1wl6op9/i_stopped_prompting_for_clean_shots_and_my_ai/)和[字节跳动多模态参考示例](https://seed.bytedance.com/zh/blog/seedance-2-0-%E6%AD%A3%E5%BC%8F%E5%8F%91%E5%B8%83?view_from=content_recommend)。

#### 4　按需要选工具

| 使用场景 | 工具与入口 | 怎样开始 |
|---|---|---|
| 从角色图制作剧照 | 已有的图像生成工具，或 [Runway Gen-4 References](https://help.runwayml.com/hc/en-us/articles/40042718905875-Creating-with-Gen-4-Image-References) | 先把一个人放进一个房间，确定灯光后再加第二人 |
| 云端图生视频 | [Runway Gen-4.5](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5) | 输入批准的首帧，只写表演和镜头运动 |
| 云端多素材控制 | [Seedance 官方提示词指南](https://console.volcengine.com/ark/region%3Acn-beijing/docs/seedance-2-0-prompt-guide)或[可灵全能参考说明](https://ir.kuaishou.com/zh-hant/news-releases/news-release-details/kelingaixinyidaimoxingkling-40zhengshishangxian-0) | 将人物、场景、动作逐一绑定。具体真人素材限制、可用入口和费用以所用平台为准 |
| 单人表演 | [Runway Act-Two](https://help.runwayml.com/hc/en-us/articles/42311337895827-Performance-Capture-with-Act-Two) | 用一人表演视频控制表情和手势，适合反应特写 |
| Mac 本地实验 | [dgrauet/ltx-2-mlx](https://github.com/dgrauet/ltx-2-mlx) | 这台 M1 Pro 有 16 GB 统一内存。按社区 README，LTX-2.3 int4 的权重约 12 GB，16 GB 是该配置的起点。先低分辨率短测，速度和稳定性未实测 |
| 更强的 GPU 工作站 | [Lightricks 的 ComfyUI 工作流](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/2.5/README.md) | 先试 Single Stage 图生视频，再按需要试 Union Control 的深度、轮廓或姿势参考。[官方推荐配置](https://docs.ltx.io/open-source-model/getting-started/system-requirements/)与 Mac 社区移植版不同 |
| 运镜预演 | [三维代理物运镜案例](https://github.com/sirioberati/ai-filmmaking-camera-control-seedance-2-5) | 仅在模型总是拍错机位时使用。通过简化物体演示摄影机路线，另外提供写实的人物和环境 |
| 剪辑、调色和声音 | [DaVinci Resolve](https://www.blackmagicdesign.com/cn/products/davinciresolve/) | 先剪动作，再统一肤色和黑位，最后混合声音。已有剪辑软件也可直接使用 |

#### 5　最省生成次数的排查顺序

1. **暂停就像塑料人。** 回到首帧，换掉磨皮、轮廓发光和均匀打亮的参考，给画面一处能解释明暗的窗户或灯。删除重复的极致细节形容词。
2. **暂停像真人，动起来像木偶。** 固定镜头，只留一个有动机的反应。检查先动的是眼睛、头还是全身。需要时用表演视频替换文字推测。
3. **转头换脸或眼镜变形。** 增加与目标方向接近的参考，缩小转头幅度，或在转身时切到另一张已经核对的侧面首帧。
4. **两人接触时穿模。** 检查首帧的左右手和抓握点，拆为接触特写与起身中景。每轮只改变一个条件。
5. **每镜都好看，剪起来不连贯。** 对照上镜结束帧和下镜开始帧，核对视线、动作方向、光源、道具和空间声。可参考[一位创作者的长片制作记录](https://www.reddit.com/r/aifilmmaking/comments/1v7hm7e/everything_ive_learned_after_1_year_of_ai/)。

- 推荐的制作流程

     ```
               剧本
                    ↓
          人物角色四宫格
                    ↓
          场景及摄影风格参考
                    ↓
          ChatGPT Image / Nano Banana
               制作写实电影分镜
                    ↓
          人工确认每张首帧
                    ↓
          真人动作参考 / Blender预演
                    ↓
          Seedance / 可灵 / Runway
               分镜生成视频
                    ↓
          DaVinci Resolve
          剪辑、统一调色、声音设计
                    ↓
               真人感 AI 电影
     ```

### 真人外貌还原的 MVP 拍摄清单

**共 25 张**，爸妈各 9 张，宝宝 6 张，合照 1 张。示例人物均由 AI 生成。

**拍摄要点**

- **光线**　靠窗用柔光，背景要干净，脸上别有重阴影。
- **相机**　关闭美颜、瘦脸、磨皮和镜像。别用广角贴脸拍，保留高清原片。
- **取景**　对焦眼睛，拍全头顶和下巴。头发、手和玩具别挡脸。
- **左右**　以照片中鼻尖的朝向为准，两侧分别拍。
- **眼镜**　照常戴，避开反光。可另拍摘镜正脸，不计入 25 张。

**成人脸部照（每人 7 张）**

后置镜头与眼睛齐平，距离约 1.5 米。前 7 张机位不变。

| 成人示例 | 拍摄方式 |
|:---:|---|
| <img src="./images/成人-01-正脸放松.jpg" alt="成人平视镜头，嘴角放松" width="144"> | **01 正脸放松**<br>平视镜头，嘴角放松。 |
| <img src="./images/成人-02-鼻尖朝左.jpg" alt="成人向画面左侧转头 45°" width="144"> | **02 向左 45°**<br>鼻尖朝左，露出双眼。 |
| <img src="./images/成人-03-鼻尖朝右.jpg" alt="成人向画面右侧转头 45°" width="144"> | **03 向右 45°**<br>鼻尖朝右，露出双眼。 |
| <img src="./images/成人-04-左纯侧脸.jpg" alt="成人纯侧脸，鼻尖朝画面左侧" width="144"> | **04 朝左 90°**<br>保持平视，纯侧脸只露一只眼。 |
| <img src="./images/成人-05-右纯侧脸.jpg" alt="成人纯侧脸，鼻尖朝画面右侧" width="144"> | **05 朝右 90°**<br>拍清鼻尖、嘴唇和下巴。 |
| <img src="./images/成人-06-正脸微笑.jpg" alt="成人正对镜头自然微笑" width="144"> | **06 正脸微笑**<br>转回正面，看镜头自然微笑。 |
| <img src="./images/成人-07-低头.jpg" alt="成人正向低头 20°，看向胸前" width="144"> | **07 正向低头 20°**<br>看向胸前，不偏头。 |

**成人全身照（每人 2 张）**

退后竖拍，镜头降到腰部，保持水平。拍全头顶和双脚。

| 成人示例 | 拍摄方式 |
|:---:|---|
| <img src="./images/成人-08-正面全身.jpg" alt="成人正面全身，双臂自然下垂" width="120"> | **08 正面全身**<br>面向镜头站直，双臂放松。 |
| <img src="./images/成人-09-背面全身.jpg" alt="成人背对镜头，头顶和双脚完整入镜" width="120"> | **09 背面全身**<br>机位不变，原地转身，不回头。 |

**宝宝（5 张脸部照、1 张全身照）**

宝宝仰躺在地垫上。**能独自坐稳后，也可以坐着拍。两种姿势选一种即可。**

大人在旁看护。换角度只动手机，不扳宝宝的头。趁宝宝清醒放松时拍，可分几天完成，按月龄保存。

| 宝宝示例 | 拍摄方式 |
|:---:|---|
| <img src="./images/婴儿-01-正脸放松.jpg" alt="婴儿仰躺，正脸放松" width="144"> | **01 正脸放松**<br>躺拍时，镜头在脸正上方。坐拍时，与眼睛齐平。 |
| <img src="./images/婴儿-02-鼻尖朝左.jpg" alt="婴儿鼻尖朝画面左侧，双眼可见" width="144"> | **02 鼻尖朝左**<br>从一侧斜拍，露出双眼。 |
| <img src="./images/婴儿-03-鼻尖朝右.jpg" alt="婴儿鼻尖朝画面右侧，双眼可见" width="144"> | **03 鼻尖朝右**<br>换一侧斜拍，露出双眼。 |
| <img src="./images/婴儿-04-正脸微笑.jpg" alt="婴儿正脸微笑" width="144"> | **04 正脸微笑**<br>在镜头旁逗笑宝宝。 |
| <img src="./images/婴儿-05-自然垂眼.jpg" alt="婴儿自然垂眼看向胸前的玩具" width="144"> | **05 自然垂眼**<br>把玩具移到宝宝胸前。 |
| <img src="./images/婴儿-06-仰躺全身.jpg" alt="婴儿穿合身连体衣仰躺，双手和双脚完整入镜" width="144"> | **06 自然全身照**<br>穿合身连体衣，手脚放松。拍全头顶、双手和双脚。 |

**全家合照（1 张）**

| 全家示例 | 拍摄方式 |
|:---:|---|
| <img src="./images/全家-01-抱姿合照.jpg" alt="父母并肩站立，一人抱稳婴儿，三张脸清晰无遮挡" width="180"> | **01 一家三口合照**<br>爸妈并肩站，一人抱稳宝宝。<br>拍清三张脸，宝宝全身和大人的手臂都要入镜。 |

**生成时怎么选图**

先用每人的 **01 正脸照**确认长相，再按镜头选图。宝宝只用同月龄原片。多人同框时标明位置，用合照核对体型和抱姿。
