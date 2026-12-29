<!-- auto-generated from report contract; do not edit -->
# 有限探测角下 P-ADO 与 P-DCO 的混合比估计、误差与多解

Contract: single-likelihood-20261229 / 1.3.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| s1 | - | 单点反演与中心 | science, compile, pages |
| s2 | - | 似然区间与覆盖 | science, compile, pages |
| s3 | - | 物理分辨力与附加角比 | science, compile, pages |
| s4 | - | 使用与复核 | science, compile, pages |

## Execution contracts

### Node science

| Field | Value |
| --- | --- |
| reader_question | 一个观测点能否识别 δ，误差带能否支持 E2 占优？ |
| metric_ids | cross |
| evidence_ids | protocol, observations, roots, root-audit, support, intervals, coverage, noise, readback, opponents, ceiling, weak, legacy, curve, geometry, inversion, region, calibrate, selection, validation, program, arms, workbook, plot, refs, tex, fig-preimages, fig-likelihood, fig-sets, fig-repeat, fig-weakness, fig-arms, fig-examples, latest, catalog, counts, direction, structure_test, ordered, rank, tails, refball, controls, measures, resolution, fits, real, guard, weights, stress, effect, sheet_check, code-reader_data, code-workbook_results, code-population, code-eliminate, code-resolution_check, code-priority, code-refline, external, benchmark, precedent, reference-set, fig-measures, fig-acceptance, fig-angle_error, fig-reference, fig-lattice, lattice, lattice-counts, lattice-source, physical-check, edge-code, edge-cases, numeric-replay, reader-notes, replay-notes |
| presentation | 逐支结果、取向极限和噪声复核 |
| acceptance | structure, figures, cross-count, ambiguity, calibration, power, source-check, measure-meaning, extra-line, response-rank, lines, center-risk, grid-origin |
| depends_on |  |
| owner | 本轮研究总控 |
| inputs | protocol, observations, roots, root-audit, support, intervals, coverage, noise, readback, opponents, ceiling, weak, legacy, curve, geometry, inversion, region, calibrate, selection, validation, program, arms, workbook, plot, refs, tex, fig-preimages, fig-likelihood, fig-sets, fig-repeat, fig-weakness, fig-arms, fig-examples, latest, catalog, counts, direction, structure_test, ordered, rank, tails, refball, controls, measures, resolution, fits, real, guard, weights, stress, effect, sheet_check, code-reader_data, code-workbook_results, code-population, code-eliminate, code-resolution_check, code-priority, code-refline, external, benchmark, precedent, reference-set, fig-measures, fig-acceptance, fig-angle_error, fig-reference, fig-lattice, lattice, lattice-counts, lattice-source, physical-check, edge-code, edge-cases, numeric-replay, reader-notes, replay-notes |
| outputs | outline, science |

### Node compile

| Field | Value |
| --- | --- |
| reader_question | 图件、公式和表格是否为本批产物？ |
| metric_ids |  |
| evidence_ids | tex |
| presentation | 双遍 XeLaTeX 和哈希核验 |
| acceptance | build-check, pdf-check |
| depends_on | science |
| owner | 编译者 |
| inputs | tex, fig-preimages, fig-likelihood, fig-sets, fig-repeat, fig-weakness, fig-arms, fig-examples, fig-measures, fig-acceptance, fig-angle_error, fig-reference, fig-lattice |
| outputs | pdf, log, build |

### Node pages

| Field | Value |
| --- | --- |
| reader_question | 逐页显示、文字和图表是否完整？ |
| metric_ids |  |
| evidence_ids | pdf |
| presentation | 渲染最终 PDF 并按页回读 |
| acceptance | page-check |
| depends_on | compile |
| owner | 视觉复核者 |
| inputs | pdf, tex |
| outputs | render, visual |

## Metric definitions

### Metric cross

| Field | Value |
| --- | --- |
| definition | 同时含 E2 和 M1 严格占优等优根的确定中心数 |
| numerator | 两侧均有正算等优根的案例数 |
| denominator | 240 个确定中心 |
| grain | 每条模拟观测 |
| time_window | 本批固定设计 |
| missing_rule | 保留未定，等强点单列 |
| unit | 例 |

```json
{
  "artifact": "root-audit",
  "pointer": "/summary/all/both_sides"
}
```

## Acceptance checks

### Check structure

