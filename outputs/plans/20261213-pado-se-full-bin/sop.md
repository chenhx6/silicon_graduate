<!-- auto-generated from report contract; do not edit -->
# 原 P–ADO 完整真均值格精度与同环分选证据

Contract: pado-se-full-bin-20261213 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence-section | - | 证据与逐行复算 | evidence |
| delivery-section | - | PDF 与 LaTeX | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 在原点、原角组和原误差下，哪些幅比和精度可以核证？ |
| metric_ids |  |
| evidence_ids | scope, original-ledger, halfspin-ledger, experimental-ledger, neighborhood, off-image, binned-power, bounded-pr747, transfer-pr747, covariance, au376, strict-full-bin, strict-correlated-full-bin, strict-correlated-quad, strict-printed, strict-full-bin-power, lineage, exact-closure, cross-sort, rounded-closure, counting, unique-root-power, unique-root-possible, au-checked, au-display, pr-power, peer, overview, se-rho-profile, wide-rho-coverage, wide-rho-power, main-rho-cover, main-rho-power, main-rho-audit, mask-aliases, mask-sources, fixed-cross, fixed-cross-cell, fixed-all, fixed-all-moving, fixed-all-atlas, fixed-all-alpha, robust-rho-upper, mask-union-points, mask-union-aperture, mask-gain-points, mask-gain-aperture, mask-joint-points, mask-joint-aperture, venue |
| presentation | Se 的连续响应和原舍入，O09 的同律，N09 原容差和三核分选 |
| acceptance | se-full-bin, se-full-bin-rho, se-deterministic, se-counting-covariance, se-gate-physics, se-cross-model, count-bound, n09-width, au-efficiency, pr-sign, au376-paired, pr747-caps, original-suite, complete-band-repeat, wide-band-repeat, mask-shift, mask-union, fixed-all-companions, angular-gain-range, fixed-all-moving, unknown-rho-band, science-check |
| depends_on |  |
| owner | Codex |
| inputs | scope, original-ledger, halfspin-ledger, experimental-ledger, neighborhood, off-image, binned-power, bounded-pr747, transfer-pr747, covariance, au376, strict-full-bin, strict-correlated-full-bin, strict-correlated-quad, strict-printed, strict-full-bin-power, lineage, exact-closure, cross-sort, rounded-closure, counting, unique-root-power, unique-root-possible, au-checked, au-display, pr-power, peer, overview, se-rho-profile, wide-rho-coverage, wide-rho-power, main-rho-cover, main-rho-power, main-rho-audit, mask-aliases, mask-sources, fixed-cross, fixed-cross-cell, fixed-all, fixed-all-moving, fixed-all-atlas, fixed-all-alpha, robust-rho-upper, mask-union-points, mask-union-aperture, mask-gain-points, mask-gain-aperture, mask-joint-points, mask-joint-aperture, venue |
| outputs | report-source, paper-source, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 研究报告与期刊作者稿是否可独立阅读及复算？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 图文报告、期刊作者稿和独立编译源码 |
| acceptance | report-pdf-check, report-visual-check, report-build-check, paper-pdf-check, paper-visual-check, paper-build-check |
| depends_on | evidence |
| owner | Codex |
| inputs | report-source, report-figure, retention-figure, full-bin-figure, paper-source, paper-figure, paper-full-bin-figure, paper-numbers, acceptance |
| outputs | report-pdf, paper-pdf, paper-package, report-build, report-visual, paper-build, paper-visual, sop |

## Metric definitions

## Acceptance checks

### Check se-full-bin

```json
{
  "alternative": "同一原误差和模型有整格可达下界",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-full-bin",
  "kind": "model-result",
  "limitations": "同响应、原两项独立高斯和原误差",
  "needle": "68.69977969",
  "sources": [
    {
      "artifact": "off-image",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "新像外格和严格真均值格的独立高斯对偶"
    },
    {
      "artifact": "strict-full-bin",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "有限真态与原印刷格证据"
    }
  ],
  "type": "claim"
}
```

### Check se-full-bin-rho

```json
{
  "alternative": "原精确真均值及小相关带的正证另核",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-full-bin-rho",
  "kind": "model-result",
  "limitations": "等保留及中心转换系数，真均值遍历原印刷格，边缘误差保持",
  "needle": "+0.03774",
  "sources": [
    {
      "artifact": "se-rho-profile",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "0.037740 至 0.038 的独立积分以及 Hermite  Bernstein 定向证书"
    },
    {
      "artifact": "strict-correlated-quad",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "独立螺旋度复算及定积分区间"
    }
  ],
  "type": "claim"
}
```

