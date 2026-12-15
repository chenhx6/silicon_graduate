<!-- auto-generated from report contract; do not edit -->
# 单点反演的距离排序与端点检验

Contract: pado-lattice-20261215 / 1.0.0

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
| evidence_ids | question, main, ledger, lines, probes, checkpoints, witness, rank, refine, design, weights, cross, axis, extreme, allcases, waves, probe, wavecode, factors |
| presentation | 双根证明、单次对照及实测限制 |
| acceptance | report-gain, report-loss, report-real, report-bound, report-axisgain, report-common, report-weights, report-interior, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, main, ledger, lines, probes, checkpoints, witness, rank, refine, design, weights, cross, axis, extreme, allcases, waves, probe, wavecode, factors |
| outputs | report-report, report-figure, report-real, report-counts, report-axis_counts, report-wave, science |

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
| inputs | acceptance, report-report, report-figure, report-real, report-counts, report-axis_counts, report-wave |
| outputs | sop, report-pdf, report-package, report-log, report-visual, report-build |

## Metric definitions

## Acceptance checks

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "report-gain",
    "report-loss",
    "report-real",
    "report-bound",
    "report-axisgain",
    "report-common",
    "report-weights",
    "report-interior"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "main",
    "ledger",
    "lines",
    "probes",
    "checkpoints",
    "witness",
    "rank",
    "refine",
    "design",
    "weights",
    "cross",
    "axis",
    "extreme",
    "allcases",
    "waves",
    "probe",
    "wavecode",
    "factors",
    "report-report",
    "report-figure",
    "report-real",
    "report-counts",
    "report-axis_counts",
    "report-wave"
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
  "needle": "0.29852",
  "sources": [
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "H007、T007 及新增组"
    },
    {
      "artifact": "checkpoints",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "H007、T007 概率核验"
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
  "needle": "T007",
  "sources": [
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "H007、T007 及新增组"
    },
    {
      "artifact": "checkpoints",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "H007、T007 概率核验"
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
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "813.2",
  "sources": [
    {
      "artifact": "lines",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "L22_813p2"
    },
    {
      "artifact": "witness",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "两组实验对照"
    }
  ],
  "type": "claim"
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
  "needle": "262",
  "sources": [
    {
      "artifact": "probes",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "unique 且存在 keep 的候选"
    }
  ],
  "type": "claim"
}
```

### Check report-axisgain

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-axisgain",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "4.0321",
  "sources": [
    {
      "artifact": "axis",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-26-10_5.0"
    }
  ],
  "type": "claim"
}
```

### Check report-common

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-common",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.669",
  "sources": [
    {
      "artifact": "cross",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "3.98 separate"
    }
  ],
  "type": "claim"
}
```

### Check report-weights

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-weights",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "70 档",
  "sources": [
    {
      "artifact": "weights",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "lower、upper 所有段"
    }
  ],
  "type": "claim"
}
```

### Check report-interior

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-interior",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "4.0915",
  "sources": [
    {
      "artifact": "waves",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-26-10_5.0 及 W1 至 W4"
    },
    {
      "artifact": "wavecode",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "choices, solve"
    },
    {
      "artifact": "factors",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "d=5、10，s=0.32"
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
    "report-real",
    "report-counts",
    "report-axis_counts",
    "report-wave",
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
    "report-counts",
    "report-axis_counts",
    "report-wave",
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
