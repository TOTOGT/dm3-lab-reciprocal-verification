# PROTOCOL — how to run the Euler 1747 reciprocal verification (Dan's operating procedure)
Status: operational protocol, edition 1, 2026-12-08. NOT CERTIFIED infrastructure; see `infrastructure-disclosure/`. You control both sessions and all evidence. dm3-lab has no role in your sessions.

## Roles and folders
- `B-REVIEWER-INPUT/` — the frozen research package. Identical for both verifiers. Contains no dm3-lab verdicts.
- `C-ROLE-FILES/CLAUDE.md` and `GPT_REFEREE.md` — one per verifier.
- `D-READY-TO-UPLOAD/` — claude-session-input.zip and gpt-session-input.zip (B + the matching role file, identical B content; hashes in this archive's manifest).
- THIS folder (`A-FOR-DAN-ONLY`) — never give it to a verifier before both reports are frozen. `HOLDBACK-...` holds dm3-lab's earlier assessments; open it only after both reports are frozen.

## Steps
1. **Verify the archive.** Compare the SHA-256 of the archive you received with the digest Pablo gave you by a separate channel. Then `sha256sum -c MANIFEST.sha256`.
2. **Claude session.** Open a FRESH Claude session. Supply the contents of `claude-session-input.zip` (or the B folder and CLAUDE.md) and tell it to follow CLAUDE.md. Do not supply anything from A or HOLDBACK. Give it the tools it needs (Lean toolchain, disk, network) or let it report BLOCKED.
3. **Claude report.** Collect REPORT.md, COMPLIANCE.tsv, evidence/. Freeze it: record `sha256sum` of every file in `RECONCILIATION-LOG-FREEZE.tsv` with the time. Do not edit afterwards.
4. **GPT session.** Open a SEPARATE GPT session. Supply `gpt-session-input.zip` and GPT_REFEREE.md. Do not supply Claude's report or conclusions.
5. **GPT execution.** Same requirements. Collect and freeze its report the same way.
6. **Reconcile.** Only after BOTH reports are frozen: compare requirement by requirement using `RECONCILIATION-TEMPLATE.tsv`. For each discrepancy, re-run the disputed step yourself or ask the verifier that disagrees to show its raw evidence; settle by evidence, not by authority. Record every resolution and the evidence. Unresolved items stay UNRESOLVED. You may then open the HOLDBACK folder and note where dm3-lab's earlier assessments differ from yours (record, do not adopt).
7. **Verdict and sign-off.** Fill `VERDICT-AND-SIGNOFF-TEMPLATE.md` per layer. Use PASS, FAIL, BLOCKED, NOT_RUN. A single PASS requires every mandatory requirement of that layer PASS after reconciliation. Sign only what you have seen evidence for.

## Rules for the whole run
Use PASS/FAIL/BLOCKED/NOT_RUN consistently; never force a binary verdict when mandatory evidence is incomplete. Preserve every raw output. Work on copies; keep the received archive unchanged. Nothing is published, pushed, tagged or merged by this protocol. Do not describe either layer as certified.

## Mandatory minimum for a Layer A PASS
A-01..A-09 and P-01..P-06 all PASS in the reconciled record, including an executed Lean replay (A-07) and your own `#print axioms` (A-03). If the replay cannot be run, Layer A is INCOMPLETE (BLOCKED), not PASS.
