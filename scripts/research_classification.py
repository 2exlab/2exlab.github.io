"""Thematic classification for the 2ex-lab research engine (D-031).

Research-first architecture: discovery is organised in four domains and
their intersections. Classification is metadata for editorial triage only;
it never validates a study, and normative/technical references are kept
explicitly separate from empirical or scholarly literature.
"""
from __future__ import annotations

DOMAINS = {
    "A": "Ciência, inteligência e neurodiversidade",
    "B": "UX, interação humano-computador e experiência",
    "C": "Gestão, engenharia e arquitetura de sistemas",
    "D": "Acessibilidade e design universal",
}

PROVIDERS = ("openalex", "crossref", "pubmed", "europe_pmc")

# PubMed/Europe PMC index biomedical literature; they are not universal
# sources for UX, engineering or systems management (D-031, section 5).
BIOMEDICAL_PROVIDERS = ("pubmed", "europe_pmc")

# Source classes. A standard, guideline or framework is a normative or
# technical reference: it must never be presented as empirical evidence
# of efficacy.
SOURCE_CLASS_SCHOLARLY = "scholarly-literature"
SOURCE_CLASS_NORMATIVE = "normative-reference"
SOURCE_CLASS_TECHNICAL = "technical-guidance"
SOURCE_CLASSES = (SOURCE_CLASS_SCHOLARLY, SOURCE_CLASS_NORMATIVE, SOURCE_CLASS_TECHNICAL)

_NORMATIVE_TYPES = {"standard", "guideline", "framework", "recommendation", "normative-reference"}


def topic_domains(topic: dict) -> list[str]:
    """Ordered domains of a topic: primary first, then secondaries."""
    domains = []
    primary = topic.get("domain")
    if isinstance(primary, str) and primary in DOMAINS:
        domains.append(primary)
    for domain in topic.get("secondary_domains") or []:
        if isinstance(domain, str) and domain in DOMAINS and domain not in domains:
            domains.append(domain)
    return domains


def providers_for_topic(topic: dict) -> list[str]:
    """Providers allowed for a topic, defaulting by domain.

    OpenAlex is the primary multidisciplinary discovery provider and
    Crossref enriches by DOI for every domain. PubMed and Europe PMC are
    only used when the topic touches domain A (biomedical relevance) or
    explicitly declares them in the configuration.
    """
    declared = [p for p in (topic.get("providers") or []) if p in PROVIDERS]
    if declared:
        return declared
    providers = ["openalex", "crossref"]
    if "A" in topic_domains(topic):
        providers.extend(BIOMEDICAL_PROVIDERS)
    return providers


def _intersections(domains: list[str]) -> list[dict]:
    pairs = []
    for index, left in enumerate(domains):
        for right in domains[index + 1:]:
            pairs.append({"domains": [left, right], "label": f"{left}×{right}"})
    return pairs


def classify_topics(topic_ids: list[str], topics_by_id: dict) -> dict:
    """Classify a record from every topic that discovered it.

    The primary domain comes from the first known topic (discovery order);
    every other domain reached becomes secondary, and each domain pair is
    an identifiable intersection.
    """
    domains: list[str] = []
    for topic_id in topic_ids or []:
        topic = topics_by_id.get(topic_id)
        if not topic:
            continue
        for domain in topic_domains(topic):
            if domain not in domains:
                domains.append(domain)
    if not domains:
        return {
            "primary_domain": None,
            "secondary_domains": [],
            "domains": [],
            "intersections": [],
        }
    return {
        "primary_domain": domains[0],
        "secondary_domains": domains[1:],
        "domains": domains,
        "intersections": _intersections(domains),
    }


def source_classification(record: dict) -> str:
    """Separate normative/technical references from scholarly literature."""
    declared = record.get("source_class")
    if declared in SOURCE_CLASSES:
        return declared
    record_type = str(record.get("type") or "").strip().casefold()
    if record_type in _NORMATIVE_TYPES:
        return SOURCE_CLASS_NORMATIVE
    return SOURCE_CLASS_SCHOLARLY


