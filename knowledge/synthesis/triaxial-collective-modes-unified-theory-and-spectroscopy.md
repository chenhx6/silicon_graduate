---
type: synthesis
sources: [book-petrache-chirality-and-wobbling, book-bohr-mottelson-nuclear-structure, book-wu-nuclear-experiment-methods]
confidence: medium
scope: nuclear-structure-collective-modes
title: "三轴形变原子核集体激发模式统一动力学理论与实验谱学判决全书"
aliases: [三轴集体模式全书, 三轴形变动力学与判决, Triaxial Collective Modes Synthesis, 手征与摆动统一理论]
created: 2026-11-01
updated: 2026-12-28
status: ai-draft
review_status: unreviewed
tags: [triaxiality, nuclear-chirality, wobbling-motion, signature-splitting, magnetic-rotation, gamma-softness, a130-region]
---

# 三轴形变原子核集体激发模式统一动力学理论与实验谱学判决全书

## Question and Scope

### 导论：非轴对称核结构动力学的理论与实验统一视界

在经典原子核结构理论中，轴对称四极形变（$\gamma = 0^\circ$ 拉长或 $\gamma = 60^\circ$ 扁长）为理解转动带与单粒子能态演化（Nilsson 模型）提供了基石。然而，当核表面打破轴对称性、演化为**具有三个互不相等空间主轴的三轴非对称椭球（Triaxiality: $\beta \ne 0, \gamma \ne 0^\circ, 60^\circ$）**时，系统的自旋取向与空间角动量耦合展现出极其丰富、但也极易发生表观混淆的复杂集体模式：

1. **摆动运动（Wobbling Motion）**：非轴对称刚体绕主惯性轴转动的量子化进动；
2. **原子核手征性（Nuclear Chirality）**：旋转坐标系下手征三面体导致的自发离散对称性破缺；
3. **磁转动与剪刀机制（Magnetic Rotation / Shears Mechanism）**：各向异性核流围绕磁多极轴的阶梯式转动；
4. **常规旋称劈裂与反转（Signature Splitting and Inversion）**：Coriolis 力在单粒子轨道与转子间的退耦合干涉；
5. **$\gamma$ 振动声子耦合（$\gamma$-Vibration Phonon Coupling）**：准粒子与大振幅 $\gamma$ 软核表面的动态耦合激发。

本页基于专著《Chirality and Wobbling in Atomic Nuclei》、Frauendorf 综述、
Bohr--Mottelson《Nuclear Structure》Vol. II 以及 Greiner《Nuclear Models》，
整理这些竞争模式的模型机制、常用观测量和证据边界。这里的判据是有条件的
分析工具，不是单个能量趋势、偏振符号或模型计算即可完成的模式认证。

---

## Evidence Matrix

### 三轴惯量椭球与粒子-转子耦合（PRM）数学物理框架

### (1) 转子动力学与水动力学惯量分布
三轴核转动汉密尔顿量表达为：
$$H_{\text{rot}} = \sum_{k=1}^3 \frac{R_k^2}{2\mathcal{J}_k} = \sum_{k=1}^3 \frac{(I_k - j_k)^2}{2\mathcal{J}_k}$$
三个主惯性轴记为 $1, 2, 3$（对应短轴 $s$、中轴 $m$、长轴 $l$）。
- **水动力学惯量（Hydrodynamic Moments of Inertia）**：
  $$\mathcal{J}_k = 4 B \beta^2 \sin^2\left(\gamma - \frac{2\pi}{3} k\right)$$
  在 Lund 约定下（$0^\circ < \gamma < 60^\circ$），当 $\gamma \approx 20^\circ \sim 30^\circ$ 时：
  $$\mathcal{J}_m > \mathcal{J}_s > \mathcal{J}_l$$
  中间轴 $m$（标号为 1 轴或 2 轴）具有绝对最大的转动惯量！
- **转动稳定性定理（Poinsot 椭球与欧拉方程）**：
  在经典力学中，刚体绕中间惯量轴转动是不稳定的，微小扰动会导致大角翻转；然而在微观量子系统中，由于**价核子单粒子角动量 $\vec{j}$ 的排布和 Coriolis 相互作用**，核芯的转动被锁定在特定主轴周围，从而形成受束缚的稳定摆动进动（Wobbling Precession）。

### (2) 摆动能量公式与微观驱动分类
定义摆动能量（Wobbling Energy）为：
$$E_w(I) = E(I, n_w=1) - \frac{1}{2} [ E(I-1, n_w=0) + E(I+1, n_w=0) ]$$
在准粒子-三轴转子模型（PTR）中，谐振子小振幅近似给出摆动频率：
$$\hbar\omega_w = \sqrt{\frac{[ \mathcal{J}_m I - (\mathcal{J}_m - \mathcal{J}_1) j_1 ][ \mathcal{J}_m I - (\mathcal{J}_m - \mathcal{J}_2) j_2 ]}{\mathcal{J}_1 \mathcal{J}_2}} \cdot \frac{1}{\mathcal{J}_m}$$

由此天然导出两大本质不同的摆动范式：

