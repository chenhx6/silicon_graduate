<!-- auto-generated from report contract; do not edit -->
# 单点反演的取向端点修正与单位剖面

Contract: pado-endcap-20261215 / 1.0.0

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
| evidence_ids | question, main, ledger, extra, pilot, proof, geometry, limits, edge, shift, frozen |
| presentation | 端点补偿证明、独立新点和分支回代 |
| acceptance | report-gain, report-held, report-proof, report-witness, report-precision, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, main, ledger, extra, pilot, proof, geometry, limits, edge, shift, frozen |
| outputs | report-report, report-figure, report-real, report-shift, science |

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
| inputs | acceptance, report-report, report-figure, report-real, report-shift |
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
    "report-witness",
    "report-precision"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "main",
    "ledger",
    "extra",
    "pilot",
    "proof",
    "geometry",
    "limits",
    "edge",
    "shift",
    "frozen",
    "report-report",
    "report-figure",
    "report-real",
    "report-shift"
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
  "needle": "79/464",
  "sources": [
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "fit 及 fine"
    },
    {
      "artifact": "limits",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "unit 各项及 5-26-10_-5.0"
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
  "needle": "15/48",
  "sources": [
    {
      "artifact": "extra",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "i=0 至 55"
    },
    {
      "artifact": "frozen",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "design 与 files"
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
  "needle": "0.04950",
  "sources": [
    {
      "artifact": "geometry",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "charts"
    },
    {
      "artifact": "proof",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "certify 及 shape"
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
  "needle": "0.31203",
  "sources": [
    {
      "artifact": "limits",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "unit 各项及 5-26-10_-5.0"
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
  "needle": "0.10008",
  "sources": [
    {
      "artifact": "edge",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "V027 shift 为 -0.01"
    },
    {
      "artifact": "shift",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "V027 和 V059"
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
  "pages": 4,
  "scope": "visual",
  "targets": [
    "report-report",
    "report-figure",
    "report-real",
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
    "report-real",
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
  "pages": 4,
  "type": "pdf"
}
```
