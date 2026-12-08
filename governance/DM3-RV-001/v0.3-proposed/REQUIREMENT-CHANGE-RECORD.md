# Requirement-by-requirement change record: DM3-RV-001 v0.2 -> v0.3
IDs are preserved. No mandatory requirement is removed. Two relaxations (RV-008-M1, RV-022-M2) are listed with what replaces the protection they gave.

### RV-001-M1 - MODIFIED  [findings: MAN-14]
- v0.2 requirement: Every claim is labelled CHECKED, READ, IMPORTED, INFERRED or UNVERIFIED (RV-016).
- v0.2 criterion: A script or reviewer finds 0 claim sentences without a label and a path or command in the report.
- v0.3 requirement: Every claim is labelled CHECKED, READ, IMPORTED, INFERRED or UNVERIFIED (RV-016).
- v0.3 criterion: A script or reviewer finds 0 claim sentences without a label from {CHECKED, READ, IMPORTED, INFERRED, UNVERIFIED} and without a path or command in the report.

### RV-001-M2 - UNCHANGED
No change.

### RV-001-M3 - UNCHANGED
No change.

### RV-001-M4 - STRENGTHENED  [findings: MAN-04]
- v0.2 requirement: The standard is not lowered to fit the available infrastructure; the infrastructure is improved until it meets the standard.
- v0.2 criterion: No gate threshold, test or parameter was changed in the same commit as the result it governs; changes to checks are in separate commits.
- v0.3 requirement: The standard is not lowered to fit the available infrastructure; the infrastructure is improved until it meets the standard. Any change to a gate, threshold, test or parameter requires (a) a separate commit, (b) approval by a person or agent other than the author of the result it governs, (c) an old-versus-new test run on a fixture set that includes every input the old gate rejected, showing the new gate accepts none of them unless the approver records why, and (d) a written justification.
- v0.3 criterion: For each changed gate: the change is in its own commit; the approval record names an approver who is not the result's author; the old-vs-new run log shows 0 previously rejected fixtures newly accepted (or each is listed with the approver's reason); the justification file exists.

### RV-002-M1 - UNCHANGED
No change.

### RV-002-M2 - STRENGTHENED  [findings: MAN-14]
- v0.2 requirement: The author never certifies own work; referees never certify; only the release authorizer, with both parties' sign-off, may authorize a public claim (RV-035, RV-037).
- v0.2 criterion: No compliance row has reviewer equal to author; no public statement was issued without both sign-offs recorded.
- v0.3 requirement: The author never certifies own work; referees never certify; only the release authorizer, with both parties' sign-off, may authorize a public claim (RV-035, RV-037).
- v0.3 criterion: No compliance row has reviewer equal to author; no report by a referee contains a certification statement; no public statement was issued without the release authorizer's and both parties' sign-offs recorded.

### RV-003-M1 - MODIFIED  [findings: MAN-02]
- v0.2 requirement: A reviewer is independent only if it saw no other reviewer's conclusions before its first report and shares no session with the author.
- v0.2 criterion: The report records the first-report timestamp and the list of documents the reviewer had; none contains another reviewer's conclusions.
- v0.3 requirement: A reviewer is independent if it did not author the artifact under review and shares no session or working context with its author. Independence is a different property from blindness (RV-030), reproduction and independent derivation.
- v0.3 criterion: The report records the artifact's author(s), the reviewer's identity/model, and that no session or working context was shared with the author (session identifiers differ; reviewer had only the delivered package).
- note: v0.2 defined independence partly as not having seen other reviewers' conclusions; that property is now RV-003-M3/RV-030.

### RV-003-M2 - UNCHANGED  [findings: MAN-02]
No change.

### RV-003-M3 - ADDED  [findings: MAN-02]
- v0.3 requirement: Every review report states five separate dimensions, each Y or N with evidence: Independent; Blind (saw no prior review conclusions before its first report); Reproduced (re-executed an existing verification procedure); Independently derived (used a different mathematical or computational route); Cross-model (model family differs from the author's and from other reviewers').
- v0.3 criterion: Each report contains a five-row dimension table; 'Blind = Y' is supported by the first-report timestamp and the list of documents the reviewer held, none containing another reviewer's conclusions; 'Cross-model = Y' names the families. A non-blind review remains valid as independent evidence and is labelled non-blind.
- note: v0.2 RV-003-M1 criterion moved here

