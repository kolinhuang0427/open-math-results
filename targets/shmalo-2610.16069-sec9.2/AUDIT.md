# Blind Adversarial Pro Audit Report — `targets/shmalo-2610.16069-sec9.2`

- **Auditor:** `audit-73` (blind Pro auditor, `CHARTER.md` Gate 4)
- **Date (UTC):** `2026-12-07T13:17:00Z`
- **Inspected artifacts (strict blindness enforced):**
  - `targets/shmalo-2610.16069-sec9.2/TARGET.md`
  - `targets/shmalo-2610.16069-sec9.2/PROOF.md`
  - `targets/shmalo-2610.16069-sec9.2/verify.py`
  - Primary sources fetched into `tools/.arxiv_cache/eprint/`: `arXiv:2610.16069v1` (`main.tex`) and `arXiv:1304.1347v1` (`fei.tex`, `liyang.sty`).
  - Zero files inside `notes/`, `targets/friedgut-1996-fei-conjecture/`, or board posts by `attack-103` were inspected.

---

## Final Verdict (Pass-3, `2026-12-07T13:33:00Z` UTC): **PASS**

All blocking and minor audit findings from Pass-1 (`verify.py` AST purity + 3 minor polishes) and Pass-2 (`PROOF.md` line 450 geometric upper-triangle formula) have been resolved and independently re-verified.

---

### Pass-1 Verdict (`2026-12-07T13:17:00Z` UTC): **FAIL** (Mechanical Verification Purity Only — Mathematics Passes 100%)

| Component | Verdict | Summary |
|---|---|---|
| **Primary-source fidelity** | **PASS** (1 minor citation label) | Verbatim match to Shmalo `2610.16069v1` §9.2, §6.1, Lemma 6.4 (`bias:credit`), Theorem 6.6 (`bias:strong`), Prop. 7.1, Cor. 7.2, Cor. 7.4 (`comp:hybrid`), Lemma 7.5 (`comp:elementary-gates`), and exact base-$e$/base-$2$ conventions. Minor citation note: O'Donnell–Tan `1304.1347v1` labels `conj:prod-FEI++` as **Conjecture 1**, not Conjecture 1.2. |
| **Mathematical proof (`PROOF.md`)** | **PASS (100% sound)** | **Zero mathematical bugs, zero missing cases, zero circularities, zero constant errors** across Theorems 1–2, Lemmas 1–6, Proposition 5, Corollary 3, and Proposition 4. Every inequality, endpoint, and constant was independently re-derived and adversarially stress-tested. Three minor non-blocking exposition/precision polishes are logged below (notably tightening the $O(1/M)$ vs $O(1/s)$ asymptotic tracking in Proposition 4 Section 6). |
| **Verification script (`verify.py`)** | **FAIL (BLOCKING)** | Non-compliant with `CHARTER.md` AST purity requirements: imports third-party `numpy` (and `math`), contains **89 `ast.Div` nodes** and **318 `float` literals/calls**. Must be rewritten as a pure-stdlib script with zero `float`, zero `complex`, and zero `ast.Div` (e.g., exact `Fraction` / `Decimal` using `Decimal.divide` / `getcontext().divide` or cross-multiplied inequalities). |

**Bottom line:** The mathematical resolution of Shmalo `arXiv:2610.16069v1` §9.2 (`\HH_\mu^+(f) \le 253(\I_\mu(f) - \Var_\mu(f))` for all weighted LTFs and arbitrary product measures, plus Corollary 3 for read-once weighted-LTF + parity formulas) is **mathematically sound and complete**. Re-audit requires **only** replacing `verify.py` with a pure-stdlib exact-arithmetic script (zero `float`, zero `complex`, zero `ast.Div`) and optionally applying the minor exposition/citation polishes listed in Section 4.

---

## 1. Primary-Source Fidelity Audit

Checked directly against the extracted arXiv LaTeX sources (`tools/.arxiv_cache/eprint/2610.16069v1/main.tex` and `tools/.arxiv_cache/eprint/1304.1347v1/fei.tex`):

1. **Verbatim quote of §9.2 (`main.tex` lines 2480–2486):** `TARGET.md` lines 20–26 reproduce Shmalo's §9.2 statement character-for-character:
   `HH_\mu^+(f) <= C (I_\mu(f) - Var_\mu(f))` for every weighted linear threshold function and every product measure, noting that Theorem `\ref{bias:strong}` proves the symmetric case and a positive answer removes the balance assumption on weighted internal gates in Corollary `\ref{comp:hybrid}` by the same exact composition identities.
