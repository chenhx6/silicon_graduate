---
type: output
graph-excluded: true
created: 2026-12-03
updated: 2026-12-03
---

# 李智焕课程 PPAC 与 DSSD 双粒子配对复算

接续 [PPAC 定时与斜靶径迹](20261202-li-course-ppac.md)。回查进阶 2.2、3.7 的树与行号，并在同一批留出模拟上比较固定条差门、联合顶点相容性、对齐和死条对开角的影响。原件定位、分母、计算式与适用条件见[知识页](../../knowledge/sources/li-zhihuan-ppac-dssd-pairing-20261203.md)。

- 从仓库根目录运行 `OPENBLAS_NUM_THREADS=1 python3 tmp/20261203-li-course-pairing/replay.py`。脚本用现有 NumPy、Matplotlib 和归档原件。保存计数和换序例由脚本从 3.7 的 HTML 提取并核对。模拟固定种子为 20261203，训练和检验按模拟 run 分开。
- `tmp/20261203-li-course-pairing/results.json` 保存同分母分解、保留歧义、坏命中、角误差和扰动对照。`pairing-controls.png` 保存条差门状态、真候选和交换候选的相容性、按真开角的保留率及相同事例上的开角误差。
- 两节的逐事件输入树与共同采集键未获得。留出结果仅检查数据处理思想。接续进阶第 6 章植入–衰变案例，核对随机关联对照、观察结束及停束窗口的截断和寿命拟合的有效分母。

定向原件归档、文档渲染和路径检查通过。报告发布预检仍因 `report-qa-capabilities` 现有验收回执失败，本轮材料保存在工作区。
