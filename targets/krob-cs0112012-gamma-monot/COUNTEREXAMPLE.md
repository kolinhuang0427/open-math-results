# Disproof of the $\gamma_{\mathbb{M}}$ Monotonicity Conjecture (`arXiv:cs/0112012v2`)

## Claim Disproved

In *Computing the average parallelism in trace monoids* (Krob, Mairesse, and Michos, `arXiv:cs/0112012v2`, `average.tex:1121–1131`; extended version of *STACS 2002*, journal version *Discrete Math.* 273(1–3):131–162, 2003), the authors conjecture that for any two dependence graphs $(\Sigma, D_1)$ and $(\Sigma, D_2)$ on the same alphabet $\Sigma$ with $D_1 \subset D_2$,
$$
\gamma_{\mathbb{M}}(\Sigma, D_1)^{-1} \le \gamma_{\mathbb{M}}(\Sigma, D_2)^{-1}
\qquad \text{(equivalently, } \gamma_{\mathbb{M}}(\Sigma, D_1) \ge \gamma_{\mathbb{M}}(\Sigma, D_2)\text{)},
$$
where
$$
\gamma_{\mathbb{M}}(\Sigma, D)
= \lim_{m \to \infty} \frac{\sum_{t \in {}_m\mathbb{M}} |t|}{m \cdot |{}_m\mathbb{M}|}
$$
is the asymptotic average length of a uniformly random trace of Cartier–Foata height $m$ in the trace monoid $\mathbb{M}(\Sigma, D)$ (`average.tex:817–825`).

We **disprove** this conjecture with explicit **connected** reflexive symmetric dependence graphs $(\Sigma, D_1) \subsetneq (\Sigma, D_2)$ on $|\Sigma| = r + 3$ letters (differing by a single undirected edge), certified for $r \in \{5, 6, 7, 8, 10, 20\}$ (whereas $r = 4$ satisfies $\gamma_1 > \gamma_2$).

- **Primary witness ($r = 6$, $|\Sigma| = 9$):**
  $$\gamma_{\mathbb{M}}(\Sigma, D_1) < \frac{177}{100} < \gamma_{\mathbb{M}}(\Sigma, D_2), \qquad \gamma_{\mathbb{M}}(\Sigma, D_1)^{-1} > \frac{100}{177} > \gamma_{\mathbb{M}}(\Sigma, D_2)^{-1},$$
  with $\gamma_{\mathbb{M}}(\Sigma, D_1)^{-1} - \gamma_{\mathbb{M}}(\Sigma, D_2)^{-1} > 0.00426$.
- **Minimal witness in the family ($r = 5$, $|\Sigma| = 8$):**
  $$\gamma_{\mathbb{M}}(\Sigma, D_1) < \frac{1091}{625} < \gamma_{\mathbb{M}}(\Sigma, D_2), \qquad \gamma_{\mathbb{M}}(\Sigma, D_1)^{-1} > \frac{625}{1091} > \gamma_{\mathbb{M}}(\Sigma, D_2)^{-1},$$
  with $\gamma_{\mathbb{M}}(\Sigma, D_1)^{-1} - \gamma_{\mathbb{M}}(\Sigma, D_2)^{-1} > 0.000066$.

*(Intuition: adding the single dependence edge $\{a,b\}$ destroys the size-$3$ cliques $\{x_i, a, b\}$ and $\{a,b\}$, but turns the $2r$ size-$2$ cliques $\{x_i, a\}, \{x_i, b\}$ into a single strongly coupled block in which every clique transitions to all $2r$ others instead of only $r$. Thus the Perron root jumps from $r + o(r)$ to $2r + 2 + o(1)$, concentrating typical height-$m$ traces almost entirely on size-$2$ cliques so $\gamma_{\mathbb{M}}(D_2) \to 2$ while $\gamma_{\mathbb{M}}(D_1)$ lags strictly below $2$.)*

---

## 1. Construction

