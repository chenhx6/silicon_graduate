<!-- auto-generated from report contract; do not edit -->
# P–ADO 与 P–DCO 联合反演双解的临界取向宽度比 s = σ/I

Contract: multipara / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| fold | - | 首次折叠与选角 | science, compile, pages |

## Execution contracts

### Node science

| Field | Value |
| --- | --- |
| reader_question | P–ADO 与 P–DCO 的首次折叠如何随角度和门序改变？ |
| metric_ids |  |
| evidence_ids | joint, plot, angles, pado, compare, rows, comparison, proof, results, derivation, tex, extra-checks.json, extra-comparison.png, extra-extension.pdf, extra-extension.png, extra-figures.py, extra-pado.png, extra-sensitivity.pdf, extra-sensitivity.png, extra-slice.csv, extra-types_bounds.csv, extra-types_map.pdf, extra-types_map.png, extra-types_plot.py, extra-types_test.py, extra-types_tests.csv, extra-validate.py |
| presentation | 核对多项式判据、数值来源、开域和反例，排除二维笨枚举和双解对搜集。 |
| acceptance | structure, figures, critical, source-check |
| depends_on |  |
| owner | 科学审阅者 |
| inputs | joint, plot, angles, pado, compare, rows, comparison, proof, results, derivation, tex, extra-checks.json, extra-comparison.png, extra-extension.pdf, extra-extension.png, extra-figures.py, extra-pado.png, extra-sensitivity.pdf, extra-sensitivity.png, extra-slice.csv, extra-types_bounds.csv, extra-types_map.pdf, extra-types_map.png, extra-types_plot.py, extra-types_test.py, extra-types_tests.csv, extra-validate.py |
| outputs | outline, science |

### Node compile

| Field | Value |
| --- | --- |
| reader_question | 编译日志与报告是否对应同一版源码和图件？ |
| metric_ids |  |
| evidence_ids | tex, derivation, pado, comparison, extra-comparison.png, extra-extension.pdf, extra-extension.png, extra-pado.png, extra-sensitivity.pdf, extra-sensitivity.png, extra-types_map.pdf, extra-types_map.png |
| presentation | 实际构建命令、退出码和文件摘要 |
| acceptance | bound-build, pdf-pages |
| depends_on | science |
| owner | 编译者 |
| inputs | tex, derivation, pado, comparison, extra-comparison.png, extra-extension.pdf, extra-extension.png, extra-pado.png, extra-sensitivity.pdf, extra-sensitivity.png, extra-types_map.pdf, extra-types_map.png |
| outputs | pdf, log, build |

### Node pages

| Field | Value |
| --- | --- |
| reader_question | 逐页核对是否覆盖公式、图例、裁切与分页？ |
| metric_ids |  |
| evidence_ids | tex, pdf, build |
| presentation | 按最终 PDF 绑定渲染清单及逐页检查记录 |
| acceptance | page-check |
| depends_on | compile |
| owner | 目视审阅者 |
| inputs | tex, pdf, build |
| outputs | render, visual |

## Metric definitions

## Acceptance checks

### Check structure

```json
{
  "artifact": "outline",
  "headings": [
    "首次折叠与选角"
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
      "artifact": "pado",
      "label": "pado.pdf"
    },
    {
      "artifact": "comparison",
      "label": "comparison.pdf"
    },
    {
      "artifact": "extra-extension.pdf",
      "label": "extension.pdf"
    },
    {
      "artifact": "extra-sensitivity.pdf",
      "label": "sensitivity.pdf"
    },
    {
      "artifact": "extra-types_map.pdf",
      "label": "types_map.pdf"
    }
  ],
  "id": "figures",
  "type": "references"
}
```

### Check critical

```json
{
  "alternative": "区分局部奇异、边界接触与域内首次折叠，核对退化根及显示截断。",
  "artifact": "tex",
  "audit_id": "source-check",
  "id": "critical",
  "kind": "model-result",
  "limitations": "单线 P，同宇称 M1/E2，d 为 0 或 1。按级联首态定义 s，0 < s < 2，混合角在正负 90 度之间，端点除外。P–DCO 分上下游纯拉伸 E2 门并作方位平均。核对该数值对应的角度、跃迁和门序。",
  "needle": "1.163965",
  "sources": [
    {
      "artifact": "plot",
      "lineage": "角度边界求根",
      "locator": "critical = brentq(lambda s:local_limit(s)-z26,1,1.3)"
    },
    {
      "artifact": "angles",
      "lineage": "plot.py 同次导出，非独立证据",
      "locator": "s 列中对应 critical 的采样行"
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
    "critical"
  ],
  "id": "source-check",
  "scope": "scientific",
  "targets": [
    "joint",
    "plot",
    "angles",
    "pado",
    "compare",
    "rows",
    "comparison",
    "proof",
    "results",
    "derivation",
    "tex",
    "outline",
    "extra-checks.json",
    "extra-comparison.png",
    "extra-extension.pdf",
    "extra-extension.png",
    "extra-figures.py",
    "extra-pado.png",
    "extra-sensitivity.pdf",
    "extra-sensitivity.png",
    "extra-slice.csv",
    "extra-types_bounds.csv",
    "extra-types_map.pdf",
    "extra-types_map.png",
    "extra-types_plot.py",
    "extra-types_test.py",
    "extra-types_tests.csv",
    "extra-validate.py"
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
    "derivation",
    "pado",
    "comparison",
    "log",
    "pdf",
    "extra-comparison.png",
    "extra-extension.pdf",
    "extra-extension.png",
    "extra-pado.png",
    "extra-sensitivity.pdf",
    "extra-sensitivity.png",
    "extra-types_map.pdf",
    "extra-types_map.png"
  ],
  "type": "build-log"
}
```

### Check pdf-pages

```json
{
  "artifact": "pdf",
  "id": "pdf-pages",
  "pages": 9,
  "type": "pdf"
}
```

### Check page-check

```json
{
  "artifact": "visual",
  "id": "page-check",
  "pages": 9,
  "scope": "visual",
  "targets": [
    "tex",
    "pdf",
    "render"
  ],
  "type": "audit"
}
```
