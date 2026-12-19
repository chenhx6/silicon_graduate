---
type: source
title: "Brüssermann 等 1985 年的 ⁸²Kr 多步库仑激发与外部分支约束"
aliases: ["82Kr Coulex 1985","1985Br18"]
created: "2026-12-19"
updated: "2026-12-20"
status: active
source_type: journal-article
reading_depth: deep-read
title_original: "Multiple Coulomb excitation of the transitional nucleus 82Kr"
authors: ["S. Brüssermann","K. P. Lieb","P. Sona","H. Emling","E. Grosse","J. Stachel"]
journal: "Physical Review C"
year: 1985
volume: "32"
issue: "5"
pages: "1521–1533"
doi: "10.1103/PhysRevC.32.1521"
canonical_source: "doi:10.1103/PhysRevC.32.1521"
citation_key: brussermann_1985_82kr_coulomb
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "APS 刊本首尾、表 II 至 IV、Crossref 的六位作者及 DOI。"
raw_file: "raw/papers/gpt/query/20261219-kr82-2172/coulomb/prc32-1521.pdf"
raw_sha256: "532985eae4338769952f208b9f0afcc4a20e2365b1a9a68f8bbfb83199050d2f"
manifest_file: "raw/papers/gpt/query/20261219-kr82-2172/coulomb/manifest.json"
manifest_sha256: "84b6f53b5a82bc6136aa244bc98a21c268eeaf3ad3fdaee386354efb90f25d43"
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Kr"]
methods: ["Coulomb excitation","particle-gamma coincidence","Doppler correction","gamma-ray angular correlation"]
observables: ["gamma-ray yield","B(E2)","E2 matrix element","branching ratio","E2/M1 mixing ratio","alignment","deorientation"]
tags: ["82kr","coulomb-excitation","branching-ratio","quadrupole-matrix-elements"]
---

# 库仑激发能独立确定 2172 keV 态的分支比吗？

## Summary

**库仑激发独立测到的是分角组的 γ 产额，不能独立给出 2172 keV 态的完整衰变分支。** 表 II 直接列出 1395 keV 产额，但没有独立列出 697 keV 产额。拟合时把 697/1395 分支固定为 12.7(4)%/87.3(4)%，来源是 Meyer 1983。表 IV 的两个 2172 keV 矩阵元和 B(E2) 因而是“新产额加旧分支”的条件结果。若要检验另一套衰变分支，必须松开表 III 的外部约束并重新拟合激发过程。

## Bibliographic Record

S. Brüssermann 等，*Physical Review C* **32**，1521–1533（1985）。[APS 刊版](<../../raw/papers/gpt/query/20261219-kr82-2172/coulomb/prc32-1521.pdf>)与[身份清单](<../../raw/papers/gpt/query/20261219-kr82-2172/coulomb/manifest.json>)。对应 [[tuli-browne-2019-82kr-ensdf]] 的 1985Br18。

## Scope and Reading Depth

- Covered scope 为完整 PDF 第 1521–1533 页，包括图 1–9、表 I–V、式 (1)–(8)、去取向拟合、灵敏度矩阵、相位处理、能级身份、模型比较和参考文献。
- Not covered 包括事件级数据、逐峰积分窗、峰形拟合协方差、探测器效率矩阵、MCE 程序、逐点复原图 5–8、重跑耦合道拟合以及模型参数扫描。下列误差沿用原表，另列的双比是本库由表 II 计算的诊断量。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | 完整 PDF、表 I–V、图 1–9和式 (1)–(8) |


| ID | 性质与定位 | 直接记录和适用条件 |
|---|---|---|
| B85-Y | experimental-fact，1521–1524，图 1–4、表 I–II | 4.6 MeV/核子 ⁸²Kr 照射 ²⁰⁸Pb，反散射粒子与四台 Ge 探测器符合。逐事例多普勒修正后，777 和 2000 keV 处分辨率约 10、17 keV。图 4 将 1395、975 标为观测线，697、1674 仅画入计算纲图。 |
| B85-I | experimental-criterion，1524–1525 §III、表 III、1533 文献 [6] | 2172 态的两支固定如上。2450 态至 1475 和 777 的 975、1674 keV 支固定为 54(4)% 与 46(4)%，同取 Meyer。表 III 的混合比栏带单位，迁移前要核定义。 |
| B85-M | model-result，1527–1529 式 (6)–(8)、表 IV | 对 2172 态，697 和 1395 的矩阵元依次为 0.15(7)、−0.067(33) eb，向下 $B(E2)$ 为 $225^{+258}_{-161}$、$45^{+55}_{-33}$ e²fm⁴。1487 态的 711 为 324(108) e²fm⁴。 |
| B85-P | author-interpretation，1528 和 1532 | 数据无法固定两个高激发零自旋态的干涉环符号。作者将 2172 讨论为双声子三重态成员，2450 可能属三声子群，依赖配态和所取分支。 |

