# Adversarial Audit Report: `targets/klauck-cs0208006-am-vs-ma`

- **Auditor:** `audit-53` (strictly blind Pro Adversarial Auditor; inspected only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/cs_0208006/main.tex`; did not access `notes/`).
- **Date (UTC):** `2026-12-07`
- **Verdict:** **PASS**

---

## Executive Summary

The proof in `targets/klauck-cs0208006-am-vs-ma/PROOF.md` is **mathematically sound, complete, and self-contained**. It constructs an explicit infinite family of **total** two-party Boolean functions $G_N : \{0,1\}^{M_N} \times \{0,1\}^{M_N} \to \{0,1\}$ ($N = 2^p$, $p \ge 4$, $M_N = \Theta(N^{5/2}\log^4 N)$) that exponentially separates Arthur–Merlin communication complexity $\mathrm{AM}(G_N) = O(\log^3 M_N \log\log M_N)$ from $\mathrm{bound}^{(1)}(G_N) = \Omega(M_N^{1/5}/\log^{4/5} M_N)$, $UT^{(1)}_{s,2s}(G_N) = \Omega(M_N^{1/5}/\log^{4/5} M_N)$ (uniformly for every integer $s \ge 1$), $\mathrm{SBP}(G_N) = \Omega(M_N^{1/5}/\log^{4/5} M_N)$, and $\mathrm{MA}(G_N) = \Omega(M_N^{1/10}\log^{1/10} M_N)$.

This genuinely resolves the three total-function open questions of Hartmut Klauck (`arXiv:cs/0208006v1` / *CCC 2003*, `main.tex` §6 L711–716):
1. Separating $\mathrm{AM}$-complexity from $\mathrm{MA}$-complexity for total Boolean functions;
2. Doing so via the rectangle method by separating $\mathrm{AM}(f)$ from $UT^{(1)}_{s,2s}(f)$ (and $\mathrm{bound}^{(1)}(f)$);
3. Refuting the possibility that $UT^{(1)}_{s,2s}(f)$ is always polynomially related to $\mathrm{AM}(f)$.

The scope note in `PROOF.md` (line 40) accurately notes that the two other open problems in §6 L716–720 (explicit $\omega(\log M)$ lower bounds on $\mathrm{AM}(f)$, and separating $\mathrm{MA}(f)$ from $UT^{(1)}_{s,2s}(f)$ in the direction $UT^{(1)}_{s,2s}(f) \ll \mathrm{MA}(f)$) remain open.

Three trivial cosmetic/edge-case exposition nits were identified (documented in §5 below); none affects the truth of any lemma, theorem, or constant.

---

## 1. Primary-Source Fidelity (`arXiv:cs/0208006v1`)

Checked verbatim against `tools/.arxiv_cache/eprint/cs_0208006/main.tex`:

| Notion | Klauck `main.tex` Reference | `PROOF.md` Match & Check |
|---|---|---|
| Function class | L7 (`\fdom`: $\{0,1\}^n \times \{0,1\}^n \to \{0,1\}$, total) | **Exact.** $G_N : \{0,1\}^{M_N} \times \{0,1\}^{M_N} \to \{0,1\}$ is defined on every input pair with zero residual promise. |
| $\mathrm{bound}^{(1)}_\epsilon(f)$ | L145–183 ($\alpha$-balanced, balanced $= 1/4$-balanced, $\mathrm{err}(R,\mu,1)$, $\mathrm{size}(\mu,\epsilon,f,1)$, $\epsilon = 1/4$) | **Exact.** Theorem 4 uses strictly balanced distributions ($\alpha = 1/2$, hence balanced) and $\epsilon = 1/4$. |
| $UT^{(1)}_{s,2s}(f)$ | L346–370 ($1$-inputs in $\ge 2s$ rectangles, $0$-inputs in $\le s$ rectangles, $\lceil \log P \rceil$) | **Exact / strictly stronger.** Theorem 3 proves the lower bound for multisets of rectangles (hence a fortiori for sets), uniformly for all $s \ge 1$ with no dependence on $s$. |
| $\mathrm{AM}_\epsilon(f)$ | L824–856 (public coin first, then private-guess nondeterministic protocol; cost = max communication over coins; $\epsilon = 1/4$) | **Exact / strictly stronger.** Theorem 2 gives a 1-way Alice $\to$ Bob protocol with completeness $1$, soundness error $\le 1/64 < 1/4$, using $ktp$ uniform public random bits; Alice's private guess determines her message deterministically from $(\mathbf{x}, U)$. Also achieves identical $O(\log^3 M_N \log\log M_N)$ cost in the public-Merlin $\mathsf{BP}\cdot\mathsf{NP}$ model. |
| $\mathrm{MA}_\epsilon(f)$ | L209–210, L858–871 (shared nondeterministic proof $w$ of length $a$, then public-coin randomized protocol of communication $q_{\mathrm{v}}$; two-sided error $\epsilon = 1/4$; cost $a + q_{\mathrm{v}}$) | **Exact / strictly stronger.** Theorem 5 proves the lower bound for public-coin, two-sided error $1/4$, variable-length proofs $\le a$ (covering fixed-length, private-coin, and one-sided error models as special cases). |
| $\mathrm{SBP}(f)$ | Standard Göös–Watson (*ToC 2016*): $\ge \alpha$ on $1$-inputs, $\le \alpha/2$ on $0$-inputs, cost $c + \log(1/\alpha)$ | **Exact.** Theorem 3 amplifies $\ell = \lceil \log(2 A_N) \rceil$ times and bounds accepting leaf rectangles ($\le 2^{\ell c}$ per random string). |

---

## 2. Adversarial Audit of the Construction & $\mathrm{AM}$ Protocol (Section 3 & Theorem 2)

### 2.1 Explicit Circuit $C_{N,k}$ (§3.1)
- **Correctness:** Stage 1 computes $z^{(r)}_{u,\ell} = \bigoplus_{t=0}^{b-1}(x^{(r)}_{u,\ell,t} \wedge y^{(r)}_{u,\ell,t})$ ($Npb$ $\wedge$-gates). Stage 2 computes equality indicators $e^{(r)}_{u,v} = \mathbf{1}[g_{z^{(r)}}(u) = v]$ ($N^2(p-1)$ $\wedge$-gates). Stage 3 runs the 3-state one-hot saturating preimage counter $(a_0, a_1, a_2) \in \{(1,0,0), (0,1,0), (0,0,1), (0,0,0)\}$ for counts $\{0, 1, 2, \ge 3\}$ ($5 N^2$ $\wedge$-gates); transitions verified for both $e = 0$ and $e = 1$ across all 4 states, with mutually exclusive XOR operands in $a'_1, a'_2$. Stage 4 computes $\mathrm{IsBij}^{(r)} = \bigwedge_v c^{(r)}_{v,1}$ and $\mathrm{Is2to1}^{(r)} = \bigwedge_v (c^{(r)}_{v,0} \oplus c^{(r)}_{v,2})$ ($2(N-1)$ $\wedge$-gates), and $D^{(r)} = \mathrm{IsBij}^{(r)} \oplus \mathrm{Is2to1}^{(r)}$ (mutually exclusive since $N \ge 1$). Stage 5 computes $D_{N,k} = \bigwedge_{r=0}^{k-1} D^{(r)}$ ($k-1$ $\wedge$-gates) and output gate $q$ computing $(\neg D_{N,k}) \wedge 1 = 1 - D_{N,k}$ ($1$ $\wedge$-gate).
- **Exact gate count:** $k(Npb + N^2(p-1) + 5N^2 + 2(N-1)) + (k-1) + 1 = k(N^2(p+4) + N(pb+2) - 1) = q$. Confirmed algebraically and by `verify.py` Suite 2.

### 2.2 Characteristic-2 FL-PCP Predicate $V_{D_{N,k}}$ (Lemma 6)
- **Exactness & uniqueness (Lemma 6(1)):** Checked against adversarial non-$\mathbb{F}_2$ polynomial evaluations $p(\tau_i) \in K \setminus \{0,1\}$ and vanishing-polynomial perturbations $\tilde{p} = p^* + \prod_{j=1}^q (T - \tau_j)$.
  - Because $K = \mathbb{F}_{2^{s_N}}$ has characteristic $2$ and $|K| = 2^{s_N} \ge 2q > 2q - 2 \ge q$, any $p$ of degree $\le 2q-2$ satisfying $p \equiv f_p g_p$ and $p(\tau_q) = 0$ satisfies by induction on $j = 1, \dots, q$: $a_j^p = a_j \in \mathbb{F}_2$, $b_j^p = b_j \in \mathbb{F}_2$, and $p(\tau_j) = f_p(\tau_j) g_p(\tau_j) = a_j b_j = w_j \in \mathbb{F}_2$. Uniqueness of degree-$\le (q-1)$ interpolation at $q$ distinct points forces $f_p \equiv f$, $g_p \equiv g$, and hence $p \equiv fg = p^*$ uniquely; $0 = p(\tau_q) = w_q = 1 - D_{N,k}$ forces $D_{N,k} = 1$.
  - Perturbations $\tilde{p} = p^* + \prod_{j=1}^q (T - \tau_j)$ have $\tilde{p} \not\equiv f_{\tilde{p}} g_{\tilde{p}}$ and fail at every $t^* \in K \setminus \{\tau_1, \dots, \tau_q\}$ (nonempty since $|K| \ge 2q > q$).
  - Because an $\mathbb{F}_2$-basis of $K$ gives a bijection $\{0,1\}^{\ell_N} \leftrightarrow \{p \in K[T] : \deg p \le 2q - 2\}$ ($\ell_N = (2q-1) s_N$), the unique accepting certificate $c^*(\mathbf{x}, \mathbf{y}) \in \{0,1\}^{\ell_N}$ is strictly unique as a bit string (essential for $\Pr_{\Lambda_{\mathrm{unif}}}[F_N = 1] = |\Gamma|^{-1}$ in Lemma 9).
- **Pointwise $\mathsf{NP}$ refutation (Lemma 6(2)):** Since $\deg(p - f_p g_p) \le 2q - 2 < |K|$, $p \not\equiv f_p g_p \iff \exists t^* \in K : p(t^*) \neq f_p(t^*) g_p(t^*)$.
- **Additive sharing (Lemma 6(3)):** Because $\mathrm{char}(K) = 2$, $c = c_A \oplus c_B \iff p = p_A + p_B$. Putting the constant term $\alpha_j^{(0)}, \beta_j^{(0)}$ strictly in Alice's share $a_j^A, b_j^A$ and omitting it from Bob's share $a_j^B, b_j^B$ yields $a_j^p = a_j^A + a_j^B$ and $b_j^p = b_j^A + b_j^B$ with $a_j^A, b_j^A$ depending purely on $(\mathbf{x}, c_A)$ and $a_j^B, b_j^B$ purely on $(\mathbf{y}, c_B)$. Linearity of Lagrange interpolation $f_p(t) = \sum_{j=1}^q a_j^p L_j(t)$ splits $p(t), f_p(t), g_p(t), p(\tau_q)$ additively with zero communication beyond sending Alice's $4$ shares ($4 s_N$ bits), including at boundary points $t \in \{\tau_1, \dots, \tau_q\}$ where $L_j(\tau_i) = \delta_{i,j}$.

### 2.3 Cheating Analysis on $\Pi_{G_N}$ (Theorem 2)
- **Soundness ($\le 1/64$) on $G_N^{-1}(0)$:** Every $0$-input of $G_N$ satisfies $F_N = 1$, hence by Lemma 6(1) $D_{N,k}(\mathbf{x}, \mathbf{y}) = 1$ (zero off-promise coordinates), $o_L = 1$, and $c_L = c^*(\mathbf{x}, \mathbf{y})$.
  - Choosing $J = L$ always fails Check 2 ($\mathrm{flag} = 0$ fails as $o_L = 1$; $\mathrm{flag} = 1$ fails for every $t^* \in K$ as $p_L(\tau_q) = 0$ and $p_L(t^*) = f_{p_L}(t^*) g_{p_L}(t^*)$).
  - Choosing any $J \neq L$ with some $r$ having $L_r = 0, J_r = 1$ always fails Check 1 because $g_r$ is a bijection and has no collision $u_{r,1} \neq u_{r,2}$.
  - Even for an adaptive omniscient Merlin who sees all public challenges $(y_{r,a}) \in [N]^{kt}$ before selecting $J \neq L$, any accepting $J \neq L$ must flip at least one coordinate $r$ with $L_r = 1$ ($2$-to-$1$, $|\mathrm{Im}(g_r)| = N/2$) to $J_r = 0$, which requires $E_r := \{\forall a \in [t],\; y_{r,a} \in \mathrm{Im}(g_r)\}$. Since targets are i.i.d. uniform on $[N]$, $\Pr[E_r] = 2^{-t} \le \frac{1}{64k}$. Union bound over $\{r : L_r = 1\}$ gives soundness error $\le k \cdot \frac{1}{64k} = \frac{1}{64}$.
  - Neither Alice (in Klauck's private-guess model, where her strategy deterministically outputs true $x$-blocks, $o_J^A$, and $4$ shares from $(\mathbf{x}, U)$) nor Merlin (in public-Merlin $\mathsf{BP}\cdot\mathsf{NP}$, where Alice and Bob verify their respective blocks and shares locally) can forge input values or shares.
- **Perfect completeness ($= 1$) on $G_N^{-1}(1)$:** For every $1$-input and every challenge realization, setting $J^*_r = 0$ iff $g_r$ is a bijection and $J^*_r = 1$ otherwise passes Check 1 with probability $1$ (surjectivity for bijections; Pigeonhole Principle on finite $[N] \to [N]$ for every non-bijection, including all off-promise functions). On legal $1$-inputs ($D_{N,k} = 1$), $J^* = L$ and either $o_{J^*} = 0$ ($\mathrm{flag} = 0$) or $V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c_{J^*}) = 0$ ($\mathrm{flag} = 1$). On off-promise $1$-inputs ($D_{N,k} = 0$), Lemma 6(1) guarantees $V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c_{J^*}) = 0$ regardless of drawer contents (even if all drawers have $o_j = 1$ and forged $p_j(\tau_q) = 0$), so $\mathrm{flag} = 1$ passes with probability $1$.
- **Communication cost:** Unambiguously prefix-free encoding of length at most $k + k \cdot \max(t(p+pb), 2p+2pb) + 1 + 5s_N = O(\log^3 M_N \log\log M_N)$.

---

## 3. Adversarial Audit of the Lower Bounds (Lemmas 1–9, Theorems 3–5)

- **Parameter setup (§1.2):** Independently checked in exact integer/`Fraction` arithmetic for all $p \in \{4, \dots, 500\}$: $\delta^3 \ge 2^{-7 L_m} = 2^{-0.07 b}$, $\tau \ge 5 d L_m = db/20$, $k + 3 < 2.5 d L_m$, $4 d(d-1) < N - 1$, $20(2b-2) \ge 39b$, $1 + bm\ln 2 \le bm$, $2bm/\epsilon \le 2^{0.2 b}$, $\frac{7}{8}\frac{1-\epsilon_0}{1+\epsilon_0}(1-\epsilon)^2 > \frac{1}{2}$, $32(\ln 2)\tau < 2^k / 4$, and $4\cdot 2^k + 4 \le 2^{k+3}$.
- **Lemma 1 (Outer Collision Query Bound):** Uniform sampling of $\nu_1$ via (uniform perfect matching $M$, independent uniform injection $M \to [N]$) is bijective and exact. For any $S \subseteq [N]$ of size $r \le d$, $\Pr_M[\neg E_{\mathrm{distinct}}] \le \binom{r}{2}/(N-1) \le d(d-1)/(2(N-1)) < 1/8$, and conditioned on $E_{\mathrm{distinct}}$ the restriction to $S$ is identically distributed to $\nu_0$, yielding $\nu_1(K) \ge \frac{7}{8} \nu_0(K)$ (strict when $\nu_0(K) > 0$; see Nit 1).
- **Lemma 2 & Corollary 2.1 (Chor–Goldreich Lifting):** Walsh–Hadamard spectral norm $\|M\|_{2\to 2} = 2^{b|I|/2}$, Cauchy–Schwarz on independent $0.6$-dense sources gives $|\widehat{P}(I)| \le 2^{-|F|} 2^{-0.1 b |I|}$, geometric series sum gives $P(z_F) \in (1 \pm 2^{-5 L_m}) 2^{-|F|}$. Fiber counts $|g_{\mathrm{IP}}^{-1}(z_i)| = 2^{2b-1} + (-1)^{z_i} 2^{b-1}$ give $|G^{-1}(z)| \in (1 \pm 2^{-5 L_m}) 2^{2bm - m}$; ratio yields $\mathrm{acc}_R(z) \in (1 \pm 3 \cdot 2^{-5 L_m}) a_R h_R(z)$, including boundary cases $\mathrm{free}_R = \emptyset$ and $\mathrm{fix}_R = \emptyset$.
- **Lemma 3 (GLMWZ Core Packing):** Checked termination (strict decrease of $|X| + |Y|$; empty remainder triggers $D(\emptyset \mid R_{\mathrm{in}}) = 0 \le \delta$ and cleanly exits loop; $B \neq \emptyset$ guaranteed since $\delta < 1$), pairwise disjointness, round-$m+1$ zero-error termination, error mass $\le 2\delta$ per call and $\le 2m\delta = \epsilon$ overall, transition lower bound $D(R_{j+1} \mid R_j) > \delta^2 2^{-1.8 b |I_j|}$, telescoping $D(R) > 2^{-0.05 db - 1.87 b |\mathrm{fix}_R|}$, and fiber upper bound $D(Q) \le 2^{-(2b-2)|\mathrm{fix}_R|} \le 2^{-1.95 b |\mathrm{fix}_R|}$, forcing $|\mathrm{fix}_R| < \frac{5}{8} d \le d$.
- **Lemma 4 (Harmonic Pruning):** Checked $\theta = \frac{\epsilon}{2bm}$, harmonic sum $\theta \sum_{j=1}^M \frac{1}{j} \le \theta(1 + bm\ln 2) \le \frac{\epsilon}{2} < 1$, nonemptiness of $\{j : D_X(x_j) \ge \theta/j\}$, tail loss $< \frac{\epsilon}{2}$ (see Nit 2), pointwise lower bound $D_X(x) \ge \theta / |X'|$ on $X'$, and density transfer $\Pr_{U(X')}[\mathbf{x}_I = \alpha] \le \frac{2bm}{\epsilon} 2^{-0.8 b |I|} \le 2^{-0.6 b |I|}$. Union bound on $R' = X' \times Y'$ yields $D(R' \mid R) > 1 - \epsilon$ with independent uniform marginals on $X'$ and $Y'$.
- **Proposition 5 & Lemma 7 (1-Copy & $k$-Copy Hybrid Corruption Bounds):** Combining Lemmas 1, 3, 4 and Corollary 2.1 gives $\tilde{\nu}_0(Q) \le 2 \tilde{\nu}_1(Q) + 2^{-5 d L_m}$. Fubini layer-cake representation extends this to product functions $f_0(x) g_0(y)$ with $f_0, g_0 \in [0,1]$, and coordinate-by-coordinate hybrid induction across the $|z| \le k$ coordinates with $z_r = 1$ (valid since $\nu_z$ is a product distribution across copies) yields $\mathbb{E}_{\nu_{0^k}}[fg] \le 2^k \mathbb{E}_{\nu_z}[fg] + 2^k \cdot 2^{-5 d L_m}$.
- **Lemma 8 (Pinsker's Inequality):** Elementary self-contained proof via log-sum inequality and $\phi'(b) \le 0$ verified for all boundary cases ($b = 0$, $b = 1$, $a = 1$, $0 < b < a < 1$).
- **Lemma 9 (Cheat-Sheet Corruption Bound):**
  - Supports checked: $\mathrm{supp}(\Lambda_0) \subseteq G_N^{-1}(1)$ (via conditioning $\Lambda_{\mathrm{unif}}$ on $F_N = 0$; uniqueness of $c^*$ gives $\Pr_{\Lambda_{\mathrm{unif}}}[F_N = 1] = |\Gamma|^{-1} \le 1/2$, so $\Lambda_0(R) \le 2 \Lambda_{\mathrm{unif}}(R)$) and $\mathrm{supp}(\Lambda_1) \subseteq G_N^{-1}(0)$ (drawer $Z = L(\mathbf{X}, \mathbf{Y})$ carries $w^*(\mathbf{X}, \mathbf{Y}) = (1, c^*(\mathbf{X}, \mathbf{Y}))$).
  - Truncation at $2^{-\tau}$ loses $\le 2^{-\tau} \le 2 \cdot 2^{-\tau}$ pointwise.
  - Subadditivity of Shannon entropy + Lemma 8 + Markov gives $|\{0,1\}^k \setminus \mathrm{Good}_A(\mathbf{x})| \le 32(\ln 2)\tau < \frac{1}{4} \cdot 2^k$ whenever $\tilde{f}(\mathbf{x}) > 0$, and identically for $\mathrm{Good}_B(\mathbf{y})$, so $|\mathrm{Good}_A(\mathbf{x}) \cap \mathrm{Good}_B(\mathbf{y})| > \frac{1}{2} \cdot 2^k$. Crucially, $\tilde{f}_z(\mathbf{x})$ depends only on $(\mathbf{x}, \mathcal{A}, z)$ and $\tilde{g}_z(\mathbf{y})$ only on $(\mathbf{y}, \mathcal{B}, z)$, so Lemma 7 applies cleanly to each $(\tilde{f}_z, \tilde{g}_z)$.
  - Exact conditional expectation identity $\Pr_{\Lambda_1}[R \mid z, \mathbf{x}, \mathbf{y}] = f(\mathbf{x}) g(\mathbf{y}) \kappa_z(\mathbf{x}, \mathbf{y})$ with $\kappa_z = |\Gamma| \sum_u P_{\mathbf{x}, z}(u) Q_{\mathbf{y}, z}(u \oplus w^*)$ verified both algebraically and by exact enumeration; TV $\le 1/8$ implies $|S_P \cap S_Q| \ge |\Gamma|/2$ and hence $\kappa_z \ge 1/8$.
  - Combining (1)–(3) yields $\Lambda_0(R) \le A_N \Lambda_1(R) + \eta_N$ with $A_N = 32 \cdot 2^k$ and $\eta_N \le 2^{-2.5 d L_m}$.
- **Theorem 3 ($UT^{(1)}_{s,2s}$ and $\mathrm{SBP}$):** $\ell$-fold intersection multiset ($\ell = \lceil \log(2 A_N) \rceil$) and $\ell$-fold independent repetition cleanly drive the ratio gap above $2 A_N$, yielding $\Omega(d L_m / \log N) = \Omega(\sqrt{N}) = \Omega(M_N^{1/5} / \log^{4/5} M_N)$.
- **Theorem 4 ($\mathrm{bound}^{(1)}$):** Self-contained odds-drop induction constructing $R_t$ with $\mu(G_N^{-1}(1) \cap R_t) \ge \frac{3}{4} 2^{-t\kappa}$ and $\mu(G_N^{-1}(0) \cap R_t) \le 3^{-t} \mu(G_N^{-1}(1) \cap R_t)$ checked line-by-line (including $Q_0 = 0$ branch and $\kappa \ge 0$). At $t = \lceil \log_3(2 A_N) \rceil$, Lemma 9 yields $t\kappa \ge \log(3/(4\eta_N)) \ge 2.5 d L_m - 1$, giving $\mathrm{bound}^{(1)}(G_N) = \Omega(\sqrt{N}) = \Omega(M_N^{1/5} / \log^{4/5} M_N)$.
- **Theorem 5 ($\mathrm{MA}$):** Majority amplification over $r = 2\lceil 4\ln(16 A_N 2^a) \rceil + 1$ independent runs via Hoeffding's inequality ($e^{-2r(1/4)^2} = e^{-r/8} < 2^{-a-1}/(8 A_N)$), averaging over $< 2^{a+1}$ proofs of length $\le a$ to fix $w^*$ with $\Lambda_0$-coverage $\ge 2^{-a-1}$, and summing Lemma 9 over the $\le 2^{q'}$ accepting transcript rectangles yields $a + 1 + q' \ge 2.5 d L_m - 1$, hence $c(c + \log N) = \Omega(\sqrt{N}\log N)$ and $c = \Omega(N^{1/4}\sqrt{\log N}) = \Omega(M_N^{1/10}\log^{1/10} M_N)$.

---

## 4. Mechanical, AST, and Independent Adversarial Verification

1. **Author's verification script:** Ran `.venv/bin/python -W error -u targets/klauck-cs0208006-am-vs-ma/verify.py` — exited `0`, output `ALL 7 SUITES PASSED.`
2. **Independent AST audit of `verify.py`:** Confirmed pure stdlib imports (`ast`, `fractions`, `itertools`, `math`, `pathlib`, `sys`), zero `float` / `complex` literals or identifiers, zero `ast.Div` operators, zero floating-point `math` calls, and zero `eval`/`exec`.
3. **Independent in-memory adversarial Python tests (no files written to disk):**
   - **Parameter sweep ($p = 4, \dots, 500$):** Independently verified every intermediate and final inequality in §1.2, Lemmas 1–4, Proposition 5, Lemma 9, and Theorems 2–5 in exact integer/`Fraction` arithmetic.
   - **Test A (Exhaustive FL-PCP over $\mathbb{F}_{2^3}$):** Exhaustively checked all $8^5 = 32{,}768$ polynomials of degree $\le 4$ on a $q = 3$ multiplication-gate circuit for both $D = 1$ and $D = 0$ inputs: verified strict uniqueness for $D = 1$, zero cheating polynomials (including non-$\mathbb{F}_2$ evaluations at $\tau_i$) for $D = 0$, and explicit single-point refutation of vanishing-polynomial perturbations $p^* + \prod_j (T - \tau_j)$.
   - **Test B (Exhaustive omniscient Merlin on $\Pi_{G_N}$):** For $N = 4, k = 2, t = 2$, enumerated all $4^4 = 256$ public challenges $(y_{r,a})$ against an omniscient adaptive Merlin with $o_J = 0$ in every wrong drawer $J \neq L$: exact acceptance probabilities equal $0$ ($L=(0,0)$), $1/4$ ($L=(0,1)$), and $7/16$ ($L=(1,1)$), matching $1 - (1 - 2^{-t})^{|L|} \le k 2^{-t}$ exactly.
   - **Test C (Exact Lemma 1 at $N = 6$):** Enumerated all $720$ bijections and $1{,}800$ $2$-to-$1$ functions on $[6]$ and confirmed exact $2$-query ratio $4/5 = 1 - 1/(N-1)$.
   - **Test D (Live execution of Lemma 3 Core Packing):** Executed the exact $\mathsf{Partition}$ loop of Lemma 3 on an explicit lifted distribution ($m = 2, b = 3$) and adversarial biased rectangle $L$; verified every round invariant, step lower bound, disjointness, $(0.8, D)$-density of all $466$ output rectangles, and exact total mass partition with error $\le 2m\delta$.
   - **Test E (Adversarial correlated-drawer Lemma 9 check):** Verified exact conditional $\Lambda_1(R)$ identity on correlated non-product subsets of $\Gamma^{2^k}$ ($k=2, |\Gamma|=4$) across all drawers and shifts $w^*$, and tested extremal TV $= 1/8$ distributions ($\kappa_{\min} = 3/4 \ge 1/8$).

---

## 5. Minor Non-Blocking Cosmetic Nits

None of the following affects correctness of any theorem or proof step, recorded for completeness:

1. **Lemma 1 statement (`PROOF.md` L85):** States strict inequality $\nu_1(K) > \frac{7}{8}\nu_0(K)$ for every event $K$ depending on $\le d$ bits; when $\nu_0(K) = \nu_1(K) = 0$ (e.g., $K = \emptyset$), this should be $\ge$ (the proof establishes $\nu_1(K) \ge \Pr_{\nu_1}[E_{\mathrm{distinct}}]\nu_0(K)$ with $\Pr_{\nu_1}[E_{\mathrm{distinct}}] > \frac{7}{8}$, so $\ge$ holds everywhere and $>$ whenever $\nu_0(K) > 0$). Proposition 5 (L165) uses only $\ge$ (and applies it with $\nu_0(h_{R'}) > 0$).
2. **Lemma 4 proof (`PROOF.md` L151):** In $D_X(X \setminus X') = \sum_{j=k^*+1}^M D_X(x_j) < \theta \sum_{j=k^*+1}^M \frac{1}{j} \le \frac{\epsilon}{2}$, if $k^* = M$ the empty sum has equality $0 = 0$ at the first inequality, though the conclusion $D_X(X \setminus X') = 0 < \frac{\epsilon}{2}$ still holds strictly.
3. **Remark on bitonic sorting (`PROOF.md` §5.3 Remark):** States $q = O(k N \log^3 N)$ and $M_N = O(N^{3/2} \log^5 N)$; with $k = \Theta(\log N)$ and $s_N = \Theta(\log N)$, $2^k \ell_N = O(N^{3/2} \log^6 N)$ (one extra $\log N$ factor). This appears only in a non-theorem remark and the stated $\tilde{\Omega}(M_N^{1/3})$ / $\tilde{\Omega}(M_N^{1/6})$ bounds remain valid.

---

## Final Verdict

**PASS.** All mathematical arguments, definitions, parameter inequalities, and exact computational checks hold up under ruthless adversarial scrutiny.
