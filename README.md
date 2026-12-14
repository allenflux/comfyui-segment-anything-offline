<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="Segment Anything · 用文字定位图中物体并提取轮廓"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/091-mask-invert.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

用文字指定目标，让 Grounding DINO 定位物体，再由 SAM 提取轮廓。局部重绘前可先检查遮罩是否为空，或反转遮罩来编辑背景。

## 使用示例

![载入图像和检测模型 → 输入目标名称 → 定位并分割主体 → 反转遮罩重绘背景](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.0.6**　·　**5** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-segment-anything-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **GroundingDinoModelLoader (segment anything)**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [GroundingDinoModelLoader (segment anything)](docs-cn/ports-01.md#node-1) | `GroundingDinoModelLoader (segment anything)` | 1 / 0 | `GROUNDING_DINO_MODEL` |
| [GroundingDinoSAMSegment (segment anything)](docs-cn/ports-01.md#node-2) | `GroundingDinoSAMSegment (segment anything)` | 5 / 0 | `IMAGE` · `MASK` |
| [InvertMask (segment anything)](docs-cn/ports-01.md#node-3) | `InvertMask (segment anything)` | 1 / 0 | `MASK` |
| [IsMaskEmpty](docs-cn/ports-01.md#node-4) | `IsMaskEmpty` | 1 / 0 | `NUMBER` |
| [SAMModelLoader (segment anything)](docs-cn/ports-01.md#node-5) | `SAMModelLoader (segment anything)` | 1 / 0 | `SAM_MODEL` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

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
