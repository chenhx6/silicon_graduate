# 低能核结构 Wiki 详细使用说明

> `review_status`、`needs_review`、`high_confirmed_by`、`high_confirmed_date` 和人工审核记录均为可选历史信息。它们的有无、取值或变化均不影响检索与排序、置信度、核验优先级、措辞、知识晋升、写作、引用或发布，也不触发用户确认。Codex 自主阅读原件，依据直接证据、来源独立性、误差、适用条件、竞争解释和反证独立判断，发现矛盾时回查并记录修正。

## 1. Purpose / 文件定位

`USER_GUIDE.md` 是快速使用指南，用于查找入口、常用流程和命令。本文件是详细说明书：当简洁版中的规则、流程或术语不够清楚时，从这里查阅背景和操作边界。

本文件面向用户和研究生，解释如何使用 Wiki。它不替代以下治理文件：

- `AGENTS.md`：Agent 行为契约；
- `system/schema.md`：页面类型与字段规范；
- `system/evidence-policy.md`：证据与置信度政策；
- `system/paper-evidence-gate.md`：论文级证据准入条件。

## 2. What this Wiki is / 这个 Wiki 是什么

当前 Wiki 是证据型知识问答库、研究辅助库和证据导航系统。它用于：

- 从已有知识页定位概念、判据、核素、能带和文献；
- 追踪一条主张来自哪篇论文、哪个位置；
- 区分观测事实、实验判据、模型结果和物理解读；
- 汇总竞争解释、证据缺口和研究决策；
- 将文献证据与数据处理结果连接起来，梳理创新点候选；
- 为后续科研写作准备可审查的证据基础。

## 3. What this Wiki is not / 这个 Wiki 不是什么

本 Wiki：

- 不是最终权威，不能替代原始论文阅读；
- 不保证文献完整覆盖；
- 不能仅凭已有页面生成可直接投稿的确定结论；
- 不能把尚未完成 Agent claim-specific verification的 candidate evidence 写成最终论文依据；普通研究和 Codex self-audit 不受此论文用途条件阻塞；
- 不能因为未收录某类文献就断言“没有相关工作”；
- 不能用 synthesis 页面代替原始文献引用。

论文级结论由 Agent 自主核验，须回到 source、必要的 raw 原文、精确 locator、citation key 和 Agent 对具体 claim 的证据核验，并通过 paper evidence gate。普通 Wiki 问答、研究讨论、跨来源综合和早期草稿不默认进入严格 paper evidence gate；这些场景由 Codex self-audit，基于现有证据给出最佳可支持内容，并校准措辞和限制。

## 4. Core layers / 核心层级

| 层级或页面 | 作用 |
| --- | --- |
| `raw/` | 原始论文、笔记、数据和图片；默认由用户管理，只有 `raw/papers/gpt/**` 与 `raw/zotero/gpt.bib` 是已授权的 Agent 文献入口 |
| `knowledge/` | 从来源中整理出的可检索、可交叉引用知识层 |
| `outputs/` | 日报、周报、审计、paper card、L3/L4 报告、运行回执、调度状态和 `outputs/plans/` 任务计划书；不是长期知识层 |
| `system/` | 规则、workflow、schema、prompt、template、脚本、测试、handoff、log 和 queue |
| `tools/` | 外部工具和服务适配层 |
| `tmp/` | 临时运行数据、缓存和 scratch；不保存唯一知识 |
| source | 记录一篇来源实际报告了什么，并连接 raw 与 citation key |
| nucleus | 汇总一个核素的结构、相关能带、实验和来源 |
| band | 记录一条能带或双重带的观测、指认与证据状态 |
| concept | 解释可复用的概念、定义、适用条件和竞争解释 |
| observable | 记录观测量的定义、提取方法、判别作用和局限 |
| model | 记录理论模型、假设、参数依赖和计算结果 |
| experiment | 记录反应、束流、靶、装置和数据集 |
| synthesis | 跨来源比较支持证据、反证、限制与替代解释 |
| project | 围绕具体研究问题连接证据、数据结果、决策和下一步 |
| `knowledge/index.md` | 正式知识页的导航入口 |
| `system/log.md` | 只追加的操作历史 |
| `system/handoff.md` | 最近任务状态、文件修改和下一次交接 |
| `PLAN.md` | 用户维护的阶段计划、好奇点和长期研究方向 |

