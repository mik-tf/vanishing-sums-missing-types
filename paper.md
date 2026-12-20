---
title: "Missing types in the conjectural classification of minimal vanishing sums of roots of unity of weights 17 to 21"
description: "A published computer-made list of types of minimal vanishing sums of roots of unity of weights 17 to 21 is incomplete. We exhibit two types missing from its weight 17 table, prove by hand that the table cannot be complete, and report an exact search that finds 8260 classes at weight 17 against 8258 from the expansion of the table's 51 types."
author: "Michaël Perreault"
date: "2026-12-20"
format: "article"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Missing types at weights 17 to 21"
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** This note is a diagnostic correction to the conjectural weight 17 to 21 table of minimal vanishing sums of roots of unity in Christie, Dykema and Klep [CDK] (which lists 51 types at weight 17 and is labelled experimental by its authors). First, we exhibit two minimal vanishing sums of weight 17 and relative order 210 whose types $(R_7 : 1+\nu_{15} : (R_5 : 2R_3))$ and $(R_7 : 1+\nu_{15}^4 : (R_5 : 2R_3))$ ($T_2$ and $T_8$) are absent from the table, and prove by hand from [CDK, Proposition 2.3] and the weight at most 7 classification that they vanish and are minimal (Theorem 4, proved). Second, using Theorem 4 without the search, we prove that the weight 17 table is not Galois-closed and therefore incomplete (Theorem 6, proved). Third, an exact integer search built from Mann's lemma and Proposition 2.3 (Proposition 3, conditional on implementation) reproduces weights 2 to 16 exactly and finds 8260, 22349, 56819, 147137 and 401896 rotation classes at weights 17 to 21 against 8258, 22325, 56639, 145587 and 388920 from expanding the listed types after the authors' `isMinVan` filter, tracing 96 new types and 14732 extra sums to three generator bugs and one hybrid (35 types and 9016 sums have no listed Galois conjugate). The five headline totals and 336 weight-21 height-2 sums were previously reported in [WDR], and [Fat26] proves the height assertions of [CDK, Conjecture 4.5] and classifies weight-21 repeated-root sums into 7 classes. Two Lean 4 developments certify the two explicit 17-term sums $A$ and $B$ (together with finite exponent checks for Lemma 5 and Theorem 6), while Proposition 3 and weights 18 to 21 remain outside the formalization.

**Keywords.** Vanishing sums of roots of unity; cyclotomic relations; Galois action; exact computation; classification.

*Version 1.2, 2026-12-20. DOI: https://doi.org/10.5281/zenodo.24562183. This work is licensed under CC BY 4.0; the accompanying code is MIT-licensed.*

```{=latex}
\newtheorem{proposition}{Proposition}
```

# Introduction {#sec.intro}

A vanishing sum of roots of unity is a relation $\omega_1+\dots+\omega_n=0$ among roots of unity; it is minimal if no proper nonempty subsum vanishes, and $n$ is its weight. Minimal vanishing sums arise in the study of cyclotomic fields, in combinatorics and in geometry, and Lam and Leung [LL00] determine, for each $m$, the possible weights of (not necessarily minimal) vanishing sums of $m$-th roots of unity (we read the abstract only). The minimal sums themselves have been classified, up to rotation, in increasing weight. As summarised in [CDK], Mann [Man65] treats weight at most 7, Conway and Jones [CJ76] weight at most 9, and Poonen and Rubinstein [PR98] the minimal relations of weight at most 12, and they introduce the notion of the type of a sum. Christie, Dykema and Klep [CDK] extend the notion of type, classify all minimal vanishing sums of weight at most 16 by hand (their Theorem 3.3, whose proof does not use a computer), and describe an algorithm whose output, listed in an appendix, gives conjectural types up to weight 21. The sequence of numbers of rotation classes is in the OEIS [OEIS] as A273096, which stops at weight 12.

The authors are explicit about the status of weights 17 to 21. In Remark 4.1 of the current version (arXiv v2, December 2025) they write that the code "was written manually", that its correctness and completeness are not formally verified, that the results "should be regarded as experimental evidence", and that the computations rely on floating-point vanishing tests. In Remark 4.2 they note that the exhaustive search yields a complete classification "assuming a correct implementation (and an exact vanishing test)". The list is nevertheless used downstream: in the passage we read, the introduction of D'Nelly-Warady and Kedlaya [DK22] says that the classification of minimal additive relations among roots of unity has been extended to weight 20 by [CDK] (they cite [CDK, v1, Theorem 4.3], and in the refereed version use it in the proof of their Theorem 6.1), and in the concluding passage we read, Herbig [Her25] cites the classification through weight 21. We do not claim that any result in those works is wrong. We say only that results which depend on the weight at least 17 list may need rechecking, which is why an exact check matters.

**What we do.** (1) We write an exhaustive search from Mann's lemma and Proposition 2.3 of [CDK] only, in exact integer arithmetic (Section 3). (2) We run it at weights 2 to 16 and compare with the types of [CDK] expanded to sums; the sums agree exactly (computed). (3) At weight 17 the search finds 8260 classes, the total that [WDR] had already reported as a provisional total, and two sums that are not in the expansion of the 51 listed types (Section 4). (4) We prove by hand that these two sums are minimal vanishing (Section 5) and that the published list at weight 17 is not closed under Galois conjugation, hence incomplete (Section 6). (5) We locate three independent causes in the released generator, called Bug 1, Bug 2 and the half-circle restriction, and one hybrid of the first two (Section 7); together they explain all 96 new types, and a Galois closure check would not recover 35 of them (Section 8). (6) We run the comparison at weights 18 to 21 and list the new types (Section 8).

**What is known and what is new.** The totals of our search at weights 17 to 21 coincide with the provisional totals of the Zenodo record [WDR] (first version 2026-10-19, last version 2026-10-26, both before our release), which obtains them by a partly different method (a counting formula for the sums with a class of size one and an enumeration of the others, which like ours splits the sums by their classes at the top prime), does not compare them with the table of [CDK] beyond weight 16, lists no types at weights 17 to 21, reports 336 minimal vanishing sums of weight 21 and conductor 210 with a repeated root, as verified witnesses, without claiming that their list is complete, and does not say that the table is incomplete. Fathi [Fat26] proves the height assertions of Conjecture 4.5 of [CDK] and classifies the weight 21 sums with a repeated root into 7 classes up to rotation and Galois action; we have not compared those classes with our 336 sums. What the present paper adds is the comparison with the table, the two explicit types, their hand proof, the proof that the table is not closed under Galois conjugation, the identification of the causes in the released code of [CDK], and the new types at weights 18 to 21. A search on 2026-12-02 of the arXiv listing and search pages, the papers citing [CDK] on Semantic Scholar and the Zenodo record [WDR] found no note of the omission: the arXiv listing of [CDK] has no later correction (v1 and v2 both have 51 types at weight 17), and the citing papers we could read use the list without recomputing it. The sources we could not consult are the full text of [CJ76], [LL00] and [Man65] (we use their statements as quoted in [CDK]), the full text of [DK22] and [Her25] beyond the passages cited, any journal version of [CDK] (none was found), Google Scholar, MathSciNet and zbMATH. If a reader shows the result is already in one of them, the paper will be corrected and credit given.

**What we do not claim.** We do not claim that the 8260 sums are all the minimal vanishing sums of weight 17: that count rests on our code (Section 3, Section 9). The results at weights 18 to 21 are computed, not proved (Section 8). What we do claim is this: the table of [CDK] is proved incomplete at weight 17 (Theorem 6). At weights 18 to 21 a computation gives sums that are not in the expansion of the table, each verified exactly as a minimal vanishing sum; the list of these sums rests on the expansion of the table and on our code, and its completeness is not proved.

**Roadmap.** Section 2 fixes notation. Section 3 describes the search and its completeness argument. Section 4 gives the weight 17 result, Section 5 the hand proof for the two new sums, Section 6 the Galois argument, Section 7 the causes, Section 8 the results at weights 18 to 21.

Every statement is labelled *proved* (by the argument given) or *computed* (by the code in `code/`, exact integer arithmetic, no floating point except a 50-digit numerical sanity value). Every computed result, including the weight 18 to 21 runs, the mechanism split and the Galois table, is reproduced step by step in `code/REPRODUCE.md` (step 7: scripts, the `CDK_SRC` variable pointing to the released generator, expected output lines and SHA-256 of the large outputs).

# Definitions and notation {#sec.notation}

We follow [CDK]. Write $\nu_n=e^{2\pi i/n}$ and $\mu_n$ for the $n$-th roots of unity. A *sorou* (sum of roots of unity) is a finite unordered list $h=(\omega_1,\dots,\omega_n)$ of roots of unity, repeats allowed; we say sum. Its *value* is $\mathrm{val}(h)=\sum\omega_j$, its *weight* is $n$, and its *height* is the largest multiplicity of a term. The *rotation* of $h$ by a root of unity $z$ is $zh$, and $h\sim zh$. Sums are compared up to rotation only, as in [CDK]: Galois conjugates are different classes. The *relative order* of $h$ is the lcm of the orders of the ratios of its terms. A sum is *vanishing* if its value is $0$, and *minimal* if it vanishes and no proper nonempty subsum vanishes. For $a$ prime to $n$, the automorphism $\sigma_a$ of $\mathbb{Q}(\nu_n)$ with $\sigma_a(\nu_n)=\nu_n^a$ acts termwise on sums in $\mu_n$, and preserves weight, vanishing and minimality.

```{=latex}
\renewcommand{\thelemma}{1}
\begin{lemma}[{Mann [Man65]; [CDK, Section 2]}]\label{lem:1}
```

The relative order of a minimal vanishing sum is a product $p_1\cdots p_s$ of distinct primes, $p_1<\dots<p_s$. We call $p_s$ its *top prime*.

```{=latex}
\end{lemma}
```

<!-- statement
id: L1
label: PROVED
-->

*Proof of Lemma \ref{lem:1}.* See [Man65] and [CDK, Section 2].


```{=latex}
\renewcommand{\thelemma}{2}
\begin{lemma}[{[CDK, Proposition 2.3]}]\label{lem:2}
```

Let $p$ be a prime, $m$ an integer not divisible by $p$, and $h=\sum_{j=0}^{p-1}\nu_p^jf_j$ with every term of every $f_j$ in $\mu_m$. Then $h$ vanishes iff $\mathrm{val}(f_0)=\dots=\mathrm{val}(f_{p-1})$. If $h$ vanishes and every $f_j$ is nonempty, it is minimal iff (i) $\mathrm{val}(f_0)\neq0$; (ii) no $f_j$ has a vanishing proper nonempty subsum; (iii) there is no complex number $z$ that is the value of a proper nonempty subsum of every $f_j$. The hypothesis that every $f_j$ is nonempty (or the hypothesis of [CDK, Proposition 2.3] that $p$ divides the order of $h$ and is its largest prime factor) cannot be dropped from the "only if" half: for $p=3$, $m=2$, $f_0=\{1,-1\}$ and $f_1=f_2=\emptyset$, the sum $1+(-1)$ is minimal vanishing, yet $\mathrm{val}(f_0)=0$. The sufficiency half, the search and Proposition 3 are not affected: the normal form of Lemma 1 delivers every $f_j$ nonempty, and Theorem 4 applies Lemma 2 to six nonempty $f_j$ equal to $1+\nu^k$ and one of weight 5.

