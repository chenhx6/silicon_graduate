<!-- auto-generated from report contract; do not edit -->
# P–ADO 四类竞争解与暂缓判断

Contract: pado-fourway-20261216 / 1.0.0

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
| evidence_ids | question, main, ledger, protected, extra, proof, limits, edge, shift, frozen, code, physical, cert, low, trial, gates, au |
| presentation | 条件误差分配、连续性与独立回放 |
| acceptance | report-au, report-held, report-bound, report-shift, report-pr, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, main, ledger, protected, extra, proof, limits, edge, shift, frozen, code, physical, cert, low, trial, gates, au |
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
    "report-au",
    "report-held",
    "report-bound",
    "report-shift",
    "report-pr"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "main",
    "ledger",
    "protected",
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
    "gates",
    "au",
    "report-report",
    "report-figure",
    "report-lines",
    "report-check"
  ],
  "type": "audit"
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
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "71.72",
  "sources": [
    {
      "artifact": "cert",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "G22_462"
    },
    {
      "artifact": "edge",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "五条线"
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
  "needle": "49/192",
  "sources": [
    {
      "artifact": "extra",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "全部新增中心"
    },
    {
      "artifact": "shift",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "targets"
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
  "needle": "237/464",
  "sources": [
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "label 与 met"
    },
    {
      "artifact": "proof",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "direct 与 proof"
    },
    {
      "artifact": "protected",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "全部 670 项"
    }
  ],
  "type": "claim"
}
```

### Check report-shift

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-shift",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "45.46",
  "sources": [
    {
      "artifact": "limits",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "finite 与 Au_4.38_.97"
    }
  ],
  "type": "claim"
}
```

### Check report-pr

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-pr",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "0.05655",
  "sources": [
    {
      "artifact": "edge",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "五条线"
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
