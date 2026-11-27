"""Tests for scripts/corpus_pipeline.py: the source gates, the sidecar, the Markdown skeleton and the flow."""

from __future__ import annotations

import copy
import re
import sys
from datetime import date
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import corpus_pipeline as cp  # noqa: E402
from corpus_quality import REQUIRED_SECTIONS  # noqa: E402

TODAY = date(2026, 11, 27)
TOPIC = {
    "domain": "survival",
    "slug": "making-fire",
    "title": "Making Fire",
    "difficulty": "novice",
    "safety": "yellow",
}


def good_ledger() -> dict:
    return {
        "topic": "survival/making-fire",
        "time_to_complete": "hours",
        "cost": "low",
        "hazards": ["Burns from sparks and hot tinder."],
        "sources": [
            {
                "title": "Field Manual A", "locator": "Printed edition, library catalogue entry",
                "license": "public-domain", "language": "en",
                "accessed": "2026-11-20", "confirmed": True, "supports": ["Procedure", "Safety Notes"],
            },
            {
                "title": "Guide B", "author": "Author B", "url": "https://example.org/b",
                "license": "CC-BY-4.0", "language": "en", "accessed": "2026-11-21",
                "confirmed": True, "supports": ["Overview", "Verification"],
            },
            {
                "title": "Techniques de production de feu", "author": "Wikipedia contributors",
                "url": "https://fr.wikipedia.org/wiki/Techniques_de_production_de_feu",
                "license": "CC-BY-SA-4.0", "language": "fr", "accessed": "2026-11-22",
                "confirmed": True, "supports": ["Procedure"],
            },
            {
                "title": "Field notes C", "locator": "Field notes kept by the project",
                "license": "field-tested", "language": "en",
                "accessed": "2026-11-23", "confirmed": True, "supports": ["Materials & Tools"],
            },
        ],
    }


def rules(issues: list[dict], level: str = "error") -> set[str]:
    return {i["rule"] for i in issues if i["level"] == level}


def check(ledger: dict, topic: dict = TOPIC, **kwargs) -> list[dict]:
    return cp.check_ledger(ledger, topic, TODAY, **kwargs)


def test_good_ledger_passes_every_gate():
    assert rules(check(good_ledger())) == set()


def test_fewer_than_four_sources_fails():
    ledger = good_ledger()
    ledger["sources"] = ledger["sources"][:3]
    assert "sources-count" in rules(check(ledger))


def test_a_non_english_source_with_a_url_is_required():
    ledger = good_ledger()
    ledger["sources"][2]["language"] = "en"
    assert "sources-language" in rules(check(ledger))


def test_licence_must_be_on_the_allowed_list():
    ledger = good_ledger()
    ledger["sources"][1]["license"] = "proprietary"
    assert "sources-licence" in rules(check(ledger))


def test_every_source_must_be_confirmed_as_opened():
    ledger = good_ledger()
    ledger["sources"][1]["confirmed"] = False
    assert "sources-unconfirmed" in rules(check(ledger))


def test_accessed_date_is_required_and_cannot_be_in_the_future():
    ledger = good_ledger()
    del ledger["sources"][0]["accessed"]
    assert "sources-accessed" in rules(check(ledger))

    ledger = good_ledger()
    ledger["sources"][0]["accessed"] = "2027-01-01"
    assert "sources-accessed" in rules(check(ledger))


def test_accessed_date_accepts_a_real_yaml_date():
    ledger = good_ledger()
    ledger["sources"][0]["accessed"] = date(2026, 11, 20)
    assert rules(check(ledger)) == set()


def test_a_source_without_a_url_needs_a_locator():
    ledger = good_ledger()
    del ledger["sources"][1]["url"]
    assert "sources-locator" in rules(check(ledger))

    ledger["sources"][1]["locator"] = "ISBN 978-0-00-000000-0"
    assert rules(check(ledger)) == set()


def test_malformed_url_fails():
    ledger = good_ledger()
    ledger["sources"][1]["url"] = "example.org/b"
    assert "sources-url" in rules(check(ledger))


def test_duplicate_url_fails():
    ledger = good_ledger()
    ledger["sources"][1]["url"] = ledger["sources"][2]["url"]
    assert "sources-duplicate" in rules(check(ledger))


def test_language_must_be_a_two_letter_code():
    ledger = good_ledger()
    ledger["sources"][2]["language"] = "fra"
    assert "sources-language-code" in rules(check(ledger))


def test_supports_must_name_real_sections():
    ledger = good_ledger()
    ledger["sources"][1]["supports"] = ["Introduction"]
    assert "sources-supports" in rules(check(ledger))


