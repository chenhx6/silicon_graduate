---
type: system-workflow
graph-excluded: true
operation: scheduled-continuation
updated: 2026-12-29
---

# SCHEDULED CONTINUATION：定时续跑流程

## 适用范围

用于配额刷新后继续、延迟复核、定时检查或其他无人值守任务。它管理的是执行可靠性，不替代摄入、查询、综合或 lint 工作流。

路径规则：遵守 [`system/path-contract.md`](../path-contract.md)。定时任务的报告、回执、调度状态和计划书写入 `outputs/`（计划书用 `outputs/plans/`）；可复用知识必须同步写入 `knowledge/`，不得把 `docs/plans/` 重新作为计划目录。

## 先判断是否应该调度

1. 任务能否现在安全完成？能则不调度。
2. 等待是否超过 1 小时？超过时不得使用 heartbeat。
3. 是否必须准时完成？若是，只有已经验证的常驻或远端执行环境才可承担；本地尽力调度不够。
4. 到期时本机应用、调度服务和电脑能否保持可用？不能确认时，使用 handoff + 用户唤醒。
5. 配额刷新是否只是执行前提？刷新本身不会唤醒任务。

应用开启、电脑持续接电和禁用休眠只是必要的环境检查，不是本地调度成功的充分条件。即使这些条件全部满足，没有实际运行回执仍按“未触发”处理。

## 调度类型

科研型每周自测的科学深度、L3 升级、L4 授权、P0/P1 报告和本地 commit 规则由 `autonomous-research.md` 管理；本文件只管理调度可靠性、回执和恢复。原学习计划的 Docker daemon 说明保留作历史参考，不代表当前存在运行中的定时任务。

### Docker 内每日学习 daemon（历史参考）

> 2026-11-15 归档：30 天学习计划已完成。本节（至下一节“短时同线程续跑”）的 daemon、定时等待器与持续学习时限要求仅用于追溯旧运行，不作为新任务指令。旧 runner 的回执和恢复字段仍可按需解释；新调度须依据当前任务授权另行建立。见 [历史归档](../archives/30-day-learning-20261115.md)。

正常调度由 `system/scripts/run_daily_learning_daemon.py` 负责。它在容器内等待
`Asia/Shanghai` 16:00，调用 `run_daily_learning.py`，每次调用创建新的 Codex session，
并把调度状态、退出码、session ID 和可复制的 resume 命令记录在 Wiki 内。容器启动入口
负责后台拉起 daemon；需要人工检查时只在容器内运行 `--dry-run`。

如果 daemon 已退出，用户可在容器内显式运行
`system/scripts/run_daily_learning_at.sh --at 'YYYY-MM-DD HH:MM' --prompt-file <prompt> --day-index <N>`
启动前台单次等待器。它等待指定时刻后调用相同 runner，并持有 daemon 的单实例锁；若 daemon
正在运行则拒绝启动，避免重复。漏过当天时刻后，只有确认没有同日 runner 后才使用
`--run-now`。它不能唤醒已休眠的主机/容器；终端与容器必须保持运行。Farmer 只处理 Codex
rollout 的允许瞬时失败，不负责唤醒 daemon 或安排每日触发。

等待期间按 `Ctrl+C` 只取消等待。runner 启动后按 `Ctrl+C` 会中断前台进程组；等待器记录
`manual-waiter-interrupted` 并将当日 scheduler 状态置为 `failed`、退出码 `130`。中断任务
的日报或回执可能不完整，续跑前先检查该次 `run.json`、事件文件和 session ID。

该 daemon 提供的是 `wiki-daily-learning` 的 Docker-local schedule，与 Codex GUI
的 Scheduled 列表不是同一个调度对象。Docker 隔离下，容器内 `/root/.codex` 的
CLI session 不会自动注册到宿主机 GUI；`run.json` 和 scheduler JSONL 是本地
schedule 的 canonical session index。用户需要查看某日对话时，在同一容器执行
该回执中的 `resume_command`；GUI 列表中的 schedule 必须由 GUI/宿主机侧另行创建。

