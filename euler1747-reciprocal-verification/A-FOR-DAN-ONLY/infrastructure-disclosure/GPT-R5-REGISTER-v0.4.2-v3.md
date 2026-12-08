# DM3-RV Consolidated R5 Findings Register v3 (frozen candidate v0.4.2)
Frozen candidate: v0.4.2, sha256 82867ba1b44f7e1e8c0f9d0338cfd7f9cf3666257d481c2573e085a042e5895e. Disposition: revision required. Certification NOT authorized. v0.4.2, all earlier baselines and all reproduction harnesses unchanged. Previous register versions (v1, v2) preserved.

Identifiers belong to the shared register; they do not establish who independently reproduced a defect. R5-010..013 were discovered and author-reproduced by Claude (severities provisional); R5-001 was also reproduced by GPT; R5-002..009 were reported by GPT and reproduced author-side by Claude; R5-006..009 are GPT source-inspection findings. Thirteen findings are OPEN. Independent verification is incomplete. GPT confirmed the v0.4.2 archive digest again, but its extraction timed out on an existing directory, so GPT has no fresh suite results; T15 and T19 are not complete.

| ID | Sev | Finding | Claude reproduction | Status |
|---|---|---|---|---|
| GPT-R5-001 | HIGH | Incomplete commit-anchor inventory (.pyc, __pycache__, directory symlinks) | C5-01,C5-02,C5-03 (+C5-04 nested .git, Claude-additional) | OPEN - DEFECT CONFIRMED |
| GPT-R5-002 | HIGH | Content digest does not protect executable permissions | C5-18 (tree_digest), C5-07; control C5-18b (commit mode DOES catch exec bit) | OPEN - DEFECT REPRODUCED BY CLAUDE; limited to content-digest mode |
| GPT-R5-003 | HIGH | Security-relevant content (PINS.txt, evidence/) excluded from tree digest | C5-17; control C5-17b (commit mode covers both) | OPEN - DEFECT REPRODUCED BY CLAUDE; limited to content-digest mode |
| GPT-R5-004 | HIGH | Content digest does not distinguish symbolic links | C5-03, C5-06, C5-07, C5-07b | OPEN - DEFECT REPRODUCED BY CLAUDE |
| GPT-R5-005 | HIGH | Evidence manifest ignores special entries (FIFO) | C5-19; C5-05 is a different path (commit_anchor) rejected only incidentally | OPEN - DEFECT REPRODUCED BY CLAUDE |
| GPT-R5-006 | HIGH | Candidate tests execute inside the trusted runner process | C5-20 (test module monkeypatches unittest and turns a genuine failure into a pass); C5-11 related (replaced checker) | OPEN - DEFECT REPRODUCED BY CLAUDE |
| GPT-R5-007 | HIGH | No post-execution candidate integrity check | C5-10 | OPEN - DEFECT REPRODUCED BY CLAUDE |
| GPT-R5-008 | MEDIUM | Imprecise Lean environment identity validation | C5-16 (a script printing the pinned text is accepted as the Lean executable; stronger than substring matching) | OPEN - DEFECT REPRODUCED BY CLAUDE |
| GPT-R5-009 | MEDIUM | Incomplete findings-ledger vocabulary validation | C5-13 (unknown severity), C5-21 (unknown status); controls: C5-14 duplicate ids and C5-22 malformed row were rejected (incidentally, not by a schema check) | OPEN - DEFECT REPRODUCED BY CLAUDE (severity, status); duplicate-id and row-width rejection not confirmed as designed behaviour |
| GPT-R5-010 | HIGH (provisional) | Nested .git directories escape inventory | C5-04 | OPEN - AUTHOR-REPRODUCED, AWAITING INDEPENDENT VERIFICATION |
| GPT-R5-011 | CRITICAL (provisional) | Git replacement objects can redirect the expected commit | C5-08 | OPEN - AUTHOR-REPRODUCED, AWAITING INDEPENDENT VERIFICATION |
| GPT-R5-012 | HIGH (provisional) | Exclusion globs can conceal executable files | C5-12 | OPEN - AUTHOR-REPRODUCED, AWAITING INDEPENDENT VERIFICATION |
| GPT-R5-013 | CRITICAL (provisional) | Evidence integrity established without establishing relevance to the requirement | C5-15 | OPEN - AUTHOR-REPRODUCED, AWAITING INDEPENDENT VERIFICATION |
Controls and limits unchanged from v2: R5-002 and R5-003 hold for the content digest only (commit mode catches exec-bit, PINS.txt and evidence/ changes); C5-09 (foreign GIT_DIR) and C5-11 (replaced checker) remain recorded in repro_r5.py results as a rejected-incidentally case and a known limit.

## T18 decision (owner, 2026-12-08)
Routine candidate execution: disposable container. Potentially hostile code: VM or stronger isolation. A Python subprocess is not sufficient. The trusted verifier, authoritative manifests and original evidence stay outside the candidate's writable environment.

## Architecture requirement for the next revision (no implementation, no packaging)
The next revision addresses the complete architecture, not 13 regression tests: shared deterministic inventory with no silent exclusions (R5-001, 002, 004, 005, 010); separate source, environment, evidence and external release manifests (R5-003, 012); verifier and manifests outside the candidate's writable environment and candidate code in a container or VM (R5-006, 007); sanitised git interpretation with replace objects, GIT_* variables and config neutralised (R5-011); executable identity authenticated, not read from printed text (R5-008); closed ledger schema (R5-009); and evidence that is both authentic and RELEVANT to the specific requirement, i.e. bound to a verifier-run result for that requirement id, tool, subject commit and claim (R5-013). Every confirmed defect gets an adversarial test with expected, actual and raw command; all baselines and harnesses are preserved.
