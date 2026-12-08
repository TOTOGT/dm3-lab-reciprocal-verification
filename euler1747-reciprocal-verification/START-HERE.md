# START HERE (one page) — Euler 1747 reciprocal verification
**What this is.** A complete, frozen package so you can run two independent AI-assisted verifications of Euler 1747 under your own control (your Claude, then your GPT), reconcile them and issue your own verdict. You do not need anything from Pablo to begin. Status: **NOT CERTIFIED** — the dm3-lab verification infrastructure has 13 open findings (disclosed; you are told not to rely on its gates).

**The subject.** (A) the Lean theorem `F8Final.euler_1747_unconditional`, repo `TOTOGT/DM3-lab`, commit `46c6cae37e560ddeb5f666eb1a7a27baafd91767`, Lean v4.35.0, Mathlib 56a00585…, RamanujanPetersson dd91d581…; (B) the classical manuscript v13 (frozen). Statement: every positive integer n ≡ 2 (mod 4) is a sum of two positive integers whose prime factors are all ≡ 1 (mod 4). Layers are judged separately.

**Do this, in order.**
1. Check the archive's SHA-256 against the digest Pablo sent you separately; then `sha256sum -c MANIFEST.sha256`.
2. Read `A-FOR-DAN-ONLY/PROTOCOL.md` (2 pages). Do not open `A-FOR-DAN-ONLY/HOLDBACK-…` yet.
3. New Claude session → upload `D-READY-TO-UPLOAD/claude-session-input.zip` → "Follow CLAUDE.md". Collect REPORT.md, COMPLIANCE.tsv, evidence/. Hash and freeze them in `RECONCILIATION-LOG-FREEZE.tsv`.
4. Separate GPT session → upload `D-READY-TO-UPLOAD/gpt-session-input.zip` → "Follow GPT_REFEREE.md". Do not show it Claude's report. Collect and freeze.
5. Reconcile with `RECONCILIATION-TEMPLATE.tsv` (evidence decides). Then open HOLDBACK if you wish to compare with dm3-lab's earlier assessments.
6. Fill `VERDICT-AND-SIGNOFF-TEMPLATE.md`. Status words: PASS / FAIL / BLOCKED / NOT_RUN. If mandatory evidence is incomplete (for example the Lean replay cannot be run), say BLOCKED — do not force PASS or FAIL.

**Needs.** A session that can run Lean 4.35.0 and a large Mathlib-based build (about 10 GB or more; CI needed ~40 min and a checkpoint that GitHub may no longer hold) and read `TOTOGT/DM3-lab` at the commit above. If either is missing, the replay items are BLOCKED; the reading, statement-fidelity, axiom-report and computation items can still be done.

**What is not in the reviewers' package.** dm3-lab's earlier verdicts and assessments (they are in HOLDBACK), the 411-page Euler Illustrated PDF, and any personal data.
**What nobody has done yet.** An independent replay, an audit of the external Ramanujan–Petersson dependency, and external mathematical review. That is what you are being asked to supply.
**Nothing is published or certified by running this.** Public statements need your and Pablo's explicit approval of exact words (see `RECIPROCAL_VERIFICATION.md`).
