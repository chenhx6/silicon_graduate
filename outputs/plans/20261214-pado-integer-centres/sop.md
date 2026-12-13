<!-- auto-generated from report contract; do not edit -->
# 原两自旋全部拟合中心与两侧竞争态

Contract: pado-integer-centres-20261214 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence | - | 研究证据 | evidence |
| delivery | - | 中文研究报告 | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 原单点在什么响应与误差律下能报告窄幅比？ |
| metric_ids |  |
| evidence_ids | se-exact, se-independent, fit, image, se-original, se-slack, se-counts, se-asym, se-fallback, se-terminal, o09, scope, integer, halfspin, experiment, free, control, transfer, belt, projection, limits, witness, count, common-eff, local, independent, broad, shifted, ring-bound, eight, nine, two, all-cells, whole-domain, verified, independent-rings, arc, limited, any-law, power, point-estimate, audit-continuous, audit-coverage, point-bounds, many, ray-raw, ray-fit, monte, replay-ten, centre-rows, global-40, green-integral, independent-40, kernel-audit, dual-80 |
| presentation | 全域输运覆盖、全真均值格原宽度、原分选检验与原同点边界 |
| acceptance | se-marginal-coverage, nearly-gaussian-marginals, count-model, se-fallback, se-terminal-bound, o09-joint-law, full-ledger, science-audit, free-inverse, upper, held-out, ring-precision, finite-repeat, product-check, common-roots, shifted-root, contrast-frontier, target-envelope, area-check, five-ring-precision, ring-roots, ring-other, exact-path, gaussian-short, marginal-short, power-upper, point-upper, ten-minimax, triple-bound, maximum-count, point-projection, negative-five, projection-integer, partition-80, dual-all |
| depends_on |  |
| owner | Codex |
| inputs | se-exact, se-independent, fit, image, se-original, se-slack, se-counts, se-asym, se-fallback, se-terminal, o09, scope, integer, halfspin, experiment, free, control, transfer, belt, projection, limits, witness, count, common-eff, local, independent, broad, shifted, ring-bound, eight, nine, two, all-cells, whole-domain, verified, independent-rings, arc, limited, any-law, power, point-estimate, audit-continuous, audit-coverage, point-bounds, many, ray-raw, ray-fit, monte, replay-ten, centre-rows, global-40, green-integral, independent-40, kernel-audit, dual-80 |
| outputs | report-source, ledger, science, addition, product-text, section-paired, paper-source, section-rings, section-path, section-ten, section-centres |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 图文报告和源码能否独立复编译？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 原逐例台账、XeLaTeX、图件和真实页图 |
| acceptance | report-build-check, report-visual-check, report-pdf-check, paper-build-check, paper-visual-check, paper-pdf-check |
| depends_on | evidence |
| owner | Codex |
| inputs | acceptance, report-source, ledger, report-figure, addition, inverse, product-text, panel, section-paired, paired, paper-source, paper-plot, paper-belt-figure, paper-marginal-figure, paper-numbers, section-rings, rings, paper-rings, section-path, path-graph, paper-path, section-ten, ten-graph, paper-ten, section-centres, centres-graph, paper-centres |
| outputs | sop, report-pdf, report-log, report-visual, report-package, report-build, paper-package, paper-log, paper-pdf, paper-visual, paper-build |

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
    "full-ledger",
    "free-inverse",
    "upper",
    "held-out",
    "ring-precision",
    "finite-repeat",
    "product-check",
    "common-roots",
    "shifted-root",
    "contrast-frontier",
    "target-envelope",
    "area-check",
    "five-ring-precision",
    "ring-roots",
    "ring-other",
    "exact-path",
    "gaussian-short",
    "marginal-short",
    "power-upper",
    "point-upper",
    "ten-minimax",
    "triple-bound",
    "maximum-count",
    "point-projection",
    "negative-five",
    "projection-integer",
    "partition-80",
    "dual-all"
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
    "ledger",
    "free",
    "transfer",
    "control",
    "addition",
    "belt",
    "projection",
    "limits",
    "product-text",
    "witness",
    "count",
    "common-eff",
    "local",
    "independent",
    "broad",
    "shifted",
    "section-paired",
    "paper-source",
    "ring-bound",
    "eight",
    "nine",
    "two",
    "all-cells",
    "whole-domain",
    "verified",
    "independent-rings",
    "section-rings",
    "arc",
    "limited",
    "any-law",
    "power",
    "point-estimate",
    "audit-continuous",
    "audit-coverage",
    "section-path",
    "point-bounds",
    "many",
    "ray-raw",
    "ray-fit",
    "monte",
    "replay-ten",
    "section-ten",
    "centre-rows",
    "global-40",
    "green-integral",
    "independent-40",
    "kernel-audit",
    "dual-80",
    "section-centres"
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
    "report-log",
    "addition",
    "inverse",
    "product-text",
    "panel",
    "section-paired",
    "paired",
    "section-rings",
    "rings",
    "section-path",
    "path-graph",
    "section-ten",
    "ten-graph",
    "section-centres",
    "centres-graph"
  ],
  "type": "build-log"
}
```

### Check report-visual-check

```json
{
  "artifact": "report-visual",
  "id": "report-visual-check",
  "pages": 18,
  "scope": "visual",
  "targets": [
    "report-source",
    "report-pdf",
    "report-figure",
    "ledger",
    "report-package",
    "addition",
    "inverse",
    "product-text",
    "panel",
    "section-paired",
    "paired",
    "section-rings",
    "rings",
    "section-path",
    "path-graph",
    "section-ten",
    "ten-graph",
    "section-centres",
    "centres-graph"
  ],
  "type": "audit"
}
```

### Check report-pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf-check",
  "pages": 18,
  "type": "pdf"
}
```

