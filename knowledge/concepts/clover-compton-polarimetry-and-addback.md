---
type: concept
title: "四叶草（Clover）HPGe探测器康普顿加和（Add-Back）、自散射偏振测量与几何不对称度校正法典"
aliases: [Clover探测器, 康普顿加和, Add-Back, 康普顿偏振仪, 散射不对称度, 几何校正系数, 偏振灵敏度, 宇称判定, 电多极与磁多极区分]
created: 2026-11-02
updated: 2026-12-28
status: ai-draft
review_status: unreviewed
tags: [clover-detector, compton-addback, compton-polarimetry, linear-polarization, geometric-asymmetry, parity-assignment, in-beam-spectroscopy, gamma-detectors]
---

# 四叶草（Clover）HPGe探测器康普顿加和（Add-Back）、自散射偏振测量与几何不对称度校正法典

## Definition

### 晶间加和与偏振测量

Clover 可以将多个晶体中的能量沉积相加以恢复全能峰。保留相邻晶体的符合信息，还能根据散射方向提取计数不对称度。全能峰效率描述入射光子被记录进峰的概率，峰总比描述峰计数在总计数中所占的比例。

由欧洲核谱学合作组（EUROGAM / EUROBALL）研发的**四叶草（Clover）HPGe 探测器**，由 4 块紧密排列在同一杜瓦瓶内的独立 $n$ 型同轴高纯锗晶体（各 $50 \times 70\text{ mm}$）集成构成。
[[duchene-1999-clover-composite-ge]] 讨论加和对全能峰效率的影响。[[jones-1995-clover-compton-calibration]] 用相邻晶体间的康普顿散射测量偏振。二重符合的加和能量为 $E_{\mathrm{add}}=E_1+E_2$，散射方位则由晶体对与探头相对束轴的安装方向决定。

---

## Necessary Assumptions

### 严格物理推导与实验数据校正算法

### (1) 康普顿加和增强因子 $F_{\text{add-back}}(E_\gamma)$
定义加和增强因子为加和模式全能峰面积与单晶直接记录面积之比：
$$F_{\text{add-back}}(E_\gamma) = \frac{I_{\text{add-back}}(E_\gamma)}{I_{\text{direct}}(E_\gamma)}$$
下文演示程序采用经验加和函数 $F_{\mathrm{add}}(E)=1.05+0.48[1-\exp(-E/(650\,\mathrm{keV}))]$。实际加和增益需要用相同计数条件下的效率测量确定。

---

