<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 联合标定与定量精度报告和期刊稿

Contract: pado-joint-validation-20261211 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| frozen | - | 原输入与验收 | input |
| evidence | - | 新的证据 | science |
| documents | - | 交付 | delivery |

## Execution contracts

### Node input

| Field | Value |
| --- | --- |
| reader_question | 哪些原实验和注入进入验收？ |
| metric_ids | injection-count |
| evidence_ids | question, ledger, previous, acceptance |
| presentation | 按原输入和证据边界核对两个中文文稿 |
| acceptance | original-count |
| depends_on |  |
| owner | Codex integrator |
| inputs | question, ledger, previous, acceptance |
| outputs |  |

### Node science

| Field | Value |
| --- | --- |
| reader_question | 原单点可定到多准，何时严格定量不可能？ |
| metric_ids |  |
| evidence_ids | question, ledger, previous, original-alias, copula, se-box, metric, se-upper, exposure, exposure-transfer, strip, tiers |
| presentation | 按原输入和证据边界核对两个中文文稿 |
| acceptance | exact-alias, dependence-upper, scalar-calibration, metric-boundary, larger-box-excluded, two-exposures, display-transfer, se-positive, injected-small, science-check |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, original-alias, copula, se-box, metric, se-upper, exposure, exposure-transfer, strip, tiers |
| outputs | report, paper, view, scientific |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 报告和稿件的编译、图件与每页视觉证据如何追溯？ |
| metric_ids |  |
| evidence_ids | report, paper, inverse, response, archive, package |
| presentation | 按原输入和证据边界核对两个中文文稿 |
| acceptance | report-figures, report-pdf-check, report-compile, report-pages, paper-figures, paper-pdf-check, paper-compile, paper-pages |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, inverse, response, archive, package |
| outputs | report-pdf, paper-pdf, report-log, report-build, report-visual, paper-log, paper-build, paper-visual |

## Metric definitions

### Metric injection-count

| Field | Value |
| --- | --- |
| definition | 冻结原注入误差档个数 |
| numerator | 原注入 40 |
| denominator | 原注入案例集合 |
| grain | 一行注入和原误差档 |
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

### Check exact-alias

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "exact-alias",
  "kind": "model-result",
  "limitations": "共同原测量律与精确同点",
  "needle": "-0.464358",
  "sources": [
    {
      "artifact": "original-alias",
      "lineage": "原输入研究证书",
      "locator": "cases/O09"
    }
  ],
  "type": "claim"
}
```

### Check dependence-upper

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "dependence-upper",
  "kind": "model-result",
  "limitations": "原正态边缘与逐次保留窗外精确根",
  "needle": "65.33697",
  "sources": [
    {
      "artifact": "copula",
      "lineage": "原输入研究证书",
      "locator": "tiers/P20/normal"
    }
  ],
  "type": "claim"
}
```

### Check scalar-calibration

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "scalar-calibration",
  "kind": "model-result",
  "limitations": "冻结名义单光子响应、原两项误差、声明的相关与标定域",
  "needle": "68.39832",
  "sources": [
    {
      "artifact": "se-box",
      "lineage": "原输入研究证书",
      "locator": "strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check metric-boundary

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "metric-boundary",
  "kind": "model-result",
  "limitations": "完整取向、名义模型、固定和联合标定的全域拟合",
  "needle": "1086",
  "sources": [
    {
      "artifact": "metric",
      "lineage": "原输入研究证书",
      "locator": "cells_containing_exterior_targets"
    }
  ],
  "type": "claim"
}
```

### Check larger-box-excluded

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "larger-box-excluded",
  "kind": "model-result",
  "limitations": "声明相关带的共同协方差两态反例",
  "needle": "68.25334",
  "sources": [
    {
      "artifact": "se-upper",
      "lineage": "原输入研究证书",
      "locator": "evidence_at_fixed_calibrations"
    }
  ],
  "type": "claim"
}
```

### Check two-exposures

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "two-exposures",
  "kind": "model-result",
  "limitations": "候选清洁符合门和公共归一",
  "needle": "-2.85410789",
  "sources": [
    {
      "artifact": "exposure",
      "lineage": "原输入研究证书",
      "locator": "families/smallest_witness/endpoint_witnesses"
    }
  ],
  "type": "claim"
}
```

### Check display-transfer

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "display-transfer",
  "kind": "model-result",
  "limitations": "清洁级联、同尺度、同曝光因子和放开等距槽方位占位",
  "needle": "83.62",
  "sources": [
    {
      "artifact": "exposure-transfer",
      "lineage": "原输入研究证书",
      "locator": "dsam_test/free_ring_factors_three_ring_test"
    }
  ],
  "type": "claim"
}
```

### Check se-positive

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se-positive",
  "kind": "model-result",
  "limitations": "固定名义 Se 671.8 及近完全反相关带",
  "needle": "68.45520",
  "sources": [
    {
      "artifact": "strip",
      "lineage": "原输入研究证书",
      "locator": "probability/anchor_strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check injected-small

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "injected-small",
  "kind": "model-result",
  "limitations": "按响应冻结双符号规则后的原低误差复放",
  "needle": "87.63480",
  "sources": [
    {
      "artifact": "tiers",
      "lineage": "原输入研究证书",
      "locator": "N06_P10/blind-P10-full"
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
    "exact-alias",
    "dependence-upper",
    "scalar-calibration",
    "metric-boundary",
    "larger-box-excluded",
    "two-exposures",
    "display-transfer",
    "se-positive",
    "injected-small"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "question",
    "ledger",
    "previous",
    "original-alias",
    "copula",
    "se-box",
    "metric",
    "se-upper",
    "exposure",
    "exposure-transfer",
    "strip",
    "tiers"
  ],
  "type": "audit"
}
```

### Check report-figures

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "inverse",
      "label": "inverse-examples.pdf"
    },
    {
      "artifact": "response",
      "label": "joint-and-exposure.pdf"
    }
  ],
  "id": "report-figures",
  "type": "references"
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
    "inverse",
    "response",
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
  "pages": 5,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "inverse",
    "response"
  ],
  "type": "audit"
}
```

### Check paper-figures

```json
{
  "artifact": "paper",
  "figures": [
    {
      "artifact": "inverse",
      "label": "inverse-examples.pdf"
    },
    {
      "artifact": "response",
      "label": "joint-and-exposure.pdf"
    }
  ],
  "id": "paper-figures",
  "type": "references"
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
    "inverse",
    "response",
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
  "pages": 5,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "inverse",
    "response"
  ],
  "type": "audit"
}
```
