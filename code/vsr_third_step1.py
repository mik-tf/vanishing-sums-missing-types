import os, sys
CDK = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to the clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
HERE = os.path.dirname(os.path.abspath(__file__))
"""Step 1: authors' genf0s(3,7) membership test for the three missing f_0 sets, up to rotation and reflection."""
import sys, pickle
sys.path.insert(0, CDK)
import support
G = support.genf0s(3, 7)
print('genf0s(3,7):', len(G), 'sets; example', G[0], G[-1])
assert all(g[0] == [1, 0] and all(x[0] == 30 for x in g[1:]) for g in G)
gen_sets = [tuple(sorted([0] + [x[1] for x in g[1:]])) for g in G]
def forms(S):
    out = set()
    for sgn in (1, -1):
        for s in S:
            out.add(tuple(sorted((sgn * (e - s)) % 30 for e in S)))
    return out
gen_forms = set(gen_sets)
for S in [(0, 6, 17), (0, 6, 18), (0, 7, 18)]:
    F = forms(S)
    print('target', S, 'all rotation/reflection forms:', sorted(F))
    print('   in genf0s output (any form):', bool(F & gen_forms))
    # forms with 0 in the set and other labels in 1..14 (the only shape genf0s can emit)
    print('   forms with both other labels in 1..14:', [f for f in F if f[0] == 0 and max(f) <= 14])
# is every generated set in an arc of at most 14 steps; are there ANY generated sets with 0 in the interior of hull
print('max label over all generated sets:', max(max(s) for s in gen_sets))
# all 3-subsets of Z/30 up to rotation and reflection vs generated
allc = set()
import itertools
for c in itertools.combinations(range(30), 3):
    allc.add(min(forms(c)))
gen_c = {min(forms(s)) for s in gen_sets}
print('3-subsets of Z/30 up to rot+refl:', len(allc), 'covered by genf0s:', len(gen_c), 'not covered:', len(allc - gen_c))
miss = sorted(allc - gen_c)
print('not covered classes (canonical form):', miss)
# Galois (unit multiplication mod 30) classes of the f_0 sets
units = [u for u in range(30) if __import__('math').gcd(u, 30) == 1]
def gforms(S):
    out = set()
    for u in units:
        out |= forms(tuple((u * e) % 30 for e in S))
    return out
for S in [(0, 6, 17), (0, 6, 18), (0, 7, 18)]:
    GF = gforms(S)
    print('Galois-orbit (mod 30, with rotation) of', S, ':', sorted(GF), ' hits genf0s:', bool(GF & gen_forms))
