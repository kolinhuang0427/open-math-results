# Independent Verification Report (`check-2`): `tsaban-cs0207027-rnd3-fast-forward`

**Verdict: PASS** (0 blocking defects; 2 minor transparency/convention notes for the Pro auditor).

## 1. Primary-Source & `CHARTER.md` L15 Verification

Source inspected directly: `tools/.arxiv_cache/eprint/cs_0207027.src` extracted to `main.tex` (`arXiv:cs/0207027v6`, 1,479 lines).

- **Distinguisher model (L504–529, `Theorem FvsPFF(4)` L1005–1007, `Theorem` L1168–1171):** Information-theoretic distinguisher with unlimited computational power and storage; L1005–1007 explicitly allows *"any number of calls"* to the oracles `PFF` or `F`. Negligibility (L844–845) is `O(1/N^epsilon)` for some `epsilon > 0`. Exact match.
- **`RND_2` & `RND_3` & Conjecture 1 (L1121–1131, L1200–1211):** `RND_3` makes `k` calls to `P` giving `(x_0 = P(p_0), ..., x_{k-1} = P(p_0 + k - 1 mod N))` and sets `r_i = x_i mod x` (where `x = N - s_{i-1}` in the `l`-truncated CCL process, L780–788 & L912–918). Exact match.
- **`CHARTER.md` L15:** Complete exact-statement disproof in the paper's information-theoretic distinguisher model (`Theorem 1` achieves constant advantage `> 11/500 > 1/50` for every `N >= 2^{16}` and every `floor(ln N) <= l <= N`, including `l = floor(ln N)`, `ceil(ln N)`, `floor(log_2 N)`, `ceil(4 ln N)`, and untruncated `l = N`, under both without-replacement `P_{\tilde k}` and i.i.d. uniform sampling; does not exploit the `l = log N` truncation artifact). The `poly(log N)`-query variant is transparently disclosed as unresolved. *(Note: recommend the Pro auditor confirm L15 acceptance of the `N`-query distinguisher under L1005–1007.)* **PASS.**

## 2. Line-by-Line Mathematical Review of `PROOF.md`

- **Section 3 (`M = ceil(N/2) - 1`, Lemma 1, Claim 1, Lemma 2):** Checked for both even and odd `N`. `m(s, a) = 2` for `1 <= a <= s` and `1` for `s < a <= N - s` is exact (`s <= M < N/2 => 0 <= s < N - s`). Claim 1 handles early termination and forced truncation step `k = l - 1` cleanly. Lemma 2 numeric bounds (`6931/10000 < ln 2 < 7/10`, `K_0 >= 23`, `K_0 + 1 <= N/1000` via `f'(x) = 1/1000 - 2/x > 0` for `x > 2000`, `Pr[E_late] <= (501/1000)^{10} < 1/1000`) all verified exactly.
- **Section 4 (Lemma 3 Bernstein certificate):** `h(u) = 67/100 - (22/25)u - (14/5)u^2 + (96/25)u^3`, `H(u) = int_u^{1/2} h(v) dv`, `delta = 1/1000`, `(Th)(u) = (1/2 - u) + 2H(u) - H(min(2u, 1/2))`. Independently converted to Bernstein basis on all `8` subintervals `I_r = [r/16, (r+1)/16]` (`r = 0..7`): all Bernstein coefficients of `h`, `-h'`, `g_A` (`r = 0..3`), and `g_B` (`r = 4..7`) are `>= 0`. Also checked continuity `g_A(1/4) == g_B(1/4)`.
- **Section 5 (Backward induction & `PFF` lower bound):** Every case (`a_k > N/2`, `s_k <= M`, `s_k > M` with `a_k <= N/2`), both sums (incl. `s = 0`), combining inequality `(K_0 h(u) + 1/2 - N/1000)/(N - K_0) < 0` (since `h(u) <= 1` and `K_0 + 1 <= N/1000`), and `PFF` lower bound `ln 2 - 1/(N+1) > 693/1000` are exact, yielding `adv > 693/1000 - 671/1000 = 11/500 > 1/50`.

## 3. Independent Zero-Float Verification

Script written strictly from `main.tex` and `PROOF.md` (before reading author's `verify.py`):
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_tsaban.py`

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_tsaban.py` → **exit `0`**, `self_ast_check: floats=[], divs=[], forbidden_imports=[]`.

1. **Bernstein certificates:** All 8 subintervals `I_0..I_7` verified non-negative for `h` (deg 3), `-h'` (deg 2), `g_A` (deg 4 on `I_0..I_3`), and `g_B` (deg 4 on `I_4..I_7`), plus identity cross-checks at `t = 0, 1/3, 1/2, 1`, `H'(u) = -h(u)`, `H(1/2) = 0`, `g_A(1/4) == g_B(1/4)`. **PASS.**
2. **Lemma 2 & Theorem 1 exact rationals:** Verified `sum_{j=1}^{11} 1/(j 2^j) > 6931/10000`, `2(1/3 + 1/81 + 1/1215 + (1/15309)(9/8)) < 7/10`, `32*(6931/10000) > 22`, `32*(7/10) < 65536/1000 - 2`, `16*(6931/10000) > 11`, `501^{10} < 10^{27}`, `500/999 < 501/1000`, `6931/10000 - 1/65537 > 693/1000`, `693/1000 - 671/1000 = 11/500 > 1/50`. **PASS.**
3. **Lemma 1, exact DP, and exhaustive `S_N`:** Verified `m(s, a)` and `sum_{a=1}^{M-s} m(s, a) = min(M, 2(M-s)) <= M` for all `N in [2..40]`, `0 <= s <= M`; exact i.i.d. DP gives `N=50`: `RND3_iid=65.47%`, `PFF=68.32%`, `adv=2.84%`, `N=100`: `RND3_iid=65.96%`, `PFF=68.81%`, `adv=2.85%`; exhaustive `S_5` (`RND3_wor=23/30`, `PFF=47/60`) and `S_6` (`RND3_wor=73/120`, `PFF=37/60`). **PASS.**

## 4. Author `verify.py` & External AST Check

- `.venv/bin/python -B -W error -u targets/tsaban-cs0207027-rnd3-fast-forward/verify.py` → **exit `0`**, Suites 1–6 `ALL SUITES PASSED`.
- External AST check: `{'floats': [], 'divs': [], 'bad_names': [], 'bad_imp': []}`.

## 5. Minor Non-Blocking Notes

1. **Offset convention (`main.tex` L1204):** `PROOF.md` uses the standard offset `a_k = r_k + 1` into `{1, ..., N - s_{k-1}}` (matching `main.tex` L784 & L1122). Note that even the reversed offset `a_k = (N - s_{k-1}) - r_k` would bias `max_cycle > N/2` strictly upward rather than downward.
2. **Initial step `k = 0` (`main.tex` L1121):** `RND` specifies `x, k < N`, while at `k = 0`, `x = N` gives `x_0 mod N = x_0`, uniform on `{0, ..., N - 1}` (`a_0 = x_0 + 1` uniform on `{1, ..., N}`).
