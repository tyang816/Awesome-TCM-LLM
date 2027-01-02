#!/usr/bin/env python3
"""Validate catalog structure, localization coverage, and generated metadata."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from jsonschema import Draft202012Validator, FormatChecker

import build_readme

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "catalog.yml"
SCHEMA = ROOT / "data" / "catalog.schema.json"
I18N_EN = ROOT / "data" / "i18n_en.yml"
GENERATED_FILES = (
    ROOT / "README.md",
    ROOT / "README_EN.md",
    ROOT / "data" / "catalog.json",
    ROOT / "wiki" / "QuickFind.md",
    ROOT / "wiki" / "Coverage.md",
    ROOT / "wiki" / "Topics.md",
    ROOT / "wiki" / "Models.md",
    ROOT / "wiki" / "Models_EN.md",
    ROOT / "wiki" / "Datasets.md",
    ROOT / "wiki" / "Datasets_EN.md",
    ROOT / "wiki" / "Benchmarks.md",
    ROOT / "wiki" / "Benchmarks_EN.md",
    ROOT / "wiki" / "People.md",
    ROOT / "wiki" / "People_EN.md",
    ROOT / "wiki" / "Expert.md",
    ROOT / "wiki" / "Expert_EN.md",
    ROOT / "wiki" / "ClinicalStudies.md",
    ROOT / "wiki" / "ClinicalStudies_EN.md",
    ROOT / "data" / "citations" / "registered-studies.ris",
    ROOT / "data" / "citations" / "registered-studies.bib",
    ROOT / "wiki" / "News.md",
    ROOT / "wiki" / "News_EN.md",
    ROOT / "wiki" / "Surveys.md",
    ROOT / "wiki" / "Surveys_EN.md",
    ROOT / "wiki" / "Patents.md",
    ROOT / "wiki" / "Patents_EN.md",
    ROOT / "wiki" / "Papers.md",
    ROOT / "wiki" / "Courses.md",
    ROOT / "wiki" / "Courses_EN.md",
)

ALLOWED_SECTIONS = {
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
    "Hugging Face 开源模型（精选）",
    "语料/指令",
    "高校",
    "科研院所",
    "产业",
    "医院",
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
}


def publication_doi(item: dict) -> str:
    """Resolve the primary paper DOI, including legacy records with links only."""
    if item.get("type") not in {"survey", "resource"}:
        return ""
    tags = item.get("tags") or []
    if not isinstance(tags, list) or "course" in tags or "model" in tags:
        return ""
    explicit = item.get("doi")
    if isinstance(explicit, str) and explicit.strip():
        return explicit.strip().casefold()
    links = item.get("links") or {}
    if not isinstance(links, dict):
        return ""
    # A correction or supporting publication is not the paper's identifier.
    for label, url in links.items():
        if str(label).casefold() not in {"doi", "论文", "paper", "链接", "article"}:
            continue
        if not isinstance(url, str):
            continue
        try:
            parsed = urlsplit(url)
        except ValueError:
            continue
        if parsed.hostname in {"doi.org", "dx.doi.org"}:
            doi = unquote(parsed.path.lstrip("/")).strip().casefold()
            if doi.startswith("10.") and "/" in doi:
                return doi
    return ""


def dataset_alias_matches(item: dict, target: dict | None) -> bool:
    """Allow either a shared registry concept or a documented manual comparison."""
    if (not target or item.get("type") != "dataset" or target.get("type") != "dataset"
            or target.get("same_dataset_as") or item.get("id") == target.get("id")):
        return False
    # Two DataCite registrations can describe a single IEEE DataPort collection.
    # Require a reviewed match and both DOI records. Never infer it from a title alone.
    if "registry_match" in item:
        match = item["registry_match"]
        if not isinstance(match, dict) or not str(match.get("review_note") or "").strip():
            return False
        url = match.get("url")
        if not isinstance(url, str) or not re.fullmatch(r"https://ieee-dataport\.org/documents/[a-z0-9-]+", url):
            return False
        if item.get("doi") == target.get("doi"):
            return False
        for row, key in ((item, "source_doi"), (target, "target_doi")):
            doi = row.get("doi")
            if not isinstance(doi, str) or not re.fullmatch(r"10\.21227/[a-z0-9]{4}-[a-z0-9]{4}", doi):
                return False
            if match.get(key) != doi or not {url, "https://doi.org/" + doi} <= set(row.get("links", {}).values()):
                return False
        return all(item.get(field) and item[field] == target.get(field)
                   for field in ("date", "deposit_title", "deposit_creators", "venue"))
    # A deposit can name the same collection in two ways. Require explicit
    # review, a shared record, and the same independent repository link.
    if "archive_match" in item:
        proof = item["archive_match"]
        if not isinstance(proof, dict) or not str(proof.get("review_note") or "").strip():
            return False
        doi = item.get("archive_doi")
        match = re.fullmatch(r"10\.5281/zenodo\.([1-9]\d*)", doi or "") if isinstance(doi, str) else None
        repo = proof.get("repository")
        if not match or target.get("archive_doi") != doi or not isinstance(repo, str):
            return False
        if not re.fullmatch(r"https://huggingface\.co/datasets/[-\w.]+/[-\w.]+", repo):
            return False
        source = "https://zenodo.org/records/" + match[1]
        return (proof.get("source") == source and item.get("name") in target.get("alternate_names", [])
                and all({repo, source, "https://doi.org/" + doi}.issubset((r.get("links") or {}).values())
                        for r in (item, target)))
    # An old listing for the same release must resolve to the exact version.
    # Accept an explicit manual review and matching registry links on both sides.
    if "release_match" in item:
        match = item.get("release_match")
        if not isinstance(match, dict) or not str(match.get("review_note") or "").strip():
            return False
        doi = match.get("doi")
        if not isinstance(doi, str) or not re.fullmatch(r"10\.6084/m9\.figshare\.\d+\.v[1-9]\d*", doi):
            return False
        concept = doi.rsplit(".v", 1)[0]
        return all(row.get("concept_doi") == concept and row.get("doi") == doi
                   and ("https://doi.org/" + doi) in (row.get("links") or {}).values()
                   for row in (item, target))
    if item.get("concept_doi") or target.get("concept_doi"):
        return bool(item.get("concept_doi") and item["concept_doi"] == target.get("concept_doi")
                    and item.get("doi") and target.get("doi") and item["doi"] != target["doi"])
    # Some projects publish the same split in two repositories without a concept DOI.
    # Do not infer identity automatically from titles, sample counts or paper DOIs.
    evidence = item.get("dataset_match")
    if not isinstance(evidence, dict) or not evidence.get("review_note"):
        return False
    a, b = evidence.get("source"), evidence.get("target_source")
    split = item.get("image_split")
    return bool(a and b and a != b and a in item.get("links", {}).values()
                and b in target.get("links", {}).values()
                and isinstance(split, dict) and split == target.get("image_split")
                and set(split) == {"train", "validation", "test"}
                and all(type(n) is int and n > 0 for n in split.values()))


def validate_transcriptions(items: list[dict], errors: list[str]) -> None:
    """A revision belongs to its source edition, with its own linked and dated DOI."""
    datasets = [x for x in build_readme.published(items) if x.get("type") == "dataset"]
    primary = {x["doi"]: x.get("id") for x in datasets if isinstance(x.get("doi"), str)}
    updates = set()
    groups = tuple(build_readme.TRANSCRIPTION_GROUPS)

    def version(value):
        if isinstance(value, str) and re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", value):
            return tuple(map(int, value.split(".")))
        return ()

    for item in datasets:
        key = item.get("id")
        if "transcription_group" in item and item["transcription_group"] not in groups:
            errors.append(f"{key}: unknown transcription reading group")
        if "transcription_pdf_pages" in item:
            pages = item["transcription_pdf_pages"]
            if type(pages) is not int or pages <= 0:
                errors.append(f"{key}: check the transcription PDF page count")
        if "edition_updates" not in item:
            continue
        revisions = item["edition_updates"]
        current = version(item.get("version"))
        if (not current or not item.get("concept_doi") or not item.get("doi")
                or not isinstance(revisions, list) or not revisions):
            errors.append(f"{key}: a revision needs a source edition, concept DOI and release list")
            continue
        day = str(item.get("date") or "").replace(".", "-")
        for rev in revisions:
            if not isinstance(rev, dict):
                errors.append(f"{key}: invalid edition update")
                continue
            doi, released = rev.get("doi"), rev.get("date")
            number = version(rev.get("version"))
            count = rev.get("corrections")
            if (not isinstance(doi, str) or not re.fullmatch(r"10\.5281/zenodo\.[0-9]+", doi)
                    or doi in primary or doi in updates or doi == item["concept_doi"]):
                errors.append(f"{key}: missing or reused revision DOI {doi!r}")
                continue
            updates.add(doi)
            if ((item.get("links") or {}).get("修订本 " + str(rev.get("version"))) != "https://doi.org/" + doi
                    or number <= current or type(count) is not int or count < 0):
                errors.append(f"{key}: check revision order, correction count and link for {doi}")
            try:
                released = date.fromisoformat(released).isoformat()
            except (TypeError, ValueError):
                errors.append(f"{key}: invalid revision date")
                continue
            if released < day or released > str(item.get("verified_at", "")):
                errors.append(f"{key}: revision date outside the verified release history")
            day, current = released, number


def validate_kyoto_records(items: list[dict], errors: list[str]) -> None:
    """Keep the library holding, deposited edition and edition family distinct."""
    concepts = {}
    for item in items:
        key = item["id"]
        if item.get("status") != "published" or not key.startswith(("ds-kyoto-", "expert-kyoto-rb")):
            continue
        urls = {u.lower().replace("/en/item/", "/item/") for u in item.get("links", {}).values()}
        edition = key.startswith("ds-")
        holdings = [item] if edition else item.get("holdings", [])
        ids = [h.get("library_record_id") for h in holdings]
        if not edition and (not ids or ids != item.get("holding_ids") or len(ids) != len(set(ids))):
            errors.append(f"{key}: check grouped Kyoto holding identifiers")
        for h in holdings:
            rb = h.get("library_record_id", "")
            if not re.fullmatch(r"RB\d{8}", rb):
                errors.append(f"{key}: invalid Kyoto identifier")
                continue
            base = "https://rmda.kulib.kyoto-u.ac.jp/"
            expected = {base + "item/" + rb.lower(), base + "iiif/metadata_manifest/" + rb.lower() + "/manifest.json"}
            if not expected <= urls or h.get("source_doi") != "10.82748/" + rb.lower():
                errors.append(f"{key}: check library DOI, catalogue and manifest against {rb}")
            count = h.get("source_canvases")
            if not h.get("shelfmark") or type(count) is not int or count < 1:
                errors.append(f"{key}: missing shelfmark or canvas count for {rb}")
        if not edition:
            continue
        doi = item.get("doi", "")
        concept = item.get("concept_doi", "")
        if (not item.get("version") or not re.fullmatch(r"10\.5281/zenodo\.\d+", concept)
                or not re.fullmatch(r"10\.5281/zenodo\.\d+", doi)
                or doi == concept or "https://doi.org/" + doi not in urls):
            errors.append(f"{key}: check edition, DOI and Zenodo concept DOI")
        if concept and concepts.setdefault(concept, key) != key:
            errors.append(f"{key}: also indexed by {concepts[concept]} under the same concept DOI")
        names = item.get("listed_file_names")
        if names is not None and (not names or len(names) != len(set(names)) or len(names) != item.get("listed_files")):
            errors.append(f"{key}: check deposited file names and count")


def valid_isbn(value: str) -> bool:
    """Validate the recorded digits without inventing a corrected identifier."""
    if not isinstance(value, str):
        return False
    digits = re.sub(r"[ -]", "", value).upper()
    if re.fullmatch(r"[0-9]{9}[0-9X]", digits):
        return sum((10 - i) * (10 if c == "X" else int(c))
                   for i, c in enumerate(digits)) % 11 == 0
    if re.fullmatch(r"97[89][0-9]{10}", digits):
        return sum(int(c) * (1 if i % 2 == 0 else 3)
                   for i, c in enumerate(digits)) % 10 == 0
    return False


def validate_book_identifiers(items: list[dict], errors: list[str]) -> None:
    for item in items:
        for key in ("isbn", "print_isbn", "paperback_isbn", "hardbound_isbn"):
            if key in item and not valid_isbn(item[key]):
                errors.append(f"{item.get('id')}: check {key} against the publisher or library")


def valid_member_source(member: dict, links: dict) -> bool:
    """Check that the source identifies this publication or its dated journal entry."""
    number = member.get("publication")
    source = member.get("source")
    if not isinstance(number, str) or not isinstance(source, str):
        return False
    if not build_readme.PATENT_NUMBER.fullmatch(number) or source not in links.values():
        return False
    suffix = re.escape(number)
    if re.fullmatch(rf"https://patents\.google\.com/patent/{suffix}/[a-z]{{2,3}}(?:-[A-Z]{{2}})?", source):
        return True
    # A journal issue lists many unrelated applications. Require a keyed link,
    # the Hong Kong application number, the publication date and a page locator.
    app = str(member.get("application_number", ""))
    legacy = re.fullmatch(r"HK[0-9]{7}B", number) and re.fullmatch(r"HK[0-9]{8}\.[0-9]A", app)
    modern = re.fullmatch(r"HK4[0-9]{7}[AB]", number) and re.fullmatch(r"HK[46][0-9]{10}\.[0-9]A", app)
    if links.get(number) != source or not (legacy or modern):
        return False
    published = str(member.get("date", ""))
    try:
        day = date.fromisoformat(published)
    except ValueError:
        return False
    if published != day.isoformat():
        return False
    issue = day.strftime("%d%m%Y")
    if re.fullmatch(rf"https://www\.ipd\.gov\.hk/hkipjournal/{issue}/Patent_{issue}\.pdf#page=[1-9][0-9]{{0,3}}", source):
        return True
    # The newer series uses the journal. Verify the page and application
    # against the dated entry in the issue when cataloguing each member.
    if modern:
        return False
    return bool(re.fullmatch(
        rf"https://patentimages\.storage\.googleapis\.com/(?:[0-9a-f]{{2}}/){{3}}[0-9a-f]{{14}}/{suffix}\.pdf#page=1",
        source,
    ))


def validate_patent_links(patents: list[dict], errors: list[str]) -> None:
    """A publication can appear under only one record, including cross-border variants."""
    owners = {}
    for item in patents:
        key = item["id"]
        for number in sorted(build_readme.patent_publications(item)):
            owner = owners.setdefault(number, key)
            if owner != key:
                errors.append(f"{key}: patent {number} already listed under {owner}")
        seen = {item.get("venue")}
        for other in item.get("family_members", []):
            number = other.get("publication", "")
            if not build_readme.PATENT_NUMBER.fullmatch(number):
                errors.append(f"{key}: invalid publication number {number}")
            if not item.get("patent_family_id") or number in seen:
                errors.append(f"{key}: missing family ID or duplicate member {number}")
            if not valid_member_source(other, item.get("links", {})):
                errors.append(f"{key}: verify the source for family member {number}")
            seen.add(number)


def validate_family_sources(patents: list[dict], i18n: dict, errors: list[str]) -> None:
    """Keep differing reported family IDs attached to one evidenced record."""
    owners = {}
    for item in patents:
        key = item["id"]
        primary = str(item.get("patent_family_id") or "")
        variants = item.get("family_identifiers")
        ids = {primary} if primary else set()
        if isinstance(variants, list):
            en = i18n.get(key) or {}
            if (not str(item.get("family_note") or "").strip() or not isinstance(en, dict)
                    or not str(en.get("family_note_en") or "").strip()):
                errors.append(f"{key}: explain differing family identifiers in both languages")
            seen = set()
            numbers = build_readme.patent_publications(item)
            for variant in variants:
                if not isinstance(variant, dict):
                    continue  # Report malformed objects through JSON Schema.
                pub = str(variant.get("publication") or "")
                number = str(variant.get("id") or "")
                source = str(variant.get("source") or "")
                ref = str(variant.get("url") or "")
                if (source, pub) in seen or pub not in numbers:
                    errors.append(f"{key}: repeated source or unlisted family publication {pub}")
                seen.add((source, pub))
                if source == "Google Patents":
                    valid = ref.startswith(f"https://patents.google.com/patent/{pub}/")
                elif source == "EPO Linked open EP data":
                    valid = pub.startswith("EP") and ref.startswith("https://data.epo.org/linked-data/")
                else:
                    valid = False
                if not valid:
                    errors.append(f"{key}: verify the family identifier source for {pub}")
                if number:
                    ids.add(number)
            if (len(ids) < 2 or not primary or not any(
                    isinstance(v, dict) and v.get("publication") == item.get("venue")
                    and v.get("id") == primary for v in variants)):
                errors.append(f"{key}: include a primary and an alternate family identifier")
        for number in sorted(ids):
            owner = owners.setdefault(number, key)
            if owner != key:
                errors.append(f"{key}: family identifier {number} already listed under {owner}")


def validate_related_ids(items: list[dict], errors: list[str]) -> None:
    """A public cross-reference must point to a distinct, public, canonical record."""
    active = build_readme.published(items)
    canonical = {x.get("id") for x in active if not x.get("same_publication_as")
                 and not x.get("same_dataset_as") and not x.get("same_person_as")}
    for item in active:
        targets = item.get("related_ids", [])
        key = item.get("id")
        if not isinstance(targets, list) or any(not isinstance(t, str) for t in targets):
            errors.append(f"{key}: related_ids must be an array of strings")
            continue
        for target, count in Counter(targets).items():
            if target == key or count > 1 or target not in canonical:
                errors.append(f"{key}: invalid related record {target}")


def arxiv_number(url: str) -> str:
    if not isinstance(url, str):
        return ""
    match = re.fullmatch(
        r"https?://(?:(?:www\.|export\.)?arxiv\.org/(?:abs|pdf)/|(?:dx\.)?doi\.org/10\.48550/arxiv\.)"
        r"(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?/?(?:[?#].*)?", unquote(url), re.I)
    return match[1] if match else ""


def check_arxiv_notices(items: list[dict], errors: list[str]) -> None:
    """A withdrawn duplicate does not invalidate the surviving preprint."""
    withdrawn = set()
    for item in items:
        links = item.get("links") or {}
        if not isinstance(links, dict):
            continue
        duplicate = item.get("withdrawn_duplicate")
        if duplicate is not None:
            if not isinstance(duplicate, dict):
                errors.append(f"{item.get('id')}: invalid withdrawal metadata")
                continue
            old = arxiv_number(duplicate.get("notice"))
            current = arxiv_number(links.get("论文"))
            if not old or not current or old == current or old != duplicate.get("arxiv_id") or current != duplicate.get("replaced_by"):
                errors.append(f"{item.get('id')}: verify the withdrawn and surviving arXiv records")
            if old:
                withdrawn.add(old)
        if item.get("arxiv_status") == "withdrawn":
            old = arxiv_number(links.get("撤回说明"))
            if not old or "model" in (item.get("tags") or []):
                errors.append(f"{item.get('id')}: a withdrawn entry must identify the notice and leave the model list")
            if old:
                withdrawn.add(old)
    for item in build_readme.published(items):
        links = item.get("links") or {}
        if isinstance(links, dict):
            for label, url in links.items():
                if label != "撤回说明" and arxiv_number(url) in withdrawn:
                    errors.append(f"{item.get('id')}: withdrawn arXiv link under {label}")


def person_alias_matches(item: dict, target: dict | None) -> bool:
    """Require a reviewed cross-appointment source linked from both profiles."""
    if (not target or item.get("type") != "person" or target.get("type") != "person"
            or item.get("id") == target.get("id")
            or any(key in target for key in ("same_person_as", "same_publication_as", "same_dataset_as"))
            or not item.get("orgs") or not target.get("orgs")):
        return False
    source = item.get("identity_source")
    if not isinstance(source, str) or not source.startswith("https://") or not urlsplit(source).hostname:
        return False
    for record in (item, target):
        if source not in (record.get("links") or {}).values():
            return False
    try:
        date.fromisoformat(item.get("identity_checked_at", ""))
    except (TypeError, ValueError):
        return False
    name = " ".join(str(item.get("name") or "").split()).casefold()
    return bool(name) and name == " ".join(str(target.get("name") or "").split()).casefold()


def validate_courses(items: list[dict], errors: list[str]) -> None:
    """Check source roles, dates and hour breakdowns without inferring missing values."""
    for item in items:
        meta = item.get("course_info")
        if not isinstance(meta, dict):
            continue
        prefix = f"{item.get('id')}: course_info "
        if item.get("type") != "resource" or "course" not in (item.get("tags") or []):
            errors.append(prefix + "requires a course resource")
        links = item.get("links")
        if not isinstance(links, dict) or meta.get("source") not in links.values():
            errors.append(prefix + "source is missing from links")
        if bool(meta.get("listed_names")) != bool(meta.get("name_basis")):
            errors.append(prefix + "give the role of the listed names")
        roles = {"series-sept": "series", "team-lead": "syllabus", "speaker": "lecture"}
        for role, form in roles.items():
            if (meta.get("name_basis") == role) != (meta.get("format") == form and bool(meta.get("listed_names"))):
                errors.append(prefix + "name role does not match the document")
        basis = meta.get("date_basis")
        if basis in ("term", "launch", "announced", "document", "meeting"):
            try:
                start = date.fromisoformat(str(item.get("date")).replace(".", "-"))
                if start.year != item.get("year"):
                    errors.append(prefix + "date and year differ")
                if "first_listed" in meta and date.fromisoformat(str(meta["first_listed"])) > start:
                    errors.append(prefix + "earliest listing follows the selected run")
                if "end" in meta and date.fromisoformat(str(meta["end"])) < start:
                    errors.append(prefix + "end before start")
            except ValueError:
                errors.append(prefix + "invalid or missing date")
        elif item.get("date"):
            errors.append(prefix + "a cohort, catalogue year or term code does not establish a date")
        if basis != "term" and ("end" in meta or "first_listed" in meta):
            errors.append(prefix + "only course runs can have end dates or earlier runs")
        if basis == "academic" and not meta.get("term_code"):
            errors.append(prefix + "academic term requires its original code")
        if meta.get("section") and not meta.get("code"):
            errors.append(prefix + "section requires a course code")
        if "parts" in meta:
            parts = meta["parts"]
            if (not isinstance(parts, list) or not all(isinstance(x, (int, float)) for x in parts)
                    or len(parts) != meta.get("units") or sum(parts) != meta.get("teaching_hours")):
                errors.append(prefix + "hour breakdown is inconsistent")
        elif meta.get("hours_basis") == "sum":
            errors.append(prefix + "calculated hours require the individual rows")
        if "hours_basis" in meta and "teaching_hours" not in meta:
            errors.append(prefix + "specify the teaching hours")
        if "credits_basis" in meta and "credits" not in meta:
            errors.append(prefix + "specify the credits")
        earned, total = meta.get("completion_credits"), meta.get("credits")
        if isinstance(earned, (int, float)) and isinstance(total, (int, float)) and earned > total:
            errors.append(prefix + "completion credits exceed the total offered")


def validate_study_references(items: list[dict], errors: list[str]) -> None:
    """Validate provenance and both directions of each registration citation."""
    active = build_readme.published(items)
    by_nct = {}
    for x in active:
        key = x.get("id")
        reg = x.get("clinical_registry")
        if reg is None:
            if "study-registry" in (x.get("tags") or []) or (
                    x.get("type") == "expert" and x.get("venue") == "ClinicalTrials.gov"):
                errors.append(f"{key}: missing study registration")
            continue
        if not isinstance(reg, dict):
            errors.append(f"{key}: invalid study registration")
            continue
        nct = reg.get("nct")
        if not isinstance(nct, str) or not re.fullmatch(r"NCT[0-9]{8}", nct) or nct in by_nct:
            errors.append(f"{key}: invalid or duplicate NCT")
            continue
        by_nct[nct] = x
        url = "https://clinicaltrials.gov/study/" + nct
        if (x.get("venue") != "ClinicalTrials.gov" or x.get("type") != "expert"
                or (x.get("links") or {}).get("ClinicalTrials.gov") != url):
            errors.append(f"{key}: study source must match NCT")
        first, last = reg.get("first_posted"), reg.get("last_update_posted")
        try:
            if (date.fromisoformat(first) > date.fromisoformat(last)
                    or date.fromisoformat(last) > date.fromisoformat(x["verified_at"])
                    or first.replace("-", ".") != x.get("date") or str(x.get("year")) != first[:4]):
                errors.append(f"{key}: use first posting as the catalogue date")
        except (ValueError, KeyError, TypeError):
            errors.append(f"{key}: invalid posting history")
        tags = x.get("tags") or []
        obs = reg.get("study_type") == "OBSERVATIONAL"
        allocation = reg.get("allocation")
        if (reg.get("study_type") not in ("OBSERVATIONAL", "INTERVENTIONAL")
                or allocation not in ((None,) if obs else ("RANDOMIZED", "NON_RANDOMIZED", "NA"))
                or ("rct" in tags) != (allocation == "RANDOMIZED")
                or ("clinical-trial" in tags) == obs or ("observational-study" in tags) != obs):
            errors.append(f"{key}: design, allocation and tags must agree")
        ai = reg.get("ai_mention")
        if ((reg.get("scope") == "ai-described") != (ai in ("title", "description", "intervention", "outcome"))
                or ("ai-keyword" in tags) != (ai == "keywords") or reg.get("scope") not in tags):
            errors.append(f"{key}: check method description and tags")
        n = reg.get("enrollment")
        if n is not None and (not isinstance(n, dict) or type(n.get("count")) is not int
                              or n["count"] < 0 or n.get("type") not in ("ESTIMATED", "ACTUAL")):
            errors.append(f"{key}: mark enrolment actual or estimated, or use null for missing")
    for x in active:
        link = x.get("study_citation")
        key = x.get("id")
        if link is None:
            if "registered-study" in (x.get("tags") or []):
                errors.append(f"{key}: missing citation locator")
            continue
        if not isinstance(link, dict) or not isinstance(link.get("nct"), str):
            errors.append(f"{key}: malformed study citation")
            continue
        target = by_nct.get(link["nct"])
        if (not target or target["id"] not in (x.get("related_ids") or [])
                or key not in (target.get("related_ids") or [])
                or (x.get("links") or {}).get("ClinicalTrials.gov") != "https://clinicaltrials.gov/study/" + link["nct"]):
            errors.append(f"{key}: study citation requires reciprocal links to the same registration")
        links = x.get("links") or {}
        more = link.get("additional_ncts", [])
        if not isinstance(more, list) or not all(isinstance(k, str) for k in more):
            errors.append(f"{key}: invalid list of additional registrations")
            continue
        for nct in more:
            other = by_nct.get(nct)
            if (not other or nct == link["nct"] or more.count(nct) > 1
                    or "https://clinicaltrials.gov/study/" + nct not in links.values()
                    or other["id"] not in (x.get("related_ids") or [])
                    or key not in (other.get("related_ids") or [])):
                errors.append(f"{key}: additional study requires a distinct reciprocal registration")
        if (not x.get("pmid") or not x.get("doi") or not links.get("DOI")
                or links.get("PubMed") != f"https://pubmed.ncbi.nlm.nih.gov/{x.get('pmid')}/"
                or not link.get("evidence_url") or link.get("evidence_url") not in links.values()):
            errors.append(f"{key}: give the paper and a source for the NCT")
        if link.get("location") in ("abstract", "trial-registration"):
            if link.get("evidence_url") != links.get("PubMed"):
                errors.append(f"{key}: cite the PubMed record for its abstract or registration field")
        elif link.get("location") == "publisher-methods":
            if not re.fullmatch(r"https://www\.sciencedirect\.com/science/article/pii/[A-Za-z0-9]+", str(link.get("evidence_url"))):
                errors.append(f"{key}: expected the publisher article containing the identifier")
        elif not re.fullmatch(r"https://pmc\.ncbi\.nlm\.nih\.gov/articles/PMC[0-9]+/", str(link.get("evidence_url"))):
            errors.append(f"{key}: full text locator requires the article")
        if ((link.get("role") == "plan") != ("protocol" in (x.get("tags") or []))
                or (link.get("role") == "plan") != (x.get("document_type") == "Study protocol")):
            errors.append(f"{key}: keep protocols separate from analyses")


def validate_source_status(item: dict, errors: list[str]) -> None:
    """Keep a study plan distinct from results and an early release from an issue."""
    label = item.get("id", "?")
    doi = publication_doi(item)
    tags = item.get("tags") or []
    links = item.get("links") or {}
    if not isinstance(links, dict) or not isinstance(tags, list):
        return  # Type errors are reported against the schema.
    protocol = item.get("publication_stage") == "preregistration"
    if protocol != ("preregistration" in tags):
        errors.append(f"{label}: registration stage and tag must agree")
    if protocol:
        if (item.get("venue") != "OSF Registries" or not re.fullmatch(r"10[.]17605/osf[.]io/[a-z0-9]+", doi)
                or links.get("DataCite") != f"https://api.datacite.org/dois/{doi}"
                or f"https://doi.org/{doi}" not in links.values()):
            errors.append(f"{label}: check the OSF registration DOI and DataCite record")
        parent = item.get("registration_parent")
        if not isinstance(parent, str) or parent not in links.values() or (
                parent.rstrip("/").rsplit("/", 1)[-1] == doi.rsplit("/", 1)[-1]):
            errors.append(f"{label}: link to the distinct parent project")
        if (str(item.get("registered_at", ""))[:4] != str(item.get("year"))
                or not item.get("registration_license") or not item.get("authors")):
            errors.append(f"{label}: verify registration year, license label and creators")
    if item.get("verification_scope") == "doi-conflict" and (doi or not item.get("pmid")):
        errors.append(f"{label}: locate this conflict by PMID and leave the primary DOI unresolved")
    if item.get("online_first") and str(item["online_first"])[:4] > str(item.get("year")):
        errors.append(f"{label}: check the online-first and issue dates")


def paper_archive_ids(item: dict, errors: list[str]) -> set[tuple[str, str]]:
    """Read primary IDs from fields and labelled article links, including legacy entries."""
    tags = item.get("tags") or []
    if (item.get("type") not in {"resource", "survey"} or not isinstance(tags, list)
            or "course" in tags or "model" in tags):
        return set()
    found = set()
    for key, pattern in (("pmid", r"[1-9][0-9]*"), ("pmcid", r"PMC[1-9][0-9]*")):
        if key not in item:
            continue
        value = item[key]
        if not isinstance(value, str) or not re.fullmatch(pattern, value):
            errors.append(f"{item.get('id')}: invalid {key.upper()} {value!r}")
        else:
            found.add((key, value))
    links = item.get("links") or {}
    for label, url in links.items() if isinstance(links, dict) else ():
        if not isinstance(url, str):
            continue
        try:
            link = urlsplit(url)
        except ValueError:
            continue
        path = unquote(link.path).rstrip("/")
        label = str(label).casefold()
        if label == "pubmed" and link.hostname == "pubmed.ncbi.nlm.nih.gov":
            if match := re.fullmatch(r"/([1-9][0-9]*)", path):
                found.add(("pmid", match[1]))
        elif label in {"pmc", "全文", "pmc全文", "pubmed central"}:
            # Exclude links to a correction, commentary, author profile or search result.
            if link.hostname in {"pmc.ncbi.nlm.nih.gov", "www.ncbi.nlm.nih.gov"}:
                match = re.fullmatch(r"/(?:pmc/)?articles/(PMC[1-9][0-9]*)", path)
            elif link.hostname == "europepmc.org":
                match = re.fullmatch(r"/(?:articles|article/PMC)/(PMC[1-9][0-9]*)", path)
            else:
                continue
            if match:
                found.add(("pmcid", match[1]))
    for key in ("pmid", "pmcid"):
        if len({value for kind, value in found if kind == key}) > 1:
            errors.append(f"{item.get('id')}: conflicting primary {key.upper()} identifiers")
    return found


def validate_publications(items: list[dict], errors: list[str]) -> None:
    """Keep old IDs resolvable, with one public listing per primary paper identifier."""
    # An archived withdrawal remains a guard against adding the paper again under a new ID.
    check_arxiv_notices(items, errors)
    blocked = {}
    for item in items:
        if "retraction_doi" not in item:
            continue
        item_id = item.get("id")
        doi = publication_doi(item)
        notice = item["retraction_doi"]
        if (item.get("status") != "archived" or not doi or not isinstance(notice, str)
                or not re.fullmatch(r"10\.\d{4,9}/\S+", notice) or notice.casefold() == doi
                or (item.get("links") or {}).get("撤稿通知") != f"https://doi.org/{notice}"):
            errors.append(f"{item_id}: retraction requires archive status and a separate notice DOI and link")
        elif doi:
            blocked[doi] = item_id
    public = build_readme.published(items)
    by_id = {item["id"]: item for item in public if item.get("id")}
    seen = {}
    archived_ids = {}
    for item in public:
        item_id = item.get("id")
        doi = publication_doi(item)
        validate_source_status(item, errors)
        owner = item.get("same_publication_as", item_id)
        for key, value in sorted(paper_archive_ids(item, errors)):
            prior = archived_ids.setdefault((key, value), owner)
            if prior != owner:
                errors.append(f"duplicate publication {key.upper()} {value}: {prior} and {owner}")
        if doi in blocked:
            errors.append(f"{item_id}: retracted DOI {doi} already archived as {blocked[doi]}")
        if "same_person_as" in item:
            ref = item["same_person_as"]
            target = by_id.get(ref) if isinstance(ref, str) else None
            if not person_alias_matches(item, target):
                errors.append(f"{item_id}: invalid same_person_as target {ref!r}")
        if "literal_author_names" in item:
            names = item.get("literal_author_names")
            if not isinstance(names, list) or not all(n in (item.get("authors") or []) for n in names):
                errors.append(f"{item_id}: literal names must occur in the byline")
        if "registry_record" in item:
            reg = item["registry_record"]
            if (not isinstance(reg, dict) or reg.get("provider") != "Database Commons"
                    or reg.get("source") not in (item.get("links") or {}).values()
                    or reg.get("source") != "https://ngdc.cncb.ac.cn/databasecommons/database/id/" + str(reg.get("registry_id"))):
                errors.append(f"{item_id}: invalid Database Commons reference")
        if "same_dataset_as" in item:
            ref = item["same_dataset_as"]
            target = by_id.get(ref) if isinstance(ref, str) else None
            if not dataset_alias_matches(item, target):
                errors.append(f"{item_id}: invalid same_dataset_as target {ref!r}")
        if "same_publication_as" in item:
            ref = item["same_publication_as"]
            target = by_id.get(ref) if isinstance(ref, str) else None
            if (not doi or not target or "same_publication_as" in target
                    or publication_doi(target) != doi):
                errors.append(f"{item_id}: invalid same_publication_as target {ref!r}")
        elif doi:
            if doi in seen:
                errors.append(f"duplicate publication DOI {doi}: {seen[doi]} and {item_id}")
            seen[doi] = item_id


def validate_conversions(item: dict, errors: list[str]) -> None:
    """Match a converter’s declared base to an existing release for this entry."""
    sources = {r.get("repo") for r in item.get("hf_releases", [])}
    seen = set()
    for row in item.get("gguf_conversions", []):
        repo = row.get("repo", "")
        base = row.get("base_repo")
        n, aux = row.get("gguf_files"), row.get("auxiliary_files")
        if (base not in sources or repo in sources or repo in seen
                or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo)
                or not re.fullmatch(r"[0-9a-f]{40}", row.get("revision", ""))
                or row.get("variant") not in {"GGUF", "iMatrix", "Q8_0"}
                or type(n) is not int or type(aux) is not int or not 0 <= aux < n):
            errors.append(f"{item.get('id')}: invalid third-party conversion {repo!r}")
        seen.add(repo)


def validate_catalog_navigation(path: Path, markdown: str, errors: list[str]) -> None:
    """Check the links in generated topic and year indexes without network calls."""
    anchors = re.findall(r'<a name="(catalog-[^"]+)"></a>', markdown)
    links = re.findall(r"\]\(#(catalog-[^)]+)\)", markdown)
    if len(set(anchors)) != len(anchors) or Counter(anchors) != Counter(links):
        errors.append(f"{path.name}: missing, duplicated or unlinked catalog anchor")
    topics = len(re.findall(r"^## ", markdown, re.MULTILINE))
    years = len(re.findall(r"^<summary>[0-9]{4} ·", markdown, re.MULTILINE))
    if len(links) != (topics or years):
        errors.append(f"{path.name}: incomplete section index")
    if re.search(r"\[\[[A-Za-z-]+\]\]", markdown):
        errors.append(f"{path.name}: use relative Markdown links for wiki navigation")
    for target in set(re.findall(r"\]\(([a-zA-Z0-9_-]+\.md)\)", markdown)):
        if not (path.parent / target).is_file():
            errors.append(f"{path.name}: missing catalog page {target}")


def validate_generated_outputs(catalog: dict, i18n: dict, errors: list[str]) -> None:
    """Ensure every generated catalog view still matches build_readme.py."""
    buckets = build_readme.classify_items(catalog.get("items") or [])
    expected = {
        ROOT / "README.md": build_readme.build_readme(catalog, "zh"),
        ROOT / "README_EN.md": build_readme.build_readme(catalog, "en", i18n),
        ROOT / "data" / "catalog.json": json.dumps(
            build_readme.export_json(catalog), ensure_ascii=False, indent=2
        )
        + "\n",
        ROOT / "wiki" / "Topics.md": build_readme.build_topics(buckets),
        ROOT / "wiki" / "QuickFind.md": build_readme.build_quick_find(buckets),
        ROOT / "wiki" / "Coverage.md": build_readme.build_coverage(buckets, catalog.get("items") or []),
        ROOT / "wiki" / "Models.md": build_readme.build_wiki_models(buckets),
        ROOT / "wiki" / "Models_EN.md": build_readme.build_wiki_models(buckets, "en", i18n),
        ROOT / "wiki" / "Datasets.md": build_readme.build_wiki_datasets(buckets),
        ROOT / "wiki" / "Datasets_EN.md": build_readme.build_wiki_datasets(buckets, "en", i18n),
        ROOT / "wiki" / "Benchmarks.md": build_readme.build_wiki_benchmarks(buckets),
        ROOT / "wiki" / "Benchmarks_EN.md": build_readme.build_wiki_benchmarks(buckets, "en", i18n),
        ROOT / "wiki" / "People.md": build_readme.build_wiki_people(buckets),
        ROOT / "wiki" / "People_EN.md": build_readme.build_wiki_people(buckets, "en", i18n),
        ROOT / "wiki" / "Expert.md": build_readme.build_wiki_expert(buckets, catalog.get("items") or []),
        ROOT / "wiki" / "Expert_EN.md": build_readme.build_wiki_expert(buckets, catalog.get("items") or [], "en", i18n),
        ROOT / "wiki" / "News.md": build_readme.build_wiki_news(buckets),
        ROOT / "wiki" / "News_EN.md": build_readme.build_wiki_news(buckets, "en", i18n),
        ROOT / "wiki" / "Surveys.md": build_readme.build_wiki_surveys(buckets),
        ROOT / "wiki" / "Surveys_EN.md": build_readme.build_wiki_surveys(buckets, "en", i18n),
        ROOT / "wiki" / "Patents.md": build_readme.build_wiki_patents(buckets),
        ROOT / "wiki" / "Patents_EN.md": build_readme.build_wiki_patents(buckets, "en", i18n),
        ROOT / "wiki" / "Papers.md": build_readme.build_wiki_papers(buckets),
        ROOT / "wiki" / "Courses.md": build_readme.build_wiki_courses(buckets),
        ROOT / "wiki" / "Courses_EN.md": build_readme.build_wiki_courses(buckets, "en", i18n),
        ROOT / "wiki" / "ClinicalStudies.md": build_readme.study_guide(buckets),
        ROOT / "wiki" / "ClinicalStudies_EN.md": build_readme.study_guide(buckets, "en", i18n),
    }
    index = build_readme.catalog_index(buckets)
    keys = build_readme.study_paper_ids(index)
    for ext, content in zip(("ris", "bib"), build_readme.journal_bibliography(index, keys)):
        expected[ROOT / "data" / "citations" / f"registered-studies.{ext}"] = content
    for page in (ROOT / "wiki" / "QuickFind.md", ROOT / "wiki" / "Topics.md"):
        width = 0
        for number, line in enumerate(expected[page].splitlines(), 1):
            if not line.startswith("|"):
                width = 0
                continue
            cells = len(re.findall(r"(?<!\\)\|", line)) - 1
            if width and width != cells:
                errors.append(f"{page.name}:{number}: expected {width} table columns, got {cells}")
            width = cells
    for page in (ROOT / "README.md", ROOT / "README_EN.md"):
        body = expected[page]
        if body.count("<details") != body.count("</details>"):
            errors.append(f"{page.name}: unbalanced details elements")
        for name, anchor in re.findall(r"\]\(wiki/([\w-]+\.md)#(catalog-[\w-]+)\)", body):
            target = expected.get(ROOT / "wiki" / name, "")
            if f'<a name="{anchor}"></a>' not in target:
                errors.append(f"{page.name}: missing target {name}#{anchor}")

    for path in GENERATED_FILES:
        if path.parent == ROOT / "wiki":
            validate_catalog_navigation(path, expected[path], errors)
        if not path.exists():
            errors.append(f"missing generated file: {path.relative_to(ROOT)}")
        elif path.read_text(encoding="utf-8") != expected[path]:
            errors.append(
                f"stale generated file: {path.relative_to(ROOT)}; "
                "run python3 scripts/build_readme.py"
            )


def main() -> int:
    catalog = yaml.safe_load(CATALOG.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    i18n = yaml.safe_load(I18N_EN.read_text(encoding="utf-8")) or {}
    errors: list[str] = []

    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for error in sorted(validator.iter_errors(catalog), key=lambda e: list(e.path)):
        path = ".".join(str(part) for part in error.absolute_path) or "catalog"
        errors.append(f"{path}: {error.message}")

    items = catalog.get("items") or []
    ids = [item.get("id") for item in items]
    for item_id, count in Counter(ids).items():
        if count > 1:
            errors.append(f"duplicate id: {item_id} ({count} entries)")

    validate_publications(items, errors)
    validate_related_ids(items, errors)
    validate_study_references(items, errors)
    validate_courses(items, errors)
    validate_kyoto_records(items, errors)
    validate_transcriptions(items, errors)
    item_ids = set(ids)
    missing_i18n = sorted(
        item["id"] for item in items
        if item.get("status", "published") == "published" and item.get("id") not in i18n
    )
    orphan_i18n = sorted(set(i18n) - item_ids)
    if missing_i18n:
        errors.append("missing English localization: " + ", ".join(missing_i18n))
    if orphan_i18n:
        errors.append("orphan English localization: " + ", ".join(orphan_i18n))

    patents = [x for x in items if x.get("type") == "patent" and x.get("status") == "published"]
    validate_patent_links(patents, errors)
    validate_family_sources(patents, i18n, errors)
    validate_book_identifiers(items, errors)
    for field in ("venue", "patent_family_id"):
        numbers = Counter(x.get(field) for x in patents if x.get(field))
        for value, count in numbers.items():
            if count > 1:
                errors.append(f"duplicate patent {field} {value}, link related publications in one record")
    for patent in patents:
        if not build_readme.PATENT_NUMBER.fullmatch(patent.get("venue", "")):
            errors.append(f"{patent['id']}: missing or invalid patent publication number")
        if patent.get("patent_family_id"):
            if not patent.get("application_number") or not str(patent.get("date", "")).startswith(str(patent.get("year")) + "."):
                errors.append(f"{patent['id']}: check patent application number and publication date")

    for item in items:
        validate_conversions(item, errors)
        for release in item.get("hf_releases", []):
            slug = release.get("repo", "")
            base = "https://huggingface.co/" + ("datasets/" if item.get("type") == "dataset" else "")
            if not any(url.rstrip("/").casefold() == (base + slug).casefold() for url in (item.get("links") or {}).values()):
                errors.append(f"{item.get('id')}: missing Hugging Face source link for {slug}")
        if item.get("supervision_level"):
            if item.get("type") != "person" or item.get("supervision_source") not in (item.get("links") or {}).values():
                errors.append(f"{item.get('id')}: supervision evidence must reference a linked academic profile")
            if item.get("supervision_source_page") and not urlsplit(str(item.get("supervision_source"))).path.lower().endswith(".pdf"):
                errors.append(f"{item.get('id')}: supervision page numbers must reference a PDF")
        section = item.get("section")
        if section and section not in ALLOWED_SECTIONS:
            errors.append(f"{item.get('id')}: unsupported section {section!r}")
        verified = item.get("verified_at")
        if verified:
            try:
                if date.fromisoformat(str(verified)) > date.today():
                    errors.append(f"{item.get('id')}: verified_at is in the future")
            except ValueError:
                pass  # The schema reports the malformed date.

    published_dates = [
        str(item["verified_at"])
        for item in items
        if item.get("status", "published") == "published" and item.get("verified_at")
    ]
    expected_updated = max(published_dates, default=None)
    actual_updated = str((catalog.get("meta") or {}).get("updated_at") or "")
    if expected_updated and actual_updated != expected_updated:
        errors.append(
            f"meta.updated_at is {actual_updated!r}; expected latest verified_at {expected_updated!r}"
        )

    if not errors:
        validate_generated_outputs(catalog, i18n, errors)

    if errors:
        print("Catalog validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Catalog validation passed: {len(items)} items, {len(i18n)} localizations")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
