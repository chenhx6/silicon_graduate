# 李智焕课程迁移练习 实测快定时谱与能级寿命

从 Régis 2013 原件第 11 页的两组 ¹³³Cs 矢量计时谱回读可见的计数，比较校准质心、卷积拟合、指数尾和截断时间窗。另用 Régis 2015 的 ¹⁰⁰Zr 实测例复算康普顿本底影响。[知识笔记](../../knowledge/research-notes/li-zhihuan-fast-timing-20261203.md)

## 复算入口

- 在仓库根目录运行 `OPENBLAS_NUM_THREADS=1 python3 tmp/20261203-li-course-fast-timing/replay.py`。同目录 `results.json` 保存两个时间方向的可见箱及诊断结果，`digitized-cs-timing.png` 是派生图。
- 图 19 stop 方向剔除六个同色重绘冲突箱。未画出的低计数箱入删失似然，另作按零计的控制。复算值只用于检查给定窗口与校准条件下的行为。
- 实测出版值、图谱数字化复算与未识别侧馈的名义注入分开记录。未取得课程的 `eurica.root` 或 FATIMA 原计时事件。

## 检查

重跑得到逐字节一致的 JSON。三份课程知识页定向 Wiki 结构、证据链接和来源哈希通过，文档与公式渲染通过。全库基线发布预检通过；新收集的 ENSDF 和 NNDC 书目快照由定向增量归档及显式编辑 hook 核验。
