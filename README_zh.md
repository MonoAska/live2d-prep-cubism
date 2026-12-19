<div align="center">

<img src="assets/oc-cover.jpg" alt="Live2D Prep 角色设计、分层立绘与表情预览。银紫长发少女的锁孔形瞳孔呼应胸前的心形锁。" width="100%" />

</div>

# 让你的 OC 活起来

只需要一张角色图片，告诉 AI 你想要什么。

它会引导你完成角色制作、拆分、建模和调整，最后让你的角色出现在桌面上。

**不会画画？没关系。**\
**不会建模？没关系。**\
**从来没有使用过 Live2D？也没关系。**

你只需要决定她是不是你喜欢的样子。

## 从角色参考图到高精度立绘

**想让她的眼睛更有辨识度，又不想改变她的神情？** 你可以让 AI 先试几种画法。这个 Skill 会引导 AI 保留你喜欢的特征，把不同方案并排给你看，再把你选中的细节做进分层立绘。

![左侧为初始参考，中间为分层定稿，右侧放大对比原稿眼睛、锁孔形瞳孔和心形锁](assets/oc-design.jpg)

这位 OC 保留了原稿的银紫长发、玫瑰发饰和黑红裙装。我们试了两种锁孔造型，最后选了轮廓更柔和的一款，让红瞳和胸前的心形锁有了呼应。肩线和裙摆也经过几轮微调。

