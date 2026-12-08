# dm3-lab · RESEARCH GOVERNANCE SERIES
# Research Integrity, Verification and Reproducibility
## Policies and Procedures Manual

| | |
|---|---|
| Document ID | DM3-RV-001 |
| Version | 0.4.2 - PROPOSED (corrective revisions v0.4, v0.4.1 and v0.4.2 of v0.3; candidate institutional standard; not adopted; AWAITING INDEPENDENT REVIEW) |
| Date | 8 December 2026 |
| Contents | 40 chapters; 74 mandatory requirements (63 carried from v0.2 with IDs preserved, 11 added); every requirement PROPOSED |
| Status | Controlled document - pending reciprocal acceptance. Preserves v0.2 (historical) and v0.3 (frozen candidate) unchanged in the repository |
| Review history | v0.2: independent, non-blind GPT review, 2026-12-08: revision required (MAN-01..MAN-15). v0.3 (frozen candidate, commit d9e612949665) under independent GPT review: second-round findings GPT-R2-001..015 and MAN/QS verdicts. v0.4 answers them; GPT then found GPT-R3-001 (v0.4 checker trusted output printed by the project and accepted fabricated pins); v0.4.1 answers that. Every answer is PROPOSED_FIX_AWAITING_INDEPENDENT_REVIEW (see V04-FINDINGS-LEDGER.md) |
| Owner | dm3-lab. First external collaborator: Dan Hawkley (RLT). Both parties must accept before adoption |

Foundation: Dan's Shared Certification Protocol (RLT-CERT-001F), gates CERT-01 to CERT-08. No requirement is in force for any project until both parties mark the list AGREED. Certification status of every project is unchanged by this document.

## Permanent principles
- P1. We do not lower the verification standard to accommodate the available infrastructure. We improve the infrastructure until it can satisfy the standard.
- P2. Provenance is never rewritten to make a gate pass. Superseded baselines are preserved as historical and verified against history (RV-010, RV-032).
- P3. Evidence from a different toolchain, host or library version is supporting evidence, labelled as such; it moves no gate.
- P4. Finite computation and agreement between models are not mathematical proof.
- P5. Records of different projects are kept separately; one project's result never offsets another's.

## Definitions (normative)
**Status vocabulary** (machine-readable: status-vocabulary.json). PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE. BLOCKED and NOT_RUN count as not met. External acceptance: PENDING, ACCEPTED, REJECTED. No PASS propagates between gates or projects.

**Maturity labels** (v0.4 rule, Appendix G): IMPLEMENTED_TESTED = every machine-checkable clause of the criterion is enforced by a tool in the archive with adversarial tests, leaving only human acts (signatures, publication) as residual; IMPLEMENTED_UNTESTED = a tool exists but has no executed adversarial test in the archive; PARTLY = some machine-checkable clause has no enforcing tool; PROPOSED = designed, not built; CHECKLIST = no tool. A backlog item is never IMPLEMENTED.

**Evidence labels for statements** (canonical, used by every document in the series): CHECKED (executed by the author of the statement, command and output retained), READ (read, not executed), IMPORTED (taken from a source, proof status stated), INFERRED, UNVERIFIED. **Execution qualifier**: EXECUTED_PINNED, EXECUTED_NONPINNED (different toolchain; supporting only), REPORTED_NOT_VERIFIED (another party's figure), NOT_RUN.

**Claim classes** (RV-004): formalized in Lean; finite computation; imported from the literature; not formalized.

**Computation classes** (RV-022): EXACT_SYMBOLIC; CERTIFIED_INTERVAL; VALIDATED_NUMERICAL; EXPLORATORY_FLOAT (never evidence for PASS).

**Dependency proof status** (RV-008): PROVED_IN_PINNED_LIBRARY; PROVED_IN_PROJECT; EXTERNAL_UNFORMALIZED.

**Reviewer dimensions** (RV-003): Independent; Blind; Reproduced; Independently derived; Cross-model. They are separate; a non-blind review can be independent and valuable.

**Scope Declaration**: the frozen list of statements, claims and artifacts, with hashes, evaluated for a project (RV-004). **Applicability Declaration**: the list of mandatory requirements declared NOT_APPLICABLE with justification, approved by both parties before evaluation (RV-005-M1).

**Compliance** C = P / (P+F+B+R) x 100%, over applicable requirements, per project (RV-033-M2). Zero denominator: UNDEFINED. **Release-review inputs** (RV-033-M4) are produced only when C = 100%, the evidence files exist and match their recorded hashes, the Scope Declaration is dated before evaluation, and a valid findings ledger shows no unresolved material finding. **No tool declares certification**; certification and joint statements are human release decisions (RV-035, RV-037, RV-040) made after independently verifying evidence, approvals, scope and findings. **Four reporting dimensions** (never merged): procedural compliance, mathematical coverage, statement fidelity, reproducibility.

**Maturity of the reference procedure for each chapter**: IMPLEMENTED_TESTED (a named script with tests that were executed), IMPLEMENTED_UNTESTED, PARTLY (components named), PROPOSED (a backlog item; nothing exists), CHECKLIST (human procedure with a template). Only IMPLEMENTED_TESTED may be called automated; none of these reference tools has been executed by anyone other than their authors. Maturity describes the reference implementation, not the policy.

## How to read a chapter
Each chapter has: Purpose; Mandatory requirements (unique ids RV-nnn-Mk, each with an objective acceptance criterion); Recommended practice (not mandatory, not scored); Procedure; Required evidence; Chapter-level acceptance; Failure handling; Reference procedure and its maturity. Only items in a requirements table are mandatory and scored. Gate association is metadata. The manual is general-purpose; Euler and LG are case studies only.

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
Gates (metadata): all

**Purpose.** Make honest reporting the default and checkable.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-001-M1 | Every claim is labelled CHECKED, READ, IMPORTED, INFERRED or UNVERIFIED (RV-016). | A script or reviewer finds 0 claim sentences without a label from {CHECKED, READ, IMPORTED, INFERRED, UNVERIFIED} and without a path or command in the report. |
| RV-001-M2 | Negative and null results are reported. | The report lists every failed or null check run, with raw output attached. |
| RV-001-M3 | Nothing is presented as stronger than its evidence. | For each claim, the register's evidence class is not stronger than the executed evidence (reviewer spot-check of all rows, 0 mismatches). |
| RV-001-M4 | The standard is not lowered to fit the available infrastructure; the infrastructure is improved until it meets the standard. Any change to a gate, threshold, test or parameter requires (a) a separate commit, (b) approval by a person or agent other than the author of the result it governs, (c) an old-versus-new test run on a fixture set that includes every input the old gate rejected, showing the new gate accepts none of them unless the approver records why, and (d) a written justification. | For each changed gate: the change is in its own commit; the approval record names an approver who is not the result's author; the old-vs-new run log shows 0 previously rejected fixtures newly accepted (or each is listed with the approver's reason); the justification file exists. |

**Procedure.**
1. Open each report with scope and non-scope.
2. Label every statement; attach a path or command.
3. Record failures with raw output before fixing anything.
4. Disclose AI involvement and which parts no human has checked.

**Required evidence.** Labelled report; raw logs; AI-use disclosure.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Every claim in a published statement traces to a labelled item in the evidence register.

**Failure handling.** An unlabelled or overstated claim is withdrawn or relabelled within the same release; log it as a finding (RV-031).

**Recommended practice (not mandatory; not scored).** Keep a one-page 'what this does not show' in every release.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 4.


## RV-002 Roles, responsibilities and accountability
Gates (metadata): all

**Purpose.** Make who may do what explicit.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-002-M1 | Roles: author, referee 1, referee 2, reconciler, release authorizer. | VERIFICATION_SPEC.md names a holder for each of the 5 roles and no name holds both author and referee on the same claim. |
| RV-002-M2 | The author never certifies own work; referees never certify; only the release authorizer, with both parties' sign-off, may authorize a public claim (RV-035, RV-037). | No compliance row has reviewer equal to author; no report by a referee contains a certification statement; no public statement was issued without the release authorizer's and both parties' sign-offs recorded. |

