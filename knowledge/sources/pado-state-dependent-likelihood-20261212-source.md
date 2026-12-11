---
type: source
title: "P–ADO 同均值竞争态的联合误差信息"
title_original: "Covariance contrast at a fixed P–ADO mean"
aliases: [PADO covariance contrast, O09 correlation discrimination, Se 783.5 sensitivity calibration]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 12 P–ADO state-dependent likelihood replay"
year: 2026
citation_key: PADOStateDependentLikelihood20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/state-dependent-likelihood-20261212/manifest.json"
raw_sha256: "f6d569274ebe3baab48755c9a7a90197952a97adf262d7e1abe6274f1240b7fb"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-composite-belt-20261212-source, pado-se-ordered-gate-trace-20261211-source]
tags: [pado, mixing-ratio, identifiability, covariance, measurement-response]
---

# P–ADO 同均值竞争态的联合误差信息

## Summary

O09 的精确同点在原共同误差律下严格重复至多 31.73%。允许两态在高斯边缘内具有不同相关性时，单点可达到预定严格重复的必要条件是可见观测律总变差至少 0.3654。清洁单臂共享计数在列明范围内仍达不到门槛。两臂共享和精确有理比给出两种两态区分的正例。保留五位小数的合成双读数可超过两态门槛，同一合成算例的两位小数读数缺少足够的解码信息。Se 的 ⁸²Kr 原刊矢量校准曲线给 $Q(783.5\,\mathrm{keV})\simeq0.21916$，宽校准正例仍为条件结论。

## Bibliographic Record

Wiki 的解析计算与原刊复核。物理输入来自 [[pado-composite-belt-20261212-source]]。原始标定表来自 H. Rahaman 等，*Physical Review C* **113**, 014309 (2026)，第 3 页表 I 及图 1(b)，DOI `10.1103/wwpf-ytv4`。Se 的偏振定义、几何及引用关系见 Biswas 等，*Physics Letters B* **881**, 140929 (2026) 刊补第 3–4 页。

## Scope and Reading Depth

本次重放 O09 两原误差档、点角和上一轮半宽 6° 的物理反例。解析推导处理等均值、固定正态边缘下的异相关高斯律，另单独证明固定泊松分流的计数律同一性。Se 回到所引专用 ⁸²Kr 原刊图表，读取坐标、拟合曲线及 8 个标定量。未取得 Se 目标谱线的逐流共享计数或实际校准协方差。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SDL-1 | 两同点态若要在 $c=0.6827$ 逐态覆盖下达到严格重复率 $c$，可见观测的总变差至少为 0.3654。固定高斯边缘的 $\lvert\rho\rvert\le b$ 族中，极端对 $\pm b$ 最可区分，总变差为 $2\arcsin(b)/\pi$。所需 $b$ 至少约 0.542969。 | mathematical-result | analytic-and-directed-replay | [同均值联合高斯的精确门槛](../../raw/writing/pado/20261201-research/response-profile-study/state-dependent-likelihood-20261212/README.md#同均值联合高斯的精确门槛) |
| SDL-2 | 清洁泊松单臂共享且分流固定时，四个计数的联合抽样律在 O09 两同点态完全相同。若分流随态变化，在 $Q\le0.230$、$\max(a,1/a)\le1.03$ 的一阶计数和高斯边缘条件下，6° 两档的严格重复上界分别为 62.11898%（任意 $k>0$）和 67.82714%（$k\ge0.75$）。 | conditional-model-result | analytic-and-finite-aperture-replay | [四档原误差复算](../../raw/writing/pado/20261201-research/response-profile-study/state-dependent-likelihood-20261212/contrast.json) |
| SDL-3 | 假设两角臂都共享且分流状态交换，P10/P20 的两态残差乘积定号成功率可达约 80.51%/70.92%。这是一对观测分布的区分正例，实际逐线响应及全域严格验收尚未获得该证据。 | conditional-model-result | constructive-two-point-example | [两臂分流见证](../../raw/writing/pado/20261201-research/response-profile-study/state-dependent-likelihood-20261212/contrast.json) 的 `hypothetical_two_arm_shared_counts` |
| SDL-4 | Kr 刊版矢量曲线在 783.5 keV 的中心约 0.21916，未加权表格复算约 0.21915。两套回归模型的单侧 84.135% 上限分别约 0.22776（未加权残差估计）和 0.24529（以刊表误差独立加权）。两值描述 Kr 回归均值的不确定度。 | model-comparison | primary-figure-and-table-replay | [Kr 刊版第 3 页](../../raw/papers/gpt/query/20261208-pado-se-response/rahaman-2026-82kr-article.pdf#page=3) 及 [拟合诊断](../../raw/writing/pado/20261201-research/response-profile-study/state-dependent-likelihood-20261212/se-calibration.json) |

| SDL-5 | 采用 P10 的旧合成泊松率，假设完全共享和零共享恰对应两种同点物理态。双读数都保留四位小数时，TV 至多 0.210055。五位小数的计数总数解码给两态正确率至少 70.05605% 与 71.98439%。实际峰面积拟合与共享机制仍需原始记录。 | conditional-model-result | directed-overlap-and-count-decoding | [舍入分辨率证书](../../raw/writing/pado/20261201-research/response-profile-study/state-dependent-likelihood-20261212/rounding-capacity.json) |
| SDL-6 | 两档 O09 可共用一条绝对连续、零相关、正态边缘抽样律，在原冻结全局拟合度量和保全部中心要求下，两档严格重复率同时至多 $2\Phi(-4)=0.00633425\%$。 | mathematical-result | verified-failure-cells-and-explicit-copula | [独立审查与回放](../../raw/writing/pado/20261201-research/response-profile-study/state-dependent-likelihood-20261212/agent-review-results.json) 的 `common_zero_correlation_copula` |

## Competing Interpretations and Limitations

等均值与等边缘方差并不排除非高斯依赖含有更强辨识信息。原报告所见的舍入会进一步丢失信息。标定比例和清洁计数范围是具体机制的检验条件。背景扣除、重复填充、分组间共享及目标光子识别均可改变误差律，也可改变前向均值。三核仍需原有序事件与同门曝光验证。现有 Se 的定量区间来自名义响应，保持所有原误差。原 40 档的严格判定维持 4 档可达、36 档排除。

## Extracted Pages

[推导、范围和复算说明](../../raw/writing/pado/20261201-research/response-profile-study/state-dependent-likelihood-20261212/README.md) · [矢量图](../../raw/writing/pado/20261201-research/response-profile-study/state-dependent-likelihood-20261212/likelihood-contrast.pdf) · [计算与原件清单](../../raw/writing/pado/20261201-research/response-profile-study/state-dependent-likelihood-20261212/manifest.json)
