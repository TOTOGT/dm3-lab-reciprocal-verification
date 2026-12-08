# dm3-lab · RESEARCH GOVERNANCE SERIES
# Researcher's Quick Start
| | |
|---|---|
| Document ID | DM3-RV-002 |
| Version | 0.3 - PROPOSED (corrective revision of v0.2; updated for candidate v0.4.2; AWAITING INDEPENDENT REVIEW). v0.1 and v0.2 are preserved unchanged |
| Date | 8 December 2026 |
| Companion to | DM3-RV-001 Policies and Procedures Manual v0.4.2 (PROPOSED) |
| Validation status | **NOT VALIDATED.** No researcher other than its author has completed the training exercise. Do not describe this guide as validated until one has |
| Platforms | Linux and macOS. Commands were executed only on Linux (a cloud sandbox); macOS is untested (see the not-executed list) |

The manual says what must happen and why (ids RV-nnn-Mk). This guide says how, in order. It is general-purpose; the training project (Part B) is a tiny self-contained example, and Euler and LG appear only as worked examples afterwards. Nothing here certifies anything.

**Output labels.** Every shown output is tagged **[CAPTURED]** (copied from a real run, with date and environment) or **[ILLUSTRATIVE]** (what you should expect; not captured). **[CAPTURED in v0.1]** means it was captured in the first version and not re-executed for v0.2. Section G lists everything that was not executed.

**Vocabulary** (same as the manual). Statement labels: CHECKED, READ, IMPORTED, INFERRED, UNVERIFIED. Statuses: PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE. BLOCKED and NOT_RUN count as not met. Words you may use about your work: "reproduced", "compiled under <toolchain>", "reported, not independently verified", "outside scope". Words that wait until the manual's conditions hold: "verified", "certified", "complete", "100%". Finite computation and agreement between models are not proof.

Contents: **A** Setup (A1 install, A2 starter template, A3 isolated Python, A4 evidence manifests) · **B** Training project (T1-T9) · **C** The 14 topics · **D** Troubleshooting · **E** Prompts · **F** Command reference (separate one-page file) · **G** What was not executed

---
# A. Setup

## A1. Install and check prerequisites (macOS and Linux)
Required: git (full-history clones), Python 3.9+. Optional: Node 18+ (only for the LG scripts), elan + Lean (for Lean work), 10 GB free disk (a pinned Mathlib replay). Install with your platform's package manager; examples:
```
# macOS (Homebrew):   brew install git python node
# Debian/Ubuntu:      sudo apt-get install git python3 nodejs
# Lean toolchain manager (both): curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh | sh -s -- -y --default-toolchain none
#   then: export PATH="$HOME/.elan/bin:$PATH"; elan toolchain install leanprover/lean4:v4.32.0; elan default leanprover/lean4:v4.32.0
```
For a real project use your project's pinned toolchain (the training project declares v4.32.0 in its own PINS.txt; that pin applies to that project only). Mathlib is needed only when your Lean code imports it; install it with `lake` from the project's own `lakefile` and `lake-manifest.json` at the pinned commit, never an unpinned `master`. Run the prerequisite checker from the starter template:
```
python3 -I -S -B tools/prereq_check.py            # required items only
python3 -I -S -B tools/prereq_check.py --lean     # also elan, lean, 10 GB disk
```
**[CAPTURED 2026-12-08, Linux cloud sandbox, no elan on PATH, 0.6 GB free]** `PREREQUISITES OK` for the first command; `PREREQUISITES FAIL` for `--lean` with elan, lean and disk listed MISSING. The install commands above: NOT RUN here (disk and policy); `elan` and Lean v4.32.0 were already present in the sandbox and `lean --version` printed `Lean (version 4.32.0, x86_64-unknown-linux-gnu, ...)` **[CAPTURED]**.