**Procedure.**
1. Name each role per project in VERIFICATION_SPEC.md.
2. Record the person or model, session id and date for each role.
3. The reconciler may not be a referee on the same findings.

**Required evidence.** Role table with session ids.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Every register row names a reviewer, model and date.

**Failure handling.** A row without a named reviewer is NOT_RUN.

**Recommended practice (not mandatory; not scored).** Rotate the reconciler role between releases.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 2.


## RV-003 Independence of reviewers
Gates (metadata): CERT-04,05

**Purpose.** Prevent correlated errors.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-003-M1 | A reviewer is independent if it did not author the artifact under review and shares no session or working context with its author. Independence is a different property from blindness (RV-030), reproduction and independent derivation. | The report records the artifact's author(s), the reviewer's identity/model, and that no session or working context was shared with the author (session identifiers differ; reviewer had only the delivered package). |
| RV-003-M2 | Two runs of one model family are labelled as such. | Each report states its model family; any pair from one family is labelled as such in the register. |
| RV-003-M3 | Every review report states five separate dimensions, each Y or N with evidence: Independent; Blind (saw no prior review conclusions before its first report); Reproduced (re-executed an existing verification procedure); Independently derived (used a different mathematical or computational route); Cross-model (model family differs from the author's and from other reviewers'). | Each report contains a five-row dimension table; 'Blind = Y' is supported by the first-report timestamp and the list of documents the reviewer held, none containing another reviewer's conclusions; 'Cross-model = Y' names the families. A non-blind review remains valid as independent evidence and is labelled non-blind. |

**Procedure.**
1. Build an evidence-only package (RV-014).
2. Open a fresh session; paste only the package and the referee instructions.
3. Reviewer records what it saw and when.
4. Label the report blind or NOT BLIND.

**Required evidence.** Session id, package hash, first-report timestamp, blind flag.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Blind flag is 'yes' only with a package free of conclusions.

**Failure handling.** Leak discovered: relabel NOT BLIND, keep the report, add a fresh blind pass.

**Recommended practice (not mandatory; not scored).** Prefer reviewers from different model families.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 3.


## RV-004 Research classification and verification scope
Gates (metadata): CERT-05

**Purpose.** State exactly what can and cannot be verified.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-004-M1 | Every project declares scope classes: formalized in Lean, finite computation, imported from literature, not formalized. | Every claim row has exactly one class from {formalized, finite computation, imported, not formalized}. |
| RV-004-M2 | A result is never promoted across classes. | No row's class changed upward without new executed evidence linked in the register. |
| RV-004-M3 | Before evaluation starts, each project freezes a Scope Declaration: the statements, claims and artifacts in scope, each with its hash. Scope may be narrowed afterwards only by a signed amendment with reasons; the pre-amendment result is retained and reported. Neither party may narrow scope retrospectively to achieve a compliance figure. | A Scope Declaration file exists, dated and hashed before the first evaluation record and signed by both parties; every amendment is a separate signed file; the report shows results for the original and amended scope. |
| RV-004-M4 | Results are reported on four separate dimensions: procedural compliance (RV-033 score), mathematical coverage (declared manuscript claims formalized or otherwise verified in scope / declared claims), statement fidelity (verdicts per RV-017), and reproducibility (pinned independent replay status per RV-039). | Every status report and release/joint statement contains the four values with their definitions; no dimension is substituted for another (reviewer finds 0 instances). |

**Procedure.**
1. List claims; assign one class each (CLAIM_REGISTER.tsv).
2. Mark geometric or analytic gaps explicitly.
3. Review the classes at every release.

**Required evidence.** CLAIM_REGISTER.tsv with a class per row.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). No claim lacks a class; no row cites a class stronger than its evidence.

**Failure handling.** Reclassify downward and re-run affected gates.

**Recommended practice (not mandatory; not scored).** Review classes at every release.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 1, PROPOSED 3.


## RV-005 Acceptance and certification standards
Gates (metadata): all

**Purpose.** Define PASS and what it does not mean.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-005-M1 | Statuses: PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE (machine-readable vocabulary in status-vocabulary.json). NOT_APPLICABLE is allowed only for a requirement listed in an Applicability Declaration approved by both parties, with justification, before evaluation starts; such rows are excluded from the denominator (RV-033). | A script finds 0 status strings outside status-vocabulary.json; every NOT_APPLICABLE row is listed in the signed Applicability Declaration whose date precedes the first evaluation record; 0 NOT_APPLICABLE rows without a justification. |
| RV-005-M2 | Partial, conditional, unverified or blocked is not PASS. | No row marked PASS has a note containing partial, conditional, unverified, blocked, pending or skipped; for every such word found the row is re-labelled. |
| RV-005-M3 | No PASS propagates between gates. 'Certified', 'verified', 'complete', '100%' only per RV-005. | No gate row cites another gate's PASS as its evidence; a certification word appears only per RV-037. |
| RV-005-M4 | A requirement whose acceptance criterion requires an action to have been executed (a run, a replay, a review, a sign-off) is not satisfied by BLOCKED, NOT_RUN, a skipped test or a plan to execute it later; its status is then BLOCKED or NOT_RUN and it counts as not met. | For every row with status PASS, the evidence file shows the executed action (command, exit code, date). A script finds 0 PASS rows whose evidence is a plan, a skip marker or a BLOCKED/NOT_RUN note. |
| RV-005-M5 | A statement of certification names its scope (the frozen Scope Declaration, RV-004) and reports procedural compliance, mathematical coverage, statement fidelity and reproducibility separately; it never certifies a manuscript as a whole unless mathematical coverage of the declared manuscript claims is 100%. | Each certification sentence in the release or joint statement contains the scope identifier and the four dimension values; a reviewer finds 0 sentences that certify a manuscript without scope or that report one dimension as another. |

**Procedure.**
1. Define the mandatory list jointly before measuring.
2. Score only against the agreed list.
3. Report per project; never average projects.

**Required evidence.** Agreed mandatory-requirements file, compliance register.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). All mandatory rows PASS with linked evidence and no unresolved material finding.

**Failure handling.** Any non-PASS row blocks the claim; do not add waivers.

**Recommended practice (not mandatory; not scored).** Publish the mandatory list as a versioned file.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 2, IMPLEMENTED_TESTED 1, PARTLY 2.


# Part II Research operations


## RV-006 Research project initialization
Gates (metadata): CERT-01

**Purpose.** Start every project reproducibly.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-006-M1 | Each project starts with a frozen directory layout, VERIFICATION_SPEC.md, CLAUDE.md, GPT_REFEREE.md, registers, a pin file and a provenance log. | Identity (these are the exact approved files), integrity (they are unaltered) and validity (the claims and verification results withstand independent examination) are distinct: the checker anchors identity and integrity only, with an anchor supplied from outside the candidate (the candidate cannot choose its own trust anchor); neither implies validity. The initial commit contains the 7 template items (spec, CLAUDE.md, GPT_REFEREE.md, registers, pin file, provenance log, test runner) and the verifier's own copy of tools/check_project.py, run in strict mode, passes: it executes the tests itself with the verifier's trusted_runner.py (never trusting output printed by the project), requires the project's run_tests.py to equal the canonical runner, requires the executed-and-passed test ids to equal tests.inventory with and without -O, validates pin formats, reports each pin as DECLARED or VERIFIED, and labels the result ANCHORED (a tree digest or commit supplied independently of the project matches) or UNANCHORED (internal consistency only). Evidence for a gate counts only when ANCHORED. |
| RV-006-M2 | No verification gate, check or test may depend on constructs that Python optimization removes (assert statements, __debug__). Verification tests are run both with and without -O and must give the same result. | A script finds 0 bare assert statements or __debug__ uses in gate and check code (framework methods such as unittest self.assert* are exempt); the full test suite exits 0 both with and without -O and the two logs are retained. |

