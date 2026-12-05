# 李智焕课程迁移练习 随机窗缩放与分层留出

复算 EURICA 保存时差谱的等宽壳层，使用真实跨子核峰盒作能区留出。用两个能类、两个探测器对类别及六个时间块的独立合成样本检验迁移、假阳性和净信号回收。证据和限制见[学习笔记](../../knowledge/research-notes/li-zhihuan-background-transfer-20261205.md)。

## 复算入口

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_background_transfer.py
```

需要 NumPy 和 SciPy。脚本复用前轮保存矩阵解码器，核对两份原始 HTML 的 SHA-256，记录真实时差、能窗和 5000 组合成重复。默认写出 `tmp/20261205-li-course-background-transfer/results.json`。同目录的 `background-transfer.png` 将两种实测对照与合成失配并列。

## 检查范围

真实峰盒未经局部能量扣底，继续保留同能污染及共享事例的边界。按时间块、路对和能量类匹配的结果来自公开方法下的合成配置。已验证群组共享缩放时的方差计算和平、三角接受度的时窗预测。

两次复算结果逐字节一致，SHA-256 为 `c52cd72826cfb6ae55401dea42cc030964bcb3a55d5c239b8b84fbef767bb821`。定向归档检查通过，发布预检核验 719 份来源页。
