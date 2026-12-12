# Packaging & Hardening Summary — `comfyui-segment-anything-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-segment-anything-offline` |
| Version | `1.0.3` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/storyicon/comfyui_segment_anything` (`unknown`) |
| Python Files Modified | `2` / `32` |
| OOM Preflight Call Sites Guarded | `3` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `3` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `0` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `2` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |

## 本轮复核（2026-12-12）

- 移除已剥离的自动安装模块启动导入，并在本地模型缺失时提示缓存和文件。
- ZIP 候选版本为 `1.0.3`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。
