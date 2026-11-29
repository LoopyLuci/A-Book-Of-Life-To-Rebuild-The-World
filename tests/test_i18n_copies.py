"""English-copy detection and the copy baseline in scripts/validate_i18n.py."""

from scripts.validate_i18n import (
    ROOT,
    TRANSLATIONS_DIR,
    copy_share,
    is_english_copy,
    load_copy_baseline,
)


def test_copy_share_is_one_when_only_link_targets_differ():
    english = "Body text with [Water](../water/finding-water.md).\n\nSecond paragraph.\n"
    translated = "Body text with [Water](../../../../domains/water/finding-water.md).\n\nSecond paragraph.\n"
    assert copy_share(translated, english) == 1.0


def test_copy_share_is_zero_for_a_real_translation():
    english = "Body text.\n\nSecond paragraph.\n"
    translated = "Texte.\n\nDeuxième paragraphe.\n"
    assert copy_share(translated, english) == 0.0


def test_copy_share_ignores_crlf_line_endings():
    english = "One.\n\nTwo.\n"
    translated = "One.\r\n\r\nTwo.\r\n"
    assert copy_share(translated, english) == 1.0


def test_empty_translation_is_not_a_copy():
    assert copy_share("", "Anything.\n") == 0.0


def test_every_english_copy_is_in_the_baseline():
    baseline = load_copy_baseline()
    current = {
        path.relative_to(ROOT).as_posix()
        for path in TRANSLATIONS_DIR.rglob("*.pnk.yaml")
        if is_english_copy(path)
    }
    new_copies = sorted(current - baseline)
    assert not new_copies, f"new English copies not in i18n/copy-baseline.txt: {new_copies[:5]}"
