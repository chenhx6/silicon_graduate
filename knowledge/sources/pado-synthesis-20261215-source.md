---
type: source
title: "单点 P–ADO 综合报告、同取向异号解及密度峰核查"
title_original: "Signed mixing ratios, identical alignment and coordinate-dependent density modes"
aliases: [PADO synthesis December 15]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P–ADO single-reading synthesis, 2026-12-15"
year: 2026
citation_key: PADOSynthesis20261215
raw_file: "raw/writing/pado/20261201-research/synthesis-20261215/manifest.json"
raw_sha256: "efd37f7b2df7180adca5a415e17018110607747b4aeb835f161afb4b2c40934a"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-pencil-20261215-source, pado-chord-20261215-source, pado-alignment-20261215-source, pado-neutral-20261215-source, pado-moments-20261215-source, pado-path-20261214-source]
tags: [pado, inversion, density, INGA]
---

# 单点反演综合报告与中文方法稿

## Bibliographic Record

[十页报告](../../raw/writing/pado/20261201-research/synthesis-20261215/report.pdf) · [六页方法稿](../../raw/writing/pado/20261201-research/synthesis-20261215/journal-npr/paper.pdf) · [复算包](../../raw/writing/pado/20261201-research/synthesis-20261215/analysis.zip) · [逐例结果](../../raw/writing/pado/20261201-research/synthesis-20261215/ledger.csv)

## Scope and Reading Depth

原 80 档与三核 14 条名义混合线重算有限域面积权密度，464 档注入与 14 条实测独立解包回放所有中心和校准区间。取向比 0 至 1，混合比角绝对值至多 89 度。十条纯线和一条缺项另列。采用 [[pado-neutral-20261215-source]] 的固定误差规则。原始实验输入及分选条件见 [[lv-2022-evidence-against-wobbling-135pr]]、[[guo-2022-low-spin-wobbling-187au]] 和 [[biswas-2026-o6-like-80se-polarization-mixing]]。

## Summary

本次把面积权密度在角坐标和幅比坐标下的峰位置分开复算，并分解负五注入的峰高。峰位置反映积分测度及误差尾部，不能据此替代全部等优根。反号同点的解析证书见 [[pado-pencil-20261215-source]]。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SYN-1 | 原 32 档大幅比中，角密度峰 1 档变小，换成幅比密度峰则为 11 档。原 80 档三种峰的入窗数依次为 61、57、63。 | model-result | two quadrature grids | [计数](../../raw/writing/pado/20261201-research/synthesis-20261215/counts.json) · [数据](../../raw/writing/pado/20261201-research/synthesis-20261215/density.json) |
| SYN-2 | 整数 125 度负五 P20 的角峰约 −0.548，沿全部取向标准化距离大于 1.001。峰高约 92.85% 来自距离 1 至 2。 | model-result | independent tensor integral and interval exclusion | [峰高](../../raw/writing/pado/20261201-research/synthesis-20261215/parts.json) · [距离](../../raw/writing/pado/20261201-research/synthesis-20261215/proof.json) |
| SYN-3 | 原注入 72 档唯一，22 档完整误差宽度合格；464 档单次共 77 档合格，14 条名义线 4 条合格。 | model-result | frozen all-root replay | [表](../../raw/writing/pado/20261201-research/synthesis-20261215/ledger.csv) · [程序](../../raw/writing/pado/20261201-research/synthesis-20261215/solve.py) |

## Competing Interpretations and Limitations

PDM 的定义为逐支面积权积分，未进行原像分摊。角密度最高集合与频率覆盖集合不同。全域单点唯一窄值要求仍受严格反例限制。实测是条件响应，不能改定原刊数值。稿件未投稿，需实际作者核定署名及论文最终内容。

## Extracted Pages

报告第 4 页和论文图 2 为密度对照。报告第 7 至 8 页为三核，第 9 至 10 页列全部原注入。[报告源码](../../raw/writing/pado/20261201-research/synthesis-20261215/report-source.zip) · [论文源码](../../raw/writing/pado/20261201-research/synthesis-20261215/journal-npr/paper-source.zip)
