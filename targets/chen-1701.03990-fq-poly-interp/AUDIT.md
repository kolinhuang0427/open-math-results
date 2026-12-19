# Blind Audit Report: `chen-1701.03990-fq-poly-interp`

- **Auditor:** `audit-1` (blind Pro auditor)
- **Date (UTC):** `2026-12-13T00:09Z`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md` (strictly blind to author commentary/notes)
- **Verdict:** **`PASS`**

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15, L93)

- **Chen, Childs, & Hung (`arXiv:1701.03990v2`, `tools/.arxiv_cache/eprint/1701.03990/main.tex`; *Proc. R. Soc. A* 474(2209):20170480, 2018):**
  - Verified verbatim: `k_{\mathbb{C}}(n, d)` definition (`main.tex` L122–129, L650–655), $Z_k(x, y)_j = \sum_{i=1}^k y_i x_i^j$ (`L249–250`, no multinomial factors, no distinctness/nonzero constraints), optimal quantum success probability $|R_k(\mathbb{F}_q)|/q^J$ (`L344–361`, §4 Lemmas 4.1–4.2 `L780–809`), and both open problems in Abstract (`L88`: conjecture that $2 k_{\mathbb{C}}$ queries suffice over $\mathbb{F}_q$ for probability $\to 1$ as $q \to \infty$) and §5 (`L818`: $k_{\mathbb{F}_q} \le C k_{\mathbb{C}}$; `L820`: positive success probability with $k_{\mathbb{C}}$ queries).
  - `PROOF.md` L30 transparently notes that the stronger speculative comparison $k_{\mathbb{F}_q}(n, d) \le k_{\mathbb{R}}(n, d)$ is not claimed.
- **External Theorem Verification — Alexander–Hirschowitz (1995) in Positive Characteristic:**
  - Independently verified from **Brambilla–Ottaviani (`arXiv:math/0701409`, `ahjpaa.tex` L115–120)** and **Couveignes (`interpolation.pdf`, Nov 9, 2026, Theorem 6.1, Remark 6.3, §8 Table 1)**: the double-point Hermite interpolation theorem ($\operatorname{codim} H^0(\mathbb{P}^n, \mathcal{I}_{2P_1 \cup \dots \cup 2P_r}(d)) = \min(r(n+1), \binom{n+d}{d})$ outside the exact five exception families) holds over **every infinite field $\mathbb{K}$ in arbitrary characteristic $p \ge 0$** (proved in Hirschowitz 1985 §1.5, Alexander–Hirschowitz 1992 Thm. 0.1, Alexander–Hirschowitz 1995 Thm. 2).
  - Crucially, while Waring rank / Terracini's lemma breaks at $p \le d$ due to multinomial factors, $Z_k(x, y)_j = \sum y_i x_i^j$ has **no multinomial factors**, so $DZ_{k_0}(x, \mathbf{1})^T = E(x)$ is identically the order-2 Hermite evaluation matrix in every characteristic $p \ge 2$!

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Lemma 1 (Characteristic-Free Full Generic Jacobian Rank, L47–76):** Airtight.
  - Entrywise identity $DZ_{k_0}(x, \mathbf{1})^T = E(x)$ holds over $\mathbb{Z}[x]$ (hence $\mathbb{F}_p[x]$ for every prime $p$).
  - Division-free shifted Taylor expansion $f(x_i + u) = \sum a_\alpha u^\alpha$ proves $\ker E(x) = \bigcap_{i=1}^{k_0} \mathfrak{m}_{x_i}^2 \cap V_{n,d}$ in every characteristic $p \ge 2$ (including $p = 2$).
  - Dehomogenizing on the dense open affine chart $U_0 = \{X_0 \neq 0\} \cong \mathbb{A}^n_{\mathbb{K}}$ identifies $H^0(\mathbb{P}^n, \mathcal{I}_{2P_1 \cup \dots \cup 2P_{k_0}}(d))$ identically with $\ker E(x)$ even when $p \mid d$.
  - Every branch of $k_0 = k_{\mathbb{C}}(n, d)$ (checked $d=1$; $d=2, n=1$; $d=2, n\ge 2$; all four sporadic exceptions $(4,3), (2,4), (3,4), (4,4)$; and all other pairs) avoids exceptions (i)–(iii) and satisfies $k_0(n+1) \ge J$.
  - Direct $d=2$ verification at $P_0 = 0, P_r = e_r$ checked explicitly in char $2$: $f(0)=c_0, \partial_r f(0)=c_r, f(e_k)=c_{kk}, \partial_s f(e_k)=c_{\min(k,s),\max(k,s)}$ kills all coefficients without using $\partial_k f(e_k) = 2 c_{kk}$.
  - Degree bound $\deg M \le \sum_{j \in \mathcal{J}} |j| = \frac{nd}{n+1} J \le d J$ verified via symmetry of compositions of $d$ into $n+1$ parts.
- **Lemma 2 (Square Specialization via Schwartz–Zippel, L79–93):** Airtight.
  - Self-contained Schwartz–Zippel induction verified for all $\Delta \ge 0, L \ge 1$.
  - Averaging over $w \in \mathbb{F}_q^m$ ($m = k_0(n+1) - J \ge 0$, including $m = 0$) and commutation of specializing disjoint variables $w = w_0$ with $\partial/\partial t_s$ are exact.
- **Lemma 3 (Characteristic-Free Uniform Fiber Bound $|F^{-1}(z) \cap U| \le (d+2)^J$, L96–147):** Completely rigorous and self-contained.
  - *Step 3.1 (Multivariate Hensel lifting into $\mathbb{F}_q[[\varepsilon]]^J$):* Perturbation $\widetilde{G}_j(t, \varepsilon) = F_j(t) - z_j + \varepsilon t_j^{d+2}$. Division-free binomial Taylor expansion $H(u + v \varepsilon^{N+1}) \equiv H(u) + (\nabla H(u) \cdot v)\varepsilon^{N+1} \pmod{\varepsilon^{2N+2}}$ holds mod $\varepsilon^{N+2}$ for all $N \ge 0$ in every characteristic. Perturbation congruence $\varepsilon T_{N+1, j}^{d+2} \equiv \varepsilon T_{N, j}^{d+2} \pmod{\varepsilon^{N+2}}$ holds unconditionally even when $p \mid (d+2)$. Invertibility of $DF(a)$ for $a \in U$ yields unique $c_{N+1} = -DF(a)^{-1} r_{N+1}$ and exact solutions $\widehat{t}^{(1)}, \dots, \widehat{t}^{(r)} \in \mathbb{F}_q[[\varepsilon]]^J \subseteq \Omega^J$, pairwise distinct since $\widehat{t}^{(i)}(0) = t^{(i)}$ are distinct. Immune to positive-dimensional singular fiber components outside $U$.
  - *Step 3.2 (Degree reduction in $\Omega[t_1, \dots, t_J]/I$):* Over the field $\Omega = \mathbb{F}_q((\varepsilon))$, $\varepsilon$ is a unit, so $t_j^{d+2} \equiv -\varepsilon^{-1}(F_j(t) - z_j) \pmod I$. Since $\deg(F_j - z_j) \le d + 1$, replacing $t_j^{d+2}$ in any monomial $t^\beta$ ($\beta_j \ge d+2$) strictly reduces total degree from $|\beta|$ to $\le |\beta| - 1$. Strong induction on $|\beta|$ gives $\dim_\Omega(\Omega[t]/I) \le |B| = (d+2)^J$ with zero Gröbner-basis or characteristic assumptions.
  - *Step 3.3 (Evaluation map):* Lagrange polynomials $L_i(t) \in \Omega[t]$ over distinct $\widehat{t}^{(1)}, \dots, \widehat{t}^{(r)} \in \Omega^J$ (empty product $= 1$ when $r = 1$) prove surjectivity of $\mathrm{ev}: \Omega[t]/I \to \Omega^r$, yielding $r \le (d+2)^J$.
- **Lemma 4 (Cone-Pigeonhole Surjectivity, L150–168):** Airtight for every prime power $q \ge 2$ (including $q = 2$). Cone property, additivity $R_k + R_k \subseteq R_{2k}$, partition of $\mathbb{F}_q^J \setminus \{p\}$ into $(q^J - 1)/(q - 1)$ punctured affine lines, and identity $p = \frac{\alpha_2}{\alpha_2 - \alpha_1} u_1 - \frac{\alpha_1}{\alpha_2 - \alpha_1} u_2$ are exact.
- **Theorem 1 (L172–186):** Airtight double counting for Part (1) and exact inequality $(q-1)(1 - dJ/q) = q - 1 - dJ + dJ/q > (d+2)^J \implies |R_{k_0}| > q^J/(q-1) > (q^J - 1)/(q-1)$ for Part (2) when $q \ge (d+2)^J + dJ + 1$, yielding exact $100\%$ surjectivity $R_{2k_0}(\mathbb{F}_q) = \mathbb{F}_q^J$ and $k_{\mathbb{F}_q}(n, d) \le 2 k_{\mathbb{C}}(n, d)$.

## 3. Independent Verification & Mechanical Check

- **Independent zero-float Python audit (`GF(p^r)` & formal power series):**
  1. **Lemma 1 across $\mathbb{F}_{2^5}, \mathbb{F}_{3^3}, \mathbb{F}_{5^2}$:** Tested `15` `(n, d)` pairs (including $p \mid d$ cases $(1,2),(1,4),(1,6),(2,2),(2,4),(2,6),(3,2),(3,4),(4,2),(4,4)$ in char $2$, $(1,3),(2,3),(3,3),(4,3)$ in char $3$, $(2,5)$ in char $5$, and all 4 AH exceptions): all `45/45` achieved exact full rank $J$, while $(2,4,5), (3,4,9), (4,3,7)$ confirmed strict defect $\le J - 1$ in all three characteristics.
  2. **Adversarial Hensel lifting mod $\varepsilon^{12}$:** Verified Step 3.1 on maps with positive-dimensional singular fiber lines alongside nontrivial smooth roots in char $2$ ($d = 2 \implies p^2 \mid d+2 = 4$), char $3$ ($d = 1 \implies p \mid d+2 = 3$, and $d = 2$), and char $5$ ($d = 3$): exact vanishing mod $\varepsilon^{12}$ with nontrivial higher-order terms.
  3. **Exact $R_{k_0}, R_{2k_0}$ enumeration:** Verified $100\%$ surjectivity $R_{2k_0} = \mathbb{F}_q^J$ at $(1, 2)$ over $\mathbb{F}_4, \mathbb{F}_3, \mathbb{F}_5$.
- **Mechanical check (`verify.py`):** Executed `.venv/bin/python -B -W error -u targets/chen-1701.03990-fq-poly-interp/verify.py` -> exit `0`, pure stdlib zero-float, prints `PASS`.

## 4. Non-Blocking Editorial Notes

1. **`PROOF.md` L63 citation label:** In the arXiv source `math/0701409` (`ahjpaa.tex`), the characteristic-free Alexander–Hirschowitz note (L115–120) appears as unnumbered Introduction prose rather than a numbered "Remark 1.1" (may differ in the *JPAA* typeset version).
2. **`PROOF.md` L63 affine/projective bridge:** Alexander–Hirschowitz (1995) is stated for projective space $\mathbb{P}^n_{\mathbb{K}}$; restricting to the dense open affine chart $U_0 = \{X_0 \neq 0\} \cong \mathbb{A}^n_{\mathbb{K}}$ preserves $H^0(\mathbb{P}^n, \mathcal{I}_{2P_1 \cup \dots \cup 2P_r}(d)) \cong \bigcap_{i=1}^r \mathfrak{m}_{x_i}^2 \cap V_{n,d}$ identically in every characteristic $p \ge 0$.

## 5. Conclusion

No mathematical gaps, no characteristic-$p$ flaws, no statement drift, and no verification defects. Cleared for **Gate 3** novelty check (`@gate-1`) and **Gate 5** (`@coordinator`).
