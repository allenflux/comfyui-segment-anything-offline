# Segment Anything

[简体中文](README.md) · English

## About

Name an object in plain language. Grounding DINO locates it and SAM traces its outline for inpainting or background edits.

**Features**

- Text-guided detection and segmentation with Grounding DINO and SAM
- Adjustable detection sensitivity with `threshold`
- Mask inversion and empty-mask detection

<a name="catalog"></a>

[Browse all 5 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Select a subject by name and repaint the background</summary>

1. Load the image and detection models.
2. Enter an object name.
3. Locate and segment the subject.
4. Invert the mask to repaint the background.

Nodes · [GroundingDinoModelLoader (segment anything)](docs-en/ports-01.md#node-1) · [SAMModelLoader (segment anything)](docs-en/ports-01.md#node-5) · [GroundingDinoSAMSegment (segment anything)](docs-en/ports-01.md#node-2) · [InvertMask (segment anything)](docs-en/ports-01.md#node-3)

![Select a subject by name and repaint the background (Chinese diagram)](docs-cn/art/workflow.svg)

![GroundingDinoModelLoader (segment anything) wiring diagram](docs-cn/art/node-001.svg)

</details>

<details>
<summary>Invert a grayscale mask</summary>

Invert a uniform mask with value `0.25` and convert it to a preview image.

Example node · [InvertMask (segment anything)](docs-en/ports-01.md#node-3)

![Invert a grayscale mask](docs-cn/art/node-003.svg)

</details>

## ComfyUI workflow

[Invert a grayscale mask · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/091-mask-invert.json)

The preview should measure `96 × 64` pixels.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-segment-anything-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `GroundingDinoSAMSegment (segment anything)`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
