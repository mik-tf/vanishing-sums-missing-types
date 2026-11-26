import os, sys
CDK = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to the clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
HERE = os.path.dirname(os.path.abspath(__file__))
"""Final summary for weights 18 to 21 (weight 17 is two sums, from the paper): new types and sums by mechanism, and
Galois status (a sum is 'recoverable' if some conjugate sigma_a, a in (Z/210)*, is not in only_ours, hence is a sum the authors list).
Mechanism rule (the one used in vsr_w20_21_bug2_trace.py and vsr_w21_hybrid_trace.py):
 third  : f_0 not in support.genf0s (partition (3^7), weight 21 only)
 bug1   : f_0 label 2 or 8 (single stored class of (R_5:2R_3) lacks f_0)
 hybrid : partition (2,2,2,2,2,5,6), D classes include (0,1,2,12,13,19,20) and a nonmin8, f_0 label 1,6,11,12
 bug2   : the rest (non-minimal subsidiary).
Usage: python -I vsr_w17_21_summary.py out.json"""
import sys, json
from collections import defaultdict
sys.path.insert(0, CDK); sys.path.insert(1, HERE)
import support
from vsr_w21_lib import *
out = {}
for W in (18, 19, 20, 21):
    ex = load_extras(HERE + ('/vsr21_run/cmp21.json.gz' if W == 21 else '/vsr21_run/cmp%d.json' % W), W)
    ours = {canon(reduce_to_210(S)) for S in ex}
    units = [a for a in range(2, 210) if gcd(a, 210) == 1]
    groups = defaultdict(list)
    for S in ex:
        K = reduce_to_210(S); f = normal_form(K)
        lab = tuple(sorted(('nonmin%d' % len(D)) if not minvan30(D) else str(canon30(D)) for j, D in sub_D(f)))
        groups[(tuple(sorted(len(t) for t in f)), tuple(f[0]), lab)].append(K)
    rows = []
    for (pt, f0, lab), Ks in groups.items():
        f0full = [[1, 0]] + [[30, a] for a in sorted(f0[1:], reverse=True)]
        if f0full not in support.genf0s(len(f0full), 7): mech = 'third'
        elif len(f0) == 2 and f0[1] in (2, 8): mech = 'bug1'
        elif pt == (2, 2, 2, 2, 2, 5, 6) and '(0, 1, 2, 12, 13, 19, 20)' in lab and 'nonmin8' in lab: mech = 'hybrid'
        else: mech = 'bug2'
        L = sum(any(canon([(a * k) % 210 for k in K]) not in ours for a in units) for K in Ks)
        rows.append(dict(w=W, part=pt, f0=f0, D=lab, mech=mech, sums=len(Ks), galois_listed=L))
    out[W] = rows
    print(W, len(ex), len(rows), flush=True)
json.dump(out, open(sys.argv[1], 'w'), default=str)
