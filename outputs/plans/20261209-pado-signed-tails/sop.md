<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的有符号尾部及可达精度

Contract: pado-signed-confidence-tails / 1.2.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| s1 | - | 固定原任务与输入 | claim-review |
| s2 | - | 证明、构造与实验回链 | claim-review |
| s3 | - | LaTeX、图表和重放 | claim-review |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 哪些原注入仍属固定验收范围？ |
| metric_ids | frozen |
| evidence_ids | definition, matrix, dufour, count-law, se-fifteen-percent, se-centered, aliases, tails, projection, repeat-bound, shared, spins, pr, au-archive |
| presentation | 冻结逐例矩阵、中文 LaTeX 与版本化核验 |
| acceptance | count-frozen |
| depends_on |  |
| owner | Codex integrator |
| inputs | definition, matrix, dufour, count-law, se-fifteen-percent, se-centered, aliases, tails, projection, repeat-bound, shared, spins, pr, au-archive |
| outputs |  |

### Node claim-review

| Field | Value |
| --- | --- |
| reader_question | 原输入的精度能到哪里？ |
| metric_ids |  |
| evidence_ids | definition, matrix, dufour, count-law, se-fifteen-percent, se-centered, aliases, tails, projection, repeat-bound, shared, spins, pr, au-archive |
| presentation | 冻结逐例矩阵、中文 LaTeX 与版本化核验 |
| acceptance | overlap-control, se-15-width, se-20-width, alias, pure-tail, copula-tail, direction, repeated-upper, repeated-lower, se-sensitivity, spin-pass, pr, au, science-check |
| depends_on | evidence |
| owner | Codex integrator |
| inputs | definition, matrix, dufour, count-law, se-fifteen-percent, se-centered, aliases, tails, projection, repeat-bound, shared, spins, pr, au-archive |
| outputs | report, paper, tails-fig, rates-fig, prior-groups, prior-fit, prior-study, science, view |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 中文版报告、论文及复算能否独立检查？ |
| metric_ids |  |
| evidence_ids | report, paper, manifest |
| presentation | 冻结逐例矩阵、中文 LaTeX 与版本化核验 |
| acceptance | report-references, report-pdf-check, report-compiled, report-visual-check, paper-references, paper-pdf-check, paper-compiled, paper-visual-check |
| depends_on | claim-review |
| owner | Codex integrator |
| inputs | report, paper, manifest |
| outputs | zip, report-pdf, report-log, report-audit, report-build, paper-pdf, paper-log, paper-audit, paper-build |

## Metric definitions

### Metric frozen

| Field | Value |
| --- | --- |
| definition | 冻结的原 P–ADO 注入数 |
| numerator | 原注入数 |
| denominator | 原冻结全表 |
| grain | 每一几何、误差档、真值组合 |
| time_window | 2026-12-09 核验 |
| missing_rule | 不得排除原行 |
| unit | 项 |

```json
{
  "artifact": "matrix",
  "pointer": "/original_scope/injected_truth"
}
```

## Acceptance checks

### Check overlap-control

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "overlap-control",
  "kind": "model-result",
  "limitations": "合成共享泊松计数与原一阶误差，保持边缘计数率。",
  "needle": "64.7521",
  "sources": [
    {
      "artifact": "count-law",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "cases/P20/equal_weight_two_branch_correct_probability_upper"
    }
  ],
  "type": "claim"
}
```

### Check se-15-width

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se-15-width",
  "kind": "model-result",
  "limitations": "逐次两侧及预设真值窗统一缩至 15%，原名义响应。",
  "needle": "68.5127",
  "sources": [
    {
      "artifact": "se-fifteen-percent",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "worst_normal_marginal_dependence_power_lower"
    }
  ],
  "type": "claim"
}
```

### Check se-20-width

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "se-20-width",
  "kind": "model-result",
  "limitations": "逐次两侧及预设真值窗合取，原名义响应。",
  "needle": "88.6474",
  "sources": [
    {
      "artifact": "se-centered",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "worst_normal_marginal_dependence_power_lower"
    }
  ],
  "type": "claim"
}
```

### Check alias

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "alias",
  "kind": "model-result",
  "limitations": "共同误差律，根来自原理想响应。",
  "needle": "-0.464357969",
  "sources": [
    {
      "artifact": "aliases",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "finite_aliases/O09"
    }
  ],
  "type": "claim"
}
```

### Check pure-tail

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "pure-tail",
  "kind": "model-result",
  "limitations": "已知零相关，原范围上的一维覆盖。",
  "needle": "66.7795",
  "sources": [
    {
      "artifact": "tails",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "cases/O02_P20/lower_probability_each_sign_has_infinite_Lebesgue_length"
    }
  ],
  "type": "claim"
}
```

### Check copula-tail

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "copula-tail",
  "kind": "model-result",
  "limitations": "同一规则对全部正态边缘依赖覆盖。",
  "needle": "66.5829",
  "sources": [
    {
      "artifact": "tails",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "cases/O02_P20/arbitrary_normal_margin_dependence"
    }
  ],
  "type": "claim"
}
```

