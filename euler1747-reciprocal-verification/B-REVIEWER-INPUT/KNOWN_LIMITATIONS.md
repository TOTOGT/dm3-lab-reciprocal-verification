# KNOWN LIMITATIONS — read before you start (disclosure, not a verdict)
## 1. The dm3-lab verification infrastructure is NOT certified
The tooling dm3-lab uses to check project packages (check_project.py, trusted_runner.py, evidence_manifest.py, compliance_calc.py; "DM3-RV v0.4.2") has 13 OPEN findings (GPT-R5-001..013; 9 reported by GPT, 4 by Claude as author; all reproduced author-side by Claude; independent verification incomplete). In summary:
| ID | Weakness |
|---|---|
| R5-001 | commit-anchor inventory ignores bytecode, caches and directory symlinks |
| R5-002 | content digest ignores the executable bit |
| R5-003 | content digest excludes environment pins and the evidence directory |
| R5-004 | content digest does not distinguish symbolic links |
| R5-005 | evidence manifest ignores special files (FIFO) |
| R5-006 | candidate tests run inside the trusted runner's process and can alter its verdict |
| R5-007 | no integrity check of the candidate after test execution |
| R5-008 | tool identity (e.g. Lean) is accepted from printed text |
| R5-009 | findings ledger does not reject unknown severity/status values |
| R5-010 | nested .git directories escape inventory |
| R5-011 | git replacement objects can redirect the expected commit |
| R5-012 | exclusion globs can conceal executables |
| R5-013 | evidence can be authentic without being relevant to the requirement it is cited for |
## 2. What that means for you
- This package does not ask you to run any of that tooling, and no result here depends on it. **Do not use check_project.py, trusted_runner.py, evidence_manifest.py or compliance_calc.py as authority for any PASS.** Fill COMPLIANCE.tsv by hand from your own evidence.
- `f8u_verify_gate.py` (in subject/lean-sources) is an author-written script that parses axiom-report text against an allow-list. It is a separate artifact, not part of the R5 findings, but it has not been independently reviewed and it belongs to the same family of text-parsing gates. Treat its output as an aid. Obtain your own `#print axioms` output and read it yourself (A-03, A-08).
- Any statement in a CI receipt such as "gate PASS" is an author-run machine result, not your verification.
- Where an automated gate is involved, require independently controlled execution and direct inspection of raw evidence.
## 3. Other disclosures about the subject
- HHKK (the source of the statement) is an unrefereed, AI-assisted preprint. This package makes no claim about HHKK's own proof.
- The Lean route depends on an EXTERNAL Ramanujan–Petersson development at a pinned commit; its provenance is pinned, but it has not been audited by the authors (A-06 asks you to).
- A provenance incident is recorded in `subject/ci-evidence/PROVENANCE-INCIDENT-DISCLOSURE.md` (an earlier receipt file was overwritten; it does not concern the run-10 files in this package).
- The classical manuscript (Layer B) is frozen from 30 Nov 2026; its text states that it has not been refereed and that Lean statements in it were not recompiled; the Lean status table in it is historical.
- Not done by the preparers: an independent source-level replay; an audit of the external dependency; external mathematical review. These are what you are being asked to do.
