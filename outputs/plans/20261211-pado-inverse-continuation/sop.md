<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 当前中文报告和期刊稿

Contract: pado-inverse-continuation-20261211 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| intake | - | 原输入回放 | input |
| proof | - | 新增科学判断 | content |
| files | - | 中文文稿与复算 | delivery |

## Execution contracts

### Node input

| Field | Value |
| --- | --- |
| reader_question | 哪些原测量和模拟进入验收？ |
| metric_ids | injection-count |
| evidence_ids | question, ledger, previous, acceptance |
| presentation | 保留原科学证据及现行双文稿交付 |
| acceptance | original-count |
| depends_on |  |
| owner | Codex integrator |
| inputs | question, ledger, previous, acceptance |
| outputs |  |

### Node content

| Field | Value |
| --- | --- |
| reader_question | 单点的可达幅比和严格精度是多少？ |
| metric_ids |  |
| evidence_ids | question, ledger, previous, alias, tube, calibration, power, o06, n05, weak, se-receiver |
| presentation | 保留原科学证据及现行双文稿交付 |
| acceptance | original-alias, curve-se, curve-q, curve-repeat, positive-o06, positive-n05, weak-alias, se-product, science-check |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, alias, tube, calibration, power, o06, n05, weak, se-receiver |
| outputs | report, paper, view, scientific |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 报告、论文、编译和页图能否直接查验？ |
| metric_ids |  |
| evidence_ids | report, paper, crossing, archive, package |
| presentation | 保留原科学证据及现行双文稿交付 |
| acceptance | figure-reference, report-check, report-compile, report-pages, paper-check, paper-compile, paper-pages |
| depends_on | content |
| owner | Codex integrator |
| inputs | report, paper, crossing, archive, package |
| outputs | report-pdf, paper-pdf, report-log, report-build, report-visual, paper-log, paper-build, paper-visual |

## Metric definitions

### Metric injection-count

| Field | Value |
| --- | --- |
| definition | 原冻结注入行数 |
| numerator | 原注入40 |
| denominator | 原全套名义响应和注入表 |
| grain | 一个原注入误差档 |
| time_window | 2026-12-11 |
| missing_rule | 纯多极或缺项另记 |
| unit | 个 |

```json
{
  "artifact": "ledger",
  "pointer": "/injection_cases"
}
```

## Acceptance checks

### Check original-count

```json
{
  "artifact": "acceptance",
  "id": "original-count",
  "metric_id": "injection-count",
  "selector": {
    "prefix": "冻结验收共有 ",
    "suffix": " 个注入"
  },
  "type": "metric"
}
```

### Check original-alias

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "original-alias",
  "kind": "model-result",
  "limitations": "原固定几何和共享误差律",
  "needle": "-0.464358",
  "sources": [
    {
      "artifact": "alias",
      "lineage": "固定原输入的独立研究证书",
      "locator": "cases/O09"
    }
  ],
  "type": "claim"
}
```

### Check curve-se

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "curve-se",
  "kind": "model-result",
  "limitations": "原固定名义核、已知零相关联合高斯",
  "needle": "-1.75212",
  "sources": [
    {
      "artifact": "tube",
      "lineage": "固定原输入的独立研究证书",
      "locator": "rows/B26_783p5/outer"
    }
  ],
  "type": "claim"
}
```

### Check curve-q

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "curve-q",
  "kind": "model-result",
  "limitations": "长曲线的保守高斯线段邻域校准",
  "needle": "1.6689453125",
  "sources": [
    {
      "artifact": "calibration",
      "lineage": "固定原输入的独立研究证书",
      "locator": "d=4"
    }
  ],
  "type": "claim"
}
```

### Check curve-repeat

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "curve-repeat",
  "kind": "model-result",
  "limitations": "原名义 Se 线的连续下界，严格通过未定",
  "needle": "59.48",
  "sources": [
    {
      "artifact": "power",
      "lineage": "固定原输入的独立研究证书",
      "locator": "strict_success_probability_lower"
    }
  ],
  "type": "claim"
}
```

### Check positive-o06

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "positive-o06",
  "kind": "model-result",
  "limitations": "原 O06_P10、已知高斯相关 0.50",
  "needle": "71.41226",
  "sources": [
    {
      "artifact": "o06",
      "lineage": "固定原输入的独立研究证书",
      "locator": "strict_repeat_probability"
    }
  ],
  "type": "claim"
}
```

### Check positive-n05

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "positive-n05",
  "kind": "model-result",
  "limitations": "原 N05_P10、已知高斯相关 0.50",
  "needle": "77.82200",
  "sources": [
    {
      "artifact": "n05",
      "lineage": "固定原输入的独立研究证书",
      "locator": "strict_repeat_probability"
    }
  ],
  "type": "claim"
}
```

### Check weak-alias

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "weak-alias",
  "kind": "model-result",
  "limitations": "有限弱取向的合成见证",
  "needle": "1776.35098",
  "sources": [
    {
      "artifact": "weak",
      "lineage": "固定原输入的独立研究证书",
      "locator": "opposite_sign_finite_pairs, J2=12 angle=125"
    }
  ],
  "type": "claim"
}
```

### Check se-product

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se-product",
  "kind": "model-result",
  "limitations": "假设槽位、清洁门及同一套乘积曝光",
  "needle": "-3.204943",
  "sources": [
    {
      "artifact": "se-receiver",
      "lineage": "固定原输入的独立研究证书",
      "locator": "fixed_factor_results"
    }
  ],
  "type": "claim"
}
```

### Check science-check

```json
{
  "artifact": "scientific",
  "claim_ids": [
    "original-alias",
    "curve-se",
    "curve-q",
    "curve-repeat",
    "positive-o06",
    "positive-n05",
    "weak-alias",
    "se-product"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "question",
    "ledger",
    "previous",
    "alias",
    "tube",
    "calibration",
    "power",
    "o06",
    "n05",
    "weak",
    "se-receiver"
  ],
  "type": "audit"
}
```

### Check figure-reference

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "crossing",
      "label": "confidence-and-rho.pdf"
    }
  ],
  "id": "figure-reference",
  "type": "references"
}
```

### Check report-check

```json
{
  "artifact": "report-pdf",
  "id": "report-check",
  "pages": 3,
  "type": "pdf"
}
```

### Check report-compile

```json
{
  "artifact": "report-log",
  "binding_artifact": "report-build",
  "id": "report-compile",
  "required_text": "Output written on",
  "targets": [
    "report",
    "report-pdf",
    "crossing",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check report-pages

```json
{
  "artifact": "report-visual",
  "id": "report-pages",
  "pages": 3,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "crossing"
  ],
  "type": "audit"
}
```

### Check paper-check

```json
{
  "artifact": "paper-pdf",
  "id": "paper-check",
  "pages": 15,
  "type": "pdf"
}
```

### Check paper-compile

```json
{
  "artifact": "paper-log",
  "binding_artifact": "paper-build",
  "id": "paper-compile",
  "required_text": "Output written on",
  "targets": [
    "paper",
    "paper-pdf",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-pages

```json
{
  "artifact": "paper-visual",
  "id": "paper-pages",
  "pages": 15,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf"
  ],
  "type": "audit"
}
```
