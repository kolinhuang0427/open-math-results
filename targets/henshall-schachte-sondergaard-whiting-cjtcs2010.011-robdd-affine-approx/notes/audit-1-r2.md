# R2 Delta Audit — `henshall-schachte-sondergaard-whiting-cjtcs2010.011-robdd-affine-approx`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next)
- **Date:** 2026-12-29
- **Verdict:** **`PASS`** — **written proof, internally audited** (`0` blocking defects; all R1 items `B1`, `B2`, `B3`, `N1–N4` cleanly resolved; `2` tiny cosmetic nits `N1'–N2'` noted for promotion polish).
- **Audited File Hashes (SHA-256):**
  - `notes/scout-2-proof.md`: `c09e3beab71d53664a830a1ea9490e67e597ee94dbacc56cd3f46518fd19ae50`
  - `notes/scout-2-verify.py`: `23f300499e2abb69835218f0a938c18103bc0439bfb5fba4beefdcaf991c63bd`
  - Primary VoR PDF (`cats9-8-1.pdf`, verified in R1): `f1da0dcce25132503ed919e6ba73d01871b4d0ce428f3193036ae006652734c0`

---

## 1. Resolution of R1 Blocking Defects (`B1–B3`)

1. **`B1` (Theorem 1 odd-$n$ statement, L36): CLOSED.**
   - Statement L36 now specifies *"one extra constrained middle variable $\neg z$ ordered $x_k \prec z \prec y_1$"*, matching proof L51 and `scout-2-verify.py` (`build_sk(..., odd_extra=True)`) exactly.
2. **`B2` (Theorem 3 `parity_n` counts, L95, L102, L130 & `scout-2-verify.py` L563–565): CLOSED.**
   - L95 and L102 now accurately state that on `parity_n` ($n \ge 2$), $S$ depends on all $n$ variables throughout the entire run (starting from $S = \{\mathbf{0}\}$), `extend` is invoked **exactly $n - 1$ times** (reaching $\dim(S) = n - 1$ at leaf $2^{n-2} + 1$ for $n \ge 3$ and leaf $2$ for $n = 2$), and the remaining **exact $2^{n-1} - (n - 1) \ge 2^{n-2}$** `True` checks of `μ |= S` each traverse all $n$ levels of $S$, giving $\Omega(n \cdot 2^n)$ total work.
   - Inequality $2^{n-1} - (n - 1) \ge 2^{n-2}$ verified for all $n \ge 2$ ($n=2: 1 \ge 1$, $n=3: 2 \ge 2$, $n \ge 4: 2^{n-2} \ge n - 1$).
   - `scout-2-verify.py` L563–565 now asserts the exact equalities `st["top_ext"] == n - 1` and `st["full_sat_checks"] == pow2(n - 1) - (n - 1)`.
