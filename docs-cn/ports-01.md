# Segment Anything · 接线图册

[返回节点索引](../README.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [GroundingDinoModelLoader (segment anything)](#node-1) | `GroundingDinoModelLoader (segment anything)` | 1 / 0 | `GROUNDING_DINO_MODEL` |
| [GroundingDinoSAMSegment (segment anything)](#node-2) | `GroundingDinoSAMSegment (segment anything)` | 5 / 0 | `IMAGE` · `MASK` |
| [InvertMask (segment anything)](#node-3) | `InvertMask (segment anything)` | 1 / 0 | `MASK` |
| [IsMaskEmpty](#node-4) | `IsMaskEmpty` | 1 / 0 | `NUMBER` |
| [SAMModelLoader (segment anything)](#node-5) | `SAMModelLoader (segment anything)` | 1 / 0 | `SAM_MODEL` |

<a name="node-1"></a>

### GroundingDinoModelLoader (segment anything)

工作流标识 `GroundingDinoModelLoader (segment anything)`　·　菜单 `segment_anything`

![GroundingDinoModelLoader (segment anything) · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `GROUNDING_DINO_MODEL` | `GROUNDING_DINO_MODEL` | — |

<a name="node-2"></a>

### GroundingDinoSAMSegment (segment anything)

工作流标识 `GroundingDinoSAMSegment (segment anything)`　·　菜单 `segment_anything`

![GroundingDinoSAMSegment (segment anything) · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `grounding_dino_model` | `GROUNDING_DINO_MODEL` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `sam_model` | `SAM_MODEL` | — |
| 必填 | `threshold` | `FLOAT` | 0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-3"></a>

### InvertMask (segment anything)

工作流标识 `InvertMask (segment anything)`　·　菜单 `segment_anything`

![InvertMask (segment anything) · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-4"></a>

### IsMaskEmpty

工作流标识 `IsMaskEmpty`　·　菜单 `segment_anything`

![IsMaskEmpty · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `boolean_number` | `NUMBER` | — |

<a name="node-5"></a>

### SAMModelLoader (segment anything)

工作流标识 `SAMModelLoader (segment anything)`　·　菜单 `segment_anything`

![SAMModelLoader (segment anything) · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `SAM_MODEL` | `SAM_MODEL` | — |

[返回节点索引](../README.md#catalog)
