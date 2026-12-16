<!-- auto-generated from report contract; do not edit -->
# P–ADO 金 376.7 的三种响应与最大偏差

Contract: pado-opt-20261216 / 1.0.0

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
| evidence_ids | question, ledger, proof, code, rule, extra, stress, roots, compare, old, base, freeze, bal, sample, extended, finite, gate, pilot, search |
| presentation | 条件误差分配、连续性与独立回放 |
| acceptance | report-nominal, report-main, report-finite, report-extra, report-stable, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, ledger, proof, code, rule, extra, stress, roots, compare, old, base, freeze, bal, sample, extended, finite, gate, pilot, search |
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
    "report-nominal",
    "report-main",
    "report-finite",
    "report-extra",
    "report-stable"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "ledger",
    "proof",
    "code",
    "rule",
    "extra",
    "stress",
    "roots",
    "compare",
    "old",
    "base",
    "freeze",
    "bal",
    "sample",
    "extended",
    "finite",
    "gate",
    "pilot",
    "search",
    "report-report",
    "report-figure",
    "report-lines",
    "report-check"
  ],
  "type": "audit"
}
```

### Check report-nominal

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-nominal",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.254505",
  "sources": [
    {
      "artifact": "compare",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "max_radius, nominal"
    },
    {
      "artifact": "roots",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "roots"
    }
  ],
  "type": "claim"
}
```

### Check report-main

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-main",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "88/464",
  "sources": [
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "new"
    },
    {
      "artifact": "sample",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "原 464"
    }
  ],
  "type": "claim"
}
```

### Check report-finite

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-finite",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.35986",
  "sources": [
    {
      "artifact": "proof",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "upper, fail_next_bound"
    },
    {
      "artifact": "pilot",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "par 第 1 项"
    }
  ],
  "type": "claim"
}
```

### Check report-extra

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-extra",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "40/64",
  "sources": [
    {
      "artifact": "extra",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "after"
    },
    {
      "artifact": "freeze",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "jobs"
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
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.09729",
  "sources": [
    {
      "artifact": "bal",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "R=0.5"
    },
    {
      "artifact": "compare",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "max_radius, nominal"
    },
    {
      "artifact": "finite",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "R=0.5"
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
  "pages": 4,
  "type": "pdf"
}
```
