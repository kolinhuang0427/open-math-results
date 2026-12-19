# Independent Zero-Float Check (`check-4`): `bfks-1407.5336-cgc-k6`

**Verdict: PASS** *(with 1 genuine 1-sentence proof omission to patch at `PROOF.md` L100 before blind Pro audit, plus 1 tiny hygiene note at L23)*  
**Checked at:** `2026-12-13T08:16Z`  
**Script:** `targets/bfks-1407.5336-cgc-k6/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1407.5336v1` TeX sources BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1407.5336/`:
- **Open problem (`conclusions.tex` L19):** Exact verbatim match with `TARGET.md` L13 and `PROOF.md` L5 (*"`k = 4, 5, 6` remains open"*).
- **Definitions (`intro.tex` L22–52, `negative.tex` L408–416):** Exact match (simple undirected graph, connected vertex ordering, first-fit proper coloring reaching color `k`, reduction from `3-SAT 3-OCC`; `k = 4, 5` honestly excluded).

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **§1 Construction (L25–65):** Airtight (`|V| = 31 + 2n + 3m + sum|C_j|`, simple, connected, all degree bounds exact).
  - *Tiny hygiene note (L23):* note to deduplicate any repeated literal within a single clause so each literal has `<= 2` copies `ell_{j,r}` and `deg(x_i) <= 4` holds unconditionally.
- **§2 Completeness (L69–87):** Airtight across all `m >= 1` (`t` receives exact color `6`, every vertex has an earlier neighbor, exact color table verified).
- **§3 Soundness (L91–158):**
  - **Claim 1 (`w^* in {t, u_5}`, L95–105):**
    - **PRE-AUDIT 1-SENTENCE FIX (`PROOF.md` L100, `f_0`):** Writes *"Removing `{f_0, u_5}` isolates the path `{d_{1u5}, q_{2a}, d_{2u5}}` from the rest of `G_phi`; hence neither `d_{1u5}` nor `d_{2u5}` can precede `u_5` while `f_0` is uncolored."* Actually removing `{f_0, u_5}` produces **two** isolated components `{d_{1u5}}` and `{q_{2a}, d_{2u5}}` (plus the rest of `G_phi`). If `v_1 in {d_{1u5}, q_{2a}, d_{2u5}}`, then `d_{1u5}` or `d_{2u5}` *can* precede `u_5` while `f_0` is uncolored — but in that case neither `a_3`, `t`, nor the other component can precede `u_5` while `f_0` is uncolored, so `u_5` has at most **`1`** colored neighbor (`d_{1u5}` or `d_{2u5}`), giving **`phi(u_5) <= 2 <= 3`**. Adding this 1 sentence makes Claim 1 100% airtight (note Claim 3(1), which proves `v_1 in {a_1, a_2, a_3}`, only invokes Claim 2, so there is zero circularity).
    - Key property of `S` (L101), `C_{cl}` (L102), `S` (L103), `v` (L99): all **100% airtight**.
  - **Claim 2 (L107–118):** Airtight for both `w^* = t` and `w^* = u_5` (once L100 is patched).
  - **Claim 3 (L122–137):** Airtight across all 4 parts (`v_1 in {a_1, a_2, a_3}`, `f_0 < s^*` and `f_0 < s_3`, `c_{m-1} < f_0`, and `a_4(1) < v(2) < rest`). Note `{f_{pre}, f_0}` splits `{f_a, f_d, f_{d2}, f_b, f_{b2}, f_c}` into 3 isolated components `{f_a}`, `{f_d, f_{d2}}`, `{f_b, f_{b2}, f_c}` (all cleanly separated from the rest of `G_phi`).
  - **Claim 4 (L139–158):** Airtight, including `m = 1` and both `j = 0` (`a_0(1), p_{0,b}(2)`) and `j >= 1` (`p_{j,a}, p_{j,b} <= 2`), and final extraction of a satisfying assignment `tau` (even if `s^0` precedes `c_j`).

## 3. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/bfks-1407.5336-cgc-k6/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED` (all degree/neighborhood bounds, all 11 cutset separations incl. `{f_0, u_5} -> {d_{1u5}}, {q_{2a}, d_{2u5}}`, exact connected first-fit 6-colorings for `n=1..4, m=1..4`).
2. **Independent Z3 soundness check (`z3 5.5.0`):** On UNSAT `[(x_0), (¬x_0)]` (`N = 41`), encoded exact connected prefix reaching color `6` at each of all **`9/9`** vertices of degree `>= 5` (`c0, c1, f0, s1, s2, s3, t, u5, v`, with NO restriction on the starting vertex `v_1`): **ALL `9/9` returned `unsat`**.
3. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/bfks-1407.5336-cgc-k6/verify.py` → exit `0`, `PASS`. *(Harmless dead branch: `swap_u1_u2` at L184–188 is identical to `False`.)*
