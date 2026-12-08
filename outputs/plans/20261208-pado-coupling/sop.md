<!-- auto-generated from report contract; do not edit -->
# 固定原误差的单点 P–ADO 随机化精度与反例

Contract: pado-branch-coupling / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| section-1 | - | 阳性注入与精度界 | draft |
| section-2 | - | 全套的独立反例 | draft |
| section-3 | - | 真实响应与文档交付 | draft |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 原输入、实测证据和逐例数据是否闭合？ |
| metric_ids | injection-count |
| evidence_ids | definition, matrix, score, upper, strict, finite, original, independent, se, se-repeat, se-gap, manifest, summary |
| presentation | 逐例科学证据及可复查稿件 |
| acceptance | artifact.definition, artifact.matrix, injection-count |
| depends_on |  |
| owner | Codex integrator |
| inputs | definition, matrix, score, upper, strict, finite, original, independent, se, se-repeat, se-gap, manifest, summary |
| outputs |  |

### Node draft

| Field | Value |
| --- | --- |
| reader_question | 原点、重复精度和探测响应对应哪些证明？ |
| metric_ids |  |
| evidence_ids | definition, matrix, score, upper, strict, finite, original, independent, se, se-repeat, se-gap, manifest, summary |
| presentation | 逐例科学证据及可复查稿件 |
| acceptance | practical-coverage, narrow-window, improved-repeat, improved-upper, finite-list-limit, se-gated-control, se-measured-repeat, se-reference-response, science-claims, report-references, paper-references |
| depends_on | evidence |
| owner | Codex integrator |
| inputs | definition, matrix, score, upper, strict, finite, original, independent, se, se-repeat, se-gap, manifest, summary |
| outputs | report, paper, score-figure, prior-figure, view, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 报告和稿件能否编译和复查？ |
| metric_ids |  |
| evidence_ids | report, paper, score-figure, prior-figure |
| presentation | 逐例科学证据及可复查稿件 |
| acceptance | report-pages, paper-pages, report-compile, paper-compile, report-visual-check, paper-visual-check, artifact.package |
| depends_on | draft |
| owner | Codex integrator |
| inputs | report, paper, score-figure, prior-figure |
| outputs | report-pdf, paper-pdf, report-log, paper-log, report-build, paper-build, report-visual, paper-visual, package |

## Metric definitions

### Metric injection-count

| Field | Value |
| --- | --- |
| definition | 原两几何和两档误差逐例注入总数 |
| numerator | 原注入真值条件数 |
| denominator | 冻结矩阵 |
| grain | 条件 |
| time_window | 2026-12-08 原输入回放 |
| missing_rule | 缺失时逐例登记并保持原分母 |
| unit | 项 |

```json
{
  "artifact": "matrix",
  "pointer": "/original_scope/injected_truth"
}
```

## Acceptance checks

### Check practical-coverage

```json
{
  "alternative": "原角组、响应及误差模型有变化时重新核查。",
  "artifact": "report",
  "audit_id": "science-claims",
  "id": "practical-coverage",
  "kind": "model-result",
  "limitations": "冻结名义响应、原正态边缘及任意依赖。",
  "needle": "68.2810",
  "sources": [
    {
      "artifact": "finite",
      "lineage": "原冻结输入的独立数值复核",
      "locator": "variants/balanced/coverage_lower"
    }
  ],
  "type": "claim"
}
```

### Check narrow-window

```json
{
  "alternative": "原角组、响应及误差模型有变化时重新核查。",
  "artifact": "paper",
  "audit_id": "science-claims",
  "id": "narrow-window",
  "kind": "model-result",
  "limitations": "已知 N06 高误差档在原中心，定量窄窗只对本固定规则成立。",
  "needle": "0.000001,0.199999",
  "sources": [
    {
      "artifact": "original",
      "lineage": "原冻结输入的独立数值复核",
      "locator": "region"
    }
  ],
  "type": "claim"
}
```

### Check improved-repeat

```json
{
  "alternative": "原角组、响应及误差模型有变化时重新核查。",
  "artifact": "report",
  "audit_id": "science-claims",
  "id": "improved-repeat",
  "kind": "model-result",
  "limitations": "同一 N06 P20 生成态。完整域及 4.06u 回退均可使用。",
  "needle": "71.6237",
  "sources": [
    {
      "artifact": "score",
      "lineage": "原冻结输入的独立数值复核",
      "locator": "certified_strict_success_lower"
    }
  ],
  "type": "claim"
}
```

### Check improved-upper

```json
{
  "alternative": "原角组、响应及误差模型有变化时重新核查。",
  "artifact": "paper",
  "audit_id": "science-claims",
  "id": "improved-upper",
  "kind": "model-result",
  "limitations": "任意正态边缘依赖、原响应、逐次完整保根及全域覆盖。",
  "needle": "72.7724",
  "sources": [
    {
      "artifact": "upper",
      "lineage": "原冻结输入的独立数值复核",
      "locator": "bounds/0/upper"
    }
  ],
  "type": "claim"
}
```

