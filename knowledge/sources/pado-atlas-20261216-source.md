---
type: source
title: "P–ADO 未知取向下 222 组响应的全域可辨识性"
title_original: "P–ADO global identifiability of 222 maps"
aliases: [PADO global identifiability of 222 maps]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Global identifiability, 2026-12-16"
year: 2026
citation_key: PADOAtlas20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/manifest.json"
raw_sha256: "dece7e8149843c9b262411ffd145445272347141ef98e9164aaa73a88c4ca307"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 未知取向下 222 组响应的全域可辨识性

## Bibliographic Record

[五页期刊稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/journal-npr/paper.pdf) · [四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-cross-20261216-source]]、[[pado-skew-20261216-source]] 和 [[pado-opt-20261216-source]]。振幅及布居约定见 [[droste-1996-pdco-formalism]]、[[yamazaki-1967-aligned-angular-coefficients]]，硒见 [[biswas-2026-o6-like-80se-polarization-mixing]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

对共分母单光子响应，用取向椭圆的支撑函数严格单调判定单射；给定两个取向时，由射影二次曲线求交的四次方程直接构造不同幅比的同点解，并核对两处局部可逆性。初态自旋 2 到 20，半单位步进，自旋变化为降一阶、同自旋与升一阶，分子角 26 或 125 度，分母与偏振在直角。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| GI-1 | 222 种组合中 14 种全域单射，均在 26 度下，降阶至初态 11/2，同自旋至 9/2。其余 208 种有同点不同幅比见证。 | mathematical-result | Bernstein signs and quartic intersections | [证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/pairs.json) · [几何表](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/atlas.csv) |
| GI-2 | 至少 139 种允许异号，163 种允许主导多极互换，100 种同时改变。每种非单射组合的两根在内部且两处雅可比非零。 | mathematical-result | helicity amplitude replay | [回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/verify.json) · [系数](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/checked.json) |
| GI-3 | 464 项全部找回生成幅比。保守圆投影 33/464，与同中心自适应 89/464 对照；三核同中心分别 3/14、7/14。 | model-result | finite errors | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/ledger.csv) · [独立计算包](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/reproduction.zip) |

## Competing Interpretations and Limitations

分类按几何回答是否存在反例，不能给出任一实测点的多解概率。实际门权未完全核定。自适应法已有开发样本选择影响。期刊稿聚焦几何，未宣称所有观测均能达到原精度。计算包可独立运行基准和分类；探索法只载入对照台账。后续查分母不共用的物理响应及精度。

## Extracted Pages

[几何分类](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/atlas.pdf) · [解对](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/ellipses.pdf) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-atlas-20261216/single_point.py)
