<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的严格精度边界与 Au 双线控制

Contract: pado-frontier-au-control-20261212 / 1.0.0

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
| evidence_ids | question, ledger, positive, negative, expected, independent, alias, au |
| presentation | 原两角组的联合认证、回退和实验响应证据 |
| acceptance | positive-bound, precision-upper, average-P10, average-P20, increment-P10, fibre-cross-check, original-alias, au-control-gap, au-transfer, au-image-boundary, science-audit |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, positive, negative, expected, independent, alias, au |
| outputs | report, paper |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 图文文稿和正文证书能否复算？ |
| metric_ids |  |
| evidence_ids | report, paper, reporting, intervals, comparison, new-evidence, package, manifest |
| presentation | 源码包、PDF 逐页核验 |
| acceptance | report-figures, report-pdf, report-build, report-review, paper-figures, paper-pdf, paper-build, paper-review |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, reporting, intervals, comparison, new-evidence, package, manifest |
| outputs | report-pdf, paper-pdf, report-log, paper-log, report-build, paper-build, report-audit, paper-audit |

## Metric definitions

### Metric injection-count

| Field | Value |
| --- | --- |
| definition | 原真值及误差组合数 |
| numerator | 每种误差按单独一行 |
| denominator | 原两角组两档误差 |
| grain | 固定注入 |
| time_window | 2026-12-12 |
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

### Check positive-bound

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "positive-bound",
  "kind": "model-result",
  "limitations": "原 26° 最末共用表及原两档标准差中的 P10",
  "needle": "68.27025",
  "sources": [
    {
      "artifact": "positive",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/original_CI/N07/strict_repeat_lower_upper"
    }
  ],
  "type": "claim"
}
```

### Check precision-upper

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "precision-upper",
  "kind": "model-result",
  "limitations": "已知相关也适用的共同 Gaussian 规则上界",
  "needle": "68.26986608",
  "sources": [
    {
      "artifact": "negative",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/closed_slabs"
    }
  ],
  "type": "claim"
}
```

### Check average-P10

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "average-P10",
  "kind": "model-result",
  "limitations": "原零相关及两物理取向共同覆盖",
  "needle": "76.07897",
  "sources": [
    {
      "artifact": "expected",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/rows/O09_P10/combined_expected_angular_length_lower_deg"
    }
  ],
  "type": "claim"
}
```

### Check average-P20

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "average-P20",
  "kind": "model-result",
  "limitations": "原 P20 工作律",
  "needle": "84.44316",
  "sources": [
    {
      "artifact": "expected",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/rows/O09_P20/combined_expected_angular_length_lower_deg"
    }
  ],
  "type": "claim"
}
```

### Check increment-P10

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "increment-P10",
  "kind": "model-result",
  "limitations": "相对逐幅值全域最优单取向的严格提升",
  "needle": "0.39781",
  "sources": [
    {
      "artifact": "expected",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/rows/O09_P10/strict_gain_over_ideal_single_witness_integral_deg_lower"
    }
  ],
  "type": "claim"
}
```

### Check fibre-cross-check

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "fibre-cross-check",
  "kind": "model-result",
  "limitations": "特定幅比和两个取向的有限误差诊断",
  "needle": "7.38",
  "sources": [
    {
      "artifact": "independent",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/rows/O09_P10/single_witness_event_other_endpoint_coverage"
    }
  ],
  "type": "claim"
}
```

### Check original-alias

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "original-alias",
  "kind": "model-result",
  "limitations": "异号、等均值且同误差律",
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

### Check au-control-gap

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "au-control-gap",
  "kind": "model-result",
  "limitations": "清洁真门与共同近角曝光的条件范围",
  "needle": "0.26714",
  "sources": [
    {
      "artifact": "au",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/conditional_response/transfer/extra_R_gain_0"
    }
  ],
  "type": "claim"
}
```

### Check au-transfer

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "au-transfer",
  "kind": "model-result",
  "limitations": "另保留角比归一漂移容许值",
  "needle": "3.41",
  "sources": [
    {
      "artifact": "au",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/conditional_response/transfer/extra_R_gain_0.03"
    }
  ],
  "type": "claim"
}
```

### Check au-image-boundary

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "au-image-boundary",
  "kind": "model-result",
  "limitations": "刊图位图敏感性，不是实验覆盖",
  "needle": "1.655",
  "sources": [
    {
      "artifact": "au",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/publication_image"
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
    "positive-bound",
    "precision-upper",
    "average-P10",
    "average-P20",
    "increment-P10",
    "fibre-cross-check",
    "original-alias",
    "au-control-gap",
    "au-transfer",
    "au-image-boundary"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "question",
    "ledger",
    "positive",
    "negative",
    "expected",
    "independent",
    "alias",
    "au"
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
      "artifact": "new-evidence",
      "label": "new-evidence.pdf"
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
    "new-evidence"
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
    "new-evidence"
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
    },
    {
      "artifact": "new-evidence",
      "label": "new-evidence.pdf"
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
  "pages": 6,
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
    "new-evidence",
    "reporting",
    "intervals",
    "comparison"
  ],
  "type": "build-log"
}
```

### Check paper-review

```json
{
  "artifact": "paper-audit",
  "id": "paper-review",
  "pages": 6,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "new-evidence",
    "reporting",
    "intervals",
    "comparison"
  ],
  "type": "audit"
}
```
