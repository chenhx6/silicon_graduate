# ²¹⁰Ra 课例的 DSSD 邻位迁移与植入竞争复算

复算第 6.2 节已存的 ²¹¹Ac 三类空间谱以及 ²¹⁰Ra 同像素宽能区矩阵。固定种子的合成回放比较放宽空间门带来的真关联找回与邻位植入抢占。详细数据、方向漂移和有效时间的边界见[学习笔记](../../knowledge/research-notes/li-zhihuan-spatial-ownership-20261205.md)。

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_spatial_ownership.py
```

需要 NumPy、SciPy 与已归档课件。默认输出为 `tmp/20261205-li-course-spatial-ownership/results.json`，内含测得分箱、校准响应、留出点估计和真实关联对账。使用 `--output` 保存第二份结果。两次复算逐字节一致，SHA-256 为 `1f6754d3dc8061eb96de82b83177b9559e5703a74238000a9ba89b4f2d468ca2`。

课件不含 ²¹⁰Ra 邻位保存谱，空间响应和事件归属的数值验证来自标明真值的模拟。