### Check se-deterministic

```json
{
  "alternative": "原实验的具体响应和实际协方差仍需原分选",
  "artifact": "paper-source",
  "audit_id": "science-check",
  "id": "se-deterministic",
  "kind": "model-result",
  "limitations": "原相对 20%，真实均值各允许偏离 0.004，抽样相关绝对值至多 1/128",
  "needle": "68.29069741",
  "sources": [
    {
      "artifact": "neighborhood",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "global_coverage_lower 与抽样协方差条件"
    },
    {
      "artifact": "binned-power",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "连续真均值闭区间内的最坏严格重复"
    },
    {
      "artifact": "strict-printed",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "前证精确原点"
    }
  ],
  "type": "claim"
}
```

### Check se-counting-covariance

```json
{
  "alternative": "不是实验实际相关或完整高斯取样的估计",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-counting-covariance",
  "kind": "model-result",
  "limitations": "清洁无权，固定校准并分离远臂与偏振事件",
  "needle": "同为 50",
  "sources": [
    {
      "artifact": "covariance",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "标记泊松的一阶算例，原两个边缘误差"
    }
  ],
  "type": "claim"
}
```

### Check se-gate-physics

```json
{
  "alternative": "逐窗有效保留率可不同，方向等权不固定这些标量",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-gate-physics",
  "kind": "model-result",
  "limitations": "共同清洁母样本，先发支互斥且逐窗计对",
  "needle": "至少为 0.49970",
  "sources": [
    {
      "artifact": "lineage",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "se_clean_cascade_necessary_condition"
    }
  ],
  "type": "claim"
}
```

### Check se-cross-model

```json
{
  "alternative": "原计量响应未能在公开数据中区分两个候选",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "se-cross-model",
  "kind": "model-result",
  "limitations": "不同逐窗响应、共同固定加性误差，采用全离散高斯和非负剩余侧馈",
  "needle": "两个先发窗的有效保留取末端窗的 16 倍时",
  "sources": [
    {
      "artifact": "exact-closure",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "outer_delta_t_target_t_feeder"
    },
    {
      "artifact": "cross-sort",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "equal_retention 与 different_retention"
    },
    {
      "artifact": "rounded-closure",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "闭观测格投影和正态边缘覆盖"
    }
  ],
  "type": "claim"
}
```

### Check count-bound

```json
{
  "alternative": "其他计数结构需用原计数律核定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "count-bound",
  "kind": "model-result",
  "limitations": "规定分臂远端计数模型、原冻结两误差档和两位小数",
  "needle": "31.73572",
  "sources": [
    {
      "artifact": "counting",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "cases/O09 与 O10：不同权重下的总变差及精确计数构造"
    }
  ],
  "type": "claim"
}
```

### Check n09-width

```json
{
  "alternative": "局部线性尺度不能代替全域核验",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "n09-width",
  "kind": "model-result",
  "limitations": "原 N09 P10、连续原误差、零相关",
  "needle": "半宽 1.4375",
  "sources": [
    {
      "artifact": "unique-root-power",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "upper_bounds：各容差高斯对偶上界"
    },
    {
      "artifact": "unique-root-possible",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "coverage_lower、strict_repeat_probability_lower"
    }
  ],
  "type": "claim"
}
```

### Check au-efficiency

```json
{
  "alternative": "逐环实际翼窗曝光仍未得到",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "au-efficiency",
  "kind": "model-result",
  "limitations": "条件固定有限场孔径、全取向、原边缘误差任意共同高斯相关",
  "needle": "40.35",
  "sources": [
    {
      "artifact": "au-checked",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "有限孔径清洁翼窗原误差对手"
    },
    {
      "artifact": "au-display",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "实验符合门与峰宽响应可达性"
    }
  ],
  "type": "claim"
}
```

### Check pr-sign

```json
{
  "alternative": "任意正对权时允许异号同点",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "pr-sign",
  "kind": "model-result",
  "limitations": "候选有效伙伴分布、原几何、全宽度及名义曝光约束",
  "needle": "74.75074",
  "sources": [
    {
      "artifact": "pr-power",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "wide_mask_candidate 及完整真均值印刷格功效"
    }
  ],
  "type": "claim"
}
```

### Check au376-paired

```json
{
  "alternative": "逐窗效率、峰宽和原有序探测对尚未唯一核定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "au376-paired",
  "kind": "model-result",
  "limitations": "可分离原环候选，原边缘误差、共同高斯相关任意及全取向",
  "needle": "54.053",
  "sources": [
    {
      "artifact": "au376",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "有限孔径七门、原谱图面积和规则无关精度上界"
    }
  ],
  "type": "claim"
}
```

