<!-- auto-generated from report contract; do not edit -->
# 从单点 P–ADO 提取有号幅比的四控制续研

Contract: pado-four-control-family-next-20261212 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence-section | - | 证据与逐例复算 | evidence |
| delivery-section | - | PDF 与 LaTeX | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 哪些单点精度可以在原输入下核定？ |
| metric_ids |  |
| evidence_ids | scope, original40, se-fixed, se-exact, se-noise, se-control, se40-anchor, se40-noise, se40-origin, se40-common, se40-rounded, se40-rho, se-audit, se-two, se-joint, pr, pr-window, se-small, half, half-more, half-p20, ledger, overview |
| presentation | 连续响应族与逐线条件定量 |
| acceptance | original, precise-fixed, se-60-projection, se-40-strict, se-40-round, se-power, pr-747, se-671, half-n08, half-more-success, half-p20-success, science-check |
| depends_on |  |
| owner | Codex |
| inputs | scope, original40, se-fixed, se-exact, se-noise, se-control, se40-anchor, se40-noise, se40-origin, se40-common, se40-rounded, se40-rho, se-audit, se-two, se-joint, pr, pr-window, se-small, half, half-more, half-p20, ledger, overview |
| outputs | report-source, paper-source, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 可复算的原测量证据如何进入两份 LaTeX 成果？ |
| metric_ids |  |
| evidence_ids | research-figure, article-figure |
| presentation | 中文报告与期刊作者稿 |
| acceptance | report-pdf-check, report-visual-check, report-build-check, paper-pdf-check, paper-visual-check, paper-build-check |
| depends_on | evidence |
| owner | Codex |
| inputs | report-source, paper-source, research-figure, article-figure |
| outputs | report-pdf, paper-pdf, report-log, paper-log, report-build, paper-build, report-visual, paper-visual |

## Metric definitions

## Acceptance checks

### Check original

```json
{
  "alternative": "其他联合误差律及自旋独立检验",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "original",
  "kind": "model-result",
  "limitations": "原两几何、两误差档和共同零相关工作律",
  "needle": "4 档可达，36 档排除",
  "sources": [
    {
      "artifact": "original40",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "原 40 行及分类"
    }
  ],
  "type": "claim"
}
```

### Check precise-fixed

```json
{
  "alternative": "真实分选的同门曝光待核",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "precise-fixed",
  "kind": "model-result",
  "limitations": "固定清洁门候选、共同独立高斯",
  "needle": "79.49955",
  "sources": [
    {
      "artifact": "se-fixed",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "strict_original_generator_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check se-60-projection

```json
{
  "alternative": "边缘窗未传播为控制读数的联合置信度",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-60-projection",
  "kind": "model-result",
  "limitations": "候选清洁门、四控制真均值在边缘窗内，权比至多 60，原目标独立高斯",
  "needle": "68.30870",
  "sources": [
    {
      "artifact": "se-exact",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "reported_delta_outer"
    },
    {
      "artifact": "se-noise",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "reported_delta_outer 与径向覆盖"
    }
  ],
  "type": "claim"
}
```

### Check se-40-strict

```json
{
  "alternative": "固定表围绕已发表点构造，实际曝光待核",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-40-strict",
  "kind": "model-result",
  "limitations": "真控制均值固定窗、清洁门、归一候选、权比至多40及共同独立高斯读数",
  "needle": "74.78433",
  "sources": [
    {
      "artifact": "se40-origin",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "原点中心与保宽"
    },
    {
      "artifact": "se40-common",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "全域覆盖及严格重复"
    },
    {
      "artifact": "se-audit",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "独立有理数闭格复验"
    }
  ],
  "type": "claim"
}
```

### Check se-40-round

```json
{
  "alternative": "实际逐线协方差无原件",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-40-round",
  "kind": "model-result",
  "limitations": "0.01读数舍入、原两标准差及公开校准候选",
  "needle": "70.25331",
  "sources": [
    {
      "artifact": "se40-rounded",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "完整舍入格的中心与重复"
    },
    {
      "artifact": "se40-rho",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "逐态高斯相关带"
    }
  ],
  "type": "claim"
}
```

### Check se-power

```json
{
  "alternative": "固定已校准权的正例仍成立",
  "artifact": "paper-source",
  "audit_id": "science-check",
  "id": "se-power",
  "kind": "model-result",
  "limitations": "共享候选模型和已声明共同协方差，竞争态之间曝权可异",
  "needle": "67.61206",
  "sources": [
    {
      "artifact": "se-two",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "cases 的目标两量上界"
    },
    {
      "artifact": "se-joint",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "cases 的十量联合上界"
    }
  ],
  "type": "claim"
}
```

### Check pr-747

```json
{
  "alternative": "实际角比门、逐环权和净峰待核",
  "artifact": "paper-source",
  "audit_id": "science-check",
  "id": "pr-747",
  "kind": "model-result",
  "limitations": "固定候选 450.2 上游混合门、保留原边缘误差",
  "needle": "44.1291",
  "sources": [
    {
      "artifact": "pr",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "strict_repeat_upper_all_common_gaussian_correlations"
    },
    {
      "artifact": "pr-window",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "同批提供近门窗口的能级链"
    }
  ],
  "type": "claim"
}
```

### Check se-671

```json
{
  "alternative": "原零相关情况下的严格上界远低于门槛",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-671",
  "kind": "model-result",
  "limitations": "固定清洁门和两根共同极端反相关模型",
  "needle": "68.59961",
  "sources": [
    {
      "artifact": "se-small",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "positive 与两个精确根"
    }
  ],
  "type": "claim"
}
```

### Check half-n08

```json
{
  "alternative": "不改变原 40 行归类",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "half-n08",
  "kind": "model-result",
  "limitations": "补充自旋序列和两原几何中的 26 度，P10 零相关",
  "needle": "76.12384",
  "sources": [
    {
      "artifact": "half",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "new_positive/repeat_proof"
    }
  ],
  "type": "claim"
}
```

### Check half-more-success

```json
{
  "alternative": "不能外推原整数和未判档",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "half-more-success",
  "kind": "model-result",
  "limitations": "半整数补充 N02 及 O06 的同条件证书",
  "needle": "75.87037",
  "sources": [
    {
      "artifact": "half-more",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "new_positives/N02_P10；new_positives/O06_P10"
    }
  ],
  "type": "claim"
}
```

### Check half-p20-success

```json
{
  "alternative": "原整数定量主表和真实实验分别核查",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "half-p20-success",
  "kind": "model-result",
  "limitations": "补充半整数两角组P20零相关",
  "needle": "69.92974",
  "sources": [
    {
      "artifact": "half-p20",
      "lineage": "冻结输入、前向响应与可重放的连续证书",
      "locator": "N02_P20 以及 O07_P20 的有向证明"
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
    "original",
    "precise-fixed",
    "se-60-projection",
    "se-40-strict",
    "se-40-round",
    "se-power",
    "pr-747",
    "se-671",
    "half-n08",
    "half-more-success",
    "half-p20-success"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "scope",
    "original40",
    "se-fixed",
    "se-exact",
    "se-noise",
    "se-control",
    "se40-anchor",
    "se40-noise",
    "se40-origin",
    "se40-common",
    "se40-rounded",
    "se40-rho",
    "se-audit",
    "se-two",
    "se-joint",
    "pr",
    "pr-window",
    "se-small",
    "half",
    "half-more",
    "half-p20",
    "ledger",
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
  "pages": 4,
  "type": "pdf"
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
    "article-figure"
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
    "article-figure",
    "paper-log"
  ],
  "type": "build-log"
}
```
