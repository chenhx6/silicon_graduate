<!-- auto-generated from report contract; do not edit -->
# P–ADO 单点混合比研究报告生产契约

Contract: pado-single-point / 7

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| question | - | 从一个实验点读出混合比 | write, locate, review |
| model | - | 前向响应与符号 | write, locate, review |
| inference | - | 估计值与置信集合 | infer, write, locate, review |
| roots | - | 两种几何的真值注入 | roots, write, locate, review |
| experiment | - | 实测案例 | sources, write, locate, review |
| geometry | - | 可消去取向的角组 | geometry, write, locate, review |
| coverage | - | 全套案例验收 | inject-suite, measure-suite, write, locate, review |
| reuse | - | 实验使用与复算 | write, locate, review |
| bibliography | - | 参考文献 | sources, write, locate, review |

## Execution contracts

### Node sources

| Field | Value |
| --- | --- |
| reader_question | 哪些实验观测能给单点误差和几何提供依据？ |
| metric_ids |  |
| evidence_ids | brief |
| presentation | 实测量、角组、标定、上下误差及原文定位 |
| acceptance | artifact.experiment-data, artifact.experimental-inputs |
| depends_on |  |
| owner | 实验来源负责人 |
| inputs | brief, paper, supplement, frozen |
| outputs | experiment-data, experimental-inputs |

### Node roots

| Field | Value |
| --- | --- |
| reader_question | 哪些参数对代回前向响应可以重现同一中心？ |
| metric_ids |  |
| evidence_ids | brief, exact-code |
| presentation | 搜索域、边界、各根、同支参数对及双观测残差 |
| acceptance | artifact.exact-code, artifact.exact-data |
| depends_on |  |
| owner | 精确根计算负责人 |
| inputs | brief, exact-code, reference-code, frozen |
| outputs | exact-data |

### Node infer

| Field | Value |
| --- | --- |
| reader_question | 在同一响应及观测误差下，各估计方法允许哪些混合比？ |
| metric_ids |  |
| evidence_ids | inference-code, frozen |
| presentation | 估计量、分支区间、取向宽度及不确定度图 |
| acceptance | artifact.inference-data, artifact.fig-inference, artifact.fig-uncertainty |
| depends_on |  |
| owner | 反演计算负责人 |
| inputs | inference-code, brief, frozen, paper, supplement |
| outputs | inference-data, fig-inference, fig-uncertainty |

### Node geometry

| Field | Value |
| --- | --- |
| reader_question | 改变角组后，几何与测量精度怎样影响分支的可分辨性？ |
| metric_ids |  |
| evidence_ids | geometry-code, brief |
| presentation | 同条件几何对照与局部响应图 |
| acceptance | artifact.geometry-data, artifact.fig-geometry |
| depends_on |  |
| owner | 几何计算负责人 |
| inputs | brief, geometry-code, reference-code |
| outputs | geometry-data, fig-geometry |

### Node inject-suite

| Field | Value |
| --- | --- |
| reader_question | 两个角组在各符号、幅值和误差组合下是否逐点执行？ |
| metric_ids |  |
| evidence_ids | frozen, injection-suite-code, exact-data, inference-data |
| presentation | 每个几何和有符号混合比的中心与两次误差设定 |
| acceptance | artifact.injection-suite-code, artifact.injection-suite |
| depends_on | roots, infer |
| owner | 注入计算负责人 |
| inputs | brief, frozen, reference-code, exact-code, inference-code, exact-data, inference-data, injection-suite-code |
| outputs | injection-suite |

### Node measure-suite

| Field | Value |
| --- | --- |
| reader_question | 三核实测清单中每条跃迁能否对应到其实际处理结果？ |
| metric_ids |  |
| evidence_ids | experimental-inputs, experimental-suite-code, point-code |
| presentation | 输入跃迁逐条对账，标明拟合、分支或缺失边界 |
| acceptance | artifact.experimental-suite-code, artifact.point-code, artifact.experimental-suite, artifact.fig-experimental-suite |
| depends_on | sources, infer |
| owner | 实测计算负责人 |
| inputs | experimental-inputs, inference-data, frozen, inference-code, point-code, experimental-suite-code |
| outputs | experimental-suite, fig-experimental-suite |

