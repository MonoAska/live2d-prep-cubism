<div align="center">

<img src="assets/banner.svg" alt="live2d-prep-cubism banner" width="100%" />

<br />
<br />

**将角色人设、立绘或三视图一步步转化为可直接导入 Live2D Cubism 的分层 PSD —— 内置决策门控工作流、Dot / 手操双轨生图发包工具，以及零依赖离线 HTML 交互审阅台。**

<p>
  <a href="README.md">English</a> ·
  <a href="README_zh.md"><strong>简体中文</strong></a>
</p>

<p>
  <a href="https://github.com/MonoAska/live2d-prep-cubism/stargazers"><img src="https://img.shields.io/github/stars/MonoAska/live2d-prep-cubism?style=flat-square&color=80ebcf&labelColor=111f36" alt="GitHub Stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-48b8d0?style=flat-square&labelColor=111f36" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-38bdf8?style=flat-square&labelColor=111f36&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Pillow-10%2B%20(ImageCms)-fbbf24?style=flat-square&labelColor=111f36" alt="Pillow 10+" />
  <img src="https://img.shields.io/badge/Runtime-100%25%20%E7%A6%BB%E7%BA%BF-c084fc?style=flat-square&labelColor=111f36" alt="100% 离线" />
</p>

<p>
  <a href="#效果预览">效果预览</a> ·
  <a href="#痛点与方案">痛点与方案</a> ·
  <a href="#工作流总览">工作流</a> ·
  <a href="#安装为技能">安装技能</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#命令行速查">命令行</a> ·
  <a href="#边界与限制">边界限制</a>
</p>

</div>

---

## 效果预览

<div align="center">
  <img src="assets/preview.png" alt="离线图层审阅台演示界面，展示内置 16 层示例猫" width="100%" />
  <p><sub>运行 <code>studio.py demo</code> 生成的单文件离线图层审阅台 —— 内置 16 层纯程序绘制示例猫，支持姿态切换、A/B 分屏对照、像素级微调、红框批注与结构化 JSON 反馈导出。</sub></p>
</div>

---

## 痛点与方案

用 AI 协助准备 Live2D 分层原画时，最常踩的坑都集中在“生图”和“Cubism 导入”之间的断层：层名混乱、切片被自动居中导致坐标错位、返修靠文字盲猜、导出的 PSD 色彩空间或结构异常。

| 常见痛点 | `live2d-prep-cubism` 的解法 |
|---|---|
| AI 擅自魔改人设、跳过关键确认直接推进 | **决策门控流程** —— 先检查已有图和进度，每次只问一个关键决定，并维护可回退的制作记录 |
| 机器批处理说明和人手粘贴提示词混为一谈 | **双轨发包工具（`packet.py`）** —— 分别生成面向 **Dot**（GPT 的 Codex 内的个人云端智能体）的机读包，或不含压缩包路径污染的手操纯提示词包，附带 SHA-256 清单 |
| 部件偏差靠肉眼估、修改意见靠聊天描述 | **离线 HTML 图层审阅台（`studio.py preview`）** —— 单文件 CSP 隔离页面，支持缩放平移、A/B 分屏对比、α 裁切模拟、1/10 px 微调、红框批注和带场景指纹的 JSON 反馈闭环 |
| 导出的 PSD 进 Cubism 偏色、缺通道或损坏 | **带回读校验的 PSD v1 导出器（`studio.py psd`）** —— 导出 RGB 8 位 sRGB 分层 PSD 与 `.layers.json`，校验真实 sRGB ICC 色彩变换与 8 位深度，并做全段二进制回读验证 |
| 未实测就夸大绑定与面捕效果 | **客观的后续路线对比** —— 交付分层稿后，客观对比 Cubism 建模（用户学习操作，AI 辅助）与 AI 自研引擎的投入、优缺点与先验小样 |

---

## 工作流总览

```mermaid
flowchart LR
    A["1. 核对参考材料<br/>正面 / 侧面 / 背面"] --> B["2. 母版与拆件计划<br/>全身坐标 + 裁切映射"]
    B --> C{"3. 选择执行方式"}
    C -->|"Dot（Codex 个人云端智能体）"| D1["Dot 机读任务包<br/>START_HERE + manifest"]
    C -->|"用户手操 / 手绘"| D2["手操提示词包<br/>纯画面指令 + 图号对照"]
    D1 --> E["4. 回稿验收与离线 HTML 审阅<br/>A/B 分屏 · 微调 · 红框批注"]
    D2 --> E
    E -->|"导入反馈 JSON 精准迭代"| E
    E --> F["5. 导出 Cubism PSD<br/>RGB8 sRGB PSD + layers.json"]
    F --> G{"后续动态路线"}
    G --> H1["Cubism 建模"]
    G --> H2["AI 自研引擎"]
```

