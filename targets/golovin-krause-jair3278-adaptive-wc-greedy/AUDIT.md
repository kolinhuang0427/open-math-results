# Independent Adversarial Audit — `golovin-krause-jair3278-adaptive-wc-greedy`

- **Verdict:** `PASS` (Pass-2 verified after resolving all four Pass-1 nits in the standalone split target)
- **Target:** [TARGET.md](TARGET.md) — D. Golovin and A. Krause, *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*, *Journal of Artificial Intelligence Research* **42** (2011), 427–486 (`doi:10.1613/jair.3278`), Section 5.2.3 (p. 443); revised verbatim in `arXiv:1003.3967v5` (December 2017), `greedyAlgorithm.tex`, L659–663 — **Half 2 (greedy-policy clause)**.
- **Parent Target (kept open for Half 1):** [../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md](../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md) (`status: screened`).
- **Audited Artifacts:** [TARGET.md](TARGET.md) (52 lines), [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) (121 lines), and [verify.py](verify.py) (420 lines), checked independently against `arXiv:1003.3967v5` (`probstat.tex`, `termSubmodularity.tex`, `greedyAlgorithm.tex`, `stochasticCoverage.tex`, `activeLearning.tex`, `related-work.tex`, `appendix.tex`, `arxiv.tex`, `jair-adaptive.tex`, `jmlr2arxiv.sty`) and primary sources of subsequent papers.

---

## 1. Executive Summary & Split Eligibility

The uniform-prior $5^k$ counterexample family $\mathcal{I}_k$ in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) is **mathematically sound, cleanly refutes Half 2 (the greedy-policy clause) of Golovin and Krause (2011, 2017) Section 5.2.3**, and simultaneously proves that the $\ln(1/\delta)$ dependence in Golovin and Krause's worst-case greedy upper bound (Theorem 5.9 in the 2011 *JAIR* VoR / Theorem 14 in `arXiv:1003.3967v5`) is **asymptotically tight** ($\Omega(\ln(1/\delta))$) even for unit-cost, self-certifying, mutually independent, uniform-prior instances satisfying strong adaptive monotonicity, strong adaptive submodularity, minimal dependency, and worst-case submodularity.

The standalone split `golovin-krause-jair3278-adaptive-wc-greedy` is eligible and properly scoped:
- **Explicit primary-source sub-question:** Section 5.2.3 (`greedyAlgorithm.tex`, L659–663) explicitly asks *"and in particular whether the greedy policy has such an approximation guarantee"*, retained verbatim in the December 2017 revision `arXiv:1003.3967v5`.
- **Non-vacuous refutation:** Uses unit costs, a uniform prior ($p(\phi) = 5^{-k}$ on $\Phi_k$, or $5^{-(k+2)} > 0$ strictly everywhere on $O^{E_k}$), mutually independent items (Stochastic Set Cover, Section 6.1), fixed $Q/\eta = 2$, strict greedy margin $1/5$ (breaking all tie-breaking rules and every $\alpha$-approximate greedy policy with $1 \le \alpha < 6/5$), and ratio $(k+2)/2 = \Omega(\ln(1/\delta)) \to \infty$ (refuting the uniform-prior intuition in `greedyAlgorithm.tex`, L634–638).
- **Honest parent scoping:** [../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md](../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md) remains open (`status: screened`) for Half 1 (existence of *some* polynomial-time $\ln(Q/\eta)+1$ approximation on general non-worst-case-submodular adaptive-submodular self-certifying instances).

Pass-2 verified that all four Pass-1 nits were cleanly resolved in [TARGET.md](TARGET.md), [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), and target-local [verify.py](verify.py) with zero mathematical regressions.

---

## 2. Verbatim Statement & Primary-Source Definition Fidelity

Checked directly against `arXiv:1003.3967v5`:

1. **Verbatim open question (`greedyAlgorithm.tex`, L659–663):** Matches [TARGET.md](TARGET.md) and [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) verbatim.
2. **Meaning of "the greedy policy" (`greedyAlgorithm.tex`, L4–27, L59–60, L601–638):** Unambiguously refers to Golovin and Krause's conditional-expected-marginal-gain adaptive greedy policy $\pi_{\mathrm{greedy}}$ choosing $e^* \in \arg\max_{e \notin \mathrm{dom}(\psi)} \Delta(e \mid \psi)$, not the later worst-case-marginal-gain policy $\Delta_{\mathrm{wc}}$-greedy (Tang 2022; Yuan & Tang 2023).
3. **All hypotheses verified on $\mathcal{I}_k$:**
   - **Shared outcome space $O^{E_k}$ and $p(\phi) > 0$ (`probstat.tex`, L5–18):** Support $\Phi_k$ has uniform probability $p(\phi) = 5^{-k} = \delta > 0$; equivalently, assigning $e_0, e_1$ uniform independent outcomes in $O = \{0,1,2,3,4\}$ with constant coverage $C_{e_r}(o) = \{r\}$ yields $p(\phi) = 5^{-(k+2)} > 0$ strictly on all of $O^{E_k}$ with $\delta = 5^{-(k+2)}$ and identical objective values, conditional gains, $c_{\mathrm{wc}}$, $c_{\mathrm{avg}}$, and asymptotic tightness $\frac{k+2}{2} = \frac{1}{2\ln 5}\ln(1/\delta)$.
   - **Self-certification & minimal dependency (`greedyAlgorithm.tex`, L430–464; `prop:certifying`):** $f(E_k, \phi) = 2 = Q$, $\eta = 1$, and $f(A, \phi) = g(\{(x, \phi(x)) : x \in A\}) = |U(\psi)|$.
   - **AM, SAM, AS, SAS (`termSubmodularity.tex`, L160–210; `greedyAlgorithm.tex`, L470–530):** All four hold alongside pointwise monotonicity and pointwise submodularity.
   - **Worst-case monotonicity & worst-case submodularity (`arXiv:2210.13694v3`, `FINAL.tex`, L156–170):** $\Delta_{\mathrm{wc}}(t_i \mid \psi) = 0$ and $\Delta_{\mathrm{wc}}(e_r \mid \psi) = \mathbf{1}[r \notin U(\psi)]$, both nonnegative and non-increasing in $U(\psi)$.
   - **Unit costs, tie-breaking, and $\alpha$-approximate greedy (`greedyAlgorithm.tex`, L32–41):** Unit costs $c \equiv 1$; strict margin $1/5$ eliminates all tie-breaking sensitivity; ratio $6/5$ forces every $\alpha$-approximate greedy policy with $1 \le \alpha < 6/5$ to incur $c_{\mathrm{wc}} = k + 2$.

---

## 3. Line-by-Line Mathematical Verification

1. **Conditional expected marginal gain table (Section 3, Step 2):** Whenever $|U(\psi)| = 1$, the single covered element must have come from $e_0$ or $e_1$ already in $\mathrm{dom}(\psi)$, so the remaining deterministic item $e_r \notin \mathrm{dom}(\psi)$ has gain $1$ and unqueried traps have gain $3/5$. When $U(\psi) = \emptyset$, unqueried traps have gain $6/5$ and $e_0, e_1$ have gain $1$. When $|U(\psi)| = 2$, all gains are $0$.
2. **Exact costs of $\pi_{\mathrm{greedy}}$ and $\pi^*_{\mathrm{wc}}$ (Step 3):**
   - On $\phi^* = (3, \dots, 3, 0, 0)$, induction forces all $k$ traps to be queried first (by strict margin $1/5$), followed by $e_0, e_1$, giving $c_{\mathrm{wc}}(\pi_{\mathrm{greedy}}) = k + 2$.
   - Under any tie-breaking rule (deterministic, adaptive, or randomized), unqueried traps remain i.i.d. conditioned on $\psi_m$, giving
     $$c_{\mathrm{avg}}(\pi_{\mathrm{greedy}}) = \sum_{i=0}^{k-1}\left(\frac{2}{5}\right)^i + 2\left(\frac{2}{5}\right)^k = \frac{5}{3} + \frac{1}{3}\left(\frac{2}{5}\right)^k \le \frac{9}{5} < 2.$$
   - $\{e_0, e_1\}$ covers all realizations in 2 queries and no 1-query policy covers all realizations, so $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = 2$. Moreover, every policy $\pi$ with $c_{\mathrm{wc}}(\pi) = 2$ (deterministic or randomized) cannot start with a trap (which leaves $U = \emptyset$ on $\phi^*$, unrecoverable in one query) and after starting with $e_r$ cannot query a trap second (which fails on $\phi^*$), forcing $\{e_0, e_1\}$ on every realization and hence $c_{\mathrm{avg}}(\pi) = 2$.
