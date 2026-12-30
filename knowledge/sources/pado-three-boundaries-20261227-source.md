---
type: source
title: "三种偏振角比响应的角度与自旋分界"
title_original: "First-fold heights and spin boundaries for P-ADO, P-DCO and PDCO"
aliases: [PADO 三维分界, PDCO first fold]
created: 2026-12-27
updated: 2026-12-30
source_type: reproducible-local-research
canonical_source: "PADO spin boundary supplement 20261227"
status: active
reading_depth: read
year: 2026
citation_key: PADOThreeBoundaries20261227
raw_file: "raw/writing/pado/20261224_submitted_v2/material/multipara/boundary-study/manifest.json"
raw_sha256: "66e03e07dca508817627c6d9d20214cef68b2f369f27ca3c9d78c5ca20860a44"
contours_file: "raw/writing/pado/20261224_submitted_v2/material/multipara/contour-study/manifest.json"
contours_sha256: "c364e34b9b4aaaffdfdadfc7273fde65685183004b0612c69950f93c6cd19db8"
inside_outside_file: "raw/writing/pado/20261029_review_v1/revise_slide_figure/insideOutside/manifest.json"
inside_outside_sha256: "b2b2029425209655bae80baf61ef7e4dc8ac120404ec14b1d4a2e8500eede479"
archive_required: true
raw_storage_status: archived-local
evidence_sources: [pado-multipara-20261227-source, multipolelm-physical-response-20261227, dco-rmi-injection-20261225-source, droste-1996-pdco-formalism]
tags: [polarization, pdco, dco, ado, mixing-ratio]
---

# 角度与自旋分界的三维表示

## Bibliographic Record

[交互图](../../raw/writing/pado/20261224_submitted_v2/material/multipara/boundary_explorer.html)和[图件索引](../../raw/writing/pado/20261224_submitted_v2/material/multipara/boundary_guide.md)给出三模型的上限切片及分门序的高度图。[复算包](../../raw/writing/pado/20261224_submitted_v2/material/multipara/boundary_reproduce.zip)含 PDM 核心快照和原 1344 组对照所用表。

## Scope and Reading Depth

按 20260929_submitted_v1/nst_sample.tex 第 319–320 行及 parameter_pdf.pdf 核对旧图的 0.01 截面。复用 [[pado-multipara-20261227-source]] 的首次折叠定义、[[multipolelm-physical-response-20261227]] 的辐射通道与 [[dco-rmi-injection-20261225-source]] 的方位平均。PDCO 取偏振角 90°，门在短臂，P–DCO 取单线偏振，均使用交换方向角比。两种自旋差各取允许下游纯拉伸 E2 的自旋，降一从 3 起，同自旋从 2 起，至 31 止，每半整数一级。上游门的归一自旋是目标初态加 2。

## Summary

[取向上限等高线图集](../../raw/writing/pado/20261224_submitted_v2/material/multipara/contours.pdf)第 1 页放大降一跃迁的 DCO 小角区，第 2 页为 P–ADO 的 10° 至 70° 投影，第 3 页为同自旋跃迁与低自旋细节。旧 height_d 系列黑虚线是上限 0.30 的格点分类边，boundary_d 系列黑虚线表示该截面上的 P–ADO。只有 height_legacy 的虚线按各向同性中心在强取向轮廓内外划分。

新图蓝线标出 0.30。等高线只在四角均为正有限上限的网格内对数值括区中点作显示插值。零下确界及右删失区域按格边描出，孤立值直接读数。自旋是离散变量，穿过相邻行的线段只作读图辅助。以 20→19 的 P–ADO 为例，32° 与 33° 的数值上限约为 0.3095 和 0.2942，故 0.30 线在两角之间。数据定位见 boundary_heights.csv 的 A、dI=1、Ii=20。用同目录 python3 -B contours.py 重绘。

