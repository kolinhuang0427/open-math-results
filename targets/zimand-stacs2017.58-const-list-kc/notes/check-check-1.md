# Gate 1 Independent Verification — `zimand-stacs2017.58-const-list-kc`

**Verdict: PASS** (0 blocking defects; 3 tiny non-blocking nits)

## 1. Hygiene & Local Dedup
- Checked `targets/zimand-stacs2017.58-const-list-kc/`: contains `TARGET.md`, `PROOF.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`.
- Local dedup clean (only unrelated `zimand-1006.1315-*`, `zimand-1206.5184-*`, `zimand-stacs2009.1812-*`).

## 2. Primary Source Verification
- Downloaded OA VoR PDF `LIPIcs.STACS.2017.58.pdf` (12 pp., 465 KB, CC-BY) and extended arXiv PDF `arXiv:1609.05984v4` (18 pp., 194 KB, dated July 11, 2018) to verifier scratch. (`mdpi.com` returned a 408 B HTML response for `Axioms 2021`, so it was not bypassed; `arXiv:1609.05984v4` matches the *Axioms 2021* statements and retraction note.)
- Verified verbatim open problems:
  - *STACS 2017*, §1, p. 58:2 (after Theorem 2): *"Further reducing the list size remains an interesting open question. We could not establish a lower bound, and, as far as we currently know, it is possible that even constant list size may be achievable."*
  - *arXiv:1609.05984v4*, §1, p. 3 (after Theorem 1.1 & Note correcting *STACS 2017* Theorem 1 from `C(x) < |x|` to `C(x) < |x| - log log |x| - O(1)`): *"Whether the bound $C(x) < |x| - \log\log|x| - O(1)$ can be improved remains open."* and (after Theorem 1.2): *"Further reducing the list size remains an interesting open question. We could not establish a lower bound, and, as far as we currently know, it is possible that even constant list size may be achievable."*
- Verified `STACS 2017` §1 p. 58:3 setup for plain Kolmogorov complexity `C(x)` and universality `M(p) = U(t(p))`, `|t(p)| <= |p| + O(1)` (matching `PROOF.md` §1 verbatim), and verified **Appendix A** against `STACS 2017` Definition 4, Lemma 5(a), and Lemma 7 (pp. 58:5–58:6): `|S|/|R_n| <= delta^3/2` and `|1 - |S|/|R_n|| <= delta^2` yield `2 <= 2 delta^2 + delta^3`, false for `delta in (0, 1/2]` (`5/8 < 2` at `delta = 1/2`).

