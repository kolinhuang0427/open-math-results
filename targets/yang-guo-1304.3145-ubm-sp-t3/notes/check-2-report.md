# Independent Verification Report (`check-2`): `yang-guo-1304.3145-ubm-sp-t3`

**Verdict: PASS** (0 blocking defects; 2 minor non-blocking citation/editorial notes).

## 1. Primary-Source & `CHARTER.md` L15 Verification

Source inspected directly: `tools/.arxiv_cache/eprint/1304.3145/` (`introduction.tex` L25–75, `bordamanipulationSP.tex` L1–185, `bordamanipulations.tex` L85–106).

- **Model & tie-breaking (`introduction.tex` L32–60, `bordamanipulationSP.tex` L9–48, L172):** Unique-winner Borda (`SC_V(c) < SC_V(p)` for all `c in C`), single-peaked coincident with harmonious order `L`, `lem:ob2` (L79–105), `lem:consecutive` (L128–130), `obs:cons` (L136–138). Exact match.
- **Verbatim open problem (`bordamanipulations.tex` L100):** *"Furthermore, the complexity of UBM in the case of more than two manipulators under single-peaked elections remains open."* Exact match.
- **`CHARTER.md` L15:** Complete settlement proving `UBM-t-SP` is `NP`-complete for **every fixed `t >= 3`** (and hence `UBM-SP` for arbitrary unary/binary `t`), under the exact unique-winner convention (with Remark 1 cleanly noting the `+1` adjustment for co-winner `<=`). **PASS.**

## 2. Line-by-Line Mathematical Verification of `PROOF.md`

- **§1 (`NP` membership):** Checking single-peakedness via expanding contiguous interval from rank `M` down to `1` and computing Borda scores runs in `O((|V| + t) M)` time. Exact.
- **§2 (Lemmas 1–2):** Rank-offset bijection `y_{v,i} = #{j : pi_v(r_j) > pi_v(l_i)}`, exact `alpha'_i` and `gamma'_j` algebra, exact-sum squeeze forcing equality of all column sums and threshold counts (hence exact multiset `U`), and column-sorting preserving row monotonicity (`t - k + 1` entries `>= M_{k,i}`). Exact.
- **§3 (Lemmas 3–4):** `U_k, D_k` contiguous top prefixes, exact scores summing to `M + 1` at `c_k`, `M` on interior `r != k`, and `<= M - 2` at `c_0 = d_L, c_{M-1} = d_R`. Sentinel isolation (`a' = a + 2, b' = b + 1, M = a + b + 4 >= 7`) forces `y_{v, a+1} = y_{v, a+2} = b'`, capping all `[t] x [a]` entries at `<= b - 1` via `gamma'_b = 2t`. Note `p` is not initially winner (`SC_V(l_{a+1}) = MS + s_{l_{a+1}} > MS`). Remark 1 (`+1` to `s_{l_i}, s_{r_j}` for co-winner) also checked exact.
- **§4 (Lemmas 5–6):** `q` smallest prime `> max(N, 3)`, `B_0 = 3q`, `F(r) = r B_0^2 + (r^2 mod q) B_0 + (r^3 mod q)` strictly increasing `< (N+1) B_0^2 = O(N^3)`, no carry for sums of 3 terms (`3(q-1) < 3q = B_0`), Newton's identities over `F_q` (`q >= 5` so `2, 3, 6` invertible) yielding unique 3-sum multisets in `{1..N}`. `10 F(r) + e` separates payload sums (`<= 6 < 10`) from `B_3` block sums cleanly and enforces strict row/column block ordering. Exact.
- **§5 (Lemma 7, `Positive 1-in-3 SAT -> SIR-BPS`):** Verified allocation order, entry/internal/exit boundary inequalities for all four operations (`create_var` both `K >= 1` and `K = 0`, `swap_adjacent`, `prep_first_two` + `join_first_two` both `K > 2` and `K = 2`, `combine_first_two(T)` for `T in {1, 2}`), distinct-row usage (`A_0, A_s` Row 2 -> Row 1; `C_1` Row 3 -> Row 2; `S_out` Row 3), fan-out (`d_v = 1` and `d_v >= 2`), dual-rail clause equations, exact conservation potential `Phi = sum T_i - sum sum E_r + (1/2) K` (`Delta Phi = 0` at every phase, `Phi = 0` at start and end `K = 0`), and polynomial size `a = O(m^3), N = O(m^3)`. Exact.
- **§6 (Lemma 8 & Theorem 1):** `Q = b_3 = 10 F(N) + 3`, `U_t = {u + 3Q} uplus {0^{(t-3)a}}`, `alpha^{(t)}_i = alpha^{(3)}_i + 9Q`. Since `9Q < alpha^{(t)}_i <= 12Q - 3`, `k_i <= 2` sums to `<= 8Q - 2 < 9Q` and `k_i >= 4` sums to `>= 12Q + 4 > 12Q - 3`, forcing `k_i = 3` in every column and top `t - 3` rows identically `0`. Total election size `M = O(m^9), |V| = O(t m^{18})`, description `O(t m^{27})`. Exact.

