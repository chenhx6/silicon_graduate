---
type: output
graph-excluded: true
created: 2026-12-03
updated: 2026-12-03
---

# 李智焕课程植入–衰变活时间与半衰期复算

接续 [PPAC 与 DSSD 配对](20261203-li-course-pairing.md)及[多系统定时](20261202-li-course-timing.md)。进阶 6.1–6.2 从命中身份及候选复用读到正负时间平台和半衰期。定位、留出模拟及适用边界见[课件证据页](../../knowledge/sources/li-zhihuan-implant-decay-exposure-20261203.md)和[GSI 原论文证据页](../../knowledge/sources/kurtukian-nieto-2008-pulsed-beam-half-life.md)。

- 从仓库根目录运行 `OPENBLAS_NUM_THREADS=1 python3 tmp/20261203-li-course-decay/replay.py`。脚本复用上一轮课件直方图解码，并用 NumPy、SciPy、Matplotlib 拟合和作图。`results.json` 记录各能区和时间窗计数、拟合起点、模拟曝光及重抽样结果。
- `tmp/20261203-li-course-decay/course-decay-controls.png` 用课件原保存谱绘制。`decay-controls.png` 用独立模拟绘制。模拟重抽样保留同一 run 内候选的复用，固定库外候选模板。
- 课件逐事件 ROOT 文件及运行采集状态仍未获得。定向归档、文档、路径及复算检查见同目录验证记录。现有 `report-qa-capabilities` 回执仍阻止发布，这批学习材料保存在工作区。
- 接续 6.2 同像素的 ²¹¹Ac–²⁰⁷Fr 关联，比较前两候选和能量门内全候选，并将漏检、早期竞争和运行末端写进子代等待时间模型。
