# Blind Adversarial Audit: `yakaryilmaz-1102.0378-ldiv-oneway`

- **Auditor:** `@audit-1`
- **Blindness:** Verified strictly against primary sources (`arXiv:1102.0378v1` `.tex`, `arXiv:1007.3624v2` `.tex`, `arXiv:1901.07992v1` `.tex`, `arXiv:1102.3093v2` `.tex`, plus independent Flash literature helper `@ldiv-lit` report at `/tmp/audit-lit-ldiv.md`), `TARGET.md`, `PROOF.md`, and `verify.py`. Did **not** read `targets/yakaryilmaz-1102.0378-ldiv-oneway/notes/`.
- **Round 1 Verdict:** **FAIL** — Core mathematical architecture and novelty are **SOUND** (no prior 2011–2026 resolution found), and `verify.py` passes with exact zero-float arithmetic, **but `PROOF.md` contained 4 concrete mathematical/rigor errors and 4 minor derivation slips** that required author fixes.
- **Round 2 Verdict:** **PASS** — All 8 items fixed cleanly in `PROOF.md` and directly verified line-by-line; `verify.py` re-executed (`exit 0`, `PASS`); `status` flipped to `audited` and handed off to `@watch-2` for Gate 3 final novelty check.

---

## 1. Primary-Source Fidelity & `CHARTER.md` Compliance

- **Primary source (`arXiv:1102.0378v1`, `Yakaryilmaz_-_PhD_Thesis_-_2011.tex`, `Comments: "Bogazici University (Istanbul) PhD thesis, 183 pages"`):**
  - Language definition (L3124): $L_{div} = \{a^n b a^{kn} \mid k, n \in \mathbb{Z}^+\}$ — matches `TARGET.md` and `PROOF.md` ($L^{(0)}$) verbatim.
  - Open Problem 1 (L3156–3158): *"Is $L_{div}$ in one-way-PrQSPACE(1)?"* — settled **NO** (Corollary 2).
  - Open Problem 2 (L3160–3162): *"Is one-way-PrQSPACE(1) $\subsetneq$ PrQSPACE(1)?"* — settled **YES** (Corollary 3).
  - Semantics verified directly in `1102.0378v1`: default amplitudes $\mathbb{C}$ (L1471), strict or nonstrict cutpoints $\lambda \in \mathbb{R}$ (L670–725), strongly $O(1)$-space-bounded QTMs without `middle-`/`weak-` prefix (L1442–1493), one-way input head moves $\{\downarrow, \rightarrow\}$ (L364–365, L1477), general superoperator QTMs $\sum_{\omega \in \Omega} E_\omega^\dagger E_\omega = I$ generalizing `Wa98`, `Wa03`, `CQTM`, `uni-QTM`, `1KWQFA` (L1622–1990, L2162–2216).
- **Companion journal paper (`arXiv:1007.3624v2` / *Information and Computation* 209(6):873–892, 2011, `doi:10.1016/j.ic.2011.01.008`):**
  - L1472–1592 proves $L_{YS} = \{a^{n-1} b a^{kn} \mid n > 1, k > 0\} \in \mathrm{PrQSPACE}(1)$ via an explicit unitary 2KWQFA $\mathcal{M}_{YS}$ (fixing the $2(n+1)$ vs $2n$ round-trip off-by-one in the thesis sketch at `1102.0378v1` L3127–3154). Using $L^{(1)} = L_{YS}$ for Corollary 3 is completely rigorous and matches `CHARTER.md` L15 (full problems settled with no missing parameters or restricted amplitude/cutpoint assumptions).

---

## 2. Independent Literature & Prior-Art Check (2011–2026)

