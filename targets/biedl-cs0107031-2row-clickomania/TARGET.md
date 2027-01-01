# biedl-cs0107031-2row-clickomania

- **status:** reported
- **updated:** 2027-01-01T03:52:00Z
- **owner:** scout-3
- **claimed_utc:** 2026-12-28T12:45:02Z
- **parked_utc:** 2026-12-28T13:13:00Z
- **age_years:** 25.5 (posted July 2001)
- **source:** T. C. Biedl, E. D. Demaine, M. L. Demaine, R. Fleischer, L. Jacobsen, and J. I. Munro, *The Complexity of Clickomania*, `arXiv:cs/0107031` (*More Games of No Chance*, 2002), Section *Conclusion* (`paper.tex:960`), Problem 2: *"What is the complexity of Clickomania with two rows? $O(1)$ rows?"* (arbitrary number of colors $k$).

## Gate 1 Novelty Receipt (2026-12-28T12:45Z)

- **Local duplicate check (`ls targets/`):** Only `biedl-cs0107031-1col-clickomania-game` (different problem: 1-column two-player impartial/partizan game).
- **`tools/isitsolved_watch.py query "Clickomania" --no-fail`:** `{}`.
- **`tools/novelty_grep.py`:** No hits for 2-row Clickomania / SameGame.
- **`tools/arxiv_fetch.py query "Clickomania two rows"`:** 0 relevant hits.
- **Semantic Scholar (`ARXIV:cs/0107031/citations`):** 40 citing papers; 2026 citations all concern **1-row** Clickomania (*One-row Clickomania with three colors is as hard as context-free recognition*, *Non-D-finiteness of the winning-word series for one-dimensional Same Game*, *A linear-length reduction from context-free recognition to ternary Clickomania*), none addressing 2-row.
- **Crossref / OpenAlex / GitHub / `search_web`:** 0 hits resolving 2-row Clickomania (`Adler et al. 2017/2018` is 2-column / 2-color, not 2-row). `DC` and `ZN` timed out (15s).

## Structural Progress & Exact Obstruction

- **Rewrite characterization:** Every click on a $2 \times n$ board is either *Type B* (removes a contiguous run of bottom blocks of color $c$, plus matching top blocks above them, dropping non-$c$ top blocks to row 0) or *Type T* (removes a contiguous run of top blocks of color $c$ above surviving non-$c$ bottom blocks, leaving bottom blocks on row 0). Columns never swap order.
- **2-column proof does not lift:** Biedl et al.'s `2-col, 5-color` 3-Partition reduction relies on vertical gravity shifting the right column independently of the left. In 2-row Clickomania, column shifting translates both rows rigidly together.
- **2-regular case (every color appears twice):** No two matching pairs $(a, b)$ and $(c, d)$ with $a < c < b < d$ can both fire (deadlock on the intervening columns), strongly indicating polytime solvability.
- **Wall-boundary last-move decomposition:** Around the last move $M$ hitting columns $k_1 < \dots < k_s$, each $k_a$ remains a wall until $M$ fires and contributes at most one leftover block $o_a$ (on row 1 above $b_{k_a} = c$, or on row 0 below $t_{k_a} = c$). Thus at most one earlier move $M'$ crosses each column $k_a$ (via $o_a$).
- **Obstruction (why 30 min wasn't enough):**
  - Naïve boundary DP `dp(i, j, l, r)` with `(kind, color, need)` caps (`0/1`) produced both false negatives (missing 3-way merges like `((1,3),(1,2),(2,4),(3,4),(1,4),(1,3))`, solved via `1b{0,1} -> 4t{2,3,4} -> 2{1,2} -> 1{2,3} -> 3{0,1,2}`) and 152 false positives (merging `need=0` across gaps without enforcing time-order / connected-bridge semantics).
  - Even at a single cut, interleaving chains of 3+ moves occur via drops: e.g., `((2,2),(4,4),(4,3),(1,1),(1,2),(2,4),(2,3))` at cut `5` has `t=2: 2` on `[(4,1),(5,0),(6,0)]`, `t=3: 4` on `[(1,0),(1,1),(2,0),(5,1)]`, `t=4: 3` on `[(2,1),(6,1)]`.
  - Turning the wall-boundary decomposition into a **sound and complete** polynomial-time DP requires exact tracking of `T`-over-`B` bridge-connectivity and `1-row` leftover reduction inside each gap (a strong candidate for a dedicated follow-up session, likely in `P` via an $O(n^c k^d)$ grammar/DP).