```{=latex}
\end{lemma}
```

<!-- statement
id: L2
label: PROVED
-->

*Proof of Lemma \ref{lem:2}.* See [CDK, Proposition 2.3]; the reason is recalled in the next paragraph.


The reason is that $\mathbb{Q}(\nu_p,\nu_m)$ has degree $p-1$ over $\mathbb{Q}(\nu_m)$, with minimal polynomial $1+x+\dots+x^{p-1}$ for $\nu_p$. The $f_j$ are the *subsidiary sums* of $h$. By Lemma 1, every minimal vanishing sum of relative order $p_1\cdots p_s$ can be rotated into this form with $p=p_s$ its top prime and $m=p_1\cdots p_{s-1}$ (rotate by an element of $\mu_{p_1\cdots p_s}$ so that all terms lie in $\mu_{p_1\cdots p_s}$); the converse direction, from arbitrary $f_j$ in $\mu_m$ to vanishing and minimality, is what Section 3, Theorem 4 and Lemma 5 use.

**Types** ([CDK, Definition 2.4]). A minimal vanishing sum can be rotated so that $h=\sum\nu_p^jf_j$ as in Lemma 2 with $w(f_0)\le w(f_j)$ for all $j$ and $1$ a term of $f_0$. If all $f_j$ equal $f_0=1$, the type is $R_p$. Otherwise let $J=\{j: f_j\ne f_0\}$; if $f_0-f_j$ has type $T_j$, the type of $h$ is $(R_p : f_0 : T_j\ (j\in J))$, written $(R_p : T_j,\dots)$ when $f_0=1$, and $2R_3$ means two summands $R_3$. A type does not always determine a sum up to rotation; [CDK, Remark 2.5(c)] gives $(R_5 : 2R_3)$ as an example, and it has exactly two rotation classes (Section 7). We call $T_j$ a *subsidiary type* of $h$, of weight $w(f_0)+w(f_j)$; it is the type of the difference $f_0-f_j$, not the part $f_j$, which is a subsidiary sum.

The sum $1+\nu_{30}^{k}$ is written in [CDK] as $1+\nu_{30}^k$, $1+\nu_{15}^{k/2}$, $1+\nu_5^{k/6}$ or $1+\nu_3^{k/10}$ according as $\nu_{30}^k$ has order 30, 15, 5 or 3. We write $T_k=(R_7 : 1+\nu_{30}^k : (R_5 : 2R_3))$ with $k\in\mathbb{Z}/30$ and $T_k=T_{-k}$ (Section 4).

# An exact search independent of floating point {#sec.method}

**Representation.** Let $w_{\max}$ be the largest weight searched and $N=\prod_{q\le w_{\max}}q$ ($N=510510$ for $w_{\max}=17$). A root of unity is an exponent $x\in\mathbb{Z}/N$ for $\zeta_N^x$; a sum is a multiset of exponents; the canonical form of a class up to rotation is the lexicographically least sorted shift. For squarefree $m=\prod q_i$ the ring $\mathbb{Z}[\zeta_m]$ has the $\mathbb{Z}$-basis $\prod_i\omega_i^{c_i}$, $0\le c_i\le q_i-2$, $\omega_i$ a primitive $q_i$-th root, and $\zeta_m^k$ is the tensor product of the vectors of $\omega_i^{k\bmod q_i}$, where $\omega^{q-1}=-(1+\omega+\dots+\omega^{q-2})$. All values are integer vectors, and equality and vanishing are exact tests. There is no floating point in the search.

**The search at weight $w$** (all classes of weight $<w$ known). It follows Lemma 2 only.