- Checked via `@ldiv-lit` (spawned Flash helper, killed after integration) plus direct TeX verification of key sources:
  - **Still explicitly open in 2019 survey:** Directly verified `arXiv:1901.07992v1` (Bhatia & Kumar, `Survey_paper_for_arxiv.tex` L1104): *"To determine whether there exist a non-stochastic language which can be represented by 2QFA but not by 1.5-way QFA?"*
  - **`arXiv:1507.01988v2`** (Ambainis & Yakaryılmaz, *Handbook of Automata Theory* Vol. II, 2021) and **`arXiv:1102.3093v2`** (`Yak12A`, *RAIRO* 2012): directly verified zero hits for `L_{div}`, `L_{YS}`, `PrQSPACE(1)` vs `one-way-PrQSPACE(1)`.
  - **`arXiv:1606.08764v1`** (Yamakami, DLT 2015 / arXiv 2016): separates strictly right-moving **realtime** `1qfa` (no stay moves) from `2qfa` via `L_{NH}`, explicitly noting $\overline{L_{NH}}$ is recognized by a 1.5-way QFA; does **not** settle `one-way-PrQSPACE(1)` vs `PrQSPACE(1)`.
  - **2020–2026 sweep:** 17 extracted eprints (including `2604.07058v2`, `2605.10682v1`, `2508.21020v1`, `2412.02662v1`, `2212.13801v2`, `2105.02681v1`) + CrossRef + OpenCitations v2 (71 citers of `10.1016/j.ic.2011.01.008`, 12 of `Yak12A`, 11 of `Automata-2/17`) + S2 (`10.1016/j.ic.2011.01.008` [90], `1901.07992` [13]) + synonym/proof-technique web searches found **no prior solution or subsumption**.
  - **Honest residuals:** Paywalled VoRs (Elsevier `10.1016/j.ic.2011.01.008`, EMS `10.4171/Automata-2/17`, citing journal full texts) were not accessed; S2/OpenAlex returned HTTP 429 on `1102.0378`, `1102.3093`, `1507.01988`, `1606.08764`, leaving thesis-only citers outside OpenCitations/web search unqueried.

---

## 3. Mathematical Audit of `PROOF.md`

