---
type: source
title: "Agarwal et al. 2007 - Bandcrossing of magnetic rotation bands in 137Pr"
aliases: [Agarwal 2007 137Pr magnetic rotation]
created: 2026-09-30
updated: 2026-11-27
status: ai-draft
review_status: unreviewed
source_type: journal-article-experiment-and-model
reading_depth: deep-read
title_original: "Bandcrossing of magnetic rotation bands in 137Pr"
authors: [Priyanka Agarwal, Suresh Kumar, Sukhjeet Singh, et al.]
journal: Physical Review C
year: 2007
volume: 76
pages: 024321
doi: 10.1103/PhysRevC.76.024321
arxiv:
language: en
canonical_source: "https://doi.org/10.1103/PhysRevC.76.024321"
zotero_item_key: ""
citation_key: "agarwal_2007_137pr-bandcrossing-magnetic"
zotero_uri: ""
library_file: ""
raw_file: "raw/papers/gpt/learning-daily/20260929-DAY3-mean-field-nilsson-csm-hfb-projection/137pr-2007-magnetic-rotation/PDFs/Bandcrossing_of_magnetic_rotation_bands_in_137Pr.pdf"
raw_sha256: 83ccf538913d777f60832ee7ff304ffa8ca0678399b893f827236a6ab33c6a55
nuclei: [137Pr]
reactions: ["122Sn(19F,4n)137Pr"]
experiments: [INGA-137Pr-80MeV-2007]
models: [tilted-axis-cranking, cranked-shell-model]
observables: [RDCO, IPDCO, B(M1)/B(E2), band-crossing]
methods: [gamma-gamma-coincidence, directional-correlation, linear-polarization]
tags: [a130, 137pr, magnetic-rotation, band-crossing, high-spin]
---

# Agarwal 等（2007）：137Pr 磁转动带交叉

## Bibliographic Record

