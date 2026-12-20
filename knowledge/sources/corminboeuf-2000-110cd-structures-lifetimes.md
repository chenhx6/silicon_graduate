---
type: source
title: "Corminboeuf et al. 2000：110Cd 能级、寿命与三声子结构"
aliases: [Corminboeuf 2000 110Cd structures lifetimes]
created: 2026-12-20
updated: 2026-12-20
status: ai-draft
source_type: doctoral-thesis-and-primary-results
reading_depth: read
title_original: "Study of 110Cd using (n,n'γ) reaction and 114Te using (α,2nγ) reaction"
authors: ["Frédéric Corminboeuf"]
institution: "Université de Fribourg"
year: 2000
canonical_source: "Corminboeuf PhD thesis (2000), public PDF"
citation_key: Corminboeuf2000_110Cd_StructuresLifetimes
citation_key_origin: local-original
raw_file: "raw/papers/gpt/query/20261220-110cd-corminboeuf/corminboeuf-2000-110cd-structures-lifetimes.pdf"
raw_sha256: "ed25598dfc86aafd4ee272ee48e5b0a5cb2bd8c7c0fb69364c5933bacd038447"
raw_storage_status: archived-local
archive_required: true
nuclei: [110Cd, 114Te]
reactions: ["110Cd(n,n'γ)", "114Te(α,2nγ)"]
experiments: ["University of Kentucky Van de Graaff"]
models: ["DSAM", "IBM U(5)-O(6)", "IBM-2 configuration mixing"]
observables: ["lifetime", "B(E2)", "B(M1)", "B(E1)", "angular distribution"]
methods: ["inelastic neutron scattering", "DSAM", "gamma-ray excitation function", "angular distribution"]
tags: [110Cd, lifetime, three-phonon, intruder, octupole, collectivity, DSAM]
---

# Corminboeuf 2000：110Cd 能级、寿命与三声子结构

## Bibliographic Record

