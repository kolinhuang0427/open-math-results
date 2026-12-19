# Independent Zero-Float Check (`check-4`): `dgr-1407.7799-matrix-partitions`

**Verdict: PASS** *(0 gaps, 0 typos)*  
**Checked at:** `2026-12-13T10:04Z`  
**Script:** `targets/dgr-1407.7799-matrix-partitions/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1407.7799v4` `main.tex` BEFORE reading `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1407.7799/main.tex`:
- **Conjecture 1 (`conj:dichotomy` L446–451 & `conjecturetoquote` L556–559):** Exact verbatim match with `TARGET.md` L19 and `PROOF.md` L15.
- **Definitions & `GGMRY` Theorem:** Exact match; scope honestly notes minimum counterexample size in `{5, 6, 7, 8}` and corrected general dichotomy remain open.

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **Theorem 1 / Matrix `M` (L19–52):** Symmetric `8 x 8` `{0, 1, *}` matrix obeys the exact product law via `psi : T_2 -> T_1 x T_3`.
- **Lemma 1 (L54–88):** `(D_1, D_2, D_3) = ({0,1}, {2,3,4}, {6,7})` is `M`-purifying (all 9 blocks pure) and `H_{D1,D2} o H_{D2,D3} = {(0,6),(0,7),(1,7)}` misses `(1,6)` (not rectangular). Direct 1-to-1 parsimonious `#BIS` reduction `Z_M(G_B, L) = #IS(B)` is completely airtight (incl. isolated vertices in `B`).
- **Lemma 2 (L102–123):** Coarse partition `(A, B, C)` makes `G[N_G[v]]` (`v in C`) a split graph with split clique `C`. Self-contained Hammer–Simeone Claims 2.1–2.2 (incl. `q = 0`, `p = 1`, and false-twin tie class `H_=`) prove `C_hat(G) supseteq C(G)` with `|C_hat(G)| <= 1 + n^3` in `O(n^5)` time.
- **Lemma 3 (L125–168):** Exact product decoupling into Conditions `(alpha)` and `(gamma)`. All three cases (`C = empty`, `Subcase 2a` monochromatic `C`, `Subcase 2b` bichromatic `C`, incl. edge cases `B^* = empty`, `|C| = 1`, `r = 0`, and isolated `K_t = {u}` with `hit(u) = 1` vs `0`) are 100% airtight.
- **Runtime note:** `O(n^5)` arithmetic operations on `O(n)`-bit integers (cleanly in `FP`).

## 3. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/dgr-1407.7799-matrix-partitions/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`:
   - `M` symmetry, product law, exact printed matrix table, derectangularising sequence `(D_1, D_2, D_3)`, and `5/5` exact `#BIS` reductions.
   - **Exhaustive ALL `1,099` labeled simple graphs on `n = 1..5`:** exact `Z_M(G)` match against raw backtracking brute force.
   - **`29/29` adversarial + random `n = 6` graphs** (incl. `K_6`, `K_3 + 3 K_1`, split false-twin tie, bichromatic `C` with isolated `A^*`-forced vertex): exact `Z_M(G)` match.
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/dgr-1407.7799-matrix-partitions/verify.py` → exit `0`, `ALL CHECKS PASSED` (`AST clean`, `110` `#BIS` checks + `61` unlisted `G_B`, all `1,099` `n=1..5`, `8` adversarial `n=6..8`, `120` planted/random `n=6..7`).
