"""Tests for scripts/plan_topics.py: the backlog arithmetic, collisions and next-topic order."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import plan_topics as pt  # noqa: E402
from new_entry import VALID_DOMAINS  # noqa: E402

SAFETY = {"green", "yellow", "red"}
DIFFICULTY = {"novice", "apprentice", "journeyman", "master"}


def empty_backlog(**overrides) -> dict:
    """A backlog that is clean: all 16 domains, no topics, zero targets."""
    domains = {d: {"target": 0, "topics": []} for d in sorted(VALID_DOMAINS)}
    backlog = {"target_total": 0, "domains": domains}
    backlog.update(overrides)
    return backlog


def with_topics(backlog: dict, domain: str, target: int, topics: list[dict]) -> dict:
    backlog["domains"][domain] = {"target": target, "topics": topics}
    backlog["target_total"] = sum(cfg["target"] for cfg in backlog["domains"].values())
    return backlog


def topic(slug: str, title: str | None = None, safety: str = "green", difficulty: str = "novice") -> dict:
    return {"slug": slug, "title": title or slug.replace("-", " ").title(), "safety": safety, "difficulty": difficulty}


def errors(plan: dict) -> set[str]:
    return {i["rule"] for i in plan["issues"] if i["level"] == "error"}


def build(backlog: dict, published: dict | None = None) -> dict:
    return pt.build_plan(backlog, published or {}, SAFETY, DIFFICULTY)


def test_clean_backlog_has_no_issues():
    plan = build(empty_backlog())
    assert plan["issues"] == []
    assert plan["totals"]["final"] == 0


def test_planned_topics_add_to_the_target():
    backlog = with_topics(empty_backlog(), "survival", 2, [topic("a-thing"), topic("b-thing")])
    plan = build(backlog)
    assert errors(plan) == set()
    row = next(r for r in plan["rows"] if r["domain"] == "survival")
    assert (row["published"], row["planned"], row["final"], row["gap"]) == (0, 2, 2, 0)


def test_planned_slug_that_is_already_published_collides():
    backlog = with_topics(empty_backlog(), "survival", 2, [topic("making-fire"), topic("water-filter")])
    published = {"survival": {"making-fire": "Making Fire"}}
    assert "slug-published" in errors(build(backlog, published))


def test_repeated_slug_within_a_domain_is_an_error():
    backlog = with_topics(empty_backlog(), "survival", 2, [topic("same"), topic("same", "Other Title")])
    assert "slug-repeat" in errors(build(backlog))


def test_malformed_slug_is_an_error():
    backlog = with_topics(empty_backlog(), "survival", 1, [topic("Not_Valid")])
    assert "slug-format" in errors(build(backlog))


def test_safety_and_difficulty_must_be_schema_values():
    backlog = with_topics(empty_backlog(), "survival", 2, [
        topic("amber-topic", safety="amber"),
        topic("expert-topic", difficulty="wizard"),
    ])
    found = errors(build(backlog))
    assert {"safety-enum", "difficulty-enum"} <= found


def test_target_mismatch_is_an_error():
    backlog = with_topics(empty_backlog(), "survival", 5, [topic("only-one")])
    assert "target-mismatch" in errors(build(backlog))


def test_targets_must_add_to_target_total():
    backlog = with_topics(empty_backlog(), "survival", 2, [topic("a-thing"), topic("b-thing")])
    backlog["target_total"] = 500
    assert "target-total" in errors(build(backlog))


def test_a_published_domain_missing_from_the_backlog_is_an_error():
    backlog = empty_backlog()
    del backlog["domains"]["water"]
    assert "domain-missing" in errors(build(backlog))


def test_proposed_domain_must_carry_proposed_status_and_be_new():
    backlog = empty_backlog(proposed_domains={
        "textiles": {"status": "approved", "target": 1, "topics": [topic("hand-spinning")]},
        "water": {"status": "proposed", "target": 1, "topics": [topic("other-water")]},
    })
    backlog["target_total"] = 2
    found = errors(build(backlog))
    assert "domain-status" in found
    assert "domain-exists" in found


def test_proposed_domain_is_counted_but_listed_apart():
    backlog = empty_backlog(proposed_domains={
        "textiles": {"status": "proposed", "target": 1, "topics": [topic("hand-spinning")]},
    })
    backlog["target_total"] = 1
    plan = build(backlog)
    assert errors(plan) == set()
    kinds = {r["domain"]: r["kind"] for r in plan["rows"]}
    assert kinds["textiles"] == "proposed"
    assert kinds["survival"] == "approved"


def test_repeated_title_across_domains_is_only_a_warning():
    backlog = with_topics(empty_backlog(), "survival", 1, [topic("shared-one", "Shared Title")])
    backlog = with_topics(backlog, "water", 1, [topic("shared-two", "Shared Title")])
    plan = build(backlog)
    assert "title-repeat" in {i["rule"] for i in plan["issues"] if i["level"] == "warning"}
    assert "title-repeat" not in errors(plan)


def test_next_topics_take_the_biggest_gap_first_and_green_before_red():
    backlog = with_topics(empty_backlog(), "survival", 3, [
        topic("red-one", safety="red"),
        topic("green-one", safety="green"),
        topic("yellow-one", safety="yellow"),
    ])
    backlog = with_topics(backlog, "water", 1, [topic("water-one")])
    picks = pt.next_topics(backlog, started=set(), count=4)
    assert [f"{p['domain']}/{p['slug']}" for p in picks] == [
        "survival/green-one",
        "survival/yellow-one",
        "survival/red-one",
        "water/water-one",
    ]


def test_next_topics_skip_topics_that_already_have_a_ledger():
    backlog = with_topics(empty_backlog(), "survival", 2, [topic("green-one"), topic("yellow-one", safety="yellow")])
    picks = pt.next_topics(backlog, started={"survival/green-one"}, count=5)
    assert [p["slug"] for p in picks] == ["yellow-one"]


def test_started_topics_reads_ledgers_by_domain(tmp_path: Path):
    (tmp_path / "survival").mkdir()
    (tmp_path / "survival" / "making-fire.yaml").write_text("topic: survival/making-fire\n", encoding="utf-8")
    (tmp_path / "loose.yaml").write_text("", encoding="utf-8")
    assert pt.started_topics(tmp_path) == {"survival/making-fire"}


def test_started_topics_is_empty_without_a_research_folder(tmp_path: Path):
    assert pt.started_topics(tmp_path / "missing") == set()


def test_load_published_reads_titles_by_domain(tmp_path: Path):
    (tmp_path / "water").mkdir()
    (tmp_path / "water" / "biosand-filter.pnk.yaml").write_text(
        "id: pnk:x\ntitle: Biosand Filter\ndomain: water\n", encoding="utf-8")
    assert pt.load_published(tmp_path) == {"water": {"biosand-filter": "Biosand Filter"}}


@pytest.mark.parametrize("domain", sorted(VALID_DOMAINS))
def test_every_published_domain_needs_a_backlog_entry(domain: str):
    backlog = empty_backlog()
    del backlog["domains"][domain]
    assert "domain-missing" in errors(build(backlog))
