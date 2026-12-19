# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/dfm-2210.07030-natural-reducibility/`  
**Verdict:** **PASS** (with 3 minor non-blocking editorial notes below)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim Check (`tools/.arxiv_cache/eprint/2210.07030/problema.tex`)

- **Dense encoding & monic restriction (`problema.tex` L269–277, L347):** Confirmed verbatim: standard dense coefficient list `<c_0, c_1, ..., c_n>` and monic integer polynomials throughout §3–4.
- **Theorem numbering (`problema.tex` L393–556):** Confirmed `obs`/`defi`/`theo`/`coro` share counter `[theo]`, so `\label{teoct}` (L556) is indeed **Corollary 3.9** (`m = 0` strong `NP`-completeness). In §4: Def. 4.1 (`nfdef`, L687), Question 4.2 (`op1`, L699: *"Is the `natural-reducibility` problem NP-complete?"*), Def. 4.5 (`fwscoef`, L737: fixed `m >= 0`, input `(p(x), h)`), Question 2 (`op2`, L837: *"For which values of $m$ (other than the case $m=0$) is the `factor-with-specific-coefficients` problem NP-complete?"*).
- **Conventions & quantifiers:**
  - `op1` asks for `NP`-completeness (not strong `NP`-completeness), and `PROOF.md` honestly discloses it does not prove strong `NP`-completeness or settle `MULTISET-RED`.
  - `problema.tex` L681 writes "positive integer numbers" while Examples 4.3–4.4 use zero coefficients; Theorem 1 proves `NP`-completeness simultaneously for both `N = Z_{>=0}` and `N = Z_{>0}` (even restricting input `p` to monic `Z_{>0}[x]`).
  - `problema.tex` L691 writes "two factors $q(x), r(x) \in \mathbb{N}[x]$" meaning non-constant factors (per Example 4.3 calling `1+x^3` irreducible in `N[x]`).
  - `problema.tex` L738 fixes `m >= 0` (matching Theorem 2; L323 summary `Q8` loosely lists `m` in input, and `PROOF.md` L162 notes the reduction stays poly-time for unary `m`).
- **Coverage note:** Local check used `arXiv:2210.07030v1` (`problema.tex`, latin-1 encoded). The *Mathematics* 2023 PDF and Margara *DMTCS* 2022 PDF were not inspected directly here.

## 2. Independent Zero-Float Script (`notes/check-check-3.py`)

