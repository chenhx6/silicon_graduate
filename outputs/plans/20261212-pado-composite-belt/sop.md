<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的共用置信带与精度

Contract: pado-composite-belt-20261212 / 1.1.0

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
| reader_question | 原观测和验收数量来自哪里？ |
| metric_ids | injections |
| evidence_ids | question, matrix |
| presentation | 对照唯一原题和实际逐例表 |
| acceptance | injection-total, acceptance-structure |
| depends_on |  |
| owner | Codex |
| inputs | question, matrix, acceptance |
| outputs |  |

### Node science

| Field | Value |
| --- | --- |
| reader_question | 有什么估计以及哪里不能定量？ |
| metric_ids |  |
| evidence_ids | summary, matrix, alias, n07, opponent, se, pr, au, disk, curve, directional, reconciliation, p20-rectangles, fixed-design, spin, pdm, review-data |
| presentation | 覆盖、严格重复、反号及纯控制证据 |
| acceptance | average-comparison, small-positive, attainable-o09, o09-alias, n07-frontier, n07-exclusion, se-pure-check, pr-precision, au-fraction-transfer, arbitrary-copula-disk, all-rho-curve, directional-exclusion, all40-strict, power-p20, fixed-design-replay, spin-power, pdm-coverage-replay, adaptive-undercoverage, science-audit |
| depends_on | input |
| owner | Codex |
| inputs | question, matrix, summary, alias, n07, opponent, se, pr, au, disk, curve, directional, reconciliation, p20-rectangles, fixed-design, spin, pdm, review-data |
| outputs | report, paper, tex-results |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 两份中文文稿可直接核验吗？ |
| metric_ids |  |
| evidence_ids | figure, archive, package |
| presentation | 逐页和复算归档 |
| acceptance | report-figure, report-pdf, report-compilation, report-visual, paper-figure, paper-pdf, paper-compilation, paper-visual |
| depends_on | science |
| owner | Codex |
| inputs | report, paper, tex-results, figure, archive, package |
| outputs | report-pdf, paper-pdf, report-log, paper-log, report-build, paper-build, report-audit, paper-audit |

## Metric definitions

### Metric injections

| Field | Value |
| --- | --- |
| definition | 两原角组两档误差的冻结注入记录 |
| numerator | 全部符合原目标输入的注入 |
| denominator | 每误差档十项 |
| grain | 每原几何、每幅比、每误差档 |
| time_window | 2026-12-12 |
| missing_rule | 原实测与纯控制或缺项另记 |
| unit | 个 |

```json
{
  "artifact": "matrix",
  "pointer": "/injection_cases"
}
```

## Acceptance checks

### Check injection-total

```json
{
  "artifact": "acceptance",
  "id": "injection-total",
  "metric_id": "injections",
  "selector": {
    "prefix": "冻结验收共有 ",
    "suffix": " 个注入"
  },
  "type": "metric"
}
```

### Check acceptance-structure

```json
{
  "artifact": "acceptance",
  "id": "acceptance-structure",
  "type": "render"
}
```

### Check average-comparison

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "tex-results",
  "audit_id": "science-audit",
  "id": "average-comparison",
  "kind": "model-result",
  "limitations": "固定零相关、十个原注入的等权平均；基线使用下界",
  "needle": "36.66999",
  "sources": [
    {
      "artifact": "summary",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/common_by_tier/OP10"
    }
  ],
  "type": "claim"
}
```

### Check small-positive

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "tex-results",
  "audit_id": "science-audit",
  "id": "small-positive",
  "kind": "model-result",
  "limitations": "严格重复下界，保原窗与全部拟合中心",
  "needle": "76.67545",
  "sources": [
    {
      "artifact": "matrix",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/rows/N06_P10/continuous_composite_belt_fixed_rho0_20261212"
    }
  ],
  "type": "claim"
}
```

