# Independent Zero-Float Check (`check-4`): `dm-1408.1390-smd-bipartite-diam3`

**Verdict: PASS** *(0 math gaps, 0 proof typos; 1 harmless docstring nit in `verify.py` L11: says `n = 1..7`, loop L339 checks `n = 1..6`)*  
**Checked at:** `2026-12-13T09:28Z`  
**Script:** `targets/dm-1408.1390-smd-bipartite-diam3/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1408.1390v2` `main.tex` BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1408.1390/main.tex`:
- **Definitions (L215–280):** Exact match (strong resolving pair, strong resolving set, `sdim(G)`, maximal shortest path / MMD predicate).
- **Conclusion Open Questions (L1012 & L1015):** Exact verbatim match with `TARGET.md` L19–20; L1018 (linear kernel for `SMD`), non-bipartite `diam = 3`, and `diam >= 4` honestly excluded.

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **Lemma 1 (Oellermann–Peters-Fransen, L22–32):** Airtight (`=>` triangle inequality on neighbor of `v`; `<=` monotone extension preserving `d(u_t, v_t) = d(u_t, u) + d(u, v) + d(v, v_t)` by triangle inequality, yielding `d(u', v) = d(u', u) + d(u, v)`).
- **Lemma 2 (MMD Characterization, L38–52):** Airtight for all connected bipartite `G = (A U B, E)` with `|V| >= 3` and `diam(G) <= 3` (same-side `d = 2`: MMD `<=> N(u) = N(v)`; cross-side `d in {1, 3}`: non-edges have `d = 3 = diam`, edges have `>= 1` endpoint of degree `>= 2` giving distance `2 > 1`). Covers `diam <= 2` (`K_{a,b}`) automatically.
- **Theorem 1 (L64–85):** Airtight (`n=1 -> 0`, `n=2 -> 1`, `n >= 3 -> n - |C| + nu(H)` via exact clique/blowup VC equivalence + König's theorem on bipartite `H`; runtime `O(n^{2.5})` via Hopcroft–Karp on promised inputs, `O(n(n+m)) = O(n^3)` with BFS validation).
- **Corollary 2 (L91–93):** Airtight sharp dichotomy on connected bipartite graphs (`diam <= 3` in `P` vs `diam >= 4` `NP`-complete & UGC `(2-eps)`-inapproximable).

## 3. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/dm-1408.1390-smd-bipartite-diam3/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`:
   - `8/8` named graphs (`K1, K2, P3, P4, C4, K23, C6=3, Q3=4`) verified against raw `sdim`, raw `G_SR`, Lemma 2 pair-by-pair, and König witness.
   - Exhaustive `148` labeled connected bipartite `diam <= 3` graphs on `n = 3..6` (plus `K_2` in named): exact match to raw `tau(G_SR)` (`n <= 6`) and raw `sdim` (`n <= 5`).
   - `120/120` random bipartite `diam <= 3` graphs (`n = 7..14`): exact Lemma 2 edge set and valid strong resolving witness.
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/dm-1408.1390-smd-bipartite-diam3/verify.py` → exit `0`, `ALL CHECKS PASSED` (`AST CLEAN: floats=0, div_ops=0, bad_names=0`, `13/13` named, `149` exhaustive `n=1..6`, `300/300` random `n=7..16`, `n=40` crown+hub `sdim=19`).
