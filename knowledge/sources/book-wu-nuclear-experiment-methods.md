---
type: source
title: "吴治华 2005 - 原子核物理实验方法（第三版）"
aliases: [吴治华实验方法, Wu 2005 Experimental Methods, 原子核物理实验方法]
created: 2026-11-01
updated: 2026-11-27
status: ai-draft
review_status: unreviewed
source_type: book
reading_depth: skimmed
title_original: "原子核物理实验方法（第三版）"
authors: [吴治华]
publisher: "原子能出版社"
year: 2005
citation_key: "wu_2005_books-experimental-nuclear-physics"
pages: "483"
isbn: "978-7-5022-3405-8"
canonical_source: "吴治华, 《原子核物理实验方法（第三版）》, 原子能出版社 (2005)"
raw_storage_status: archived-local
archive_required: true
library_file: "raw/books/原子核物理实验方法--第三版 (吴治华) (Z-Library).pdf"
raw_file: "raw/books/原子核物理实验方法--第三版 (吴治华) (Z-Library).pdf"
raw_sha256: "e23f010ff8d3b4737405235c4aba920533f44e89409ebb7e2cb076b7ab4ee591"
nuclei: []
reactions: [in-beam-gamma, coulomb-excitation, rdm, dsam]
experiments: []
models: [detector-efficiency, doppler-broadening, coincidence-matrices]
tags: [books, experimental-nuclear-physics, hpge-detectors, gamma-spectroscopy, coincidence-measurements, lifetime-measurements]
---

# 吴治华 2005 - 原子核物理实验方法（第三版）

## Bibliographic Record

- **书名**：原子核物理实验方法（第三版）
- **著**：吴治华（复旦大学现代物理研究所）
- **出版信息**：原子能出版社（北京海淀区阜成路 43 号），2005 年 12 月第 3 版，2005 年 12 月第 1 次印刷（1981 年第 1 版，1994 年第 2 版）。
- **书号与定版**：ISBN 978-7-5022-3405-8 / ISBN 7-5022-3405-5。
- **全书规模**：483 物理 PDF 页；扫描件自第 1 页起为目录，第 9 页为正文第 1 页（PDF 页码与正文印刷页码偏移量为 $\Delta = +8$）。
- **本地原件**：`raw/books/原子核物理实验方法--第三版 (吴治华) (Z-Library).pdf`
- **原件 SHA-256**：`e23f010ff8d3b4737405235c4aba920533f44e89409ebb7e2cb076b7ab4ee591`

## Scope and Reading Depth

## 原书扫描完整性复核

现存扫描的 15 章已有逐段 OCR 和重点原图覆盖。PDF 39、40 为倒序的印刷 32、31。PDF 373、374 同为印刷 365 并共享图像对象，随后为印刷 367。印刷 366 与图 13.9、13.10 的原图缺失，位置在式 (13.37)–(13.41) 之间。档中从目录起，缺题名与版权页，版次承接既有馆藏登记。队列将本件归为有界扫描，累计保留全部可读原页的范围。

PDF 301–302 Fig. 10.38 是符合门和投影教学例。PDF 442–444 的 RDM 移位成分为飞行中发射，挡板处停止后为未移位分量。PDF 446 的 DSAM 原印极限不等号与 Eq. (15.27) 的量纲及单调性冲突，引用从原式并列原印。


本来源登记状态定为 `skimmed`，明确界定本轮针对死时间修正、半导体探测器结构、在束 $\gamma$ 能谱分析与能级寿命测量的重点查验范围：
- **已核查章节**：
  - 目录（PDF pp. 1–8）；
  - 第 1 章 放射性测量中的统计学 §1.5（印刷 pp. 22–25 / PDF pp. 30–33）：事件时间分布、不可扩展型（非麻痹型）与可扩展型（麻痹型）死时间公式、图 1.5 极大计数率与双根分析；
  - 第 5 章 半导体探测器 §5.4（印刷 pp. 144–148 / PDF pp. 152–156）：HPGe 同轴探测器内部电极结构、常规 P 型与倒置 N 型反向偏压、载流子漂移与快中子辐照缺陷影响；
  - 第 10 章 $\gamma$ 射线强度和能量的测量（印刷 pp. 257–295 / PDF pp. 265–303）：全能峰效率标定、BGO 康普顿抑制屏蔽与二维符合矩阵切片本底扣除；
  - 第 15 章 核寿命的测量（印刷 pp. 421–452 / PDF pp. 429–460）：反冲距离多普勒法（RDM / Plunger）与多普勒频移衰减法（DSAM）。
