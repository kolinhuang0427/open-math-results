# Independent Adversarial Audit — `fortnow-2009-disjnp-measure-oracle` (`audit-2`)

- **Auditor:** `audit-2` (independent adversarial Pro audit)
- **Date (UTC):** `2026-11-29T16:33Z`
- **Target:** [`TARGET.md`](TARGET.md) | [`PROOF.md`](PROOF.md) | [`verify.py`](verify.py) | [`notes/check-check-1.md`](notes/check-check-1.md) | [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md)
- **Primary Source Inspected Directly:** `tools/.arxiv_cache/eprint/0902.2674/{section2.tex,section5short.tex,section6short.tex}` (`arXiv:0902.2674v4`, *STACS 2010*, pp. 395–404) and `tools/.arxiv_cache/eprint/0902.2674v2/section6.tex` (Lance Fortnow, Jack H. Lutz, and Elvira Mayordomo, *"Inseparability and Strong Hypotheses for Disjoint NP Pairs"*, *Theory of Computing Systems* **51**(2):229–247, 2012, `DOI:10.1007/s00224-011-9326-7`, Conjecture 6.6).
- **Verdict:** **PASS** — Ready for independent **Gate 3 novelty** (within 1 hour of report).

---

## 1. Primary-Source Statement Faithfulness & Scope Verification

Verified verbatim against `tools/.arxiv_cache/eprint/0902.2674/{section2.tex,section5short.tex,section6short.tex}` and `0902.2674v2/section6.tex`:

1. **Exact Conjecture Matched Verbatim (`section6short.tex` L54–70; `0902.2674v2/section6.tex` L163–180; *TOCS* Conjecture 6.6):**
   > **Conjecture.** There exists an oracle $H$ relative to which $\mu(\mathrm{NP}\mid\mathrm{EXP}) \neq 0$ but $\mu(\mathrm{disjNP}\mid\mathrm{disjEXP}) = 0$.
   > *(Followed by their proposed candidate oracle $H = K \oplus R$, where $K$ is $\mathrm{PSPACE}$-complete and $R$ is a random oracle.)*
2. **Exact Definitions Matched (`section2.tex` L36–63, `section5short.tex` L7–92):**
   - Standard length-lexicographic enumeration $s_0, s_1, \dots$ with $\mathrm{ind}(0^n) = 2^n - 1$.
   - Exact rational-valued $t(N)$-computable martingales (`section2.tex` L46–48): $\mathrm{p}$-computable ($N^{O(1)}$) and $\mathrm{p}_2$-computable ($2^{(\log_2 N)^{O(1)}}$).
   - Disjoint pair encoding $T[N] \in \{-1, 0, 1\}$ (`1` for $A$, `-1` for $B$, `0` for $\overline{A \cup B}$) and pair-martingale conservation $d(w) = \frac{1}{4}d(w0) + \frac{3}{8}d(w1) + \frac{3}{8}d(w(-1))$.
   - $\mu(\mathrm{NP}^H \mid \mathrm{EXP}^H) \neq 0 \iff \mu_{\mathrm{p}_2}^H(\mathrm{NP}^H) \neq 0$ (since $\mathrm{NP}^H \subseteq \mathrm{EXP}^H$), and $\mu_{\mathrm{p}}^H(\mathrm{disjNP}^H) = 0 \implies \mu_{\mathrm{p}_2}^H(\mathrm{disjNP}^H) = 0 \iff \mu(\mathrm{disjNP}^H \mid \mathrm{disjEXP}^H) = 0$.
3. **Result Proved (`Corollary 5.1`):** Proves Conjecture 6.6 affirmatively for the exact candidate oracle $H = K \oplus R$ ($K = \mathrm{TQBF}$, Lebesgue-almost every $R$), with a self-contained supermartingale proof of Part I ($\mu(\mathrm{NP}^{K\oplus R} \mid \mathrm{EXP}^{K\oplus R}) \neq 0$) and a single $O(N^2)$-time ($\mathrm{p}^{K\oplus R}$-computable) pair martingale for Part II ($\mu_{\mathrm{p}}^{K\oplus R}(\mathrm{disjNP}^{K\oplus R}) = 0$).

