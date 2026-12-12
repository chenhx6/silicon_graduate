<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 曝光前沿补充报告与作者稿

Contract: pado-joint-exposure-frontier-20261212 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence-section | - | 证据与逐例复算 | evidence |
| delivery-section | - | PDF 与 LaTeX | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 两量原误差下的可达区和排除区是什么？ |
| metric_ids |  |
| evidence_ids | scope, original40, se48, se55, se75, se60-origin, se60-miss, correlation, se-independent, classes, counts, count-audit, sideband, half, half-final, half-independent, pr, au, ledger, class-independent, overview |
| presentation | 全域曝光响应、计数标定与半整数 |
| acceptance | cap48, cap55, cap75, calibration, joint-errors, half-integer, main-cases, science-check |
| depends_on |  |
| owner | Codex |
| inputs | scope, original40, se48, se55, se75, se60-origin, se60-miss, correlation, se-independent, classes, counts, count-audit, sideband, half, half-final, half-independent, pr, au, ledger, class-independent, overview |
| outputs | report-source, paper-source, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 补充报告和中文作者稿能否重现？ |
| metric_ids |  |
| evidence_ids | research-figure, paper-figure |
| presentation | PDF、LaTeX 和页图 |
| acceptance | report-pdf-check, report-visual-check, report-build-check, paper-pdf-check, paper-visual-check, paper-build-check |
| depends_on | evidence |
| owner | Codex |
| inputs | report-source, paper-source, research-figure, paper-figure |
| outputs | report-pdf, paper-pdf, report-log, paper-log, report-build, paper-build, report-visual, paper-visual, paper-style |

## Metric definitions

## Acceptance checks

### Check cap48

```json
{
  "alternative": "固定响应与整个曝光族联合中心量词分开",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "cap48",
  "kind": "model-result",
  "limitations": "清洁四控制候选，原连续共同零相关",
  "needle": "69.39966",
  "sources": [
    {
      "artifact": "se48",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "strict_repeat_lower 及 coverage_lower"
    }
  ],
  "type": "claim"
}
```

### Check cap55

```json
{
  "alternative": "实际角对曝光、门和归一未由原分选核定",
  "artifact": "paper-source",
  "audit_id": "science-check",
  "id": "cap55",
  "kind": "model-result",
  "limitations": "清洁四控制候选且臂内权比至多 55",
  "needle": "69.00236",
  "sources": [
    {
      "artifact": "se55",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "coverage，prior_bottleneck 和 coverage_trace"
    },
    {
      "artifact": "se-independent",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "独立有理数检查与积分"
    }
  ],
  "type": "claim"
}
```

### Check cap75

```json
{
  "alternative": "限制保真值窗和保覆盖仍有对应 76 与 77 的较强条件边界",
  "artifact": "paper-source",
  "audit_id": "science-check",
  "id": "cap75",
  "kind": "model-result",
  "limitations": "候选四控制族、原独立高斯及逐联合中心相对宽度",
  "needle": "67.92469",
  "sources": [
    {
      "artifact": "se75",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "strict_repeat_upper、reference、rival 及 width_mask"
    }
  ],
  "type": "claim"
}
```

### Check calibration

```json
{
  "alternative": "净峰和负权重必须使用信号、本底及效率的其它抽样模型",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "calibration",
  "kind": "model-result",
  "limitations": "同一互斥清洁标记及点槽等价，原实验相关假设和共同尺度另核",
  "needle": "660 个比较",
  "sources": [
    {
      "artifact": "classes",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "37 个候选等价类及原槽位"
    },
    {
      "artifact": "counts",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "校准充分样本量"
    },
    {
      "artifact": "count-audit",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "非实验的计数样例与二项核验"
    },
    {
      "artifact": "sideband",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "整数旁带计数条件期望解析核验及合成回放"
    },
    {
      "artifact": "class-independent",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "独立证明检查"
    }
  ],
  "type": "claim"
}
```

### Check joint-errors

```json
{
  "alternative": "较宽相关不由本界覆盖",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "joint-errors",
  "kind": "model-result",
  "limitations": "原两项高斯边缘，指定相关及纯控漏启用范围",
  "needle": "68.28075",
  "sources": [
    {
      "artifact": "correlation",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "联合重复密度导数与校准漏接受允许量"
    }
  ],
  "type": "claim"
}
```

### Check half-integer

```json
{
  "alternative": "原 5→4 有不同自旋响应，40 档保留旧判定",
  "artifact": "paper-source",
  "audit_id": "science-check",
  "id": "half-integer",
  "kind": "model-result",
  "limitations": "补充的 3/2→1/2 点角与原两档误差",
  "needle": "13 档可达、27 档排除",
  "sources": [
    {
      "artifact": "half",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "两项新增"
    },
    {
      "artifact": "half-final",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "最后 N05 及各表结案"
    },
    {
      "artifact": "half-independent",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "独立积分、射影及原点"
    }
  ],
  "type": "claim"
}
```

### Check main-cases

```json
{
  "alternative": "Se 的候选正证不能替代三核原分选证据",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "main-cases",
  "kind": "model-result",
  "limitations": "原固定的 40 档与 Pr/Au 原误差",
  "needle": "4 档可达、36 档排除",
  "sources": [
    {
      "artifact": "original40",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "frozen contrast and exact opposite-sign witness"
    },
    {
      "artifact": "pr",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "固定候选真门精度"
    },
    {
      "artifact": "au",
      "lineage": "原题固定输入及相应方向证书",
      "locator": "两号回代及严格上界"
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
    "cap48",
    "cap55",
    "cap75",
    "calibration",
    "joint-errors",
    "half-integer",
    "main-cases"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "scope",
    "original40",
    "se48",
    "se55",
    "se75",
    "se60-origin",
    "se60-miss",
    "correlation",
    "se-independent",
    "classes",
    "counts",
    "count-audit",
    "sideband",
    "half",
    "half-final",
    "half-independent",
    "pr",
    "au",
    "ledger",
    "class-independent",
    "report-source",
    "paper-source",
    "overview"
  ],
  "type": "audit"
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

### Check report-visual-check

```json
{
  "artifact": "report-visual",
  "id": "report-visual-check",
  "pages": 3,
  "scope": "visual",
  "targets": [
    "report-source",
    "report-pdf",
    "research-figure"
  ],
  "type": "audit"
}
```

### Check report-build-check

```json
{
  "artifact": "report-log",
  "binding_artifact": "report-build",
  "id": "report-build-check",
  "required_text": "Output written on",
  "targets": [
    "report-source",
    "report-pdf",
    "research-figure",
    "report-log"
  ],
  "type": "build-log"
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

### Check paper-visual-check

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-check",
  "pages": 7,
  "scope": "visual",
  "targets": [
    "paper-source",
    "paper-pdf",
    "paper-figure"
  ],
  "type": "audit"
}
```

### Check paper-build-check

```json
{
  "artifact": "paper-log",
  "binding_artifact": "paper-build",
  "id": "paper-build-check",
  "required_text": "Output written on",
  "targets": [
    "paper-source",
    "paper-pdf",
    "paper-figure",
    "paper-log"
  ],
  "type": "build-log"
}
```
