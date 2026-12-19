# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/prs-1306.1677-local-cost-poa/`  
**Verdict:** **PASS** (with 3 tiny non-blocking typos noted below — esp. `PROOF.md` L78 `SW=20` → `18` for `(4,4)`)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim Check (`tools/.arxiv_cache/eprint/1306.1677/FCT_7-6-13.tex`)

- **Open problem (`TARGET.md` L13, `PROOF.md` L5 vs `FCT_7-6-13.tex` L429):** Exact verbatim match (*"Providing bounds for the price of anarchy in this model is left as an open problem for future research."*).
- **Model definition (`FCT_7-6-13.tex` §3 L354–377 & §2.1 L116):** Consistent — players maximize profit `\gamma_G(u) = \sum_{v \in N_G(u)} \deg_G(v)`, exact potential `\Phi(G) = \frac{1}{2} \sum_v \deg_G(v)^2 = \frac{1}{2} \mathrm{SW}(G)`, and §2.1 L116 restricts to connected graphs (with Theorem 1 at L362 implicitly excluding isolated vertices). Solving both `PoA_conn(n) = Theta(n^{1/3})` and `PoA_gen(n) = Theta(n^{1/2})` covers both readings completely.
- **Coverage note:** Verified locally against `arXiv:1306.1677v1` (`FCT_7-6-13.tex`, latin-1 encoded); LNCS 8070 *FCT 2013* proceedings PDF not inspected here.

## 2. Independent Zero-Float Script (`notes/check-check-3.py`)

Written strictly from `FCT_7-6-13.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` arithmetic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/prs-1306.1677-local-cost-poa/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**

Checks performed:
1. **Exhaustive all simple labeled graphs (`n = 2..6`, literal `\gamma(u)` profit recomputation on every swap):** `n=2` (`2/2` NE), `n=3` (`8/8`), `n=4` (`64`, `46` NE), `n=5` (`1,024`, `332` NE), `n=6` (`32,768`, `2,874` NE) — `100%` threshold, `100%` universal vertex when `\min \deg >= 1` and `m >= 1`, exact squared/cubed UBs verified for all `(n, m)`. Exact `(4,4)` check: max & NE `SW = 18` (`K_3` + pendant has degrees `(3,2,2,1)`), `(4,5)`: `SW = 26`.
2. **All unlabeled threshold graphs (`n = 2..12`, `4,094` graphs):** Exact Lemma 2 (`27 SW^2 >= 64 e^3` for `e >= 3`, `SW^2 >= e^3` for `e in {1,2}`), AM–GM inequality `SW^3 >= 16 (n-1)^2 m'^3` for `m' >= 3`, and connected UB `2(OPT_ub - 2 SW)^3 <= (n-1) SW^3`.
3. **Connected LB family (`G_{n,s}` vs `G^*_{n,s}`, `s = 2..100`):** Exact degree sums, strict NE for `s >= 3, n >= 3s+3`, exact `SW(G_{n,s})` formula, `0 <= r <= n-k-2`, `SW(G^*_{n,s}) >= k(n-1)^2`, UB holds, and at `s = 100` `PoA^3/n >= 0.95 * (1/49)`. Plus explicit full-adjacency literal-`\gamma` NE & connectedness verification on `G_{14, 3}`.
4. **General LB family (`K_c \sqcup (n-c)K_1` vs `K_{1,m}`, `c = 3..50`):** Exact `SW`, UB holds, and at `c = 50` `PoA^2/n >= 0.90 * (1/8)`.

## 3. Line-by-Line Audit of `PROOF.md`

- **L39–48 (Lemma 1):** Sound. Swap gain `deg(z)+1 - deg(y) <= 0` exact; threshold induction exact; universal vertex when no isolated vertices & `E != empty` exact.
- **L50–65 (Lemma 2):** Sound. `sum_{v in C} deg_H(v) = e + x`, Cauchy–Schwarz `(e+x)^2/a`; `a = 1` gives `e^2 >= e^{3/2}` (`e in {1,2}`) and `sqrt(3) > 8/(3 sqrt(3))` (`e >= 3`); `a >= 2` gives `a <= 2 sqrt(x)` and 4-term AM–GM yields `(8/(3 sqrt(3))) e^{3/2}`; `e in {1,2}, a >= 2` checked (`K_2`, `P_3`).
- **L73–83 (Part 1 UB):** Sound (`2m(n-1) = 2(n-1)^2 + 2m'(n-1)`, `A+B >= 2^{4/3}(n-1)^{2/3} m'`, `PoA_conn <= 2 + 2^{-1/3}(n-1)^{1/3}`).
- **L85–125 (Part 1 LB):** Sound (`m' = 3s^2 - s`, exact degrees `n-1, 3s, 2s, s+1, 1`, strict NE for `s >= 3, n >= 3s+3`, `SW = (n-1)^2 + 14s^3 + 2s^2 - 2s + n - 1`, `r <= n-k-2 < n-k-1`, `k > (3s^2-s)/(n-1) - 1`, `s = floor(7^{-1/3} n^{2/3})` gives `(7^{-2/3} - o(1)) n^{1/3}`).
- **L129–144 (Part 2 UB & LB):** Sound (`PoA_gen <= (3 sqrt(3)/4) sqrt(n-1)`, `m in {1,2}` unique `K_2`/`P_3`, `G_c = K_c + (n-c)K_1` strict NE for `c >= 3`, `K_{1,m}` gives `((2 sqrt(2))^{-1} - o(1)) sqrt(n)`).
- **L150 (Remark):** Exact (`(9/14)/sqrt(3) = 3 sqrt(3)/14`).

### Minor Non-Blocking Typos
1. **`PROOF.md` L78 (`(4, 4)` welfare typo):** Writes `K_3` + pendant edge has `SW = 20` and max `\sum d^2 = 20`. Degrees are `(3, 2, 2, 1)`, so **`SW = 9 + 4 + 4 + 1 = 18`** (max over all `(4,4)` simple graphs is also `18`, so `PoA_conn(4,4) = 1` is unchanged).
2. **`TARGET.md` L15, L21 & `PROOF.md` L15 (source line-ref numbers):** `FCT_7-6-13.tex` places *"all graphs considered here will be connected"* at **L116** (not L122) and the Local Cost Network Creation Game definition at **L354–364** (not L338–345).
3. **`PROOF.md` L142 (`n >= 4` vs `c >= 3`):** For `n = 4, 5`, `floor(sqrt(2(n-1))) = 2`; `c >= 3` holds for all `n >= 6` (asymptotic statement unaffected). Also L24 notes strict equilibria (true for `s >= 3, n >= 3s+3`, i.e., all sufficiently large `n`; at `s = 2`, `B`-to-`C` swap gain is `0`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/prs-1306.1677-local-cost-poa/verify.py` -> **exit 0, `PASS (all exact graph-theoretic, Lemma 1-2, and PoA upper/lower bound checks passed)`**.  
AST check on `verify.py`: `floats: []`, `float/Decimal: []`, `1` `ast.Div` at L224 (`(poa**3) / n`, exact `Fraction` division).