原表和输入出处可直接核实，置信度高。角分组产额来自一次独立的 ⁸²Kr+²⁰⁸Pb 库仑激发采集。对已选分支条件下的绝对强度给中等置信度，外加分支与衰变谱共享输入。表 IV 给 2172 的矩阵元相对统计误差约 4%，系统误差为 45%，正文说明相位项线性计入。矩阵元的符号依赖相位约定，两个分支的边际误差也不能作为独立高斯量相除。

## Table-by-table evidence audit

### Table I and Table II contain the independent Coulomb-excitation yields

Table I gives the measured yield ratios at four particle-angle windows, with the 777 keV $2_1^+\to0_1^+$ line as the common reference. The particle windows are centered at approximately $164^\circ$, $152^\circ$, $144^\circ$ and $136^\circ$, and the γ detectors were at $0^\circ$ and $63^\circ$. Table II integrates the four particle windows into the two γ-angle groups and lists both measured and fitted ratios in units of $10^{-3}$ of the 777 keV yield.

The measured Table II values most relevant to the present dispute are

| transition energy | (0^\circ) measured | (0^\circ) fit | (63^\circ) measured | (63^\circ) fit | status |
|---|---:|---:|---:|---:|---|
| 711 keV | 7.5(1.2) | 6.9 | 7.4(1.2) | 7.2 | independent yield, used as the 1488 keV comparison branch |
| 975 keV | 16.2(3.4) | 4.4 | 4.7(1.2) | 4.6 | independent yield, but its fit is strongly input-dependent |
| 1395 keV | 4.2(0.9) | 4.2 | 4.6(1.0) | 4.4 | independent yield from the 2172 keV decay path |
| 1180 keV | 5.1(0.8) | 5.7 | 4.9(0.8) | 4.3 | independent yield from the 1957 keV state |
| 1957 keV | 8.7(1.4) | 11.6 | 20.0(3.2) | 14.8 | independent yield, with a large angle-group mismatch |

The full Table II contains 15 transitions. The 697 keV line is absent from this measured-yield table. It appears in Fig. 4 and Table III as a branch used by the fit. The 1674 keV line is treated in the same way for the 2450 keV state. Therefore the 1395 keV yield is a new observable from this experiment, while the complementary 697 keV photon yield is not an independent companion measurement in the published table.

The measured double ratios expose the input dependence without providing a new statistical test of the branch. From the printed Table II values,

\[
\frac{(975/1395)_{0^\circ}}{(975/1395)_{63^\circ}}=3.78,
\qquad
\frac{(975/711)_{0^\circ}}{(975/711)_{63^\circ}}=3.40,
\qquad
\frac{(1395/711)_{0^\circ}}{(1395/711)_{63^\circ}}=0.90.
\]

The corresponding fitted double ratios are approximately 1.00, 1.00 and 1.00. These residuals are useful diagnostics of the angular-yield fit. They cannot be converted into a significance for a wrong spin or wrong branch because the paper does not publish the full peak-fit covariance, angle-dependent efficiency covariance, or the complete nuisance likelihood.

### Table III records external inputs and fixed decay branches

The caption explicitly describes Table III as input parameters used in the fit. Its reference column points to Refs. 5–8 and 22. In the paper's reference list, Ref. 6 is Meyer 1983, Ref. 7 is Kemnitz et al. 1984, Ref. 5 is the earlier Coulomb-excitation measurement that supplies the 777 keV reference matrix element, and Ref. 8 is an earlier Brüssermann experiment.

| input used in the fit | printed value | provenance and role |
|---|---:|---|
| $M(E2;2_1^+\to0_1^+)$ at 777 keV | 0.474(10) eb | Ref. 5. This is an external normalization, not a free parameter of the 1985 fit. |
| 2172 keV state, 697 keV branch | 12.7(4)% | Ref. 6, Meyer 1983. This is the critical reused branching fraction. |
| 2172 keV state, 1395 keV branch | 87.3(4)% | Ref. 6, Meyer 1983. It complements the fixed 697 branch. |
| 2450 keV state, 975 keV branch | 54(4)% | Ref. 6, Meyer 1983. |
| 2450 keV state, 1674 keV branch | 46(4)% | Ref. 6, Meyer 1983. |
| 1475 keV state, 698/1475 keV branches | 63.0(4)% / 37.0(4)% | Refs. 6, 7 and 22. These are external decay data, not two independent 1985 Coulomb-excitation yields. |
| 2656 keV state branches | 1168, 1879, 2656 and 711-related paths | The paper discusses a conflict between $^{82}$Rb and $^{82\mathrm m}$Br decay branch sets and adopts the $^{82}$Rb values after using the present data to set an upper limit. |