## A2. Start a project from the starter template (RV-006, RV-009)
The starter archive `starter-template` contains every item RV-006-M1 requires: `VERIFICATION_SPEC.md`, `CLAUDE.md`, `GPT_REFEREE.md`, `registers/` (claims, compliance, evidence, findings, session provenance, scope declaration), `PINS.txt`, `STATE.md`, `run_tests.py` (the test runner), the directories `lean/ fixtures/ evidence/sealed/ manuscripts/ tools/`, and the tools (`compliance_calc.py`, `evidence_manifest.py`, `check_project.py`, `prereq_check.py`, `status-vocabulary.json`) with their tests.
```
cp -r starter-template myproject && cd myproject && git init
python3 -I -S -B tools/check_project.py --template .   # RV-006-M1 structure check (blank pins allowed in a fresh template)
python3 -I -S -B run_tests.py                          # fail-closed runner; also run with -O
git add -A && git commit -m "initialize verification layout"
# when you freeze: fill PINS.txt (lean_toolchain, mathlib_commit, and candidate_commit OR candidate_tree_sha256 =
#   python3 -I -S -B tools/check_project.py --print-tree-digest .), then regenerate the recorded inventory deliberately:
python3 -I -S -B run_tests.py --write-inventory     # reviewed step: tests.inventory lists every test that must run
python3 -I -S -B tools/check_project.py .              # STRICT (the default): real pins, exact register schemas, full inventory, suite with and without -O
```
**[CAPTURED 2026-12-08, Linux]** `PROJECT CHECK OK` (with `--template`); `python3 -I -S -B run_tests.py` and the same with `-O` both give `Ran 129 tests ... OK` and `INVENTORY OK 129` (exit 0). A blank-pin template fails the strict default check by design: placeholders and fabricated pin formats are rejected. The strict check runs your tests with ITS OWN runner (never believing what your project prints) and says whether the result is ANCHORED (you passed `--expect-tree-sha256` with a digest obtained independently) or UNANCHORED (internal consistency only); a reviewer should always supply their own anchor and verify the checker files out of band (review/TRUST-MODEL.md). Pins are reported DECLARED unless `--verify-pins --lean BIN` could verify them. Fill `PINS.txt` when you freeze, fill `VERIFICATION_SPEC.md` (roles, directory contract), and freeze `registers/SCOPE-DECLARATION.txt` **before** anything is evaluated (RV-004).
**Directory contract (do not mix):** `fixtures/` = test fixtures committed in the repository; `evidence/sealed/` = sealed evidence kept in the repository, never edited, only superseded; `$HOME/replays/<date>/` = output of an external replay, never inside the checkout (the LG scripts refuse an existing or in-checkout directory). Section 12 and A4 show how each is sealed or checked.

## A3. Python isolation and imports (read this once)
`python3 -I -S -B file.py` is the project's isolated mode. `-I` ignores `PYTHONPATH` and all `PYTHON*` variables and does not put the script directory or current directory on `sys.path`; `-S` skips `site`; `-B` writes no bytecode. So **do not rely on PYTHONPATH with -I**. Strategy used by every project script: load sibling modules by explicit path:
```
import importlib.util, pathlib
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("mod", HERE / "mod.py"); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
```
`run_tests.py` finds `test_*.py` files recursively the same way, and fails closed on zero tests or any skipped test.
**`-O` rule (RV-006-M2).** `python -O` removes `assert` statements. No gate or check may depend on them, and verification tests are run **with and without** `-O`; the results must agree. `unittest`'s `self.assertEqual(...)` methods are not removed by `-O`. Check: `grep -rnE "^\s*assert\b" --include=*.py . | grep -v "self\."` must print nothing for gate code.
**[CAPTURED 2026-12-08]** lg-001 (Dan's tree plus the series): 0 bare `assert` statements in its Python; its tests pass with and without `-O`. (Dan's `verify-all.sh` runs the replay-checker tests with `-O` only; run them both ways.) Notes: macOS ships an older Python; use `python3 --version` and a 3.9+ interpreter.

