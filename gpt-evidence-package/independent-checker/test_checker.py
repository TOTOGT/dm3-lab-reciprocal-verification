"""Regression tests for the independent checker. Run: python3 -m unittest -v test_checker
Each mutation test proves the checker CAN fail (a verifier that cannot fail verifies nothing)."""
import unittest
from fractions import Fraction as Fr
import indep_check as C

class Core(unittest.TestCase):
    def setUp(self):
        self.W3 = C.words(3)
    def H(self, m, kap, W):
        d = sum(kap); return C.interp(C.H_values(m, kap, W[kap], d + 3), d)
    def test_intro_example_LG24(self):
        P = self.H(2, (2, 1), C.words(2))
        for j in range(-6, 7): self.assertEqual(P(j), Fr((j+1)*(j+2)*(2*j+3), 6))
    def test_word_length_is_dimension(self):
        for kap, w in self.W3.items(): self.assertEqual(len(w), sum(kap))
    def test_thm11b_small(self):
        P = self.H(3, (3, 1), self.W3)
        for j in range(1, 4): self.assertEqual(P(-j), (-1)**4 * C.N((3, 1), j))
    def test_table1_row(self):
        P = self.H(3, (3, 2), self.W3)
        self.assertEqual([P(-j) for j in range(1, 6)], [0, 0, -1, -13, -70])
        self.assertEqual([P(-Fr(2*a+1, 2)) for a in range(5)], [Fr(x) for x in ["1/8","0","-1/8","-17/4","-259/8"]])
    def test_lemma41_V(self):
        self.assertEqual(C.V([(0,0),(0,1),(1,1)], [(0,0),(1,1)]), 0)       # 3-chain
        self.assertEqual(C.V([(1,2)], []), 2)                                # isolated off-diagonal box
class Mutations(unittest.TestCase):
    """Each deliberately wrong claim must be detected."""
    def setUp(self): self.W3 = C.words(3)
    def test_parity_free_count_is_rejected(self):
        P = C.interp(C.H_values(3,(3,),self.W3[(3,)],6),3)
        self.assertNotEqual([P(-j) for j in range(1,5)], [-C.count_maps((3,),1,2*j-1,True,False) for j in range(1,5)])
    def test_wrong_half_value_is_rejected(self):
        P = C.interp(C.H_values(3,(3,),self.W3[(3,)],6),3)
        self.assertNotEqual(P(Fr(-1,2)), Fr(1,4))
    def test_wrong_window_is_rejected(self):
        P = C.interp(C.H_values(3,(3,2),self.W3[(3,2)],6),5)
        s = lambda j: (-1)**5 * P(-j)
        self.assertFalse(all(s(j) == 0 for j in range(1, 4)))   # true window is {1,2} not {1,2,3}
    def test_wrong_reduced_word_is_rejected(self):
        bad = list(self.W3[(3,2)])[::-1]
        d = 5; vals = C.H_values(3,(3,2),bad,d+3)
        P = C.interp(vals,d)
        self.assertFalse(all(P(j)==vals[j] for j in range(d+4)) and [P(-j) for j in range(1,6)]==[0,0,-1,-13,-70])
if __name__ == "__main__": unittest.main()