高度是从零起仍可唯一反演的数值临界上限。红色地面表示强取向端已有普通折叠。检查至 2 未见折叠时高度为右删失。固定上限的切片可以出现互相重合、断开或一整行没有分界的情形。三种颜色线在相邻异类格边显示，曲线间距和格数不代表实验概率。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| B1 | 短臂 1° 至 70° 的 40600 个模式与点角组合中，34067 个零下确界、5284 个正有限界、1249 个检查至 2 未见折叠。图示从 10° 起。 | model-result | numerical | boundary_heights.csv，status，lower，upper |
| B2 | 下游门 20→19，取向上限 0.30，图示范围内 P–ADO、P–DCO、PDCO 通过的最大采样角分别为 32°、13°、18°。 | model-result | numerical | boundary_d1_D.pdf 及表中 Ii=20、dI=1 的 A、D、d |
| B3 | 原图判据 Outside 与零下确界不等价。15/2→13/2、38°/90° 在旧图判据为 Outside，数值首次折叠在 0.38823 附近。 | model-result | numerical | height_legacy.pdf，boundary_legacy.csv 第 7.5 自旋、38° 行 |

### 2026-12-30 复现固定取向的 Inside / Outside 分界

[复现图](../../raw/writing/pado/20261029_review_v1/revise_slide_figure/insideOutside/parameter_pdf.pdf)按原图注在纯 E2 极限闭合。固定 $s=\sigma/I_i=0.01$，$I_i=2,2.5,\ldots,30$，短臂 10° 至 70°，步长 0.1°。用 $q=\cot\xi$ 解偏振分子的二次方程，两个 $P=0$ 截点满足 $R_-<1<R_+$ 时记 Inside。用原单弧程序的公式按混合角 −89° 至 89°、步长 0.01° 扫描并在纯 E2 处闭合，34,257 个格点的分类全部相符。与旧表共同的 3,355 个格点均一致。其中 482 个 Outside 在 $0<s<0.10$ 内仍可唯一反演，62 个 Inside 在此范围内已有折叠。[分类表](../../raw/writing/pado/20261029_review_v1/revise_slide_figure/insideOutside/inside_outside.csv)

[判据对照图](../../raw/writing/pado/20261029_review_v1/revise_slide_figure/insideOutside/comparison.pdf)中，$I_i=10,20,30$ 时固定 $s=0.01$ 的临界角依次为 33.80°、24.74°、20.43°。固定 $s=0.10$ 得 33.00°、22.78°、17.61°。对整个 $0<s<0.10$ 检验首次折叠，三行的 0.01° 细网格分界分别落在 37.93° 至 37.94°、36.85° 至 36.86°、36.29° 至 36.30°。后两行在 1° 网格上都显示为 36.5°。[判据数据](../../raw/writing/pado/20261029_review_v1/revise_slide_figure/insideOutside/comparison/criteria.csv)和[细网格复核](../../raw/writing/pado/20261029_review_v1/revise_slide_figure/insideOutside/manifest.json)的 `validation.fine_angle_checks` 可逐项回查。

20→19、30°/90° 的各向同性极限点位于强取向轮廓外。随 $s$ 从 0.01 增至 0.10，右截点从 0.898274 降至 0.876333，先远离 1。二阶和四阶取向分量的衰减速度不同，轮廓在移动时也会变形。全域首次折叠约在 0.33437，$P=0$ 的右截点在 $s$ 约 0.352 时才转向。$(R,P)=(0.78,0)$ 的两组 $(s,\delta)$ 数值解为 $(0.284287,-27.6620)$ 和 $(0.430976,-8.4982)$。这是点角高斯布居模型下的几何检验。[截点表](../../raw/writing/pado/20261029_review_v1/revise_slide_figure/insideOutside/comparison/section.csv)中两行的 `example_solution` 为 1。

## Competing Interpretations and Limitations

旧判据只问各向同性中心与最强取向近似截面的位置关系。短臂 10° 至 70° 的 3477 个降一 ADO 格点中有 515 个 Outside 仍有正有限高度，62 个 Inside 的下确界却为零。对照图单独保留 Outside 置零的显示列。指定方向门在无取向时仍可有非零偏振，固定中心测试对 PDCO 缺少依据。见 [[droste-1996-pdco-formalism]] 图 5。

## Extracted Pages

数值方法见 boundary_guide.md 及 boundaries.py 的 ordinary、panel。沿取向变量用两种阶数的分段近似检查，分类相同、区间相容。重合的 1344 个点与原计算吻合，16 个 PDCO 直接方位积分与对角通道最大绝对差小于 9e-18。共享振幅的交叉核验不能覆盖所有舍入误差与模型系统误差。下一步需代入实际方位、门权和接受度。
