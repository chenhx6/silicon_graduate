<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 精确根、原点精度及重复精度续研

Contract: pado-exact-repeat / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| part-1 | - | 原点与重复精度 | draft |
| part-2 | - | 全域精确根 | draft |
| part-3 | - | 覆盖与实际探测响应 | draft |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 原输入和逐例证据是否可回看？ |
| metric_ids | root-count |
| evidence_ids | definition, matrix, physics, interval, pr-image, power, experiment, figures-source, manifest, receipt-summary |
| presentation | 可复算的中文研究报告与期刊稿 |
| acceptance | artifact.definition, artifact.matrix, finite-roots-metric |
| depends_on |  |
| owner | Codex integrator |
| inputs | definition, matrix, physics, interval, pr-image, power, experiment, figures-source, manifest, receipt-summary |
| outputs |  |

### Node draft

| Field | Value |
| --- | --- |
| reader_question | 实测原点、重复精度和共同门响应是否逐一对应？ |
| metric_ids |  |
| evidence_ids | definition, matrix, physics, interval, pr-image, power, experiment, figures-source, manifest, receipt-summary |
| presentation | 可复算的中文研究报告与期刊稿 |
| acceptance | new-point, all-roots, pr-hard, protected-power, se-pairs, paper-claim, science-claims, report-references, paper-references |
| depends_on | evidence |
| owner | Codex integrator |
| inputs | definition, matrix, physics, interval, pr-image, power, experiment, figures-source, manifest, receipt-summary |
| outputs | report, paper, figure, view, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | PDF 和包能否重新编译与审阅？ |
| metric_ids |  |
| evidence_ids | report, paper, figure |
| presentation | 可复算的中文研究报告与期刊稿 |
| acceptance | report-pages, report-compile, report-visual-audit, paper-pages, paper-compile, paper-visual-audit, artifact.package |
| depends_on | draft |
| owner | Codex integrator |
| inputs | report, paper, figure |
| outputs | report-pdf, report-log, report-build, report-visual, paper-pdf, paper-log, paper-build, paper-visual, package |

## Metric definitions

### Metric root-count

| Field | Value |
| --- | --- |
| definition | 20 个原独立观测中心的有限精确参数根计数 |
| numerator | 有限精确参数对 |
| denominator | 20 个不同注入中心 |
| grain | 每个原点 |
| time_window | 2026-12-08 全域回放 |
| missing_rule | 无根计 0，未认证不能计为 0 |
| unit | 组 |

```json
{
  "artifact": "matrix",
  "pointer": "/summary/finite_parameter_pairs_at_twenty_centers"
}
```

## Acceptance checks

### Check new-point

```json
{
  "alternative": "原响应或联合误差若改变，需以各自条件重新校准。",
  "artifact": "report",
  "audit_id": "science-claims",
  "id": "new-point",
  "kind": "model-result",
  "limitations": "以原发表误差、名义探测响应及已知案例冻结规则为条件。",
  "needle": "-0.63038,-0.43039",
  "sources": [
    {
      "artifact": "interval",
      "lineage": "本次独立振幅或输运证据",
      "locator": "records/L22_747p3/localized"
    }
  ],
  "type": "claim"
}
```

### Check all-roots

```json
{
  "alternative": "原响应或联合误差若改变，需以各自条件重新校准。",
  "artifact": "report",
  "audit_id": "science-claims",
  "id": "all-roots",
  "kind": "model-result",
  "limitations": "仅原冻结中心和名义响应。",
  "needle": "25 组有限参数解",
  "sources": [
    {
      "artifact": "physics",
      "lineage": "本次独立振幅或输运证据",
      "locator": "center_cases"
    }
  ],
  "type": "claim"
}
```

### Check pr-hard

```json
{
  "alternative": "原响应或联合误差若改变，需以各自条件重新校准。",
  "artifact": "report",
  "audit_id": "science-claims",
  "id": "pr-hard",
  "kind": "model-result",
  "limitations": "允许任意正态边缘依赖，逐次保留精确根。",
  "needle": "32.421875",
  "sources": [
    {
      "artifact": "pr-image",
      "lineage": "本次独立振幅或输运证据",
      "locator": "certified_pairs"
    }
  ],
  "type": "claim"
}
```

### Check protected-power

```json
{
  "alternative": "原响应或联合误差若改变，需以各自条件重新校准。",
  "artifact": "report",
  "audit_id": "science-claims",
  "id": "protected-power",
  "kind": "model-result",
  "limitations": "名义原角组，两个固定正态边缘及原 P20。",
  "needle": "63.9305",
  "sources": [
    {
      "artifact": "power",
      "lineage": "本次独立振幅或输运证据",
      "locator": "cases/N06_P20/protected_randomized"
    }
  ],
  "type": "claim"
}
```

### Check se-pairs

```json
{
  "alternative": "原响应或联合误差若改变，需以各自条件重新校准。",
  "artifact": "report",
  "audit_id": "science-claims",
  "id": "se-pairs",
  "kind": "model-result",
  "limitations": "干净下游门，三台等方位间隔，等曝光且仅排除自身。",
  "needle": "1.17233",
  "sources": [
    {
      "artifact": "experiment",
      "lineage": "本次独立振幅或输运证据",
      "locator": "bounds_by_157_triad_max_azimuth_error_deg/0"
    }
  ],
  "type": "claim"
}
```

### Check paper-claim

```json
{
  "alternative": "联合独立有另外的独立统计上界。",
  "artifact": "paper",
  "audit_id": "science-claims",
  "id": "paper-claim",
  "kind": "model-result",
  "limitations": "原正态边缘与最坏依赖，名义拟合态。",
  "needle": "32.421875",
  "sources": [
    {
      "artifact": "pr-image",
      "lineage": "逐块独立验根",
      "locator": "certified_pairs"
    }
  ],
  "type": "claim"
}
```

### Check science-claims

```json
{
  "artifact": "science",
  "claim_ids": [
    "new-point",
    "all-roots",
    "pr-hard",
    "protected-power",
    "se-pairs",
    "paper-claim"
  ],
  "id": "science-claims",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "matrix",
    "physics",
    "interval",
    "pr-image",
    "power",
    "experiment",
    "figures-source"
  ],
  "type": "audit"
}
```

### Check finite-roots-metric

```json
{
  "artifact": "receipt-summary",
  "id": "finite-roots-metric",
  "metric_id": "root-count",
  "selector": {
    "prefix": "支计数为 ",
    "suffix": " 组"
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
      "artifact": "figure",
      "label": "next-summary.pdf"
    }
  ],
  "id": "report-references",
  "type": "references"
}
```

### Check report-pages

```json
{
  "artifact": "report-pdf",
  "id": "report-pages",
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
    "figure",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check report-visual-audit

```json
{
  "artifact": "report-visual",
  "id": "report-visual-audit",
  "pages": 3,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "figure"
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
      "artifact": "figure",
      "label": "next-summary.pdf"
    }
  ],
  "id": "paper-references",
  "type": "references"
}
```

### Check paper-pages

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pages",
  "pages": 5,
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
    "figure",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-visual-audit

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-audit",
  "pages": 5,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "figure"
  ],
  "type": "audit"
}
```
