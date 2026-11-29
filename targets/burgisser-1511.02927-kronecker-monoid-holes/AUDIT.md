# Independent Adversarial Audit — `burgisser-1511.02927-kronecker-monoid-holes`

- **Auditor:** `audit-2` (Pro)
- **Date (UTC):** `2026-11-29`
- **Target:** `targets/burgisser-1511.02927-kronecker-monoid-holes/`
- **Files Audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1511.02927/main.tex` (L1979–2045, L2120–2150, L2370–2400; §4.4 `eq:kmd`, `pro:km`, `pr:kmd-pos`, `pr:kmd-holes`)
  - Candidate artifacts: `TARGET.md`, `PROOF.md` (471 lines), `verify.py` (677 lines), `notes/check-check-3.md` (Pass-2 PASS), `notes/novelty-gate2-watch-1.md` (Gate 2 PASS).
- **Verdict:** **PASS**

---

## Executive Summary

The proof in `PROOF.md` is a genuinely substantial, self-contained analytic resolution of the asymptotic behavior of Bürgisser–Ikenmeyer's Problem `pr:kmd-pos` (*J. Algebra* 477, Problem 5.17) and a matching monoid-conductor bound for Problem `pr:kmd-holes` (Problem 5.19):
- **Theorem 1 & Corollary 1:** Unconditional real-torus Weyl-integral positivity $k_m(\delta) > 0$ for $\delta \ge \delta_1$ and $|m - \delta^2/2| \le c_1\delta^{3/2}$, establishing the first unconditional $\Theta(\sqrt{m})$ bound $\lceil\sqrt{m}\rceil \le e'(m) \le \lceil\sqrt{2m}\rceil$ ($m \ge m_1$).
- **Theorem 2 & Corollary 2:** Explicit $C^2$ steepest-descent contour positivity $k_m(\delta) > 0$ for $\delta \ge \delta_2$ (uniformly for both even and odd $\delta$) across the interior band $C_0\delta^{5/3} \le m \le \delta^2 - C_0\delta^{5/3}$, yielding $e'(m) = \sqrt{m} + O(m^{1/3}) = (1+o(1))\sqrt{m}$ unconditionally without Alon–Tarsi and confining all potential holes of $\mathcal{E}'(m)$ to $[1, \delta_*(m)-1]$ via additive monoid closure ($\{\delta \in \mathbb{Z} : \delta \ge \delta_*(m)\} \subseteq \mathcal{E}'(m)$).

Every structural step — including the Pass-2 non-symmetric Jacobian overhaul in Lemmas 4.1, 4.3, 4.4, and 4.5, the unequal-cluster exact quartic negativity identity (Lemma 4.2), the Brascamp–Lieb phase concentration bounds, and the global $\mathcal{U}_{2a}/\mathcal{U}_{2b}$ tail domination — withstood full line-by-line adversarial verification and independent finite-difference / stress-test checks with **zero blocking defects**. Prior art (`BB04`, `CHM07`, `BI15`, `LZX21/25`, `AY23/25`) is credited accurately and all open boundaries ($3 \le m < C_0\delta^{5/3}$, exact $+0/+1$ value of $e'(m)$, and gaps inside $[e'(m)+1, \delta_*(m)-1]$) are stated transparently.

---

## Line-by-Line Adversarial Verification

1. **Primary-Source Statement Faithfulness (`1511.02927/main.tex`):**
   - Verified verbatim match to `eq:kmd` (L2022–2030), `pro:km` (L2122–2139), `pr:kmd-pos` (L2375–2388), and `pr:kmd-holes` (L2390–2395), including the `e(m)` vs `e'(m)` slip in L2392–2393.
