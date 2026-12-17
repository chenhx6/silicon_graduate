<!-- auto-generated from report contract; do not edit -->
# Report QA capability acceptance SOP

Contract: report-qa-capabilities / 2

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| validation | - | Validation | write, review |
| coverage | - | Coverage | write, review |
| limits | - | Limits | write, review |

## Execution contracts

### Node inputs

| Field | Value |
| --- | --- |
| reader_question | What was actually executed? |
| metric_ids |  |
| evidence_ids | data, log |
| presentation | run identity |
| acceptance | artifact.data, artifact.log |
| depends_on |  |
| owner | evidence-preparer |
| inputs | data, log, validator, pdf-validator, syntax-validator, report-tests, document-tests, document-hook, hook-tests |
| outputs |  |

### Node write

| Field | Value |
| --- | --- |
| reader_question | What is covered and limited? |
| metric_ids | pass-rate |
| evidence_ids | data, log |
| presentation | report and figure |
| acceptance | headings, count, rate-summary, rate-table, references |
| depends_on | inputs |
| owner | writer |
| inputs | data, log, validator, pdf-validator, syntax-validator, report-tests, document-tests, document-hook, hook-tests |
| outputs | report, flow, view |

### Node review

| Field | Value |
| --- | --- |
| reader_question | Does the wording match the recorded run? |
| metric_ids |  |
| evidence_ids | data, log |
| presentation | bound source audit |
| acceptance | regression-claim, evidence-audit |
| depends_on | write |
| owner | agent-reviewer |
| inputs | report, data, log, validator, pdf-validator, syntax-validator, report-tests, document-tests, document-hook, hook-tests |
| outputs | audit |

### Node release

| Field | Value |
| --- | --- |
| reader_question | Are required checks complete for these bytes? |
| metric_ids |  |
| evidence_ids |  |
| presentation | QA receipt |
| acceptance | headings, count, rate-summary, rate-table, references, regression-claim, evidence-audit |
| depends_on | review |
| owner | delivery-agent |
| inputs | report, view, flow, audit, data, log, validator, pdf-validator, syntax-validator, report-tests, document-tests, document-hook, hook-tests |
| outputs |  |

## Metric definitions

### Metric pass-rate

| Field | Value |
| --- | --- |
| definition | passed regressions divided by executed regressions in this fixed run |
| numerator | passed |
| denominator | executed |
| grain | one test case |
| time_window | recorded run only |
| missing_rule | explicit unknown label |
| unit | % |

```json
{
  "artifact": "data",
  "denominator_pointer": "/executed",
  "numerator_pointer": "/passed",
  "operation": "ratio",
  "scale": 100
}
```

## Acceptance checks

### Check headings

```json
{
  "artifact": "report",
  "headings": [
    "Validation",
    "Coverage",
    "Limits"
  ],
  "id": "headings",
  "type": "headings"
}
```

### Check count

```json
{
  "artifact": "report",
  "declared": {
    "prefix": "覆盖清单共",
    "suffix": "项"
  },
  "heading": "Coverage",
  "id": "count",
  "type": "count"
}
```

### Check rate-summary

```json
{
  "artifact": "report",
  "id": "rate-summary",
  "metric_id": "pass-rate",
  "selector": {
    "prefix": "项，通过率",
    "suffix": "%。"
  },
  "type": "metric"
}
```

### Check rate-table

```json
{
  "artifact": "report",
  "id": "rate-table",
  "metric_id": "pass-rate",
  "selector": {
    "prefix": "| 通过率 | ",
    "suffix": "% |"
  },
  "type": "metric"
}
```

### Check references

```json
{
  "artifact": "report",
  "figures": [
    {
      "artifact": "flow",
      "label": "Figure 1"
    }
  ],
  "id": "references",
  "type": "references"
}
```

### Check regression-claim

```json
{
  "alternative": "untested defects may remain",
  "artifact": "report",
  "audit_id": "evidence-audit",
  "id": "regression-claim",
  "kind": "task-inference",
  "limitations": "only executed engineering tests",
  "needle": "这是本轮软件回归的实测结果。",
  "sources": [
    {
      "artifact": "data",
      "lineage": "local-unittest-run",
      "locator": "passed/executed/skipped fields"
    },
    {
      "artifact": "log",
      "lineage": "local-unittest-run",
      "locator": "unittest summary (Ran 111 tests, OK)"
    }
  ],
  "type": "claim"
}
```

### Check evidence-audit

```json
{
  "artifact": "audit",
  "claim_ids": [
    "regression-claim"
  ],
  "id": "evidence-audit",
  "scope": "scientific",
  "targets": [
    "report",
    "data",
    "log",
    "validator",
    "pdf-validator",
    "syntax-validator",
    "report-tests",
    "document-tests",
    "document-hook",
    "hook-tests"
  ],
  "type": "audit"
}
```
