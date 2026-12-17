<!-- auto-generated from report contract; do not edit -->
# 新设计的单点 P–ADO 区间和端点补偿

Contract: pado-transfer-20261217 / 1.0.0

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
| evidence_ids | question, input, data, base, bound, equivalent, transfer, adaptive, frozen, test, primary, coarse, summary, proof, edge, program, ledger, stress, exact, check, package |
| presentation | 端点补偿与连续轨迹覆盖 |
| acceptance | report-checked, report-injection, report-shared, report-triple, report-stable, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, input, data, base, bound, equivalent, transfer, adaptive, frozen, test, primary, coarse, summary, proof, edge, program, ledger, stress, exact, check, package |
| outputs | report-report, report-geometry, report-results, report-lines, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 几何推广能否复核？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 方法补充报告 |
| acceptance | report-visual-check, report-build-check, report-pdf-check |
| depends_on | evidence |
| owner | Codex |
| inputs | acceptance, report-report, report-geometry, report-results, report-lines |
| outputs | sop, report-pdf, report-package, report-log, report-visual, report-build |

## Metric definitions

## Acceptance checks

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "report-checked",
    "report-injection",
    "report-shared",
    "report-triple",
    "report-stable"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "input",
    "data",
    "base",
    "bound",
    "equivalent",
    "transfer",
    "adaptive",
    "frozen",
    "test",
    "primary",
    "coarse",
    "summary",
    "proof",
    "edge",
    "program",
    "ledger",
    "stress",
    "exact",
    "check",
    "package",
    "report-report",
    "report-geometry",
    "report-results",
    "report-lines"
  ],
  "type": "audit"
}
```

### Check report-checked

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-checked",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "390225",
  "sources": [
    {
      "artifact": "edge",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "cells 与 fails"
    },
    {
      "artifact": "check",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "verify_matrix 与 solver"
    }
  ],
  "type": "claim"
}
```

### Check report-injection

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-injection",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "337",
  "sources": [
    {
      "artifact": "summary",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "original.shortened"
    },
    {
      "artifact": "primary",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "scores"
    }
  ],
  "type": "claim"
}
```

### Check report-shared

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-shared",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "144",
  "sources": [
    {
      "artifact": "test",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "before 与 after"
    },
    {
      "artifact": "frozen",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "jobs"
    }
  ],
  "type": "claim"
}
```

### Check report-triple

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-triple",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "6.43243",
  "sources": [
    {
      "artifact": "proof",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "roots"
    },
    {
      "artifact": "exact",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "isolate_exact"
    }
  ],
  "type": "claim"
}
```

### Check report-stable

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-stable",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "956",
  "sources": [
    {
      "artifact": "equivalent",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "adjacent_checked"
    },
    {
      "artifact": "stress",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "max_shift"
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
    "report-geometry",
    "report-results",
    "report-lines",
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
    "report-results",
    "report-lines",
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
