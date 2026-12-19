# Blind Adversarial Pro Audit — `acll-2014-jumbled-indexing-superconstant`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, blind to author scratch notes)
- **Timestamp:** `2026-12-19T20:03Z`
- **Round:** 1
- **Verdict:** **`PASS`**

---

## 1. Primary-Source & `CHARTER.md` L15 Verification

- **Primary sources verified verbatim directly from cached LaTeX sources:**
  - `tools/.arxiv_cache/eprint/1405.0189/ver5.tex` (Amir–Chan–Lewenstein–Lewenstein, *ICALP 2014*): L42–44, L88–93, L165–185, and Theorem `thm:JI-Hardness` L316–328 match `TARGET.md` and `PROOF.md` verbatim.
  - `tools/.arxiv_cache/eprint/1502.05204/bsg__9_.tex` (Chan–Lewenstein, *STOC 2015*): `cor-jumble-offline` L1335–1343 ($\widetilde{O}(n^{2 - 2/(d+13)})$) and `cor-jumble-online` L1523–1532 ($\widetilde{O}(n^{2-\delta})$ prep, $\widetilde{O}(n^{2/3 + \delta(d+13)/6})$ query) match verbatim.
- **Exact-statement settlement (`CHARTER.md` L15):** Unconditionally settles the central open question of `ACLL14` (`ver5.tex` L88–93) in the standard $\Theta(\log n)$-bit Word RAM model (no fast matrix multiplication, no FFT):
  - **Theorem 1 ($r = 2$):** Deterministic worst-case preprocessing time & space $O(n^{1.9649})$ and deterministic worst-case query time $O(k\log n + n^{0.9618})$ (dense: $O(\sigma + k\log n + n^{0.9618})$) over arbitrary unbounded ordered alphabets $\Sigma$.
  - **Theorem 2 (General base $r$):** For every constant $\delta \in (0, 1)$, explicit $\sigma$-independent constants $(r(\delta), \eta(\delta), \varepsilon(\delta))$ give deterministic worst-case preprocessing $O(n^{2 - \varepsilon(\delta)})$ and query $O(k\log n + n^\delta)$ (dense: $O(\sigma + k\log n + n^\delta)$), breaking `CL15`'s $n^{2/3}$ online query floor already at $r = 4$ ($Q = O(k\log n + n^{0.61}) \ll n^{2/3}$).
  - **Corollary 3:** Resolves dense `ACLL14` in truly subquadratic preprocessing & truly sublinear query across all super-constant $\sigma = \omega(1)$ and all sublinear polynomial alphabets $\sigma = O(n^{1 - \delta_0})$, handles unbounded sparse queries for arbitrary $\sigma$, and beats `CL15` `cor-jumble-offline` for all constant $d \ge 44$ (sharp crossover: $2 - 2/57 > 1.9649 > P_{\mathrm{conv}} > 2 - 2/56$) and all $\sigma = \omega(1)$.
  - **Scope honesty:** Clearly states preprocessing is Monte Carlo randomized (deterministic worst-case time & space, unconditional 0% false positives with verified witness $(i^*, j^*)$, simultaneous omniscient-adaptive zero error w.p. $\ge 1 - n^{-c}$), and explicitly leaves deterministic preprocessing and all-occurrences `occ` reporting open.

---

## 2. Line-by-Line Mathematical Audit

