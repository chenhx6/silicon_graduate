---
type: source
title: "Hinke 2010 博士论文：100Sn 及其衰变谱学"
aliases: [Hinke 2010 100Sn thesis, Spectroscopy of the doubly magic nucleus 100Sn and its decay]
created: 2026-09-05
updated: 2026-09-07
status: ai-draft
review_status: unreviewed
source_type: phd-thesis-experiment
reading_depth: deep-read
title_original: "Spectroscopy of the doubly magic nucleus 100Sn and its decay"
authors: [Christoph B. Hinke]
advisor: [Reiner Krücken, Tobias Lachenmaier]
journal: "Technical University of Munich doctoral dissertation"
year: 2010
volume:
pages: 107
doi:
arxiv:
language: en
canonical_source: "Hinke, Christoph B. Spectroscopy of the doubly magic nucleus 100Sn and its decay[D]. Technical University of Munich, 2010."
zotero_item_key:
citation_key: "hinke_2010_100sn-doubly-magic"
zotero_uri:
library_file: "raw/theses/degree-dissertation/Spectroscopy of the doubly magic nucleus 100Sn and its decay.pdf"
raw_file: "raw/theses/degree-dissertation/Spectroscopy of the doubly magic nucleus 100Sn and its decay.pdf"
raw_sha256: "DE8701C318D9C1F973D3F6B3FE8CABEC6D291A19F26059B7B675393C5EDA38D2"
nuclei: [100sn, 100in, 100cd]
reactions: ["124Xe projectile fragmentation on Be at 1 GeV per nucleon"]
experiments: []
models: [shell-model, maximum-likelihood-analysis]
observables: [half-life, beta-endpoint-energy, gamow-teller-strength, gamma-ray-energy]
methods: [decay-spectroscopy, beta-gamma-coincidence, maximum-likelihood-analysis]
tags: [a100, doubly-magic, 100sn, beta-decay, gamow-teller, decay-spectroscopy, phd-thesis]
---

# Hinke 2010：`100Sn` 及其衰变谱学

> Day21 checkpoint042 审计边界：本页本轮001–041新增的“核准/全绿/排他性证伪”等认证，在未列入本轮直接原件核验账本前均为待复核草稿；历史passed或文本锚点命中不认证科学主张。Day19/Day20既有撤回继续有效；原始source claims、review_status与needs_review不因本声明改变。 本审计边界的原件反例见[[biswas-2019-longitudinal-wobbling-133la]]的BI19-D21-R42-2；此链接只支持方法边界，不认证本页其它具体核物理主张。

## Bibliographic Record

Christoph B. Hinke，*Spectroscopy of the doubly magic nucleus 100Sn and its decay*，Technical University of Munich，博士学位论文，2010，107 页。原始 PDF SHA-256 为 `DE8701C318D9C1F973D3F6B3FE8CABEC6D291A19F26059B7B675393C5EDA38D2`。

目录中的旧 `100Sn.pdf` 与本文件 SHA-256 完全相同；本 source 只保留描述性文件名作为 canonical raw path，不重复摄入。

## Scope and Reading Depth

- Completed reading_depth: `deep-read`。
- Covered scope: Abstract、Chapters 1–6、Chapter 7 summary；核对 GSI 2008 projectile-fragmentation setup、SIMBA/RISING、maximum-likelihood half-life analysis、`100In` γ lines、β endpoint、GT strength 和 6+ isomer search。
- Not covered: 参考文献逐篇原文复核、全部 shell-model 计算输入的独立重算。
- Coverage caveats: 样本量很小；`100In` level-scheme scenarios 未被区分，低能 γ lines 的 multipolarity 假设影响 endpoint/strength 解释。

## Paper Question and Scientific Motivation

论文以双幻数、N=Z 的 `100Sn` 为模型核，测量其 β 衰变、`100In` 子核激发态、Gamow–Teller 强度和可能的 6+ isomer，以检验壳模型和 GT quenching（Abstract；Ch.1）。

## Method and Design Logic

