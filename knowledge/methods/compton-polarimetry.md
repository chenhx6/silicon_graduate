---
type: method
title: "Gamma-Ray Compton Polarimetry"
aliases: [Compton polarimetry, gamma-ray Compton polarimeter]
created: 2026-07-13
updated: 2026-10-20
status: active
review_status: unreviewed
method_type: gamma-ray-polarimetry
tags: [compton-scattering, linear-polarization, detector-response, parity]
---

# Gamma-Ray Compton Polarimetry

## P/A/Q的测量、校准与前向检验

下图只重排已有证据，依据[[starosta-1999-pdco-experimental-test]] ST99-14、[[schmid-1998-gammasphere-polarization]] SG98-13/14、[[garciaraffi-1995-nonorthogonal-compton-polarimeter]] GR95-D17-5及[[nndc-2023-cm245-cf249-polarization-reference]] N245-15。Stokes Qγ与polarimeter Q不同；核模型的P不是观测countasymmetry。reference P本身也有制备/AD/phase/接受和误差，不能省略为仪器常数。

```mermaid
flowchart TD
    RHO["核制备、J、δ、γ角色与门"] --> GAM["光子 Iγ、Qγ、Uγ 与 physical P"]
    GAM --> PRED["预测计数或角分布"]
    RESP["实际几何、阈值、排序与响应"] --> PRED
    OBS["实际净峰、背景与事件 ledger"] --> ASYM["按原定义求 A"]
    NULL["无偏振样本给 a 或 η"] --> ASYM
    NULL --> QCAL["Q 或完整响应标定"]
    CAL["参考 P 与匹配计数<br/>必要时多个参考"] --> QCAL
    ASYM --> COMPARE["匹配前向模型与数据<br/>保留适用的 likelihood"]
    OBS --> COMPARE
    QCAL --> COMPARE
    PRED --> COMPARE
    AUX["AD、DCO、级联、寿命或 ICC 伴随量"] --> COMPARE
    SIGMA["背景、reference、target 与共同校准的联合 Σ"] --> COMPARE
    SIGMA --> QCAL
    COMPARE --> DECISION["支持、限制或保留竞争解释"]
```

无偏振支路只给相对零点/效率层，reference支路还需非零P与matchingresponse；同一calibration进入多处时须保crossCov。若已验证相应线性合同，可用A=QP；非正交/不匹配权重等情形须保完整计数响应，不能仅重新标一条Q线再强制线性。F/曝光/效率与采集时间预算另按其分母比较，不由图中箭头补齐。

这张图不是actualproducer或实验验证，所有缺失的门/接受、原始计数、背景和Σ仍按下文readiness边界保留。

## 共同校准与估计量归一的联合设计

[[polarimetry-shared-calibration-count-design]]依据ST99-14、SG98-13/14保存P/A/Q分层表与本session新设计：两原估计量必须各用自己的Jacobian；同a/η进入reference与target时，需保留Cov(A_t,Q)。六primitive Poisson均值加独立P_ref的声明模型给P=.300，clover localσ=.0194486、SG98 localσ=.0627474，条件binomial Fisher与新MC只核该设计，不认证真实峰拟合或旧实验。

SG98改用balanced-denominator会令响应非线性于P，重标一条线仍不等于修复线性Q合同。F比较需同时给出发射/入射/接受角与photopeak/coincidence效率字典；原Eq13/18邻文不同N措辞不能默认为同一个用户数据分母。必要的独立检查支路应留在Q拟合之外，并核P来源、门、能量/阈值、arrayselection及Σ。

同note“探测器合并”按ST99-15/SG98-15限定：clover在共同P和perpendicular基线权重下，a_j与Q_j相关可使合并A成为kP/(1+λP)，匹配null不够；双分段在photopeak权重匹配时仍线性，但合并η不是算术平均，target权重改变一般引入offset。新Rational反例/条件界不估原阵列偏差，真实迁移仍需逐台/gate权重、Q/η/Σ及共同坐标。

[[grsisort-2026-compton-polarimetry-code]] GRS26-1–10提供实际公开helper/consumer路径：当前固定组件复现mixed跨event索引依赖、newAnalyze未消费secondF和null零误差/重叠bin。默认CMake含Lean而非newAnalyze、Lean又正确消费secondF，是必要版本反证；这些不判历史实验失效。真实ROOT6.40.04组件不等完整GRSISort/GRSIData或actualresponse，A_CE=1−normalizedratio及.5QPcos2ξ也不裸换成ST99/SG98计数式。

同source GRS26-11/12实际原样完整ScalePlot与函数适配器核calibration→target能量角色；同能量回代掩盖倒数反转。原uniformθ平均、声明KN×dΩ平均与point90 response在E→0分别为√2−1、1/2、1，不可据某个2因子裸改经验Q归一；真实geometry/threshold/多散射与Cov仍须匹配输入。

GRS26-13进一步实际编译默认Lean完整source body并以ROOT设计fixture核schema：newhelper keys在该consumer中exit139且目标graphs缺失，legacy keys正控制exit0。生成output文件不等于分析成功；codepath/格式/fit输入须一并attest，设计amplitude与native fiterror不算实验P/CI。

实际primary校准见[[garnsworthy-2019-griffin-facility]] GF19-6–13与[[triumf-griffin-compton-source-calibration]]：source采用A(ξ)=.5 QPγ(Θ)cos2ξ、60Co1332 nominalP90=1/6，reportedQ=.240(.012)。cloverpair90°与crystalΘ68–113°须分开；其它570/1173/1771检查点有共享anchor/source依赖，不能拿当前codecomment或uniformθ kernel冒作实验Q/Σ。原36页主线与关键图表已读，未得actualevents/producer；paper本身为当前code局部问题的必要反证/版本边界。

GF19-15–17/GRS26-14进一步实际核Table2身份和native position基点：GetPosition(dist)含45mm代表interactiondepth，Table2方向相合不等actualdepth或response认证。110/145mm的相同clover90°门会给不同crystalΘ域，Table8三行未全复现；保留source版本/几何点/unroundedproducer边界，不调几何或据countcensus迁Q。

[[nndc-2011-pb207-bi207-polarization-reference]] N207-3/5/6/7/10核207Pb reference的MR、ICC来源、RI–ICC派生Cov及cascade photonpair概率。source singles与totaltransition、detectorcoincidence、已知P四者分开；+.02(.01)不能裸替旧native+.03，near-pure E5强度不直接界定P误差。缺primaryphase/门/finiteacceptance/Σ时只记录reference-readiness，不重标实验Q。

## Purpose

Compton polarimetry infers the linear polarization of gamma rays from the azimuthal dependence of Compton-scattering events. The scattering plane is correlated with the incident electric-field direction through the Klein-Nishina cross section.

## Inputs and Assumptions

- Calibrated energy and position information for the scatter and absorber interactions.
- A defined azimuth convention, accepted Compton-scatter angle range, detector response and background treatment.
- A reference polarization or validated response simulation when converting a modulation to `P`.

## Core Chain

1. Select events with a reconstructible scatter and absorber interaction.
2. Form an azimuthal distribution or detector-pair count asymmetry.
3. Correct or model detector geometry, efficiency, background and accepted Compton-scatter angles.
4. Relate the measured modulation to physical polarization with a calibrated sensitivity `Q` or a simulated detector response.

The analyzing power is a Compton-scattering property and depends on photon energy and scatter angle. It is not the same as nuclear angular-distribution alignment.

[[filmer-2011-agata-sm138-polarimetry-thesis]] 提供一组可直接验算的 346.9 keV 净计数。给一列计数乘 \(a\) 时，无偏振条件要求 \(a\) 等于另一列与该列的计数比。原文定义与放置位置需要对照零点；附录的共同因子会约掉。计算康普顿分析能力时也需区分极散射角与调制所用的方位角。见原件 PDF 84、88、139、143。

[[postma-1959-ho166m-er166-polarization]] 提供两条重叠线经边门区分的例子。同一 \(Q\) 近似下，混合峰的计数比是 \(\sum_i C_iW_i(90^\circ)(1+Q P_i)\) 除以 \(\sum_i C_iW_i(90^\circ)(1-Q P_i)\)。若仅有一个重叠峰比值，得到的是一个加权组合。高低边门提供不同比重的第二组信息，其串扰估计仍进入两条线的 \(P\)。见原刊 683–684 页，式 5。

[[taras-matas-1970-unresolved-gamma-polarimetry]] 进一步说明，只知道分线总强度仍剩一个自由度。两分量的总计数比为 \(\alpha=S_1/S_2\) 时，弱线不对称的可行范围传到强线时缩小 \(1/\alpha\) 倍。若要继续解弱线，需要额外的已知偏振、另一接受条件或额外测量，其不确定度会随反解传递。见原刊式 2–16、表 1。

[[davies-hamilton-1968-gamma-gamma-polarimeter-calibration]] 区分了有限接受度对角关联各阶的衰减与极化仪灵敏度。固定级联夹角 \(\theta\) 的方位扫描只能给出合成调制，故应让理论关联通过实际接受窗口，再与该扫描比较。¹⁹²Ir 的 316 keV 标定中，468 keV 门的 11.6% 串扰要在计数不对称上合并，使参考比由 1.325 降至 1.20。标定若吸收了二次散射稀释，跨源复用须保留二次散射的角分布假设。见原刊 §§4.1、4.4、5.2–5.3。