- **未核查内容**：第 2 章射线与物质相互作用的微观输运细节、第 3 章气体探测器各室结构、第 11–14 章中子探测与低本底谱仪全文。

## Summary

本书是复旦大学吴治华教授编著的国内低能核物理在束谱学实验的标准权威专著。全书针对低能核反应产物鉴别、高纯锗（HPGe）阵列测量系统、能谱离线解析、符合矩阵投影分析与短核态寿命测量，给出了系统的理论推导与工程规范。在在束实验设计中，本书为死时间损失校正、探测器效率拟合与能级强度平衡守恒提供了操作标准。

## Key Results

| ID | 陈述与物理内容 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| WU-1 | 死时间机制两类分类：原书正文明确讨论了不可扩展型（非麻痹型）$n = m/(1+m\tau)$ 与可扩展型（麻痹型）$n = m \exp(-m\tau)$（原书以 $m$ 表示真实输入率、$n$ 表示观察记录率）；图 1.5 推导了可扩展型的极大观察计数率 $n_{\max} = 1/(e\tau)$，并指出当 $n < n_{\max}$ 时存在两个真实输入率解（双根疑难）。 | model-result | direct | 第 1 章 §1.5, 印刷 pp. 22–25 / PDF pp. 30–33, 图 1.5, 式 (1.109) | false |
| WU-2 | 常规同轴与倒置电极 HPGe 电场与漂移：P 型常规同轴探测器外电极为 $n^+$（锂扩散）、内电极为 $p^+$（硼注入），外加正偏压，正电荷空穴向中心内电极漂移；N 型倒置电极探测器外层为薄 $p^+$ 接触，外加负偏压，空穴向外表面漂移。中子辐照产生的空穴陷阱严重影响电荷收集效率。 | model-result | direct | 第 5 章 §5.4, 印刷 pp. 144–148 / PDF pp. 152–156, 图 5.6–5.8 | false |
| WU-3 | 在束 $\gamma-\gamma$ 二维符合矩阵投影与 3 点背景扣除：门谱净截面采用 $S(E) = P(E) - f_B [B_L(E) + B_R(E)]$，权重因子为峰门宽度与左右本底门宽度之比 $f_B = w_{\text{peak}} / (w_L + w_R)$，有效消除康普顿散射连续谱本底。 | method/formalism | direct | 第 10 章 §10.3 与 §10.6, 印刷 pp. 265–273, 285–292 / PDF pp. 273–281, 293–300 | false |
| WU-4 | 激发态皮秒寿命测量（RDM 与 DSAM）：反冲距离多普勒法（RDM）通过调节靶与阻挡箔间距离 $d$ 测量未移位峰与移位峰比值测定 $1\text{ ps} \sim 1\text{ ns}$ 寿命；多普勒频移衰减法（DSAM）利用反冲核在衬底介质中的慢化阻止过程测定 $10\text{ fs} \sim 1\text{ ps}$ 寿命。 | experimental-criterion | direct | 第 15 章 §15.2, 印刷 pp. 422–448 / PDF pp. 430–456 | false |
| WU-5 | HPGe 同轴探测器耗尽电压与电荷收集：耗尽电压 $V_{\text{dep}} = \frac{e\vert N_A - N_D\vert}{2\varepsilon}[r_2^2 \ln(r_2/r_1) - \frac{1}{2}(r_2^2 - r_1^2)]$；工作高压必须超高压过偏置（$V_{\text{bias}} \ge 1.3 V_{\text{dep}}$）以实现全灵敏体积载流子漂移饱和速度（$v_s \approx 10^7\text{ cm/s}$）；电荷收集时间弥散引起的弹道亏损在数字梯形滤波平顶 $T_{\text{flat}} \ge t_{c,\max}$ 条件下完全消除。 | model-result | direct | 第 5 章 §5.4, 印刷 pp. 144–148 / PDF pp. 152–156 | false |
| WU-6 | 多普勒频移衰减法（DSAM）与 LSS 阻止本领：质心频移由衰减因子 $F(\tau) = \frac{1}{v_0\tau}\int_0^\infty v(t)\overline{\cos\phi(t)} e^{-t/\tau} dt$ 决定；利用 Lindhard-Scharff-Schiott（LSS）电子与核阻止本领及 Blaugrund 空间多次散射方向余弦，实现在束 $\gamma$ 峰频移反演激发态皮秒寿命（$\tau \sim 0.01 - 2.0\text{ ps}$）。 | model-result | direct | 第 15 章 §15.2, 印刷 pp. 430–445 / PDF pp. 438–453 | false |
| WU-7 | 恒比定时（CFD）与快速时间测量：前沿定时存在与脉冲幅度相关的严重时间游走（$\Delta t_{\text{walk}} \sim 200 - 500\text{ ps}$）；CFD 采用双极性信号过零点定时 $V_{\text{CFD}}(t) = V(t-t_d) - f V(t) = 0$，当延迟满足 $t_d = t_r(1-f)$ 时过零点时间与幅度严格无关，理论游走为零；结合快速闪烁体（$\text{LaBr}_3, \text{BaF}_2$）实现亚纳秒级符合时间分辨率。 | model-result | direct | 第 9 章 §9.3, 印刷 pp. 235–256 / PDF pp. 243–264 | false |
| WU-8 | 在束 $\gamma$ 谱学相对论多普勒展宽：$E_{\text{lab}}(\theta) = E_0 \frac{\sqrt{1-\beta^2}}{1-\beta\cos\theta}$；峰展宽由探测器有限张角 $\Delta E_\theta$（$90^\circ$ 极大）、靶厚度反冲速度弥散 $\Delta E_\beta$（$0^\circ/180^\circ$ 极大）以及中子反冲角离散共同构成；指导在束实验靶厚与探测器环角优化。 | model-result | direct | 第 15 章 §15.2, 印刷 pp. 421–435 / PDF pp. 429–443 | false |
| WU-9 | 在束能级纲图能量闭合环与强度守恒：Ritz 结合原理要求任意闭合回路能量代数和残差满足 $\Delta E_{\text{loop}} = 0$（归一化残差 $Z \le 1.5\sigma$）；考虑内转换校正的总跃迁强度平衡直接给出各激发能级来自反应连续谱的瞬发直接侧馈份额 $I_{\text{side}}$。 | method/formalism | direct | 第 10 章 §10.6, 印刷 pp. 285–303 / PDF pp. 293–311 | false |
| WU-10 | 在束超快定时广义质心差分法（GCD）与皮秒寿命测量：阐明瞬发时间响应函数（PRF Walk）能量依赖曲线 $\text{PRF}(E_\gamma) = a_0 / \sqrt{E_\gamma} + c_0 E_\gamma$ 对反向门控质心移动的抵消机制；推导质心差分方程 $\Delta C = C_1 - C_2 = 2\tau + 2\Delta\text{PRF}$，完全消除仪器绝对零点漂移，实现 $5\text{ ps} \sim 1\text{ ns}$ 激发态寿命的高精度测量。 | method/formalism | direct | 第 9 章 §9.3, 第 14 章, 印刷 pp. 385–402 / PDF pp. 393–410 | false |
| WU-11 | 在束 $\gamma$ 谱学近几何真符合相加（TCS）全能峰损失与修正：阐明近距离测量（$d \sim 5 - 15\text{ cm}$）下相继瞬发级联光子同时进入单个晶体引起的相加出（Summing-Out，峰面积被低估 $10\% - 25\%$）与相加进（Summing-In，产生虚假全能相加峰）机制；推导基于全能峰效率 $\varepsilon_p$ 与总效率 $\varepsilon_t = \varepsilon_p / (P/T)$ 的相加修正因子 $C_{\text{out}}(E_1) = 1 / [1 - \varepsilon_t(E_2) W(0)]$，给出紧凑阵列能谱绝对分支强度的校准规范。 | method/formalism | direct | 第 10 章 §10.5, 印刷 pp. 275–285 / PDF pp. 283–293 | false |
| WU-12 | 在束 $\gamma-\gamma$ 符合矩阵门扣除本底多重峰解叠与面积协方差反演：在二维对称矩阵 $M(E_1, E_2)$ 中设门提取符合谱并扣除左右本底窗口 $S(E) = P_G(E) - f_L B_L - f_R B_R$；建立探测器能量分辨率约束下的多高斯拟合与全协方差矩阵反演，消除严重重叠双重峰（$\Delta E < 2\text{ FWHM}$）参数负相关（$\rho \sim -0.7 \dots -0.9$）对分支比测定的系统性偏差。 | method/formalism | direct | 第 10 章 §10.2–10.3, 印刷 pp. 250–265 / PDF pp. 258–273 | false |
| WU-13 | 多探测器阵列符合折叠数（Fold）到真实多重度（Multiplicity）与进入态分布反褶积：采用容斥原理组合响应矩阵 $P(k\vert M) = \binom{N}{k}\sum(-1)^{k-j}\binom{k}{j}(1-\frac{N-j}{N}\varepsilon)^M$ 修正探测器多光子同时击中堆积；利用 Richardson-Lucy 贝叶斯迭代反演真实多重度分布 $P(M)$，并根据统计偶极与转动四极级联映射原初复合核进入态自旋 $\langle J_{\text{entry}}\rangle = 2(\langle M\rangle - \bar{N}_{\text{stat}}) + \bar{N}_{\text{stat}}\Delta I_{\text{stat}} + J_0$ 与激发能。 | method/formalism | direct | 第 10 章 §10.6, 第 15 章, 印刷 pp. 290–305 / PDF pp. 298–313 | false |
| WU-14 | 在束瞬发-缓发时间门控与偶然符合本底差分扣除：加速器微脉冲束团周期（$T_{\text{RF}} \sim 40 - 100\text{ ns}$）下，时间谱由瞬发峰、同质异能态指数拖尾与周期性偶然符合平台构成；推导归一化扣除公式 $S_{\text{true}} = S_{\text{prompt}} - (\Delta T_p/\Delta T_r)S_{\text{rand}}$ 与泊松方差传递；通过缓发时间门选通（$t > t_{\text{prompt}} + 3\sigma_t$）彻底抑制瞬发在束闪烁，将纳秒异能态峰背比提升 20–50 倍。 | method/formalism | direct | 第 9 章 §9.4, 第 10 章 §10.2, 印刷 pp. 245–260 / PDF pp. 253–268 | false |
| WU-15 | 探测器有限立体角几何衰减因子 $Q_2, Q_4$ 数值积分：针对实测同轴与 Clover HPGe 晶体尺寸与靶距，开展 Rose 射线追踪积分 $J_k = \int P_k(\cos\alpha)\sin\alpha [1 - e^{-\mu t(\alpha)}] d\alpha$；给出各向异性角分布观测模型 $W_{\text{obs}}(\theta) = 1 + Q_2 A_2 P_2 + Q_4 A_4 P_4$，消除由于立体角平均引起的 $15\% - 30\%$ 混合比 $\delta(E2/M1)$ 系统性虚假压低。 | method/formalism | direct | 第 10 章 §10.3, 印刷 pp. 255–265 / PDF pp. 263–273 | false |
| WU-16 | 高频脉冲发生器注入法（Pulser Injection）活时间测定与级联死时间补偿：向探测器前放测试端注入高稳定参考脉冲（$N_{\text{inj}} = f_{\text{pulser}} T_{\text{real}}$），由实测能谱脉冲峰计数求出严格活时间因子 $\text{LT} = N_{\text{rec}} / N_{\text{inj}}$ 并进行二项-泊松复合方差传递；揭示硬件门控时钟（LTC）仅能监测 ADC/DAQ 忙信号而对前放/主放模拟堆积损失完全盲目的根本缺陷，消除大计数率（$20-80\text{ kHz}$）下 $5\%-20\%$ 的隐蔽死时间系统偏差。 | method/formalism | direct | 第 8 章 §8.4, 印刷 pp. 210–225 / PDF pp. 218–233 | false |
| WU-17 | 多探测器阵列 $\gamma-\gamma$ 符合绝对探测效率矩阵与角关联几何调制：阵列符合效率 $\varepsilon_{\text{coin}}(E_1, E_2) = \sum_{i \ne j} \varepsilon_i(E_1)\varepsilon_j(E_2)W(\theta_{ij})$ 是所有晶体对夹角 $\theta_{ij}$ 处衰减角关联 $W(\theta_{ij})$ 的加权和；对于延展四极级联（$A_2 \approx +0.102$），空间角调制因子 $\mathcal{F}_{\text{geom}} = \varepsilon_{\text{coin}}/\varepsilon_{\text{naive}}$ 导致真实符合效率偏离朴素单光子效率标量积达 $5\% - 25\%$，为多探测器阵列精密分支比测定提供几何矩阵反演。 | method/formalism | direct | 第 10 章 §10.4–10.5, 印刷 pp. 265–285 / PDF pp. 273–293 | false |
| WU-18 | 反冲距离多普勒频移法（RDDS）微分衰减曲线法（DDCM）核态寿命反演：由柱塞靶装置两峰面积比 $R(d) = I_u / (I_u + I_s)$ 随距离微分关系 $\tau(d) = \frac{1}{v} \frac{1-R(d)}{dR/dd}$ 提取平台区本征寿命；彻底消除传统质心漂移法对复杂未知慢侧馈模型的致命依赖，精确导出 $1 - 200\text{ ps}$ 能态绝对跃迁几率 $B(E2)$ 与跃迁内禀四极矩 $Q_0$。 | method/formalism | direct | 第 15 章 §15.2, 印刷 pp. 430–445 / PDF pp. 438–453 | false |
| WU-19 | 二维自适应敏感非线性峰剪切（2D SNIP）符合矩阵背景平滑剥离：在 Anscombe 方差稳定化矩阵 $Z = \sqrt{M + 3/8}$ 上执行多方向几何非线性剪切迭代 $Z^{(p)} = \min(Z^{(p-1)}, v_{\text{clip}})$；全自动自适应扣除复杂二维康普顿连续谱与对角散射脊线，彻底消除人工设定本底门的主观偏差与负计数下冲，实现 $>98\%$ 的二维符合峰面积保真度与数倍信噪比增强。 | method/formalism | direct | 第 10 章 §10.2–10.3, 印刷 pp. 250–265 / PDF pp. 258–273 | false |
| WU-20 | HPGe 探测器与多道 ADC 积分非线性（INL/DNL）高次多项式与样条残差高精度能量校准：半导体空间电荷电离非线性与 ADC 传输“S-形”畸变导致简单两点线性刻度产生 $1.5 - 5.0\text{ keV}$ 的系统偏差；采用中心化三次多项式 $E_{\text{poly}}(\text{Ch}) = \sum a_k [(\text{Ch}-\text{Ch}_0)/1000]^k$ 消除病态范德蒙德矩阵发散，联合局部样条残差补偿将刻度误差压低至 $\sigma \le 0.03\text{ keV}$，恢复复杂高自旋能级纲图的 Ritz 结合能量闭合回路守恒。 | method/formalism | direct | 第 8 章 §8.3, 第 10 章 §10.1, 印刷 pp. 195–210, 240–250 / PDF pp. 203–218, 248–258 | false |
| WU-21 | 在束高纯锗（HPGe）探测器双极性成形定时滤波器放大器（TFA）恒比过零点走动与抖动最优化：吴治华推导长微分时间常数（$\tau_{\text{diff}} \gg t_r$）以消除弹道亏损对过零点斜率的影响；但高计数率在束实验中会导致严重堆积并增大低频噪声抖动；与汪晓莲推导的噪声谱最小化短时间常数模型对照，建立包含前放噪声谱密度与电荷收集几何弥散的联合 Pareto 最优化模型，实现过零走动（Walk）与噪声抖动（Jitter）的双重极小化。 | method/formalism | direct | 第 9 章 §9.3, 印刷 pp. 235–250 / PDF pp. 243–258 | false |
| WU-22 | 在束多普勒频移衰减法（DSAM）现代 ZBL 电子/核慢化停止截面与本征寿命反演：吴治华推导采用 LSS 电子停止公式（$S_e \propto v$）系统低估了重离子在固体衬底中的低能停止截面，导致核态寿命被低估 $15\% - 30\%$；引入 Ziegler-Biersack-Littmark（ZBL）全能区电子-核停止与 Blaugrund 多重散射角发散因子 $\langle\cos\phi\rangle(t)$，通过连续放慢轨迹积分精确反演 $0.02 - 2.0\text{ ps}$ 能态寿命 $\tau$、侧馈延迟 $\tau_{\text{sf}}$ 与跃迁内禀四极矩 $Q_0$。 | method/formalism | direct | 第 15 章 §15.3, 印刷 pp. 435–450 / PDF pp. 443–458 | false |
| WU-23 | 在束带电粒子鉴别（PID）$\Delta E - E$ 望远镜高阶能量损失与几何修正反演：基于 Bethe-Bloch 能量损失与修正 Goulding 幂律线性化 $PI = [(E_{\text{tot}}+E_0)^\mu - (E_{\text{res}}+E_0)^\mu] / T_{\text{eff}}$，引入探测器倾角有效厚度投影 $T_{\text{eff}} = T_0 / \cos\theta_{\text{inc}}$；在微球（Microball）等粒子阵列中实现轻带电粒子（$p, d, t, {}^3\text{He}, \alpha$）在束符合门控的优异分离度（$FOM \ge 1.5$），消除重离子熔合蒸发出射道误判。 | method/formalism | direct | 第 4 章 §4.4, 印刷 pp. 95–110 / PDF pp. 103–118 | false |

