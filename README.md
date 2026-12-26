# Muzi Portrait Realism · 人像去 AI 味

给 Codex 用的人像修图 Skill。先看光从哪里来，再决定脸上哪一处值得改。默认给你原图和一张自然摄影修后版，两张都能留。

[安装](#安装) · [修前修后](#修前修后) · [插画转真人](#插画转真人) · [选片方法](#选片方法)

**先看鼻尖和右侧脸颊。** 左图两处白光抢眼，右图把反光收柔了。再看嘴唇和珍珠耳钉，光泽还在。

![修前与修后的面部特写。左图鼻尖和脸颊有两处亮斑，右图的高光边缘更柔和。](assets/examples/skin-highlights.jpg)

想拿自己的照片试试？装好后，附上图片，把下方这句话发给 Codex。

> $muzi-portrait-realism 只减弱鼻尖和画面右侧脸颊最亮的两处反光。保留笑意、肤色、唇彩和眼神光。给我修前修后的全图和面部特写。

## 安装

把这段话发给 Codex 即可。

> 请从 https://github.com/santosli/muzi-portrait-realism 安装仓库根目录的 Skill，名称为 muzi-portrait-realism。如果已有同名版本，先告诉我。

也可以用 Git 安装，两种方法任选其一。

```sh
git clone https://github.com/santosli/muzi-portrait-realism.git "$HOME/.agents/skills/muzi-portrait-realism"
```

打开新对话，输入 `$muzi-portrait-realism`，附上你有权使用的图片和修改要求。直接修图需要当前工具支持图片编辑。也可以只问「哪里看起来不自然」，先听建议。

## 修前修后

下面的图片来自开发过程中的 AI 生图和重绘测试。开头的特写和前三组用来演示具体问题，部分底图刻意模拟了瑕疵。第四组来自日常提示词测试。点图可放大。

### 01　日落下的人像，脸上却像开了闪光灯

| 修前 | 修后 |
| :---: | :---: |
| ![修前，沙漠日落时人物脸上有强烈的正面白光](assets/examples/sunset-before.webp) | ![修后，脸颊和下颌恢复明暗，金饰仍然明亮](assets/examples/sunset-after.webp) |

看脸和肩膀之间的亮度差。右图减弱了正面补光，额饰、眼妆和项链仍然有各自的光泽。

> $muzi-portrait-realism 收一点脸上的正面白光，让脸和肩膀像在同一片夕阳下。保留肤色、眼妆和金饰的反光。

### 02　短发边缘像被画了一圈白线

| 修前 | 修后 |
| :---: | :---: |
| ![修前，主厨的黑色短发有一圈连续的亮边](assets/examples/chef-before.webp) | ![修后，左上方几缕头发接住逆光，右侧自然变暗](assets/examples/chef-after.webp) |

从头顶沿着发际线看到耳侧。左图整圈都亮，右图只有左上方几缕碎发接住了光。脸上的痣、胡茬和笑意都还在。

> $muzi-portrait-realism 把发梢连续的白边收掉，保留左上方的逆光和细碎头发。别动发型、胡茬和表情。

### 03　窗边的眼睛里，映着两圈灯

![左侧为窗边人像。右侧从上到下为原图、要求眼睛更有神、指定窗户反光的眼部放大。](assets/examples/window-catchlights.jpg)

看右边三行。第一行是原图。说「更有神」之后，第二行的睫毛也变长了。第三行直接指定窗光，眼睛保留了原本放松的神态。

> $muzi-portrait-realism 把眼睛里的白色圆环换成画面左侧窗户映进来的一小块柔光。保持视线和眼睛开合，别加长睫毛。

### 04　古堡外的逆光，怎样落在不同材质上？

| 修前 | 修后 |
| :---: | :---: |
| ![修前，灰色古堡前的红发骑士](assets/examples/knight-before.webp) | ![修后，斜光勾出红发、毛领和护肩的边缘](assets/examples/knight-after.webp) |

这张原图已经很好看了。右图最明显的变化在画面左边，红发透光，毛领亮起一层细绒，金属护肩上只有一小段反光。缩小再看，哪张更像你想拍的那一刻？

> $muzi-portrait-realism 保留抬头的角度、握剑的手和古堡背景。让同一束斜光落在发梢、毛领和护肩上，按各自的材质表现反光。

## 插画转真人

| 角色原画 | 真人摄影风重绘 |
| :---: | :---: |
| ![咖啡馆插画，短发人物靠窗托腮](assets/examples/cafe-before.webp) | ![摄影风重绘，保留托腮姿势、右侧窗户和桌面花瓶](assets/examples/cafe-after.webp) |

除了看脸，还可以用三处细节核对构图。窗户仍在右边，戴表的手仍托着下巴，杯子、笔记本和花瓶的顺序也没变。

> $muzi-portrait-realism 把这张插画转成真人摄影风格。保留短发、微抬的眼神和托腮的动作。窗户留在画面右侧，沿用原来的机位和取景。

**想让同一个人换装换景？** 按顺序上传人物、场景和衣服三张参考图，再告诉 Codex 每张图负责什么。

> $muzi-portrait-realism 图一参考人物长相和体型，图二参考动作和场景，图三只看衣服。让窗光同时落在脸、袖口和书页上。

## 选片方法

先检查人物、年龄感、姿势和构图，再分开看「像不像现场拍的」和「更喜欢哪张」。如果两项判断冲突，就把两张放在一起复看。你可以保留原图，也可以指定手机随拍或 CCD 直闪的风格。

- [完整工作流程](SKILL.md) · [拍摄方式](references/camera.md) · [局部修改](references/edits.md)
- [选片规则与 JSON 示例](references/review.md) · [视觉感知研究与适用边界](references/evidence.md)

可选的选片脚本只用 Python 3 标准库，读取已有的评价记录，不读取照片。按照选片规则准备 `ratings.json` 后，在仓库根目录运行以下命令。

```sh
python3 scripts/select_version.py < ratings.json
```

这个 Skill 用于改善画面观感，无法鉴定照片来源。图片由你选择的编辑工具处理，请留意其数据使用范围。

## 许可

[MIT](LICENSE) · 仅覆盖本仓库发布的内容。引用的第三方资料遵循各自许可。
