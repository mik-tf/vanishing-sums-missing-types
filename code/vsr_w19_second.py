#!/usr/bin/env python3
"""Weight 19 second mechanism check (vsr-w19-second-mechanism.md).
Part 1 (independent, no sympy, no project code): two sample sums from the 48, exact vanishing mod Phi_210
(own integer polynomial arithmetic) and minimality by full enumeration of all 2^19 subset sums.
Part 2: Prop 2.3 data (f_0..f_6 over mu_30), subsidiaries D_j = f_0 - f_j, all decompositions of D_j into
minimal vanishing pieces.
Part 3: the authors' code (TypeGen path) on the candidate types, and the alignment sweep.
Part 4: Galois action on the two types and on the listed weight 19 types.
Usage: python3 -I vsr_w19_second.py"""
import sys, itertools, pickle, io, contextlib
from math import gcd
from collections import Counter
import numpy as np

# ---------- Part 1: own exact arithmetic ----------
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r

def pdivexact(a, b):  # exact division of integer polys, b monic
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + len(b) - 1]
        q[i] = c
        for j, y in enumerate(b):
            a[i + j] -= c * y
    assert not any(a), 'not exact'
    return q

_cyc = {}
def cyclo(n):  # coefficient list, low degree first
    if n not in _cyc:
        num = [-1] + [0] * (n - 1) + [1]
        for d in range(1, n):
            if n % d == 0:
                num = pdivexact(num, cyclo(d))
        _cyc[n] = num
    return _cyc[n]

def reduction_table(n):
    phi = cyclo(n); d = len(phi) - 1
    T = np.zeros((n, d), dtype=np.int64)
    cur = [1] + [0] * (d - 1)
    for k in range(n):
        T[k] = cur
        top = cur[-1]
        cur = [0] + cur[:-1]
        cur = [cur[i] - top * phi[i] for i in range(d)]
    return T

def check_minimal(K, n):
    T = reduction_table(n)
    M = T[K]
    van = not np.any(M.sum(axis=0))
    S = np.zeros((1, M.shape[1]), dtype=np.int16)
    for row in M:
        S = np.concatenate([S, S + row.astype(np.int16)])
    zeros = int(np.sum(~np.any(S, axis=1)))
    # also a float cross-check of vanishing
    fl = abs(sum(np.exp(2j * np.pi * k / n) for k in K))
    return van, zeros, fl, len(set(K)) == len(K)

SAMPLES = {
    'A (f0 label 6)': [0, 2, 12, 42, 44, 60, 72, 86, 90, 99, 102, 128, 132, 141, 150, 180, 183, 192, 205],
    'B (f0 label 12)': [0, 2, 7, 26, 53, 56, 62, 84, 86, 92, 95, 122, 126, 146, 152, 168, 176, 179, 206],
}

# ---------- Part 2: Prop 2.3 data ----------
def split(K, n=210, p=7, m=30):
    """nu_n^k = nu_p^a nu_m^b with k = m*a + p*b mod n."""
    f = [[] for _ in range(p)]
    for k in K:
        a = (k * pow(m, -1, p)) % p
        b = (k * pow(p, -1, m)) % m
        assert (m * a + p * b) % n == k % n
        f[a].append(b)
    return [sorted(x) for x in f]

def normal_form(K, n=210, p=7, m=30):
    """Rotate so that a smallest subsidiary is f_0 (index 0) and contains 1 (Def 2.5(b)); return the
    lexicographically least such (f_0, f) over all choices."""
    best = None
    for s in set(K):
        f = split([(k - s) % n for k in K])
        w0 = min(len(x) for x in f)
        for a in range(p):
            if len(f[a]) == w0 and 0 in f[a]:
                g = f[a:] + f[:a]
                key = (tuple(g[0]), tuple(map(tuple, g)))
                if best is None or key < best:
                    best = key
    return [list(x) for x in best[1]]

T30 = reduction_table(30)
def vanishes30(ex):
    return not np.any(T30[list(ex)].sum(axis=0)) if ex else True

def min_van30(ex):
    if not ex or not vanishes30(ex):
        return False
    for r in range(1, len(ex)):
        for c in itertools.combinations(range(len(ex)), r):
            if vanishes30([ex[i] for i in c]):
                return False
    return True

def canon30(ex):
    return min(tuple(sorted((e - s) % 30 for e in ex)) for s in ex)

def name30(ex):
    """Name of a minimal vanishing sorou over mu_30 of weight <= 8 by canonical class."""
    w = len(ex)
    c = canon30(ex)
    if w == 2: return 'R_2'
    if w == 3: return 'R_3'
    if w == 5: return 'R_5'
    if w == 6: return '(R_5:R_3)' if is_R5R3(c) else 'w6?' + str(c)
    return 'w%d:%s' % (w, c)