### Check free-inverse

```json
{
  "alternative": "actual sorted pair exposures require the original data",
  "artifact": "addition",
  "audit_id": "science-audit",
  "id": "free-inverse",
  "kind": "model-result",
  "limitations": "candidate clean terminal gate, fixed polarization response",
  "needle": "1.28379",
  "sources": [
    {
      "artifact": "free",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "exact, confidence, published"
    },
    {
      "artifact": "control",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "fixed gain, every witness"
    },
    {
      "artifact": "transfer",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "all masks at the selected delta"
    }
  ],
  "type": "claim"
}
```

### Check upper

```json
{
  "alternative": "actual sorted pair exposures require the original data",
  "artifact": "addition",
  "audit_id": "science-audit",
  "id": "upper",
  "kind": "model-result",
  "limitations": "candidate clean terminal gate, fixed polarization response",
  "needle": "66.425",
  "sources": [
    {
      "artifact": "free",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "exact, confidence, published"
    },
    {
      "artifact": "control",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "fixed gain, every witness"
    },
    {
      "artifact": "transfer",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "all masks at the selected delta"
    }
  ],
  "type": "claim"
}
```

### Check held-out

```json
{
  "alternative": "actual sorted pair exposures require the original data",
  "artifact": "addition",
  "audit_id": "science-audit",
  "id": "held-out",
  "kind": "model-result",
  "limitations": "candidate clean terminal gate, fixed polarization response",
  "needle": "1.00381",
  "sources": [
    {
      "artifact": "free",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "exact, confidence, published"
    },
    {
      "artifact": "control",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "fixed gain, every witness"
    },
    {
      "artifact": "transfer",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "all masks at the selected delta"
    }
  ],
  "type": "claim"
}
```

### Check ring-precision

```json
{
  "alternative": "actual sorted pair exposures require the original data",
  "artifact": "product-text",
  "audit_id": "science-audit",
  "id": "ring-precision",
  "kind": "model-result",
  "limitations": "candidate clean terminal gate, fixed polarization response",
  "needle": "69.0866",
  "sources": [
    {
      "artifact": "belt",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "correlation, exact and local strict probabilities"
    },
    {
      "artifact": "projection",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "95 closed readout bins"
    },
    {
      "artifact": "limits",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "physical response and pure limits"
    }
  ],
  "type": "claim"
}
```

### Check finite-repeat

```json
{
  "alternative": "actual sorted pair exposures require the original data",
  "artifact": "product-text",
  "audit_id": "science-audit",
  "id": "finite-repeat",
  "kind": "model-result",
  "limitations": "candidate clean terminal gate, fixed polarization response",
  "needle": "66.7793",
  "sources": [
    {
      "artifact": "belt",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "correlation, exact and local strict probabilities"
    },
    {
      "artifact": "projection",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "95 closed readout bins"
    },
    {
      "artifact": "limits",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "physical response and pure limits"
    }
  ],
  "type": "claim"
}
```