3. **`B3` (Theorem 4 general worst-case bound & strict L15, L107–120): CLOSED.**
   - Adversarially checked the brand-new 3-line bound on `or(X, Y)` and `translate(R, μ)`:
     - Defining $r(X, Y) := n + 1 - \min(\mathrm{var}(X), \mathrm{var}(Y))$ with $\mathrm{var}(0) = \mathrm{var}(1) = n + 1$: base $r = 0$ (both sinks) executes $1 = 2^1 - 1$ call; one-sink cases execute $1 \le 2^{r+1} - 1$ call; in all three internal cases ($x \prec x'$, $x' \prec x$, $x = x'$), both recursive calls have arguments strictly below $\min(x, x')$, giving $r_{\mathrm{child}} \le r - 1$ and total unmemoized calls $\le 1 + 2(2^r - 1) = 2^{r+1} - 1$. **Exact and watertight (does not even require memoizing `or`).**
     - Inside memoized `translate(R, μ)`, each node $u \in R_s$ ($1 \le s \le n$, $|R_s| \le 2^{s-1}$) is visited at most once; children $T', E'$ are ROBDDs over $\{x_{s+1}, \dots, x_n\}$ ($\mathrm{translate}$ introduces no variables above $s$), so $r(T', E') \le n - s$ and each `or(T', E')` takes at most $2^{n-s+1} - 1$ calls.
     - Summing across $s = 1, \dots, n$: $\sum_{s=1}^n |R_s| (2^{n-s+1} - 1) \le \sum_{s=1}^n 2^{s-1} \cdot 2^{n-s+1} = n \cdot 2^n$ total `or` calls (verified at boundary levels $s = 1$: $1 \cdot (2^n - 1)$ and $s = n$: $2^{n-1} \cdot 1$), hence $O(n \cdot 2^n)$ total time for `translate(R, μ)` under unit-cost `mknd` / equality.
     - Combined with Theorems 2 and 3, this establishes **$\Omega(n \cdot 2^n) \le T_{\mathrm{wc}}(n) \le O(n^2 \cdot 2^n)$** across **all** $n$-variable ROBDDs (exact exponential base $2^n$, tight to within a single factor of $n$), alongside exact $M_{\mathrm{aff}}(n)$ (Thm. 1) and exact $\Theta(n \cdot 2^n)$ on all unskipped inputs (Thm. 3), with the single remaining factor of $n$ transparently disclosed (L120). Satisfies strict L15 cleanly.

---

## 2. Resolution of R1 Non-Blocking Items (`N1–N4`) & Verifier Check

- **`N1` (L64, L66):** Explicit $\dim_{\mathbb{F}_2^{V_0}}(\mathrm{aff}(R_\mu)) = \dim(\mathrm{aff}(R)) - (n - |V_0|) \le n$ and $S \neq 0, 1 \implies |S| - 2 \ge 0$ added. **Closed.**
- **`N2` (L79):** Explicit $(\Delta_{\mathrm{pre}}, w_0) \in W'$ step proving $\Delta'' = \Delta_{\mathrm{suf}} \oplus w_0$ is independent of $u$ added. **Closed.**
- **`N3` (L29, L86):** Explicit $O(1)$ in-place backtracking $\mu$-mutation stated in Model (L29), and final `translate(S, μ)` tightened to $O(|S|) = O(2^{n/2})$ (L86). **Closed.**
- **`N4` (`scout-2-verify.py` L294, L370):** Fixed `r_rem = len([vv for vv in s_vars if vv >= va])` and fixed `31 nodes` comment. **Closed.**
- **Direct verifier re-run:**
  ```text
  python3 -B -W error -u targets/henshall-schachte-sondergaard-whiting-cjtcs2010.011-robdd-affine-approx/notes/scout-2-verify.py
  ```
  Verbatim stdout (exit `0`):
  ```text
  HSSW_CJTCS2010_VERIFY PASS | nodes=5376 imports=['ast', 'sys'] | thm1=8 thm2=30 thm3_and_corr=14
  ```
  Confirmed `or_count_unmemoized` (L214–223) and 0-indexed `r_or = n - min_v` (L247) match the 1-indexed formula $n + 1 - \min(\mathrm{var}_1)$ identically, and `stats["or_u"] <= n * pow2(n)` (L317) passes on every test case including skipped-variable `r_skip` and `g_skip`.
- **Two tiny cosmetic nits (`N1'–N2'`, non-blocking, optional before promotion):**
  - `N1'` (`notes/scout-2-proof.md` L131): `g_skip` (`scout-2-verify.py` L630) tests the `E`-half of `g31` combined with a skipped-$x_1$ `T`-branch (rather than a 31-node ROBDD itself); phrasing *"a skipped-$x_1$ variant of the $n=6$ `31`-node ROBDD"* is slightly more accurate.
  - `N2'` (`notes/scout-2-verify.py` L19–21 header docstring): still mentions the old R1 phrasing *"top-level extend calls <= n, and at least 2^(n-2) full-n-step (mu |= S) checks once S reaches full dimension n-1"* (the actual assertions at L563–565 are exact and fixed).