## A4. Evidence manifests (replace wildcard hashing)
Do not use `sha256sum evidence/* > evidence/SHA256SUMS`: it is not recursive and a second run hashes its own checksum file. Use the manifest utility:
```
python3 -I -S -B tools/evidence_manifest.py build  evidence/sealed evidence/SHA256MANIFEST.tsv
python3 -I -S -B tools/evidence_manifest.py verify evidence/sealed evidence/SHA256MANIFEST.tsv
```
It walks recursively in sorted order, refuses symlinks, excludes the manifest itself, accepts `--exclude GLOB`, and `verify` reports `MODIFIED`, `MISSING` or `UNEXPECTED` paths (exit 1). Keep the manifest outside the directory it seals (above) or rely on its self-exclusion.
**[CAPTURED 2026-12-08]** `manifest entries: 4` then `VERIFY OK`; its 7 unit tests pass with and without `-O`.

---
# B. Training project: the sum of the first n positive integers (DM3-RV-004, proposed)
A complete miniature of the whole method, small enough that the mathematics gets out of your way. Statement S-01: `2 * (1 + 2 + ... + n) = n * (n + 1)` for natural n (S-02 is the division form). Everything is in `training-project/`. Its Lean file uses core Lean only (no Mathlib) and was compiled under Lean v4.32.0, the toolchain declared in its `PINS.txt` (a project-level pin; no Mathlib).
**T1 Initialize.** `python3 -I -S -B tools/check_project.py .` -> `PROJECT CHECK OK` (strict; the project is pinned by `candidate_tree_sha256`) **[CAPTURED v0.4]**; `python3 -I -S -B run_tests.py` -> `INVENTORY OK 145` **[CAPTURED v0.4]** (129 starter-template tests + the training project's own tests; counts overlap and must not be added to the starter's).
**T2 Register the statement and assumptions.** Read `registers/CLAIM_REGISTER.tsv` (2 rows) and `registers/SCOPE-DECLARATION.txt` (dated 2026-12-08, frozen before evaluation). Note the stated assumption: n is a natural number; division is natural division and exact because n(n+1) is even.
**T3 Formalize.** `lean/SumFirstN.lean` defines `sumTo` and proves `two_mul_sumTo` by induction, then `sumTo_eq_div`.
**T4 Compile and inspect axioms.** `cd lean && lean SumFirstN.lean` **[CAPTURED v0.4, Lean v4.32.0 = the project's declared pin; one host; author run]**:
```
'SumFirstN.two_mul_sumTo' depends on axioms: [propext, Quot.sound]
'SumFirstN.sumTo_eq_div' depends on axioms: [propext, Quot.sound]
```
Both within the allow-list {propext, Classical.choice, Quot.sound}. Then `grep "depends on axioms" lean.out | python3 -I -S -B check/axiom_report.py SumFirstN.two_mul_sumTo,SumFirstN.sumTo_eq_div` prints `AXIOM REPORT MATCH`; the strict parser rejects unparseable lines, duplicates, missing or unexpected names, sorryAx and any axiom outside the allow-list (control: `evidence/sealed/axiom-control-extra.out`). The RV-020-M1 row is PASS but author-only (evidence class EXECUTED_PINNED at the project's declared pin); an independent replay is still required.
**T5 Independent check.** `python3 -I -S -B check/indep_sum.py` -> `checks run: 501 failed: 0` **[CAPTURED]**. It sums directly with exact integers and shares no code with the Lean file; its shared input is the statement itself; class EXACT_SYMBOLIC; range 0..500; finite evidence only.
**T6 Detect a deliberately wrong formula.** `check/test_indep_sum.py` feeds three wrong formulas (n^2/2, n(n-1)/2, (n+1)(n+2)/2) and requires each to be detected; `lean/NegativeControl.lean` states `2 * sumTo n = n * n` and **must fail** **[CAPTURED]**: `NegativeControl.lean:8:36: error: omega could not prove the goal` (exit 1). A checker that cannot fail verifies nothing.
**T7 Independent reviews.** Start a fresh Claude session and a fresh GPT session; give each the package built per topic 9 and `prompts/referee-claude.md` / `referee-gpt.md`. Disclose memory, project instructions and prior context (topic 9); each report carries the five-dimension table. **NOT RUN by us.**
**T8 Reconcile and run CI.** Put any finding in `registers/FINDINGS-LEDGER.tsv` with demonstrable evidence (topic 10); run the proposed workflow `ci/gate-tests.yml.proposed` on a throwaway branch. **NOT RUN.**
**T9 Evidence manifest and compliance report.**
```
python3 -I -S -B tools/compliance_calc.py --mandatory registers/MANDATORY-TRAINING.tsv --register registers/COMPLIANCE.tsv \
   --evaluation-start 2026-12-08 --scope-declaration registers/SCOPE-DECLARATION.txt \
   --findings-ledger registers/FINDINGS-LEDGER.tsv --evidence-root . --allow-proposed
```
**[CAPTURED]** `"P": 6, "F": 0, "B": 1, "R": 3, "denominator": 10, "C": 60.0, "state": "PROVISIONAL", "evidence_verified": true, "scope_frozen": false` (scope_frozen is false because the scope file is dated the same day the evaluation starts; the tool requires strictly before) and `"declares_certification": false`. Provisional because the mandatory list is PROPOSED; `inputs_for_release_review` is false because C < 100%. The tool never declares certification. The author-only rows need independent review before they count for anything real. **Finish when** T7 and T8 are done, the register shows the true statuses and the report says what remains. Then repeat the same steps on LG or Euler.

---
# C. The 14 topics

## 1. Initialize a research project (RV-006)
Use A2. Do not hand-assemble the layout.

## 2. Register the manuscript and its claims (RV-007, RV-004)
```
sha256sum manuscripts/paper.pdf     # macOS: shasum -a 256 manuscripts/paper.pdf ; recompute yourself, a quoted digest is a claim
pdftotext -layout manuscripts/paper.pdf manuscripts/paper.txt
```
One `CLAIM_REGISTER.tsv` row per theorem, lemma, proposition, corollary, remark with a claim, and numeric example: id, statement, page, class, Lean declaration (file:line) or none, assumptions, equivalence verdict, evidence, outstanding. Freeze `SCOPE-DECLARATION.txt` before evaluation; narrowing it later needs a signed amendment (RV-004-M3).
Prompt: > Read manuscripts/paper.txt. List every numbered statement with page and a one-line paraphrase. Do not judge correctness. Mark which statements the authors say they proved, cite, or leave open. Output a TSV.
Check: row count equals your own count of statements. LG example [CAPTURED in v0.1]: 22 rows; 7 with Lean content; 15 not formalized. Keep manuscripts private unless the authors authorize publication; do not put them in a shared repository.

## 3. Configure GPT and Claude as separate agents (RV-003, RV-011, RV-012)
Research/formalization agent: may see everything. Referees: each starts in a fresh session and receives the evidence-only package plus its instructions. **Independence is not blindness:** a referee is independent if it did not author the artifact and shares no session with its author; it is blind only if it saw no earlier review conclusions; it is also reproduced / independently derived / cross-model only if it did those things. Report all five (Section E, referee opening). A non-blind review is still valid and valuable; label it.

## 4. Persistent project instructions (RV-015, RV-009)
`CLAUDE.md` and `GPT_REFEREE.md` at the repository root; `STATE.md` updated at the end of every work block; `registers/SESSION-PROVENANCE.tsv` one row per session. Session start prompt (Section E).

## 5. Generate Lean formalizations (RV-017, RV-019, RV-008)
Rules: no `sorry`, `admit`, `native_decide`, custom `axiom`. **Imported results:** a theorem already proved in the pinned library (e.g. Mathlib) may be used directly: record its declaration name and the pin. A literature result that is not proved in Lean is carried as an explicit hypothesis or a disclosed assumption, listed IMPORTED with proof status EXTERNAL_UNFORMALIZED, never as an axiom and never presented as established. Guard natural subtraction and empty cases; do not use instance arguments to stand in for finiteness.
Prompt: > For statement S-07 of CLAIM_REGISTER.tsv write only the Lean 4 STATEMENT (no proof). List every assumption it adds or drops versus the text, including empty/zero cases and natural subtraction. Mark which dependencies are in the pinned library and which are external.
Export elaborated statements for the fidelity review: a `Statements.lean` that imports your module and prints `#check` with `set_option pp.explicit true`. Referees give EQUIVALENT / WEAKER / STRONGER / DIFFERENT. Worked example (LG): `diagonal_predecessor` needed an explicit `0 < c` guard because (0-1,0) = (0,0) in natural subtraction.

## 6. GitHub Actions and verification gates (RV-024, RV-025)
Start from `ci/lg-pinned-replay.yml.proposed` (LG) or `ci/gate-tests.yml.proposed` (training): **both NOT RUN**. A workflow must be fail-closed: no `continue-on-error`, `fetch-depth: 0`, pinned actions (commit SHA) and toolchain, skipped tests fail the job, missing evidence fails the job, artifacts uploaded with `if-no-files-found: error`. Run it once on a throwaway branch before relying on it; until then it is NOT_RUN and RV-024-M1 is not met. Write hostile fixtures and mutants for any gate (RV-025, RV-026).
Worked example (Euler gate) [CAPTURED in v0.1]: `python3 f8u_verify_gate.py final F8Final.out` -> `GATE[final] PASS []`, exit 0; `... axioms F8Final.out` with no names exits 2.

## 7. Inspect declaration-specific axiom dependencies (RV-020, RV-019)
After the imports add `#print axioms Ns.thm`. Compile with the pinned toolchain; exactly one report per name; allowed: propext, Classical.choice, Quot.sound; anything else (e.g. sorryAx) is FAIL. A static scan is screening only: also compile at the pin (rc 0), list the elaborated declarations, enumerate each declaration's dependency closure, and report per declaration. **[CAPTURED]** training project output is shown in T4. Check names against a log (Euler [CAPTURED in v0.1]): `python3 f8u_verify_gate.py axioms F8Final.out F8Final.euler_1747_unconditional` -> `GATE[axioms] PASS []`; an absent name -> `GATE[axioms] FAIL [...]` exit 1. Census (LG):
```
python3 independent/compare_axiom_logs.py reports <new>/Audit007C.log evidence/007g/fresh/Audit007C.log
python3 independent/compare_axiom_logs.py census  <new>/Audit007D.log evidence/007g/fresh/Audit007D.log
```
**[CAPTURED in v0.1, non-pinned toolchain]** `A=149 B=149 MATCH`, `A=373 B=373 MATCH`. Evidence from a different toolchain is supporting only.

## 8. Independent computational and adversarial checks (RV-013, RV-021, RV-022, RV-026)
Choose a route that shares no code or formula with the formal artifact; declare the evidence class (EXACT_SYMBOLIC, CERTIFIED_INTERVAL, VALIDATED_NUMERICAL, EXPLORATORY_FLOAT; the last is never evidence for PASS); state ranges, negative controls (>=2), mutation tests (>=2) and blind spots. If no independent route exists, record NO_INDEPENDENT_ROUTE and name an alternative evidence type (independent proof reading, counterexample search, special-case verification, literature cross-check); this is not a failure. A surviving mutant that exposes a wrong input being accepted blocks acceptance.
Prompt: > Propose an independent algorithm that re-derives the numbers in the paper's Table 1 without the paper's recursion or my Lean files. State which input it shares with the paper. Then write 4 deliberately wrong variants that must fail.
LG example `bash research/lg-001/independent/run_all.sh <NEW_DIR>` **[CAPTURED, re-executed for v0.2]**: `checks run: 1230 failed: 0`, `extra checks: 469 failed: 0`, `Ran 18 tests ... OK`, `INDEPENDENT VERIFIER: all executed checks passed (finite evidence only, not proof)`. (`run_all.sh` needs a NEW, nonexistent directory.) A pass proves the identities for the tested range only; write the range down.

## 9. Transfer evidence without contaminating blind reviews (RV-014, RV-030, RV-003)
Build the package from a manifest: every file has a sha256 and a category in {source, specification, fixture, environment, script, command}; there is no category 'report'. A person other than the builder reads every prose file. A keyword scan is supplementary only.
```
python3 -I -S -B tools/evidence_manifest.py build package package.MANIFEST.tsv
grep -rniE "certified|verified|all tests pass|conclusion" package/ | head   # supplementary: hits must be tool names or quotes of the claim under test
```
**A fresh session alone does not make a review blind.** Control and disclose: persistent memory (off or empty), project/account instructions (identical, no conclusions), prior conversation context (none), repositories and files outside the package, and anything you pasted. The reviewer's report states what it received and whether it saw any conclusions. If any channel could carry a conclusion, record a possible leak and label the report NOT BLIND. Give each reviewer a separate output folder; exchange reports only after both are filed. Example (PR #42): the GPT pass was filed after a Claude summary reached it; recorded NOT BLIND, still independent. Keep private manuscripts and personal account identifiers out of shared packages.

## 10. Resolve disagreements with reproducible evidence (RV-031)
Ledger row per finding: id, severity (defect / hardening / style), location, **evidence**, expected vs observed, correction, regression test, status. A defect needs *demonstrable* evidence, which is any of: an executed reproduction command and its output; a counterexample; a derivation of an invalid implication, a circular proof or a missing hypothesis; a quoted mismatch between a manuscript statement and its formal statement. Preferences go to the owner in a separate list. Do not decide by majority of models; re-derive. Worked example (Euler PR #42) [CAPTURED in v0.1]: a missing multiline flag made an axiom-free report valid only as the last log line; a one-line input failed on the unmodified gate and passed after the fix. Mathematical example: the paper says "j = 0" and the Lean statement uses natural subtraction; the evidence is the quoted pair of statements plus the one value where they differ.

## 11. Prepare corrective pull requests (RV-028)
```
git clone <contributor-repo> work && cd work && git checkout <their-head-sha>   # full history, not --depth
git checkout -b corrections
BASE=$(git rev-parse HEAD)      # record the base
# commit(s): defect fixes with regression tests that fail on the unmodified code; hardening in separate, removable commits
git format-patch "$BASE"..HEAD -o "$HOME/series"      # explicit base..head range: any number of commits
ls "$HOME/series"/*.patch
```
Replay on a clean clone: `git am "$HOME/series"/*.patch` (give the absolute path; the patches live outside the clone), then run all tests, and check `git log` shows the contributor's commits unmodified. A referee never pushes or merges. Say "locally prepared patch series" until a remote PR exists. Expected for the LG series [CAPTURED 2026-12-08, cloud copy]: `git am` clean; `Ran 21 tests ... OK (skipped=1)` (the history test skips without full upstream history: on a full clone expect 0 skipped); `Ran 4 tests ... OK`; independent verifier 18 tests.

## 12. Provenance and compliance registers (RV-009, RV-010, RV-033)
Per project, separate files (never combined with another project): COMPLIANCE.tsv (one row per mandatory requirement; gates are metadata), EVIDENCE-REGISTER.tsv, CLAIM_REGISTER.tsv, SESSION-PROVENANCE.tsv. Seal evidence with the manifest utility (A4). Never edit a sealed file; supersede it. Keep superseded baselines as `historical` (LG: 8be1a3d historical, 176e91e candidate) and check them against git history.
**Compliance:** C = P / (P + F + B + R) x 100% over the **applicable** requirements; BLOCKED and NOT_RUN count as not met; NOT_APPLICABLE only for requirements in a jointly approved Applicability Declaration dated before evaluation; zero applicable requirements gives UNDEFINED, never 100%; report only when the mandatory list is AGREED (otherwise `--allow-proposed` gives PROVISIONAL); release-review inputs also need verified evidence, a frozen scope dated before evaluation and a valid findings ledger with no unresolved material finding (the tool never declares certification). Use `tools/compliance_calc.py` (T9). Report four things separately: procedural compliance, mathematical coverage, statement fidelity, reproducibility.

## 13. Recover interrupted sessions (RV-015)
1) Fresh session; paste the session-start prompt. 2) Re-hash the inputs it names; re-run one cheap check. 3) Treat numbers from the old session as UNVERIFIED until re-derived. 4) Continue from STATE.md "next action"; append what changed. If a long command was cut off, rerun it in a NEW output directory.

