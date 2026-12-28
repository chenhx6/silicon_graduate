---
type: research-note
title: "135Pr 747 keV 跃迁的偏振输入核对与旧联合检验撤回"
aliases: [135Pr common-response evidence audit, Matta vs Lv joint likelihood audit, 135Pr wobbling dual-root resolution]
created: 2026-11-01
updated: 2026-12-28
status: ai-draft
review_status: unreviewed
reasoning_status: provisional
evidence_sources: [matta-2015-transverse-wobbling-135pr, herzan-2015-193bi-spectroscopy, jones-2002-calibration-compton-polarimeters, sensharma-2019-two-phonon-wobbling-135pr, sensharma-2021-wobbling-motion-135pr-187au, lv-2022-evidence-against-wobbling-135pr, sensharma-2026-evolution-chirality-transverse-wobbling-135pr]
created_from: "Candidate 1 post-30-day paper prospectus investigation"
promotion_target: "post-30-day-nuclear-structure-paper-prospectus"
scope: 135pr/common-response-audit/angular-distribution-dual-roots/polarimetry-disambiguation
nuclei: [135pr]
observables: [angular-distribution-a2-a4, mixing-ratio-delta, linear-polarization-asymmetry, joint-likelihood-chi2, be2-ratio, bm1-percentage]
tags: [135pr, wobbling-falsification, gammasphere, jurogam, dual-root-degeneracy, polarimetry, joint-likelihood, hdrs-bias]
---

# ¹³⁵Pr 747 keV 跃迁的偏振输入核对与旧联合检验撤回

## Research Trigger

2026-12-28 回查 [[book-hamilton-electromagnetic-interaction]] 式 (15.12) 的符号时发现，本页旧算例同时混淆了计数不对称度与辐射偏振度、单线混合的相干项和两次实验的输入。撤回原先据此给出的选根和显著性结论。问题涉及带 3 到带 1 的 $17/2^-\to15/2^-$ 跃迁。

## Grounded Evidence

### 各实验报告的量

| 文献与装置 | 能量（keV） | 原始文献所列观测量 | 文献给出的混合比 |
| --- | ---: | --- | --- |
| Matta 等，Gammasphere 与 INGA | 747.0 | INGA 给出不对称度 $A=+0.047(12)$ | Gammasphere 角分布分析给出 $-1.24(13)$ |
| Lv 等，JUROGAM II | 747.3 | $A_p=+0.006^{+0.012}_{-0.019}$，$P=+0.04^{+0.08}_{-0.13}$，$R_{ac}=0.37(4)$ | 联合分析给出 $-0.47^{+0.09}_{-0.22}$ |

两行按初末态和支路配对。Matta 的两个阵列承担不同测量。Lv 的 $A_p$ 与 $P$ 来自同一批计数，在联合拟合中只使用其中一层。详见 [[matta-2015-transverse-wobbling-135pr]] 第 2–4 页图 2、3 和表 I，[[lv-2022-evidence-against-wobbling-135pr]] 第 3 页图 2、表 1 及补充材料第 1 页式 (2)、第 5 页表 1。

Lv 图 2(a) 在旧角分布上比较的混合比为 $-1.24$ 和 $-0.64$。图 2(b) 的 $-0.47$ 来自新测的 $P$ 和 $R_{ac}$。[[sensharma-2026-evolution-chirality-transverse-wobbling-135pr]] 第 14 页图 12 在固定 $\sigma/I=0.2$ 的角分布分析中偏好大模解。该图沿用以往数据，须保留其取向假设和谱系。三方数据的对应见 [[135pr-mixing-branch-input-contract]]。

### 从 $A_p$ 核对 $P$

Lv 补充材料用 $a(E)=N_\parallel^0/N_\perp^0$，无偏振源几何参数取本次实验值。辐射的电场方向与康普顿散射方向的差值次序相反。

$$
\begin{aligned}
A_p&=\frac{a(E)N_\perp-N_\parallel}{a(E)N_\perp+N_\parallel}=Q(E)P,\\
P&=\frac{W_\parallel-W_\perp}{W_\parallel+W_\perp}.
\end{aligned}
$$

取 [[herzan-2015-193bi-spectroscopy]] 第 10 页图 4 的灵敏度拟合中心值，$E$ 按 keV 取数，$x=E/511$，