1. *Reduction.* Let $h$ be minimal vanishing of weight $w$. By Lemma 1 and Lemma 2, $h=\sum_{j<p}\nu_p^jf_j$ with $p$ its top prime. No $f_j$ is empty: otherwise all $\mathrm{val}(f_j)=0$ by the first statement of Lemma 2 (the only statement of Lemma 2 that this step uses), so each nonempty $f_j$ is a vanishing subsum; by minimality only one $f_j$ is nonempty, and then $h$ is a rotation of a sum in $\mu_m$, whose relative order is prime to $p$, against $p$ being the top prime. This justifies the last sentence of Lemma 2. So $p\le w$. Rotating by a power of $\nu_p$ and then by an element of $\mu_{m'}$, $m'=\prod_{q<p}q$, we may assume $f_0$ has the least weight $a$ among the $f_j$ and contains $1$. Then $pa\le w$. (For $p=2$ this gives only $1+(-1)$.)
2. *Candidates for $f_0$.* All multisets of weight $a$ in $\mu_{m'}$ containing $1$, multiplicities allowed, so that height is not assumed. Conditions (i) and, for $a>1$, (ii) for $f_0$ are tested exactly.
3. *Candidates for $f_j$, $j\ge1$.* Each is a multiset $g$ in $\mu_{m'}$ of weight $\ge a$ with $\mathrm{val}(g)=\mathrm{val}(f_0)$ and no vanishing proper nonempty subsum. Let $M=\mathrm{lcm}(2,m')$. The sum $f_0+(-g)$ vanishes; split it into minimal vanishing sums $Y_1,\dots,Y_k$. Each $Y_i$ contains a term of $f_0$ (otherwise $-Y_i\subseteq g$ gives a vanishing subsum of $g$, proper because $\mathrm{val}(g)=\mathrm{val}(f_0)\ne0$), so $k\le a$. If $P_i$ denotes the part of $f_0$ in $Y_i$, the $P_i$ partition $f_0$ and $g=-\bigcup_i(Y_i\setminus P_i)$. The $Y_i$ have weight at most $a+(w-(p-1)a)=w-(p-2)a<w$ for $p\ge3$, so they are rotations of classes already found at lower weight, with relative order dividing $M$. The search runs over all set partitions of $f_0$ and all rotations of known classes placing a term at a given term of $P_i$.
4. *Assembling.* All tuples $(f_1,\dots,f_{p-1})$ of candidates of total weight $w-a$ are tried; (iii) is tested exactly as an intersection of the sets of proper-subsum value vectors of $f_0,\dots,f_{p-1}$. By Lemma 2 each accepted tuple gives a minimal vanishing sum, and its canonical form is recorded.

```{=latex}
\renewcommand{\theproposition}{3}
\begin{proposition}[{proved, conditional on a correct implementation}]\label{prop:3}
```

Steps 1 to 4 enumerate every rotation class of minimal vanishing sums of weight $w$ (of any height) and no other.

```{=latex}
\end{proposition}
```

<!-- statement
id: P3
label: CONDITIONAL
-->


*Proof of Proposition \ref{prop:3}.* Induction on $w$; the weights $<w$ are known by the induction hypothesis (weight 2 is $1+(-1)$). Let $h$ be minimal vanishing of weight $w$. Step 1 gives its top prime $p$, the form $h=\sum_{j<p}\nu_p^jf_j$ and the least weight $a$ of the $f_j$, with $f_0$ of weight $a$ containing 1, so $f_0$ is among the candidates of Step 2 (all multisets of weight $a$ in $\mu_{m'}$ containing 1, multiplicities allowed, so no assumption on height or on a bound for $f_0$). Each $f_j$ has $\mathrm{val}(f_j)=\mathrm{val}(f_0)$ and no vanishing proper nonempty subsum, by Lemma 2 for the minimal $h$, so it is among the candidates of Step 3. There the minimal vanishing sums $Y_i$ have weight at most $w-(p-2)a<w$ and relative order dividing $M$; they are therefore rotations of classes of weight at most $w-(p-2)a$ and relative order dividing $M$, which the induction hypothesis says were found at the earlier stages of the same run, and Step 3 runs over all of them. So $(f_1,\dots,f_{p-1})$ is one of the tuples of Step 4. Conversely, every accepted tuple gives a sum that vanishes and is minimal by the converse direction of Lemma 2 (valid for arbitrary $f_j$ in $\mu_{m'}$, see the remark after Lemma 2), so no sum is enumerated that is not minimal vanishing, and the canonical forms remove duplicates; hence "no other". $\square$

This is the exhaustiveness principle that Remark 4.2 of [CDK] appeals to. The statement is about the algorithm; that the code of `vsr_exact.py` implements it is supported by the gate below, by an independent exact verifier, and by reading, not by a formal proof.

**Independent verifier.** Every class found is rechecked by a separate exact brute force: meet in the middle over all subsets of the terms, in the tensor basis of $\mathbb{Z}[\zeta_r]$, $r$ the relative order. It does not use Lemma 2. Any class found is therefore a minimal vanishing sum whether or not the search logic is right; the search logic matters for completeness only.

**Gate: weights 2 to 16** (computed). Theorem 3.3 of [CDK] (v2) is proved there without a computer; its table has 76 rows, and the released list *types.txt* has 83 types at weights 2 to 16. These are the same table: 83 is the table with the rows written with $y\in\{\dots\}$ expanded (one extra type at weight 15, six at weight 16), and the counts agree weight by weight (`code/vsr_reconcile_76_83.py`, log `rows=76 expanded=83 types.txt=83`, MATCH). So the identification of the list with Theorem 3.3 rests on equal counts per weight and equal sums (computed), and what is established is exactly that: the same counts and sums as the proved table (for weights up to 12 the counts also agree with [PR98], see the end of Section 9). We expand them to sums with the authors' released generator *SorouGenerator.py* (a script `vsr_compare.py` imports it for this comparison only, never in the search), put both sides in canonical form up to rotation, and recheck every expanded sum with our exact verifier.

: Gate check at weights 2 to 16 comparing listed types, expanded sums, and our exact search.

| w | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| type | 1 | 1 | 0 | 1 | 1 | 2 | 2 | 2 | 2 | 4 | 5 | 8 | 10 | 15 | 29 |
| list | 1 | 1 | 0 | 1 | 1 | 3 | 3 | 4 | 6 | 18 | 69 | 220 | 518 | 1126 | 2886 |
| ours | 1 | 1 | 0 | 1 | 1 | 3 | 3 | 4 | 6 | 18 | 69 | 220 | 518 | 1126 | 2886 |

In the table, *type* is the number of listed types, *list* the number of sums in their expansion and *ours* the number found by our search. At every weight from 2 to 16 the two sets of sums are equal, and every sum passes the exact verifier (0 failures). No change to the normalisation was needed. The numbers of sums at weights 2 to 12 agree with the 107 minimal relations of Poonen and Rubinstein [PR98, Table 1] (1, 1, 0, 1, 1, 3, 3, 4, 6, 18, 69; OEIS A273096 [OEIS]).

# Weight 17 {#sec.w17}

**Computed.** The expansion of the 51 weight 17 types of [CDK] gives 8258 rotation classes. Our search gives 8260, which agrees with the provisional total of [WDR]. Every sum of both sets passes the exact verifier. There is no sum in the expansion that is not in ours, and exactly two sums of ours are not in the expansion. All sums of both sets have height 1 (our search allows multiplicities and found none).

Write $\varepsilon=\nu_{210}$. The two extra sums are, with every term of coefficient $+1$ and no repetition:

- $A=\sum\varepsilon^{k}$ over $k\in\{0,2,7,16,32,46,62,76,84,92,106,122,136,152,161,166,168\}$,
- $B=\sum\varepsilon^{k}$ over $k\in\{0,2,4,9,34,60,64,86,90,94,120,124,128,150,154,180,205\}$.

(In the search they appear as exponents mod 510510, which are these $k$ times 2431; the files are in `code/`.) Both have top prime 7, relative order 210, weight partition $(2,2,2,2,2,2,5)$ (the weights of $f_0,\dots,f_{p-1}$), parity: 2 terms of even order and 15 of odd order, counted from the exponents as printed (the terms of even order are those with odd $k$: 7 and 161 in $A$, 9 and 205 in $B$); rotation by $\varepsilon^{105}=-1$ swaps the two counts, so the pair is defined up to order, as in [CDK]. They are not rotations of each other, each is its own complex conjugate up to rotation, and $B\sim\sigma_{11}(A)$ (computed; $\sigma_a(A)\sim B$ for twelve units $a$ mod 210).

![The sum $A$. Left: its 17 terms as vectors from the origin among the 210th roots of unity (grey ticks). Right: the same vectors placed head to tail return to the start: the sum is $0$.](figures/fig-vanishing.pdf){#sec.fig-vanishing width=95%}

<!-- audio-description
Here in Figure {number} we see two circles side by side. On the left, 17 arrows start at the centre of a circle whose rim is marked with fine grey ticks for the 210th roots of unity. The arrows point in many directions around the circle, and several of them lie close together near the right and the bottom. On the right, the same 17 arrows are placed head to tail and form a closed loop with a small circle labelled start and end at the lower left, which shows that the sum is zero.
-->

**The two types, in the notation of [CDK].** Writing $\varepsilon^{30a+7b}=\nu_7^a\nu_{30}^b$ and rotating $A$ by $\varepsilon^{-2}$ and $B$ by $\varepsilon^{-4}$ we get the normal form of Lemma 2 (proved in Section 5): $A$ has $f_0=1+\nu_{30}^2=1+\nu_{15}$ and $B$ has $f_0=1+\nu_{30}^8=1+\nu_{15}^4$, and in both cases the difference $f_0-f_6$ is a minimal vanishing sum of weight 7 and relative order 30, that is of type $(R_5 : 2R_3)$. So

- $A$ has type $(R_7 : 1+\nu_{15} : (R_5 : 2R_3))$, that is $T_2$;
- $B$ has type $(R_7 : 1+\nu_{15}^{4} : (R_5 : 2R_3))$, that is $T_8$.

**Reconciliation with the table of [CDK].** The weight 17 table of [CDK] (appendix, the 51 rows with weight 17) contains nine rows of the shape $(R_7 : 1+\nu : (R_5 : 2R_3))$, namely for $\nu=\nu_{30}^1,\ \nu_{15}^2,\ \nu_5^1,\ \nu_{30}^7,\ \nu_3^1,\ \nu_{30}^{11},\ \nu_5^2,\ \nu_{30}^{13},\ \nu_{15}^7$. In terms of $k$ these are $T_k$ for $k\in\{1,4,6,7,10,11,12,13,14\}$ (checked against the LaTeX source of [CDK] v2 and the released *types.txt*, which agree). The rows with $\nu_{15}$ are exactly $\nu_{15}^2$ and $\nu_{15}^7$. The types $1+\nu_{15}$ and $1+\nu_{15}^4$ are absent. The pair differences of the two rotation classes of $(R_5 : 2R_3)$ show that $T_k$ is possible only for $k\in\{1,2,4,6,7,8,10,11,12,13,14\}$ (computed), so the table has all but the two labels $k=2$ and $k=8$.

**Corrected counts** (computed, rotation classes only): 53 types and 8260 sums at weight 17, against the 51 listed types and the 8258 sums of their expansion.

# Proofs that the two sums vanish and are minimal {#sec.proofs}

Write $\nu=\nu_{30}$. For $A$ put $f=1+\nu^2$ and $g_A=\nu^4+\nu^5+\nu^{16}+\nu^{27}+\nu^{28}$. For $B$ put $f=1+\nu^8$ and $g_B=\nu^3+\nu^4+\nu^5+\nu^{16}+\nu^{22}$. Grouping the terms of $\varepsilon^{-2}A$ and $\varepsilon^{-4}B$ by the exponent $a$ of $\nu_7$ (computed by exponent arithmetic, and checkable by hand from $k=30a+7b$) gives

$$\varepsilon^{-2}A=\sum_{j=0}^{5}\nu_7^{j}\,(1+\nu^2)+\nu_7^{6}\,g_A,\qquad \varepsilon^{-4}B=\sum_{j=0}^{5}\nu_7^{j}\,(1+\nu^8)+\nu_7^{6}\,g_B.$$

```{=latex}
\renewcommand{\thetheorem}{4}
\begin{theorem}[{proved}]\label{thm:4}
```

$A$ and $B$ are minimal vanishing sums of weight 17.

```{=latex}
\end{theorem}
```

<!-- statement
id: T4
label: PROVED
certificate: code/vsr_verify_two.log
-->


*Proof of Theorem \ref{thm:4} for $A$; $B$ is the same with the numbers in brackets.* Let $f_0=\dots=f_5=f$, $f_6=g$, with $g=g_A$ (resp. $g_B$).

*Vanishing.* We show $\mathrm{val}(f)=\mathrm{val}(g)$. The sum $S=f-g$ has terms $\nu^e$ with $e\in\{0,1,2,12,13,19,20\}$ (resp. $\{0,1,7,8,18,19,20\}$), since $-\nu^e=\nu^{e+15}$. Write $\nu^e=\nu_5^{a}\nu_6^{b}$ with $a=e\bmod5$ and $b=5e\bmod6$. For $A$ the terms with $a=0,1,2,3,4$ are

- $a=0$: $e=0,20$, giving $1+\nu_6^4$;
- $a=1$: $e=1$, giving $\nu_6^5$;
- $a=2$: $e=2,12$, giving $\nu_6^4+1$;
- $a=3$: $e=13$, giving $\nu_6^5$;
- $a=4$: $e=19$, giving $\nu_6^5$.

For $B$ they are $a=0$: $e=0,20$ ($1+\nu_6^4$); $a=1$: $e=1$ ($\nu_6^5$); $a=2$: $e=7$ ($\nu_6^5$); $a=3$: $e=8,18$ ($\nu_6^4+1$); $a=4$: $e=19$ ($\nu_6^5$). Now $1+\nu_6^4=1+\nu_3^2=-\nu_3=\nu_6^5$ since $1+\nu_3+\nu_3^2=0$. So every class has value $\nu_6^5$ and $\mathrm{val}(S)=\nu_6^5(1+\nu_5+\dots+\nu_5^4)=0$. The sum $S$ is minimal: apply Lemma 2 with top prime 5 and subsidiary sums of weights $1,1,1,2,2$ in $\mu_6$; the weight 1 sums have no proper nonempty subsum, so (iii) holds at once, $1+\nu_3^2$ has no vanishing proper subsum, so (ii) holds, and (i) holds since all values are nonzero. Thus $S$ is of type $(R_5 : 2R_3)$ (three classes of one term, two classes $1+\nu_3^2$) and has relative order 30. Hence all $\mathrm{val}(f_j)$ are equal and by Lemma 2 the sum vanishes.

*Minimality* by Lemma 2, with $\varepsilon^{-2}A$ in normal form: the order is $210=2\cdot3\cdot5\cdot7$, top prime 7, all terms of $f_j$ in $\mu_{30}$. We use that the minimal vanishing sums of weight at most 7 are, up to rotation, $R_2$, $R_3$, $R_5$, $\left(R_5 : R_3\right)$ (weight 6), $R_7$ and $(R_5 : 2R_3)$ (weight 7) [Man65, CJ76]; in particular weight 4 does not occur.

(i) $\mathrm{val}(f)=1+\nu^k\ne0$ since $\nu^k\ne-1$ ($k=2$ or $8$, and $-1=\nu^{15}$).

(ii) $f$ has two terms that are not antipodal, so no proper nonempty subsum vanishes. For $g$, a vanishing proper subsum contains a minimal vanishing subsum of weight 2 or 3, that is two terms with exponents differing by $15$, or three terms $\nu^e,\nu^{e+10},\nu^{e+20}$. The pairwise differences of the exponents of $g_A$ (4, 5, 16, 27, 28) are, up to sign, $1,12,7,6,11,8,7,11,12,1$; those of $g_B$ (3, 4, 5, 16, 22) are $1,2,13,11,1,12,12,11,13,6$. None is 15 or 10, so there is no such subsum.

(iii) The $f_j$ with $j\le5$ all equal $f$, whose proper nonempty subsums have the values $1$ and $\nu^k$. Suppose $z\in\{1,\nu^k\}$ is the value of a proper nonempty subsum $T$ of $g$. Then $T+(-z)$ vanishes. A minimal vanishing part of it that does not contain $-z$ would be a vanishing subsum of $g$, excluded by (ii); so $T+(-z)$ is minimal, of weight $|T|+1\in\{2,3,5\}$ (not 4). If it has weight 2 then $z\in g$: the exponent 0 or $k$ would be an exponent of $g$, and it is not (the exponents of $g_A$ are 4, 5, 16, 27, 28 and $k=2$; those of $g_B$ are 3, 4, 5, 16, 22 and $k=8$). If it has weight 3 it is a rotation of $R_3$ through $-z=\nu^{e}$, so $T$ is $\{\nu^{e+10},\nu^{e+20}\}$:

: Weight-3 subsum exclusion check in the proof of Theorem 4 for sums $A$ and $B$.

| sum | $z$ | $-z$ exponent | $T$ would be exponents | contained in $g$? |
|---|---|---|---|---|
| $A$ | $1$ | 15 | 25, 5 | no (25) |
| $A$ | $\nu^2$ | 17 | 27, 7 | no (7) |
| $B$ | $1$ | 15 | 25, 5 | no (25) |
| $B$ | $\nu^8$ | 23 | 3, 13 | no (13) |

If it has weight 5 it is a rotation of $R_5$ (exponents in steps of 6), so $T$ would have four exponents: for $A$, $z=1$: 21, 27, 3, 9; $z=\nu^2$: 23, 29, 5, 11. For $B$, $z=1$: 21, 27, 3, 9; $z=\nu^8$: 29, 5, 11, 17. None of these sets lies in the exponents of $g$ (each meets them in one element at most). So (iii) holds. Lemma 2 gives minimality. $\square$

**Exact computer check** (computed). The script `vsr_verify_two.py`, written from the definitions and sharing no code with the search, does the following for each of $A$ and $B$. It reduces $\sum x^k$ modulo the cyclotomic polynomial $\Phi_{210}$ (degree 48) with sympy and gets $0$, with a 50-digit numerical value of size $10^{-50}$ as a sanity check. It reduces all $2^{17}-2=131070$ proper nonempty subsets modulo $\Phi_{210}$ with integer vectors and finds none that vanishes. And it tests Lemma 2 (equal values of the $f_j$), (i), (ii), (iii) exactly in $\mathbb{Z}[x]/\Phi_{30}$, with the results of the hand proof. The search's own verifier (Section 3) agrees.

# The Galois-closure argument {#sec.galois}

The following is independent of the search (it uses Theorem 4, see the Remark after Theorem 6).

```{=latex}
\renewcommand{\thelemma}{5}
\begin{lemma}[{proved}]\label{lem:5}
```

Let $h$ be a minimal vanishing sum of type $T_k$ for some $k$ (so $h$ has top prime 7, weight partition $(2^6,5)$, and $f_0-f_6\sim$ a sum of type $(R_5 : 2R_3)$). Then (a) the class of $k$ in $(\mathbb{Z}/30)/\{\pm1\}$ depends only on the rotation class of $h$; (b) for $a$ prime to 210, $\sigma_a(h)$ is a minimal vanishing sum of weight 17 of type $T_{ak}$.

```{=latex}
\end{lemma}
```

<!-- statement
id: L5
label: PROVED
-->


*Proof of Lemma \ref{lem:5}.* (a) In normal form $h=\sum_{j<7}\nu_7^jf_j$ with six of the $f_j$ equal to $f=1+\nu^k$ and one $f_{j_0}$ of weight 5 (the weight partition forces the $f_j$ of least weight to be among the six, and $J=\{j_0\}$ by the definition of type). Any other presentation of the same class in normal form is a rotation $zh$ with $z=\nu_7^s\nu_{30}^t$ (the terms of both sums lie in $\mu_{210}$, so $z\in\mu_{210}$), which gives $f'_{j+s}=\nu_{30}^tf_j$. The new $f'_0$ must have weight 2, contain 1, and be $\nu_{30}^t(1+\nu_{30}^k)$, so $t\in\{0,-k\}$ and $f'_0\in\{1+\nu_{30}^k,\,1+\nu_{30}^{-k}\}$. (b) $\sigma_a$ preserves minimal vanishing sums and weight. Since $\sigma_a(\nu_7)=\nu_7^a$ and $\sigma_a(\nu_{30})=\nu_{30}^a$, $\sigma_a(h)=\sum_j\nu_7^{aj}\sigma_a(f_j)$ has six equal subsidiary sums $1+\nu_{30}^{ak}$ and one of weight 5, and the difference $\sigma_a(f_0-f_6)$ is a minimal vanishing sum of weight 7 and relative order 30. By the classification of weight 7 [Man65, CJ76] it is of type $(R_5 : 2R_3)$ (the only other minimal type of weight 7, $R_7$, has relative order 7). $\square$

```{=latex}
\renewcommand{\thetheorem}{6}
\begin{theorem}[{proved}]\label{thm:6}
```

The set of weight 17 types of [CDK] is not closed under the Galois action, hence the list is incomplete as a classification of minimal vanishing sums of weight 17 up to rotation. More precisely, the table contains $T_k$ for $k\in\{1,4,6,7,10,11,12,13,14\}$ but not $T_2$ or $T_8$, while $T_2$ and $T_8$ are realised.

```{=latex}
\end{theorem}
```

<!-- statement
id: T6
label: PROVED
-->


*Proof of Theorem \ref{thm:6}.* The units of $\mathbb{Z}/30$ act on $k$ by multiplication. The orbits of $k\in\{1,4,6,10\}$ on $(\mathbb{Z}/30)/\{\pm1\}$ are: $\{1,7,11,13\}$, $\{4,2,8,14\}$ (as $4\cdot7=28\equiv-2$, $4\cdot17=68\equiv8$, $4\cdot11=44\equiv14$), $\{6,12\}$ and $\{10\}$. The table contains the orbits of 1, 6 and 10 completely, but of the orbit $\{2,4,8,14\}$ only $4$ and $14$. The table lists $T_4=(R_7 : 1+\nu_{15}^2 : (R_5 : 2R_3))$, and a sum of type $T_4$ exists: by Theorem 4 (this is where the proof uses it) and Lemma 5(b), $\sigma_{17}(A)$ is one (labels: $2\cdot17=34\equiv4$), and indeed $\sigma_{17}(A)$ lies in the expansion of the listed $T_4$ (computed). Take $a=23$ (prime to 210, $a\equiv23\bmod30$). By Lemma 5(b), $\sigma_{23}$ of a sum $h$ of type $T_4$ is a minimal vanishing sum of weight 17 of type $T_{92}=T_2$ ($92\equiv2$), and by Lemma 5(a) its class has only the labels $\pm2$, not those of any listed type. So this sum is not in the expansion of the list. The same with $a=17$ gives $T_{4\cdot17}=T_8$ from $T_4$. $\square$

**Remark.** Theorem 6 uses only the facts that the list contains a realised $T_4$ and the classification of weight 7. It does not use the search, but it does use Theorem 4, which supplies the realised $T_4$ as $\sigma_{17}(A)$; without Theorem 4 the existence of a sum of type $T_4$ is only computed. The proof also uses that top prime, weight partition and subsidiary pattern are rotation invariants (the argument of Lemma 5(a)), so a sum of type $T_2$ cannot lie in the expansion of a listed type of another shape. Once Theorem 4 is granted, incompleteness already follows from Lemma 5(a), since $A$ has labels $\pm2$; Theorem 6 adds the structural reason, that the omission is forced by Galois symmetry. The same argument can be applied to the list at any weight as a cheap consistency test: a list of rotation classes that is the complete set must be closed under every $\sigma_a$.

# The causes {#sec.cause}

We report what we found in the released code of [CDK] (`github.com/lchristie/Sums-of-Roots-of-Unity`, files *TypeGen.py*, *support.py*, *SorouGenerator.py*, *types.txt*). The authors labelled weights $\ge17$ conjectural and said that the implementation is not verified (Remarks 4.1 and 4.2); what follows is a description of three places where the generator loses sums, and one case where two of them act together, not a criticism of the weight at most 16 classification, which is proved by hand.

## Bug 1: a single representative of a subsidiary type {#sec.cause-bug1}

**Code path.** `TypeGen.genNextTypes` calls `genFromType`, which calls `subtractF0` (computed).

The type $(R_5 : 2R_3)$ has two rotation classes, $[0,1,2,12,13,19,20]$ and $[0,1,7,11,17,18,24]$ (exponents of $\nu_{30}$), related by $\sigma_7$ but not by complex conjugation (computed). In Algorithm 1 of [CDK] each candidate type $(R_p : f_0 : T)$ is turned into one representative sum (`genFromType`), which is then tested with Lemma 2. To place $f_0$ among the subsidiary sums, `genFromType` calls `subtractF0`, which succeeds only if some rotation of the single stored representative of $T$ contains $f_0$. For $T=(R_5 : 2R_3)$ the stored representative is the second class above. Its pairs have exponent differences $\pm k$ exactly for $k\in\{1,4,6,7,10,11,12,13,14\}$, which are the nine rows of the table. The first class adds $k=2$ and $k=8$. For $f_0=1+\nu_{30}^2$ and $f_0=1+\nu_{30}^8$ the call fails and the candidate type is dropped before any minimality test (computed, `vsr_verify_two_c6.py`). The authors' expansion routine `genAllSorousOfMinVanType` is correct here: given the two missing types it produces exactly $A$ and $B$, one sum each (computed). So the omission is in the list of types, not in the expansion, and it is not a floating-point effect.

**Minimal example.** Weight 17, $f_0=1+\nu_{30}^2$, subsidiary type $(R_5 : 2R_3)$: the call fails, and the type $T_2$ is dropped (sum $A$ of Section 4).

![The construction behind Bug 1: a $7$-fold rotation of a piece built from a $5$-fold and a $3$-fold part. The dashed box is the first rotation class of $(R_5:2R_3)$, which contains $1+\nu_{30}^2$; the representative stored by the generator does not.](figures/fig-structure.pdf){#sec.fig-structure width=90%}

<!-- audio-description
Here in Figure {number} we see a small tree of boxes. The top box reads R7: a piece f0 minus f6 is rotated by nu 7, seven-fold. Two arrows lead down from it. The left box says there are 6 slots, each of weight 2, with f0 equal to 1 plus nu 15. The right box says there is 1 slot of weight 7 minus 2, which is 5. The right arrow continues to a box drawn with a dashed border, for the piece of weight 7 that must contain f0 after a rotation, and that box splits into R5, the 5-fold part, and 2 R3, the 3-fold part taken twice. A note on the left points at the dashed box and says that the generator stores one representative of this piece, no rotation of which contains f0, so the type is dropped.
-->

This is the point of Algorithm 1 where "generate one sorou of type $T$" is used both to test minimality and to decide whether $f_0$ fits. When $f_0=1$ any representative can be rotated to contain 1, so the choice of class is harmless for `subtractF0` (that is argued here); for the test of minimality it is only observed (no $f_0=1$ type appears among the 96 new types), not proved. For $w(f_0)\ge2$ together with a subsidiary type that has more than one rotation class it matters. At weight 16 the partition $(2^6,4)$ with $w(f_0)=2$ allows subsidiary types of weight 4 or 6, for example $\left(R_5 : R_3\right)$ (unique up to rotation, [CDK, Remark 2.5(c)]), $R_3\oplus R_3$ and $R_2\oplus R_2\oplus R_2$; these are examples, not an enumeration, and the evidence that nothing is lost at weight 16 is the gate of Section 3. Weight 17 is the first weight at which $f_0=1+\nu$ meets $(R_5 : 2R_3)$ (weight $2+5=7$), so the first at which the omission can occur.

**Counts explained** (computed). Weight 17: both extra sums (2 sums, 2 types). Weight 18: all 24 extra sums (2 types), in each of which no rotation of the stored representative of $(R_5 : 2R_3)$ contains $f_0$, so `subtractF0` returns False. Weight 19: 132 of the 180 extra sums (4 types), in each of which a subsidiary type is $(R_5 : 2R_3)$ and $f_0$ lies in no rotation of the stored representative. Totals: 158 of the 206 extra sums at weights 17 to 19 (2+24+132).

## Bug 2: one fixed placement of a non-minimal subsidiary type {#sec.cause-bug2}

**Code path.** `support.genFromTypeForF0`, called from `genFromType` when a subsidiary type is non-minimal (computed, by calling the authors' functions on the candidate).

**Mechanism.** A non-minimal subsidiary type is a sum of minimal types, here $\left(R_5 : R_3\right)\oplus R_2$. Each component is unique up to rotation, but their relative placement on the two roots of $f_0$ is free. `genFromTypeForF0` takes the components in stored order, moves the first root of the first component to $1$, and rotates component $i$ by root $i$ of $f_0$: one fixed placement. The resulting test sum of weight 19 vanishes but is not minimal (it has 4 zero subset sums, the empty and the full subset included, exact check), so `isMinVan` correctly returns False and the whole type is dropped. Of the 12 placements (any of the 6 roots of the $\left(R_5 : R_3\right)$ representative on either root of $f_0$, the $R_2$ on the other), 4 give minimal vanishing sums and 8 do not; the authors' placement is one of the 8. The candidate is generated and passes `subtractF0`, so this is a different function and a different failure from Bug 1. Both are instances of "generate one sorou of type $T$" in Algorithm 1, so they share a design assumption but not a code path.

**Minimal example.** Weight 19, $f_0=1+\nu_5=1+\nu_{30}^6$, weight partition $(2,2,2,2,2,3,6)$, type $(R_7 : 1+\nu_5 : (R_5 : R_3)\oplus R_2;\ R_5)$. With $\varepsilon=\nu_{210}$, the sum $\sum\varepsilon^k$ over $k\in\{0,2,12,42,44,60,72,86,90,99,102,128,132,141,150,180,183,192,205\}$ has 19 distinct terms, is zero modulo $\Phi_{210}$, and of its $2^{19}$ subset sums only the empty and full ones vanish, so it is minimal vanishing (computed, own $\Phi_{210}$ and full enumeration, `vsr_w19_second.py`). The $f_0=1+\nu_5^2$ version is its Galois conjugate.

**Counts explained** (computed). Weight 19: the remaining 48 of the 180 extra sums (2 types, 24 sums each). No listed weight 19 type has the subsidiary type $\left(R_5 : R_3\right)\oplus R_2$.

**Why a closure check cannot see it.** $\sigma_a$ sends label $k$ to $ak$ modulo 30 (up to sign), so labels 6 and 12 form one orbit, and both are missing. The Galois-closure test of Theorem 6 therefore passes on this part of the list. The weight 19 list does fail closure, but through the Bug 1 types: listed $(2,2,2,2,3,3,5)$ types carry labels 4 and 14 but not 2 and 8 of the same orbit (computed).

![Labels $0,\dots,29$ modulo 30 and the orbits of $k\mapsto ak$ for $a$ a unit mod 30 (one line style per orbit, up to sign). Left: the labels of the Bug 1 type that are listed (filled) and missing (open). Right: for Bug 2 the whole orbit $\{6,12\}$ is missing, so closure under Galois conjugation does not detect it.](figures/fig-orbits.pdf){#sec.fig-orbits width=95%}

<!-- audio-description
Here in Figure {number} we see two circles, each with the labels 0 to 29 around the rim, titled Bug 1 on the left and Bug 2 on the right. Lines of different styles join labels that belong to the same orbit under multiplication by a unit modulo 30. On the left, most markers are filled, meaning the label is in the list, and four open squares, near labels 2, 8, 22 and 28, mark labels that are missing. On the right, four open triangles, near labels 6, 12, 18 and 24, mark labels that are missing, and the other markers are grey. The caption under the left circle reads filled: in the list; open: missing.
-->

Consequence: a fix of `subtractF0` alone would not recover the Bug 2 types, and types with a non-minimal subsidiary type at weights 20 and 21 are affected for the same reason (Section 8). An exhaustive exact search is the check that does not depend on either code path.

## The third mechanism: three-term $f_0$ only inside a half circle {#sec.third}

**Code path.** `support.genf0s`, called from *TypeGen.py* (line 27, `f0Possibilities = support.genf0s(partition[-1], prime)`), lines 1083 to 1087 of *support.py* (computed, by running the authors' code unmodified).

**Mechanism.** For top prime 7 the relative order is 30. The routine builds $f_0=\{0,i_1,i_2\}$ with $14\ge i_1>i_2\ge1$: the first label runs over $1,\dots,\text{relOrder}/2-1$ (line 1083) and each later label is smaller than the previous one (line 1086). So every generated three-term $f_0$ lies in an arc of at most 14 steps of 30. The half-circle restriction is the symmetry $k\leftrightarrow-k$ (complex conjugation, combined with a rotation): it is valid for a two-term $f_0$, where it loses nothing, and it is lost for a three-term $f_0$. Of the 75 rotation and reflection classes of 3-subsets of $\mathbb{Z}/30$, it covers 49 and misses 26, exactly those with all gaps at most 15. For $f_0$ of one or two terms nothing is lost (the only two-term set not generated is the antipodal pair, whose sum vanishes). Injecting every three-term $f_0$ into the authors' own pipeline, with nothing else changed, makes it accept six types for each labelling of each of the four $f_0$ classes $\{0,6,17\}$, $\{0,6,18\}$, $\{0,7,17\}$ and $\{0,7,18\}$, none of which `genf0s` produces (24 types for one labelling per class), and every representative sum is exactly minimal vanishing (`code/vsr_third_step5.log`, `code/vsr_third_step5c.log`); as a control, over all sets that `genf0s` does produce it accepts exactly the 66 listed types of this shape. So their minimality test is not at fault, and only `genf0s` hides these types. Their minimal sums are the 330 sums of the third mechanism: in our normal form these have $f_0$ classes $\{0,6,17\}$, $\{0,6,18\}$ and $\{0,7,18\}$, 18 new types under our key; the six types with $f_0$ class $\{0,7,17\}$ give no further minimal sum (`code/vsr_third_step5b.log`), because when all parts have weight 3 the choice of $f_0$ is not unique.

**Why weight 21 is the first affected weight.** The generator takes $|f_0|$ equal to the smallest part of the weight partition, and a three-term $f_0$ outside a half circle needs $|f_0|\ge3$. A partition into $p$ parts with smallest part at least 3 has weight at least $3p$, and the generator does not build types with top prime at most 5 (the authors' comment at *support.py* lines 1092 to 1094 says that those types are hard-coded in *ReferenceTypes.py*), so $p\ge7$ and the weight is at least $3p\ge21$. Weight 21, with $p=7$ and partition $(3,3,3,3,3,3,3)$, is the first; weights 17 to 20 cannot be affected for any prime (the next prime, 11, needs weight 33).

**Smallest example** (computed). Weight 21, type $(R_7 : 1+\nu_{30}^{17}+\nu_5 : (R_5:R_3))$. As exponents of $\nu_{210}$ modulo 210 the sum is $0,1,4,13,30,31,43,61,73,90,91,95,103,120,121,133,150,163,172,180,181$. The exact verifier finds that it vanishes and is minimal. A short argument for vanishing: in normal form $S=\sum_{a<7}\nu_7^af_a$ with six parts equal to $f_0=\{0,6,17\}$ and one part $f_6$, so, since the powers of $\nu_7$ sum to zero, $S=\nu_7^6(f_6-f_0)$. The difference $f_0-f_6$ has exponents $\{0,6,17\}$ and $\{7,18,24\}$ (mod 30), which is $\nu_{30}^{12}$ times the six-term sum of type $(R_5:R_3)$ (that is, $\nu_5+\nu_5^2+\nu_5^3+\nu_5^4-\nu_3-\nu_3^2=-1+1=0$). So $S=0$. Minimality is not argued by hand: it rests on the exact check (a hand proof would follow Proposition 2.3 of [CDK]).

**Galois status** (computed). All 330 sums are Galois conjugates of sums from the listed types: for each of the 330, 24 of the 48 units of $\mathbb{Z}/210$ give a conjugate in the expansion of the authors' list, and none of the 330 is itself in it. The $f_0$ classes $\{0,6,17\}$, $\{0,6,18\}$, $\{0,7,18\}$ are in the Galois orbits of generated ones (for example $\{0,6,18\}$ is the image of $\{0,6,12\}$ under $\sigma_7$). So a closure check would find this mechanism, and nothing is missing up to Galois, but the expansion of the list is short by 330 sums up to rotation. The restriction can matter at higher weights whenever some partition has smallest part at least 3 with $p\ge7$; we have not tested whether Galois orbits are lost there.

## The hybrid of Bug 1 and Bug 2 {#sec.hybrid}

**Example** (computed, exact). At weight 21, take $f_0=1+\nu_{30}$ and the weight partition $(2,2,2,2,2,5,6)$. A hybrid sum has exponents of $\nu_{210}$
$$0, 1, 2, 7, 9, 32, 39, 43, 62, 69, 85, 91, 92, 122, 127, 129, 134, 152, 159, 161, 168.$$
The 21 terms are distinct, their sum is zero modulo $\Phi_{210}$, and no proper nonempty subset vanishes (exact meet in the middle over all $2^{21}$ subsets: only the empty and the full set vanish; `code/vsr_hybrid_example.py`). In normal form it has a part $f_j$ of weight 6 whose difference with $f_0$ is the non-minimal subsidiary type $(R_5:R_3)\oplus R_2$ (weight 8), and a part of weight 5 whose difference with $f_0$ is the subsidiary type $(R_5:2R_3)$ (weight 7).

**Code path.** *support.py* line 889 (`temp = genFromType(subType)`, one stored representative of a minimal subsidiary type) and lines 855 to 865 (`genFromTypeForF0`, one placement of the components of a non-minimal subsidiary type), both reached from the call at *TypeGen.py* lines 36 to 41 (computed).

**Mechanism.** Four weight 21 types have partition $(2,2,2,2,2,5,6)$, $f_0=1+\nu_{30}^k$ for $k=1,6,11,12$ (504 sums), a subsidiary type $(R_5:2R_3)$ and a non-minimal subsidiary type $(R_5:R_3)\oplus R_2$. Here the stored representative of $(R_5:2R_3)$ is not the rotation class that the type needs, but it does contain $f_0$, so `subtractF0` succeeds and this is not Bug 1; and the fixed placement of the non-minimal subsidiary type is again one of the placements that give a non-minimal sum, so the built sum is not minimal and `isMinVan` drops the type. Changing the class alone gives no sum of the type (0 of 60 placements), and changing the placement alone gives none either; only changing both does (for $k=1$, 240 of 2280 combinations give a sum of the type). So it is not a fourth code path: it is the two known single-representative choices acting in one candidate. Of the four types, those with $k=1,11$ have all sums conjugate to sums from the listed types, and those with $k=6,12$ (120 sums) have no listed conjugate.

# Weights 18 to 21 {#sec.w18}

**Computed.** Our exact search was run to the end for weights 2 to 21 ($N=9699690$, primes up to 19), and every sum found passes the exact verifier. The same five totals appear, as provisional totals, in [WDR]. The completeness of our search is that of Proposition 3: the search is exact given correct code, whose output is rechecked by the independent verifier; the two extra sums at weight 17 are in addition certified in Lean (Section 10), but that certificate says nothing about completeness. It is not a formal proof of the code. The commands and outputs are in `code/REPRODUCE.md`, step 7. The expansion of the types of [CDK] was compared with it for weights 17 to 21. [CDK] list types and give no count of sums at these weights; *listed sums* below means the sums of this expansion. Every minimal sum of the expansion is in ours (0 missing at weights 17 to 21). All 14732 extra sums have relative order 210 (so top prime 7 and $m=30$ in Lemma 2: 2, 24, 180, 1550 and 12976 at weights 17 to 21, `code/vsr_heights.py`). Every extra sum was re-checked independently: $n$ squarefree, the sum vanishes modulo $\Phi_n$, no proper nonempty subset vanishes, and the data of Lemma 2 over $\mu_{30}$ satisfies (i), (ii), (iii) (2 of 2, 24 of 24, 180 of 180, 1550 of 1550 and 12976 of 12976 pass at weights 17 to 21; `vsr_analyze_extras.py`).

![Our sums (dots) against the listed sums (squares) at weights 17 to 21, on a log scale, with the extra sums and new types found at each weight. The listed sums are the sums from expanding the types listed by Christie, Dykema and Klep, who list types and give no count of sums at these weights.](figures/fig-counts.pdf){#sec.fig-counts width=85%}

<!-- audio-description
Here in Figure {number} we see a chart with weight from 17 to 21 along the bottom and the number of rotation classes up the side on a log scale, from about ten thousand to over a million. At each weight there are two markers close together, a black dot for our sums and an open square for the listed sums, and both rise steadily from left to right. Above each pair is a label giving the extra sums and new types: plus 2 sums and 2 new types at weight 17, plus 24 and 2 at weight 18, plus 180 and 6 at weight 19, plus 1550 and 18 at weight 20, and plus 12976 and 68 at weight 21. The dot sits just to the right of the square, at almost the same height, at every weight.
-->

Figure 4 compares the two counts on a log scale, while the table below records the exact rotation-class counts, listed expansions, and new-type totals across weights 17 to 21.

: Exact search counts against the sums from expanding the listed types of [CDK] at weights 17 to 21.

| weight | our sums | listed types | expanded sums | only in ours | only in expanded | new types | corrected types |
|---|---|---|---|---|---|---|---|
| 17 | 8260 | 51 | 8258 | 2 | 0 | 2 | 53 |
| 18 | 22349 | 89 | 22325 | 24 | 0 | 2 | 91 |
| 19 | 56819 | 147 | 56639 | 180 | 0 | 6 | 153 |
| 20 | 147137 | 235 | 145587 | 1550 | 0 | 18 | 253 |
| 21 | 401896 | 414 | 388920 | 12976 | 0 | 68 | 482 |

[**New types by mechanism**]{#sec.tab-mech} (computed; weights 17 to 21, types / sums; weight 17 is the two sums $A$ and $B$).

: Breakdown of the 96 new types and 14732 extra sums at weights 17 to 21 by generator mechanism.

| mechanism | types | sums | first w |
|---|---|---|---|
| Bug 1: single stored class of $(R_5:2R_3)$ | 32 | 2122 | 17 |
| Bug 2: fixed placement of non-minimal subsidiary | 42 | 11776 | 19 |
| Third: half-circle three-term $f_0$ in `genf0s` | 18 | 330 | 21 |
| Hybrid: Bug 1 and Bug 2 combined | 4 | 504 | 21 |
| total | 96 | 14732 | |

Per weight (types / sums): 17: 2 / 2 (Bug 1); 18: 2 / 24 (Bug 1); 19: 4 / 132 (Bug 1) and 2 / 48 (Bug 2); 20: 8 / 470 (Bug 1) and 10 / 1080 (Bug 2); 21: 16 / 1494, 30 / 10648, 18 / 330, 4 / 504 (Bug 1, Bug 2, third, hybrid). The columns add to the new types and sums of the main table.

[**Galois recoverability**]{#sec.tab-galois} (computed). A sum is *recoverable* if some Galois conjugate $\sigma_a$, $a$ prime to 210, of it is a sum of a listed type; a closure check on the list would find such a sum.

: Galois-closure recoverability of the 96 new types and 14732 extra sums.

| class of type | types | sums |
|---|---|---|
| all sums recoverable by a closure step | 58 | 5140 |
| partly recoverable | 3 | 576 (504 recoverable, 72 not) |
| entirely missing, not recoverable by closure | 35 | 9016 |
| total | 96 | 14732 |

The 58 contain all the Bug 1 types, the 18 third-mechanism types and 6 Bug 2 and 2 hybrid types (weights 20 and 21) whose $f_0$ label lies in an orbit that the list meets. The 35 missing types are Bug 2 types (33) and hybrid types (2) whose whole Galois orbit is absent from the list, as for the weight 19 pair of Section 7; the 3 partial types are weight 21 Bug 2 types ($f_0$ labels 1, 7, 11 of partition $(2,2,2,2,2,4,7)$, 168 of 192 sums each recoverable). A closure check on the list therefore finds the Bug 1 types and the third mechanism, but 9016 of the 14732 sums, in 35 types, are not found by it.

"New types" counts distinct keys (top prime, weight partition, $f_0$, subsidiary type weights, relative order, multiset of subsidiary rotation classes), a class-level proxy for the notion of type; in the groups found it equals the number of $f_0$ labels times the subsidiary pattern, but this is computed, not proved. When several parts have the least weight, the $f_0$ in the key is the one our normal form picks, so a sum is counted once. "Corrected types" is the listed count plus the new types, on the assumption that the list has no wrong type: every listed sum that passes the authors' `isMinVan` filter passed our verifier, and every listed type keeps at least one minimal sum (per-type check, below).

At weights 20 and 21 the column of sums from expanding the listed types counts the expansion after the filter `isMinVan` of [CDK]&rsquo;s own code, which is part of the authors' pipeline, so the non-minimal expansions it removes are not an error in their list (weight 20: 146145 expanded, 558 non-minimal removed; weight 21: 396611 expanded, 7691 non-minimal removed). The corrected types (listed types plus new keys; a class-level key is a proxy for the notion of type, computed, not proved, and the count is conditional on the search) are not claimed final. A per-type check (exact minimality of the expansion of each type of [CDK]) found at least one minimal sum for each of the 235 and 414 listed types, so no listed type is removed (`code/vsr_per_type_check.py`).

**New types at weight 18** (computed; 24 sums, 12 for each type; top prime 7, $n=210$, weight partition $(2,2,2,2,2,3,5)$; Bug 1):

- $(R_7 : 1+\nu_{15} : (R_5 : 2R_3),\ R_3\oplus R_2)$
- $(R_7 : 1+\nu_{15}^4 : (R_5 : 2R_3),\ R_3\oplus R_2)$

**New types at weight 19** (computed; 180 sums, top prime 7, $n=210$; $f_0$ written by its label $\nu_{30}^k$):

: New types found at weight 19 by $f_0$ label, weight partition, subsidiary weights, multiplicity, and cause.

| $f_0$ | weight partition | subsidiary type weights | sums per type | cause |
|---|---|---|---|---|
| $1+\nu_{30}^{2}$, $1+\nu_{30}^{8}$ | $(2,2,2,2,3,3,5)$ | 5, 5, 7 | 60 | Bug 1 |
| $1+\nu_{30}^{2}$, $1+\nu_{30}^{8}$ | $(2,2,2,2,2,4,5)$ | 6, 7 | 6 | Bug 1 |
| $1+\nu_{30}^{6}$, $1+\nu_{30}^{12}$ | $(2,2,2,2,2,3,6)$ | 5, 8 | 24 | Bug 2 |

In the first two groups one subsidiary type is $(R_5 : 2R_3)$, of weight 7; the weight 5 subsidiary types are $R_3\oplus R_2$. The third group gives the types $(R_7 : 1+\nu_5 : (R_5 : R_3)\oplus R_2;\ R_5)$ and $(R_7 : 1+\nu_5^2 : (R_5 : R_3)\oplus R_2;\ R_5)$. The subsidiary type of weight 6 in the second group is not named here; the sums are in `code/vsr_extras19.log`.

**Weight 20 and weight 21.** At weight 20 the comparison is done (computed): the expansion of the listed types gives 146145 sums, of which 558 are non-minimal and are removed by the filter `isMinVan` of the authors' own code, leaving 145587; all of them are in ours, and ours has 1550 more, in 18 new types. The single representative test (Bug 1) explains 470 of the 1550 sums (8 types); the other 1080 sums (10 types) have a non-minimal subsidiary type of weight 8 or 9 and are Bug 2 (confirmed by running the authors' call on each type). At weight 21 the expansion gives 396611 sums, of which 7691 are non-minimal and removed by the same `isMinVan` filter, leaving 388920; all of them are in ours, and ours has 12976 more, in 68 new types, each re-checked exactly (12976 of 12976). Bug 1 explains 1494 of these sums (16 types) and Bug 2 explains 10648 (30 types); the half-circle restriction of Section 7 explains 330 (18 types) and the hybrid of Section 7 explains 504 (4 types).

**Heights** (computed exactly, `code/vsr_heights.py`, log `code/vsr_heights.log`; the height is the largest multiplicity of a term). Our search allows multiplicities. At weights 17 to 20 every sum of ours has height 1: the listed sums and the new sums (2, 24, 180 and 1550) alike. At weight 21 the listed sums (388920 after the filter) have 388824 of height 1 and 96 of height 2, and the 12976 new sums have 12736 of height 1 and 240 of height 2; so ours has 336 sums of height 2 out of 401896, and none of height 3 or more. Ward, Daugherty and Ryan ([WDR], Section 5, version 1.5, read) had already reported 336 minimal vanishing sums of weight 21 and conductor 210 with a repeated root (in each, exactly one root occurs twice), each checked as minimal by two implementations. They found no repeated root in their lists up to weight 20. They state that the count is not established as complete: each of the 336 is a verified witness, but they have not shown that no others exist. Our count agrees with theirs in number; we have not compared the two sets. What we add is the search over all the sums of Section 3 (all conductors it covers) and the division of the 336 into the 96 listed and the 240 new sums. Our search independently confirms at weights 17 to 21 that no sum has height 3 or more, which [Fat26] proves in general. The 96 listed sums of height 2 (a number unrelated to the 96 new types), the first height 2 sums conjectured at weight 21 in [CDK], are all found by our search (none of the listed sums is missing). The 240 new sums of height 2 (unrelated to the 240 of 2280 placements in Section 7) are among the new types of this section; we do not split them by mechanism.

**Height 2 and the five types of [CDK].** Section 2.2 of [CDK] gives a minimal vanishing sum of height 2 and weight 21, of type $(R_7 : 1+\nu_{15}^2 : (R_3\oplus R_5), (R_5 : 2R_3))$, and says that its computations "suggest that this is one of only five types of minimal vanishing sorou having height $>1$ and weight $\le 21$". The 240 new sums of height 2 above are of types that are not in the table of [CDK] (types compared by the keys above, a class-level proxy for the types of [CDK]), so by our computation the five types are not all. Conjecture 4.5 of [CDK] says that all minimal vanishing sorou of weight less than 21 have height 1, and that there are minimal vanishing sorou of weight 21 and height greater than 1, all of height 2. Nothing we found contradicts it: every sum of ours at weights 17 to 20 has height 1, and at weight 21 none has height 3 or more. Fathi [Fat26] proves the height assertions of this conjecture for all minimal vanishing sums, independently of any computer search: the least weight of a minimal vanishing sum with a repeated root is 21, the least weight with a root repeated three times is 33, and the minimal sums of weight 21 with a repeated root fall into 7 classes up to rotation and Galois action. Our computation agrees with this; we have not compared those 7 classes with our 336 sums. We found [Fat26] in the search of 2026-12-12; its first version is dated 2026-10-21, before our version 1.0, and we read only its version 7.

# Discussion and limits {#sec.limits}

**What is proved.** Theorem 4 (the two sums vanish and are minimal) uses only Lemma 2, the classification of minimal vanishing sums of weight at most 7, and arithmetic; Theorem 6 (the weight 17 list is not Galois-closed, so incomplete) uses the same classification and a realised $T_4$ (supplied by Theorem 4). Theorem 6 is independent of the search but uses Theorem 4; Theorem 4 is independent of the search. The counts of Section 8 and the causes of Section 7 are computed, not proved.

**What is computed.** The gate at weights 2 to 16, the counts of Sections 4 and 8 (8258 and 8260 at weight 17, and the weight 18 and 19 rows; the five totals were first reported, as provisional, in [WDR]), the exact verification of all sums, the identification of the causes in the released code, and the relation $B\sim\sigma_{11}(A)$. The weight 20 and 21 comparisons are computed. Computations are exact in integer arithmetic; the only floating-point value is a sanity print.

Bug 2 makes an exhaustive exact search necessary, since the symmetry check of Theorem 6 cannot catch it: 35 of the 96 new types (9016 of the 14732 sums) have no listed Galois conjugate (the Galois table of Section 8). Theorem 6 itself is unaffected: it concerns weight 17, where the only new types are the Bug 1 pair, and uses Theorem 4 but neither the search nor these counts. The Galois facts only show how far that closure test reaches: it detects Bug 1 and the half-circle restriction, and it would pass on the 35 missing types.

**What a corrected generator needs.** It must not rely on one stored representative anywhere: it must try all rotation classes of every subsidiary type (Bug 1 and the hybrid), all placements of the components of a non-minimal subsidiary type on the roots of $f_0$ (Bug 2 and the hybrid), and every $f_0$ over the full circle, not a half circle (third mechanism). Our exhaustive search does not depend on the authors' code path: it is written from Lemma 1 and Lemma 2 alone, enumerates all of these cases, and imports nothing from the released generator, so these three code paths and their combination account for all 96 new types (computed), and are not assumptions of our search.

**Limits.** (1) The counts 8260, 22349, 56819, 147137 and 401896 (and the corrected type counts 53, 91, 153, 253 and 482) are lower bounds for the number of classes and types unless the search is complete. Its completeness is Proposition 3, conditional on the code implementing it; our evidence is the exact agreement at weights 2 to 16, the exact verification of every class found, and the fact that the search is written from Lemma 1 and Lemma 2 alone and imports none of the authors' code. We have not formally verified the code, and a second independent implementation would strengthen the result. The totals of [WDR], reached by a partly different method, agree with all five; that is agreement of two unproved counts, not a proof of completeness. (2) The comparison is made with the released *types.txt* and generator, which for weights at most 16 reproduce the proved table; that the appendix of [CDK] is the output of the same list we did not check beyond the 51 weight 17 rows. (3) The 76 rows of Theorem 3.3 and the 83 entries of the appendix are reconciled exactly (Section 3); our comparison is by sums. (4) Equivalence is rotation only, as in [CDK]. Up to Galois conjugation, $A$, $B$ and the listed $T_4$ and $T_{14}$ form one orbit; we make no claim about counts up to Galois conjugation. (5) Any result of other work that depends on the weight $\ge17$ list may need rechecking; we have not examined any such result, and we claim none is wrong.

**Independent confirmation of the classification used.** The counts of Poonen and Rubinstein [PR98] for minimal vanishing sums of weight at most 12 are 107 sums and 21 types (1, 1, 0, 1, 1, 3, 3, 4, 6, 18, 69 at weights 2 to 12); these figures are those of [PR98, Table 1 and Theorem 3] (arXiv math/9508209, identical in v1 and v3), and the counts per weight are also OEIS A273096 [OEIS]; their formula is [PR98, Theorem 1], with the coefficient 262 of arXiv v2 and v3, whose comment field records that 262 was printed as 232 in the 1995 arXiv version and in the SIAM version; OEIS A006561 [A006561] gives the same formula with 262. Our exact search gives the same count and the same 21 types (the gate table of Section 3). The further claim that an exact count of the crossings of the diagonals of the regular $n$-gon, with equality of points proved in $\mathbb{Z}[\zeta_n]$, equals their formula (coefficient 262) and OEIS A006561 [A006561] for every $n$ with $3 \le n \le 210$ (208 values, no mismatch, no float cluster needed an exact split) was computed with the code and counts shipped in `code/poonen_rubinstein/`; step 9 of `code/REPRODUCE.md` gives a fast check (under a second) and the full rerun (about 38 s to $n=150$, several hours for $n=151$ to $210$). It is a finite range: $n \ge 211$ is not checked, and the claim is not used elsewhere in this paper.

# Formal verification {#sec.lean}

The two facts about $A$ and $B$ (they vanish, and they are minimal) are also checked in Lean 4 with Mathlib (`code/lean/README.md`). For every complex primitive 210th root of unity $z$ and each of the two exponent lists of Section 4 (17 distinct exponents), Lean proves that $\sum z^{k}=0$ and that the sum over every nonempty proper sublist, that is every one of the $2^{17}-2$ proper nonempty subsets, is nonzero. The method is the integer-vector computation of Section 5: each $z^k$ is the exact vector of $\mathbb{Z}^{48}$ obtained by repeated multiplication by $x$ modulo $\Phi_{210}$. The link between vectors and roots is proved in Lean, not assumed: $\Phi_{210}$ is derived as an explicit polynomial from Mathlib's cyclotomic expansion lemma, and the independence of $1,z,\dots,z^{47}$ follows from $\Phi_{210}$ being the minimal polynomial of $z$ over $\mathbb{Z}$. The finite parts (the vectors, the zero sum, and the $2^{17}$ subset enumeration per sum) are run by the Lean kernel with `decide +kernel`. No `native_decide` is used, and the only axioms are `propext`, `Classical.choice` and `Quot.sound`. What Lean does not check: that the two exponent lists are the ones in this paper (read them off the source file), and the Lemma 2 route of Section 5, which the Lean certificate replaces rather than formalises. The weights 18 to 21 results and the search itself are not formalised.

**A second, dependency-free development.** `code/lean/` proves the vanishing and minimality with Mathlib; `lean/` reproves them without Mathlib and adds the finite checks for Lemma 5 and Theorem 6. It is written in Lean v4.36.0 core with no Mathlib and no other dependency (`lean/README.md`), so that it can be checked without Mathlib. It contains no `sorry`, no `native_decide` and no axiom of its own, and the independent checker `leanchecker` replays every module. *What is checked.* Integer polynomials are coefficient lists. The kernel proves the Möbius product identity
$$\Phi_{210}\cdot\prod_{d\mid 210,\ \mu(210/d)=-1}(x^d-1)=\prod_{d\mid 210,\ \mu(210/d)=1}(x^d-1)$$
for the explicit degree 48 polynomial $\Phi_{210}$ (`phi210_moebius`). For $A$ and $B$ it checks that the 17 exponents are distinct, that $\Phi_{210}$ divides $\sum x^{k}$ in $\mathbb{Z}[x]$ with an explicit integer quotient (`A_vanishes`, `B_vanishes`), and that no proper nonempty sublist has this property (`A_minimal`, `B_minimal`): the prime $p=1000231$ and the residue $g=688359$, a root of $\Phi_{210}$ modulo $p$, give $\sum g^{k}\not\equiv0\pmod p$ for each of the $2^{17}-2$ proper nonempty subsets, which excludes divisibility by $\Phi_{210}$. For Lemma 5 and Theorem 6 it checks, as finite computations on exponents modulo 210: that $A$, $B$ and $\sigma_{17}(A)$ have the weight partition $(2,2,2,2,2,2,5)$ and the labels of the types $T_2$, $T_8$ and $T_4$ (the subsidiary type $(R_5 : 2R_3)$ of the part of weight 5 is not checked); that the label is invariant under all 210 rotations of $A$, $B$ and $\sigma_{17}(A)$ (Lemma 5(a) for these sums only); that $\sigma_{23}\sigma_{17}(A)$ is a rotation of $A$, that $\sigma_{11}(A)$ and $\sigma_{17}\sigma_{17}(A)$ are rotations of $B$, that $A$ is not a rotation of $B$, and that exactly twelve units modulo 210 send $A$ to a rotation of $B$; that the orbit of the label 4 in $(\mathbb{Z}/30)/\{\pm1\}$ is $\{2,4,8,14\}$; and that the list $\{1,4,6,7,10,11,12,13,14\}$ of types of the table contains 4 and 14 but neither 2 nor 8. `#print axioms` on the nine main theorems (`lean/evidence/axioms.log`) reports no axiom for the vanishing statements and at most `propext`, `Classical.choice` and `Quot.sound` for the others. *What is assumed.* The passage between divisibility by $\Phi_{210}$ in $\mathbb{Z}[x]$ and vanishing at a primitive 210th root of unity uses the irreducibility of $\Phi_{210}$, which this development does not reprove (the Mathlib development above does); the list of nine table types is transcribed from [CDK] by hand; Lemma 5 in general, and the step from it to incompleteness, are not formalised.

# Concluding remarks {#sec.concluding}

The proved results of this note are a diagnostic correction and Galois-closure analysis for the conjectural weight 17 to 21 table of [CDK]. The five rotation-class totals and 336 height-2 witnesses were previously reported in [WDR], and the height thresholds of [CDK, Conjecture 4.5] are proved by [Fat26]. Our additions are the explicit missing weight-17 types $T_2$ and $T_8$, their hand proof, the Galois-closure proof, and the code-path forensics for the 96 new types, useful because downstream work cites the list. The Lean 4 certificates formalize sums $A$ and $B$ (together with finite exponent checks in `lean/`), while search completeness (Proposition 3) stays conditional on implementation.

# Code and data {#sec.code .unnumbered}

The code and data are on GitHub and archived on Zenodo (DOI <https://doi.org/10.5281/zenodo.24562183>), and `code/REPRODUCE.md` explains how to reproduce each result. The code and data are archived at https://github.com/mik-tf/vanishing-sums-missing-types (DOI: 10.5281/zenodo.24562183).
# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic; models Claude Opus 5.5, Claude Sonnet 5.5 and Claude Fable 5.2) was used in November and December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

[A006561] OEIS Foundation, sequence A006561, "Number of intersections of diagonals in the interior of a regular n-gon". https://oeis.org/A006561 (field %F gives the formula of [PR98, Theorem 1] with the coefficient 262).

[CDK] L. Christie, K. J. Dykema, I. Klep, "Classifying minimal vanishing sums of roots of unity", arXiv:2008.11268v2 [math.NT] (16 December 2025; v1, 25 August 2020). https://doi.org/10.48550/arXiv.2008.11268 (LaTeX source of v2 and the released code read; no journal version found).

[CJ76] J. H. Conway, A. J. Jones, "Trigonometric Diophantine equations (On vanishing sums of roots of unity)", Acta Arith. 30 (1976), 229-240. https://doi.org/10.4064/aa-30-3-229-240 (full text not consulted; statements as quoted in [CDK]).

[DK22] T. D'Nelly-Warady, K. S. Kedlaya, "Geometric decomposition of abelian varieties of order 1", in A. Bucur, W. Ho, R. Scheidler (eds.), Research Directions in Number Theory: Women in Numbers V, Assoc. Women Math. Ser., Springer, 2024, 253-270, https://doi.org/10.1007/978-3-031-51677-1_8; arXiv:2109.03986 (v1 2021, v2 2022, refereed version). (Introduction and the proof of Theorem 6.1 read in arXiv v1 and v2: the introduction cites [CDK, v1, Theorem 4.3] for the classification through weight 20, and the proof of Theorem 6.1 cites that theorem in v2 and [CDK, v1, Theorem 3.3] in v1; the rest not consulted.)

[Fat26] K. Fathi, "Multiplicity Thresholds for Minimal Vanishing Sums of Roots of Unity", Zenodo, record https://doi.org/10.5281/zenodo.25110736, version 7 (12 December 2026; record created 21 October 2026), CC BY 4.0 (version 7 read: Theorem 1.1 and the introduction).

[Her25] C. Herbig, "Answer to a question of Hung and Tiep on conductors of cyclotomic integers", Arch. Math. 126 (2026), no. 3, 247-256, https://doi.org/10.1007/s00013-025-02212-z; arXiv:2508.16732 (2025) (concluding statement seen; full text not consulted).

[LL00] T. Y. Lam, K. H. Leung, "On vanishing sums of roots of unity", J. Algebra 224 (2000), 91-109. https://doi.org/10.1006/jabr.1999.8089 (abstract only, full text not consulted).

[Man65] H. B. Mann, "On linear relations between roots of unity", Mathematika 12 (1965), 107-117 (full text not consulted; statement as quoted in [CDK]).

[OEIS] OEIS Foundation, sequence A273096, "Number of rotationally inequivalent minimal relations of roots of unity of weight n". https://oeis.org/A273096 (stops at weight 12).

[PR98] B. Poonen, M. Rubinstein, "The number of intersection points made by the diagonals of a regular polygon", SIAM J. Discrete Math. 11(1) (1998), 135-156, https://doi.org/10.1137/S0895480195281246; arXiv:math/9508209 (v1 1995; v2, 17 March 2006, and v3, 18 March 2006, correct the coefficient 232 to 262 in Theorem 1). arXiv LaTeX source of v1 and v3 read (Theorem 1, Table 1, Theorem 3); SIAM version not consulted; table and theorem numbers are those of the arXiv versions.

[WDR] G. J. Ward, B. W. Daugherty, S. M. Ryan, "Minimal vanishing sums of roots of unity: counts to weight 16, restricted conductor-210 enumerations to weight 27, rational dimension up to seventeen, and bonds of $K_{p,q}$ for the minimal sums of 2pq-th roots", Zenodo, concept DOI https://doi.org/10.5281/zenodo.23483793, versions 1.0 (2026-10-19, https://doi.org/10.5281/zenodo.23483794) to 1.5 (2026-10-26, https://doi.org/10.5281/zenodo.23667665); the title of versions 1.0 to 1.2 reads "counts to weight 16, provisional counts to weight 21, and repeated-root witnesses at conductor 210". Informal record; the totals at weights 17 to 21 are stated there to be provisional.

# Version history {#sec.history .unnumbered}

**Version 1.2 (20 December 2026).** Clarifies diagnostic-correction scope, credit to [WDR] and [Fat26], and the Lean 4 trust boundary in the abstract and Concluding remarks; adds canonical Page-1 ORCID, compact Version 1.2 / DOI front matter, Pandoc table captions, bridging prose after Figure 4, removes backticks on upstream [CDK] filenames, and rebuilds the PDF. No theorem, count or table entry changes.

**Version 1.1.0 (12 December 2026).** Corrects one statement of version 1.0.6. Version 1.0.6 listed among what this paper adds "that none of these at weight 21 has height 3 or more"; Fathi [Fat26] proves this for all minimal vanishing sums, so the Heights paragraph of Section 8 now presents our count only as an independent confirmation, and the abstract and the introduction credit [Fat26]. Also adds a second Lean 4 development, in the folder `lean/` with no dependency beyond Lean core, that checks the vanishing and minimality of $A$ and $B$ (Theorem 4) as divisibility by $\Phi_{210}$ in $\mathbb{Z}[x]$ with a modular certificate, and the finite computations behind Lemma 5 and Theorem 6 for the sums concerned; a paragraph in the Formal verification section states what it checks and what it assumes. No theorem, constant or threshold changes. The version line now stands on its own line in italics, after the keywords, and carries the concept DOI; in version 1.0.6 it opened the license paragraph. The paragraph on height 2 and the five types of [CDK] in Section 8 now also states the result of [Fat26]. The lemmas, propositions and theorems are now set as numbered statements, each followed by a labelled "Proof of ..." paragraph; this changes their presentation only. [Fat26] was not cited in versions 1.0 to 1.0.6. Version 1.1.0 also rewords the sentence on [WDR] in the abstract and in "What is known and what is new".

**Version 1.0.6 (5 December 2026).** Corrects seven statements of version 1.0.5, numbered (1) to (7) below, in the sources and details of versions 1.0 to 1.0.5. (1) The counts and the formula of Poonen and Rubinstein for the diagonals of the regular polygon are now attributed to their paper [PR98, Table 1, Theorem 3 and Theorem 1] and to OEIS A273096 and A006561, not to [CDK]; the coefficient 262 is attributed to arXiv v2 and v3 of [PR98]; [PR98] is now cited from its arXiv source, which we read, and it is no longer named among the sources we could not read. (2) The description of the injection run in the third mechanism: version 1.0.5 said 18 types and three $f_0$ classes; the text now states six types per labelling of each of four $f_0$ classes (24 for one labelling per class), with the 330 sums and the 18 new types of our key unchanged, and a note says which $f_0$ the key uses. (3) The initial of T. D'Nelly-Warady is corrected. (4) The initial of C. Herbig is corrected. (5) In Section 3, step 1, the argument that no $f_j$ is empty no longer relies on the minimality criterion it helps to prove; the mathematics is the same, and the step now says that it justifies the last sentence of Lemma 2. (6) The number 8258: versions 1.0 to 1.0.5 said that the table of [CDK] has 8258 sums at weight 17, but [CDK] list types (51 at weight 17) and give no count of sums at weights 17 to 21; 8258 is the number of rotation classes that we obtain by expanding those 51 types (computed, Section 4), and the numbers of sums set against ours at weights 18 to 21 come from the same expansion (computed, Section 8); the abstract, the short description, one sentence of the Introduction, the corrected counts of Section 4, three sentences of Section 7, and the figure caption, the table and the definition of *recoverable* of Section 8 now say so, and Section 8 now says what *listed sums* means. (7) The date of the entry for version 1.0.5 is corrected from 2 December to 3 December. Version 1.0.6 also makes these changes, which are not among the seven: the title and journal data of [Her25] are completed; [DK22] is cited as a book chapter with the versions in which it cites [CDK]; the Introduction now says that it is the refereed version of [DK22] that uses [CDK, v1, Theorem 4.3] in the proof of its Theorem 6.1; the abstract and "What is known and what is new" now credit [WDR] for the 336 sums of weight 21 and conductor 210 with a repeated root; and the Use of AI section names a third model. Version 1.0.5 also made these changes, not listed in its entry: it corrected the hybrid example of Section 7, which called the subsidiary type $(R_5:R_3)\oplus R_2$ of weight 6 (6 is the weight of the part; the subsidiary type has weight 8); it defined *subsidiary type* in Section 2 and used the term throughout; at weight 16 it changed "weight at most 6" to "weight 4 or 6"; it cited the [OEIS] reference in the Introduction; it also glossed the weight partition of Section 4 as the weights of $f_0,\dots,f_{p-1}$, added text descriptions of the figures and extended the AI-use statement to December 2026; and in the archive it renamed the Lean project to MissingTypes, renumbered Definition 2.5 to 2.4 in two script comments and reworded one output line of `code/vsr_third_step2.py` and its log `code/vsr_third_step2.log`, and it reworded comments of `code/figures/make_figures.py`. In the archive, version 1.0.6 also changes one comment of `code/lean/lakefile.lean` to name the Mathlib tag only. No theorem, no count of sums and no table entry changes.

**Version 1.0.5 (3 December 2026).** Corrects two statements of version 1.0.4. First, the text called the method of [WDR] different from ours; it is only partly different, and the abstract now says that at weight 17 [WDR] also enumerated the conductor 210 part in full by a second implementation; "What is known and what is new" and Section 9 now say the same. Second, the sentence in "What we do not claim" on the table of [CDK] outside weight 17 now states what is proved at weight 17 and what is computed, not proved, at weights 18 to 21. Credit: versions 1.0 to 1.0.4 did not credit [WDR] for the 336 minimal vanishing sums of height 2 at weight 21 (Section 8); versions 1.0 to 1.0.2 did not cite [WDR], and versions 1.0.3 and 1.0.4 cite it for the totals only. The text now says what [WDR] reports, that its number agrees with ours, and that the two sets have not been compared. Wording: Section 8 has a new paragraph that sets the sums of height 2 against the five types and Conjecture 4.5 of [CDK]; the definition of types and the remark on $(R_5 : 2R_3)$ are cited as [CDK, Definition 2.4] and [CDK, Remark 2.5(c)], their numbers in version 2 of [CDK]; the novelty paragraph now says which sources were searched and when. The Correction section of version 1.0.4 is now its entry in this Version history. An example at weight 16 of a subsidiary type that cannot occur there is removed. No result or count changes.

**Version 1.0.4 (29 November 2026).** Corrects one hypothesis in Lemma 2 of versions 1.0 to 1.0.2, which said: if $h$ vanishes, it is minimal iff (i), (ii) and (iii). The "only if" half of that statement is wrong as published, because it omits a hypothesis it needs. In the notation of Section 2, it holds when every $f_j$ is nonempty, or under the hypothesis of [CDK, Proposition 2.3] that $p$ divides the order of $h$ and is its largest prime factor; without either of them it fails. For $p=3$, $m=2$, $f_0=\{1,-1\}$ and $f_1=f_2=\emptyset$, the sum $1+(-1)$ is minimal vanishing, but $\mathrm{val}(f_0)=0$ and the other $f_j$ are empty, so the stated criteria fail. Here the order of the sum is 2, so $p=3$ does not divide it. The corrected hypothesis is now in the statement of Lemma 2 (Section 2). Version 1.0.3 already carried the corrected statement without saying so; this entry records the correction. Only the "only if" half of Lemma 2 as stated in versions 1.0 to 1.0.2 is affected; the sufficiency half, the search and Proposition 3 are not, because the normal form of Lemma 1 gives every $f_j$ nonempty, nor is Theorem 4, which applies Lemma 2 to six nonempty $f_j$ equal to $1+\nu^k$ and one of weight 5. No result or count changes.

**Version 1.0.3 (27 November 2026).** Lemma 2 states the hypothesis for the "only if" half of minimality (see version 1.0.4); the earlier record [WDR], which reports the same five totals as provisional, is cited. No result, search or count changes.

**Version 1.0.2 (27 November 2026).** An apostrophe fix in the Section 8 table note.

**Version 1.0.1 (26 November 2026).** The DOI.

**Version 1.0 (26 November 2026).** First version.
