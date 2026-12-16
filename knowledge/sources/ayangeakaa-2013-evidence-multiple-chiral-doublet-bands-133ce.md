---
type: source
title: "Evidence for Multiple Chiral Doublet Bands in 133Ce"
aliases: [Ayangeakaa 2013 133Ce MχD]
created: 2026-07-13
updated: 2026-11-27
status: active
review_status: human-reviewed
source_type: journal-article-experiment
reading_depth: deep-read
title_original: "Evidence for Multiple Chiral Doublet Bands in 133Ce"
authors: [A. D. Ayangeakaa, U. Garg, M. D. Anthony, S. Frauendorf, J. T. Matta, B. K. Nayak, D. Patel, Q. B. Chen, S. Q. Zhang, P. W. Zhao, B. Qi, J. Meng, R. V. F. Janssens, M. P. Carpenter, C. J. Chiara, F. G. Kondev, T. Lauritsen, D. Seweryniak, S. Zhu, S. S. Ghugre, R. Palit]
journal: Physical Review Letters
year: 2013
volume: 110
pages: 172504
doi: 10.1103/PhysRevLett.110.172504
arxiv:
language: en
canonical_source: doi:10.1103/PhysRevLett.110.172504
zotero_item_key:
citation_key: ayangeakaa_2013_EvidenceMultiple
zotero_uri:
library_file:
raw_file: "raw/papers/gpt/learning-daily/20260920-PREPLAN-high-spin-library/三轴/手征/实验/2013_Ayangeakaa et al_Evidence for Multiple Chiral Doublet Bands in Ce 133 1.pdf"
raw_sha256: "3c5a3d7c543140ee25f7cb09376d5aeee760c8ac50c76edd466a010d610c2d0f"
raw_storage_status: archived-local
archive_required: true
canonical_edition: published
alternate_version_file: "raw/papers/2013_Ayangeakaa et al_Evidence for Multiple Chiral Doublet Bands in Ce 133 2.pdf"
alternate_version_sha256: "91ec60dfa43e7d8748276e18327028d8eabdf6c5047682726b0da4a656d5e837"
alternate_version_identity: "Eight-page CHORUS accepted manuscript including its cover; same title/authors/DOI, different layout"
nuclei: [133ce]
reactions: [116Cd(22Ne,5n)133Ce]
experiments: [atlas-133ce-ne22-112mev]
models: [covariant-density-functional-theory, triaxial-particle-rotor-model]
observables: [dco-ratio, angular-distribution, energy-staggering-parameter, bm1-be2-ratio]
methods: [gamma-gamma-coincidence, dco-ratio, angular-distribution]
tags: [multiple-chiral-doublet, triaxial-shape-coexistence, high-spin-spectroscopy]
---

# Ayangeakaa 等（2013）：`133Ce` 中多个手征双带证据

## 2026-11-08 写作底本与页码

本轮总控核两份首页/页数/哈希：主底本改为5物理页PRL出版reprint（PR5），
8页CHORUS accepted（AS8）保留为alternate，两个原文件字节均不变。
PR5物理页1–5对应printed172504-1…5；AS8第1页是cover、正文PDF2–8。
本页A13-1…13的原始期刊定位使用PR5；下方Day24的明确accepted定位继续指AS8，
历史checkpoint中未标版本的定位须逐项确认，不能全局加减一个偏移。

T09回PR5 PDF3–5，总控核首页并复核选定内容。
Fig.2展示S(I)但所核caption未打印代数定义，不能据图名认证它与另一文完全同式；
当前写作的具体公式直接回[[meng-2010-open-problems-nuclear-chirality]] PDF6。
G64-v1 ledger曾声明不存在的另一路径和不匹配哈希，不能作为取得/读过原件的记录；
实际读版和本页路径/哈希应在修订ledger中准确绑定。
两版身份核验留在`raw/papers/gpt/query/20261108-A130-citation-identities/manifest.json`。

## Day24（2026-10-26）历史 source/version entry

当时raw为8页CHORUS accepted（PDF1cover，正文PDF2–8），当时alternate为5页PRL reprint。
该历史命名不替换上方2026-11-08的当前底本绑定。
本节A13-D24-001–004按版本明确定位，旧人审范围/flags保留。Band4、37.2keV零点与跨版本label差见下方新节。

