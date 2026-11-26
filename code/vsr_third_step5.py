import os, sys
CDK = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to the clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
HERE = os.path.dirname(os.path.abspath(__file__))
"""Step 5: inject EVERY three-term f_0 (0,a,b), 1<=b<a<=29, into the authors' loop at weight 21 (prime 7, partition 3^7).
Reports which rotation/reflection classes of f_0 are accepted but never produced by genf0s."""
import sys, pickle, itertools, io, contextlib
sys.path.insert(0, CDK)
import support
types = pickle.load(open(CDK + '/types.txt', 'rb'))
W = support.findWeightofType
prev = [t for t in types if W(t) <= 20]
allw = support.makeFullWeightMap(support.makeWeightMap(prev))
part = (3,) * 7
def run(f0):
    out = []
    for c in support.genSubTypeCombos(support.genPTypeList(part, allw, 7, 3), prev):
        nt = [[7, f0] + support.removeR2(c)]
        if support.isMinVan(support.genFromType(nt)) and W(nt) == 21:
            out.append(nt)
    return out
def canon_set(S):
    best = None
    for sgn in (1, -1):
        for s in S:
            c = tuple(sorted((sgn * (e - s)) % 30 for e in S))
            best = c if best is None or c < best else best
    return best
G = {canon_set((0, x[1], y[1])) for _, x, y in support.genf0s(3, 7)}
gen_exact = {(x[1], y[1]) for _, x, y in support.genf0s(3, 7)}
acc = {}
for a in range(2, 30):
    for b in range(1, a):
        n = len(run([[1, 0], [30, a], [30, b]]))
        if n:
            acc.setdefault(canon_set((0, a, b)), []).append(((a, b), n))
print('classes (rot+refl) with accepted types:', len(acc))
for c, v in sorted(acc.items()):
    print(c, 'accepted types per labelling:', sorted({n for _, n in v}), 'produced by genf0s:', c in G)
