#!/usr/bin/env python3
"""Analyse the sums found by vsr_exact.py but not in the authors' expansion (vsr_compare.py output).
Usage: python3 -I vsr_analyze_extras.py cmp_w.json W N
For every extra sum (exponents mod N): (1) reduce to relative order n, check n squarefree;
(2) vanishing: sum x^k = 0 mod Phi_n (sympy, exact); (3) minimality: no proper nonempty subset vanishes mod
Phi_n (meet in the middle on exact integer vectors, independent of vsr_exact.py); (4) Prop 2.3 form for the
top prime p (f_0..f_{p-1} over mu_m, rotation of Def 2.5(b)), conditions valfs, (i), (ii), (iii);
(5) J set, the differences f_0 - f_j (weight, vanishing, relative order) and f_0 label.
Prints one summary line per extra and a grouped table (p, partition, f_0, subsidiary weights)."""
import sys, json
from math import gcd
from collections import Counter, defaultdict
from itertools import combinations
import numpy as np
import sympy as sp

cmpf, W, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
x = sp.symbols('x')
_red = {}


def reducer(n):
    if n not in _red:
        phi = sp.Poly(sp.cyclotomic_poly(n, x), x)
        d = phi.degree()
        tab = np.zeros((n, d), dtype=np.int64)
        r = sp.Poly(1, x).rem(phi)
        for k in range(n):
            for (e,), c in r.terms():
                tab[k][e] = int(c)
            r = (r * sp.Poly(x, x)).rem(phi)
        _red[n] = (d, tab)
    return _red[n]


def vecs(T, ks):
    return T[ks].sum(axis=0) if ks else None


def subsets_sums(M):
    n = len(M)
    out = np.zeros((1, M.shape[1]), dtype=np.int64)
    for i in range(n):
        out = np.concatenate([out, out + M[i]])
    return out  # index = bitmask


def minimal(Mfull):
    """True iff the full sum vanishes and no proper nonempty subset vanishes (meet in the middle, exact)."""
    n = len(Mfull)
    h = n // 2
    A = subsets_sums(Mfull[:h])
    B = subsets_sums(Mfull[h:])
    tot = Mfull.sum(axis=0)
    if np.any(tot):
        return False, 'not vanishing'
    table = defaultdict(list)
    for mb in range(len(B)):
        table[B[mb].tobytes()].append(mb)
    cnt = 0
    for ma in range(len(A)):
        for mb in table.get((-A[ma]).tobytes(), []):
            if (ma == 0 and mb == 0) or (ma == len(A) - 1 and mb == len(B) - 1):
                continue
            cnt += 1
    return cnt == 0, cnt