### RV-004-M1 - UNCHANGED
No change.

### RV-004-M2 - UNCHANGED
No change.

### RV-004-M3 - ADDED  [findings: MAN-12]
- v0.3 requirement: Before evaluation starts, each project freezes a Scope Declaration: the statements, claims and artifacts in scope, each with its hash. Scope may be narrowed afterwards only by a signed amendment with reasons; the pre-amendment result is retained and reported. Neither party may narrow scope retrospectively to achieve a compliance figure.
- v0.3 criterion: A Scope Declaration file exists, dated and hashed before the first evaluation record and signed by both parties; every amendment is a separate signed file; the report shows results for the original and amended scope.

### RV-004-M4 - ADDED  [findings: MAN-12]
- v0.3 requirement: Results are reported on four separate dimensions: procedural compliance (RV-033 score), mathematical coverage (declared manuscript claims formalized or otherwise verified in scope / declared claims), statement fidelity (verdicts per RV-017), and reproducibility (pinned independent replay status per RV-039).
- v0.3 criterion: Every status report and release/joint statement contains the four values with their definitions; no dimension is substituted for another (reviewer finds 0 instances).

### RV-005-M1 - STRENGTHENED  [findings: MAN-01]
- v0.2 requirement: Statuses: PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE(with justification).
- v0.2 criterion: All 5 status words are used only from this set; a script finds 0 other status strings in the registers.
- v0.3 requirement: Statuses: PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE (machine-readable vocabulary in status-vocabulary.json). NOT_APPLICABLE is allowed only for a requirement listed in an Applicability Declaration approved by both parties, with justification, before evaluation starts; such rows are excluded from the denominator (RV-033).
- v0.3 criterion: A script finds 0 status strings outside status-vocabulary.json; every NOT_APPLICABLE row is listed in the signed Applicability Declaration whose date precedes the first evaluation record; 0 NOT_APPLICABLE rows without a justification.

### RV-005-M2 - MODIFIED  [findings: MAN-11]
- v0.2 requirement: Partial, conditional, unverified or blocked is not PASS.
- v0.2 criterion: No row marked PASS has a note containing partial, conditional, unverified, blocked or pending.
- v0.3 requirement: Partial, conditional, unverified or blocked is not PASS.
- v0.3 criterion: No row marked PASS has a note containing partial, conditional, unverified, blocked, pending or skipped; for every such word found the row is re-labelled.

### RV-005-M3 - UNCHANGED
No change.

### RV-005-M4 - ADDED  [findings: MAN-11]
- v0.3 requirement: A requirement whose acceptance criterion requires an action to have been executed (a run, a replay, a review, a sign-off) is not satisfied by BLOCKED, NOT_RUN, a skipped test or a plan to execute it later; its status is then BLOCKED or NOT_RUN and it counts as not met.
- v0.3 criterion: For every row with status PASS, the evidence file shows the executed action (command, exit code, date). A script finds 0 PASS rows whose evidence is a plan, a skip marker or a BLOCKED/NOT_RUN note.

### RV-005-M5 - ADDED  [findings: MAN-12]
- v0.3 requirement: A statement of certification names its scope (the frozen Scope Declaration, RV-004) and reports procedural compliance, mathematical coverage, statement fidelity and reproducibility separately; it never certifies a manuscript as a whole unless mathematical coverage of the declared manuscript claims is 100%.
- v0.3 criterion: Each certification sentence in the release or joint statement contains the scope identifier and the four dimension values; a reviewer finds 0 sentences that certify a manuscript without scope or that report one dimension as another.

### RV-006-M1 - UNCHANGED
No change.

