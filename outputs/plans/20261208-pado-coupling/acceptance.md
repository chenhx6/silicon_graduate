# P–ADO 固定误差续研验收

## 阳性注入与精度界

原 N06 P20 的固定评分使用原误差，完整保根且严格重复达标率至少 71.6237%，保根随机规则上界 72.7724%。原点采用两轴 \(3u\) 回退的写法，确定报 \([0.000001,0.199999]\)，覆盖至少 68.2810%，重复达标至少 70.3201%。全部原注入计数为 40 项。证书、正算和代码放在原研究目录。 [本轮报告与逐例表](../../../raw/writing/pado/20261201-research/coupling/README.md)

## 全套的独立反例

零相关原误差条件下，125°/90° 的 \(-10,-5\) 两项互斥幅值窗的两态较低重复频率至多为 67.6232%、66.7151%。它只比较两条原指定注入，允许内部独立随机化。O09 在原观测中心另保留反号精确根。全套严格验收仍未通过。 [有限列表和连续窗外像证书](../../../raw/writing/pado/20261201-research/coupling/strict-bounds.json)

## 真实响应与文档交付

Se 783.5 与 419.1 keV 在原观测、原误差下的固定名义拟合态，达到至少 89.7010% 和 78.9344% 的严格重复精度，覆盖至少 68.2973%。419.1 的名义模型给出正大值，刊表负支区间在该模型的全取向域内无法重现原观测。实际掩码、配对曝光和偏振分析器权重仍缺。中文研究报告与独立成稿均附源码和逐例数据，保留作者资料与投稿声明入口。 [两条 Se 定量复算](../../../raw/writing/pado/20261201-research/coupling/measured/README.md) · [同批次复核](../../../raw/writing/pado/20261201-research/coupling/experiment/README.md) · [研究 PDF](../../../raw/writing/pado/20261201-research/coupling/report.pdf) · [稿件 PDF](../../../raw/writing/pado/20261201-research/coupling/paper.pdf)

稳定提交指针为 `main` / `research: certify randomized single-point P-ADO precision and frozen limits`。`raw/` 研究结果本地归档。
