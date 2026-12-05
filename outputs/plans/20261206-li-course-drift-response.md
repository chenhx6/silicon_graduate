# 缓漂、短脉冲与重标定周期复算

复算 EURICA `hcross` 保存矩阵的有符号计数。独立整块留出比较持续阶跃、缓漂、物理本底脉冲和监测通道毛刺。见[学习笔记](../../knowledge/research-notes/li-zhihuan-drift-response-20261206.md)。

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_drift_response.py
```

需要 NumPy、SciPy 与已归档的时差修正课程 HTML。默认输出为 `tmp/20261206-li-course-drift-response/results.json`，包含报警时序、独立验收、寿命与产额、两种采集方案的实际有效曝光。

两次复算逐字节一致，SHA-256 为 `7cc807b47e0b9ee3c691137303f29e825861b0a22357ce50977eb81018f930a2`。通过 `--output` 可生成对账副本。真实保存图只用于核验时差分箱，漂移、更新周期与物理误差来自带已知真值的模拟。