### Check pr747-caps

```json
{
  "alternative": "原分选需用环曝光、控线与原峰形核验",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "pr747-caps",
  "kind": "model-result",
  "limitations": "先发及分测后的末端响应属于不同条件候选",
  "needle": "33.866",
  "sources": [
    {
      "artifact": "bounded-pr747",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "有限孔径前后门、原拟合中心和窄报上界"
    },
    {
      "artifact": "transfer-pr747",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "原控线测试曝光比和峰污染限制"
    }
  ],
  "type": "claim"
}
```

### Check original-suite

```json
{
  "alternative": "同一冻结注入无法利用额外信息改变物理同点",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "original-suite",
  "kind": "model-result",
  "limitations": "原冻结角组、误差、可量化判据及逐线声明响应",
  "needle": "四档可达、三十六档排除",
  "sources": [
    {
      "artifact": "original-ledger",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "原 40 档逐例判定"
    },
    {
      "artifact": "halfspin-ledger",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "补充 40 档逐例判定"
    },
    {
      "artifact": "experimental-ledger",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "25 条原谱与控制对账"
    }
  ],
  "type": "claim"
}
```

### Check complete-band-repeat

```json
{
  "alternative": "原分选与实际误差相关仍待核定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "complete-band-repeat",
  "kind": "model-result",
  "limitations": "固定等保留候选、原 0.03 两标准误、相关绝对值至多 1/128、固定报告规则",
  "needle": "68.36723806",
  "sources": [
    {
      "artifact": "main-rho-cover",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "393 个连续覆盖闭片及原取向"
    },
    {
      "artifact": "main-rho-power",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "576 个闭均值子格和 3143 幅比区段"
    },
    {
      "artifact": "main-rho-audit",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "独立精确宽度与高斯积分复核"
    }
  ],
  "type": "claim"
}
```

### Check wide-band-repeat

```json
{
  "alternative": "更高的正相关有严格排除界",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "wide-band-repeat",
  "kind": "model-result",
  "limitations": "固定等保留候选、原标准误、相关绝对值至多 1/64",
  "needle": "68.28053506",
  "sources": [
    {
      "artifact": "wide-rho-coverage",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "406 个连续覆盖闭片及候选响应"
    },
    {
      "artifact": "wide-rho-power",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "完整真均值格及 3441 支"
    }
  ],
  "type": "claim"
}
```

### Check mask-shift

```json
{
  "alternative": "同环实际权重需目标峰事件或分层净峰",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "mask-shift",
  "kind": "model-result",
  "limitations": "固定两角比臂、三门等权，分选改变只进入康普顿同环伴随权重",
  "needle": "-1.33296",
  "sources": [
    {
      "artifact": "mask-aliases",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "名义角和 3 度半孔径的两臂同点"
    },
    {
      "artifact": "mask-sources",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "原刊定位及公开资料取证"
    }
  ],
  "type": "claim"
}
```

### Check mask-union

```json
{
  "alternative": "并集范围跨越原定量窗",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "mask-union",
  "kind": "model-result",
  "limitations": "角比分选与门保留固定，等权其它伴随，全高斯边缘依赖",
  "needle": "-30/13",
  "sources": [
    {
      "artifact": "mask-union-points",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "名义极角全部取向和同环权的闭盒投影"
    },
    {
      "artifact": "mask-union-aperture",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "3 度半孔径的闭盒投影及完整真观测格存在性"
    }
  ],
  "type": "claim"
}
```

### Check fixed-all-companions

```json
{
  "alternative": "固定区间与圆盘投影为同一响应的不同规则",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "fixed-all-companions",
  "kind": "model-result",
  "limitations": "固定全同环 Compton、3 度半孔径、原有序配对候选",
  "needle": "68.92733",
  "sources": [
    {
      "artifact": "fixed-cross",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "0.03 原标准误，两臂跨环的圆盘投影"
    },
    {
      "artifact": "fixed-cross-cell",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "原观测格零残差存在性"
    },
    {
      "artifact": "fixed-all",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "两个角比臂均接收同环时的结果"
    }
  ],
  "type": "claim"
}
```

### Check angular-gain-range

