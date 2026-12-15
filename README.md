# Segment Anything

简体中文 · [English](README.en.md)

## 简介

用文字指定目标，让 Grounding DINO 定位物体，再由 SAM 提取轮廓。

**主要功能**

- 用文字描述定位并分割画面中的目标
- 通过 `threshold` 调整目标检测灵敏度
- 反转蒙版或检查蒙版是否为空

<a name="catalog"></a>

[查看全部 5 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>按名称选中主体并重绘背景</summary>

输入目标名称，由检测模型定位物体，再沿轮廓生成遮罩。要替换背景时，先检查遮罩是否覆盖完整主体，再反转选区。

相关节点　[GroundingDinoModelLoader (segment anything)](docs-cn/ports-01.md#node-1) · [SAMModelLoader (segment anything)](docs-cn/ports-01.md#node-5) · [GroundingDinoSAMSegment (segment anything)](docs-cn/ports-01.md#node-2) · [InvertMask (segment anything)](docs-cn/ports-01.md#node-3)

![按名称选中主体并重绘背景](docs-cn/art/workflow.svg)

![GroundingDinoModelLoader (segment anything) 接线图](docs-cn/art/node-001.svg)

</details>

<details>
<summary>反转灰度遮罩</summary>

将像素值统一为 `0.25` 的遮罩反转，再转为图像预览。

示例节点　[InvertMask (segment anything)](docs-cn/ports-01.md#node-3)

![反转灰度遮罩](docs-cn/art/node-003.svg)

</details>

## ComfyUI 工作流

[反转灰度遮罩 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/091-mask-invert.json)

预览图尺寸应为 `96 × 64` 像素。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-segment-anything-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `GroundingDinoSAMSegment (segment anything)`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-segment-anything-offline

Offline-ready, memory-guarded repackaging of [comfyui_segment_anything](https://github.com/storyicon/comfyui_segment_anything) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`3` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `3` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
