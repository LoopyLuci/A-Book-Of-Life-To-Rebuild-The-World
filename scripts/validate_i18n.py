#!/usr/bin/env python3
"""
Validate translation coverage and translation sidecars.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
I18N_DIR = ROOT / "i18n"
STRINGS_DIR = I18N_DIR / "strings"
TRANSLATIONS_DIR = I18N_DIR / "translations"
SCHEMA_PATH = ROOT / "schemas" / "sidecar.schema.json"
REVIEW_BASELINE_PATH = I18N_DIR / "review-baseline.txt"
PLACEHOLDER_NAMES = {"", "tbd", "todo", "unknown", "-", "\u2014"}

LANGS = ["es", "fr", "de", "pt", "hi", "ar", "sw", "zh", "nl", "ru", "it", "ja", "ko", "vi", "tr", "id"]
COVERAGE_TARGETS = {
    "es": 1.0, "fr": 1.0, "de": 1.0, "pt": 1.0,
    "hi": 0.8, "ar": 0.8, "sw": 0.6, "zh": 0.8, "ru": 0.4, "nl": 0.3, "it": 0.3,
    "ja": 0.4, "ko": 0.25, "vi": 0.3, "tr": 0.3, "id": 0.3,
}


def review_problem(verification: dict) -> str | None:
    """Say why a status past draft is not backed by a named human reviewer."""
    status = verification.get("status")
    if status == "draft":
        return None
    reviewers = verification.get("reviewers") or []
    if isinstance(reviewers, str):
        reviewers = [reviewers]
    names = [str(name) for name in reviewers]
    if verification.get("tested_by"):
        names.append(str(verification["tested_by"]))
    if any(name.strip().lower() not in PLACEHOLDER_NAMES for name in names):
        return None
    return (
        f"status {status!r} needs a named human reviewer in verification.reviewers "
        "or verification.tested_by; set status to draft until one is named"
    )


def load_review_baseline() -> set[str]:
    """Sidecars grandfathered before the reviewer rule, one path per line."""
    if not REVIEW_BASELINE_PATH.exists():
        return set()
    lines = REVIEW_BASELINE_PATH.read_text(encoding="utf-8").splitlines()
    return {line.strip() for line in lines if line.strip() and not line.startswith("#")}


def _load_canonical_ids() -> set[str]:
    ids: set[str] = set()
    for path in (ROOT / "sidecars").rglob("*.pnk.yaml"):
        with path.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        ids.add(data["id"])
    return ids


def main() -> int:
    canonical = _load_canonical_ids()
    baseline = load_review_baseline()
    if not canonical:
        print("No canonical entries found.")
        return 1

    with SCHEMA_PATH.open("r", encoding="utf-8") as f:
        schema = json.load(f)
    validator = Draft202012Validator(schema)

    errors: list[str] = []
    coverage: dict[str, float] = {}

    for lang in LANGS:
        # UI strings
        strings_path = STRINGS_DIR / f"{lang}.yaml"
        if not strings_path.exists():
            errors.append(f"Missing UI strings: {strings_path}")
            continue

        with strings_path.open("r", encoding="utf-8") as f:
            strings = yaml.safe_load(f)
        canonical_strings_path = STRINGS_DIR / "en.yaml"
        with canonical_strings_path.open("r", encoding="utf-8") as f:
            canonical_strings = yaml.safe_load(f)
        missing_keys = set(canonical_strings) - set(strings)
        if missing_keys:
            errors.append(f"{lang}: UI strings missing keys: {sorted(missing_keys)}")

        # Content translations
        lang_dir = TRANSLATIONS_DIR / lang
        if not lang_dir.exists():
            coverage[lang] = 0.0
            if COVERAGE_TARGETS[lang] > 0:
                errors.append(f"{lang}: no translations found (target {COVERAGE_TARGETS[lang]:.0%})")
            continue

        translated_ids: set[str] = set()
        for sidecar_path in lang_dir.rglob("*.pnk.yaml"):
            with sidecar_path.open("r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
            for err in validator.iter_errors(data):
                errors.append(f"{sidecar_path}: {err.json_path}: {err.message}")
            rel = sidecar_path.relative_to(ROOT).as_posix()
            problem = review_problem(data.get("verification") or {})
            if problem and rel not in baseline:
                errors.append(f"{sidecar_path}: verification: {problem}")
            tid = data.get("translation_of") or data.get("id")
            if tid in canonical:
                translated_ids.add(tid)
            else:
                errors.append(f"{sidecar_path}: translation_of {tid} not found in canonical set")

        coverage[lang] = len(translated_ids) / len(canonical)
        if coverage[lang] < COVERAGE_TARGETS[lang]:
            errors.append(
                f"{lang}: coverage {coverage[lang]:.1%} below target {COVERAGE_TARGETS[lang]:.0%}"
            )

    print("Translation coverage:")
    for lang, pct in sorted(coverage.items()):
        print(f"  {lang}: {pct:5.1%} (target {COVERAGE_TARGETS[lang]:.0%})")

    if errors:
        print(f"\ni18n validation failed with {len(errors)} error(s):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print("\ni18n validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
