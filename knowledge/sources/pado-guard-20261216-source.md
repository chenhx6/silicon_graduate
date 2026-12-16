---
type: source
title: "P–ADO 逐候选轨迹校准与远支控制"
title_original: "P–ADO candidate-wise calibration"
aliases: [PADO candidate-wise calibration]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Candidate response calibration, 2026-12-16"
year: 2026
citation_key: PADOGuard20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/manifest.json"
raw_sha256: "9ddd53b1c67e9e9b01a93dbdf80a0243460925d38dadfe6750db7e5c11c8fecf"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 逐候选轨迹校准与远支控制

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-curve-20261216-source]]、[[pado-taper-20261216-source]]、[[pado-atlas-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

对已有全域单射证据的高自旋降阶几何，根据每一候选格自身两个取向端点的位移确定是否启用。把原折线和两个线性条件同时纳入横向积分，按每块四个顶点的最大误拒概率加双线性插值余量校准。取消原来按负五参考态决定整套设计的步骤。常数仍取自开发材料。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| GR-1 | 615 个候选格独立加密最大误拒上界约 0.31603。26 度负五单段约 [−5.509,−4.431]，负十恢复单段，仍超宽。 | model-result | joint numerical integral | [复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/check.json) · [单点](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/replay.json) |
| GR-2 | 原注入保持 93/464，指定 28/80，实测名义 7/14。H026、V012 恢复 M1 占优，主导多极从 228 提到 230。 | model-result | paired tests | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/ledger.csv) |
| GR-3 | 新增 192 项仍为 18 达标，恢复两个定号和一个主导多极，段数从 298 增至 305。 | model-result | frozen replay | [新点](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/validation.json) · [扰动](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/stress.json) |

## Competing Interpretations and Limitations

三种已启用的名义设计不代表一般几何。新中心没有定量通过率增益，原几何负五对读数扰动仍敏感。实测选门、未知相关和全域折叠限制仍在。后续应处理候选格切换产生的多段与负大幅比局部性。

## Extracted Pages

[主段](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/figure.pdf) · [新中心](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/check.pdf) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/extract.py) · [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-guard-20261216/deep.json)