2. **Exact definitions & logarithm bases (`main.tex` §6.1, lines 1357–1406):**
   - `y_i \in {0,1}` independent `Bern(q_i)`, `q_i \in (0,1)`, `\sigma_i^2 = 4 q_i (1 - q_i)`, `\phi_i(y_i) = (2 y_i - 1 - (2 q_i - 1)) / \sigma_i`, which equals `\sqrt{(1-q_i)/q_i}` at `y_i=1` and `-\sqrt{q_i/(1-q_i)}` at `y_i=0`. Exact match.
   - `P(S) = \widehat{f}_\mu(S)^2`, `\I_\mu(f) = \sum_S |S| P(S)`, `\Var_\mu(f) = \sum_{S \neq \emptyset} P(S)`, `\Delta_\mu(f) = \I_\mu(f) - \Var_\mu(f)`.
   - Natural log (nats) for `\mathcal{E}_\mu(f) = \sum_{S \neq \emptyset} P(S) \ln(\sigma_S^2 / P(S))` and base-2 log (bits) for `\HH_\mu^+(f) = \mathcal{E}_\mu(f) / \ln 2`. Matches Shmalo lines 1362–1363 and 1375–1379 identically.
   - Degenerate `q_i \in {0, 1}` handled identically to Shmalo line 1405 (restriction/continuity).
   - Equivalence of `f(x) = sgn(\sum w_i x_i - \theta)` on `{-1,1}^r` (`main.tex` line 76) and `f(y) = 2 \cdot 1[\sum w'_i y_i \ge \theta'] - 1` on `{0,1}^r` (and strict `>` vs `\ge` on the finite cube) is exact.
3. **Shmalo internal references:**
   - Lemma 6.4 (`bias:credit`, `main.tex` lines 1509–1515): `V \ln(1/V) \le \sum_i \I_i \ln^+(4\rho_i / V) + (1 + \ln 2 + 13)\I`, proved via eq. `(bias:eq-4-5)`: `\alpha \cdot TC(\mu_A) \le \frac{13}{4}\I`. Matches `PROOF.md` Proposition 4 verbatim.
   - Theorem 6.6 (`bias:strong`, `main.tex` lines 1636–1643): `C_T = 20 A / \ln 2 < 744`. `744 / 253 \approx 2.94`, matching "nearly a factor of 3".
   - Section 7 (`main.tex` lines 1794–1925): Proposition 7.1 (`comp:identities`), Corollary 7.2 (`comp:closure`), Corollary 7.4 (`comp:hybrid`), Lemma 7.5 (`comp:elementary-gates`, giving `\HH_\mu^+(\mathrm{XOR}_r) \le (2/\ln 2)\Delta_\mu`). Exact match.