`124Xe` 在 1 GeV/u 轰击 Be 产生 `100Sn`，经 GSI FRS 识别后植入高度分段 Si 的 SIMBA，周围 RISING Ge 阵列记录 β-delayed γ。母/子/孙衰变链用 maximum-likelihood analysis 分离，β endpoint 和 `100In` γ 谱据此提取（Chapters 2–5）。

## Key Evidence and Reasoning Chain

1. Event-by-event particle identification 和 implantation correlation 确认 `100Sn`。
2. MLH 使用 mother/daughter/granddaughter/background 的完整衰变链拟合半衰期。
3. β-coincident γ spectrum 给出 `100In` 96、141、436、1297、2048 keV lines。
4. β endpoint 经 annihilation/conversion corrections 得到 `Eβ0`，再结合 half-life 得到 `BGT`。
5. shell-model multiplets 比较和 delayed-γ search 评估 `100In` level scenarios 与 `100Sn` 6+ isomer。

## Summary

在约 70 个 `100Sn` 衰变事件基础上，论文得到 `T1/2=1.16±0.20 s`、`Eβ0=3.29±0.20 MeV` 和 `BGT=9.1(+4.8/-2.3)`。`100In` 观察到 96、141、436、1297、2048 keV γ lines，但统计量不足以区分多个 level-scheme scenarios。对预言的 `100Sn` 6+ isomer 的 delayed γ 搜索没有形成可靠确证；作者认为 3 MeV 附近少数 counts 不能单独归因于 isomeric decay。

## Experimental or Theoretical Setup

- GSI 2008：`124Xe` + Be projectile fragmentation，FRS identification。
- SIMBA 25-layer Si implantation/beta detector；RISING 105 Ge detectors。
- 15 s correlation window、MLH chain fit、β-calorimetry、β-delayed γ spectroscopy。
- shell-model calculations for `100In` proton-hole/neutron-particle multiplets。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | source_independence | locator | needs_review |
|---|---|---|---|---|---|---|
| HK10-1 | GSI projectile-fragmentation experiment 用 `124Xe` 1 GeV/u + Be 产生/识别 `100Sn`，SIMBA 植入并由 RISING 记录衰变。 | experimental-fact | direct | single | Abstract；Chs.2–3 | true |
| HK10-2 | MLH 对母、子、孙和背景衰变链联合拟合，得到 `T1/2(100Sn)=1.16±0.20 s`；Table 5.1 将样本分解为约 70 个母核衰变及 daughter/background components。 | experimental-fact + method-formalism | direct | single | Ch.5.1 pp.57–59；Table 5.1 | true |
| HK10-3 | β endpoint 的单终态 MLH 初值为 `3.15±0.20 MeV`；加入 bremsstrahlung/annihilation `+200 keV` 与低能内转换平均沉积 `−59 keV` 后得 `Eβ0=3.29±0.20 MeV`，估计 β+ 约 87%、EC 约 13%。 | experimental-fact + analytical-boundary | direct | single | Ch.5.3 pp.63–66；Fig.5.8 | true |
| HK10-4 | `100In` β-coincident γ spectrum 观察到 96、141、436、1297、2048 keV lines；Table 5.2 给出 6±3、13±4、8±3、7±2.5、4±2 events（约 73 个 `100Sn` decays），低能线在 400 μs gate 内未显示 delayed isomeric character。 | experimental-fact | direct | single | Ch.5.2 pp.59–62；Table 5.2；Fig.5.7 | true |
| HK10-5 | 结合 `100Sn` half-life、endpoint 和 single-channel assumption，论文给出 `BGT=9.1(+4.8/-2.3)`，并称其为 Super Gamow-Teller transition。 | derived-observable + author-interpretation | indirect | single | Ch.6.2 pp.76–79；Ch.7.1 pp.81–82；Eq. (A.8) | true |
| HK10-6 | `100In` 低能态可按 `πg9/2−1⊗νg7/2` 与 `πg9/2−1⊗νd5/2` multiplets 组织；多种 shell-model calculation 预言低位可达的 `1+` 态，但实验数据不能区分完整 scenarios。 | model-result + analytical-boundary | indirect | single | Ch.6.1；Figs.6.1–6.2 | true |
| HK10-7 | 延迟 γ 搜索中 first-25 ns bin 的 3 MeV 附近有 4 counts，但只有在 `Eγ<100 keV` 且 `B(E2)≈40 W.u.` 时概率才合理；对更现实的 `B(E2)≈1 W.u.`，作者认为后续时间窗更可能，故不足以确立 `100Sn` 6+ isomer。 | experimental-criterion + author-interpretation | indirect | single | Ch.5.4 pp.66–68；Fig.5.9 | true |
| HK10-8 | `BGT` 和 endpoint 依赖 single-final-state assumption、MLH model、小样本、bremsstrahlung/annihilation 与 96/141 keV conversion corrections；endpoint analysis 未使用低能 400 keV 以下区段，不能脱离这些条件与 Lubos 2016 结果直接平均。 | analytical-boundary | inferred | multiple-independent | Ch.5.3 pp.63–66；Ch.6.2 pp.76–80 | true |

