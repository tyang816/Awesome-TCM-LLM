"""Run with python scripts/test_publications.py from the repository root."""

import unittest

import build_readme
from validate_catalog import validate_publications


class PaperIdentityTests(unittest.TestCase):
    def setUp(self):
        self.paper = dict(id="main", type="survey", doi="10.1234/AbC", year=2020, tags=[])
        self.legacy = dict(id="old", type="resource", tags=[], links={
            "DOI": "https://dx.doi.org/10.1234%2Fabc?from=index#top"
        })

    def errors(self, *items):
        errors = []
        validate_publications(list(items), errors)
        return errors

    def test_conflicting_ids_across_sections(self):
        self.assertTrue(self.errors(self.legacy, self.paper))

    def test_alias_visible_in_json_only(self):
        items = [dict(self.legacy, same_publication_as="main"), self.paper]
        self.assertEqual(self.errors(*items), [])
        self.assertEqual(build_readme.classify_items(items), {"survey": [self.paper]})
        payload = {"items": [dict(x, verified_at="2026-01-01") for x in items]}
        self.assertEqual(len(build_readme.export_json(payload)["items"]), 2)

    def test_no_dangling_alias_or_chain(self):
        alias = dict(self.legacy, same_publication_as="main")
        self.assertTrue(self.errors(alias))
        self.assertTrue(self.errors(alias, dict(self.paper, status="archived")))
        self.assertTrue(self.errors(alias, dict(self.paper, doi="10.1234/other")))
        self.assertTrue(self.errors(dict(alias, same_publication_as="old")))
        chained = dict(self.legacy, id="other", same_publication_as="old")
        self.assertTrue(self.errors(self.paper, alias, chained))

    def test_unrelated_links_and_resource_types(self):
        correction = dict(self.legacy, links={"更正": "https://doi.org/10.1234/abc"})
        for other in (correction, dict(self.legacy, type="dataset"),
                      dict(self.legacy, tags=["model"]), dict(self.legacy, tags=["course"])):
            self.assertEqual(self.errors(self.paper, other), [])


if __name__ == "__main__":
    unittest.main()
