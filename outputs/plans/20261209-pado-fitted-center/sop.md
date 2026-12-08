<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的拟合中心精度与三核响应

Contract: pado-fitted-center / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| sec-1 | - | 两档原误差与全套验收 | draft |
| sec-2 | - | 原实测精度与响应 | draft |
| sec-3 | - | 中文文稿与复算 | draft |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 原输入是否覆盖全冻结表？ |
| metric_ids | original |
| evidence_ids | definition, matrix, repeats, p10, p20, se671, se1455, pr, au, manifest, summary |
| presentation | 逐例复算、研究报告及期刊稿 |
| acceptance | artifact.definition, artifact.matrix, count-original |
| depends_on |  |
| owner | Codex integrator |
| inputs | definition, matrix, repeats, p10, p20, se671, se1455, pr, au, manifest, summary |
| outputs |  |

### Node draft

| Field | Value |
| --- | --- |
| reader_question | 拟合宽度、覆盖和仪器响应各由何种证据支持？ |
| metric_ids |  |
| evidence_ids | definition, matrix, repeats, p10, p20, se671, se1455, pr, au, manifest, summary |
| presentation | 逐例复算、研究报告及期刊稿 |
| acceptance | p10-precision, p20-precision, replay-compared, se-671-limit, se-1455-limit, pr-exposure, au-threshold, science-check, report-references, paper-references |
| depends_on | evidence |
| owner | Codex integrator |
| inputs | definition, matrix, repeats, p10, p20, se671, se1455, pr, au, manifest, summary |
| outputs | report, paper, new-figure, prior-figure, science, view |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | PDF 和原稿能否复算和审阅？ |
| metric_ids |  |
| evidence_ids | report, paper, new-figure, prior-figure |
| presentation | 逐例复算、研究报告及期刊稿 |
| acceptance | artifact.zip, report-pdf-check, report-compile, report-visual-check, paper-pdf-check, paper-compile, paper-visual-check |
| depends_on | draft |
| owner | Codex integrator |
| inputs | report, paper, new-figure, prior-figure |
| outputs | zip, report-pdf, report-log, report-vision, report-build, paper-pdf, paper-log, paper-vision, paper-build |

## Metric definitions

### Metric original

| Field | Value |
| --- | --- |
| definition | 覆盖两几何两误差档的原注入总数 |
| numerator | 原注入数 |
| denominator | 冻结表 |
| grain | 单注入条件 |
| time_window | 2026-12-09 本轮回放 |
| missing_rule | 逐项登记，保留冻结分母 |
| unit | 项 |

```json
{
  "artifact": "matrix",
  "pointer": "/original_scope/injected_truth"
}
```

## Acceptance checks

### Check p10-precision

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "p10-precision",
  "kind": "model-result",
  "limitations": "原 P10, 连续名义正态边缘任意依赖。",
  "needle": "80.5197",
  "sources": [
    {
      "artifact": "p10",
      "lineage": "冻结原响应的独立复算",
      "locator": "anchor_repeat_precision_probability_lower"
    }
  ],
  "type": "claim"
}
```

### Check p20-precision

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "p20-precision",
  "kind": "model-result",
  "limitations": "原 P20, 连续名义正态边缘任意依赖。",
  "needle": "71.3088",
  "sources": [
    {
      "artifact": "p20",
      "lineage": "冻结原响应的独立复算",
      "locator": "anchor_repeat_precision_probability_lower"
    }
  ],
  "type": "claim"
}
```

### Check replay-compared

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "replay-compared",
  "kind": "model-result",
  "limitations": "固定随机种子回放；拟合为数值诊断。",
  "needle": "3348",
  "sources": [
    {
      "artifact": "repeats",
      "lineage": "冻结原响应的独立复算",
      "locator": "injections/N06_P10/simulated/0.0/fit_centered"
    }
  ],
  "type": "claim"
}
```

### Check se-671-limit

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se-671-limit",
  "kind": "model-result",
  "limitations": "名义同门响应、允许任意正态边缘依赖、逐次精确保根。",
  "needle": "43.1607",
  "sources": [
    {
      "artifact": "se671",
      "lineage": "冻结原响应的独立复算",
      "locator": "strict_repeat_ceiling"
    }
  ],
  "type": "claim"
}
```

### Check se-1455-limit

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "se-1455-limit",
  "kind": "model-result",
  "limitations": "固定同号窗口、名义拟合态、允许任意边缘耦合。",
  "needle": "19.8392",
  "sources": [
    {
      "artifact": "se1455",
      "lineage": "冻结原响应的独立复算",
      "locator": "strict_repeat_ceiling"
    }
  ],
  "type": "claim"
}
```

### Check pr-exposure

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "pr-exposure",
  "kind": "model-result",
  "limitations": "刊图角分布与表中观测的门和效率归一可比。",
  "needle": "0.3851",
  "sources": [
    {
      "artifact": "pr",
      "lineage": "冻结原响应的独立复算",
      "locator": "Pr_green_ring_weight_check/L22_747p3"
    }
  ],
  "type": "claim"
}
```

### Check au-threshold

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "au-threshold",
  "kind": "model-result",
  "limitations": "固定 P 响应族和原误差，须核实验配对曝光。",
  "needle": "0.9130",
  "sources": [
    {
      "artifact": "au",
      "lineage": "冻结原响应的独立复算",
      "locator": "sign_and_projection"
    }
  ],
  "type": "claim"
}
```

### Check science-check

```json
{
  "artifact": "science",
  "claim_ids": [
    "p10-precision",
    "p20-precision",
    "replay-compared",
    "se-671-limit",
    "se-1455-limit",
    "pr-exposure",
    "au-threshold"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "definition",
    "matrix",
    "repeats",
    "p10",
    "p20",
    "se671",
    "se1455",
    "pr",
    "au",
    "report",
    "paper"
  ],
  "type": "audit"
}
```

### Check count-original

```json
{
  "artifact": "summary",
  "id": "count-original",
  "metric_id": "original",
  "selector": {
    "prefix": "冻结原注入共 ",
    "suffix": " 项"
  },
  "type": "metric"
}
```

### Check report-references

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "new-figure",
      "label": "fit-centered-precision.pdf"
    }
  ],
  "id": "report-references",
  "type": "references"
}
```

### Check report-pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf-check",
  "pages": 3,
  "type": "pdf"
}
```

### Check report-compile

```json
{
  "artifact": "report-log",
  "binding_artifact": "report-build",
  "id": "report-compile",
  "required_text": "Output written on",
  "targets": [
    "report",
    "report-pdf",
    "new-figure",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check report-visual-check

```json
{
  "artifact": "report-vision",
  "id": "report-visual-check",
  "pages": 3,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "new-figure"
  ],
  "type": "audit"
}
```

### Check paper-references

```json
{
  "artifact": "paper",
  "figures": [
    {
      "artifact": "new-figure",
      "label": "fit-centered-precision.pdf"
    },
    {
      "artifact": "prior-figure",
      "label": "prior-controls.pdf"
    }
  ],
  "id": "paper-references",
  "type": "references"
}
```

### Check paper-pdf-check

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pdf-check",
  "pages": 7,
  "type": "pdf"
}
```

### Check paper-compile

```json
{
  "artifact": "paper-log",
  "binding_artifact": "paper-build",
  "id": "paper-compile",
  "required_text": "Output written on",
  "targets": [
    "paper",
    "paper-pdf",
    "new-figure",
    "prior-figure",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-visual-check

```json
{
  "artifact": "paper-vision",
  "id": "paper-visual-check",
  "pages": 7,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "new-figure",
    "prior-figure"
  ],
  "type": "audit"
}
```
