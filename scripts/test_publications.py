"""Run with python scripts/test_publications.py from the repository root."""

import unittest

import build_readme
from validate_catalog import valid_isbn, validate_book_identifiers, validate_source_status
from validate_catalog import validate_kyoto_records, validate_conversions, dataset_alias_matches, validate_publications, validate_related_ids
from validate_catalog import validate_study_references, validate_transcriptions


class RegistrationLinks(unittest.TestCase):
    def setUp(self):
        self.reg = dict(nct="NCT00000123", study_type="OBSERVATIONAL", allocation=None,
                        first_posted="2022-01-05", last_update_posted="2023-01-05",
                        enrollment={"count": 0, "type": "ACTUAL"}, ai_mention="keywords",
                        scope="digital-measurement")
        self.url = "https://clinicaltrials.gov/study/NCT00000123"
        self.record = dict(id="study", type="expert", venue="ClinicalTrials.gov", year=2022,
                           verified_at="2024-01-01", date="2022.01.05", status="published",
                           tags=["study-registry", "observational-study", "digital-measurement", "ai-keyword"],
                           links={"ClinicalTrials.gov": self.url}, clinical_registry=self.reg,
                           related_ids=["article"])
        abstract = "https://pubmed.ncbi.nlm.nih.gov/1234/"
        self.article = dict(id="article", type="resource", status="published", verified_at="2024-01-01",
                            tags=["registered-study", "protocol"], document_type="Study protocol",
                            doi="10.1234/paper", pmid="1234", related_ids=["study"],
                            study_citation=dict(nct=self.reg["nct"], role="plan",
                                                evidence_url=abstract, location="abstract"),
                            links={"DOI": "https://doi.org/10.1234/paper", "PubMed": abstract,
                                   "ClinicalTrials.gov": self.url})

    def problems(self, *items):
        errors = []
        validate_study_references(list(items), errors)
        return errors

    def test_missing_and_zero_are_distinct(self):
        self.assertFalse(self.problems(self.record, self.article))
        self.assertEqual(build_readme.study_size(self.reg, "zh"), "实际 0")
        self.assertEqual(build_readme.study_size({"enrollment": None}, "en"), "Enrolment missing")
        self.assertIn("预计", build_readme.study_size({"enrollment": {"type": "ESTIMATED", "count": 75}}, "zh"))

    def test_design_and_dates(self):
        self.assertTrue(self.problems(self.record, dict(self.record, id="other")))
        for patch in [{"allocation": "RANDOMIZED"}, {"scope": "ai-described"},
                      {"ai_mention": "title"}, {"enrollment": {"count": 10}},
                      {"enrollment": {"type": "ACTUAL", "count": -2}},
                      {"first_posted": "2022-01-06"}, {"last_update_posted": "2024-01-02"}]:
            with self.subTest(patch=patch):
                self.assertTrue(self.problems(dict(self.record, clinical_registry=dict(self.reg, **patch))))
        self.assertTrue(self.problems(dict(self.record, tags=self.record["tags"] + ["rct"])))

    def test_citations_need_source_and_reciprocal_links(self):
        self.assertTrue(self.problems(self.record, dict(self.article, related_ids=[])))
        self.assertTrue(self.problems(dict(self.record, related_ids=[]), self.article))
        for patch in [{"nct": "NCT12345678"}, {"role": "trial"}, {"location": "ethics"},
                      {"evidence_url": self.url}, {"additional_ncts": ["NCT00000123"]},
                      {"additional_ncts": ["NCT00000988"]}]:
            with self.subTest(patch=patch):
                citation = dict(self.article["study_citation"], **patch)
                self.assertTrue(self.problems(self.record, dict(self.article, study_citation=citation)))


class SourceStatus(unittest.TestCase):
    def test_registration_keeps_its_own_doi_parent_and_license(self):
        doi = "10.17605/osf.io/2hyeq"
        parent = "https://osf.io/bph3q"
        entry = dict(type="survey", tags=["survey", "preregistration"], venue="OSF Registries",
                     status="published", publication_stage="preregistration", doi=doi,
                     registration_parent=parent, authors=["Cai Rui"], year=2026,
                     registered_at="2026-04-03", registration_license="EPL-1.0",
                     links={"OSF": parent, "DOI": "https://doi.org/" + doi,
                            "DataCite": "https://api.datacite.org/dois/" + doi})
        errors = []
        validate_source_status(entry, errors)
        self.assertFalse(errors)
        for patch in [{"tags": ["survey"]}, {"registration_license": ""}, {"year": 2025},
                      {"registration_parent": "https://osf.io/2hyeq"}, {"links": {}},
                      {"doi": "10.17605/osf.io/bph3q"}]:
            with self.subTest(patch=patch):
                errors = []
                validate_source_status(dict(entry, **patch), errors)
                self.assertTrue(errors)

    def test_unresolved_doi_and_issue_year(self):
        entry = dict(type="resource", verification_scope="doi-conflict", pmid="18990336")
        errors = []
        validate_source_status(entry, errors)
        validate_source_status(dict(type="survey", online_first="2025-11-11", year=2026), errors)
        self.assertFalse(errors)
        for patch in [{"doi": "10.1234/example"}, {"pmid": ""}, {"year": 2025, "online_first": "2026-01-01"}]:
            errors = []
            validate_source_status(dict(entry, **patch), errors)
            self.assertTrue(errors)


class BibliographicIdentifiers(unittest.TestCase):
    def test_isbn10_and_isbn13(self):
        for number in ("9290611057", "0-8044-2957-X", "978-92-4-001796-2", "9789290612483"):
            with self.subTest(number=number):
                self.assertTrue(valid_isbn(number))

    def test_bad_check_digit_and_invalid_forms(self):
        for number in ("9789290612487", "9789240017961", "9290611058", "9770000000001",
                       "0000000X00", "929061105", None, 9789240017962):
            with self.subTest(number=number):
                self.assertFalse(valid_isbn(number))

    def test_citation_note_can_preserve_an_invalid_source_field(self):
        errors = []
        validate_book_identifiers([dict(id="book", paperback_isbn="9789290612483",
                                        catalogue_identifier_note="PDF lists 9789290612487")], errors)
        self.assertFalse(errors)

    def test_bad_format_identifies_the_edition(self):
        errors = []
        validate_book_identifiers([dict(id="book", isbn="9789240017962",
                                        print_isbn="9789240017978")], errors)
        self.assertEqual(len(errors), 1)
        self.assertIn("book: check print_isbn", errors[0])


class KyotoHoldingTests(unittest.TestCase):
    def setUp(self):
        base = "https://rmda.kulib.kyoto-u.ac.jp/"
        self.item = dict(id="ds-kyoto-example", status="published", library_record_id="RB00012345",
                         shelfmark="A/1", source_canvases=4, source_doi="10.82748/rb00012345",
                         doi="10.5281/zenodo.102", concept_doi="10.5281/zenodo.101", version="1.0",
                         links={"book": base + "item/rb00012345",
                                "iiif": base + "iiif/metadata_manifest/RB00012345/manifest.json",
                                "doi": "https://doi.org/10.5281/zenodo.102"})

    def check(self, *items):
        errors = []
        validate_kyoto_records(list(items), errors)
        return errors

    def test_three_distinct_identifiers(self):
        self.assertEqual(self.check(self.item), [])
        self.assertTrue(self.check(dict(self.item, concept_doi=self.item["doi"])))
        self.assertTrue(self.check(dict(self.item, source_doi=self.item["doi"])))

    def test_grouped_handlist(self):
        record = dict(id="expert-kyoto-rb00012345", status="published", links=self.item["links"],
                      holdings=[self.item], holding_ids=["RB00012345"])
        self.assertEqual(self.check(record), [])
        self.assertTrue(self.check(dict(record, holding_ids=["RB00012346"])))

    def test_repeated_concept(self):
        self.assertTrue(self.check(self.item, dict(self.item, id="ds-kyoto-another")))

    def test_manifest_and_file_counts(self):
        self.assertTrue(self.check(dict(self.item, source_canvases=0)))
        self.assertTrue(self.check(dict(self.item, listed_files=2, listed_file_names=["a.zip"])))
        links = dict(self.item["links"], iiif="https://example.org/wrong/manifest.json")
        self.assertTrue(self.check(dict(self.item, links=links)))


