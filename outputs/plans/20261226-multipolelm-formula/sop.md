<!-- auto-generated from report contract; do not edit -->
# 取向核的 γ 射线角分布、方向关联与线偏振

Contract: multipolelm-formula / 1.3.1

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| part-1 | - | 引言 | write, sources, compile, pages |
| part-2 | - | 取向核与电磁跃迁 | write, sources, compile, pages |
| part-3 | - | 角分布与单线偏振 | write, sources, compile, pages |
| part-4 | - | 级联跃迁与方向关联 | write, sources, compile, pages |
| part-5 | - | 单线偏振与方向关联比 | write, sources, compile, pages |
| part-6 | - | 偏振方向关联 | write, sources, compile, pages |
| part-7 | - | 三种观测模式的比较 | write, sources, compile, pages |
| part-8 | - | 结语 | write, sources, compile, pages |
| part-9 | - | 附录 | write, sources, compile, pages |
| part-10 | - | 参考文献 | write, sources, compile, pages |

## Execution contracts

### Node write

| Field | Value |
| --- | --- |
| reader_question | 如何从磁子态逐项计算三种响应并从图上读出干涉、取向和门序效应？ |
| metric_ids |  |
| evidence_ids | droste, starosta, kramer, yamazaki, krane, dermateosian, steffen, ksw, klein, green, vt, smith, juelich, gorgen, evidence-tables, verify, calculation, magnetic, figure-code, lecture-literature, lecture-values, lecture-checks, calculation-code, illustration-code, signs, sign-checks |
| presentation | 中文单栏讲义、校核附录、图示索引及34幅随文图 |
| acceptance | artifact.tex, structure |
| depends_on |  |
| owner | 作者 |
| inputs | droste, starosta, kramer, yamazaki, krane, dermateosian, steffen, ksw, klein, green, vt, smith, juelich, gorgen, evidence-tables, verify, calculation, magnetic, figure-code, lecture-literature, lecture-values, lecture-checks, calculation-code, illustration-code, signs, sign-checks |
| outputs | tex, outline, alignment, comparison, azimuth, kf-azimuth, gate-view, same-b2, mix-sign, projection, legendre, aperture, analyzer, compton, field-directions, transfer, coherence, detector-swap, joint-map, kf-angle, upstream, polar-map, radiation-010, yb490, two-solutions, droste-loci, two-path, rotation, coupling, phase, vanish, green-example, kf-bounds, gate-proof, diagrams, comparison-data, azimuth-data |

### Node sources

| Field | Value |
| --- | --- |
| reader_question | 偏振的相位如何确定？角比表的差异能否归于取向和几何？ |
| metric_ids |  |
| evidence_ids | droste, starosta, kramer, yamazaki, krane, dermateosian, steffen, ksw, klein, green, vt, smith, juelich, gorgen, evidence-tables, verify, calculation, magnetic, figure-code, lecture-literature, lecture-values, lecture-checks, calculation-code, illustration-code, signs, sign-checks |
| presentation | 核验原图条件、原表数值、正交分量、角序、方位平均、混合比双根及门轴正性 |
| acceptance | gate-direction, polarization, kf-rows, positivity, tables, same-angle, matrix, calibration, source-check |
| depends_on | write |
| owner | 原文核对者 |
| inputs | tex, outline, droste, starosta, kramer, yamazaki, krane, dermateosian, steffen, ksw, klein, green, vt, smith, juelich, gorgen, evidence-tables, verify, calculation, magnetic, figure-code, lecture-literature, lecture-values, lecture-checks, calculation-code, illustration-code, signs, sign-checks |
| outputs | science |

### Node compile

| Field | Value |
| --- | --- |
| reader_question | 本版源码、日志和 PDF 是否对应同一次构建？ |
| metric_ids |  |
| evidence_ids |  |
| presentation | 实际命令、退出码和文件摘要 |
| acceptance | bound-build, pdf-pages |
| depends_on | write |
| owner | 编译者 |
| inputs | tex, alignment, comparison, azimuth, kf-azimuth, gate-view, same-b2, mix-sign, projection, legendre, aperture, analyzer, compton, field-directions, transfer, coherence, detector-swap, joint-map, kf-angle, upstream, polar-map, radiation-010, yb490, two-solutions, droste-loci, two-path, rotation, coupling, phase, vanish, green-example, kf-bounds, gate-proof, diagrams, comparison-data, azimuth-data |
| outputs | pdf, log, build |

### Node pages

| Field | Value |
| --- | --- |
| reader_question | 逐页检查是否覆盖最终 PDF 的公式、图表和分页？ |
| metric_ids |  |
| evidence_ids |  |
| presentation | 渲染清单及各页 PNG 的核对记录 |
| acceptance | page-check |
| depends_on | compile |
| owner | 逐页核对者 |
| inputs | tex, pdf, build |
| outputs | render, visual |

