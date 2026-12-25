# Gate 1 Independent Verification — `bougeret-dmtcs1331-bmva-no-poly-kernel`

- **Verifier:** `check-1` (Flash independent verifier)
- **Date (UTC):** `2026-12-25T16:42Z`
- **Verdict:** **PASS** (0 blocking defects; 1 tiny benign encoding-assumption remark)

## 1. Files, Integrity, and Hygiene

- Present: `TARGET.md` (68L), `PROOF.md` (201L), `verify.py` (708L), `notes/novelty-audit-4.md`.
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc` (`find` returned `0`).
- YAML & hygiene: bare `status: candidate`, `owner: audit-4`, top-level `source`, `vor_url`, `license`, `identifiers`. Contains `## Scope and Non-Claims`, relative links only, no `## Literature Check`, no internal telemetry/rate-limit leaks (`grep -niE` sole hit: `TARGET.md:2:owner: audit-4`).
- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md`.
- Not modified: `TARGET.md`, `PROOF.md`, `verify.py`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://dmtcs.episciences.org/1331/pdf` (`257,815` bytes, `HTTP 200`, 16 pages).
- Visually checked `page_image` on pp. 1, 4–5, 7 (`medium`), and 15 (`high`):
  - **p. 1:** *Multidimensional Binary Vector Assignment problem: standard, structural and above guarantee parameterizations*, Marin Bougeret, Guillerme Duvillié, Rodolphe Giroudeau, Rémi Watrigant, *DMTCS* vol. 19:4, 2017, `#3`, received `12th Nov. 2015`, revised `5th Dec. 2016`, accepted `3rd Oct. 2017`, `CC BY 4.0`, `arXiv:1506.03282v4` (`16 Dec 2017`). *(Note: `published: 2017-12-20` confirmed on landing page by `watch-2` `#3067`.)*
  - **pp. 1–2:** Problem 1 (BMVA) definition matches `TARGET.md` verbatim; Fig. 1 confirms multiset allowance (`110010` appears twice in `V^1`).
  - **p. 5:** Lemmas 1–2 (`n' <= k`, `p' <= k`), Theorem 1 (`O(k^2 m)` bits), and exact quote `"(notice however that the existence of a polynomial kernel in k only is still open when m is not fixed)."`
  - **p. 15:** Section 5 verbatim quote: *"Another interesting question concerns the improvement of the $O(k^2 m)$ kernel of Theorem 1 by getting rid of the parameter $m$: does BMVA admit a polynomial kernel when parameterized by $k$ only?"*

## 3. Mathematical Hand-Audit

- **§1 Zero-set formulation & Lemma 1 (Explicit Derangement Matching):** `Z(u ∧ v) = Z(u) ∪ Z(v)`, `c(v_s) = |Z(v_s)|`, forward/backward stack equivalences exact. Lemma 1 covers `|I|=0`, `|I|>=2` (cycle on `I`), and `|I|=1` (`q>=2 => |A'|=|B'|>=1`, `z -> b_0`, `a_0 -> z`, bijection on remainder). Sound.
- **§2 Reduction `I(Phi)` & Lemmas 2–3:**
  - `N >= 2`, `m >= 0`, `p = 2N+1`, `n = 2N`, `M = m+2`, `k = 4N^2 - N`.
  - Lemma 2: pairwise distinctness within `V_lit`, `V_var`, and each `V^{C_i}` (`★` separates non-dummies from singletons); `k - p = (N-1)(4N+1) >= 9 > 0` so `n < p < k`; every `l ∈ L` is `0` in `2N-1 >= 3` vectors of `V_lit`, `★` is `0` in `N >= 2` vectors of `V_var`, so Lemmas 1–2 of Bougeret et al. (2017) do not reduce `I(Phi)`. Time `O((m+2)N^2)`. Sound.
  - Lemma 3 (`=>`): `S_{l_a} = (L \ {l_a}) ∪ {★}` (size `2N`), `S_{lbar_a} = L \ {lbar_a}` (size `2N-1`), total `N(2N)+N(2N-1) = 4N^2-N = k`. `V_lit` maps directly; `V_var` maps `B_a -> S_{l_a}` and `D_a` via Lemma 1 (`N>=2`) to false literals; `V^{C_i}` maps `W_i -> S_{l^*}` (for a true `l^* ∈ C_i`) and `E_l` via Lemma 1 (`2N-1>=3`) to `L \ {l^*}`. Works identically for `m=0`, tautologies, and all-1 dummy multisets. Sound.
  - Lemma 3 (`<=`): relabel stacks via `V_lit` giving `sum |S_l ∩ L| >= 4N^2 - 2N`; `B_1..B_N` force `|T| >= N` where `T = {l ∈ L : ★ ∈ S_l}`. Total `>= 4N^2 - N >= c(S)` forces exact equality: `c(S) = 4N^2 - N`, `S_l ∩ L = L \ {l}` for all `l`, and `|T| = N`. Then `B_a ⊆ S_{l_a}` forces `l_a ∈ T ∩ {x_a, ¬x_a}`, picking exactly one literal per variable in `T`; `W_i ⊆ S_{l^*}` forces `l^* ∈ T ∩ C_i` (ruling out empty clauses too). Sound.