`PLAN.md` 管“可能去哪里”，handoff 管“上次停在哪里”。PLAN 不是执行日志或 Agent 可自由整理的任务清单。

六类路径的唯一契约见 [`system/path-contract.md`](system/path-contract.md)。`docs/plans/` 已废止；新计划统一写入
`outputs/plans/`。日报、周报、审计和计划中出现的可复用事实、方法、证据矩阵或开放问题，必须同步提炼到
`knowledge/` 并列出知识页链接和来源 locator；输出文件只负责交代过程。

## 5. Evidence vocabulary / 证据术语

| 术语 | 含义 |
| --- | --- |
| locator | 页码、图号、表号、能级、跃迁或数据位置等精确定位 |
| citation key | `.bib` 中用于稳定引用文献的键，不得猜测或编造 |
| `claim_kind` | 主张类型；当前 schema 使用此字段，不另造 `claim_type` |
| `review_status` | 可选的页面历史标注 |
| `human-reviewed` | 用户已看过页面并完成页面层检查，不代表所有 claim 已确认 |
| `unreviewed` | 旧版页面标注，仅说明当时记录的状态 |
| `needs_review` | 可选的主张历史标注，`true` 和 `false` 均不产生核验任务 |
| `high_confirmed_by`、`high_confirmed_date` | 可选的历史确认人和日期，`high` 也可省略 |
| `confidence` | Codex 按证据独立评定的置信度，取 `low`、`medium` 或 `high` |
| synthesis | 跨来源综合层，不是原始文献 |
| evidence gap | 当前证据链缺失的来源、观测、定位或验证步骤 |
| competing interpretation | 对同一现象或数据的竞争性解释 |
| research-note | “暂定研究推理”；保存有跨任务价值但尚未成熟的假设、迁移边界、反向检验或认识修正候选，不是正式 evidence |
| `reasoning_status` | 暂定推理的科学成熟度/处置状态；与页面审核状态分离 |

新页和新主张默认省略审核字段，保留已有历史。Codex 按[证据政策](system/evidence-policy.md)决定置信度和措辞。结构 lint 只能发现可机械检查的问题。

新 research note 从 `reasoning_status: provisional` 开始。Codex 核实依据后记录 `promoted`、`rejected`、`superseded` 或 `withdrawn`，修订写入处置历史。

## 6. How to ask knowledge questions / 如何提问

直接用自然语言提问即可。譬如问「线偏振和角分布比测得更准，混合比就只剩一个解吗？」
Codex 会先查已有研究、计算条件和反例，再沿来源核实相关原页。已有证据不足、需要查新
或核对勘误时继续联网。回答应体现旧研究怎样改变本次判断。执行细节见[查询工作流](system/workflows/query.md)。

提示事件只唤醒已登记的知识页更新。手工修改后按实际路径执行 `wiki_refresh.py reconcile -- PATH ...`，摄入时加 `--maintain-bib`。写作默认用 `raw/zotero/wiki-auto-generated.bib`，通过作品身份查引用键，
出处页、实际版次和引用范围逐项核准。维护及差异解释见[书目说明](system/zotero-integration.md)。

Codex CLI 在 `/hooks` 中逐条核准新增或更新的项目钩子。`UserPromptSubmit` 和 `Stop` 下，`documents_qa_hook.py` 负责文档增量检查，`wiki_lookup_hook.py` 负责研究检索提示和观察。日常文档检查只处理有变化的 Markdown、TeX 内容。整份报告使用独立的交付验收流程。

问题中最好说明对象、比较范围、证据分类和出处要求。例如：

```text
根据知识库解释某个概念。区分观测事实、实验判据、模型结果、
作者解释和综合判断；给出来源与 locator。证据不足时明确列出缺口。
```

```text
比较 wobbling 与 signature partner 的实验判据。
只使用当前知识库证据，列出竞争解释，不要把模型结果写成实验事实。
```

```text
当前哪些来源讨论这个问题？请区分原始论文与 synthesis，
并说明哪些 claim 尚未完成 Codex self-audit、哪些在论文使用时还需 Agent 核对实际证据。
```

可显式调用 `$wiki-evidence-query`。该 Skill 默认只读；知识库缺少足够出处时，应明确报告证据边界。普通问答仍可补充稳定的一般专业背景，但不得将其冒充 Wiki 已收录或已外部核验的证据，也不得用模型记忆虚构论文、数据、locator 或作者结论。

