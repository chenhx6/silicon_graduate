---
type: research-note
title: "Digital INGA 装置响应向 ⁸²Kr TW2/QB2 的迁移边界"
aliases: [82Kr digital INGA response transfer, TW2 QB2 response boundary]
created: "2026-12-20"
updated: "2026-12-20"
status: active
reasoning_status: provisional
evidence_sources: [palit-2025-digital-inga, palit-2012-digital-inga-daq, saha-2016-inga-geant4-response, palit-raut-2024-inga-lifetime-review, rajbanshi-2025-82kr-two-neutron-wobbling, rajbanshi-2024-82kr-antimagnetic-rotation]
created_from: "targeted reread of an unlearned Digital INGA review in the local archive"
promotion_target: kr82-critical-point-antimagnetic-rotation-and-wobbling
nuclei: [82Kr]
observables: [DCO, IPDCO, energy-resolution, efficiency, coincidence, DSAM]
tags: [82kr, digital-inga, response, tw2, qb2, dsam, dco]
---

# Digital INGA 参数怎样改变 TW2/QB2 的下一步检验？

## Grounded Evidence

直接证据来自 [[palit-2025-digital-inga]] 的 PDF pp.2–3、7–10，装置级参数和 ⁸²Kr 反应列均回到该原件定位。TW2/QB2 的具体能量、门条件和寿命边界来自 [[rajbanshi-2025-82kr-two-neutron-wobbling]] 与 [[rajbanshi-2024-82kr-antimagnetic-rotation]]。

## Research Trigger

TW2 的 1269.0/1271.1 keV 两线相差约 2.1 keV，QB2 的 1662.4 keV 寿命又依赖同一 INGA 的门谱、线形和侧馈响应。库内原先只有 2024/2025 论文的具体结果，缺少同台装置级参数的独立方法来源。

## New evidence

Digital INGA 2025 综述直接给出 24 台 Clover、25 cm 探测器距离、约 5%（1 MeV）总峰效率、约 2.2 keV 源谱分辨率和约 2.4 keV 典型在束分辨率，并说明 96 通道数字 DAQ 通过时间戳和 MARCoS 构建符合事件，Geant4 响应包含精确几何和周围材料。该文还列出 9Be+76Ge 约 31 MeV 的 82Kr 融合蒸发道，并概述 RDCO、IPDCO 与 DSAM 的方法范围。

本轮又完成两篇同台原始方法论文的定向回读。[[palit-2012-digital-inga-daq]] 直接给出 48-bit、100 MHz 时间戳、MARCOS 事件构建、prompt/random/delayed 时间差、BGO veto、add-back 和 multiplicity 触发。[[saha-2016-inga-geant4-response]] 直接给出 Geant4 4.10.01 的完整 24 台阵列几何，包含 BGO、靶室、束流管、铁支架和钨准直器，并将 cross-talk、角分布修正、效率、peak-to-total 和能量分辨率纳入响应验证。

[[palit-raut-2024-inga-lifetime-review]] 进一步确认 48-bit 时间戳与 16-bit CFD 的寿命关联、50 ps–2 μs 的快时序范围、几十 fs–几 ps 的 DSAM 范围，以及 ⁸²Kr 低自旋寿命分析使用 TRIM 轨迹、SRIM stopping powers 和 Doppler 线形最小二乘拟合。该设施级综述没有提供 2024/2025 运行的逐门输入或联合协方差。

## Provisional Reasoning

同台装置的典型在束分辨率与 1269/1271 keV 线间距同量级，因此邻线混合应进入 TW2 的竞争解释和响应模型。该结论是条件性方法迁移推断，不是对本次采集局部峰形的测量。

## Assumptions

- 2025 综述中的典型在束分辨率适用于同一类 Digital INGA 几何的数量级比较。
- 1269/1271 keV 两线的能量间隔取补充材料 Table II 的中心值，约 2.1 keV。
- 不把装置级效率、分辨率和时间戳结构替代 ⁸²Kr 这次采集的实际响应输入。

## Competing Explanations

邻线共同响应可能来自真实双峰在有限分辨率下的峰尾混合、Doppler 展宽、门投影叠加或 add-back/本底处理。也保留两条线在特定门条件下可以被可靠分离的解释。

## Belief revision

此前对 1269/1271 keV 的判断是“邻线混入风险存在，但公开材料没有装置分辨率参照”。现在有同台装置的典型在束分辨率参照后，邻线间距与分辨率同量级这一条件得到直接方法支持。判断提升为：

> 局部投影中出现共同响应或部分峰混合是与装置性能相容的竞争解释，必须用这次采集的实际峰形和响应协方差检验。