**Procedure.**
1. Copy verification-system/ from the template.
2. Fill the pin file (toolchain, library commits, candidate commit).
3. Create the first provenance entry (RV-009).
4. Run the verifier unit tests.

**Required evidence.** Initial commit hash; pin file; empty registers.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). python3 -I -S -B -O test_replay_checks.py passes on the initial commit.

**Failure handling.** Missing file: stop; no claim may be registered before the layout is complete.

**Recommended practice (not mandatory; not scored).** Use a throwaway clone to rehearse initialization.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 2.


## RV-007 Manuscript decomposition and claim registration
Gates (metadata): CERT-01,04

**Purpose.** Make every statement addressable.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-007-M1 | Every theorem, lemma, proposition, corollary, remark with a claim and example with numbers gets a row: id, text, page, class, Lean declaration (file:line) or 'none'. | Number of statements in the manuscript equals number of register rows (reviewer count, 0 difference); every row has page, class, declaration or 'none'. |

**Procedure.**
1. Extract text; record the manuscript sha256 by recomputation.
2. List statements page by page.
3. Fill the matrix columns (statement, declaration, assumptions, equivalence, dependencies, evidence, completeness, obligations).
4. Two referees fill independently; reconcile.

**Required evidence.** Manuscript digest (recomputed), CLAIM_REGISTER.tsv.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Every statement has a row; every row names a status.

**Failure handling.** Missing statement found later: add row, re-run fidelity for dependents.

**Recommended practice (not mandatory; not scored).** Extract text with two tools and diff them.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 1.


## RV-008 Definitions, assumptions and dependencies
Gates (metadata): CERT-02,05

**Purpose.** Expose what each result rests on.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-008-M1 | Every material dependency is identifiable and has a stated proof status: PROVED_IN_PINNED_LIBRARY (a theorem from the pinned library such as Mathlib, used directly, recorded by declaration name and library pin), PROVED_IN_PROJECT, or EXTERNAL_UNFORMALIZED (a literature result not proved in Lean). EXTERNAL_UNFORMALIZED results are carried as explicit theorem hypotheses or in a disclosed assumption list and listed IMPORTED; they are never concealed as established facts and never introduced as Lean axioms. | Every dependency row has source, proof status and pin; the grep of all Lean sources finds 0 axiom declarations; every EXTERNAL_UNFORMALIZED row appears as a hypothesis of each theorem that uses it or in that theorem's disclosed assumption list (reviewer confirms 0 undisclosed); every claim statement in the release lists them. |
| RV-008-M2 | Definitions that change meaning under a translation (natural subtraction, empty sets, j=0) are listed. | Each translation hazard found is recorded as a row note; the reviewer checks 0 unrecorded hazards among the statements. |

**Procedure.**
1. List definitions and their Lean counterparts.
2. List assumptions the formal statement adds or drops.
3. List each imported result with citation and whether it was read first-hand.

**Required evidence.** Assumption ledger.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Each formal statement's added or dropped assumptions are recorded.

**Failure handling.** Undeclared assumption found: FAIL CERT-04 for that row.

**Recommended practice (not mandatory; not scored).** Keep a glossary of paper symbols to Lean names.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 2.


## RV-009 Research provenance and session identification
Gates (metadata): CERT-01,06

**Purpose.** Tie every output to who, what, when.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-009-M1 | Every session produces a provenance record: model, account, date, inputs, outputs, tools, environment, what was not read. | For every file in the evidence register there is a provenance record containing model, account (or an anonymised account id), date, inputs and outputs (with hashes), tools, environment and what was not read (0 missing fields). |

**Procedure.**
1. Fill templates/SESSION-PROVENANCE.md at start and end.
2. Hash inputs and outputs.
3. Store the record beside the output.

**Required evidence.** SESSION-PROVENANCE.md per session.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). No evidence file lacks a provenance record.

**Failure handling.** Reconstruct from transcripts and mark RECONSTRUCTED.

**Recommended practice (not mandatory; not scored).** Store provenance next to the artifact, not in a separate system.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 1.


## RV-010 Repository structure and version control
Gates (metadata): CERT-01

**Purpose.** Keep history trustworthy.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-010-M1 | Provenance is never rewritten to make a gate pass. | git diff of historical entries between commits shows no change to a historical blob or commit. |
| RV-010-M2 | Superseded baselines stay in the manifest as 'historical' and are checked against git history; sealed files are never edited, only superseded. | The preflight exits 0 with the history test executed (0 skipped); the hashes of sealed files at the integrated head equal their sealed hashes (0 differences); superseded baselines are present in the manifest with role 'historical'. |
| RV-010-M3 | Contributors' commits are preserved. | git log shows each contributor commit still reachable from the integrated head. |

**Procedure.**
1. Pin candidate and historical commits in the manifest.
2. Run the preflight that checks both against history.
3. Make corrections in new commits.
4. Clone with full history for verification.

**Required evidence.** verification-manifest.json with candidate and historical entries.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Preflight passes; history test runs (not skipped).

**Failure handling.** Shallow clone: fail closed and fetch history. Mismatch: FAIL CERT-01, fix the manifest in a new commit, keep the old one.

**Recommended practice (not mandatory; not scored).** Tag baselines.

**Reference procedure maturity: IMPLEMENTED_UNTESTED.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: IMPLEMENTED_UNTESTED 3.


# Part III AI-assisted research


## RV-011 GPT operating procedures
Gates (metadata): all

**Purpose.** Use GPT as an independent referee.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-011-M1 | GPT receives GPT_REFEREE.md and an evidence-only package; reports in its own folder; cannot see the author's disk; says BLOCKED rather than guess. | The GPT report contains: model, date, package sha256, the five-dimension table (RV-003), the list of BLOCKED items, raw transcripts for every executed command; the package manifest shows it received GPT_REFEREE.md and no files outside the evidence package; the report was written to its own folder. |

**Procedure.**
1. Build the package (RV-014).
2. Paste GPT_REFEREE.md first.
3. Require raw transcripts, not summaries.
4. File the report unedited.

**Required evidence.** GPT report, transcripts, package hash.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Report states model, environment, blind flag, what it could not access.

**Failure handling.** A report with paraphrased outputs is returned for raw transcripts.

**Recommended practice (not mandatory; not scored).** Ask GPT for its own derivation before it reads yours.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 1.


## RV-012 Claude operating procedures
Gates (metadata): all

**Purpose.** Use Claude as an independent referee.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-012-M1 | Claude receives CLAUDE.md; works from primary sources; labels every statement; never pushes, merges, sends or announces. | The Claude report contains the same items as RV-011; the repository and remote logs show 0 pushes, merges, outbound messages or announcements made by the agent; 0 statements are labelled CHECKED without an environment. |

**Procedure.**
1. Retrieve and hash primary sources.
2. Run, label, report.
3. Propose fixes as tested patches.

**Required evidence.** Claude report, transcripts, patches.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). As RV-011.

**Failure handling.** As RV-011.

**Recommended practice (not mandatory; not scored).** Ask Claude to propose tests before fixes.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 1.


## RV-013 Independent model review
Gates (metadata): CERT-04,05

