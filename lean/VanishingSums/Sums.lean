import VanishingSums.Poly
import VanishingSums.Cyclo
/-!
Vanishing (exact divisibility by Phi_210 in Z[x]) and minimality (a mod p
evaluation certificate for every proper nonempty subset).
-/
namespace VanishingSums

/-- Phi_210 divides the polynomial: there is an integer polynomial Q with Phi_210 * Q = P. -/
def PhiDvd (P : Poly) : Prop := ∃ Q : Poly, pmul phi210 Q = P

/-- All sublists (as exponent lists) of a list. -/
def subs : List Nat → List (List Nat)
  | [] => [[]]
  | x :: xs => subs xs ++ (subs xs).map (x :: ·)

/-- A weight-w sum of 210-th roots of unity vanishes iff Phi_210 divides its polynomial
(the passage between the two uses irreducibility of Phi_210, a classical fact not reproved here). -/
def Vanishes (ks : List Nat) : Prop := PhiDvd (polyOf ks)

/-- Minimal vanishing: vanishes, and no proper nonempty sub-multiset vanishes (indexed by sublists). -/
def MinimalVanishing (ks : List Nat) : Prop :=
  Vanishes ks ∧ ∀ T, T.Sublist ks → T ≠ [] → T.length < ks.length → ¬ Vanishes T

/-- Evaluation of Phi_210 at an integer is divisible by p. -/
def RootModP (p g : Nat) : Prop := eval (g : Int) phi210 % (p : Int) = 0

theorem sum_cast (g : Nat) : ∀ T : List Nat,
    (T.map (fun k => (g : Int) ^ k)).sum = (((T.map (fun k => g ^ k)).sum : Nat) : Int)
  | [] => by simp
  | x :: xs => by
      have ih := sum_cast g xs
      simp only [List.map_cons, List.sum_cons, Int.natCast_add, Int.natCast_pow]
      rw [ih]

theorem not_dvd_of_eval (p g : Nat) (hr : RootModP p g) (T : List Nat)
    (hT : (T.map (fun k => g ^ k)).sum % p ≠ 0) : ¬ Vanishes T := by
  rintro ⟨Q, hQ⟩
  have h1 : eval (g : Int) (pmul phi210 Q) = eval (g : Int) (polyOf T) := by rw [hQ]
  rw [eval_pmul, eval_polyOf] at h1
  have h2 : ((T.map (fun k => (g : Int) ^ k)).sum) % (p : Int) = 0 := by
    rw [← h1]
    unfold RootModP at hr
    exact Int.emod_eq_zero_of_dvd (Int.dvd_trans (Int.dvd_of_emod_eq_zero hr) (Int.dvd_mul_right _ _))
  have h3 := sum_cast g T
  rw [h3] at h2
  apply hT
  omega

/-- Boolean certificate: no proper nonempty sublist sums to 0 mod p at g. -/
def minCert (p g : Nat) (ks : List Nat) : Bool :=
  (subs ks).all fun T => T.isEmpty || decide (T.length = ks.length) ||
    decide ((T.map (fun k => g ^ k)).sum % p ≠ 0)

theorem subs_complete {T ks : List Nat} (h : T.Sublist ks) : T ∈ subs ks := by
  induction h with
  | slnil => simp [subs]
  | cons a _ ih => simp only [subs, List.mem_append]; exact Or.inl ih
  | cons_cons a _ ih => simp only [subs, List.mem_append, List.mem_map]; exact Or.inr ⟨_, ih, rfl⟩

theorem minimalVanishing_of_certs (p g : Nat) (ks : List Nat) (Q : Poly)
    (hq : pmul phi210 Q = polyOf ks) (hr : RootModP p g) (hc : minCert p g ks = true) :
    MinimalVanishing ks := by
  refine ⟨⟨Q, hq⟩, ?_⟩
  intro T hT hne hlen
  apply not_dvd_of_eval p g hr
  have := (List.all_eq_true.mp hc) T (subs_complete hT)
  simp only [Bool.or_eq_true, List.isEmpty_iff, decide_eq_true_eq, decide_not] at this
  rcases this with (h | h) | h
  · exact absurd h hne
  · omega
  · simpa using h

end VanishingSums
