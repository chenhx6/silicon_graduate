---
type: source
title: "The Shears Mechanism in Nuclei"
aliases: [Clark Macchiavelli 2000 shears mechanism review]
created: 2026-07-15
updated: 2026-11-27
status: ai-draft
review_status: unreviewed
source_type: journal-article-review
reading_depth: deep-read
title_original: "The Shears Mechanism in Nuclei"
authors: [R. M. Clark, A. O. Macchiavelli]
journal: Annual Review of Nuclear and Particle Science
year: 2000
volume: 50
pages: 1-36
doi: 10.1146/annurev.nucl.50.1.1
language: en
canonical_source: doi:10.1146/annurev.nucl.50.1.1
zotero_item_key:
citation_key: clark_2000_ShearsMechanism
zotero_uri:
library_file:
raw_file: "raw/papers/2000_Clark et al_The Shears Mechanism in Nuclei.pdf"
raw_sha256: 9478ACDA35BD9776180BBB8515206E9E1FA8BA6A99143333E73EAB7DAE99E448
nuclei: [199Pb, 198Pb, 110Cd, 84Rb]
reactions: []
experiments: []
models: [tilted-axis-cranking, cranking-model]
observables: [b-m1, b-e2, bm1-be2-ratio, moments-of-inertia, angular-correlation]
methods: [in-beam-gamma-spectroscopy, lifetime-measurement, angular-correlation]
tags: [shears, magnetic-rotation, tilted-axis-cranking, review, high-spin]
---

# Clark 与 Macchiavelli（2000）：The Shears Mechanism in Nuclei

> Day21 checkpoint042 审计边界：本页本轮001–041新增的“核准/全绿/排他性证伪”等认证，在未列入本轮直接原件核验账本前均为待复核草稿；历史passed或文本锚点命中不认证科学主张。Day19/Day20既有撤回继续有效；原始source claims、review_status与needs_review不因本声明改变。 本审计边界的原件反例见[[biswas-2019-longitudinal-wobbling-133la]]的BI19-D21-R42-2；此链接只支持方法边界，不认证本页其它具体核物理主张。

## Bibliographic Record

Annual Review of Nuclear and Particle Science 50 (2000) 1–36. DOI `10.1146/annurev.nucl.50.1.1`; BibTeX key `clark_2000_ShearsMechanism`。

## Scope and Reading Depth

全文 deep-read，覆盖转动背景、Pb 区 shears bands 的实验性质、TAC formalism、shears 证据、半经典相互作用、有效力和 outstanding issues。本文是 review/background；`198,199Pb` 等案例和图中的实验量是对已发表资料的汇总，不是本文新测量。

## Summary

作者把 shears bands 的“转动样”能级与小四极形变、强 M1/弱 E2 连接起来，并以高 `j` 质子粒子和中子空穴的角动量 blade 逐渐闭合解释总角动量增加。TAC 提供从 principal-axis 到 tilted-axis 的平均场几何；半经典 shears 处理则把能量写为 blade 夹角的有效相互作用。作者同时强调 shears 必须与普通 core rotation 区分，并列出粒子-空穴耦合、大 `j` 和小芯形变等条件。

## Experimental or Theoretical Setup

- Review of gamma-ray spectroscopy, lifetime/transition-strength data and TAC/semiclassical descriptions.
- Figure 2 的 `199Pb(2)` case study 汇总 level scheme、`R_DCO`、内转换系数、`B(M1)/B(E2)`、`B(E2)` 和 `B(M1)`；这些量来自既有实验资料。
- TAC 使用 rotating single-particle Hamiltonian `h_rot = h_0(epsilon) - omega dot j`，并允许转轴偏离密度主轴。

## Key Results

