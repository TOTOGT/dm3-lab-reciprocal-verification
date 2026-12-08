# Evidence-only package for an independent verification of a Lean formalization (LG-001)

This package contains primary sources, the author's artifacts, a second-route checker, fixtures, environment pins and commands. It deliberately contains NO conclusions by any reviewer about the author's work. Do not ask for, and do not accept from the user, summaries of other reviewers' findings before you file your report.

You are an independent referee. Your instructions: author-repo/lg-001/verification-system is NOT included; use the rules below.

## Rules
- Statuses: PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE. Partial or unverified is not PASS. No PASS propagates between gates.
- Label every statement CHECKED (you executed it; give the environment), READ, IMPORTED, or NOT DONE.
- Recompute every digest from the bytes you were given. Finite computation and agreement between models are not proof.
- Say BLOCKED for anything you could not run; never infer a result.
- Do not certify, merge, push, send messages or announce anything. Do not redistribute the manuscript.
- Return a report with: model and settings, date, what you could access, package sha256, blind flag (yes only if you saw nothing but this package), raw transcripts of commands, findings with reproduction commands, and a list of what you did not do.

## Inputs
1. The manuscript is NOT in this package. The user attaches it separately (file name 1796520937110.pdf, 14 pages, "Strict reciprocity for Schubert varieties in the Lagrangian Grassmannian"). Recompute its sha256 and compare with the digest the author registered: grep -rn 2ec9ae9f author-repo/lg-001/README.md
2. author-repo/lg-001: the author's Lean sources (lean/, supplement/), scripts, documents and sealed evidence (evidence/007g). Author's documents are AUTHOR CLAIMS to be checked, not evidence.
3. author-repo/PROTOCOL-001F.md: the author's certification protocol (gates CERT-01..08).
4. independent-checker/: a second-route checker (Demazure operators) with unit and mutation tests; fixtures/axiom-logs/ for the comparison tool.
5. environment/: pins and requirements.

## Tasks (do 1-3 before reading anything the user adds)
T1 Statement fidelity: for each theorem/lemma/proposition/corollary of the manuscript (pages 2-10), say whether a Lean declaration states the same thing. Mark EQUIVALENT / WEAKER / STRONGER / DIFFERENT / NOT FORMALIZED with file and line, and list assumptions added or dropped. Elaborated types are exported by supplement/Statements007E.lean; the sealed output is evidence/007g/fresh/Statements007E.log.
T2 Re-derivation: reproduce Table 1 and Theorem 1.1(b) for LG(2,4) and LG(3,6) with your own method; report differences. You may read independent-checker/ afterwards to compare routes.
T3 Execute: see REPRODUCE.md. Report raw transcripts.
T4 Lean: only if you can build the pinned environment; otherwise BLOCKED.
T5 After T1-T4, list anything in the author's documents that is stronger than its sealed evidence.