### 回答中的 Wiki 证据链接

Wiki 直接支持的事实或判断，会把已实际读取并核实的链接紧跟在对应句子或分句之后，例如：

```markdown
角分布可能因 alignment 和 mixing ratio 未独立约束而存在多个候选解。[Angular Distribution（line 17）](E:/imp/wiki/knowledge/methods/angular-distribution.md:17)
```

跨来源综合或推断应使用“综合来看”“可以推断”等校准措辞，并在该判断后并列最直接的少量链接。稳定、简单的一般专业背景不机械附 Wiki 链接；如果某个重要而具体的判断容易被误认为已有 Wiki 证据，但当前 Wiki 缺少直接支持，应在该判断处说明证据边界和 provenance。普通回答默认不在末尾重复列证据页；只有用户明确要求来源汇总、阅读清单、bibliography、claim-to-source table，或 strict paper review 确有需要时才增加独立来源区。

链接文字使用可读的页面或文献名称和 `line N`。行号必须来自实际读取的承载 claim 的行、段落、表格或小节，不得猜测；若客户端不能跳转 `file.md:line`，改用带页面名称和已核实小节/claim 定位的文件链接，并说明 fallback。Wiki 正文中的 Obsidian Wikilink 不需要因此改写。

## 7. How to ingest papers daily / 如何日常摄入论文

文献摄入与自主研究按问题价值、证据缺口、信息增益和资源成本动态推进，不采用“每天至少若干篇”或固定检索次数等机械指标；每篇仍按独立闭环处理：

1. 用户提供论文，或指定 `raw/papers/` 中的新文件；
2. Codex 阅读原文，建立或更新 source 页；
3. Codex 按 schema 更新相关 concept、observable、nucleus、band、model、experiment 和必要的 synthesis；
4. Codex 在复盘中列出新增 claims、self-audit 结果、竞争解释和证据缺口；
5. Codex 自行完成 source 页和关键 claims 的研究核查；用户不需要在本批次逐项审核；
6. 可能用于论文的具体 claim 完成直接来源、locator、适用条件和竞争解释核验，由 Agent 判断当前拟用措辞是否获证据支持后进入论文级证据池；页面整体无需先完成全面审核。

不要把聊天内容或整批未读文献机械倒入 knowledge。新文献应先检查重复、书目信息、citation key 和原始文件定位。

Agent 主动查找文献时采用 Nature-first 路由：先调用 `nature-academic-search`，低能核结构默认并行查询 CrossRef 与 arXiv并按 DOI、题名和第一作者去重；随后必须补查 Google Scholar，无法访问时再用学术镜像。Scholar 或镜像提供的 PDF 直接进入 `raw/papers/gpt/learning-daily/YYYYMMDD-DAYn-topic/` 或 `YYYYMMDD-PREPLAN-topic/`；普通问答、投稿核查或论文写作临时补齐的来源进入 `raw/papers/gpt/query/YYYYMMDD-<topic>/`。notes/theses/data/reports 使用对应的 `raw/<type>/gpt/learning-daily/`。只有文件签名、页数、首页题名、作者、年份、DOI、SHA-256 和全库重复检查均通过，才完成归档，并把完整核对后的 BibTeX 追加到 `raw/zotero/gpt.bib`。`raw/zotero/wiki-inbox.bib` 始终由用户/Zotero 管理，Agent 不得修改或暂存。未来专题候选来源在 manifest 中追加 `learning_candidate`、`learning_topic` 和 `collection_reason`，后续按主题规模组织集中学习；候选标记不等于全文已读、人工审核或知识晋升。每次获取的去凭据记录保存在 `outputs/literature-acquisition/<run-id>.json`，下载、校验、BibTeX 与 ingest 使用独立状态。

APS/PRC 或 Google Scholar 出现 Turnstile、图片验证码、QR、OTP、登录或反复安全验证时，Codex 保留原标签页并交给用户处理，不循环重试。这里的“禁用浏览器原生 Download”只禁止无法指定路径、会默认写入 Wiki 外 Downloads 的下载方式，不是禁止下载：`nature-downloader`、命令行下载器、browser-context downloader 或可靠的“另存为 Wiki 路径”均可使用。用户若手工下载到外部目录，Agent 只能读取并复制到 Wiki，不得移动、删除或清理外部原文件。