### Check direction

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "direction",
  "kind": "model-result",
  "limitations": "固定已知高斯协方差，按原名义响应。",
  "needle": "68.2736",
  "sources": [
    {
      "artifact": "projection",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "coverage_lower_interval_rho0"
    }
  ],
  "type": "claim"
}
```

### Check repeated-upper

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "repeated-upper",
  "kind": "model-result",
  "limitations": "只约束定向方案的既定幅值和符号规则。",
  "needle": "57.0559",
  "sources": [
    {
      "artifact": "repeat-bound",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "strict_repeat_probability_upper"
    }
  ],
  "type": "claim"
}
```

### Check repeated-lower

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "repeated-lower",
  "kind": "model-result",
  "limitations": "用原实验配置与原注入册开发的共用规则。",
  "needle": "75.7671",
  "sources": [
    {
      "artifact": "shared",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "certified_precision_probabilities_lower/N06_P20"
    }
  ],
  "type": "claim"
}
```

### Check se-sensitivity

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "se-sensitivity",
  "kind": "model-result",
  "limitations": "原边缘误差与名义响应，所列一个相关对照。",
  "needle": "0.10628",
  "sources": [
    {
      "artifact": "projection",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "measured/B26_671p8/known_correlation_sensitivity_same_frozen_marginals"
    }
  ],
  "type": "claim"
}
```

### Check spin-pass

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "spin-pass",
  "kind": "model-result",
  "limitations": "只检查扩展自旋的原点宽度。",
  "needle": "13 项",
  "sources": [
    {
      "artifact": "spins",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "rows/*/rows"
    }
  ],
  "type": "claim"
}
```

### Check pr

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "pr",
  "kind": "model-result",
  "limitations": "名义目录及已显示控制的响应证据。",
  "needle": "39 个",
  "sources": [
    {
      "artifact": "pr",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "nominal_geometry/ports"
    }
  ],
  "type": "claim"
}
```

### Check au

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "au",
  "kind": "model-result",
  "limitations": "氧束的候选检索项，需对应原实验号。",
  "needle": "107.64",
  "sources": [
    {
      "artifact": "au-archive",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "HIRFL 2020 operations report PDF 2, printed p. 206, Table 3 row 16"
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
    "overlap-control",
    "se-15-width",
    "se-20-width",
    "alias",
    "pure-tail",
    "copula-tail",
    "direction",
    "repeated-upper",
    "repeated-lower",
    "se-sensitivity",
    "spin-pass",
    "pr",
    "au"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "definition",
    "matrix",
    "dufour",
    "report",
    "paper",
    "count-law",
    "se-fifteen-percent",
    "se-centered",
    "aliases",
    "tails",
    "projection",
    "repeat-bound",
    "shared",
    "spins",
    "pr",
    "au-archive"
  ],
  "type": "audit"
}
```

### Check report-references

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "tails-fig",
      "label": "pure-tail-bounds.pdf"
    },
    {
      "artifact": "rates-fig",
      "label": "common-rule-power.pdf"
    }
  ],
  "id": "report-references",
  "type": "references"
}
```

### Check report-pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf-check",
  "pages": 4,
  "type": "pdf"
}
```

### Check report-compiled

```json
{
  "artifact": "report-log",
  "binding_artifact": "report-build",
  "id": "report-compiled",
  "required_text": "Output written on",
  "targets": [
    "report",
    "report-pdf",
    "tails-fig",
    "rates-fig",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check report-visual-check

```json
{
  "artifact": "report-audit",
  "id": "report-visual-check",
  "pages": 4,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "tails-fig",
    "rates-fig"
  ],
  "type": "audit"
}
```

### Check paper-references

```json
{
  "artifact": "paper",
  "figures": [
    {
      "artifact": "tails-fig",
      "label": "pure-tail-bounds.pdf"
    },
    {
      "artifact": "prior-groups",
      "label": "uniform-precision.pdf"
    },
    {
      "artifact": "prior-fit",
      "label": "fit-centered-precision.pdf"
    },
    {
      "artifact": "prior-study",
      "label": "prior-controls.pdf"
    }
  ],
  "id": "paper-references",
  "type": "references"
}
```

### Check paper-pdf-check

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pdf-check",
  "pages": 9,
  "type": "pdf"
}
```

### Check paper-compiled

```json
{
  "artifact": "paper-log",
  "binding_artifact": "paper-build",
  "id": "paper-compiled",
  "required_text": "Output written on",
  "targets": [
    "paper",
    "paper-pdf",
    "tails-fig",
    "prior-groups",
    "prior-fit",
    "prior-study",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-visual-check

```json
{
  "artifact": "paper-audit",
  "id": "paper-visual-check",
  "pages": 9,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "tails-fig",
    "prior-groups",
    "prior-fit",
    "prior-study"
  ],
  "type": "audit"
}
```

### Check count-frozen

```json
{
  "artifact": "summary",
  "id": "count-frozen",
  "metric_id": "frozen",
  "selector": {
    "prefix": "冻结原注入共 ",
    "suffix": " 项"
  },
  "type": "metric"
}
```
