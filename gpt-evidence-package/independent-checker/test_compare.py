import unittest, compare_axiom_logs as c
G = "'A.x' depends on axioms: [propext, Quot.sound]\n'A.y' does not depend on any axioms\n"
class T(unittest.TestCase):
    def test_match(self): self.assertEqual(c.compare(c.parse_reports(G), c.parse_reports(G)), [])
    def test_axiom_difference(self):
        h = G.replace("propext, Quot.sound", "propext")
        self.assertTrue(c.compare(c.parse_reports(G), c.parse_reports(h)))
    def test_missing_name(self):
        self.assertTrue(c.compare(c.parse_reports(G), c.parse_reports(G.splitlines()[0])))
    def test_nonstandard_axiom(self):
        h = "'A.x' depends on axioms: [propext, sorryAx]\n'A.y' does not depend on any axioms\n"
        self.assertTrue(any("NON-STANDARD" in e for e in c.compare(c.parse_reports(h), c.parse_reports(h))))
    def test_axiom_free_not_last_line(self):  # the F-1 class of bug
        self.assertEqual(len(c.parse_reports(G)), 2)
    def test_empty_rejected(self): self.assertTrue(c.compare({}, {}))
    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError): c.parse_reports(G + G)
    def test_census(self):
        t = "LG007D\tM\tA.x\tpropext\nLG007D\tM\tA.y\t\n"
        self.assertEqual(len(c.parse_census(t)), 2); self.assertEqual(c.compare(c.parse_census(t), c.parse_census(t)), [])
    def test_cli_duplicate_is_clean_fail(self):
        import subprocess, sys, tempfile, os
        d = tempfile.mkdtemp(); p = os.path.join(d, "dup.log"); open(p, "w").write(G + G)
        r = subprocess.run([sys.executable, "-B", c.__file__, "reports", p, p], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1); self.assertIn("FAIL", r.stdout); self.assertNotIn("Traceback", r.stderr)
if __name__ == "__main__": unittest.main()
