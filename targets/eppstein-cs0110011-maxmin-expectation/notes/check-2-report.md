# Independent Verification Report (`check2b`): `targets/eppstein-cs0110011-maxmin-expectation/`

**Verdict: `PASS` (0 blocking defects, 0 math defects; 1 tiny 1-bit bound nit)**

- **Timestamp (UTC):** `2026-12-12T06:16Z`
- **Checker:** `check2b` (Flash), independent from-scratch verification without importing `verify.py`.
- **Target:** `NP`-completeness of **max-min expectation subset selection**, **max-min expectation binary selection**, and (via Corollary 2) exact **min-max expectation** subset and binary selection for **variable `d`** (`arXiv:cs/0110011v1` / *RSA* **21**(3–4):278–292, 2002).
- **Commands executed (both exit `0`, zero warnings, AST `FLOATS: []`, `DIVS: []`, zero cross-imports, strictly `int` + `fractions.Fraction`):**
  - `.venv/bin/python -B -W error -u targets/eppstein-cs0110011-maxmin-expectation/verify.py`
  - `.venv/bin/python -B -W error -u targets/eppstein-cs0110011-maxmin-expectation/notes/check-2-verify.py`

---

## 1. Verbatim Primary-Source & Input-Encoding Check (`tools/.arxiv_cache/eprint/cs_0110011/minx.tex`)

- **Abstract `L105–107`:** *"The max-min expectation problem is polynomially solvable for constant `d`; we leave open its complexity for variable `d`."* — Matches `TARGET.md` l. 17 verbatim.
- **§1 `L114–125` (exact input encoding):** `l_0 < l_1 < ... < l_{d-1}` specified in **binary**; `Pr{Y_i >= l_j}` (`1 <= j <= d-1`) specified as **ratios of integers**; `N` = total bit length. Note that §3 (`L530–536`) itself uses exponential-in-`n` binary levels `v^s = p^{-ns}`, confirming binary encoding of `l_j` is the exact model of the paper.
- **§1 `L138–141` (`lipositive`):** `l_0 >= 0` — satisfied (`l_0 = 0`).
- **§1 `L148–153` (`min-max` duality):** exact optimization equivalence via sign change; Corollary 2's shift `l'_j = l_{d-1} - l_{d-1-j}` also preserves `l'_0 = 0 >= 0` and strictly positive atoms.
- **§1 `L176–184`, `L195–200`, `L205–207` (`partsexpt`), §2 `L501–505`:** All quoted and applied accurately (`E[min_t X_t] = l_0 + ∑_{j=1}^{d-1} (l_j - l_{j-1}) ∏_t Pr{X_t >= l_j}`).
- **Scope (`CHARTER.md` L15):** Fully settles the exact complexity (`NP`-complete) of both max-min (and exact min-max) selection variants for variable `d` under the paper's exact binary-`l_j` / rational-`q_{i,j}` model; explicitly scopes out approximability/inapproximability and unary encoding.

---

## 2. Independent Mathematical & Mechanical Verification (`notes/check-2-verify.py`)

Line-by-line audit of `PROOF.md`:
- **§2 `NP` membership (`ll. 19–25`):** Exact integer inequality `b_T (l_0 B + ∑ (l_j - l_{j-1}) A_j ∏_{r ≠ j} B_r) >= a_T B` verified (including `d = 1` and negative `l_0`). Since `floor(log_2 b_{i,j}) + 1` bits encode `b_{i,j} >= 1`, `log_2 B <= N`, `log_2(max(1, A_j)) <= N`, `d <= N`, and `O(N)` bit-length per summand.
- **§2 Part 1 (`CLIQUE <=_m^p` Max-Min Subset Selection, `ll. 29–60`):**
  - Trivial cases (`k <= 0`, `k > n`, `m < C(k,2)`, `k = 1`) valid (`d = 1, l_0 = 0`, single atom `1`).
  - General case (`2 <= k <= n`, `m >= C(k,2) >= 1`): `Δ >= 1`, `0 <= s <= n - 1` (since some vertex attains `Δ`), `d = 1 + m + s <= m + n <= n(n+1)/2 = O(n^2)`.
  - Strictly increasing `0 = l_0 < l_1 < ... < l_{d-1}` with `l_{d-1} <= d * n * 3^{kd}` -> `O(kd + log n) = O(n^3)` bits per `l_j`, `O(d) = O(n^2)` bits per `q_{i,j} ∈ {2/3^{j+1}, 1/3^j}` (`O(n^5)` total output bits, polynomial time!).
  - Strictly decreasing `1 > q_{i,1} > ... > q_{i,d-1} > 0` and strictly positive atoms (`>= 2/3` at `l_0`, `>= 1/3^{j+1}` at `l_j`, `>= 2/3^d` at `l_{d-1}`).
  - Exact identity verified: `3^{kj} · 3^{-kj} = 1`, `C = m + ∑(Δ - deg(v)) = nΔ - m`, `E[min_{i ∈ S} Y_i] = C - kΔ/3 + |E(G[S])|/9`, `T > 0` (since `2m <= nΔ ⇒ C >= nΔ/2 > nΔ/3 >= kΔ/3`), `T <= l_{d-1}`, and `E[min] >= T ⇔ |E(G[S])| = C(k, 2)`.
