import Mathlib
import MissingTypes.Data

/-!
# The missing-types paper: Lean certificate for the two weight 17 sums A and B

Let `z` be any primitive 210th root of unity in `ℂ`.  With `ksA`, `ksB` the exponent lists of the
paper (17 distinct exponents each), this file proves, for `ks = ksA` and `ks = ksB`:

1. `(ks.map (fun k => z ^ k)).sum = 0`;
2. for every sublist `l` of `ks` with `l ≠ []` and `l ≠ ks`: `(l.map (fun k => z ^ k)).sum ≠ 0`
   (the exponents are distinct, so sublists are exactly the subsets; this is minimality).

Method.  Integer vectors of length 48 stand for elements of `ℤ[z]`: the list `[a₀,…,a₄₇]` stands
for `∑ aᵢ zⁱ` (`ev`).  `vecs k` is computed by repeated multiplication by `x` modulo `Φ₂₁₀`
(`stepV`).  Proved in Lean (no computation trusted):
* `Φ₂₁₀` is the explicit polynomial `cyc210` (chain Φ₂ → Φ₆ → Φ₃₀ → Φ₂₁₀ with Mathlib's
  `cyclotomic_expand_eq_cyclotomic_mul`, cancelling in `ℤ[X]`, with `ring`);
* `ev z (vecs k) = z ^ k`;
* an integer vector of length ≤ 48 that is not zero has `ev z v ≠ 0` (minimal polynomial of `z`
  over `ℤ` is `Φ₂₁₀`, of degree 48);
* the soundness of the subset enumeration `chk`.
Only the finite computations `decide +kernel` are left: they are checked by the Lean kernel
(no `native_decide`, no compiler trust, no extra axioms; see `#print axioms` at the end).
-/

open Polynomial

namespace MissingTypes

/-! ## Integer vectors and their evaluation -/

def addV : List Int → List Int → List Int
  | [], w => w
  | a :: v, [] => a :: v
  | a :: v, b :: w => (a + b) :: addV v w

def smul (t : Int) (v : List Int) : List Int := v.map (fun a => t * a)

def nz (v : List Int) : Bool := v.any (fun a => a != 0)

/-- Multiplication by `x` on `ℤ[x]/Φ₂₁₀` in the power basis (vector of length 48). -/
def stepV (v : List Int) : List Int :=
  addV (0 :: v.dropLast) (smul (-(v.getLast?.getD 0)) cyc210)

def vecs : Nat → List Int
  | 0 => 1 :: List.replicate 47 0
  | k + 1 => stepV (vecs k)

/-- Horner evaluation: `[a₀,…,aₙ]` is `a₀ + z (a₁ + z (…))`. -/
def ev (z : ℂ) : List Int → ℂ
  | [] => 0
  | a :: v => (a : ℂ) + z * ev z v

theorem ev_addV (z : ℂ) : ∀ v w : List Int, ev z (addV v w) = ev z v + ev z w
  | [], w => by simp [addV, ev]
  | a :: v, [] => by simp [addV, ev]
  | a :: v, b :: w => by
      simp only [addV, ev, ev_addV z v w]; push_cast; ring

theorem ev_smul (z : ℂ) (t : Int) : ∀ v : List Int, ev z (smul t v) = t * ev z v
  | [] => by simp [smul, ev]
  | a :: v => by
      have := ev_smul z t v
      simp only [smul, List.map_cons, ev] at this ⊢
      rw [this]; push_cast; ring

theorem ev_append (z : ℂ) : ∀ u w : List Int, ev z (u ++ w) = ev z u + z ^ u.length * ev z w
  | [], w => by simp [ev]
  | a :: u, w => by
      simp only [List.cons_append, ev, ev_append z u w, List.length_cons]; ring

theorem ev_replicate_zero (z : ℂ) : ∀ n, ev z (List.replicate n 0) = 0
  | 0 => by simp [ev]
  | n + 1 => by simp [List.replicate_succ, ev, ev_replicate_zero z n]

theorem len_addV : ∀ v w : List Int, (addV v w).length = max v.length w.length
  | [], w => by simp [addV]
  | a :: v, [] => by simp [addV]
  | a :: v, b :: w => by simp [addV, len_addV v w]

theorem len_cyc210 : cyc210.length = 48 := by decide

theorem len_stepV (v : List Int) (h : v.length = 48) : (stepV v).length = 48 := by
  unfold stepV
  rw [len_addV]
  simp [smul, len_cyc210, h]

