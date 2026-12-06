"""Observe copy must stay not-proven and must not use the retired product name.

Reads skills/vantio-optics/SKILL.md, rules/optics-observe.mdc, and README.md.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL_PATH = ROOT / "skills" / "vantio-optics" / "SKILL.md"
RULE_PATH = ROOT / "rules" / "optics-observe.mdc"
README_PATH = ROOT / "README.md"
MANIFEST_PATHS = (
    ROOT / ".cursor-plugin" / "plugin.json",
    ROOT / ".plugin" / "plugin.json",
)

NOT_PROVEN = "live enforcement is not yet proven"
ONE_PURCHASE = "observe, enforce, and control come in one purchase"
SIGHT_LOOP = "sight loop"


def copy_problems(skill: str, rule: str, readme: str = "", manifests: str = "") -> list[str]:
    problems: list[str] = []
    public = "\n".join((skill, readme, manifests))
    if SIGHT_LOOP in public.lower():
        problems.append("sight-loop")
    if ONE_PURCHASE in public.lower():
        problems.append("one-purchase")
    if skill.lower().count(NOT_PROVEN) < 2:
        problems.append("skill-not-proven")
    if NOT_PROVEN not in rule.lower():
        problems.append("rule-not-proven")
    lowered_rule = rule.lower()
    if (
        "one purchase" in lowered_rule
        or "upgrade to" in lowered_rule
        or "upgrading purchases" in lowered_rule
        or "purchases enforcement" in lowered_rule
    ):
        problems.append("upgrade-purchases-enforcement")
    return problems


def _good_pair() -> tuple[str, str]:
    skill = (
        "# Vantio Optics\n"
        "Its live enforcement is not yet proven.\n"
        "Its live enforcement is not yet proven.\n"
        "optics_prove — Markdown proof\n"
    )
    rule = (
        "Optics is observe-only metadata, not prompts. "
        "live enforcement is not yet proven.\n"
        "contact Vantio about Vantio Enterprise.\n"
    )
    return skill, rule


class SkillNotProvenTests(unittest.TestCase):
    def setUp(self) -> None:
        self.skill_text = SKILL_PATH.read_text(encoding="utf-8")
        self.rule_text = RULE_PATH.read_text(encoding="utf-8")
        self.readme_text = README_PATH.read_text(encoding="utf-8")
        self.manifest_text = "\n".join(path.read_text(encoding="utf-8") for path in MANIFEST_PATHS)

    def test_skill_and_rule_files_pass(self) -> None:
        self.assertEqual(
            copy_problems(self.skill_text, self.rule_text, self.readme_text, self.manifest_text),
            [],
        )

    def test_good_fixture_passes(self) -> None:
        skill, rule = _good_pair()
        self.assertEqual(copy_problems(skill, rule), [])

    def test_negative_sight_loop_put_back_fails(self) -> None:
        skill, rule = _good_pair()
        skill = skill.replace("Vantio Optics", "Vantio Optics (Sight Loop)", 1)
        self.assertEqual(copy_problems(skill, rule), ["sight-loop"])

    def test_negative_dropped_not_proven_sentence_fails(self) -> None:
        skill, rule = _good_pair()
        rule = rule.replace(NOT_PROVEN, "")
        self.assertEqual(copy_problems(skill, rule), ["rule-not-proven"])

    def test_mutation_one_required_sentence_fails(self) -> None:
        skill, rule = _good_pair()
        mutated = rule.replace(NOT_PROVEN, "live enforcement is not yet shown", 1)
        self.assertEqual(copy_problems(skill, mutated), ["rule-not-proven"])

    def test_mutation_one_skill_sentence_fails(self) -> None:
        skill, rule = _good_pair()
        mutated = skill.replace(NOT_PROVEN, "live enforcement is not yet shown", 1)
        self.assertEqual(copy_problems(mutated, rule), ["skill-not-proven"])

    def test_negative_one_purchase_sentence_fails(self) -> None:
        skill, rule = _good_pair()
        skill += "Observe, Enforce, and Control come in one purchase.\n"
        self.assertEqual(copy_problems(skill, rule), ["one-purchase"])

    def test_negative_upgrade_purchases_enforcement_fails(self) -> None:
        skill, rule = _good_pair()
        rule += "When you need enforcement, upgrade to Phantom Engine.\n"
        self.assertEqual(copy_problems(skill, rule), ["upgrade-purchases-enforcement"])


if __name__ == "__main__":
    unittest.main()