## 14. Authorize publication only when all mandatory requirements are met (RV-035, RV-037, RV-040)
All must be yes: mandatory list AGREED by both parties; `compliance_calc.py --evidence-root ... --scope-declaration ... --findings-ledger ...` reports `inputs_for_release_review: true` (C = 100% over the applicable set, evidence verified, scope dated before evaluation, valid findings ledger with 0 unresolved material findings) AND the release authorizer has recorded the release decision (the tool never declares certification); pinned replay done by a second party and its log exists (BLOCKED means not met); hashes recorded; rights audit; statement lists scopes and four dimension values per project; both parties signed. Otherwise do not publish a verification claim. Publishing the manuscript itself is a separate decision (RV-035). Zenodo: after publishing compare the live record's files and metadata with your prepared list; a missing file needs a NEW VERSION.

---
# D. Troubleshooting (only items established in our runs)
| Symptom | Cause and fix |
|---|---|
| history test `skipped` or `HISTORICAL BASELINE UNAVAILABLE` | shallow or imported-history clone: use a full clone (`git fetch --unshallow`) |
| `ModuleNotFoundError` under `python3 -I` | `-I` ignores PYTHONPATH and the cwd; load by explicit path (A3) or run without `-I` with PYTHONPATH |
| `no default toolchain configured` from lean | `export ELAN_TOOLCHAIN=leanprover/lean4:<version>` or `elan default <toolchain>` |
| `New empty output directory required` | the script refuses an existing directory: use a new path outside the checkout |
| census compile uses several GB and minutes | observed for `import Mathlib` with a whole-environment census |
| a gate passes on empty input | fail closed: add a test, fix, re-run |
| checker agrees with the paper suspiciously | negative control: change one input and confirm it fails |
| Lean build runs out of disk | needs about 10 GB; use another host; record BLOCKED, never infer |
Removed from v0.1 because their relevance was not established here: generic `git push` HTTP/2 and `.lock` file advice.

