<!-- auto-generated from report contract; do not edit -->
# 从一个 P–ADO 实验点提取有符号的混合比

Contract: pado-solution-report / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| section-1 | - | 结论及一条谱线的完整读法 | write |
| section-2 | - | 一个观测点怎样编码混合比 | write |
| section-3 | - | 如何算中心及 68.27\% 不确定度 | write |
| section-4 | - | 精确折叠与固定误差给出的界 | write |
| section-5 | - | 两套原角组的指定真值注入 | write |
| section-6 | - | 三核实测点逐条复算 | write |
| section-7 | - | 多路线的比较与选择 | write |
| section-8 | - | 复算和交付位置 | write |

## Execution contracts

### Node inputs

| Field | Value |
| --- | --- |
| reader_question | 物理响应、观测和误差是否保持来源身份？ |
| metric_ids |  |
| evidence_ids | scope, data, code, estimate, input, injections, independent, matrix, tensor, profile, prior, probability, stability, se, se-si, pr, pr-si, au, au-si |
| presentation | 冻结输入与独立验证数值 |
| acceptance | artifact.scope, artifact.data, artifact.input, artifact.matrix |
| depends_on |  |
| owner | Codex research |
| inputs | scope, data, code, estimate, input, injections, independent, matrix, tensor, profile, prior, probability, stability, se, se-si, pr, pr-si, au, au-si |
| outputs |  |

### Node write

| Field | Value |
| --- | --- |
| reader_question | 方法如何给中心和约 68.27% 集合？ |
| metric_ids |  |
| evidence_ids | scope, data |
| presentation | 图表、推导和结论 |
| acceptance | figures |
| depends_on | inputs |
| owner | Codex research |
| inputs | scope, data, code, estimate, input, injections, independent, matrix, tensor, profile, prior, probability, stability, se, se-si, pr, pr-si, au, au-si |
| outputs | tex, references, view, readback, response-curves, methods, injection-coverage, experiment-rows, injections-O, injections-N |

### Node review

| Field | Value |
| --- | --- |
| reader_question | 数学保证和逐线结果如何回到证据？ |
| metric_ids |  |
| evidence_ids | data, tensor, probability |
| presentation | 身份绑定的科学复核 |
| acceptance | science, coverage-claim, range-claim, alias-claim, repeats-claim, pdm-claim |
| depends_on | write |
| owner | Codex research |
| inputs | au, au-si, code, data, experimental-replay, independent, input, matrix, pr, pr-si, prior, probability, profile, se, se-si, tensor, tex |
| outputs | science |

### Node render

| Field | Value |
| --- | --- |
| reader_question | 是否正确编译，所有页是否可读？ |
| metric_ids |  |
| evidence_ids |  |
| presentation | XeLaTeX 与逐页图像 |
| acceptance | build-log, pdf, visual |
| depends_on | review |
| owner | Codex research |
| inputs | tex, references, readback, response-curves, methods, injection-coverage, experiment-rows, injections-O, injections-N |
| outputs | pdf, log, build, visual |

## Metric definitions

## Acceptance checks

### Check figures

```json
{
  "artifact": "tex",
  "figures": [
    {
      "artifact": "response-curves",
      "label": "fig:curves"
    },
    {
      "artifact": "methods",
      "label": "fig:sets"
    },
    {
      "artifact": "injection-coverage",
      "label": "fig:cover"
    }
  ],
  "id": "figures",
  "type": "references"
}
```

### Check pdf

```json
{
  "artifact": "pdf",
  "id": "pdf",
  "pages": 9,
  "type": "pdf"
}
```

### Check build-log

```json
{
  "artifact": "log",
  "binding_artifact": "build",
  "id": "build-log",
  "required_text": "Output written on",
  "targets": [
    "tex",
    "log",
    "pdf",
    "references",
    "response-curves",
    "methods",
    "injection-coverage"
  ],
  "type": "build-log"
}
```

### Check coverage-claim

```json
{
  "alternative": "弱取向仍可能覆盖保守但无辨识力。",
  "artifact": "tex",
  "audit_id": "science",
  "id": "coverage-claim",
  "kind": "task-inference",
  "limitations": "条件是固定响应和给定正态边缘。",
  "needle": "覆盖不低于",
  "sources": [
    {
      "artifact": "code",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "marginal_padding, DirectBands"
    },
    {
      "artifact": "data",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "nominal, checks"
    },
    {
      "artifact": "matrix",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "coverage_check; raw_boxes"
    }
  ],
  "type": "claim"
}
```

