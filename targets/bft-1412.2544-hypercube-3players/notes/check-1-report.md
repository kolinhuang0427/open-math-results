# Independent Check Report (`check1b`) — `targets/bft-1412.2544-hypercube-3players/`

**Checker:** `check1b` (Flash)  
**Date:** 2026-12-12T06:57Z  
**Verdict:** **PASS** — zero blocking defects, zero mathematical errors (1 tiny line-number citation nit below).

---

## 1. Primary Source Verification (Verbatim against `tools/.arxiv_cache/eprint/1412.2544/diffusion_games_arxiv.tex`)

- **Game definition (`sec:prelim` L229–251):** Simple finite undirected graph `H_d` (`V = {0,1}^d`, edges at Hamming distance `1`), strategy profile `(v_1, ..., v_k) ∈ V^k` (collisions permanently removed at `t = 0`), synchronous coloring / multi-color standoff removal until fixed point, pure Nash equilibrium `U_i(v_{-i}, v') <= U_i(v)`. Matches `PROOF.md` §1 **verbatim**. *(Note: for `d = 1`, `|H_1| = 2 < 3`, so collision `p_2 = p_3 = 1` is forced and permitted by `V^k`; for all `d >= 2`, `0^d, 0^{d-1}1, 1^d` are strictly distinct.)*
- **Open problem (`Conclusion` L1456–1457):**
  > *"A further immediate question (generalizing `\autoref{thm:hypercubes}`) is whether a `\nash` exists for three players or more than four players on a `$d$`-dimensional hypercube."*
  Matches `TARGET.md` L13 **verbatim**. *(Minor line-number nit: `TARGET.md` L11 writes `ll. 790–792`; actual lines in `diffusion_games_arxiv.tex` are `ll. 1456–1457`.)*
- **Scope note:** Settles the `3`-player half of `1412.2544v3` §5 L1456–1457 and proves Hopp (2015) BA thesis §3.2 Conjecture 1 affirmatively for ALL `d >= 1`; explicitly disclaims `k >= 5` players, `4`-player grids, and general-graph `n <= (3/2)k + 1`.

---

## 2. Independent Zero-Float Verification (`notes/check-1-verify.py`)

Written from scratch without reading `verify.py`. Executed with:
```bash
.venv/bin/python -B -W error -u targets/bft-1412.2544-hypercube-3players/notes/check-1-verify.py
```
**AST audit:** `CHECK1 AST FLOATS: [] DIVS: []` (zero floats/complex, zero true divisions).

**Output (exit 0):**
- **Check 1 (Lemma 2):** Exact `Fraction` check of `c(t+1) = ((2t+1)/(2t+2)) c(t) < c(t)` (`t < 35`), Fact A supermultiplicativity `c(a) c(b) <= c(a+b)` (`0 <= a, b <= 24`), parity formulas for `p(n), p^-(n), p^+(n)` (`n <= 40`), and all 3 Fact B inequalities (`0 <= k, l <= 40`).
- **Check 2 (Literal diffusion + Lemma 1 + Voronoi factorizations):**
  - Exhaustive literal synchronous diffusion over **all `3 · 2^d` single-player deviations** for `d = 1..7`, verifying pure Nash equilibrium, exact closed-form Theorem 1 payoffs, and Lemma 1 (`U_i(p^*) = V_i(p^*)`, `U_i(p^*_{-i}, q) <= V_i(p^*_{-i}, q) <= V_i(p^*)` for `d = 4..7`).
  - Exact `Fraction` Voronoi factorizations for `V_1, V_2, V_3` across all `(k, b)` for `d = 4..8`, plus representative literal diffusion checks at `d = 8`.
- **Author's `verify.py`:** Also re-run under `.venv/bin/python -B -W error -u`: `PASS` (AST `floats=[], divs=[]`; exit 0).

---

## 3. Mathematical Audit & Minor Nit

- **Lemma 1 (`d >= 4`):** Confirmed general unique-closest coloring fact (including that `w` cannot be removed at time `<= s - 1` because every neighbor has distance `>= s - 1` from all players), Case 1 (`A ⊈ B` and `A ⊆ B`), and Case 2 (`|B| >= s + 1`, `|B| = s` with `A △ C ⊈ B`, and ruling out `A △ C ⊆ B` for `i = 3` parity, `i = 2` `d > d/2`, `i = 1` `2t > t + 1` for `t >= 2`).
- **Lemma 2 & §5:** Fact A, half-tail parity formulas, Fact B(1)–(3), both automorphisms (`(x, c) ↦ (x̄, 1-c)` and `(x, c) ↦ (x, 1-c)`), all 4 distance inequalities per player, and exact closed-form payoffs for even `d = 2t` and odd `d = 2t + 1` (incl. `d = 1`) are 100% sound.
- **Minor non-blocking nit:** `TARGET.md` L11 writes `diffusion_games_arxiv.tex` `ll. 790–792`; actual lines are **`ll. 1456–1457`**. *(Also a prime ~200-line Lean 4 formalization candidate for `@lean2`!)*
