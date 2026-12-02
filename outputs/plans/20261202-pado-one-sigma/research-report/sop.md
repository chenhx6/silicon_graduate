<!-- auto-generated from report contract; do not edit -->
# P–ADO 单点混合比研究报告

Contract: pado-one-sigma-report / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| section-1 | - | 怎样从结果表读出混合比 | research, write, audit |
| section-2 | - | 由辐射模型找出全部中心解 | research, write, audit |
| section-3 | - | 给一维参数构造不确定度 | research, write, audit |
| section-4 | - | 真值测试与重复观测 | research, write, audit |
| section-5 | - | 三核实测点能提供什么判断 | research, write, audit |
| section-6 | - | 角组可以消掉取向，但精度仍由观测决定 | research, write, audit |
| section-7 | - | 完整实验清单与可复算边界 | research, write, audit |
| section-8 | - | 数值复核和使用条件 | research, write, audit |

## Execution contracts

### Node research

| Field | Value |
| --- | --- |
| reader_question | 一个观测点能支持哪些分支？ |
| metric_ids |  |
| evidence_ids |  |
| presentation | 真值、重复覆盖、公开谱线和证书 |
| acceptance | artifact.data, artifact.repeats, artifact.enclosures |
| depends_on |  |
| owner | P–ADO 研究总控 |
| inputs | code, certificate-code, experiment, geometry, response-code |
| outputs | data, repeats, metrics, calibration, enclosures, witnesses, geometry-response |

### Node write

| Field | Value |
| --- | --- |
| reader_question | 误差与相位怎样呈现？ |
| metric_ids | injections, pr-center, pdm-hit |
| evidence_ids |  |
| presentation | 文稿、图表和范围 |
| acceptance | body-headings, figures, numeric-injections, numeric-pr-center, numeric-pdm-hit |
| depends_on | research |
| owner | P–ADO 研究总控 |
| inputs | data, metrics, render-code, exact-roots |
| outputs | tex, references, numbers, rows, readback, figure-1, figure-2, figure-3, figure-4, figure-5 |

### Node build

| Field | Value |
| --- | --- |
| reader_question | 最终排版的图表和正文是否能使用？ |
| metric_ids |  |
| evidence_ids |  |
| presentation | PDF、页图、回执 |
| acceptance | bound-build, pages, page-audit |
| depends_on | write |
| owner | P–ADO 研究总控 |
| inputs | tex, references, rows, figure-1, figure-2, figure-3, figure-4, figure-5 |
| outputs | build, visual, pdf, log |

### Node audit

| Field | Value |
| --- | --- |
| reader_question | 现在的主张由哪一项证据支持？ |
| metric_ids |  |
| evidence_ids |  |
| presentation | 真实实验边界与独立复核 |
| acceptance | science-audit, coverage-theorem, weak-alignment-counterexample, experiment-boundary, fourth-rank |
| depends_on | build |
| owner | P–ADO 研究总控 |
| inputs | tex, pdf, data, repeats, coverage-audit, reviews |
| outputs | science |

## Metric definitions

### Metric injections

| Field | Value |
| --- | --- |
| definition | Ninjections |
| numerator | 按数据文件读取 |
| denominator | 1 |
| grain | 每个固定方法及输入 |
| time_window | 本次续研 |
| missing_rule | 有缺值即失败 |
| unit | 1 |

```json
{
  "artifact": "metrics",
  "pointer": "/deterministic/injections"
}
```

### Metric pr-center

| Field | Value |
| --- | --- |
| definition | PrFit |
| numerator | 按数据文件读取 |
| denominator | 1 |
| grain | 每个固定方法及输入 |
| time_window | 本次续研 |
| missing_rule | 有缺值即失败 |
| unit | 1 |

```json
{
  "artifact": "metrics",
  "pointer": "/selected_cases/L22_747p3/best_fits/0/delta"
}
```

### Metric pdm-hit

| Field | Value |
| --- | --- |
| definition | NPdmGood |
| numerator | 按数据文件读取 |
| denominator | 1 |
| grain | 每个固定方法及输入 |
| time_window | 本次续研 |
| missing_rule | 有缺值即失败 |
| unit | 1 |

```json
{
  "artifact": "metrics",
  "pointer": "/deterministic/truth_included/pdm"
}
```

## Acceptance checks

### Check numeric-injections

```json
{
  "artifact": "readback",
  "id": "numeric-injections",
  "metric_id": "injections",
  "selector": {
    "prefix": "`Ninjections` = ",
    "suffix": " [1]"
  },
  "type": "metric"
}
```

### Check numeric-pr-center

```json
{
  "artifact": "readback",
  "id": "numeric-pr-center",
  "metric_id": "pr-center",
  "selector": {
    "prefix": "`PrFit` = ",
    "suffix": " [1]"
  },
  "type": "metric"
}
```

### Check numeric-pdm-hit

