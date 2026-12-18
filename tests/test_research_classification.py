"""D-031 research-first classification and configuration contract tests."""
import json
import unittest
from pathlib import Path

from scripts import discover_research
from scripts.research_classification import (
    DOMAINS,
    classify_record,
    providers_for_topic,
    source_classification,
    validate_config,
)
from scripts.research_records import deduplicate_records

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "config" / "research-topics.json").read_text(encoding="utf-8"))
TOPICS = {topic["id"]: topic for topic in CONFIG["topics"]}

# Domain A topics that existed before D-031: ids and queries must be preserved.
LEGACY_A_TOPICS = {
    "dupla-excepcionalidade-2e": "twice exceptional 2e gifted disability gifted autism ADHD",
    "altas-habilidades-superdotacao": "giftedness high ability intellectual giftedness talented students",
    "autismo": "autism autistic autism spectrum",
    "tdah": "ADHD attention deficit hyperactivity",
    "dislexia-e-aprendizagem": "dyslexia dyscalculia dysgraphia specific learning disorder learning disabilities",
    "coordenacao-e-desenvolvimento-motor": "dyspraxia developmental coordination disorder DCD",
    "linguagem-e-comunicacao": "developmental language disorder language disorder social communication",
    "tourette-e-tiques": "Tourette tic disorder chronic tic disorder",
    "outras-neurodivergencias": "neurodevelopmental conditions intellectual disability fetal alcohol spectrum disorder sensory processing disorder nonverbal learning disability",
    "neurociencia-e-cognicao": "neurodivergent cognition executive function sensory processing neurodevelopment",
    "identificacao-avaliacao-e-diagnostico": "assessment identification diagnosis screening autism ADHD giftedness neurodevelopment masking twice exceptional",
    "educacao-e-praticas-pedagogicas": "education pedagogy twice exceptional neurodivergent students gifted education inclusive education",
    "saude-mental-e-bem-estar": "mental health anxiety depression wellbeing autism ADHD giftedness neurodivergent",
    "vida-adulta-e-envelhecimento": "adult autism adult ADHD late diagnosis neurodivergent adults twice exceptional adults",
    "inclusao-acessibilidade-e-direitos": "neurodiversity inclusion accessibility accommodations disability rights",
    "genetica-e-fatores-biologicos": "autism genetics ADHD genetics neurodevelopmental genetics heritability",
    "interseccionalidade-e-diversidade": "neurodivergence autism ADHD gender culture socioeconomic intersectionality",
    "tecnologia-assistiva-e-ia-de-suporte": "assistive technology autism ADHD dyslexia augmentative alternative communication AAC accessibility artificial intelligence support neurodivergent learning adaptive tools",
}


class ConfigContractTests(unittest.TestCase):
    def test_config_is_valid_and_covers_four_domains(self):
        self.assertEqual(validate_config(CONFIG), [])
        self.assertEqual(set(CONFIG["domains"]), set(DOMAINS))
        for code in DOMAINS:
            self.assertTrue(
                any(t["domain"] == code for t in CONFIG["topics"]),
                f"domain {code} has no topics",
            )

    def test_domain_a_topics_preserved_integrally(self):
        for topic_id, query in LEGACY_A_TOPICS.items():
            self.assertIn(topic_id, TOPICS)
            self.assertEqual(TOPICS[topic_id]["domain"], "A")
            self.assertEqual(TOPICS[topic_id]["query"], query)

    def test_biomedical_providers_only_for_domain_a_topics(self):
        for topic in CONFIG["topics"]:
            providers = providers_for_topic(topic)
            self.assertIn("openalex", providers)
            self.assertIn("crossref", providers)
            domains = [topic["domain"]] + list(topic.get("secondary_domains") or [])
            if "A" not in domains:
                self.assertNotIn("pubmed", providers, topic["id"])
                self.assertNotIn("europe_pmc", providers, topic["id"])

    def test_normative_references_are_not_scholarly_literature(self):
        references = CONFIG["normative_references"]
        self.assertTrue(references)
        organizations = {ref["organization"] for ref in references}
        self.assertTrue({"W3C/WAI", "ISO", "CAST", "NIST"} <= organizations)
        for ref in references:
            self.assertIn(ref["source_class"], ("normative-reference", "technical-guidance"))
            self.assertTrue(ref["url"].startswith("https://"))

    def test_invalid_limits_and_secondary_domains_are_rejected(self):
        for field, value in (("lookback_days", 0), ("max_results_per_topic", -1)):
            broken = json.loads(json.dumps(CONFIG))
            broken[field] = value
            self.assertTrue(
                any(field in error for error in validate_config(broken)), field
            )
        for secondary in (["A"], ["Z"], ["D", "D"]):
            broken = json.loads(json.dumps(CONFIG))
            broken["topics"][0]["secondary_domains"] = secondary
            self.assertTrue(
                any("secondary_domains" in error for error in validate_config(broken)),
                secondary,
            )
        for secondary in ([{"not": "hashable"}], [["A"]]):
            broken = json.loads(json.dumps(CONFIG))
            broken["topics"][0]["secondary_domains"] = secondary
            self.assertTrue(
                any("secondary_domains" in error for error in validate_config(broken)),
                secondary,
            )

    def test_duplicate_normative_reference_id_is_rejected(self):
        broken = json.loads(json.dumps(CONFIG))
        broken["normative_references"].append(dict(broken["normative_references"][0]))
        self.assertTrue(
            any("duplicate normative" in error for error in validate_config(broken))
        )


    def test_unhashable_normative_reference_id_is_rejected_without_exception(self):
        broken = json.loads(json.dumps(CONFIG))
        broken["normative_references"][0]["id"] = ["not", "hashable"]
        errors = validate_config(broken)
        self.assertTrue(any("invalid id" in error for error in errors))

    def test_invalid_config_is_rejected(self):
        broken = json.loads(json.dumps(CONFIG))
        broken["topics"][0]["providers"] = ["pubmed"]
        broken["topics"][0]["domain"] = "B"
        broken["topics"][0].pop("secondary_domains", None)
        self.assertTrue(validate_config(broken))


