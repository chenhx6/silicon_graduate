---
type: system-guide
graph-excluded: true
---

# 通用脚本

仓库脚本使用 Python 3，可在 Linux、macOS、WSL 和 Windows 运行。Windows 的 `.cmd` 文件只是便捷启动器，不再依赖 PowerShell。

## Nature Skills

Paper Search MCP 凭据接入使用 `run_paper_search_mcp.py <existing-launcher.py>`，从仓库内 `raw/personal/.env` 白名单读取 WoS key（优先 `WEB_OF_SCIENCE_API_KEY_Institutional_Member_Plan`，fallback `WEB_OF_SCIENCE_API_KEY_Free_Trial_Plan`，映射为 `WOS_API_KEY`）及 `ELSEVIER_API_KEY`、`SPRINGER_META_API_KEY`、`SPRINGER_OPEN_ACCESS_API_KEY`；同时传递 `USER_EMAIL`、`USER_ORCID`、`OPENALEX_API_KEY`、`SEMANTIC_SCHOLAR_API_KEY`、`CORE_API_KEY` 和 `IEEE_METADATA_API_KEY`（另提供 `IEEE_API_KEY` 别名）给下游检索进程。不执行 dotenv 内容，也不输出密钥。仅 Starter API 可用，Expanded 未订阅。包装器还提供 `WIKI_PAPER_SEARCH_WORKDIR`，本机启动器据此将 `./downloads` 限定在 Wiki 隔离区。配置及检索路由见 [文献检索与访问配置](../workflows/literature-access.md)。

个人 API 配置的共享读取逻辑在 `personal_api_env.py`，官方接口预检使用：

```bash
python3 system/scripts/personal_api_preflight.py
```

预检只输出 HTTP 状态、返回结构和结果数量，不输出 ORCID 全值或任何密钥。`raw/personal/.env` 应保持权限 `0600`。

```bash
python3 system/scripts/update_nature_skills.py --check-only
python3 system/scripts/update_nature_skills.py --no-pull
python3 system/scripts/update_nature_skills.py --rollback
```

可用 `--repo-path`、`--destination-path` 和 `--backup-root` 覆盖默认目录。更新器会检查固定上游、技能目录和 SHA-256，先写入 staging，再激活并保留 `previous` 回退副本；不会执行上游脚本。

## 任务预检与维护