**Purpose.** Get a second opinion that is not a copy.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-013-M1 | Review uses different routes where possible (an independent algorithm, not a rerun) and states where the routes share an input. Where no independent computational route exists for a claim, that is recorded as NO_INDEPENDENT_ROUTE with the reason; it is not a failed verification, and the claim's class may not exceed what the alternative evidence supports. | Each independent route has a description, >=2 negative controls, >=2 mutation tests that fail as expected, and a written list of shared inputs and blind spots. Each claim without a route has a NO_INDEPENDENT_ROUTE row with reason. |
| RV-013-M2 | For a claim with NO_INDEPENDENT_ROUTE (for example a non-computational or geometric claim) at least one alternative evidence type is recorded: independent proof reading by a named reader other than the author; a counterexample search over a stated range; verification of special cases; formal inspection of the proof; or a cross-check against the primary literature. | Each NO_INDEPENDENT_ROUTE row names >=1 alternative evidence type with its artifact; the claim's evidence class in the register is not higher than that evidence supports. |

**Procedure.**
1. Pick an independent route per claim class.
2. Write negative controls and mutation tests.
3. Record shared inputs and blind spots.

**Required evidence.** Route description, controls, blind-spot list.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Controls fail when they should; blind spots listed.

**Failure handling.** No independent route available: say so; the claim stays at READ.

**Recommended practice (not mandatory; not scored).** Write the independent route before reading the other referee's.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 1, IMPLEMENTED_TESTED 1.


## RV-014 Cross-model evidence transfer
Gates (metadata): all

**Purpose.** Move evidence between models without leaking conclusions.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-014-M1 | An evidence package is built from a manifest that lists every included file with its sha256 and a category in {source, specification, fixture, environment, script, command}; prior review reports and conclusions are excluded by category, every prose file is inspected by a person other than the package builder, and the reviewer discloses what it received and whether it saw any prior conclusions. Keyword scanning may supplement but never replaces these steps. Reports are exchanged only after both are filed. | The manifest has 0 uncategorised files and 0 files in category 'report'; the inspection record names the inspector for each prose file; the reviewer's disclosure statement is present; the keyword-scan output is attached as supplementary evidence; the manifest verifies with the evidence-manifest utility. |

**Procedure.**
1. Freeze commit and hashes.
2. Build package without conclusions.
3. Fresh session per model.
4. Exchange reports after both filed.
5. Re-run, do not trust either report.

**Required evidence.** Package manifest with sha256; order-of-seeing log.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Package scan finds no conclusion text.

**Failure handling.** Leak: label NOT BLIND.

**Recommended practice (not mandatory; not scored).** Give packages a README listing commands only.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 1.


## RV-015 Context preservation and session recovery
Gates (metadata): CERT-06

**Purpose.** Survive context loss without losing facts.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-015-M1 | State that matters (pins, hashes, decisions, open findings) is written to files and project memory, not left in a session. | The project record contains pins, hashes, decisions and open findings, updated at each milestone (git log shows entries). |
| RV-015-M2 | After a context reset the next session reads the files first. | After a reset a fresh session answers a 10-question status check from the record with 0 contradictions. |

**Procedure.**
1. Write decisions and statuses to the project record at each milestone.
2. Keep a running findings ledger.
3. After a reset, re-read the record and re-verify any number it cites before reuse.

**Required evidence.** Project record, ledger, summary hash.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). A fresh session can state current status from files alone.

**Failure handling.** A number that cannot be re-derived is demoted to UNVERIFIED.

**Recommended practice (not mandatory; not scored).** Write status to files at the end of every work block.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 2.


## RV-016 Hallucination detection and unsupported claims
Gates (metadata): all

**Purpose.** Catch invented or misremembered facts.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-016-M1 | Every claim a correction depends on is re-executed by the reconciler. | For each correction, every claim it depends on has a re-execution log line with command and result. |
| RV-016-M2 | Reconstructed statements (proposition numbers, declaration names, file names) are checked against the primary text. | A random sample of >=10 reconstructed identifiers per report matches the primary text verbatim; any mismatch found is corrected in the report before acceptance, and the mismatch log is retained. |

**Procedure.**
1. Sample claims in each report.
2. Re-open the primary source; compare verbatim.
3. Record mismatches as findings.

**Required evidence.** Claim re-execution log.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). No dependency of a correction rests on an unchecked claim.

**Failure handling.** Hallucinated claim in a delivered file: correct, re-issue, log.

**Recommended practice (not mandatory; not scored).** Ask for the exact page and line for every citation.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 2.


# Part IV Mathematical verification


## RV-017 Mathematical statement auditing
Gates (metadata): CERT-04

**Purpose.** Show formal statements say what the paper says.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-017-M1 | For each formalized statement: exact Lean statement, added or dropped assumptions, equivalence verdict (EQUIVALENT / WEAKER / STRONGER / DIFFERENT), by two referees. | Each formalized statement has: elaborated Lean type, list of added/dropped assumptions, verdict from {EQUIVALENT, WEAKER, STRONGER, DIFFERENT}, by 2 referees whose verdicts match or are reconciled. |

**Procedure.**
1. Read the paper statement and the elaborated Lean type side by side.
2. Check edge cases: empty, zero, saturating subtraction, instance arguments.
3. Record verdict and file:line.

**Required evidence.** Fidelity matrix rows, elaborated #check exports.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Two independent verdicts agree or are reconciled with evidence.

**Failure handling.** DIFFERENT or STRONGER/WEAKER unexplained: FAIL CERT-04 for the row.

**Recommended practice (not mandatory; not scored).** Compare elaborated types with pp.explicit.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 1.


## RV-018 Proof construction and inspection
Gates (metadata): CERT-05

**Purpose.** Check proofs, not only outcomes.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-018-M1 | Proof steps used for a claim are inspected by a referee other than the author; a proof the author wrote with an AI agent counts as unchecked until a human or independent referee reads it. | Each in-scope proof has a recorded reader other than its author and a list of lines read; proofs without one are not counted toward CERT-05. |

**Procedure.**
1. Assign proofs to referees.
2. Referee records which lines were read.
3. Gaps become obligations.

**Required evidence.** Read-coverage list.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Every proof in scope has a reader recorded.

**Failure handling.** Unread proof stays READ-NONE and cannot support PASS.

**Recommended practice (not mandatory; not scored).** Reviewer writes a one-line summary per lemma.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 1.


## RV-019 Lean formalization standards
Gates (metadata): CERT-02,03

**Purpose.** Make formalization comparable and auditable.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-019-M1 | No sorry, admit, native_decide or custom axiom; every public declaration has a #print axioms report; statements avoid hidden assumptions; instance arguments do not stand in for finiteness. | Static scan finds 0 sorry/admit/native_decide/axiom; every public declaration has a #print axioms line; every module compiles rc=0 at the pin; each theorem's finiteness or non-emptiness assumptions are proven, not supplied as instance arguments, or are listed as assumptions. |
| RV-019-M2 | Static scans (no sorry, admit, native_decide or axiom text) are screening only. Acceptance also requires kernel compilation at the pin, inspection of the elaborated declarations (name and type) in scope, the dependency closure of each in-scope declaration, and declaration-specific #print axioms reports. | Compilation rc=0 at the pin with logs retained; the list of elaborated declarations equals the register's list (0 differences); the dependency closure of each in-scope declaration contains 0 constants that are neither project declarations, pinned-library declarations, nor listed imports; each declaration has its own axiom report within the allow-list. |

**Procedure.**
1. Static scan.
2. Compile at the pin.
3. Census of all named declarations.
4. Statement export (#check, pp.explicit).

**Required evidence.** Scan output, compile logs, census.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Scan clean; compile rc=0; census complete.

**Failure handling.** Any violation: FAIL CERT-02/03 with the offending file:line.

**Recommended practice (not mandatory; not scored).** Prefer statements without instance arguments for finiteness.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 2.


## RV-020 Axiom and dependency verification
Gates (metadata): CERT-02,03

**Purpose.** Know exactly what each theorem depends on.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-020-M1 | Exact #print axioms report per declaration from the pinned toolchain; allow-list {propext, Classical.choice, Quot.sound}; one canonical report per name; control declarations; strict parser. | compare_axiom_logs (or equivalent) prints MATCH for reports and census at the pin; 0 axioms outside the allow-list; 0 duplicate or missing names; the parser's control declaration with an extra axiom is rejected. |

**Procedure.**
1. Compile Audit files.
2. Compare to the sealed logs with the strict comparer.
3. Run the parser's negative controls.

**Required evidence.** Raw logs with hashes.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). compare_axiom_logs.py prints MATCH for reports and census; zero non-standard axioms.

