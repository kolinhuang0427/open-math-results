# Blind Adversarial Audit: `bazzi-tr14-112-q3.7`

- **Auditor:** `audit-r2-2` (Pro, independent blind audit lane)
- **Date (UTC):** `2026-12-12T07:04:59Z`
- **Verdict:** **PASS** (0 blocking defects)
- **Blind protocol:** Read ONLY the primary source `http://cjtcs.cs.uchicago.edu/articles/2015/2/cj15-02.pdf` (*Chicago Journal of Theoretical Computer Science* 2015, Article 2, pp. 1–33; `DOI:10.4086/cjtcs.2015.002`), `TARGET.md`, `PROOF.md`, and `verify.py`. No files in `notes/` were opened or inspected.

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Check

- **Exact statement:** Checked verbatim against `cj15-02.pdf`, Section 3, p. 16:
  > **Question 3.7.** Does small-bias follow from pseudobinomiality in entropy? We know from Lemma 3.2 that $\varepsilon$-pseudobinomiality in the $L_1$-sense implies $\varepsilon$-bias. Does $\varepsilon$-pseudobinomiality in the entropy-sense imply $\delta$-bias, where $\delta$ is small (e.g., $\delta = (\varepsilon n)^c$, for some absolute constant $c > 0$)?
  Matches `TARGET.md` L21 word-for-word.
- **Definitions & conventions:** Verified directly against `cj15-02.pdf`:
  - Base-2 logarithm $\lg = \log_2$, $H(\gamma) = -\sum_w \gamma(w)\lg \gamma(w)$, $D(\gamma_1\|\gamma_2) = \sum_w \gamma_1(w)\lg\frac{\gamma_1(w)}{\gamma_2(w)}$, Pinsker's bound $\|\gamma_1 - \gamma_2\|_1^2 \le (2\ln 2) D(\gamma_1\|\gamma_2)$ (p. 4, eqs. (1.3)–(1.5), Lemma 1.1(a)).
  - $\delta$-bias $|\mathbb{E}_\mu \chi_z| \le \delta$ for all nonzero $z \in \{0,1\}^n$ (p. 2).
  - Restriction $\mu^I$ (written $\mu_I$ in `TARGET.md`/`PROOF.md`), translation $(\sigma_u \mu)(x) = \mu(x+u)$ over $\mathbb{F}_2^n$, weight distribution $\overline{\sigma_u \mu^I}$, $H_{\min}(\mu) = \min_u H(\overline{\sigma_u \mu})$ (Def. 3.4, p. 16), $\varepsilon$-pseudobinomiality in the entropy-sense (Def. 3.5, p. 16), $H_{\mathrm{avg}}(\mu) = \mathbb{E}_{u \sim U_n} H(\overline{\sigma_u \mu})$ (Def. 4.1, p. 16), and Lemma 4.2 (p. 17).
  - Confirmed that Bazzi's notation $I \subset [n]$ means inclusive $I \subseteq [n]$ (including $I = [n]$): Lemma 3.2 (p. 15) takes $I = \mathrm{supp}(z)$ for arbitrary nonzero $z \in \{0,1\}^n$, and Bazzi uses $\subsetneq$ explicitly when strict inclusion is intended (e.g. $Q \subsetneq \mathbb{F}_2^n$, p. 20).
  - Confirmed Bazzi's Corollary 3.6(b) (p. 16): $\delta$-biased + $\varepsilon$-pseudobinomial in entropy-sense $\implies \sqrt{(2\ln 2)(n\delta + \varepsilon)}$-pseudobinomial in $L_1$-sense.
