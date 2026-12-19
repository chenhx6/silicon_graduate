---
type: source
title: "Bourgeois 等 1989 年的 ¹⁸⁷Au 高自旋形状共存与 462、464、465 keV 三条跃迁"
aliases: ["Bourgeois 1989 187Au", "187Au Château de Cristal"]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: journal-article-experiment
reading_depth: deep-read
title_original: "Shape Coexistence at High Spin in 187Au"
authors: ["C. Bourgeois", "M. G. Porquet", "N. Perrin", "H. Sergolle", "F. Hannachi", "G. Bastin", "F. Beck"]
journal: "Zeitschrift für Physik A – Atomic Nuclei"
year: 1989
volume: "333"
issue: "1"
pages: "5--14"
doi: "10.1007/BF01290104"
canonical_source: "https://doi.org/10.1007/BF01290104"
language: en
citation_key: bourgeois_1989_187au_shape
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "Springer 原刊首页及末页核题名、七名作者、卷年页。清单的出版方 PDF 路径与 Urban 2020 第 108 页文献 [7] 同指此 DOI，文献 [6] 是 Johansson 等的同年异文。"
raw_file: raw/papers/gpt/query/20261209-pado-au-response/bourgeois-1989-au187-springer.pdf
raw_sha256: b7b7072b3ea2100be8af2ab4fd7d4c82294930a79e5b2c8b510f43c080af52bc
raw_storage_status: archived-local
archive_required: true
nuclei: [187Au]
reaction: "172Yb(19F,4n)187Au"
reactions: ["172Yb(19F,4n)187Au"]
experiments: ["Strasbourg MP Tandem", "Château de Cristal"]
models: [cranked-shell-model]
methods: [gamma-gamma-coincidence, angular-distribution, DCO, linear-polarization, time-gating]
observables: [level-energy, linear-polarization, DCO-ratio, alignment]
tags: [187au, shape-coexistence, in-beam-spectroscopy, signature-partner]
---

# ¹⁸⁷Au 的 462、464、465 keV 三条跃迁各有哪些观测量？

## Bibliographic Record

C. Bourgeois 等，*Z. Phys. A – Atomic Nuclei* **333**，5–14（1989）。[原刊扫描件](../../raw/papers/gpt/query/20261209-pado-au-response/bourgeois-1989-au187-springer.pdf)为馆藏 LIT-002472，859152 字节，见[归档清单](../../raw/papers/gpt/query/20261209-pado-au-response/manifest.json)。下文用印刷页码，减 4 得 PDF 页。第 13 页文献 [5] 中的 Bourgeois 1978 衰变研究提供部分低自旋依据。

## Scope and Reading Depth

- Covered scope 见 PDF 1–10。通读正文，核对图 1–10、表 1–2 和相关引文编号，按页图复查图 1 的两部分、表 1 的列与脚注及图 3–6 的门和峰标。
- Not covered 包括文献 [13–15] 的原始转换和仪器资料、逐角净峰、分峰拟合与偏振计标定重建。

## Summary

