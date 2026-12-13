<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 受限增益正例及纯线对照

Contract: pado-gain-and-controls-20261213 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence-section | - | 研究证据 | evidence |
| delivery-section | - | 中文报告与稿件 | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 同一原实验点能在什么响应条件下达到原宽度？ |
| metric_ids |  |
| evidence_ids | scope, injections, halfspin, experiment, gain-fitting, gain-coverage, gain-power, gain-wider, se-control, se-azimuth, se-display, pr-same-mask, o-n-moments, au-previous |
| presentation | 原输入、完整拟合包络及条件正反证 |
| acceptance | original-scope, gain-table, se-pure, pr-control, injection-moments, scientific-proof |
| depends_on |  |
| owner | Codex |
| inputs | scope, injections, halfspin, experiment, gain-fitting, gain-coverage, gain-power, gain-wider, se-control, se-azimuth, se-display, pr-same-mask, o-n-moments, au-previous |
| outputs | report-source, paper-source, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 报告、稿件与复算是否可独立核读？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 中文 PDF、LaTeX 与原分选定位 |
| acceptance | report-build-check, report-visual-check, report-pdf-check, paper-build-check, paper-visual-check, paper-pdf-check |
| depends_on | evidence |
| owner | Codex |
| inputs | report-source, paper-source, report-figure, paper-geometry, paper-power, paper-numbers, acceptance |
| outputs | report-build, report-visual, report-pdf, paper-build, paper-visual, paper-pdf, paper-package, sop |

## Metric definitions

## Acceptance checks

### Check original-scope

```json
{
  "alternative": "no pooled verdict across different working error laws",
  "artifact": "report-source",
  "audit_id": "scientific-proof",
  "id": "original-scope",
  "kind": "model-result",
  "limitations": "original errors and frozen geometries",
  "needle": "4 可达、36 排除",
  "sources": [
    {
      "artifact": "injections",
      "lineage": "original inputs and directed replay",
      "locator": "40 individual original cases"
    },
    {
      "artifact": "halfspin",
      "lineage": "original inputs and directed replay",
      "locator": "40 half-integer rows"
    },
    {
      "artifact": "experiment",
      "lineage": "original inputs and directed replay",
      "locator": "25 published rows and references"
    }
  ],
  "type": "claim"
}
```

### Check gain-table

```json
{
  "alternative": "published measured response has not been identified",
  "artifact": "report-source",
  "audit_id": "scientific-proof",
  "id": "gain-table",
  "kind": "model-result",
  "limitations": "fixed full companion polarization and cross-ring ADO with gain 0.98 to 1",
  "needle": "69.02785",
  "sources": [
    {
      "artifact": "gain-fitting",
      "lineage": "original inputs and directed replay",
      "locator": "140 closed envelope replays"
    },
    {
      "artifact": "gain-coverage",
      "lineage": "original inputs and directed replay",
      "locator": "126 amplitude arcs with certified rejection cap"
    },
    {
      "artifact": "gain-power",
      "lineage": "original inputs and directed replay",
      "locator": "separately directed Hermite and cell interpolation"
    }
  ],
  "type": "claim"
}
```

### Check se-pure

```json
{
  "alternative": "shared display alone does not identify analysis gate",
  "artifact": "report-source",
  "audit_id": "scientific-proof",
  "id": "se-pure",
  "kind": "model-result",
  "limitations": "clean same analyzed gate and equal pair weights conditional on original sorting",
  "needle": "1.254105",
  "sources": [
    {
      "artifact": "se-control",
      "lineage": "original inputs and directed replay",
      "locator": "spin-zero polarization and unscaled angular moment"
    },
    {
      "artifact": "se-azimuth",
      "lineage": "original inputs and directed replay",
      "locator": "regular-ring phase family interval upper"
    },
    {
      "artifact": "se-display",
      "lineage": "original inputs and directed replay",
      "locator": "two versions of 665.8 display vectors"
    }
  ],
  "type": "claim"
}
```

### Check pr-control

```json
{
  "alternative": "source records do not certify the high opposed-azimuth concentration",
  "artifact": "report-source",
  "audit_id": "scientific-proof",
  "id": "pr-control",
  "kind": "model-result",
  "limitations": "positive specific weights and 4 degree aperture with original errors",
  "needle": "0.36",
  "sources": [
    {
      "artifact": "pr-same-mask",
      "lineage": "original inputs and directed replay",
      "locator": "same-mask target center and reciprocal tails"
    }
  ],
  "type": "claim"
}
```

### Check injection-moments

```json
{
  "alternative": "a quantified actual Gaussian data law gives separate original results",
  "artifact": "report-source",
  "audit_id": "scientific-proof",
  "id": "injection-moments",
  "kind": "model-result",
  "limitations": "same archived fit metric, original error means and covariance only",
  "needle": "61.03020",
  "sources": [
    {
      "artifact": "o-n-moments",
      "lineage": "original inputs and directed replay",
      "locator": "all 16 large amplitudes and seven fixed-covariance laws"
    }
  ],
  "type": "claim"
}
```

### Check scientific-proof

```json
{
  "artifact": "science",
  "claim_ids": [
    "original-scope",
    "gain-table",
    "se-pure",
    "pr-control",
    "injection-moments"
  ],
  "id": "scientific-proof",
  "scope": "scientific",
  "targets": [
    "scope",
    "injections",
    "halfspin",
    "experiment",
    "gain-fitting",
    "gain-coverage",
    "gain-power",
    "gain-wider",
    "se-control",
    "se-azimuth",
    "se-display",
    "pr-same-mask",
    "o-n-moments",
    "au-previous",
    "report-source",
    "paper-source"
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
    "report-figure",
    "report-log"
  ],
  "type": "build-log"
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
    "report-figure"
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
    "paper-geometry",
    "paper-power",
    "paper-numbers",
    "paper-package",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-visual-check

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-check",
  "pages": 10,
  "scope": "visual",
  "targets": [
    "paper-source",
    "paper-pdf",
    "paper-geometry",
    "paper-power",
    "paper-numbers",
    "paper-package"
  ],
  "type": "audit"
}
```

### Check paper-pdf-check

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pdf-check",
  "pages": 10,
  "type": "pdf"
}
```
