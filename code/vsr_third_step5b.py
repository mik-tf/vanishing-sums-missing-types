import os, sys
CDK = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to the clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
HERE = os.path.dirname(os.path.abspath(__file__))
"""Step 5b: the class (0,7,17) is accepted by isMinVan when injected but was not in the missing family. Expand its injected types and see whether the sums are already in the authors' expansion."""
import sys, pickle, io, contextlib, json
from math import gcd
sys.path.insert(0, CDK)
sys.path.insert(1, '.')
import support, SorouGenerator as SG
from vsr_w21_lib import canon
exec(open('vsr_third_step4b.py').read().split("fam = [tuple")[0].split('"""', 2)[2].replace("print('listed types expanded:', len(L))", ""))
prev = [t for t in types if support.findWeightofType(t) <= 20]
allw = support.makeFullWeightMap(support.makeWeightMap(prev))
def expand(nt):
    with contextlib.redirect_stdout(io.StringIO()):
        outl = SG.genAllSorousOfMinVanType(nt, {}, {})
    res = set()
    for s in outl:
        ex = sorted((r[1] * (N // r[0])) % N for r in s)
        g = N
        for e in ex: g = gcd(g, e - ex[0])
        if N // g != 210: continue
        res.add(canon(tuple(sorted(((e - ex[0]) // g) % 210 for e in ex))))
    return res
fam = {tuple(x) for x in json.load(open('vsr_third_family.json'))['family_sums']}
for lab in [(17, 7), (18, 7), (17, 6), (18, 6)]:
    f0 = [[1, 0], [30, lab[0]], [30, lab[1]]]
    tot = new = infam = 0
    for c in support.genSubTypeCombos(support.genPTypeList((3,) * 7, allw, 7, 3), prev):
        nt = [[7, f0] + support.removeR2(c)]
        if support.isMinVan(support.genFromType(nt)) and support.findWeightofType(nt) == 21:
            S = expand(nt)
            tot += len(S); new += len(S - set(A)); infam += len(S & fam)
    print('f0 labels', lab, ': sums', tot, ' not in authors expansion', new, ' of which in the 330 family', infam)
print('--- the sums of the (0,7,17) injection that are not in the 330 family')
allonly = None
import gzip
d = json.load(gzip.open('vsr21_run/cmp21.json.gz', 'rt'))['21']
only = {canon(__import__('vsr_w21_lib').reduce_to_210(S)) for S in d['only_ours']}
from vsr_w21_lib import type_key, is_min_van
f0 = [[1, 0], [30, 17], [30, 7]]
seen = set()
for c in support.genSubTypeCombos(support.genPTypeList((3,) * 7, allw, 7, 3), prev):
    nt = [[7, f0] + support.removeR2(c)]
    if support.isMinVan(support.genFromType(nt)) and support.findWeightofType(nt) == 21:
        for K in expand(nt) - fam:
            if K in seen: continue
            seen.add(K)
            k, f = type_key(list(K))
            print(K, 'in only_ours:', K in only, 'exact min van:', is_min_van(list(K), 210), 'normal form f0', k[1], 'subs', k[2], 'partition', k[0])