### Node tables

| Field | Value |
| --- | --- |
| reader_question | 最终源中插入的两张表是否来自指定的案例数据？ |
| metric_ids |  |
| evidence_ids | table-code, injection-suite, experimental-inputs, experimental-suite |
| presentation | 两张由主协调者生成的 TeX 表 |
| acceptance | artifact.table-code, artifact.injection-table, artifact.experimental-table |
| depends_on | inject-suite, measure-suite |
| owner | 用户／主协调者 |
| inputs | table-code, injection-suite, experimental-inputs, experimental-suite |
| outputs | injection-table, experimental-table |

### Node precedents

| Field | Value |
| --- | --- |
| reader_question | 消去取向的既有方法与当前查新范围如何定位？ |
| metric_ids |  |
| evidence_ids | prior-manifest |
| presentation | 按真实取得物区分原文、摘要、元数据及不可获取记录 |
| acceptance | artifact.prior-art, artifact.prior-manifest |
| depends_on |  |
| owner | 文献查新负责人 |
| inputs | prior-manifest |
| outputs | prior-art |

### Node matched-pdm

| Field | Value |
| --- | --- |
| reader_question | 同样的观测中心和误差下，PDM 角 HDI 与直接估计的对照覆盖哪些案例？ |
| metric_ids |  |
| evidence_ids | pdm-suite-code, injection-suite, experimental-suite, inference-data |
| presentation | 以场景键、两项观测和两项误差逐一配对 |
| acceptance | artifact.pdm-suite-code, artifact.pdm-data |
| depends_on | inject-suite, measure-suite |
| owner | 同输入 PDM 对照负责人 |
| inputs | pdm-suite-code, inference-code, frozen, inference-data, injection-suite, experimental-suite |
| outputs | pdm-data |

### Node write

| Field | Value |
| --- | --- |
| reader_question | 读者能否从同一个点一路追到估计及其限制？ |
| metric_ids |  |
| evidence_ids | brief, exact-data, inference-data, geometry-data, experiment-data |
| presentation | 中文 LaTeX、公式、图注和实验原表引文 |
| acceptance | artifact.tex, figures |
| depends_on | sources, roots, infer, geometry, tables, precedents, matched-pdm |
| owner | 报告撰写者 |
| inputs | brief, exact-data, inference-data, geometry-data, experiment-data, injection-suite, experimental-inputs, experimental-suite, pdm-data, prior-art, injection-table, experimental-table, fig-inference, fig-uncertainty, fig-geometry, fig-experimental-suite |
| outputs | tex |

### Node locate

| Field | Value |
| --- | --- |
| reader_question | 章节、主张和数值能否分别定位到正文和原始输出？ |
| metric_ids | root-delta, interval-edge, pdm-suite-count, pdm-covered-95 |
| evidence_ids | tex, exact-data, inference-data, locators |
| presentation | 定位到实稿的本地章节索引及独立读取的 JSON 数值 |
| acceptance | content-headings, root-value, interval-value, pdm-case-value, pdm-hdi-value, injection-centers, injection-errors, experimental-rows, artifact.sop |
| depends_on | write |
| owner | 本报告 QA |
| inputs | tex, extractor, locators, exact-data, inference-data, injection-suite, experimental-inputs, experimental-suite, pdm-data, injection-table, experimental-table, prior-art, prior-manifest |
| outputs | content, expected, coverage-ledger, pdm-counts, sop |

### Node build

| Field | Value |
| --- | --- |
| reader_question | 最终 PDF 来自哪次编译？ |
| metric_ids |  |
| evidence_ids | tex, fig-inference, fig-uncertainty, fig-geometry, fig-experimental-suite |
| presentation | 最终日志、PDF 与构建记录 |
| acceptance | compiled, pdf-pages |
| depends_on | write |
| owner | 用户／主协调者 |
| inputs | tex, table-code, injection-table, experimental-table, pdm-suite-code, exact-data, inference-data, geometry-data, experiment-data, injection-suite, experimental-inputs, experimental-suite, pdm-data, prior-art, fig-inference, fig-uncertainty, fig-geometry, fig-experimental-suite |
| outputs | pdf, log, build |

