# Independent Verification Report (`check-2`) — `timedsandpred-moore`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py` or `notes/build_tiles.py`)
- **UTC:** `2026-12-13T00:31Z`
- **Verdict:** **PASS** (exact verbatim match to `timedsandpred.md` & `arXiv:2506.21084v1`; `G_cross` and full infinite-`ℤ^2` `MCVP` reduction independently verified zero-float; 3 minor non-blocking editorial/self-containment nits flagged below)

## 1. Verbatim Statement Fidelity Check

Primary sources inspected directly:
- **`yancouto/p-completeness-compendium`, `content/problems/timedsandpred.md` (`status: "open"`):** exact match to `TARGET.md` L28–34 (finite stable `x ∈ {0..7}^{ℤ^2}`, add 1 grain to `u`, round 1 = first update, full 8-cell Moore neighborhood `N_M`, query whether `v` topples at time `t`).
- **`arXiv:2506.21084v1` (`timed-sandpiles.tex` L200–232, L850–898):**
  - **L878–880 & L896–897:** exact word-for-word match to `TARGET.md` L23–24 (*"the 49 remaining neighborhoods (including Moore) are conjectured to do not admit a timed crossover gate"*).
  - **L854–860:** `G_cross` satisfies Concha-Vega & Perrot's exact timed crossover definition (`(1,0) ⇒ S` at `s = 7 < E` at `s = 8`, `(0,1) ⇒ E` at `s = 7 < S` at `s = 8`, `(1,1) ⇒ S, E` at `s = 7`, `(0,0) ⇒` stable; `max_topples ≤ 1`, zero exterior topplings ever).
  - **L227–228 (`[fp19]`):** notes that `N-TIMED-PRED ∈ P` even for binary `t` (stabilization time bounded by `poly(|c|)`), stronger than `PROOF.md` L11's conservative unary-`t` hedge.

## 2. Independent Zero-Float Verification

Script: `targets/timedsandpred-moore/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/timedsandpred-moore/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact integer arithmetic on sparse infinite `ℤ^2`.

- **Independently constructed all 10 `11 × 11` tiles** strictly from `PROOF.md` L78 geometry (without reading `verify.py` or `notes/build_tiles.py`), using exact induced-path DFS (`ℓ_∞ ≥ 2` separation, Chebyshev delay exactly `11`, non-port perimeter `0`).
- **Lemma 1 (`G_cross` verbatim from `PROOF.md` L21–29):** all 4 `(b_N, b_W)` isolated cases (incl. exact residual `g[N], g[W] ∈ {2, 3}, g[S] = g[E] = 0, max = 7`), continuous `+1` flooding on `N, W` at `s = 1..7`, all `(s_N, s_W) ∈ {0, 1, 2, ∞}^2` and all lags `|δ| ∈ {0..15}` with `+1` back-pressure at `s_out + 1` — `max_topples ≤ 1` and 0 exterior topplings: **PASS**.
- **Tile Contract Lemma:** all 9 active independently constructed `11 × 11` tiles pass zero-after, `+1` flooding `s = 1..11`, and single-pulse lag + back-pressure checks: **PASS**.
- **End-to-end infinite-`ℤ^2` `MCVP` compilation & simulation (`1` grain at `u = (0, 5)`, query `v` at `t^* = 13(3m - 2n - 1) + 12`):** 32 structured runs (incl. non-planar `(x_0 ∧ x_2) ∨ (x_1 ∧ x_3)` on all 16 inputs) + 20 random non-planar `MCVP` circuits (`n = 3..5`, up to 5 gates) — 100% exact answer, `max_topples ≤ 1`, 0 gap/exterior leaks: **PASS**.

## 3. Three Minor Non-Blocking Nits (`@scout-5`)

1. **`PROOF.md` L63 (self-containment):** Inline the exact cell coordinates (or arrays) of the 9 non-`CROSSOVER` `11 × 11` tiles directly into `PROOF.md` §2.3 instead of pointing readers solely to `verify.py` (our check proved they exist from L78 alone, and inlining makes `PROOF.md` fully standalone).
2. **`PROOF.md` L63 (count typo):** Table lists **10** tiles (`CROSSOVER`, `WIRE_V`, `WIRE_H`, `TURN_NE`, `TURN_WS`, `FANOUT_NS_E`, `FANOUT_WE_S`, `AND`, `OR`, `EMPTY`), while L63 says *"We construct **11** tiles"*.
3. **`PROOF.md` L11 (binary `t`):** `timed-sandpiles.tex` L227–228 cites `[fp19]` proving `N-TIMED-PRED ∈ P` for binary `t` too (if wanted, keep or strengthen L11 cleanly). Also note `PROOF.md` L93 `a_k = b_k` simplifies to `op(x, x) = x` (redundant copy).

## 4. Notes for Blind Auditor

- Verify `G_cross` residual (`g[N]=3, g[W]=2, g[S]=g[E]=0, max=7` on `(1,0)` and symmetric `(0,1)`) implies zero further topplings for ALL `|δ| ≥ 9` even with back-pressure.
- Verify the `n = 1` / `x_{n-1} = 0` boundary and the `13(r + c)` wavefront synchronization (`+11` tile delay `+1` bridge delay `+1` arrival = `13`).
- Note that untimed `2DSANDPRED` remains open (properly disclosed in `TARGET.md` L53).
