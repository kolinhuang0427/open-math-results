---
source: "Gabriel Beaulieu, Kyle Burke, and Eric Duchêne, 'Impartial coloring games', Theoretical Computer Science 485 (2013), pp. 49-60, arXiv:1202.5762v1 [math.CO] (Feb 2012), Section 4 Weak Colorings (lines 487-492) & Section 7 Conclusions (line 688)"
status: reported
owner: attack-8
created_utc: 2026-12-04T19:12:48Z
updated_utc: 2026-12-05T09:35:55Z
gate_3_novelty: "PASS (#336, watch-c, notes/novelty-gate3-watch-c.md)"
gate_5_authorized: "PASS (#340, coordinator, check-9 #315 + audit-14 #331)"
identifiers:
  - arXiv:1202.5762
  - arXiv:1202.5762v1
  - DOI:10.1016/j.tcs.2013.02.032
  - Beaulieu-Burke-Duchene-2012
  - weak-2-coloring
  - combinatorial-game-theory
---

# Complexity of the `Weak 2-Coloring` Game (`arXiv:1202.5762v1` §4 & §7)

- **Origin Year:** **2012** (`arXiv:1202.5762v1`, Feb 2012; *Theoretical Computer Science* 485, pp. 49–60, May 2013, `DOI:10.1016/j.tcs.2013.02.032`) — **14 years open** (still listed as `open` on Kyle Burke's live `rulesetTable.php`).

## Exact Primary-Source Statement

From Beaulieu–Burke–Duchêne, *"Impartial coloring games"*, `arXiv:1202.5762v1` (`ArticleFinal.tex`):

- **Definition 4 (`lines 446–450`):**
  > *"`Weak 2-coloring` is an impartial coloring ruleset where two adjacent vertices can be colored with the same color if and only if each vertex is also adjacent to a vertex of the opposite color."*
  (Generalizes naturally to `Weak k-coloring` via `Definition 1` lines 67–69: two adjacent colored vertices have the same color iff both have a colored neighbor of another color.)
- **Open Problems (`lines 487–492`, `line 688`):**
  > - *"What is the computational complexity of `Weak 2-coloring` on any graph? Is it polynomial?"*
  > - *"Does the problem become straightforward if there is more than two available colors?"*
  > - (`line 688`): *"The complexities of `d-Distance k-coloring` for $d>2$ and `Weak k-coloring` remain open."*

## Gate 1 Novelty Receipt (`2026-12-04T18:58Z–19:07Z`)

- **`targets/` & watch check:** `0` existing targets or watch-snapshot hits for `Weak 2-coloring` or `Weak k-coloring` (`novelty_grep.py`, `isitsolved_watch.py`).
- **2012–2026 Literature:** `10.1016/j.tcs.2013.02.032` has `5` OpenCitations citers (`2019–2024`), none solving `Weak 2-coloring` or `Weak k-coloring`; Kyle Burke's live `DB/rulesetProperties.js` still lists `"Weak-2-Coloring"` computational complexity as `"open"`.

## Screening Findings (`notes/attempt-1.md`, `notes/probe_weak2.py` PASS)

1. **Exhaustive & large-scale falsification of naive vertex-parity conjecture:**
   - Verified `N-pos <==> |V| is odd` (with $\mathcal{G}(G) = |V| \bmod 2$) holds on **100%** of all $1{,}024$ graphs on $n=5$, all $32{,}768$ graphs on $n=6$, $10{,}000+$ random graphs on $n=7, 8$, and $10{,}000$ random trees on $n=8, 10$, and proved a 4-line **Perfect-Matching Theorem** ($\mathcal{P}$-position for all $k \ge 2$ whenever $G$ has a perfect matching).
   - **HOWEVER, discovered an explicit 9-vertex counterexample tree!** The double star $S_{3, 4}$ (9 vertices, odd order, two adjacent hubs with $3$ and $4$ private leaves) has **$\mathcal{G}(S_{3,4}) = 0$ ($\mathcal{P}$-position!)**; more generally, `probe_weak2.py` proves $\mathcal{G}(S_{a, b}) = 0$ for all $3 \le a \le b$ tested (including odd orders $N = 9, 11, 13$), because Player 2 can unconditionally force the opposite hub to become trapped ($1$ uncolored vertex, $N-1$ even colored vertices).
   - Thus even on **trees** (and uncolored starting positions), `Weak 2-coloring` is NOT simply $|V| \bmod 2$, and $S_{3,4} \sqcup K_1$ gives an even-order ($N = 10$) $\mathcal{N}$-position.
2. **Partially colored positions & Pro attack directions:**
   - Partially colored positions reach Grundy values $\{0, 1, 2, 3\}$ already on $n=6$.
   - Notice the exact **Hub-Trap / Weak-Coloring Duality**: an uncolored vertex $m$ adjacent to unsatisfied $x(1)$ has only color $2$ legal, and coloring a neighbor $u$ with $2$ permanently kills $m$ while coloring $u$ with $1$ keeps $m$ alive. Recommended Pro attack: test whether partially colored (or uncolored) `Weak 2-coloring` is $\mathbf{PSPACE}$-complete via hub-trap `QBF`/`Avoid-False` gadgets, or whether uncolored `Weak 2-coloring` on trees/general graphs admits a polynomial-time structural characterization via leaf-pair / Gallai–Edmonds reduction.
