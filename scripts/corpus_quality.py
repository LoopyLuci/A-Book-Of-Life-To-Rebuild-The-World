#!/usr/bin/env python3
"""
Audit every entry against the standard in docs/ENTRIES.md.

An entry is two files, a Markdown half and a sidecar. This audit checks them
together: the structure of the Markdown, the metadata it repeats from the
sidecar, the sources, the safety grading, the verification state, the
placeholders left by the scaffold, and whether every cross-reference resolves.

Errors fail the audit. Warnings are reported and do not.

Usage:
  python scripts/corpus_quality.py                    # whole corpus
  python scripts/corpus_quality.py --domain survival  # one domain
  python scripts/corpus_quality.py --slug making-fire # one entry
  python scripts/corpus_quality.py --json build/reports/corpus-quality.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOMAINS_DIR = ROOT / "domains"
SIDECARS_DIR = ROOT / "sidecars"
SIDECAR_SUFFIX = ".pnk.yaml"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from new_entry import NOTICE, VALID_DOMAINS  # noqa: E402

# The seven sections, in the order docs/ENTRIES.md fixes them.
REQUIRED_SECTIONS = [
    "Overview",
    "Prerequisites",
    "Materials & Tools",
    "Procedure",
    "Safety Notes",
    "Verification",
    "Sources",
]

# The source licences docs/ENTRIES.md permits.
ALLOWED_LICENCES = {
    "public-domain",
    "CC0-1.0",
    "MIT",
    "CC-BY-4.0",
    "CC-BY-SA-4.0",
    "CC-BY-NC-4.0",
    "CC-BY-SA-3.0-IGO",
    "CC-BY-NC-SA-3.0-IGO",
    "original",
    "field-tested",
    "permission-granted",
}

MIN_SOURCES = 4
PLACEHOLDER_PATTERNS = [
    r"\bTBD\b",
    r"\bTODO\b",
    r"_Describe ",
    r"^1\. Step one\.",
    r"Step two\.",
    r"\bLorem\b",
]
META_RE = re.compile(
    r"^> \*\*Domain:\*\* (\S+) \| \*\*Difficulty:\*\* (\S+) \| \*\*Safety:\*\* (\S+)\s*$"
)
STATUS_RE = re.compile(r"^- \*\*Status:\*\*\s*(\S+)")
ID_RE = re.compile(r"^pnk:[0-9A-HJKMNP-TV-Z]{26}/([a-z0-9-]+)/([a-z0-9-]+)$")
URL_RE = re.compile(r"https?://")


@dataclass
class Issue:
    entry: str
    level: str  # "error" or "warning"
    rule: str
    message: str


def iter_sidecars(domain: str | None = None, slug: str | None = None):
    for path in sorted(SIDECARS_DIR.rglob(f"*{SIDECAR_SUFFIX}")):
        rel = path.relative_to(SIDECARS_DIR)
        stem = path.name[: -len(SIDECAR_SUFFIX)]
        if domain and rel.parts[0] != domain:
            continue
        if slug and stem != slug:
            continue
        yield path


def entry_key(sidecar_path: Path) -> str:
    rel = sidecar_path.relative_to(SIDECARS_DIR)
    return f"{rel.parts[0]}/{rel.name[: -len(SIDECAR_SUFFIX)]}"


def markdown_path(sidecar_path: Path) -> Path:
    rel = sidecar_path.relative_to(SIDECARS_DIR)
    stem = rel.name[: -len(SIDECAR_SUFFIX)]
    return DOMAINS_DIR / rel.parent / f"{stem}.md"


def sections(lines: list[str]) -> dict[str, list[str]]:
    """Map each level-two heading to the lines under it, in order."""
    found: dict[str, list[str]] = {}
    order: list[str] = []
    current = None
    for line in lines:
        if line.startswith("## "):
            current = line[3:].strip()
            order.append(current)
            found.setdefault(current, [])
        elif current is not None:
            found[current].append(line)
    found["__order__"] = order  # type: ignore[index]
    return found


def audit_entry(
    sidecar_path: Path,
    data: dict,
    all_ids: set[str],
    issues: list[Issue],
) -> None:
    key = entry_key(sidecar_path)

    def add(level: str, rule: str, message: str) -> None:
        issues.append(Issue(key, level, rule, message))

    # --- identity -------------------------------------------------------
    domain_dir, slug = key.split("/", 1)
    entry_id = str(data.get("id", ""))
    match = ID_RE.match(entry_id)
    if not match:
        add("error", "id-format", f"id does not match the pnk: pattern: {entry_id!r}")
    elif (match.group(1), match.group(2)) != (domain_dir, slug):
        add("error", "id-path", f"id {entry_id!r} does not match the file path {key!r}")
    domain = data.get("domain", "")
    if domain not in VALID_DOMAINS:
        add("error", "domain-known", f"domain {domain!r} is not one of the 16 domains")
    elif domain != domain_dir:
        add("error", "domain-path", f"domain {domain!r} is filed under {domain_dir!r}")

    # --- sources (sidecar) ---------------------------------------------
    sources = data.get("sources") or []
    if len(sources) < MIN_SOURCES:
        add("error", "sources-count", f"{len(sources)} sources; the standard needs {MIN_SOURCES}")
    if not any((s.get("language") or "en") != "en" for s in sources):
        add("error", "sources-language", "no source in a language other than English")
    for src in sources:
        title = src.get("title", "?")
        lic = src.get("license")
        if not lic:
            add("error", "sources-licence", f"source {title!r} has no licence")
        elif lic not in ALLOWED_LICENCES:
            add("error", "sources-licence", f"source {title!r} has licence {lic!r}, not permitted")
        url = src.get("url", "")
        if url and not URL_RE.match(url):
            add("error", "sources-url", f"source {title!r} has a malformed url {url!r}")
        if (src.get("language") or "en") != "en" and not url:
            add("warning", "sources-url", f"non-English source {title!r} has no url")

    # --- safety and verification (sidecar) -----------------------------
    safety = data.get("safety", "")
    if safety in ("yellow", "red") and not data.get("hazards"):
        add("error", "safety-hazards", f"safety {safety!r} needs a hazards list")
    verification = data.get("verification") or {}
    status = verification.get("status", "")
    reviewers = verification.get("reviewers") or []
    if status == "peer-reviewed" and len(reviewers) < 2:
        add("error", "verification-reviewers", "peer-reviewed needs two reviewers")

    # --- cross-references (sidecar) ------------------------------------
    for field_name in ("prerequisites", "links"):
        for ref in data.get(field_name) or []:
            if ref == entry_id:
                add("error", "links-self", f"{field_name} points at the entry itself")
            elif ref not in all_ids:
                add("error", "links-resolve", f"{field_name} points at an unknown id {ref!r}")

    # --- Markdown half --------------------------------------------------
    md = markdown_path(sidecar_path)
    if not md.exists():
        add("error", "markdown-missing", f"no Markdown file at {md.relative_to(ROOT).as_posix()}")
        return
    text = md.read_text(encoding="utf-8")
    lines = text.splitlines()

    title = data.get("title", "")
    if not lines or lines[0] != f"# {title}":
        add("error", "md-title", f"first line should be '# {title}'")

    meta_line = next((ln for ln in lines[1:6] if ln.startswith("> ")), "")
    meta = META_RE.match(meta_line)
    if not meta:
        add("error", "md-metadata", "missing the '> **Domain:** ... | **Difficulty:** ... | **Safety:** ...' line")
    elif meta.groups() != (str(domain), str(data.get("difficulty", "")), str(safety)):
        add(
            "error",
            "md-metadata",
            f"metadata line {meta.groups()} disagrees with the sidecar "
            f"{(domain, data.get('difficulty'), safety)}",
        )

    if NOTICE not in text:
        add("error", "md-notice", "the fixed reference notice is missing or altered")

    secs = sections(lines)
    order = secs.pop("__order__")  # type: ignore[arg-type]
    if order != REQUIRED_SECTIONS:
        add("error", "md-sections", f"sections are {order}; the standard needs {REQUIRED_SECTIONS}")

    for name in REQUIRED_SECTIONS:
        body = [ln for ln in secs.get(name, []) if ln.strip()]
        if not body:
            add("error", "md-empty-section", f"section '{name}' is empty")

    if "Procedure" in secs and not any(re.match(r"^\d+\. ", ln) for ln in secs["Procedure"]):
        add("warning", "md-procedure", "the Procedure has no numbered steps")

    verify_lines = secs.get("Verification", [])
    md_status = next((m.group(1) for ln in verify_lines if (m := STATUS_RE.match(ln))), None)
    if md_status is None:
        add("error", "md-verification", "the Verification block has no Status line")
    elif md_status != status:
        add("error", "md-verification", f"Markdown status {md_status!r} disagrees with the sidecar {status!r}")

    source_bullets = [ln for ln in secs.get("Sources", []) if ln.startswith("- ")]
    if sources and len(source_bullets) != len(sources):
        add(
            "warning",
            "md-sources",
            f"the Sources section lists {len(source_bullets)} sources; the sidecar has {len(sources)}",
        )

    if URL_RE.search(text):
        add("error", "md-no-urls", "the Markdown body carries a URL; addresses belong in the sidecar")

    for pattern in PLACEHOLDER_PATTERNS:
        if re.search(pattern, text, re.MULTILINE):
            add("error", "md-placeholder", f"scaffold placeholder left behind: /{pattern}/")
            break


def audit_orphans(issues: list[Issue], domain: str | None) -> None:
    for md in sorted(DOMAINS_DIR.rglob("*.md")):
        if md.name == "README.md":
            continue
        rel = md.relative_to(DOMAINS_DIR)
        if domain and rel.parts[0] != domain:
            continue
        sidecar = SIDECARS_DIR / rel.parent / f"{md.stem}{SIDECAR_SUFFIX}"
        if not sidecar.exists():
            issues.append(Issue(
                f"{rel.parts[0]}/{md.stem}",
                "error",
                "orphan-markdown",
                "Markdown file has no sidecar",
            ))


def run(domain: str | None, slug: str | None) -> tuple[list[Issue], int]:
    all_sidecars = list(iter_sidecars())
    all_ids: set[str] = set()
    loaded: list[tuple[Path, dict]] = []
    issues: list[Issue] = []
    for path in all_sidecars:
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as exc:
            issues.append(Issue(entry_key(path), "error", "yaml", f"YAML parse error: {exc}"))
            continue
        all_ids.add(str(data.get("id", "")))
        loaded.append((path, data))

    selected = [(p, d) for p, d in loaded if (not domain or p.relative_to(SIDECARS_DIR).parts[0] == domain)
                and (not slug or p.name[: -len(SIDECAR_SUFFIX)] == slug)]
    for path, data in selected:
        audit_entry(path, data, all_ids, issues)
    audit_orphans(issues, domain)
    return issues, len(selected)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--domain")
    parser.add_argument("--slug")
    parser.add_argument("--json", type=Path, help="write every issue to this JSON file")
    parser.add_argument("--show", type=int, default=5, help="examples to print per rule")
    args = parser.parse_args()

    issues, checked = run(args.domain, args.slug)
    errors = [i for i in issues if i.level == "error"]
    warnings = [i for i in issues if i.level == "warning"]
    failing = {i.entry for i in errors}

    print(f"Audited {checked} entr{'y' if checked == 1 else 'ies'}: "
          f"{checked - len(failing)} clean, {len(failing)} with errors.")
    print(f"{len(errors)} error(s), {len(warnings)} warning(s).")

    by_rule = Counter((i.level, i.rule) for i in issues)
    for (level, rule), count in sorted(by_rule.items(), key=lambda kv: (kv[0][0] != "error", -kv[1])):
        print(f"  {level:7} {rule:22} {count}")
        shown = [i for i in issues if i.rule == rule and i.level == level][: args.show]
        for issue in shown:
            print(f"           - {issue.entry}: {issue.message}")

    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(
            json.dumps({
                "checked": checked,
                "clean": checked - len(failing),
                "errors": len(errors),
                "warnings": len(warnings),
                "issues": [asdict(i) for i in issues],
            }, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        print(f"Wrote {args.json}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
