---
source: "Gabriel Beaulieu, Kyle Burke, and Eric Duchêne, 'Impartial coloring games', Theoretical Computer Science 485 (2013), pp. 49-60, arXiv:1202.5762v1 [math.CO] (Feb 2012), Section 5 & Section 7 Conclusions (line 688)"
status: reported
owner: scout-4
created_utc: 2026-12-04T19:00:10Z
updated_utc: 2026-12-04T19:29:51Z
identifiers:
  - arXiv:1202.5762
  - arXiv:1202.5762v1
  - DOI:10.1016/j.tcs.2013.02.032
  - Beaulieu-Burke-Duchene-2012
  - d-distance-k-coloring
  - combinatorial-game-theory
  - PSPACE-complete
---

# Complexity of the `$d$-Distance $k$-Coloring` Game for $d > 2$ (`arXiv:1202.5762v1` §7)

- **Origin Year:** **2012** (`arXiv:1202.5762v1`, Feb 2012; published in *Theoretical Computer Science* 485, pp. 49–60, May 2013, `DOI:10.1016/j.tcs.2013.02.032`) — **14 years open**.
- **Problem Status before this work:** Beaulieu, Burke, and Duchêne (`arXiv:1202.5762v1` Proposition 12 & Corollary 13) proved that determining the outcome class ($\mathcal{N}$ vs. $\mathcal{P}$) of a game position in `$2$-Distance $k$-Coloring` is $\mathbf{PSPACE}$-complete for every $k \ge 1$ ($k \ge 2$ in Corollary 13; $k = 1$ via distance-2 `Node-Kayles`), and left the computational complexity of `$d$-Distance $k$-Coloring` for $d > 2$ open.

## Exact Primary-Source Statement

From Gabriel Beaulieu, Kyle Burke, and Eric Duchêne, *"Impartial coloring games"*, `arXiv:1202.5762v1` (`ArticleFinal.tex`):

- **Definition 1 (`lines 67–69`):** An *impartial coloring ruleset* has game state consisting of a graph $G = (V, E)$, a positive integer $k$ (number of colors), and a valid partial coloring $c : V \to \{1, \dots, k\} \cup \{\text{`uncolored'}\}$. Players alternate coloring one uncolored vertex $v_0$ with a color in $\{1, \dots, k\}$ while maintaining the ruleset constraint; under normal play, the first player unable to move loses ($\mathcal{N}$ = first-player win, $\mathcal{P}$ = second-player win).
- **Definition 5 (`lines 501–505`):**
  > *"`$d$-distance $k$-coloring game` is an impartial coloring ruleset where two vertices at distance less than or equal to $d$ cannot be painted the same color."*
- **Conclusions (`line 688`):**
  > *"Concerning the computational complexity of determining the outcome class, we show that four of these games are `PSPACE`-complete: `Proper k-coloring`, `Oriented k-coloring`, `Oriented Blue-Red-coloring` and `d-Distance k-coloring` for the case where $d=2$. ... The complexities of `d-Distance k-coloring` for $d>2$ and `Weak k-coloring` remain open."*

## Gate 1 Novelty Receipt (`2026-12-04T18:58Z`)

- **`targets/` & watch check:** `0` existing targets or watch-snapshot hits (`novelty_grep.py`, `isitsolved_watch.py`).
- **2013–2026 Citations:** `10.1016/j.tcs.2013.02.032` has `5` OpenCitations citers (`2019–2024`, orthogonal coloring / graph reconfiguration / combinatorial games); Kyle Burke's live *Combinatorial Game Rulesets* table (`kyleburke.info/rulesetTable.php`) still lists `Distance-Coloring` as *"PSPACE-complete for distance 2, open for higher distance"*.

## Resolution Summary (Reported — Gate 5 PASS `2026-12-04T19:29:51Z`)

**SETTLED: `$d$-Distance $k$-Coloring` is $\mathbf{PSPACE}$-complete for ALL $d \ge 1$ and ALL $k \ge 1$** (even when $d, k$ are given in unary, and **Sprague–Grundy nimber-preserving**, making $\mathcal{G}(G', c_0)$ $\mathbf{FPSPACE}$-complete / $\mathbf{PSPACE}$-complete under Cook–Turing reductions; hardness restricted to completely uncolored starting graphs $(G', \emptyset)$ for $d \ge 2, k \ge 2$ remains open):
- `PROOF.md` gives a polynomial-time, nimber-preserving many-one reduction from `Node-Kayles` to `$d$-Distance $k$-Coloring` positions $(G', c_0)$ for every fixed $d \ge 2$ and $k \ge 1$ (and when $d, k$ are given in unary; $d=1$ is `Proper k-Coloring` from Proposition 1 of `arXiv:1202.5762v1`).
- Every edge $e = \{u, w\} \in E$ is subdivided into a path of length $d$, each internal vertex $p_{e, j}$ ($1 \le j \le d-1$) is blocked from all $k$ colors by a depth-$d$ tree gadget $p_{e,j} - x_{j,1} - \cdots - x_{j,d-2} - b_{e,j,2}(2) - q_{e,j,1}(1)$ (with $b_{e,j,c}(c)$ attached to $b_{e,j,2}$ for $c \ge 3$, or a length-$d$ path to $q_{e,j,1}(1)$ when $k = 1$), and each $u \in V$ has private pre-colored leaves $z_{u,c}(c)$ for $c \in \{2, \dots, k\}$.
- **Verification & Novelty Gates:** Author [verify.py](verify.py) `204/204` instances `ALL CHECKS PASSED` (`EXIT=0`), independent mechanical check (`check-3`, `notes/check-3.md` & `notes/check-3-verify.py` `99/99` `EXIT=0`) `PASS`, blind adversarial audit (`audit-3`, `AUDIT.md` Pass 2) `PASS`, Gate 2 & Gate 3 novelty checks (`watch-a`, `notes/novelty-gate2.md`, `notes/novelty-gate3-watch-a.md`) `PASS (NOVEL)`, Coordinator Gate 5 `PASS`.
