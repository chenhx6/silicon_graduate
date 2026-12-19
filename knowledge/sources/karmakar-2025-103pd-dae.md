---
type: source
title: "Karmakar 等（2025）¹⁰³Pd 交替宇称带的寿命、E1 强度和八极关联"
aliases: ["Observation of strong octupole correlations in 103Pd", "Karmakar 2025 103Pd DAE 69"]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: conference-paper
reading_depth: deep-read
title_original: "Observation of strong octupole correlations in 103Pd"
authors: ["A. Karmakar", "M. Twisha", "P. Datta", "S. S. Nayak", "S. Chakraborty", "R. Palit", "S. Pal", "G. Mukherjee", "R. Raut", "S. S. Ghugre", "Vishal Malik", "Biswajit Das", "A. Kundu", "P. Dey", "S. K. Jadhav", "A. T. Vazhappilly", "B. S. Naidu", "S. Chattopadhyay"]
booktitle: "Proceedings of the DAE Symposium on Nuclear Physics"
year: 2025
volume: 69
pages: "193--194"
language: en
edition: published
canonical_source: "A. Karmakar et al., Proceedings of the DAE Symposium on Nuclear Physics 69 (2025), 193–194."
citation_key: "karmakar_2025_103pd-strong-octupole"
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "印 193 题名及 18 项署名，两页卷年、页码和会议录页脚，清单中 INSPIRE 文件与题录相符。"
raw_file: "raw/papers/gpt/query/20261107-round2-mo98-e3/dae2025-103pd-octupole.pdf"
raw_sha256: "a9be7cd96ca72976efcb9402015889a0022089e0c26119812ac668a09e5f0c6d"
raw_storage_status: archived-local
archive_required: true
nuclei: ["103Pd", "105Pd", "107Pd", "100Ru"]
reaction: "96Zr(12C,5n)103Pd"
residual_nuclei: ["103Pd"]
experiments: [BARC-TIFR, INGA]
models: ["SRIM stopping powers"]
observables: ["lifetime", "B(E1)/B(E2)", "B(E1)"]
methods: [gamma-gamma-coincidence, DSAM, BINDAS, LINESHAPE]
tags: [103pd, octupole-correlations, e1, dsam, dae]
---

# ¹⁰³Pd 的跨宇称 E1 强度与八极关联

## Summary

同位素间约一个数量级的差异来自图 1 的 **B(E1)/B(E2)**。图 3 另外给出用寿命定标的 **B(E1)**，比较核换成了 ¹⁰⁰Ru。两图各有三个带双侧误差棒的 ¹⁰³Pd 点和一个上箭头点。强八极关联是作者据此提出的解释，静态八极形变仍需独立检验。

## Bibliographic Record

A. Karmakar 等，*Observation of strong octupole correlations in 103Pd*，DAE 核物理会议录 **69**（2025），193–194。该卷 1411–1412 页另载 Karmakar 的学位研究摘要。本文以印刷页定位。[会议稿原件](../../raw/papers/gpt/query/20261107-round2-mo98-e3/dae2025-103pd-octupole.pdf)的 387023 字节和 SHA-256 与[归档清单](../../raw/papers/gpt/query/20261107-round2-mo98-e3/manifest.json)相符。

## Scope and Reading Depth

- **Covered scope**　通读两页正文、致谢和参考文献，放大核对印 194 图 1–3 的点型、坐标、线形及图注。全文无数据表。另核文献 [3] 本地预印本第 2 页表 I。
- **Not covered**　原始矩阵、逐态寿命和分支表、拟合输入及协方差均缺。下列图读值只给量级，未重拟合谱线，邻 Pd 数据沿用本文对文献 [7] 的转引。

## 实验与分析

印 193 引言从 $\Delta l=\Delta j=3$ 轨道耦合出发，问中子数 57 的 ¹⁰³Pd 是否也有邻近 56 的八极关联。BARC–TIFR 的 65 MeV ¹²C 轰击 1 mg/cm² ⁹⁶Zr 靶，背衬为 9 mg/cm² ²⁰⁸Pb。INGA 的 15 台反康普顿四叶探测器分布于 157°、140°、115°、90° 和 65°。PIXIE-16 记录约 $5\times10^9$ 个双 γ 符合，作者将其中 53% 归于 ¹⁰³Pd。BINDAS 生成对称矩阵和分角非对称矩阵。

## Key Results

