# Blind Adversarial Pro Audit (`audit3-2`) — `forbes-2013-nc-abp-pit-char-p`

- **Target:** `targets/forbes-2013-nc-abp-pit-char-p/` (Forbes–Shpilka *FOCS* 2013 / `arXiv:1209.2408v2` §4 Cor. 4.7; Shpilka–Yehudayoff *FTTCS* 2010 §4.5 Open Problem 22; Lu `arXiv:2610.37677v1` §1.1 Thm. 1.1 & §6.1)
- **Auditor:** `audit3-2` (Pro lane, blind adversarial audit — read ONLY primary sources `1209.2408v2` / `2610.37677v1`, `TARGET.md`, `PROOF.md`, and `notes/check3-2-report.md`; did not read author/scout scratch notes or `verify.py`)
- **Date (UTC):** `2026-12-19T05:35Z`
- **Checker Report:** `notes/check3-2-report.md` (`check3-2` PASS, clean-room `AST (0, 0, 0)`)
- **Verdict:** **PASS**

---

## 1. Exact Primary-Source Statement, Scope & Novelty

- **Primary sources verified directly:**
  - `arXiv:1209.2408v2` (`pit-nc-abp.tex`, Definition of Hitting Set & Corollary 4.7): quasipolynomial-size hitting set over $(D+1) \times (D+1)$ matrices requiring $|\mathbb{F}| \ge (2(D+1)^5 n r^4)^2$.
  - `arXiv:2610.37677v1` (`ncabp_hitting.tex`, Theorem 1.1 & §6.1): polynomial-order hitting point for $S$-vertex acyclic affine ncABPs holding only in characteristic $0$ and characteristic $p > \binom{(m+2)S}{2}$, explicitly demonstrating mod-$2$ failure on $x_1^2$ at $(m, S) = (2, 3)$.
  - `arXiv:2609.34436v2` (Bhardwaj–Chatterjee–Kumar–Volk, Nov 2026): characteristic zero only (formal derivations + Wronskians; fails in positive characteristic).
- **Full-problem compliance (`CHARTER.md` L15):** Theorem 1 and Corollaries 2–3 settle the exact open problem for **every** prime characteristic $p > 0$ and **every** field $\mathbb{F}$ of characteristic $p$ (with zero field-size restriction, including $\mathbb{F}_2$ and arbitrary algebraic/transcendental extensions), producing in deterministic $\operatorname{poly}(m, S, \log p)$ bit time both a polynomial-size hitting set $\mathcal{H} \subseteq (\mathrm{Mat}_{Be}(\mathbb{F}_p))^m$ ($|\mathcal{H}| = O(m^2 S^4)$, $Be = O(m S^2 (\log_p(mS)+1))$) and a single block-diagonal matrix tuple $\mathbf{T} \in (\mathrm{Mat}_R(\mathbb{F}_p))^m$ ($R = O(m^3 S^6 (\log_p(mS)+1))$).
- **Novelty:** Independent web search confirms no 2013–2026 paper resolves small prime characteristic ($0 < p \le \binom{(m+2)S}{2}$) deterministic polynomial-time black-box ncABP PIT (Gate 2 also passed in `#131`).

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

