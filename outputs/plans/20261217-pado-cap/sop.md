<!-- auto-generated from report contract; do not edit -->
# 取向和误差相关性未知时的 P–ADO 单点反演

Contract: pado-cap-20261217 / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| evidence | - | 研究证据 | evidence |
| delivery | - | 图文交付 | delivery |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 一个点携带多少有符号幅比信息？ |
| metric_ids |  |
| evidence_ids | cases, statistics, first, second, validation, summary, real, code, fit, margin, math, shape, analytic, se, pr, calibration, proof, archive, seed, proof2, guard, design, audit, spin, nominal, sensitivity, ledger, question, input, old, base, original, prior, kr |
| presentation | 完整分支、端点带与任意依赖矩形 |
| acceptance | report-se, report-double, report-trial, report-proof, report-table, report-null, report-test, report-readout, paper-se, paper-double, paper-trial, paper-proof, paper-table, paper-null, paper-test, paper-readout, science-audit |
| depends_on |  |
| owner | Codex |
| inputs | cases, statistics, first, second, validation, summary, real, code, fit, margin, math, shape, analytic, se, pr, calibration, proof, archive, seed, proof2, guard, design, audit, spin, nominal, sensitivity, ledger, question, input, old, base, original, prior, kr |
| outputs | report-report, report-line, report-interference, report-correlation, report-lines, report-geometry, report-matrix, paper-paper, paper-line, paper-interference, paper-correlation, paper-lines, paper-npr, science |

### Node delivery

| Field | Value |
| --- | --- |
| reader_question | 报告与论文能否分别复核？ |
| metric_ids |  |
| evidence_ids | acceptance |
| presentation | 报告和期刊作者稿 |
| acceptance | report-visual-check, report-build-check, report-pdf-check, paper-visual-check, paper-build-check, paper-pdf-check |
| depends_on | evidence |
| owner | Codex |
| inputs | acceptance, report-report, report-line, report-interference, report-correlation, report-lines, report-geometry, report-matrix, paper-paper, paper-line, paper-interference, paper-correlation, paper-lines, paper-npr |
| outputs | sop, report-pdf, report-package, report-log, report-visual, report-build, paper-pdf, paper-package, paper-log, paper-visual, paper-build |

## Metric definitions

## Acceptance checks

### Check science-audit

```json
{
  "artifact": "science",
  "claim_ids": [
    "report-se",
    "report-double",
    "report-trial",
    "report-proof",
    "report-table",
    "report-null",
    "report-test",
    "report-readout",
    "paper-se",
    "paper-double",
    "paper-trial",
    "paper-proof",
    "paper-table",
    "paper-null",
    "paper-test",
    "paper-readout"
  ],
  "id": "science-audit",
  "scope": "scientific",
  "targets": [
    "cases",
    "statistics",
    "first",
    "second",
    "validation",
    "summary",
    "real",
    "code",
    "fit",
    "margin",
    "math",
    "shape",
    "analytic",
    "se",
    "pr",
    "calibration",
    "proof",
    "archive",
    "seed",
    "proof2",
    "guard",
    "design",
    "audit",
    "spin",
    "nominal",
    "sensitivity",
    "ledger",
    "question",
    "input",
    "old",
    "base",
    "original",
    "prior",
    "kr",
    "report-report",
    "report-line",
    "report-interference",
    "report-correlation",
    "report-lines",
    "report-geometry",
    "report-matrix",
    "paper-paper",
    "paper-line",
    "paper-interference",
    "paper-correlation",
    "paper-lines",
    "paper-npr"
  ],
  "type": "audit"
}
```

### Check report-se

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-se",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "1.58645",
  "sources": [
    {
      "artifact": "cases",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "B26_783p5 和 5-125-10_10.0"
    },
    {
      "artifact": "se",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "rows[1] 和 fresh_disk"
    }
  ],
  "type": "claim"
}
```

### Check report-double

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-double",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "1.65698",
  "sources": [
    {
      "artifact": "cases",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "B26_783p5 和 5-125-10_10.0"
    },
    {
      "artifact": "base",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "roots"
    }
  ],
  "type": "claim"
}
```

### Check report-trial

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-trial",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "134",
  "sources": [
    {
      "artifact": "base",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "roots"
    },
    {
      "artifact": "spin",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "第 4 列"
    }
  ],
  "type": "claim"
}
```

### Check report-proof

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-proof",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "0.125004",
  "sources": [
    {
      "artifact": "math",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "K 与 B"
    },
    {
      "artifact": "analytic",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "Width minimum"
    }
  ],
  "type": "claim"
}
```

