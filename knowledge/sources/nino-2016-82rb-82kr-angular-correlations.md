---
type: source
title: "Nino 等（2016）⁸²Rb 衰变对 ⁸²Kr 两个零自旋态的角关联检验"
aliases: ["Nino 2016 82Rb", "82Kr 1395–776 与 975–1475 角关联"]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: journal-article
reading_depth: read
title_original: "High-precision γ-ray spectroscopy of the cardiac PET imaging isotope 82Rb and its impact on dosimetry"
authors: ["M. N. Nino", "E. A. McCutchan", "S. V. Smith", "C. J. Lister", "J. P. Greene", "M. P. Carpenter", "L. Muench", "A. A. Sonzogni", "S. Zhu"]
journal: "Physical Review C"
year: 2016
volume: 93
pages: "024301"
doi: "10.1103/PhysRevC.93.024301"
canonical_source: "doi:10.1103/PhysRevC.93.024301"
citation_key: "nino_2016_82rb-precision-ray"
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "BNL-113451-2017-JA 第 1、3 页的题名、九位作者和出版日期，OSTI 1342766 馆藏清单的 DOI，Rajbanshi 等 2021 年刊本第 6 页文献 [33] 的完整作者与卷、文号。"
raw_file: "raw/papers/gpt/query/20261209-pado-fair-se/nino-2016-82rb-osti-bnl.pdf"
raw_sha256: "811f330dfe4ba4380bdbf1c28e35e9ea15ed3b1d89670208e91d5c947f09e22d"
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Rb", "82Kr"]
experiments: [Gammasphere]
methods: [angular-correlation, gamma-gamma-coincidence]
observables: ["spin", "gamma-ray intensity", "multipole mixing ratio"]
tags: [82rb, 82kr, beta-decay, angular-correlation, gammasphere]
---

# ⁸²Rb 衰变如何约束 ⁸²Kr 的 2172 和 2450 keV 态？

## Summary

Gammasphere 的衰变角关联**复核了 2171.77(10) keV 态的 $J=0$，并把 2450.17(10) keV 态从 $J=0,1,2$ 收窄到 $J=0$**。两态在表 I 均列为 $0^+$。角关联形状直接约束自旋，正宇称沿用作者的谱学指认。两态的绝对 E2 强度及其 E(5) 族归属仍需其他观测。尤其是 2172 态的两支相对强度，与在束结果导出的衰变偏好相反。[表 I、图 2、§IV.B、图 6](../../raw/papers/gpt/query/20261209-pado-fair-se/nino-2016-82rb-osti-bnl.pdf)

## Bibliographic Record

M. N. Nino 等，*Physical Review C* **93**, 024301，2016 年 2 月 1 日发表。本地为 OSTI 1342766 收录的 BNL-113451-2017-JA 版本，2017 年 1 月 13 日是机构封面日期。文件 346066 字节，SHA-256 与[馆藏清单第 1 项](../../raw/papers/gpt/query/20261209-pado-fair-se/manifest.json)相符。

## Scope and Reading Depth

- **Covered scope**　通读 10 页馆藏本，按 PDF 页码定位。重点核读第 3–5 页实验、角组、图 1 和表 I，第 6 页表注、第 7 页图 2、第 8–9 页 §IV.B 与图 6(a,c)。对照 2021 年在束刊本第 2–3、6 页。
- **Not covered**　缺逐对计数、门窗、效率协方差及角关联拟合输入，无法重做逐角拟合。剂量学计算未复算。

## Key Results

⁸²Sr 母源供给 ⁸²Rb 的 $1^+$ 基态衰变。作者在单谱和符合谱中均未见 $5^-$ 异能态衰变的 554、828 keV 强线。Gammasphere 的 89 台反康普顿高纯锗探测器记录约 $1.9\times10^9$ 个双重及以上符合事例。硬件窗为 1.5 μs，建矩阵用 50 ns。按探测器对夹角分 16 组，每组效率由各对效率乘积求和。在已知 $2^+\to0^+$ 线上开门，取馈入线的角关联 $W(\theta)$。（第 4 页 §§II–III，第 8 页 §§IV.A–B）

