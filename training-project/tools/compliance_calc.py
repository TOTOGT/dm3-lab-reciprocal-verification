#!/usr/bin/env python3
"""DM3-RV-001 v0.3 compliance calculator (RV-033). Usage:
  compliance_calc.py --mandatory M.tsv --register R.tsv [--applicability A.tsv] --evaluation-start YYYY-MM-DD
                     [--scope-declaration FILE] [--unresolved-material N] [--allow-proposed]
Exit 0 = computed; 1 = INVALID input; 2 = usage. Prints JSON."""
import csv, json, sys, argparse, os, datetime
STATUSES={"PASS","FAIL","BLOCKED","NOT_RUN","NOT_APPLICABLE"}
def rows(path):
    with open(path,newline="") as f: return list(csv.DictReader(f,delimiter="\t"))
def compute(mandatory,register,applicability,eval_start,scope_date,unresolved,allow_proposed=False):
    errs=[]
    ids=[r["id"] for r in mandatory]
    if not ids: errs.append("empty mandatory list")
    if len(set(ids))!=len(ids): errs.append("duplicate ids in mandatory list")
    agreed=all(r.get("status_for_agreement")=="AGREED" for r in mandatory) and bool(mandatory)
    if not agreed and not allow_proposed: errs.append("mandatory list is not AGREED by both parties")
    reg={}
    for r in register:
        rid=r.get("requirement_id","")
        if rid in reg: errs.append("duplicate register row: "+rid)
        reg[rid]=r
    for i in ids:
        if i not in reg: errs.append("missing register row: "+i)
    for k in reg:
        if k not in ids: errs.append("register row for unknown requirement: "+k)
    na_ok={}
    for a in applicability:
        ok=bool(a.get("justification","").strip()) and a.get("approved_by_a")=="Y" and a.get("approved_by_b")=="Y"
        d=a.get("approved_date","")
        try: dd=datetime.date.fromisoformat(d)
        except ValueError: dd=None
        if not ok or dd is None or dd>=eval_start: errs.append("applicability entry not valid (needs justification, both approvals, date before evaluation start): "+a.get("requirement_id",""))
        else: na_ok[a["requirement_id"]]=True
    P=F=B=R=NA=0
    for i in ids:
        r=reg.get(i)
        if not r: continue
        s=r.get("status","")
        if s not in STATUSES: errs.append("bad status %r for %s"%(s,i)); continue
        if s=="PASS" and not r.get("evidence_path","").strip(): errs.append("PASS without evidence: "+i)
        if s=="NOT_APPLICABLE":
            if i not in na_ok: errs.append("NOT_APPLICABLE not in valid applicability declaration: "+i)
            NA+=1; continue
        if i in na_ok and s!="NOT_APPLICABLE": errs.append("declared not applicable but has status "+s+": "+i)
        P+=s=="PASS"; F+=s=="FAIL"; B+=s=="BLOCKED"; R+=s=="NOT_RUN"
    den=P+F+B+R
    out=dict(P=P,F=F,B=B,R=R,NOT_APPLICABLE=NA,denominator=den,errors=errs)
    if errs: out.update(state="INVALID",C=None,certification_ready=False); return out
    if den==0: out.update(state="UNDEFINED",C=None,certification_ready=False); return out
    C=100.0*P/den
    scope_ok=scope_date is not None and scope_date<eval_start
    out.update(C=round(C,4),state="COMPUTED" if agreed else "PROVISIONAL",scope_frozen=scope_ok,unresolved_material=unresolved)
    out["certification_ready"]=bool(agreed and P==den and scope_ok and unresolved==0)
    return out
def main(argv=None):
    ap=argparse.ArgumentParser(); ap.add_argument("--mandatory",required=True); ap.add_argument("--register",required=True)
    ap.add_argument("--applicability"); ap.add_argument("--evaluation-start",required=True); ap.add_argument("--scope-declaration")
    ap.add_argument("--unresolved-material",type=int,default=0); ap.add_argument("--allow-proposed",action="store_true")
    try: a=ap.parse_args(argv)
    except SystemExit: return 2
    ev=datetime.date.fromisoformat(a.evaluation_start)
    scope=None
    if a.scope_declaration and os.path.exists(a.scope_declaration):
        scope=datetime.date.fromtimestamp(0)
        for line in open(a.scope_declaration):
            if line.startswith("date:"): scope=datetime.date.fromisoformat(line.split(":",1)[1].strip())
    out=compute(rows(a.mandatory),rows(a.register),rows(a.applicability) if a.applicability else [],ev,scope,a.unresolved_material,a.allow_proposed)
    print(json.dumps(out,indent=1)); return 1 if out["state"]=="INVALID" else 0
if __name__=="__main__": sys.exit(main())
