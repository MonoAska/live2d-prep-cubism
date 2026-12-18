![Live2D Prep · Layered PSDs for Cubism](assets/banner.svg)

**English** · [简体中文](README_zh.md)　 [How to use](#how-to-use) · [Preview](#preview) · [CLI](#cli)

Plan character layers and request missing artwork with an AI assistant. Align transparent PNGs in your browser, mark up revisions, and export a **layered PSD and clipping map for Cubism**.

## How to use

**Copy this prompt to install the skill.** Open your project in Codex or another assistant that can write files and run commands. It will test the workflow with the built-in cat demo before you supply any artwork.

```text
Install this skill from GitHub.
github.com/MonoAska/live2d-prep-cubism

Use the project skills directory.
For Codex, install it under
.agents/skills/live2d-prep-cubism
Check any existing copy before reuse.
Preserve my local edits. Read SKILL.md.
Use Python 3.10+ in a virtual environment
with Pillow 10+ and PIL.ImageCms.
Run scripts/studio.py demo and psd.
Verify the HTML, 16-layer PSD and layer
map in a fresh folder. Link the results
and install path. Report any failure.
Do not upload art or dispatch jobs.
```

### Start your own character

Attach your illustration or turnaround and send this to Codex. A front view is enough to begin.

```text
Use $live2d-prep-cubism to review my art.
Preserve the design. Ask which movements
I want, then plan the first layer batch.
If we need new artwork, ask whether I'll
use Dot or handle it manually.
```

<details>
<summary><strong>Install manually or use another assistant</strong></summary>

Run this from your project root. If the destination already exists, check the existing installation first.

```bash
git clone https://github.com/MonoAska/live2d-prep-cubism.git .agents/skills/live2d-prep-cubism
```

For Claude Code, use `.claude/skills/live2d-prep-cubism` as the destination. For Antigravity, use the project skills directory or `~/.gemini/config/skills/live2d-prep-cubism` according to your setup. The repo includes [skill instructions](SKILL.md) and [Codex metadata](agents/openai.yaml).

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
2. **Request missing artwork.** Choose a batch for Dot (the Codex cloud assistant) or individual prompts for manual work. The script builds a local ZIP. You decide where to send it.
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
<summary><strong>Prepare a Dot or manual art packet</strong></summary>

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
# Dot gets per-item instructions, filenames and return rules.
python scripts/packet.py brief.json dot Face_01_r1_dot.zip

# Manual mode puts a copyable visual prompt for each layer in prompts/.
python scripts/packet.py brief.json manual Face_01_r1_manual.zip
```

Both ZIPs include `START_HERE.txt`, `refs/` and a `manifest.json` with SHA-256 hashes.

</details>

<details>
<summary><strong>Input requirements, file limits and verification</strong></summary>

- **Layers.** IDs start with a letter and contain up to 31 ASCII letters, digits or underscores. They must be unique even when case is ignored. Use transparent PNGs, preferably 8-bit RGBA. LA and indexed PNGs with transparency also work. The optional reference can be an RGB PNG at full canvas size.
- **Color.** The loader checks PNG bit depth, rejects 16-bit inputs and tests embedded ICC profiles with ImageCms. Prepare all artwork in sRGB.
- **Output.** The writer uses uncompressed PSD v1 with RGB 8-bit sRGB pixel layers and normal blending. The canvas limit is 30,000 px per side and 80 million pixels total. Split large projects before they approach 2 GB.
- **Readback.** The writer checks the header, section lengths, layer records, channel pixels and merged preview. It removes partial outputs on failure. Confirm the result by importing, saving and reopening it in Cubism.

</details>

## Before importing into Cubism

The review page simulates `clip` masks. The PSD keeps each layer intact, so an iris may extend past the eye on import. Follow the layer map to assign the matching eye white as its clipping source. Deformers, keyforms, physics and face tracking belong to the rigging stage.

[MIT license](LICENSE) · [Skill instructions](SKILL.md) · [Report an issue](https://github.com/MonoAska/live2d-prep-cubism/issues)
