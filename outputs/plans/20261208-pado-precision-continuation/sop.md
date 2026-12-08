<!-- auto-generated from report contract; do not edit -->
# 原误差下的单点 P–ADO 混合比验收续研

Contract: pado-precision-continuation / 1.0.0

## Report structure

| ID | Parent | Title | Nodes |
| --- | --- | --- | --- |
| section-1 | - | 验收结果 | draft |
| section-2 | - | 连续域校准与效率检验 | draft |
| section-3 | - | 跨出目标窗的严格反例 | draft |
| section-4 | - | 有限误差下的目标窗功效上界 | draft |
| section-5 | - | 名义响应与原实验的可检验差别 | draft |
| section-6 | - | 当前可复算的验收状态 | draft |

## Execution contracts

### Node evidence

| Field | Value |
| --- | --- |
| reader_question | 输入了哪些物理响应和验收证据？ |
| metric_ids |  |
| evidence_ids | limits, neighborhood, window, matrix, px, audit-px, transfer, signed, se, oblique, marginal, certificate, problem, manifest, romano |
| presentation | 中文报告及可核底层证据 |
| acceptance | artifact.problem, artifact.matrix |
| depends_on |  |
| owner | Codex curator |
| inputs | limits, neighborhood, window, matrix, px, audit-px, transfer, signed, se, oblique, marginal, certificate, problem, manifest, romano |
| outputs |  |

### Node draft

| Field | Value |
| --- | --- |
| reader_question | 哪些定量命题可由固定误差下的证据复算？ |
| metric_ids |  |
| evidence_ids | limits, neighborhood, window, matrix, px, audit-px, transfer, signed, se, oblique, marginal, certificate, problem, manifest, romano |
| presentation | 中文报告及可核底层证据 |
| acceptance | references |
| depends_on | evidence |
| owner | Codex curator |
| inputs | limits, neighborhood, window, matrix, px, audit-px, transfer, signed, se, oblique, marginal, certificate, problem, manifest, romano |
| outputs | tex, fig, readback, view |

### Node review

| Field | Value |
| --- | --- |
| reader_question | 正文与直接证据是否一致？ |
| metric_ids |  |
| evidence_ids | audit-px, limits, matrix, neighborhood, px, romano, se, signed, tex, transfer, window |
| presentation | 中文报告及可核底层证据 |
| acceptance | scientific, exact-alias, repeat-upper, conditional-gain, experimental-response |
| depends_on | draft |
| owner | Codex curator |
| inputs | audit-px, limits, matrix, neighborhood, px, romano, se, signed, tex, transfer, window |
| outputs | science |

### Node compile-report

| Field | Value |
| --- | --- |
| reader_question | 源、PDF、图、编译日志与逐页视觉能否核对？ |
| metric_ids |  |
| evidence_ids | tex, fig |
| presentation | 中文报告及可核底层证据 |
| acceptance | pages, compile, visual-audit |
| depends_on | review |
| owner | Codex curator |
| inputs | tex, fig |
| outputs | pdf, log, build, visual |

## Metric definitions

## Acceptance checks

### Check exact-alias

```json
{
  "alternative": "另一个 +1 同点的精度窗相交",
  "artifact": "tex",
  "audit_id": "scientific",
  "id": "exact-alias",
  "kind": "model-result",
  "limitations": "原 5→4、125°/90°，固定离散高斯取向响应",
  "needle": "四组的两个真值成功窗严格不交",
  "sources": [
    {
      "artifact": "limits",
      "lineage": "Frozen computation or explicitly located primary methods source",
      "locator": "stored_alternate_injection_root_ids; cases/O01,O02,O09,O10 proof and gaps"
    },
    {
      "artifact": "neighborhood",
      "lineage": "Frozen computation or explicitly located primary methods source",
      "locator": "paired interval contraction in each observation neighborhood"
    }
  ],
  "type": "claim"
}
```

### Check repeat-upper