### Node cli-boundaries

| Field | Value |
| --- | --- |
| reader_question | 通用单点入口怎样处理临界数值及投影外包络？ |
| metric_ids |  |
| evidence_ids | point-code, projection-code, boundary-code, inference-data |
| presentation | 默认 CLI 的 enclosure.levels、边界证据、内外域及未判区域 |
| acceptance | artifact.projection-code, artifact.boundary-code, artifact.boundary-data |
| depends_on | infer |
| owner | 通用单点数值验证负责人 |
| inputs | point-code, projection-code, boundary-code, inference-code, inference-data |
| outputs | boundary-data |

### Node archive

| Field | Value |
| --- | --- |
| reader_question | 研究归档清单中的文件是否仍对应最终成品？ |
| metric_ids |  |
| evidence_ids | pdf, tex, prior-manifest |
| presentation | 定稿后生成的研究归档清单及逐文件检查 |
| acceptance | artifact.archive-code, artifact.study-manifest |
| depends_on | build, cli-boundaries |
| owner | 用户／主协调者 |
| inputs | archive-code, pdf, tex, prior-manifest, exact-data, inference-data, geometry-data, experiment-data, injection-suite, experimental-inputs, experimental-suite, pdm-data, boundary-data, prior-art, fig-inference, fig-uncertainty, fig-geometry, fig-experimental-suite |
| outputs | study-manifest |

### Node inspect-pages

| Field | Value |
| --- | --- |
| reader_question | 每一页的公式、表格、图注及分页是否可读？ |
| metric_ids |  |
| evidence_ids | pdf |
| presentation | 完整页图和逐页实查记录 |
| acceptance | visual-audit |
| depends_on | build |
| owner | 用户／主协调者 |
| inputs | pdf |
| outputs | visual |

### Node review

| Field | Value |
| --- | --- |
| reader_question | 独立审核者能否从实际产物重查主张和案例覆盖？ |
| metric_ids |  |
| evidence_ids | tex, exact-data, inference-data, geometry-data, experiment-data |
| presentation | 逐项结论、原件定位、误差和竞争解释 |
| acceptance | root-branches, single-point-inference, uncertainty-meaning, geometry-response, experimental-provenance, full-suite-coverage, science-audit |
| depends_on | build, cli-boundaries |
| owner | 主协调者派发的独立审核者 |
| inputs | pdf, tex, brief, exact-code, inference-code, geometry-code, point-code, injection-suite-code, experimental-suite-code, exact-data, inference-data, geometry-data, experiment-data, injection-suite, experimental-inputs, experimental-suite, fig-inference, fig-uncertainty, fig-geometry, fig-experimental-suite, paper, supplement |
| outputs | science |

### Node accept

| Field | Value |
| --- | --- |
| reader_question | 同一版本是否同时满足科学、构建与逐页核验？ |
| metric_ids |  |
| evidence_ids | science, visual, build |
| presentation | 本地完整 check、verify 和独立运行历史 |
| acceptance | science-audit, visual-audit, compiled, pdf-pages, root-value, interval-value, figures |
| depends_on | locate, archive, inspect-pages, review |
| owner | 本报告 QA |
| inputs | sop, science, visual, build, pdf, content, expected, coverage-ledger, study-manifest |
| outputs |  |

## Metric definitions

### Metric root-delta

| Field | Value |
| --- | --- |
| definition | 实测案例 L04 在声明响应下的有符号混合比中心解 |
| numerator | 该分支的混合比 |
| denominator | 1 |
| grain | 一个几何、中心和分支 |
| time_window | 本次实测中心反解 |
| missing_rule | 缺分支或定位即停止该项核验 |
| unit | 1 |

```json
{
  "artifact": "exact-data",
  "pointer": "/cases/L04/roots/0/delta"
}
```

### Metric interval-edge

| Field | Value |
| --- | --- |
| definition | 实测案例 L04 在完整取向域上投影的 95% 混合比集合下端 |
| numerator | 该端点的混合比 |
| denominator | 1 |
| grain | 一个误差设定、方法、分支与侧别 |
| time_window | 本次单点推断 |
| missing_rule | 保留开区间、多分支和不可估边界，核对实际报告的有限端点 |
| unit | 1 |

