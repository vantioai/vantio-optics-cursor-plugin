"""SKILL.md must repeat that Phantom Engine live enforcement is not proven."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "vantio-optics" / "SKILL.md"
LIMIT = "its live enforcement is not yet proven"


def missing_limit(text: str) -> list[str]:
    problems = []
    if text.lower().count(LIMIT) < 2:
        problems.append("not-proven")
    return problems


class SkillLimitTests(unittest.TestCase):
    def test_skill_repeats_the_not_proven_limit(self) -> None:
        self.assertEqual(missing_limit(SKILL.read_text(encoding="utf-8")), [])

    def test_negative_one_mention_is_reported(self) -> None:
        self.assertEqual(missing_limit(f"Phantom Engine. {LIMIT.capitalize()}."), ["not-proven"])

    def test_mutation_dropping_the_second_sentence_is_reported(self) -> None:
        text = SKILL.read_text(encoding="utf-8").replace(LIMIT, "it enforces today", 1)
        self.assertEqual(missing_limit(text), ["not-proven"])


if __name__ == "__main__":
    unittest.main()