正式 daily run 的计划启动时间为 `Asia/Shanghai 16:00`，默认学习窗口延续到次日
`15:00`。首个 `codex exec` 完成后，runner 在同一 session 中使用 `codex exec resume`
发送 continuation prompt，并在每一轮附上当前时刻、硬截止、下一次触发时间和可用时段。
局部问题或来源饱和时先复核候选池：剩余至少 120 分钟时继续当前问题，或在完整交付可
完成的前提下前移到下一张未完成日卡；剩余 90–119 分钟只继续当前问题或有限预览；不足
90 分钟不打开新来源或新卡。`15:00` 停止新增研究并开始收束，`15:00–16:00` 留作日报、
知识回写、验证、回执、下一日提示词和发布。只有候选池及下一张合格课程卡均无高价值路线，
或存在硬阻塞/明确用户停止，才能提前结束；须留下时间、候选卡检查和续接命令。续接次数
上限只按批次计数；达到上限时在同一 session 内滚动批次，不把它当作学习截止。

默认截止时间固定为本次 `run_date` 的次日 `15:00`；15:00 前手动提前启动也仍截止于次日
15:00。只有显式传入 `--until` 才覆盖默认日期。runner 把精确值写入 receipt 的
`overnight_until` 和每轮 continuation prompt；截止后额外调用一次 closeout-only continuation，
在 15:00–16:00 内完成最终核验。课程进度根据日报中连续完整的日卡和逐卡交付审计更新；
预览卡或不完整的请求日不推进 `next_day_index`。下一提示词指向第一个未完成日卡。

### 短时同线程续跑

- 仅限 1 小时内；
- 使用 heartbeat；
- 明确要求 Codex 与电脑保持运行和唤醒；
- 到期后仍须核对运行回执。

### 较长或独立工作区任务

- 使用面向工作区的独立调度，不使用 heartbeat；
- 调度前确认工作区、分支、时区、执行命令和权限；
- 若执行环境仍在本机，明确说明它不能唤醒已关闭或挂起的应用/电脑；
- 必须准时完成时，应改用已验证的远端常驻执行环境，或由用户手动唤醒。

### handoff + 用户唤醒

这是本知识库跨额度窗口的默认方案：

1. 把当前状态、未完成事项、精确续跑命令和验证标准写入 `system/handoff.md`；
2. 运行可在当前额度内完成的检查；
3. 告知用户在额度刷新后发送“继续”；
4. 新会话按 `AGENTS.md` 启动顺序恢复。

## 恢复科研循环