### Check product-check

```json
{
  "alternative": "actual sorted pair exposures require the original data",
  "artifact": "product-text",
  "audit_id": "science-audit",
  "id": "product-check",
  "kind": "model-result",
  "limitations": "candidate clean terminal gate, fixed polarization response",
  "needle": "0.000973",
  "sources": [
    {
      "artifact": "belt",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "correlation, exact and local strict probabilities"
    },
    {
      "artifact": "projection",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "95 closed readout bins"
    },
    {
      "artifact": "limits",
      "lineage": "full-domain enclosure or reconstruction",
      "locator": "physical response and pure limits"
    }
  ],
  "type": "claim"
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
    "paper-log",
    "paper-plot",
    "paper-rings",
    "paper-path",
    "paper-ten",
    "paper-centres"
  ],
  "type": "build-log"
}
```

### Check paper-visual-check

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-check",
  "pages": 13,
  "scope": "visual",
  "targets": [
    "paper-source",
    "paper-pdf",
    "paper-numbers",
    "paper-package",
    "paper-belt-figure",
    "paper-marginal-figure",
    "paper-plot",
    "paper-rings",
    "paper-path",
    "paper-ten",
    "paper-centres"
  ],
  "type": "audit"
}
```

### Check paper-pdf-check

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pdf-check",
  "pages": 13,
  "type": "pdf"
}
```

### Check common-roots

```json
{
  "alternative": "published exposure and common gate are unresolved",
  "artifact": "section-paired",
  "audit_id": "science-audit",
  "id": "common-roots",
  "kind": "model-result",
  "limitations": "candidate efficiencies and clean terminal gate",
  "needle": "2.9175",
  "sources": [
    {
      "artifact": "witness",
      "lineage": "same source geometry, numerical and interval replays",
      "locator": "all-angle companion kernel or directed certificate, witness"
    },
    {
      "artifact": "count",
      "lineage": "same source geometry, numerical and interval replays",
      "locator": "all-angle companion kernel or directed certificate, count"
    },
    {
      "artifact": "independent",
      "lineage": "same source geometry, numerical and interval replays",
      "locator": "all-angle companion kernel or directed certificate, independent"
    }
  ],
  "type": "claim"
}
```

### Check shifted-root

```json
{
  "alternative": "published exposure and common gate are unresolved",
  "artifact": "section-paired",
  "audit_id": "science-audit",
  "id": "shifted-root",
  "kind": "model-result",
  "limitations": "candidate efficiencies and clean terminal gate",
  "needle": "31.825",
  "sources": [
    {
      "artifact": "shifted",
      "lineage": "same source geometry, numerical and interval replays",
      "locator": "all-angle companion kernel or directed certificate, shifted"
    },
    {
      "artifact": "local",
      "lineage": "same source geometry, numerical and interval replays",
      "locator": "all-angle companion kernel or directed certificate, local"
    }
  ],
  "type": "claim"
}
```

### Check contrast-frontier

```json
{
  "alternative": "published exposure and common gate are unresolved",
  "artifact": "section-paired",
  "audit_id": "science-audit",
  "id": "contrast-frontier",
  "kind": "model-result",
  "limitations": "candidate efficiencies and clean terminal gate",
  "needle": "16,384",
  "sources": [
    {
      "artifact": "common-eff",
      "lineage": "same source geometry, numerical and interval replays",
      "locator": "all-angle companion kernel or directed certificate, common-eff"
    }
  ],
  "type": "claim"
}
```

### Check target-envelope

```json
{
  "alternative": "published exposure and common gate are unresolved",
  "artifact": "section-paired",
  "audit_id": "science-audit",
  "id": "target-envelope",
  "kind": "model-result",
  "limitations": "candidate efficiencies and clean terminal gate",
  "needle": "-0.19",
  "sources": [
    {
      "artifact": "broad",
      "lineage": "same source geometry, numerical and interval replays",
      "locator": "all-angle companion kernel or directed certificate, broad"
    }
  ],
  "type": "claim"
}
```