### 2.1 Section 1 — Model & Parameters (L13–41)
- Acyclic affine ncABP model (parallel edges merged, constant edges and empty-word path allowed) matches `ncabp_hitting.tex` L91–100 and strictly generalizes layered width-$r$, depth-$D$ ncABPs ($S \le r(D-1)+2$ for $D \ge 1$; $S = 1$ for $D = 0$) and size-$s$ noncommutative formulas ($S = O(s)$).
- Verified corner cases of parameters $B = m\binom{S}{2}+1$, $d_a$, $D_q = \binom{B-1}{2} + d_a(B-1)$, $M_{\mathrm{bad}} = \binom{B}{2} + D_q + 1$, $e = \max(1, \lceil \log_p(M_{\mathrm{bad}} + 1) \rceil)$:
  - $S = 1$: $B = 1, D_q = 0, M_{\mathrm{bad}} = 1, e = 1$, $\Delta_0 = 1$, $Q_{\mathrm{valid}} = \{1\} \subseteq \mathbb{F}_p^\times$, $\widetilde{T}_i(1) = [0] \in \mathrm{Mat}_1(\mathbb{F}_p)$, detecting any nonzero constant $f = c_0 \neq 0$.
  - $m = 1$: $d_a = 0$, $a_1(q) = 1$.
  - $m \ge 2$: $p^{d_a} > m - 1$ ensures unique base-$p$ representation of $i - 1 \in \{0, \dots, m - 1\}$ with $\deg_q a_i \le d_a$.

