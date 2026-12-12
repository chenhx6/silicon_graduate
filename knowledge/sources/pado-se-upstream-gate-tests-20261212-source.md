---
type: source
title: "Se 783.5 keV 的两个上游门与候选响应合并反演"
title_original: "Upstream feeder gate tests and response-union confidence sets for 80Se at 783.5 keV"
aliases: [Se783 1045 upstream E2, Se783 1177 angular bound, Se two-gate confidence union]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se 783.5 original-angle upstream feeder gate audit, 2026-12-12"
year: 2026
citation_key: PADOSeUpstreamGates20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/manifest.json"
raw_sha256: "23d7ab91f3f08c33f030bd7159bf08b79964b91e2c201ce6a6a2f55e685cdc0f"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-common-calibration-aliases-20261212-source, pado-se-original-sort-audit-20261212-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, se80, detector-response, gate-provenance]
---

# Se 783.5 keV 的两个上游门与候选响应合并反演

## Summary

用原目标两量、原误差、原 \(90^\circ\) 偏振和 \(157^\circ/90^\circ\) 角比，分别核证两条清洁上游纯 E2 门。1045.2 等臂候选可给窄幅比，1177.1 纯门在所证角权和增益下不相容。合并 1045.2 和 665.8 的候选响应后给出覆盖校准的有限有号集合，跨响应的精确同点排除统一的原严格精度。

## Bibliographic Record

Biswas 等 Phys. Lett. B **881**, 140929 (2026)，刊补 PDF 第 16 页表 I 的 783.5、1045.2、1177.1 keV 三行。1045.2 的近邻核对沿同次采集 Rahaman 等 \(^{82}\)Kr 表 II 的 1044.2、776.6 keV 谱系。候选实际门仍由 [[pado-se-original-sort-audit-20261212-source]] 的直接资料约束。

## Scope and Reading Depth

1045.2 正证以同近臂权、40/33 有序对内等臂平均和单位相对归一为条件，遍历全母态高斯宽度，未选门的目标高斯边缘不额外指定。1177.1 的角比解析只用门阶数、近臂开角及分臂归一。合并规则覆盖明确的上游固定类和下游固定四真窗类。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SUG-1 | 在 1045.2 keV 清洁上游等臂候选中，原点的唯一中心为 \(-1.59663456\)。连续原点区间 \([-1.896000000,-1.292673092]\)。零相关覆盖、严格重复至少 69.59429%、72.98379%，连续 \(\lvert\rho\rvert\le1/64\) 的相应下界为 68.81299%、72.20249%。完整两位小数格在独立工作律下也通过，区间 \([-1.824000000,-1.352673092]\)。 | conditional-model-result | continuous-and-rounded-directed-replay | [上游证书](../../raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/gate1045/derivation.md) |
| SUG-2 | 保持相同槽位，改用原始求和归一给唯一中心 \(-1.43613090\)。该模型的圆盘可含窗外幅比 \(-1.7433\)。1045.2 与已有下游固定候选 \(-2.0746324\) 产生同一原点，两个真值各自在对方 20% 窗外，目标共同误差律下各态严格重复至多 31.73%。 | conditional-model-result | exact-root-certificate-and-equal-law | [归一和下游比较](../../raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/gate1045/certificate.json) |
| SUG-3 | 1177.1 清洁 \(0^+\to2^+\) 上游门在单位臂间增益及近臂 \(\cos^2\psi\le0.617\) 时，任意分臂正归一权均有 \(R_{\mathrm{ADO}}>0.63\)。原 \(0.46(3)\) 的高斯边缘单尾概率上界为 \(7.50\times10^{-9}\)。 | conditional-model-result | analytic-helicity-and-rational-quadratic-positivity | [解析门检验](../../raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/README.md#11771-kev-上游门) |
| SUG-4 | 1045.2 等臂与 665.8 下游 60 倍固定四真窗候选的两表并集只读原两量。各态 \(\lvert\rho\rvert\le1/64\) 时覆盖至少 68.27218689%，原点合并集合为 \([-2.420399,-1.292673092]\)。 | conditional-model-result | exact-table-union-and-inherited-coverage | [共用规则](../../raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/combined.json) |

## Competing Interpretations and Limitations

1045.2 真实能窗、净峰状态与响应尺度仍缺。同批 1044.2 keV Kr 近线为原分选核对线索。1177.1 的排除适用于纯门或有对应成分条件的混合门。两表并集限于声明的两族，其他门、宽响应族或未固定下游纯控真窗的情况仍须单独核证。原双几何主 40 档继续为 4/36。

## Extracted Pages

[两条上游门、同点比较及复算](../../raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/README.md)