Fix an integer $r \ge 5$ and let the alphabet be
$$
\Sigma = \{x_0, \dots, x_{r-1}, u, a, b\}, \qquad |\Sigma| = r + 3.
$$
Define two reflexive, symmetric dependence relations $D_1, D_2 \subseteq \Sigma \times \Sigma$:
- **$D_1$:** contains all self-loops $(z, z)$ ($z \in \Sigma$), all pairs $(x_i, x_j)$ ($0 \le i, j < r$) forming a clique $K_r$, and all pairs $(u, z), (z, u)$ for $z \in \Sigma \setminus \{u\}$. Here $a$ and $b$ are independent (commute with each other and with every $x_i$).
- **$D_2 = D_1 \cup \{(a, b), (b, a)\}$:** obtained from $D_1$ by adding the single dependence between $a$ and $b$.

Clearly $D_1 \subsetneq D_2$, and both $(\Sigma, D_1)$ and $(\Sigma, D_2)$ are connected (since $u$ is adjacent to every other vertex). The independence relation is $I_k = (\Sigma \times \Sigma) \setminus D_k$.

---

## 2. Spectral Formula for $\gamma_{\mathbb{M}}$ and Doubly Equitable Lift

**Lemma 1 (Perron–Frobenius formula for $\gamma_{\mathbb{M}}$).**
Let $(\Sigma, D)$ be a connected dependence graph, let $\mathfrak{C}$ be the set of non-empty cliques of $(\Sigma, I)$ (non-empty independent sets of loopless $D$), let $A \in \{0,1\}^{\mathfrak{C} \times \mathfrak{C}}$ be the adjacency matrix of the graph of cliques $\Gamma(\Sigma, D)$ ($A_{c,c'} = 1$ iff for every $b \in \operatorname{alph}(c')$ there exists $a \in \operatorname{alph}(c)$ with $(a, b) \in D$; `average.tex:202–204, 235–237`), and let $S = \operatorname{diag}(|c|)_{c \in \mathfrak{C}}$. Then $A$ is primitive, and if $\lambda > 0$ admits strictly positive vectors $\hat{\mathbf{v}}, \hat{\mathbf{u}} \in \mathbb{R}_{>0}^{\mathfrak{C}}$ with $A\hat{\mathbf{v}} = \lambda \hat{\mathbf{v}}$ and $\hat{\mathbf{u}}^T A = \lambda \hat{\mathbf{u}}^T$, then $\lambda = \rho(A)$ is the unique Perron root of $A$ and
$$
\gamma_{\mathbb{M}}(\Sigma, D) = \frac{\hat{\mathbf{u}}^T S \hat{\mathbf{v}}}{\hat{\mathbf{u}}^T \hat{\mathbf{v}}}.
$$

