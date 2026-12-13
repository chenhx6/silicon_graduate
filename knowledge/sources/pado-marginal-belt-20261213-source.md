---
type: source
title: "两条高斯边缘下的单点 P–ADO 硒宽度及原 O09 限制"
title_original: "Single-point P–ADO inversion with Gaussian marginals and arbitrary dependence"
aliases: [Se 98-cell marginal belt, PADO transport coverage, O09 moment law]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Single-point P–ADO marginal transport and original-input precision, 2026-12-13"
year: 2026
citation_key: PADOMarginalBelt20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/manifest.json"
raw_sha256: "18b674f3ab98b730c8ca4847697873986ec4ef8c16bd3499005a0c0e512517f7"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-directional-width-20261213-source, pado-directional-marginals-20261213-source, pado-se-original-sort-audit-20261212-source, pado-frozen-alias-replay-20261210-source]
tags: [pado, se80, Gaussian-marginals, confidence-coverage, strict-repeat]
---

# 两条高斯边缘下的单点 P–ADO 硒宽度及原 O09 限制

## Summary

在给定候选响应下，固定确定性格表从 Se-80 783.5 keV 的原读数给有号区间。冻结规则在任意高斯边缘联合依赖下过覆盖与严格宽度，并可验证两条固定非高斯计数边缘。O09 的正负同点仍排除原全套通过。 [中文报告、作者稿及源码](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/README.md)

## Bibliographic Record

Biswas 等，《Physics Letters B》881, 140929 (2026)，主文 Fig. 1 和 PDF 第 5 页，刊补第 3–4 页式 (2)–(6)、第 5 页的寿命和第 16 页 Table I。原 O09 的观测和误差来自冻结注入台账。98 格反演、计数形状和严格精度界是本研究计算。 [原刊补 Table I](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=16)

## Scope and Reading Depth

使用同一跃迁原两量、角组及工作误差。遍历完整离散高斯取向和有号幅比，保留全局拟合和纯 E2。逐条复核原 Se 刊补、冻结注入、报告格全域图像和概率界。纯线及寿命仅用于检验响应资格。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PMB-1 | Se 783.5 原 $(0.18,0.46)$，两标准误 0.03。在所列候选响应内，原点报 $[-1.430,-1.265]$，代表精确根 $-1.330$，到两端宽 0.100、0.065。原点闭格的全部等优解在 $[-1.385,-1.302]$。任意原高斯边缘耦合下，覆盖至少 68.2723445%，原真均值整格严格重复至少 72.3553%。 | model-result | directed transport, whole-grid fit and independent replay | [98 格、响应条件和覆盖](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-belt/README.md) |
| PMB-2 | 在正向均值和原标准误定义的高斯基准下，两条累计分布偏离上限各为 0.002 时，覆盖仍至少 68.27%，严格窄报至少 71.5553%。用偏振 0.003、角比 0.011 的容差时，严格率至少 69.5553%。仿射矩匹配的清洁计数原型满足后两界，两个 CDF 距离有向上界为 0.00266442、0.01050443。 | model-result | directed discrete probabilities and marginal transport | [计数及形状证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-belt/counts/README.md) |
| PMB-3 | 112 格、104 格旧表分别有漏盖至少 32.572438%、32.572455% 的精确高斯边缘零协方差反例。闭观测格全保根虽允许任意报告及随机化，真均值格的最坏严格重复率至多 89.423279%。限两态共用同一加性律时另有 90.494171% 的上界。 | model-result | explicit joint distributions with zero covariance and finite bounds | [独立复验及上界](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-review/README.md) |
| PMB-4 | 精确高斯边缘下，格外追加按原误差 4.4 倍的矩形全取向投影，并保留全部全局拟合，覆盖至少 68.2701795%。格外模拟读数 $(0.14,0.39)$ 得有限有号外包 $[-2.25,-0.94]$。 | model-result | tail bound and directed global projection | [格外原误差复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-belt/fallback/README.md) |
| PMB-5 | 原刊寿命、逐对停止时间至多 4.70 ps、静止峰全接收条件下，783.5/812.8 的在飞末级光子比例至多约 18.30%、5.12%。仅有两窗多普勒失收且增益至多 1.165 时，候选纯线角比低于 1.574。共享掩码且资格角比至少 1.59，还要求至少一对曝光至多约 79.18% 名义值。 | model-result | original lifetime locators and independent acceptance calculation | [原件和候选模型](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-terminal/README.md) |
| PMB-6 | O09 的 $+5$ 与约 $-0.464358$ 精确同点。在规则可见输入同律时，原 $[4,6]$ 窄窗的严格成功率至多 31.73%。仅给原矩时，独立对称连续误差的见证使原度量两档最坏严格率为零。任意正定二次度量的另证给 P10 为零、P20 至多 2.213623%。 | model-result | exact inverse and independent moment-matched adversaries | [原共同律及两种度量回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/o09/README.md) |
| PMB-7 | 只固定两项原前两矩时，联合残差圆盘的全域覆盖至少 68.27975%。同一候选响应下原点得 $[-1.68,-1.075]$，对应 E2 强度份额 53.61%–73.84%。整集支持负号且 E2 占优，仍超出原规定严格宽度。 | model-result | second-moment probability bound and directed full-domain projection | [两点外侧排除](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-belt/moment-projection/README.md) |

## Competing Interpretations and Limitations

Se 候选使用洁净 665.8 keV 末级门、固定偏振核及 $3^\circ$ 半孔径。角比跨环有序对至少保有 40% 原名义曝光，剩余增益遍历 $[0.975,1.165]$，共掩码的纯线真角比取资格 $[1.59,1.85]$。名义资格、数学证书及原实际分选是不同证据。原刊 665.8 明示在展示谱，实际运行配对、分析峰区、共同掩码和真实误差律仍未核。原纯线刊值不能确定其真角比在资格窗内。真均值格也不能从一次观测落格推定。概率结论对已冻结的规则有效。

原 40 个整数档有 4 可达、36 排除，补充半整数 40 档有 13 可达、27 排除。三核 25 条覆盖 14 条名义反演、10 条纯控制和 1 条偏振缺测。整套严格目标尚未通过。论文稿按条件方法与信息上限撰写。

## Extracted Pages

[Se 刊补式 (2) 与偏振响应](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=3) · [原寿命](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=5) · [表 I 的实测两数](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=16) · [逐项台账、报告和稿件](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/README.md)
