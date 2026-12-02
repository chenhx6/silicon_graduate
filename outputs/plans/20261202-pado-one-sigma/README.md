# P–ADO 单点一倍标准差续研

研究对象是同一条跃迁的单点 $(P,R_{\mathrm{ADO}})$。采用已有的轴对称高斯布居、对称观测误差及原有有效角组，让 $\sigma/I_i$ 在完整物理域内自由变化。目标是给出有符号的 $E2/M1$ 混合比及一维实验可读的不确定度，同时核查数据可以排除哪些分支。

研究报告和中文论文的工作源文件位于 `raw/writing/pado/20261201-research/one-sigma/`。底层辐射响应、实验登记和旧版两档投影作为冻结输入，不重写历史工件。

## 事前比较口径

| 研究卡 | 候选与预期 | 区分检验与失败条件 |
| --- | --- | --- |
| PA68-A | 一维剖面 $\Delta Q=1$。正则线性高斯模型应还原通常的误差条，非线性时保留各支。 | 对冻结几何直接计算，随机重复观测检验是否有明显欠覆盖。若欠覆盖，保留为局部似然误差。 |
| PA68-B | 对每个候选参数对，在白化观测平面沿取向响应切线放长接受椭圆，反演后投影。预设轴比 2，标称概率与一维正态的 $\pm1\sigma$ 相同。 | 解析检验概率与投影，扫描并加密区间，在相同随机观测上测覆盖和与绝对椭圆的宽度差。不预设总会更窄；模型近边界、不可识别和数值不能分支时保留限制。 |
| PA68-C | 旧版绝对残差的二维圆盘投影是有解析覆盖下界的基准。 | 按相同输入复用 68.27% 和 95% 投影。正则二维全秩线性例的一维投影可保守。PDM 的 68.27% 和 95% 是角密度的积分质量，仅做同输入方法对照。 |
| PA68-D | 在特殊角组下用线性观测对比消去取向。 | 回查旧版解析解及比值区间。限理想点角与指定跃迁，不能代替实测阵列标定。 |

冻结集合包括 125°/90° 与 26°/90°，两组各 10 个中心、两档偏振误差共 40 个注入场景。两组都检查 $\delta=\pm0.1,\pm0.5,\pm1,\pm5,\pm10$；$s_0=0.30$ 是注入输入。公开数据沿用 80Se、135Pr、187Au 的 25 条登记。14 条同时有 $P$、角比值和 $E2/M1$ 响应的混合线拟合，其余按原作用保留。重复观测共享伪随机噪声供方法配对比较，保留种子、重复数、网格和数值方向的局限。确定性真值纳入数与重复覆盖率分别报告。

可证覆盖依赖指定的响应和已知高斯协方差。真实装置的角接受度、门条件和未公布协方差影响结果外推。模拟与三个核素的已刊发表点用途不同。

## 交付与复核

- [研究报告](../../../raw/writing/pado/20261201-research/one-sigma/report.pdf)，九页；[合同](research-report/contract.json)和[核验回执](research-report/verify.local.json)。
- [中文论文](../../../raw/writing/pado/20261201-research/one-sigma/paper.pdf)，期刊双栏模板；[合同](manuscript/contract.json)和[核验回执](manuscript/verify.local.json)。
- [LaTeX 投稿包](../../../raw/writing/pado/20261201-research/one-sigma/paper-source.zip)、[独立复算附件](../../../raw/writing/pado/20261201-research/one-sigma/paper-data.zip)及[复算说明](../../../raw/writing/pado/20261201-research/one-sigma/README.md)。
- [三份盲态模拟审稿的综合与逐项处理](../../../raw/writing/pado/20261201-research/one-sigma/audits/peer-review/synthesis.md)、[修订稿复核](../../../raw/writing/pado/20261201-research/one-sigma/audits/peer-review/round2.md)及[长期知识页](../../../knowledge/projects/sigma-over-i-uncertainty-in-pado-mixing-ratio-extraction.md)。

使用了 Wiki 科研循环、生命周期 hook、原件查找与留档、原生目标、GPT‑6.2‑Sol max 独立复核、前向响应、区间证书和文档两份独立验收。实际运行范围及 Farmer 的隔离恢复演练见[能力审查](../../../raw/writing/pado/20261201-research/one-sigma/audits/workflow/review.md)。

稿件主张限定为谱学方法和有条件的已刊数据重分析。真实门谱响应、联合协方差和特殊角组的实测验证仍需额外数据；作者信息、基金和版权签字须由投稿作者确认。期刊投稿没有发起。

两份本地交付在最终检查通过后归档。注册条目保留用于追溯，Git 发布同步知识、契约及复算路线，论文工作目录和身份回执按本地规则保存。
