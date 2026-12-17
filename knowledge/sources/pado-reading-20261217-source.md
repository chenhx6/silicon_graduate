---
type: source
title: "单点 P–ADO 的逐线幅比、强度份额与竞争解距离"
title_original: "Signed amplitude, intensity fraction and distances to competing solutions for single P–ADO observations"
aliases: [PADO physical interpretation 20261217]
created: 2026-12-17
updated: 2026-12-17
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P–ADO physical interpretation, 2026-12-17"
year: 2026
citation_key: PADOReading20261217
raw_file: "raw/writing/pado/20261201-research/synthesis-20261217/manifest-with-edges.json"
raw_sha256: "ca70e94e4bdf0f61fb541f0207fddb83a3bd21b5d52cbcca5fe3f1718db58aec"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-mean-20261216-source, pado-raylimit-20261216-source, biswas-2026-o6-like-80se-polarization-mixing, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr]
tags: [pado, mixing-ratio, experimental-interpretation, confidence]
---

# 从一个实验点读取有符号幅比信息

## Bibliographic Record

[综合报告](../../raw/writing/pado/20261201-research/synthesis-20261217/report.pdf) · [逐例交互页](../../raw/writing/pado/20261201-research/synthesis-20261217/P-ADO.html) · [Excel](../../raw/writing/pado/20261201-research/synthesis-20261217/P-ADO.xlsx) · [独立论文稿](../../raw/writing/pado/20261201-research/synthesis-20261217/journal-npr/paper.pdf) · [完整包与新点程序](../../raw/writing/pado/20261201-research/synthesis-20261217/P-ADO-complete.zip)

## Scope and Reading Depth

直接回读 [[pado-mean-20261216-source]] 的 478 行中心、置信集合和输入，继承共同布居、取向闭域、相位和名义角组。原始角比和偏振来自 [[biswas-2026-o6-like-80se-polarization-mixing]] 刊补表 I、[[lv-2022-evidence-against-wobbling-135pr]] 表 1 和 [[guo-2022-low-spin-wobbling-187au]] 图 3 与补充资料。三者未公开完整的门曝光和两量协方差。固定名义响应下的确定性重算共用原测量，不能当作新增实验。

## Summary

每条线先给所有拟合中心及其区间，再看各段的符号和 $E2$ 光子份额 $d^2/(1+d^2)$。两个区间之间的空隙不补齐。对负号大幅比、负号小幅比、正号小幅比、正号大幅比四个闭域各自遍历全取向，计算离实测读数的最小标准化距离。相邻区域共享零点与单位幅比边界。原宽度仅用于算法比较，不作为报告某条线的先决条件。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PRD-1 | 464 个理论中心中有 218 个单根同号、单段且无幅比截断，其中 182 个还可分清主导多极。原 80 项对应 60 和 45 个。 | model-result | complete nominal intervals | [汇总](../../raw/writing/pado/20261201-research/synthesis-20261217/summary.json) · [逐项](../../raw/writing/pado/20261201-research/synthesis-20261217/all.json) |
| PRD-2 | 14 条实测名义区间分为 7 条内部同号单段、2 条同号边界拟合、3 条跨零、2 条同号多段。11 条能定号，12 条可判断主导多极。与按原宽度比较的 7 条组成不同。 | model-result | shared original measurements | [报告第 9 页](../../raw/writing/pado/20261201-research/synthesis-20261217/report.pdf#page=9) · [逐线表](../../raw/writing/pado/20261201-research/synthesis-20261217/P-ADO.xlsx) |
| PRD-3 | 镨 747.3 keV 正号侧最小距离约 9.984，负号大幅比侧在 −1 分界约 0.894。硒 783.5 keV 的小幅比侧最小距离约 6.729。1912 个距离的有向上下界宽度均小于 0.000032。 | mathematical-result | restricted residual and Bernstein bounds | [见证](../../raw/writing/pado/20261201-research/synthesis-20261217/sectors.json) · [证明](../../raw/writing/pado/20261201-research/synthesis-20261217/bounds.json) |
| PRD-4 | 3/2 到 1/2 强端裁剪核对 63112 个活跃格。开发的负半幅比在 125、26 度低误差下分别收至 [−0.5980,−0.4017] 和 [−0.5980,−0.4041]。 | mathematical-result | endpoint integral and comparison | [积分](../../raw/writing/pado/20261201-research/synthesis-20261217/proof.json) · [原例](../../raw/writing/pado/20261201-research/synthesis-20261217/strong-dev.json) |
| PRD-5 | 冻结后 192 个分散和 96 个邻近中心，分别缩短 10、57 个区间，原宽度标尺下由 51 到 51 和 0 到 1。 | model-result | independent parameters, same response | [冻结](../../raw/writing/pado/20261201-research/synthesis-20261217/locked.json) · [逐例](../../raw/writing/pado/20261201-research/synthesis-20261217/confirmation.json) |
| PRD-6 | 两条没有精确解的硒谱线在固定名义响应下均有唯一的受限最小值。338.5 的取向比为 1、幅比约 −0.10165911，419.1 的取向比为 0、幅比约 8.83596744。 | mathematical-result | outward derivative and isolated stationary root | [边界证明](../../raw/writing/pado/20261201-research/synthesis-20261217/edge-verification/edges.json) · [核验代码](../../raw/writing/pado/20261201-research/synthesis-20261217/edge-verification/edgecheck.py) |

## Competing Interpretations and Limitations

边界拟合的数值回放曾只包围全局最小点，无法单凭区间很窄断言唯一。补查以可行点给出目标函数上界，再对上界内所有幅比格和取向格检查向内导数，边界上的单变量导数只剩一个经隔离的极小根。此前台账的浮点中心与该根相差不超过 0.0000004，报告显示精度和物理判断相同。

控制线偏离和 338.5 keV 伴随门权争议沿用 [[pado-mean-20261216-source]]。最近候选只证明拟合贴近程度。分界取到最小值不说明对应多极严格占优。相对似然不是分支概率。未把强端修正并入冻结主结果，未更改实测读数。全套唯一且窄的原要求与精确异号反例冲突。有效的单点结果仍应逐线列出。

## 单点程序与补充核验

[输入说明](../../raw/writing/pado/20261201-research/synthesis-20261217/single-point/README.md) · [单点入口](../../raw/writing/pado/20261201-research/synthesis-20261217/single-point/point.py) · [设计表](../../raw/writing/pado/20261201-research/synthesis-20261217/single-point/designs.json) · [附加模拟](../../raw/writing/pado/20261201-research/synthesis-20261217/single-point/examples.json) · [独立包清单](../../raw/writing/pado/20261201-research/synthesis-20261217/single-point/manifest.json)

单点入口按 33 种冻结设计的自旋、角组和误差匹配，匹配时调用本研究的校准程序。其余设计使用原始强度方程和二维误差投影。额外三组中心用 $d=-0.734$、取向比 0.42 生成，全部找回生成幅比。两组不共用分母时直接使用两个分母，暂不套用四域距离与边缘矩形模块。对初态 1/2 的无取向信息对照返回全域。独立解压后重建的附加模拟和边界最小点证书与本地一致。上述数值是同源模拟，不能外推为真实装置的覆盖验证。

## Extracted Pages

[四域求解](../../raw/writing/pado/20261201-research/synthesis-20261217/opposites.py) · [全域核验](../../raw/writing/pado/20261201-research/synthesis-20261217/certify.py) · [强端候选](../../raw/writing/pado/20261201-research/synthesis-20261217/strong.py) · [阅读说明](../../raw/writing/pado/20261201-research/synthesis-20261217/README.md)
