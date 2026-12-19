# Independent Verification Report (`check-1`) — `rampersad-2009-unique-catenation-sc`

- **Verifier:** `check-1` (Flash), independent of author (`scout-3`). Author's `verify.py` and author scratch `.py` scripts in `notes/` were **not** read.
- **Timestamp (UTC):** `2026-12-12T22:30Z`
- **Primary sources inspected:**
  - `TR-20071222-1` (Dec 2007 TR version of *TCS* 410 (2009):2431–2441): `targets/rampersad-2009-unique-catenation-sc/notes/TR-20071222-1.txt` (lines `87–89`, `557–576`, `1333–1338`).
  - Gao–Moreira–Reis–Yu, `arXiv:1509.03254v1` (2015): `tools/.arxiv_cache/eprint/1509.03254/individual_operations.tex` (lines `1464–1467`).
  - Jirásková–Okhotin, `hal-01905641v1` (Oct 2018): `targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt` (lines `802–806`).
- **Verdict:** **PASS** (zero quantifier/hypothesis drift; exact zero-float verifier checks Cases 1, 2, `n = 1` boundaries, 1,895 brute-force `L_1 ◦ L_2` word checks, all constructive reachability & distinguishing words, and unary alphabet-LB non-reachability). One minor verbatim-quote wording nit on `Def. 1` noted below.

## 1. Verbatim Statement Fidelity Check

| Item | Primary source location | `TARGET.md` match | Notes |
|---|---|---|---|
| Definition 1 (`L ◦ R`) | `TR-20071222-1.txt` L87–89 | Mathematically identical; minor quote-wording mismatch | TR reads: *"we understand the set $L \circ R = \{w \mid w = uv, u \in L, v \in R, \text{ and this factorization is unique}\}$."* `TARGET.md` L30 paraphrases inside the blockquote (*"language of all words that can be factorized in a unique way..."* and `∃! (u,v)`). Minor wording fix recommended for `@scout-3`. |
| Theorem 2 | `TR-20071222-1.txt` L557–558 | Exact verbatim match | Upper bound `m 3^n - k 3^{n-1}` for input DFAs of sizes `m, n` with `k = |F_1|`. No restriction on `|F_2|` or `|Σ|` (`PROOF.md` attains sharpness with `|F_2| = 1`). |
| Section 7 bullet 4 | `TR-20071222-1.txt` L1333–1336 | Exact verbatim match | Asks to prove sharpness of Theorem 2. Note bullet 5 (`L1337–1338`, page-19 binary candidates) and bullet 6 (unique star Theorem 3) are explicitly disclaimed as out of scope in `TARGET.md` L54. |
| `arXiv:1509.03254v1` | `individual_operations.tex` L1464–1467 | Exact verbatim match | Uses `$f_1$` for `$k$`. |
| `hal-01905641v1` | `hal2018.txt` L802–806 | Exact verbatim match | States the `k = 1` bound `m 3^n - 3^{n-1}` (attained by Case 1 over **3 letters** for all `m >= 2, n >= 2`). |

**Parameter regime & quantifier check:** Complete coverage of all valid minimal complete DFA triples `(m, k, n)` with `L_1 ≠ ∅` (`m >= 2, n >= 2, 1 <= k <= m - 1`; `m = k = 1, n >= 2`; `m = k = n = 1`; and sharper tight bound `2m - k + 1 < 3m - k` for `m >= 2, n = 1, 1 <= k <= m - 1`). Excluded trivial cases `k = 0` (`m = 1, L_1 = ∅, sc = 1`) and `k = m >= 2` (non-minimal `A_1`) are explicitly documented in `PROOF.md` L25. Note `PROOF.md` Section 4.2 alphabet lower bound (`|Σ|(m-k) >= k` if `q_{0,1} ∉ F_1`, `>= k - 1` if `q_{0,1} ∈ F_1`) holds for arbitrary `|F_2| >= 1`.

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/rampersad-2009-unique-catenation-sc/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; exact BFS + Moore partition-refinement minimization).
- **Command:** `.venv/bin/python -B -W error -u targets/rampersad-2009-unique-catenation-sc/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float check OK; case1=15 (incl. (3,1,4)=216, (5,2,3)=117, (5,4,2)=33), case2=3 (n=2..4), n1_boundary=11, bf_words_checked=1895, alpha_lb_unary_check=OK
  ```

What was independently verified:
1. **Case 1 (`15` triples: all `2 <= m <= 4, 1 <= k <= m-1, 2 <= n <= 3`, plus `(3,1,4)=216`, `(5,2,3)=117`, `(5,4,2)=33`):** Minimality of `A_1, A_2`, exact reachability and Moore minimization `sc = m 3^n - k 3^{n-1}`, every constructive reachability word (Sec. 2.2), and every pairwise distinguishing word (Sec. 2.3) for all `|Q_C| <= 120`.
2. **Case 2 (`m = k = 1, n = 2, 3, 4`):** Minimality of `A_1, A_2`, exact `sc = 2 · 3^{n-1}`, every constructive reachability word `f_1^{v_1}...f_{n-1}^{v_{n-1}} a^{v_0-1}`, and every pairwise distinguishing word (Sec. 3).
3. **`n = 1` boundary (`11` cases: `(1,1,1)` and all `2 <= m <= 5, 1 <= k <= m-1`):** Exact `sc = 2` for `(1,1,1)` and `sc = 2m - k + 1 < 3m - k` for `m >= 2`.
4. **Direct `Definition 1` brute-force language check (`1,895` words):** Verified `L(C) = L(A_1) ◦ L(A_2)` directly from unique factorizations `w = uv` across Cases 1, 2, and `n = 1`.
5. **Alphabet lower bound check:** Exhaustively checked all unary (`|Σ| = 1`) complete DFA pairs with `m = 3, k = 2, n = 2, q_{0,1} ∉ F_1` (all `|F_2| >= 1`): none reaches `3·9 - 2·3 = 21` (since `1 < ceil(2/1) = 2`).

## 3. Minor Non-Blocking Note

- Align `TARGET.md` L30 blockquote strictly to `TR-20071222-1.txt` L87–89 wording (mathematically equivalent; no proof impact).
