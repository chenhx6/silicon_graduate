---
type: source
title: "Frauendorf et al. 2026：TPSM E2 矩阵元与形状涨落"
aliases: [Frauendorf 2026 TPSM E2 matrix elements, TPSM shape fluctuations]
created: 2026-12-20
updated: 2026-12-20
status: ai-draft
source_type: theoretical-preprint
reading_depth: read
title_original: "Systematic study of E2 matrix elements in the framework of the Triaxial Projected Shell Model"
authors: ["S. Frauendorf", "S. P. Rouoof", "G. H. Bhat", "S. Jehangir", "N. Nazir", "K. Qureshie", "N. A. Rather", "J. Sheikh"]
journal: "arXiv preprint"
year: 2026
arxiv: "2609.10431v1"
canonical_source: "arXiv:2609.10431v1"
citation_key: Frauendorf2026_TPSME2MatrixElements
citation_key_origin: arxiv-record
raw_file: "raw/papers/gpt/query/20261106-spin-invariant-precedents/focused-sidecar/frauendorf2026-systematic-tpsm-2609.10431v1.pdf"
raw_sha256: "6e1b9034a069db91c888369e616c5740bdf0352390df8be1f57c2724c72c853e"
raw_storage_status: archived-local
archive_required: true
nuclei: [70Ge, 72Ge, 74Ge, 76Ge, 76Se, 78Se, 80Se, 82Se, 100Mo, 104Ru, 110Pd, 168Er, 184Pt, 186Os, 188Os, 190Os]
models: [triaxial-projected-shell-model, configuration-mixing]
observables: [E2-reduced-matrix-elements, Q2, cos3delta, shape-dispersion, gamma-band-staggering]
methods: [angular-momentum-projection, TPSM, Kumar-Cline-invariants]
tags: [TPSM, E2-matrix-elements, gamma-softness, gamma-rigidity, configuration-mixing, source-dependence]
---

# Frauendorf 2026：TPSM E2 矩阵元与形状涨落

## Bibliographic Record

S. Frauendorf 等，*Systematic study of E2 matrix elements in the framework of the Triaxial Projected Shell Model*，arXiv:2609.10431v1。当前使用本地 6 页原始预印本。该稿与 Rouoof 2025 属同一 TPSM 研究链，正文明确回引前作，不能作为独立重复实验或独立理论验证计数。

## Scope and Reading Depth

- Completed reading_depth: `read`
- Covered scope: 全部 6 页、TPSM 基底与投影、图 1–11、E2 矩阵元、Kumar–Cline 不变量、组态混合和结论。
- Not covered: 未重跑 TPSM，未读取其引用实验原文，也未建立正式期刊版本身份。
- Coverage caveats: 本文是理论预印本，所有形状标签和矩阵元结果均为模型输出或与既有 COULEX 数据的比较。

## Paper Question and Scientific Motivation

作者研究扩展 E2 矩阵元集合如何在 TPSM 中描述不同核素的轴对称、γ-rigid 和 γ-soft 特征，并分析多准粒子组态混合如何改变最终 E2 网络和形状涨落。

## Method and Design Logic

TPSM 以三轴 Nilsson–BCS 准粒子基底为输入，使用三维角动量投影和多准粒子组态混合。轴向形变来自实验 (B(E2)) 或自洽计算，非轴形变调节到 γ-band 带头。偶偶核基底包括零、两准粒子和四准粒子投影态。E2 矩阵元从混合后的投影波函数计算，使用有效质子/中子电荷。

作者用 Kumar–Cline 型不变量定义

\[
\langle Q^2\rangle,
\qquad
\langle Q^3\cos3\delta\rangle,
\qquad
\langle\cos3\delta\rangle,
\]

并计算 (sigma(Q^2)) 与 (sigma(\cos3\delta)) 来描述形状涨落。

## Summary

