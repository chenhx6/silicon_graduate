---
type: source
title: "原 P–ADO 几何的唯一与折叠、取向自由下的局部信息和重复精度"
title_original: "Global P–ADO inverse geometry, moving-interval precision and original response checks"
aliases: [PADO global geometry, 26-degree PADO conic, PADO moving interval]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "P–ADO global inverse and fixed-input precision study"
year: 2026
citation_key: PADOGlobalGeometry20261209
raw_file: "raw/writing/pado/20261201-research/global-geometry-study/manifest.json"
raw_sha256: "5b7206ecd040a89d406b1942dbddd2a6b7f2019e22d225d3e363b2ff18775a7f"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-exact-repeat-20261208-source, pado-continuous-profile-20261209-source, pado-se783-fourteen-five-20261209-source, lv-2022-evidence-against-wobbling-135pr]
tags: [pado, mixing-ratio, alignment, identifiability, confidence-set]
---

# 原 P–ADO 几何的唯一与折叠、取向自由下的局部信息和重复精度

## Summary

保持原观测、原几何与原误差，遍历离散高斯取向全域。对无噪声正向响应判定完整原像，在有限误差下依次核验覆盖、原点两侧宽度和严格重复达标率。新版报告和中文期刊稿展示两个原几何的差异，保留原全套未通过的判定。

## Bibliographic Record

2026 年 12 月 9 日的 Wiki 可复现计算。有限取向的辐射振幅与误差工作模型继承原冻结矩阵；Pr 图轴重查直接读取 Lv 等主文 PDF 第 3 页和补充材料。

## Scope and Reading Depth

两角组共 40 项原注入、三核 14 条名义混合拟合和 11 条纯多极或缺项。自动移动规则仅在已采用联合正态的条件下使用，可允许任意固定相关性。只知原两个正态边缘时适用独立认证的保守反演。谱线的实际门谱与角接受度证据仍需补齐。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PGG-1 | 原 26°/90° 的 \(5\to4\) 名义像为闭椭圆盘。可达非各向同性点唯一；同角组的 \(11/2\to9/2\) 在 \(s\simeq1.1639653\) 首次出现折叠。 | model-result | direct | `alias/results.json` 中 `original_5_to_4_26`、`11_over_2_to_9_over_2_26` |
| PGG-2 | 去除取向切线后，原 26°/90° 低误差下的 \(-5\)、\(+0.1\) 真值的局部幅比尺度约为 1.951、0.0273。弱取向时常规有限比值的局部有效信息按 \(s^{-4}\) 衰减；半整数对照的二阶切向 \(\delta=\pm\sqrt{18.2}\) 按 \(s^{-8}\) 衰减。 | model-result | direct | `weak/README.md` 与 `weak/results.json` 的 `N02_P10`、`N06_P10`、`analytic_and_replayed_limits` |
| PGG-3 | 仅用响应和原误差编译移动区间，在原 N06 两误差档的固定高斯全相关族上，严格重复率至少为 90.2040%、72.0499%。采用有限观测盒回退时覆盖仍至少为 68.4993%、68.4912%。 | model-result | direct | `moving/accepted/lock.json` 与 `moving/accepted/replay.json` 的 `N06_P10`、`N06_P20` |
| PGG-4 | Pr 450.2 keV 的 Fig. 2(e) 绿轴图框底为 2。更正后的按装机数加权读图角比为 0.51772，与原 \(0.49(4)\) 相容。按图表原误差，多组正有效权仍能产生不同的单线精确回代。 | task-inference | direct | `experiment/correction.json`、`experiment/pr-normalization.json`、Lv 主文第 3 页 |
| PGG-5 | 在已知独立高斯误差及原名义响应下，Au 376 keV 的任何诚实窄窗报告重复率最多 48.5058%。允许未知高斯相关时，完全反相关见证给最坏上界 41.6316%。 | model-result | direct | `stat/results.json` 的 `G22_376_two_rival_bounds` |
| PGG-6 | Se 419.1 名义拟合约 \(+8.836\)，逐线移动区间为 \([7.11784,10.57580]\)。在固定两正态边缘而依赖任意时，全域覆盖至少 68.2889%，名义拟合态的严格重复率至少 73.1150%。刊补的负小幅比在点角响应下无法解释原观测。 | model-result | direct | `se419/certificate.json` 与 `coupling/measured/published-reference-gap.json` |
| PGG-7 | 以原 \(125^\circ/90^\circ\) 的 \(+5\) 观测为固定点，连续响应扰动在两符号参数块边界上分量不超过 \((0.034,0.017)\) 时仍有异号解。在 \((0.023,0.0115)\) 内还保证异主导。原高误差档的对应包络为 \((0.040,0.010)\)、\((0.025,0.00625)\)。 | model-result | direct | `stability/degree_certificate.json` 中 `absolute_response_radii_P_R` |
| PGG-8 | Se 419.1 刊补负小比值在 664.5 keV 干净 E1 下游门、原五点环和理想分析器的级联模型中有 \(P\le0.060656\)。使门及首击极角在环中心各浮动 10° 仍有 \(P\le0.17\)。适用于任意非负配对权与完整取向域，原表为 \(P=0.20(2)\)。 | model-result | direct | `se419/gate/certificate.json`、`se419/gate/aperture-10deg.json`、Biswas 刊补第 16 页表 I |
| PGG-9 | 在 665.8 keV 真符合晚门模型中，先将 664.5、1035.2 keV 两中间光子作全角迹。对同一负比分支和原五点环得到 \(P\le0.096558\)。允许它与干净 664.5 keV 相邻门任意配比仍无法达到原一倍误差下沿。 | model-result | direct | `se419/gate/late-gate.json`；Biswas 刊补 PDF 16 表 I，真实附加触发待核 |

## Competing Interpretations and Limitations

无噪声唯一性、局部敏感度和主导性质可判定均不能代替区间宽度与重复精度核验。局部幅比尺度是已知独立误差的微分诊断，在折叠、近纯 E2 或宽区间时使用完整反演。两档自动移动窗的概率基于固定联合高斯族。Se 419.1 的逐线规则使用该已知案例开发。Pr 三组权重是图表相容见证，真实同门权重未测。同采集的公开材料定位见 [[pado-pr135-same-campaign-gates-20261209-source]]。O09 的扰动范围是充分包络，实际响应差须由装置校准确定。

## Extracted Pages

[本轮报告、期刊稿及源码](../../raw/writing/pado/20261201-research/global-geometry-study/README.md) · [局部信息推导](../../raw/writing/pado/20261201-research/global-geometry-study/weak/README.md) · [逐例数值表](../../raw/writing/pado/20261201-research/global-geometry-study/moving/accepted/replay.json)
