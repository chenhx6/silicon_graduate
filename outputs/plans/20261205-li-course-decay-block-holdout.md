# 李智焕课程植入–衰变整块留出回执

复算进阶第 6.2 节的保存能谱与二维时差谱。读取 Kurtukian-Nieto 等的脉冲束原件，核对正反候选及束间歇选择。回放以三块完整运行检查相位冻结、独立率监测、活时间和首候选排序。证据和可迁移的处理步骤见[学习笔记](../../knowledge/research-notes/li-zhihuan-decay-block-holdout-20261205.md)。

## 复算入口

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_decay_block_holdout.py
```

需要 NumPy、SciPy 和两个已归档原件。默认结果为 `tmp/20261205-li-course-decay-block-holdout/results.json`，可用 `--output` 写第二份并逐字节比较。脚本核对两份原件的 SHA-256、普通能量分箱与侧窗积分，以及首候选包含无候选时的概率闭合。用已知本底和无涨落的注入期待值验证全候选及首候选的数值极值。

## 检查范围

真实数据复算到保存箱和条件选择。无课程原始 ROOT 树与运行掩码，独立整块结果全部来自回放。重复实验分位固定外部监测率和本块植入时序，不作为真实实验置信区间。

同一环境两次复算逐字节一致，结果 SHA-256 为 `f70c9fe2a27d318ddae4e5a0368c9ca3dadca760e7a5b02c8df7d841a5d41da9`。

两位子代理分别复核了课程保存箱的积分和独立实验的原文定位。