class PatentLinkTests(unittest.TestCase):
    def setUp(self):
        self.url = "https://patents.google.com/patent/CN12345A/zh"
        self.record = dict(id="wo", venue="WO12345A1", links={"CN": self.url},
                           patent_family_id="100", family_members=[dict(publication="CN12345A", source=self.url)])

    def check(self, *records):
        from validate_catalog import validate_patent_links
        errors = []
        validate_patent_links(list(records), errors)
        return errors

    def test_member_in_legacy_links_and_structured_fields_counts_once(self):
        self.assertFalse(self.check(self.record))
        self.assertEqual(build_readme.patent_publications(self.record), {"WO12345A1", "CN12345A"})

    def test_distinct_pdf_for_an_earlier_publication(self):
        url = "https://patentimages.storage.googleapis.com/aa/18/ff/5da21c3456a2c2/CN123456789A.pdf"
        record = dict(id="grant", venue="CN123456789B", links={"CN123456789A": url + "#page=1"})
        self.assertEqual(build_readme.patent_publications(record), {"CN123456789A", "CN123456789B"})
        self.assertFalse(self.check(record))
        self.assertTrue(self.check(record, dict(id="other", venue="CN123456789A")))
        for label, target in [
            ("CN123456789A", url.replace("18/ff/", "18/")), ("PDF", url), ("CN123456788A", url), ("CN123456789A", url + "?token"),
            ("CN123456789A", url.replace("storage.googleapis.com", "example.org")),
            ("EP1234567C0", url.replace("CN123456789A", "EP1234567C0")),
            ("CN123456789A", url.replace("789A.pdf", "789.pdf")),
        ]:
            item = dict(record, links={label: target})
            self.assertEqual(build_readme.patent_publications(item), {"CN123456789B"}, target)

    def test_series_prefix_check_letter_and_registration_markers(self):
        valid = {"BRPI0607593A2", "SG11201901540UA"}
        invalid = {"SG1120190154UA", "SG11201901540UA1", "BRPI0607593AA", "EP1234567C0"}
        links = {n: f"https://patents.google.com/patent/{n}/en" for n in valid | invalid}
        self.assertEqual(build_readme.patent_publications(dict(links=links)), valid)
        for n in valid | invalid:
            member = dict(publication=n, source=links[n])
            item = dict(self.record, links={n: links[n]}, family_members=[member])
            self.assertEqual(bool(self.check(item)), n in invalid, n)
            if n in valid:
                self.assertTrue(self.check(item, dict(id="duplicate", venue=n)), n)

    def test_family_note_without_multiple_family_ids(self):
        item = dict(self.record, name="脉象", family_note="单一效力登记", year=2025)
        for lang, phrase in (("zh", "单一效力登记"), ("en", "Registration of unitary effect")):
            page = build_readme.build_wiki_patents(
                {"patent": [item]}, lang, {"wo": {"family_note_en": "Registration of unitary effect"}})
            self.assertIn(phrase, page)

    def test_hong_kong_journal_uses_consistent_number_series(self):
        from validate_catalog import valid_member_source

        for number, app, date, issue, page in [
            ("HK40090187A", "HK42023079312.7A", "2023-11-03", "03112023", 186),
            ("HK40090187B", "HK42023079312.7A", "2024-01-05", "05012024", 496),
            ("HK40111908A", "HK62024098375.4A", "2025-01-10", "10012025", 120),
        ]:
            url = f"https://www.ipd.gov.hk/hkipjournal/{issue}/Patent_{issue}.pdf#page={page}"

            def check(pub=number, application=app, source=url, published=date, key=None):
                member = dict(publication=pub, application_number=application, source=source, date=published)
                return valid_member_source(member, {key or pub: source})

            self.assertTrue(check())
            self.assertFalse(check(pub="HK1181114B"))
            self.assertFalse(check(pub=number[:-1] + "C"))
            self.assertFalse(check(pub=number.replace("HK4", "HK5")))
            self.assertFalse(check(application="HK13108441.3A"))
            self.assertFalse(check(application=app[:-1]))
            self.assertFalse(check(application=app.replace(".", "")))
            self.assertFalse(check(application="HK5" + app[3:]))
            self.assertFalse(check(published="2025-01-11"))
            self.assertFalse(check(key="issue"))
            self.assertFalse(check(source=url.replace(".gov.hk/", ".gov.hk.example.org/")))
            self.assertFalse(check(source=url.split("#")[0]))
            for bad_page in ("0", "012", "10000", "1３", "89&x=1"):
                self.assertFalse(check(source=url.split("=")[0] + "=" + bad_page))
            self.assertFalse(check(source="https://patentimages.storage.googleapis.com/aa/18/ff/"
                                   f"5da21c3456a2c2/{number}.pdf#page=1"))

    def test_hong_kong_journal_identifies_the_publication(self):
        number = "HK1181114B"
        source = "https://www.ipd.gov.hk/hkipjournal/06012017/Patent_06012017.pdf#page=188"
        member = dict(publication=number, application_number="HK13108441.3A",
                      date="2017-01-06", source=source)

        def record(url=source, **changes):
            return dict(self.record, family_members=[dict(member, source=url, **changes)],
                        links={number: url})

        self.assertFalse(self.check(record()))
        self.assertTrue(self.check(dict(record(), links={"journal": source})))
        for wrong in ("2017-06-01", "2017-02-31", "20170106", None):
            self.assertTrue(self.check(record(date=wrong)))
        for wrong in ("CN13108441.3A", "", None):
            self.assertTrue(self.check(record(application_number=wrong)))
        for url in (source.split("#")[0], source.replace("188", "0"),
                    source.replace("www.ipd.gov.hk", "example.org"),
                    source.replace("Patent_06012017", "Patent_01062017")):
            self.assertTrue(self.check(record(url)), url)

    def test_hong_kong_pdf_matches_published_number_and_cover(self):
        number = "HK1181120B"
        url = "https://patentimages.storage.googleapis.com/bf/3f/20/e92282aa417904/HK1181120B.pdf#page=1"

        def record(source):
            member = dict(publication=number, application_number="HK13108498.5A",
                          date="2015-12-18", source=source)
            return dict(self.record, links={number: source}, family_members=[member])

        self.assertFalse(self.check(record(url)))
        self.assertTrue(self.check(record(url), dict(id="same", venue=number)))
        for wrong in (url.replace("HK1181120B", "HK1181120A1"), url.replace("#page=1", "#page=2"),
                      url.split("#")[0], url.replace("patentimages.storage.googleapis.com", "example.org")):
            self.assertTrue(self.check(record(wrong)), wrong)

    def test_member_reference_must_be_a_publication_page(self):
        for url in (self.url + "/unrelated", self.url.replace("CN12345A", "CN12346A")):
            wrong = dict(publication="CN12345A", source=url)
            self.assertTrue(self.check(dict(self.record, links={"CN": url}, family_members=[wrong])))

    def test_member_must_not_reappear_as_a_primary_publication(self):
        self.assertTrue(self.check(self.record, dict(id="cn", venue="CN12345A")))

    def test_japanese_republication_and_wo_have_distinct_numbers(self):
        links = {n: "https://patents.google.com/patent/" + n + "/ja"
                 for n in ("JPWO2023210217A1", "WO2023210217A1")}
        item = dict(id="jp", venue="JP7807836B2", links=links)
        self.assertEqual(build_readme.patent_publications(item), set(links) | {"JP7807836B2"})
        self.assertTrue(self.check(item, dict(id="dup", venue="JPWO2023210217A1")))

    def test_bilingual_patent_search_by_application_and_publication(self):
        item = dict(self.record, name="舌图", year=2022, application_number="PCT/XX2021/0001")
        original = item["links"].copy()
        for lang in ("zh", "en"):
            page = build_readme.build_wiki_patents(
                {"patent": [item]}, lang, {"wo": {"name_en": "Tongue imaging"}})
            for token in ("PCT/XX2021/0001", "CN12345A", "WO12345A1",
                          "Tongue imaging" if lang == "en" else "舌图"):
                self.assertIn(token, page)
        self.assertEqual(item["links"], original)

    def test_incorrect_link_or_unknown_family(self):
        self.assertTrue(self.check(dict(self.record, patent_family_id=None)))
        self.assertTrue(self.check(dict(self.record, links={})))
        self.assertTrue(self.check(dict(self.record, family_members=self.record["family_members"] * 2)))


