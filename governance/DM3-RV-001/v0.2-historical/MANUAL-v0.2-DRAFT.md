# dm3-lab Research Integrity, Verification and Reproducibility: Policies and Procedures Manual
Version 0.2 DRAFT, 8 December 2026. Proposed standard; not adopted. Owner: dm3-lab. First external collaborator: Dan Hawkley (RLT). Both parties must review before adoption. Supersedes v0.1 (kept unchanged).

Foundation: Dan's Shared Certification Protocol v0.1 (RLT-CERT-001F), whose gates CERT-01 to CERT-08 are the spine. Status vocabulary: PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE(with justification); external acceptance PENDING/ACCEPTED/REJECTED. Partial, conditional or unverified is not PASS; no PASS propagates between gates.

## Permanent principles
- P1. We do not lower the verification standard to accommodate the available infrastructure. We improve the infrastructure until it can satisfy the standard.
- P2. Provenance is never rewritten to make a gate pass. Superseded baselines are preserved as historical and verified against history (RV-010, RV-032). Example: LG manifest keeps 8be1a3d (historical) and 176e91e (candidate).
- P3. Evidence from a different toolchain, host or library version is supporting evidence, labelled as such; it moves no gate.
- P4. Finite computation and agreement between models are not mathematical proof.
- P5. Records of different projects (Euler, LG) are kept in separate files; one project's score never offsets another's.

## How to read a chapter
Each chapter has: Purpose; Mandatory requirements (unique ids RV-nnn-Mk, each with an objective acceptance criterion); Recommended practice (not mandatory, not scored); Procedure; Required evidence; Acceptance criterion; Failure handling; Executable procedure (status: AUTOMATED = a script or test in the repositories runs it; PARTLY = scripts cover part; CHECKLIST = human procedure with a template; no script exists yet). Items marked CHECKLIST or PARTLY appear in the automation backlog at the end. This manual does not claim a checklist is automated.

## Mandatory versus recommended
Only items in a chapter's requirements table are mandatory and scored. The full list is exported as MANDATORY-REQUIREMENTS.tsv, status PROPOSED: no requirement is in force for any project until both parties mark the list AGREED (RV-033). Recommended practices are never scored. The manual is general-purpose: Euler and LG appear only as case studies and as reference implementations of executables.

## Gate map
| Gate | Chapters |
|---|---|
| CERT-01 Source identity | 06, 07, 09, 10, 23, 28 |
| CERT-02 Declaration inventory | 08, 19, 20 |
| CERT-03 Axiom dependencies | 19, 20, 25 |
| CERT-04 Statement fidelity | 03, 07, 17, 21, 29, 30 |
| CERT-05 Mathematical completeness | 04, 08, 13, 18, 21, 29 |
| CERT-06 Environment provenance | 09, 15, 24, 39 |
| CERT-07 Replay | 22, 24, 25, 27, 29 |
| CERT-08 Receipt | 35, 36, 38, 39 |
| Cross-cutting | 01, 02, 05, 11, 12, 14, 16, 26, 31-34, 37, 40 |


# Part I Governance


## RV-001 Research integrity and ethical standards
Gates: all

**Purpose.** Make honest reporting the default and checkable.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-001-M1 | Every claim is labelled CHECKED, READ, IMPORTED, INFERRED or UNVERIFIED (RV-016). | A script or reviewer finds 0 claim sentences without a label and a path or command in the report. |
| RV-001-M2 | Negative and null results are reported. | The report lists every failed or null check run, with raw output attached. |
| RV-001-M3 | Nothing is presented as stronger than its evidence. | For each claim, the register's evidence class is not stronger than the executed evidence (reviewer spot-check of all rows, 0 mismatches). |
| RV-001-M4 | The standard is not lowered to fit the available infrastructure; the infrastructure is improved until it meets the standard. | No gate threshold, test or parameter was changed in the same commit as the result it governs; changes to checks are in separate commits. |

**Procedure.**
1. Open each report with scope and non-scope.
2. Label every statement; attach a path or command.
3. Record failures with raw output before fixing anything.
4. Disclose AI involvement and which parts no human has checked.

**Required evidence.** Labelled report; raw logs; AI-use disclosure.

**Chapter-level acceptance.** All requirements above met. Every claim in a published statement traces to a labelled item in the evidence register.

**Failure handling.** An unlabelled or overstated claim is withdrawn or relabelled within the same release; log it as a finding (RV-031).

**Recommended practice (not mandatory; not scored).** Keep a one-page 'what this does not show' in every release.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST: templates/REFEREE-REPORT.md


## RV-002 Roles, responsibilities and accountability
Gates: all

**Purpose.** Make who may do what explicit.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-002-M1 | Roles: author, referee 1, referee 2, reconciler, release authorizer. | VERIFICATION_SPEC.md names a holder for each of the 5 roles and no name holds both author and referee on the same claim. |
| RV-002-M2 | The author never certifies own work; referees never certify; only the release authorizer, with both parties' sign-off, may authorize a public claim (RV-035, RV-037). | No compliance row has reviewer equal to author; no public statement was issued without both sign-offs recorded. |

**Procedure.**
1. Name each role per project in VERIFICATION_SPEC.md.
2. Record the person or model, session id and date for each role.
3. The reconciler may not be a referee on the same findings.

**Required evidence.** Role table with session ids.

**Chapter-level acceptance.** All requirements above met. Every register row names a reviewer, model and date.

**Failure handling.** A row without a named reviewer is NOT_RUN.