### (2) Klein-Nishina 极化散射与正交符合计数
根据量子电动力学，线偏振光子与自由电子发生康普顿散射的微观截面方程：
$$\frac{d\sigma}{d\Omega} = \frac{r_e^2}{2} \left( \frac{E'}{E} \right)^2 \left[ \frac{E'}{E} + \frac{E}{E'} - 2 \sin^2\theta \cos^2\phi \right]$$
其中 $\phi$ 为散射平面与入射光子线偏振电场矢量 $\vec{E}$ 之间的夹角。
**核心物理规律**：项 $- 2 \sin^2\theta \cos^2\phi$ 表明，**光子以最大几率垂直于其电场偏振方向发生康普顿侧向散射（$\phi = 90^\circ$ 极大）**！

以束轴与入射光子方向构成的平面为参考。记录散射平面垂直、平行于参考面的事件数 $N_\perp,N_\parallel$。晶体编号需按安装图换算。例如 [[jones-1995-clover-compton-calibration]] 第 557 页图 1 的上排为 1、2，下排为 4、3。竖向相邻对为 1–4、2–3，横向为 1–2、4–3。旧稿的固定编号在这张图上会把对角线当作相邻晶体。

---

### (3) 几何不对称性标定因子 $a_{\text{geom}}$
由于加工中 4 块锗晶体的体积尺寸微差、电极间隙不均匀及前放电子学阈值漂移，即便对于完全无偏振（Unpolarized）的各向同性光子源，两组晶体对记录的散射数也不严格相等。
必须使用无偏振放射源（如 $^{152}\text{Eu}, ^{60}\text{Co}$）严格标定仪器几何因子：
$$a_{\text{geom}}(E_\gamma) = \left. \frac{N_\perp^{\text{unpol}}}{N_\parallel^{\text{unpol}}} \right|_{E_\gamma}$$
上标表示无偏振源。施加与目标谱相同的阈值、能量选择及几何分组。若文献把几何因子乘在 $N_\perp$ 上，应使用这里的倒数，见 [[gamma-ray-linear-polarization]]。

---

### (4) 实验不对称度 $A_{\text{corr}}$ 与线偏振度 $P$ 提取
采用 [[miller-2007-sega-polarization]] 第 714 页的计数约定。设两组计数独立、几何因子已知且分母非零，一阶误差传播给出

$$
\begin{aligned}
A_{\mathrm{corr}}&=\frac{N_\perp-a_{\mathrm{geom}}N_\parallel}{N_\perp+a_{\mathrm{geom}}N_\parallel},\\
\sigma_A&\simeq\frac{2a_{\mathrm{geom}}\sqrt{N_\parallel^2\sigma_\perp^2+N_\perp^2\sigma_\parallel^2}}
{(N_\perp+a_{\mathrm{geom}}N_\parallel)^2},\\
P_{\mathrm{exp}}&=\frac{A_{\mathrm{corr}}}{Q(E_\gamma)} .
\end{aligned}
$$

$Q$ 为匹配标定下的非零偏振计灵敏度。若计数已经扣除本底、几何校正或 $Q$ 有误差，需传播相应方差及协方差。下文程序以 $E_\gamma$ 的 keV 数值代入 $Q=0.24\exp(-0.00040 E_\gamma)+0.02$，仅供演示。

#### 偏振符号的物理解释

$P>0$ 表示平行电场分量较强。固定自旋、布居、观测角和带号幅比，交换各阶电磁性质会使 $P$ 反号。改变布居或混合比也可使 $P$ 反号。原页仅由正负号判定电磁性质和宇称的规则已撤回，详见 [[gamma-ray-linear-polarization]]。

---

## Discriminating Observables

同一角组的两组符合峰面积、无偏振标定、偏振灵敏度及其误差决定 $P_{\mathrm{exp}}$。再与给定自旋序列、布居和多极混合比的理论预测比较。

## Supporting Evidence

### 分析工具与实战验证

Wiki 内置自动化科学计算模块：
`system/scripts/analysis/clover_compton_addback_polarization_calculator.py`
并在 `nuclear_analyzer.py` 中集成为 `clover` 命令。

### 846 keV 示范计数
```bash
python3 system/scripts/analysis/nuclear_analyzer.py clover \
  -E 846.0 --n-perp 14200.0 --n-para 10500.0 --a-geom 1.01 --json
```

给定计数和 $a_{\mathrm{geom}}=1.01$，程序返回 $F_{\mathrm{add}}=1.399$，$A_{\mathrm{corr}}=0.1449\pm0.0063$，示例 $Q=0.1911$，$P_{\mathrm{exp}}=0.7584\pm0.0330$。此处固定标定量，仅传播计数误差。程序将电性标为依赖标定与约定的候选。该示例没有输入自旋、取向或已知宇称参照。

---


## Counter-evidence and Competing Interpretations

同为纯 E2 的 $2\to0$，若正负 1 投影各半，$P(90^\circ)=+1$，若正负 2 投影各半，$P(90^\circ)=-1$。两种初态布居可以反转同一多极性的偏振符号。见 [[jones-2002-calibration-compton-polarimeters]] 的 J02-15 和 [[multipolelm-illustrated-20261227]] 的纯跃迁检验。

## Our Current Position

2026-12-28 依探头编号图、原始计数定义和纯 E2 反例修正。实验报告须注明散射方向、无偏振源比值的次序、$Q$ 的标定和所比较的跃迁候选。

## Sources

### 参考文献与交叉引用

- [[directional-angular-correlation-f-coefficients-and-dco-formalism]]
- [[hpge-digital-pulse-processing-pzc-and-ballistic-deficit]]：Clover 各叶片输出的数字化能量与定时是实施亚微秒跨晶体 Add-Back 积分的电子学基础；
- [[experimental-uncertainty-propagation-and-double-root-triage]]

## 相关研究与核验线索

- **Clover 晶间加和的效率**　实测与模拟分别给出峰总比和加和因子，校准时须按单晶直接读出或晶间加和选择对应效率。 [[duchene-1999-clover-composite-ge|G. Duchêne（1999）]]