> Day21 checkpoint042 审计边界：本页本轮001–041新增的“核准/全绿/排他性证伪”等认证，在未列入本轮直接原件核验账本前均为待复核草稿；历史passed或文本锚点命中不认证科学主张。Day19/Day20既有撤回继续有效；原始source claims、review_status与needs_review不因本声明改变。 本审计边界的原件反例见[[biswas-2019-longitudinal-wobbling-133la]]的BI19-D21-R42-2；此链接只支持方法边界，不认证本页其它具体核物理主张。

## Bibliographic Record

*Physical Review Letters* 110 (2013) 172504，DOI `10.1103/PhysRevLett.110.172504`。BibTeX key 由题名与 DOI 唯一匹配为 `ayangeakaa_2013_EvidenceMultiple`。

## Scope and Reading Depth

规范期刊版已全文 deep-read；本批提供的五页电子 reprint was reread end-to-end to audit experiment, Fig.1 level scheme/linking transitions, DCO/angular-distribution assignments, Fig.2 fingerprints, Fig.3/Table I RMF, TPRM input, Coriolis attenuation, lifetime gap and MχD/shape-coexistence attribution. No material claim change was found.

## Summary

论文在同一 `133Ce` 数据集中建立两组候选伙伴带：正宇称 Bands 2–3 与负宇称 Bands 5–6。观测到的带内、crossover 和 linking transitions 以及 DCO/角分布结果用于限定同宇称与多极性；close energies、`S(I)` 和实验 `B(M1)/B(E2)` 趋势构成作者的 chirality fingerprints。constrained triaxial RMF 给出两套三准粒子组态及不同三轴极小，TPRM 以这些形变为输入比较能量和跃迁比。MχD 和 triaxial shape coexistence 是作者结合实验结构与模型得到的解释，不是由某个单一 observable 直接测得。

## Experimental or Theoretical Setup

