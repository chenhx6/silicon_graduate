<!-- auto-generated from report contract; do not edit -->
# 原 P–ADO 单点的取向扫掠置信反演与分选核查

Contract: pado-gaussian-sweep-20261211 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| frozen | - | 冻结原数据 | input |
| evidence | - | 统一反演与分选证据 | science |
| documents | - | 图文和证据交付 | delivery |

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
| evidence_ids | question, ledger, previous, original-alias, se-box, se-upper, projection, o06, se-exposure, se-witness |
| presentation | 按原输入和证据边界核对两个中文文稿 |
| acceptance | exact-alias, scalar-calibration, scalar-upper, exact-centers, all-correlation-o06, exposure-ratio-bound, nonreciprocal-center, science-check |
| depends_on | input |
| owner | Codex integrator |
| inputs | question, ledger, previous, original-alias, se-box, se-upper, projection, o06, se-exposure, se-witness |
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
  "artifact": "report",
  "audit_id": "science-check",
  "id": "scalar-calibration",
  "kind": "model-result",
  "limitations": "冻结名义响应、原两误差、声明的相关与标定域",
  "needle": "68.2730289",
  "sources": [
    {
      "artifact": "se-box",
      "lineage": "原输入研究证书",
      "locator": "strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check scalar-upper

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "scalar-upper",
  "kind": "model-result",
  "limitations": "带内相关和盒内标定的共同覆盖",
  "needle": "68.26999328",
  "sources": [
    {
      "artifact": "se-upper",
      "lineage": "原输入研究证书",
      "locator": "strict_repeat_upper"
    }
  ],
  "type": "claim"
}
```

### Check exact-centers

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "exact-centers",
  "kind": "model-result",
  "limitations": "已知零相关的原 54 行",
  "needle": "63",
  "sources": [
    {
      "artifact": "projection",
      "lineage": "原输入研究证书",
      "locator": "counts/retained_exact_center_candidates"
    }
  ],
  "type": "claim"
}
```

### Check all-correlation-o06

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "all-correlation-o06",
  "kind": "model-result",
  "limitations": "原几何、原误差及任意已知共同固定相关",
  "needle": "67.368744",
  "sources": [
    {
      "artifact": "o06",
      "lineage": "原输入研究证书",
      "locator": "known_common_gaussian_uniform_strict_repeat_upper"
    }
  ],
  "type": "claim"
}
```

### Check exposure-ratio-bound

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "exposure-ratio-bound",
  "kind": "model-result",
  "limitations": "固定点槽、纯控和候选清洁门",
  "needle": "1.09",
  "sources": [
    {
      "artifact": "se-exposure",
      "lineage": "原输入研究证书",
      "locator": "case pressure of hit and gate factors"
    }
  ],
  "type": "claim"
}
```

### Check nonreciprocal-center

```json
{
  "alternative": "实验口径须根据同门计数、角组与标定核对。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "nonreciprocal-center",
  "kind": "model-result",
  "limitations": "两候选曝光共享同一图读和同一误差律",
  "needle": "-2.5974",
  "sources": [
    {
      "artifact": "se-witness",
      "lineage": "原输入研究证书",
      "locator": "strict_20_percent_window_comparison"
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
    "scalar-upper",
    "exact-centers",
    "all-correlation-o06",
    "exposure-ratio-bound",
    "nonreciprocal-center"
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
    "se-upper",
    "projection",
    "o06",
    "se-exposure",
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
      "artifact": "response",
      "label": "sweep-and-frontier.pdf"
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
      "label": "sweep-and-frontier.pdf"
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
