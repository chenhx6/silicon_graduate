"""Candidate discovery and comparison. All matches require scientific review."""

from __future__ import annotations

import hashlib
import re
import unicodedata
from collections import defaultdict

if __package__:
    from .literature_learning import terms
    from .wiki_lint import is_markdown_separator, markdown_table_cells
    from .wiki_lookup import evidence_text
else:
    from literature_learning import terms
    from wiki_lint import is_markdown_separator, markdown_table_cells
    from wiki_lookup import evidence_text


# These are search neighbourhoods. Sharing a tag never identifies a measurement.
CONCEPTS = {
    "alignment": r"取向宽度|取向参数|布居宽度|(?:sigma|σ)\s*/\s*[IJ]|alignment width",
    "mixing": r"混合比|mixing[- ]ratio|(?-i:δ)(?![₀-₉0-9])|(?<![a-z])delta(?![a-z])",
    "stability": r"稳定性|鲁棒|稳健|敏感性|robust|stability|sensitivity",
    "scan": r"扫描|改变|扰动|遍历|vary|scan|sweep",
    "inverse": r"反演|可识别|不可辨|退化|多解|双解|inverse|identifiab|degenera",
    "response": r"响应|效率|校准|标定|response|efficien|calibrat",
    "gate": r"符合门|门谱|门控|门序|coincidence|gat(?:e|ing)",
    "lifetime": r"寿命|lifetime|decay time",
    "polarization": r"偏振|polari[zs]ation",
    "branching": r"分支比|分支强度|分支比例|branching",
    "dependence": r"同源|共享|协方差|相关性|covariance|correlat|shared",
    "limits": r"未观测|未检出|未见信号|上限|弱支|upper limit|non-detection",
    "assignment": r"能带指认|伴随带|伙伴带|band assignment|partner band",
    "design": r"选角|最优角度|实验设计|角度覆盖|optimal design",
    "disagreement": r"矛盾|冲突|不相容|相反(?!宇称)|反转|不一致|disagree|inconsistent|contradict",
}
PATTERNS = {key: re.compile(value, re.IGNORECASE) for key, value in CONCEPTS.items()}

# A transfer must survive a boundary test before an agent uses it on the target.
TRANSFERS = {
    "inverse": (
        "inverse problems structural identifiability nonunique solutions",
        "参数→未知量，观测及误差→可行集合，响应→前向算子",
        "给两个不同参数相同观测，检查方法是否错误报告唯一解",
    ),
    "alignment": (
        "nuisance parameter profiling coverage boundary",
        "取向参数→干扰量，角组→设计点，允许范围→约束",
        "固定与放开干扰量各验一次，复核边界附近的覆盖假设",
    ),
    "dependence": (
        "correlated measurements common mode uncertainty",
        "共同输入→共享噪声，谱系→相关组，独立项→组内残差",
        "复制一次同源记录，检查独立信息是否虚增",
    ),
    "response": (
        "measurement error calibration inverse response",
        "标定→外部约束，真实量→潜变量，仪器→测量算子",
        "用恒等响应极限回放，再扰动单个标定量",
    ),
    "limits": (
        "censored observations detection limit selection bias",
        "阈值→删失边界，效率→检出概率，背景→观测噪声",
        "令效率趋零，检查未检出是否仍被误判为排除信号",
    ),
    "design": (
        "optimal experimental design model discrimination",
        "候选机制→竞争模型，角组→设计点，计数→资源",
        "令两模型预测完全重叠，检查区分力是否消失",
    ),
    "gate": (
        "selection bias conditional sampling negative control",
        "门条件→选择事件，母样本→未条件化分布，随机窗→负对照",
        "比较无选择和严格选择两种极限，核对样本定义",
    ),
}


def concepts(text):
    normalized = unicodedata.normalize("NFKC", text)
    return {key for key, pattern in PATTERNS.items() if pattern.search(normalized)}


def _topic_text(text):
    text = unicodedata.normalize("NFKC", text).casefold()
    text = re.sub(r"[‐‑–—−_]", "-", text)
    text = re.sub(r"(?<![a-z])gamma(?=[ -](soft|rigid))", "γ", text)
    text = re.sub(r"γ[ -]?(?=[软刚])", "γ", text)
    return " ".join(text.split())


