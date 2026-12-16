---
type: output
graph-excluded: true
created: 2026-12-02
updated: 2026-12-02
---

# 李智焕实验课液闪 PSD 与 GIC 波形学习回执

接续[实测标准源谱复算](20261202-li-experimental-course-case-followup.md)。本轮跑通作业 5.1 的基线修正、时间对齐、积分和 FoM，在固定事件上复算尾门敏感性，另以 GIC 教程检查同一波形怎样分别提供幅度和定时。

- 液闪公开数据 10,000 条，独立复算课程目标切片 855 条，完成课程投影、切片两峰、平均波形和 128 套尾门检查。比较使用记录后半段的 427 条固定事例。
- GIC 核对两路极性、基线、极零修正、梯形和前沿定时。保存原图两件和数据说明，跟踪实验波形逐事件复算的输入边界。
- [长期知识页](../../knowledge/sources/li-zhihuan-liquid-scintillator-psd-and-gic-20261202.md)记录全部设置、结果、来源定位与适用条件。

本地复算运行 `python tmp/20261202-li-course-psd/replay.py`，使用 ROOT 6.40.04、NumPy 2.5.4 和 Matplotlib 3.11.2。输出 `replay.json` 和 `psd-diagnostics.png`，分别含可审查的事件数、分段结果和控制图。原件在 `raw/papers/gpt/query/20261202-li-course-psd/`。

六件新增原件及引用的首轮原件清单通过归档校验。文档语法、学习文档 MathML、相关知识页 schema 和仓库路径检查通过。`report-qa-capabilities` 的既有报告回执仍未通过发布检查，结果保存在本地工作树。

接续选题为课程中三层 Si 望远镜已刻度实测谱的通过和停住边界，重点核对相同事件分母、带宽来源和穿透点的几何验证。