The 2172 and 2450 branch assumptions are therefore not independent checks from the Pb-target experiment. They enter the forward calculation before the matrix-element minimization. A new 2172 branch set would change both the predicted yields and the fitted $M(E2)$ values.

### Table IV contains conditional fitted matrix elements and derived B(E2) values

Table IV reports the fitted reduced E2 matrix elements and the derived B(E2) values. For the 2172 keV state it gives

| branch | $M(E2)$ | $B(E2)$ |
|---|---:|---:|
| 697 keV | $+0.15(7)\,eb$ | $225^{+258}_{-161}\,e^2\mathrm{fm}^4$ |
| 1395 keV | $-0.067(33)\,eb$ | $45^{+55}_{-33}\,e^2\mathrm{fm}^4$ |

The two values are conditional on the Table III branch fractions, the level scheme, the deorientation treatment and the selected interference phases. The negative sign of the 1395 keV matrix element is a relative phase convention within the fit. It is not an independent sign measurement of the photon branch.

For comparison, Table IV gives $M=0.272(79)\,eb$ and $B(E2)=148^{+98}_{-74}\,e^2\mathrm{fm}^4$ for the 1957 keV state's 1180 keV branch, $M=0.18(3)\,eb$ and $B(E2)=324(108)\,e^2\mathrm{fm}^4$ for the 1487 keV state's 711 keV branch, and $M=0.474(10)\,eb$ with $B(E2)=450(21)\,e^2\mathrm{fm}^4$ for the 777 keV normalization. The last value is explicitly imported from Ref. 5.

### Phase and interference treatment limits the sign information

The MCE code includes multistep excitation, decay paths, internal conversion, unobserved transitions and deorientation. The paper states that seven of the eleven fitted levels are fed by more than one excitation path. Relative phases are represented by interference-loop signs $P_3(I)$. The authors start from IBA-2 phase choices, vary selected signs and find that the data do not fix the phase of the 2172 keV $0_3^+$ state or the 2450 keV $0_4^+$ state. The 2172 matrix-element signs in Table IV therefore cannot be promoted to model-independent observables.

The deorientation coefficient is calibrated from short-lived states using the 777 keV transition and then propagated to other long-lived states. The paper uses this calibration in the fit, but does not publish the full covariance between deorientation, matrix elements, angle-group yields and phase choices. This prevents an event-level re-fit from the PDF alone.

### Table V is a model comparison, not an independent measurement

Table V repeats the Table IV experimental $B(E2)$ values beside predictions from the asymmetric rotor, IBA-2, collective model and nuclear field theory. For the 2172 keV state, the experimental $225^{+258}_{-161}$ and $45^{+55}_{-33}\,e^2\mathrm{fm}^4$ values are compared with model values such as $338\,e^2\mathrm{fm}^4$. These model columns do not supply additional experimental constraints. They inherit the experimental branch assumptions through the Table IV values and add their own level-assignment and effective-charge assumptions.

## Level-identity audit

Figure 4 states that the level scheme used in the Coulomb-excitation calculation is based on Meyer and Kemnitz. The present experiment observes γ rays and tests their yield patterns within that adopted scheme. It does not independently establish every spin and parity label in Fig. 4.

- The 2172 keV state is used as $0_3^+$, with a two-phonon-triplet interpretation. Its $0^+$ label is inherited from the adopted decay scheme and model context.
- The 2450 keV state is used as $0_4^+$, with a possible three-phonon interpretation. This is also an adopted identity rather than a standalone Coulomb-excitation spin measurement.
- The 1957 keV state is assigned $2_3^+$ by the authors from its two observed E2 decay branches, 1180 and 1957 keV, together with the 2480 keV $1^+$ systematics. This is the strongest new level-identity conclusion in the paper, though it still uses the prior level scheme and model comparison.
- The 2556 keV state is favored as $4_3^+$ over the tentative $3^+$ label in Meyer because the 1081 keV angular-correlation evidence is E2-like and the present $B(E2)$ pattern is more compatible with the $4^+$ assignment.

## Independent constraints versus reused Meyer inputs

