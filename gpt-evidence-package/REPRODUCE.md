# Commands (run from the package root; use a scratch copy)
## Digests and pins
sha256sum 1796520937110.pdf            # the user attaches this file
sha256sum -c author-repo/lg-001/evidence/007g/SHA256SUMS     # run inside author-repo/lg-001/evidence/007g if paths are relative
## Author's finite checks
node author-repo/lg-001/verify.js
node author-repo/lg-001/supplement/boundary.js
## Author's verifier tests (history-dependent tests cannot run without git history; report any failure and its message)
python3 -I -S -B -O author-repo/lg-001/test_replay_checks.py
## Second-route checker
mkdir -p /tmp/ic && cd independent-checker && PYTHONPATH=. python3 -B indep_check.py && PYTHONPATH=. python3 -B indep_check2.py && PYTHONPATH=. python3 -B -m unittest test_checker test_compare
## Axiom-log comparison tool on fixtures (expected: good.log vs good.log MATCH; others fail with a reason)
python3 independent-checker/compare_axiom_logs.py reports fixtures/axiom-logs/good.log fixtures/axiom-logs/good.log
for f in nonstandard duplicate missing-names empty near-miss-two-spaces; do python3 independent-checker/compare_axiom_logs.py reports fixtures/axiom-logs/good.log fixtures/axiom-logs/$f.log; done
## Pinned Lean replay (only with the environment in environment/ENVIRONMENT-REQUIRED.txt)
## see author-repo/lg-001/verify-all.sh and supplement/replay_007f.sh; they need a git clone of the author's repository at the pinned commit.
## Compare your regenerated logs with the sealed ones
python3 independent-checker/compare_axiom_logs.py reports <yours>/Audit007C.log author-repo/lg-001/evidence/007g/fresh/Audit007C.log
python3 independent-checker/compare_axiom_logs.py census  <yours>/Audit007D.log author-repo/lg-001/evidence/007g/fresh/Audit007D.log
