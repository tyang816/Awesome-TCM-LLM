"""The source index distinguishes a course, an offering, a plan and a notice."""
import json
import re
import unittest

import build_readme as build
from validate_catalog import validate_courses


class CourseFields(unittest.TestCase):
    def check_entry(self, *, day="2026.10.15", basis="term", form="mooc", **kwargs):
        source = "https://example.org/course"
        row = dict(id="example", type="resource", tags=["course"], year=2026, date=day,
                   links={"course": source}, course_info=dict(source=source, format=form,
                                                            date_basis=basis, **kwargs))
        errors = []
        validate_courses([row], errors)
        return errors

    def test_term_and_history_follow_calendar_order(self):
        self.assertEqual(self.check_entry(first_listed="2025-10-15", end="2027-01-03"), [])
        for note in ({"first_listed": "2026-10-16"}, {"end": "2026-10-14"}, {"day": "2025.01.20"},
                     {"day": "2026.11.31"}, {"day": None}):
            with self.subTest(note=note):
                self.assertTrue(self.check_entry(**note))

    def test_no_synthetic_calendar_days(self):
        for basis in ("cohort", "checked", "listing"):
            self.assertFalse(self.check_entry(basis=basis, day=None))
            self.assertTrue(self.check_entry(basis=basis))
        self.assertTrue(self.check_entry(basis="academic", day=None))
        self.assertFalse(self.check_entry(basis="academic", day=None, term_code="1151"))
        self.assertTrue(self.check_entry(section="B"))
        self.assertTrue(self.check_entry(basis="announced", end="2026-10-24"))

    def test_teacher_role_is_specific_to_source(self):
        for form, basis in (("series", "series-sept"), ("lecture", "speaker"),
                            ("syllabus", "team-lead"), ("mooc", "teaching")):
            self.assertFalse(self.check_entry(form=form, listed_names=["A"], name_basis=basis))
            self.assertTrue(self.check_entry(form=form, listed_names=["A"]))
            self.assertTrue(self.check_entry(form=form, name_basis=basis))
        self.assertTrue(self.check_entry(form="lecture", listed_names=["A"], name_basis="teaching"))
        self.assertTrue(self.check_entry(form="mooc", listed_names=["A"], name_basis="series-sept"))

    def test_derived_hours_and_credit_requirements(self):
        self.assertFalse(self.check_entry(parts=[24, 32], units=2, teaching_hours=56, hours_basis="sum"))
        self.assertFalse(self.check_entry(credits=9, completion_credits=8))
        for note in ({"parts": [24, 32], "units": 3, "teaching_hours": 56},
                     {"parts": [24, 32], "units": 2, "teaching_hours": 52},
                     {"teaching_hours": 56, "hours_basis": "sum"},
                     {"credits_basis": "sum"}, {"credits": 8, "completion_credits": 9}):
            with self.subTest(note=note):
                self.assertTrue(self.check_entry(**note))

    def test_references_follow_the_record(self):
        errors = []
        validate_courses([{"id": "bad", "type": "resource", "tags": ["course"],
                           "links": {"source": "https://example.org/a"},
                           "course_info": {"source": "https://example.org/b"}}], errors)
        self.assertTrue(any("missing from links" in line for line in errors))


class CourseIndex(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rows = json.loads(build.CATALOG_JSON.read_text(encoding="utf-8"))["items"]
        cls.courses = build.classify_items(rows)["course"]

    def test_each_source_has_one_row_in_each_language(self):
        sources = [(x.get("course_info") or {}).get("source") or next(iter(x["links"].values()))
                   for x in self.courses]
        sources = [x.replace("(", "%28").replace(")", "%29") for x in sources]
        for filename in ("Courses.md", "Courses_EN.md"):
            text = (build.ROOT / "wiki" / filename).read_text(encoding="utf-8")
            lines = [s for s in text.splitlines() if s.startswith("| [")]
            self.assertTrue(all(s.count("|") == 4 for s in lines))
            self.assertCountEqual(sources, re.findall(r"^\| \[[^\]]+\]\(([^)]+)\)", text, re.M))
            self.assertCountEqual(re.findall(r"#catalog-topic-(\d+)\)", text),
                                  re.findall(r'name="catalog-topic-(\d+)"', text))

    def test_both_root_indexes_link_to_the_public_guide_and_ai_section(self):
        for lang, suffix in (("zh", ""), ("en", "_EN")):
            home = (build.ROOT / ("README" + suffix + ".md")).read_text(encoding="utf-8")
            page = (build.ROOT / "wiki" / ("Courses" + suffix + ".md")).read_text(encoding="utf-8")
            self.assertIn(f"wiki/Courses{suffix}.md#catalog-topic-1", home)
            self.assertIn(build.course_guide_url(lang), page)
            self.assertIn(build.course_guide_url(lang), home)
            self.assertIn(build.COURSE_TOPICS["digital"][int(lang == "en")], page.split("## ")[1])
            self.assertIn("MedChatZH", re.search(r"^### (.+)$", home, re.M).group(1))

    def test_escape_table_separators_and_link_characters(self):
        sample = {"name": "A | B [1]", "summary_zh": "x < y | z", "year": 2025,
                  "links": {"link": "https://example.org/course(a)"}}
        line = build.course_line(sample, "zh", {})
        self.assertEqual(line.count("|"), 4)
        self.assertIn("course%28a%29", line)
        self.assertIn("&lt;", line)
        self.assertIn("&#91;", line)