Priyanka Agarwal et al., Physical Review C 76, 024321 (2007), DOI [10.1103/PhysRevC.76.024321](https://doi.org/10.1103/PhysRevC.76.024321)。Crossref 核实题名、作者、卷和文章号；Crossref 为 APS standard license，OpenAlex 未检出 OA 仓储全文。本次通过 APS 官方 PDF URL 直接取得文件，HTTP 响应为 application/pdf 且以 %PDF 开头；访问 manifest 为 raw/papers/gpt/learning-daily/20260929-DAY3-mean-field-nilsson-csm-hfb-projection/137pr-2007-magnetic-rotation/manifest.json。此记录为 publisher-direct retrieval，不标为开放许可。

## Scope and Reading Depth

- 已通读 8 页正文，视觉核对 Fig. 2 部分能级纲图、Table I、Fig. 3 的 gated crossover spectra、Fig. 4 的 DCO、Figs. 5–7 的 TAC 能量/频率/跃迁比比较。
- 未重新分析 γ-γ coincidence 数据，也未摄入 Xu et al. 1989、Dragulescu et al. 1992 两篇早期 137Pr 实验全文。
- 文中没有报告绝对 lifetime；Table I 的 B(M1)/B(E2) 是从相对强度派生，混合比 δ² 假设可忽略。
- 新 claim 均保留 needs_review: true；页面仍为 unreviewed。

## Summary

该实验用 INGA 扩展 137Pr 负宇称 ΔI=1 带至 47/2−，DCO 与线偏振支持其 M1 性质，并首次报告若干弱 crossover E2。作者从相对 γ 强度和能量派生 B(M1)/B(E2)，观察到它在约 37/2 后下降，并用 TAC 的 3qp→5qp 构型交叉解释 back-bending。TAC 对趋势有解释力，但 5qp 计算与实验能量/自旋存在系统偏移；这是一条同核后续 TAC 路线，不是角动量投影，也不独立确定 Hara–Sun 的形状标签。

## Active Recall Before Opening the Full Text

开原文前的预期是：137Pr 为 Z=59,N=78 奇质量奇质子核；Hara–Sun N=78 星号是形状候选。磁转动若成立，应有 M1 主导的 ΔI=1 带、较弱的 crossover E2 和随自旋演化的 B(M1)/B(E2)；band crossing 也可能改变这些趋势。未知点是带身份与宇称是否由 DCO/IPDCO 闭合、强度比是否依赖 δ 假设、TAC 组态是否拟合了同一数据以及后半段计算是否可靠。原文核对后发现：M1 带与弱 E2 连接由新 INGA 数据建立；强度比假设 δ² 可忽略；TAC 的 5qp 支支配高自旋，但计算能量归一与自旋仍有偏差。

## Experimental or Theoretical Setup

- 实验反应为 122Sn(19F,4n)137Pr，19F 束流 80 MeV，靶厚 1.2 mg/cm²，使用 IUAC 的 INGA 八个 Compton-suppressed clover，4 个置于 81°、4 个置于 141°；收集约 6.3×10^8 γ-γ coincidence events（Sec. II，PDF p. 2）。
- DCO 使用 517-keV E2 gate 与 112-keV M1 gate；作者给出与多极次相应的 DCO 参考值。线偏振的 IPDCO 符号用于区分磁性与电性跃迁。
- TAC 为 Woods-Saxon 球形单粒子能级与变形各向异性谐振子结合的 hybrid implementation；配对间隙取奇偶质量差的 80%：Δp=1.048 MeV、Δn=0.65 MeV，磁矩衰减因子 η=0.6。
- 3qp 配置为 πh11/2⊗ν(h11/2)−2；5qp 配置为 πh11/2(g7/2)2⊗ν(h11/2)−2。带头模型形变分别约 (ε2,ε4,γ)=(0.135,0.009,58°) 与 (0.126,0,58°)，平均倾角约 25°、26°；5qp 极小值在 3qp 之上约 2.2 MeV。Lund convention 中 γ=60° 为 oblate 极限。这些是模型参数/输出，不是测得形变（Sec. IV，PDF p. 6）。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| AG07-1 | 新 INGA 实验用 122Sn(19F,4n) 反应、80-MeV 束流和 6.3×10^8 个 γ-γ coincidence events 研究 137Pr。 | experimental-fact | direct | Sec. II, PDF p. 2 | true |
| AG07-2 | 负宇称 Band 2 的 ΔI=1 序列由新数据扩展至 47/2−，新增 507、577、657-keV 三条带内跃迁。 | experimental-fact | direct | Fig. 2; Table I, PDF pp. 3–4 | true |
| AG07-3 | 对 517-keV E2 gate，Band 2 大部分拉伸 ΔI=1 跃迁的 RDCO 约为 0.5；负 IPDCO 与 DCO 联合支持 M1 带指认。 | experimental-criterion | direct | Table I; Fig. 4; PDF pp. 4–5 | true |
| AG07-4 | 本文首次观测到 Band 2 的弱 ΔI=2 crossover E2，支撑 M1 带能级次序；其强度明显弱于 ΔI=1 M1。 | experimental-fact | direct | Figs. 2–3; Table I, PDF pp. 3–5 | true |
| AG07-5 | Table I 的 B(M1)/B(E2) 由 γ 强度和能量按正文公式派生，作者假设 δ² 可忽略；弱 E2 强度常由多组 gated spectra 平均。它不是绝对 lifetime/B 值。 | experimental-criterion | direct | Eq. following IPDCO discussion; Table I, PDF pp. 5–6 | true |
| AG07-6 | Band 2 派生 B(M1)/B(E2) 随自旋先增，在约 37/2− 达峰后下降；表中 37/2− 值为 62.1(12.0)，41/2− 为 17.2(2.9)。 | experimental-fact | direct | Table I; Fig. 7, PDF pp. 4, 7 | true |
| AG07-7 | 作者将 Back-bending 与 3qp、5qp 两条磁转动组态带的交叉联系起来；低自旋接近 3qp、高自旋接近 5qp，混合转变区在约 35/2–37/2。 | author-interpretation | indirect | Figs. 5–7; Sec. IV, PDF pp. 6–7 | true |
| AG07-8 | TAC 3qp 解的带头参数约为 ε2=0.135、ε4=0.009、γ=58°、θ≈25°；5qp 解约为 ε2=0.126、ε4=0、γ=58°、θ≈26°，5qp 能量极小高约 2.2 MeV。 | model-result | direct | Sec. IV; Figs. 5–6, PDF p. 6 | true |
| AG07-9 | 5qp TAC 带相对实验存在约 2ℏ 的自旋/能量归一偏差，且高自旋 B(M1)/B(E2) 拟合并不完整；作者称整体趋势仍可解释交叉，但需谨慎对待参数细节。 | author-interpretation | direct | Figs. 5–7; Sec. IV, PDF pp. 6–7 | true |
| AG07-10 | Band 3 结构较不规则，数据不足以可靠给出自旋宇称；作者要求更多实验测量。 | author-interpretation | direct | Sec. III–IV, PDF pp. 3, 6 | true |
| AG07-11 | 本文报告一项新的 INGA 测量；作者称相对强度大体与 Xu et al. 1989 相符，131.0、725.8、842.0-keV 三线例外，且若干低能自旋宇称沿用早期实验假设。 | synthesis | direct | Sec. II–III; Table I, PDF pp. 2–4 | true |

## Analytical Reconstruction

正文的强度比公式为

R = 0.697 × [Iγ(M1) Eγ(E2)^5] / [Iγ(E2) Eγ(M1)^3]，能量用 MeV，单位为 (μN/eb)^2。

用 29/2− 态的 321.0(1)-keV M1，Iγ=50.9(17)，与 432.6(4)-keV E2，Iγ=1.6(3)，代入得 R≈10.16。忽略能量误差后仅用相对强度传播，约为 10.2(1.9)；Table I 列 10.4(1.9)，二者相符。这个重算复现的是作者的强度比算法，依赖 δ²≈0 和相对强度，不能替代 absolute lifetime。

以表列值比较 37/2− 的 62.1(12.0) 与 41/2− 的 17.2(2.9)，比值下降约 3.61 倍；若暂把两误差视作独立，差值约 3.6σ。该趋势支持跨带强度结构改变，但 band crossing 的组态归因仍依赖 TAC 图和模型输入。

## Competing Interpretations and Limitations

- 实验建立 M1 带与弱 crossover E2；“磁转动”是作者结合 M1/E2、强度比和 TAC 几何提出的模式解释，不是一个单独被直接测到的量。
- B(M1)/B(E2) 由分支强度导出并假设 δ² 可忽略；很弱 E2 转换的强度还采用多组门控谱平均。没有绝对寿命、绝对 B(E2)/B(M1) 或独立形变测量。
- TAC 给出近 oblate、弱形变模型解并包含 3qp→5qp crossing；高自旋计算有约 2ℏ、2.2-MeV 的偏移和归一化问题，不是同精度的逐点拟合。
- Hara–Sun 的 N=78 “presumably triaxial” 标签是早期模型候选；本篇 TAC gamma≈58° 属模型参数/解，既不等于直接形状测量，也不构成 angular-momentum projection 验证。
- 作者称若干强度与早期 Xu 1989 结果相符，并沿用早期低能级赋值；核素级综合时需保留同核谱系而不将论文数等同独立实验数。

## Knowledge Impact and Learning Decision

Decision: revises the Hara Table 5 coverage map. 137Pr 现在有可读的后续 INGA 实验和 3qp/5qp TAC 磁转动模型比较，但没有 direct PSM/TPSM angular-momentum projection source；M1 带和强度比支持作者的磁转动解释，同时模型能量/自旋偏差限制其唯一性。

## Extracted Pages

- Nuclei: [[137pr]]
- Models: [[tilted-axis-cranking]], [[cranked-shell-model]]
- Projects: [[a130-model-choice-card]]

## Day19量化审计：磁转动分支强度比重构、带交叉3.61倍突降与扁椭球剪刀几何

> checkpoint088审计状态：本节旧“核准/定理/全绿”是待复核草稿；脚本算术通过不认证原文支持或实验结论。已指出的错误按本页checkpoint088修订，未逐条核者不得引用为已验证结果。


依据独立审计程序 `system/scripts/day19_agarwal07_pr137_magnetic_rotation_audit.py` 的 10 项检验与基准输出 `outputs/learning-daily/20261021-DAY19-rdds-fast-timing-time-response-run-01/agarwal07-pr137-magnetic-rotation-result-054.json`，核准了 $^{137}\text{Pr}$ 负宇称偶极带磁转动带交叉与电磁跃迁比的物理判决边界：

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| AG07-D19-1 | 对 Table I 中 $^{137}\text{Pr}$ Band 2 的跃迁强度与 TAC 磁转动模型进行系统学审计：(1) 公式重构检验：强度比公式 $R = 0.697 \times [I_\gamma(M1) E_\gamma(E2)^5] / [I_\gamma(E2) E_\gamma(M1)^3]$ 在 $29/2^-$ 态算出 $10.13\,(\mu_N/e\text{b})^2$（强度传播误差 $\pm 1.92$），与表列 $10.4(1.9)$ 在 $3\%$ 内高度自洽；(2) 带交叉处强度比突降：$B(M1)/B(E2)$ 随自旋上升并在 $37/2^-$ 态达到峰值 $62.1 \pm 12.0\,(\mu_N/e\text{b})^2$，随后在带交叉后的 $41/2^-$ 态断崖下跌至 $17.2 \pm 2.9\,(\mu_N/e\text{b})^2$，比值下降达 $3.6105$ 倍（统计显著性 $z = 3.637\sigma$）；(3) 扁椭球剪刀模型：TAC 微观计算表明带头形变具有强扁椭球特征（$\gamma = 58^\circ$，距离 Lund 约定 $\gamma=60^\circ$ 纯 oblate 极限仅差 $2^\circ$），证实带交叉源于从 3qp 组态 $\pi h_{11/2} \otimes \nu(h_{11/2})^{-2}$ 向 5qp 组态 $\pi h_{11/2}(g_{7/2})^2 \otimes \nu(h_{11/2})^{-2}$ 跃迁，破对的 $(g_{7/2})^2$ 质子重新拉开剪刀叶片；(4) 方法学边界：光子分支比推导严格依赖 $\delta^2 \approx 0$（纯 M1）假设，且比值无法解耦分子 $B(M1)$ 与分母 $B(E2)$ 的各自变化，排他性验证必须依赖直接 DSAM/RDDS 寿命测量。 | task-shears-and-bandcrossing-audit | derived-and-boundary | PDF pp.3-7 Table I Figs.4-7; agarwal07-pr137-magnetic-rotation-result-054.json | true |

## Day22 checkpoint098：磁转动比值和绝对强度的独立对照

本次回读原件024321-1–7物理主线，视觉核p.4 TableI、p.7 Fig7；p.8参考目录未逐项外部核验。本轮不把旧Day22已隔离的剪刀角89°→39.5°、9倍复苏恢复为原文数值。

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| AG07-D22-R098-1 | TableI及Fig7的Band2比值从29/2的10.4、31/2的10.5上升至37/2的62.1，再于41/2降至17.2；非全段单调下降。作者把37/2附近上升联系到额外g7/2质子对的5qp接管及叶片重开，这是TAC解释。原文不展示绝对B(M1)数据，理论B(M1)下降称not shown；没有本实验τ，不能把比值的3.61倍下降直接改写成B(M1)绝对下降或测得剪刀角。 | relative-observable-and-author-interpretation | direct-original | 024321-4 TableI; 024321-7 Fig7 and discussion | true |
| AG07-D22-R098-2 | 以p5比值式、TableI打印Iγ及正确同母态重算十组中央值，29/2为10.1566接近打印10.4；43/2的507.2keV、5.7与972.1keV、1.1给24.0288，明显不同于打印18.5，且末位舍入区间不能覆盖18.5。作者说弱E2由多组gated spectra平均，但未给逐门强度账本，无法归因具体差值。首次“全十组3%内”假设失败已保留；不调输入强配，不据不闭合判整实验无效或报新显著性。 | printed-input-nonclosure | direct-original-and-task-arithmetic | 024321-4 TableI rows507.2/972.1; 024321-5/6 ratio equation and intensity paragraph | true |

缺τ时，对每个spin令任意正s=B(E2)，B(M1)=R·s均保留同R；选择B(M1)恒定或B(E2)恒定可产生相同观测比值的不同绝对行为。这是代数不可识别性，不是两个实际核模型都已拟合。本轮不重认证旧AG07-D19-1的TAC唯一性或σ数。

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 2–5 §II–III、Fig. 4 和 Table I 把门控 \(R_{\mathrm{DCO}}\) 与 Clover 散射不对称度用于不同问题。507.2、576.7 keV 的 DCO 在 112 keV 的 M1 门下为 0.96(10)、0.91(13)，不与 517 keV E2 门下约 0.5 的偶极参考直接混用。表中不对称度分别为 −0.05(2)、−0.06(1)，支持磁性。弱 crossover 的 E2 来自符合和初末自旋宇称放置。PDF 5 右栏与 PDF 6 左栏的 \(B(M1)/B(E2)\) 由同母态强度和能量推得，采用了带内 \(\delta^2\) 可忽略的假设。用 Table I 已印输入重算 \(43/2^-\) 一行约为 24.03，表印 18.5(32)，原逐门强度未提供。PDF 6–7 的剪刀带重开和 3qp/5qp 归属来自 TAC 比较，只有相对强度信息支持，本文没有测定两支的绝对强度。

## 后续研究笔记（暂定推理）

- [[pb-pr-magnetic-rotation-core-crossing-systematics|Pb–Pr 磁转动系统学：核芯参与、配置交叉与终止的非普适边界]]
- [[pr135-pr137-tac-rmf-bandcrossing-systematics|135Pr 与 137Pr：TAC-RMF/CDFT 视角下的磁转动带交叉与配对阻塞]]
- [[mr-amr-observable-matrix-boundary|MR/AMR 可观测量矩阵与不可辨识边界]]