```json
{
  "artifact": "inference-data",
  "pointer": "/cases/L04/domains/full/confidence_delta/95/delta_intervals/0/0"
}
```

### Metric pdm-suite-count

| Field | Value |
| --- | --- |
| definition | 同一观测和误差设置下，分别做直接估计与 PDM 对照的独立案例键总数 |
| numerator | 可拟合的注入误差场景和实测混合线的案例数 |
| denominator | 1 |
| grain | 一个案例及误差设定 |
| time_window | 本次同输入对照 |
| missing_rule | 缺键、重键、中心或误差漂移须定位 |
| unit | 1 |

```json
{
  "artifact": "pdm-counts",
  "pointer": "/case_count"
}
```

### Metric pdm-covered-95

| Field | Value |
| --- | --- |
| definition | 95% PDM 角最高密度集合包含该次注入真值的场景数 |
| numerator | 有注入真值且角最高密度集合包含真值的场景 |
| denominator | 1（计数），参考总体为注入误差场景 |
| grain | 一个确定性注入场景 |
| time_window | 本次同输入对照 |
| missing_rule | 实测真值未知，排除于这个计数 |
| unit | 1 |

```json
{
  "artifact": "pdm-data",
  "pointer": "/summary/injections/by_level/95/hdi_contains_truth"
}
```

## Acceptance checks

### Check content-headings

```json
{
  "artifact": "content",
  "headings": [
    "从一个实验点读出混合比",
    "前向响应与符号",
    "估计值与置信集合",
    "两种几何的真值注入",
    "实测案例",
    "可消去取向的角组",
    "全套案例验收",
    "实验使用与复算",
    "参考文献"
  ],
  "id": "content-headings",
  "type": "headings"
}
```

### Check root-value

```json
{
  "artifact": "content",
  "id": "root-value",
  "metric_id": "root-delta",
  "selector": {
    "prefix": "正文读数 root-delta = ",
    "suffix": " [1]"
  },
  "type": "metric"
}
```

### Check interval-value

```json
{
  "artifact": "content",
  "id": "interval-value",
  "metric_id": "interval-edge",
  "selector": {
    "prefix": "正文读数 interval-edge = ",
    "suffix": " [1]"
  },
  "type": "metric"
}
```

### Check pdm-case-value

```json
{
  "artifact": "content",
  "id": "pdm-case-value",
  "metric_id": "pdm-suite-count",
  "selector": {
    "prefix": "正文读数 pdm-suite-count = ",
    "suffix": " [1]"
  },
  "type": "metric"
}
```

### Check pdm-hdi-value

```json
{
  "artifact": "content",
  "id": "pdm-hdi-value",
  "metric_id": "pdm-covered-95",
  "selector": {
    "prefix": "正文读数 pdm-covered-95 = ",
    "suffix": " [1]"
  },
  "type": "metric"
}
```

### Check injection-centers

```json
{
  "artifact": "coverage-ledger",
  "declared": {
    "prefix": "正文登记中心共 ",
    "suffix": " 个"
  },
  "heading": "注入中心",
  "id": "injection-centers",
  "type": "count"
}
```

### Check injection-errors

```json
{
  "artifact": "coverage-ledger",
  "declared": {
    "prefix": "正文登记误差案例共 ",
    "suffix": " 组"
  },
  "heading": "误差案例",
  "id": "injection-errors",
  "type": "count"
}
```

### Check experimental-rows

```json
{
  "artifact": "coverage-ledger",
  "declared": {
    "prefix": "冻结输入登记跃迁共 ",
    "suffix": " 条"
  },
  "heading": "实测跃迁",
  "id": "experimental-rows",
  "type": "count"
}
```

### Check figures

```json
{
  "artifact": "tex",
  "figures": [
    {
      "artifact": "fig-inference",
      "label": "不同几何下"
    },
    {
      "artifact": "fig-uncertainty",
      "label": "对称误差下"
    },
    {
      "artifact": "fig-geometry",
      "label": "左图标出"
    },
    {
      "artifact": "fig-experimental-suite",
      "label": "对 25 条登记谱线区分"
    }
  ],
  "id": "figures",
  "type": "references"
}
```

