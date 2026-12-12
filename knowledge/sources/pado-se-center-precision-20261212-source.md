---
type: source
title: "⁸⁰Se 单点的保中心精度与纯多极响应核验"
title_original: "Centre-retaining precision and pure-multipole response checks for a single Se P–ADO point"
aliases: [Se 783.5 mandatory fitted centers, Se strict repeat simultaneous bounds, Se pure multipole response check]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se centre-retaining precision continuation and pure-line controls, 2026-12-12"
year: 2026
citation_key: PADOSeCenterPrecision20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-center-precision-20261212/manifest.json"
raw_sha256: "3f5e5fd3b146bc66f42f84d097364c9b2a6d4c3a765bbda76fe35c55cc766e71"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-fiber-precision-20261212-source, pado-se-aperture-precision-20261212-source, pado-composite-belt-20261212-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, identifiability, strict-repeat, coincidence-response]
---

# ⁸⁰Se 单点的保中心精度与纯多极响应核验

## Summary

固定 Se 783.5 的原两读数、误差和几何，在角权有扰动的条件单光子模型下检验同点多态的严格精度。重新校准曲线阈值后，1° 半宽逐态严格正证通过，0.9375° 同时严格正证通过。6° 逐态宽松正证通过，同时严格有条件排除。原刊纯控制排除无伙伴单位归一及两条控制共用一个归一的模型，其结果用于校准核验。

## Bibliographic Record

本页连接独立数学及物理核验和新中文 LaTeX 增补。Se 取 Biswas 等，*Physics Letters B* **881**, 140929 (2026)，主文表 1、图 1，刊补第 3–4 和 16 页。同次 Kr 核查采用 Rahaman 等，*Physical Review C* **113**, 014309 (2026)，以及 Rajbanshi 等，*Physical Review C* **104**, L031302 (2021) 的刊补。 [增补报告](../../raw/writing/pado/20261201-research/response-profile-study/se-center-precision-20261212/addendum.pdf)

## Scope and Reading Depth

范围为未知归一角权的单光子响应，估计遍历全离散高斯取向。覆盖与重复核验使用固定原标准误及共同零相关高斯。程序分别对幅比射影域、角权、所有精确拟合中心和可能真幅比分段作连续核验。纯对照的概率允许边缘依赖未知，校准量未计入目标反演。三核和原 40 档其余判定沿用已复算的冻结台账。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SCP-1 | 原三组各 1° 任意角权、已知零相关时，全参数覆盖至少 68.27262%，每个原点相容生成态的严格重复至少 68.35008%。各 0.9375° 时，同时严格成功至少 68.47804%。 | conditional-model-result | uniform-curved-tube-and-interval-integration | [1° 证书](../../raw/writing/pado/20261201-research/response-profile-study/se-center-precision-20261212/recalibrated-1deg.json) · [0.9375° 证书](../../raw/writing/pado/20261201-research/response-profile-study/se-center-precision-20261212/recalibrated-09375.json) |
| SCP-2 | 三组各 6° 任意角权时，对两个同原均值生成态同时严格成功的任意规则上界 66.79627%，各 5.125° 时为 67.92194%。6° 同时宽松上界为 67.10862%。6° 参考态单独严格上界仍为 68.47143%。 | mathematical-model-limit | exact-fit-conflict-and-density-dual | [保中心概率证书](../../raw/writing/pado/20261201-research/response-profile-study/se-center-precision-20261212/center-ceiling.json) · [真值窗交集证书](../../raw/writing/pado/20261201-research/response-profile-study/se-center-precision-20261212/shared-window.json) |
| SCP-3 | 6° 任意角权的固定宽松规则，逐态全域覆盖至少 68.27002%，逐态含真并落在 20% 窗内的最坏重复至少 68.44302%，未以保全局中心和两侧半宽为通过条件。 | conditional-model-result | one-sided-masks-and-directed-support | [宽松证书](../../raw/writing/pado/20261201-research/response-profile-study/se-center-precision-20261212/relaxed.json) |
| SCP-4 | 812.8 自旋零纯 E2 原 $R=1.72(13)$ 偏离单位归一单光子值 5.54 个原标准误。与 664.5 纯 E1 的联合边缘检验要求线间增益比 $K_{664}/K_{812.8}\le0.7396$ 才可相容。固定 $K=1$、清洁 665.8 终端真门的一侧 95% 下界要求开角平坦两臂权 TV 至少 0.1417。 | primary-source-and-model-check | published-control-values-and-analytical-limits | [纯控制的校准核验](../../raw/writing/pado/20261201-research/response-profile-study/se-center-precision-20261212/control-adequacy.md) |

## Competing Interpretations and Limitations

同时严格概率比逐态最坏严格概率要求更强。6° 的逐态严格精度尚未判定。纯控制的反证限制响应共用，不能替代目标线实际选门、 P 与 ADO 的有序曝光和联合误差。名义响应条件和实测验收分别保留。原 5→4 的 40 档逐字节重放，4 档可达、36 档排除。原全套未通过。

## Extracted Pages

[中文图文增补](../../raw/writing/pado/20261201-research/response-profile-study/se-center-precision-20261212/addendum.pdf) · [公式、数值和复算入口](../../raw/writing/pado/20261201-research/response-profile-study/se-center-precision-20261212/README.md) · [原件清单](../../raw/writing/pado/20261201-research/response-profile-study/se-center-precision-20261212/manifest.json)
