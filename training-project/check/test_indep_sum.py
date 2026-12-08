"""Run: python3 -I -S -B [-O] check/test_indep_sum.py   (isolated mode: siblings are loaded by explicit path, not via PYTHONPATH)"""
import unittest, importlib.util, pathlib
HERE=pathlib.Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("indep_sum",HERE/"indep_sum.py"); M=importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
class T(unittest.TestCase):
    def test_correct_formula_passes(self): self.assertEqual(M.run(M.FORMULAS["correct"]),[])
    def test_every_mutation_is_detected(self):
        for k,f in M.FORMULAS.items():
            if k!="correct": self.assertTrue(M.run(f),k+" was NOT detected: the checker cannot fail")
    def test_small_values(self): self.assertEqual([M.direct(n) for n in range(5)],[0,1,3,6,10])
    def test_no_float_in_correct_route(self): self.assertIsInstance(M.closed(7),M.Fraction)
if __name__=="__main__": unittest.main()