def test_every_source_must_say_what_it_supports():
    ledger = good_ledger()
    ledger["sources"][1]["supports"] = []
    assert "sources-supports" in rules(check(ledger))


def test_procedure_needs_a_source():
    ledger = good_ledger()
    ledger["sources"][0]["supports"] = ["Safety Notes"]
    ledger["sources"][2]["supports"] = ["Overview"]
    assert "evidence-procedure" in rules(check(ledger))


def test_yellow_and_red_need_a_hazards_list():
    ledger = good_ledger()
    ledger["hazards"] = []
    assert "safety-hazards" in rules(check(ledger))
    red = dict(TOPIC, safety="red")
    assert "safety-hazards" in rules(check(good_ledger() | {"hazards": []}, red))


def test_yellow_and_red_need_a_source_for_safety_notes():
    ledger = good_ledger()
    ledger["sources"][0]["supports"] = ["Procedure"]
    assert "evidence-safety" in rules(check(ledger))


def test_green_topics_need_neither_hazards_nor_safety_evidence():
    ledger = good_ledger()
    ledger["hazards"] = []
    ledger["sources"][0]["supports"] = ["Procedure"]
    green = dict(TOPIC, safety="green")
    assert rules(check(ledger, green)) == set()


def test_ledger_topic_must_match_the_planned_topic():
    ledger = good_ledger()
    ledger["topic"] = "survival/something-else"
    assert "topic-key" in rules(check(ledger))


def test_offline_check_does_not_probe_urls():
    def boom(url):
        raise AssertionError("offline check must not probe " + url)

    assert rules(check(good_ledger(), online=False, probe=boom)) == set()


def test_online_check_reports_unreachable_and_error_urls():
    assert "url-unreachable" in rules(check(good_ledger(), online=True, probe=lambda u: None))
    assert "url-unreachable" in rules(check(good_ledger(), online=True, probe=lambda u: 404))
    assert rules(check(good_ledger(), online=True, probe=lambda u: 200)) == set()


def test_a_site_that_refuses_scripts_is_a_warning_not_an_error():
    issues = check(good_ledger(), online=True, probe=lambda u: 403)
    assert rules(issues) == set()
    assert "url-blocked" in rules(issues, level="warning")


def test_sidecar_sources_keep_only_schema_fields():
    sidecar = cp.build_sidecar(good_ledger(), TOPIC, "pnk:01HZX0K8J9Q7R3VY6T2M4B8N1P/survival/making-fire")
    allowed = {"title", "author", "url", "license", "language"}
    for source in sidecar["sources"]:
        assert set(source) <= allowed
    assert "supports" not in str(sidecar["sources"])


def test_sidecar_takes_identity_and_safety_from_the_backlog():
    pnk = "pnk:01HZX0K8J9Q7R3VY6T2M4B8N1P/survival/making-fire"
    sidecar = cp.build_sidecar(good_ledger(), TOPIC, pnk)
    assert sidecar["id"] == pnk
    assert (sidecar["domain"], sidecar["difficulty"], sidecar["safety"]) == ("survival", "novice", "yellow")
    assert sidecar["verification"] == {"status": "draft"}
    assert sidecar["hazards"] == good_ledger()["hazards"]


def test_sidecar_matches_the_schema():
    from new_entry import new_pnk

    sidecar = cp.build_sidecar(good_ledger(), TOPIC, new_pnk("survival", "making-fire"))
    assert cp.schema_errors(sidecar) == []


def test_markdown_skeleton_follows_the_standard_layout():
    sidecar = cp.build_sidecar(good_ledger(), TOPIC, "pnk:01HZX0K8J9Q7R3VY6T2M4B8N1P/survival/making-fire")
    text = cp.render_markdown(sidecar)
    lines = text.splitlines()
    assert lines[0] == "# Making Fire"
    assert "> **Domain:** survival | **Difficulty:** novice | **Safety:** yellow" in lines
    assert [ln[3:] for ln in lines if ln.startswith("## ")] == REQUIRED_SECTIONS
    assert "TODO" in text


def test_markdown_carries_no_urls_and_lists_every_source_once():
    sidecar = cp.build_sidecar(good_ledger(), TOPIC, "pnk:01HZX0K8J9Q7R3VY6T2M4B8N1P/survival/making-fire")
    text = cp.render_markdown(sidecar)
    assert "http" not in text
    sources_part = text.split("## Sources", 1)[1]
    assert sum(1 for ln in sources_part.splitlines() if ln.startswith("- ")) == len(sidecar["sources"])


