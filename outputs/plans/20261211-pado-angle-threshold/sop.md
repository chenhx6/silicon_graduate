<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的临界几何和三核原误差

Contract: pado-angle-threshold-20261211 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| input | - | 冻结输入 | input |
| science | - | 科学核验 | science |
| delivery | - | 中文交付 | delivery |

## Execution contracts

### Node input

| Field | Value |
| --- | --- |
| reader_question | 原观测与两档误差是否完整？ |
| metric_ids | injection-count |
| evidence_ids | question, ledger, acceptance |
| presentation | 原台账和逐个输入证据 |
| acceptance | original-count |
| depends_on |  |
| owner | Codex integrator |
| inputs | question, ledger, acceptance |
| outputs |  |

### Node science

| Field | Value |
| --- | --- |
| reader_question | 原几何何时失去单值且原点可以多准？ |
| metric_ids |  |
| evidence_ids | question, ledger, previous, alias, geometry, o05, se, se-negative, se-review, au, au-clean, au-residual |
| presentation | 一个原实测点、临界判据、条件重复与反例 |
| acceptance | critical-geometry, cubic-conditioning, frozen-alias, o05-extension, se-calibration, se-factorization, se-low-count, au-wings, science-audit |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, alias, geometry, o05, se, se-negative, se-review, au, au-clean, au-residual |
| outputs | report, paper |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 中文图文和复算包能否重放？ |
| metric_ids |  |
| evidence_ids | report, paper, figure, manifest, package |
| presentation | 两份 PDF、实际页图与运行回执 |
| acceptance | report-figure, report-pdf, report-build, report-review, paper-figure, paper-pdf, paper-build, paper-review |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, figure, manifest, package |
| outputs | report-pdf, report-log, report-build, report-visual, paper-pdf, paper-log, paper-build, paper-visual |

## Metric definitions

### Metric injection-count

| Field | Value |
| --- | --- |
| definition | 冻结原注入误差档数 |
| numerator | 一档按一行计 |
| denominator | 冻结原注入集合 |
| grain | 各原几何和两档误差 |
| time_window | 2026-12-11 |
| missing_rule | 纯多极和缺项另列 |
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

### Check critical-geometry

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "critical-geometry",
  "kind": "model-result",
  "limitations": "原 5→4 共同分母模型和固定非负分子角矩",
  "needle": "38.3844194243",
  "sources": [
    {
      "artifact": "geometry",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/critical_effective_theta_degrees_closed_bracket"
    }
  ],
  "type": "claim"
}
```

### Check cubic-conditioning

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "cubic-conditioning",
  "kind": "model-result",
  "limitations": "严格在临界态的 r 水平曲线上",
  "needle": "77.41893",
  "sources": [
    {
      "artifact": "geometry",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/critical_state/critical_cubic_conditioning"
    }
  ],
  "type": "claim"
}
```

### Check frozen-alias

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "frozen-alias",
  "kind": "model-result",
  "limitations": "两态共用冻结误差律并保证点态覆盖",
  "needle": "31.73",
  "sources": [
    {
      "artifact": "alias",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/cases/O09"
    }
  ],
  "type": "claim"
}
```

### Check o05-extension

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "o05-extension",
  "kind": "model-result",
  "limitations": "原 P10 两误差和新声明相关闭段",
  "needle": "0.68270385328813",
  "sources": [
    {
      "artifact": "o05",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/strict_repeat_interval"
    }
  ],
  "type": "claim"
}
```

### Check se-calibration

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "se-calibration",
  "kind": "model-result",
  "limitations": "给定态独立、可转用纯控制、自由曝光",
  "needle": "950",
  "sources": [
    {
      "artifact": "se",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/models/saturated/selected"
    }
  ],
  "type": "claim"
}
```

### Check se-factorization

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "se-factorization",
  "kind": "model-result",
  "limitations": "另假设命中与门曝光因子化",
  "needle": "820",
  "sources": [
    {
      "artifact": "se",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/models/factorized/selected"
    }
  ],
  "type": "claim"
}
```

### Check se-low-count

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "se-low-count",
  "kind": "model-result",
  "limitations": "条件独立、名义零相关且清洁控制不超过 201",
  "needle": "201",
  "sources": [
    {
      "artifact": "se-negative",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/two_state/N_impossible_through"
    }
  ],
  "type": "claim"
}
```

### Check au-wings

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "au-wings",
  "kind": "model-result",
  "limitations": "原误差与声明真门响应、计数方差或条件相关范围",
  "needle": "55.36022",
  "sources": [
    {
      "artifact": "au",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/cases/printed_A_and_Q_derivative_sensitivity/applications"
    }
  ],
  "type": "claim"
}
```

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "critical-geometry",
    "cubic-conditioning",
    "frozen-alias",
    "o05-extension",
    "se-calibration",
    "se-factorization",
    "se-low-count",
    "au-wings"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "question",
    "ledger",
    "previous",
    "alias",
    "geometry",
    "o05",
    "se",
    "se-negative",
    "se-review",
    "au",
    "au-clean",
    "au-residual"
  ],
  "type": "audit"
}
```

### Check report-figure

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "figure",
      "label": "geometry-threshold.pdf"
    }
  ],
  "id": "report-figure",
  "type": "references"
}
```

### Check report-pdf

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf",
  "pages": 4,
  "type": "pdf"
}
```

### Check report-build

```json
{
  "artifact": "report-log",
  "binding_artifact": "report-build",
  "id": "report-build",
  "required_text": "Output written on",
  "targets": [
    "report",
    "report-pdf",
    "figure",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check report-review

```json
{
  "artifact": "report-visual",
  "id": "report-review",
  "pages": 4,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "figure"
  ],
  "type": "audit"
}
```

### Check paper-figure

```json
{
  "artifact": "paper",
  "figures": [
    {
      "artifact": "figure",
      "label": "geometry-threshold.pdf"
    }
  ],
  "id": "paper-figure",
  "type": "references"
}
```

### Check paper-pdf

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pdf",
  "pages": 5,
  "type": "pdf"
}
```

### Check paper-build

```json
{
  "artifact": "paper-log",
  "binding_artifact": "paper-build",
  "id": "paper-build",
  "required_text": "Output written on",
  "targets": [
    "paper",
    "paper-pdf",
    "figure",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-review

```json
{
  "artifact": "paper-visual",
  "id": "paper-review",
  "pages": 5,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "figure"
  ],
  "type": "audit"
}
```
