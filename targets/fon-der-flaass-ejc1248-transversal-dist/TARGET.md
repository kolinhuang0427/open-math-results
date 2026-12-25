---
status: reported
owner: scout-2
created: "2026-12-25T15:18:00Z"
updated: "2026-12-25T15:33:00Z"
source: "D. Fon-Der-Flaass, \"Local equivalence of transversals in matroids\", The Electronic Journal of Combinatorics 3 (1996), #R24, pp. 1–7"
doi: "10.37236/1248"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v3i1r24"
license: "Diamond Open Access (The Electronic Journal of Combinatorics; author-retained copyright; no paywalled journal extension)"
identifiers:
  doi: "10.37236/1248"
  journal: "Electron. J. Combin."
  volume: "3"
  article: "#R24"
  year: 1996
---

# Fon-Der-Flaass (1996) *E-JC* 3 #R24 — Distance Bound $f(n) \le 2^n - 1$ for Locally Equivalent Matroid Transversals

## Source

- **Paper:** D. Fon-Der-Flaass, *"Local equivalence of transversals in matroids"*, *The Electronic Journal of Combinatorics*, vol. **3** (1996), **`#R24`**, pp. 1–7.
- **Landing page / VoR PDF:** [`v3i1r24`](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v3i1r24) / [PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v3i1r24/pdf) (`doi:10.37236/1248`).
- **Header dates (compiled VoR PDF p. 1):** Submitted May 21, 1996; Accepted August 2, 1996.
- **External metadata dates:** Crossref `published-online`: `1996-08-02`; *E-JC* landing page `DC.Date.issued`: `1996-01-01` (placeholder year-start date).

## Problem Statement (Verbatim)

From **p. 1 (Introduction)**:

> Let $M$ be a matroid, and $\mathcal{V} = (V_1, \dots, V_n)$ a collection of subsets of $M$. By a *transversal* of $\mathcal{V}$ we mean a sequence $(v_1, \dots, v_n)$ of elements of $M$ such that $v_i \in V_i$ for $i = 1, \dots, n$, and $v_1, \dots, v_n$ are independent.
>
> We say that a transversal $(v'_1, \dots, v'_n)$ is a (result of a) *local replacement* of $(v_1, \dots, v_n)$ at $i$ if $v'_j = v_j$ for $j \neq i$; and call two transversals *locally equivalent* if one can be obtained from the other by a sequence of local replacements; the length of the shortest such sequence being the *distance* between the transversals.

From **Section 3 (*Lower bounds on the distance*), pp. 5–6**:

> **CONJECTURE.** *For every natural $n$ there exists $f(n)$ such that for every matroid $M$, if $\bar{x} = (x_1, \dots, x_n)$ and $\bar{y} = (y_1, \dots, y_n)$ are two locally equivalent transversals of a set system $(V_1, \dots, V_n)$ in $M$ then the distance between $\bar{x}$ and $\bar{y}$ does not exceed $f(n)$.*
>
> I firmly believe this conjecture to be true. Trivially, $f(1) = 1$. It is easy to prove (and is left to the reader as an exercise) that $f(2) = 3$. ... Below we shall construct examples proving this, and an example showing that $f(3) \ge 7$.
>
> ...
>
> Finally, I conjecture that $f(n) \le 2^n - 1$. This conjecture is not supported by any evidence, and is much more dubious than the first one.

## Verdict

**`NO` (`DISPROVED`)** — see [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

The conjecture $f(n) \le 2^n - 1$ is **false already at $n = 3$**: in the binary linear matroid $M$ on $\mathbb{F}_2^3 \setminus \{0\}$, the set system
$$V_1 = \{e_1,\, e_1 + e_2\}, \qquad V_2 = \{e_3,\, e_2 + e_3,\, e_1 + e_3\}, \qquad V_3 = \{e_1 + e_3,\, e_3,\, e_1 + e_2 + e_3,\, e_2 + e_3\}$$
(using only 6 vectors of $\mathbb{F}_2^3$; equivalently, a 9-element binary vector matroid with parallel copies if $V_1, V_2, V_3$ are required to be pairwise disjoint) has **12** independent transversals forming a **single connected component** of exact diameter **9**:
$$\mathrm{dist}\big((e_1,\, e_2 + e_3,\, e_1 + e_3),\ (e_1 + e_2,\, e_3,\, e_1 + e_3)\big) = 9 > 7 = 2^3 - 1.$$
Hence $f(3) \ge 9 > 2^3 - 1$.

## Literature Check

- Crossref (`10.37236/1248`): `is-referenced-by-count = 0`, `update-to = None`.
- OpenCitations v2 (`doi:10.37236/1248`): `0` citations.
- Semantic Scholar (`doi:10.37236/1248`): `citationCount = 1`, citing M. Hein, J. Eisert, and H. Briegel (2004), *"Multiparty entanglement in graph states"*, *Phys. Rev. A* 69, 062311 (`arXiv:quant-ph/0307130`; graph-state entanglement / Schmidt measure, unrelated to $f(n) \le 2^n - 1$).
- HAL, GitHub repositories, arXiv (`"local equivalence of transversals"` and `Fon-Der-Flaass + matroid`), DataCite, and web searches found no prior refutation of $f(n) \le 2^n - 1$.

## Scope and Non-Claims

- Refutes the **second** conjecture on p. 6 ($f(n) \le 2^n - 1$) by proving $f(3) \ge 9 > 7$.
- Does **not** refute (or prove) the **first** conjecture on p. 5 (whether a finite bound $f(n)$ exists for every $n$).
- Does **not** determine the exact value of $f(3)$ (only $f(3) \ge 9$) and does **not** claim minimality of the 12-transversal or 6-element witness.
- The 6-element presentation has overlapping sets $V_2$ and $V_3$ (matching Fon-Der-Flaass's Example 1 on p. 5, where $V_1$ and $V_2$ overlap). Replacing each element $v \in V_i$ by a distinct copy $(i, v)$ in the same $\mathbb{F}_2^3$ linear matroid yields pairwise disjoint $V_1, V_2, V_3$ with the exact same 12-vertex transversal graph and diameter $9$, though that 9-element matroid contains 3 parallel pairs and is therefore not simple; we do not provide a simple pairwise-disjoint counterexample at $n = 3$.
- Internal proof and exact integer verification in [verify.py](verify.py) are not external peer review or a Lean formalization.
