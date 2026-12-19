---
type: source
title: "Roy 与 Chattopadhyay 的奇质量 Cd 反磁转动模型与 E2 定标"
aliases: [Roy Chattopadhyay 2011 odd Cd, 1012.1751v1]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: journal-article-theory
reading_depth: read
title_original: "Possibility of antimagnetic rotation in odd-A Cd isotopes"
authors: ["Santosh Roy", "S. Chattopadhyay"]
journal: Physical Review C
year: 2011
volume: "83"
pages: "024305"
doi: "10.1103/PhysRevC.83.024305"
arxiv: "1012.1751v1"
canonical_source: "https://doi.org/10.1103/PhysRevC.83.024305"
language: en
citation_key: roy_2011_odd_cd_antimagnetic
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "arXiv 作者稿首页和 APS 期刊目录核对作者、题名、卷和文号。"
raw_file: raw/papers/gpt/query/20261219-kr82-amr-normalization/roy-chattopadhyay-1012.1751v1.pdf
raw_sha256: 32faf9ccaad03456a2fadf118d6821c908a8b0a8939da17cee4b66e4ae613047
manifest_file: raw/papers/gpt/query/20261219-kr82-amr-normalization/manifest.json
manifest_sha256: cb8732289b890e615784a8f9b8a8b13f19d91326a2dc1bf2498295ab6a3c3e21
raw_storage_status: archived-local
archive_required: true
nuclei: [105Cd, 107Cd, 109Cd]
models: [semiclassical-shears, particle-plus-rotor]
observables: [B-E2, angular-momentum, rotational-frequency]
tags: [antimagnetic-rotation, normalization, shears]
---

# 双剪刀角度与绝对 E2 定标

## Bibliographic Record

S. Roy 和 S. Chattopadhyay，*Physical Review C* **83**, 024305 (2011)。实际核读 [arXiv:1012.1751v1](../../raw/papers/gpt/query/20261219-kr82-amr-normalization/roy-chattopadhyay-1012.1751v1.pdf)，版本日期 2010-12-08。该版本的文献 [5] 为 [[roy-2011-cd110-systematics-antimagnetic]]。

## Scope and Reading Depth

- Covered scope 为作者稿第 1–7 页的模型和逐核论证，式 (1)–(9) 及文末图注中的参数。
- Not covered 包括刊版异文核对、各核实验输入的重新提取与全参数拟合。

## Summary

作者用相同的经典粒子加转子框架检验三种奇质量 Cd 核。对 ¹⁰⁹Cd，能量竞争与实测强度同时限制双剪刀解释。对 ¹⁰⁵Cd 和 ¹⁰⁷Cd，部分 B(E2) 是预测。该文还给出了可用于核对 ⁸²Kr 半经典计算的明确角度定义。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| RC11-1 | 两个质子空穴相对转轴各成角 $\theta$，两刃夹角为 $2\theta$。由能量极小条件求总角动量，核芯可以分担增量。 | model-result | direct | 第 2 页角度定义，第 3–4 页式 (1)–(8) | single | high |
| RC11-2 | $B(E2)=15(eQ_{\mathrm{eff}})^2\sin^4\theta/(32\pi)$。作者对 Cd 取 $eQ_{\mathrm{eff}}\sim1.1$ eb。 | model-result | direct | 第 4 页式 (9) | single | high |
| RC11-3 | ¹⁰⁹Cd 的实验强度约为该模型值的两倍，作者据能量和强度质疑该带的 AMR 起源。¹⁰⁵Cd 的 31/2、35/2、39/2 预测约为 0.15、0.12、0.07 e²b²。 | author-interpretation | direct | 第 5–7 页 §§III A–C、IV | single | medium |

## Analytical Reconstruction

把第 6 页所列 73.5°、64.5°、54° 代入式 (9)，用标称 1.1 eb 得 0.1526、0.1198、0.0773 e²b²。末值与文中 0.07 有小差别，四极矩本身是近似输入。式 (9) 与同组偶偶核文献第 323 页式 (1) 系数相同。[[rajbanshi-2024-82kr-antimagnetic-rotation]] 第 8 页引用这两篇，印刷系数却小三倍。该差异可定位到公式层，⁸²Kr 的实际计算输入和四极矩定义仍待核对。

## Competing Interpretations and Limitations

第 4 页及图 3、6 图注用 $V_{\pi\nu}=1.2$、$V_{\pi\pi}=0.2$ MeV，第 7 页结论末句将二者互换。本页按方程附近和图注解释，保留文字差异。变化的核芯角动量、组态或有效四极矩均能影响强度斜率。¹⁰⁷Cd 以不同带顶自旋为条件，结论需相应实验输入。

## Knowledge Impact and Learning Decision

[[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 使用 RC11-1、RC11-2 核查归一化。两个 Cd 工作共享模型谱系，不能增加 ⁸²Kr 的独立实验次数。

## Agent Self-Audit Triage

- P0，RC11-2。系数与角度已回读。将 Cd 的有效四极矩直接移植到 Kr 会改变强度归一，跨核比较只采用公式结构。
- P1，RC11-3。作者稿中 ¹⁰⁵Cd 的数值限于模型预测，判别需回到实测寿命、分支和组态。

## Extracted Pages

第 2 页角度定义，第 3 页动力学方程，第 4 页式 (9)，第 5–7 页模型检验与限制。复核 [[kr82-qb2-normalization]] 时按原页将原先第 3 页的角度定位前移一页。