# E. Prompts
Referee opening (paste CLAUDE.md or GPT_REFEREE.md first): > You are a referee for the project in the attached package. Work only from these files. Recompute every digest. Label every statement CHECKED / READ / IMPORTED / INFERRED / UNVERIFIED and give the environment for CHECKED. Statuses: PASS, FAIL, BLOCKED, NOT_RUN. Fill the five-dimension table (Independent, Blind, Reproduced, Independently derived, Cross-model) with evidence, and state which memory, project instructions and prior context your session had. Write your own conclusions first. State what you could not access. Do not certify, merge, send or announce.
Session start: > Read STATE.md, CLAUDE.md and registers/*. Summarize current status in 10 lines and list which numbers you will re-verify before relying on them.
Research agent (topic 2), Lean statement-first (topic 5), independent route (topic 8).

# G. What was not executed (v0.4 update)
v0.4 executed on Linux only: fresh `git clone` and `git archive` runs of both projects with and without -O (review/transcripts-*), the strict project check, the training project's Lean files at its declared pin v4.32.0, and `prereq_check.py`. NOT executed: the A1 remote installers (`elan-init.sh`, `elan toolchain install`: they modify the home directory), macOS, the pinned LG replay (BLOCKED: ~10 GB, Dan's tree, Lean 4.34.1), both GitHub workflows (NOT RUN), the history test on a full clone (NOT_RUN), and T7/T8 by another researcher. Older text follows.

macOS: every command (only Linux was used). Installing elan, Mathlib or a Lean toolchain (disk). The pinned Lean replay (BLOCKED). Both GitHub workflows (NOT RUN). `prereq_check.py` on macOS and on a machine with Lean and 10 GB. The referee sessions in T7. T8. The `git am` series on a full clone (the history test skips in the cloud copy). Dan's `verify.js` / `boundary.js` outputs were captured only in v0.1.

# What this guide cannot guarantee
It does not make a result correct. It is not validated until a researcher other than its author completes Part B and reports where they got stuck.
