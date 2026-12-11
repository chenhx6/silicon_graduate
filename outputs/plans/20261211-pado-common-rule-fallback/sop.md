<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 共用报告与回退反演

Contract: pado-common-rule-fallback-20261211 / 1.0.0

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
| evidence_ids | question, ledger, published-pr, published-nc, triple, old-pair, old-dual, old-fit-dual, old-first-pass, fallback, review-stress, alias, pr, au |
| presentation | 原两角组的联合认证、回退和实验响应证据 |
| acceptance | joint-26, power-26neg, power-26plus, power-26mid, joint-125, dual-125, joint-frontier-exclusion, joint-frontier-first-pass, fallback-n01, closed-stress, alias-limit, pr-transfer, au-statewise, science-audit |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, published-pr, published-nc, triple, old-pair, old-dual, old-fit-dual, old-first-pass, fallback, review-stress, alias, pr, au |
| outputs | report, paper |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 图文文稿和正文证书能否复算？ |
| metric_ids |  |
| evidence_ids | report, paper, reporting, intervals, package, manifest |
| presentation | 源码包、PDF 逐页核验 |
| acceptance | report-figures, report-pdf, report-build, report-review, paper-figures, paper-pdf, paper-build, paper-review |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, reporting, intervals, package, manifest |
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

### Check joint-26

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "joint-26",
  "kind": "model-result",
  "limitations": "原 26° 共同高斯相关带，仅名义响应",
  "needle": "68.27011633",
  "sources": [
    {
      "artifact": "triple",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/global_coverage_lower"
    }
  ],
  "type": "claim"
}
```

### Check power-26neg

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "power-26neg",
  "kind": "model-result",
  "limitations": "原两误差及双侧宽度",
  "needle": "68.27076",
  "sources": [
    {
      "artifact": "triple",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/three_strict_originals/N05_P10/strict_repeat_lower_upper"
    }
  ],
  "type": "claim"
}
```

### Check power-26plus

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "power-26plus",
  "kind": "model-result",
  "limitations": "同一原规则与原两误差",
  "needle": "86.19046",
  "sources": [
    {
      "artifact": "triple",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/three_strict_originals/N06_P10/strict_repeat_lower_upper"
    }
  ],
  "type": "claim"
}
```

### Check power-26mid

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "power-26mid",
  "kind": "model-result",
  "limitations": "同一原规则与原两误差",
  "needle": "68.68375",
  "sources": [
    {
      "artifact": "triple",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/three_strict_originals/N07_P10/strict_repeat_lower_upper"
    }
  ],
  "type": "claim"
}
```

### Check joint-125

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "joint-125",
  "kind": "model-result",
  "limitations": "原 125° 共用正相关子带",
  "needle": "68.27010622",
  "sources": [
    {
      "artifact": "old-pair",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/coverage_lower"
    }
  ],
  "type": "claim"
}
```

### Check dual-125

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "dual-125",
  "kind": "model-result",
  "limitations": "同一规则的两真态最小严格功效",
  "needle": "68.20773",
  "sources": [
    {
      "artifact": "old-dual",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/upper_bound_on_minimum_of_both_strict_powers"
    }
  ],
  "type": "claim"
}
```

### Check joint-frontier-exclusion

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "joint-frontier-exclusion",
  "kind": "model-result",
  "limitations": "保留全部精确原像后的联合排除",
  "needle": "0.42186",
  "sources": [
    {
      "artifact": "old-fit-dual",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/rho_closed"
    }
  ],
  "type": "claim"
}
```

### Check joint-frontier-first-pass

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "joint-frontier-first-pass",
  "kind": "model-result",
  "limitations": "首个新增共同相关闭段的严格功效",
  "needle": "68.28948",
  "sources": [
    {
      "artifact": "old-first-pass",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/strict_repeat/O05_P10"
    }
  ],
  "type": "claim"
}
```

### Check fallback-n01

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "fallback-n01",
  "kind": "model-result",
  "limitations": "较宽外包络，无法据此声称原精度通过",
  "needle": "[-22.261,-1.556]",
  "sources": [
    {
      "artifact": "fallback",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/observations/N01/charts/reciprocal_delta"
    }
  ],
  "type": "claim"
}
```

### Check closed-stress

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "report",
  "audit_id": "science-audit",
  "id": "closed-stress",
  "kind": "model-result",
  "limitations": "特定读数和声明高斯相关闭带",
  "needle": "[0.0995,0.1005]",
  "sources": [
    {
      "artifact": "review-stress",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/adjusted_score_upper_for_band_all_s_and_rho"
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
  "limitations": "同均值且联合律相同的原工作模型",
  "needle": "31.73",
  "sources": [
    {
      "artifact": "alias",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "原 O09 P10/P20 重放"
    }
  ],
  "type": "claim"
}
```

### Check pr-transfer

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "pr-transfer",
  "kind": "model-result",
  "limitations": "实际门后两臂尺度待核；印刷精度敏感",
  "needle": "1.008998",
  "sources": [
    {
      "artifact": "pr",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/bounds_5deg/transfer/nd815"
    }
  ],
  "type": "claim"
}
```

### Check au-statewise

```json
{
  "alternative": "原精确分支、误差宽度与实测响应可转用分别核验",
  "artifact": "paper",
  "audit_id": "science-audit",
  "id": "au-statewise",
  "kind": "model-result",
  "limitations": "原清洁真门及计数方差边界",
  "needle": "62.13124",
  "sources": [
    {
      "artifact": "au",
      "lineage": "固定原输入的独立计算或闭域证书",
      "locator": "/one_admissible_rival_law_for_every_reference_law_in_old_clean_budget"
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
    "joint-26",
    "power-26neg",
    "power-26plus",
    "power-26mid",
    "joint-125",
    "dual-125",
    "joint-frontier-exclusion",
    "joint-frontier-first-pass",
    "fallback-n01",
    "closed-stress",
    "alias-limit",
    "pr-transfer",
    "au-statewise"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "question",
    "ledger",
    "published-pr",
    "published-nc",
    "triple",
    "old-pair",
    "old-dual",
    "old-fit-dual",
    "old-first-pass",
    "fallback",
    "review-stress",
    "alias",
    "pr",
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
      "artifact": "reporting",
      "label": "reporting-regions.pdf"
    },
    {
      "artifact": "intervals",
      "label": "precision-and-fallback.pdf"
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
  "pages": 4,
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
    "reporting",
    "intervals"
  ],
  "type": "build-log"
}
```

### Check report-review

```json
{
  "artifact": "report-audit",
  "id": "report-review",
  "pages": 4,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "reporting",
    "intervals"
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
    "reporting",
    "intervals"
  ],
  "type": "audit"
}
```
