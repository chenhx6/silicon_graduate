<!-- auto-generated from report contract; do not edit -->
# 单点反演的取向依赖与相似检验

Contract: pado-similar-20261215 / 1.0.0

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
| evidence_ids | question, main, ledger, extra, proof, geometry, limits, edge, shift, frozen, code, physical, cert, low |
| presentation | 延拓证明、独立新点和分支回代 |
| acceptance | report-continuation, report-held, report-calibration, report-witness, report-precision, report-line, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, main, ledger, extra, proof, geometry, limits, edge, shift, frozen, code, physical, cert, low |
| outputs | report-report, report-figure, report-details, report-shift, science |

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
| inputs | acceptance, report-report, report-figure, report-details, report-shift |
| outputs | sop, report-pdf, report-package, report-log, report-visual, report-build |

## Metric definitions

## Acceptance checks

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "report-continuation",
    "report-held",
    "report-calibration",
    "report-witness",
    "report-precision",
    "report-line"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "main",
    "ledger",
    "extra",
    "proof",
    "geometry",
    "limits",
    "edge",
    "shift",
    "frozen",
    "code",
    "physical",
    "cert",
    "low",
    "report-report",
    "report-figure",
    "report-details",
    "report-shift"
  ],
  "type": "audit"
}
```

### Check report-continuation

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-continuation",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "194",
  "sources": [
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "roots、opposite"
    },
    {
      "artifact": "proof",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "有证书的交点"
    },
    {
      "artifact": "cert",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "check"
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
  "needle": "7/48",
  "sources": [
    {
      "artifact": "extra",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "i=1、23"
    },
    {
      "artifact": "frozen",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "samples"
    },
    {
      "artifact": "shift",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "ok、rev"
    }
  ],
  "type": "claim"
}
```

### Check report-calibration

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-calibration",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.68275",
  "sources": [
    {
      "artifact": "code",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "G、A、B 与 classify"
    }
  ],
  "type": "claim"
}
```

### Check report-witness

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-witness",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "1.875",
  "sources": [
    {
      "artifact": "limits",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "H=1.875"
    }
  ],
  "type": "claim"
}
```

### Check report-precision

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-precision",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.107196",
  "sources": [
    {
      "artifact": "extra",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "i=1、23"
    },
    {
      "artifact": "edge",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "低自旋复算"
    },
    {
      "artifact": "physical",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "refined"
    }
  ],
  "type": "claim"
}
```

### Check report-line

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-line",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "53/196",
  "sources": [
    {
      "artifact": "shift",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "ok、rev"
    },
    {
      "artifact": "low",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "other 与 protected_ok"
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
  "pages": 5,
  "scope": "visual",
  "targets": [
    "report-report",
    "report-figure",
    "report-details",
    "report-shift",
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
    "report-details",
    "report-shift",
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
  "pages": 5,
  "type": "pdf"
}
```