### Check area-check

```json
{
  "alternative": "other compatible exposures",
  "artifact": "section-rings",
  "audit_id": "science-audit",
  "id": "area-check",
  "kind": "model-result",
  "limitations": "fixed model and design",
  "needle": "4.22362",
  "sources": [
    {
      "artifact": "ring-bound",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof ring-bound"
    }
  ],
  "type": "claim"
}
```

### Check five-ring-precision

```json
{
  "alternative": "other compatible exposures",
  "artifact": "section-rings",
  "audit_id": "science-audit",
  "id": "five-ring-precision",
  "kind": "model-result",
  "limitations": "fixed model and design",
  "needle": "69.25278",
  "sources": [
    {
      "artifact": "all-cells",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof all-cells"
    },
    {
      "artifact": "whole-domain",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof whole-domain"
    },
    {
      "artifact": "verified",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof verified"
    }
  ],
  "type": "claim"
}
```

### Check ring-roots

```json
{
  "alternative": "other compatible exposures",
  "artifact": "section-rings",
  "audit_id": "science-audit",
  "id": "ring-roots",
  "kind": "model-result",
  "limitations": "fixed model and design",
  "needle": "1.89700654",
  "sources": [
    {
      "artifact": "eight",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof eight"
    },
    {
      "artifact": "independent-rings",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof independent-rings"
    }
  ],
  "type": "claim"
}
```

### Check ring-other

```json
{
  "alternative": "other compatible exposures",
  "artifact": "section-rings",
  "audit_id": "science-audit",
  "id": "ring-other",
  "kind": "model-result",
  "limitations": "fixed model and design",
  "needle": "2.40000",
  "sources": [
    {
      "artifact": "two",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof two"
    },
    {
      "artifact": "nine",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof nine"
    }
  ],
  "type": "claim"
}
```

### Check exact-path

```json
{
  "alternative": "other compatible exposures",
  "artifact": "section-path",
  "audit_id": "science-audit",
  "id": "exact-path",
  "kind": "model-result",
  "limitations": "fixed model and design",
  "needle": "2.11906",
  "sources": [
    {
      "artifact": "arc",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof arc"
    },
    {
      "artifact": "point-estimate",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof point-estimate"
    },
    {
      "artifact": "audit-continuous",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof audit-continuous"
    }
  ],
  "type": "claim"
}
```

### Check gaussian-short

```json
{
  "alternative": "other compatible exposures",
  "artifact": "section-path",
  "audit_id": "science-audit",
  "id": "gaussian-short",
  "kind": "model-result",
  "limitations": "fixed model and design",
  "needle": "68.27698",
  "sources": [
    {
      "artifact": "limited",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof limited"
    },
    {
      "artifact": "audit-coverage",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof audit-coverage"
    }
  ],
  "type": "claim"
}
```

### Check marginal-short

```json
{
  "alternative": "other compatible exposures",
  "artifact": "section-path",
  "audit_id": "science-audit",
  "id": "marginal-short",
  "kind": "model-result",
  "limitations": "fixed model and design",
  "needle": "68.33461",
  "sources": [
    {
      "artifact": "any-law",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof any-law"
    }
  ],
  "type": "claim"
}
```

### Check power-upper

```json
{
  "alternative": "other compatible exposures",
  "artifact": "section-path",
  "audit_id": "science-audit",
  "id": "power-upper",
  "kind": "model-result",
  "limitations": "fixed model and design",
  "needle": "67.950",
  "sources": [
    {
      "artifact": "power",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof power"
    }
  ],
  "type": "claim"
}
```

### Check point-upper

```json
{
  "alternative": "other compatible exposures",
  "artifact": "section-path",
  "audit_id": "science-audit",
  "id": "point-upper",
  "kind": "model-result",
  "limitations": "fixed model and design",
  "needle": "68.178",
  "sources": [
    {
      "artifact": "point-estimate",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof point-estimate"
    }
  ],
  "type": "claim"
}
```

### Check ten-minimax

