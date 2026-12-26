<!-- auto-generated from report contract; do not edit -->
# 取向核的 γ 射线角分布、方向关联与线偏振

Contract: multipolelm-formula / 1.1.0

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
| reader_question | 三种观测模式如何定义和比较？ |
| metric_ids |  |
| evidence_ids | droste, starosta, kramer, yamazaki, krane, dermateosian, steffen, ksw |
| presentation | 单份 TeX 正文、附录、参考文献和源码目录 |
| acceptance | artifact.tex, structure |
| depends_on |  |
| owner | 作者 |
| inputs | droste, starosta, kramer, yamazaki, krane, dermateosian, steffen, ksw |
| outputs | tex, outline, alignment, comparison, azimuth, diagrams, comparison-data, azimuth-data |

### Node sources

| Field | Value |
| --- | --- |
| reader_question | 门方向在哪些条件下影响线偏振度？ |
| metric_ids |  |
| evidence_ids | droste, starosta, kramer, yamazaki, krane, dermateosian, steffen, ksw |
| presentation | 逐项核对理论、实验几何、勘误及适用边界 |
| acceptance | gate-direction, source-check |
| depends_on | write |
| owner | 原文核对者 |
| inputs | tex, outline, droste, starosta, kramer, yamazaki, krane, dermateosian, steffen, ksw |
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
| inputs | tex, alignment, comparison, azimuth, diagrams, comparison-data, azimuth-data |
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

### Check source-check

```json
{
  "artifact": "science",
  "claim_ids": [
    "gate-direction"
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
    "ksw"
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
  "pages": 25,
  "type": "pdf"
}
```

### Check page-check

```json
{
  "artifact": "visual",
  "id": "page-check",
  "pages": 25,
  "scope": "visual",
  "targets": [
    "tex",
    "pdf",
    "render"
  ],
  "type": "audit"
}
```