## Metric definitions

## Acceptance checks

### Check structure

```json
{
  "artifact": "outline",
  "headings": [
    "引言",
    "取向核与电磁跃迁",
    "角分布与单线偏振",
    "级联跃迁与方向关联",
    "单线偏振与方向关联比",
    "偏振方向关联",
    "三种观测模式的比较",
    "结语",
    "附录",
    "参考文献"
  ],
  "id": "structure",
  "type": "headings"
}
```

### Check gate-direction

```json
{
  "alternative": "比较门组时还须考虑效率、立体角及偏振灵敏度差异对计数不对称度的影响。",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "gate-direction",
  "kind": "task-inference",
  "limitations": "限定级联次序、取向、偏振分析轴和有限门接受度。对称等价的门可给出相同结果。",
  "needle": "在偏振方向关联测量中，改变门方向可以改变所测跃迁的线偏振度。",
  "sources": [
    {
      "artifact": "droste",
      "lineage": "Droste 等的取向核级联理论",
      "locator": "1996, pp. 519–521, Eqs. (1), (12)–(15), pp. 522–523, PDCO geometry"
    },
    {
      "artifact": "starosta",
      "lineage": "Starosta 等的 EUROGAM-II 探测器配对，沿用 Droste 理论并勘正其式 (4)",
      "locator": "1999, p. 17 n. 1, pp. 21–23, §§5–6, Table 2"
    }
  ],
  "type": "claim"
}
```

### Check polarization

```json
{
  "alternative": "不同相位或电磁类型需按对应约定变换。",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "polarization",
  "kind": "task-inference",
  "limitations": "固定电场轴、同一 M1 与 E2 的混合比和辐射系数。",
  "needle": "按第十二章的约定，(15.12) 括号内后两项应取 $-1/3$、$+1/2$。",
  "sources": [
    {
      "artifact": "steffen",
      "lineage": "第12章与第15章作内在一致性检验",
      "locator": "第12章式(12.168)、(12.170)、(12.184)、(12.185)、(12.192)、(12.198)与第15章图15.1、式(15.9)至(15.16)"
    },
    {
      "artifact": "vt",
      "lineage": "Vaillancourt 与 Taras 的偏振代换",
      "locator": "第336至337页式(26)、(32)"
    },
    {
      "artifact": "green",
      "lineage": "Green 等的零二阶角分布系数算例",
      "locator": "第330页表1"
    },
    {
      "artifact": "sign-checks",
      "lineage": "有序乘积、两条电场发射路径及两套程序逐项核验",
      "locator": "ordered、field_test、pure、response"
    },
    {
      "artifact": "calculation",
      "lineage": "程序计算与多极展开",
      "locator": "green、single_grid"
    }
  ],
  "type": "claim"
}
```

### Check kf-rows

```json
{
  "alternative": "改变未列出的逐行条件、转录或历史程序的近似仍待原始输入区分。",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "kf-rows",
  "kind": "task-inference",
  "limitations": "点几何、纯多极、各组共用初态，线宽采用标准差参数。",
  "needle": "按原表的两位小数，六行相符，四行超出舍入范围。",
  "sources": [
    {
      "artifact": "kramer",
      "lineage": "1989 年期刊数据",
      "locator": "第334页表1、第335至336页图4及说明"
    },
    {
      "artifact": "juelich",
      "lineage": "同一作者组的研究所年报",
      "locator": "第176至177页表1的文字层数值抄录"
    },
    {
      "artifact": "calculation",
      "lineage": "独立磁子态求和与共同布居可行区间",
      "locator": "kf.rows 和 kf.population_constraints"
    }
  ],
  "type": "claim"
}
```

### Check positivity

```json
{
  "alternative": "逐门不同的选择、不同初态或额外扰动会改变前提。",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "positivity",
  "kind": "task-inference",
  "limitations": "同一第一跃迁，第二条纯门，共同配对和角权重。",
  "needle": "后五行无法同时来自这两组非负权重。",
  "sources": [
    {
      "artifact": "magnetic",
      "lineage": "直接求和的角动量归一化",
      "locator": "coupling、fixed_m"
    },
    {
      "artifact": "verify",
      "lineage": "纯门沿自身传播轴的有理数检验",
      "locator": "gate_certificate"
    },
    {
      "artifact": "calculation",
      "lineage": "逐投影核对两个严格正的多项式",
      "locator": "kf.gate_test"
    }
  ],
  "type": "claim"
}
```

### Check tables

