# 孤峰控制与弱峰联合剖面复算

对账 HPGe 原始控制峰箱，再将独立孤峰、尾幅辅助和弱峰搜索谱放入联合 Poisson 似然。比较共享与有界尾尺度差。见[学习笔记](../../knowledge/research-notes/li-zhihuan-joint-tail-20261208.md)。

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_joint_tail.py
```

使用 PyROOT、NumPy、SciPy 和已归档的课程谱。默认结果为 `tmp/20261208-li-course-joint-tail/results.json`，结果 SHA-256 为 `e7b0c91bd9db7bc1f87e2aab8b923ce9e75062cf6172abc4ac04d4e340df5400`。实测复算限定在合并源谱的控制峰。误报、产额、上限及覆盖来自回放。