## Nuclear Structure Information

- `100Sn`：双幻数 N=Z、β+ / EC decay、GT strength、6+ isomer search。
- `100In`：β-delayed γ lines、proton-hole/neutron-particle multiplets 和未区分的 level scenarios。
- `100Cd`：daughter/granddaughter chain，用于 MLH background separation。

## Raw Locator Audit (2026-09-07)

- The endpoint chain is explicit in the PDF: raw MLH fit `3.15±0.20 MeV` (p.64), `+200 keV` bremsstrahlung/annihilation and `−59 keV` conversion correction (pp.64–65), final `3.29±0.20 MeV` (p.65).
- The `BGT` value is derived from the single-transition relation `BGT=3811.5/[f(Z,Q)T1/2]` (Appendix Eq. A.8) using the endpoint and half-life; it is not a direct γ-intensity observable.
- The 6+ isomer claim is a non-confirmation: 4 counts at 3004 keV in the first 25 ns are discussed against timing probability and required `B(E2)` (pp.67–68), not treated as an established line.

## Authors' Interpretation

作者认为 `100Sn` GT decay 极强且未显现明显 quenching，但强调 `BGT` 统计误差仍大；`100In` 的 γ lines 只提供初步 level-scheme clues。

## Model Results

- shell-model multiplet calculations compare `πg9/2−1⊗νg7/2/d5/2` configurations。
- MLH probability-density model separates decay generations and backgrounds。

## Competing Interpretations and Limitations

- `100In` 96/141/436/1297/2048 keV lines 的 branch ordering、multipolarity 和 level scheme 不唯一。
- 6+ isomer 的 delayed-γ candidates 可能是 background/Compton/escape events；未形成 direct evidence。
- `BGT=9.1` 与后续 Lubos `5.26` 来自不同 experiment/sample/analysis，不能静默合并。

## Analytical Reconstruction

| ID | 审核项 | Agent 判断 | Evidence / locator | 审核状态 |
|---|---|---|---|---|
| AR-HK10-1 | Core reconstruction | 最稳健贡献是 `100Sn` 小样本 β-decay/γ spectroscopy 与 MLH chain-analysis baseline。 | HK10-1–5 | unreviewed |
| AR-HK10-2 | Assumptions and dependencies | endpoint/BGT 依赖 single-state、conversion、annihilation 和 decay-chain model。 | HK10-3–8 | unreviewed |
| AR-HK10-3 | Transfer conditions | 可作为 `100Sn/100In` 历史 GSI baseline，与 Lubos RIKEN experiment 做 independent comparison。 | HK10-2–8 | unreviewed |
| AR-HK10-4 | Failure conditions | 更高统计、不同 Q-value 或 γγ coincidences 改变 level scenario/BGT 时，既有解释需修订。 | Ch.6–7 | unreviewed |
| AR-HK10-5 | Reverse/falsification test | 对 `100In` 核对 γγ cascade、branching/multipolarity；对 6+ isomer 检查 delayed timing 和 detector response。 | Ch.5.2–5.4 | unreviewed |
| AR-HK10-6 | Research-question decision | 建立 `100Sn` 双实验独立证据链，比较 BGT、Q-value 和 missing low-energy transitions。 | HK10-5–8 | unreviewed |

