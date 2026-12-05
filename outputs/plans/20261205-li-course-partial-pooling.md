# 进阶 6.3 稀疏运行校准与部分汇聚复算

复算课程 6.2 保存同像素矩阵的等宽时间片，接续 6.3 的稀疏计数模型。冻结基准总体及报警阈值后，用完整运行留出比较本地估计、部分汇聚和局部漂移回退。见[学习笔记](../../knowledge/research-notes/li-zhihuan-partial-pooling-20261205.md)。

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_partial_pooling.py
```

需要 NumPy、SciPy 和已归档课程 HTML。结果在 `tmp/20261205-li-course-partial-pooling/results.json`，有稳定与漂移两个独立验证组、逐像素残差和报警、预测评分及寿命与产额点估计。可用 `--output` 生成第二份结果。

两次复算逐字节一致，SHA-256 为 `1f85ac5407633f5c96b46de2f08efbf5acc44df29db54e1c3c6cd0d63bbb8bae`。课程保存谱用于复算时间和能量窗口。运行漂移、报警和条件寿命结果来自回放。
