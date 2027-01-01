# Disproof of the $\sqsubseteq$-Minimality Conjecture for $\Phi^s_{\mathrm{MC}}$

- **Target:** [TARGET.md](TARGET.md) — Gert de Cooman, Jasper De Bock, and Márcio Alves Diniz, *"Coherent Predictive Inference under Exchangeability with Imprecise Probabilities"*, *Journal of Artificial Intelligence Research*, Vol. 52, pp. 1–95, 2015 (`doi:10.1613/jair.4490`, published `2015-01`, submitted `2014-07`; VoR PDF SHA-256 `5c6e2bf1a35c84990d94a893be69628500008a86d954f6120970863dd2c51bfa`).
- **Location:** **Section 15** (*Characterisation of the IDMM Immediate Predictions*), **PDF p. 50**.
- **Result:** **FALSE (disproof for every real $s > 0$).** We construct an explicit coherent, representation insensitive, and specific inference system $\Psi^s \in \mathbb{C}_{\mathrm{rs}}$ with $\Psi^s \sqsubsetneq \Phi^s_{\mathrm{MC}}$ and $\phi_{\Psi^s}(n, k) = \phi^s_{\mathrm{MC}}(n, k)$ for all $n, k \in \mathbb{N}_0$ with $k \le n$ (in particular, $\phi_{\Psi^s}(1, 1) = \frac{1}{1+s}$), together with explicit separating degree-$2$ polynomials and desirable gambles in $\mathcal{D}^2_{\{H, T\}}$ and $\mathcal{D}^1_{\{H, T\}}\rfloor(1, 0)$.
- **Scope:** This strictly refutes the literal $\sqsubseteq$-minimality conjecture on p. 50 (and minimality of the associated sets of desirable gambles) for every real $s > 0$. **Important limitation:** $\Psi^s$ and $\Phi^s_{\mathrm{MC}}$ induce the **same** lower previsions $\underline{H}$ and $\underline{P}^{\hat{n}}(\cdot \mid \check{\boldsymbol{m}})$ (and the same lower probability function $\phi(n, k)$); the weaker question of whether $\Phi^s_{\mathrm{MC}}$ is minimal at the level of lower previsions remains **open** and is not claimed here.

---

## 1. Exact Statement Refuted

Let $\mathbb{F}$ denote the collection of all finite non-empty category sets (Definition 6, p. 28). For each $A \in \mathbb{F}$, let $\Sigma_A := \{\boldsymbol{\theta} \in \mathbb{R}^A : \boldsymbol{\theta} \ge 0,\; \theta_A = 1\}$ be the probability simplex (where $\theta_A := \sum_{x \in A} \theta_x$), $\mathcal{V}(A)$ the space of multivariate polynomials on $\Sigma_A$, $\mathcal{V}^+(A)$ the set of Bernstein positive polynomials (those with positive Bernstein coefficients in some degree $n \ge \deg(p)$), $\mathcal{V}^{++}(A)$ the set of polynomials strictly positive on $\mathrm{int}(\Sigma_A)$, and $\mathcal{B}_{A,\boldsymbol{m}}$ the Bernstein basis polynomial of degree $m_A$ for count vector $\boldsymbol{m} \in \mathcal{N}_A \cup \{\mathbf{0}\}$ (Section 5.3, p. 24; with $\mathcal{B}_{A,\mathbf{0}} = 1$). Here $\mathbb{N} = \{1, 2, \dots\}$ and $\mathbb{N}_0 = \{0, 1, 2, \dots\}$.

An inference system $\Phi : A \mapsto \Phi(A) \subseteq \mathcal{V}(A)$ is **coherent** ($\Phi \in \mathbb{C}$) if every $\Phi(A)$ satisfies (B1)–(B3) (p. 24):
- **(B1)** $0 \notin \Phi(A)$;
- **(B2)** $\mathcal{V}^+(A) \subseteq \Phi(A)$;
- **(B3)** $\mathrm{posi}(\Phi(A)) = \Phi(A)$, where $\mathrm{posi}(\mathcal{A}) := \{\sum_{j=1}^k \lambda_j f_j : f_j \in \mathcal{A},\; \lambda_j \in \mathbb{R}_{>0},\; k \in \mathbb{N}\}$ (Equation (1), excluding the empty sum $0$).

Inference systems are ordered by pointwise inclusion (Section 6, p. 29):
$$\Phi_1 \sqsubseteq \Phi_2 \iff (\forall A \in \mathbb{F})\,\Phi_1(A) \subseteq \Phi_2(A),$$
with non-empty infima given pointwise by $(\inf_{i \in I} \Phi_i)(A) = \bigcap_{i \in I} \Phi_i(A)$. By Statement (25) (p. 29), Theorem 8 (p. 31), and Theorem 12 (p. 32), the class $\mathbb{C}_{\mathrm{rs}}$ of coherent, representation insensitive, and specific inference systems is closed under arbitrary non-empty infima.

