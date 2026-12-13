#!/usr/bin/env python3
"""Figures of the missing-types paper. Data are read from code/vsr_verify_two.py (sums A, B as
exponents mod 510510), from paper.md (results table) and from the orbit
definition k -> a k mod 30. Output: vector PDFs in ../../figures/.
Run: python3 -I make_figures.py   (needs numpy, matplotlib)"""
import re, math, pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

HERE = pathlib.Path(__file__).resolve().parent
PAPER = HERE.parent.parent
OUT = PAPER / "figures"
OUT.mkdir(exist_ok=True)
plt.rcParams.update({
    "font.family": "serif", "mathtext.fontset": "cm",
    "font.serif": ["CMU Serif", "DejaVu Serif"], "font.size": 9,
    "pdf.fonttype": 42, "axes.unicode_minus": False,
})


def load_sums():
    src = (PAPER / "code" / "vsr_verify_two.py").read_text()
    out = {}
    for name in "AB":
        m = re.search(rf"^{name}510 = \[([^\]]*)\]", src, re.M)
        v = [int(t) for t in m.group(1).split(",")]
        assert all(t % 2431 == 0 for t in v)
        out[name] = [(t // 2431) % 210 for t in v]
    return out


def fig_vanishing(A):
    n = 210
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.1))
    th = np.linspace(0, 2 * np.pi, 400)
    a1.plot(np.cos(th), np.sin(th), color="0.75", lw=0.6)
    for k in range(n):
        t = 2 * np.pi * k / n
        a1.plot([1.0 * np.cos(t), 1.05 * np.cos(t)], [np.sin(t), 1.05 * np.sin(t)],
                color="0.7", lw=0.4)
    for k in sorted(A):
        t = 2 * np.pi * k / n
        a1.annotate("", xy=(np.cos(t), np.sin(t)), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", lw=0.8, color="k",
                                    shrinkA=0, shrinkB=0, mutation_scale=7))
    a1.plot(0, 0, "ko", ms=3)
    a1.set_title(r"17 roots of $A$ among the 210th roots", fontsize=9)
    # right: head to tail
    pts = [0j]
    for k in sorted(A):
        pts.append(pts[-1] + np.exp(2j * np.pi * k / n))
    assert abs(pts[-1]) < 1e-9
    P = np.array(pts)
    for i in range(len(A)):
        a2.annotate("", xy=(P[i + 1].real, P[i + 1].imag), xytext=(P[i].real, P[i].imag),
                    arrowprops=dict(arrowstyle="-|>", lw=0.8, color="k",
                                    shrinkA=0, shrinkB=0, mutation_scale=7))
    a2.plot(0, 0, "o", ms=7, mfc="white", mec="k", mew=1.2, zorder=5)
    a2.annotate(r"start and end", (0, 0), (0.4, -0.75), fontsize=8,
                textcoords="data", arrowprops=dict(arrowstyle="-", lw=0.5))
    a2.set_title(r"the same 17 vectors, head to tail", fontsize=9)
    for ax, lim in ((a1, 1.25), (a2, None)):
        ax.set_aspect("equal"); ax.axis("off")
    a1.set_xlim(-1.25, 1.25); a1.set_ylim(-1.25, 1.25)
    a2.set_xlim(P.real.min() - 0.5, P.real.max() + 1.2); a2.set_ylim(P.imag.min() - 1.4, P.imag.max() + 0.5)
    fig.tight_layout()
    fig.savefig(OUT / "fig-vanishing.pdf")
    plt.close(fig)


def box(ax, x, y, w, h, text, ls="-", lw=0.9, fs=8.5, hatch=None):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.06", fc="white", ec="k",
                 ls=ls, lw=lw, hatch=hatch))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs)


def arrow(ax, p, q):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", lw=0.8,
                shrinkA=0, shrinkB=0, mutation_scale=7))


def fig_structure():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.set_xlim(0, 10.3); ax.set_ylim(-0.4, 5.2); ax.axis("off")
    box(ax, 5, 4.7, 5.6, 0.7, r"$R_7$: rotate a piece $f_0 - f_6$ by $\nu_7$ ($7$-fold)")
    box(ax, 2.2, 3.1, 3.6, 0.9, r"6 slots: $f_0 = 1+\nu_{15}$" "\n" r"weight 2 each")
    box(ax, 7.4, 3.1, 4.2, 0.9, r"1 slot: $f_0 - (R_5 : 2R_3)$" "\n" r"weight $7-2=5$")
    arrow(ax, (4.2, 4.35), (2.4, 3.55)); arrow(ax, (5.8, 4.35), (7.0, 3.55))
    box(ax, 7.4, 1.35, 4.8, 0.95, r"the piece $(R_5 : 2R_3)$, weight 7" "\n" r"must contain $f_0$ after a rotation",
        ls=(0, (4, 2)), lw=1.8)
    arrow(ax, (7.4, 2.65), (7.4, 1.85))
    box(ax, 5.8, 0.0, 2.4, 0.5, r"$R_5$ ($5$-fold)", fs=8)
    box(ax, 8.6, 0.0, 2.8, 0.5, r"$2R_3$ ($3$-fold, twice)", fs=8)
    arrow(ax, (6.9, 0.85), (6.0, 0.28)); arrow(ax, (8.0, 0.85), (8.4, 0.28))
    ax.text(0.2, 1.35, r"TypeGen stores one" "\n" r"representative of this piece;" "\n" r"for $f_0=1+\nu_{15}$ no" "\n" r"rotation of it contains $f_0$:" "\n" r"the type is dropped.",
            fontsize=8, va="center", ha="left")
    ax.annotate("", xy=(4.95, 1.35), xytext=(3.2, 1.35),
                arrowprops=dict(arrowstyle="-|>", lw=1.2, ls=(0, (4, 2))))
    fig.savefig(OUT / "fig-structure.pdf")
    plt.close(fig)


