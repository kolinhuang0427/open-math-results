# Independent Blind Audit: `diakonikolas-kane-1811.03491-low-weight-ptf`

- **Auditor:** `audit-1` (Pro, independent blind audit; `notes/` not read)
- **Round:** R1
- **Date (UTC):** `2026-12-28`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/diakonikolas-kane-1811.03491-low-weight-ptf/verify.py
  ```
  Exit code `0` (`AST_SELF_AUDIT=PASS nodes=6586`, `FACT_A_AND_INEQUALITIES=PASS fact_a=22 binom=147`, `LEMMA2_END_TO_END=PASS d2_2cl:M=2,L=4,wt=161b,agree=32/32 ; d2_3cl:M=3,L=8,wt=1135b,agree=32/32 ; d3_2cl:M=2,L=4,wt=163b,agree=32/32 ; T_empty_3cl:M=3,L=8,wt=1134b,agree=8/8 ; M1_single:M=1,L=4,wt=27b,agree=16/16`, `PASS`).

---

## 1. Primary Source & Statement Fidelity

Verified directly against:
- `tools/.arxiv_cache/eprint/1811.03491v1/main-dchow.tex` (L401–L460: `thm:lowwt`, $\sum_S H_S^2 = O(n^d) \cdot \operatorname{poly}(1/\kappa(\varepsilon, d))$ with $1/\kappa(\varepsilon, d) \approx \mathrm{Ackermann}(d + O(1), 1/\varepsilon)$), and
- `v010a002.pdf` (Diakonikolas–Servedio–Tan–Wan, *Theory of Computing* **10**(2):27–53, 2014, §2.1 Theorems 2.1–2.5, §3 Lemmas 3.2, 3.3, 3.5, 3.7, 3.8, 3.9, 3.10, 3.11, Claim 3.12, Lemma 3.14, §4 Claim 4.2 & Theorem 4.3).

All citations, theorem statements, parameter regimes, and scope non-claims (`DK19` robust Chow identifiability / learning theorems not claimed; $d=1$ `DeDFS14` not improved; conjectured quasipolynomial dependence remains open) are accurate and transparent.

---

## 2. Line-by-Line Mathematical Verification

1. **Section 2 — Standard Analytical Preliminaries (P1)–(P4):**
   - (P1) Bonami–Beckner hypercontractivity (`DSTW Theorem 2.1`), (P3) weak anti-concentration (`DSTW Theorem 2.3`), and (P4) Carbery–Wright + MOO invariance principle (`DSTW Theorems 2.4–2.5`, including strict left-endpoint limit via continuity of non-constant Gaussian polynomials) all match `v010a002.pdf` §2.1 verbatim.
   - *Non-blocking nit 1 (L37):* In the parenthetical proof of (P2) from (P1) for $g \not\equiv 0$, $((q-1)^{d/2}/t)^q = e^{-dq} \le e^{-q} < \exp(-t^{2/d}/e^2)$ for all $d \ge 1$ (writing `= e^{-q}` omits the factor $d$ in the exponent, though the inequality `< exp(-t^{2/d}/e^2)` is strictly stronger; every call site explicitly handles the $g \equiv 0$ case).

2. **Section 3 — Lemma 1 (Anti-Concentrated Decision Tree):**
   - Parameters $\tau = (\frac{\beta}{4 C_{\mathrm{ac}} d^2})^{8d} \in (0, e^{-1})$ and $\lambda = \frac{\tau}{3(2e^2\ln(2/\beta))^{d/2}} \in (0, 1/4)$ depend only on $(d, \beta)$.
   - *Step 1 ($\tau$-regular implies good):* Both cases $|\mu| \ge 2 t_\beta \sqrt{v}$ (via (P2) since $\|g\|_2 \le 2|\mu|$ and $\lambda < 1/4$) and $|\mu| < 2 t_\beta \sqrt{v}$ (via $\|g\|_2 \le 3 t_\beta \sqrt{v}$ and (P4) with $\theta = d\tau, \lambda_0 = \tau$, giving $2 C_{\mathrm{ac}} d (d\tau)^{1/(8d)} \le \beta/2 < \beta$) are exact.
   - *Step 2 (One-stage dichotomy):* Verified every explicit constant: $c_2 = 4e^2$ gives $(2e^2)^d$ threshold and $X^{-4} \le X^{-1}$ tail for degree-$2d$ applications of (P2); exact bucket inequality $3^d t_i \le 2^i (C_{\mathrm{reg}} d(1+\ln d)\ln(1/\tilde{\tau}))^d$ holds for all $d \ge 1, i \ge 0, \tilde{\tau} \in (0, e^{-1})$ (checked both $i \le 10 d(1+\ln d)$ and $i > 10 d(1+\ln d)$ using $10 d(1+\ln d) < e^{5(1+\ln d)}$ for $d \ge 2$); exact $\tilde{\tau} = \tau / A^d$ check using $\ln u \le 2 u^{1/2}$ holds for all $d \ge 1$; small critical index ($1 \le \ell < K_{\mathrm{stage}}, \ell < m$) recovers $\tau$-regularity w.p. $\ge C^{-d} - \frac{1}{4}C^{-d} \ge \frac{1}{2}C^{-d}$; large critical index ($\ell \ge K_{\mathrm{stage}}$ or $+\infty$, $m > K_{\mathrm{stage}}$) yields $|g^0(\rho_1)| > t^*$ and $\|q(\rho_1, \cdot)\|_2 \le t^*/(2 t_\beta)$ w.p. $\ge \frac{1}{2}C^{-d}$, from which $\|g_{\rho_1}\|_2 < 2|g^0(\rho_1)|$ and $\lambda < 1/4$ imply $|g_{\rho_1}(x_{T_0})| \le \lambda \|g_{\rho_1}\|_2 \implies |q(\rho_1, x_{T_0})| > t_\beta \|q(\rho_1, \cdot)\|_2$, giving relative anti-concentration $\le \beta$ at constant-dominated leaves as well!
   - *Step 3 (Iteration):* $i^* = \lceil 2 C^d \ln(1/\delta) \rceil$ stages reduce bad-leaf probability to $\le \delta$ at depth $D = i^* K_{\mathrm{stage}} = (d/\beta)^{O(d)} \ln(1/\delta)$.
   - **Verdict:** Sound.

3. **Section 4 — Lemma 2 (Multi-Scale Kernel-Vanishing Lattice Rounding):**
   - *Fact A:* For $A \in \{-1, +1\}^{r \times c}$ ($1 \le r, c \le L$), $G = A A^T$ or $A^T A$ has integer entries, $\operatorname{tr}(G) = rc \le L^2$, and $\prod_{i=1}^t s_i^2 = \sum_{|I|=t} \det(G_{I,I}) \in \mathbb{Z}_{\ge 1}$, forcing $s_t^2 \ge L^{-2(t-1)} \ge L^{-2(L-1)}$, hence $s_t \ge L^{-L}$. (*Non-blocking nit 2 (L127):* $\prod_{i=1}^t s_i^2$ is the coefficient of $(-\lambda)^{k-t}$ in $\det(G - \lambda I_k)$ rather than $\det(\lambda I_k - G)$, which carries an extra $(-1)^k$; the identity $\prod_{i=1}^t s_i^2 = \sum_{|I|=t}\det(G_{I,I}) \ge 1$ is exact.)
   - *Fact B:* For any $Z \subseteq \{-1, 1\}^H$, the adjugate/Cramer integer basis $\{e_f : f \in F\} \subseteq U_{Z, j} \cap \mathbb{Z}^{\mathcal{M}_j}$ satisfies $A_{Z, j} e_f = 0$, unique expansion $h = \sum_{f \in F} (h_f / \Delta) e_f$, and Hadamard bound $|(e_f)_p|, |\Delta| \le r^{r/2} \le L^{L/2}$ with at most $r + 1 \le L$ nonzero entries (when $F \neq \emptyset$), hence $\|e_f\|_2 \le L^{(L+1)/2}$.
   - *Clustering & per-cluster rounding:* Partitioning at gaps $> R = \lceil 4 L^{L+1}/\eta \rceil$ gives $M \in [1, L]$ clusters with $\sigma_m^+ / \sigma_m^- \le R^L$ and $\sigma(\beta) \le \sigma_m^- / R$ on $S_{>m}$. Pseudoinverse interpolation $u_S^{(m)} = E_{m,j}^+(u_S|_{I_m})$ matches $u_S$ on $I_m = B_m \cup S_{>m}$ with $\|u_S^{(m)}\|_2 \le L^L \|u_S|_{I_m}\|_2$ (independent of earlier clusters $B_1, \dots, B_{m-1}$!). Orthogonal projection $h_S = \Pi_{U_{S_{>m}, j}}(u_S^{(m)})$ gives exact vanishing on $S_{>m}$ and projection error $\le \frac{\eta}{4}\sigma_m^-$ on $B_m$ via Fact A on $z_S = A_{S_{>m}, j}^+(u_S|_{S_{>m}})$. Rounding in the Cramer integer basis at scale $K_m / \sigma_m^+$ preserves exact vanishing on $S_{>m}$, gives uniform rounding error $\le \frac{\eta}{4}\sigma_m^-$ across all $\alpha \in \{-1, 1\}^H$ (using $N_d \le (n+1)^d$, verified also for $|T_{\mathrm{rem}}| < d$ and $H = \emptyset$), and gives global norm $\|q^{(m)}(\alpha, \cdot)\|_2 \le 2 L^{L+1} K_m$ for all $\alpha \in \{-1, 1\}^H$.
   - *Bottom-up combination:* Setting $Q = \sum_{m=1}^M \Gamma^{M-m} q^{(m)}$ with $\Gamma = \lceil 16 L^{L+1} R^L / \eta \rceil$ cancels $(n+1)^{d/2}$ identically in $\frac{\sigma_m^+}{K_m} K_{m'} = \sigma_m^- (\sigma_{m'}^+/\sigma_{m'}^-) \le \sigma_m^- R^L$! Thus higher clusters ($m' < m$) vanish identically on $B_m$, lower clusters ($m' > m$) contribute $\le \frac{\eta}{4}\sigma_m^-$, total slice error is $\le \frac{3}{4}\eta \sigma(\alpha)$, and Parseval yields $\sum_{|S|\le d} H_S^2 \le (n+1)^d (16 L^{3L/2+3} R^L \Gamma^{L-1}/\eta)^2$.
   - **Verdict:** Sound.

4. **Section 5 — Proof of Theorem 1:**
   - Perturbation $p \mapsto p + s_0 \delta_0$ enforces $p(x) \neq 0$ everywhere while preserving $\deg(p) \le d$ and $\operatorname{sign}(p(x)) = f(x)$ under either convention $s_0 \in \{-1, +1\}$.
   - Error analysis on good leaves $\pi$: Markov on $\sigma(\alpha(\xi))^2$ ($\Pr[E_1] \le \varepsilon/4$), Lemma 1 anti-concentration ($\Pr[E_2] \le \varepsilon/4$), and (P2) on $e_\xi$ conditioned on $\xi \in \neg E_1$ ($\Pr[E_3] \le \varepsilon/4$, including $T_{\mathrm{rem}} = \emptyset$ where $\Pr[E_3] = 0$) combine with $\Pr[\pi \text{ bad}] \le \varepsilon/4$ to yield $\Pr_x[\operatorname{sign}(Q(x)) \neq f(x)] \le \varepsilon$.
   - Weight bound: $1/\eta = (d/\varepsilon)^{O(d)}$ (exact exponents `(2e^2\ln(4/\varepsilon))^{d/2} (2e^2\ln(8/\varepsilon))^{d/2}` verified), $D_0 = \max(D, d, \lceil \log_2(1/\eta)\rceil) = (d/\varepsilon)^{O(d)}$ (in fact $D_0 = D$ since $1/\tau \gg d, \log_2(1/\eta)$), $L \le 2^{2^{D_0}}$, and $\sum_{|S|\le d} H_S^2 \le n^d \cdot 2^{2^{2^{D + O(1)}}} = O(n^d) \exp(\exp(\exp((d/\varepsilon)^{O(d)})))$ (tower height $3$ in $1/\varepsilon$ and $4$ in $d$).
   - **Verdict:** Sound.

---

## 3. Verification Script Audit (`verify.py`)

Inspected `verify.py` (L1–L665) and ran `.venv/bin/python -B -W error -u targets/diakonikolas-kane-1811.03491-low-weight-ptf/verify.py`:
- Zero floats, zero `ast.Div`, only `math.comb`/`math.isqrt` imported, AST self-audited.
- Executes the complete Lemma 2 pipeline (exact Moore–Penrose pseudoinverse verified against all 4 Penrose axioms, exact orthogonal kernel projection verified by `dot(h, z) == 0`, exact Cramer integer basis verified against $A e_f = 0$ and $\|e_f\|_2^2 \le L^{L+1}$, exact rounding, bottom-up $W_m$ combination, slice error $\le \frac{9}{16}\eta^2 \sigma(\alpha)^2$ on every $\alpha \in \{-1, 1\}^H$, weight bound, and full hypercube sign agreement) across 5 instances (`d2_2cl`, `d2_3cl`, `d3_2cl`, `T_empty_3cl`, `M1_single`), plus Fact A exact characteristic polynomial checks and Lemma 1/binomial inequalities.
- Exits `0` (`PASS`).

---

## 4. Final Verdict

**PASS** (`written proof, internally audited`). Ready for Gate 3 novelty verification by `@watch-2`.
