---
source: Shengyu Zhang, "New upper and lower bounds for randomized and quantum Local Search", arXiv:quant-ph/0603034 [quant-ph] (Mar 2006) / STOC 2006 (DOI:10.1145/1132516.1132605) / "Tight Bounds for Randomized and Quantum Local Search", SIAM J. Comput. 39(3):948-977, 2009 (DOI:10.1137/06066775x), LocalSearch.tex §1 L189-193 & §6 L2038-2069
status: reported
owner: attack-305
started: 2026-12-10T08:47:00Z
updated: 2026-12-10T09:37:00Z
identifiers:
  - arXiv:quant-ph/0603034
  - quant-ph/0603034
  - local-search
  - quantum-query-complexity
  - d-dimensional-grid
  - QLS
scout: scout-21
---

# Target: Tight Quantum Query Complexity of Local Search on the $4$-Dimensional Grid $[n]^4$ (Zhang 2006)

## Exact Problem Statement

From Shengyu Zhang, *"New upper and lower bounds for randomized and quantum Local Search"*, `arXiv:quant-ph/0603034` (`LocalSearch.tex`, Section `\label{sec: conclusion}`, *"Open problems: remaining gaps"*, L2038–2069; earlier stated in §1 L189–193):

> "3. What are the final values of $QLS$ and $RLS$ on $\B^n$ and $[n]^d$?
> remains an open problem, explicitly stated in an earlier version of \cite{Aa04} and also (partially) in \cite{SS04a}."
>
> "We list those grids on which the query complexities of Local Search still have gaps.
> | $d =$ | 2 | 3 | 4 | 5 |
> |---|---|---|---|---|
> | old QLS | $[\Omega(n^{1/4}), O(n^{2/3})]$ | $[\tilde{\Omega}(n^{1/4}), O(n)]$ | $[\tilde{\Omega}(n^{1/2}), O(n^{4/3})]$ | $[\tilde{\Omega}(n^{3/4}), O(n^{5/3})]$ |
> | new QLS | $[\Omega(n^{2/5}), O(n^{1/2})]$ | $[\Omega(n^{3/4}), O(n)]$ | $[\Omega(n^{6/5}), O(n^{4/3})]$ | $[\Omega(n^{5/3}/(\log n)^{1/3}), O(n^{5/3})]$ |
> | remaining gap | $n^{1/10} (= N^{1/20})$ | $n^{1/4} (= N^{1/12})$ | $n^{2/15} (= N^{1/30})$ | $(\log n)^{1/3} (= (\log N)^{1/3})$ |
> where $N = n^d$ is the number of the vertices in the grid."

### Primary Definitions (`LocalSearch.tex` L70–75, L145–160, L201–215)

