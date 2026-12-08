# Researcher's Quick Start: from an empty folder to independently verified research (v0.1 DRAFT, 8 Dec 2026)

Companion to the dm3-lab Policies and Procedures Manual. The manual says what must happen and why (requirement ids RV-nnn-Mk). This guide says exactly how. It is general-purpose; Euler and LG appear only as worked examples. Every command output shown under "Expected" was captured from a real run on 8 Dec 2026 (the LG and Euler tools named below); where a step has not been run by us it is marked NOT RUN.

Words you may use about your work: "reproduced", "compiled under <toolchain>", "reported, not independently verified", "outside scope". Words you may not use until the manual's conditions hold: "verified", "certified", "complete", "100%". Finite computation and agreement between AI models are not proof.

Contents: 1 Initialize · 2 Register manuscript and claims · 3 Two agents · 4 Persistent instructions · 5 Lean formalizations · 6 CI and gates · 7 Axiom inspection · 8 Independent and adversarial checks · 9 Evidence transfer without contamination · 10 Resolving disagreements · 11 Corrective PRs · 12 Provenance and compliance registers · 13 Recovering sessions · 14 Authorizing publication · A Troubleshooting · B Prompts index

## 0. What you need
git (full-history clones), Python 3, Node 18+ (LG scripts), a Lean 4 toolchain manager (elan) and about 10 GB of free disk for a Lean+Mathlib replay, two separate AI sessions (one GPT, one Claude) that never see each other's conclusions before filing, and a folder outside the repository for evidence.

## 1. Initialize a research project (RV-006)
```
mkdir myproject && cd myproject && git init
mkdir -p lean registers evidence manuscripts prompts
cp <template>/CLAUDE.md <template>/GPT_REFEREE.md .        # from verification-system/
printf 'candidate_commit=\nhistorical_commits=\nlean_toolchain=\nmathlib_commit=\n' > PINS.txt
git add -A && git commit -m "initialize verification layout"
```
Fill PINS.txt when you freeze (step 6). Expected: a clean `git status`. Troubleshooting: keep evidence OUTSIDE the checkout (the verifier refuses an evidence directory inside it).
Worked example (LG): research/lg-001/ holds lean/, supplement/, evidence/007g/, verification-manifest.json and the unit tests; run `python3 -I -S -B -O research/lg-001/test_replay_checks.py` (expected: `Ran 21 tests ... OK`).

## 2. Register the manuscript and its claims (RV-007, RV-004)
```
sha256sum manuscripts/paper.pdf                   # recompute yourself; a quoted digest is a claim
pdftotext -layout manuscripts/paper.pdf manuscripts/paper.txt
```
Create registers/CLAIM_REGISTER.tsv with one row per theorem, lemma, proposition, corollary, remark with a claim, and numeric example. Columns: id, statement, page, class (formalized / finite computation / imported / not formalized), Lean declaration file:line or none, assumptions, equivalence verdict, evidence, outstanding obligations.
Copy-ready prompt (research agent, new session):
> Read manuscripts/paper.txt. List every numbered statement with page number and a one-line paraphrase. Do not judge correctness. Mark which statements the authors say they proved, cite, or leave open. Output a TSV.
Check: the number of rows equals the number of statements you count by eye (RV-007-M1).
Worked example (LG): the 14-page draft gave 22 rows; 7 have Lean content, 15 are not formalized (the geometric identification is outside scope). Keep manuscripts private unless the authors authorize publication.

## 3. Configure GPT and Claude as separate agents (RV-011, RV-012, RV-003)
- Research/formalization agent: helps you draft and formalize. It may see everything.
- Referee A (Claude) and Referee B (GPT): each starts in a fresh session and receives only the evidence-only package (step 9) plus its operating instructions. They never see each other's conclusions before filing.
Copy-ready referee opening (paste CLAUDE.md or GPT_REFEREE.md, then):
> You are a referee for the project in the attached package. Work only from these files. Recompute every digest. Label every statement CHECKED / READ / IMPORTED / NOT DONE and give the environment for CHECKED. Use statuses PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE; partial is not PASS. Write your own conclusions first. State what you could not access. Do not certify, merge, send or announce anything.
Expected: a report with model, date, package sha256, blind flag, raw transcripts for every command it ran. If a report paraphrases outputs, send it back asking for raw transcripts.

