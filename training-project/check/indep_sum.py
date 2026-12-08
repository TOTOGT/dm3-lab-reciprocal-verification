"""Independent computational check for S-01: 1+2+...+n == n(n+1)/2.
Route: direct summation with exact integers/Fractions; shares NO code with the Lean file. Shared input: the statement itself.
Evidence class: EXACT_SYMBOLIC (integers/Fractions; no floats). Range: 0 <= n <= N (default 500). Finite evidence, not proof."""
from fractions import Fraction
def direct(n): return sum(range(1,n+1))
def closed(n): return Fraction(n*(n+1),2)
FORMULAS={"correct":closed,"wrong_n2_over_2":lambda n:Fraction(n*n,2),"wrong_n_nminus1_over_2":lambda n:Fraction(n*(n-1),2),"wrong_off_by_one":lambda n:Fraction((n+1)*(n+2),2)}
def run(formula,N=500):
    """Returns the list of n in [0,N] where the formula disagrees with direct summation."""
    return [n for n in range(N+1) if Fraction(direct(n))!=formula(n)]
if __name__=="__main__":
    bad=run(closed); print("checks run:",501,"failed:",len(bad)); raise SystemExit(1 if bad else 0)
