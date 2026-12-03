# 李智焕实验课 HPGe 效率与真符合求和复算

完成课程公开 `gamma.root:h0` 的 12 条线和 8 段 ROOT 代码复跑，并复核作业给出的采集条件。将 867、1112 keV 的实测净峰与核数据分母逐条对账。随后用三个条件折叠响应精确重建同一对峰，比较独立几何可提供的区分能力。知识与证据定位见 [效率与真符合求和](../../knowledge/research-notes/li-zhihuan-hpge-summing-20261203.md)。

## 复算入口

- 源材料复用[课程首轮](../../raw/papers/gpt/query/20261201-nuclear-experiment-courses/manifest.json)、[HPGe 完整实例](../../raw/papers/gpt/query/20261202-li-course-case-followup/manifest.json)和 [Eu 级联](../../raw/papers/gpt/query/20261203-li-course-eu152/manifest.json)三个原件集合。本轮使用公开合并谱，`eurica.root` 未取得。
- ROOT 6.40.04 在 `tmp/20261203-li-course-hpge-summing/code/` 读取链接到归档原件的 `gamma.root`，执行上一轮按课程快照提取的 `tmp/20261202-li-course-case-followup/full/code/replay-course.py`。输出为 `tmp/20261203-li-course-hpge-summing/course-replay.log`。
- 在仓库根目录运行 `python3 tmp/20261203-li-course-hpge-summing/replay.py`，结果见同目录 `sensitivity.json`。脚本用净面积和日期反算两条线的课程光子发射概率，并检查标定档回代闭合、计数归一抵消、求和增益不超过相应的峰损失以及响应概率范围。重跑后 JSON 逐字节一致。对 8 个响应组合另枚举无响应、部分沉积和全能沉积，逐项复现峰保留与加和增益。模型方程和可重建输入见知识页。
- 独立 Agent 回查 Kulp §III、表 I、表 III 及 DDEP 的两组重合路径，主会话以本地原件核对引用范围。

## 结果边界

作业给出约 22 cm 几何与簇内 addback，7,442 s 作为活时间是课程约定。公开原件不含另一档几何、逐簇总响应或可证实两门课共享同一采集的 run ID。三组计算的关联概率和簇权重用于演示不可辨识性，无实测 EURICA 校正因子。下一节可沿已知级联检查探测器对、时间门与条件符合效率。

## 交付检查

首次交付时，编辑后归档超过 30 秒，报告门同时拒绝了旧试点回执。修复后，编辑后 hook 在 11.21 秒内通过，覆盖本轮四份来源页和三个归档清单。ROOT 重跑的 12 条谱线与首次记录一致，三组条件响应的 JSON 逐字节一致。

[新版试点回执](20261201-report-qa-capabilities/pilot/qa.json)以同一组套件的 87 项通过结果重新核验，`verify` 和 `registry-check` 均通过。

完整发布预检核验了 714 份来源页和 4 个归档清单，归档错误为零，报告门通过。文档和公式渲染检查通过，面向本批发布文件的知识页检查无诊断。
