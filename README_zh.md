<div align="center">

<img src="assets/oc-cover.jpg" alt="Live2D Prep 角色设计、分层立绘与表情预览。银紫长发少女的锁孔形瞳孔呼应胸前的心形锁。" width="100%" />

</div>

[English](README.md#get-started) · [立刻开始](#立刻开始) · [效果预览](#效果预览)

# 让你的 OC 活起来

只需要一张角色图片，告诉 AI 你想要什么。

它会引导你完成角色制作、拆分、建模和调整，最后让你的角色出现在桌面上。

**不会画画？没关系。**\
**不会建模？没关系。**\
**从来没有使用过 Live2D？也没关系。**

你只需要决定她是不是你喜欢的样子。

## 立刻开始

把这段话复制给能使用本地文件和技能的 AI 助手，例如 Codex。

```text
请从这个仓库的根目录安装 live2d-prep-cubism 技能
https://github.com/MonoAska/live2d-prep-cubism
确认能用后，带我用自己的角色做桌宠。
```

**已经装好了？** 直接发图，说「先看看她眨眼的样子，发型别改」。有分层稿就给 PSD，有模型就给完整文件夹。下次在同一个作品目录里说「继续」即可。

[还没有 AI 助手？](references/onboarding.md) · [先试小猫，不用安装](assets/demo.html) · [查看转头与表情](#效果预览)

> 小猫示例在 GitHub 文件页点右上角的下载按钮，双击下载的 HTML 即可试用。制作自己的角色还取决于助手的绘图能力。自动绑定推荐单独安装的 [PSD2Live](https://github.com/tsunehimatoi/psd2live)，桌宠需要兼容播放器，一键复开仍在测试中。

## 从角色参考图到高精度立绘

**想让她的眼睛更有辨识度，又不想改变她的神情？** 你可以让 AI 先试几种画法。这个 Skill 会引导 AI 保留你喜欢的特征，把不同方案并排给你看，再把你选中的细节做进分层立绘。

![左侧为初始参考，中间为分层定稿，右侧放大对比原稿眼睛、锁孔形瞳孔和心形锁](assets/oc-design.jpg)

这位 OC 保留了原稿的银紫长发、玫瑰发饰和黑红裙装。我们试了两种锁孔造型，最后选了轮廓更柔和的一款，让红瞳和胸前的心形锁有了呼应。肩线和裙摆也经过几轮微调。

**定稿为 3258 × 4344 像素、104 层的 PSD。** 这是作者和 AI 多轮选稿、精修的成果。[看看她转头和变换表情 ↓](#效果预览)

<div align="center">

<p>
  <a href="https://github.com/MonoAska/live2d-prep-cubism/stargazers"><img src="https://img.shields.io/github/stars/MonoAska/live2d-prep-cubism?style=flat-square&color=80ebcf&labelColor=111f36" alt="GitHub Stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-48b8d0?style=flat-square&labelColor=111f36" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-38bdf8?style=flat-square&labelColor=111f36&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Review-Offline-c084fc?style=flat-square&labelColor=111f36" alt="离线审阅" />
</p>

<p>
  <a href="#立刻开始">立刻开始</a> ·
  <a href="#效果预览">效果预览</a> ·
  <a href="#当前已验证范围">已验证范围</a> ·
  <a href="#开发者与命令行展开查看">开发者与命令行</a>
</p>

</div>

---

## 效果预览

### 用 PSD2Live 看九个方向的转头

有了分层立绘，直接告诉 AI「让我看看她转头的样子」。本 Skill 推荐调用本机的 [PSD2Live](https://github.com/tsunehimatoi/psd2live) 自动绑定并渲染预览。你可以先看看侧脸和眼神，再决定哪里要调整。

![PSD2Live 绑定工程渲染的九向转头，按观看者方向排列，正面居中](assets/oc-head-turns.jpg)

本例使用 PSD2Live 3.15.0，在眼口修正后的工程中固定取景，横向参数取 ±22，纵向取 ±15。九张图展示静态姿态，未模拟物理或在桌宠播放器中运行。[查看预览方法](references/psd2live.md#head-turns)

### 同一份分层立绘，六种表情

![常态、微笑、开怀、惊讶、生气和委屈六种表情](assets/oc-expressions.png)

看看从微笑到开怀时，眼睑、眉毛和嘴形怎样一起变化。这组画面来自浏览器里的分层试演，用来在正式绑定前检查表情。

<details>
<summary>查看离线图层审阅台（内置小猫示例）</summary>

<div align="center">
  <img src="assets/preview.png" alt="离线图层审阅台演示界面，展示内置 16 层示例猫" width="100%" />
  <p><sub>打开<a href="assets/demo.html">离线小猫示例</a>，点「眨眼」切换表情。可直接写意见，点击「复制意见」后粘贴给助手。想精细调整时再展开「微调图层」。</sub></p>
</div>

</details>

---

## 工作方式

| 你的起点 | 助手先做什么 |
|---|---|
| 一张图或一段描述 | 先确定角色特征，能拆件时先做脸部小样。看不清或被挡住的地方会单独指出。 |
| 分层画稿或工程 | 检查已有图层，复用你选过的版本。只要画稿就停在 PSD，要看动作再绑定。 |
| 已有模型 | 查找匹配的模型入口，检查贴图和引用，再看本机能否播放。 |
| 想继续改 | 告诉助手「眼睛换回上一版，衣服保留」，查看同尺度对照。 |

原件和选版保留在作品目录。需要另发素材、付费、安装软件或启用摄像头时，助手会先说明并征得同意。只想在本地处理时，先确认助手能在本机看图。另有[批量补绘](references/packets.md)、[手工建模和直播](references/routes.md)等可选流程。

---

## 当前已验证范围

| 环节 | 当前状态 | 说明 |
|---|---|---|
| 离线发包 | **已验证** | 生成本地 ZIP、核对清单与完整性。发送、生成图片和回稿验收另行确认。 |
| 离线 HTML 审阅台与 RGB8 sRGB PSD 导出 | **已验证** | 含 sRGB ICC 色彩变换校验、8 位深检查和图层通道回读，支持中文与带空格路径 |
| 只读环境自检与运行包体检（`doctor.py` / `check_delivery.py`） | **基础检查通过** | 给出模型文件夹或具体入口。检查引用、大小写、路径范围、模型文件头和 PNG 数据块。实际显示效果需在播放器中验证。 |
| PSD2Live 本机导入、眼口纠偏与工程复开 | **部分验证** | 在 Windows x64 和 PSD2Live 3.15.0 上用两份分层 PSD 测过眨眼、张口和转头。遇到闭眼残色或口腔隐藏时，按[眼口绑定纠偏指南](references/psd2live.md#eye-mouth)复核。 |
| 本机桌宠播放器一键复开与长时运行 | **待实机验证** | 文件检查和工程预览无法证明桌宠能独立复开。请以本机试播结果为准。 |

---

## 开发者与命令行（展开查看）

<details>
<summary><strong>1. 手动安装技能与环境依赖</strong></summary>

```bash
# Codex 项目级安装
git clone https://github.com/MonoAska/live2d-prep-cubism.git .agents/skills/live2d-prep-cubism
```

- `packet.py`、`doctor.py`、`check_delivery.py` 仅依赖 **Python 3.10+ 标准库**，不访问外部网络。
- `studio.py` 与 `psd_writer.py` 需要 **Pillow 10+（含 ImageCms）**：
  ```bash
  python -m pip install "Pillow>=10"
  ```
- 本技能附带 [`agents/openai.yaml`](agents/openai.yaml)，也可用 `$live2d-prep-cubism` 直接调用。

</details>

<details>
<summary><strong>2. 命令行速查与测试</strong></summary>

| 命令 | 依赖 | 用途 |
|---|---|---|
| `python scripts/doctor.py <packet\|assembly\|rig\|delivery\|all> [--workdir DIR] [--json]` | Python 3.10+ 标准库 | 只读按步骤检查本机依赖、目录可写性与回环 MCP 端口 |
| `python scripts/studio.py demo <目录>` | Python 3.10+, Pillow 10+ | 生成 16 层示例猫、`scene.json` 与离线 `review.html` |
| `python scripts/studio.py preview <scene.json> <输出.html>` | Python 3.10+, Pillow 10+ | 生成带场景指纹的离线单文件审阅页 |
| `python scripts/studio.py psd <scene.json> <输出.psd>` | Python 3.10+, Pillow 10+ | 导出带图层通道回读的 RGB8 sRGB PSD v1 与 `.layers.json` |
| `python scripts/packet.py <brief.json> <agent\|dot\|manual> <输出.zip>` | Python 3.10+ 标准库 | 生成生图助手、Dot（Codex 个人云端智能体）或手操提示词包 |
| `python scripts/check_delivery.py <入口或模型目录> [--json]` | Python 3.10+ 标准库 | 只读校验运行包引用、大小写、路径越界与孤立 `.moc3` |
| `python -B -m unittest discover -s tests -v` | Python 3.10+ 标准库 | 测试自检、模型与离线示例。缺 Pillow 时跳过 PSD 测试 |

</details>

<details>
<summary><strong>3. <code>scene.json</code> 与 <code>brief.json</code> 配置示例</strong></summary>

**`scene.json`（离线审阅与 PSD 导出）**

```json
{
  "title": "表情试装 v02",
  "size": [1000, 1200],
  "states": ["常态", "闭眼"],
  "views": {"脸部": [180, 80, 640, 650], "眼部": [290, 290, 420, 165]},
  "layers": [
    {"id": "Face", "file": "parts/face.png", "x": 200, "y": 100},
    {"id": "White_L", "file": "parts/white.png", "x": 530, "y": 330, "states": ["常态"]},
    {"id": "Iris_L", "file": "parts/iris.png", "x": 560, "y": 310, "clip": "White_L", "states": ["常态"]},
    {"id": "Closed_L", "file": "parts/closed.png", "x": 530, "y": 360, "states": ["闭眼"]}
  ]
}
```

**`brief.json`（Dot / 手操生图发包）**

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

</details>

<details>
<summary><strong>4. 目录结构与边界说明</strong></summary>

```text
live2d-prep-cubism/
├── SKILL.md                 # 主技能指令（新手默认最短路径 + 五级如实交付）
├── agents/openai.yaml       # Codex 技能元数据
├── references/
│   ├── onboarding.md        # 一页式安装、无宿主引导与卸载安全说明
│   ├── recovery.md          # 起点识别、progress.md 模板、局部回退与异常处理
│   ├── packets.md           # Dot（Codex 个人云端智能体）与手操发包及验收规则
│   ├── review.md            # scene.json 规范、自然语言审阅闭环与 PSD 限制
│   ├── psd2live.md          # PSD2Live 本机 MCP 握手、已知限制与绑定复核
│   ├── desktop.md           # 桌宠播放器筛选、复开验收与降级交付规则
│   └── routes.md            # PSD2Live / Cubism / 自研引擎 / 直播分支对比
├── scripts/
│   ├── doctor.py            # 只读按步骤环境自检（纯标准库）
│   ├── check_delivery.py    # 只读运行包引用校验（纯标准库）
│   ├── studio.py            # 素材校验、离线 HTML 审阅台与 PSD CLI
│   ├── psd_writer.py        # 扁平 RGBA PSD v1 写入器（含 sRGB ICC 与全段回读）
│   ├── packet.py            # Dot / 手操双轨离线发包脚本
│   └── fixture.py           # 零外部素材 16 层示例猫生成器
├── tests/
│   ├── test_review.py       # 离线示例、反馈模板与 PSD 检查
│   ├── test_doctor.py       # doctor.py 单元测试
│   └── test_delivery.py     # check_delivery.py 单元测试
├── assets/
│   ├── demo.html            # 可直接打开的离线小猫示例
│   ├── review.html          # 受 CSP 保护的离线图层审阅台模板
│   ├── oc-*                 # 角色封面、设计对比、转头和表情
│   ├── banner.svg           # 原版小猫横幅
│   └── preview.png          # 审阅台演示截图
├── README.md                # 英文首页
├── README_zh.md             # 中文首页
└── LICENSE                  # MIT 开源协议
```

- **边界与隐私**：本地审阅 HTML 内嵌全部图层（含隐藏层），请勿默认外发；PSD v1 写入器限制单边 ≤ `30,000 px`、总像素 ≤ `8,000 万`、输出 `< 2 GB`，超限时分稿不擅自缩图；本技能不附带第三方安装包、模型权重、访问令牌或私人角色原稿。

</details>

---

## 开源协议与致谢

本 Skill 的代码和文档采用 [MIT 许可](LICENSE)。

**角色作品仅供展示。** `assets/oc-*` 中的 OC 设计与插画由作者保留权利，不在上述 MIT 许可范围内。如需另行使用，请先联系作者。

感谢 [tsunehimatoi 和 PSD2Live 贡献者](https://github.com/tsunehimatoi/psd2live)。AI 助手通过本机 MCP 接口调用 PSD2Live 完成自动绑定、姿态预览和模型导出。PSD2Live 需单独安装，本仓库未捆绑其源码、程序或运行库。

按 [PSD2Live 3.15.0 的许可说明](https://github.com/tsunehimatoi/psd2live/blob/v3.15.0/README.md#许可)，应用整体采用 GPL-3.0，部分模块（包括 p2lrt 运行时）采用 MIT。若要分发相关组件，请核对所用版本的模块许可和[第三方声明](https://github.com/tsunehimatoi/psd2live/blob/v3.15.0/THIRD_PARTY_NOTICES.md)。使用 Live2D 官方 SDK 或运行库时，还需遵守其适用许可。