### RV-006-M2 - ADDED  [findings: MAN-05, QS-03]
- v0.3 requirement: No verification gate, check or test may depend on constructs that Python optimization removes (assert statements, __debug__). Verification tests are run both with and without -O and must give the same result.
- v0.3 criterion: A script finds 0 bare assert statements or __debug__ uses in gate and check code (framework methods such as unittest self.assert* are exempt); the full test suite exits 0 both with and without -O and the two logs are retained.
- note: Audit of lg-001: 0 bare asserts; tests pass with and without -O (executed by dm3-lab in the cloud copy, 2026-12-08).

### RV-007-M1 - UNCHANGED
No change.

### RV-008-M1 - RELAXED+DISCLOSED  [findings: MAN-03]
- v0.2 requirement: Imported results are explicit hypotheses of the theorem, listed as IMPORTED; never Lean axioms.
- v0.2 criterion: Every imported result appears as a theorem hypothesis (grep finds 0 Lean axiom declarations) and as an IMPORTED row.
- v0.3 requirement: Every material dependency is identifiable and has a stated proof status: PROVED_IN_PINNED_LIBRARY (a theorem from the pinned library such as Mathlib, used directly, recorded by declaration name and library pin), PROVED_IN_PROJECT, or EXTERNAL_UNFORMALIZED (a literature result not proved in Lean). EXTERNAL_UNFORMALIZED results are carried as explicit theorem hypotheses or in a disclosed assumption list and listed IMPORTED; they are never concealed as established facts and never introduced as Lean axioms.
- v0.3 criterion: Every dependency row has source, proof status and pin; the grep of all Lean sources finds 0 axiom declarations; every EXTERNAL_UNFORMALIZED row appears as a hypothesis of each theorem that uses it or in that theorem's disclosed assumption list (reviewer confirms 0 undisclosed); every claim statement in the release lists them.
- note: v0.2 required every imported result to be a theorem hypothesis. Directly invoking a proved library theorem is now permitted; the protection against concealed or axiomatized assumptions is kept and made checkable.

### RV-008-M2 - UNCHANGED
No change.

### RV-009-M1 - STRENGTHENED  [findings: MAN-14]
- v0.2 requirement: Every session produces a provenance record: model, account, date, inputs, outputs, tools, environment, what was not read.
- v0.2 criterion: For every file in the evidence register there is a provenance record with model, date, inputs and outputs hashes (0 missing).
- v0.3 requirement: Every session produces a provenance record: model, account, date, inputs, outputs, tools, environment, what was not read.
- v0.3 criterion: For every file in the evidence register there is a provenance record containing model, account (or an anonymised account id), date, inputs and outputs (with hashes), tools, environment and what was not read (0 missing fields).

### RV-010-M1 - UNCHANGED
No change.

### RV-010-M2 - STRENGTHENED  [findings: MAN-14]
- v0.2 requirement: Superseded baselines stay in the manifest as 'historical' and are checked against git history; sealed files are never edited, only superseded.
- v0.2 criterion: The preflight exits 0 with the history test executed (not skipped).
- v0.3 requirement: Superseded baselines stay in the manifest as 'historical' and are checked against git history; sealed files are never edited, only superseded.
- v0.3 criterion: The preflight exits 0 with the history test executed (0 skipped); the hashes of sealed files at the integrated head equal their sealed hashes (0 differences); superseded baselines are present in the manifest with role 'historical'.

### RV-010-M3 - UNCHANGED
No change.

### RV-011-M1 - STRENGTHENED  [findings: MAN-14]
- v0.2 requirement: GPT receives GPT_REFEREE.md and an evidence-only package; reports in its own folder; cannot see the author's disk; says BLOCKED rather than guess.
- v0.2 criterion: The GPT report contains: model, date, package sha256, blind flag, list of BLOCKED items, raw transcripts for every executed command.
- v0.3 requirement: GPT receives GPT_REFEREE.md and an evidence-only package; reports in its own folder; cannot see the author's disk; says BLOCKED rather than guess.
- v0.3 criterion: The GPT report contains: model, date, package sha256, the five-dimension table (RV-003), the list of BLOCKED items, raw transcripts for every executed command; the package manifest shows it received GPT_REFEREE.md and no files outside the evidence package; the report was written to its own folder.