带 2 到带 1 的 376 keV 有线偏振和方向关联比（DCO）两项测量。462 keV 只列 DCO 比 0.20(5)。紧邻的负偏振 −0.25(10) 属于结构 8 的 464 keV。带 4 到带 2 的 465 keV 又是另一条跨宇称跃迁。[表 1，印页 7](../../raw/papers/gpt/query/20261209-pado-au-response/bourgeois-1989-au187-springer.pdf#page=3)

## Method and Design Logic

作者要追踪长椭球与扁椭球结构能延续到多高自旋，并辨认侵入轨道。Strasbourg MP 串列加速器以 ¹⁹F 轰击富集度 92.5% 的 ¹⁷²Yb 靶，激发函数扫描 85–105 MeV，¹⁸⁷Au 产额在 95 MeV 最高。12 台反康普顿 HPGe 配 38 个 BaF₂，要求至少 4 个 BaF₂ 和 2 个 Ge 响应，约得 $8\times10^7$ 个符合事件。角分布取 12°、33°、90°，另用五 Ge 偏振计。DCO 取与伸展 E2 线的 33°、90° 交换角符合。图 2 的 BaF₂ 延迟窗分别增强 25 和 100 ns 异能态以上的跃迁。见第 5–8 页 §§1–3。

## Key Results

| ID | 原刊报告，能量单位为 keV | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| B89-1 | 带 2→1 的 376（497→121）给 $P=-0.10(5)$、$R=0.3(1)$。同组 544 给 $P=-0.2(1)$、$R=0.2(1)$。 | experimental-fact | direct | 第 6–7 页图 1、表 1 | single | high |
| B89-2 | 462，带 2→1，816→354，15/2⁻→13/2⁻。$P$ 栏空白，$R=0.20(5)$，作者采用 M1+E2。 | experimental-fact | direct | 图 1 上部、表 1 第 462 行 | single | high |
| B89-3 | 464，结构 8，41/2⁻→39/2⁻。$P=-0.25(10)$、$R=0.3(1)$，采用 M1+E2。下部图另有 6592→6127 的 465。 | experimental-fact | direct | 图 1 下部、表 1 第 464 行、第 9 页图 6 | single | high |
| B89-4 | 465，带 4→2，1698→1233，21/2⁺→19/2⁻。$P$ 栏空白，$R=0.6(2)$，采用 E1。同带间 565 给 $P=+0.4(2)$、$R=0.6(2)$。 | experimental-fact | direct | 图 1 上部、表 1 第 465、565 行 | single | high |
| B89-5 | 带 1、2 分别解释为 $\pi h_{9/2}$ 的优选、非优选旋称，带 4 归于 $\pi i_{13/2}$。作者据两组转动特征和顺排推断形状共存延续至约 57/2。 | author-interpretation | direct | 第 10–13 页 §§4–5，图 7–10 | single | medium |
| B89-6 | 作者转述文献 [32] 的推转壳模型给 $\pi h_{9/2}$ 对交叉频率 $\hbar\omega\approx0.40$ MeV。 | model-result | contextual | 第 12 页 §4.1 末段 | single | medium |
| B89-7 | 带 4 的实验顺排在 $\hbar\omega\approx0.23$ MeV 处突增约 $7\hbar$，带 1 增长缓慢。 | experimental-fact | indirect | 第 11 页图 9 和下方正文 | single | medium |

B89-1 至 B89-4 的高置信针对刊表读数和作者采用值。表注 b 的括号给末位误差，未拆分统计与系统项。B89-7 的顺排扣除了图 9 所用的转动参考，参数为 $18\hbar^2/\mathrm{MeV}$ 和 $88\hbar^4/\mathrm{MeV}^3$。图 10 换用 8 和 40，跨图比较要先统一参考。

## Analytical Reconstruction

1. 第 8 页图 3 是扣本底的水平 H 和垂直 V 康普顿散射示例，显示范围止于约 450 keV。图 4 上谱以 33° 的 417 开门、90° 观测，下谱交换角度，上谱标出 462 和 465。第 9 页图 5 的带 4 合谱以下划线标出 400、444 门，复峰标为 462 + 465。图 6 的结构 8 合谱另标 464。表 1 未逐行指定门和分峰方法，图 4 仅是 DCO 示例。
2. 由图 1 的整数能量，$462+233=319+376=816-121=695$ keV。465→417→462 可以连续发生，另一条 316→565 路径也可喂入 816 态。故 417 门或更上方的 400 门都能留下两个近峰。结构 8 的 4225−3762 得 463 keV，图和表标 464，保留这 1 keV 差异，按端点识别支路。
3. 若同一门、同一角组下的两条线各自取表 1 的中心比值，且两分母净计数均为正，设 465 占分母的份额为 $f$，则 $R_{\mathrm{sum}}=0.20(1-f)+0.6f$。等权即 0.40。这是条件算例，原刊未给 $f$，合谱峰高无法反推两条线的独立偏振或有符号混合比。

## Competing Interpretations and Limitations

第 11 页保留两种顺排解释，即全部来自一对 $h_{9/2}$ 质子，或参照 ¹⁸⁵Au 取质子约 $5\hbar$，余量来自弱中子顺排。后者依赖带间形变差异可忽略。第 8 页将 7219 keV 态自旋写作可能的 57/2，图 1 的两组带顶都有括号。第 12 页表 2 的 509 keV 连接及约 100 ns 半衰期约束结构 8，混合成分借用 [13] 的转换结果。以上均不能单凭带形确定低自旋 462 的 E2 份额。

## Knowledge Impact and Learning Decision

2026-12-19，supports / limits，source-only。既有 P–ADO 专题 PFC-5 对 376 偏振的摘录成立。本次补出 464 的结构归属及 465 的同能异线，给出 417 门保留双峰的级联原因。对 ¹⁸⁷Au 低自旋摆动争议，本文提供早期旋称解释与独立角关联数据，未测定 462 的混合比分支。Urban 论文第 108 页 [7] 引用本篇，引用关系只计一次。

## Agent self-audit triage

- **P0（B89-2 至 B89-4，resolved）** 已逐列对照第 7 页表 1 和第 8 页图 3、4。引用 462 时保留 $P$ 缺测，误移 464 行或把 $R$ 读成 $P$ 都会制造虚假的联合约束。
- **P1（B89-2、B89-5，remains-open）** 若定量比较不同阵列，需取回逐门两角峰面积、门宽、分峰协方差及偏振响应。若引用最高自旋，保留图 1 的暂定标记。图示峰和带顶不足以解除这两项限制。

## Extracted Pages

[图 1 两组能级](../../raw/papers/gpt/query/20261209-pado-au-response/bourgeois-1989-au187-springer.pdf#page=2) · [图 3、4 偏振与交换角谱](../../raw/papers/gpt/query/20261209-pado-au-response/bourgeois-1989-au187-springer.pdf#page=4) · [图 5、6 合谱](../../raw/papers/gpt/query/20261209-pado-au-response/bourgeois-1989-au187-springer.pdf#page=5)
