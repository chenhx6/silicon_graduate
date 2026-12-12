<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 研究报告增补：Se 的同门反演与严格精度

Contract: pado-se-joint-control-20261212 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| scientific | - | 原输入和科学核验 | se-evidence |
| delivery | - | 构建、复算和交付 | se-layout |

## Execution contracts

### Node se-evidence

| Field | Value |
| --- | --- |
| reader_question | 原实测点在可声明的响应内能携带多少幅比信息？ |
| metric_ids |  |
| evidence_ids | scope, original40, primary, source-audit, gate-projection, joint-controls, combined-gate, five-tight, five-point, six-fine, six-dense |
| presentation | 原误差、响应族、三条纯控制、全局幅比与严格重复概率 |
| acceptance | original-no-go, coverage-gate, exact-gate, coherent-control, calibration-counterexample, five-positive, six-positive, science-check |
| depends_on |  |
| owner | Codex |
| inputs | scope, original40, primary, source-audit, gate-projection, joint-controls, combined-gate, five-tight, five-point, six-fine, six-dense |
| outputs | report-source, report-inclusion, science |

### Node se-layout

| Field | Value |
| --- | --- |
| reader_question | 图文与复算能否直接区分外包、中心和条件精度？ |
| metric_ids |  |
| evidence_ids | figure |
| presentation | 三页 XeLaTeX，外包矢量图和固定响应双解表 |
| acceptance | pdf-check, visual-check, build-check |
| depends_on | se-evidence |
| owner | Codex |
| inputs | report-source, report-inclusion, figure |
| outputs | report-pdf, latex-log, build-record, visual |

## Metric definitions

## Acceptance checks

### Check original-no-go

```json
{
  "alternative": "实验实际联合误差仅条件核定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "original-no-go",
  "kind": "model-result",
  "limitations": "原合成 40 档、原同一独立误差律",
  "needle": "余下 36 档",
  "sources": [
    {
      "artifact": "original40",
      "lineage": "直接原刊输入及可重放的独立或连续域核证",
      "locator": "/proved_impossible_rows"
    }
  ],
  "type": "claim"
}
```

### Check coverage-gate

```json
{
  "alternative": "实际门或控制的联合误差可改变外包",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "coverage-gate",
  "kind": "model-result",
  "limitations": "真实响应在固定的两条 E2 控制框内，原目标独立高斯",
  "needle": "68.30870",
  "sources": [
    {
      "artifact": "gate-projection",
      "lineage": "直接原刊输入及可重放的独立或连续域核证",
      "locator": "/conditional_projections/0"
    }
  ],
  "type": "claim"
}
```

### Check exact-gate

```json
{
  "alternative": "各具体曝光可能有单根或多根",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "exact-gate",
  "kind": "model-result",
  "limitations": "原读数的所有精确相容幅比，仅为外包",
  "needle": "[-5,-1.10]",
  "sources": [
    {
      "artifact": "gate-projection",
      "lineage": "直接原刊输入及可重放的独立或连续域核证",
      "locator": "/conditional_projections/1"
    }
  ],
  "type": "claim"
}
```

### Check coherent-control

```json
{
  "alternative": "实际原刊逐线曝光未知",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "coherent-control",
  "kind": "model-result",
  "limitations": "清洁终端门方位点阵，三线共同配对权",
  "needle": "0.30543",
  "sources": [
    {
      "artifact": "joint-controls",
      "lineage": "直接原刊输入及可重放的独立或连续域核证",
      "locator": "/fixed_response_exact_equals_and_E1_within_one_sigma"
    }
  ],
  "type": "claim"
}
```

### Check calibration-counterexample

```json
{
  "alternative": "真实数据可能排除该权重",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "calibration-counterexample",
  "kind": "model-result",
  "limitations": "严格正配对权的指定条件见证",
  "needle": "27.74",
  "sources": [
    {
      "artifact": "combined-gate",
      "lineage": "直接原刊输入及可重放的独立或连续域核证",
      "locator": "/cases/1"
    }
  ],
  "type": "claim"
}
```

### Check five-positive

```json
{
  "alternative": "同次同时严格和真实门情况需分开",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "five-positive",
  "kind": "model-result",
  "limitations": "单光子响应、5 度各组角权、共同零相关",
  "needle": "68.34690",
  "sources": [
    {
      "artifact": "five-tight",
      "lineage": "直接原刊输入及可重放的独立或连续域核证",
      "locator": "/uniform_strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check six-positive

```json
{
  "alternative": "逐态与同次同时严格的成功事件不同",
  "artifact": "report-inclusion",
  "audit_id": "science-check",
  "id": "six-positive",
  "kind": "model-result",
  "limitations": "单光子响应、6 度各组角权、共同零相关",
  "needle": "68.27018",
  "sources": [
    {
      "artifact": "six-dense",
      "lineage": "直接原刊输入及可重放的独立或连续域核证",
      "locator": "/uniform_strict_repeat_lower"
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
    "original-no-go",
    "coverage-gate",
    "exact-gate",
    "coherent-control",
    "calibration-counterexample",
    "five-positive",
    "six-positive"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "report-source",
    "report-inclusion",
    "scope",
    "original40",
    "primary",
    "source-audit",
    "gate-projection",
    "joint-controls",
    "combined-gate",
    "five-tight",
    "five-point",
    "six-fine",
    "six-dense"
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
    "report-inclusion",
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
    "report-inclusion",
    "report-pdf",
    "figure",
    "latex-log"
  ],
  "type": "build-log"
}
```
