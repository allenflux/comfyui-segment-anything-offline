# Segment Anything · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [GroundingDinoModelLoader (segment anything)](#node-1) | `GroundingDinoModelLoader (segment anything)` | 1 / 0 | `GROUNDING_DINO_MODEL` |
| [GroundingDinoSAMSegment (segment anything)](#node-2) | `GroundingDinoSAMSegment (segment anything)` | 5 / 0 | `IMAGE` · `MASK` |
| [InvertMask (segment anything)](#node-3) | `InvertMask (segment anything)` | 1 / 0 | `MASK` |
| [IsMaskEmpty](#node-4) | `IsMaskEmpty` | 1 / 0 | `NUMBER` |
| [SAMModelLoader (segment anything)](#node-5) | `SAMModelLoader (segment anything)` | 1 / 0 | `SAM_MODEL` |

<a name="node-1"></a>

### GroundingDinoModelLoader (segment anything)

Workflow ID `GroundingDinoModelLoader (segment anything)` · Menu `segment_anything`

![GroundingDinoModelLoader (segment anything) · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Output 1 | `GROUNDING_DINO_MODEL` | `GROUNDING_DINO_MODEL` | — |

<a name="node-2"></a>

### GroundingDinoSAMSegment (segment anything)

Workflow ID `GroundingDinoSAMSegment (segment anything)` · Menu `segment_anything`

![GroundingDinoSAMSegment (segment anything) · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `grounding_dino_model` | `GROUNDING_DINO_MODEL` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `prompt` | `STRING` | Text |
| Required | `sam_model` | `SAM_MODEL` | — |
| Required | `threshold` | `FLOAT` | 0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-3"></a>

### InvertMask (segment anything)

Workflow ID `InvertMask (segment anything)` · Menu `segment_anything`

![InvertMask (segment anything) · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-4"></a>

### IsMaskEmpty

Workflow ID `IsMaskEmpty` · Menu `segment_anything`

![IsMaskEmpty · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Output 1 | `boolean_number` | `NUMBER` | — |

<a name="node-5"></a>

### SAMModelLoader (segment anything)

Workflow ID `SAMModelLoader (segment anything)` · Menu `segment_anything`

![SAMModelLoader (segment anything) · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Output 1 | `SAM_MODEL` | `SAM_MODEL` | — |

[Node index](nodes.md)