## 3. Hand Audit & Clean-Room Check (`scratch/check_zimand17.py`)
- **Line-by-line mathematical audit of `PROOF.md` (248 lines):**
  - **Lemma 2 (purely rational bounds):** $j! \ge 2^{j-1}$, $(1+1/b)^b < 3$, $b^b \le 3^b b!$, $\binom{a}{b} \le (3a/b)^b$ — all exact.
  - **Lemma 4 (existence of `(n, q)`-good graph):** For $q \ge 1, n \ge n_0(q)$, $V_{\mathrm{sz}} \ge 64d > d+1$ and $2^{n-q-5} \ge 4$. For each $1 \le K \le 2^{n-q-5}$, $s = \lfloor K/2^q \rfloor + 1$ satisfies $1 \le s \le K$ and $rs > mK$. Hypergeometric identity and factor bound $\frac{K'-i}{V_{\mathrm{sz}}-1-i} < \frac{K}{V_{\mathrm{sz}}}$ are exact, giving eq. (1) $\Pr[|G(u)\cap B| \ge r] \le (3\cdot 2^q/\alpha)^r$. Mutual independence of $G(u)$ across fixed $S$ gives exponent $rs > mK$ with base $\le 3/32 < 1/8$. The $\alpha^K$ in $\binom{V_{\mathrm{sz}}}{K}\binom{K}{s} \le (6\alpha)^K$ cancels $\alpha^{-mK}$, yielding $[18\cdot 2^q (3\cdot 2^q/\alpha)^{m-1}]^K \le [2^{q+5-3(m-1)}]^K \le 4^{-K}$. Summing over $K$ gives $< 1/3 < 1$. Lex-first $G_{n,q}$ is computable by finite exhaustive search. Exact.
  - **Section 4 & Lemma 5 (`enc`, machine `M`, compression):** Prefix-free `enc(q) = 0^{L-1} 1 b` has length $2L = 2\lfloor\log_2(q+1)\rfloor + 2$ and parses uniquely. Machine `M` depends only on `U` (no circularity with $q_0 = 2c_U + 32$). For $q \ge q_0, k \ge q$, $|B_k| \le |\{0,1\}^{\le k}| = 2^{k+1}-1$ (disjoint union across all $n' \ge n_{\min}$ — no extra factor of $n$ lost!), and every nonempty $B_{n',k}$ has $|B_{n',k}| < 2^{n'-q-5}$, giving $|D_{k,q}| \le 2^{-q}|B_k| < 2^{k+1-q}$. Monotone growth of $E_{n'}$ ensures $L_{\mathrm{emit}}$ enumerates $D_{k,q}$ exactly without duplicates, and $s$ has length $k+1-q \ge 1$. For $q \ge 2c_U+32$, $L \ge 6$, $2^{L-1} \ge 4L \implies 4L \le q+1 \implies 2(q - 2L - 1 - c_U) \ge 29$, so $C(u) \le k - 15 < k$. Exact.
  - **Section 5 (Theorem 1):** For $\delta \in (0,1)$, both Case A ($n < n_0(q)$) and Case B ($n \ge n_0(q)$) satisfy distinctness, exact length $n$, $|f(x,\delta)| < 64d < 64(q_0+5+\log_2(1/\delta)) 2^{2q_0}/\delta^2 = O_U(\log(2/\delta)/\delta^2)$, $x \notin f(x,\delta)$ for $n \ge n_0(q)$, and strictly more than $(1-\delta)|f(x,\delta)|$ outputs with $C(y) > C(x)$ whenever $C(x) \le |x|-q-6$ (incl. subcase $0 \le k < q$ where $|B_{n,k}| < 2^q \implies \mathrm{BAD} = \emptyset$, and subcase $k \ge q$ via Lemma 5(2)). Also $C(x) < |x| - \log_2(1/\delta) - (q_0+6) \implies C(x) \le |x|-q-6$. Exact.
- **Clean-room verifier (`scratch/check_zimand17.py`):** Checked Lemma 2, **exact hypergeometric probabilities** (not only inequalities!) and full union-bound arithmetic for $q = 1$ ($N = 1024$) and $q = 2$ ($N = 8192$) plus exponent checks for $q = 1..200$, prefix-freeness and decoding of `enc`, Lemma 5 induction/margin bounds for $c_U = 0..59$, online monotone emission equivalence on a random `N=1024, d=16, r=8` graph, Theorem 1 exact rational bounds across rational $\delta = a/b \in (0,1)$, and Appendix A bug inequality.
- Executed `.venv/bin/python -B -W error -u scratch/check_zimand17.py` (exit `0`):
  ```
  LEMMA2_OK
  LEMMA4_EXACT_OK
  ENC_AND_LEMMA5_OK bad_count= 0
  THEOREM1_AND_APP_A_OK
  CLEAN_ROOM_ZIMAND17_ALL_OK
  ```

## 4. Audit & Execution of Finder's `verify.py`
- Read `targets/zimand-stacs2017.58-const-list-kc/verify.py` (245 lines) in full.
- External AST audit:
  - `IMPORTS: ['itertools.combinations', 'math']`
  - `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`
  - `FDIVS: [15, 63, 83, 201, 100]` (all exact integer `//` floor divisions: `(a+b-1)//b`, `(q+9)//3`, `k_max//2`, `r//2`, `k//2`).
- Executed `.venv/bin/python -B -W error -u targets/zimand-stacs2017.58-const-list-kc/verify.py` (exit `0`):
  ```
  ALL CHECKS PASSED (exact integer arithmetic, zero floats, zero divisions)
  ```

## 5. Non-Blocking Nits
- `PROOF.md:27` (parenthetical for `δ ≥ 1`): at `δ = 1`, `f(x, 1) := {x}` gives fraction `0`, which satisfies `≥ 1 - δ` (`0 ≥ 0`) rather than *strict* `> 1 - δ` (`0 > 0`). (Item 2 itself only quantifies over `δ ∈ (0, 1)`; setting `f(x, 1) := f(x, 1/2)` fixes strictness at `δ = 1` too.)
- `PROOF.md:149` (step 3 of `M`): does not explicitly reject `q == 0` (harmless since Lemma 5 only invokes `M` on `q ≥ q_0 ≥ 32 ≥ 1`).
- `verify.py:1,241`: writes "division-free" despite 5 exact integer `//` floor divisions (zero true-div `/`, zero floats).

## 6. Residuals for Gate 2 / Gate 3
- Direct OA verification of `Axioms 2021` `10.3390/axioms10040334` PDF (if accessible via alternate mirror) and full post-2017 / post-2021 novelty check for constant-size list approximation for increasing plain Kolmogorov complexity / `|x| - O_delta(1)` threshold. (Routed to `watch-4`.)