### Check attainable-o09

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "tex-results",
  "audit_id": "science-audit",
  "id": "attainable-o09",
  "kind": "model-result",
  "limitations": "固定 O09 参考表的期望角长可达上界",
  "needle": "84.80014",
  "sources": [
    {
      "artifact": "summary",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/o09_attainable_expected_angular_size/O09_P10"
    }
  ],
  "type": "claim"
}
```

### Check o09-alias

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "o09-alias",
  "kind": "model-result",
  "limitations": "同均值并共用原观测误差模型",
  "needle": "31.73",
  "sources": [
    {
      "artifact": "alias",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "原 125° 两档 O09 的反号原像"
    }
  ],
  "type": "claim"
}
```

### Check n07-frontier

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "tex-results",
  "audit_id": "science-audit",
  "id": "n07-frontier",
  "kind": "model-result",
  "limitations": "原已声明相关闭段的严格重复下界",
  "needle": "68.2700076",
  "sources": [
    {
      "artifact": "n07",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/strict_repeat_lower/N07"
    }
  ],
  "type": "claim"
}
```

### Check n07-exclusion

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "tex-results",
  "audit_id": "science-audit",
  "id": "n07-exclusion",
  "kind": "model-result",
  "limitations": "原 0.6827 目标及相同的精度窗",
  "needle": "-0.311863548",
  "sources": [
    {
      "artifact": "opponent",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/closed_slabs/0"
    }
  ],
  "type": "claim"
}
```

### Check se-pure-check

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "se-pure-check",
  "kind": "model-result",
  "limitations": "依赖曝光和掩码能否转用",
  "needle": "0.392026",
  "sources": [
    {
      "artifact": "se",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "两控制线角比商的正分母区间"
    }
  ],
  "type": "claim"
}
```

### Check pr-precision

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "pr-precision",
  "kind": "model-result",
  "limitations": "原均值及等权反例；真实逐环曝光仍待核对",
  "needle": "66.80635",
  "sources": [
    {
      "artifact": "pr",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/witnesses/balanced_precision/repeat_precision_bound"
    }
  ],
  "type": "claim"
}
```

### Check au-fraction-transfer

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "au-fraction-transfer",
  "kind": "model-result",
  "limitations": "条件转用，需原同门净峰与曝光",
  "needle": "8.35",
  "sources": [
    {
      "artifact": "au",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/clean_wing_471/transfer_bounds"
    }
  ],
  "type": "claim"
}
```

### Check arbitrary-copula-disk

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "tex-results",
  "audit_id": "science-audit",
  "id": "arbitrary-copula-disk",
  "kind": "model-result",
  "limitations": "是圆盘覆盖下界. 反演集合覆盖可以更高",
  "needle": "43.2025",
  "sources": [
    {
      "artifact": "disk",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/minimum_disk_probability_over_all_normal_marginal_copulas"
    }
  ],
  "type": "claim"
}
```

### Check all-rho-curve

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "all-rho-curve",
  "kind": "model-result",
  "limitations": "原点两侧宽度和严格重复依据不同",
  "needle": "0.13902",
  "sources": [
    {
      "artifact": "curve",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/rows/N06_P20/curve_calibrated/outer_delta"
    }
  ],
  "type": "claim"
}
```

### Check directional-exclusion

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "directional-exclusion",
  "kind": "model-result",
  "limitations": "预定角比尾方向，允许任意高斯边缘联合依赖",
  "needle": "1.96636",
  "sources": [
    {
      "artifact": "directional",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/tier_results/P10/combined_certified_closed_exclusion"
    }
  ],
  "type": "claim"
}
```

### Check all40-strict

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "all40-strict",
  "kind": "model-result",
  "limitations": "原联合高斯零相关工作律下，固定分档读表四档达到严格门",
  "needle": "余下 36 档",
  "sources": [
    {
      "artifact": "reconciliation",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/rows"
    }
  ],
  "type": "claim"
}
```

### Check power-p20

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "power-p20",
  "kind": "model-result",
  "limitations": "原零相关高斯，在两项读数各四舍五入到 0.001 的明确量化律下",
  "needle": "70.3702",
  "sources": [
    {
      "artifact": "p20-rectangles",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/cases/three_decimals/strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check fixed-design-replay

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "same-input-readme",
  "audit_id": "science-audit",
  "id": "fixed-design-replay",
  "kind": "model-result",
  "limitations": "由原几何和误差选表，每档只有一条固定规则",
  "needle": "一个按响应设计分档的预定流程",
  "sources": [
    {
      "artifact": "fixed-design",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "四项原点和 O02、O09 复算"
    }
  ],
  "type": "claim"
}
```

