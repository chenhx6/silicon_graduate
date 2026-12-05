# 李智焕课程双 α 链控制复算回执

复算第 6.2 节保存矩阵的双能量侧带和交换门溢出界。共享事件流回放比较反时、整段错像素、保留第一命中的错配及伴随标记。见[学习笔记](../../knowledge/research-notes/li-zhihuan-double-alpha-controls-20261205.md)。

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_double_alpha_controls.py
```

需要 NumPy、SciPy 及已归档的课件和 SHIP PDF。默认输出为 `tmp/20261205-li-course-double-alpha-controls/results.json`。结果按对照和延迟记录四类配对、标记计数、多植入复用的第二命中和成对运行残差。`--output` 可生成第二份复跑结果。

课程层只验收普通分箱及溢出范围。共享候选、污染归属和伴随标记效率来自固定种子回放。两位子代理分别核对保存矩阵边界和 SHIP 实验对偶然率的定义。

两次运行的 JSON 逐字节一致，SHA-256 为 `e13203dc56489360ece659d2ed53a3953acbea7c0af8333d35df2b8e8126129d`。
