---
type: source
title: "P–ADO 四阶项消元与纯 E2 整段重合"
title_original: "Sharp range of a rank-four cancelling P–ADO contrast and overlap with pure E2"
aliases: [PADO scalar contrast]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Analytic substate bounds on a common 90-degree response, 2026-12-14"
year: 2026
citation_key: PADOContrast20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-contrast-20261214/manifest.json"
raw_sha256: "aed456bc44a86f89df6f7242866ad35b76145926bf4cdc6a77a659d26d0d5597"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-signed-tails-20261209-source, pado-continuation-20261211-source, pado-common-rules-20261214-source]
tags: [pado, alignment, mixing-ratio]
---

# P–ADO 四阶项消元与纯 E2 整段重合

## Bibliographic Record

[中文推导附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-contrast-20261214/appendix.pdf) · [振幅核复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-contrast-20261214/verification.json) · [原公式](../../raw/writing/pado/20261201-research/next/physics/README.md)

## Scope and Reading Depth

偏振角组与角比分母共为 90 度，单光子点响应，原高斯取向。按 [[pado-signed-tails-20261209-source]] 的有限混合解延伸至纯极限的全部物理线段。三种自旋变化的标量可达像与 5→4 的重合分类分开。

## Summary

令 z 为分子角的余弦平方。角比减一再减 z(7z−6) 倍偏振可消去四阶分子。固定幅比时，结果的精确像为各向同性端点与完全取向端点之间的线段。把 90 度强度与二阶取向矩交叉相乘，逐态差为非负，得到最大响应的解析证明。由此可用单个二次不等式反演标量置信范围。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PC-1 | 除零强度退化端点，整数与半整数三种自旋变化的交叉差均非负。41 组自旋、三个角度的 12636 项系数复核。 | mathematical-result | symbolic factorization and helicity replay | [证明台账](../../raw/writing/pado/20261201-research/response-profile-study/pado-contrast-20261214/proof.json) |
| PC-2 | 5→4 的 125 度有限解 −3.196256565 在取向比从 0.213626814 至无穷时覆盖整个纯 E2 线段。26 度没有正偏振重合。 | mathematical-result | convex moment and endpoint check | [附录第三页](../../raw/writing/pado/20261201-research/response-profile-study/pado-contrast-20261214/appendix.pdf#page=3) |
| PC-3 | 原 80 个中心经标量法，54 个有限、22 个有限同号、0 个整体入原窗。5→4 的 −5 在 P10 两角的有向标准化距离为 +0.0782 与 −4.8793。 | model-result | centre replay | [逐档](../../raw/writing/pado/20261201-research/response-profile-study/pado-contrast-20261214/results.json) |

## Competing Interpretations and Limitations

直线的垂足未必位于物理线段。保留标量会丢掉沿线信息，不能替代原二维方法。无非零纯极限重合不推出其它分支唯一。实测三核的实际门和有限接受度尚未满足此公式的直接转用条件。不能与同水平区间直接相交并保留原覆盖声明。

## Extracted Pages

[二次不等式程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-contrast-20261214/contrast.py) · [符号检验](../../raw/writing/pado/20261201-research/response-profile-study/pado-contrast-20261214/prove.py) · [光子振幅独立回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-contrast-20261214/verify.py)
