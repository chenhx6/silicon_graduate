---
type: source
title: "P–ADO 负五主段校准与局部精度"
title_original: "P–ADO negative mixing ratio calibration"
aliases: [PADO negative mixing ratio calibration]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Negative amplitude, 2026-12-16"
year: 2026
citation_key: PADOCurve20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/manifest.json"
raw_sha256: "82fcd868fac0e165d2ee63ad28f297a92315ca8e4c08bf9be8bb6862b5dbca1b"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 负五主段校准与局部精度

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-taper-20261216-source]]、[[pado-atlas-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

在固定旋转坐标中，以强取向端为参考，取向轨迹两侧使用方向相反的拒绝域。对每个取向块同时积分两侧的误拒质量上界，与半径 3 的尾概率相加，再对取向取最大值。按原观测设计决定是否启用，参考负五和轨迹方向条件在观察开发数据后选定。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CV-1 | 5 到 4、26 度、误差 0.10 与 0.05 的负五注入从 [−7.117,−2.708] 到 [−5.582,−4.403]。加密最大误拒上界 0.30327。 | model-result | numerical Gaussian bounds | [回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/replay.json) · [复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/audit.json) |
| CV-2 | 先导 85/464，几何条件版 93/464、28/80、名义实测 7/14。原 464 中 12 项角长增加，H026 和 V012 失去多极判断。 | model-result | paired tests | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/ledger.csv) · [退步](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/smooth.json) |
| CV-3 | 第二次冻结后近邻 3/48、分散负幅比 0/48、其他 4/48、局部 24/48。移动 0.2 标准误仅 3/12 保持达标。 | model-result | local validation | [新点](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/holdout.json) · [扰动](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/jitter.json) |

## Competing Interpretations and Limitations

原始负五点参与开发，改善局限于一个原设计，其他幅比上增加了远支。实际响应与相关性未核定，名义实测没有增益。两套取向给出相同读数的反例仍在。后续检查远段控制和跨设计可迁移性。

## Extracted Pages

[主段](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/figure.pdf) · [局部样本](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/check.pdf) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/extract.py) · [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-curve-20261216/high.json)