- **§2 Part 2 (`MAX-CUT <=_m^p` Max-Min Binary Selection, `ll. 64–82`):**
  - Trivial cases (`K <= 0`, `K > m`) valid; general case `1 <= K <= m` implies `n >= 2`, `d = 1 + 2m = O(n^2)`, `l_{2m} < 2 · 3^{2nm}` (`O(nm) = O(n^3)` bits per `l_j`, `O(m) = O(n^2)` bits per `q_{i,s,j}`, `O(n^5)` total output bits).
  - Strictly decreasing `q_{i,s,j}` and strictly positive atoms at all `2m + 1` levels.
  - Because `u_r ≠ v_r`, cut edges yield `{c_{2r-1}, c_{2r}} = {0, 2}` (`1 + 4/9 = 13/9`) and non-cut edges yield `(1, 1)` (`2/3 + 2/3 = 12/9`), giving exact `E[min_i Y_{i, χ(i)}] = (12m + |CUT_G(χ)|)/9`, `OPT ∈ [(25/18)m, (13/9)m]`, `T > 0`, `T <= l_{2m}`.
- **§3 Corollary 2 (`Min-Max`, `ll. 86–90`):** Exact `l'_j = l_{d-1} - l_{d-1-j}`, `q'_j = 1 - q_{d-j}`, `T' = l_{d-1} - T`, preserving `l'_0 = 0` and strictly positive atoms; `E[max_t Y'_t] = l'_{d-1} - ∑_{j=1}^{d-1}(l'_j - l'_{j-1}) ∏_t (1 - q'_{t,j}) = l_{d-1} - E[min_t Y_t]`.

Output of `notes/check-2-verify.py` (exit `0`):
- **`test_part1_clique`:** `19/19` graphs (incl. regular `s=0`, disconnected + isolated vertex, `K_1..K_4`, `C_4, C_5`, `P_3`, `K_{2,3}`, `K_{3,3}`, all trivial cases), `84` subsets exact, `29` **literal `d^k` product-space** sums (`k=2, 3`), negative `l_0 = -5` & `d = 1` NP-verifier sanity checks, and Corollary 2 Min-Max check!
- **`test_part2_maxcut`:** `18/18` graphs (incl. `edge`, `P_3`, `C_3, C_4, C_5`, `K_4`, `K_4-e`, `K_{2,3}`, disconnected, `K_5`, trivial `K<=0 / K>m`), `300` assignments exact, `28` **literal `d^n` product-space** sums (`n=2, 3`), `OPT ∈ [(25/18)m, (13/9)m]`, exact integer NP-verifier, and Corollary 2 Min-Max check!
- **`test_bit_lengths`:** `K_{20}` subset (`k=10, 20`): `d=191`, `max_l_bits=6,023`, `max_q_den <= 3^d`; `K_{12}` binary: `d=133`, `max_l_bits=2,511`, `max_q_den <= 3^{2m+1}`; both satisfy `0 < T <= l_{d-1}` and exact polynomial upper bounds.

---

## 3. Minor Non-Blocking Nit

1. **`PROOF.md` l. 23:** Writes `log_2 |l_j - l_{j-1}| <= N`; in a general `NP` instance where `l_j` and `l_{j-1}` could have opposite signs, `|l_j - l_{j-1}| <= |l_j| + |l_{j-1}| <= 2^{N+1}`, so `log_2 |l_j - l_{j-1}| <= N + 1` (still `O(N)`).

**Recommendation:** Ready for blind Pro adversarial audit once `@watch2b` clears Gate 2.