### Check finite-list-limit

```json
{
  "alternative": "原角组、响应及误差模型有变化时重新核查。",
  "artifact": "report",
  "audit_id": "science-claims",
  "id": "finite-list-limit",
  "kind": "model-result",
  "limitations": "固定两原态，原零相关正态模型与互斥精度窗。",
  "needle": "67.6232",
  "sources": [
    {
      "artifact": "strict",
      "lineage": "原冻结输入的独立数值复核",
      "locator": "finite_list_without_coverage_or_geometry_of_outputs/O_P10"
    }
  ],
  "type": "claim"
}
```

### Check se-gated-control

```json
{
  "alternative": "原角组、响应及误差模型有变化时重新核查。",
  "artifact": "report",
  "audit_id": "science-claims",
  "id": "se-gated-control",
  "kind": "model-result",
  "limitations": "刊图所核窗口和本底处理，角比的两倍边缘误差仅作敏感性核查。",
  "needle": "1.3147,1.7738",
  "sources": [
    {
      "artifact": "se",
      "lineage": "原冻结输入的独立数值复核",
      "locator": "se_dsam_display"
    }
  ],
  "type": "claim"
}
```

### Check se-measured-repeat

```json
{
  "alternative": "原角组、响应及误差模型有变化时重新核查。",
  "artifact": "paper",
  "audit_id": "science-claims",
  "id": "se-measured-repeat",
  "kind": "model-result",
  "limitations": "原实测误差，冻结的名义拟合态和已知命名设计，实际逐线探测响应另核。",
  "needle": "89.7010",
  "sources": [
    {
      "artifact": "se-repeat",
      "lineage": "原冻结输入的独立数值复核",
      "locator": "cases/B26_783p5/worst_dependence_strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check se-reference-response

```json
{
  "alternative": "原角组、响应及误差模型有变化时重新核查。",
  "artifact": "report",
  "audit_id": "science-claims",
  "id": "se-reference-response",
  "kind": "model-result",
  "limitations": "名义点角响应，相对刊表负支全取向的边缘残差。",
  "needle": "10 和 7 个原标准差",
  "sources": [
    {
      "artifact": "se-gap",
      "lineage": "原冻结输入的独立数值复核",
      "locator": "marginal_standardized_gap_lower"
    }
  ],
  "type": "claim"
}
```

### Check science-claims

```json
{
  "artifact": "science",
  "claim_ids": [
    "practical-coverage",
    "narrow-window",
    "improved-repeat",
    "improved-upper",
    "finite-list-limit",
    "se-gated-control",
    "se-measured-repeat",
    "se-reference-response"
  ],
  "id": "science-claims",
  "scope": "scientific",
  "targets": [
    "definition",
    "matrix",
    "score",
    "upper",
    "strict",
    "finite",
    "original",
    "independent",
    "se",
    "se-repeat",
    "se-gap",
    "report",
    "paper"
  ],
  "type": "audit"
}
```

### Check injection-count

```json
{
  "artifact": "summary",
  "id": "injection-count",
  "metric_id": "injection-count",
  "selector": {
    "prefix": "全部原注入计数为 ",
    "suffix": " 项"
  },
  "type": "metric"
}
```

### Check report-references

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "score-figure",
      "label": "precision-rules.pdf"
    },
    {
      "artifact": "prior-figure",
      "label": "next-summary.pdf"
    }
  ],
  "id": "report-references",
  "type": "references"
}
```

### Check report-pages

```json
{
  "artifact": "report-pdf",
  "id": "report-pages",
  "pages": 5,
  "type": "pdf"
}
```

### Check report-compile

```json
{
  "artifact": "report-log",
  "binding_artifact": "report-build",
  "id": "report-compile",
  "required_text": "Output written on",
  "targets": [
    "report",
    "report-pdf",
    "score-figure",
    "prior-figure",
    "report-log"
  ],
  "type": "build-log"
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
    "report",
    "report-pdf",
    "score-figure",
    "prior-figure"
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
      "artifact": "score-figure",
      "label": "precision-rules.pdf"
    },
    {
      "artifact": "prior-figure",
      "label": "next-summary.pdf"
    }
  ],
  "id": "paper-references",
  "type": "references"
}
```

### Check paper-pages

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pages",
  "pages": 6,
  "type": "pdf"
}
```

### Check paper-compile

```json
{
  "artifact": "paper-log",
  "binding_artifact": "paper-build",
  "id": "paper-compile",
  "required_text": "Output written on",
  "targets": [
    "paper",
    "paper-pdf",
    "score-figure",
    "prior-figure",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-visual-check

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-check",
  "pages": 6,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "score-figure",
    "prior-figure"
  ],
  "type": "audit"
}
```
