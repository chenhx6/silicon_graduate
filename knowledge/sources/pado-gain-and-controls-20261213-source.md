---
type: source
title: "单点 P–ADO 的受限增益确定性正例、纯线对照和原矩界"
title_original: "Deterministic gain-band inference, pure-line control tests and original moment limits in single-point P–ADO"
aliases: [Se gain-band inference, Se pure 812.8 control, Pr 813.2 same-mask control, PADO original moment limits]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Original single-point P–ADO gain and control analysis, 2026-12-13"
year: 2026
citation_key: PADOGainControls20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-gain-and-controls-20261213/manifest.json"
raw_sha256: "b060065d581364700ce6658dad2e037bb9d3100a44ae5c694b7803c8b7bbde9e"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-original-transfer-20261213-source, pado-se-sort-provenance-20261213-source, pado-se-full-bin-20261213-source]
tags: [pado, se80, pr135, coverage, mixing, original-injections]
---

# 单点 P–ADO 的受限增益确定性正例、纯线对照和原矩界

## Summary

原 Se 783.5 观测在声明的洁净响应族达到允许角比增益及相关变化的严格定量，另用 Se 纯线检验该族能否用于真实实验。Pr 813.2 的新共掩码纯线候选保留原误差下的无界幅比尾，原注入矩证书包括两个角组的 16 个大幅比档。 [报告、稿件及证据](../../raw/writing/pado/20261201-research/response-profile-study/pado-gain-and-controls-20261213/README.md)

## Bibliographic Record

Wiki 原单点 P–ADO 课题，2026 年 12 月 13 日增益与对照检验。原 Se 光谱及纯 E2 由 Biswas 等《Physics Letters B》881, 140929 (2026) 主文和刊补定位。Pr 原能级及 726.0 对照由 Lv 等《Physics Letters B》824, 136840 (2022) 主文和刊补定位。

## Scope and Reading Depth

读原题、原输入 40 档及补充台账。用原读数舍入格的响应全域和联合误差复算增益，核 Se 原刊门谱及其对照、Pr 有序曝光反例，核 16 个原大幅比档的矩等式和拟合比较。三核 25 行仍用各自来源。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PGC-1 | Se 原两读数、两个 0.03 标准误及全域取向下，洁净全其它 Clover 偏振、跨环角比候选允许未知增益 $[0.98,1]$ 及逐态 $\lvert\rho\rvert\le1/16$。140 格确定性表给原读数的 68.27% 区间 $[-1.5768,-1.1034]$，全域覆盖至少 68.272%，完整真均值格严格报告功效至少 69.02785%。代表拟合 $-1.340017$，闭观测格保全部拟合。 | model-result | directed probability, physical fit replay and original errors | [增益与拟合校验](../../raw/writing/pado/20261201-research/response-profile-study/pado-gain-and-controls-20261213/gain/README.md) |
| PGC-2 | Se 原 812.8 纯 E2 控制的刊值 $1.72(13)$。若干净 665.8 分析门和等对权实际共享，任意规则均匀环方位配置且 $g\leq1$ 的候选控制比至多 1.254105，无法达到其二误差下沿。原谱只核共有显示门，实际分析门未核。 | source-audit and model-result | two primary figures and directed pure angular correlation | [Se 控制线](../../raw/writing/pado/20261201-research/response-profile-study/pado-gain-and-controls-20261213/se-controls/README.md) |
| PGC-3 | Pr 813.2 的候选固定正矩阵，清洁 796.4 首发、目标与 726.0 纯线共用同一掩码和取向，在原中心约 $-0.36$ 且精确控制 $R_{726}=1.31$ 时，原两项误差仍保留纯 E2 和正负全尾 $\lvert\delta\rvert\ge10^4$。需要 75.5°–133.6° 有序块的近反向集中约 99.54%。 | model-result | directed finite aperture and shared-control inverse | [Pr 共享掩码检验](../../raw/writing/pado/20261201-research/response-profile-study/pado-gain-and-controls-20261213/pr/README.md) |
| PGC-4 | 固定原拟合度量并允许原均值、方差和相关匹配但不固定分布，16 个 $\lvert\delta_0\rvert=5,10$ 原注入档在每个相关都有共同的失败抽样律，严格报告上界至多 61.03020%，零相关共同律至多 26.44522%。原高斯台账无变化。 | mathematical-result | directed forbidden boxes and exact mixtures with stipulated moments | [原注入矩界](../../raw/writing/pado/20261201-research/response-profile-study/pado-gain-and-controls-20261213/injections/proof.md) |
| PGC-5 | Se 同一物理候选扩大至角比增益 $[0.975,1]$。加密拟合及 Hermite 复算后，145 格规则对高斯 $\lvert\rho\rvert\leq1/32$ 的全域覆盖和完整格严格功效分别至少为 68.272% 和 68.29714720%。原点确定报 $[-1.584,-1.1002]$，另一格采用冻结随机化。 | model-result | widened-band fit replay with matched joint coverage and power | [更宽增益带追加证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-gain-and-controls-20261213/gain/README.md) |

## Competing Interpretations and Limitations

Se 受限增益正例、同纯线候选的排斥不合并为原实验事实。正例不验证实际同环接受或协方差。Pr 的区间尾来自一个可回代的固定响应，不能从公开图直接推定其 99.54% 曝光集中。原定量验收仍有 36 个整数档排除及显式异号同律反例。

## Extracted Pages

[Se 正文 Fig. 1](../../raw/papers/gpt/query/20261119-pdm-delta-broad/10.1016_j.physletb.2026.140929.pdf#page=2) · [Se 刊补纯线](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=16) · [本轮图文报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-gain-and-controls-20261213/report.pdf)
