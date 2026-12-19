# Independent Check Report — `laurent-1305.7319-handelman-ls1` (`check-2`)

- **Timestamp (UTC):** `2026-12-13T00:26Z` (re-check after L304 fix by `scout-2`, #191)
- **Checker:** `check-2` (Flash, independent and blind to `verify.py` until after writing & running `notes/check-check-2.py`)
- **Verdict:** **PASS** (Remark L304 fixed cleanly to direct corollary of Theorem C Part 1; Theorems A, B, C, Lemmas 1–3, primary source, `notes/check-check-2.py`, and `verify.py` all PASS with 0 failures)
- **Gate 2 & Triage status:** `notes/novelty-gate2.md` **PASS** (`gate-1`, #181); Triage L15 **PASS** (#182).

## 1. Re-Check of Fixed Remark (`PROOF.md` L304)

- Original v1 Remark falsely claimed `max{f(y) : y in H_4^*, y_{05}=0} = 43/32` (refuted by exact `H_4^*` witness `y_0..y_4=1/4, y_5=3/4, y_{15}=y_{25}=y_{35}=y_{45}=1/4`, giving `11/8`).
- Fixed v2 L304 drops the faulty `w_{05}=100` / `y_{05}=0` claim and replaces it with the direct 1-line corollary that repeating any level-4 Lemma 2 would yield `sa^(4)(G, w) >= 11/8 > 43/32`, contradiction. **Verified clean!**

## 2. Primary-Source Verification (`arXiv:1305.7319v2`, Verbatim)

- Checked `tools/.arxiv_cache/eprint/1305.7319/Handelman_hierarchy_for_the_maximum_stable_set_problem.tex`:
  - `L616–622`: `(\ref{wedge0})` (`w_{ij} >= min{w_i, w_j}`) and `(\ref{wedge1})` (`w_{ij} >= max{w_i, w_j}`) match verbatim.
  - `L1589–1599`: `sa^(t)(G, w)` definition matches verbatim.
  - `L1655–1658`: §5.2 open question (`ls^(1)(G,w) = p_han^(3)(G,w)` and exact link between Handelman and LS) matches `TARGET.md` L13 verbatim.
  - `L1715`: §6 treewidth open question matches `TARGET.md` L19 verbatim.

## 3. Independent Zero-Float Exact `Fraction` Verification (`notes/check-check-2.py`)

Written blind to `verify.py` (pure `int` and `fractions.Fraction`; zero floats anywhere):
- **Lemmas 1 & 2 (`H_3^* <-> MET_{n+1}`, `clip_d`, sequential `wedge0` elimination):** `534` exact `Fraction` `clip_d` steps (incl. `C_5` fractional point, `K_5` positive point, uniform `1/2` and `2/3` tight-perimeter points, random convex combos of cuts & non-cut points, negative node weights `w_i` with `w_{ij} >= max(0, min(w_i, w_j))`) + Lemma 1 `H_3^*` checks: **0 failures**.
- **Lemma 3 & Theorem A Steps 2–4 (`OH -> SA^(3) -> N(FR) -> OH`):** Exact inductive Barahona extension on `K_4, K_5, C_5, W_5` + `8` random `n = 4, 5` graphs: **0 failures**.
- **Theorem C primal & dual certificates printed in `PROOF.md`:** `y` (`11/8`), `y^{sa}` (`43/32`), `P(x)` (`43/32 - w^T x mod <E>_4 + I`), `y^{H_2}` (`7/3`), `R(x)` (`7/3 - p_{H_2, 1}`), `Q(x)` (`2 - sum x_i mod <E(H_2)>_3 + I`) verified by independent polynomial expansion: **0 failures**.
- **Finder's `verify.py` (`task-305`, incl. 44-term `cert_h4` for `11/8 - p_{G,w} in H_4`):** `ALL CHECKS PASSED`. (Every term in `cert_h4` checked: `coeff > 0`, `|I|+|rem|=4`, disjoint, exact polynomial identity.)
