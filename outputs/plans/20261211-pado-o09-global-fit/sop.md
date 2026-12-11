<!-- auto-generated from report contract; do not edit -->
# 原 P–ADO 全域拟合上界与条件正证

Contract: pado-o09-global-fit-20261211 / 1.0.0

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
| evidence_ids | question, ledger, previous, alias, global-fit, independent, o05, o05-negative, n07, se, se-method |
| presentation | 一个原实测点、临界判据、条件重复与反例 |
| acceptance | global-fit-P10, global-fit-P20, fixed-fit-marginal, frozen-alias, o05-negative, o05-positive, n07-extension, se-response, se-overlap, science-audit |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, alias, global-fit, independent, o05, o05-negative, n07, se, se-method |
| outputs | report, paper |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 中文图文和复算包能否重放？ |
| metric_ids |  |
| evidence_ids | report, paper, figure, geometry-figure, manifest, package |
| presentation | 两份 PDF、实际页图与运行回执 |
| acceptance | report-figure, report-pdf, report-build, report-review, paper-figure, paper-pdf, paper-build, paper-review |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, figure, geometry-figure, manifest, package |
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

### Check global-fit-P10

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "global-fit-P10",
  "kind": "model-result",
  "limitations": "原 P10、已知零相关及全部全局最优中心",
  "needle": "6.32443",
  "sources": [
    {
      "artifact": "global-fit",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/tiers/P10/strict_repeat_upper"
    }
  ],
  "type": "claim"
}
```

### Check global-fit-P20

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "global-fit-P20",
  "kind": "model-result",
  "limitations": "原 P20、已知零相关及全部全局最优中心",
  "needle": "6.64062",
  "sources": [
    {
      "artifact": "global-fit",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/tiers/P20/strict_repeat_upper"
    }
  ],
  "type": "claim"
}
```

### Check fixed-fit-marginal

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "fixed-fit-marginal",
  "kind": "model-result",
  "limitations": "任意依赖但零相关拟合度量固定",
  "needle": "12.38845",
  "sources": [
    {
      "artifact": "global-fit",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/tiers/P20/arbitrary_copula_upper_for_zero_correlation_fitting_criterion"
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
  "limitations": "两态共用冻结误差律及点态覆盖",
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

### Check o05-negative

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "o05-negative",
  "kind": "model-result",
  "limitations": "原两误差与共用固定高斯相关",
  "needle": "0.2265255",
  "sources": [
    {
      "artifact": "o05-negative",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/closed_exclusion_span_exact"
    }
  ],
  "type": "claim"
}
```

### Check o05-positive

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "o05-positive",
  "kind": "model-result",
  "limitations": "同一张闭格表，限定相关带",
  "needle": "0.68270535694758",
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

### Check n07-extension

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "n07-extension",
  "kind": "model-result",
  "limitations": "原输入加固定共用联合高斯相关带",
  "needle": "0.68937870312069",
  "sources": [
    {
      "artifact": "n07",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check se-response

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "se-response",
  "kind": "model-result",
  "limitations": "未校正原同尺度单台产额及镜向接受条件",
  "needle": "0.96514",
  "sources": [
    {
      "artifact": "se",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/Kr_mirror_test/Kr_display_ratio_checks"
    }
  ],
  "type": "claim"
}
```

### Check se-overlap

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "se-overlap",
  "kind": "model-result",
  "limitations": "实测级联的可核查路径，未声称已测得重合率",
  "needle": "793.5",
  "sources": [
    {
      "artifact": "se",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/Se_display"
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
    "global-fit-P10",
    "global-fit-P20",
    "fixed-fit-marginal",
    "frozen-alias",
    "o05-negative",
    "o05-positive",
    "n07-extension",
    "se-response",
    "se-overlap"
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
    "global-fit",
    "independent",
    "o05",
    "o05-negative",
    "n07",
    "se",
    "se-method"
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
      "label": "global-fit-cells.pdf"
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
  "pages": 3,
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
  "pages": 3,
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
      "label": "global-fit-cells.pdf"
    },
    {
      "artifact": "geometry-figure",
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
    "geometry-figure",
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
    "figure",
    "geometry-figure"
  ],
  "type": "audit"
}
```
