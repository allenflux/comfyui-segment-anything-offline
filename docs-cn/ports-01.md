# comfyui\_segment\_anything · 接线图册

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

```mermaid
flowchart LR
    N["GroundingDinoModelLoader (segment anything)"]
    A["model_name · COMBO"] -->|必填| N
    N -->|输出| Z["GROUNDING_DINO_MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `GROUNDING_DINO_MODEL` | `GROUNDING_DINO_MODEL` | — |

<a name="node-2"></a>

### GroundingDinoSAMSegment (segment anything)

工作流标识 `GroundingDinoSAMSegment (segment anything)`　·　菜单 `segment_anything`

```mermaid
flowchart LR
    N["GroundingDinoSAMSegment (segment anything)"]
    A["grounding_dino_model · GROUNDING_DINO_MODEL<br/>image · IMAGE<br/>prompt · STRING<br/>sam_model · SAM_MODEL<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["InvertMask (segment anything)"]
    A["mask · MASK"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-4"></a>

### IsMaskEmpty

工作流标识 `IsMaskEmpty`　·　菜单 `segment_anything`

```mermaid
flowchart LR
    N["IsMaskEmpty"]
    A["mask · MASK"] -->|必填| N
    N -->|输出| Z["boolean_number · NUMBER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `boolean_number` | `NUMBER` | — |

<a name="node-5"></a>

### SAMModelLoader (segment anything)

工作流标识 `SAMModelLoader (segment anything)`　·　菜单 `segment_anything`

```mermaid
flowchart LR
    N["SAMModelLoader (segment anything)"]
    A["model_name · COMBO"] -->|必填| N
    N -->|输出| Z["SAM_MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `SAM_MODEL` | `SAM_MODEL` | — |

[返回节点索引](../README.md#catalog)
