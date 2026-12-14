---
type: source
title: "P–ADO 单次反演分离区间与方向选择"
title_original: "Directional sensitivity of single reading confidence sets"
aliases: [PADO direction]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Directional disk inversion, 2026-12-14"
year: 2026
citation_key: PADOOffset20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/manifest.json"
raw_sha256: "3551326e56001afc5d74950e3e27a803d612a6240c9f61a5937ce8588f8f7bb3"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-strip-20261214-source, pado-single-20261214-source, pado-arcs-20261214-source]
tags: [pado, injection, profile, INGA]
---

# 单次反演的方向对照

## Bibliographic Record

[六页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/README.md) · [逐支宽度](../../raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/ledger.csv)

## Scope and Reading Depth

沿用 [[pado-single-20261214-source]] 的 80 档单次中心和 14 条名义实测线。取向比 0 至 1，幅比角绝对值至多 89 度。误差独立正态。对照 [[pado-strip-20261214-source]] 的逐支区间。

## Summary

端点外的宽度扩张斜率降为 0.5，加总距离截断。部分大幅比格使用偏移圆盘，方向由纯多极响应给出。对照反向和原圆弧，保留所有等优中心。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| DO-1 | 偏移 0.55、半径 1.630，固定规则的真态接受概率超过 68.3246%。 | mathematical-result | noncentral Gaussian series | [区间核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/proof.json) |
| DO-2 | 80 档中 22 档满足单次宽度，原 21 档均保留。新增整数 125 度 P20 正 0.1。角总长度 41 档缩短、22 档增加。 | model-result | matched comparison | [汇总](../../raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/summary.json) · [全表](../../raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/ledger.csv) |
| DO-3 | 镨 747.3、450.2 额外段消失。硒 338.5 保持负号但区间变宽。反向偏移在 80 档仅 19 档合格。 | model-result | directional sensitivity | [全结果](../../raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/results.json) · [反向](../../raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/rounded32768_-0.55_0.2.json) |

## Competing Interpretations and Limitations

方向选择影响误差段，不赋予新物理根。开发时使用这批中心，不能以单次结果代替外部验证。整数负五在 125 度的并列根仍保留。INGA 等实测的分选与相位需独立复核。

## Extracted Pages

[单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/observe.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/compare.png) · [校准](../../raw/writing/pado/20261201-research/response-profile-study/pado-offset-20261214/check.py)
