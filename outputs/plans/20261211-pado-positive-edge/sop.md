<!-- auto-generated from report contract; do not edit -->
# P–ADO 单点的相关边界和符合响应核验

Contract: pado-positive-edge-20261211 / 1.0.0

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
| evidence_ids | numbers, question, ledger, previous, alias, o07, se895, au462, au-counts, se-original, controls, se-nndc |
| presentation | 中文稿、逐例证书与实际 PDF 核对 |
| acceptance | opposite-sign, o07-all, se895-pass, se895-measured, au-real-gate, ordered-result, science-check |
| depends_on | input |
| owner | Codex integrator |
| inputs | numbers, question, ledger, previous, alias, o07, se895, au462, au-counts, se-original, controls, se-nndc |
| outputs | report, paper |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 文稿、图件和每页验收在哪里？ |
| metric_ids |  |
| evidence_ids | report, paper, alias-figure, repeat-figure, control-figure, manifest, package, numbers |
| presentation | 中文稿、逐例证书与实际 PDF 核对 |
| acceptance | report-figures, report-pdf-check, report-compile, report-pages, paper-figures, paper-pdf-check, paper-compile, paper-pages |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, alias-figure, repeat-figure, control-figure, manifest, package, numbers |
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
| definition | 全部已知共同固定高斯相关下的规则无关排除注入档数 |
| numerator | 全相关严格上界小于68.27% |
| denominator | 40档原注入 |
| grain | 单行固定原误差与几何 |
| time_window | 2026-12-11 |
| missing_rule | 只计连续覆盖整个闭相关域 |
| unit | 档 |

```json
{
  "artifact": "ledger",
  "pointer": "/all_correlations_excluded_with_recorded_rivals/truth injection"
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
    "prefix": "全部相关排除已证 ",
    "suffix": " 档注入"
  },
  "type": "metric"
}
```

### Check opposite-sign

```json
{
  "alternative": "实际分选响应须单独核对",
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

### Check o07-all

```json
{
  "alternative": "原点唯一时仍受相近竞争态限制",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "o07-all",
  "kind": "model-result",
  "limitations": "原注入共同固定高斯和单点覆盖",
  "needle": "65.23126",
  "sources": [
    {
      "artifact": "o07",
      "lineage": "锁定模型和数值证书",
      "locator": "strict_repeat_upper_all_known_common_gaussian_rho"
    }
  ],
  "type": "claim"
}
```

### Check se895-pass

```json
{
  "alternative": "源事例不支持直接把条件值作为实测结果",
  "artifact": "numbers",
  "audit_id": "science-check",
  "id": "se895-pass",
  "kind": "model-result",
  "limitations": "固定名义点角响应，发表误差及指定相关带",
  "needle": "68.99557",
  "sources": [
    {
      "artifact": "se895",
      "lineage": "锁定模型和数值证书",
      "locator": "strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check se895-measured

```json
{
  "alternative": "本工作名义单光子反演采用完整取向",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se895-measured",
  "kind": "direct-report",
  "limitations": "文献报告值和原两项输入",
  "needle": "+0.06",
  "sources": [
    {
      "artifact": "se-original",
      "lineage": "原发表数据",
      "locator": "PDF 16 表 I，895.2(7)"
    }
  ],
  "type": "claim"
}
```

### Check au-real-gate

```json
{
  "alternative": "真实翼窗的清洁份额仍须核对",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "au-real-gate",
  "kind": "model-result",
  "limitations": "清洁 316.50 级联，固定权和共同高斯误差",
  "needle": "54.966",
  "sources": [
    {
      "artifact": "au462",
      "lineage": "锁定模型和数值证书",
      "locator": "strict_repeat_upper"
    }
  ],
  "type": "claim"
}
```

### Check ordered-result

```json
{
  "alternative": "本次没有该分选的真实两方向净峰",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "ordered-result",
  "kind": "model-result",
  "limitations": "两个固定响应的条件正反比",
  "needle": "3.157",
  "sources": [
    {
      "artifact": "controls",
      "lineage": "锁定模型和数值证书",
      "locator": "checks/157_to_90_over_reverse"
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
    "o07-all",
    "se895-pass",
    "se895-measured",
    "au-real-gate",
    "ordered-result"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "numbers",
    "question",
    "ledger",
    "alias",
    "o07",
    "se895",
    "au462",
    "au-counts",
    "se-original",
    "controls",
    "se-nndc"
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
      "label": "correlation-and-counts.pdf"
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
  "pages": 7,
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
    "numbers",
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
  "pages": 7,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "numbers",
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
      "label": "correlation-and-counts.pdf"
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
  "pages": 7,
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
    "numbers",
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
  "pages": 7,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "numbers",
    "alias-figure",
    "repeat-figure",
    "control-figure"
  ],
  "type": "audit"
}
```
