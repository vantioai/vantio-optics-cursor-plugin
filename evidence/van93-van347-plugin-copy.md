# VAN-93 and VAN-347: plugin copy

Branch `engineering/van-93-van-347-cursor-plugin-copy`, from `main` at `7ef8cf9`. Docs only. No publish, no marketplace change, no workflow dispatch.

Both tickets edit `README.md`, so they share one PR.

## Finding

The two sweeps (VAN-93 for present-tense enforcement claims, VAN-347 for the retired product name) did not list this repository.

- `README.md` line 5 and `skills/vantio-optics/SKILL.md` line 10 said "Phantom Engine is runtime protection on enrolled Linux", in the present tense. They also said "talk to sales", the retired call to action (open-core #369).
- `README.md` lines 62–73 had a section on the retired package `@vantio/gate-mcp`, with a `vantio-gate` MCP config.
- `rules/optics-observe.mdc` line 14 said "talk to sales".

## What changed

- The two "Phantom Engine is runtime protection" sentences now use the wording from vantio-optics #19 (VAN-93): "the Vantio product built for runtime protection on enrolled Linux. Its live enforcement is not yet proven." "talk to sales" became "Contact Vantio".
- The retired-package section is removed from `README.md`.
- `rules/optics-observe.mdc`: "talk to sales" became "contact Vantio".

## Commands

| Command | rc | Result |
| --- | --- | --- |
| `python3 scripts/ci/test_founder_approval_guard.py -v` | 0 | OK |
| `python3 -m detect_secrets scan` | 0 | 0 results |
| `git grep -niE "talk to sales\|is runtime protection\|\bgate\b"` outside `scripts/ci` and `.github` | 1 | no match |

## Gaps

- `README.md` is a founder-guard path. The guard job needs the `founder-approved` label, applied by an admin after the latest push.
- Public copy: needs council review, Kate's sign-off on the wording, and Zach's go.
- CI did not run: the org billing lock (VAN-129).
- Owner question, not changed: `mcp.json` and `.mcp.json` start `npx -y @vantio/optics-mcp` with no version, so each start can fetch a newer package. Keep it unpinned, or pin to `@vantio/optics-mcp@0.1.2`?

## Quinn V418 item 25

Date (UTC): 2026-12-06

The product edits are on `engineering/van-93-van-347-cursor-plugin-copy`. This branch, `cursor/plugin-copy-evidence-a385`, is based on `origin/main` and holds this note. The section above is the earlier VAN-93 / VAN-347 record.

No rebase. `origin/main` `7ef8cf935ce3c0922c82fc4d962d41d9839cb058` was an ancestor of `e33aa8f9a144a5d4c47f35cea67e37c44c6c3aef`. No rebase conflicts.

Product commits:

- `6f76449f5a8b96851385de017a41b7f1f1a0b282` edits `skills/vantio-optics/SKILL.md`, `rules/optics-observe.mdc`, and `tests/test_skill_not_proven.py`.
- `5685bc4f28e70c4f575ab42f4a8f6fed4fe137a9` removes `evidence/van93-van347-plugin-copy.md` from that branch.

### Commands

| Command | SHA | Exit | Result |
| --- | --- | --- | --- |
| `python3 scripts/ci/test_founder_approval_guard.py -v` | `e33aa8f9a144a5d4c47f35cea67e37c44c6c3aef` | 0 | Ran 10 tests, OK. Clean tree, before the item 25 edits. |
| `python3 tests/test_skill_not_proven.py -v` | `e33aa8f9a144a5d4c47f35cea67e37c44c6c3aef` | 1 | Ran 8 tests, FAILED (failures=1). `skills/vantio-optics/SKILL.md` and `rules/optics-observe.mdc` matched this commit. `tests/test_skill_not_proven.py` was the updated test, uncommitted. |
| `python3 tests/test_skill_not_proven.py -v` | `5685bc4f28e70c4f575ab42f4a8f6fed4fe137a9` | 0 | Ran 8 tests, OK. Clean tree. |
| `python3 scripts/ci/test_founder_approval_guard.py -v` | `5685bc4f28e70c4f575ab42f4a8f6fed4fe137a9` | 0 | Ran 10 tests, OK. |
| `python3 scripts/ci/test_founder_approval_guard.py -v` | `7ef8cf935ce3c0922c82fc4d962d41d9839cb058` | 0 | Ran 10 tests, OK. Evidence worktree, this note present and uncommitted. The test does not read the note. |
| `python3 -m detect_secrets scan` | `5685bc4f28e70c4f575ab42f4a8f6fed4fe137a9` | 0 | detect-secrets 1.5.0. `results` empty. 0 findings. |
| `git grep -n -i "sight loop" -- skills/vantio-optics/SKILL.md` | `5685bc4f28e70c4f575ab42f4a8f6fed4fe137a9` | 1 | no match |
| `git grep -n "come in one purchase" -- skills/vantio-optics/SKILL.md rules/optics-observe.mdc` | `5685bc4f28e70c4f575ab42f4a8f6fed4fe137a9` | 1 | no match |
| `git grep -n "live enforcement is not yet proven" -- rules/optics-observe.mdc skills/vantio-optics/SKILL.md` | `5685bc4f28e70c4f575ab42f4a8f6fed4fe137a9` | 0 | rule line 12; skill lines 10 and 30 |
| `git grep -n "upgrade to" -- rules/optics-observe.mdc` | `5685bc4f28e70c4f575ab42f4a8f6fed4fe137a9` | 1 | no match |

### Unfixed transcript (exit 1)

```
test_good_fixture_passes (__main__.SkillNotProvenTests.test_good_fixture_passes) ... ok
test_mutation_one_required_sentence_fails (__main__.SkillNotProvenTests.test_mutation_one_required_sentence_fails) ... ok
test_mutation_one_skill_sentence_fails (__main__.SkillNotProvenTests.test_mutation_one_skill_sentence_fails) ... ok
test_negative_dropped_not_proven_sentence_fails (__main__.SkillNotProvenTests.test_negative_dropped_not_proven_sentence_fails) ... ok
test_negative_one_purchase_sentence_fails (__main__.SkillNotProvenTests.test_negative_one_purchase_sentence_fails) ... ok
test_negative_sight_loop_put_back_fails (__main__.SkillNotProvenTests.test_negative_sight_loop_put_back_fails) ... ok
test_negative_upgrade_purchases_enforcement_fails (__main__.SkillNotProvenTests.test_negative_upgrade_purchases_enforcement_fails) ... ok
test_skill_and_rule_files_pass (__main__.SkillNotProvenTests.test_skill_and_rule_files_pass) ... FAIL

======================================================================
FAIL: test_skill_and_rule_files_pass (__main__.SkillNotProvenTests.test_skill_and_rule_files_pass)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/tmp/v418-plugin/tests/test_skill_not_proven.py", line 62, in test_skill_and_rule_files_pass
    self.assertEqual(copy_problems(self.skill_text, self.rule_text), [])
AssertionError: Lists differ: ['sight-loop', 'one-purchase', 'rule-not-p[35 chars]ent'] != []

First list contains 4 additional elements.
First extra element 0:
'sight-loop'

+ []
- ['sight-loop',
-  'one-purchase',
-  'rule-not-proven',
-  'upgrade-purchases-enforcement']

----------------------------------------------------------------------
Ran 8 tests in 0.001s

FAILED (failures=1)
```

### Fixed transcript (exit 0)

```
test_good_fixture_passes (__main__.SkillNotProvenTests.test_good_fixture_passes) ... ok
test_mutation_one_required_sentence_fails (__main__.SkillNotProvenTests.test_mutation_one_required_sentence_fails) ... ok
test_mutation_one_skill_sentence_fails (__main__.SkillNotProvenTests.test_mutation_one_skill_sentence_fails) ... ok
test_negative_dropped_not_proven_sentence_fails (__main__.SkillNotProvenTests.test_negative_dropped_not_proven_sentence_fails) ... ok
test_negative_one_purchase_sentence_fails (__main__.SkillNotProvenTests.test_negative_one_purchase_sentence_fails) ... ok
test_negative_sight_loop_put_back_fails (__main__.SkillNotProvenTests.test_negative_sight_loop_put_back_fails) ... ok
test_negative_upgrade_purchases_enforcement_fails (__main__.SkillNotProvenTests.test_negative_upgrade_purchases_enforcement_fails) ... ok
test_skill_and_rule_files_pass (__main__.SkillNotProvenTests.test_skill_and_rule_files_pass) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.000s

OK
```

### Founder-guard transcript on the fixed product SHA (exit 0)

```
test_admin_label_older_than_update_fails (__main__.T.test_admin_label_older_than_update_fails) ... ok
test_admin_label_without_update_time_fails (__main__.T.test_admin_label_without_update_time_fails) ... ok
test_body_text_is_not_an_input (__main__.T.test_body_text_is_not_an_input) ... ok
test_label_by_admin_passes (__main__.T.test_label_by_admin_passes) ... ok
test_label_by_non_admin_fails (__main__.T.test_label_by_non_admin_fails) ... ok
test_latest_event_wins (__main__.T.test_latest_event_wins) ... ok
test_pin_without_label_fails (__main__.T.test_pin_without_label_fails) ... ok
test_rename_out_of_protected_counts (__main__.T.test_rename_out_of_protected_counts) ... ok
test_same_timestamp_is_fresh_only_on_the_label_action (__main__.T.test_same_timestamp_is_fresh_only_on_the_label_action) ... ok
test_unprotected_passes (__main__.T.test_unprotected_passes) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.000s

OK
```

### Founder-guard transcript on origin/main in this worktree (exit 0)

```
test_admin_label_older_than_update_fails (__main__.T.test_admin_label_older_than_update_fails) ... ok
test_admin_label_without_update_time_fails (__main__.T.test_admin_label_without_update_time_fails) ... ok
test_body_text_is_not_an_input (__main__.T.test_body_text_is_not_an_input) ... ok
test_label_by_admin_passes (__main__.T.test_label_by_admin_passes) ... ok
test_label_by_non_admin_fails (__main__.T.test_label_by_non_admin_fails) ... ok
test_latest_event_wins (__main__.T.test_latest_event_wins) ... ok
test_pin_without_label_fails (__main__.T.test_pin_without_label_fails) ... ok
test_rename_out_of_protected_counts (__main__.T.test_rename_out_of_protected_counts) ... ok
test_same_timestamp_is_fresh_only_on_the_label_action (__main__.T.test_same_timestamp_is_fresh_only_on_the_label_action) ... ok
test_unprotected_passes (__main__.T.test_unprotected_passes) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.000s

OK
```

### Gaps

- These commands are offline. They do not prove a live Optics host, a new boot, or a marketplace publish.
- `README.md` line 5 on the product branch still contains the sentence "Observe, Enforce, and Control come in one purchase." That path is on the founder-guard list. Item 25 named the skill line. `README.md` was not edited.
- `.cursor-plugin/plugin.json` and `.plugin/plugin.json` still contain "Sight Loop". Item 25 named `skills/vantio-optics/SKILL.md`. Those manifests were not edited.
- `.github/workflows/ci.yml` runs `python3 scripts/ci/test_founder_approval_guard.py -v` only. It does not run `tests/test_skill_not_proven.py`. `ci.yml` was not edited.
- The `founder-approved` label was not applied. Pull request 5 was left in draft. It was not merged. No GitHub comment was posted.
- `detect-secrets` ran locally. CI does not run that scan.
