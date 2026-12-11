<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 投稿稿验收

Contract: pado-npr-submission-20261212 / 1.1.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| science | - | 科学口径 | science |
| render | - | 排版与复算 | render |

## Execution contracts

### Node science

| Field | Value |
| --- | --- |
| reader_question | 投稿稿沿用何种物理输入和精度口径？ |
| metric_ids |  |
| evidence_ids | scope, matrix, alias, reconciliation, rounded-o, rounded-n10, rounded-n20, au-conversion, response-audit, aperture, aperture-note, se-audit, se-audit-note |
| presentation | 核对原定义、原数据和正文主张 |
| acceptance | fixed-precision, alias-power, real-scope, se-covariance, decimal-coverage, au-line-check, finite-aperture, scientific-audit |
| depends_on |  |
| owner | Codex |
| inputs | scope, prior, matrix, alias, reconciliation, rounded-o, rounded-n10, rounded-n20, au-conversion, response-audit, aperture, se-audit, se-audit-note |
| outputs | paper |

### Node render

| Field | Value |
| --- | --- |
| reader_question | 稿件和附件是否可以独立打开、编译和复算？ |
| metric_ids |  |
| evidence_ids | guide, template, archive |
| presentation | 渲染双栏双语稿和逐页检查，独立解包核验 |
| acceptance | npr-build, npr-pdf, npr-visual |
| depends_on | science |
| owner | Codex |
| inputs | paper, macros, figure, figure-data, template, guide, log, build, visual, archive |
| outputs | paper-pdf, source-zip, calc-zip, readme |

## Metric definitions

## Acceptance checks

### Check fixed-precision

```json
{
  "alternative": "四张等权共用表与严格通过用的固定分档规则各自解释",
  "artifact": "paper",
  "audit_id": "scientific-audit",
  "id": "fixed-precision",
  "kind": "model-result",
  "limitations": "零相关联合高斯工作律及原精度窗",
  "needle": "余下 36 档",
  "sources": [
    {
      "artifact": "reconciliation",
      "lineage": "冻结原观测及连续覆盖或精度证书",
      "locator": "/proved_impossible_rows"
    }
  ],
  "type": "claim"
}
```

### Check alias-power

```json
{
  "alternative": "有限信号噪声、局部满秩或替换反演参数均不能区分同律物理态",
  "artifact": "paper",
  "audit_id": "scientific-audit",
  "id": "alias-power",
  "kind": "model-result",
  "limitations": "共同误差律下给正支原窄窗概率上界",
  "needle": "31.73",
  "sources": [
    {
      "artifact": "alias",
      "lineage": "冻结原观测及连续覆盖或精度证书",
      "locator": "/cases/O09/contradicting_alternatives/0"
    }
  ],
  "type": "claim"
}
```

### Check real-scope

```json
{
  "alternative": "逐线原选门、有效曝光和联合误差待从原同次采集核定",
  "artifact": "paper",
  "audit_id": "scientific-audit",
  "id": "real-scope",
  "kind": "model-result",
  "limitations": "原刊输入加名义响应和零相关工作律",
  "needle": "依赖名义响应",
  "sources": [
    {
      "artifact": "matrix",
      "lineage": "冻结原观测及连续覆盖或精度证书",
      "locator": "/rows/B26_783p5，/rows/L22_813p2，/rows/G22_462"
    },
    {
      "artifact": "response-audit",
      "lineage": "Se、Pr、Au 刊载值及同次原材料可得性",
      "locator": "原刊主文和刊补逐线响应复核"
    }
  ],
  "type": "claim"
}
```

### Check scientific-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "fixed-precision",
    "alias-power",
    "real-scope",
    "se-covariance",
    "decimal-coverage",
    "au-line-check",
    "finite-aperture"
  ],
  "id": "scientific-audit",
  "scope": "scientific",
  "targets": [
    "paper",
    "scope",
    "prior",
    "matrix",
    "alias",
    "reconciliation",
    "rounded-o",
    "rounded-n10",
    "rounded-n20",
    "au-conversion",
    "response-audit",
    "aperture",
    "se-audit",
    "se-audit-note"
  ],
  "type": "audit"
}
```

### Check npr-build

```json
{
  "artifact": "log",
  "binding_artifact": "build",
  "id": "npr-build",
  "required_text": "Output written on",
  "targets": [
    "paper",
    "paper-pdf",
    "macros",
    "figure",
    "template",
    "log"
  ],
  "type": "build-log"
}
```

### Check npr-pdf

```json
{
  "artifact": "paper-pdf",
  "id": "npr-pdf",
  "pages": 6,
  "type": "pdf"
}
```

### Check npr-visual

```json
{
  "artifact": "visual",
  "id": "npr-visual",
  "pages": 6,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "macros",
    "figure"
  ],
  "type": "audit"
}
```

### Check se-covariance

```json
{
  "alternative": "背景权、角比分子共享和标定协方差仍需实际原始资料",
  "artifact": "paper",
  "audit_id": "scientific-audit",
  "id": "se-covariance",
  "kind": "model-result",
  "limitations": "Se 783.5 名义响应和清洁共享计数模型，保持原误差",
  "needle": "68.47644",
  "sources": [
    {
      "artifact": "se-audit",
      "lineage": "冻结复算或原件",
      "locator": "/designs/0 及 /designs/1"
    },
    {
      "artifact": "se-audit-note",
      "lineage": "冻结复算或原件",
      "locator": "清洁共享计数的逐态相关界和置信反演"
    }
  ],
  "type": "claim"
}
```

### Check decimal-coverage

```json
{
  "alternative": "直接转用冻结 N06 P20 矩形的重复率约 20.25%",
  "artifact": "paper",
  "audit_id": "scientific-audit",
  "id": "decimal-coverage",
  "kind": "model-result",
  "limitations": "独立误差且两轴报至 0.01",
  "needle": "68.40012",
  "sources": [
    {
      "artifact": "rounded-o",
      "lineage": "冻结复算或原件",
      "locator": "全域覆盖及 O06 P10"
    },
    {
      "artifact": "rounded-n10",
      "lineage": "冻结复算或原件",
      "locator": "两种符号的重复下界"
    },
    {
      "artifact": "rounded-n20",
      "lineage": "冻结复算或原件",
      "locator": "N06 P20 及全套最低覆盖"
    }
  ],
  "type": "claim"
}
```

### Check au-line-check

```json
{
  "alternative": "Bourgeois 的较宽误差与名义中心预测相容",
  "artifact": "paper",
  "audit_id": "scientific-audit",
  "id": "au-line-check",
  "kind": "model-result",
  "limitations": "内转换只检验幅值",
  "needle": "0.08575",
  "sources": [
    {
      "artifact": "au-conversion",
      "lineage": "冻结复算或原件",
      "locator": "Au 462.1 keV 的系数和幅值换算"
    },
    {
      "artifact": "response-audit",
      "lineage": "冻结复算或原件",
      "locator": "原刊表和合用边界"
    }
  ],
  "type": "claim"
}
```

### Check finite-aperture

```json
{
  "alternative": "实测有序门、状态相关曝光或不同误差律需额外信息",
  "artifact": "paper",
  "audit_id": "scientific-audit",
  "id": "finite-aperture",
  "kind": "model-result",
  "limitations": "三套角权分别固定并在两态间共用，采用局部斯托克斯基底",
  "needle": "支持半宽均为",
  "sources": [
    {
      "artifact": "aperture",
      "lineage": "冻结复算或原件",
      "locator": "/cases/0/degree 及边界段"
    }
  ],
  "type": "claim"
}
```