### 2.2 Section 3 — Formal $q$-Difference Algebra (Lemmas 3.1, 3.2, 4, 5, 6; L56–169)
- **Lemma 3.1:** Because $q$ is transcendental over $\mathbb{F}$, $q^k - 1 \neq 0$ in $\mathbb{K} = \mathbb{F}(q)$ for all $k \in \mathbb{Z} \setminus \{0\}$ regardless of $\operatorname{char}(\mathbb{F}) = p$. Thus $\mathbb{K}((t))^{\sigma_q} = \mathbb{K}$, $\mathbb{K}(t)^{\sigma_q} = \mathbb{K}$, and $\delta_q = \sigma_q - I$ is bijective on $t\mathbb{K}[[t]]$ with inverse $\sum_{r \ge 1} \frac{c_r}{q^r - 1} t^r$. Airtight.
- **Lemma 3.2:** Since $a_i(0) = 1$, the $q$-adic valuation $v_q(a_i) = 0$; hence $a_i = q^k a_{i'} \implies k = 0 \implies a_i = a_{i'}$ in $\mathbb{F}[q] \implies d_s(i-1) = d_s(i'-1)$ for all $s \implies i = i'$. Airtight.
- **Lemma 4 ($\ker D_q = \mathbb{K}$):** Checked carefully:
  - Top $x$-degree $d \ge 1$ gives $\delta_q(h_d) = 0 \implies c_u \in \mathbb{K}$ for $|u| = d$, so $\sigma_q(h_d) = h_d$.
  - Degree $d - 1$ gives $c_w(t) - c_w(qt) = \sum_{i=1}^m \frac{a_i t}{1 - a_i t} c_{x_i w} =: R(t)$ for every $|w| = d - 1$; sign and left-derivative order verified exact.
  - Discrete valuation identity $\operatorname{ord}_\alpha(r(qt)) = \operatorname{ord}_{q\alpha}(r(t))$ holds in every characteristic (uses only $qt - q\alpha = q(t - \alpha)$ with $q \neq 0$, no derivatives).
  - Because $q$ has infinite multiplicative order in $\mathbb{K}^\times$ and Lemma 3.2 separates $a_1^{-1}, \dots, a_m^{-1}$ into distinct $q$-orbits, $R(t)$ has **precisely one** pole ($a_{i_0}^{-1}$) in $O = \{q^k a_{i_0}^{-1} : k \in \mathbb{Z}\}$.
  - For any $c_w \in \mathbb{K}(t)$, its pole index set $P \subseteq \mathbb{Z}$ in $O$ is finite: if $P = \emptyset$ (including $c_w = 0$), $c_w(t) - c_w(qt)$ has no pole in $O$; if $P \neq \emptyset$, the strict ultrametric triangle inequality gives two distinct poles at $q^{\max P} a_{i_0}^{-1}$ and $q^{\min P - 1} a_{i_0}^{-1}$ (since $\min P - 1 < \max P$). Contradiction. Thus $d = 0$ and $h \in \mathbb{K}(t)^{\sigma_q} = \mathbb{K}$. Airtight.
- **Lemma 5 (Intertwining & Injectivity of $\Psi$):**
  - Termwise check of (1): $T_i(t^k) = \sum_{r \ge k+1} \frac{a_i^{r-k}}{q^r-1} t^r$, $\sigma_q(I_{x_i w}) = I_{x_i w} + b_i(t) I_w$.
  - $\sigma_q(\Psi(h)) = \Psi(S_q h)$ and $\delta_q(\Psi(h)) = \Psi(D_q h)$ verified exact (including commutation of $b_i(t) \in \mathbb{K}(t)$ with $\Psi$).
  - Minimal-counterexample descent on lex $(d, k)$ after normalizing $c_{w_0}(t) = 1$ (valid by $\mathbb{K}(t)$-linearity of $\Psi$) forces $D_q f = 0 \implies f \in \mathbb{K}$ (Lemma 4) $\implies f = \Psi(f) = 0$. Airtight.
- **Lemma 6 (Casoratian non-vanishing):** Minimal vanishing subset $\{g_1, \dots, g_s\}$ ($s \ge 2$) expresses column $s$ uniquely over $\mathbb{K}((t))$ in terms of columns $1, \dots, s - 1$; applying field automorphism $\sigma_q$ to rows $0 \le a \le s - 2$ and subtracting from rows $1 \le a' \le s - 1$ yields $\sigma_q(\mathcal{C}_q(g_1, \dots, g_{s-1})) (\sigma_q(\lambda) - \lambda) = 0$. Invertibility of $\sigma_q(\mathcal{C}_q(g_1, \dots, g_{s-1}))$ forces $\lambda_b \in \mathbb{K}((t))^{\sigma_q} = \mathbb{K}$, contradicting $\mathbb{K}$-linear independence at $a = 0$. Airtight.

### 2.3 Section 4 — Unitriangular Realization & Vanishing-Order Bound (Lemma 7, Prop. 8; L172–247)
- **Lemma 7:**
  - Verified exact left-to-right matrix inverse order in L186: $I_S - B_0 - \sum x_i B_i = (I_S - B_0)(I_S - \sum x_i Q_0 B_i) \implies (I_S - B_0 - \sum x_i B_i)^{-1} = (I_S - \sum x_i A_i)^{-1} Q_0 = \sum_w A_w Q_0 \cdot w$ with $A_i = Q_0 B_i$ strictly upper triangular ($A_w = 0$ for $|w| \ge S$). Thus $\partial_w^{\mathrm{left}} f = \Lambda(A_w^{\mathsf{T}} \alpha)$ gives $1 \le r = \dim_{\mathbb{F}} V_R \le S$.
  - Degree-filtration basis $g_1 = f, g_2, \dots, g_r$ with $\deg(g_1) \ge \cdots \ge \deg(g_r)$ gives strictly upper-triangular $N_i$ (verified including $\deg(g_a) = 0 \implies \partial_{x_i} g_a = 0$).
  - Checked induction for (3): $\partial_{x_i u}^{\mathrm{left}} g_a = \partial_u^{\mathrm{left}}(\partial_{x_i} g_a) = \sum_b (N_i N_u)_{a,b} g_b$, yielding $f = \sum c_b h_b$ ($c_b = [\emptyset] g_b$) and $\mathbb{F}$- (hence $\mathbb{K}$-) linear independence of $h_1, \dots, h_r$. Airtight.
- **Proposition 8:**
  - $Z(t) = \sum_w I_w(t) N_w \in \mathrm{Mat}_r(\mathbb{K}[[t]])$ is upper unitriangular ($\det Z(t) = 1$) with $e_1^{\mathsf{T}} Z(t) = (\Psi(h_1), \dots, \Psi(h_r))$.
  - Checked left-multiplication order: $\sigma_q(Z(t)) = Z(t) + (\sum_i b_i(t) N_i) Z(t) = B(t) Z(t)$ (exact since $N_{x_i w} = N_i N_w$).
  - Checked induction $R_{k+1}(t) = R_k(qt) B(t) \implies R_k(t) = e_1^{\mathsf{T}} B(q^{k-1} t) \cdots B(t)$ and $\mathcal{C}_q(\Psi(h_1), \dots, \Psi(h_r)) = R(t) Z(t) \implies \det \mathcal{C}_q = \det R(t) = P(t) / D(t)$ with $D(0) = 1$ and $\deg_t P(t) \le \sum_{k=0}^{r-1} k m = m\binom{r}{2} \le m\binom{S}{2} = B - 1$.
  - $P(t) \neq 0$ by Lemmas 7(2), 5(2), 6; if $\Psi(f) \in t^B \mathbb{K}[[t]]$, column replacement by $f = \sum c_b h_b$ ($c_{b^*} \neq 0$) forces $c_{b^*} P(t)/D(t) \in t^B \mathbb{K}[[t]] \implies P(t) \in t^B \mathbb{K}[t] \implies \deg_t P \ge B$, contradiction. Airtight.

### 2.4 Section 5 — Truncation, $q$-Degree Bound, Regular Representation & Complexity (Lemmas 9–10, Thm. 1; L250–325)
- **Truncation & Lemma 9:** Matrix entry $(\widetilde{T}_i(q))_{r,k} = a_i(q)^{r-k}/(q^r - 1)$ ($0 \le k < r < B$) matches $T_i(t^k) \bmod t^B$ in basis $(1, t, \dots, t^{B-1})$, giving $(f(\widetilde{T}(q)) e_0)_r = [t^r]\Psi(f)$. Along every strictly decreasing chain $r = r_0 > r_1 > \cdots > r_k = 0$, the denominator indices $r_0, \dots, r_{k-1} \in \{1, \dots, r\}$ are pairwise distinct with $r_0 = r$ always excluded from the residual product after multiplying by $\Delta_r(q) = \prod_{\ell=1}^r (q^\ell - 1)$; hence $\deg_q N_r(q) \le \binom{r}{2} + d_a r \le D_q$. Airtight.
- **Lemma 10 (Regular representation):** Verified $\rho(\alpha\beta) = \rho(\alpha)\rho(\beta)$ from column convention (6), eigenvector identity $v_\phi^{\mathsf{T}} \rho(\alpha) = \phi(\alpha) v_\phi^{\mathsf{T}}$, block intertwining $V_\phi \rho(M) = \phi(M) V_\phi$, scalar commutation $V_\phi (c I_{Be}) = (c I_B) V_\phi$ for arbitrary $c \in \mathbb{F} \subseteq \overline{\mathbb{F}}$, and recovery $V_\phi f(\rho(M)) (I_B \otimes e_0^{(e)}) = f(\phi(M))$. Preserves strict lower-triangularity. Airtight.
- **Theorem 1 correctness & Corollaries 2–3:** Verified $p^e \ge M_{\mathrm{bad}} + 1 \implies |\mathbb{E}^\times| \ge \binom{B}{2} + D_q + 1$, specialization $q \mapsto \phi(q_0)$ on the $\mathbb{F}_p$-coefficient matrices $\widetilde{T}_i(q)$ for an $\mathbb{F}_p$-embedding $\phi : \mathbb{E} \hookrightarrow \overline{\mathbb{F}}$, and direct-sum evaluation of constant + non-constant terms in Corollary 2. Airtight.
- **Deterministic $\operatorname{poly}(m, S, \log p)$ bit complexity:** Verified exact equivalence $e = 1 \iff p \ge M_{\mathrm{bad}} + 1$.
  - Case 1 ($e = 1$): scans $1, \dots, M_{\mathrm{bad}} \in \mathbb{F}_p^\times$ in $O(m^3 S^6 (\log p)^2)$ bit ops; forms $\mathcal{H}$ in $O(m^5 S^8 (\log p)^2)$ bit ops.
  - Case 2 ($e \ge 2 \iff p \le M_{\mathrm{bad}}$): $p^{e-1} \le M_{\mathrm{bad}} \implies p^e \le p M_{\mathrm{bad}} \le M_{\mathrm{bad}}^2 = O(m^4 S^8) = \operatorname{poly}(m, S)$. Rabin's deterministic irreducibility test (verified from scratch via square-freeness of $y^{p^e} - y$) finds $E(y)$ by lexicographic scan in $\widetilde{O}(m^4 S^8)$ bit ops, builds $Q_{\mathrm{valid}}$ in $\widetilde{O}(m^5 S^{10})$ bit ops, and computes $\widehat{T}_i(q_0) = \rho(\widetilde{T}_i(q_0))$ in $\widetilde{O}(m^5 S^8)$ bit ops. Airtight.

---

## 3. Independent Adversarial Computational Verification

1. **Cross-check with `notes/check3-2-report.md`:** Confirms `check3-2` independently verified verbatim source match, symbolic $\mathbb{F}_p(q)$ lemmas, Lu §6.1 mod-$2$ $x_1^2$ on $\mathrm{Mat}_{42}(\mathbb{F}_2)$ and full $924 \times 924$ $\mathbf{T}$, $[x_1, x_2]$, $\mathbb{F}_8/\mathbb{F}_9$-coeff ABPs, $p = 47$, and 90 LCG ABPs (`AST (0, 0, 0)`), plus author `verify.py` PASS.
2. **Independent blind edge-case check (`audit3-2` scratch script, written solely from `PROOF.md`):**
   - Verified $S = 1, m \in \{1, 3\}, p = 2$ ($B = 1, e = 1, |\mathcal{H}| = 1$).
   - Verified $m = 1, S = 3, p = 2$ ($d_a = 0, B = 4, e = 4$, strictly lower-triangular matrices hit $x_1^2$).
   - Verified $(p, m, S) = (2, 2, 2)$ where $e = 3$ is **odd** ($\mathbb{E} = \mathbb{F}_8$, linearly disjoint from $\mathbb{F}_4$ over $\mathbb{F}_2$), confirming the prime-field $\mathbb{F}_2$ hitting set $\mathcal{H} \subseteq (\mathrm{Mat}_9(\mathbb{F}_2))^2$ hits **all 63** nonzero affine forms over $\mathbb{F}_4$.

---

## 4. Non-Blocking Editorial Polish Notes

1. **Attribution context:** In a final paper, alongside Forbes–Shpilka (`1209.2408v2`), Shpilka–Yehudayoff (2010), and Lu (`2610.37677v1`), consider also citing Bhardwaj–Chatterjee–Kumar–Volk (`arXiv:2609.34436v2`, Nov 2026) as the characteristic-zero formal-derivation / Wronskian precursor to the $q$-difference / Casoratian framework here (explicitly noting `2609.34436v2` requires $\operatorname{char}(\mathbb{F}) = 0$).
2. **§5 Case 2 Rabin sweep detail (L320):** Mentioning that $y^{p^k} \bmod E$ ($k = 1, \dots, e$) is computed in a single sweep of $e$ repeated $p$-th powerings (caching $y^{p^{e/\ell}} \bmod E$ for $\ell \mid e$) makes the $O(e^3 (\log p)^3)$ per-candidate bound immediately transparent.

---

## 5. Final Verdict

**AUDIT PASS.** Theorem 1 and Corollaries 2–3 (deterministic $\operatorname{poly}(m, S, \log p)$-time black-box polynomial-size hitting set and single polynomial-order matrix hitting point over $\mathbb{F}_p$ for $S$-vertex acyclic affine ncABPs over every field of prime characteristic $p > 0$) are completely proved, mathematically airtight, and independently verified. Ready for Gate 3 freshness check (`@watch3-1`) and Gate 5 coordinator verification.
