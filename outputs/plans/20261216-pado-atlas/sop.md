<!-- auto-generated from report contract; do not edit -->
# 单点混合比全域可辨识性及精度

Contract: pado-atlas-20261216 / 1.0.0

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
| evidence_ids | question, input, pairs, verify, proof, formula, code, data, ledger, simple, frozen, sign, gold, pdm, gate, chord, pack |
| presentation | 椭圆族、同点构造与有限误差 |
| acceptance | report-nested, report-fold, report-opposite, report-count, report-check, paper-nested, paper-fold, paper-opposite, paper-count, paper-check, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | question, input, pairs, verify, proof, formula, code, data, ledger, simple, frozen, sign, gold, pdm, gate, chord, pack |
| outputs | report-report, report-atlas, report-ellipses, report-lines, paper-paper, paper-atlas, paper-ellipses, paper-npr, science |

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
| inputs | acceptance, report-report, report-atlas, report-ellipses, report-lines, paper-paper, paper-atlas, paper-ellipses, paper-npr |
| outputs | sop, report-pdf, report-package, report-log, report-visual, report-build, paper-pdf, paper-package, paper-log, paper-visual, paper-build |

## Metric definitions

## Acceptance checks

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "report-nested",
    "report-fold",
    "report-opposite",
    "report-count",
    "report-check",
    "paper-nested",
    "paper-fold",
    "paper-opposite",
    "paper-count",
    "paper-check"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "question",
    "input",
    "pairs",
    "verify",
    "proof",
    "formula",
    "code",
    "data",
    "ledger",
    "simple",
    "frozen",
    "sign",
    "gold",
    "pdm",
    "gate",
    "chord",
    "pack",
    "report-report",
    "report-atlas",
    "report-ellipses",
    "report-lines",
    "paper-paper",
    "paper-atlas",
    "paper-ellipses",
    "paper-npr"
  ],
  "type": "audit"
}
```

### Check report-nested

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-nested",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "222",
  "sources": [
    {
      "artifact": "pairs",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "result、check"
    },
    {
      "artifact": "sign",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "全部 222 行"
    }
  ],
  "type": "claim"
}
```

### Check report-fold

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-fold",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "208",
  "sources": [
    {
      "artifact": "pairs",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "result、check"
    },
    {
      "artifact": "verify",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "det 与 roots"
    }
  ],
  "type": "claim"
}
```

### Check report-opposite

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-opposite",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "3.82746",
  "sources": [
    {
      "artifact": "sign",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "全部 222 行"
    },
    {
      "artifact": "verify",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "det 与 roots"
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
  "needle": "33/464",
  "sources": [
    {
      "artifact": "simple",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "met"
    },
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "原 464 项"
    }
  ],
  "type": "claim"
}
```

### Check report-check

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-check",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "111",
  "sources": [
    {
      "artifact": "proof",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "111 组振幅"
    },
    {
      "artifact": "formula",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "parameters、matrix"
    }
  ],
  "type": "claim"
}
```

### Check paper-nested

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-nested",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "222",
  "sources": [
    {
      "artifact": "pairs",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "result、check"
    },
    {
      "artifact": "sign",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "全部 222 行"
    }
  ],
  "type": "claim"
}
```

### Check paper-fold

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-fold",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "208",
  "sources": [
    {
      "artifact": "pairs",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "result、check"
    },
    {
      "artifact": "verify",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "det 与 roots"
    }
  ],
  "type": "claim"
}
```

### Check paper-opposite

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-opposite",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "3.82746",
  "sources": [
    {
      "artifact": "sign",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "全部 222 行"
    },
    {
      "artifact": "verify",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "det 与 roots"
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
  "needle": "33/464",
  "sources": [
    {
      "artifact": "simple",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "met"
    },
    {
      "artifact": "ledger",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "原 464 项"
    }
  ],
  "type": "claim"
}
```

### Check paper-check

```json
{
  "alternative": "保留全部等优中心、角度边界和候选门响应",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-check",
  "kind": "model-result",
  "limitations": "共同单光子响应与独立正态工作模型，单次不等于重复表现",
  "needle": "111",
  "sources": [
    {
      "artifact": "proof",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "111 组振幅"
    },
    {
      "artifact": "formula",
      "lineage": "冻结两量、原误差、同一辐射响应",
      "locator": "parameters、matrix"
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
    "report-atlas",
    "report-ellipses",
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
    "report-atlas",
    "report-ellipses",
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

### Check paper-visual-check

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-check",
  "pages": 5,
  "scope": "visual",
  "targets": [
    "paper-paper",
    "paper-atlas",
    "paper-ellipses",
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
    "paper-atlas",
    "paper-ellipses",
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
  "pages": 5,
  "type": "pdf"
}
```
