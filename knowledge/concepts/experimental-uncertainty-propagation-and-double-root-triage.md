---
type: concept
title: "实验数据统计、协方差误差传播、泊松低计数极大似然与双根判据分选"
aliases: ["实验物理统计", "误差传播", "协方差矩阵", "泊松似然", "Baker-Cousins", "皮尔悖论", "PPP", "双根判据", "多极混合比双根误差传播", "内转换系数分选", "偏振分选"]
created: 2026-11-02
updated: 2026-12-18
status: ai-draft
review_status: unreviewed
tags: [experimental-statistics, covariance-propagation, baker-cousins-deviance, low-count-poisson, double-root-ambiguity, mixing-ratio-delta, peelles-puzzle, internal-conversion]
---

# 实验数据统计、协方差误差传播、泊松低计数极大似然与双根判据分选

## Definition

原始整数计数、校正后的估计量、由估计量反演的核结构参数各有自己的误差模型。用 [[gamma-spectroscopy-counting-and-inference]] 的峰窗与侧窗算例检查似然对象，先确定独立的物理事件，再追踪共同刻度、符合门和归一化。

## Necessary Assumptions

### 严格数学统计形式与误差矩阵算法

### (1) 多变量非线性协方差传播定理
设输入参量为 $n$ 维随机矢量 $\mathbf{x} = (x_1, \dots, x_n)^T$，其协方差误差矩阵为 $n \times n$ 阶实对称半正定矩阵 $\mathbf{V}_x$：
$$(\mathbf{V}_x)_{ij} = \text{cov}(x_i, x_j) = \langle (x_i - \bar{x}_i)(x_j - \bar{x}_j) \rangle$$
输出参量为 $m$ 维矢量 $\mathbf{y} = \mathbf{f}(\mathbf{x}) = (f_1(\mathbf{x}), \dots, f_m(\mathbf{x}))^T$。
在输出参量围绕均值的一阶泰勒线性展开下，输出协方差矩阵 $\mathbf{V}_y$ 为：
$$\mathbf{V}_y \simeq \mathbf{J} \mathbf{V}_x \mathbf{J}^T$$
其中 $\mathbf{J}$ 为 $m \times n$ 阶雅可比（Jacobian）矩阵：
$$J_{ik} = \frac{\partial f_i}{\partial x_k}$$
各输出量的方差即为对角元 $\sigma_{y_i}^2 = (\mathbf{V}_y)_{ii}$，归一化相关系数矩阵为：
$$\rho_{ij} = \frac{(\mathbf{V}_y)_{ij}}{\sigma_{y_i} \sigma_{y_j}} \in [-1, 1]$$

---

### (2) 共同标度与 Peelle's Pertinent Puzzle

给定标度 $c$ 时若 $E[y_i]=c x_i$，且标度测量和其它误差独立，标度的协方差贡献为 $x_i x_j \operatorname{Var}(c)$。把有涨落的实测 $y_i y_j$ 直接用作权重中的尺度会改变权重与残差的关系。可将 $c$ 作为共享干扰参数，用独立标定似然约束。若协方差依赖拟合参数，写高斯似然时要保留归一化项。见 [[pdg-2025-probability]] 式 (39.28)、[[pdg-2025-statistics]] 式 (40.40)。

### (3) 低计数泊松拟合：Baker-Cousins 似然比 $\chi^2_\lambda$
若可将各道视为独立泊松原始计数，单道的概率为
$$P(n_i; \mu_i) = \frac{\mu_i^{n_i} e^{-\mu_i}}{n_i!}$$
构造极大似然对数比检验统计量（Likelihood Ratio Deviance）：
$$\lambda = \prod_i \frac{P(n_i; \mu_i)}{P(n_i; n_i)}$$
与饱和模型比较得下式。其最小值的卡方近似需要另外检验大样本和正则条件。
$$\chi^2_\lambda = - 2 \ln \lambda = 2 \sum_i \left[ \mu_i - n_i + n_i \ln\left(\frac{n_i}{\mu_i}\right) \right]$$
**边界约定**：当 $n_i = 0$ 时，$\lim_{n \to 0^+} n \ln(n/\mu) = 0$，此时单道贡献严格为 $2\mu_i$。