```json
{
  "artifact": "outline",
  "headings": [
    "单点反演与中心",
    "似然区间与覆盖",
    "物理分辨力与附加角比",
    "使用与复核"
  ],
  "id": "structure",
  "type": "headings"
}
```

### Check figures

```json
{
  "artifact": "tex",
  "figures": [
    {
      "artifact": "fig-preimages",
      "label": "figures/preimages.pdf"
    },
    {
      "artifact": "fig-likelihood",
      "label": "figures/likelihood.pdf"
    },
    {
      "artifact": "fig-sets",
      "label": "figures/sets.pdf"
    },
    {
      "artifact": "fig-repeat",
      "label": "figures/repeat.pdf"
    },
    {
      "artifact": "fig-weakness",
      "label": "figures/weakness.pdf"
    },
    {
      "artifact": "fig-arms",
      "label": "figures/arms.pdf"
    },
    {
      "artifact": "fig-examples",
      "label": "figures/examples.pdf"
    },
    {
      "artifact": "fig-measures",
      "label": "figures/measures.pdf"
    },
    {
      "artifact": "fig-acceptance",
      "label": "figures/acceptance.pdf"
    },
    {
      "artifact": "fig-angle_error",
      "label": "figures/angle_error.pdf"
    },
    {
      "artifact": "fig-reference",
      "label": "figures/reference.pdf"
    },
    {
      "artifact": "fig-lattice",
      "label": "figures/lattice.pdf"
    }
  ],
  "id": "figures",
  "type": "references"
}
```

### Check cross-count

```json
{
  "artifact": "outline",
  "id": "cross-count",
  "metric_id": "cross",
  "selector": {
    "prefix": "跨占优中心共 ",
    "suffix": " 例。"
  },
  "type": "metric"
}
```

### Check ambiguity

```json
{
  "alternative": "扰动破坏四根，剖面段数与根数不同",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "ambiguity",
  "kind": "model-result",
  "limitations": "固定相位、单线偏振及上游纯 E2 门，数值结论限于已存通道",
  "needle": "四个等优中心",
  "sources": [
    {
      "artifact": "roots",
      "lineage": "multipoleLM 0.1.0 条件响应",
      "locator": "L031 行的四个幅比、取向及回代残差"
    }
  ],
  "type": "claim"
}
```

### Check calibration

```json
{
  "alternative": "相关误差、择短或筛选后的覆盖可能失效",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "calibration",
  "kind": "model-result",
  "limitations": "名义响应和固定独立高斯误差，涵盖所有可能根",
  "needle": "整组覆盖",
  "sources": [
    {
      "artifact": "readback",
      "lineage": "multipoleLM 0.1.0 条件响应",
      "locator": "12 个设计的 joint 行及独立高斯格概率下界"
    }
  ],
  "type": "claim"
}
```

### Check power

```json
{
  "alternative": "实验计数律变化或额外观测会改变界",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "power",
  "kind": "model-result",
  "limitations": "注入的已知误差下对全域满足覆盖的程序",
  "needle": "功效上界",
  "sources": [
    {
      "artifact": "ceiling",
      "lineage": "multipoleLM 0.1.0 条件响应",
      "locator": "summary.DCO_0 与对应各行的同协方差竞争点"
    }
  ],
  "type": "claim"
}
```

### Check source-check

```json
{
  "artifact": "science",
  "claim_ids": [
    "ambiguity",
    "calibration",
    "power",
    "measure-meaning",
    "extra-line",
    "response-rank",
    "lines",
    "center-risk",
    "grid-origin"
  ],
  "id": "source-check",
  "scope": "scientific",
  "targets": [
    "protocol",
    "observations",
    "roots",
    "root-audit",
    "support",
    "intervals",
    "coverage",
    "noise",
    "readback",
    "opponents",
    "ceiling",
    "weak",
    "legacy",
    "curve",
    "geometry",
    "inversion",
    "region",
    "calibrate",
    "selection",
    "validation",
    "program",
    "arms",
    "workbook",
    "plot",
    "refs",
    "tex",
    "fig-preimages",
    "fig-likelihood",
    "fig-sets",
    "fig-repeat",
    "fig-weakness",
    "fig-arms",
    "fig-examples",
    "outline",
    "latest",
    "catalog",
    "counts",
    "direction",
    "structure_test",
    "ordered",
    "rank",
    "tails",
    "refball",
    "controls",
    "measures",
    "resolution",
    "fits",
    "real",
    "guard",
    "weights",
    "stress",
    "effect",
    "sheet_check",
    "code-reader_data",
    "code-workbook_results",
    "code-population",
    "code-eliminate",
    "code-resolution_check",
    "code-priority",
    "code-refline",
    "external",
    "benchmark",
    "precedent",
    "reference-set",
    "fig-measures",
    "fig-acceptance",
    "fig-angle_error",
    "fig-reference",
    "fig-lattice",
    "lattice",
    "lattice-counts",
    "lattice-source",
    "physical-check",
    "edge-code",
    "edge-cases",
    "numeric-replay",
    "reader-notes",
    "replay-notes"
  ],
  "type": "audit"
}
```