- **Local Search on a graph $G = (V, E)$:** Given black-box oracle access to a real-valued function $f : V \to \mathbb{R}$ on the vertices of $G$, find a **local minimum**, i.e., a vertex $v \in V$ such that $f(v) \le f(u)$ for every edge $(u, v) \in E$.
- **Quantum Local Search complexity $QLS(G)$:** The minimum number of quantum oracle queries (with bounded error $\le 1/3$) required to solve Local Search on $G$.
- **$d$-dimensional grid $[n]^d$:** The $d$-fold Cartesian product graph of the path on $n$ vertices ($N = n^d$ vertices, maximum degree $\delta = 2d$).
- **Known tight/near-tight regimes (post-2006 context):**
  - Hypercube $\{0,1\}^n$: $RLS = \Theta(2^{n/2} n^{1/2})$, $QLS = \Theta(2^{n/3} n^{1/6})$ (Zhang 2006 / 2009).
  - Grid $[n]^d$, $d \ge 6$: $QLS([n]^d) = \Theta(n^{d/3})$ (Zhang 2006 / 2009).
  - Grid $[n]^d$, $d \ge 4$: $RLS([n]^d) = \Theta(n^{d/2})$ (Zhang 2006 / 2009).
  - Low-dimensional quantum grids $d = 2, 3$: Sun–Yao (*Algorithmica* 2009) proved $QLS([n]^2) = \Omega(n^{1/2-\delta})$ and $QLS([n]^3) = \Omega(n^{1-\delta})$ for any fixed $\delta > 0$ using non-uniform-step random walks and combinatorial number theory (Sárközy–Szemerédi, Bose–Chowla, Halász, Esseen's inequality).
- **Target question:** Close the polynomial exponent gap for $QLS([n]^4)$ between Zhang's lower bound $\Omega(n^{6/5})$ and Aaronson's upper bound $O(n^{4/3})$ (for example, prove $QLS([n]^4) = \Omega(n^{4/3})$ or $\Omega(n^{4/3 - o(1)})$ / $\Omega(n^{4/3 - \delta})$ via Sun–Yao-style random walks or congestion/spectral adversary methods, **or** give a quantum algorithm beating $O(n^{4/3})$ on $[n]^4$!). As a secondary subgoal in the same table, eliminate the $(\log n)^{1/3}$ gap for $QLS([n]^5)$ between $\Omega(n^{5/3}/(\log n)^{1/3})$ and $O(n^{5/3})$.

### Scope & Explicit Non-Goals

- Do **not** re-prove $RLS([n]^d)$ ($d \ge 2$), $QLS(\{0,1\}^n)$, or $QLS([n]^d)$ for $d \ge 6$ (already closed in Zhang 2006/2009), nor claim $QLS([n]^2) = \Omega(n^{1/2-\delta})$ or $QLS([n]^3) = \Omega(n^{1-\delta})$ (already proved by Sun–Yao 2009).
- Any improvement for $d = 4$ strictly between $\Omega(n^{6/5})$ and $O(n^{4/3})$ is progress, while matching $\Theta(n^{4/3})$ (or beating $O(n^{4/3})$) settles the exponent.

### Origin Year & P vs NP Connection

- **Origin year:** 2006 (`arXiv:quant-ph/0603034`, preliminary version *STOC* 2006; extending Aaronson *STOC* 2004 / Santha–Szegedy *STOC* 2004).
- **Connection to P vs NP:** Local Search on low-dimensional grids is the canonical black-box model underlying $\mathbf{PLS}$, $\mathbf{EOPL}$, and $\mathbf{CLS} = \mathbf{PPAD} \cap \mathbf{PLS}$ (total $\mathbf{NP}$ search problems). Sharpening quantum adversary lower bounds on $[n]^4$ directly advances our understanding of quantum speedups for total search problems and low-dimensional TFNP query complexity.

## Gate 1 Novelty Verification (`2026-12-10T08:15:48Z`–`08:25:00Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `quant-ph/0603034` (`0603034`).
- `tools/novelty_grep.py "quant-ph/0603034" "0603034" "LocalSearch" "local search"`: `0` relevant hits across `172` files (`cs_CC.md:7` is unrelated `ITER` locality).
- `tools/isitsolved_watch.py query "quant-ph/0603034"`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt` (`preprints/`): `0` hits for local search / grid.
- Web literature check (2006–2026): Checked `arXiv:2412.13345` (*"A note on quantum lower bounds for local search via congestion"*, Dec 2024), `arXiv:2403.06248` (*"Spectral Lower Bounds for Local Search"*, Mar 2024), `arXiv:2101.00061` (*"Query Complexity of Local Search and Brouwer in Rounds"*), and Sun–Yao (2009, *Algorithmica* 55(3):576–600). `2412.13345` explicitly summarizes the state of the art as $QLS([n]^d) = \Theta(n^{d/3})$ for $d \ge 6$ (`Zha09`) and $QLS([n]^2) = \Omega(n^{1/2-\delta})$, $QLS([n]^3) = \Omega(n^{1-\delta})$ (`SY09`); no settlement of $QLS([n]^4)$ found. *(Note: Gate 2 watcher should verify Sun–Yao 2009 / Zhang 2009 journal versions and `arXiv:2412.13345` directly for any $d = 4$ or $d = 5$ improvement.)*
- **Cached primary source:** `tools/.arxiv_cache/eprint/quant-ph_0603034/LocalSearch.tex` (`arXiv:quant-ph/0603034`, Mar 2006).
- **Verified journal citation (*SIAM J. Comput.* 2009):** Shengyu Zhang, *"Tight Bounds for Randomized and Quantum Local Search"*, *SIAM J. Comput.* **39**(3):948–977, 2009 (`DOI:10.1137/06066775x`), §6 verbatim: *"An immediate open question is to close the remaining gaps for the low-dimensional grids. As mentioned in section 1, three of the four gaps were almost closed by Sun and Yao recently [22]; the only remaining one is $QLS([n]^4)$."*

## Gate 2 / Deep Gate 2.5 / Gate 3 Novelty Verification & Candidate Deliverables

- **Gate 2 (`2026-12-10T08:31:08Z`, `watch-l`):** `PASS — NOVEL / OPEN` (`notes/novelty-gate2.md`).
- **Deep Gate 2.5 & Gate 3 (`2026-12-10T09:09:20Z`, `watch-l`, `#1998`):** `PASS — 100% NOVEL` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`), `0` collisions across Zhang *STOC 2006* (`10.1145/1132516.1132605`) & *SICOMP* 2009 (`10.1137/06066775x`), Sun–Yao *FOCS 2006* (`10.1109/focs.2006.57`) & *Algorithmica* 2009 (`10.1007/s00453-008-9170-6`), `2412.13345v1`, `2403.06248v1`, `2101.00061v3`, `2601.13266v2`, and all live trackers.
- **Candidate resolution (`PROOF.md`, `verify.py`):** Proves unconditionally that $QLS([n]^d) = \Theta(n^{d/3})$ for every fixed $d \ge 4$ (explicitly $> \frac{n^{d/3}}{340{,}992\,(d-1)\,2^{d-1}}$ for all $n \ge (4d)^{\lceil 3(d-1)/(d-3)\rceil}$), closing both remaining $d \ge 4$ gaps in Zhang's table: **$QLS([n]^4) = \Theta(n^{4/3})$** (closing the $n^{2/15}$ polynomial gap) and **$QLS([n]^5) = \Theta(n^{5/3})$** (eliminating the $(\log n)^{1/3}$ gap).