**Failure handling.** Difference: FAIL; investigate environment before touching the logs.

**Recommended practice (not mandatory; not scored).** Keep control declarations with each toolchain bump.

**Reference procedure maturity: IMPLEMENTED_TESTED.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: IMPLEMENTED_TESTED 1.


## RV-021 Counterexamples and boundary conditions
Gates (metadata): CERT-04,05

**Purpose.** Test the edges.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-021-M1 | For every statement, test empty, minimal, and extreme parameters; record any convention that differs between paper and formalization. | The edge-case table includes empty, minimal and one extreme parameter for each statement; each row is consistent or has a recorded convention note. |

**Procedure.**
1. Enumerate edge parameters.
2. Brute-force small cases.
3. Record convention differences.

**Required evidence.** Edge-case table.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). All edge cases consistent or documented.

**Failure handling.** Counterexample: stop, register as FAIL, notify the author.

**Recommended practice (not mandatory; not scored).** Brute-force every small case once.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 1.


## RV-022 Computational and numerical verification
Gates (metadata): CERT-07

**Purpose.** Use computation honestly.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-022-M1 | Finite computation supports and never replaces proof. | Executed checks report 0 failures and each states its evidence class and ranges; no register row treats a finite computation as a proof of an unbounded statement. |
| RV-022-M2 | Every computational check declares its evidence class: EXACT_SYMBOLIC (exact rational/integer or symbolic arithmetic), CERTIFIED_INTERVAL (interval arithmetic with rigorous enclosure), VALIDATED_NUMERICAL (floating point with a proved or independently verified error bound), or EXPLORATORY_FLOAT (no rigorous bound). It also states its ranges, and has negative controls, mutation tests and independence from the formal artifact. | Each check lists its class; EXACT_SYMBOLIC checks contain 0 float comparisons; CERTIFIED_INTERVAL and VALIDATED_NUMERICAL checks record library, version, rounding mode and the error bound with its derivation; EXPLORATORY_FLOAT results are labelled exploratory and cited by 0 PASS rows as evidence; each negative control and mutation test fails on the wrong input (all detected). |

**Procedure.**
1. State ranges and routes.
2. Run with exact arithmetic.
3. Run negative controls and mutations.
4. Record blind spots.

**Required evidence.** Transcripts, check-name lists, ranges.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). 0 failures; controls and mutations detected.

**Failure handling.** A control that passes wrongly invalidates the run.

**Recommended practice (not mandatory; not scored).** Pin the Python/Node versions used.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 2.


# Part V Engineering and infrastructure


## RV-023 GitHub repository standards
Gates (metadata): CERT-01

**Purpose.** Keep repositories reviewable.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-023-M1 | Protected main, review before merge, signed provenance files, no force-push of evidence, no secrets, license stated. | Settings snapshot shows protected default branch and required review before merge; branch-protection or ruleset shows force-push disabled for the default branch and for tags/branches holding sealed evidence; provenance files are signed or checksum-sealed and verify (evidence-manifest utility exit 0); secret scan of the full history finds 0 hits; a license file is present. |

**Procedure.**
1. Check branch protection.
2. Check evidence directories are append-only.
3. Check no credentials in history.

**Required evidence.** Settings snapshot.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Checklist all yes.

**Failure handling.** Fix before verification continues.

**Recommended practice (not mandatory; not scored).** Use signed commits for evidence.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 1.


## RV-024 Continuous integration workflows
Gates (metadata): CERT-06,07

**Purpose.** Make verification repeatable by machine.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-024-M1 | CI runs the unit tests, the pinned replay, the independent verifier and the strict comparisons; artifacts are kept; pins are explicit; workflows are reviewed before first use. | The workflow contains the unit-test, pinned-replay, independent-verifier and strict-comparison steps; artifacts are uploaded with 'error if no files'; toolchain and third-party actions are pinned to explicit versions or commit SHAs; skipped tests and missing evidence fail the job (fail-closed); a second reviewer has reviewed it; and it has been executed at least once with logs retained. An unexecuted workflow is labelled NOT_RUN and the requirement is not met. |

**Procedure.**
1. Review the workflow.
2. Run it in a throwaway branch.
3. Archive artifacts.

**Required evidence.** Workflow file, run log, artifacts.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Green run plus artifacts match local replay.

**Failure handling.** A workflow that has never run is labelled NOT RUN.

**Recommended practice (not mandatory; not scored).** Run workflows on a clone before the real repo.

**Reference procedure maturity: PROPOSED.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PROPOSED 1.


## RV-025 Automated verification gates
Gates (metadata): CERT-03,07

**Purpose.** Make gates fail closed.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-025-M1 | Gates reject on any parse ambiguity, empty input, duplicate or missing record; a gate has tests that fail on the unmodified bad input. | For every gate, a hostile-fixture suite exists with at least one fixture for each of: parse ambiguity, empty input, duplicate record, missing record; the suite fails when the gate is replaced by an always-pass stub (mutation killed). |

**Procedure.**
1. Write the threat model.
2. Write hostile fixtures.
3. Run mutation checks on the gate.

**Required evidence.** Gate tests, mutation results.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Hostile fixtures rejected; mutants killed.

**Failure handling.** Surviving mutant: add test or document why.

**Recommended practice (not mandatory; not scored).** Keep gates under 200 lines.

**Reference procedure maturity: IMPLEMENTED_TESTED.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: IMPLEMENTED_TESTED 1.


## RV-026 Adversarial testing
Gates (metadata): all

**Purpose.** Break your own checks.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-026-M1 | Before accepting a gate: write the threat model; build malformed inputs at each grammar boundary; run mutation checks; record every surviving mutant. A surviving mutant that exposes a material verification failure (a wrong input the gate would accept) blocks acceptance until killed by a new test; a mutant that is equivalent or demonstrably out of scope may be accepted only with a documented approval by someone other than the gate's author. | A threat model file exists per gate; every grammar boundary has >=1 malformed fixture; each surviving mutant is classified material / equivalent / out-of-scope; 0 material mutants survive at acceptance; each equivalent or out-of-scope mutant has a reasoned approval by an independent approver. |

**Procedure.**
1. Enumerate boundaries.
2. Build malformed inputs.
3. Mutate the gate.
4. Record survivors.

**Required evidence.** Fixtures, mutation log.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). No survivor without a recorded reason.

**Failure handling.** Survivor with no reason: gate stays FAIL.

**Recommended practice (not mandatory; not scored).** Fuzz the parser with generated near-miss lines.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 1.


## RV-027 Failure recovery and regression testing
Gates (metadata): CERT-07

**Purpose.** Learn from failures.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-027-M1 | Every fixed defect gets a regression test that fails on the unmodified code; failures are kept as records. | For each defect, the regression test fails on the pre-fix commit and passes on the fix commit (both logs retained). |

**Procedure.**
1. Reproduce on the unmodified code.
2. Add the test.
3. Fix.
4. Re-run all gates affected.

**Required evidence.** Failing-before/passing-after logs.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Test fails before, passes after.

**Failure handling.** Cannot reproduce: record as UNREPRODUCED.

**Recommended practice (not mandatory; not scored).** Name tests after the finding id.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 1.


## RV-028 Pull requests and upstream contributions
Gates (metadata): CERT-01

**Purpose.** Contribute without taking over.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-028-M1 | Preserve the contributor's commits; corrections in separate commits; defects separate from hardening; each correction has a regression test failing on the unmodified code; patches replay with git am on a clean copy; nothing is merged or pushed by a referee. | git am of the series on a clean copy of the contributor's head succeeds; all tests in the series pass; the contributor's commits remain unmodified; separate commits exist for defects and hardening; the remote logs show 0 pushes or merges by the referee. |

