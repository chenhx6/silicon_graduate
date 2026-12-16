---
type: source
title: "单点 P–ADO 的原印刷精度、门保留率与定量极限"
title_original: "Rounded single-point P–ADO inference, gate retention and strict precision bounds"
aliases: [PADO rounded full mean bin, PADO gate yield precision, Se cascade closure, N09 precision bound]
created: 2026-12-13
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "PADO original input robustness package, 2026-12-13"
year: 2026
citation_key: PADOSinglePointRobustness20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-single-point-robustness-20261213/manifest.json"
raw_sha256: "ec8ec13da51fc9c8e1d0cd1d89e9f37612f9b32bfe005db49b0898386bfa307e"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-fixed-sort-precision-20261213-source, pado-se-gate-retention-20261213-source, pado-mixed-response-20261213-source, schafer-stark-2009-optimal-expected-confidence-size]
tags: [pado, mixing-ratio, confidence-coverage, se80, pr135, au187]
---

# 单点 P–ADO 的原印刷精度、门保留率与定量极限

## Bibliographic Record

PADO original input robustness package, 2026-12-13。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-point-robustness-20261213/manifest.json)，共 131 项。

## Scope and Reading Depth

核对原读数、产额盒、角对计数与优化界，条件模型沿用原分析设置。

## Summary

对原 ⁸⁰Se 783.5 keV 三门共分母候选，已有带产额和相关不确定度的原精度证明。按原两位小数读数、窄产额盒、原误差及 $\lvert\rho\rvert\le1/128$，整个印刷真均值格内所有态达严格成功至少 68.40017%，全参数域覆盖至少 68.29000%。另一清洁等保留模型及先发偏保留模型各有一个原点精确根，分别约 $-1.9975165$、$-1.58$。原全套严格验收仍未达成。 [图文研究报告与中文作者稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-point-robustness-20261213/README.md)

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PSR-1 | 原等权三门的窄产额盒 \(w_{665}\in[0.095,0.105]\)、\(w_{1177}\in[0.0027,0.0033]\) 按 \(\lvert\rho\rvert\le1/32\) 的确定性表，在原点报约 \([-1.781733,-1.393689]\)。覆盖和原真均值每个生成态的严格重复至少为 68.32003%、70.46547%。 | model-result | directed closed domains and fixed rounded rule | [窄盒有向证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-point-robustness-20261213/yield-family/shape05-rho32-integer-cert.json) |
| PSR-2 | 同一窄产额盒按 \(\lvert\rho\rvert\le1/128\) 的新表，在原点报 \([-1.790320,-1.383826]\) 且全域覆盖至少 68.29000%。每个真均值在完整印刷格内的物理态，严格复测至少 68.40017%。部分其它观测格使用独立抽签。拟合保留核验遍历所有相容未舍入点。 | model-result | directed fit, probability integrals and whole-bin truth envelope | [原格证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-point-robustness-20261213/yield-family/shape05-fullbin-refined.json) |
| PSR-3 | 等有效保留且非负侧馈闭合时，原点所有精确幅比在 \([-2.002,-1.993]\)。等保留的正馈入见证给约 \(-1.9975165\)，先发窗保留为末端的 16 倍时有另一闭合见证 \(-1.58\)。各在对手 20% 窗外，在共同加性误差下要求覆盖两响应时，各态严格成功至多 31.73%。取两响应报告并集可在原点保守报 \([-2.32,-1.35]\)。同一等保留响应也有 \(-1.59\) 的窗外态进入原误差矩形。 | model-result | interval contraction, rational polygon feasibility, independent helicity replay | [物理假设、区间和独立复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-point-robustness-20261213/yield-family/README.md#等保留与布居闭合) |
| PSR-4 | 冻结 O09 的同律仍立。在规定的分臂计数模型中，最多两种不同非零填充权且前两矩相同可使计数全律相同。增至三种非零权可破等律，此模型类的 O09/O10 严格重复仍至多 38.23%/37.73%。 | model-result | compound-count identity, directed TV and Fourier readback | [原角计数复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-point-robustness-20261213/o09-counts/README.md) |
| PSR-5 | 原 \(26^\circ/90^\circ\) N09 P10 有唯一精确根 \(+5\)。共用读数原误差的严格重复在原每侧 1 的半宽下至多 58.68430%，半宽 1.35 时至多 68.13872%，半宽 1.4375 的确定性规则全域覆盖和严格重复至少为 68.3100%、68.9518%。 | model-result | finite-sample dual upper and constructive directed lower | [优化定理与证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-point-robustness-20261213/n09-precision/README.md) |
| PSR-6 | Au 376.7 两个指定掩码的完整环块交叉比为 4.57–4.62 和 8.18–8.22；因式分解要求精确为 1。Au 462.01 在一个可分离互易响应中仍有双号，指定污染、增益和效率比可另排非负根，原图控制转用未区分两响应。 | model-result | archived gate masks and full orientation prefix checks | [效率及原图](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-point-robustness-20261213/au-efficiency/README.md) |
| PSR-7 | 清洁等角权并保留同一布居闭合，两先发窗相对末端窗的保留比至多 3.1 时，原点精确幅比包在 $[-2.10,-1.60]$。上限为 3.4 时，$\delta=-1.5979$ 的正馈入见证与等保留根互为窗外同点。采用原独立高斯误差时，允许 1.25 倍保留已有窗外竞争态，等保留原点态的严格成功至多 65.89968%。 | model-result | directed parameter enclosure, positive feeding witnesses and Gaussian power bound | [相对保留率界](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-point-robustness-20261213/yield-family/README.md#相对保留率的验收线) |

## Competing Interpretations and Limitations

表的全域覆盖与给定真均值窗的严格窄报是两项结论。候选表用原公布值作设计参考，其误差保证适用于表冻结后的抽样律。用同次两数自适应选择模型或表需要对整体选择过程校准。数值拟合外包合并了相容的全部全局中心。原 Se 角比、偏振分选权及联合误差未核，三门等权的逐窗标量保留比也须有原记录。原题仍只使用目标两量。原整数 40 档为四可达、三十六排除，补充半整数 40 档为十三可达、二十七排除，三核逐行台账 25 条。 [独立审稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-single-point-robustness-20261213/peer-review/review.md)

## Extracted Pages

窄盒、原格、原角计数和优化证书分别见 Key Results 的文件定位。
