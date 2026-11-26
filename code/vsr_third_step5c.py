import os, sys
CDK = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to the clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
HERE = os.path.dirname(os.path.abspath(__file__))
"""Step 5c: exact check (our verifier) of the representative sum genFromType builds for every injected type of the four accepted gap classes."""
import sys
from math import gcd
sys.path.insert(0, CDK); sys.path.insert(1, '.')
import pickle, support
from vsr_w21_lib import is_min_van, reduce_to_210
N = 9699690
types = pickle.load(open(CDK + '/types.txt', 'rb'))
prev = [t for t in types if support.findWeightofType(t) <= 20]
allw = support.makeFullWeightMap(support.makeWeightMap(prev))
for lab in [(17, 6), (18, 6), (18, 7), (17, 7)]:
    f0 = [[1, 0], [30, lab[0]], [30, lab[1]]]
    for c in support.genSubTypeCombos(support.genPTypeList((3,) * 7, allw, 7, 3), prev):
        nt = [[7, f0] + support.removeR2(c)]
        s = support.genFromType(nt)
        if support.isMinVan(s) and support.findWeightofType(nt) == 21:
            ex = [(r[1] * (N // r[0])) % N for r in s]
            try:
                ok = is_min_van(reduce_to_210(ex), 210)
            except AssertionError as e:
                ok = 'n!=210 (%s)' % e
            print(lab, support.typeToLatexString(nt), 'exact minimal vanishing:', ok)