#### A. 横向摆动（Transverse Wobbling, TW）
- **几何条件**：准粒子占据高 $j$ 轨道（如 $\pi h_{11/2}$ 或 $\nu i_{13/2}$），由于核形变驱动沿短轴 $s$ 强烈对齐（$j_s \approx j$），而最大惯量轴为中轴 $m$（$j_m \approx 0$）。
- **动力学行为**：准粒子角动量垂直于核芯最大转动惯量轴（$\vec{j} \perp \vec{R}_{\text{max}}$）。
- **自旋演化**：在指定的粒子--转子参数和适用自旋窗口内，总角动量可从短轴取向逐步向中轴取向演化，摆动能量可能随自旋下降：
  $$\frac{d E_w(I)}{dI} < 0$$
- **电磁跃迁特征**：跨带连接跃迁 $I, n_w=1 \to I-1, n_w=0$ 具有强烈的集体四极性质，满足 $E2$ 纯跃迁或极端大混合比（$|\delta| \gg 1.0$），且：
  $$\frac{B(E2; n_w=1, I \to n_w=0, I-1)}{B(E2; \text{in-band}, I \to I-2)} \approx \frac{1}{I} \cdot \left( \frac{\sin\gamma + \sqrt{3}\cos\gamma}{\sin\gamma - \sqrt{3}\cos\gamma} \right)^2 \approx 0.2 \sim 0.5$$

#### B. 纵向摆动（Longitudinal Wobbling, LW）
- **几何条件**：准粒子角动量平行于最大惯量轴对齐（$j_m \approx j$）。
- **动力学行为**：转子转动与粒子对齐同向同轴，进动恢复力随自旋增加而增强。
- **自旋演化**：在指定的粒子--转子参数和自旋窗口内，摆动能量可能随自旋上升：
  $$\frac{d E_w(I)}{dI} > 0$$

---

## Synthesis

### 原子核手征性（Nuclear Chirality）微观机制与判据

### (1) 手征三面体（Chiral Trihedron）几何与自发对称性破缺
在三轴变形核（$\gamma \approx 30^\circ$）的奇奇核或两准粒子态中：
- **质子粒子（Particle-like）**：费米面位于中下部壳层（如 $h_{11/2}$ 底部），轨道倾向于沿**短轴 $s$** 取向（核物质沿短轴最薄，接触势能最低）；
- **中子空穴（Hole-like）**：费米面位于中上部壳层（如 $h_{11/2}$ 顶部），空穴轨道倾向于沿**长轴 $l$** 取向；
- **集体核芯转动（Core Rotation）**：绕具有最大转动惯量的**中轴 $m$** 旋转。

三个矢量相互正交且非共面，构建了旋转坐标系下的左手或右手三面体：
$$\text{左手系标架} \quad \stackrel{\mathcal{T} \mathcal{R}_y(\pi)}{\longleftrightarrow} \quad \text{右手系标架}$$
在实验室坐标系下，左右手定态发生量子隧道杂化，形成自旋宇称相同、能量近简并的**手征双重带（Chiral Doublet Bands）**。

### (2) 手征双重带的四个候选检验维度
1. **能量简并度**：$\Delta E(I)=|E_1(I)-E_2(I)|$ 的近简并和平滑演化可以支持候选，但没有模型无关的固定能隙阈值；
2. **回弯一致性**：相近的回弯频率可以支持共同组态的解释，但也可能受到交叉、配对和参数选择影响；
3. **带间与带内电磁跃迁**：$B(M1)$、$B(E2)$、混合比和偏振的联合行为可以检验手征模型，必须保留分支、寿命、归一化和协方差条件；
4. **交错参量**：$S(I)$ 的相位和演化可用于比较模型，但不能单独区分手征、旋称伙伴和 $\gamma$-软耦合。

---

## 4. 实验谱学判决全典：“五道门”严苛筛查法则

针对国际上低自旋摆动运动与伪手征带的广泛争议，可以使用以下**五个候选检查维度**。它们是组织证据的工作流，不是固定阈值的充分条件；具体阈值必须随核素、模型、自旋窗口、响应和协方差合同声明。

