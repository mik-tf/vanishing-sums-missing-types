import VanishingSums.Sums
import VanishingSums.Galois
import VanishingSums.Data
/-!
Main theorems: the two weight 17 sums A and B missing from the
[CDK] list are minimal vanishing sums, and their types T_2, T_8 are forced by
Galois symmetry to be absent-by-error from a list that contains T_4.
-/
namespace VanishingSums

/-- Exponent lists have no repeated terms. -/
theorem ksA_nodup : ksA.Nodup := by decide +kernel
theorem ksB_nodup : ksB.Nodup := by decide +kernel
theorem ksA_card : ksA.length = 17 := by decide +kernel
theorem ksB_card : ksB.length = 17 := by decide +kernel

theorem A_vanishes : Vanishes ksA := ⟨qA, by decide +kernel⟩
theorem B_vanishes : Vanishes ksB := ⟨qB, by decide +kernel⟩

theorem A_minimal : MinimalVanishing ksA :=
  minimalVanishing_of_certs primeA rootA ksA qA (by decide +kernel) (by unfold RootModP; decide +kernel) (by decide +kernel)
theorem B_minimal : MinimalVanishing ksB :=
  minimalVanishing_of_certs primeB rootB ksB qB (by decide +kernel) (by unfold RootModP; decide +kernel) (by decide +kernel)


/-! ### Galois obstruction (Lemma 5, Theorem 6) -/

theorem A_type : HasType ksA 2 = true := by decide +kernel
theorem B_type : HasType ksB 8 = true := by decide +kernel
theorem C_type : HasType ksC 4 = true := by decide +kernel
/-- C = sigma_17(A) has the listed type T_4. -/
theorem C_is_sigma17_A : isort (sig 17 ksA) = isort ksC := by decide +kernel
theorem D_is_sigma23_C : isort (sig 23 ksC) = isort ksD := by decide +kernel
theorem D_equiv_A : RotEquiv ksD ksA = true := by decide +kernel
theorem B_is_sigma11_A : RotEquiv (sig 11 ksA) ksB = true := by decide +kernel
theorem E_equiv_B : RotEquiv (sig 17 ksC) ksB = true := by decide +kernel
/-- A and B are not related by a rotation (so Galois conjugation by 11 is essential). -/
theorem A_not_rot_B : RotEquiv ksA ksB = false := by decide +kernel
/-- Exactly twelve units a mod 210 send A to a rotation of B. -/
theorem twelve_units :
    (units210.filter fun a => RotEquiv (sig a ksA) ksB).length = 12 := by decide +kernel
/-- Lemma 5 for A, B, C: the label (Delta) is invariant under all 210 rotations. -/
theorem label_rot_invariant :
    (List.range 210).all (fun r => deltas (rot r ksA) == deltas ksA &&
      deltas (rot r ksB) == deltas ksB && deltas (rot r ksC) == deltas ksC) = true := by
  decide +kernel
/-- The unit orbit of the label 4 in (Z/30)/{+-1} is {2,4,8,14}. -/
theorem orbit_of_4 : orbit 4 = [2, 4, 8, 14] := by decide +kernel
/-- The table of types T_k contains 4 and 14 but neither 2 nor 8: not Galois-closed. -/
theorem table_not_galois_closed :
    (cdkListed.contains 4 && cdkListed.contains 14 && !cdkListed.contains 2 &&
      !cdkListed.contains 8) = true := by decide +kernel
/-- Hence the missing types: A has label 2, B has label 8, both outside the table. -/
theorem A_B_labels_not_in_table :
    (cdkListed.contains 2 || cdkListed.contains 8) = false := by decide +kernel

end VanishingSums

#print axioms VanishingSums.A_vanishes
#print axioms VanishingSums.B_vanishes
#print axioms VanishingSums.A_minimal
#print axioms VanishingSums.B_minimal
#print axioms VanishingSums.phi210_moebius
#print axioms VanishingSums.B_is_sigma11_A
#print axioms VanishingSums.twelve_units
#print axioms VanishingSums.label_rot_invariant
#print axioms VanishingSums.table_not_galois_closed
