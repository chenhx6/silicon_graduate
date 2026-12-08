---
type: source
title: "P–ADO 反号同点的共享泊松计数界"
title_original: "Pinned split alternatives in the original P–ADO synthetic coincidence family"
aliases: [PADO shared-count bound, O09 Poisson split control]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "P–ADO original O09 synthetic split follow-up"
year: 2026
citation_key: PADOSplitControl20261209
raw_file: "raw/writing/pado/20261201-research/count-law-extension/manifest.json"
raw_sha256: "0899d723a97d149f1bb7f809418e9d27b2d77ce2ffe979017bb7db2ea26f7857"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-signed-tails-20261209-source, pado-frontier-20261208-source]
tags: [pado, coincidence-response, identifiability, poisson]
---

# P–ADO 反号同点的共享泊松计数界

## Summary

已封存的 O09 合成计数允许相同的观测均值与边缘率，但给不同混合比分支不同的共享比例。即使给推断器四个计数，先前两组指定比例也无法把两态等权平均符号正确率提高到 68.27%。这为分支依赖计数作为信息来源的可达性增加一项独立检查。

## Bibliographic Record

2026 年 12 月 9 日，O09 两档原一阶误差的指定合成泊松分流。基线来自已归档的 `frontier/identifiability/results.json`，令两支的每项边缘率固定；一支比例 $(0.1,0.9)$，另一支 $(0.9,0.1)$。

## Scope and Reading Depth

核对名义正负同点、完整四项原合成计数、泊松分流后的公共分母计数与差计数。实际实验的协方差、校准、本底和逐线事例结构仍须原件，当前只检验已存分流控制。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PCP-1 | 保留两支独立分母泊松率的较小者作为公共噪声，解除对双偏振计数的条件后，耦合的剩余分母计数差为两个独立、等率泊松变量之差。其绝对矩可由相邻泊松质量和包围。 | model-result | direct | 归档 README；`pinned-splits.py` 的 `cert` 与 `absolute_skellam_equal` |
| PCP-2 | 使用完整四项计数、两态等权的正确率上界，P10 为 67.4632%，P20 为 56.9761%。任何只读取两个确定性计数比的规则也受此界。 | model-result | direct | `pinned-splits.json` 各档 `equal_prior_full_count_classification_upper`，向上舍入 |

## Competing Interpretations and Limitations

该两态判别精度是分支问题的附加验证，与混合比约 68.27% 的一维覆盖分别解释。共享比例取先前指定值，全档任意比例的较宽界见 [[pado-signed-tails-20261209-source]]。原两项误差是合成计数的一阶目标。无充分来源把这一计数模型推广到真实三核联合采样律。

## Extracted Pages

[推导和回放](../../raw/writing/pado/20261201-research/count-law-extension/README.md) · [概率证书](../../raw/writing/pado/20261201-research/count-law-extension/pinned-splits.json)