*Proof.* By Lemma~\ref{le-stco} (`average.tex:258–262`), connectivity of $(\Sigma, D)$ implies $\Gamma$ is strongly connected, so $A$ is irreducible. Because $(u, u) \in D$, the singleton clique $\{u\}$ has a self-loop $A_{\{u\},\{u\}} = 1$, so $A$ is aperiodic and hence primitive. By the Perron–Frobenius theorem, an irreducible nonnegative matrix has a unique eigenvalue $\lambda = \rho(A) > 0$ possessing a strictly positive right eigenvector; $\lambda$ is simple and strictly exceeds every other eigenvalue in modulus. Normalize $\hat{\mathbf{u}}, \hat{\mathbf{v}}$ so that $\hat{\mathbf{u}}^T \hat{\mathbf{v}} = 1$. Writing the spectral decomposition of $A$ yields
$$
A^k = \lambda^k(\hat{\mathbf{v}}\hat{\mathbf{u}}^T + E_k), \qquad \|E_k\| \le C \eta^k
$$
for constants $C > 0$ and $0 \le \eta < 1$. By uniqueness of the Cartier–Foata decomposition (`average.tex:205–210`), traces of height $m \ge 1$ correspond bijectively to walks $(c_1, \dots, c_m)$ of $m$ vertices in $\Gamma$, of length $\sum_{t=1}^m |c_t|$. Thus
$$
|{}_m\mathbb{M}| = \mathbf{1}^T A^{m-1} \mathbf{1}
= \lambda^{m-1}\bigl((\mathbf{1}^T \hat{\mathbf{v}})(\hat{\mathbf{u}}^T \mathbf{1}) + O(\eta^{m-1})\bigr),
$$
and
$$
\sum_{t \in {}_m\mathbb{M}} |t|
= \sum_{k=0}^{m-1} \mathbf{1}^T A^k S A^{m-1-k} \mathbf{1}
= \lambda^{m-1} \sum_{k=0}^{m-1} \mathbf{1}^T (\hat{\mathbf{v}}\hat{\mathbf{u}}^T + E_k) S (\hat{\mathbf{v}}\hat{\mathbf{u}}^T + E_{m-1-k}) \mathbf{1}.
$$
The product of main terms sums to $m \lambda^{m-1} (\mathbf{1}^T \hat{\mathbf{v}})(\hat{\mathbf{u}}^T S \hat{\mathbf{v}})(\hat{\mathbf{u}}^T \mathbf{1})$, while the error terms satisfy $\sum_{k=0}^{m-1} (\eta^k + \eta^{m-1-k} + \eta^{m-1}) \le \frac{2}{1-\eta} + m\eta^{m-1} = O(1)$. Since $\mathbf{1}^T \hat{\mathbf{v}} > 0$ and $\hat{\mathbf{u}}^T \mathbf{1} > 0$, dividing by $m|{}_m\mathbb{M}|$ and taking $m \to \infty$ gives $\gamma_{\mathbb{M}}(\Sigma, D) = \hat{\mathbf{u}}^T S \hat{\mathbf{v}} = (\hat{\mathbf{u}}^T S \hat{\mathbf{v}})/(\hat{\mathbf{u}}^T \hat{\mathbf{v}})$. $\square$

*(Remark: this also agrees directly with the authors' generating-function formula `average.tex:841`, because $H(x) = 1 + x\mathbf{1}^T(I - xA)^{-1}\mathbf{1}$ and $\tilde{G}(x) = x\mathbf{1}^T(I - xA)^{-1} S (I - xA)^{-1}\mathbf{1}$ have a simple dominant pole at $\rho_H = 1/\lambda$ with residue $\frac{1}{\lambda}\hat{\mathbf{v}}\hat{\mathbf{u}}^T$ for $(I - xA)^{-1}$.)*

**Lemma 2 (Automorphism-orbit reduction).**
Let $G$ be a subgroup of $\operatorname{Aut}(\Sigma, D)$ and let $\pi = \{\mathfrak{C}_0, \dots, \mathfrak{C}_{q-1}\}$ be the partition of $\mathfrak{C}$ into $G$-orbits (`average.tex:381–394`), with orbit sizes $m_i = |\mathfrak{C}_i|$, common clique lengths $s_i = |c|$ ($c \in \mathfrak{C}_i$), and coloration matrix $Q_{ij} = |\{c' \in \mathfrak{C}_j : A_{c,c'} = 1\}|$ (independent of $c \in \mathfrak{C}_i$). If $\lambda > 0$ admits strictly positive vectors $\mathbf{v}, \mathbf{u} \in \mathbb{R}_{>0}^q$ with $Q\mathbf{v} = \lambda \mathbf{v}$ and $\mathbf{u}^T Q = \lambda \mathbf{u}^T$, then
$$
\gamma_{\mathbb{M}}(\Sigma, D) = \frac{\sum_{i=0}^{q-1} u_i v_i s_i}{\sum_{i=0}^{q-1} u_i v_i}.
$$

