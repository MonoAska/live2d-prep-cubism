<div align="center">

<img src="assets/oc-cover.jpg" alt="Live2D Prep — a silver-haired OC with keyhole pupils that echo her heart-shaped locket" width="100%" />

</div>

# 让你的 OC 活起来

只需要一张角色图片，告诉 AI 你想要什么。

它会引导你完成角色制作、拆分、建模和调整，最后让你的角色出现在桌面上。

**不会画画？没关系。**\
**不会建模？没关系。**\
**从来没有使用过 Live2D？也没关系。**

你只需要决定她是不是你喜欢的样子。

## 从角色参考图到高精度立绘

**想让她的眼睛更有辨识度，又不想改变她的神情？** 这个 Skill 会引导 AI 保留你喜欢的特征，让你对比不同设计，再把选中的细节做进分层立绘。

![初始参考与分层定稿对比。Original reference, layered artwork and close-ups of the eyes and locket.](assets/oc-design.jpg)

这位 OC 试过两种锁孔形瞳孔，最终选了更柔和的一款，和胸前的心形锁相呼应。经过多轮选稿和精修，定稿为 **3258 × 4344 像素、104 层的 PSD**。[看看她转头和变换表情 ↓](#preview)

> 自动绑定使用单独安装的 [PSD2Live](https://github.com/tsunehimatoi/psd2live)。桌面展示还需要兼容的播放器，一键启动和长时间运行仍在测试中。[查看中文上手指南](README_zh.md#立刻开始)

## Bring your OC to life

Share a character image and tell your AI assistant what you have in mind. It will guide you through separating the artwork into layers, rigging your character, and adjusting how she moves. You can start without drawing, modeling, or Live2D experience. You decide when she looks right.

**From reference to layered illustration.** The artist compared two pupil designs and chose the softer keyhole shape to echo the heart-shaped locket. After several rounds of feedback on the eyes, shoulders and skirt, the finished PSD measured **3258 × 4344 pixels across 104 layers**. [See nine head poses and six expressions ↓](#preview)

Automatic rigging uses a separate installation of [PSD2Live](https://github.com/tsunehimatoi/psd2live). Desktop display requires a compatible player. One-click launch and long sessions are still under test.

<div align="center">

<p>
  <a href="README.md"><strong>English</strong></a> ·
  <a href="README_zh.md">简体中文</a>
</p>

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

## Get Started

### Already Using an AI Desktop Host (e.g., OpenAI Codex)

Copy and send this single prompt to your AI assistant — no terminal, no manual cloning, no PATH setup required:

```text
Install the skill from https://github.com/MonoAska/live2d-prep-cubism, check that it works, and help me make a desktop pet from my character.
```

After approving the host's install prompt, simply drop in your character image (a single front illustration is enough), an existing layered PSD, or a runtime model folder. Give feedback in plain language like *"make the eyes slightly smaller, keep the hair unchanged"* or *"revert only the eyes to the previous version."*

### Don't Have an AI Assistant Yet?

👉 Follow the one-page setup guide: **[Onboarding & Installation Guide](references/onboarding.md)** (official host download, one-time sign-in notes, and safe upgrade/uninstall guarantees that never delete your artwork).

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
  <p><sub>Self-contained offline HTML Layer Review Workbench (<code>studio.py</code>) — same-scale A/B split wipe, pose switching, 1/10 px nudging, and red-box notes. Beginners can simply give natural-language feedback or annotated screenshots without exporting JSON. The built-in 16-layer cat fixture is only for self-checks or opt-in demos; if you share your own character art, the workflow starts directly with yours.</sub></p>
</div>

</details>

---

## How It Works

```mermaid
flowchart LR
    A["Image / Layered PSD / Runtime<br/>Auto-detect entry & progress.md"] --> B["Offline Assembly & Plain-Language Fixes<br/>Preserve identity · Per-part rollback"]
    B --> C{"Your Goal"}
    C -->|"Layered PSD only"| D1["RGB8 sRGB Layered PSD<br/>Stop when ready"]
    C -->|"Animated preview / Pet"| D2["PSD2Live Auto-Rigging<br/>Verify eyes/mouth · Check bundle"]
    D2 --> D3["Runtime Check & Pet Handoff<br/>5-level honest delivery status"]
    C -->|"Manual Rig / Livestream"| D4["Cubism Rigging / Custom Engine<br/>or WebGL + OBS Branch"]
```

- **Start where you are.** Existing layered PSDs skip re-splitting. If you have a complete runtime package, the assistant checks its files using Python’s standard library and skips image generation, rigging and Pillow installation. Say *"continue"* to resume from `progress.md` without overwriting the originals.
- **Beginner-First Guardrails**: Starts from a single front illustration without demanding 3-view turnarounds, tool picks, or JSON handoffs upfront. All edits go into new working copies; nothing is uploaded, billed, installed, or camera-enabled without explicit consent.
- **Full Power Retained**: Includes **Dot** (*personal cloud agent inside GPT's Codex*) and manual batch packaging, offline HTML review, Cubism-ready PSD export, local PSD2Live MCP guidance, and opt-in Cubism / custom-engine / WebGL + OBS livestream branches.

---

## Verified Scope

This skill separates five delivery levels (**Static Assembly / Animated Preview / Reopenable Project / Verified Runtime Package / Verified Desktop Pet**) and only claims what has actually been tested:

| Capability | Status | Notes |
|---|---|---|
| Offline batch packets (Dot / Manual) & return QA | **Verified** | Python 3.10+ stdlib only, SHA-256 manifests, archive safety checks |
| Offline HTML review workbench & RGB8 sRGB PSD export | **Verified** | Real `ImageCms` sRGB transform check, 8-bit PNG depth guard, full binary readback, Unicode/spaced paths |
| Environment and runtime bundle checks (`doctor.py` / `check_delivery.py`) | **Basic checks passed** | Supply the `.model3.json` entry point. The validator checks references, filename case, path boundaries and file headers. Verify playback separately. |
| Local PSD2Live import, eye and mouth corrections, and reopening | **Partially verified** | Tested blinks, mouth opening and head turns on two layered PSDs with PSD2Live 3.15.0 on Windows x64. See the [eye and mouth guide](references/psd2live.md#eye-mouth) for missing lashes, residual eye color or hidden mouth artwork. |
| Standalone desktop pet player reopen & soak test | **Pending Real-Machine QA** | Delivers verified runtime packages and reopenable projects today; one-click offline desktop pet claims remain gated until player reopen & soak tests pass |

---

## Developer CLI Reference

<details>
<summary><strong>1. Manual Skill Installation &amp; Dependencies</strong></summary>

```bash
# OpenAI Codex / Antigravity / Universal (.agents/skills)
git clone https://github.com/MonoAska/live2d-prep-cubism.git .agents/skills/live2d-prep-cubism
```

- `packet.py`, `doctor.py`, and `check_delivery.py` use **Python 3.10+ stdlib only** (100% offline).
- `studio.py` and `psd_writer.py` require **Pillow 10+ (with `ImageCms`)**:
  ```bash
  python -m pip install "Pillow>=10"
  ```
- OpenAI Codex includes [`agents/openai.yaml`](agents/openai.yaml) and also supports direct `$live2d-prep-cubism` invocation.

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
| `python scripts/check_delivery.py <model3.json_or_dir> [--json]` | Python 3.10+ stdlib | Read-only check of `.model3.json` references, exact case, traversal & orphan `.moc3` |
| `python -B -m unittest discover -s tests -v` | Python 3.10+ stdlib | Run unit tests for `doctor.py` and `check_delivery.py` |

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
│   ├── test_doctor.py       # Unit tests for doctor.py
│   └── test_delivery.py     # Unit tests for check_delivery.py
├── assets/
│   ├── review.html          # CSP-sandboxed offline review workbench template
│   ├── oc-*                 # Character cover, design comparison and expressions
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
