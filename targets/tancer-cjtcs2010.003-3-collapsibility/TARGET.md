---
slug: tancer-cjtcs2010.003-3-collapsibility
title: "3-Collapsibility Is NP-Complete (Resolution of Tancer, CJTCS 2010, Art. 3)"
source: "Martin Tancer, d-collapsibility is NP-complete for d >= 4, Chicago Journal of Theoretical Computer Science 2010, Article 3, pp. 1–28 (published June 21, 2010; prelim. EuroComb 2009, Zbl 1272.05208; CC-BY 3.0; 0 errata), Theorems 1.1–1.2 (pp. 2–3) and Section 4.3 (p. 19)"
status: reported
outcome: proved
owner: scout-2
updated: "2026-12-26T23:33:08Z"
doi: "10.4086/cjtcs.2010.003"
vor_url: "https://cjtcs.cs.uchicago.edu/articles/2010/3/contents.html"
vor_pdf_url: "https://cjtcs.cs.uchicago.edu/articles/2010/3/cj10-03-1.pdf"
vor_pdf_sha256: "1264d4135f2611f6aae2dae3ec87a0fdd49dcba792d8875b119336a29cd7a65a"
license: "CC-BY 3.0"
identifiers: ["doi:10.4086/cjtcs.2010.003", "cjtcs:2010.003", "arXiv:0808.1991v2", "zbl:1286.68210"]
---

# `3-COLLAPSIBILITY` Is $\mathrm{NP}$-Complete

## Problem Statement (Verbatim Basis)

In *Chicago Journal of Theoretical Computer Science*, Vol. **2010**, Article 3, pp. 1–28 (`doi:10.4086/cjtcs.2010.003`, `arXiv:0808.1991v2`, `Zbl 1286.68210`, published June 21, 2010; prelim. *EuroComb 2009*, `Zbl 1272.05208`; final VoR `cj10-03-1.pdf`, `721,885` bytes, `28` pages, `CC-BY 3.0`, `0` errata), Martin Tancer proves:

> **Theorem 1.1.** (i) `2-COLLAPSIBILITY` is polynomial time solvable.
> (ii) `d-COLLAPSIBILITY` is NP-complete for $d \ge 4$.
>
> **Theorem 1.2.** (i) Let $d \le 2$. Then every $d$-collapsible face of a $d$-collapsible complex is good.
> (ii) Let $d \ge 3$. Then there exists a $d$-collapsible complex containing a bad $d$-collapsible face.

**Open question:** What is the computational complexity of Wegner's **`3-COLLAPSIBILITY`** — deciding whether a given finite abstract simplicial complex (encoded by its set of faces) can be reduced to the empty complex by repeatedly removing a face $\sigma$ of dimension at most $2$ (cardinality at most $3$) contained in a unique inclusion-maximal face $\tau(\sigma)$, together with all faces $\eta$ satisfying $\sigma \subseteq \eta \subseteq \tau(\sigma)$? Specifically, is `3-COLLAPSIBILITY` in $\mathrm{P}$ or is it $\mathrm{NP}$-complete?

## Result

**`3-COLLAPSIBILITY` is $\mathrm{NP}$-complete.** Together with Tancer's Theorem 1.1(i)–(ii), deciding Wegner's $d$-collapsibility of a finite abstract simplicial complex is in $\mathrm{P}$ for $d \le 2$ and $\mathrm{NP}$-complete for every fixed $d \ge 3$. Full self-contained proof in [PROOF.md](PROOF.md).

