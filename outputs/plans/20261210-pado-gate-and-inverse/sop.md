<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的分支核验和 Au 有限取向

Contract: pado-gate-and-inverse-20261210 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| s0 | - | 原输入的代数反演 | inputs |
| s1 | - | Au 的响应和精度 | proof |
| s2 | - | 交付及其适用范围 | deliver |

## Execution contracts

### Node inputs

| Field | Value |
| --- | --- |
| reader_question | 原几何及原误差下有哪些输入？ |
| metric_ids | input-rows |
| evidence_ids | definition, matrix, summary |
| presentation | 原冻结观测、连续证书与 LaTeX 报告 |
| acceptance | count |
| depends_on |  |
| owner | Codex integrator |
| inputs | definition, matrix, summary |
| outputs |  |

### Node proof

| Field | Value |
| --- | --- |
| reader_question | 同一实验点能得到什么混合比信息？ |
| metric_ids |  |
| evidence_ids | definition, matrix, algebra, branches, au-gate, repeat, se, aliases |
| presentation | 原冻结观测、连续证书与 LaTeX 报告 |
| acceptance | root-count, fold-cut, gate-identification, nominal-repeat, wide-repeat, calibration, original-obstruction, science-check |
| depends_on | inputs |
| owner | Codex integrator |
| inputs | definition, matrix, algebra, branches, au-gate, repeat, se, aliases |
| outputs | report, science-audit, view |

### Node deliver

| Field | Value |
| --- | --- |
| reader_question | PDF、源码和图能否核对？ |
| metric_ids |  |
| evidence_ids | report, au-intervals, manifest, source-zip |
| presentation | 原冻结观测、连续证书与 LaTeX 报告 |
| acceptance | refs, pdf, compile, visual |
| depends_on | proof |
| owner | Codex integrator |
| inputs | report, au-intervals, manifest, source-zip |
| outputs | report-pdf, report-log, build-record, visual-audit |

## Metric definitions

### Metric input-rows

| Field | Value |
| --- | --- |
| definition | 原冻结名义反演行数 |
| numerator | 原注入40 |
| denominator | 原全套名义响应和注入表 |
| grain | 一条谱线或一个注入误差档 |
| time_window | 2026-12-10 |
| missing_rule | 纯多极或缺项11条仍登记于原表 |
| unit | 个 |

```json
{
  "artifact": "matrix",
  "pointer": "/injection_cases"
}
```

## Acceptance checks

### Check count

```json
{
  "artifact": "summary",
  "id": "count",
  "metric_id": "input-rows",
  "selector": {
    "prefix": "保留 ",
    "suffix": " 个原注入"
  },
  "type": "metric"
}
```

### Check root-count

```json
{
  "alternative": "实际响应与联合计数条件须在各谱线分别核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "root-count",
  "kind": "model-result",
  "limitations": "原名义单光子核的振幅交叉复算",
  "needle": "440 个",
  "sources": [
    {
      "artifact": "algebra",
      "lineage": "原输入的可重放科学证书",
      "locator": "forward_9j_checks/comparisons"
    }
  ],
  "type": "claim"
}
```

### Check fold-cut

```json
{
  "alternative": "实际响应与联合计数条件须在各谱线分别核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "fold-cut",
  "kind": "model-result",
  "limitations": "固定原角比的假设折叠压力测试",
  "needle": "0.05498683817",
  "sources": [
    {
      "artifact": "branches",
      "lineage": "原输入的可重放科学证书",
      "locator": "O09_P10/regular_sheets/events"
    }
  ],
  "type": "claim"
}
```

### Check gate-identification

```json
{
  "alternative": "实际响应与联合计数条件须在各谱线分别核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "gate-identification",
  "kind": "model-result",
  "limitations": "清洁316.5门、候选曝光权及同目标高斯边缘",
  "needle": "-0.13,-0.35",
  "sources": [
    {
      "artifact": "au-gate",
      "lineage": "原输入的可重放科学证书",
      "locator": "cases/0"
    }
  ],
  "type": "claim"
}
```

### Check nominal-repeat

```json
{
  "alternative": "实际响应与联合计数条件须在各谱线分别核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "nominal-repeat",
  "kind": "model-result",
  "limitations": "原0.10半宽、任意正态边缘依赖、保根",
  "needle": "40.824261",
  "sources": [
    {
      "artifact": "repeat",
      "lineage": "原输入的可重放科学证书",
      "locator": "certificates/witness-original.json"
    }
  ],
  "type": "claim"
}
```

### Check wide-repeat

```json
{
  "alternative": "实际响应与联合计数条件须在各谱线分别核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "wide-repeat",
  "kind": "model-result",
  "limitations": "原正态边缘与0.171半宽的概率上界",
  "needle": "68.212535",
  "sources": [
    {
      "artifact": "repeat",
      "lineage": "原输入的可重放科学证书",
      "locator": "certificates/witness-wide-coverage.json"
    }
  ],
  "type": "claim"
}
```

### Check calibration

```json
{
  "alternative": "实际响应与联合计数条件须在各谱线分别核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "calibration",
  "kind": "model-result",
  "limitations": "冻结原 Se 783.5 读数与标量标定域",
  "needle": "68.29168",
  "sources": [
    {
      "artifact": "se",
      "lineage": "原输入的可重放科学证书",
      "locator": "uniform_strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check original-obstruction

```json
{
  "alternative": "实际响应与联合计数条件须在各谱线分别核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "original-obstruction",
  "kind": "model-result",
  "limitations": "原几何、原两误差档和共同误差律的精确冲突",
  "needle": "31.73",
  "sources": [
    {
      "artifact": "aliases",
      "lineage": "原输入的可重放科学证书",
      "locator": "strict_repeat_upper_under_common_law"
    }
  ],
  "type": "claim"
}
```

### Check science-check

```json
{
  "artifact": "science-audit",
  "claim_ids": [
    "root-count",
    "fold-cut",
    "gate-identification",
    "nominal-repeat",
    "wide-repeat",
    "calibration",
    "original-obstruction"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "definition",
    "matrix",
    "report",
    "algebra",
    "branches",
    "au-gate",
    "repeat",
    "se",
    "aliases"
  ],
  "type": "audit"
}
```

### Check refs

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "au-intervals",
      "label": "au-intervals.pdf"
    }
  ],
  "id": "refs",
  "type": "references"
}
```

### Check pdf

```json
{
  "artifact": "report-pdf",
  "id": "pdf",
  "pages": 3,
  "type": "pdf"
}
```

### Check compile

```json
{
  "artifact": "report-log",
  "binding_artifact": "build-record",
  "id": "compile",
  "required_text": "Output written on",
  "targets": [
    "report",
    "report-pdf",
    "au-intervals",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check visual

```json
{
  "artifact": "visual-audit",
  "id": "visual",
  "pages": 3,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "au-intervals"
  ],
  "type": "audit"
}
```
