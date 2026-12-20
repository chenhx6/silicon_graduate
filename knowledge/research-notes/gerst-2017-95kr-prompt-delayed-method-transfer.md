---
type: research-note
title: "Gerst 2017：瞬发—延迟符合与反应道响应对 ⁸²Kr 门谱审计的迁移边界"
aliases: [Gerst 2017 prompt delayed coincidence transfer, 95Kr DALI2 EURICA method boundary]
created: 2026-12-20
updated: 2026-12-20
status: active
reasoning_status: provisional
evidence_sources: [gerst-2017-95kr-thesis]
created_from: "库内完整学位论文方法段核读与 ⁸²Kr TW2/QB2 门谱审计对照"
nuclei: [95Kr, 82Kr]
observables: [prompt-delayed-coincidence, gamma-gamma-coincidence, Doppler-correction, detector-response]
methods: [DALI2, EURICA, Geant4-response, reaction-channel-gating]
tags: [spectroscopy-methods, coincidence, timing, response, 82kr-transfer]
---

# Gerst 2017：瞬发—延迟符合与反应道响应对 ⁸²Kr 门谱审计的迁移边界

## Research Question

Gerst 2017 的 ⁹⁵Kr 瞬发—延迟符合方法，哪些部分能用于约束 ⁸²Kr 的门谱、邻线、共同符合和响应分析？

## Research Trigger

⁸²Kr TW2/QB2 当前缺少逐门净峰、门宽、随机窗、探测器对权重和联合协方差。Gerst 论文提供了完整的反应道分离、时间匹配、背景削弱和响应拟合实例，适合建立方法迁移控制。

## Grounded Evidence

本轮核对 Gerst 2017 本地 65 页原件的实验设置、数据分析和结果主线。原 source 仍保持 `skimmed`，因为第 2 章理论和部分非关键细节未按全文交付标准逐段核完。本研究记录只使用已核对的方法段和结果图表。

### 原实验直接报告