| quantity | independent in Brüssermann 1985 | reused or externally fixed | conclusion |
|---|---|---|---|
| particle-γ coincidence yields and angle dependence | Yes, one $^{82}$Kr+$^{208}$Pb MCE acquisition, Table I and Table II | Detector response and 777 normalization carry separate calibration inputs | Independent observable, but not an independent branch ratio by itself |
| 1395 keV yield from the 2172 keV path | Yes, Table I and Table II | Its interpretation as the complementary branch uses the fixed 697/1395 split | Independent yield with conditional branch identity |
| 697 keV yield from the 2172 keV path | No separate measured entry in Table II | 12.7(4)% branch imported from Meyer | Reused input, not independent confirmation |
| 975 and 1674 keV branches from 2450 keV | 975 keV yield is measured, 1674 keV is not separately listed as a measured Table II yield | 54(4)%/46(4)% branch split imported from Meyer | The 975 result is conditional on an external complementary branch |
| 777 keV normalization | No, used as a reference matrix element | 0.474(10) eb and $B(E2)=450(21)\,e^2\mathrm{fm}^4$ from Ref. 5 | External absolute scale |
| Table IV matrix elements | Fitted from the new yields | Branches, level scheme, deorientation and phase choices | Conditional derived results |
| Table V model columns | No | Fully model-generated | Comparison only |

## Reproducibility boundary

The PDF is sufficient to reproduce the printed Table II double-ratio diagnostics and to identify the external inputs. It is not sufficient to reproduce the published matrix-element fit. A faithful re-fit would require the event-level or peak-level counts, exact integration windows, angle-dependent efficiency and PPAC response, the deorientation covariance, the complete level and decay input file, the phase-loop choices, and the modified de Boer–Winter program or an equivalent implementation. The source therefore supports the statement that the 1395 keV angle-group yield is independent, while the 2172 branch ratio and the Table IV matrix elements remain conditional on Meyer-derived inputs.

## Analytical Reconstruction

第 1524 页式 (1) 定义同角组内相对 777 的产额。下表按表 II 数字列出，单位为该参照产额的千分之一。每格顺序为实验、拟合。测量误差含解峰和约 10% 的系统项。

| 母态与退激能量，keV | 0° | 63° |
|---|---|---|
| 1488 → 777，711 | 75(12)，69 | 74(12)，72 |
| 2172 → 777，1395 | 4.2(9)，4.2 | 4.6(10)，4.4 |
| 2450 → 1475，975 | 16.2(34)，4.4 | 4.7(12)，4.6 |

对零自旋母态，静止系单光子分布各向同性。若各角组的能量响应、反冲修正和粒子接受度均可比，用两线在 0° 与 63° 的产额比再相除能消去公共 777 标尺。975/1395 的实验双比为 3.775，拟合为 1.002。975/711 给 3.401 和 0.998，1395/711 对照给 0.901 和 0.996。逐项移动一个所报误差，前两组下端仍为 1.531 和 1.546。952 keV 在两个角组也偏高。需回查同一能窗的背景、分辨和峰面积协方差。此处不能将残差换成已排除某种自旋的显著性。

由表 III 百分比和整数能量得 $(12.7/87.3)(1395/697)^5\approx4.67$。表 IV 以刊载中心值相除为 5.00。输出精度和拟合约束的细节待查。两数共享输入，第 1523 页图 4 不支持把 697 当作另测的产额。

## Knowledge Impact and Learning Decision

[[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 中三套实测分支保持分列。[[kr82-2172-lifetime-and-e0]] 只借用给定旧分支的部分宽度，另用 DSAM 核对量级。原刊各角度的全部 15 行与拟合残差在[复算记录](../../outputs/l4/20261219-kr82-peak-balance.json)。

## Agent self-audit triage

- P0，B85-I、M。表 III 第 6 号引文与 Meyer 表 I 归一相符。若把表 IV 再计为独立分支验证，会重复支持旧结果。复验需保留 1395 的两组产额，松开分支、相位和有关矩阵元。
- P1，B85-Y、P。975 的角组差异限制 2450 态的绝对强度解释。先取得逐角 952–975 keV 拟合与效率，再判断异常来源。原表的 0⁺ 标记与后来的 [[nino-2016-82rb-82kr-angular-correlations]] 角关联证据分别引用。

## Extracted Pages

原件第 3–5 页提供观测标志及输入，8–10 页提供系统误差、拟合矩阵元和模型比较，13 页解析文献 [6]。

## Competing Interpretations and Limitations

The page records the directly read measurements and the limits of the available original material. Shared experimental lineage, missing peak-fit inputs, evaluation reuse and model-dependent reconstruction are not independent evidence.