### Check root-branches

```json
{
  "alternative": "网格最近点或局部最小也可能给出很小的残差",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "root-branches",
  "kind": "model-result",
  "limitations": "声明自旋、相位、响应和搜索域，区分边界、重根和数值容差",
  "needle": "给出了非全局单射的具体反例",
  "sources": [
    {
      "artifact": "tex",
      "lineage": "report",
      "locator": "本机 locators.claims.root-branches 定位的章节与原句"
    },
    {
      "artifact": "exact-data",
      "lineage": "exact-run",
      "locator": "所述中心、根、配对取向与代回残差"
    },
    {
      "artifact": "exact-code",
      "lineage": "exact-run",
      "locator": "中心构造、根的求取、边界与筛选"
    }
  ],
  "type": "claim"
}
```

### Check single-point-inference

```json
{
  "alternative": "积分、坐标变换与局部面积权重均可能改变边缘峰",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "single-point-inference",
  "kind": "task-inference",
  "limitations": "逐一说明隐参处理、权重及返回量所用坐标",
  "needle": "达到全局最小的全部",
  "sources": [
    {
      "artifact": "tex",
      "lineage": "report",
      "locator": "本机 locators.claims.single-point-inference 的原句"
    },
    {
      "artifact": "inference-data",
      "lineage": "inference-run",
      "locator": "同一中心的拟合、PDM、参数化和分支"
    },
    {
      "artifact": "inference-code",
      "lineage": "inference-run",
      "locator": "观测量顺序、误差、估计量与权重实现"
    },
    {
      "artifact": "boundary-data",
      "lineage": "cli-boundary-regression",
      "locator": "CLI 附件 cases 的 result.levels 与 synthetic 的相切、分母及预算检验"
    }
  ],
  "type": "claim"
}
```

### Check uncertainty-meaning

```json
{
  "alternative": "确定性真值包含与重复随机测量的覆盖率需要各自的证据",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "uncertainty-meaning",
  "kind": "task-inference",
  "limitations": "分别核对边缘区间、同支二维区域、观测误差和布居宽度",
  "needle": "二维联合域对真参数对的覆盖率",
  "sources": [
    {
      "artifact": "tex",
      "lineage": "report",
      "locator": "本机 locators.claims.uncertainty-meaning 的原句"
    },
    {
      "artifact": "inference-data",
      "lineage": "inference-run",
      "locator": "所引区间类型、阈值、分支和注入类型"
    },
    {
      "artifact": "fig-uncertainty",
      "lineage": "inference-run",
      "locator": "相应图面、轴与图例"
    },
    {
      "artifact": "pdm-data",
      "lineage": "matched-pdm-run",
      "locator": "cases 中同输入对照及 summary/injections/by_level/95/hdi_contains_truth"
    }
  ],
  "type": "claim"
}
```

### Check geometry-response

```json
{
  "alternative": "角域、误差或条件同时改变也能产生差别",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "geometry-response",
  "kind": "model-result",
  "limitations": "结论限于对应响应、误差模型和扫描域",
  "needle": "共同的二阶取向因子",
  "sources": [
    {
      "artifact": "tex",
      "lineage": "report",
      "locator": "本机 locators.claims.geometry-response 的原句"
    },
    {
      "artifact": "geometry-code",
      "lineage": "geometry-run",
      "locator": "角组、中心、比值方向与扫描定义"
    },
    {
      "artifact": "geometry-data",
      "lineage": "geometry-run",
      "locator": "原句所比较的两个几何条件"
    },
    {
      "artifact": "fig-geometry",
      "lineage": "geometry-run",
      "locator": "角组和对照图例"
    },
    {
      "artifact": "prior-art",
      "lineage": "prior-art-review",
      "locator": "finding、algebra 和 Fieller 的先例及适用条件"
    },
    {
      "artifact": "prior-manifest",
      "lineage": "prior-art-review",
      "locator": "每个实际获取文件的原始 URL、类型、大小及哈希；区分已取得材料与检索边界"
    }
  ],
  "type": "claim"
}
```

### Check experimental-provenance

