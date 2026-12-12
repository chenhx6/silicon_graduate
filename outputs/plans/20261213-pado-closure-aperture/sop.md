<!-- auto-generated from report contract; do not edit -->
# 原 P–ADO 单点的等保留反演与有限孔径检验

Contract: pado-closure-aperture-20261213 / 1.0.0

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
| evidence_ids | scope, original-ledger, halfspin-ledger, experimental-ledger, strict-full-bin, strict-correlated-full-bin, strict-correlated-quad, strict-printed, strict-full-bin-power, lineage, exact-closure, cross-sort, rounded-closure, counting, unique-root-power, unique-root-possible, au-checked, au-display, pr-power, peer, overview, venue |
| presentation | Se 的连续响应和原舍入，O09 的同律，N09 原容差和三核分选 |
| acceptance | se-full-bin, se-full-bin-rho, se-deterministic, se-gate-physics, se-cross-model, count-bound, n09-width, au-efficiency, pr-sign, original-suite, science-check |
| depends_on |  |
| owner | Codex |
| inputs | scope, original-ledger, halfspin-ledger, experimental-ledger, strict-full-bin, strict-correlated-full-bin, strict-correlated-quad, strict-printed, strict-full-bin-power, lineage, exact-closure, cross-sort, rounded-closure, counting, unique-root-power, unique-root-possible, au-checked, au-display, pr-power, peer, overview, venue |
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
  "alternative": "独立高斯的闭格共同通过仍待证明",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-full-bin",
  "kind": "model-result",
  "limitations": "等保留和中心转换系数，独立高斯，原印刷真均值域",
  "needle": "68.70163",
  "sources": [
    {
      "artifact": "strict-full-bin",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "物理真均值格的共同功效对偶"
    },
    {
      "artifact": "strict-full-bin-power",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "原印刷格第一条单态上界"
    }
  ],
  "type": "claim"
}
```

### Check se-full-bin-rho

```json
{
  "alternative": "不改精确原点小相关带正证，独立高斯的全格能力仍未决",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-full-bin-rho",
  "kind": "model-result",
  "limitations": "等保留及中心转换系数，保持原两项高斯边缘，真均值遍历原印刷格",
  "needle": "68.228702",
  "sources": [
    {
      "artifact": "strict-correlated-full-bin",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "固定相关 1/24 的两真态、各竞争态、Hermite 及尾界"
    },
    {
      "artifact": "strict-correlated-quad",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "独立螺旋度复算及定积分区间"
    }
  ],
  "type": "claim"
}
```

### Check se-deterministic

```json
{
  "alternative": "移出原真均值需独立验收",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-deterministic",
  "kind": "model-result",
  "limitations": "原精确真均值的全部生成态，固定拟合度量及样本相关绝对值至多 1/128",
  "needle": "70.09274",
  "sources": [
    {
      "artifact": "strict-printed",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "global_coverage_lower 与 per_origin_generator_strict_lower"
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
  "alternative": "逐环实际翼窗曝光仍未得到",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "au-efficiency",
  "kind": "model-result",
  "limitations": "条件固定有限场孔径、全取向、原边缘误差任意共同高斯相关",
  "needle": "40.35",
  "sources": [
    {
      "artifact": "au-checked",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "有限孔径清洁翼窗原误差对手"
    },
    {
      "artifact": "au-display",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "实验符合门与峰宽响应可达性"
    }
  ],
  "type": "claim"
}
```

### Check pr-sign

```json
{
  "alternative": "任意正对权时允许异号同点",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "pr-sign",
  "kind": "model-result",
  "limitations": "候选有效伙伴分布、原几何、全宽度及名义曝光约束",
  "needle": "74.75074",
  "sources": [
    {
      "artifact": "pr-power",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "wide_mask_candidate 及完整真均值印刷格功效"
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
    "se-full-bin-rho",
    "se-deterministic",
    "se-gate-physics",
    "se-cross-model",
    "count-bound",
    "n09-width",
    "au-efficiency",
    "pr-sign",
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
    "strict-correlated-full-bin",
    "strict-correlated-quad",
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
  "pages": 6,
  "type": "pdf"
}
```

### Check report-visual-check

```json
{
  "artifact": "report-visual",
  "id": "report-visual-check",
  "pages": 6,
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
