---
type: source
title: "Au 462.01 keV 清洁候选响应的异号相容及全相关严格上界"
title_original: "Opposite signed Au 462.01-keV candidates and a full correlation precision bound"
aliases: [Au 462 both signs in fixed response, Au clean gate all Gaussian correlations]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Au 462.01 same-response sign and strict precision bounds, 2026-12-12"
year: 2026
citation_key: PADOAuSameResponse20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/au462-both-signs-20261212/manifest.json"
raw_sha256: "e4c1e5c930a2c3c2a2ca7b6cb7d0b15eced2a5299e6873fd58600944a01f78b2"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [guo-2022-low-spin-wobbling-187au, pado-response-evidence-next-20261212-source]
tags: [pado, au187, confidence-coverage, mixing-ratio]
---

# Au 462.01 keV 清洁候选响应的异号相容及全相关严格上界

## Summary

在同一套清洁有序门响应中，原误差矩形允许两个相反符号的有限幅比。该响应在全取向域内可精确回到原观测中心，并对所有共同高斯相关的原严格成功率给至多 40.31508% 的方法无关上界。

## Bibliographic Record

Guo 等主文 PDF 第 3 页图 3(b) 与刊补图 1 的 313 翼窗、316+400 合谱给冻结观测及误差。候选清洁 316.50 keV 真门与未观测 564.83 E1 的角算符来自上述三核响应源，实际两项数据的共用曝光尚待核定。 [冻结构造](../../raw/writing/pado/20261201-research/response-profile-study/au462-both-signs-20261212/README.md)

## Scope and Reading Depth

两个原测量量、误差和角组保持，取向贯穿完整高斯域。固定候选响应的门环总变差 0.19、臂间增益 0.985、环内均匀、残留为零。跨符号投影用原高斯边缘矩形。严格重复用共同高斯相关，含两奇异端点。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| AUS-1 | 同一响应和有限取向 $t=0.005$ 时，$\delta=-0.15,+0.015$ 均严格位于原观测的高斯边缘矩形内。 | conditional-model-result | outward-same-response-replay | [相容态](../../raw/writing/pado/20261201-research/response-profile-study/au462-both-signs-20261212/certificate.json) |
| AUS-2 | 同一响应精确生成原点时 $\delta\simeq-0.25601043$。给定任意共同高斯相关 $\rho\in[-1,1]$，都有原 0.10 窗外的 $-0.358$ 竞争态，距离至多 0.23，原严格狭窗成功率至多 40.31508%。 | conditional-model-result | contraction-root-and-equal-support-gaussian-power | [证明和复算](../../raw/writing/pado/20261201-research/response-profile-study/au462-both-signs-20261212/README.md) |

## Competing Interpretations and Limitations

异号两态位于同一原误差矩形，均值本身不同。严格功效上界由另一个与原点态的幅比窗分离的连续对手证得。该响应属于可排除纯 E2 的先前充分条件族。实际共用有序分选权、清洁门和残留未经原分选数据确认。内转换没有参与计算。

## Extracted Pages

[证书、定向回代和原模型边界](../../raw/writing/pado/20261201-research/response-profile-study/au462-both-signs-20261212/README.md)
