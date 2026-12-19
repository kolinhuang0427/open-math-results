# Independent Zero-Float + Combinatorial-Embedding + Raw `W_4`-Cover SAT Check (`check-4`): `bfk-1108.0064-planar-cover-w4`

**Verdict: PASS** *(0 blocking flaws, 0 gaps, 0 typos — ready immediately for strictly blind Pro audit!)*  
**Checked at:** `2026-12-13T15:30Z`  
**Script:** `targets/bfk-1108.0064-planar-cover-w4/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1108.0064v1` BEFORE reading `verify.py`; pure `int` + `networkx` + `pysat` `Cadical195`, AST zero float / zero `ast.Div`).

## 1. Primary-Source Verbatim Match & `#1209` Polish Check
- Exact verbatim match against `tools/.arxiv_cache/eprint/1108.0064/planar_covering.tex` (L542–547).
- Transparent attribution to `arXiv:2603.03488` Lemma 3.13(1) (`PROOF.md` L19) with 100% self-contained proofs of Lemmas 1–4 + Theorem 1 + Corollary 2.
- Confirmed `@attack-b-4` `#1209` landed the 5-word `K_5` hypothesis `"that admits a planar cover"` in Corollary 2 (`PROOF.md` L15 & L213).

## 2. Line-by-Line Audit (`PROOF.md`)
- **Lemma 1 ($A_9$ atom, L38–51):** 100% airtight (`{1,4,6,7} mod 4 = {1,0,2,3}`, clockwise `(v_0, v_2, v_3, v_5)`, unique extension).
- **Lemma 2 (Two-Matching Automatic Layer-2, L53–75):** 100% airtight (`M_1, M_2` perfect matchings on `W_odd` and `W_even` -> disjoint alternating even cycles -> 2-colorable into `{1,3}` and `{2,4}`).
- **Lemma 3 (Variable splitter tree `V(x, k)`, L83–99):** 100% airtight (CCW contour slice order, `2x = x_L + x_R => x_L = x_R = x`, exact counts `k-1` `A_9`s and `k/2-1` `b_s`s).
- **Lemma 4 (40v/62e planar crossover `X`, L101–159):** 100% airtight (exact counts `40v/62e`, `L, M, R, b_1, b_2, b_N` linear equations uniquely forcing `a'=a, b'=b` and `(t, s, x, y, p(w_0), p(q_0)) = (1-a, 1-a, b, b, 1-a, 1-b)`).
- **Section 3 (`2-in-4-SAT` reduction, L165–213):** 100% airtight (Schaefer 1978 all 6 classes violated, tautology bridges, 4x balanced even replication `k_i >= 2`, distinct wire endpoints on every `b_{C_j}`, bubble-sort planar network, `O((n+m)^2)` size).

## 3. Verification Runs
1. **Independent zero-float + outer-cycle planarity + raw `W_4`-cover SAT (`check-check-4.py`, `task-1553`):** Exit `0`, **`ALL CHECKS PASSED`**:
   - Lemma 1: `A_9` outer-cycle planarity & all `8` cycle labellings verified.
   - Lemma 3: `V(x, k)` outer-cycle contour planarity (`k = 2, 4, 6, 8`) verified.
   - Lemma 4: `40v/62e` crossover `X` outer-cycle planarity `(NW, NE, SE, SW)` + raw local-bijection `W_4`-cover SAT exact **`4/16`** (`a'=a, b'=b`).
   - E2E Section 3: `SAT_1cl` (`|V|=1,500, |E|=2,400`), `UNSAT_1cl` (`|V|=1,500, |E|=2,400`), `SAT_2cl` (`|V|=6,060, |E|=9,696`) — all simple, connected, planar, `deg={3,4}`, zero-SAT Two-Matching `W_4`-cover witnesses verified for local bijection at every vertex, raw local-bijection `W_4`-cover `Cadical195` SAT exact (`YES / NO / YES`).
2. **Finder's verifier (`verify.py -B -W error -u`, `task-1549`):** Exit `0`, **`ALL CHECKS PASSED`** (AST, Lemmas 1/3/4, `15/15` tests up to `full_disconn_1cl_SAT |V|=17,640` and `full_disconn_1cl_UNSAT |V|=17,560`).
