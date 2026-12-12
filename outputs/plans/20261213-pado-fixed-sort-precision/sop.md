<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 固定产额、计数单位和同响应精度

Contract: pado-fixed-sort-precision-20261213 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence-section | - | 证据与逐行复算 | evidence |
| delivery-section | - | PDF 与 LaTeX | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 给定原始观测和误差，哪些幅比精度可以核证？ |
| metric_ids |  |
| evidence_ids | scope, original40, O09, half40, experiment, se58, se59, se60, origin60, same-means, same-exposure, au, overview, cap60-correlation, random-calibration, count-law, provenance, gate1045, gate1177, response-union, gate-mark-family, se-mixture, se-window-check, au-seven-alias, o09-frontier, se-directions, se-fit-refine, se-positive-cont, se-positive-round, se-positive-small-rho, se-target-union, pr-vector, pr-power |
| presentation | 原 O09 同律、Se 固定真窗及相同观测、Au 七门及原误差 |
| acceptance | cap60, shared-ten, shared-response, O09-fold, au-seven, suite, science-check, upstream-gates, gate-combination, mixed-response, se-window-original, au-exact-alias, o09-frontier-claim, fixed-original-precision, small-rho, se-counting-unit, pr-two-rival |
| depends_on |  |
| owner | Codex |
| inputs | scope, original40, O09, half40, experiment, se58, se59, se60, origin60, same-means, same-exposure, au, overview, cap60-correlation, random-calibration, count-law, provenance, gate1045, gate1177, response-union, gate-mark-family, se-mixture, se-window-check, au-seven-alias, o09-frontier, se-directions, se-fit-refine, se-positive-cont, se-positive-round, se-positive-small-rho, se-target-union, pr-vector, pr-power |
| outputs | report-source, paper-source, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 图文报告和独立作者稿能否检查和重放？ |
| metric_ids |  |
| evidence_ids | report-figure, paper-figure, paper-aux, fixed-sort-figure |
| presentation | 中文 PDF、可编译源码和实际页图 |
| acceptance | report-pdf-check, report-visual-check, report-build-check, paper-pdf-check, paper-visual-check, paper-build-check |
| depends_on | evidence |
| owner | Codex |
| inputs | report-source, paper-source, report-figure, paper-figure, paper-aux, fixed-sort-figure |
| outputs | report-pdf, paper-pdf, report-log, paper-log, report-build, paper-build, report-visual, paper-visual, paper-package |

## Metric definitions

## Acceptance checks

### Check cap60