For any real $s > 0$, define the open-ball hyperparameter set (Section 12, p. 42):
$$\Delta^s_A := \{\boldsymbol{\alpha} \in \mathbb{R}_{>0}^A : \alpha_A < s\}, \qquad \Phi^s_{\mathrm{IDM}}(A) := \mathcal{H}^s_{\mathrm{IDM}, A} := \{p \in \mathcal{V}(A) : (\forall \boldsymbol{\alpha} \in \Delta^s_A)\,\mathrm{Di}_A(p \mid \boldsymbol{\alpha}) > 0\},$$
where $\mathrm{Di}_A(\cdot \mid \boldsymbol{\alpha})$ is the Dirichlet expectation operator. Let $\Phi_{\mathrm{SC}}$ be the skeptically cautious inference system (Section 11, pp. 40–41), characterized on $\boldsymbol{m} \in \mathcal{N}_A \cup \{\mathbf{0}\}$ by Proposition 18 (p. 40) and Proposition 19 (p. 40):
$$\Phi_{\mathrm{SC}}(A) = \mathcal{H}_{\mathrm{SC}, A, \mathbf{0}} = \{p \in \mathcal{V}(A) \setminus \{0\} : (\forall K \in \min S_{A, \mathbf{0}}(p))\, p|_{\Sigma_K} \in \mathcal{V}^{++}(K)\},$$
where $S_{A, \mathbf{0}}(p) := \{\emptyset \neq K \subseteq A : p|_{\Sigma_K} \neq 0\}$ and $\min S_{A, \mathbf{0}}(p)$ is the set of inclusion-minimal elements of $S_{A, \mathbf{0}}(p)$. By Theorems 20 and 21 (pp. 41, 44), $\Phi_{\mathrm{SC}}, \Phi^s_{\mathrm{IDM}} \in \mathbb{C}_{\mathrm{rs}}$, so $\Phi^s_{\mathrm{MC}} := \inf\{\Phi_{\mathrm{SC}}, \Phi^s_{\mathrm{IDM}}\} \in \mathbb{C}_{\mathrm{rs}}$. Its lower probability function is (p. 50):
$$\phi^s_{\mathrm{MC}}(n, k) = \min\{\phi_{\mathrm{SC}}(n, k),\, \phi^s_{\mathrm{IDM}}(n, k)\} = \begin{cases} \frac{n}{n+s} & \text{if } k = n > 0, \\ 0 & \text{otherwise.} \end{cases}$$

The conjecture on PDF p. 50 states verbatim:

> We conjecture that $\Phi^s_{\mathrm{MC}}$ could be the smallest, most conservative, representation insensitive and specific coherent inference system with a given value $\phi(1, 1) = \frac{1}{1+s}$, but offer no proof for this.

Here "smallest, most conservative" means least under the pointwise inclusion order $\sqsubseteq$ on $\mathbb{C}_{\mathrm{rs}}$ (matching Section 15, p. 49, which defines $\Phi^s$ as the smallest element of $\mathbb{C}_{\mathrm{rs}}$ with $\phi(1, 1) \ge \frac{1}{1+s}$).

---

## 2. Counterexample Construction and Proof

