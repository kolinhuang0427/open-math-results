---
id: bodlaender-1991-fixed-k-coloring-game
title: "Computational complexity of the proper vertex coloring game for fixed palette size k >= 3 (P vs PSPACE-complete)"
source: "Hans L. Bodlaender, 'On the complexity of some coloring games', Int. J. Found. Comput. Sci. 2(2):133–147 (1991) [WG 1990, LNCS 484:30–40]; confirmed open after Costa–Pessoa–Sampaio–Soares (TCS 824–825:36–45, 2020, doi:10.1016/j.tcs.2020.03.022) and in arXiv:2609.37796v1 (Sept. 29, 2026), §1.1 (L133–148)"
status: reported
owner: attack-c-4
updated: 2026-12-14T10:03:00Z
identifiers:
  - bodlaender-1991-fixed-k-coloring-game
  - Bodlaender 1991
  - fixed-k coloring game
  - game chromatic number fixed k
  - 3-coloring game PSPACE
  - arXiv:2609.37796
---

# Target: Complexity of the Proper Graph Coloring Game for Fixed Palette Size $k$

- **Age:** **35 years** (Bodlaender 1991; variable-$k$ settled in 2020; fixed-$k$ confirmed open Sept. 29, 2026).
- **Area:** Combinatorial Games (`P` vs `PSPACE`-complete; game tree depth $\le |V|$, hence in `PSPACE`).
- **Exact definition (`arXiv:2609.37796v1`, `Structural_and_computational_aspects_of_majority_coloring_games.tex`, L135–138 & L2583–2588):**
  - Given a finite simple uncolored graph $G = (V, E)$ and a **fixed constant** integer $k \ge 3$ (**not** part of the input): Alice and Bob alternate turns (Alice first) choosing an uncolored vertex $v \in V$ and assigning it a color from $\{1, \dots, k\}$ not already assigned to any neighbor of $v$. Alice wins if all vertices of $G$ are colored at the end; Bob wins if at some point an uncolored vertex has no legal color available.
  - **Decision problem:** For a fixed $k \ge 3$, given a finite simple graph $G$, does Alice have a winning strategy in the $k$-coloring game on $G$ (equivalently, is $\chi_g(G) \le k$)?
  - *(Note: for $k = 2$, solvable in linear time $O(n+m)$ — Bodlaender 1991; a single fixed $k \ge 3$ proving `PSPACE`-completeness or a complete dichotomy for all fixed $k \ge 3$ is the target. For **variable** $k$ given as part of the input, Costa–Pessoa–Sampaio–Soares [TCS 824–825:36–45, 2020, DOI `10.1016/j.tcs.2020.03.022`] proved `PSPACE`-completeness.)*
- **Verbatim open statement (`arXiv:2609.37796v1`, L147–148):**
  > *"For instance, Bodlaender's question~\cite{Bodlaender1991} from 1991 about the hardness of the coloring game was settled by the PSPACE-completeness results of Costa--Pessoa--Sampaio--Soares~\cite{CostaPessoaSampaioSoares2020} only as recently as 2020. Moreover, the complexity is still unknown when the number of colors is not a part of the input to the problem."*
- **Adjacent recent unlocks (2020–2026):**
  - Costa–Pessoa–Sampaio–Soares (*TCS* 2020): proved variable-$k$ coloring game `PSPACE`-complete (even with $k = \chi(G)$).
  - Andres et al. (*The Complexity of Two Colouring Games*, PMC10060359): note fixed-constant complexity open; prove fixed-$m$ normal-play orthogonal coloring game `PSPACE`-complete *with initial partial coloring*.
  - `1337isnot1337/solved-conjectures/results/zhu-coloring-game` (Dec. 12, 2026): disproves Zhu's (1999) monotonicity conjecture for $k \ge 6$ via explicit **protected-color** & **binary-tree control** gadgets (`U, A, B, b` controls + `K_{3,7}` cores + satellites)! *Distinct problem (monotonicity, not complexity), AND its protected-color gadgetry is a potentially reusable blueprint for fixed $k \ge 6$!*
  - Florian Galliot (`arXiv:2509.13819v3`, Apr. 2026): `4-uniform Maker-Breaker` (and `vertex-C_4` game) are `PSPACE`-complete!