3. **Analytic bounds & Theorem 5.9 / Theorem 14 consistency (Step 4):**
   - $e > 1 + 1 + 1/2 = 5/2 > 2 \implies \ln 2 < 1 \implies \ln(Q/\eta) + 1 = \ln 2 + 1 < 2$.
   - For all $k \ge 2$: $\frac{c_{\mathrm{wc}}(\pi_{\mathrm{greedy}})}{c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}})} = \frac{k+2}{2} \ge 2 > \ln(Q/\eta) + 1$, diverging as $\frac{1}{2\ln 5}\ln(1/\delta) + 1 = \Omega(\ln(1/\delta))$ (threshold $k \ge 2$ is sharp since $3/2 < \ln 2 + 1$ at $k = 1$).
   - $e \le 2 + \sum_{j \ge 2} 2^{-(j-1)} = 3 < 5 \implies \ln 5 > 1$, so $2(\ln(Q/(\delta\eta)) + 1) = 2(k\ln 5 + \ln 2 + 1) > 2(k+1) \ge k + 2 = c_{\mathrm{wc}}(\pi_{\mathrm{greedy}})$ for all $k \ge 1$.

---

## 4. Literature & Novelty Verification

Direct inspection of primary sources confirmed novelty and verified all author lists and DOIs:
- **Yuan & Tang** (*AAMAS* 2023, `arXiv:2210.13694v3`): analyzes $\Delta_{\mathrm{wc}}$-greedy $\pi^g$; its counterexample concerns pointwise vs. worst-case submodularity for $\pi^g$, not Golovin–Krause's expected-gain $\pi_{\mathrm{greedy}}$.
- **Tang** (*INFORMS Journal on Computing* 2022, `doi:10.1287/ijoc.2022.1239`, `arXiv:2107.11333`): worst-case/robust maximization; counterexample likewise concerns pointwise vs. worst-case submodularity for $\pi^g$.
- **Guillory & Bilmes** (*ICML* 2010, `arXiv:1002.3345`): hybrid worst-case greedy for Interactive Submodular Set Cover; does not refute Golovin–Krause's $\pi_{\mathrm{greedy}}$.
- **Hellerstein, Kletenik, & Parthasarathy** (*JAIR* **71**:347–370, 2021, `doi:10.1613/jair.1.12368`, `arXiv:2102.01149`): expected cost $c_{\mathrm{avg}}$ only.
- **Al-Thani, Cui, Harris, & Nagarajan** (*FOCS* 2024 / *Mathematics of Operations Research*, `doi:10.1287/moor.2024.0548`; building on earlier 3-author `arXiv:2208.08351v2` without Harris): $c_{\mathrm{avg}}$ and finite $p$-th moments ($p \ge 1$), not $c_{\mathrm{wc}}$.
- **Harris & Nagarajan** (`arXiv:2405.14995v1`, 2024): $1.3(1 + \ln Q)$ lower bound for $c_{\mathrm{avg}}$ (Theorem 40 of `arXiv:1003.3967v5`), not $c_{\mathrm{wc}}$.
- OpenAlex (2 queries) and targeted web searches found no prior refutation of Section 5.2.3's expected-gain greedy clause.

---

## 5. Computational Verification Audit

### 5.1 Target-Local Verifier ([verify.py](verify.py))