def orbit(k, m=30):
    from math import gcd
    return sorted({(a * k) % m for a in range(1, m) if gcd(a, m) == 1})


def fig_orbits():
    m = 30
    orbs = [orbit(1), orbit(2), orbit(6), orbit(10)]
    assert orbs[0] == [1, 7, 11, 13, 17, 19, 23, 29]
    assert orbs[1] == [2, 4, 8, 14, 16, 22, 26, 28]
    assert orbs[2] == [6, 12, 18, 24] and orbs[3] == [10, 20]
    styles = ["-", "--", ":", "-."]
    mk = ["o", "s", "^", "D"]
    sg = lambda k: min(k, m - k)
    listed1 = {1, 4, 6, 7, 10, 11, 12, 13, 14}  # types (R_7 : 1+nu : (R_5 : 2R_3)) of the table
    missing1 = {2, 8}
    missing2 = {6, 12}
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.3))
    for ax, which in zip(axs, (1, 2)):
        ax.set_aspect("equal"); ax.axis("off")
        pos = lambda k: (np.sin(2 * np.pi * k / m), np.cos(2 * np.pi * k / m))
        for o, ls in zip(orbs, styles):
            if len(o) == 2:
                ax.plot(*zip(*[pos(k) for k in o]), color="k", ls=ls, lw=0.8)
            else:
                # chords between k and -k, and a closed path through the orbit
                ring = sorted(o)
                ax.plot(*zip(*[pos(k) for k in ring + ring[:1]]), color="k", ls=ls, lw=0.8)
        for k in range(m):
            x, y = pos(k)
            inorb = [i for i, o in enumerate(orbs) if k in o]
            ax.text(1.2 * x, 1.2 * y, str(k), ha="center", va="center", fontsize=7)
            if not inorb:
                ax.plot(x, y, ".", color="0.6", ms=3); continue
            i = inorb[0]
            if which == 1:
                filled = sg(k) in listed1
                absent = sg(k) in missing1
            else:
                filled = False
                absent = k in (6, 12, 18, 24)
            if which == 2 and not absent:
                ax.plot(x, y, mk[i], mfc="0.8", mec="0.5", ms=4.5, mew=0.6)
            elif filled:
                ax.plot(x, y, mk[i], mfc="k", mec="k", ms=5.5)
            else:
                ax.plot(x, y, mk[i], mfc="white", mec="k", ms=6, mew=1.3)
        ax.set_xlim(-1.4, 1.4); ax.set_ylim(-1.4, 1.4)
    axs[0].set_title(r"Bug 1: $(R_7 : 1+\nu_{30}^{k} : (R_5 : 2R_3))$", fontsize=8.5)
    axs[1].set_title(r"Bug 2: $(R_7 : 1+\nu_{30}^{k} : (R_5{:}R_3){\oplus}R_2;\,R_5)$", fontsize=8.5)
    axs[0].text(0, -1.52, "filled: in the list;  open: missing", ha="center", fontsize=8)
    axs[1].text(0, -1.52, "open: missing (no label of this type listed)", ha="center", fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig-orbits.pdf")
    plt.close(fig)


def fig_counts():
    rows = {}
    for line in (PAPER / "paper.md").read_text().splitlines():
        c = [t.strip() for t in line.strip().strip("|").split("|")]
        if len(c) == 8 and c[0] in ("17", "18", "19", "20", "21"):
            rows[int(c[0])] = dict(ours=int(c[1]), lt=int(c[2]), ls=int(c[3]),
                                   extra=int(c[4]), new=int(c[6]))
    ws = sorted(rows)
    assert ws == [17, 18, 19, 20, 21]
    fig, ax = plt.subplots(figsize=(6.0, 3.0))
    ax.set_yscale("log")
    for w in ws:
        r = rows[w]
    ax.plot([w + 0.07 for w in ws], [rows[w]["ours"] for w in ws], "o", mfc="k", mec="k", ms=6, label="our sums")
    ax.plot([w - 0.07 for w in ws], [rows[w]["ls"] for w in ws], "s", mfc="white", mec="k", ms=6, mew=1.2, label="listed sums")
    for w in ws:
        r = rows[w]
        # end labels are anchored inward so none touches the axis or runs off the plot
        ha, dx = {17: ("left", -6), 21: ("right", 6)}.get(w, ("center", 0))
        ax.annotate(f"+{r['extra']} sums, {r['new']} new types", (w, r["ours"]),
                    (dx, 10), textcoords="offset points", ha=ha, fontsize=8)
    ax.set_xticks(ws); ax.set_xlabel("weight"); ax.set_ylabel("rotation classes")
    ax.set_xlim(16.4, 21.6); ax.set_ylim(5e3, 2e6)
    ax.legend(frameon=False, loc="upper left", fontsize=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "fig-counts.pdf")
    plt.close(fig)


if __name__ == "__main__":
    S = load_sums()
    fig_vanishing(S["A"])
    fig_structure()
    fig_orbits()
    fig_counts()
    print("ok", OUT)