### RV-012-M1 - STRENGTHENED  [findings: MAN-14]
- v0.2 requirement: Claude receives CLAUDE.md; works from primary sources; labels every statement; never pushes, merges, sends or announces.
- v0.2 criterion: The Claude report contains the same items as RV-011 and 0 statements labelled CHECKED without an environment.
- v0.3 requirement: Claude receives CLAUDE.md; works from primary sources; labels every statement; never pushes, merges, sends or announces.
- v0.3 criterion: The Claude report contains the same items as RV-011; the repository and remote logs show 0 pushes, merges, outbound messages or announcements made by the agent; 0 statements are labelled CHECKED without an environment.

### RV-013-M1 - MODIFIED  [findings: MAN-06]
- v0.2 requirement: Review uses different routes where possible (independent algorithm, not a rerun), and says where the routes share an input.
- v0.2 criterion: Each independent route has: description, >=2 negative controls, >=2 mutation tests that fail as expected, and a written list of shared inputs and blind spots.
- v0.3 requirement: Review uses different routes where possible (an independent algorithm, not a rerun) and states where the routes share an input. Where no independent computational route exists for a claim, that is recorded as NO_INDEPENDENT_ROUTE with the reason; it is not a failed verification, and the claim's class may not exceed what the alternative evidence supports.
- v0.3 criterion: Each independent route has a description, >=2 negative controls, >=2 mutation tests that fail as expected, and a written list of shared inputs and blind spots. Each claim without a route has a NO_INDEPENDENT_ROUTE row with reason.

### RV-013-M2 - ADDED  [findings: MAN-06]
- v0.3 requirement: For a claim with NO_INDEPENDENT_ROUTE (for example a non-computational or geometric claim) at least one alternative evidence type is recorded: independent proof reading by a named reader other than the author; a counterexample search over a stated range; verification of special cases; formal inspection of the proof; or a cross-check against the primary literature.
- v0.3 criterion: Each NO_INDEPENDENT_ROUTE row names >=1 alternative evidence type with its artifact; the claim's evidence class in the register is not higher than that evidence supports.

### RV-014-M1 - MODIFIED  [findings: MAN-07, QS-08]
- v0.2 requirement: Packages carry inputs, scripts, fixtures, environment manifests and commands only; reports are exchanged after both are filed.
- v0.2 criterion: The package manifest lists every file with sha256, and a scan for the words certified, passed, verified, conclusion over author prose finds 0 conclusions about the reviewed work (reviewer confirms hits).
- v0.3 requirement: An evidence package is built from a manifest that lists every included file with its sha256 and a category in {source, specification, fixture, environment, script, command}; prior review reports and conclusions are excluded by category, every prose file is inspected by a person other than the package builder, and the reviewer discloses what it received and whether it saw any prior conclusions. Keyword scanning may supplement but never replaces these steps. Reports are exchanged only after both are filed.
- v0.3 criterion: The manifest has 0 uncategorised files and 0 files in category 'report'; the inspection record names the inspector for each prose file; the reviewer's disclosure statement is present; the keyword-scan output is attached as supplementary evidence; the manifest verifies with the evidence-manifest utility.

### RV-015-M1 - UNCHANGED
No change.

### RV-015-M2 - UNCHANGED
No change.

### RV-016-M1 - UNCHANGED
No change.

### RV-016-M2 - STRENGTHENED  [findings: MAN-11, INT-02]
- v0.2 requirement: Reconstructed statements (proposition numbers, declaration names, file names) are checked against the primary text.
- v0.2 criterion: A random sample of >=10 reconstructed identifiers per report matches the primary text verbatim (0 mismatches) or mismatches are logged.
- v0.3 requirement: Reconstructed statements (proposition numbers, declaration names, file names) are checked against the primary text.
- v0.3 criterion: A random sample of >=10 reconstructed identifiers per report matches the primary text verbatim; any mismatch found is corrected in the report before acceptance, and the mismatch log is retained.

### RV-017-M1 - UNCHANGED
No change.

### RV-018-M1 - UNCHANGED
No change.

### RV-019-M1 - UNCHANGED
No change.

