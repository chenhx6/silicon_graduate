---
type: output
graph-excluded: true
created: 2026-12-02
updated: 2026-12-02
---

# 李智焕实验课程碳-14 运动学复算

接续[多设备定时与符合窗](20261202-li-course-timing.md)。本轮精读进阶 4.4–4.7，原课重跑、独立数据处理、质量壳对照、简化几何和留出响应核验见[知识页](../../knowledge/sources/li-zhihuan-carbon14-kinematics-and-response-20261202.md)。[新归档](../../raw/papers/gpt/query/20261202-li-course-kinematics/manifest.json)保存 Han 等的实测研究刊版，课程和 Kondo 刊版沿用[既有归档](../../raw/papers/gpt/query/20261202-experimental-data-analysis-course/manifest.json)。

- 从仓库根目录运行 `python3 tmp/20261202-li-course-kinematics/run_course.py`。脚本从已归档 HTML 提取原始 ROOT 单元，使用 ROOT 6.40.04 和课程种子生成研究用模拟树并复现原门结果。
- 再运行 `OPENBLAS_NUM_THREADS=1 python3 tmp/20261202-li-course-kinematics/audit.py`。使用 PyROOT、NumPy、Matplotlib 以及上一阶段的 JSROOT 解码器。输出 `results.json`、`response-holdout.npz`、`kinematics-controls.png`，包括十张谱逐分箱验收、标准化前的真值响应行、留出结果及两张控制图。
- 本阶段停在简化几何和公开论文。完整的 Geant4 工程和实验原始输入仍缺。下一阶段接进阶第 2 章的 PPAC 三平面跟踪，从逐平面残差、接收效率和失效平面的补偿做同样本复核，再传播到顶点与反应运动学。

本阶段的归档、文档渲染和路径检查通过。复核全库报告发布门时，`report-qa-capabilities` 回执仍未通过，两个 P–ADO 注册项目另有工件对应问题。本阶段保留在工作区。