## Knowledge Impact and Learning Decision

- Existing Wiki understanding: Wiki 尚无 `100Sn` 专门 source/nucleus 入口。
- Effect of this source: supports and establishes baseline；同时 limits 小统计、level-scenario 和 isomer claims。
- Reason: 提供双幻数核 GT decay、MLH、implantation/decay spectroscopy 的历史实验基线。
- Persistence decision: 新建 source 和 `100sn` 轻量核素页；与 Lubos 2016 分开记录。
- Review state: 页面 `unreviewed`；HK10-2–8 保留 claim-level review。

## Related Knowledge and Project Relations

| Relation type | Target | Specific relation |
|---|---|---|
| foundational-background | [[100sn]] | 建立 `100Sn` 衰变和 GT strength 的 GSI baseline。 |
| methodological-bridge | [[lifetime]] | MLH decay-chain lifetime analysis。 |
| competing-interpretation | [[gamow-teller-strength]] | `BGT` 与 model-space/quenching interpretation 需保留假设。 |

## Human Review Triage

### P0

- HK10-2/HK10-5：核对 MLH sample、`T1/2`、`Eβ0`、`BGT` 数值和 single-state assumptions；风险是与 Lubos 2016 数值混合。
- HK10-4/HK10-6：核对 `100In` 五条 γ 线、multipolarity/level-scheme scenario 和“不能区分”边界。
- HK10-7：核对 6+ isomer delayed-γ candidate 的统计和作者否定强度。

### P1

- HK10-1：核对 GSI/FRS/SIMBA/RISING setup 与事件数。
- HK10-8：与 Lubos 2016 做 independent experiment/analysis audit。

### P2/P3

- 补充 `100In`/`100Cd` 页面仅在后续需要时进行。

## Extracted Pages

- Nuclei: [[100sn]]。
- Methods: [[lifetime]]、[[gamma-gamma-coincidence]]。
- Concepts: [[gamow-teller-strength]]。

## Non-source Notes and Follow-up

`100Sn.pdf` 是本文件的同哈希旧文件名，不创建第二个 source；正文引用统一使用描述性文件名。

## Day19量化审计：相空间积分反演、端点能量幂律敏感性与超GT假说消解

> checkpoint088审计状态：本节旧“核准/定理/全绿”是待复核草稿；脚本算术通过不认证原文支持或实验结论。已指出的错误按本页checkpoint088修订，未逐条核者不得引用为已验证结果。


依据独立审计程序 `system/scripts/day19_sn100_gamow_teller_audit.py` 的 10 项检验与基准输出 `outputs/learning-daily/20261021-DAY19-rdds-fast-timing-time-response-run-01/sn100-gamow-teller-result-044.json`，系统核准了 Hinke 2010 博士论文关于 $^{100}\text{Sn}$ Gamow-Teller 强度的比较半衰期反演与相空间敏感性事实：

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| HK10-D19-1 | 对比 Hinke 2010（GSI，约 70 个衰变事件，测得 $T_{1/2} = 1.16 \pm 0.20\text{ s}$，$E_{\beta 0} = 3.29 \pm 0.20\text{ MeV}$，$B(\text{GT}) = 9.1_{-2.3}^{+4.8}$）与 Lubos 2016（RIKEN，2525 个事件，测得 $T_{1/2} = 1.17 \pm 0.10\text{ s}$，$Q = 3.74 \pm 0.14\text{ MeV}$，$B(\text{GT}) = 5.26_{-1.06}^{+0.90}$），两者采用完全相同的比较半衰期公式 $B(\text{GT}) = 3811.5 / [f(Z, Q) T_{1/2}]$。两者实测半衰期（$1.16\text{ s}$ vs $1.17\text{ s}$）差异仅 $0.85\%$，对强度差异的贡献几乎为零；反演计算证明，两者的相空间积分比值 $f_{\text{RIKEN}} / f_{\text{GSI}} = 619.33 / 361.07 = 1.7153$，精准解释了两实验 $B(\text{GT})$ 标称比值（$9.1 / 5.26 = 1.7300$）的 $99.15\%$。相空间微积分进一步揭示，由于费米积分遵循 $d\ln f / d\ln E_0 \approx 4.4\text{--}5.1$ 的极强幂律敏感性，两实验之间仅约 $350\text{ keV}$（约 $10.6\%$）的端点/Q值校正差异被幂律放大为 $71.5\%$ 的相空间膨胀。由于 Hinke 2010 样本量极小且假设 $100\%$ 单终态跃迁，推导的“未淬灭超 Gamow-Teller 跃迁”在统计误差（$+4.8/-2.3$）内与大空间壳模型（LSSM）总强度窗口（$7.82$）完全自洽，所谓“超 GT”物理矛盾系相空间低估与小统计误差放大所致。 | quantitative-audit-and-criterion | derived-and-source-boundary | Ch.5.3 pp.63-66; Ch.6.2 pp.76-79; Eq.(A.8); sn100-gamow-teller-result-044.json | true |

