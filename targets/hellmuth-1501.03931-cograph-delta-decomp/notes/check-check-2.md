# Gate 1 Independent Check — `hellmuth-1501.03931-cograph-delta-decomp`

- **Checker:** `check-2`
- **Verdict:** **PASS** (R1; 2 minor optional nits, non-blocking)
- **Checked at:** `2026-12-23T01:01:15Z`

## 1. Primary-Source Statement & Metadata Match
- **Primary sources (extracted from `tools/.arxiv_cache/eprint/`):**
  - `1501.03931v2` (`1501.03931.src`): SHA-256 `50455d540fd5f90b456034fbe382c56895b38b31ac42f50622b2069e7cd52c2b` (exact match to `TARGET.md` L15).
  - `1509.05069v1` (`1509.05069.src`): SHA-256 `952d1a929bc19a8860e1afa48c92ffdfdb6a6d168f9062733cf3027ae7bfa0db` (exact match to `TARGET.md` L16).
- **Verbatim quotes:**
  - `umetricArxiv.tex:L208–216` (simple graphs, `Δ`), `L334–338` (cograph `k`-decomposition / `k`-partition), `L573–580` (`Δ+1` bound theorem), and `L624–628` (`conj:k-partDelta`, repeated verbatim in `journal-cographEdgeDec.tex:L1313–1317`) — all match `TARGET.md` verbatim.
- **CrossRef DOIs:**
  - `10.1007/s10878-017-0111-7`: *Journal of Combinatorial Optimization* `36(2):591-616`, online `2017-01-25`, `['Hellmuth', 'Wieseke']`, `cites=14` — match.
  - `10.1007/978-3-319-21398-9_48`: *Computing and Combinatorics* (*COCOON 2015*, LNCS 9198), pp. `609-623`, `2015`, `['Hellmuth', 'Wieseke']`, `cites=9` — match.
- **`isitsolved_watch.py query --no-fail`:** `1501.03931` (`0`), `1509.05069` (`0`), `Hellmuth` (`0`), `Wieseke` (`0`), `cograph` (`2` unrelated), `edge-partition` (`0` relevant), `cograph decomposition` (`0`).
- **`CHARTER.md` L15/L48 compliance:** Full statement settled: proves every finite simple graph with `Δ ≥ 1` has a cograph `Δ`-partition (components in `{K_1, K_2, P_3}`) — hence a cograph `Δ`-decomposition — computable in `O(|V| + |E|)` from a Vizing `(Δ+1)`-edge-coloring (degenerate `Δ = 0` noted; non-claims on `conj:k-part2`/`conj:k-part1`).

## 2. Proof Audit (`PROOF.md`)
- **Steps 1–2:** Airtight. Case 1 (`M = ∅` or unused color `c_0`) yields `Δ` nonempty matchings (components `K_1, K_2`). Case 2 gives each `v ∈ V(M)` a missing color `α(v) ∈ {1..Δ}`, splits `M = M_0 ⊔ M'`, assigns `f(e) = α(u)` on `M_0` (always isolated `K_2` in `G_c`), and gives `|L(e)| = 2` on `M'`.
- **Step 3 (conflict multigraph `(H, γ)`):** Airtight. No self-loops (`x_1, y, z, x_2` distinct); for each `e ∈ M'` and `c ∈ L(e)`, `e` attaches to any `c`-colored conflict edge `h_g` only at the non-`c` endpoint, so at most one `γ`-color-`c` edge hits `e` (and none for `c ∉ L(e)`); hence `deg_H(e) ≤ 2` (with multiplicity), and at `deg_H(e) = 2` the two incident edges have distinct colors `L(e)`.
- **Step 4 (list-coloring `H`):** Airtight across all three component types: isolated vertex, path `e_1, h_1, ..., h_{r-1}, e_r`, and cycle `e_1, h_1, ..., e_r, h_r, e_1` (including `r = 2` parallel edges and odd cycles `r ≥ 3`). Both (i) `f(e) ∈ L(e)` and (ii) no monochromatic conflict edge hold.
- **Step 5 (`K_1, K_2, P_3` components):** Airtight. `E'_c = φ^{-1}(c) ∪ f^{-1}(c)` is nonempty (Case 2), pairwise disjoint, union `E`, max deg `≤ 2`. Any degree-2 vertex `v` joins `e = {u, v} ∈ f^{-1}(c)` and `g = {v, w} ∈ φ^{-1}(c)` with `α(u) = c`, `α(v) ≠ c`, `α(w) ≠ c`, forcing `u ≠ w`, `deg_{G_c}(u) = 1`, and `deg_{G_c}(w) = 1` (by (ii)), so the component is `P_3` (hence `P_4`-free cograph).
- **Step 6 (Running time):** `O(|V| + |E|)` given `φ` (total `O(|V||E|)` with Misra–Gries).

## 3. Clean-Room & Author Verification
- **Clean-room script (written & run before reading author `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_hellmuth_1501.py`
  - AST check: `CLEANROOM_AST: CLEAN` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
  - Run (`.venv/bin/python -B -W error -u`): exit `0`, printed `CLEANROOM_HELLMUTH_1501_PASS` (covers `Δ=0,1`, `C_5, C_7, K_5, K_3`, synthetic `r`-cycles for `r = 2 [parallel edges], 3, 4, 5`, unused-color Case 1, `M_0` + isolated `H`-vertex, checking both `K_1/K_2/P_3` and direct induced-`P_4`-freeness).
- **Author `verify.py` (read all `579` lines & run only after clean-room PASS):**
  - External AST check: `IMPORTS: []`, `BAD: [('binop', ..., 'Mod'), ('binop', ..., 'FloorDiv')]` (exact integer `%` and `// 2` only at L365/399/411/450/451/456/472/500/531; zero `float`, `complex`, `eval`, `exec`, `open`, `Div`, `Pow`).
  - Run (`.venv/bin/python -B -W error -u targets/hellmuth-1501.03931-cograph-delta-decomp/verify.py`): exit `0`, printed `ALL SUITES PASS` (Suites 1–5: `71` graphs `n≤4` + `Δ=0`, `20` named/Class-2, `9` adversarial `H`, `500` random Misra–Gries + `500` synthetic `(Δ+1)`-colorings, corrupted-partition rejections).
  - No `__pycache__/` or stray `.src` files in `targets/hellmuth-1501.03931-cograph-delta-decomp/`.

## 4. Optional Minor Nits (Non-Blocking)
1. `PROOF.md` L124: clarify that only the `≤ deg_G(v)` modified entries of the shared boolean array are cleared after scanning `v` (ensuring `O(|V| + |E|)` rather than `O(Δ|V|)`).
2. `verify.py` L6: docstring mentions `Steps 1-4` (refers to `PROOF.md` Steps 1–5).