theorem len_vecs : ∀ k, (vecs k).length = 48
  | 0 => by simp [vecs]
  | k + 1 => len_stepV _ (len_vecs k)

/-- The step is multiplication by `z`, if `z` is a root of the monic polynomial `x^48 + cyc210`. -/
theorem ev_stepV (z : ℂ) (hΦ : ev z cyc210 + z ^ 48 = 0) (v : List Int) (h : v.length = 48) :
    ev z (stepV v) = z * ev z v := by
  rcases List.eq_nil_or_concat v with rfl | ⟨u, t, rfl⟩
  · simp at h
  · simp only [List.concat_eq_append] at h ⊢
    have hu : u.length = 47 := by simp at h; omega
    have e1 : ev z (u ++ [t]) = ev z u + z ^ 47 * t := by
      rw [ev_append, hu]; simp [ev]
    have e2 : stepV (u ++ [t]) = addV (0 :: u) (smul (-t) cyc210) := by
      simp [stepV]
    rw [e2, ev_addV, ev_smul, e1]
    have : ev z cyc210 = -z ^ 48 := by linear_combination hΦ
    simp only [ev]
    rw [this]; push_cast; ring

theorem ev_vecs (z : ℂ) (hΦ : ev z cyc210 + z ^ 48 = 0) : ∀ k, ev z (vecs k) = z ^ k
  | 0 => by simp [vecs, ev, ev_replicate_zero]
  | k + 1 => by
      show ev z (stepV (vecs k)) = _
      rw [ev_stepV z hΦ _ (len_vecs k), ev_vecs z hΦ k]; ring

/-! ## Link to cyclotomic polynomials -/

/-- Horner polynomial of an integer list. -/
noncomputable def pol : List Int → ℤ[X]
  | [] => 0
  | a :: v => C a + X * pol v

theorem ev_eq (z : ℂ) : ∀ v : List Int, ev z v = aeval z (pol v)
  | [] => by simp [ev, pol]
  | a :: v => by simp [ev, pol, ev_eq z v]

theorem coeff_pol : ∀ (v : List Int) (i : ℕ), (pol v).coeff i = v.getD i 0
  | [], i => by simp [pol]
  | a :: v, 0 => by simp [pol]
  | a :: v, i + 1 => by
      rw [pol, coeff_add, coeff_C, coeff_X_mul, coeff_pol v i]; simp

theorem totient_210 : Nat.totient 210 = 48 := by decide +kernel

/-- Chain Φ₂ → Φ₆ → Φ₃₀ → Φ₂₁₀. -/
theorem cyc_step (n p : ℕ) (hp : p.Prime) (hnd : ¬ p ∣ n) (P Pn : ℤ[X])
    (hn : cyclotomic n ℤ = Pn) (h : P * Pn = expand ℤ p Pn) : cyclotomic (n * p) ℤ = P := by
  have h1 := cyclotomic_expand_eq_cyclotomic_mul hp hnd ℤ
  rw [hn] at h1
  have hne : Pn ≠ 0 := by rw [← hn]; exact cyclotomic_ne_zero n ℤ
  apply mul_right_cancel₀ hne
  rw [h, ← h1]

theorem cyc2 : cyclotomic 2 ℤ = X + 1 := by
  simpa using cyclotomic_two ℤ

theorem cyc6 : cyclotomic 6 ℤ = X ^ 2 - X + 1 := by
  have := cyc_step 2 3 (by norm_num) (by norm_num) (X ^ 2 - X + 1) (X + 1) cyc2
    (by simp [map_add, map_one]; ring)
  simpa using this

theorem cyc30 : cyclotomic 30 ℤ = X ^ 8 + X ^ 7 - X ^ 5 - X ^ 4 - X ^ 3 + X + 1 := by
  have := cyc_step 6 5 (by norm_num) (by norm_num)
    (X ^ 8 + X ^ 7 - X ^ 5 - X ^ 4 - X ^ 3 + X + 1) (X ^ 2 - X + 1) cyc6
    (by simp [map_add, map_sub, map_one]; ring)
  simpa using this

/-- `Φ₂₁₀ = x^48 + ∑ cyc210ᵢ xⁱ`, derived inside Lean. -/
theorem cyc210_eq : cyclotomic 210 ℤ = X ^ 48 + pol cyc210 := by
  have := cyc_step 30 7 (by norm_num) (by norm_num) (X ^ 48 + pol cyc210)
    (X ^ 8 + X ^ 7 - X ^ 5 - X ^ 4 - X ^ 3 + X + 1) cyc30
    (by simp [cyc210, pol, map_add, map_sub, map_one]; ring)
  simpa using this

