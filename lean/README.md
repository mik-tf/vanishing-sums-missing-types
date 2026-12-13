# Lean 4 development (core only)

This directory checks the exact computations behind Theorem 4 (the sums A and B vanish and are minimal), Lemma 5 and Theorem 6 of the paper, in Lean v4.36.0 core with no Mathlib and no other dependency. It contains no `sorry`, no `native_decide` and no axiom of its own. The finite checks are run by the Lean kernel with `decide +kernel`. A separate Mathlib development, which also proves the link to complex roots of unity, is in `code/lean/`.

## Build and check

```
cd lean
lake build VanishingSums VanishingSums.Main
lake env leanchecker VanishingSums VanishingSums.Poly VanishingSums.Cyclo VanishingSums.Data VanishingSums.Sums VanishingSums.Galois VanishingSums.Main
```

`lake build` takes a few minutes on a build host, almost all of it in the 2^17 subset enumeration for each of A and B. `VanishingSums.Main` prints the axioms of the main theorems. `leanchecker` replays the compiled proofs in an independent kernel.

To regenerate the data file, run `python3 emit.py` inside `lean/gen/`; it writes `Data.lean` there (and a scratch file `x`), to be compared with `VanishingSums/Data.lean`.

## Files

- `VanishingSums/Poly.lean`: integer polynomials as coefficient lists, with addition, multiplication and evaluation at an integer.
- `VanishingSums/Cyclo.lean`: the explicit degree 48 polynomial Phi_210 and the Moebius product identity `phi210_moebius`.
- `VanishingSums/Data.lean`: generated data (Phi_210, the exponent lists of A and B and their images, the integer quotients, the prime 1000231 and the root 688359 of Phi_210 modulo it).
- `VanishingSums/Sums.lean`: `Vanishes` (Phi_210 divides the polynomial in Z[x]), `MinimalVanishing`, and the soundness lemma for the modular certificate.
- `VanishingSums/Galois.lean`: rotations, the action of units modulo 210, the type label, and the nine types of the published weight 17 table.
- `VanishingSums/Main.lean`: the main theorems `A_vanishes`, `B_vanishes`, `A_minimal`, `B_minimal`, `A_type`, `B_type`, `C_type`, `C_is_sigma17_A`, `D_is_sigma23_C`, `D_equiv_A`, `B_is_sigma11_A`, `E_equiv_B`, `A_not_rot_B`, `twelve_units`, `label_rot_invariant`, `orbit_of_4`, `table_not_galois_closed`, `A_B_labels_not_in_table`, and `#print axioms`.
- `gen/`: the Python generator of `Data.lean` (exact integer arithmetic).

## What is assumed

- Vanishing is stated as divisibility by Phi_210 in Z[x]. Its equivalence with vanishing at a primitive 210th root of unity uses the irreducibility of Phi_210, which is not reproved here (the Mathlib development in `code/lean/` does prove the link).
- The list of nine types of the published table is transcribed by hand.
- Lemma 5 is checked only for the concrete sums A, B and sigma_17(A) (label invariance under all 210 rotations), not in general; the step from the computations to the incompleteness statement of Theorem 6 is the argument of the paper.
- The weights 18 to 21 and the search itself are not formalised.
