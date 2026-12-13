---
type: source
title: "Se 783.5 keV 同环康普顿伴随与实际分选证据"
title_original: "Same-ring Compton companions and the original 80Se 783.5-keV sort"
aliases: [Se Compton companion mask, Se same-ring weighting]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Se ordered Compton-pair sensitivity and public acquisition audit, 2026-12-13"
year: 2026
citation_key: PADOSeComptonMask20261213
raw_file: "raw/papers/gpt/query/20261213-pado-se-compton-mask/manifest.json"
raw_sha256: "ba075234ab2e9a6e77da3522d2721a326b8c072b30b47587af6b144b64c7fcb7"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-gate-retention-20261213-source, pado-mean-neighborhood-20261213-source]
tags: [pado, se80, compton-polarimetry, gate-response]
---

# Se 783.5 keV 同环康普顿伴随与实际分选证据

## Summary

只改变偏振矩阵接收同环不同 Clover 伴随的权重，即可改变原点的精确幅比。刊补给原康普顿矩阵使用其它探测器，实际逐线门和同环权重仍未从公开数据核定。 [实验来源、数值与复算](../../raw/papers/gpt/query/20261213-pado-se-compton-mask/README.md)

## Bibliographic Record

本 Wiki 的 Se 同环伴随响应复算及公开资料审计，2026 年 12 月 13 日。原实验 Biswas 等《Physics Letters B》881，140929。探测器布局和时间戳资料采用 Palit 等的 2025 年设备原作及同次采集的 Se、Kr 原刊。

## Scope and Reading Depth

核原刊 Table 1 与数据可用声明，刊补 §I–II、式 (2)–(6) 和 Table I。核同次反应条件、装置文献、公开组网页和目标数据路由。响应计算用原主环与候选槽位、同窗和有限孔径，另以旋转矩阵重放。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SCM-1 | 保持原两角比臂及三门有效保留，名义点角的相对同环权 0、0.5、1 给原点精确幅比 $-1.99752,-1.53783,-1.33296$，另核 $3^\circ$ 半孔径的三态。共同误差律下覆盖零权和半权时，两态严格窄报上界各为 31.73%。 | model-result | directed interval roots and independent spin amplitudes | [数值原件](../../raw/papers/gpt/query/20261213-pado-se-compton-mask/near-results.json) |
| SCM-2 | 候选族中同环约占校正偏振分母的 16.6% 时跨零权态的 20% 窗。占约 13% 的窗外有限误差对手将零权态严格窄报上界压到 58.33% 以下。只约束偏振度变化时，同环分数 2.48% 足以将原中心的偏振偏差控制在 0.03。 | model-result | mean displacement and Gaussian power bound | [同环分母和直接检验](../../raw/papers/gpt/query/20261213-pado-se-compton-mask/README.md) |
| SCM-3 | 公开索引和装置原件确认了方法、装置及两项数据来源。Se 刊补引用的约 $2.1\times10^9$ 和同批 Kr 文中约 $2.6\times10^9$ 的事件数必须核对计数单位，Kr 文将前者写作 Kr 子集。原目标的事件筛选、配对权及协方差仍缺。 | source-audit | original instrument and published event scope | [来源和访问回执](../../raw/papers/gpt/query/20261213-pado-se-compton-mask/manifest.json) |
| SCM-4 | 偏振对全部其它 Clover 等权、角比跨环配对和 $3^\circ$ 半孔径的清洁候选，原点的代表精确拟合约 $-1.34002$，原两位小数及 $\lvert\rho\rvert\leq1/128$ 下原点置信外包 $[-1.607,-1.125]$，全域覆盖至少 68.92733%。原闭观测格逐点有零残差解，外包保留全部全局拟合。 | model-result | exact-fibre enclosure and phase-uniform Gaussian projection | [三种固定候选证书](../../raw/papers/gpt/query/20261213-pado-se-compton-mask/fixed-all/README.md) |

## Competing Interpretations and Limitations

同环权与选择后各门净峰有关，证书使用洁净有序配对和候选方位角。保留实际同环权、原峰阵列、去重规则和联合误差是将此项转为实测混合比的依据。三组名义幅比只用于显式的同输入反证。公开下载路由的访问结果与目标数据真实存在范围分开。

## Extracted Pages

[Se 原刊 PDF 第 4 页](../../raw/papers/gpt/query/20261119-pdm-delta-broad/10.1016_j.physletb.2026.140929.pdf#page=4) · [刊补 PDF 第 3 页](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=3) · [同批 Se 装置和伴随角](../../raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2021-79se-article.pdf#page=3)