### Check build-check

```json
{
  "artifact": "log",
  "binding_artifact": "build",
  "id": "build-check",
  "required_text": "Output written on",
  "targets": [
    "tex",
    "fig-preimages",
    "fig-likelihood",
    "fig-sets",
    "fig-repeat",
    "fig-weakness",
    "fig-arms",
    "fig-examples",
    "log",
    "pdf",
    "fig-measures",
    "fig-acceptance",
    "fig-angle_error",
    "fig-reference",
    "fig-lattice"
  ],
  "type": "build-log"
}
```

### Check pdf-check

```json
{
  "artifact": "pdf",
  "id": "pdf-check",
  "pages": 19,
  "type": "pdf"
}
```

### Check page-check

```json
{
  "artifact": "visual",
  "id": "page-check",
  "pages": 19,
  "scope": "visual",
  "targets": [
    "tex",
    "pdf",
    "render"
  ],
  "type": "audit"
}
```

### Check measure-meaning

```json
{
  "alternative": "同点面积重复计算",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "measure-meaning",
  "kind": "model-result",
  "limitations": "归一化与先验有关",
  "needle": "测度",
  "sources": [
    {
      "artifact": "measures",
      "lineage": "本研究数值审计、核反应与测量假设",
      "locator": "上限、四种权重和修正记录"
    }
  ],
  "type": "claim"
}
```

### Check extra-line

```json
{
  "alternative": "混合布居可恢复 M1 支",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "extra-line",
  "kind": "model-result",
  "limitations": "同一制备、已知纯 E2 和协方差",
  "needle": "参考角比",
  "sources": [
    {
      "artifact": "refball",
      "lineage": "本研究数值审计、核反应与测量假设",
      "locator": "参考线临界误差、三维球与条件窗口"
    }
  ],
  "type": "claim"
}
```

### Check response-rank

```json
{
  "alternative": "DCO 角关联含高阶项",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "response-rank",
  "kind": "model-result",
  "limitations": "两个角组，P-ADO 共同初态",
  "needle": "四次",
  "sources": [
    {
      "artifact": "rank",
      "lineage": "本研究数值审计、核反应与测量假设",
      "locator": "候选根与实际相容性"
    }
  ],
  "type": "claim"
}
```

### Check lines

```json
{
  "alternative": "标定微扰会改变边缘判断",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "lines",
  "kind": "model-result",
  "limitations": "测得误差、角组和门序假设",
  "needle": "1399.8",
  "sources": [
    {
      "artifact": "real",
      "lineage": "本研究数值审计、核反应与测量假设",
      "locator": "Kr 与 Xe 的逐线条件结果"
    }
  ],
  "type": "claim"
}
```

### Check center-risk

```json
{
  "alternative": "误差可在多根间发生分配",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "center-risk",
  "kind": "model-result",
  "limitations": "固定协方差和互斥成功窗",
  "needle": "单中心",
  "sources": [
    {
      "artifact": "tails",
      "lineage": "本研究数值审计、核反应与测量假设",
      "locator": "有号角、射影角及多点精度界"
    }
  ],
  "type": "claim"
}
```

### Check grid-origin

```json
{
  "alternative": "数值对齐造成表观命中，平移稳定亦不能证明唯一性",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "grid-origin",
  "kind": "model-result",
  "limitations": "只比较离散峰标签，保留物理支持域及误差",
  "needle": "半步",
  "sources": [
    {
      "artifact": "lattice-counts",
      "lineage": "原输入和历史剖面、相同的测量误差",
      "locator": "summary 中 half_s 组及各几何的平移检验"
    }
  ],
  "type": "claim"
}
```
