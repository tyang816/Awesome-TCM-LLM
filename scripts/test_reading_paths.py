"""Regression checks on generated views of the public catalogue."""
import json
import re
import unittest

import build_readme as build


class TopicGuides(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rows = json.loads(build.CATALOG_JSON.read_text(encoding="utf-8"))["items"]
        cls.index = {x["id"]: x for x in rows}
        cls.buckets = build.classify_items(rows)

    def test_two_language_topic_views_cover_one_partition(self):
        ids = []
        for key, _name, _label, _hint in build.PAPER_SPECS:
            expected = self.buckets[key]
            ids.extend(x["id"] for x in expected)
            for lang in ("zh", "en"):
                name = build.paper_filename(key, lang)
                root = build.ROOT / "wiki"
                index = (root / ("Papers.md" if lang == "zh" else "Papers_EN.md")).read_text(encoding="utf-8")
                self.assertIn(f"]({name})", index)
                page = (root / name).read_text(encoding="utf-8")
                self.assertEqual(len(re.findall(r"^- ", page, re.M)), len(expected), name)
                self.assertIn(build.paper_guide(key, lang), page)
                self.assertEqual(page.count("<details>"), page.count("</details>"))
                self.assertCountEqual(re.findall(r'#year-([^)]+)\)', page), re.findall(r'name="year-([^"]+)"', page))
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreater(len(ids), 2000)

    def test_task_groups_match_and_include_both_walkthroughs(self):
        counts = []
        for name, word in (("README.md", "个问题"), ("README_EN.md", "questions")):
            text = (build.ROOT / name).read_text(encoding="utf-8")
            groups = re.findall(r"<summary>.*?· (\d+) " + word + "</summary>", text)
            self.assertEqual(len(groups), len(build.TASK_AREAS))
            counts.append(groups)
            self.assertIn("/topics/medchatzh/", text)
            self.assertIn("/topics/entity-recognition/", text)
            self.assertIn("/topics/four-examinations/", text)
            self.assertIn("/topics/evaluation-units/", text)
            self.assertLess(text.index("/topics/medchatzh/"), text.index("/topics/evaluation-units/"))
            self.assertLess(text.index("/topics/medchatzh/"), text.index("/topics/four-examinations/"))
        self.assertEqual(*counts)

    def test_entity_citation_export(self):
        ris, bib = build.entity_bibliography(self.index)
        for suffix, body in (("ris", ris), ("bib", bib)):
            path = build.ROOT / f"data/citations/tcm-entity-recognition.{suffix}"
            self.assertEqual(path.read_text(encoding="utf-8"), body)
        self.assertEqual(len(build.ENTITY_READING_IDS), 12)
        self.assertEqual(ris.count("TY  - JOUR"), 12)
        self.assertEqual(ris.count("DO  - "), 11)
        self.assertIn("AN  - 2025441516", ris)
        self.assertEqual(bib.count("@article{"), 12)
        for key in build.ENTITY_READING_IDS:
            paper = self.index[key]
            self.assertIn("TI  - " + paper["paper_title"], ris)
            self.assertIn("@article{" + key + ",", bib)
        self.assertIn("{{张璐瑶} and {束建华}", bib)

    def test_missing_bylines_fail_before_publication(self):
        k = build.ENTITY_READING_IDS[0]
        with self.assertRaises(ValueError):
            build.entity_bibliography({**self.index, k: dict(self.index[k], authors=[])})

    def test_signal_guide_sources(self):
        keys = build.FOUR_EXAM_READING_IDS
        ris, bib = build.journal_bibliography(self.index, keys)
        guide = (build.ROOT / "data/research/2026-12-29-four-examinations.md").read_text(encoding="utf-8")
        self.assertEqual(len(keys), 14)
        self.assertEqual(ris.count("TY  - JOUR"), len(keys))
        self.assertEqual(bib.count("@article{"), len(keys))
        for suffix, text in (("ris", ris), ("bib", bib)):
            file = build.ROOT / f"data/citations/four-examinations.{suffix}"
            self.assertEqual(file.read_text(encoding="utf-8"), text)
        for k in keys:
            row = self.index[k]
            self.assertIn(row["links"]["DOI"], guide)
            self.assertIn("DO  - " + row["doi"], ris)
            self.assertIn("doi = {" + row["doi"] + "}", bib)
        with self.assertRaises(ValueError):
            build.journal_bibliography(self.index, keys + keys[:1])


    def test_evaluation_guide_and_file_exports(self):
        keys = build.EVALUATION_READING_IDS
        guide = (build.ROOT / "data/research/2026-12-29-evaluation-units.md").read_text(encoding="utf-8")
        self.assertEqual(len(keys), 16)
        ris, bib = build.journal_bibliography(self.index, keys)
        self.assertEqual(ris.count("TY  - JOUR"), len(keys))
        self.assertEqual(bib.count("@article{"), len(keys))
        self.assertIn("AU  - Ta Thu Thuy", ris)
        self.assertIn("{Ta Thu Thuy}", bib)
        for suffix, content in (("ris", ris), ("bib", bib)):
            path = build.ROOT / f"data/citations/evaluation-units.{suffix}"
            self.assertEqual(path.read_text(encoding="utf-8"), content)
        for key in keys:
            paper = self.index[key]
            self.assertEqual(guide.count(paper["links"]["DOI"]), 2)
            self.assertIn("DO  - " + paper["doi"], ris)
            self.assertIn("doi = {" + paper["doi"] + "}", bib)

    def test_database_source_table(self):
        guide = (build.ROOT / "data/research/2026-12-29-database-sources.md").read_text(encoding="utf-8")
        links = set(re.findall(r"https://ngdc[.]cncb[.]ac[.]cn/databasecommons/database/id/[0-9]+", guide))
        checked = {v["registry_record"]["source"] for v in self.index.values() if v.get("registry_record")}
        self.assertEqual(len(links), 18)
        self.assertTrue(links <= checked)

    def test_patent_follow_up_matches_pending_count(self):
        coverage = build.build_coverage(self.buckets)
        empty = all(t.get("patent_family_id") for t in self.buckets["patent"])
        self.assertEqual(empty, "Each listed patent has a family ID." in coverage)
