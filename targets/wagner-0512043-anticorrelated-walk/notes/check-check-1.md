# Gate 1 Independent Check — `check-1` (PASS)

- **Target:** `targets/wagner-0512043-anticorrelated-walk/` (`arXiv:cs/0512043v1`, 5 pp., 21.0 yrs)
- **Verdict:** **PASS** (zero defects found; 2 tiny optional metadata polishes).

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- Read `tools/.arxiv_cache/eprint/cs_0512043v1.src` (copied to `scratch/cs_0512043.pdf`, 5 pages) natively:
  - Abstract (p. 1), §1 rules (p. 1), §2 Conjecture (p. 2), §4 Experimental Results (p. 4): match `TARGET.md` verbatim (noting paper's own OCR/table typos: swapped exact fractions between Table 1 and Table 2 on pp. 4–5).
  - Exact values `E_1 = 1/3`, `E_2 = 7/15`, `E_3 = 46/84 = 23/42`, `E_4 = 299/495` match Table 1's decimal entries `0.333333, 0.466666, 0.547619, 0.604040`.
- **`tools/isitsolved_watch.py query --no-fail`:** `"0512043"` -> `{}`; `"Wagner"` -> `13` unrelated; `"Noga"` -> `12` unrelated.
- **`CHARTER.md` L15:** Full asymptotic conjecture settled (`lim E_k = 1`, exact rate `lim k(1 - E_k) = 4`, strict finite `E_k < 1` for all even `delta = 2k >= 2`).

## 2. Independent Proof Audit & Clean-Room Exact Verification

- **Step 1 (André's reflection principle):** Exact bijection `phi`/`psi` between `A_{k,m}` and `B_{k,m}`, `1 <= tau(x) <= 3k - 1`, `sum = -k - 2m`, inverse flips prefix `1..sigma(y)`. Factorial cancellation `1 - b_{k,j} = 2(k-j)/(2k+1+j)` with `b_{k,j} in (0, 1)`. Airtight.
- **Step 2:** `E_k <= k/(k+1) < 1` via geometric sum with ratio `k/(2k+1)`. Airtight.
- **Step 3:** `f_1..f_4(1/2) = 2, 6, 26, 150`, `A_m = 3m^2 - m`, sums `1, 16, 72, 1200`, `a_{k,j} >= b_{k,j}`, both branches (`some a_{k,j} > 1` vs all `<= 1`), tail `A_m > 4k` for `m >= k + 1` -> `E_k > 1 - 4/k`. Airtight.
- **Step 4:** Inductive `prod(1-c_j) <= 1 - S + S^2/2`, `c_{k,m,j} = (3j+1)/(2k+m) in (0, 1)` for `1 <= m <= k`, `b_{k,j} >= c_{k,m,j}`, `R_{k,m} > 0` for all `m >= 1` -> `E_k < 1 - 4/k + 93/(2k^2)` (`72/8 + 1200/32 = 93/2`). Airtight.
- **Step 5 & stopping-time remark:** Squeeze theorem gives `lim E_k = 1` and `lim k(1 - E_k) = 4`; `mu_t <= r - k <= 0` for `t >= 2k`. Airtight.
- **Clean-room check** (run *before* reading author `verify.py`, pure `int`/`Fraction`):
  - Exact brute-force enumeration over all `C(3k, k)` sequences for `k = 1..5` (`3, 15, 84, 495, 3003`): `E_1=1/3, E_2=7/15, E_3=23/42, E_4=299/495, E_5=647/1001`, all tail probabilities match `C(3k, k-m)/C(3k, k)`.
  - Symbolic `x d/dx` verification of `f_1..f_4` polynomials and values `2, 6, 26, 150`, plus `16, 72, 1200, 93/2`.
  - Term-by-term Steps 3–4 inequalities and global bounds verified for `k = 1..120`: `CLEANROOM_WAGNER_FULL_PASS k=1..5_bf k=1..120_bounds`.

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- Executed `.venv/bin/python -B -W error -u targets/wagner-0512043-anticorrelated-walk/verify.py`: exit `0`, `PASS`.
- External AST audit (307 lines): imports `fractions.Fraction`, `itertools.combinations`, `math` (`math.comb` only); zero `Div`, zero `Pow`, zero `float`/`complex`, zero `open` (`AST_BAD_CALLS: []`); `AST_BAD_OPS` has only 2 `int // int` divisions (L104/L111) and 2 `%` string formats (L106/L113). Zero cheating/tautologies.

## 4. Optional Non-Blocking Polish

- `TARGET.md` L20: PDF p. 1 author order is `John Noga, Dirk Wagner` (currently listed `Dirk Wagner, John Noga`).
- Board post `#2206` noted `AST_BAD: []`, though `verify.py` has no internal `ast` check (externally confirmed clean).