- 两次 ATLAS 测量均用 112 MeV `22Ne` 束流，通过 `116Cd(22Ne,5n)133Ce` 布居高自旋态。
- Gammasphere 记录四重及以上 prompt gamma coincidences，合计约 `4.1 x 10^9` events；RADWARE 分析。
- DCO ratios 为主要多极性判据；可行处用 angular-distribution analyses 复核。
- constrained triaxial RMF（PK1）提供组态/形变，TPRM 比较能谱和电磁跃迁比。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| A13-1 | 两次实验均通过 112 MeV `116Cd(22Ne,5n)133Ce` 反应，用 Gammasphere 收集四重及以上 prompt coincidences；合并数据约 `4.1 x 10^9` events，并用 RADWARE 分析。 | observed-fact | direct | PDF p.1, experimental paragraph | false |
| A13-2 | 本文显著扩展既有能级纲图；新能级的 spin/parity 主要依据 DCO ratios，并在可行处用 angular-distribution analyses 复核。 | experimental-assignment | direct | PDF p.1, final experimental paragraph; Fig.1 | false |
| A13-3 | 正宇称候选对 Bands 2–3 被延伸至 `33/2+`，新增 crossover 与 linking transitions；带内 `Delta I=1` 和 328/338/391 keV links 被指认为 mixed `M1/E2`，544/615 keV links 为 `E2`，共同支持两带同宇称。 | experimental-assignment | direct | PDF pp.1-2, Fig.1 and paragraph below | false |
| A13-4 | 作者根据相互连接/共同退激结构及 RMF 计算，把 Bands 2–3 指认为 `pi(g7/2)^-1(h11/2)^1 x nu(h11/2)^-1`；这是实验结构与模型联合的 configuration assignment，不是直接测量。 | author-interpretation | direct | PDF p.2, paragraph below Fig.1 | false |
| A13-5 | 负宇称候选对 Bands 5–6 中 Band 6 为新带；其 363/367/442/423/468/491 keV 带内线被指认为 `M1/E2`，711/779 keV links 的 `A2/A0` 分别为 `-0.622(13)`、`-0.7312 ± 0.032`，1074/1146 keV links 的 DCO ratios 与 stretched `E2` 相容，从而支持 Band 6 与 Band 5 同为负宇称。 | experimental-assignment | direct | PDF pp.2-3, Fig.1 inset and first paragraph on p.3 | false |
| A13-6 | Fig.2 给出两对带的实验 excitation energies、`S(I)` 与 `B(M1)/B(E2)` ratios；论文明确说明这些带未能进行 lifetime measurements，因此没有获得作者所称的重要 transition-probability 独立确认。 | observed-fact | direct | PDF p.3, Fig.2 caption and paragraph above Fig.2 | false |
| A13-7 | Bands 5–6 的能量间隔约 400 keV 并在较宽自旋区近似恒定；Bands 2–3 约 100 keV。作者结合近恒定 `S(I)` 和相似 `B(M1)/B(E2)` 趋势，将两组解释为 chiral partners。 | author-interpretation | direct | PDF pp.4-5, discussion of Fig.2 | false |
| A13-8 | constrained RMF（PK1）给出 ground-state 三轴且 gamma-soft 的 `(beta2,gamma)=(0.20,11.1 deg)`；states a/b 被分别视为 Bands 2/5 的 bandhead states，计算形变为 `(0.22,17.5 deg)`、`(0.23,15.2 deg)`。这些 bandhead 对应、形变与组态是模型结果。 | model-result | direct | PDF pp.3-4, Fig.3 and Table I | false |
| A13-9 | TPRM 使用 RMF 的 `beta/gamma` 作为输入，转子 moment of inertia 调整到实验能量；Bands 2–3 另用 Coriolis attenuation `xi=0.7`，作者把它联系到低 `j` `g7/2` 轨道混合。 | model-result | direct | PDF pp.4-5, paragraphs below Table I and below Fig.2 | false |
| A13-10 | TPRM 较好再现两对带的能量和总体 `B(M1)/B(E2)` 趋势，但计算没有明显 odd-even staggering，而实验显示小幅 staggering；作者将偏差联系到 vibrational-to-tunneling 演化的细节。 | model-result | direct | PDF pp.4-5, Fig.2 discussion | false |
| A13-11 | 作者把 Bands 5–6 的约 400 keV 间隔和跃迁趋势解释为 chiral vibration，其中 Band 5/6 分别对应 zero-/one-phonon states；该 phonon 标签属于作者/模型解释。 | author-interpretation | direct | PDF p.4, lower half | false |
| A13-12 | 论文将结果称为首个 MχD strong experimental evidence，并认为 RMF+TPRM 支持 `133Ce` 中 triaxial shape coexistence；“first/confirm”均应归于作者结论，不能改写为无条件实验事实。 | author-interpretation | direct | PDF p.1, introduction; p.5, Summary | false |
| A13-13 | 作者指出 transition-probability measurements 曾为同中子素 `135Nd` 的手征带提供重要确认；虽然本实验无法测量寿命，但 `135Nd` 手征带对与 `133Ce` Bands 5–6 具有相同的建议组态，作者以此系统学相似性为手征解释增加可信度。该邻核比较可适当弥补本实验信息缺口，但不替代 `133Ce` 自身的寿命或绝对跃迁强度测量。 | author-interpretation | direct | PDF p.3, paragraph above Fig.2; p.4, discussion of Bands 5–6 | false |

## Nuclear Structure Information

- [[133ce-positive-parity-mchd-pair]]：论文标签 Bands 2–3，候选三准粒子正宇称组态。
- [[133ce-negative-parity-mchd-pair]]：论文标签 Bands 5–6，候选三准粒子负宇称组态。
- 这些 pair-page 名称避免与当前 Wiki 中来源不同、标签语境不同的 `133ce-band-2` 混同。

## Authors' Interpretation

作者综合 linking structures、同宇称指认、close energies、`S(I)`、`B(M1)/B(E2)` 及 RMF+TPRM 比较，将两组带解释为 MχD，并把不同三轴组态联系到 triaxial shape coexistence。

## Model Results

- RMF：组态、势能曲线和 `beta/gamma` 极小。
- TPRM：以 RMF 形变为输入，调整 moment of inertia，并对正宇称对使用 `xi=0.7`；比较能量、`S(I)` 与 `B(M1)/B(E2)`。

## Competing Interpretations and Limitations

- 没有 lifetime measurements；实验 `B(M1)/B(E2)` ratios 不等同于绝对 transition probabilities。
- 作者以同中子素 `135Nd` 中相同建议组态的手征带系统学为补充支持；这是邻核比较，不是 `133Ce` 自身 transition probabilities 的替代。
- 模型未完全再现实验 staggering；moment of inertia 与 Coriolis attenuation 含拟合/现象学输入。
- close energies、`S(I)` 或相似 transition ratios 任一项都不是独立充分判据。
- configuration 和 triaxial shape coexistence 依赖 RMF/TPRM 联合解释。

