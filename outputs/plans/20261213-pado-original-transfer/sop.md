<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 原分选转用与非高斯精度

Contract: pado-original-transfer-20261213 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence-section | - | 科学证据 | evidence |
| delivery-section | - | 报告与稿件 | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 同一原实验点能在什么响应条件下达到原宽度？ |
| metric_ids |  |
| evidence_ids | scope, injections, halfspin, experiment, se-whole, se-small, se-wide, se-cross, se-cross-dual, au-detector, au-display, au-independent, o09-counts, pr-candidates |
| presentation | 原输入、完整拟合包络及条件正反证 |
| acceptance | original-scope, se-conditional-rule, se-angle-normalization, au-quantitative, au-display-scale, o09-moments, pr-interval, scientific-proof |
| depends_on |  |
| owner | Codex |
| inputs | scope, injections, halfspin, experiment, se-whole, se-small, se-wide, se-cross, se-cross-dual, au-detector, au-display, au-independent, o09-counts, pr-candidates |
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

### Check se-conditional-rule

```json
{
  "alternative": "near-ring mask and actual gain unverified",
  "artifact": "report-source",
  "audit_id": "scientific-proof",
  "id": "se-conditional-rule",
  "kind": "model-result",
  "limitations": "cross-ring ADO and finite 3 degree candidate",
  "needle": "76.09843194",
  "sources": [
    {
      "artifact": "se-whole",
      "lineage": "original inputs and directed replay",
      "locator": "coverage and strict success certificate"
    }
  ],
  "type": "claim"
}
```

### Check se-angle-normalization

```json
{
  "alternative": "a physically different fixed cross-ring candidate can pass",
  "artifact": "report-source",
  "audit_id": "scientific-proof",
  "id": "se-angle-normalization",
  "kind": "model-result",
  "limitations": "original marginal errors with independent Gaussian noise and full fit retention",
  "needle": "61.09085",
  "sources": [
    {
      "artifact": "se-wide",
      "lineage": "original inputs and directed replay",
      "locator": "least directed strict upper among 9 truths"
    },
    {
      "artifact": "se-cross",
      "lineage": "original inputs and directed replay",
      "locator": "physical true-mean cell envelope"
    },
    {
      "artifact": "se-cross-dual",
      "lineage": "original inputs and directed replay",
      "locator": "cross-ring positive bound remains open"
    }
  ],
  "type": "claim"
}
```

### Check au-quantitative

```json
{
  "alternative": "source lacks installed relative slot weights and joint errors",
  "artifact": "report-source",
  "audit_id": "scientific-proof",
  "id": "au-quantitative",
  "kind": "model-result",
  "limitations": "declared finite aperture, residual and wing acceptance family only",
  "needle": "0.60826505",
  "sources": [
    {
      "artifact": "au-detector",
      "lineage": "original inputs and directed replay",
      "locator": "rival and contrast bounds"
    },
    {
      "artifact": "au-independent",
      "lineage": "original inputs and directed replay",
      "locator": "complex ray replay with unequal slots"
    }
  ],
  "type": "claim"
}
```

### Check au-display-scale

```json
{
  "alternative": "count-efficiency correction differs from residual response gain",
  "artifact": "report-source",
  "audit_id": "scientific-proof",
  "id": "au-display-scale",
  "kind": "model-result",
  "limitations": "source digitization of correlated angular plots",
  "needle": "0.02895",
  "sources": [
    {
      "artifact": "au-display",
      "lineage": "original inputs and directed replay",
      "locator": "panels h and i ordinate reconstruction"
    }
  ],
  "type": "claim"
}
```

### Check o09-moments

```json
{
  "alternative": "other fit conventions require separately certified geometry",
  "artifact": "report-source",
  "audit_id": "scientific-proof",
  "id": "o09-moments",
  "kind": "model-result",
  "limitations": "fixed fit metric, given boundary means and variances",
  "needle": "47.74109",
  "sources": [
    {
      "artifact": "o09-counts",
      "lineage": "original inputs and directed replay",
      "locator": "moment_certificate"
    }
  ],
  "type": "claim"
}
```

### Check pr-interval

```json
{
  "alternative": "paired response is not fully observed",
  "artifact": "report-source",
  "audit_id": "scientific-proof",
  "id": "pr-interval",
  "kind": "model-result",
  "limitations": "source-conditioned candidate",
  "needle": "-0.50392",
  "sources": [
    {
      "artifact": "pr-candidates",
      "lineage": "original inputs and directed replay",
      "locator": "first gate and final gate alternatives"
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
    "se-conditional-rule",
    "se-angle-normalization",
    "au-quantitative",
    "au-display-scale",
    "o09-moments",
    "pr-interval"
  ],
  "id": "scientific-proof",
  "scope": "scientific",
  "targets": [
    "scope",
    "injections",
    "halfspin",
    "experiment",
    "se-whole",
    "se-small",
    "se-wide",
    "se-cross",
    "se-cross-dual",
    "au-detector",
    "au-display",
    "au-independent",
    "o09-counts",
    "pr-candidates",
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
  "pages": 4,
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
  "pages": 4,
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
  "pages": 9,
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
  "pages": 9,
  "type": "pdf"
}
```
