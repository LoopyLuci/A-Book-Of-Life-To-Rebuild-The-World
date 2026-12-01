#!/usr/bin/env python3
"""
Plan the corpus toward its target size.

Reads planning/backlog.yaml and the published sidecars under sidecars/, then
reports each domain's published, planned and final counts against its target.
It never writes an entry. It says what is missing, what collides, and which
topics are next.

Errors (exit 1):
  - a planned slug is malformed, or repeats within its domain
  - a planned slug already exists as a published entry in the same domain
  - safety or difficulty is outside the schema enums
  - a published domain is missing from the backlog, or a backlog domain is
    neither one of the 16 domains nor a proposed domain
  - a domain's final count (published + planned) does not equal its target
  - the targets do not add up to target_total

Warnings:
  - the same title is planned or published under two slugs

Usage:
  python scripts/plan_topics.py                 # report
  python scripts/plan_topics.py --next 10       # the next 10 topics to research
  python scripts/plan_topics.py --json build/reports/plan.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
BACKLOG_PATH = ROOT / "planning" / "backlog.yaml"
SIDECARS_DIR = ROOT / "sidecars"
RESEARCH_DIR = ROOT / "research"
SCHEMA_PATH = ROOT / "schemas" / "sidecar.schema.json"
SIDECAR_SUFFIX = ".pnk.yaml"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from new_entry import VALID_DOMAINS  # noqa: E402

SLUG_RE = re.compile(r"^[a-z0-9-]+$")
SAFETY_ORDER = ["green", "yellow", "red"]


def schema_enums() -> tuple[set[str], set[str]]:
    """Safety and difficulty values, read from the schema so they cannot drift."""
    props = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))["properties"]
    return set(props["safety"]["enum"]), set(props["difficulty"]["enum"])


def load_backlog(path: Path = BACKLOG_PATH) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def load_published(sidecars_dir: Path = SIDECARS_DIR) -> dict[str, dict[str, str]]:
    """Map domain -> {slug: title} for every sidecar on disk."""
    found: dict[str, dict[str, str]] = {}
    for path in sorted(sidecars_dir.rglob(f"*{SIDECAR_SUFFIX}")):
        domain = path.relative_to(sidecars_dir).parts[0]
        slug = path.name[: -len(SIDECAR_SUFFIX)]
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        found.setdefault(domain, {})[slug] = str(data.get("title", ""))
    return found


def build_plan(
    backlog: dict,
    published: dict[str, dict[str, str]],
    safety_values: set[str],
    difficulty_values: set[str],
) -> dict:
    """Pure: check the backlog and return rows, issues and totals."""
    issues: list[dict] = []

    def issue(level: str, domain: str, slug: str, rule: str, message: str) -> None:
        issues.append({"level": level, "domain": domain, "slug": slug, "rule": rule, "message": message})

    approved = backlog.get("domains") or {}
    proposed = backlog.get("proposed_domains") or {}

    for domain in VALID_DOMAINS:
        if domain not in approved:
            issue("error", domain, "", "domain-missing", "published domain is missing from the backlog")
    for domain in published:
        if domain not in VALID_DOMAINS:
            issue("error", domain, "", "domain-unknown", "published entries sit under an unknown domain")

    title_owner: dict[str, str] = {}
    for domain, slugs in published.items():
        for slug, title in slugs.items():
            title_owner.setdefault(title.strip().lower(), f"{domain}/{slug}")

    rows: list[dict] = []
    groups = [("approved", d, cfg) for d, cfg in approved.items()]
    groups += [("proposed", d, cfg) for d, cfg in proposed.items()]

    for kind, domain, cfg in groups:
        cfg = cfg or {}
        if kind == "approved" and domain not in VALID_DOMAINS:
            issue("error", domain, "", "domain-unknown", "backlog domain is not one of the 16 domains")
        if kind == "proposed":
            if domain in VALID_DOMAINS:
                issue("error", domain, "", "domain-exists", "proposed domain already exists as a published domain")
            if cfg.get("status") != "proposed":
                issue("error", domain, "", "domain-status", "proposed domains must carry status: proposed")
        existing = published.get(domain, {}) if kind == "approved" else {}
        if kind == "proposed" and published.get(domain):
            issue("error", domain, "", "domain-unapproved", "entries are published under an unapproved domain")

        topics = cfg.get("topics") or []
        seen: set[str] = set()
        safety_counts: Counter[str] = Counter()
        difficulty_counts: Counter[str] = Counter()
        for item in topics:
            slug = str(item.get("slug", ""))
            title = str(item.get("title", "")).strip()
            safety = item.get("safety")
            difficulty = item.get("difficulty")
            if not SLUG_RE.match(slug):
                issue("error", domain, slug, "slug-format", "slug must match ^[a-z0-9-]+$")
            if slug in seen:
                issue("error", domain, slug, "slug-repeat", "slug is planned twice in this domain")
            seen.add(slug)
            if slug in existing:
                issue("error", domain, slug, "slug-published", f"already published as {existing[slug]!r}")
            if not title:
                issue("error", domain, slug, "title-missing", "title is empty")
            if safety not in safety_values:
                issue("error", domain, slug, "safety-enum", f"safety {safety!r} is not in the schema")
            if difficulty not in difficulty_values:
                issue("error", domain, slug, "difficulty-enum", f"difficulty {difficulty!r} is not in the schema")
            safety_counts[str(safety)] += 1
            difficulty_counts[str(difficulty)] += 1

            key = title.lower()
            owner = title_owner.get(key)
            if owner and owner != f"{domain}/{slug}":
                issue("warning", domain, slug, "title-repeat", f"title also used by {owner}")
            title_owner.setdefault(key, f"{domain}/{slug}")

        target = cfg.get("target")
        published_count = len(existing)
        planned_count = len(topics)
        final = published_count + planned_count
        if target is None:
            issue("error", domain, "", "target-missing", "domain has no target")
        elif final != target:
            issue(
                "error", domain, "", "target-mismatch",
                f"published {published_count} + planned {planned_count} = {final}, target is {target}",
            )

        rows.append({
            "domain": domain,
            "kind": kind,
            "published": published_count,
            "planned": planned_count,
            "final": final,
            "target": target,
            "gap": (target - final) if target is not None else None,
            "safety": {k: safety_counts.get(k, 0) for k in SAFETY_ORDER},
            "difficulty": dict(difficulty_counts),
            "topics": [
                {
                    "slug": str(t.get("slug", "")),
                    "title": str(t.get("title", "")),
                    "safety": t.get("safety"),
                    "difficulty": t.get("difficulty"),
                }
                for t in topics
            ],
        })

    target_total = backlog.get("target_total")
    sum_targets = sum(r["target"] for r in rows if r["kind"] == "approved" and r["target"] is not None)
    sum_proposed = sum(r["target"] for r in rows if r["kind"] == "proposed" and r["target"] is not None)
    if target_total is not None and sum_targets + sum_proposed != target_total:
        issue(
            "error", "*", "", "target-total",
            f"targets add to {sum_targets + sum_proposed}, target_total is {target_total}",
        )

    totals = {
        "published": sum(r["published"] for r in rows if r["kind"] == "approved"),
        "planned": sum(r["planned"] for r in rows),
        "final": sum(r["final"] for r in rows),
        "target_total": target_total,
    }
    return {"rows": rows, "issues": issues, "totals": totals}


def next_topics(backlog: dict, started: set[str], count: int) -> list[dict]:
    """
    Pick the next topics to research.

    Approved domains only. Domains with the biggest remaining gap go first.
    Within a domain, green topics go before yellow and red, because they carry
    less risk and reach review sooner; the backlog order breaks the rest.
    Topics with a research ledger already (started) are skipped.
    """
    candidates: list[tuple[int, int, int, dict]] = []
    for domain_index, (domain, cfg) in enumerate((backlog.get("domains") or {}).items()):
        cfg = cfg or {}
        topics = cfg.get("topics") or []
        pending = [t for t in topics if f"{domain}/{t.get('slug')}" not in started]
        gap = len(pending)
        for position, topic in enumerate(pending):
            safety_rank = SAFETY_ORDER.index(topic.get("safety")) if topic.get("safety") in SAFETY_ORDER else 9
            candidates.append((-gap, safety_rank, domain_index * 1000 + position, {"domain": domain, **topic}))
    candidates.sort(key=lambda c: c[:3])
    return [c[3] for c in candidates[:count]]


def started_topics(research_dir: Path = RESEARCH_DIR) -> set[str]:
    """Domain/slug keys that already have a research ledger."""
    if not research_dir.exists():
        return set()
    return {
        f"{p.parent.name}/{p.name[: -len('.yaml')]}"
        for p in research_dir.rglob("*.yaml")
        if p.parent != research_dir
    }


def print_report(plan: dict) -> None:
    print(f"{'Domain':<14}{'Kind':<10}{'Pub':>5}{'Plan':>6}{'Final':>7}{'Target':>8}{'Gap':>5}")
    for r in plan["rows"]:
        target = "-" if r["target"] is None else str(r["target"])
        gap = "-" if r["gap"] is None else str(r["gap"])
        print(f"{r['domain']:<14}{r['kind']:<10}{r['published']:>5}{r['planned']:>6}"
              f"{r['final']:>7}{target:>8}{gap:>5}")
    t = plan["totals"]
    print(f"\nPublished {t['published']} + planned {t['planned']} = {t['final']}"
          f" (target_total {t['target_total']})")
    waiting = [f"{r['domain']} ({r['planned']})" for r in plan["rows"] if r["kind"] == "proposed"]
    if waiting:
        print("Awaiting maintainer approval: " + ", ".join(waiting))
    for item in plan["issues"]:
        where = item["domain"] + (f"/{item['slug']}" if item["slug"] else "")
        print(f"  {item['level']:<8}{item['rule']:<18}{where}: {item['message']}")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--next", type=int, metavar="N", help="list the next N topics to research")
    parser.add_argument("--json", type=Path, help="write the plan to this JSON file")
    args = parser.parse_args()

    backlog = load_backlog()
    safety_values, difficulty_values = schema_enums()
    plan = build_plan(backlog, load_published(), safety_values, difficulty_values)

    if args.next:
        picks = next_topics(backlog, started_topics(), args.next)
        for topic in picks:
            print(f"{topic['domain']}/{topic['slug']}  {topic.get('safety')}  {topic.get('difficulty')}  {topic.get('title')}")
    else:
        print_report(plan)

    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote {args.json}")

    errors = [i for i in plan["issues"] if i["level"] == "error"]
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
