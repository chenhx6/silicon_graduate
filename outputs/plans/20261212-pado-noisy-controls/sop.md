<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 有限校准误差补充报告与作者稿

Contract: pado-joint-exposure-noisy-controls-20261212 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence-section | - | 证据与逐行复算 | evidence |
| delivery-section | - | PDF 与 LaTeX | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 两量原误差下的可达区和排除区是什么？ |
| metric_ids |  |
| evidence_ids | scope, original40, half40, se56, se57, se58, se58-rounded, se58-corr, finite, dual, validation, dual-independent, au, au-folded, experiment, overview |
| presentation | 全域曝光响应、计数标定与半整数 |
| acceptance | fixed-windows, rounded, finite-calibration, window-qualification, reciprocal-au, suite, science-check |
| depends_on |  |
| owner | Codex |
| inputs | scope, original40, half40, se56, se57, se58, se58-rounded, se58-corr, finite, dual, validation, dual-independent, au, au-folded, experiment, overview |
| outputs | report-source, paper-source, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 补充报告和中文作者稿能否重现？ |
| metric_ids |  |
| evidence_ids | research-figure, paper-figure |
| presentation | PDF、LaTeX 和页图 |
| acceptance | report-pdf-check, report-visual-check, report-build-check, paper-pdf-check, paper-visual-check, paper-build-check |
| depends_on | evidence |
| owner | Codex |
| inputs | report-source, paper-source, research-figure, paper-figure |
| outputs | report-pdf, paper-pdf, report-log, paper-log, report-build, paper-build, report-visual, paper-visual, paper-style |

## Metric definitions

## Acceptance checks

### Check fixed-windows

```json
{
  "alternative": "随机校准须另计",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "fixed-windows",
  "kind": "model-result",
  "limitations": "原两误差、固定四条真窗、共同候选曝光族",
  "needle": "69.80000",
  "sources": [
    {
      "artifact": "se56",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "coverage_lower"
    },
    {
      "artifact": "se57",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "coverage_lower"
    },
    {
      "artifact": "se58",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "continuous and full-domain certificate"
    },
    {
      "artifact": "se58-corr",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "density ratio bound"
    }
  ],
  "type": "claim"
}
```

### Check rounded

```json
{
  "alternative": "连续两数用不同表",
  "artifact": "paper-source",
  "audit_id": "science-check",
  "id": "rounded",
  "kind": "model-result",
  "limitations": "原读数按两位小数舍入，保联合全局中心",
  "needle": "68.78389",
  "sources": [
    {
      "artifact": "se58-rounded",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "全舍入格、共同原点严格重复"
    }
  ],
  "type": "claim"
}
```

### Check finite-calibration

```json
{
  "alternative": "固定已验证真窗是不同条件",
  "artifact": "paper-source",
  "audit_id": "science-check",
  "id": "finite-calibration",
  "kind": "model-result",
  "limitations": "允许额外读取四条纯控制，独立十维共同误差",
  "needle": "45.12241",
  "sources": [
    {
      "artifact": "finite",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "exact common target mean, original four pure response errors"
    },
    {
      "artifact": "dual",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "directed finite numerical proof"
    },
    {
      "artifact": "dual-independent",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "conditional one-dimensional double-precision cross-check"
    }
  ],
  "type": "claim"
}
```

### Check window-qualification

```json
{
  "alternative": "统计过程若不同须另证",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "window-qualification",
  "kind": "model-result",
  "limitations": "单次独立验证、固定判据和原控线标准误",
  "needle": "31.56592",
  "sources": [
    {
      "artifact": "validation",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "reference_probability_upper_to_qualify_using_original_summary_errors"
    }
  ],
  "type": "claim"
}
```

### Check reciprocal-au

```json
{
  "alternative": "逐线真实配对计数仍缺",
  "artifact": "paper-source",
  "audit_id": "science-check",
  "id": "reciprocal-au",
  "kind": "model-result",
  "limitations": "候选正曝光及配对保留率对称，原两误差",
  "needle": "40.01767",
  "sources": [
    {
      "artifact": "au",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "strict_repeat_bound and opposite_sign_compatible_examples"
    },
    {
      "artifact": "au-folded",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "candidate_results and support"
    }
  ],
  "type": "claim"
}
```

### Check suite

```json
{
  "alternative": "条件定量不可替代完整验收",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "suite",
  "kind": "model-result",
  "limitations": "原 5→4 格、补充半整数和三核实际证据分别约束",
  "needle": "4 档可达、36 档排除",
  "sources": [
    {
      "artifact": "original40",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "all frozen original 40 rows"
    },
    {
      "artifact": "half40",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "supplementary half-integer grid"
    },
    {
      "artifact": "experiment",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "25 real line identity audit"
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
    "fixed-windows",
    "rounded",
    "finite-calibration",
    "window-qualification",
    "reciprocal-au",
    "suite"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "scope",
    "original40",
    "half40",
    "se56",
    "se57",
    "se58",
    "se58-rounded",
    "se58-corr",
    "finite",
    "dual",
    "validation",
    "dual-independent",
    "au",
    "au-folded",
    "experiment",
    "report-source",
    "paper-source",
    "overview"
  ],
  "type": "audit"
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

### Check report-visual-check

```json
{
  "artifact": "report-visual",
  "id": "report-visual-check",
  "pages": 3,
  "scope": "visual",
  "targets": [
    "report-source",
    "report-pdf",
    "research-figure"
  ],
  "type": "audit"
}
```

### Check report-build-check

```json
{
  "artifact": "report-log",
  "binding_artifact": "report-build",
  "id": "report-build-check",
  "required_text": "Output written on",
  "targets": [
    "report-source",
    "report-pdf",
    "research-figure",
    "report-log"
  ],
  "type": "build-log"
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

### Check paper-visual-check

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-check",
  "pages": 7,
  "scope": "visual",
  "targets": [
    "paper-source",
    "paper-pdf",
    "paper-figure"
  ],
  "type": "audit"
}
```

### Check paper-build-check

```json
{
  "artifact": "paper-log",
  "binding_artifact": "paper-build",
  "id": "paper-build-check",
  "required_text": "Output written on",
  "targets": [
    "paper-source",
    "paper-pdf",
    "paper-figure",
    "paper-log"
  ],
  "type": "build-log"
}
```