## 4. Persistent project instructions (RV-015, RV-009)
CLAUDE.md and GPT_REFEREE.md live in the repository root. Keep a running `registers/FINDINGS-LEDGER.md` and a `STATE.md` (pins, hashes, decisions, open findings, next action) updated at the end of every work block; a new session reads STATE.md first and re-derives any number it cites. Copy-ready start of every session:
> Read STATE.md, CLAUDE.md and registers/*. Summarize current status in 10 lines and list which numbers you will re-verify before relying on them.

## 5. Generate Lean formalizations (RV-017, RV-019)
Rules: no `sorry`, `admit`, `native_decide`, custom `axiom`; imported results become hypotheses, not axioms; avoid instance arguments that stand in for finiteness; guard natural subtraction and empty cases.
Copy-ready prompt:
> For statement S-07 of CLAIM_REGISTER.tsv, write only the Lean 4 STATEMENT (no proof) using Mathlib. List every assumption your statement adds or drops compared with the text, including empty/zero cases and natural subtraction. Then I will review before any proof is written.
Then export elaborated statements for review:
```
-- Statements.lean
import MyModule
set_option pp.universes true
set_option pp.explicit true
#check MyNamespace.my_theorem
```
Referees compare the elaborated type with the paper (EQUIVALENT / WEAKER / STRONGER / DIFFERENT). Worked example (LG): `diagonal_predecessor` needed an explicit `0 < c` guard because (0-1,0) = (0,0) in natural subtraction; the paper's integer convention hides this.

## 6. GitHub Actions and verification gates (RV-024, RV-025)
Start from verification-system/ci/lg-pinned-replay.yml.proposed (reviewed, NOT RUN: run it once on a throwaway branch before relying on it). Principles: checkout with `fetch-depth: 0`; pin actions to commit SHAs; explicit toolchain and Mathlib commit; keep artifacts; never let a gate pass on empty input.
Unit-test your gate before trusting it: write hostile fixtures and run mutants (RV-026). Worked example (Euler): `f8u_verify_gate.py`.
```
python3 f8u_verify_gate.py final F8Final.out
```
Expected: `GATE[final] PASS []` (exit 0). A gate invoked with no names, e.g. `... axioms F8Final.out`, must exit 2 (usage), not 0.
Troubleshooting: `python3 -I` removes the current directory from the import path; run unit tests as `python3 -I -S -B -O file.py` (as the LG tests are written) or set PYTHONPATH.

## 7. Inspect declaration-specific axiom dependencies (RV-020)
Add to a Lean file after the module imports: `#print axioms MyNamespace.my_theorem`. Compile with the pinned toolchain; the output must contain exactly one report per name:
```
'F8Final.euler_1747_unconditional' depends on axioms: [propext, Classical.choice, Quot.sound]
```
Allowed: propext, Classical.choice, Quot.sound. Anything else (e.g. sorryAx) is FAIL. Never say a file compiled without its axiom report.
Check a list of names:
```
python3 f8u_verify_gate.py axioms F8Final.out F8Final.euler_1747_unconditional RPCert.singlePrimeRP_certified
```
Expected `GATE[axioms] PASS []`. With a name that is not in the log: `GATE[axioms] FAIL ['missing, duplicate or malformed axiom report F8Final.not_there']`, exit 1.
Census of all declarations (LG): compile supplement/Audit007C.lean and Audit007D.lean, then compare to the sealed logs:
```
python3 independent/compare_axiom_logs.py reports <new>/Audit007C.log evidence/007g/fresh/Audit007C.log
python3 independent/compare_axiom_logs.py census  <new>/Audit007D.log evidence/007g/fresh/Audit007D.log
```
Expected from our non-pinned run: `A=149 B=149 MATCH` and `A=373 B=373 MATCH`. A run on a different toolchain is supporting evidence only (RV-P3).

## 8. Independent computational and adversarial checks (RV-013, RV-021, RV-022, RV-026)
Pick a route that does not reuse the formal artifact or the paper's formulas; use exact arithmetic; write negative controls and mutation tests; list blind spots.
Copy-ready prompt:
> Propose an independent algorithm that re-derives the numbers in the paper's Table 1 without using the paper's recursion or my Lean files. State which input it shares with the paper. Then write 4 deliberately wrong variants that must fail.
Run (LG example):
```
bash research/lg-001/independent/run_all.sh /tmp/NEW_DIR
```
Expected (last lines): `checks run: 1230 failed: 0`, `extra checks: 469 failed: 0`, `Ran 18 tests ... OK`, `INDEPENDENT VERIFIER: all executed checks passed (finite evidence only, not proof)`.
The author's own finite checks: `node research/lg-001/verify.js` prints a JSON with `"status": "PASS"` (counts 70, 35, 80, 126, 64); `node research/lg-001/supplement/boundary.js` prints `"total":380,"status":"PASS"`.
A passing run proves the displayed identities for the tested range only. Write the range down.

## 9. Transfer evidence between models without contaminating blind reviews (RV-014, RV-030)
Build the package from inputs only: sources, specifications, scripts, fixtures, environment manifests, commands, expected exit codes. Exclude: any report, assessment, ledger, or sentence about the work being correct. Hash it.
```
tar czf package.tgz package/ && sha256sum package.tgz
grep -rniE "certified|verified|all tests pass|conclusion" package/ | head      # review hits: they must be tool names or quotes of the claim under test, not conclusions
```
Give each referee a distinct output folder. Record in the register who saw what and when. If a referee saw earlier conclusions, label the report NOT BLIND and schedule a fresh blind pass. Worked example (PR #42): GPT's pass was filed after Claude's summary had reached it, so it is recorded NOT BLIND.

## 10. Resolve disagreements with reproducible evidence (RV-031)
For each disagreement, create a ledger row: id, severity (defect / hardening / style), file:line, reproduction command, expected vs observed, correction, regression test, status. Rule: a defect exists only if someone can run the command and see the failure. Opinions go in a separate list for the owner. Do not decide by majority of models.
Worked example (Euler PR #42): a missing multiline flag made an axiom-free report valid only as the last line of a log; the demonstration was a one-line input that failed on the unmodified gate and passed after the fix.

## 11. Prepare corrective pull requests (RV-028)
```
git clone <contributor-repo> work && cd work && git checkout <their-head-sha>
git checkout -b corrections
# commit 1: defect fixes with regression tests that fail on the unmodified code
# commit 2: optional hardening, separately removable
git format-patch -2 -o ../series
```
Replay on a clean clone before handing over: `git am ../series/*.patch` then run all tests. Do not push, merge or announce on someone else's repository; hand over patches and commands. Say "locally prepared patch series" until a remote PR actually exists. Commit message: follow the repository's rules.
Expected for the LG series (applied to a fresh clone at ef4a99aa): `git am` succeeds (whitespace warnings possible for verbatim evidence files); test_replay_checks `Ran 21 tests ... OK`; preflight tests `Ran 4 tests ... OK`.

## 12. Maintain provenance and compliance registers (RV-009, RV-033, RV-010)
Per project keep separate files: LG-COMPLIANCE.tsv / EULER-COMPLIANCE.tsv (gate, requirement, mandatory, status, evidence, reviewer, model, blind, date, notes), EVIDENCE-REGISTER.tsv (path, sha256, produced_by, environment, pinned yes/no, date, status), CLAIM_REGISTER.tsv.
```
sha256sum evidence/* > evidence/SHA256SUMS ; sha256sum -c evidence/SHA256SUMS
```
Expected: every line `OK`. Never edit a sealed file; supersede it with a dated new one. Keep superseded baselines in the manifest as historical (LG: 8be1a3d historical, 176e91e candidate).
Compliance = PASS rows / mandatory rows, only after both parties mark the mandatory list AGREED. Until then report counts of statuses, not percentages.

## 13. Recover interrupted sessions (RV-015)
1. Open a fresh session; paste the step-4 start prompt.
2. Re-hash the inputs it names; re-run one cheap check (a unit test) to confirm the environment.
3. Treat any number from the old session as UNVERIFIED until re-derived.
4. Continue from STATE.md's "next action"; append what changed.
Troubleshooting: if a long command was cut off, rerun it in a NEW output directory (our scripts refuse existing evidence directories).

## 14. Authorize publication only when all mandatory requirements are met (RV-035, RV-037, RV-040)
Checklist (all must be yes): mandatory list marked AGREED by both parties; every mandatory row PASS with linked evidence; no open material finding in the ledger; pinned replay done by a second party; manuscript and deposit hashes recorded; rights audit done; the statement lists scope and limitations; both parties signed. If any item is no: do not publish a verification claim. Publishing the manuscript itself is a separate decision (RV-035).
Worked example (Zenodo): after publishing, compare the live record to your prepared file list and metadata; a missing file requires a NEW VERSION, not an edit.

## A. Troubleshooting (all seen in practice)
| Symptom | Cause and fix |
|---|---|
| `Ran N tests ... skipped` for the history test | shallow clone: `git fetch --unshallow` |
| `HISTORICAL BASELINE UNAVAILABLE` | same |
| `no default toolchain configured` from lean | set `ELAN_TOOLCHAIN=leanprover/lean4:v4.34.1` or run via `elan run <toolchain> lean` |
| import error when running tests with `python3 -I` | `-I` drops the current directory; use PYTHONPATH or the documented invocation |
| `git push` fails with HTTP2 framing error | `git config http.version HTTP/1.1`; for big files also `git config http.postBuffer 524288000` |
| `.lock` files left in .git after an interrupted git command | confirm no git process is running, then remove the stale lock |
| script says evidence exists / inside checkout | use a NEW directory outside the repository |
| Lean build runs out of disk | the cache plus build needs about 10 GB; free space or use another host; record BLOCKED, never infer |
| census compile uses 5 GB RAM and several minutes | normal for `import Mathlib` with a whole-environment axiom census |
| a gate returns PASS on empty input | fail closed: add a test and fix before using the gate |
| checker agrees with the paper suspiciously | run a negative control: change one input and confirm it fails |

## B. Prompts index
Research agent (step 2), referee opening (step 3), session start (step 4), Lean statement-first (step 5), independent route (step 8). All are copy-ready as written; adapt only names.

## What this guide cannot guarantee
It does not make a result correct, and it has not yet been used end to end by anyone other than its author. Its test is whether you can run steps 1-14 without supervision; send back the first place you got stuck.
