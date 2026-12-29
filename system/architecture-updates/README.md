---
type: system-architecture-index
graph-excluded: true
status: active
updated: 2026-12-29
---

# Major architecture releases

当前发布为 [硅基研究生 V3.2 · 开放式科研探索](2026-12-29-open-ended-research.md)。从 [`$research-go`](../../.agents/skills/research-go/SKILL.md) 启动，授权与停止条件查[自治研究工作流](../workflows/autonomous-research.md)。历史记录说明当时的设计与验收，现行权限、数据边界和科研证据规则以对应工作流为准。

This directory records only major changes to the Wiki's operating model. Routine
ingest, page edits, lint fixes, and review events remain in the normal log and
Git history.

| Date | Release | System effect | Detailed record | Git reference |
| --- | --- | --- | --- | --- |
| 2026-12-29 | 硅基研究生 V3.2 · 开放式科研探索 | 统一研究入口、证据回查、在途恢复、版本元数据与发布验收 | [正式架构记录](2026-12-29-open-ended-research.md#v32) · [验收](../../outputs/system-audit-2026-12-29-open-ended-research-v3.2.md) | `continuous-research-learning-v3.2` |
| 2026-12-29 | V3.1 | 轮次工具、可恢复记录、专业能力索引与研究方向 | [轮次与专业路由](2026-12-29-open-ended-research.md#v31) | `b4aed54a` · `ddaeacbb` · `d4266707` |
| 2026-12-29 | V3.0 | `$research-go` 一键启动与基于认识变化的科研收敛 | [统一入口](2026-12-29-open-ended-research.md#v30) | `9d36b90c` |
| 2026-08-06 | Counter-evidence learning | Expected companion observables, conditional contradictions, and gate/response sensitivity checks across research workflows | [Architecture record](2026-08-06-counter-evidence-learning.md) | `edab8fa6` |
| 2026-07-28 | Continuous Research-Learning v2（硅基研究生 V2） | Default L2 ingestion, topic-investigation L3, manually started reproducible L4, weekly self-test governance, and validated `131Ce` pilot | [Architecture record](2026-07-l3-autonomy-l4-foundation.md) | `continuous-research-learning-v2` |
| 2026-07-15 | Continuous Research-Learning v1（硅基研究生） | Human-in-the-loop research learning with traceable evidence, analytical reconstruction, controlled provisional reasoning, and Human review | [Architecture record](2026-07-continuous-research-learning-upgrade.md) | `continuous-research-learning-v1` |
| 2026-07-01 | Evidence Wiki v0（证据型研究 Wiki 原型） | Traceable source ingestion, structured knowledge pages, claim locators, review metadata, QMD retrieval, and Git-governed knowledge maintenance | [Previous system](2026-07-continuous-research-learning-upgrade.md#previous-behavior) | `803a19d6a92546475c6a7ab18386b8e1bcb4b45c` |
