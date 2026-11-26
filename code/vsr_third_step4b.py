import os, sys
CDK = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to the clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
HERE = os.path.dirname(os.path.abspath(__file__))
"""Step 4b: expand the authors' own listed w21 types with top prime 7 and |f_0|=3 (66 types) with their genAllSorousOfMinVanType,
and test, for each of the 330 missing sums, whether some Galois conjugate lies in that expansion."""
import sys, json, pickle, io, contextlib, time
from math import gcd
sys.path.insert(0, CDK)
sys.path.insert(1, HERE)
import support, SorouGenerator as SG
from vsr_w21_lib import canon
types = pickle.load(open(CDK + '/types.txt', 'rb'))
L = [t for t in types if support.findWeightofType(t) == 21 and t[0][0] == 7 and len(t[0][1]) == 3 and len(t) == 1]
print('listed types expanded:', len(L))
N = 9699690
A = {}
t0 = time.time()
for t in L:
    with contextlib.redirect_stdout(io.StringIO()):
        outl = SG.genAllSorousOfMinVanType(t, {}, {})
    for s in outl:
        ex = sorted((r[1] * (N // r[0])) % N for r in s)
        g = N
        for e in ex: g = gcd(g, e - ex[0])
        n = N // g
        if n != 210: continue
        K = tuple(sorted(((e - ex[0]) // g) % n for e in ex))
        A.setdefault(canon(K), support.typeToLatexString(t))
print('expanded distinct sums with n=210:', len(A), 'secs %.0f' % (time.time() - t0))
fam = [tuple(x) for x in json.load(open('vsr_third_family.json'))['family_sums']]
units = [u for u in range(210) if gcd(u, 210) == 1]
hit = 0; hitu = {}
for K in fam:
    f = [u for u in units if canon(tuple(sorted((u * k) % 210 for k in K))) in A]
    if f: hit += 1
    hitu[len(f)] = hitu.get(len(f), 0) + 1
    assert K not in A
print('missing sums with at least one Galois conjugate in the authors expansion:', hit, 'of', len(fam))
print('histogram (#units giving a listed conjugate -> #sums):', sorted(hitu.items()))
ex1 = tuple(json.load(open('vsr_third_family.json'))['example'])
for u in units:
    c = canon(tuple(sorted((u * k) % 210 for k in ex1)))
    if c in A:
        print('example conjugate by u=%d is listed: %s  type %s' % (u, c, A[c])); break
