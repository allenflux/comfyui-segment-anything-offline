# Segment Anything · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<a name="group-1"></a>

### segment_anything

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [GroundingDinoModelLoader (segment anything)](ports-01.md#node-1) | `GroundingDinoModelLoader (segment anything)` | 1 / 0 | `GROUNDING_DINO_MODEL` |
| [GroundingDinoSAMSegment (segment anything)](ports-01.md#node-2) | `GroundingDinoSAMSegment (segment anything)` | 5 / 0 | `IMAGE` · `MASK` |
| [InvertMask (segment anything)](ports-01.md#node-3) | `InvertMask (segment anything)` | 1 / 0 | `MASK` |
| [IsMaskEmpty](ports-01.md#node-4) | `IsMaskEmpty` | 1 / 0 | `NUMBER` |
| [SAMModelLoader (segment anything)](ports-01.md#node-5) | `SAMModelLoader (segment anything)` | 1 / 0 | `SAM_MODEL` |
