---
type: source
title: "原 Se 五环寿命谱与三条纯 E2 控制的共同响应排除"
title_original: "A clean-cascade response bound for the five-ring Se lifetime spectrum"
aliases: [Se DSAM transfer bound, 1035.2 ring exposure closure]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Fixed-slot matched pure-control and Se lifetime-sort bound, 2026-12-11"
year: 2026
citation_key: PADOSeDSAMTransfer20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/dsam-transfer-closure-20261211/manifest.json"
raw_sha256: "19ec4a71e93ac7d770c6971fb562caa6e45be0cf640ec6fdb4a4947fbc9576d6"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [biswas-2026-o6-like-80se-polarization-mixing, pado-joint-validation-20261211-source, pado-se-coincidence-provenance-20261210-source]
tags: [pado, 80se, detector-response, pure-e2, coincidence-response]
---

# 原 Se 五环寿命谱与三条纯 E2 控制的共同响应排除

## Summary

对固定 Se 点槽，要求原纯 E2 控制 812.8、1207.6、1035.2 keV 共用清洁 665.8 keV 门、互易环乘积曝光和正公共 ADO 归一。于是 1035.2 keV 寿命图中 $40^\circ,115^\circ,140^\circ$ 三环的总净面积至多为 $90^\circ$ 环的 1.70 倍。放宽寿命和控制的取向为两个独立的离散高斯宽度后，仍至多为 2.05 倍。原图的保守显示比下沿 2.09 与两者均条件不相容。所加约束只用于检验实际分选响应。

## Bibliographic Record

Biswas 等，Phys. Lett. B 881, 140929 (2026)，原主文 PDF 5 图 4(a)、刊补 PDF 14 图 3(a) 与 PDF 16 表 I。两个 PDF 复绘同一寿命序列。三条控制用刊表原各分量的一倍误差，本工作对图面积使用积分敏感范围。

## Scope and Reading Depth

遍历全离散高斯自旋 4 取向、所有非负归一化环因子、原固定点槽的互易光子对和全部 $90^\circ$ 同环偏振纳入比例。使用原数学响应及矢量图读数，独立核对输入哈希和两个强度实现。目标 783.5 的 $P,R_{\mathrm{ADO}}$ 不参与这项响应检验。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PSD-1 | 任一非 $90^\circ$ 伴随环的 $H$ 三环强度至多为该伴随环和 $90^\circ$ 配对强度的 0.70 倍。四个伴随环经 212 个闭盒和向外舍入对偶核查。 | model-result | direct-computation | `certificate.json` 的 `per_partner_contribution_bound`、`search` |
| PSD-2 | 伸展级联的互易性把 $H$ 三环的 $90^\circ$ 伴随成分限制在整个 $90^\circ$ 环计数内。合并其余伴随给 $Y_H/Y_{90}\le1.70$。图读下沿为 2.09，条件差至少 0.39。 | proof and model-result | direct-computation | `certificate.json` 的 `certified_H_over_90_upper`、`conditional_gap_lower` |
| PSD-3 | 若差额全部来自仅加到 $H$ 三环的非负成分，则至少占其显示面积的 $39/209$，约 18.66%。这项条件下界不等于已测串入率。 | model-result | derived | `certificate.json` 的 `minimum_extra_H_area_fraction_if_additive_H_only` |
| PSD-4 | 若寿命曝光的环因子等于 ADO 因子乘各环转移 $c_r$，且 $b=\max_{i\in H}c_i/c_{90}$，寿命清洁比至多 $1+0.70b$。只用环因子变化解释显示差异时，至少有一环的相对转移达到 $109/70$。若再允许 $H$ 的非负额外面积占比 $\epsilon$，则要求 $(1-\epsilon)2.09\le1+0.70b$。 | model-result | derived | `README.md` 的逐环转移式 |
| PSD-5 | 将控制与寿命的 $t_C,t_L$ 均在 $[0,1]$ 独立遍历，仍证清洁寿命比不超过 2.05。仍使用固定点槽、互易环曝光、公共归一和相同的五环显示计数尺度。 | proof and model-result | direct-computation | `independent-alignment.json` 的 `certified_lifetime_H_over_90_upper`、`search` |

## Competing Interpretations and Limitations

证书固定点槽角和层级，比较需要寿命谱净峰清洁、同计数尺度，并与 1035.2 keV 控制共享环因子。1.70 的加强界另要求共享 $t_4$。2.05 的界遍历独立取向，和图读下沿的间隔只有 0.04。混入同采集 Kr 近能级联、Se 上游支路、按环重标或样本掩码改变都能使转用失效。现有公开峰谱无法区分这些来源。标量响应和目标实验 $\delta$ 仍待实际分选校准。原 O09 的反号注入同点独立于本证书。

## Extracted Pages

[连续排除、原图和复算入口](../../raw/writing/pado/20261201-research/response-profile-study/dsam-transfer-closure-20261211/README.md)
