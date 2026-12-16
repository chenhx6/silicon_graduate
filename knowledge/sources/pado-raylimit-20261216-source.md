---
type: source
title: "P–ADO 有限射线的条件精度界及两尺度补偿"
title_original: "P–ADO conditional limits and Gaussian compensation"
aliases: [PADO conditional limits and Gaussian compensation]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Conditional limits, 2026-12-16"
year: 2026
citation_key: PADORaylimit20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/manifest.json"
raw_sha256: "b31fa683f21dd7cbef8ef783f1edd433d476a4c276319d2345bfd8452296ee7f"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 有限射线的条件精度界及两尺度补偿

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-gaps-20261216-source]]、[[pado-guard-20261216-source]]、[[pado-margin-20261216-source]]、[[pado-taper-20261216-source]]、[[pado-atlas-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

低自旋降阶的候选射线上若每个纵向位置都要求单区间条件覆盖至少 0.68275，则绝对横向偏离小于 0.47526 的窗外态不能排除。采用两种宽度的正态函数差，把条件质量在强端附近重新分配，保持每个真实取向的积分覆盖。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| RL-1 | 3/2 到 1/2 的六个原未通过正负十都有原条件规则的越界见证。三个十和扩展 H037 在新方法下达标。 | mathematical-result | conditional interval and witness | [见证](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/bound.json) · [回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/replay.json) |
| RL-2 | 规定四种几何与误差设计下新候选段逐态覆盖下界超过 0.6827183。原组 103/464，指定 36/80，名义实测 7/14。 | model-result | analytical bound and grid check | [证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/proof.json) · [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/ledger.csv) |
| RL-3 | 冻结后 576 项由 116 提至 137，新增 26、退步 5。弱取向 1/192，159 项仍见必留竞争值。 | model-result | separate validation | [新样本](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/test.json) · [诊断](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/necessary.json) |

## Competing Interpretations and Limitations

覆盖证明适用于固定方案，开发样本选择效应未校准。新样本的 136 项总角长增加。弱端补偿试验没有稳定改善，实测无新增达标。仍须研究弱取向下的可分辨性和高自旋推广。未通过全套验收。

## Extracted Pages

[补偿](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/figure.pdf) · [验证](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/check.pdf) · [单点](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/original.py) · [扰动](../../raw/writing/pado/20261201-research/response-profile-study/pado-raylimit-20261216/stress.json)
