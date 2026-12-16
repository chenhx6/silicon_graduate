---
type: source
title: "单点 P–ADO 的配对曝光、幅比精度与原门似然"
title_original: "Pair exposure, precision and gate diagnostics for single-point P–ADO"
aliases: [Se same gain distinct pair masks, Pr unique center width bound, Au original spectrum likelihood]
created: 2026-12-13
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Single-point P–ADO paired exposure research continuation, 2026-12-13"
year: 2026
citation_key: PADOPairExposure20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/manifest.json"
raw_sha256: "7733f289a171616918db2c84db317265357c590deb473505e4e260607a0d4be5"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-calibration-frontiers-20261213-source, pado-gain-and-controls-20261213-source, pado-se-sort-provenance-20261213-source, lv-2022-evidence-against-wobbling-135pr, pado-original-transfer-20261213-source]
tags: [pado, mixing-ratio, coverage, se80, pr135, au187, pair-exposure]
---

# 单点 P–ADO 的配对曝光、幅比精度与原门似然

## Summary

实际逐对曝光能影响有号幅比的严格精度。等配对清洁候选把硒的已通过上沿扩展至 1.165。单位增益的两套硒配对模型同时满足原目标点及纯线角比，仍有宽度反例。镨给出已知响应、原点唯一解的同响应重复宽度反证。金的原刊分选图直接限制共同峰形和干净计数似然读法。 [本轮中文报告、稿件与证据清单](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/README.md)

## Bibliographic Record

源实验定位至 Biswas 等 Phys. Lett. B 881, 140929 刊补表 I；Lv 等 Phys. Lett. B 824, 136840 主文图 2 和刊补；Guo 等 Phys. Lett. B 828, 137010 刊补图 1(g–l) 及作者版本。精度证书和曝光模型是本 Wiki 的研究计算。

## Scope and Reading Depth

使用冻结的同线 $P,R_{\mathrm{ADO}}$ 两量反演，保留原读数、角组及工作误差。实际纯多极线仅供验证候选响应。保留完整取向、全局等优分支和纯 E2 极限。68.27% 一维覆盖与原规定宽度分别验收。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PPE-0 | Se 783.5 清洁跨环等配对候选把经过验收的未知增益上沿扩至 1.165。两个原 0.03 标准误和高斯 $\lvert\rho\rvert\le1/32$ 下，于观测前独立按固定权重抽取一张表。所有表在原点均给 $[-1.5636,-1.1039]$。全域覆盖至少 68.272%，完整真均值格逐态严格窄报至少 68.87%。上沿 1.15 时严格窄报至少 69.84%，区间相同。已通过的受限曝光正例与 PPE-3 的宽曝光族量词不同。 | model-result | direct | [并行拟合、覆盖与严格重复复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/se-gain/README.md) |
| PPE-1 | Se 783.5 及 812.8 清洁末级门候选，两线允许各自全同环权时，物理角比双比严格大于 0.306465。计入原边缘和舍入，联合高斯跨线相关任意时单侧 $p\le0.19284$，仅高斯边缘时 $p\le0.37953$。近远臂归一的同环权差分别不超过 5.77 与 3.85 个百分点时，联合高斯单侧上界下降到 0.04991。 | model-result | direct | [同环权重有向证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/se-response/mask-mismatch.json) |
| PPE-2 | 同一跨环逐对权用于 Se 两线时，若每对至少保有名义值的 90%，任意联合依赖的高斯边缘下共同增益模型的单侧 $p\le0.28865$。均匀孔径和阵列角位置是已声明的候选。 | model-result | direct | [共有逐对权证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/se-response/pair-exposure.json) |
| PPE-3 | 单位标量增益、两个正配对响应分别让 $\delta=-1.36,-1.13$ 回代同一个目标原点和纯 E2 角比。在原共同误差律下，覆盖这两个响应的单点规则对 $-1.13$ 真态的原 20% 严格重复最多 31.73%。若保持目标精确原点、纯线真角比在 $[1.59,1.85]$，增益遍历 $[0.975,1.165]$，$-1.13$ 要相容须至少一对曝光不超过 9.1837% 名义值。若以原误差的 1.41 倍矩形作反演，该竞争态仍须某一配对不超过名义值的 38.653%。给定一个确实满足等配对条件的窄候选，先前 $[0.975,1.14]$ 增益带仍有条件可达证书。 | model-result | direct | [同增益与固定幅比全取向复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/se-response/common-weights.json) |
| PPE-6 | Se 宽配对曝光候选若每对保留至少 40% 名义权，纯线真角比在 $[1.59,1.85]$、剩余增益在 $[0.975,1.165]$，原误差矩形给单点 $[-1.51,-1.17]$ 外包，覆盖至少 68.29206%。全部原点等优拟合在 $[-1.37,-1.28]$，最坏双侧宽度 0.23、0.20 均符合原点规定。逐态重复窄报尚未核定。 | model-result | direct | [全域外侧排除](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/se-response/projected-interval.json) · [全部零残差拟合的外侧排除](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/se-response/projected-fits.json) |
| PPE-4 | Pr 813.2 存在满足两倍曝光上限与 726.0 对照的固定模型，原点唯一混合比 $-0.36$，原高斯边缘矩形外包 $[-1.2668,-0.1686]$、覆盖至少 68.29206%。任意共同高斯相关下，含真且直径不超过 0.20 的重复率至多 65.14204%，同步要求落原真值窗时至多 50.43326%。 | model-result | direct | [结式、独立振幅核验和竞争态](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/pr/README.md) |
| PPE-5 | Au 刊图从 313 翼窗到 316+400 合谱，462.01 垂直臂高侧/峰芯比增幅至少 6.7%，400.15 对照比降至 97.6% 以下。按干净无本底计数剖面检验原刊不对称度下端相对上端的似然降幅，462 翼窗严格大于 1.386，376.70 七门谱大于 1.042。过去误差仍使用。 | source-audit and model-result | direct | [展示峰形、统计假设及原件定位](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/au/README.md) |

## Competing Interpretations and Limitations

共同归一的对照检验、固定掩码模型反例、原实验是否采用该模型分别核定。增益独立转用不等同于逐对权已知。原硒角比响应缺逐线有效曝光与净峰。原镨共同窗及 725.5/726.0 的净峰分离未核。金的谱形未分离 462.01、463.04 和 464.68 各自贡献，联合误差不能由显示谱恢复。冻结整数 40 档 4 可达、36 排除，补充半整数 13 可达、27 排除，三核实验及对照 25 条。原 O09 的同观测律仍排除原全套通过。

## Extracted Pages

[Se 刊补表 I](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=16) · [Pr 级联、取向与有序孔径复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/pr/README.md) · [Au 原刊与作者源资产定位](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/au/README.md) · [研究报告和独立稿件](../../raw/writing/pado/20261201-research/response-profile-study/pado-pair-exposure-20261213/README.md)