def _mentions(subject, cue):
    word = _topic_text(cue)
    if isotope := re.fullmatch(r"(\d{2,3})([a-z]{1,2})", word):
        mass, element = isotope.groups()
        pattern = rf"(?:{mass} ?{element}|{element}[- ]?{mass})"
    else:
        pattern = re.escape(word)
    # Use ASCII boundaries: Chinese adjacent to GT is fine, "length" is not.
    if re.match("[a-z0-9]", word):
        pattern = r"(?<![a-z0-9])" + pattern
    if re.search("[a-z0-9]$", word):
        pattern += r"(?![a-z0-9])"
    return bool(word and re.search(pattern, subject))


def expertise(root, text):
    """Read the same navigation table as the agent. Hints never rank scientific evidence."""
    guide = root.resolve() / ".agents/skills/research-go/resources.md"
    if not guide.is_file() or guide.resolve() != guide:
        return []
    subject = _topic_text(text)
    hints = []
    for line in guide.read_text(encoding="utf-8").splitlines():
        cells = markdown_table_cells(line)
        if not cells or len(cells) != 6 or cells[0] == "方向" or is_markdown_separator(cells):
            continue
        topic, cues, skills, reading, check, commands = cells
        matched = [cue for cue in cues.split("、") if _mentions(subject, cue)]
        if matched:
            hints.append(
                {
                    "topic": topic,
                    "matched": matched,
                    "skills": re.findall(r"`([\w-]+)`", skills),
                    "pages": re.findall(r"\]\(\.\./\.\./\.\./(knowledge/[\w/-]+\.md)\)", reading),
                    "check": check,
                    "analyzer": re.findall(r"`(\w+)`", commands),
                }
            )
    return hints


def transfers(tags):
    return [
        {"trigger": tag, "query": query, "mapping": mapping, "boundary_test": test}
        for tag, (query, mapping, test) in TRANSFERS.items()
        if tag in tags
    ]


def route_tags(hypothesis):
    route = hypothesis.get("route", {})
    fields = [hypothesis[key] for key in ("claim", "prediction", "minimum_check")]
    fields.extend(route.get(key, "") for key in ("mechanism", "method", "observable"))
    return concepts(" ".join(fields))


def overlap_pairs(routes):
    """Retrieve possible paraphrases by two domain concepts or by explicit facets."""
    seen = []
    matches = []
    for key, hypothesis in routes:
        tags = route_tags(hypothesis)
        route = hypothesis.get("route", {})
        for other_key, other, other_tags in seen:
            common = sorted(tags & other_tags)
            same = [
                field
                for field in ("mechanism", "observable", "method", "context")
                if route.get(field) and route[field] == other.get(field)
            ]
            if len(common) >= 2 or len(same) >= 2:
                matches.append({"ids": [other_key, key], "concepts": common, "shared_fields": same})
        seen.append((key, route, tags))
    return matches


ISSUE = re.compile(
    r"退化|缺失|矛盾|异常|不相容|冲突|不一致|待核|待验证|未解|失败|"
    r"反例|反转|无法区分|未闭合|unresolved|contradict|conflict|missing|anomal",
    re.IGNORECASE,
)
GAP = re.compile(
    r"问题|疑点|缺口|待办|后续|下一步|失败|争议|反例|"
    r"question|evidence gaps?|blockers?|next actions?|failure|open\b",
    re.IGNORECASE,
)
CLOSED = re.compile(r"^(resolved|closed|archived)\b|^已解决|^已关闭|^已归档", re.IGNORECASE)
CHECKBOX = re.compile(r"^[-*+] +\[([ xX])\]\s*(.*)")
ROLE_TASKS = {
    "theory": "从机制与极限情况推导可被反驳的预测",
    "measurement": "用门、响应或谱系解释同一现象，提出负对照",
    "statistics": "查找不可识别性与偏差，给出可推翻它的最小检验",
}


def generation_tasks(question):
    return [
        {
            "role": role,
            "question": question,
            "task": task,
            "read_only": True,
            "return": "one hypothesis with route, source locators and exposure",
        }
        for role, task in ROLE_TASKS.items()
    ]


