---
type: research-note
title: "GOSIA产额、误差与相关路径的可复用审计合同"
aliases: [GOSIA yield covariance error contract]
created: 2026-12-20
updated: 2026-12-20
status: ai-draft
reasoning_status: provisional
created_from: "自主续研：补读 GOSIA 2012 手册 OP,YIEL、OP,INTI、OP,CORR 和误差估计章节"
evidence_sources: [gosia-2012-manual-sigma-invariants, ayangeakaa-2023-ge76-coulomb-excitation-full, brussermann-1985-82kr-coulomb]
promotion_target: coulomb-excitation
nuclei: [76Ge, 82Kr]
tags: [GOSIA, Coulomb-excitation, covariance, yield-integration, matrix-elements, error-contract]
---

# GOSIA产额、误差与相关路径的可复用审计合同

## Research Trigger

当前 ⁸²Kr 线形、76Ge Coulomb-excitation 和其它 E2 矩阵元研究都缺少完整 producer、joint covariance 或逐门净峰输入。需要从 GOSIA 原始手册确认，哪些误差和相关性本来就由程序合同处理，哪些仍必须由具体实验提供。

## Grounded Evidence

GOSIA 手册 2012 的相关章节给出以下直接方法边界。

- `OP,YIEL` 以观测 γ 产额拟合矩阵元，实验产额文件包含跃迁身份、归一化和上限等信息。
- `OP,INTI` 对有限粒子散射角和靶内能损进行积分。点产额、角度/能量积分产额和 `OP,CORR` 校正后的实验产额属于不同对象。
- GOSIA 处理探测器固体角、角分布衰减系数、相对论速度修正和长寿命位移修正。对有限寿命，手册给出一阶位移修正，并要求用户确认适用性。
- 拟合误差先计算单参数 diagonal errors，再沿最大相关路径进行 full error。最大相关路径是对多维相关曲线的近似直线，手册明确指出该方法可能高估误差。
- `OP,SELE` 根据产额灵敏度矩阵识别共同影响同一产额点的矩阵元。相关性指标使用灵敏度乘积的绝对值求和，避免相反符号的偶然抵消掩盖共享信息。
- GOSIA 的 troubleshooting 会检查各数据点对某矩阵元的梯度贡献是否方向一致。相反符号的梯度项可能导致局部极小值、错误归一或错误门/响应输入。
- SIGMA 的不变量统计依赖有限 E2 网络和手册定义的高阶近似。它不自动等价于原实验的完整 joint covariance。

## Provisional Reasoning

GOSIA 误差合同支持一个可复用的审计顺序。实验论文报告一个矩阵元误差时，必须先确认它来自 diagonal error、full correlated error、外部输入传播还是作者自定义的简化区间。程序本身的 full error 也不是完整多维后验，因为它沿最大相关路径近似积分。

因此，Ayangeakaa 2023 说明逐元素误差包含统计、系统和 cross-correlation，并不等于本库已经拥有完整的 joint covariance。Brüssermann 1985 的角组产额和矩阵元拟合同样需要保留相位、去取向、效率和外部支路输入。Rajbanshi 2021/2025 的 GTB/DSAM 线形则需要额外保留峰形、sidefeeding 和污染模板。

## Assumptions

- GOSIA 手册描述的是通用程序合同，不能证明某一论文确实执行了所有推荐步骤。
- 具体实验的 detector geometry、energy loss、stopping、target thickness、gate definition 和 normalization 仍需回到原文或 producer 输入。
- GOSIA 的 maximum-correlation path 误差不能被重述为完整参数空间置信椭球。
- 同一采集的多个论文或表格不能按论文数量增加独立证据。

## Competing Explanations

1. 矩阵元误差较宽可能来自真实参数相关，也可能来自未识别错误数据点、错误相对归一或门身份错误。
2. 小 (chi^2) 不保证数据点身份、峰面积、响应或共同 covariance 正确。
3. 有限网络的形状不变量变化可能来自真实组态混合，也可能来自未列矩阵元和高阶路径缺失。
4. Coulomb-excitation 的 integrated yield 与 point yield 不一致时，未做 `OP,CORR` 可能把几何/能损效应映射成矩阵元差异。

## Transfer Conditions

对 ⁸²Kr、76Ge、104Pd 或其它 Coulomb-excitation 资料，应统一记录以下字段。point/integrated/corrected yield 的身份，归一化常数，detector solid angle，energy-loss integration，stopping/target，sidefeeding，矩阵元符号，diagonal/full error 类型，最大相关路径和 joint covariance 可得性。

只有在这些字段一致或差异已建模时，才可跨实验比较矩阵元、B(E2)、shape invariant 或分支比。

## Failure Conditions

若把论文表列的非对称误差直接当作独立 Gaussian，或者将 GOSIA full error 写成完整 joint likelihood，结论会超过方法原文支持范围。若用未公开的 GOSIA/GTB/ANGCOR 输入重建数值并称为原实验复现，也属于越界。

## Falsification or Reverse Tests

1. 对同一实验重新构造 yield sensitivity map，检查目标矩阵元与污染/归一参数的共享数据点。
2. 比较 point yield、integrated yield 和 `OP,CORR` 后 yield，量化未校正几何/能损对矩阵元的影响。
3. 沿最大相关路径与二维/多维局部扫描比较误差范围，检查一维近似是否改变形状结论。
4. 删除可疑门、峰或归一数据点，检查最小 (chi^2)、梯度方向和矩阵元是否发生结构性变化。
5. 将 SIGMA 高阶不变量的输入矩阵元集合与 GOSIA 的实际拟合网络逐项对齐，禁止把未列矩阵元填零。

## Open Questions

- Ayangeakaa 2023 的完整 GOSIA producer、joint covariance 和 OP,SELE 输出能否取得？
- ⁸²Kr Brüssermann/Rajbanshi 的实际峰形或线形输入能否与该合同逐字段对账？
- 公开误差表中的非对称区间来自哪一种 GOSIA error mode？

## Research Decision

GOSIA 手册提供了当前实验矩阵元审计所需的通用方法合同。它没有补齐 ⁸²Kr 或76Ge 的缺失 producer 和 covariance，但明确规定了后续应检查的输入身份、相关性和误差类型。该方法边界进入长期知识层，作为未来原始数据取得后的最小复核清单。

## Promotion or Rejection History

2026-12-20：接受 GOSIA 关于产额积分、最大相关路径、灵敏度矩阵和 full-error 近似的原始方法描述。拒绝将程序默认输出重述为完整联合后验，也拒绝由手册替代具体实验 producer 或事件级数据。
