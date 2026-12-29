---
type: system-workflow
graph-excluded: true
operation: research-archive
updated: 2026-12-29
---

# 研究材料留档

获取前先按 [local-literature-archive](local-literature-archive.md) 查已有原件与实际版本；
同哈希原件优先复用，不因重新发现而复制或覆盖。取得材料并完成归档核验后刷新本地
目录；目录命中不替代本页的 manifest/哈希检查，也不表示已读。历史 54 项可恢复材料
与独立手稿版本缺口的修复依据见该工作流，仅在授权迁移中逐项执行并验证。

本规则适用于研究使用的论文、学位论文、外部笔记、报告、图片、网页快照、
数据、补充材料和参考代码。原始材料保存在 `raw/`，可复用的研究认识写入
`knowledge/`，过程回执放在 `outputs/`。现有用户资料使用原路径；新获取的材料
按 `system/path-contract.md` 的类型目录归档。图片及其配套网页快照使用
`raw/figures/gpt/learning-daily/<date>-<topic>/`。

每个研究单元先建立所用材料清单，实际获取的字节在本地归档。单文件来源页须填写
`raw_file`、`raw_sha256`、`archive_required: true`。多文件材料用
`manifest.json` 登记，每条包含仓库相对 `raw/` 路径、64 位 SHA-256、原始 URL
或本地来源说明；清单顶层包含带时区的实际 `retrieved_at`。有文件大小时同时登记。
来源页指向清单，并保留逐文件 locator、阅读范围和未取得全文的限制。只获得摘要、
元数据或访问失败页时，归档实际获得的内容并标明其身份，不冒充全文。
来源页同样记录清单本身的 `raw_sha256`，文件内容和清单身份分别核验。

同一路径的研究输入发生修订时，旧清单保留原哈希与大小。已有可核验的历史快照时，
在 [输入版本登记](../archives/input-versions.json) 中记录原路径、现行哈希及旧哈希对应的
`raw/` 快照。归档检查先确认现行文件，再按旧清单逐字节核对快照。路径越界、原件缺失、
现行版本未登记或快照校验失败都会阻止通过。P–ADO 的两版题设见
[[pado-domain-20261214-source]] 的历史输入定位。
对已核实的旧清单成员，版本表还支持两种有据可查的定位方式。原路径已经迁移时，`relocated_to` 必须指向仓库内 `raw/` 下的同字节文件，`current_sha256` 与旧清单哈希一致。旧路径仍有文件时直接核对该路径。对于仅追加内容的 Markdown，`prefix_bytes` 以原哈希为键记录原长度，必须同时核实现行文件完整哈希、前缀长度、前缀哈希与旧清单大小。示例见 [[pado-rmi-20261219-source]] 和 [[pado-45-injection-20261226-source]]。原清单和各版原件始终保留，任何未经核验的缺件或内容变化继续报错。

其它 `*_file`/`*_sha256` 配套材料也验证；`library_file` 是原 Zotero 库的外部
书目指针，`actual_body_file`、`public_staging_file` 和 `staging_file` 是已有页面的
历史暂存记录，均不作为已归档凭证
或访问外部目录的授权；有效原件由 `raw_file` 校验。

获准摄入时合并本轮变更的原件、清单及来源页，执行 `python3 system/scripts/wiki_refresh.py reconcile --maintain-bib -- PATH ...`。只登记待办时用 `notify PATH ...`。见[查询流程](query.md)。

## 回答中的外部来源自动留档

回答、投稿核查、论文写作或证据复核遇到本库尚未收录、但对当前判断有实质帮助的
外部文献时，Codex 可以按合法可访问路径主动获取原文。用户约定的
开放探索、普通问答、投稿核查和论文写作所获论文的落点为
`raw/papers/gpt/query/YYYYMMDD-<topic>/`。已完成学习计划的
`raw/papers/gpt/learning-daily/YYYYMMDD-DAYn-topic/` 和
`YYYYMMDD-PREPLAN-topic/` 仅保留为既有原件路径，不作为新查询的默认落点。不允许把浏览器缓存、外部 Downloads 或 URL-only 记录
当作归档原件。

这类按需获取的 manifest 除常规 `archive_type`、`retrieved_at`、`files` 外，宜登记：

```json
{
  "acquisition_context": "query|submission-review|paper-writing|evidence-check",
  "learning_candidate": true,
  "learning_topic": "<future study topic>",
  "collection_reason": "<why this source should be retained>"
}
```

`learning_candidate: true` 表示来源进入未来专题学习候选池，不表示已经读完、已经写入
`knowledge/` 或已经完成人工审核。候选达到有意义的主题规模后，再组织批量学习，逐篇
建立 source 页、核对 locator、区分实验事实与作者解释，并把可复用认识写回
`knowledge/`。单次回答只需使用来源时，可以先完成原件和 manifest 归档，避免把未经
阅读的摘要机械写入知识层。

新产生的分析笔记仍按路径契约写入 `knowledge/`；不把 AI 总结复制到 `raw/`
冒充原始材料。用户提供的未发表数据和个人文档保持本地，留档授权不扩大为公开
发布授权。移动 raw 需要用户对指定范围明确授权，并保留路径映射与哈希。

### 维护源码与历史计算的代码依赖

正常开发的程序由 Git 管理版本，不把可编辑的工作源码误作不可变实验原件。历史计算清单应登记当时实际使用的固定代码快照；工作源码升级不要求回退，也不能把清单中的旧预期哈希改成当前哈希。迁移已有引用时，先保留原清单字节，再从可核验的原版本或发布包恢复精确字节；验证原大小和 SHA-256 后，只将条目路径改为固定快照，保留原工作路径、恢复来源及迁移记录。不能恢复原字节时仍如实保留版本缺口，不放宽归档门。PDM 的维护源码发布范围与本地证据范围见路径契约和 `.gitignore`。

日常发布用 `python3 system/scripts/wiki_automation_preflight.py --staged --lint`。涉及 Git 忽略的清单时，改用 `--lint -- PATH ...`，同时列出本次变更文件及清单。预检会沿来源页验证原件、附件和清单成员，复用同批已核对的原件哈希。缺档、错哈希、空清单和路径越界会阻止发布。

单独排查材料时运行 `python3 system/scripts/wiki_archive_gate.py check -- knowledge/sources/example.md raw/papers/example/manifest.json`。`--staged` 只选暂存区，`--changed` 包括 Git 可见的暂存、未暂存及未跟踪来源和清单。两种模式均须注意忽略文件的归属。生命周期检查支持显式传入任务路径。

`archive_required: true` 登记长期留档责任。本轮涉及该来源时验证直接依赖。明确全库审计才运行 `wiki_archive_gate.py check --full`，核对全部来源页及其附件、六类 `gpt/learning-daily/` 目录和这些类别及专著的 `gpt/query/` 清单。后者包括尚未建立来源页的候选材料。历史缺口单列恢复队列，原始哈希保留。

旧下载器的 `results`/`sources` 回执与逐文件归档清单是不同格式。自动发现会把可识别
的旧回执列入 `legacy_receipts_not_archive_validated`，不把其视为已通过归档核验；
若来源页直接指向这些回执，仍须按归档清单要求验证。新清单使用 `archive_type: research-archive-v1` 和 `files` 数组。早期 v1 的 `entries` 数组按同样的路径、来源、时间、大小和哈希规则核对。旧 `records` 或 `items` 格式的获取记录，须经同目录下的 `archive-v1/manifest.json` 以原路径和哈希收录，才在自动发现时单列为回执。正式清单及其每个成员仍须通过核验，显式指定或由来源页绑定的清单始终逐项检查。