Fix any real $s > 0$. Mirroring the paper's own construction of the Haldane inference system $\Phi_{\mathrm{H}}(A) := \bigcup_{s' > 0} \Phi^{s'}_{\mathrm{IDM}}(A)$ (Section 14, p. 46; Theorem 25), define two inference systems $\mathcal{U}^s$ and $\Psi^s$ by:
$$\mathcal{U}^s(A) := \bigcup_{s' > s} \Phi^{s'}_{\mathrm{IDM}}(A) = \bigcup_{s' > s} \mathcal{H}^{s'}_{\mathrm{IDM}, A}, \qquad \Psi^s(A) := \Phi_{\mathrm{SC}}(A) \cap \mathcal{U}^s(A) \qquad (\forall A \in \mathbb{F}),$$
that is, $\Psi^s := \inf\{\Phi_{\mathrm{SC}}, \mathcal{U}^s\}$.

### Step 1: Inclusion $\Psi^s \sqsubseteq \Phi^s_{\mathrm{MC}}$

If $0 < s_1 \le s_2$, then $\Delta^{s_1}_A \subseteq \Delta^{s_2}_A$ for every $A \in \mathbb{F}$. Hence, if $\mathrm{Di}_A(p \mid \boldsymbol{\alpha}) > 0$ holds for all $\boldsymbol{\alpha} \in \Delta^{s_2}_A$, it holds in particular for all $\boldsymbol{\alpha} \in \Delta^{s_1}_A$, so
$$\mathcal{H}^{s_2}_{\mathrm{IDM}, A} \subseteq \mathcal{H}^{s_1}_{\mathrm{IDM}, A} \qquad (0 < s_1 \le s_2,\; \forall A \in \mathbb{F}). \tag{1}$$
Taking the union over all $s' > s$ gives $\mathcal{U}^s(A) \subseteq \mathcal{H}^s_{\mathrm{IDM}, A} = \Phi^s_{\mathrm{IDM}}(A)$, and intersecting with $\Phi_{\mathrm{SC}}(A)$ gives $\Psi^s(A) \subseteq \Phi_{\mathrm{SC}}(A) \cap \Phi^s_{\mathrm{IDM}}(A) = \Phi^s_{\mathrm{MC}}(A)$ for every $A \in \mathbb{F}$. Thus $\Psi^s \sqsubseteq \Phi^s_{\mathrm{MC}}$.

### Step 2: Membership $\Psi^s \in \mathbb{C}_{\mathrm{rs}}$

We first prove $\mathcal{U}^s \in \mathbb{C}_{\mathrm{rs}}$.

- **Bernstein coherence (B1)–(B3) (p. 24):** Fix $A \in \mathbb{F}$.
  - *(B1)* For every $s' > s$, $\Phi^{s'}_{\mathrm{IDM}} \in \mathbb{C}_{\mathrm{rs}}$ (Theorem 21, p. 44), so $0 \notin \mathcal{H}^{s'}_{\mathrm{IDM}, A}$. Therefore $0 \notin \bigcup_{s' > s} \mathcal{H}^{s'}_{\mathrm{IDM}, A} = \mathcal{U}^s(A)$.
  - *(B2)* Setting $s' := s + 1 > s$, Theorem 21 gives $\mathcal{V}^+(A) \subseteq \mathcal{H}^{s+1}_{\mathrm{IDM}, A} \subseteq \mathcal{U}^s(A)$.
  - *(B3)* The inclusion $\mathcal{U}^s(A) \subseteq \mathrm{posi}(\mathcal{U}^s(A))$ is immediate (take $k = 1$, $\lambda_1 = 1$). Conversely, let $p = \sum_{j=1}^k \lambda_j p_j$ with $k \in \mathbb{N}$, $\lambda_j \in \mathbb{R}_{>0}$, and $p_j \in \mathcal{U}^s(A)$ for each $j \in \{1, \dots, k\}$. For each $j$, choose $s_j > s$ such that $p_j \in \mathcal{H}^{s_j}_{\mathrm{IDM}, A}$, and let $s^* := \min\{s_1, \dots, s_k\}$. Since $k$ is finite and positive, $s^* > s$. By monotonicity (1), $p_j \in \mathcal{H}^{s^*}_{\mathrm{IDM}, A}$ for all $j = 1, \dots, k$. Because $\mathcal{H}^{s^*}_{\mathrm{IDM}, A}$ satisfies (B3) (Theorem 21), $p \in \mathrm{posi}(\mathcal{H}^{s^*}_{\mathrm{IDM}, A}) = \mathcal{H}^{s^*}_{\mathrm{IDM}, A} \subseteq \mathcal{U}^s(A)$.

- **Representation insensitivity (Theorem 7 / (RI3), p. 30):** Let $A, D \in \mathbb{F}$, let $\rho : A \to D$ be surjective, let $p \in \mathcal{V}(D)$, and let $\boldsymbol{m} \in \mathcal{N}_A \cup \{\mathbf{0}\}$. With $R_\rho : \mathbb{R}^A \to \mathbb{R}^D$ defined by $R_\rho(\boldsymbol{\alpha})_z := \sum_{x \in A : \rho(x) = z} \alpha_x$ (Equation (26), p. 30), Theorem 21 and Theorem 7 give the middle equivalence below for every single $s' > s$:
  $$\begin{aligned}
  (p \circ R_\rho)\mathcal{B}_{A, \boldsymbol{m}} \in \mathcal{U}^s(A)
  &\iff (\exists s' > s)\,(p \circ R_\rho)\mathcal{B}_{A, \boldsymbol{m}} \in \Phi^{s'}_{\mathrm{IDM}}(A) \\
  &\iff (\exists s' > s)\,p\mathcal{B}_{D, R_\rho(\boldsymbol{m})} \in \Phi^{s'}_{\mathrm{IDM}}(D) \\
  &\iff p\mathcal{B}_{D, R_\rho(\boldsymbol{m})} \in \mathcal{U}^s(D).
  \end{aligned}$$
  Since (RI3) is a single-polynomial equivalence holding pointwise for each $s' > s$, the existential quantifier distributes through $\iff$ directly. Thus $\mathcal{U}^s$ is representation insensitive.

- **Specificity (Theorem 11 / (SP3), p. 32):** Let $A, B \in \mathbb{F}$ with $B \subseteq A$, let $p \in \mathcal{V}(B)$, let $\boldsymbol{m} \in \mathcal{N}_A \cup \{\mathbf{0}\}$, and let $r \in \mathbb{N}_0$. With the restriction map $r_B$ and embedding $\mathrm{I}^r_{B, A} : \mathcal{V}(B) \to \mathcal{V}(A)$ defined in Equations (27)–(29) (p. 31), Theorem 21 and Theorem 11 give the middle equivalence below for every single $s' > s$:
  $$\begin{aligned}
  \mathrm{I}^r_{B, A}(p)\mathcal{B}_{A, \boldsymbol{m}} \in \mathcal{U}^s(A)
  &\iff (\exists s' > s)\,\mathrm{I}^r_{B, A}(p)\mathcal{B}_{A, \boldsymbol{m}} \in \Phi^{s'}_{\mathrm{IDM}}(A) \\
  &\iff (\exists s' > s)\,p\mathcal{B}_{B, r_B(\boldsymbol{m})} \in \Phi^{s'}_{\mathrm{IDM}}(B) \\
  &\iff p\mathcal{B}_{B, r_B(\boldsymbol{m})} \in \mathcal{U}^s(B).
  \end{aligned}$$
  Thus $\mathcal{U}^s$ is specific.

Hence $\mathcal{U}^s \in \mathbb{C}_{\mathrm{rs}}$. Since $\Phi_{\mathrm{SC}} \in \mathbb{C}_{\mathrm{rs}}$ (Theorem 20, p. 41), closure of $\mathbb{C}_{\mathrm{rs}}$ under arbitrary non-empty infima (Statement (25) p. 29, Theorem 8 p. 31, Theorem 12 p. 32) yields $\Psi^s = \inf\{\Phi_{\mathrm{SC}}, \mathcal{U}^s\} \in \mathbb{C}_{\mathrm{rs}}$.

### Step 3: Exact Lower Probability Function $\phi_{\Psi^s}(n, k) = \phi^s_{\mathrm{MC}}(n, k)$

We show $\phi_{\Psi^s}(n, k) = \phi^s_{\mathrm{MC}}(n, k)$ for all $n, k \in \mathbb{N}_0$ with $k \le n$; in particular, $\phi_{\Psi^s}(1, 1) = \frac{1}{1+s}$.

- **Case $n = k = 0$ or $0 \le k < n$:** By property L1 of Theorem 14 (p. 34) and $\Psi^s \sqsubseteq \Phi^s_{\mathrm{MC}}$ (Step 1),
  $$0 \le \phi_{\Psi^s}(n, k) \le \phi^s_{\mathrm{MC}}(n, k) = 0,$$
  so $\phi_{\Psi^s}(n, k) = 0 = \phi^s_{\mathrm{MC}}(n, k)$.

- **Case $1 \le k = n$:** Take $A := \{H, T\}$, count vector $\boldsymbol{m} := (n, 0)$, and non-trivial event $B := \{H\}$. Then $\mathrm{S}_A(\mathbb{I}_{\{H\}} \mid \boldsymbol{\theta}) = \theta_H$ (Equation (30), p. 33) and $\mathcal{B}_{A, (n, 0)}(\boldsymbol{\theta}) = \binom{n}{n, 0}\theta_H^n = \theta_H^n$ (Equation (15), p. 24). By Equations (31) and (33) (pp. 33–34),
  $$\phi_{\Psi^s}(n, n) = \sup\{\mu \in \mathbb{R} : q_{n, n, \mu} \in \Psi^s(A)\}, \qquad q_{n, n, \mu}(\theta_H, \theta_T) := (\theta_H - \mu)\theta_H^n.$$
  For every $\boldsymbol{\alpha} = (\alpha_H, \alpha_T) \in \mathbb{R}_{>0}^A$ with $\alpha_A := \alpha_H + \alpha_T$, the Dirichlet moment identity (compare Equation (58), p. 43, with rising factorials $x^{(r)} := \prod_{j=0}^{r-1}(x + j)$) gives
  $$\mathrm{Di}_A(\theta_H^r \mid \boldsymbol{\alpha}) = \frac{\alpha_H^{(r)}}{\alpha_A^{(r)}} \qquad (r \in \mathbb{N}),$$
  and hence
  $$\mathrm{Di}_A(q_{n, n, \mu} \mid \boldsymbol{\alpha}) = \frac{\alpha_H^{(n+1)}}{\alpha_A^{(n+1)}} - \mu\,\frac{\alpha_H^{(n)}}{\alpha_A^{(n)}} = \frac{\alpha_H^{(n)}}{\alpha_A^{(n)}}\!\left(\frac{\alpha_H + n}{\alpha_A + n} - \mu\right). \tag{2}$$
  1. *Lower bound ($\mu < \frac{n}{n+s}$):* Define
     $$s' := \begin{cases} s + 1 & \text{if } \mu \le 0, \\ \frac{1}{2}\!\left(s + \frac{n}{\mu} - n\right) & \text{if } 0 < \mu < \frac{n}{n+s}. \end{cases}$$
     In both cases $s' > s$ and $\mu < \frac{n}{n+s'}$ (when $0 < \mu < \frac{n}{n+s}$, $\frac{n}{\mu} - n > s$, so $s < s' < \frac{n}{\mu} - n$, giving $\mu < \frac{n}{n+s'}$). On the boundary of $\Sigma_A$, $q_{n, n, \mu}(0, 1) = 0$ and $q_{n, n, \mu}(1, 0) = 1 - \mu > \frac{s}{n+s} > 0$. Thus $S_{A, \mathbf{0}}(q_{n, n, \mu}) = \{\{H\}, \{H, T\}\}$, so $\min S_{A, \mathbf{0}}(q_{n, n, \mu}) = \{\{H\}\}$ and $q_{n, n, \mu}|_{\Sigma_{\{H\}}} = 1 - \mu \in \mathcal{V}^{++}(\{H\})$; by Proposition 18 (p. 40), $q_{n, n, \mu} \in \Phi_{\mathrm{SC}}(A)$. Moreover, for every $\boldsymbol{\alpha} \in \Delta^{s'}_A$, we have $\alpha_H > 0$ and $0 < \alpha_A < s'$, so $\frac{\alpha_H + n}{\alpha_A + n} > \frac{n}{n+s'} > \mu$, and (2) gives $\mathrm{Di}_A(q_{n, n, \mu} \mid \boldsymbol{\alpha}) > 0$. Hence $q_{n, n, \mu} \in \Phi_{\mathrm{SC}}(A) \cap \Phi^{s'}_{\mathrm{IDM}}(A) \subseteq \Psi^s(A)$.
  2. *Upper bound ($\mu \ge \frac{n}{n+s}$):* Fix any $s' > s$, let $a := \frac{s + s'}{2} \in (s, s')$, and set
     $$\alpha_H := \min\!\left(\frac{a}{2},\; \frac{n(a - s)}{2(n + s)}\right) > 0, \qquad \alpha_T := a - \alpha_H \ge \frac{a}{2} > 0.$$
     Then $\boldsymbol{\alpha} = (\alpha_H, \alpha_T) \in \mathbb{R}_{>0}^A$ and $\alpha_A = a < s'$, so $\boldsymbol{\alpha} \in \Delta^{s'}_A$. Furthermore, $\alpha_H(n + s) \le \frac{n(a - s)}{2} < n(a - s)$, which rearranges to $(\alpha_H + n)(n + s) < n(a + n)$, i.e., $\frac{\alpha_H + n}{a + n} < \frac{n}{n+s} \le \mu$. By (2), $\mathrm{Di}_A(q_{n, n, \mu} \mid \boldsymbol{\alpha}) < 0$, so $q_{n, n, \mu} \notin \Phi^{s'}_{\mathrm{IDM}}(A)$. Since $s' > s$ was arbitrary, $q_{n, n, \mu} \notin \mathcal{U}^s(A)$, hence $q_{n, n, \mu} \notin \Psi^s(A)$.

  Therefore $\phi_{\Psi^s}(n, n) = \frac{n}{n+s} = \phi^s_{\mathrm{MC}}(n, n)$ for all $n \in \mathbb{N}$. Setting $n = 1$ gives $\phi_{\Psi^s}(1, 1) = \frac{1}{1+s}$.

*(Also note that at $\mu = \frac{n}{n+s}$, $q_{n, n, n/(n+s)}$ belongs to $\Phi^s_{\mathrm{MC}}(A)$ — since $q_{n, n, n/(n+s)}(1, 0) = \frac{s}{n+s} > 0$ and $\frac{\alpha_H + n}{\alpha_A + n} > \frac{n}{n+s}$ on $\Delta^s_A$ — yet does not belong to $\Psi^s(A)$ by (2) above. Thus $q_{1, 1, 1/(1+s)}(\theta_H, \theta_T) = \bigl(\theta_H - \frac{1}{1+s}\bigr)\theta_H \in \Phi^s_{\mathrm{MC}}(A) \setminus \Psi^s(A)$ already separates the conditional desirable-gamble sets $\mathcal{D}^1_{\{H, T\}}\rfloor(1, 0)$ via Equation (21), p. 27.)*

### Step 4: Strict Inclusion $\Psi^s \sqsubsetneq \Phi^s_{\mathrm{MC}}$ (Unconditional Witness)

Take $A := \{H, T\}$ and consider the degree-$2$ polynomial
$$p_s(\theta_H, \theta_T) := 1 - \frac{4(s + 1)}{s}\,\theta_H\theta_T \in \mathcal{V}(A).$$

1. **$p_s \in \Phi_{\mathrm{SC}}(A)$:** We have $p_s(1, 0) = p_s(0, 1) = 1 > 0$. Thus $S_{A, \mathbf{0}}(p_s) = \{\{H\}, \{T\}, \{H, T\}\}$, so $\min S_{A, \mathbf{0}}(p_s) = \{\{H\}, \{T\}\}$, and both restrictions $p_s|_{\Sigma_{\{H\}}} = 1 \in \mathcal{V}^{++}(\{H\})$ and $p_s|_{\Sigma_{\{T\}}} = 1 \in \mathcal{V}^{++}(\{T\})$ are strictly positive. By Proposition 18 (p. 40), $p_s \in \Phi_{\mathrm{SC}}(A)$.

2. **$p_s \in \Phi^s_{\mathrm{IDM}}(A)$:** Using the Dirichlet expectation $\mathrm{Di}_A(\theta_H\theta_T \mid \boldsymbol{\alpha}) = \frac{\alpha_H\alpha_T}{\alpha_A(\alpha_A + 1)}$ (Section 12 running example, p. 43), the AM–GM inequality $\alpha_H\alpha_T \le \alpha_A^2 / 4$, and strict monotonicity of $x \mapsto \frac{x}{4(x + 1)} = \frac{1}{4}\!\left(1 - \frac{1}{x + 1}\right)$ on $(0, \infty)$, every $\boldsymbol{\alpha} = (\alpha_H, \alpha_T) \in \Delta^s_A$ (so $0 < \alpha_A < s$) satisfies
   $$\mathrm{Di}_A(\theta_H\theta_T \mid \boldsymbol{\alpha}) = \frac{\alpha_H\alpha_T}{\alpha_A(\alpha_A + 1)} \le \frac{\alpha_A}{4(\alpha_A + 1)} < \frac{s}{4(s + 1)}.$$
   By linearity of $\mathrm{Di}_A(\cdot \mid \boldsymbol{\alpha})$ and $\mathrm{Di}_A(1 \mid \boldsymbol{\alpha}) = 1$,
   $$\mathrm{Di}_A(p_s \mid \boldsymbol{\alpha}) = 1 - \frac{4(s + 1)}{s}\,\mathrm{Di}_A(\theta_H\theta_T \mid \boldsymbol{\alpha}) > 0 \qquad (\forall \boldsymbol{\alpha} \in \Delta^s_A).$$
   Thus $p_s \in \mathcal{H}^s_{\mathrm{IDM}, A} = \Phi^s_{\mathrm{IDM}}(A)$, and consequently $p_s \in \Phi_{\mathrm{SC}}(A) \cap \Phi^s_{\mathrm{IDM}}(A) = \Phi^s_{\mathrm{MC}}(A)$.

3. **$p_s \notin \Psi^s(A)$:** Fix any $s' > s$, let $a := \frac{s + s'}{2} \in (s, s')$, and put $\boldsymbol{\alpha} := (a/2, a/2) \in \mathbb{R}_{>0}^A$. Then $\alpha_A = a < s'$, so $\boldsymbol{\alpha} \in \Delta^{s'}_A$, and
   $$\mathrm{Di}_A(p_s \mid \boldsymbol{\alpha}) = 1 - \frac{4(s + 1)}{s} \cdot \frac{(a/2)(a/2)}{a(a + 1)} = 1 - \frac{a(s + 1)}{s(a + 1)} = \frac{s - a}{s(a + 1)} < 0.$$
   Hence $p_s \notin \Phi^{s'}_{\mathrm{IDM}}(A)$ for every $s' > s$, so $p_s \notin \mathcal{U}^s(A)$, and therefore $p_s \notin \Psi^s(A)$.

Combining Steps 1–4 gives $\Psi^s \in \mathbb{C}_{\mathrm{rs}}$, $\phi_{\Psi^s}(1, 1) = \frac{1}{1+s}$, and $\Psi^s \sqsubsetneq \Phi^s_{\mathrm{MC}}$, refuting the conjecture on p. 50 for every real $s > 0$.

Furthermore, the separation lifts directly to an **unconditional** desirable gamble on two observations $(X_1, X_2)$: denoting by $\widehat{HT} := \{(H, T), (T, H)\} \subseteq A^2$ the event of observing one head and one tail, we have $\mathrm{Mn}^2_A(\mathbb{I}_{\widehat{HT}} \mid \boldsymbol{\theta}) = 2\theta_H\theta_T$ (Equation (13), p. 23; p. 43), so the gamble $f_s := \frac{s}{2(s + 1)} - \mathbb{I}_{\widehat{HT}} \in \mathcal{L}(A^2)$ satisfies
$$\mathrm{Mn}^2_A(f_s) = \frac{s}{2(s + 1)} - 2\theta_H\theta_T = \frac{s}{2(s + 1)}\,p_s.$$
Because $\frac{s}{2(s + 1)} > 0$, coherence property (B3) and Equation (21) (p. 27, with $\check{\boldsymbol{m}} = \mathbf{0}$) yield $f_s \in \mathcal{D}^2_{\Phi^s_{\mathrm{MC}}, A} \setminus \mathcal{D}^2_{\Psi^s, A}$.

*(Remark on the closed-simplex variant.)* One cannot instead replace $\Delta^s_A$ by $\mathcal{K}^s_A := \{\boldsymbol{\alpha} \in \mathbb{R}_{>0}^A : \alpha_A \le s\}$ to satisfy (SP3): for $B = \{H, T\} \subsetneq A = \{H, T, U\}$ and $r = 0$, every $\boldsymbol{\alpha} \in \mathcal{K}^s_A$ has $\alpha_B = \alpha_A - \alpha_U < s$, giving
$$\mathrm{Di}_A(\mathrm{I}^0_{B, A}(p_s) \mid \boldsymbol{\alpha}) = \frac{\alpha_B(\alpha_B + 1) - \frac{4(s + 1)}{s}\alpha_H\alpha_T}{\alpha_A(\alpha_A + 1)} \ge \frac{\alpha_B(s - \alpha_B)}{s\alpha_A(\alpha_A + 1)} > 0,$$
whereas at $\boldsymbol{\alpha} = (s/2, s/2) \in \mathcal{K}^s_B$ we have $\mathrm{Di}_B(p_s \mid \boldsymbol{\alpha}) = 0$, violating (SP3) (Theorem 11). By contrast, $\mathcal{U}^s = \bigcup_{s' > s} \Phi^{s'}_{\mathrm{IDM}}$ satisfies (RI3) and (SP3) identically.

---

## 3. Scope, Limitations, and Methodological Notes

- **What is disproved:** The exact $\sqsubseteq$-minimality conjecture for $\Phi^s_{\mathrm{MC}}$ in *JAIR* **52**, Section 15 (PDF p. 50), for every real $s > 0$, including strict separation on both the unconditional gamble set $\mathcal{D}^2_{\{H, T\}}$ (via $f_s$) and the conditional gamble set $\mathcal{D}^1_{\{H, T\}}\rfloor(1, 0)$ (via $q_{1, 1, 1/(1+s)}$). This uses the paper's own Haldane-style union construction (Section 14, p. 46) and preserves the paper's distinction between coherent sets of polynomials/desirable gambles and their induced lower previsions (cf. Section 5, p. 27; Section 12, p. 44; Section 13, p. 46).
- **What remains open:** The systems $\Psi^s$ and $\Phi^s_{\mathrm{MC}}$ induce the **exact same** lower previsions $\underline{H}_A(p)$ and $\underline{P}^{\hat{n}}_A(f \mid \check{\boldsymbol{m}})$ (and the same lower probability function $\phi(n, k)$). Whether $\Phi^s_{\mathrm{MC}}$ is minimal in the weaker sense of having the smallest predictive lower previsions $\underline{H}$ / $\underline{P}^{\hat{n}}(\cdot \mid \check{\boldsymbol{m}})$ among all systems in $\mathbb{C}_{\mathrm{rs}}$ with $\phi(1, 1) = \frac{1}{1+s}$ remains **open**.
- **Proof that $\Psi^s$ and $\Phi^s_{\mathrm{MC}}$ share all lower previsions:** Fix any $A \in \mathbb{F}$, any $\check{\boldsymbol{m}} \in \mathcal{N}_A \cup \{\mathbf{0}\}$, and any $p \in \mathcal{V}(A)$. Since $\Psi^s \sqsubseteq \Phi^s_{\mathrm{MC}}$, we have $\Psi^s_A(p \mid \check{\boldsymbol{m}}) \le \Phi^s_{\mathrm{MC}, A}(p \mid \check{\boldsymbol{m}})$. Conversely, suppose $(p - \mu)\mathcal{B}_{A, \check{\boldsymbol{m}}} \in \Phi^s_{\mathrm{MC}}(A)$ and let $\varepsilon > 0$. By (B2)–(B3) and Proposition 18 (since $\varepsilon \mathcal{B}_{A, \check{\boldsymbol{m}}} \in \Phi_{\mathrm{SC}}(A)$: its minimal supports in $S_{A, \mathbf{0}}$ are $\{A[\check{\boldsymbol{m}}]\}$ when $\check{\boldsymbol{m}} \neq \mathbf{0}$ and $\{\{x\} : x \in A\}$ when $\check{\boldsymbol{m}} = \mathbf{0}$, on each of which $\varepsilon \mathcal{B}_{A, \check{\boldsymbol{m}}}$ is strictly positive on the relative interior), we have $(p - \mu + \varepsilon)\mathcal{B}_{A, \check{\boldsymbol{m}}} \in \Phi_{\mathrm{SC}}(A)$. By Equation (54) (p. 42), membership $(p - \mu)\mathcal{B}_{A, \check{\boldsymbol{m}}} \in \Phi^s_{\mathrm{IDM}}(A)$ implies $\mathrm{Di}_A(p - \mu \mid \check{\boldsymbol{m}} + \boldsymbol{\alpha}) > 0$, and hence $\mathrm{Di}_A(p - \mu + \varepsilon \mid \check{\boldsymbol{m}} + \boldsymbol{\alpha}) > \varepsilon$, for all $\boldsymbol{\alpha} \in \Delta^s_A$. On the compact set
  $$K := \begin{cases} \{\boldsymbol{\alpha} \in \mathbb{R}_{\ge 0}^A : s/2 \le \alpha_A \le s + 1\} & \text{if } \check{\boldsymbol{m}} = \mathbf{0}, \\ \{\boldsymbol{\alpha} \in \mathbb{R}_{\ge 0}^A : \alpha_A \le s + 1\} & \text{if } \check{\boldsymbol{m}} \neq \mathbf{0}, \end{cases}$$
  every denominator $(\check{m}_A + \alpha_A)^{(k)}$ is bounded away from $0$, so the rational function $\boldsymbol{\alpha} \mapsto \mathrm{Di}_A(p \mid \check{\boldsymbol{m}} + \boldsymbol{\alpha})$ is uniformly continuous on $K$. Choose $\delta \in (0, \min(1, s/2))$ small enough that $|\mathrm{Di}_A(p \mid \check{\boldsymbol{m}} + \boldsymbol{\alpha}) - \mathrm{Di}_A(p \mid \check{\boldsymbol{m}} + \boldsymbol{\alpha}')| < \varepsilon/2$ whenever $\boldsymbol{\alpha}, \boldsymbol{\alpha}' \in K$ satisfy $\|\boldsymbol{\alpha} - \boldsymbol{\alpha}'\|_1 < 2\delta$. For every $\boldsymbol{\alpha} \in \Delta^{s+\delta}_A \setminus \Delta^s_A$ (so $s \le \alpha_A < s + \delta$), the radially scaled point $\boldsymbol{\alpha}' := \frac{s - \delta/2}{\alpha_A}\boldsymbol{\alpha}$ lies in $\Delta^s_A \cap K$ and satisfies $\|\boldsymbol{\alpha} - \boldsymbol{\alpha}'\|_1 = \alpha_A - s + \delta/2 < \frac{3}{2}\delta < 2\delta$, whence $\mathrm{Di}_A(p - \mu + \varepsilon \mid \check{\boldsymbol{m}} + \boldsymbol{\alpha}) > \varepsilon/2 > 0$. Thus $(p - \mu + \varepsilon)\mathcal{B}_{A, \check{\boldsymbol{m}}} \in \Phi^{s+\delta}_{\mathrm{IDM}}(A) \subseteq \mathcal{U}^s(A)$, putting $(p - \mu + \varepsilon)\mathcal{B}_{A, \check{\boldsymbol{m}}} \in \Psi^s(A)$. Letting $\varepsilon \to 0^+$ yields $\Psi^s_A(p \mid \check{\boldsymbol{m}}) = \Phi^s_{\mathrm{MC}, A}(p \mid \check{\boldsymbol{m}})$ (and hence the same $\underline{P}^{\hat{n}}_A(f \mid \check{\boldsymbol{m}})$ by Equation (23), p. 27, and the same $\underline{H}_A(p)$ at $\check{\boldsymbol{m}} = \mathbf{0}$).
- **Verification status:** A companion pure-integer script [verify.py](verify.py) (SHA-256 prefix `2954ee4a`, `4786` AST nodes) independently checks exact rational Dirichlet identities and separation inequalities across finite test parameters. This proof has not been formalized in a proof assistant (such as Lean 4) and has not undergone external peer review. Background historical references cited in the paper on p. 49 (Bernard, 2007; De Cooman et al., 2009a) were not re-read in full here; every theorem, proposition, equation, and definition invoked in Sections 1–2 was checked directly against the compiled published VoR PDF of `doi:10.1613/jair.4490`.
