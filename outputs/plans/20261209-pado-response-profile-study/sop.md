<!-- auto-generated from report contract; do not edit -->
# P–ADO 单点的标定重拟合与真门检验

Contract: pado-response-profile-study / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| s1 | - | 固定输入与逐例验收 | claim-review |
| s2 | - | 重拟合与条件校准 | claim-review |
| s3 | - | 门响应与材料交付 | claim-review |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 哪些原注入仍属固定验收范围？ |
| metric_ids | frozen |
| evidence_ids | definition, matrix, primary-se, external-count-archive, wide, tight, origin-box, opponent, upper-limit, gate, counts |
| presentation | 冻结逐例矩阵、中文 LaTeX 与版本化核验 |
| acceptance | count-frozen |
| depends_on |  |
| owner | Codex integrator |
| inputs | definition, matrix, primary-se, external-count-archive, wide, tight, origin-box, opponent, upper-limit, gate, counts |
| outputs |  |

### Node claim-review

| Field | Value |
| --- | --- |
| reader_question | 原输入的精度能到哪里？ |
| metric_ids |  |
| evidence_ids | definition, matrix, primary-se, external-count-archive, wide, tight, origin-box, opponent, upper-limit, gate, counts |
| presentation | 冻结逐例矩阵、中文 LaTeX 与版本化核验 |
| acceptance | strict-wide, coverage-wide, strict-tight, root-completeness, old-rule-counterexample, nominal-universal-exclusion, clean-gate-alias, count-correlation, science-check |
| depends_on | evidence |
| owner | Codex integrator |
| inputs | definition, matrix, primary-se, external-count-archive, wide, tight, origin-box, opponent, upper-limit, gate, counts |
| outputs | report, paper, refit-fig, rho-fig, old-global, profile-fig, old-tails, old-group, old-fit, old-controls, science, view |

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

### Check strict-wide

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "strict-wide",
  "kind": "model-result",
  "limitations": "原 20% 窗，两条正态边缘任意依赖，整标定盒重拟合。",
  "needle": "75.71847",
  "sources": [
    {
      "artifact": "wide",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "strict_repeat/probability_lower"
    }
  ],
  "type": "claim"
}
```

### Check coverage-wide

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "coverage-wide",
  "kind": "model-result",
  "limitations": "完整幅比、取向和标定盒的一维覆盖。",
  "needle": "68.27116",
  "sources": [
    {
      "artifact": "wide",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "one_dimensional_coverage_lower"
    }
  ],
  "type": "claim"
}
```

### Check strict-tight

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "strict-tight",
  "kind": "model-result",
  "limitations": "原固定名义中心的 13.45% 窗内，逐次校准重拟合。",
  "needle": "68.27512",
  "sources": [
    {
      "artifact": "tight",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "strict_repeat/probability_lower"
    }
  ],
  "type": "claim"
}
```

### Check root-completeness

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "root-completeness",
  "kind": "model-result",
  "limitations": "原点两标定角端的连续完整投影。",
  "needle": "1.604321035091",
  "sources": [
    {
      "artifact": "origin-box",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "cases/.10/full_delta_projection_outer"
    }
  ],
  "type": "claim"
}
```

### Check old-rule-counterexample

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "old-rule-counterexample",
  "kind": "model-result",
  "limitations": "任意正态边缘依赖中的合法子耦合。",
  "needle": "68.256443",
  "sources": [
    {
      "artifact": "opponent",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "repeat_boxes/0/certified_arbitrary_normal_marginal_joint_box_attack"
    }
  ],
  "type": "claim"
}
```

### Check nominal-universal-exclusion

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "nominal-universal-exclusion",
  "kind": "model-result",
  "limitations": "固定名义响应的逐态覆盖约束。",
  "needle": "12.965",
  "sources": [
    {
      "artifact": "upper-limit",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "cases/decimal_68p27"
    }
  ],
  "type": "claim"
}
```

### Check clean-gate-alias

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "clean-gate-alias",
  "kind": "model-result",
  "limitations": "假设原极角布局的真门和纯控制相容权。",
  "needle": "(-3,0.15)",
  "sources": [
    {
      "artifact": "gate",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "same_gate_outside_nominal_witness/delta_s"
    }
  ],
  "type": "claim"
}
```

### Check count-correlation

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "count-correlation",
  "kind": "model-result",
  "limitations": "清洁 Poisson 条件见证，真实重合率未测。",
  "needle": "0.26133",
  "sources": [
    {
      "artifact": "counts",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "cases/B26_671p8/same_event_overlap_witnesses"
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
    "strict-wide",
    "coverage-wide",
    "strict-tight",
    "root-completeness",
    "old-rule-counterexample",
    "nominal-universal-exclusion",
    "clean-gate-alias",
    "count-correlation"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "definition",
    "matrix",
    "primary-se",
    "external-count-archive",
    "report",
    "paper",
    "wide",
    "tight",
    "origin-box",
    "opponent",
    "upper-limit",
    "gate",
    "counts"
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
      "artifact": "refit-fig",
      "label": "refitted-precision.pdf"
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
  "pages": 2,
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
    "refit-fig",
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
  "pages": 2,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "refit-fig"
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
  "pages": 13,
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
  "pages": 13,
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
