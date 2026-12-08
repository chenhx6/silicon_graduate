<!-- auto-generated from report contract; do not edit -->
# 单点 P–ADO 的窄区间、精确双解与实验响应

Contract: pado-frontier / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| report-section-1 | - | 原观测能给出多准的混合比 | draft |
| report-section-2 | - | 不指定取向宽度的构造与回代 | draft |
| report-section-3 | - | 全局双解和两档原噪声 | draft |
| report-section-4 | - | 覆盖与重复定量精度 | draft |
| report-section-5 | - | 实验响应的证据边界 | draft |
| report-section-6 | - | 逐例验收及复算文件 | draft |
| amendment-section-1 | - | 摘要替换文字 | draft |
| amendment-section-2 | - | 统计方法与可重复的主张 | draft |
| amendment-section-3 | - | 实验结果与讨论替换文字 | draft |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 是否只读入原输入与有定位的证书？ |
| metric_ids |  |
| evidence_ids | problem, matrix, replay, windows, folds, power, attainability, response, figures-source, response-envelope, pr-se-control, exact-alias, common, copula-proof, copula-control, au-gates, same-law, orthogonal-limit, dependence-theory, rectangle-attainability, transport-principle |
| presentation | 中文研究报告和期刊稿修订 |
| acceptance | artifact.problem, artifact.matrix |
| depends_on |  |
| owner | Codex integrator |
| inputs | problem, matrix, replay, windows, folds, power, attainability, response, figures-source, response-envelope, pr-se-control, exact-alias, common, copula-proof, copula-control, au-gates, same-law, orthogonal-limit, dependence-theory, rectangle-attainability, transport-principle |
| outputs |  |

### Node draft

| Field | Value |
| --- | --- |
| reader_question | 报告如何给单点的估计与可信精度？ |
| metric_ids | rho0-count, nuisance-count |
| evidence_ids | problem, matrix, replay, windows, folds, power, attainability, response, figures-source, response-envelope, pr-se-control, exact-alias, common, copula-proof, copula-control, au-gates, same-law, orthogonal-limit, dependence-theory, rectangle-attainability, transport-principle |
| presentation | 中文研究报告和期刊稿修订 |
| acceptance | report-references, amendment-references, verify-rho0-count, verify-nuisance-count, paper-references |
| depends_on | evidence |
| owner | Codex integrator |
| inputs | problem, matrix, replay, windows, folds, power, attainability, response, figures-source, response-envelope, pr-se-control, exact-alias, common, copula-proof, copula-control, au-gates, same-law, orthogonal-limit, dependence-theory, rectangle-attainability, transport-principle |
| outputs | report, amendment, figure, readback, view, paper |

### Node review

| Field | Value |
| --- | --- |
| reader_question | 冻结条件、数值、反例和模型外推是否与证据吻合？ |
| metric_ids |  |
| evidence_ids | amendment, attainability, exact-alias, figures-source, folds, matrix, power, pr-se-control, replay, report, response, response-envelope, windows, common, copula-proof, copula-control, au-gates, same-law, orthogonal-limit, dependence-theory, rectangle-attainability, transport-principle, paper |
| presentation | 中文研究报告和期刊稿修订 |
| acceptance | narrow-window, fold-frequency, repeated-precision, response-gaps, paper-scope, scientific, paper-results |
| depends_on | draft |
| owner | Codex integrator |
| inputs | amendment, attainability, exact-alias, figures-source, folds, matrix, power, pr-se-control, replay, report, response, response-envelope, windows, common, copula-proof, copula-control, au-gates, same-law, orthogonal-limit, dependence-theory, rectangle-attainability, transport-principle, paper |
| outputs | science |

### Node build

| Field | Value |
| --- | --- |
| reader_question | 编译、嵌入字体和逐页照片是否一致？ |
| metric_ids |  |
| evidence_ids | report, amendment, figure, paper, old-response-plot |
| presentation | 中文研究报告和期刊稿修订 |
| acceptance | report-pages, report-compile, report-page-audit, amendment-pages, amendment-compile, amendment-page-audit, paper-pages, paper-compile, paper-page-audit, artifact.paper-source-bundle |
| depends_on | review |
| owner | Codex integrator |
| inputs | report, amendment, figure, paper, old-response-plot |
| outputs | report-pdf, report-log, report-build, report-visual, amendment-pdf, amendment-log, amendment-build, amendment-visual, paper-pdf, paper-log, paper-build, paper-visual, paper-source-bundle |

## Metric definitions

### Metric rho0-count

| Field | Value |
| --- | --- |
| definition | 覆盖约 68.27% 下重复精度上界未到目标的原注入数量 |
| numerator | 达到反例标准的原注入 |
| denominator | 40 个冻结注入 |
| grain | 每个注入 |
| time_window | 2026-12-08 固定回放 |
| missing_rule | 保持缺项，不填 0 |
| unit | 项 |

```json
{
  "artifact": "matrix",
  "pointer": "/repeat_target_excluded_in_injections/rho0"
}
```

### Metric nuisance-count