Wiki 可在不同操作系统和 AI 工具环境中使用；`.codex/`、`.obsidian/` 和个人运行参数属于本地配置，不随公共仓库分发。任务仍遵守 raw 保护、证据规则和不可逆操作确认，工作流不依赖桌面端 GUI 或 Computer Use。

用户可以明确声明某篇文献、核素、反应体系或实验方法属于当前分析、未来课题或论文写作重点。例如：

```text
这篇文章属于我当前分析/未来课题/论文写作需要重点参考的实验核结构文献，请按重点文献摄入。
```

这类声明属于 explicit user-declared priority。Codex 应据此提高摄入优先级，不得仅因质量区不属于当前核心锚点而降级处理。即使用户没有显式声明，非 A≈130 文献也不能仅因质量区被排除；仍应按实验核结构价值、证据密度和复用价值判断。

本节只说明使用接口，不记录用户的具体学位论文题目、具体实验反应道或具体核素作为个人经历。

### Rolling WIP ingest → Agent self-audit → final

摄入主体完成且检查通过后，默认流程是：

1. 长任务或中断时，Codex 显式暂存本轮摄入文件，创建/更新单一 rolling `WIP ingest:`；
2. Codex 逐篇回查全文、locator、claim kind、证据层、竞争解释和 P0/P1；技术 hard P0 的 WIP 不 push，科学 partial/stopped 和未发生用户审核不单独阻止发布；
3. 摄入完整、检查通过且没有技术 hard P0 时，Codex 使用 `git commit --amend` 把 rolling WIP 转为 final ingest commit，不创建第二个 final commit；
4. Codex 记录置信度依据、反证和修正，保留真实用户批注。自审不改写人工审核历史。
5. 用户已经为普通 ingest 建立持续 commit/push 授权；除非当前指令明确要求不 push，Codex 在 H3、fresh fetch、remote ancestry 和精确 refspec dry-run 通过后使用同一 refspec 非 force push；
6. 认证、远端漂移、检查失败或技术 hard P0 均 safe suspend。后续问答和论文证据采用时，由 Agent 按具体 claim 的直接证据确定最终表述；普通研究继续由 Codex self-audit 完成。

同一分支最多保留一个 active WIP。旧式“不 commit/push，等待审核”表示不 final commit、不 push，但允许本地 WIP；若要禁止所有本地 commit，需明确写“禁止本地 WIP commit”。Safe suspend 遇到大量 Markdown diff 时也优先采用本地 WIP checkpoint，暂停本轮自动 push，减少 Codex、Git、编辑器或文件监听的持续 CPU 占用；checkpoint 在恢复并通过发布门后再发布。

默认按主题连续逐篇摄入，在自然批次完成 Agent 自审后统一 final/push；不再逐篇等待人工审核。多个 pending WIP 仍需在新任务第一次写入前比较预期文件：无重叠可独立；同一范围继续并 amend 原 WIP；依赖上游未 final 内容时记录 dependent WIP；两个独立任务需要同一共享文件时，先 final 上游或暂缓该文件。不得静默创建两个独立且修改同一文件的 WIP。

任何写任务第一次写入前建立 dirty baseline，区分本轮授权、明确承接 WIP、受保护的任务前修改和 unresolved overlap。后续发现新的必要关联文件时，只在该文件第一次写入前执行 file-entry gate；不要求每次编辑后重跑全量脚本。跨会话或 safe suspend 恢复时重新建立 baseline，并用 handoff、queue、分支/commit 和实际 diff 恢复归属。