```json
{
  "alternative": "有原误差的随机纯控制另核",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "cap60",
  "kind": "model-result",
  "limitations": "四纯控真窗、清洁候选曝光族及原独立连续高斯工作律",
  "needle": "68.27005924",
  "sources": [
    {
      "artifact": "se60",
      "lineage": "原题固定输入及原归档计算",
      "locator": "coverage_lower / strict_repeat_lower"
    },
    {
      "artifact": "origin60",
      "lineage": "原题固定输入及原归档计算",
      "locator": "outer_delta_t"
    },
    {
      "artifact": "se59",
      "lineage": "原题固定输入及原归档计算",
      "locator": "coverage_lower"
    },
    {
      "artifact": "se58",
      "lineage": "原题固定输入及原归档计算",
      "locator": "rounded_observation"
    },
    {
      "artifact": "cap60-correlation",
      "lineage": "同一连续表的相关正态有向复算",
      "locator": "rho_band / coverage_lower / strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check shared-ten

```json
{
  "alternative": "四固定真窗排除此见证",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "shared-ten",
  "kind": "model-result",
  "limitations": "时变曝光候选，物理均值相同，共同加性误差时等分布",
  "needle": "9.01094",
  "sources": [
    {
      "artifact": "same-means",
      "lineage": "原题固定输入及原归档计算",
      "locator": "cases[1] / common_predicted_pooled_ordered_P_R"
    },
    {
      "artifact": "random-calibration",
      "lineage": "独立的有向 Bernstein 闭区间排除",
      "locator": "outer.global_delta_outer_open"
    },
    {
      "artifact": "provenance",
      "lineage": "出版社、SCOAP³、DAE 以及装置原件",
      "locator": "原刊门及公开原件访问清单"
    }
  ],
  "type": "claim"
}
```

### Check shared-response

```json
{
  "alternative": "实际分选未核定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "shared-response",
  "kind": "model-result",
  "limitations": "同一固定曝光及纯控取向，目标两项采用共同误差律",
  "needle": "40.03908",
  "sources": [
    {
      "artifact": "same-exposure",
      "lineage": "原题固定输入及原归档计算",
      "locator": "cases[1] / necessary_relative_halfwidth_lower"
    }
  ],
  "type": "claim"
}
```

### Check O09-fold

```json
{
  "alternative": "已知独立绝对产额是不同输入",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "O09-fold",
  "kind": "model-result",
  "limitations": "固定几何、全取向和原两档边缘误差；概率结论依共同加性律或声明的清洁泊松构造",
  "needle": "96.15",
  "sources": [
    {
      "artifact": "O09",
      "lineage": "原题固定输入及原归档计算",
      "locator": "negative_root_at_analytic_generator_mean / roots_at_frozen_y"
    },
    {
      "artifact": "count-law",
      "lineage": "冻结辐射核和独立计数推导",
      "locator": "O09_rival_over_truth_yield_if_matching_effective_exposures"
    }
  ],
  "type": "claim"
}
```

### Check au-seven

```json
{
  "alternative": "图窗尺度、馈入及实际各门净峰未核",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "au-seven",
  "kind": "model-result",
  "limitations": "七门候选清洁路径、固定权族、原误差和同一高斯相关",
  "needle": "57.4876",
  "sources": [
    {
      "artifact": "au",
      "lineage": "原题固定输入及原归档计算",
      "locator": "display_stress_and_equal_transfer / original_strict_precision_upper"
    }
  ],
  "type": "claim"
}
```

### Check suite

```json
{
  "alternative": "逐例响应和联合误差条件保留",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "suite",
  "kind": "model-result",
  "limitations": "原整数和补充半整数网格与三核原记录分别审核",
  "needle": "其余 36 档",
  "sources": [
    {
      "artifact": "original40",
      "lineage": "原题固定输入及原归档计算",
      "locator": "all frozen 40 cases"
    },
    {
      "artifact": "half40",
      "lineage": "原题固定输入及原归档计算",
      "locator": "40 supplementary cases"
    },
    {
      "artifact": "experiment",
      "lineage": "原题固定输入及原归档计算",
      "locator": "25 line identities"
    }
  ],
  "type": "claim"
}
```

### Check science-check

```json
{
  "artifact": "science",
  "claim_ids": [
    "cap60",
    "shared-ten",
    "shared-response",
    "O09-fold",
    "au-seven",
    "suite",
    "upstream-gates",
    "gate-combination",
    "mixed-response",
    "se-window-original",
    "au-exact-alias",
    "o09-frontier-claim",
    "fixed-original-precision",
    "small-rho",
    "se-counting-unit",
    "pr-two-rival"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "scope",
    "original40",
    "O09",
    "half40",
    "experiment",
    "se58",
    "se59",
    "se60",
    "origin60",
    "same-means",
    "same-exposure",
    "au",
    "overview",
    "report-source",
    "paper-source",
    "cap60-correlation",
    "random-calibration",
    "count-law",
    "provenance",
    "gate1045",
    "gate1177",
    "response-union",
    "gate-mark-family",
    "se-mixture",
    "se-window-check",
    "au-seven-alias",
    "o09-frontier",
    "se-directions",
    "se-fit-refine",
    "se-positive-cont",
    "se-positive-round",
    "se-positive-small-rho",
    "se-target-union",
    "pr-vector",
    "pr-power"
  ],
  "type": "audit"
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

### Check report-visual-check

```json
{
  "artifact": "report-visual",
  "id": "report-visual-check",
  "pages": 10,
  "scope": "visual",
  "targets": [
    "report-source",
    "report-pdf",
    "report-figure",
    "fixed-sort-figure"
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
    "report-source",
    "report-pdf",
    "report-figure",
    "report-log",
    "fixed-sort-figure"
  ],
  "type": "build-log"
}
```

### Check paper-pdf-check

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pdf-check",
  "pages": 7,
  "type": "pdf"
}
```

### Check paper-visual-check

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-check",
  "pages": 7,
  "scope": "visual",
  "targets": [
    "paper-source",
    "paper-pdf",
    "paper-figure",
    "paper-aux",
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
    "paper-source",
    "paper-pdf",
    "paper-figure",
    "paper-aux",
    "paper-package",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check upstream-gates

```json
{
  "alternative": "实际伴随窗及尺度仍待原分选核对",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "upstream-gates",
  "kind": "model-result",
  "limitations": "候选槽位、各臂归一及已知门，使用不固定的母态取向",
  "needle": "69.59429",
  "sources": [
    {
      "artifact": "gate1045",
      "lineage": "原件和定向模型复核",
      "locator": "strict_certificates.continuous"
    },
    {
      "artifact": "gate1177",
      "lineage": "原件和定向模型复核",
      "locator": "r_lower_for_all_projective_amplitudes"
    }
  ],
  "type": "claim"
}
```

### Check gate-combination

```json
{
  "alternative": "其余门与旧读数未核",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "gate-combination",
  "kind": "model-result",
  "limitations": "确定的上游等臂与下游固定真窗候选，逐态高斯相关绝对值至多 1/64",
  "needle": "68.27218689",
  "sources": [
    {
      "artifact": "response-union",
      "lineage": "原件和定向模型复核",
      "locator": "uniform_coverage_lower"
    },
    {
      "artifact": "gate-mark-family",
      "lineage": "原件和定向模型复核",
      "locator": "downstream_mark_probability_strict_lower"
    }
  ],
  "type": "claim"
}
```

### Check mixed-response

```json
{
  "alternative": "其他原门、配对权、增益及数据律需另证",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "mixed-response",
  "kind": "model-result",
  "limitations": "保留原刊两位小数及原误差，候选清洁分量分别相加",
  "needle": "-2.205,-1.432",
  "sources": [
    {
      "artifact": "se-mixture",
      "lineage": "冻结研究、独立工作流计算和原件",
      "locator": "unknown_correlation_rounded; same_common_equal_exposure_aliases"
    }
  ],
  "type": "claim"
}
```

### Check se-window-original

```json
{
  "alternative": "不能外推成 Se 目标的污染比例",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-window-original",
  "kind": "model-result",
  "limitations": "同次 Kr 展示峰、假设窗口和两个本底口径",
  "needle": "25\\% 到 26\\%",
  "sources": [
    {
      "artifact": "se-window-check",
      "lineage": "冻结研究、独立工作流计算和原件",
      "locator": "extracts/window-traces.json; same-campaign source files"
    }
  ],
  "type": "claim"
}
```

### Check au-exact-alias

```json
{
  "alternative": "真实窗、馈入和联合作用待验证",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "au-exact-alias",
  "kind": "model-result",
  "limitations": "候选有序相干级联，对交换探测器保留率相同，且共同加性误差律",
  "needle": "-0.303",
  "sources": [
    {
      "artifact": "au-seven-alias",
      "lineage": "冻结研究、独立工作流计算和原件",
      "locator": "states; common_display_checks"
    }
  ],
  "type": "claim"
}
```

### Check o09-frontier-claim

```json
{
  "alternative": "全域和逐次全局中心条件不同",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "o09-frontier-claim",
  "kind": "model-result",
  "limitations": "原两档共同独立高斯，达到上界只在四个固定态上验证",
  "needle": "15.8357",
  "sources": [
    {
      "artifact": "o09-frontier",
      "lineage": "冻结研究、独立工作流计算和原件",
      "locator": "tiers; fraction_width_breakpoints_g0_to_g3_enclosures"
    }
  ],
  "type": "claim"
}
```

### Check fixed-original-precision

```json
{
  "alternative": "实际原配对和联合误差尚待核对",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "fixed-original-precision",
  "kind": "model-result",
  "limitations": "固定三门产额、两项 0.03 独立高斯及原两位小数。逐原点态严格成功与全域覆盖分别核证。",
  "needle": "69.62039",
  "sources": [
    {
      "artifact": "se-positive-round",
      "lineage": "原刊或冻结计算有向证明",
      "locator": "strict_repeat; uniform_coverage_lower; nominal_readout_rows"
    },
    {
      "artifact": "se-positive-cont",
      "lineage": "原刊或冻结计算有向证明",
      "locator": "strict_repeat; uniform_coverage_lower"
    },
    {
      "artifact": "se-fit-refine",
      "lineage": "原刊或冻结计算有向证明",
      "locator": "interval and leaves"
    }
  ],
  "type": "claim"
}
```

### Check small-rho

```json
{
  "alternative": "原两位小数通过条件仍为独立高斯",
  "artifact": "paper-source",
  "audit_id": "science-check",
  "id": "small-rho",
  "kind": "model-result",
  "limitations": "连续小相关带原误差，无改变取向域；全相关静态外包与之不同",
  "needle": "70.67072",
  "sources": [
    {
      "artifact": "se-positive-small-rho",
      "lineage": "原刊或冻结计算有向证明",
      "locator": "correlation_band"
    },
    {
      "artifact": "se-directions",
      "lineage": "原刊或冻结计算有向证明",
      "locator": "rounded_gaussian_any"
    }
  ],
  "type": "claim"
}
```

### Check se-counting-unit

```json
{
  "alternative": "实际原排序的窗口与采集权仍需核定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-counting-unit",
  "kind": "model-result",
  "limitations": "有限槽孔径，按同一目标击中取并集；精度上界需共同误差律",
  "needle": "-1.18,-0.92",
  "sources": [
    {
      "artifact": "se-target-union",
      "lineage": "原刊或冻结计算有向证明",
      "locator": "cases; direction_resolved_triple_checks"
    }
  ],
  "type": "claim"
}
```

### Check pr-two-rival

```json
{
  "alternative": "逐线真实 ADO 门和联合误差待核",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "pr-two-rival",
  "kind": "model-result",
  "limitations": "候选清洁门及维持两项原误差；图线的二次曲线证据假设固定绘图响应",
  "needle": "39.09596",
  "sources": [
    {
      "artifact": "pr-power",
      "lineage": "原刊或冻结计算有向证明",
      "locator": "747p3.two_rival_bound; 813p2.two_rival_bound"
    },
    {
      "artifact": "pr-vector",
      "lineage": "原刊或冻结计算有向证明",
      "locator": "panels; far_angle_moment_diagnostic"
    }
  ],
  "type": "claim"
}
```