### Check range-claim

```json
{
  "alternative": "门、有限接受度和相关性构成范围。",
  "artifact": "tex",
  "audit_id": "science",
  "id": "range-claim",
  "kind": "model-result",
  "limitations": "数值绑定名义角组、同门单线布居、对称误差。",
  "needle": "1.759",
  "sources": [
    {
      "artifact": "input",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "cases/B26_783p5、L22_747p3、G22_376"
    },
    {
      "artifact": "data",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "cases 中同三条的 marginal-optimized"
    },
    {
      "artifact": "se",
      "lineage": "原报告与同实验补充资料",
      "locator": "PDF 4 表 1"
    },
    {
      "artifact": "pr",
      "lineage": "原报告与同实验补充资料",
      "locator": "PDF 3 表 1"
    },
    {
      "artifact": "au",
      "lineage": "原报告与同实验补充资料",
      "locator": "PDF 3 图 3(a,b)"
    },
    {
      "artifact": "se-si",
      "lineage": "原报告与同实验补充资料",
      "locator": "PDF 3–4，16"
    },
    {
      "artifact": "pr-si",
      "lineage": "原报告与同实验补充资料",
      "locator": "PDF 1、3–5"
    },
    {
      "artifact": "au-si",
      "lineage": "原报告与同实验补充资料",
      "locator": "PDF 1–4"
    },
    {
      "artifact": "experimental-replay",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "fixed multipole controls"
    }
  ],
  "type": "claim"
}
```

### Check alias-claim

```json
{
  "alternative": "一般模型的有限误差近邻与精确共点有不同机制。",
  "artifact": "tex",
  "audit_id": "science",
  "id": "alias-claim",
  "kind": "model-result",
  "limitations": "指定相位/响应和固定统计误差。",
  "needle": "3.51396075",
  "sources": [
    {
      "artifact": "tensor",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "opposite_sign_gaussian_alias/existence_bracket"
    },
    {
      "artifact": "probability",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "aliases,N02_P10"
    }
  ],
  "type": "claim"
}
```

### Check repeats-claim

```json
{
  "alternative": "实测真集合及未知响应没有由模拟独立验证。",
  "artifact": "tex",
  "audit_id": "science",
  "id": "repeats-claim",
  "kind": "model-result",
  "limitations": "模型内复算；拟合状态的模拟。",
  "needle": "8192",
  "sources": [
    {
      "artifact": "data",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "各行 methods/*/simulation"
    },
    {
      "artifact": "independent",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "54 行独立噪声"
    },
    {
      "artifact": "matrix",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "1008 快验"
    },
    {
      "artifact": "profile",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "N02 原角组有限弱取向"
    }
  ],
  "type": "claim"
}
```

### Check pdm-claim

```json
{
  "alternative": "坐标体积或截断可改变峰；本输入的 likelihood 保持等精确。",
  "artifact": "tex",
  "audit_id": "science",
  "id": "pdm-claim",
  "kind": "model-result",
  "limitations": "角密度与 δ 密度分开；对照含先验。",
  "needle": "两个精确中心根",
  "sources": [
    {
      "artifact": "prior",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "O02 两档 exact root / coverage；Pr E2 mass"
    },
    {
      "artifact": "probability",
      "lineage": "项目冻结计算或可追溯独立复算",
      "locator": "aliases"
    }
  ],
  "type": "claim"
}
```

### Check science

```json
{
  "artifact": "science",
  "claim_ids": [
    "coverage-claim",
    "range-claim",
    "alias-claim",
    "repeats-claim",
    "pdm-claim"
  ],
  "id": "science",
  "scope": "scientific",
  "targets": [
    "au",
    "au-si",
    "code",
    "data",
    "experimental-replay",
    "independent",
    "input",
    "matrix",
    "pr",
    "pr-si",
    "prior",
    "probability",
    "profile",
    "se",
    "se-si",
    "tensor",
    "tex"
  ],
  "type": "audit"
}
```

### Check visual

```json
{
  "artifact": "visual",
  "id": "visual",
  "pages": 9,
  "scope": "visual",
  "targets": [
    "tex",
    "pdf",
    "response-curves",
    "methods",
    "injection-coverage"
  ],
  "type": "audit"
}
```
