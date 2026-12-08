#!/usr/bin/env python3
"""RV-006-M1 check: verifies a project directory has the 7 template items and that its test runner exits 0 (with and without -O).
Usage: python3 -I -S -B tools/check_project.py PROJECT_DIR   Exit 0 = ok, 1 = missing/failed."""
import sys, os, subprocess
REQ_FILES=["VERIFICATION_SPEC.md","CLAUDE.md","GPT_REFEREE.md","PINS.txt","STATE.md","run_tests.py"]
REQ_REG={"CLAIM_REGISTER.tsv":"id\t","COMPLIANCE.tsv":"requirement_id\t","EVIDENCE-REGISTER.tsv":"path\t","FINDINGS-LEDGER.tsv":"id\t","SESSION-PROVENANCE.tsv":"session_id\t"}
REQ_DIRS=["lean","fixtures","evidence/sealed","manuscripts","tools"]
def check(d,run_tests=True):
    errs=[]
    for f in REQ_FILES:
        p=os.path.join(d,f)
        if not os.path.isfile(p) or os.path.getsize(p)==0: errs.append("missing or empty: "+f)
    for f,hdr in REQ_REG.items():
        p=os.path.join(d,"registers",f)
        if not os.path.isfile(p): errs.append("missing register: "+f)
        elif not open(p).readline().startswith(hdr): errs.append("bad register header: "+f)
    for x in REQ_DIRS:
        if not os.path.isdir(os.path.join(d,x)): errs.append("missing directory: "+x)
    if os.path.isfile(os.path.join(d,"PINS.txt")):
        keys=[l.split("=")[0] for l in open(os.path.join(d,"PINS.txt")) if "=" in l]
        for k in ("candidate_commit","lean_toolchain","mathlib_commit"):
            if k not in keys: errs.append("PINS.txt lacks key: "+k)
    if run_tests and not errs:
        for flag in ([],["-O"]):
            r=subprocess.run([sys.executable,"-I","-S","-B"]+flag+[os.path.join(d,"run_tests.py")],cwd=d,capture_output=True,text=True)
            if r.returncode!=0: errs.append("run_tests.py failed (flags %s): %s"%(flag,(r.stdout+r.stderr)[-300:]))
    return errs
if __name__=="__main__":
    if len(sys.argv)!=2: print(__doc__); sys.exit(2)
    e=check(sys.argv[1]); [print("FAIL:",x) for x in e]; print("PROJECT CHECK","FAIL" if e else "OK"); sys.exit(1 if e else 0)