| ID | Claim | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| CL00-1 | 综述中的 Pb 区 shears bands 具有转动样能级规律，但实验上仅有小四极形变（典型 `\|epsilon\| <= 0.1`）；早期解释使用高 `j` 质子组态与 `i13/2` 中子空穴。 | review-background | direct | PDF pp.5-8, Secs.1-2 and Fig.2 | true |
| CL00-2 | 代表性实验信息包括 gamma 能量、动态转动惯量、内转换系数、`R_DCO`、`B(M1)/B(E2)`、`B(E2)` 和 `B(M1)`；这些 observables 需要联合使用，单个图形不能独立确立 shears。 | review-background / experimental-criteria | direct | PDF pp.6-8, Fig.2 caption and case-study text | true |
| CL00-3 | TAC 的一般 rotating Hamiltonian 可写为 `h_rot = h_0(epsilon) - omega dot j`；在 principal plane 内，倾角 `phi` 使高-`Omega` 轨道偏好接近对称轴、低-`Omega` 分量偏好垂直方向，从而产生非主轴能量极小。 | method-formalism / model-result | direct | PDF pp.8-11, Sec.3.1, Eqs.(1)-(2), Fig.3 | true |
| CL00-4 | shears 图像把质子和中子角动量当作 blade；总角动量从近似垂直耦合向更闭合方向增加，磁矩的垂直分量随之下降。该几何是模型解释，不是直接测得的 intrinsic vector。 | model-result / author-interpretation | direct | PDF pp.11-16, Secs.3.2 and 4.1-4.2 | true |
| CL00-5 | 半经典 shears 关系用 `cos(theta) = [I(I+1)-j_nu(j_nu+1)-j_pi(j_pi+1)] / [2 sqrt(j_nu(j_nu+1)j_pi(j_pi+1))]` 把自旋映射到 blade 夹角；需要把可能的 core contribution 从总自旋中单独估计。 | method-formalism | direct | PDF pp.13-16, Secs.4.3-4.4, Eq.(5) | true |
| CL00-6 | 对 particle-hole blades，作者以 `V(theta)=V_0+V_2 P_2(cos theta)` 的有效相互作用说明 bandhead 附近 `theta` 约为 90°，而 `E-E_0` 可呈近似转动样的二次趋势；这是 semiclassical/model result。 | model-calculation | direct | PDF pp.19-21, Sec.5.1, Eqs.(10)-(13), Fig.11 | true |
| CL00-7 | `B(M1)` 与磁矩垂直分量的平方相关，因 blade 闭合而沿 shears band 下降；弱 E2 和较小 core contribution 则用于支持小形变的 shears 图像。 | review-background / experimental-criteria | direct | PDF pp.15-18 and pp.23-27, Figs.2, 8 and 11 | true |
| CL00-8 | 综述估计 Pb 区 core 对总自旋的贡献最多约 10%，并比较了 A≈200、140、110、105 区的有效惯量；这些是对选定案例的半经典估算，不是跨质量区的普适测量。 | review-background / model-result | direct | PDF pp.13-14, 20-23, Table 1 | true |
| CL00-9 | 作者列出的 shears 主导条件包括 particle-hole coupling、较大的 active `j` 和足够小的芯形变；若 core rotation、configuration crossing 或多 blade recoupling 变得重要，简单 shears 解释会失效或需要扩展。 | author-synthesis / model-limitation | direct | PDF pp.30-34, Sec.6, Eqs.(18) and Figs.19-20 | true |
| CL00-10 | 作者把 shears 看作 pairing-plus-quadrupole Hamiltonian 中可涌现的激发方式，而不是与所有普通转动完全分离的新基本相互作用；其与 band termination 的 alignment 相似性不等于两者是同一现象。 | author-interpretation / competing-interpretation | direct | PDF pp.32-34, Sec.6 and concluding paragraphs | true |
| CL00-11 | 对当前 wobbling project，Clark 2000 提供 M1-dominated shears、TAC 几何和 core-rotation 竞争的历史参照，但不提供 wobbling band 的原始证据，也不替代 A≈130 直接实验来源。 | Wiki synthesis / project note | direct | Cross-source comparison; review scope | true |

## Analytical Reconstruction

本文的证据链是“弱形变但转动样能级 → 高 `j` particle-hole 配置 → blade 夹角随自旋闭合 → `B(M1)` 下降、E2 较弱 → 半经典有效相互作用和 TAC 支持”。其中前两项依赖实验组态/跃迁资料，后两项是模型解释；任何一环缺失都会降低 shears assignment 的强度。

## Competing Interpretations and Limitations

- Pb 区案例、`R_DCO`、内转换和 transition strengths 是 review/background，必须回到各自原始论文。
- 规则 M1 band、弱 E2 或增加的 spin 也可能由 core rotation、signature partner、band crossing 或多 blade recoupling 产生。
- TAC 是平均场/半经典几何，不自动给出实验室系好角动量、隧穿或完整 transition matrix elements。
- `B(M1)` 下降和 shears 夹角依赖有效 `g` factors、core contribution 和 configuration；不应把某个经验趋势写成唯一判据。

## Related Concepts, Models and Projects