Written strictly from `problema.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` arithmetic (AST-verified: `floats: []`, `divs: []`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/dfm-2210.07030-natural-reducibility/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**

Checks performed:
1. **Theorem 1 Claim 1 (`g` irreducibility):** Exact case analysis (`T' = 5..50`) + exhaustive Cauchy-bounded monic quadratic trial division (`T' = 5..15`).
2. **Theorem 1 Claim 2 (`f_j` Eisenstein at `p=2`):** Checked inside every Theorem 1 instance.
3. **Theorem 1 Claim 3 (symbolic `Z[T'][x]`):** Exact polynomial multiplication confirming `g*h` (L62) and `g^2*h` (L63) term-by-term, plus Claim 3(3)–(4) for `T' in {2,3,5,9}`, `a in {1,2}`, `t = 0..7`.
4. **Theorem 1 Claim 4 & exhaustive factorizations:** Across `15` `PARTITION` instances (YES/NO, `k=2..5`, including duplicates `[2,2,2,4]`, `[1,1,2,2]`, `[3,3,3,3]`), verified `p(x)` is ALWAYS monic with strictly positive coefficients (`>= 1`); verified `||Q_v||_1 <= M`, exact integer tail inequality `M((2c)^u - 1) < (2c-1)(2c)^u`, and exact formulas for endpoints / left / middle / right regimes (`k <= 4`); exhaustively checked **all** `2 * 3 * 2^k` factor pairs `(q, r)` confirming `(q, r in Z_{>=0}[x]) <=> (q, r in Z_{>0}[x]) <=> (sigma=+1, a=1, sum_{j in S} w_j = T)`.
5. **Theorem 2 irreducibility & exhaustive divisors:** Verified `f_i = x^{m+1} + a x^m + 1` irreducibility directly for `m=1 (a=3..49)`, `m=2 (a=3..19)`, `m=3 (a=3..14)`; verified `a_i >= 3 > 2` (Rouché/Perron condition) and exhaustively checked all `2 * 2^n` divisors on `20` `SUBSET-SUM` instances (incl. `t=0, t=S_tot, t<0, t>S_tot, n=0,1`, duplicates) for each `m = 1..5`, confirming exact identity `coef(q, m) = 3 * sigma * sum_{i in I} s_i` and exact equivalence with `SUBSET-SUM`.

## 3. Line-by-Line Audit of `PROOF.md`

- **L22–23 (`NP` membership for Thm 1):** Sound (`q(1), r(1) >= 1`, `q(1) r(1) = p(1)` bounds all coefficients in `[0, p(1)]`).
- **L25–39 (Reduction & poly-time):** Sound (`p_0 = x^2+x+1` disc `-3 < 0`; `deg p = 6k+8`; `log c = O(k log(kT))`; `log ||p||_1 = O(k^2 log(kT))`).
- **L43–55 (Claims 1–2):** Sound. Note `e1 = -e2` in Claim 1 is also already ruled out by `e1 e2 = g(0) = 1`.
- **L59–67 (Claim 3):** Sound; symbolic expansions in L62–63 match identically.
- **L69–100 (Claim 4):** Sound; regimes `{0,1}`, `[2, 2t-1]`, `[2t, 4t+4a]`, `[4t+4a+1, 6t+4a-2]`, `{6t+4a-1, 6t+4a}` partition `[0, 6t+4a]` cleanly (incl. `t=1`). All coefficient formulas and `2c - 1 >= 4M - 1 > M` exact.
- **L102–116 (Thm 1 correctness):** Sound; UFD argument handles repeated `w_i = w_j` cleanly (`S subseteq [k]`).
- **L128–154 (Thm 2):** Sound. Mignotte bound `||q||_infty <= 2^{deg p} sqrt(deg p + 1) ||p||_infty` exact; Rouché (`a_i >= 3 > 2`) gives `m` roots in `{|z| < 1}`, `0` on `{|z|=1}`, `1` in `{|z| > 1}`, Vieta contradiction works even with `lc(u) = -1` (since `|lc(u)| = 1`); `2m >= m+1` for `m >= 1` ensures `coef(q, m) = 3 * sigma * sum_{i in I} s_i`.
- **L158–162 (Scope limitations):** Honest and accurate.

### Minor Non-Blocking Editorial Notes
1. **`TARGET.md` L47 vs `PROOF.md` L32:** `TARGET.md` L47 writes `c = k (2T'+3)^2 (10(3+12T))^k`, whereas `PROOF.md` L32 uses the tighter (and valid) `c = k (2T'+3)^2 (8+12T)^k`.
2. **`PROOF.md` L133 (`t = 0` branch):** Witness `q = 1` is a valid proper factor per `problema.tex` Def. 4.5 (`L342, L741`). If non-constant factors were ever required, note `SUBSET-SUM` per `problema.tex` Def. 2.1 (`L355`) already has `t >= 1` (and `((x^{m+2}+1)^2, 0)` would give non-constant `q = x^{m+2}+1`).
3. **`PROOF.md` L49 (harmless redundancy):** In Claim 1, `e1 = -e2` is already excluded by `e1 e2 = g(0) = 1`; the extra deduction is correct too.

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/dfm-2210.07030-natural-reducibility/verify.py` -> **exit 0, `ALL CHECKS PASSED`**.  
AST check on `verify.py`: `floats: []`, `divs: []`, `float/Decimal: []`.