1. **Section 1 & Lemma 1 (Prefix Hash & Uniform Prime Sampling):**
   - Rosser–Schoenfeld (1962) Cor. 3 ($\pi(2M) - \pi(M) > \frac{3M}{5\ln M} \ge \frac{M}{2\ln(2M)}$ for $M \ge 21$) + deterministic AKS primality testing in $K_{\mathrm{prime}}(M, \beta) = O(\log^2 n)$ trials gives exact uniform prime sampling conditioned on success, with failure prob $\le n^{-2c-6} < \frac{1}{16} n^{-c}$ for $n \ge 2$.
   - Over $\mathbb{F}_{Q_0}$ ($Q_0 > 64 n^{c+5} > 2n$), every nonzero prefix-difference discrepancy $\Delta \in [-2n, 2n]^{\sigma'}$ yields a nonzero polynomial $F_\Delta(X)$ of degree $\le \sigma' \le n$, so union bound over $(n+1)^4 \le 16 n^4$ quadruples yields $\Pr[\neg \mathcal{E} \mid Q_0] \le \frac{16 n^5}{64 n^{c+5}} = \frac{1}{4} n^{-c}$.
   - Distinctness of $H[0..n]$, absence of $i' \ge j'$ collisions under $\mathcal{E}$, and the $h_q = 0$ boundary case ($a_j + b_i \in [1, 2Q_0 - 1] \implies$ sole valid target is $Q_0$, handled explicitly in Step 4 L259) are all exact.
2. **Section 2 & Lemma 2 (Direct Trimmed Vector Convolution on $[r]^d$):**
   - Combinatorial inclusion–exclusion proof of $S(Z; A, B) = Z! \cdot \mathbf{1}[A + B = Z]$ (for $A + B \le Z$) and the $L_1$-norm sum-forcing argument ($\|a\|_1 = t_1, \|b\|_1 = t_2, \|z\|_1 = t_1 + t_2 \implies a_m + b_m = z_m$ coordinatewise) are exact.
   - Coordinate DP layers $F_j, G_j, H_j$ on $\mathcal{L}_{\le s}$ and query table $\mathcal{U}_{> s}(z)$ handle all $0 \le s \le t$ uniformly (including $s < t_1$ and $s < t_2$, via direct sparse lookup of $F_d(x) = f(x)$ on $\mathcal{U}_{> s}(z)$).
   - Bit-length bound $O(\log M_{\mathrm{val}} + d r \log r + \log N)$ is verified; in Lemma 4 ($d = O(\log n / \log r)$), the $\log r$ cancels $\ln \rho$, giving genuinely $O((c + r)\log n)$ bits $= O(1)$ machine words for every fixed $c, r$.
3. **Section 3 & Lemmas 3–4 (Dyadic Isolation & Unified 3SUM-Indexing Engine):**
   - Lemma 3 ($\ge 1/4$ for all $m \ge 1$) is verified rigorously via monotonicity on $[k, 2k-1]$, $u_7 = 5103/16384 > 1/4$, and $(15/8)(100/272)^2 = 9375/36992 > 1/4$ for $r^* \ge 3$.
   - Lemma 4 deterministic soundness ($\sigma(q') = 1 \land \tau(q') = 0 \implies$ exact unique $(a^*, b^*)$ over $\mathbb{Z}$ with $a^* = \mu_1(q')$) is exact.
   - Prime-divisor bound (4) ($\le 4(c+6)\ln n / p_0$ for $0 < |D| < 2 Q_0 \le 256 n^{c+5}$), bad-element Markov bound ($\mathbb{E} \le 4\binom{n}{2} \frac{4(c+6)\ln n}{p_0} \le \frac{1}{2} B_L \implies \Pr[> 8 B_L] \le \frac{1}{16}$), false-collision Markov bound ($\Pr[|L| > B_L] \le \frac{1}{4}$), 3-wise independence ($a' \not\equiv a^* \pmod p \implies \Pr[f(a') = x' \mid f(a^*)=x \land g(b^*)=y] \le 1/p_0$), subset & base-$r$ single-trial bounds (with $\binom{d+r-1}{r-1} \le (d+1)^{r-1}$ and $\rho^d < \rho^r \cdot 64(c+6) n^2 \ln n$), per-copy success $\ge \frac{1}{4}\cdot\frac{7}{16} = \frac{7}{64} > \frac{1}{10}$, and Chernoff trial-cap $T_{\max}$ (using exact uniform independence of $h_\ell(q')$, $e < 4$, and $6 \ln 2 > 4$) are all verified sound.
4. **Section 4 (Omniscient-Adaptive Zero Error & Deterministic Witness Verification):**
   - Step 6 ($0 \le i^* < j^* \le n$, $j^* - i^* = L$, and exact $k$-symbol count via two binary searches in `pos[r_t]` each, after merging duplicate sparse symbols if present) guarantees **unconditional 0% FP** on every coin outcome and every query.
   - Under preprocessing-only event $\mathcal{G}$ ($\Pr[\neg \mathcal{G}] \le \frac{3}{4} n^{-c} < n^{-c}$), any YES query submitted by an omniscient adaptive adversary hits at least one $q' \in A + B$, returns a sound candidate $(a^*, b^*)$ on its very first hit, and by $\mathcal{E}$ that first candidate is deterministically a true witness passing Step 6 (0% FN).
5. **Section 5 (Exact Exponent Proofs for Theorems 1–2 & Corollary 3):**
   - Theorem 1 ($D = 155$): exact integer-power identities for $2^{155 P_{\mathrm{conv}}}$, $2^{155 \mu_{\exp}}$, $2^{155 Q_2}$ verified with $P_{\mathrm{conv}} \in (1.9648, 1.9649)$ and $Q_2 \in (0.9617, 0.9618)$, absorbing all polylog factors and $O(\log\log n)$ rounding in $d$.
   - Theorem 2 (base $r$): $\rho > r$ and $\log_\rho r > 1/2$ for all $r \ge 2$, Hoeffding bound $\exp(-\eta^2 d / 2) < n^{-\eta^2 / \ln \rho}$, and stars-and-bars bound $\binom{d+\Delta}{\Delta} \le O(d) (e(1+\lambda)/\lambda)^{\lambda d}$ (monotonicity in $K$ absorbs $\Delta = \lceil \lambda d \rceil \le \lambda d + 1$) are all verified airtight.

---

## 3. Mechanical Verification Receipt

- **Author `verify.py` re-run:** `.venv/bin/python -B -W error -u targets/acll-2014-jumbled-indexing-superconstant/verify.py` → exit `0`, all 7 zero-float suites `PASS`.
- **External zero-float AST audit:** Checked `ast.Constant` (`float`/`complex`), `ast.Div`, and `float()`/`complex()` calls on `verify.py` → `[] [] []`.
- **Independent adversarial tests (auditor):**
  1. Unary text ($\sigma = 1$, max multiplicity $m = n = 12$) with $r = 2$ and $s_{\mathrm{trim}} = 1 < t_{\mathrm{param}} = 2$: 12/12 YES verified, 0% FP.
  2. End-to-end base $r = 4$ ($d = 4$, $t_{\mathrm{bal}} = 6$, $s_{\mathrm{trim}} = 2 < t_1$ possible, `mu_trials = 350`): 30/30 YES verified with exact witnesses, 0% FP.
  3. Exact integer certification of sharp Corollary 3(3) crossover: $P_{\mathrm{conv}} < 2 - \frac{2}{44+13}$ and $P_{\mathrm{conv}} > 2 - \frac{2}{43+13}$.

---

## 4. Non-Blocking Cosmetic Notes (For Optional Cleanup)

- `TARGET.md` L40 still contains earlier Gate 1 summary wording (`\beta \le 0.015`, `O(k + n^{0.965}) oblivious`) superseded by `TARGET.md` L53–55 and `PROOF.md` (which hold unconditionally for all $\sigma = O(n^{1-\delta_0})$ dense and arbitrary unbounded sparse with omniscient-adaptive zero error); safe to sync when `status: reported` is set.
- In Lemma 2 (`PROOF.md` L105), for general non-constant word width $\mathcal{W}$, the `H_d = F_0 G_0` multiplication takes $O(\mathcal{W}^2)$ schoolbook word ops (while the arithmetic-operation bound immediately following is exact, and in all theorems of this paper $\mathcal{W} = O(c + r) = O(1)$).