```
                   【在束核谱学候选带判定流程】
                                │
                                ▼
    ┌────────────────────────────────────────────────────────┐
    │ 【Gate 1】能级间距与演化趋势门                          │
    │ - 摆动带: 检验 Ew(I) 的模型预期趋势和适用自旋窗口       │
    │ - 手征带: 检查 Delta E(I) 的连续演化，不设通用硬阈值    │
    └────────────────────────────────────────────────────────┘
                                │ (通过)
                                ▼
    ┌────────────────────────────────────────────────────────┐
    │ 【Gate 2】自旋宇称与跨带多极性门                       │
    │ - 跨带必须严格为 Delta I = 1, 且两带宇称严格相同        │
    │ - 检查 Delta I = 0 M1 跃迁与不同宇称八极交错带的替代解释 │
    └────────────────────────────────────────────────────────┘
                                │ (通过)
                                ▼
    ┌────────────────────────────────────────────────────────┐
    │ 【Gate 3】角分布与线偏振的联合约束                     │
    │ - 用相同的自旋、布居与相位约定求各支的角分布和偏振     │
    │ - 按实验几何、门条件和灵敏度预测每支的计数不对称度     │
    │ - 比较数据与各支预测及其不确定度，保留重叠的分支       │
    └────────────────────────────────────────────────────────┘
                                │ (通过)
                                ▼
    ┌────────────────────────────────────────────────────────┐
    │ 【Gate 4】绝对激发态寿命与跃迁几率门                   │
    │ - 利用 DSAM 或 RDM 活塞法提取飞秒/皮秒级寿命 tau       │
    │ - 解算带有分支/ICC/feeding合同的 B(E2)_out；不设通用增强范围│
    └────────────────────────────────────────────────────────┘
                                │ (通过)
                                ▼
    ┌────────────────────────────────────────────────────────┐
    │ 【Gate 5】自洽微观势能刚性门 (理论终审)                 │
    │ - CDFT / PRM / TPSM 计算有效势能面                     │
    │ - 比较 gamma-rigid 与 gamma-soft 计算及其不确定性，     │
    │   检查大振幅 gamma 振动声子耦合是否仍可解释数据        │
    └────────────────────────────────────────────────────────┘
                                │ (全部通过)
                                ▼
                  【条件性物理解释；仍需保留竞争模型与证据边界】
```

---

## 5. $A\approx 130$ 质量区关键核素个案对账与竞争裁决矩阵

结合本 Wiki 跟踪的实验文献与 Petrache 2024 专著，建立 $A\approx 130$ 质量区核心核素判定总账：

| 核素 | 类型 | 实验报告候选模式 | 关键跨带跃迁 | 偏振与寿命证据 | 解释及限制 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **$^{135}\mathrm{Pr}$** | 奇 $A$ (Z=59) | 横向摆动与竞争解释 | $17/2^-\to15/2^-$，约 747 keV | INGA 给出 $A=+0.047(12)$，JUROGAM II 给出 $P=+0.04^{+0.08}_{-0.13}$ | Matta 选大模解，Lv 的 $P$ 与 $R_{ac}$ 联合分析选小模解。见 [[135pr-mixing-branch-input-contract]]。 |
| **$^{136}\mathrm{Nd}$** | 偶偶 (Z=60) | 两准粒子横向摆动候选 | $17^+\to16^+$，751 keV | $P$ 与 $R_{ac}$ 联合给出 $\delta=-0.48^{+0.13}_{-0.14}$，E2 辐射份额约 19% | 作者结合两准粒子模型提出解释。可分析的连接线只有一条。见 [[lv-2022-transverse-wobbling-136nd]] 图 3。 |
| **$^{135}\text{Nd}$** | 奇 $A$ (Z=60) | 手征双重带候选 / TiP竞争解释 | 复合核 $4n$ 蒸发道 | 寿命、近简并和电磁跃迁提供条件性支持 | **作者手征解释的代表案例。** 绝对强度、模型和替代组态边界仍需保留。 |
| **$^{134}\text{Pr}$** | 奇奇 (Z=59) | 动态手征性候选 | 复杂带间 $M1+E2$ 级联 | 寿命测量与 \(B(M1)\) 交错为动态解释提供支持 | **重要争议案例。** 不能把其直接升级为静态手征或唯一机制基准。 |
| **$^{131}\text{Ce}$** | 奇 $A$ (Z=58) | 三轴集体模式 / wobbling 候选 | Bands 1–7 相互作用 | CIAE HI-13 束内数据，寿命反演 | **在研核心！** $N=73$ 费米面穿入 $\nu h_{11/2}$ 中部，处于三轴刚性与 $\gamma$ 软核交界。 |
| **$^{133}\text{Ce}$** | 奇 $A$ (Z=58) | 三轴集体激发 / 手征伙伴带 | $13/2^- \to 11/2^-$ 等跨带跃迁 | iThemba PR295 束内数据 | **在研核心！** $N=75$ 费米面移至顶端，与 $^{131}\text{Ce}$ 构成对称性与集体演化孪生镜象。 |
| **$^{187}\mathrm{Au}$** | 奇 $A$ (Z=79) | 纵向摆动与单粒子解释 | 376 和 462 keV | 角分布与另一实验的 $P$、$R_{ac}$ 联合分析偏好不同分支 | 两次测量的分支和内转换约束见 [[wobbling-dual-root-degeneracy-and-polarization-disambiguation]]。 |


## Counter-evidence

2026-12-28 依据 [[gamma-ray-linear-polarization]] 的混合项及原表，撤回以偏振正负直接选大、小根的步骤，纠正 ¹³⁵Pr、¹³⁶Nd 的跃迁标记。E2 辐射份额由给定分支的 $\delta^2/(1+\delta^2)$ 决定。绝对跃迁强度还需能量、分支和寿命。


## Model Dependence

保留竞争模型解释与现有实验精度的不确定度包络。


## Limitations and Missing Evidence

保留竞争模型解释与现有实验精度的不确定度包络。


## Sources

- [[triaxial-collective-modes-unified-theory-and-spectroscopy]]