```json
{
  "alternative": "同次采集的多篇引文、比值方向或标定差异会影响解释",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "experimental-provenance",
  "kind": "direct-report",
  "limitations": "保留原记号、不对称误差、角组、标定及实际取得的原件范围",
  "needle": "计作独立信息",
  "sources": [
    {
      "artifact": "tex",
      "lineage": "report",
      "locator": "本机 locators.claims.experimental-provenance 的原句与引文"
    },
    {
      "artifact": "experiment-data",
      "lineage": "experimental-source-inventory",
      "locator": "按所引跃迁、能量、观测定义回查对应原文页、表、行及版本"
    },
    {
      "artifact": "paper",
      "lineage": "lv-experiment",
      "locator": "Table 1 对应跃迁行；比对论文 Fig. 2 的解释"
    },
    {
      "artifact": "supplement",
      "lineage": "lv-experiment",
      "locator": "该实验补充材料 p. 1 Eqs. (1)–(2) 的观测量定义"
    }
  ],
  "type": "claim"
}
```

### Check full-suite-coverage

```json
{
  "alternative": "重复同一中心或混入不同跃迁可以保持总数却破坏覆盖",
  "artifact": "tex",
  "audit_id": "science-audit",
  "id": "full-suite-coverage",
  "kind": "task-inference",
  "limitations": "按输入身份和物理条件交代覆盖范围及无法求解项",
  "needle": "两种几何下的 20 个精确注入中心与 40 个误差场景均已逐一检查。",
  "sources": [
    {
      "artifact": "injection-suite",
      "lineage": "full-injection-run",
      "locator": "全部几何、符号、幅值和误差组合"
    },
    {
      "artifact": "experimental-inputs",
      "lineage": "measured-suite-input",
      "locator": "三核原始输入清单与逐跃迁定位"
    },
    {
      "artifact": "experimental-suite",
      "lineage": "measured-suite-run",
      "locator": "以相同跃迁键逐条匹配输出及可估条件"
    },
    {
      "artifact": "fig-experimental-suite",
      "lineage": "measured-suite-run",
      "locator": "图 4 逐线类别与结果"
    },
    {
      "artifact": "point-code",
      "lineage": "suite-method",
      "locator": "所用单点推断工具的入口"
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
    "root-branches",
    "single-point-inference",
    "uncertainty-meaning",
    "geometry-response",
    "experimental-provenance",
    "full-suite-coverage"
  ],
  "id": "science-audit",
  "independent": true,
  "scope": "scientific",
  "targets": [
    "tex",
    "pdf",
    "brief",
    "exact-code",
    "inference-code",
    "geometry-code",
    "point-code",
    "projection-code",
    "boundary-code",
    "injection-suite-code",
    "experimental-suite-code",
    "pdm-suite-code",
    "table-code",
    "injection-table",
    "experimental-table",
    "exact-data",
    "inference-data",
    "geometry-data",
    "experiment-data",
    "injection-suite",
    "experimental-inputs",
    "experimental-suite",
    "pdm-data",
    "boundary-data",
    "prior-art",
    "prior-manifest",
    "fig-inference",
    "fig-uncertainty",
    "fig-geometry",
    "fig-experimental-suite",
    "paper",
    "supplement"
  ],
  "type": "audit"
}
```

### Check compiled

```json
{
  "artifact": "log",
  "binding_artifact": "build",
  "id": "compiled",
  "required_text": "Output written on",
  "targets": [
    "tex",
    "table-code",
    "injection-table",
    "experimental-table",
    "pdm-suite-code",
    "exact-data",
    "inference-data",
    "geometry-data",
    "experiment-data",
    "injection-suite",
    "experimental-inputs",
    "experimental-suite",
    "pdm-data",
    "prior-art",
    "fig-inference",
    "fig-uncertainty",
    "fig-geometry",
    "fig-experimental-suite",
    "log",
    "pdf"
  ],
  "type": "build-log"
}
```

### Check pdf-pages

```json
{
  "artifact": "pdf",
  "id": "pdf-pages",
  "pages": 12,
  "type": "pdf"
}
```

### Check visual-audit

```json
{
  "artifact": "visual",
  "id": "visual-audit",
  "pages": 12,
  "scope": "visual",
  "targets": [
    "pdf"
  ],
  "type": "audit"
}
```
