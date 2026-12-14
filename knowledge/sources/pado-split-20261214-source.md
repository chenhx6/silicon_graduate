---
type: source
title: "Pr 813.2 分母拆分与单点凸检验精度界"
title_original: "Separate near-arm weights and pointwise precision limits for convex acceptance regions"
aliases: [PADO convex acceptance, Pr 813 split]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Separate-denominator confidence limits on the Pr 813.2 point and 80 original centers, 2026-12-14"
year: 2026
citation_key: PADOSplit20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-split-20261214/manifest.json"
raw_sha256: "9d7e9ce8adfeacbf2734a47eb0a5aaa48af3a8cf2a5cc931cd2af641c11124ea"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-real-arcs-20261214-source, pado-fixed-sort-precision-20261213-source]
tags: [pado, confidence, correlation, coincidence]
---

# Pr 813.2 分母拆分与单点凸检验精度界

## Bibliographic Record

[五页中文附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-split-20261214/appendix.pdf) · [复算入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-split-20261214/README.md) · [原激发态和选门证据](../../raw/writing/pado/20261201-research/response-profile-study/pado-fixed-sort-precision-20261213/pr/README.md)

## Scope and Reading Depth

使用原 813.2 keV 的 P、角比与工作误差，796.4 keV 纯 E2 上游门候选，偏振近臂独立接受权和完整门前高斯取向。另核 80 个理论中心与三核名义响应的点态下限。

## Summary

固定完整物理态，若观测接受域凸且高斯覆盖至少 68.27%，半径约 0.47526234 的白化开球必须保留。共同规则承受全部未知高斯相关时必留标准化方框。该下界在预先固定的一个评价点可由逐态半空间检验逼近，不能随数据移动评价点。真实读数格保留其内全部连续报告时，必留集合进一步增大。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PS-1 | Pr 分母拆分候选族的原点精确幅比均在 [−0.369033,−0.367216]。允许两位小数舍入、原高斯边缘任意相关的两尾外包 [−0.76577,−0.21453]。 | model-result | continuous projection | [分格台账](../../raw/writing/pado/20261201-research/response-profile-study/pado-split-20261214/compare.json) |
| PS-2 | 凸接受域且保留全部最优中心时，精确原点的两侧 0.10 在相关系数不高于 −0.8905 时有构造，不低于 −0.8900 时排除。整格保留时所有相关系数排除。 | mathematical-result | fixed point subdivision and interval rivals | [分界证据](../../raw/writing/pado/20261201-research/response-profile-study/pado-split-20261214/proof.json) |
| PS-3 | 80 档中逐点可单独实现原窗的凸检验分别为独立 44、未知相关 39。 | model-result | inner and outer projections | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-split-20261214/all80.json) |

## Competing Interpretations and Limitations

点态可达与共同规则重复通过是不同问题。强负相关缺少实验支持。旧洁净计数模型的相关绝对值上界为 0.708647，未覆盖全部净峰和系统误差。整格结论针对连续置信报告取并，未覆盖任意离散非凸规则。两尾规则的候选方向为事先指定的检验选择，原点已参与方法探索。实际运行权重和窗口未核实。

## Extracted Pages

[逐态检验下界](../../raw/writing/pado/20261201-research/response-profile-study/pado-split-20261214/anchors.json) · [直接回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-split-20261214/audit.json) · [受控取向反演](../../raw/writing/pado/20261201-research/response-profile-study/pado-split-20261214/region.py)
