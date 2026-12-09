---
type: source
title: "⁸⁰Se 419.1 keV 的级联方向选择与同门单点见证"
title_original: "80Se 419.1-keV intermediate-hit gate selection and shared-response witness"
aliases: [80Se 419.1 four-hit gate, PADO intermediate-hit selection]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Conditional detector response for the 419.1-664.5-1035.2-665.8 keV 80Se cascade"
year: 2026
citation_key: PADOSe419TriggerSelection20261209
raw_file: "raw/writing/pado/20261201-research/se419-trigger-study/manifest.json"
raw_sha256: "cb09d557da3d8b55a4bf4b4a784b074433090fb5bf3ab5de023ec953e51f7a58"
response_alias_file: "raw/writing/pado/20261201-research/se419-trigger-study/response-alias/manifest.json"
response_alias_sha256: "0a35bfd431c8f0077904cfddfa058daa63fcd028213560e20c5af5114cb219bf"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-global-geometry-20261209-source, pado-se419-provenance-20261209-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [80se, pado, gamma-cascade, polarization, identifiability]
---

# ⁸⁰Se 419.1 keV 的级联方向选择与同门单点见证

## Summary

完整级联的两种额外筛选给出可判别差别。如果只留下一个中间光子方向并对另一枚全角取迹，理想点环响应的 \(P\) 严格低于原一倍误差下沿。在同一假设阵列里同时选择两个中间方向时，正门权可以使刊表低负比值精确产生原两项观测。

## Bibliographic Record

2026 年 12 月 9 日，独立子代理用首光子螺旋度和级联角动量效应重新计算。原观测、原角组和能级次序来自 Biswas 刊补第 2–4 页与第 16 页表 I。主会话独立重放固定四光子见证。

## Scope and Reading Depth

原 \(90^\circ\) 偏振、\(157^\circ/90^\circ\) 角比。单中间光子选择证书覆盖原负小比值窗、全部宽度、两门的全部相对方位与五环任意非负权。四光子见证使用符合刊载台数的假设共用布局。没有使用真实运行的探头方位或门权。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PST-1 | 固定终端门及任一个中间方向，对另外一个中间光子作全角迹。对 \([-0.15,-0.02]\)、全取向和原五点环，全部两门方位均有 \(P<0.18\)。 | model-result | direct | `three-continuous.json`，50 个配对配置，200 个有理方位图 |
| PST-2 | 同时择取两枚中间光子，在 \((\delta,s)=(-0.08,0.059)\) 构造共同门权约 \((0.278736,0.721264)\)。\(157^\circ\) 两槽位权约 \((0.729479,0.270521)\)，精确回代 \((P,R)=(0.20,1.21)\)。 | model-result | direct | `witness-input.json`、`witness.json` 的 `combined_P_interval` 与 `simultaneous_R_match` |
| PST-3 | 同一假设布局在 \(\delta\in[-0.0802,-0.0798]\)、\(s\in[0.05895,0.05905]\) 全闭盒都允许选择正门权与槽权复现原单点。权重可随候选态而变。 | model-result | direct | `witness-window.json` 两个 `fixed_157_slot_R_at_common_gate_weight` 区间分别在 1.21 两侧 |
| PST-4 | 保持同一假设点阵、门槽和原两观测，以另外两组正权精确回代 \((\delta,s)=(+0.10,0.090),(-5,0.350)\)。连同负小比分支，三态窗互斥。同一采样律下最差点估计成功率至多 \(1/3\)。 | model-result | direct | `response-alias/small-positive.json`、`response-alias/large-negative.json` 及条件概率说明 |

## Competing Interpretations and Limitations

见证说明多重符合的选样可以在原极角组保留负小比值，实际实验是否形成这种条件分布仍未证实。正权为存在性构造，绝不能当作由原单点测得的门权。公开材料只给二维矩阵口径及部分门谱。原事件触发倍数、允许的中间光子命中、相对效率、门宽与背景扣除都可区分上述竞争解释。

## Extracted Pages

[两项证明及复算](../../raw/writing/pado/20261201-research/se419-trigger-study/README.md) · [三态续报 PDF](../../raw/writing/pado/20261201-research/se419-trigger-study/response-alias/supplement.pdf) · [主研究报告](../../raw/writing/pado/20261201-research/global-geometry-study/report.pdf) · [原始谱线独立证据](pado-se419-provenance-20261209-source.md)