| Field | Value |
| --- | --- |
| definition | 覆盖约 68.27% 下重复精度上界未到目标的原注入数量 |
| numerator | 达到反例标准的原注入 |
| denominator | 40 个冻结注入 |
| grain | 每个注入 |
| time_window | 2026-12-08 固定回放 |
| missing_rule | 保持缺项，不填 0 |
| unit | 项 |

```json
{
  "artifact": "matrix",
  "pointer": "/repeat_target_excluded_in_injections/nuisance"
}
```

## Acceptance checks

### Check narrow-window

```json
{
  "alternative": "不同响应需重新验证",
  "artifact": "report",
  "audit_id": "scientific",
  "id": "narrow-window",
  "kind": "model-result",
  "limitations": "冻结已知案例和正态边缘，无需给定依赖",
  "needle": "0.343750",
  "sources": [
    {
      "artifact": "replay",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "cases/G22_376 与 cases/B26_671p8"
    },
    {
      "artifact": "windows",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "shared_budget"
    }
  ],
  "type": "claim"
}
```

### Check fold-frequency

```json
{
  "alternative": "共点事件频率和估计错误率不同",
  "artifact": "report",
  "audit_id": "scientific",
  "id": "fold-frequency",
  "kind": "model-result",
  "limitations": "原 125 度角组及两档 Gaussian 标准差",
  "needle": "40.032",
  "sources": [
    {
      "artifact": "folds",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "cases/O09/P10, O10, O01, O02"
    },
    {
      "artifact": "exact-alias",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "cases/O01,O02,O09,O10"
    },
    {
      "artifact": "same-law",
      "lineage": "独立角色复算的连续模型或计数对照",
      "locator": "精确根与参数相关噪声的可辨条件"
    }
  ],
  "type": "claim"
}
```

### Check repeated-precision

```json
{
  "alternative": "原点偶尔达到窗宽仍可能",
  "artifact": "report",
  "audit_id": "scientific",
  "id": "repeated-precision",
  "kind": "model-result",
  "limitations": "覆盖与附加重复功效分别定义",
  "needle": "36 项",
  "sources": [
    {
      "artifact": "matrix",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "repeat_target_excluded_in_injections"
    },
    {
      "artifact": "power",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "combined_excluded_out_of_40"
    },
    {
      "artifact": "attainability",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "cases/N06_P10, N06_P20"
    },
    {
      "artifact": "common",
      "lineage": "独立角色复算的连续模型或计数对照",
      "locator": "N06 P10/P20 和全部 54 个冻结回放"
    },
    {
      "artifact": "copula-proof",
      "lineage": "独立角色复算的连续模型或计数对照",
      "locator": "四项公共子概率上界"
    },
    {
      "artifact": "copula-control",
      "lineage": "独立角色复算的连续模型或计数对照",
      "locator": "保持正态边缘的两个窗外态"
    },
    {
      "artifact": "orthogonal-limit",
      "lineage": "原观测误差及已归档 Borel 输运对偶的有限样本推导",
      "locator": "全宽度和分位起点单元"
    },
    {
      "artifact": "dependence-theory",
      "lineage": "原观测误差及已归档 Borel 输运对偶的有限样本推导",
      "locator": "三步等价定理"
    },
    {
      "artifact": "rectangle-attainability",
      "lineage": "原观测误差及已归档 Borel 输运对偶的有限样本推导",
      "locator": "两个预选窗口的成功域"
    },
    {
      "artifact": "transport-principle",
      "lineage": "原观测误差及已归档 Borel 输运对偶的有限样本推导",
      "locator": "Theorem 1, PDF 1–2"
    }
  ],
  "type": "claim"
}
```

### Check response-gaps

```json
{
  "alternative": "完整同门响应尚缺",
  "artifact": "report",
  "audit_id": "scientific",
  "id": "response-gaps",
  "kind": "model-result",
  "limitations": "名义响应与声明的 P/R 偏移容器",
  "needle": "0.23910",
  "sources": [
    {
      "artifact": "response",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "Pr_all_positive_weights_closed"
    },
    {
      "artifact": "response-envelope",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "G22_376 checked_events"
    },
    {
      "artifact": "figures-source",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "Au 和 Pr 刊版标记"
    },
    {
      "artifact": "pr-se-control",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "812.8 共享门模型"
    },
    {
      "artifact": "au-gates",
      "lineage": "独立角色复算的连续模型或计数对照",
      "locator": "刊补图 1(g,h,j,k) 中的 376 keV 双比"
    }
  ],
  "type": "claim"
}
```

### Check paper-scope

```json
{
  "alternative": "无全套普适通过主张",
  "artifact": "amendment",
  "audit_id": "scientific",
  "id": "paper-scope",
  "kind": "model-result",
  "limitations": "条件方法文章的独立修订件",
  "needle": "至少 38 个",
  "sources": [
    {
      "artifact": "matrix",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "repeat_target_excluded_in_injections"
    },
    {
      "artifact": "folds",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "cases/O09,O10"
    },
    {
      "artifact": "replay",
      "lineage": "冻结 P–ADO 模型和原件定位",
      "locator": "名义重放集合"
    }
  ],
  "type": "claim"
}
```

