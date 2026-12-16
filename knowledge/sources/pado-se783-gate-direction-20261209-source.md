---
type: source
title: "⁸⁰Se 783.5 keV 真门幅比的连续界与逐对响应检验"
title_original: "Continuous Se-783 gate response bounds and detector-pair exposure tests"
aliases: [Se 783.5 true-gate direction weights, PADO Se-783 TV]
created: 2026-12-09
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "P–ADO Se-783 true coincidence gate continuation, fixed polar rings and marginal errors"
year: 2026
citation_key: PADOSe783GateDirection20261209
raw_file: "raw/writing/pado/20261201-research/response-profile-study/gate/tv-extension/manifest.json"
raw_sha256: "523b3acfdaf90cff469d892c32e9429b21fa5646fc0e10f0a60d8f3d1bd081bb"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-response-profile-se783-20261209-source, biswas-2026-o6-like-80se-polarization-mixing, smith-2019-griffin-angular-correlation-analysis]
tags: [pado, mixing-ratio, detector-response, coincidence, confidence-set]
---

# ⁸⁰Se 783.5 keV 真门幅比的连续界与逐对响应检验

## Bibliographic Record

P–ADO Se-783 true coincidence gate continuation, fixed polar rings and marginal errors。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/gate/tv-extension/manifest.json)，共 36 项。

## Summary

在原极角和原两项边缘误差下，假设干净 665.8 keV 终端门、固定方位点阵、组间单位归一以及偏振和角比分母共权。线性分离的连续证书遍历目标和自旋 4 控制线各自的全离散高斯取向。原中心和约一倍标准差覆盖的幅比外包络均位于负号且 E2 占优的一侧。响应不确定时可有多个精确幅比，无法交付原精度合同要求的常规紧区间。

## Scope and Reading Depth

实验来源为 Biswas 主文 Fig. 1(b) 的显示门、刊补 PDF 第 2–3 页的角组和第 16 页表 I 的读数与级联。纯多极控制用于限制响应模型的配对权。中心、误差和全域搜索依照[原题](../../raw/writing/pado/20261201-research/01-research-question.md)。误差覆盖以正确的两项正态边缘和模型中真实控制参数为条件，允许任意联合依赖。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PSG-1 | 在声明门模型内，原观测中心的全部根落在 $[-5.715,-1.520]$。原正态边缘的 1.41 倍包围给出至少 68.29% 的一维覆盖，原数据的外包络为 $[-6.452,-1.330]$。 | model-result | direct | `exact-final.json`，`gaussian-risk.json`，`summary.json` |
| PSG-2 | 精确回代 $\delta=-2,-2.6,-3$ 所需门方向权总变差分别大于 17.7%、35.2%、47.3%。区间验证的可达权分别至多约 18.07514%、35.61061%、47.72986%。三个响应的纯控制均在原允许窗内。 | model-result | direct | `exact-final.json`，`closer-2-cert.json`，`closer-26-cert.json`，`closer-3-cert.json` |
| PSG-3 | 以 17.2% 的总变差为条件时，原点幅比外包络为 $[-2.223,-2.018]$，有 $\delta=-2.0557$ 精确回代。加入原误差的 68.29% 外包络为 $[-2.500,-1.750]$。17.2% 属于灵敏度假设。 | model-result | direct | `limited-tv-center.json`，`limited-tv-noise.json`，`within-window-cert.json` |
| PSG-4 | 假设同一预掩码门方向分布和组内均匀目标效率，声明方位点阵的自旋零纯级联角比最大约 1.2595512，与两条纯控线所需至少 1.59 不相容。另一套假设方位在单独检验 $R_0$ 时可达 1.739559。 | model-result | direct | `factor-bound.json`，`review/independent-factor.json` |
| PSG-5 | 用独立 Racah 求和和旋转对称幂重算振幅，1756 个原中心和原误差子盒的区间上界均复放。部分单独 $90^\circ$ 探测器对的目标强度可在边界消失，$157^\circ$ 目标强度有正下界，认证回代具有正的偏振分母。 | model-result | direct | `review/independent-region.json`，`denominator_audit` |

## Competing Interpretations and Limitations

共同小标定盒对观测均值的作用与真实符合门改变统计张量和强度权的作用有不同物理条件。公布材料没有逐线证明两项刊值共用显示门和逐对权。因子化排除和幅比外包络分别受方位点阵和有效组权模型约束。未知方位的连续放宽与实际事件权均须继续核实，原两几何、两档误差和三核全套严格验收仍未通过。

## Extracted Pages

[计算、表与图](../../raw/writing/pado/20261201-research/response-profile-study/gate/tv-extension/README.md) · [研究报告与中文稿入口](../../raw/writing/pado/20261201-research/README.md) · [上轮的逐例验收](../../raw/writing/pado/20261201-research/response-profile-study/acceptance-matrix.json)
