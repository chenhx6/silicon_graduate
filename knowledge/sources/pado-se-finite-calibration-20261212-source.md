---
type: source
title: "⁸⁰Se 单点 P–ADO 的有限纯 E2 校准误差投影"
title_original: "Finite pure-E2 calibration uncertainty in the signed 80Se P–ADO inverse"
aliases: [Se pooled pure-E2 calibration, Se finite calibration projection]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Joint Gaussian pure-line calibration for 80Se 783.5 keV, 2026-12-12"
year: 2026
citation_key: PADOSeFiniteControl20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/finite-calibration/manifest.json"
raw_sha256: "724db571f346ace4fdff91681588c47466c9610cd8c7ba4e28d25b4875762774"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [biswas-2026-o6-like-80se-polarization-mixing, pado-se-joint-control-20261212-source]
tags: [pado, se80, calibration-uncertainty, confidence-coverage]
---

# ⁸⁰Se 单点 P–ADO 的有限纯 E2 校准误差投影

## Summary

把 Se 812.8、1207.6 两条纯 E2 控制的原测量误差纳入 783.5 单点反演的统计覆盖。保留目标的两项原观测和原误差，全离散高斯取向仍遍历。声明的同一清洁终端门响应及三线独立高斯误差条件下，原点置信集合能给负号和有限幅比范围。

## Bibliographic Record

使用 Biswas 等 *Phys. Lett. B* **881**, 140929 (2026) 刊补 PDF 第 16 页表 I。两个纯 E2 控制的 $P,R$ 分别为 $(0.36(22),1.72(13))$、$(0.45(28),1.65(16))$。目标保持 $(0.18(3),0.46(3))$。两条控制共用母态自旋零、子态及候选终端门的方向核。逐条实际分选、逐对曝光与测量间协方差见 [[pado-se-joint-control-20261212-source]] 的证据边界。

## Scope and Reading Depth

同一清洁 665.8 keV 候选终端门点阵，$K=1$，正配对权，偏振和 ADO 分母共用近臂权。三条线的六项测量误差采用对称、独立高斯工作律。按原逆方差分别合并两纯 E2 行的偏振、角比，得到目标及合并控制共四项观测，误差照原刊传播。观测四维二次型使用 $\chi^2_4$ 的固定阈值 4.72。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SFC-1 | 合并控制约为 $(0.39435331,1.69216471)$，标准误约 $(0.17299003,0.10089482)$。含校准误差的四维观测置信域覆盖至少 68.27480%。 | conditional-model-result | exact-gaussian-mean-pooling | [合并与覆盖证书](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/finite-calibration/pooled-control-proof.json) |
| SFC-2 | 将控制二次残差分八段，以两观测圆盘的切半平面外包联合域，连续域投影的原点有符号外包为 $[-7.50,-0.94]$。 | conditional-model-result | certified-homogeneous-response-separation | [全物理域证明](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/finite-calibration/README.md) |
| SFC-3 | 将 812.8 控制与目标的原高斯边缘纳入任意联合依赖的误差传播，联合覆盖至少 68.43036%，有限负幅比外包 $[-10,-0.65]$。 | conditional-model-result | marginal-tail-and-continuous-projection | [任意联合依赖证书](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/finite-calibration/unknown-dependence.json) |

## Competing Interpretations and Limitations

这一置信覆盖将两条纯控制的测量涨落计入，与固定控制边缘误差框下的条件覆盖区别开。三线合并证书使用独立高斯律。任意联合依赖证书只要求各项高斯边缘和共同候选门。实际是否共享响应仍需原分选。外包的幅值范围过宽，独立相容竞争态仍排除原统一 20% 精度。原 40 档的 4/36、精确同律反例及原生目标状态沿主报告。

独立审查按原刊复算了四项白化统计量，检查八段占用的联合误差预算和 24 个存档分块，抽查 48 个首尾闭箱的逐列区间上界。全量证明由存档程序重放。另一项独立审查复算了任意联合依赖证书的六个尾概率及三个排除区的六个端点箱，并核对重复读数使用固定构造。

## Extracted Pages

[含校准误差的证明及复算](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/finite-calibration/README.md)
