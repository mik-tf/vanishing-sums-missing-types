#!/usr/bin/env python3 -I
"""Compare exact counts (files of 'n I nmult nsplit') with the Poonen-Rubinstein Theorem 1 formula
(typed from the arXiv TeX source, math/9508209) and the OEIS A006561 b-file.
Usage: compare_in.py b006561.txt counts1.txt [counts2.txt ...]"""
import sys
from fractions import Fraction as F
from math import comb
D = {2: lambda n: F(-5*n**3+45*n**2-70*n+24, 24), 4: lambda n: F(-3*n, 2), 6: lambda n: F(-45*n**2+262*n, 6),
     12: lambda n: 42*n, 18: lambda n: 60*n, 24: lambda n: 35*n, 30: lambda n: -38*n, 42: lambda n: -82*n,
     60: lambda n: -330*n, 84: lambda n: -144*n, 90: lambda n: -96*n, 120: lambda n: -144*n, 210: lambda n: -96*n}
def pr(n):
    v = F(comb(n, 4)) + sum(f(n) for m, f in D.items() if n % m == 0)
    assert v.denominator == 1
    return int(v)
oeis = {}
for l in open(sys.argv[1]):
    p = l.split()
    if len(p) == 2: oeis[int(p[0])] = int(p[1])
ours = {}; splits = 0
for fn in sys.argv[2:]:
    for l in open(fn):
        p = l.split(); n, c = int(p[0]), int(p[1]); splits += int(p[3]) if len(p) > 3 else 0
        assert ours.get(n, c) == c; ours[n] = c
ns = sorted(ours)
bad_pr = [n for n in ns if n >= 3 and ours[n] != pr(n)]
bad_oe = [n for n in ns if n >= 3 and ours[n] != oeis[n]]
bad_po = [n for n in ns if n >= 3 and pr(n) != oeis[n]]
print("n checked: %d..%d (%d values), missing in range: %s" % (ns[0], ns[-1], len(ns), [n for n in range(3, ns[-1]+1) if n not in ours]))
print("float-cluster exact splits:", splits)
print("ours != PR formula:", bad_pr); print("ours != OEIS:", bad_oe); print("PR formula != OEIS (same n):", bad_po)
print("PR formula vs OEIS over all b-file n=3..20000:", [n for n in oeis if n >= 3 and pr(n) != oeis[n]][:10], "mismatches" )
