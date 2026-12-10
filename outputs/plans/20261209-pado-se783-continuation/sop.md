<!-- auto-generated from report contract; do not edit -->
# P–ADO 单点的名义精度界、标定盒与连续真门检验

Contract: pado-se783-continuation / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| section-0 | - | 固定输入及验收范围 | matrix |
| section-1 | - | 名义与标定响应 | science |
| section-2 | - | 真门、实验边界和交付 | science |

## Execution contracts

### Node matrix

| Field | Value |
| --- | --- |
| reader_question | 哪些输入进入原验收？ |
| metric_ids | frozen |
| evidence_ids | definition, matrix |
| presentation | 冻结输入、可重放证明和中文 LaTeX |
| acceptance | frozen-count |
| depends_on |  |
| owner | Codex integrator |
| inputs | definition, matrix |
| outputs |  |

### Node science

| Field | Value |
| --- | --- |
| reader_question | 固定输入能给出多高的混合比精度？ |
| metric_ids |  |
| evidence_ids | definition, matrix, se-supplement, borel, nominal, exclusion, wide-box, box-limit, gate-tv, gate-discrete-azimuth, gate-free-azimuth |
| presentation | 冻结输入、可重放证明和中文 LaTeX |
| acceptance | nominal-width, nominal-coverage, nominal-repeat, nominal-exclusion, wide-coverage, wide-repeat, wide-limit, gate-root, gate-range, gate-azimuth, coverage-condition, science-check |
| depends_on | matrix |
| owner | Codex integrator |
| inputs | definition, matrix, se-supplement, borel, nominal, exclusion, wide-box, box-limit, gate-tv, gate-discrete-azimuth, gate-free-azimuth |
| outputs | report, paper, science-audit, view |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 报告、论文和图能否复核？ |
| metric_ids |  |
| evidence_ids | report, paper, manifest, source-zip, supported-gate, supported-gate-a, supported-gate-b, correlation-map, fit-centered-precision, inverse-image-and-precision, prior-controls, profile-precision, pure-tail-bounds, uniform-precision |
| presentation | 冻结输入、可重放证明和中文 LaTeX |
| acceptance | report-refs, report-pages, report-compiled, report-visual, paper-refs, paper-pages, paper-compiled, paper-visual |
| depends_on | science |
| owner | Codex integrator |
| inputs | report, paper, manifest, source-zip, supported-gate, supported-gate-a, supported-gate-b, correlation-map, fit-centered-precision, inverse-image-and-precision, prior-controls, profile-precision, pure-tail-bounds, uniform-precision |
| outputs | report-pdf, report-log, report-build, report-audit, paper-pdf, paper-log, paper-build, paper-audit |

## Metric definitions

### Metric frozen

| Field | Value |
| --- | --- |
| definition | 冻结的原注入数 |
| numerator | 原全表原注入行数 |
| denominator | 原两几何、两误差、十个真值的全表 |
| grain | 几何、误差档和真值 |
| time_window | 2026-12-09 的原冻结基线 |
| missing_rule | 保留所有冻结行 |
| unit | 项 |

```json
{
  "artifact": "matrix",
  "pointer": "/injection_cases"
}
```

## Acceptance checks

### Check nominal-width

```json
{
  "alternative": "实际逐线响应与联合误差须由原分选核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "nominal-width",
  "kind": "model-result",
  "limitations": "固定名义响应和原正态边缘。",
  "needle": "13.293",
  "sources": [
    {
      "artifact": "nominal",
      "lineage": "独立物理原件或冻结证书及回代",
      "locator": "relative_halfwidth"
    }
  ],
  "type": "claim"
}
```

### Check nominal-coverage

```json
{
  "alternative": "实际逐线响应与联合误差须由原分选核证。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "nominal-coverage",
  "kind": "model-result",
  "limitations": "两正态边缘可任意依赖。",
  "needle": "68.27000060",
  "sources": [
    {
      "artifact": "nominal",
      "lineage": "独立物理原件或冻结证书及回代",
      "locator": "coverage_lower"
    }
  ],
  "type": "claim"
}
```

### Check nominal-repeat