## Project Relation

作为 [[nuclear-chirality-and-multiple-chiral-doublet-bands]] 中 `133Ce` 支持 MχD 的原始实验 source；与 Meng 2010 理论背景形成联系，但不构成简单“预言已完全证实”的线性关系。

## Human Review Record

- 2026-07-13：用户审核 `A13-1..12` 完毕；明确 states a/b 分别是 Bands 2/5 的 bandhead states，并补入 `135Nd` 同中子素系统学对寿命缺口的有限补充作用（`A13-13`）。

## Extracted Pages

- Nuclei: [[133ce]]
- Bands: [[133ce-positive-parity-mchd-pair]], [[133ce-negative-parity-mchd-pair]]
- Concepts: [[multiple-chiral-doublet-bands]], [[triaxial-shape-coexistence]]
- Methods: [[dco-ratio]], [[angular-distribution]]
- Models: [[covariant-density-functional-theory]], [[triaxial-particle-rotor-model]]
- Project: [[nuclear-chirality-and-multiple-chiral-doublet-bands]]

## Personal Notes

该文是支持方原始实验来源，但其 MχD 与 shape-coexistence 结论必须保留 author/model attribution 和 lifetime gap。

## Alternate-version self-audit (2026-09-20)

本历史核查针对5页期刊reprint；其当年“alternate”称谓不指今日metadata中的AS8兼容字段。

- The alternate reprint has the same PRL title, authors, DOI, five-page structure and reported values as the canonical source. It confirms the two candidate pairs (Bands 2–3 and 5–6), the `4.1×10^9` event total, the DCO/angular-distribution assignments, RMF/TPRM parameters and the absence of direct lifetimes.
- It is an exact same-paper version audit, not an independent experiment; the existing human-review record remains limited to the prior page-level scope, while this alternate-version check is Codex self-audit.

## Day19量化审计：MchiD模型依赖、Coriolis衰减与寿命缺失证据边界

> checkpoint088审计状态：本节旧“核准/定理/全绿”是待复核草稿；脚本算术通过不认证原文支持或实验结论。已指出的错误按本页checkpoint088修订，未逐条核者不得引用为已验证结果。


依据独立审计程序 `system/scripts/day19_signature_splitting_coriolis_audit.py` 的 11 项检验与基准输出 `outputs/learning-daily/20261021-DAY19-rdds-fast-timing-time-response-run-01/signature-splitting-coriolis-result-039.json`，系统核准了 Ayangeakaa 2013（PRL 110, 172504）关于 $^{133}\text{Ce}$ 多重手征双重带（M$\chi$D）的模型依赖与证据边界：

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| A13-D19-1 | Ayangeakaa 2013 在 $^{133}\text{Ce}$ 报告的两对候选手征双重带呈现显著的组态与动力学分化：正宇称对（Bands 2-3，能级差 $\Delta E \sim 100\text{ keV}$）在 TPRM 中必须人为引入科里奥利衰减因子 $\xi = 0.7$，以压制低-$j$ $g_{7/2}$ 轨道的混合；而负宇称对（Bands 5-6，能级差 $\Delta E \approx 400\text{ keV}$，达正宇称对的 4 倍）在全耦合（$\xi = 1.0$）下被解释为手征振动模式（0-声子与 1-声子）。定量审计表明，由于实验未测定两对带的激发态寿命，仅凭相对 $\gamma$ 射线强度推导的 $B(M1)/B(E2)$ 比值无法解耦三轴形变 $\gamma$ 与现象学衰减 $\xi$ 的连续简并山谷（在 $\gamma = 17.5^\circ$ 处对应 $\xi \approx 0.53\text{--}0.70$）；缺少绝对 $B(E2)$ 跃迁几率使 $400\text{ keV}$ 的大能隙振动态无法严格排除非手征单粒子激发机制。实验寿命测量是闭合 M$\chi$D 证据链不可替代的核心判据。 | quantitative-audit-and-criterion | derived-and-source-boundary | PRL 110, 172504 pp.3-5; Figs.2-3; signature-splitting-coriolis-result-039.json | true |
## Day20量化审计：MchiD三轴形状共存模型依赖、Coriolis衰减与电磁解卷积（checkpoint028）

