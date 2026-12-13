<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 原误差、配对响应和增益整带验收

Contract: pado-pair-exposure-20261213 / 1.1.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence | - | 研究证据 | evidence |
| delivery | - | 中文报告与稿件 | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 原单点在什么实验响应和误差条件下达到原定量宽度？ |
| metric_ids |  |
| evidence_ids | scope, integer, halfspin, experiment, o09, reference-band, gain-1165, gain-115, gain-delivery, gain-upper, se-original, mask-mismatch, pair-exposure, unit-gain-alias, projected-interval, projected-fits, pr-proof, pr-original, au-spectra, au-original |
| presentation | 拟合全域、重复精度及原分选核验 |
| acceptance | original-scope, se-extended-gain, se-mask-test, se-known-gain, se-bounded-exposure, pr-fixed-width, au-error-shape, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | scope, integer, halfspin, experiment, o09, reference-band, gain-1165, gain-115, gain-delivery, gain-upper, se-original, mask-mismatch, pair-exposure, unit-gain-alias, projected-interval, projected-fits, pr-proof, pr-original, au-spectra, au-original |
| outputs | report-source, paper-source, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 报告和稿件是否可读、可复算？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 中文 XeLaTeX 报告、稿件、源码和实际页图 |
| acceptance | report-build-check, report-visual-check, report-pdf-check, paper-build-check, paper-visual-check, paper-pdf-check |
| depends_on | evidence |
| owner | Codex |
| inputs | acceptance, report-source, paper-source, paper-numbers, report-figure, paper-figure, exposure-figure |
| outputs | sop, report-pdf, paper-pdf, report-log, paper-log, report-visual, paper-visual, paper-package, report-build, paper-build |

## Metric definitions

## Acceptance checks

### Check original-scope

```json
{
  "alternative": "态依赖误差需独立资格",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "original-scope",
  "kind": "model-result",
  "limitations": "冻结原响应和指定共同误差律",
  "needle": "0.3173",
  "sources": [
    {
      "artifact": "scope",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "冻结原实验和宽度的验收"
    },
    {
      "artifact": "integer",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "40 integer rows"
    },
    {
      "artifact": "halfspin",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "40 half-integer source rows"
    },
    {
      "artifact": "experiment",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "25 experimental or control rows"
    },
    {
      "artifact": "o09",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "original O09 equal-observation counterexample"
    }
  ],
  "type": "claim"
}
```

### Check se-extended-gain

```json
{
  "alternative": "未知真实逐对曝光可能改变宽度精度",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "se-extended-gain",
  "kind": "model-result",
  "limitations": "清洁跨环等配对响应，观测前抽签，相关绝对值至多 1/32",
  "needle": "68.87",
  "sources": [
    {
      "artifact": "reference-band",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "earlier deterministic table up to 1.14"
    },
    {
      "artifact": "gain-1165",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "exact global arcs, repeat arcs and all fits"
    },
    {
      "artifact": "gain-115",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "second positive band"
    },
    {
      "artifact": "gain-delivery",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "exact schedule and independent quadrature"
    },
    {
      "artifact": "gain-upper",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "method-independent upper bound"
    },
    {
      "artifact": "se-original",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "SI II and Table I"
    }
  ],
  "type": "claim"
}
```

### Check se-mask-test

```json
{
  "alternative": "分析门、逐类配对权或响应可变",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "se-mask-test",
  "kind": "model-result",
  "limitations": "两条线共用清洁末级门和标量增益",
  "needle": "0.306465",
  "sources": [
    {
      "artifact": "mask-mismatch",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "same-ring polygon corners"
    },
    {
      "artifact": "pair-exposure",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "nominal floors and pair-vertex contrast"
    },
    {
      "artifact": "se-original",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "reference 812.8 and 783.5"
    }
  ],
  "type": "claim"
}
```

### Check se-known-gain

```json
{
  "alternative": "若曝光已独立定标，针对实际权重复核",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "se-known-gain",
  "kind": "model-result",
  "limitations": "两态共享目标误差律且响应权重未识别",
  "needle": "2.08",
  "sources": [
    {
      "artifact": "unit-gain-alias",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "same unit scalar gain across models, distinct positive masks and same target and control"
    },
    {
      "artifact": "se-original",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "target and pure line original angle ratio"
    }
  ],
  "type": "claim"
}
```

### Check se-bounded-exposure

```json
{
  "alternative": "strict repeat rate under this different full response family is unverified",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "se-bounded-exposure",
  "kind": "model-result",
  "limitations": "at least 40 percent individual exposure and pure-control true-mean band at the declared shared clean gate",
  "needle": "最坏左、右宽分别为 0.23、0.20",
  "sources": [
    {
      "artifact": "projected-interval",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "full signed projection of the original target rectangle"
    },
    {
      "artifact": "projected-fits",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "all zero-residual solutions at the observed point"
    },
    {
      "artifact": "unit-gain-alias",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "known feasible anchor for zero residual in the qualified response family"
    }
  ],
  "type": "claim"
}
```

### Check pr-fixed-width

```json
{
  "alternative": "原分选仍待证明为同响应",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "pr-fixed-width",
  "kind": "model-result",
  "limitations": "特定清洁先发门和曝光，已知或未知每个共同高斯相关",
  "needle": "65.14204",
  "sources": [
    {
      "artifact": "pr-proof",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "fixed exact anchor, full resultant and conditional normal testing"
    },
    {
      "artifact": "pr-original",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "813.2 gate, 726.0 original control"
    }
  ],
  "type": "claim"
}
```

### Check au-error-shape

```json
{
  "alternative": "邻峰分解、本底和联合误差尚缺",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "au-error-shape",
  "kind": "model-result",
  "limitations": "显示图读和干净计数似然的物理边界",
  "needle": "1.386",
  "sources": [
    {
      "artifact": "au-spectra",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "display spectral contrast and rational count likelihood inequalities"
    },
    {
      "artifact": "au-original",
      "lineage": "frozen primary input or independent/directed replay",
      "locator": "Fig. 1(g–l) and noise discussion"
    }
  ],
  "type": "claim"
}
```

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "original-scope",
    "se-extended-gain",
    "se-mask-test",
    "se-known-gain",
    "se-bounded-exposure",
    "pr-fixed-width",
    "au-error-shape"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "scope",
    "integer",
    "halfspin",
    "experiment",
    "o09",
    "reference-band",
    "gain-1165",
    "gain-115",
    "gain-delivery",
    "gain-upper",
    "se-original",
    "mask-mismatch",
    "pair-exposure",
    "unit-gain-alias",
    "projected-interval",
    "projected-fits",
    "pr-proof",
    "pr-original",
    "au-spectra",
    "au-original",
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
    "exposure-figure",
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
  "pages": 6,
  "scope": "visual",
  "targets": [
    "report-source",
    "report-pdf",
    "report-figure",
    "exposure-figure"
  ],
  "type": "audit"
}
```

### Check report-pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf-check",
  "pages": 6,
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
    "paper-figure",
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
  "pages": 8,
  "scope": "visual",
  "targets": [
    "paper-source",
    "paper-pdf",
    "paper-figure",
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
  "pages": 8,
  "type": "pdf"
}
```
