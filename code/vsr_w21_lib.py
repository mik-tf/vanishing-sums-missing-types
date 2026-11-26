"""Shared helpers for vsr_w20_21_bug2_trace.py, vsr_w21_hybrid_trace.py and vsr_w17_21_summary.py (no argv at import). All sums here have n = 210, top prime 7, m = 30.
Exponent conventions: a sum is a sorted list of exponents of nu_210; f_j are lists of exponents of nu_30.
Everything is exact integer arithmetic (own Phi_n reduction), no floating point, no sympy."""
import gzip, json, itertools
from math import gcd
from collections import Counter
import numpy as np

N = 9699690
N210 = 210


def pmul_div(n):
    """Phi_n coefficient list, low degree first, by exact division of x^n - 1."""
    cache = pmul_div.__dict__.setdefault('c', {})
    if n in cache:
        return cache[n]
    num = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            b = cache.get(d) or pmul_div(d)
            a = num[:]
            q = [0] * (len(a) - len(b) + 1)
            for i in range(len(q) - 1, -1, -1):
                c = a[i + len(b) - 1]
                q[i] = c
                for j, y in enumerate(b):
                    a[i + j] -= c * y
            assert not any(a)
            num = q
    cache[n] = num
    return num


def red_table(n):
    cache = red_table.__dict__.setdefault('c', {})
    if n in cache:
        return cache[n]
    phi = pmul_div(n)
    d = len(phi) - 1
    T = np.zeros((n, d), dtype=np.int64)
    cur = [1] + [0] * (d - 1)
    for k in range(n):
        T[k] = cur
        top = cur[-1]
        cur = [0] + cur[:-1]
        cur = [cur[i] - top * phi[i] for i in range(d)]
    cache[n] = T
    return T


def vanishes(ks, n):
    return not np.any(red_table(n)[list(ks)].sum(axis=0)) if len(ks) else True


def is_min_van(ks, n):
    """exact: vanishes and no proper nonempty subset vanishes (meet in the middle)."""
    M = red_table(n)[list(ks)]
    if np.any(M.sum(axis=0)):
        return False
    k = len(M)
    h = k // 2

    def ss(A):
        out = np.zeros((1, A.shape[1]), dtype=np.int64)
        for r in A:
            out = np.concatenate([out, out + r])
        return out
    A, B = ss(M[:h]), ss(M[h:])
    tab = {}
    for mb in range(len(B)):
        tab.setdefault(B[mb].tobytes(), []).append(mb)
    for ma in range(len(A)):
        for mb in tab.get((-A[ma]).tobytes(), []):
            if (ma == 0 and mb == 0) or (ma == len(A) - 1 and mb == len(B) - 1):
                continue
            return False
    return True


def reduce_to_210(S):
    S0 = sorted(S)
    g = N
    for e in S0:
        g = gcd(g, e - S0[0])
    n = N // g
    assert n == 210, n
    return sorted(((e - S0[0]) // g) % n for e in S0)


def canon(K, n=210):
    return min(tuple(sorted((k - s) % n for k in K)) for s in set(K))


def split7(K):
    """nu_210^k = nu_7^a nu_30^b, k = 30 a + 7 b mod 210 (Prop 2.3 with p = 7, m = 30)."""
    f = [[] for _ in range(7)]
    for k in K:
        a = (k * pow(30, -1, 7)) % 7
        b = (k * pow(7, -1, 30)) % 30
        assert (30 * a + 7 * b) % 210 == k % 210
        f[a].append(b)
    return [sorted(x) for x in f]


def normal_form(K):
    """Def 2.5(b) normal form: rotate so a smallest f_a is f_0 and contains exponent 0; lexicographically least."""
    best = None
    for s in set(K):
        f = split7([(k - s) % 210 for k in K])
        w0 = min(len(x) for x in f)
        for a in range(7):
            if len(f[a]) == w0 and 0 in f[a]:
                g = f[a:] + f[:a]
                key = (tuple(g[0]), tuple(map(tuple, g)))
                if best is None or key < best:
                    best = key
    return [list(x) for x in best[1]]


def canon30(ex):
    return min(tuple(sorted((e - s) % 30 for e in ex)) for s in set(ex))


def van30(ex):
    return vanishes(ex, 30)


def minvan30(ex):
    if not van30(ex):
        return False
    ex = list(ex)
    for r in range(1, len(ex)):
        for c in itertools.combinations(range(len(ex)), r):
            if van30([ex[i] for i in c]):
                return False
    return True


def sub_D(f):
    """subsidiaries D_j = f_0 - f_j (j with f_j != f_0), as exponent lists over mu_30 (negation = +15)."""
    return [(j, sorted(f[0] + [(b + 15) % 30 for b in f[j]])) for j in range(1, 7) if f[j] != f[0]]


def minimal_pieces(ex):
    """all splittings of the multiset ex into minimal vanishing pieces over mu_30; returns set of tuples of sorted tuples"""
    ex = list(ex)
    res = set()

    def rec(rem, acc):
        if not rem:
            res.add(tuple(sorted(tuple(sorted(ex[i] for i in pc)) for pc in acc)))
            return
        first, others = rem[0], rem[1:]
        for r in range(len(others) + 1):
            for c in itertools.combinations(others, r):
                pc = (first,) + c
                if minvan30([ex[i] for i in pc]):
                    rec([i for i in others if i not in c], acc + [pc])
    rec(list(range(len(ex))), [])
    return res


def load_extras(path, w):
    op = gzip.open if path.endswith('.gz') else open
    d = json.load(op(path, 'rt'))[str(w)]
    return d['only_ours']


def type_key(K):
    """class-level type key as in vsr_analyze_extras.py: (partition, f_0, sorted multiset of D rotation classes, nonmin flags)"""
    f = normal_form(K)
    part = tuple(sorted(len(t) for t in f))
    Ds = []
    for j, D in sub_D(f):
        Ds.append(('min' if minvan30(D) else 'nonmin') + str(canon30(D)))
    return (part, tuple(f[0]), tuple(sorted(Ds))), f