```json
{
  "artifact": "readback",
  "id": "numeric-pdm-hit",
  "metric_id": "pdm-hit",
  "selector": {
    "prefix": "`NPdmGood` = ",
    "suffix": " [1]"
  },
  "type": "metric"
}
```

### Check coverage-theorem

```json
{
  "alternative": "失配、未知联合误差、不同角组和未决数值单元均需另查",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "coverage-theorem",
  "kind": "model-result",
  "limitations": "声称在声明的响应、几何、误差或模拟下成立",
  "needle": "c_2=1.3291704204",
  "sources": [
    {
      "artifact": "calibration",
      "lineage": "当前数学推导",
      "locator": "directional_cut 与独立标准正态积分"
    },
    {
      "artifact": "preprint-statistics",
      "lineage": "接受域反演的既有统计框架",
      "locator": "§II.B"
    }
  ],
  "type": "claim"
}
```

### Check weak-alignment-counterexample

```json
{
  "alternative": "失配、未知联合误差、不同角组和未决数值单元均需另查",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "weak-alignment-counterexample",
  "kind": "model-result",
  "limitations": "声称在声明的响应、几何、误差或模拟下成立",
  "needle": "18\\,523",
  "sources": [
    {
      "artifact": "coverage-audit",
      "lineage": "独立数值实现",
      "locator": "连续曲线上下界与第二个随机种子"
    },
    {
      "artifact": "repeats",
      "lineage": "原模拟",
      "locator": "N02_P10_s3"
    }
  ],
  "type": "claim"
}
```

### Check experiment-boundary

```json
{
  "alternative": "失配、未知联合误差、不同角组和未决数值单元均需另查",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "experiment-boundary",
  "kind": "task-inference",
  "limitations": "声称在声明的响应、几何、误差或模拟下成立",
  "needle": "30.67",
  "sources": [
    {
      "artifact": "experiment",
      "lineage": "Biswas 主文与补件",
      "locator": "B26_812p8 原刊边缘误差与线身份"
    },
    {
      "artifact": "witnesses",
      "lineage": "当前响应模型",
      "locator": "Pr 的同支拟合和反向见证"
    },
    {
      "artifact": "enclosures",
      "lineage": "当前响应模型",
      "locator": "外包络和接缝"
    }
  ],
  "type": "claim"
}
```

### Check fourth-rank

```json
{
  "alternative": "失配、未知联合误差、不同角组和未决数值单元均需另查",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "fourth-rank",
  "kind": "model-result",
  "limitations": "声称在声明的响应、几何、误差或模拟下成立",
  "needle": "2\\sqrt{10}",
  "sources": [
    {
      "artifact": "geometry",
      "lineage": "冻结的辐射响应和独立角动量计算",
      "locator": "special_angles_degrees 与 contrast_examples"
    }
  ],
  "type": "claim"
}
```

### Check body-headings

```json
{
  "artifact": "readback",
  "headings": [
    "怎样从结果表读出混合比",
    "由辐射模型找出全部中心解",
    "给一维参数构造不确定度",
    "真值测试与重复观测",
    "三核实测点能提供什么判断",
    "角组可以消掉取向，但精度仍由观测决定",
    "完整实验清单与可复算边界",
    "数值复核和使用条件"
  ],
  "id": "body-headings",
  "type": "headings"
}
```

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "coverage-theorem",
    "weak-alignment-counterexample",
    "experiment-boundary",
    "fourth-rank"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "calibration",
    "coverage-audit",
    "data",
    "enclosures",
    "experiment",
    "geometry",
    "pdf",
    "preprint-statistics",
    "repeats",
    "reviews",
    "tex",
    "witnesses"
  ],
  "type": "audit"
}
```

### Check bound-build

```json
{
  "artifact": "log",
  "binding_artifact": "build",
  "id": "bound-build",
  "required_text": "Output written on",
  "targets": [
    "tex",
    "pdf",
    "log",
    "references",
    "numbers",
    "rows",
    "visual-style",
    "figure-1",
    "figure-2",
    "figure-3",
    "figure-4",
    "figure-5"
  ],
  "type": "build-log"
}
```

### Check pages

```json
{
  "artifact": "pdf",
  "id": "pages",
  "pages": 9,
  "type": "pdf"
}
```

### Check page-audit

```json
{
  "artifact": "visual",
  "id": "page-audit",
  "pages": 9,
  "scope": "visual",
  "targets": [
    "pdf"
  ],
  "type": "audit"
}
```

### Check figures

```json
{
  "artifact": "readback",
  "figures": [
    {
      "artifact": "figure-1",
      "label": "图 1"
    },
    {
      "artifact": "figure-2",
      "label": "图 2"
    },
    {
      "artifact": "figure-3",
      "label": "图 3"
    },
    {
      "artifact": "figure-4",
      "label": "图 4"
    },
    {
      "artifact": "figure-5",
      "label": "图 5"
    }
  ],
  "id": "figures",
  "type": "references"
}
```