### Check spin-power

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "spin-power",
  "kind": "model-result",
  "limitations": "非负单光子响应权，原误差下 有限的跨自旋验证",
  "needle": "3358 档",
  "sources": [
    {
      "artifact": "spin",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/spin_geometry_blocks"
    }
  ],
  "type": "claim"
}
```

### Check pdm-coverage-replay

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "pdm-coverage-replay",
  "kind": "model-result",
  "limitations": "角密度质量和抽样覆盖分列，模拟不是全域覆盖证书",
  "needle": "各 320 次抽样",
  "sources": [
    {
      "artifact": "pdm",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/rows 中的 O02_P10 与 O02_P20"
    }
  ],
  "type": "claim"
}
```

### Check adaptive-undercoverage

```json
{
  "alternative": "区别条件覆盖、文件化原观测及严格定量验收",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "adaptive-undercoverage",
  "kind": "model-result",
  "limitations": "同一读数按长度切表；定表按固定参考设计",
  "needle": "56.41062",
  "sources": [
    {
      "artifact": "review-data",
      "lineage": "用冻结输入的闭域计算或独立原件定位",
      "locator": "/O09_P20_coverage/shorter_each_reading_upper"
    }
  ],
  "type": "claim"
}
```

### Check report-figure

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "figure",
      "label": "belt-precision.pdf"
    },
    {
      "artifact": "response-figure",
      "label": "point-response.pdf"
    },
    {
      "artifact": "pdm-figure",
      "label": "o02-mapping.pdf"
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
  "pages": 7,
  "type": "pdf"
}
```

### Check report-compilation

```json
{
  "artifact": "report-log",
  "binding_artifact": "report-build",
  "id": "report-compilation",
  "required_text": "Output written on",
  "targets": [
    "report",
    "report-pdf",
    "tex-results",
    "figure",
    "response-figure",
    "pdm-figure",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check report-visual

```json
{
  "artifact": "report-audit",
  "id": "report-visual",
  "pages": 7,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "tex-results",
    "figure",
    "response-figure",
    "pdm-figure"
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
      "label": "belt-precision.pdf"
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
  "pages": 7,
  "type": "pdf"
}
```

### Check paper-compilation

```json
{
  "artifact": "paper-log",
  "binding_artifact": "paper-build",
  "id": "paper-compilation",
  "required_text": "Output written on",
  "targets": [
    "paper",
    "paper-pdf",
    "tex-results",
    "figure",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-visual

```json
{
  "artifact": "paper-audit",
  "id": "paper-visual",
  "pages": 7,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "tex-results",
    "figure"
  ],
  "type": "audit"
}
```

### Check science-audit

```json
{
  "artifact": "science-record",
  "claim_ids": [
    "average-comparison",
    "small-positive",
    "attainable-o09",
    "o09-alias",
    "n07-frontier",
    "n07-exclusion",
    "se-pure-check",
    "pr-precision",
    "au-fraction-transfer",
    "arbitrary-copula-disk",
    "all-rho-curve",
    "directional-exclusion",
    "all40-strict",
    "power-p20",
    "fixed-design-replay",
    "spin-power",
    "pdm-coverage-replay",
    "adaptive-undercoverage"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "tex-results",
    "summary",
    "matrix",
    "report",
    "alias",
    "n07",
    "opponent",
    "se",
    "paper",
    "pr",
    "au",
    "disk",
    "curve",
    "directional",
    "reconciliation",
    "p20-rectangles",
    "same-input-readme",
    "fixed-design",
    "spin",
    "pdm",
    "review-data",
    "question"
  ],
  "type": "audit"
}
```
