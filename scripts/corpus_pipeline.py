#!/usr/bin/env python3
"""
Turn a planned topic into an entry, one gate at a time.

The pipeline does not write knowledge. It enforces the paperwork that makes
knowledge checkable: a research ledger that names each source, which sections
it supports, and that a person or agent opened it. Only a ledger that passes
the gates becomes a sidecar and a Markdown skeleton, and the audit then checks
the finished pair.

Stages, in order, for one planned topic (domain/slug from planning/backlog.yaml):

  brief     write the research brief to build/research/<domain>/<slug>/brief.md
  check     read research/<domain>/<slug>.yaml and apply the source gates
  scaffold  after a passing check, write the sidecar and a Markdown skeleton
  audit     validate the schema and run corpus_quality on the entry

Gates that check can enforce without the network: the source count and
languages, licences, URL shape, duplicate URLs, dates, the attestation that each
source was opened, sections covered, and hazards for yellow and red entries.
With the network (the default), check also confirms each URL answers. Whether
a source really says what the ledger claims is not something a script can
decide. That attestation belongs to the person or agent who opened the source.

Usage:
  python scripts/corpus_pipeline.py brief survival/making-fire
  python scripts/corpus_pipeline.py check survival/making-fire [--offline]
  python scripts/corpus_pipeline.py scaffold survival/making-fire [--offline]
  python scripts/corpus_pipeline.py audit survival/making-fire
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import UTC, date, datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
BACKLOG_PATH = ROOT / "planning" / "backlog.yaml"
RESEARCH_DIR = ROOT / "research"
BUILD_DIR = ROOT / "build" / "research"
DOMAINS_DIR = ROOT / "domains"
SIDECARS_DIR = ROOT / "sidecars"
SIDECAR_SUFFIX = ".pnk.yaml"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from corpus_quality import ALLOWED_LICENCES, MIN_SOURCES, REQUIRED_SECTIONS  # noqa: E402
from corpus_quality import run as audit_run  # noqa: E402
from new_entry import NOTICE, VALID_DOMAINS  # noqa: E402
from plan_topics import load_backlog  # noqa: E402
from ulid import new_pnk  # noqa: E402
from validate import load_schema  # noqa: E402

LANGUAGE_RE = re.compile(r"^[a-z]{2}$")
URL_RE = re.compile(r"^https?://\S+$")
ELEVATED_SAFETY = {"yellow", "red"}
# Statuses a site uses to refuse scripts while the page is still there for people.
BOT_BLOCK_STATUSES = {401, 403, 429}

# Sidecar fields the ledger may set. Anything else in the ledger is ignored.
PASSTHROUGH_FIELDS = [
    "tags", "time_to_complete", "cost", "hazards", "yield", "season", "storage",
    "resource_budget", "lifespan", "maintenance", "limits", "prerequisites",
    "materials_required", "tools_required", "links", "geographic_applicability",
    "language", "media",
]
SIDECAR_DEFAULTS = {
    "time_to_complete": "hours",
    "cost": "low",
    "hazards": [],
    "yield": "",
    "season": "",
    "storage": "",
    "resource_budget": {"batch": "", "labor_hours": 0, "energy_kwh": 0, "water_liters": 0},
    "lifespan": "",
    "maintenance": "",
    "limits": [],
    "prerequisites": [],
    "materials_required": [],
    "tools_required": [],
    "links": [],
    "geographic_applicability": ["universal"],
    "language": "en",
    "media": [],
}
SOURCE_SIDECAR_FIELDS = ("title", "author", "url", "license", "language")


def issue(level: str, rule: str, message: str) -> dict:
    return {"level": level, "rule": rule, "message": message}


def as_date(value) -> date | None:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError:
            return None
    return None


def probe_url(url: str, timeout: float = 20.0) -> int | None:
    """Return the HTTP status for url, or None when it cannot be reached."""
    request = urllib.request.Request(url, headers={"User-Agent": "abook-corpus-check/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status
    except urllib.error.HTTPError as exc:
        return exc.code
    except (urllib.error.URLError, TimeoutError, OSError):
        return None


def check_ledger(
    ledger: dict,
    topic: dict,
    today: date,
    *,
    online: bool = False,
    probe=probe_url,
) -> list[dict]:
    """Apply the source gates to a research ledger. Returns issues; no errors means ready."""
    issues: list[dict] = []
    key = f"{topic['domain']}/{topic['slug']}"
    if ledger.get("topic") != key:
        issues.append(issue("error", "topic-key", f"ledger topic is {ledger.get('topic')!r}, expected {key!r}"))

    safety = topic.get("safety")
    if safety in ELEVATED_SAFETY:
        hazards = ledger.get("hazards")
        if not isinstance(hazards, list) or not hazards:
            issues.append(issue("error", "safety-hazards", f"safety {safety!r} needs a hazards list"))

    sources = ledger.get("sources") or []
    if len(sources) < MIN_SOURCES:
        issues.append(issue("error", "sources-count", f"{len(sources)} sources; the standard needs {MIN_SOURCES}"))
    if not any(s.get("language") not in (None, "en") and s.get("url") for s in sources):
        issues.append(issue("error", "sources-language", "no source with a URL in a language other than English"))

    seen_urls: set[str] = set()
    covered: set[str] = set()
    for source in sources:
        name = source.get("title") or "(untitled)"
        if not source.get("title"):
            issues.append(issue("error", "sources-title", "a source has no title"))

        licence = source.get("license")
        if licence not in ALLOWED_LICENCES:
            issues.append(issue("error", "sources-licence", f"{name!r} has licence {licence!r}, not permitted"))

        language = str(source.get("language") or "")
        if not LANGUAGE_RE.match(language):
            issues.append(issue("error", "sources-language-code", f"{name!r} needs a two-letter ISO 639-1 language, got {language!r}"))

        url = source.get("url")
        if url:
            if not URL_RE.match(url):
                issues.append(issue("error", "sources-url", f"{name!r} has a malformed URL {url!r}"))
            elif url in seen_urls:
                issues.append(issue("error", "sources-duplicate", f"{name!r} repeats a URL already listed"))
            seen_urls.add(url)
        elif not str(source.get("locator") or "").strip():
            issues.append(issue(
                "error", "sources-locator",
                f"{name!r} has no URL, so it needs a locator (ISBN, catalogue number or archive reference)",
            ))

        accessed = as_date(source.get("accessed"))
        if accessed is None:
            issues.append(issue("error", "sources-accessed", f"{name!r} needs an accessed date (YYYY-MM-DD)"))
        elif accessed > today:
            issues.append(issue("error", "sources-accessed", f"{name!r} has an accessed date in the future"))

        if source.get("confirmed") is not True:
            issues.append(issue(
                "error", "sources-unconfirmed",
                f"{name!r} is not confirmed: open it, check the claims it supports, then set confirmed: true",
            ))

        supports = source.get("supports") or []
        if not supports:
            issues.append(issue("error", "sources-supports", f"{name!r} lists no sections it supports"))
        unknown = [s for s in supports if s not in REQUIRED_SECTIONS]
        if unknown:
            issues.append(issue("error", "sources-supports", f"{name!r} names unknown sections {unknown}"))
        covered.update(supports)

    if "Procedure" not in covered:
        issues.append(issue("error", "evidence-procedure", "no source supports the Procedure"))
    if safety in ELEVATED_SAFETY and "Safety Notes" not in covered:
        issues.append(issue("error", "evidence-safety", f"safety {safety!r} needs a source for Safety Notes"))

    if online:
        for url in sorted(seen_urls):
            status = probe(url)
            if status is None:
                issues.append(issue("error", "url-unreachable", f"{url} could not be reached"))
            elif status in BOT_BLOCK_STATUSES:
                # Sites often refuse scripted requests while serving people. The
                # source's confirmed attestation covers it; this only records it.
                issues.append(issue(
                    "warning", "url-blocked",
                    f"{url} answered HTTP {status} to the automated check; confirm it by hand",
                ))
            elif status >= 400:
                issues.append(issue("error", "url-unreachable", f"{url} answered HTTP {status}"))
    return issues


def build_sidecar(ledger: dict, topic: dict, pnk: str) -> dict:
    """The sidecar for a passing ledger: schema fields only, sources cleaned."""
    sidecar: dict = {
        "id": pnk,
        "title": topic["title"],
        "domain": topic["domain"],
        "tags": [topic["slug"]],
        "difficulty": topic["difficulty"],
        "safety": topic["safety"],
    }
    for field_name, default in SIDECAR_DEFAULTS.items():
        sidecar[field_name] = copy.deepcopy(default)
    for field_name in PASSTHROUGH_FIELDS:
        if field_name in ledger:
            sidecar[field_name] = ledger[field_name]
    sidecar["sources"] = [
        {name: source[name] for name in SOURCE_SIDECAR_FIELDS if source.get(name)}
        for source in ledger.get("sources") or []
    ]
    sidecar["verification"] = {"status": "draft"}
    return sidecar


def render_markdown(sidecar: dict) -> str:
    """A Markdown skeleton in the standard layout. TODO markers keep the audit red until written."""
    lines = [
        f"# {sidecar['title']}",
        "",
        f"> **Domain:** {sidecar['domain']} | **Difficulty:** {sidecar['difficulty']} | **Safety:** {sidecar['safety']}",
        "",
        NOTICE,
        "",
        "## Overview",
        "",
        "TODO: write the overview.",
        "",
        "## Prerequisites",
        "",
        "TODO: list the prerequisites, or write None.",
        "",
        "## Materials & Tools",
        "",
        "TODO: list the materials and tools.",
        "",
        "## Procedure",
        "",
        "TODO: write the numbered steps.",
        "",
        "## Safety Notes",
        "",
        "TODO: state the hazards and the training, equipment and supervision the work needs.",
        "",
        "## Verification",
        "",
        f"- **Status:** {sidecar['verification']['status']}",
        "- **Tested by:** —",
        "- **Date:** —",
        "",
        "## Sources",
        "",
    ]
    for source in sidecar["sources"]:
        lines.append(f"- {source['title']} ({source['license']}, {source.get('language', 'en')})")
    return "\n".join(lines) + "\n"


def render_brief(topic: dict, ledger_rel: str) -> str:
    safety = topic["safety"]
    elevated = safety in ELEVATED_SAFETY
    lines = [
        f"# Research brief: {topic['title']}",
        "",
        f"- **Topic:** {topic['domain']}/{topic['slug']}",
        f"- **Difficulty:** {topic['difficulty']}",
        f"- **Safety:** {safety}",
        "",
        "## Write these sections, in this order",
        "",
    ]
    lines += [f"{i}. {name}" for i, name in enumerate(REQUIRED_SECTIONS, 1)]
    lines += [
        "",
        "## Sources",
        "",
        f"- At least {MIN_SOURCES} sources. At least one in a language other than English, with a URL.",
        "- Licences allowed: " + ", ".join(sorted(ALLOWED_LICENCES)) + ".",
        "- Open every source. Check each claim it is listed for. Set `confirmed: true` only after doing so.",
        "- Do not list a source you did not open. Do not invent a URL, a title or a locator.",
        "- A source with no URL (a printed book, say) needs a `locator`: an ISBN, catalogue number or archive reference.",
        "- Each source lists the sections it `supports`. Procedure needs cover."
        + (" Safety Notes needs cover too, and the entry needs a hazards list." if elevated else ""),
        "",
        "## Steps",
        "",
        f"1. Write the research ledger at `{ledger_rel}`.",
        f"2. `python scripts/corpus_pipeline.py check {topic['domain']}/{topic['slug']}`",
        f"3. `python scripts/corpus_pipeline.py scaffold {topic['domain']}/{topic['slug']}`",
        "4. Replace every TODO in the Markdown with written content. Use only what the sources support.",
        f"5. `python scripts/corpus_pipeline.py audit {topic['domain']}/{topic['slug']}`",
        "",
        "## Ledger template",
        "",
        "```yaml",
        f"topic: {topic['domain']}/{topic['slug']}",
        "tags: [" + topic["slug"] + "]",
        "time_to_complete: hours        # minutes | hours | days | weeks | months",
        "cost: low                      # low | medium | high",
        "hazards: []                    # required when safety is yellow or red",
        "sources:",
        "  - title: Source title",
        "    author: Optional author",
        "    url: https://example.org/page   # or, with no URL, a locator below",
        "    locator: ISBN or catalogue reference",
        "    license: CC-BY-SA-4.0",
        "    language: fr",
        "    accessed: 2026-01-31",
        "    confirmed: false            # set true only after opening it and checking the claims",
        "    supports: [Procedure, Safety Notes]",
        "```",
        "",
    ]
    return "\n".join(lines)


def schema_errors(sidecar: dict) -> list[str]:
    validator = load_schema()
    return [
        f"{'/'.join(str(p) for p in err.path) or '(root)'}: {err.message}"
        for err in validator.iter_errors(sidecar)
    ]


def find_topic(backlog: dict, key: str) -> dict:
    domain, _, slug = key.partition("/")
    if domain not in VALID_DOMAINS and domain not in (backlog.get("proposed_domains") or {}):
        raise SystemExit(f"unknown domain {domain!r}")
    group = (backlog.get("domains") or {}).get(domain) or (backlog.get("proposed_domains") or {}).get(domain) or {}
    for item in group.get("topics") or []:
        if item.get("slug") == slug:
            return {"domain": domain, **item}
    raise SystemExit(f"{key} is not in planning/backlog.yaml")


def rel(path: Path) -> str:
    """Repo-relative path for messages; the absolute path when outside the repo (tests)."""
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def ledger_path(domain: str, slug: str) -> Path:
    return RESEARCH_DIR / domain / f"{slug}.yaml"


def build_path(domain: str, slug: str) -> Path:
    return BUILD_DIR / domain / slug


def sidecar_path(domain: str, slug: str) -> Path:
    return SIDECARS_DIR / domain / f"{slug}{SIDECAR_SUFFIX}"


def markdown_path(domain: str, slug: str) -> Path:
    return DOMAINS_DIR / domain / f"{slug}.md"


def print_issues(issues: list[dict]) -> None:
    for item in issues:
        print(f"  {item['level']:<8}{item['rule']:<22}{item['message']}")


def cmd_brief(args) -> int:
    domain, slug = split_key(args.key)
    topic = find_topic(load_backlog(), args.key)
    target = build_path(domain, slug) / "brief.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render_brief(topic, rel(ledger_path(domain, slug))), encoding="utf-8")
    print(f"Wrote {target}")
    return 0


def cmd_check(args) -> int:
    domain, slug = split_key(args.key)
    topic = find_topic(load_backlog(), args.key)
    path = ledger_path(domain, slug)
    if not path.exists():
        print(f"No research ledger at {rel(path)}. Run the brief first.")
        return 1
    ledger = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    issues = check_ledger(ledger, topic, datetime.now(tz=UTC).astimezone().date(), online=not args.offline)
    errors = [i for i in issues if i["level"] == "error"]
    report = build_path(domain, slug) / "check.json"
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(json.dumps({"ready": not errors, "issues": issues}, indent=2, ensure_ascii=False) + "\n",
                      encoding="utf-8")
    print(f"{args.key}: {'ready' if not errors else 'not ready'} ({len(errors)} error(s))")
    print_issues(issues)
    return 1 if errors else 0


def cmd_scaffold(args) -> int:
    domain, slug = split_key(args.key)
    topic = find_topic(load_backlog(), args.key)
    sidecar_file, md_file = sidecar_path(domain, slug), markdown_path(domain, slug)
    if sidecar_file.exists() or md_file.exists():
        print("Entry files already exist; refusing to overwrite.")
        return 1
    ledger = yaml.safe_load(ledger_path(domain, slug).read_text(encoding="utf-8")) or {}
    issues = check_ledger(ledger, topic, datetime.now(tz=UTC).astimezone().date(), online=not args.offline)
    if any(i["level"] == "error" for i in issues):
        print("The ledger does not pass check; nothing was written.")
        print_issues(issues)
        return 1
    sidecar = build_sidecar(ledger, topic, new_pnk(domain, slug))
    errors = schema_errors(sidecar)
    if errors:
        print("The sidecar does not match the schema; nothing was written.")
        for line in errors:
            print(f"  {line}")
        return 1
    sidecar_file.parent.mkdir(parents=True, exist_ok=True)
    md_file.parent.mkdir(parents=True, exist_ok=True)
    with sidecar_file.open("w", encoding="utf-8") as f:
        yaml.safe_dump(sidecar, f, sort_keys=False, allow_unicode=True)
    md_file.write_text(render_markdown(sidecar), encoding="utf-8")
    print(f"Wrote {rel(sidecar_file)} and {rel(md_file)}")
    print(f"Next: replace the TODO lines, then run audit {args.key}")
    return 0


def cmd_audit(args) -> int:
    domain, slug = split_key(args.key)
    sidecar_file = sidecar_path(domain, slug)
    if not sidecar_file.exists():
        print(f"No sidecar for {args.key}.")
        return 1
    sidecar = yaml.safe_load(sidecar_file.read_text(encoding="utf-8")) or {}
    failures = [f"schema: {line}" for line in schema_errors(sidecar)]
    issues, checked = audit_run(domain, slug)
    if checked == 0:
        failures.append("corpus_quality found no entry")
    failures += [f"{i.rule}: {i.message}" for i in issues if i.level == "error"]
    warnings = [i for i in issues if i.level == "warning"]
    for line in failures:
        print(f"  error   {line}")
    for i in warnings:
        print(f"  warning {i.rule}: {i.message}")
    print(f"{args.key}: {'clean' if not failures else 'failing'}")
    return 1 if failures else 0


def split_key(key: str) -> tuple[str, str]:
    domain, sep, slug = key.partition("/")
    if not sep or not slug:
        raise SystemExit("expected domain/slug, for example survival/making-fire")
    return domain, slug


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    for name, func in (("brief", cmd_brief), ("check", cmd_check), ("scaffold", cmd_scaffold), ("audit", cmd_audit)):
        p = sub.add_parser(name)
        p.add_argument("key", help="domain/slug from planning/backlog.yaml")
        if name in ("check", "scaffold"):
            p.add_argument("--offline", action="store_true", help="skip the URL reachability check")
        p.set_defaults(func=func)
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