def classify_record(record: dict, topics_by_id: dict) -> dict:
    """Attach domain/intersection/source classification in place."""
    topic_ids = list(record.get("topic_ids") or [])
    if record.get("topic_id") and record["topic_id"] not in topic_ids:
        topic_ids.append(record["topic_id"])
    classification = classify_topics(topic_ids, topics_by_id)
    # Preserve a previously recorded classification when topics are unknown
    # (e.g. legacy inbox records), instead of erasing provenance.
    if classification["domains"] or not record.get("domains"):
        record.update(classification)
    record["source_class"] = source_classification(record)
    return record


def topic_classification(topic: dict) -> dict:
    """Classification fields for a record discovered under a single topic."""
    classification = classify_topics([topic["id"]], {topic["id"]: topic})
    classification["source_class"] = SOURCE_CLASS_SCHOLARLY
    return classification


def validate_config(config: dict) -> list[str]:
    """Return configuration errors; an empty list means the profile is valid."""
    errors: list[str] = []
    domains = config.get("domains") or {}
    for code in DOMAINS:
        if code not in domains:
            errors.append(f"domain {code} missing from config.domains")
    for field in ("lookback_days", "max_results_per_topic"):
        value = config.get(field)
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            errors.append(f"config.{field} must be a positive integer")
    topics = config.get("topics") or []
    if not topics:
        errors.append("config.topics is empty")
    seen_ids: set[str] = set()
    topics_by_domain = {code: 0 for code in DOMAINS}
    for topic in topics:
        if not isinstance(topic, dict):
            errors.append("topic entry must be an object")
            continue
        topic_id = topic.get("id")
        if not isinstance(topic_id, str) or not topic_id.strip():
            errors.append(f"missing or invalid topic id: {topic_id!r}")
            continue
        if topic_id in seen_ids:
            errors.append(f"duplicate topic id: {topic_id!r}")
            continue
        seen_ids.add(topic_id)
        if not topic.get("label") or not topic.get("query"):
            errors.append(f"topic {topic_id} missing label or query")
        secondary = topic.get("secondary_domains") or []
        if (
            not isinstance(secondary, list)
            or any(not isinstance(domain, str) for domain in secondary)
            or len(set(secondary)) != len(secondary)
            or any(domain not in DOMAINS for domain in secondary)
            or topic.get("domain") in secondary
        ):
            errors.append(f"topic {topic_id} has invalid secondary_domains")
        topic_domain_list = topic_domains(topic)
        if not topic_domain_list:
            errors.append(f"topic {topic_id} has no valid domain")
            continue
        topics_by_domain[topic_domain_list[0]] += 1
        for provider in topic.get("providers") or []:
            if provider not in PROVIDERS:
                errors.append(f"topic {topic_id} declares unknown provider {provider!r}")
            if provider in BIOMEDICAL_PROVIDERS and "A" not in topic_domain_list:
                errors.append(
                    f"topic {topic_id} uses biomedical provider {provider} "
                    "without domain A relevance"
                )
    for code, count in topics_by_domain.items():
        if count == 0:
            errors.append(f"domain {code} has no topics")
    seen_reference_ids: set[str] = set()
    for reference in config.get("normative_references") or []:
        if not isinstance(reference, dict):
            errors.append("normative reference entry must be an object")
            continue
        raw_ref_id = reference.get("id")
        if not isinstance(raw_ref_id, str) or not raw_ref_id.strip():
            ref_id = "<missing or invalid id>"
            errors.append(f"normative reference has missing or invalid id: {raw_ref_id!r}")
        else:
            ref_id = raw_ref_id
            if ref_id in seen_reference_ids:
                errors.append(f"duplicate normative reference id: {ref_id!r}")
            seen_reference_ids.add(ref_id)
        if reference.get("source_class") not in (SOURCE_CLASS_NORMATIVE, SOURCE_CLASS_TECHNICAL):
            errors.append(f"normative reference {ref_id} must not be classified as scholarly literature")
        url = str(reference.get("url") or "")
        if not url.startswith("https://"):
            errors.append(f"normative reference {ref_id} missing official https url")
        for domain in reference.get("domains") or []:
            if not isinstance(domain, str) or domain not in DOMAINS:
                errors.append(f"normative reference {ref_id} has invalid domain {domain!r}")
    return errors
