---
type: source
title: "单点 P–ADO 的取向分段校准与曲率损失"
title_original: "Confidence sets from a design-only partition of the P–ADO orientation curve"
aliases: [PADO calibrated subarcs 20261217]
created: 2026-12-17
updated: 2026-12-17
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Orientation subarcs, 2026-12-17"
year: 2026
citation_key: PADOPieces20261217
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/manifest-final.json"
raw_sha256: "e07ee96448a2c63dc728961bda173c0819d57eb8d8440d2f4b04fc9bfde085f0"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-transfer-20261217-source, pado-reading-20261217-source, pado-mean-20261216-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, alignment, confidence, mixing-ratio]
---

# 弯曲取向轨迹的分段反演

## Bibliographic Record

[补充报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/report.pdf) · [完整计算包](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/calculation.zip) · [622 项区间与份额](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/ledger.csv) · [单点程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/certified.py)

## Scope and Reading Depth

承接 [[pado-transfer-20261217-source]] 的单段端点补偿、[[pado-mean-20261216-source]] 的原输入及 [[pado-reading-20261217-source]] 的物理判读。实验对照沿用 [[biswas-2026-o6-like-80se-polarization-mixing]] 补充资料表 I、[[lv-2022-evidence-against-wobbling-135pr]] 表 1 和 [[guo-2022-low-spin-wobbling-187au]] 图 3 及补充资料。只处理原两量及给定标准误。新组为独立模拟参数，未对观测中心重复加噪。旧 0.10 和 20% 的宽度标准仅作比较。

## Summary

若候选幅比的全取向弦长或横向跨度不满足整段校准条件，则允许用理论响应将其划成若干子弧。角组、自旋和误差决定切点，测量中心不参与选择。每个子弧用原证明控制该段取向，跨弧取并。原整段已适用时不更换。仅缩短原圆投影段的外端，保留所有拟合中心和原有分支间隙。相应结论适用于正分母、独立高斯工作误差与轴对称离散高斯布居。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PC-1 | 原 464 项有 90 项比整段法缩短。定号维持 316，主导多极从 222 增到 224。宽度比较从 70 到 73，原 80 仍为 21。 | model-result | paired original inputs | [原始结果](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/plan8192.json) · [计数](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/counts.json) |
| PC-2 | 5 到 4、26 度低误差的负五中心，幅比段由 [−8.487,−1.395] 收至 [−6.986,−2.496]，E2 份额约 86.2% 至 98.0%。高误差档仍容许 M1 占优。 | model-result | fixed input | [报告第 1、3 页](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/report.pdf) |
| PC-3 | 实测 14 条中有硒 1678.7 和 1294.0 两条缩短，约为 [0.1203,0.6423] 和 [0.3202,0.7621]。三核定号及主导判断保持。 | model-result | nominal only | [完整表](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/ledger.json) · [报告第 3 页](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/report.pdf#page=3) |
| PC-4 | 冻结后另取 144 个中心，均恢复生成根。共分母 12/72 和非共分母 10/72 缩短。原宽度标尺仍 10/144。 | model-result | separate designs | [冻结](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/sealed.json) · [独立组](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/confirmation.json) |
| PC-5 | 对 490715 个实际删除格作 589724 次取向段核验，其中 95753 格细分。带端点保护的最终结果与冻结表在 1e−12 内一致，审稿核过 610 个历史精确根包围。 | mathematical-result | integer verification and independent replay | [整数复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/checked.json) · [入口回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/production.json) · [审稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/reviewer.log) |

## Competing Interpretations and Limitations

原专用法在原宽度比较中仍有 104/464 项合格，在定号与多极方面有 329、230 项。不能以分段法的区间在部分点上变短为由事后择短。分段提升在独立组只体现为 22 个范围缩短。H096 能判 E2 占优但仍为异号支，H102 能判 M1 占优但仍跨零。真实符合门与纯线控制的限制沿用上游。

独立审稿确认分段取并的覆盖结构，同时发现原删格使用浮点倒数格边，首个内部边界与精确值相差约 2.1 乘十的负十五次方。补入有向端点和整数核验时，开窗曾把两个闭端点作为孤点补回，现按已证实闭格裁剪，再保留原区间内其余点的闭包。短弦回折也允许触发分段，实际删格中此类为零。未决根保持外包。数学证明不构成对所有任意精度浮点路径的形式验证。

## Extracted Pages

[分段选择](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/planar.py) · [独立复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/certify_pieces.py) · [早期端点回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/open-edge-replay.json) · [说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-pieces-20261217/README.md)