*Proof.* Set $\hat{v}_c = v_i$ and $\hat{u}_c = u_i / m_i$ for $c \in \mathfrak{C}_i$; both vectors are strictly positive. For any $c \in \mathfrak{C}_i$, $(A\hat{\mathbf{v}})_c = \sum_j Q_{ij} v_j = \lambda v_i = \lambda \hat{v}_c$. Since $G$ acts transitively on $\mathfrak{C}_j$ by digraph automorphisms of $\Gamma$, every $c' \in \mathfrak{C}_j$ has the same number $Q^-_{ij}$ of in-neighbors in $\mathfrak{C}_i$; double counting arcs between $\mathfrak{C}_i$ and $\mathfrak{C}_j$ gives $m_i Q_{ij} = m_j Q^-_{ij}$, so $Q^-_{ij} = \frac{m_i}{m_j} Q_{ij}$. Therefore, for every $c' \in \mathfrak{C}_j$,
$$
(\hat{\mathbf{u}}^T A)_{c'} = \sum_{i=0}^{q-1} \frac{u_i}{m_i} \cdot \frac{m_i}{m_j} Q_{ij} = \frac{1}{m_j}(\mathbf{u}^T Q)_j = \lambda \frac{u_j}{m_j} = \lambda \hat{u}_{c'}.
$$
Finally, $\hat{\mathbf{u}}^T \hat{\mathbf{v}} = \sum_i m_i (u_i/m_i) v_i = \sum_i u_i v_i$ and $\hat{\mathbf{u}}^T S \hat{\mathbf{v}} = \sum_i m_i (u_i/m_i) s_i v_i = \sum_i u_i v_i s_i$. Apply Lemma 1. $\square$

---

## 3. Exact Orbit Matrices and Closed-Form Eigenvectors

The group $G = \mathfrak{S}_r \times \mathfrak{S}_2$ (permuting $\{x_0, \dots, x_{r-1}\}$ and swapping $\{a, b\}$) is an automorphism group of both $(\Sigma, D_1)$ and $(\Sigma, D_2)$.

### Case 1: $(\Sigma, D_1)$

A non-empty independent set of loopless $D_1$ contains at most one $x_i$, cannot combine $u$ with any other vertex, and may contain any subset of $\{a, b\}$. There are $6$ orbits ($|\mathfrak{C}| = 4r + 4$):

| Index | Orbit | Representative | $m_i$ | $s_i$ | Covered vertices $\bigcup_{z \in c} D_1[z]$ |
|---:|---|---|---:|---:|---|
| 0 | $U$ | $\{u\}$ | $1$ | $1$ | $\Sigma$ |
| 1 | $K$ | $\{x_0\}$ | $r$ | $1$ | $K_r \cup \{u\}$ |
| 2 | $KA$ | $\{x_0, a\}$ | $2r$ | $2$ | $K_r \cup \{u, a\}$ |
| 3 | $KAB$ | $\{x_0, a, b\}$ | $r$ | $3$ | $\Sigma$ |
| 4 | $A$ | $\{a\}$ | $2$ | $1$ | $\{u, a\}$ |
| 5 | $AB$ | $\{a, b\}$ | $1$ | $2$ | $\{u, a, b\}$ |

