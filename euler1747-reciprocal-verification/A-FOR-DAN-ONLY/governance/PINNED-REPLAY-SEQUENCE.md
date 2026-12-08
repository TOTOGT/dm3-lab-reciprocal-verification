# Pinned replay: complete copy-ready sequence (LG; NOT RUN by dm3-lab: the cloud sandbox has under 1 GB free)
Pins (author's): Lean leanprover/lean4:v4.34.1; Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612; candidate 176e91e6a9bdfef516439966e49e882186cc7b49. Needs: full git history, ~10 GB, 8 GB RAM, network.
```
# 0. prerequisites
python3 -I -S -B tools/prereq_check.py --lean
# 1. exact toolchain
export PATH="$HOME/.elan/bin:$PATH"; elan toolchain install leanprover/lean4:v4.34.1; elan run leanprover/lean4:v4.34.1 lean --version
# 2. clean checkout at the candidate commit, full history
git clone https://github.com/thinkthoughts/rlt.git && cd rlt && git checkout 176e91e6a9bdfef516439966e49e882186cc7b49
test "$(git rev-parse --is-shallow-repository)" = false && test -z "$(git status --porcelain)"
# 3. NEW external evidence dir (must not exist; outside the checkout); logs outside it
mkdir -p "$HOME/replays/logs"; OUT="$HOME/replays/lg-$(date +%Y%m%d-%H%M)"; test ! -e "$OUT"
# 4. tests both ways
cd research/lg-001 && python3 -I -S -B test_replay_checks.py && python3 -I -S -B -O test_replay_checks.py     # expect 0 skipped
# 5. the author's one-shot replay (clones Mathlib at the pin, builds, audits)
bash verify-all.sh "$(git rev-parse HEAD)" "$OUT" 2>&1 | tee "$HOME/replays/logs/verify-all.log"
# 6. dependency check: Mathlib at the pin; manifests unchanged
git -C "$OUT/mathlib" rev-parse HEAD   # must print d13f23b7...
# 7. independent verifier and strict axiom comparisons (needs the LG-1/LG-2/series applied for the independent/ files)
bash independent/run_all.sh "$HOME/replays/indep-$(date +%Y%m%d-%H%M)"
python3 independent/compare_axiom_logs.py reports "$OUT"/<Audit007C log> evidence/007g/fresh/Audit007C.log
python3 independent/compare_axiom_logs.py census  "$OUT"/<Audit007D log> evidence/007g/fresh/Audit007D.log
# 8. seal
python3 -I -S -B /path/to/starter-template/tools/evidence_manifest.py build "$OUT" "$OUT.MANIFEST.tsv"
```
Acceptance: step 5 exit 0; both comparisons print MATCH; 18 verifier tests; 0 skipped in step 4; every raw log kept. If the environment cannot be built: record BLOCKED, keep logs, never infer.
