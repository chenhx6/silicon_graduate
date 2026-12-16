---
type: output
graph-excluded: true
created: 2026-12-02
updated: 2026-12-02
---

# 李智焕实验课程案例复算回执

接续[首轮六章核读](20261202-experimental-data-analysis-course-first-pass.md)。这轮用一个公开实测输入跑通处理链，再把相同的验收思路用于位置重建、粒子对应、运动学和衰变关联。课程原件定位、数值、迁移方案与证据边界统一记录在[课程案例知识页](../../knowledge/sources/li-zhihuan-experimental-data-analysis-case-followup-20261202.md)。

| 案例 | 本轮完成 | 重用入口 |
| --- | --- | --- |
| 基础课作业 3.1 | ROOT 中重跑公开 `gamma.root:h0` 的完整八段、12 条参考线、三条刻度曲线及 867 keV 净面积。另做窗口扰动、近邻双峰和留一线检验 | [实测谱与效率](../../knowledge/sources/li-zhihuan-experimental-data-analysis-case-followup-20261202.md#hpge-实测标准源谱) |
| PPAC / DSSD | 复核 PPAC 2B 的独立分母和控制图身份。查 DSSD 换序示例、两解、失败事件和固定样本的图 | [进阶案例表](../../knowledge/sources/li-zhihuan-experimental-data-analysis-case-followup-20261202.md#进阶案例与迁移检验) |
| 不变质量 / 衰变 | 从保存谱对照四种 Q 的峰宽。用相同正时谱复算两套 Accidental 背景下的 Ac-211 半寿命 | [进阶案例表](../../knowledge/sources/li-zhihuan-experimental-data-analysis-case-followup-20261202.md#进阶案例与迁移检验) |

此次补档两件原件，即教师完整实例和 LNHB Ba-133 评价表。教师完整示例下载的 ROOT 文件与已归档谱逐字节相同。完整示例以批处理执行，仅移除 notebook 的图形设置指令，七张课程图写到本机临时目录。独立复算使用 ROOT 6.40.04、SciPy 和 NumPy。运行 `python tmp/20261202-li-course-case-followup/replay.py` 可在当前工作区重建诊断图和 JSON，其他工作区可根据知识页所列的原件、拟合范围和检验过程重做。

本轮课件归档校验、路径检查和学习文档的语法及 MathML 校验通过。`system/handoff.md` 的 MathML 报告与加入本轮段落前相同。仓库发布仍受既有 `report-qa-capabilities` 验收回执失败阻塞，本轮结果保存在本地工作树。

下一段优先回查课内 GIC 的实测波形或含保存图的液闪 PSD。验收将以同一波形样本作门前后比较，记录丢失、脉冲极性、基线和时间对齐，再追到积分门对条带分离的影响。对已有的 PPAC、DSSD、反应和衰变案例，源事件可用后执行逐 run 暴露或独立参考的检验。