Frauendorf 2026 复用并扩展 Rouoof 2025 的 TPSM E2 网络研究。它更明确地展示，固定三轴平均场本身可以给出 γ-rigid 的 γ-band staggering，而加入多准粒子组态后，E2 矩阵元不变量可以表现为 γ-soft。作者因此把能量 staggering 与 E2 不变量视为不同诊断量，不能简单互相替代。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | confidence |
|---|---|---|---|---|---|
| F26-MOD-01 | TPSM 通过三轴基底、角动量投影和零/二/四准粒子组态混合计算 E2 矩阵元。 | model-definition | direct-original | PDF pp.1–3, Eqs.(1)–(8) | high |
| F26-INV-01 | 二阶和三阶 Kumar–Cline 不变量以及 (sigma(Q^2))、(sigma(\cos3\delta)) 用于描述平均形变、平均三轴性和形状涨落。 | method-definition | direct-original | PDF pp.4–5, Eqs.(10)–(14) | high |
| F26-MIX-01 | 仅使用准粒子真空的 TPSM 会给出特定 γ-band staggering，而加入准粒子组态混合后可以产生与 γ-soft 不变量相符的形状涨落。 | model-result-and-author-interpretation | direct-original | PDF pp.2–5, Figs.2,7–11 | high |
| F26-CONTR-01 | Rouoof 2025 的相关 E2 网络结果是本稿明确依赖的前作，二者不能计为独立模型验证。 | source-dependence | direct-original | PDF p.6, references and text | high |
| F26-LIM-01 | γ-band staggering 与 E2 不变量可能给出不同的 γ-soft/γ-rigid 分类。 | limitation-and-author-interpretation | direct-original | PDF pp.4–6, Figs.2,9–10 and conclusion | high |

## Nuclear Structure Information

- TPSM 的固定平均场 (gamma) 是输入，最终波函数的 E2 不变量是组态混合后的输出。
- 组态混合可以生成形状涨落，使 E2 不变量呈现 γ-soft 特征。
- 能量 staggering 受 γ-band 与激发 0+、准粒子带之间的能级排斥影响，不能被视为只由内禀 γ 软硬决定。

## Authors' Interpretation

作者认为，TPSM 能同时描述固定平均场和微观组态混合造成的形状涨落。对 Os 同位素，γ-band staggering 的软/刚标签与 E2 不变量给出的标签可能不同，作者将其归因于集体模型与微观组态混合的诊断差异。

## Competing Interpretations and Limitations

- 本稿与 Rouoof 2025 共享 TPSM 研究链和部分作者，不能重复计为独立证据。
- 三轴形变参数是模型输入，E2 不变量是模型输出，二者不能直接视为两个独立实验观测。
- γ-band staggering 的分类依赖能级排斥和激发 0+ 结构，E2 不变量依赖矩阵元网络。两类指标不一致时，不能单独宣布某一指标错误。
- 本稿研究偶偶核，不能直接迁移到 odd-A Ba 或 A≈130 粒子—芯体系。

## Analytical Reconstruction

| ID | 分析项 | Agent 判断 | Evidence / locator | 反证或适用限制 |
|---|---|---|---|---|
| AR-1 | 来源依赖 | F26 是 Rouoof 2025 TPSM E2 研究链的延伸，增强方法说明但不增加独立来源数。 | PDF p.6 references and body | 不能把 F26 与 R25 当作两次独立理论确认。 |
| AR-2 | 形状诊断差异 | E2 不变量与 γ-band staggering 测量不同物理层面，差异可由准粒子组态混合产生。 | F26 pp.2–6, Figs.2,7–11 | 仍是模型解释，需要实验矩阵元网络支持。 |
| AR-3 | odd-A 迁移 | 可迁移的是“输入形变、组态混合和输出不变量必须分层”原则。具体偶偶核数值不能迁移。 | TPSM model description | odd-A 需要额外奇粒子基底和粒子—芯耦合。 |

## Knowledge Impact and Learning Decision

- Existing Wiki understanding: Rouoof 2025 已限制 E2 网络覆盖和组态混合影响。
- Effect of this source: `supports` the distinction between input gamma, energy staggering, and E2-invariant output, while `limits` independent evidence counting.
- Persistence decision: source-only plus quadrupole-invariant research-note update.

## Related Knowledge and Project Relations

| Relation type | Target | Specific relation |
|---|---|---|
| `supports` | [[quadrupole-invariant-network-coverage-boundary]] | 提供组态混合使固定平均场产生 γ-soft E2 不变量的独立定位。 |
| `limits` | [[rouoof-2025-e2-matrix-elements]] | F26 与 R25 属同一 TPSM 研究链，不能重复计数。 |
| `competing-interpretation` | [[lawrie-orce-2025-simple-e2-ratios]] | 简单 E2 比值、完整不变量和 TPSM 组态混合是不同诊断层次。 |

## Agent self-audit triage

### P0

P0: none identified. 版本、原件哈希、关键图表和来源依赖已核对。

### P1

- F26 形状标签是模型输出。它不能直接证明实验核的 γ-rigid 或 γ-soft。
- F26 与 R25 共享研究链，来源独立性必须标为 dependent。

### P2/P3

- 未建立正式期刊版本身份，未重跑 TPSM 或读取底层 COULEX 原始实验。

## Extracted Pages

- PDF pp.1–3：TPSM 基底、组态混合和 E2 矩阵元。
- PDF pp.4–5：Kumar–Cline 不变量、图 7–11 和形状涨落。
- PDF p.6：总结与参考文献依赖。