下表能量均为 keV。表 I 以 $I_\gamma(776.53)=100$ 归一，$I_\gamma$ 为光子相对强度。图 6 比较圆点和星号随夹角变化的形状。

| ID | 级联与观测 | claim_kind | evidence_level | locator | source_independence | confidence |
| --- | --- | --- | --- | --- | --- | --- |
| N1 | 2171.77 → 776.53 → 0。1395.26(7) 的 $I_\gamma=3.81(19)$，776.53(7) 门谱可见该峰。图 6(a) 圆点呈 $0\to2\to0$ 的双谷和中央回升，作者确认原 $J=0$。 | experimental-criterion | direct | 第 4 页图 1(b)，第 5 页表 I，第 8 页 §IV.B，第 9 页图 6(a) | single | medium |
| N2 | 2450.17 → 1474.89 → 0。975.22(7) 的 $I_\gamma=0.056(2)$，下接 1474.93(7)。图 6(c) 圆点与 $0\to2\to0$ 实线形状相符，误差较大。表 I 上标 c 指本次新定自旋。 | experimental-criterion | direct | 第 5–6 页表 I 及注 c，第 7 页图 2，第 8–9 页 §IV.B、图 6(c) | single | medium |
| N3 | 1956.91(8) → 776.53 → 0。1180.31(7) 的 $I_\gamma=0.112(6)$。星号对应 $2\to2\to0$，作者确认 $J=2$，从同一级联提取首条跃迁的 $\delta=-0.52\pm0.16$。 | experimental-fact | direct | 第 4 页 §III、图 1(b)，第 5 页表 I，第 8 页 §IV.B 末段，第 9 页图 6(c) 图注 | single | medium |

**混合比的来源。** N3 图中点线固定 $\delta=-0.52$，取自该文同一分析的中心值。§III 说明可提取的混合比取 $0^\circ$–$90^\circ$、$90^\circ$–$180^\circ$ 两组分析的加权平均。该曲线展示与 N2 不同的角形，不能再作为独立定标。N1、N2 的 $0\to2\to0$ 比较没有使用这个混合比。复算 N3 时还应检查表 I 中 2655.98 态的 1181.05(7) 近邻线，它可经 698.32 间接符合 776.53。

## Competing Interpretations and Limitations

**2450 的门标冲突（2026-12-19 核读）。** §IV.B 逐项列举时写作 975–776.5。按表 I，$975.22+1474.93=2450.15$，与能级只差 0.02 keV，图 6(c) 面板亦标 975–1475。若接 776.53 则还须经过 698.32，即 $0\to2\to2\to0$，未观测的中间跃迁会引入退取向因子。故采用表、图一致的 975–1475 作为直接级联，实际选门仍待原矩阵确认。N1、N3 的能量和为 2171.79、1956.84 keV，分别与表中能级相差 0.02、−0.07 keV。

**证据边界。** 图 6 支持两个零自旋指认，尤其 N1 峰强且有门谱。文中未列这两条级联对竞争自旋的逐项拟合优度，也未对首条光子的电磁性质给出独立偏振测量。表 I 还列出更低的 1487.62(10) keV $0^+$ 态，跨实验应以能量和退激路径匹配。3285.79(23) 态向 2171.77 的 1113.71(15) 弱支有独立记录，$I_\gamma=0.0007(2)$，表 I 的初态自旋栏留空。

## Analytical Reconstruction

两态各自的光子强度先在同一初态内求比，消去寿命和 776.53 的公共归一。按表 I 正宇称指认取纯 E2，使用 $R=B_a(E2)/B_b(E2)=(I_a/I_b)(E_b/E_a)^5$。对照 [[rajbanshi-2021-82kr-critical-point]] 主文表 I，将在束分支按光子分支处理，忽略差分内转换修正。

## 2026-12-20 gate-identity audit for the 2172-keV branches

