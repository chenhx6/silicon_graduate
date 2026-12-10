---
type: source
title: "¹⁸⁷Au 有限上游取向的真门响应、同高斯边缘和配对权"
title_original: "Au-187 finite upstream alignment, common target Gaussian marginal, and gate weights"
aliases: [Au finite coincidence alignment, Au same Gaussian target marginal]
created: 2026-12-10
updated: 2026-12-10
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Guo original Au gated measurements and independently checked finite-alignment cascade response"
year: 2026
citation_key: PADOAuFiniteGate20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/au-finite-20261210/manifest.json"
raw_sha256: "1efd52fadb73aba1d4a6464d8036f3eb34ef8082f8d05885c02d03b085cf1cdb"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [guo-2022-low-spin-wobbling-187au, pado-au-opening-bound-20261210-source, pado-suite-response-update-20261210-source]
tags: [pado, mixing-ratio, detector-response, coincidence, au187]
---

# ¹⁸⁷Au 有限上游取向的真门响应、同高斯边缘和配对权

## Summary

固定 Au 376、462 两条线各自原 $P,R$、原误差和 $154^\circ/90^\circ$ 角组。在假设 316.5 keV 清洁上游真门、有限取向和允许的正权模型中，两条线各有相隔超过 0.20 的同点幅值。加入不进入该门的正布居旁馈，可以同时保持两套竞争态的未选门目标母态是完全相同的离散高斯。上游宽度、未选门目标宽度和条件母态各自不同。

## Bibliographic Record

本课题的有限真门计算归档。Guo 等，Phys. Lett. B 828, 137010 (2022)，图 3 和补充图 1 提供两线原输入。

## Scope and Reading Depth

核查假设 316.5 keV 清洁路径、原极角、同宽度和旁馈布居的正权回代，并计算可区分条件权的逐门控制预测。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| AFG-1 | 316.5 keV 清洁门和 $s_{316}\simeq0.04137535$ 下，376 的 $-0.13,-0.35$、462 的 $-0.15,-0.36$ 分别严格正权回代相同原点。两套权可配合各自相同的未选门目标高斯。 | model-result | direct | `same-marginal.json`，`cases` |
| AFG-2 | 316 清洁门条件下，Au 376 原中心的幅值必要范围为 $(-0.43,0)$。Au 462 用曝光权的条件门响应有进入原误差矩形的纯 E2 点。 | model-result | direct | `376-316-center-bound.json`，`witnesses-exposure.json` |
| AFG-3 | 相同 $25/2^+$ 入口和纯拉伸路径下，376 的 400、316、319 门以及 462 的 400、316 门各自给相同的未归一母态。弱取向 $s_0\ge1.36$ 可排除 376 的原误差盒。 | model-result | direct | `review.md` 的等阶门推导，`common-path.json` |
| AFG-4 | 在原 $26^\circ$ 伴随门子样本、316 真门及两套固定目标候选中，376 的 $-0.13$ 要求 $R_{26}\ge0.49869$，$-0.35$ 要求 $P_{26}\ge-0.04988$。 | model-result | direct | `sort_sensitivity.json`，`sort_response_template.md` |

## Competing Interpretations and Limitations

同点见证使用不同配对权，适用于实际响应未识别的条件类。它不认证已知且相同的固定响应仍有这对同点。旁馈矩阵是相容构造，尚无本次测量的份额。纯拉伸条件门、组间尺度、额外能门及邻峰均需核对原分选。26° 子样本是用于验证门响应的条件诊断，未代入原全角入口。

## Extracted Pages

[区间正权回代、同路径与分选诊断](../../raw/writing/pado/20261201-research/response-profile-study/au-finite-20261210/README.md)