### RV-019-M2 - ADDED  [findings: MAN-08]
- v0.3 requirement: Static scans (no sorry, admit, native_decide or axiom text) are screening only. Acceptance also requires kernel compilation at the pin, inspection of the elaborated declarations (name and type) in scope, the dependency closure of each in-scope declaration, and declaration-specific #print axioms reports.
- v0.3 criterion: Compilation rc=0 at the pin with logs retained; the list of elaborated declarations equals the register's list (0 differences); the dependency closure of each in-scope declaration contains 0 constants that are neither project declarations, pinned-library declarations, nor listed imports; each declaration has its own axiom report within the allow-list.

### RV-020-M1 - UNCHANGED
No change.

### RV-021-M1 - UNCHANGED
No change.

### RV-022-M1 - MODIFIED  [findings: MAN-09]
- v0.2 requirement: Finite computation supports and never replaces proof.
- v0.2 criterion: Executed checks report 0 failures; each is run with exact arithmetic (no float comparison) over stated ranges.
- v0.3 requirement: Finite computation supports and never replaces proof.
- v0.3 criterion: Executed checks report 0 failures and each states its evidence class and ranges; no register row treats a finite computation as a proof of an unbounded statement.

### RV-022-M2 - RELAXED+DISCLOSED  [findings: MAN-09]
- v0.2 requirement: Exact arithmetic; stated ranges; negative controls; mutation tests; independence from the formal artifact.
- v0.2 criterion: Each negative control and mutation test fails on the wrong input (all detected).
- v0.3 requirement: Every computational check declares its evidence class: EXACT_SYMBOLIC (exact rational/integer or symbolic arithmetic), CERTIFIED_INTERVAL (interval arithmetic with rigorous enclosure), VALIDATED_NUMERICAL (floating point with a proved or independently verified error bound), or EXPLORATORY_FLOAT (no rigorous bound). It also states its ranges, and has negative controls, mutation tests and independence from the formal artifact.
- v0.3 criterion: Each check lists its class; EXACT_SYMBOLIC checks contain 0 float comparisons; CERTIFIED_INTERVAL and VALIDATED_NUMERICAL checks record library, version, rounding mode and the error bound with its derivation; EXPLORATORY_FLOAT results are labelled exploratory and cited by 0 PASS rows as evidence; each negative control and mutation test fails on the wrong input (all detected).
- note: v0.2 required exact arithmetic for every check; rigorous interval and validated numerical methods are now permitted, with explicit classes and weaker classes never counted as proof support.

### RV-023-M1 - STRENGTHENED  [findings: MAN-14]
- v0.2 requirement: Protected main, review before merge, signed provenance files, no force-push of evidence, no secrets, license stated.
- v0.2 criterion: Settings snapshot shows protected default branch and required review; secret scan of the full history finds 0 hits; license file present.
- v0.3 requirement: Protected main, review before merge, signed provenance files, no force-push of evidence, no secrets, license stated.
- v0.3 criterion: Settings snapshot shows protected default branch and required review before merge; branch-protection or ruleset shows force-push disabled for the default branch and for tags/branches holding sealed evidence; provenance files are signed or checksum-sealed and verify (evidence-manifest utility exit 0); secret scan of the full history finds 0 hits; a license file is present.

### RV-024-M1 - STRENGTHENED  [findings: MAN-11, INT-01]
- v0.2 requirement: CI runs the unit tests, the pinned replay, the independent verifier and the strict comparisons; artifacts are kept; pins are explicit; workflows are reviewed before first use.
- v0.2 criterion: The workflow file has been reviewed by a second person and executed at least once, with logs retained; unexecuted workflows are labelled NOT RUN.
- v0.3 requirement: CI runs the unit tests, the pinned replay, the independent verifier and the strict comparisons; artifacts are kept; pins are explicit; workflows are reviewed before first use.
- v0.3 criterion: The workflow contains the unit-test, pinned-replay, independent-verifier and strict-comparison steps; artifacts are uploaded with 'error if no files'; toolchain and third-party actions are pinned to explicit versions or commit SHAs; skipped tests and missing evidence fail the job (fail-closed); a second reviewer has reviewed it; and it has been executed at least once with logs retained. An unexecuted workflow is labelled NOT_RUN and the requirement is not met.