| 统计量类型 | 数学定义 | 低计数表现（$n_i \le 5$） | 奇异性 |
| :--- | :--- | :--- | :--- |
| **Neyman $\chi^2$** | $\sum (n_i-\mu_i)^2/n_i$ | 向下涨落的道权重偏大 | 空道分母为零 |
| **Pearson $\chi^2$** | $\sum (n_i-\mu_i)^2/\mu_i$ | 小均值时需校准参考分布 | 要求分母为正 |
| **Baker–Cousins 偏差** | $2\sum[\mu_i-n_i+n_i\ln(n_i/\mu_i)]$ | 等价于泊松极大似然，有限样本可有偏 | 空道贡献 $2\mu_i$，正计数遇零期望则似然为零 |

---

## Discriminating Observables

在给定自旋序列、相位和取向后，单个角系数可能给出两个混合比解。判别式为零时两根重合，分母及降阶情形需单独检查。DCO 比值的分母还可含混合项，见 [[dco-mixing-ratio-double-root-arbitration-and-profile-likelihood]]。

## Supporting Evidence

- [[chakraborty-2022-cs129-mixing-ratio-branches]] 第 3–4 页表 I、图 4 展示了多组候选解。
- 内转换的混合系数 $\alpha_K(\delta)=[\alpha_K(M1)+\delta^2\alpha_K(E2)]/(1+\delta^2)$ 对等幅反号根相同。比较时同时传播测量、标定与响应误差。
- 偏振要用同一相位、取向与仪器灵敏度计算各支预测。寿命需要分支和总转换系数。单粒子单位的参考值及跃迁方向见 [[nndc-e2-weisskopf-direction-and-lifetime-ratio]]。

## 4. 分析工具与实战验证

Wiki 内置自动化科学计算模块：
`system/scripts/analysis/experimental_uncertainty_covariance_calculator.py`
并在 `nuclear_analyzer.py` 中集成为 `stats` 命令。

### 运行示范（以协方差合成、低计数 Baker-Cousins 检验与双根仲裁为例）：
```bash
python3 system/scripts/analysis/nuclear_analyzer.py stats \
  --demo-baker --demo-cov --solve-roots \
  --A2 -0.28 --A2-err 0.04 --alpha-exp 0.033 --alpha-M1 0.035 --alpha-E2 0.012
```

上述命令为教学输入。单凭预测值与输入内转换系数的差，缺少误差和可识别性信息时只能比较中心值距离。

## Counter-evidence and Competing Interpretations

若已知 $b=3$ 且 $s=0$，$N\sim\operatorname{Pois}(3)$，非负极大似然估计 $\hat s=\max(0,N-3)$。利用 $nP(N=n)=3P(N=n-1)$ 可得 $E[\hat s]=3P(N=3)\simeq0.672$ 个计数。这一有限样本偏倚在使用正确的泊松似然时依然存在。

## Our Current Position

2026-12-18　旧页声称泊松偏差拟合无偏、给出通用低估百分比并依据预设强度界自动排根。按上例、朱永生印刷第 238、327 页和 [[pdg-2025-statistics]] 式 (40.19) 及表 40.1，改为按测量模型检验估计偏倚、覆盖与分支分辨能力。

## Sources

- [[book-zhu-probability-statistics-in-physics]]、[[pdg-2025-probability]]、[[pdg-2025-statistics]]，具体位置见上文。
- 谱学约定可对照 [[directional-angular-correlation-f-coefficients-and-dco-formalism]]、[[internal-conversion-coefficients-and-bricc-formalism]] 与 [[ado-ratio-and-polarization-joint-multipolarity-analysis]]。

## 相关研究与核验线索

- **氢、氮俘获谱的共同能标**　氢俘获线经反冲修正给出氘结合能，再经质量差为氮谱拟合提供分离能。沿途共用的晶体衍射能标误差须一并传播。 [[kessler-et-al-1979-precise-gamma-ray-energy-standards|E. G. Kessler Jr.（1979）]]、[[greenwood-chrien-1979-h1-energy-neutron-binding|Greenwood 与 Chrien 1979：氢俘获标尺与结合能链]]、[[greenwood-chrien-1979-n14-capture-calibration|Greenwood 与 Chrien 1979：氮俘获的约束能标]]