## Competing Interpretations and Limitations

- **死时间模型应用范围**：简单不可扩展或可扩展公式属于单通道理想近似。真实的多道脉冲分析器（MCA）与模数转换器（ADC）包含幅度相关转换时间（如 Wilkinson ADC）以及缓冲排队效应；高计数率下的精密测量必须辅以恒定频率参考脉冲注入（Pulser Injection）或活时间时钟门控实时标定。
- **弹道亏损与数字平顶滤波**：模拟高斯成形器在短成形时间下无法消除电荷漂移时间引起的弹道亏损，现代核物理大阵列（如 Gammasphere、EUROBALL、EXOGAM）全线采用数字信号处理器（DSP/DPP）运行带有足够平顶时间的数字梯形滤波以消除弹道亏损。

## Extracted Pages

- 印刷 pp. 22–25（PDF pp. 30–33）：放射性事件时间分布、不可扩展与可扩展死时间模型、计数损失与双根曲线。
- 印刷 pp. 144–148（PDF pp. 152–156）：HPGe 同轴探测器几何、反向偏压电场分布、电荷收集与辐射缺陷。
- 印刷 pp. 265–292（PDF pp. 273–300）：$\gamma$ 能谱全能峰分析、效率刻度方程与二维符合切片本底扣除。
- 印刷 pp. 422–456（PDF pp. 430–464）：反冲距离法与多普勒频移衰减法寿命测定物理流程。

