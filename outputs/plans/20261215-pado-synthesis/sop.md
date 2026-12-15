<!-- auto-generated from report contract; do not edit -->
# 单点线偏振与角分布比反演综合研究

Contract: pado-synthesis-20261215 / 1.0.0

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
| evidence_ids | question, input, main, paired, control, au, path, limits, moments, arcs, pdm, ledger, code, compare |
| presentation | 双根证明、单次对照及实测限制 |
| acceptance | report-negative, report-same, report-count, report-mode, paper-negative, paper-same, paper-count, paper-mode, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, input, main, paired, control, au, path, limits, moments, arcs, pdm, ledger, code, compare |
| outputs | report-report, report-density, report-geometry, report-data, report-controls, report-paired, report-integer, report-half, report-experimental, report-example, paper-paper, paper-density, paper-geometry, paper-data, paper-npr, science |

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
| inputs | acceptance, report-report, report-density, report-geometry, report-data, report-controls, report-paired, report-integer, report-half, report-experimental, report-example, paper-paper, paper-density, paper-geometry, paper-data, paper-npr |
| outputs | sop, report-pdf, report-package, report-log, report-visual, report-build, paper-pdf, paper-package, paper-log, paper-visual, paper-build |

## Metric definitions

## Acceptance checks

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "report-negative",
    "report-same",
    "report-count",
    "report-mode",
    "paper-negative",
    "paper-same",
    "paper-count",
    "paper-mode"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "input",
    "main",
    "paired",
    "control",
    "au",
    "path",
    "limits",
    "moments",
    "arcs",
    "pdm",
    "ledger",
    "code",
    "compare",
    "report-report",
    "report-density",
    "report-geometry",
    "report-data",
    "report-controls",
    "report-paired",
    "report-integer",
    "report-half",
    "report-experimental",
    "report-example",
    "paper-paper",
    "paper-density",
    "paper-geometry",
    "paper-data",
    "paper-npr"
  ],
  "type": "audit"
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
  "needle": "11.81448",
  "sources": [
    {
      "artifact": "main",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-125-10_-5.0、原80档"
    },
    {
      "artifact": "path",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "负五保持角比"
    }
  ],
  "type": "claim"
}
```

### Check report-same

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-same",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.01988",
  "sources": [
    {
      "artifact": "paired",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "J=6，26度"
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
  "needle": "22 档",
  "sources": [
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "原80档 verdict"
    },
    {
      "artifact": "main",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-125-10_-5.0、原80档"
    }
  ],
  "type": "claim"
}
```

### Check report-mode

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-mode",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "面积权",
  "sources": [
    {
      "artifact": "pdm",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "原80档角密度"
    },
    {
      "artifact": "code",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "积分及峰值"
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
  "needle": "11.81448",
  "sources": [
    {
      "artifact": "main",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-125-10_-5.0、原80档"
    },
    {
      "artifact": "path",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "负五保持角比"
    }
  ],
  "type": "claim"
}
```

### Check paper-same

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-same",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.01988",
  "sources": [
    {
      "artifact": "paired",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "J=6，26度"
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
  "needle": "22 档",
  "sources": [
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "原80档 verdict"
    },
    {
      "artifact": "main",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "5-125-10_-5.0、原80档"
    }
  ],
  "type": "claim"
}
```

### Check paper-mode

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-mode",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "面积权",
  "sources": [
    {
      "artifact": "pdm",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "原80档角密度"
    },
    {
      "artifact": "code",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "积分及峰值"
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
    "report-density",
    "report-geometry",
    "report-data",
    "report-controls",
    "report-paired",
    "report-integer",
    "report-half",
    "report-experimental",
    "report-example",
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
    "report-density",
    "report-geometry",
    "report-data",
    "report-controls",
    "report-paired",
    "report-integer",
    "report-half",
    "report-experimental",
    "report-example",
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
  "pages": 6,
  "scope": "visual",
  "targets": [
    "paper-paper",
    "paper-density",
    "paper-geometry",
    "paper-data",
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
    "paper-density",
    "paper-geometry",
    "paper-data",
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
  "pages": 6,
  "type": "pdf"
}
```
