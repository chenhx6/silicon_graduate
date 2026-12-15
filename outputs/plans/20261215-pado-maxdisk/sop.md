<!-- auto-generated from report contract; do not edit -->
# 单点反演的精度与覆盖的共同限制

Contract: pado-maxdisk-20261215 / 1.0.0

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
| evidence_ids | question, main, ledger, area, arcs, stress, design, high, model, threshold, test, old |
| presentation | 面积下界、距离检验和实测限制 |
| acceptance | report-bound, report-ten, report-rank, report-stress, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, main, ledger, area, arcs, stress, design, high, model, threshold, test, old |
| outputs | report-report, report-figure, report-rows, report-circle, science |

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
| inputs | acceptance, report-report, report-figure, report-rows, report-circle |
| outputs | sop, report-pdf, report-package, report-log, report-visual, report-build |

## Metric definitions

## Acceptance checks

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "report-bound",
    "report-ten",
    "report-rank",
    "report-stress"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "main",
    "ledger",
    "area",
    "arcs",
    "stress",
    "design",
    "high",
    "model",
    "threshold",
    "test",
    "old",
    "report-report",
    "report-figure",
    "report-rows",
    "report-circle"
  ],
  "type": "audit"
}
```

### Check report-bound

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-bound",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "228",
  "sources": [
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "flex_conflict"
    },
    {
      "artifact": "area",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "bands 与 measure"
    },
    {
      "artifact": "high",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "全部 94 个参考点"
    },
    {
      "artifact": "model",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "384 档"
    }
  ],
  "type": "claim"
}
```

### Check report-ten

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-ten",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "27\\%",
  "sources": [
    {
      "artifact": "threshold",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "负十 0.27"
    }
  ],
  "type": "claim"
}
```

### Check report-rank

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-rank",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.67276",
  "sources": [
    {
      "artifact": "arcs",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "depth 5"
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
  "needle": "18 个",
  "sources": [
    {
      "artifact": "stress",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "48 个中心"
    },
    {
      "artifact": "test",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "36 例"
    },
    {
      "artifact": "design",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "184 格"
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
    "report-rows",
    "report-circle",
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
    "report-rows",
    "report-circle",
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
