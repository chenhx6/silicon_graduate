<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 剖面似然比的校准与精度限制

Contract: pado-lr-20261216 / 1.0.0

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
| evidence_ids | question, main, ledger, extra, proof, limits, edge, shift, frozen, code, physical, cert, low, trial, radii |
| presentation | 条件误差分配、连续性与独立回放 |
| acceptance | report-gain, report-held, report-proof, report-upper, report-lower, report-direct, report-stress, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, main, ledger, extra, proof, limits, edge, shift, frozen, code, physical, cert, low, trial, radii |
| outputs | report-report, report-figure, report-lines, report-check, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 补充报告能否复核？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 方法补充报告 |
| acceptance | report-visual-check, report-build-check, report-pdf-check |
| depends_on | evidence |
| owner | Codex |
| inputs | acceptance, report-report, report-figure, report-lines, report-check |
| outputs | sop, report-pdf, report-package, report-log, report-visual, report-build |

## Metric definitions

## Acceptance checks

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "report-gain",
    "report-held",
    "report-proof",
    "report-upper",
    "report-lower",
    "report-direct",
    "report-stress"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "main",
    "ledger",
    "extra",
    "proof",
    "limits",
    "edge",
    "shift",
    "frozen",
    "code",
    "physical",
    "cert",
    "low",
    "trial",
    "radii",
    "report-report",
    "report-figure",
    "report-lines",
    "report-check"
  ],
  "type": "audit"
}
```

### Check report-gain

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-gain",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "52/464",
  "sources": [
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "why、met"
    },
    {
      "artifact": "radii",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "full、met"
    },
    {
      "artifact": "trial",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "加密"
    }
  ],
  "type": "claim"
}
```

### Check report-held

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-held",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "33 种",
  "sources": [
    {
      "artifact": "limits",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "unit 与 witness"
    }
  ],
  "type": "claim"
}
```

### Check report-proof

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-proof",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "103373",
  "sources": [
    {
      "artifact": "proof",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "certify"
    },
    {
      "artifact": "limits",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "unit 与 witness"
    }
  ],
  "type": "claim"
}
```

### Check report-upper

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-upper",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.317876",
  "sources": [
    {
      "artifact": "limits",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "unit 与 witness"
    }
  ],
  "type": "claim"
}
```

### Check report-lower

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-lower",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.71785",
  "sources": [
    {
      "artifact": "extra",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "high.lower"
    }
  ],
  "type": "claim"
}
```

### Check report-direct

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-direct",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "24 个",
  "sources": [
    {
      "artifact": "cert",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "原组与实测回放"
    }
  ],
  "type": "claim"
}
```

### Check report-stress

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-stress",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "80 个",
  "sources": [
    {
      "artifact": "shift",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "五档位移"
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
  "pages": 6,
  "scope": "visual",
  "targets": [
    "report-report",
    "report-figure",
    "report-lines",
    "report-check",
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
    "report-figure",
    "report-lines",
    "report-check",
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
  "pages": 6,
  "type": "pdf"
}
```