Counting CF-admissible successors (subsets of the covered set) gives the coloration matrix:
$$
Q_1 = \begin{pmatrix}
1 & r & 2r & r & 2 & 1 \\
1 & r & 0 & 0 & 0 & 0 \\
1 & r & r & 0 & 1 & 0 \\
1 & r & 2r & r & 2 & 1 \\
1 & 0 & 0 & 0 & 1 & 0 \\
1 & 0 & 0 & 0 & 2 & 1
\end{pmatrix}.
$$
For any $\lambda > r$, define the strictly positive functions:
$$
\begin{aligned}
v_U &= 1, & v_K &= \frac{1}{\lambda - r}, & v_A &= \frac{1}{\lambda - 1}, \\
v_{AB} &= \frac{1 + 2v_A}{\lambda - 1}, & v_{KA} &= \frac{1 + rv_K + v_A}{\lambda - r}, & v_{KAB} &= 1,
\end{aligned}
$$
and
$$
\begin{aligned}
u_{KAB} &= \frac{r}{\lambda}, & u_U &= 1 - \frac{r}{\lambda}, & u_{KA} &= \frac{2r}{\lambda - r}, \\
u_K &= \frac{r(1 + u_{KA})}{\lambda - r}, & u_{AB} &= \frac{1}{\lambda - 1}, & u_A &= \frac{2 + u_{KA} + 2u_{AB}}{\lambda - 1}.
\end{aligned}
$$
Let
$$
f_1(\lambda) = 1 + r v_K + 2r v_{KA} + r + 2v_A + v_{AB}.
$$
Direct row/column substitution shows:
- $(Q_1 \mathbf{v})_i = \lambda v_i$ for $i \in \{1, 2, 4, 5\}$, and $(Q_1 \mathbf{v})_i = f_1(\lambda)$ for $i \in \{0, 3\}$.
- $(\mathbf{u}^T Q_1)_j = \lambda u_j$ for $j \in \{1, 2, 3, 4, 5\}$, and for $j = 0$:
  $$
  \begin{aligned}
  (\mathbf{u}^T Q_1)_0
  &= u_U + u_{KAB} + u_K + u_{KA} + u_A + u_{AB} \\
  &= 1 + \frac{r}{\lambda-r}\Bigl(1 + \frac{2r}{\lambda-r}\Bigr) + \frac{2r}{\lambda-r} + \frac{1}{\lambda-1}\Bigl(2 + \frac{2r}{\lambda-r} + \frac{2}{\lambda-1}\Bigr) + \frac{1}{\lambda-1} \\
  &= 1 + r + \frac{r}{\lambda-r} + \frac{2r}{\lambda-r}\Bigl(1 + \frac{r}{\lambda-r} + \frac{1}{\lambda-1}\Bigr) + \frac{2}{\lambda-1} + \frac{1}{\lambda-1}\Bigl(1 + \frac{2}{\lambda-1}\Bigr) - r \\
  &= f_1(\lambda) - r = f_1(\lambda) - \lambda u_{KAB},
  \end{aligned}
  $$
  so $(\mathbf{u}^T Q_1)_0 - \lambda u_U = f_1(\lambda) - \lambda(u_{KAB} + u_U) = f_1(\lambda) - \lambda$.

Hence whenever $\lambda_1 > r$ satisfies $\lambda_1 = f_1(\lambda_1)$, both $Q_1 \mathbf{v}(\lambda_1) = \lambda_1 \mathbf{v}(\lambda_1)$ and $\mathbf{u}(\lambda_1)^T Q_1 = \lambda_1 \mathbf{u}(\lambda_1)^T$ hold with $\mathbf{u}(\lambda_1), \mathbf{v}(\lambda_1) \in \mathbb{R}_{>0}^6$. Since $f_1(\lambda)$ is strictly decreasing on $(r, \infty)$ with $\lim_{\lambda \to r^+} f_1(\lambda) = +\infty$ and $\lim_{\lambda \to \infty} f_1(\lambda) = r + 1$, the equation $g_1(\lambda) := \lambda - f_1(\lambda) = 0$ has a unique solution $\lambda_1 \in (r, \infty)$. Moreover, on $(r, \infty)$, $w_0(\lambda) = u_U(\lambda)v_U(\lambda) = 1 - r/\lambda$ is strictly increasing while $w_i(\lambda) = u_i(\lambda)v_i(\lambda)$ is strictly decreasing for all $i \in \{1, \dots, 5\}$. Thus for any certified bracket $\lambda_1 \in [\ell_1, h_1]$ with $\ell_1 > r$:
$$
\gamma_{\mathbb{M}}(\Sigma, D_1)
= \frac{\sum_{i=0}^5 s_i w_i(\lambda_1)}{\sum_{i=0}^5 w_i(\lambda_1)}
\le \frac{\sum_{i=0}^5 s_i w_i^+}{\sum_{i=0}^5 w_i^-},
$$
where $w_0^- = w_0(\ell_1)$, $w_0^+ = w_0(h_1)$, and $w_i^- = w_i(h_1)$, $w_i^+ = w_i(\ell_1)$ for $i = 1, \dots, 5$.

