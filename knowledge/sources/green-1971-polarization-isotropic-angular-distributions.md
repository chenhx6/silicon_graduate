---
type: source
aliases: ["Green Robertson Sheppard 1971 isotropic gamma polarization"]
tags: [gamma-ray-polarization, angular-distribution, mixing-ratio]
title: "Linear polarization measurements on isotropic gamma-ray angular distributions"
title_original: "Linear polarization measurements on isotropic gamma-ray angular distributions"
created: "2026-11-27"
updated: "2026-12-28"
status: "ai-draft"
review_status: "unreviewed"
source_type: "journal-article-theory"
reading_depth: "read"
year: 1971
journal: "Nuclear Instruments and Methods"
volume: "92"
pages: "329–331"
doi: "10.1016/0029-554X(71)90405-8"
canonical_source: "https://doi.org/10.1016/0029-554X(71)90405-8"
raw_file: "raw/papers/gpt/query/20261119-polarization-delta-collection/10.1016_0029-554x_71_90405-8.pdf"
raw_sha256: "10121d02c46e6b7a56d6d5ef3c2a9535c9f5088a633e0040325b1a50e7e43642"
archive_required: true
authors: ["P.W. Green", "B.C. Robertson", "D.M. Sheppard"]
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "原件或来源页的题名与出版标识相符。作者表和卷页按 Crossref DOI 记录补齐。"
citation_key: "green_1971_linear-polarization-isotropic"
---

# Linear polarization measurements on isotropic gamma-ray angular distributions

## Bibliographic Record

P. W. Green, B. C. Robertson and D. M. Sheppard. Nuclear Instruments and Methods 92 (1971), 329–331. DOI 10.1016/0029-554X(71)90405-8.

## Summary

存在母态取向时，强度角分布的系数可以因混合抵消而为零，线偏振系数仍可能有限。

## Extracted Pages

North-Holland 刊版扫描，PDF 1–3（印 329–331），含 Eqs. (1)–(5)、Table 1、Fig. 1 和参考文献。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| GREEN1971-1 | 相邻多极的强度系数和线偏振系数由不同的跃迁角动量因子控制，a₂=0 的混合比一般不同时令 a′₂=0。 | model-method | direct-original | PDF 1–2, Eqs. (1)–(5) | true |
| GREEN1971-2 | 同宇称 $3/2\to3/2$ 在表列混合比 $+0.258$ 与纯 E2 极限均有 $a_2=a_4=0$，$P(90^\circ)$ 分别为 $-0.750$ 和 0。原表统一取 $B_2=B_4=1$ 做系数检验，此例的秩四由自旋限制消失。 | model-result | direct-original | PDF 2 (printed 330), Table 1 and note | true |
| GREEN1971-3 | 表 1 右半表连续两列的表头都印为 $a'_2$。由左半表表头、表注、式 (4)–(5) 和逐行数值核对，右半表最后三个数值列依次按 $a'_2,a'_4,P(90^\circ)$ 读取。 | table-reading | original-and-algebraic-check | 第 329–330 页式 (4)–(5)、表 1 两半表头及脚注 | true |

## Scope and Reading Depth

已核第 329 页式 (1)–(4)、第 330 页式 (5) 和表 1。2026-12-28 对表中 $\lvert I_i-I_f\rvert\le1$ 的偶极与四极算例重新计算。表中 $\lvert I_i-I_f\rvert=2$ 的 E2+M3 算例涉及更高多极。

### 2026-12-28 表 1 的相位和末位检验

第 329 页式 (4) 定义电场在反应面内的强度减去垂直分量，再除以二者之和。表 1 的 $\delta$ 沿用 Rose–Brink 约定，[[gamma-ray-linear-polarization]] 采用相反号的发射混合比。对 $3/2\to3/2$，原表的 $+0.258$ 在发射约定下对应 $-1/\sqrt{15}$，给出 $a'_2=-1/4$ 和 $P(90^\circ)=-3/4$。原表的正号与讲义的负号表示同一物理解。

复算采用 $a_2=0$ 的精确根或纯端点，计算 $P(90^\circ)=(3a'_2-15a'_4/2)/(1+3a_4/8)$。表中 49 个偏振值全部在三位小数的半末位内，最大绝对差为 $0.000480$。另有两格中间系数超出半末位。$2\to3$ 小模解的 $a_4$ 算得 $0.000663$，原表为 $0.000$。$17/2\to19/2$ 小模解的 $a'_2$ 算得 $0.12649995$，原表为 $0.127$。这些差异的成因尚未确定。输入和对照见 [[multipolelm-illustrated-20261227]] 附录中的 Green 表 1 复算及其核验记录。

## Competing Interpretations and Limitations

文中的偏振符号使用同宇称跃迁的约定。算例假设母态取向并限制高阶强度项；等布居及低自旋不具同样的选支信息。该文为理论计算。另存的一页节录与刊版 PDF 第 1 页文字一致。

## Agent Self-Audit Triage

- P1：转用原测量或模拟值时保留版本、取向、几何、支路和实验依赖等适用条件。
