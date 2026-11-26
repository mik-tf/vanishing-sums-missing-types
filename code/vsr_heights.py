#!/usr/bin/env python3
"""Height (largest multiplicity of a term) distribution at weights 18 to 21, exact (weight 17: see Section 4, all height 1), no estimates.
Listed sums: the expansion of the types of [CDK] (authors' genAllSorousOfMinVanType, as in vsr_compare.py) minus the
non-minimal expansions recorded in the comparison file ('authors_not_exact', exact check). New sums: 'only_ours' of the
comparison file. Our sums = listed minimal sums + new sums (the comparison found none missing), so this is the height
distribution of everything our search finds. Also: relative order (lcm of orders of ratios) of every new sum.
Usage: python3 -I vsr_heights.py CDK_SRC vsr21_run  (about 90 min; reads cmp18..21)"""
import sys, io, gzip, json, pickle, contextlib
from math import gcd
from collections import Counter
adir, rdir = sys.argv[1], sys.argv[2]
N = 9699690
sys.path.insert(0, adir)
import support, SorouGenerator as SG
types = pickle.load(open(adir + '/types.txt', 'rb'))
by_w = {}
for t in types:
    by_w.setdefault(support.findWeightofType(t), []).append(t)
def height(ex): return max(Counter(ex).values())
def relorder(ex):
    g = N
    for e in ex: g = gcd(g, (e - ex[0]) % N)
    return N // g
out = {}
for w in range(18, 22):
    p = rdir + '/cmp%d.json' % w + ('.gz' if w == 21 else '')
    d = json.load(gzip.open(p, 'rt') if p.endswith('.gz') else open(p))[str(w)]
    bad = set(tuple(s) for s in d['authors_not_exact'])
    only = [tuple(s) for s in d['only_ours']]
    listed = set()
    for t in by_w.get(w, []):
        if len(t) != 1: continue
        with contextlib.redirect_stdout(io.StringIO()):
            try: o = SG.genAllSorousOfMinVanType(t, {}, {})
            except Exception: o = []
        for s in o:
            ex = sorted((r[1] * (N // r[0])) % N for r in s)
            listed.add(min(tuple(sorted((e - x) % N for e in ex)) for x in set(ex)))
    minimal = listed - bad
    hl = Counter(height(s) for s in minimal); hn = Counter(height(s) for s in only)
    ro = Counter(relorder(list(s)) for s in only)
    out[w] = dict(listed_expanded=len(listed), nonminimal=len(listed & bad), listed_minimal=len(minimal),
                  height_listed=dict(hl), height_new=dict(hn), relorder_new=dict(ro))
    print(w, json.dumps(out[w]), flush=True)