**Recommended practice (not mandatory; not scored).** Rotate the reconciler role between releases.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST: registers/*COMPLIANCE.tsv columns reviewer, reviewer_model


## RV-003 Independence of reviewers
Gates: CERT-04,05

**Purpose.** Prevent correlated errors.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-003-M1 | A reviewer is independent only if it saw no other reviewer's conclusions before its first report and shares no session with the author. | The report records the first-report timestamp and the list of documents the reviewer had; none contains another reviewer's conclusions. |
| RV-003-M2 | Two runs of one model family are labelled as such. | Each report states its model family; any pair from one family is labelled as such in the register. |

**Procedure.**
1. Build an evidence-only package (RV-014).
2. Open a fresh session; paste only the package and the referee instructions.
3. Reviewer records what it saw and when.
4. Label the report blind or NOT BLIND.

**Required evidence.** Session id, package hash, first-report timestamp, blind flag.

**Chapter-level acceptance.** All requirements above met. Blind flag is 'yes' only with a package free of conclusions.

**Failure handling.** Leak discovered: relabel NOT BLIND, keep the report, add a fresh blind pass.

**Recommended practice (not mandatory; not scored).** Prefer reviewers from different model families.

**Executable procedure** (reference implementation; the policy does not depend on it). PARTLY: package builder (see backlog B-3); flag column in COMPLIANCE.tsv


## RV-004 Research classification and verification scope
Gates: CERT-05

**Purpose.** State exactly what can and cannot be verified.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-004-M1 | Every project declares scope classes: formalized in Lean, finite computation, imported from literature, not formalized. | Every claim row has exactly one class from {formalized, finite computation, imported, not formalized}. |
| RV-004-M2 | A result is never promoted across classes. | No row's class changed upward without new executed evidence linked in the register. |

**Procedure.**
1. List claims; assign one class each (CLAIM_REGISTER.tsv).
2. Mark geometric or analytic gaps explicitly.
3. Review the classes at every release.

**Required evidence.** CLAIM_REGISTER.tsv with a class per row.

**Chapter-level acceptance.** All requirements above met. No claim lacks a class; no row cites a class stronger than its evidence.

**Failure handling.** Reclassify downward and re-run affected gates.

**Recommended practice (not mandatory; not scored).** Review classes at every release.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED (partial): registers/CLAIM_REGISTER.tsv schema check (backlog B-1)


## RV-005 Acceptance and certification standards
Gates: all

**Purpose.** Define PASS and what it does not mean.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-005-M1 | Statuses: PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE(with justification). | All 5 status words are used only from this set; a script finds 0 other status strings in the registers. |
| RV-005-M2 | Partial, conditional, unverified or blocked is not PASS. | No row marked PASS has a note containing partial, conditional, unverified, blocked or pending. |
| RV-005-M3 | No PASS propagates between gates. 'Certified', 'verified', 'complete', '100%' only per RV-005. | No gate row cites another gate's PASS as its evidence; a certification word appears only per RV-037. |

**Procedure.**
1. Define the mandatory list jointly before measuring.
2. Score only against the agreed list.
3. Report per project; never average projects.

**Required evidence.** Agreed mandatory-requirements file, compliance register.

**Chapter-level acceptance.** All requirements above met. All mandatory rows PASS with linked evidence and no unresolved material finding.

**Failure handling.** Any non-PASS row blocks the claim; do not add waivers.

**Recommended practice (not mandatory; not scored).** Publish the mandatory list as a versioned file.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED: compliance check script (backlog B-2) over COMPLIANCE.tsv


# Part II Research operations


## RV-006 Research project initialization
Gates: CERT-01

**Purpose.** Start every project reproducibly.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-006-M1 | Each project starts with a frozen directory layout, VERIFICATION_SPEC.md, CLAUDE.md, GPT_REFEREE.md, registers, a pin file and a provenance log. | The initial commit contains the 7 template items (spec, CLAUDE.md, GPT_REFEREE.md, registers, pin file, provenance log, test runner) and the test runner exits 0. |

**Procedure.**
1. Copy verification-system/ from the template.
2. Fill the pin file (toolchain, library commits, candidate commit).
3. Create the first provenance entry (RV-009).
4. Run the verifier unit tests.

**Required evidence.** Initial commit hash; pin file; empty registers.

**Chapter-level acceptance.** All requirements above met. python3 -I -S -B -O test_replay_checks.py passes on the initial commit.

**Failure handling.** Missing file: stop; no claim may be registered before the layout is complete.

**Recommended practice (not mandatory; not scored).** Use a throwaway clone to rehearse initialization.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED: research/lg-001/test_replay_checks.py, verification-system/


## RV-007 Manuscript decomposition and claim registration
Gates: CERT-01,04

**Purpose.** Make every statement addressable.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-007-M1 | Every theorem, lemma, proposition, corollary, remark with a claim and example with numbers gets a row: id, text, page, class, Lean declaration (file:line) or 'none'. | Number of statements in the manuscript equals number of register rows (reviewer count, 0 difference); every row has page, class, declaration or 'none'. |

**Procedure.**
1. Extract text; record the manuscript sha256 by recomputation.
2. List statements page by page.
3. Fill the matrix columns (statement, declaration, assumptions, equivalence, dependencies, evidence, completeness, obligations).
4. Two referees fill independently; reconcile.

**Required evidence.** Manuscript digest (recomputed), CLAIM_REGISTER.tsv.

**Chapter-level acceptance.** All requirements above met. Every statement has a row; every row names a status.

**Failure handling.** Missing statement found later: add row, re-run fidelity for dependents.

**Recommended practice (not mandatory; not scored).** Extract text with two tools and diff them.

**Executable procedure** (reference implementation; the policy does not depend on it). PARTLY: FIDELITY-MATRIX template; extraction by pdftotext


## RV-008 Definitions, assumptions and dependencies
Gates: CERT-02,05

**Purpose.** Expose what each result rests on.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-008-M1 | Imported results are explicit hypotheses of the theorem, listed as IMPORTED; never Lean axioms. | Every imported result appears as a theorem hypothesis (grep finds 0 Lean axiom declarations) and as an IMPORTED row. |
| RV-008-M2 | Definitions that change meaning under a translation (natural subtraction, empty sets, j=0) are listed. | Each translation hazard found is recorded as a row note; the reviewer checks 0 unrecorded hazards among the statements. |

**Procedure.**
1. List definitions and their Lean counterparts.
2. List assumptions the formal statement adds or drops.
3. List each imported result with citation and whether it was read first-hand.

**Required evidence.** Assumption ledger.

**Chapter-level acceptance.** All requirements above met. Each formal statement's added or dropped assumptions are recorded.

**Failure handling.** Undeclared assumption found: FAIL CERT-04 for that row.

**Recommended practice (not mandatory; not scored).** Keep a glossary of paper symbols to Lean names.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST


## RV-009 Research provenance and session identification
Gates: CERT-01,06

**Purpose.** Tie every output to who, what, when.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-009-M1 | Every session produces a provenance record: model, account, date, inputs, outputs, tools, environment, what was not read. | For every file in the evidence register there is a provenance record with model, date, inputs and outputs hashes (0 missing). |

**Procedure.**
1. Fill templates/SESSION-PROVENANCE.md at start and end.
2. Hash inputs and outputs.
3. Store the record beside the output.

**Required evidence.** SESSION-PROVENANCE.md per session.

**Chapter-level acceptance.** All requirements above met. No evidence file lacks a provenance record.

**Failure handling.** Reconstruct from transcripts and mark RECONSTRUCTED.

**Recommended practice (not mandatory; not scored).** Store provenance next to the artifact, not in a separate system.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST: templates/SESSION-PROVENANCE.md


## RV-010 Repository structure and version control
Gates: CERT-01

**Purpose.** Keep history trustworthy.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-010-M1 | Provenance is never rewritten to make a gate pass. | git diff of historical entries between commits shows no change to a historical blob or commit. |
| RV-010-M2 | Superseded baselines stay in the manifest as 'historical' and are checked against git history; sealed files are never edited, only superseded. | The preflight exits 0 with the history test executed (not skipped). |
| RV-010-M3 | Contributors' commits are preserved. | git log shows each contributor commit still reachable from the integrated head. |

**Procedure.**
1. Pin candidate and historical commits in the manifest.
2. Run the preflight that checks both against history.
3. Make corrections in new commits.
4. Clone with full history for verification.

**Required evidence.** verification-manifest.json with candidate and historical entries.

**Chapter-level acceptance.** All requirements above met. Preflight passes; history test runs (not skipped).

**Failure handling.** Shallow clone: fail closed and fetch history. Mismatch: FAIL CERT-01, fix the manifest in a new commit, keep the old one.

**Recommended practice (not mandatory; not scored).** Tag baselines.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED: replay_checks.py preflight, test_replay_checks.py (LG-1 patch)


# Part III AI-assisted research


## RV-011 GPT operating procedures
Gates: all

**Purpose.** Use GPT as an independent referee.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-011-M1 | GPT receives GPT_REFEREE.md and an evidence-only package; reports in its own folder; cannot see the author's disk; says BLOCKED rather than guess. | The GPT report contains: model, date, package sha256, blind flag, list of BLOCKED items, raw transcripts for every executed command. |

**Procedure.**
1. Build the package (RV-014).
2. Paste GPT_REFEREE.md first.
3. Require raw transcripts, not summaries.
4. File the report unedited.

**Required evidence.** GPT report, transcripts, package hash.

**Chapter-level acceptance.** All requirements above met. Report states model, environment, blind flag, what it could not access.

**Failure handling.** A report with paraphrased outputs is returned for raw transcripts.

**Recommended practice (not mandatory; not scored).** Ask GPT for its own derivation before it reads yours.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST: verification-system/GPT_REFEREE.md


## RV-012 Claude operating procedures
Gates: all

**Purpose.** Use Claude as an independent referee.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-012-M1 | Claude receives CLAUDE.md; works from primary sources; labels every statement; never pushes, merges, sends or announces. | The Claude report contains the same items as RV-011 and 0 statements labelled CHECKED without an environment. |

**Procedure.**
1. Retrieve and hash primary sources.
2. Run, label, report.
3. Propose fixes as tested patches.

**Required evidence.** Claude report, transcripts, patches.

**Chapter-level acceptance.** All requirements above met. As RV-011.

**Failure handling.** As RV-011.

**Recommended practice (not mandatory; not scored).** Ask Claude to propose tests before fixes.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST: verification-system/CLAUDE.md


## RV-013 Independent model review
Gates: CERT-04,05

**Purpose.** Get a second opinion that is not a copy.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-013-M1 | Review uses different routes where possible (independent algorithm, not a rerun), and says where the routes share an input. | Each independent route has: description, >=2 negative controls, >=2 mutation tests that fail as expected, and a written list of shared inputs and blind spots. |

**Procedure.**
1. Pick an independent route per claim class.
2. Write negative controls and mutation tests.
3. Record shared inputs and blind spots.

**Required evidence.** Route description, controls, blind-spot list.

**Chapter-level acceptance.** All requirements above met. Controls fail when they should; blind spots listed.

**Failure handling.** No independent route available: say so; the claim stays at READ.

**Recommended practice (not mandatory; not scored).** Write the independent route before reading the other referee's.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED: independent/run_all.sh (LG case)


## RV-014 Cross-model evidence transfer
Gates: all

**Purpose.** Move evidence between models without leaking conclusions.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-014-M1 | Packages carry inputs, scripts, fixtures, environment manifests and commands only; reports are exchanged after both are filed. | The package manifest lists every file with sha256, and a scan for the words certified, passed, verified, conclusion over author prose finds 0 conclusions about the reviewed work (reviewer confirms hits). |

**Procedure.**
1. Freeze commit and hashes.
2. Build package without conclusions.
3. Fresh session per model.
4. Exchange reports after both filed.
5. Re-run, do not trust either report.

**Required evidence.** Package manifest with sha256; order-of-seeing log.

**Chapter-level acceptance.** All requirements above met. Package scan finds no conclusion text.

**Failure handling.** Leak: label NOT BLIND.

**Recommended practice (not mandatory; not scored).** Give packages a README listing commands only.

**Executable procedure** (reference implementation; the policy does not depend on it). PARTLY: backlog B-3 (package builder with conclusion scan)


## RV-015 Context preservation and session recovery
Gates: CERT-06

**Purpose.** Survive context loss without losing facts.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-015-M1 | State that matters (pins, hashes, decisions, open findings) is written to files and project memory, not left in a session. | The project record contains pins, hashes, decisions and open findings, updated at each milestone (git log shows entries). |
| RV-015-M2 | After a context reset the next session reads the files first. | After a reset a fresh session answers a 10-question status check from the record with 0 contradictions. |

**Procedure.**
1. Write decisions and statuses to the project record at each milestone.
2. Keep a running findings ledger.
3. After a reset, re-read the record and re-verify any number it cites before reuse.

**Required evidence.** Project record, ledger, summary hash.

**Chapter-level acceptance.** All requirements above met. A fresh session can state current status from files alone.

**Failure handling.** A number that cannot be re-derived is demoted to UNVERIFIED.

**Recommended practice (not mandatory; not scored).** Write status to files at the end of every work block.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST


## RV-016 Hallucination detection and unsupported claims
Gates: all

**Purpose.** Catch invented or misremembered facts.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-016-M1 | Every claim a correction depends on is re-executed by the reconciler. | For each correction, every claim it depends on has a re-execution log line with command and result. |
| RV-016-M2 | Reconstructed statements (proposition numbers, declaration names, file names) are checked against the primary text. | A random sample of >=10 reconstructed identifiers per report matches the primary text verbatim (0 mismatches) or mismatches are logged. |

**Procedure.**
1. Sample claims in each report.
2. Re-open the primary source; compare verbatim.
3. Record mismatches as findings.

**Required evidence.** Claim re-execution log.

**Chapter-level acceptance.** All requirements above met. No dependency of a correction rests on an unchecked claim.

**Failure handling.** Hallucinated claim in a delivered file: correct, re-issue, log.

**Recommended practice (not mandatory; not scored).** Ask for the exact page and line for every citation.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST (backlog B-4: citation/declaration-name checker)


# Part IV Mathematical verification


## RV-017 Mathematical statement auditing
Gates: CERT-04

**Purpose.** Show formal statements say what the paper says.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-017-M1 | For each formalized statement: exact Lean statement, added or dropped assumptions, equivalence verdict (EQUIVALENT / WEAKER / STRONGER / DIFFERENT), by two referees. | Each formalized statement has: elaborated Lean type, list of added/dropped assumptions, verdict from {EQUIVALENT, WEAKER, STRONGER, DIFFERENT}, by 2 referees whose verdicts match or are reconciled. |

**Procedure.**
1. Read the paper statement and the elaborated Lean type side by side.
2. Check edge cases: empty, zero, saturating subtraction, instance arguments.
3. Record verdict and file:line.

**Required evidence.** Fidelity matrix rows, elaborated #check exports.

**Chapter-level acceptance.** All requirements above met. Two independent verdicts agree or are reconciled with evidence.

**Failure handling.** DIFFERENT or STRONGER/WEAKER unexplained: FAIL CERT-04 for the row.

**Recommended practice (not mandatory; not scored).** Compare elaborated types with pp.explicit.

**Executable procedure** (reference implementation; the policy does not depend on it). PARTLY: FIDELITY-MATRIX.tsv; #check exports via Statements007E.lean


## RV-018 Proof construction and inspection
Gates: CERT-05

**Purpose.** Check proofs, not only outcomes.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-018-M1 | Proof steps used for a claim are inspected by a referee other than the author; a proof the author wrote with an AI agent counts as unchecked until a human or independent referee reads it. | Each in-scope proof has a recorded reader other than its author and a list of lines read; proofs without one are not counted toward CERT-05. |

**Procedure.**
1. Assign proofs to referees.
2. Referee records which lines were read.
3. Gaps become obligations.

**Required evidence.** Read-coverage list.

**Chapter-level acceptance.** All requirements above met. Every proof in scope has a reader recorded.

**Failure handling.** Unread proof stays READ-NONE and cannot support PASS.

**Recommended practice (not mandatory; not scored).** Reviewer writes a one-line summary per lemma.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST


## RV-019 Lean formalization standards
Gates: CERT-02,03

**Purpose.** Make formalization comparable and auditable.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-019-M1 | No sorry, admit, native_decide or custom axiom; every public declaration has a #print axioms report; statements avoid hidden assumptions; instance arguments do not stand in for finiteness. | Static scan finds 0 sorry/admit/native_decide/axiom; every public declaration has a #print axioms line; every module compiles rc=0 at the pin; each theorem's finiteness or non-emptiness assumptions are proven, not supplied as instance arguments, or are listed as assumptions. |

**Procedure.**
1. Static scan.
2. Compile at the pin.
3. Census of all named declarations.
4. Statement export (#check, pp.explicit).

**Required evidence.** Scan output, compile logs, census.

**Chapter-level acceptance.** All requirements above met. Scan clean; compile rc=0; census complete.

**Failure handling.** Any violation: FAIL CERT-02/03 with the offending file:line.

**Recommended practice (not mandatory; not scored).** Prefer statements without instance arguments for finiteness.

**Executable procedure** (reference implementation; the policy does not depend on it). PARTLY: validate_007d.py, static scan in preflight; census via Audit007C/D.lean


## RV-020 Axiom and dependency verification
Gates: CERT-02,03

**Purpose.** Know exactly what each theorem depends on.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-020-M1 | Exact #print axioms report per declaration from the pinned toolchain; allow-list {propext, Classical.choice, Quot.sound}; one canonical report per name; control declarations; strict parser. | compare_axiom_logs (or equivalent) prints MATCH for reports and census at the pin; 0 axioms outside the allow-list; 0 duplicate or missing names; the parser's control declaration with an extra axiom is rejected. |

**Procedure.**
1. Compile Audit files.
2. Compare to the sealed logs with the strict comparer.
3. Run the parser's negative controls.

**Required evidence.** Raw logs with hashes.

**Chapter-level acceptance.** All requirements above met. compare_axiom_logs.py prints MATCH for reports and census; zero non-standard axioms.

**Failure handling.** Difference: FAIL; investigate environment before touching the logs.

**Recommended practice (not mandatory; not scored).** Keep control declarations with each toolchain bump.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED: independent/compare_axiom_logs.py; replay_checks.py audit; f8u_verify_gate.py


## RV-021 Counterexamples and boundary conditions
Gates: CERT-04,05

**Purpose.** Test the edges.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-021-M1 | For every statement, test empty, minimal, and extreme parameters; record any convention that differs between paper and formalization. | The edge-case table includes empty, minimal and one extreme parameter for each statement; each row is consistent or has a recorded convention note. |

**Procedure.**
1. Enumerate edge parameters.
2. Brute-force small cases.
3. Record convention differences.

**Required evidence.** Edge-case table.

**Chapter-level acceptance.** All requirements above met. All edge cases consistent or documented.

**Failure handling.** Counterexample: stop, register as FAIL, notify the author.

**Recommended practice (not mandatory; not scored).** Brute-force every small case once.

**Executable procedure** (reference implementation; the policy does not depend on it). PARTLY: independent/indep_check2.py (Lemma 4.1 on all up-sets)


## RV-022 Computational and numerical verification
Gates: CERT-07

**Purpose.** Use computation honestly.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-022-M1 | Finite computation supports and never replaces proof. | Executed checks report 0 failures; each is run with exact arithmetic (no float comparison) over stated ranges. |
| RV-022-M2 | Exact arithmetic; stated ranges; negative controls; mutation tests; independence from the formal artifact. | Each negative control and mutation test fails on the wrong input (all detected). |

**Procedure.**
1. State ranges and routes.
2. Run with exact arithmetic.
3. Run negative controls and mutations.
4. Record blind spots.

**Required evidence.** Transcripts, check-name lists, ranges.

**Chapter-level acceptance.** All requirements above met. 0 failures; controls and mutations detected.

**Failure handling.** A control that passes wrongly invalidates the run.

**Recommended practice (not mandatory; not scored).** Pin the Python/Node versions used.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED: independent/run_all.sh; verify.js; boundary.js


# Part V Engineering and infrastructure


## RV-023 GitHub repository standards
Gates: CERT-01

**Purpose.** Keep repositories reviewable.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-023-M1 | Protected main, review before merge, signed provenance files, no force-push of evidence, no secrets, license stated. | Settings snapshot shows protected default branch and required review; secret scan of the full history finds 0 hits; license file present. |

**Procedure.**
1. Check branch protection.
2. Check evidence directories are append-only.
3. Check no credentials in history.

**Required evidence.** Settings snapshot.

**Chapter-level acceptance.** All requirements above met. Checklist all yes.

**Failure handling.** Fix before verification continues.

**Recommended practice (not mandatory; not scored).** Use signed commits for evidence.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST


## RV-024 Continuous integration workflows
Gates: CERT-06,07

**Purpose.** Make verification repeatable by machine.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-024-M1 | CI runs the unit tests, the pinned replay, the independent verifier and the strict comparisons; artifacts are kept; pins are explicit; workflows are reviewed before first use. | The workflow file has been reviewed by a second person and executed at least once, with logs retained; unexecuted workflows are labelled NOT RUN. |

**Procedure.**
1. Review the workflow.
2. Run it in a throwaway branch.
3. Archive artifacts.

**Required evidence.** Workflow file, run log, artifacts.

**Chapter-level acceptance.** All requirements above met. Green run plus artifacts match local replay.

**Failure handling.** A workflow that has never run is labelled NOT RUN.

**Recommended practice (not mandatory; not scored).** Run workflows on a clone before the real repo.

**Executable procedure** (reference implementation; the policy does not depend on it). PARTLY: ci/lg-pinned-replay.yml.proposed (not run); manual/ci/gate-tests.yml (not run)


## RV-025 Automated verification gates
Gates: CERT-03,07

**Purpose.** Make gates fail closed.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-025-M1 | Gates reject on any parse ambiguity, empty input, duplicate or missing record; a gate has tests that fail on the unmodified bad input. | For every gate, a hostile-fixture test suite exists and fails when the gate is replaced by an always-pass stub (mutation killed). |

**Procedure.**
1. Write the threat model.
2. Write hostile fixtures.
3. Run mutation checks on the gate.

**Required evidence.** Gate tests, mutation results.

**Chapter-level acceptance.** All requirements above met. Hostile fixtures rejected; mutants killed.

**Failure handling.** Surviving mutant: add test or document why.

**Recommended practice (not mandatory; not scored).** Keep gates under 200 lines.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED: f8u_verify_gate.py tests (PR #42), replay_checks.py tests


## RV-026 Adversarial testing
Gates: all

**Purpose.** Break your own checks.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-026-M1 | Before accepting a gate: threat model; malformed inputs at each grammar boundary; mutation checks; record surviving mutants. | A threat model file exists per gate; every grammar boundary has >=1 malformed fixture; every surviving mutant has a recorded reason. |

**Procedure.**
1. Enumerate boundaries.
2. Build malformed inputs.
3. Mutate the gate.
4. Record survivors.

**Required evidence.** Fixtures, mutation log.

**Chapter-level acceptance.** All requirements above met. No survivor without a recorded reason.

**Failure handling.** Survivor with no reason: gate stays FAIL.

**Recommended practice (not mandatory; not scored).** Fuzz the parser with generated near-miss lines.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED: PR #42 tests; test_checker.py mutations


## RV-027 Failure recovery and regression testing
Gates: CERT-07

**Purpose.** Learn from failures.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-027-M1 | Every fixed defect gets a regression test that fails on the unmodified code; failures are kept as records. | For each defect, the regression test fails on the pre-fix commit and passes on the fix commit (both logs retained). |

**Procedure.**
1. Reproduce on the unmodified code.
2. Add the test.
3. Fix.
4. Re-run all gates affected.

**Required evidence.** Failing-before/passing-after logs.

**Chapter-level acceptance.** All requirements above met. Test fails before, passes after.

**Failure handling.** Cannot reproduce: record as UNREPRODUCED.

**Recommended practice (not mandatory; not scored).** Name tests after the finding id.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED: patch series with tests


## RV-028 Pull requests and upstream contributions
Gates: CERT-01

**Purpose.** Contribute without taking over.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-028-M1 | Preserve the contributor's commits; corrections in separate commits; defects separate from hardening; each correction has a regression test failing on the unmodified code; patches replay with git am on a clean copy; nothing is merged or pushed by a referee. | git am of the series on a clean copy of the contributor's head succeeds; all tests in the series pass; the contributor's commits remain unmodified; separate commits exist for defects and hardening. |

**Procedure.**
1. Clone the contributor's head.
2. Apply the series on a scratch branch.
3. Run all tests.
4. Hand over patches and commands.

**Required evidence.** Patch series, replay log, test output.

**Chapter-level acceptance.** All requirements above met. Series applies cleanly; tests pass; list of not-verified items present.

**Failure handling.** Patch fails to apply: regenerate from the contributor's current head.

**Recommended practice (not mandatory; not scored).** Open the PR as draft first.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED: lg-pr-series (git am replay done); PR #42 series


# Part VI Independent verification


## RV-029 Double-referee methodology
Gates: CERT-04,05,07

**Purpose.** Two passes before reconciliation.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-029-M1 | Freeze; identical packages; independent reviewers; originals preserved; reconcile against primary evidence; fix demonstrated defects; repeat affected gates; record compliance. | Two original reports are retained unmodified before the reconciliation ledger is created (file timestamps and hashes). |
| RV-029-M2 | Agreement is not proof. | The register states agreement is not proof; no ledger row cites 'both agree' as its evidence. |

**Procedure.**
1. Freeze.
2. Package.
3. Two sessions.
4. Preserve.
5. Reconcile.
6. Repair.
7. Re-run.
8. Register.

**Required evidence.** Two original reports, ledger.

**Chapter-level acceptance.** All requirements above met. All mandatory rows PASS and no open material finding.

**Failure handling.** Open finding: loop to step 5.

**Recommended practice (not mandatory; not scored).** Use different effort settings across passes.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST + templates/REFEREE-REPORT.md


## RV-030 Blind review procedures
Gates: CERT-04

**Purpose.** Keep the second review clean.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-030-M1 | The reviewer gets only the frozen artifact, specification and evidence package; reports live in a distinct folder; leaks are recorded and the report labelled NOT BLIND. | The blind-review package passes the RV-014 scan; the report has a blind flag; any leak is recorded. |

**Procedure.**
1. Strip conclusions from the package.
2. Scan for author claims.
3. Run in a fresh session.
4. Record leaks.

**Required evidence.** Package scan, session record.

**Chapter-level acceptance.** All requirements above met. Scan clean.

**Failure handling.** Leak: relabel and schedule a new blind pass.

**Recommended practice (not mandatory; not scored).** Use distinct output folders per reviewer.

**Executable procedure** (reference implementation; the policy does not depend on it). PARTLY: backlog B-3


## RV-031 Findings reconciliation
Gates: all

**Purpose.** Turn two reports into one ledger.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-031-M1 | Each finding: id, severity (defect/hardening/style), file:line, reproduction command, expected vs observed, fix, regression test, verification status. | Every finding row has all 8 fields; each defect row has an executed reproduction command and its output. |
| RV-031-M2 | Defects need an executed reproduction; preferences go to the owner. | Preference items are listed apart and carry an owner decision before they are applied. |

**Procedure.**
1. Merge reports.
2. Re-execute each defect.
3. Classify.
4. Decide per row with the owner.

**Required evidence.** FINDINGS-LEDGER.md.

**Chapter-level acceptance.** All requirements above met. Every row decided; every defect reproduced.

**Failure handling.** Unreproducible: mark UNREPRODUCED and do not fix.

**Recommended practice (not mandatory; not scored).** Number findings per source.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST: PR #42 FINDINGS-LEDGER.md as the model


## RV-032 Corrective action and re-verification
Gates: all

**Purpose.** Close findings properly.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-032-M1 | A fix is accepted only when its regression test passes, all affected gates are re-run, and the old failing record is kept. | The fix commit has a passing regression test; every affected gate has a new dated run record. |
| RV-032-M2 | A baseline is preserved when replaced (RV-010). | The previous baseline remains in the manifest as historical and verified against history. |

**Procedure.**
1. Apply fix in a new commit.
2. Re-run tests and gates.
3. Update registers.
4. Keep both records.

**Required evidence.** Before/after logs, updated registers.

**Chapter-level acceptance.** All requirements above met. Re-run PASS for every affected gate.

**Failure handling.** A fix that breaks another gate is reverted; both logs kept.

**Recommended practice (not mandatory; not scored).** Re-run the full suite, not only affected tests.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED: test suites; registers manual


## RV-033 Compliance measurement
Gates: all

**Purpose.** Measure honestly.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-033-M1 | COMPLIANCE.tsv has one row per mandatory requirement per project and gate. | COMPLIANCE.tsv rows exist for every mandatory requirement of the project; the score is computed by script. |
| RV-033-M2 | Compliance = PASS rows / mandatory rows, reported only after the mandatory list is jointly agreed, per project, never averaged; | No score is published before the mandatory list file is marked AGREED by both parties. |
| RV-033-M3 | Euler and the other project's records are kept in separate files. | Each project has its own register file; the combined score is never computed. |

**Procedure.**
1. Agree the list.
2. Fill rows.
3. Report per project.

**Required evidence.** Separate compliance files per project.

**Chapter-level acceptance.** All requirements above met. Count computed by script from the files.

**Failure handling.** Disagreement on a row: it is NOT PASS until resolved.

**Recommended practice (not mandatory; not scored).** Report counts, not percentages, until the list is agreed.

**Executable procedure** (reference implementation; the policy does not depend on it). AUTOMATED (backlog B-2)


## RV-034 Reciprocal research verification
Gates: all

**Purpose.** Mutual verification, not mutual endorsement.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-034-M1 | Both projects pass the same agreed mandatory list independently. | Both parties' signatures on the same mandatory list file; each project has its own register. |
| RV-034-M2 | Neither announces completion until both are at 100%. | No statement of reciprocal verification exists while either register has a non-PASS row. |
| RV-034-M3 | Each side may audit the other; trust comes from verification. | Each side has received the other's evidence-only package and filed its own report. |

**Procedure.**
1. Agree the mandatory list.
2. Exchange evidence-only packages.
3. Audit each other.
4. Reconcile.
5. Joint statement (RV-040) only when both 100%.

**Required evidence.** Agreed list, both registers, both ledgers.

**Chapter-level acceptance.** All requirements above met. Both registers all PASS.

**Failure handling.** One side below 100%: no joint statement.

**Recommended practice (not mandatory; not scored).** Schedule a joint review of the list.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST + registers


# Part VII Publication and preservation


## RV-035 Manuscript release authorization
Gates: CERT-08

**Purpose.** Release only what is verified and authorized.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-035-M1 | A manuscript or deposit is released only with the release authorizer's sign-off, a frozen hash, a rights audit, and a statement of scope. | The release checklist is complete (all items yes), includes the manuscript hash, rights audit and scope statement, and carries the authorizer's recorded sign-off. |

**Procedure.**
1. Run the checklist.
2. Hash the deliverable.
3. Record sign-off.

**Required evidence.** Checklist, hash, sign-off.

**Chapter-level acceptance.** All requirements above met. All checklist items yes.

**Failure handling.** Missing item: release blocked.

**Recommended practice (not mandatory; not scored).** Use a rights audit template.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST


## RV-036 Zenodo deposits and archival standards
Gates: CERT-08

**Purpose.** Archive reproducibly.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-036-M1 | Deposit metadata, files, hashes and related identifiers are verified against the live record after publication; a new version is made for file changes; the concept and version identifiers are recorded. | After publication, the live record's file list and sha256 equal the prepared list (0 differences) and metadata fields equal the prepared metadata. |

**Procedure.**
1. Prepare metadata and file list with sha256.
2. After publishing, compare live record to the list.
3. Fix by new version.

**Required evidence.** Record URL, file hashes, metadata snapshot.

**Chapter-level acceptance.** All requirements above met. Live record equals the list.

**Failure handling.** Mismatch: new version; keep the old record.

**Recommended practice (not mandatory; not scored).** Keep a concept DOI and version DOIs table.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST (backlog B-5: live-record comparer)


## RV-037 Public claims and announcements
Gates: all

**Purpose.** Control what is said in public.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-037-M1 | No announcement of certification or reciprocal verification without RV-005 satisfied and both parties' sign-off. | Each claim in the draft statement maps to a PASS row or a stated limitation; both parties' sign-offs are recorded. |
| RV-037-M2 | Another party's numbers are quoted as 'reported, not independently verified' until reproduced. | Every figure from another party is quoted with the words 'reported, not independently verified' unless reproduced and linked. |

**Procedure.**
1. Draft.
2. Check each claim against the register.
3. Both parties sign.
4. Publish.

**Required evidence.** Claim-to-register trace.

**Chapter-level acceptance.** All requirements above met. Every claim traces to a PASS row or a labelled limitation.

**Failure handling.** Overstated public claim: correct publicly and log.

**Recommended practice (not mandatory; not scored).** Ask for a second reader on public text.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST


## RV-038 Corrections, withdrawals and addenda
Gates: CERT-08

**Purpose.** Fix the public record.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-038-M1 | Errors in released material are corrected by a dated addendum or new version; the original stays reachable; the reason is stated. | The addendum or new version is dated, states the reason, and links to the original, which remains retrievable. |

**Procedure.**
1. Identify the error.
2. Write the addendum.
3. Update registers.

**Required evidence.** Addendum, updated register.

**Chapter-level acceptance.** All requirements above met. Original and addendum both reachable.

**Failure handling.** Cannot retract: add a notice.

**Recommended practice (not mandatory; not scored).** Keep an errata page.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST


## RV-039 Long-term reproducibility
Gates: CERT-06,08

**Purpose.** Keep it re-runnable.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-039-M1 | Pins, environment manifests, containers or lock files, and evidence hashes are archived with the deposit; replay instructions are tested on a clean machine at least once per release. | The archive contains pins, environment manifest and hashes; a clean-host replay log exists dated within the release cycle, or the status is BLOCKED with the reason. |

**Procedure.**
1. Archive pins and hashes.
2. Test replay on a clean host.
3. Record host and date.

**Required evidence.** Environment manifest, replay log.

**Chapter-level acceptance.** All requirements above met. Replay on a clean host passes or is BLOCKED with reason.

**Failure handling.** Environment unavailable: record BLOCKED, never infer.

**Recommended practice (not mandatory; not scored).** Archive container or lock files.

**Executable procedure** (reference implementation; the policy does not depend on it). PARTLY: REPLAY-PINNED.md, verify-all.sh


## RV-040 Joint verification statements
Gates: all

**Purpose.** Say exactly what was jointly verified.

**Mandatory requirements** (each is a unique identifier; each must be met and is checked by its objective criterion):

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-040-M1 | The statement lists manuscripts and commit hashes, reviewers, models and sessions, evidence, scope and limitations, and is reviewed by both parties before publication. | The statement contains: manuscripts and commit hashes, reviewers, models, sessions, evidence list, scope and limitations, and both parties' signed review. |
| RV-040-M2 | It is issued only when both projects meet 100% of the agreed mandatory list. | The statement is generated only when both registers show all mandatory rows PASS. |

**Procedure.**
1. Compile from registers.
2. Both parties review.
3. Publish with hashes.

**Required evidence.** Signed statement, registers.

**Chapter-level acceptance.** All requirements above met. Both registers all PASS; both sign.

**Failure handling.** Any non-PASS row: no statement.

**Recommended practice (not mandatory; not scored).** Publish evidence hashes with the statement.

**Executable procedure** (reference implementation; the policy does not depend on it). CHECKLIST


# Automation backlog (what does NOT yet run by machine)
| Chapter | Title | Current status |
|---|---|---|
| 1 | Research integrity and ethical standards | CHECKLIST: templates/REFEREE-REPORT.md |
| 2 | Roles, responsibilities and accountability | CHECKLIST: registers/*COMPLIANCE.tsv columns reviewer, reviewer_model |
| 3 | Independence of reviewers | PARTLY: package builder (see backlog B-3); flag column in COMPLIANCE.tsv |
| 7 | Manuscript decomposition and claim registration | PARTLY: FIDELITY-MATRIX template; extraction by pdftotext |
| 8 | Definitions, assumptions and dependencies | CHECKLIST |
| 9 | Research provenance and session identification | CHECKLIST: templates/SESSION-PROVENANCE.md |
| 11 | GPT operating procedures | CHECKLIST: verification-system/GPT_REFEREE.md |
| 12 | Claude operating procedures | CHECKLIST: verification-system/CLAUDE.md |
| 14 | Cross-model evidence transfer | PARTLY: backlog B-3 (package builder with conclusion scan) |
| 15 | Context preservation and session recovery | CHECKLIST |
| 16 | Hallucination detection and unsupported claims | CHECKLIST (backlog B-4: citation/declaration-name checker) |
| 17 | Mathematical statement auditing | PARTLY: FIDELITY-MATRIX.tsv; #check exports via Statements007E.lean |
| 18 | Proof construction and inspection | CHECKLIST |
| 19 | Lean formalization standards | PARTLY: validate_007d.py, static scan in preflight; census via Audit007C/D.lean |
| 21 | Counterexamples and boundary conditions | PARTLY: independent/indep_check2.py (Lemma 4.1 on all up-sets) |
| 23 | GitHub repository standards | CHECKLIST |
| 24 | Continuous integration workflows | PARTLY: ci/lg-pinned-replay.yml.proposed (not run); manual/ci/gate-tests.yml (not run) |
| 29 | Double-referee methodology | CHECKLIST + templates/REFEREE-REPORT.md |
| 30 | Blind review procedures | PARTLY: backlog B-3 |
| 31 | Findings reconciliation | CHECKLIST: PR #42 FINDINGS-LEDGER.md as the model |
| 34 | Reciprocal research verification | CHECKLIST + registers |
| 35 | Manuscript release authorization | CHECKLIST |
| 36 | Zenodo deposits and archival standards | CHECKLIST (backlog B-5: live-record comparer) |
| 37 | Public claims and announcements | CHECKLIST |
| 38 | Corrections, withdrawals and addenda | CHECKLIST |
| 39 | Long-term reproducibility | PARTLY: REPLAY-PINNED.md, verify-all.sh |
| 40 | Joint verification statements | CHECKLIST |

Named backlog items: B-1 claim-register schema validator; B-2 compliance counter that reads COMPLIANCE.tsv files per project and refuses a joint figure unless the mandatory list file is marked AGREED; B-3 evidence-package builder with a conclusion-text scan; B-4 citation/declaration-name checker against primary text; B-5 Zenodo live-record comparer.


# Appendices

## Appendix A. Case study: PR #42 (TOTOGT/DM3-lab), the first operational case
Contribution: Dan Hawkley's hardening of the R10 axiom-report gate (head 35f0f827, base 46c6cae). Process followed: provenance record; two blind Claude referee passes (A: formal integrity, B: software/adversarial); consolidated ledger; corrective patch in two commits; GPT pass (not blind) that found three further boundary cases; Claude re-reproduced them. Findings: F-1 axiom-free report accepted only as last line (false FAIL); F-2 `axioms` mode vacuous PASS with no names; F-3 CRLF regression on direct call; F-4 test gaps; GPT-01/02 near-miss lines ignored; GPT-03 axioms mode ignores error text (workflow calls only final/verify). Lessons: (1) the same model family finds the same things, so a different family found more; (2) shipping only hashes blocked replay; (3) "15 adversarial cases" was 13 adversarial and 2 controls; (4) claims like "VPS confirmed" are recorded as reported until reproduced; (5) tests that are not wired into CI do not gate anything.
Threat model used: input is compiler stdout+stderr after source-pin preflight; Lean prints one space; hostile-log model = extra text in the log; guarantee = parser guarantee, not mathematical correctness.
Full record: ../FINDINGS-LEDGER.md, ../PROVENANCE.md.

## Appendix B. Master instructions (short; to be placed in the repository as CLAUDE.md and GPT_REFEREE.md)
Claude (executor/repairer): work only in the repository and the evidence folder; label every claim CHECKED/READ/INFERRED/UNVERIFIED; never state that Lean compiled without a `#print axioms` report; do not modify mathematical statements; correct only demonstrated defects, one commit per class; write a failing test first; no push, merge, deployment or CI run without the owner's authorization; report what was not verified.
GPT (independent referee): receive the frozen evidence package only; file the first report before reading any Claude report; re-execute rather than trust; state "blind" or "not blind"; define the threat model before proposing corrections; distinguish parser compliance from mathematical correctness; list reproduction commands.

## Appendix C. Templates
templates/COMPLIANCE.tsv, templates/REFEREE-REPORT.md, templates/SESSION-PROVENANCE.md, ci/gate-tests.yml (proposed workflow, NOT RUN).

## Appendix D. Case study 2: RLT-LG-001 (thinkthoughts/rlt), the first reciprocal mathematical verification (DRAFT, in progress)

Purpose: show the procedure on the other party's work, with the same rules that bind Euler. Status of the case: provisional, see LG-AUDIT-v0.2.md. Chapters illustrated: RV-003 (independence), RV-005 (completion language), RV-014 (cross-model transfer), RV-020 (axiom and dependency verification), RV-026 (adversarial testing), RV-029/030 (double verification, blind review), RV-031 (reconciliation), RV-034 (reciprocity).

Sequence and lessons
1. Retrieve the primary source before judging anything. The manuscript was first reported missing, then found as an earlier upload. Lesson (RV-014): when a hand-off says a source is missing, search the shared stores first; record where it was found.
2. Recompute identity at byte level, yourself. The author's own note recorded the PDF digest as "unconfirmed until a byte-level replay"; recomputing the full SHA-256 on the held copy closed it. Lesson (CERT-01): a digest quoted in a document is a claim; the recomputation is the evidence. Keep the manuscript private unless authorized.
3. Separate three claim classes in every report: formalized combinatorics, finite computation, unformalized mathematics (here: the geometric identification). Never let one stand in for another (RV-005). Dan's own scope statements were adopted as written and then checked against the source.
4. Add an independent route, not a copy. The paper's displayed identities were re-derived from the Demazure character formula (BFS over the coset graph, monomial divided-difference operators, exact Fractions), sharing no code or formula with the Lean modules or Dan's scripts: 1,699 checks, 0 failures. Lesson (RV-026): controls that can fail (parity-free count, wrong half-value, wrong window, reversed reduced word) belong in the test suite, and the report states the route's blind spots (it shares the paper's input (G1); m<=4 only).
5. Reproduce the author's numbers before building on them, and run the author's own tests. His 16-test suite failed 2 on the published tree. Cause: a pin inconsistency (manifest 8be1a3d vs tree 176e91e) found only by comparing git blob hashes with full history. Lesson (CERT-01/06): CI must include a pin-consistency test that fails when manifest and tree diverge; a stale pin is a different defect class from a wrong proof.
6. Compare prose against sealed artifacts. The prose said nine dependency identities PASS; the sealed JSON said FAIL. A tool defect explained it, but the artifact still reads FAIL. Lesson (RV-005): a claim is as strong as its sealed artifact; re-seal after fixing the tool.
7. Label environment honestly. A compile under a different Lean/Mathlib was run and reproduced 149/149 axiom reports; it is recorded as supporting, non-pinned evidence and does not move any gate (CERT-07 needs the pin). No PASS propagates.
8. Propose fixes as patches with tests, to the author, and let him decide pins. The re-pin and preflight patches were tested on scratch copies; nothing was applied to his repository, nothing was sent.
9. Do not recreate completed work: reuse his replay_007f.sh, seal_007g.py, validate_007d.py and Audit files; add only what he lacks.
10. Hand to the second referee with sources and executable evidence (see GPT-HANDOFF-LG-v0.2.md), asking for its own conclusions before it reads ours where feasible.

## Appendix E. Policy decisions recorded
- LG-1: both 8be1a3d (historical baseline) and 176e91e (repaired candidate) are preserved; the manifest distinguishes their roles; the change needs the author's approval. Becomes RV-010/RV-032 policy.
- Principle P1 as stated above.
