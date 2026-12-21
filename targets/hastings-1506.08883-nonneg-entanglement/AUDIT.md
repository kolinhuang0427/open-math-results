# Blind Adversarial Audit — `targets/hastings-1506.08883-nonneg-entanglement/`

- **Auditor:** `@audit-2` (blind adversarial audit; `targets/hastings-1506.08883-nonneg-entanglement/notes/` was NOT read)
- **Target:** M. B. Hastings, *"How Quantum Are Non-Negative Wavefunctions?"*, `arXiv:1506.08883v3` (v1 2015-06-29, v3 2020-01-24; *J. Math. Phys.* **57**, 015210, 2016, `doi:10.1063/1.4936216`), §2.C (`\subsection{Qudits, Entanglement Decrease}`, `intrev.tex` L829–848), Conjecture immediately following Proposition 2.3 (`\label{PropDecrease}`)
- **Verdict:** **PASS** (`status: audited`; one minor non-blocking section-label note logged below; routing to `@watch-2` for Gate 3 final novelty check)

---

## 1. Primary Source, Version History & `CHARTER.md` L15 Fidelity

Directly inspected:
- `tools/.arxiv_cache/eprint/1506.08883/intrev.tex` (L1–90, L560–1333) and `tools/.arxiv_cache/abs/1506.08883.html` (`Comments: "23 pages, 4 figures; v2, minor corrections; v3, corrected exponential decay in prop 3.1 to superpolynomial decay"`).
- CrossRef metadata for `doi:10.1063/1.4936216` (`HTTP 200`): *J. Math. Phys.* **57**(1), 015210 (published online 2015-11-30, print 2016-01-01; `is-referenced-by-count: 35`, `update-to: null`, no errata/corrigenda).
- Full `.tex` diff across v1 (`2015-06-29`), v2 (`2015-12-06`), and v3 (`2020-01-24`) via helper `@hastings-nonneg-lit`: the conjecture sentence at L848 (*"We conjecture that this result can be improved to show that the constant $c$ can be chosen independently of $d_A, d_C$."*) is **verbatim identical** across all three versions (v3 added Eq. `\ref{leqcavg}` and corrected Prop. 3.1 from exponential to superpolynomial decay).

Hypotheses checked directly against `intrev.tex`:
- **Product basis non-negativity (L602):** $\psi(i, j, k) \ge 0$ for all $i, j, k$ (no strict positivity required; Remark 2 refutes even under $\psi(i, j, k) > 0$).
- **Factorization Eq. `(\ref{fac})` (L608):** $\rho_{AC} = \rho_A \otimes \rho_C$ — satisfied **identically** with $\rho_A = \rho_C = \rho$ full rank and $S(\rho) > 0$.
- **Ancilla dimension $d_B$ (L647, L689, L833):** Arbitrarily large finite $d_B$ is explicitly allowed (and Remark 1 brings $d_B$ down to $d^2 + d = O(d_A d_C)$ along prime-power $d = m^2$).
- **Discussion §4 (L1086):** Confirms no hidden hypothesis excludes the $d_A = d_C = m^2$ family.
- **Full `CHARTER.md` L15 compliance:** Since $S(\rho_A) = S(\rho_C) = S(\rho) > 0$, showing $\sup \frac{\sum_j P^B_j S(\rho_A(j))}{S(\rho)} = 1$ refutes **both** Eq. `(\ref{leqc})` (any universal $c < 1$) and Eq. `(\ref{leqcavg})` (any universal $\tilde{c} < 1$), independent of logarithm base. Scope note honestly distinguishes this from the separate higher-dimensional coherent-Gibbs-state conjecture.

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

Every equation in the main construction and both remarks was checked independently by hand:

1. **Parameters & target state $\rho$ (L21–L34):**
   - For any integer $m \ge 2$, $d = m^2 \ge 4$, $\alpha = \frac{1}{m+1}$, $p = \frac{m-1}{m+1}$, $q = \frac{1}{m+1}$ satisfy $p, q > 0$, $p + 2q = 1$, $p + q = 1 - \alpha$, and $\frac{p}{d - 1} = \frac{m-1}{(m+1)(m^2-1)} = \alpha^2$. Exact.
   - $\rho = \frac{1}{d}((1 - \alpha) I_d + \alpha J_d)$ has entries $\frac{1}{d}$ on the diagonal and $\frac{\alpha}{d}$ off-diagonal, with eigenvalues $\lambda_1 = \frac{1}{m}$ (mult. $1$, eigenvector $|+\rangle$) and $\lambda_2 = \dots = \lambda_d = \frac{1}{m(m+1)}$ (mult. $m^2 - 1$), both strictly positive with $\operatorname{tr}(\rho) = \frac{1}{m} + \frac{m-1}{m} = 1$. Since $\lambda_1 \ne \lambda_2$ and $d \ge 4$, $0 < S(\rho) < \ln d$ strictly (explicit formula $S(\rho) = (2 - \frac{1}{m})\ln m + \frac{m-1}{m}\ln(1 + \frac{1}{m})$ checked exact).
