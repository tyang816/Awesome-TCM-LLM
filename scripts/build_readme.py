#!/usr/bin/env python3
"""Build README.md, README_EN.md, wiki catalog pages, and data/catalog.json."""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Please install PyYAML: pip install pyyaml", file=sys.stderr)
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[1]
CATALOG_YML = ROOT / "data" / "catalog.yml"
CATALOG_JSON = ROOT / "data" / "catalog.json"
I18N_EN_YML = ROOT / "data" / "i18n_en.yml"
README_ZH = ROOT / "README.md"
README_EN = ROOT / "README_EN.md"
WIKI_DIR = ROOT / "wiki"

SITE_ZH = "https://tyang816.github.io/zh/"
SITE_EN = "https://tyang816.github.io/"
DEFAULT_PORTAL = "https://tcmlm.cn/"
PORTAL_ZH = "https://tcmlm.cn/"
WIKI_HOME = "https://github.com/tyang816/Awesome-TCM-LLM/wiki"

DATASET_SECTION_ORDER_ZH = [
    "公开资料整理",
    "中药组方 / 提取物",
    "临床结构化 / 处方",
    "通用中文医疗",
    "东亚传统医学",
    "原始书籍 / 预训练语料",
    "评测基准",
    "考试数据集",
    "指令/对话数据集",
    "知识图谱",
]

HF_SECTION = "Hugging Face 开源模型（精选）"

SECTION_EN = {
    "公开资料整理": "Curated lists",
    "中药组方 / 提取物": "Formula / extract databases",
    "临床结构化 / 处方": "Clinical structured / prescription sets",
    "通用中文医疗": "General Chinese medical data",
    "东亚传统医学": "East Asian traditional medicine",
    "原始书籍 / 预训练语料": "Books / pretraining corpora",
    "评测基准": "Benchmarks",
    "考试数据集": "Exam datasets",
    "指令/对话数据集": "Instruction / dialogue datasets",
    "语料/指令": "Retrieval training corpora",
    "知识图谱": "Knowledge graphs",
    "Hugging Face 开源模型（精选）": "Hugging Face models (selected)",
    "其他": "Other",
}

LINK_LABEL_EN = {
    "原刊题名": "Original title",
    "原刊目录": "Journal contents",
    "VJOL 期目": "VJOL issue",
    "DOI解析": "DOI resolver",
    "个人简历": "CV",
    "主讲人简介": "Speaker bio",
    "产品页": "Product",
    "会议记录": "Conference",
    "初次发布": "Online first",
    "医院报道": "Hospital report",
    "医院资料": "Hospital",
    "原刊": "Journal page",
    "原刊旧址": "Legacy journal link",
    "发布报道": "Launch coverage",
    "发布记录": "Release",
    "发明人": "Inventors",
    "国家科技期刊平台": "National journal portal",
    "天池条目": "Tianchi entry",
    "学位点报告": "Program report",
    "学术活动": "Academic event",
    "学者档案": "Researcher profile",
    "学院名录": "School directory",
    "官方PDF": "Official PDF",
    "官方全文": "Publisher full text",
    "实验室": "Laboratory",
    "导师页": "Supervisor profile",
    "引文定位": "Citing paper",
    "当期目录": "Issue contents",
    "教师资料": "Faculty profile",
    "教师页": "Faculty profile",
    "数据库": "Database",
    "旧入口": "Legacy link",
    "旧链接": "Legacy link",
    "期刊题录": "Journal record",
    "机构库": "Repository",
    "机构报道": "Institution",
    "机构简介": "Institutional profile",
    "正式卷期": "Issue of record",
    "研究一": "Study 1",
    "研究二": "Study 2",
    "研究生院": "Graduate school",
    "程序": "Code",
    "结构化摘要": "Structured abstracts",
    "英文页": "English page",
    "论文首页": "First page",
    "课程记录": "Course",
    "课题表": "Project list",
    "院系名录": "Department",
    "院系报道": "Department news",
    "项目报道": "Project report",
    "项目记录": "Project record",
    "预注册": "Registration",
    "高校报道": "University report",
    "高校简介": "University profile",
    "同族记录": "Patent family",
    "国家中医药管理局": "NATCM",
    "期刊": "Journal",
    "权重": "Weights",
    "相关论文": "Related paper",
    "配套资料": "Companion resources",
    "DPO 说明": "DPO notes",
    "PPO 说明": "PPO notes",
    "全文": "Full text",
    "五维评测": "Five-domain benchmark",
    "团队研究": "Team research",
    "数据 DOI": "Dataset DOI",
    "校方报道": "University report",
    "版本说明": "Version notes",
    "修订版": "Revised version",
    "撤回说明": "Withdrawal notice",
    "申请表": "Application forms",
    "项目介绍": "Project overview",
    "2026 博士目录": "2026 doctoral catalogue",
    "2027 招生目录": "2027 admissions catalogue",
    "候选来源": "Candidate records",
    "功效数据": "Efficacy annotations",
    "同作者方剂表": "Formula table by the same authors",
    "处理工具": "Processing tools",
    "旧版页面": "Earlier release",
    "来源": "Source",
    "衍生数据": "Derived dataset",
    "配套数据": "Companion data",
    "第三方教材子集": "Third-party textbook subset",
    "方书": "Formula books",
    "医案": "Case histories",
    "本草": "Materia medica",
    "针灸": "Acupuncture",
    "医集": "Collected works",
    "诊断": "Diagnosis",
    "妇儿": "Obstetrics and paediatrics",
    "工具书": "Reference works",
    "养生": "Health preservation",
    "外科": "Surgery",
    "数据许可": "Data licence",
    "数据存档": "Data archive",
    "期刊论文": "Journal article",
    "期刊配套项目": "Journal companion project",
    "项目说明": "Documentation",
    "2026 版": "2026 edition",
    "第三方图格式": "Third-party graph",
    "项目": "Project",
    "评分模型": "Scoring model",
    "版本 DOI": "Version DOI",
    "旧仓库（本次无法访问）": "Old repository (unavailable)",
    "英文原书": "English original",
    "标准详情": "Standard details",
    "概念DOI": "Concept DOI",
    "版本记录": "Version history",
    "数据 v2": "Data v2",
    "数据 v1": "Data v1",
    "文件目录": "Files",
    "2020通知": "2020 notice",
    "2023通知": "2023 notice",
    "2025通知": "2025 notice",
    "方剂": "Formulas",
    "任务许可": "Task licence",
    "源数据说明": "Source data notes",
    "下载": "Download",
    "许可": "Licence",
    "原始文件": "Original files",
    "版本DOI": "Version DOI",
    "另一次存档": "Other deposit",
    "另一镜像": "Other mirror",
    "版本总览": "Versions",
    "分藏说明": "Collection locations",
    "指南": "Guide",
    "条款": "Terms",
    "机构": "Institution",
    "数据与代码": "Data and code",
    "会议": "Conference",
    "配套论文": "Related paper",
    "Zenodo 同名记录": "Zenodo record with the same title",
    "原书目录": "Original catalogue",
    "馆藏": "Library",
    "各版记录": "Versions",
    "前一版": "Previous version",
    "数据论文": "Data paper",
    "预测结果": "Predictions",
    "第 1 版": "Version 1",
    "关联论文": "Related study",
    "开放论文": "Open article",
    "初版": "First edition",
    "版本比较": "Compare versions",
    "配套项目": "Related project",
    "配套工具": "Companion tool",
    "WHO 原书": "WHO publication",
    "馆藏原书": "Library copy",
    "馆藏 DOI": "Library DOI",
    "系列 DOI": "Concept DOI",
    "项目发布": "Project release",
    "国书目录": "Kokusho catalogue",
    "会议目录": "Proceedings",
    "更正题录": "Correction record",
    "数据库论文": "Database paper",
    "发布版本": "Release",
    "对读本": "Comparison copy",
    "数字化公告": "Digitisation notice",
    "分藏日文说明": "Collection history (Japanese)",
    "使用说明": "Usage terms",
    "馆藏条款": "Library terms",
    "书目": "Bibliography",
    "论文": "Paper",
    "更正": "Correction",
    "补充材料": "Supplement",
    "发布页": "Repository",
    "代码": "Code",
    "灵丹代码": "Lingdan code",
    "模型": "Model",
    "评测代码": "Evaluation code",
    "评测数据": "Evaluation set",
    "训练数据": "Training data",
    "部分训练数据": "Training subset",
    "检索数据": "Retrieval data",
    "排序数据": "Reranking data",
    "排序模型": "Reranker",
    "向量模型": "Encoder",
    "相关模型": "Related model",
    "同题方案": "Related protocol",
    "同题结果": "Related report",
    "研究数据": "Study data",
    "数据集": "Dataset",
    "链接": "Link",
    "DOI": "DOI",
    "预训练数据": "Pretrain data",
    "SFT数据": "SFT data",
    "指令数据": "Instruction data",
    "网站": "Website",
    "原网站": "Original site",
    "新闻": "News",
    "数据": "Data",
    "资料": "Resources",
    "榜单": "Leaderboard",
    "平台": "Platform",
    "相关 MedCare": "Related MedCare",
    "GGUF": "GGUF",
    "JMIR": "JMIR",
    "ScienceDirect": "ScienceDirect",
    "正式发表": "Published",
    "arXiv": "arXiv",
    "预印本": "Preprint",
    "课程": "Course",
    "学院": "School",
    "智慧树": "Zhihuishu",
    "专利": "Patent",
    "公开": "Publication",
    "授权": "Grant",
    "Base": "Base",
    "7B": "7B",
    "总目录": "Topic directory",
    "获取说明": "Access instructions",
    "评测": "Evaluation",
    "团队说明": "Team report",
    "配套模型": "Associated model",
    "识别演示": "Recognition demo",
    "HF 另版": "Other HF release",
    "分割": "Segmented",
    "分割与增强": "Segmented and augmented",
    "增强": "Augmented",
    "未划分": "Unsplit",
    "未划分与分割": "Unsplit, segmented",
    "未划分与裁剪": "Unsplit, cropped",
    "相关图像": "Related images",
    "早期版本 DOI": "Earlier release DOI",
    "模型发布": "Model release",
    "官网": "Website",
    "ModelScope": "ModelScope",
    "新闻稿": "Press",
    "2.0论文": "2.0 paper",
    "CBLUE任务": "CBLUE tasks",
    "说明": "About",
    "关于": "About",
    "介绍": "About",
    "数据中心": "Data",
    "中心介绍": "About",
    "目录": "Catalogue",
    "汉方列表": "Formulas",
    "药局方生药": "Crude drugs",
    "药材": "Herbs",
    "处方": "Formulas",
    "病证": "Patterns",
    "药材目录": "Herbs",
    "主页": "Homepage",
    "招生": "Admissions",
    "团队": "Group",
    "简介": "Profile",
    "招聘": "Jobs",
    "论坛": "Forum",
}

SEMANTIC_TAGS = {
    "model",
    "open-weights",
    "multimodal",
    "agent",
    "rag",
    "kg",
    "benchmark",
    "evaluation",
    "dataset",
    "sft",
    "corpus",
    "general-medical",
    "history",
    "product",
    "policy",
    "tool",
    "ancient-books",
    "herbal",
    "survey",
    "reasoning",
    "prescription",
    "extract",
    "plm",
    "patent",
    "dead-site",
    "site-issue",
    "east-asian-tm",
    "course",
}

# First match wins for leftover papers. `model` is reserved for named LLMs / products.
PAPER_CATEGORY_RULES = [
    ("eval", lambda tags: "benchmark" in tags or "evaluation" in tags),
    ("agent", lambda tags: "agent" in tags),
    ("multimodal", lambda tags: "multimodal" in tags),
    ("rag_kg", lambda tags: bool({"rag", "kg", "knowledge-graph"}.intersection(tags))),
    ("prescription", lambda tags: "prescription" in tags or "herbal" in tags),
    ("extract", lambda tags: "tool" not in tags and bool({"extract", "ner", "extraction", "plm"}.intersection(tags))),
    ("tool", lambda tags: "tool" in tags),
]

PAPER_LINK_KEYS = ("论文", "DOI", "正式发表", "arXiv", "Paper", "Published")
CODE_LINK_KEYS = ("代码", "Code", "灵丹代码")
WEIGHT_LINK_KEYS = ("模型", "Model", "GGUF")

# Lists longer than this nest by year inside a section fold.
FLAT_LIMIT = 12

COURSE_TOPICS = {
    "digital": ("人工智能与数据科学", "AI and data science"),
    "start": ("入门与健康教育", "Introductions and health education"),
    "diagnosis": ("四诊、辨证与研究方法", "Examination, patterns and research methods"),
    "classic": ("经典与医古文", "Classics and medical Chinese"),
    "writing": ("历史、地域与语言", "History, regions and languages"),
    "clinic": ("临床课程与护理", "Clinical subjects and nursing"),
    "materia": ("药材、方剂与用药安全", "Materia medica, formulas and safety"),
    "pharm": ("炮制、药剂与化学", "Processing, pharmaceutics and chemistry"),
    "movement": ("针灸、推拿与导引", "Acupuncture, tuina and movement"),
}
COURSE_FORMS = {
    "program": ("微专业培养方案", "Microprogramme"),
    "research": ("独立研究课", "Independent research"),
    "syllabus": ("教学大纲", "Syllabus"),
    "series": ("系列慕课", "MOOC series"),
    "lecture": ("讲座预告", "Lecture notice"),
    "mooc": ("在线课程", "Online course"),
    "general": ("通识课介绍", "Course announcement"),
    "training": ("专题培训", "Training course"),
}
COURSE_DATES = {
    "term": ("所列学期", "Listed term"),
    "announced": ("校方报道", "University report"),
    "document": ("文件发布", "Document date"),
    "checked": ("核查年份", "Year checked"),
    "launch": ("平台上线", "Platform launch"),
    "listing": ("目录年份", "Catalogue year"),
    "meeting": ("讲座安排", "Scheduled lecture"),
    "cohort": ("适用年级", "Cohort"),
    "academic": ("学年学期", "Academic term"),
}


def course_guide_url(lang: str) -> str:
    return PORTAL_ZH + ("en/" if lang == "en" else "") + "topics/ai-courses/"


def course_topic(entry: dict) -> str:
    """Earlier teaching outlines predate the course_info record."""
    meta = entry.get("course_info")
    if meta:
        return meta["category"]
    tags = set(entry.get("tags", ()))
    if tags.intersection({"acupuncture", "tuina", "meridian"}) or any(t in entry["name"] for t in ("针灸", "推拿")):
        return "movement"
    if "炮制" in entry["name"]:
        return "pharm"
    if "汉方" in entry["name"]:
        return "clinic"
    if entry["id"] == "lecture-gu-multimodal-discourse":
        return "digital"
    return "diagnosis" if "诊断" in entry["name"] else "other"


def course_cell(value: str) -> str:
    return " ".join(str(value).split()).replace("|", "&#124;").replace("<", "&lt;")


def course_date(entry: dict, lang: str) -> str:
    info = entry.get("course_info") or {}
    en = lang == "en"
    if not info:
        return ("Index year" if en else "原索引年份") + " " + str(entry["year"])
    label = COURSE_DATES[info["date_basis"]][int(en)]
    if info.get("term_code"):
        return f"{label} {info['term_code']} · {entry['year']}"
    when = str(entry.get("date") or entry["year"]).replace(".", "-")
    if info.get("end"):
        when += (" to " if en else " 至 ") + info["end"]
    if info["date_basis"] == "term" and not info.get("end"):
        when += " (end unconfirmed)" if en else " 起，结束日期待核"
    return f"{label} {when}"


def course_line(entry: dict, lang: str, i18n: dict) -> str:
    en = lang == "en"
    info = entry.get("course_info") or {}
    entry = apply_i18n(entry, i18n) if en else entry
    title = display_name(entry, lang) if en else info.get("title", entry["name"])
    summary = entry["summary_en" if en else "summary_zh"]
    primary = info.get("source") or next(iter(entry["links"].values()))
    url = primary.replace("(", "%28").replace(")", "%29")
    label = course_cell(title).replace("[", "&#91;").replace("]", "&#93;")
    source = [f"[{label}]({url})"]
    details = []
    if info:
        schools = info.get("institutions_en") if en else entry.get("orgs")
        if schools:
            source.append(course_cell((" · " if en else "、").join(schools)))
        if info.get("original_title") and info["original_title"] not in title:
            source.append(course_cell(info["original_title"]))
        platform = info["provider_en" if en else "provider"]
        label = COURSE_FORMS[info["format"]][int(en)]
        details.append(course_cell(platform if info["format"] == "mooc" else label))
        if info.get("code"):
            code = info["code"] + (" " + info["section"] if info.get("section") else "")
            details.append(course_cell(code))
        if info.get("platform_listing") and "国家平台 " in entry["name"]:
            details.append(("Listing " if en else "目录编号 ") + course_cell(info["platform_listing"]))
        if info.get("offering_id"):
            details.append(("Offering " if en else "班次 ") + course_cell(info["offering_id"]))
        if info.get("name_basis") in ("speaker", "team-lead"):
            role = {"speaker": ("主讲", "Speaker"), "team-lead": ("课程负责人", "Team lead")}
            source.append(role[info["name_basis"]][int(en)] + " " + course_cell(info["listed_names"][0]))
        if info.get("name_basis") == "teaching":
            teachers = info["listed_names"]
            if len(teachers) <= 3:
                source.append(course_cell((" · " if en else "、").join(teachers)))
            else:
                source.append(course_cell(teachers[0]) + (" et al." if en else "等"))
    details.append(course_date(entry, lang))
    if info.get("first_listed") and info["first_listed"] != str(entry.get("date", "")).replace(".", "-"):
        details.append(("Earliest run found " if en else "最早查到 ") + info["first_listed"])
    if info.get("hours_basis") == "sum":
        note = " hours, added from rows" if en else " 学时，按分项相加"
        details.append(str(info["teaching_hours"]) + note)
    if info.get("discrepancy") == "required-credit-subtotal":
        details.append("Required credits differ in the table" if en else "必修课明细与小计不符")
    if info.get("discrepancy") == "notice-after-first-term":
        details.append("The listed schedule predates the notice" if en else "课程表首学期早于简章发布日期")
    return f"| {'<br>'.join(source)} | {'<br>'.join(details)} | {course_cell(summary)} |"


WIKI_NEWS = "wiki/News.md"
WIKI_SURVEYS = "wiki/Surveys.md"
WIKI_PATENTS = "wiki/Patents.md"
WIKI_PATENTS_EN = "wiki/Patents_EN.md"
WIKI_PAPERS = "wiki/Papers.md"
WIKI_DATASETS = "wiki/Datasets.md"
WIKI_DATASETS_EN = "wiki/Datasets_EN.md"
WIKI_COURSES = "wiki/Courses.md"
WIKI_COURSES_EN = "wiki/Courses_EN.md"


def build_course_section(courses: list[dict], lang: str) -> list[str]:
    en = lang == "en"
    target = WIKI_COURSES_EN if en else WIKI_COURSES
    guide = course_guide_url(lang)
    digital = sum(course_topic(c) == "digital" for c in courses)
    total = len(courses)
    if en:
        return [
            "## Learning Materials", "",
            f"[Courses and syllabi · {total}]({target}) · [AI and data science · {digital}]({target}#catalog-topic-1) · [Compare curricula on TCMLM]({guide})",
            "",
            "Start with a task. Compare how universities teach language models, how a clinical record becomes data, or how to check an annotation against a classic. Each title links to the provider. A syllabus may be public even when course access is restricted.",
        ]
    return [
        "## 学习资料", "",
        f"[课程与大纲 · {total}]({target}) · [人工智能与数据科学 · {digital}]({target}#catalog-topic-1) · [到 TCMLM 对照教学方案]({guide})",
        "",
        "想做大模型，先比较各校的课程表。想给医案或古籍做标注，可以从辨证、医古文和原文出处查起。点击课程名直达校方或平台，能看到大纲的课程也可能需要注册或选课。",
    ]


def strip_md_bold(text: str) -> str:
    return re.sub(r"\*\*([^*]+)\*\*", r"\1", text or "")


def load_i18n_en() -> dict:
    if not I18N_EN_YML.exists():
        return {}
    data = yaml.safe_load(I18N_EN_YML.read_text(encoding="utf-8")) or {}
    return data if isinstance(data, dict) else {}


def apply_i18n(entry: dict, i18n: dict) -> dict:
    """Return a shallow copy with English fields filled from data/i18n_en.yml."""
    out = dict(entry)
    out["_orgs_zh"] = list(entry.get("orgs") or [])
    patch = i18n.get(entry.get("id")) or {}
    if isinstance(patch, str):
        patch = {"summary_en": patch}
    for key in ("summary_en", "title_en", "name_en", "venue_en", "family_note_en"):
        if patch.get(key) and not out.get(key):
            out[key] = patch[key]
    if patch.get("venue_en") and not out.get("venue"):
        out["venue"] = patch["venue_en"]
    elif patch.get("venue_en") and out.get("venue") and re.search(r"[\u4e00-\u9fff]", str(out["venue"])):
        out["venue"] = patch["venue_en"]
    if patch.get("orgs_en"):
        out["orgs"] = list(patch["orgs_en"])
    return out


def published(items: list[dict]) -> list[dict]:
    return [i for i in items if i.get("status", "published") == "published"]


def tags_of(entry: dict) -> set[str]:
    return {t for t in (entry.get("tags") or []) if isinstance(t, str)}


def year_of(entry: dict) -> int:
    try:
        return int(entry.get("year") or 0)
    except (TypeError, ValueError):
        return 0


def link_md(label: str, url: str) -> str:
    return f"[[{label}]({url})]"


def format_links(links: dict | None, lang: str = "zh") -> str:
    if not links:
        return ""
    parts = []
    for key, url in links.items():
        if not url:
            continue
        if lang == "en":
            label = LINK_LABEL_EN.get(key, key)
            if match := re.fullmatch(r"修订本 (\d+\.\d+\.\d+)", key):
                label = f"Revision {match[1]}"
            if re.search(r"[\u4e00-\u9fff]", label):
                label = re.sub(r"[\u4e00-\u9fff]+", "", label).strip() or "Link"
        else:
            label = key
        parts.append(link_md(label, url))
    return (" " + " ".join(parts)) if parts else ""



def compact_blurb(text: str | None, lang: str = "zh", max_len: int = 180) -> str:
    """Shorten catalog summaries for README/wiki lines.

    Keep the full text in catalog.yml and i18n_en.yml. README lines drop the
    verification tail ("本次打开了…") and cap remaining length so the GitHub
    homepage stays under the render limit.
    """
    if not text:
        return ""
    t = str(text).strip()
    if lang == "zh":
        t = re.split(r"本次(?:同时|再次|用[^。]{0,40})?打开了", t, maxsplit=1)[0].strip()
        t = re.split(r"本次用\s*webFetch", t, maxsplit=1, flags=re.I)[0].strip()
    else:
        t = re.split(
            r"(?:This (?:pass|round) |Tonight we )(?:opened|fetched)",
            t,
            maxsplit=1,
        )[0].strip()
        t = re.split(r"The official (?:landing )?page was opened", t, maxsplit=1)[0].strip()
    t = t.rstrip("，,;； ")
    if len(t) <= max_len:
        return t
    cut = t[:max_len]
    match = re.search(r"(.*)[。．.；;]", cut)
    if match and len(match.group(1)) >= int(max_len * 0.5):
        end = "。" if lang == "zh" else "."
        return match.group(1).rstrip("。．.") + end
    return cut.rstrip() + "…"


def entry_blurb(entry: dict, lang: str) -> str:
    if lang == "en":
        raw = entry.get("summary_en") or entry.get("title_en") or ""
        return compact_blurb(raw, "en")
    raw = entry.get("summary_zh") or entry.get("title_zh") or entry.get("name", "")
    return compact_blurb(raw, "zh")


def issue_mark(entry: dict, lang: str) -> str:
    tags = tags_of(entry)
    if "dead-site" in tags:
        return "（官网已挂）" if lang == "zh" else " (site down)"
    if "site-issue" in tags:
        return "（服务异常）" if lang == "zh" else " (site issue)"
    return ""


def publication_title(entry: dict) -> str:
    """Use the source title in both indexes. A model card remains a model card."""
    kind = entry.get("type")
    tags = tags_of(entry)
    if kind == "patent":
        title = entry.get("original_title")
    elif kind == "survey" or (kind == "resource" and "course" not in tags
                              and ("model" not in tags or "plm" in tags)):
        title = (entry.get("original_title") or entry.get("original_title_ko")
                 or entry.get("paper_title"))
    else:
        return ""
    return " ".join((title or "").split())


def display_name(entry: dict, lang: str) -> str:
    if title := publication_title(entry):
        return title
    if lang == "en":
        return entry.get("name_en") or entry.get("title_en") or entry.get("name", "")
    return entry.get("title_zh") or entry.get("name", "")


def supervision_link(entry: dict) -> str:
    url = entry["supervision_source"]
    page = entry.get("supervision_source_page")
    return f"{url.partition('#')[0]}#page={page}" if page else url


def supervision_label(entry: dict, lang: str) -> str:
    level = entry["supervision_level"]
    zh = lang == "zh"
    labels = {"masters": "硕导", "doctoral": "博导"} if zh else {"masters": "Master’s", "doctoral": "Doctoral"}
    parts = [labels[level]]
    if year := entry.get("supervision_source_year"):
        parts.append(f"{year} 年资料" if zh else f"{year} source")
    if page := entry.get("supervision_source_page"):
        parts.append(f"第 {page} 页" if zh else f"p. {page}")
    parts.append(("核查 " if zh else "checked ") + str(entry["supervision_checked_at"]))
    return " · ".join(parts)


