<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的方向接受区及三核原宽度

Contract: pado-directional-width-20261213 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence | - | 研究证据 | evidence |
| delivery | - | 中文研究报告和作者稿 | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 保原观测时哪些响应族和误差律达到原严格精度？ |
| metric_ids |  |
| evidence_ids | scope, integer, halfspin, experiment, o09, geometry, image, power, old-rectangle, se-original, moments, pr-uniform, pr-publication, pr-original, au-exposure, au-width, au-original |
| presentation | 方向覆盖、逐态宽度、原矩反例与原分选核验 |
| acceptance | original-scope, se-wide-power, se-moments, pr-uniform, au-physical, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | scope, integer, halfspin, experiment, o09, geometry, image, power, old-rectangle, se-original, moments, pr-uniform, pr-publication, pr-original, au-exposure, au-width, au-original |
| outputs | report-source, paper-source, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 报告、作者稿与源码可读且一致吗？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 中文图文 PDF、XeLaTeX 源和实际页图 |
| acceptance | report-build-check, report-visual-check, report-pdf-check, paper-build-check, paper-visual-check, paper-pdf-check |
| depends_on | evidence |
| owner | Codex |
| inputs | acceptance, report-source, paper-source, paper-numbers, report-figure, paper-figure |
| outputs | sop, report-pdf, paper-pdf, report-log, paper-log, report-visual, paper-visual, paper-package, report-build, paper-build |

## Metric definitions

## Acceptance checks

### Check original-scope

```json
{
  "alternative": "态依赖额外信息需独立证据",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "original-scope",
  "kind": "model-result",
  "limitations": "原条件与误差律",
  "needle": "31.73",
  "sources": [
    {
      "artifact": "scope",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "原输入和验收条件"
    },
    {
      "artifact": "integer",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "原 40 档"
    },
    {
      "artifact": "halfspin",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "补充半整数 40 档"
    },
    {
      "artifact": "experiment",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "三核 25 个实验和对照"
    },
    {
      "artifact": "o09",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "原 O09 同律"
    }
  ],
  "type": "claim"
}
```

### Check se-wide-power

```json
{
  "alternative": "实测需门与逐对响应核定",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "se-wide-power",
  "kind": "model-result",
  "limitations": "固定设计、联合高斯和指定候选曝光",
  "needle": "73.4122",
  "sources": [
    {
      "artifact": "geometry",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "both sign charts, 9 blocks, true mean enclosure"
    },
    {
      "artifact": "image",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "image of every observation point in every finite block"
    },
    {
      "artifact": "power",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "joint normal conditional enclosure across all correlations"
    },
    {
      "artifact": "old-rectangle",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "fixed raw-error rectangle repeat bound"
    },
    {
      "artifact": "se-original",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "原两数及纯线 table I"
    }
  ],
  "type": "claim"
}
```

### Check se-moments

```json
{
  "alternative": "允许误差形状随物理态变化",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "se-moments",
  "kind": "model-result",
  "limitations": "保留两个原标准差、零协方差及所有全局根宽度",
  "needle": "0.66083956",
  "sources": [
    {
      "artifact": "moments",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "rounded zero-covariance and smooth law exact masses"
    }
  ],
  "type": "claim"
}
```

### Check pr-uniform

```json
{
  "alternative": "实际分选未知",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "pr-uniform",
  "kind": "model-result",
  "limitations": "洁净共同门与相应纯线资格的候选",
  "needle": "68.23205",
  "sources": [
    {
      "artifact": "pr-uniform",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "fixed uniform physical candidates and complementary Gaussian correlation subranges"
    },
    {
      "artifact": "pr-publication",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "axis digitization, exposure-equivalent permutations"
    },
    {
      "artifact": "pr-original",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "Table I, Fig. 4 and gate"
    }
  ],
  "type": "claim"
}
```

### Check au-physical

```json
{
  "alternative": "分臂净峰、实际响应和联合误差未核定",
  "artifact": "report-source",
  "audit_id": "science-audit",
  "id": "au-physical",
  "kind": "model-result",
  "limitations": "配对能窗、计数尺度和有限孔径候选",
  "needle": "59.282",
  "sources": [
    {
      "artifact": "au-exposure",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "reciprocal gate exposure and 400 fraction"
    },
    {
      "artifact": "au-width",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "full rounded true-mean cell for 376.7"
    },
    {
      "artifact": "au-original",
      "lineage": "frozen original data or independently replayed physical proof",
      "locator": "Fig. 1(a,b,e,g,h) and Fig. 2"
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
    "original-scope",
    "se-wide-power",
    "se-moments",
    "pr-uniform",
    "au-physical"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "scope",
    "integer",
    "halfspin",
    "experiment",
    "o09",
    "geometry",
    "image",
    "power",
    "old-rectangle",
    "se-original",
    "moments",
    "pr-uniform",
    "pr-publication",
    "pr-original",
    "au-exposure",
    "au-width",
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
  "pages": 3,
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
  "pages": 3,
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
  "pages": 9,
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
  "pages": 9,
  "type": "pdf"
}
```
