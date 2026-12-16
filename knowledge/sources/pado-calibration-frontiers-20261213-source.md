---
type: source
title: "单点 P–ADO 的整段增益共用表、原分选核验和三核反演边界"
title_original: "Joint gain-band calibration and experimental transfer of single-point P–ADO"
aliases: [PADO calibration frontiers, Se 783.5 joint gain-band rule, Pr finite pure-line uncertainty, Au 462 E2 rival]
created: 2026-12-13
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Single-point P–ADO calibration frontiers, 2026-12-13"
year: 2026
citation_key: PADOCalibrationFrontiers20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-calibration-frontiers-20261213/manifest.json"
raw_sha256: "449795d1bd4919cda2850e71b7283bc685075f1c594e3b9754883c394529dfbd"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-gain-and-controls-20261213-source, pado-original-transfer-20261213-source, pado-se-sort-provenance-20261213-source, pado-composite-belt-20261212-source, rupnik-1998-au187-conversion-coefficients]
tags: [pado, mixing-ratio, coverage, se80, pr135, au187, detector-response]
---

# 单点 P–ADO 的整段增益共用表、原分选核验和三核反演边界

## Summary

在原两数和原误差下为 $^{80}$Se 783.5 keV 的有限孔径候选构造全增益带共用表，计入 $^{135}$Pr 726.0 keV 控制误差校准 813.2 keV 的物理尾部，并在 $^{187}$Au 462.01 keV 构造原误差下的精度反证和可改变主导判断的对手。 [报告、源码及复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-calibration-frontiers-20261213/README.md)

## Bibliographic Record

Wiki 原 P–ADO 单点课题增量研究。Se 观测按 Biswas 等 Phys. Lett. B 881, 140929 主文及刊补。原谱旁证按 Rahaman 等 Kr 原刊 Fig. 4(a)、Fig. 5(c)。Pr 追溯 Lv 等 Phys. Lett. B 824, 136840。Au 追溯 Guo 等 Phys. Lett. B 828, 137010 和 Rupnik 等 Phys. Rev. C 58, 771，表 II。合计效率和 Ge/Pb 质量衰减分别取原图及 NIST 元素表。

## Scope and Reading Depth

原整数 40 个、补充半整数 40 个、三核实验和控制 25 条。原题哈希、角度、中心、标准误及完整物理取向保持。所有全局最优幅比、两个符号和共同纯 E2 极限必须进入反演。对一维覆盖与原宽度分别复算；纯线仅约束或反证候选响应。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PCF-1 | Se 清洁三门等保留、偏振全其它 Clover、跨环 ADO、3° 半孔径下，$g\in[0.975,1.14]$ 全带和高斯 $\lvert\rho\rvert\le1/32$，原点确定性报告 $[-1.5672,-1.1031]$。全域覆盖至少 68.272%，全真均值格严格重复至少 68.34803%。164 个窄报格核全部拟合与纯 E2。 | model-result | direct | [整段证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-calibration-frontiers-20261213/se-union/certificate-114.json) |
| PCF-2 | $[0.975,1.09]$ 的 163 格主表原点报 $[-1.5744,-1.1021]$，覆盖至少 68.272%，严格重复至少 69.65125%。165 格替代表同端点且严格重复至少 69.66049%。$[0.975,1.165]$ 的具体表在一个原格真态至多 66.89706%，整类规则上界仍为 75.41562%。按 16 个闭真均值格分配窄报的试算给约 67.3353% 的采样候选，尚无严格正证。 | model-result | direct | [宽带复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-calibration-frontiers-20261213/se-union/README.md) |
| PCF-3 | 若纯控制与目标实际严格共用干净 665.8 keV、跨环等权与增益，则目标角比大于 0.5661，与原角比三误差上沿 0.55 冲突。原展示谱还可能有邻近 Kr 668.4 入窗与 $783.5+665.8=1449.3$ 的能量相加。展示谱肩处理余量无法归属于直接支。消去共同增益并计原控制误差，任意跨线相关联合高斯单侧 $p\le0.02814$，仅高斯边缘上界 0.05492。末端门两个角比臂的共同同环权独立遍历 $[0,1]$ 后仍分别有 0.02805、0.05459 上界。共享角比权并允许两线各有一个剩余标量增益时，联合高斯任意相关的 $g_{783.5}/g_{812.8}$ 单侧 95% 上限为 0.96212。 | source-audit and model-result | direct | [实验分选核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-calibration-frontiers-20261213/se-source/README.md) |
| PCF-4 | 计入 Pr 813.2 和纯控 726.0 的原误差，候选同门、逐对至多两倍名义、共同增益相对名义浮动 1% 时，联合覆盖至少 68.3299% 的排尾证明仍成立。全块近反向曝光均小于 1% 不足以排除两侧全尾。 | model-result | direct | [有限对照与配对反例](../../raw/writing/pado/20261201-research/response-profile-study/pado-calibration-frontiers-20261213/pr/README.md) |
| PCF-5 | Au 462.01 的原绝对宽度 0.10，在声明的同响应共同矩匹配律下严格重复至多 53.38064%。近均匀高斯子族的三态上界为 36.78343%。新对手 $\delta=-1.22$ 严格复现原角比，原矩匹配有界律下若原印刷格确定性排除该态，覆盖至多 60.75%。Rupnik 独立内转换的幅值中心约 1.218，误差跨主导分界。 | model-result with external magnitude comparison | direct | [精度证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-calibration-frontiers-20261213/au-precision/proof.md) · [独立审查](../../raw/writing/pado/20261201-research/response-profile-study/pado-calibration-frontiers-20261213/au-review/README.md) |

## Competing Interpretations and Limitations

对实际分选转用，原逐对净峰、窗、逐环校正、共同事件及协方差仍缺。特定误差律与具体模型的上界不能取代真实误差律。研究严格全套仍有规则无关排除，包括整数 O09 的异号同律对及 31.73% 上界。当前整数原注入 4 可达、36 排除，半整数补充 13 可达、27 排除。

## Extracted Pages

[Se/Kr 窗及共增益](../../raw/writing/pado/20261201-research/response-profile-study/pado-calibration-frontiers-20261213/se-source/README.md) · [Au 内转换原表](../../raw/papers/gpt/query/20261212-pado-pr-au-public-data/rupnik-1998-187au.pdf#page=9) · [NIST 元素表来源清单](../../raw/papers/gpt/query/20261213-nist-se-gain-attenuation/manifest.json) · [公开数据查询原件及其访问边界](../../raw/papers/gpt/query/20261213-pado-se-public-response/manifest.json)
