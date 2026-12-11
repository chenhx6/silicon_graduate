<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的多窗口共用报告及原实测核查

Contract: pado-multi-window-selector-20261211 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| input | - | 冻结输入 | input |
| science | - | 科学结果 | science |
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
| evidence_ids | question, ledger, previous, alias, common, rule, strong, exterior, pr813, se671, external |
| presentation | 一个原实测点、临界判据、条件重复与反例 |
| acceptance | unified-coverage, unified-n06, unified-n07, strong-n01, strong-n07, frozen-alias, Pr-pure-crossover, Se-alias, Se-bypass, science-audit |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, alias, common, rule, strong, exterior, pr813, se671, external |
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

### Check unified-coverage

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "unified-coverage",
  "kind": "model-result",
  "limitations": "原 26° P10 共同高斯相关闭带与完整离散高斯物理域",
  "needle": "68.27001611",
  "sources": [
    {
      "artifact": "common",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/coverage_lower"
    }
  ],
  "type": "claim"
}
```

### Check unified-n06

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "unified-n06",
  "kind": "model-result",
  "limitations": "原误差、每次全域中心及原 ±.10 功效",
  "needle": "82.03285102",
  "sources": [
    {
      "artifact": "common",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/original_N_P10_evaluations/N06_P10"
    }
  ],
  "type": "claim"
}
```

### Check unified-n07

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "unified-n07",
  "kind": "model-result",
  "limitations": "同一张表的原 +0.5 注入",
  "needle": "69.12676219",
  "sources": [
    {
      "artifact": "common",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/original_N_P10_evaluations/N07_P10"
    }
  ],
  "type": "claim"
}
```

### Check strong-n01

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "strong-n01",
  "kind": "model-result",
  "limitations": "强负相关两窗与固定原误差",
  "needle": "68.3012350",
  "sources": [
    {
      "artifact": "strong",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/strict_repeat_lower/N01_P10"
    }
  ],
  "type": "claim"
}
```

### Check strong-n07

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "strong-n07",
  "kind": "model-result",
  "limitations": "共用半平面分流与带内覆盖",
  "needle": "84.4994224",
  "sources": [
    {
      "artifact": "strong",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/strict_repeat_lower/N07_P10"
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
  "limitations": "共用原误差律和点态覆盖",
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

### Check Pr-pure-crossover

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "Pr-pure-crossover",
  "kind": "model-result",
  "limitations": "名义环上放开有限接受，控制转用仍属条件",
  "needle": "1.163504",
  "sources": [
    {
      "artifact": "pr813",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/independent_forward_calculations/tensor/widened_window_witness"
    }
  ],
  "type": "claim"
}
```

### Check Se-alias

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "Se-alias",
  "kind": "model-result",
  "limitations": "条件门、固定有序权和中间幅比分数，原两读数",
  "needle": "0.178",
  "sources": [
    {
      "artifact": "se671",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/clean/complete_center_f_fixed"
    }
  ],
  "type": "claim"
}
```

### Check Se-bypass

```json
{
  "alternative": "分别保留实验响应、精确原像与原误差下统计精度的证据边界",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "Se-bypass",
  "kind": "model-result",
  "limitations": "仅对给定实测响应族与原相关带",
  "needle": "68.13781",
  "sources": [
    {
      "artifact": "se671",
      "lineage": "冻结输入、原文定位、数值重放",
      "locator": "/bypass/uniform_upper_bounds_for_rho_band"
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
    "unified-coverage",
    "unified-n06",
    "unified-n07",
    "strong-n01",
    "strong-n07",
    "frozen-alias",
    "Pr-pure-crossover",
    "Se-alias",
    "Se-bypass"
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
    "common",
    "rule",
    "strong",
    "exterior",
    "pr813",
    "se671",
    "external"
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
      "label": "decision-tables.pdf"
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
      "label": "decision-tables.pdf"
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
