---
type: method
method_type: experimental-analysis-contract
title: "现代实验物理高级统计推断：Profile Likelihood、Feldman-Cousins 与 Bootstrap 实战"
aliases: [高级实验统计推断, Profile Likelihood实战, Feldman-Cousins方法, Bootstrap误差反演]
created: 2026-11-01
updated: 2026-12-18
status: ai-draft
review_status: unreviewed
tags: [profile-likelihood, feldman-cousins, bootstrap-resampling, mcmc, experimental-statistics]
---

# 现代实验物理高级统计推断：Profile Likelihood、Feldman-Cousins 与 Bootstrap 实战

## Purpose

小计数、物理边界、近零分母与竞争极值都会使对称标准差难以概括数据。峰窗和侧窗原始计数可各自服从泊松分布，相减后的净面积可以为负。示例见 [[gamma-spectroscopy-counting-and-inference]]。

## Inputs and Assumptions

### 剖面似然

对目标参数 $\mu$ 和干扰参数 $\nu$，令

$$
q(\mu)=-2\ln\frac{\max_\nu L(\mu,\nu)}{\max_{\mu',\nu}L(\mu',\nu)}.
$$

单个可识别目标参数在正则内点、大样本条件下，$q\le1$ 和 $q\le9$ 分别近似给出 68.27% 和 99.73% 置信集。小样本、边界和多个解要检验抽样分布。剖面取条件极大值，贝叶斯边缘化则积分联合后验。见 [[pdg-2025-statistics]] 式 (40.40)–(40.43)、(40.51) 及表 40.1。

### 统一置信带

在每个假设参数下对可能的数据按似然比排序，累积概率达到预设覆盖后反演。离散接受域可能过覆盖，干扰参数仍需处理。见 [[feldman-cousins-unified-confidence-intervals-with-physical-boundaries]]。

### 重采样与误差传播

非参数 bootstrap 对独立样本单位有放回重抽。若同一事件贡献多个计数，应保留整个事件。参数模拟从拟合的联合测量模型生成数据，例如按原始计数与标定似然重复拟合。从已知均值与协方差生成高斯向量是带分布假设的模拟。同样的协方差可以对应不同的尾部。模拟分位数描述所选生成模型下的变化，要验证覆盖需固定真值重复构造区间。

2026-12-18　旧页将剖面称为边缘化、将高斯抽样称作非参数 bootstrap，并赋予分位数无条件覆盖。依据 [[pdg-2025-probability]] 式 (39.16)–(39.19)、[[pdg-2025-statistics]] 第 12–13、27–30 页及低计数反例，现分别声明抽样模型和覆盖对象。

## What It Can Establish

提供能级寿命、多极混合比及跃迁几率的定量反演依据。


## What It Cannot Establish Alone

若全部候选给出相同的联合观测分布，统计量增加也无法区分。偏振、额外角组或内转换是否有效，取决于各支预测差和误差。


## Sources

- [[triaxial-collective-modes-unified-theory-and-spectroscopy]]
- [[nuclear-spectroscopy-and-structure-master-field-manual]]

## 相关研究与核验线索

- **非负信号的渐近似然比**　Cowan 等的零信号渐近分布含零点概率质量，应用时须核对参数边界。两份同题记录对应同一篇论文的 v3 预印本。 [[cowan-2011-asymptotic-likelihood-formulae|Glen Cowan（2011）]]
- **弱峰净计数的物理边界**　当信号均值限于非负时，观察计数后再决定报告上限或双侧区间，会改变覆盖率。Feldman–Cousins 构造用同一似然比排序规则处理这两种情形。 [[feldman-cousins-unified-confidence-intervals-with-physical-boundaries|Feldman-Cousins unified confidence intervals with physical boundaries]]
- **低计数谱峰的参数不确定度**　拟合稀疏能谱时，可用泊松似然同时描述峰和本底。对有相关性的峰面积与本底参数，可比较剖面似然区间和给定先验下的后验分布，并注明各自的统计含义。 [[bonamente-scientific-statistics-and-mcmc-contract|Massimiliano Bonamente 科学实验数据统计、Cash 泊松似然与 MCMC 方法合同]]