## 3. Independent Zero-Float Verification

Script written strictly from `1304.3145v1` and `PROOF.md` (before reading author's `verify.py`):
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_ubm_sp.py`

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_ubm_sp.py` → **exit `0`** (1m4s, background `task-1168`), `self_ast_check: floats=[], divs=[], forbidden_imports=[]`.

1. **Lemma 5 (`B_3`):** Exhaustive 3-sum uniqueness & strict monotonicity for `N in {4, 8, 12, 20, 25}`. **PASS.**
2. **Lemma 3 (`U_k, D_k`):** Contiguous top-prefix single-peakedness & exact integer Borda scores for `M in {4, 5, 7, 10, 18}`, all `k in [1..M-2]`. **PASS.**
3. **Lemmas 1, 2, 4:** Exhaustive enumeration over all `C(64+3-1, 3) = 45,760` triples of all `2^6 = 64` single-peaked votes (incl. non-peak-`p`!) at `M = 7` (`a=1, b=2, t=3`), plus 7 `(a=2, b=3, t=3)` YES/NO instances checked against raw Lemma 1 monotone-matrix bounds and explicit SP votes. **PASS.**
4. **Lemma 7 (`SIR-BPS` compiler & raw solver):** Independently implemented `create_var`, `swap_adjacent`, `prep_first_two`, `join_first_two`, `combine_first_two`, verified (I1)–(I4) on every column/block, and ran an exact constraint-propagation + backtracking solver on 8 SAT/UNSAT formulas (incl. `m=1`, `d_v=1`, duplicate clause, `m4_unsat_k4` with `N=7674, a=3843` proved UNSAT, `m3_deg1_mix`, `m4_sat`). 8/8 match brute-force `Positive 1-in-3 SAT`. **PASS.**
5. **Lemma 8 & end-to-end:** Verified `+3Q` shift for `t in {3, 4, 5}` on YES/NO instances plus explicit single-peaked Borda score checks for `t = 3, 4`. **PASS.**

## 4. Author `verify.py` & External AST Check

- `.venv/bin/python -B -W error -u targets/yang-guo-1304.3145-ubm-sp-t3/verify.py` → **exit `0`**, `ALL 6 SUITES PASSED (zero-float, exact integers, stdlib-only)`.
- External AST check: `{'floats': [], 'divs': [], 'bad_names': [], 'bad_imp': []}`.

## 5. Minor Non-Blocking Notes

1. **Citation page numbers (`PROOF.md` L6):** Per `#1074`, the *AAMAS 2013* extended abstract appeared at pp. 1327–1328 (not pp. 1013–1020); *TCS* **622** (2016), 79–89 matches.
2. **Lemma 7 `bring` wording (`PROOF.md` L283–288):** When bringing two wires to indices `0` and `1`, the second wire is located in the updated list at index `>= 1` after the first `bring(..., 0)` (clear from context).
