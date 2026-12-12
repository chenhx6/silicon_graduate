<!-- auto-generated from report contract; do not edit -->
# 《原子核物理评论》原误差固定门作者稿修订

Contract: pado-npr-clean-gate-revision-20261212 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| science | - | 原证据与稿件对应 | evidence |
| delivery | - | 源文件、正文与排版 | layout |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 原条件下可以核定何种精度？ |
| metric_ids |  |
| evidence_ids | scope, original40, se, rho, se-audit, pr, au, half, o09, overview, ledger, tex-package, research-package |
| presentation | 固定响应正反例、跨相关与原O09的宽度 |
| acceptance | orig-policy, se-condition, se-correlation, pr-condition, au-ceiling, science-check |
| depends_on |  |
| owner | Codex |
| inputs | scope, original40, se, rho, se-audit, pr, au, half, o09, overview, ledger, tex-package, research-package |
| outputs | report-source, science |

### Node layout

| Field | Value |
| --- | --- |
| reader_question | 端点与上下界能否由图段辨认？ |
| metric_ids |  |
| evidence_ids | figure |
| presentation | 七页作者稿、双语摘要和分支图 |
| acceptance | pdf-check, build-check, visual-check |
| depends_on | evidence |
| owner | Codex |
| inputs | report-source, figure |
| outputs | report-pdf, latex-log, build-record, visual |

## Metric definitions

## Acceptance checks

### Check orig-policy

```json
{
  "alternative": "其它已声明的相关律另验",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "orig-policy",
  "kind": "model-result",
  "limitations": "冻结两原几何和原两误差档",
  "needle": "另 36 档受逐态覆盖约束而不可达",
  "sources": [
    {
      "artifact": "original40",
      "lineage": "有哈希冻结原件、响应或连续证书",
      "locator": "四例及 36 个规则无关排除"
    }
  ],
  "type": "claim"
}
```

### Check se-condition

```json
{
  "alternative": "开放曝光时仍有旧条件别解",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-condition",
  "kind": "model-result",
  "limitations": "固定候选清洁末端门和原零相关高斯误差",
  "needle": "79.49955",
  "sources": [
    {
      "artifact": "se",
      "lineage": "有哈希冻结原件、响应或连续证书",
      "locator": "strict_original_generator_repeat_lower"
    },
    {
      "artifact": "se-audit",
      "lineage": "有哈希冻结原件、响应或连续证书",
      "locator": "Rules 10197"
    }
  ],
  "type": "claim"
}
```

### Check se-correlation

```json
{
  "alternative": "其它协方差或有序权需独立检验",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-correlation",
  "kind": "model-result",
  "limitations": "固定候选门，联合高斯相关在 [-0.40,0.40]",
  "needle": "78.52249",
  "sources": [
    {
      "artifact": "rho",
      "lineage": "有哈希冻结原件、响应或连续证书",
      "locator": "strict_repeat_uniform_lower"
    }
  ],
  "type": "claim"
}
```

### Check pr-condition

```json
{
  "alternative": "实际角比门及逐环曝光未被确认",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "pr-condition",
  "kind": "model-result",
  "limitations": "450.2 清洁下游混合门的声明候选权",
  "needle": "54.7405",
  "sources": [
    {
      "artifact": "pr",
      "lineage": "有哈希冻结原件、响应或连续证书",
      "locator": "all_gaussian_correlations_power"
    }
  ],
  "type": "claim"
}
```

### Check au-ceiling

```json
{
  "alternative": "真实逐线曝光未核定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "au-ceiling",
  "kind": "model-result",
  "limitations": "462.01 的已声明固定清洁候选响应",
  "needle": "40.31508",
  "sources": [
    {
      "artifact": "au",
      "lineage": "有哈希冻结原件、响应或连续证书",
      "locator": "all_rho_strict_exclusion.strict_repeat_upper"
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
    "orig-policy",
    "se-condition",
    "se-correlation",
    "pr-condition",
    "au-ceiling"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "report-source",
    "scope",
    "original40",
    "se",
    "rho",
    "se-audit",
    "pr",
    "au",
    "half",
    "o09",
    "overview",
    "ledger",
    "tex-package",
    "research-package"
  ],
  "type": "audit"
}
```

### Check pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "pdf-check",
  "pages": 7,
  "type": "pdf"
}
```

### Check visual-check

```json
{
  "artifact": "visual",
  "id": "visual-check",
  "pages": 7,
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
