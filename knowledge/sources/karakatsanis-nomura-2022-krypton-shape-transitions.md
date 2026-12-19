---
type: source
title: "Karakatsanis 与 Nomura 对 ⁸²Kr 临界点的微观检验"
aliases: [Karakatsanis Nomura Kr RHB QCH, 82Kr DD-ME2]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: journal-article-theory
reading_depth: read
title_original: "Signatures of shape phase transitions in krypton isotopes based on relativistic energy density functionals"
authors: ["K. E. Karakatsanis", "K. Nomura"]
journal: Physical Review C
year: 2022
volume: "105"
pages: "064310"
doi: "10.1103/PhysRevC.105.064310"
arxiv: "2203.04683v2"
canonical_source: "https://doi.org/10.1103/PhysRevC.105.064310"
language: en
citation_key: karakatsanis_2022_krypton_shape_transitions
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "APS 题录与 arXiv v2 首页核对，正文按 v2 物理页定位。"
raw_file: raw/papers/gpt/query/20261219-kr82-shape-mixing/karakatsanis-nomura-2203.04683v2.pdf
raw_sha256: 9d045536bd793e8f75597d54dc1ac2c58ae18d9c0f2f63e414ed52e641663c97
manifest_file: raw/papers/gpt/query/20261219-kr82-shape-mixing/manifest.json
manifest_sha256: 1c151f14eef6c5c96caef4019d12eeb8fa6c7f3778fb85518e363144162ed3a6
raw_storage_status: archived-local
archive_required: true
nuclei: [76Kr, 78Kr, 80Kr, 82Kr, 84Kr, 86Kr]
models: [RHB, DD-ME2, DD-PC1, QCH, E5]
observables: [B-E2, E0, excitation-energy, branching-ratio]
methods: [constrained-mean-field, quadrupole-collective-hamiltonian]
tags: [82kr, shape-mixing, critical-point, gamma-softness]
---

# ⁸²Kr 低激发态的分支比如何检验形状混合？

## Bibliographic Record

K. E. Karakatsanis 与 K. Nomura，*Physical Review C* **105**, 064310 (2022)。本地[作者稿 v2](../../raw/papers/gpt/query/20261219-kr82-shape-mixing/karakatsanis-nomura-2203.04683v2.pdf)的 arXiv 版本日期为 2022-06-30，标题页内日期为 2022-07-01。期刊网站提供题录，本文采用可核验的作者稿页码。

## Scope and Reading Depth

- Covered scope 为作者稿 1–14 页的研究问题、方法、同位素链演化与结论，重点核对 10–13 页、图 9 和表 I 中的 ⁸²Kr 数据及其与 2021 年原测量的对应。
- Not covered 包括刊版逐字比对、全链网格和集体波函数重算、图中各箭头的逐点提取。

## Summary

⁸²Kr 的低能谱有多种解释。以 $R_{4/2}$ 选择模型会偏向 DD-ME2，以 2172 keV 的 0⁺ 态向两个 2⁺ 态的分支选择性检验时，同一个计算却明显偏离所选在束数据。两项须在相同态映射下联合比较。

## Paper Question and Scientific Motivation

第 1–2 页讨论有限核的相变信号。作者考察随中子数变化的能谱、E2、E0 和形变涨落，检验实验提出的 E(5) 临界点图像。实验对照的源头为文献 [12]，即 [[rajbanshi-2021-82kr-critical-point]]。

## Method and Design Logic

第 2–4 页和图 1–4 用三轴约束相对论 Hartree–Bogoliubov 平均场、DD-ME2 或 DD-PC1 泛函及有限程可分离配对，构造五维四极集体哈密顿量。对角化后比较集体激发与跃迁。图 9 的 DD-ME2 使用放大 40% 的 Inglis–Belyaev 惯量，E(5) 图的首个 2⁺ 能量及其至基态的 B(E2) 用实验归一。两项已归一量不提供盲预测。

