import unittest, datetime, importlib.util, pathlib
p=pathlib.Path(__file__).resolve().parent/"compliance_calc.py"
s=importlib.util.spec_from_file_location("cc",p); cc=importlib.util.module_from_spec(s); s.loader.exec_module(cc)
D=datetime.date
def M(n,st="AGREED"): return [dict(id="R%d"%i,status_for_agreement=st) for i in range(n)]
def R(sts): return [dict(requirement_id="R%d"%i,status=s,evidence_path="e" if s=="PASS" else "") for i,s in enumerate(sts)]
EV=D(2026,12,10); SC=D(2026,12,9)
class T(unittest.TestCase):
    def test_all_pass_ready(self):
        o=cc.compute(M(3),R(["PASS"]*3),[],EV,SC,0); self.assertEqual((o["state"],o["C"],o["certification_ready"]),("COMPUTED",100.0,True))
    def test_blocked_and_notrun_count_as_not_met(self):
        o=cc.compute(M(4),R(["PASS","BLOCKED","NOT_RUN","FAIL"]),[],EV,SC,0); self.assertEqual(o["C"],25.0); self.assertFalse(o["certification_ready"])
    def test_empty_applicable_set_is_undefined_not_100(self):
        ap=[dict(requirement_id="R0",justification="x",approved_by_a="Y",approved_by_b="Y",approved_date="2026-12-01")]
        o=cc.compute(M(1),R(["NOT_APPLICABLE"]),ap,EV,SC,0); self.assertEqual((o["state"],o["C"],o["certification_ready"]),("UNDEFINED",None,False))
    def test_na_needs_declaration(self):
        o=cc.compute(M(2),R(["PASS","NOT_APPLICABLE"]),[],EV,SC,0); self.assertEqual(o["state"],"INVALID")
    def test_na_declared_after_evaluation_start_rejected(self):
        ap=[dict(requirement_id="R1",justification="x",approved_by_a="Y",approved_by_b="Y",approved_date="2026-12-10")]
        self.assertEqual(cc.compute(M(2),R(["PASS","NOT_APPLICABLE"]),ap,EV,SC,0)["state"],"INVALID")
    def test_na_needs_both_approvals_and_justification(self):
        for ap in ([dict(requirement_id="R1",justification="x",approved_by_a="Y",approved_by_b="N",approved_date="2026-12-01")],
                   [dict(requirement_id="R1",justification="",approved_by_a="Y",approved_by_b="Y",approved_date="2026-12-01")]):
            self.assertEqual(cc.compute(M(2),R(["PASS","NOT_APPLICABLE"]),ap,EV,SC,0)["state"],"INVALID")
    def test_valid_na_excluded_from_denominator(self):
        ap=[dict(requirement_id="R1",justification="no geometry",approved_by_a="Y",approved_by_b="Y",approved_date="2026-12-01")]
        o=cc.compute(M(2),R(["PASS","NOT_APPLICABLE"]),ap,EV,SC,0); self.assertEqual((o["denominator"],o["C"]),(1,100.0))
    def test_proposed_list_refused_or_provisional(self):
        self.assertEqual(cc.compute(M(2,"PROPOSED"),R(["PASS"]*2),[],EV,SC,0)["state"],"INVALID")
        o=cc.compute(M(2,"PROPOSED"),R(["PASS"]*2),[],EV,SC,0,True); self.assertEqual(o["state"],"PROVISIONAL"); self.assertFalse(o["certification_ready"])
    def test_duplicate_missing_unknown_rows(self):
        self.assertEqual(cc.compute(M(2),R(["PASS"]),[],EV,SC,0)["state"],"INVALID")
        self.assertEqual(cc.compute(M(1),R(["PASS","PASS"]),[],EV,SC,0)["state"],"INVALID")
        self.assertEqual(cc.compute(M(1),R(["PASS"])+R(["PASS"]),[],EV,SC,0)["state"],"INVALID")
    def test_pass_needs_evidence(self):
        r=R(["PASS"]); r[0]["evidence_path"]=""; self.assertEqual(cc.compute(M(1),r,[],EV,SC,0)["state"],"INVALID")
    def test_bad_status_word(self):
        self.assertEqual(cc.compute(M(1),R(["PARTIAL"]),[],EV,SC,0)["state"],"INVALID")
    def test_certification_needs_scope_and_no_material_findings(self):
        self.assertFalse(cc.compute(M(1),R(["PASS"]),[],EV,None,0)["certification_ready"])
        self.assertFalse(cc.compute(M(1),R(["PASS"]),[],EV,D(2026,12,11),0)["certification_ready"])
        self.assertFalse(cc.compute(M(1),R(["PASS"]),[],EV,SC,1)["certification_ready"])
    def test_empty_mandatory_list(self):
        self.assertEqual(cc.compute([],[],[],EV,SC,0)["state"],"INVALID")
if __name__=="__main__": unittest.main()