> checkpoint032：本节旧认证已撤回；程序通过只曾检自设输入。以下R32为本次定向原读纠正。

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| A13-D20-1 | checkpoint032：旧科学认证撤回，原因：No solved Hamiltonian/barrier/action or parameter refit; invented q/Q0 and xi/beta proportionalities; WKB trend inverted; unsupported model-independent full-closure hierarchy.；当前可用陈述见下方R32原读纠正。 | withdrawn-task-certification | rejected-and-replaced | checkpoint032; A13-D20-R32-1 | true |

## checkpoint032：原件定位与科学认证纠正

本次Codex self-audit，原review状态与全部已有claim flags保持；不是新增独立实验或全文阅读认证。

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| A13-D20-R32-1 | 本地canonical是8页作者稿；PDF4寿命段明确这些带未测寿命，PDF5 TableI的β/γ为RMF，PDF6使用ξ=.7解释正宇称对低j混合。旧56.8%势垒、q比例反演、ξ/β响应及无模型依赖闭环均无此处原文推导，撤回。原A13-1..13人工review不扩展到本新增self-audit。 | source-reading-and-model-boundary | direct-original-and-correction | local author PDF4 lifetime paragraph; PDF5 TableI; PDF6 Coriolis paragraph | true |


## Day20量化审计：MchiD多重手征双带势垒比、寿命缺口与伪简并判据审计（checkpoint137）

> checkpoint146：本节科学认证撤回。旧文本与指纹保存在history-before-repair-146.json。先前原件纠错与原review/flags保留；passed不认证实际实验/结构结论。

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| A13-D20-R137-1 | checkpoint146撤回旧认证；同态/分支/几何/单位与Cov未逐claim重审之前，不恢复旧数据及过强推论。 | withdrawn-task-certification | rejected-and-replaced | checkpoint146; history-before-repair-146.json | true |

## Day 21周考对比：133Ce多重手征双带与跨核寿命外推假说审计（Checkpoint 004）

## Day21 checkpoint057：133Ce跨核寿命借用与能级间距非排他性审计

124纠正：R57把跨核类比提高为必须寿命的普适门，并混用本地作者稿与期刊页；保A13-6/7/12/13的原范围。旧全文见superseded-124，不声称本轮新读这些原件全文。原review与原始claims/flags保持。

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| A13-D21-1 | superseded：124撤回本条新科学认证；改用本页A13-6的有限范围。 | withdrawn-task-certification | rejected-and-replaced | checkpoint124 | true |
| A13-D21-R57-1 | superseded：124撤回本条新科学认证；改用本页A13-6的有限范围。 | withdrawn-task-certification | rejected-and-replaced | checkpoint124 | true |
| A13-D21-R57-2 | superseded：124撤回本条新科学认证；改用本页A13-6的有限范围。 | withdrawn-task-certification | rejected-and-replaced | checkpoint124 | true |
| A13-D21-R57-3 | superseded：124撤回本条新科学认证；改用本页A13-6的有限范围。 | withdrawn-task-certification | rejected-and-replaced | checkpoint124 | true |


## Day24：两版本、带号、能量零点与高spin输入边界