## Key Results

| ID | 量或判断 | 实验 | DD-ME2 | E(5) | claim_kind | evidence_level | locator |
|---|---|---|---|---|---|---|---|
| KN22-1 | $E(4_1^+)/E(2_1^+)$ | 2.34 | 2.33 | 2.20 | model-result | direct | 第 13 页表 I 第 1 行 |
| KN22-2 | $E(0_2^+)/E(2_1^+)$ | 2.80 | 2.16 | 3.03 | model-result | direct | 表 I 第 2 行 |
| KN22-3 | $B(E2;0_2^+\to2_2^+)/B(E2;0_2^+\to2_1^+)$ | 0.2 ± 0.3 | 2.98 | 0 | model-result | direct | 第 12 页右栏、表 I 倒数第 2 行 |
| KN22-4 | $B(E2;0_3^+\to2_1^+)/B(E2;0_3^+\to2_2^+)$ | 0.1 ± 0.1 | 0.22 | 0 | model-result | direct | 表 I 末行，分子分母次序与上一行相反 |

KN22-1 至 KN22-4 的理论值均来自同一论文（single），实验列复用 [12]（multiple-dependent）。核对 2021 年主文第 4 页图 4 与右栏，2172、2450 keV 分别对应 $(\xi,\tau)=(2,0),(1,3)$，两个分支比与原测量一致。表值转录置信度高。具体机制的判别置信度中等，尤其弱分支在零附近，物理边界、共享归一和模型误差限制了显著性解释。

## Competing Interpretations and Limitations

图 1、图 6–10 和第 13–14 页讨论了 ⁸⁰Kr 的 γ 软性、⁸²Kr 与 ⁸⁴Kr 的浅长椭球极小及 β、γ 方向的软性。模型对接近中子闭壳的谱和组态混合存在偏差。KN22-3 支持作者指出的具体计算困难，不能据此排除全部形状混合方案。表中的理想 E(5) 极限与 2021 年有限玻色子数 $N_B=6$ 的 IBA 必须逐列区分。

2026-12-19 补核。上述表中 0⁺ 下标依该作者稿配态。[[nino-2016-82rb-82kr-angular-correlations]] 的全谱另有 1487.62 keV 的 0⁺，故跨谱比较按激发能和末态复核。[[meyer-1983-82kr-spectroscopy]] 和 Nino 的衰变表对 KN22-3 给出与 2021 年相反的强度偏好。暂缓按此量对 DD-ME2 和 E(5) 作全局排序。

## Analytical Reconstruction

2026-12-19 核对作者稿时，第 11 页右栏和第 13 页结论称计算中的第二个 0⁺ 低于第二个 2⁺。按第 12 页给出的量子数映射，表 I 的对应 DD-ME2 能量比分别为 2.16 和 2.00，排序相反。图 9 中两条计算能级相近，图上读数无法确定正文与表格采用的参数是否完全一致。本库暂只采用可定位的比值，并保留排序冲突，待核出版版和作者逐态输出。第 11 页对 0₃⁺ 近零分支的文字还颠倒了表 I 和图 9 所示的比值方向，引用按实验原表与表 I 明确写出初末态。

## Knowledge Impact and Learning Decision

[[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 以同一母态的分支比约束低自旋解释。理论与实验的差异可决定下一次测量的优先级。高自旋双准粒子带的自旋排列超出本计算的直接适用范围。

## Agent Self-Audit Triage

- P0，KN22-3、KN22-4。检查比值方向和态指派后才能引用，倒数会颠倒衰变选择性。0₃⁺ 的强度归一还须回查 2021 年图 4 注释。
- P1，KN22-2。已隔离能级排序冲突。与其他泛函比较前核实惯量放大和态编号。

## Extracted Pages

作者稿第 11 页图 9、第 12 页对两个 0⁺ 态的说明、第 13 页表 I 为主要复核位置。