def _body_lines(text):
    """Keep original line numbers. Ignore examples, closed lists and review metadata."""
    fence = None
    comment = False
    frontmatter = text.startswith("---\n")
    for number, raw in enumerate(evidence_text(text).splitlines(), 1):
        line = raw.strip()
        if frontmatter:
            if number > 1 and line in ("---", "..."):
                frontmatter = False
            continue
        if fence:
            if line.startswith(fence) and not line.strip(fence[0]):
                fence = None
            continue
        if found := re.match(r"^(`{3,}|~{3,})", line):
            fence = found[1]
            continue
        if comment or line.startswith("<!--"):
            comment = "-->" not in line
            continue
        yield number, line


def _passages(text, questions):
    heading = ""
    closed = 0
    for number, line in _body_lines(text):
        if title := re.match(r"^(#+)\s+(.+)", line):
            depth = len(title[1])
            heading = title[2]
            if closed and depth <= closed:
                closed = 0
            if not closed and CLOSED.search(heading):
                closed = depth
            continue
        if not line or closed or line.startswith(">"):
            continue
        box = CHECKBOX.match(line)
        if box:
            if box[1] == " " and box[2]:
                yield number, box[2], "open"
        elif (
            not questions
            and (ISSUE.search(line) or GAP.search(heading))
            and not re.fullmatch(r"[-: |]+", line)
            and len(line) >= 8
        ):
            yield number, line, "signal" if ISSUE.search(line) else "gap"


def short_question(text):
    # Send the question without the historical answer to the first generation pass.
    match = re.search(r"[？?]", text)
    return text[: match.end()] if match else text


def question_topic(text):
    """Use the question's topic tags for reading hints without exposing prior answers."""
    question = short_question(text)
    scope = re.search(r"[;；(（]\s*scope\s*[:：]\s*([\w./+≈-]+)", text[len(question):], re.I)
    return f"{question} {scope[1]}" if scope else question


LINKS = re.compile(r"\[\[([^]|#]+)")


def project_links(questions):
    """One hop from open items only, restricted to plain Wiki page names."""
    return sorted(
        {
            ref
            for _, text, _ in _passages(questions, True)
            for ref in LINKS.findall(text)
            if re.fullmatch(r"[\w-]+", ref)
        }
    )


def frontier(pages, topic="", limit=10, offset=0):
    """Rank a live, bounded set of pages. Repeated mentions retain all locators."""
    keywords = set(terms(topic))
    requested = concepts(topic)
    candidates = {}
    for path, content in pages.items():
        for number, text, kind in _passages(content, path == "knowledge/questions.md"):
            tags = concepts(text)
            common = keywords.intersection(terms(text))
            if topic and not (common or requested & tags or topic.casefold() in text.casefold()):
                continue
            key = " ".join(text.split())
            if key not in candidates:
                candidates[key] = {
                    "id": hashlib.sha256(key.encode()).hexdigest()[:16],
                    "text": text,
                    "kind": kind,
                    "locators": [],
                    "concepts": sorted(tags),
                    "matched": sorted(common | (requested & tags)),
                    "links": list(dict.fromkeys(LINKS.findall(text))),
                    "transfer": transfers(tags),
                }
            item = candidates[key]
            item["locators"].append(f"{path}:{number}")
            if kind == "open":
                item["kind"] = kind
    ranked = sorted(
        candidates.values(),
        key=lambda item: (
            -len(item["matched"]),
            "disagreement" not in item["concepts"],
            item["kind"] != "open",
            not item["links"],
        ),
    )
    groups = defaultdict(set)
    variants = defaultdict(list)
    for item in ranked:
        for tag in item["concepts"]:
            groups[tag].update(loc.rsplit(":", 1)[0] for loc in item["locators"])
        variants[short_question(item["text"])].append(item["id"])
    shown = ranked[offset : offset + limit]
    return {
        "scope": list(pages),
        "total": len(ranked),
        "offset": offset,
        "candidates": shown,
        "same_question": [ids for ids in variants.values() if len(ids) > 1],
        "cross_page_leads": {tag: sorted(paths) for tag, paths in sorted(groups.items()) if len(paths) > 1},
        "generation_tasks": generation_tasks(short_question(shown[0]["text"])) if shown else [],
    }
