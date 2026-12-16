---
type: output
graph-excluded: true
created: 2026-12-03
updated: 2026-12-03
---

# 李智焕 6.3 稀疏计数与侧窗联合似然复算

接续 [²¹⁰Ra 作业](20261203-li-course-ra210.md)。正文和证据边界见[学习笔记](../../knowledge/research-notes/li-zhihuan-sparse-count-inference-20261203.md)。

- 从仓库根目录运行 `OPENBLAS_NUM_THREADS=1 python3 tmp/20261203-li-course-sparse-inference/replay.py`。解码课件计数，复算基础课平均寿命，重做 ²¹⁰Ra 原始侧窗联合拟合，并确定性枚举双泊松覆盖率。输出 `results.json` 和 `sparse-inference-controls.png`。
- [归档清单](../../raw/papers/gpt/query/20261203-li-course-sparse-inference/manifest.json)登记两篇统计原论文的版本、时间和哈希。²¹⁰Ra 的原始运行记录与曝光仍缺。定向验证结果同复算文件保存在 `tmp/20261203-li-course-sparse-inference/`。
- 接续已读的 γ–γ 门谱，比较时间偶然、能量连续本底及多门复用在低计数时的联合传播。

课件复算、144 个真值点的枚举、定向文档渲染和原件归档均通过。既有 `report-qa-capabilities` 验收回执仍阻塞发布，本批材料留在工作区。
