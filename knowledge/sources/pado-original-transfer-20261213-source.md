---
type: source
title: "单点 P–ADO 原分选转用与非高斯严格精度界"
title_original: "Response transfer and non-Gaussian precision limits for original single-point P–ADO"
aliases: [PADO source transfer, PADO non-Gaussian O09, Au 462.01 aperture family]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P–ADO original response transfer and directed coverage study, 2026-12-13"
year: 2026
citation_key: PADOOriginalTransfer20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-original-transfer-20261213/manifest.json"
raw_sha256: "671f4f1f045b71c86389cbbc5531123667c0ec5ff639bd3da64c4a978ceb95c4"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-full-bin-20261213-source, pado-se-compton-mask-20261213-source, pado-closure-aperture-20261213-source]
tags: [pado, se80, au187, alignment, coverage, provenance]
---

# 单点 P–ADO 原分选转用与非高斯严格精度界

## Summary

用原 Se 783.5 的两个读数检验未知角比归一的两个候选。对 Au 462.01 的原刊角谱和连续探测响应族给原半宽的排除界。原 O09 在共同高斯以外还具有只用前两矩的严格重复上界。完成中文阶段报告、完整中文期刊稿和复算包。 [交付总页](../../raw/writing/pado/20261201-research/response-profile-study/pado-original-transfer-20261213/README.md)

## Bibliographic Record

Wiki 单点 P–ADO 自主研究，2026 年 12 月 13 日复算。实验输入回到 Biswas 等《Physics Letters B》881, 140929、Lv 等《Physics Letters B》824, 136840 和 Guo 等《Physics Letters B》828, 137010 的原谱、表及刊补。

## Scope and Reading Depth

复核 Se 角比掩码及固定候选的全域拟合，Au 刊补 Fig. 1(h,i) 的双纵轴和原工作误差，O09 原 5 至 4 注入的精确同点、几何红区和原计数边缘。全部正反证保留原角组和标准误，不引入 DCO 作为目标观测。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| POT-1 | Se 固定全同环偏振、两臂接收其他 Clover 且角比尺度 $[3/4,1]$ 候选，在原两项 0.03 独立高斯误差下，完整印刷真均值格的一物理态严格重复至多 61.09085%。附 961 个格中 1922 个物理精确拟合和非负覆盖对偶。原跨环候选的 $[33/40,1]$ 物理真均值格幅比外包 $[-1.467,-1.317]$，整带的严格可达性未判。 | model-result | directed physical witnesses and coverage dual | [Se 复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-original-transfer-20261213/se/README.md) |
| POT-2 | Au 462.01 的两刊图未校正远近面积比约 0.02895 和 0.03302。角比原印刷值加轴读包络可给原候选计数修正；它与响应中剩余相对增益分开。 | source-audit | original angular panel ordinate reconstruction | [两面板提取](../../raw/writing/pado/20261201-research/response-profile-study/pado-original-transfer-20261213/au/angular-display.json) |
| POT-3 | Au 462.01 在声明的全连续响应族及共同高斯相关 $[-1,1]$ 下，完整印刷真均值格为参考时，原 $\pm0.10$ 严格重复至多 60.82651%。竞争态幅比 $-0.483$，似然距离至多 0.75，独立复振幅作实例重放。 | model-result | directed finite aperture and Neyman–Pearson bound | [Au 有向证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-original-transfer-20261213/au/README.md) |
| POT-4 | O09 在固定认证拟合度量下，仅知原中心和边缘方差时，P10、P20 严格重复上界分别为 $4713/9872$ 和 $18777/38288$，约 47.74109%、49.04148%。显式停止计数给全耦合输运上界。 | mathematical-result | directed failure mask and moment certificate | [非高斯与计数律](../../raw/writing/pado/20261201-research/response-profile-study/pado-original-transfer-20261213/o09/proof.md) |
| POT-5 | Se 跨环未知增益 $[0.95,1]$ 的一张确定性表全域覆盖至少 68.27436904%，完整格严格重复下界为 59.39928004%。未知增益 $[0.98,1]$ 的另一张表虽有 72.32527% 严格动作概率下界，高馈入竞争态的原误差覆盖却至多 63.82361%。 | model-result | frozen-rule counterexample with directed probability | [增益试算和欠覆盖见证](../../raw/writing/pado/20261201-research/response-profile-study/pado-original-transfer-20261213/se/README.md) |

## Competing Interpretations and Limitations

Se 不同同环权候选能精确生成同一实验点，实际分选和协方差尚未核定，固定响应区间不视作新公布测量值。Au 图读区间不等于交叉角门分解。原 O09 计数设计属于注入诊断，不能由固定误差推出装置真实联合规律。原主 40 档 4/36、补充半整数 13/27 和三核对照 25 条保持。

## Extracted Pages

[Se 刊补 PDF 3–4 页](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=3) · [Au 原文章 PDF 3 页](<../../raw/papers/2022_Guo et al_Probing the nature of the conjectured low-spin wobbling bands in atomic nuclei3.pdf#page=3>) · [Au 刊补 PDF 第 2 页](<../../raw/papers/2022_Guo et al_Probing the nature of the conjectured low-spin wobbling bands in atomic nuclei supplement.pdf#page=2>) · [图文报告 PDF](../../raw/writing/pado/20261201-research/response-profile-study/pado-original-transfer-20261213/report.pdf)