**定稿为 3258 × 4344 像素、104 层的 PSD。** 这是作者和 AI 多轮选稿、精修的成果。[看看她转头和变换表情 ↓](#效果预览)

> 从单张图开始，AI 会先带你看局部试装效果。自动绑定使用单独安装的 [PSD2Live](https://github.com/tsunehimatoi/psd2live)。桌面展示还需要兼容的播放器，一键启动和长时间运行仍在测试中。

<div align="center">

<p>
  <a href="README.md">English</a> ·
  <a href="README_zh.md"><strong>简体中文</strong></a>
</p>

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

## 立刻开始

### 已有 AI 桌面助手（如 OpenAI Codex）

直接复制下面这句话发给你的 AI 助手，不需要打开命令行，也不用手动配路径：

```text
请从 https://github.com/MonoAska/live2d-prep-cubism 安装这个技能，检查能否使用，然后带我做一只桌宠。
```

按提示确认安装后，直接把你的角色图片（只有一张正面图也可以）、分层 PSD 或现有模型文件夹发给它即可。想局部修改时直接说“眼睛小一点，头发别变”或“恢复上一版眼睛，其他都保留”。

### 还没有 AI 助手？

👉 查看一页式入门：[首次上手与安装指南](references/onboarding.md)（含官方宿主下载、一次性登录提示，以及重复安装/卸载不删作品说明）。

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
  <p><sub>离线单文件图层审阅台（<code>studio.py</code>）：支持同尺度 A/B 分屏对照、姿态切换、1/10 px 微调与红框批注。新手也可以直接用自然语言或圈注截图提出修改，不强制导出 JSON。内置 16 层示例猫仅用于自检或主动体验，有角色图时会直接从你的图开始。</sub></p>
</div>

</details>

---

## 工作方式

```mermaid
flowchart LR
    A["给图 / 分层 PSD / 现成模型<br/>自动识别起点与续做记录"] --> B["离线试装与自然语言精修<br/>保留原画特征 · 支持按件回退"]
    B --> C{"交付目标"}
    C -->|"只要分层稿"| D1["RGB8 sRGB 分层 PSD<br/>完成即停"]
    C -->|"动态预览 / 桌宠"| D2["PSD2Live 自动绑定<br/>复核眼口分类 · 导出校验"]
    D2 --> D3["运行包校验与桌宠交付<br/>区分五级实测结论"]
    C -->|"手工精修 / 直播"| D4["Cubism 建模 / 自研引擎<br/>或 WebGL + OBS 分支"]
```

- **自动选最短路径**：已有分层 PSD 不重新拆图，已有完整运行包直接体检交付；新会话说“继续”即可按 `progress.md` 接上，不重复扣费、不改写原件。
- **按需展开复杂度**：只有正面图就能开工，默认不追问三视图、执行方式或技术路线；所有改动落在独立工作副本，未经授权不上传角色、不装软件、不开摄像头。
- **保留原有完整能力**：支持 **Dot**（GPT 的 Codex 内的个人云端智能体）与手操双轨发包、离线 HTML 审阅、Cubism 分层 PSD 导出、PSD2Live 本机 MCP 接入与 WebGL / OBS 直播分支。

---

## 当前已验证范围

本技能严格区分五级交付结论（**静态试装 / 动态预览 / 可重开工程 / 已验证运行包 / 已验证桌宠**），未实机通过的环节如实标注：

| 环节 | 当前状态 | 说明 |
|---|---|---|
| 离线发包（Dot / 手操）与回稿校验 | **已验证** | 仅需 Python 3.10+ 标准库，含 SHA-256 清单与路径安全校验 |
| 离线 HTML 审阅台与 RGB8 sRGB PSD 导出 | **已验证** | 含真实 sRGB ICC 色彩变换校验、8 位深检查与全段二进制回读，支持中文与带空格路径 |
| 只读环境自检与运行包体检（`doctor.py` / `check_delivery.py`） | **基础检查通过** | 请指定 `.model3.json` 入口。检查文件引用、大小写、路径范围和文件头，实际显示效果需在播放器中验证。 |
| PSD2Live 本机导入、眼口纠偏与工程复开 | **部分验证** | 在 Windows x64 和 PSD2Live 3.15.0 上用两份分层 PSD 测过眨眼、张口和转头。遇到闭眼残色或口腔隐藏时，按[眼口绑定纠偏指南](references/psd2live.md#eye-mouth)复核。 |
| 本机桌宠播放器一键复开与长时运行 | **待实机验证** | 当前先交付已验证运行包与可重开工程，完成播放器复开与稳定性验收后再启用“已验证桌宠”承诺 |

---

## 开发者与命令行（展开查看）

<details>
<summary><strong>1. 手动安装技能与环境依赖</strong></summary>

```bash
# 克隆到 Codex / Antigravity / 通用项目技能目录
git clone https://github.com/MonoAska/live2d-prep-cubism.git .agents/skills/live2d-prep-cubism
```

- `packet.py`、`doctor.py`、`check_delivery.py` 仅依赖 **Python 3.10+ 标准库**，零联网。
- `studio.py` 与 `psd_writer.py` 需要 **Pillow 10+（含 ImageCms）**：
  ```bash
  python -m pip install "Pillow>=10"
  ```
- OpenAI Codex 内置 [`agents/openai.yaml`](agents/openai.yaml)，也可用 `$live2d-prep-cubism` 直接调用。

</details>

<details>
<summary><strong>2. 命令行速查与测试</strong></summary>

| 命令 | 依赖 | 用途 |
|---|---|---|
| `python scripts/doctor.py <packet\|assembly\|rig\|delivery\|all> [--workdir DIR] [--json]` | Python 3.10+ 标准库 | 只读按步骤检查本机依赖、目录可写性与回环 MCP 端口 |
| `python scripts/studio.py demo <目录>` | Python 3.10+, Pillow 10+ | 生成 16 层示例猫、`scene.json` 与离线 `review.html` |
| `python scripts/studio.py preview <scene.json> <输出.html>` | Python 3.10+, Pillow 10+ | 生成带场景指纹的离线单文件审阅页 |
| `python scripts/studio.py psd <scene.json> <输出.psd>` | Python 3.10+, Pillow 10+ | 导出带全段二进制回读的 RGB8 sRGB PSD v1 与 `.layers.json` |
| `python scripts/packet.py <brief.json> <agent\|dot\|manual> <输出.zip>` | Python 3.10+ 标准库 | 生成生图助手、Dot（Codex 个人云端智能体）或手操提示词包 |
| `python scripts/check_delivery.py <model3.json或目录> [--json]` | Python 3.10+ 标准库 | 只读校验运行包引用、大小写、路径越界与孤立 `.moc3` |
| `python -B -m unittest discover -s tests -v` | Python 3.10+ 标准库 | 运行 `doctor.py` 与 `check_delivery.py` 单元测试 |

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
│   ├── test_doctor.py       # doctor.py 单元测试
│   └── test_delivery.py     # check_delivery.py 单元测试
├── assets/
│   ├── review.html          # 受 CSP 保护的离线图层审阅台模板
│   ├── oc-*                 # 角色封面、设计对比和表情预览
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
