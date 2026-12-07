# HPGe 近邻弱峰、尾部控制与单侧上限复算

复算合并标准源谱的 79–81 keV 区、三组窗口和不同线形。用成对模拟比较原箱联合拟合及逐事件对齐合谱，检验零注入误报、非零注入的面积和单侧上限覆盖。见[学习笔记](../../knowledge/research-notes/li-zhihuan-close-peaks-20261207.md)。

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_close_peaks.py
```

需要 PyROOT、NumPy、SciPy 与已归档的课程及评价原件。默认输出 `tmp/20261207-li-course-close-peaks/results.json`，可通过 `--output` 生成另一份。两遍逐字节一致，SHA-256 为 `640d93bf4eee6bc9847654b7407442d48acd88b1ceae8371cb638e22e420afc8`。

真实数据复算到合并原箱、窗口稳定性和线形失配。误报率、条件覆盖和点校准来自带标注的回放。