def r5r3_classes():
    out = set()
    R5 = [0, 6, 12, 18, 24]
    for drop in R5:
        for s in range(30):
            R3 = [(s + 10 * t) % 30 for t in range(3)]
            if drop in R3:
                rest = [x for x in R5 if x != drop] + [((x + 15) % 30) for x in R3 if x != drop]
                if min_van30(rest):
                    out.add(canon30(rest))
    return out
R5R3 = None
def is_R5R3(c):
    global R5R3
    if R5R3 is None:
        R5R3 = r5r3_classes()
    return c in R5R3

def decompositions(ex):
    """All ways to split the multiset ex (list) into minimal vanishing pieces (as index sets)."""
    ex = list(ex)
    res = set()
    def rec(rem, acc):
        if not rem:
            res.add(tuple(sorted(tuple(sorted(ex[i] for i in piece)) for piece in acc)))
            return
        first = rem[0]
        others = rem[1:]
        for r in range(0, len(others) + 1):
            for c in itertools.combinations(others, r):
                piece = (first,) + c
                if min_van30([ex[i] for i in piece]):
                    rec([i for i in others if i not in c], acc + [piece])
    rec(list(range(len(ex))), [])
    return res

def subsidiaries(f):
    f0 = f[0]
    out = []
    for j in range(1, len(f)):
        if f[j] != f0:
            D = sorted(f0 + [(b + 15) % 30 for b in f[j]])
            out.append((j, D))
    return out

# ---------- Part 3: authors' code ----------
import os
AUTH = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to a clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
def authors():
    sys.path.insert(0, AUTH)
    import support
    return support

