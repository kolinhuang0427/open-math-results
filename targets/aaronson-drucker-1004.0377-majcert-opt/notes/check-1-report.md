# Independent Verification Report (`check-1`) — `aaronson-drucker-1004.0377-majcert-opt`

- **Verifier:** `check-1` (Flash), independent of author (`scout-6`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T01:07Z`
- **Primary source inspected:** Aaronson & Drucker, `arXiv:1004.0377v2` (`tools/.arxiv_cache/eprint/1004.0377/limadv-ARXIV-revd-9-30.tex`, §2 `Lemma~\ref{majcer}` L688–703, `Claim~\ref{heurpart}` L707–716, §9 Open Problems L3498–3504).
- **Verdict:** **PASS** (zero blocking defects; Theorems 1–3 and the exact `(2 + o(1)) n / log_2 c` asymptotic tradeoff are 100% sound and pass exact zero-float/zero-`Div` verification; scope boundaries on the real-valued `α`-tolerance question and prescribed `|S|` are honestly disclosed). Two tiny non-blocking clarity notes in Section 3.

## 1. Verbatim Statement Fidelity Check

- Matches `1004.0377v2` L688–703 and L3498–3501 verbatim.
- Separate real-valued majority-certificates `α`-tolerance question (`L3501–3504`) and fixed-large-`|S|` variant are explicitly listed as not claimed.

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/aaronson-drucker-1004.0377-majcert-opt/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; exact `int` and `Fraction`).
- **Command:** `.venv/bin/python -B -W error -u targets/aaronson-drucker-1004.0377-majcert-opt/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; thm1_tail_stage2_c3remark=OK, thm2_E0_E1_E2_all_bounds=OK, weighted_top_prefix=OK(t=1..19), thm3_exhaustive_n2_s1..4=OK
  ```
- Independently verified:
  1. **Theorem 1:** `ln 2 < 7/10`, `0.7 c + 2 <= 0.95 c < c` for `c >= 8`, exact binomial tail `<= (4/c)^{m/2} <= 2^{-(n+1)}`, Stage 2 halving on `n = 3, |S| = 8`, and Remark L49 (`c = 3, q = 3/10`).
  2. **Theorem 2:** Concavity check `1 - q >= 4^{-q}`, all parameter sanity and `E_0, E_1, E_2` exponential bounds across `n ∈ {64, 128, 256}` and `c ∈ {2, 8, 2^{n/8}}`, and the top-`(⌊t/2⌋ + 1)` weighted-majority lemma for `t = 1..19` with random positive `Fraction` weights.
  3. **Theorem 3:** Exhaustive check over all certificates of size `< s` on `n = 2, s = 1..4`.

## 3. Minor Non-Blocking Clarity Notes

1. **`PROOF.md` L41–44:** Note explicitly that `Pr[Bin(m, p_x) >= ⌈m/2⌉] <= Pr[Bin(m, q) >= ⌈m/2⌉]` by stochastic monotonicity (since `p_x <= q`).
2. **`PROOF.md` L49:** Mention explicitly that Stage 1 uses the exact `t = ⌈ln |S| / (-ln(1 - q))⌉` bound (rather than `⌈(1/q) ln |S|⌉`) to achieve `q > 1 - 2^{-1/(c-1)}`.