本轮worker读主线/关键表图，两raw SHA相符；leader重新读5页reprint全文文本并fresh视觉PDF2/3/4、accepted PDF3的Fig1，核caption37.2、TableI与版本label。不是leader重读全部accepted8页/全部原谱。原A13-1等user flags保持，新增仅self-audit、needs_review:true。

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| A13-D24-001 | canonical raw实际8页accepted，alternate为5页reprint，同一文章/采集谱系而非独立实验；Fig1上端Band5的accepted602/1174keV与reprint600/1173标签不同，不静默称全部数值相同。原raw SHA91ec60…5e837与alternate3c5a3d…c2d0f均本轮核到；本节以reprint作主ledger。 | version-and-locator-identity | direct-original-two-versions | acceptedPDF3 Fig1; reprintprinted172504-2 Fig1 | true |
| A13-D24-002 | A13负宇称低lying Band4的170/385/555/235/620等网及9/2−isomer支持其与WK22 Band1的family对应；WK22新Band4的832.0/1200.8/1409.8/1809.1节点及624.6/582.7/464.4 links未映为A13 MχD Bands5/6。A13的516/751与WK22的517.6/752.6差异须保，不按band号或近Eγ合并。两篇描述的Gammasphere112MeV与AFRODITE57MeV采集不同，但knownlevels/前人文献可共享，非每条level独立票。 | source-scoped-family-crosswalk-and-data-lineage | direct-original-and-bounded-comparison | reprint172504-1/2 Fig1; WK22PDF66/67 Tables5.1/5.2; WK22PDF119 Ref6 | true |
| A13-D24-003 | Fig1caption直接给最低9/2−isomer为ground上37.2keV；TableI却列Band2 19/2+ Ex2.378MeV与Band5 29/2− Ex3.734MeV。按该图integer标签从isomer向上，B2的555+751+1072=2378、B5的555+751+856+287+750+140+155+240=3734keV；加caption37.2分别为conditional ground-reference2415.2/3771.2。保literalTable值与条件重建，原零点合同未明确闭合，不判paper错误或擅自替换Ex。B6两integer路径给相对isomer4162/4163，不造精确新head。 | literal-versus-reconstructed-energy-reference | direct-original-plus-declared-arithmetic | reprint172504-2 Fig1caption/paths; reprint172504-4 TableI | true |
| A13-D24-004 | reprint原文711/779keV links的A2/A0字面为−(.622±.013)、−(.7312±.032)，后者不是旧Wiki“.7312(32)”所表达的.0032误差；本轮已将A13-5转录改为显式±.032，保旧flags但不冒称新增用户审核。1074/1146支持E2；这些angular量不提供δ各根或absoluteB。作者承认未能测所报bands的寿命，3qp/crossing及chiral-vibration是结合RMF/TPRM的解释而非测得粒子数/声子数。 | original-uncertainty-transcription-and-model-boundary | direct-original-visual | reprint172504-3 firstparagraph/lifetimeparagraph; reprint172504-3/4 modeldiscussion | true |

与[[133ce-thesis-analysis-blueprint]]及[[wakudyanaye-2022-triaxiality-rotational-bands-133ce]]对照：A13的B2/B3正宇称19/2+对与B5/B6负宇称29/2−比较head各有自己的configuration/model参数；WK22的一qp QTR延伸不能代替实际3qp空间或原model producer。连接到低lyingB4的750/1037γ建立退激路径，不把相隔750keV的同spin节点变成同一态。Band5图上另有低于TableI所选29/2−head的23/2−等levels，不能把表head当作整列最低画点。

### Day24 checkpoint006 Agent self-audit triage

P0: none identified（新身份/零点歧义均已隔离，未混作actual input）。P1：leader核版本label/37.2caption/TableI/±.032，worker全network对照；literal/conditional保持，unsignedgamma配相同spin不认证identity。原user flags是历史范围，当前转录纠错与新综合均为Codex self-audit。具体absoluteB、g、δ、精确head误差/branch/响应及actualproducer仍缺。

## 2026-11-27 — 馆藏原件与覆盖核对

刊版 PDF 1–3。¹¹⁶Cd(²²Ne,5n) 在 112 MeV 两次采集，合计约 4.1×10⁹ 个至少四重符合。711、779 keV 连线的角分布支持 M1/E2，1074、1146 keV 的 DCO 与 stretched E2 相容。两对候选无寿命验证。PDF 3–4 Figs. 2–3、Table I 将 TPRM 输入的约束 RMF 形变与实验比值区分。

刊版 PDF 2 Fig. 1 的带 5 高端标 600、1173 keV，CHORUS PDF 3 Fig. 1 标 602、1174 keV。刊版图注的 37.2 keV 指最低 9/2⁻ 相对基态的能量，表 I 带头列的数值使用该表的定义。

## 2026-11-27 — 本地关联载体核对

同一作品的另一版本，正文范围单列。已核版本承接一次研究计数。

- 路径 `raw/papers/2013_Ayangeakaa et al_Evidence for Multiple Chiral Doublet Bands in Ce 133 2.pdf`
- SHA-256 `91ec60dfa43e7d8748276e18327028d8eabdf6c5047682726b0da4a656d5e837`
- 实读 通读物理第1–8页的可提取文字，涵盖封面、正文、图1–3图注、表I、致谢及参考文献[1]–[46]。谱峰、能级连线、数据点和模型曲线尚待目视核查。

## 后续研究笔记（暂定推理）

- [[mxd-to-octupole-quadruplet-branching-mechanisms|A≈130 质量区多重手征双带向八极四重态分岔与组态微观驱动机制]]