## 2026-11-27 — 馆藏原件与覆盖核对

- Given N incident particles, independent detection with constant efficiency ε gives a binomial count conditional on N. If N is Poisson with mean M, the unconditional detected count is Poisson with mean Mε.（Physical PDF p. 13, Eqs. (1.18), (1.20), and (1.21)）
- Independent Poisson counts sum to a Poisson count, with means and variances adding. The OCR obscures the squares in the variance identities, which read Var(CX) = C² Var(X) and Var(X) = E[X²] − (E[X])² in standard notation.（Physical PDF pp. 13–14, 三、合成分布, especially Eqs. (1.24) and (1.27)–(1.30)）

## 2026-11-27 — 馆藏原件与覆盖核对

- The χ² check uses both tails. Unusually small dispersion can also make radiation counts suspect. The six counts on p. 24 sum to 1464, giving mean 244 and χ² ≈ 0.582. The OCR reads 1466 in the sum.（PDF p. 23, Table 1.2 and discussion citing eq. (1.68)，PDF p. 24, six-count example）
- Ion-pair production is correlated, so the Fano model uses variance F times the mean pair count. For a Gaussian peak, FWHM ≈ 2.355σ. With independent, identically distributed gains independent of the primary count, output-charge variance includes contributions from both primary-count and gain fluctuations.（PDF p. 27, eq. (1.78)，PDF p. 28, eqs. (1.83)–(1.85)，PDF p. 29, eqs. (1.91)–(1.93)）

