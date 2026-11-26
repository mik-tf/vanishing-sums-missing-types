import os, sys
CDK = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to the clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
HERE = os.path.dirname(os.path.abspath(__file__))
"""Hybrid check for the 4 weight 21 types left unexplained by vsr_w20_21_bug2_trace.py: partition (2,2,2,2,2,5,6),
f_0 labels 1, 6, 11, 12, D = (R_5:2R_3) class 1 (0,1,2,12,13,19,20) plus a non-minimal weight 8 subsidiary
(R_5:R_3)+R_2. Setup copied from vsr_w20_21_bug2_trace.py (authors' code imported unmodified, python -I).
Variants of the outer body of support.genFromType (copied line for line, authors' subtractF0, ssort, fromSubSorous, isMinVan):
 V0 authors' call (genFromType as is); V1 minimal subsidiary class and rotation varied, nonmin placement as authors;
 V2 minimal as authors (stored class), nonmin placements swept; V3 both varied jointly.
Usage: python -I vsr_w21_hybrid_trace.py out.json"""

import sys, os, json, pickle, itertools, time, io, contextlib, gzip
from collections import defaultdict, Counter
sys.path.insert(0, CDK); sys.path.insert(1, HERE)
import support, SorouGenerator as SG
from vsr_w21_lib import *
W = 21; OUT = sys.argv[1]
MAXT = 10**9
path = HERE + ('/vsr21_run/cmp21.json.gz' if W == 21 else '/vsr21_run/cmp20.json')
ex = load_extras(path, W)
types = pickle.load(open(CDK + '/types.txt', 'rb'))
WT = support.findWeightofType
prev = [t for t in types if WT(t) <= W - 1]
allw = support.makeFullWeightMap(support.makeWeightMap(prev))
TS = lambda t: support.typeToLatexString(t)