### RV-025-M1 - STRENGTHENED  [findings: MAN-14]
- v0.2 requirement: Gates reject on any parse ambiguity, empty input, duplicate or missing record; a gate has tests that fail on the unmodified bad input.
- v0.2 criterion: For every gate, a hostile-fixture test suite exists and fails when the gate is replaced by an always-pass stub (mutation killed).
- v0.3 requirement: Gates reject on any parse ambiguity, empty input, duplicate or missing record; a gate has tests that fail on the unmodified bad input.
- v0.3 criterion: For every gate, a hostile-fixture suite exists with at least one fixture for each of: parse ambiguity, empty input, duplicate record, missing record; the suite fails when the gate is replaced by an always-pass stub (mutation killed).

### RV-026-M1 - STRENGTHENED  [findings: MAN-15]
- v0.2 requirement: Before accepting a gate: threat model; malformed inputs at each grammar boundary; mutation checks; record surviving mutants.
- v0.2 criterion: A threat model file exists per gate; every grammar boundary has >=1 malformed fixture; every surviving mutant has a recorded reason.
- v0.3 requirement: Before accepting a gate: write the threat model; build malformed inputs at each grammar boundary; run mutation checks; record every surviving mutant. A surviving mutant that exposes a material verification failure (a wrong input the gate would accept) blocks acceptance until killed by a new test; a mutant that is equivalent or demonstrably out of scope may be accepted only with a documented approval by someone other than the gate's author.
- v0.3 criterion: A threat model file exists per gate; every grammar boundary has >=1 malformed fixture; each surviving mutant is classified material / equivalent / out-of-scope; 0 material mutants survive at acceptance; each equivalent or out-of-scope mutant has a reasoned approval by an independent approver.

### RV-027-M1 - UNCHANGED
No change.

### RV-028-M1 - STRENGTHENED  [findings: MAN-14]
- v0.2 requirement: Preserve the contributor's commits; corrections in separate commits; defects separate from hardening; each correction has a regression test failing on the unmodified code; patches replay with git am on a clean copy; nothing is merged or pushed by a referee.
- v0.2 criterion: git am of the series on a clean copy of the contributor's head succeeds; all tests in the series pass; the contributor's commits remain unmodified; separate commits exist for defects and hardening.
- v0.3 requirement: Preserve the contributor's commits; corrections in separate commits; defects separate from hardening; each correction has a regression test failing on the unmodified code; patches replay with git am on a clean copy; nothing is merged or pushed by a referee.
- v0.3 criterion: git am of the series on a clean copy of the contributor's head succeeds; all tests in the series pass; the contributor's commits remain unmodified; separate commits exist for defects and hardening; the remote logs show 0 pushes or merges by the referee.

### RV-029-M1 - STRENGTHENED  [findings: MAN-14]
- v0.2 requirement: Freeze; identical packages; independent reviewers; originals preserved; reconcile against primary evidence; fix demonstrated defects; repeat affected gates; record compliance.
- v0.2 criterion: Two original reports are retained unmodified before the reconciliation ledger is created (file timestamps and hashes).
- v0.3 requirement: Freeze; identical packages; independent reviewers; originals preserved; reconcile against primary evidence; fix demonstrated defects; repeat affected gates; record compliance.
- v0.3 criterion: Two original reports are retained unmodified before the reconciliation ledger is created (timestamps and hashes); the freeze record gives the commit and artifact hashes; the package hashes given to the reviewers are identical; the ledger records each reconciliation against primary evidence; each affected gate has a dated re-run record; the compliance register is updated.

### RV-029-M2 - UNCHANGED
No change.

### RV-030-M1 - MODIFIED  [findings: MAN-07, QS-08]
- v0.2 requirement: The reviewer gets only the frozen artifact, specification and evidence package; reports live in a distinct folder; leaks are recorded and the report labelled NOT BLIND.
- v0.2 criterion: The blind-review package passes the RV-014 scan; the report has a blind flag; any leak is recorded.
- v0.3 requirement: The reviewer gets only the frozen artifact, specification and evidence package; reports live in a distinct folder; leaks are recorded and the report labelled NOT BLIND.
- v0.3 criterion: The blind-review package meets the RV-014 package acceptance (manifest, inspection, disclosure); the report has a blind flag and the reviewer's disclosure; any leak is recorded and the report labelled NOT BLIND.

