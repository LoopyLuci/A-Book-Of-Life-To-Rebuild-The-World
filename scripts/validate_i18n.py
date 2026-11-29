#!/usr/bin/env python3
"""
Validate translation coverage and translation sidecars.

Coverage counts a translation only when its body differs from the English entry.
A translated file whose body repeats the English entry is an English copy. It is
untranslated, so the real figure leaves it out.

Copies that predate this check are listed in i18n/copy-baseline.txt. They still
count toward the coverage gate, so the build does not fail on them, and the
output reports them as copies. A copy that is not in the baseline is an error.
Delete a copy's line from the baseline once it is translated or removed.
Regenerate the baseline with: python scripts/validate_i18n.py --write-copy-baseline
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
I18N_DIR = ROOT / "i18n"
STRINGS_DIR = I18N_DIR / "strings"
TRANSLATIONS_DIR = I18N_DIR / "translations"
SCHEMA_PATH = ROOT / "schemas" / "sidecar.schema.json"
COPY_BASELINE_PATH = I18N_DIR / "copy-baseline.txt"
COPY_THRESHOLD = 0.9

LANGS = ["es", "fr", "de", "pt", "hi", "ar", "sw", "zh", "nl", "ru", "it", "ja", "ko", "vi", "tr", "id"]
COVERAGE_TARGETS = {
    "es": 1.0, "fr": 1.0, "de": 1.0, "pt": 1.0,
    "hi": 0.8, "ar": 0.8, "sw": 0.6, "zh": 0.8, "ru": 0.4, "nl": 0.3, "it": 0.3,
    "ja": 0.4, "ko": 0.25, "vi": 0.3, "tr": 0.3, "id": 0.3,
}

_LINK_TARGET = re.compile(r"\]\([^)\s]*\)")


def _load_canonical_ids() -> set[str]:
    ids: set[str] = set()
    for path in (ROOT / "sidecars").rglob("*.pnk.yaml"):
        with path.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        ids.add(data["id"])
    return ids


def _blocks(text: str) -> list[str]:
    """Blank-line separated blocks, with link targets masked."""
    found: list[str] = []
    for block in re.split(r"\n\s*\n", text.replace("\r\n", "\n")):
        masked = _LINK_TARGET.sub("](#)", block).strip()
        if masked:
            found.append(masked)
    return found


def copy_share(translation: str, english: str) -> float:
    """Share of the translation's blocks that also appear in the English entry.

    Link targets are masked: translated files reach the same entries through
    different relative paths, so only the link text is compared.
    """
    translated = _blocks(translation)
    if not translated:
        return 0.0
    english_blocks = set(_blocks(english))
    return sum(1 for block in translated if block in english_blocks) / len(translated)


def is_english_copy(sidecar_path: Path) -> bool:
    """True when a translated sidecar's Markdown body repeats the English entry."""
    slug = sidecar_path.name[: -len(".pnk.yaml")]
    english = ROOT / "domains" / sidecar_path.parent.name / f"{slug}.md"
    translated = sidecar_path.with_name(f"{slug}.md")
    if not english.exists() or not translated.exists():
        return False
    share = copy_share(
        translated.read_text(encoding="utf-8"),
        english.read_text(encoding="utf-8"),
    )
    return share >= COPY_THRESHOLD


def load_copy_baseline() -> set[str]:
    if not COPY_BASELINE_PATH.exists():
        return set()
    lines = COPY_BASELINE_PATH.read_text(encoding="utf-8").splitlines()
    return {line.strip() for line in lines if line.strip() and not line.startswith("#")}


def main() -> int:
    canonical = _load_canonical_ids()
    if not canonical:
        print("No canonical entries found.")
        return 1

    with SCHEMA_PATH.open("r", encoding="utf-8") as f:
        schema = json.load(f)
    validator = Draft202012Validator(schema)

    write_baseline = "--write-copy-baseline" in sys.argv
    baseline = load_copy_baseline()
    found_copies: set[str] = set()

    errors: list[str] = []
    gate: dict[str, float] = {}
    real: dict[str, float] = {}
    copies_per_lang: dict[str, int] = {}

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
            gate[lang] = real[lang] = 0.0
            copies_per_lang[lang] = 0
            if COVERAGE_TARGETS[lang] > 0:
                errors.append(f"{lang}: no translations found (target {COVERAGE_TARGETS[lang]:.0%})")
            continue

        real_ids: set[str] = set()
        counted_ids: set[str] = set()
        copies = 0
        for sidecar_path in lang_dir.rglob("*.pnk.yaml"):
            with sidecar_path.open("r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
            for err in validator.iter_errors(data):
                errors.append(f"{sidecar_path}: {err.json_path}: {err.message}")
            tid = data.get("translation_of") or data.get("id")
            if tid not in canonical:
                errors.append(f"{sidecar_path}: translation_of {tid} not found in canonical set")
                continue
            rel = sidecar_path.relative_to(ROOT).as_posix()
            if is_english_copy(sidecar_path):
                copies += 1
                found_copies.add(rel)
                if rel in baseline:
                    counted_ids.add(tid)
                else:
                    errors.append(
                        f"{rel}: English copy, not translated. Translate it or remove it; "
                        "new copies are not allowed"
                    )
            else:
                real_ids.add(tid)
                counted_ids.add(tid)

        copies_per_lang[lang] = copies
        real[lang] = len(real_ids) / len(canonical)
        gate[lang] = len(counted_ids) / len(canonical)
        if gate[lang] < COVERAGE_TARGETS[lang]:
            errors.append(
                f"{lang}: coverage {gate[lang]:.1%} below target {COVERAGE_TARGETS[lang]:.0%}"
            )

    if write_baseline:
        header = (
            "# English copies: translated sidecars whose Markdown body repeats the English entry.\n"
            "# They predate the copy check in scripts/validate_i18n.py. They still count toward\n"
            "# the coverage gate, but a copy that is not listed here fails validation.\n"
            "# Delete a line once its sidecar is translated or removed.\n"
            "# Regenerate with: python scripts/validate_i18n.py --write-copy-baseline\n"
        )
        COPY_BASELINE_PATH.write_text(header + "\n".join(sorted(found_copies)) + "\n", encoding="utf-8")
        print(f"wrote {len(found_copies)} English copies to {COPY_BASELINE_PATH.relative_to(ROOT).as_posix()}")
        return 0

    print("Translation coverage (counted / real translations, English copies):")
    for lang in sorted(gate):
        print(
            f"  {lang}: {gate[lang]:5.1%} / {real[lang]:5.1%} real, "
            f"{copies_per_lang[lang]} copies (target {COVERAGE_TARGETS[lang]:.0%})"
        )

    if errors:
        print(f"\ni18n validation failed with {len(errors)} error(s):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print("\ni18n validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
