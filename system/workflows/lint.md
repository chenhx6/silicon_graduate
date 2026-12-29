---
type: system-workflow
graph-excluded: true
operation: lint
updated: 2026-12-29
---

# LINT：健康检查流程

## 自动入口

从仓库根目录核对本轮暂存清单后执行一次合并预检。

```bash
python3 system/scripts/wiki_automation_preflight.py --staged --lint
```

若还要检查 Git 忽略的清单，改用 `--lint -- PATH ...` 显式列齐任务文件。合并入口复用同批同版本文件的 SHA-256，覆盖路径、来源、附件、清单、关联报告及结构检查。错误阻止发布。按实际影响核实新增警告。

单独排查用 `python3 system/scripts/wiki_lint.py -- PATH ...`。`--staged` 只选暂存文件，默认 `--changed` 选择 Git 可见的知识和系统改动。空范围保持为空。日常解析当前页面的链接时只列出目标文件名并读取必要索引。规则见 `system/lint-config.json`。测试按受影响模块运行。

仅明确全库审计运行 `python3 system/scripts/wiki_automation_preflight.py --full --lint`，核对所有来源、历史学习与按需获取清单、注册报告、跨页重复、孤页和 QMD 范围。开放探索架构发布时，另按[发布核对项](../../check.md)运行 `python3 -m unittest system.tests.test_research_release`，对照版本、架构索引和用户入口。若需单独的完整结构报告，可用 `wiki_lint.py --full --format json --output tmp/lint-report.json`。归档规则见 [研究材料留档](research-archive.md)。

修改发布元数据、架构记录、主说明、指南或研究启动入口时，lint 会对照 `CITATION.cff` 的版本和日期，检查入口版本、架构索引首行、记录状态与注释标签名。`--staged` 从 Git 暂存区读取这些直接依赖，可检出只写入工作区的漏交文件。远端标签目标另由发布步骤核实。

## 检查层级

### P0：完整性

- raw 文件是否被修改；
- source 页哈希是否匹配；
- YAML 是否可解析；
- 核心字段是否缺失；
- Wikilink 是否断裂。

自动覆盖：必需目录、frontmatter 可解析性、字段与枚举、type/目录对应、slug、断链、index 覆盖、source 路径与 SHA-256。

### P1：科学可靠性

- 关键结论是否有来源和 locator；
- 陈述类型是否混淆；
- `confidence` 各级是否有可定位的直接依据，是否说明来源独立性、误差、适用条件和反证；
- 竞争解释是否被覆盖；
- 核素 A/Z/N、反应道、单位和不确定度是否自洽。

脚本核对 A/Z/N、元素 Z 及明确列出的中子、质子和 α 蒸发道的质量数与电荷守恒。多分支按[实验反应道](../schema.md#实验反应道)逐支核对。主张类型、证据强度、单位语境和物理解读由 Codex 回读原件后独立判断。`high` 无需 `high_confirmed_by` 或 `high_confirmed_date`。

### P2：知识图谱健康

- slug 或 aliases 重复；
- 同一能带因不同解释而重复建页；
- 孤立页、空壳页和缺少反向链接的来源；
- index 遗漏；
- 长期未复核的高波动页面。

自动覆盖 slug/alias 冲突、孤立页提示和 index 遗漏；“两页是否物理等价”不得自动决定。


## 工具使用卫生

健康检查不得以无过滤全库递归扫描替代既有 lint。禁止 `Get-ChildItem -Recurse` 直接扫全仓库、`tree`、`ls -R`、`rg "关键词" .`；需要定位规则或知识页时限定 `knowledge/`、`system/`、`AGENTS.md`、`check.md`、`USER_GUIDE_DETAIL.md`，并默认排除 `.git/`、`.qmd/`、`.obsidian/`、`tmp/`、`raw/`、`outputs/`、`share_message/`、`__pycache__/` 和 `.pytest_cache/`。
## 执行原则

- Codex 在授权范围内回查证据并修正错误，记录原判断、触发证据和定位、新判断、理由及未决分歧。合并、重命名和物理解读变更须先评估影响。
- QMD 已启用时可检查 `qmd.cmd status`、collection 范围和 freshness；普通单篇摄入不强制 `qmd embed`。若 QMD refresh deferred，在检查或复盘中说明原因和建议补跑时机；不可用或异常时报告“未执行/警告”，使用 `rg`、索引和直接读取降级，不得伪造 QMD 状态。
- QMD 的 `.qmd/` 是被 Git 忽略的可重建缓存，不属于结构 lint 产物；禁止通过 `qmd update --pull` 让检索工具接管 Git。
- 本地存在 PDF 时执行 source SHA-256；公开远端因 PDF 不入 Git，缺失 PDF 只报告 warning 而不是伪装成已校验；完整哈希核验必须在本机运行。
- 日常 lint 可只输出到终端；正式阶段审计写入 `outputs/system-audit-YYYY-MM-DD.md`。
- 正式报告完成后更新 log 和 handoff。

## 远端维护与本地检查

Gitee `https://gitee.com/chx6/silicon_graduate` 是本库的维护远端。GitHub 镜像不承担本库维护或 CI；测试和 Wiki lint 由本地维护流程执行。结构检查与科学判断分别报告。`review_status`、`needs_review` 及旧确认人和日期均可省略，历史记录不影响校验优先级、置信度或发布。