<details>
<summary><strong>展开查看五个阶段说明</strong></summary>

1. **确认材料与起步方式** —— 先打开已有图片识别视角、表情与姿势，核对是否同一版设定，再确认是否有完整三视图，不擅自重设计。
2. **建立母版与拆件计划** —— 统一左上角原点与角色自身 `L/R` 左右规则（未镜像正面画面中，角色左眼在画面右侧），由动作反推最少独立层、绘制顺序与遮罩源。
3. **发包前选择执行方式** —— 仅在需要新画部件时触发，由用户决定走哪条线：
   - **Dot**（*GPT 的 Codex 内的个人云端智能体*）：打包 `START_HERE.txt`、`refs/` 与 `manifest.json`，明确逐件固定命名与回传要求。
   - **用户手操**：`START_HERE.txt` 给出 `图1（refs/ref_01.png）` 编号对照，`prompts/NN_ID.txt` 仅含画面指令与图号引用，不含压缩包内部路径，可直接整段粘贴给图像工具。
4. **装配与交互精修** —— 每次可见装配和返修都生成版本化单文件离线 HTML，支持多底色、姿态切换、A/B 分屏微调、隐藏层防误移保护与带完整场景哈希的 JSON 反馈。
5. **分层 PSD 交付与路线选择** —— 输出 RGB 8 位 sRGB 未压缩分层 PSD（保留完整原画，在 Cubism 内设置裁切）和 `.layers.json`，完成后询问继续精修画面或进入动态建模路线对比。

</details>

---

## 核心特性

- **100% 离线本地运行** —— `packet.py` 仅依赖 Python 标准库；`studio.py` 与 `psd_writer.py` 仅需 Pillow 10+（含 ImageCms）；生成的审阅页受严格 CSP（`default-src 'none'`）保护，断网即可使用。
- **真实色域与位深把关** —— 读取 PNG IHDR 校验 8 位深度（拦截 16 位静默截断）；切片支持 `RGBA`、`LA` 与带透明信息的调色板 `P` 模式，参考图也支持 8 位 RGB/RGBA PNG；通过 `ImageCms` 真实色彩变换验证嵌入的 ICC 是否为 sRGB，而非脆弱的字符串匹配。
- **贴合 Live2D 规范的图层语义** —— 强制大小写不敏感的唯一 ASCII 图层 ID（`^[A-Za-z][A-Za-z0-9_]{0,30}$`），保持全身坐标、禁止切片逐片自动居中；审阅页模拟 `clip` 裁切，PSD 保留完整原画供 Cubism 配置 Clipping ID。
- **PSD 全段二进制回读与失败清理** —— 写出后逐项回读文件头、段长度、负图层数、层记录、逐层通道像素、填充字节、全局蒙版段与白底合并图；校验失败自动清理本次新建的半成品文件。
- **内置零素材 16 层演示样例** —— `fixture.py` 纯代码绘制 16 层示例猫，不依赖外部原画或字体，60 秒即可跑通预览 + PSD 全链路。

---

## 安装为技能

将本仓库克隆到你所用 AI 编程助手的技能发现目录即可：

```bash
# OpenAI Codex / Antigravity / 通用项目目录（.agents/skills）
git clone https://github.com/MonoAska/live2d-prep-cubism.git .agents/skills/live2d-prep-cubism
```

<details>
<summary><strong>其他平台路径（全局 Antigravity、Claude Code、Codex 触发方式）</strong></summary>

- **Antigravity（全局生效）**
  ```bash
  git clone https://github.com/MonoAska/live2d-prep-cubism.git ~/.gemini/config/skills/live2d-prep-cubism
  ```
- **Claude Code（项目内或全局）**
  ```bash
  git clone https://github.com/MonoAska/live2d-prep-cubism.git .claude/skills/live2d-prep-cubism
  ```
- **OpenAI Codex** —— 仓库已内置 [`agents/openai.yaml`](agents/openai.yaml) 元数据，可直接通过以下方式触发：
  ```text
  $live2d-prep-cubism
  ```

</details>

> [!TIP]
> 即使不配合 AI Agent，所有脚本也可以作为独立命令行工具直接使用。

---

## 快速开始

### 1. 安装依赖

发包脚本只用 Python 3.10+ 标准库；审阅页生成与 PSD 导出需安装 Pillow 10+（含 `ImageCms`）：

