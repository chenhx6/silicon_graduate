# 李智焕课程迁移练习 薄靶测速、厚靶线形与双支强度

完成 Singh 等 ¹³¹Ce 图 2、图 4 的矢量谱复算，补查 ¹³³Pr 的馈入约束和 Joss 等 ¹³³Ce 的薄靶强度交叉核对。用 ¹³³Cs 160.6121 keV 同一初态的两支完成寿命、转换及混合比传播。证据和实际数据处理条件见[课程学习笔记](../../knowledge/research-notes/li-zhihuan-velocity-strength-20261204.md)。

## 复算入口

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_velocity_strength.py
```

需要本地已归档的 Singh 原件、NumPy 和 PyMuPDF。程序核对 PDF 指纹，从物理页 3、4 的轴刻线、阶梯和背景线恢复图示观测量。默认在 `tmp/20261204-li-course-velocity-strength/results.json` 保存图面箱值、质心窗口、合成停止模型和两支强度协方差。DDEP 的光子强度、ICC、半衰期与 ENSDF 第 4 页混合比的数值输入见知识笔记及该程序。

## 检查口径

复算校验了相对论 Doppler 回代、合成时间共尺度、分支闭合、混合光子率闭合，以及寿命协方差和比值抵消。图 4 局部质心使用连续本底线，角谱残留污染随窗口变化单独保留。公开原始事件、厚靶反冲轨迹和评价联合协方差缺失，分别限制逐门核验、寿命重拟合和最终误差解释。

同一环境运行两次的结果逐字节一致，SHA-256 为 `6cd69c46bafa0ac203dc34f9f28b51c4ce043796cf5ac207bf350145597394cd`。本轮定向归档检查通过五个来源页及 DDEP 核数据表所在清单。图面核查图保存在同一临时目录的 `ce131-plunger-dsam.png`。
