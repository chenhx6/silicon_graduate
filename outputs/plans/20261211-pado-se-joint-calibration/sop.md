<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的有限标定与重复精度

Contract: pado-se-joint-calibration-20261211 / 1.0.0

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
| evidence_ids | question, ledger, previous, alias, o05-positive, o05-negative, se-calibration, se-repeat, pr-2deg, pr-alias, pr-instrument, au-separated, au-count, au-varying, joint-a, joint-b, joint-rho, joint-combined, joint-example, joint-low-count, joint-transfer, joint-error-check, fixed-band |
| presentation | 中文稿、逐例证书与实际 PDF 核对 |
| acceptance | opposite-sign, se-center-budget, se-repeat-valid, pr-alias-valid, au-separated-valid, au-contamination, o05-uniform, science-check, a-active, joint-coverage, joint-center, small-rho-joint, low-clean-count, scale-alias, published-errors |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, alias, o05-positive, o05-negative, se-calibration, se-repeat, pr-2deg, pr-alias, pr-instrument, au-separated, au-count, au-varying, joint-a, joint-b, joint-rho, joint-combined, joint-example, joint-low-count, joint-transfer, joint-error-check, fixed-band |
| outputs | report, paper |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 文稿、图件和每页验收在哪里？ |
| metric_ids |  |
| evidence_ids | report, paper, alias-figure, control-figure, manifest, package, joint-figure |
| presentation | 中文稿、逐例证书与实际 PDF 核对 |
| acceptance | report-figures, report-pdf-check, report-compile, report-pages, paper-figures, paper-pdf-check, paper-compile, paper-pages |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, alias-figure, control-figure, manifest, package, joint-figure |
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
    "o05-uniform",
    "a-active",
    "joint-coverage",
    "joint-center",
    "small-rho-joint",
    "low-clean-count",
    "scale-alias",
    "published-errors"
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
    "au-varying",
    "joint-a",
    "joint-b",
    "joint-rho",
    "joint-combined",
    "joint-example",
    "joint-low-count",
    "joint-transfer",
    "joint-error-check",
    "fixed-band"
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
    },
    {
      "artifact": "joint-figure",
      "label": "joint-calibration.pdf"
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
    "control-figure",
    "report-log",
    "joint-figure"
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
    "control-figure",
    "joint-figure"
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
      "artifact": "joint-figure",
      "label": "joint-calibration.pdf"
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
    "paper-log",
    "joint-figure"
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
    "joint-figure"
  ],
  "type": "audit"
}
```

### Check a-active

```json
{
  "alternative": "实际实验响应与统计律须经原分选核对",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "a-active",
  "kind": "model-result",
  "limitations": "原读数、候选 A、清洁纯控制计数与已知零相关",
  "needle": "82.77686",
  "sources": [
    {
      "artifact": "joint-a",
      "lineage": "原误差、归档结算及重复模型",
      "locator": "/strict_joint_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check joint-coverage

```json
{
  "alternative": "实际实验响应与统计律须经原分选核对",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "joint-coverage",
  "kind": "model-result",
  "limitations": "冻结时序、原误差和声明曝光转用",
  "needle": "68.33329",
  "sources": [
    {
      "artifact": "joint-combined",
      "lineage": "原误差、归档结算及重复模型",
      "locator": "/uniform_coverage_lower"
    }
  ],
  "type": "claim"
}
```

### Check joint-center

```json
{
  "alternative": "实际实验响应与统计律须经原分选核对",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "joint-center",
  "kind": "model-result",
  "limitations": "原读数配构造纯控制表",
  "needle": "-2.597403",
  "sources": [
    {
      "artifact": "joint-example",
      "lineage": "原误差、归档结算及重复模型",
      "locator": "/unique_joint_best_delta_enclosure"
    }
  ],
  "type": "claim"
}
```

### Check small-rho-joint

```json
{
  "alternative": "实际实验响应与统计律须经原分选核对",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "small-rho-joint",
  "kind": "model-result",
  "limitations": "曝光及相关均在声明的闭带内",
  "needle": "72.96141",
  "sources": [
    {
      "artifact": "joint-rho",
      "lineage": "原误差、归档结算及重复模型",
      "locator": "/count_design/strict_joint_repeat_lower_at_B"
    }
  ],
  "type": "claim"
}
```

### Check low-clean-count

```json
{
  "alternative": "实际实验响应与统计律须经原分选核对",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "low-clean-count",
  "kind": "model-result",
  "limitations": "固定清洁总数、原高斯律和条件独立",
  "needle": "68.19342",
  "sources": [
    {
      "artifact": "joint-low-count",
      "lineage": "原误差、归档结算及重复模型",
      "locator": "/bounds/B_L_full_NP_at_50/dual_value"
    }
  ],
  "type": "claim"
}
```

### Check scale-alias

```json
{
  "alternative": "实际实验响应与统计律须经原分选核对",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "scale-alias",
  "kind": "model-result",
  "limitations": "目标尺度可独立变化，原共同误差律和纯控制计数律",
  "needle": "0.828215089",
  "sources": [
    {
      "artifact": "joint-transfer",
      "lineage": "原误差、归档结算及重复模型",
      "locator": "/exact_alias"
    }
  ],
  "type": "claim"
}
```

### Check published-errors

```json
{
  "alternative": "实际实验响应与统计律须经原分选核对",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "published-errors",
  "kind": "model-result",
  "limitations": "无本底无权重的泊松等效计数诊断",
  "needle": "23461",
  "sources": [
    {
      "artifact": "joint-error-check",
      "lineage": "原误差、归档结算及重复模型",
      "locator": "/polarization_total_equivalent_count"
    }
  ],
  "type": "claim"
}
```
