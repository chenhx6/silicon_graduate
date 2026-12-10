<!-- auto-generated from report contract; do not edit -->
# 原 P–ADO 单点的三核响应续研报告和期刊稿

Contract: pado-three-sample-transfer-20261211 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| frozen | - | 冻结原数据 | input |
| evidence | - | 三核续研结果 | science |
| documents | - | 图文和复算 | delivery |

## Execution contracts

### Node input

| Field | Value |
| --- | --- |
| reader_question | 哪些原实验和注入进入验收？ |
| metric_ids | injection-count |
| evidence_ids | question, ledger, previous, acceptance |
| presentation | 按原输入和证据边界核对两个中文文稿 |
| acceptance | original-count |
| depends_on |  |
| owner | Codex integrator |
| inputs | question, ledger, previous, acceptance |
| outputs |  |

### Node science

| Field | Value |
| --- | --- |
| reader_question | 原单点可定到多准，何时严格定量不可能？ |
| metric_ids |  |
| evidence_ids | question, ledger, previous, original-alias, se-box, metric, se-upper, response-test, pr, au, au-figure |
| presentation | 按原输入和证据边界核对两个中文文稿 |
| acceptance | exact-alias, scalar-calibration, fit-centers, three-rival-exclusion, conditional-target-floor, figure-transfer, moderate-contrast, pr-bound, au-bound, au-control, science-check |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, original-alias, se-box, metric, se-upper, response-test, pr, au, au-figure |
| outputs | report, paper, view, scientific |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 报告和稿件的编译、图件与每页视觉证据如何追溯？ |
| metric_ids |  |
| evidence_ids | report, paper, inverse, response, archive, package |
| presentation | 按原输入和证据边界核对两个中文文稿 |
| acceptance | report-figures, report-pdf-check, report-compile, report-pages, paper-figures, paper-pdf-check, paper-compile, paper-pages |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, inverse, response, archive, package |
| outputs | report-pdf, paper-pdf, report-log, report-build, report-visual, paper-log, paper-build, paper-visual |

## Metric definitions

### Metric injection-count

| Field | Value |
| --- | --- |
| definition | 冻结原注入误差档个数 |
| numerator | 原注入 40 |
| denominator | 原注入案例集合 |
| grain | 一行注入和原误差档 |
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

### Check exact-alias

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "exact-alias",
  "kind": "model-result",
  "limitations": "原共同测量律与有限取向反号同点",
  "needle": "-0.464358",
  "sources": [
    {
      "artifact": "original-alias",
      "lineage": "原输入研究证书",
      "locator": "cases/O09"
    }
  ],
  "type": "claim"
}
```

### Check scalar-calibration

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "scalar-calibration",
  "kind": "model-result",
  "limitations": "冻结名义响应、原两误差、声明的相关与标定域",
  "needle": "68.46581",
  "sources": [
    {
      "artifact": "se-box",
      "lineage": "原输入研究证书",
      "locator": "strict_repeat_probability_lower"
    }
  ],
  "type": "claim"
}
```

### Check fit-centers

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "fit-centers",
  "kind": "model-result",
  "limitations": "完整取向、固定和联合标定全域拟合",
  "needle": "1132",
  "sources": [
    {
      "artifact": "metric",
      "lineage": "原输入研究证书",
      "locator": "complete closed-cell audit"
    }
  ],
  "type": "claim"
}
```

### Check three-rival-exclusion

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "three-rival-exclusion",
  "kind": "model-result",
  "limitations": "原固定相关共同协方差，两套允许标定",
  "needle": "68.26987592",
  "sources": [
    {
      "artifact": "se-upper",
      "lineage": "原输入研究证书",
      "locator": "dual/strict_repeat_probability_upper"
    }
  ],
  "type": "claim"
}
```

### Check conditional-target-floor

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "conditional-target-floor",
  "kind": "model-result",
  "limitations": "清洁级联、同尺度及固定槽位共用环曝光",
  "needle": "0.503",
  "sources": [
    {
      "artifact": "response-test",
      "lineage": "原输入研究证书",
      "locator": "profile_exclusion_all_signed_charts"
    }
  ],
  "type": "claim"
}
```

### Check figure-transfer

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "figure-transfer",
  "kind": "model-result",
  "limitations": "原正态边缘与逐环图读转用",
  "needle": "0.5022889",
  "sources": [
    {
      "artifact": "response-test",
      "lineage": "原输入研究证书",
      "locator": "target_R_upper_in_original_bonferroni_rectangle"
    }
  ],
  "type": "claim"
}
```

### Check moderate-contrast

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "moderate-contrast",
  "kind": "model-result",
  "limitations": "原名义及合计环控制的竞争响应联合覆盖",
  "needle": "61.4835",
  "sources": [
    {
      "artifact": "response-test",
      "lineage": "原输入研究证书",
      "locator": "response_union_rivals_using_only_three_ring_total"
    }
  ],
  "type": "claim"
}
```

### Check pr-bound

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "pr-bound",
  "kind": "model-result",
  "limitations": "原四环权能精确回代原点，已知固定高斯律",
  "needle": "68.25949",
  "sources": [
    {
      "artifact": "pr",
      "lineage": "原输入研究证书",
      "locator": "independent_radiation_implementations/helicity"
    }
  ],
  "type": "claim"
}
```

### Check au-bound

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "au-bound",
  "kind": "model-result",
  "limitations": "原独立高斯及清洁点角已知响应",
  "needle": "40.89",
  "sources": [
    {
      "artifact": "au",
      "lineage": "原输入研究证书",
      "locator": "independent_gaussian_fixed_clean_repeat_NP_bounds/0.1"
    }
  ],
  "type": "claim"
}
```

### Check au-control

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "au-control",
  "kind": "model-result",
  "limitations": "刊补图读区间，实验逐门效率和散射样本待核",
  "needle": "400.15",
  "sources": [
    {
      "artifact": "au-figure",
      "lineage": "原输入研究证书",
      "locator": "source"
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
    "exact-alias",
    "scalar-calibration",
    "fit-centers",
    "three-rival-exclusion",
    "conditional-target-floor",
    "figure-transfer",
    "moderate-contrast",
    "pr-bound",
    "au-bound",
    "au-control"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "report",
    "paper",
    "question",
    "ledger",
    "previous",
    "original-alias",
    "se-box",
    "metric",
    "se-upper",
    "response-test",
    "pr",
    "au",
    "au-figure"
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
      "artifact": "response",
      "label": "frontier-and-rings.pdf"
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
    "response",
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
    "response"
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
      "artifact": "response",
      "label": "frontier-and-rings.pdf"
    },
    {
      "artifact": "inverse",
      "label": "inverse-examples.pdf"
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
    "response",
    "inverse",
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
    "response",
    "inverse"
  ],
  "type": "audit"
}
```
