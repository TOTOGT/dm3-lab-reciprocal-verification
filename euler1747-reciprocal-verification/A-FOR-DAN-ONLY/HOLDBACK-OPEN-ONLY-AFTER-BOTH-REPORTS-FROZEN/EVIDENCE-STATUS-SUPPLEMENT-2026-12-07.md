# Evidence-status supplement to Certification Protocol v0.3 (dated 2026-12-07)
Protocol v0.3 text is unchanged. This supplement only records evidence completed since circulation.
1. Receipt integrity (CHECKED): four GitHub artifacts (R10 evidence 16084811112, R10 receipt 16085436514, R9 receipt 16070785910, R6 receipt 16026898217) re-hashed; SHA-256 equals GitHub digests; zip tests OK. R9 receipt is distinct from the run-8 receipt.
2. Control C (CHECKED): gate source read; genuine output passes; six doctored variants (missing control C report; cheat axiom not visible; extra axiom; missing control A marker; missing B marker; sorry) all rejected, each with a specific reason. This tests the gate, not the mathematics.
3. Incident (recorded): an existing downloaded receipt was overwritten during retrieval; recovery identity is INFERRED (size match) and remains INFERRED.
4. Label use: CHECKED names evidence inspected; READ = read only; OUTSTANDING = independent replay, RP dependency audit, external mathematical review.
5. R9 vs R10: Final theorem files byte-identical; R9 failed on the multi-process harness timeout; R10 single-process harness passed.
6. Run #11 PREFLIGHT_REJECTED on main: the branch guard worked; not a certification event.
