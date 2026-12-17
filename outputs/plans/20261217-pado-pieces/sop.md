<!-- auto-generated from report contract; do not edit -->
# 新设计的单点 P–ADO 区间和端点补偿

Contract: pado-pieces-20261217 / 1.0.0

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
| evidence_ids | question, input, data, base, old, bound, compare, stage, method, first, frozen, test, primary, coarse, summary, edge, program, ledger, check, wrapper, verified, review, package |
| presentation | 多段覆盖与几何选择 |
| acceptance | report-cuts, report-old, report-fresh, report-neg, report-real, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, input, data, base, old, bound, compare, stage, method, first, frozen, test, primary, coarse, summary, edge, program, ledger, check, wrapper, verified, review, package |
| outputs | report-report, report-geometry, report-results, report-lines, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 取向分段能否复核？ |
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
    "report-cuts",
    "report-old",
    "report-fresh",
    "report-neg",
    "report-real"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "input",
    "data",
    "base",
    "old",
    "bound",
    "compare",
    "stage",
    "method",
    "first",
    "frozen",
    "test",
    "primary",
    "coarse",
    "summary",
    "edge",
    "program",
    "ledger",
    "check",
    "wrapper",
    "verified",
    "review",
    "package",
    "report-report",
    "report-geometry",
    "report-results",
    "report-lines"
  ],
  "type": "audit"
}
```

### Check report-cuts

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-cuts",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "490715",
  "sources": [
    {
      "artifact": "edge",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "cells 与 fails"
    },
    {
      "artifact": "check",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "frame 与 test"
    }
  ],
  "type": "claim"
}
```

### Check report-old

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-old",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "224",
  "sources": [
    {
      "artifact": "primary",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "scores 与 B26_1678p7"
    },
    {
      "artifact": "summary",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "injections"
    }
  ],
  "type": "claim"
}
```

### Check report-fresh

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-fresh",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "144",
  "sources": [
    {
      "artifact": "frozen",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "jobs"
    },
    {
      "artifact": "test",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "scores"
    }
  ],
  "type": "claim"
}
```

### Check report-neg

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-neg",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "6.986",
  "sources": [
    {
      "artifact": "compare",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-26-10_-5.0、B26_1678p7"
    },
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "whole 与 bands"
    }
  ],
  "type": "claim"
}
```

### Check report-real

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-real",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.6423",
  "sources": [
    {
      "artifact": "primary",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "scores 与 B26_1678p7"
    },
    {
      "artifact": "compare",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-26-10_-5.0、B26_1678p7"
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