$$
Q(E)=\frac{1+x}{1+x+x^2}\left(0.42-1.9\times10^{-4}E\right).
$$

在 747.3 keV，$Q=0.148787$，$A_p/Q=0.04033$。固定 $Q$ 后，两侧误差分别为 $0.012/Q=0.08065$ 和 $0.019/Q=0.12770$，舍入得到主文的偏振度及其误差。这个核对只检验量的身份与精度。标定参数的协方差及门谱的统计关联仍需原始输入。

## Provisional Reasoning

### 旧检验的错误及影响

1. 历史脚本把角分布模型的三个常数设为 $0.010,0.575,0.080$，并用 $a_2=-0.42$ 构造 $-1.83,-0.47$ 两个候选。两者在这个人为选定的二次式上给出的角系数舍入后相同，无法由此推断完整 Gammasphere 角分布的分辨率。原稿还将该线误标为正宇称。
2. 旧稿直接把计数差和比写成 $P$，又在电场强度之比上除以 $Q$，颠倒了响应关系。旧脚本设定的 $P=-0.21(4)$ 与 Lv 主文表 1 的 747.3 keV 行冲突。
3. 旧脚本将两个经验常数按 M1、E2 辐射份额平均。旧文字又多除了一次 $1+\delta^2$。两者均丢失相干项。单线响应须同时使用普通角分布和偏振项。以 $M1+E2$ 为例，$a'_2=a_2/2-4B_2\delta F_2(12)/[3(1+\delta^2)]$，$a'_4=-a_4/12$。见 [[jones-2002-calibration-compton-polarimeters]] 式 (7) 和 [[gamma-ray-linear-polarization]]。实测还须核对门方向和接受度。
4. 历史输出的 $\Delta\chi^2=122.3$、旧表转写的 $123.3$ 及 $11.1\sigma$ 全部撤回。保留它们仅为定位错误的派生结果。修正单个 $P$ 数值仍无法恢复跨实验联合似然。

### 文献对带结构的解释

Matta 等结合角分布和 INGA 不对称度支持横向摆动解释。Lv 等的联合结果对应约 $82\%$ 的 M1 辐射份额。其 747.3 keV 偏振度的不确定区间跨零，正的中心值本身无法选择大模解。Lv 等另在第 3 页给出 $B(E2;747)/B(E2;526)=0.7^{+0.7}_{-0.5}$，据此质疑简单单声子解释。该比值依赖分支强度和多极性，补充材料表 1 中 526.2 keV 行缺少独立的 $R_{ac}$ 和偏振约束。该组证据仍允许检验多种微观解释。

---

## 历史计算定位

以下文件记录撤回前的假设及其计算结果。

- `system/scripts/pr135_common_response_likelihood_audit.py` 第 36–53、61–67、92–103 行
- `outputs/l3/pr135-common-response/pr135_common_response_likelihood_results.json` 的 `angular_distribution_input`、`polarization_input` 和 `statistical_verdict`

## Assumptions

同一跃迁的混合比可在统一相位后共同检验。各次实验的取向、几何、门选择和标定应分别建模。

## Competing Explanations

能带能量靠拢与跃迁增强亦可由准粒子旋称伙伴跃迁、形状共存或伽马振动声子耦合所诱发。

## Transfer Conditions

跨阵列传递前核准 $A$、$P$、$Q$ 的定义、上游门布居、相对效率和背景处理。

## Failure Conditions

若只给出汇总表或图中的拟合分支，缺少逐角净峰、门谱和标定协方差，就无法重建完整跨实验计数检验。

## Falsification or Reverse Tests

先用无偏振样本检查 $A=0$，再核对同一实验的 $A_p/Q$ 能否恢复 $P$。以实测几何和布居分别计算候选的角分布与两条正交强度，检查每组观测对分支的分辨能力。

## Open Questions

需补齐不同实验的门条件、逐角计数、取向约束与标定协方差，才能量化共同混合比的兼容范围。

## Human Review

待同行物理学家结合最新束流机时数据进行终审裁决。

## Promotion or Rejection History

2026-11-04: 完成微观证据链形式化与章节审计，维持 provisional 状态。

2026-12-28 依据原文表格、方向门和偏振响应，撤回旧双根对照与联合显著性。保留文献本身的不同解释。