[[davies-hamilton-1967-ta181-482kev-mixing-ratio]] 的衰变级联分析联用 \(A_{22},A_{44}\) 和线偏振方位调制。同一有效级联内，方向项与极化项的共同 \(G_kA_k(1)\) 可按阶约掉，剩下末跃迁的 \(A'_k(2)/A_k(2)\) 及已测系数。¹⁸¹Ta 的 476 keV 串扰涉及另一末跃迁，原文另行校正。见原刊 §§7–8。

[[reddingius-potters-postma-1968-nd-capture-polarization]] 在取向 ¹⁴³Nd 的俘获谱中给 ¹⁴⁴Nd 的 864 keV 线报告了 \(W(0^\circ)-1\) 与 \(P\)。分析保留先行 γ 数对布居的影响，且表 4 的计数比正好是式 1 的倒数。[[coleman-1958-mixed-transition-angular-polarization-loci]] 以 ¹²²Te 举例表明，应把理论轨迹与实验点一起比较，并在读分支时保留混合线或纯线、宇称标尺及方向系数的协方差。见两篇原刊的图 6、图 4 和 Coleman 附录。

[[diddens-1958-co56-oriented-fe56-polarization]] 的 2.02 MeV 线只通过与 1.75 MeV 共用的宽门对偏振符号提供定性约束。重建数据时保留该宽门证据、1.75 MeV 单线 \(P_1\) 以及限制 2.02 MeV 混合比的既有角关联。见原刊表 3、§7.2。

[[rikovska-1983-irfe-pt192-polarization]] 同篇包含两种实验覆盖。¹⁹²Pt 的 296、308、604 keV 有线偏振与两个角分布系数。¹⁹⁴Pt 的线偏振不足，报告的三个混合比由温度依赖角分布和超精细参数推出。见原刊表 1 及表后末段。

[[kreische-lampert-1974-cd111-linear-polarization]] 利用薄 NaI 晶体的方位逃逸差。测的是 245 keV 线的偏振，可在固定既有 \(\lvert\delta_{171}\rvert\) 时选先行 171 keV 线的符号。其 \(R\) 和含系数 2 的不对称 \(A\) 需按原式解释。见原刊 §§3–4。

[[garber-1974-sb125-polarization-direction-correlation]] 的 332 keV 例保留两组 E2/M1 混合比。两组计算的极化计数比与实验误差重叠，采用不同的级联门后仍然如此。表 3 用 \(P\) 标签标被分析的线，实测列为原生计数比 \(\beta\)。见原刊 §§3.1–4。

[[rolfs-1972-f18-parity-polarization]] 的 ¹⁸F 3134→1081 keV 极化为同母态的宇称证据，不能给另一条 3134→1702 keV 线补一个 \(P\)。原文表 2 同时列有文献混合比对应的偏振计算以及作者实测量，脚注区分其来源。

## Detector Implementations

- Clover and segmented HPGe arrays provide compact Compton event selections.
- GRETINA/AGATA tracking arrays provide many interaction positions and a continuous angular phase space, but still require response and ordering treatment.
- Go 2024 demonstrates a twenty-layer position-sensitive CdTe camera for a 847-keV calibration line. Its likelihood and Geant4/ComptonSoft chain is a detector demonstration, not a universal replacement for HPGe arrays.

## What It Can Establish

With calibration and response control, Compton polarimetry can constrain the linear polarization and electromagnetic character of selected gamma-ray transitions.

## What It Cannot Establish Alone

It cannot by itself fix nuclear alignment, choose a unique mixing-ratio branch, or establish a nuclear-structure interpretation without the transition and population context.

## Boundaries

Physical `P`, measured `A`, sensitivity `Q`, modulation factor `Q'`, and efficiency `epsilon` must be reported separately. A detector simulation characterizes response; it does not establish a nuclear-structure interpretation by itself.

[[zheng-2013-linear-polarization-91ru]] gives a clover-specific in-beam example: the measured asymmetry uses adjacent-crystal horizontal/vertical scatters, `A=([aN⊥]−N∥)/([aN⊥]+N∥)`, and the EXOGAM sensitivity is fitted as `Q=Q_point(p0+p1Eγ)` from known pure E2 transitions. The reported figure of merit is detector- and energy-dependent; the source does not define a universal `Q` or asymmetry sign outside its geometry and convention.

[[garciaraffi-1997-monte-carlo-compton-polarimeters]] adds the response-simulation layer: modified GEANT3/Stokes tracking reproduces five-coaxial, four-coaxial and CLOVER `Q(E)` values to roughly 10% for the tested geometries. Multiple-scatter polarization propagation is essential; first-scatter-only treatment underestimates `Q` in the four-crystal test. The quoted `Q` and `M=εQ²` remain geometry/threshold/window specific.

[[bass-1972-two-crystal-compton-polarimeter]] provides an early symmetric two-crystal coincidence/anticoincidence design; its `R(E,E_th)` and efficiency trade-off are explicit detector-response quantities.

[[klein-nishina-1929-compton-scattering]] is the free-electron relativistic response foundation; it does not include polarization, finite geometry or detector sensitivity.

[[vonderwerth-1995-compton-polarimeters]] supplies POLALI/MINIPOLA modular detector designs and the kinematic-gate/sensitivity/efficiency figure-of-merit trade-off.

[[schmid-1998-gammasphere-polarization]] supplies the segmented-Gammasphere confined/shared asymmetry and Monte Carlo `Q(E)` validation, including high-background `197Pb` parity application limits.

[[droste-1999-ppco-polarization]] extends CLOVER polarimetry to PPCO two-γ correlations; alignment and both detector sensitivities remain explicit inputs.

[[starosta-1999-pdco-experimental-test]] provides the complementary single-transition PDCO validation: `A=QP`, a detector-specific `Q(E)` calibration and four polarimeter/gamma-detector geometries are combined with `R_DCO`. Its `490 keV` case remains E2 versus ΔI=0 M1/E2 ambiguous, and integrated-mode `P` is qualitative unless solid-angle and efficiency corrections are known.

2026-10-17原件补核：ST99-6的Q拟合是`Q0[.31(2)+7(2)×10^-5 E_keV]`，旧Wiki10^-4已纠正。NORDBALL79°单CLOVER标定向EUROGAM所选18polarimeters移用，不提供完整gate/pair response；四组P与integrated P也非独立新采集。[[st99-pdco-calibration-table-replay]]保存全部13行式7重算、未闭合行、NDF和chosenCov排序反例；不把printed边际误差当实际完整Sigma。647的共同E1类别不独立唯一固定11−。

[[droste-1996-pdco-formalism]] is the formal precursor: one statistical-tensor expression covers DCO, PDCO and PPCO, with explicit detector-plane, emission-angle, deorientation and Gaussian-alignment terms.

[[jones-1995-clover-compton-calibration]] is the early four-crystal EUROGAM calibration: `P`, count asymmetry `A` and sensitivity `Q=A/P` are kept separate, with `Q` falling from `0.34(9)` at 197 keV to `0.121(5)` at 1368 keV for a 60-keV threshold. The fit and threshold are geometry-specific.

[[miller-2007-sega-polarization]] extends the response map to side-irradiated SeGA: a `249Cf` α–γ calibration gives `Q≈0.14(2)` near 350 keV and `FM≈5.9×10^-6`. The side orientation, geometric asymmetry and finite-angle correction are part of the calibration identity.

[[aoki-1975-geli-summing-polarimeters]] is an early simultaneous-angle Ge(Li) design: a central scatterer and four analyzers measure `φ=0°,30°,60°,90°` without rotation; majority anticoincidence reduces Compton background, while the ring-reflector summing spectrometer trades efficiency for a flat low background and a practical ≈300-keV threshold.

## Jones1995：标定系数、偏振误差与阈值信息

[[jones-1995-clover-compton-calibration]] JO95-5纠正原有C转录：Eq4是`Q=Q′(B+CE_MeV)`，`B=.29±.03`、`C=0.0±.003 MeV^-1`，不是C中心值.003。换成keV时C sigma为3×10^-6；未给Cov(B,C)，不将边际误差独立拼成曲线置信带。C=0只使Q/Q′为常数，不让Q本身与能量无关。

JO95-6的P并非从一个假定Gaussian sigma直接给定：以70%coaxial在五角度测angular distribution、CLOVER addback作monitor，用STAG拟合子态布居并做finite-angle修正；A/a由另一配置的90°/0°CLOVER及pair-trigger取得。AD与polarimetry有共同normalization/response依赖，不能只把P写成无误差外部标尺。

### 已归一pureE2系数到名义P90

在**pureE2、point90°、同一已归一angular coefficients**条件下，不需要另猜Gaussian布居即可写

$$P_{90}=\frac{\frac32a_2+\frac58a_4}{1-\frac12a_2+\frac38a_4}.$$

这里a2/a4是W/其constant的实际系数，不是maximum coefficients、核attenuation alpha或几何a。由[[droste-1996-pdco-formalism]] Eq4/8/12，pureE2的H2=−sqrt6、H4=sqrt(5/2)；`−H_k d^k_(0,2)(pi/2)`正好为3/2、5/8。比值中的共同归一抵消。mixed multipoles、finite acceptance及非轴对称输入不可直接套此式；2+→0+的triangle/parity强制E2，但5/2→1/2的相容central值不独立排除M3。

令D=1−a2/2+3a4/8，则

$$g_2=\frac{1.5+.875a_4}{D^2},\qquad
g_4=\frac{.625-.875a_2}{D^2},\qquad
\operatorname{Var}_{\mathrm{local}}P=g^T\Sigma_{a_2a_4}g.$$

未知Cov不能自动取零。只固定两边际sigma时，local sigmaP必在`[||g2|s2−|g4|s4|, |g2|s2+|g4|s4]`内；这是线性化与nominal printed sigmas的条件界，不是confidence region或原STAG误差预算。

| JO95 Table2核/keV | 印P(sigma) | 名义point P | 独立a2/a4时sigmaP | 任意两系数Cov的local sigma范围 |
| --- | --- | ---: | ---: | --- |
| 19F197 | .23(.06) | .231608 | .074248 | .046982–.093905 |
| 109Ag415 | .39(.04) | .382772 | .030015 | .008607–.041565 |
| 107Ag423 | .45(.04) | .452416 | .062732 | .044657–.076658 |
| 56Fe845 | .53(.03) | .530864 | .068686 | .044353–.086420 |
| 24Mg1368 | .99(.04) | .986696 | .013941 | .001561–.019654 |

central values接近原表，但部分印sigma不在这个nominal local范围内，Mg尤为清楚。误差末位舍入、原finite-angle/normalization、STAG recipe、额外预算及非线性处理未重放，不能把此诊断升格为作者错误，也不能反推一个不存在的实际Cov。五行A/原表P的Q中央复算及仅A/P局部传播另保存；Q、P、angular coefficients是同链派生列，不增独立证据。

### Qprime识别与跨标定的受限比较

Jones只用文字描述Q′来自KN point scatterer、psi0/90和scatter90°，未印显式代数式。**若**识别成[[starosta-1999-pdco-experimental-test]] Eq6的`Q0=(1+x)/(1+x+x²)`，x=E/511keV，则JO95 B=.29/C=0在1368keV给Q=.098337，而Table2印.121(5)；这没有闭合normalization/fit weighting/unrounded producer，不能宣布原曲线完全重放或自行修改B。

在同一有条件的Q′识别下，490keV JO95/ST99 central曲线分别.197360/.234314，比例1.187241。它们的校准targets、measurement geometry/threshold/selection不同，实际curve Cov及具体device identity未核；这个差值不是统计矛盾或某一个器件systematic原因的认定。ST99提threshold/collimator为可能解释，不是经本任务证明的因果。

### 计数型figure of merit的使用条件

JO95-7原Eq5是`F=Q²(Nperp+Nparallel)`，其中N是当次接受的计数，不是source报告的21%/125%相对NaI photopeak efficiency，也不自动等于其它array的absolute epsilonQ²。Fig5是同采集的离线threshold scan，点间共享事件，不能把所有点误差独立使用或仅看图指定普适最佳threshold。

在a=1、known Q、无背景且条件总N固定的二项模型，`Pr(perp)=(1+QP)/2`，Fisher信息为`NQ²/(1−Q²P²)`。source F是小asymmetry时的统计信息近似；未知Q/a、背景、selection和shared calibration会降低或改变信息。这个推导不填造原Fig5计数、cut Cov或新的优化结果。

[冻结输入](../../outputs/learning-daily/20261016-DAY15-ado-angular-distribution-geometry-run-01/day16-jo95-calibration-input.json) SHA-256 `c3d74a1088d3cb691571aa72a64b74d833b03180192d78fcae99abfc25163f66`，[脚本](../../system/scripts/day16_jo95_calibration_audit.py)与[完整结果](../../outputs/learning-daily/20261016-DAY15-ado-angular-distribution-geometry-run-01/day16-jo95-calibration-audit.json)核source/input/code hash；H与Jacobian独立差分核验通过。source JO95-8/9保留条件边界，未取得STAG、actualSigma、finite-response或事件；当前只L2核算/L3设计。

## Simpson1983：效率分母与共享sector模式

[[simpson-1983-sectored-geli-compton-polarimeter]] S83-8/10/11给出更具体的count/response边界。其Eq7保留

$$\epsilon_c(E)=\left[\frac{N_\parallel+N_\perp}{2N_s}\right]_{\theta=0}\epsilon_s(E),
\qquad F_\epsilon=Q^2\epsilon_c.$$

Ns为single-crystal计数率，epsilon_s为absolute singles效率。若**就在此theta0、相同selection/曝光T和singles归一**下记`Phi_ref=Ns/epsilon_s`，纯代数给

$$F_{\mathrm{count}}=Q^2T(N_\parallel+N_\perp)
=2T\Phi_{\mathrm{ref}}F_\epsilon.$$

不能漏掉2、曝光和normalization，或把Phi_ref自动认成总4π photon emission rate。Jones的90°数据还需匹配角分布/曝光，才可比count-F。S83的1.9%是对指定NaI reference的relative efficiency，不能当absolute epsilon_c；Fig2 stat<1%同时有最多10%source-strength systematics，Fig5/6 stat<2%也不提供完整Cov（S83-15）。

### 同事件进入两个计数时须保留Cov

对`A=(aN_perp−N_parallel)/(aN_perp+N_parallel)`，令D为分母，在known a条件的局部传播为

$$\operatorname{Var}A=\frac{4a^2}{D^4}\left[
N_\parallel^2\operatorname{Var}N_\perp+
N_\perp^2\operatorname{Var}N_\parallel-
2N_\perp N_\parallel\operatorname{Cov}(N_\perp,N_\parallel)\right].$$

若a也拟合，还需`dA/da=2N_perp N_parallel/D²`及与counts的cross-Cov；P=A/Q再加入Q/calibration依赖。不能只从一条总多重性直方图或共同ADC推断它们独立。

原Table1的60Co1.33MeV数据给n=1/2/3/≥4约38/42/18/2%，双sector约75%相邻。它与Table2 polarized calibration不是同一采集。下面只用该nominal aggregate检验统计可识别性，不从中估原beam实验实际Cov。

按原Eq6的quadrants `(1,2),(3,4),(5,6),(7,8)`，本任务**选择**每orientation一个Boolean计数：V为两竖直quadrant对的OR，H为两水平对的OR。实际硬件是否双填、互斥、加权或优先路由未得；本选择不是原producer认证。另**选择**相同marginals pH=pV=.25，以加强“连两边计数均值也相同”的检验，不把.25写成观测。

在全部255个非空bit patterns上，对source aggregate和chosen means作正概率LP：pHV可在0–.20；再加全部8个cyclic rotations对称，仍可在.0375–.17125。显式极端mask分布、非负/约束残差与primal–dual证书均保存。它们是统计可行witness，**未证明为真实Compton transport可实现的response**；结论限于这些汇总输入不能唯一恢复chosen routing下的joint overlap。

若这个统计模型的source-event yield为Poisson lambda，则Cov(NH,NV)=lambda pHV；若总事件数固定N，则为N(pHV−pH pV)。在a=1、pH=pV=p、局部A传播下，两种情况下均有`Var(A)×yield=(p−pHV)/(2p²)`。cyclic模型两极端给1.70和.63；naive independent Poisson会给2.00。这里yield不是4π photon rate；没有actualQ，**不能**将其解释为真实P精度改善或实际paper误差修正。

真正可解除歧义的下一输入是：同calibration/gate/threshold的逐事件完整sector mask、core energy/time/eventID、H/V权重与互斥策略，和background/a/Q共同误差预算。S83-13的低能单sector照射发现约5%反向电耦合脉冲，说明需保留电子串扰negative control。S83-14又说明，1369keV校准F随threshold近似平坦，不妨碍弱峰高背景在更高threshold下受益；peak/total的改变不是普适Q或epsilon。

### 已知P与Qprime的伴随来源边界

S83 Table2的known P由Ref6（4430keV由Ref1）采用，未在本次取得这些原文重做；Fe在3.43MeV beam下P=.57(.01)不能无条件替代Jones 3.0MeV下的P=.53(.03)。相同transition并不固定布居/alignment和P。S83的158Er应用又用naturalMo Coulomb excitation复校，不把三者统计独立性混为一谈。

全文直接伴随复核没有补出Jones所缺Q′显式式或B/C producer recipe，因此JO95-9保持open；不靠再拟合B/C或堆历史response曲线消除这个归一缺口。原S83 Pt只写元素未给质量数，本次删去旧Wiki192Pt；不从记忆补另一个同位素。

[冻结输入](../../outputs/learning-daily/20261016-DAY15-ado-angular-distribution-geometry-run-01/day16-s83-pattern-input.json) SHA-256 `71401a867ac26cb29d70c7be67f6aa435286aa1163754169c4404a251fcbfaca`，[脚本](../../system/scripts/day15_s83_pattern_identifiability.py)、[LP结果/证书](../../outputs/learning-daily/20261016-DAY15-ado-angular-distribution-geometry-run-01/day16-s83-pattern-identifiability.json)与S83-11保持同一chosen模型。此bounded exercise的stop contract已满足；actual sector/Cov/transport缺口仍保留。

## Sources

- [[jones-2002-calibration-compton-polarimeters]]
- [[simpson-1983-sectored-geli-compton-polarimeter]]
- [[garciaraffi-1995-nonorthogonal-compton-polarimeter]]
- [[butler-1973-three-geli-compton-polarimeter]]
- [[logan-1974-generalized-polarimeter-merit]]
- [[go-2024-demonstration-nuclear-gamma-ray-polarimetry-cdte]]
- [[longfellow-2026-gretina-energy-ordering-polarization]]
- [[lauritsen-2025-gamma-angular-formalism-tracking-arrays]]
- [[zheng-2013-linear-polarization-91ru]]
- [[garciaraffi-1997-monte-carlo-compton-polarimeters]]
- [[bass-1972-two-crystal-compton-polarimeter]]
- [[klein-nishina-1929-compton-scattering]]
- [[vonderwerth-1995-compton-polarimeters]]
- [[schmid-1998-gammasphere-polarization]]
- [[droste-1999-ppco-polarization]]
- [[jones-1995-clover-compton-calibration]] JO95-5/6/7/8/9/10。
- [[starosta-1999-pdco-experimental-test]] ST99-6/7/8/13。
- [[droste-1996-pdco-formalism]] DR96-8/9；pureE2的H与分析轴约定。


## Gammasphere双分段的P/A/Q与actual峰面积

[[schmid-1998-gammasphere-polarization]] SG98-4–12在不可旋转的两分段Ge中定义confined C/shared S，并以unpolarized source的eta=Su/Cu修正：

\[
A(C,S,\eta)=\frac{\eta C-S}{\sqrt\eta(C+S)}=Q P.
\]

它不是genericclover平行/垂直的同一计数公式。C包括两侧confined总和，其中一侧在sideADC的zerochannel；该zero是已触发fullphotopeak但sidechannel未过threshold，不是无效事件。按原定义改变cut后需重定eta/Q。

| 层 | 本篇实际对象 | 必要独立输入/条件 |
| --- | --- | --- |
| physical P | 反应平面内/外electricfield分量差和比；给定gamma方向、spin/purity/population与gate | calibration的P由已知pureE2和a2/a4推得，不是从同一A除已校Q作独立验证 |
| measured A | 上式的C/S及eta，不是(C−S)/(C+S) | 真实peakfit/背景、energy/threshold、两侧zero与同detectorselection |
| response eta | unpolarized152Eu的S/C，可能需energy interpolation | 同cut/threshold/arrayweights；不能借Fig9的130keV实例认证Fig10的60keV样本 |
| sensitivity Q | calibration A/P；actual约.043/.047/.052于1368/847/415keV | 与A共享校准依赖，实际fitCov；geometry/threshold不变才可迁移 |
| efficiency/F | 双分段epsilon是photopeak；传统四方向epsilon_c为coincidence | nearA0、knowneta/Q、统计主导时F≈epsilonQ²；高背景拟峰系统项需另核 |

### 真实432-keV行：同名asymmetry不能互换

SG98 Table3给197Pb432 line：C=30934±402、S=4449±125、eta=.163±.003。依原Eq15中央值A=.04152823。直接(C−S)/(C+S)约.7485，另一个balanced-denominator `(etaC−S)/(etaC+S)`约.06250，都不是这篇Q所校准的A，不能沿用原Q换算P。source列A=.041(.011)、P=.75(.20)；其Q取normalizedMC/calibrationcurve，未给精确curve coefficients，不从圆整A/P造出新的独立Q。

源Table3的误差来自DAMM多peak/background拟合，不能令Var(C)=C、Var(S)=S来覆盖这些误差。对n=C+S，A的梯度为

\[
\partial_C A=\frac{(1+\eta)S}{\sqrt\eta n^2},\quad
\partial_S A=-\frac{(1+\eta)C}{\sqrt\eta n^2},\quad
\partial_\eta A=\frac{\eta C+S}{2\eta^{3/2}n}.
\]

完整P=A/Q传播用`gPᵀΣ(C,S,eta,Q)gP`。若只为诊断把quoted C/S errors当独立，432行σA≈.00980；eta error另给敏感性.00611；换sqrt(area)仅得.00508。这些不是作者full error budget的重建，不能擅自把两项quadrature称新实验error。C/S拟合与eta/Q校准可有共同Cov；Q从Acal/Pcal得，Acal–Q的依赖尤其不能忽略。

对无背景、固定n、knowneta的**声明二项模型**，`pC=(1+sqrteta A)/(1+eta)`，exactconditional

\[
\mathrm{Var}(A\mid n)=\frac{1+(\eta-1)A/\sqrt\eta-A^2}{n}.
\]

nearA0才回到1/n及F形式；sourceEq17是独立Poisson层的相应误差式，不是对任意净peakareas与systematics的保证。这个推导不生成新counts或替换源fiterrors。

### 原表closure与高背景反证

实际七行Table3重算中，六行按C/S整数、eta/A最后位舍入盒相容；294-keV的eta.061/C16622/S1226给A=−.0481061，而印−.045，当前printingbox未闭合。要强求印刷中央值需eta≈.0617505，这个target反推值不被当独立标定，更没有修改输入。缺unrounded producer、原逐detectoraggregation/threshold/peakledger；原因未决，未宣称原文错误或重新拟合P。 反推eta仍落在reported .061±.001的测量边界内，A差也远小于quoted .019；这是printcentral复现边界，不是实验数据矛盾或新的校准结果。

源作者本身指出inband P的离散和部分>约36%的幅值受高背景peakfitting限制，并用AD的相近形状反查。约36%属于其purehighspin-dipole/maximumalignment比较，不是任何conditionalgamma的通用上限；不能把超界中央值夹到.36，也不能拿这些P精度去做无Cov的δ强拟合。其符号pattern对E1link/负宇称的支持保留为作者有条件解释。

两种calibration反应、同197Pb数据的不同处理、alternate44pagepreprint/16page期刊版都不自动增加独立实验。实际197Pb为12台80–100度、60keV side threshold、约270/271-keV bandgate；精确energy/gate选择应回原谱，不能仅凭近似label匹配其它measurement。

复算[day16_sg98_polarimetry_preview.py](../../system/scripts/day16_sg98_polarimetry_preview.py)的冻结input/actualtableaudit保存七行、原errors、梯度与printingfailures；这是本日恰好Day17无学分知识preview，不重记formal17。下一高信息输入是matchingeta/Q与background/fitCov和event/cut ledger，而非任意加counts或Q插值调参。


## EXOGAM已知E2校准：比值误差与回代依赖

[[zheng-2013-linear-polarization-91ru]] Z13-7/9/10/11的原Eq.(4)与Table I给Q=A/P。必须把“中央值可以复算”和“同一误差预算可复现”分开：11项中央值在printing rounding下相容；若括号σ是同一比值的marginal标准差，一阶局部传播须满足

\[
\left|\frac{\sigma_A}{P}-\frac{A\sigma_P}{P^2}\right|
\le\sigma_Q\le
\frac{\sigma_A}{P}+\frac{A\sigma_P}{P^2}.
\]

这是Cov正半定/Cauchy–Schwarz的必要界，不是独立误差假设。原316-keV项A=.17(.02)、P=.513(.002)、Q=.331(.008)的名义下界约.03769，已高于.008；即宽松允许所有中央值/误差末位各半位，保守下界.02755仍高于.0085。586、974、1054也保留这种条件不闭合；823的名义不闭合不能通过宽松rounding检查，故不将其列为稳健排除。原σ定义/producer缺失，不据此宣布原实验错误或重估P/δ。

以printed11个Q为独立输入的声明拟合是p0=.38616115、p1=7.39668×10^-5/keV、χ²=9.98029；作者.39(.02)、.00006(.00003)及Fig.5标签11不改。这些数并非原协方差/拟合配方的认证。Q_i本就来自A_i/P_i，以相同A_i/Qfit(E_i)回到P_i只检查样本内残差；应保留Cov(A_i,Qfit)与跨点calibration Cov。更多反应道或更多回代处理不自动增加独立标定。

复核原件和[冻结input/计算](../../outputs/learning-daily/20261018-DAY16-dco-rdco-mixing-ratio-convention-run-01/z13-calibration-audit.json)的目的是定位缺哪一层误差。应取得matching Compton净计数/门/背景、a与Q拟合Cov、A2/A4联合Cov/未舍入参数后才作实验error-budget或δ联合拟合；当前仍是Day16下的partial17知识预习，无正式17学分。


### FOM比较要与同能量同response的Q配对

[[zheng-2013-linear-polarization-91ru]] Z13-13的1368-keV文字点给F比4.4、Q=.135(.005)对.121(.005)。在同对象F=Q²epsilon_c假设下，Q²比仅1.244792，条件epsilon比3.534727；这不是独立效率测量，更不等于物理偏振P提高。该能量超出Table I列到1264-keV的校准点，印刷curve外推给.160078而文字另报.135；缺selection/parameter及cross-Cov，保留中央差，不用外推替换原比较点或判实验冲突。原F未给误差，不从同数据反推epsilon再当独立companion证明F。


## GRETINA：半因子、reference角色与真实cut tradeoff

[[morse-2022-gretina-polarization-sensitivity]] M22-4/5/6/8/9/11与[[longfellow-2026-gretina-energy-ordering-polarization]] L26-23/24给实际calibration链。两篇都用A0=Q Pbar/2；同P/同响应下改成A0=Qnew Pbar须同时Qnew=Q/2，不能固定Q删半因子。若声明uniform reference、无background、knownQ的连续p(ξ|P)=[1−κQP cos2ξ]/(2π)，则P=0的Fisher information/yield为κ²Q²epsilon/2。因此同observable可在Q²epsilon数值改变四倍时保持同一information；跨instrument比较还需epsilon/estimator合同。这是条件统计推导，不是原实验beamtime测量。

Morse的6-quad tracking与L26的12-quad energy-order/noaddback不同；L26 Eq19曲线来自同一tuning后的模拟GRETA500–2000四点，不是本run实测多能Q。作者说调到σ100≈7mm可匹配A0，却使sim apparentP90降至约.85、实验约1，并明确7mm不是实测分辨率。这个必要companion不闭合应与曲线一起保存，不用一个matched A0认证整套response。

原cut表真实中央值：Ft≤.1使Q提高到.314，但F只余baseline的.25、F/Q² impliedepsilon仅余.0974。ψ60–80°的相应比例.3922/.2113。没有Q–F Cov，不再造epsilon error；更高Q是否有利必须连同选择损失和目标likelihood检查。

[[lauritsen-2025-gamma-angular-formalism-tracking-arrays]] L25-30的Q=.33(.04)来自1173 coincidence polarizing 60Co1333，measured/ideal amplitudes .016/.048。未加γγ条件的source singles可为unpolarized reference；同源γ在coincidence条件下却能polarize，不能只按能量或核素名当同一reference。其Q也不能未经gates/角响应/归一转换直接替代Morse .196。

详细matched transition/plane/phase/数据独立性账见[[gretina-25na1041-polarization-response-contract]]。源A2=0可用未相除系数连续计算P，actual intensity=0则P undefined；两种0/0边界须分开。两点energy-ordering的Compton plane换序不变不代表reaction plane/Doppler方向不变，≥3hit与其它拓扑也需实际response。


### 角覆盖平均、event平均与Q重标必须一致

[[longfellow-2026-gretina-energy-ordering-polarization]] L26-27–29实际公开Fig4的218点coverage与2908点P曲线重放，按图示CθP/Cθ给约.377923/.543870，正文写about.35/.53；原approx不是精确误差声明，未取得实际kernel/未舍入producer，因此只记录重放未闭合。Cθ若是counts per θ-bin就用dθ；改用cosθ要1/sinθ Jacobian，不能再随意乘sin。图形提取不等于rawresponse。

在声明factorized kernel下，event-weighted平均为∫CθWlabP/∫CθWlab，与sourcecoverage平均∫CθP/∫Cθ不同。更一般harmonic涉及〈Sigma P〉，不自动等于〈Sigma〉〈P〉；缺joint θ/ψ/point/ξ kernel时，分别平均不能恢复其相关。统计fitCov与这种响应measure中的相关是不同对象。

经验Q本来由A/(κPbar)校准，换平均定义须同时换Q。若true A=κq Pbar_event，则Q_C=q Pbar_event/Pbar_C；校准核与目标核只有相同weighting-ratio才会在transfer时抵消。把target换成更合A的平均却固定旧Q不是独立response修正。

真实cut .044/.028的gain1.5714在声明knownresponse/uniformξ/无背景且固定角形状的共同偏振幅度模型中需retained fraction>.40496才提高counting information。sourceC图积分约.19669不是实际Compton-selected count retention，不能拿图形就判原cut优劣或给束流时间。此例的完整identity/readiness保留在[[gretina-25na1041-polarization-response-contract]]，不将22Ne的C迁给25Na1041。

### 数据库POL字段要回到原文A0/P定义

[[nndc-2025-a25-mixing-reference-records]] N25-4/5/10实际核了2026Lo01的Na/Mg XUNDL。Na1041的POL=.043(.008)转录L26的A0；该实验定义A0=Q Pbar/2，所以不能直接把POL放进physical-P栏。XUNDL的编译、原paper表与多种处理仍是同一采集，不是三次独立偏振证据。

target/gamma identity还要保留版本：25Na1041在当前Adopted为3459.4→2418.3，XUNDL用3459→2419；Mg XUNDL原G3971不能静默改成Adopted3970.3。官方PDF的靶厚度µg与primary mg相差1000，也限制从转录对象直接构建response。可复用的身份与MR谱系写在[[gretina-25na1041-polarization-response-contract]]；尚未取得actualresponse、jointCov或新的独立选根证据。

### 统计张量到Stokes：纯标定通过不认证任意mixed路径

[[ucgretina-2021-polarized-emission-code]] UC21-1–9固定公开代码并实际抽取编译。POL编译门、nuclear angular correlation与polarized EM开关分开；Reaction的P(m)→rho保留全部rank，ITDecay在衰变更新前取parent tensor。仅计算出W或启用alignment，不证明光子Stokes与Compton分析已一致启用。

原Stokes表达式中Cplus/Cminus×F在禁戒CG处可字面0/0；本run的mixed k0和pureM1 k4失败控制显示：norm有限正而P1/P2为NaN。独立helicitytrace给物理有限值；同1→1 pureM1与mixedlabel δ0的norm相同、代码却一过一失败。应保持原失败，解析约去公共CG后再作另名验证；不能遇NaN置0、截断rho或把calibrator pureE2通过当作任意mixed producer认证。

Morse spin2→0 pureE2控制确实通过，这限制对其原标定的归因；当前只有内核/明示helpers，未取得其exactbinary、geometry、macro、后处理或actualresponse/Cov。若同一selection经reference校正后的ξ acceptance均匀且只留cos2项，源码KN核对无偏振电子给A0=〈Sigma P〉（该声明jointkernel下），若另用Morse的A0=Q Pbar/2，则Q=2〈Sigma P〉/Pbar；只有附加factorization才可写2〈Sigma〉。Stokes的2φ轴旋转、经验Q半因子与finiteangularattenuation是三种不同的因子。

### 非轴对称输入需核同一tensor的两个收缩核

[[ucgretina-2021-polarized-emission-code]] UC21-10–13保存实际对照。Cplus/Cminus×F的公共CG应解析消去，不能浮点0/0后置0；有限H只解决这层数值表达，不自动修复所有Stokes。源码角采样使用P_k^κ的dκ0合同，Stokes归一使用d0κ，二者对奇κ差(−1)^κ；相同PSD tensor的角采样I与独立trace匹配，但Stokes归一核不匹配。轴对称κ0 benchmark看不见这一条件。

另外，原literal pureM1 1→0且只含偶κ的coherent态，I/Q/V过而U反号，CG比全有限，隔离了另一个linear-analyser相位问题。eθ/eφ轴、Jones U=2ReJθφ和Compton消费端−U sin2Φ必须一起核，不能仅把拟合cos2振幅正负当完整Stokes验证。声明511keV/90°散射的K45/K135对照是点模型，不是阵列计数或Q标定。真实I=0时保留P undefined；单个helper极限猜测未观察则如实撤回。

### 有限fullq设计与数据响应仍是两层

[[ucgretina-2021-polarized-emission-code]] UC21-14–16把Jones代数、fullq d_(q,m)收缩与有限H放在同一合同中，另名计算IQUV；Q+iU=−2tau_plusminus*的conjugation决定虚部符号。18个声明case/540点（12个新PSD矩阵事前冻结）与独立photontrace闭合，Rz/纯极限/nonPSD/truezeroI控制也过。这个数学证据没有把原public代码修成已验证producer，也没有补actualgeometry、interactionorder、后处理、background与共享Cov。

使用时先保存density/EM/nativeδ/轴与Stokes定义，再将光子密度矩阵通过matching response作用到实际事件/参考归一。单emitter正性只保证该模型的光子域；Q、计数FOM、实验branch CI及gatedreference仍须各自真实输入。新的数值零门不是能量阈值，absδ很大也仍是含小干涉的有限值。

### 源能谱实际运行后的三层检查

[[riley-2021-ucgretina-energy-response]] R21-7/13/14给能谱响应本身的必要反证：同一NSCL十二quad数据按能区取不同有效层参数，.4/.9mm outer分别改善不同低能方面，近photopeak的partial charge collection仍未建模。作者明确今后polarimetry/tracking还需现实segmentation与partial collection；能谱吻合给出的是该source/选区下的约束，Q还须匹配的偏振observable。

本run七quad源MC默认coax/back/outer=1.5/2.5/.9mm虽与其Table2 II相同，阵列、SDK、周边材料与源/门身份仍各自核查。R21 continuum的1172/1173target＋LaBr1332gate，与L25的1333target/1173gate角色相反；Compton continuum不是偏振角分布本身，不能从一个common source名迁Q。约210keV背散射检查只验证机制尺度。

[[ucgretina-2024-geant4-11-source-replay]] UG24-3–11实际构建G411/11.4.2无POL源程序，保留all-empty decay truth和仅process-name兼容后的空槽失败；另名source-only记录副本的有效core/IP在同种子1000history下逐位不变，beta/boost未认证。程序exit0不足以确认truth，整个binary文件SHA不同也不足以判定物理记录改变。

实际geometry companion进一步区分宏语句与有效volume：原decay的preinitialize源框命令下Eu152从Target出发；仅移到initialize后，primary从euTape出发并有有效POLYETHYLENE。新几何recipe的探测记录可以改变，不能和仅记录层改动混作同一不变性要求。源能谱/finite-MC合同见[[gretina-eu152-source-response-replay]]；全阵列几何warning、历史模板与matching Compton Q仍缺。

### 公开源能谱能约束什么：Eu152实际数据的readiness门

[[ucgretina-2012-eu152-public-calibration-data]] UE12-1–11取得NSCL2012七quad的run20源/run7背景ROOT。实际egam1keV/bin，source/background entries约1125万/173万；按宏1800–3000而非README1540门计算，a=13836/30293=.45673918，与printedp0接近，声明finitePoisson背景时σa=.00468656。该数只支持对应window的归一算术，没有MC模板/拟合Cov便不称fullresponse复现。

两个grossROI经同a扣背景会共享Cov：n_i=y_i−a b_i，条件Var≈y_i+a²b_i+b_i²Var(a)，非对角≈b_i b_j Var(a)。实际预选121/1408附近grossROI给crossCov≈1387.57counts²；它既非净Gaussian峰面积，也非已测eventCov。Sumw2N0/defaultsqrtN不证明独立事件；同数据更多hist/拟合不增加独立校准。

公开InBeam例的ξ还有truthIsFEP/同crystal/two-IP选择；isolated selector无序反例必须连同上游GRUT BuildFrom的decompE降序排序反证，不能直接归因原实验。相等最大值和binary版本仍需actualinput核查。两校准ROOT只有energy/labθφhist而无TTree/Comptonξ，不足以识别P或Q；这份七quad数据也不能裸迁到Morse六quad或L26十二quad。unpolarized geometricalreference、polarizedQcalibrator与γγ-gated reference的统计对象要随事件分母保存。


### 60Co校准要保存目标、门和选择定义

UG24-30–34另给可核的相同极限：unpolarized4→2→0 pureE2、point reference不分析其helicity时，first/last P在90°均1/6；同一个P不等于相同能量的KN分析能力或实际arrayQ。小M3/finitegate/response可改变结果，须带条件而非只靠角色名字判断。

同pure模型把各reference平面的正局部P直接平均会得19/189，正确在共同目标轴积分无gate的reference方向却恢复无偏振。Q_J+iU_J的spin2轴旋转需先进入平均；Q_J为光子密度分量，polarimeterQ(E)另定义。这个反证说明scalar Pbar必须依附原分析plane/weight合同，不能任意混合局部轴。

[[co60-gate-role-response-benchmark]]将R21的1173target＋LaBr1332gate、L25的1333target＋1173gate和公开两GRETINA-crystal pair例分别保存。原生nuclear angular correlation可在photon polarized EM关闭时运行；这约束方向分布，不认证target的polarized response。矩阵数值一致也不认证实际post-processing或Q。

UG24-21/27的实际记录控制显示，缺失γ占位和跨晶体prefix back标记会改变相应输入对象。逐晶体back、整event back和prefix不是同一个选择；没有原producer时，不据公开hist名字替原校准分母。

### 60Co参考输入的共同误差分量

[[nndc-2013-ni60-co60-reference-records]] N60-3/5/9/11：1173 MR−.0025(22)的σ=.0022、两评价对象同源；S CC为理论更新而旧comment另含实测评价。pointgate模型在明确phase假设下给Covδ=Jσδ²Jᵀ；角色差的σ≈.0008204，误当独立会得.0023719。此项共享误差并非完整reference/arrayQ calibrationCov，不能用小central差重测δ。真实response还须同target/reference/选择/角/归一匹配，原1980phase正文未取。[[co60-gate-role-response-benchmark]]保留实际branch抽样与同输入MC的内部核验，不能把pair相容性变成实验Q验证。

### Jones2002：校准态节点与reference身份

[[jones-2002-calibration-compton-polarimeters]] J02-14–21的新self-audit与原human-reviewed前缀分开。pure2→0/m0的W=(15/2)x²(1−x²)、Q_J=W，θ90°也为零强度，P未定义；不能先约因子再将极限P=1填回节点。0→2→0 pointfirstγ的物理helicity±1给中间w(±1)=.5，a2=5/14/a4=8/7、P90=+1；原w±2文字与同段系数不合，保留printed边界，不声称正式勘误。

p456 onlym0/±1 family在p0<1时P90=1，而W90=5(1−p0)/4；p0=1正好无光子，p0=.4在60°仅P=.6。它与[[co60-gate-role-response-benchmark]]的4→2→0 unpolarized/identitypointtag P90=1/6是不同source preparation，不能借高P校准数填Co60。

J02 Table1两条314.78的母态376.28/445.00与理论P−.94/+.96不同；需同alpha门/母态/response。假定同响应、接受后光子份额f时Peff=.96−1.90f，f=48/95时零，目标−.94含声明5%错分量得到−.845；这些仅污染设计，未测真实分量或Q。P列为2002理论，实验角系数转录1998原数据，不计两个独立实验。

### 223Ra原α–γ/α–electron校准证据的匹配层

[[jones-1998-ra223-alpha-gamma-correlations]] J98-1–13现已原读。2002Table1的AD源于1998同实验，P为2002理论，不能计独立polarimetry。两314.78原Fig8分别属于376.278 E1与445.00 M1母态，必须保留alpha门/父态/response；本runpointP为−15/16/+.96，非新测P。

113.159是174.58/174.62 E1/E2未分开的γ峰；同correctedcoefficient层的E2光子份额f与总分支份额F相差(1+CC)权重，原L/M电子companion又是subshell响应。固定印刷纯系数的条件mixing可同时容纳a2/a4的marginal误差，不能把centralf差叫冲突或恢复实际jointCI。原PIN单component的uniformcap衰减估计也不能替actualsource/Ge/门完整Qk，Qk不等于polarimeterQ。

新original读取支持reference与companion的身份；原逐峰窗口/面积、响应、完整Cov仍缺。2002理论列与1998局部theory差别须source版本核，不以自设舍入cell否定原采集。

### 223Ra校准：重复placement不提供分量偏振权重

[[nndc-2001-223ra-reference-and-2026-intensity-records]] N223-1–10：旧342.654/G62.45 MR0.29(5)无显式号，按[[tuli-2001-ensdf-format-manual]] sign未知；2026XUNDL实为2019绝对γ强度编译、无新MR/P。新113.1/314.9的两个placement各重复同一组RI且col77为&未分区，不能相加或默认各一半来构造P_eff；旧113.11的@分区也不能裸迁到J98的α门。

同旧RI/同响应条件下，113.11 E2份额由photon .2222变为total .5872、L/M electron .9493/.9549，支持电子选择与γ选择的区别，非新实测reference纯度。真实α门/背景/峰面积、分量与response/Cov仍需matching输入。回忆里误把62.45终态写成61.431已由能量闭合纠正为280.182相容候选；原47行计算始终使用正确J9/2→7/2，不更改原数。

### CdTe模板推断、能谱归一与Q定义的迁移门

[[go-2024-demonstration-nuclear-gamma-ray-polarimetry-cdte]] G24-16–25的新self-audit保留旧humanprefix。原νj来自各division能谱fit，azimuthinnerlikelihood固定ν并迭代P；Fig5先归一后cut，不能简化成每φbin任意free scale，也未恢复真实jointprofile/Cov。P=.57(.04)主要eventselection系统项、Q′/P共享同data，GRAPE同步monitor未给可合并的独立P，所以reportedP、modulationcurve和Q不是三次独立实验。

G24的Q′=Q_G P与[[morse-2022-gretina-polarization-sensitivity]] M22-5所据UNC author-preprint的A0=Q_M Pbar/2有半因子差。只在sameharmonic、P/response/ε全匹配时Q_G=Q_M/2、F_G=F_M/4；不同实际selection/角平均不能只靠数字转换认证迁移。G24Table1b/c参数错配与847GRETINA标签引用GRETA模型曲线的边界另存，不重写原值或给统一技术排名。

当前Dataavailability为作者reasonable request，原count/templates/partition/Cov未取得，experimentalL4fit notready。单signalhist的解析profile/Schur只作使用前设计，见[[modulation-curve]]；没有造假raw或联系作者。印刷summary重放给F约2.3275e−6、40–120°名义收益1.44，窄cut的F比.457仅在loss参照相同条件成立，不保证真实beamtime最优。

Go/Morse这个公式比较以上游实际读到的UNC preprint为限，VoR未得，不据此断言作者真实producer误用或VoR仍逐字相同。

### 上游Si/CdTe方法的空间区与排序能区

[[tsuzuki-2021-sicdte-template-polarimetry]] T21-4–13：其νj按first-hit xy的16个空间region能谱fit，不是每φbin自由scale；Ba unpolarizedsource是独立response null，Kr两种P分析共享数据。Q在T21是modulationfactor，Q100才对应Go的full-sensitivity；不能按字母裸换数。

原75keV twohit ES=min(E1,E2)规则只在一次scatter+completeabsorption、E<255.5keV时对全角成立。847在66.628°跨ES/EA大小，存在两种energyorder都给physicalθK的情况；须实际position/ARM/cut算法，不以此估Go错序率。pointsource两hit互换仅使plane normal反号时，共同轴cos2φ不变，不能泛称错序必翻polarizationsign。真实incomingaxis/response仍会变，需完整角合同。

T21reported.962±.008stat±.015sys合成.023保留；不擅用独立quadrature .017替换。原子Kr高P及约50%作用概率都不能当核847的calibrationP或selectedabsoluteε。数据同为作者reasonable request，experimentalL4输入未齐。

### AGATA CE/Cs校准：modelP与reference响应的同层要求

[[bizzeti-2015-agata-triple-cluster-polarimetry]] B15-1–15原11页/10图5表已读。真实104Pd555.8/108Pd433.9的As来自CE/Cs ratio，P来自GOSIA/靶中能损/ME模型，Tables3/4用eventweightedP，Table2仅countercenterP。其50×10积分点不计独立实验；Cs不同能量即使重加权仍有约.013 residualcutspread，Pmodel与共享referenceCov未给。

source同φzero的Eq9/10 endpoint sign与operationalfit系数存在literal反号，pureE2/axis及AppendixB sine公式亦有已隔离边界；不按P/As符号直接判EM或修改原table。pairedsign/axis转换须一起做，A=As/P可在成对变换下不变。本文F的ε按impingingγ而非emitted4πγ，不能裸比Go绝对ε或其它F。

完整geometry退化还需sinθcr=m/E−sin(α/2)，不同于只检查两energyorders的physicalcos；source555.8/α3.4°cosback−.48268支持其角cut考虑。source实验均值/χ²可重放，108平均误差独立权重仅.03096 vs报.034未闭合；保留未知weight/Cov，不用更多toy重构原误差或把成功数当新实验信用。


### 位置交换与真正的多解反证

[[suffert-1959-proton-capture-polarization]] SEH59-4–12原件使用normal轴P，Fig3四计数比为scatterplane/normal，不与现代plane轴同号。位置交换能约去固定detector效率/曝光，跨位置相对效率漂移与eccentricity/background仍须控制。两条unpolarized线只校eccentricity，不提供所有能量的p。共同校准Cov不能重复计入quotederrors。

同原件25Al2.69MeV实测P=.11(.14)对TableI一套AD候选有判别力，但作者用另一套已报AD得x=.72/2.3、P0/.19，明确保留两解。偏振companion必须绑定同一跃迁和所采用的AD数据/phase/response，不能将“增加偏振”当作唯一赋值的保证。


### 同一E3线仍需相同布居与参考方向

[[fagg-hanna-1959-polarization-measurements]] FH59-12/15/17：综述的O166.13MeVE3例在不同Ep/alpha-reference或beam-reference下有近完全偏振与近无偏振报告。能量/EM相同不足以复用calibrationP；未分辨gamma-role还要混合各自response。FH59原p/R/r的确切映射见[[modulation-curve]]，原Me50响应producer、完整接受角和Cov未恢复。综述复述/原图不增加独立实验。


### Overall coincidence效率取消并未认证分析器response

[[hamilton-1948-successive-quanta-polarization]] HAM48-7–9的两个α是两个photonrole的coincidence效率积；不是任意φ依赖的Compton响应。原pure分类中一半的P与这两个scalarweight无关，另一半在等权时完全抵消；不能把两种情况都写成无需校Q，或从null推unpolarizedreference。原源的角度/效率次序及纯序列假设需随结果保存。


### 135Pr：a(E)不是Q，oldoriginal不是correctedversion

[[garg-2015-135pr-magnetic-rotation]] GA15-4–12核IUAC2015的a=N∥unpol/N⊥unpol约.93(.06)，原countΔ无Q除法；同135Pr的Matta/Lv属于其它campaign/response。固定counts的a变换/共有Cov只作条件设计，不能用单一globala去强配两条分支或重复加σ。2019erratum正文未得，原2015Δ与[[nndc-2008-135pr-selected-mixing-records]] XUNDL3旧复制都不充作最新更正。


### Palit2000原件：a与Q两层校准，数值不随引用迁移

[[palit-2000-rh99-clover-polarimetry]] P00-1–12实际8页原读。Eu152给a≈1.00(.03)，knownpolarizedlines再定Q=(CE+D)Q0，C=−.000099keV^-1/D=.446；与Garg2015reported a≈.93(.06)及其真实Q是不同对象。1117原式重算Q=.134178、P=.37264与reported.37相容，rounded误差和Cov(C,D)/referenceledger仍缺。Na241368 reference的实际方向tag/接受未完整给出，不能自行代P=1/6。原Eq5字面KNprefactor的倒数边界不影响固定角Q0比值，但不认证finitegeometryproducer。


## 偏振输运与merit：GR97原件补核

[[garciaraffi-1997-monte-carlo-compton-polarimeters]] GR97-5–14与[[gr97-stokes-response-and-merit]]保留完整Stokes正性/2φ旋转、出射部分偏振的纯态混合、原TableI绝对ε与M的派生关系。验证60/150/60keV样本不与统一50keV表裸合并；历史校准与同程序模拟也不增独立实验。Eq9非负degree不能代核谱学signedP；原producer/response/Cov未得时，不迁移40%/10%或hardware排名。


## 软件字段存在不认证偏振响应

[[geant3-vmc-2026-compton-baseline]] G3-2/3/5/7/8：当前标准G3COMP不消费POLAR，uniformphi和同RNG偏振对照明确其unpolarizedbaseline身份。真实代码组件的KN/守恒通过不验证polarimeterQ；transportcuts还需与GR97电子学threshold/geometry分开。

[[pb207-gated-polarization-reference]]以N207-2/3/14/15保存一个实际序列的条件反例：交换target/gate保持同W却改变P；smallupperintensity不保证同阶P变化。nativephase/finiteacceptance未得时不将理论pointP乘入原实验Q。


## Butler1973原式：a先修计数，P随后除Q

[[butler-1973-three-geli-compton-polarimeter]] B73-D17-1–14重新原6页核：Eq3 A=(aNperp−Nparallel)/(aNperp+Nparallel)、Eq4 P=A/Q，无旧Wiki误写的1−alphaA分母。a≈1/accuracy1%由unpolarized56Co/66Ga独立relativeabsorbereff标定；knownEM/AD预测P与同时测A再给Q，是另一层。原C=0±.005MeV^-1/B=.84±.04的Qprimefit无Cov，不迁Ni1977或clover/tracking。

Table1 Ex2935的E1光子Eg967与Fig3同母态2935groundγ不同P，不把Ex作calibrationenergy。原七行A/P近Qcentral；印a2/a4裸point公式有P>1等不闭合，未原fit/finiteanglecontract不clip或重标Q。源门改善background比不等countretention/FOM；原counts/Σ缺，新的6000/4000计数仅声明design。


## Twin1970的θ0null、Comptonψ与R

[[twin-1970-polarization-angular-correlation-40k]] TW70-D17-1–14新16页核纠：ψ82是Compton角而非emissionθ，R.21(.02)用于2231keV非1.5MeV。θ0yield只校relativeanalyzereff；R另由Fergusonfinitegeometry算、Ar1460校within5%、adopt10%error。原sumpeakN与P=-A_0−90/R的符号不可套相反axis；Qk核角attenuation和R/modernQ名分开。

其pureM2的844 reference解770δ歧，而770–1159γγ作者称无新增信息；2261偏振单独可容多Jπ。校准/companion必须按actual观测信息增益选，不把correlation数目或旧R数值当通用保证。新pointKN82/90对照只是component，不重建原finiteacceptance/Σ。


## 单planarGeLi的Q=2A命名

[[ewan-1969-single-geli-polarimeter]] EW69-D17-1–10原letter3页/表核：Qraw=(difference)/(averagepeak)=2A、Qcorr=2A/P；同observable改通常A/P需除2，847原15.7%对应.0785，4.43MeV6.4%对应.032，不能当detector突然多2倍灵敏度或迁B73Q。这里N为单晶转动两次fullpeak，不是clover两个scatterplane。

后续EW69-D17-11精确桥证明其p353印式可表示强度比r=(1+p)/(1−p)，475的r>1不是有界p失效；此前failure解释已撤回，作者P命名/Ref9body仍需定向核。833负Qraw也不是P测值；低能photoelectric全能峰稀释和16cmorientation接受都属于该装置，不能用曲线倒推fraction/Σ或仅凭sign指定δ/Jπ。


## 非正交的真实分母与Q3零条件

[[garciaraffi-1995-nonorthogonal-compton-polarimeter]] GR95-D17-1–12新4页核：原eff-normalizedpointEq10的Q3=0，非正交不必有unpolarizedoffset；φ0/60的Q=.75Q0、alpha−1/3给A=QP/(1−QP/3)，确须完整inverse。与B73原P=A/Q分开，不能以删除Wiki错分母为由抹掉此真实非正交项。

原extendedEq12延拓是作者合理假设，不是actualchannelcos2kernel已验证；alpha未知时一knownP不能分Q1/Q2，two distinctnonzeroP或fullresponse才补识别性。Fig2四/八pair、f2/ε3倍给smallPmerit1.5只simplegeometry，Fig3Q/eff/M共享modifiedGEANT3且threshold升Q降M，不迁当前public标准code/experimentalarray，原Σ缺。


## Sectored实测参考：先分relative与absolute效率

[[schlitt-1994-sectored-compton-polarimeter]] SC94-D17-1–16原11页核：relativeεcoinc=(V+H)/Ns(corefullpeak)约25%@3MeV/260门，而F=ε_abs_coincQ²用25cmabsolute分母；还需ε_abs_core，不能把relative25%或Table4total25%裸填。150门4438Q7.93(.31)%/fit7.954与Table4总述约9.5未标门分开，旧Wiki合并已纠。

Pd622tag/512probe nominal90°P1与TableactualP98(1)%、Coa=.9899(.0052)各是独立角色；B73引用的AD/P标尺仍共享source。原附录两角方案未实测，Eq28literal缺常数与角域不闭，独立Eq27微分得+14只内部一致性候选，不认证新校准/修raw。NRFsign前提和实际门/Σ保持。


### 有界偏振度与偏振强度比

[[ewan-1969-single-geli-polarimeter]] EW69-D17-11/12：pureE2原印rEW=(1+a2+a4)/(1−2a2−a4/4)严格等于(1+p)/(1−p)，所以p=(r−1)/(r+1)，不能用r>1判有界degree失效。相同已归一pointAD另有W0/W90=1+p，那个比值是发射角比，不能与电矢量比混名；finitegeometry/混合/门需另合同。原作者意图尚未由书章核，保持ratio解释为精确可行字典，不修raw或造新实验P/Q。


## 含背景merit的每orientation约定

[[logan-1974-generalized-polarimeter-merit]] L74-D17-1–10原3页核：背景扣除N=T−B、t每orientation、Iincidentrate、εunpolarizedfullenergyeff。原Eq2等价VarN=N+2B的独立背景估计噪声，不适任意峰fit/sidebandCov；sourceM无背景极限εQ²/[2(1−Q²P²)]，smallA为εQ²/2，与其它F常数约定分开。

原977表ε1.6/1.0任意单位/S1.3/.2非旧OCR16/10/13，Table2replay有小差保；同source固定S/潜在第二absorber×2eff是假定，不新增不同P实验。relativeσA/A与未知Q/a/nonorthresponse是不同目标/预算，真实counts/Σ缺时不从M出新P/δ/CI。


## 门重放先核实际读出

[[vonderwerth-1995-compton-polarimeters]] VW95-D17-1–14新原9页核：POLALI独立Es/E′已知role才能按Eq8做70–110gate；MINIPOLA共同energy和sector仅timing/orderingunknown，不能让新algorithm补成actual分段energy。137Cs crosstalk10^-6只原control域，neutrondamage还使resolution漂移。

原Table3 target66/67Zn→product69/70Ge，287.2/288.0近线不同parent/反应，不能迁EM/MR。εc半sum×absoluteεa与relativeeff/SC94relativecoinc不同，原F跨能区文字有反例/冲突保，不只用sourceconclusion作普适ranking。Qfit/aperture模型/knownP共享输入，不作独立三证据。


## 当前跨装置合同入口

[[polarimetry-shared-calibration-count-design]]的“跨装置observable-response合同矩阵（Day17整合）”将十一个原件对象与atomiclocator、实际N/相对零点/P–Q标尺及ε–F分母放在同表，并列最可能改变判断的六项actualinput。它整合已读原件和旧日priming，不新计实验或盲测；尤其保EW69ratio解释的修订，SG98特殊分母、GR95真实nonorthsum与B73误转项分开。使用前先匹配该行观测与读出，不按装置名/同γ能量迁Q。


## 对称两晶体的N是coincidence分数

[[bass-1972-two-crystal-compton-polarimeter]] BA72-D17-1–13原11页核：N=nco/(nco+nanti)，Qsource为两转角N的差和、R才是与boundedP关联的分析能力。不能将N改C/anti后沿用R；分子/总和共享事件，σN非两个独立count比。原Rσ只stat、排TablePrefσ，不能以calibrationchain已知为由删除target/referenceCov。

原relativemerit=R sqrt(Nbar)，Nbar非absoluteε；20Ge行central阈值比较无globaloptimum/CI。sameEg的Mg/C反应P不同、doubleComptonreference也有geometry/knownMg假设，proposed4crystal/511veto/数字读出未成为原两crystal数据。先matchactualobservable再比较当前矩阵。

### 130Cs四条link的实际使用边界

[[simons-2005-130cs-chiral-structures]] SIM05-D17-3–12实际以Jones1995 Q和四link的DCO/P支持共同parity；Table列是physicalP，且mult全M1/E2，不能当rawA或pureM1。原Q/a/cuts/逐linkgates/Σ未给，四负中心/所印sigma仅1–2的描述量不能造独立jointsignCI。[[polarimetry-shared-calibration-count-design]]“130Cs：把通用响应合同应用到四条实际link”保存逐行身份/门列与七sameparent条件强度比；δ修正、原lowerlimits及无寿命/absoluteB界限保留。

### PPCO不是两个singles的乘积

[[droste-1999-ppco-polarization]] DR99-D17-1–14原fourN响应与[[ppco-joint-response-and-information]]给jointW、PP1/AA1和PP2/AA2的精确字典。AA1=Q1Q2PP1，AA2=(Q1P1+Q2P2)/(1+Q1Q2PP1)，不是普遍Q1Q2PP2；normalizedfourN三shape自由度，原Table1仍留多候选。它复用ST99同164Yb及NORDBALL→EUROGAM假设，不增加独立实验；原18unit/逐门净面积/背景Σ缺时不重做χ²或Jπfit。

### 经典两光子相关的A不是单光子不对称度

[[falkoff-1948-polarization-correlation]] FA48-D17-1–8的原cos2φ/2/7→1.8与新CG核，使旧Wikicos²转录撤回；等价cos²需要改为b=2A/(1−A)并保overallconstant。[[ppco-joint-response-and-information]]“Falkoff1948：相对电场角不是探测器方位角”说明P1=P2=0仍可PP1非零；只有同轴/同角色/同响应才经Q1Q2桥到AA1，不是原1948instrumentQ或现代Co60实测。

### Aoki1975：两装置的效率、门与归一分开

[[aoki-1975-geli-summing-polarimeters]] AO75-D17-1–13原件中，前六segment多方位polarimeter的一个analyzer summing效率约scatterersingle的1/40（Fig4）；后ringreflector是另一个backscatter spectrometer，abstract约1/10、正文>400keV约1/10、Fig11caption>500keV less1/10，旧Wikiquarter撤回。Fig7两0/两90称4倍省时只是该设计，未给跨装置merit完整账。

Fig9先以1332peak归一，背景20倍改善是relative形状；不是同曝光绝对backgroundrate，也不能和不同window的Fig11效率拼beamtime收益。通常ring100–250keV、reflector100–2000；Eu的Fig10/11 ring160–240，Fig12降至70–240出现122/244但tail吞弱峰。约300keV practicalfloor与7keV FWHM@1333属于后spectrometer，不是前polarimeter universalthreshold/Q。

本sessionsingleCompton point核：θ150–170、1332keV的E′为227.146–215.754keV，仍在160–240门；原文below200近似不能作严格上界。E→∞极限511/(1−cosθ)约274–257keV。122/244的反散射pointE′低于160，说明lowergate提高低能接受的条件机制；不代actualmultiscatter/chargecollection/eff或断言原experiment失败。实际source/tagratio方向/|κ|及joint识别边界见[[ppco-joint-response-and-information]]“Aoki1975：实际tagged湮没基准与ratio方向”。

### SeGA侧入射的a和总峰计数

[[miller-2007-sega-polarization]] MI07-D17-1–13原a=Uperp/Uparallel≈.127，反ST99的a；不是offset或P。实际25%/3%选择的5000totalphotopeak在knowna/Q设计给sigmaP.3086，支持原约.3量级但不补fullΣ；Eq14平均方向效率single≈.000299与FM5.9e−6有明确分母。[[polarimetry-shared-calibration-count-design]]“SeGA2007：a的倒数约定与5000全峰计数”保实际15unit/αtag/原四P order与finiteangleproducer边界、Qrel/跨array外推误差，不将sourcecontrol迁fastbeam。

### physicalP不能由isotropicAD自动置零

[[vaillancourt-taras-1974-three-multipole-formulas]] VT74-D17-1–14原Eq52明确warning；[[three-multipole-polarization-response-contract]]给positiveM=±1/2的3/2→1/2 M1/E2 exact例，δVT=√3±2使I1而P90=±√3/2。R_K*Kcal的零CG分母应先消成finiteproduct，不将AD零项删成P0；声明phase/axisymmetric域，不认证任意coherentρ/实际核fit。原p=J0/J90、p′才boundedP，Eq56精确桥A=QP；这是历史ratio命名实例，不补EW69作者意图或原Ref9body。

### 35Cl1763：布居正性可以在指定合同内选根

[[taras-1971-phase-defined-polarization-formulas]] T71-D17-9–15及[[cl35-1763-polarization-population-replay]]以原Table5 a2/a4、calculatedR、N90/N0和p ratio做新central replay。指定5/2→3/2/two-multipole/sourcephase时，四centralδ候选仅M1E2 +2.6833给非负foldedq；支持作者该中央逻辑，不是新Jπ/δ测量或原误差band复现。完整jointΣ/finiteacceptance、literalpureM2/printed区间与全J7/2族未重放；p/R/N同链不计独立P。positiveq有时有力，不能因此跨核/门泛化。

T71后续T71-D17-18–20将Table5 AD边际sigma矩形与正布居作完整条件投影，exactopen-cell/临界点/∞核约[−17.5908,−.8973]∪[.7502,3.1187]；不是jointCI，也未重现作者.73/3.27。literalpureM2 p在该ADbox上限2.0754小于printedpbox下限2.22，只限制当前point/box解释，不改原近极限候选或称实验冲突。细节见[[cl35-1763-polarization-population-replay]]“AD边际误差箱：精确分区与原口径边界”。

### 90度点参考不是全角最大分析能力

本session已完整读[[miller-2007-sega-polarization]]，MI07-D17-14/15的后续问题以[[garciaraffi-1997-monte-carlo-compton-polarimeters]] GR97-D17-1–4的原462/466两页公式定向核作companion；不重称GR97新全文/原GCOMPOL重放。Miller Eq4的Q0(α)=(1+α)/(1+α+α²)是90°点参考；其数值与general-angle**singleCompton**核的全局最大不恒同。改变normalization名称不等重新标定Qrel，原publishedcurve/误差保持。

这里α=E/(mec²)、μ=cosθC、t=1+α(1−μ)=E/E′；θC是Comptonpolarangle，φ是散射平面相对入射E-plane，均不同于核emissionθ/φ。对free、unpolarized、initial-rest electron，未分析出射光子偏振，GR97 Eq3两正交φ强度给点分析能力

\[
q(\alpha,\mu)=\frac{1-\mu^2}{t+t^{-1}-1+\mu^2},
\qquad q_{90}=\frac{1+\alpha}{1+\alpha+\alpha^2}.
\]

它是analyzingmagnitude，不是核physicalP或出射Stokesdegree。prefactor仍(E′/E)²；Day16已否决的漏prime猜测不复活。

#### 全局最大值的证明与数表

令D=t+t^-1−1+μ²。导数符号由

\[
\partial_\mu q=\frac{\alpha(1-\mu^2)(t^2-1)-2\mu(t^3+t)}{t^2D^2}
\]

决定。α>0且−1<μ≤0时分子为正；两端μ=±1给q0。在0<μ<1令w=μ/(1−μ)>0，驻点等价于

\[
4w^4+(12+8\alpha)w^3+(12+16\alpha+2\alpha^2)w^2
 +(4+8\alpha)w-\alpha^2(2+\alpha)=0.
\]

降幂系数只有一次正负变化，且w0处为负、正无穷为正，故Descartes判据给唯一正根；它就是全域唯一maximum，θC,max<90°。α=0 Thomson极限为90°/q1。脚本独立symbolic核导数、变量代换与q90，不以anglegrid最大值当global证明。

| E keV（理论输入） | θC,max | qmax | q90参考 | qmax/q90 |
|---|---|---|---|---|
| 333 | 84.9362° | .807179 | .795473 | 1.01472 |
| 388 | 83.8888° | .769044 | .753179 | 1.02106 |
| 511 | 81.6606° | .691802 | .666667 | 1.03770 |
| 1332 | 71.0704° | .401515 | .346750 | 1.15794 |
| 1763 | 67.4653° | .328826 | .272123 | 1.20838 |
| 4430 | 55.5063° | .158322 | .113990 | 1.38891 |

这些是free-electron point函数，不是所列能量参考线的新实验calibration。低α角偏移约α²/2 rad；高α的主导平衡w≈√(α/2)使qmax/q90→2，两者本身都随能量衰减。新数值低/高α控制相合，不外推成实际高能阵列灵敏度。

#### 两hit阈值改变可用角域

若**声明**恰一次Compton、两个独立读出沉积Es=E−E′和Ea=E′均≥T，则除E≥2T外，还需

\[
\max[-1,1-m_ec^2(1/T-1/E)]\le\mu\le
\min[1,1-m_ec^2T/(E(E-T))].
\]

该区间可能为空；E122/T60和E150/T60虽E>2T仍无这种singlecollision事件。E333/T150允许θC约104.940°–150.707°，unconstrainedmax不可用，最佳允许边界q≈.650232；T60则仍可达84.936°/q.807179。它只是可复算运动学设计，不是GR97实际器件ε、SeGA未给cut，亦不适用于SG98的含side-ADC-zero confined定义或一般multiscatterpattern。

#### 对实际Q/merit的边界

在同一输入P/相同正交轴、接受已匹配且只含声明singleCompton的正权response时，Q可写相应q及方位项的加权平均，qmax是该层的上界；q90只是一种参考。真实多次Compton会继续传递偏振与能量，GR97-2的原model示例已经说明后续散射会改变instrumentQ，不能将此primarysinglepoint上界当全阵列定理。电子binding/材料、trigger/partialcharge、背景、错序与实际response也不在本计算内。

最大q的pointangle不等最大FOM角：finite接受/效率、曝光、事件唯一性和jointΣ要另给，任意缩到零solidangle的“最优角”不提供实际beamtime优势。此分析限制MI07“limitedtoQ0”若被外推为所有角上界的字面解释，不改其333/388实测Qrel=.18或宣告其测量失败；两个能量的差仅约1.5/2.1%。

复算`system/scripts/day17_point_compton_maximum.py`，本run `pointQ-contract.json` / `pointQ-result.json`；before/exercise/freezes与GR97定向scope/prefix保护记录齐。决定`limits`90°reference当全角上界和maxsensitivity当maxmerit，`supports`明确实际cut/角域/归一；无actualQ/δ/P或实验CI更新。

SeGA核reference的currentcompanion见[[nndc-2023-cm245-cf249-polarization-reference]] N245-1–15：当前(E1)/MR空、旧无号混合幅度、anomalousconversion/BrIcc层分开，MI07-D17-16保真正pureP/phase/接受/Σ缺口。新官方body提高identityreadiness，不自动给新Q或证明原标定失败。

N245-16/17、MI07-D17-17的sameparentpureE1必要a2关系为−16/11；原summarycentral有小残差，但actualΣ/共同门与接受未核，独立误差下约1.73σ不能当实验reject。[[polarimetry-shared-calibration-count-design]]“Cm245同母态：先检验共同P标尺的必要关系”保存exactrank与marginalbox边界，不据其重标Q或给混合号。

MI07-D17-19/20的最后选择检查区分inclusive未观测α与strictantiα。matchedresponse可给小a偏置量级，headlinecounts本身则不能认证该匹配；actualsorter未取不重标Q。见[[polarimetry-shared-calibration-count-design]]“SeGA singles：未观测α与严格反α不是同一选择”，保commoncalibration/小类接受/normalizer边界。

## Day22 checkpoint111：同一计数预算先区分样本与校准

[[miller-2007-sega-polarization]] MI07-D22-R111-1/2以实际原式限定a约定、photopeak与selectedcounts；一般不能把Npeak、Ngatedsignal和Npolarimetry写成同一个N。该文3%/25%与5000全峰的roundedcontrol给σP≈.309，不是225.8keV/别的器件效率或新SeGA误差。

令x=Nperp、y=Nparallel、D=x+ay，采用Miller的`A=(x−ay)/D,P=A/Q`。梯度为

`g=(2ay/(QD²), −2ax/(QD²), −2xy/(QD²), −A/Q²)`，

相对于`(x,y,a,Q)`。全部误差用`VarP=gᵀΣg`；若Q和a由同一reference得到，不能删去其相关项。仅在两raw计数独立Poisson、a/Q已知、无背景且bins独占时，`VarA=4a²xy(x+y)/D⁴`。当a=1时才回到`(1−A²)/N`；a不平衡改变相同N的有效信息。净峰拟合、sideband与事件重用需实际likelihood/Cov，不自动继承此式。

已知Q、a未知的两bin目标样本只能定`μperp/μparallel=a(1+QP)/(1−QP)`；增加相同target计数不能补掉缺失的独立a约束。chosenwitness用Q=.2、P±.3、a=.9/1.14445配相应正yield给同(954,940)均值，五项解析/有限差分/Fisher/正性控制通过；它不声称actuala误差允许该区间，也不构成核模式歧义的实测证明。

对当前225.8设计，应先由匹配null/reference/pilot确定a/Q、接受/效率、背景与lineyield，再固定检验目标和Θ。只有这些输入支持的计数/曝光区间才可给proposal预算；两模型均值分离、P正号与δ分支排除是不同目标。参见[[lv-2019-chirality-135nd-reexamined]] LV19-D22-R110-1–3；needs_review: true。

## Day22 checkpoint113：效应分离度不等检验功效

以下只用旧134未验证的A0=−.08770、A1=.02885作统计目标诊断，不认可其核/探测器预测。额外假设a=1已知、无背景、exclusiveselectedcounts且N固定，则Nperp∼Binomial(N,(1+A)/2)。对预先指定的单侧α=erfc(z/√2)/2，选择最小整数k使PrH0(Nperp≥k)≤α，再在H1下计算检验功效；z只指定假阳性率，不是检验功效或模型为真的概率。

| 条件目标 | selectedN | z对应单侧阈值 | exact H1拒绝概率 |
|---|---|---|---|
| 旧A0与A1分离 | 663 | z3，Nperp≥342 | .48666 |
| 旧A0与A1分离 | 1841 | z5，Nperp≥948 | .49188 |
| A1相对零正号 | 663 | z3，Nperp≥371 | .01101 |
| A1相对零正号 | 10803 | z3，Nperp≥5558 | .49886 |

另选1500/23000counts可在各自指定目标下给约.934/.916功效；它们不是最小设计解，也不转换成真实小时。五项概率质量/最小整数阈值/功效控制通过。原P混合模型、a/Q/背景、selectedrate和机制参数域未验证，故本表不提供D6真实预算或chirality反证。

该练习沿[[lv-2019-chirality-135nd-reexamined]] LV19-D22-R110-3区分旧均值分离与正号目标，并在[[miller-2007-sega-polarization]] MI07-D22-R111-2计数合同下说明功效定义。实际设计还需calibration/背景likelihood和指定Θ；若a/Q自由且无独立约束，增加targetN不能修复结构性不可识别。needs_review: true。

## Day22 checkpoint115：独立matched-null四计数的条件检验

[[miller-2007-sega-polarization]] MI07-D22-R115-1/2为当前225.8方案提供统计组成部分，所有数值是任务控制，不是该线实测或proposal预算。假设四rawcells独立Poisson、events独占、无背景、calibration已知physicalP0，并且energy/gates/acceptance/arrayweights使两sample共享有效a。令target(x_t,y_t)、null(x_c,y_c)，则

`odds=(x_t/y_t)/(x_c/y_c)`，`Ahat=tanh[log(odds)/2]`，`Phat=Ahat/Q`。

在行/列margin条件下，`X_t | margins ~ Hypergeom(Ntotal,Kperp,Ntarget)`；fullPoisson因子中的a与未知yield尺度消去。非零A的conditionaldistribution另乘`[(1+A)/(1−A)]^x`再归一。无需把a当精确已知常数，但null校准的计数不确定性已包含于四格联合对象，不等于“无校准”。绝对P仍需Q，sign解释须已知Q符号。

局部Poisson方差为`[(1−A²)/(2Q)]² (1/x_t+1/y_t+1/x_c+1/y_c)`，与完整四参数Fisher逆矩阵吻合；有限样本不宣称无偏或新CI。chosen整数table(954,940;900,1000)、Q=.2给P=.3、σlocal≈.16188、单侧p≈.03463；四倍chosen表p≈.00011565，不称检验功效或真实曝光。六项条件概率/直接Poisson/Fisher/失配控制通过。

若target有效a与null不同，P0也可精确给同四均值；因此conditional统计消nuisance不验证物理shareda。净峰减背景、reusedevents、非独立reference、energy插值/γ角分布造成权重不同、或未验证的“无偏振”制备，均需实际jointlikelihood/response，不能直接套表。尤其不把MI07实际single/alpha选样视为本任务独立rows已验证。更少的统计假设不替代核模型的phase/alignment/Θ；P正号或小p值不单独裁决chirality/wobbling。needs_review: true。

## Day22 checkpoint118：检验方向与区间尾部一致

[[miller-2007-sega-polarization]] MI07-D22-R118-1延续115的相同四计数条件模型。对给定margins，以alternative odds加权hypergeometric，反演包含观测x的两尾：下限满足Prω(X≥x)=.025，上限满足Prω(X≤x)=.025；边界表保留0/∞ odds极限。chosen表的central95 P区间为[−.023264,.620768]，单侧95 lower=.027894。前者含零而单侧p=.034634，不构成冲突；单侧和中央双侧的α分配不同。

这里的cross-product odds是unconditional四Poisson模型的估计，不能直接称conditional MLE；exact interval来自条件分布的尾部反演。五项尾值/极端表/小margin精确枚举检查通过，只覆盖所声明模型。真实Q、shared a、null制备、背景及事件独立性不由区间反演验证；不得把chosen控制区间作为225.8keV、SeGA或核模型的实验置信区间。needs_review: true。

## 相关研究与核验线索

- **偏振面与散射面**　按事件把反应平面、偏振平面和散射平面对应起来，才能从康普顿截面计算给定几何下的计数不对称度。 [[jones-2021-linear-polarization-planes|Reaction planes, polarization planes and scattering planes in γ-ray linear polarization events]]
- **未分辨峰的偏振响应**　²¹¹Bi 的两条近能线共用加权偏振观测。用方向关联或高分辨锗谱拆分贡献时，须匹配几何、能窗和分量效率。 [[kajfosz-1969-unresolved-cascade-polarization|J. Kajfosz（1969）]]、[[davies-hamilton-1968-bi211-polarization-mixing|K. E. Davies（1968）]]、[[turcotte-taras-1972-nai-polarimeter-analysis|A. Turcotte（1972）]]
- **由散射不对称度求线偏振**　先用无偏振参考源校正两组散射方向的相对效率，再用相应能量的偏振灵敏度将不对称度换算为线偏振度。共用标定的跃迁还会共享一部分误差。 [[hamilton-compton-polarimeter-response-contract|Hamilton 第15章：Compton 偏振仪的 P-A-Q 响应合同]]
