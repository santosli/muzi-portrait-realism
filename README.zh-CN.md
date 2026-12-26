# Muzi Portrait Realism · 人像去 AI 味

**简体中文** · [English](README.md)

遵循 [Agent Skills 开放规范](https://agentskills.io/specification) 的人像修图技能。先看光从哪里来，再决定脸上哪一处值得改。默认给你原图和一张自然摄影修后版，两张都能留。

**36 组对照**　[安装](#安装) · [看修图指令](#修前修后) · [插画转真人](#插画转真人) · [按场景看图](#场景图库) · [选片方法](#选片方法)

**01　先看鼻尖和右侧脸颊。** 左图两处白光抢眼，右图把反光收柔了。再看嘴唇和珍珠耳钉，光泽还在。

![修前与修后的面部特写。左图鼻尖和脸颊有两处亮斑，右图的高光边缘更柔和。](assets/examples/skin-highlights.jpg)

[自拍与随拍](#自拍与随拍)　[职业头像](#职业头像)　[夜景人像](#夜景人像)　[旅行与街拍](#旅行与街拍)　[角色摄影](#角色摄影)　[合照与纪实](#合照与纪实)

想拿自己的照片试试？装好后，附上图片，把下方这句话发给助手。

> 只减弱鼻尖和画面右侧脸颊最亮的两处反光。保留笑意、肤色、唇彩和眼神光。给我修前修后的全图和面部特写。

## 安装

按客户端选择一条安装命令。在装有 Git 的 macOS 或 Linux 终端执行即可。

| 客户端 | 个人技能目录 | 调用方式 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `$muzi-portrait-realism` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.agents/skills/` | 用自然语言描述修图需求 |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `/muzi-portrait-realism` |

**Codex 和 Gemini CLI** 共用下面这份安装。

```sh
git clone https://github.com/santosli/muzi-portrait-realism.git "$HOME/.agents/skills/muzi-portrait-realism"
```

**Claude Code**

```sh
git clone https://github.com/santosli/muzi-portrait-realism.git "$HOME/.claude/skills/muzi-portrait-realism"
```

其他支持 Agent Skills 的客户端，把仓库放到其技能目录下，文件夹命名为 `muzi-portrait-realism`，顶层保留 [SKILL.md](SKILL.md)。安装后打开新对话。`agents/openai.yaml` 仅提供 Codex 界面配置。

**能做到哪一步取决于客户端。** 纯文本模型可以根据描述写提示词。支持看图就能诊断和对比。直接修图还需要能接收原图的编辑工具。技能本身不附带模型或 API 密钥。

不支持安装技能的应用，也可以把 [SKILL.md](SKILL.md) 的正文贴进对话，再使用下方示例。请只上传有权使用的图片。

## 修前修后

本页所有人物均为 AI 生成或重绘。第 01 至 04 组演示单个问题，第 05 组来自日常提示词测试，第 06 组从插画开始。每组附有可以照着改写的指令。点击图片可以看大图。

### 02　日落下的人像，脸上却像开了闪光灯

| 修前 | 修后 |
| :---: | :---: |
| ![修前，沙漠日落时人物脸上有强烈的正面白光](assets/examples/sunset-before.webp) | ![修后，脸颊和下颌恢复明暗，金饰仍然明亮](assets/examples/sunset-after.webp) |

看脸和肩膀之间的亮度差。右图减弱了正面补光，额饰、眼妆和项链仍然有各自的光泽。

> 收一点脸上的正面白光，让脸和肩膀像在同一片夕阳下。保留肤色、眼妆和金饰的反光。

### 03　短发边缘像被画了一圈白线

| 修前 | 修后 |
| :---: | :---: |
| ![修前，主厨的黑色短发有一圈连续的亮边](assets/examples/chef-before.webp) | ![修后，左上方几缕头发接住逆光，右侧自然变暗](assets/examples/chef-after.webp) |

从头顶沿着发际线看到耳侧。左图整圈都亮，右图只有左上方几缕碎发接住了光。脸上的痣、胡茬和笑意都还在。

> 把发梢连续的白边收掉，保留左上方的逆光和细碎头发。别动发型、胡茬和表情。

### 04　窗边的眼睛里，映着两圈灯

![左侧为窗边人像。右侧从上到下为原图、要求眼睛更有神、指定窗户反光的眼部放大。](assets/examples/window-catchlights.jpg)

看右边三行。第一行是原图。说「更有神」之后，第二行的睫毛也变长了。第三行直接指定窗光，眼睛保留了原本放松的神态。

> 把眼睛里的白色圆环换成画面左侧窗户映进来的一小块柔光。保持视线和眼睛开合，别加长睫毛。

### 05　古堡外的逆光，怎样落在不同材质上？

| 修前 | 修后 |
| :---: | :---: |
| ![修前，灰色古堡前的红发骑士](assets/examples/knight-before.webp) | ![修后，斜光勾出红发、毛领和护肩的边缘](assets/examples/knight-after.webp) |

这张原图已经很好看了。右图最明显的变化在画面左边，红发透光，毛领亮起一层细绒，金属护肩上只有一小段反光。缩小再看，哪张更像你想拍的那一刻？

> 保留抬头的角度、握剑的手和古堡背景。让同一束斜光落在发梢、毛领和护肩上，按各自的材质表现反光。

## 插画转真人

**06　咖啡馆里的托腮肖像**

| 角色原画 | 真人摄影风重绘 |
| :---: | :---: |
| ![咖啡馆插画，短发人物靠窗托腮](assets/examples/cafe-before.webp) | ![摄影风重绘，保留托腮姿势、右侧窗户和桌面花瓶](assets/examples/cafe-after.webp) |

除了看脸，还可以用三处细节核对构图。窗户仍在右边，戴表的手仍托着下巴，杯子、笔记本和花瓶的顺序也没变。

> 把这张插画转成真人摄影风格。保留短发、微抬的眼神和托腮的动作。窗户留在画面右侧，沿用原来的机位和取景。

**想让同一个人换装换景？** 按顺序上传人物、场景和衣服三张参考图，再告诉助手 每张图负责什么。

> 图一参考人物长相和体型，图二参考动作和场景，图三只看衣服。让窗光同时落在脸、袖口和书页上。

## 场景图库

这 30 组均为**左图修前，右图修后**。每类先展示一组，点「再看 4 组」可以展开。前三类刻意模拟常见瑕疵，后三类直接用日常提示词生成底图。有些改动很轻，你也可以选原图。

[自拍与随拍](#自拍与随拍)　[职业头像](#职业头像)　[夜景人像](#夜景人像)　[旅行与街拍](#旅行与街拍)　[角色摄影](#角色摄影)　[合照与纪实](#合照与纪实)

### 自拍与随拍

**模拟瑕疵** · 地铁里有顶灯，伞下有阴影。让脸的亮度跟着所处的位置走。

**07　地铁车厢**　看看鼻翼旁边的阴影，再把脸和脖子放在一起看。右图的亮度更接近了。

| 修前 | 修后 |
| :---: | :---: |
| ![地铁车厢，修前](assets/gallery/subway-before.webp) | ![地铁车厢，修后](assets/gallery/subway-after.webp) |

<details>
<summary>再看 4 组 · 窗边咖啡、雨中撑伞、公园长椅、海边步道</summary>

**08　窗边咖啡**　脸颊上的两块白光变柔了。画面左侧的小痣和嘴唇上的亮点仍在。

| 修前 | 修后 |
| :---: | :---: |
| ![窗边咖啡，修前](assets/gallery/coffee-before.webp) | ![窗边咖啡，修后](assets/gallery/coffee-after.webp) |

**09　雨中撑伞**　伞下的额头暗下来后，眉骨和鼻梁有了起伏。再看握伞的手，肤色也跟着变了。

| 修前 | 修后 |
| :---: | :---: |
| ![雨中撑伞，修前](assets/gallery/umbrella-before.webp) | ![雨中撑伞，修后](assets/gallery/umbrella-after.webp) |

**10　公园长椅**　放大看眼睛里的白圈。右图的反光缩小了，眼睑开合也有一点变化。

| 修前 | 修后 |
| :---: | :---: |
| ![公园长椅，修前](assets/gallery/park-before.webp) | ![公园长椅，修后](assets/gallery/park-after.webp) |

**11　海边步道**　沿着短卷发和天空的交界看一圈。右图去掉了发梢外侧那条白线。

| 修前 | 修后 |
| :---: | :---: |
| ![海边步道，修前](assets/gallery/coast-before.webp) | ![海边步道，修后](assets/gallery/coast-after.webp) |

</details>

### 职业头像

**模拟瑕疵** · 把头像缩小到名片大小再选一次。哪些改动还能看见？

**12　钢琴家**　黑裙和深色琴身衬得左图的脸格外亮。右图保留了眼下、鼻侧和锁骨的阴影。

| 修前 | 修后 |
| :---: | :---: |
| ![钢琴家，修前](assets/gallery/pianist-before.webp) | ![钢琴家，修后](assets/gallery/pianist-after.webp) |

<details>
<summary>再看 4 组 · 律师、设计师、建筑师、导演</summary>

**13　律师**　正面白光减弱之后，能看清细镜框压在鼻梁上的位置了。

| 修前 | 修后 |
| :---: | :---: |
| ![律师，修前](assets/gallery/lawyer-before.webp) | ![律师，修后](assets/gallery/lawyer-after.webp) |

**14　设计师**　两张的差别很小。放大看瞳孔里的圆环，再对比脸颊上的痣。

| 修前 | 修后 |
| :---: | :---: |
| ![设计师，修前](assets/gallery/designer-before.webp) | ![设计师，修后](assets/gallery/designer-after.webp) |

**15　建筑师**　银发仍然是银发。右图把一条条白线收进发束里，鬓角还能分出深浅。

| 修前 | 修后 |
| :---: | :---: |
| ![建筑师，修前](assets/gallery/architect-before.webp) | ![建筑师，修后](assets/gallery/architect-after.webp) |

**16　导演**　右图收住鼻尖和颧骨的亮斑，保留嘴唇、耳环和红色西装各自的质感。

| 修前 | 修后 |
| :---: | :---: |
| ![导演，修前](assets/gallery/director-before.webp) | ![导演，修后](assets/gallery/director-after.webp) |

</details>

### 夜景人像

**模拟瑕疵** · 找出画面里的灯，再顺着灯的方向看发梢、脸颊和衣领。

**17　街灯下的短发**　左上方有一盏暖色路灯。右图靠灯的一侧泛金，另一侧的发梢融进夜色。

| 修前 | 修后 |
| :---: | :---: |
| ![街灯下的短发，修前](assets/gallery/streetlamp-before.webp) | ![街灯下的短发，修后](assets/gallery/streetlamp-after.webp) |

<details>
<summary>再看 4 组 · 烛光晚餐、夜市摊主、深夜书桌、霓虹街头</summary>

**18　烛光晚餐**　鼻尖和眼下的冷白亮点淡了，桌上的烛光依旧能照到下巴。

| 修前 | 修后 |
| :---: | :---: |
| ![烛光晚餐，修前](assets/gallery/candlelight-before.webp) | ![烛光晚餐，修后](assets/gallery/candlelight-after.webp) |

**19　夜市摊主**　额头的白光退下来，眼尾的笑纹更清楚。背景摊灯的亮度没有跟着大幅下降。

| 修前 | 修后 |
| :---: | :---: |
| ![夜市摊主，修前](assets/gallery/vendor-before.webp) | ![夜市摊主，修后](assets/gallery/vendor-after.webp) |

**20　深夜书桌**　看右边的台灯，再看耳侧和镜框的暖光。右图的脸暗了一些，眼神仍然清楚。

| 修前 | 修后 |
| :---: | :---: |
| ![深夜书桌，修前](assets/gallery/desklamp-before.webp) | ![深夜书桌，修后](assets/gallery/desklamp-after.webp) |

**21　霓虹街头**　左图的银发几乎每一缕都发亮。右图蓝光主要留在发梢和外套搭扣上。

| 修前 | 修后 |
| :---: | :---: |
| ![霓虹街头，修前](assets/gallery/neon-before.webp) | ![霓虹街头，修后](assets/gallery/neon-after.webp) |

</details>

### 旅行与街拍

**日常生成** · 把画面拉远，除了脸，也看看光落到哪里，手和脚有没有移动。

**22　午后琴房**　右图裙子和脸更亮了。对照琴键和谱架上的光斑，能看到两版窗光的差别。

| 修前 | 修后 |
| :---: | :---: |
| ![午后琴房，修前](assets/gallery/keys-before.webp) | ![午后琴房，修后](assets/gallery/keys-after.webp) |

<details>
<summary>再看 4 组 · 老式洗衣店、小桥与白伞、米兰拱廊、纽约雨街</summary>

**23　老式洗衣店**　沿着画面左边的发带、袖口和牛仔背带看下来，再看她靠着滚筒的那只手。

| 修前 | 修后 |
| :---: | :---: |
| ![老式洗衣店，修前](assets/gallery/laundry-before.webp) | ![老式洗衣店，修后](assets/gallery/laundry-after.webp) |

**24　小桥与白伞**　右图黄裙上多了几处树影。可以用伞沿、扶栏的手和脚尖核对取景。

| 修前 | 修后 |
| :---: | :---: |
| ![小桥与白伞，修前](assets/gallery/bridge-before.webp) | ![小桥与白伞，修后](assets/gallery/bridge-after.webp) |

**25　米兰拱廊**　比较白西装在拱廊阴影里的颜色。两张都保留了迈步的姿势和手袋的位置。

| 修前 | 修后 |
| :---: | :---: |
| ![米兰拱廊，修前](assets/gallery/milan-before.webp) | ![米兰拱廊，修后](assets/gallery/milan-after.webp) |

**26　纽约雨街**　把视线从皮夹克移到脚边。右图地面上灯光的倒影更连贯，雨丝也没那么明显了。

| 修前 | 修后 |
| :---: | :---: |
| ![纽约雨街，修前](assets/gallery/taxi-before.webp) | ![纽约雨街，修后](assets/gallery/taxi-after.webp) |

</details>

### 角色摄影

**日常生成** · 这组从摄影风底图出发。试着用服装和道具判断布光是否自然。

**27　温室里的月桂女神**　左肩和深色卷发上多了几处透过枝叶的亮光。金叶、花瓣和皮肤的反光各不相同。

| 修前 | 修后 |
| :---: | :---: |
| ![温室里的月桂女神，修前](assets/gallery/laurel-before.webp) | ![温室里的月桂女神，修后](assets/gallery/laurel-after.webp) |

<details>
<summary>再看 4 组 · 漫展机械师、星空占星师、银杏林弓手、红发钟表匠</summary>

**28　漫展机械师**　比较扳手上的金属亮边和围裙的皮革褶皱。右图的衣料纹路也被重新画过。

| 修前 | 修后 |
| :---: | :---: |
| ![漫展机械师，修前](assets/gallery/mechanic-before.webp) | ![漫展机械师，修后](assets/gallery/mechanic-after.webp) |

**29　星空占星师**　看星球仪底座和托着它的指尖。右图的暖光更明显，披风仍然是深蓝色。

| 修前 | 修后 |
| :---: | :---: |
| ![星空占星师，修前](assets/gallery/stars-before.webp) | ![星空占星师，修后](assets/gallery/stars-after.webp) |

**30　银杏林弓手**　这次最明显的变化在背景。右图树干和落叶更虚，人物的长弓和靴子仍在画面里。

| 修前 | 修后 |
| :---: | :---: |
| ![银杏林弓手，修前](assets/gallery/archer-before.webp) | ![银杏林弓手，修后](assets/gallery/archer-after.webp) |

**31　红发钟表匠**　面颊和卷发偏暖了。放大对比单片眼镜、怀表和丝绒袖口的反光。

| 修前 | 修后 |
| :---: | :---: |
| ![红发钟表匠，修前](assets/gallery/timekeeper-before.webp) | ![红发钟表匠，修后](assets/gallery/timekeeper-after.webp) |

</details>

### 合照与纪实

**日常生成** · 两个人同框时看两张脸，手里有东西时看接触的位置。

**32　海边音乐节**　先看画面左边的落日，再看墨镜。右图镜片里多了一条橙色天际线，两个人的脸也更暖了。

| 修前 | 修后 |
| :---: | :---: |
| ![海边音乐节，修前](assets/gallery/festival-before.webp) | ![海边音乐节，修后](assets/gallery/festival-after.webp) |

<details>
<summary>再看 4 组 · 台北夜市、制琴工坊、街边修表铺、陶艺工作室</summary>

**33　台北夜市**　对比两人的笑意和眼镜反光。放大后还能看到奶茶杯上的手指位置。

| 修前 | 修后 |
| :---: | :---: |
| ![台北夜市，修前](assets/gallery/night-market-before.webp) | ![台北夜市，修后](assets/gallery/night-market-after.webp) |

**34　制琴工坊**　右图靠近台灯的脸侧、肩头和木琴身都有一层暖光。

| 修前 | 修后 |
| :---: | :---: |
| ![制琴工坊，修前](assets/gallery/violin-before.webp) | ![制琴工坊，修后](assets/gallery/violin-after.webp) |

**35　街边修表铺**　从左边的台灯看到镜框和手背。再核对师傅的视线，右侧顾客仍在同一位置。

| 修前 | 修后 |
| :---: | :---: |
| ![街边修表铺，修前](assets/gallery/watchmaker-before.webp) | ![街边修表铺，修后](assets/gallery/watchmaker-after.webp) |

**36　陶艺工作室**　手上的陶泥和碗沿都很清楚。右图左肩亮了一些，嘴角的笑纹还在。

| 修前 | 修后 |
| :---: | :---: |
| ![陶艺工作室，修前](assets/gallery/pottery-before.webp) | ![陶艺工作室，修后](assets/gallery/pottery-after.webp) |

</details>

[回到图库目录](#场景图库) · [安装 Skill](#安装)

## 选片方法

先检查人物、年龄感、姿势和构图，再分开看「像不像现场拍的」和「更喜欢哪张」。如果两项判断冲突，就把两张放在一起复看。你可以保留原图，也可以指定手机随拍或 CCD 直闪的风格。

- [核心指令](SKILL.md) · [完整工作流程](references/workflow.md) · [拍摄方式](references/camera.md) · [局部修改](references/edits.md)
- [选片规则与 JSON 示例](references/review.md) · [视觉感知研究与适用边界](references/evidence.md)

可选的选片脚本只用 Python 3 标准库，读取已有的评价记录，不读取照片。按照选片规则准备 `ratings.json` 后，在仓库根目录运行以下命令。

```sh
python3 scripts/select_version.py < ratings.json
```

这个 Skill 用于改善画面观感，无法鉴定照片来源。图片由你选择的编辑工具处理，请留意其数据使用范围。

## 许可

[MIT](LICENSE) · 仅覆盖本仓库发布的内容。引用的第三方资料遵循各自许可。