**Procedure.**
1. Clone the contributor's head.
2. Apply the series on a scratch branch.
3. Run all tests.
4. Hand over patches and commands.

**Required evidence.** Patch series, replay log, test output.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Series applies cleanly; tests pass; list of not-verified items present.

**Failure handling.** Patch fails to apply: regenerate from the contributor's current head.

**Recommended practice (not mandatory; not scored).** Open the PR as draft first.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 1.


# Part VI Independent verification


## RV-029 Double-referee methodology
Gates (metadata): CERT-04,05,07

**Purpose.** Two passes before reconciliation.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-029-M1 | Freeze; identical packages; independent reviewers; originals preserved; reconcile against primary evidence; fix demonstrated defects; repeat affected gates; record compliance. | Two original reports are retained unmodified before the reconciliation ledger is created (timestamps and hashes); the freeze record gives the commit and artifact hashes; the package hashes given to the reviewers are identical; the ledger records each reconciliation against primary evidence; each affected gate has a dated re-run record; the compliance register is updated. |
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

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). All mandatory rows PASS and no open material finding.

**Failure handling.** Open finding: loop to step 5.

**Recommended practice (not mandatory; not scored).** Use different effort settings across passes.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 2.


## RV-030 Blind review procedures
Gates (metadata): CERT-04

**Purpose.** Keep the second review clean.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-030-M1 | The reviewer gets only the frozen artifact, specification and evidence package; reports live in a distinct folder; leaks are recorded and the report labelled NOT BLIND. | The blind-review package meets the RV-014 package acceptance (manifest, inspection, disclosure); the report has a blind flag and the reviewer's disclosure; any leak is recorded and the report labelled NOT BLIND. |
| RV-030-M2 | Reviewer contamination channels are controlled and disclosed: persistent memory, project or account-level instructions, prior conversation context, shared repositories and files outside the package. A fresh session alone does not establish blindness. | The report lists, for the reviewer's session, whether memory, project instructions and prior context were enabled/empty, and the files accessible; any channel that could carry a prior conclusion is recorded as a possible leak. |

**Procedure.**
1. Strip conclusions from the package.
2. Scan for author claims.
3. Run in a fresh session.
4. Record leaks.

**Required evidence.** Package scan, session record.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Scan clean.

**Failure handling.** Leak: relabel and schedule a new blind pass.

**Recommended practice (not mandatory; not scored).** Use distinct output folders per reviewer.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 1, PARTLY 1.


## RV-031 Findings reconciliation
Gates (metadata): all

**Purpose.** Turn two reports into one ledger.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-031-M1 | Each finding: id, severity (defect/hardening/style), file:line, reproduction command, expected vs observed, fix, regression test, verification status. | Every finding row has all 8 fields; each defect row has demonstrable evidence in the form of an executed reproduction command and output, a counterexample, a derivation of an invalid implication or missing hypothesis, or a quoted mismatch between the manuscript statement and the formal statement. |
| RV-031-M2 | Defects need demonstrable evidence (an executed reproduction, a counterexample, an invalid-implication or missing-hypothesis derivation, or a documented statement mismatch); preferences go to the owner. | Each defect row cites its evidence type and artifact; preference items are listed apart and carry an owner decision before they are applied. |

**Procedure.**
1. Merge reports.
2. Re-execute each defect.
3. Classify.
4. Decide per row with the owner.

**Required evidence.** FINDINGS-LEDGER.md.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Every row decided; every defect reproduced.

**Failure handling.** Unreproducible: mark UNREPRODUCED and do not fix.

**Recommended practice (not mandatory; not scored).** Number findings per source.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 1, PARTLY 1.


## RV-032 Corrective action and re-verification
Gates (metadata): all

**Purpose.** Close findings properly.

**Mandatory requirements:**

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

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Re-run PASS for every affected gate.

**Failure handling.** A fix that breaks another gate is reverted; both logs kept.

**Recommended practice (not mandatory; not scored).** Re-run the full suite, not only affected tests.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 2.


## RV-033 Compliance measurement
Gates (metadata): all

**Purpose.** Measure honestly.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-033-M1 | COMPLIANCE.tsv has exactly one row per mandatory requirement per project. A requirement's gate associations are metadata columns, not additional scoring rows. | For each project the number of scoring rows equals the number of mandatory requirement IDs, each ID appears once (script check); gates appear only in a metadata column. |
| RV-033-M2 | Compliance C = P/(P+F+B+R) x 100%, where P, F, B, R are the numbers of applicable requirements with status PASS, FAIL, BLOCKED, NOT_RUN. NOT_APPLICABLE rows approved under RV-005-M1 are excluded. If the denominator is 0, C is UNDEFINED, never 100%. C is computed per project, never averaged, and reported only after the mandatory list is jointly agreed. | The score is produced by compliance_calc.py (or an equivalent that passes its test suite) from the register, the agreed mandatory list and the Applicability Declaration, run with --evidence-root so that every PASS row's evidence file exists inside the root and matches its sha256; every NOT_APPLICABLE row has a declaration with a justification, an approval date before the evaluation start and two approval files whose sha256 match; no score is published before the mandatory list is marked AGREED by both parties (the tool reports PROVISIONAL until then); an empty applicable set yields UNDEFINED; a missing, duplicate or unknown register row, a bad status word, or unverifiable evidence yields INVALID. |
| RV-033-M3 | Euler and the other project's records are kept in separate files. | Each project has its own register file; the combined score is never computed. |
| RV-033-M4 | Release-review inputs additionally require C = 100% over the applicable set, a frozen Scope Declaration, and no unresolved material finding (any open finding with a demonstrable effect on a claim, gate or evidence in scope). Tools never declare certification. | compliance_calc.py reports inputs_for_release_review = true only with C = 100%, evidence verified under --evidence-root, a Scope Declaration dated strictly before the evaluation start with at least one statement, and a valid findings ledger (exact schema) with 0 unresolved material findings; it always reports declares_certification = false. Omitting the scope or ledger, or an unreadable one, gives inputs_for_release_review = false (never a default of zero findings). The tool never declares certification: a human release decision (RV-035, RV-037, RV-040) follows independent verification. |

**Procedure.**
1. Agree the list.
2. Fill rows.
3. Report per project.

**Required evidence.** Separate compliance files per project.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Count computed by script from the files.

**Failure handling.** Disagreement on a row: it is NOT PASS until resolved.

**Recommended practice (not mandatory; not scored).** Report counts, not percentages, until the list is agreed.

**Reference procedure maturity: IMPLEMENTED_UNTESTED.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: IMPLEMENTED_TESTED 3, IMPLEMENTED_UNTESTED 1.


## RV-034 Reciprocal research verification
Gates (metadata): all

**Purpose.** Mutual verification, not mutual endorsement.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-034-M1 | Both projects pass the same agreed mandatory list independently. | Both parties' signatures on the same mandatory list file; each project has its own register. |
| RV-034-M2 | Neither announces completion until both are at 100%. | No statement of reciprocal verification exists while either project's applicable set has a non-PASS row, an unresolved material finding, or lacks a frozen scope. |
| RV-034-M3 | Each side may audit the other; trust comes from verification. | Each side has received the other's evidence-only package and filed its own report. |
| RV-034-M4 | A reciprocal verification statement gives each project's scope identifier and four dimension values separately; one project's results never offset the other's. | The statement table shows, per project, scope id, compliance C, coverage, fidelity and reproducibility; 0 combined or averaged figures. |

**Procedure.**
1. Agree the mandatory list.
2. Exchange evidence-only packages.
3. Audit each other.
4. Reconcile.
5. Joint statement (RV-040) only when both 100%.

**Required evidence.** Agreed list, both registers, both ledgers.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Both registers all PASS.

