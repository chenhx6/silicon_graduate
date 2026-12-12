<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 拟合中心与纯多极对照报告增补

Contract: pado-center-precision-addendum-20261212 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| scientific-section | - | 原输入与证书 | science |
| layout-section | - | 构建、版面与复算 | layout |

## Execution contracts

### Node science

| Field | Value |
| --- | --- |
| reader_question | 同一原点的单态、逐态及同时精度分别能到哪里？ |
| metric_ids |  |
| evidence_ids | original40, allrows, centers, recalibrated, relaxed, controls, secontrol, recalibrated-small, shared-window |
| presentation | 原测量和覆盖、成功事件、反证及校准阈值 |
| acceptance | frozen-grid, center-conflict, strict-positive, relaxed-positive, control, strict-simultaneous-positive, shared-window-limit, scientific-check |
| depends_on |  |
| owner | Codex |
| inputs | scope, original40, allrows, centers, recalibrated, relaxed, controls, secontrol, recalibrated-small, shared-window |
| outputs | report-source, science |

### Node layout

| Field | Value |
| --- | --- |
| reader_question | 概率界和必败区域能否在渲染稿中直接读出？ |
| metric_ids |  |
| evidence_ids | figure |
| presentation | 中文三页增补，原误差单位图和三核证据表 |
| acceptance | build-check, pdf-check, visual-check |
| depends_on | science |
| owner | Codex |
| inputs | report-source, figure |
| outputs | report-pdf, latex-log, build-record, visual |

## Metric definitions

## Acceptance checks

### Check frozen-grid

```json
{
  "alternative": "不同响应及相关律需分开检验",
  "artifact": "report-source",
  "audit_id": "scientific-check",
  "id": "frozen-grid",
  "kind": "model-result",
  "limitations": "固定零相关原误差及原 40 档",
  "needle": "余下 36 档",
  "sources": [
    {
      "artifact": "original40",
      "lineage": "冻结工作模型下的可复算结果及其归档来源",
      "locator": "/proved_impossible_rows"
    }
  ],
  "type": "claim"
}
```

### Check center-conflict

```json
{
  "alternative": "参考单态上限仍大于门槛",
  "artifact": "report-source",
  "audit_id": "scientific-check",
  "id": "center-conflict",
  "kind": "model-result",
  "limitations": "只限制同一次严格报告同时达标",
  "needle": "66.79627",
  "sources": [
    {
      "artifact": "centers",
      "lineage": "冻结工作模型下的可复算结果及其归档来源",
      "locator": "/cases/1/simultaneous_success_for_two_same_mean_states_upper"
    }
  ],
  "type": "claim"
}
```

### Check strict-positive

```json
{
  "alternative": "同次报告同时达标概率另行检查",
  "artifact": "report-source",
  "audit_id": "scientific-check",
  "id": "strict-positive",
  "kind": "model-result",
  "limitations": "角组各 1 度半宽且共同零相关",
  "needle": "68.35008",
  "sources": [
    {
      "artifact": "recalibrated",
      "lineage": "冻结工作模型下的可复算结果及其归档来源",
      "locator": "/guaranteed_strict_repeat_per_same_mean_state"
    }
  ],
  "type": "claim"
}
```

### Check relaxed-positive

```json
{
  "alternative": "不能当作严格保中心成功",
  "artifact": "report-source",
  "audit_id": "scientific-check",
  "id": "relaxed-positive",
  "kind": "model-result",
  "limitations": "只要求含真和真值窗",
  "needle": "68.44302",
  "sources": [
    {
      "artifact": "relaxed",
      "lineage": "冻结工作模型下的可复算结果及其归档来源",
      "locator": "/worst_case_relaxed_repeat_probability_lower"
    }
  ],
  "type": "claim"
}
```

### Check control

```json
{
  "alternative": "公共标量归一和实际伙伴门都需核实",
  "artifact": "report-source",
  "audit_id": "scientific-check",
  "id": "control",
  "kind": "model-result",
  "limitations": "仅在清洁 665.8 真终端门且 K=1 时使用",
  "needle": "0.1417",
  "sources": [
    {
      "artifact": "controls",
      "lineage": "冻结工作模型下的可复算结果及其归档来源",
      "locator": "clean_terminal_gate_opening_law_requirement"
    }
  ],
  "type": "claim"
}
```

### Check strict-simultaneous-positive

```json
{
  "alternative": "各度量需同步核定实际门和曝光",
  "artifact": "report-source",
  "audit_id": "scientific-check",
  "id": "strict-simultaneous-positive",
  "kind": "model-result",
  "limitations": "固定零相关及各 0.9375 度任意非负角权",
  "needle": "68.47804",
  "sources": [
    {
      "artifact": "recalibrated-small",
      "lineage": "连续闭格的逐态通过格取交集",
      "locator": "/guaranteed_strict_repeat_simultaneously"
    }
  ],
  "type": "claim"
}
```

### Check shared-window-limit

```json
{
  "alternative": "逐态宽松通过对应另一个量词",
  "artifact": "report-source",
  "audit_id": "scientific-check",
  "id": "shared-window-limit",
  "kind": "model-result",
  "limitations": "共同零相关原误差，逐态覆盖的条件下限制同一次报告同时成功",
  "needle": "67.10862",
  "sources": [
    {
      "artifact": "shared-window",
      "lineage": "同均值两个允许真态与联合真值窗两侧对手",
      "locator": "/cases/1/rigorous_simultaneous_relaxed_probability_upper"
    }
  ],
  "type": "claim"
}
```

### Check scientific-check

```json
{
  "artifact": "science",
  "claim_ids": [
    "frozen-grid",
    "center-conflict",
    "strict-positive",
    "relaxed-positive",
    "control",
    "strict-simultaneous-positive",
    "shared-window-limit"
  ],
  "id": "scientific-check",
  "scope": "scientific",
  "targets": [
    "report-source",
    "scope",
    "original40",
    "allrows",
    "centers",
    "recalibrated",
    "relaxed",
    "controls",
    "secontrol",
    "recalibrated-small",
    "shared-window"
  ],
  "type": "audit"
}
```

### Check pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "pdf-check",
  "pages": 3,
  "type": "pdf"
}
```

### Check visual-check

```json
{
  "artifact": "visual",
  "id": "visual-check",
  "pages": 3,
  "scope": "visual",
  "targets": [
    "report-source",
    "report-pdf",
    "figure"
  ],
  "type": "audit"
}
```

### Check build-check

```json
{
  "artifact": "latex-log",
  "binding_artifact": "build-record",
  "id": "build-check",
  "required_text": "Output written on",
  "targets": [
    "report-source",
    "report-pdf",
    "figure",
    "latex-log"
  ],
  "type": "build-log"
}
```