### Check scientific

```json
{
  "artifact": "science",
  "claim_ids": [
    "narrow-window",
    "fold-frequency",
    "repeated-precision",
    "response-gaps",
    "paper-scope",
    "paper-results"
  ],
  "id": "scientific",
  "scope": "scientific",
  "targets": [
    "amendment",
    "attainability",
    "exact-alias",
    "figures-source",
    "folds",
    "matrix",
    "power",
    "pr-se-control",
    "replay",
    "report",
    "response",
    "response-envelope",
    "windows",
    "common",
    "copula-proof",
    "copula-control",
    "au-gates",
    "same-law",
    "orthogonal-limit",
    "dependence-theory",
    "rectangle-attainability",
    "transport-principle",
    "paper"
  ],
  "type": "audit"
}
```

### Check report-references

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "figure",
      "label": "frontier-summary.pdf"
    }
  ],
  "id": "report-references",
  "type": "references"
}
```

### Check report-pages

```json
{
  "artifact": "report-pdf",
  "id": "report-pages",
  "pages": 4,
  "type": "pdf"
}
```

### Check report-compile

```json
{
  "artifact": "report-log",
  "binding_artifact": "report-build",
  "id": "report-compile",
  "required_text": "Output written on",
  "targets": [
    "report",
    "figure",
    "report-log",
    "report-pdf"
  ],
  "type": "build-log"
}
```

### Check report-page-audit

```json
{
  "artifact": "report-visual",
  "id": "report-page-audit",
  "pages": 4,
  "scope": "visual",
  "targets": [
    "report",
    "figure",
    "report-pdf"
  ],
  "type": "audit"
}
```

### Check amendment-references

```json
{
  "artifact": "amendment",
  "figures": [
    {
      "artifact": "figure",
      "label": "frontier-summary.pdf"
    }
  ],
  "id": "amendment-references",
  "type": "references"
}
```

### Check amendment-pages

```json
{
  "artifact": "amendment-pdf",
  "id": "amendment-pages",
  "pages": 2,
  "type": "pdf"
}
```

### Check amendment-compile

```json
{
  "artifact": "amendment-log",
  "binding_artifact": "amendment-build",
  "id": "amendment-compile",
  "required_text": "Output written on",
  "targets": [
    "amendment",
    "figure",
    "amendment-log",
    "amendment-pdf"
  ],
  "type": "build-log"
}
```

### Check amendment-page-audit

```json
{
  "artifact": "amendment-visual",
  "id": "amendment-page-audit",
  "pages": 2,
  "scope": "visual",
  "targets": [
    "amendment",
    "figure",
    "amendment-pdf"
  ],
  "type": "audit"
}
```

### Check verify-rho0-count

```json
{
  "artifact": "readback",
  "id": "verify-rho0-count",
  "metric_id": "rho0-count",
  "selector": {
    "prefix": "零相关 ",
    "suffix": " 项"
  },
  "type": "metric"
}
```

### Check verify-nuisance-count

```json
{
  "artifact": "readback",
  "id": "verify-nuisance-count",
  "metric_id": "nuisance-count",
  "selector": {
    "prefix": "未知高斯相关 ",
    "suffix": " 项"
  },
  "type": "metric"
}
```

### Check paper-results

```json
{
  "alternative": "联合高斯分支可能达到目标，完整原验收仍受同点反例限制",
  "artifact": "paper",
  "audit_id": "scientific",
  "id": "paper-results",
  "kind": "model-result",
  "limitations": "覆盖始终针对名义响应，64% 限正态边缘任意依赖的确定性报告",
  "needle": "确定性上界降至 64.0",
  "sources": [
    {
      "artifact": "matrix",
      "lineage": "冻结 P–ADO 输入与连续证书",
      "locator": "40+14 映射"
    },
    {
      "artifact": "orthogonal-limit",
      "lineage": "冻结 P–ADO 输入与连续证书",
      "locator": "N06_P20 upper_on_rectangle_minimum_power"
    },
    {
      "artifact": "dependence-theory",
      "lineage": "冻结 P–ADO 输入与连续证书",
      "locator": "确定性 Borel 成功域化约"
    }
  ],
  "type": "claim"
}
```

### Check paper-references

```json
{
  "artifact": "paper",
  "figures": [
    {
      "artifact": "figure",
      "label": "fig:precision"
    },
    {
      "artifact": "old-response-plot",
      "label": "fig:response"
    }
  ],
  "id": "paper-references",
  "type": "references"
}
```

### Check paper-pages

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pages",
  "pages": 5,
  "type": "pdf"
}
```

### Check paper-compile

```json
{
  "artifact": "paper-log",
  "binding_artifact": "paper-build",
  "id": "paper-compile",
  "required_text": "Output written on",
  "targets": [
    "paper",
    "paper-log",
    "paper-pdf",
    "figure",
    "old-response-plot"
  ],
  "type": "build-log"
}
```

### Check paper-page-audit

```json
{
  "artifact": "paper-visual",
  "id": "paper-page-audit",
  "pages": 5,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "figure",
    "old-response-plot"
  ],
  "type": "audit"
}
```
