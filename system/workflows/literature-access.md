---
type: system-workflow
graph-excluded: true
updated: 2026-12-29
---

# 文献检索与访问配置

## Web of Science

用户于 2026-10-24 授权接入 Web of Science。凭据保存在仓库内 `raw/personal/.env`，该文件由 Git 忽略。文档、回执和命令行参数只记录变量名，不记录值。当前配置两把 Starter API key：

- `WEB_OF_SCIENCE_API_KEY_Institutional_Member_Plan`（优先）：5 req/s，5000 req/day
- `WEB_OF_SCIENCE_API_KEY_Free_Trial_Plan`（fallback）：1 req/s，50 req/day

Expanded API 未订阅，不可用。

`system/scripts/run_paper_search_mcp.py` 在现有 Paper Search MCP 启动器之前运行，将 WoS key 映射为插件读取的 `WOS_API_KEY`。优先使用已有非空 `WOS_API_KEY`，其次从 dotenv 读取 `WEB_OF_SCIENCE_API_KEY_Institutional_Member_Plan`，若为空再 fallback 到 `WEB_OF_SCIENCE_API_KEY_Free_Trial_Plan`。只解析白名单变量，不执行 `.env`。

同一包装器还按白名单读取 `ELSEVIER_API_KEY`，其它 dotenv 项不会加载。Springer 的两个变量分别映射为插件读取的 `SPRINGER_API_KEY` 与 `SPRINGER_OPENACCESS_API_KEY`。本地 MCP 配置的 `paper-search-nodejs` 使用以下结构（路径替换为实际安装位置）：

```toml
[mcp_servers.paper-search-nodejs]
command = "/usr/bin/python3"
args = ["<wiki>/system/scripts/run_paper_search_mcp.py", "<paper-search-install>/launch_mcp.py"]
```

已运行的 MCP 进程不会热加载；新会话或重启该 MCP 后生效。2026-10-29 实测两把 key 均通过 Starter API 验证（HTTP 200，返回有效 JSON）；Expanded API 未订阅，不可用。去凭据回执见 [权限测试](../../outputs/literature-acquisition/20261024-webofscience-api-permissions-072448.json)。

## 检索路由

- 文献发现、原件使用与准备获取先走 [local-literature-archive](local-literature-archive.md)
  本地预查；外部发现具体 DOI/题名后、下载前再核对，复用已验证原件。索引不完整
  或外部 403 不证明本地无全文；本地不足再沿用下列外部路由，get-paper 接口保持不变。

- 核结构文献可用 `nature-academic-search` 查询 Crossref 和 arXiv，也可通过项目内的 [get-paper](../../.agents/skills/get-paper/SKILL.md) 检索、拉取与核对版本。需要 WoS 收录信息、引用计数或补充检索时，先核实运行环境已加载 `paper-search-nodejs.search_webofscience`，默认 `apiProduct: "starter"`。缺少外部启动器时直接使用可用的文献入口，另记 WoS 覆盖缺口。
- 示例参数：`{"query":"DO=10.1103/PhysRevC.100.024314","maxResults":1,"apiProduct":"starter","discoverAccess":false}`。不要把密钥放入工具参数。
- 引用计数记录数据库、查询时间和论文 DOI/UID；不同库计数不直接合并。Starter 的检索及计数不代表拥有完整引文关系权限。
- Expanded API 未订阅，不可用；不要调用 Expanded endpoint 或 `get_webofscience_related_records`。
- 遇到 401/403，记录认证或权限失败并换用 Crossref、arXiv、OpenAlex 等可用入口；429 按服务限流退避，不反复消耗额度。

## 下载前查重

- [get-paper](../../.agents/skills/get-paper/SKILL.md) 的 `fetch`、`search --fetch-top` 和原始响应模式共用作品锁。锁内先查 `wiki_lookup.find`，核对 `found-usable`、`main`、身份、版本、路径和 PDF 完整性。无 DOI 的候选需题名、作者列表和出版版信息吻合。明示 arXiv 修订号时按该版核对。需要出版版、源码、勘误或特定补件时分别检查缺件。
- [Bethge 下载器](../scripts/day17_bethge_archive_member.py) 按论文 DOI `10.1515/zna-1966-0727` 和已登记的 ZIP 成员 SHA-256 核验。原件或临时副本命中时跳过 Range 请求。
- [下载辅助模块](../scripts/paper_download.py) 在 `tmp/runs/paper-download/` 保存锁和临时回执。并发等待者获取锁后重查，回执指向的元数据和文件树须通过哈希核验。成功写入 `raw/` 后调用 `wiki_refresh.notify`，传入仓库相对路径。`tmp/` 中的下载仍需按[研究归档流程](research-archive.md)归档，归档写入方负责通知。
- Paper Search MCP 启动器仅配置服务进程。对 MCP、外部 `nature-downloader` 和浏览器获取，调用前用 `wiki_lookup.find` 核对候选及所需版本和附件，获取后对照实际文件、来源、哈希与归档记录回放。缺少调用记录时将检查顺序记为未知。

## Elsevier（2026-10-26）

用户提供的 `ELSEVIER_API_KEY` 位于仓库内 `raw/personal/.env`（不是根目录 `personal/.env`）。已接入三处：