按 [H1–H3](../../check.md#h-git-write-entry--commit--push-preflight) 核对任务清单。日常提交前选择下面一种命令。

```bash
python3 system/scripts/wiki_automation_preflight.py --staged --lint
python3 system/scripts/wiki_automation_preflight.py --lint -- PATH ...
```

第二种适合补入被 Git 忽略的清单，列齐任务路径。`--changed` 选择 Git 可见的全部变动。`--capabilities-only` 供启动时检查环境、受保护 BibTeX 和 Git 写入能力。`--full --lint` 用于明确的全库审计。改动发布入口时，`--staged --lint` 直接核对暂存区的 `CITATION.cff`、版本显示、架构索引和正式记录。见[检查流程](../workflows/lint.md)。`clean_knowledge_eol_dirty.py --dry-run` 只在专门处理行尾时使用。

授权摄入用 `python3 system/scripts/wiki_refresh.py reconcile --maintain-bib -- PATH ...` 合并维护目标知识页、原件、清单和书目。`notify` 仅登记待办。命令行 `reconcile` 省略路径时展示待办数量，显式 `--pending` 处理积压，`--qmd` 请求集合和向量更新，`--full` 才发现全库变化、重建馆藏。

## Agent hook 与 farmer

外部 Agent 能力的固定来源、采用边界和恢复约束见
[`system/agent-capability-adoption.md`](../agent-capability-adoption.md)。Hook 是显式、只读的生命周期适配器：

```bash
python3 system/scripts/wiki_hook.py session-start --root .
python3 system/scripts/wiki_hook.py before-edit --root . -- system/workflows/scheduled-continuation.md
python3 system/scripts/wiki_hook.py after-edit --root .
python3 system/scripts/wiki_hook.py session-summary --root .
```

归档编辑检查使用指定的来源页与清单。省略路径时检查 Git 发现的归档相关变动。
Git 忽略的清单可显式传入。合并预检已经覆盖相同版本的归档检查。

Codex 的[文档钩子](../../.codex/hooks.json)记录回合开始时的文档版本，结束时只检查内容发生变化的 Markdown 和 TeX。重点为表格竖线、错列、公式渲染和乱码。`tmp/documents-qa/hooks/` 保存本地对照缓存及诊断。含公式的 Markdown 可显式运行 `python3 system/scripts/documents_qa.py --render PATH`。详见[增量规则](../../.agents/skills/documents-qa/references/qa-rules.md)。

研究材料归档门由 `wiki_archive_gate.py` 提供。全库模式并行核对来源与独立清单，按路径顺序汇总，单次运行只复用同一版本的哈希。历史定位按[归档约定](../workflows/research-archive.md)核验。创建或修改
`knowledge/sources/` 页面、下载论文/学位论文、保存网页图片或登记私有数据时，
必须让 source 页的 `raw_file` 指向仓库内材料；单文件同时填写 `raw_sha256`，集合
使用 `raw/figures/gpt/learning-daily/<date>-<topic>/manifest.json` 登记每个文件的
路径和 SHA-256。生命周期 hook 在检测到 source 页或 manifest 改动时自动运行有界检查：

```bash
python3 system/scripts/wiki_archive_gate.py check --root . -- path/to/source.md path/to/manifest.json
python3 system/scripts/wiki_archive_gate.py check --root . --full
```

日常核对任务涉及的来源、清单及其直接依赖。`archive_required: true` 登记持续留档责任。全库审计才使用 `--full` 核对所有来源、历史学习清单和 `gpt/query/` 清单，覆盖已留档但尚未形成来源页的材料。缺档须记录真实获取边界。
旧下载器回执单列为 `legacy_receipts_not_archive_validated`，不算通过新清单检查；
新清单使用 `archive_type: research-archive-v1`。详见 `system/workflows/research-archive.md`。

Farmer 只读取 `CODEX_HOME/sessions/**/*.jsonl`，对 Wiki 根目录内的白名单瞬态失败排队一次固定续接消息；状态写入被忽略的 `tmp/farmer/`，不访问 Codex SQLite，也不执行 Git 发布：

有独立 `session_meta.id` 的子代理按自己的 thread ID 分别监控；其 `session_id` 可能是父会话，不能用来合并兄弟线程。仅旧格式缺少 `id` 时回退 `session_id`。multi-agent v2 不接受对子线程的直接 app-server 输入，因此瞬态故障只向父线程排队一次带子 ID/agent path 的恢复通知，由父线程核对既有成果后用原生协作续接。已完成的子代理不因 `notLoaded` 显示而重启；通知接受不等于新 turn 已运行，须另核该线程事件。

父线程没有当前 `task_started` 时，历史子故障标为 `parent-inactive`，不会唤醒已完成、取消或未载入的父任务；待父任务明确恢复后再由其判断是否仍需续接。

```bash
python3 system/scripts/wiki_farmer.py once --root . --dry-run
python3 system/scripts/wiki_farmer.py ensure --root .
python3 system/scripts/wiki_farmer.py status --root .
python3 system/scripts/wiki_farmer.py stop --root .
```

## Docker 内每日学习调度器（历史兼容）

以下每日学习与延期命令仅用于[旧课程追溯](../archives/30-day-learning-20261115.md)。V3 的任务恢复走[开放科研循环](#可选研究循环记录检查)，发布按[检查清单](../../check.md)独立执行。

每日学习不依赖宿主机任务计划。容器启动入口会拉起以下常驻进程；需要检查
下一次触发时间时，在容器内运行：

```bash
python3 system/scripts/run_daily_learning_daemon.py --root /workspace/wiki --dry-run
```

正常常驻运行使用：

```bash
python3 system/scripts/run_daily_learning_daemon.py --root /workspace/wiki
```

daemon 只调用同一容器内的 `run_daily_learning.py`，默认在
`Asia/Shanghai` 每日 16:00 触发；每次 runner 调用都会启动新的 `codex exec`
session，不复用固定 session。`run.json` 保存 `session_id`、
`session_mode: new-session-per-run` 和可直接复制的 `resume_command`；scheduler
事件也记录这些字段。计划已授权网络检索、`danger-full-access` 和 L1–L4 工作；
模型优先级为 `gpt-6-luna/max → gpt-6-sol/high → gpt-6-astra/medium`，GPT-5.6
不再作为 fallback。
不读取 Docker socket、不调用 PowerShell、不创建宿主机 scheduler。`--once` 仅用于容器内显式测试，不能替代常驻调度。

正式 `daily-learning` runner 的默认收束时刻是 `15:00`。正常 16:00 启动时，学习窗口
延续到次日 15:00；15:00 开始收束，并在 15:00–16:00 完成日报、知识回写、验证、回执和
次日提示词准备。无论本次在 15:00 前手动提前启动还是延迟启动，默认都固定为本次
`run_date` 的次日 15:00；只有明确传入 `--until` 才覆盖。receipt 的 `overnight_until`
记录实际截止。
首个 `codex exec`
完成后，runner 在同一 session 内调用 `codex exec resume <session_id>` 发送 continuation
prompt，继续处理下一个高信息增益问题；每轮都核对实时钟快照。问题局部饱和不能单独
结束 schedule：剩余至少 120 分钟时检查当前问题和下一张未完成日卡，可预习恰好一张
Day+1 卡的知识；保持今日 day_index，只记 partial，不计该卡学分，不打开 Day+2。
剩余 90–119 分钟只继续当前问题或做有限预览；不足 90 分钟不再开新来源/日卡。
硬截止后 runner 发一轮 closeout-only continuation。receipt 记录 `overnight_until`、
`continuation_count`、每轮 prompt/事件文件、收束时间快照和逐卡完成审计。continuation 上限
只限制单批计数；达到后 runner 在同一 session 内滚动批次并继续，不因此提前结束。每张完整日卡必须
附至少四项矩阵交付审计与证据/产物定位，Day 7 另需完整评分表和周度 REFLECT。`acceptance`
模式不启用 overnight 续接，也不会推进 substantive day state。

这个 `wiki-daily-learning` 是 Docker 内的 Wiki-local schedule，不会自动出现在
Codex GUI 的 Scheduled 列表中；GUI schedule 由宿主机/应用侧单独管理。要恢复某次
运行，进入同一容器执行回执中的 `resume_command`，例如：

```bash
codex resume <session_id> -C /workspace/wiki -s danger-full-access -a never
```

每次运行即使最终 `failed-verification`，只要 CLI 返回了 session ID，也会保留该
session 和 resume 信息，便于查看对话、定位失败并优化工作流。

如果 runner 自身在 continuation 后异常退出、receipt 仍处于 `running`，或仅因同一
session writer-lock conflict 标为 `failed-verification`，可使用：

```bash
python3 system/scripts/run_daily_learning.py --root /workspace/wiki \
  --mode daily-learning --day-index 9 --resume-receipt \
  outputs/learning-daily/<existing-run-dir>/run.json
```

该入口只接受原 receipt 中的 `session_id`，不会创建替代 Codex session；对
`failed-verification`，只允许精确匹配的 pre-closeout same-session active-writer conflict 重试。
若 Codex app-server 仍持有该 session writer，必须先结束这个**同一 session 的前台 CLI
进程组**并确认锁释放；不得用 SIGKILL 或换新 session 绕过。

若当前交互 session 已亲自完成硬截止 closeout，而 app-server writer 无法交给 headless
`codex exec resume`，应先停掉 run-local session clock、在该 session 内生成并哈希绑定
`interactive-closeout-attestation.json`，再执行：

```bash
python3 system/scripts/run_daily_learning.py --root /workspace/wiki \
  --mode daily-learning --finalize-receipt \
  outputs/learning-daily/<existing-run-dir>/run.json
```

`--finalize-receipt` 要求当前 `CODEX_SESSION_ID` 与 receipt 一致、处于经验证的有效截止后一小时（默认15:00–16:00）
收束窗、run-local clock ledger 已接受 closeout 提醒，attestation 与日报哈希一致，且原
baseline、报告、唯一 writeback、lint、diff 与逐卡验收全部通过；通过后仍由普通 runner 的
state updater 与 next-prompt preparer 推进状态和生成下一卡。此入口不补做缺失的 closeout
turn，也不重置课程 state。

### 已有交互式学习会话的计时监督

手动恢复的交互式 session 没有 foreground runner 时，可使用
`run_learning_session_clock.py` 给**同一 receipt 指定的会话**排队检查点与收束提示：

```bash
python3 system/scripts/run_learning_session_clock.py \
  --root /workspace/wiki \
  --receipt outputs/learning-daily/<name>-run-01/run.json \
  --thread <receipt.session_id> \
  --checkpoint-hours 2 \
  --dry-run
```

先 dry-run 检查时刻表；实际运行去掉 `--dry-run`。该进程同时持有 daemon/runner
两把锁，避免另开重复学习 session；只调用 `codex queue`，不创建 session，不修改
模型、课程 state、run receipt、raw 或 Git。2–3 小时一次检查点，按 receipt 的
run_date 次日 15:00 提醒停止新增研究，15:45 条件提醒，16:00 最多一次逾时提示后退出。
它在本 run 保存 clock-state/events 和每分钟心跳，重启按 event ID 去重；queue exit 0
只证明排队接受，执行需要同会话后续 turn 回执，等待心跳也不计为实际研究时长。
普通 checkpoint 最多保留一条未确认消息：会话处理提示后在本 run 的
`run.json.observed_clock_executions` 记录 `clock_event_id` 和实际处理时刻；未确认期间
后续 checkpoint 合并为 skipped，不继续堆进忙碌会话。15:00 hard-cutoff 提醒独立保留。
消息中的 `queued_snapshot_at` 是入队时间，收到后必须重新核实际时钟。
最终 `status: completed` 会立即停止监督并释放锁；卡内容完成时保持 `status: running`，
不能把卡完成当作整轮关闭。已被 Codex 接受的旧消息不因停止进程自动撤回；收到时若
receipt 已完成，只记录送达，不能重开研究、重复计卡或重启调度。

容器与 Codex app server 必须在线；超时/发送中重启记 acceptance unknown，不盲目重发。
监督器只读本 Wiki 的 `tmp/farmer/state.json`：首次实际启动后、本线程的新鲜取消或
人工处理事件会停止排队；Farmer 正在恢复时暂缓提醒，待运行/完成事件恢复后继续。旧、
过期或损坏快照只记录边界，首次启动时间在重启后保留。前台 Ctrl+C 会停止监督器并
释放锁；用户停止学习时应同时停止该计时进程。它不会自动启动下一日 daemon，下一日
仍须经过当前 run 的收束/课程验收及新 session 启动契约。

### 手动前台定时启动

若 daemon 没有运行，可在容器内手动启动一个前台单次等待器。它会按
`Asia/Shanghai` 的指定日期和时间等待，随后调用相同的日学习 runner，并把等待心跳、
prompt、session ID、resume 命令和退出码追加到
`outputs/learning-milestones/2026-09-one-month-scheduler.jsonl`：

```bash
./system/scripts/run_daily_learning_at.sh \
  --at 'YYYY-MM-DD HH:MM' \
  --prompt-file outputs/learning-daily/prompts/YYYYMMDD-DAYn-topic.md \
  --day-index 2
```

先加 `--dry-run` 可检查 target、prompt 和实际 runner 命令；漏过时间后，只有确认当天
没有重复运行时才加 `--run-now`。等待器持有和 daemon 相同的单实例锁；若 daemon 仍在运行，
它会拒绝启动，避免重复任务。等待器在前台运行，因此要保持当前终端和 Docker 容器存活；
它不能唤醒休眠或停止的主机/容器，也不使用宿主机计划任务。
等待时按 `Ctrl+C` 会取消等待且不标记 runner 已启动；runner 启动后按 `Ctrl+C` 会中断
前台 runner，记录 `manual-waiter-interrupted`，并把 scheduler 状态记为 `failed`/退出码 `130`。
被中断的日报可能只有部分产物；如需继续，先检查当次 `run.json`、事件文件和 session ID。

runner 在日报标题检查之外，还验证 `## Durable knowledge delta` 中唯一的
`knowledge-writeback` JSON 区块：每个 item 必须解析到 `knowledge/` canonical 页面、页内 anchor、`knowledge/sources/` 和 source locator；`updated` 还必须通过运行前后的 knowledge 快照变化检查，`verified-no-op` 必须证明没有变化。该验收失败时不推进 day state，避免“只生成日报、没有知识回写”被计为成功。

每日 prompt、日报和 run directory 使用可回访命名：
`YYYYMMDD-DAYn-english-topic-slug.md`，例如
`20260924-DAY1-baseline-research-contract.md`。文件名使用 ASCII English slug 以
避免脚本和跨平台路径乱码；prompt、日报正文和解释尽量使用中文，`γ`、`HFB`、
`ADO/DCO`、`L3/L4` 等特殊术语保留。

实质 Day N 通过最终验收后，runner 会提前生成 Day N+1 的 ASCII prompt 文件；失败、
acceptance-only 或未计数运行不会推进或生成下一日正式 prompt。

### 显式清单发布辅助工具

`python3 system/scripts/git/git20260905.py --push-pending` 从当前 Gitee `origin/main` 起逐个发布本地 `main` 上已完成的线性提交。每次对同一 SHA 执行 dry-run、非强制 push 和远端核对。中断后重跑可续推。加 `--dry-run` 仅检查队列和试推。遇 WIP、受保护路径、分叉或远端漂移时停止。

`python3 system/scripts/git/git20260905.py --dry-run --manifest <清单.json>` 按清单检查分支、现有索引、受保护哈希和任务文件。
清单须由执行者对照 dirty baseline 逐文件审阅，禁止从全部 dirty 自动授予发布范围。
路径必须是仓库内现存的单个普通文件；目录、符号链接、受保护路径与路径穿越会被拒绝。
中文、空白和引号路径用 Git NUL 状态解析保留，暂存按 literal pathspec 执行。
重命名、复制、冲突或删除需另行审阅处理，不能由该工具猜测授权。

正式清单模式检查一次任务文件，提交后用父提交、树和路径清单对账，随后顺序推送。边界回归命令为
`python3 -m unittest system.tests.test_git_manifest_paths`。
Day19 的旧 `day19_execute_closeout.py` 已退役，不能据其旧“100%就绪”输出授分或发布。

课程解析允许今日卡等待收束门时，同时记录今日partial与恰好Day+1的无学分preview
（例如completed为空、partial为[19,20]）。这不推进学分或next_day_index；
跳卡、第三张partial或Day+2仍被拒绝。正式19完成后改为completed[19]/partial[20]。

## 旧课程的显式延期与一次收束（历史兼容）

默认次日15:00及正常16:00 schedule不变。当前用户明确延期时，使用同run/session、SHA绑定的user override sidecar和原run完整快照；保留原`overnight_until`/`closeout_window_ends_at`，另设effective字段。`wiki_learning_deadline.py`共用解析身份/原快照/授权/绝对时区时间，runner resume/finalize及clock使用同一结果。活动receipt上的`--until`不得静默替换历史；本次用户延期不成为全局默认。

新run在runner锁内分配目录前检查活动receipt；有同项目有效窗口的run则`deferred-existing-run`/75，不新建session、run目录、fallback或学分。旧daemon可能把这次触发记failed，不能宣称schedule时间已自动延后。普通研究与收束仍保原身份。

缺旧`baseline.json`时，仅接受独立SHA绑定的`reconstructed-entry-witness`及原首次快照、历史HEAD/status/ignore与EOL证明；明确记录重构时刻和历史证据局限，不能在收束时重拍快照冒原基线。新run会在session前保存entry baseline。

已有交互式session需要一次closeout时，必须在`acquire_locks(LOCK_PATHS)`作用域内构造Supervisor，真实有效收束小时调用`initialize_one_shot()`，选择event_id=`closeout`并`attempt`一次。不调用start/run/tick，不补发过去checkpoint。首次初始化记录真实now并核Farmer，取消/终止run不入队；timeout或遗留in-flight为unknown，不盲重发。queued只表示broker接受，实际处理与attestation另证。普通loop流程不变。

限定回归：`python3 -m unittest system.tests.test_daily_learning_runner system.tests.test_learning_session_clock system.tests.test_wiki_learning_deadline`；全部使用temporary/fake queue，不执行生产session、queue或课程推进。

## 可选研究循环记录检查

[V3.2 架构](../architecture-updates/2026-12-29-open-ended-research.md)的版本查询为 `python3 system/scripts/wiki_research_go.py --version`，同时显示 Wiki 版本和研究记录格式。省略参数时只读扫描问题和直接关联项目。`frontier --topic 关键词` 收窄线索。选题和轮次结果中的 `expertise` 取自[专业能力索引](../../.agents/skills/research-go/resources.md)，列出可回查的知识页、技能、计算命令与适用条件。实际研究仍需统一查询与原件核验。`screen 表.csv` 逐行核对声明区间，`plan RECORD` 回放判据、在途动作与证据身份。`advance RECORD EVENT` 核对版本后更新一份记录，可加 `--preview` 预演。字段、路径、协作与恢复见[轮次手册](../../.agents/skills/research-go/rounds.md)。调用脚本不能授予 L4 权限。

`python3 system/scripts/wiki_research_cycle.py --root . knowledge/methods/evidence-driven-research-cycle.md` 检查 Markdown 中的 `research-cycle` JSON 或直接 JSON。输入限定本仓库 knowledge/outputs/system/tmp 内；拒绝符号链接越界。检查计划/执行、假设树、失败条件、声明的证据谱系、灵敏度以及开发/确认和评测器的一致性。不执行 action、不读 raw、不验证声明哈希对应的实际字节，也不替代科学审计。

科研回归运行 `python3 -m unittest system.tests.test_research_release system.tests.test_open_research system.tests.test_research_go system.tests.test_research_cycle system.tests.test_agent_ops`。其中包含普通仓库与 linked worktree 的 Git 元数据预检；`wiki_automation_preflight.py` 用 Git 原生命令解析 admin/common 目录后完成写入探针。


## 报告契约与交付核验

`report_qa.py` 提供 check/view/verify/summary/render-pages/registry-check。参数见 `python3 system/scripts/report_qa.py --help`，协议见 `.agents/skills/documents-qa/references/report-contracts.md`。它以固定 ID 关联报告树、节点依赖、输入、图表、科学核验及验收动作，输出绑定实际字节的回执和定向返工清单；不执行任意契约命令。

`report_pdf_qa.py` 使用现有 Poppler 工具读取 PDF 页数、字体、文字与页面边界。渲染页图保存在新建的 tmp 子目录，视觉核验由 Agent 实际完成并登记。最终 QA 与 PDF/页图身份绑定。

`documents_qa.py --delivery PATH ...` 显式覆盖生成物和 `raw/writing/gpt/`、`raw/proposal/` 工作文稿。日常文档检查按文件版本与检查范围复用通过记录，见[增量规则](../../.agents/skills/documents-qa/references/qa-rules.md#增量入口)。发布预检通过 `report_qa.py` 核对所有 active 报告的完整回执。
