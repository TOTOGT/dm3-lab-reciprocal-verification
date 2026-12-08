# Findings ledger: DM3-RV-002 Quick Start (v0.1 review)

Source: independent, non-blind GPT review of v0.1, 2026-12-08. v0.1 preserved unchanged. Status = author's claim, pending independent re-review. No certification status changes.

| ID | Severity | Finding | Change in v0.2 | Status |
|---|---|---|---|---|
| QS-01 | High | Initialization missed RV-006 items | Starter template with all RV-006-M1 items + tools/check_project.py + tests (24); A2 | FIXED_PROPOSED (tested on Linux) |
| QS-02 | High | No install procedure | A1: macOS/Linux install commands, prereq_check.py. Install commands NOT RUN (disk); macOS untested | PARTIAL: commands given, not executed |
| QS-03 | High | -O disables assertions | A3 rule + RV-006-M2; lg-001 audited: 0 bare asserts; tests pass with and without -O | FIXED_PROPOSED |
| QS-04 | High | PYTHONPATH ignored by -I | A3: explicit-path loader strategy; run_tests.py; training tests use it | FIXED_PROPOSED |
| QS-05 | High | Evidence hashing non-recursive, self-including | A4: tools/evidence_manifest.py (7 tests) | FIXED_PROPOSED |
| QS-06 | High | Contradictory evidence-directory instructions | A2 directory contract: fixtures/, evidence/sealed/, external replay dir | FIXED_PROPOSED |
| QS-07 | High | No complete pinned replay sequence | Topic 7/12 and REPLAY-PINNED sequence in PINNED-REPLAY-SEQUENCE.md (NOT RUN: needs 10 GB host) | PARTIAL: written, not executed |
| QS-08 | High | Fresh sessions do not guarantee blindness | Topic 3 and 9: independence vs blindness; contamination channels disclosed | FIXED_PROPOSED |
| QS-09 | Medium | Vocabulary mismatch with manual | Canonical labels and statuses (manual v0.3 definitions); 'NOT DONE' removed | FIXED_PROPOSED |
| QS-10 | Medium | Imported theorems (MAN-03) | Topic 5 rewritten | FIXED_PROPOSED |
| QS-11 | Medium | Compliance calc (MAN-01/10) | Topic 12 + tools/compliance_calc.py (13 tests) | FIXED_PROPOSED |
| QS-12 | Medium | format-patch -2 assumes two commits | Topic 11: BASE..HEAD range | FIXED_PROPOSED |
| QS-13 | Medium | Defects defined as executable only | Topic 10: demonstrable evidence types | FIXED_PROPOSED |
| QS-14 | Medium | Portability / generic troubleshooting | Platforms labelled; macOS sha command given; generic git push/lock advice removed; table limited to items seen in our runs | FIXED_PROPOSED (macOS untested) |
| QS-15 | Medium | No training project | Part B: sum-first-n project, 28 tests; T7/T8 NOT RUN | PARTIAL: built and run by author; not by another researcher |
