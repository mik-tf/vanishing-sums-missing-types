import os, sys
CDK = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to the clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
HERE = os.path.dirname(os.path.abspath(__file__))
"""Step 2: run the authors' own TypeGen.genNextTypes loop body (prime 7, partition (3,)*7) for chosen f_0 sets,
using only their weight<=20 types as input. f_0 sets: authors' genf0s(3,7) output (control) and the three injected sets.
The authors' code is imported, never modified."""
import sys, pickle, io, contextlib, time
sys.path.insert(0, CDK)
import support
types = pickle.load(open(CDK + '/types.txt', 'rb'))
W = lambda t: support.findWeightofType(t)
prev = [t for t in types if W(t) <= 20]
print('prev types (w<=20):', len(prev), ' authors types at w21:', sum(1 for t in types if W(t) == 21))
bw = support.makeWeightMap(prev)
allw = support.makeFullWeightMap(bw)
part = [t for t in support.makepart(21, 7) if t[-1] == 3 or True]
part = (3,) * 7
print('weight-6 types with top prime < 7:', len(support.reduceByPs(allw[6], 7)), ' (all weight 6:', len(allw[6]), ')')
def run_f0(f0):
    out = []
    ptl = support.genPTypeList(part, allw, 7, len(f0))
    combos = support.genSubTypeCombos(ptl, prev)
    for c in combos:
        tc = support.removeR2(c)
        nt = [[7, f0] + tc]
        ts = support.genFromType(nt)
        if support.isMinVan(ts) and W(nt) == 21:
            out.append(nt)
    return out, len(combos)
inj = {(0, 6, 17): [[1, 0], [30, 17], [30, 6]], (0, 6, 18): [[1, 0], [30, 18], [30, 6]], (0, 7, 18): [[1, 0], [30, 18], [30, 7]]}
res = {}
for name, f0 in inj.items():
    t = time.time()
    out, nc = run_f0(f0)
    print('INJECT', name, 'f0=', f0, 'combos', nc, 'accepted by isMinVan with weight 21:', len(out), 'secs %.0f' % (time.time() - t), flush=True)
    for o in out:
        print('   ', support.typeToLatexString(o), flush=True)
    res[name] = out
# control: first, last and a mid authors f0, compare against authors' own listed w21 types
G = support.genf0s(3, 7)
listed = [t for t in types if W(t) == 21 and t[0][0] == 7 and len(t[0][1]) == 3]
print('authors listed w21 top prime 7 with |f0|=3:', len(listed))
ctrl = G[::15]
for f0 in ctrl:
    out, nc = run_f0(f0)
    inl = sum(1 for o in out if o in listed)
    print('CONTROL f0=', f0, 'combos', nc, 'accepted', len(out), 'of which in authors types.txt:', inl, flush=True)
# full control over all 91 authors f0 sets: accepted types, compared with the authors' own listing
tot = acc = 0
for f0 in G:
    out, nc = run_f0(f0)
    acc += len(out)
    tot += sum(1 for o in out if o in listed)
print('CONTROL ALL 91: accepted', acc, 'of which in types.txt', tot, ' (types.txt, weight 21, top prime 7, |f0|=3, total %d)' % len(listed))