这个修正不改变两条线在 Table II 中仍是不同跃迁的直接事实，也不提供 1271.1 的混入比例、偏振或混合比。

## Consequence for TW2

下一项最小检验应同时使用 1269.0 和 1271.1 的局部谱，拟合两个峰、连续本底、Doppler/非高斯尾和门依赖峰面积，并把 2.4 keV 只作为装置级先验尺度。不能用它固定峰宽或直接分配面积。1271.1 的 DCO 双根仍须在实际门响应下共同剖面化。

## Consequence for QB2

QB2 的四条上馈线不能只按能量和共同下游符合解释。数字 DAQ 的时间差事件构建和 Geant4 几何响应提示需要逐线保留时间门、随机窗、Clover 接受度、效率和共同线形参数。16⁺寿命的联合分析还必须把 sidefeeding、stopping power 和 GTT/GTB 选择一起剖面化。

两篇原始方法论文进一步收紧了这条合同。不同 add-back、BGO veto 和 Compton-suppressed 模式不能自动共享同一个效率或本底模板。1662.4 keV 的五角度线形必须保留靶室、束流管、支架和准直器造成的散射响应，以及时间差事件构建对门谱样本的选择作用。

## Counter-evidence and limits

- 综述的 2.4 keV 是典型在束分辨率，未必等于 1269/1271 keV 这次采集的局部 FWHM。
- ⁸²Kr 论文的局部峰可能使用了不同 Doppler 条件、门宽或 add-back 选择。
- 综述没有提供事件级数据、MARCoS 时间窗、Geant4 输入卡或逐门协方差。
- 因此该 source 只能改变可行性边界，不能完成 TW2 选根或 QB2 16⁺寿命重拟合。

## Transfer Conditions

只有在实际 ⁸²Kr 采集的峰形、门宽、角度、add-back 选择和能量校准与 Digital INGA 方法链相容时，才能使用该综述作为响应先验。典型装置数字不能跨采集直接当作观测误差。

## Failure Conditions

若局部谱的实际 FWHM 显著小于线间距，或双峰拟合在所有门条件下稳定分离，则邻线混合只能保留为低权重替代解释。若实际响应、门窗或随机窗未知，则不能计算混入比例或联合似然。

## Falsification or Reverse Tests

用同一采集的 1269/1271 keV 局部谱，在多个上下游门和角度中拟合共享峰位校准、峰宽、尾部和两峰面积。若两峰面积在共同响应和随机窗 nuisance profile 下稳定，且 1271.1 的 DCO 不随门改变，邻线混入解释被削弱。若两峰面积强烈依赖门或角度，响应混合解释得到支持。

## Reproducibility

脚本 [kr82_digital_inga_resolution_boundary.py](../../system/scripts/kr82_digital_inga_resolution_boundary.py) 使用 Digital INGA 综述的典型在束 FWHM 2.4 keV、Saha 2016 的 σ(E)=E^{1/2}/27.7 分辨率模型和 1269.0/1271.1 keV 的中心间隔，计算间距/FWHM 比以及等宽高斯重叠的条件性代理。回执为 [20261220-kr82-digital-inga-resolution-boundary.json](../../outputs/l4/20261220-kr82-digital-inga-resolution-boundary.json)。参考 FWHM 下间距/FWHM 为 0.875，等宽高斯重叠代理约 0.346。Saha 模型在 1270 keV 给出条件性 FWHM 约 3.03 keV，重叠代理约 0.514。该数值不是混入比例，不能替代实际峰形拟合或本次运行的局部响应。

## Next action

优先检查作者公开补充材料、同批 INGA 方法论文和可用的 response/DAQ 输入。若没有事件级数据，至少建立一个使用实际局部峰形、门条件和典型分辨率先验的 readiness contract，避免把装置典型值当成 ⁸²Kr 观测误差。

## Open Questions

1. 1269/1271 keV 在实际 ⁸²Kr 采集中的局部 FWHM、峰尾和门依赖面积。
2. QB2 四条高能线的逐门事件数、随机窗和共同侧馈协方差。
3. MARCoS 时间门和 Digital INGA Geant4 输入是否公开。

4. 2024/2025 ⁸²Kr 运行实际采用的 add-back、BGO veto、准直器和 MARCoS 时间窗是否与 2012/2016 方法论文一致。

## Promotion or Rejection History

2026-12-20，建立为 `active` 方法迁移研究页。新综述提升了邻线混合的可行性边界，但未改变 TW2 选根和 QB2 寿命的未裁决状态。
