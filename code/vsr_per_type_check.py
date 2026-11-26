import os, sys
CDK = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to the clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
HERE = os.path.dirname(os.path.abspath(__file__))
#!/usr/bin/env python3
"""Per-type check: does every authors' type of weight W yield at least one minimal vanishing sum?
(vsr-per-type-check.md). Usage:
  python3 -I vsr_per_type_check.py AUTHORS_DIR CMP_JSON W NPROC OUT_JSON
Expansion: the authors' SorouGenerator.genAllSorousOfMinVanType, as in vsr_compare.py (N = 9699690).
Minimality: exact (relative order n, Phi_n integer vectors, meet in the middle). The only_authors set of
CMP_JSON (exactly verified non-minimal sums) is tried last; a type is zero-yield only after every sum was
tested exactly."""
import sys, io, json, time, pickle, contextlib
from math import gcd
from collections import defaultdict
from multiprocessing import Pool
import numpy as np
import sympy as sp

adir, cmpjson, W, NPROC, outjson = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
sys.path.insert(0, adir)
N = 9699690
x = sp.symbols('x')
_red = {}


def reducer(n):
    if n not in _red:
        phi = sp.Poly(sp.cyclotomic_poly(n, x), x)
        d = phi.degree()
        tab = np.zeros((n, d), dtype=np.int64)
        r = sp.Poly(1, x).rem(phi)
        for k in range(n):
            for (e,), c in r.terms():
                tab[k][e] = int(c)
            r = (r * sp.Poly(x, x)).rem(phi)
        _red[n] = tab
    return _red[n]


def subsets_sums(M):
    out = np.zeros((1, M.shape[1]), dtype=np.int64)
    for i in range(len(M)):
        out = np.concatenate([out, out + M[i]])
    return out


def is_minimal(S):
    """S: exponents mod N (multiset). Exact: vanishes and no proper nonempty subset vanishes."""
    S0 = sorted(S)
    g = N
    for e in S0:
        g = gcd(g, e - S0[0])
    n = N // g
    K = [((e - S0[0]) // g) % n for e in S0]
    M = reducer(n)[K]
    if np.any(M.sum(axis=0)):
        return False
    h = len(M) // 2
    A, B = subsets_sums(M[:h]), subsets_sums(M[h:])
    table = defaultdict(list)
    for mb in range(len(B)):
        table[B[mb].tobytes()].append(mb)
    la, lb = len(A) - 1, len(B) - 1
    for ma in range(len(A)):
        for mb in table.get((-A[ma]).tobytes(), []):
            if (ma == 0 and mb == 0) or (ma == la and mb == lb):
                continue
            return False
    return True


def canon(S):
    best = None
    for x0 in set(S):
        t = tuple(sorted((s - x0) % N for s in S))
        if best is None or t < best:
            best = t
    return best


import support, SorouGenerator as SG
types = pickle.load(open(adir + '/types.txt', 'rb'))
TW = [t for t in types if len(t) == 1 and support.findWeightofType(t) == W]
LOOK = set(tuple(s) for s in json.load(open(cmpjson))[str(W)]['only_authors'])


def work(i):
    t = TW[i]
    t0 = time.time()
    rec = dict(i=i, type=repr(t), latex=None, nsums=0, nlook=0, tested=0, minimal=0, error=None)
    try:
        rec['latex'] = support.typeToLatexString(t)
    except Exception:
        pass
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            outl = SG.genAllSorousOfMinVanType(t, {}, {})
        cs = {canon([(r[1] * (N // r[0])) % N for r in s]) for s in outl}
    except Exception as e:
        rec['error'] = repr(e)
        cs = set()
    rec['nsums'] = len(cs)
    first = sorted(c for c in cs if c not in LOOK)
    second = sorted(c for c in cs if c in LOOK)
    rec['nlook'] = len(second)
    for c in first + second:
        rec['tested'] += 1
        if is_minimal(list(c)):
            rec['minimal'] = 1
            break
    rec['secs'] = round(time.time() - t0, 1)
    return rec


if __name__ == '__main__':
    print("W=%d types=%d lookup=%d" % (W, len(TW), len(LOOK)), flush=True)
    res = []
    with Pool(NPROC) as p:
        for r in p.imap_unordered(work, range(len(TW))):
            res.append(r)
            if r['minimal'] == 0:
                print("ZERO", json.dumps(r), flush=True)
            if len(res) % 20 == 0:
                print("done %d/%d" % (len(res), len(TW)), flush=True)
    res.sort(key=lambda r: r['i'])
    zero = [r for r in res if r['minimal'] == 0]
    summ = dict(W=W, types=len(TW), with_minimal=len(TW) - len(zero), zero=len(zero),
                no_sums=sum(1 for r in res if r['nsums'] == 0), errors=sum(1 for r in res if r['error']))
    json.dump(dict(summary=summ, zero=zero, per_type=res), open(outjson, 'w'))
    print("SUMMARY", json.dumps(summ), flush=True)