class TranscriptionIndexTests(unittest.TestCase):
    def test_revision_stays_with_edition_and_page_counts_are_distinct(self):
        change = dict(version="0.2.1", date="2026-12-18", doi="10.5281/zenodo.5", corrections=0)
        item = dict(id="a", name="Book", type="dataset", version="0.2.0", verified_at="2026-12-18",
                    doi="10.5281/zenodo.4", concept_doi="10.5281/zenodo.3", edition_updates=[change],
                    links={"修订本 0.2.1": "https://doi.org/10.5281/zenodo.5"}, source_canvases=7,
                    transcription_pdf_pages=12, transcription_topic="细分", transcription_group="针灸与图解")

        def problems(*rows):
            errors = []
            validate_transcriptions(list(rows), errors)
            return errors

        self.assertEqual(problems(item), [])
        english = build_readme.build_wiki_datasets({"dataset": [item]}, "en")
        self.assertEqual(english.count("**Book**"), 1)
        self.assertIn("v0.2.0 → v0.2.1 · 7 images · Transcription PDF, 12 pages", english)
        self.assertIn("[Revision 0.2.1]", english)
        self.assertIn("Acupuncture and diagrams", english)
        self.assertTrue(problems(item, dict(id="other", type="dataset", doi=change["doi"])))
        for patch in ({"links": {}}, {"transcription_group": "typo"}, {"transcription_pdf_pages": True}):
            self.assertTrue(problems(dict(item, **patch)))
        for patch in ({"version": "0.1.0"}, {"date": "2026-12-19"}, {"date": "not a date"},
                      {"doi": item["concept_doi"]}, {"corrections": -1}):
            self.assertTrue(problems(dict(item, edition_updates=[dict(change, **patch)])))

    def test_each_edition_once_with_stable_navigation(self):
        entry = dict(id="one", type="dataset", name="Book", links={"DOI": "https://doi.org/10.1234/book"},
                     transcription_topic="医案与叙事", version="0.3.1", source_canvases=12)
        other = dict(id="two", type="dataset", name="Other", links={}, transcription_topic="unknown")
        for lang, count in (("zh", "12 幅"), ("en", "12 images")):
            page = build_readme.build_wiki_datasets({"dataset": [entry, other]}, lang)
            self.assertEqual(page.count("10.1234/book"), 1)
            self.assertIn("Other", page)
            self.assertIn("v0.3.1 · " + count, page)
            self.assertIn("](#texts-1)", page)
            self.assertIn('<a name="texts-1"></a>', page)
            self.assertNotIn("#texts-2", page)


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

    def test_primary_ids_without_a_doi(self):
        original = dict(self.paper, pmid="1234", pmcid="PMC5321")
        for label, url, kind in (
            ("PubMed", "https://pubmed.ncbi.nlm.nih.gov/1234/?lang=en", "PMID"),
            ("PMC", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5321/", "PMCID"),
            ("全文", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5321/#abstract", "PMCID"),
            ("PMC", "https://europepmc.org/article/PMC/PMC5321", "PMCID"),
            ("PMC全文", "https://europepmc.org/articles/PMC5321", "PMCID"),
        ):
            with self.subTest(url=url):
                other = dict(self.legacy, year=2021, links={label: url})
                self.assertIn("duplicate publication " + kind, " ".join(self.errors(other, original)))
        for key, value in (("pmid", "PMC5321"), ("pmcid", "1234"), ("pmid", "012")):
            self.assertTrue(self.errors(dict(self.paper, **{key: value})))

    def test_link_disagreement_and_distinct_supporting_records(self):
        record = "https://pubmed.ncbi.nlm.nih.gov/4321/"
        text = "https://pmc.ncbi.nlm.nih.gov/articles/PMC1234/"
        paper = dict(self.paper, pmid="4321", pmcid="PMC1234")
        for key, value in (("pmid", "4322"), ("pmcid", "PMC1235")):
            other = dict(paper, links={"PubMed": record, "PMC": text}, **{key: value})
            self.assertIn("conflicting primary", " ".join(self.errors(other)))
        related = dict(self.legacy, pmid="1234", pmcid="PMC4321", links={
            "更正题录": record, "配套论文": text, "PubMed": "https://pubmed.ncbi.nlm.nih.gov/?term=4321",
            "全文": "https://example.org/articles/PMC1234/"
        })
        self.assertEqual(self.errors(paper, related), [])
        self.assertEqual(self.errors(paper, dict(self.legacy, same_publication_as="main", pmid="4321")), [])
        for patch in ({"type": "dataset"}, {"tags": ["course"]}, {"tags": ["model"]}):
            self.assertEqual(self.errors(paper, dict(self.legacy, links={"PubMed": record}, **patch)), [])

    def test_arxiv_duplicate_preserves_the_surviving_work(self):
        notice = dict(arxiv_id="2512.01198", notice="https://arxiv.org/abs/2512.01198",
                      replaced_by="2511.23059")
        record = dict(self.paper, withdrawn_duplicate=notice,
                      links={"论文": "https://arxiv.org/abs/2511.23059v2"})
        self.assertEqual(self.errors(record), [])
        for url in ["https://arxiv.org/pdf/2512.01198v1.pdf#page=1",
                    "https://doi.org/10.48550/arXiv.2512.01198"]:
            self.assertTrue(self.errors(record, dict(self.legacy, links={"论文": url})))
        self.assertTrue(self.errors(dict(record, links={"论文": notice["notice"]})))

    def test_arxiv_withdrawal_is_not_a_model_recommendation(self):
        record = dict(self.legacy, arxiv_status="withdrawn", tags=["withdrawn", "history"],
                      links={"撤回说明": "https://arxiv.org/abs/2501.02471"})
        self.assertEqual(self.errors(record), [])
        self.assertTrue(self.errors(dict(record, tags=["model"])))
        self.assertEqual(build_readme.classify_items([record]), {"history": [record]})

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

    def test_retracted_item_not_listed_or_reimported(self):
        withdrawn = dict(self.paper, status="archived", retraction_doi="10.1234/notice",
                         links={"撤稿通知": "https://doi.org/10.1234/notice"}, verified_at="2026-01-01")
        self.assertEqual(self.errors(withdrawn), [])
        self.assertEqual(build_readme.classify_items([withdrawn]), {})
        self.assertEqual(build_readme.export_json({"items": [withdrawn]})["items"], [])
        self.assertTrue(self.errors(self.legacy, withdrawn))
        self.assertTrue(self.errors(dict(withdrawn, status="published")))
        self.assertTrue(self.errors(dict(withdrawn, links={})))
        self.assertTrue(self.errors(dict(withdrawn, retraction_doi="10.1234/abc",
                                         links={"撤稿通知": "https://doi.org/10.1234/abc"})))

    def test_unrelated_links_and_resource_types(self):
        correction = dict(self.legacy, links={"更正": "https://doi.org/10.1234/abc"})
        for other in (correction, dict(self.legacy, type="dataset"),
                      dict(self.legacy, tags=["model"]), dict(self.legacy, tags=["course"])):
            self.assertEqual(self.errors(self.paper, other), [])



class InstitutionTests(unittest.TestCase):
    def test_research_institute_and_japanese_university_regions(self):
        for name, region in [("韩国韩医学研究院", "韩国"), ("富山大学和漢医薬学総合研究所", "日本"),
                             ("澳门科技大学中医药学院", "澳门"), ("東海大学医学部", "日本")]:
            self.assertEqual(build_readme._region_of([name], ""), region)


class DatasetReviewTests(unittest.TestCase):
    def test_relation_guide_links_both_versioned_deposits(self):
        from pathlib import Path
        import json
        root = Path(__file__).resolve().parents[1]
        path = "data/research/2026-12-27-evidence-corpora.md"
        records = json.loads((root / "data/catalog.json").read_text(encoding="utf-8"))["items"]
        guide = (root / path).read_text(encoding="utf-8")
        datasets = [x for x in records if x["id"] in {"ds-tf-disease-corpus", "ds-kiom-mhdr"}]
        self.assertEqual(len(datasets), 2)
        for filename in ("README.md", "README_EN.md"):
            page = (root / filename).read_text(encoding="utf-8")
            self.assertLess(page.index("MedChatZH: A tuning"), page.index(path))
            for data in datasets:
                self.assertIn(data["links"]["版本 DOI"], page)
                self.assertIn(data["links"]["版本 DOI"], guide)
                for field in ("abstracts", "key_sentences", "relations"):
                    self.assertIn(format(data["annotation_counts"][field], ","), guide)
        self.assertNotIn("arnetminer.org", guide)

    def test_access_uncertainty_remains_visible_when_all_fields_are_present(self):
        row = dict(id="p", name="Study A", links={"DOI": "https://doi.org/10.1000/example"},
                   access="paper-only", license_note="Check database", access_checked_at="2026-12-27")
        result = "\n".join(build_readme.dataset_review_queue([
            row, dict(row, id="r", name="Archive B", access="check-provider"),
            dict(row, id="a", name="Duplicate", same_dataset_as="p")]))
        self.assertIn("Find a current data source · 1", result)
        self.assertIn("Check with the provider · 1", result)
        self.assertIn("https://doi.org/10.1000/example", result)
        self.assertIn("2026-12-27", result)
        self.assertNotIn("Duplicate", result)

    def test_missing_fields_count_distinct_records_and_preserve_source(self):
        entry = dict(id="a", name="A | B", links={"数据集": "https://example.org/a"})
        queue = build_readme.dataset_review_queue([
            entry, dict(entry, id="b", access="restricted"),
            dict(entry, id="c", license_note="Unknown"),
            dict(entry, id="d", same_dataset_as="a"),
            dict(entry, id="e", status="archived"),
            dict(entry, id="f", access="open", license_note="Check terms"),
        ])
        page = "\n".join(queue)
        self.assertIn("共 3 项", page)
        self.assertEqual(page.count("<details>"), 3)
        self.assertEqual(page.count("[A ／ B](<https://example.org/a>)"), 3)
        self.assertEqual(page.count("`a`"), 1)
        for key in "def":
            self.assertNotIn(f"`{key}`", page)


class PersonIdentityTests(unittest.TestCase):
    def setUp(self):
        source = "https://institution.example/appointments"
        self.person = dict(id="academic", type="person", name="Example Person", orgs=["University"],
                           links={"profile": source}, status="published")
        self.role = dict(self.person, id="industry", orgs=["Company"], identity_source=source,
                         identity_checked_at="2026-12-29", same_person_as="academic")

    def test_preserve_roles_and_count_the_person_once(self):
        rows = [self.person, self.role]
        errors = []
        validate_publications(rows, errors)
        self.assertEqual(errors, [])
        self.assertEqual(len(build_readme.published(rows)), 2)
        self.assertEqual(build_readme.classify_items(rows)["person"], [self.person])

    def test_a_name_alone_is_not_an_identity_match(self):
        for patch in ({"name": "Other Person"}, {"links": {}}, {"type": "dataset"},
                      {"identity_checked_at": "unknown"}, {"identity_source": None},
                      {"same_person_as": "industry"}, {"same_person_as": "missing"}):
            errors = []
            validate_publications([self.person, dict(self.role, **patch)], errors)
            self.assertTrue(any("invalid same_person_as" in e for e in errors), patch)

    def test_reject_chains_and_unverified_destinations(self):
        for patch in ({"status": "archived"}, {"same_person_as": "industry"}, {"links": {}}):
            errors = []
            validate_publications([dict(self.person, **patch), self.role], errors)
            self.assertTrue(any("invalid same_person_as" in e for e in errors), patch)
        errors = []
        validate_related_ids([self.person, self.role, dict(id="paper", status="published",
                                                        related_ids=["industry"])], errors)
        self.assertTrue(any("invalid related record" in e for e in errors))


class DatasetIdentityTests(unittest.TestCase):
    def test_archive_alias_needs_the_exact_record_and_the_repository(self):
        doi = "10.5281/zenodo.4567"
        source = "https://zenodo.org/records/4567"
        repo = "https://huggingface.co/datasets/example/formulas"
        common = dict(type="dataset", archive_doi=doi,
                      links={"repo": repo, "record": source, "doi": "https://doi.org/" + doi})
        target = dict(common, id="dataset", alternate_names=["Other name"])
        proof = dict(repository=repo, source=source, review_note="Both names occur in the deposit")
        alias = dict(common, id="alias", name="Other name", archive_match=proof)
        self.assertTrue(dataset_alias_matches(alias, target))
        for change in [dict(archive_doi="10.5281/zenodo.4568"), dict(alternate_names=[]),
                       dict(links={"repo": repo, "record": source})]:
            self.assertFalse(dataset_alias_matches(alias, {**target, **change}))
        for change in [dict(review_note=" "), dict(source=source+"0"), dict(repository=repo+"2")]:
            bad = dict(alias, archive_match={**proof, **change})
            self.assertFalse(dataset_alias_matches(bad, target))

    def test_same_split_needs_two_sources_and_review(self):
        split = dict(train=55, validation=5, test=6)
        a, b = "https://example.org/a", "https://example.org/b"
        first = dict(id="first", type="dataset", links={"source": a}, image_split=split)
        other = dict(first, id="other", links={"source": b}, same_dataset_as="first")
        self.assertFalse(dataset_alias_matches(other, first))
        other["dataset_match"] = dict(source=b, target_source=a, review_note="Two project pages compared")
        self.assertTrue(dataset_alias_matches(other, first))
        self.assertFalse(dataset_alias_matches(other, dict(first, image_split=dict(split, test=7))))
        self.assertFalse(dataset_alias_matches(other, dict(first, links={"source": b})))
        self.assertFalse(dataset_alias_matches(other, dict(first, concept_doi="10.1/other")))

    def test_identical_figshare_release_needs_links_and_manual_review(self):
        concept = "10.6084/m9.figshare.123456"
        doi = concept + ".v4"
        first = dict(id="main", type="dataset", concept_doi=concept, doi=doi,
                     links={"version": "https://doi.org/" + doi})
        other = dict(first, id="alias", same_dataset_as="main",
                     release_match=dict(doi=doi, review_note="Publication links to this deposit"))
        self.assertTrue(dataset_alias_matches(other, first))
        self.assertFalse(dataset_alias_matches(dict(other, links={}), first))
        self.assertFalse(dataset_alias_matches(other, dict(first, doi=concept + ".v3")))
        self.assertFalse(dataset_alias_matches(other, dict(first, concept_doi=doi)))
        self.assertFalse(dataset_alias_matches(dict(other, release_match={"doi": doi}), first))
        self.assertFalse(dataset_alias_matches(dict(other, release_match=None), first))

    def test_ieee_alias_requires_both_identifiers_and_the_same_reviewed_deposit(self):
        url = "https://ieee-dataport.org/documents/test-set"
        a, b = "10.21227/abcd-test", "10.21227/test-1234"
        common = dict(type="dataset", deposit_title="Examples", date="2020.01.02",
                      venue="IEEE DataPort", deposit_creators=["Example"])
        target = dict(common, id="first", doi=b, links={"registry": url, "DOI": "https://doi.org/" + b})
        proof = dict(source_doi=a, target_doi=b, url=url, review_note="Checked registry descriptions")
        other = dict(common, id="second", doi=a, same_dataset_as="first", registry_match=proof,
                     links={"registry": url, "DOI": "https://doi.org/" + a})
        self.assertTrue(dataset_alias_matches(other, target))
        for change in (dict(doi=a), dict(date="2021.02.03"), dict(links={}), dict(deposit_title="Changed"),
                       dict(deposit_creators=["Unknown"]), dict(same_dataset_as="third")):
            self.assertFalse(dataset_alias_matches(other, dict(target, **change)))
        for change in (dict(url="https://example.com"), dict(review_note=" "), dict(target_doi=a)):
            self.assertFalse(dataset_alias_matches(dict(other, registry_match=dict(proof, **change)), target))

    def test_registry_alias_needs_distinct_releases(self):
        first = dict(id="main", type="dataset", concept_doi="10.1/repo", doi="10.1/v1")
        other = dict(first, id="alias", same_dataset_as="main", doi="10.1/v2")
        self.assertTrue(dataset_alias_matches(other, first))
        self.assertFalse(dataset_alias_matches(other, dict(first, doi=other["doi"])))


class QuickFindTests(unittest.TestCase):
    def test_weight_choices_keep_short_version_labels_and_original_links(self):
        release = dict(repo="org/project-model-name", listing="weights", short_label="V3 · 4bit")
        model = dict(name="Project", year=2026, links={}, hf_releases=[release])
        line = "\n".join(build_readme.quick_table([model], 0))
        self.assertIn("[V3 · 4bit](<https://huggingface.co/org/project-model-name>)", line)


    def test_restriction_survives_licence_label(self):
        entry = dict(type="dataset", name="Example", access="restricted",
                     declared_licenses=["cc-by-nc-4.0"], listed_files=1)
        line = build_readme.format_dataset_line(entry, "zh")
        self.assertIn("访问受限", line)
        self.assertIn("CC BY-NC 4.0", line)
        self.assertIn("列出 1 个文件", line)
        self.assertIn("1 file listed", build_readme.access_label(entry, "en"))
        self.assertEqual(build_readme.access_label({}, "zh"), "")


    def test_quick_lists_do_not_count_archives_or_aliases(self):
        paper = dict(id="p", type="resource", year=2026, name="A | B", tags=["paper"],
                     links={"代码":"https://example.org/src", "更正":"https://doi.org/10.1000/erratum"})
        items = [paper, dict(paper, id="old", same_publication_as="p"),
                 dict(paper, id="withdrawn", status="archived")]
        groups = build_readme.quick_sets(build_readme.classify_items(items))
        self.assertEqual(groups, [[], [paper], [], [paper]])
        table = build_readme.quick_table(groups[1], 1)
        self.assertIn(r"A \| B", table[2])
        self.assertEqual(table[2].count("https://example.org/src"), 1)

    def test_training_variants_visible_without_extra_models(self):
        model = dict(id="group", type="resource", name="Example", year=2026, tags=["model"],
                     links={"模型": "https://huggingface.co/test/main",
                            "4B-SFT": "https://huggingface.co/test/sft"})
        groups = build_readme.quick_sets(build_readme.classify_items([model]))
        self.assertEqual(len(groups[0]), 1)
        self.assertIn("4B-SFT", build_readme.quick_table(groups[0], 0)[2])
        self.assertIn("4B-SFT", build_readme.compact_model_links(model, "en"))

    def test_ccl_reports_match_the_published_b_scores_and_access_link(self):
        import json
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        rows = json.loads((root / "data/catalog.json").read_text(encoding="utf-8"))["items"]
        records = {x["id"]: x for x in rows}
        task = records["tcm-tbosd"]
        data = records["ds-tcm-tbosd"]
        self.assertEqual(data["access"], "restricted")
        self.assertEqual(sum(data["splits"].values()), data["record_count"])
        path = "data/research/2026-12-27-ccl-and-patents.md"
        table = (root / path).read_text(encoding="utf-8").split("## 2.", 1)[0]
        reports = [x for x in rows if x.get("evaluation", {}).get("benchmark") == task["id"]]
        self.assertEqual(len(reports), 4)
        for report in reports:
            result = report["evaluation"]
            self.assertEqual(result["split"], "B")
            self.assertEqual(result["source"], task["links"]["PDF"])
            self.assertIn(report["id"], task["related_ids"])
            entries = [s for s in table.splitlines() if report["links"]["论文"] in s and s.startswith("|")]
            self.assertEqual(len(entries), 1)
            self.assertIn(result["team_label"], entries[0])
            cells = [s.strip() for s in entries[0].strip("|").split("|")]
            self.assertEqual(cells[-3:], [result[k] for k in ("task1", "task2", "overall")])
        for filename in ("README.md", "README_EN.md"):
            page = (root / filename).read_text(encoding="utf-8")
            row, = [s for s in page.splitlines() if path in s]
            self.assertIn(data["links"]["申请说明"], row)
            self.assertIn(task["links"]["论文"], row)
            self.assertIn("/items/tcm-tbosd/", row)
            self.assertLess(page.index("MedChatZH"), page.index(row))

    def test_model_directory_guide(self):
        from pathlib import Path
        import re
        root = Path(__file__).resolve().parents[1]
        path = "data/research/2026-12-27-model-files.md"
        zh, en = (root / path).read_text(encoding="utf-8").split("## English")
        def revisions(body):
            return re.findall(r"https://huggingface[.]co/(?:datasets/)?[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/tree/[0-9a-f]{40}", body)
        self.assertEqual(revisions(zh), revisions(en))
        self.assertEqual(len(revisions(zh)), 60)
        self.assertEqual(len(set(revisions(zh))), 60)
        for name, term in (("README.md", "非商业研究"), ("README_EN.md", "non-commercial research")):
            self.assertIn(path, (root / name).read_text(encoding="utf-8"))
            self.assertIn(term, zh if name == "README.md" else en)

    def test_patent_guide_groups_publications_and_keeps_application_ids(self):
        import json
        import re
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        entries = json.loads((root / "data/catalog.json").read_text(encoding="utf-8"))["items"]
        records = {x.get("venue"): x for x in entries if x["type"] == "patent"}
        guide = "data/research/2026-12-27-patent-families.md"
        sections = (root / guide).read_text(encoding="utf-8").split("## English\n")
        self.assertEqual(len(sections), 2)
        seen = []
        for section in sections:
            families = []
            for line in section.splitlines():
                if not line.startswith("| "):
                    continue
                numbers = re.findall(r"\[([A-Z]{2}\d+[AB]\d?)\]\(", line)
                if not numbers:
                    continue
                row = records[numbers[0]]
                self.assertEqual(numbers[1:], [m["publication"] for m in row.get("family_members", [])])
                for number in numbers:
                    self.assertIn("/patent/" + number + "/", line)
                families.append(row["patent_family_id"])
            self.assertEqual(len(families), 17)
            self.assertEqual(len(set(families)), 17)
            seen.append(families)
        self.assertEqual(seen[0], seen[1])
        pulse = records["CN104224138A"]
        self.assertEqual(pulse["application_number"], pulse["family_members"][0]["application_number"])
        pct = records["WO2026124215A1"]
        self.assertNotEqual(pct["application_number"], pct["family_members"][0]["application_number"])
        self.assertEqual(pct["family_members"][0]["publication"], "CN122201701A")
        for name in ("README.md", "README_EN.md"):
            text = (root / name).read_text(encoding="utf-8")
            self.assertLess(text.index("2026-12-27-medchatzh.md"), text.index(guide))

    def test_acupuncture_guide_tracks_both_languages_and_deposits(self):
        import json
        import re
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        records = json.loads((root / "data/catalog.json").read_text(encoding="utf-8"))["items"]
        items = {row["id"]: row for row in records}
        doc = "data/research/2026-12-27-acupuncture.md"
        sections = (root / doc).read_text(encoding="utf-8").split("## English\n")
        self.assertEqual(len(sections), 2)
        links = []
        keys = [
            ("ds-tcmacueval-091", "版本 DOI"),
            ("ds-acupuncture-uc-llm-eval", "DOI"),
            ("ds-cs-a-acupoint-corpus", "DOI"),
            ("ds-acusim", "Dryad"),
            ("ds-dchchang-acupoint", "版本目录"),
            ("ds-acu361", "版本 DOI"),
            ("ds-japan-acupuncture-model-1681", "DOI"),
            ("ds-acupuncture-skill-video-tables", "DOI"),
            ("ds-pc4-perfusion", "DOI"),
            ("ds-pate-acupuncture-expectations", "DOI"),
            ("ds-neck-pain-connectivity-supplement", "DOI"),
            ("ds-acupoint-evidence-audit", "DOI"),
        ]
        for part, page, anchor in zip(sections, ("README.md", "README_EN.md"), ("", "#english")):
            readme = (root / page).read_text(encoding="utf-8")
            self.assertIn(f"]({doc}{anchor})", readme)
            self.assertLess(readme.index("medchatzh.bib"), readme.index(doc))
            rows = [s for s in part.splitlines() if s.startswith("|")][2:]
            self.assertEqual(len(rows), 12)
            for line, (key, label) in zip(rows, keys):
                self.assertIn(items[key]["links"][label], line)
            links.append(set(re.findall(r"\]\((https://[^)]+)\)", part)))
            self.assertIn("86.05%", part)
            self.assertIn("CC BY-NC 1.0", part)
        self.assertEqual(links[0], links[1])
        collection = items["ds-cs-a-acupoint-corpus"]
        parts = [url for url in collection["links"].values() if re.search(r"figshare\.\d+\.v1$", url)]
        self.assertEqual(len(set(parts)), 7)
        self.assertTrue(set(parts) <= links[0])
        for key in ("repo-rt-demt", "repo-cs-a-corpus"):
            entry = items[key]
            self.assertIn(entry["links"]["项目"] + "/tree/" + entry["repository_revision"], links[0])

    def test_tongue_data_guide_matches_both_indexes_and_catalogue(self):
        import json
        import re
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        rows = json.loads((root / "data/catalog.json").read_text(encoding="utf-8"))["items"]
        by_id = {x["id"]: x for x in rows}
        path = "data/research/2026-12-27-tongue.md"
        parts = (root / path).read_text(encoding="utf-8").split("## English\n")
        self.assertEqual(len(parts), 2)
        targets = []
        for page, section, anchor in zip(["README.md", "README_EN.md"], parts, ["", "#english"]):
            text = (root / page).read_text(encoding="utf-8")
            self.assertIn(f"]({path}{anchor})", text)
            self.assertLess(text.index("medchatzh.bib"), text.index(path))
            table = next(block for block in section.split("\n\n") if block.startswith("|"))
            entries = table.strip().splitlines()[2:]
            self.assertEqual(len(entries), 13)
            targets.append(set(re.findall(r"\]\((https://[^)]+)\)", section)))
            for line, key in zip(entries, [
                "sciencedb-tongue-1194", "tcm-tongue", "sciencedb-tongue-stain",
                "tongueimage-complex", "tongue-segmentation-ml-zenodo", "freqyolo-tongue-coating",
                "tcm-yolo-clinical", "ftongue-4-faisalabad", "tongue-t2dm-mendeley",
                "dmt-t2net", "constitution-tap-measures", "tongue-fld", "geriatric-tongue-shanghai",
            ]):
                self.assertTrue(any(url in line for url in by_id["ds-" + key]["links"].values()), key)
            self.assertIn("| xinfeitu | xinfeiao |", section)
            self.assertIn("| xinfeiao | xinfeitu |", section)
            self.assertIn("CC BY-NC-ND 4.0", section)
        self.assertEqual(targets[0], targets[1])


    def test_paper_versions_and_linked_code(self):
        import json
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        records = json.loads((root / "data/catalog.json").read_text(encoding="utf-8"))["items"]
        by_id = {row["id"]: row for row in records}
        guide = (root / "data/research/2026-12-27-tongue.md").read_text(encoding="utf-8")
        for name, pmid in [
            ("tongue-feature-detection", 38452007), ("auw-tongue", 40568472),
            ("wstmd", 35492602), ("tuck-kgc", 40062244),
        ]:
            repo = by_id["repo-" + name]
            paper = by_id[f"paper-pmid-{pmid}"]
            project = repo["links"]["项目"]
            self.assertEqual(paper["links"]["项目"], project)
            self.assertIn(paper["id"], repo["related_ids"])
            self.assertRegex(repo["repository_revision"], r"^[0-9a-f]{40}$")
            pinned = project + "/tree/" + repo["repository_revision"]
            self.assertEqual(repo["links"]["核对版本"], pinned)
            if name != "tuck-kgc":
                self.assertIn(pinned, guide)
                self.assertIn(paper["links"]["DOI"], guide)
        for pmid, kind in [(42827747, "更正"), (34996986, "更正"), (37773123, "预印本 v1")]:
            refs = by_id[f"paper-pmid-{pmid}"]["links"]
            self.assertNotEqual(refs["DOI"], refs[kind])
            self.assertIn(refs[kind], guide)

    def test_medchatzh_opens_both_research_task_guides(self):
        import json
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        paper = next(e for e in json.loads((root / "data/catalog.json").read_text(encoding="utf-8"))["items"]
                     if e["id"] == "medchatzh")
        for lang, filename, heading in [("zh", "README.md", "## 从研究任务入手"),
                                        ("en", "README_EN.md", "## Start with a research task")]:
            page = (root / filename).read_text(encoding="utf-8")
            first = page.split(heading, 1)[1].strip().split("\n### ", 1)[0]
            self.assertIn("MedChatZH", first.splitlines()[0])
            self.assertIn(f"[{paper['paper_title']}](https://doi.org/10.1016/j.compbiomed.2024.108290)", first)
            self.assertIn("[BibTeX](data/citations/medchatzh.bib)", first)
            self.assertIn("[RIS](data/citations/medchatzh.ris)", first)
            guide = "data/research/2026-12-27-medchatzh.md"
            target = guide if lang == "zh" else guide + "#english"
            self.assertIn(f"]({target})", first)
            body = (root / guide).read_text(encoding="utf-8")
            zh_notes, en_notes = body.split("## English\n")
            heading = "按方向找引用这篇论文的研究" if lang == "zh" else "Find citing papers by topic"
            anchor = heading.lower().replace(" ", "-")
            self.assertIn(f"]({guide}#{anchor})", first)
            for notes, section in ((zh_notes, "按方向找引用这篇论文的研究"), (en_notes, "Find citing papers by topic")):
                links = notes.split("### " + section, 1)[1]
                self.assertIn("https://pubmed.ncbi.nlm.nih.gov/40058479/", links)
                self.assertIn("https://pubmed.ncbi.nlm.nih.gov/40639554/", links)
            early, = paper["preprint_history"]
            self.assertEqual(early["source"], "https://arxiv.org/abs/2309.01114v1")
            self.assertEqual(len(early["authors"]), 5)
            self.assertEqual(len(paper["authors"]), 17)
            for notes in (zh_notes, en_notes):
                self.assertIn(early["source"], notes)
                self.assertIn(early["title"], notes)
                self.assertIn(paper["paper_title"], notes)
            for article in ("PMC13091288", "PMC12502320", "PMC12833950", "PMC13647801", "PMC13523272"):
                link = f"https://pmc.ncbi.nlm.nih.gov/articles/{article}/"
                self.assertIn(link, zh_notes)
                self.assertIn(link, en_notes)
            for value in ("model.safetensors", "pytorch_model.bin", "MedChatZH_valid.json", paper["doi"]):
                self.assertIn(value, body)
            self.assertIn("https://tcmlm.cn/items/medchatzh/", first)
            for key in ("PubMed", "代码", "数据集", "模型"):
                self.assertIn(paper["links"][key], first)
        ris = (root / "data/citations/medchatzh.ris").read_text(encoding="utf-8").splitlines()
        self.assertEqual(ris[0], "TY  - JOUR")
        self.assertEqual(ris[-1], "ER  -")
        names = [s[6:].split(", ", 1) for s in ris if s.startswith("AU  - ")]
        self.assertEqual([given + " " + family for family, given in names], paper["authors"])
        for tag, key in [("TI", "paper_title"), ("JO", "venue"), ("PY", "year"),
                         ("VL", "volume"), ("SP", "article_number"), ("DO", "doi")]:
            self.assertIn(f"{tag}  - {paper[key]}", ris)
        self.assertIn("UR  - " + paper["links"]["论文"], ris)
        citation = (root / "data/citations/medchatzh.bib").read_text(encoding="utf-8")
        self.assertIn(" and ".join(paper["authors"]), " ".join(citation.split()))
        self.assertIn(paper["paper_title"], citation.replace("{", "").replace("}", ""))
        for key in ("doi", "venue", "year", "volume", "article_number"):
            self.assertIn("{" + str(paper[key]) + "}", citation)

    def test_kyoto_editions_keep_library_and_transcription_ids_separate(self):
        import json
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        guide = "data/research/2026-12-27-kyoto-and-ai.md"
        table = (root / guide).read_text(encoding="utf-8")
        catalog = json.loads((root / "data/catalog.json").read_text(encoding="utf-8"))
        for entry in catalog["items"]:
            if not entry["id"].startswith("ds-kyoto-") or not entry.get("library_record_id"):
                continue
            rb = entry["library_record_id"]
            self.assertRegex(rb, r"^RB[0-9]{8}$")
            self.assertNotEqual(entry["shelfmark"], rb)
            self.assertEqual(entry["source_doi"], "10.82748/" + rb.lower())
            self.assertIn(rb.lower(), entry["links"]["馆藏原书"].lower())
            self.assertIn(rb, entry["links"]["IIIF"])
            self.assertNotEqual(entry["doi"], entry["concept_doi"])
            self.assertNotEqual(entry["doi"], entry["source_doi"])
            self.assertIn(entry["links"]["IIIF"], table)
            row, = [s for s in table.splitlines() if entry["links"]["IIIF"] in s]
            self.assertIn(f"| {entry['shelfmark']} | [{entry['source_canvases']}]", row)
            self.assertIn(f"[{entry['version']}](https://doi.org/{entry['doi']})", row)
        for filename in ("README.md", "README_EN.md"):
            page = (root / filename).read_text(encoding="utf-8")
            self.assertLess(page.index("MedChatZH"), page.index(guide))

    def test_consultation_paper_links_the_article_before_its_resources(self):
        links = {key: f"https://example.org/{i}" for i, key in
                 enumerate(("论文", "PubMed", "代码", "数据集", "模型"))}
        paper = dict(paper_title="MedChatZH example", first_author="A", venue="Journal",
                     year=2024, volume="1", article_number="12", links=links,
                     summary_zh="问诊模型", summary_en="Consultation model")
        for lang, summary in (("zh", "问诊模型"), ("en", "Consultation model")):
            block = "\n".join(build_readme.consultation_paper(paper, lang))
            self.assertIn("[MedChatZH example](https://example.org/0)", block)
            self.assertIn(summary, block)
            for url in links.values():
                self.assertEqual(block.count(url), 1)
            self.assertLess(block.index(links["论文"]), block.index(links["模型"]))

    def test_supervision_evidence_preserves_year_page_and_check_date(self):
        entry = dict(supervision_source="https://example.org/list.pdf?v=1#old",
                     supervision_level="doctoral", supervision_source_page=7,
                     supervision_source_year=2027, supervision_checked_at="2026-12-26")
        self.assertEqual(build_readme.supervision_link(entry), "https://example.org/list.pdf?v=1#page=7")
        self.assertIn("2027 年资料 · 第 7 页 · 核查 2026-12-26", build_readme.supervision_label(entry, "zh"))
        self.assertIn("2027 source · p. 7 · checked 2026-12-26", build_readme.supervision_label(entry, "en"))
        profile = {"supervision_source": "https://example.org/team#person"}
        self.assertEqual(build_readme.supervision_link(profile), profile["supervision_source"])

    def test_related_ids_are_unique_and_resolve_to_published_records(self):
        for target in (["a"], ["b", "b"], ["withdrawn"], ["alias"], ["unknown"], "b", [None], ["b"]):
            errors = []
            validate_related_ids([dict(id="a", related_ids=target), dict(id="b"),
                                  dict(id="withdrawn", status="archived"),
                                  dict(id="alias", same_dataset_as="b")], errors)
            self.assertEqual(bool(errors), target != ["b"], target)

    def test_english_variant_labels_distinguish_image_preprocessing(self):
        links = {"分割": "a", "增强": "b", "未划分与裁剪": "c"}
        rendered = build_readme.format_links(links, "en")
        for caption in ("Segmented", "Augmented", "Unsplit, cropped"):
            self.assertIn(caption, rendered)
        self.assertNotIn("[Link]", rendered)

    def test_topic_views_retain_cross_category_studies(self):
        paper = dict(id="p", name="P", year=2010, type="resource", tags=["tongue", "pulse"],
                     links={"DOI": "https://doi.org/10.1234/abc"})
        alias = dict(paper, id="old", same_publication_as="p")
        hidden = dict(paper, id="out", status="archived")
        groups = build_readme.topic_groups(build_readme.classify_items([paper, alias, hidden]))
        self.assertEqual([len(group) for group in groups], [0, 1, 1, 0, 0])

    def test_dataset_and_checkpoint_links_do_not_mix(self):
        dataset = dict(id="d", type="dataset", name="D", year=2026, version="V3",
                       links={"HF":"https://huggingface.co/datasets/example/D"})
        groups = build_readme.quick_sets({"dataset":[dataset], "model_tcm":[dataset]})
        self.assertEqual(groups, [[], [], [dataset], []])
        self.assertIn("V3", build_readme.quick_table(groups[2], 2)[2])

    def test_dataset_versions_share_a_concept_and_keep_distinct_dois(self):
        original = dict(id="d", type="dataset", year=2026, doi="10.1000/1", concept_doi="10.1000/all")
        copy = dict(original, id="d2", doi="10.1000/2", same_dataset_as="d")
        errors = []
        validate_publications([original, copy], errors)
        self.assertEqual(errors, [])
        self.assertEqual(build_readme.classify_items([original, copy])["dataset"], [original])
        validate_publications([original, dict(copy, concept_doi="10.1000/different")], errors)
        self.assertTrue(errors)

    def test_exclude_application_only_projects_from_checkpoint_links(self):
        project = dict(id="p", type="model_hf", year=2026, name="P", source_revision="c"*40,
                       links={"模型":"https://huggingface.co/org/P"}, hf_releases=[{"listing":"project"}])
        self.assertEqual(build_readme.quick_sets({"model_hf":[project]})[0], [])

    def test_hub_variants_preserve_project_code_and_gating(self):
        url = "https://huggingface.co/org/M"
        base = dict(id="m", name="M", year=2026, links={"模型":url, "代码":"https://github.com/org/M"})
        releases = [{"repo":"org/M", "listing":"adapter", "gated":"auto"},
                    {"repo":"org/N", "listing":"weights", "gated":False}]
        mirror = dict(base, id="h", source_revision="a"*40, links={"模型":url}, hf_releases=releases)
        models = build_readme.quick_sets({"model_tcm":[base], "model_hf":[mirror]})[0]
        self.assertEqual(len(models), 1)
        line = build_readme.quick_table(models, 0)[2]
        self.assertIn("github.com/org/M", line)
        self.assertIn("需授权", line)
        self.assertIn("huggingface.co/org/N", line)
        self.assertNotIn("hf_releases", base)

    def test_dataset_language_switch_matches_entries_and_sections(self):
        rows = [{"id": "d", "name": "案例", "links": {"馆藏原书": "https://example.org/library"},
                 "section": "东亚传统医学", "summary_zh": "转录资料", "access": "restricted"},
                {"id": "e", "name": "B", "links": {}, "section": "知识图谱"}]
        data = {"dataset": rows}
        patch = {"d": {"name_en": "Example", "summary_en": "Transcription."}}
        english = build_readme.build_wiki_datasets(data, "en", patch)
        chinese = build_readme.build_wiki_datasets(data)
        self.assertIn("[English](Datasets_EN.md)", chinese)
        self.assertIn("[中文](Datasets.md)", english)
        self.assertIn("**Example**", english)
        self.assertIn("Transcription.", english)
        self.assertIn("Library copy", english)
        self.assertIn("restricted", english)
        for page in (chinese, english):
            self.assertEqual(page.count("- **"), 2)
            self.assertEqual(page.count("https://example.org/library"), 1)
            self.assertEqual(page.count('name="catalog-topic-'), 2)
        self.assertNotIn("name_en", rows[0])

    def test_distinguish_mixed_and_adapter_only_releases(self):
        model = dict(name="Test", id="t", year=2025, links={}, hf_releases=[
            {"repo": "example/small", "listing": "adapter"},
            {"repo": "example/large", "listing": "weights"},
        ])
        self.assertIn("含独立与增量权重", build_readme.quick_table([model], 0)[2])
        self.assertIn("Standalone and adapter weights", build_readme.quick_table([model], 0, "en")[2])
        model["hf_releases"].pop()
        self.assertIn(" · 增量权重", build_readme.quick_table([model], 0)[2])

    def test_quick_lookup_includes_versioned_weights_once(self):
        model = dict(id="m", name="M", year=2026, links={"模型":"https://huggingface.co/org/M"})
        mirror = dict(model, id="m2", source_revision="a"*40)
        extra = dict(mirror, id="m3", links={"模型":"https://huggingface.co/org/N"})
        card = dict(model, id="m4", links={"模型":"https://huggingface.co/org/card"})
        records = build_readme.quick_sets({"model_tcm":[model], "model_hf":[mirror, extra, card]})
        self.assertEqual([model, extra], records[0])

    def test_coverage_distinguishes_people_and_deduplicated_papers(self):
        faculty = dict(id="p", type="person", year=2026, name="P", section="高校")
        mentor = dict(faculty, id="q", supervision_level="masters", supervision_source="https://example.org/profile")
        researcher = dict(faculty, id="r", tags=["mentor"])
        paper = dict(id="main", type="survey", year=2025, tags=[])
        alias = dict(paper, id="old", type="resource", same_publication_as="main")
        b = build_readme.classify_items([faculty, mentor, researcher, paper, alias])
        page = build_readme.build_coverage(b)
        self.assertIn("People](People.md) | 3 | 单列校方导师依据 1", page)
        self.assertIn("Reviews](Surveys.md) | 1", page)
        self.assertIn("Studies and tools](Papers.md) | 0", page)

    def test_counts_include_old_links_only_in_the_download(self):
        rows = [
            dict(id="work", type="survey"), dict(id="link", type="survey", same_publication_as="work"),
            dict(id="ms", type="dataset"), dict(id="copy", type="dataset", same_dataset_as="ms"),
            dict(id="author", type="person"), dict(id="profile", type="person", same_person_as="author"),
            dict(id="withdrawn", type="resource", status="archived"), dict(id="news", type="news"),
        ]
        rows = [dict(x, verified_at="2026-12-31") for x in rows]
        buckets = build_readme.classify_items(rows)
        text = build_readme.build_coverage(buckets, rows)
        self.assertIn("7 rows for **4 listings**", text)
        self.assertIn("1 publication, 1 dataset and 1 person", text)
        self.assertIn("News](News.md) | 1 |", text)
        with self.assertRaises(ValueError):
            build_readme.listing_counts(buckets, rows[:-1])

    def test_conversion_table_separates_auxiliary_files_and_validates_origin(self):
        source = "team/StudyModel"
        row = dict(base_repo=source, repo="converter/StudyModel-GGUF", revision="d" * 40,
                   variant="GGUF", gguf_files=8, auxiliary_files=2)
        record = dict(id="study", hf_releases=[{"repo": source}], gguf_conversions=[row])
        errors = []
        validate_conversions(record, errors)
        self.assertFalse(errors)
        table = "\n".join(build_readme.conversion_table([record]))
        self.assertIn("6 + 2", table)
        self.assertIn("converter/StudyModel-GGUF/tree/" + "d" * 40, table)
        self.assertEqual(build_readme.conversion_table([{"id": "other"}]), [])
        for change in (dict(base_repo="unverified/StudyModel"), dict(revision="main"),
                       dict(repo=source), dict(auxiliary_files=8), dict(variant="unknown")):
            errors = []
            validate_conversions(dict(record, gguf_conversions=[dict(row, **change)]), errors)
            self.assertTrue(errors)
        errors = []
        validate_conversions(dict(record, gguf_conversions=[row, row]), errors)
        self.assertTrue(errors)

    def test_dataset_release_links_distinguish_sources_tools_and_derivatives(self):
        labels = ["候选来源", "旧版页面", "处理工具", "配套数据", "来源", "衍生数据", "功效数据", "同作者方剂表",
                  "同族记录", "国家中医药管理局", "期刊", "权重", "相关论文", "配套资料", "DPO 说明", "PPO 说明"]
        links = {label: f"https://example.org/{i}" for i, label in enumerate(labels)}
        translated = build_readme.format_links(links, "en")
        self.assertNotIn("[[Link]", translated)
        self.assertEqual(len(labels), len({build_readme.LINK_LABEL_EN[k] for k in labels}))
        self.assertIn("[[Candidate records](https://example.org/0)]", translated)
        self.assertIn("[[Processing tools](https://example.org/2)]", translated)
        for label, url in links.items():
            self.assertIn(url, translated)
            self.assertIn(f"[[{label}]({url})]", build_readme.format_links(links, "zh"))

    def test_data_revision_lookup_keeps_sample_warning(self):
        data = dict(id="sample", type="dataset", name="S", year=2026, access="sample", source_revision="b"*40,
                    links={"数据集":"https://huggingface.co/datasets/org/S"})
        groups = build_readme.quick_sets({"dataset":[data]})
        row = build_readme.quick_table(groups[2], 2)[2]
        self.assertIn("bbbbbbbb", row)
        self.assertIn("仅样本或子集", row)


class ReleaseHistoryTests(unittest.TestCase):
    def test_figshare_versions_and_file_counts(self):
        row = dict(id="ds-tcmeval-pa", name="TCMEval-PA", doi="10.1/a.v1",
                   concept_doi="10.1/a", listed_files=2,
                   release_history=[dict(version="v1", doi="10.1/a.v1", listed_files=2)])
        self.assertIn("[v1 · 2](https://doi.org/10.1/a.v1)",
                      "\n".join(build_readme.benchmark_release_table([row])))
        self.assertEqual(build_readme.benchmark_release_table([dict(row, id="other")]), [])
        for bad in [dict(row, listed_files=1), dict(row, doi="10.1/a.v2"),
                    dict(row, concept_doi="10.1/b")]:
            with self.assertRaises(ValueError):
                build_readme.benchmark_release_table([bad])


class TerminologyNavigationTests(unittest.TestCase):
    def test_consultation_and_extraction_links_require_all_sources(self):
        entries = [{"id": key, "links": {field: f"https://example.org/{key}"}}
                   for key, field in [("medchatzh", "论文"), ("ds-medchatzh", "数据集"),
                                      ("hf-medchatzh", "medchatzh")]]
        for lang in ("zh", "en"):
            page = build_readme.build_terminology({"resource": entries}, lang)
            for entry in entries:
                self.assertIn("https://example.org/" + entry["id"], page)
            self.assertNotIn("MedChatZH", build_readme.build_terminology({"resource": entries[:2]}, lang))

    def test_terminology_ris_preserves_authors_and_uncertainty(self):
        import json
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        catalog = json.loads((root / "data/catalog.json").read_text(encoding="utf-8"))
        index = {x["id"]: x for x in catalog["items"]}
        papers = build_readme.terminology_papers(index)
        text = build_readme.terminology_ris(papers)
        self.assertEqual(text, (root / "data/citations/tcm-translation.ris").read_text(encoding="utf-8"))
        self.assertEqual(text.count("TY  - JOUR"), len(papers))
        self.assertEqual(text.count("ER  -"), len(papers))
        self.assertEqual(len({x["pmid"] for x in papers}), len(papers))
        self.assertGreaterEqual(len(papers), 73)
        self.assertIn("AU  - Liu, Xi-ru", text)
        self.assertNotIn("DO  - 10.3736/jcim20091113", text)
        self.assertIn("AN  - 19912744", text)
        self.assertIn("DO  - 10.3736/jcim20081119", text)
        with self.assertRaises(ValueError):
            build_readme.terminology_ris([papers[0], papers[0]])


    def test_translation_datasets_are_distinct(self):
        entries = [{"id": "ds-who-terminology-80-variants", "links": {"DOI": "https://example.org/choice"}},
                   {"id": "ds-tcm-terminology-variation-six-models",
                    "links": {"版本 DOI": "https://example.org/runs"}}]
        for lang in ("en", "zh"):
            page = build_readme.build_terminology({"dataset": entries}, lang)
            self.assertEqual(page.count("https://example.org/choice"), 1)
            self.assertEqual(page.count("https://example.org/runs"), 1)

    def test_series_order_and_unresolved_doi(self):
        def entry(i):
            return {"id": str(i), "pmid": str(i), "year": 2010, "issue": str(i), "volume": "8",
                    "links": {"PubMed": "https://example.org/pmid/" + str(i)},
                    "series": {"id": build_readme.TERMINOLOGY_SERIES, "sequence": i,
                               "part": i, "subject": "诊断", "subject_en": "Diagnostics",
                               "category": "主题", "category_en": "Topic"}}
        data = {"history": [entry(2), entry(1)]}
        page = build_readme.build_terminology(data, "en")
        self.assertLess(page.index("Part 1"), page.index("Part 2"))
        self.assertEqual(page.count("Unresolved"), 2)
        self.assertNotIn("doi.org/", page)
        self.assertIn("Terminology.md", build_readme.build_wiki_papers(data))
        self.assertFalse(build_readme.is_terminology_article({"series": "other"}))


class OriginalTitleAndFamilyEvidence(unittest.TestCase):
    def test_publications_keep_source_language_in_both_indexes(self):
        for lang in ("zh", "en"):
            for kind in ("resource", "survey", "patent"):
                x = dict(type=kind, name="Short label", title_zh="导读", name_en="Short note",
                         paper_title="Registry title", original_title="한의학 처방 연구")
                self.assertEqual(build_readme.display_name(x, lang), "한의학 처방 연구")
            x = dict(type="resource", name="简称", title_zh="导读", paper_title="Source\n  title")
            self.assertEqual(build_readme.display_name(x, lang), "Source title")
            for kind, tags in (("resource", ["course"]), ("resource", ["model"]),
                               ("dataset", []), ("model_hf", []), ("person", [])):
                self.assertEqual(build_readme.display_name(dict(x, type=kind, tags=tags),
                                                          "zh"), "导读")

    def family(self):
        jp = "https://patents.google.com/patent/JP111B2/ja"
        ep = "https://patents.google.com/patent/EP222B1/en"
        item = dict(type="patent", id="p", name="short", original_title="原題", year=2023,
                    venue="JP111B2", links={"JP": jp, "EP": ep}, patent_family_id="101",
                    family_note="以同一件国际申请核对。", family_identifiers=[
                        dict(id="101", source="Google Patents", publication="JP111B2", url=jp),
                        dict(id="102", source="EPO Linked open EP data", publication="EP222B1",
                             url="https://data.epo.org/linked-data/query?query=example")])
        en = {"p": {"family_note_en": "One application chain."}}
        return item, en

    def check(self, records, en):
        from validate_catalog import validate_family_sources
        errors = []
        validate_family_sources(records, en, errors)
        return errors

    def test_two_source_ids_do_not_inflate_publication_counts(self):
        x, en = self.family()
        self.assertFalse(self.check([x], en))
        self.assertEqual(build_readme.patent_publications(x), {"JP111B2", "EP222B1"})
        for lang, note in (("zh", x["family_note"]), ("en", en["p"]["family_note_en"])):
            page = build_readme.build_wiki_patents({"patent": [x]}, lang, en)
            for token in ("原題", "101", "102", note):
                self.assertIn(token, page)

    def test_mismatched_evidence_and_duplicate_families_are_rejected(self):
        x, en = self.family()
        self.assertTrue(self.check([x], {}))
        self.assertTrue(self.check([x, dict(id="q", patent_family_id="102")], en))
        self.assertTrue(self.check([dict(id="q", patent_family_id="102"), x], en))
        for field, value in (("publication", "EP999B1"), ("id", "101"),
                             ("url", "https://example.org/linked-data/")):
            x, en = self.family()
            x["family_identifiers"][1][field] = value
            self.assertTrue(self.check([x], en))


class BilingualCatalogues(unittest.TestCase):
    def test_source_title_and_year_survive_switch(self):
        row = {"id": "review", "type": "survey", "name": "Historical heading", "year": 2024,
               "paper_title": "発表時の題名", "summary_zh": "研究综述", "links": {"DOI": "https://doi.org/10.1000/test"}}
        buckets = {"survey": [row]}
        zh = build_readme.build_wiki_surveys(buckets)
        en = build_readme.build_wiki_surveys(buckets, "en", {"review": {"name_en": "Alternate", "summary_en": "Study overview"}})
        self.assertIn("Surveys_EN.md", zh)
        self.assertIn("Surveys.md", en)
        for page in (zh, en):
            self.assertEqual(page.count("発表時の題名"), 1)
            self.assertNotIn("Alternate", page)
        self.assertIn("Study overview", en)
        self.assertNotIn("summary_en", row)

    def test_campus_over_parent(self):
        cases = [
            ("东北大学（日本）", "日本"), ("东北大学", "辽宁"), ("香港中文大学（深圳）", "广东"),
            ("厦门大学马来西亚分校中医学院", "马来西亚"), ("厦门大学", "福建"),
            ("清华大学资讯工程学系（台湾）", "台湾"), ("清华大学", "北京"),
            ("西交利物浦大学", "江苏"), ("利物浦大学", "英国"),
        ]
        for primary, expected in cases:
            with self.subTest(primary=primary):
                self.assertEqual(build_readme._person_group(
                    {"section": "高校", "orgs": [primary, "上海交通大学"]})[0], expected)

    def test_localized_person_keeps_evidence_and_name(self):
        researcher = {"id": "p", "type": "person", "name": "研究者甲", "orgs": ["厦门大学马来西亚分校"],
                      "section": "高校", "supervision_level": "doctoral", "supervision_source_year": 2024,
                      "supervision_checked_at": "2026-12-01", "supervision_source_page": 8,
                      "supervision_source": "https://example.org/admissions.pdf"}
        en = build_readme.build_wiki_people({"person": [researcher]}, "en", {
            "p": {"name_en": "Author A", "orgs_en": ["Xiamen University Malaysia"], "summary_en": "Research profile"}})
        self.assertIn("## Malaysia", en)
        self.assertIn("Author A (研究者甲)", en)
        self.assertIn("2024 source", en)
        self.assertIn("admissions.pdf#page=8", en)
        self.assertNotIn("name_en", researcher)

    def test_standard_group_attribution_and_source(self):
        entry = {"id": "s", "name": "甲", "type": "expert", "section": "标准", "edition": 2,
                 "standard_number": "ISO 12345:2025", "iso_id": "12345", "original_title": "Original name",
                 "iso_committee": "ISO/TC 215", "links": {"ISO": "https://www.iso.org/standard/12345.html",
                 "ODC-By 1.0": "https://opendatacommons.org/licenses/by/1-0/"}}
        en = build_readme.build_wiki_expert({"expert": [entry]}, [], "en", {"s": "A useful guide."})
        self.assertIn("ISO 12345:2025 · Original name", en)
        self.assertIn("edition 2", en)
        self.assertEqual(en.count("https://opendatacommons.org/licenses/by/1-0/"), 1)
        self.assertEqual(en.count("https://www.iso.org/standard/12345.html"), 1)
        self.assertIn("iso_deliverables_metadata", en)
        self.assertIn("#standards-data", en)

    def test_benchmark_language_and_nav(self):
        row = {"id": "d", "name": "评测集", "type": "dataset", "section": "评测基准"}
        buckets = {"dataset": [row], "eval": []}
        en = build_readme.build_wiki_benchmarks(buckets, "en", {"d": {"name_en": "Test set"}})
        self.assertIn("Models_EN.md", en)
        self.assertIn("Test set", en)
        self.assertIn("#catalog-topic-1", en)
        self.assertIn("#catalog-topic-2", en)


if __name__ == "__main__":
    unittest.main()