| ID | 可追溯的判断 | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| Pd1 | 从交替宇称带内外 γ 强度求约化跃迁几率比。图 1 以 $10^{-7}\,\mathrm{fm}^{-2}$ 为单位，比较单准粒子带的 ¹⁰³Pd、¹⁰⁵Pd、¹⁰⁷Pd。 | experimental-fact | direct | 印 193 分析首段，194 图 1 | single | medium |
| Pd2 | 正宇称带用多普勒频移衰减法（DSAM）。865 keV 下门先定 1072 keV 线对应的有效寿命，再约束 959 keV。847 keV 下门用于 1232、1338 keV。 | experimental-fact | direct | 印 193 右栏末段至 194 左栏，图 2 | single | medium |
| Pd3 | 图 3 纵轴为 $10^{-4}\,e^2\mathrm{fm}^2$。¹⁰³Pd 在 $I/\hbar=12.5,14.5,16.5$ 处约为 0.9、1.8、2.0，18.5 处约 1.8 带上箭头。¹⁰⁰Ru 为 13–18 的六个整数自旋点。 | experimental-fact | direct | 印 194 图 3，图读 | single | medium |
| Pd4 | 作者将轻 Pd 的增强归于接近 $N=56$，提出高自旋下可能形成稳定八极形变。 | author-interpretation | indirect | 印 193 引言，194 跨栏讨论及结论 | single | low |
| Pd5 | ¹⁰³Pd 与两个较重同位素只有一个共同的比值比较点，绝对强度图只给出与 ¹⁰⁰Ru 的比较。 | our-inference | direct | 印 194 图 1、3 横坐标及图例 | single | medium |

图 2 三行依次为 959、1072、1232 keV，三列为 140°、90°、157°。横轴为每道 0.5 keV，蓝线表示多普勒展宽，绿线表示污染峰，红线表示总拟合。作者用 SRIM 阻止本领模拟反冲速度分布，再用 LINESHAPE 拟合。正文提到的 1338 keV 没有对应图行。图中未列拟合寿命或侧馈参数，1072 keV 的有效寿命与依赖它的 959 keV 结果共享误差。

## Analytical Reconstruction

- **同自旋检验**　按图 1 对数刻度粗读，三核唯一共同横坐标为 $I/\hbar=12.5$，红、黑、绿点约为 1.5、0.075、0.055。同点比约为 20 和 27，支持量级差异。重 Pd 另一个位置是 10.5，不能把该倍数外推到整段。图 1 和图 3 的 18.5 上箭头按单侧下限标记保留，图注未给置信水平。
- **反例**　固定同母态的 B(E1)，若 B(E2) 降至原来的十分之一，图 1 的比同样增大十倍。图 3 增加绝对尺度，但两图共享 ¹⁰³Pd 分支信息。缺逐支能量、多极性、强度、内转换和寿命表，无法独立复原每个绝对值。
- **自旋范围**　印 193 引言写 ¹⁰⁰Ru 的稳定形变区为 $I\ge16\hbar$，印 194 图 3 下文讨论两核可比性却写 $I\le16\hbar$。保留原方向。文献 [3] 表 I 的 ¹⁰⁰Ru 从 $16^+$ 的 2.4(6) 到 $18^+$ 的 7.7(25)（图 3 单位），¹⁰³Pd 高端仅见箭头，两个核又相差半整数自旋。图中可比较相近自旋的量级，不能据此给两核指定共同的形变起点。

## Competing Interpretations and Limitations

图 1 的强度比还受带内 E2 减弱影响。图 3 的独立对照对象为 ¹⁰⁰Ru。检验稳定八极形变还需同一结构的绝对 E3 和宇称劈裂。

## Knowledge Impact and Learning Decision

与 [[dietrich-1974-excited-states-103pd]] 的低能寿命相比，本稿新增正宇称高自旋带的下门和绝对 E1 图证。[[karmakar-2024-100ru-enhanced-e1-lifetimes]] 是图 3 对照数据的来源，六点沿用同一测量。暂作单篇来源保留。

## Agent self-audit triage

- **P0 · downgraded**　Pd1、Pd3–Pd5 的比较对象和自旋范围不同。图 1 的倍数仅用于强度比，图 3 支持相邻自旋量级比较。静态形变与动态八极振动、组态混合仍可竞争。需跨宇称的绝对 B(E3) 和随自旋的宇称分裂来检验稳定性。
- **P1 · remains-open**　Pd2–Pd3 缺 1338 keV 线形、侧馈、阻止本领变化及末点限值定义。定量采用前应比较上下门拟合与污染峰处理，并取得各分支的联合误差。

## Extracted Pages

印刷第 193–194 页，图 1、2、3 依次给相对比值、线形与绝对 E1。邻区的上限处理可参照 [[rajbanshi-2021-79se-article]]。