### RV-030-M2 - ADDED  [findings: QS-08]
- v0.3 requirement: Reviewer contamination channels are controlled and disclosed: persistent memory, project or account-level instructions, prior conversation context, shared repositories and files outside the package. A fresh session alone does not establish blindness.
- v0.3 criterion: The report lists, for the reviewer's session, whether memory, project instructions and prior context were enabled/empty, and the files accessible; any channel that could carry a prior conclusion is recorded as a possible leak.

### RV-031-M1 - MODIFIED  [findings: QS-13]
- v0.2 requirement: Each finding: id, severity (defect/hardening/style), file:line, reproduction command, expected vs observed, fix, regression test, verification status.
- v0.2 criterion: Every finding row has all 8 fields; each defect row has an executed reproduction command and its output.
- v0.3 requirement: Each finding: id, severity (defect/hardening/style), file:line, reproduction command, expected vs observed, fix, regression test, verification status.
- v0.3 criterion: Every finding row has all 8 fields; each defect row has demonstrable evidence in the form of an executed reproduction command and output, a counterexample, a derivation of an invalid implication or missing hypothesis, or a quoted mismatch between the manuscript statement and the formal statement.

### RV-031-M2 - MODIFIED  [findings: QS-13]
- v0.2 requirement: Defects need an executed reproduction; preferences go to the owner.
- v0.2 criterion: Preference items are listed apart and carry an owner decision before they are applied.
- v0.3 requirement: Defects need demonstrable evidence (an executed reproduction, a counterexample, an invalid-implication or missing-hypothesis derivation, or a documented statement mismatch); preferences go to the owner.
- v0.3 criterion: Each defect row cites its evidence type and artifact; preference items are listed apart and carry an owner decision before they are applied.

### RV-032-M1 - UNCHANGED
No change.

### RV-032-M2 - UNCHANGED
No change.

### RV-033-M1 - MODIFIED  [findings: MAN-10]
- v0.2 requirement: COMPLIANCE.tsv has one row per mandatory requirement per project and gate.
- v0.2 criterion: COMPLIANCE.tsv rows exist for every mandatory requirement of the project; the score is computed by script.
- v0.3 requirement: COMPLIANCE.tsv has exactly one row per mandatory requirement per project. A requirement's gate associations are metadata columns, not additional scoring rows.
- v0.3 criterion: For each project the number of scoring rows equals the number of mandatory requirement IDs, each ID appears once (script check); gates appear only in a metadata column.

### RV-033-M2 - MODIFIED  [findings: MAN-01, MAN-10]
- v0.2 requirement: Compliance = PASS rows / mandatory rows, reported only after the mandatory list is jointly agreed, per project, never averaged;
- v0.2 criterion: No score is published before the mandatory list file is marked AGREED by both parties.
- v0.3 requirement: Compliance C = P/(P+F+B+R) x 100%, where P, F, B, R are the numbers of applicable requirements with status PASS, FAIL, BLOCKED, NOT_RUN. NOT_APPLICABLE rows approved under RV-005-M1 are excluded. If the denominator is 0, C is UNDEFINED, never 100%. C is computed per project, never averaged, and reported only after the mandatory list is jointly agreed.
- v0.3 criterion: The score is produced by compliance_calc.py (or an equivalent that passes its test suite) from the register, the agreed mandatory list and the Applicability Declaration; no score is published before the mandatory list is marked AGREED by both parties; an empty applicable set yields UNDEFINED.

### RV-033-M3 - UNCHANGED
No change.