### Check report-table

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-table",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "201",
  "sources": [
    {
      "artifact": "summary",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "all.guarded"
    },
    {
      "artifact": "guard",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "bands"
    }
  ],
  "type": "claim"
}
```

### Check report-null

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-null",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "1.409627",
  "sources": [
    {
      "artifact": "pr",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "Pr 813.2"
    },
    {
      "artifact": "margin",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "optimize"
    }
  ],
  "type": "claim"
}
```

### Check report-test

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-test",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "34",
  "sources": [
    {
      "artifact": "second",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "T052-region"
    },
    {
      "artifact": "validation",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "tail.guarded.totals"
    }
  ],
  "type": "claim"
}
```

### Check report-readout

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "report-report",
  "audit_id": "science-audit",
  "id": "report-readout",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "0.21738",
  "sources": [
    {
      "artifact": "calibration",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "printed_Q_at_target"
    },
    {
      "artifact": "kr",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "表 I 和式 4"
    }
  ],
  "type": "claim"
}
```

### Check paper-se

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-se",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "1.58645",
  "sources": [
    {
      "artifact": "cases",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "B26_783p5 和 5-125-10_10.0"
    },
    {
      "artifact": "se",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "rows[1] 和 fresh_disk"
    }
  ],
  "type": "claim"
}
```

### Check paper-double

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-double",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "1.65698",
  "sources": [
    {
      "artifact": "cases",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "B26_783p5 和 5-125-10_10.0"
    },
    {
      "artifact": "base",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "roots"
    }
  ],
  "type": "claim"
}
```

### Check paper-trial

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-trial",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "134",
  "sources": [
    {
      "artifact": "base",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "roots"
    },
    {
      "artifact": "spin",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "第 4 列"
    }
  ],
  "type": "claim"
}
```

### Check paper-proof

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-proof",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "0.125004",
  "sources": [
    {
      "artifact": "math",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "K 与 B"
    },
    {
      "artifact": "analytic",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "Width minimum"
    }
  ],
  "type": "claim"
}
```

### Check paper-table

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-table",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "201",
  "sources": [
    {
      "artifact": "summary",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "all.guarded"
    },
    {
      "artifact": "guard",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "bands"
    }
  ],
  "type": "claim"
}
```

### Check paper-null

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-null",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "1.409627",
  "sources": [
    {
      "artifact": "pr",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "Pr 813.2"
    },
    {
      "artifact": "margin",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "optimize"
    }
  ],
  "type": "claim"
}
```

### Check paper-test

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-test",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "34",
  "sources": [
    {
      "artifact": "second",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "T052-region"
    },
    {
      "artifact": "validation",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "tail.guarded.totals"
    }
  ],
  "type": "claim"
}
```

### Check paper-readout

```json
{
  "alternative": "保留等优根和未知相关检验",
  "artifact": "paper-paper",
  "audit_id": "science-audit",
  "id": "paper-readout",
  "kind": "model-result",
  "limitations": "每态名义覆盖与单次中心，不作实测重新定值",
  "needle": "0.21738",
  "sources": [
    {
      "artifact": "calibration",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "printed_Q_at_target"
    },
    {
      "artifact": "kr",
      "lineage": "固定原误差、单光子共同布居",
      "locator": "表 I 和式 4"
    }
  ],
  "type": "claim"
}
```

### Check report-visual-check

```json
{
  "artifact": "report-visual",
  "id": "report-visual-check",
  "pages": 10,
  "scope": "visual",
  "targets": [
    "report-report",
    "report-line",
    "report-interference",
    "report-correlation",
    "report-lines",
    "report-geometry",
    "report-matrix",
    "report-pdf",
    "report-package"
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
    "report-report",
    "report-line",
    "report-interference",
    "report-correlation",
    "report-lines",
    "report-geometry",
    "report-matrix",
    "report-pdf",
    "report-package",
    "report-log"
  ],
  "type": "build-log"
}
```

### Check report-pdf-check

```json
{
  "artifact": "report-pdf",
  "id": "report-pdf-check",
  "pages": 10,
  "type": "pdf"
}
```

### Check paper-visual-check

```json
{
  "artifact": "paper-visual",
  "id": "paper-visual-check",
  "pages": 7,
  "scope": "visual",
  "targets": [
    "paper-paper",
    "paper-line",
    "paper-interference",
    "paper-correlation",
    "paper-lines",
    "paper-npr",
    "paper-pdf",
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
    "paper-paper",
    "paper-line",
    "paper-interference",
    "paper-correlation",
    "paper-lines",
    "paper-npr",
    "paper-pdf",
    "paper-package",
    "paper-log"
  ],
  "type": "build-log"
}
```

### Check paper-pdf-check

```json
{
  "artifact": "paper-pdf",
  "id": "paper-pdf-check",
  "pages": 7,
  "type": "pdf"
}
```
