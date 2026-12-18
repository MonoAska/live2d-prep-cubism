![Live2D Prep · 为 Cubism 准备分层 PSD](assets/banner.svg)

**简体中文** · [English](README.md)　 [如何使用](#如何使用) · [交互预览](#交互预览) · [命令行](#命令行)

从一张立绘开始，让 AI 帮你规划拆件、准备补画任务。拿到透明 PNG 后，在浏览器里对齐图层、标注修改意见，再导出 **Cubism 分层 PSD 和裁切清单**。

## 如何使用

**复制这段提示词，让 AI 帮你安装。** 在角色项目里打开 Codex 等能读写文件、运行命令的助手。它会用内置的示例猫测试整个流程，暂时不需要你的原画。

```text
请从这个 GitHub 仓库安装技能。
github.com/MonoAska/live2d-prep-cubism

安装到当前项目的技能目录。Codex 使用
.agents/skills/live2d-prep-cubism
已有安装请核对来源并保留本地修改。
阅读 SKILL.md，检查 Python 3.10+，
在虚拟环境中准备 Pillow 10+ 和 ImageCms。
用 scripts/studio.py 运行 demo 和 psd，
在新目录验证审阅页、16 层 PSD 和层表。
给我安装位置、预览和 PSD 的链接。
失败请说明原因，不上传素材或派发任务。
```

### 开始自己的角色

附上立绘或三视图，在 Codex 中发送下面这段话。只有正面图也能开始。

```text
请使用 $live2d-prep-cubism 查看角色图。
保留原设，先确认我要做哪些动作，
再给出首批拆件计划。需要补画时，
请先问我想交给 Dot 还是自己操作。
```

<details>
<summary><strong>手动安装，或用于其他 AI 助手</strong></summary>

在项目根目录运行下列命令。已有同名目录时，先检查现有版本。

```bash
git clone https://github.com/MonoAska/live2d-prep-cubism.git .agents/skills/live2d-prep-cubism
```

使用 Claude Code 时，可将目标目录改为 `.claude/skills/live2d-prep-cubism`。使用 Antigravity 时，按本机配置选择项目技能目录或 `~/.gemini/config/skills/live2d-prep-cubism`。仓库内含 [技能说明](SKILL.md) 和 [Codex 配置](agents/openai.yaml)。

如果助手未发现该技能，重新打开项目，或让它直接读取安装目录下的 `SKILL.md`。也可以[单独运行脚本](#命令行)。

</details>

## 交互预览

![离线图层审阅台，左侧是示例猫，右侧可切换眨眼、微调图层和记录批注](assets/preview.png)

**试着把吊牌向右挪 1 像素。** 打开示例的 `review.html`，选择「吊牌」取景和 `Badge` 图层。点一次右箭头，再切到「分屏对比」，拖动滑杆看调整前后的差异。

| 想检查什么 | 在审阅台里怎么做 |
|---|---|
| 闭眼时还有没有高光 | 在「常态」和「眨眼」之间切换，放大眼部 |
| 轮廓是否有白边或断口 | 切换深浅底、绿底和棋盘格，逐层开关显示 |
| 关节位置偏了多少 | 拖动图层，点箭头微调 1 px，按住 Shift 再点移动 10 px |
| 怎么让 AI 找到问题 | 框选区域，写下修改意见并记录，导出反馈 JSON 交给 AI |

审阅页可离线打开，内嵌参考图和隐藏图层。分享前请检查素材权限。页面中的试调仅保存在内存里，**关闭前导出反馈**，确认后再由 AI 更新场景文件。

## 制作流程

1. **核对原设。** 选定正面基准，结合侧背图确认遮挡。按需要的动作拆层，记录画布坐标、绘制顺序和裁切源。
2. **准备补画。** 可以交给 Dot（Codex 云端助手）批量执行，也可以用逐件独立的提示词自己操作。脚本只在本地打包，发给谁由你决定。
3. **装配与返修。** 检查透明 PNG，把部件放回统一画布。用同一取景对比改动，逐轮保留审阅页。
4. **交给建模。** 导出分层 PSD 和 `.layers.json`，在 Cubism 内设置裁切。需要继续做动态时，再比较 Cubism 建模和自研引擎。

[任务包与回稿](references/packets.md) · [场景配置与审阅](references/review.md) · [后续路线对比](references/routes.md)

## 命令行

可以独立运行脚本。以下命令从技能仓库根目录执行，使用 Python 3.10+。建议先激活虚拟环境。仅制作任务包时，Python 标准库就够了。

```bash
python -m pip install "Pillow>=10"
python -c "from PIL import ImageCms"
python scripts/studio.py demo review-demo
python scripts/studio.py psd review-demo/scene.json review-demo/sample.psd
```

用浏览器打开 `review-demo/review.html`。分层稿和层表分别是 `sample.psd` 和 `sample.layers.json`。再次运行时请使用新的目录和文件名。

<details>
<summary><strong>用自己的 PNG 生成审阅页和 PSD</strong></summary>

将下方示例保存为 `scene.json`，按实际素材修改文件名、尺寸和坐标。图层按从后到前排列。`L` 指角色自身左侧，出现在未镜像正面画面的右边。

```json
{
  "title": "表情试装 v02",
  "size": [1000, 1200],
  "states": ["常态", "闭眼"],
  "views": {
    "脸部": [180, 80, 640, 650],
    "眼部": [290, 290, 420, 165]
  },
  "layers": [
    {"id": "Face", "file": "parts/face.png", "x": 200, "y": 100},
    {"id": "White_L", "file": "parts/white.png", "x": 530, "y": 330, "states": ["常态"]},
    {"id": "Iris_L", "file": "parts/iris.png", "x": 560, "y": 310, "clip": "White_L", "states": ["常态"]},
    {"id": "Closed_L", "file": "parts/closed.png", "x": 530, "y": 360, "states": ["闭眼"]}
  ]
}
```

```bash
python scripts/studio.py preview scene.json review-v02.html
python scripts/studio.py psd scene.json character-v02.psd
```

</details>

<details>
<summary><strong>为 Dot 或手动操作打包补画任务</strong></summary>

将下方示例保存为 `brief.json`，把参考图放在配置文件旁边，按执行方式选择一条命令。

```json
{
  "batch": "Face_01_r1",
  "refs": [
    {"file": "front.png", "use": "以此图为准，保持五官比例和光向"},
    {"file": "eye.png", "use": "未镜像正面画面右侧的眼部放大图，只用于核对线条和颜色"}
  ],
  "style": "按参考图的原画风格和色阶补绘，保持正面平视与原来的光向。",
  "parts": [
    {
      "id": "Eye_Iris_L",
      "target": "角色左眼的完整虹膜底片，位于画面右侧",
      "keep": "外缘深色细圈、瞳心位置和上下渐变",
      "omit": "眼睑、眼白、睫毛、独立瞳孔、独立反光",
      "extend": "被上下眼睑遮住的弧线，形成连续完整的圆形底片",
      "check": "边界无截断，左右移动时裁切到同侧眼白"
    }
  ]
}
```

```bash
# Dot 包包含逐件指令、命名和回传规则
python scripts/packet.py brief.json dot Face_01_r1_dot.zip

# 手操包将每件的纯画面提示词放在 prompts/ 中
python scripts/packet.py brief.json manual Face_01_r1_manual.zip
```

两个包都包含 `START_HERE.txt`、`refs/` 及带 SHA-256 的 `manifest.json`。

</details>

<details>
<summary><strong>输入要求、文件限制与校验范围</strong></summary>

- **图层**　ID 以字母开头，仅含 ASCII 字母、数字和下划线，最多 31 个字符，忽略大小写后仍须唯一。切片使用带透明信息的 PNG，推荐 8 位 RGBA。工具也支持 LA 和带透明信息的调色板图。参考图可用同画布 RGB PNG。
- **颜色**　检查 PNG 位深，拒绝 16 位输入。用 ImageCms 检查嵌入的 ICC 配置，输入按 sRGB 准备。
- **输出**　PSD v1，RGB 8 位、sRGB、独立像素层、普通混合、未压缩。画布单边最多 30,000 px，总面积最多 8,000 万像素。接近 2 GB 时建议分稿。
- **回读**　导出器检查文件头、段长度、层记录、逐层通道像素和合并预览，失败时清理本次新建的输出。仍需在 Cubism 中导入、保存并重开确认。

</details>

## 进入 Cubism 前

审阅台会模拟 `clip` 裁切，PSD 则保留完整图层。比如虹膜可能在刚导入时超出眼白，请按层表设置同侧眼白的裁切 ID。变形器、关键形、物理和面捕绑定属于后续建模工作。

[MIT 许可证](LICENSE) · [查看技能说明](SKILL.md) · [反馈问题](https://github.com/MonoAska/live2d-prep-cubism/issues)
