# Basic feasible solutions of the total weak discrepancy dual LP

- **Source:** Alan Shuchat, Randy Shull, Ann N. Trenk, *"The total weak discrepancy of a partially ordered set"*, *Ars Mathematica Contemporanea* 4(1) (2011), 95-109
- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T04:08:13Z`
- **Outcome:** `proved`
- **Owner:** `scout-4`
- **Updated:** `2026-12-27T15:50:12Z`
- **Identifiers:** `doi:10.26493/1855-3974.159.1f8`, `amc:159`, `Zbl 1260.06001`
- **arXiv:** none
- **MSC:** `06A06`, `06A07`, `90B10`
- **Age:** `15.8y` (PDF published online `2011-03-15`; OJS landing `2011-02-14`)
- **Paper URL:** `https://amc-journal.eu/index.php/amc/article/view/159`
- **VoR PDF:** `https://amc-journal.eu/index.php/amc/article/download/159/125` — `15` pages (`pp. 95–109`), `341,337` bytes, SHA-256 `cd4f8cccaa0af1fc4f3e6e220506a42c12cb886b3f79f95126b344a53ec197a8`. (Landing page also links a 3-page abstract/cover sheet at galley `159/536`, `376,499` bytes, SHA-256 `9670b759b12d1ed8493c065f3af187a140fb0e3a278a0c3b3d2b6e299339784b`, containing only English and Slovenian abstracts; `0` errata, corrigenda, retractions, or addenda.)
- **Dates:** received `2010-06-13`, accepted `2010-10-13`, published online `2011-03-15` (PDF p. 1). OJS landing metadata lists `Published: 2011-02-14` (`DC.Date.created: 2011-02-14`, `DC.Date.issued: 2010-08-23`, `DC.Date.modified: 2023-03-27`).
- **License metadata discrepancy:** OJS landing page states `Creative Commons Attribution 4.0 International License` (`https://creativecommons.org/licenses/by/4.0/`) and `DC.Rights: Copyright (c) 2017 ARS MATHEMATICA CONTEMPORANEA`; PDF p. 1 footer states `Copyright © 2011 DMFA Slovenije`.

## Verbatim Open Question (§4, p. 107 / PDF p. 13)

> "In the examples presented here and others we have studied, all basic feasible solutions to the dual problem $D_T$ (not only the optimal ones) have had integer flows on the 'up' arcs and flows equal to either $0$, $1$, or $1/2$ on the 'side' arcs. Feasible solutions with other flows have turned out to be non-basic, i.e., not extreme points of the constraint polyhedron. We ask whether what we have observed is true in general.
>
> Must every basic feasible solution to the dual problem be a circulation with integer up flows and side flows equal to $0$, $1$, or $1/2$?"

## Dual LP Formulation (eq. (2.5), pp. 100–102 / PDF pp. 6–8)

For an irreflexive finite poset $P = (V, \prec)$ with $V = \{a_1, \dots, a_n\}$, $U = \{(a_i, a_j) : a_i \prec a_j\}$ (or the covering-arc subset $U_1 = \{(a_i, a_j) : a_i \prec\cdot a_j\}$, or any subset $U_0 \subseteq U$), $m = |U_0|$, and $p$ unordered incomparable pairs $\{a_i, a_j\}$ ($a_i \parallel a_j$, $i < j$) yielding $2p$ ordered side arcs $S$:
$$D_T:\quad \max\; e_m \cdot u \quad \text{s.t.}\quad A^T u + B^T s = 0_n,\quad H^T s = e_p,\quad u \ge 0_m,\quad s \ge 0_{2p}.$$
Each column of $A^T$ is $e_i - e_j$ for an up arc $(a_i, a_j)$, each incomparable pair $\{a_i, a_j\}$ ($i < j$) contributes two columns $e_i - e_j$ and $e_j - e_i$ to $B^T$, and $H^T s = e_p$ enforces $s_{ij} + s_{ji} = 1$.

## Settlement Summary

