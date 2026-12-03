# 单点 P–ADO 的混合比精度与全局适用域

[研究报告 PDF](../../../raw/writing/pado/20261201-research/precision/scope-revision/report.pdf) · [中文期刊稿 PDF](../../../raw/writing/pado/20261201-research/precision/scope-revision/paper.pdf) · [论文 LaTeX 源包](../../../raw/writing/pado/20261201-research/precision/scope-revision/paper-source.zip) · [唯一课题定义](../../../raw/writing/pado/20261201-research/01-research-question.md) · [知识回写](../../../knowledge/sources/pado-precision-20261203-source.md)

本轮在固定实测中心和误差下，判别精确同点、有限误差下的混合比精度及模型响应边界。常规谱线直接采用原实验角组反演，精度及多解由结果给出。已归档可复算的程序、冻结输入标识、全矩阵结果、有限角响应检查及中英文期刊摘要。评估目前为公开观测的条件复算。期刊稿的作者、单位、基金及数据公开材料随实际提交信息填写。

研究计算从仓库根目录执行。

```bash
python3 -B raw/writing/pado/20261201-research/precision/precision.py --depth 9 --trials 8192 --output raw/writing/pado/20261201-research/precision/results.json
python3 -B raw/writing/pado/20261201-research/precision/check_responses.py
python3 -B raw/writing/pado/20261201-research/precision/render_precision.py
python3 -B raw/writing/pado/20261201-research/precision/design_scan.py
python3 -B raw/writing/pado/20261201-research/precision/design_scan.py --utility
```

[修订报告契约](scope-revision/report/contract.json)和[验收回执](scope-revision/report/qa.local.json) · [修订论文契约](scope-revision/paper/contract.json)和[验收回执](scope-revision/paper/qa.local.json)。[原报告](../../../raw/writing/pado/20261201-research/precision/report.pdf)与[原论文稿](../../../raw/writing/pado/20261201-research/precision/paper.pdf)保留其初次计算和验收身份。精度界取自理论推导与固定前向见证，蒙特卡洛覆盖与实际谱线输入分别留档。尚无可复算的半整数大幅真实同门阳性对照。已发布中心、误差与响应不能从模拟移植。
