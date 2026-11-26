#!/usr/bin/env python3
"""Compare vsr_exact.py classes (JSON) with the authors' types.txt expanded to sums.
Normalisation: sums as multisets of exponents mod N, canonical form up to ROTATION only (no Galois).
Each expanded sum is also re-checked exactly (brute_minimal_vanishing, tensor basis, no floats).
Usage: python3 vsr_compare.py exact.json authors_dir WMIN WMAX out.json
The authors' code is imported only here, for the comparison (never in vsr_exact.py)."""
import sys, json, pickle, io, time, contextlib
from math import gcd
exact_json, adir, wmin, wmax, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
NW = int(sys.argv[6]) if len(sys.argv) > 6 else wmax  # WMAX the exact json was made with (fixes N)
sys.path.insert(0, adir)
d = json.load(open(exact_json))
N = d['N']
# import vsr_exact helpers with its own argv (WMAX must give the same N)
here = __file__.rsplit('/', 1)[0]
sys.path.insert(1, here)
_argv = sys.argv
sys.argv = ['vsr_exact.py', str(NW)]
import vsr_exact as VE
sys.argv = _argv
assert VE.N == N, (VE.N, N)
import support, SorouGenerator as SG
types = pickle.load(open(adir + '/types.txt', 'rb'))
by_w = {}
for t in types:
    by_w.setdefault(support.findWeightofType(t), []).append(t)
res = {}
for w in range(wmin, wmax + 1):
    t0 = time.time()
    sums = set()
    ntypes = 0
    for t in by_w.get(w, []):
        if len(t) != 1:
            continue
        ntypes += 1
        with contextlib.redirect_stdout(io.StringIO()):
            try:
                outl = SG.genAllSorousOfMinVanType(t, {}, {})
            except Exception as e:
                outl = []
        for s in outl:
            ex = [(r[1] * (N // r[0])) % N for r in s]
            sums.add(VE.canon(ex))
    ours = set(tuple(x) for x in d['classes'].get(str(w), []))
    bad = [list(s) for s in sums if not VE.brute_minimal_vanishing(s)]
    res[w] = dict(types=ntypes, authors=len(sums), ours=len(ours), only_authors=[list(s) for s in sums - ours],
                  only_ours=[list(s) for s in ours - sums], authors_not_exact=bad, secs=round(time.time() - t0, 1))
    r = res[w]
    print("w=%d types=%d authors_sums=%d ours=%d only_authors=%d only_ours=%d authors_fail_exact=%d secs=%.1f" %
          (w, ntypes, r['authors'], r['ours'], len(r['only_authors']), len(r['only_ours']), len(bad), r['secs']), flush=True)
json.dump(res, open(out, 'w'))
