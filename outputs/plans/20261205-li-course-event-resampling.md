# 李智焕课程迁移练习 共用事件的多门计数与重抽

复算课程 ¹⁵²Sm 三个实测两两峰盒及逐箱三重构造，同时核对在束原刊中的双门投影。用两个合成采集层比较事件联动、直方图独立重抽以及冻结本底缩放时的误差与覆盖。科学证据、假设和迁移步骤见[学习笔记](../../knowledge/research-notes/li-zhihuan-event-resampling-20261205.md)。

## 复算入口

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_event_resampling.py
```

需要 NumPy 和 SciPy。程序核对已归档课程 HTML 的 SHA-256，读取所保存的 prompt、random 矩阵。默认输出 `tmp/20261205-li-course-event-resampling/results.json`，包含三个已发表峰盒、整数三重方案、协方差及重抽覆盖。同目录 `event-resampling.png` 比较门重叠与重抽处理。

## 检查范围

逐格回代整数解与两击余量，核对求解的目标值和最优界限。模拟重复检查净产额、时间缩放和误差。课程数据缺逐事件，合成端点与模拟区间均按声明的生成条件解释。

两次复算输出逐字节一致，SHA-256 为 `2cf6892593699cef82cbff75b393711b93af35146c7e1d27546d7d808a8fd264`。五份定向证据的归档检查通过。
