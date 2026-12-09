<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的已知相关精度及原实验门

Contract: pado-correlation-study / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| s1 | - | 冻结输入及逐行判定 | claim-review |
| s2 | - | 定量改进及反例 | claim-review |
| s3 | - | 实验边界和交付 | claim-review |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 哪些原注入仍属固定验收范围？ |
| metric_ids | frozen |
| evidence_ids | definition, matrix, primary-pr, primary-se, external-archive, se783, se419-fixed, area, au |
| presentation | 冻结逐例矩阵、中文 LaTeX 与版本化核验 |
| acceptance | count-frozen |
| depends_on |  |
| owner | Codex integrator |
| inputs | definition, matrix, primary-pr, primary-se, external-archive, se783, se419-fixed, area, au |
| outputs |  |

### Node claim-review

| Field | Value |
| --- | --- |
| reader_question | 原输入的精度能到哪里？ |
| metric_ids |  |
| evidence_ids | definition, matrix, primary-pr, primary-se, external-archive, se783, se419-fixed, area, au |
| presentation | 冻结逐例矩阵、中文 LaTeX 与版本化核验 |
| acceptance | rho-injections, rho-measured, tightened-coverage, tightened-repeat, fixed-response-double-root, robust-area, angle-transfer, science-check |
| depends_on | evidence |
| owner | Codex integrator |
| inputs | definition, matrix, primary-pr, primary-se, external-archive, se783, se419-fixed, area, au |
| outputs | report, paper, rho-fig, old-global, profile-fig, old-tails, old-group, old-fit, old-controls, science, view |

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
  "pointer": "/injection_cases"
}
```

## Acceptance checks

### Check rho-injections

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "rho-injections",
  "kind": "model-result",
  "limitations": "名义原模型及已知共同高斯相关全域。",
  "needle": "31",
  "sources": [
    {
      "artifact": "matrix",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "all_correlations_excluded_with_one_rival/truth injection"
    }
  ],
  "type": "claim"
}
```

### Check rho-measured

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "rho-measured",
  "kind": "model-result",
  "limitations": "实测仅为冻结名义生成态。",
  "needle": "8 条名义拟合",
  "sources": [
    {
      "artifact": "matrix",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "all_correlations_excluded_with_one_rival/fitted nominal line"
    }
  ],
  "type": "claim"
}
```

### Check tightened-coverage

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "tightened-coverage",
  "kind": "model-result",
  "limitations": "原对称正态边缘可以任意依赖。",
  "needle": "68.27317",
  "sources": [
    {
      "artifact": "se783",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "coverage_lower"
    }
  ],
  "type": "claim"
}
```

### Check tightened-repeat

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "tightened-repeat",
  "kind": "model-result",
  "limitations": "同时要求含真、保根及两侧宽度，名义逐线规则。",
  "needle": "68.33477",
  "sources": [
    {
      "artifact": "se783",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check fixed-response-double-root

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "fixed-response-double-root",
  "kind": "model-result",
  "limitations": "冻结条件响应，实际布局和权重未测。",
  "needle": "71.1633",
  "sources": [
    {
      "artifact": "se419-fixed",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "cases/0/419p1_roots/1/delta_interval"
    }
  ],
  "type": "claim"
}
```

### Check robust-area

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "robust-area",
  "kind": "model-result",
  "limitations": "以原同点为均值的固定高斯族，界定连续响应扰动预算。",
  "needle": "8.0942",
  "sources": [
    {
      "artifact": "area",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "cases/dominance_P10/probability_lower_numerator_all_gaussian_correlations"
    }
  ],
  "type": "claim"
}
```

### Check angle-transfer

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "angle-transfer",
  "kind": "model-result",
  "limitations": "固定假设几何的控制线，实验权重未核。",
  "needle": "1.019965",
  "sources": [
    {
      "artifact": "au",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "layout_scenarios/exclude_entire_target_ring/p_r_control_and_mixes_delta_minus_quarter/E2_319"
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
    "rho-injections",
    "rho-measured",
    "tightened-coverage",
    "tightened-repeat",
    "fixed-response-double-root",
    "robust-area",
    "angle-transfer"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "definition",
    "matrix",
    "primary-pr",
    "primary-se",
    "external-archive",
    "report",
    "paper",
    "se783",
    "se419-fixed",
    "area",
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
      "artifact": "rho-fig",
      "label": "correlation-map.pdf"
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
  "pages": 3,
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
    "rho-fig",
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
  "pages": 3,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "rho-fig"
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
      "artifact": "rho-fig",
      "label": "correlation-map.pdf"
    },
    {
      "artifact": "old-global",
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
  "pages": 12,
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
    "rho-fig",
    "old-global",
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
  "pages": 12,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "rho-fig",
    "old-global",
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
