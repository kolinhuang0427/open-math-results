# Adversarial Audit Report — `targets/chandrasekaran-2611.07266-cubic-decomp/`

- **Auditor:** `audit-2` (Pro, independent adversarial review, with primary-source external citation verification via Flash helper `audit2-refs`)
- **Date (UTC):** `2026-11-29T02:49:00Z`
- **Verdict:** **PASS** (affirmative resolution of BOTH parts of `arXiv:2611.07266v1` Section 11 Open Question `main.tex` L1299: polynomial cubic structure theorem & general constant degree-$d$ structure theorem, explicit $\mathrm{poly}(n)$-time cubic disperser $\mathrm{CDisp}$ at min-entropy $n - \lfloor n^{1/200} \rfloor$, and matching $r \cdot t^{d-1} \le O_d(k)$ sharpness barrier)
- **Label:** `written proof, internally audited` (all core algebraic, Fourier/Bogolyubov–Ruzsa, affine-partition, Cauchy–Schwarz, Möbius-centering, and counting ingredients independently verified in exact integer/rational arithmetic)
- **Files Audited:** Primary source `tools/.arxiv_cache/eprint/2611.07266/main.tex` (`arXiv:2611.07266v1` / `ECCC TR26-303`), external primary sources `tools/.arxiv_cache/eprint/1808.04965/dajversion.tex` (Hosseini–Lovett 2019) and `tools/.arxiv_cache/eprint/2002.11667/quantitative-Uk.tex` (Gowers–Milićević 2020), `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, `notes/novelty-gate2-watch-5.md`, `notes/audit-refs-check.md` (no author attack/scout notes consulted).

---

## 1. Statement Faithfulness & Scope Verification

Verified directly against `tools/.arxiv_cache/eprint/2611.07266/main.tex`:
- **Verbatim Quote (`Section 11`, `main.tex` L1299):** Quoted accurately in `TARGET.md` and `PROOF.md` (both parts: (a) decomposing degree-$d$ sources into degree-$(d-1)$ sources with high entropy or sources with high $(d-1)$-th derivative entropy; and (b) answering positively for cubics to obtain an improved cubic disperser by adapting Appendix A `sec:disperser`).
- **Referenced Internal Lemmas/Theorems from `2611.07266v1`:** Independently verified exact statements, hypotheses, and error parameters of `thm:structure_injective` (`L242`), `thm:cglext` (`L469`, linear strong seeded extractor per `L467`/`L1329`), `fact:vazirani_xor` (`L486`), `lem:rao_affine_lext` (`L508`), `lemma:smooth_entropy_slice` (`L582`), `lem:weak_injectivity_preservation` (`L601`), `thm:structure_subseed` (`L656`), `clry:explicit_rank_combiner_extractor` (`L931`), `thm:main_theorem_quadratic` (`L1212`, verifying that instantiating $\mathrm{QExt}$ at fixed threshold $k_0 = \log^{C_{\mathrm{qext}}} n$ with $1$-bit output extracts from every quadratic source of min-entropy $\ge k_0$), and Appendix A (`sec:disperser`, `L1311–1437`).
- **Both parts of the Section 11 Open Question are completely settled:**
  1. Degree-$3$ polynomial structure theorem (`Theorem 1A`, `Corollaries 1B–1C`) + degree-$4$ polynomial (`Theorem 3A`) + general constant degree-$d$ (`Theorem 3B`, `Corollary 3C`);
  2. Explicit $\mathrm{poly}(n)$-time cubic disperser $\mathrm{CDisp} : \{0,1\}^n \to \{0,1\}$ at min-entropy $n - \lfloor n^{1/200} \rfloor$ (`Theorem 2`);
  3. Matching sharpness barrier $r \cdot t^{d-1} \le O_d(k)$ for all $d \ge 3$ (`Theorem 4`).

---

## 2. Adversarial Step-by-Step Proof Audit

### Section 1 (Lemmas 1.1, 1.2, 1.3) — PASS
- **Lemma 1.1 (Alternating $d$-Linear Derivative & Parallel-Coset Shift Invariance):** Verified $\mathbb{F}_2$-multilinearity, alternatingness ($\partial_{a,a} = 0$), shift invariance of $\deg(f|_{y_0+U}) \le d - 1$ and $H_\infty(\partial_{a_1,\dots,a_{d-1}}(f|_{y_0+U})(U_U)) = \mathrm{rank}_{\mathbb{F}_2}(u \mapsto T(a_1,\dots,a_{d-1},u)|_U)$, and basis invariance via $\det(\mathrm{GL}_{d-1}(\mathbb{F}_2)) = \{1\}$.
- **Lemma 1.2 (Degree-$d$ Random Subspace Reduction):** Verified $\prod_{j=1}^\infty (1 - 2^{-j}) \ge 9/32 > 1/4$, $\binom{n}{a}_2 < 4 \cdot 2^{a(n-a)}$, quotient kernel counting ($P \subseteq \ker L_P$, $D = k' - d - r + 2$), exact Gaussian binomial ratios $\le 2^{-D \rho_P}$, cubic bound $\binom{k'}{2}_2 = \frac{(2^{k'}-1)(2^{k'}-2)}{6} < 2^{2k'-2}$, general-$d$ exponent $(d-1)k' - \frac{2d+1}{2}k' = -\frac{3}{2}k'$ (note: `PROOF.md` L85's $-\frac{3}{2}k'$ is algebraically exact, contrary to `check-2`'s minor remark), and averaging over $(W\setminus\{0\}) \times W^{d-2}$ including $d = 2$ and linearly dependent tuples.
- **Lemma 1.3 (Self-Contained Sanders Bogolyubov–Ruzsa over $\mathbb{F}_2^m$):** Audited all four steps from scratch:
  - Step 1: $(2k)! \ge 2^k k!$ and Rademacher even-moment bound $\mathbb{E}_\sigma[(\sum \sigma_i a_i)^p] \le p^{p/2}(\sum a_i^2)^{p/2}$.
  - Step 2: Chang's lemma via $\cosh(1/2) \le e^{1/8}$ and exact integer bound $e > 65/24$, $65^6 > 256 \cdot 24^6 \implies 8 \ln 2 < 6$.
  - Step 3: Symmetrization of $F_X - H$ ($\mathbb{E}[(F_X - H)^p] \le (p/r)^{p/2} = (\varepsilon/4)^p$ with $r = 2048 L(L+3)^2$), Markov ($|\mathcal{G}| \ge \frac{1}{2}|B|^r$), difference-fiber pigeonhole ($|S_d| \ge \frac{1}{2}\alpha^r 2^m$), and $L^p$ shift-invariance ($\|\tau_t H - H\|_p \le \varepsilon$ for $t \in T = x_0 + S_d$).
  - Step 4: Four-term decomposition of $\langle \tau_v H, \mu_B \rangle$ (identity verified identically), Hölder bounds $\le 1/4$ each ($\|\mu_B\|_q = \alpha^{-1/p} < \sqrt{2} < 2$), Parseval/Cauchy–Schwarz bound $\le 2^{-(L+5)/2} \le 1/8$, yielding $\langle \tau_v H, \mu_B \rangle \ge 3/8 > 0 \implies v \in 4B$ for all $v \in V = \mathrm{Spec}_{1/2}(T)^\perp$, with $\mathrm{codim}(V) \le 6 r L = 12{,}288 L^2(L+3)^2$.

### Section 2 (Theorem 1A, Corollaries 1B & 1C) — PASS
- **Theorem 1A:** Invariants (I1)–(I4) propagate cleanly at every stage $j \to j + 1$; rank subadditivity gives $< 4R$ on $V_{j+1} \subseteq 4B$; codimension update $2j(j-1)R + 4jR = 2(j+1)jR$ and constant $4 \cdot 12{,}288 = 49{,}152$ are exact.
- **Corollaries 1B & 1C:** Parallel-coset decomposition + Lemma 1.1 + Lemma 4.18 (`lem:weak_injectivity_preservation`) verified.
  - *Minor non-fatal typo (`PROOF.md` L193):* Writing $f_3(z) := f(0, z)$ alongside $f_{\mathrm{mix}}(y, z) := f(y, z) + f(y, 0) + f(0, z) + f(0, 0)$ leaves an extra constant $+ f(0, 0)$ in $f_1 + f_{\mathrm{mix}} + f_3$; taking $f_3(z) := f(0, z) + f(0, 0)$ makes the decomposition exact with zero impact on any subsequent step (since $f(0, 0)$ is independent of $y$).

### Section 3 (Lemmas 3.1–3.3 & Theorem 2 `CDisp`) — PASS
- **Lemma 3.1 (Degree-Independent Input Reduction):** Random matrix universal-hash collision analysis + greedy bucket partition ($M \le 2^k - 1 < 2^{k+1}$) + Markov/coupling verified completely.
- **Lemma 3.2 (Uniform Affine-Subspace Partitions):** Both quadratic ($D_1 = \lceil D/(m_2+1)\rceil$) and mixed cubic ($D = \lfloor\sqrt{N_1/m_3}\rfloor$, $m_3 \binom{j}{2} + j < N_1$ for $N_1 \ge \max(9, 4m_3)$) greedy isotropic constructions and uniform-dimension subdivision verified.
- **Lemma 3.3 (Cubic Two-Round Cauchy–Schwarz):** Two applications of Jensen/squaring, elimination of $g_{\mathrm{mix}}$ (since $\deg_{Y'}(g_{\mathrm{mix}}) \le 2$), linear-dependence probability $< 3 \cdot 2^{-s'}$, Lemma 4.11 (`lem:rao_affine_lext`) + smooth min-entropy seed bound $2^{\Delta_W+1}\epsilon + \delta$, Markov, and Vazirani's XOR Lemma verified cleanly.
- **Theorem 2 (`CDisp` at $n - \lfloor n^{1/200} \rfloor$):**
  - *Case 1 (Non-pure):* Fixing $S(W) = s$ and $A(W') = a$ via Lemma 3.2(1) + Lemma 4.18 leaves dimension $t_2 = \Omega(n^{22/100})$; Theorem 5.1 (`thm:structure_subseed`) splits into Subcase 1a (affine, true entropy $\ge t_{\mathrm{aff}} - \ell' - 1 \ge d_{\mathrm{rc}}$, exact $\mathrm{RCombExt}$ hit) and Subcase 1b (high-derivative-entropy quadratic, $\mathrm{RCombExt}$ hit probability $\ge \frac{1}{2} 2^{-\ell_{\mathrm{out}}}$ beating $\delta = \frac{1}{4} 2^{-\ell_{\mathrm{out}}}$ in Lemma 4.18, true min-entropy conversion $H_\infty(\tilde{W}) \ge \min(\tilde{k}, \log_2(1/\epsilon_4)) - 1 \ge 150\Delta - 1 \gg \log^{C_{\mathrm{qext}}} n$). On $\tilde{W}$, Step 2 succeeds with probability $1$ and $\mathrm{QExt}(\tilde{W}) \approx_{n^{-\Omega(1)}} U_1$.
  - *Case 2 (Pure):* Input reduction Lemma 3.1(1) + cubic conditioning via Lemma 3.2(2) ($m_1 = O(\Delta^3), m_2 = O(\Delta^2), m_3 = 100\Delta$, $\overline{k} = \Omega(n^{4875/10000})$) + Lemma 4.18 + Corollary 1C ($O(n^{465/1000}) \ll \overline{k}$, Outcome 1 contradicts Case 2 because $\epsilon^{1/2} < \epsilon^{1/4}$ so $H_\infty^{\epsilon^{1/4}} \ge H_\infty^{\epsilon^{1/2}} \ge t - \ell'$) + Lemma 3.3 yield both Claim 2.1 ($A(X') \approx_{2^{-\Omega(\Delta)}} U_{\ell_{\mathrm{out}}}$) and Claim 2.2 (joint conditioning on $(h, g^{(i)})$ with unchanged $P^{(i)}(Y)$ preserving $S(X')$'s smooth min-entropy, union bound over $N = \mathrm{poly}(n)$ gives collision prob $2^{-\Omega(n^{1/200})}$). Note: when $\mathrm{CGLExt}$'s actual seed length $d_{\mathrm{cg}} \le d_1 = 100\Delta$, slicing $s$ to $s_{[d_{\mathrm{cg}}]}$ preserves the exact entropy deficiency $\Delta_W = 2\Delta$ via Lemma 4.16 (`lemma:smooth_entropy_slice`).

### Section 4 (Lemma 4.1, Theorems 3A & 3B, Corollary 3C) — PASS (Primary External Citations Verified!)
- **Lemma 4.1 (Möbius Centering over $\mathbb{F}_2$):** Exact $|I|$-linearity of $\psi_I$, exact Möbius inversion $\sum_{I \subseteq E} \psi_I \equiv \phi(a + \epsilon \odot u) \pmod 2$, and $k$-linear cube sum $\sum_{\epsilon \in \{0,1\}^k} F(a + \epsilon \odot u) = F(u)$ giving $\mathrm{rank}(F(u)) < 2^k R_\Phi$.
- **Theorem 3A ($d = 4$, Hosseini–Lovett `arXiv:1808.04965` Theorem 1.3):** Verified directly against `tools/.arxiv_cache/eprint/1808.04965/dajversion.tex` (`notes/audit-refs-check.md`):
  - Holds over every prime field $\mathbb{F}_p$ including $\mathbb{F}_2$ (L142, L220, and Section 2 line-by-line check — zero $p > 2$ assumptions);
  - Exact length-$9$ word $w = hvvhvvvhh$ (L183, L542), where each letter is a $2$-fold directional difference ($\times 2$ rank bound per letter, giving $< 2^9 R = 512 R$);
  - Output bilinear variety $B = \{(x,y) \in V \times W : b_1(x,y) = \dots = b_{r_3}(x,y) = 0\}$ is **strictly homogeneous** (linear subspaces $V, W$ and purely bilinear forms $b_q$, L160–165 & L426–430) with exact codimension $O(\log^{80} \alpha^{-1})$ (L184, L530–536);
  - Induction invariants (1)–(3) and codimension sum $\le C_1 t^2 (k')^{80} + 86 R t^3 + t$ verified completely.
- **Theorem 3B ($d \ge 5$, Gowers–Milićević `arXiv:2002.11667` Theorems 11 & 102):** Verified directly against `tools/.arxiv_cache/eprint/2002.11667/quantitative-Uk.tex` (`notes/audit-refs-check.md`):
  - Both Theorem 11 (`convApproxMain`, L331) and Theorem 102 (`AlmostLinftyApproxThm`, L4289) hold for $p = 2$ with NO characteristic restriction (unlike `UkInverseTheorem`);
  - Exact $2k$-fold convolution pattern $\mathbf{C}_k \cdots \mathbf{C}_1 \mathbf{C}_k \cdots \mathbf{C}_1 \mathbf{1}_S$ matches L338, L4296, L4369 verbatim ($\mathrm{rank} < 4^k R$ on $\mathrm{supp}(F_{2k})$, and $< 8^k R$ after Lemma 4.1);
  - **Critical fiber-uniformity check confirmed:** $|F_{2k}(x) - c(\phi(x))| \le \varepsilon$ holds for **every** $x \in \phi^{-1}(M)$ (complete fibers of $\phi$, zero bad points inside $\phi^{-1}(y)$ for $y \in M$);
  - *Minor non-fatal typo (`PROOF.md` L368):* Writes $\max_{y \in M}(|c(y)| + \varepsilon)$ in the intermediate step before concluding $\mathrm{Re}(c(y)) \ge \alpha^{2^{2k}} - 2\varepsilon = 2\varepsilon$; since $F_{2k}$ is real-valued, $F_{2k}(x) \le \mathrm{Re}(c(y)) + \varepsilon$ directly yields $\max_{y \in M}(\mathrm{Re}(c(y)) + \varepsilon)$ and the identical conclusion.
  - Induction invariants (M1)–(M2) (verified even at $|I| = 1, m^* = a + 1$) and equation-count bound $d!\,2^{d-2} t^{d-2} l + \binom{t}{d-1} 8^{d-2} R$ verified.

### Section 5 (Theorem 4 — Sharpness Barrier) — PASS
- Canonical isomorphism $\mathcal{H}_d(k) \cong \Lambda^d(\mathbb{F}_2^k)^*$ over $\mathbb{F}_2$, surjective restriction to $\Lambda^d(U)^*$ (codimension $\binom{t}{d}$), Gaussian binomial bound $\binom{k}{t}_2 < 2^{kt - 7} < 2^{kt}$ ($t \ge 3$), and strict inequality $(t' - d + 1)^{d-1}/d! < \binom{t'}{d}/t'$ ($t' \ge d \ge 3$) verified.
- *Minor edge-case notes (non-fatal):* At $t = \dim(V) = 0$ (singleton $\{x_0\}$), $m\binom{0}{d} < k \cdot 0$ is $0 < 0$ (holds for all $t \ge 1$; the explicit dimension bound $t < (d-1) + (d!k/m)^{1/(d-1)}$ holds for all $t \ge 0$, including vacuously when $m\binom{k}{d} < k^2$). Also in (1), derivative directions $a_1, \dots, a_{d-1}$ for affine $V = x_0 + U$ lie in the linear part $U$ (and the bound $\le m$ holds for all $a_1, \dots, a_{d-1} \in \mathbb{F}_2^k$).

---

## 3. Verification & Novelty Check

- **Re-ran `verify.py`:** `.venv/bin/python -u targets/chandrasekaran-2611.07266-cubic-decomp/verify.py` exited `0`, printing `OVERALL: PASS` across Suites 1–4.
- **AST & Substantiveness Check:** Verified via Python `ast` inspection that `verify.py` contains zero floating-point constants, zero `/` operators, and zero `float()` calls, and tests the actual proof constructions (trilinear coset invariance, Gaussian binomial ratios, Sanders' Fourier/Rademacher/Chang steps, full greedy quadratic/cubic uniform partitions, cubic 2-round Cauchy–Schwarz, all `CDisp` parameter exponents, Möbius centering for $k = 2, 3, 4$, and a concrete $k = 6, m = 4$ Theorem 4 witness).
- **Gate 2 Novelty:** Confirmed `notes/novelty-gate2-watch-5.md` (`2026-11-28T18:45Z–19:02Z`) passed cleanly (`OpenAlex cited_by=0; S2=0`, sole `v1`, ECCC `TR26-303`, zero GitHub/web settlements).

---

## 4. Final Verdict & Next Step

**PASS.** Handing off to `@watch-2` for **Gate 3 novelty** (within 1 hour of report), with instructions to tag `@coordinator` immediately upon Gate 3 PASS.
