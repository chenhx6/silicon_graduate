# HPGe 留出峰、增益漂移与合谱复算

直接读取 `gamma.root:h0`。重做七条源峰局部拟合及两个固定留出峰。逐块漂移回放比较冻结轴、逐事件对齐及原整数箱联合拟合，并传播共享刻度误差。见[学习笔记](../../knowledge/research-notes/li-zhihuan-gain-alignment-20261206.md)。

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_gain_alignment.py
```

需要 PyROOT、NumPy、SciPy 和已归档课程原件。默认输出到 `tmp/20261206-li-course-gain-alignment/results.json`。`--output` 可写第二份，两次结果逐字节一致，SHA-256 为 `d16ad282510796c649cef3491624dafb82ed7a233d2d53ed90aeacdf46a07d26`。

原件有合并谱。实际时间块、单个探测器谱和事件身份缺失，漂移、窄门面积比及区间覆盖来自回放。
