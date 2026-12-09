<!-- auto-generated from report contract; do not edit -->
# 原 P–ADO 几何全域反演与重复精度

Contract: pado-global-geometry / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| s1 | - | 固定输入和全回放 | claim-review |
| s2 | - | 无噪声响应与条件精度 | claim-review |
| s3 | - | 实验校核与交付 | claim-review |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 哪些原注入仍属固定验收范围？ |
| metric_ids | frozen |
| evidence_ids | definition, matrix, primary-pr, primary-se, campaign-archive, topology, weak, stability, se419, se419-gate, se419-late, pr, au |
| presentation | 冻结逐例矩阵、中文 LaTeX 与版本化核验 |
| acceptance | count-frozen |
| depends_on |  |
| owner | Codex integrator |
| inputs | definition, matrix, primary-pr, primary-se, campaign-archive, topology, weak, stability, se419, se419-gate, se419-late, pr, au |
| outputs |  |

### Node claim-review

| Field | Value |
| --- | --- |
| reader_question | 原输入的精度能到哪里？ |
| metric_ids |  |
| evidence_ids | definition, matrix, primary-pr, primary-se, campaign-archive, topology, weak, stability, se419, se419-gate, se419-late, pr, au |
| presentation | 冻结逐例矩阵、中文 LaTeX 与版本化核验 |
| acceptance | fold, local-scale, moving-power, stability, se419-repeat, se419-gate-exclusion, se419-late-gate, pr-scale, au-limit, science-check |
| depends_on | evidence |
| owner | Codex integrator |
| inputs | definition, matrix, primary-pr, primary-se, campaign-archive, topology, weak, stability, se419, se419-gate, se419-late, pr, au |
| outputs | report, paper, current-fig, weak-fig, profile-fig, old-tails, old-group, old-fit, old-controls, science, view |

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
  "artifact": "bounds",
  "pointer": "/roster/injections"
}
```

## Acceptance checks

### Check fold

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "fold",
  "kind": "model-result",
  "limitations": "同名义角组自旋对照，首次折叠宽度。",
  "needle": "1.1639653",
  "sources": [
    {
      "artifact": "topology",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "11_over_2_to_9_over_2_26/fold"
    }
  ],
  "type": "claim"
}
```

### Check local-scale

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "local-scale",
  "kind": "model-result",
  "limitations": "原独立工作误差下的局部幅比尺度。",
  "needle": "1.951",
  "sources": [
    {
      "artifact": "weak",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "original_rows/N02_P10"
    }
  ],
  "type": "claim"
}
```

### Check moving-power

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "moving-power",
  "kind": "model-result",
  "limitations": "两档自动规则，限固定联合高斯族。",
  "needle": "72.0499",
  "sources": [
    {
      "artifact": "matrix",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "method_data/N06_P20/strict_power_lower_all_gaussian_rho"
    }
  ],
  "type": "claim"
}
```

### Check stability

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "stability",
  "kind": "model-result",
  "limitations": "在认证域边界内的连续模型偏差。",
  "needle": "0.00625",
  "sources": [
    {
      "artifact": "stability",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "absolute_response_radii_P_R/opposite_signs_and_dominance/P20"
    }
  ],
  "type": "claim"
}
```

### Check se419-repeat

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se419-repeat",
  "kind": "model-result",
  "limitations": "针对名义拟合生成态，已知线开发。",
  "needle": "73.1150",
  "sources": [
    {
      "artifact": "se419",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "arbitrary_dependence_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check se419-gate-exclusion

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se419-gate-exclusion",
  "kind": "model-result",
  "limitations": "假设干净纯 E1 下游门、点环及理想分析器。",
  "needle": "0.060656",
  "sources": [
    {
      "artifact": "se419-gate",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "all_five_rings_P_upper"
    }
  ],
  "type": "claim"
}
```

### Check se419-late-gate

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se419-late-gate",
  "kind": "model-result",
  "limitations": "晚门压力检验，两个中间光子无附加触发并作全角迹。",
  "needle": "0.096558",
  "sources": [
    {
      "artifact": "se419-late",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "max_P_cap"
    }
  ],
  "type": "claim"
}
```

### Check pr-scale

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "pr-scale",
  "kind": "model-result",
  "limitations": "原刊 PDF 第 3 页 Fig. 2(e)，图底绿色刻度为 2。",
  "needle": "0.51772",
  "sources": [
    {
      "artifact": "pr",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "normalization_comparison/L22_450p2/count_share_R/value"
    }
  ],
  "type": "claim"
}
```

### Check au-limit

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "au-limit",
  "kind": "model-result",
  "limitations": "已知独立误差及名义 P、R 响应。",
  "needle": "48.5058",
  "sources": [
    {
      "artifact": "au",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "G22_376_two_rival_bounds"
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
    "fold",
    "local-scale",
    "moving-power",
    "stability",
    "se419-repeat",
    "se419-gate-exclusion",
    "se419-late-gate",
    "pr-scale",
    "au-limit"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "definition",
    "matrix",
    "primary-pr",
    "primary-se",
    "campaign-archive",
    "report",
    "paper",
    "topology",
    "weak",
    "stability",
    "se419",
    "se419-gate",
    "se419-late",
    "pr",
    "au"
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
      "artifact": "current-fig",
      "label": "inverse-image-and-precision.pdf"
    },
    {
      "artifact": "weak-fig",
      "label": "weak-alignment-information.pdf"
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
    "current-fig",
    "weak-fig",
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
    "current-fig",
    "weak-fig"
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
      "artifact": "current-fig",
      "label": "inverse-image-and-precision.pdf"
    },
    {
      "artifact": "profile-fig",
      "label": "profile-precision.pdf"
    },
    {
      "artifact": "old-tails",
      "label": "pure-tail-bounds.pdf"
    },
    {
      "artifact": "old-group",
      "label": "uniform-precision.pdf"
    },
    {
      "artifact": "old-fit",
      "label": "fit-centered-precision.pdf"
    },
    {
      "artifact": "old-controls",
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
  "pages": 11,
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
    "current-fig",
    "profile-fig",
    "old-tails",
    "old-group",
    "old-fit",
    "old-controls",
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
  "pages": 11,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "current-fig",
    "profile-fig",
    "old-tails",
    "old-group",
    "old-fit",
    "old-controls"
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
