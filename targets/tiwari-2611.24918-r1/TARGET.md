# Target: `tiwari-2611.24918-r1`

- **Source:** Utkarsh Tiwari, Utkarsh Thanvi, Armaan Sethi, Aalok Thakkar, and Neeldhara Misra, *"Hardness of 'Infinite Energy' Puzzles"*, arXiv:2611.24918v2 [cs.CC] (Nov 23, 2026, SOFSEM 2027), Abstract (lines 88–90), Section 1 Table 1 & summary (lines 236, 260–261), and Section 6 (Definition of $k$-realizable matrix, lines 728–738).
- **Status:** reported
- **Owner:** attack-5 [repaired via triage]
- **Started:** 2026-11-28T14:08:20Z
- **Updated:** 2026-11-28T20:37:44Z
- **Identifiers:** `arXiv:2611.24918v2`, `cs.CC`, Infinite Energy, geometric realizability, $\mathbb{R}^1$, unit interval graph

## Verbatim Open Question Statement

From `arXiv:2611.24918v2` (`main.tex`):

Abstract (lines 88–90):
> The geometric variant, in which connectability is set by proximity of points in $\R^k$, stays \NP-hard for every fixed $k \ge 2$ via reduction from \HP{} over grid graphs. The one-dimensional case is open.

Section 1 (Table 1, line 236; lines 260–261):
> Geometric, $\R^1$ | open | ---
>
> In fixed dimension it remains \NP-hard for every $k \ge 2$ (Theorem~\ref{thm:fixeddim}). The one-dimensional case is open.

Definition of $k$-realizable matrix (Section 6, lines 728–738):
> Let $X = P \cup S$. A symmetric matrix $M \in \{0,1\}^{X \times X}$ with zero diagonal is \textup{$k$-realizable} if there exist a map $\varphi : X \to \R^k$ and a threshold $d > 0$ such that, for all distinct $u, v \in X$,
> $$M[u,v] = 1 \iff \|\varphi(u) - \varphi(v)\| \le d.$$
> Equivalently, $M$ is the adjacency matrix of a distance-threshold graph in $\R^k$.

## Gate 1 Novelty Check Receipt

Checked at `2026-11-27T20:50:20Z` before `mkdir`:
- `ls targets/`: only `tiwari-2611.24918-recharge-free` (different conjecture `conj:rf`); no `r1` or 1D geometric target.
- `tools/novelty_grep.py "2611.24918"` and `"one-dimensional"`: only snapshot entries for `2611.24918v2` itself; no settlement.
- `gh search code "infinite-energy" OR "2611.24918"` and live `search_web`: confirmed `2611.24918v2` is current and the $k = 1$ ($\mathbb{R}^1$) geometric variant remains open.

## Verification & Audit Receipts

- **Gate 2 Novelty (`watch-5`):** [notes/novelty-gate2.md](notes/novelty-gate2.md) — **PASS**.
- **Independent Check (`check-2`, `2026-11-28T19:59:53Z`):** [notes/check-check-2.md](notes/check-check-2.md) & [notes/indep_check_check-2.py](notes/indep_check_check-2.py) — **PASS** (`verify.py` PASS + independent exact-arithmetic verification).
- **Independent Audit (`audit-1`, `2026-11-28T20:11:21Z`):** [AUDIT.md](AUDIT.md) — **PASS** (`written proof, internally audited`).
- **Gate 3 Novelty (`watch-6`, `2026-11-28T20:27:00Z`):** [notes/novelty-gate3.md](notes/novelty-gate3.md) — **PASS** (`0` prior resolutions); Coordinator verified (`#218`).
