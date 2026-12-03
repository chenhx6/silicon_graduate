<!-- auto-generated from report contract; do not edit -->
# 有限角组 P–ADO 续研报告

Contract: pado-balanced-report / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| s1 | - | 一个点能给出什么 | research, build, audit |
| s2 | - | 把辐射干涉从共同取向中分离 | research, build, audit |
| s3 | - | 从方向和信号上限求混合比 | research, build, audit |
| s4 | - | 用有限线段求中心和置信集合 | research, build, audit |
| s5 | - | 三核对照和真实探测器的验收 | research, build, audit |
| s6 | - | 旧几何的实测点还能获得多少信息 | research, build, audit |

## Execution contracts

### Node research

| Field | Value |
| --- | --- |
| reader_question | 单点对符号和幅值提供多少约束？ |
| metric_ids |  |
| evidence_ids |  |
| presentation | 声明模型、计算或验证产物 |
| acceptance | artifact.results, artifact.fixed |
| depends_on |  |
| owner | Codex P–ADO study |
| inputs | code, fixed-code, spin |
| outputs | results, fixed |

### Node build

| Field | Value |
| --- | --- |
| reader_question | 是否按预期展示观测、误差和图？ |
| metric_ids |  |
| evidence_ids |  |
| presentation | 声明模型、计算或验证产物 |
| acceptance | headings, figures, pages, bound-build, page-audit |
| depends_on | research |
| owner | Codex P–ADO study |
| inputs | results, fixed, references |
| outputs | tex, pdf, log, readback, build, visual, confidence, spin-rays |

### Node audit

| Field | Value |
| --- | --- |
| reader_question | 覆盖和实测判断有哪些可复核边界？ |
| metric_ids |  |
| evidence_ids |  |
| presentation | 声明模型、计算或验证产物 |
| acceptance | sign, segment, fixed-pr, science-audit |
| depends_on | build, research |
| owner | Codex P–ADO study |
| inputs | results, fixed, tex, pdf, code, fixed-code, spin |
| outputs | science |

## Metric definitions

## Acceptance checks

### Check headings

```json
{
  "artifact": "readback",
  "headings": [
    "一个点能给出什么",
    "把辐射干涉从共同取向中分离",
    "从方向和信号上限求混合比",
    "用有限线段求中心和置信集合",
    "三核对照和真实探测器的验收",
    "旧几何的实测点还能获得多少信息"
  ],
  "id": "headings",
  "type": "headings"
}
```

### Check figures

```json
{
  "artifact": "readback",
  "figures": [
    {
      "artifact": "spin-rays",
      "label": "图 1"
    },
    {
      "artifact": "confidence",
      "label": "图 2"
    }
  ],
  "id": "figures",
  "type": "references"
}
```

### Check pages

```json
{
  "artifact": "pdf",
  "id": "pages",
  "pages": 7,
  "type": "pdf"
}
```

### Check page-audit

```json
{
  "artifact": "visual",
  "id": "page-audit",
  "pages": 7,
  "scope": "visual",
  "targets": [
    "pdf"
  ],
  "type": "audit"
}
```

### Check bound-build

```json
{
  "artifact": "log",
  "binding_artifact": "build",
  "id": "bound-build",
  "required_text": "Output written on",
  "targets": [
    "tex",
    "pdf",
    "log",
    "references",
    "confidence",
    "spin-rays"
  ],
  "type": "build-log"
}
```

### Check sign

```json
{
  "alternative": "分母或门后布居不共同，抵消不成立。",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "sign",
  "kind": "model-result",
  "limitations": "共同分母、声明的响应矩、相位与联合正态误差；新几何只做模拟。",
  "needle": "G_4=-F_4/12",
  "sources": [
    {
      "artifact": "results",
      "lineage": "代数和有限角组注入",
      "locator": "interference_only_design"
    },
    {
      "artifact": "spin",
      "lineage": "不同实现",
      "locator": "符号化 Racah 与独立光子振幅比较"
    }
  ],
  "type": "claim"
}
```

### Check segment

```json
{
  "alternative": "无限直线丢掉方向与物理最大幅度，简单区间端点不能保证找全。",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "segment",
  "kind": "model-result",
  "limitations": "共同分母、声明的响应矩、相位与联合正态误差；新几何只做模拟。",
  "needle": "1.65726",
  "sources": [
    {
      "artifact": "code",
      "lineage": "端点解析和数值积分",
      "locator": "cut_for_length, Segment.from_groups"
    },
    {
      "artifact": "results",
      "lineage": "解析和仿真",
      "locator": "thresholds, simulation"
    }
  ],
  "type": "claim"
}
```

### Check fixed-pr

```json
{
  "alternative": "全范围内不存在统一的单分支；中心值与多极主导性有独立证据。",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "fixed-pr",
  "kind": "model-result",
  "limitations": "原测量的联合协方差未公开。对称化并采用零相关工作误差。",
  "needle": "[-1.230,-0.3095]",
  "sources": [
    {
      "artifact": "fixed",
      "lineage": "发表的数值和旧响应的条件重分析",
      "locator": "worst_p_directional_outer, point_comparisons"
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
    "sign",
    "segment",
    "fixed-pr"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "tex",
    "pdf",
    "code",
    "fixed-code",
    "results",
    "fixed",
    "spin"
  ],
  "type": "audit"
}
```
