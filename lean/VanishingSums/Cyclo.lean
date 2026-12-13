import VanishingSums.Poly
import VanishingSums.Data
/-!
Phi_210 is identified by the Moebius product formula
  Phi_n * prod_{mu(n/d) = -1} (x^d - 1) = prod_{mu(n/d) = +1} (x^d - 1),
checked by exact integer polynomial multiplication in the kernel.
For n = 210 = 2*3*5*7 the divisors d with mu(210/d) = +1 are those with an
even number of prime factors missing.
-/
namespace VanishingSums

def prodList (ds : List Nat) : Poly := ds.foldl (fun acc d => pmul acc (xm1 d)) [1]

/-- d | 210 with mu(210/d) = +1 : 210/d has an even number of prime factors. -/
def posDivs : List Nat := [210, 35, 21, 15, 14, 10, 6, 1]  -- 210/d in {1,6,10,14,15,21,35,210}
/-- d | 210 with mu(210/d) = -1. -/
def negDivs : List Nat := [105, 70, 42, 30, 7, 5, 3, 2]  -- 210/d in {2,3,5,7,30,42,70,105}

def phi210 : Poly := phiCoeffs

/-- Phi_210 satisfies the Moebius identity: it is the cyclotomic polynomial of order 210. -/
theorem phi210_moebius : pmul phi210 (prodList negDivs) = prodList posDivs := by
  decide +kernel

theorem phi210_degree : phi210.length = 49 := by decide +kernel

theorem phi210_monic : phi210.getLast? = some 1 := by decide +kernel

end VanishingSums
