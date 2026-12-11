<!-- auto-generated from report contract; do not edit -->
# P–ADO 单点的标定精度、有限响应与逐次验收

Contract: pado-response-robustness-20261211 / 1.0.0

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
| evidence_ids | question, ledger, previous, alias, o05-positive, o05-negative, se-calibration, se-repeat, pr-2deg, pr-alias, pr-instrument, au-separated, au-count, au-varying |
| presentation | 中文稿、逐例证书与实际 PDF 核对 |
| acceptance | opposite-sign, se-center-budget, se-repeat-valid, pr-alias-valid, au-separated-valid, au-contamination, o05-uniform, science-check |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, alias, o05-positive, o05-negative, se-calibration, se-repeat, pr-2deg, pr-alias, pr-instrument, au-separated, au-count, au-varying |
| outputs | report, paper |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 文稿、图件和每页验收在哪里？ |
| metric_ids |  |
| evidence_ids | report, paper, alias-figure, control-figure, manifest, package |
| presentation | 中文稿、逐例证书与实际 PDF 核对 |
| acceptance | report-figures, report-pdf-check, report-compile, report-pages, paper-figures, paper-pdf-check, paper-compile, paper-pages |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, alias-figure, control-figure, manifest, package |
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
  "alternative": "其余条件可分别核验",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "opposite-sign",
  "kind": "model-result",
  "limitations": "有限取向和原共同观测律",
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

### Check se-center-budget

```json
{
  "alternative": "不是逐次重复精度",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "se-center-budget",
  "kind": "model-result",
  "limitations": "指定有序响应、条件标定盒及原点",
  "needle": "0.772",
  "sources": [
    {
      "artifact": "se-calibration",
      "lineage": "锁定模型和数值证书",
      "locator": "witnesses/B/uniform_exposure_good"
    }
  ],
  "type": "claim"
}
```

### Check se-repeat-valid

```json
{
  "alternative": "真实有序净峰和响应转用尚未核定",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "se-repeat-valid",
  "kind": "model-result",
  "limitations": "固定候选 B 的精确门响应和原零相关误差",
  "needle": "69.35324",
  "sources": [
    {
      "artifact": "se-repeat",
      "lineage": "锁定模型和数值证书",
      "locator": "strict_repeat_probability_lower"
    }
  ],
  "type": "claim"
}
```

### Check pr-alias-valid

```json
{
  "alternative": "实际的近环权尚未确定",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "pr-alias-valid",
  "kind": "model-result",
  "limitations": "声明的同一固定有限角响应",
  "needle": "-0.372137",
  "sources": [
    {
      "artifact": "pr-alias",
      "lineage": "锁定模型和数值证书",
      "locator": "verification_two_numerical_formulations"
    }
  ],
  "type": "claim"
}
```

### Check au-separated-valid

```json
{
  "alternative": "实际翼窗与污染须核对",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "au-separated-valid",
  "kind": "model-result",
  "limitations": "清洁真门、完全独立近角权和已知共律",
  "needle": "58.89326",
  "sources": [
    {
      "artifact": "au-separated",
      "lineage": "锁定模型和数值证书",
      "locator": "strict_repeat_method_independent_upper"
    }
  ],
  "type": "claim"
}
```

### Check au-contamination

```json
{
  "alternative": "真实翼窗分选污染份额未测得",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "au-contamination",
  "kind": "model-result",
  "limitations": "校正后污染分量可随物理态变化且在规定盒内",
  "needle": "61.97408",
  "sources": [
    {
      "artifact": "au-varying",
      "lineage": "锁定模型和数值证书",
      "locator": "strict_repeat_method_independent_upper"
    }
  ],
  "type": "claim"
}
```

### Check o05-uniform

```json
{
  "alternative": "使用须知范围",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "o05-uniform",
  "kind": "model-result",
  "limitations": "原共同取向响应和原正态误差",
  "needle": "0.22975",
  "sources": [
    {
      "artifact": "o05-positive",
      "lineage": "锁定模型和数值证书",
      "locator": "rho_exact"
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
    "se-center-budget",
    "se-repeat-valid",
    "pr-alias-valid",
    "au-separated-valid",
    "au-contamination",
    "o05-uniform"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "question",
    "ledger",
    "alias",
    "o05-positive",
    "o05-negative",
    "se-calibration",
    "se-repeat",
    "pr-2deg",
    "pr-alias",
    "pr-instrument",
    "au-separated",
    "au-count",
    "au-varying"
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
      "artifact": "control-figure",
      "label": "response-calibration.pdf"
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
  "pages": 4,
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
  "pages": 4,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "alias-figure",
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
      "artifact": "control-figure",
      "label": "response-calibration.pdf"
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
  "pages": 5,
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
  "pages": 5,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "alias-figure",
    "control-figure"
  ],
  "type": "audit"
}
```
