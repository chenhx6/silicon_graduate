---
type: source
title: "两条高斯边缘下的单点 P–ADO 硒宽度及原 O09 限制"
title_original: "Single-point P–ADO inversion with Gaussian marginals and arbitrary dependence"
aliases: [Se 98-cell marginal belt, PADO transport coverage, O09 moment law]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Single-point P–ADO marginal transport and original-input precision, 2026-12-13"
year: 2026
citation_key: PADOMarginalBelt20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/manifest.json"
raw_sha256: "05704e4d2a862f35cca3e0fbd539dde0b2366935a41dd03450b2c8fac7f9bea9"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-directional-width-20261213-source, pado-directional-marginals-20261213-source, pado-se-original-sort-audit-20261212-source, pado-frozen-alias-replay-20261210-source]
tags: [pado, se80, Gaussian-marginals, confidence-coverage, strict-repeat]
---

# 两条高斯边缘下的单点 P–ADO 硒宽度及原 O09 限制

## 条件反演与概率核验

固定的 98 格确定性报告用于 $^{80}$Se 783.5 keV。原读数 $(0.18,0.46)$，原两项标准误 0.03，遍历 $s=\sigma/I_i\in[0,\infty]$。候选响应采用洁净 665.8 keV 末级门、名义 $3^\circ$ 半孔径、角比跨环各有序对至少保有 40% 臂内名义曝光、剩余增益 $[0.975,1.165]$、共享掩码下纯 812.8 keV 的真角比资格 $[1.59,1.85]$。原读数报告 $[-1.430,-1.265]$，代表精确根 $-1.330$，两侧宽 0.100、0.065。所有等优根的外包为 $[-1.385,-1.302]$。E2 强度份额约 61.54%–67.16%。 [原两数、表与复算入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-belt/README.md)

两边缘各为原高斯误差，联合依赖任意。有限输运对偶及 38 个连续幅比图段给全物理域覆盖至少 68.2723445%。原真均值格内，98 个窄报格的观测矩形交概率为严格窄报率提供 72.3553% 的逐态下界。如各边缘累计分布与原高斯基准的距离绝对值在全轴至多 0.002，覆盖仍至少 68.27%，严格窄报至少 71.5553%。报告格外返回全有号域及纯 E2。全闭格图像和等优拟合独立核查。 [高斯边缘和近高斯证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-belt/README.md)

112 格和 104 格的旧候选均有严格高斯边缘、零协方差的物理漏盖反例，漏盖率分别至少为 32.572438% 与 32.572455%。同一高斯边缘类中，允许随机化的闭格全保根报告的最坏严格重复率至多 89.423279%。要求两对手共用同一加性误差律时另有 90.494171% 上界。这些上界描述可继续优化的余量。 [独立审查、旧表反例及最坏上界](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-review/README.md)

精确高斯边缘下，格外追加对原读数误差 4.4 倍矩形的全取向投影，并保留全部全局拟合。两边缘总尾部上界可与原漏盖直接相加，全域覆盖仍至少 68.2701795%。格外模拟读数 $(0.14,0.39)$ 给 $[-2.25,-0.94]$ 的有限有号外包。 [格外证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-belt/fallback/README.md)

清洁计数复算给偏振与角比边缘距仿射矩匹配高斯的累计分布距离上界 0.00266442、0.01050443。角比模型的有向下界为 0.01049674。保原误差，采用偏振 0.003、角比 0.011 的边缘容差时，98 格任意依赖的全域覆盖至少 68.27%，原整格严格窄报至少 69.5553%。实际峰面积和本底抽样律仍待原分选核对。 [计数形状及容差](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-belt/counts/README.md)

## 原实验与 O09

原 Se 主文的 665.8 keV 门只可定位为展示门。以原刊两级寿命、逐对停止时间至多 4.70 ps 及静止峰完整接收为条件，783.5/812.8 级联的在飞末级光子比例上界分别约 18.30%、5.12%。仅由两窗多普勒失收改变孔径接受，剩余增益至多 1.165 时给 812.8 keV 的 $R<1.574$。纯线资格 $R\ge1.59$ 与同掩码及同增益条件还要求至少一对的臂内曝光至多约 79.18% 名义值。真实运行配对、窗口和停止时间尾部仍待原分选核定。 [Biswas 主文 Fig. 1、第 5 页与刊补 Table I 的核查](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/se-terminal/README.md)

原 O09 的 $+5$ 与约 $-0.464358$ 在原响应下精确同点。两态在实际可见联合输入上同律时，原 $[4,6]$ 窄窗的严格成功率最多 31.73%。只知原两前矩时，独立对称的连续误差律给原度量下两档最坏严格成功率均为零。P10 对任意正定二次度量还有窗外精确根的零界，P20 对该更宽度量类的上界为 2.213623%。原停止计数示例在固定共同预算时两根的计数核相同。 [原计数条件与独立矩见证](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/o09/README.md)

原主整数注入 40 档有 4 可达和 36 排除，补充半整数 40 档有 13 可达和 27 排除，三核实测及对照登记 25 条。研究全套仍未通过。 [中文图文报告、作者稿及源码](../../raw/writing/pado/20261201-research/response-profile-study/pado-marginal-belt-20261213/README.md)