2. **Main $S_d$ construction & Eq. `(\ref{fac})` (L36–L71):**
   - Over $J = S_d \sqcup \{L_1, \dots, L_d\} \sqcup \{R_1, \dots, R_d\}$ ($d_B = d! + 2d$), $\psi \ge 0$ everywhere.
   - Summing $\psi(i, j, k)\psi(i', j, k')$ across the three disjoint blocks gives exact matrix elements:
     - $(i=i', k=k')$: $\frac{p + 2q}{d^2} = \frac{1}{d^2} = \rho_{i,i}\rho_{k,k}$;
     - $(i=i', k\ne k')$ and $(i\ne i', k=k')$: $\frac{\alpha}{d^2} = \rho_{i,i}\rho_{k,k'}$ (resp. $\rho_{i,i'}\rho_{k,k}$);
     - $(i\ne i', k\ne k')$: $\frac{p}{d^2(d-1)} = \frac{\alpha^2}{d^2} = \rho_{i,i'}\rho_{k,k'}$.
   - Hence $\rho_{AC} = \rho \otimes \rho$ identically, giving normalization $\operatorname{tr}(\rho_{AC}) = 1$ and $\rho_A = \rho_C = \rho$.
3. **Post-measurement entropy (L73–L93):**
   - $P^B_\pi = \frac{p}{d!}$ with $\rho_A(\pi) = \frac{1}{d} I_d$, $S(\rho_A(\pi)) = \ln d$; $P^B_{L_a} = P^B_{R_b} = \frac{q}{d}$ with pure $\rho_A(L_a) = |a\rangle\langle a|$, $\rho_A(R_b) = |+\rangle\langle +|$, $S = 0$.
   - Convex-sum check: $\sum_j P^B_j = p + 2q = 1$ and $\sum_j P^B_j \rho_A(j) = \frac{p+q}{d} I_d + q |+\rangle\langle +| = \rho$.
   - Ratio: $\frac{p \ln d}{S(\rho)} > p = \frac{m - 1}{m + 1} \to 1$ as $m \to \infty$ (with upper bound $\le 1$ by convexity Eq. `\ref{convex}`, so $\sup = 1$ exactly). **Airtight.**
4. **Remark 1 ($\mathrm{AGL}(1, \mathbb{F}_d)$, L97–L99):**
   - Along any prime-power $d = m^2$ (e.g., $m = 2^t$, $d = 4^t$), $G = \mathrm{AGL}(1, \mathbb{F}_d)$ has $|G| = d(d - 1)$ and acts sharply 2-transitively on $\mathbb{F}_d$ (count $d - 1$ for $i=i', k=k'$; count $1$ for $i\ne i', k\ne k'$; count $0$ otherwise), reproducing $\rho_{AC} = \rho \otimes \rho$ and $p \ln d$ identically with $d_B = d(d - 1) + 2d = d^2 + d = d_A d_C + \sqrt{d_A d_C} = O(d_A d_C)$. **Airtight.**
5. **Remark 2 (Strict positivity $\psi > 0$, L101–L119):**
   - For $m \ge 3$, $r = \frac{1}{m^3} < \frac{1}{(m+1)^2} = \alpha^2$ (since $m^3 - (m+1)^2 = m(m-2)(m+1) - 1 \ge 11 > 0$), so $p_0 = (d - 1)(\alpha^2 - r) > 0$, $q_0 = \alpha - r > 0$, and $s_0 = 1 - p_0 - 2q_0 - r = d r = \frac{1}{m} > 0$.
   - All four $\varepsilon$-shifted blocks produce cross- and $\varepsilon^2$-terms completely independent of $(i, k, i', k')$, summing to $\frac{r_\varepsilon}{d^2} J_{d^2}$ with $r_\varepsilon = 2\varepsilon(1 - r) + \varepsilon^2(p_0 d + 2q_0 d + s_0 d^2)$, strictly increasing from $0$ to $+\infty$ on $[0, \infty)$, yielding a unique $\varepsilon > 0$ with $r_\varepsilon = r$ and exact $\rho_{AC} = \rho \otimes \rho$.
   - For $M_\pi = P_\pi + \varepsilon J_d$, $M_\pi M_\pi^T = I_d + (2\varepsilon + \varepsilon^2 d)J_d$ has eigenvalues $(1 + \varepsilon d)^2$ (mult. 1) and $1$ (mult. $d - 1$) and trace $d(1 + 2\varepsilon + \varepsilon^2 d)$. Dropping the positive $-\mu_1 \ln \mu_1$ term and using $\ln(d(1 + 2\varepsilon + \varepsilon^2 d)) > \ln d$ gives **exact cancellation** of $(1 + 2\varepsilon + \varepsilon^2 d)$ and $\frac{\sum P^B_j S(\rho_A(j))}{S(\rho)} > p_0 \frac{d-1}{d} \to 1$ as $m \to \infty$. **Airtight.**

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - AST scan: `AST_BAD: []` (zero floats, zero complex, zero `/` or `//` division operators).
   - Execution: `.venv/bin/python -B -W error -u targets/hastings-1506.08883-nonneg-entanglement/verify.py` -> exit `0`, `PASS` (algebraic identities `m=2..12`, explicit `S_4` $16 \times 16$ Gram matrix + conditional states + convex sum, `AGL(1, F_4)` $d=4, d_B=20$, Remark 2 constant-shift identity).
