#!/usr/bin/env python3
"""Independent check of the two weight 17 sums A, B (vsr-discrepancy-verify.md).
Written from the paper's definitions only; does not import vsr_exact.py or the authors' code.
Exact arithmetic: integer polynomials reduced modulo cyclotomic polynomials."""
from itertools import combinations
from math import gcd
import numpy as np
import sympy as sp
import mpmath as mp

N510 = 510510
A510 = [0, 4862, 17017, 38896, 77792, 111826, 150722, 184756, 204204, 223652, 257686, 296582, 330616, 369512, 391391, 403546, 408408]
B510 = [0, 4862, 9724, 21879, 82654, 145860, 155584, 209066, 218790, 228514, 291720, 301444, 311168, 364650, 374374, 437580, 498355]
x = sp.symbols('x')


def reducer(n):
    """Return (deg, table) with table[k] = coefficient vector of x^k mod Phi_n (exact integers)."""
    phi = sp.Poly(sp.cyclotomic_poly(n, x), x)
    d = phi.degree()
    tab = []
    for k in range(n):
        r = sp.Poly(x**k, x).rem(phi)
        v = [0] * d
        for (e,), c in r.terms():
            v[e] = int(c)
        tab.append(v)
    return d, np.array(tab, dtype=np.int64)


def canon(ex, n):
    """Lexicographically least sorted rotation, multiset of exponents mod n."""
    return min(tuple(sorted((e - s) % n for e in ex)) for s in set(ex))