```json
{
  "alternative": "continuous nuisance domain and interval precision impose additional requirements",
  "artifact": "section-ten",
  "audit_id": "science-audit",
  "id": "ten-minimax",
  "kind": "model-result",
  "limitations": "finite candidate upper benchmark or continuous ellipse point estimator",
  "needle": "60.6554",
  "sources": [
    {
      "artifact": "point-bounds",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof point-bounds"
    },
    {
      "artifact": "replay-ten",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof replay-ten"
    }
  ],
  "type": "claim"
}
```

### Check triple-bound

```json
{
  "alternative": "continuous nuisance domain and interval precision impose additional requirements",
  "artifact": "section-ten",
  "audit_id": "science-audit",
  "id": "triple-bound",
  "kind": "model-result",
  "limitations": "finite candidate upper benchmark or continuous ellipse point estimator",
  "needle": "63.1983",
  "sources": [
    {
      "artifact": "point-bounds",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof point-bounds"
    },
    {
      "artifact": "replay-ten",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof replay-ten"
    }
  ],
  "type": "claim"
}
```

### Check maximum-count

```json
{
  "alternative": "continuous nuisance domain and interval precision impose additional requirements",
  "artifact": "section-ten",
  "audit_id": "science-audit",
  "id": "maximum-count",
  "kind": "model-result",
  "limitations": "finite candidate upper benchmark or continuous ellipse point estimator",
  "needle": "77 行",
  "sources": [
    {
      "artifact": "many",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof many"
    },
    {
      "artifact": "replay-ten",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof replay-ten"
    }
  ],
  "type": "claim"
}
```

### Check point-projection

```json
{
  "alternative": "continuous nuisance domain and interval precision impose additional requirements",
  "artifact": "section-ten",
  "audit_id": "science-audit",
  "id": "point-projection",
  "kind": "model-result",
  "limitations": "finite candidate upper benchmark or continuous ellipse point estimator",
  "needle": "22 档",
  "sources": [
    {
      "artifact": "ray-raw",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof ray-raw"
    },
    {
      "artifact": "ray-fit",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof ray-fit"
    },
    {
      "artifact": "monte",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof monte"
    },
    {
      "artifact": "replay-ten",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof replay-ten"
    }
  ],
  "type": "claim"
}
```

### Check negative-five

```json
{
  "alternative": "continuous nuisance domain and interval precision impose additional requirements",
  "artifact": "section-centres",
  "audit_id": "science-audit",
  "id": "negative-five",
  "kind": "model-result",
  "limitations": "fixed Gaussian errors, full physical fit or universal narrow reporting bound",
  "needle": "2.417",
  "sources": [
    {
      "artifact": "global-40",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof global-40"
    },
    {
      "artifact": "independent-40",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof independent-40"
    }
  ],
  "type": "claim"
}
```

### Check projection-integer

```json
{
  "alternative": "continuous nuisance domain and interval precision impose additional requirements",
  "artifact": "section-centres",
  "audit_id": "science-audit",
  "id": "projection-integer",
  "kind": "model-result",
  "limitations": "fixed Gaussian errors, full physical fit or universal narrow reporting bound",
  "needle": "39.255",
  "sources": [
    {
      "artifact": "green-integral",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof green-integral"
    },
    {
      "artifact": "independent-40",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof independent-40"
    }
  ],
  "type": "claim"
}
```

### Check partition-80

```json
{
  "alternative": "continuous nuisance domain and interval precision impose additional requirements",
  "artifact": "section-centres",
  "audit_id": "science-audit",
  "id": "partition-80",
  "kind": "model-result",
  "limitations": "fixed Gaussian errors, full physical fit or universal narrow reporting bound",
  "needle": "49 & 14 & 17",
  "sources": [
    {
      "artifact": "global-40",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof global-40"
    },
    {
      "artifact": "kernel-audit",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof kernel-audit"
    }
  ],
  "type": "claim"
}
```

### Check dual-all

```json
{
  "alternative": "continuous nuisance domain and interval precision impose additional requirements",
  "artifact": "section-centres",
  "audit_id": "science-audit",
  "id": "dual-all",
  "kind": "model-result",
  "limitations": "fixed Gaussian errors, full physical fit or universal narrow reporting bound",
  "needle": "两侧竞争态",
  "sources": [
    {
      "artifact": "dual-80",
      "lineage": "published spectra and conditional calculation",
      "locator": "fixed response, control replay and continuous proof dual-80"
    }
  ],
  "type": "claim"
}
```