class ClassificationTests(unittest.TestCase):
    def test_intersection_topic_is_identifiable(self):
        record = {"topic_id": "intersecao-ux-e-autismo", "topic_ids": ["intersecao-ux-e-autismo"]}
        classify_record(record, TOPICS)
        self.assertEqual(record["primary_domain"], "B")
        self.assertEqual(record["secondary_domains"], ["A"])
        self.assertEqual(record["intersections"], [{"domains": ["B", "A"], "label": "B×A"}])
        self.assertEqual(record["source_class"], "scholarly-literature")

    def test_record_discovered_by_multiple_topics_unions_domains(self):
        record = {"topic_ids": ["autismo", "acessibilidade-digital-e-wcag", "engenharia-de-requisitos"]}
        classify_record(record, TOPICS)
        self.assertEqual(record["primary_domain"], "A")
        self.assertEqual(record["domains"], ["A", "D", "C"])
        self.assertEqual(
            {item["label"] for item in record["intersections"]},
            {"A×D", "A×C", "D×C"},
        )

    def test_legacy_record_backfill_preserves_editorial_state(self):
        record = {"topic_ids": ["tdah"], "editorial_status": "in-review", "title": "x"}
        classify_record(record, TOPICS)
        self.assertEqual(record["primary_domain"], "A")
        self.assertEqual(record["editorial_status"], "in-review")

    def test_normative_type_is_not_empirical_evidence(self):
        self.assertEqual(source_classification({"type": "standard"}), "normative-reference")
        self.assertEqual(source_classification({"type": "article"}), "scholarly-literature")
        self.assertEqual(
            source_classification({"source_class": "technical-guidance"}),
            "technical-guidance",
        )

    def test_dedup_merges_classification_across_providers(self):
        base = {
            "doi": "10.1000/example",
            "title": "Example",
            "authors": ["A. Author"],
            "publication_date": "2026-12-01",
            "editorial_status": "discovered",
        }
        left = {**base, "topic_ids": ["autismo"], "primary_domain": "A",
                "domains": ["A"], "secondary_domains": [], "intersections": [],
                "source_databases": ["OpenAlex"]}
        right = {**base, "topic_ids": ["intersecao-ux-e-autismo"], "primary_domain": "B",
                 "domains": ["B", "A"], "secondary_domains": ["A"],
                 "intersections": [{"domains": ["B", "A"], "label": "B×A"}],
                 "source_databases": ["Europe PMC"]}
        merged = deduplicate_records([left, right])
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["primary_domain"], "A")
        self.assertEqual(set(merged[0]["domains"]), {"A", "B"})
        self.assertEqual(merged[0]["secondary_domains"], ["B"])
        self.assertIn({"domains": ["B", "A"], "label": "B×A"}, merged[0]["intersections"])
        self.assertEqual(set(merged[0]["topic_ids"]), {"autismo", "intersecao-ux-e-autismo"})


    def test_dedup_of_single_domain_records_creates_intersection(self):
        # A-only + B-only merge: neither source had an intersection, the
        # merged record must expose A×B (audit of PR #98, D-031).
        base = {"doi": "10.1000/merge", "title": "Merged", "topic_ids": ["autismo"],
                "primary_domain": "A", "domains": ["A"], "secondary_domains": [],
                "intersections": [], "editorial_status": "in-review"}
        other = {"doi": "10.1000/merge", "title": "Merged", "topic_ids": ["ux-hci-fundamentos"],
                 "primary_domain": "B", "domains": ["B"], "secondary_domains": [],
                 "intersections": [], "editorial_status": "discovered"}
        merged = deduplicate_records([base, other])
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["domains"], ["A", "B"])
        self.assertIn({"domains": ["A", "B"], "label": "A×B"}, merged[0]["intersections"])
        self.assertEqual(merged[0]["editorial_status"], "in-review")


class CollectorRoutingTests(unittest.TestCase):
    def test_normalize_openalex_carries_classification(self):
        topic = TOPICS["intersecao-hci-e-dupla-excepcionalidade"]
        work = {
            "id": "https://openalex.org/W1",
            "doi": "https://doi.org/10.1000/example",
            "title": "HCI and twice-exceptionality",
            "publication_date": "2026-12-01",
            "type": "article",
            "authorships": [],
            "primary_location": {},
            "open_access": {"is_oa": True},
            "cited_by_count": 0,
            "is_retracted": False,
        }
        record = discover_research.normalize(work, topic)
        self.assertEqual(record["primary_domain"], "B")
        self.assertEqual(record["secondary_domains"], ["A"])
        self.assertEqual(record["source_class"], "scholarly-literature")

    def test_provider_failure_does_not_block_other_topics(self):
        # OpenAlex failure for one topic is isolated in main(); here we verify
        # the routing helper keeps biomedical providers away from B/C/D topics
        # so a PubMed outage cannot affect UX/systems/accessibility discovery.
        for topic_id in ("ux-hci-fundamentos", "engenharia-de-requisitos",
                         "acessibilidade-digital-e-wcag"):
            self.assertEqual(providers_for_topic(TOPICS[topic_id]),
                             ["openalex", "crossref"])


if __name__ == "__main__":
    unittest.main()
