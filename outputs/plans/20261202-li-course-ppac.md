---
type: output
graph-excluded: true
created: 2026-12-02
updated: 2026-12-02
---

# 李智焕实验课程 PPAC 定时与斜靶轨迹复算

接续[碳-14 运动学及响应](20261202-li-course-kinematics.md)。本轮复算进阶 2.1–2.2 保存结果，查对 2.3–2.5 的多入口和逐 run 验收，并用已知真值回放缺层、对齐、斜靶顶点及其质量传播。[知识页](../../knowledge/sources/li-zhihuan-ppac-tracking-and-vertex-20261202.md)保存分母、原件定位、重建口径和证据边界。

- 从仓库根目录运行 `OPENBLAS_NUM_THREADS=1 python3 tmp/20261202-li-course-ppac/replay.py`。使用已有 PyROOT、NumPy、Matplotlib 和时间课例的 JSROOT 解码器。质量传播沿用上轮生成的 `C14_CHn_He4Be10x.root`，重建该树可先运行 `python3 tmp/20261202-li-course-kinematics/run_course.py`。
- `results.json` 保存门扫描、2B 状态表、不同缺层组合及靶面传播。`saved-ppac-controls.png` 是课件直方图。`trajectory-transport.png` 是模拟控制图。两图已目视核对。课程逐事件本档和真实对齐／标定尚未获得。
- 接续进阶第 3 章时，优先沿 `source_entry` 联结 PPAC 顶点与 DSSD 多解的候选轨迹，量化联合位置误差、好坏条和跨层两粒子交换。已有课内候选计数可以先做边界对照，再挑选能保持真值的回放样本。

现有来源的哈希、路径、知识页结构和新增文档渲染检查通过。全库发布检查仍报告 `report-qa-capabilities` 回执未通过，本阶段保留在工作区。
