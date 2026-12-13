<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的整段增益共用表与三核原响应核验

Contract: pado-calibration-frontiers-20261213 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence | - | 研究证据 | evidence |
| delivery | - | 中文报告与稿件 | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 原点在什么响应下能给出指定幅比精度？ |
| metric_ids |  |
| evidence_ids | scope, injections, halfspin, experiment, alias, se-joint, se-joint109, se-original, se-pure, se-contrast, se-spectra, pr-control, pr-skew, pr-original, au-precision, au-independ, original-icc, au-original |
| presentation | 全域覆盖、严格宽度、同律反例和实验响应核查 |
| acceptance | scope-ledgers, same-point, se-wide, se-transfer, pr-finite, au-rival, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | scope, injections, halfspin, experiment, alias, se-joint, se-joint109, se-original, se-pure, se-contrast, se-spectra, pr-control, pr-skew, pr-original, au-precision, au-independ, original-icc, au-original |
| outputs | report-source, paper-source, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 可核读、重编译及复算吗？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 报告与期刊稿及可独立编译源码包 |
| acceptance | report-build-check, report-visual-check, report-pdf-check, paper-build-check, paper-visual-check, paper-pdf-check |
| depends_on | evidence |
| owner | Codex |
| inputs | acceptance, report-source, paper-source, paper-numbers, report-figure, paper-figure |
| outputs | sop, report-pdf, paper-pdf, report-log, paper-log, report-visual, paper-visual, paper-package, report-build, paper-build |

## Metric definitions

## Acceptance checks

### Check scope-ledgers

```json
{
  "alternative": "按源记录固定误差律范围",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "scope-ledgers",
  "kind": "model-result",
  "limitations": "沿原误差、诊断条件及覆盖要求",
  "needle": "补充半整数注入",
  "sources": [
    {
      "artifact": "scope",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "定量验收"
    },
    {
      "artifact": "injections",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "40 原整数逐例结果"
    },
    {
      "artifact": "halfspin",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "40 半整数逐例结果"
    },
    {
      "artifact": "experiment",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "25 实验和对照行"
    }
  ],
  "type": "claim"
}
```

### Check same-point

```json
{
  "alternative": "态依赖误差需独立标定",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "same-point",
  "kind": "model-result",
  "limitations": "同一响应及共同采样律",
  "needle": "0.3173",
  "sources": [
    {
      "artifact": "alias",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "O09 反号精确同点和取向外包"
    }
  ],
  "type": "claim"
}
```

### Check se-wide

```json
{
  "alternative": "原分选候选未核为实测响应",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "se-wide",
  "kind": "model-result",
  "limitations": "清洁跨环候选、声明的增益和高斯相关闭带",
  "needle": "68.3480",
  "sources": [
    {
      "artifact": "se-joint",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "宽带拟合、全域覆盖、严格概率及哈希"
    },
    {
      "artifact": "se-joint109",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "较窄共用增益带"
    },
    {
      "artifact": "se-original",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "表 I 原 783.5 keV 两项误差和 §II"
    }
  ],
  "type": "claim"
}
```

### Check se-transfer

```json
{
  "alternative": "入窗污染、曝光或能量相加",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "se-transfer",
  "kind": "model-result",
  "limitations": "限定共同洁净门及等跨环权，原分析门尚未定",
  "needle": "0.003349",
  "sources": [
    {
      "artifact": "se-pure",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "固定大增益带的两轴不相交"
    },
    {
      "artifact": "se-contrast",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "原控制误差的共同增益消元"
    },
    {
      "artifact": "se-spectra",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "1449.3 及近邻谱向量面积"
    }
  ],
  "type": "claim"
}
```

### Check pr-finite

```json
{
  "alternative": "实际环、逐对曝光和控制峰分解仍需验证",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "pr-finite",
  "kind": "model-result",
  "limitations": "共用 796.4 keV 门与条件逐对曝光",
  "needle": "68.3299",
  "sources": [
    {
      "artifact": "pr-control",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "原误差、±1% 增益和物理比较态"
    },
    {
      "artifact": "pr-skew",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "正权下小近反向比例反例"
    },
    {
      "artifact": "pr-original",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "表 1 726.0 keV"
    }
  ],
  "type": "claim"
}
```

### Check au-rival

```json
{
  "alternative": "内部转换约束幅值而无符号并有不同来源结果",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "au-rival",
  "kind": "model-result",
  "limitations": "声明的有限孔径模型及各自误差律",
  "needle": "60.75",
  "sources": [
    {
      "artifact": "au-precision",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "共同矩匹配、三高斯对手"
    },
    {
      "artifact": "au-independ",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "E2 对手和舍入覆盖反例"
    },
    {
      "artifact": "original-icc",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "Table II printed page 779"
    },
    {
      "artifact": "au-original",
      "lineage": "frozen primary input or replay of the stated model",
      "locator": "Figure 3(b)"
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
    "scope-ledgers",
    "same-point",
    "se-wide",
    "se-transfer",
    "pr-finite",
    "au-rival"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "scope",
    "injections",
    "halfspin",
    "experiment",
    "alias",
    "se-joint",
    "se-joint109",
    "se-original",
    "se-pure",
    "se-contrast",
    "se-spectra",
    "pr-control",
    "pr-skew",
    "pr-original",
    "au-precision",
    "au-independ",
    "original-icc",
    "au-original",
    "report-source",
    "paper-source"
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
    "report-figure",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check report-visual-check

```json
{
  "artifact": "report-visual",
  "id": "report-visual-check",
  "pages": 4,
  "scope": "visual",
  "targets": [
    "report-source",
    "report-pdf",
    "report-figure"
  ],
  "type": "audit"
}
```

### Check report-pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf-check",
  "pages": 4,
  "type": "pdf"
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
    "paper-numbers",
    "paper-package",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-visual-check

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-check",
  "pages": 8,
  "scope": "visual",
  "targets": [
    "paper-source",
    "paper-pdf",
    "paper-figure",
    "paper-numbers",
    "paper-package"
  ],
  "type": "audit"
}
```

### Check paper-pdf-check

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pdf-check",
  "pages": 8,
  "type": "pdf"
}
```
