---
type: source
title: "⁸⁰Se 783.5 keV 的门保留率、分母与原图核验"
title_original: "Gate retention and denominator provenance for the 80Se 783.5 keV P–ADO point"
aliases: [Se gate survival, Se pair denominator, Se Kr polarization replay]
created: 2026-12-13
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: public-source-retrieval-audit
reading_depth: read
canonical_source: "Biswas 2026 main and supplement, Rajbanshi 2025 and Rahaman 2026, BrIcc"
year: 2026
citation_key: PADOSeGateRetention20261213
raw_file: "raw/papers/gpt/query/20261213-pado-se-gate-retention/manifest.json"
raw_sha256: "7e343ec1b4cd7b9259b0ea0efc683ac69f8fcc0fda8086c44575041b4a9156e8"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [biswas-2026-o6-like-80se-polarization-mixing, pado-se-original-sort-audit-20261212-source, pado-se-ordered-gate-trace-20261211-source]
tags: [pado, se80, count-provenance, coincidence-response]
---

# ⁸⁰Se 783.5 keV 的门保留率、分母与原图核验

## Scope and Reading Depth

核对原图、角分布比与偏振的分母定义，并比较共同母样本的候选门保留率。

## Summary

原刊的角分布比使用近臂符合强度，偏振使用 90° 康普顿散射计数的校准不对称。共同有效分母属于候选模型，要靠原选门和逐对权重核验。干净、逐窗配对且等保留的共同母样本要求末端门至少约占一半。三门标量产额 $(0.100,0.897,0.003)$ 则要求某个先发门的有效保留率至少为末端门的 8.989 倍。 [图文和复算](../../raw/papers/gpt/query/20261213-pado-se-gate-retention/README.md)

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SGR-1 | 刊补式 (2) 的近臂为 90° 符合峰，式 (3) 的偏振分母为 $a(E)N_\perp+N_\parallel$。该行原两项值及标称角组见原表，逐线是否共用窗口和有效权仍未核定。 | direct-report and evidence boundary | original methods and Table I | [分母定位](../../raw/papers/gpt/query/20261213-pado-se-gate-retention/README.md#原表两个分母的含义) |
| SGR-2 | 665.8 keV 是目标后唯一末端支。1045.2 与 1177.1 keV 的清洁先发路径互斥。按 BrIccFO $\alpha_{\mathrm{tot}}=0.001192(17)$，等保留时三门中末端份额至少约 49.970%。固定候选比例要求先发相对末端保留率至少 8.98928，理论系数邻点及孔模型产生约 8.98912–8.98945 的灵敏度范围。 | direct-report and task-inference | original cascade and conversion, algebraic necessary condition | [级联与原系数](../../raw/papers/gpt/query/20261213-pado-se-gate-retention/results.json) |
| SGR-3 | 两份 Se 图的 1045.2/1177.1 填充矢量箭宽比约 16.5，固定系数比为 299。1045.2/793.5 的同初态箭宽比约 3.67，表 I Br 比约 1.294，阻止将箭宽按一套尺度转成入角前强度。 | task-inference | direct vector extraction and original table | [Fig. 1(a) 及表 I 对照](../../raw/papers/gpt/query/20261213-pado-se-gate-retention/README.md#原图与同次-kr-可核的量) |
| SGR-4 | 同谱系 Kr 原图所读 1044.2 keV 的 $A$ 为 0.0664–0.0684，采用 Rahaman 同装置的 $a(E)$。原表为 $0.09(1)$。图读垂直/平行比需另变约 4.44%–4.86% 才能复现表中心。该区间来自已声明信号及旁带读法。 | task-inference | archived vector traces and reported table | [图、表、积分和校准](../../raw/papers/gpt/query/20261213-pado-se-gate-retention/README.md#原图与同次-kr-可核的量) |

## Competing Interpretations and Limitations

共同标量权能吸收显式门归一、能窗保留及效率修正，方向等权本身不限制该标量。去重或不同母样本引入另外的响应。原型三门产额盒若要用于原测量，须从原分选核其三窗标量保留比、两类观测共同角权和联合误差。同谱系 Kr 图检验比较的是读图与表项的转用。SCOAP³ 终版和刊补未给该线逐对净峰，出版社预稿 PDF 的访问未取得正文。 [本地原件和获取边界](../../raw/papers/gpt/query/20261213-pado-se-gate-retention/manifest.json)

## Bibliographic Record

Biswas 等，*Physics Letters B* **881**, 140929，DOI `10.1016/j.physletb.2026.140929`，主文 PDF 第 2–4、7 页及刊补第 3–4、13、16 页。Rajbanshi 2025 Kr 刊补 PDF 第 10、13 页。Rahaman 2026 `014309-3`、`014309-4`。BrIccFO `Z=34, E2, 665.8 keV`，`Tot` 表及其邻能点/No Hole 变体。

## Extracted Pages

图谱和计数口径见 Bibliographic Record，各候选的复算位置列在 Key Results。