**Failure handling.** One side below 100%: no joint statement.

**Recommended practice (not mandatory; not scored).** Schedule a joint review of the list.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 4.


# Part VII Publication and preservation


## RV-035 Manuscript release authorization
Gates (metadata): CERT-08

**Purpose.** Release only what is verified and authorized.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-035-M1 | A manuscript or deposit is released only with the release authorizer's sign-off, a frozen hash, a rights audit, and a statement of scope. | The release checklist is complete (all items yes), includes the manuscript hash, rights audit and scope statement, and carries the authorizer's recorded sign-off. |

**Procedure.**
1. Run the checklist.
2. Hash the deliverable.
3. Record sign-off.

**Required evidence.** Checklist, hash, sign-off.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). All checklist items yes.

**Failure handling.** Missing item: release blocked.

**Recommended practice (not mandatory; not scored).** Use a rights audit template.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 1.


## RV-036 Zenodo deposits and archival standards
Gates (metadata): CERT-08

**Purpose.** Archive reproducibly.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-036-M1 | Deposit metadata, files, hashes and related identifiers are verified against the live record after publication; a new version is made for file changes; the concept and version identifiers are recorded. | After publication, the live record's file list and sha256 equal the prepared list (0 differences) and metadata equals the prepared metadata; for a file change a new version exists; the concept and version identifiers are recorded in the register. |

**Procedure.**
1. Prepare metadata and file list with sha256.
2. After publishing, compare live record to the list.
3. Fix by new version.

**Required evidence.** Record URL, file hashes, metadata snapshot.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Live record equals the list.

**Failure handling.** Mismatch: new version; keep the old record.

**Recommended practice (not mandatory; not scored).** Keep a concept DOI and version DOIs table.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 1.


## RV-037 Public claims and announcements
Gates (metadata): all

**Purpose.** Control what is said in public.

**Mandatory requirements:**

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

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Every claim traces to a PASS row or a labelled limitation.

**Failure handling.** Overstated public claim: correct publicly and log.

**Recommended practice (not mandatory; not scored).** Ask for a second reader on public text.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 2.


## RV-038 Corrections, withdrawals and addenda
Gates (metadata): CERT-08

**Purpose.** Fix the public record.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-038-M1 | Errors in released material are corrected by a dated addendum or new version; the original stays reachable; the reason is stated. | The addendum or new version is dated, states the reason, and links to the original, which remains retrievable. |

**Procedure.**
1. Identify the error.
2. Write the addendum.
3. Update registers.

**Required evidence.** Addendum, updated register.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Original and addendum both reachable.

**Failure handling.** Cannot retract: add a notice.

**Recommended practice (not mandatory; not scored).** Keep an errata page.

**Reference procedure maturity: CHECKLIST.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 1.


## RV-039 Long-term reproducibility
Gates (metadata): CERT-06,08

**Purpose.** Keep it re-runnable.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-039-M1 | Pins, environment manifests, containers or lock files, and evidence hashes are archived with the deposit; replay instructions are tested on a clean machine at least once per release. | The archive contains pins, environment manifest and hashes, and a clean-host replay log exists, dated within the release cycle, with exit status 0. If the replay could not be run, the requirement is BLOCKED (not met) and the release is not authorized. |

**Procedure.**
1. Archive pins and hashes.
2. Test replay on a clean host.
3. Record host and date.

**Required evidence.** Environment manifest, replay log.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Replay on a clean host passes (exit status 0). If the environment is unavailable the chapter is BLOCKED and NOT met; the release is not authorized.

**Failure handling.** Environment unavailable: record BLOCKED, never infer; the requirement stays unmet and no release or certification follows.

**Recommended practice (not mandatory; not scored).** Archive container or lock files.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: PARTLY 1.


## RV-040 Joint verification statements
Gates (metadata): all

**Purpose.** Say exactly what was jointly verified.

**Mandatory requirements:**

| ID | Requirement | Objective acceptance criterion |
|---|---|---|
| RV-040-M1 | The statement lists manuscripts and commit hashes, reviewers, models and sessions, evidence, scope and limitations, and is reviewed by both parties before publication. | The statement contains: manuscripts and commit hashes, reviewers, models, sessions, evidence list, scope identifiers, the four dimension values per project, limitations, and both parties' signed review. |
| RV-040-M2 | It is issued only when both projects meet 100% of the agreed mandatory list and the release authorizer has recorded the release decision with both parties' sign-off. | The statement is issued only when, for both projects, compliance_calc.py reports inputs_for_release_review = true with evidence verified AND a recorded release decision by the release authorizer with both parties' sign-off exists; the tool's output alone never authorizes the statement. |

**Procedure.**
1. Compile from registers.
2. Both parties review.
3. Publish with hashes.

**Required evidence.** Signed statement, registers.

**Chapter-level acceptance.** All requirements above met (BLOCKED, NOT_RUN or skipped never counts as met). Both registers all PASS; both sign.

**Failure handling.** Any non-PASS row: no statement.

**Recommended practice (not mandatory; not scored).** Publish evidence hashes with the statement.

**Reference procedure maturity: PARTLY.** (v0.4, per-requirement basis in MATURITY-REASSESSMENT-v0.4.tsv) Requirements: CHECKLIST 1, PARTLY 1.


# Automation backlog (what does not yet run by machine; v0.4 reassessment)
| Chapter | Title | Maturity | Requirements by label |
|---|---|---|---|
| 1 | Research integrity and ethical standards | CHECKLIST | CHECKLIST 4 |
| 2 | Roles, responsibilities and accountability | CHECKLIST | CHECKLIST 2 |
| 3 | Independence of reviewers | CHECKLIST | CHECKLIST 3 |
| 4 | Research classification and verification scope | PARTLY | PARTLY 1, PROPOSED 3 |
| 5 | Acceptance and certification standards | PARTLY | CHECKLIST 2, IMPLEMENTED_TESTED 1, PARTLY 2 |
| 6 | Research project initialization | PARTLY | PARTLY 2 |
| 7 | Manuscript decomposition and claim registration | PARTLY | PARTLY 1 |
| 8 | Definitions, assumptions and dependencies | CHECKLIST | CHECKLIST 2 |
| 9 | Research provenance and session identification | PARTLY | PARTLY 1 |
| 10 | Repository structure and version control | IMPLEMENTED_UNTESTED | IMPLEMENTED_UNTESTED 3 |
| 11 | GPT operating procedures | CHECKLIST | CHECKLIST 1 |
| 12 | Claude operating procedures | CHECKLIST | CHECKLIST 1 |
| 13 | Independent model review | PARTLY | CHECKLIST 1, IMPLEMENTED_TESTED 1 |
| 14 | Cross-model evidence transfer | PARTLY | PARTLY 1 |
| 15 | Context preservation and session recovery | CHECKLIST | CHECKLIST 2 |
| 16 | Hallucination detection and unsupported claims | CHECKLIST | CHECKLIST 2 |
| 17 | Mathematical statement auditing | PARTLY | PARTLY 1 |
| 18 | Proof construction and inspection | CHECKLIST | CHECKLIST 1 |
| 19 | Lean formalization standards | PARTLY | PARTLY 2 |
| 20 | Axiom and dependency verification | IMPLEMENTED_TESTED | IMPLEMENTED_TESTED 1 |
| 21 | Counterexamples and boundary conditions | PARTLY | PARTLY 1 |
| 22 | Computational and numerical verification | PARTLY | PARTLY 2 |
| 23 | GitHub repository standards | CHECKLIST | CHECKLIST 1 |
| 24 | Continuous integration workflows | PROPOSED | PROPOSED 1 |
| 25 | Automated verification gates | IMPLEMENTED_TESTED | IMPLEMENTED_TESTED 1 |
| 26 | Adversarial testing | PARTLY | PARTLY 1 |
| 27 | Failure recovery and regression testing | PARTLY | PARTLY 1 |
| 28 | Pull requests and upstream contributions | PARTLY | PARTLY 1 |
| 29 | Double-referee methodology | CHECKLIST | CHECKLIST 2 |
| 30 | Blind review procedures | PARTLY | CHECKLIST 1, PARTLY 1 |
| 31 | Findings reconciliation | PARTLY | CHECKLIST 1, PARTLY 1 |
| 32 | Corrective action and re-verification | PARTLY | PARTLY 2 |
| 33 | Compliance measurement | IMPLEMENTED_UNTESTED | IMPLEMENTED_TESTED 3, IMPLEMENTED_UNTESTED 1 |
| 34 | Reciprocal research verification | CHECKLIST | CHECKLIST 4 |
| 35 | Manuscript release authorization | CHECKLIST | CHECKLIST 1 |
| 36 | Zenodo deposits and archival standards | CHECKLIST | CHECKLIST 1 |
| 37 | Public claims and announcements | CHECKLIST | CHECKLIST 2 |
| 38 | Corrections, withdrawals and addenda | CHECKLIST | CHECKLIST 1 |
| 39 | Long-term reproducibility | PARTLY | PARTLY 1 |
| 40 | Joint verification statements | PARTLY | CHECKLIST 1, PARTLY 1 |

