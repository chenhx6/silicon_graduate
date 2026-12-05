# 进阶 6.3 稀疏辅助计数与寿命联合拟合复算

复算进阶课程的低计数 ROOT 保存箱和非等宽重分箱，再比较固定辅助、联合 Poisson/Binomial、丢弃标记类别及增加辅助计数。见[学习笔记](../../knowledge/research-notes/li-zhihuan-sparse-auxiliaries-20261205.md)。

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_sparse_auxiliaries.py
```

需要 NumPy、SciPy 和已归档的 6.3 HTML。输出到 `tmp/20261205-li-course-sparse-auxiliaries/results.json`，含原始分箱、留出统计和一个零辅助样本的寿命剖面。两次复跑逐字节一致，SHA-256 为 `7d9dfab7360707907a00cb1550b83ff475d4e3b73e509cf048e11782b480b1f2`。可用 `--output` 生成第二份结果。

两位子代理分别复核保存箱及统计原件。回放检验分析梯度及真值点似然比，经验阈值范围仅限指定生成条件。