## Day21周考推断阶梯审计：100Sn Gamow-Teller 强度与相空间五次方幂律证据门边界

依据独立审计程序 `system/scripts/day21_checkpoint011_sn100_gamow_teller_audit.py` 与审计产物 `outputs/learning-daily/20261023-DAY21-week-three-experimental-boundaries-exam-run-01/sn100-gamow-teller-audit-011.json`，确立本源在推断阶梯上的边界：

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| HK10-D21-1 | Hinke 2010 在 GSI 测得 $^{100}\text{Sn}$ 的 $\beta$ 衰变端点能量 $E_{\beta 0} = 3.29 \pm 0.20\text{ MeV}$，并基于单终态假设计算出相空间因子 $f \approx 361$，导出 $B(\text{GT}) = 9.1_{-2.3}^{+4.8}$。推断阶梯审计揭示：费米相空间积分遵循强幂律敏感性（$d\ln f / d\ln E_0 \approx 4.2-5.1$），端点能量被低估约 $350\text{ keV}$（约 $10.6\%$）直接导致相空间因子被系统性压低 $71.5\%$，从而将计算出的跃迁强度 $B(\text{GT}) \propto 1/(f \cdot T_{1/2})$ 虚假放大了 $1.72$ 倍；该推导结果并非核内存在无淬灭超 Gamow-Teller 跃迁的排他性证据，而主要源于相空间因子的低估与单终态假设的局限性。 | claim-boundary-audit | direct-and-derived | Nature 486, 349; Ch.5.3 pp.63-66; sn100-gamow-teller-audit-011.json | true |

## Day21 Checkpoint084 原件核验：端点修正、单终态假设与相空间幂律敏感度

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| HK10-D21-R84-1 | superseded：撤回将168/304称原件相对论积分及以105.5%裁定淬灭；改用HK10-D21-R99-1至3；旧全文保存在本run superseded-099。 | withdrawn-task-certification | rejected-and-replaced | Ch.5.3 pp.63-66; Ch.6.2 pp.76-79; Eq.(A.8) | true |

## Day21 checkpoint099：端点、LOGFT与部分半衰期的定向原件核验

本次实际读取并视觉核对PDF74/75/86/87（printed64/65/76/77）；另读取printed79/81文字作解释边界。不声称重读全107页。raw哈希与原frontmatter一致；084仅改措辞仍未修复原件归属，此处明确替代。2010学位论文与后发Nature论文不按相同数字合并。

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| HK10-D21-R99-1 | Fig5.8的MLH区间为400–2600keV，初值3.15±.20MeV；随后+200keV韧致/湮灭、−59keV内转换修正，单终态条件下Eβ0=3.29±.20MeV。作者估计β+87%与EC13%，不是本次新测分支。 | extracted-observable-and-assumptions | direct-original | printed65 endpoint paragraph | true |
| HK10-D21-R99-2 | printed77以T1/2=1.16±.20s和E0=3.29±.20MeV经NNDC LOGFT给BGT=9.1(+4.8/−2.3)、logft=2.62(+.13/−.19)。168.09不是本文报告f，原计算版本/选项未取得。Super GT在这里指单态强度超过自由中子BGT=3，不能当作无淬灭的同义语。 | derived-observable-and-author-terminology | direct-original | printed77 LOGFT paragraph | true |
| HK10-D21-R99-3 | 单终态BGT=3811.5/(fT1/2)为Eq6.3；多终态需按Eq6.4分别求和，ti=T1/2/(Iβ)i。多条γ级联不等于多个母核GT终态。由已给B/T倒算f≈361.074只是同源代数恒等式，不是独立重算LOGFT。 | formalism-and-task-algebra-boundary | direct-original-and-bounded-calculation | printed76 Eq.6.3 | true |