Frédéric Corminboeuf，*Study of 110Cd using (n,n'γ) reaction and 114Te using (α,2nγ) reaction*，PhD thesis，Université de Fribourg，2000。本文使用公开 83 页 PDF 中的 110Cd 章节及附印论文，文件 SHA-256 为 `ed25598dfc86aafd4ee272ee48e5b0a5cb2bd8c7c0fb69364c5933bacd038447`。

## Scope and Reading Depth

- Completed reading_depth: `read`
- Covered scope: 110Cd 引言与实验方法、INS/DSAM 原理、图 2.2、三声子附印论文、寿命表 II–IV、B(E2) 比较和结论。114Te 章节仅作身份范围检查。
- Not covered: 未重跑 DSAM 或 CINDY，未取得原始角分布、停止本领输入和完整 covariance。
- Coverage caveats: 本论文包含期刊附印稿和学位论文解释，数据谱系与附印论文共用实验，不能重复计数为两次独立采集。

## Paper Question and Scientific Motivation

作者用 (^{110}mathrm{Cd}(n,n'\gamma)) 实验测量低自旋激发态的寿命和跃迁几率，检验 110Cd 的振动/三声子结构是否保持集体性，并研究 intruder 与 octupole-quadrupole coupled states。

## Method and Design Logic

实验使用 3H(p,n)3He 产生 1–5 MeV 中子，测量 γ-ray excitation functions 和 40°–153° 角分布。DSAM 根据

\[
E_\gamma(\theta)=E_0[1+\beta F(\tau)\cos\theta_\gamma]
\]

提取寿命。作者使用 Winterbon stopping formalism，并用同时采集的放射源线校准小 Doppler shift。INS 的优势是低自旋、近阈值布居且没有带电粒子 Coulomb barrier。

## Summary

Corminboeuf 2000 提供了 110Cd 三声子候选、intruder 态和 octupole 态的直接寿命与 (B(E2)) 比较。三声子候选的寿命测量支持部分集体性，但若干高激发态的寿命仍是限值或受旁支影响。作者用 U(5)、U(5)-O(6) 和 IBM-2 configuration mixing 比较实验 (B(E2))，并强调配置混合对弱分支的重要性。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | confidence |
|---|---|---|---|---|---|
| CO00-EXP-01 | 110Cd(n,n'γ) 使用中子激发函数和角分布，DSAM 提取低自旋及三声子候选寿命。 | experimental-method | direct-original | Thesis pp.11–15, Chapter 2 | high |
| CO00-3PH-01 | 2355.8 keV 的 (2^+_{3ph}) 态观测到 624.5 keV 到 (0^+_{2ph}) 的新分支，并同时保留 1697.9 keV 到 (2^+_{1ph}) 的强分支。 | experimental-fact | direct-original | PRL reprint pp.25–27, Table I, Fig.1 | high |
| CO00-3PH-02 | 三声子候选寿命约为 1.20(35) ps、0.97(23) ps、0.51(10) ps 和 0.58(22) ps，分别对应 2162.8、2220.1、2355.7 和 2480.0 keV。 | lifetime-result | direct-original | PRL reprint p.27 Table III | medium-high |
| CO00-3PH-03 | 实验 (B(E2)) 与 harmonic vibrator、U(5)、U(5)-O(6) 和 IBM-2 configuration mixing 比较。弱分支和 2355.8 keV→624.5 keV 连接由更复杂的 configuration mixing 更好描述。 | model-comparison | direct-original | PRL reprint p.27 Table IV and discussion | high |
| CO00-METHOD-01 | DSAM/INS 的优势是低自旋、近阈值布居和无需 Coulomb barrier，角分布与 excitation function 还可帮助区分能级和多极性。 | author-method-interpretation | direct-original | Thesis pp.11–15 | high |
| CO00-LIM-01 | 作者指出高于 (J=7) 的 states 在该 INS 方法中难以布居，因此更高多声子结构仍缺寿命核验。 | evidence-boundary | direct-original | Thesis conclusion p.73 | high |

## Nuclear Structure Information

- 110Cd 的三声子候选包括 2162.8、2220.1、2355.8 和 2480.0 keV 一组正宇称态。
- 1473.1/1783.5/2287.5 keV 附近形成 intruder 结构候选，寿命用于区分 U(5)-O(6) 与配置混合解释。
- 2078.8、2539.7 keV 等负宇称态用于 octupole-quadrupole coupled 结构讨论。
- 该实验覆盖低自旋和中低激发能，不能替代 Piiparinen 1993 的 yrast 高自旋 recoil-distance 寿命表。

## Authors' Interpretation

作者认为 110Cd 仍保留明显的三声子集体性，并且 IBM-2 configuration mixing 比纯 harmonic vibrator 或单纯 U(5) 更能描述弱分支。intruder 态与 U(5)-O(6) 模型具有一定一致性。结论来自 INS/DSAM 的寿命与模型比较，不能直接改写为 AMR 证据。

## Competing Interpretations and Limitations

- 该文的三声子讨论与 110Cd AMR 高自旋 yrast 研究属于不同自旋和能区。不能用低自旋三声子寿命直接替代 Piiparinen 1993 的高自旋寿命。
- DSAM 依赖 stopping、角分布和 feeding。表 III 的寿命误差和上限不能直接与 INGA/DSAM 的高自旋 sidefeeding 合同混用。
- 论文和附印 PRL 共用实验谱系，不能按两个出版载体计数为独立测量。
- U(5)-O(6) 和 IBM-2 解释是模型比较，不能单独证明静态 γ-soft 或形状共存。

## Related Knowledge and Project Relations

| Relation type | Target | Specific relation |
|---|---|---|
| `methodological-bridge` | [[piiparinen-1993-110cd-yrast-lifetimes-extract]] | 提供可读的 110Cd INS/DSAM 寿命方法和低自旋对照，不能替代 Piiparinen 的高自旋完整表。 |
| `limits` | [[roy-2011-cd110-systematics-antimagnetic]] | 低自旋三声子/振动强度不能直接迁移为 Cd AMR 高自旋证据。 |
| `supports` | [[experimental-claim-boundaries]] | 说明寿命、feeding、模型解释和形状标签需要分层。 |

## Agent self-audit triage

### P0

P0: none identified. 原件身份、实验方法、Table III/IV 和寿命范围已核对。

### P1

- 三声子寿命受 DSAM/INS 方法与可能 feeding 影响，不能迁移为 110Cd yrast AMR 证据。
- Piiparinen 1993 的完整全文仍缺，Corminboeuf 2000 只能填补相邻实验和低自旋寿命层。

### P2/P3

- 未重跑 CINDY、DSAM stopping 或 IBM-2 程序，未取得原始事件和 covariance。

## Extracted Pages

- Thesis pp.11–15：110Cd INS/DSAM 实验方法。
- Thesis p.14：部分能级与 3-phonon/intruder/octupole 结构图。
- PRL reprint pp.25–28：三声子实验、Table III/IV、寿命与 B(E2) 比较。
- Thesis p.73：结论与高自旋布居限制。
