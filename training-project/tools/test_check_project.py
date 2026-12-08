import unittest, importlib.util, pathlib, tempfile, shutil
HERE=pathlib.Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("cp",HERE/"check_project.py"); cp=importlib.util.module_from_spec(spec); spec.loader.exec_module(cp)
TEMPLATE=HERE.parent
class T(unittest.TestCase):
    def fresh(self):
        d=pathlib.Path(tempfile.mkdtemp())/"p"; shutil.copytree(TEMPLATE,d,ignore=shutil.ignore_patterns("__pycache__")); return d
    def test_template_passes_without_running_tests(self): self.assertEqual(cp.check(str(self.fresh()),run_tests=False),[])
    def test_each_required_item_missing_is_detected(self):
        for rel in ["VERIFICATION_SPEC.md","CLAUDE.md","GPT_REFEREE.md","PINS.txt","STATE.md","run_tests.py","registers/CLAIM_REGISTER.tsv","registers/COMPLIANCE.tsv","registers/SESSION-PROVENANCE.tsv"]:
            d=self.fresh(); (d/rel).unlink(); self.assertTrue(cp.check(str(d),run_tests=False),rel+" not detected")
    def test_missing_pin_key_detected(self):
        d=self.fresh(); (d/"PINS.txt").write_text("candidate_commit=\n"); self.assertTrue(cp.check(str(d),run_tests=False))
    def test_bad_register_header_detected(self):
        d=self.fresh(); (d/"registers/COMPLIANCE.tsv").write_text("wrong\n"); self.assertTrue(cp.check(str(d),run_tests=False))
if __name__=="__main__": unittest.main()