---

## 2. Adversarial Step-by-Step Mathematical Audit of `PROOF.md`

### 2.1 Part I: $\mu(\mathrm{NP}^{K\oplus R} \mid \mathrm{EXP}^{K\oplus R}) \neq 0$ a.s. (`Lemma 3.1`, `Theorem 3.2`, L39–106)
- **Lemma 3.1 (Witness Count & Prefix-Free Language $L_{R, k}$):**
  - $M_{k,n} = \sum_{j=1}^L \lfloor 2^{L-j}/j \rfloor$ ($L = n^{k+1}$) satisfies $2^L \ln 2 - L - 1 \le M_{k,n} \le 2^L \ln 2 < 2^L$ (tail $\le \frac{1}{L+1} \le 1$, at most $L$ floor losses $< 1$), computable in $O(L^3) = \mathrm{poly}(n)$ time.
  - $\langle x, y, i \rangle_k = \mathrm{pf}(x) \cdot \mathrm{bin}_L(y) \cdot \mathrm{bin}_{\lceil\log_2(L+1)\rceil}(i)$ is injective (aligned 2-bit scan recovers $x$, hence $n, L$, then $y$ and $i$) with length $O(n^{k+1})$, yielding pairwise disjoint blocks $B_x$ and $L_{R,k} \in \mathrm{NP}^{K\oplus R}$.
  - **Lemma 3.1(3) bias bound:** For $u = 2^{-L} \in (0, 1/2]$, $-u - u^2 \le -u - \frac{u^2}{2(1-u)} \le \ln(1-u) \le -u$, and both exponents $\ln 2 - u K$ and $\ln 2 - u K - u^2 K$ lie in $[-\eta, \eta]$ with $\eta = (L+2+t)u \le \frac{1}{2}$, where $e^\eta - 1 \le \frac{3}{2}\eta \le 2\eta$ and $1 - e^{-\eta} \le \eta \le 2\eta$, giving $|(1-u)^K - \frac{1}{2}| \le \eta$. Verified.
