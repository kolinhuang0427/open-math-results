# Independent Zero-Float + Raw PySAT Check (`check-4`): `cem-1308.1068-matching-dlhom`

**Verdict: PASS** *(0 blocking flaws, 0 gaps — 2 tiny non-blocking polish notes below; ready for blind Pro audit!)*  
**Checked at:** `2026-12-13T14:15Z`  
**Script:** `targets/cem-1308.1068-matching-dlhom/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1308.1068` BEFORE reading `verify.py`; pure `int` + `pysat` `Cadical195` + `CardEnc` Totalizer, AST zero float / zero `ast.Div`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1308.1068/conclusions.tex` (L7 & L11–12): exact verbatim match to Open Problem 3 (`List nK_2-Coloring Deletion` parameterized solely by deletion-set size `K`). Honest scope disclosures exclude Open Problems 1 (`STOC 2022`), 2, and 4, `W[1]`-membership, and tightening `ETH` from `o(sqrt(K))` to `o(K)`.

## 2. Line-by-Line Audit (`PROOF.md`)
- **Lemma 1 (Component Characterization, L72–74):** 100% airtight (`G` bipartite, bipartition-respecting lists, `H = n K_2` forces constant color `c` per component).
- **Lemma 2 (Soundness, L76–104):** 100% airtight (`K = 4 C(k,2)` disjoint path interiors, `|U_t^A| = |P_{r,s}^A| = K + 1` forces `|S cap I_int(Pi)| = 1` and `S` disjoint from all bicliques, forward `Q` forces `proj_t(x,y) <= v_t` for all `q in {w_b, z_b}` incl. `b = 1, N, N+1`, reverse `\tilde{Q}` forces `v_t <= proj_t(x,y)` symmetrically).
- **Lemma 3 (Completeness, L106–125):** 100% airtight (`S = {w_{v_t^*}, \tilde{w}_{v_t^*}}`, exact boundary checks at `v_t^* = 1`, `v_t^* = N`, `j = 1`, and `j = N+1`).
- **Theorem 1 (`ETH` lower bound, L127):** 100% airtight (`K = 2k(k-1) = Theta(k^2)`).

## 3. Two Tiny Non-Blocking Polish Notes
1. `PROOF.md` L127 (`ETH` size term): explicitly note `n = kN + |E_0| = O(k^2 N^2)`, so `O(k^4 + k^2 N^2)^{o(k)} = f'(k) * N^{o(k)}` still holds identically (since squaring `N` only doubles the `o(k)` exponent).
2. `PROOF.md` L129 (`n K_1` Remark): clarify that dropping `B`-side vertices also requires making `U_r^A, P_{r,s}^A` cliques `K_{K+1}` and adding edges `w_{b-1} w_b`, `\tilde{w}_{b-1} \tilde{w}_b` so components stay connected.

## 4. Verification Runs
1. **Independent zero-float + raw PySAT script:** `.venv/bin/python -B -W error -u targets/cem-1308.1068-matching-dlhom/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED` (`10/10`: `8 YES, 2 NO, 0 mismatches`, raw `del_v`/`col[v,c]` SAT encoding + explicit Lemma 3 witness + exact vertex count + connectedness).
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/cem-1308.1068-matching-dlhom/verify.py` → exit `0`, `ALL CHECKS PASSED` (`15/15`, `9 YES, 6 NO` up to `k=4, N=2, |V|=620, K=24`, plus `4/4` relay-deletion `z_b` stress checks, AST zero float/complex/div).
