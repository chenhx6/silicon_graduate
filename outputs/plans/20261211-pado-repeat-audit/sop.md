<!-- auto-generated from report contract; do not edit -->
# P–ADO 单点重复精度与响应核验

Contract: pado-repeat-audit-20261211 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| input | - | 原数据 | input |
| science | - | 科学结果 | science |
| delivery | - | 交付核验 | delivery |

## Execution contracts

### Node input

| Field | Value |
| --- | --- |
| reader_question | 按哪组原实验和注入验收？ |
| metric_ids | injection-count, repeat-exclusion-count |
| evidence_ids | question, ledger |
| presentation | 中文稿、逐例证书与实际 PDF 核对 |
| acceptance | original-count, excluded-count |
| depends_on |  |
| owner | Codex integrator |
| inputs | question, ledger, acceptance |
| outputs |  |

### Node science

| Field | Value |
| --- | --- |
| reader_question | 严格重复何时达标，真实条件如何核对？ |
| metric_ids |  |
| evidence_ids | question, ledger, previous, upper, lower, alias, n01, se671, se671-upper, se-counts, se-original, controls, se-box, se-witness |
| presentation | 中文稿、逐例证书与实际 PDF 核对 |
| acceptance | opposite-sign, repeat-tool, repeat-math, n01-band, se671-band, se671-real, se671-counts, se-ordered, se-scalar, science-check |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, upper, lower, alias, n01, se671, se671-upper, se-counts, se-original, controls, se-box, se-witness |
| outputs | report, paper |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 文稿、图件和每页验收在哪里？ |
| metric_ids |  |
| evidence_ids | report, paper, alias-figure, repeat-figure, control-figure, manifest, package |
| presentation | 中文稿、逐例证书与实际 PDF 核对 |
| acceptance | report-figures, report-pdf-check, report-compile, report-pages, paper-figures, paper-pdf-check, paper-compile, paper-pages |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, alias-figure, repeat-figure, control-figure, manifest, package |
| outputs | report-pdf, report-log, report-build, report-visual, paper-pdf, paper-log, paper-build, paper-visual |

## Metric definitions

### Metric injection-count

| Field | Value |
| --- | --- |
| definition | 冻结原注入误差档数 |
| numerator | 一档按一行计 |
| denominator | 冻结原注入集合 |
| grain | 各原几何和两档误差 |
| time_window | 2026-12-11 |
| missing_rule | 纯多极和缺项另列 |
| unit | 个 |

```json
{
  "artifact": "ledger",
  "pointer": "/injection_cases"
}
```

### Metric repeat-exclusion-count

| Field | Value |
| --- | --- |
| definition | 冻结规则在已知零相关下的重复精度排除行数 |
| numerator | 重复定量上界低于68.27% |
| denominator | 54行原名义输入 |
| grain | 单行固定原误差 |
| time_window | 2026-12-11 |
| missing_rule | 无上界的条目不能计为排除 |
| unit | 行 |

```json
{
  "artifact": "ledger",
  "pointer": "/frozen_rule_repeat_audit_20261211/repeat_excluded_count_known_rho_zero"
}
```

## Acceptance checks

### Check original-count

```json
{
  "artifact": "acceptance",
  "id": "original-count",
  "metric_id": "injection-count",
  "selector": {
    "prefix": "冻结验收共有 ",
    "suffix": " 个注入"
  },
  "type": "metric"
}
```

### Check excluded-count

```json
{
  "artifact": "acceptance",
  "id": "excluded-count",
  "metric_id": "repeat-exclusion-count",
  "selector": {
    "prefix": "冻结通用规则排除 ",
    "suffix": " 行的严格重复"
  },
  "type": "metric"
}
```

### Check opposite-sign

```json
{
  "alternative": "不同选门的实验响应须单独核对",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "opposite-sign",
  "kind": "model-result",
  "limitations": "有限取向、原旧角组和共同观测律",
  "needle": "-0.464358",
  "sources": [
    {
      "artifact": "alias",
      "lineage": "锁定模型和数值证书",
      "locator": "cases/O09"
    }
  ],
  "type": "claim"
}
```

### Check repeat-tool

```json
{
  "alternative": "移动区间规则有独立条件正证书",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "repeat-tool",
  "kind": "model-result",
  "limitations": "冻结扫掠规则和已知零相关",
  "needle": "63.1434",
  "sources": [
    {
      "artifact": "upper",
      "lineage": "锁定模型和数值证书",
      "locator": "rows/N06_P20"
    }
  ],
  "type": "claim"
}
```

### Check repeat-math

