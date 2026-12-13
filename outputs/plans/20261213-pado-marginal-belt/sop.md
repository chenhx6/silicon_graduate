<!-- auto-generated from report contract; do not edit -->
# 两条高斯边缘下的单点 P–ADO 定量检验

Contract: pado-marginal-belt-20261213 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence | - | 研究证据 | evidence |
| delivery | - | 中文研究报告和作者稿 | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 原单点在什么响应与误差律下能报告窄幅比？ |
| metric_ids |  |
| evidence_ids | se-exact, se-independent, fit, image, se-original, se-slack, se-counts, se-asym, se-fallback, se-terminal, o09, scope, integer, halfspin, experiment |
| presentation | 全域输运覆盖、全真均值格原宽度、原分选检验与原同点边界 |
| acceptance | se-marginal-coverage, nearly-gaussian-marginals, count-model, se-fallback, se-terminal-bound, o09-joint-law, full-ledger, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | se-exact, se-independent, fit, image, se-original, se-slack, se-counts, se-asym, se-fallback, se-terminal, o09, scope, integer, halfspin, experiment |
| outputs | report-source, paper-source, ledger, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 中文报告和作者稿能否直接阅读和重编译？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 原逐例台账、XeLaTeX、图件和真实页图 |
| acceptance | report-build-check, report-visual-check, report-pdf-check, paper-build-check, paper-visual-check, paper-pdf-check |
| depends_on | evidence |
| owner | Codex |
| inputs | acceptance, report-source, paper-source, ledger, paper-numbers, report-figure, paper-belt-figure, paper-marginal-figure |
| outputs | sop, report-pdf, paper-pdf, report-log, paper-log, report-visual, paper-visual, paper-package, report-package, report-build, paper-build |

## Metric definitions

## Acceptance checks

### Check se-marginal-coverage

```json
{
  "alternative": "actual sorted experimental response has not been identified",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "se-marginal-coverage",
  "kind": "model-result",
  "limitations": "clean 665.8-keV gate and declared candidate cross-ring exposure family",
  "needle": "72.3553",
  "sources": [
    {
      "artifact": "se-exact",
      "lineage": "frozen original or reproduced calculation",
      "locator": "38 continuous arcs, deterministic 98 cells and Fréchet strict bound"
    },
    {
      "artifact": "se-independent",
      "lineage": "frozen original or reproduced calculation",
      "locator": "independent vertex and coverage replay"
    },
    {
      "artifact": "fit",
      "lineage": "frozen original or reproduced calculation",
      "locator": "full global fit in every printed cell"
    },
    {
      "artifact": "image",
      "lineage": "frozen original or reproduced calculation",
      "locator": "continuous physical-image coverage"
    },
    {
      "artifact": "se-original",
      "lineage": "frozen original or reproduced calculation",
      "locator": "Table I, the two original measurements and lines"
    }
  ],
  "type": "claim"
}
```

### Check nearly-gaussian-marginals

```json
{
  "alternative": "published standard errors alone do not bound the CDF distance",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "nearly-gaussian-marginals",
  "kind": "model-result",
  "limitations": "uniform deviation for each original Gaussian marginal CDF and declared response",
  "needle": "71.5553",
  "sources": [
    {
      "artifact": "se-slack",
      "lineage": "frozen original or reproduced calculation",
      "locator": "outward potentials over the CDF ball of radius 0.002"
    }
  ],
  "type": "claim"
}
```

### Check count-model

```json
{
  "alternative": "background and net-peak distribution remain unverified",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "count-model",
  "kind": "model-result",
  "limitations": "illustrative clean count marginals matched to original mean and standard deviation",
  "needle": "69.5553",
  "sources": [
    {
      "artifact": "se-counts",
      "lineage": "frozen original or reproduced calculation",
      "locator": "original polarization sensitivity and directed count CDF bounds"
    },
    {
      "artifact": "se-asym",
      "lineage": "frozen original or reproduced calculation",
      "locator": "asymmetric CDF tolerance through all physical arcs"
    }
  ],
  "type": "claim"
}
```

### Check se-fallback

```json
{
  "alternative": "the wider CDF class uses the original fallback",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "se-fallback",
  "kind": "model-result",
  "limitations": "exact Gaussian marginal tails and declared response",
  "needle": "68.2701795",
  "sources": [
    {
      "artifact": "se-fallback",
      "lineage": "frozen original or reproduced calculation",
      "locator": "original coverage margin and example outside the table"
    }
  ],
  "type": "claim"
}
```

### Check se-terminal-bound

```json
{
  "alternative": "actual stopping-time tail and original sort are missing",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "se-terminal-bound",
  "kind": "model-result",
  "limitations": "per-pair stop-time limit, qualified angle kernel and full stationary peak acceptance",
  "needle": "1.574",
  "sources": [
    {
      "artifact": "se-terminal",
      "lineage": "frozen original or reproduced calculation",
      "locator": "main p. 5, supplement pp. 5 and 16, two-window upper"
    }
  ],
  "type": "claim"
}
```

### Check o09-joint-law

```json
{
  "alternative": "state-dependent visible likelihood requires an independent measurement model",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "o09-joint-law",
  "kind": "model-result",
  "limitations": "frozen response and equally distributed visible pair",
  "needle": "31.73",
  "sources": [
    {
      "artifact": "o09",
      "lineage": "frozen original or reproduced calculation",
      "locator": "original visible common law, exact-root and moment certificates"
    },
    {
      "artifact": "scope",
      "lineage": "frozen original or reproduced calculation",
      "locator": "original observations, geometry and global fit criterion"
    },
    {
      "artifact": "integer",
      "lineage": "frozen original or reproduced calculation",
      "locator": "40 case reconciliation"
    }
  ],
  "type": "claim"
}
```

### Check full-ledger

```json
{
  "alternative": "no claim of a validated real response for all lines",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "full-ledger",
  "kind": "model-result",
  "limitations": "declared baseline work models and candidate responses",
  "needle": "27 档排除",
  "sources": [
    {
      "artifact": "integer",
      "lineage": "frozen original or reproduced calculation",
      "locator": "40 original rows"
    },
    {
      "artifact": "halfspin",
      "lineage": "frozen original or reproduced calculation",
      "locator": "40 half-integer supplementary rows"
    },
    {
      "artifact": "experiment",
      "lineage": "frozen original or reproduced calculation",
      "locator": "25 experimental and pure controls"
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
    "se-marginal-coverage",
    "nearly-gaussian-marginals",
    "count-model",
    "se-fallback",
    "se-terminal-bound",
    "o09-joint-law",
    "full-ledger"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "se-exact",
    "se-independent",
    "fit",
    "image",
    "se-original",
    "se-slack",
    "se-counts",
    "se-asym",
    "se-fallback",
    "se-terminal",
    "o09",
    "scope",
    "integer",
    "halfspin",
    "experiment",
    "report-source",
    "paper-source",
    "ledger"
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
    "ledger",
    "report-package",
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
  "pages": 5,
  "scope": "visual",
  "targets": [
    "report-source",
    "report-pdf",
    "report-figure",
    "ledger",
    "report-package"
  ],
  "type": "audit"
}
```

### Check report-pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf-check",
  "pages": 5,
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
    "paper-numbers",
    "paper-package",
    "paper-belt-figure",
    "paper-marginal-figure",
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
    "paper-numbers",
    "paper-package",
    "paper-belt-figure",
    "paper-marginal-figure"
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