def main():
    out = []
    p = out.append
    sums = {}
    for name, S in (('A', A510), ('B', B510)):
        assert all(e % (N510 // 210) == 0 for e in S)
        sums[name] = sorted(e // (N510 // 210) for e in S)
    # relative order
    for name, S in sums.items():
        g = 210
        for e in S:
            g = gcd(g, e - S[0])
        p(f"{name}: exponents k mod 210 (terms e^(2 pi i k/210)) = {S}")
        p(f"{name}: weight {len(S)}, distinct terms {len(set(S))}, relative order {210 // g}")

    # C1 vanishing, sympy rem by Phi_210
    phi210 = sp.cyclotomic_poly(210, x)
    p(f"Phi_210 degree {sp.degree(phi210, x)}")
    mp.mp.dps = 50
    for name, S in sums.items():
        r = sp.rem(sum(x**k for k in S), phi210, x)
        val = mp.fsum(mp.expjpi(mp.mpf(2 * k) / 210) for k in S)
        p(f"C1 {name}: rem(sum x^k, Phi_210) = {r}; numeric |value| = {mp.nstr(abs(val), 5)}")

    # C2 minimality: all proper nonempty subsets, exact vectors mod Phi_210
    d, T = reducer(210)
    for name, S in sums.items():
        M = T[S]  # 17 x 48
        n = len(S)
        masks = np.arange(1, 2**n - 1, dtype=np.int64)
        bits = ((masks[:, None] >> np.arange(n)) & 1).astype(np.int64)
        V = bits @ M
        zero = np.all(V == 0, axis=1)
        full = T[S].sum(axis=0)
        p(f"C2 {name}: full sum vector mod Phi_210 zero: {bool(np.all(full == 0))}; proper nonempty subsets checked {len(masks)}; vanishing ones {int(zero.sum())}")

    # C3 / C4: Prop 2.3 decomposition. term k mod 210 = nu_7^a * nu_30^b with k = 30a + 7b mod 210.
    d30, T30 = reducer(30)

    def split(k):
        return (4 * k) % 7, (13 * k) % 30  # 30^{-1}=4 mod 7, 7^{-1}=13 mod 30

    def fs_of(S):
        f = [[] for _ in range(7)]
        for k in S:
            a, b = split(k)
            assert (30 * a + 7 * b) % 210 == k % 210
            f[a].append(b)
        return [sorted(t) for t in f]

    def vec30(ms):
        return tuple(T30[ms].sum(axis=0)) if ms else tuple([0] * d30)

    def subsum_values(f):
        vals = set()
        for r in range(1, len(f)):
            for c in combinations(f, r):
                vals.add(vec30(list(c)))
        return vals

    info = {}
    for name, S in sums.items():
        best = None
        for s in range(210):
            R = [(k - s) % 210 for k in S]
            f = fs_of(R)
            w = sorted(len(t) for t in f)
            # Definition 2.4(b): 1 in f_0, w(f_0) minimal; reindex so f_0 is index 0 (rotation by nu_7^-a)
            for a in range(7):
                if 0 in f[a] and len(f[a]) == w[0]:
                    g = f[a:] + f[:a]
                    key = (tuple(g[0]), tuple(tuple(t) for t in g))
                    if best is None or key < best[0]:
                        best = (key, s, a, g)
        _, s, a, f = best
        p(f"C3 {name}: rotation by nu_210^-{s}, then nu_7 index shift {a}; subsidiary sorou (exponents mod 30):")
        for j, t in enumerate(f):
            p(f"   f_{j} = {t}  (weight {len(t)})")
        p(f"   weight partition {tuple(sorted(len(t) for t in f))}")
        vals = [vec30(t) for t in f]
        p(f"   (valfs) all val(f_j) equal: {len(set(vals)) == 1}")
        p(f"   (i) val(f_0) != 0: {any(vals[0])}")
        zero = tuple([0] * d30)
        ii = all(zero not in subsum_values(t) for t in f)
        p(f"   (ii) no f_j has a vanishing proper nonempty subsorou: {ii}")
        common = None
        for t in f:
            sv = subsum_values(t)
            common = sv if common is None else common & sv
        p(f"   (iii) common proper subsum values across all f_j: {len(common)}")
        J = [j for j in range(1, 7) if f[j] != f[0]]
        p(f"   J = {J}")
        f0 = f[0]
        k = f0[1]
        p(f"   f_0 = 1 + nu_30^{k} = 1 + nu_30^{30 - k} after rotation by nu_30^-{k}; label k = {min(k, 30 - k)}, order of nu_30^k = {30 // gcd(30, k)}")
        for j in J:
            diff = f0 + [(b + 15) % 30 for b in f[j]]  # f_0 - f_j as a sorou over mu_30
            dv = vec30(diff)
            subs_zero = [c for r in range(1, len(diff)) for c in combinations(range(len(diff)), r) if not any(vec30([diff[i] for i in c]))]
            g = 30
            for e in diff:
                g = gcd(g, e - diff[0])
            p(f"   f_0 - f_{j} = {sorted(diff)} (mod 30), weight {len(diff)}, vanishes {not any(dv)}, proper vanishing subsets {len(subs_zero)}, relative order {30 // g}")
            # structure of f_0 - f_j: top prime 5 decomposition over mu_6 for each rotation containing 1
            for s2 in sorted(set(diff)):
                R2 = [(e - s2) % 30 for e in diff]
                g5 = [[] for _ in range(5)]
                for e in R2:
                    g5[(e * pow(6, -1, 5)) % 5].append((e * pow(5, -1, 6)) % 6)  # e = 6a + 5b mod 30
                w2 = sorted(len(t) for t in g5)
                if w2 == [1, 1, 1, 2, 2]:
                    p(f"     rotation by nu_30^-{s2}: top prime 5 subsidiary sorou over mu_6 = {g5}, partition {w2}")
                    break
        info[name] = dict(f=f, k=min(k, 30 - k))

    # C5 relation by Galois automorphisms of Q(nu_210)
    cA = canon(sums['A'], 210)
    cB = canon(sums['B'], 210)
    rel = [a for a in range(1, 210) if gcd(a, 210) == 1 and canon([a * k for k in sums['A']], 210) == cB]
    p(f"C5: canon(A) == canon(B): {cA == cB}; a in (Z/210)^* with sigma_a(A) ~ B: {rel}")
    p(f"C5: complex conjugate of A ~ A: {canon([-k for k in sums['A']], 210) == cA}; conj of B ~ B: {canon([-k for k in sums['B']], 210) == cB}")
    print("\n".join(out))


if __name__ == '__main__':
    main()