```json
{
  "alternative": "有限深度程序可能额外保留未决幅比格",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "repeat-math",
  "kind": "model-result",
  "limitations": "数学扫掠集合与原低误差档",
  "needle": "70.39177",
  "sources": [
    {
      "artifact": "lower",
      "lineage": "锁定模型和数值证书",
      "locator": "strict_probability_lower_exact"
    }
  ],
  "type": "claim"
}
```

### Check n01-band

```json
{
  "alternative": "相邻排除区域使用规则无关的上界",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "n01-band",
  "kind": "model-result",
  "limitations": "固定名义响应和指定强负相关带",
  "needle": "68.53964",
  "sources": [
    {
      "artifact": "n01",
      "lineage": "锁定模型和数值证书",
      "locator": "positive rule and strict probability lower"
    }
  ],
  "type": "claim"
}
```

### Check se671-band

```json
{
  "alternative": "实际协方差和门权未知",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "se671-band",
  "kind": "model-result",
  "limitations": "原误差和声明的闭相关子带",
  "needle": "68.2801932",
  "sources": [
    {
      "artifact": "se671",
      "lineage": "锁定模型和数值证书",
      "locator": "strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check se671-real

```json
{
  "alternative": "名义反演为 +0.22254",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se671-real",
  "kind": "direct-report",
  "limitations": "文献报告值，非 P–ADO 名义模型的估计",
  "needle": "+0.52",
  "sources": [
    {
      "artifact": "se-original",
      "lineage": "原发表数据",
      "locator": "PDF 16 表 I，671.8(7)"
    }
  ],
  "type": "claim"
}
```

### Check se671-counts

```json
{
  "alternative": "共用本底和事例权可改变相关",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "se671-counts",
  "kind": "model-result",
  "limitations": "清洁一阶泊松计数及等单台有效曝光",
  "needle": "0.7345",
  "sources": [
    {
      "artifact": "se-counts",
      "lineage": "锁定模型和数值证书",
      "locator": "count_checks / angular_count_scale=4/3"
    }
  ],
  "type": "claim"
}
```

### Check se-ordered

```json
{
  "alternative": "不同门与归一或重叠须实测核对",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "se-ordered",
  "kind": "model-result",
  "limitations": "两个固定响应和清洁独立的唯一入选事例",
  "needle": "85 个",
  "sources": [
    {
      "artifact": "controls",
      "lineage": "锁定模型和数值证书",
      "locator": "two_cell/unrestricted_two_cells"
    }
  ],
  "type": "claim"
}
```

### Check se-scalar

```json
{
  "alternative": "实际响应还可出现两套有序权重",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se-scalar",
  "kind": "model-result",
  "limitations": "固定名义标定族和未知相关带",
  "needle": "68.2730289",
  "sources": [
    {
      "artifact": "se-box",
      "lineage": "锁定模型和数值证书",
      "locator": "strict_repeat_lower"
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
    "opposite-sign",
    "repeat-tool",
    "repeat-math",
    "n01-band",
    "se671-band",
    "se671-real",
    "se671-counts",
    "se-ordered",
    "se-scalar"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "question",
    "ledger",
    "upper",
    "lower",
    "alias",
    "n01",
    "se671",
    "se671-upper",
    "se-counts",
    "se-original",
    "controls",
    "se-box",
    "se-witness"
  ],
  "type": "audit"
}
```

### Check report-figures

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "alias-figure",
      "label": "inverse-examples.pdf"
    },
    {
      "artifact": "repeat-figure",
      "label": "repeat-precision.pdf"
    },
    {
      "artifact": "control-figure",
      "label": "frontier-and-calibration.pdf"
    }
  ],
  "id": "report-figures",
  "type": "references"
}
```

### Check report-pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf-check",
  "pages": 6,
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
    "alias-figure",
    "repeat-figure",
    "control-figure",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check report-pages

```json
{
  "artifact": "report-visual",
  "id": "report-pages",
  "pages": 6,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "alias-figure",
    "repeat-figure",
    "control-figure"
  ],
  "type": "audit"
}
```

### Check paper-figures

```json
{
  "artifact": "paper",
  "figures": [
    {
      "artifact": "alias-figure",
      "label": "inverse-examples.pdf"
    },
    {
      "artifact": "repeat-figure",
      "label": "repeat-precision.pdf"
    },
    {
      "artifact": "control-figure",
      "label": "frontier-and-calibration.pdf"
    }
  ],
  "id": "paper-figures",
  "type": "references"
}
```

### Check paper-pdf-check

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pdf-check",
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
    "alias-figure",
    "repeat-figure",
    "control-figure",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-pages

```json
{
  "artifact": "paper-visual",
  "id": "paper-pages",
  "pages": 6,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "alias-figure",
    "repeat-figure",
    "control-figure"
  ],
  "type": "audit"
}
```
