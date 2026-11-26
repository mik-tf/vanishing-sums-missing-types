import os, sys
CDK = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to the clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
HERE = os.path.dirname(os.path.abspath(__file__))
"""Bug 2 trace for the 34 (w21) and 10 (w20) unexplained new types. Authors' code imported unmodified from
$CDK_SRC (run with python -I). Usage: python -I vsr_w20_21_bug2_trace.py W out.json [maxtypes]
Per type key (partition, f_0 label set, D labels, as in vsr_w21_lib.type_key grouping):
 (a) replicate TypeGen.genNextTypes inner loop (prime 7) for that partition and f_0, with logging wrappers around
     support.genFromType / genFromTypeForF0 / subtractF0, for every combo whose piece signature matches the type;
 (b) placement sweep: replace genFromTypeForF0 by all rotations of the components of the subsidiary with f_0 inside D;
     keep placements whose full sum is accepted by support.isMinVan and lies in the type's sum set;
 (c) Galois: conjugates under (Z/210)* of every sum; listed iff not in only_ours."""
import sys, os, json, pickle, itertools, time, io, contextlib, gzip
from collections import defaultdict, Counter
sys.path.insert(0, CDK); sys.path.insert(1, HERE)
import support, SorouGenerator as SG
from vsr_w21_lib import *
W = int(sys.argv[1]); OUT = sys.argv[2]
MAXT = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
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

# ---- logging wrappers
EV = []
depth = [0]
orig_gft, orig_ff0, orig_sub = support.genFromType, support.genFromTypeForF0, support.subtractF0
def w_gft(T):
    depth[0] += 1
    try: return orig_gft(T)
    finally: depth[0] -= 1
def w_ff0(a, b):
    r = orig_ff0(a, b)
    if depth[0] == 1: EV.append(('ff0_false' if r is False else 'ff0_ok', len(a)))
    return r
def w_sub(a, b):
    r = orig_sub(a, b)
    if depth[0] == 1: EV.append(('sub_false' if r is False else 'sub_ok', len(b)))
    return r
