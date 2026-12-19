# Independent Zero-Float Check (`check-4`): `gops-1605.00532-mincca-simple-tcw`

**Verdict: PASS** *(0 gaps, 0 typos)*  
**Checked at:** `2026-12-13T07:28Z`  
**Script:** `targets/gops-1605.00532-mincca-simple-tcw/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1605.00532v1` TeX sources BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1605.00532/`:
- **Open problem (`conclusion.tex` L3):** Character-for-character verbatim match with `TARGET.md` L18 and `PROOF.md` L5.
- **Definitions (`preliminaries.tex` L23–30, L65–79):** Exact match (`MinCCA` on undirected edge-colored graphs with symmetric `cc : X^2 -> N_0`, `cc(x, x) = 0`, `prev(e) = e` for edges incident to `r`, `cc(T, r) = sum cc(prev(e), e)`; triangle inequality is NOT required by the problem statement or by `W1Hardness-tcw.tex` L18; distinct color per edge and `{0, 1}` costs match `W1Hardness-tcw.tex` L18 verbatim; `tcw(H)` matches both `preliminaries.tex` L25 and the 3-center convention).

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **§1 Construction (L26–52):** Airtight, including edge cases `k = 0`, empty `V_i` (trivial NO `r-u-v` path with `cc=1`), and `k = 1` (`Z = empty`, families `(2)-(4)` empty). `cc` is symmetric, `{0,1}`-valued, `cc(e, e) = 0`, polynomial size `|V(H)| <= k + 1 + n + C(n, 2)`.
- **Claim 1 (L58–61):** Airtight. Bipartite (`S` vs `W U Z`), zero self-loops, every vertex in `W U Z` has degree 2 with two distinct neighbors in `S`, zero parallel edges (simple), `|E| = 2(|W| + |Z|) < 2|V|`, so average degree `< 4`.
- **Claim 2 (L63–72):** Airtight. Connected (since all `V_i` nonempty), star tree-cut decomposition (`X_{t_0} = S`, leaves `{u}` for `u in W U Z`) has `adh(t_0) = 0`, `tor(t_0) = |S| = k + 1` (all `y_u` have degree 2 with 2 distinct neighbors in `S` -> suppressed), and for each leaf `t_u`, `adh(t_u) = 2 <= k + 1` and `tor(t_u) <= 2 <= k + 1` (1 under 3-center). Hence `tcw(H) <= k + 1` (linear improvement over `C(k, 2) + 1`), and ETH lower bound follows directly.
- **Claim 3 (L78–123):** Airtight.
  - Completeness (`<=`): spanning tree attaches `w_{i, v}` (`v != v_i`) to `s_{i-1}` and `z_{i,j,a,b}` to `s_i` (`v_i != a`) or `s_j` (`v_j != b`); all 5 edge types checked to give cost `0` (including `ell_{1, v}` at `r = s_0` and `ell_{i, v}` for `v != v_i` via family `(2)`).
  - Soundness (`=>`): Step 1 forces `deg_T(z) = 1` for all `z in Z` (else cost `1` at `z != r`). Step 2 uses the `L_i | R_i` separator `s_i` in `H^* = H - Z` to force a unique parent edge `e_i^* = r_{i, v_i}` at every `s_i` (`1 <= i <= k`). Step 3 verifies no pair `(v_i, v_j)` can be a non-edge (neither `{r_{i, v_i}, f^{(1)}_{i,j,v_i,v_j}}` nor `{r_{j, v_j}, f^{(2)}_{i,j,v_i,v_j}}` lies in families `(1)-(4)`).

## 3. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/gops-1605.00532-mincca-simple-tcw/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`:
   - `k = 1` brute force (`|V_1| = 1, 2, 3`).
   - `k = 2` exhaustive `16/16` bipartite graphs on `(2, 2)` via raw `C(|E|, n-1)` spanning-tree brute force.
   - `k = 3` exact generic parent-edge DFS on `61` instances incl. `C_6` (`YES=13, NO=47` plus `C_6 + edge`).
   - `k = 4` planted YES + hard `C_6`-obstruction NO (`tcw <= 5`), and `k = 5` planted YES + `K_5 - e` NO (`tcw <= 6`).
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/gops-1605.00532-mincca-simple-tcw/verify.py` → exit `0`, `PASS: k=1 (2 checks), k=2 raw brute-force (15 YES, 1 NO = 16/16), k=3 exact unpruned DFS (137 YES, 49 NO), k=4 near-miss NO + k=4,5 planted YES & tcw<=k+1.`
