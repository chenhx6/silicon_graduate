<!-- auto-generated from report contract; do not edit -->
# 一个 P–ADO 实验点携带的有符号幅比信息

Contract: pado-reading-20261217 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence | - | 研究证据 | evidence |
| delivery | - | 图文交付 | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 一个点携带多少有符号幅比信息？ |
| metric_ids |  |
| evidence_ids | question, input, data, ledger, evidence, totals, ind, jets, neighbors, ratio, old, fresh, second, third, proof, cap, rule, kernel, estimator, sd, code, thirdlock, angle, gates, choices, controls, PDM, external, pack, risks, graph, pairs, margin, regression, guard, steps, replay, risk_code, check_code, full_code, numerical, audittext, obs, matrix, sectors, status, full, workbook, interactive, physical, direct, further, integral, newcases, lock, extraction, bundle |
| presentation | 单点结论、竞争解、均方误差与两端校准 |
| acceptance | report-pair, report-count, report-local, report-trial, report-test, report-new, report-physical, report-negative, report-loss, report-pure, report-gating, paper-pair, paper-count, paper-local, paper-trial, paper-test, paper-new, paper-physical, paper-negative, paper-loss, paper-pure, paper-gating, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, input, data, ledger, evidence, totals, ind, jets, neighbors, ratio, old, fresh, second, third, proof, cap, rule, kernel, estimator, sd, code, thirdlock, angle, gates, choices, controls, PDM, external, pack, risks, graph, pairs, margin, regression, guard, steps, replay, risk_code, check_code, full_code, numerical, audittext, obs, matrix, sectors, status, full, workbook, interactive, physical, direct, further, integral, newcases, lock, extraction, bundle |
| outputs | report-report, report-geometry, report-cost, report-belts, report-lines, report-matrix, report-measured, report-physical, report-distances, paper-paper, paper-geometry, paper-cost, paper-belts, paper-npr, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 报告与论文能否分别复核？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 报告和期刊作者稿 |
| acceptance | report-visual-check, report-build-check, report-pdf-check, paper-visual-check, paper-build-check, paper-pdf-check |
| depends_on | evidence |
| owner | Codex |
| inputs | acceptance, report-report, report-geometry, report-cost, report-belts, report-lines, report-matrix, report-measured, report-physical, report-distances, paper-paper, paper-geometry, paper-cost, paper-belts, paper-npr |
| outputs | sop, report-pdf, report-package, report-log, report-visual, report-build, paper-pdf, paper-package, paper-log, paper-visual, paper-build |

## Metric definitions

## Acceptance checks

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "report-pair",
    "report-count",
    "report-local",
    "report-trial",
    "report-test",
    "report-new",
    "report-physical",
    "report-negative",
    "report-loss",
    "report-pure",
    "report-gating",
    "paper-pair",
    "paper-count",
    "paper-local",
    "paper-trial",
    "paper-test",
    "paper-new",
    "paper-physical",
    "paper-negative",
    "paper-loss",
    "paper-pure",
    "paper-gating"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "input",
    "data",
    "ledger",
    "evidence",
    "totals",
    "ind",
    "jets",
    "neighbors",
    "ratio",
    "old",
    "fresh",
    "second",
    "third",
    "proof",
    "cap",
    "rule",
    "kernel",
    "estimator",
    "sd",
    "code",
    "thirdlock",
    "angle",
    "gates",
    "choices",
    "controls",
    "PDM",
    "external",
    "pack",
    "risks",
    "graph",
    "pairs",
    "margin",
    "regression",
    "guard",
    "steps",
    "replay",
    "risk_code",
    "check_code",
    "full_code",
    "numerical",
    "audittext",
    "obs",
    "matrix",
    "sectors",
    "status",
    "full",
    "workbook",
    "interactive",
    "physical",
    "direct",
    "further",
    "integral",
    "newcases",
    "lock",
    "extraction",
    "bundle",
    "report-report",
    "report-geometry",
    "report-cost",
    "report-belts",
    "report-lines",
    "report-matrix",
    "report-measured",
    "report-physical",
    "report-distances",
    "paper-paper",
    "paper-geometry",
    "paper-cost",
    "paper-belts",
    "paper-npr"
  ],
  "type": "audit"
}
```

### Check report-pair

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-pair",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "1.65698",
  "sources": [
    {
      "artifact": "evidence",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-125-10_10.0 和 H135"
    },
    {
      "artifact": "jets",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-26-10_-5.0 和 5-125-10_10.0"
    }
  ],
  "type": "claim"
}
```

### Check report-count

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-count",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "134",
  "sources": [
    {
      "artifact": "totals",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "injections"
    },
    {
      "artifact": "evidence",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-125-10_10.0 和 H135"
    }
  ],
  "type": "claim"
}
```

### Check report-local

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-local",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "1.9506",
  "sources": [
    {
      "artifact": "jets",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-26-10_-5.0 和 5-125-10_10.0"
    },
    {
      "artifact": "neighbors",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-26-10_-5.0"
    }
  ],
  "type": "claim"
}
```

### Check report-trial

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-trial",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "H135",
  "sources": [
    {
      "artifact": "evidence",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-125-10_10.0 和 H135"
    },
    {
      "artifact": "third",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "148 等"
    },
    {
      "artifact": "proof",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "mass 和 rectangles"
    }
  ],
  "type": "claim"
}
```

### Check report-test

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-test",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "104/464",
  "sources": [
    {
      "artifact": "totals",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "injections"
    },
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "完整候选和宽度"
    }
  ],
  "type": "claim"
}
```