```bash
python -m pip install "Pillow>=10"
```

### 2. 运行 16 层示例猫并导出 PSD

```bash
# 生成 16 层示例猫切片、scene.json 和离线审阅页
python scripts/studio.py demo review-demo

# 导出 RGB 8 位 sRGB 分层 PSD 与层表
python scripts/studio.py psd review-demo/scene.json review-demo/sample.psd
```

用浏览器打开 `review-demo/review.html`，即可体验姿态切换（常态 / 眨眼）、A/B 分屏对比、像素微调（按住 `Shift` 点击移动 10 px）、红框批注和反馈 JSON 导出。

### 3. 接入自己的角色图层

<details>
<summary><strong>查看 <code>scene.json</code> 配置示例（审阅页与 PSD 导出）</strong></summary>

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
<summary><strong>查看 <code>brief.json</code> 配置示例（Dot / 手操发包）</strong></summary>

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
# 生成 Dot（GPT 的 Codex 内的个人云端智能体）批量任务包
python scripts/packet.py brief.json dot Face_01_r1_dot.zip

# 或生成用户手操提示词包
python scripts/packet.py brief.json manual Face_01_r1_manual.zip
```

</details>

---

## 命令行速查

| 命令 | 依赖 | 产物 |
|---|---|---|
| `python scripts/studio.py demo <目录>` | Python 3.10+, Pillow 10+ | 16 层示例 PNG、`scene.json` 与离线 `review.html` |
| `python scripts/studio.py preview <scene.json> <输出.html>` | Python 3.10+, Pillow 10+ | 内嵌图层与指纹的单文件离线审阅页 |
| `python scripts/studio.py psd <scene.json> <输出.psd>` | Python 3.10+, Pillow 10+ | 带回读验证的 RGB8 sRGB PSD v1 与 `<输出>.layers.json` |
| `python scripts/packet.py <brief.json> dot <输出.zip>` | 仅 Python 3.10+ 标准库 | Dot 机读包（`START_HERE.txt`、`refs/`、`manifest.json`） |
| `python scripts/packet.py <brief.json> manual <输出.zip>` | 仅 Python 3.10+ 标准库 | 手操提示词包（`START_HERE.txt`、`refs/`、`prompts/`、`manifest.json`） |

---

## 目录结构

```text
live2d-prep-cubism/
├── SKILL.md                 # 主技能指令（YAML Frontmatter + 五阶段引导流程）
├── agents/
│   └── openai.yaml          # Codex 技能展示与默认提示配置
├── references/
│   ├── packets.md           # Dot 与用户手操发包结构、回稿验收规则
│   ├── review.md            # scene.json 规范、离线审阅闭环与 PSD 验收说明
│   └── routes.md            # Cubism 建模与 AI 自研引擎路线对比
├── scripts/
│   ├── studio.py            # 素材校验、离线审阅页生成与 CLI 入口
│   ├── psd_writer.py        # 扁平 RGBA PSD v1 写入器（含 sRGB ICC 与全段回读校验）
│   ├── packet.py            # Dot / 手操双轨离线发包脚本（附 SHA-256 清单）
│   └── fixture.py           # 零外部素材的 16 层几何猫示例生成器
├── assets/
│   ├── review.html          # 受 CSP 保护的离线图层审阅台模板
│   ├── banner.svg           # 仓库顶部 Banner
│   └── preview.png          # 审阅台演示截图
├── README.md                # 英文主文档
├── README_zh.md             # 中文文档
└── LICENSE                  # MIT 开源协议
```

---

## 边界与限制

> [!IMPORTANT]
> 本工具严格聚焦于**静态分层原画装配、视觉审阅与 Cubism 导入 PSD 交付**，**不生成** Live2D 变形器、关键形、物理模拟或面捕绑定。

- **在 Cubism 内设置裁切**：离线审阅页按 `clip` 模拟裁切，导出的 PSD 保留完整原画像素；导入 Live2D Cubism 后按 `.layers.json` 指定实际 Clipping ID。
- **PSD v1 格式限制**：仅支持普通混合模式的 8 位独立像素层与默认状态显隐；限制单边 ≤ `30,000 px`、画布总像素 ≤ `8,000 万`、未压缩输出 `< 2 GB`。超大工程请按景别或衣装分稿。
- **验收边界**：脚本的二进制回读校验仅确保文件结构与通道像素无损，无法替代在 Live2D Cubism Editor 中的实机导入、保存与重开验收。

---

## 开源协议

本项目基于 [MIT License](LICENSE) 开源，欢迎提 Issue、PR 或分享你的 Live2D 制稿工作流改进建议。