- Paper Search MCP：由 `run_paper_search_mcp.py` 在启动时读取并传给 ScienceDirect/Scopus 适配器。
- `nature-downloader`：通过自带 `configure_credentials.py set elsevier --stdin` 写入本机 `~/.config/lit-dl/credentials.json`，权限 `0600`。
- Academic Search MCP：本机 `~/.config/pybliometrics.cfg` 已配置，权限 `0600`，补齐此前缺配置的 ScienceDirect/Scopus 路线。

后两者为私有配置副本，更换 dotenv 中的 key 后应同步更新；不得把密钥放入命令参数、Wiki 文档或 Git。2026-10-26 应用户要求实测：Larsson1978 的文章 META 返回 200，PDF 接口返回 200/application/pdf 且 `%PDF-` 文件头有效（仅探测开头，未重复下载全文）；Scopus DOI 检索返回 200、1 条结果。结果仅覆盖该论文和所测接口，不代表全部全文或其它 Scopus 产品权限；配额头当时报告 limit/remaining 均为 20000，不能解读成每日限额。详见 [权限回执](../../outputs/literature-acquisition/20261026-elsevier-api-permissions.json)。新启动 MCP 已实测识别密钥，pybliometrics 本地初始化通过；正在运行的每日学习进程未重启。

## Springer Nature（2026-10-27）

用户提供了 `SPRINGER_META_API_KEY` 与 `SPRINGER_OPEN_ACCESS_API_KEY`，已接入 Paper Search MCP；`nature-downloader` 私有凭据按服务写入 `~/.config/lit-dl/credentials.json` 的 `springer_nature.metadata_api_key` 与 `springer_nature.openaccess_api_key`，权限 0600。旧的通用 `springer_nature.api_key` 已移除，避免把 Meta key 当成 Full Text 授权。两把 key 不写入 Wiki。

Paper Search MCP 的 GitHub 来源 `Dianel555/paper-search-nodejs` 当前固定到 `de5a35d`；源码重建后的 `dist/` 已同步，Wiki 专用 `launch_mcp.py` 包装器保持在安装目录之外的本地改动，不被上游覆盖。

实测 `https://api.springernature.com/meta/v2/json` 与 `https://api.springernature.com/openaccess/json` 各一次，均 HTTP 200，分别返回 1 条记录；查询词为 `keyword:nuclear`。本次响应没有账户额度头。用户提供的账户配额为 **500 hits/day、100 hits/min**；这条配额信息来自用户，不是响应头推断。Paper Search 代码内置约 3 次/分钟和 5000/日的本地保护计数，属于客户端保护，实际调用仍应遵守账户的 100/min、500/day。权限回执见 [Springer 测试](../../outputs/literature-acquisition/20261027-springer-api-permissions.json)。

Meta/OA 检索成功不等于任意 Springer 论文均有 PDF 权限；全文仍需文章级 OA、JATS/API 返回或合法机构访问。Nature downloader 的 metadata/openaccess 校验均返回 HTTP 200；没有 `fulltext_api_key`，因此不宣称 Springer Full Text API 已开通。新 MCP 进程加载配置，旧进程不热加载。

## ORCID、CORE 与 IEEE（2026-10-31）

`raw/personal/.env` 中的个人研究检索设置由
`system/scripts/personal_api_env.py` 以白名单方式读取。`USER_ORCID` 同时暴露为
`USER_ORCID` 和 `ORCID_ID`，供作者身份解析或下游检索器使用；`CORE_API_KEY` 以原
变量名传递，`IEEE_METADATA_API_KEY` 同时提供为 `IEEE_METADATA_API_KEY` 和常见别名
`IEEE_API_KEY`。已有环境变量优先于 dotenv，dotenv 内容不会被执行。

三项配置的最小联网检查使用：

```bash
python3 system/scripts/personal_api_preflight.py
```

它访问 ORCID record、CORE works search 和 IEEE Xplore article search，各只取一条
测试结果，并将去凭据回执保存到 `outputs/literature-acquisition/`。CORE 请求带固定
的识别性 `User-Agent`；这避免默认 Python 客户端指纹被站点边缘防护拦截。该预检只
证明当前凭据和接口在本次运行中可用，不代表全文权限、长期配额或任意查询都已授权。

## Paper Search 下载目录

插件对下载目录的限制随安装版本和启动器而定。启用前核实启动器实际存在、能识别工作目录设置，并以执行结果检查 `savePath`。

包装器将 `WIKI_PAPER_SEARCH_WORKDIR` 指向仓库内的 `raw/papers/gpt/query`。按主题将 `savePath` 定位到该目录下的 `YYYYMMDD-<topic>/`，先复用已有同版文件，再核对实际下载路径、首页、题名、标识与哈希。旧课程 `learning-daily/` 保留历史原件。

## 全文访问与归档

开放探索根据[本次任务范围和数据授权](autonomous-research.md#开放探索入口)自主查找正文、补充材料及必要的数据和代码。关键输入或方法仅见于补件时，使用可用下载器的附件选项并核对实际取得物。只取得题录、摘要或失败响应时注明访问边界。旧课程的资源约定见[历史归档](../archives/30-day-learning-20261115.md)。

WoS 用于发现文献、书目核对和授权范围内的引文信息，不提供出版商全文访问授权。取得 DOI/出版商链接后按既有 Nature-first 流程补查 Scholar，使用 `nature-downloader` 获取公开或已有授权的全文。按[研究材料留档](research-archive.md)核验候选 PDF 和关联原件。去凭据获取记录保存到 `outputs/literature-acquisition/`。科学结论仍回到原文和 `knowledge/sources/`。
