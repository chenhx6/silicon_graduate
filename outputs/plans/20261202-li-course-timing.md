---
type: output
graph-excluded: true
created: 2026-12-02
updated: 2026-12-02
---

# 李智焕实验课程定时和符合窗复算

接续[硅望远镜、DSSD 多解和弱峰择窗](20261202-li-course-deep-dive.md)。本轮复算进阶 5.0–5.2 和 6.1–6.2 保存输出，并回放带已知真值的时钟。计数口径、原件位置和迁移步骤见 [Wiki 知识页](../../knowledge/sources/li-zhihuan-multistream-timing-and-coincidence-20261202.md)。

- [五件新增原件清单](../../raw/papers/gpt/query/20261202-li-course-timing/manifest.json)。既有两个课程归档提供 JSROOT 输出。课程群分发的 `eurica.root` 与衰变逐事件数据未取得。
- 在仓库根目录运行 `OPENBLAS_NUM_THREADS=1 python3 tmp/20261202-li-course-timing/replay.py`。使用 NumPy、Matplotlib 及前轮保存图解码器，生成 `results.json`、`timing-controls.png`、`dssd-mwpc-controls.png`。已目视检查两张图的坐标、选门和模拟残差。
- 出关条件是跨课节的 EURICA 直方图闭合、两条 DSSD 定时链的同样本窗复算、留出回放区分清零和回绕，以及明确真实曝光的边界。下一阶段接到进阶第 4 章的反应运动学与不变质量，优先用已归档的 $^{14}\mathrm{C}$ 保存事例分析运动学真值、探测接受度和重建分辨。

新增知识页和本回执通过文档与 MathML 检查，新增原件、两个课程清单及知识页结构也通过定向检查。索引、交接和日志的增量检查无新增诊断。全库报告发布门仍报告 `report-qa-capabilities` 和 `pado-one-sigma-report` 的既有验收问题，本阶段留在工作区。