Backlog items still not built: B-1 claim-register validator; B-3 conclusion-text and label scanner; B-4 citation and declaration-name checker; B-5 Zenodo live-record comparer. Built: compliance calculator (v0.4 hardened), evidence manifest (v0.4 hardened), project checker with content-addressed pin, gate-code scanner, vocabulary consistency test, training-scale strict axiom parser. A backlog item is never IMPLEMENTED.

# Appendices

## Appendix A. Case study: PR #42 (TOTOGT/DM3-lab), the first operational case
Contribution: Dan Hawkley's hardening of the R10 axiom-report gate (head 35f0f827, base 46c6cae). Process followed: provenance record; two blind Claude referee passes (A: formal integrity, B: software/adversarial); consolidated ledger; corrective patch in two commits; GPT pass (not blind) that found three further boundary cases; Claude re-reproduced them. Findings: F-1 axiom-free report accepted only as last line (false FAIL); F-2 `axioms` mode vacuous PASS with no names; F-3 CRLF regression on direct call; F-4 test gaps; GPT-01/02 near-miss lines ignored; GPT-03 axioms mode ignores error text (workflow calls only final/verify). Lessons: (1) in this case the GPT pass found three boundary cases the two Claude passes had not; one case is not evidence about model families in general; (2) shipping only hashes blocked replay; (3) "15 adversarial cases" was 13 adversarial and 2 controls; (4) claims like "VPS confirmed" are recorded as reported until reproduced; (5) tests that are not wired into CI do not gate anything.
Threat model used: input is compiler stdout+stderr after source-pin preflight; Lean prints one space; hostile-log model = extra text in the log; guarantee = parser guarantee, not mathematical correctness.
Full record: ../FINDINGS-LEDGER.md, ../PROVENANCE.md.

## Appendix B. Master instructions (short; to be placed in the repository as CLAUDE.md and GPT_REFEREE.md)
Claude (executor/repairer): work only in the repository and the evidence folder; label every claim CHECKED/READ/INFERRED/UNVERIFIED; never state that Lean compiled without a `#print axioms` report; do not modify mathematical statements; correct only demonstrated defects, one commit per class; write a failing test first; no push, merge, deployment or CI run without the owner's authorization; report what was not verified.
GPT (independent referee): receive the frozen evidence package only; file the first report before reading any Claude report; re-execute rather than trust; state "blind" or "not blind"; define the threat model before proposing corrections; distinguish parser compliance from mathematical correctness; list reproduction commands.

## Appendix C. Templates
templates/COMPLIANCE.tsv, templates/REFEREE-REPORT.md, templates/SESSION-PROVENANCE.md, ci/gate-tests.yml (proposed workflow, NOT RUN).

## Appendix D. Case study 2: RLT-LG-001 (thinkthoughts/rlt), the first reciprocal mathematical verification (DRAFT, in progress)

Purpose: show the procedure on the other party's work, with the same rules that bind Euler. Status of the case: provisional, see LG-AUDIT-v0.3.md. Reported versus independently executed results are distinguished in Appendix F. Chapters illustrated: RV-003 (independence), RV-005 (completion language), RV-014 (cross-model transfer), RV-020 (axiom and dependency verification), RV-026 (adversarial testing), RV-029/030 (double verification, blind review), RV-031 (reconciliation), RV-034 (reciprocity).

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
- v0.3 adopts no policy; all 74 requirements are PROPOSED.

## Appendix F. Case-study results: evidence class
| Result | Class | Note |
|---|---|---|
| LG: 149/149 public and 373/373 census axiom records reproduced | EXECUTED_NONPINNED (Lean v4.32.0, not the author's pin) | supporting only; pinned replay BLOCKED |
| LG: author's pinned-toolchain results | REPORTED_NOT_VERIFIED | not reproduced at the pin |
| LG: independent Demazure-route verifier, 1,230 + 469 checks, 0 failures; 18 tests | EXECUTED by dm3-lab (cloud copy) | finite evidence; shares the paper's input (G1); m<=4 |
| LG: patch series, 21 + 4 tests | EXECUTED by dm3-lab (cloud copy) | the history test (1 of 21) skipped there; not executed by Dan or by the project owner |
| LG: author's 16-test suite 14/16 on the published tree | EXECUTED by dm3-lab (v0.2 audit) | pin inconsistency 8be1a3d vs 176e91e |
| PR #42 audit (two Claude passes, one GPT pass) | EXECUTED; GPT pass not blind | reports retained |
| Euler: premature 'certified' language in the 411-page book | READ | corrected by the Verification Addendum |
| Quick Start expected outputs | EXECUTED when marked CAPTURED; otherwise ILLUSTRATIVE | see DM3-RV-002 |

## Appendix G. Maturity re-assessment (MAN-13), v0.4
v0.2 declared AUTOMATED 13, PARTLY 9, CHECKLIST 18 chapters. v0.3 declared per chapter: CHECKLIST 20, IMPLEMENTED_TESTED 11, PARTLY 7, PROPOSED 2. v0.4 re-assessed **every one of the 74 requirements** against its actual enforcement mechanism under the rule in Definitions (maturity labels) and found the v0.3 labels over-stated. Per-requirement result: CHECKLIST 36, IMPLEMENTED_TESTED 7, IMPLEMENTED_UNTESTED 4, PARTLY 23, PROPOSED 4. Per-chapter result: CHECKLIST 16, IMPLEMENTED_TESTED 2, IMPLEMENTED_UNTESTED 2, PARTLY 19, PROPOSED 1. Basis (mechanism, enforced clauses, human residual, test reference, evidence status) for each requirement: MATURITY-REASSESSMENT-v0.4.tsv. Evidence status AUTHOR_EXECUTED_IN_ARCHIVE means the author ran the tests from this archive; REPORTED_NOT_VERIFIED means author-reported results for components not runnable from this archive (the LG patch series); NOT_RUN means never executed. None of this is independent verification.

## Appendix H. Clause audit of the 63 v0.2 criteria (MAN-14)
(Unchanged in v0.4. GPT's verdict on MAN-14 and the v0.4 re-assessment of the 74 requirements are recorded in V04-FINDINGS-LEDGER.md.)
The author re-read every requirement against its criterion. 11 criteria were incomplete and are completed (kind STRENGTHENED/MODIFIED with finding MAN-14); the remaining criteria were judged to test every clause. This is the author's audit: it needs an independent audit before the requirement set is agreed. RV-023-M1 had six clauses (protected main, review before merge, signed provenance files, no force-push of evidence, no secrets, license) and its criterion tested four; now all six.
