---
type: source
title: "P–ADO 取向端点修正与单位剖面保护"
title_original: "P–ADO end correction"
aliases: [PADO end correction]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "End correction, 2026-12-15"
year: 2026
citation_key: PADOEndcap20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/manifest.json"
raw_sha256: "13eccee1cb5a5c9b912b19065cb866a7c7211dd666d58175106fe38d544a6823"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, pado-neutral-20261215-source, pado-maxdisk-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 取向端点修正与单位剖面保护

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/report.pdf) · [478 项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/linear.csv) · [复核说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/README.md)

## Scope and Reading Depth

采用 [[pado-alignment-20261215-source]] 的原名义响应、双闭域和固定两轴误差。针对 [[pado-maxdisk-20261215-source]] 的空集反例，保留所有全域拟合中心及残差平方较最优增加不超过 1 的幅比。这个约束是本轮选择。独立正态为工作模型，单次结果不代表重复测量表现。

## Summary

细长取向轨迹沿理论端点弦构造包围矩形。按候选幅比区间确定是否使用端点补偿，其他段沿用原校准。在标准化纵坐标上以分段线性半宽补偿横向端点截尾。正态密度比的单调性把端点概率下界推广到整个取向域。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| EC-1 | 464 项有 134 项多中心，251 项存在单位剖面内的越界见证。保留所有原中心和完整单位剖面时至多通过 79 项。 | mathematical-result | residual interval verification | [逐项见证](../../raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/limit.json) |
| EC-2 | 折线修正达到 79/464，原组 22/80，实测名义段 4/14。V027 和 V059 的两侧宽度进入 0.10。 | model-result | grid refinement | [主表](../../raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/linear.csv) · [端点证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/shape.py) |
| EC-3 | 冻结后新增分散点 15/48、近邻 6/8，原校准分别为 16/48 和 2/8。 | model-result | held out centers | [新点](../../raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/extra.csv) · [设计](../../raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/frozen.json) |

## Competing Interpretations and Limitations

V027 在小幅读数偏移下有网格敏感性。上限不适用于放弃单位剖面约束的排序，H007 与曾经改善的正五、正十不能相加。尚需独立于已知真值的设计，直接检验单点结果在实验分辨率下是否稳定。

## Extracted Pages

[原例](../../raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/figure.png) · [扰动](../../raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/shift.png) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-endcap-20261215/blind.py)
