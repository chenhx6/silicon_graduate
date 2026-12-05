# 李智焕课程重植入候选归属复算回执

解码第 6.2 节的 `bphit` 保存谱，复算植入、非空行和候选引用的不同分母。核对 Kurtukian-Nieto 等原文中固定窗占用与全候选截尾的范围。模拟用独立训练与留出比较逐命中最近植入、截到下次植入且只取第一候选，以及允许空配对的一对一边际概率。见[学习笔记](../../knowledge/research-notes/li-zhihuan-reimplant-competition-20261205.md)。

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_reimplant_competition.py
```

需要 NumPy、SciPy 与两个已归档原件，默认写出 `tmp/20261205-li-course-reimplant-competition/results.json`。可用 `--output` 单独保存第二份结果。脚本以手算的 2×2 配对检验精确边际，用空候选组及行、列概率和检查允许空配对的条件。

两次回放逐字节一致，SHA-256 为 `286d20d07f32dd4d74b3cf360ef14f99d75b0ecd5f0b45dde32708da0f6f8c3c`。一对一模型只用于当前一级可见衰变。真实重植入竞争和跨植入引用率仍需要原始逐事件数据。
