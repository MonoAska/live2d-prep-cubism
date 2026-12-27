<div align="center">

<img src="assets/oc-cover.jpg" alt="Live2D Prep — a silver-haired OC with keyhole pupils that echo her heart-shaped locket" width="100%" />

</div>

[简体中文](README_zh.md) · [English](#get-started) · [角色效果](#preview)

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

[还没有 AI 助手？](references/onboarding.md) · [先试小猫，不用安装](assets/demo.html) · [查看转头与表情](#preview)

> 小猫示例在 GitHub 文件页点右上角的下载按钮，双击下载的 HTML 即可试用。制作自己的角色还取决于助手的绘图能力。自动绑定推荐单独安装的 [PSD2Live](https://github.com/tsunehimatoi/psd2live)，桌宠需要兼容播放器，一键复开仍在测试中。

## 从角色参考图到高精度立绘

**想让她的眼睛更有辨识度，又不想改变她的神情？** 这个 Skill 会引导 AI 保留你喜欢的特征，让你对比不同设计，再把选中的细节做进分层立绘。

![初始参考与分层定稿对比。Original reference, layered artwork and close-ups of the eyes and locket.](assets/oc-design.jpg)

这位 OC 试过两种锁孔形瞳孔，最终选了更柔和的一款，和胸前的心形锁相呼应。经过多轮选稿和精修，定稿为 **3258 × 4344 像素、104 层的 PSD**。[看看她转头和变换表情 ↓](#preview)

## Get Started

Start with a character picture. Your AI assistant will help refine the design, separate the artwork into layers and preview movement.

Use an assistant with local file and skill support, such as [Codex](https://developers.openai.com/codex/app/). Open a folder for your artwork and send this once.

```text
Install live2d-prep-cubism from the root of this repository
https://github.com/MonoAska/live2d-prep-cubism
Check that you can load it, then help me make a desktop pet.
```

**Already installed?** Share a picture and say “Show me a blink first. Keep the hairstyle.” You can also start with a layered PSD or the whole model folder. To resume, open the same folder and say “Continue.” If the skill doesn't appear, start a new chat or restart your assistant. [Skill setup](https://developers.openai.com/codex/skills/)

**Just looking?** [Download the offline demo](assets/demo.html) using GitHub’s **Download raw file** button, then open the HTML in a browser. Try **眨眼** (blink) and **复制意见** (copy feedback). Paste your notes into the chat yourself. The demo needs no drawing software.

Preparing your own art depends on your assistant’s tools. Automatic rigging uses a separate installation of [PSD2Live](https://github.com/tsunehimatoi/psd2live). Desktop display requires a compatible player. One-click relaunch and long sessions are still under test.

**From reference to layered illustration.** The artist compared two pupil designs and chose the softer keyhole shape to echo the heart-shaped locket. After several rounds of feedback on the eyes, shoulders and skirt, the finished PSD measured **3258 × 4344 pixels across 104 layers**. [See nine head poses and six expressions ↓](#preview)

<div align="center">

<p>
  <a href="https://github.com/MonoAska/live2d-prep-cubism/stargazers"><img src="https://img.shields.io/github/stars/MonoAska/live2d-prep-cubism?style=flat-square&color=80ebcf&labelColor=111f36" alt="GitHub Stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-48b8d0?style=flat-square&labelColor=111f36" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-38bdf8?style=flat-square&labelColor=111f36&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Review-Offline-c084fc?style=flat-square&labelColor=111f36" alt="Offline review" />
</p>

<p>
  <a href="#get-started">Get Started</a> ·
  <a href="#preview">Preview</a> ·
  <a href="#verified-scope">Verified Scope</a> ·
  <a href="#developer-cli-reference">Developer &amp; CLI</a>
</p>

</div>

---

## Preview

### Nine head poses rendered in PSD2Live

With layered art ready, ask your assistant to show you the character turning her head. We recommend [PSD2Live](https://github.com/tsunehimatoi/psd2live) for local rigging and pose previews. Check the shape of the face and eyes from each angle before choosing what to refine.

![Nine head poses from the PSD2Live project, arranged from the viewer's perspective with the front view in the center](assets/oc-head-turns.jpg)

We rendered these stills in PSD2Live 3.15.0 after correcting the eye and mouth rig. The camera stayed fixed, with X at ±22 and Y at ±15 around neutral. Physics and desktop playback were outside this test. [Pose preview guide](references/psd2live.md#head-turns)

### Six expressions from the same layered illustration

![Neutral, smiling, laughing, surprised, angry and sad expressions](assets/oc-expressions.png)

Watch how the eyelids, brows and mouth change together from a small smile to a laugh. These stills come from a browser-based preview of the layers before rigging.

<details>
<summary>Explore the offline layer review tool with the built-in cat example</summary>

<div align="center">
  <img src="assets/preview.png" alt="Offline Layer Review Workbench showing the 16-layer built-in cat fixture" width="100%" />
  <p><sub>Try the <a href="assets/demo.html">offline demo</a> to compare poses and copy notes into your chat. Expand the layer tools for positioning and split-screen comparison.</sub></p>
</div>

</details>

---

## How It Works

| Your starting point | What happens first |
|---|---|
| Image or idea | Identify key features, then try a small section of the face. The assistant flags hidden areas that need new artwork. |
| Layered PSD or editable project | Check the existing layers or reopen the chosen version. Stop at the PSD if you only need artwork. |
| Runtime model | Match the model to its textures and check its files before trying a player. |
| Changes | Ask to restore the previous eyes while keeping the current outfit. Compare the versions at the same scale. |

Work stays in separate copies. Additional uploads, charges, software installation and camera use require your permission. For local-only work, check that the host can view your art locally before sharing it. Optional guides cover [artwork packets](references/packets.md), [manual rigging and streaming](references/routes.md) in Chinese.

---

## Verified Scope

| Capability | Status | Notes |
|---|---|---|
| Offline artwork packets | **Verified** | Creates a local ZIP and checks its manifest and integrity. Sending, generating and reviewing returned art are separate steps. |
| Offline HTML review workbench & RGB8 sRGB PSD export | **Verified** | Real `ImageCms` sRGB transform check, 8-bit PNG depth guard, layer channel readback, Unicode/spaced paths |
| Environment and runtime bundle checks (`doctor.py` / `check_delivery.py`) | **Basic checks passed** | Supply the model folder or a specific entry. Checks include file references, filename case, path boundaries, model headers and PNG chunks. Verify playback separately. |
| Local PSD2Live import, eye and mouth corrections, and reopening | **Partially verified** | Tested blinks, mouth opening and head turns on two layered PSDs with PSD2Live 3.15.0 on Windows x64. See the [eye and mouth guide](references/psd2live.md#eye-mouth) for missing lashes, residual eye color or hidden mouth artwork. |
| Standalone desktop pet player reopen & soak test | **Pending Real-Machine QA** | Check launch, relaunch and stability in the actual desktop player. |

---

## Developer CLI Reference

<details>
<summary><strong>1. Manual Skill Installation &amp; Dependencies</strong></summary>

```bash
# Codex project installation
git clone https://github.com/MonoAska/live2d-prep-cubism.git .agents/skills/live2d-prep-cubism
```

- `packet.py`, `doctor.py`, and `check_delivery.py` use **Python 3.10+ stdlib only**. The rig check probes a local port only.
- `studio.py` and `psd_writer.py` require **Pillow 10+ (with `ImageCms`)**:
  ```bash
  python -m pip install "Pillow>=10"
  ```
- This skill includes [`agents/openai.yaml`](agents/openai.yaml) and also supports direct `$live2d-prep-cubism` invocation.

</details>

<details>
<summary><strong>2. CLI Reference &amp; Unit Tests</strong></summary>

| Command | Dependencies | Purpose |
|---|---|---|
| `python scripts/doctor.py <packet\|assembly\|rig\|delivery\|all> [--workdir DIR] [--json]` | Python 3.10+ stdlib | Read-only step-scoped dependency, writability & loopback MCP check |
| `python scripts/studio.py demo <folder>` | Python 3.10+, Pillow 10+ | Build the 16-layer procedural cat fixture, `scene.json`, and offline `review.html` |
| `python scripts/studio.py preview <scene.json> <out.html>` | Python 3.10+, Pillow 10+ | Build a single-file CSP-sandboxed offline review page with scene fingerprint |
| `python scripts/studio.py psd <scene.json> <out.psd>` | Python 3.10+, Pillow 10+ | Export an RGB8 sRGB PSD v1 with binary readback verification + `.layers.json` |
| `python scripts/packet.py <brief.json> <agent\|dot\|manual> <out.zip>` | Python 3.10+ stdlib | Build a batch ZIP for an image agent, Dot (personal cloud agent inside GPT's Codex), or manual prompts |
| `python scripts/check_delivery.py <model_or_dir> [--json]` | Python 3.10+ stdlib | Read-only check of `.model3.json` references, exact case, traversal & orphan `.moc3` |
| `python -B -m unittest discover -s tests -v` | Python 3.10+ stdlib | Check setup, model bundles and the demo. PSD test skips if Pillow is unavailable. |

</details>

<details>
<summary><strong>3. Example <code>scene.json</code> &amp; <code>brief.json</code></strong></summary>

**`scene.json` (Review Workbench & PSD Export)**

```json
{
  "title": "Expression Fit v02",
  "size": [1000, 1200],
  "states": ["Default", "Closed"],
  "views": {"Face": [180, 80, 640, 650], "Eyes": [290, 290, 420, 165]},
  "layers": [
    {"id": "Face", "file": "parts/face.png", "x": 200, "y": 100},
    {"id": "White_L", "file": "parts/white.png", "x": 530, "y": 330, "states": ["Default"]},
    {"id": "Iris_L", "file": "parts/iris.png", "x": 560, "y": 310, "clip": "White_L", "states": ["Default"]},
    {"id": "Closed_L", "file": "parts/closed.png", "x": 530, "y": 360, "states": ["Closed"]}
  ]
}
```

**`brief.json` (Dot / Manual Batch Packets)**

```json
{
  "batch": "Face_01_r1",
  "refs": [
    {"file": "front.png", "use": "Primary reference for proportions and lighting direction"},
    {"file": "eye.png", "use": "Close-up of screen-right eye for line weight and color"}
  ],
  "style": "Match the original illustration style, line weight, shading, and front-facing view.",
  "parts": [
    {
      "id": "Eye_Iris_L",
      "target": "Complete iris disc for character's left eye (screen right)",
      "keep": "Outer dark ring, pupil anchor, and vertical gradient",
      "omit": "Eyelids, sclera, eyelashes, separate pupil, and separate highlights",
      "extend": "Arcs occluded by upper and lower eyelids into a continuous circle",
      "check": "No clipped rim; masks cleanly to sclera during horizontal eye movement"
    }
  ]
}
```

</details>

<details>
<summary><strong>4. Project Structure &amp; Boundaries</strong></summary>

```text
live2d-prep-cubism/
├── SKILL.md                 # Main agent workflow (beginner shortest path + 5-level delivery)
├── agents/openai.yaml       # Codex skill metadata
├── references/
│   ├── onboarding.md        # One-page install, no-host setup & safe uninstall guide
│   ├── recovery.md          # Entrypoint detection, progress.md schema, partial rollback & recovery
│   ├── packets.md           # Dot (Codex cloud agent) vs. manual batching & return QA
│   ├── review.md            # scene.json spec, plain-language review loop & PSD limits
│   ├── psd2live.md          # Local PSD2Live MCP handshake, known 3.15.0 caveats & checks
│   ├── desktop.md           # Desktop pet player criteria, reopen verification & fallback
│   └── routes.md            # PSD2Live / Cubism / Custom Engine / Livestream branches
├── scripts/
│   ├── doctor.py            # Read-only step-scoped environment check (stdlib only)
│   ├── check_delivery.py    # Read-only runtime bundle validator (stdlib only)
│   ├── studio.py            # Asset validator, offline HTML builder & PSD CLI
│   ├── psd_writer.py        # Flat RGBA PSD v1 writer with sRGB ICC & binary readback
│   ├── packet.py            # Offline Dot / manual ZIP packet generator
│   └── fixture.py           # Zero-asset 16-layer geometric cat demo generator
├── tests/
│   ├── test_review.py       # Offline demo and PSD smoke tests
│   ├── test_doctor.py       # Unit tests for doctor.py
│   └── test_delivery.py     # Unit tests for check_delivery.py
├── assets/
│   ├── demo.html            # Standalone cat demo
│   ├── review.html          # CSP-sandboxed offline review workbench template
│   ├── oc-*                 # Character cover, design, poses and expressions
│   ├── banner.svg           # Original cat banner
│   └── preview.png          # Review workbench screenshot
├── README.md                # English landing page
├── README_zh.md             # Chinese landing page
└── LICENSE                  # MIT License
```

- **Privacy & Format Limits**: Local review HTML embeds all layers (including hidden ones) — do not share it publicly by default. The PSD v1 writer enforces max edge `30,000 px`, max canvas `80,000,000 px`, and `< 2 GB` output (split by framing rather than downscaling artwork). This repository ships zero third-party installers, model weights, tokens, or private character art.

</details>

---

## License and acknowledgments

This skill's code and documentation use the [MIT License](LICENSE).

**Character artwork is for display only.** The author reserves the rights to the character design and illustrations in `assets/oc-*`. The MIT license does not cover this artwork. Please contact the author before reusing it.

Thanks to [tsunehimatoi and the PSD2Live contributors](https://github.com/tsunehimatoi/psd2live). The AI assistant connects to a separately installed copy of PSD2Live over local MCP for automatic rigging, pose previews and model export. This repository does not bundle PSD2Live source code, executables or runtime libraries.

The [PSD2Live 3.15.0 licensing notes](https://github.com/tsunehimatoi/psd2live/blob/v3.15.0/README.md#许可) list GPL-3.0 for the application and MIT for selected modules, including the p2lrt runtime. Before redistributing components, check their licenses and [third-party notices](https://github.com/tsunehimatoi/psd2live/blob/v3.15.0/THIRD_PARTY_NOTICES.md) for the version you use. Official Live2D SDKs and runtimes have their own license terms.
