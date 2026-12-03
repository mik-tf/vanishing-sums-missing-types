# Lean certificate of the missing-types paper (weight 17 sums A and B)

Lean 4.36.0 (`lean-toolchain`), Mathlib tag `v4.36.0` (rev `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, pinned in `lake-manifest.json`).

## What is proved

For every `z : ℂ` with `IsPrimitiveRoot z 210`, and for `ks = ksA` and `ks = ksB` (the 17 exponents of A and B in paper section 4):

- `A_vanishes`, `B_vanishes`: `(ks.map fun k => z ^ k).sum = 0`.
- `A_minimal`, `B_minimal`: for every sublist `l` of `ks` with `l ≠ []` and `l ≠ ks`, `(l.map fun k => z ^ k).sum ≠ 0`. The exponents are distinct (`ksA_nodup`, `ksB_nodup`), so sublists are exactly the nonempty proper subsets (all 2^17 - 2 of them are covered).
- `exists_root`: such a `z` exists (non-vacuity).

## Trust level

- Everything is checked by the Lean kernel. `#print axioms` for the four main theorems gives only `propext, Classical.choice, Quot.sound` (the standard Mathlib axioms). There is no `native_decide`, no `sorry`, no `ofReduceBool`, no extra axiom.
- The finite computations (`tabA_eq`, `sumA_zero`, `chkA`, and the B versions) use `decide +kernel`: kernel evaluation, not the compiler. Subset enumeration `chk` visits all 2^17 choices per sum.
- The link "this integer vector represents `z^k`" is proved inside Lean, not assumed: `Φ_210` is derived as the explicit polynomial `cyc210` from Mathlib's `cyclotomic_expand_eq_cyclotomic_mul` (chain Φ_2, Φ_6, Φ_30, Φ_210, cancelling in `ℤ[X]`, `ring` for the identities); `ev_vecs` shows the vector computed by `vecs k` evaluates to `z^k`; `ev_ne_zero` shows a nonzero integer vector of length at most 48 does not vanish at `z` (the minimal polynomial of `z` over `ℤ` is `Φ_210`, of degree 48); `chk_sound` shows the enumeration implies minimality.
- Not formally proved: that `Data.lean` was produced by `gen_tables.py`. This does not matter for soundness, since Lean re-derives each table (`tabA_eq`, `tabB_eq`). `ksA`, `ksB` must be the paper's exponents: compare them with `paper.md` section 4 by eye. The Python script also checks the same facts independently (sympy `Φ_210`, plain integer reduction, all subsets).

## Commands

```
cd code/lean
python3 gen_tables.py        # optional: regenerates MissingTypes/Data.lean and cross-checks in Python (about 1 minute)
lake update                  # fetches Mathlib and its prebuilt cache (never compiles Mathlib)
LEAN_NUM_THREADS=3 nice -n 19 lake build
```

`.lake` is a symlink to a directory on the build drive (not in git). Build time here: `lake update` with cache download 3 min; `lake build` 7.5 min wall clock (about 2.5 min CPU, on a machine at load 40; most of it is loading Mathlib).

## Files

- `MissingTypes/Data.lean`: generated: `cyc210`, `ksA`, `ksB`, `tabA`, `tabB`.
- `MissingTypes/Main.lean`: all definitions and proofs.
- `gen_tables.py`: table generator and independent Python check.