```json
{
  "alternative": "实际逐线响应与联合误差须由原分选核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "nominal-repeat",
  "kind": "model-result",
  "limitations": "锚点生成与严格逐次宽度。",
  "needle": "68.29150983",
  "sources": [
    {
      "artifact": "nominal",
      "lineage": "独立物理原件或冻结证书及回代",
      "locator": "strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check nominal-exclusion

```json
{
  "alternative": "实际逐线响应与联合误差须由原分选核证。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "nominal-exclusion",
  "kind": "model-result",
  "limitations": "保根和统一覆盖的任意合规规则。",
  "needle": "68.26332417",
  "sources": [
    {
      "artifact": "exclusion",
      "lineage": "独立物理原件或冻结证书及回代",
      "locator": "strict_repeat_upper_outward"
    }
  ],
  "type": "claim"
}
```

### Check wide-coverage

```json
{
  "alternative": "实际逐线响应与联合误差须由原分选核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "wide-coverage",
  "kind": "model-result",
  "limitations": "原 20% 合同的 .25 条件盒。",
  "needle": "68.28",
  "sources": [
    {
      "artifact": "wide-box",
      "lineage": "独立物理原件或冻结证书及回代",
      "locator": "one_dimensional_coverage_lower"
    }
  ],
  "type": "claim"
}
```

### Check wide-repeat

```json
{
  "alternative": "实际逐线响应与联合误差须由原分选核证。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "wide-repeat",
  "kind": "model-result",
  "limitations": "宽盒的严格逐次精度。",
  "needle": "68.56804",
  "sources": [
    {
      "artifact": "wide-box",
      "lineage": "独立物理原件或冻结证书及回代",
      "locator": "uniform_strict_repeat_lower"
    }
  ],
  "type": "claim"
}
```

### Check wide-limit

```json
{
  "alternative": "实际逐线响应与联合误差须由原分选核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "wide-limit",
  "kind": "model-result",
  "limitations": "共同高斯 rho=-.999 两对手见证。",
  "needle": "68.22518",
  "sources": [
    {
      "artifact": "box-limit",
      "lineage": "独立物理原件或冻结证书及回代",
      "locator": "procedure_free_exclusions/.399"
    }
  ],
  "type": "claim"
}
```

### Check gate-root

```json
{
  "alternative": "实际逐线响应与联合误差须由原分选核证。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "gate-root",
  "kind": "model-result",
  "limitations": "原极角、假设方位点阵的三套精确竞争幅值。",
  "needle": "47.3",
  "sources": [
    {
      "artifact": "gate-tv",
      "lineage": "独立物理原件或冻结证书及回代",
      "locator": "tv_bounds"
    }
  ],
  "type": "claim"
}
```

### Check gate-range

```json
{
  "alternative": "实际逐线响应与联合误差须由原分选核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "gate-range",
  "kind": "model-result",
  "limitations": "原边缘误差，给定假设方位点阵和真门。",
  "needle": "-6.452,-1.330",
  "sources": [
    {
      "artifact": "gate-discrete-azimuth",
      "lineage": "独立物理原件或冻结证书及回代",
      "locator": "results"
    }
  ],
  "type": "claim"
}
```

### Check gate-azimuth

```json
{
  "alternative": "实际逐线响应与联合误差须由原分选核证。",
  "artifact": "paper",
  "audit_id": "science-check",
  "id": "gate-azimuth",
  "kind": "model-result",
  "limitations": "原极角、允许连续方位及干净真门假设。",
  "needle": "-20,-1.230",
  "sources": [
    {
      "artifact": "gate-free-azimuth",
      "lineage": "独立物理原件或冻结证书及回代",
      "locator": "results"
    }
  ],
  "type": "claim"
}
```

### Check coverage-condition

```json
{
  "alternative": "实际逐线响应与联合误差须由原分选核证。",
  "artifact": "report",
  "audit_id": "science-check",
  "id": "coverage-condition",
  "kind": "model-result",
  "limitations": "两正态边缘包包含，原控制约束给定。",
  "needle": "68.29206",
  "sources": [
    {
      "artifact": "gate-free-azimuth",
      "lineage": "独立物理原件或冻结证书及回代",
      "locator": "results/4/band"
    }
  ],
  "type": "claim"
}
```

### Check science-check

```json
{
  "artifact": "science-audit",
  "claim_ids": [
    "nominal-width",
    "nominal-coverage",
    "nominal-repeat",
    "nominal-exclusion",
    "wide-coverage",
    "wide-repeat",
    "wide-limit",
    "gate-root",
    "gate-range",
    "gate-azimuth",
    "coverage-condition"
  ],
  "id": "science-check",
  "scope": "scientific",
  "targets": [
    "definition",
    "matrix",
    "se-supplement",
    "borel",
    "report",
    "paper",
    "nominal",
    "exclusion",
    "wide-box",
    "box-limit",
    "gate-tv",
    "gate-discrete-azimuth",
    "gate-free-azimuth"
  ],
  "type": "audit"
}
```

### Check report-refs

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "supported-gate",
      "label": "gate-precision.pdf"
    }
  ],
  "id": "report-refs",
  "type": "references"
}
```

