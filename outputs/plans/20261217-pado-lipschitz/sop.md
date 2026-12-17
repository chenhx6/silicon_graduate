<!-- auto-generated from report contract; do not edit -->
# 取向曲线的斜率与端点覆盖

Contract: pado-lipschitz-20261217 / 1.0.0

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
| evidence_ids | question, input, data, base, old, compare, summary, first, seed, stage, coarse, code, method, graph, edge, wide, test, frozen, final, proof, counter, direct, caps, primary, oracle, secondary, ledger, review, package |
| presentation | 割线锥和曲线斜率证明 |
| acceptance | report-cone, report-shape, report-main, report-au, report-extra, report-seen, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, input, data, base, old, compare, summary, first, seed, stage, coarse, code, method, graph, edge, wide, test, frozen, final, proof, counter, direct, caps, primary, oracle, secondary, ledger, review, package |
| outputs | report-report, report-geometry, report-results, report-lines, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 曲线与端点方案能否复核？ |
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
    "report-cone",
    "report-shape",
    "report-main",
    "report-au",
    "report-extra",
    "report-seen"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "input",
    "data",
    "base",
    "old",
    "compare",
    "summary",
    "first",
    "seed",
    "stage",
    "coarse",
    "code",
    "method",
    "graph",
    "edge",
    "wide",
    "test",
    "frozen",
    "final",
    "proof",
    "counter",
    "direct",
    "caps",
    "primary",
    "oracle",
    "secondary",
    "ledger",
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

### Check report-cone

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-cone",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "1.49090373",
  "sources": [
    {
      "artifact": "proof",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "单帽条件"
    },
    {
      "artifact": "direct",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "Optimal cap slope"
    }
  ],
  "type": "claim"
}
```

### Check report-shape

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-shape",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "1.13829498",
  "sources": [
    {
      "artifact": "counter",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "k maximum"
    },
    {
      "artifact": "review",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "定理和证明"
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
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "11947",
  "sources": [
    {
      "artifact": "wide",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "verified"
    },
    {
      "artifact": "compare",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "G22_462 与 broad"
    }
  ],
  "type": "claim"
}
```

### Check report-au

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-au",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "1.6235",
  "sources": [
    {
      "artifact": "compare",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "G22_462 与 broad"
    },
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "G22_462"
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
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "192",
  "sources": [
    {
      "artifact": "frozen",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "jobs"
    },
    {
      "artifact": "final",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "group 和 scores"
    }
  ],
  "type": "claim"
}
```

### Check report-seen

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-seen",
  "kind": "model-result",
  "limitations": "单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "229",
  "sources": [
    {
      "artifact": "summary",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "all.graph.totals"
    },
    {
      "artifact": "graph",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "graph 与 old"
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
  "pages": 5,
  "type": "pdf"
}
```
