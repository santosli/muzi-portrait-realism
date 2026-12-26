# Muzi Portrait Realism · 人像去 AI 味

一套给 Codex 用的人像修图 Skill。保留你喜欢的那张脸，先看现场光，再决定要不要动皮肤。

比如，窗边人像的眼睛里映着两圈棚灯光。直接要求“眼睛更有神”，可能连眼型和睫毛一起改掉。可以试试指定窗户的位置，保留原来的视线和眼睑开合，只调整反光。

## 安装

把下面这句话发给 Codex。

> 请从 https://github.com/santosli/muzi-portrait-realism 安装仓库根目录的 Skill，名称为 muzi-portrait-realism。如果已有同名版本，先告诉我。

也可以在终端安装。需要 Git，已有同名目录时请保留自己的改动。

```sh
git clone https://github.com/santosli/muzi-portrait-realism.git "$HOME/.agents/skills/muzi-portrait-realism"
```

开一个新对话，附上有权使用的图片，任选下面一条。实际改图需要当前工具支持图片编辑。只分析或写提示词时无需生成图片。

## 三种用法

**保留原来的长相和妆感**

> $muzi-portrait-realism 这张照片要做头像。帮我检查脸、衣领和背景的光，只改最影响自然感的一处。给我原图和修后版。

**把角色立绘转成真人摄影**

> $muzi-portrait-realism 保留人物的年龄感、微抬下巴的神态、肩宽和原来的机位。按真人摄影处理五官和衣料。分别对比脸部和完整画面。

**给同一个人换装换景**

> $muzi-portrait-realism 图一参考人物长相和体型，图二参考动作和场景，图三只看衣服。让窗光同时落在脸、袖口和书页上。

## 它怎么选片

默认采用自然摄影，保留原图并生成一张修后版。也可指定手机随拍或 CCD 直闪。先核对身份、年龄感、表情和构图，再分开评价真实感与审美。两者冲突时保留对照，由你决定。它无法鉴定照片来源。

- [完整工作流程](SKILL.md)
- [拍摄方式](references/camera.md) · [局部修改](references/edits.md)
- [选片规则与 JSON 示例](references/review.md) · [视觉感知研究与适用边界](references/evidence.md)

可选的选片脚本只用 Python 3 标准库，读取已有的评价记录，不读取照片。按照选片规则准备 ratings.json 后运行以下命令。

```sh
python3 scripts/select_version.py < ratings.json
```

图片由你选择的编辑工具处理。请确认其数据使用范围，避免上传未经授权的人像。

## 许可

[MIT](LICENSE) · 仅覆盖本仓库发布的内容。引用的第三方资料遵循各自许可。