- Concepts: [[shears-mechanism]], [[magnetic-rotation]], [[antimagnetic-rotation]], [[band-termination]], [[angular-momentum-alignment]], [[rotating-mean-field]]
- Models: [[tilted-axis-cranking]], [[cranked-shell-model]]
- Project context: [[low-spin-wobbling-controversies]]

## Project Relation

为 wobbling/rotational-mode 研究提供 shears 与 ordinary core rotation 的竞争解释背景。特别用于提醒：M1/E2 systematics、角动量 alignment 和 TAC 几何可作为比较维度，但不能把 shears review 的 Pb/A≈110 案例直接迁移成 A≈130 wobbling 事实。

## Human Review Triage

### P0 Focus

1. **CL00-1/CL00-2, PDF pp.5-8, review-background/experimental-criteria.** 核对小形变、Pb 区早期组态和 Figure 2 的 observable 清单，确认没有把案例写成本文新实验。
2. **CL00-3--CL00-6, PDF pp.8-21, method-formalism/model-result.** 核对 TAC Hamiltonian、倾角、shears 夹角公式和 `P_2(cos theta)` 能量关系。
3. **CL00-7--CL00-10, PDF pp.15-34, experimental-criteria/model-limitation.** 核对 `B(M1)`、core contribution、shears 主导条件和与 band termination/core rotation 的边界。

### Remaining P0

- **CL00-11**：核对其作为 wobbling project 的竞争背景而非 direct evidence 的定位。

### P1

- 若未来需要 `199Pb` 或其它案例的 transition 数值，应从 Figure 2 追溯到原始实验论文，并单独摄入。

## Extracted Pages

- Concepts: [[shears-mechanism]], [[magnetic-rotation]], [[antimagnetic-rotation]], [[band-termination]], [[angular-momentum-alignment]], [[rotating-mean-field]]
- Models: [[tilted-axis-cranking]], [[cranked-shell-model]]
- Project: [[low-spin-wobbling-controversies]]

## Review Status

Page and all CL00 claims remain unreviewed with `needs_review: true`. Human review is deferred until use: perform targeted claim review when this content is used for paper writing, a key project decision, synthesis finalization or a paper-level evidence pool.

## Day19量化审计：四分之一刚体转动惯量标度律、P2有效相互作用与剪刀闭合轨迹

> checkpoint088审计状态：本节旧“核准/定理/全绿”是待复核草稿；脚本算术通过不认证原文支持或实验结论。已指出的错误按本页checkpoint088修订，未逐条核者不得引用为已验证结果。


依据独立审计程序 `system/scripts/day19_clark00_shears_scaling_audit.py` 的 10 项检验与基准输出 `outputs/learning-daily/20261021-DAY19-rdds-fast-timing-time-response-run-01/clark00-shears-scaling-result-061.json`，曾给出下列任务认证；Day23已撤回普适硬门，旧producer的passed不作为科学证据：

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| CL00-D19-1 | superseded at Day23：旧普适单调/固定W.u./惯量比硬门及未核角度认证撤回；原特殊输入只留历史。请使用CL00-D23-001至003的原Eq6角定义、模型条件及crossing说明。 | withdrawn-task-certification | rejected-and-replaced | Day23 geometry correction; original Sec.4.4 Eqs.5–8 | true |
## Day21周考推断阶梯审计：磁转动判据与转动样偶极带推断边界

依据独立审计程序 `system/scripts/day21_checkpoint008_magnetic_rotation_shears_audit.py` 与审计产物 `outputs/learning-daily/20261023-DAY21-week-three-experimental-boundaries-exam-run-01/magnetic-rotation-shears-audit-008.json`，曾给出下列任务认证；Day23按原Eq6/8与crossing段落修订：

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| CL00-D21-1 | superseded at Day23：旧普适单调/固定W.u./惯量比硬门及未核角度认证撤回；原特殊输入只留历史。请使用CL00-D23-001至003的原Eq6角定义、模型条件及crossing说明。 | withdrawn-task-certification | rejected-and-replaced | Day23 geometry correction; original Sec.4.4 Eqs.5–8 | true |


## Day23：blade夹角、转轴倾角与crossing分段

