---
type: output
graph-excluded: true
created: 2026-12-03
updated: 2026-12-03
---

# 李智焕 γ–γ 门谱的两类本底与协方差复算

接续[低计数侧窗似然](20261203-li-course-sparse-inference.md)。保存矩阵、原论文及模拟结果见[学习笔记](../../knowledge/research-notes/li-zhihuan-gamma-gate-covariance-20261203.md)。

- 从仓库根目录运行 `OPENBLAS_NUM_THREADS=1 python3 tmp/20261203-li-course-gamma-gates/replay.py`。解码 5.1、5.2，验收全矩阵和 121.8 keV 投影，生成 `results.json` 与 `gamma-gate-controls.png`。
- 复用[课程归档清单](../../raw/papers/gpt/query/20261201-nuclear-experiment-courses/manifest.json)中的 Radford 原件和课节快照。实测逐事例 ROOT 文件仍缺。模拟覆盖对应已登记的生成模式和固定选择。
- 接续课末 ¹⁵²Eu 作业，核对分支门、伙伴峰的局部能量背景和 80–160 keV 的加和贡献。

原件归档、矩阵与模拟回放和定向文档检查通过。发布预检仍受既有 `report-qa-capabilities` 验收回执阻塞，本批材料留在工作区。
