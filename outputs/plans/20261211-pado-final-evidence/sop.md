<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 当前中文报告和期刊稿

Contract: pado-report-evidence-20261211 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| intake | - | 原输入 | input |
| proof | - | 物理与统计证书 | content |
| files | - | 中文报告及期刊稿 | delivery |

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
| evidence_ids | question, ledger, previous, alias, matrix, se-mask, se-precision, root-limit, pr-positive, pr-counts, au, fixed |
| presentation | 保留原科学证据及现行双文稿交付 |
| acceptance | original-alias, pr-full-correlation, se-mask, target-calibration, o09-finite-noise, pr-positive, count-limit, au-wing, science-check |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, alias, matrix, se-mask, se-precision, root-limit, pr-positive, pr-counts, au, fixed |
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
  "limitations": "原固定几何同点和共用误差律",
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

### Check pr-full-correlation

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "pr-full-correlation",
  "kind": "model-result",
  "limitations": "同一已知固定响应及原高斯误差",
  "needle": "53.77632",
  "sources": [
    {
      "artifact": "matrix",
      "lineage": "固定原输入的独立研究证书",
      "locator": "lines/L22_747p3/power_upper"
    }
  ],
  "type": "claim"
}
```

### Check se-mask

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se-mask",
  "kind": "model-result",
  "limitations": "原观测、假设方位、清洁门及共同曝光",
  "needle": "-3.098324",
  "sources": [
    {
      "artifact": "se-mask",
      "lineage": "固定原输入的独立研究证书",
      "locator": "reciprocal_pair_exposure_witness/masks"
    }
  ],
  "type": "claim"
}
```

### Check target-calibration

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "target-calibration",
  "kind": "model-result",
  "limitations": "标量标定盒 0.303 的原 20% 条件合同",
  "needle": "68.29168",
  "sources": [
    {
      "artifact": "se-precision",
      "lineage": "固定原输入的独立研究证书",
      "locator": "uniform_strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check o09-finite-noise

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "o09-finite-noise",
  "kind": "model-result",
  "limitations": "两正态边缘与保根的最坏共同误差构造",
  "needle": "6.4453125",
  "sources": [
    {
      "artifact": "root-limit",
      "lineage": "固定原输入的独立研究证书",
      "locator": "cases/O09/tiers/P10/checkerboard_ceiling"
    }
  ],
  "type": "claim"
}
```

### Check pr-positive

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "pr-positive",
  "kind": "model-result",
  "limitations": "原 813.2、固定条件响应及认证的已知近完全反相关",
  "needle": "68.27007677",
  "sources": [
    {
      "artifact": "pr-positive",
      "lineage": "固定原输入的独立研究证书",
      "locator": "uniform_strict_repeat_lower_among_listed_correlations"
    }
  ],
  "type": "claim"
}
```

### Check count-limit

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "count-limit",
  "kind": "model-result",
  "limitations": "清洁 Poisson 计数，不代替原协方差",
  "needle": "1.7 ppm",
  "sources": [
    {
      "artifact": "pr-counts",
      "lineage": "固定原输入的独立研究证书",
      "locator": "lines/L22_813p2/independent_rear_variance_fraction_upper_if_abs_rho_at_least_0p99999915"
    }
  ],
  "type": "claim"
}
```

### Check au-wing

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "au-wing",
  "kind": "model-result",
  "limitations": "刊补显示分选和原误差上下端",
  "needle": "313~keV",
  "sources": [
    {
      "artifact": "au",
      "lineage": "固定原输入的独立研究证书",
      "locator": "printed_labels"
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
    "pr-full-correlation",
    "se-mask",
    "target-calibration",
    "o09-finite-noise",
    "pr-positive",
    "count-limit",
    "au-wing"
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
    "matrix",
    "se-mask",
    "se-precision",
    "root-limit",
    "pr-positive",
    "pr-counts",
    "au",
    "fixed"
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
      "label": "crossing-and-pr.pdf"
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
  "pages": 5,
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