原文 Table I 将 2171.77-keV 态的两条目标线列为 696.85(7) keV、
`Iγ=0.176(4)` 和 1395.26(7) keV、`Iγ=3.81(19)`，同时列出 1474.93-keV
态的 698.32-keV、`Iγ=0.95(3)` 和 776.53-keV、`Iγ=100(2)`。

图 4 的 1072-keV 门谱明确显示 698、776 和 1475 keV 强线。1072.49-keV 线
在 Table I 中属于 2547-keV 态到 1474.89-keV 态的跃迁，因此该门首先控制
1475-keV 态的下游级联和 698.32/776.53 强线。它不能单独证明 696.85-keV
弱线的净峰面积。

图 1(b) 与图 6(a) 支持 1395.26–776.53 级联和 2171.77-keV 的 (0\to2\to0)
角关联。论文没有给 1474.93 门、776.53 门或 1072.49 门下 696.85/1395.26
峰的逐门净计数、积分窗、峰尾模型或联合协方差。因而 Nino 的表列强度可以参与
分支复算，门谱图只能给出强线和级联身份控制，不能把弱支峰面积误差降为已知。

| 初态与比值方向 | 衰变表 I 的 $I_a/I_b$ | 衰变导出 $R$ | 在束表 I 的分支比 | 在束导出 $R$ |
| --- | --- | --- | --- | --- |
| 2172，696.85 / 1395.26 keV | 0.176(4) / 3.81(19) | 1.487 | 0.5(10) / 99.5(10) | 0.162 |
| 2450，1673.70 / 975.22 keV | 0.045(3) / 0.056(2) | 0.0540 | 48.4(22) / 51.6(22) | 0.0630 |

2450 两组均偏向 1475 态。2172 的 696.85 支占两条光子线之和的 4.42%，在束为 0.5(10)%。五次方因子约 32.18，使两组 $R$ 分居 1 两侧。衰变表值已含效率系统误差（1 MeV 以下 2%，以上 5%）。固定线能，将表中两强度各移一个所报误差并取相反方向，衰变 $R$ 为 1.384–1.600，在束以两分支互补且非负得 0–0.490。这是端点检验，缺少联合误差，暂缓用此比值确定临界点。

**最小复验。** 在 1474.93 门核 696.85，另用 776.53 门核 1395.26，按下游分支、符合效率和角关联修正。重点分辨 696.85 与 698.32 的 1.47 keV 间隔，并用 698.32–776.53 级联交叉检查。若改门后弱支不稳定，先复核近邻峰和侧窗。2450 态另比较 1474.93 门与经 698.32 的旁路，检查图 6(c) 的门身份。

## Knowledge Impact and Learning Decision

[[angular-correlation]] 的两光子几何条件决定了 N2 的门标取舍。按 [[interband-e2-strengths]] 的同初态检验，独立衰变采集支持在束谱中的两个零自旋态，却对 2172 的分支选择性提出反例。2021 年论文第 2 页已引本文为文献 [33]，该引述只计一次。表 I 末列所引 [9] 即 [[meyer-1983-82kr-spectroscopy]]，已在 [[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 中按原始归一比较三组数据。

## Agent self-audit triage

- **P0**　N1 的自旋证据与分支证据须分别引用。按表 I 强度复算的 E2 比为 1.487，2021 年在束给 0.162，故暂停使用该比值确定 E(5) 族。
- **P1**　N2 的正文门名与图、表冲突，原始分选可裁定。2172 的弱支需两套独立谱核峰后再用于配态。N3 的混合比仅适用于 1180.31 线及作者的角关联约定。
- **P2/P3**　已核题名、九位作者、卷与文号、馆藏日期及哈希。图 6 的整数标记对应表 I 的实测能量。

## Extracted Pages

PDF 第 4–5 页给出数据处理和三条级联，第 6–7 页核表注和路径，第 8–9 页核自旋与混合比，第 10 页列前人衰变研究 [9] 和旧评价 [16]。