### Check report-pages

```json
{
  "artifact": "report-pdf",
  "id": "report-pages",
  "pages": 3,
  "type": "pdf"
}
```

### Check report-compiled

```json
{
  "artifact": "report-log",
  "binding_artifact": "report-build",
  "id": "report-compiled",
  "required_text": "Output written on",
  "targets": [
    "report",
    "report-pdf",
    "supported-gate",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check report-visual

```json
{
  "artifact": "report-audit",
  "id": "report-visual",
  "pages": 3,
  "scope": "visual",
  "targets": [
    "report",
    "report-pdf",
    "supported-gate"
  ],
  "type": "audit"
}
```

### Check paper-refs

```json
{
  "artifact": "paper",
  "figures": [
    {
      "artifact": "supported-gate-a",
      "label": "gate-precision-a.pdf"
    },
    {
      "artifact": "supported-gate-b",
      "label": "gate-precision-b.pdf"
    },
    {
      "artifact": "correlation-map",
      "label": "correlation-map.pdf"
    },
    {
      "artifact": "fit-centered-precision",
      "label": "fit-centered-precision.pdf"
    },
    {
      "artifact": "inverse-image-and-precision",
      "label": "inverse-image-and-precision.pdf"
    },
    {
      "artifact": "prior-controls",
      "label": "prior-controls.pdf"
    },
    {
      "artifact": "profile-precision",
      "label": "profile-precision.pdf"
    },
    {
      "artifact": "pure-tail-bounds",
      "label": "pure-tail-bounds.pdf"
    },
    {
      "artifact": "uniform-precision",
      "label": "uniform-precision.pdf"
    }
  ],
  "id": "paper-refs",
  "type": "references"
}
```

### Check paper-pages

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pages",
  "pages": 14,
  "type": "pdf"
}
```

### Check paper-compiled

```json
{
  "artifact": "paper-log",
  "binding_artifact": "paper-build",
  "id": "paper-compiled",
  "required_text": "Output written on",
  "targets": [
    "paper",
    "paper-pdf",
    "supported-gate-a",
    "supported-gate-b",
    "correlation-map",
    "fit-centered-precision",
    "inverse-image-and-precision",
    "prior-controls",
    "profile-precision",
    "pure-tail-bounds",
    "uniform-precision",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-visual

```json
{
  "artifact": "paper-audit",
  "id": "paper-visual",
  "pages": 14,
  "scope": "visual",
  "targets": [
    "paper",
    "paper-pdf",
    "supported-gate-a",
    "supported-gate-b",
    "correlation-map",
    "fit-centered-precision",
    "inverse-image-and-precision",
    "prior-controls",
    "profile-precision",
    "pure-tail-bounds",
    "uniform-precision"
  ],
  "type": "audit"
}
```

### Check frozen-count

```json
{
  "artifact": "summary",
  "id": "frozen-count",
  "metric_id": "frozen",
  "selector": {
    "prefix": "冻结原注入共 ",
    "suffix": " 项"
  },
  "type": "metric"
}
```