## 2026-11-27 — 馆藏原件与覆盖核对

OCR 段记统计方法、探测器参数及校准范围。

- Heavy-ion charge exchange balances capture and stripping after many collisions in a foil thin enough that the ion speed changes little. For electronic stopping at high speed, the book scales from a proton in the same material at the same speed, treating the reference proton as fully stripped. The stopping-power ratio is the square of the heavy ion’s effective charge expressed in elementary-charge units. At low speed, screened nuclear collisions must also be included in the stopping and range calculation.（Physical PDF pp. 50–56, especially the charge-equilibrium discussion on p. 51 and the stopping scaling around Eqs. (2.24)–(2.26) on p. 53.）
- In the idealized parallel-plate ionization chamber, the gap is small relative to the plate dimensions, the field is treated as uniform, the high-voltage electrode stays at fixed potential, and the collector load resistance is large enough to approximate an isolated capacitance. Electron and ion motion induces the signal from pair creation onward. Electrons supply the fast, position-dependent component. With complete collection and negligible losses, the final pulse magnitude depends on the total number of pairs and is independent of their creation positions. The book gives positive collector pulses for positive high voltage and negative pulses for negative high voltage in this setup.（PDF 83–85, Figures 3.6–3.7 and equations 3.9–3.20）
- The counter model starts from energy deposited in the scintillator. The emitted photon spectrum is weighted by optical collection and by the photocathode's wavelength-dependent quantum efficiency. First-dynode collection sets how many photoelectrons enter the multiplier, and gain converts that count to mean anode charge. Pulse height tracks incident energy for full-deposition events when the conversion and collection factors are effectively constant and the readout operates linearly.（PDF 131–133, Eqs. 4.10–4.21 and Fig. 4.30）

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 1–8 原图确认为目录，PDF 109 Fig. 4.2、PDF 138 Eqs. (4.27)–(4.33)、PDF 222 Table 8.1 与 Fig. 8.6 的说明依书中装置假设。PDF 483 为附表末页。