Audited all 420 lines of [verify.py](verify.py) (byte-identical to the Pass-1 audited verifier): pure exact `int` / `fractions.Fraction` arithmetic, AST self-audit banning floats/complex and `Div`/`FloorDiv`/`Mod`/`Pow`/bitwise operators, `signal.alarm(30)`, zero mocks. Executed `.venv/bin/python -u -B -W error targets/golovin-krause-jair3278-adaptive-wc-greedy/verify.py` across `PYTHONHASHSEED=1, 2, 3`; all exited `0` with zero warnings, zero `__pycache__`, and identical stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'fractions', 'itertools', 'signal', 'sys'] nodes=3202
UNIFORM_5K k=1 n_rlz=5 n_psi=24 n_ext=44 n_pairs=99 orders=2 AM=True AS=True SAM=True SAS=True CERT=True WC_SUBMOD=True MARGIN=1/5 GREEDY_WC=3 OPT_WC=2 WC_GREEDY_YT23=2 GREEDY_AVG=9/5
UNIFORM_5K k=2 n_rlz=25 n_psi=144 n_ext=384 n_pairs=1089 orders=4 AM=True AS=True SAM=True SAS=True CERT=True WC_SUBMOD=True MARGIN=1/5 GREEDY_WC=4 OPT_WC=2 WC_GREEDY_YT23=2 GREEDY_AVG=43/25
UNIFORM_5K k=3 n_rlz=125 n_psi=864 n_ext=3024 n_pairs=0 orders=12 AM=True AS=True SAM=True SAS=True CERT=True WC_SUBMOD=True MARGIN=1/5 GREEDY_WC=5 OPT_WC=2 WC_GREEDY_YT23=2 GREEDY_AVG=211/125
UNIFORM_5K_SIM k=4 n_rlz=625 GREEDY_WC=6 OPT_WC=2 GREEDY_AVG=1047/625
BOUNDS_CHECK e_lb=5/2>2 e_ub=3<5 RATIO_GT_LN2P1_FROM_K=2 AVG_LT_2_ALL_K=True THM59_CONSISTENT=True
ALL_GOLOVIN_HALF2_CHECKS_PASSED
```

### 5.2 Independent Full-Support Re-Implementation

An independent exact-`Fraction` check (`PYTHONHASHSEED=1`, `-u -B -W error`, `RC=0`) verified the full-support shared-outcome-space encoding $O^{E_k}$ ($p(\phi) = 5^{-(k+2)} > 0$ strictly everywhere on $\{0, 1, 2, 3, 4\}^{k+2}$) at $k = 1$ across all 216 partial realizations and 1,331 extension pairs, confirmed the sharp $\alpha = 6/5$ approximate-greedy threshold, and exhaustively enumerated all depth-2 decision trees proving every optimal worst-case policy has $c_{\mathrm{avg}} = 2$:

```text
INDEP_FULL_SUPPORT_O_Ek k=1 n_rlz=125 n_psi=216 pairs=1331 ALPHA_SHARP=6/5 ALL_OPT_WC_AVG_EQ_2=True
INDEP_GOLOVIN_AUDIT_OK
```

---

## 6. Pass-2 Resolution Verification (`PASS`)

Verified directly against all four Pass-1 nits:

1. **Coauthor & DOI accuracy ([COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), Section 4, items 2–3):** Fixed item 3 to credit all four authors (*Hessa Al-Thani, Yubing Cui, Blake Harris, and Viswanath Nagarajan*) for *FOCS* 2024 / *Mathematics of Operations Research* (`doi:10.1287/moor.2024.0548`), explicitly distinguishing the earlier 3-author preprint `arXiv:2208.08351v2` without Harris; also added verified `doi:10.1613/jair.1.12368` to item 2.
2. **Theorem-number disambiguation ([COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), Section 1 item 5, Section 2, Section 3; [TARGET.md](TARGET.md)):** Consistently distinguishes Theorem 5.9 (2011 *JAIR* VoR, pp. 442–443) from Theorem 14 (`arXiv:1003.3967v5`), consistent with citing Theorem 40 of `arXiv:1003.3967v5` in Section 4.
3. **Universal $c_{\mathrm{avg}}(\pi^*_{\mathrm{wc}}) = 2$ proof ([COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), Section 3, Step 3):** Complete proof added showing that every policy achieving $c_{\mathrm{wc}}(\pi) = 2$ must query $\{e_0, e_1\}$ on every realization and therefore satisfies $c_{\mathrm{avg}}(\pi) = 2$.
4. **Standalone split packaging & hygiene:** Target folder contains [TARGET.md](TARGET.md) (52 lines, balanced inline math, zero broken links), [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) (121 lines, balanced display and inline math, zero broken links, zero local-file URIs or non-canonical arXiv export URLs), and byte-identical target-local [verify.py](verify.py) passing `PYTHONHASHSEED=1, 2, 3` with zero `__pycache__`; parent [../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md](../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md) remains open (`status: screened`) for Half 1.
