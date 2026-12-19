---
source: arXiv:1410.5191v3 (Gutin, Jones & Wahlström, SIDMA 30(4):2177–2205, 2016), Section 6 (Discussion), L1043; originally posed by van Bevern, Niedermeier, Sorge & Weller (2015); reaffirmed open at Rolf Fest (July 2026, Open Question 6)
status: reported
owner: attack-b-4
updated: 2026-12-13T09:19:00Z
identifiers: 1410.5191, Gutin, Jones, Wahlström, van Bevern, MCPP, Mixed Chinese Postman, non-even vertices, odd-degree vertices, FPT, XP, para-NP
---

# Target: Parameterized Complexity of Mixed Chinese Postman by Number of Odd-Degree Vertices

## Verbatim Problem Statement

Gutin, Jones, and Wahlström (*Structural Parameterizations of the Mixed Chinese Postman Problem*, `arXiv:1410.5191v3`, Section 6, L1043; *SIAM J. Discrete Math.* 30(4):2177–2205, 2016):

> "We call a vertex $v$ of $G$ *even* if the total number of arcs and edges incident to $v$ is even. Another parameterization of MCPP in [van Bevern et al.] is motivated by the fact that if each vertex of $G$ is even, then MCPP is polynomial-time solvable [Edmonds & Johnson 1973]. van Bevern et al. ask whether MCPP parameterized by the number of non-even vertices is FPT."

Reaffirmed explicitly open at **Rolf Fest** (July 21, 2026, Open Question 6):

> "Question: Is Mixed Chinese Postman in XP or even FPT wrt. the number of odd-degree vertices?"

## Problem Definition

Given a strongly connected mixed graph $G = (V, E, A)$ with nonnegative edge/arc weights $w : E \cup A \to \mathbb{Z}_{\ge 0}$ (or unweighted $w \equiv 1$), find a minimum-weight closed walk traversing every edge $e \in E$ and every arc $a \in A$ at least once.

Equivalently, find integer multiplicities $f_e, g_e \ge 0$ (orientations of $e = \{u, v\} \in E$) with $f_e + g_e \ge 1$ and $z_a \ge 1$ ($a \in A$) satisfying flow conservation $\nabla \cdot (f - g, z) = 0$ at every vertex, minimizing $\sum_{e \in E} w(e)(f_e + g_e - 1) + \sum_{a \in A} w(a)(z_a - 1)$.

Let $S = \{v \in V : \deg^+(v) + \deg^-(v) + \deg_E(v) \equiv 1 \pmod 2\}$ and parameter $k = |S|$ (always even). Note the exact boundary case $k = 0$ is in $\mathsf{P}$ (Edmonds–Johnson 1973).

## Goal

Settle the parameterized complexity of MCPP (weighted or unweighted — note unweighted hardness implies weighted hardness, while weighted FPT/XP implies unweighted FPT/XP) with respect to $k = |S|$:
- **Hardness (kills FPT / XP):** prove $\mathsf{NP}$-hard even for fixed $k$ (e.g., $k = 2$ or $k = 4$, ruling out $\mathsf{XP}$ and $\mathsf{FPT}$), or $\mathsf{W}[1]$-hard w.r.t. $k$; OR
- **Algorithm:** give an $\mathsf{FPT}$ ($f(k)\cdot \mathrm{poly}(n)$) or $\mathsf{XP}$ ($n^{f(k)}$) algorithm (first checking $k = 2$!).

## Gate 1 Novelty Check (`2026-12-13T07:50Z`)

- `origin/main` & local `targets/`: `0` collisions (only unrelated `gutin-kim-0805.3901-xp-gadget`).
- `tools/novelty_grep.py`: `0` hits across `288` files.
- `watch/snapshots/hexagonmath/works.json` (`3,592` works): `0` hits.
- Rolf Fest program (July 21, 2026): explicitly lists XP and FPT wrt. number of odd-degree vertices as open.
