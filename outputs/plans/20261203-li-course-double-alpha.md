---
type: output
graph-excluded: true
created: 2026-12-03
updated: 2026-12-03
---

# 李智焕课程双 α 关联与子代等待时间复算

[学习笔记](../../knowledge/research-notes/li-zhihuan-double-alpha-chain-20261203.md)和[上一轮植入曝光复算](20261203-li-course-decay-exposure.md)。学习范围覆盖第 6.2 节的双 α 保存谱、关联门边界、逃逸参考、候选竞争及运行末端。

- 在仓库根目录运行 `OPENBLAS_NUM_THREADS=1 python3 tmp/20261203-li-course-double-alpha/replay.py`。自动读取课件嵌入谱、执行独立拟合模板及留出回放，输出 `results.json` 和 `double-alpha-controls.png`。
- 本轮新原件及哈希已登记到[归档清单](../../raw/papers/gpt/query/20261203-li-course-double-alpha/manifest.json)。模拟用独立植入记录和固定模板，实际逐事件 ROOT 数据与 run 活时间仍缺。
- 续接第 6.2 节末尾的 ²¹⁰Ra 作业，按同像素、共边或对角邻位隔离空间接受度，匹配正负侧窗，并检查寿命在位置门、能区及拟合下限变动时是否稳定。

课件计数、固定种子回放、文档渲染和定向归档已通过。发布预检仍受 `report-qa-capabilities` 验收回执阻塞，本轮材料留在工作区。
