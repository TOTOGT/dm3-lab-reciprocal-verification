# Findings ledger: DM3-RV-001 (v0.2 review)

Source of MAN-01..15: independent, non-blind GPT review of v0.2, 2026-12-08. Status of every item: PROPOSED_FIX_AWAITING_INDEPENDENT_RE-REVIEW. Nothing here changes either project's certification status. v0.2 is preserved unchanged.

| ID | Affected | Finding | Resolution in v0.3 | Status |
|---|---|---|---|---|
| MAN-01 | RV-005-M1; RV-033 | NOT_APPLICABLE conflicts with 'every row must PASS' | RV-005-M1 rewritten; RV-033-M2 defines C=P/(P+F+B+R), applicability, zero-denominator = UNDEFINED; tools/compliance_calc.py enforces it | PROPOSED_FIX |
| MAN-02 | RV-003 | Independence and blindness conflated | RV-003-M1 rewritten; RV-003-M3 added (five-dimension table); RV-030 keeps blindness | PROPOSED_FIX |
| MAN-03 | RV-008-M1 | Imported proved theorems forced into hypotheses | RV-008-M1 rewritten: proof-status classes; disclosure of unproved assumptions; no Lean axioms kept | PROPOSED_FIX |
| MAN-04 | RV-001-M4 | Separate commits do not prevent gate weakening | RV-001-M4 strengthened: independent approval, old-vs-new fixture run, justification | PROPOSED_FIX |
| MAN-05 | RV-006 | Python -O can disable assertions | RV-006-M2 added; lg-001 audited: 0 bare asserts, tests pass with and without -O | PROPOSED_FIX |
| MAN-06 | RV-013 | No independent route for every claim | RV-013-M1 modified; RV-013-M2 added (NO_INDEPENDENT_ROUTE + alternative evidence) | PROPOSED_FIX |
| MAN-07 | RV-014 | Keyword scanning cannot show a package is conclusion-free | RV-014-M1 rewritten: manifest categories, inspection, reviewer disclosure; RV-030-M1 follows | PROPOSED_FIX |
| MAN-08 | RV-019 | Static scanning cannot show absence of hidden dependencies | RV-019-M2 added: kernel compile, elaborated inspection, dependency closure, per-declaration axioms | PROPOSED_FIX |
| MAN-09 | RV-022 | Exact arithmetic excludes rigorous numerical methods | RV-022-M1/M2: four computation evidence classes | PROPOSED_FIX |
| MAN-10 | RV-033 | One row per requirement per gate double-counts | RV-033-M1: one scoring row per requirement per project; gates are metadata | PROPOSED_FIX |
| MAN-11 | RV-039 and others | BLOCKED appears to satisfy a replay criterion | RV-039-M1 corrected; RV-005-M4 added (general rule); whole-manual search found RV-024-M1 and RV-016-M2 with the same flaw (INT-01, INT-02), corrected | PROPOSED_FIX |
| MAN-12 | RV-004; RV-005; RV-034; RV-040 | Scope of certification vs coverage not separated | RV-004-M3/M4, RV-005-M5, RV-034-M4, RV-040-M1/M2: frozen Scope Declaration, four dimensions | PROPOSED_FIX |
| MAN-13 | chapter maturity labels | Backlog items classified as automated | Labels replaced by IMPLEMENTED_TESTED / IMPLEMENTED_UNTESTED / PARTLY / PROPOSED / CHECKLIST; every chapter re-assessed (Appendix G) | PROPOSED_FIX |
| MAN-14 | all 63; RV-023 | Acceptance criteria do not test every clause | Clause-by-clause audit by the author (Appendix H): 11 criteria completed; RV-023-M1 now tests all six clauses; independent audit still required | PROPOSED_FIX |
| MAN-15 | RV-026 | Documenting a surviving mutant is insufficient | RV-026-M1: material surviving mutants block acceptance; others need independent documented approval | PROPOSED_FIX |
| INT-01 | RV-024-M1 | Criterion let an unexecuted workflow be 'labelled NOT RUN' and still pass | Corrected (found by the MAN-11 whole-manual search) | PROPOSED_FIX |
| INT-02 | RV-016-M2 | Criterion let logged mismatches satisfy 'matches verbatim' | Corrected (MAN-11 search) | PROPOSED_FIX |
| INT-03 | Appendix A lesson 1 | Unsupported generalization: 'the same model family finds the same things, so a different family found more' | Replaced by a case-specific statement; no model-family generalization is claimed | PROPOSED_FIX |
| INT-04 | DAN-PR-README | Said the history test ran in the cloud copy; it SKIPPED there (no upstream history) | README corrected on 2026-12-08; RV-010-M2 now requires 0 skipped | PROPOSED_FIX |
| INT-05 | Appendices A, D | Reported and executed results were not distinguished | Appendix F added with evidence classes per case-study result | PROPOSED_FIX |