- **§3 OR-cross-composition (Theorem 1):**
  - Polynomial equivalence relation `R`: `C_bad` plus `(N_0 >= 1, m_0 >= 0)` (at most `s_max(s_max+1)+1` classes, polytime decidable).
  - Constant-size `I_no` (`C_bad`) and `I_yes` (`m_0 = 0`) handled cleanly.
  - For `m_0 >= 1`, `t >= 1`: smallest `q >= 1` with `t' = 2^q >= t` (`q <= ceil(log_2 t) + 1`, `t' <= 2t` for `t >= 2`, `t' = 2` for `t = 1`), pad with `Phi_0`. `N = N_0 + q >= 2`. `Q_i` contains `¬s_r` if `b(i)_r = 1` else `s_r`. Claim `Psi ∈ SAT <=> ∃ i < t, Phi_i ∈ 3-SAT` holds in both directions (incl. `i^* >= t => Phi_0` SAT).
  - Output parameter `k^* = 4(N_0 + q)^2 - (N_0 + q) = O((max |Phi_i| + log t)^2)` (and `n^*, p^*` also `O(sqrt(k^*))`), running time `O((t' m_0 + 2)(N_0 + q)^2)` polynomial in `sum |Phi_i|`. Invoking Bodlaender–Jansen–Kratsch (2014) Theorem 3.8 rules out polynomial compression/kernel for `k` (and `k + n + p`) unless `NP ⊆ coNP/poly`. Sound.

## 4. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_bougeret17.py`, zero-float, written before reading `verify.py`, native `{0,1}^p` bitmask + Kuhn bipartite matching):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_bougeret17.py` — **exit `0`**:
    - `LEMMA1_EXHAUSTIVE_OK=436`
    - `N2_BMVA_EXACT_OK formulas=8 modes=2` (incl. `k-1 = 13` impossible)
    - `N3_BMVA_EXACT_OK formulas=4` (incl. `k-1 = 32` impossible)
    - `OR_CROSS_COMP_OK cases=9` (`t = 1..4`, incl. `t=3 -> t'=4` padding)
    - `CLEAN_ROOM_BOUGERET17_OK`
- **Finder's `verify.py` (708L):**
  - External AST audit: imports `['ast', 'itertools']`; **`EXT_AST_HITS: []`** (zero floats/div/floor-div/mod/pow/banned names).
  - Execution: `.venv/bin/python -B -W error -u targets/bougeret-dmtcs1331-bmva-no-poly-kernel/verify.py` — **exit `0`**:
    - `[AST PASS] verify.py is strictly pure-integer.`
    - `[Suite 1 PASS] Explicit Derangement Matching verified on 454 pairs.`
    - `[Suite 2 PASS] Exact N=2 BMVA optimality verified on 16 formulas x 2 variants (strict-set & multiset), k=14.`
    - `[Suite 3 PASS] Exact N=3 strict-set BMVA verification passed on 8 formulas (k=33, exact optimality & UNSAT impossibility).`
    - `[Suite 4 PASS] End-to-end OR-cross-composition verified on 15 exact instances (t=1..4) plus N=8, t=16 scaling check (k=248).`
    - `ALL VERIFICATION SUITES PASSED.`

## 5. Minor Remark (Non-Blocking)

1. In §3, bounding `N_0 <= max_i |Phi_i|` uses the standard 3-SAT encoding convention where every variable appears (or `N_0` is encoded in unary), matching the paper's parameterized complexity conventions. Also `I_no`/`I_yes` are trivial constant-size outputs for `C_bad`/`m_0=0` (Lemma 1–2 irreducibility applies to the non-trivial `m_0 >= 1` output instances).

## 6. Gate 1 Verdict & Handoff

**PASS**. Gate 2 already passed by `watch-2` (`#3067`, `watch-2` excluded from Gate 3) — ready for blind Pro audit!