support.genFromType, support.genFromTypeForF0, support.subtractF0 = w_gft, w_ff0, w_sub
# genFromType calls itself and the others via module globals: patched above; keep orig for placement run
def toK(sor):
    return sorted((r[1] * (210 // r[0])) % 210 for r in sor if 210 % r[0] == 0) if all(210 % r[0] == 0 for r in sor) else None
def sorou_to30(sor): return [(r[1] * (30 // r[0])) % 30 for r in sor]

def run_loop(part, f0):
    ptl = support.genPTypeList(part, allw, 7, len(f0))
    combos = support.genSubTypeCombos(ptl, prev)
    rows = []
    for c in combos:
        tc = support.removeR2(c)
        nt = [[7, f0] + tc]
        del EV[:]
        ts = support.genFromType(nt)
        ev = list(EV)
        ok = bool(ts) and support.isMinVan(ts) and WT(nt) == W
        rows.append(dict(tc=tc, sig=comb_sig(tc), ev=ev, built=bool(ts), minvan=ok,
                         canon=(canon(toK(ts)) if ts and toK(ts) else None), nonmin=[len(s) > 1 for s in tc]))
    return rows, len(combos)

# ---- placement sweep
def comp_exps(entry):
    s = support.rotateFor1(orig_gft([entry]))
    return sorou_to30(s)
def placements(subType, f0e, allclasses=False):
    if allclasses:
        compsets = [[list(cl) for cl in sorted(type_classes[TS([e])])] or [comp_exps(e)] for e in subType]
    else:
        compsets = [[comp_exps(e)] for e in subType]
    f0set = Counter(f0e)
    seen = set(); out = []
    for cs in itertools.product(*compsets):
      for rs in itertools.product(range(30), repeat=len(cs)):
        D = []
        for c, r in zip(cs, rs): D += [(x + r) % 30 for x in c]
        cd = Counter(D)
        if all(cd[x] >= n for x, n in f0set.items()):
            key = tuple(sorted(D))
            if key not in seen: seen.add(key); out.append((rs, key))
    return out

def sweep(nt, f0e, ours, allclasses=False):
    """nt = [[7,f0]+tc]; vary D of every nonminimal subtype over all placements; return stats."""
    entry = nt[0]; tc = entry[2:]
    nm = [i for i, s in enumerate(tc) if len(s) > 1 or allclasses]
    opts = [placements(tc[i], f0e, allclasses) for i in nm]
    total = 1
    for o in opts: total *= max(len(o), 1)
    if total > 200000: return dict(skipped=total)
    res = dict(total=total, minvan=0, in_type=0, witness=None)
    def fake(sub, f0):
        raise RuntimeError
    for choice in itertools.product(*opts):
        it = iter(choice)
        def patched(sub, f0, it=it):
            rs, key = next(it)
            return [[30, x] for x in key]
        support.genFromTypeForF0 = patched
        try:
            ts = orig_gft(nt)
        except Exception:
            ts = False
        finally:
            support.genFromTypeForF0 = w_ff0
        if ts and support.isMinVan(ts):
            res['minvan'] += 1
            k = toK(ts)
            if k and canon(k) in ours:
                res['in_type'] += 1
                if res['witness'] is None: res['witness'] = [[c[0] for c in ch] for ch in choice]
    return res

results = []
byloop = defaultdict(list)
for key in groups: byloop[(key[0], key[1])].append(key)
done = 0
for (pt, f0l), keys in sorted(byloop.items()):
    part = tuple(sorted(pt, reverse=True))
    f0 = [[1, 0]] + [[30, a] for a in sorted(f0l[1:], reverse=True)]
    if f0 not in support.genf0s(len(f0), 7):
        for key in keys: results.append(dict(key=str(key), error='f0 not in genf0s'))
        continue
    t0 = time.time()
    rows, ncomb = run_loop(part, f0)
    print('loop', part, f0, 'combos', ncomb, 'secs %.1f' % (time.time() - t0), flush=True)
    for key in keys:
        if done >= MAXT: break
        done += 1
        grp = groups[key]
        ours = {canon(K) for K, f in grp}
        sigs = set()
        for K, f in grp: sigs |= sums_signatures(f)
        match = [r for r in rows if r['sig'] in sigs]
        authors_hit = sum(1 for r in rows if r['minvan'] and r['canon'] in ours)
        st = Counter()
        for r in match:
            if r['minvan']: st['accepted_other_class' if r['canon'] not in ours else 'ACCEPTED_IN_TYPE'] += 1
            elif not r['built']:
                last = [e for e in r['ev'] if e[0] in ('ff0_false', 'sub_false')]
                st['not_built:' + (last[0][0] + ('' if last[0][0] == 'ff0_false' else (':nonmin_sub' if last[0][1] > 0 and False else ''))) if last else 'not_built:other'] += 1
            else: st['built_not_minvan'] += 1
        # sub_false detail: on minimal vs nonminimal subtype
        for r in match:
            if not r['built']:
                tcs = [i for i, s in enumerate(r['tc'])]
                subev = [e for e in r['ev'] if e[0].startswith('sub')]
        nmatch_nonmin = [r for r in match if any(r['nonmin'])]
        sw = None
        for r in match:
            if any(r['nonmin']) and not r['minvan']:
                nt = [[7, f0] + r['tc']]
                s = sweep(nt, [x for x in f0l], ours)
                if s.get('in_type'): sw = dict(s, combo=comb_sig(r['tc'])); break
                if sw is None: sw = dict(s, combo=comb_sig(r['tc']))
        sw2 = None
        for r in match:
            if any(r['nonmin']) and not r['minvan']:
                nt = [[7, f0] + r['tc']]
                sw2 = dict(sweep(nt, [x for x in f0l], ours, True), combo=comb_sig(r['tc'])); break
        # Galois
        units = [a for a in range(1, 210) if gcd(a, 210) == 1]
        listed_cnt = 0; none_cnt = 0
        for K, f in grp:
            L = any(canon([(a * k) % 210 for k in K]) not in only_ours_set for a in units if a != 1)
            listed_cnt += L
        res = dict(key=str(key), sums=len(grp), combos_total=len(rows), combos_matching=len(match),
                   stages=dict(st), authors_accept_in_type=authors_hit, sweep=sw, sweep_allclasses=sw2, galois_listed_sums=listed_cnt)
        results.append(res)
        print(json.dumps(res, default=str), flush=True)
json.dump(results, open(OUT, 'w'), default=str)