### Case 2: $(\Sigma, D_2)$

Adding $\{a, b\}$ eliminates orbits $KAB$ and $AB$, leaving $4$ orbits ($|\mathfrak{C}| = 3r + 3$):

| Index | Orbit | Representative | $m_i$ | $s_i$ | Covered vertices $\bigcup_{z \in c} D_2[z]$ |
|---:|---|---|---:|---:|---|
| 0 | $U$ | $\{u\}$ | $1$ | $1$ | $\Sigma$ |
| 1 | $K$ | $\{x_0\}$ | $r$ | $1$ | $K_r \cup \{u\}$ |
| 2 | $KA$ | $\{x_0, a\}$ | $2r$ | $2$ | $\Sigma$ |
| 3 | $A$ | $\{a\}$ | $2$ | $1$ | $\{u, a, b\}$ |

The coloration matrix is:
$$
Q_2 = \begin{pmatrix}
1 & r & 2r & 2 \\
1 & r & 0 & 0 \\
1 & r & 2r & 2 \\
1 & 0 & 0 & 2
\end{pmatrix}.
$$
For any $\lambda > 2r$, define the strictly positive vectors:
$$
\mathbf{v}(\lambda) = \Bigl(1,\; \frac{1}{\lambda - r},\; 1,\; \frac{1}{\lambda - 2}\Bigr)^T,
\qquad
\mathbf{u}(\lambda) = \Bigl(1 - \frac{2r}{\lambda},\; \frac{r}{\lambda - r},\; \frac{2r}{\lambda},\; \frac{2}{\lambda - 2}\Bigr)^T,
$$
and set
$$
f_2(\lambda) = 1 + 2r + \frac{r}{\lambda - r} + \frac{2}{\lambda - 2}.
$$
Direct row/column substitution shows:
- $(Q_2 \mathbf{v})_1 = 1 + \frac{r}{\lambda-r} = \lambda v_1$, $(Q_2 \mathbf{v})_3 = 1 + \frac{2}{\lambda-2} = \lambda v_3$, and $(Q_2 \mathbf{v})_0 = (Q_2 \mathbf{v})_2 = f_2(\lambda)$.
- $(\mathbf{u}^T Q_2)_1 = r(1 + \frac{r}{\lambda-r}) = \lambda u_1$, $(\mathbf{u}^T Q_2)_2 = 2r(1) = \lambda u_2$, $(\mathbf{u}^T Q_2)_3 = 2(1 + \frac{2}{\lambda-2}) = \lambda u_3$, and $(\mathbf{u}^T Q_2)_0 = 1 + \frac{r}{\lambda-r} + \frac{2}{\lambda-2} = f_2(\lambda) - 2r = \lambda u_0 + (f_2(\lambda) - \lambda)$.

Hence at the unique root $\lambda_2 \in (2r, \infty)$ of $g_2(\lambda) := \lambda - f_2(\lambda) = 0$ (which exists since $f_2$ is strictly decreasing on $(2r, \infty)$ and $f_2(2r) = 2r + 2 + \frac{2}{2r-2} > 2r$ for $r \ge 2$), $\lambda_2$ is the Perron root of $Q_2$, and Lemma 2 yields the exact formula
$$
\gamma_{\mathbb{M}}(\Sigma, D_2)
= \frac{\sum_{i=0}^3 s_i u_i(\lambda_2) v_i(\lambda_2)}{\sum_{i=0}^3 u_i(\lambda_2) v_i(\lambda_2)}
= 1 + \frac{\frac{2r}{\lambda_2}}{1 + \frac{r}{(\lambda_2 - r)^2} + \frac{2}{(\lambda_2 - 2)^2}}.
$$
Since both the numerator and denominator are positive and strictly decreasing on $(2r, \infty)$, bounding the numerator below at $h_2$ and the denominator above at $\ell_2$ yields, for any certified bracket $\lambda_2 \in [\ell_2, h_2]$ with $\ell_2 > 2r$,
$$
\gamma_{\mathbb{M}}(\Sigma, D_2)
\ge 1 + \frac{\frac{2r}{h_2}}{1 + \frac{r}{(\ell_2 - r)^2} + \frac{2}{(\ell_2 - 2)^2}}.
$$

