# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/bw-1412.4247-majority-val21/`  
**Verdict:** **PASS** (with 1 tiny non-blocking wording note at `PROOF.md` L177)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim Check (`tools/.arxiv_cache/eprint/1412.4247/MinorityGame19.tex`)

- **Conjecture 8.3 (`\label{conj:val21}`, L1467–1469):** Exact verbatim match (`Let $k$, $a \in \N$ be such that $a < k$. Then $V_1 ( \{2^a,1^{2k-2a-1} \}) = B(k-1) + 1$.`).
- **Corollary 8.4 (`\label{cor:cor}`, L1481–1487):** Exact match; verified `\c{T}` is defined as `T^\star` at L104, and Wildon's proof (L1490–1517) invokes Conjecture 8.3 only (at `(k-1, a-1)` for even `k >= 4`, `1 <= a < k`).
- **Game definition (L425–451, L1443–1450):** Consistent; `V_e(M) = |M| - W(M, (\|M\| - e)/2)` matches `n - V_e(M)` minimum questions when keeping `0`-weight merged components (so every non-redundant merge reduces component count by `1`), and Lemma 0 confirms keeping vs. discarding `0`-weight components preserves `W(M, s)` identically.
- **Coverage note:** Verified locally against `arXiv:1412.4247v1` (`MinorityGame19.tex`). May 2016 `MinorityGame23.pdf` was not inspected directly here.

## 2. Independent Zero-Float Script (`notes/check-check-3.py`)

Written strictly from `MinorityGame19.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` arithmetic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/bw-1412.4247-majority-val21/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**

Checks performed:
1. **Lemma 0 (zero-weight invariance):** `1,834` cases (`sum <= 11`, `0 <= s <= (sum-1)//2`, with/without extra `0`s) — exact equality.
2. **Lemma 1 (`e = 1, 2` generating-function LBs):** `542` lower bounds, `238` terminal exact formulas (`(-1)^s P(-1)` and `(-1)^s ((s+1)P(-1)+P'(-1))`, including `0 in M` and `|M| = 1, 2, 3+`), `1,318` non-terminal transition identities (`s <= 5`, `||M|| = 2s + e`).
3. **Lemma 2 (`S(r, a)` exact `v_2`):** `496` exact GF-vs-binomial matches (`0 <= a <= r <= 30`) and `3,876` exact valuations `v_2(S(r, a)) == B(r)` whenever `r` even or `a` even (`r <= 100`). Also confirmed `S(1, 1) = 0` (why `e=1` alone fails on odd-odd).
4. **Lemma 3 (Two-Sided Unit Monotonicity):** `3,066` `(I_+)` cases and `2,016` `(I_-)` cases (`2 <= ||R|| + c <= 10`, `0 <= c <= 5`, incl. `R = empty`, `c = 0`, `0 in R`) — zero failures.
5. **Lemma 4(1) (2-halving upper bound):** `1,186` cases (`1 <= ||R|| + t <= 7`, `sigma in {-1, +1}`, incl. `0 in R`, `R = empty`) — zero failures.
6. **Main Theorem (`conj:val21`):** Exact memoized game-tree DP for all `55` pairs `1 <= k <= 10, 0 <= a < k` (`V_1 == B(k-1)+1`, `W == 2r - a - B(r)`), including explicit verification of all `15` odd-odd proof chains (`D_2(M_1, r_0) == S(r_0, a_0)`, `v_2 == B(r_0) == B(r) - 1`, `W(M, r) >= W(M_1, r_0) >= 2r - a - B(r)`).

## 3. Line-by-Line Audit of `PROOF.md`

- **L17–44 (Formulation & Lemma 0):** Sound. `a <= b <= s` ensures `s - a >= 0`; `|M| = 1 => max = ||M|| >= 2s + 1 > s` (terminal); Lemma 0 handles `0`-weight components cleanly.
- **L52–82 (Lemma 1):** Sound. Transition identity `(1+x^a)(1+x^b) = (1+x^{a+b}) + x^a(1+x^{b-a})` exact; terminal `e=1` (`d <= s`) and `e=2` (`d <= s+1`, `k=s+1` term vanishes, `|M| <= 2` trivial, `|M| >= 3` divisible by `2^{|M|-2}`) exact; `D_e = 0` (`v_2 = +inf`) handled trivially; ultrametric induction on `|M|` exact.
- **L88–110 (Lemma 2):** Sound. `1+x^2 = (1+x)^2 - 2x` expansion exact; Legendre formula `v_2(m!) = m - B(m)` exact; `v_2(binom(2m,m)) = B(m)`, `B(r-j) >= B(r)-B(j)`, `j - B(j) >= 1` for `j >= 2`, `B(r-1) = B(r)-1+v_2(r)` for `j=1` (`r >= 1`), ultrametric gives `v_2(S(r,a)) = B(r)` whenever `r` even or `a` even (incl. `a=0`).
- **L118–158 (Lemma 3):** Sound. Closed mutual induction on `|R|`. Every validity bound (`||R|| + c >= 2s+2`, `c' >= 1` whenever `(I_-)` invoked, `s' >= 0`, `|R'| = |R|-1`) verified across all subcases of `(I_+)` and `(I_-)` including equality boundaries `x = c`, `x = c+1`, `x = c-1`.
- **L166–202 (Lemma 4):** Sound. Validity, base case, Case 1, and all 4 `DIFF` subcases (`sigma = +-1`, `x <= t` vs `x > t`, `x < t` vs `x >= t`) in Part (1) verified. Part (2) double induction (`r` upward, `a` downward) verified for `r=0`, `r=2m`, `r=2m+1`, and `0 <= a < r` (using `B(r-1) = B(r) - 1 + v_2(r) >= B(r) - 1`).
  - *Tiny non-blocking wording note at L177:* Before choosing an optimal query in `(R \sqcup {t}, s)` and playing its counterpart in the LHS position, note "If the LHS position is already terminal, then `0 <= W(R \sqcup {t}, s)` holds trivially" (so the counterpart move is only played when LHS is non-terminal).
- **L208–241 (Main Theorem & Corollary 8.4):** Sound. Case 1 (`r` or `a` even) and Case 2 (`r, a` odd, `r_0 = r-1`, `a_0 = a-1`, `R = {2^{a_0}, 1^{2r_0-2a_0+1}}`, `M_1 = R \sqcup {1}`, `(I_+)` at `c=1, s=r_0`, `D_2(M_1, r_0) = S(r_0, a_0)`, `B(r_0) = B(r)-1`) are completely exact and prove `V_1({2^a, 1^{2k-2a-1}}) = B(k-1)+1` for all `k >= 1, 0 <= a < k`.

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/bw-1412.4247-majority-val21/verify.py` -> **exit 0, `PASS`** (`k <= 12`, `78` pairs incl. `21` odd-odd chains, `14,838` `I_+` / `10,788` `I_-` / `3,057` 2-halving).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.
