#!/usr/bin/env python3
"""C6 for vsr-discrepancy-verify.md: why the authors' type generator misses A and B.
Usage: python3 -I vsr_verify_two_c6.py "$CDK_SRC"
Imports the authors' code (the object under test) only here."""
import sys, io, contextlib
from math import gcd
from itertools import combinations

adir = sys.argv[1]
sys.path.insert(0, adir)
import support, SorouGenerator as SG

A = [0, 2, 7, 16, 32, 46, 62, 76, 84, 92, 106, 122, 136, 152, 161, 166, 168]
B = [0, 2, 4, 9, 34, 60, 64, 86, 90, 94, 120, 124, 128, 150, 154, 180, 205]


def canon(ex, n):
    return min(tuple(sorted((e - s) % n for e in ex)) for s in set(ex))


def to30(sorou):
    return sorted((r[1] * (30 // r[0])) % 30 for r in sorou)


def diffs(S, n):
    """k in 1..n/2 such that some rotation of S contains {0, k} (i.e. two terms differ by +-k)."""
    return sorted({min((a - b) % n, (b - a) % n) for a, b in combinations(S, 2)} - {0})


# 1. The authors' single representative of (R5:2R3), as used by genFromType when building (R7 : f0 : (R5:2R3))
T52 = [[5, [[1, 0]], [[3, [[1, 0]]]], [[3, [[1, 0]]]]]]
rep = to30(support.genFromType(T52))
print("authors' representative of (R5:2R3), exponents mod 30:", rep)
print("  pair differences k (up to +-) available for f0 = 1 + nu_30^k:", diffs(rep, 30))

# 2. All sorou of type (R5:2R3) up to rotation, built from Definition 2.5 directly:
#    sum_j nu_5^j g_j, g_0 = 1, two of g_1..g_4 equal to nu_6 + nu_6^5 (so 1 - g_j = R_3 rotated), rest = 1.
#    term nu_5^j nu_6^b = nu_30^(6j + 5b).
allreps = set()
for J in combinations(range(1, 5), 2):
    S = []
    for j in range(5):
        S += [(6 * j + 5 * b) % 30 for b in ((1, 5) if j in J else (0,))]
    allreps.add(canon(S, 30))
print("all (R5:2R3) sorou up to rotation:", len(allreps))
union = set()
for S in sorted(allreps):
    print("  ", list(S), "differences", diffs(S, 30))
    union |= set(diffs(S, 30))
print("  union of differences:", sorted(union))

# 3. The authors' type generator test for f0 = 1 + nu_30^k, k = 1..14 (TypeGen.genNextTypes inner test)
for k in range(1, 15):
    t = [[7, [[1, 0], [30, k]], T52]]
    s = support.genFromType(t)
    ok = bool(s) and support.isMinVan(s)
    print(f"  k={k:2d}: genFromType {'False' if not s else 'sorou'}; accepted as type: {ok}")

# 4. Galois: sigma_17(A) has f0 label k = 4 (listed type); is it in the authors' expansion of that type?
def expand(k):
    t = [[7, [[1, 0], [30, k]], T52]]
    with contextlib.redirect_stdout(io.StringIO()):
        out = SG.genAllSorousOfMinVanType(t, {}, {})
    return {canon([(r[1] * (210 // r[0])) % 210 for r in s], 210) for s in out}

for name, S, a, k in (('A', A, 17, 4), ('B', B, 17, 14)):
    img = canon([a * e for e in S], 210)
    E = expand(k)
    print(f"sigma_{a}({name}) = {list(img)}; in authors' expansion of (R7 : 1+nu_30^{k} : (R5:2R3)) [{len(E)} sums]: {img in E}")
for k in (4, 14):
    E = expand(k)
    print(f"  expansion k={k}: {len(E)} sums; A in it: {canon(A, 210) in E}; B in it: {canon(B, 210) in E}")

# 5. Does the authors' expander produce A and B if handed the missing types directly?
for k in (1, 2, 8):
    try:
        E = expand(k)
        print(f"  expansion k={k}: {len(E)} sums; A in it: {canon(A, 210) in E}; B in it: {canon(B, 210) in E}")
    except Exception as e:
        print(f"  expansion k={k}: exception {type(e).__name__}: {e}")
# 6. Are the two (R5:2R3) classes related by complex conjugation or Galois (mod 30)?
c1, c2 = sorted(allreps)
print("  (R5:2R3) classes related by conjugation:", canon([-e for e in c1], 30) == c2,
      "; by sigma_a, a in (Z/30)^*:", [a for a in range(1, 30) if gcd(a, 30) == 1 and canon([a * e for e in c1], 30) == c2])