def reduce_order(S):
    S0 = sorted(S)
    g = N
    for e in S0:
        g = gcd(g, e - S0[0])
    n = N // g
    return n, sorted(((e - S0[0]) // g) % n for e in S0)


def squarefree(n):
    return all(n % (p * p) for p in range(2, int(n ** 0.5) + 2))


def decomp(k, m, p):
    """k mod n = m*p ; k = m*a + p*b mod n (a mod p, b mod m)."""
    a = (k * pow(m, -1, p)) % p
    b = (k * pow(p, -1, m)) % m if m > 1 else 0
    return a, b


def analyse(S):
    n, K = reduce_order(S)
    res = dict(n=n, K=K)
    res['squarefree'] = squarefree(n)
    d, T = reducer(n)
    M = T[K]
    res['vanishes'] = not np.any(M.sum(axis=0))
    ok, cnt = minimal(M)
    res['minimal'] = bool(ok)
    primes = [q for q in range(2, n + 1) if n % q == 0 and all(q % r for r in range(2, q))]
    p = max(primes)
    m = n // p
    res['p'] = p
    res['m'] = m
    dm, Tm = reducer(m) if m > 1 else (1, np.zeros((1, 1), dtype=np.int64) + 1)
    best = None
    for s in set(K):
        R = [(k - s) % n for k in K]
        f = [[] for _ in range(p)]
        for k in R:
            a, b = decomp(k, m, p)
            f[a].append(b)
        f = [sorted(t) for t in f]
        w = sorted(len(t) for t in f)
        for a in range(p):
            if 0 in f[a] and len(f[a]) == w[0]:
                g = f[a:] + f[:a]
                key = (tuple(g[0]), tuple(tuple(t) for t in g))
                if best is None or key < best[0]:
                    best = (key, g)
    f = best[1]
    res['f'] = f
    res['partition'] = tuple(sorted(len(t) for t in f))
    val = lambda t: tuple(Tm[t].sum(axis=0)) if m > 1 else (len(t),)
    vals = [val(t) for t in f]
    res['valfs'] = len(set(vals)) == 1
    res['i'] = any(vals[0])

    def subvals(t):
        s = set()
        for r in range(1, len(t)):
            for c in combinations(t, r):
                s.add(val(list(c)))
        return s
    zero = tuple([0] * (dm if m > 1 else 1))
    res['ii'] = all(zero not in subvals(t) for t in f)
    com = None
    for t in f:
        sv = subvals(t)
        com = sv if com is None else com & sv
    res['iii'] = len(com)
    f0 = f[0]
    J = [j for j in range(1, p) if f[j] != f[0]]
    res['J'] = J
    subs = []
    Ds = []
    for j in J:
        # f_0 - f_j as a sorou over mu_{2m} (negation = rotate by half turn): exponents mod 2m
        Mp = m if m % 2 == 0 else 2 * m
        sc = Mp // m
        D = [(sc * b) % Mp for b in f0] + [(sc * b + Mp // 2) % Mp for b in f[j]]
        subs.append(len(D))
        Ds.append((Mp, sorted(D)))
    res['sub_weights'] = subs
    res['f0'] = f0
    res['Ds'] = Ds
    return res


import os
AUTH = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to a clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
_ctx = {}


def authors_ctx():
    if not _ctx:
        import pickle, io, contextlib
        sys.path.insert(0, AUTH)
        import support, SorouGenerator as SG
        types = pickle.load(open(AUTH + '/types.txt', 'rb'))
        _ctx.update(support=support, SG=SG, types=types, exp={}, io=io, cl=contextlib)
    return _ctx


def to_N(Mp, ex):
    return [(e * (N // Mp)) % N for e in ex]


def canonN(S):
    best = None
    for x0 in set(S):
        t = tuple(sorted((v - x0) % N for v in S))
        if best is None or t < best:
            best = t
    return best


def expansions(w):
    c = authors_ctx()
    if w not in c['exp']:
        m = {}
        for t in c['types']:
            if len(t) == 1 and c['support'].findWeightofType(t) == w:
                with c['cl'].redirect_stdout(c['io'].StringIO()):
                    try:
                        outl = c['SG'].genAllSorousOfMinVanType(t, {}, {})
                    except Exception:
                        outl = []
                for sr in outl:
                    ex = [(r[1] * (N // r[0])) % N for r in sr]
                    m[canonN(ex)] = t
        c['exp'][w] = m
    return c['exp'][w]


def rep_contains(t, f0N):
    """Does some rotation of the authors' single representative of type t contain f_0 (multiset)?"""
    c = authors_ctx()
    with c['cl'].redirect_stdout(c['io'].StringIO()):
        rep = c['support'].genFromType(t)
    if not rep:
        return None
    R = Counter((r[1] * (N // r[0])) % N for r in rep)
    for s0 in list(R):
        if all(Counter((e + s0) % N for e in f0N)[v] <= R[v] for v in set((e + s0) % N for e in f0N)):
            return True
    return False


def bug_test(r):
    """For each subsidiary D = f_0 - f_j: find the authors' type of D, test f_0 against its single representative."""
    out = []
    Mp0 = None
    for (Mp, D) in r['Ds']:
        wD = len(D)
        if wD > BUGMAXW:
            out.append(('skip', wD))
            continue
        dd, TT = reducer(Mp)
        if not minimal(TT[D])[0]:
            out.append(('D_nonminimal_sum_of_smaller_types', wD))
            continue
        cD = canonN(to_N(Mp, D))
        t = expansions(wD).get(cD)
        if t is None:
            out.append(('D_not_in_authors_expansion', wD))
            continue
        m = r['m']
        sc = Mp // m
        f0N = to_N(Mp, [(sc * b) % Mp for b in r['f0']])
        out.append(('rep_contains_f0' if rep_contains(t, f0N) else 'rep_LACKS_f0', wD))
    return out


BUGMAXW = int(sys.argv[4]) if len(sys.argv) > 4 else 12


def main():
    d = json.load(open(cmpf))[str(W)]
    ex = d['only_ours']
    print("W=%d only_ours=%d only_authors=%d authors_fail_exact=%d" % (W, len(ex), len(d['only_authors']), len(d['authors_not_exact'])))
    groups = Counter()
    bugs = Counter()
    for S in ex:
        r = analyse(S)
        ok = r['squarefree'] and r['vanishes'] and r['minimal'] and r['valfs'] and r['i'] and r['ii'] and r['iii'] == 0
        key = (r['p'], r['partition'], tuple(r['f0']), tuple(r['sub_weights']), r['n'])
        bt = bug_test(r)
        key = (key[0], key[1], key[2], tuple(sorted(r['sub_weights'])), key[4], tuple(sorted(('nonmin%d' % len(D)) if x[0].startswith('D_nonmin') else str(canonN(to_N(Mp, D))) for (Mp, D), x in zip(r['Ds'], bt))))
        groups[key] += 1
        bugs[tuple(bt)] += 1
        print('   bug_test:', bt, flush=True)
        print("extra n=%d p=%d m=%d partition=%s f0=%s J=%s sub_weights=%s squarefree=%s vanishes=%s minimal=%s valfs=%s (i)=%s (ii)=%s (iii)common=%s ALLOK=%s" %
              (r['n'], r['p'], r['m'], r['partition'], r['f0'], r['J'], r['sub_weights'], r['squarefree'], r['vanishes'],
               r['minimal'], r['valfs'], r['i'], r['ii'], r['iii'], ok), flush=True)
        print("   exps mod n =", r['K'], " f_j =", r['f'], flush=True)
    print("BUG_TEST outcomes (per subsidiary, in J order) -> count")
    for k, v in bugs.items():
        print(k, v)
    print("TYPE KEYS: number of distinct (p, partition, f0 label, sub weights, n, multiset of D rotation classes):", len(groups))
    print("GROUPS (p, partition, f0, sub_weights, n, D classes) -> count")
    for k, v in sorted(groups.items()):
        print(k[:5], len(k[5]), v)


if __name__ == '__main__':
    main()