def test_brief_names_the_topic_and_the_safety_rules():
    text = cp.render_brief(TOPIC, "research/survival/making-fire.yaml")
    assert "survival/making-fire" in text
    assert "corpus_pipeline.py check survival/making-fire" in text
    assert "hazards list" in text
    assert "Safety Notes needs cover" in text
    green = cp.render_brief(dict(TOPIC, safety="green"), "research/survival/making-fire.yaml")
    assert "hazards list" not in green


def test_find_topic_reads_approved_and_proposed_domains():
    backlog = {
        "domains": {"survival": {"target": 1, "topics": [{"slug": "making-fire", "title": "Making Fire",
                                                           "safety": "yellow", "difficulty": "novice"}]}},
        "proposed_domains": {"textiles": {"status": "proposed", "target": 1, "topics": [
            {"slug": "hand-spinning", "title": "Hand Spinning", "safety": "green", "difficulty": "novice"}]}},
    }
    assert cp.find_topic(backlog, "survival/making-fire")["title"] == "Making Fire"
    assert cp.find_topic(backlog, "textiles/hand-spinning")["domain"] == "textiles"


def test_find_topic_rejects_unknown_topics():
    with pytest.raises(SystemExit):
        cp.find_topic({"domains": {}}, "survival/nope")
    with pytest.raises(SystemExit):
        cp.find_topic({"domains": {}}, "notadomain/x")
    with pytest.raises(SystemExit):
        cp.split_key("no-slash-here")


@pytest.fixture
def sandbox(tmp_path: Path, monkeypatch):
    """Point the pipeline at a temporary repo layout, with the one backlog topic."""
    backlog = {
        "target_total": 1,
        "domains": {"survival": {"target": 1, "topics": [{
            "slug": "making-fire", "title": "Making Fire", "safety": "yellow", "difficulty": "novice",
        }]}},
    }
    monkeypatch.setattr(cp, "load_backlog", lambda: backlog)
    monkeypatch.setattr(cp, "RESEARCH_DIR", tmp_path / "research")
    monkeypatch.setattr(cp, "BUILD_DIR", tmp_path / "build")
    monkeypatch.setattr(cp, "DOMAINS_DIR", tmp_path / "domains")
    monkeypatch.setattr(cp, "SIDECARS_DIR", tmp_path / "sidecars")
    ledger_file = tmp_path / "research" / "survival" / "making-fire.yaml"
    ledger_file.parent.mkdir(parents=True)
    ledger_file.write_text(yaml.safe_dump(good_ledger(), sort_keys=False, allow_unicode=True), encoding="utf-8")
    return tmp_path


def test_flow_brief_check_scaffold_then_refuses_to_overwrite(sandbox: Path):
    assert cp.main(["brief", "survival/making-fire"]) == 0
    assert (sandbox / "build" / "survival" / "making-fire" / "brief.md").exists()

    assert cp.main(["check", "survival/making-fire", "--offline"]) == 0
    assert (sandbox / "build" / "survival" / "making-fire" / "check.json").exists()

    assert cp.main(["scaffold", "survival/making-fire", "--offline"]) == 0
    sidecar_file = sandbox / "sidecars" / "survival" / "making-fire.pnk.yaml"
    md_file = sandbox / "domains" / "survival" / "making-fire.md"
    assert sidecar_file.exists() and md_file.exists()
    assert "TODO" in md_file.read_text(encoding="utf-8")
    sidecar = yaml.safe_load(sidecar_file.read_text(encoding="utf-8"))
    assert cp.schema_errors(sidecar) == []

    assert cp.main(["scaffold", "survival/making-fire", "--offline"]) == 1


def test_scaffold_writes_nothing_when_the_ledger_fails(sandbox: Path):
    ledger_file = sandbox / "research" / "survival" / "making-fire.yaml"
    ledger = good_ledger()
    ledger["sources"][1]["confirmed"] = False
    ledger_file.write_text(yaml.safe_dump(ledger, sort_keys=False), encoding="utf-8")

    assert cp.main(["scaffold", "survival/making-fire", "--offline"]) == 1
    assert not (sandbox / "sidecars").exists()
    assert not (sandbox / "domains").exists()


def test_check_without_a_ledger_says_so(sandbox: Path):
    (sandbox / "research" / "survival" / "making-fire.yaml").unlink()
    assert cp.main(["check", "survival/making-fire", "--offline"]) == 1


def test_a_copy_of_the_good_ledger_is_not_mutated_by_scaffolding():
    ledger = good_ledger()
    before = copy.deepcopy(ledger)
    cp.build_sidecar(ledger, TOPIC, "pnk:01HZX0K8J9Q7R3VY6T2M4B8N1P/survival/making-fire")
    assert ledger == before
