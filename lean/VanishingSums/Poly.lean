/-!
Integer polynomials as coefficient lists (lowest degree first), with exact
addition, multiplication and Horner evaluation.  No Mathlib.
-/
namespace VanishingSums

abbrev Poly := List Int

def padd : Poly → Poly → Poly
  | [], b => b
  | a, [] => a
  | x :: xs, y :: ys => (x + y) :: padd xs ys

def smul (c : Int) (p : Poly) : Poly := p.map (c * ·)

def pmul : Poly → Poly → Poly
  | [], _ => []
  | a :: as, b => padd (smul a b) (0 :: pmul as b)

/-- Horner evaluation at an integer point. -/
def eval (g : Int) : Poly → Int
  | [] => 0
  | c :: cs => c + g * eval g cs

/-- The monomial x^k. -/
def mono (k : Nat) : Poly := List.replicate k 0 ++ [1]

/-- x^d - 1. -/
def xm1 (d : Nat) : Poly := (-1 : Int) :: (List.replicate (d - 1) 0 ++ [1])

/-- The polynomial sum of x^k over a list of exponents. -/
def polyOf (ks : List Nat) : Poly := ks.foldr (fun k acc => padd (mono k) acc) []

theorem padd_nil_right (a : Poly) : padd a [] = a := by
  cases a <;> rfl

theorem eval_padd (g : Int) : ∀ a b : Poly, eval g (padd a b) = eval g a + eval g b
  | [], b => by simp [padd, eval]
  | x :: xs, [] => by simp [padd, eval]
  | x :: xs, y :: ys => by
      simp only [padd, eval, eval_padd g xs ys]
      grind

theorem eval_smul (g c : Int) : ∀ p : Poly, eval g (smul c p) = c * eval g p
  | [] => by simp [smul, eval]
  | x :: xs => by
      have ih := eval_smul g c xs
      simp only [smul, List.map_cons, eval] at ih ⊢
      rw [ih]; grind

theorem eval_pmul (g : Int) : ∀ a b : Poly, eval g (pmul a b) = eval g a * eval g b
  | [], b => by simp [pmul, eval]
  | x :: xs, b => by
      have ih := eval_pmul g xs b
      simp only [pmul, eval_padd, eval_smul, eval, ih]
      grind

theorem eval_replicate_zero_append (g : Int) : ∀ (k : Nat) (p : Poly),
    eval g (List.replicate k 0 ++ p) = g ^ k * eval g p
  | 0, p => by simp
  | k + 1, p => by
      have ih := eval_replicate_zero_append g k p
      simp only [List.replicate_succ, List.cons_append, eval, ih]
      grind

theorem eval_mono (g : Int) (k : Nat) : eval g (mono k) = g ^ k := by
  simp [mono, eval_replicate_zero_append, eval]

theorem eval_polyOf (g : Int) : ∀ ks : List Nat,
    eval g (polyOf ks) = (ks.map (fun k => g ^ k)).sum
  | [] => by simp [polyOf, eval]
  | k :: ks => by
      have ih := eval_polyOf g ks
      simp only [polyOf, List.foldr_cons] at ih ⊢
      rw [eval_padd, eval_mono, ih]
      simp

end VanishingSums