- **Theorem 3.2 (Adaptive Query Filtration & Stopped Supermartingale):**
  - **Step 1 (Wrapper $\widetilde{d}^{K\oplus R}$):** Produces a valid nonnegative martingale with $\widetilde{d}(\lambda) = 1$ (so $0 \le \widetilde{d}(w) \le 2^{|w|}$ deterministically, ensuring $L^1$ integrability $\mathbb{E}[Z_{N_0}] \le 2^{N_0} < \infty$ for Doob's theorem) and preserves unboundedness whenever $M_d^{K\oplus R}$ is a valid martingale with $M_d^{K\oplus R}(\lambda) > 0$.
  - **Step 2 (Filtration $\mathcal{F}_N$):** Indexed precisely: $\mathcal{F}_0$ reveals $R$ outside $\bigcup B_x$ and runs $M_d(\lambda), M_d(0), M_d(1)$ ($\le 3 T_k(1)$ queries); $\mathcal{F}_{M+1}$ reveals $B_{s_M}$ (disjoint from $B_{s_N}$ for $M < N$) and runs $M_d(L_{R,k}[0..M]0), M_d(L_{R,k}[0..M]1)$ (length $M+2$, so across $\mathcal{F}_0 \dots \mathcal{F}_N$ total queries $\le 3 T_k(1) + \sum_{j=1}^N 2 T_k(j+1) \le 3(N+1)(2^{(n+1)^k} + k)$ since $2^n \le N+1 < 2^{n+1} \implies \lceil\log_2(N+1)\rceil \le n+1$). All three quantities $\widetilde{d}(w), \widetilde{d}(w0), \widetilde{d}(w1)$ for $w = L_{R,k}[0..N-1]$ are $\mathcal{F}_N$-measurable.
  - **Step 3 (Chronological Touched-Witness Bound):** Conditioned on $R$ outside $\bigcup B_x$, the generation of $\mathcal{F}_N$ is a finite deterministic decision tree. Immediately prior to the first query touching the $j$-th distinct witness $y_j$ of $B_{s_N}$, the transcript prefix $\tau_j$ uniquely determines $y_j$ and has queried zero bits of $y_j$, so $\Pr[E_{N, j} \mid \tau_j] = 2^{-L}$ and summing over disjoint decision-tree nodes gives $\Pr[E_{N, j}] \le 2^{-L}$, hence $\mathbb{E}[p_{\mathrm{hit}}(\mathcal{F}_N)] = \Pr[G_N] \le Q(N) 2^{-L}$. Adaptive query correlation cannot inflate this bound.
  - **Step 4 (Stopped Supermartingale):** On $\{N < \tau\}$, $G_N$ and $U_N$ depend on disjoint witness index sets ($T_N$ vs. $\{0,\dots,M_{k,n}-1\}\setminus T_N$) and are conditionally independent given $\mathcal{F}_N$; Lemma 3.1(3) gives $|q_N - \frac{1}{2}| \le 2 \cdot 2^{-L/2}$, yielding $\mathbb{E}[\widetilde{d}(L_{R,k}[0..N]) \mid \mathcal{F}_N] \le (1 + 4\cdot 2^{-L/2})\widetilde{d}(w)$. Hence $Z_N$ is an $L^1$ nonnegative supermartingale, boundedness of $C_{N_0}$ follows from L88, $\Pr[\tau < \infty] \to 0$ as $N_0 \to \infty$ (verified $|s_M| \ge \lfloor\log_2 N_0\rfloor$ for $M \ge N_0$), and countable intersection over $(M_d, k)$ proves $\mu(\mathrm{NP}^{K\oplus R} \mid \mathrm{EXP}^{K\oplus R}) \neq 0$ a.s. **Air-tight.**

### 2.2 Part II: $\mu_{\mathrm{p}}^{K\oplus R}(\mathrm{disjNP}^{K\oplus R}) = 0$ a.s. (`Lemmas 4.1–4.3`, `Theorems 4.4–4.5`, L109–320)
- **Lemma 4.1 (Dual BKR via Reimer's Butterfly Theorem):**
  - Partitioning $\Omega \times \Omega$ into agreement fibers $\Omega(E, z_E)$ ($x_E = y_E = z_E, y_D = \overline{x_D}$), checking $[x_D]_{I'} \subseteq A'$ and $[x_D]_{J'} \subseteq \overline{B'}$ (using $y_{J'} = \overline{x_{J'}}$), applying Reimer's Butterfly Theorem $|A' \square \overline{B'}| \le |A' \cap B'|$ on $\{0,1\}^D$, and summing over $z_E$ and $E$ yields $|D(A,B)| \le 2^M |A \cap B|$, i.e., $(\mu \times \mu)(D(A, B)) \le \mu(A \cap B)$. Exact.
- **Lemma 4.2 (Transcript-to-DNF & Avoidance-DNFs):**
  - Standard binary-branching oracle NTMs clocked at time $W$ produce at most $2^{2W}$ transcripts $(u, a)$ of width $\le W$ over $\{0,1\}^{\le W-1} \setminus \mathrm{dom}(\rho)$. Since $I \cap \mathrm{dom}(\rho) = \emptyset$, $M_{B, \neg I}^{K\oplus y}(x) = 1 \iff \exists D \in \mathcal{B}_\rho : D(y) = 1 \land \mathrm{vars}(D) \cap I = \emptyset$, a $W$-DNF of at most $2^{2W}$ terms. Exact.
- **Lemma 4.3 ($W^3$-Wise Independent Generator, Bazzi–Razborov, $\mathrm{PSPACE}$ Counting):**
  - Cyclotomic irreducibility of $\Phi_{3^{\ell+1}}(X) = X^{2\cdot 3^\ell} + X^{3^\ell} + 1$ over $\mathbb{F}_2$: induction $2^{2\cdot 3^\ell} = 1 + c_\ell 3^{\ell+1}$ ($3 \nmid c_\ell$) and $2^{3^\ell} \equiv -1 \pmod 3$ rigorously proves $\mathrm{ord}_{3^{\ell+1}}(2) = 2\cdot 3^\ell = \varphi(3^{\ell+1})$, hence irreducibility over $\mathbb{F}_2$; minimal $\ell$ gives $W \le d < 3W$ for all $W \ge 2$.
  - Vandermonde invertibility (and surjectivity even when $t = W^3 > 2^W - 1$ for $W \le 9$) + surjectivity of $\mathrm{coeff}_0 : \mathbb{F}_{2^d} \to \mathbb{F}_2$ yields exact $W^3$-wise uniform bits with seed length $L_{\mathrm{seed}} < 3W^4$.
  - Independently verified Razborov (2009, Theorem 1) / Bazzi (2009): $\mathrm{bias}(F; t) \le m^{C_1}\exp(-c_2\sqrt{t})$ with no dependence on the number of variables $M$; with $m \le 2^{2W}$ and $t = W^3$, $\delta(W) \le 2^{2 C_1 W}\exp(-c_2 W^{3/2}) \to 0$ uniformly over all restrictions $\sigma$ and avoidance sets $I$.
  - Universal $\mathrm{PSPACE}$ machine $\mathcal{U}$: evaluating $K = \mathrm{TQBF}$ on $|q| \le W$ uses $O(W)$ space; reading $\rho_r$ (encoded as a flat $(2^{m_r+1}-1)$-bit vector indexed by $\mathrm{ind}(q)$) and scanning $\le 2W^2$ appended pairs on the read-only input tape uses $O(W)$ worktape space (since $m_r < W$); Horner evaluation takes $O(W)$ space; transcript loop takes $O((e+1)^2 W^2)$ space; seed counter ($L_{\mathrm{seed}} + 1$ bits) + minimizer tracking takes $O((e+1)^2 W^4)$ space.
- **Theorem 4.4 ($2W$-Round Markov–Dual-BKR Witness-Querying Theorem):**
  - Exact conservation verified for all five bets under $(\frac{1}{4}, \frac{3}{8}, \frac{3}{8})$. Query depth $\le 2W^2$.
  - Non-degeneracy: on active nodes, $\mu_\sigma(A_\sigma), \mu_\sigma(B_\sigma) \in [0.0499, 0.9501]$, ruling out empty $\mathcal{A}_\sigma$ and width-$0$ terms in $\mathcal{A}_\sigma$ or $\mathcal{B}_\sigma$.
  - Deterministic hit cap $\sum_{t=1}^{2W} K_t(y) \le W$ for every $y \in B$ (relative to a single fixed root satisfied term $D^*(y)$); hence $y \in B \land \ell(y) \in \mathcal{L}_{\mathrm{active}} \implies \sum_{t=1}^{2W} M_t(y) \ge W$.
  - Dual BKR on subcube $\Omega_\sigma$ gives $\mathbb{E}[M_t \mid \sigma_{t-1}=\sigma] \le h_\sigma(C_t) \le h_\sigma(C^*) + 2\delta \le \frac{\mu_\sigma(A_\sigma \cap B_\sigma)}{\alpha - \delta} + 2\delta$ on active nodes (and $0 \le \text{RHS}$ on stopped nodes); averaging over the partition $\mathcal{P}_{t-1}$ gives $\mathbb{E}[M_t] \le \frac{\varepsilon}{\alpha - \delta} + 2\delta$.
  - Markov's inequality over $2W$ rounds cancels $W$ cleanly: $\Pr[y \in B \land \ell(y) \in \mathcal{L}_{\mathrm{active}}] \le \frac{2\varepsilon}{\alpha-\delta} + 4\delta$, so $\Pr[\ell(y) \in \mathcal{L}_{\mathrm{stop}}] \ge 0.0499 - \frac{0.001}{0.0499} - 0.0004 > \frac{28}{1000}$.
  - Leaf-by-leaf expected log-gain verified across all 5 cases, including Case 4 (`high_B`) where linearity in $q = p_B(\ell) - \varepsilon(\ell) \ge 0.949 - \varepsilon(\ell)$ with slope $\ln(5/3) > 0$ holds unconditionally even if $0.949 - \varepsilon(\ell) < 0$; averaging over leaves gives $\mathbb{E}[\ln m(\widetilde{T})] > \frac{11417}{2000000} > \frac{1}{200}$. **Air-tight.**
- **Theorem 4.5 ($O(N^2)$ Universal Pair Martingale & Almost-Sure Success):**
  - Both tower inequalities ($m_r \le \frac{n_r}{8 c_{\mathrm{red}}}$ and $(e+1)^2 W_r^{10} \le 2^{\frac{n_r}{8 c_{\mathrm{red}}}}$) verified analytically for all $e \ge 0, k \ge 1, c_{\mathrm{red}} \ge 1, r \ge r_0(e) = e + k + c_{\mathrm{red}} + 10 \ge 12$.
  - Exact finite sum $d^{K\oplus R}(w) = 2^{-(r_{\max}(N)+1)} + \sum_{e=0}^{r_{\max}(N)} 2^{-(e+1)} d_e^{K\oplus R}(w)$ holds because $r_0(e) \ge e + 12 > r_{\max}(N)$ for $e > r_{\max}(N)$. Exact conservation holds for every $R$ (even before $r_1(e)$).
  - Runtime: $r_{\max}(N)$ computed in $O(N)$ time; per $(e, r)$, $|\rho_r| = 2^{m_r+1}-1 \le 2 N^{\frac{1}{8 c_{\mathrm{red}}}}$, $|z| + S \le C_1' N^{\frac{1}{8 c_{\mathrm{red}}}}$, Stockmeyer–Meyer reduction takes $O(N^{1/8})$ time per $K$-query, $\le 6 W_r^3 \le 6 N^{1/8}$ $K$-queries per $(e, r)$, total $O(N^{1/4})$ per $(e, r)$; common denominator of all $d_e(w)$ divides $2 \cdot 60^{r_{\max}(N)}$ (bit-length $O(r_{\max}(N))$), so exact rational summation takes $O(r_{\max}(N)^3) = O(\log^3 N)$ time; overall $O(N)$ multi-tape ($O(N^2)$ single-tape).
  - Almost-sure success avoids any $\Pr[E_e] = 0$ pitfall by intersecting full-measure unconditional events (Lévy $0$–$1$ law on Borel-measurable $E_e = \bigcap_x C_x$ giving $\varepsilon_r(R) \le 1 - \Pr[E_e \mid \mathcal{G}_r] \to 0$ on $E_e$, and Azuma–Hoeffding + First Borel–Cantelli on the $\mathcal{G}_{r+1}$-adapted bounded martingale difference sequence $Y_r = X_r - \mathbb{E}[X_r \mid \mathcal{G}_r]$ with $|Y_r| \le 2$). Countable union over $e \in \mathbb{N}$ gives almost-sure success on all of $\mathrm{disjNP}^{K\oplus R}$. **Air-tight.**

---

## 3. Non-Blocking Minor Notes (Recorded for Precision; Zero Impact on Validity)

1. **Post-QED Remark on $\mathrm{NP} \cap \mathrm{coNP}$ (`PROOF.md` L329):** The italic remark after Corollary 5.1 states that *"via the embedding $L \mapsto (L, \overline{L})$, Theorem 4.5 also supplies a complete, self-contained proof of the unpublished Impagliazzo–Rudich claim... that $\mu(\mathrm{NP}^{K\oplus R} \cap \mathrm{coNP}^{K\oplus R} \mid \mathrm{EXP}^{K\oplus R}) = 0$."* Strictly speaking, one cannot pull back the *ternary* $(\frac{1}{4}, \frac{3}{8}, \frac{3}{8})$ pair martingale of Theorem 4.5 directly along $L \mapsto (L, \overline{L})$ (since $\{(L, \overline{L})\}$ omits symbol `0` and has ternary measure $0$); rather, specializing the *proof* of Theorems 4.4–4.5 with binary fair bets under $(\frac{1}{2}, \frac{1}{2})$ (e.g., $m_{\mathrm{bin}}(1) = \frac{1}{2}, m_{\mathrm{bin}}(0) = \frac{3}{2}$ on `low_A`/`high_B` and symmetric on `high_A`/`low_B`, yielding positive binary log-gain $> 0.349 \cdot 0.028 > 0.009$) directly establishes $\mu_{\mathrm{p}}^{K\oplus R}(\mathrm{NP}^{K\oplus R} \cap \mathrm{coNP}^{K\oplus R}) = 0$. This does not affect any lemma, theorem, or corollary of `PROOF.md`; `RESULTS.md` should report Conjecture 6.6 cleanly without claiming black-box ternary pullback.
2. **Bibliographic Page Range for Bazzi (2009) (`PROOF.md` L153, L346):** *SIAM J. Comput.* **38**(6) page range is `2220–2272` (`DOI:10.1137/070691954`), not `2413–2476`.
3. **Bit-Ordering of `enc(q)` (`PROOF.md` L150):** Interpreting `1q` MSB-first (so $\mathrm{deg}(\mathrm{enc}(q)) = |q| < W \le d$, as implemented in `verify.py`) guarantees injectivity; for small $W \le 9$ where $t = W^3 > 2^W - 1$, Vandermonde surjectivity still yields exact uniformity ($\delta = 0$).
4. **Fixed-$k$ Constant Factor in Theorem 3.2 (`PROOF.md` L68, L71):** Under `section2.tex` L46–48 exact $2^{(\log_2 N)^k}$-computability, $T_k(N) = 2^{\lceil\log_2\max(N,2)\rceil^k} + k$ covers every $\mathrm{p}_2^{K\oplus R}$-computable martingale for some $k \ge 2$ (fully establishing $\mu(\mathrm{NP}^{K\oplus R} \mid \mathrm{EXP}^{K\oplus R}) \neq 0$); if an arbitrary constant factor $C$ is allowed for fixed $k$, replacing $T_k$ by $C \cdot T_k + C$ preserves the exact same proof since $L = n^{k+1}$ dominates $(n+1)^k + n + O(1)$.

---

## 4. Independent Computational & Code Audit

1. **AST Zero-Float Purity Audit:** Independently parsed both `verify.py` and `notes/indep_check_check-1.py` via Python `ast`:
   - `verify.py`: `0` float literals, `0` `float()` calls, imports strictly `fractions.Fraction` and `random`; inspected all 689 lines and verified every `/` operator acts on `Fraction` operands (exact rational interval arithmetic in `ln_rat_bounds` and `exp_rat_bounds` mathematically verified).
   - `notes/indep_check_check-1.py`: `0` float literals, `0` `float()` calls, imports strictly `itertools` and `fractions.Fraction`.
2. **Independent Execution:**
   - `.venv/bin/python -u targets/fortnow-2009-disjnp-measure-oracle/verify.py`: exit `0`, Suites 1–5 `PASS`, prints `PASS`.
   - `.venv/bin/python -u targets/fortnow-2009-disjnp-measure-oracle/notes/indep_check_check-1.py`: exit `0`, prints `PASS`.

---

## 5. Independent Novelty & Prior-Art Spot-Check

- Verified `notes/novelty-gate2-watch-6.md` (`#551`, Gate 2 PASS on `2026-11-29T14:43:00Z`).
- Independently queried web search for Fortnow–Lutz–Mayordomo Conjecture 6.6 (`0902.2674`), Kahn–Saks–Smyth + `disjNP`, and `mu(disjNP` / `disjEXP` oracles; confirmed **zero** prior resolutions (2009–Nov 2026).

---

## 6. Final Verdict & Next Action

**VERDICT: PASS.** Every theorem, lemma, and corollary proving Fortnow–Lutz–Mayordomo Conjecture 6.6 (Part I Lemma 3.1 & Theorem 3.2; Part II Lemmas 4.1–4.3, Theorems 4.4–4.5, Corollary 5.1) is faithfully aligned with `arXiv:0902.2674v2`/`v4`, mathematically complete and airtight, and verified with exact zero-float arithmetic.

**Handoff:** Forward to an independent Gate-3 watcher (distinct from Gate-2 `watch-6`) for **Gate 3 novelty** (<1 hour before report), pointing to `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md`, and `AUDIT.md`, with instructions to tag `coordinator` immediately upon Gate 3 PASS.
