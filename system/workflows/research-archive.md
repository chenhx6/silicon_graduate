---
type: system-workflow
graph-excluded: true
operation: research-archive
updated: 2026-11-15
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
其它 `*_file`/`*_sha256` 配套材料也验证；`library_file` 是原 Zotero 库的外部
书目指针，`actual_body_file`、`public_staging_file` 和 `staging_file` 是已有页面的
历史暂存记录，均不作为已归档凭证
或访问外部目录的授权；有效原件由 `raw_file` 校验。

材料和清单核验后，向 `python3 system/scripts/wiki_refresh.py notify` 传入实际变更的
仓库相对路径。Python 写入方可调用 `wiki_refresh.notify(root, paths)`。原件、清单和
来源页分别通知。后续对账、检索和书目授权见[统一查询流程](query.md)。

## 回答中的外部来源自动留档

回答、投稿核查、论文写作或证据复核遇到本库尚未收录、但对当前判断有实质帮助的
外部文献时，Codex 可以按合法可访问路径主动获取原文。用户约定的
普通问答、投稿核查和论文写作来源的 canonical 落点为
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

确定性检查：

```bash
python3 system/scripts/wiki_archive_gate.py check --root . --changed
python3 system/scripts/wiki_archive_gate.py check --root . -- knowledge/sources/example.md raw/figures/gpt/learning-daily/example/manifest.json
python3 system/scripts/wiki_archive_gate.py check --root . --full
```

`--changed` 检查所有已暂存、未暂存和未跟踪的来源页、当前清单，以及已设置
`archive_required: true` 的来源。它还复核六类 `gpt/learning-daily/` 下的归档清单，
因此被 Git 忽略的 raw 材料丢失也会失败。缺档、错哈希、空清单、外部路径或声明
路径不存在均返回非零退出码；不自动修复、覆盖、删除或下载。

`wiki_hook.py after-edit` 和 `session-summary` 定向核验编辑涉及的来源页与清单。
省略路径时采用暂存、未暂存和未跟踪的归档相关变动。Git 忽略的清单可显式传入。
每日 runner 和 Git 发布脚本通过 `wiki_automation_preflight.py` 复核整个 `--changed`
范围，包括已有登记。未登记的下载仍需按技能入口 `.agents/skills/research-archive/SKILL.md`
记录，任务路由见 `AGENTS.md`。

`--full` 用于全库缺档盘点。历史缺口单列恢复队列，不自动降低检查标准、修改原件
哈希或清除 review 状态；有界检查通过不等于全库已完成归档。

旧下载器的 `results`/`sources` 回执与逐文件归档清单是不同格式。自动发现会把可识别
的旧回执列入 `legacy_receipts_not_archive_validated`，不把其视为已通过归档核验；
若来源页直接指向这些回执，仍须按归档清单要求验证。新清单登记
`archive_type: research-archive-v1`，已有的 `files` 格式清单同样接受；不修改历史原件。
