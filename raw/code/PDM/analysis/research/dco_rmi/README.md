# 上下游 E2 门的 P-DCO 与 PDCO 注入反演

目标是在相同门序、目标自旋、观测角组和注入取向下，检验改变偏振处理方式对剖面峰值和全部相对最大值区间的影响。每个门序有 160 个确定中心观测，分别按原模型、另一个模型反演，每次同时取全域和高斯加权剖面，共 1280 份评估。

## 数据与运行

在本目录使用安装有项目依赖、pandas、Matplotlib、Pillow 和 openpyxl 的 Python 3 环境。输入为 analysis/benchmarks 下 20261225_likelihood_injection 与 20261225_likelihood_injection_downstream 两组完整本地文件，包含 inputs、manifest.json 及 outputs 中的全部 NPZ。缺少这些文件时需要先恢复对应归档。输出固定到同级 20261225_dco_rmi 目录。仅在输入、代码和配置相同的中断续跑中复用 done.json。新研究另设输出目录。

```bash
python3 run.py
python3 audit.py
python3 figures.py observations geometry same cross
python3 compare.py
python3 results.py
python3 archive.py
```

run.py 用 case_id 和 response_id 连接观测与注入真值，再按物理条件配对。上游级联首态为 7 或 7.5，下游为 5 或 5.5。s 取 σ/I_ref。门跃迁为纯拉伸 E2。偏振探测角为 90°，条件偏振的门方向为 A。按两组输入中的 jobs.json 固定方位平均和 R_DCO 方向约定。

## 统计定义

令 x = arctan(δ)。响应表横轴为 −89° 至 89°，步长 0.01°，纵轴 s 步长 0.002，上限 2。两个观测的独立高斯标准差均为 0.10。同模型读取输入 gaus2d，交叉模型调用原 observation_density，将同一个观测放在另一模型的响应网上。两种模型共享 R_DCO。投影前不乘 Jacobian。

Global 在每个 x 上取似然沿 s 的最大值。G03 先乘以 exp[−(s−0.3)²/(2×0.1²)] 再取最大值。s_best 是相应的最大点。各剖面分别除以自身的全局峰值。阈值为 exp(−1/2)。每一段连续达标区域用段内最大点作代表，完全并列时取网格上第一个。端点在 x 上按相对剖面高度线性插值，再用 tan 映射到 δ。扫描端点仍达标时标记截断。全局峰点对近等高解和网格敏感。

## 读图和复核

- index.html 从本地加载 450 dpi PNG。按注入模型选择，交叉阶段自动切换反演模型。观测图按 same 和 cross 分组，用反演模型全部响应点的 R_DCO、P 作散点坐标。按两个独立标准差 0.10 计算每个响应点的高斯密度，同一显示像素保留最高值。每个子图按全域峰值归一化，逐例核对 summary.csv 的 peak_value。红点与双向误差棒为注入值。每张图的十个子图共享坐标范围。几何图采用反演模型，符号约定为 ∂(P,R_DCO)/∂(x,s) 或 ∂(P,R_DCO)/∂(δ,s)。
- geometry、same、cross 目录平铺 PNG。Up 和 Down 标明 E2 门序，交叉文件名中 to 左侧为注入模型，右侧为反演模型。C、D 案例号用于定位具体子图和原始数据。
- 似然图按 4 行、25 列网格块取最大值以便显示，剖面与统计使用全部网格。δ 图按任一剖面相对高度至少 0.05 的范围及真值选取显示范围。并列图横轴按注入顺序等距展示，散点图使用数值坐标。
- DCO_RMI.xlsx、summary.csv 与 branches.csv 给出总体、单例及分支统计。x 为弧度，height 是相对全局峰高。contains 逐段或逐例判断真值是否落在 RMI。edge 指混合角截断。single_interior_hit 同时要求单段、未截断、含真值。分支数和触边可重叠。
- paired.csv 以同一个注入观测配对，变化量为交叉结果减同模型结果。curves.npz 包含两种剖面、s_best、坐标及显示数组，cross 下的 likelihood.npz 存储完整交叉密度。density_path 相对 benchmarks。
- audit.csv 绑定曲线和交叉密度的 SHA-256，figures.csv 绑定图件，manifest.json 绑定源码、输入清单和汇总结果。审计回读交叉密度并按行分块复查剖面，核对所有分支和端点。确定中心注入的计数描述这些设计点的反演结构，不可当作重复抽样覆盖率。
