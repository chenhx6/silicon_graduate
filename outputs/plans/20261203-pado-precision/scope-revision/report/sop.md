<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 混合比的精度研究报告（常规实测点口径）

Contract: pado-precision-report-scope / 1.1.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| part-1 | - | 一个点能给出怎样的定量结果 | write, deliver |
| part-2 | - | 何时出现全局同点 | write, deliver |
| part-3 | - | 固定误差下的双点精度上限 | write, deliver |
| part-4 | - | 在原观测误差下校准区间 | write, deliver |
| part-5 | - | 注入验收与分辨率 | write, deliver |
| part-6 | - | 三组实测数据的复算 | write, deliver |
| part-7 | - | 只在模拟中改变角响应的对照 | write, deliver |
| part-8 | - | 适用结论与复算位置 | write, deliver |

## Execution contracts

### Node research

| Field | Value |
| --- | --- |
| reader_question | 一个点在固定误差下携带多少有符号混合比信息？ |
| metric_ids |  |
| evidence_ids | inputs, se, pr |
| presentation | 理论、逐线复算和模拟覆盖 |
| acceptance | artifact.data, artifact.response, artifact.design |
| depends_on |  |
| owner | Codex research |
| inputs | model, design-code, inputs |
| outputs | data, response, design, utility, curves, coverage, experiment-rows, injection-rows |

### Node write

| Field | Value |
| --- | --- |
| reader_question | 如何呈现可辨识性、定量精度与实验边界？ |
| metric_ids |  |
| evidence_ids | data, design, response |
| presentation | LaTeX 与实际图表 |
| acceptance | bound-build, figures |
| depends_on | research |
| owner | Codex research |
| inputs | references, data, response, design, utility, curves, coverage, experiment-rows, injection-rows, brief |
| outputs | tex, pdf, log, readback, build |

### Node deliver

| Field | Value |
| --- | --- |
| reader_question | 最终文件是否绑定实际算例、公式和逐页渲染？ |
| metric_ids |  |
| evidence_ids | data, response, design |
| presentation | 事实定位和逐页验收 |
| acceptance | pdf-pages, page-audit, science-audit, rank, resolution, se-result, pr-errors, angle-scan, ordinary-lines |
| depends_on | write |
| owner | Codex self-audit |
| inputs | tex, pdf, data, response, design |
| outputs | science, visual, view |

## Metric definitions

## Acceptance checks

### Check pdf-pages

```json
{
  "artifact": "pdf",
  "id": "pdf-pages",
  "pages": 8,
  "type": "pdf"
}
```

### Check page-audit

```json
{
  "artifact": "visual",
  "id": "page-audit",
  "pages": 8,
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
    "curves",
    "coverage",
    "experiment-rows",
    "injection-rows"
  ],
  "type": "build-log"
}
```

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "rank",
    "resolution",
    "se-result",
    "pr-errors",
    "angle-scan",
    "ordinary-lines"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "tex",
    "model",
    "data",
    "response",
    "design",
    "utility",
    "inputs",
    "se",
    "pr",
    "brief"
  ],
  "type": "audit"
}
```

### Check figures

```json
{
  "artifact": "tex",
  "figures": [
    {
      "artifact": "curves",
      "label": "{../curves.pdf}"
    },
    {
      "artifact": "coverage",
      "label": "{../coverage.pdf}"
    }
  ],
  "id": "figures",
  "type": "references"
}
```

### Check rank

```json
{
  "alternative": "更高自旋保留秩四，按实际角响应检验",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "rank",
  "kind": "model-result",
  "limitations": "单线轴对称响应，秩四不可达",
  "needle": "1.45647",
  "sources": [
    {
      "artifact": "data",
      "lineage": "独立光子振幅与解析二阶系数",
      "locator": "rank_two_geometry_check"
    }
  ],
  "type": "claim"
}
```

### Check resolution

```json
{
  "alternative": "几何能提高分离，单次已观测集合由反演计算",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "resolution",
  "kind": "task-inference",
  "limitations": "共同的对称正态协方差与理想有限窗，概率是重复测量的界",
  "needle": "0.9004",
  "sources": [
    {
      "artifact": "data",
      "lineage": "固定误差与可回代参数对",
      "locator": "cases.retained.separation"
    }
  ],
  "type": "claim"
}
```

### Check se-result

```json
{
  "alternative": "原作者的联合拟合还用另一角观测",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "se-result",
  "kind": "model-result",
  "limitations": "使用名义环，共同门和响应需实验核验",
  "needle": "[-1.829,-1.399]",
  "sources": [
    {
      "artifact": "data",
      "lineage": "单线模型条件复算",
      "locator": "cases.B26_783p5.marginal_normal_set"
    },
    {
      "artifact": "se",
      "lineage": "刊载观测误差",
      "locator": "Table 1 与补充材料 Eq. (2)"
    }
  ],
  "type": "claim"
}
```

### Check pr-errors

```json
{
  "alternative": "等混合两侧都有回代见证",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "pr-errors",
  "kind": "model-result",
  "limitations": "对称化，后向环权与近 90 度代表环为工作响应",
  "needle": "(0.105,0.040)",
  "sources": [
    {
      "artifact": "data",
      "lineage": "保持原中心和对称工作误差的复算",
      "locator": "cases.L22_747p3"
    },
    {
      "artifact": "pr",
      "lineage": "发表原表",
      "locator": "p.3 Table 1"
    }
  ],
  "type": "claim"
}
```

### Check angle-scan

```json
{
  "alternative": "弱取向或其它真值仍可产生宽集合",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "angle-scan",
  "kind": "model-result",
  "limitations": "理想角响应与条件注入，几何搜索按样点细化",
  "needle": "[-5.953,-4.031]",
  "sources": [
    {
      "artifact": "utility",
      "lineage": "以同一真值及固定工作误差重新生成的响应",
      "locator": "best_by_objective 与 paired_repeats"
    },
    {
      "artifact": "utility",
      "lineage": "连续竞争域数值包围",
      "locator": "selected_validation"
    }
  ],
  "type": "claim"
}
```

### Check ordinary-lines

```json
{
  "alternative": "特殊角组来自补充的模拟设计，所有解和实际精度由原测量给出。",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "ordinary-lines",
  "kind": "task-inference",
  "limitations": "限于本课题的 M1/E2 混合跃迁。反演仍须按具体谱线的实验响应和实际误差计算。",
  "needle": "对测量线无需设定特殊条件",
  "sources": [
    {
      "artifact": "brief",
      "lineage": "本轮课题口径",
      "locator": "研究目标及验收与交付"
    },
    {
      "artifact": "inputs",
      "lineage": "原中心、原误差、原角组输入",
      "locator": "25 条公开谱线登记"
    }
  ],
  "type": "claim"
}
```
