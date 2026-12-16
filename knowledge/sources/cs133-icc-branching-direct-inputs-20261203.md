---
type: source
title: ¹³³Cs 低能内转换与光子强度的评价、实测和理论输入
aliases: [133Cs 81 keV ICC, 133Ba DDEP 核数据说明, Manohar 2014 133Cs 电子谱]
created: 2026-12-03
updated: 2026-12-03
status: ai-draft
review_status: unreviewed
source_type: evidence-collection
reading_depth: read
title_original: Comments on evaluation of Ba-133 and Gamma and conversion electron measurements in 133Cs
year: 2026
canonical_source: LNHB DDEP 评价说明、DAE 59 会议原件和 ANU BrIcc 查询
citation_key: null
raw_file: raw/papers/gpt/query/20261203-li-course-icc/manifest.json
raw_sha256: 2538445fb8e6318c3ddd4884ab5f1bf5d4a104182079e9601711361a75b98c28
raw_storage_status: archived-local
archive_required: true
nuclei: [133Ba, 133Cs]
tags: [internal-conversion, bricc, transition-probability, branching, calibration]
---

# ¹³³Cs 低能内转换与光子强度的评价、实测和理论输入

## Bibliographic Record

- V. P. Chechev 与 N. K. Kuzmenko，LNHB DDEP，¹³³Ba 评价说明，May 2015，[`lnhb-ba133-comments.pdf`](../../raw/papers/gpt/query/20261203-li-course-icc/lnhb-ba133-comments.pdf)。核数据表另见 [[li-zhihuan-experimental-data-analysis-case-followup-20261202]] 所登记原件。
- G. V. Sai Manohar 等，*Gamma and conversion electron measurements in ¹³³Cs*，*Proceedings of the DAE Symp. on Nucl. Phys.* **59** (2014) 286–287，[`manohar-2014-cs133.pdf`](../../raw/papers/gpt/query/20261203-li-course-icc/manohar-2014-cs133.pdf)。
- ANU `BrIccS v2.3 (9-Dec-2011)`，2026-12-03 查询，`Z=55`、80.9979(11) keV、纯 M1 或 E2，各取 BrIccFO 和 BrIccNH。请求与响应哈希见集合清单。模型依据见 [[kibedi-2008-evaluation-theoretical-conversion-coefficients-bricc]]。

## Scope and Reading Depth

定向阅读 DDEP §2.1、§2.2、§4、§5.2 及表 2、5。核读会议论文两页及表 1、2 的归一式。四个在线查询均核对了输入、输出版本和 Tot、K、L-tot、M-tot 行。没有得到原始电子谱、探测器响应或完整协方差。

## Summary

DDEP 的光子强度有实测输入，采用的 ICC 来自理论表与 ENSDF 混合比。其电子发射概率再由已采用的光子和 ICC 建立。会议论文的原实验用相对 γ 谱和电子谱强度得到壳层系数，采用 356 keV K 壳参考定标。它的 γ 相对强度进入 DDEP 评估，因而两者的光子强度来源存在重叠。

## Key Results

| 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| DDEP 取 80.9979 keV 态半衰期 6.283(14) ns，160.6121 keV 态取 172(4) ps。二者均为 5/2⁺ | evaluated-result | direct | `lnhb-ba133-comments.pdf` §2.1 表 2 |
| 81 keV 的总跃迁强度 90.05(6) 来自基态平衡。其他总跃迁强度由光子发射概率和理论 ICC 得出。列出的电子概率也使用已推荐的光子发射值和 ICC | evaluation-method | direct | 同原件 §2.2、§4 |
| 2014 年 HPGe 加 Mini-Orange／Si(Li) 实验用 356 keV 的 K 壳参考归一两种独立谱。81 keV 表列 K、L 壳系数为 1.32(2)、0.0623(14) | experimental-result | direct | `manohar-2014-cs133.pdf` 印刷第 286 页归一式，第 287 页表 1–2 |
| 80.9979 keV 的 FO 纯 M1／E2 端点分别为 K 壳 1.410(20)／2.27(4)、总系数 1.646(23)／3.96(6) | model-result | direct | 归档 `bricc-cs81-fo-m1.html`、`bricc-cs81-fo-e2.html` 的 K 与 Tot 行 |

## Extracted Pages

- DDEP 评价说明 §2.1 表 2、§2.2 的归一与所采理论值、§4 的电子概率、§5.2 表 5 的相对光子强度和 Manohar 脚注。
- DAE 原件印刷第 286–287 页，电子谱与 γ 谱配置、相对归一式以及两个数字表。
- BrIcc 的下拉模型标识、核素、能量、纯多极性和各壳层输出原样留档。

## Competing Interpretations and Limitations

会议论文表 1 与归一公式可回算 81 keV 的 K、L 项。M 项回算为 0.01070，表 2 却报 0.107(4)，留存原表冲突。表列 K、L 均低于本轮纯 M1 端点，单凭汇总数据无法把可能的响应、峰拟合、表格或物理模型问题分开。DDEP 说明的空穴近似写作 “frozen orbital (no hole)”，这两个模型名称在 BrIcc 查询中对应不同选项。可比较其数值，尚未取得评估当时的输入和响应记录。定量复算及移植步骤见 [[li-zhihuan-icc-branching-20261203]]。

## 后续研究笔记（暂定推理）

- [[li-zhihuan-velocity-strength-20261204|李智焕课程迁移中的薄靶测速、厚靶线形与绝对强度协方差]]
