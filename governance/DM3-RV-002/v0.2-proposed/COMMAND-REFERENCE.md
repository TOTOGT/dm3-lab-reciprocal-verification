# DM3-RV-002 one-page command reference (v0.2, PROPOSED). Linux/macOS. Tested on Linux only.
| Task | Command |
|---|---|
| Prerequisites | `python3 -I -S -B tools/prereq_check.py [--lean]` |
| New project | `cp -r starter-template myproject && cd myproject && git init && python3 -I -S -B tools/check_project.py .` |
| All project tests (fail-closed) | `python3 -I -S -B run_tests.py` and again with `-O` |
| Any single test file | `python3 -I -S -B path/test_x.py` (siblings loaded by explicit path; PYTHONPATH is ignored by -I) |
| Bare-assert audit | `grep -rnE "^\s*assert\b" --include=*.py . \| grep -v "self\."` (must print nothing for gate code) |
| Seal evidence | `python3 -I -S -B tools/evidence_manifest.py build DIR MANIFEST` ; `... verify DIR MANIFEST` |
| Hash a file | Linux `sha256sum f` ; macOS `shasum -a 256 f` |
| Lean statement + axioms | add `#print axioms Ns.thm`; `lean File.lean` (pinned toolchain) |
| Compare axiom logs | `python3 independent/compare_axiom_logs.py reports\|census A.log B.log` |
| Independent LG verifier | `bash research/lg-001/independent/run_all.sh NEW_DIR` |
| Compliance | `python3 -I -S -B tools/compliance_calc.py --mandatory M.tsv --register R.tsv --evaluation-start YYYY-MM-DD --scope-declaration S.txt [--applicability A.tsv] [--unresolved-material N] [--allow-proposed]` |
| Patch series | `BASE=$(git rev-parse HEAD)`; commit; `git format-patch "$BASE"..HEAD -o ABS_DIR`; replay `git am ABS_DIR/*.patch` |
| Pinned LG replay | `bash research/lg-001/verify-all.sh <full commit> NEW_EXTERNAL_DIR` (needs ~10 GB, full history; NOT RUN by us) |
Rules: BLOCKED/NOT_RUN/skipped never counts as met. Fresh session is not blind. Non-pinned toolchain = supporting evidence. No "verified/certified/complete/100%" until the manual's conditions hold.
