---
type: source
title: "⁸⁰Se 671.8 keV 原点的 1449.3 keV 路径灵敏度"
title_original: "Se-671.8 clean and direct-gate response alternatives"
aliases: [Se 671.8 direct-gate exposure, Se 671.8 1449.3 route]
created: 2026-12-10
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Se-671.8 two-route response continuation and interval replay at the original reading"
year: 2026
citation_key: PADOSe671OpenRoute20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se671-route-extension/manifest.json"
raw_sha256: "0ffd97954917f9b95ba3daf5b5108eb578bf332348843d9c3021cc56b7c7c0e7"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se671-terminal-cascade-20261210-source, pado-se-coincidence-provenance-20261210-source]
tags: [pado, mixing-ratio, gamma-cascade, detector-response]
---

# ⁸⁰Se 671.8 keV 原点的 1449.3 keV 路径灵敏度

## Bibliographic Record

Se-671.8 two-route response continuation and interval replay at the original reading。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/se671-route-extension/manifest.json)，共 13 项。

## Summary

固定原两项观测、原误差和原极角。假设两角组可选择 783.5→665.8 keV 和直达 1449.3 keV 两条真实路径，且直达路径的有效曝光份额相同。对原中心，份额不超过 14% 时的全部幅比落于 $(0,0.36)$。两套较高直达曝光的可行权分别在 $\delta=-0.005,+1.20$ 回代原中心。真实读数是否使用这条路径及其权重仍待核实。

## Scope and Reading Depth

直接核对原自由参数域、Biswas 补充材料第 16 页表 I 的两条退激和原刊 665.8 keV 显示门。派生连续证明对原五环假设点阵的所有不同探测器对、目标离散高斯取向、中间线 E2 份额和控制线取向成立。纯控制只限制连续路径的配对响应。份额指强度和 Stokes 形成前的有效曝光权。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SRO-1 | 直达有效曝光 $\eta\le0.14$ 时，原中心排除 $\delta\le0$、$\delta\ge0.36$ 与纯 E2 接缝。 | model-result | direct | `cap14-original-point.json`，4 段排除 |
| SRO-2 | $\eta=0.19$ 在 $\delta=-0.005$、$\eta=0.66$ 在 $\delta=+1.20$ 都能严格正权回代原实验中心，纯控制预测分别相容。 | model-result | direct | `witnesses.json`，两个 `witnesses` |
| SRO-3 | 若有效曝光比仅由刊载支比乘相对门响应尺度产生，在标称支比下两套见证各需约 1.88、15.55 的尺度因子。文献支比的逐边上限下仍分别约需 1.61、13.30。 | our-inference | direct | `witnesses.json` 与 `../acquisition-20261210/conditional-checks.json` |

## Competing Interpretations and Limitations

14% 为原中心的充分排除条件。约一倍标准差的观测区内，清洁门已有小负比值见证。条件模型对实际入列路径和有效曝光中等或较大的情况提供反例，未测得该曝光，也未证 14% 为最优阈值。连续相对方位、不同角组直达份额、原样本各路门标签和净事件仍需检验。

## Extracted Pages

[两路径复算及物理边界](../../raw/writing/pado/20261201-research/response-profile-study/se671-route-extension/README.md) · [清洁终端门](../../raw/writing/pado/20261201-research/response-profile-study/se671-cascade/README.md)