```json
{
  "alternative": "其他配对权族仍需原分选",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "angular-gain-range",
  "kind": "model-result",
  "limitations": "跨度 33/40 到 1，遍历原同环与全取向",
  "needle": "-1.05",
  "sources": [
    {
      "artifact": "mask-gain-points",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "名义条件的全域角比尺度"
    },
    {
      "artifact": "mask-gain-aperture",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "有限孔径的全域尺度及初步外包"
    },
    {
      "artifact": "mask-joint-points",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "名义角的联立布居裁剪"
    },
    {
      "artifact": "mask-joint-aperture",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "有限孔径的联立布居裁剪"
    }
  ],
  "type": "claim"
}
```

### Check fixed-all-moving

```json
{
  "alternative": "实际配对、增益及误差律待核定",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "fixed-all-moving",
  "kind": "model-result",
  "limitations": "全同环偏振、跨环角比、3 度半孔径的固定候选",
  "needle": "76.09843194",
  "sources": [
    {
      "artifact": "fixed-all-moving",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "153 格确定性表，146 个闭幅比片及原误差带"
    },
    {
      "artifact": "fixed-all-atlas",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "完整真均值和观测格的移动中心约束"
    },
    {
      "artifact": "fixed-all-alpha",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "对比较格遍历内转换系数"
    }
  ],
  "type": "claim"
}
```

### Check unknown-rho-band

```json
{
  "alternative": "完整域的正构造到 1/64",
  "artifact": "report-source",
  "audit_id": "science-check",
  "id": "unknown-rho-band",
  "kind": "model-result",
  "limitations": "已声明的清洁等保留零同环权，固定残差度量，状态允许不同相关",
  "needle": "68.26999881603",
  "sources": [
    {
      "artifact": "robust-rho-upper",
      "lineage": "原数据、角响应及方法的有向复算",
      "locator": "正负两端覆盖竞争态的定向对偶及独立积分"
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
    "se-full-bin",
    "se-full-bin-rho",
    "se-deterministic",
    "se-counting-covariance",
    "se-gate-physics",
    "se-cross-model",
    "count-bound",
    "n09-width",
    "au-efficiency",
    "pr-sign",
    "au376-paired",
    "pr747-caps",
    "original-suite",
    "complete-band-repeat",
    "wide-band-repeat",
    "mask-shift",
    "mask-union",
    "fixed-all-companions",
    "angular-gain-range",
    "fixed-all-moving",
    "unknown-rho-band"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "scope",
    "original-ledger",
    "halfspin-ledger",
    "experimental-ledger",
    "neighborhood",
    "off-image",
    "binned-power",
    "bounded-pr747",
    "transfer-pr747",
    "covariance",
    "au376",
    "strict-full-bin",
    "strict-correlated-full-bin",
    "strict-correlated-quad",
    "strict-printed",
    "strict-full-bin-power",
    "lineage",
    "exact-closure",
    "cross-sort",
    "rounded-closure",
    "counting",
    "unique-root-power",
    "unique-root-possible",
    "au-checked",
    "au-display",
    "pr-power",
    "peer",
    "overview",
    "se-rho-profile",
    "wide-rho-coverage",
    "wide-rho-power",
    "main-rho-cover",
    "main-rho-power",
    "main-rho-audit",
    "mask-aliases",
    "mask-sources",
    "fixed-cross",
    "fixed-cross-cell",
    "fixed-all",
    "fixed-all-moving",
    "fixed-all-atlas",
    "fixed-all-alpha",
    "robust-rho-upper",
    "mask-union-points",
    "mask-union-aperture",
    "mask-gain-points",
    "mask-gain-aperture",
    "mask-joint-points",
    "mask-joint-aperture",
    "venue",
    "report-source",
    "paper-source"
  ],
  "type": "audit"
}
```

### Check report-pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf-check",
  "pages": 9,
  "type": "pdf"
}
```

### Check report-visual-check

```json
{
  "artifact": "report-visual",
  "id": "report-visual-check",
  "pages": 9,
  "scope": "visual",
  "targets": [
    "report-source",
    "report-pdf",
    "report-figure",
    "retention-figure",
    "full-bin-figure"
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
    "retention-figure",
    "full-bin-figure",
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
  "pages": 9,
  "type": "pdf"
}
```

### Check paper-visual-check

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-check",
  "pages": 9,
  "scope": "visual",
  "targets": [
    "paper-source",
    "paper-pdf",
    "paper-figure",
    "paper-full-bin-figure",
    "paper-numbers",
    "paper-package"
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
    "paper-figure",
    "paper-full-bin-figure",
    "paper-numbers",
    "paper-package",
    "paper-log"
  ],
  "type": "build-log"
}
```