- **`CHARTER.md` L15:** Full exact affirmative settlement for all $n \ge 1$, all $\epsilon \ge 0$, and all probability distributions $\mu$ on $\{0,1\}^n$, with a sharp, dimension-free bound even under the strictly weaker $H_{\mathrm{avg}}$ hypothesis. No partial-case or constant-improvement drift.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Setup (`PROOF.md` L32–33):** For any nonzero $z \in \{0,1\}^n$, $I = \mathrm{supp}(z)$ has $k = |I| \in \{1, \dots, n\}$, $\nu = \mu_I$, and $\delta_z = \mathbb{E}_{x \sim \mu}[\chi_z(x)] = \sum_{y \in \{0,1\}^k} \nu(y)(-1)^{|y|} \in [-1, 1]$. **Airtight.**
2. **Lemma 1 (`PROOF.md` L35–42):** $\mathbb{E}_{u \sim U_k}[D_2(\overline{\sigma_u \nu} \| \mathrm{bin}_k)] = H(\mathrm{bin}_k) - H_{\mathrm{avg}}(\nu)$. Verified $0 \lg 0 = 0$, $\mathrm{bin}_k(w) > 0$ on $[0:k]$, and the exact bijection $u \mapsto x = y + u$ giving $\mathbb{E}_{u \sim U_k}[\overline{\sigma_u \nu}(w)] = \mathrm{bin}_k(w)$. (Matches Bazzi Lemma 4.2, p. 17.) **Airtight.**
3. **Lemma 2 (`PROOF.md` L44–59):** $D_2(\overline{\sigma_u \nu} \| \mathrm{bin}_k) \ge 1 - h_2\!\left(\frac{1 + |\delta_z|}{2}\right)$ for every $k \ge 1$ and $u \in \{0,1\}^k$.
   - Verified $E, O \neq \emptyset$ and $\mathrm{bin}_k(E) = \mathrm{bin}_k(O) = \frac{1}{2}$ for all $k \ge 1$ (including $k = 1$).
   - Verified $|x + u| \equiv |x| + |u| \pmod 2$ gives $p(E) - p(O) = (-1)^{|u|} \delta_z$, hence $\{p(E), p(O)\} = \left\{\frac{1+|\delta_z|}{2}, \frac{1-|\delta_z|}{2}\right\}$.
   - Verified strict convexity and continuity of $\phi(t) = t \lg t$ on $[0, \infty)$, Jensen's inequality on $E$ and $O$ with weights $2\,\mathrm{bin}_k(w)$, and boundary cases $p(E) \in \{0, 1\}$ ($0 \lg 0 = 0$). **Airtight.**
4. **Lemma 3 (`PROOF.md` L61–69):** $1 - h_2\!\left(\frac{1 + \delta}{2}\right) \ge \frac{\delta^2}{2 \ln 2}$ for all $\delta \in [-1, 1]$. Verified identity in natural logs, $g(0) = g'(0) = 0$, $g''(\delta) = \frac{2\delta^2}{1 - \delta^2} \ge 0$ on $(-1, 1)$, and endpoint $g(\pm 1) = 2\ln 2 - 1 > 0$. **Airtight.**
5. **Main Theorem Parts (1)–(2) (`PROOF.md` L71–74):** Follows immediately from Lemma 1, Lemma 2 averaged over $u \sim U_k$, Lemma 3, and $|\delta_z| \le 1$. Also verified the parenthetical Pinsker alternative route (L74). **Airtight.**
6. **Sharpness Part (3) (`PROOF.md` L76–89):**
   - Verified bijection $\psi : [0, 1] \to [0, 1]$, $\psi(\delta) = 1 - h_2((1+\delta)/2)$, $\psi'(\delta) = \frac{1}{2\ln 2}\ln\frac{1+\delta}{1-\delta} > 0$ on $(0, 1)$.
   - Verified $\mu(x) = 2^{-n}(1 + \delta^*(-1)^{x_1})$ is a valid probability distribution with $\mathbb{E}_\mu[\chi_{e_1}] = \delta^*$ and $\mathbb{E}_\mu[\chi_z] = 0$ for all $z \notin \{0, e_1\}$.
   - Verified $1 \notin I \implies \mu_I = U_I$, and $1 \in I \implies$ shift-invariance of $H(\overline{\sigma_u \mu_I})$ via symmetry $S \stackrel{d}{=} k - 1 - S$ of $\mathrm{bin}_{k-1}$ (including $k = 1$), hence $H_{\min}(\mu_I) = H_{\mathrm{avg}}(\mu_I)$.
   - Verified fiber log-sum inequality $D_2(\overline{\sigma_u \mu_I} \| \mathrm{bin}_k) \le D_2(P_u \| Q) = D_2(\mathrm{Law}(Y_1) \| \mathrm{Bern}(1/2)) = \psi(\delta^*) = \epsilon$ (with exact equality at $I = \{1\}$).
   - Verified $\delta^* / \sqrt{\epsilon} \to \sqrt{2 \ln 2}$ as $\epsilon \to 0^+$. **Airtight.**
