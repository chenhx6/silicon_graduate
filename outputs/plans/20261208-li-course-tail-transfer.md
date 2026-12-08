# HPGe 孤峰尾形与弱峰模板迁移复算

从课程 `gamma.root:h0` 重做六条分辨峰、两套供体模板和两个目标峰的留翼检验。用四块原箱回放比较条件匹配与校准统计量，详见[学习笔记](../../knowledge/research-notes/li-zhihuan-tail-transfer-20261208.md)。

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_tail_transfer.py
```

需要 PyROOT、NumPy、SciPy 和已归档课程原件。默认结果在 `tmp/20261208-li-course-tail-transfer/results.json`，也可用 `--output` 指定。两次复算逐字节一致，SHA-256 为 `1e15a2b56b14fb718443bf350dd3154b8465f4d00841a3d1aee331eafcc4fbdc`。

实测输入只有一张汇总谱。条件匹配、校准统计量和剖面上限的效应来自有真值的模拟。
