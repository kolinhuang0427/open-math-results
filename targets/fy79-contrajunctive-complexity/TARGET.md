---
id: fy79-contrajunctive-complexity
title: "Exact Complexity of Partizan Contrajunctive Annihilation on Cyclic and Acyclic Directed Graphs"
status: reported
owner: scout-2
updated: "2026-12-23T06:04:00Z"
source: "arXiv:cs/0106019v2 (Demaine & Hearn, 2008-04-22, §4.3, sanitized.tex L756–759), citing Fraenkel & Yesha, Discrete Appl. Math. 1(1–2):15–30 (1979)"
identifiers:
  - "arXiv:cs/0106019v2"
  - "doi:10.1016/0166-218x(79)90012-x"
  - "Contrajunctive"
---

# Target: Exact Complexity of `Contrajunctive` (`FY79` / `arXiv:cs/0106019v2` §4.3)

## Primary Statement (Verbatim)

From Erik D. Demaine and Robert A. Hearn, *"Playing Games with Algorithms: Algorithmic Combinatorial Game Theory"*, `arXiv:cs/0106019v2` (submitted `2001-06-11`, updated `2008-04-22`, `Comments: 42 pages, 18 figures. Major revision to survey, and new author. To appear in Games of No Chance III`), §4.3 (*"Games of Pursuit: Annihilation, Remove, Capture, Contrajunctive, Blocking, Target, and Cops and Robbers"*), `sanitized.tex` L726–730 and L756–759:

> (L726–730) *"A generalization of this impartial game, called \emph{Annihilation}, is when two (or more) types of tokens are distinguished, and each type of token can travel along only a certain subset of the edges.  As before, if a token is moved to a vertex containing a token (of any type), both tokens are annihilated."*

> (L756–759) *"A different partizan version of Annihilation is \emph{Contrajunctive}, in which players can move both types of tokens, but each player can use only a certain subset of the edges.  This game is NP-hard even for acyclic graphs \cite{Fraenkel-Yesha-1979} but otherwise its complexity seems open."*

Primary origin: Aviezri S. Fraenkel and Yaacov Yesha, *"Complexity of problems in games, graphs and algebraic equations"*, *Discrete Applied Mathematics* **1**(1–2):15–30 (1979), `doi:10.1016/0166-218x(79)90012-x`. (47.0 years open.)

## Resolution Summary (`PROOF.md`, `verify.py`)

We settle the exact complexity of `Contrajunctive` on both **general (cyclic)** and **acyclic (DAG)** directed graphs, on **simple, loopless, arc-disjoint** ($E_L \cap E_R = \emptyset$) digraphs, under **all** standard collision conventions:
1. **Theorem 1 (Cyclic `ST=COLLIDE`, 1-type, 2-type, or $k$-type):** On general directed graphs with `ST=COLLIDE` (moving any token onto a vertex holding a token of any type annihilates both), deciding $W_L$ (Left win), $W_R$ (Right win), $D$ (draw), $W_L \cup D$ (Left non-losing), and 3-way outcome classification in $\{W_L, W_R, D\}$ are all **$\mathsf{EXPTIME}$-complete** (even for simple loopless arc-disjoint $E_L \cap E_R = \emptyset$ graphs, with 1 token type or with $k \ge 2$ token types by placing isolated sink tokens of types $2, \dots, k$).
2. **Theorem 2 (Acyclic / DAG `ST=COLLIDE`, 1-type, 2-type, or $k$-type):** On directed acyclic graphs ($E_L \cup E_R$ acyclic), deciding $W_L$ and deciding $W_R$ (no draws occur) are both **$\mathsf{PSPACE}$-complete** (simple loopless arc-disjoint DAGs).
3. **Theorem 3 (`ST=BLK`, 2-type, same-type blocked & opposite-type annihilates):** Under the alternative convention where same-type collisions are forbidden and opposite-type collisions annihilate both tokens, cyclic 2-type `Contrajunctive` is **$\mathsf{EXPTIME}$-complete** (all 5 formulations) and DAG 2-type `Contrajunctive` is **$\mathsf{PSPACE}$-complete** (both $W_L$ and $W_R$), via the `Edge Blocking`-style adaptation with `ctrl`+`mem` of Type 1 and `life`/`r`-chain of Type 2.

*(Note: All three theorems are completely self-contained from Chandra–Kozen–Stockmeyer 1981 `doi:10.1145/322234.322243` and `TQBF` Garey–Johnson 1979. No unrefereed preprints or other target proofs are depended upon.)*

## Non-Claims
- Misère play is not addressed.
- Bounded-out-degree ($\Delta^+ = O(1)$) restrictions are not claimed (our `ST=COLLIDE` construction uses out-degree $O(m)$ on `V_ctrl^L` and $O(1)$ elsewhere on cyclic graphs, and $O(m)$ on `p_i, q_i` in DAGs; Theorem 3 `ST=BLK` has $\Delta^+ \le 4$ on cyclic graphs).
- Variations where *token types* also have distinct per-type edge restrictions in addition to player edge restrictions are not claimed.

## Step-0 / Gate 1 Novelty Receipt (`2026-12-22T20:26Z`)
- `targets/` & `tools/novelty_grep.py "Contrajunctive"`: `0` hits (sibling targets `demaine-cs0106019-edge-blocking` and `fg87-annihilation-cyclic` do not address `Contrajunctive`).
- `tools/isitsolved_watch.py query`: `Contrajunctive` (`0`), `contrajunctive` (`0`), `Yesha` (`0`), `0106019` (`1` = unrelated `demaine-cs0106019-edge-blocking`), `Fraenkel` (`2` unrelated), `Goldschmidt` (`1` unrelated).
- `tools/arxiv_fetch.py query 'all:"Contrajunctive"'`: `0` hits.
- `CrossRef` (`Contrajunctive annihilation game complexity` & `FY79` metadata `doi:10.1016/0166-218x(79)90012-x`): `0` resolutions.
- `OpenCitations v2` (`doi:10.1016/0166-218x(79)90012-x`): `47/47` DOIs title-filtered via `CrossRef` — `0` hits on `Contrajunctive` (`2011` Dereniowski is `Node Blocking` for DAGs; `1987` FG87 is `Annihilation`/`Hit`/`Edge Blocking`).
- `DataCite` (`contrajunctive`): `0`; `Zenodo` (`"contrajunctive"`): `0`; `HAL` (`contrajunctive`): `0`.
- `search_web` (2 queries): only summarizes `FY79` NP-hardness and `cs/0106019` open statement; `0` resolutions.
- Residual: `api.github.com/search/issues` returned HTTP `403` rate limit exceeded (for Gate 2 to retry).