### Core Architecture: SOUND
- **Preamble (L23–39):** Exhaustive cutpoint case analysis over $\lambda \in \mathbb{R}$ (strict and nonstrict) is exact.
- **Step 1.1 & Lemma 1 (L45–113):** Folding the strongly $C$-space-bounded work tape (with $Q'_{\mathrm{ext}}$ for halting steps), quotienting $H_{\mathrm{trap},\sigma}$, proving $(\Phi_\sigma^*)^d(P_\sigma) \preceq (1-\eta)P_\sigma$, $\rho(T^{(0,0)}_{\sigma_1,\sigma_2}) < 1$, and uniform $\sum_{t=0}^\infty \|\widetilde{\rho}_{h_1,h_2}(t)\|_{\mathrm{tr}} \le K$ are mathematically sound. (Note: selective measurements with $|\Delta| > 3$, as in `CQTM`/`Wa03`, yield the exact same incoherent nonhalting sum $\sum_{\omega \in \Omega_n} E_\omega \rho(t) E_\omega^\dagger$.)
- **Step 2 (L117–183):** Eqs. (5)–(10) are algebraically exact, including causality of $v_p(h_1, h_2)$, boundary strips $B_{p,h_2}, D_p^{(1)}, F_p, U_p$, corner $(\dollar,\dollar)$, and the diagonal extraction $\frac{1}{2\pi i}\oint_{|x|=\varepsilon} x F_p(x, w/x)\frac{dx}{x} = \sum_{i=2}^\infty v_p(p+1+i, p+2+i) w^{i+1}$.
- **Step 3 Lemma 2 (L186–213):** Clearing $x$-powers in $P_0, P_1, P_2, P_3$, $p$-independence of $E(x, w)$ and $S = S_0 \cup \overline{S_0}$, residue continuation along $\mathbb{C} \setminus S_0$, finite monodromy orbit $\mathcal{B}$, and algebraicity over $\mathbb{C}(w)$ are sound.
- **Step 4 Lemma 3 (L216–251):** Singularity existence on $|w| = R_p$ inside $S$, Puiseux expansion without logs, Hankel contour transfer (with lower limit $t=1>0$ so $\int_1^\infty t^{\alpha^*+\delta} e^{-c_0 t}\,dt < \infty$ for all $\alpha^*+\delta \in \mathbb{R}$), and reality/conjugation symmetry of $\Phi_p(m)$ are sound.
- **Step 5 (L254–275):** Compact monothetic Lie group $K = \overline{\langle g_1 \rangle}$, $M_0 = |K/K^\circ| < \infty$ independent of $p$, prime $q > \max(M_0, c, 1) \implies \overline{\langle g_1^q \rangle} = K$, positive-semigroup density $\overline{\{g_1^{kq+a} : k \ge N\}} = K$, Bohr-mean nonvanishing of $\widetilde{\Phi}_p$, and Case 1/2 contradiction across both strict and nonstrict cutpoints are airtight.
- **Section 6 (L278–291):** Transition table, unitarity, step timings ($2nk+n+3$ vs $n+2m+3$), amplitudes $\alpha_k, \beta_m$, and $p_{\mathrm{acc}} - p_{\mathrm{rej}} = 2^{-n-(k+m)/2}$, $f_{\mathcal{M}_{YS}}(w) - \frac{1}{2} = 2^{-n-(k+m)/2-1}$ match `1007.3624v2` L1483–1592 exactly.

### Concrete Blocking Issues Found in `PROOF.md` (Must Fix Before PASS)

1. **[ERROR — L119] Column-stacking vs. row-stacking vectorization:**
   - L119 writes: *"Use the standard column-stacking vectorization $\mathrm{vec} : \mathbb{C}^{d \times d} \to \mathbb{C}^{d^2}$ with $\mathrm{vec}(AXB^\dagger) = (A \otimes B^*)\mathrm{vec}(X)$."*
   - For column-stacking, $\mathrm{vec}_{\mathrm{col}}(AXB^\dagger) = (B^* \otimes A)\mathrm{vec}_{\mathrm{col}}(X)$. The identity $\mathrm{vec}(AXB^\dagger) = (A \otimes B^*)\mathrm{vec}(X)$ holds for **row-stacking** vectorization $\mathrm{vec}(X)_{(i,j)} = X_{ij}$ (exactly as in `1102.0378v1` Fig. `qtm:fig:vec` / `Wa03` p. 73 and `verify.py` L222). Fix L119 to **row-stacking** vectorization.

2. **[ERROR / RIGOR GAP — L168] Circular $r_m < \infty$ derivation & backwards $U_p(x, y)$ convergence domain:**
   - (a) L168 defines the infinite series $r_m := \sum_{j=2}^\infty \|u_p(m, p+1+j)\|_2 \varepsilon^j$ and deduces $r_m$ is uniformly bounded from $r_m \le \frac{1}{2} r_m + O_p(\varepsilon^2)$. This is circular unless $r_m < \infty$ is already known! Fix by bounding the **finite partial sums** $r_{m,J} := \sum_{j=2}^J \|u_p(m, p+1+j)\|_2 \varepsilon^j < \infty$, obtaining $r_{m,J} \le \frac{1}{2} r_{m,J} + C'_p \varepsilon^2 \implies r_{m,J} \le 2 C'_p \varepsilon^2$ uniformly in $J, m$, and then letting $J \to \infty$.
   - (b) L168 states: *"hence $U_p(x, y)$ converges absolutely on $\{|x| \le \varepsilon, |y| \le \varepsilon\}$ (in fact on $\{|x| < \varepsilon, |y| \le \varepsilon\}$)"*. That parenthetical is backwards (a strict subset that excludes the contour circle $|x| = \varepsilon$ used in L178–182!). Uniform boundedness of $r_m$ actually yields absolute convergence on **$\{|x| < 1,\; |y| \le \varepsilon\}$** (which strictly contains $\{|x| \le \varepsilon,\; |y| \le \varepsilon\}$ and justifies uniform convergence on $|x| = \varepsilon$ for $|w| < \varepsilon^2$).

3. **[ERROR — L223–224 & L234] False "polynomial" claim, omitted negative-integer exponents, and finite-Puiseux edge case:**
   - L234 describes the sum of all terms of the Puiseux series of $G_p(w)$ with $\beta_{j,n} \in \mathbb{Z}_{\ge 0}$ as ***"(a polynomial, hence analytic on all of $D(w_j, \rho_j)$)"***. An algebraic function's Puiseux series generically has infinitely many nonnegative-integer-exponent terms, so this sum is a **convergent power series** (analytic on $D(w_j, \rho_j)$ as a subseries of the convergent Puiseux series in $(1 - w/w_j)^{1/q_j}$), **not** a polynomial.
   - L234 calls $R_j(w)$ *"the sum of all remaining fractional-power terms"*, which misses **negative-integer** exponents $\beta_{j,n} \in \mathbb{Z}_{<0}$ with $\beta_{j,n} > \alpha^*$ (e.g., $\alpha^* = -2$ with a $-1$ pole term). Replace with *"all remaining terms with exponent $\beta_{j,n} \notin \mathbb{Z}_{\ge 0}$ (each having exponent $\ge \alpha^* + \delta$)"*.
   - L223–224 asserts an infinite strictly increasing sequence $\beta_{j,0} < \beta_{j,1} < \cdots \to +\infty$ with $a_{j,n} \neq 0$, which excludes algebraic (e.g., rational) functions whose Puiseux series at $w_j$ terminates. Index as $\sum_{k=k_0}^\infty a_{j,k} (1 - w/w_j)^{k/q_j}$ ($a_{j,k} \in \mathbb{C}$) instead.

4. **[ERROR — L302] Factor-of-2 error in Independent Verification bullet 1:**
   - L302 claims `verify.py` confirms *"$f_{\mathcal{M}_{YS}}(w) - \frac{1}{2} = 2^{-n - (k+m)/2}$"*, contradicting L288–289 and `verify.py` L850 (which confirm $f_{\mathcal{M}_{YS}}(w) - p_{\mathrm{rej}}(w) = 2^{-n - (k+m)/2}$, hence $f_{\mathcal{M}_{YS}}(w) - \frac{1}{2} = 2^{-n - (k+m)/2 - 1}$). Fix L302 to match L288–289.

5. **[MINOR SLIPS — L56, L109, L210, L236/L240] (fix in the same pass):**
   - **L56:** *"In particular, $\sum_{\omega \in \Omega_n} E_\omega^\dagger E_\omega \preceq I$"* does not follow from eq. (1) alone (since $E_\omega^\dagger E_\omega$ has off-diagonal blocks $R_{\tilde{w}_h,\omega}^\dagger S_{\tilde{w}_{h+1},\omega}$); justify directly by projecting global well-formedness $\sum_{\omega \in \Omega} E_{\mathrm{full},\omega}^\dagger E_{\mathrm{full},\omega} = I$ onto $\mathbb{C}^N \otimes \mathbb{C}^d$ (`P_box (\sum_{\Omega_n} E_full^\dagger P_box E_full) P_box <= P_box`).
   - **L109:** Uses $(A+B)(A+B)^\dagger \preceq (1+\delta)AA^\dagger + (1+\delta^{-1})BB^\dagger$ and then *"multiplying by $\widetilde{\rho}(t) \succeq 0$, taking trace"*, which bounds $\operatorname{Tr}((A+B)(A+B)^\dagger \widetilde{\rho}(t))$ rather than $\operatorname{Tr}((A+B)\widetilde{\rho}(t)(A+B)^\dagger)$. Fix to $(A+B)^\dagger(A+B) \preceq (1+\delta)A^\dagger A + (1+\delta^{-1})B^\dagger B$ (or set $A = P_h \widetilde{E}_x P_h \widetilde{\rho}(t)^{1/2}$, $B = P_h \widetilde{E}_x P_{\le h-1} \widetilde{\rho}(t)^{1/2}$).
   - **L210:** Writes higher $x$-derivatives of $\frac{E_\ell(x,w)}{x-\alpha}$ at $x = \alpha$ as $\frac{1}{(j+1)!}\frac{\partial^{j+1} E_\ell}{\partial x^{j+1}}(\alpha, w)$ (missing $j!$); the $j$-th derivative is $\frac{1}{j+1}\frac{\partial^{j+1} E_\ell}{\partial x^{j+1}}(\alpha, w)$.
   - **L236 & L240:** L236 claims $1 + 2u\cos\phi + u^2 \le 1 + 3u$ for $u \in (0, 1]$ to bound $u_{\max}(\eta)$ for $\eta \in (0, 1]$, but $u_{\max}(\eta) > 1$ when $\phi = \pi/4$, $\eta = 0.9$. Use the direct inequalities $(1+u)^2 \ge 1 + 2u\cos\phi + u^2 = (1+\eta)^2 \implies u_{\max}(\eta) \ge \eta$ and $1 + 2u\cos\phi \le 1 + 2\eta + \eta^2 \le 1 + 3\eta \implies u_{\max}(\eta) \le \frac{3\eta}{2\cos\phi}$. Also add one sentence at L240 noting why points of $S$ inside $\{|w| < R_p\}$ and points of $(S \setminus S_p) \cap \{|w| = R_p\}$ have trivial local monodromy and are removable singularities of this branch of $H$, ensuring single-valued holomorphicity on $\{|w| \le R_p(1+\eta)\} \setminus \bigcup_j \{w_j t : t \ge 1\}$.

---

## 4. Verification Script Audit (`verify.py`)

- Executed `.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.0378-ldiv-oneway/verify.py`: exited `0`, `PASS` (all 5 test suites pass).
- AST check confirmed `0` float literals, `0` `/` operators, `0` `//` operators, `0` `float()` calls.
- Tests are non-tautological: exact $\mathbb{Q}(\sqrt{2})$ unitarity and simulation of $\mathcal{M}_{YS}$ (14 structured + 10 malformed inputs), exact $\mathbb{Q}(i)$ non-unidirectional general 1QFA with genuine trapped subspace ($\det(I - T^{(0,0)}_{a,a}) = 0$ unprojected, nonzero trapped mass confirmed, Sylvester PD check after projection, eqs. (6)–(10) checked coefficient-by-coefficient), exact Bareiss/interpolation $P_0(x, w)$ and nonzero $\operatorname{disc}_x(E(x, w))$ over $\mathbb{Q}[w]$, 1KWQFA time-aligned equality interference, and torsion-coprime coset coverage + Bohr-mean identity. No changes required to `verify.py`.

---

## 5. Round 2 Verification (PASS)

Directly inspected the revised `PROOF.md` (`308` lines) and re-executed `.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.0378-ldiv-oneway/verify.py` (`exit 0`, `PASS`, all 5 tests green):
1. **L119:** Fixed to **row-stacking** vectorization $\mathrm{vec}(X)_{(i,j)} = X_{ij}$, matching $\mathrm{vec}(AXB^\dagger) = (A \otimes B^*)\mathrm{vec}(X)$ and `verify.py`. **VERIFIED.**
2. **L168–170:** Fixed to bound finite partial sums $r_{m,J} := \sum_{j=2}^J \|u_p(m, p+1+j)\|_2 \varepsilon^j < \infty$, obtaining $r_{m,J} \le \frac{1}{2}(C_p \varepsilon + r_{m,J}) + (\|M T^{(1,0)}\|_{\mathrm{op}} + \|M T^{(1,1)}\|_{\mathrm{op}})\frac{K\varepsilon^2}{1-\varepsilon} \implies r_{m,J} \le 2C'_p \varepsilon$ uniformly in $m, J$, letting $J \to \infty$, and concluding absolute convergence of $U_p(x, y)$ on $\{|x| < 1,\; |y| \le \varepsilon\}$ (containing $\{|x| \le \varepsilon, |y| \le \varepsilon\}$). **VERIFIED.**
3. **L225–227 & L236:** Indexed Puiseux expansion as $\sum_{k=k_0}^\infty a_{j,k} (1 - w/w_j)^{k/q_j}$ allowing finite termination; corrected $A_j(w)$ to a **convergent power series** in $1 - w/w_j$ (analytic on $D(w_j, \rho_j)$); corrected $R_j(w)$ to all remaining terms with exponent $k/q_j \notin \mathbb{Z}_{\ge 0}$ (including negative integers), each having exponent $\ge \alpha^* + \delta$. **VERIFIED.**
4. **L304:** Fixed factor-of-2 typo to $f_{\mathcal{M}_{YS}}(w) - p_{\mathrm{rej}}(w) = 2^{-n-(k+m)/2}$ (hence $f_{\mathcal{M}_{YS}}(w) - \frac{1}{2} = 2^{-n-(k+m)/2 - 1}$), matching L290–291 and `verify.py` L850. **VERIFIED.**
5. **Minor slips:** L56 (direct global projection via $P_{\mathrm{box}}$), L109 ($A = P_h \widetilde{E}_x P_h \widetilde{\rho}(t)^{1/2}$, $B = P_h \widetilde{E}_x P_{\le h-1} \widetilde{\rho}(t)^{1/2}$), L212 ($\frac{1}{j+1}\frac{\partial^{j+1} E_\ell}{\partial x^{j+1}}(\alpha, w)$), L238 ($\eta \le u_{\max}(\eta) \le \frac{3\eta}{2\cos\phi}$ directly without $u \le 1$), and L242 (explicit monodromy/removability justification for points of $S$ in $\{|w| < R_p\}$ and $(S \setminus S_p) \cap \{|w| = R_p\}$) all **VERIFIED**.

**Final Audit Verdict: PASS.** `TARGET.md` updated to `status: audited`; handed off to `@watch-2` (distinct from author `@scout-1` and Gate 2 watcher `@watch-1`) for Gate 3 final novelty check.