续接已启动的 `research-go` 时先按[开放探索入口](autonomous-research.md#开放探索入口)核实原任务、暂停状态、截止时间、剩余资源与实际产物，用 `python3 system/scripts/wiki_research_go.py plan RECORD` 回读原记录。存在 `pending` 时先查作业标识和核验点，确认实际状态再收取、监控或释放。调度唤醒本身不授予新范围。

续接已授权研究时，按 [L3/L4 每轮决策](autonomous-research.md#l3l4-每轮研究决策与恢复) 回读问题、竞争解释、最后完成动作及未完成动作。先核对输入/代码/评测器身份、已有产物和证据定位，再决定补验、重新建立基线或继续；排队、计划和完成标记不代表实验已执行。失败分支只在记录的复活条件出现时重开；信息增益耗尽则记录停止。可选记录用 `wiki_research_cycle.py` 检查自洽。此入口使用既有调度，不安装新 daemon 或无限循环。

## Wiki local-project automation

The local runner uses `wiki_automation_preflight.py --capabilities-only` at entry. It records existing Git blob IDs for clean knowledge pages and computes IDs for working changes. Earlier SHA-256 baselines remain readable. At closeout it uses `--lint -- PATH ...` once for the report and the changed knowledge pages. Pass ignored manifests explicitly when preparing a publication.

After checking the task files and committed tree, use `python3 system/scripts/git/git20260905.py --push-pending`. It fetches the live tip and publishes each completed commit in order with a dry run, a non-force push and remote verification. The Wiki's standing commit/push authorization permits this after
the publication gate; current instructions such as `不要 push`, `只 commit`
or `只修改` override it. Network or authentication failure leaves the local
content intact and is reported as `final-not-pushed`.

### Farmer session supervision

For Codex sessions that run in this Wiki, the repository-local farmer can watch
public rollout JSONL and queue one continuation after an allowlisted transient
failure. It is an execution aid, not a second scheduler or a guarantee that a
closed application or machine will restart. The farmer must remain scoped to
the Wiki root and must not read Codex SQLite, credentials, raw evidence, or
Git state beyond the read-only session metadata it needs.

Use the no-side-effect probe before starting it:

```bash
python3 system/scripts/wiki_farmer.py once --root . --dry-run
python3 system/scripts/wiki_farmer.py ensure --root .
python3 system/scripts/wiki_farmer.py status --root .
```

Only `server_overloaded`, rate limiting, temporary unavailability, timeouts
and connection resets are recoverable. Authentication, permission, cancel,
context exhaustion and invalid model/parameter errors stop automatic retries
and require the normal handoff path. One pending continuation is kept per
session event and retries use bounded backoff. Stop it with
`python3 system/scripts/wiki_farmer.py stop --root .` before changing the
runtime environment or debugging the supervisor itself.

## Wiki weekly self-test and bounded research expansion

The weekly automation checks evidence quality, internal consistency, P0/P1
risks and competing explanations. Classify each run before opening detailed
evidence as `weekly-learning`, `continuation-audit`, or `maintenance`. Only
`weekly-learning` counts toward the learning cadence; a locator repair, status
reconciliation or repeated verification is a `continuation-audit` unless it
produces new decision-relevant information.

For `weekly-learning`, build a Wiki-local read-only candidate pool before
selecting papers or writing pages. Candidates must pass the hard importance
gate and span coverage dimensions such as nucleus/mass region, physical
mechanism, method/observable, evidence type and source independence. Use two
slots: a continuity slot for a hard P0/P1, new independent evidence or a
decision-changing unresolved issue, and a novelty slot that must use a
non-overlapping coverage area whenever any eligible candidate exists. If no
eligible novelty candidate exists, emit a verified receipt instead of filling
the slot with low-value work. Ignore review history when selecting, ranking,
verifying or publishing work. Resolve actual file overlaps before writing.
Recheck conflicting claims against the originals and record the prior judgment,
new evidence, revised conclusion and remaining uncertainty.

Reconstruct coverage from the latest eight repository-local
`weekly-learning` reports, never from Codex host memory/global/sandbox state.
Do not let the same nucleus/project occupy the novelty slot in consecutive
learning cycles, and cool the same core-source fingerprint for two learning
cycles. Hard P0, new independent primary evidence, substantive source
conflict or an explicit user request may override the cooldown only when the
report records the exception. Rank eligible candidates by scientific impact,
coverage debt, time since last touch, independence gap and expected
information gain; use an ISO-week-seeded random tie-break only among equivalent
candidates. During the migration cycle, the next novelty slot excludes
`131Ce`, Ding 2021, `127Xe` 2020 and `129Ba` 2024 unless an exception is
recorded.

It may actively research at most two important problems per run. The total
number of papers is not capped, but each download must belong to a deduplicated,
finite, directly relevant batch; stop when evidence saturates, information
gain falls, time/validation margin is low, or user access is required. Other
important findings go in the report's `Deferred important issues` section with
pages, evidence gaps, a suggested L3/L4 route and any missing data or
permissions needed for the next run. Every substantive report contains a `Selection
audit` listing the run type, cadence status, candidates/coverage, slot
decisions, source fingerprints and overlap, cooldown exceptions, deferred
reasons, new knowledge and belief revision. Only a task that has actually
started and changed files enters WIP.

For a nuclear-structure question, compare at least one applicable isotope and
one isotone when reliable evidence exists; explain when a comparison is not
physical or not available. L3 may search, obtain lawful full text, audit
locators and ingest evidence through the Nature-first search/downloader
routes. Candidate PDFs enter their dated canonical archive under
`raw/papers/gpt/learning-daily/YYYYMMDD-DAYn-topic/`, are verified in place,
and Agent-managed BibTeX goes only to
`raw/zotero/gpt.bib`; `raw/zotero/wiki-inbox.bib` is read-only and never staged.
Download supplementary information only when a key datum or method is there.
If full text needs login, CAPTCHA or user access, record the DOI, route and
handoff instead of looping or treating HTML as PDF.

Follow the data permissions and L4 criteria in [autonomous research](autonomous-research.md).
For a readiness audit, check existing Wiki
literature/data, level schemes, ADO, linear-polarization information, analyses
and authoritative public data such as NNDC; report the sources, reproducibility,
missing observables/locators and `ready`, `partial` or `not-ready` in
`outputs/l4/<issue>-<date>/report.md`. `partial` or `not-ready` ends only that
issue's expansion; it does not stop the weekly run or disable the automation.
Apply the standing publication authorization and current task restrictions in
`AGENTS.md`. A non-force push requires H3 and repository checks to pass. With no
substantive change it emits only a verified run receipt and creates no empty
commit.

## Safe suspend

当 Codex 发现上下文、token、5 小时额度或执行余量不足，且当前任务无法稳定完成时，立即执行：

1. 停止新增大范围修改；
2. 运行：

   ```bash
   git status --short
   git diff --stat
   git diff --check
   ```

3. 更新 `system/handoff.md`，写明已完成事项、未完成事项、已修改文件、当前风险，以及下一轮可直接执行的续跑提示词；
4. Safe suspend 阶段不得自动 commit/push；恢复后按任务发布门和持续授权决定是否自动完成 commit/push；
5. 告知用户等待额度刷新后发送“继续”。

Safe suspend 是一次受控停点，不是让当前任务自动睡眠并原地恢复，也不会自动创建 automation。若用户后续选择 automation，应把它视为额度刷新后启动的新任务，由该任务读取 handoff 后继续。

## 创建前检查

- [ ] 类型与等待时长匹配；
- [ ] 时区为 `Asia/Shanghai`，日期和时间明确；
- [ ] 一次性任务在界面中显示为一次，不显示“每天”；
- [ ] 工作区和目标线程正确；
- [ ] 到期时的应用/调度服务/电脑可用性已经说明；
- [ ] 已写入失败时的 handoff 和人工恢复路径；
- [ ] 没有使用“保证完成”“无需操作”等超出证据的表述。

如果调度器只能把一次任务编码为类似 `FREQ=DAILY;COUNT=1` 的规则，而界面显示“每天”，应视为表达有歧义，不启用该任务。

## 到期后的回执门

必须核对：

1. 是否生成运行记录；
2. 实际开始和结束时间；
3. 退出状态或错误；
4. 目标文件、提交或报告是否真实存在；
5. Git diff 与 `raw/` 边界是否安全。

只有以上证据成立，才能报告“已执行”或“已完成”。没有运行记录时写“未触发”；有记录但产物未核验时写“已触发、未验证”；不得用预定时间推断执行结果。

一次性任务完成或失败后应删除，避免残留触发。

## 当前用户明确延期的同run兼容路径

默认15:00研究截止与16:00正常启动不变。活动run获明确延期时，保留原receipt timing及原快照，以run-local SHA绑定override登记effective截止；`wiki_learning_deadline.py`验证用户授权文字、run/date/day/session、原snapshot和绝对时间。runner/clock统一使用effective时间门，不用旧CLI `--until`默改历史。下一正常schedule未因此自动改时，有活动run则新run分配前锁内defer，记录真实触发结果而非创建重复session。

交互式单次closeout只在有效截止后一小时内、同session及existing locks内初始化one-shot、选择closeout并真实attempt；不start daemon、补历史execution或重发unknown。queued与实际收束/attestation分开。显式重构baseline仅为兼容已记录的首次快照和可审计历史证据，保留其来源/时刻/局限，禁止收束后拍快照冒entry。具体接口与限定tests见[脚本指南](../scripts/README.md)。
