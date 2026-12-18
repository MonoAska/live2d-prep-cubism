![Live2D Prep · Layered PSDs for Cubism](assets/banner.svg)

**English** · [简体中文](README_zh.md)　 [How to use](#how-to-use) · [Preview](#preview) · [CLI](#cli)

**Live2D Prep** is an Agent Skill for turning a character illustration into a **layered PSD and clipping map for Cubism**. Plan layers with your assistant, prepare art requests, then align transparent PNGs and mark up revisions in an offline browser.

## How to use

**Copy this prompt to install and test the skill.** Open your project in any assistant that can read and write local files and run commands. It can read `SKILL.md` directly even without native skill support. The built-in cat demo needs no artwork or image generation service.

```text
Install and verify this GitHub repo
in the current project.
MonoAska/live2d-prep-cubism

Check for an existing installation.
Preserve local edits. Put the full repo
in your project skills directory.
If you lack native skill support, use
tools/live2d-prep-cubism
and read SKILL.md directly.

Use a Python 3.10+ virtual environment.
Install Pillow 10+ and check that
PIL.ImageCms imports successfully.
Follow references/review.md to run
scripts/studio.py demo and psd.
Use a fresh project folder and verify
review.html, a 16-layer sample.psd
and sample.layers.json.

Report the install path, how to use it,
output paths and any failed or skipped
steps. Keep the test local. Do not
upload art, generate art or send jobs.
```

### Start your own character

Attach your illustration or turnaround and send this to your assistant. A front view is enough to begin.

```text
Read SKILL.md in live2d-prep-cubism
and follow it to review my art.
Preserve the design. Ask which movements
I want, then plan the first layer batch.
If we need new artwork, ask which image
agent I want or if I prefer manual work.
Wait for my choice before packaging.
```

<details>
<summary><strong>Manual installation and assistant shortcuts</strong></summary>

Run this from your project root. Check for an existing installation first. For automatic discovery, replace the destination with your assistant's project folder from the table.

```bash
git clone https://github.com/MonoAska/live2d-prep-cubism.git tools/live2d-prep-cubism
```

| Assistant | Project folder | Start |
|---|---|---|
| Other assistants | e.g. `tools/live2d-prep-cubism` | Give the path to [SKILL.md](SKILL.md) and read references as needed |
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/live2d-prep-cubism` | `/live2d-prep-cubism` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/live2d-prep-cubism` | `/live2d-prep-cubism` |
| Codex | `.agents/skills/live2d-prep-cubism` | `$live2d-prep-cubism` |

Keep the whole folder together. [OpenAI metadata](agents/openai.yaml) is optional. Chat-only assistants can help with planning and prompts. Creating files requires a local command runner.

If the assistant doesn't find the skill, reopen the project or ask it to read the installed `SKILL.md` directly. You can also [run the scripts yourself](#cli).

</details>

## Preview

![The offline review page with the demo cat on the left and controls for poses, layer alignment and annotations on the right](assets/preview.png)

**Try moving the pendant one pixel to the right.** Open the demo's `review.html`, choose the pendant view (吊牌) and select `Badge`. Click the right arrow once. Switch to split view (分屏对比) and drag the divider to check the change.

| What to check | How to check it |
|---|---|
| Highlights visible through closed eyes | Zoom in and switch between the default pose (常态) and blink (眨眼). |
| Gaps and white fringes | Toggle layers over light, dark, green or checkerboard backgrounds. |
| A joint that looks slightly off | Drag the layer, then click an arrow for 1 px or Shift-click for 10 px. |
| A fix to send back to your assistant | Draw a box, record a note and export the feedback JSON. |

The page runs offline and embeds all artwork, including hidden layers and the reference image. Check what you can share. **Export feedback before closing** to keep your edits. Ask the assistant to apply the approved changes to the scene file.

## Workflow

1. **Review the design.** Pick a front view. Use side and back views to check overlaps. Map each movement to the layers, canvas coordinates, drawing order and masks it needs.
2. **Request missing artwork.** Choose a batch for an image agent that accepts reference images or individual prompts for manual work. The script builds a local ZIP. You decide where to send it.
3. **Assemble and revise.** Check the transparent PNGs and align them on one canvas. Compare successive versions at the same zoom and save a review page for each round.
4. **Hand off for rigging.** Export the layered PSD and `.layers.json`. Set up clipping in Cubism. When you're ready for motion, compare Cubism rigging with a custom runtime.

[Art packets](references/packets.md) · [Scenes and review](references/review.md) · [Rigging options](references/routes.md) · Guides and review controls are in Chinese.

## CLI

Run these commands from the skill repository root with Python 3.10+ in an activated virtual environment. If you only need art packets, the Python standard library is enough.

```bash
python -m pip install "Pillow>=10"
python -c "from PIL import ImageCms"
python scripts/studio.py demo review-demo
python scripts/studio.py psd review-demo/scene.json review-demo/sample.psd
```

Open `review-demo/review.html` in a browser. The same directory contains `sample.psd` and `sample.layers.json`. Choose fresh output names for another run.

<details>
<summary><strong>Build a review page and PSD from your own PNGs</strong></summary>

Save this example as `scene.json`. Adjust the paths, dimensions and positions for your artwork. List layers back to front. `L` means the character's left, on screen right in an unmirrored front view.

```json
{
  "title": "Expression Fit v02",
  "size": [1000, 1200],
  "states": ["Default", "Closed"],
  "views": {
    "Face": [180, 80, 640, 650],
    "Eyes": [290, 290, 420, 165]
  },
  "layers": [
    {"id": "Face", "file": "parts/face.png", "x": 200, "y": 100},
    {"id": "White_L", "file": "parts/white.png", "x": 530, "y": 330, "states": ["Default"]},
    {"id": "Iris_L", "file": "parts/iris.png", "x": 560, "y": 310, "clip": "White_L", "states": ["Default"]},
    {"id": "Closed_L", "file": "parts/closed.png", "x": 530, "y": 360, "states": ["Closed"]}
  ]
}
```

```bash
python scripts/studio.py preview scene.json review-v02.html
python scripts/studio.py psd scene.json character-v02.psd
```

</details>

<details>
<summary><strong>Prepare an image agent or manual art packet</strong></summary>

Save this example as `brief.json` and place the reference images next to it. Pick one command for your preferred workflow.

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

```bash
# Generic image agent with per-item instructions and return rules
python scripts/packet.py brief.json agent Face_01_r1_agent.zip

# Legacy Dot workflow, same delivery rules as agent
python scripts/packet.py brief.json dot Face_01_r1_dot.zip

# Manual mode puts a copyable visual prompt for each layer in prompts/.
python scripts/packet.py brief.json manual Face_01_r1_manual.zip
```

Fixed instructions are in Chinese. All ZIPs include `START_HERE.txt`, `refs/` and a `manifest.json` with SHA-256 hashes.

</details>

<details>
<summary><strong>Input requirements, file limits and verification</strong></summary>

- **Layers.** IDs start with a letter and contain up to 31 ASCII letters, digits or underscores. They must be unique even when case is ignored. Use transparent PNGs, preferably 8-bit RGBA. LA and indexed PNGs with transparency also work. The optional reference can be an RGB PNG at full canvas size.
- **Color.** The loader checks PNG bit depth, rejects 16-bit inputs and tests embedded ICC profiles with ImageCms. Prepare all artwork in sRGB.
- **Output.** The writer uses uncompressed PSD v1 with RGB 8-bit sRGB pixel layers and normal blending. The canvas limit is 30,000 px per side and 80 million pixels total. Split large projects before they approach 2 GB.
- **Readback.** The writer checks the header, section lengths, layer records, channel pixels and merged preview length. If the layer map fails to write, check for an existing PSD and retry with a fresh name. Confirm the result by importing, saving and reopening it in Cubism.

</details>

## Before importing into Cubism

The review page simulates `clip` masks. The PSD keeps each layer intact, so an iris may extend past the eye on import. Follow the layer map to assign the matching eye white as its clipping source. Deformers, keyforms, physics and face tracking belong to the rigging stage.

[MIT license](LICENSE) · [Skill instructions](SKILL.md) · [Report an issue](https://github.com/MonoAska/live2d-prep-cubism/issues)
