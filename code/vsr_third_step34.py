import os, sys
CDK = os.environ.get('CDK_SRC') or sys.exit('set CDK_SRC to the clone of github.com/lchristie/Sums-of-Roots-of-Unity at the pinned commit (see REPRODUCE.md)')
HERE = os.path.dirname(os.path.abspath(__file__))
"""Steps 3 and 4: explicit smallest example, exact verification, Galois closure of the 330-sum family.
Reads the only_ours list of cmp21.json.gz (ours minus authors' expansion, up to rotation)."""
import sys, json, gzip, itertools
from math import gcd
sys.path.insert(0, HERE)
from vsr_w21_lib import *
ex = load_extras(HERE + '/vsr21_run/cmp21.json.gz', 21)
print('only_ours at w21:', len(ex))
fam = {}
for S in ex:
    K = reduce_to_210(S)
    key, f = type_key(K)
    if key[0] == (3,) * 7 and len(key[1]) == 3 and tuple(canon30(key[1])) in [(0, 6, 17), (0, 6, 18), (0, 7, 18)] or \
       (key[0] == (3,) * 7 and len(key[1]) == 3 and canon30(key[1]) in [(0,6,17),(0,6,18),(0,7,18)]):
        fam.setdefault(key, []).append(canon(K))
print('family types:', len(fam), 'sums:', sum(len(v) for v in fam.values()))
fam_sums = {s for v in fam.values() for s in v}
for k in sorted(fam):
    print(k[1], 'subs', len(k[2]), k[2][:1], 'nsums', len(fam[k]))
# step 3: smallest example = one subsidiary, f0 (0,6,17)
cand = [(k, v) for k, v in fam.items() if len(k[2]) == 1 and canon30(k[1]) == (0, 6, 17)]
k, v = cand[0]
s = sorted(v)[0]
print('\nEXAMPLE (', len(v), 'sums of this type; lexicographically least):', s)
print('weight', len(s), ' exact: minimal vanishing =', is_min_van(list(s), 210))
f = split7(list(s))
print('split mod 7 x 30 (k = 30a + 7b):', f)
nf = normal_form(list(s)); print('normal form f_0..f_6:', nf)
D = sub_D(nf); print('subsidiary D_j = f_0 - f_j (exponents of nu_30, minus = +15):', D, 'minimal:', minvan30(D[0][1]))
# explicit pieces by hand
f0 = nf[0]
print('f_0 =', f0, ' f_0 as roots nu_30^e: ', ['nu30^%d' % e for e in f0])
# Galois closure
units = [u for u in range(210) if gcd(u, 210) == 1]
def conj(K, u): return canon(tuple(sorted((u * k) % 210 for k in K)))
orb_in = orb_out = 0
unit_stat = {}
for K in fam_sums:
    for u in units:
        c = conj(K, u)
        unit_stat.setdefault(u, [0, 0])[0 if c in fam_sums else 1] += 1
inside = sum(v[0] for v in unit_stat.values()); outside = sum(v[1] for v in unit_stat.values())
print('\nGALOIS: pairs (sum, unit) =', len(fam_sums) * len(units), ' conjugate in family:', inside, ' not in family:', outside)
print('units with some conjugate outside family:', sorted(u for u, v in unit_stat.items() if v[1])[:60])
# for conjugates outside the family: are they in the authors' own expansion (i.e. not in only_ours)?  they are minimal vanishing weight 21; check type of conjugates
out_types = {}
for K in list(fam_sums):
    for u in units:
        c = conj(K, u)
        if c not in fam_sums:
            kk, _ = type_key(list(c))
            out_types.setdefault(kk, set()).add(c)
print('distinct types among conjugates outside the family:', len(out_types))
for kk in sorted(out_types)[:30]:
    print('  ', kk[1], kk[2][:1], 'n', len(out_types[kk]))
all_only = {canon(reduce_to_210(S)) for S in ex}
print('conjugates outside family that are themselves in only_ours (other missing types):', sum(1 for ts in out_types.values() for c in ts if c in all_only), 'of', sum(len(t) for t in out_types.values()))
json.dump({'family_sums': sorted(fam_sums), 'example': s}, open(HERE + '/vsr_third_family.json', 'w'))
