<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 当前中文报告和期刊稿

Contract: pado-band-validation-20261211 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| intake | - | 冻结原数据 | input |
| proof | - | 相关带和纯多极验证 | content |
| files | - | 图文交付 | delivery |

## Execution contracts

### Node input

| Field | Value |
| --- | --- |
| reader_question | 哪些原测量和模拟进入验收？ |
| metric_ids | injection-count |
| evidence_ids | question, ledger, previous, acceptance |
| presentation | 保留原科学证据及现行双文稿交付 |
| acceptance | original-count |
| depends_on |  |
| owner | Codex integrator |
| inputs | question, ledger, previous, acceptance |
| outputs |  |

### Node content

| Field | Value |
| --- | --- |
| reader_question | 单点的可达幅比和严格精度是多少？ |
| metric_ids |  |
| evidence_ids | question, ledger, previous, alias, zero, band, interval, hetero, o05, controls |
| presentation | 保留原科学证据及现行双文稿交付 |
| acceptance | original-alias, se-zero, se-band, se-interval, heterogeneous, o05-plus, common-response, science-check |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, alias, zero, band, interval, hetero, o05, controls |
| outputs | report, paper, view, scientific |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 报告、论文、编译和页图能否直接查验？ |
| metric_ids |  |
| evidence_ids | report, paper, crossing, archive, package |
| presentation | 保留原科学证据及现行双文稿交付 |
| acceptance | figure-reference, report-check, report-compile, report-pages, paper-check, paper-compile, paper-pages |
| depends_on | content |
| owner | Codex integrator |
| inputs | report, paper, crossing, archive, package |
| outputs | report-pdf, paper-pdf, report-log, report-build, report-visual, paper-log, paper-build, paper-visual |

## Metric definitions

### Metric injection-count

| Field | Value |
| --- | --- |
| definition | 原冻结注入行数 |
| numerator | 原注入40 |
| denominator | 原全套名义响应和注入表 |
| grain | 一个原注入误差档 |
| time_window | 2026-12-11 |
| missing_rule | 纯多极或缺项另记 |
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

### Check original-alias

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "original-alias",
  "kind": "model-result",
  "limitations": "原固定几何和共用采样律",
  "needle": "-0.464358",
  "sources": [
    {
      "artifact": "alias",
      "lineage": "固定原输入的独立研究证书",
      "locator": "cases/O09"
    }
  ],
  "type": "claim"
}
```

### Check se-zero

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "se-zero",
  "kind": "model-result",
  "limitations": "已知零相关与原固定名义响应",
  "needle": "73.47144",
  "sources": [
    {
      "artifact": "zero",
      "lineage": "固定原输入的独立研究证书",
      "locator": "strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check se-band

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "se-band",
  "kind": "model-result",
  "limitations": "先验关联带，不是实测相关",
  "needle": "68.47356",
  "sources": [
    {
      "artifact": "band",
      "lineage": "固定原输入的独立研究证书",
      "locator": "strict_repeat_lower_for_unknown_rho_union"
    }
  ],
  "type": "claim"
}
```

### Check se-interval

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "se-interval",
  "kind": "model-result",
  "limitations": "原名义响应的连续并",
  "needle": "-1.757658",
  "sources": [
    {
      "artifact": "interval",
      "lineage": "固定原输入的独立研究证书",
      "locator": "reported_outer_endpoints_six_digits"
    }
  ],
  "type": "claim"
}
```

### Check heterogeneous

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "heterogeneous",
  "kind": "model-result",
  "limitations": "原 P20 保精确根与分支依赖相关",
  "needle": "43.5728",
  "sources": [
    {
      "artifact": "hetero",
      "lineage": "固定原输入的独立研究证书",
      "locator": "geometry/P20/full_correlation_certificates"
    }
  ],
  "type": "claim"
}
```

### Check o05-plus

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "o05-plus",
  "kind": "model-result",
  "limitations": "原两误差，已知案例定制规则",
  "needle": "73.16205",
  "sources": [
    {
      "artifact": "o05",
      "lineage": "固定原输入的独立研究证书",
      "locator": "success_probability_continuous"
    }
  ],
  "type": "claim"
}
```

### Check common-response

```json
{
  "alternative": "真实响应须按逐线门和效率证据确认。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "common-response",
  "kind": "model-result",
  "limitations": "同清洁门候选、候选曝光及公共 K",
  "needle": "-3.39565844",
  "sources": [
    {
      "artifact": "controls",
      "lineage": "固定原输入的独立研究证书",
      "locator": "endpoint_witnesses"
    }
  ],
  "type": "claim"
}
```

### Check science-check

```json
{
  "artifact": "scientific",
  "claim_ids": [
    "original-alias",
    "se-zero",
    "se-band",
    "se-interval",
    "heterogeneous",
    "o05-plus",
    "common-response"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "question",
    "ledger",
    "previous",
    "alias",
    "zero",
    "band",
    "interval",
    "hetero",
    "o05",
    "controls"
  ],
  "type": "audit"
}
```

### Check figure-reference

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "crossing",
      "label": "repeat-and-cells.pdf"
    }
  ],
  "id": "figure-reference",
  "type": "references"
}
```

### Check report-check

```json
{
  "artifact": "report-pdf",
  "id": "report-check",
  "pages": 3,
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
    "crossing",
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
  "pages": 3,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "crossing"
  ],
  "type": "audit"
}
```

### Check paper-check

```json
{
  "artifact": "paper-pdf",
  "id": "paper-check",
  "pages": 16,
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
  "pages": 16,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf"
  ],
  "type": "audit"
}
```
