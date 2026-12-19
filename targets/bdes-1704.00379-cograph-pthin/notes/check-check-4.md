# Independent Zero-Float + Raw PySAT Check (`check-4`): `bdes-1704.00379-cograph-pthin`

**Verdict: PASS** *(0 blocking flaws, 0 gaps, 0 typos — ready immediately for strictly blind Pro audit!)*  
**Checked at:** `2026-12-13T16:04Z`  
**Script:** `targets/bdes-1704.00379-cograph-pthin/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:2611.23576v1` BEFORE reading `verify.py`; pure `int` + `pysat` `Cadical195`, AST zero float / zero `ast.Div`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/2611.23576v1.src` (`main.tex`):
- `open:pthin-tp` (`L1534–1536`) and `open:cographs` (`L1553–1555`) match verbatim (Abstract `L134` also confirms).
- Honest scope exclusions: interval graphs, trees, forbidden induced subgraphs for `k >= 3` (`open:forbidden-k`), and general-graph proper `k`-thin recognition (`morc07-2thin-recognition`).

## 2. Line-by-Line Audit (`PROOF.md`)
- **§1 (Observation 1, canonical states, preorder `preceq_red`, `rho`, eq. (1)):** 100% airtight (universal absorption, disjoint `(R, L) -> S` merge, exact `t' = (t - u) - m + delta(p)`).
- **§2 (Lemma 1 exact join propagation & Lemma 2 soundness + `(IH1)`/`(IH2)`):** 100% airtight (cancellation eqs. (2)–(5), all `(delta(p_1), delta(p_2)) in {0, 1}^2` cases, Cases A & B1–B2 for `(IH2)`).
- **§3 (Lemma 3 `Disj` soundness & Lemma 4 all-`k` `d = 0` wrapping elimination):** 100% airtight (`A_q join B` with `B subseteq P \ C_{c_0}`, `D_b cap C_{c_0} = empty`, Case B1 `c^* -> c_0` relabeling verifying `C_{c^*} cap D_j = empty` for middle `D_j` and `C_{c^*} cap D_a != empty` when `c^* in S_A`, Case B2 `X(D_j) <= |X_A| <= (t_A - m_A) - d_A - 1` + `d_A = 0` / `d_A >= 1` bounds via eq. (6)).
- **§4 (`Claim` strong induction, `O(n^2)` runtime & top-3 `C_R u C_X`):** 100% airtight (`sum n_1 n_2 <= C(n, 2) = O(n^2)`, `|C_R u C_X| <= 6` exactness including `p = 2`).

## 3. Verification Runs
1. **Independent zero-float + raw PySAT (`check-check-4.py`, `task-1617`):** Exit `0`, **`ALL CHECKS PASSED`**:
   - **Exhaustive `n <= 6`:** `107/107` ALL non-isomorphic cographs — exact `pthin(G)` AND exact `R[1..n]` vs raw `Cadical195` (`0` mismatches, post-solve `O(n^3)` strong-consistency check on every SAT model).
   - **Random `n = 7, 8`:** `40/40` cographs — exact `pthin(G)` vs raw `Cadical195` (`0` mismatches).
2. **Finder's verifier (`verify.py -B -W error -u`, `task-1606`):** Exit `0`, **`ALL CHECKS PASSED`** (AST zero float/complex/`ast.Div`; Stage 2 `56,423` pairings; Stage 3A/4A `287/287` ALL `n<=7` cographs + witnesses; Stage 3B/4B `25/25` canonical/high-`pthin` up to `M_2 join M_2 = 6, M_4 = 7`; Stage 3C/4C `200/200` random & wrapping-adversarial `n=8..12`).
