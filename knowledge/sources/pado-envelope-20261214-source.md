---
type: source
title: "硒 783.5 keV 的 32% 连续曝光正例和多态排除"
title_original: "Exposure bounds with simultaneous success and coverage constraints for selenium"
aliases: [PADO 32 percent, selenium multiple truths]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Exposure tolerance and multi-state bounds for rounded P–ADO data, 2026-12-14"
year: 2026
citation_key: PADOEnvelope20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/manifest.json"
raw_sha256: "af4c59a76b1100d3a569b9cff8506229324410a2cb98c5d5617b5f7c621364de"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-adapt-20261214-source, pado-wide-20261214-source, pado-se-five-ring-20261214-source]
tags: [pado, confidence, exposure, selenium]
---

# 硒 783.5 keV 的 32% 连续曝光正例和多态排除

## Bibliographic Record

[研究附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/appendix.pdf) · [输入和复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/README.md) · [单点查询](../../raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/observe32.py)

## Scope and Reading Depth

沿用 [[pado-adapt-20261214-source]] 的原印刷真均值格，两标准误 0.03、洁净末级门、固定增益 1.165。在近臂平坦曝光归一的 A、B 路径上检验同一规则。取向比 0 至 1，幅比角绝对值至多 89 度。

## Summary

以不等幅值分段的成功事件设计 159 格表。排除证书用六个目标态、十三个竞争态，同一读数对多态的成功受到必须保留的拟合中心约束。逐格计算可能获得的最大加权成功，扣除被迫漏盖的竞争态概率。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PE-1 | 联合高斯相关绝对值至多 0.08，B 份额 0 至 32%，覆盖下界 68.2720%，严格重复下界 68.4605%。原点为 [−2.2369704,−1.6492912]。 | model-result | 194 intervals and 159 rounded cells | [汇总](../../raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/summary.json) · [复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/h32/recheck.json) |
| PE-2 | 允许 0 至 36.34% 时，公共相关 +0.08 下至少一态的严格成功率至多 68.24212788%。 | model-result | rounded multi-state dual | [见证](../../raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/verified-0.3634-0.08.json) |
| PE-3 | 独立误差下 0 至 37.33% 的对应上界 68.23715573%。 | model-result | directed mass and independent subset quadrature | [见证](../../raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/verified-0.3733-0.json) · [独立枚举](../../raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/quadrature.json) |

## Competing Interpretations and Limitations

曝光范围与实际误差相关未由运行记录确认，表在见过该点后设计。有限报告格外返回全域。范围上限限制从 A 开始的整段共同保证，不能当成已测份额。32% 至 36.34% 之间仍有间隙，原全套未过。

## Extracted Pages

[三阶积分](../../raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/h32/hermite80.json) · [逐态成功](../../raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/h32/power80.json) · [多态证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-envelope-20261214/prove.py)
