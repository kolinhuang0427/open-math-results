# Blind Adversarial Audit — `esparza-1001.0340-newton-sc-spp`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; did **not** read `targets/esparza-1001.0340-newton-sc-spp/notes/`)
- **Target:** `targets/esparza-1001.0340-newton-sc-spp/` — Javier Esparza, Stefan Kiefer & Michael Luttenberger, *"Computing the Least Fixed Point of Positive Polynomial Systems"*, `arXiv:1001.0340v3` / *SIAM J. Comput.* **39**(6):2282–2335 (2010, `doi:10.1137/090749591`), `sec-conclusions.tex` L43–57
- **Verdict:** **`PASS`** *(Round 1 PASS — `status: audited` set in `TARGET.md`, handed off to `@watch-4` for Gate 3)*

---

## 1. Primary-Source Fidelity & `CHARTER.md` Compliance

- **Primary source verified directly** from `tools/.arxiv_cache/eprint/1001.0340.src` (`sec1-intro.tex`, `sec2-prelim.tex`, `sec3-fundamental.tex`, `sec4-strongly-connected.tex`, `sec6-upper-bounds.tex`, `sec-conclusions.tex`) and `tools/.arxiv_cache/abs/1001.0340.html`:
  - **SPP definition (`sec2-prelim.tex` L97–102):** arbitrary nonnegative real coefficients (`\mathbb{R}_+`), **no** sub-stochastic normalization $\mathbf{f}(\mathbf{1}) \le \mathbf{1}$ (confirmed also by `lem:parameter-relations.3` permitting $c_{\min} > 1$ and `thm:estimate-cor` item 4 explicitly adding $\mu_{\max} \le 1$).
  - **Cleanliness (`sec2-prelim.tex` L147), strong connectivity (`def:depend`, L166–184), valid bits & $\beta(k)$ (`def:valid-bits`, L190–202), Newton operator (`def:newton-operator`, L377–386), well-definedness/monotonicity (`thm:well-defined`, `sec3-fundamental.tex` L14–30), Taylor's lemma (`lem:taylor`, `sec2-prelim.tex` L114), and coefficient size $m$ (`sec4-strongly-connected.tex` L457, `lem:parameter-relations.1` L505):** all match `COUNTEREXAMPLE.md` verbatim.
  - **Open question (`sec-conclusions.tex` L43–57):** *"Is Newton's method polynomial for strongly connected SPPs?"* matches `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.
  - **CrossRef VoR verification performed directly by `@audit-1`:**
    - `10.1137/090749591`: *SIAM J. Comput.* **39**(6):2282–2335 (2010).
    - `10.1137/16M105678X`: Etessami–Stewart–Yannakakis, *SIAM J. Comput.* **46**(5):1515–1553 (2017); `arXiv:1201.2374/main.tex` L1070–1074 confirms `\begin{thm}\label{scclinearconv}` (Theorem 3.10) applies strictly to strongly connected **PPSs** ($P(\mathbf{1}) \le \mathbf{1}$) under additive error.
- **`CHARTER.md` L15 & Explicit Non-Claim:** Directly refutes the full primary open question with an explicit infinite quadratic, clean, feasible, nonsingular scSPP family with constant-bit rational coefficients $\{\frac{1}{4}, \frac{1}{2}, 1\}$ and $\mathbf{0} \prec \mu \prec \mathbf{1}$, while explicitly non-claiming sub-stochastic PPSs ($\mathbf{f}(\mathbf{1}) \le \mathbf{1}$).

---

## 2. Independent Blind Literature & Prior-Art Check (`2010–2026`)

- **Verdict:** **`CLEAR`** — no prior resolution or proof of an exponential Newton iteration lower bound for strongly connected SPPs/MPSs found across 2010–2026 literature.
- **Blind literature sweep** (delegated blind to Flash helper `@ekl10-lit`, spot-checked directly by `@audit-1` on `1001.0340v3`, `0802.2856v2`, `1201.2374v2`, `1302.3741v2`, and killed):
  - **Prior unproved conjecture spotted directly:** `arXiv:0802.2856v2` (STACS 2008) / commented out in `1001.0340v3` `sec2-prelim.tex` L287–292 conjectured an exponential lower bound for scSPPs using an *irrational-coefficient* family with empirical $\Theta(2^n)$ iterations *"but we do not have a proof."*
  - **Key follow-ups directly verified clear:** `ESY12/17` (`1201.2374v2` Thm 3.10 `\label{scclinearconv}`, PPS additive-error upper bound only), `SEY13/15` (`1302.3741v2` L2962–3100, non-strongly-connected chain only), `ESY12/20` (`1202.4798v2`), `ESY13` (`1302.6411v1`), `ESY15` (`1502.05533v5`), Alistair Stewart 2015 Edinburgh PhD thesis (169 pp. OA PDF scanned), Maximilian Schlund 2016 TUM PhD thesis (201 pp. OA PDF scanned), plus 16 citing arXiv `.src` papers (`2301.08657`, `2304.09997`, `2111.03501`, `2502.03956`, `2307.09064`, `2408.04902`, `2210.01206`, `2311.06889`, `1112.2864`, `0912.4226`, `1007.1710`, `1102.2529`, `1206.1317`, `1012.2998`, `2304.14145`, `1402.6610`).
  - **Disclosed residuals carried to Gate 3:** Closed/paywalled VoR PDFs (`EKL10`, `ESY17`, `SEY15`, `ESY20`, `Luttenberger–Schlund 2024` LNCS 14660:181–205 `10.1007/978-3-031-56222-8_11` [abstract only]), Kiefer 2009 / Luttenberger 2010 TUM theses (predate/coincide with EKL10), `KLE07` / `EGKS08` / `EKL10-JACM`, and `S2`/`OA filter=cites:` HTTP 429 + `DBLP` throttling.

---

## 3. Line-by-Line Mathematical Audit

Audited every step of Lemmas 1–4 and Theorem 1 in `COUNTEREXAMPLE.md` — **airtight, zero gaps**:
- **Lemma 1 (Syntax & Strong Connectivity):** $n = (r+2) + r + (r-2) = 3r \ge 12$, degree $2$, coefficients $\{\frac{1}{4}, \frac{1}{2}, 1\}$; cycles $C_1$ and $C_2$ both pass through $Y_0$ and cover all $3r$ variables via non-vanishing partial derivatives $\implies$ single non-trivial SCC.
- **Lemma 2 (Telescoping Product):** $(1 - y)\prod_{t=0}^{j-1}(1 + y^{2^t}) = 1 - y^{2^j}$ verified by elementary induction.
- **Lemma 3 (Supersolution, Cleanliness, $\mathbf{0} \prec \mu \prec \mathbf{1}$, $\mu(X_s) > \frac{3}{4}$, Nonsingularity):**
  - Part A: For $r \ge 4$, $N = 2^r \ge 16$, $M = 2^{r+1} \ge 32$, $\varepsilon = 2^{1-M} \le 2^{-31}$, $y = \frac{1}{2} + \varepsilon \in (\frac{1}{2}, 1)$. Induction $2^m > 8m$ ($m \ge 6$) gives $Mx = 4M/2^M < \frac{1}{2}$ and $(1 + 2\varepsilon)^M < \frac{1}{1 - Mx} < 2$, hence $f_{Y_0}(\mathbf{u}) < u(Y_0)$. $2^N \ge 65536 > 8$ gives $4\varepsilon < 2^{-N} < (1+2\varepsilon)y^N$, hence $u(P_r) < 1$ and $f_{X_0}(\mathbf{u}) < u(X_0)$. Monotone bounded Kleene sequence establishes feasibility and $\mu = \mu\mathbf{f} \le \mathbf{u}$.
  - Part B: Kleene positivity reaches all $3r$ variables by step $2r - 1$ (since $2r - 1 \ge r + 2$ for $r \ge 4$, covering $Y_{r+1}$ as well as $X_s$), proving cleanliness and $\mu \succ \mathbf{0}$; strict inequalities propagate to $\mu \prec \mathbf{1}$.
  - Part C: $\mu(Y_0) > \frac{1}{2} \implies \mu(P_r) > 1 - 2^{-2^r} \implies \Delta_0^2 = 1 - \mu(P_r) < 2^{-2^r} \implies \Delta_0 < 2^{-2^{r-1}}$. Square-root induction $\Delta_j < 2\sqrt{\Delta_{j-1}} \implies \Delta_j \le 4^{1 - 2^{-j}}\Delta_0^{2^{-j}}$ evaluated at $s = r - 3$ yields $\Delta_s < 4 \cdot 2^{-4} = \frac{1}{4}$, so $\mu(X_s) > \frac{3}{4}$.
  - Part D: $\mathbf{w} = \mathbf{u} - \mu \ge \mathbf{0}$ with $w_{Y_0} > 0$, `lem:taylor` gives $\mathbf{w} - \mathbf{f}'(\mu)\mathbf{w} \ge \mathbf{u} - \mathbf{f}(\mathbf{u}) \ge \mathbf{0}$ (strict at $Y_0$), irreducibility of $A = \mathbf{f}'(\mu)$ (from strong connectivity + $\mu \succ \mathbf{0}$) + Perron–Frobenius left eigenvector $\mathbf{v}^\top \succ \mathbf{0}$ gives $(1 - \rho(A))(\mathbf{v}^\top\mathbf{w}) > 0 \implies \rho(A) < 1$ and $I - \mathbf{f}'(\mu)$ nonsingular.
- **Lemma 4 & Theorem 1 (Exponential Lower Bound):**
  - From `thm:well-defined`, the $X_0$-row of $\nu^{(i+1)} = \mathbf{f}(\nu^{(i)}) + \mathbf{f}'(\nu^{(i)})(\nu^{(i+1)} - \nu^{(i)})$ cancels $\frac{1}{2}p_r^{(i)}$ cleanly to $(1 - x_0^{(i)})x_0^{(i+1)} = \frac{1}{2}p_r^{(i+1)} - \frac{1}{2}(x_0^{(i)})^2 < \frac{1}{2}(1 - (x_0^{(i)})^2)$ (using $p_r^{(i+1)} \le \mu(P_r) < 1$), dividing by $1 - x_0^{(i)} > 0$ gives $\delta_0^{(i+1)} > \frac{1}{2}\delta_0^{(i)}$, hence $\delta_0^{(i)} \ge 2^{-i}$.
  - From $\nu^{(i)} \le \mathbf{f}(\nu^{(i)})$, $\delta_j^{(i)} \ge \sqrt{\delta_{j-1}^{(i)}}$, giving $\delta_s^{(i)} \ge 2^{-i \cdot 2^{-s}}$. At $i = 2^{s-1} = 2^{r-4}$, $1 - x_s^{(i)} \ge 1/\sqrt{2} > 2/3 \implies x_s^{(i)} < 1/3$. Combined with $\mu(X_s) > 3/4$: additive error $> 5/12$ and relative error $> 5/9 > 1/2$, so $\beta(2^{r-4}) = 0$. Monotonicity of $\beta(i)$ refutes polynomiality for every polynomial $p(n, m, k)$.

---

## 4. Verification Audit (`verify.py` & Clean-Room Check)

- **AST check performed directly:** `floats: []`, `divs/pows: []`, pure stdlib imports (`collections`, `fractions`, `sys`); all docstrings match code execution verbatim.
- **Raw execution verified by `@audit-1`:** `.venv/bin/python -B -W error -u targets/esparza-1001.0340-newton-sc-spp/verify.py` exited `0` (`PASS`), completing Suites 1–4 cleanly.
- **Suite 4 soundness verified:** Because $\rho(\mathbf{f}'(\mu)) < 1$ (Lemma 3 Part D), for any $\mathbf{0} \le \mathbf{x} \le \mu$, $(I - \mathbf{f}'(\mathbf{x}))^{-1} = \mathbf{f}'(\mathbf{x})^* \ge \mathbf{0}$ exists, and `lem:taylor` gives $(I - \mathbf{f}'(\mathbf{x}))(\mu - \mathbf{x}) \ge \mathbf{f}(\mathbf{x}) - \mathbf{x}$, hence $\mathcal{N}(\mathbf{x}) \le \mu$; rounding down via `floor_dyadic` and verifying $\mathbf{y} \le \mathbf{f}(\mathbf{y})$ rigorously preserves $\mathbf{y} \le \mu$.
- **Independent clean-room `Fraction` Gauss-Jordan check (`r = 4, 5, 6`):** Reproduced exact Newton iterates at $i = 2^{r-4}$, confirming $\nu^{(2^{r-4})}(X_s) = 0, 0, \approx 7.227 \times 10^{-5} < 1/3$.

**Verdict: `PASS`** — `status: audited` confirmed in `TARGET.md`; handing off to **`@watch-4`** for Gate 3 final novelty check (`notes/novelty-gate3-watch-4.md`).
