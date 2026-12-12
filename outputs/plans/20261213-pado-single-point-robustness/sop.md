<!-- auto-generated from report contract; do not edit -->
# 从一个 P–ADO 实验点估计有符号混合比

Contract: pado-single-point-robustness-20261213 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence-section | - | 证据与逐行复算 | evidence |
| delivery-section | - | PDF 与 LaTeX | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 在原点、原角组和原误差下，哪些幅比和精度可以核证？ |
| metric_ids |  |
| evidence_ids | scope, original-ledger, halfspin-ledger, experimental-ledger, strict-full-bin, strict-printed, strict-full-bin-power, lineage, exact-closure, cross-sort, rounded-closure, counting, unique-root-power, unique-root-possible, au-checked, au-display, pr-power, peer, overview, venue |
| presentation | Se 的连续响应和原舍入，O09 的同律，N09 原容差和三核分选 |
| acceptance | se-full-bin, se-deterministic, se-gate-physics, se-cross-model, count-bound, n09-width, au-efficiency, original-suite, science-check |
| depends_on |  |
| owner | Codex |
| inputs | scope, original-ledger, halfspin-ledger, experimental-ledger, strict-full-bin, strict-printed, strict-full-bin-power, lineage, exact-closure, cross-sort, rounded-closure, counting, unique-root-power, unique-root-possible, au-checked, au-display, pr-power, peer, overview, venue |
| outputs | report-source, paper-source, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 研究报告与期刊作者稿是否可独立阅读及复算？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 图文报告、期刊作者稿和独立编译源码 |
| acceptance | report-pdf-check, report-visual-check, report-build-check, paper-pdf-check, paper-visual-check, paper-build-check |
| depends_on | evidence |
| owner | Codex |
| inputs | report-source, report-figure, retention-figure, paper-source, paper-figure, paper-numbers, acceptance |
| outputs | report-pdf, paper-pdf, paper-package, report-build, report-visual, paper-build, paper-visual, sop |

## Metric definitions

## Acceptance checks

### Check se-full-bin

```json
{
  "alternative": "实际 P 与角比采用的窗、共分母和误差相关须核定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-full-bin",
  "kind": "model-result",
  "limitations": "候选三门、共同分母、闭产额盒，绝对相关至多 1/128",
  "needle": "68.40017",
  "sources": [
    {
      "artifact": "strict-full-bin",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "full_printed_true_mean_bin_strict_repeat_lower 与 global_coverage_lower"
    },
    {
      "artifact": "strict-full-bin-power",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "576 个闭真均值盒上的最不利概率"
    }
  ],
  "type": "claim"
}
```

### Check se-deterministic

```json
{
  "alternative": "移出精确真均值需用独立验证过的整格表",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-deterministic",
  "kind": "model-result",
  "limitations": "严格重复对原精确均值的全部生成态，相关绝对值至多 1/32",
  "needle": "70.46547",
  "sources": [
    {
      "artifact": "strict-printed",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "strict_repeat_at_original_mean 与 origin"
    }
  ],
  "type": "claim"
}
```

### Check se-gate-physics

```json
{
  "alternative": "逐窗有效保留率可不同，方向等权不固定这些标量",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-gate-physics",
  "kind": "model-result",
  "limitations": "共同清洁母样本，先发支互斥且逐窗计对",
  "needle": "至少为 0.49970",
  "sources": [
    {
      "artifact": "lineage",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "se_clean_cascade_necessary_condition"
    }
  ],
  "type": "claim"
}
```

### Check se-cross-model

```json
{
  "alternative": "原计量响应未能在公开数据中区分两个候选",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-cross-model",
  "kind": "model-result",
  "limitations": "不同逐窗响应、共同固定加性误差，采用全离散高斯和非负剩余侧馈",
  "needle": "两个先发窗的有效保留取末端窗的 16 倍时",
  "sources": [
    {
      "artifact": "exact-closure",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "outer_delta_t_target_t_feeder"
    },
    {
      "artifact": "cross-sort",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "equal_retention 与 different_retention"
    },
    {
      "artifact": "rounded-closure",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "闭观测格投影和正态边缘覆盖"
    }
  ],
  "type": "claim"
}
```

### Check count-bound

```json
{
  "alternative": "其他计数结构需用原计数律核定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "count-bound",
  "kind": "model-result",
  "limitations": "规定分臂远端计数模型、原冻结两误差档和两位小数",
  "needle": "31.73572",
  "sources": [
    {
      "artifact": "counting",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "cases/O09 与 O10：不同权重下的总变差及精确计数构造"
    }
  ],
  "type": "claim"
}
```

### Check n09-width

```json
{
  "alternative": "局部线性尺度不能代替全域核验",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "n09-width",
  "kind": "model-result",
  "limitations": "原 N09 P10、连续原误差、零相关",
  "needle": "半宽 1.4375",
  "sources": [
    {
      "artifact": "unique-root-power",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "upper_bounds：各容差高斯对偶上界"
    },
    {
      "artifact": "unique-root-possible",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "coverage_lower、strict_repeat_probability_lower"
    }
  ],
  "type": "claim"
}
```

### Check au-efficiency

```json
{
  "alternative": "实际角对、因式分解和翼窗曝光不可由公开图唯一确定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "au-efficiency",
  "kind": "model-result",
  "limitations": "旧两固定掩码与完整块的平场准入条件",
  "needle": "8.18--8.22",
  "sources": [
    {
      "artifact": "au-checked",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "clean wing and block ratio certificates"
    },
    {
      "artifact": "au-display",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "翼窗控制峰因积分选择产生的范围"
    }
  ],
  "type": "claim"
}
```

### Check original-suite

```json
{
  "alternative": "同一冻结注入无法利用额外信息改变物理同点",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "original-suite",
  "kind": "model-result",
  "limitations": "原冻结角组、误差、可量化判据及逐线声明响应",
  "needle": "四档可达、三十六档排除",
  "sources": [
    {
      "artifact": "original-ledger",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "原 40 档逐例判定"
    },
    {
      "artifact": "halfspin-ledger",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "补充 40 档逐例判定"
    },
    {
      "artifact": "experimental-ledger",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "25 条原谱与控制对账"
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
    "se-full-bin",
    "se-deterministic",
    "se-gate-physics",
    "se-cross-model",
    "count-bound",
    "n09-width",
    "au-efficiency",
    "original-suite"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "scope",
    "original-ledger",
    "halfspin-ledger",
    "experimental-ledger",
    "strict-full-bin",
    "strict-printed",
    "strict-full-bin-power",
    "lineage",
    "exact-closure",
    "cross-sort",
    "rounded-closure",
    "counting",
    "unique-root-power",
    "unique-root-possible",
    "au-checked",
    "au-display",
    "pr-power",
    "peer",
    "overview",
    "venue",
    "report-source",
    "paper-source"
  ],
  "type": "audit"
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

### Check report-visual-check

```json
{
  "artifact": "report-visual",
  "id": "report-visual-check",
  "pages": 5,
  "scope": "visual",
  "targets": [
    "report-source",
    "report-pdf",
    "report-figure",
    "retention-figure"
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
    "retention-figure",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check paper-pdf-check

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pdf-check",
  "pages": 8,
  "type": "pdf"
}
```

### Check paper-visual-check

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-check",
  "pages": 8,
  "scope": "visual",
  "targets": [
    "paper-source",
    "paper-pdf",
    "paper-figure",
    "paper-numbers",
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
    "paper-numbers",
    "paper-package",
    "paper-log"
  ],
  "type": "build-log"
}
```