---

## 4. Exact Certified Values (Zero-Float Verification)

Running `.venv/bin/python -B -W error -u targets/krob-cs0112012-gamma-monot/verify.py` certifies using pure `fractions.Fraction` arithmetic (no floats anywhere):

| $r$ | $|\Sigma|$ | $p_1(\lambda) = \det(\lambda I - Q_1)$ | $\lambda_1$ | $\gamma_{\mathbb{M}}(D_1)$ | $p_2(\lambda) = \det(\lambda I - Q_2)$ | $\lambda_2$ | $\gamma_{\mathbb{M}}(D_2)$ | Certified separation |
|---:|---:|---|---|---|---|---|---|---|
| **6** | **9** | $\lambda(\lambda^5 - 21\lambda^4 + 138\lambda^3 - 414\lambda^2 + 498\lambda - 252)$ | $(12.215375050, 12.215375051)$ | $(1.763286038, 1.763286039)$ | $\lambda(\lambda^3 - 21\lambda^2 + 108\lambda - 132)$ | $(13.924831179, 13.924831180)$ | $(1.776648110, 1.776648111)$ | $\gamma_1 < \frac{177}{100} < \gamma_2$ ($\gamma_1^{-1} - \gamma_2^{-1} > 0.004265$) |
| 5 | 8 | $\lambda(\lambda^5 - 18\lambda^4 + 100\lambda^3 - 260\lambda^2 + 295\lambda - 150)$ | $(10.691347497, 10.691347498)$ | $(1.745536360, 1.745536361)$ | $\lambda(\lambda^3 - 18\lambda^2 + 80\lambda - 90)$ | $(11.923695519, 11.923695520)$ | $(1.745738833, 1.745738834)$ | $\gamma_1 < \frac{1091}{625} < \gamma_2$ ($\gamma_1^{-1} - \gamma_2^{-1} > 0.000066$) |

`verify.py` additionally checks:
1. **Suite 1:** Brute-force enumeration of all cliques and CF-admissible arcs for $r \in \{2, 3, 5, 6\}$ (`|C| = 28` and `21` for $r = 6$, `24` and `18` for $r = 5$), confirming $D_1 \subsetneq D_2$, connectivity, primitivity, and exact equitability of $Q_1, Q_2$.
2. **Suite 2:** For $r = 2$, exact match between $Q_k$ matrix powers, DFS over Cartier–Foata sequences ($h = 1..4$), and brute-force commutation-class canonicalization of all words of lengths $1..4$.
3. **Suite 3:** Exact equality of $\det(\lambda I - Q_k)$ with the closed-form rational expressions, exact check at $\lambda = 2r + 1$ of both the quotient eigenvector identities (derived symbolically in §3) and their full lifts onto the $28 \times 28$ / $21 \times 21$ (and $24 \times 24$ / $18 \times 18$) clique adjacency matrices, strict positivity of $\mathbf{u}, \mathbf{v}$ on $[\ell_k, h_k]$, and certified `Fraction` interval separation.
4. **Suite 4:** Cross-check against the authors' $P_3$ example (`average.tex:1146`, inside a `%`-commented table in `v2`: $\gamma_{\mathbb{M}}(P_3)^{-1} = 9/11$), exact adjugate/residue verification of `eq-complex0` on $P_3$, and certified violation gaps for $r = 7, 8, 10, 20$.

*(Note: an independent finite-height exact integer check for $r = 6$ already shows the reversal by height $h = 120$: $E_{120}[l]/120 \approx 1.7667$ for $D_1$ vs. $1.7737$ for $D_2$.)*

This completely refutes the conjecture of Krob, Mairesse, and Michos (`arXiv:cs/0112012v2`, `average.tex:1129–1131`).