```json
{
  "alternative": "单次恰好给出窄区间的可能性仍可存在",
  "artifact": "tex",
  "audit_id": "scientific",
  "id": "repeat-upper",
  "kind": "task-inference",
  "limitations": "正态误差与名义响应，针对重复测量。",
  "needle": "达到 34 项",
  "sources": [
    {
      "artifact": "window",
      "lineage": "Frozen computation or explicitly located primary methods source",
      "locator": "cases: matched-axis brackets and upper power"
    },
    {
      "artifact": "limits",
      "lineage": "Frozen computation or explicitly located primary methods source",
      "locator": "anchored_set and feasible_rho"
    },
    {
      "artifact": "matrix",
      "lineage": "Frozen computation or explicitly located primary methods source",
      "locator": "ruling_out_centered_by_rho0 and ruling_out_centered_at_some_rho"
    },
    {
      "artifact": "romano",
      "lineage": "Frozen computation or explicitly located primary methods source",
      "locator": "§2 Theorem 2.1"
    }
  ],
  "type": "claim"
}
```

### Check conditional-gain

```json
{
  "alternative": "非零相关可使覆盖低于标称；未知相关只能采用已证明相应覆盖的方案",
  "artifact": "tex",
  "audit_id": "scientific",
  "id": "conditional-gain",
  "kind": "model-result",
  "limitations": "零相关联合正态下的固定规则再分析，无新实验",
  "needle": "缩小约 37.0",
  "sources": [
    {
      "artifact": "px",
      "lineage": "Frozen computation or explicitly located primary methods source",
      "locator": "limits/pixel_rescaled_replay and nominal baselines"
    },
    {
      "artifact": "audit-px",
      "lineage": "Frozen computation or explicitly located primary methods source",
      "locator": "independent coverage integral"
    },
    {
      "artifact": "transfer",
      "lineage": "Frozen computation or explicitly located primary methods source",
      "locator": "N05 N07 N09 and B26_671p8"
    },
    {
      "artifact": "signed",
      "lineage": "Frozen computation or explicitly located primary methods source",
      "locator": "strict one-signed component repetition counts"
    }
  ],
  "type": "claim"
}
```

### Check experimental-response

```json
{
  "alternative": "矩阵各有条件门权时旧界不适用",
  "artifact": "tex",
  "audit_id": "scientific",
  "id": "experimental-response",
  "kind": "model-result",
  "limitations": "纯 E2–E2、点环、方位均匀、共用门权及公共衰减",
  "needle": "上限约 1.406",
  "sources": [
    {
      "artifact": "se",
      "lineage": "Frozen computation or explicitly located primary methods source",
      "locator": "812p8 pure cascade at published angles and normalization comparison"
    }
  ],
  "type": "claim"
}
```

### Check references

```json
{
  "artifact": "tex",
  "figures": [
    {
      "artifact": "fig",
      "label": "fig:gain"
    }
  ],
  "id": "references",
  "type": "references"
}
```

### Check pages

```json
{
  "artifact": "pdf",
  "id": "pages",
  "pages": 4,
  "type": "pdf"
}
```

### Check compile

```json
{
  "artifact": "log",
  "binding_artifact": "build",
  "id": "compile",
  "required_text": "Output written on",
  "targets": [
    "tex",
    "fig",
    "log",
    "pdf"
  ],
  "type": "build-log"
}
```

### Check scientific

```json
{
  "artifact": "science",
  "claim_ids": [
    "exact-alias",
    "repeat-upper",
    "conditional-gain",
    "experimental-response"
  ],
  "id": "scientific",
  "scope": "scientific",
  "targets": [
    "audit-px",
    "limits",
    "matrix",
    "neighborhood",
    "px",
    "romano",
    "se",
    "signed",
    "tex",
    "transfer",
    "window"
  ],
  "type": "audit"
}
```

### Check visual-audit

```json
{
  "artifact": "visual",
  "id": "visual-audit",
  "pages": 4,
  "scope": "visual",
  "targets": [
    "tex",
    "pdf",
    "fig"
  ],
  "type": "audit"
}
```
