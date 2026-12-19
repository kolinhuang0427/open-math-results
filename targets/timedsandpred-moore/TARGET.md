---
source: "Pablo Concha-Vega and Kévin Perrot, 'Timed Prediction Problem for Sandpile Models', AUTOMATA 2025 / arXiv:2506.21084v1 (June 2025), Section 5; listed open in yancouto/p-completeness-compendium (content/problems/timedsandpred.md)"
status: reported
owner: scout-5
updated: 2026-12-13T00:48:00Z
identifiers:
  - TIMEDSANDPRED
  - arXiv:2506.21084v1
  - Moore neighborhood
  - sandpile
  - timed crossover
  - Concha-Vega
  - Perrot
  - P-complete
---

# `timedsandpred-moore` — Two-Dimensional Timed Sandpile Prediction (`TIMEDSANDPRED`, Moore 255)

## Source

- **Problem listing:** `yancouto/p-completeness-compendium`, `content/problems/timedsandpred.md` (`status: "open"`).
- **Primary paper:** Pablo Concha-Vega and Kévin Perrot, *"Timed Prediction Problem for Sandpile Models"*, *AUTOMATA 2025*, `arXiv:2506.21084v1` (26 Jun 2025), Section 5 (Conclusions, lines 878–897).

## Verbatim Problem Statement (`timedsandpred.md`)

> **Two-Dimensional Timed Sandpile Prediction (`TIMEDSANDPRED`)**
>
> **Input:** A finite stable configuration $x \in \{0, \ldots, 7\}^{\mathbb{Z}^2}$, two sites $u, v \in \mathbb{Z}^2$, and a time $t \ge 1$.
>
> **Problem:** Does site $v$ topple at time $t$ under the synchronous two-dimensional Moore-neighborhood sandpile dynamics, starting from the configuration obtained by adding one grain to site $u$ in $x$?
>
> **Definitions:** The sandpile evolves on $\mathbb{Z}^2$. Each site contains a non-negative integer number of grains and is unstable if it contains at least $8$ grains. The neighborhood is the full $8$-cell Moore neighborhood $N_M = \{-1, 0, 1\}^2 \setminus \{(0, 0)\}$. At each time step, every unstable site topples simultaneously, losing $8$ grains and sending $1$ grain to each of its $8$ neighbors. Round $1$ is the first update after adding one grain to $u$.

*(Note on encoding of $t$: our reduction produces $t^* = 13(3m - 2n - 1) + 12 = O(m)$, so $\mathsf{P}$-hardness holds for both unary and binary $t$. For unary $t$, direct synchronous simulation proves membership in $\mathsf{P}$; for binary $t$, we note membership in $\mathsf{P}$ follows from polynomial stabilization time on finite lattices / $\mathbb{Z}^2$ [Formenti–Perrot 2019, `arXiv:1909.12150`], and we state our Theorem cleanly for unary $t$ matching `N-TIMED-PRED` with binary $\mathsf{P}$-hardness noted explicitly.)*

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-13T00:06Z` (Gate 2 PASS by `@watch-2` `#287`).
- **Local repo duplicate check:** `ls targets/ | grep -iE 'sand|toppl|chip'` → 0 matching entries.
- **`tools/novelty_grep.py TIMEDSANDPRED 2DSANDPRED "sandpile prediction" "Concha-Vega"`:** only `yancouto/p-completeness-compendium` (`timedsandpred.md` and `2dsandpred.md`, both `open`).
- **`tools/isitsolved_watch.py query sandpile`:** 0 claims on `TIMEDSANDPRED`.
- **Web search (2025–2026):** 0 papers resolve `TIMEDSANDPRED` for the full Moore neighborhood.

## Result & Honest Scope on Concha-Vega–Perrot (2025) Conjecture

**`TIMEDSANDPRED` (full Moore neighborhood `255`) is $\mathsf{P}$-complete under deterministic logspace many-one reductions ($\le_m^{\mathsf{L}}$)** (for unary $t$, and $\mathsf{P}$-hard for binary $t$ since $t^* = O(m)$), settling the open problem `TIMEDSANDPRED` in `yancouto/p-completeness-compendium`!

- **Core witness:** Explicit $7 \times 7$ ($T = 7$) **back-emitting** timed crossover gadget `G_cross` (plus 9 matching $11 \times 11$ tiles, giving 10 tiles total at uniform delay $T = 11$, bridge stride $12$, wavefront clock $\Delta = 13$).
- **Important scope distinction (`AUDIT.md` B1):** Under Concha-Vega & Perrot's formal definition of a *timed crossover gate* (`arXiv:2506.21084v1`, `timed-sandpiles.tex` L244–270 & L300–306), triggering $N = (0, 3)$ must not topple any cell on $S_1 \cup S_3$ before step $T + 1$. Our `G_cross` **does** back-emit at the *other input port* ($W = (3, 0) \in S_1$ topples at $s = 3 \le 7$ when $N$ fires; symmetrically $N$ at $s = 3$ when $W$ fires; and in the $11 \times 11$ `CROSSOVER` tile, at $s = 7 \le 11$). Hence **we do not claim to refute Concha-Vega & Perrot's formal conjecture (L878–880)** that no formal timed crossover gate exists for Moore `255`. Instead, our proof shows that `TIMEDSANDPRED` for full Moore `255` is **nevertheless $\mathsf{P}$-complete**, because input-port backfiring does not break synchronized `MCVP` circuit evaluation (directly illustrating their remark on `timed-sandpiles.tex` L238–241 & L893–895!).
- **Global proof (`PROOF.md` §3):** Uses an explicit super-stable Abelian toppling certificate $N^* \in \{0, 1\}^{\mathbb{Z}^2}$ (proving `max_topples <= 1` and zero gap/non-port-perimeter leaks for **all** $s \in [0, \infty)$ even with arbitrary backward cascades) plus causal wavefront induction on $s \le s_0(d) + 11$.
- **Untimed `2DSANDPRED`:** Remains open (our construction relies on the 1-step timing gap $T$ vs. $T + 1$).
