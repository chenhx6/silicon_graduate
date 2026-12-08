<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 连续剖面校准与可达精度

Contract: pado-continuous-profile / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| s1 | - | 固定输入和全回放 | claim-review |
| s2 | - | 全域覆盖、定量宽度和同门约束 | claim-review |
| s3 | - | 交付与复算 | claim-review |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 哪些原注入仍属固定验收范围？ |
| metric_ids | frozen |
| evidence_ids | definition, matrix, feldman, bounds, compile, attained, impossible, au, se-calibration |
| presentation | 冻结逐例矩阵、中文 LaTeX 与版本化核验 |
| acceptance | count-frozen |
| depends_on |  |
| owner | Codex integrator |
| inputs | definition, matrix, feldman, bounds, compile, attained, impossible, au, se-calibration |
| outputs |  |

### Node claim-review

| Field | Value |
| --- | --- |
| reader_question | 原输入的精度能到哪里？ |
| metric_ids |  |
| evidence_ids | definition, matrix, feldman, bounds, compile, attained, impossible, au, se-calibration |
| presentation | 冻结逐例矩阵、中文 LaTeX 与版本化核验 |
| acceptance | fourty, belt, se-width-attained, se-width-exclusion, trial, au-gate, se-effects, science-check |
| depends_on | evidence |
| owner | Codex integrator |
| inputs | definition, matrix, feldman, bounds, compile, attained, impossible, au, se-calibration |
| outputs | report, paper, current-fig, old-tails, old-group, old-fit, old-controls, science, view |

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
  "pointer": "/roster/original_injections"
}
```

## Acceptance checks

### Check fourty

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "fourty",
  "kind": "model-result",
  "limitations": "原定义和逐例记录一致。",
  "needle": "40",
  "sources": [
    {
      "artifact": "bounds",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "roster/original_injections"
    }
  ],
  "type": "claim"
}
```

### Check belt

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "belt",
  "kind": "model-result",
  "limitations": "冻结连续校准，物理响应为名义值。",
  "needle": "0.3173",
  "sources": [
    {
      "artifact": "compile",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "records/*/*/max_certified_rejection"
    }
  ],
  "type": "claim"
}
```

### Check se-width-attained

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "se-width-attained",
  "kind": "model-result",
  "limitations": "已知原谱线开发，任意固定正态边缘依赖。",
  "needle": "69.7655",
  "sources": [
    {
      "artifact": "attained",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "rule/worst_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check se-width-exclusion

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se-width-exclusion",
  "kind": "model-result",
  "limitations": "共同反相关竞争态，原名义响应和两边缘。",
  "needle": "68.2613",
  "sources": [
    {
      "artifact": "impossible",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "settings/.1286/common_gaussian_errors/-1"
    }
  ],
  "type": "claim"
}
```

### Check trial

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "trial",
  "kind": "model-result",
  "limitations": "原名义拟合态，独立模拟。",
  "needle": "1,487/2,048",
  "sources": [
    {
      "artifact": "matrix",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "records/B26_783p5/results/independent/repeat/independent"
    }
  ],
  "type": "claim"
}
```

### Check au-gate

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "au-gate",
  "kind": "model-result",
  "limitations": "图形读数包围没有统计覆盖，检验同门共用尺度。",
  "needle": "1.399",
  "sources": [
    {
      "artifact": "au",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "digitization_envelopes/independent_one_pixel_per_ordinate"
    }
  ],
  "type": "claim"
}
```

### Check se-effects

```json
{
  "alternative": "真实响应或采样模型变化须重新核验。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se-effects",
  "kind": "model-result",
  "limitations": "规定压力设置和边缘误差，实际校准偏差未知。",
  "needle": "0.47344",
  "sources": [
    {
      "artifact": "se-calibration",
      "lineage": "原冻结响应、原测量输入或原件",
      "locator": "cases/B26_783p5"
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
    "fourty",
    "belt",
    "se-width-attained",
    "se-width-exclusion",
    "trial",
    "au-gate",
    "se-effects"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "definition",
    "matrix",
    "feldman",
    "report",
    "paper",
    "bounds",
    "compile",
    "attained",
    "impossible",
    "au",
    "se-calibration"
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
      "label": "profile-precision.pdf"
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
    "current-fig",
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
    "current-fig"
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
  "pages": 10,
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
  "pages": 10,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "current-fig",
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