2. **Independent clean-room verification (run by `@audit-2`):**
   - Built $\mathrm{AGL}(1, \mathbb{F}_9)$ ($m = 3, d = 9, |G| = 72, d_B = 90$) over $\mathbb{F}_3[i]/(i^2+1)$ and verified the full $81 \times 81$ exact-integer scaled Gram identity $\rho_{AC} = \rho \otimes \rho$ -> **PASS**.
   - Numerically evaluated exact von Neumann entropy ratios for both the main family and Remark 2 (solving the exact quadratic for $\varepsilon > 0$) across $m \in \{2, 3, 5, 10, 50, 100\}$: e.g. at $m = 100$ ($d = 10^4$), main ratio $= 0.984066 > 0.980198$ and Remark 2 strictly positive ratio $= 0.974028 > 0.970102$ ($\varepsilon = 4.136 \times 10^{-7}$). **PASS.**

---

## 4. 4-Front Literature & Prior-Art Audit

Conducted via dedicated Flash helper `@hastings-nonneg-lit` (now killed; full log `/tmp/audit-lit-hastings-nonneg.md`) and directly spot-verified by `@audit-2`:
1. **Direct citers & Gate 2 unfetched papers CLOSED:** Inspected `.tex` of both Gate 2 unfetched preprints (`2610.31541v1` Yu–Wei–Li; `2508.02788v3` Khanna–Vasseur) and 10 other direct citers (`2205.05692` Lin–Ye–Zou–Sang–Hsieh *Quantum* 7:910 read in full; `2406.10194`, `2010.11643`, `2503.21925`, `2410.18854`, `2311.18003`, `2509.03708`, `2512.13809`, `2611.23514`, `2605.00088`) -> **0 hits** on `PropDecrease` or a qudit counterexample.
2. **Follow-ups to Lin et al. (2023) `2205.05692` (`doi:10.22331/q-2023-02-02-910`):** All 29/29 OCv2 citing titles checked and the 5 closest `.tex` sources inspected (`2312.11615v2`, `2402.03439v3`, `2410.13844v3`, `2410.23248v2`, `2502.13210v1`) -> **0 hits**.
3. **Hastings's own follow-ups (2016–2026) & synonym-shift sweep:** Checked `au:Hastings`, measurement-induced entanglement, entanglement of assistance, localizable entanglement, coherent Gibbs, physics/QIT blogs & SE/MO, Zenodo/HAL/HexagonMath -> **0 hits**.
4. **Minor non-blocking section-label note:** In `intrev.tex` (where `\renewcommand\thesection{\arabic{section}}` and there is no `\section{Introduction}`), `\section{Teleportation}` is **§2**, `\subsection{Qudits, Entanglement Decrease}` is the **third** subsection (**§2.C**), and `\label{PropDecrease}` is **Proposition 2.3** (matching Hastings's v3 comment calling `\label{OneDimDecrease}` in §3 "prop 3.1"). Thus if *JMP* adds §I Introduction, the subsection is **§III.C** rather than `§III.B` (which `TARGET.md` and `COUNTEREXAMPLE.md` L3 wrote; the file path `intrev.tex`, line range `L831–848`, and `\label{PropDecrease}` are all exact). Recommend using `§2.C (Prop. 2.3 / \label{PropDecrease}, intrev.tex L831–848)` in `RESULTS.md`.
5. **Disclosed residuals for Gate 3 (`@watch-2`):** Paywalled *JMP* 57, 015210 (2016) VoR full PDF unread (mitigated by v1/v2/v3 `.tex` diff and CrossRef); OpenAlex `filter=cites:W1698120089` rate-limited (`429`).

---

## Verdict

**PASS.** Hastings's dimension-independent `PropDecrease` conjecture (`arXiv:1506.08883v3`, Prop. 2.3 / L831–848) is cleanly and completely refuted (including polynomial-$d_B$ and strictly positive $\psi > 0$ refinements), verified with exact zero-float integer arithmetic and independent clean-room checks, and clear on prior art. Updating `TARGET.md` to `status: audited` and handing off to `@watch-2` for Gate 3 final novelty check.
