#!/usr/bin/env python3
"""One explicit weight 21 sum of the hybrid mechanism (f_0 = 1 + nu_30, partition (2,2,2,2,2,5,6)), taken from the
extra sums of the comparison (vsr21_run/cmp21.json.gz), with an independent exact check: sympy Phi_210 reduction
(vanishing) and a meet-in-the-middle count of vanishing subsets over all 2^21 (expect exactly 2: empty and full).
Usage: python3 -I vsr_hybrid_example.py   (about 1 minute; run from this directory)"""
import os, sys, itertools
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from vsr_w21_lib import load_extras, reduce_to_210, normal_form, sub_D, canon30, minvan30
import sympy as sp
x = sp.symbols('x'); P = sp.Poly(sp.cyclotomic_poly(210, x), x)
ex = load_extras(HERE + '/vsr21_run/cmp21.json.gz', 21)
cand = []
for S in ex:
    K = reduce_to_210(S); f = normal_form(K)
    if tuple(sorted(len(t) for t in f)) == (2, 2, 2, 2, 2, 5, 6) and tuple(f[0]) == (0, 1):
        lab = tuple(sorted(('nonmin%d' % len(D)) if not minvan30(D) else str(canon30(D)) for j, D in sub_D(f)))
        if '(0, 1, 2, 12, 13, 19, 20)' in lab and 'nonmin8' in lab: cand.append((sorted(K), f))
cand.sort(key=lambda c: c[0])
K, f = cand[0]
print('hybrid sums with f_0 label 1 among the extras:', len(cand))
print('exponents of nu_210:', K)
print('normal form f_j (exponents of nu_30), j = 0..6:', [list(t) for t in f])
vec = lambda k: [int(c) for c in (sp.Poly(x ** k, x).rem(P)).all_coeffs()[::-1]] + [0] * 0
def v(k):
    r = sp.Poly(x ** k, x).rem(P).all_coeffs()[::-1]
    return tuple(int(c) for c in r) + (0,) * (48 - len(r))
vs = [v(k) for k in K]
tot = [sum(c) for c in zip(*vs)]
print('sum modulo Phi_210 is zero:', not any(tot), '; distinct terms:', len(set(K)) == len(K))
def sums(vv):
    d = defaultdict(int)
    for m in range(1 << len(vv)):
        s = [0] * 48
        for i in range(len(vv)):
            if m >> i & 1:
                s = [a + b for a, b in zip(s, vv[i])]
        d[tuple(s)] += 1
    return d
A = sums(vs[:10]); B = sums(vs[10:])
zero = sum(c * B.get(tuple(-a for a in s), 0) for s, c in A.items())
print('vanishing subsets among 2^21 (empty and full included):', zero)
