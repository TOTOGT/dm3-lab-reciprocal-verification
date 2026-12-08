#!/usr/bin/env python3
"""Compare two Lean `#print axioms` logs (public reports) or two census TSVs
(LG007D format: tag<TAB>module<TAB>name<TAB>axioms). Strict: exits 1 on any name
or axiom-set difference, on any non-standard axiom, on duplicate names, or on an
empty input. Usage: compare_axiom_logs.py reports A B | census A B"""
import re, sys
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
def parse_reports(text):
    out = {}
    for m in re.finditer(r"^'([^']+)' (?:depends on axioms: \[([^\]\n]*)\]|does not depend on any axioms)[ \t\r]*$", text, re.M):
        if m.group(1) in out: raise ValueError("duplicate report: " + m.group(1))
        out[m.group(1)] = frozenset(x.strip() for x in (m.group(2) or "").split(",") if x.strip())
    return out
def parse_census(text):
    out = {}
    for ln in text.splitlines():
        p = ln.split("\t")
        if len(p) >= 3 and p[0].startswith("LG007D"):
            if p[2] in out: raise ValueError("duplicate record: " + p[2])
            out[p[2]] = frozenset(x for x in (p[3].split(",") if len(p) > 3 else []) if x)
    return out
def compare(a, b):
    errs = []
    if not a or not b: errs.append("EMPTY INPUT")
    if set(a) != set(b): errs.append("NAME SET DIFFERS: only A=%d only B=%d" % (len(set(a)-set(b)), len(set(b)-set(a))))
    for k in sorted(set(a) & set(b)):
        if a[k] != b[k]: errs.append("AXIOMS DIFFER %s: %s vs %s" % (k, sorted(a[k]), sorted(b[k])))
    for tag, d in (("A", a), ("B", b)):
        for k, v in d.items():
            if not v <= ALLOWED: errs.append("NON-STANDARD AXIOM (%s) %s: %s" % (tag, k, sorted(v - ALLOWED)))
    return errs
if __name__ == "__main__":
    mode, fa, fb = sys.argv[1:4]
    f = parse_reports if mode == "reports" else parse_census
    try:
        a, b = f(open(fa).read()), f(open(fb).read())
        errs = compare(a, b)
    except ValueError as exc:
        print("FAIL", exc); sys.exit(1)
    print("A=%d B=%d" % (len(a), len(b)), "FAIL" if errs else "MATCH")
    for e in errs[:20]: print(" ", e)
    sys.exit(1 if errs else 0)
