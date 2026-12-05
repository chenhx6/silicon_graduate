# 运行变点、曝光与短块拟合复算

以 Gerst 跨 DAQ 采集记录和 Baba 联合活时间监测为真实案例，用独立稳定运行校准泊松 CUSUM，再对停采和相反率变化做整 run 留出。见[学习笔记](../../knowledge/research-notes/li-zhihuan-changepoint-20261205.md)。

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_changepoint.py
```

需要 NumPy、SciPy 和本地已归档的 Gerst 与 Baba PDF。输出到 `tmp/20261205-li-course-changepoint/results.json`，可用 `--output` 生成对账副本。含整段报警、条件延迟、独立本底验收和相同搜索谱上的寿命与产额点估计。

两次复算逐字节一致，SHA-256 为 `47e2dbf07adc021194fa44916c2d95114c10d4d728ca27fd89d4ceddebfc548f`。实测原件用于识别重置和停束机制，报警、寿命差值和启动校准效果来自已标注的模拟。