本次实际回读原PDF14–18，视觉核PDF15 Eq5–7；不是重新通读37页。raw SHA保持，旧CL00-1–11/review flags不变，新条目needs_review:true。

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| CL00-D23-001 | Sec4.4定义θ为两blade夹角，θπ/θν为各blade相对总I的角。Eq6为B(M1)=3/(8π) geff² jπ² sin²θπ，geff=gπ−gν；不是把两blade夹角θ无条件直接代sin²。Eq5的sqrt(j(j+1))有限j夹角处方与经典固定向量长度应分开；本文几何不直接测得任何核态角度。 | angle-and-operator-definition | direct-original | PDF15, Sec.4.4, Eqs.5–7 | true |
| CL00-D23-002 | 原PDF15–16已说明configuration crossing后blade长度改变、可重新张开，并用197Pb(a) Fig10比较该过程。因此闭合引起B(M1)下降的简单图像以所选组态/模型为条件，不要求跨crossing全spin单调。该197Pb例是综述采用Ref60旧实验，不是本篇新测量。 | configuration-crossing-and-independence | direct-review-with-attribution | PDF15–16, paragraph after Eq.7; PDF18 Fig.10 | true |
| CL00-D23-003 | Eq8的B(E2)随sin⁴θπ而变，带显式(eQ)eff；PDF17–18指出重现数据所需较大polarization charge可能反映未计入的额外粒子/core contribution。不能由这个特定模型导出跨核B(E2)≤.1W.u.、固定惯量比或完整独立的AMR判决门。 | model-scope-and-core-boundary | direct-original-and-bounded-inference | PDF16 Eq.8; PDF17–18 discussion of effective charge | true |

Knowledge Impact and Learning Decision：revises旧CL00-D19/21认证及其下游概念页；supports以μperp、明确角定义和组态分段理解shears。计量角度/原子locators不作为真实核态几何观测，条件推导见[[shears-mechanism]]；与Pr/Au比较仍按[[signature-tip-shears-discrimination-contract]]。

## 2026-11-27 — 馆藏原件与覆盖核对

- {"pages": "1–8", "sections": "题名页、摘要、文章目录、§§1–2及§3.1开头"}
- {"pages": "9–14", "sections": "§3.1续、§3.2及§§4.1–4.3，含 Pb 寿命证据与半解耦比较"}
- {"pages": "15–18", "sections": "§4.4，半经典电磁跃迁、角定义和组态交叉"}
- {"pages": "19–24", "sections": "§4.4末段、§§5.1–5.2及§5.3开头，有效相互作用与动力学"}
- {"pages": "25–30", "sections": "§5.3续、§5.4及§6开头，芯转动竞争与粒子–振动耦合"}
- {"pages": "31–36", "sections": "§6续及结语、致谢、参考文献1–90"}
- {"pages": "37", "sections": "第50卷目录"}
- 本次获取的具体覆盖：逐页审读所给物理第1–37页提取文本，覆盖刊载全文、致谢、参考文献表和附带卷目录。图1–20及表1均有可定位的题注文本。若干图页主要保留题注，图5的提取含去重占位。本次仅核读可见文本，图形、数据点及损坏的公式排版留待核查。

| ID | Statement | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| A18-1 | 综述汇集的 Pb 区谱学结果显示强带内 M1、弱跨级 E2。作者报告所选 ¹⁹³–¹⁹⁹Pb 带的寿命推得的 B(M1) 随自旋升高而下降，¹⁹⁸Pb(3) 的 DSAM 与 RDDS 在重叠区结果相符。 | 综述转述的实验结果 | source-reported | 物理第5–8页 §2、图2在第7页。寿命结果见第11–12页 §4.1、图5在第12页、参考文献59–61。图5的点位、方法符号及曲线对应待核第12页。 | true |
| A18-2 | TAC 允许转轴偏离密度主轴。两刃半经典模型以 θ 表示刃间夹角，以 θπ 和 θν 表示各刃相对总角动量的夹角。式(6)以磁矩垂直分量的平方给出 B(M1)，其角因子为 sin²θπ。式(8)的 B(E2) 含有效四极矩平方及 sin⁴θπ。 | 平均场与半经典模型 | source-reported | 物理第9–11页 §§3.1–3.2、式(1)–(2)、图3–4。角定义与跃迁强度见第15–16页 §4.4、式(5)–(8)。逐字录入公式时核第9–10、15–16页。 | true |
| A18-3 | 作者将 ¹⁹⁷Pb(a) 带内能量曲线的拐折解释为组态交叉。交叉前后采用不同刃长，模型允许剪刀重新张开，因此闭合所预期的 B(M1) 下降应按组态分段理解。 | 作者对既有实验的模型解释 | source-reported | 物理第15–16页式(7)后及式(5)–(6)，第18页图10。实验比较点来自参考文献60，分支、插图与模型曲线待核第18页。 | true |
| A18-4 | 对粒子–空穴两刃，正 V₂ 的 P₂ 项给出 θ＝90° 的势能极小，并在带头附近产生近似二次的能量–自旋关系。加入芯转动能后，经典两刃加转子模型以芯惯量与剪刀有效惯量的比值 χ 描述两种机制的竞争。 | 有效相互作用与经典转子模型 | source-reported | 物理第19–21页 §5.1、式(10)–(13)、第20页图11题注。芯转动模型见第24–28页 §5.3、式(17)–(21)、图14–16题注。 | true |