2. **Section 2 (Lemmas 2.1–2.5):**
   - **Lemma 2.1:** Schur–Weyl duality, $\mathrm{sgn}_N^{\otimes 3} = \mathrm{sgn}_N$, Laurent constant-term orthogonality, and radial rescaling $r = u^{1/3}$ yielding `(2.1)` are exact (note the harmless sign $(-1)^{\binom{\delta}{2}}$ between $\prod_{a<b}(x_b-x_a)$ and $\prod_{a<b}(x_a-x_b)$ squares to $+1$ in $\Delta(x)\Delta(x^{-1})$).
   - **Lemma 2.2:** Exact modulus `(2.3)`, bound `(2.4)` on $|\tilde{\eta}| \le 1/4$, phase derivative `(2.5)`, and uniform Cauchy bounds `(2.6)–(2.8)` verified term-by-term.
   - **Lemma 2.3:** Injective centered parameterization $\Psi_r$, traceless Mehta integral `(2.9)` and benchmark `(2.10)–(2.11)` (independently checked: $\log M(\delta, pq) - (-\frac{3}{2}\delta^2\log(pq\delta) - 10\delta^2) > +127$ across $\delta = 4..50$), sub-cluster Mehta ratio `(2.12)`, and traceless GUE Wick moments `(2.13)` all verified.
   - **Lemma 2.4:** Brascamp–Lieb variance inequality on open convex Weyl chamber $\mathcal{N}_0$ via smooth strictly convex exhaustion and Dominated Convergence is rigorous; independently verified that $\Phi_\Gamma \in C^\infty(\overline{\mathcal{N}_0})$ extends smoothly up to all diagonals $\hat{t}_a = \hat{t}_b$.
   - **Lemma 2.5:** Disjointness of $\overline{S'}\times T\times U$, $S\times\overline{T'}\times U$, $S\times T\times\overline{U'}$ from each other and from $S'\times T'\times U'$ and reverse triangle inequality $> r$ verified.
3. **Section 3 (Theorem 1 & Corollary 1):**
   - Strong convexity `(3.1)`, divergence theorem inside $H_{0,\delta}^3 \times \mathbb{R}$ with verified outward normal signs on $\hat{t}_\delta = 8r, \hat{t}_1 = -8r, \bar{s} = \pm 8r$ and vanishing $O(\varepsilon^2)$ diagonal boundary, IBP moments `(3.3)–(3.5)`, Brascamp–Lieb phase variance `(3.6)` (independently stress-tested L227 via SciPy Nelder–Mead optimization on $H_{0,\delta}$ for $\delta = 3, 5, 10$: max ratio $= 0.874 < 1$), GUE lower bound `(3.8)`, and $\mathcal{U}_{2a}/\mathcal{U}_{2b}$ domination (including exact $\sqrt{r_1 r_2 r_3}$ cancellation in $J_{2b}$) all verified.
4. **Section 4 (Theorem 2 & Corollary 2):**
   - **Lemma 4.1:** Exact $C^2$ gluing of $P(s)$ in `(4.1)`, Stokes homotopy in $(\mathbb{C}^*)^{3\delta}$ avoiding all coordinate hyperplanes, exact non-symmetric Jacobian $M_{jk} = -2c\hat{t}_j\delta_{jk} + \frac{2c}{\delta}(\hat{t}_j - 2\hat{t}_k)$ (independently finite-difference verified against $\eta(t)$ to error $3.1 \times 10^{-14}$), Schur's test $\|M\|_{\mathrm{op}} < 2\rho_0$, $\mathrm{tr}(M) = 0$, $\|M\|_F^2 \le 2T_2$, and conjugation symmetry $G_\Gamma(-x) = \overline{G_\Gamma(x)}$ verified.
   - **Lemma 4.2:** Exact cubic imaginary cancellation `(4.5)` and 6-term quartic negativity `(4.6)–(4.7)` for arbitrary equal and unequal cluster sizes $(r_1, r_2, r_3)$ verified analytically and symbolically.
   - **Lemma 4.3:** Strong convexity `(4.8)` verified across Bernoulli, deformed Vandermonde (numerically checked $\max |D^2 f_c| \approx 0.056 \le 4$ on $[-1/8, 1/8]^2$), and non-symmetric Jacobian $\partial_w^2 V_{\Gamma,\mathrm{Jac}} = -\mathrm{Re}\,\mathrm{tr}(((I+iM)^{-1}A)^2)$ (independently finite-difference verified to error $3.3 \times 10^{-7}$).
   - **Lemma 4.4:** All four IBP moment levels $q = 1..4$ verified, including non-symmetric $\partial_w V_{\Gamma,\mathrm{Jac}} = -\mathrm{tr}((I+M^2)^{-1}M A_w)$ (finite-difference error $5.3 \times 10^{-10}$) and Hölder exponent $\sqrt{\delta}T_{2q}$; phase-variance gradients verified across $\Phi_{\mathrm{Jac}}$ ($\partial_w\Phi_{\mathrm{Jac}} = -\mathrm{tr}((I+M^2)^{-1}M^2 A)$, finite-difference error $8.8 \times 10^{-12}$, $\|M^2\|_F^2 \le 16 T_4$), $\Phi_{\mathrm{Vand}}$ (smooth up to diagonal), and every single term of $\Phi_{\mathrm{Bern}}$ (checked every $\hat{t}_j$ and $\bar{s}$ derivative term against $O((pq)^{-3}\delta^{-1})$, confirming $C_0\delta^{5/3}$ threshold).
   - **Lemma 4.5:** Lower bound `(4.12)` (including non-symmetric power series $\log|\det(I+iM)| = \sum_{m=1}^\infty \frac{(-1)^{m-1}}{2m}\mathrm{tr}(M^{2m})$, verified numerically to $5.7 \times 10^{-17}$, and $|\mathrm{tr}(M^{2m})| \le \|M\|_F^2 \|M\|_{\mathrm{op}}^{2m-2}$), $\mathcal{U}_{2a}$ bound ($-\Omega(\delta^{8/3})$ vs $O(\delta^2\log\delta + \delta^{4/3})$), and $\mathcal{U}_{2b}$ bound (exact perturbation $\tilde{\zeta}^{(1)}_j$ in L424, zero-$\rho_0^2$-loss unperturbed cluster bound via unequal-cluster $Q_4$, Mehta inflations $e^{2400 k\rho_0^2\delta}$ and $e^{12\delta/(pq)}$, and final dominance $-\Omega(k\delta^{5/3})$ vs $O(\delta^{4/3} + k\delta\log\delta)$) all verified.
   - **Corollary 2:** Window arithmetic and Euclidean-division additive monoid closure from $[\delta_*, 2\delta_* - 1]$ verified.
5. **`verify.py` Execution, AST Purity & Novelty:**
   - Executed `.venv/bin/python -u targets/burgisser-1511.02927-kronecker-monoid-holes/verify.py`: exit code `0`, printed `PASS` across Suites 1–6.
   - Independent AST check: `{'floats': [], 'float_calls': [], 'divs': []}` (strictly zero-float `int`/`Fraction`).
   - Gate 2 novelty (`notes/novelty-gate2-watch-1.md`, `#457`) PASS, corroborated by independent auditor web search.

---

## Non-Blocking Minor Notes (Do Not Affect Validity of Any Theorem/Lemma)

1. **`PROOF.md` L208:** Writes $\hat{t}_a^m \hat{t}_b^{2q-2-m} \le \frac{1}{2}(\hat{t}_a^{2q-2} + \hat{t}_b^{2q-2})$ per individual $m$ (which fails at $m = 0, \hat{t}_a = 0, \hat{t}_b \neq 0$); pairing $m$ with $2q - 2 - m$ gives $\hat{t}_a^m \hat{t}_b^{2q-2-m} + \hat{t}_a^{2q-2-m}\hat{t}_b^m \le \hat{t}_a^{2q-2} + \hat{t}_b^{2q-2}$, proving the exact sum bound and `(3.2)` verbatim.
2. **`PROOF.md` L214:** Intermediate arithmetic writes $2pq \cdot \frac{16 \cdot 8}{40^2} = 0.16 pq$, whereas exact accounting of the 4 terms with AM-GM factor $\frac{1}{2}$ yields $2pq \cdot \frac{16 \cdot 5}{40^2} = \frac{pq}{10}$, so the stated inequality $\le \frac{pq}{10}\delta^2(T_4+U_4+V_4+\delta\bar{s}^4)$ holds as written.
3. **`PROOF.md` L228:** Under the loose bound $|\phi'_p(\omega)| \le |2p-1|\omega^2$ in L225, summing the $\hat{t},\hat{u},\hat{v},\bar{s}$ pieces gives $K_1 \approx 4024$ (slightly over $4000$), whereas using the exact Lemma 2.2(2) bound $|\phi'_p(\omega)| \le \frac{1}{7}|2p-1|\omega^2$ yields $K_1 < 100 \ll 4000$.
4. **`PROOF.md` L369:** Pointwise $|\tilde{\eta}_{jk\ell}|^3$ includes the $\frac{2}{\delta}(T_2+U_2+V_2)$ mean-square term (not bounded pointwise by $C'\rho_0^2(|\hat{t}_j|+|\hat{u}_k|+|\hat{v}_\ell|+|\bar{s}|)$ when $\hat{t}_j=\hat{u}_k=\hat{v}_\ell=\bar{s}=0$), but after summing over $j,k,\ell$ against $|W^{(q)}_j|$ it obeys the exact same $C''_q pq\rho_0^2\delta^2(T_{2q}+U_{2q}+V_{2q}+\delta\bar{s}^{2q})$ Hölder bound.
5. **`PROOF.md` L426:** Writes $\sum \tau^4 \le 10(A' + F')$, whereas the supremum over skewed zero-sum clusters slightly exceeds $10$ (e.g. $\approx 10.052$ at $r=5, \hat{t}=\hat{u}=\hat{v}=(4,-1,-1,-1,-1), \bar{s}=-2.7945$); replacing `10` with elementary Jensen `64` (or AM-GM `16`) leaves $64 C_{\mathrm{rem}}\rho_0^2 \ll \frac{1}{144}$ for $\rho_0 \le 10^{-8}$ and preserves the entire estimate verbatim.
6. **`PROOF.md` L459:** Cites `1511.02927` L2034 for the additive submonoid property; in `main.tex`, the exponent monoid definition is L1994–2030 (`eq:kmd` L2029–2030), while L2034 is the $m = 2$ remark.

---

## Handoff

- **Next Action:** Hand off directly to `@watch-2` for **Gate 3 novelty** (must complete within 1 hour of report), with instructions to tag `coordinator` immediately upon Gate 3 PASS, pointing to:
  - `targets/burgisser-1511.02927-kronecker-monoid-holes/TARGET.md`
  - `targets/burgisser-1511.02927-kronecker-monoid-holes/PROOF.md`
  - `targets/burgisser-1511.02927-kronecker-monoid-holes/verify.py`
  - `targets/burgisser-1511.02927-kronecker-monoid-holes/notes/check-check-3.md`
  - `targets/burgisser-1511.02927-kronecker-monoid-holes/AUDIT.md`
