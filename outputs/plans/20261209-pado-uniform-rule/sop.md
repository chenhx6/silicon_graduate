<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 共用规则的整组精度与条件响应

Contract: pado-uniform-rule / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| sec-1 | - | 原组共同规则与逐项证据 | draft |
| sec-2 | - | 三核门响应与实际限制 | draft |
| sec-3 | - | 中文文稿与复算 | draft |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 原输入是否覆盖全冻结表？ |
| metric_ids | original |
| evidence_ids | definition, matrix, group, o06, n05, model-audit, se, manifest, summary |
| presentation | 逐例复算、研究报告及期刊稿 |
| acceptance | artifact.definition, artifact.matrix, count-original |
| depends_on |  |
| owner | Codex integrator |
| inputs | definition, matrix, group, o06, n05, model-audit, se, manifest, summary |
| outputs |  |

### Node draft

| Field | Value |
| --- | --- |
| reader_question | 拟合宽度、覆盖和仪器响应各由何种证据支持？ |
| metric_ids |  |
| evidence_ids | definition, matrix, group, o06, n05, model-audit, se, manifest, summary |
| presentation | 逐例复算、研究报告及期刊稿 |
| acceptance | o10-group-limit, n20-group-limit, o06-fit-precision, n05-fit-precision, generic-p20, se-marginals, science-check, report-references, paper-references |
| depends_on | evidence |
| owner | Codex integrator |
| inputs | definition, matrix, group, o06, n05, model-audit, se, manifest, summary |
| outputs | report, paper, new-figure, fit-figure, prior-figure, science, view |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | PDF 和原稿能否复算和审阅？ |
| metric_ids |  |
| evidence_ids | report, paper, new-figure, fit-figure, prior-figure |
| presentation | 逐例复算、研究报告及期刊稿 |
| acceptance | artifact.zip, report-pdf-check, report-compile, report-visual-check, paper-pdf-check, paper-compile, paper-visual-check |
| depends_on | draft |
| owner | Codex integrator |
| inputs | report, paper, new-figure, fit-figure, prior-figure |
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

### Check o10-group-limit

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "o10-group-limit",
  "kind": "model-result",
  "limitations": "名义原角组与误差、零相关正常模型；共同规则的最差精度。",
  "needle": "21.9247",
  "sources": [
    {
      "artifact": "group",
      "lineage": "冻结原响应的独立复算",
      "locator": "results/O_P10_independent_honest/upper"
    }
  ],
  "type": "claim"
}
```

### Check n20-group-limit

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "n20-group-limit",
  "kind": "model-result",
  "limitations": "名义原 26° 高误差，共同规则的最差精度。",
  "needle": "25.3401",
  "sources": [
    {
      "artifact": "group",
      "lineage": "冻结原响应的独立复算",
      "locator": "results/N_P20_independent_honest/upper"
    }
  ],
  "type": "claim"
}
```

### Check o06-fit-precision

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "o06-fit-precision",
  "kind": "model-result",
  "limitations": "独立高斯，预定 O06。",
  "needle": "70.0320",
  "sources": [
    {
      "artifact": "o06",
      "lineage": "冻结原响应的独立复算",
      "locator": "anchor_repeat_probability_interval/0"
    }
  ],
  "type": "claim"
}
```

### Check n05-fit-precision

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "n05-fit-precision",
  "kind": "model-result",
  "limitations": "独立高斯，预定 N05。",
  "needle": "72.4152",
  "sources": [
    {
      "artifact": "n05",
      "lineage": "冻结原响应的独立复算",
      "locator": "anchor_repeat_probability_interval/0"
    }
  ],
  "type": "claim"
}
```

### Check generic-p20

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "generic-p20",
  "kind": "model-result",
  "limitations": "冻结模型编译方法与允许任意正态边缘耦合。",
  "needle": "5.84902",
  "sources": [
    {
      "artifact": "model-audit",
      "lineage": "冻结原响应的独立复算",
      "locator": "groups/N_P20/anchor_trigger_min_probability"
    }
  ],
  "type": "claim"
}
```

### Check se-marginals

```json
{
  "alternative": "实验门、响应或协方差若不同，核验对应前向模型与风险。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se-marginals",
  "kind": "model-result",
  "limitations": "共同门无关、正曝光响应，限定刊表的指定控制。",
  "needle": "1.327155",
  "sources": [
    {
      "artifact": "se",
      "lineage": "冻结原响应的独立复算",
      "locator": "kr_marginal_transfer/2/kr_eta_upper"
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
    "o10-group-limit",
    "n20-group-limit",
    "o06-fit-precision",
    "n05-fit-precision",
    "generic-p20",
    "se-marginals"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "definition",
    "matrix",
    "group",
    "o06",
    "n05",
    "model-audit",
    "se",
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
      "label": "uniform-precision.pdf"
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
      "label": "uniform-precision.pdf"
    },
    {
      "artifact": "fit-figure",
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
  "pages": 8,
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
    "fit-figure",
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
  "pages": 8,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "new-figure",
    "fit-figure",
    "prior-figure"
  ],
  "type": "audit"
}
```
