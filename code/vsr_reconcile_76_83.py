#!/usr/bin/env python3
"""Reconcile '76 types' (CDK introduction) with the 83 entries of the released list at weights 2 to 16.
Counts the rows of the table of Theorem 3.3 in the LaTeX source of [CDK] v2 (a row with y in {...} stands
for len({...}) types), and the types of the released types.txt by weight (support.findWeightofType).
Usage: python3 -I vsr_reconcile_76_83.py CDK_TEX CDK_SRC
  CDK_TEX: the .tex file of arXiv 2008.11268v2 (e-print source); CDK_SRC: clone of the authors' code."""
import sys, re, pickle
from collections import Counter
tex, adir = sys.argv[1], sys.argv[2]
lines = open(tex, encoding='utf-8', errors='replace').read().split('\n')
a = next(i for i, l in enumerate(lines) if 'label{tab:mvs}' in l)
b = next(i for i in range(a, len(lines)) if 'end{longtable}' in lines[i])
rows, w = [], None
for l in lines[a:b]:
    c = [x.strip() for x in l.replace('\\\\', '').split('&')]
    if len(c) >= 5 and re.fullmatch(r'\$\d+\$', c[1] if len(c) > 1 else ''):
        if re.fullmatch(r'\$\d+\$', c[0]): w = int(c[0].strip('$'))
        rows.append([w, 1])
    m = re.search(r'y\\in\\\{([^}]*)\\\}', l)
    if m and rows: rows[-1][1] = len(m.group(1).split(','))
rowc, typec = Counter(), Counter()
for w, k in rows: rowc[w] += 1; typec[w] += k
sys.path.insert(0, adir); import support
types = pickle.load(open(adir + '/types.txt', 'rb'))
listed = Counter(support.findWeightofType(t) for t in types if len(t) == 1 and support.findWeightofType(t) <= 16)
print('w   rows(Thm3.3)  types(rows, y expanded)  types.txt')
for w in range(2, 17): print('%2d  %3d  %3d  %3d' % (w, rowc[w], typec[w], listed[w]))
print('total rows=%d expanded=%d types.txt=%d' % (sum(rowc.values()), sum(typec.values()), sum(listed.values())))
print('MATCH' if typec == +listed else 'MISMATCH')
