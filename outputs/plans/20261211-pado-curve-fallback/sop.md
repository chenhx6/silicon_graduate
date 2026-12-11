<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 取向校准及原误差精度续研

Contract: pado-curve-fallback-20261211 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| input | - | 冻结输入 | input |
| science | - | 科学核验 | science |
| delivery | - | 中文交付 | delivery |

## Execution contracts

### Node input

| Field | Value |
| --- | --- |
| reader_question | 是否保留原观测与全验收行？ |
| metric_ids | injection-count |
| evidence_ids | question, ledger, acceptance |
| presentation | 原课题与冻结台账 |
| acceptance | original-count, summary-render |
| depends_on |  |
| owner | Codex integrator |
| inputs | question, ledger, acceptance |
| outputs |  |

### Node science

| Field | Value |
| --- | --- |
| reader_question | 共同规则的覆盖和可达精度是什么？ |
| metric_ids |  |
| evidence_ids | question, ledger, published-se, fine, east, west, lengths, proof-notes, weak, alias, se |
| presentation | 原两角组的联合认证、回退和实验响应证据 |
| acceptance | refined-coverage, refined-repeat, east-repeat, west-repeat, joint-length, joint-coverage, spin-box, integer-low-power, alias-limit, se-normalization, science-audit |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, published-se, fine, east, west, lengths, proof-notes, weak, alias, se |
| outputs | report, paper |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 图文文稿和正文证书能否复算？ |
| metric_ids |  |
| evidence_ids | report, paper, reporting, intervals, comparison, package, manifest |
| presentation | 源码包、PDF 逐页核验 |
| acceptance | report-figures, report-pdf, report-build, report-review, paper-figures, paper-pdf, paper-build, paper-review |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, reporting, intervals, comparison, package, manifest |
| outputs | report-pdf, paper-pdf, report-log, paper-log, report-build, paper-build, report-audit, paper-audit |

## Metric definitions

### Metric injection-count

| Field | Value |
| --- | --- |
| definition | 原真值及误差组合数 |
| numerator | 每种误差按单独一行 |
| denominator | 原两角组两档误差 |
| grain | 固定注入 |
| time_window | 2026-12-11 |
| missing_rule | 纯多极及缺输入单列 |
| unit | 个 |

```json
{
  "artifact": "ledger",
  "pointer": "/injection_cases"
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

### Check summary-render

```json
{
  "artifact": "acceptance",
  "id": "summary-render",
  "type": "render"
}
```

### Check refined-coverage

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "refined-coverage",
  "kind": "model-result",
  "limitations": "三例共用 26° 末段覆盖",
  "needle": "68.27001",
  "sources": [
    {
      "artifact": "fine",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/global_coverage_lower"
    }
  ],
  "type": "claim"
}
```

### Check refined-repeat

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "refined-repeat",
  "kind": "model-result",
  "limitations": "原标准差和严格窗口，末段",
  "needle": "68.27526",
  "sources": [
    {
      "artifact": "fine",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/original_CI/N07/strict_repeat_lower_upper"
    }
  ],
  "type": "claim"
}
```

### Check east-repeat

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "east-repeat",
  "kind": "model-result",
  "limitations": "同一东段共用表",
  "needle": "68.31537",
  "sources": [
    {
      "artifact": "east",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/original_CI/N07/strict_repeat_lower_upper"
    }
  ],
  "type": "claim"
}
```

### Check west-repeat

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "west-repeat",
  "kind": "model-result",
  "limitations": "同一西段共用表",
  "needle": "88.44269",
  "sources": [
    {
      "artifact": "west",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/original_CI/N06/strict_repeat_lower_upper"
    }
  ],
  "type": "claim"
}
```

### Check joint-length

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "joint-length",
  "kind": "model-result",
  "limitations": "同数值深度外包，仅用于长度比较",
  "needle": "19.06",
  "sources": [
    {
      "artifact": "lengths",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/N01/joint_outer"
    }
  ],
  "type": "claim"
}
```

### Check joint-coverage

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "joint-coverage",
  "kind": "model-result",
  "limitations": "原联合高斯误差且活动漏盖有连续证明",
  "needle": "0.3173",
  "sources": [
    {
      "artifact": "proof-notes",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "联合统计及选择回退的条件秩"
    }
  ],
  "type": "claim"
}
```

### Check spin-box

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "spin-box",
  "kind": "model-result",
  "limitations": "原角组的合成半整数响应",
  "needle": "[0.28,0.31]",
  "sources": [
    {
      "artifact": "weak",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/spin_17_over_2_to_15_over_2/125"
    }
  ],
  "type": "claim"
}
```

### Check integer-low-power

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "integer-low-power",
  "kind": "model-result",
  "limitations": "合成整数自旋，高宽度全相关",
  "needle": "32.05",
  "sources": [
    {
      "artifact": "weak",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/spin_1_to_1_continuous_covariance_plus_one_precision"
    }
  ],
  "type": "claim"
}
```

### Check alias-limit

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "alias-limit",
  "kind": "model-result",
  "limitations": "同均值、同联合律的反例排除全套",
  "needle": "31.73",
  "sources": [
    {
      "artifact": "alias",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "原 O09 P10/P20"
    }
  ],
  "type": "claim"
}
```

### Check se-normalization

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "se-normalization",
  "kind": "model-result",
  "limitations": "实际有序分选及峰纯度待核",
  "needle": "4.589",
  "sources": [
    {
      "artifact": "se",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/branch_check"
    }
  ],
  "type": "claim"
}
```

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "refined-coverage",
    "refined-repeat",
    "east-repeat",
    "west-repeat",
    "joint-length",
    "joint-coverage",
    "spin-box",
    "integer-low-power",
    "alias-limit",
    "se-normalization"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "question",
    "ledger",
    "published-se",
    "fine",
    "east",
    "west",
    "lengths",
    "proof-notes",
    "weak",
    "alias",
    "se"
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
      "artifact": "comparison",
      "label": "comparison.pdf"
    }
  ],
  "id": "report-figures",
  "type": "references"
}
```

### Check report-pdf

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf",
  "pages": 2,
  "type": "pdf"
}
```

### Check report-build

```json
{
  "artifact": "report-log",
  "binding_artifact": "report-build",
  "id": "report-build",
  "required_text": "Output written on",
  "targets": [
    "report",
    "report-pdf",
    "report-log",
    "comparison"
  ],
  "type": "build-log"
}
```

### Check report-review

```json
{
  "artifact": "report-audit",
  "id": "report-review",
  "pages": 2,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "comparison"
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
      "artifact": "reporting",
      "label": "reporting-regions.pdf"
    },
    {
      "artifact": "intervals",
      "label": "precision-and-fallback.pdf"
    },
    {
      "artifact": "comparison",
      "label": "comparison.pdf"
    }
  ],
  "id": "paper-figures",
  "type": "references"
}
```

### Check paper-pdf

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pdf",
  "pages": 5,
  "type": "pdf"
}
```

### Check paper-build

```json
{
  "artifact": "paper-log",
  "binding_artifact": "paper-build",
  "id": "paper-build",
  "required_text": "Output written on",
  "targets": [
    "paper",
    "paper-pdf",
    "paper-log",
    "comparison",
    "reporting",
    "intervals"
  ],
  "type": "build-log"
}
```

### Check paper-review

```json
{
  "artifact": "paper-audit",
  "id": "paper-review",
  "pages": 5,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "comparison",
    "reporting",
    "intervals"
  ],
  "type": "audit"
}
```
