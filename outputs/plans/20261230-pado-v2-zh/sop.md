<!-- auto-generated from report contract; do not edit -->
# P-ADO 第二版投稿稿件中文译稿核验

Contract: pado-v2-zh-20261230 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| s1 | - | 引言 | translate, compile, proof |
| s2 | - | 观测量与理论描述 | translate, compile, proof |
| s3 | - | 似然映射法 | translate, compile, proof |
| s4 | - | 结果与讨论 | translate, compile, proof |
| s5 | - | 总结 | translate, compile, proof |
| s6 | - | 一维概率密度模型 | translate, compile, proof |

## Execution contracts

### Node translate

| Field | Value |
| --- | --- |
| reader_question | 中文版是否逐段对应当前英文稿？ |
| metric_ids |  |
| evidence_ids | english, bibliography, style, class, fig1, fig2, fig3, fig4, fig5, fig6, fig7, fig8, fig9 |
| presentation | 翻译题名、正文、图注、表格和附录，保留原公式、引文和待补项。 |
| acceptance | outline-check, translation-check, constraint, figure-refs |
| depends_on |  |
| owner | Codex |
| inputs | english, bibliography, style, class, fig1, fig2, fig3, fig4, fig5, fig6, fig7, fig8, fig9 |
| outputs | zh, outline, science |

### Node compile

| Field | Value |
| --- | --- |
| reader_question | 中文稿能否按 NST 版式阅读？ |
| metric_ids |  |
| evidence_ids | zh, english, bibliography, style, class, fig1, fig2, fig3, fig4, fig5, fig6, fig7, fig8, fig9 |
| presentation | XeLaTeX 和 BibTeX 排版，核对图号、表号、公式编号与引文。 |
| acceptance | compilation, pdf-check |
| depends_on | translate |
| owner | Codex |
| inputs | zh, english, bibliography, style, class, fig1, fig2, fig3, fig4, fig5, fig6, fig7, fig8, fig9 |
| outputs | pdf, log, build |

### Node proof

| Field | Value |
| --- | --- |
| reader_question | 每页的图表、文字和公式是否可读？ |
| metric_ids |  |
| evidence_ids | pdf, zh |
| presentation | 逐页渲染，核对字体、分栏、图文位置及占位提示。 |
| acceptance | visual-check |
| depends_on | compile |
| owner | Codex |
| inputs | pdf, zh |
| outputs | render, visual |

## Metric definitions

## Acceptance checks

### Check outline-check

```json
{
  "artifact": "outline",
  "headings": [
    "引言",
    "观测量与理论描述",
    "似然映射法",
    "结果与讨论",
    "总结",
    "一维概率密度模型"
  ],
  "id": "outline-check",
  "type": "headings"
}
```

### Check figure-refs

```json
{
  "artifact": "zh",
  "figures": [
    {
      "artifact": "fig1",
      "label": "fig:response_surface"
    },
    {
      "artifact": "fig2",
      "label": "fig:response_surface"
    },
    {
      "artifact": "fig3",
      "label": "fig:critical_angle"
    },
    {
      "artifact": "fig4",
      "label": "fig:au187_likelihood"
    },
    {
      "artifact": "fig5",
      "label": "fig:au187_profile"
    },
    {
      "artifact": "fig6",
      "label": "fig:au187_alignment"
    },
    {
      "artifact": "fig7",
      "label": "fig:benchmark_comparison"
    },
    {
      "artifact": "fig8",
      "label": "fig:synthetic_likelihood"
    },
    {
      "artifact": "fig9",
      "label": "fig:synthetic_profile"
    }
  ],
  "id": "figure-refs",
  "type": "references"
}
```

### Check constraint

```json
{
  "alternative": "单独核对原稿的占位文字和已经列出的数值。",
  "artifact": "zh",
  "audit_id": "translation-check",
  "id": "constraint",
  "kind": "direct-report",
  "limitations": "原文对单参数似然比近似适用条件的限定随译文保留。",
  "needle": "\\label{eq:one_sigma_likelihood}",
  "sources": [
    {
      "artifact": "english",
      "lineage": "作者提供的英文原稿",
      "locator": "main.tex 第 565 至 630 行，式（14）至（16）及其后说明。"
    }
  ],
  "type": "claim"
}
```

### Check translation-check

```json
{
  "artifact": "science",
  "claim_ids": [
    "constraint"
  ],
  "id": "translation-check",
  "scope": "scientific",
  "targets": [
    "english",
    "bibliography",
    "style",
    "class",
    "fig1",
    "fig2",
    "fig3",
    "fig4",
    "fig5",
    "fig6",
    "fig7",
    "fig8",
    "fig9",
    "zh",
    "outline"
  ],
  "type": "audit"
}
```

### Check compilation

```json
{
  "artifact": "log",
  "binding_artifact": "build",
  "id": "compilation",
  "required_text": "Output written on",
  "targets": [
    "log",
    "pdf",
    "zh",
    "bibliography",
    "style",
    "class",
    "fig1",
    "fig2",
    "fig3",
    "fig4",
    "fig5",
    "fig6",
    "fig7",
    "fig8",
    "fig9"
  ],
  "type": "build-log"
}
```

### Check pdf-check

```json
{
  "artifact": "pdf",
  "id": "pdf-check",
  "pages": 13,
  "type": "pdf"
}
```

### Check visual-check

```json
{
  "artifact": "visual",
  "id": "visual-check",
  "pages": 13,
  "scope": "visual",
  "targets": [
    "zh",
    "pdf",
    "render"
  ],
  "type": "audit"
}
```