- DALI2 使用 186 个 NaI(Tl) 探测器，覆盖约 (15^circ)–(160^circ)，束流速度约 (0.6c)。相邻晶体执行 add-back，Geant4 给出 500 keV 和 1 MeV 光子的示例峰效率约 35% 和 23%。DALI2 的能量分辨率约为 662 keV 处 9% FWHM、1.33 MeV 处 6% FWHM（PDF pp.25–27、31）。
- MINOS 使用 100 mm 液氢靶和 TPC 重建反应顶点。作者报告的顶点重建分辨率约为 (sigmaapprox2) mm，顶点信息进入 DALI2 的逐事例 Doppler 修正（PDF pp.27–29、31）。
- EURICA 使用 12 个 HPGe cluster，执行晶体 add-back。1333 keV 的 add-back 峰给出约 3.17 keV 能量分辨率和 25.8% 峰到总比示例（PDF pp.29–30）。
- DALI2 与 EURICA 使用不同 DAQ。LUPO 时间戳用于事件匹配，触发逻辑和共同死时间需要先分层处理（PDF pp.37–38）。
- EURICA 背景谱利用植入前时间区间构造，再以植入后 100 ns 起始的时间窗削弱 prompt flash。异能态门选择 113.8 和 81.7 keV 区间，并将匹配事件回填到 DALI2 谱（PDF pp.39–41）。
- 数据首先按三条反应道分别切分，包括 (^{95}mathrm{Kr}(p,p'))、(^{96}mathrm{Kr}(p,pn)) 和 (^{97}mathrm{Rb}(p,2pn))。不同反应道分别生成 DALI2 谱和响应拟合，不能将各道的相对强度直接混成一张总谱（PDF pp.36–37、41–47）。
- DALI2 全谱拟合使用 Geant4 响应分量与双指数本底。作者逐线扫描能量和 (chi^2)，并把低统计、原子本底、峰宽和未分辨伙伴列为限制（PDF pp.48–53）。
- 瞬发 γγ 符合图显示不同反应道的伙伴关系不同。论文明确保留部分可见但未纳入全谱拟合的符合线，说明门谱关系和全谱拟合组件不能相互替代（PDF pp.53–57）。

## Provisional Reasoning

Gerst 的可迁移增量集中在证据组织方式。

1. **先分反应道，再做 γ 响应和门谱分析。** 不同布居路径可以改变相对强度、伙伴线和背景，跨道合并会掩盖真实的门依赖。
2. **时间窗是观测对象的一部分。** 植入前背景、prompt flash、延迟 γ 和 prompt γ 必须分别定义。一个时间窗内的共同出现不能直接当作同一衰变链的证据。
3. **响应函数必须保留。** 低分辨率阵列的峰位、峰宽、连续本底和 add-back 会共同影响相邻线的识别。单个拟合峰的中心不能替代双峰或伙伴关系检验。
4. **门谱和全谱拟合各自有证据边界。** 伙伴线在 γγ 门中出现，可以支持级联候选。某条线未进入全谱拟合组件，说明分析模型范围有限，不自动说明该线不存在。

## Relation to ⁸²Kr TW2/QB2

这篇论文不能提供 ⁸²Kr 的新测量，也不能把 DALI2、EURICA 或 MINOS 的数值标定迁移到 INGA/DSAM。它能直接约束当前审计的记录结构。

- TW2 的 1269.0/1271.1 keV 近邻线需要保存实际门、峰窗、侧窗和逐角净峰，而不是只保留一个 (R_{mathrm{DCO}}) 表值。
- QB2 四条上馈线需要按每条上门分别检查下游 1662.4、1392.8 和 QB1 级联，并保存随机窗和效率校正后的互符合上限。
- 2025 补充材料已经显示部分双门谱把 1269.0+1271.1 放在共同标签中。Gerst 的方法边界支持把这种共同出现记录为门响应风险，同时保留 Table II 的逐线身份。
- QB2 16⁺寿命依赖 GTB、侧馈和 stopping。Gerst 的方法链支持把时间窗、门纯度、响应和背景作为共同 nuisance 记录，不能用一条线形上限替代完整协方差。

## Assumptions

- Gerst 的方法事实只迁移为实验设计和证据分层规则。
- ⁸²Kr 与 ⁹⁵Kr 的阵列、反应、速度、响应和寿命方法保持各自 source lineage。
- 未取得 ⁸²Kr 事件级数据，因此不把 Gerst 的时间窗或响应数值用于 ⁸²Kr 重拟合。

## Competing Explanations

共同门中出现的近邻线可能来自真实级联、峰形重叠、门宽过大、随机符合、响应尾或未建模弱支。不同反应道的相对强度差异可能来自布居选择性、效率、背景和级联混合。Gerst 的论文保留这些边界，不能单独决定某条谱线的结构归属。

## Transfer Conditions

将该方法迁移到 ⁸²Kr 时，需要重新固定反应道、阵列几何、角组、门宽、峰窗、随机窗、效率、时间窗、侧馈模型、stopping 输入和共享协方差。只有这些对象同时绑定到同一数据集，才可以进行联合门谱或线形拟合。

## Failure Conditions

缺少逐角计数、门宽、响应矩阵、随机窗、效率校正或事件级时间戳时，不能把共同出现、未见峰或单一 DCO 比值提升为排他性结构证据。

## Falsification or Reverse Tests

若 ⁸²Kr 的逐门谱显示 1269.0 与 1271.1 在不同门中具有稳定可分离的峰形、独立净峰和不同角响应，则当前邻线混入风险应收窄。若四条 QB2 上馈线的随机校正互符合显著存在，平行馈入的边界需要重建。若同一 1662.4 keV 线在不同上门下给出稳定的共同 sidefeeding profile，16⁺寿命的条件范围可以进一步收窄。

## Open Questions

- ⁸²Kr 1271.1/1269.0 的实际门宽和逐角净峰是否可由作者公开数据恢复？
- QB2 四条上馈线的三重符合随机校正上限能否从原始 cube 取得？
- 1662.4 keV 线形中 stopping、sidefeeding 和上馈门选择的联合协方差能否建立？

## Promotion or Rejection History

2026-12-20：以 Gerst 2017 原件方法段和结果主线建立迁移边界。提升“反应道、时间窗、响应、门谱和全谱拟合分层”的方法知识，保留 ⁸²Kr 物理结论的原有证据边界。