def format_resource_line(entry: dict, lang: str) -> str:
    bits = ["-"]
    if entry.get("venue"):
        bits.append(f"[*{entry['venue']}*]")
    bits.append(f"**{display_name(entry, lang)}**{issue_mark(entry, lang)}")
    blurb = entry_blurb(entry, lang)
    if blurb:
        bits.append(blurb)
    orgs = entry.get("orgs") or []
    if lang == "en":
        orgs = [o for o in orgs if not re.search(r"[\u4e00-\u9fff]", o)]
    if orgs:
        sep = ", " if lang == "en" else "，"
        bits.append(f"[{sep.join(orgs)}]")
    if entry.get("supervision_level"):
        bits.append(f"[{supervision_label(entry, lang)}]({supervision_link(entry)})")
    if family := entry.get("patent_family_id"):
        bits.append(f"同族 {family}" if lang == "zh" else f"Family {family}")
    return " ".join(bits) + format_links(entry.get("links"), lang)


def format_news_line(entry: dict, lang: str) -> str:
    date = entry.get("date") or str(entry.get("year", ""))
    if lang == "en":
        text = compact_blurb(entry.get("summary_en") or entry.get("name") or "", "en")
    else:
        text = compact_blurb(entry.get("summary_zh") or entry.get("name") or "", "zh")
    line = f"- [{date}] {text}"
    links = entry.get("links") or {}
    if lang == "zh" and links.get("链接"):
        line += f" {link_md('链接', links['链接'])}"
    elif lang == "en" and (links.get("链接") or links.get("Link")):
        url = links.get("Link") or links.get("链接")
        line += f" {link_md('Link', url)}"
    else:
        line += format_links(links, lang)
    return line


def format_dataset_line(entry: dict, lang: str, edition: str = "") -> str:
    title = display_name(entry, lang)
    blurb = entry_blurb(entry, lang)
    if edition and lang == "en" and entry.get("summary_en"):
        blurb = compact_blurb(entry["summary_en"], "en", max_len=310)
    mark = issue_mark(entry, lang)
    extra = ""
    if blurb and blurb not in {title, entry.get("name", "")}:
        extra = f" — {blurb}"
    elif blurb and blurb != title:
        extra = f" — {blurb}"
    version = f" · {edition}" if edition else ""
    return f"- **{title}**{version}{mark}{access_label(entry, lang)}{extra}{format_links(entry.get('links'), lang)}"


def lang_switcher(lang: str) -> str:
    if lang == "zh":
        return "**语言 / Language:** [中文](README.md) | [English](README_EN.md)"
    return "**Language / 语言:** [English](README_EN.md) | [中文](README.md)"


def badges() -> str:
    return (
        "![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-green)  "
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) "
        "![Stars](https://img.shields.io/github/stars/tyang816/Awesome-TCM-LLM?color=yellow)  "
        "![Forks](https://img.shields.io/github/forks/tyang816/Awesome-TCM-LLM?color=blue&label=Fork) "
        f"[![中文门户](https://img.shields.io/badge/中医资源-门户-blue)]({PORTAL_ZH}) "
        f"[![Project](https://img.shields.io/badge/Project-tcmlm.cn-informational)]({DEFAULT_PORTAL})"
    )


def details_block(summary: str, body_lines: list[str], open_: bool = False) -> list[str]:
    if not body_lines:
        return []
    attr = " open" if open_ else ""
    return [
        f"<details{attr}>",
        f"<summary>{summary}</summary>",
        "",
        *body_lines,
        "",
        "</details>",
        "",
    ]


def group_by_year(entries: list[dict]) -> dict[int, list[dict]]:
    by_year: dict[int, list[dict]] = defaultdict(list)
    for entry in entries:
        year = year_of(entry)
        if year:
            by_year[year].append(entry)
    return by_year


def emit_year_groups(entries: list[dict], lang: str, line_fn) -> list[str]:
    """Always fold by year so opening a section never dumps a wall of text."""
    lines: list[str] = []
    by_year = group_by_year(entries)
    for year in sorted(by_year.keys(), reverse=True):
        items = by_year[year]
        label = f"{year} · {len(items)}"
        lines += details_block(label, [line_fn(i, lang) for i in items])
    return lines


def emit_list(entries: list[dict], lang: str, line_fn) -> list[str]:
    if len(entries) <= FLAT_LIMIT:
        return [line_fn(i, lang) for i in entries]
    return emit_year_groups(entries, lang, line_fn)


def decade_bucket(year: int) -> str:
    if year >= 2020:
        return "2020–2022"
    if year >= 2010:
        return "2010s"
    if year >= 2000:
        return "2000s"
    return "1970s–1990s"


def emit_decades(entries: list[dict], lang: str, line_fn) -> list[str]:
    by_decade: dict[str, list[dict]] = defaultdict(list)
    order = ["2020–2022", "2010s", "2000s", "1970s–1990s"]
    for entry in entries:
        by_decade[decade_bucket(year_of(entry))].append(entry)
    lines: list[str] = []
    for label in order:
        items = by_decade.get(label) or []
        if not items:
            continue
        lines += details_block(f"{label} · {len(items)}", [line_fn(i, lang) for i in items])
    return lines


def fold(summary: str, body_lines: list[str]) -> list[str]:
    return details_block(summary, body_lines)


def bold_teaser(entries: list[dict], n: int = 3) -> str:
    names = []
    for entry in entries[:n]:
        text = " ".join(
            x
            for x in (
                entry.get("summary_zh"),
                entry.get("summary_en"),
                entry.get("name"),
            )
            if x
        )
        match = re.search(r"\*\*([^*]+)\*\*", text)
        names.append(match.group(1) if match else (entry.get("name") or "")[:20])
    return " · ".join(n for n in names if n)


def first_link(links: dict, keys: tuple[str, ...]) -> str | None:
    for key in keys:
        if links.get(key):
            return links[key]
    return None


def weight_url(entry: dict) -> str | None:
    links = entry.get("links") or {}
    for url in links.values():
        if url and "huggingface.co/" in url and "/datasets/" not in url:
            return url
    return first_link(links, WEIGHT_LINK_KEYS)


def is_open_weights(entry: dict) -> bool:
    return weight_url(entry) is not None


def hf_urls(entry: dict) -> set[str]:
    urls = set()
    for url in (entry.get("links") or {}).values():
        if url and "huggingface.co/" in url:
            urls.add(url.rstrip("/").lower())
    return urls


def first_org(entry: dict, lang: str) -> str:
    orgs = entry.get("orgs") or []
    if lang == "en":
        orgs = [o for o in orgs if not re.search(r"[\u4e00-\u9fff]", o)]
    if not orgs:
        return "—"
    text = orgs[0]
    if "，" in text:
        text = text.split("，", 1)[0]
    if "," in text:
        text = text.split(",", 1)[0]
    return text.strip() or "—"


def short_focus(entry: dict, lang: str) -> str:
    tags = tags_of(entry)
    mapping = [
        ("multimodal", "多模态", "MM"),
        ("agent", "Agent", "Agent"),
        ("rag", "RAG", "RAG"),
        ("kg", "图谱", "KG"),
        ("benchmark", "评测", "Bench"),
        ("prescription", "处方", "Rx"),
        ("reasoning", "推理", "Reason"),
        ("ancient-books", "古籍", "Classics"),
        ("herbal", "本草", "Herb"),
    ]
    labels = [zh if lang == "zh" else en for tag, zh, en in mapping if tag in tags]
    if labels:
        return " · ".join(labels)
    blurb = entry_blurb(entry, lang)
    blurb = strip_md_bold(blurb).replace("\n", " ").strip()
    if not blurb:
        return "—"
    return blurb if len(blurb) <= 36 else blurb[:36].rstrip("，,;； ") + "…"


def focus_labels(entry: dict, lang: str) -> str:
    return short_focus(entry, lang)


def training_links(links: dict):
    """Keep training stages on one row without adding separate model records."""
    return [(url, label) for label, url in links.items()
            if re.fullmatch(r"[0-9.]+B-(?:SFT|R1|Base)", label)]


def compact_model_links(entry: dict, lang: str) -> str:
    links = entry.get("links") or {}
    paper = first_link(links, PAPER_LINK_KEYS)
    weight = weight_url(entry)
    code = first_link(links, CODE_LINK_KEYS)
    data = first_link(links, ("数据集", "数据", "Dataset", "Data"))
    labels = {
        "zh": ("论文", "权重", "代码", "数据"),
        "en": ("Paper", "Weights", "Code", "Data"),
    }[lang]
    ordered = (
        ((paper, labels[0]), (code, labels[2]), (weight, labels[1]), (data, labels[3]))
        if entry.get("id") == "medchatzh"
        else ((paper, labels[0]), (weight, labels[1]), (code, labels[2]), (data, labels[3]))
    )
    publication = first_link(links, ("正式发表", "Published"))
    if publication and publication != paper:
        label = labels[0]
        if paper and "arxiv.org/" in paper.lower():
            label = "预印本" if lang == "zh" else "Preprint"
        ordered = (
            (publication, "正式发表" if lang == "zh" else "Published"),
            (paper, label),
            *ordered[1:],
        )
    extras = (
        (links.get("预训练数据"), "预训练数据" if lang == "zh" else "Pretraining data"),
        (first_link(links, ("指令数据", "SFT数据")), "指令数据" if lang == "zh" else "SFT data"),
    )
    parts = []
    seen = set()
    for url, label in (*ordered, *extras, *training_links(links)):
        if url and url not in seen:
            parts.append(f"[{label}]({url})")
            seen.add(url)
    return " · ".join(parts) if parts else "—"


def classify_items(items: list[dict]) -> dict[str, list[dict]]:
    buckets: dict[str, list[dict]] = defaultdict(list)
    for entry in published(items):
        # Retain historical IDs in JSON while counting each verified entity once.
        if any(entry.get(key) for key in ("same_publication_as", "same_dataset_as", "same_person_as")):
            continue
        kind = entry.get("type")
        tags = tags_of(entry)
        year = year_of(entry)
        if kind == "expert":
            buckets["expert"].append(entry)
        elif kind == "news":
            buckets["news"].append(entry)
        elif kind == "survey":
            buckets["survey"].append(entry)
        elif kind == "patent":
            buckets["patent"].append(entry)
        elif kind == "dataset":
            buckets["dataset"].append(entry)
        elif kind == "model_hf":
            buckets["model_hf"].append(entry)
        elif kind == "person":
            buckets["person"].append(entry)
        elif kind == "resource":
            if "course" in tags:
                buckets["course"].append(entry)
                continue
            historical = "history" in tags or year < 2023
            named_llm = "model" in tags and "plm" not in tags
            if historical and not named_llm:
                buckets["history"].append(entry)
            elif named_llm:
                if "east-asian-tm" in tags:
                    buckets["model_east_asian"].append(entry)
                elif "product" in tags:
                    buckets["model_product"].append(entry)
                elif "general-medical" in tags:
                    buckets["model_general"].append(entry)
                else:
                    buckets["model_tcm"].append(entry)
            else:
                placed = False
                for name, pred in PAPER_CATEGORY_RULES:
                    if pred(tags):
                        buckets[name].append(entry)
                        placed = True
                        break
                if not placed:
                    buckets["method"].append(entry)
    for key in buckets:
        if key == "person":
            continue
        buckets[key].sort(key=lambda x: (year_of(x), x.get("date") or "", x.get("name") or ""), reverse=True)
    return buckets


def count_pack(buckets: dict[str, list[dict]]) -> dict[str, int]:
    return {
        "news": len(buckets["news"]),
        "models": (
            len(buckets["model_tcm"])
            + len(buckets["model_general"])
            + len(buckets["model_product"])
            + len(buckets["model_east_asian"])
            + len(buckets["model_hf"])
        ),
        "surveys": len(buckets["survey"]),
        "patents": len(buckets["patent"]),
        "datasets": len(buckets["dataset"]),
        "papers": sum(
            len(buckets[k])
            for k in (
                "agent",
                "multimodal",
                "rag_kg",
                "prescription",
                "extract",
                "eval",
                "tool",
                "method",
                "history",
            )
        ),
        "courses": len(buckets["course"]),
        "open": sum(1 for e in buckets["model_tcm"] if is_open_weights(e)),
        "people": len(buckets["person"]),
        "experts": len(buckets.get("expert") or []),
    }