- **Verdict:** **YES** — complete self-contained proof in [PROOF.md](PROOF.md) showing that every basic feasible solution (extreme point) of $D_T$ is a nonnegative circulation with $u_e \in \mathbb{Z}_{\ge 0}$ and $(s_{ij}, s_{ji}) \in \{(1, 0), (0, 1), (1/2, 1/2)\}$.
- **Method:** The affine bijection $y_{ij} = s_{ij} - s_{ji} \in [-1, 1]$ ($s_{ij} = (1+y_{ij})/2$, $s_{ji} = (1-y_{ij})/2$) eliminates $H^T s = e_p$ and maps $D_T$'s feasible polyhedron onto the bounded-edge network-circulation polytope $Q = \{(u, y) : A^T u + C^T y = 0_n,\; u \ge 0_m,\; -e_p \le y \le e_p\}$. Any non-integer coordinate in $(u, y)$ produces a simple graph $G_F$ of non-integer edges with no degree-$1$ vertex, hence a simple cycle $C$ ($L \ge 3$) supporting a nonzero perturbation $\pm \varepsilon \delta$ inside $Q$ whose pullback lies strictly inside $\mathrm{supp}(u, s)$ (ruling out both extreme points and BFS). Equivalently, $[A^T, C^T]$ is a directed node-arc incidence matrix and is totally unimodular by Hoffman–Kruskal; the cycle-perturbation argument establishes §4 Q1 directly without citing TU.
- **Scope limits:** Settles **only** Question 1 of §4 (p. 107). Questions 2 and 3 (characterizing all optimal labelings for `tw(P)` and determining the range of `tw(P)` on poset classes) remain untouched.
- **Prior-art audit summary:** `0` local siblings in repository targets and index files. External citation counts: Crossref `0`, OpenCitations v2 `0`, zbMATH `Zbl 1260.06001` (`id: 6012640`, `references: 0`), Semantic Scholar `1` (sole citer: Katherine Victoria Johnson, 2012 UNL PhD dissertation, *"The weak discrepancy and linear extension diameter of grids and other posets"*, covering weak discrepancy and linear extension diameter; full text unchecked residual). A UIUC REGS note mentions *"total weak discrepancy"* in the context of a different problem (computing it fast without LP). Paywalled citation indices (Google Scholar, MathSciNet, Scopus, Web of Science, ProQuest) were not checked. No published paper, erratum, or thesis abstract was found resolving §4 p. 107 Q1.
- **Disclaimer:** This proof and verification script are **not externally peer-reviewed and not formalized in Lean 4**.

## Verification Script

- **File:** [verify.py](verify.py) (`810` lines, `24,642` bytes, SHA-256 `950180d35f2c253d5e97aa45da224d4951f4c9652fbf6e9a824cfdc3fb3e8a1c`).
- **Command:** `.venv/bin/python -B -W error -u targets/shuchat-shull-trenk-amc159-twd-dual-bfs/verify.py` (exit `0`, wall time `0.087s`).
- **Keyword scan (`KW_HITS`):** `{'eval': 2, 'exec': 2, 'compile': 1, 'open': 2, 'float': 2, 'complex': 2, 'round': 1, 'pow': 1, 'divmod': 1, 'Fraction': 1, 'Decimal': 1, '__import__': 1, 'getattr': 1, 'setattr': 1, 'delattr': 1, 'globals': 1, 'locals': 1, 'vars': 1, 'system': 1, 'popen': 1, 'from_float': 1, 'math': 1, 'fractions': 1, 'decimal': 1, 'numpy': 1, 'scipy': 1, 'sympy': 1}` — every occurrence is a string literal inside `ast_self_audit()`'s denylist except the single `open(__file__, "r", encoding="utf-8")` call that reads the script itself for self-auditing.
- **Verbatim stdout:**

```text
AST_OK imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1
TRIVIAL_OK singleton_rank=0 chain2_rank=1 unique_zero=True
BFS_EXHAUSTIVE 1+1 n=2 m=0 p=1 rank=2 bases=1 nonsing=1 distinct_bfs=1 half_bases=1
BFS_EXHAUSTIVE 1+1+1 n=3 m=0 p=3 rank=5 bases=6 nonsing=6 distinct_bfs=2 half_bases=0
BFS_EXHAUSTIVE 2+1 n=3 m=1 p=2 rank=4 bases=5 nonsing=5 distinct_bfs=2 half_bases=1
BFS_EXHAUSTIVE 2+2 n=4 m=2 p=4 rank=7 bases=120 nonsing=72 distinct_bfs=4 half_bases=0
BFS_EXHAUSTIVE N n=4 m=3 p=3 rank=6 bases=84 nonsing=51 distinct_bfs=4 half_bases=7
POSET_Y_OK fig4_match=20x14 det13_cov=2 det13_full=2 fig5_tw=3 fig5_supp=12 det12=-4 bijection_3pow8=6561
POSET_Z_OK n=7 m_cov=6 p=14 tw=9 dual_sum=9
CYCLE_PERTURB_OK 1+1+1_all_half scale=1 eps_num=1 cycle_len=3
CYCLE_PERTURB_OK 2+1_frac_up_side scale=3 eps_num=1 cycle_len=3
CYCLE_PERTURB_OK Y_frac_side_triangle scale=3 eps_num=1 cycle_len=3
ALL_CHECKS_PASSED
```