本文是综述。Pb 带头 g 因子与寿命证据分别追溯参考文献58和59–61，Cd/Sn 寿命证据追溯70–73。拟合角度、芯份额和有效相互作用强度依赖组态、角动量分解或模型参数。建议接受同版关联，并据本次逐页回读确认全文文本覆盖。旧 deep-read 标签、脚本通过记录及 Day23 局部核对均不足以认证全部主张。Day23 记录的回读范围为物理第14–18页，其第15页视觉核对属于既往记录。保留现有 unreviewed 和 needs_review 标记。

- CL00-2 将图2精确定位到物理第7页。题注列出衰变纲图、γ 谱、I 对 Eγ、J⁽²⁾ 对 ω、αK、R_DCO 及三项跃迁强度量 B(M1)/B(E2)、B(E2)、B(M1)。物理第6–8页明确限制了高 J⁽²⁾/B(E2) 的单独判别力。
- CL00-3/4 的 TAC 转轴倾角 ϕ 查物理第9–11页式(1)–(2)和图3–4。CL00-5 与 Day23 的刃间角 θ、相对总角动量的 θπ/θν 查第15页式(5)–(7)。若估计芯贡献，将 CL00-5 的该部分定位到第19页 §5.1。有限 j 的夹角处方与经典固定矢量几何分别表述。
- CL00-7 将 Pb 寿命推得的 B(M1) 下降定位到物理第11–12页 §4.1、图5，将模型角依赖定位到第15–17页式(6)、(8)及图9。第16页图8是有效 g 因子，第20页图11是有效相互作用。第12页图5题注提取作 Doppler Shift Affirmation Method，术语采用第11页正文的 Doppler shift attenuation method，并核第12页印字。
- CL00-8 的约10%定位到物理第19页 §5.1，限定为该线性芯修正下所讨论 Pb 带顶部的总自旋份额。质量区惯量比较定位到第22页表1，基准为刚性球。末列表头提取成 J 0 /J 0，须在第22页核对 J/J₀ 的表头及数值。保留 Day19/21 对普适单调、固定 W.u. 门槛和固定惯量比的撤回。第6页的早期 B(E2) 量级采用 (eb)²。
- CL00-9 的两刃加转子式(18)在物理第25页 §5.3，主导条件及有利核区见第31–32页 §6和图19。图20在第33页，是磁转动的电流环示意。CL00-10 的配对加四极哈密顿量与带终止类比定位到第33–34页。
- 图1–20的题注文字均可定位。逐字转录前须核原页的提取疑点，包括物理第2页形变公式，第17页 (eQ)eff 的角动量比值，第19页芯修正根号及式(11)分式，第21–22页式(14)–(15)及 A 的幂次，第25页式(17)–(20)的芯惯量符号和上下标，第29页式(26)后 f₂ 估值的分数排版，第30页式(27)的球谐共轭标记。第31页图18之后的低自旋 cosθ 近似与同段所述 I＝0、θ＝180° 的端点不相容，核原页前不沿用该近似。

## 后续研究笔记（暂定推理）

- [[isospin-symmetry-breaking-and-mirror-energy-differences|镜像核同位旋对称性破缺与高自旋库仑能差（CED）：f7/2壳层49Mn/49Cr与53Co/53Fe微观对齐动力学]]
- [[magnetic-rotation-transitional-tei-core-dissolution|过渡区碲与碘同位素磁转动剪刀容量与核芯转动溶解机制]]
- [[cranked-shears-core-coupling-pb-vs-pr|推转剪刀与核芯耦合模型：铅区（A~190）与稀土区（A~130）磁转动微观动力学对比]]
- [[mr-effective-g-factor-quenching-mechanisms|磁转动有效陀螺磁因子淬灭机制：相对论核芯极化、介子交换流与跨质量区重整化]]
- [[shears-asymmetry-core-response-and-normalization|剪刀不对称度、核芯响应与相互作用归一：固定阈值的条件反例]]