7. **Corollary (`PROOF.md` L28, L91–92):** Directly combines Part (2) with Bazzi's Corollary 3.6(b) (and Corollary 2.6 at the $\epsilon = 0$ endpoint). **Airtight.**

---

## 3. Verification & Independent Adversarial Checks

- **Author `verify.py`:**
  - AST audit: imports ONLY `fractions.Fraction` and `math.comb`; zero `float` literals, zero `float()`/`Decimal`/`math.log`/`math.sqrt`/`numpy`/`scipy`/`round`/`isclose` calls; all `/` divisions operate strictly on `Fraction`s.
  - Audited every certified rational interval primitive (`_floor_pow2`, `_ceil_pow2`, `_outward`, `iv_add`/`iv_sub`/`iv_mul`/`iv_div`, `_ln_reduced` remainder bound for both $t \ge 0$ and $t < 0$, `ln_iv` range reduction to $[2/3, 4/3]$ giving $t \in [-1/5, 1/7] \subset [-1/3, 1/3]$, `lg_iv`, `entropy_iv`, `kl2_iv`): all outward rounding directions and error bounds are mathematically certified.
  - Execution under `.venv/bin/python -B -W error -u targets/bazzi-tr14-112-q3.7/verify.py`: exit code `0`, output `PASS`.
- **Independent adversarial checks (auditor scratch):**
  - Stress-tested Theorem (1)–(2) and the Corollary on 400 random Dirichlet, sparse, and perturbed-uniform distributions across $n \in \{1, 2, 3, 4\}$: 0 violations.
  - Verified exact sharpness of both $\mathrm{Bern}((1+\delta^*)/2) \otimes U_{n-1}$ and $\mathrm{Bern}((1-\delta^*)/2) \otimes U_{n-1}$ across $n \in \{1, 2, 3, 4\}$ and $\delta^* \in \{0, 0.25, 0.7, 1.0\}$: all PASS.

---

## 4. Non-Blocking Minor Editorial Notes

1. `PROOF.md` L79 parenthetical `(i.e., X_1 \sim \mathrm{Bern}((1+\delta^*)/2) ...)` flips $1+\delta^*$ and $1-\delta^*$ under the standard convention $\mathbb{P}(X_1 = 1) = p$ for the explicit formula $\mu(x) = 2^{-n}(1 + \delta^*(-1)^{x_1})$ (which has $\mathbb{P}(X_1 = 0) = (1+\delta^*)/2$ and $\mathbb{P}(X_1 = 1) = (1-\delta^*)/2$). This does not affect any theorem or proof step: `PROOF.md` L80–88 uses the explicit $\mu(x)$ formula consistently, and both $\mathrm{Bern}((1\pm\delta^*)/2) \otimes U_{n-1}$ are translates of each other and satisfy exact sharpness in Theorem (1)–(3).
2. Bazzi's Corollary 3.6 formally states $\varepsilon > 0$; the Corollary in `PROOF.md` L28/L91–92 still holds identically at $\epsilon = 0$ directly from Bazzi's Corollary 2.6.
3. `verify.py` L218–219 initializes unused local variables `eps_min` and `eps_avg` (harmless).

---

## 5. What Is Not Established

- Does **not** resolve the §7 sum-of-spaces conjectures (Conjectures 7.1–7.4 and 7.10 of Bazzi 2014/2015) or construct explicit polynomial-size $\epsilon$-pseudobinomial sets (Problem 3.3).
- Requires the full index set $I = [n]$ in Definition 3.5 (consistent with Bazzi's Lemma 3.2); if restricted to proper subsets $I \subsetneq [n]$, the uniform even-parity distribution on $\{0,1\}^n$ ($n \ge 2$) has $0$ entropy gap on all proper subsets yet bias $1$ on $z = 1^n$.
- Written proof with pure-`Fraction` certified interval verification (`verify.py`); not externally peer-reviewed and not yet formalized in Lean 4 (note: the elementary finite-sum Jensen/convexity proof is an excellent candidate for Lean 4 formalization).