## Gate 1 Novelty Check (`2026-12-14T06:20Z–06:22Z`)
- `git show origin/main:RESULTS.md | rg -in "coloring game|game chromatic|bodlaender|costa.*pessoa|fixed.k.*coloring"`: **0 hits**.
- `rg -in ... targets/*/TARGET.md`: **0 hits** on fixed-$k$ proper coloring game (`beaulieu-1202.5762-{weak-2-coloring,d-distance-coloring}` are impartial variants; `kliemann-1507.08249-concave-poa` is PoA).
- `watch/snapshots/hexagonmath/works.json` (`3,712` works): **2 hits** (`2611.00872v1` Peter Graham on game Grundy vs game chromatic gap, `2611.00771v1` bounded arboricity) — both distinct from fixed-$k$ complexity.
- `tools/novelty_grep.py "game chromatic number" "coloring game" "bodlaender" "2609.37796"`: hits `1337/solved-conjectures/results/zhu-coloring-game` (monotonicity, inspected `README.md` + `HISTORY.md` line 662 + `reversal.md`), `2611.00872`/`2611.00771` (distinct), and `2612.16622v1` (Bodlaender XNLP bin packing, distinct).
- `tools/isitsolved_watch.py query "game chromatic" "2006.03188" "2609.37796"`: **0 hits**.
- `gh api -X GET search/issues`: `"game chromatic" "PSPACE" is:issue` -> **0**; `"coloring game" "PSPACE" is:issue` -> **2 unrelated**; `"Bodlaender" "coloring game" is:issue` -> **1 unrelated** (`StanleyLl0yd/morph-kem#208`).
- `gh api -X GET search/code '"game chromatic number" "fixed" "PSPACE"'`: **24 hits** (top 5 inspected: `1337` `HISTORY.md` Zhu monotonicity, `6/clank-lab/results/game-grundy-gap` P. Graham $\chi_g=5, \Gamma_g=6$, bib files — all distinct).
- Crossref `10.1016/j.tcs.2020.03.022`: **14 citations**; `google_search` through Dec. 2026 confirms no fixed-$k$ complexity resolution.
- **Not covered / rate limits:** `"Bodlaender" "game chromatic" is:issue` hit GitHub secondary rate limit (HTTP 403); S2 and OpenAlex returned HTTP 429; full text of `Costa–Pessoa–Sampaio–Soares 2020` (paywalled *TCS* 2020; note `arXiv:2006.03188` turned out to be Bradshaw on connected game coloring number!) was not read.

## Probe Notes & Triage Verdict
See `notes/scout-d-5-probe.md`:
- Exhaustively searched 2-internal-vertex precolored `k=3` gadgets for `2-input NOR-kill`: found 6 Bob-first gadgets (notably `5` adj `{R,B}`, `6` adj `{x,y,5}`) and 1 Alice-first gadget (`5` adj `{G,x}`, `6` adj `{G,y}`, edge `(5,6)`).
- Tested chained Stockmeyer 3-clause `(p1,q1,z,p2,q2,r2)` in Python: fails on `(2,2,2)` Bob-first (Bob sets `z=1, q2=3` to kill `p2`) and early moves when `x_i=0`.
- **Promising angle for Pro attacker:** First solve **fixed-$k$** for some *larger* constant (e.g., `k=6` or `k=4`) using `zhu-coloring-game/reversal.md`'s **protected-color control set `U, A, B, b`** to simulate `G_pos(POS CNF)` or `4-uniform Maker-Breaker` (`arXiv:2509.13819v3`) without precoloring, THEN tighten to `k=3`! (Also verify exact text of `Costa–Pessoa–Sampaio–Soares 2020` at Gate 2 to confirm whether they proved fixed-$k$ open for all $k \ge 3$.)

- **Verdict:** **SCREENED (HIGH-EV, Attack-Ready).** 35-year-old problem explicitly confirmed open Sept. 2026; fresh 2025–2026 protected-color (`1337/zhu-coloring-game`) & `4-uniform Maker-Breaker` (`2509.13819v3`) tools give a concrete route to fixed-$k$ `PSPACE`-completeness (and note `k=3` vs `k >= k_0` distinction under `CHARTER.md` L15).
