---
type: source
title: "原 P–ADO 单点的高斯扫掠反演、Se 两端环响应与 O06 精度"
title_original: "Gaussian swept acceptance sets, ordered-hit/gate response, and fixed-input P–ADO precision"
aliases: [PADO Gaussian swept projection, ordered hit and gate factors, O06 P20]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 fixed-input P–ADO Gaussian sweep and response investigation"
year: 2026
citation_key: PADOGaussianSweep20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/gaussian-sweep-20261211/manifest.json"
raw_sha256: "ac53d404eb51b2fc296d3d3071620f26e0bd45b9ffd057317ac3ac44f6612085"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se783-box-follow-on-20261211-source, pado-se-three-sample-transfer-20261211-source, pado-joint-validation-20261211-source, pado-o09-forbidden-root-20261210-source]
tags: [pado, 80se, mixing-ratio, alignment, coincidence-response]
---

# 原 P–ADO 单点的高斯扫掠反演、Se 两端环响应与 O06 精度

## Summary

基于候选幅比的完整取向曲线预选接受域，在同一种反演入口计算原 54 行。名义零相关比较保留 63 个有限精确中心候选，原点窄幅比通过由 5 变为 6。Se 783.5 标量域的 0.46182 确定性通过至 0.46286 排除逐项复算。待测命中端和门端若允许不同正环因子，三条纯控制、同一个 1035.2 keV 五环寿命图读与两个不同的 Se 原点幅比可以同时相容。

## Bibliographic Record

2026-12-11 归档计算。Se 原数据取 Biswas 等，Phys. Lett. B 881, 140929 (2026)，主文表 1、图 4(a)；刊补第 2–4 页、PDF 14 图 3(a) 及 PDF 16 表 I。七个原图读方案沿上一轮三样本归档重放。原 125°/90° 与 26°/90° 注入数据和三核响应模型见原账本。

## Scope and Reading Depth

原 40 档注入、14 条名义混合线、11 条纯控或缺项。已知协方差的正态扫掠和曲线管用于名义比较。Se 两端响应与标量盒分别核对，纯多极及寿命只进入响应校验。原 O06 P20 的全部已知共同固定高斯相关和两个奇异端点均覆盖。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PGS-1 | 在已知零相关下，预选规则 54 行中 40 行比旧曲线管的角尺度外包短，14 行更长。全部 63 个有限精确候选保留。原点定量窗从 5 行通过到 6 行，新增 N05 P10。 | model-result | direct-computation | `projection-comparison.json` 的 `counts`、`point_width_changes` |
| PGS-2 | 原 O06 P20 在固定共同高斯相关的完整闭域内，严格重复至多 67.368744%。原注入全共同相关排除计数从 31 增至 32。 | proof and model-result | independent-replay | `o06-p20/certificate.json` 的 `known_common_gaussian_uniform_strict_repeat_upper` |
| PGS-3 | Se 名义未知相关带 0.46182 盒严格重复至少 68.2730289%，一维覆盖至少 68.2700022%。原点区间 $[-1.813272,-1.354547]$。0.46286 的带内最坏规则无关上界为 68.26999328%，共同已知相关 $-1/8$ 有 0.46309 证书。 | model-result | independent-replay | `se-scalar/positive-46182.json`、`upper-46286.json`、`upper-46309.json` |
| PGS-4 | 命中和门端分别赋正环因子，最大非互易对比 $\Gamma\le1.09$ 时，原矩形仍全域排除。允许四环显示窗时有 $\Gamma<1.16$ 的矩形内见证。 | proof and model-result | independent-replay | `se-nonreciprocal/gamma-109.json`、`witness-certificate.json` |
| PGS-5 | 两套同净峰比及同偏振掩码的条件响应都通过三纯控和同一五环图读，精确回代 $\delta=-2$ 与 $-200/77$。两窗重叠且分别排除对方中心。共同误差律下，严格重复都至多 31.73%。 | proof and model-result | independent-replay | `se-nonreciprocal/witness-certificate.json` 的 `strict_20_percent_window_comparison` |

## Competing Interpretations and Limitations

本轮的 54 行结果区分观测原点宽度与逐次严格重复。名义标量域及候选门模型均需要实验原分选核定。Se 放开命中端与门端的环曝光可以解释先前条件冲突；点槽、清洁门、共用环因子和同计数尺度依然是见证条件。原全套严格未通过，O09 的精确反号同点不依赖这些实验分选假设。

## Extracted Pages

[中文图文报告、期刊稿、逐例表及复算](../../raw/writing/pado/20261201-research/response-profile-study/gaussian-sweep-20261211/README.md) · [文档验收](../../outputs/plans/20261211-pado-gaussian-sweep/acceptance.md)
