---
type: source
title: "P–ADO 精确双根间的路径及逐段残差"
title_original: "Residual paths between exact inverses"
aliases: [PADO continuous paths]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Path connectivity, 2026-12-14"
year: 2026
citation_key: PADOPath20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/manifest.json"
raw_sha256: "ded01b44544f153a52fbd164c12678ef79ebeb334a1a6a7ac42ee77217b68060"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-offset-20261214-source, pado-single-20261214-source, pado-contrast-20261214-source]
tags: [pado, injection, profile, INGA]
---

# 双根间的连续相容性

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/README.md) · [逐段诊断](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/components.csv)

## Scope and Reading Depth

沿用 [[pado-single-20261214-source]] 的 80 档单次中心与 14 条名义线，以及 [[pado-offset-20261214-source]] 的误差范围。原独立误差和双闭域。直接计算两精确根之间最小必经偏离。张量分解见 [[pado-contrast-20261214-source]]。

## Summary

整数 125 度的负五注入中，取向随幅比变化足以抵消偏振中干涉项和四阶项的大部分变化。保留两根及其中间的连续候选。单次报告首页原将负一读数误植到负五，已另制[勘误版](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/single-corrected.pdf)。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PATH-1 | 固定角比，负五与 −11.81448 之间存在连续路径，偏振最大变化小于 0.001394。固定偏振时角比最大变化小于 0.001675。 | mathematical-result | interval polynomial signs | [结式](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/locked.json) |
| PATH-2 | 8 档双根在单位残差距离下 6 档连通，正十两档分离。P10 负五最小必经距离位于 0.012865 至 0.012870。 | mathematical-result | cut and path bounds | [路径](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/bridges.json) · [根盒](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/roots.json) |
| PATH-3 | 107 段中有 11 段无全局中心。P10 负五的正支在截断端附近相对似然约 0.99455。 | model-result | constrained residual | [逐段](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/secondary.json) |

## Competing Interpretations and Limitations

连通性依赖幅比域的两个端点分开。相对似然不能当作分支概率。上述精确双根是原注入结果，不对未知实际分选权作外推。原单次宽度计数不变。

## Extracted Pages

[张量回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/audit.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/path.png) · [逐项结果](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/components.json)
