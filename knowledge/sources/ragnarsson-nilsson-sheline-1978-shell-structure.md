---
type: source
title: "Ragnarsson, Nilsson and Sheline 1978 - Shell structure in nuclei"
aliases: [Ragnarsson 1978 shell structure review]
created: 2026-09-21
updated: 2026-09-21
status: ai-draft
review_status: unreviewed
source_type: review
reading_depth: deep-read
title_original: "Shell Structure in Nuclei"
authors: [I. Ragnarsson, S. G. Nilsson, R. K. Sheline]
journal: "Physics Reports"
year: 1978
citation_key: "ragnarsson_1978_generic-shell-nuclei"
volume: 45
pages: "1-87"
pii: "0370-1573(78)90004-2"
canonical_source: "Ragnarsson, Nilsson & Sheline, Phys. Rep. 45, 1-87 (1978)"
library_file: "raw/papers/gpt/learning-daily/20260920-PREPLAN-high-spin-library/review/1978_Ragnarsson et al_Shell structure in nuclei.pdf"
raw_file: "raw/papers/gpt/learning-daily/20260920-PREPLAN-high-spin-library/review/1978_Ragnarsson et al_Shell structure in nuclei.pdf"
raw_sha256: "c0c83854dec7ca897f640f637252646feb65bc03fde5f45ca77d6c0f206d1153"
nuclei: [generic, actinides, light-nuclei, intermediate-mass, superheavy]
reactions: [generic-shell-structure]
experiments: [mass-systematics, spectroscopy, high-spin-spectroscopy]
models: [harmonic-oscillator, modified-oscillator, Strutinsky, Nilsson, shell-correction]
observables: [magic-number, shell-gap, deformation, shape-isomer, superdeformation, high-spin-stability]
methods: [microscopic-macroscopic, shell-correction, mean-field]
tags: [shell-structure, magic-numbers, Strutinsky, Nilsson, deformation, high-spin]
---

# Shell structure in nuclei

## Bibliographic Record

- I. Ragnarsson, S. G. Nilsson & R. K. Sheline, *Physics Reports* **45**, 1–87 (1978), PII `0370-1573(78)90004-2`.
- 规范文件：`raw/papers/gpt/learning-daily/20260920-PREPLAN-high-spin-library/review/1978_Ragnarsson et al_Shell structure in nuclei.pdf`。

## Scope and Reading Depth

- PDF pp.1–87 fully read by sections: spherical/deformed shell effects, harmonic/modified oscillator and realistic potentials, Strutinsky shell correction, axial/reflection asymmetry, diffuseness, experimental comparisons, shape isomers, intermediate-mass nuclei, high-spin shell structure and superheavy stability.
- Not covered: cited primary datasets and post-1978 developments.

## Key Results

印刷 p.15（PDF15）指出，按奇偶质量差约束的配对能起伏在计算中与壳修正起伏反相，对细结构与粗结构的削弱程度不同。印刷 p.61（PDF61，Sec. 5.3.3）把稀土区的平衡形变部分归于球形构型处的高能脊及周围势能谷。这两处是所选势能与配对模型的解释，支持分别考察局域壳隙与相对构型能量。

- The review frames magic numbers and deformation as the same quantal shell phenomenon: level bunching and enhanced binding produce spherical or deformed stability. Standard spherical magic numbers `2,8,20,28,50,82,126` arise from spin–orbit-modified shell structure (PDF pp.3–15).
- Harmonic/modified oscillator and realistic Nilsson potentials generate shape-dependent shell gaps; the shell-correction method combines a smooth liquid-drop energy with microscopic single-particle corrections to map potential-energy surfaces (PDF pp.6–26).
- Axial asymmetry (`γ`), reflection asymmetry (`β3`) and radial diffuseness alter shell gaps and can stabilize triaxial, octupole, superdeformed, shape-isomeric and superheavy configurations (PDF pp.27–41, 62–73).
- Experimental comparisons use masses, separation energies, 2+ energies, deformation, isomerism, fission barriers and high-spin band termination/superdeformation; high-spin shell effects are treated as rotating-frame configuration stability rather than direct shape measurement (PDF pp.42–82).

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| RS78-1 | Shape-dependent shell gaps can stabilize non-spherical minima and high-spin configurations. | review-synthesis | review | PDF pp.6–41, 74–82 | true |
| RS78-2 | Strutinsky shell corrections connect single-particle levels to mass/deformation/fission observables. | model-result | review | PDF pp.14–26 | true |
| RS78-3 | Experimental shell-effect signatures are indirect and must be separated from model shape labels. | evidence-boundary | review | PDF pp.42–82 | false |

## Summary

Ragnarsson, Nilsson and Sheline provide the historical shell-correction backbone for understanding magic numbers, deformation, shape coexistence and high-spin stability. It complements Åberg–Flocard–Nazarewicz by emphasizing shell-gap systematics and observables while retaining the same intrinsic-model boundary.

## Competing Interpretations and Limitations

- Harmonic/modified oscillator, Nilsson and shell-correction predictions depend on potential, diffuseness, pairing and smoothing parameters.
- Mass/deformation/2+ systematics support shell effects indirectly; they do not uniquely identify a triaxial, octupole or superdeformed laboratory band.
- The review predates modern self-consistent EDF, projection and high-statistics spectroscopy; numerical examples are historical context, not current constants.

## Analytical Reconstruction and Self-Audit

| ID | 审核项 | Agent 判断 | Evidence / locator | 审核状态 |
|---|---|---|---|---|
| RS78-AR-1 | Shell chain | Potential/single-particle spectrum → shell correction → PES/minimum → mass, deformation, fission or high-spin observables. | PDF Secs.2–5 | self-checking |
| RS78-AR-2 | Shape transfer | Deformation-dependent shell gaps are intrinsic model outputs; laboratory interpretation needs observables and configuration mapping. | PDF Secs.3–7 | active-L3 |

## Knowledge Impact and Learning Decision

- Effect: `supports` [[shell-effects-and-deformation]], [[rotating-mean-field]], [[triaxial-deformation]], [[octupole-deformation]], [[triaxial-shape-coexistence]], [[superdeformation]].
- Review state: Codex self-audited; not `human-reviewed`.

## Human Review Triage

### P0

- `RS78-P0-1`: Retain review lineage and model-parameter boundaries; do not quote historical shell-gap predictions as direct modern evidence.

## Extracted Pages

- Concept: [[shell-effects-and-deformation]]。

## 后续研究笔记（暂定推理）

- [[pseudo-su3-breakdown-and-oblate-prolate-coexistence|伪SU(3)四极集体性在质子滴线核中的突发性破缺与扁椭—长椭形状共存：68Se对决76Sr/80Zr微观机制]]
- [[np-pairing-competition-and-fermi-mismatch-quenching|同位旋标量（T=0）与同位旋矢量（T=1）中子—质子配对竞争与跨区猝灭：Sarma-Clogston费米面失配崩塌、Wigner能与92Pd自旋对齐相界]]
- [[nuclear-incompressibility-tin-softness-and-qpvc|核物质不可压缩系数跨质量区迁移失效与'锡核偏软'之谜：准粒子—振动耦合（QPVC）动态自能与对称不可压缩系数K_tau微观解析]]
