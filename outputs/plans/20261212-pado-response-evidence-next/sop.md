<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 续研：三核的条件响应与严格精度

Contract: pado-response-evidence-next-20261212 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| scientific | - | 原输入与科学核验 | evidence |
| delivery | - | 构建与交付 | layout |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 各原测量下可以核定哪些精度、分支和候选响应条件？ |
| metric_ids |  |
| evidence_ids | scope, original40, overview, response-status, se-old, se-base, se-extra, se-witness, se-dependence, pr-power, au-response, au-display, se419-cap |
| presentation | 原误差、三个核素的条件结论、有限校准、严格功效和逐线缺件 |
| acceptance | original-bound, se-joint, se-near-boundary, se-dependence, pr-power, au-finite, se419-fraction, science-check |
| depends_on |  |
| owner | Codex |
| inputs | scope, original40, overview, response-status, se-old, se-base, se-extra, se-witness, se-dependence, pr-power, au-response, au-display, se419-cap |
| outputs | report-source, science |

### Node layout

| Field | Value |
| --- | --- |
| reader_question | 报告能否在图文中清楚区分实测、外包和条件反例？ |
| metric_ids |  |
| evidence_ids | figure |
| presentation | 三页 XeLaTeX，条件结果表和 Se/Pr 矢量图 |
| acceptance | pdf-check, visual-check, build-check |
| depends_on | evidence |
| owner | Codex |
| inputs | report-source, figure |
| outputs | report-pdf, latex-log, build-record, visual |

## Metric definitions

## Acceptance checks

### Check original-bound

```json
{
  "alternative": "改动响应或误差不继承这一验收",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "original-bound",
  "kind": "model-result",
  "limitations": "冻结每档误差和原零相关工作律",
  "needle": "4 档可达，36 档排除",
  "sources": [
    {
      "artifact": "original40",
      "lineage": "原刊或冻结观测、固定响应核及可重放证书",
      "locator": "原工作律逐行对账"
    }
  ],
  "type": "claim"
}
```

### Check se-joint

```json
{
  "alternative": "误差任意相依时仍采用较宽证书",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-joint",
  "kind": "model-result",
  "limitations": "共同候选清洁门和三条线的独立高斯律",
  "needle": "[-7.50,-1.001]",
  "sources": [
    {
      "artifact": "se-old",
      "lineage": "原刊或冻结观测、固定响应核及可重放证书",
      "locator": "全域八段证书"
    },
    {
      "artifact": "se-base",
      "lineage": "原刊或冻结观测、固定响应核及可重放证书",
      "locator": "[-1,-0.94]闭排除"
    },
    {
      "artifact": "se-extra",
      "lineage": "原刊或冻结观测、固定响应核及可重放证书",
      "locator": "[-1.001,-1]闭排除"
    }
  ],
  "type": "claim"
}
```

### Check se-near-boundary

```json
{
  "alternative": "候选权的反差很高，真实响应须核定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-near-boundary",
  "kind": "model-result",
  "limitations": "同一套响应的可行见证",
  "needle": "4.69319892",
  "sources": [
    {
      "artifact": "se-witness",
      "lineage": "原刊或冻结观测、固定响应核及可重放证书",
      "locator": "73 个有理正权和四维联合残差"
    }
  ],
  "type": "claim"
}
```

### Check se-dependence

```json
{
  "alternative": "四维独立模型沿新排除树",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-dependence",
  "kind": "model-result",
  "limitations": "原边缘误差，固定曝光，已知目标相关 0.041",
  "needle": "4.71793365",
  "sources": [
    {
      "artifact": "se-dependence",
      "lineage": "原刊或冻结观测、固定响应核及可重放证书",
      "locator": "joint_q_stated_rho_interval"
    }
  ],
  "type": "claim"
}
```

### Check pr-power

```json
{
  "alternative": "近完全反相关正证使用另一响应核",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "pr-power",
  "kind": "model-result",
  "limitations": "清洁真门和所证连续有序权族",
  "needle": "53.0472",
  "sources": [
    {
      "artifact": "pr-power",
      "lineage": "原刊或冻结观测、固定响应核及可重放证书",
      "locator": "closed_response_family.strict_repeat_upper_all_rho_target_only"
    }
  ],
  "type": "claim"
}
```

### Check au-finite

```json
{
  "alternative": "真实曝光和 5% 残留未经分选确认",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "au-finite",
  "kind": "model-result",
  "limitations": "原高斯边缘及有序权和残留充分条件",
  "needle": "[-39,+0.07]",
  "sources": [
    {
      "artifact": "au-response",
      "lineage": "原刊或冻结观测、固定响应核及可重放证书",
      "locator": "robust_tail_exclusion.closed_outer_delta_support"
    },
    {
      "artifact": "au-display",
      "lineage": "原刊或冻结观测、固定响应核及可重放证书",
      "locator": "两项原展示峰心盒宽"
    }
  ],
  "type": "claim"
}
```

### Check se419-fraction

```json
{
  "alternative": "未使用角比为该份额建立额外界",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se419-fraction",
  "kind": "model-result",
  "limitations": "候选清洁末端门、刊表负小幅比支及原偏振高斯边缘",
  "needle": "2.9369",
  "sources": [
    {
      "artifact": "se419-cap",
      "lineage": "原刊或冻结观测、固定响应核及可重放证书",
      "locator": "0.166 全域证书"
    },
    {
      "artifact": "response-status",
      "lineage": "原刊或冻结观测、固定响应核及可重放证书",
      "locator": "B26_419p1 的原偏振份额阈值"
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
    "original-bound",
    "se-joint",
    "se-near-boundary",
    "se-dependence",
    "pr-power",
    "au-finite",
    "se419-fraction"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "report-source",
    "scope",
    "original40",
    "overview",
    "response-status",
    "se-old",
    "se-base",
    "se-extra",
    "se-witness",
    "se-dependence",
    "pr-power",
    "au-response",
    "au-display",
    "se419-cap"
  ],
  "type": "audit"
}
```

### Check pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "pdf-check",
  "pages": 3,
  "type": "pdf"
}
```

### Check visual-check

```json
{
  "artifact": "visual",
  "id": "visual-check",
  "pages": 3,
  "scope": "visual",
  "targets": [
    "report-source",
    "report-pdf",
    "figure"
  ],
  "type": "audit"
}
```

### Check build-check

```json
{
  "artifact": "latex-log",
  "binding_artifact": "build-record",
  "id": "build-check",
  "required_text": "Output written on",
  "targets": [
    "report-source",
    "report-pdf",
    "figure",
    "latex-log"
  ],
  "type": "build-log"
}
```
