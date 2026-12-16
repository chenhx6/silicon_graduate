---
type: source
title: "P–ADO 高自旋弯曲带的迁移失败与低自旋独立核验"
title_original: "P–ADO transfer of curved acceptance bands"
aliases: [PADO transfer of curved acceptance bands]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Curved acceptance bands, 2026-12-16"
year: 2026
citation_key: PADOBow20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/manifest.json"
raw_sha256: "feab125c2cc658b425e7b445343fd11a082eb5e9a3bc376f0de88dc1575f524e"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 高自旋弯曲带的迁移失败与低自旋独立核验

## Bibliographic Record

[两页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-raylimit-20261216-source]]、[[pado-gaps-20261216-source]]、[[pado-guard-20261216-source]]、[[pado-margin-20261216-source]]、[[pado-taper-20261216-source]]、[[pado-atlas-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

对同自旋跃迁的弯曲轨迹，固定两个纵向位置并作分段横向正态积分。对连续取向均值包围分块并控制插值余量。覆盖核验通过后另检验精度能否迁移。低自旋的独立重算采用角度闭式与一维概率积分。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| BW-1 | 同自旋 1745 个候选格，首次独立下界有 600 个未达标。细分均值矩形后最低数值下界 0.6828003。 | model-result | numerical enclosure | [首次](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/verification.json) · [细分](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/verification2.json) |
| BW-2 | 开发注入从 103 到 105/464。冻结后 192 个新中心由 18 退到 15，硒 895.2 多出接近纯 E2 的远段。故未采用。 | model-result | held-out transfer | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/ledger.csv) · [网格复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/fine.json) |
| BW-3 | 低自旋 1328 个大幅比中心的直接数值积分最低约 0.68272838，白化中心回代差小于 2.2 乘十的负十四次方。 | model-result | independent evaluation | [数据](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/independent.json) · [程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/independent.py) |

## Competing Interpretations and Limitations

接受带的覆盖与单点区间精度分开评价。固定位置对开发样本有利，新样本出现宽区间及定号损失。硒纯线偏差和实际门限制仍在。主结果仍为 103/464、36/80、名义 7/14。独立积分仅核验给定真态，不代替解析覆盖证明。

## Extracted Pages

[弯曲带](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/figure.pdf) · [新样本](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/check.pdf) · [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-bow-20261216/verification2.json)