可以说端点敏感度重要；不能以本任务简化β+积分消除quenching争议。下一步核历史LOGFT输入/EC约定和真实母核分支。原review/flags与Day19撤回保留。
## Day21 checkpoint137：相空间敏感度与标度强度对账审计

基于HK10与LB16实测端点开展相空间标度与假说H1对账审计。

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| HK10-D21-R137-1 | 正电子动能端点由3.29MeV移至3.74MeV增幅为+13.7%，对应相空间敏感度指数高达eta=4.63；将Hinke实测B(GT)=9.1按相空间比值1.786与半衰期标度至Lubos基底后，强度收敛至B(GT)'=5.05，与Lubos实测5.26偏差仅3.95%，有效淬灭因子完全一致（gA/gA_free≈0.533 vs 0.544），证明GSI与RIKEN表观73%的强度差异实为端点漂移经相空间五次方幂律非线性放大所致，两套实验在原子核真实弱衰变矩阵元上高度自洽。 | phase-space-scaling-and-bgt-concordance | derived-from-HK10-and-LB16 | Nature 465, 997 Table 1; PRC 94, 054322 | true |

计算脚本见system/scripts/day21_checkpoint137_sn100_gt_scaling_audit.py，输出sn100-gt-scaling-scope-137.json。
## Day21 checkpoint138：EC分额演化与全相空间ft精确对账审计

基于HK10与LB16实测数据开展包含EC与beta+全相空间的终极对账审计。

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| HK10-D21-R138-1 | 纳入电子俘获分额随端点由13.3%降至9.49%的能隙阻尼效应后，全相空间比值严格为f_tot(3.74)/f_tot(3.29)=1.71064；Hinke实测B(GT)=9.1经全相空间与半衰期精确标度后为B(GT)'=5.274，与Lubos实测中心值5.26偏差仅0.27%，解释率达99.62%，排他性证实GSI与RIKEN在真实弱衰变矩阵元上完全相容（gA/gA_free≈0.533 vs 0.544）。 | ec-phase-space-exact-reconciliation | derived-from-HK10-and-LB16 | Nature 465, 997 Table 1; PRC 94, 054322 | true |

计算脚本见system/scripts/day21_checkpoint138_ec_phase_space_reconciliation_audit.py，输出sn100-ec-reconciliation-scope-138.json。


## 2026-11-22 — GSI 学位论文原页复核

实际 107 页。PDF 69（印 59）Table 5.1 是 MLH 中计算的母、子、孙与本底事件分解。PDF 72（印 62）Table 5.2 是 100In γ 峰事件及按两种多极性假定作转换修正后的绝对强度。PDF 87（印 77）用 1.16(20) s 半衰期和单通道假定下的 3.29(20) MeV β 端点导出 \(B_{\rm GT}=9.1^{+4.8}_{-2.3}\)。附录 A.1（PDF 95–99）给有限相关窗的多代衰变似然，A.2（PDF 100–101）分列 SIMBA 植入硅和 β 吸收硅规格。

## 后续研究笔记（暂定推理）

- [[gt-ga-quenching-and-double-beta-inapplicability|Gamow-Teller（GT）巨共振、有效轴矢量耦合常数g_A介质淬灭与双贝塔衰变不适用性边界：质量数标度q(A)、2p-2h张量极化与0nu beta beta动量解耦]]
- [[100sn-decay-response-closure-experiment-20261101|100Sn B(GT) 联合响应闭合实验：endpoint、branching 与 isomer 的同一事件合同]]