# ---- piece type table: class over mu_30 -> authors' minimal type string
piece_type = {}
for t in types:
    w = WT(t)
    if len(t) != 1 or w > 10: continue
    with contextlib.redirect_stdout(io.StringIO()):
        try: outl = SG.genAllSorousOfMinVanType(t, {}, {})
        except Exception: continue
    for s in outl:
        if any(30 % r[0] for r in s): break
        e = [(r[1] * (30 // r[0])) % 30 for r in s]
        if minvan30(e): piece_type.setdefault(canon30(e), set()).add(TS(t))
type_classes = defaultdict(set)
for cl, names in piece_type.items():
    for nme in names: type_classes[nme].add(cl)
print('piece classes', len(piece_type), flush=True)

# ---- group our sums into types (same key as groups21.pkl)
groups = defaultdict(list)
for S in ex:
    K = reduce_to_210(S); f = normal_form(K)
    Ds = sub_D(f)
    lab = tuple(sorted(('nonmin%d' % len(D)) if not minvan30(D) else str(canon30(D)) for j, D in Ds))
    groups[(tuple(sorted(len(t) for t in f)), tuple(f[0]), lab)].append((K, f))
print('types', len(groups), 'sums', len(ex), flush=True)
ours_by_canon = {canon(K): None for g in groups.values() for K, f in g}
only_ours_set = set(ours_by_canon)

dcache = {}
def decomps(D):
    c = canon30(D)
    if c not in dcache:
        opts = set()
        for dec in minimal_pieces(c):
            names = []
            for pc in dec:
                cl = canon30(pc)
                names.append(sorted(piece_type.get(cl, {'?w%d' % len(pc)})))
            for choice in itertools.product(*names):
                opts.add(tuple(sorted(choice)))
        dcache[c] = opts
    return dcache[c]
def sums_signatures(f):
    per = [sorted(decomps(D)) for j, D in sub_D(f)]
    return {tuple(sorted(c)) for c in itertools.product(*per)}

def comb_sig(tc):
    return tuple(sorted(tuple(sorted(TS([e]) for e in sub)) for sub in tc))


orig_gft = support.genFromType
def toK(sor):
    return sorted((r[1] * (210 // r[0])) % 210 for r in sor) if all(210 % r[0] == 0 for r in sor) else None
def comp_exps(entry):
    s = support.rotateFor1(orig_gft([entry])); return [(r[1] * (30 // r[0])) % 30 for r in s]
def placements(subType, f0e):
    compsets = [[comp_exps(e)] for e in subType]
    f0set = Counter(f0e); seen = set(); out = []
    for cs in itertools.product(*compsets):
        for rs in itertools.product(range(30), repeat=len(cs)):
            D = []
            for c, r in zip(cs, rs): D += [(x + r) % 30 for x in c]
            cd = Counter(D)
            if all(cd[x] >= n for x, n in f0set.items()):
                key = tuple(sorted(D))
                if key not in seen: seen.add(key); out.append(key)
    return out

def outer(prime, f0, subs):
    """body of support.genFromType for one [prime, f0, T_1..T_j]; subs[i] = sorou (list of [30,x]) for subtype i."""
    differences = [support.ssort(s) for s in subs]
    subSorous = [f0]
    for item in differences:
        r = support.subtractF0(f0, item)
        if not r: return False
        subSorous.append(r)
    for _ in range(prime - len(subs) - 1): subSorous.append(f0)
    sS = [prime] + [[i, subSorous[i]] for i in range(prime)]
    return support.ssort(support.fromSubSorous(sS))

def judge(ts, ours, res):
    res['built'] += bool(ts)
    if ts and support.isMinVan(ts):
        res['minvan'] += 1
        k = toK(ts)
        if k and canon(k) in ours:
            res['in_type'] += 1; res.setdefault('seen', set()).add(canon(k))
            if res['witness'] is None: res['witness'] = sorted(k)

results = []
KEYS = [k for k in groups if k[0] == (2,2,2,2,2,5,6) and '(0, 1, 2, 12, 13, 19, 20)' in k[2] and 'nonmin8' in k[2]]
for key in sorted(KEYS):
    f0l = list(key[1]); f0 = [[1, 0]] + [[30, a] for a in sorted(f0l[1:], reverse=True)]
    assert f0 in support.genf0s(len(f0), 7)
    ours = {canon(K) for K, f in groups[key]}
    part = (5, 6, 2, 2, 2, 2, 2)
    ptl = support.genPTypeList(tuple(sorted(key[0], reverse=True)), allw, 7, len(f0))
    combos = support.genSubTypeCombos(ptl, prev)
    sigs = set()
    for K, f in groups[key]: sigs |= sums_signatures(f)
    match = [support.removeR2(c) for c in combos if comb_sig(support.removeR2(c)) in sigs]
    for tc in match:
        mi = [i for i, s in enumerate(tc) if len(s) == 1][0]; ni = [i for i, s in enumerate(tc) if len(s) > 1][0]
        nt = [[7, f0] + tc]
        # V0: authors' call
        ts0 = orig_gft(nt)
        stored = comp_exps(tc[mi][0])
        cls_stored = canon30(stored)
        r0 = dict(built=bool(ts0), minvan=bool(ts0 and support.isMinVan(ts0)),
                  weight_ok=support.findWeightofType(nt) == 21, stored_class=cls_stored,
                  authors_nonmin_D=None)
        # authors' own nonmin sorou for the record
        an = support.genFromTypeForF0(tc[ni], f0)
        r0['authors_nonmin_D'] = sorted((x[1] * (30 // x[0])) % 30 for x in an)
        r0['authors_stage'] = 'built, isMinVan False' if ts0 and not support.isMinVan(ts0) else ('not built' if not ts0 else 'accepted')
        cls = sorted(type_classes[TS([tc[mi][0]])])
        mrots = []   # all rotations of every class of the minimal subsidiary
        for cl in cls:
            seen = set()
            for r in range(30):
                e = tuple((x + r) % 30 for x in cl)
                if e not in seen: seen.add(e); mrots.append((cl, [[30, x] for x in e]))
        nm_auth = [[30, x] for x in r0['authors_nonmin_D']]
        nm_all = [[[30, x] for x in k] for k in placements(tc[ni], f0l)]
        stored_sor = orig_gft([tc[mi][0]])
        def run(minopts, nmopts):
            res = dict(tried=0, built=0, minvan=0, in_type=0, witness=None); per = {}
            for cl, ms in minopts:
                for ns in nmopts:
                    subs = [None, None]; subs[mi] = ms; subs[ni] = ns
                    ts = outer(7, f0, subs)
                    res['tried'] += 1
                    before = res['in_type']
                    judge(ts, ours, res)
                    if res['in_type'] > before and 'choice' not in res: res['choice'] = dict(minimal_class=list(cl), minimal_exps=sorted(x[1] for x in ms), nonmin_D=sorted(x[1] for x in ns))
                    if res['in_type'] > before: per[str(cl)] = per.get(str(cl), 0) + 1
            res['in_type_by_minimal_class'] = per; res['classes_covered'] = len(res.pop('seen', set())); res['classes_in_type'] = len(ours)
            return res
        stored_opt = [(cls_stored, stored_sor)]
        # V0 replay through the outer body (must equal V0 above)
        V0b = run(stored_opt, [nm_auth])
        V1 = run(mrots, [nm_auth]); V2 = run(stored_opt, nm_all); V3 = run(mrots, nm_all)
        # exact authors' fix test: which class does the type need (class of D in the type)
        res = dict(key=str(key), combo=comb_sig(tc), sums=len(groups[key]), V0_authors_call=r0, V0_replay=V0b, V1_minimal_class_only=V1,
                   V2_nonmin_placement_only=V2, V3_both=V3, minimal_classes=[list(c) for c in cls], stored_class=list(cls_stored))
        results.append(res); print(json.dumps(res, default=str), flush=True)
json.dump(results, open(OUT, 'w'), default=str)