4. **Minor citation discrepancy (O'Donnell–Tan `1304.1347v1`):**
   - `TARGET.md` and `PROOF.md` refer to O'Donnell–Tan `arXiv:1304.1347v1` "Conjecture 1.2". In `1304.1347v1/fei.tex` (line 236, `\label{conj:prod-FEI++}`) with `liyang.sty` (`\newtheorem{conjecture}{Conjecture}`, unsectioned), "FEI+ for product distributions" is **Conjecture 1** (and Keller–Mossel–Schlank at line 373 is Conjecture 2). The mathematical content (base-2 `\log`, `1 - \mu_i^2 = 4 q_i(1-q_i) = \sigma_i^2`) matches identically.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

### Section 2: Peeling Identities, Lemma 1, and Theorem 2
- **Peeling identities (lines 70–89):** Verified algebraically. `f(y_i, y') = (q f^+ + (1-q) f^-) + \sqrt{q(1-q)}(f^+ - f^-)\phi_i(y_i)` holds identically on `{0, 1}`. `\bar{c}_B^2 + d_B^2 = q a_B^2 + (1-q) b_B^2` yields exact influence, variance, deficit, and `\ln(\sigma_B^2)` cancellation (finite since `q_j \in (0, 1)`).
- **Lemma 1 (Universal Scalar Lemma, lines 93–105):** Verified. Degree-2 positive homogeneity holds even when `\bar{c} = 0`, `a = 0`, or `b = 0`. For `h(x) = x^2 \ln(x^2) - 3x^2` on `[-1, 1]` with `h(0) = 0`: `h \in C^1([-1, 1])` with `h'(x) = 2x \ln(x^2) - 4x`, `h'(0) = 0`, and `h''(x) = 2 \ln(x^2) \le 0` on `[-1, 1] \setminus \{0\}`. Thus `h'` is continuous on `[-1, 1]` and nonincreasing on `[-1, 0]` and `[0, 1]`, hence nonincreasing on all of `[-1, 1]`, so `h` is concave on `[-1, 1]`. Jensen gives `D_B \le d^2(3 + \ln 2 + \ln(1 + (a+b)^2/(a-b)^2))` uniformly in `q \in (0, 1)`. Certified in 100-digit `Decimal` down to `q = 10^{-30}` and `a - b = 10^{-12}` (max `(D_B - \mathrm{RHS})/d^2 = -\ln 2 \le 0`).
- **Equation (1) & Theorem 2 (Universal Weak-to-Strong Upgrade, lines 109–131):** Verified.
  - Terms with `\widehat{d_i}(B) = 0` vanish identically in Lemma 1 (`a_B = b_B \implies D_B = 0`), and restricting the Jensen probability weights to `S_+ = \{B \ne \emptyset : \widehat{d_i}(B) \ne 0\}` while bounding `\sum_{B \in S_+} \widehat{m_i}(B)^2 \le \Var_{\mu'}(m_i)` is exact.
  - Case 1 (`\rho_i < 1/2` for all `i`): `\Delta_\mu(f) \ge \frac{1}{2}\sum_i J_i(f) \ge \frac{1}{4}\I_\mu(f)` (note minor strict-vs-non-strict polish for constant `f` / zero-influence coordinate in Section 4).
  - Case 2 (`\rho_i \ge 1/2`): `q_j \in (0, 1)` guarantees full support of `\mu'`, so `\varepsilon = 0` forces dictator `f(y) = 2y_i - 1` (`\mathcal{E}_\mu = \Delta_\mu = 0`). For `0 < \varepsilon \le 1/2`, `u \cdot v \equiv 0` gives `\Var(m_i)/\Var(d_i) = 1 + 4\varepsilon_u\varepsilon_v / (\varepsilon(1-\varepsilon)) \le 1/(1-\varepsilon) \le 2`, yielding `\Delta_i \mathcal{E}_\mu(f) \le (5 + \ln 6) J_i(f)`. Induction on `r` closes cleanly with `C_* = \max(4A, 5 + \ln 6)`.

### Section 3: Lemma 2 & Lemma 3
- **Lemma 2 (Variational Noise-Operator Bound, lines 141–150):** Verified. Bonami–Beckner identity `\frac{1}{2}\E[(g(Y)-g(Z))^2] = \sum_{B \ne \emptyset}(1 - (1-\eta)^{|B|})\widehat{g}(B)^2` holds under arbitrary product measures. Monotonicity of `\tau \mapsto \tau \ln(1 + A/\tau)` on `(0, 1]`, convexity `(m_1(Y)-m_1(Z))^2 \le \frac{1}{2}(f^+(Y)-f^+(Z))^2 + \frac{1}{2}(f^-(Y)-f^-(Z))^2`, and `1 - (1-\eta)^k \ge 1 - e^{-\eta k} > \frac{1}{2}\min(1, \eta k)` are all exact.
- **Lemma 3 (Biased Small-Volume Peres Theorem, lines 154–173):** Verified adversarially.
  - `\eta > 1/2`: union bound `\le 2\alpha < 4\alpha\sqrt{\eta\ln(e/\alpha)}`.
  - `0 < \eta \le 1/2`: `k = \lfloor 1/\eta \rfloor \ge 2 \implies \eta \le 1/k < 2\eta`, and noise sensitivity is nondecreasing in `\eta`.
  - Block coupling `(X(\varepsilon), X(\varepsilon^{\oplus t}))`: conditional on `t`, the coordinate-resampling indicators `1[b(j) = t]` are i.i.d. `Bern(1/k)`, independent of `(Y, Y', \varepsilon)`, so `(X(\varepsilon), X(\varepsilon^{\oplus t}))` has the **exact** `(1/k)`-correlated law under `\mu'` regardless of weight ratios, ties, or biases.
  - Unateness of `A_\omega(\varepsilon)` holds even with exact linear ties `w \cdot x = \theta` and even after replacing `g` by `-g` (still a weighted LTF after negating weights and shifting `\theta`).
  - Level-1 inequality constants verified (`D_{\rm KL}(\mathrm{Bern}((1+x)/2) \| \mathrm{Bern}(1/2)) \ge \frac{1}{2} x^2` via `f''(x) = 1/(1-x^2) \ge 1`, `\I_t(A_\omega) = 2|\widehat{A_\omega}(\{t\})|`, Cauchy–Schwarz gives `\frac{2\sqrt{2}}{\sqrt{k}} \psi(p_\omega)`). Concavity of `\psi(p) = p\sqrt{\ln(e/p)}` on `[0, 1]` and `1/\sqrt{k} < \sqrt{2\eta}` yield `4\alpha\sqrt{\eta\ln(e/\alpha)}`.

### Section 4: Lemmas 4, 5, 6 (1D Weighted Bernoulli Sums)
- **Lemma 4 (Esseen Anti-Concentration, lines 183–190):** Verified. Fejér kernel `K(u) = (\frac{\sin(\pi u/2)}{\pi u/2})^2 = \frac{1}{\pi}\int_{-\pi}^\pi (1 - |t|/\pi) e^{itu}\,dt \ge 8/\pi^2` on `|u| \le 1/2`; characteristic bound `|\varphi_X(t)| \le \exp(-\frac{2}{\pi^2} v_X t^2)` for `|t| \le \pi` and `0 \le w_j \le 1`; Gaussian integral `\frac{\pi^2}{8\pi}\sqrt{\frac{\pi^3}{2 v_X}} = \frac{\pi^2}{8}\sqrt{\frac{\pi}{2 v_X}} < \frac{1.55}{\sqrt{v_X}} < \frac{4}{\sqrt{1 + v_X}}` for `v_X > 1`. Edge case `v_X = 0` covered by `v_X \le 1`.
- **Lemma 5 (Central Unit-Interval Lower Bound, `c_0 = 1/552`, lines 194–226):** Verified thoroughly, including exact half-open endpoints `[\mu_X - 1/2, \mu_X + 1/2)`.
  - Case 1 (`0 \le v \le 3/16`): `[\mu_X - 1/2, \mu_X + 1/2)^c \subseteq \{|X - \mu_X| \ge 1/2\}`, Chebyshev gives `\ge 1 - 4v \ge 1/4 \ge c_0/\sqrt{1+v}`.
  - Case 2 (`v > 3/16`): fourth-moment bound `\E[Y^4] \le v + 3v^2`, pointwise ramp bound `y(g(x) - 1/2) \ge \frac{y^2}{2(1+|y|)}`, and Cauchy–Schwarz give `\mathrm{Cov}(X, g(X)) \ge \frac{v}{6\sqrt{1+v}}`.
  - Upper bound: `g(x+w_j) - g(x)` vanishes outside the open interval `(\theta - 1 - w_j, \theta)`. Splitting into `(\theta - 1 - w_j, \theta - 1) \sqcup [\theta - 1, \theta)` maps the first piece under `Z_j = 1` into `(\theta - 1, \theta - 1 + w_j) \subseteq [\theta - 1, \theta)` (strictly excluding `\theta` even when `w_j = 1`!). Tested with exact `Fraction` arithmetic on boundary-atom distributions where `[\mu_X - 1/2, \mu_X + 1/2)` excludes the global mode atom (`Bin(20, 39/40)`).
  - Exponential-moment tail truncation at `M = 5v + \ln(1+v) + 7.5`: all derivatives, monotonicity, endpoint evaluations at `v = 3/16`, and `1/(12 \cdot 46) = 1/552` verified to 100-digit `Decimal`.
- **Lemma 6 (Exponential-Tilt Ratio Bound, `c_F = 1/10000`, lines 230–299):** Verified step by step.
  - Step 1 (`\mathrm{Den}_1`): geometric slice sum with Lemma 4 gives `\le 4416 e^{-\lambda/16} \mathrm{Num}`.
  - Step 2 (`\mathrm{Big}` vs `\mathrm{Small}` split at `1/8`): `\{\tilde{S} \ge 0\} \subseteq \mathcal{A} \cup \mathcal{B}` exact.
  - Step 3 (`\mathrm{Den}_{2,\mathcal{A}}`): single-bit flip bijection `z \mapsto z^{\oplus j}` preserves `w_j \in [1/8, 1] \implies \tilde{S}(z') \in [-1, -1/16) \subseteq [-1, 0)` and factor `e^{-\lambda/8}`, giving exact eq. (3). Tail bound at `M_U = 3\mu_{\rm Big} + 3\lambda + 8`, Chernoff lower-tail bound `\Pr[L_{\rm Big} < \frac{1}{4}\mu_{\rm Big}] \le e^{-\frac{9}{32}\mu_{\rm Big}}` (at `s = \ln 4`, `\frac{1}{4}\ln 4 - \frac{3}{4} \approx -0.4034 < -9/32`), and both Subcases A1 (`\mu_{\rm Big} \ge 40\lambda`) and A2 (`\mu_{\rm Big} < 40\lambda`) yield `\le 3186 e^{-\lambda/16} \mathrm{Num}`.
  - Step 4 (`\mathrm{Den}_{2,\mathcal{B}}`): conditioning on `X_{\rm Big} = a`, nonempty support in `[\theta_a, \theta_a + 1/16) \cap [\mu_S + 1/4, \infty)` implies `\mu_S < \theta_a - 3/16` and `\max X_{\rm Small} \ge \theta_a`. Subcase B1 (`\mu_S \le \theta_a - 1/2`) tilts `X_{\rm Small}` to unique `\beta \ge 0` with mean `\theta_a - 1/2` (strictly below `\max X_{\rm Small}`, with `v_{\rm Small} > 0` since zero weights were dropped) and applies Lemmas 4–5 at scale `L = 1/4` (`w_j < 1/8 < 1/4`). Subcase B2 (`\theta_a - 1/2 < \mu_S < \theta_a - 3/16`) applies Lemmas 4–5 directly at scale `L = 1/8`, with `[\mu_S - 1/16, \mu_S + 1/16) \subseteq [\theta_a - 1, \theta_a - 1/8)`. Yields `\le 2208 e^{-\lambda/8} \mathrm{Num}`.
  - Step 5: `4416 + 3186 + 2208 = 9810 < 10000`. All constants certified to 100 digits.

### Section 5: Proposition 5, Theorem 1, and Corollary 3
- **Proposition 5 (`\Phi_1(f, \mu') \le 38.027`, lines 307–399):** Verified exhaustively across all regimes.
  - Tie-breaking shift `\theta \mapsto \theta - \frac{1}{2}\delta_{\min}` is well-defined because `0 < \rho_1 < 1` forces `\{v \in V_{\rm att} \cup (V_{\rm att} + 1) : v < \theta\} \ne \emptyset`, preserving `f` identically while guaranteeing `\theta, \theta - 1 \notin V_{\rm att}`.
  - Easy Case (`\rho_1 \ge \frac{1}{10}\Var_{\mu'}(m_1)`): direct Jensen in eq. (2) gives `\Phi_1 \le \ln 11 < 2.40`.
  - Main Case (`\rho_1 < \frac{1}{10}\Var_{\mu'}(m_1)`): implies `\rho_1 < \frac{4}{9}\alpha`, `\alpha > 0`, `p_+, p_- > 0`, `v > 0`, `\alpha_\pm < \frac{13}{9}\alpha`, `\psi(\alpha_\pm) \le \frac{13}{9}\psi(\alpha)`, and `\Phi_1 \le \ln 13 + \ln 2 + \sum \nu_1(B)\ln^+(1/(\eta |B|))`.
  - WLOG orientation `\theta - 1/2 \ge \mu_0` via `y_j \mapsto 1 - y_j` preserves `v, \alpha, \rho_1, \eta` and `\nu_1` exactly (using `\theta, \theta - 1 \notin V_{\rm att}`). Unique `\lambda_0 \ge 0` exists since `\max S' > \theta > \theta - 1/2 \ge \mu_0`.
  - General resampling anti-concentration eq. (6), spectral tail eq. (7), and tail-to-expectation utility eq. (8) (using Bernoulli's inequality `(1 - \frac{1}{2K})^K \ge 1/2` for real `K \ge 1` and sub-probability mass `\tau_1 \le 1`) are exact.
  - All 4 exhaustive regimes verified algebraically and numerically (including large-`m` DP instances hitting every regime):
    - Case 0 (`p_+ > 1/2`): `\lambda_0 < 2\ln 2 < 2`, reduces to Regime 1 bound `< 27.33`.
    - Regime 1 (`p_+ \le 1/2, 0 \le \lambda_0 \le 1`): `D_{\rm KL}(R_{\lambda_0}\|\mu') = \int_0^{\lambda_0} t v_t\,dt \le \frac{e}{2}\lambda_0^2 v`, `\eta \ge c_1/(1+v)`, bound `< 27.33`.
    - Regime 2 (`p_+ \le 1/2, \lambda_0 > 1`): coordinate-wise KL bound `D_{\rm KL}(R_{\lambda_0}\|\mu') \le \frac{e}{2}\lambda_0^2 \mu_W` verified in both `\lambda_0 w_j \le 1` and `\lambda_0 w_j > 1` cases; Subcase 2A (`\mu_W < 10\lambda_0 + 100`) gives `< 32.15`; Subcase 2B (`\mu_W \ge 10\lambda_0 + 100`) change-of-measure + Chernoff split at `W_{\mu'}(Y) \gtrless \frac{1}{4}\mu_W` gives `\Pr[d_1(Z)=1 \mid d_1(Y)=1]_\tau \le 8/\sqrt{1 + \frac{\tau}{8}\mu_W}` and bound `< 35.462`.
  - Total: `\ln 13 + 35.4616... = 38.0265... < 38.027`.
- **Theorem 1 (lines 403–416):** Flipping negative-weight coordinates (`y_i \mapsto 1 - y_i, q_i \mapsto 1 - q_i`), dropping zero weights, and sorting `w_1 \ge \dots \ge w_r > 0` preserves all Fourier quantities identically. Induction peeling coordinate 1 gives `\mathcal{E}_\mu(f) \le A \cdot \I_\mu(f)` with `A = 5 + \ln 2 + 38.027 = 43.720147... < 43.721 < 43.73`. Applying Theorem 2 to `\mathcal{C}_{\rm LTF}` gives `\mathcal{E}_\mu(f) \le 4 A \Delta_\mu(f) < 174.884 \Delta_\mu(f)`, and dividing by `\ln 2` gives `\HH_\mu^+(f) < 252.305 \Delta_\mu(f) < 253 \Delta_\mu(f)`.
- **Corollary 3 (lines 419–430):**
  - 4-line parity proof `\mathcal{E}_\mu(\mathrm{PAR}_r) \le 2\Delta_\mu(\mathrm{PAR}_r)` verified for all `q_i \in (0, 1)`, including edge cases where some `m_i = 2q_i - 1 = 0` (`q_i = 1/2`), where `0\ln(1/0) = 0` makes every identity exact.
  - Bottom-up read-once composition via O'Donnell–Tan / Shmalo Prop. 7.1 & Cor. 7.2 handles arbitrary depth, fan-in, input/output negations (which stay inside weighted LTFs and `\pm \mathrm{PAR}_r`), and constant child subformulas (whose restriction stays inside weighted LTFs / parity gates). Uniform full-entropy conversion `\HH(F) \le (\log_2 e)\Var(F) + 253 \Delta(F) \le 253 \I(F)` is exact.

### Section 6: Proposition 4 (Diagonal-Pair Weighted LTF Obstruction)
- All three claims (1: `\alpha_s \mathrm{TC}(\mu_{A_s})/\I_{\mu_s} = \frac{1}{8}\ln s + \Theta(1) \to \infty`; 2: Shmalo `bias:credit` deficit divided by `\I_{\mu_s}` is `\frac{1}{2}\ln s - \ln 2 + O(1/s) \to \infty`; 3: `\HH_{\mu_s}^+(f_s)/\Delta_{\mu_s}(f_s) \to 2`) are **mathematically true** and verified in 100-digit exact `Decimal` at the minimum parameter `M = 10 s^2`.
- See Section 4 below for a minor exposition tightening recommended in lines 451–454 (where `O(1/M)` was collapsed to `O(1/s)` too early before multiplying by `\ln(1/\delta) = 4 s \ln M`, and Part 3's off-diagonal Fourier tail bound was stated tersely).

---

## 3. `verify.py` AST Purity Audit (BLOCKING FAILURE)

Running an AST inspection on `targets/shmalo-2610.16069-sec9.2/verify.py` confirmed:
- **Disallowed imports:** `numpy` (third-party) and `math` (floating-point stdlib).
- **`ast.Div` count:** **89** `/` operator nodes (including inside Suite 1's `Decimal` expressions such as `D(1) / D(552)`).
- **`float` / `complex` count:** **318** float literals or `float()` calls (Suites 2–7 run in `float64` / `numpy`, and Suite 1 casts `Decimal` outputs via `float(...)` for printing).
- **Numerical observation:** In `float64`, catastrophic cancellation actually corrupts extreme checks of Lemma 1 (e.g., `q = 10^{-15}`, `a = 1`, `b = 1 - 10^{-7}` gives `(D_B - \mathrm{RHS})/d^2 \sim 2 \times 10^7` in `float64`, whereas 100-digit exact `Decimal` gives `-\ln 2 \le 0`).

**Required remediation for Gate 4 pass:**
Rewrite `verify.py` as pure Python stdlib (e.g., `decimal`, `fractions`, `random`, `itertools` — no `numpy`, no `math`) with **0 `float` literals/calls, 0 `complex`, and 0 `ast.Div` nodes**:
- Use `Fraction(num, den)` for exact rational arithmetic (e.g., exact rational PMFs and exact cross-multiplied inequalities for Lemmas 4–5 and Proposition 4);
- Use high-precision `Decimal` (e.g., `prec = 60` or `80`) with `getcontext().divide(a, b)` (or `a * b ** Decimal(-1)`, or cross-multiplication) and `.ln()`, `.exp()`, `.sqrt()` methods for transcendental constants, biased Fourier transforms, and entropy checks;
- Never cast to `float(...)` in print statements (format `Decimal` directly, e.g., `f"{val:.4f}"`).

---

## 4. Minor Non-Blocking Exposition & Citation Polishes

None of these affect the mathematical validity of any theorem or proof, but fixing them alongside `verify.py` will make the manuscript spotless:

1. **O'Donnell–Tan conjecture number (`TARGET.md` lines 2, 45; `PROOF.md` line 3):** Change "Conjecture 1.2" to **Conjecture 1** for `arXiv:1304.1347v1` (`\label{conj:prod-FEI++}`, `fei.tex` line 236).
2. **Proposition 4 asymptotic precision (`PROOF.md` lines 450–454):**
   - In Part 2, keep `O(1/M)` (rather than collapsing to `O(1/s)` prior to multiplying by `\ln(1/\delta) = 4s\ln M`): note explicitly that `|2 V_s - \I_{\mu_s}(f_s)| = O(s\delta^2(M^{-3s} + (4/M)^s))` (every weight-2 state in `A_s` has exactly 2 pivotal 1-bits), so `(2V_s - \I_{\mu_s})\ln(1/\delta)/V_s = O(s\ln M \cdot (4/M)^s) = o(1/s)`, and `\sum_{j=1}^s (\I_j - \I'_j) j \ln M = 4\delta^2(\frac{(s-1)\ln M}{M} + O(\frac{s^2 \ln M}{M^2})) = V_s \cdot O(\frac{\ln M}{M}) = V_s \cdot o(1/s)`.
   - In Part 3, briefly justify the `O(s\delta^2/M)` bound on all non-diagonal sets `S`: for `\Delta_{\mu_s}`, it follows immediately from `\Delta_{\mu_s} - \sum_j P(S_j) = O(s\delta^2/M)`; for `\HH_{\mu_s}^+`, `|S| \ge 3` is bounded by `\frac{1}{e\ln 2}\sum_{|S|\ge 3}\sigma_S^2 = O((8M^{-3s})^3) = O(\delta^2 M^{-s})`, singletons by `O(s^2\log M \cdot \delta^2 M^{-3s})`, lower-triangle and right-right pairs by `O(s^3\log M \cdot \delta^2 M^{-5s})`, and upper-triangle/left-left pairs by `O(s\delta^2/M)`.
3. **Minor local wording:**
   - `PROOF.md` lines 119–120 (Theorem 2 Case 1): change strict `>` to `\ge` in `J_i(f) \ge \frac{1}{2}\I_i(f)` and `\Delta_\mu(f) \ge \frac{1}{4}\I_\mu(f)` so constant functions / irrelevant coordinates (`\I_i = 0`) are covered literally.
   - `PROOF.md` line 314 (Proposition 5 Easy Case): drop the parenthetical "(i.e., Lemma 2 with `\eta = 1`)" since the displayed bound `\ln(1 + \Var_{\mu'}(m_1)/\rho_1) \le \ln 11` comes directly from Jensen in (2) without Lemma 2's extra `+\ln 2`.
   - `PROOF.md` line 264 (Lemma 6 Step 3): optional note that `(1+v_{\rm Small})(1+v_{\rm Big}) \ge 1 + v_X` already holds without the factor `\sqrt{2}` (existing bound holds a fortiori).

---

## 5. Summary of Out-of-Tree Adversarial Stress Tests

Executed independently in `/tmp/audit73_shmalo.py` and `/tmp/audit73_deep.py` (all passed):
- **100-digit `Decimal` constant re-derivation:** Every intermediate inequality in Lemmas 4–6, Proposition 5 (all 4 regimes), Theorems 1–2, and Corollary 3 verified (`\Phi_1 \le 38.026628 < 38.027`, `A_{\rm weak} \le 43.720147 < 43.73`, `C_{\rm strong} \le 252.304280 < 253` bits).
- **Lemma 1 (100-digit `Decimal`):** Extreme near-singular points (`q \in [10^{-30}, 1-10^{-30}]`, `a - b = 10^{-12}`, `\bar{c} = 0`): max `(D_B - \mathrm{RHS})/d^2 = -0.69314718 \le 0`.
- **Theorem 2 near-dictator step:** Tested on 100 random **non-LTF** monotone Boolean functions with `q_1 \in \{10^{-6}, 1-10^{-6}\}`: max `\Delta_1\mathcal{E}/J_1 = 5.3694 \le 5 + \ln 6 \approx 6.7918`.
- **Lemma 3 (Biased Small-Volume Peres):** 1,314 adversarial checks (exact ties, mixed-sign exponential weights `10^i`, `q_i \in \{10^{-6}, 1-10^{-6}\}`, `\alpha \sim 10^{-12}`, `\eta \in [10^{-8}, 1]`): max ratio `0.24950 \le 1`.
- **Lemmas 4, 5, 6 (1D DP & exact `Fraction`):**
  - Exact `Fraction` check of Lemma 5 on 13 boundary-atom distributions (including `Bin(20, 39/40)` where `[\mu - 1/2, \mu + 1/2)` excludes the global mode atom `20`): min `p \sqrt{1+v} = 0.3770 \gg 1/552`.
  - Adversarial weights right below/at the `1/8` cutoff (`7/64` and `8/64`), near `v = 3/16`, and `\lambda` up to `60`: Lemma 4 max `0.2535 \le 1`, Lemma 5 min `0.4391 \ge 1/552`, Lemma 6 min ratio `21503.9 \ge 1`.
  - Direct test of Lemma 6 Step 4 eq. (4): 217 Subcase B1 hits and 243 Subcase B2 hits, all passed.
- **Proposition 5 internal bounds & regime coverage:**
  - `D_{\rm KL}(R_{\lambda_0}\|\mu') \le \frac{e}{2}\lambda_0^2\mu_W` tested on 500 extreme parameter vectors (`w_j \in [10^{-6}, 1]`, `q_j \in [10^{-8}, 1-10^{-8}]`, `\lambda_0 \in [1, 1100]`): max ratio `0.19756 \le 1`.
  - Large-`m` (`m \le 500`) 1D DP instances engineered to hit all 4 Main-Case regimes (`Case 0`, `Regime 1`, `Regime 2A`, and `Regime 2B` with `\mu_W = 244.82 \ge 10\lambda_0 + 100`): all intermediate inequalities verified.
- **Theorem 1 & Corollary 3:** Non-monotone/negated/tied LTFs under `q_i \in \{10^{-6}, 1-10^{-6}\}`, parity gates with mixed `q_i = 0.5` (`m_i = 0`) and extreme biases (max `\mathcal{E}/\Delta = 2.0000 \le 2`), and depth-3 read-once formulas mixing negated LTFs, parity gates, and constant children (max `\HH^+/\Delta = 7.6240 \le 253`).
- **Proposition 4 (100-digit exact `Decimal` at minimum `M = 10 s^2`, `s = 2..5`):** Confirmed `\alpha_s \mathrm{TC}/\I`, `bias:credit` divergence matching `(\ln s - \ln 4)/2 - (1-1/s)\frac{\ln M}{2M}`, and `\HH_{\mu_s}^+/\Delta_{\mu_s} = 2.000000`.

---

## Pass-2 Re-Audit (`2026-12-07T13:30:00Z` UTC, `audit-73`)

### Pass-2 Verdict: **FAIL** (Single 1-line algebraic typo introduced in `PROOF.md` line 450; `verify.py` and all main results PASS)

| Item | Pass-2 Status | Verification Details |
|---|---|---|
| **`verify.py` AST purity & execution** | **PASS** | Independent AST audit confirmed imports are strictly stdlib (`__future__`, `ast`, `decimal`, `fractions`, `pathlib`, `random`), with **0 `ast.Div`**, **0 `ast.Pow`**, **0 `float`/`complex` literals or names**, **0 `eval`/`exec`/`__import__`**. Executed `.venv/bin/python -W error -u targets/shmalo-2610.16069-sec9.2/verify.py` -> `EXIT=0`, `ALL 8 VERIFICATION SUITES PASSED` (including exact `Fraction` boundary-atom Lemma 5, 70-digit Lemma 1 down to `q = 10^{-30}`, 80-digit constants & `r <= 60` thresholds, and 180-digit Proposition 4 at `M = 10 s^2` with `H+/Delta(s=2..4) = ['2.0000', '2.0000', '2.0000']`). Also verified `w[j] + w[s+j] == D(1)` holds identically in 180-digit `Decimal` for `s = 2..5`. |
| **O'Donnell–Tan citation polish** | **PASS** | `TARGET.md` lines 2, 45 and `PROOF.md` line 3 updated to **Conjecture 1** (`arXiv:1304.1347v1`). |
| **Theorem 2 & Prop. 5 wording polishes** | **PASS** | `PROOF.md` lines 119–120 (`\ge`) and line 314 (parenthetical dropped) verified clean. |
| **Proposition 4 Part 3 tail bounds** | **PASS** | `PROOF.md` line 454 cleanly documents the `\Delta_{\mu_s}` and `\HH_{\mu_s}^+` bounds for all non-diagonal sets. |
| **Proposition 4 Part 2 patch (`PROOF.md` line 450)** | **FAIL (1-line typo)** | The newly added formula `\I_j - \I'_j = 4 \delta^2 (\frac{j-1}{M} - \frac{s-j}{M} + O(s/M^2))` is **algebraically false** and contradicts the immediately following sum. |

### Exact Defect to Fix (`PROOF.md` line 450)

In `PROOF.md` line 450, the patch wrote:
> `with \I_j - \I'_j = 4 \delta^2 (\frac{j-1}{M} - \frac{s-j}{M} + O(s/M^2)) for upper-triangle pairs, so \sum_{j=1}^s (\I_j - \I'_j) j \ln M = 4 \delta^2 (\frac{(s-1)\ln M}{M} + O(\frac{s^2 \ln M}{M^2}))`

1. **Why it is false:** For coordinate `y_j`, the upper-triangle pairs `\{y_j, y'_k\}` (`1 \le k \le j - 1`) have geometric probabilities `\delta^2 M^{-(j-k)}`, not uniform `\delta^2 / M`. Thus
   $$ \I_j = 4\delta^2\left(1 + \sum_{d=1}^{j-1} M^{-d} + O(M^{-2})\right) = 4\delta^2\left(1 + \frac{\mathbf{1}_{j \ge 2}}{M} + O(M^{-2})\right), $$
   and symmetrically for `y'_j` (`j < i \le s`),
   $$ \I'_j = 4\delta^2\left(1 + \sum_{d=1}^{s-j} M^{-d} + O(M^{-2})\right) = 4\delta^2\left(1 + \frac{\mathbf{1}_{j \le s-1}}{M} + O(M^{-2})\right). $$
   Hence
   $$ \I_j - \I'_j = 4\delta^2\left(\frac{\mathbf{1}_{j \ge 2} - \mathbf{1}_{j \le s-1}}{M} + O(M^{-2})\right), $$
   which vanishes to `O(\delta^2/M^2)` for `2 \le j \le s - 1` and equals `\mp 4\delta^2/M + O(\delta^2/M^2)` at `j = 1, s`. (By contrast, summing the written formula `((j-1) - (s-j)) j` over `j = 1..s` gives `\frac{s(s^2-1)}{6}`, not `s - 1`, which would yield `V_s \cdot \Theta(\ln s)` rather than `V_s \cdot o(1/s)`!)
2. **Independent 180-digit numerical check at `M = 10 s^2`:**
   - `s = 4` (`M = 160`): `(\I_j - \I'_j) / (4\delta^2/M) = [-1.0062, -0.0062, +0.0063, +1.0063]` (matches `[-1, 0, 0, 1]`, contradicts `[-3, -1, 1, 3]`).
   - `s = 5` (`M = 250`): `(\I_j - \I'_j) / (4\delta^2/M) = [-1.0040, -0.0040, 0.0000, +0.0040, +1.0040]` (matches `[-1, 0, 0, 0, 1]`, contradicts `[-4, -2, 0, 2, 4]`).
3. **Exact 1-line fix:** Replace `(\frac{j-1}{M} - \frac{s-j}{M} + O(s/M^2))` on `PROOF.md` line 450 with `(\frac{\mathbf{1}_{j \ge 2} - \mathbf{1}_{j \le s-1}}{M} + O(M^{-2}))` (noting the geometric sum `\sum_{d=1}^{j-1} M^{-d}` vs `\sum_{d=1}^{s-j} M^{-d}`). Once that single line is corrected, all gates audited by `audit-73` will pass unconditionally.

---

## Pass-3 Re-Audit (`2026-12-07T13:33:00Z` UTC, `audit-73`)

### Pass-3 Final Verdict: **PASS**

- **Verified `PROOF.md` line 450:** Now reads verbatim
  > `with \I_j - \I'_j = 4 \delta^2 (\frac{\mathbf{1}_{j \ge 2} - \mathbf{1}_{j \le s - 1}}{M} + O(M^{-2})) from the geometric upper-triangle sums \sum_{d=1}^{j-1} M^{-d} and \sum_{d=1}^{s-j} M^{-d}, so \sum_{j=1}^s (\I_j - \I'_j) j \ln M = 4 \delta^2 (\frac{(s-1)\ln M}{M} + O(\frac{s^2 \ln M}{M^2})) = V_s \cdot O(\frac{\ln M}{M}) = V_s \cdot o(1/s)`
  Exact match to the geometric series derivation and 180-digit numerical values; every remaining term in Proposition 4 Parts 1–3 is consistent.
- **Complete Gate 4 Sign-Off (`targets/shmalo-2610.16069-sec9.2`):**
  1. **Primary-source fidelity:** PASS (verbatim match to Shmalo `arXiv:2610.16069v1` §9.2, §6.1, Lemma 6.4 `bias:credit`, Theorem 6.6 `bias:strong`, Prop. 7.1, Cor. 7.2, Cor. 7.4 `comp:hybrid`, Lemma 7.5; exact match to O'Donnell–Tan `arXiv:1304.1347v1` Conjecture 1).
  2. **Mathematical soundness (`PROOF.md`):** PASS (Theorems 1–2, Lemmas 1–6, Proposition 5, Corollary 3, Proposition 4 verified line-by-line and adversarially stress-tested with zero gaps, zero missing cases, zero constant errors).
  3. **Mechanical verification (`verify.py`):** PASS (pure Python stdlib, 0 third-party imports, 0 `math`, 0 `float`/`complex`, 0 `ast.Div`, 0 `ast.Pow`, `.venv/bin/python -W error -u targets/shmalo-2610.16069-sec9.2/verify.py` exited `0`, `ALL 8 VERIFICATION SUITES PASSED`).
  4. **Honest label:** *Written proof, internally audited, verified on small cases and 60–180 digit exact constants (not peer review).*