def catalog_index(buckets: dict[str, list[dict]]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for items in buckets.values():
        for entry in items:
            if entry.get("id"):
                out[entry["id"]] = entry
    return out


RESEARCH_TOPICS = (
    ("agent", "智能体", "Agents"),
    ("tongue", "舌像", "Tongue imaging"),
    ("pulse", "脉象", "Pulse signals"),
    ("acupuncture", "针灸", "Acupuncture"),
    ("safety", "安全评价", "Safety"),
)


def topic_groups(buckets: dict[str, list[dict]]) -> list[list[dict]]:
    records = catalog_index(buckets).values()
    return [
        sorted((x for x in records if x.get("type") in {"resource", "survey", "dataset", "model_hf"}
                and tag in tags_of(x) and "course" not in tags_of(x)),
               key=lambda x: (-year_of(x), x["id"]))
        for tag, _, _ in RESEARCH_TOPICS
    ]


def build_topics(buckets: dict[str, list[dict]]) -> str:
    lines = [
        "# 研究方向 · Research topics", "",
        "把同一主题的模型、数据、方法与综述放在一起。按已标注的主题筛选，一条记录可出现在多个方向。"
        "链接指向原发布页，访问条件以发布方为准。", "",
    ]
    names = {"dataset": "数据", "survey": "综述", "resource": "研究", "model_hf": "模型"}
    for (_, zh, en), records in zip(RESEARCH_TOPICS, topic_groups(buckets)):
        lines += [f"## {zh} · {en}（{len(records)}）", "",
                  "| 年份 | 类型 | 研究或资料 | 来源 |", "| --- | --- | --- | --- |"]
        for x in records:
            tags = tags_of(x)
            kind = "模型" if "model" in tags else names[x["type"]]
            if kind == "研究" and "tool" in tags:
                kind = "工具"
            title = display_name(x, "zh").replace("|", "\\|").replace("\n", " ") + issue_mark(x,"zh")
            links = x.get("links") or {}
            seen, refs = set(), []
            for label, keys in (
                ("论文", ("正式发表", "论文", "Paper", "arXiv")),
                ("DOI", ("DOI",)),
                ("PubMed", ("PubMed",) if x.get("doi_verification") else ()),
                ("代码", CODE_LINK_KEYS),
                ("模型", ("权重", "模型", "Model")),
                ("数据", ("数据集", "数据", "Dataset", "Data", "HF")),
                ("原站", ("发布页", "网站", "平台")),
                ("更正", ("更正",)),
            ):
                target = first_link(links, keys)
                if target and target not in seen:
                    refs.append(f"[{label}](<{target}>)")
                    seen.add(target)
            if not refs and links:
                refs.append(f"[来源](<{next(iter(links.values()))}>)")
            lines.append(f"| {year_of(x)} | {kind} | {title} | {' · '.join(refs)} |")
        lines.append("")
    return render_catalog_page(lines)


def quick_sets(buckets: dict[str, list[dict]]) -> list[list[dict]]:
    """Overlapping views of canonical records. Never add these counts together."""
    def newest(records):
        return sorted(records, key=lambda x: (-year_of(x), x["id"]))

    papers = [x for k, *_ in PAPER_SPECS for x in buckets.get(k, [])]
    checkpoints = {}
    for section in ("model_tcm", "model_hf"):
        for entry in buckets.get(section, []):
            if section == "model_hf" and not entry.get("source_revision"):
                continue
            releases = entry.get("hf_releases") or []
            if releases and not any(x.get("listing") in ("weights", "adapter") for x in releases):
                continue
            url = weight_url(entry)
            if url and "/datasets/" not in url:
                key = url.rstrip("/").casefold()
                if releases:
                    # Keep the curated project's paper/code links alongside its Hub variants.
                    match = next((u for r in releases if
                                  (u := "https://huggingface.co/" + r["repo"].casefold()) in checkpoints), key)
                    primary = checkpoints.get(match, entry)
                    combined = {v["repo"]: v for v in primary.get("hf_releases", []) + releases}
                    checkpoints[match] = dict(primary, hf_releases=list(combined.values()))
                else:
                    checkpoints.setdefault(key, entry)
    return [
        newest(checkpoints.values()),
        newest(x for x in papers if first_link(x.get("links", {}), CODE_LINK_KEYS)),
        newest(x for x in buckets.get("dataset", []) if x.get("access") or x.get("version") or x.get("source_revision")),
        newest(x for x in catalog_index(buckets).values() if "更正" in x.get("links", {})),
    ]


def quick_table(rows: list[dict], mode: int, lang: str = "zh") -> list[str]:
    """Build a narrow, searchable table without nested details or duplicate URLs."""
    zh = lang == "zh"
    headers = ["| 年份 | 资料 | 直接打开 |", "| Year | Resource | Open |"]
    lines = [headers[0 if zh else 1], "| --- | --- | --- |"]
    for entry in rows:
        links = entry.get("links") or {}
        targets = []
        seen = set()

        def put_link(cn, en, url):
            if url and url not in seen:
                seen.add(url)
                targets.append(f"[{cn if zh else en}](<{url}>)")

        if mode == 0:
            releases = entry.get("hf_releases") or []
            if releases:
                for release in releases:
                    if release.get("listing") in ("weights", "adapter"):
                        slug = release["repo"]
                        label = release.get("short_label") or slug.split("/")[-1]
                        gate = ("（需授权）" if zh else " (gated)") if release.get("gated") else ""
                        put_link(label + gate, label + gate, "https://huggingface.co/" + slug)
            else:
                put_link("模型", "Model", weight_url(entry))
            for url, stage in training_links(links):
                put_link(stage, stage, url)
        if mode in (0, 1):
            put_link("代码", "Code", first_link(links, (*CODE_LINK_KEYS, "评测代码")))
            if mode == 0:
                for cn, en in [("训练数据", "Training data"), ("部分训练数据", "Training subset"),
                               ("检索数据", "Retrieval data"), ("排序数据", "Reranking data"), ("评测数据", "Evaluation")]:
                    put_link(cn, en, links.get(cn))
            put_link("数据", "Data", first_link(links, ("数据", "数据集", "预训练数据", "Dataset", "Data", "HF")))
        if mode == 2:
            put_link("记录", "Record", first_link(links, ("发布页", "数据集", "网站", "数据", "DOI", "HF"))
                     or next(iter(links.values()), None))
            for release in entry.get("hf_releases", []):
                if release["revision"] == entry.get("source_revision"):
                    put_link("版本", "Revision", "https://huggingface.co/datasets/" + release["repo"]
                             + "/tree/" + release["revision"])
            put_link("另一存档", "Other deposit", links.get("另一次存档"))
        put_link("论文" if mode != 2 else "出处", "Paper" if mode != 2 else "Source",
                 first_link(links, ("正式发表", "论文", "DOI", "Paper", "arXiv")))
        put_link("更正", "Correction", links.get("更正"))
        name = display_name(entry, lang).replace("|", "\\|").replace("\n", " ")
        if mode == 0:
            kinds = {x.get("listing") for x in releases}
            if {"adapter", "weights"} <= kinds:
                name += " · 含独立与增量权重" if zh else " · Standalone and adapter weights"
            elif "adapter" in kinds:
                name += " · 增量权重" if zh else " · Adapter weights"
        if mode == 2:
            version = entry.get("version") or entry.get("source_revision")
            if version and re.fullmatch("[0-9a-f]{40}", str(version)):
                version = str(version)[:8]
            access = entry.get("access")
            if version:
                name += f" · {version}"
            if access:
                name += f" · {ACCESS_HINTS.get(access, '核对发布页') if zh else access}"
        lines.append(f"| {year_of(entry)} | {name} | {' · '.join(targets)} |")
    return lines + [""]


ACCESS_HINTS = {
    "annotations-only": "仅开放标注", "public-weights": "权重可见", "public-adapter": "仅增量权重",
    "sample": "仅样本或子集", "gated": "需确认访问条件",
    "open": "公开记录", "restricted": "访问受限", "check-provider": "核对发布页",
    "public-files": "文件可见", "login-required": "需登录", "embargoed": "暂未开放",
    "institutional-or-licensed": "机构或授权", "campus-or-vpn": "校园访问",
    "licensed-data-product": "授权使用", "metadata-and-examples": "说明与示例",
    "public-source-downloads": "公开下载", "public-reading": "在线阅读",
    "public-files-with-documented-ethics-gaps": "需核对同意和使用范围", "public-pdf-text": "公开文本",
    "digital-images-per-item-terms": "逐件核权", "catalog-public-fulltext-unverified": "可查目录",
    "public-image-index": "公开图像目录", "public-portal": "公开入口",
    "request-from-author": "向作者申请", "online-browser": "可在线查阅",
    "paper-only": "仅核到论文", "restricted-files": "文件受限",
    "repository-unavailable": "原仓库暂不可用", "project-catalogue": "项目目录",
}


def access_label(entry: dict, lang: str) -> str:
    """Report file access independently of the licences listed by the provider."""
    zh = lang == "zh"
    labels = []
    if access := entry.get("access"):
        if zh:
            labels.append(ACCESS_HINTS.get(access, "核对发布页"))
        else:
            labels.append({"open": "public record", "public-files": "files listed",
                           "catalog-public-fulltext-unverified": "catalogue public, full text unverified",
                           "digital-images-per-item-terms": "check image terms for each copy",
                           "public-files-with-documented-ethics-gaps": "check consent and usage rights"}.get(
                access, access.replace("-", " ")))
    for code in entry.get("declared_licenses", []):
        label = re.sub(r"-(?=\d)", " ", code.upper()).replace("CC-", "CC ")
        labels.append(label)
    if count := entry.get("listed_files"):
        labels.append(f"列出 {count} 个文件" if zh else f"{count} file{'s' if count != 1 else ''} listed")
    return " · " + " · ".join(f"`{label}`" for label in labels) if labels else ""


def dataset_review_queue(datasets: list[dict]) -> list[str]:
    """Group missing metadata once per canonical record, independent of download rights."""
    groups = defaultdict(list)
    follow_up = defaultdict(list)
    for row in datasets:
        if row.get("same_dataset_as") or row.get("status", "published") != "published":
            continue
        missing = (not row.get("access"), not row.get("license_note"))
        if any(missing):
            groups[missing].append(row)
        elif row["access"] in {"paper-only", "paper-only-files-unverified", "repository-unavailable"}:
            follow_up["paper"].append(row)
        elif row["access"] == "check-provider":
            follow_up["provider"].append(row)

    count = sum(map(len, groups.values()))
    lines = ["## 数据待查 · Dataset checks", ""]
    if count:
        lines += [
            f"共 {count} 项至少缺少一栏记录。点击名称可查看已收录的来源。", "",
            f"{count} records lack one or both fields. Each appears once.", "",
        ]
    else:
        lines += ["现有条目均已记录获取方式和许可备注。部分来源仍需申请，有些仅能查到论文。", "",
                  "Each entry has access and rights notes. Some require an application or have only a paper available.", ""]
    # Keep unresolved access questions visible even after all fields have been filled.
    for group, label in [("paper", "论文可查，数据入口待确认 · Find a current data source"),
                         ("provider", "使用前需核对发布页 · Check with the provider")]:
        pending = sorted(follow_up[group], key=lambda r: (-year_of(r), r["id"]))
        if not pending:
            continue
        body = ["| 资料 · Resource | 核查日期 · Checked | 来源 · Sources |", "| --- | --- | --- |"]
        for row in pending:
            title = display_name(row, "zh").replace("|", "／")
            checked = row.get("access_checked_at") or "—"
            links = format_links(row.get("links"), "zh").replace("|", "／")
            body.append(f"| {title} | {checked} | {links} |")
        lines += fold(f"{label} · {len(pending)}", body)
    categories = [
        ((True, True), "缺获取方式和许可备注 · Both fields missing"),
        ((True, False), "只缺获取方式 · Access missing"),
        ((False, True), "只缺许可备注 · Licence note missing"),
    ]
    for pair, title in categories:
        records = groups[pair]
        if not records:
            continue
        body = ["| 资料 · Source | 目录 ID |", "| --- | --- |"]
        for row in sorted(records, key=lambda x: (-year_of(x), x["id"])):
            name = display_name(row, "zh").replace("|", "／").replace("[", "［").replace("]", "］")
            links = row.get("links") or {}
            url = (first_link(links, ("发布页", "数据集", "网站", "数据", "DOI", "代码"))
                   or next(iter(links.values()), None))
            label = f"[{name}](<{url}>)" if url else name
            body.append(f"| {label} | `{row['id']}` |")
        lines += fold(f"{title} · {len(records)}", body)
    return lines


def listing_counts(buckets: dict[str, list[dict]], items: list[dict]) -> list[str]:
    """Reconcile the downloadable index with what readers see in the directory."""
    rows = export_json({"items": items})["items"]
    aliases = [sum(bool(row.get(key)) for row in rows) for key in
               ("same_publication_as", "same_dataset_as", "same_person_as")]
    total = len(catalog_index(buckets))
    if len(rows) != total + sum(aliases):
        raise ValueError("Public records do not reconcile with listings and retained aliases")
    works, data, people = aliases
    return [
        f"[JSON 索引](../data/catalog.json)有 {len(rows):,} 行，目录去重后有 **{total:,} 条资料**。"
        f"为保留旧链接，索引另存 {works} 个论文、{data} 个数据集和 {people} 个人物旧编号。"
        "论文与工具栏含软件，综述单列。主站按已核实的学术文献统计年度发文量。", "",
        f"The [JSON index](../data/catalog.json) contains {len(rows):,} rows for **{total:,} listings**. "
        f"Older links use {works} publication, {data} dataset and {people} person aliases. "
        "The papers section includes tools. Reviews are separate. "
        "TCMLM counts verified scholarly publications in its [annual trends](https://tcmlm.cn/en/topics/paper-trends/).",
        "",
    ]


def build_coverage(buckets: dict[str, list[dict]], items: list[dict] | None = None) -> str:
    """Show documented fields, without estimating the number of undiscovered records."""
    counts = count_pack(buckets)
    datasets = buckets["dataset"]
    patents = buckets["patent"]
    people = buckets["person"]
    hf = buckets["model_hf"]
    pending = sorted((x for x in patents if not x.get("patent_family_id")), key=lambda x: x["venue"])
    checked = sum(bool(x.get("supervision_source") and x.get("supervision_level")) for x in people)
    quick = quick_sets(buckets)
    access = sum(bool(x.get("access")) for x in datasets)
    terms = sum(bool(x.get("license_note")) for x in datasets)
    versions = sum(bool(x.get("source_revision")) for x in hf)
    lines = [
        "# 收录进度与缺口 · Coverage",
        "",
        "**收集中 · In progress**　这里统计目录已有记录与可查字段。未收录的资料总量未知，无法据此计算全球覆盖率。",
        "Counts describe the catalogue and its metadata. The size of the undiscovered collection is unknown.",
        "",
        *(listing_counts(buckets, items) if items is not None else []),
        "## 核查进度 · Evidence",
        "",
        "| 类别 · Section | 条目 · Records | 已记录 · Documented | 待核对 · Next checks |",
        "| --- | ---: | --- | --- |",
        f"| [数据 · Data](Datasets.md) | {len(datasets)} | 获取条件 Access {access} · 许可备注 Licence notes {terms} | 缺访问说明 {len(datasets)-access} · 缺许可备注 {len(datasets)-terms} |",
        f"| [模型与产品 · Models](Models.md) | {counts['models']} | HF 目录 {len(hf)} 条，{versions} 条有版本号 | 核实底座、分片和独立评测 |",
        f"| [专利 · Patents](Patents.md) | {len(patents)} | 同族号 {len(patents)-len(pending)} | 族号待查 {len(pending)} |",
        f"| [人物 · People](People.md) | {len(people)} | 单列校方导师依据 {checked} | 按年度核招生目录及团队变动 |",
        f"| [论文与工具 · Studies and tools](Papers.md) | {counts['papers']} | 附代码 {len(quick[1])} | 补正式版、撤稿与更正 |",
        f"| [综述 · Reviews](Surveys.md) | {counts['surveys']} | 保留来源与年份 | 查更新版本与检索截止日 |",
        f"| [课程](Courses.md) · [Courses](Courses_EN.md) | {counts['courses']} | 日期含义 {sum(bool(x.get('course_info')) for x in buckets['course'])} · 所列学期 {sum((x.get('course_info') or dict()).get('date_basis') == 'term' for x in buckets['course'])} | [核课程版本与访问条件](../data/research/2026-12-30-course-catalogue.md) |",
        f"| [新闻 · News](News.md) | {counts['news']} | 事件与来源分列 | 跟进后续公告与更正 |",
        f"| [专业资料 · References](Expert.md) | {counts['experts']} | 专业资料单独计数 | 复核标准替代关系和古籍版次 |",
        "",
        "许可备注可能提示未确认或仅有样本。一个模型系列可以包含多个规模。人物档案也包括研究人员，导师身份不能推出招生名额。新闻转列、同族链接和保留的论文别名不重复相加。",
        "Access and licence notes may describe uncertainty or samples. Model sizes can have separate records. "
        "Research roles do not imply admissions. Related publications and retained aliases are not added to counts.",
        "",
        f"Family IDs are recorded for {len(patents)-len(pending)} patents. "
        f"{checked} profiles have separate supervision evidence. "
        f"{versions} of {len(hf)} Hugging Face entries have a recorded revision. "
        "Each dataset is counted once across linked deposits.",
        "",
        "## 同族待查 · Missing family IDs",
        "",
        ("按公开号核查 Family 栏，确认申请号和同族号。 / Check family and application numbers."
         if pending else
         "本目录中的专利均已登记同族号。各国后续公开与法律状态仍需单独核对。 / "
         "Each listed patent has a family ID. National publications and legal status require separate checks."),
        "",
    ]
    for i in range(0, len(pending), 5):
        links = [f"[{x['venue']}]({next(iter(x['links'].values()))})" for x in pending[i:i+5]]
        lines.append("- " + " · ".join(links))
    lines += [
        "",
        "## 来源与下一批 · Sources and next searches",
        "",
        "[题录与计数 · Checking sources](../data/research/2026-12-29-source-checks.md) · "
        "[评测样本与指标 · Evaluation units](../data/research/2026-12-29-evaluation-units.md) · "
        "[16 篇选读 · RIS](../data/citations/evaluation-units.ris) · [BibTeX](../data/citations/evaluation-units.bib) · "
        "[18 份数据库登记 · Database sources](../data/research/2026-12-29-database-sources.md)",
        "",
        "[四诊、电子鼻与药材图像 · Signals and herbal identification](../data/research/2026-12-29-four-examinations.md) · "
        "[14 篇选读 · RIS](../data/citations/four-examinations.ris) · [BibTeX](../data/citations/four-examinations.bib)",
        "",
        "- **AI**　补查中文与日韩本地模型平台，区分原版、量化版、增量权重和仅有说明的页面。",
        "- **论文与资料**　对照 PubMed、Europe PMC、J-STAGE 和国内期刊。补查国立国会图书馆、韩国古典文献和各标准发布机构。",
        "- **专利**　补查 WIPO、EPO、J-PlatPat 与 KIPRIS 的独立申请，重点关注多模态四诊、智能体与评测。",
        "- **人物与团队**　查各院校研究生院当年招生简章及实验室公开成果。师承及毕业去向只收可公开核对的资料。",
        "",
        "Priorities include regional model hubs, publication updates, library editions, independent patent filings "
        "and university admissions notices. Public links are checked separately from rights to reuse the material.",
        "",
        "[检索方法 · Search strategy](Discovery.md) · [分批核查记录 · Research logs](../data/research/) · [数据索引 · JSON](../data/catalog.json)",
    ]
    lines += [""] + dataset_review_queue(datasets)
    return render_catalog_page(lines)


def build_quick_find(buckets: dict[str, list[dict]]) -> str:
    sections = [
        ("中医模型与权重", "模型链接可能指向完整权重、增量文件或模型卡。运行前先看底座要求与许可。"),
        ("附代码的研究", "按年份查方法和实现。遇到数据链接时，请另查下载条件和训练测试划分。"),
        ("数据版本与访问", "短版本号对应仓库提交。文件可见仅说明发布页列出了文件，下载、再分发和商用条件需分别确认。"),
        ("原文与更正", "引用论文或复用表格前，请先对照期刊更正。已经撤稿的记录不进入此表。"),
    ]
    lines = ["# 研究资料速查 · Quick lookup", "",
             "用浏览器页内查找（Ctrl + F 或 ⌘ + F）搜索项目名。按资源已有链接归类，各表可有重叠。", ""]
    for mode, (group, (title, hint)) in enumerate(zip(quick_sets(buckets), sections)):
        lines += [f"## {title}（{len(group)}）", "", hint, ""]
        lines += quick_table(group, mode)
    return render_catalog_page(lines)


def consultation_paper(entry: dict, lang: str, portal: str = DEFAULT_PORTAL) -> list[str]:
    """Keep the publication separate from the model download in the task guide."""
    zh = lang == "zh"
    links = entry["links"]
    labels = ("代码", "问诊数据", "模型权重") if zh else ("Code", "Dialogue data", "Weights")
    resources = [f"[PubMed]({links['PubMed']})"]
    resources.append("[BibTeX](data/citations/medchatzh.bib)")
    resources.append("[RIS](data/citations/medchatzh.ris)")
    resources.extend(f"[{label}]({links[key]})" for label, key in zip(labels, ("代码", "数据集", "模型")))
    notes = "模型档案（需登录）" if zh else "Model record (sign-in)"
    public_notes = "读论文导读与文件说明" if zh else "Read the paper and file guide"
    lang_prefix = "" if zh else "/en"
    guide_url = f"{portal.rstrip('/')}{lang_prefix}/topics/medchatzh/"
    resources.insert(0, f"[{public_notes}]({guide_url})")
    guide = "复现实验" if zh else "Replication guide"
    guide_path = "data/research/2026-12-27-medchatzh.md"
    if not zh:
        guide_path += "#english"
    resources.append(f"[{guide}]({guide_path})")
    citing = "哪些论文引用了它" if zh else "Citing papers"
    anchor = "按方向找引用这篇论文的研究" if zh else "find-citing-papers-by-topic"
    resources.append(f"[{citing}]({guide_path.split('#')[0]}#{anchor})")
    resources.append(f"[{notes}]({portal.rstrip('/')}/items/medchatzh/)")
    return [
        "### MedChatZH 如何学习中医问诊？" if zh else "### How did MedChatZH learn to handle TCM consultations?",
        "",
        f"**[{entry['paper_title']}]({links['论文']})**",
        "",
        f"{entry['first_author']} et al. · *{entry['venue']}* · {entry['year']} · {entry['volume']}, {entry['article_number']}",
        "",
        entry["summary_zh" if zh else "summary_en"],
        "",
        " · ".join(resources),
        "",
        ("作者在项目中注明仅限非商业研究。Hugging Face 标注为 Apache-2.0，使用前请向作者确认。"
         if zh else "The project limits use to non-commercial research. Hugging Face lists Apache-2.0. Check with the authors before reuse."),
        "",
        "### 其他研究任务" if zh else "### More research tasks",
        "",
    ]


# The question, not the position of a table row, determines the section.
# Accepting either language lets the same taxonomy serve both README editions.
TASK_AREAS = (
    ("models", "中医问诊与大模型", "Consultations and models"),
    ("clinical", "病历、四诊与辨证", "Clinical text, signals and patterns"),
    ("evaluate", "评测与临床教学", "Evaluation and teaching"),
    ("start", "文献、术语与数据标准", "Papers, terminology and data standards"),
    ("herbs", "中药与方剂", "Herbs and formulas"),
    ("acupuncture", "针灸与穴位", "Acupuncture and acupoints"),
    ("teams", "研究团队与专利", "Teams and patents"),
)
TASK_LABELS = {
    "核对评测样本与指标": "clinical",
    "Check samples and metrics": "clinical",
    "读懂四诊和药材感知实验": "clinical",
    "Interpret TCM signal studies": "clinical",
    "运行文本模型": "models",
    "Run a text model": "models",
    "比较推理训练阶段": "models",
    "Compare training stages": "models",
    "选中医大模型和训练数据": "models",
    "Match models to training data": "models",
    "分析图像与四诊信号": "clinical",
    "Study images and signals": "clinical",
    "选择舌照数据": "clinical",
    "Choose tongue images": "clinical",
    "怎么比较中医 AI 实验": "clinical",
    "Compare TCM AI studies": "clinical",
    "从病历找证据": "clinical",
    "Find evidence in notes": "clinical",
    "复现呼吸系统辨证实验": "clinical",
    "Replicate respiratory syndrome classification": "clinical",
    "看懂证候分组": "clinical",
    "Understand pattern grouping": "clinical",
    "追溯舌照、脉搏波和腹诊数据": "clinical",
    "Trace tongue images, pulse and palpation data": "clinical",
    "评测多模态问答": "evaluate",
    "Evaluate multimodal QA": "evaluate",
    "评测多轮问诊": "evaluate",
    "Evaluate clinical interviews": "evaluate",
    "评估 AI 模拟问诊": "evaluate",
    "Evaluate AI patient interviews": "evaluate",
    "从考题到临床技能，怎样评测中医 AI": "evaluate",
    "Assess TCM AI from exam questions to clinical skills": "evaluate",
    "复核中医大模型成绩": "evaluate",
    "Reproduce TCM evaluations": "evaluate",
    "统一研究数据的标注": "start",
    "Align research labels": "start",
    "比较汉越医籍翻译": "start",
    "Compare Han–Viet translation": "start",
    "核对数据与代码版本": "start",
    "Verify data and code versions": "start",
    "从古籍与处方中提取信息": "start",
    "Mine classical texts and formulas": "start",
    "核对中医英译": "start",
    "Compare TCM translations": "start",
    "从论文提取关系": "start",
    "Extract relations from papers": "start",
    "从病历中找出术语": "start",
    "Recognise clinical terms": "start",
    "核对东亚医籍与模型数据": "start",
    "Check East Asian sources and model data": "start",
    "核对古医书转录": "start",
    "Check a historical transcription": "start",
    "识别中药材": "herbs",
    "Identify herbal materials": "herbs",
    "复查图谱、处方数据与古籍底本": "herbs",
    "Trace graphs, prescriptions and editions": "herbs",
    "比较方剂分类与中药推荐": "herbs",
    "Compare formula classification and herb ranking": "herbs",
    "追查食药问答的证据": "herbs",
    "Trace food and medicine evidence": "herbs",
    "选择中药数据库": "herbs",
    "Choose a herbal database": "herbs",
    "比较中药处方推荐方法": "herbs",
    "Compare herb recommenders": "herbs",
    "追溯方剂推荐的资料来源": "herbs",
    "Trace formula data and evidence": "herbs",
    "核对中西药联用提醒": "herbs",
    "Check interaction alerts": "herbs",
    "用照片识别药用植物和饮片": "herbs",
    "Identify medicinal plants and herbal slices": "herbs",
    "比较辨证与药名预测": "herbs",
    "Compare pattern and herb prediction": "herbs",
    "选择针灸 AI 数据": "acupuncture",
    "Choose acupuncture AI data": "acupuncture",
    "评估针灸与推拿训练": "acupuncture",
    "Assess acupuncture and Tuina training": "acupuncture",
    "比较针刺动作与脑信号": "acupuncture",
    "Compare needling and brain signals": "acupuncture",
    "建立针灸教学检索库": "acupuncture",
    "Build an acupuncture teaching index": "acupuncture",
    "怎样读四诊专利": "teams",
    "Read examination patents": "teams",
    "从专利找研究团队": "teams",
    "Trace patents to teams": "teams",
    "按同族查专利": "teams",
    "Trace patent families": "teams",
    "从医案识别中医术语": "start",
    "Find TCM terms in case narratives": "start",
}


def grouped_reading_paths(lines: list[str], lang: str, portal: str) -> list[str]:
    zh = lang == "zh"
    root = portal.rstrip("/") + ("" if zh else "/en")
    mark = "| 想做什么 |" if zh else "| Task | Model or benchmark |"
    first = next((i for i, line in enumerate(lines) if line.startswith(mark)), None)
    if first is None:
        return lines
    areas = {key: [] for key, _, _ in TASK_AREAS}
    for row in lines[first + 2:]:
        if not row.strip():
            continue
        if not row.startswith("|") or row.count("|") < 4:
            raise ValueError("Unexpected reading-path row " + row[:65])
        question = row.split("|", 2)[1].strip()
        area = TASK_LABELS.get(question)
        if area is None:
            raise ValueError("Add both labels to TASK_LABELS for " + question)
        areas[area].append(row)
    out = lines[:first]
    if zh:
        out += [
            "选择一个方向查看论文、代码和实验材料。每组都附有 [TCMLM 专题导读](" + root + "/topics/#guides)，可查研究背景、版本差异和复现条件。",
            "",
        ]
    else:
        out += [
            "Open a group for papers, code and experimental materials. [TCMLM guides](" + root + "/topics/#guides) explain the methods, release differences and requirements for replication.",
            "",
        ]
    for key, cn, en in TASK_AREAS:
        rows = areas[key]
        if not rows:
            continue
        title = f"{cn} · {len(rows)} 个问题" if zh else f"{en} · {len(rows)} questions"
        link = ("在主站按这一方向选读" if zh else "Browse related guides on TCMLM")
        out.extend(["<details>", f"<summary>{title}</summary>", "",
                    f"[{link}]({root}/topics/#{key})", "",
                    "| 研究问题 | 原始资料 | 版本、方法与解读 |" if zh else "| Question | Primary resources | Versions, methods and guides |",
                    "| --- | --- | --- |", *rows, "", "</details>", ""])
    out.append(("[如何引用数据库]" if zh else "[Cite the catalogue]") + f"({root}/about/cite/) · " +
               ("[版本记录]" if zh else "[Versions]") + f"({root}/about/versions/) · " +
               ("[使用与许可]" if zh else "[Reuse]") + f"({root}/about/reuse/) · " +
               ("[贡献与纠错]" if zh else "[Corrections]") + f"({root}/about/contribute/)")
    return out


def reading_paths(buckets: dict[str, list[dict]], lang: str, portal: str) -> list[str]:
    zh = lang == "zh"
    def t(cn, en):
        return cn if zh else en

    n = count_pack(buckets)
    quick = quick_sets(buckets)
    def jump(index, cn, en):
        return f"[{t(cn, en)} {len(quick[index])}](wiki/QuickFind.md#catalog-topic-{index+1})"

    paths = [
        (t("查论文", "Research"), f"[{t('论文与工具', 'Papers and tools')} {n['papers']}](wiki/Papers{t('', '_EN')}.md) · "
         f"[{t('综述', 'Surveys')} {n['surveys']}](wiki/Surveys{t('', '_EN')}.md) · " + jump(1, "附代码", "With code"), "papers"),
        (t("找数据", "Datasets"), f"[{t('完整目录', 'All datasets')} {n['datasets']}]({t(WIKI_DATASETS, WIKI_DATASETS_EN)}) · "
         + jump(2, "版本与访问", "Versions and access"), "datasets"),
        (t("选模型", "Models"), f"[{t('模型与产品', 'Models and products')} {n['models']}](wiki/Models{t('', '_EN')}.md) · "
         + jump(0, "中医权重入口", "TCM checkpoints"), "models"),
        (t("做评测", "Evaluation"), f"[{t('评测集', 'Benchmarks')}](wiki/Benchmarks{t('', '_EN')}.md#catalog-topic-1) · "
         f"[{t('评测论文', 'Evaluation papers')}](wiki/Benchmarks{t('', '_EN')}.md#catalog-topic-2)", "benchmarks"),
        (t("找导师", "People"), f"[{t('按地区与机构', 'By region and institution')} {n['people']}](wiki/People{t('', '_EN')}.md) · "
         f"[{t('专家与规范', 'Experts and standards')}](wiki/Expert{t('', '_EN')}.md)", "people"),
        (t("学中医", "Learn"), f"[{t('课程与大纲', 'Courses')} {n['courses']}](wiki/Courses{t('', '_EN')}.md) · "
         f"[{t('入门指南', 'Getting started')}](wiki/Getting-Started{t('', '_EN')}.md)", "materials"),
        (t("追踪进展", "Updates"), f"[{t('专利', 'Patents')} {n['patents']}]({t(WIKI_PATENTS, WIKI_PATENTS_EN)}) · "
         f"[{t('新闻', 'News')} {n['news']}](wiki/News{t('', '_EN')}.md) · " + jump(3, "期刊更正", "Corrections"), "news"),
    ]
    lines = [t("| 目标 | GitHub 目录 | 官网 |", "| Task | GitHub collections | Website |"),
             "| --- | --- | --- |"]
    for label, links, path in paths:
        site = f"[{t('筛选', 'Browse')}]({portal}/{path}/{t('', '?lang=en')})"
        if path == "news":
            site = f"[{t('专利', 'Patents')}]({portal}/patents/) · [{t('新闻', 'News')}]({portal}/news/)"
        lines.append(f"| **{label}** | {links} | {site} |")
    if any(x.get("clinical_registry") for x in buckets.get("expert", [])):
        guide = f"{portal}/{t('', 'en/')}topics/study-registrations/"
        title = t("核查临床研究", "Check studies")
        links = f"[{t('登记号、方案与论文', 'Registrations and papers')}](wiki/ClinicalStudies{t('', '_EN')}.md)"
        lines.insert(3, f"| **{title}** | {links} | [{t('对读样本与时间', 'Compare samples and dates')}]({guide}) |")
    jumps = [f"[{t(cn, en)} {len(group)}](wiki/Topics.md#catalog-topic-{i})"
             for i, ((_, cn, en), group) in enumerate(zip(RESEARCH_TOPICS, topic_groups(buckets)), 1)]
    lines += ["", t("**按研究方向**", "**Topics**") + " · " + " · ".join(jumps)]
    lines.extend(["", t("在这里核对题录和原始出处。在 [TCMLM](https://tcmlm.cn/) 读中英文解读、追踪论文与模型的关系、比较数据版本。两端分批更新，部分详情需登录。",
                         "Check citations and primary links here. [TCMLM](https://tcmlm.cn/en/) adds bilingual guides, links papers to models and compares dataset versions. The two collections update separately. Some details require sign-in."),
                  "", t("## 从研究任务入手", "## Start with a research task"), ""])
    index = catalog_index(buckets)
    if featured := index.get("medchatzh"):
        lines.extend(consultation_paper(featured, lang, portal))
    lines.extend([
                  t("| 想做什么 | 模型或基准 | 代码和来源 |", "| Task | Model or benchmark | Code and sources |"),
                  "| --- | --- | --- |"])
    for key, cn, en in [
        ("biancang", "运行文本模型", "Run a text model"),
        ("shizhengpt", "分析图像与四诊信号", "Study images and signals"),
        ("lingdan-v2", "比较推理训练阶段", "Compare training stages"),
        ("tcm-ladder", "评测多模态问答", "Evaluate multimodal QA"),
    ]:
        entry = index.get(key)
        if not entry:
            continue
        links = entry.get("links") or {}
        refs = []
        for keys, label in [(("正式发表", "DOI", "论文"), t("论文", "Paper")),
                            (CODE_LINK_KEYS, t("代码", "Code")),
                            (("HF", "数据集", "预训练数据"), t("数据", "Data")),
                            (("榜单",), t("榜单", "Scores"))]:
            url = first_link(links, keys)
            if url:
                refs.append(f"[{label}]({url})")
        name = display_name(entry, lang).replace("|", "\\|")
        weight = weight_url(entry)
        if weight:
            name = f"[{name}]({weight})"
        lines.append(f"| {t(cn, en)} | {name} | {' · '.join(refs)} |")
    if {"expert-gb-t-47335-2-2026", "expert-iso-23961-2-2021", "repo-evitcm-zenodo"} <= index.keys():
        path = "data/research/2026-12-27-standards-and-data.md" + ("" if zh else "#english")
        lines.append(f"| {t('统一研究数据的标注', 'Align research labels')} | "
                     f"[{t('7 组国标与 ISO 对照', '7 Chinese and ISO pairs')}]({path}) | "
                     f"{t('舌象、脉象、图谱与临床术语', 'Tongue, pulse, graphs and clinical terms')} |")
    tongue = index.get("ds-tcm-tongue", {}).get("links", {}).get("数据")
    dmt = index.get("ds-dmt-t2net", {}).get("links", {}).get("申请说明")
    if tongue and dmt:
        path = "data/research/2026-12-27-tongue.md" + ("" if zh else "#english")
        lines.append(f"| {t('选择舌照数据', 'Choose tongue images')} | "
                     f"[TCM-Tongue]({tongue}) · [DMT]({dmt}) | "
                     f"[{t('13 份资料与标注', '13 datasets and labels')}]({path}) · "
                     f"[{t('舌象、脉象和闻诊怎么比', 'Comparing tongue, pulse and voice')}](data/research/2026-12-27-diagnostic-signals.md{'' if zh else '#english'}) |")
    if {"kampobench", "ds-kampobench", "paper-pmid-35337317"} <= index.keys():
        path = "data/research/2026-12-28-clinical-exams.md" + ("" if zh else "#english")
        rubric = index["paper-pmid-35337317"]["links"]["DOI"]
        code = index["ds-kampobench"]["links"]["评测代码"]
        training_link = ""
        if {"paper-pmid-40169164", "ds-ptb-cmexam", "hf-zhongjing-acp"} <= index.keys():
            teaching = "data/research/2026-12-28-clinical-training.md" + ("" if zh else "#english")
            training_link = f" · [{t('怎样读懂评测分数', 'Interpret scores')}]({teaching})"
        lines.append(f"| {t('评测多轮问诊', 'Evaluate clinical interviews')} | "
                     f"[KampoBench]({code}) · [{t('临床技能考试', 'Kampo OSCE')}]({rubric}) | "
                     f"[{t('脚本、评分表与题库权限', 'Scripts, rubrics and access')}]({path}){training_link} |")
    if {"patent-cn102509318a", "patent-cn117708338a"} <= index.keys():
        path = "data/research/2026-12-28-exam-signals.md" + ("" if zh else "#english")
        chart = index["patent-cn102509318a"]["links"]["专利"]
        notes = index["patent-cn117708338a"]["links"]["专利"]
        family_link = ""
        if {"patent-us20190163873a1", "patent-wo2024016992a1"} <= index.keys():
            family = "data/research/2026-12-28-patent-reading.md" + ("" if zh else "#english")
            family_link = f" · [{t('同族与研究团队', 'Families and teams')}]({family})"
        lines.append(f"| {t('怎样读四诊专利', 'Read examination patents')} | "
                     f"[{t('舌照校色', 'Color chart')}]({chart}) · [{t('病历抽取', 'Clinical text')}]({notes}) | "
                     f"[{t('七个问题看采集、推理和同族', 'Acquisition, inference and patent families')}]({path}){family_link} |")
    if {"paper-jimw-2007-0118", "paper-pmid-40481553"} <= index.keys():
        path = "data/research/2026-12-28-tongue-mining.md" + ("" if zh else "#english")
        contour = index["paper-jimw-2007-0118"]["links"]["原刊"]
        software = index["paper-pmid-40481553"]["links"]["固定版本"]
        lines.append(f"| {t('怎么比较中医 AI 实验', 'Compare TCM AI studies')} | "
                     f"[{t('舌图分割', 'Segmentation')}]({contour}) · [SinoMedminer]({software}) | "
                     f"[{t('从照片、病历到方剂的七个问题', 'Seven questions on images, records and formulas')}]({path}) |")
    if {"hf-hwtcmner", "hf-deeppulse-embedding-m3", "ds-gancao-tcm-instruct"} <= index.keys():
        path = "data/research/2026-12-28-clinical-text.md" + ("" if zh else "#english")
        tagger = index["hf-hwtcmner"]["links"]["模型"]
        retriever = index["hf-deeppulse-embedding-m3"]["links"]["模型"]
        lines.append(f"| {t('从病历找证据', 'Find evidence in notes')} | "
                     f"[{t('识别术语', 'Tag terms')}]({tagger}) · [{t('检索段落', 'Retrieve passages')}]({retriever}) | "
                     f"[{t('对照模型、数据版本与使用条件', 'Compare releases and terms')}]({path}) |")
    if {"patent-cn109190113a", "person-xie-yonghong", "person-zhang-dezheng"} <= index.keys():
        path = "data/research/2026-12-28-patent-teams.md" + ("" if zh else "#english")
        patent = index["patent-cn109190113a"]["links"]["专利"]
        team = index["person-xie-yonghong"]["supervision_source"]
        lines.append(f"| {t('从专利找研究团队', 'Trace patents to teams')} | "
                     f"[{t('典籍知识图谱', 'Medical classics graph')}]({patent}) · [{t('谢永红', 'Yonghong Xie')}]({team}) | "
                     f"[{t('核对同族、导师和毕业去向', 'Check families, supervision and graduate outcomes')}]({path}) |")
    if {"ds-cmm-95", "tool-herbmet-zenodo", "paper-pmid-39165116"} <= index.keys():
        path = "data/research/2026-12-28-herbal-identification.md" + ("" if zh else "#english")
        photos = index["ds-cmm-95"]["links"]["Figshare"]
        code = index["tool-herbmet-zenodo"]["links"]["GitHub"]
        extras = ""
        if {"paper-herb-zone-audit", "model-herb-zone-checkpoints"} <= index.keys():
            evidence = "data/research/2026-12-28-herbal-evidence.md" + ("" if zh else "#english")
            extras = f" · [{t('模型看对部位了吗', 'What did the model see?')}]({evidence})"
        lines.append(f"| {t('识别中药材', 'Identify herbal materials')} | "
                     f"[{t('95 类药材图像', '95 image classes')}]({photos}) · [HerbMet]({code}) | "
                     f"[{t('图像、光谱和代谢组怎么选', 'Images, spectra or metabolomics?')}]({path}){extras} |")
    if {"hf-hanviet-yhct", "hf-hanviet-yhct-v2", "ds-yhct-pilot"} <= index.keys():
        path = "data/research/2026-12-28-medical-translation.md" + ("" if zh else "#english")
        cfg = index["hf-hanviet-yhct-v2"]["links"]["推理设置"]
        pilot = index["ds-yhct-pilot"]["links"]["版本目录"]
        lines.append(f"| {t('比较汉越医籍翻译', 'Compare Han–Viet translation')} | "
                     f"[{t('逐字读音设置', 'Character readings')}]({cfg}) · [YHCT]({pilot}) | "
                     f"[{t('版本、试题与 21 个专利族', 'Revisions, questions and 21 patent families')}]({path}) |")
    if {"ds-pulse-vascular-age", "tool-ifrcnet-v1"} <= index.keys():
        path = "data/research/2026-12-27-data-versions.md" + ("" if zh else "#english")
        pulse = index["ds-pulse-vascular-age"]["links"]["DOI"]
        code = index["tool-ifrcnet-v1"]["links"]["DOI"]
        lines.append(f"| {t('核对数据与代码版本', 'Verify data and code versions')} | "
                     f"[{t('脉搏波文件', 'Pulse files')}]({pulse}) · [IF-RCNet]({code}) | "
                     f"[{t('脉搏、舌图与体质问卷', 'Pulse, tongue and questionnaire records')}]({path}) |")
    if {"ds-cs-a-acupoint-corpus", "ds-acusim", "ds-tcmacueval-091"} <= index.keys():
        path = "data/research/2026-12-27-acupuncture.md" + ("" if zh else "#english")
        corpus = index["ds-cs-a-acupoint-corpus"]["links"]["DOI"]
        images = index["ds-acusim"]["links"]["Dryad"]
        evidence_link = ""
        if {"thesis-sun-virtual-acupuncture", "protocol-osf-ws937", "paper-pham-learning-curves"} <= index.keys():
            evidence_path = "data/research/2026-12-28-training-evidence.md" + ("" if zh else "#english")
            evidence_link = f" · [{t('核对教学证据', 'Trace teaching evidence')}]({evidence_path})"
        audit_link = ""
        if {"paper-acupuncture-schema-qa", "tool-acugrl-zenodo", "ds-stricta-reproduction"} <= index.keys():
            audit_path = "data/research/2026-12-28-acupuncture-evidence.md" + ("" if zh else "#english")
            audit_link = f" · [{t('核对 AI 与试验证据', 'Check AI and trial evidence')}]({audit_path})"
        measurement_link = ""
        if {"paper-pmid-22492604", "patent-jp4899048b2", "ds-metaacupoint"} <= index.keys():
            measurement_path = "data/research/2026-12-28-acupoint-measurement.md" + ("" if zh else "#english")
            measurement_link = f" · [{t('定位误差与训练反馈', 'Location error and feedback')}]({measurement_path})"
        lines.append(f"| {t('选择针灸 AI 数据', 'Choose acupuncture AI data')} | "
                     f"[CS-A]({corpus}) · [AcuSim]({images}) | "
                     f"[{t('12 份资料与复现条件', '12 resources and replication checks')}]({path}){measurement_link}{evidence_link}{audit_link} |")
    if {"sceikg", "ds-smgcn-set2set", "ds-chiba-koisho"} <= index.keys():
        path = "data/research/2026-12-27-graphs-and-editions.md" + ("" if zh else "#english")
        lines.append(f"| {t('复查图谱、处方数据与古籍底本', 'Trace graphs, prescriptions and editions')} | "
                     f"[SCEIKG]({index['sceikg']['links']['DOI']}) · "
                     f"[Set2Set]({index['ds-smgcn-set2set']['links']['作者目录']}) | "
                     f"[{t('图谱版本与 33 份馆藏对照', 'Graph versions and 33 library matches')}]({path}) |")
    if {"ds-tcmindex-f5-01", "paper-pmid-32952598"} <= index.keys():
        path = "data/research/2026-12-27-text-mining.md" + ("" if zh else "#english")
        lines.append(f"| {t('从古籍与处方中提取信息', 'Mine classical texts and formulas')} | "
                     f"[CHDSC]({index['paper-pmid-32952598']['links']['DOI']}) · "
                     f"[TCM Index]({index['ds-tcmindex-hub']['links']['数据集']}) | "
                     f"[{t('19 篇方法实例与 11 份统计口径', '19 studies and 11 reporting units')}]({path}) |")
    if {"hf-biancang", "hf-chattcm", "ds-baize-corpus"} <= index.keys():
        path = "data/research/2026-12-27-model-files.md" + ("" if zh else "#english")
        versions_link = ""
        if {"tool-abstention-tcm", "paper-zhongjing-local-tcmeval", "ds-acupunctureeval-hf"} <= index.keys():
            versions_path = "data/research/2026-12-28-model-versions.md" + ("" if zh else "#english")
            versions_link = f" · [{t('下载前查版本', 'Check before downloading')}]({versions_path})"
        lines.append(f"| {t('选中医大模型和训练数据', 'Match models to training data')} | "
                     f"[ChatTCM]({index['hf-chattcm']['links']['ChatTCM-7B-Pretrain']}) · "
                     f"[{t('白泽语料', 'Baize corpus')}]({index['ds-baize-corpus']['links']['数据集']}) | "
                     f"[{t('60 个版本入口与文件类型', '60 repository revisions and file types')}]({path}){versions_link} |")
    if {"patent-cn104224138a", "patent-cn115171842a", "patent-cn116665849a"} <= index.keys():
        path = "data/research/2026-12-27-patent-families.md" + ("" if zh else "#english")
        pulse = index["patent-cn104224138a"]["links"]["专利"]
        formula = index["patent-cn115171842a"]["links"]["专利"]
        lines.append(f"| {t('按同族查专利', 'Trace patent families')} | "
                     f"[{t('脉象采集', 'Pulse recording')}]({pulse}) · [{t('中药推荐', 'Herb selection')}]({formula}) | "
                     f"[{t('同族去重', 'Counting families')}]({path}) · "
                     f"[{t('按任务读 34 个专利族', '34 families by task')}](data/research/2026-12-27-patent-evidence.md{'' if zh else '#english'}) |")
    contrasts = index.get("ds-tcm-term-llm-eval", {}).get("links", {}).get("版本 DOI")
    if contrasts and "ds-who-terminology-80-variants" in index:
        page = t("wiki/Terminology.md", "wiki/Terminology_EN.md")
        lines.append(f"| {t('核对中医英译', 'Compare TCM translations')} | "
                     f"[{t('术语与评测选用指南', 'Terminology and evaluation guide')}]({page}) | "
                     f"[{t('376 组对照', '376 contrasts')}]({contrasts}) |")
    tfdr = index.get("ds-tf-disease-corpus", {}).get("links", {}).get("版本 DOI")
    mhdr = index.get("ds-kiom-mhdr", {}).get("links", {}).get("版本 DOI")
    if tfdr and mhdr:
        guide = "data/research/2026-12-27-evidence-corpora.md"
        lines.append(f"| {t('从论文提取关系', 'Extract relations from papers')} | "
                     f"[TFDR]({tfdr}) · [MHDR]({mhdr}) | "
                     f"[{t('方剂与单味药语料对照', 'Compare formula and herb corpora')}]({guide}) |")
    clinical = index.get("tcm-clinical-ner", {}).get("links", {}).get("DOI")
    nested = index.get("dg-spantcm", {}).get("links", {}).get("DOI")
    if clinical and nested:
        guide = "data/research/2026-12-27-clinical-text-and-versions.md"
        lines.append(f"| {t('从病历中找出术语', 'Recognise clinical terms')} | "
                     f"[{t('人工标注', 'Annotation')}]({clinical}) · [DG-SpanTCM]({nested}) | "
                     f"[{t('比较标注方法和数据申请条件', 'Compare tasks and data access')}]({guide}) |")
    classical = index.get("paper-pmid-25574179", {}).get("links", {}).get("DOI")
    retrieval = index.get("ds-km-embedding", {}).get("links", {}).get("数据集")
    if classical and retrieval:
        guide = "data/research/2026-12-27-east-asian-models-and-texts.md"
        lines.append(f"| {t('核对东亚医籍与模型数据', 'Check East Asian sources and model data')} | "
                     f"[{t('东医宝鉴', 'Donguibogam')}]({classical}) · "
                     f"[{t('韩医检索', 'Korean retrieval')}]({retrieval}) | "
                     f"[{t('比较语料、版本与评测', 'Compare corpora, releases and tasks')}]({guide}) |")
    training = index.get("paper-pmid-42319862", {}).get("links", {}).get("DOI")
    readers = index.get("paper-pmid-36359575", {}).get("links", {}).get("DOI")
    if training and readers:
        guide = "data/research/2026-12-27-rehabilitation-and-cohorts.md"
        lines.append(f"| {t('评估针灸与推拿训练', 'Assess acupuncture and Tuina training')} | "
                     f"[CME-AQA]({training}) · [{t('读片一致性', 'Reader agreement')}]({readers}) | "
                     f"[{t('核对文件、样本和评分', 'Files, cohorts and measures')}]({guide}) |")
    formula = index.get("paper-tcm2vec", {}).get("links", {}).get("DOI")
    ranking = index.get("paper-pmid-37257707", {}).get("links", {}).get("DOI")
    if formula and ranking:
        guide = "data/research/2026-12-27-formula-models.md"
        lines.append(f"| {t('比较方剂分类与中药推荐', 'Compare formula classification and herb ranking')} | "
                     f"[TCM2Vec]({formula}) · [SMRGAT]({ranking}) | "
                     f"[{t('样本、代码和专利', 'Samples, code and patents')}]({guide}) |")
    leaf = index.get("leaf-tcm", {}).get("links", {}).get("论文")
    features = index.get("ds-leaf-tcm-features", {}).get("links", {}).get("文件目录")
    if leaf and features:
        guide = "data/research/2026-12-27-leaf-replication.md"
        lines.append(f"| {t('复现呼吸系统辨证实验', 'Replicate respiratory syndrome classification')} | "
                     f"[LEAF]({leaf}) · [{t('脚本和特征表', 'Scripts and features')}]({features}) | "
                     f"[{t('从 54,152 条病历中选出 3,253 条', 'From 54,152 records to 3,253')}]({guide}) |")
    if {"tool-hkust-lantern", "paper-pmid-35994848", "ds-insomnia-latent-appendices"} <= index.keys():
        primer = index["paper-pmid-35994848"]["links"]["DOI"]
        lantern = index["tool-hkust-lantern"]["links"]["软件与教程"]
        guide = "data/research/2026-12-28-syndrome-patterns.md" + ("" if zh else "#english")
        lines.append(f"| {t('看懂证候分组', 'Understand pattern grouping')} | "
                     f"[{t('隐树分析六步', 'Six-step primer')}]({primer}) · [Lantern]({lantern}) | "
                     f"[{t('从症状清单到隐树与计分', 'From checklists to trees and scoring')}]({guide}) |")
    if {"km-cpx-pilot", "development-llm-based-cpx", "paper-pmid-41286823"} <= index.keys():
        pilot = index["km-cpx-pilot"]["links"]["DOI"]
        rubric = index["development-llm-based-cpx"]["links"]["DOI"]
        guide = "data/research/2026-12-28-clinical-teaching.md" + ("" if zh else "#english")
        lines.append(f"| {t('评估 AI 模拟问诊', 'Evaluate AI patient interviews')} | "
                     f"[{t('模拟患者', 'Virtual patient')}]({pilot}) · [{t('评分与反馈', 'Scoring')}]({rubric}) | "
                     f"[{t('考试与评分表','Exams and scoring')}]({guide}) · [{t('模拟训练与反馈','Simulation and feedback')}](data/research/2026-12-28-simulation.md{'' if zh else '#english'}) |")
    if {"paper-pmid-35930958", "paper-pmid-31502983", "ds-eeg-acupuncture-dyads"} <= index.keys():
        guide = "data/research/2026-12-28-acupuncture-brain.md" + ("" if zh else "#english")
        lines.append(f"| {t('比较针刺动作与脑信号', 'Compare needling and brain signals')} | "
                     f"[{t('指套传感器', 'Tactile sensing')}]({index['paper-pmid-35930958']['links']['DOI']}) · "
                     f"[{t('脑电分类', 'EEG decoding')}]({index['paper-pmid-31502983']['links']['DOI']}) | "
                     f"[{t('双人脑电', 'Paired EEG')}]({index['ds-eeg-acupuncture-dyads']['links']['DOI']}) · "
                     f"[{t('脑影像与对照组', 'Imaging and controls')}]({guide}) |")
    if {"paper-zenodo-24750598", "paper-pmid-42649519", "ds-shennongdiet-supplement"} <= index.keys():
        guide = "data/research/2026-12-28-food-evidence.md" + ("" if zh else "#english")
        lines.append(f"| {t('追查食药问答的证据', 'Trace food and medicine evidence')} | "
                     f"[ShiYao-Bench]({index['paper-zenodo-24750598']['links']['DOI']}) · "
                     f"[ShenNongDiet]({index['paper-pmid-42649519']['links']['DOI']}) | "
                     f"[{t('补充文档', 'Supplement')}]({index['ds-shennongdiet-supplement']['links']['DOI']}) · "
                     f"[{t('目录、医案与验证', 'Sources and validation')}]({guide}) |")
    if {"paper-pmid-41155084", "ds-tcmid", "ds-tcm-id"} <= index.keys():
        guide = "data/research/2026-12-28-herbal-databases.md" + ("" if zh else "#english")
        lines.append(f"| {t('选择中药数据库', 'Choose a herbal database')} | "
                     f"[TCMID]({index['paper-pmid-29106634']['links']['DOI']}) · "
                     f"[TCM-ID]({index['ds-tcm-id']['links']['网站']}) | "
                     f"[MAMGN-HTI]({index['paper-pmid-41155084']['links']['DOI']}) · "
                     f"[{t('版本、证据与团队', 'Versions, evidence and teams')}]({guide}) |")
    if {"paper-hpr-gtcl", "tool-xdong-tcmpr", "ds-tcm-prescription-split-audit"} <= index.keys():
        guide = "data/research/2026-12-28-prescription-ranking.md" + ("" if zh else "#english")
        lines.append(f"| {t('比较中药处方推荐方法', 'Compare herb recommenders')} | "
                     f"[HPR-GTCL]({index['paper-hpr-gtcl']['links']['期刊']}) · "
                     f"[TCMPR]({index['tool-xdong-tcmpr']['links']['固定版本']}) | "
                     f"[{t('检查训练集划分', 'Check splits')}]({index['ds-tcm-prescription-split-audit']['links']['版本 DOI']}) · "
                     f"[{t('代码、指标和专利', 'Code, metrics and patents')}]({guide}) |")
    if {"ds-kiom-rx-api", "paper-kiom-ripplenet", "thesis-tsinghua-zhou-fordnet"} <= index.keys():
        guide = "data/research/2026-12-28-east-asian-formulas.md" + ("" if zh else "#english")
        lines.append(f"| {t('追溯方剂推荐的资料来源', 'Trace formula data and evidence')} | "
                     f"[{t('韩医处方接口', 'KIOM API')}]({index['ds-kiom-rx-api']['links']['开放数据门户']}) · "
                     f"[RippleNet]({index['paper-kiom-ripplenet']['links']['DOI']}) | "
                     f"[{t('清华学位论文', 'Tsinghua thesis')}]({index['thesis-tsinghua-zhou-fordnet']['links']['原始题录']}) · "
                     f"[{t('中日韩资料对照', 'China, Japan and Korea')}]({guide}) |")
    if {"ds-ctcmb-criteria", "tool-linglanmedbench", "expert-ahtcm-osce-2023"} <= index.keys():
        guide = "data/research/2026-12-28-tcm-assessment.md" + ("" if zh else "#english")
        lines.append(f"| {t('从考题到临床技能，怎样评测中医 AI', 'Assess TCM AI from exam questions to clinical skills')} | "
                     f"[CTCMB]({index['ds-ctcmb-criteria']['links']['固定版本']}) · "
                     f"[{t('灵兰代码', 'LingLan code')}]({index['tool-linglanmedbench']['links']['固定版本']}) | "
                     f"[{t('六站考核', 'Six-station OSCE')}]({index['expert-ahtcm-osce-2023']['links']['校方报道']}) · "
                     f"[{t('选题与评分指南', 'Choosing tasks and scores')}]({guide}) |")
    if {"expert-who-acupuncture-names-1993", "expert-who-acupuncture-training-2020", "pat-twm622486u"} <= index.keys():
        guide = "data/research/2026-12-29-acupuncture-training.md" + ("" if zh else "#english")
        lines.append(f"| {t('建立针灸教学检索库', 'Build an acupuncture teaching index')} | "
                     f"[{t('多语穴名', 'Point names')}]({index['expert-who-acupuncture-names-1993']['links']['馆藏']}) · "
                     f"[{t('培训基准', 'Training')}]({index['expert-who-acupuncture-training-2020']['links']['馆藏']}) | "
                     f"[{t('三维装置', '3D system')}]({index['pat-twm622486u']['links']['专利']}) · "
                     f"[{t('选版本、查证据', 'Editions and model files')}]({guide}) |")
    if {"expert-who-herbal-interactions", "paper-pmid-25733840", "tool-hdi-faers-refinement"} <= index.keys():
        guide = "data/research/2026-12-29-herb-drug-evidence.md" + ("" if zh else "#english")
        lines.append(f"| {t('核对中西药联用提醒', 'Check interaction alerts')} | "
                     f"[{t('医院研究', 'Hospital study')}]({index['paper-pmid-25733840']['links']['PubMed']}) · "
                     f"[WHO]({index['expert-who-herbal-interactions']['links']['出版页']}) | "
                     f"[{t('分类模型', 'Classifiers')}]({index['tool-hdi-faers-refinement']['links']['DOI']}) · "
                     f"[{t('读懂提示与报告', 'Alerts and reports')}]({guide}) |")
    if {"ds-herblens-vn","hf-duoclieu-vit","ds-viet-medi-species-2026"} <= index.keys():
        guide = "data/research/2026-12-28-herbal-images.md" + ("" if zh else "#english")
        lines.append(f"| {t('用照片识别药用植物和饮片', 'Identify medicinal plants and herbal slices')} | "
                     f"[{t('原图与物种','Source data')}]({index['ds-viet-medi-species-2026']['links']['DOI']}) · [{t('增量评测','Benchmark')}]({index['ds-herblens-vn']['links']['DOI']}) | "
                     f"[{t('选图评分','Data and scoring')}]({guide}) · [{t('越南标签','Vietnamese labels')}](data/research/2026-12-28-herbal-labels.md{'' if zh else '#english'}) · [{t('真伪与产地','Authentication')}](data/research/2026-12-28-herbal-auth.md{'' if zh else '#english'}) |")
    if {"thesis-jiang-tao-tongue","ds-shutcm-four-examinations","paper-pmid-40800731"} <= index.keys():
        guide = "data/research/2026-12-28-diagnostic-evidence.md" + ("" if zh else "#english")
        lines.append(f"| {t('追溯舌照、脉搏波和腹诊数据', 'Trace tongue images, pulse and palpation data')} | "
                     f"[{t('舌色标准','Colour report')}]({index['expert-iso-tr-20498-5-2019']['links']['ISO']}) · [{t('腕脉与心电','Pulse and ECG')}]({index['paper-pmid-40800731']['links']['PubMed']}) | "
                     f"[{t('设备、数据、师承和论文', 'Devices, data, mentors and papers')}]({guide}) |")
    if {"tool-kampobench-workflow","tool-mtcmb-workflow","tool-diagcommit-workflow"} <= index.keys():
        guide = "data/research/2026-12-28-benchmark-reproduction.md" + ("" if zh else "#english")
        lines.append(f"| {t('复核中医大模型成绩', 'Reproduce TCM evaluations')} | "
                     f"[KampoBench]({index['tool-kampobench-workflow']['links']['代码版本']}) · [MTCMB]({index['tool-mtcmb-workflow']['links']['代码版本']}) | "
                     f"[{t('15 个工具的版本、评分方法与许可', 'Versions, scoring and terms for 15 tools')}]({guide}) |")
    task = index.get("tcm-tbosd", {})
    access = index.get("ds-tcm-tbosd", {}).get("links", {}).get("申请说明")
    overview = task.get("links", {}).get("论文")
    if access and overview:
        comparison = "data/research/2026-12-27-ccl-and-patents.md"
        lines.append(
            f"| {t('比较辨证与药名预测', 'Compare pattern and herb prediction')} "
            f"| [TCM-TBOSD]({overview}) · CCL 2025 "
            f"| [{t('四篇报告对照', 'Compare four reports')}]({comparison}) · "
            f"[{t('数据申请', 'Data access')}]({access}) · "
            f"[{t('主站解读（需登录）', 'Research notes (sign-in)')}]({portal.rstrip('/')}/items/tcm-tbosd/) |"
        )
    chart = index.get("ds-kyoto-rb00002347", {}).get("links", {})
    if chart.get("DOI") and chart.get("馆藏原书"):
        guide = "data/research/2026-12-27-kyoto-and-ai.md"
        lines.append(
            f"| {t('核对古医书转录', 'Check a historical transcription')} "
            f"| [{t('行医八事图', 'Xing yi ba shi tu')}]({chart['DOI']}) "
            f"| [{t('馆藏原书', 'Library copy')}]({chart['馆藏原书']}) · "
            f"[{t('原图与转录对照', 'Compare scans and transcriptions')}]({guide}) |"
        )
    if "paper-doi-9e6fa7e045d9" in index:
        guide = "data/research/2026-12-29-tcm-entity-recognition.md"
        root = portal.rstrip("/") + ("" if zh else "/en")
        lines.append(
            f"| {t('从医案识别中医术语', 'Find TCM terms in case narratives')} "
            f"| [{t('新安医案标注', 'Xin’an annotations')}](https://www.sinomed.ac.cn/article.do?ui=2025441516) · "
            f"[{t('12 篇论文', '12 papers')}]({guide}) "
            f"| [{t('标注、评测与问答', 'Labels, evaluation and QA')}]({root}/topics/entity-recognition/) · "
            "[RIS](data/citations/tcm-entity-recognition.ris) · [BibTeX](data/citations/tcm-entity-recognition.bib) |"
        )
    if all(key in index for key in FOUR_EXAM_READING_IDS):
        guide = "data/research/2026-12-29-four-examinations.md"
        root = portal.rstrip("/") + ("" if zh else "/en")
        lines.append(
            f"| {t('读懂四诊和药材感知实验', 'Interpret TCM signal studies')} "
            f"| [{t('96 次录音来自几个人？', 'Who made the 96 recordings?')}]({guide}) "
            f"| [{t('从采集到评价', 'From collection to evaluation')}]({root}/topics/four-examinations/) · "
            "[RIS](data/citations/four-examinations.ris) · [BibTeX](data/citations/four-examinations.bib) |"
        )
    if all(key in index for key in EVALUATION_READING_IDS):
        guide = "data/research/2026-12-29-evaluation-units.md"
        root = portal.rstrip("/") + ("" if zh else "/en")
        lines.append(
            f"| {t('核对评测样本与指标', 'Check samples and metrics')} "
            f"| [{t('5,120 道题来自多少张图？', 'How many images underlie 5,120 questions?')}]({guide}) "
            f"| [{t('看懂评测数字', 'Reading the numbers')}]({root}/topics/evaluation-units/) · "
            f"[{t('题录与计数', 'Checking sources')}](data/research/2026-12-29-source-checks.md) · "
            "[RIS](data/citations/evaluation-units.ris) · [BibTeX](data/citations/evaluation-units.bib) |"
        )
    return grouped_reading_paths(lines, lang, portal) + [""]


def model_table(entries: list[dict], lang: str) -> list[str]:
    if not entries:
        return []
    if lang == "zh":
        header = [
            "| 模型 | 年 | 机构 | 特色 | 链接 |",
            "| --- | :---: | --- | --- | --- |",
        ]
    else:
        header = [
            "| Model | Year | Org | Focus | Links |",
            "| --- | :---: | --- | --- | --- |",
        ]
    rows = []
    for entry in entries:
        name = display_name(entry, lang).replace("|", "/")
        year = str(year_of(entry) or "—")
        org = first_org(entry, lang).replace("|", "/")
        focus = focus_labels(entry, lang).replace("|", "/")
        links = compact_model_links(entry, lang)
        rows.append(f"| **{name}** | {year} | {org} | {focus} | {links} |")
    return header + rows


def build_model_section(buckets: dict[str, list[dict]], lang: str) -> list[str]:
    tcm = buckets["model_tcm"]
    general = buckets["model_general"]
    products = buckets["model_product"]
    east_asian = buckets["model_east_asian"]
    hf = buckets["model_hf"]
    open_tcm = [e for e in tcm if is_open_weights(e)]
    paper_tcm = [e for e in tcm if not is_open_weights(e)]

    title = "## 中医模型与权重" if lang == "zh" else "## Models and weights"
    hint = (
        "按发布形式分组。模型卡、权重、代码和训练数据的使用条件可能不同。"
        if lang == "zh"
        else "The table above is a shortlist. Expand the folds for public checkpoints, paper-only models, general Chinese medical bases, closed products, and Kampo/Korean-medicine work."
    )
    lines = [title, "", hint, ""]
    if open_tcm:
        summary = (
            f"有权重入口的模型，共 {len(open_tcm)} 个"
            if lang == "zh"
            else f"Public weights ({len(open_tcm)})"
        )
        lines += fold(summary, model_table(open_tcm, lang))

    if paper_tcm:
        summary = (
            f"只有论文或产品、没有核验权重的（{len(paper_tcm)}）"
            if lang == "zh"
            else f"Paper or product only, no verified weights ({len(paper_tcm)})"
        )
        lines += fold(summary, emit_list(paper_tcm, lang, format_resource_line))
    if general:
        summary = (
            f"通用中文医疗模型，常当底座或对照（{len(general)}）"
            if lang == "zh"
            else f"General Chinese medical models, often used as bases ({len(general)})"
        )
        lines += fold(summary, emit_list(general, lang, format_resource_line))
    if products:
        summary = (
            f"闭源中文医疗产品，无核验权重（{len(products)}）"
            if lang == "zh"
            else f"Closed Chinese medical products, no verified weights ({len(products)})"
        )
        lines += fold(summary, emit_list(products, lang, format_resource_line))
    if east_asian:
        summary = (
            f"日韩汉方 / 韩医模型与系统（{len(east_asian)}）"
            if lang == "zh"
            else f"Kampo / Korean-medicine models and systems ({len(east_asian)})"
        )
        lines += fold(summary, emit_list(east_asian, lang, format_resource_line))
    if hf:
        summary = (
            f"Hugging Face 上的其他尺寸和 GGUF（{len(hf)}）"
            if lang == "zh"
            else f"Other Hugging Face sizes and GGUF ({len(hf)})"
        )
        lines += fold(summary, [format_dataset_line(e, lang) for e in hf])
    conversions = conversion_table([*tcm, *hf])
    if conversions:
        text = ("第三方 GGUF 转换与原模型对照" if lang == "zh"
                else "Third-party GGUF conversions by source model")
        page = "Models.md" if lang == "zh" else "Models_EN.md"
        lines += [f"[{text}](wiki/{page}#gguf-conversions)", ""]
    return lines


# First match wins. More specific campuses go before the parent city.
REGION_RULES: list[tuple[str, str, tuple[str, ...]]] = [
    ("马来西亚", "Malaysia", ("马来西亚", "马来亚大学", "拉曼大学", "Universiti Tunku Abdul Rahman")),
    ("越南", "Viet Nam", ("西贡大学", "越南", "Saigon University")),
    ("泰国", "Thailand", ("朱拉隆功大学", "泰国国家电子", "Chulalongkorn University")),
    ("英国", "United Kingdom", ("杜伦大学", "爱丁堡大学", "利物浦大学", "University of Edinburgh")),
    ("瑞士", "Switzerland", ("苏黎世大学", "University of Zurich")),
    ("比利时", "Belgium", ("布鲁塞尔自由大学", "Vrije Universiteit Brussel")),
    ("希腊", "Greece", ("西阿提卡大学", "University of West Attica")),
    ("西班牙", "Spain", ("马德里理工大学", "Universidad Politécnica de Madrid")),
    ("广东", "Guangdong", ("哈尔滨工业大学（深圳）", "香港中文大学（深圳）", "深圳", "广州", "横琴", "广东", "华南理工", "暨南", "广药", "招联", "腾讯", "固生堂", "华为云")),
    ("山东", "Shandong", ("哈尔滨工业大学（威海）", "山东", "齐鲁工业", "步长", "东阿")),
    ("上海", "Shanghai", ("上海", "龙华医院妇科学术传承", "复旦", "同济", "华东师范", "华东理工", "道生")),
    ("江苏", "Jiangsu", ("苏州", "江南大学", "南京", "江苏", "中国药科", "康缘", "大经中医")),
    ("浙江", "Zhejiang", ("浙江", "杭州", "脉景", "微医")),
    ("安徽", "Anhui", ("安徽", "合肥工业", "中国科学技术大学", "科大讯飞")),
    ("福建", "Fujian", ("福建", "厦门", "福耀", "观健在")),
    ("江西", "Jiangxi", ("江西", "华润江中")),
    ("天津", "Tianjin", ("天津", "天士力", "依脉", "天大智图", "国家超级计算天津", "南开")),
    ("北京", "Beijing", ("北京", "清华", "北京大学", "首都", "中国中医科学院", "中国科学院计算", "国家蛋白质", "博奥", "同仁堂", "中日友好", "解放军总医院", "中科闻歌", "传神")),
    ("日本", "Japan", ("日本东北大学", "広島大学病院", "庆应义塾大学", "明治药科大学", "福岛县立医科大学", "东京大学", "鹿儿岛大学", "名古屋大学", "九州工业大学", "国际医疗福祉大学", "冈山大学", "森之宫医疗大学", "千叶", "北里", "富山大学", "東海大学医学部")),
    ("辽宁", "Liaoning", ("辽宁", "沈阳", "东北大学", "大连化学")),
    ("吉林", "Jilin", ("长春", "吉林")),
    ("黑龙江", "Heilongjiang", ("黑龙江", "哈尔滨")),
    ("河北", "Hebei", ("河北",)),
    ("山西", "Shanxi", ("山西", "中北大学", "太原")),
    ("河南", "Henan", ("河南", "郑州")),
    ("湖北", "Hubei", ("湖北", "武汉")),
    ("湖南", "Hunan", ("湖南", "智慧眼", "吉首")),
    ("广西", "Guangxi", ("广西", "南宁师范大学",)),
    ("海南", "Hainan", ("海南",)),
    ("重庆", "Chongqing", ("重庆", "西南大学")),
    ("四川", "Sichuan", ("四川", "成都")),
    ("贵州", "Guizhou", ("贵州",)),
    ("云南", "Yunnan", ("云南",)),
    ("西藏", "Tibet", ("西藏", "拉萨")),
    ("陕西", "Shaanxi", ("陕西", "西北大学")),
    ("甘肃", "Gansu", ("甘肃",)),
    ("青海", "Qinghai", ("青海",)),
    ("宁夏", "Ningxia", ("宁夏",)),
    ("新疆", "Xinjiang", ("新疆",)),
    ("内蒙古", "Inner Mongolia", ("内蒙古", "包头")),
    ("香港", "Hong Kong", ("香港",)),
    ("澳门", "Macao", ("澳门",)),
    ("台湾", "Taiwan", ("中国医药大学", "亚洲大学（台湾）", "阳明交通大学", "长庚", "国立东华大学")),
    ("韩国", "Korea", ("庆熙", "嘉泉大学", "尚志大学", "东新大学", "釜山", "圆光", "大邱", "韩国韩医学研究院")),
    ("新加坡", "Singapore", ("新加坡", "南洋理工大学")),
    ("美国", "United States", ("密苏里", "University of California", "加州大学圣迭戈分校", "波特兰州立大学",)),
    ("澳大利亚", "Australia", ("西悉尼", "Western Sydney University", "RMIT University",)),
]
REGION_ORDER = [
    "北京", "天津", "河北", "山西", "内蒙古", "辽宁", "吉林", "黑龙江",
    "上海", "江苏", "浙江", "安徽", "福建", "江西", "山东", "河南",
    "湖北", "湖南", "广东", "广西", "海南", "重庆", "四川", "贵州", "云南",
    "西藏", "陕西", "甘肃", "青海", "宁夏", "新疆",
    "香港", "澳门", "台湾", "日本", "韩国", "新加坡", "马来西亚", "越南", "泰国",
    "美国", "澳大利亚", "英国", "瑞士", "比利时", "希腊", "西班牙", "其他",
]
REGION_EN = {zh: en for zh, en, _ in REGION_RULES}
REGION_EN["其他"] = "Other"
CITY_REGION = {
    "北京": "北京",
    "天津": "天津",
    "拉萨": "西藏",
    "西宁": "青海",
    "兰州": "甘肃",
    "银川": "宁夏",
    "乌鲁木齐": "新疆",
    "呼和浩特": "内蒙古",
    "通辽": "内蒙古",
    "包头": "内蒙古",
    "沈阳": "辽宁",
    "长春": "吉林",
    "哈尔滨": "黑龙江",
    "上海": "上海",
    "南京": "江苏",
    "杭州": "浙江",
    "合肥": "安徽",
    "福州": "福建",
    "厦门": "福建",
    "南昌": "江西",
    "太原": "山西",
    "石家庄": "河北",
    "保定": "河北",
    "咸阳": "陕西",
    "济南": "山东",
    "郑州": "河南",
    "武汉": "湖北",
    "长沙": "湖南",
    "吉首": "湖南",
    "广州": "广东",
    "深圳": "广东",
    "南宁": "广西",
    "海口": "海南",
    "重庆": "重庆",
    "成都": "四川",
    "贵阳": "贵州",
    "昆明": "云南",
    "西安": "陕西",
    "香港": "香港",
    "澳门": "澳门",
}
UNIVERSITIES = (
    "哈尔滨工业大学（深圳）",
    "哈尔滨工业大学（威海）",
    "香港中文大学（深圳）",
    "中国科学院上海药物研究所",
    "中国科学院大连化学物理研究所",
    "中国科学院计算技术研究所",
    "国家蛋白质科学中心（北京）",
    "中医药广东省实验室",
    "中国中医科学院",
    "北京中医药大学",
    "上海中医药大学",
    "南京中医药大学",
    "广州中医药大学",
    "天津中医药大学",
    "成都中医药大学",
    "浙江中医药大学",
    "湖南中医药大学",
    "福建中医药大学",
    "广西中医药大学",
    "云南中医药大学",
    "贵州中医药大学",
    "安徽中医药大学",
    "江西中医药大学",
    "山东中医药大学",
    "河南中医药大学",
    "湖北中医药大学",
    "辽宁中医药大学",
    "长春中医药大学",
    "黑龙江中医药大学",
    "陕西中医药大学",
    "北京交通大学",
    "北京科技大学",
    "北京航空航天大学",
    "北京工业大学",
    "北京邮电大学",
    "首都师范大学",
    "首都医科大学",
    "华东师范大学",
    "华东理工大学",
    "上海交通大学",
    "上海工程技术大学",
    "中国药科大学",
    "南京医科大学",
    "南京大学",
    "齐鲁工业大学",
    "山东大学",
    "沈阳药科大学",
    "东北大学",
    "哈尔滨工业大学",
    "吉林工商学院",
    "河北中医药大学",
    "河北大学",
    "山西中医药大学",
    "中北大学",
    "海南医科大学",
    "南宁师范大学",
    "河北北方学院",
    "河南工业大学",
    "郑州大学",
    "合肥工业大学",
    "西南大学",
    "深圳大学",
    "华南理工大学",
    "香港浸会大学",
    "香港中文大学",
    "香港大学",
    "澳门科技大学",
    "澳门大学",
    "厦门大学",
    "广东工业大学",
    "湖南大学",
    "贵州医科大学",
    "福耀科技大学",
    "浙江工商大学",
    "内蒙古民族大学",
    "内蒙古医科大学",
    "内蒙古大学",
    "青海大学",
    "西藏大学",
    "新疆医科大学",
    "新疆大学",
    "包头医学院",
    "吉首大学",
    "南开大学",
    "西北大学",
    "浙江大学",
    "天津大学",
    "清华大学",
    "北京大学",
    "复旦大学",
    "同济大学",
    "暨南大学",
    "中国医药大学",
    "长庚大学",
    "东华大学",
    "千叶大学",
    "北里大学",
    "庆熙大学",
    "釜山大学",
    "圆光大学",
    "大邱庆北科学技术院",
    "新加坡国立大学",
    "密苏里大学",
    "西悉尼大学",
)


def _orgs_zh(entry: dict) -> list[str]:
    saved = entry.get("_orgs_zh")
    if isinstance(saved, list) and saved:
        return [str(x) for x in saved]
    orgs = entry.get("orgs") or []
    return [str(x) for x in orgs]


# A campus or explicit disambiguator takes priority over the parent university.
CAMPUS_LABELS = (
    ("厦门大学马来西亚分校", "马来西亚", "厦门大学马来西亚分校"),
    ("Xiamen University Malaysia", "马来西亚", "厦门大学马来西亚分校"),
    ("东北大学（日本）", "日本", "东北大学（日本）"),
    ("日本东北大学", "日本", "东北大学（日本）"),
    ("西交利物浦大学", "江苏", "西交利物浦大学"),
    ("香港中文大学（深圳）", "广东", "香港中文大学（深圳）"),
    ("哈尔滨工业大学（深圳）", "广东", "哈尔滨工业大学（深圳）"),
    ("哈尔滨工业大学（威海）", "山东", "哈尔滨工业大学（威海）"),
)


def _campus(primary: str) -> tuple[str, str] | None:
    for term, region, label in CAMPUS_LABELS:
        if term in primary:
            return region, label
    if "清华大学" in primary and "（台湾）" in primary:
        return "台湾", "清华大学（台湾）"
    if "东华大学资讯工程学系" in primary:
        return "台湾", "东华大学（台湾）"
    return None


def _region_of(orgs: list[str], summary: str) -> str:
    if orgs and (campus := _campus(orgs[0])):
        return campus[0]
    prefix = re.match(r"^([\u4e00-\u9fff·]{2,8})[。．]", summary or "")
    if prefix and prefix.group(1) in CITY_REGION:
        return CITY_REGION[prefix.group(1)]
    for org in orgs:
        for region, _en, keys in REGION_RULES:
            if any(key in org for key in keys):
                return region
    return "其他"


def _university_of(orgs: list[str]) -> str:
    if orgs and (campus := _campus(orgs[0])):
        return campus[1]
    for name in UNIVERSITIES:
        if orgs and name in orgs[0]:
            return name
    return orgs[0] if orgs else "其他"


def _person_group(entry: dict) -> tuple[str, str]:
    orgs = _orgs_zh(entry)
    summary = entry.get("summary_zh") or ""
    region = _region_of(orgs, summary)
    if entry.get("section") == "高校":
        unit = _university_of(orgs)
    else:
        unit = orgs[0] if orgs else "其他"
    return region, unit


def _unit_label(entry: dict, unit_zh: str, lang: str) -> str:
    if lang != "en":
        return unit_zh
    orgs = entry.get("orgs") or []
    if not orgs or re.search(r"[\u4e00-\u9fff]", str(orgs[0])):
        return unit_zh
    parts = [part.strip() for part in str(orgs[0]).split(",") if part.strip()]
    for part in reversed(parts):
        if re.search(r"University|Hospital|Institute|Academy|College|Group", part):
            return part
    return parts[-1] if parts else unit_zh


PERSON_SECTION_ORDER = ("高校", "科研院所", "产业", "医院")


RELATED_NEWS_TO_EXPERT_SECTION = {
    "news-202611-diabetes-classic-formula-consensus": "临床规范",
    "news-202611-beijing-influenza-tcm-scheme": "临床规范",
    "news-202611-shandong-respiratory-tcm-scheme": "临床规范",
    "news-202611-gansu-influenza-tcm-scheme": "临床规范",
    "news-202612-tianjin-influenza-tcm-scheme": "临床规范",
    "news-202612-guizhou-influenza-tcm-scheme": "临床规范",
    "news-202610-tcm-nursing-schemes": "临床规范",
    "news-202611-cde-cultivated-bezoar-guidance": "科研与项目",
    "news-202611-cde-tcm-injection-eval-reqs": "科研与项目",
}


def related_news_by_expert_section(items: list[dict]) -> dict[str, list[dict]]:
    """Map selected existing news entries into expert sections without changing their type."""
    by_id = {e.get("id"): e for e in published(items)}
    out: dict[str, list[dict]] = {}
    for nid, sec in RELATED_NEWS_TO_EXPERT_SECTION.items():
        entry = by_id.get(nid)
        if not entry or entry.get("type") != "news":
            continue
        out.setdefault(sec, []).append(entry)
    for sec, rows in out.items():
        rows.sort(key=lambda x: (year_of(x), x.get("date") or "", x.get("name") or ""), reverse=True)
    return out


def format_expert_related_line(entry: dict, lang: str) -> str:
    line = format_expert_line(entry, lang)
    note = "（原在新闻栏）" if lang == "zh" else " (listed under News)"
    if " — " in line:
        left, right = line.rsplit(" — ", 1)
        return f"{left}{note} — {right}"
    return line + note

EXPERT_SECTION_ORDER = (
    "临床规范",
    "标准",
    "药典与质量规范",
    "医保与药品目录",
    "经典名方与制剂",
    "古籍与医案",
    "传承与人才",
    "科研与项目",
    "民族医药与国际化",
    "药材与产业",
)
EXPERT_SECTION_EN = {
    "临床规范": "Clinical norms",
    "标准": "Standards",
    "药典与质量规范": "Pharmacopoeia & quality",
    "医保与药品目录": "Insurance & drug lists",
    "经典名方与制剂": "Classic formulas & preparations",
    "古籍与医案": "Ancient texts & cases",
    "传承与人才": "Inheritance & talent",
    "科研与项目": "Research & programs",
    "民族医药与国际化": "Ethnic medicine & international",
    "药材与产业": "Materia medica & industry",
}

PERSON_SECTION_EN = {"高校": "Universities", "科研院所": "Research institutes", "产业": "Industry", "医院": "Hospitals"}
WIKI_PEOPLE = "wiki/People.md"
WIKI_EXPERT = "wiki/Expert.md"


def _person_counts(people: list[dict]) -> tuple[dict[str, int], dict[str, int]]:
    by_section: dict[str, int] = defaultdict(int)
    by_region: dict[str, int] = defaultdict(int)
    for entry in people:
        section = entry.get("section") or "其他"
        by_section[section] += 1
        region, _unit = _person_group(entry)
        by_region[region] += 1
    return by_section, by_region


def build_person_section(people: list[dict], lang: str) -> list[str]:
    if not people:
        return []
    by_section, by_region = _person_counts(people)
    sections = [name for name in PERSON_SECTION_ORDER if by_section.get(name)]
    sections += [name for name in by_section if name not in sections]
    regions = [name for name in REGION_ORDER if by_region.get(name)]
    regions += [name for name in by_region if name not in regions]
    checked = sum(bool(x.get("supervision_level")) for x in people)
    if lang == "zh":
        title = "## 导师"
        intro = (
            f"[按地区和机构找导师与研究人员]({WIKI_PEOPLE})。共 {len(people)} 份人物档案，"
            f"其中 {checked} 份已单列校方导师资格依据。招生名额请查当年简章。"
        )
        section_head = "按单位类型"
        region_head = "按地区"
        col_type, col_n = "分类", "人数"
        section_label = lambda name: name
        region_label = lambda name: name
    else:
        title = "## Supervisors"
        intro = (
            f"[Browse {len(people)} faculty and researcher profiles](wiki/People_EN.md) by region and institution. "
            f"{checked} entries have separately checked links documenting supervision roles. "
            "Check the current admissions notice for openings."
        )
        section_head = "By organization type"
        region_head = "By region"
        col_type, col_n = "Category", "Count"
        section_label = lambda name: PERSON_SECTION_EN.get(name, name)
        region_label = lambda name: REGION_EN.get(name, name)
    lines = [
        title,
        "",
        intro,
        "",
        f"**{section_head}**",
        "",
        f"| {col_type} | {col_n} |",
        "| --- | ---: |",
    ]
    for name in sections:
        lines.append(f"| {section_label(name)} | {by_section[name]} |")
    lines += [
        "",
        f"**{region_head}**",
        "",
        f"| {col_type} | {col_n} |",
        "| --- | ---: |",
    ]
    for name in regions:
        lines.append(f"| {region_label(name)} | {by_region[name]} |")
    lines.append("")
    return lines



def format_expert_line(entry: dict, lang: str) -> str:
    year = entry.get("year", "")
    if registration := entry.get("clinical_registry"):
        number = registration["nct"]
        label = display_name(entry, lang)
        url = entry["links"]["ClinicalTrials.gov"]
        size = study_size(registration, lang)
        return f"- [{number}]({url}) · **{label}** ({year}) · {size}"
    if entry.get("holding_ids"):
        year = f"馆藏核查 {year}" if lang == "zh" else f"Catalogue checked {year}"
    if lang == "en":
        text = compact_blurb(entry.get("summary_en") or entry.get("name") or "", "en")
    else:
        text = compact_blurb(entry.get("summary_zh") or entry.get("name") or "", "zh")
    name = display_name(entry, lang)
    links = entry.get("links") or {}
    if entry.get("iso_id"):
        if lang == "en" and entry.get("original_title"):
            name = f"{entry['standard_number']} · {entry['original_title']}"
        links = {k: u for k, u in links.items() if k not in {"ISO Open Data", "ODC-By 1.0"}}
        edition = entry.get("edition")
        year = (f"第 {edition} 版" if lang == "zh" else f"edition {edition}") if edition else year
    return f"- **{name}** ({year}) — {text}" + format_links(links, lang)


def build_expert_section(experts: list[dict], lang: str, all_items: list[dict] | None = None) -> list[str]:
    related = related_news_by_expert_section(all_items or [])
    by_section: dict[str, int] = {}
    for entry in experts:
        sec = entry.get("section") or ("其他" if lang == "zh" else "Other")
        by_section[sec] = by_section.get(sec, 0) + 1
    for sec, rows in related.items():
        by_section[sec] = by_section.get(sec, 0) + len(rows)
    total = sum(by_section.values())
    if total == 0:
        return []
    sections = [name for name in EXPERT_SECTION_ORDER if by_section.get(name)]
    sections += [name for name in by_section if name not in sections]
    if lang == "zh":
        title = "## 专家资料"
        intro = (
            f"[专业资料与标准]({WIKI_EXPERT}) 共 {total} 条。按术语与数据模型、仪器、药材和检测等主题查标准，"
            "也可查药典、古籍与项目。相关新闻指向原有记录。"
        )
        col_type, col_n = "分类", "数量"
        label = lambda name: name
    else:
        title = "## Expert references"
        intro = (
            f"[Browse {total} references](wiki/Expert_EN.md) by topic, including terminology, devices, herbal materials, "
            "testing, pharmacopoeias, historical texts and projects. Relevant news items link to their existing records."
        )
        col_type, col_n = "Category", "Count"
        label = lambda name: EXPERT_SECTION_EN.get(name, name)
    lines = [
        title,
        "",
        intro,
        "",
        f"| {col_type} | {col_n} |",
        "| --- | ---: |",
    ]
    for name in sections:
        lines.append(f"| {label(name)} | {by_section[name]} |")
    lines.append("")
    return lines


def render_catalog_page(lines: list[str], lang: str = "zh") -> str:
    """Build in-page navigation for both topic sections and annual lists."""
    navigation = "[分类总览](Home.md) · [研究方向](Topics.md) · [资料速查](QuickFind.md) · [分类说明](Taxonomy.md) · [检索方法](Discovery.md)"
    if lang == "en":
        navigation = "[Home](../README_EN.md) · [Topics](Topics.md) · [Quick lookup](QuickFind.md) · [Coverage](Coverage.md)"
    sections = [(i, re.sub(r"（[0-9]+）$", "", line[3:]))
                for i, line in enumerate(lines) if line.startswith("## ")]
    yearly = not sections
    if yearly:
        sections = [(i - 1, match.group(1)) for i, line in enumerate(lines)
                    if i and lines[i - 1] == "<details>"
                    and (match := re.match(r"<summary>([0-9]{4}) ·", line))]
    jumps = {}
    links = []
    for number, (index, label) in enumerate(sections, 1):
        target = f"catalog-year-{label}" if yearly else f"catalog-topic-{number}"
        jumps[index] = target
        links.append(f"[{label}](#{target})")
    output = [lines[0], "", navigation, ""]
    for i, line in enumerate(lines[2:], 2):
        if i in jumps:
            if i == sections[0][0]:
                output.extend([" · ".join(links), ""])
            output.extend([f'<a name="{jumps[i]}"></a>', ""])
        output.append(line)
    return "\n".join(output).rstrip() + "\n\n" + navigation + "\n"


STUDY_SCOPES = {
    "ai-described": ("AI 方法与应用", "AI methods and applications"),
    "prediction-association": ("预测与关联分析", "Prediction and association"),
    "digital-measurement": ("数字采集与测量", "Digital measurement"),
    "study-design": ("研究设计对照", "Study design comparisons"),
}
STUDY_ROLES = {
    "plan": ("方案", "Protocol"), "model": ("模型评估", "Model evaluation"),
    "device": ("设备验证", "Device evaluation"), "trial": ("试验报告", "Trial report"),
    "obs": ("观察分析", "Observational analysis"), "nested": ("巢式分析", "Nested study"),
    "qual": ("访谈", "Interviews"), "prognosis": ("预后分析", "Prognosis"),
}
STUDY_STATES = {
    "COMPLETED": "已完成", "RECRUITING": "招募中", "NOT_YET_RECRUITING": "尚未招募",
    "UNKNOWN": "状态不明", "ACTIVE_NOT_RECRUITING": "进行中，停止招募", "WITHDRAWN": "入组前撤回",
    "TERMINATED": "提前终止", "SUSPENDED": "已暂停", "ENROLLING_BY_INVITATION": "邀请入组",
}
STUDY_LOCATIONS = {
    "publisher-methods": ("期刊正文方法", "Publisher methods"),
    "abstract": ("摘要", "Abstract"), "ethics": ("伦理声明", "Ethics"),
    "trial-registration": ("登记栏", "Registration"), "methods": ("方法", "Methods"),
    "study-design": ("研究设计", "Study design"), "parent-study": ("原试验出处", "Parent study"),
}


def study_paper_ids(index: dict[str, dict]) -> tuple[str, ...]:
    def order(key):
        row = index[key]
        link = row["study_citation"]
        return link["nct"], link["role"] != "plan", row["year"], key

    return tuple(sorted((k for k, x in index.items() if x.get("study_citation")), key=order))


def study_size(info: dict, lang: str) -> str:
    value = info.get("enrollment") or {}
    if value.get("count") is None:
        return "入组数未填" if lang == "zh" else "Enrolment missing"
    label = {"ACTUAL": ("实际", "Actual"), "ESTIMATED": ("预计", "Target")}[value["type"]]
    return f"{label[lang == 'en']} {value['count']:,}"


def study_guide(buckets: dict, lang: str = "zh", i18n: dict | None = None) -> str:
    """Keep each NCT in one section. A paper citing an NCT need not report its main results."""
    zh = lang == "zh"
    def t(cn, en):
        return cn if zh else en

    index = catalog_index(buckets)
    studies = [x for x in index.values() if x.get("clinical_registry")]
    papers = study_paper_ids(index)
    by_study = defaultdict(list)
    for key in papers:
        paper = index[key]
        link = paper["study_citation"]
        for nct in [link["nct"]] + link.get("additional_ncts", []):
            by_study[nct].append(paper)
    data = [x["clinical_registry"] for x in studies]
    plans = sum(index[k]["study_citation"]["role"] == "plan" for k in papers)
    obs = sum(c["study_type"] == "OBSERVATIONAL" for c in data)
    rct = sum(c["allocation"] == "RANDOMIZED" for c in data)
    checked = max((row["verified_at"] for row in studies), default="")
    root = DEFAULT_PORTAL.rstrip("/") + t("", "/en")
    lines = [
        t("# 从临床研究登记查到论文", "# From study registrations to papers"),
        "",
        t("中文 · [English](ClinicalStudies_EN.md) · [论文](Papers.md)", "[中文](ClinicalStudies.md) · English · [Papers](Papers_EN.md)")
        + f" · [{t('站内对读', 'Compare on TCMLM')}]({root}/topics/study-registrations/)"
        + " · [RIS](../data/citations/registered-studies.ris) · [BibTeX](../data/citations/registered-studies.bib)",
        "",
        t(f"**{len(data)} 个登记号**，包括 {obs} 项观察性研究和 {len(data) - obs} 项干预性研究，其中 {rct} 项标明随机分组。"
          f"已核实 {len(by_study)} 个登记号对应的 {len(papers)} 篇论文，其中 {plans} 篇为方案。最近核查于 {checked}。",
          f"**{len(data)} registrations** covering {obs} observational and {len(data) - obs} interventional studies, "
          f"with {rct} marked randomised. We checked {len(papers)} papers citing {len(by_study)} identifiers, including {plans} protocols. Latest check on {checked}."),
        "",
        t("按登记号查方案和分析。首列给出首次公开日，状态取自该记录最近一次更新。预计数、实际入组数和论文分析人数分别记录。"
          "论文栏中的横线表示暂未核实关联。研究计划、设备测量或 AI 应用说明都不能单独证明临床效果。",
          "Find a protocol and its analyses by NCT. Each row gives the first public posting and status at the last registry update. "
          "Separate targets, reported enrolment and samples analysed. A dash means no link has been verified. A plan or AI mention alone cannot establish clinical benefit."),
        "",
        t("只有题名、研究说明、干预或结局直接提到 AI 方法的登记才列入第一组。仅在关键词出现的另作标记。"
          "点击登记号看最新记录，点击文献类型查论文。只引用编号且样本关系不清的另行提示。",
          "The first group requires AI or a method named in the title, description, intervention or outcomes. "
          "Keyword-only mentions are marked separately. Choose an NCT for the current record and a publication type for the paper. Identifier-only matches are flagged."),
        "",
    ]
    for scope, heading in STUDY_SCOPES.items():
        section = [x for x in studies if x["clinical_registry"]["scope"] == scope]
        if not section:
            continue
        section.sort(key=lambda x: x["clinical_registry"]["nct"], reverse=True)
        lines += [
            f"## {t(*heading)} ({len(section)})", "",
            t("| 首次公开 | 研究内容 | 设计与入组 | 登记状态 | 关联论文 |",
              "| First posted | Study | Design and enrolment | Registry status | Linked papers |"),
            "| --- | --- | --- | --- | --- |",
        ]
        for x in section:
            row = x if zh else apply_i18n(x, i18n or {})
            c = row["clinical_registry"]
            nct = c["nct"]
            first = f"[{nct}]({row['links']['ClinicalTrials.gov']})<br>{c['first_posted']}"
            title = row["title_zh"] if zh else row["summary_en"]
            if c.get("ai_mention") == "keywords":
                title += t("（AI 仅见关键词）", " (AI keyword only)")
            design = {
                None: ("观察", "Observational"), "NA": ("干预，分组不适用", "Intervention, allocation N/A"),
                "RANDOMIZED": ("随机干预", "Randomised"), "NON_RANDOMIZED": ("非随机干预", "Nonrandomised"),
            }[c["allocation"]]
            subject = t(*design) + "<br>" + study_size(c, lang)
            state = c["overall_status"]
            status = t(STUDY_STATES[state], state.replace("_", " ").capitalize())
            cells = []
            for paper in by_study[nct]:
                citation = paper["study_citation"]
                role = t(*STUDY_ROLES[citation["role"]])
                if citation.get("link_scope") == "identifier-only":
                    role = t("仅引用编号", "Identifier only")
                cells.append(f"[{role} {paper['year']}]({citation['evidence_url']})")
            refs = "<br>".join(cells) or "—"
            lines.append(f"| {first} | {title.replace('|', '&#124;')} | {subject} | {status}<br>{c['last_update_posted']} | {refs} |")
        lines.append("")
    lines += [t("## 论文和原文位置", "## Papers and source locations"), "",
              t("按登记号排列。同一登记号可能对应多篇论文，一篇论文也可合用多项研究。导出时每篇只保留一次。可从上方导出期刊题录。",
                "Grouped by NCT. Check for overlapping samples before pooling. Papers combining several studies appear once in the exports. Citation downloads above contain the journal records."), ""]
    for key in papers:
        row = index[key] if zh else apply_i18n(index[key], i18n or {})
        link = row["study_citation"]
        role = t(*STUDY_ROLES[link["role"]])
        name = display_name(row, lang)
        locate = t(*STUDY_LOCATIONS[link["location"]])
        note = t(" · 样本关系待核", " · Cohort link unresolved") if link.get("link_scope") else ""
        text = row["summary_zh" if zh else "summary_en"]
        identifiers = " / ".join([link["nct"]] + link.get("additional_ncts", []))
        lines += [f"- **{identifiers} · {role} · {row['year']}** [{name}]({row['links']['DOI']})"
                  f" · [{locate}]({link['evidence_url']}) · [PMID {row['pmid']}]({row['links']['PubMed']}){note}"
                  + (f" · {link['other_id']}" if link.get("other_id") else ""), f"  {text}", ""]
    lines += [t("## 来源和范围", "## Sources and scope"), "",
              t("选录涉及中医药研究的公开登记，不覆盖所有注册平台。个人数据共享意向不等同于获取许可。"
                "查看[检索记录与入选条件](../data/research/2026-12-30-study-registrations.md)。",
                "Selected public records across topics in Chinese medicine. Registry coverage is partial. A sharing plan does not grant access. "
                "See [searches and inclusion criteria](../data/research/2026-12-30-study-registrations.md)."),
              "", "[ClinicalTrials.gov](https://clinicaltrials.gov/) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/) · "
              "[Europe PMC](https://europepmc.org/) · [Crossref](https://www.crossref.org/)", ""]
    return render_catalog_page(lines, lang)


def edition_links(name: str, lang: str) -> str:
    if lang == "zh":
        return f"中文 · [English]({name}_EN.md)"
    return f"[中文]({name}.md) · English"


def wiki_entry(entry: dict, lang: str, i18n: dict | None = None) -> dict:
    return apply_i18n(entry, i18n or {}) if lang == "en" else entry


def standard_group(entry: dict) -> str:
    """Group by intended use. Leave other issuers' records in their established section."""
    if not entry.get("iso_id"):
        return "other"
    tags = tags_of(entry)
    if entry.get("iso_committee") == "ISO/TC 215" or tags & {
        "coding", "terminology", "traceability", "health-informatics", "prescription"
    }:
        return "data"
    if tags & {"acupuncture", "diagnostics", "cupping", "device", "moxibustion", "gua-sha"}:
        return "devices"
    if tags & {"manufacturing", "storage", "packaging", "testing", "standardization"} or entry["iso_id"] in {"70976", "76765", "91414"}:
        return "quality"
    if tags & {"cultivation", "herbal", "fungi", "ginseng"}:
        return "materials"
    return "quality"


def standards_index(rows: list[tuple[dict, str]], lang: str, i18n: dict | None = None) -> list[str]:
    zh = lang == "zh"
    sections = [
        ("data", "术语、编码与信息模型", "Terminology, codes and data models"),
        ("devices", "诊断、针灸与器具", "Diagnostics, acupuncture and devices"),
        ("materials", "药材、种苗与加工品", "Materia medica, propagation and preparations"),
        ("quality", "检测、生产与流通", "Testing, production and distribution"),
        ("other", "其他标准与指南", "Other standards and guidelines"),
    ]
    groups = defaultdict(list)
    for entry, kind in rows:
        groups[standard_group(entry)].append((entry, kind))
    headings = [(key, cn if zh else en) for key, cn, en in sections if groups[key]]
    lines = [" · ".join(f"[{label} ({len(groups[key])})](#standards-{key})" for key, label in headings), ""]
    attribution = (
        "ISO 题录依据 [ISO 开放数据](https://www.iso.org/open-data.html) 的 "
        "[iso_deliverables_metadata](https://www.iso.org/open-data.html#iso_deliverables_metadata) 整理，"
        "采用 [ODC-By 1.0](https://opendatacommons.org/licenses/by/1-0/)。标准正文的获取和使用条件请查各出版页。"
        if zh else
        "ISO references are based on the [iso_deliverables_metadata](https://www.iso.org/open-data.html#iso_deliverables_metadata) "
        "dataset from [ISO Open Data](https://www.iso.org/open-data.html), licensed under "
        "[ODC-By 1.0](https://opendatacommons.org/licenses/by/1-0/). Consult the publisher for access to each standard."
    )
    lines += [attribution, ""]
    for key, label in headings:
        lines += [f'<a name="standards-{key}"></a>', "", f"### {label}", ""]
        group = groups[key]
        if key != "other":
            group.sort(key=lambda pair: tuple(map(int, re.findall(r"\d+", pair[0]["standard_number"]))))
        for entry, kind in group:
            render = format_expert_related_line if kind == "news" else format_expert_line
            lines.append(render(wiki_entry(entry, lang, i18n), lang))
        lines.append("")
    return lines


def build_wiki_expert(buckets: dict[str, list[dict]], all_items: list[dict] | None = None,
                      lang: str = "zh", i18n: dict | None = None) -> str:
    zh = lang == "zh"
    experts = list(buckets.get("expert") or [])
    related = related_news_by_expert_section(all_items or [])
    by_section: dict[str, list[tuple[dict, str]]] = defaultdict(list)
    for entry in experts:
        by_section[entry.get("section") or "其他"].append((entry, "expert"))
    for sec, rows in related.items():
        by_section[sec].extend((entry, "news") for entry in rows)
    sections = [name for name in EXPERT_SECTION_ORDER if by_section.get(name)]
    sections += [name for name in by_section if name not in sections]
    crosslisted = sum(len(v) for v in related.values())
    lines = [
        "# 专业资料与标准" if zh else "# Reference materials and standards", "",
        edition_links("Expert", lang), "",
        (f"{len(experts)} 份专业资料，另附 {crosslisted} 条已收录的相关新闻。"
         if zh else f"{len(experts)} references plus {crosslisted} cross-listed news items."), "",
    ]
    if any(x.get("clinical_registry") for x in experts):
        lines += [("[按研究设计与入组人数查登记和关联论文](ClinicalStudies.md)" if zh else
                   "[Study designs, enrolment and linked papers](ClinicalStudies_EN.md)"), ""]
    for sec in sections:
        rows = by_section[sec]
        rows.sort(key=lambda p: (year_of(p[0]), p[0].get("date") or "", p[0].get("name") or ""), reverse=True)
        label = sec if zh else EXPERT_SECTION_EN.get(sec, "Other")
        lines += [f"## {label}", "", (f"{len(rows)} 条。" if zh else f"{len(rows)} records."), ""]
        if sec == "标准" and any(x.get("iso_id") for x, _ in rows):
            lines += standards_index(rows, lang, i18n)
            continue
        for entry, kind in rows:
            render = format_expert_related_line if kind == "news" else format_expert_line
            lines.append(render(wiki_entry(entry, lang, i18n), lang))
        lines.append("")
    return render_catalog_page(lines, lang)


PAPER_SPECS = [
    ("agent", "Agent", "Agents", "问诊流程、多智能体"),
    ("multimodal", "多模态 / 四诊", "Multimodal", "舌、面、脉"),
    ("rag_kg", "RAG / 知识图谱", "RAG / knowledge graphs", "检索和医案、方剂图谱"),
    ("prescription", "处方 / 组方", "Prescription", "荐药、组方、药对"),
    ("extract", "抽取 / 编码器", "Extraction / PLM", "NER、关系抽取、BERT 类编码器"),
    ("eval", "评测论文", "Evaluation", "基准和考试；要下载评测集走「数据集」"),
    ("tool", "平台 / 工具", "Platforms / tools", "编目、门户、可运行工具"),
    ("method", "其他方法", "Other methods", "对齐、提示、专科任务"),
    ("history", "更早的工作", "Before LLMs", "专家系统、舌脉、本体、早期编码器"),
]


def build_news_section(news: list[dict], lang: str) -> list[str]:
    title = "## 新闻" if lang == "zh" else "## News"
    intro = (
        f"完整列表共 {len(news)} 条，写在 [Wiki · 新闻]({WIKI_NEWS})，按时间倒序收着；这里列最近 5 条。"
        if lang == "zh"
        else f"Full list of {len(news)} items is on [Wiki · News](wiki/News_EN.md). The five latest items follow."
    )
    lines = [title, "", intro, ""]
    lines += [format_news_line(e, lang) for e in news[:5]]
    lines.append("")
    return lines


def build_survey_section(surveys: list[dict], lang: str) -> list[str]:
    title = "## 综述" if lang == "zh" else "## Surveys"
    intro = (
        f"完整列表共 {len(surveys)} 篇，写在 [Wiki · 综述]({WIKI_SURVEYS})，按年份收着；这里列最近 5 篇。"
        if lang == "zh"
        else f"Full list of {len(surveys)} surveys is on [Wiki · Surveys](wiki/Surveys_EN.md). The five latest entries follow."
    )
    lines = [title, "", intro, ""]
    lines += [format_resource_line(e, lang) for e in surveys[:5]]
    lines.append("")
    return lines


def build_patent_section(patents: list[dict], lang: str) -> list[str]:
    title = "## 专利" if lang == "zh" else "## Patents"
    intro = (
        f"[查看 {len(patents)} 条专利题录和同族链接]({WIKI_PATENTS})，涵盖中医大模型、问诊、处方分析及舌脉采集。下列为最近 5 条。"
        if lang == "zh"
        else f"[Browse {len(patents)} patent records and family links]({WIKI_PATENTS_EN}) covering language models, consultations, prescriptions, tongue imaging and pulse sensing. The five latest records appear below."
    )
    lines = [title, "", intro, ""]
    lines += [format_resource_line(e, lang) for e in patents[:5]]
    lines.append("")
    return lines


def build_paper_section(buckets: dict[str, list[dict]], lang: str) -> list[str]:
    title = "## 论文" if lang == "zh" else "## Papers"
    total = sum(len(buckets.get(k) or []) for k, *_ in PAPER_SPECS)
    intro = (
        f"[论文与研究工具]({WIKI_PAPERS})共 {total:,} 条，含方法、评测、系统和软件。综述单列。[主站发文趋势](https://tcmlm.cn/topics/paper-trends/)按学术文献统计。"
        if lang == "zh"
        else f"[Papers and research tools](wiki/Papers_EN.md) lists {total:,} records, including methods, evaluations, systems and software. Reviews are separate. [Annual trends](https://tcmlm.cn/en/topics/paper-trends/) count scholarly publications."
    )
    lines = [title, "", intro, ""]
    for key, zh, en, hint in PAPER_SPECS:
        items = buckets.get(key) or []
        if not items:
            continue
        heading = zh if lang == "zh" else en
        lines.append(
            f"- **{heading}**（{len(items)}）：{hint}"
            if lang == "zh"
            else f"- **{heading}** ({len(items)})"
        )
    lines.append("")
    return lines


def build_dataset_section(datasets: list[dict], lang: str) -> list[str]:
    title = "## 数据集" if lang == "zh" else "## Datasets"
    by_section: dict[str, list[dict]] = defaultdict(list)
    for entry in datasets:
        section = entry.get("section") or "其他"
        if section == HF_SECTION:
            continue
        by_section[section].append(entry)
    total = sum(len(v) for v in by_section.values())
    intro = (
        f"完整列表共 {total} 个，写在 [Wiki · 数据集]({WIKI_DATASETS}) 与 [Wiki · 评测基准](wiki/Benchmarks.md)，按用途分组；也可在 [项目页]({PORTAL_ZH}) 检索。"
        if lang == "zh"
        else f"Full list of {total} datasets is on [Wiki · Datasets]({WIKI_DATASETS_EN}) and [Wiki · Benchmarks](wiki/Benchmarks_EN.md), also searchable on the [project page]({PORTAL_ZH})."
    )
    lines = [title, "", intro, ""]
    seen = set()
    parts = []
    for section in DATASET_SECTION_ORDER_ZH + [s for s in by_section if s not in DATASET_SECTION_ORDER_ZH]:
        if section in seen:
            continue
        entries = by_section.get(section) or []
        if not entries:
            continue
        seen.add(section)
        heading = section if lang == "zh" else SECTION_EN.get(section, section)
        parts.append(f"{heading}（{len(entries)}）" if lang == "zh" else f"{heading} ({len(entries)})")
    if parts:
        lines += [f"- **分类统计**：{' · '.join(parts)}" if lang == "zh" else f"- **By category**: {' · '.join(parts)}", ""]
    return lines


def footer(lang: str, portal: str) -> list[str]:
    if lang == "zh":
        return [
            "---",
            "",
            f"要搜索或按标签筛，用[项目页]({PORTAL_ZH})。说明写在 [Wiki](wiki/Home.md)。",
            "改条目请编辑 `data/catalog.yml`，再运行 `python3 scripts/build_readme.py`，不要直接改这个 README。",
            "",
        ]
    return [
        "---",
        "",
        f"Search and filter by tag on the [project page]({portal}). Longer notes live in the [wiki](wiki/Home.md).",
        "Add entries in `data/catalog.yml` and run `python3 scripts/build_readme.py`. Do not edit this README by hand.",
        "",
    ]


def build_readme(catalog: dict, lang: str, i18n_en: dict | None = None) -> str:
    meta = catalog.get("meta") or {}
    portal = meta.get("portal_url", DEFAULT_PORTAL)
    i18n_en = i18n_en or {}

    items = catalog.get("items") or []
    if lang == "en":
        items = [apply_i18n(i, i18n_en) for i in items]
    buckets = classify_items(items)
    zh = lang == "zh"
    portal = portal.rstrip("/")
    total = len(catalog_index(buckets))
    day = meta.get("updated_at", "")
    lines = [
        "# 中医药 AI 研究资料库 · Awesome TCM LLM" if zh else "# Traditional Chinese Medicine & AI · Awesome TCM LLM",
        "",
        ("中文 · [English](README_EN.md)" if zh else "[中文](README.md) · English") +
        (f" ｜ [主站阅读]({portal}/) · [按任务查找]({portal}/topics/#guides) · [新手指南](wiki/Getting-Started.md) · [站内搜索]({portal}/catalog/) · [资料速查](wiki/QuickFind.md) · [贡献指南](CONTRIBUTING.md) · [更新记录](data/research/)"
         if zh else f" ｜ [TCMLM]({portal}/en/) · [Browse guides]({portal}/en/topics/#guides) · [Start here](wiki/Getting-Started_EN.md) · [Search]({portal}/catalog/?lang=en) · [Quick lookup](wiki/QuickFind.md) · [Contribute](CONTRIBUTING.md) · [Updates](data/research/)"),
        "",
        (f"**{total:,} 条资料** · 更新于 {day} · [分类总览](wiki/Home.md) · [JSON 索引](data/catalog.json) · [计数与收录进度](wiki/Coverage.md)"
         if zh else f"**{total:,} entries** · Updated {day} · [Browse all](wiki/Home.md) · [JSON index](data/catalog.json) · [Counts and coverage](wiki/Coverage.md)"),
        "",
    ]
    lines += reading_paths(buckets, lang, portal)
    lines.extend(["## 分栏精选与历史记录" if zh else "## Browse collections and earlier releases", ""])
    for section in (
        build_model_section(buckets, lang),
        build_paper_section(buckets, lang),
        build_dataset_section(buckets["dataset"], lang),
        build_survey_section(buckets["survey"], lang),
        build_person_section(buckets.get("person") or [], lang),
        build_course_section(buckets.get("course") or [], lang),
        build_expert_section(buckets.get("expert") or [], lang, items),
        build_patent_section(buckets["patent"], lang),
        build_news_section(buckets["news"], lang),
    ):
        if section:
            heading = section[0].removeprefix("## ").strip()
            anchor = heading.lower().replace(" ", "-")
            lines += [f'<a name="{anchor}"></a>'] + fold(heading, section[1:])
    lines += footer(lang, portal)
    return "\n".join(lines).rstrip() + "\n"


def export_json(catalog: dict) -> dict:
    items = [
        i
        for i in catalog.get("items", [])
        if i.get("status", "published") == "published" and i.get("verified_at")
    ]
    return {
        "meta": catalog.get("meta", {}),
        "updated_at": (catalog.get("meta") or {}).get("updated_at"),
        "items": items,
    }


def _wiki_list(entries: list[dict], lang: str = "zh") -> list[str]:
    return [format_resource_line(i, lang) for i in entries]


def conversion_table(entries: list[dict]) -> list[str]:
    """Compare pinned public conversion directories without inflating model counts."""
    rows = []
    for entry in entries:
        for release in entry.get("gguf_conversions", []):
            base = release["base_repo"]
            name = base.split("/")[-1]
            repo = release["repo"]
            revision = release["revision"]
            origin = f"https://huggingface.co/{base}"
            url = f"https://huggingface.co/{repo}/tree/{revision}"
            mode = release["variant"]
            auxiliary = release["auxiliary_files"]
            totals = str(release["gguf_files"] - auxiliary)
            if auxiliary:
                totals += f" + {auxiliary}"
            rows.append((name.casefold() != "medchatzh", name.casefold(), mode,
                         f"| [{name}]({origin}) | {repo.split('/')[0]} · {mode} | "
                         f"[{revision[:8]}]({url}) | {totals} |"))
    if not rows:
        return []
    return [
        "", "## 第三方 GGUF 转换 · Third-party conversions", "",
        '<a name="gguf-conversions"></a>', "",
        "按转换者的模型卡核对来源。点原模型查使用条件，点版本查看文件。转换版没有单独计为新模型。"
        "MedChatZH 项目限定非商业研究，转换者的标签不能替代原项目说明。", "",
        "The source column follows each converter’s model card. Check upstream terms before use. "
        "MedChatZH specifies non-commercial research. File lists were checked without running models.", "",
        "文件数按模型文件与辅助文件分列。辅助文件包括视觉投影和量化用的统计矩阵。"
        "同页文件可能是不同精度的可选版本。", "",
        "Counts show model files + auxiliary files (vision projectors or importance matrices). "
        "A directory can contain several alternative precisions.", "",
        "| 原模型 · Source | 转换者与类型 · Converter | 版本 · Revision | 文件 · Files |",
        "| --- | --- | --- | ---: |",
        *(item[3] for item in sorted(rows)),
    ]


def build_wiki_models(buckets: dict[str, list[dict]], lang: str = "zh", i18n: dict | None = None) -> str:
    def t(cn, en):
        return cn if lang == "zh" else en

    def group(category):
        return [wiki_entry(x, lang, i18n) for x in buckets.get(category, [])]

    tcm = group("model_tcm")
    general = group("model_general")
    products = group("model_product")
    east_asian = group("model_east_asian")
    hf = group("model_hf")
    open_tcm = [e for e in tcm if is_open_weights(e)]
    paper_tcm = [e for e in tcm if not is_open_weights(e)]
    lines = [
        t("# 模型与产品", "# Models and products"), "", edition_links("Models", lang), "",
        t("按研究任务选择模型，再查底座、权重和使用条件。配套资源见[数据集](Datasets.md)和[评测基准](Benchmarks.md)。",
          "Start with a research task, then check the base model, weight files and usage terms. "
          "See also [datasets](Datasets_EN.md) and [benchmarks](Benchmarks_EN.md)."), "",
        t("## 怎么选", "## Choosing a model"), "",
        t("| 研究任务 | 先查什么 |", "| Research task | What to check |"), "| --- | --- |",
        t("| 中医问诊对话 | **MedChatZH** 的论文、代码、问诊数据和模型权重 |",
          "| Consultation dialogue | **MedChatZH** paper, code, dialogue data and weights |"),
        t("| 本地推理与论文复现 | 权重版本、代码、训练和测试数据的获取条件 |",
          "| Reproduction | Checkpoint revision, code and access to training and test data |"),
        t("| 舌诊与四诊 | ShizhenGPT、TongueVLM 等模型支持的图像和文本输入 |",
          "| Tongue images and multimodal tasks | Image and text inputs supported by ShizhenGPT, TongueVLM and related models |"),
        t("| 多轮问诊 | 智能体的对话流程、检索来源和工具调用 |",
          "| Multi-turn consultations | Dialogue flow, retrieval sources and tool use |"),
        t("| 微调与对照实验 | 同系列基础版、指令版及通用医疗模型 |",
          "| Fine-tuning and comparisons | Base and instruction-tuned releases, plus general medical models |"), "",
        t(f"中医模型 {len(tcm)} 个，其中 {len(open_tcm)} 个列出权重入口。另列通用医疗 {len(general)} 个、闭源产品 {len(products)} 个、"
          f"日韩传统医学 {len(east_asian)} 个和 Hugging Face 条目 {len(hf)} 个。",
          f"{len(tcm)} TCM models, including {len(open_tcm)} with weight links. Also listed are {len(general)} general medical models, "
          f"{len(products)} closed products, {len(east_asian)} Kampo or Korean medicine systems and {len(hf)} Hugging Face entries."), "",
        t("## 有权重入口的中医模型", "## TCM models with weight links"), "",
        t("模型卡、文件、代码和训练数据可能有不同的使用条件，请先查对应版本。",
          "Check each release. Files, code and training data can have different access and reuse terms."), "",
    ]
    lines += model_table(open_tcm, lang)
    for entries, zh_title, en_title in (
        (paper_tcm, "论文或产品记录，权重待核", "Paper or product records awaiting weight verification"),
        (general, "通用中文医疗模型", "General Chinese medical models"),
        (products, "闭源中文医疗产品", "Closed Chinese medical products"),
        (east_asian, "日本汉方与韩医", "Japanese Kampo and Korean medicine"),
    ):
        if entries:
            lines += ["", "## " + t(zh_title, en_title), ""] + _wiki_list(entries, lang)
    if hf:
        lines += ["", t("## Hugging Face 精选", "## Selected Hugging Face releases"), ""]
        lines.extend(format_dataset_line(entry, lang) for entry in hf)
    lines += conversion_table([*tcm, *hf])
    return render_catalog_page(lines, lang)


TRANSCRIPTION_GROUPS = {
    "医案与叙事": "Case histories and narrative",
    "医家与书目": "Physicians and bibliographies",
    "术语与分类": "Terminology and classification",
    "古籍识读与标注": "Document recognition and annotation",
    "医学问答与外来词": "Medical dialogue and borrowed terms",
    "医学教育与医政": "Medical education and administration",
    "经典引文与校勘": "Classical sources and textual criticism",
    "专科与养生": "Specialties and health writing",
    "针灸与图解": "Acupuncture and diagrams",
}


def build_wiki_datasets(buckets: dict[str, list[dict]], lang: str = "zh", i18n: dict | None = None) -> str:
    """Use the same canonical records, section order and anchor numbers for both editions."""
    zh = lang == "zh"
    datasets = buckets["dataset"]
    topics = TRANSCRIPTION_GROUPS
    editions: dict[str, list[dict]] = defaultdict(list)
    by_section: dict[str, list[dict]] = defaultdict(list)
    for entry in datasets:
        section = entry.get("section") or "其他"
        if section == HF_SECTION:
            continue
        record = entry if zh else apply_i18n(entry, i18n or {})
        topic = entry.get("transcription_group") or entry.get("transcription_topic")
        if topic in topics:
            editions[topic].append(record)
        else:
            by_section[section].append(record)
    lines = [
        "# 数据集 · Datasets",
        "",
        "中文 · [English](Datasets_EN.md)",
        "",
        "数据集按用途分栏，与 README [数据集](../README.md#数据集) 同源。不同任务可查[评测基准](Benchmarks.md)。页面会标出无法访问的官网或服务异常的入口。",
        "",
        "文件数按发布页计，含说明、代码和压缩包。公开题录不保证可以下载。许可标签可能分别适用于标注、代码或其他文件，使用前请核对原页。",
        "",
    ]
    if not zh:
        lines = [
            "# Datasets",
            "",
            "[中文](Datasets.md) · English",
            "",
            f"Browse {sum(map(len, by_section.values())) + sum(map(len, editions.values()))} datasets and catalogues by topic. "
            "For task-specific test sets, see [Benchmarks](Benchmarks_EN.md).",
            "",
            "File counts include documentation, code and archives. A public listing may have restricted files. "
            "Check the terms for each component at the source.",
            "",
        ]
    extra = [s for s in by_section if s not in DATASET_SECTION_ORDER_ZH]
    for section in DATASET_SECTION_ORDER_ZH + extra:
        entries = by_section.get(section) or []
        if not entries:
            continue
        heading = section if zh else SECTION_EN.get(section, section)
        lines += [f"## {heading}", ""]
        lines.extend(format_dataset_line(entry, lang) for entry in entries)
        lines.append("")
    if editions:
        lines += [
            "## 古医籍 AI 辅助转录" if zh else "## AI-assisted medical transcriptions", "",
            "每份转录只列一次，修订版跟在原版后。幅数按馆藏图像计，可能包括封面、夹页和重拍。引用时请回看原图，分别核对转录与影像的许可。"
            if zh else "Each transcription appears once, with revisions alongside the original release. Image counts may include covers, inserts and repeated shots. Check readings against the library copy and review rights for the text and images separately.",
            "",
        ]
        groups = [(i, k, k if zh else v) for i, (k, v) in enumerate(topics.items(), 1) if editions.get(k)]
        lines += [" · ".join(f"[{name} ({len(editions[k])})](#texts-{i})" for i, k, name in groups), ""]
        for i, topic, label in groups:
            lines += [f'<a name="texts-{i}"></a>', "", f"### {label}", ""]
            for entry in editions[topic]:
                count = entry.get("source_canvases")
                edition = f"v{entry['version']}" if entry.get("version") else ""
                for revision in entry.get("edition_updates", []):
                    edition += f" → v{revision['version']}"
                if count:
                    edition += f" · {count} 幅" if zh else f" · {count} images"
                if pages := entry.get("transcription_pdf_pages"):
                    edition += f" · 转录 PDF {pages} 页" if zh else f" · Transcription PDF, {pages} pages"
                lines.append(format_dataset_line(entry, lang, edition))
            lines.append("")
    return render_catalog_page(lines, lang)


def benchmark_release_table(items: list[dict]) -> list[str]:
    """Show the published file history for each TCMEval task without mixing it with questions."""
    lines = []
    for x in items:
        if x["id"] not in {"ds-tcmeval-pa", "ds-tcmeval-cpe", "ds-tcmeval-sdt"}:
            continue
        history = x.get("release_history") or []
        if not history:
            continue
        links = []
        for n, release in enumerate(history, 1):
            doi = release["doi"]
            count = release["listed_files"]
            if (release["version"] != f"v{n}" or doi != f"{x['concept_doi']}.v{n}"
                    or not isinstance(count, int) or count < 1):
                raise ValueError(f"Invalid Figshare version for {x['id']}")
            links.append(f"[v{n} · {count}](https://doi.org/{doi})")
        if history[-1]["doi"] != x["doi"] or history[-1]["listed_files"] != x["listed_files"]:
            raise ValueError(f"Stale Figshare history for {x['id']}")
        lines.append(f"| {x['name']} | {' → '.join(links)} |")
    if not lines:
        return []
    return [
        "### TCMEval 版本对照 · Release history", "",
        "每个版本旁的数字是文件数。辨证论文引用 SDT v4，v5 多了两份结果文本。PA v3 附五份模型测试笔记本，CPE v4 提供中英文工作簿。", "",
        "Numbers count files. The syndrome paper cites SDT v4. Version 5 adds two result files. "
        "PA v3 includes five notebooks and CPE v4 has workbooks in two languages.", "",
        "| 任务 · Task | 版本与文件数 · Version and file count |", "| --- | --- |",
        *sorted(lines), "",
        "[方剂分类示例 · Formula samples](https://github.com/zhuyan166/TCMEval/tree/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-Formula) "
        "只核到示例，项目报告的 2,442 条不能当作公开下载量。Only examples were verified. The reported task size of 2,442 does not establish the downloadable sample size.", "",
    ]


def build_wiki_benchmarks(buckets: dict[str, list[dict]], lang: str = "zh", i18n: dict | None = None) -> str:
    zh = lang == "zh"
    bench_ds = [x for x in buckets["dataset"] if x.get("section") == "评测基准" or "benchmark" in tags_of(x)]
    papers = buckets["eval"]
    lines = [
        "# 评测基准" if zh else "# Benchmarks", "", edition_links("Benchmarks", lang), "",
        (f"共 {len(bench_ds)} 份评测数据和 {len(papers)} 篇评测论文。模型权重和接入方式见[模型目录](Models.md)。"
         if zh else f"{len(bench_ds)} benchmark datasets and {len(papers)} evaluation papers. "
         "See [models](Models_EN.md) for weights and access."), "",
        "## 评测集" if zh else "## Benchmark datasets", "",
    ]
    lines.extend(benchmark_release_table(buckets["dataset"]))
    lines.extend(format_dataset_line(wiki_entry(x, lang, i18n), lang) for x in bench_ds)
    lines += ["", "## 评测论文" if zh else "## Evaluation papers", ""]
    lines += _wiki_list([wiki_entry(x, lang, i18n) for x in papers], lang)
    lines += [
        "", "## 阅读提示" if zh else "## Reading the results", "",
        ("- 多个团队使用 **TCM-Eval** 这个名字。对照发布人、版本和任务后再比较分数。"
         if zh else "- Several projects use the name **TCM-Eval**. Match the publisher, version and task before comparing scores."),
        ("- 考试题侧重知识回忆。临床辨证能力还需结合相应任务评估。"
         if zh else "- Exam questions emphasize knowledge recall. Evaluating clinical reasoning requires separate tasks."),
        ("- 比较多模态基准的结果前，先核对模型支持的输入和测试时实际使用的输入。"
         if zh else "- For multimodal results, check the supported inputs and the inputs actually used in the test."),
        "",
    ]
    return render_catalog_page(lines, lang)


def build_wiki_people(buckets: dict[str, list[dict]], lang: str = "zh", i18n: dict | None = None) -> str:
    zh = lang == "zh"
    people = buckets.get("person") or []
    grouped: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for entry in people:
        # Group in the original language before rendering either edition.
        region, unit = _person_group(entry)
        localized = wiki_entry(entry, lang, i18n)
        if not zh and localized.get("name_en") and entry["name"] != localized["name_en"]:
            localized["name_en"] = f"{localized['name_en']} ({entry['name']})"
        grouped[region][unit].append(localized)
    regions = [name for name in REGION_ORDER if grouped.get(name)]
    regions += [name for name in grouped if name not in regions]
    doctorate = sum(x.get("supervision_level") == "doctoral" for x in people)
    masters = sum(x.get("supervision_level") == "masters" for x in people)
    checked = doctorate + masters

    def place(region):
        return region if zh else REGION_EN.get(region, region)

    def institution(unit, members):
        if zh:
            return unit
        labels = [_unit_label(x, unit, lang) for x in members]
        translated = [s for s in labels if s != unit and not re.search(r"[\u4e00-\u9fff]", s)]
        if not translated:
            return unit
        best = max(sorted(set(translated)), key=translated.count)
        return f"{best} · {unit}" if re.search(r"[\u4e00-\u9fff]", unit) else unit

    lines = [
        "# 导师与研究人员" if zh else "# Supervisors and researchers", "",
        edition_links("People", lang), "",
        (f"共 {len(people)} 份人物档案，其中 {checked} 份列出校方导师依据。博士生导师 {doctorate} 人，硕士生导师 {masters} 人。"
         if zh else f"{len(people)} profiles. University records document {doctorate} doctoral and {masters} master’s supervisors."), "",
        ("按档案的首列机构和校区归类。每人展示一个已核实的指导层次，资料年份和核查日期分别标注。"
         "PDF 页码从第一页起算。招生单位可能与任职机构不同，名额请查当年简章。"
         if zh else "Profiles are grouped by the first listed institution and campus. Each shows one verified level of supervision. "
         "Source years and check dates are separate. PDF page numbers start at 1. Consult the admitting institution for current openings."), "",
        "<details>",
        (f"<summary>按地区和机构查看 {checked} 份导师依据</summary>" if zh else
         f"<summary>University records for {checked} supervisors by region and institution</summary>"), "",
        ("| 地区 | 档案所列机构 | 博导依据 | 硕导依据 |" if zh else
         "| Region | Institution | Doctoral supervision | Master’s supervision |"),
        "| --- | --- | --- | --- |",
    ]
    for region in regions:
        for unit, members in sorted(grouped[region].items()):
            cells = []
            for level in ("doctoral", "masters"):
                names = [f"[{display_name(x, lang).replace('|', '／')}]({supervision_link(x)})"
                         for x in sorted(members, key=lambda row: row["name"])
                         if x.get("supervision_level") == level]
                cells.append(" · ".join(names))
            if any(cells):
                label = institution(unit, members).replace("|", "／")
                lines.append(f"| {place(region)} | {label} | {cells[0] or '—'} | {cells[1] or '—'} |")
    lines += ["", "</details>", ""]
    for region in regions:
        units = grouped[region]
        n = sum(len(members) for members in units.values())
        lines += [f"## {region}（{n}）" if zh else f"## {place(region)}", ""]
        for unit in sorted(units, key=lambda name: (-len(units[name]), name)):
            members = units[unit]
            title = institution(unit, members)
            lines += [f"### {title}（{len(members)}）" if zh else f"### {title} ({len(members)})", ""]
            lines += _wiki_list(members, lang)
            lines.append("")
    return render_catalog_page(lines, lang)


def build_wiki_news(buckets: dict[str, list[dict]], lang: str = "zh", i18n: dict | None = None) -> str:
    news = [wiki_entry(x, lang, i18n) for x in buckets.get("news", [])]
    zh = lang == "zh"
    lines = ["# 新闻" if zh else "# News", "", edition_links("News", lang), "",
             f"共 {len(news)} 条，按时间倒序排列。" if zh else f"{len(news)} items, newest first.", ""]
    lines += emit_list(news, lang, format_news_line)
    return render_catalog_page(lines, lang)


def build_wiki_surveys(buckets: dict[str, list[dict]], lang: str = "zh", i18n: dict | None = None) -> str:
    surveys = [wiki_entry(x, lang, i18n) for x in buckets.get("survey", [])]
    zh = lang == "zh"
    lines = ["# 综述" if zh else "# Reviews and surveys", "", edition_links("Surveys", lang), "",
             (f"共 {len(surveys)} 篇，按年份排列。题名按原刊记录，简介可切换语言。" if zh else
              f"{len(surveys)} reviews by year. Both editions preserve source titles and provide their own reading notes."), ""]
    lines += emit_list(surveys, lang, format_resource_line)
    return render_catalog_page(lines, lang)


# Keep the Singapore check letter and Brazil's PI series prefix.
# EP C0 identifies a registration event. Only the published documents count.
PATENT_NUMBER = re.compile(
    r"(?:(?!EP[0-9]+C0$)(?:JPWO|[A-Z]{2,3})[0-9]+[A-Z][0-9]?"
    r"|BRPI[0-9]{7}A2|SG[0-9]{11}[A-Z]A)"
)


NUMBERED_PATENT_PDF = re.compile(
    r"https://patentimages\.storage\.googleapis\.com/"
    r"(?:[0-9a-f]{2}/){3}[0-9a-f]{14}/([A-Z0-9]+)\.pdf(?:#page=[1-9][0-9]*)?"
)


def patent_publications(item: dict) -> set[str]:
    """Count each publication once across the primary record, family and legacy links."""
    numbers = {item.get("venue", "")}
    numbers.update(m.get("publication", "") for m in item.get("family_members", []))
    for label, url in (item.get("links") or {}).items():
        match = re.match(r"https://patents\.google\.com/patent/([^/?#]+)(?:[/?#]|$)", url)
        if match:
            numbers.add(match[1])
            continue
        # Earlier versions can share an application without a verified family ID.
        # Only count a linked document when its label and full filename agree.
        pdf = NUMBERED_PATENT_PDF.fullmatch(url)
        if pdf and pdf[1] == label:
            numbers.add(label)
    return {n for n in numbers if n and PATENT_NUMBER.fullmatch(n)}


def build_wiki_patents(buckets: dict[str, list[dict]], lang: str = "zh", i18n: dict | None = None) -> str:
    patents = buckets.get("patent") or []
    by_office = defaultdict(int)
    for item in patents:
        by_office[item['venue'][:2]] += 1
    counts = " · ".join(f"{k} {v}" for k, v in sorted(by_office.items(), key=lambda pair: (-pair[1], pair[0])))
    linked = defaultdict(int)
    publications = set()
    for item in patents:
        publications.update(patent_publications(item))
    for number in publications:
        linked[number[:2]] += 1
    coverage = " · ".join(f"{k} {v}" for k, v in sorted(linked.items(), key=lambda pair: (-pair[1], pair[0])))
    checked = sum(bool(x.get("patent_family_id")) for x in patents)
    en = lang == "en"
    if en:
        patents = [apply_i18n(item, i18n or {}) for item in patents]
        lines = [
            "# Patents", "", "[中文](Patents.md)", "",
            f"{len(patents)} records by year of publication or grant. "
            f"Verified family IDs　{checked} · Awaiting verification　{len(patents) - checked}", "",
            f"Main records　{counts}", "",
            f"{len(publications)} publication numbers including related documents　{coverage}", "",
            "Search by publication, application or family number. Each family counts once. "
            "WO indicates an international publication. Each title keeps the language of its source. "
            "Check the original publication for claims and the relevant register for legal status.", "",
        ]
    else:
        lines = [
            "# 专利", "", "[English](Patents_EN.md) · [收录进度](Coverage.md)", "",
            f"共 {len(patents)} 条题录，按主文献的公开或公告年份排列。已核对 {checked} 条的同族编号，另有 {len(patents) - checked} 条待核对。", "",
            f"按主文献编号统计　{counts}", "",
            f"含同族链接可查到 {len(publications)} 个不同的文献号　{coverage}", "",
            "可搜索公开号、申请号或同族号。同族文献只计一项。WO 代表国际公布。题名保留来源语言。权利要求见公报原文，法律状态请查各地登记簿。", "",
        ]
    def patent_line(item, language):
        # Show the actual publication numbers even for older links named “公开”.
        links = {}
        for key, url in (item.get("links") or {}).items():
            match = re.match(r"https://patents\.google\.com/patent/([^/?#]+)", url or "")
            links[match.group(1) if match else key] = url
        line = format_resource_line(dict(item, links=links), language)
        applications = list(dict.fromkeys(filter(None, [
            item.get("application_number"),
            *(m.get("application_number") for m in item.get("family_members", [])),
        ])))
        if applications:
            line += (" · Application " if en else " · 申请号 ") + " / ".join(applications)
        note = item.get("family_note_en" if en else "family_note", "")
        citations = " · ".join(
            f"[{v['source']} {v['id']} · {v['publication']}]({v['url']})"
            for v in item.get("family_identifiers", [])
        )
        if note or citations:
            line += "\n  - " + " ".join(filter(None, [note, citations]))
        return line
    lines += emit_list(patents, lang, patent_line)
    return render_catalog_page(lines, lang)


TERMINOLOGY_SERIES = "who-wpro-wfcms-comparison"


def is_terminology_article(entry: dict) -> bool:
    series = entry.get("series")
    return isinstance(series, dict) and series.get("id") == TERMINOLOGY_SERIES


# A short, fixed reading list. Preserve original titles and author order on export.
EVALUATION_READING_IDS = (
    "paper-doi-6e26363c1db5",
    "paper-doi-29796c97c490",
    "paper-doi-086ff86aaa52",
    "paper-doi-b616b709e76b",
    "paper-doi-0a29fe9c3c3c",
    "paper-doi-dec64a5a1807",
    "paper-doi-d63589fb2707",
    "paper-doi-589500a0be6d",
    "paper-pmid-24159343",
    "paper-pmid-24933221",
    "paper-pmid-31730402",
    "paper-pmid-31730401",
    "paper-pmid-36358954",
    "evi-bert",
    "paper-pmid-39815209",
    "paper-pmid-32646426",
)


FOUR_EXAM_READING_IDS = (
    "paper-doi-a078677f735c",
    "paper-doi-07df877ed004",
    "paper-doi-a5347587d544",
    "paper-doi-2ad358c5d78e",
    "paper-doi-2134e076bbbf",
    "paper-pmid-39049005",
    "paper-pmid-29984175",
    "paper-cn-fe11554c7a13",
    "paper-pmid-27420074",
    "paper-pmid-30181445",
    "paper-pmid-39245569",
    "paper-pmid-42345877",
    "paper-doi-4184a6233844",
    "paper-doi-a8ec6549011e",
)


ENTITY_READING_IDS = (
    "paper-doi-9e6fa7e045d9",
    "paper-sinomed-2025441516",
    "paper-doi-7499716fe94e",
    "paper-doi-9f050f366688",
    "paper-doi-19a277db58b0",
    "paper-doi-3de01ac5d546",
    "paper-doi-22b20ed16abf",
    "paper-doi-06659af53077",
    "paper-doi-ae8eb837194c",
    "paper-doi-a9bc4ed86181",
    "paper-doi-49d20163928c",
    "paper-doi-27e8ae053d61",
)


def entity_bibliography(index: dict[str, dict]) -> tuple[str, str]:
    """RIS and UTF-8 BibTeX for studies on clinical text."""
    return journal_bibliography(index, ENTITY_READING_IDS)


def journal_bibliography(index: dict[str, dict], keys: tuple[str, ...]) -> tuple[str, str]:
    """Export checked journal sources. Keep page ranges and article numbers separate."""
    ris, bib, seen = [], [], set()
    def literal(value):
        return re.sub(r"([%&#_$])", r"\\\1", str(value))

    for key in keys:
        x = index[key]
        doi = x.get("doi")
        url = x["links"]["DOI" if doi else "SinoMed"]
        identity = (doi or url).lower()
        if identity in seen or not x["authors"]:
            raise ValueError("Missing byline or duplicate citation: " + key)
        seen.add(identity)
        accession = "" if doi else url.split("ui=")[1]
        authors = []
        ris.extend(["TY  - JOUR", "TI  - " + x["paper_title"]])
        for name in x["authors"]:
            if " " in name and name.isascii() and name not in x.get("literal_author_names", []):
                given, family = name.rsplit(" ", 1)
                name = family + ", " + given
                authors.append(literal(name))
            else:
                authors.append("{" + literal(name) + "}")
            ris.append("AU  - " + name)
        pages = x.get("pages", "").replace("–", "-")
        start, _, end = pages.partition("-")
        journal = x.get("journal_title") or x["venue"]
        article_number = x.get("article_number") if not pages else None
        for tag, value in [
            ("JO", journal), ("PY", x["year"]), ("VL", x.get("volume")),
            ("IS", x.get("issue")), ("SP", start or article_number), ("EP", end), ("DO", doi),
            ("AN", accession), ("DB", "SinoMed" if accession else ""), ("UR", url),
        ]:
            if value:
                ris.append(f"{tag}  - {value}")
        ris.extend(["ER  -", ""])
        bib.extend(["@article{" + key + ",", "  author = {" + " and ".join(authors) + "},"])
        for field, value in [
            ("title", "{" + x["paper_title"] + "}"), ("journal", journal),
            ("year", x["year"]), ("volume", x.get("volume")), ("number", x.get("issue")),
            ("pages", pages.replace("-", "--")), ("eid", article_number), ("doi", doi),
            ("note", "SinoMed " + accession if accession else ""), ("url", url),
        ]:
            if value:
                bib.append(f"  {field} = " + "{" + literal(value) + "},")
        bib.extend(["}", ""])
    return "\n".join(ris), "\n".join(bib)


def terminology_papers(index: dict[str, dict]) -> list[dict]:
    """Use the curated byline links, never a surname search."""
    author = index.get("person-li-zhaoguo-shnu", {})
    return sorted(
        (index[key] for key in author.get("related_ids", [])
         if key in index and index[key].get("pmid") and index[key].get("paper_title")
         and "glossary" in index[key].get("tags", [])),
        key=lambda x: (x["year"], int(x["issue"]), x["pmid"]),
    )


def terminology_ris(papers: list[dict]) -> str:
    """Export dated journal records. Unconfirmed DOI strings stay in notes."""
    lines = []
    seen = set()
    for x in papers:
        if x["pmid"] in seen:
            raise ValueError(f"Duplicate terminology PMID {x['pmid']}")
        seen.add(x["pmid"])
        lines.extend(["TY  - JOUR", "TI  - " + x["paper_title"]])
        for author in x["authors"]:
            given, family = author.rsplit(" ", 1)
            lines.append(f"AU  - {family}, {given}")
        first, _, last = x["pages"].partition("-")
        for tag, value in [
            ("JO", x.get("journal_title") or x["venue"]), ("PY", x["year"]),
            ("VL", x["volume"]), ("IS", x["issue"]), ("SP", first), ("EP", last),
            ("LA", x.get("language")), ("DO", x.get("doi")), ("AN", x["pmid"]),
            ("DB", "PubMed"), ("UR", x["links"]["PubMed"]), ("N1", x.get("verification_note")),
        ]:
            if value:
                lines.append(f"{tag}  - {value}")
        lines.extend(["ER  - ", ""])
    return "\n".join(lines).replace("ER  - \n", "ER  -\n")


def build_terminology(buckets: dict[str, list[dict]], lang: str = "zh") -> str:
    """Group linked experiments by question and the historical series by subject."""
    index = catalog_index(buckets)
    english = lang == "en"

    def t(zh, en):
        return en if english else zh

    def link(key, label, field):
        url = (index.get(key, {}).get("links") or {}).get(field)
        return f"[{label}]({url})" if url else ""

    papers = sorted((x for x in index.values() if is_terminology_article(x)),
                    key=lambda x: x["series"]["sequence"])
    lines = [t("# 中医术语与翻译评测", "# TCM terminology and translation benchmarks"), "",
             t("[English](Terminology_EN.md)", "[中文](Terminology.md)"), "",
             t("## 先选要比较的问题", "## Choose a research question"), "",
             t("| 研究问题 | 数据 | 怎样读结果 |", "| Question | Dataset | What to compare |"),
             "| --- | --- | --- |"]
    for key, field, question, label, hint in [
        ("ds-tcm-prompt-lang", "版本 DOI", t("提示语言会改变译法吗？", "Does the prompt language matter?"),
         t("18 词 · 972 条回答", "18 terms · 972 responses"),
         t("按模型对照中、英、马来文提示。", "Compare Chinese, English and Malay prompts within each model.")),
        ("ds-who-terminology-80-variants", "DOI", t("给出候选词后怎样选择？", "How are variants chosen?"),
         t("80 词 · 连续追问", "80 terms · sequential prompts"),
         t("核对选择、理由和自述是否改选。", "Trace each choice, rationale and stated change of mind.")),
        ("ds-tcm-terminology-variation-six-models", "版本 DOI", t("反复翻译能否复现？", "Are translations reproducible?"),
         t("80 词 · 独立翻译", "80 terms · independent runs"),
         t("六个模型各运行三次，比较同一语境。", "Compare three runs per model on matched contexts.")),
        ("ds-tcm-term-llm-eval", "版本 DOI", t("换序会影响评分吗？", "Does candidate order matter?"),
         t("376 组对照", "376 contrasts"),
         t("同一配置下对调两个候选的顺序。", "Reverse the pair within the same model configuration.")),
        ("ds-who-pulse-alignment", "DOI", t("脉诊术语怎样变化？", "How have pulse terms changed?"),
         t("49 个共用词", "49 shared terms"),
         t("区分原译保留、扩充和替换。", "Separate retained, expanded and replaced forms.")),
        ("ds-tcm-term-enzh", "版本 DOI", t("怎样合并多来源译名？", "How are sources reconciled?"),
         t("8,975 个术语", "8,975 terms"),
         t("16,189 条原记录经整理后分为 56 类。", "16,189 source records consolidated into 56 categories.")),
    ]:
        source = link(key, label, field)
        if source:
            lines.append(f"| {question} | {source} | {hint} |")
    lines += ["", t("## 对照原始标准", "## Source standards"), ""]
    for key, label, field, text in [
        ("who-wpro-tm-2007", t("WHO 西太区 2007", "WHO Western Pacific 2007"), "网站",
         t("西太区传统医学术语。", "Traditional medicine in the Western Pacific.")),
        ("wfcms-cn-en-terms", t("世界中联", "WFCMS"), "第二版审议说明",
         t("首版发布于 2007 年，2013 年通过第二版审议。", "First released in 2007. The second edition was reviewed in 2013.")),
        ("who-tcm-terms-2022", t("WHO 中医药术语 2022", "WHO TCM terminology 2022"), "网站",
         t("核对模型评价使用的定义和变体。", "Check the definitions and variants in each evaluation.")),
        ("ds-icd11-tm", "ICD-11", "网站",
         t("另查分类与双重编码的适用范围。", "Check the scope of classification and dual coding separately.")),
    ]:
        source = link(key, label, field)
        if source:
            lines.append(f"- {source} · {text}")
    lines.extend(["", t("## 术语对照系列", "## Comparative series"), "",
                  t(f"收录 {len(papers)} 篇。按主题和分篇顺序阅读。短题后的 PMID 通往完整题名和署名。",
                    f"{len(papers)} articles by subject and part. Open each PMID for the full title and byline."),
                  "", t("[版本核查与页码差异]", "[Version and pagination notes]") +
                  "(../data/research/2026-12-27-terminology-and-supplements.md)", ""])
    bibliography = terminology_papers(index)
    if bibliography:
        lines.extend([
            t(f"[下载 {len(bibliography)} 篇题录 · RIS]", f"[Download {len(bibliography)} records · RIS]") +
            "(../data/citations/tcm-translation.ris)" +
            t(" · [作者与相关研究](https://tcmlm.cn/items/person-li-zhaoguo-shnu/)（需登录）",
              " · [Author and related work](https://tcmlm.cn/items/person-li-zhaoguo-shnu/) (sign-in)"),
            "", t("按卷期和页码定位各篇。语言列指原文语言。没有核实的 DOI 不写入引用字段。",
                  "Use volume, issue and pages to locate each part. Language identifies the article text. Unconfirmed DOIs are omitted from the DOI field."), ""])
    last = None
    for paper in papers:
        meta = paper["series"]
        group = meta["category_en" if english else "category"]
        if group != last:
            lines += [f"### {group}", "", t("| 主题 | 年份 | 卷（期）· 页码 | 语言 | PMID | 原文登记 |",
                                              "| Subject | Year | Volume (issue) · Pages | Language | PMID | Record |"),
                      "| --- | --- | --- | --- | --- | --- |"]
            last = group
        subject = meta["subject_en" if english else "subject"]
        if meta.get("part"):
            subject += t(f"（{meta['part']}）", f" · Part {meta['part']}")
        doi = link(paper["id"], "DOI", "DOI") or t("待核", "Unresolved")
        if paper.get("verification_note"):
            doi += t(" · 有核查说明", " · See notes")
        pmid = link(paper["id"], paper["pmid"], "PubMed")
        pages = paper.get("pages", "").replace("-", "–")
        language = {"chi": t("中文", "Chinese"), "eng": t("英文", "English")}.get(paper.get("language"), "—")
        lines.append(f"| {subject} | {paper['year']} | {paper['volume']} ({paper['issue']}) · {pages} | {language} | {pmid} | {doi} |")
    extra = [x for x in bibliography if not is_terminology_article(x)]
    if extra:
        lines.extend(["", t("## 从术语到整句", "## From terms to complete sentences"), "",
                      t("同一作者的其他论文。常用句六篇按刊期排列，和上面的两套术语对照分开。",
                        "Related papers by the same author. The six papers on sentences are listed by issue, separately from the comparison series."), "",
                      t("| 论文 | 年份 | 卷（期）· 页码 | 出处 |",
                        "| Article | Year | Volume (issue) · Pages | Sources |"), "| --- | --- | --- | --- |"])
        for x in extra:
            name = display_name(x, lang).replace("|", "\\|")
            pmid = link(x["id"], x["pmid"], "PubMed")
            doi = link(x["id"], "DOI", "DOI")
            detail = f"{x['volume']} ({x['issue']}) · {x['pages'].replace('-', '–')}"
            lines.append(f"| {name} | {x['year']} | {detail} | {pmid} · {doi} |")
        lines.extend(["", t("### 引用前核对", "### Before citing"), "",
                      t("PMID 21849155 的题名和页码对应脏腑兼病辨证。欧洲文献库的摘要谈的是别的主题，没有用它概括研究结论。",
                        "The title and pages of PMID 21849155 match combined visceral disorders. An unrelated abstract in Europe PMC was excluded."), ""])
    applications = [
        (t("中医问诊模型怎样训练？", "How is a consultation model trained?"),
         [("medchatzh", "MedChatZH", "论文"), ("ds-medchatzh", t("对话数据", "Dialogues"), "数据集"),
          ("hf-medchatzh", t("权重", "Weights"), "medchatzh")],
         t("先看书籍训练和对话微调各做了什么。下列研究可独立对读，不能据此推断模型用过这些语料。",
           "Compare training on books with tuning on dialogues. The studies below are independent reading suggestions, with no implication of shared training data.")),
        (t("怎样标出一句话里的症状？", "How are symptoms annotated?"),
         [("ds-chengdu-ner-supplements", t("标注指南", "Guide"), "标注指南"),
          ("ds-chengdu-ner-supplements", t("证候示例", "Examples"), "证候示例"),
          ("paper-pmid-38303427", t("多标签抽取", "Multi-label extraction"), "DOI")],
         t("先画出词的边界，再比较标签。两份公开附件不包含完整病历语料。",
           "Compare span boundaries before labels. The two supplements do not provide the complete clinical corpus.")),
        (t("不同写法怎样对齐到同一标准名？", "How do variants map to a standard term?"),
         [("tcm-symptom-norm", t("相似度", "Similarity"), "DOI"),
          ("paper-pmid-33631381", t("候选排序", "Ranking"), "DOI"), ("stc-nf", "STC-NF", "DOI")],
         t("排进前三名和只答一次就选对，衡量的是两件事。还要看原句里有几个症状。",
           "Distinguish a top-three hit from one correct answer. Check how many symptoms a phrase can express.")),
        (t("怎样把针灸文献整理成图谱？", "How are acupuncture graphs built?"),
         [("paper-pmid-38650693", "TemplateFC", "DOI"), ("acukg", "AcuKG", "DOI"),
          ("expert-iso-ts-16843-6-2022", "ISO/TS 16843-6", "ISO"), ("paper-pmid-36633243", t("标准应用", "Implementation"), "DOI")],
         t("先比较收录范围，再看实体和关系。最后一篇明确使用了第 6 部分。",
           "Compare scope before node and edge counts. The last paper explicitly applies Part 6.")),
        (t("专利里的中药和关系怎样抽取？", "How are entities and relations extracted from patents?"),
         [("paper-tpscre-2025", "TPSCRE", "DOI"), ("ds-tpscre-v2", "ScienceDB V2", "DOI")],
         t("两项 F1 要分开读。复现前还需核对论文使用的数据版本和划分。",
           "Read the two F1 scores separately. Check the exact data version and splits before replication.")),
    ]
    rendered = []
    for question, sources, hint in applications:
        refs = [link(*args) for args in sources]
        if all(refs):
            rendered.append(f"| {question} | {' · '.join(refs)} | {hint} |")
    if rendered:
        lines.extend([t("## 从问诊到术语抽取", "## From consultation to term extraction"), "",
                      t("| 研究问题 | 原始出处 | 核对要点 |", "| Question | Original sources | What to check |"),
                      "| --- | --- | --- |", *rendered, ""])
    return render_catalog_page(lines, lang)


PAPER_PATHS = {
    "agent": ("问诊与智能体", "Consultation and agents", "consult"),
    "multimodal": ("舌、面、脉与多模态", "Multimodal signals", "diagnostic-signals"),
    "rag_kg": ("检索与知识图谱", "Retrieval and knowledge graphs", "graph-versions"),
    "prescription": ("中药与方剂推荐", "Herbs and formula recommendation", "prescription-ranking"),
    "extract": ("术语识别与信息提取", "Entity and relation extraction", "entity-recognition"),
    "eval": ("基准与能力评测", "Benchmarks and evaluation", "tcm-assessment"),
    "tool": ("数据库与研究工具", "Databases and research tools", "source-map"),
    "method": ("训练方法与专科任务", "Training and specialist tasks", "model-selection"),
    "history": ("早期研究与术语", "Earlier work and terminology", "text-mining"),
}


def paper_filename(key: str, lang: str = "zh") -> str:
    if key not in PAPER_PATHS:
        raise KeyError(key)
    return "Papers-" + key.replace("_", "-") + ("_EN" if lang == "en" else "") + ".md"


def paper_guide(key: str, lang: str) -> str:
    topic = PAPER_PATHS[key][2]
    if lang == "en":
        return DEFAULT_PORTAL.rstrip("/") + (f"/topics/{topic}/?lang=en" if topic == "consult" else f"/en/topics/{topic}/")
    return DEFAULT_PORTAL.rstrip("/") + f"/topics/{topic}/"


def build_wiki_papers(buckets: dict[str, list[dict]], lang: str = "zh") -> str:
    zh = lang == "zh"
    total = sum(len(buckets.get(key, [])) for key in PAPER_PATHS)
    root = DEFAULT_PORTAL.rstrip("/") + ("" if zh else "/en")
    lines = [
        "# 论文与研究工具" if zh else "# Papers and research tools",
        "",
        ("中文 · [English](Papers_EN.md) · [综述](Surveys.md) · [模型](Models.md) · [登记与论文](ClinicalStudies.md)"
         if zh else "[中文](Papers.md) · English · [Reviews](Surveys_EN.md) · [Models](Models_EN.md) · [Study registrations](ClinicalStudies_EN.md)"),
        "",
        (f"目录有 {total:,} 条论文和工具记录。先选方向，再按年份查看题名、出处与链接。综述单列，论文和配套代码可能各有一条记录。"
         if zh else f"Browse {total:,} paper and tool records by topic and year. Reviews have a separate index. Articles and associated software can have distinct records."),
        "",
        (f"[主站检索](https://tcmlm.cn/papers/) · [主站年度发文趋势]({root}/topics/paper-trends/) · [核对检索范围]({root}/about/methodology/)"
         if zh else f"[Search papers](https://tcmlm.cn/papers/?lang=en) · [TCMLM publication trends]({root}/topics/paper-trends/) · [Coverage and methods]({root}/about/methodology/)"),
        "",
        "| 方向 | 记录数 | 年份范围 | 主站导读 |" if zh else "| Topic | Records | Years | On TCMLM |",
        "| --- | ---: | --- | --- |",
    ]
    for key, _cn, _en, _hint in PAPER_SPECS:
        rows = buckets.get(key, [])
        if not rows:
            continue
        title = PAPER_PATHS[key][0 if zh else 1]
        years = sorted(set(year_of(row) for row in rows) - {0})
        span = (str(years[0]) if len(years) == 1 else f"{years[0]}–{years[-1]}") if years else "—"
        guide = "按案例读" if zh else "Read a guide"
        lines.append(f"| [{title}]({paper_filename(key, lang)}) | {len(rows):,} | {span} | [{guide}]({paper_guide(key, lang)}) |")
    lines += ["",
              ("**术语系列** · [原文与年份对照](Terminology.md) · [核对中医问诊论文 MedChatZH](" + root + "/topics/medchatzh/)"
               if zh else "**Terminology series** · [Sources by year](Terminology_EN.md) · [A worked example with MedChatZH](" + root + "/topics/medchatzh/)"),
              ""]
    for key, _cn, _en, _hint in PAPER_SPECS:
        rows = buckets.get(key, [])
        if not rows:
            continue
        title = PAPER_PATHS[key][0 if zh else 1]
        years = group_by_year(rows)
        link = paper_filename(key, lang)
        labels = [f"[{y} · {len(ys):,}]({link}#year-{y})" for y, ys in sorted(years.items(), reverse=True)]
        lines.extend([f"## {title}", "", " · ".join(labels), ""])
    return render_catalog_page(lines, lang)


def paper_topic_page(key: str, entries: list[dict], lang: str, i18n: dict | None = None) -> str:
    zh = lang == "zh"
    title = PAPER_PATHS[key][0 if zh else 1]
    switch = (f"[English]({paper_filename(key, 'en')})" if zh else f"[中文]({paper_filename(key, 'zh')})")
    back = "[全部方向](Papers.md)" if zh else "[All topics](Papers_EN.md)"
    rows = entries if zh else [apply_i18n(row, i18n or {}) for row in entries]
    link = "主站案例" if zh else "Research guide"
    lines = [f"# {title}", "", f"{back} · {switch} · [{link}]({paper_guide(key, lang)})", "",
             (f"{len(rows):,} 条记录。点年份定位，展开看来源。题名与作者请以论文或项目发布页为准。" if zh
              else f"{len(rows):,} records. Jump to a year and expand it for primary links. Use the publication or release page for the original title and authors."), ""]
    if key == "history":
        lines.extend(["[世界卫生组织与世界中联术语系列](Terminology.md)" if zh else "[Terminology series](Terminology_EN.md)", ""])
    yearly = group_by_year(rows)
    lines.append(" · ".join(f"[{y} · {len(ys):,}](#year-{y})" for y, ys in sorted(yearly.items(), reverse=True)))
    lines.append("")
    for year, items in sorted(yearly.items(), reverse=True):
        lines.extend([f'<a name="year-{year}"></a>', ""])
        lines += details_block(f"{year} · {len(items)}", [format_resource_line(item, lang) for item in items])
        lines.append("")
    return "\n".join(lines).rstrip()+"\n"


def build_wiki_courses(buckets: dict[str, list[dict]], lang: str = "zh",
                       i18n: dict | None = None) -> str:
    en = lang == "en"
    t = lambda zh, english: english if en else zh
    courses = buckets.get("course") or []
    by_topic: dict[str, list[dict]] = defaultdict(list)
    for entry in courses:
        by_topic[course_topic(entry)].append(entry)
    info_count = sum(bool(x.get("course_info")) for x in courses)
    terms = sum((x.get("course_info") or {}).get("date_basis") == "term" for x in courses)
    guide = course_guide_url(lang)
    lines = [
        t("# 中医药课程与教学大纲", "# Chinese medicine courses and syllabi"), "",
        t("[English](Courses_EN.md)", "[中文](Courses.md)") + " · " +
        t(f"[中医 AI 课程怎么选]({guide})", f"[Compare AI courses]({guide})") + " · " +
        t("[入门指南](Getting-Started.md)", "[Getting started](Getting-Started_EN.md)"),
        "",
        t(f"共 {len(courses)} 条公开来源。{info_count} 条标注了日期的含义，其中 {terms} 条标出了具体学期。课程、培养方案、讲座和考试大纲分别收录，同名同校的不同编号可能对应同一门课。",
          f"{len(courses)} source records. The date is qualified for {info_count} records, including {terms} with a listed course run. Entries include programmes, syllabi, lectures and exams. Separate identifiers may refer to the same course."),
        "",
        t("[来源核对与待查事项](../data/research/2026-12-30-course-catalogue.md) · 姓名按公开来源原文显示。",
          "[Source notes and open questions](../data/research/2026-12-30-course-catalogue.md) · Names retain their original spelling."),
        "",
        t("点击课程名回到原始页面。校方报道日、文件日期和核查年份均不能当作开课日。教师姓名按公开名单节选，招生请另查当年简章。能在线阅读简介不代表可以转载课件、录制视频或用于训练。",
          "Select a title to open its source. Publication and verification dates do not establish when teaching began. Teaching lists are selective. Check the current admissions notice separately. Public descriptions do not grant rights to copy teaching materials, record videos or train models."),
        "",
        t("课程日期、学校、平台、教师名单和课时明细见[公开目录](../data/catalog.json)。查找字段 <code>course_info</code>。",
          "For dates, providers, named staff and available hour breakdowns, look for <code>course_info</code> in the [public catalogue](../data/catalog.json)."),
        "",
    ]
    topics = {**COURSE_TOPICS, "other": ("其他教学资料", "Other teaching materials")}
    order = ["course-ahtcm-tcm-llm-development", "course-njucm-ai-applications", "course-ahtcm-smart-tcm",
             "course-hbucm-ai-tcm-curriculum", "course-dhu-kmooc-clinical-data-cdss"]
    for key, labels in topics.items():
        group = by_topic.get(key)
        if not group:
            continue
        suffix = f" ({len(group)})"
        lines += ["## " + labels[int(en)] + suffix, ""]
        if key == "digital":
            lines += [
                t("**想看大模型的教学安排**，先比较安徽两份课程表，再看南京如何把视觉和文本任务放进综合实践。**想学数据处理**，可按 SQL、Python、临床决策支持的顺序查韩国系列课程。韩医和中医课程保留各自的术语与数据背景。",
                  "**To compare LLM curricula**, start with the two Anhui programmes and the Nanjing project combining language and vision. **For data skills**, follow the Korean series from SQL to Python to decision support. The terminology and data settings of Korean and Chinese medicine differ."),
                "",
            ]
        lines += [t("| 课程与来源 | 版本与时间 | 重点 |", "| Course and source | Edition and date | What to look for |"),
                  "| --- | --- | --- |"]
        def rank(x):
            priority = order.index(x["id"]) if x["id"] in order else len(order)
            info = x.get("course_info") or {}
            return (priority, info.get("format", "~"), (x.get("orgs") or [""])[0], x["id"])
        for entry in sorted(group, key=rank):
            lines.append(course_line(entry, lang, i18n or {}))
        lines.append("")
    return render_catalog_page(lines, lang)


def write_wiki_generated(buckets: dict[str, list[dict]], all_items: list[dict] | None = None,
                         i18n: dict | None = None) -> int:
    WIKI_DIR.mkdir(exist_ok=True)
    mapping = {
        "QuickFind.md": build_quick_find(buckets),
        "Coverage.md": build_coverage(buckets, all_items),
        "Topics.md": build_topics(buckets),
        "Models.md": build_wiki_models(buckets),
        "Models_EN.md": build_wiki_models(buckets, "en", i18n),
        "Datasets.md": build_wiki_datasets(buckets),
        "Datasets_EN.md": build_wiki_datasets(buckets, "en", i18n),
        "Benchmarks.md": build_wiki_benchmarks(buckets),
        "Benchmarks_EN.md": build_wiki_benchmarks(buckets, "en", i18n),
        "People.md": build_wiki_people(buckets),
        "People_EN.md": build_wiki_people(buckets, "en", i18n),
        "Expert.md": build_wiki_expert(buckets, all_items),
        "Expert_EN.md": build_wiki_expert(buckets, all_items, "en", i18n),
        "ClinicalStudies.md": study_guide(buckets),
        "ClinicalStudies_EN.md": study_guide(buckets, "en", i18n),
        "News.md": build_wiki_news(buckets),
        "News_EN.md": build_wiki_news(buckets, "en", i18n),
        "Surveys.md": build_wiki_surveys(buckets),
        "Surveys_EN.md": build_wiki_surveys(buckets, "en", i18n),
        "Patents.md": build_wiki_patents(buckets),
        "Patents_EN.md": build_wiki_patents(buckets, "en", i18n),
        "Papers.md": build_wiki_papers(buckets),
        "Papers_EN.md": build_wiki_papers(buckets, "en"),
        "Terminology.md": build_terminology(buckets),
        "Terminology_EN.md": build_terminology(buckets, "en"),
        "Courses.md": build_wiki_courses(buckets),
        "Courses_EN.md": build_wiki_courses(buckets, "en", i18n),
    }
    for key in PAPER_PATHS:
        for lang in ("zh", "en"):
            mapping[paper_filename(key, lang)] = paper_topic_page(key, buckets.get(key, []), lang, i18n)
    for name, text in mapping.items():
        (WIKI_DIR / name).write_text(text, encoding="utf-8")
    return len(mapping)


def main() -> None:
    if not CATALOG_YML.exists():
        print(f"Missing {CATALOG_YML}", file=sys.stderr)
        sys.exit(1)
    catalog = yaml.safe_load(CATALOG_YML.read_text(encoding="utf-8"))
    i18n_en = load_i18n_en()
    missing = [
        i["id"]
        for i in catalog.get("items", [])
        if i.get("status", "published") == "published" and i["id"] not in i18n_en
    ]
    README_ZH.write_text(build_readme(catalog, "zh"), encoding="utf-8")
    README_EN.write_text(build_readme(catalog, "en", i18n_en), encoding="utf-8")
    payload = export_json(catalog)
    CATALOG_JSON.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    index = {item["id"]: item for item in payload["items"]}
    for extension, content in zip(("ris", "bib"), journal_bibliography(index, EVALUATION_READING_IDS)):
        path = ROOT / f"data/citations/evaluation-units.{extension}"
        path.write_text(content, encoding="utf-8", newline="\n")
    study_refs = journal_bibliography(index, study_paper_ids(index))
    for extension, content in zip(("ris", "bib"), study_refs):
        path = ROOT / f"data/citations/registered-studies.{extension}"
        path.write_text(content, encoding="utf-8", newline="\n")
    refs = journal_bibliography(index, FOUR_EXAM_READING_IDS)
    for extension, content in zip(("ris", "bib"), refs):
        path = ROOT / f"data/citations/four-examinations.{extension}"
        path.write_text(content, encoding="utf-8", newline="\n")
    for extension, content in zip(("ris", "bib"), entity_bibliography(index)):
        path = ROOT / f"data/citations/tcm-entity-recognition.{extension}"
        path.write_text(content, encoding="utf-8", newline="\n")
    bibliography = terminology_papers(index)
    (ROOT / "data/citations/tcm-translation.ris").write_text(terminology_ris(bibliography), encoding="utf-8", newline="\n")
    zh_items = catalog.get("items") or []
    page_count = write_wiki_generated(classify_items(zh_items), zh_items, i18n_en)
    msg = (
        f"Wrote {README_ZH.relative_to(ROOT)}, {README_EN.relative_to(ROOT)}, "
        f"{CATALOG_JSON.relative_to(ROOT)}, and {page_count} catalog pages under wiki/ "
        f"({len(payload['items'])} items; i18n_en={len(i18n_en)})"
    )
    print(msg)
    if missing:
        print(
            f"WARNING: missing English i18n for {len(missing)} ids: {', '.join(missing[:12])}"
            + ("..." if len(missing) > 12 else ""),
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()
