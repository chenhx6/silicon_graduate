---
type: source
title: "P–ADO 单次注入的中心、剖面误差与小幅比竞争支"
title_original: "Signed mixing ratios at fixed observation centers"
aliases: [PADO single injection]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Single injection inversion with hidden truth, 2026-12-14"
year: 2026
citation_key: PADOSingle20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/manifest.json"
raw_sha256: "390fde5752e8441004b65b1102c9eeb7d1e3cb18453b75037b8bd6ddb6e4f56e"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-algebraic-inversion-20261210-source, pado-domain-20261214-source, pado-se419-provenance-20261209-source]
tags: [pado, injection, profile, INGA]
---

# 单次中心注入与实测核验

## Bibliographic Record

[五页报告勘误版](../../raw/writing/pado/20261201-research/response-profile-study/pado-path-20261214/single-corrected.pdf) · [原归档版](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/README.md) · [逐支宽度](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/ledger.csv)

首页负五示例的正确中心为 (0.248152, 0.708454)。原归档版误植了负一读数，实际计算使用正确输入，见 [[pado-path-20261214-source]]。

## Scope and Reading Depth

依 [[pado-domain-20261214-source]] 的双闭域处理 40 个未扰动中心和两档误差，复用 [[pado-algebraic-inversion-20261210-source]] 的区间代数核。中心、取向、幅比真值和文献对照分开记录，原始两读数作为反演输入。

## Summary

隐藏真值后求全部等优根并投影单位卡方增量。支持小幅比和选中小幅比是不同判断。先解决一次中心注入，暂停重复抽样和上界工作。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SI-1 | 80 档均保留注入态，72 档中心唯一，22 档同时满足单中心、同号、单区间与宽度要求。 | model-result | isolated roots and inner/outer bands | [结果](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/full.json) · [汇总](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/summary.json) |
| SI-2 | 32 档大幅比均无小幅比等优中心，10 档剖面进入小幅比区。整数 125 度、偏振误差 0.10 的负五注入有 −11.81448 并列根。 | model-result | constrained minimum | [小幅比](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/small.json) |
| SI-3 | 硒 419.1 原中心在一个冻结的四光子点阵候选下有 −1.71654、−0.02511、+4.99073 三个精确根。 | model-result | resultant and contraction | [根数](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/../pado-se-pair-20261214/allroots.json) · [证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/../pado-se-pair-20261214/cert.json) |

## Competing Interpretations and Limitations

剖面误差在边界和折叠下不能直接赋予约 68.27% 覆盖。14 条实测混合、10 条纯多极与镨缺项另列。尤其对 INGA，原刊幅比仅作对照，独立检查原分析、门、标定、符号与取向。候选点阵按已见读数构造，不能用于判定原刊有误。

## Extracted Pages

[求解器](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/single.py) · [原始输入](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/../../data/experimental_suite_inputs.json) · [纯多极](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-20261214/controls.json)