提交前对照本轮清单核对整个暂存区，保留他人工作。按 [Git 检查清单](check.md#h-git-write-entry--commit--push-preflight) 运行一次任务预检，提交后核对文件和树。`python3 system/scripts/git/git20260905.py --push-pending` 逐个推送已完成的提交，逐步确认远端位置。

只有明确的行尾维护任务才运行 `system/scripts/clean_knowledge_eol_dirty.py`。先用 `--dry-run` 识别 LF/CRLF 差异，保留实质内容和已暂存修改。

`system/review-history.md` 仅追溯真实结束的人工审核轮次。可按用户实际意见和范围追加记录，结束语义不明确时保留原始批注。相关提交可记录 `review commit message`，提交 hash 和推送状态见任务回执。普通维护不回填历史。

Codex 对反馈中的具体疑点独立查证。是否修正取决于证据，是否更新 overview、刷新 QMD 或提交取决于实际变化、任务要求和发布检查。`system/wip-queue.md` 记录待恢复工作，可与审核历史并存。遵守用户明确指定的“不要更新 overview”“不要刷新 QMD”“不要 push”或“只修改不提交”等限制。

## 8. Codex 如何核验主张

Codex 自主阅读相关原件，逐项检查以下问题。

- 陈述是否忠实于原文；
- claim kind 是否正确；
- locator 是否能精确定位；
- 作者解释、模型结果和实验事实是否分开；
- citation key 是否与来源唯一匹配；
- 是否遗漏限制条件、反证或竞争解释。

同一组实验数据的论文、学位论文和综述共享证据来源。Codex 核对来源依赖、误差、适用条件和独立约束，主动查找反证。发现矛盾时先对齐版本、单位和假设，必要时复算。若分歧仍在，保留各自适用范围和可区分它们的检验。

### Codex 如何安排核验优先级

文献摄入、project、synthesis、data-analysis-bridge 和 claim-review-update 完成后，Codex 应提供 Agent self-audit triage；论文用途按实际证据风险列 Agent 核验项：

- **P0 优先处置**：影响核心科学结论、关键数值/指认、数据/权限安全或论文级证据门的位置。Codex 可通过自校验、隔离、降级、L3/L4 调查或标记受阻来处置研究型 P0；只有未隔离的 hard P0、正式结论越级或权限/数据风险必须阻止 finalization 与 push。
- **P1 优先自审**：关键 source claims、evidence matrix、模型假设、跨来源总结、定义和高歧义 aliases。Codex 按风险安排复查，并在后续问答或写作时核验具体用途。
- **P2 可抽查**：背景摘要、follow-up sources、evidence gaps 和 planning notes，按文件抽查即可。
- **P3 快速扫过**：index、overview、handoff/log、普通反链、格式和低风险导航。

P0/P1 是当前关键 claim 或证据项的 Codex self-audit 优先级；不要求用户全面审核整页或整篇文献。论文或后续问答的局部 claim 核验只适用于该 claim 与当前使用语境，不自动改变页面或其它 claims 的 review 状态。

Codex 核验时，source 重点核对原文与 locator；project 重点核对证据归类、研究问题和数据桥；synthesis 重点核对跨来源结论是否过强；data-analysis-bridge 重点核对数据事实、分析结果、物理解释和创新点候选是否分层。

核查点很多时，完整 P0 inventory 仍须保留且可分轮 self-audit；“精力有限时建议先看”的 3–5 个位置只是当前阅读顺序，不得隐藏、聚合或降级其它 P0。对每个 P0/P1，self-audit 报告可明确写：

```text
<文件 / claim ID / 原件定位>  原判断与触发证据
<核验依据>  来源依赖、误差、条件、反证和竞争解释
<核验结果>  保留或修正的理由、新判断及置信度、未决分歧和下一步
```

## 9. How to use projects / 如何使用 project

project、decision 和 failure 新页默认省略历史标注。`confidentiality` 仅用于描述，不能限制公开 Git 仓库中的可见性；未公开的用户或合作实验数据在获得明确发布授权并建立数据 manifest 边界前，不得写入通常会被跟踪的知识页或输出文件。

Project 不必等到一个月后或数据处理全部结束才建立。出现以下任一情况即可进入 project 工作流：

- 有具体研究问题；
- 已有阶段性数据处理结果；
- 需要比较多条证据或竞争解释；
- 有明确的写作或汇报目标。

Project 可以记录研究问题、连接数据处理结果、汇总 source 与 synthesis、比较竞争解释、梳理创新点候选，并保存失败经验和研究决策。它连接已有证据，不替代 source，也不预先决定最终创新性。

### 暂定研究推理如何使用

在已授权的 ingest、reflect、project 或 synthesis 任务中，如果一项推理具有跨来源/跨任务价值、可检验性、可能改变现有判断，或丢失会造成明显研究损失，Codex 可以创建 research note。它必须把 `Grounded Evidence` 与 `Provisional Reasoning` 分开，并在 Agent self-audit triage 中记录。普通联想、重复摘要和低价值问题不会持久化。

Codex 可以在 self-audit 后保留 provisional、修改、晋升、拒绝、撤回或标记 superseded。正式 project/synthesis/method/concept 吸收时必须回链原始 source，research note 自身始终不替代论文证据。

## 10. How to prepare for writing / 如何为写作准备

未来写作 Skill 可基于 source、synthesis、project、citation key、数据处理结果和可追溯的科学结论辅助：

- literature review 或 background 草稿；
- related-work 比较；
- 证据表转段落；
- 创新点候选梳理；
- 引用候选和缺失证据清单。

当前只预留接口，不创建写作 Skill。普通讨论和早期草稿可以先基于现有证据工作，并明确区分直接事实、作者解释、模型结果、跨来源综合和暂时推断；论文或投稿核查、正式引用、直接来源或原文引文、精确 locator、关键科学 claim 确认时，再执行 `system/paper-evidence-gate.md`，逐项检查 source、locator、claim kind、citation key、证据独立性、误差、适用条件、反证、竞争解释及 synthesis 是否被误当成原始来源。普通争议讨论本身不自动进入 strict mode。

## 11. How to use Skills / 如何使用 Skill

硅基研究生 V3.1 的开放科研入口为 `$research-go`，可附研究范围和截止时间。调用示例见[一键启动](USER_GUIDE.md#一键启动开放科研探索)。总控按[轮次手册](.agents/skills/research-go/rounds.md)从候选到验证逐步推进。交接会标明原记录和在途任务。检查已有记录可运行 `python3 system/scripts/wiki_research_go.py plan 项目页路径`。历史卡的检验条件不全时只回放，按需要增加可检验的子路线。

当前 repo 级 `$wiki-evidence-query` 用于证据型知识问答：

- 从现有 Wiki 检索并回答；
- 区分证据类型和综合判断；
- 给出来源、locator 和证据缺口；
- 默认只读，不自动修改 Wiki。

论文摄入、综合、lint 和写作目前继续使用已有 workflow 与规则文件。等真实流程稳定后，再评估 ingest、reflect、lint 或 writing Skill，避免过早固化尚未验证的流程。

### QMD 与 Skill 的关系

QMD 是 `$wiki-evidence-query` 和普通查询流程可自动调用的底层检索工具，不是另一个知识库，也不需要用户在每条问题中点名。当前 `nuclear-knowledge` collection 只索引 `knowledge/**/*.md`；research notes 仍在同一 collection，但 ordinary Q&A 会按路径/type 排除。研究型任务使用 note 时必须同时回读其 grounded sources。索引数据库保存在被忽略的 `.qmd/`，模型保存在用户缓存，两者都不进入 Git。

推荐分层：

1. 已知页面直接读取；
2. 精确词使用 `rg` 或 `qmd search`；
3. 近义概念和跨页问题使用 `qmd vsearch`；
4. 只有复杂、高价值综合才使用完整 `qmd query`；
5. 所有候选都必须回读完整页面、source 和必要的 raw locator。

维护命令（普通单篇摄入不强制每次运行 `embed`；deferred 时复盘说明原因和建议补跑时机）：

```bash
qmd.cmd status
qmd.cmd update
qmd.cmd embed -c nuclear-knowledge
```

模型缺失或损坏时才运行 `qmd pull`。不要运行 `qmd update --pull`，避免检索工具在用户存在未提交修改时隐式操作 Git。

## 12. How to reduce ingest overhead without losing evidence quality / 如何减少 Codex 摄入固定开销而不牺牲证据质量

用户日常仍然可以使用短提示词启动文献摄入；未指定模式时采用标准深入阅读模式。优化目标是减少启动文件、长 handoff/log、无过滤全库扫描、每篇强制 QMD embed、过长策略文件和超长复盘带来的浪费，不是降低用户模式要求。`reading_depth` 只在完成后记录实际覆盖状态，不从默认模式预先推定。

`ingest-strategies-detail.md` 的 detail 是 workflow detail：策略说明、长示例、复杂案例和历史说明；不是 PDF reading depth。不默认读取 detail 教程不代表降低文献阅读深度，也不代表可以省略关键图表、公式、数值或 locator 核查。需要长说明时，可以单独要求 “输出 detailed workflow recap” 或 “输出 detailed strategy-policy audit”，这两者都不是“仔细阅读 PDF”的同义词。

不应被节省的内容包括：关键 claims、locator、图表和公式、数值、transition、observable、model assumption、author interpretation，以及 observed fact / model result / author interpretation / Wiki synthesis 的分层。PDF staged evidence reading 是阅读顺序优化：先建立论文主线和结构地图，再围绕关键证据、图表、表格、公式和 locator 深入读取。若当前模式要求的核心读取未完成，Codex 应 safe suspend，说明已读范围和未完成 section / figure / table / locator，而不是伪装成更高 `reading_depth`。

多篇文献如果用户要求逐篇摄入，应逐篇完成 source、claim、locator、project relation 和 P0/P1 triage；每篇都有自己的 source-level / claim-level 核验重点，不应合并成粗略批处理。

用户主要看最终复盘中的 Result status、commit hash、是否 push、完整 P0（可分批但不隐藏）、可追溯的 P1、建议优先阅读的位置和检查结果。

`knowledge/overview.md` 是阶段性地图，不需要每篇 source 都更新；source、project 和 synthesis 才是主要知识承载。overview deferred 不代表摄入失败。大型 project/synthesis 可维护 `Agent active summary` 作为导航入口，但 active summary 不是 source，不替代 project/synthesis 主体，也不替代原文 locator。
## 13. Git and safety / Git 与安全边界

### 已完成学习计划的历史追溯

30 天学习计划已完成，其课程日卡、固定作息、逐日计数和 session/prompt 执行约定集中见 [历史归档](system/archives/30-day-learning-20261115.md)。这些材料按需读取，不作为普通会话的启动要求。已形成的原件、日报、回执和知识页保留原路径；后续自主研学与 L4 长期授权由 [自治研究工作流](system/workflows/autonomous-research.md) 维护。

- 不要使用不加检查的 `git add .`；应显式暂存目标文件；
- `raw/`、PDF、论文、数据和图片不得被 Agent 误改或误提交；
- 用户维护的 BibTeX 和 Obsidian 配置应与治理改动分开确认；
- `system/handoff.md` 记录当前状态和下一次任务入口；
- `system/wip-queue.md` 只记录多个 pending WIP 的恢复索引，不保存长报告或 source claim 正文；
- 文献摄入、project、synthesis 或 framework 任务正常结束后，Codex 应自动刷新 Active handoff 并向 `system/log.md` 追加简短记录，用户不需要每次手动要求；
- safe suspend 是写回状态后结束本轮，不是后台睡眠或自动恢复；
- 长任务、余量不足、检查失败或无法可靠完成时，应 checkpoint / safe suspend，留下下一轮可继续的交接信息；
- commit/push 前运行项目规定的 lint、测试和 Git diff 检查。

## 14. Common mistakes / 常见错误

- 把 synthesis 当作原始文献；
- 把作者解释写成观测事实；
- 把模型结果写成实验事实；
- 把尚未完成 Agent claim-specific verification的 candidate evidence 写成最终论文结论；
- 认为 Wiki 未收录就等于没有相关工作；
- 缺少 locator 或 citation key 时自行猜测；
- 让 Codex 大规模重写用户维护的 `PLAN.md`；
- 把本详细指南扩写成核物理百科或底层 Agent 规则副本。

## 15. Example prompts / 示例提示词

### 知识问答

```text
使用 $wiki-evidence-query，根据现有知识库回答这个问题。
区分事实、判据、模型、作者解释和综合判断，给出处并列出证据缺口。
```

### 文献摄入

```text
按 ingest workflow 摄入 raw/papers/指定论文.pdf。
先检查重复和 citation key；完成后列出新增和修正的主张、
竞争解释和缺失证据。
```

### 核实争议主张

```text
从这页找出最可能改变结论的主张，回查原件及定位、误差和竞争解释。
说明依据、反证及对原判断的影响，列出修正或保留的理由。
```

### Project 创建

```text
围绕这个具体研究问题提出一个最小 project 页面方案，
连接现有 source、synthesis 和阶段性数据结果；不要预设最终结论。
```

### 创新点候选梳理

```text
结合已复核证据和我提供的数据处理结果，列出创新点候选。
分别说明支持证据、竞争解释、仍缺验证和不能宣称的内容。
```

### 写作前证据检查

```text
按 paper evidence gate 检查这些拟写入论文的 claims。
列出 source、locator、claim kind、citation key、来源依赖、误差和适用条件、
竞争解释和投稿前仍需补做的检索。
```
