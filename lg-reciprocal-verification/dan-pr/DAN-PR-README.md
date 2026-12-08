# Dan-facing change set for thinkthoughts/rlt, research/lg-001 (locally prepared patch series)

STATUS: a locally prepared 4-patch series. NO pull request exists on GitHub for it. Nothing has been pushed. It becomes a PR only when someone with credentials pushes a branch and opens it; this note must not be quoted as "PR opened" until that remote PR exists and its URL is recorded here.

Base: thinkthoughts/rlt at ef4a99aa58a9c7a94dca1befa6a72db6a81031de. Tested by dm3-lab on a fresh clone of that commit: `git am` of the series succeeded; test_replay_checks.py `Ran 21 tests ... OK` (1 test, the real-manifest-vs-real-history check, SKIPS unless the clone has the full upstream history; in dm3-lab's cloud copy it skipped, so that check is not evidenced there. Run it on a full clone and expect 0 skipped); supplement/test_preflight_007f.py `Ran 4 tests ... OK`; independent/run_all.sh ended `INDEPENDENT VERIFIER: all executed checks passed`. The author has not run it; the series has not been reviewed by Dan.

| Patch | Content |
|---|---|
| 0001 LG-1 | manifest and replay_checks keep both baselines: 8be1a3d historical (original blobs, verified against git history) and 176e91e candidate (current tree and sealed evidence). 5 new tests. Dan decides whether to adopt |
| 0002 LG-2 | preflight_007f.py takes an optional MATHLIB_ROOT; replay_007f.sh passes it. 4 tests. The sealed dependency-preflight.json is unchanged; a re-run in the real environment is needed to re-seal |
| 0003 | independent Demazure-route verifier, 9 checker tests (4 mutations), strict axiom-log comparer with 9 tests |
| 0004 | verification-system/: ONBOARDING, CLAUDE.md, GPT_REFEREE.md, REPLAY-PINNED.md, LG-3 status-reconciliation proposal (text only; his RESEARCH-STATUS.md is not edited), registers (LG-COMPLIANCE, EVIDENCE-REGISTER, CLAIM_REGISTER), proposed CI workflow (NOT RUN), dm3-lab evidence from a NON-pinned toolchain |

Apply (clean clone with full history). The patches live OUTSIDE the clone; set SERIES to the absolute path of the extracted `series/` directory:
```
mkdir -p ~/lgwork && cd ~/lgwork && tar xzf /path/to/lg-pr-series-v0.3.tgz     # creates ~/lgwork/series
SERIES="$HOME/lgwork/series"; ls "$SERIES"/*.patch     # must list 4 files
git clone https://github.com/thinkthoughts/rlt.git && cd rlt                    # full history, not --depth
git checkout ef4a99aa58a9c7a94dca1befa6a72db6a81031de
git checkout -b dm3-lab/lg-verification-v0.3
git am "$SERIES"/*.patch
python3 -I -S -B research/lg-001/test_replay_checks.py   # expect: Ran 21 tests, OK, 0 skipped
python3 -I -S -B -O research/lg-001/test_replay_checks.py # same result with -O (no assert statements exist in the gates)
```
Not done and not claimed: pinned Lean replay; Dan's review or acceptance of the shared policies; any compliance PASS. Suggested PR description (use only once a remote PR is actually opened): "Additive verification infrastructure proposed by dm3-lab: keep-both-baselines manifest (LG-1), preflight Mathlib-root fix (LG-2), an independent Demazure-route verifier with mutation tests, and a verification-system directory. No Lean source or sealed evidence is modified. Status: PROPOSED; no certification."