theorem root_eq (z : ℂ) (hz : IsPrimitiveRoot z 210) : ev z cyc210 + z ^ 48 = 0 := by
  have h := minpoly.aeval ℤ z
  rw [← cyclotomic_eq_minpoly hz (by norm_num), cyc210_eq] at h
  simp [ev_eq] at h ⊢
  linear_combination h

/-- Independence: a nonzero integer vector of length ≤ 48 does not evaluate to 0. -/
theorem ev_ne_zero (z : ℂ) (hz : IsPrimitiveRoot z 210) (v : List Int) (hl : v.length ≤ 48)
    (hnz : nz v = true) : ev z v ≠ 0 := by
  intro h0
  have hdvd : cyclotomic 210 ℤ ∣ pol v := by
    rw [cyclotomic_eq_minpoly hz (by norm_num)]
    exact minpoly.isIntegrallyClosed_dvd (hz.isIntegral (by norm_num)) (by rw [← ev_eq]; exact h0)
  have hlt : (pol v).degree < (cyclotomic 210 ℤ).degree := by
    rw [degree_cyclotomic, totient_210, degree_lt_iff_coeff_zero]
    intro m hm
    rw [coeff_pol]
    exact List.getD_eq_default _ _ (by omega)
  have h0' : pol v = 0 := eq_zero_of_dvd_of_degree_lt hdvd hlt
  simp only [nz, List.any_eq_true, bne_iff_ne, ne_eq] at hnz
  obtain ⟨a, ha, hne⟩ := hnz
  obtain ⟨i, hi, rfl⟩ := List.getElem_of_mem ha
  have := coeff_pol v i
  rw [h0'] at this
  rw [List.getD_eq_getElem _ _ hi] at this
  exact hne this.symm

/-! ## The subset enumeration -/

/-- Enumerates all choices; at a leaf with something taken and something skipped, the sum is nonzero. -/
def chk : List (List Int) → List Int → Bool → Bool → Bool
  | [], acc, t, s => !(t && s) || nz acc
  | v :: vs, acc, t, s => chk vs (addV acc v) true s && chk vs acc t true

theorem chk_sound (z : ℂ) (hz : IsPrimitiveRoot z 210) :
    ∀ (vs : List (List Int)) (acc : List Int) (t s : Bool),
      (∀ v ∈ vs, v.length ≤ 48) → acc.length ≤ 48 → chk vs acc t s = true →
      ∀ l, l.Sublist vs → (t = true ∨ l ≠ []) → (s = true ∨ l.length < vs.length) →
        ev z acc + (l.map (ev z)).sum ≠ 0
  | [], acc, t, s, _, hacc, hc, l, hl, ht, hs => by
      have hl0 : l = [] := List.sublist_nil.mp hl
      subst hl0
      simp at ht hs
      subst ht; subst hs
      simp only [chk] at hc
      simpa using ev_ne_zero z hz acc hacc (by simpa using hc)
  | v :: vs, acc, t, s, hv, hacc, hc, l, hl, ht, hs => by
      simp only [chk, Bool.and_eq_true] at hc
      have hvl : v.length ≤ 48 := hv v (by simp)
      have hvs : ∀ w ∈ vs, w.length ≤ 48 := fun w hw => hv w (by simp [hw])
      rcases List.sublist_cons_iff.mp hl with h | ⟨r, rfl, hr⟩
      · exact chk_sound z hz vs acc t true hvs hacc hc.2 l h ht (Or.inl rfl)
      · have hacc' : (addV acc v).length ≤ 48 := by rw [len_addV]; omega
        have := chk_sound z hz vs (addV acc v) true s hvs hacc' hc.1 r hr (Or.inl rfl)
          (by simpa using hs)
        rw [ev_addV] at this
        simpa [add_assoc] using this

theorem ev_foldl (z : ℂ) : ∀ (vs : List (List Int)) (acc : List Int),
    ev z (vs.foldl addV acc) = ev z acc + (vs.map (ev z)).sum
  | [], acc => by simp
  | v :: vs, acc => by
      simp only [List.foldl_cons, List.map_cons, List.sum_cons, ev_foldl z vs, ev_addV]; ring

/-! ## The certificates (kernel-checked computations) -/

theorem tabA_eq : tabA = ksA.map vecs := by decide +kernel
theorem tabB_eq : tabB = ksB.map vecs := by decide +kernel

theorem sumA_zero : tabA.foldl addV [] = List.replicate 48 0 := by decide +kernel
theorem sumB_zero : tabB.foldl addV [] = List.replicate 48 0 := by decide +kernel

theorem chkA : chk tabA [] false false = true := by decide +kernel
theorem chkB : chk tabB [] false false = true := by decide +kernel

theorem ksA_len : ksA.length = 17 := by decide
theorem ksB_len : ksB.length = 17 := by decide
theorem ksA_nodup : ksA.Nodup := by decide
theorem ksB_nodup : ksB.Nodup := by decide

theorem vanishes (ks : List Nat) (tab : List (List Int)) (htab : tab = ks.map vecs)
    (hsum : tab.foldl addV [] = List.replicate 48 0) (z : ℂ) (hz : IsPrimitiveRoot z 210) :
    (ks.map (fun k => z ^ k)).sum = 0 := by
  have h := ev_foldl z tab []
  rw [hsum, ev_replicate_zero, htab] at h
  simp only [List.map_map] at h
  have : (ks.map (ev z ∘ vecs)) = ks.map (fun k => z ^ k) :=
    List.map_congr_left (fun k _ => ev_vecs z (root_eq z hz) k)
  rw [this] at h
  simpa [ev] using h.symm

theorem minimal (ks : List Nat) (tab : List (List Int)) (htab : tab = ks.map vecs)
    (hchk : chk tab [] false false = true) (z : ℂ) (hz : IsPrimitiveRoot z 210)
    (l : List Nat) (hl : l.Sublist ks) (hne : l ≠ []) (hall : l ≠ ks) :
    (l.map (fun k => z ^ k)).sum ≠ 0 := by
  have hlen : ∀ v ∈ tab, v.length ≤ 48 := by
    intro v hv; rw [htab] at hv
    obtain ⟨k, _, rfl⟩ := List.mem_map.mp hv
    exact (len_vecs k).le
  have h := chk_sound z hz tab [] false false hlen (by simp) hchk (l.map vecs)
    (htab ▸ hl.map vecs) (Or.inr (by simpa using hne))
    (Or.inr (by
      rw [htab]
      have : l.length < ks.length := by
        refine lt_of_le_of_ne hl.length_le (fun he => hall (hl.eq_of_length he))
      simpa using this))
  have e : ((l.map vecs).map (ev z)) = l.map (fun k => z ^ k) := by
    rw [List.map_map]
    exact List.map_congr_left (fun k _ => ev_vecs z (root_eq z hz) k)
  rw [e] at h
  simpa [ev] using h

theorem A_vanishes (z : ℂ) (hz : IsPrimitiveRoot z 210) : (ksA.map (fun k => z ^ k)).sum = 0 :=
  vanishes ksA tabA tabA_eq sumA_zero z hz
theorem B_vanishes (z : ℂ) (hz : IsPrimitiveRoot z 210) : (ksB.map (fun k => z ^ k)).sum = 0 :=
  vanishes ksB tabB tabB_eq sumB_zero z hz

theorem A_minimal (z : ℂ) (hz : IsPrimitiveRoot z 210) (l : List Nat) (hl : l.Sublist ksA)
    (hne : l ≠ []) (hall : l ≠ ksA) : (l.map (fun k => z ^ k)).sum ≠ 0 :=
  minimal ksA tabA tabA_eq chkA z hz l hl hne hall
theorem B_minimal (z : ℂ) (hz : IsPrimitiveRoot z 210) (l : List Nat) (hl : l.Sublist ksB)
    (hne : l ≠ []) (hall : l ≠ ksB) : (l.map (fun k => z ^ k)).sum ≠ 0 :=
  minimal ksB tabB tabB_eq chkB z hz l hl hne hall

/-- Non-vacuity: a primitive 210th root of unity exists in `ℂ`. -/
theorem exists_root : ∃ z : ℂ, IsPrimitiveRoot z 210 :=
  ⟨Complex.exp (2 * Real.pi * Complex.I / (210 : ℕ)), Complex.isPrimitiveRoot_exp 210 (by norm_num)⟩

end MissingTypes

#print axioms MissingTypes.A_vanishes
#print axioms MissingTypes.A_minimal
#print axioms MissingTypes.B_vanishes
#print axioms MissingTypes.B_minimal