### Check report-new

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-new",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "218",
  "sources": [
    {
      "artifact": "status",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "injections.form"
    },
    {
      "artifact": "full",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "centers 与 sign"
    }
  ],
  "type": "claim"
}
```

### Check report-physical

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-physical",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "6.729",
  "sources": [
    {
      "artifact": "sectors",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "B26_783p5"
    },
    {
      "artifact": "direct",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "B26_783p5"
    }
  ],
  "type": "claim"
}
```

### Check report-negative

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-negative",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.5980",
  "sources": [
    {
      "artifact": "further",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "1.5-125-10_-0.5"
    },
    {
      "artifact": "integral",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "probability 与 geometry"
    },
    {
      "artifact": "newcases",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "编号 209"
    }
  ],
  "type": "claim"
}
```

### Check report-loss

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-loss",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "1321",
  "sources": [
    {
      "artifact": "graph",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "all.checked 与 upper"
    },
    {
      "artifact": "risks",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "all.certificates"
    }
  ],
  "type": "claim"
}
```

### Check report-pure

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-pure",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "2.034",
  "sources": [
    {
      "artifact": "margin",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "pure"
    },
    {
      "artifact": "controls",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "B26_1193p3"
    }
  ],
  "type": "claim"
}
```

### Check report-gating

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-gating",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "18.31579",
  "sources": [
    {
      "artifact": "gates",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "single_companion_witnesses"
    },
    {
      "artifact": "obs",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "B26_338p5"
    }
  ],
  "type": "claim"
}
```

### Check paper-pair

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-pair",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "1.65698",
  "sources": [
    {
      "artifact": "evidence",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-125-10_10.0 和 H135"
    },
    {
      "artifact": "jets",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-26-10_-5.0 和 5-125-10_10.0"
    }
  ],
  "type": "claim"
}
```

### Check paper-count

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-count",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "134",
  "sources": [
    {
      "artifact": "totals",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "injections"
    },
    {
      "artifact": "evidence",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-125-10_10.0 和 H135"
    }
  ],
  "type": "claim"
}
```

### Check paper-local

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-local",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "1.9506",
  "sources": [
    {
      "artifact": "jets",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-26-10_-5.0 和 5-125-10_10.0"
    },
    {
      "artifact": "neighbors",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-26-10_-5.0"
    }
  ],
  "type": "claim"
}
```

### Check paper-trial

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-trial",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "H135",
  "sources": [
    {
      "artifact": "evidence",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-125-10_10.0 和 H135"
    },
    {
      "artifact": "third",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "148 等"
    },
    {
      "artifact": "proof",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "mass 和 rectangles"
    }
  ],
  "type": "claim"
}
```

### Check paper-test

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-test",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "104/464",
  "sources": [
    {
      "artifact": "totals",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "injections"
    },
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "完整候选和宽度"
    }
  ],
  "type": "claim"
}
```

### Check paper-new

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-new",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "218",
  "sources": [
    {
      "artifact": "status",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "injections.form"
    },
    {
      "artifact": "full",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "centers 与 sign"
    }
  ],
  "type": "claim"
}
```

### Check paper-physical

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-physical",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "6.729",
  "sources": [
    {
      "artifact": "sectors",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "B26_783p5"
    },
    {
      "artifact": "direct",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "B26_783p5"
    }
  ],
  "type": "claim"
}
```

### Check paper-negative

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-negative",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.5980",
  "sources": [
    {
      "artifact": "further",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "1.5-125-10_-0.5"
    },
    {
      "artifact": "integral",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "probability 与 geometry"
    },
    {
      "artifact": "newcases",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "编号 209"
    }
  ],
  "type": "claim"
}
```

### Check paper-loss

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-loss",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "1321",
  "sources": [
    {
      "artifact": "graph",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "all.checked 与 upper"
    },
    {
      "artifact": "risks",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "all.certificates"
    }
  ],
  "type": "claim"
}
```

### Check paper-pure

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-pure",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "2.034",
  "sources": [
    {
      "artifact": "margin",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "pure"
    },
    {
      "artifact": "controls",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "B26_1193p3"
    }
  ],
  "type": "claim"
}
```

### Check paper-gating

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-gating",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "18.31579",
  "sources": [
    {
      "artifact": "gates",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "single_companion_witnesses"
    },
    {
      "artifact": "obs",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "B26_338p5"
    }
  ],
  "type": "claim"
}
```

### Check report-visual-check

```json
{
  "artifact": "report-visual",
  "id": "report-visual-check",
  "pages": 10,
  "scope": "visual",
  "targets": [
    "report-report",
    "report-geometry",
    "report-cost",
    "report-belts",
    "report-lines",
    "report-matrix",
    "report-measured",
    "report-physical",
    "report-distances",
    "report-pdf",
    "report-package"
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
    "report-report",
    "report-geometry",
    "report-cost",
    "report-belts",
    "report-lines",
    "report-matrix",
    "report-measured",
    "report-physical",
    "report-distances",
    "report-pdf",
    "report-package",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check report-pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf-check",
  "pages": 10,
  "type": "pdf"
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
    "paper-paper",
    "paper-geometry",
    "paper-cost",
    "paper-belts",
    "paper-npr",
    "paper-pdf",
    "paper-package"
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
    "paper-paper",
    "paper-geometry",
    "paper-cost",
    "paper-belts",
    "paper-npr",
    "paper-pdf",
    "paper-package",
    "paper-log"
  ],
  "type": "build-log"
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