```json
{
  "alternative": "有限立体角、配对、效率或保留不同有效位数会改变结果。",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "tables",
  "kind": "task-inference",
  "limitations": "代表方向为论文所给环中心的模型重建。",
  "needle": "十三个方向关联比均在末位舍入范围内。",
  "sources": [
    {
      "artifact": "starosta",
      "lineage": "同一实验的13组候选理论量",
      "locator": "第17页、第19至25页、表2至4"
    },
    {
      "artifact": "gorgen",
      "lineage": "独立的汞核计算表",
      "locator": "第142至143页式(1)、式(2)与表2的文字层数值抄录"
    },
    {
      "artifact": "calculation",
      "lineage": "统一代表方向、圆环近似和方向关联系数",
      "locator": "starosta、gorgen、zinc"
    }
  ],
  "type": "claim"
}
```

### Check same-angle

```json
{
  "alternative": "初态宇称改变时纯电偶极也可给出同一角比。",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "same-angle",
  "kind": "task-inference",
  "limitations": "只在所示宽度、角序及点几何下比较。",
  "needle": "两个混合比给出同一个方向关联比。",
  "sources": [
    {
      "artifact": "droste",
      "lineage": "同级联第一条和第二条的偏振分析",
      "locator": "第523–524页图7和相邻讨论"
    },
    {
      "artifact": "lecture-checks",
      "lineage": "给定几何下的正算核对",
      "locator": "双根代回及角序检验"
    }
  ],
  "type": "claim"
}
```

### Check matrix

```json
{
  "alternative": "全空间平均与只取固定方位各有不同的结果。",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "matrix",
  "kind": "task-inference",
  "limitations": "初态布居轴对称，沿束轴量子化。",
  "needle": "固定极角的方位平均保留中间态的对角布居。",
  "sources": [
    {
      "artifact": "calculation-code",
      "lineage": "单步发射和整圈积分",
      "locator": "对方向条件作独立振幅求和"
    },
    {
      "artifact": "lecture-values",
      "lineage": "归一化中间态供比较",
      "locator": "coherence、transfer 所用矩阵"
    }
  ],
  "type": "claim"
}
```

### Check calibration

```json
{
  "alternative": "不同装置和阈值需要各自的灵敏度。",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "calibration",
  "kind": "task-inference",
  "limitations": "保留原表的标定几何及能区。",
  "needle": "偏振灵敏度随光子能量改变。",
  "sources": [
    {
      "artifact": "starosta",
      "lineage": "实验数据、标定与核结构候选",
      "locator": "第17至19页表1及图3，第23页表2及图7"
    },
    {
      "artifact": "lecture-literature",
      "lineage": "原表不确定度与理论栏分列",
      "locator": "Starosta 1999"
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
    "gate-direction",
    "polarization",
    "kf-rows",
    "positivity",
    "tables",
    "same-angle",
    "matrix",
    "calibration"
  ],
  "id": "source-check",
  "scope": "scientific",
  "targets": [
    "tex",
    "outline",
    "droste",
    "starosta",
    "kramer",
    "yamazaki",
    "krane",
    "dermateosian",
    "steffen",
    "ksw",
    "klein",
    "green",
    "vt",
    "smith",
    "juelich",
    "gorgen",
    "evidence-tables",
    "verify",
    "calculation",
    "magnetic",
    "figure-code",
    "lecture-literature",
    "lecture-values",
    "lecture-checks",
    "calculation-code",
    "illustration-code",
    "signs",
    "sign-checks"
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
    "log",
    "pdf",
    "alignment",
    "comparison",
    "azimuth",
    "kf-azimuth",
    "gate-view",
    "same-b2",
    "mix-sign",
    "projection",
    "legendre",
    "aperture",
    "analyzer",
    "compton",
    "field-directions",
    "transfer",
    "coherence",
    "detector-swap",
    "joint-map",
    "kf-angle",
    "upstream",
    "polar-map",
    "radiation-010",
    "yb490",
    "two-solutions",
    "droste-loci",
    "two-path",
    "rotation",
    "coupling",
    "phase",
    "vanish",
    "green-example",
    "kf-bounds",
    "gate-proof",
    "diagrams",
    "comparison-data",
    "azimuth-data"
  ],
  "type": "build-log"
}
```

### Check pdf-pages

```json
{
  "artifact": "pdf",
  "id": "pdf-pages",
  "pages": 63,
  "type": "pdf"
}
```

### Check page-check

```json
{
  "artifact": "visual",
  "id": "page-check",
  "pages": 63,
  "scope": "visual",
  "targets": [
    "tex",
    "pdf",
    "render"
  ],
  "type": "audit"
}
```