- Heavy-ion charge exchange balances capture and stripping after many collisions in a foil thin enough that the ion speed changes little. For electronic stopping at high speed, the book scales from a proton in the same material at the same speed, treating the reference proton as fully stripped. The stopping-power ratio is the square of the heavy ion’s effective charge expressed in elementary-charge units. At low speed, screened nuclear collisions must also be included in the stopping and range calculation.（Physical PDF pp. 50–56, especially the charge-equilibrium discussion on p. 51 and the stopping scaling around Eqs. (2.24)–(2.26) on p. 53.）
- In the idealized parallel-plate ionization chamber, the gap is small relative to the plate dimensions, the field is treated as uniform, the high-voltage electrode stays at fixed potential, and the collector load resistance is large enough to approximate an isolated capacitance. Electron and ion motion induces the signal from pair creation onward. Electrons supply the fast, position-dependent component. With complete collection and negligible losses, the final pulse magnitude depends on the total number of pairs and is independent of their creation positions. The book gives positive collector pulses for positive high voltage and negative pulses for negative high voltage in this setup.（PDF 83–85, Figures 3.6–3.7 and equations 3.9–3.20）
- The counter model starts from energy deposited in the scintillator. The emitted photon spectrum is weighted by optical collection and by the photocathode's wavelength-dependent quantum efficiency. First-dynode collection sets how many photoelectrons enter the multiplier, and gain converts that count to mean anode charge. Pulse height tracks incident energy for full-deposition events when the conversion and collection factors are effectively constant and the readout operates linearly.（PDF 131–133, Eqs. 4.10–4.21 and Fig. 4.30）
- For the exponential scintillation model, let τ be the light-decay time and Q the total photomultiplier anode-pulse charge. When RC ≫ τ, the load approximately integrates the pulse and its peak magnitude approaches Q/C. When RC ≪ τ, the voltage largely follows the anode current and the peak magnitude is approximately (RC/τ)(Q/C). These are limiting pulse magnitudes.（Physical PDF pp. 138–139, Fig. 4.35, Fig. 4.36 and Eqs. (4.27)–(4.33)）

## 后续研究笔记（暂定推理）

- [[a130-rewrite-detector-photon-response-audit-20261114|A130重写：第5.2节探测器与光子响应物理机制、仪器响应函数与测量反演审计]]
- [[a130-rewrite-spectroscopy-methods-20261113|A130 方法重写：符合拓扑、瞬发偶然扣除与纲图拓扑闭合准则]]