### RV-033-M4 - ADDED  [findings: MAN-01, MAN-12]
- v0.3 requirement: Certification readiness additionally requires C = 100% over the applicable set, a frozen Scope Declaration, and no unresolved material finding (any open finding with a demonstrable effect on a claim, gate or evidence in scope).
- v0.3 criterion: compliance_calc.py reports CERTIFICATION_READY = true only with C = 100%, a Scope Declaration dated before the first evaluation record, and 0 unresolved material findings in the findings ledger.

### RV-034-M1 - UNCHANGED
No change.

### RV-034-M2 - STRENGTHENED  [findings: MAN-12]
- v0.2 requirement: Neither announces completion until both are at 100%.
- v0.2 criterion: No statement of reciprocal verification exists while either register has a non-PASS row.
- v0.3 requirement: Neither announces completion until both are at 100%.
- v0.3 criterion: No statement of reciprocal verification exists while either project's applicable set has a non-PASS row, an unresolved material finding, or lacks a frozen scope.

### RV-034-M3 - UNCHANGED
No change.

### RV-034-M4 - ADDED  [findings: MAN-12]
- v0.3 requirement: A reciprocal verification statement gives each project's scope identifier and four dimension values separately; one project's results never offset the other's.
- v0.3 criterion: The statement table shows, per project, scope id, compliance C, coverage, fidelity and reproducibility; 0 combined or averaged figures.

### RV-035-M1 - UNCHANGED
No change.

### RV-036-M1 - STRENGTHENED  [findings: MAN-14]
- v0.2 requirement: Deposit metadata, files, hashes and related identifiers are verified against the live record after publication; a new version is made for file changes; the concept and version identifiers are recorded.
- v0.2 criterion: After publication, the live record's file list and sha256 equal the prepared list (0 differences) and metadata fields equal the prepared metadata.
- v0.3 requirement: Deposit metadata, files, hashes and related identifiers are verified against the live record after publication; a new version is made for file changes; the concept and version identifiers are recorded.
- v0.3 criterion: After publication, the live record's file list and sha256 equal the prepared list (0 differences) and metadata equals the prepared metadata; for a file change a new version exists; the concept and version identifiers are recorded in the register.

### RV-037-M1 - UNCHANGED
No change.

### RV-037-M2 - UNCHANGED
No change.

### RV-038-M1 - UNCHANGED
No change.

### RV-039-M1 - STRENGTHENED  [findings: MAN-11]
- v0.2 requirement: Pins, environment manifests, containers or lock files, and evidence hashes are archived with the deposit; replay instructions are tested on a clean machine at least once per release.
- v0.2 criterion: The archive contains pins, environment manifest and hashes; a clean-host replay log exists dated within the release cycle, or the status is BLOCKED with the reason.
- v0.3 requirement: Pins, environment manifests, containers or lock files, and evidence hashes are archived with the deposit; replay instructions are tested on a clean machine at least once per release.
- v0.3 criterion: The archive contains pins, environment manifest and hashes, and a clean-host replay log exists, dated within the release cycle, with exit status 0. If the replay could not be run, the requirement is BLOCKED (not met) and the release is not authorized.

### RV-040-M1 - MODIFIED  [findings: MAN-12]
- v0.2 requirement: The statement lists manuscripts and commit hashes, reviewers, models and sessions, evidence, scope and limitations, and is reviewed by both parties before publication.
- v0.2 criterion: The statement contains: manuscripts and commit hashes, reviewers, models, sessions, evidence list, scope and limitations, and both parties' signed review.
- v0.3 requirement: The statement lists manuscripts and commit hashes, reviewers, models and sessions, evidence, scope and limitations, and is reviewed by both parties before publication.
- v0.3 criterion: The statement contains: manuscripts and commit hashes, reviewers, models, sessions, evidence list, scope identifiers, the four dimension values per project, limitations, and both parties' signed review.

### RV-040-M2 - STRENGTHENED  [findings: MAN-12]
- v0.2 requirement: It is issued only when both projects meet 100% of the agreed mandatory list.
- v0.2 criterion: The statement is generated only when both registers show all mandatory rows PASS.
- v0.3 requirement: It is issued only when both projects meet 100% of the agreed mandatory list.
- v0.3 criterion: The statement is generated only when compliance_calc.py reports CERTIFICATION_READY for both projects.
