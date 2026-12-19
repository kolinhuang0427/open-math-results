# Independent Zero-Float Check (`check-4`): `zhao-1610.09210-local-constraints-extrema`

**Verdict: PASS** *(with 1 tiny non-blocking typo noted in `PROOF.md` L257)*  
**Checked at:** `2026-12-13T06:45Z`  
**Script:** `targets/zhao-1610.09210-local-constraints-extrema/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1610.09210v2` `extremal_regular.tex` BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`/`Fraction`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1610.09210v2/extremal_regular.tex`:
- **Conjecture 9.6 (L1264–1269):** Character-for-character verbatim match with `TARGET.md` L13–18.
- **Graph conventions (L284):** Simple graphs; `v(G) = |V(G)|`, `i(G) = |I(G)|`. Refutation at `d = 3` with an explicit finite forbidden list `F` of simple graphs completely disproves the universally quantified conjecture.
- **External citations checked:** Both Jeandel–Rao (2021, 11 tiles, *Adv. Comb.* 2021:1) and Culik (1996, 13 tiles, *Discrete Math.* 160:245–251) are standard finite aperiodic Wang tile sets (`|T| <= 16`) admitting full-plane tilings `tau^* : Z^2 -> T` and no periodic tiling (in particular no doubly periodic tiling under translation without rotation/reflection).

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **§2 Primitive gadgets & Lemma 1 (L23–90):** Airtight. `Q`, `U`, `K_{3,3}^-`, `E_cap` all verified simple, exact degrees, 2-edge-connected, covered by cycles of length `<= 5`, exact distances (`3` for `U`/`K_{3,3}^-`, `2` for `Q`/`E_cap`). Unique triangle `{4,6,7}` in `U`, `|Aut(U)| = 2`, zero automorphisms swap `p_in <-> p_out` (checked across all `8! = 40,320` permutations). Brute-force transfer matrices match `T(U) = [[16,8],[8,3]]` (symmetric!), `T(K_{3,3}^-) = [[7,4],[4,1]]`, `z(Q,0) = (6,3)`, `z(E_cap,0) = (16,7)`. Neutrality and canonical non-isomorphism decoding verified for all `4` (`k=2`, `21v`, depth `11`) and all `16` (`k=4`, `37v`, depth `19`) tags via independent cut-edge block-tree DP from raw edge lists.
- **§3 Tile `B(t)`, Bridge `E_br`, Cap `A`, Model `M`, Forbidden Set `F` (L94–136):** Airtight. `v_B = 244`, `v_br = 6`, `i(E_br) = 15`, `M = [[15,9],[9,9]]` (exact `LDL^T` SPD: `D = [15, 18/5]`), `v_A = 37` (depth `23` from port, `z(A, r_A) = (9594855, 4624533)`, `i(A) = 14219388`), `v_cell = 256`, `2v_A - v_br = 68`, `N_R = 1 + 3(2^R - 1)` for `R = 50`.
- **§4 Local-to-Global Theorem 4 (L139–206):** Airtight.
  - Lemma 2 degree-saturation induction verified verbatim.
  - Lemma 3 core-pendant dichotomy (`<= 5` vs no cycle `<= 7`), non-`C_8` core cycle length `>= 4(4+2) = 24`, and no induced `C_8` in primitive blocks verified verbatim.
  - Theorem 4 Steps 1–4: all distance bounds checked (`28 <= 46` Step 1, `31 <= 46` Step 2, `5 <= 46` ports/midpoints, `38 <= 46` Step 3 `(L4)`), global uniqueness of port/tile labels from Lemma 1(4), no orientation-reversal/Möbius issue in Case 2 (`C_p x P_H`), no vertical-shift issue in Case 3 (`P_W x C_q`, left endpoint `W(.) = bot` preserved by `N`), and twist-proof finite-order permutation argument (`E^{r_E} = N^{r_N} = id`) in Case 4 ruling out all cap-free tori (twisted or untwisted).
- **§5 Reflection Positivity & Torus Monotonicity (L210–251):** Airtight. `T_{p,q}` simple 3-regular even for `p=1` or `q=1`, `90°` rotational symmetry `Z(p,q) = Z(q,p)`, midline partition `Sigma / V_top / V_bot` disjoint with zero `V_top`–`V_bot` edges, `R_p >= 0`, `K_p >= 0`, `Z(p,q) = Tr(K_p^q)`, Schatten-`q` monotonicity Lemma 6, and Corollary 7 all exact.
- **§6 Master Inequality & Main Theorem (L255–289):** Airtight. `Gamma^{256} >= i(A-r_A)^{512} / (15^{256} * Z(1,1)^{68}) > 1` verified exactly; Shapes 1–3 (`b = W+H, p, q`), disconnected components (`i(G) = prod i(G_r) > beta^{v(G)}`), and upper-bound squeeze `G_N -> beta` all exact.

### Tiny Non-Blocking Typo
- **`PROOF.md` L257:** Writes "the 12-vertex weighted skeleton of `T_{1,1}`" — `T_{1,1}`'s weighted skeleton actually has **14** vertices (`8` cycle + `4` ports + `2` bridge midpoints `m_h, m_v`; a single tile `B^*` has `12`). The reported integer value of `Z(1,1)` is exact (independently verified by raw 14-vertex brute force). *(Also `verify.py` L61 comment says radius `44` while `PROOF.md` L190 says `38`; both `<= 46 < 49`.)*

## 3. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/zhao-1610.09210-local-constraints-extrema/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`:
   - Primitives `Q, U, K_{3,3}^-, E_cap`, full `8! = 40,320` permutation check (`|Aut(U)| = 2`, zero port-swap autos), brute-force `T(U), T(K_{3,3}^-), M` (`LDL^T` pivots `[15, 18/5]`).
   - All `4` `k=2` port tags, all `16` `k=4` corner tags (neutrality + non-isomorphism decoding), and cap `A` via independent raw cut-edge block-tree DP.
   - `D_4` symmetry of `Z_B`, exact **14-vertex** brute-force `Z(1,1) = 779378967443569649436295561219409073150955094016` matching `Tr(R_1 M)`, exact `LDL^T` SPD of `R_1, R_2`, `Z(1,2) = Z(2,1)`, `Z(1,1)^2 > Z(1,2)`, `Z(1,2)^2 > Z(2,2)`.
   - Master inequality: `lhs_bits = 11876`, `rhs_bits = 11819`, `margin_bits = 57` (exact match to `PROOF.md` L269).
   - Explicit `1,296`-vertex `M_{2x2}`: simple, 3-regular, exact core/pendant cycle dichotomy (`<= 5` vs `> 7`), full-graph midpoint girth `== 24`, Step 1 max distance `<= 28`, Step 3 `(L4)` max distance `38 <= 38`.
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/zhao-1610.09210-local-constraints-extrema/verify.py` → exit `0`, `PASS`.
