---
type: source
title: "P–ADO 负五远支与横向最坏端点"
title_original: "P–ADO transverse endpoint calibration"
aliases: [PADO transverse endpoint calibration]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Transverse endpoint calibration, 2026-12-16"
year: 2026
citation_key: PADOTaper20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/manifest.json"
raw_sha256: "b894bc443d676896133408a4570c8d1e93f1cdb27a2a81c344f648fbe66e1ef6"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 负五远支与横向最坏端点

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-skew-20261216-source]]、[[pado-atlas-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

取向弦的横向均值在矩形内变化。对固定接受区间，误拒概率在两个端点之一取最大值。固定短侧，解两个端点约束可缩短另一侧。再按轨迹纵长连续插值中段和长段分尾。保留全域等优根。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| TA-1 | 26 度负五旧小段距原点至少约 2.4667 个标准误。旧段 367 格全部被新接受域排除。主段 [−7.1173,−2.7081] 保留。 | model-result | endpoint replay | [距离](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/distance.json) · [端点](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/proof.json) |
| TA-2 | 同输入定量从 89/464 到 92/464，指定 25/80 到 27/80，名义实测仍为 7/14。原 464 有 16 项角长增加。 | model-result | paired center tests | [表](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/ledger.csv) · [单点](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/replay.json) |
| TA-3 | 冻结后 144 项从 26 到 32，增益集中在负小幅比。负五附近定量仍为 0/48。 | model-result | frozen nominal replay | [新点](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/new.json) · [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/high.json) |

## Competing Interpretations and Limitations

125 度负五双根未消除。负小幅比新增样本有一项失去定号。全套仍未达标，开发材料上未控制方法选择。金线七门模型的敏感性见 [[pado-opt-20261216-source]]。需研究负大幅比主段的近邻竞争态。

## Extracted Pages

[负五](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/figure.pdf) · [新中心](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/check.pdf) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/extract.py) · [扰动](../../raw/writing/pado/20261201-research/response-profile-study/pado-taper-20261216/stress.json)