def to30(sorou):
    return sorted((r[1] * (30 // r[0])) % 30 for r in sorou)

def to210(sorou):
    return sorted((r[1] * (210 // r[0])) % 210 for r in sorou)

def canon210(K):
    return min(tuple(sorted((k - s) % 210 for k in K)) for s in K)

def main():
    print('=== Part 1: independent exact check of two samples (own Phi_n, full 2^19 subset enumeration)')
    phi210 = cyclo(210)
    print('Phi_210 degree', len(phi210) - 1, '(expected phi(210) = 48)')
    for name, K in SAMPLES.items():
        van, zeros, fl, distinct = check_minimal(K, 210)
        print('%s: weight %d distinct=%s vanishes_mod_Phi210=%s zero_subset_sums=%d (2 = empty+full -> minimal) |float value|=%.2e'
              % (name, len(K), distinct, van, zeros, fl))
    print()
    print('=== Part 2: Prop 2.3 data and subsidiaries')
    for name, K in SAMPLES.items():
        f = normal_form(K)
        print(name, 'f_0..f_6 over mu_30 (exponents b of nu_30^b):', f)
        print('   weight partition', sorted(len(x) for x in f), ' f_0 =', f[0])
        for j, D in subsidiaries(f):
            decs = decompositions(D)
            names = sorted(set(' + '.join(sorted(name30(list(p)) for p in d)) for d in decs))
            print('   j=%d f_j=%s D=f_0-f_j=%s weight %d minimal=%s decompositions: %s' % (j, f[j], D, len(D), min_van30(D), names))
            for d in decs:
                print('      ', d)
    print()

    S = authors()
    q = io.StringIO()
    print('=== Part 3: authors code')
    T = pickle.load(open(AUTH + '/types.txt', 'rb'))
    R2 = [[2, [[1, 0]]]]
    R5 = [[5, [[1, 0]]]]
    R5R3t = [[5, [[1, 0]], [[3, [[1, 0]]]]]]
    nonmin8 = R5R3t + R2           # (R_5:R_3) (+) R_2, components in the authors' (descending) order
    print('R5R3 type in list:', R5R3t in T, ' weight', S.findWeightofType(R5R3t), ' nonmin8 weight', S.findWeightofType(nonmin8))
    prev = [t for t in T if S.findWeightofType(t) <= 18]
    bw = S.makeWeightMap(prev)
    with contextlib.redirect_stdout(q):
        aw = S.makeFullWeightMap(bw)
    print('nonmin8 in the full weight map at weight 8:', nonmin8 in aw[8], ' reversed order present:', (R2 + R5R3t) in aw[8])
    for k in (6, 12):
        f0 = [[1, 0], [30, k]]
        parts = S.makepart(19, 7)
        found = []
        for part in parts:
            if sorted(part) != [2, 2, 2, 2, 2, 3, 6]:
                continue
            ptl = S.genPTypeList(part, aw, 7, len(f0))
            combos = S.genSubTypeCombos(ptl, prev)
            for c in combos:
                tc = S.removeR2(c)
                if nonmin8 in tc and R5 in tc:
                    found.append((part, tc))
        print('f0 = 1+nu_30^%d: TypeGen combos with subsidiaries {(R_5:R_3)+R_2, R_5}: %d' % (k, len(found)))
        for part, tc in found:
            newT = [[7, f0] + tc]
            with contextlib.redirect_stdout(q):
                h = S.genFromType(newT)
                mv = S.isMinVan(h) if h else None
            print('   partition', part, 'type', S.typeToLatexString(newT))
            print('   genFromType ->', to210(h) if h else h, ' isMinVan ->', mv, ' weight', S.findWeightofType(newT))
            if h:
                # independent exact check of the authors' single sorou
                van, zeros, fl, distinct = check_minimal(to210(h), 210) if len(h) <= 22 else (None,) * 4
                print('   our exact check of that sorou: vanishes', van, ' zero subset sums', zeros, ' distinct', distinct)
                # the weight 8 subsidiary the authors built
                D8 = S.genFromTypeForF0(nonmin8, f0)
                print('   genFromTypeForF0((R_5:R_3)+R_2, f0) ->', to30(D8), ' (R_5:R_3) rep after rotateFor1:', to30(S.rotateFor1(S.genFromType(R5R3t))))
                print('   subtractF0 -> f_j =', to30(S.subtractF0(f0, S.ssort(D8))))
        # alignment sweep: put any root r of a (R_5:R_3) rotation at either root of f_0 and R_2 at the other root
        print('   alignment sweep over all placements of (R_5:R_3) and R_2 on the two roots of f_0 = {0,%d}:' % k)
        rep = to30(S.genFromType(R5R3t))
        good = Counter()
        sums = {}
        for flip in (0, 1):
            a, b = (0, k) if flip == 0 else (k, 0)
            for r in rep:
                X = sorted((x - r + a) % 30 for x in rep)       # (R_5:R_3) with root r moved onto a
                Rt = [b, (b + 15) % 30]
                D = sorted(X + Rt)
                fj = sorted(((x + 15) % 30) for x in D)
                for x in (0, k):
                    fj.remove((x + 15) % 30 + 0) if False else None
                # f_j = -(D minus f_0)
                Dm = Counter(D); Dm[0] -= 1; Dm[k] -= 1
                if min(Dm.values()) < 0:
                    continue
                fj = sorted(((x + 15) % 30) for x, c in Dm.items() for _ in range(c))
                # complete h with f_0 five times and an R_5 subsidiary f_5 = -(R_5 minus f_0)
                R5set = [0, 6, 12, 18, 24]
                R5rot = [(x + (0 if k % 6 == 0 else 0)) % 30 for x in R5set]
                f5c = Counter(R5rot); f5c[0] -= 1; f5c[k] -= 1
                f5 = sorted(((x + 15) % 30) for x, c in f5c.items() for _ in range(c))
                f = [[0, k]] * 5 + [f5, fj]
                K = sorted((30 * jj + 7 * bb) % 210 for jj in range(7) for bb in f[jj])
                van, zeros, fl, distinct = check_minimal(K, 210)
                ok = van and zeros == 2
                tag = 'flip%d root%d' % (flip, r)
                if ok:
                    sums[canon210(K)] = tag
                good[ok] += 1
                print('      %s: f_j=%s minimal=%s%s' % (tag, fj, ok, '  <- the authors\' placement' if (flip == 0 and r == rep[0]) else ''))
        print('   placements giving minimal sums:', good[True], 'of', sum(good.values()), '; distinct rotation classes among them:', len(sums))
    print()
    print('=== Part 4: Galois')
    units = [a for a in range(1, 30) if gcd(a, 30) == 1]
    for k in (6, 12):
        print('label %d -> {%s}' % (k, ', '.join('%d' % min((a * k) % 30, (-a * k) % 30) for a in units)))
    print('listed weight 19 top prime 7 types with f_0 label in {6,12} and a weight 8 subsidiary containing R_2:')
    n = 0
    for t in T:
        if len(t) == 1 and S.findWeightofType(t) == 19 and t[0][0] == 7 and t[0][1] in ([[1, 0], [30, 6]], [[1, 0], [30, 12]]):
            for sub in t[0][2:]:
                if R2[0] in sub and S.findWeightofType(sub) == 8:
                    n += 1; print('   ', S.typeToLatexString(t))
    print('   count:', n)
    print('listed weight 19 types containing the subsidiary (R_5:R_3)+R_2 (any f_0):')
    for t in T:
        if len(t) == 1 and S.findWeightofType(t) == 19 and nonmin8 in t[0][2:]:
            print('   ', S.typeToLatexString(t))

if __name__ == '__main__':
    main()
