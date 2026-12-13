#!/usr/bin/env python3 -I
"""Compare the weight<=12 minimal vanishing sums found by vsr_exact.py (json) with Table 1 of
Poonen-Rubinstein, by weight and by type.  A class is labelled by (relative order, sorted sizes of the
fibres of its exponents over the top prime p: the group sizes |f_j| of h = sum nu_p^j f_j).
Usage: types_w12.py vsr12.json"""
import sys, json
from math import gcd
from collections import Counter
d = json.load(open(sys.argv[1])); N = d['N']
def order(S):
    r = 1
    for s in S: o = N // gcd(N, s); r = r * o // gcd(r, o)
    return r
def top(m):
    p = [q for q in range(2, m + 1) if m % q == 0 and all(q % t for t in range(2, q))]
    return max(p)
got = Counter()
for w, L in d['classes'].items():
    for S in L:
        m = order(S); p = top(m)
        if m % 2 == 0 and m > 2: m //= 2  # our canonical form may carry a factor 2 (rotation by -1); relative order is only defined up to it
        sizes = tuple(sorted(Counter(x % p for x in S).values(), reverse=True))
        got[(int(w), m, sizes)] += 1
# Table 1 of Poonen and Rubinstein (PR98): type -> (weight, relative order, fibre sizes, count)
def T(w, m, sizes, c): return ((w, m, tuple(sorted(sizes, reverse=True))), c)
exp = dict([
 T(2,2,[1,1],1), T(3,3,[1]*3,1), T(5,5,[1]*5,1), T(6,15,[2]+[1]*4,1),
 T(7,15,[2,2]+[1]*3,2), T(7,7,[1]*7,1), T(8,15,[2,2,2,1,1],2), T(8,21,[2]+[1]*6,1),
 T(9,15,[2,2,2,2,1],1), T(9,21,[2,2]+[1]*5,3), T(10,21,[2,2,2]+[1]*4,5), T(10,35,[4]+[1]*6,1),
 T(11,21,[2]*4+[1]*3,5), T(11,105,[4,2]+[1]*5,6), T(11,105,[5]+[1]*6,6), T(11,11,[1]*11,1),
 T(12,21,[2]*5+[1]*2,3), T(12,105,[4,2,2]+[1]*4,15), T(12,105,[5,2]+[1]*5,36), T(12,105,[6]+[1]*6,14), T(12,33,[2]+[1]*10,1)])
print("PR98 Table 1 total:", sum(exp.values()), " ours total:", sum(got.values()))
ok = True
for k in sorted(set(exp) | set(got)):
    flag = "" if exp.get(k, 0) == got.get(k, 0) else "  MISMATCH"
    if flag: ok = False
    print(k, "PR98", exp.get(k, 0), "ours", got.get(k, 0), flag)
print("ALL TYPES MATCH" if ok else "DIFFERENCES FOUND")