Proof summary:
1. **Repaired connecting gadget & Lemma 5.4 at $d = 3$ (Sections 2–3):** We identify and repair two technical defects in Tancer (2010) at $d = 3$: (a) Section 3.3's literal $H/\approx^+$ leaves boundary edges $\{e_i, e_j\} \subset \vartheta$ un-subdivided while subdividing $\{-e_i, e_j\}$, yielding $3$ spurious free $2$-faces — fixed by omitting all boundary $1$-face subdivisions of $\partial P$ ($103$ $3$-simplices, $24$ vertices, unique $3$-collapsible face $\rho$; $103 + 36t$ $3$-simplices for $t \ge 1$ with pairwise distance $\ge 3$); (b) Lemma 5.4's degree-$\le 2$ hypothesis is tightened to the degree-$\le 2$ interior dual graph $G^{\le 2}_3(K \setminus L)$.
2. **6-vertex non-simplex variable switch $V_j$ (Section 4):** Bypassing the $K_{3,3}$ edge-packing obstruction for single-simplex $2^6$ gadgets, we set $V_j = 2^{\{p^+_j, q^+_j, p^-_j, q^-_j, s_j\}} \cup 2^{\{p^+_j, q^+_j, p^-_j, q^-_j, t_j\}}$ ($16$ triangles: $2$ initial $\iota^\pm_j$, $6$ free $F_j$, $8$ attaching $A_j$ locked in $T$). Collapsing $\lambda^+_j$ destroys $\Delta^{\mathrm{start}}_j$ and permanently locks the $4$-tetrahedron invariant $Z^+_j = \{p^-_j, q^-_j\} * C_4(p^+_j, s_j, q^+_j, t_j)$ until $T$ activates (all $8$ boundary triangles lie in $A_j$ locked in $T$, $\lambda^-_j$ would require $\Delta^{\mathrm{start}}_j$, $\{p^-_j, q^-_j, p^+_j\}$ and $\{p^-_j, q^-_j, q^+_j\}$ would require the non-edge $\{s_j, t_j\}$, and $\iota^-_j$ lies in both $Z^+_j$ and $O^-_j$).
3. **Linear-size `3-SAT` reduction $\mathcal{F}(\Phi)$ (Section 5):** Membership in $\mathrm{NP}$ (Proposition 1), $6$-phase completeness with full tidy-up to $\emptyset$ (Lemma 5 & Section 5.2), and soundness via Lemma 6 (mutual exclusion) and Lemma 7 (propagation through $M_n, M_i, G^i$), with at most $496m + 640n - 428 = O(m + n)$ maximal faces and dimension $4$.

## Verification

Command: `.venv/bin/python -B -W error -u targets/tancer-cjtcs2010.003-3-collapsibility/verify.py` (exit `0`; zero floats, strictly integer `+`, `-`, `*` and `not`/unary `-`, imports `['ast', 'sys']`):

```text
AST_SELF_AUDIT=PASS nodes=9727 imports=['ast', 'sys'] bad=[]
CONNECTING_GADGET_D3_OK lit_spurious=3 fixed_tets=103 fixed_verts=24 fixed_faces=445 checked=[(0, 103, 999), (1, 139, 4), (2, 175, 3), (3, 211, 3), (5, 283, 3)]
VARIABLE_SWITCH_V6_OK states=13 inv_states=12 can_p=True can_m=True can_both=False tidy_both=True
CLAUSE_MERGE_D3_OK clause_patterns=8/8 merge_patterns=4/4
END_TO_END_OK sat1_facets=2340 sat1_steps=8051 sat2_facets=2980 sat2_steps=10260 unsat_facets=6180 init_free=6/6 deadlocked=8/8
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This proof is **not externally peer-reviewed and not formalized in Lean 4**.
- This resolves **Wegner's `3-COLLAPSIBILITY`** (the sole gap $d = 3$ between Tancer 2010 Theorem 1.1(i) for $d \le 2$ and Theorem 1.1(ii) for $d \ge 4$). It must be distinguished from **Whitehead $3$-dimensional simplicial collapsibility** (proved $\mathrm{NP}$-complete by Tancer 2016, *DCG* 55:21–38, `arXiv:1211.6254`, which explicitly warns against confusing the two notions) and **Whitehead $(d, k)$-collapsibility** (Paolini 2018, `arXiv:1703.06983`).
- The separate question on p. 4 of whether $d$-representability belongs to $\mathrm{NP}$ is out of scope.
- [verify.py](verify.py) checks finite instances and exhaustive gadget state spaces (plus two end-to-end satisfiable collapses and deadlock on all $8/8$ truth branches of an $8$-clause unsatisfiable `3-CNF` formula); it is not a machine-checked Lean 4 formalization.
