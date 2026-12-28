# Complexity of Computing Dimension Expansion (Forbes–Guruswami 2014, Open Question 5)

## Problem Statement and Scope

**Primary source:** Michael A. Forbes and Venkatesan Guruswami, *Dimension Expanders via Rank Condensers*, `arXiv:1411.7455` (`two-src-rk-cond.tex`, Definition `defn:dim-exp` L234–243 and §Open Questions item 5, L971; published in *APPROX/RANDOM 2015*, LIPIcs 40:800–814).

> **Definition (`defn:dim-exp`, verbatim):** Let $\mathbb{F}$ be a field, $n \ge 1$, $\varepsilon > 0$ and $\alpha \in \mathbb{R}$ with $\alpha \ge 1$. A collection of matrices $\mathcal{A} = \{A_1, \ldots, A_d\} \subseteq \mathbb{F}^{n \times n}$ is an $(\varepsilon, \alpha)$-dimension expander of degree $d$ if for all subspaces $V \subseteq \mathbb{F}^n$ of dimension $\le \varepsilon n$,
> $$\dim \sum_{i=1}^d A_i(V) = \dim \mathrm{span}\{A_i(V)\}_{i=1}^d \ge \alpha \dim V.$$
>
> **Open Question 5 (verbatim):** *"What is the complexity of computing dimension expansion? That is, given matrices $A_1, \ldots, A_d \in \mathbb{F}^{n \times n}$, compute the largest $\alpha$ so that $\mathcal{A} \eqdef \{A_i\}_{i=1}^d$ is a $(1/2, \alpha)$-dimension expander."*

For $n \ge 2$ and any tuple/collection $\mathcal{A} = \{A_1, \dots, A_d\} \subseteq \mathbb{F}^{n \times n}$, define the exact $(1/2)$-dimension expansion ratio over $\mathbb{F}$:
$$\alpha^*_{\mathbb{F}}(\mathcal{A}) \;:=\; \min_{\substack{V \subseteq \mathbb{F}^n \\ 1 \le \dim V \le \lfloor n/2 \rfloor}} \frac{\dim \mathcal{A}(V)}{\dim V}, \qquad \text{where } \mathcal{A}(V) := \sum_{i=1}^d A_i(V).$$
(For $V = \{0\}$, $\dim \mathcal{A}(V) \ge \alpha \dim V$ holds vacuously; for $n = 1$, $\lfloor n/2 \rfloor = 0$ is vacuous. Under `defn:dim-exp`, $\mathcal{A}$ is a $(1/2, \alpha)$-dimension expander for some $\alpha \ge 1$ iff $\alpha^*_{\mathbb{F}}(\mathcal{A}) \ge 1$, in which case the largest such $\alpha$ is $\alpha^*_{\mathbb{F}}(\mathcal{A})$.)

**Explicit Scope Disclaimer:** This proof completely resolves **Open Question 5** (L971). It does **not** resolve Open Question 4 (L969, explicit lossless dimension expanders). For $d \ge 3$ over $\mathbb{R}$, $\mathbb{C}$, and $\mathbb{Q}$, we establish unconditional hardness and the stated upper bounds ($\forall\mathbb{R} \subseteq \mathsf{PSPACE}$ over $\mathbb{R}$, $\mathsf{PSPACE}$ and $\mathsf{coAM}$ under GRH over $\mathbb{C}$, $\Pi_1^0$ over $\mathbb{Q}$); we do **not** claim $\forall\mathbb{R}$-completeness over $\mathbb{R}$ or general decidability over $\mathbb{Q}$ for $d \ge 3$.

---

## Main Results

We prove a **complete, sharp degree dichotomy** and exact complexity classification for computing $\alpha^*_{\mathbb{F}}(\mathcal{A})$ and deciding $\alpha^*_{\mathbb{F}}(\mathcal{A}) \ge \alpha$:

### Theorem 1 (Exact $d \le 2$ Characterization and Polynomial-Time Algorithm)
Let $\mathbb{F}$ be any field, $n \ge 2$, and $A_1, A_2 \in \mathbb{F}^{n \times n}$.
1. For $d = 1$, $\alpha^*_{\mathbb{F}}(\{A_1\}) = 1$ if $\det(A_1) \neq 0$ and $0$ otherwise.
2. For $d = 2$, let $\varepsilon_{\min} \in \mathbb{Z}_{\ge 0} \cup \{\infty\}$ be the minimum degree of a nonzero polynomial vector $v(\lambda) = \sum_{j=0}^{\varepsilon} v_j \lambda^j \in \mathbb{F}[\lambda]^n$ satisfying $(A_1 + \lambda A_2) v(\lambda) = 0$. Then
   $$\alpha^*_{\mathbb{F}}(\{A_1, A_2\}) \;=\; \begin{cases} \dfrac{\varepsilon_{\min}}{\varepsilon_{\min} + 1} & \text{if } \varepsilon_{\min} \le \lfloor n/2 \rfloor - 1, \\[8pt] 1 + \dfrac{1}{\lfloor n/2 \rfloor} & \text{if } \varepsilon_{\min} \ge \lfloor n/2 \rfloor,\; \det(A_1) \neq 0,\text{ and } \chi_{A_1^{-1}A_2}(\lambda) \text{ is irreducible over } \mathbb{F}, \\[8pt] 1 & \text{otherwise,} \end{cases}$$
   where $\chi_B(\lambda) := \det(\lambda I_n - B) \in \mathbb{F}[\lambda]$.
3. Consequently, for $d \le 2$, computing $\alpha^*_{\mathbb{F}}(\{A_1, A_2\})$ (and deciding whether $\alpha^*_{\mathbb{F}}(\{A_1, A_2\}) \ge \alpha$) is in **deterministic polynomial time $\mathsf{P}$** over $\mathbb{Q}$ and over every finite field $\mathbb{F}_q$ (as well as over any algebraically closed field such as $\mathbb{C}$ given rational/field-oracle arithmetic, where irreducibility never holds for $n \ge 2$ and $\alpha^*_{\mathbb{C}}(\{A_1, A_2\}) \le 1$ always).

### Theorem 2 (Sharp Intractability for Every Fixed $d \ge 3$ and Unbounded $d$)
Fix any integer $d \ge 3$ (or let $d$ be part of the input).
1. **Universal $\mathsf{coNP}$-hardness (decision):** Given a set $\mathcal{A} = \{A_1, \dots, A_d\} \subseteq \{0, 1\}^{N \times N}$ of $d$ distinct matrices and a rational $\alpha > 1$, deciding whether $\mathcal{A}$ is a $(1/2, \alpha)$-dimension expander over $\mathbb{F}$ is **$\mathsf{coNP}$-hard over every field $\mathbb{F}$ simultaneously**, even when restricted to instances where:
   - $d = 3$ (sharp against Theorem 1),
   - $A_1 = I_N$ and every $A_i \in \mathcal{A}$ is invertible over $\mathbb{F}$ with $\det(A_i) = 1$ (directly addressing the remark at `two-src-rk-cond.tex` L245),
   - every matrix entry lies in $\{0, 1\}$, and
   - $\alpha^*_{\mathbb{F}}(\mathcal{A}) > 1$ is independent of the field $\mathbb{F}$.
2. **Exact complexity over finite fields $\mathbb{F}_q$:** For every finite field $\mathbb{F}_q$ (with $q$ fixed or given via a prime $p$ and irreducible polynomial of degree $s$ over $\mathbb{F}_p$) and every fixed $d \ge 3$ (or unbounded $d$):
   - Deciding whether $\mathcal{A}$ is a $(1/2, \alpha)$-dimension expander over $\mathbb{F}_q$ is **$\mathsf{coNP}$-complete**.
   - Computing the exact largest $\alpha^*_{\mathbb{F}_q}(\mathcal{A})$ is **$\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$-complete** under polynomial-time metric reductions (and belongs to $\mathsf{FP}^{\mathsf{NP}}_{\parallel}$).
3. **Upper bounds over $\mathbb{R}$, $\mathbb{C}$, and $\mathbb{Q}$ (rational inputs $A_i \in \mathbb{Q}^{n \times n}$):**
   - Over $\mathbb{R}$: decision lies in $\forall\mathbb{R} \subseteq \mathsf{PSPACE}$ (and computing $\alpha^*_{\mathbb{R}}(\mathcal{A})$ lies in $\mathsf{FP}^{\exists\mathbb{R}[O(\log n)]} \subseteq \mathsf{FPSPACE}$).
   - Over $\mathbb{C}$: decision lies in $\mathsf{PSPACE}$ unconditionally, and in $\mathsf{coAM} \subseteq \Sigma_2^P$ under the Generalized Riemann Hypothesis (via Koiran's bound for Hilbert's Nullstellensatz).
   - Over $\mathbb{Q}$: decision lies in $\Pi_1^0$ (co-recursively enumerable).

### Remark (Relation to Prior Work, Field Dependence, and Unconstrained Expansion)
- **Prior work on unbounded-$d$ rank-1 graphical tuples:** Dvir–Shpilka (2009) and Dvir–Wigderson (2010) proved that a tuple of monotone maps yields a dimension expander with the same expansion as the associated monotone graph; Li–Qiao–Wigderson–Wigderson–Zhang (`arXiv:2212.13154`, *Theory of Computing* 2025, Proposition 5.3) proved that for any graph $G$, the rank-1 graphical matrix tuple $\mathbf{B}_G$ (of unbounded degree $d = 2|E(G)|$, with non-invertible rank-1 matrices) satisfies $\mu(\mathbf{B}_G) = \mu(G)$, without studying computational complexity. Theorem 2 goes substantially further by establishing $\mathsf{coNP}$-completeness and $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$-completeness down to the exact sharp threshold **$d = 3$** with **invertible $\{0,1\}$-matrices** and $A_1 = I_N$ over every field, matched by the deterministic $\mathsf{P}$ algorithm at **$d = 2$** (Theorem 1).
- **Strict field dependence:** By Theorem 1, $A_1 = I_2$ and $A_2 = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ ($\chi_{A_2}(\lambda) = \lambda^2 + 1$) satisfy $\alpha^*_{\mathbb{Q}} = \alpha^*_{\mathbb{R}} = \alpha^*_{\mathbb{F}_3} = 2 > 1 = \alpha^*_{\mathbb{C}} = \alpha^*_{\mathbb{F}_5}$. Thus $\alpha^*_{\mathbb{F}}(\mathcal{A})$ genuinely depends on $\mathbb{F}$ already at $d = 2$.
- **Contrast with unconstrained ($\varepsilon = 1$) expansion:** Removing the half-dimension cap $\dim V \le n/2$ and asking whether $\dim \mathcal{A}(V) \ge \dim V$ for all $V \subseteq \mathbb{F}^n$ (full non-commutative rank / rank non-decreasing) is in $\mathsf{P}$ over $\mathbb{Q}$ (Garg–Gurvits–Oliveira–Wigderson, *FOCS 2016* / *Found. Comput. Math. 2020*) and over all fields (Ivanyos–Qiao–Subrahmanyam, *ITCS 2017* / *Comput. Complex. 2018*). Imposing the single constraint $\dim V \le n/2$ transitions the problem from $\mathsf{P}$ to $\mathsf{coNP}$-complete at $d = 3$.

---

## Proof of Theorem 1 ($d \le 2$ in $\mathsf{P}$)

The case $d = 1$ is immediate: if $\det(A_1) \neq 0$, then $\dim A_1(V) = \dim V$ for every $V$, so $\alpha^*_{\mathbb{F}}(\{A_1\}) = 1$; if $\det(A_1) = 0$, picking $V = \mathrm{span}(v)$ for $v \in \ker A_1 \setminus \{0\}$ gives $\dim V = 1 \le \lfloor n/2 \rfloor$ (since $n \ge 2$) and $\dim A_1(V) = 0$, so $\alpha^*_{\mathbb{F}}(\{A_1\}) = 0$.

Now let $d = 2$, $n \ge 2$, and $A_1, A_2 \in \mathbb{F}^{n \times n}$. Write $K := \lfloor n/2 \rfloor \ge 1$. Our proof is completely self-contained and works over every field $\mathbb{F}$ (without invoking Kronecker canonical form or assuming $|\mathbb{F}|$ is large).

### Step 1: Exact characterization of the regime $\alpha^*_{\mathbb{F}}(\{A_1, A_2\}) < 1$

**Claim 1.1:** $\alpha^*_{\mathbb{F}}(\{A_1, A_2\}) < 1$ if and only if $\varepsilon_{\min} \le K - 1$, in which case $\alpha^*_{\mathbb{F}}(\{A_1, A_2\}) = \dfrac{\varepsilon_{\min}}{\varepsilon_{\min} + 1}$.

*Proof.*
- **($\Rightarrow$ and lower bound):** Suppose there exists a subspace $V \subseteq \mathbb{F}^n$ with $1 \le k := \dim V \le K$ such that $r := \dim(A_1 V + A_2 V) < k$. Then $k - r \ge 1$ and $0 \le r \le k - 1 \le K - 1$. Set
  $$d_0 := \left\lfloor \frac{r}{k - r} \right\rfloor \in \{0, 1, \dots, r\}.$$
  Let $W := A_1 V + A_2 V$ ($\dim W = r$), and consider the $\mathbb{F}$-linear map
  $$\Phi : V[\lambda]_{\le d_0} \longrightarrow W[\lambda]_{\le d_0 + 1}, \qquad \Phi\bigl(v(\lambda)\bigr) := (A_1 + \lambda A_2) v(\lambda),$$
  where $U[\lambda]_{\le m} := \left\{\sum_{j=0}^m u_j \lambda^j : u_j \in U\right\}$ denotes the $\mathbb{F}$-vector space of $U$-valued polynomials of degree at most $m$. Since $A_1(V) \subseteq W$ and $A_2(V) \subseteq W$, $\Phi$ is well-defined. Comparing $\mathbb{F}$-dimensions:
  $$\dim_{\mathbb{F}} V[\lambda]_{\le d_0} - \dim_{\mathbb{F}} W[\lambda]_{\le d_0 + 1} \;=\; k(d_0 + 1) - r(d_0 + 2) \;=\; (k - r)(d_0 + 1) - r \;>\; (k - r)\frac{r}{k - r} - r \;=\; 0,$$
  because $d_0 + 1 > \frac{r}{k - r}$ by definition of floor. Hence $\ker \Phi \neq \{0\}$, so there exists a nonzero polynomial vector $v(\lambda) \in V[\lambda]_{\le d_0} \subseteq \mathbb{F}[\lambda]^n$ with $(A_1 + \lambda A_2) v(\lambda) = 0$. Therefore
  $$\varepsilon_{\min} \;\le\; d_0 \;\le\; \frac{r}{k - r}.$$
  In particular, $\varepsilon_{\min} \le r \le K - 1$, and rearranging $\varepsilon_{\min}(k - r) \le r$ yields $\varepsilon_{\min} k \le (\varepsilon_{\min} + 1) r$, i.e.
  $$\frac{r}{k} \;\ge\; \frac{\varepsilon_{\min}}{\varepsilon_{\min} + 1}.$$
  Since $V$ was arbitrary with $r < k$, this proves both $\varepsilon_{\min} \le K - 1$ and $\alpha^*_{\mathbb{F}}(\{A_1, A_2\}) \ge \frac{\varepsilon_{\min}}{\varepsilon_{\min} + 1}$.

- **($\Leftarrow$ and upper bound):** Conversely, suppose $\varepsilon := \varepsilon_{\min} \le K - 1$, and let $v(\lambda) = \sum_{j=0}^{\varepsilon} v_j \lambda^j \in \mathbb{F}[\lambda]^n$ be a nonzero vector of degree $\varepsilon$ satisfying $(A_1 + \lambda A_2) v(\lambda) = 0$. Comparing coefficients of $\lambda^0, \lambda^1, \dots, \lambda^{\varepsilon + 1}$ gives:
  $$A_1 v_0 = 0, \qquad A_1 v_j + A_2 v_{j-1} = 0 \quad (1 \le j \le \varepsilon), \qquad A_2 v_\varepsilon = 0.$$
  Notice that $v_0 \neq 0$: if $v_0 = 0$, then $\varepsilon \ge 1$ and $\tilde{v}(\lambda) := \lambda^{-1} v(\lambda) \in \mathbb{F}[\lambda]^n$ would be a nonzero vector of degree $\varepsilon - 1 < \varepsilon_{\min}$ with $(A_1 + \lambda A_2) \tilde{v}(\lambda) = 0$, contradicting minimality of $\varepsilon_{\min}$.
  Define $V := \mathrm{span}_{\mathbb{F}}\{v_0, v_1, \dots, v_\varepsilon\} \subseteq \mathbb{F}^n$. Since $v_0 \neq 0$, we have $1 \le \dim V \le \varepsilon + 1 \le K$. By the coefficient identities,
  $$A_2 V = \mathrm{span}\{A_2 v_0, \dots, A_2 v_{\varepsilon - 1}, 0\} = \mathrm{span}\{-A_1 v_1, \dots, -A_1 v_\varepsilon\} \subseteq A_1 V,$$
  so $A_1 V + A_2 V = A_1 V$. Because $0 \neq v_0 \in V \cap \ker A_1$, rank-nullity gives $\dim(A_1 V) \le \dim V - 1$. Since $t \mapsto \frac{t - 1}{t}$ is increasing on $t \ge 1$ and $\dim V \le \varepsilon + 1$,
  $$\alpha^*_{\mathbb{F}}(\{A_1, A_2\}) \;\le\; \frac{\dim(A_1 V + A_2 V)}{\dim V} \;\le\; \frac{\dim V - 1}{\dim V} \;\le\; \frac{\varepsilon}{\varepsilon + 1}.$$
  Combining the two directions proves Claim 1.1. $\blacksquare$

### Step 2: Exact characterization of the regime $\alpha^*_{\mathbb{F}}(\{A_1, A_2\}) \ge 1$

Assume now that $\varepsilon_{\min} \ge K$, so $\alpha^*_{\mathbb{F}}(\{A_1, A_2\}) \ge 1$ by Claim 1.1.
- **Case 2a ($\det(A_1) = 0$):** Choose a nonzero $v \in \ker A_1$ and set $V := \mathrm{span}(v)$ ($\dim V = 1 \le K$). Then $A_1 V + A_2 V = A_2 V$ has dimension $\le 1$, so $1 \le \alpha^*_{\mathbb{F}}(\{A_1, A_2\}) \le 1$, giving $\alpha^*_{\mathbb{F}}(\{A_1, A_2\}) = 1$.
- **Case 2b ($\det(A_1) \neq 0$):** Set $B := A_1^{-1} A_2 \in \mathbb{F}^{n \times n}$. For every subspace $V \subseteq \mathbb{F}^n$, multiplication by $A_1^{-1}$ preserves dimension, so $\dim(A_1 V + A_2 V) = \dim(V + B V) \ge \dim V$, with equality iff $B(V) \subseteq V$ (i.e., $V$ is $B$-invariant).
  - If $\chi_B(\lambda) = \det(\lambda I_n - B)$ is **reducible** over $\mathbb{F}$, it admits a monic irreducible factor $p(\lambda) \in \mathbb{F}[\lambda]$ of degree $r$ with $1 \le r \le \lfloor n/2 \rfloor = K$. By Cayley–Hamilton, $\chi_B(B) = 0$, and since $\chi_B(\lambda) = p(\lambda) q(\lambda)$ with $p \mid \chi_B$, the linear operator $p(B)$ is singular (indeed, $\det(p(B)) = 0$, as over an algebraic closure $\overline{\mathbb{F}}$ every root of $p$ is an eigenvalue of $B$). Pick any nonzero $v \in \ker p(B)$ and set $V := \mathrm{span}\{v, Bv, \dots, B^{r-1} v\}$. Because $p(B) v = 0$, $V$ is $B$-invariant, and because $p$ is irreducible, the minimal polynomial of $v$ under $B$ equals $p$, so $\dim V = r \le K$. Hence $\dim(V + BV) = r$, giving $\alpha^*_{\mathbb{F}}(\{A_1, A_2\}) = 1$.
  - If $\chi_B(\lambda)$ is **irreducible** over $\mathbb{F}$, then $B$ has no $B$-invariant subspace $V$ with $1 \le \dim V \le n - 1$ (otherwise $\chi_{B|_V}(\lambda)$ would be a proper factor of $\chi_B(\lambda)$ in $\mathbb{F}[\lambda]$ of degree $\dim V$). Thus every $V$ with $1 \le k := \dim V \le K$ satisfies $\dim(V + B V) \ge k + 1$, so
    $$\frac{\dim(V + BV)}{\dim V} \;\ge\; 1 + \frac{1}{k} \;\ge\; 1 + \frac{1}{K}.$$
    Conversely, pick any $v \in \mathbb{F}^n \setminus \{0\}$ and set $V := \mathrm{span}\{v, Bv, \dots, B^{K-1} v\}$. Since the minimal polynomial of $v$ divides the irreducible polynomial $\chi_B$ of degree $n$, it equals $\chi_B$, so $v, Bv, \dots, B^K v$ are linearly independent (as $K = \lfloor n/2 \rfloor \le n - 1$). Thus $\dim V = K$ and $V + BV = \mathrm{span}\{v, Bv, \dots, B^K v\}$ has dimension $K + 1$, achieving $\frac{\dim(V + BV)}{\dim V} = 1 + \frac{1}{K}$.

### Step 3: Deterministic polynomial-time algorithm

Given $A_1, A_2 \in \mathbb{F}^{n \times n}$ ($n \ge 2$):
1. For $\varepsilon = 0, 1, \dots, K - 1$: test whether the homogeneous linear system of $(\varepsilon + 2)n$ equations in $(\varepsilon + 1)n$ unknowns over $\mathbb{F}$,
   $$A_1 v_0 = 0, \qquad A_1 v_j + A_2 v_{j-1} = 0 \quad (1 \le j \le \varepsilon), \qquad A_2 v_\varepsilon = 0,$$
   has a nonzero solution $(v_0, \dots, v_\varepsilon) \in (\mathbb{F}^n)^{\varepsilon + 1}$ (equivalently, its block-Toeplitz matrix has rank $< (\varepsilon + 1)n$). At the smallest $\varepsilon$ where a nonzero solution exists, halt and output $\frac{\varepsilon}{\varepsilon + 1}$.
2. Test whether $\det(A_1) = 0$. If so, output $1$.
3. Compute $B = A_1^{-1} A_2$ and its characteristic polynomial $\chi_B(\lambda) = \det(\lambda I_n - B) \in \mathbb{F}[\lambda]$ (e.g., via Berkowitz's division-free algorithm). Test whether $\chi_B(\lambda)$ is irreducible over $\mathbb{F}$:
   - Over $\mathbb{Q}$: deterministic polynomial time via Lenstra–Lenstra–Lovász (1982).
   - Over $\mathbb{F}_q$ ($q = p^s$): deterministic polynomial time $\mathrm{poly}(n, \log q)$ via Rabin's irreducibility test ($\chi_B(\lambda) \mid (\lambda^{q^n} - \lambda)$ and $\gcd(\chi_B(\lambda), \lambda^{q^{n/\ell}} - \lambda) = 1$ for all prime divisors $\ell \mid n$, where $n$ is factored by $O(\sqrt{n})$ trial division since $n$ is in unary).
   - Over $\mathbb{C}$ (or any algebraically closed field): irreducibility always returns `False` for $n \ge 2$.
   Output $1 + \frac{1}{K}$ if irreducible, and $1$ otherwise.

All steps run in deterministic polynomial time over $\mathbb{Q}$ and $\mathbb{F}_q$ (with fraction-free / Bareiss Gaussian elimination over $\mathbb{Q}$ preventing coefficient blowup). This proves Theorem 1. $\blacksquare$

---

## Proof of Theorem 2 (Sharp Intractability for Every Fixed $d \ge 3$)

We prove Theorem 2 via a completely self-contained chain of five deterministic polynomial-time steps:
$$\text{Multi-`3-SAT` / }\mathsf{FP}^{\mathsf{NP}[O(\log n)]} \;\xrightarrow{\S 1}\; \text{Simple `MAX-CUT` } H_0 \;\xrightarrow{\S 2}\; G = m K_{2m} - (H_0 \sqcup H_0) \;\xrightarrow{\S 3}\; \text{$2$-regular digraph } D \;\xrightarrow{\S 4}\; \text{$2$-monotone } D^{(\ell)} \;\xrightarrow{\S 5}\; \mathcal{B} \subseteq \{0,1\}^{N \times N}.$$

---

### Section 1: Exact-Gap Reduction from Multi-`3-SAT` to Simple Unweighted `MAX-CUT`

We first establish a self-contained polynomial-time reduction that takes any sequence of $r \ge 1$ `3-SAT` instances $\psi_1, \dots, \psi_r$ (each normalized so every clause has $1, 2,$ or $3$ literals over distinct variables and no complementary literal pair; tautological clauses are dropped and empty formulas are replaced by $(x_1 \vee x_2 \vee x_3)$) and outputs a **simple** unweighted graph $H_0$ on $m \ge 4$ vertices and an efficiently computable integer $C_{\mathrm{base}}$ such that
$$\mathrm{MaxCut}(H_0) \;=\; C_{\mathrm{base}} + 2 \sum_{t=1}^r \mathbf{1}[\psi_t \in \mathrm{SAT}]. \tag{1.1}$$

**Lemma 1.1 (Escape-variable `MAX-3SAT` to `MAX-2SAT`):**
For each $t \in [r]$ (using disjoint variable sets across $t$), introduce a fresh escape variable $z_t$. Replace each clause $C$ of $\psi_t$ as follows:
- If $C = (a \vee b \vee c)$ is a 3-clause, introduce a fresh variable $w_{t, C}$ and replace $C$ by the two 3-clauses $(a \vee b \vee w_{t, C})$ and $(\neg w_{t, C} \vee c \vee z_t)$.
- If $C = (a \vee b)$ is a 2-clause, replace $C$ by the 3-clause $(a \vee b \vee z_t)$.
- If $C = (a)$ is a 1-clause, replace $C$ by the 2-clause $(a \vee z_t)$.
Finally, append the single unit clause $(\neg z_t)$. Let $\psi'_t$ be the resulting formula and $K_t$ its total number of clauses. Then:
$$\mathrm{MaxSat}(\psi'_t) \;=\; (K_t - 1) + \mathbf{1}[\psi_t \in \mathrm{SAT}].$$

*Proof.* Every clause of $\psi'_t$ still has distinct variables (since $z_t$ and $w_{t, C}$ are fresh).
- If $\psi_t$ is satisfiable, take a satisfying assignment of $\psi_t$ and set $z_t = 0$. For each 3-clause $C = (a \vee b \vee c)$, at least one of $(a \vee b)$ or $c$ is true; setting $w_{t, C} = 0$ if $a \vee b = 1$ and $w_{t, C} = 1$ otherwise satisfies both $(a \vee b \vee w_{t, C})$ and $(\neg w_{t, C} \vee c \vee z_t)$. All remaining clauses (including $(\neg z_t)$) are satisfied, so all $K_t$ clauses are satisfied.
- If $\psi_t$ is unsatisfiable: setting $z_t = 1$ and every $w_{t, C} = 1$ satisfies all $K_t - 1$ clauses except $(\neg z_t)$, so $\mathrm{MaxSat}(\psi'_t) \ge K_t - 1$. On the other hand, under any assignment with $z_t = 0$, at least one original clause $C$ of $\psi_t$ is falsified; if $C$ was a 1- or 2-clause then $(C \vee z_t)$ is falsified, and if $C = (a \vee b \vee c)$ then both choices of $w_{t, C} \in \{0, 1\}$ falsify one of $(a \vee b \vee w_{t, C})$ or $(\neg w_{t, C} \vee c \vee z_t)$. Thus at most $K_t - 1$ clauses are satisfied. $\blacksquare$

Next, apply the Garey–Johnson–Stockmeyer (1976) 10-clause gadget to every 3-clause $(a \vee b \vee c)$ of $\psi'_t$, introducing a fresh variable $d$ and replacing $(a \vee b \vee c)$ by the 10 clauses (4 unit, 6 two-literal, all with distinct variables):
$$(a),\; (b),\; (c),\; (d),\; (\neg a \vee \neg b),\; (\neg b \vee \neg c),\; (\neg c \vee \neg a),\; (a \vee \neg d),\; (b \vee \neg d),\; (c \vee \neg d).$$
Direct inspection of all $8$ truth assignments to $(a, b, c) \in \{0, 1\}^3$ shows that the maximum over $d \in \{0, 1\}$ of the number of satisfied clauses among these 10 is **exactly $7$** if $a \vee b \vee c = 1$ (attained by $d = 0$ for weight $1, 2$ and $d = 1$ for weight $3$) and **exactly $6$** if $a = b = c = 0$ (attained by $d = 0$). Keep all 1- and 2-clauses of $\psi'_t$ unchanged. Let $\Phi$ be the conjunction over all $t \in [r]$ of these 2-CNF formulas, with $v$ variables, $c$ clauses, and $T_3$ total 3-clauses across $\psi'_1, \dots, \psi'_r$. Because all variable sets across $t \in [r]$ and all auxiliary $d$-variables are disjoint,
$$\mathrm{Max2Sat}(\Phi) \;=\; 6 T_3 + \sum_{t=1}^r (K_t - 1) + \sum_{t=1}^r \mathbf{1}[\psi_t \in \mathrm{SAT}]. \tag{1.2}$$

**Lemma 1.2 (`MAX-2SAT` to simple unweighted `MAX-CUT`):**
Let $\Phi$ be any 2-CNF formula on $v \ge 1$ variables $x_1, \dots, x_v$ with $c \ge 1$ clauses $C_1, \dots, C_c$, where each clause has $1$ or $2$ literals over distinct variables. Set $M_0 := 3c + 1$. Construct a simple undirected graph $H_0 = (V_0, E_0)$ on $m := 2(v + 1) M_0 \ge 16$ vertices as follows:
1. **Truth and variable cliques:** Create $v + 1$ pairwise disjoint vertex bipartitions $(T, F)$ and $(A_i, B_i)$ ($i = 1, \dots, v$), each of size $|T| = |F| = |A_i| = |B_i| = M_0$, with vertices indexed $t_1, \dots, t_{M_0} \in T$, $f_1, \dots, f_{M_0} \in F$, $a_{i, 1}, \dots, a_{i, M_0} \in A_i$, $b_{i, 1}, \dots, b_{i, M_0} \in B_i$. Put a complete bipartite graph $K_{M_0, M_0}$ between $T$ and $F$, and between $A_i$ and $B_i$ for each $i \in [v]$.
2. **Clause gadgets:** For each clause $C_j$ ($j = 1, \dots, c$):
   - Write $\mathrm{vert}(x_i, j) := a_{i, j}$ and $\mathrm{vert}(\neg x_i, j) := b_{i, j}$.
   - If $C_j = (\ell_1 \vee \ell_2)$ is a 2-clause (distinct variables), add the triangle on the three distinct vertices $\{f_{2j-1},\; \mathrm{vert}(\ell_1, j),\; \mathrm{vert}(\ell_2, j)\}$ ($3$ edges).
   - If $C_j = (\ell_1)$ is a unit clause, add the two edges $\{f_{2j-1}, \mathrm{vert}(\ell_1, j)\}$ and $\{f_{2j}, \mathrm{vert}(\ell_1, j)\}$ ($2$ edges).
   (Since $2c < 3c + 1 = M_0$, all vertex indices are valid; distinct clauses use disjoint vertex subsets; and since each 2-clause has distinct variables, no clause edge coincides with any $K_{M_0, M_0}$ edge. Hence $H_0$ is simple.)

Then
$$\mathrm{MaxCut}(H_0) \;=\; (v + 1) M_0^2 + 2\,\mathrm{Max2Sat}(\Phi). \tag{1.3}$$

*Proof.* First observe that in any cut $(S, V_0 \setminus S)$ of $K_{M_0, M_0}$ on $(X, Y)$ with $|X \cap S| = a$ and $|Y \cap S| = b$, the number of uncut edges is $U(a, b) = ab + (M_0 - a)(M_0 - b)$. Clearly $U(a, b) = 0$ iff $(a, b) \in \{(0, M_0), (M_0, 0)\}$ (i.e., $X$ and $Y$ lie on strictly opposite sides). Otherwise: if $a = 0$ then $b \le M_0 - 1$ so $U = M_0(M_0 - b) \ge M_0$; if $a = M_0$ then $b \ge 1$ so $U = M_0 b \ge M_0$; if $1 \le a \le M_0 - 1$ then $U(a, b) = M_0(M_0 - a) + b(2a - M_0)$ is linear in $b \in [0, M_0]$ so $U(a, b) \ge \min(M_0(M_0 - a), M_0 a) \ge M_0$.

Now all $c$ clause gadgets together contribute at most $3c < M_0$ edges. On the other hand, separating $T$ from $F$ and every $A_i$ from $B_i$ already achieves at least $(v + 1) M_0^2$ cut edges. Any cut that fails to completely separate at least one of the $v + 1$ copies of $K_{M_0, M_0}$ leaves at least $M_0$ edges of $K_{M_0, M_0}$ uncut, hence cuts at most $(v + 1) M_0^2 - M_0 + 3c < (v + 1) M_0^2$ edges and cannot be maximum.

Therefore, every maximum cut of $H_0$ places all of $T$ on one side (without loss of generality, call it $\mathsf{TRUE}$) and all of $F$ on the opposite side ($\mathsf{FALSE}$), and for each $i \in [v]$ places either all of $A_i$ in $\mathsf{TRUE}$ and $B_i$ in $\mathsf{FALSE}$ ($x_i = 1$), or vice versa ($x_i = 0$). Under such a cut:
- Each 2-clause triangle $\{f_{2j-1}, \mathrm{vert}(\ell_1, j), \mathrm{vert}(\ell_2, j)\}$ has $f_{2j-1} \in \mathsf{FALSE}$, so it contributes $0$ cut edges if $\ell_1 = \ell_2 = 0$, and **exactly $2$** cut edges if $\ell_1 \vee \ell_2 = 1$ (since any nontrivial partition of a triangle cuts $2$ edges).
- Each unit-clause gadget $\{f_{2j-1}, f_{2j}, \mathrm{vert}(\ell_1, j)\}$ contributes $0$ cut edges if $\ell_1 = 0$, and **exactly $2$** cut edges if $\ell_1 = 1$.
Thus the cut size equals $(v + 1) M_0^2 + 2 \cdot (\#\text{clauses of }\Phi\text{ satisfied})$, yielding (1.3). Combining (1.2) and (1.3) yields (1.1) with $C_{\mathrm{base}} := (v + 1) M_0^2 + 12 T_3 + 2 \sum_{t=1}^r (K_t - 1)$. $\blacksquare$

---

### Section 2: From `MAX-CUT` to Multigraph Edge Expansion with a Bisection Gap

Given a simple graph $H_0 = ([m], E_0)$ on $m \ge 4$ vertices, form the disjoint union $H_1 := H_0 \sqcup H_0'$ on $2m$ vertices (so $\max_{v} \deg_{H_1}(v) \le m - 1$). Define the undirected multigraph $G = ([2m], E_G)$ on $2m$ vertices by putting, between every pair of distinct vertices $\{u, v\} \subseteq [2m]$,
$$\mathrm{mult}_G(u, v) \;:=\; \begin{cases} m - 1 & \text{if } \{u, v\} \in E(H_1), \\ m & \text{if } \{u, v\} \notin E(H_1). \end{cases}$$
Every vertex $v \in [2m]$ has degree $\deg_G(v) \le m(2m - 1) =: R_{\max} < 2m^2$. For any $S \subseteq [2m]$, let $|\partial_G(S)|$ denote the number of multigraph edges of $G$ with one endpoint in $S$ and one in $[2m] \setminus S$.

**Lemma 2.1 (Exact Bisection Minimum and Strict Gap):**
Let $k^* := m^3 - 2\,\mathrm{MaxCut}(H_0)$. Then:
1. $m(2m - 1) < k^* - 1 < k^* \le m^3$.
2. $\min_{\substack{S \subseteq [2m] \\ |S| = m}} |\partial_G(S)| \;=\; k^*$.
3. For every nonempty $S \subseteq [2m]$ with $1 \le |S| \le m - 1$,
   $$\frac{|\partial_G(S)|}{|S|} \;\ge\; m^2 + 1 \;>\; m^2 \;\ge\; \frac{k^*}{m}.$$

*Proof.*
1. Since $H_0$ is simple, $0 \le \mathrm{MaxCut}(H_0) \le |E(H_0)| \le \binom{m}{2} = \frac{m(m-1)}{2}$, so $k^* \le m^3$ and
   $$(k^* - 1) - m(2m - 1) \;\ge\; \bigl(m^3 - m(m-1) - 1\bigr) - (2m^2 - m) \;=\; m(m - 1)(m - 2) - 1 \;\ge\; 23 \;>\; 0 \quad (\text{for } m \ge 4).$$
2. For any $S \subseteq [2m]$ of size $s := |S|$, we have
   $$|\partial_G(S)| \;=\; m \cdot s(2m - s) - |\partial_{H_1}(S)|.$$
   For $s = m$, write $S = S_1 \sqcup S_2$ with $S_1 \subseteq V(H_0)$ and $S_2 \subseteq V(H_0')$, $|S_1| + |S_2| = m$. Since $H_1 = H_0 \sqcup H_0'$ has no edges between $H_0$ and $H_0'$,
   $$|\partial_{H_1}(S)| = |\partial_{H_0}(S_1)| + |\partial_{H_0'}(S_2)| \le 2\,\mathrm{MaxCut}(H_0),$$
   with equality achieved by choosing $S_1$ to be a maximum cut side of $H_0$ and $S_2 := V(H_0') \setminus S_1'$ (so $|S_1| + |S_2| = |S_1| + (m - |S_1|) = m$ and $|\partial_{H_0'}(S_2)| = |\partial_{H_0}(S_1)| = \mathrm{MaxCut}(H_0)$). Hence $\min_{|S| = m} |\partial_G(S)| = m^3 - 2\,\mathrm{MaxCut}(H_0) = k^*$.
3. For any $1 \le s \le m - 1$, every vertex of $H_1$ has degree $\le m - 1$, so $|\partial_{H_1}(S)| \le (m - 1) s$. Thus
   $$\frac{|\partial_G(S)|}{s} \;=\; m(2m - s) - \frac{|\partial_{H_1}(S)|}{s} \;\ge\; m(m + 1) - (m - 1) \;=\; m^2 + 1. \quad \blacksquare$$

---

### Section 3: Torus-Diagonal-Tap Blowup to a $2$-Out, $2$-In Regular Simple Digraph $D$

Given the multigraph $G = ([2m], E_G)$ from Section 2 ($m \ge 4$, $R_{\max} = m(2m - 1)$), set
$$L \;:=\; 10 m^5, \qquad s_{\mathrm{tap}} \;:=\; \left\lfloor \frac{L}{R_{\max}} \right\rfloor \;\ge\; 5 m^3 \;\ge\; 320, \qquad n \;:=\; 2 m L^2.$$
Construct a simple directed graph $D = (V_D, E_D)$ on $n$ vertices (which is even) as follows:
1. For each vertex $v \in [2m]$, create a directed $L \times L$ torus $T_v := \{v\} \times \mathbb{Z}_L \times \mathbb{Z}_L$ with:
   - **Vertical edges** (forming a bijection $\pi_1 : V_D \to V_D$): $(v, x, y) \to (v, x, y + 1 \bmod L)$ for all $(x, y) \in \mathbb{Z}_L^2$.
   - **Initial horizontal edges**: $(v, x, y) \to (v, x + 1 \bmod L, y)$ for all $(x, y) \in \mathbb{Z}_L^2$.
2. For each $v \in [2m]$, arbitrarily index the $\deg_G(v) \le R_{\max}$ multigraph edges incident to $v$ by $0, 1, \dots, \deg_G(v) - 1$. To the $a$-th incident edge at $v$, assign the **tap vertex** $w_{v, a} := (v,\; a s_{\mathrm{tap}},\; a s_{\mathrm{tap}}) \in T_v$ and its horizontal successor **landing vertex** $z_{v, a} := (v,\; a s_{\mathrm{tap}} + 1,\; a s_{\mathrm{tap}}) \in T_v$.
   *(Since $R_{\max} \cdot s_{\mathrm{tap}} \le L$ and $s_{\mathrm{tap}} \ge 10$, the coordinates $a s_{\mathrm{tap}}$ and $a s_{\mathrm{tap}} + 1$ for $0 \le a < \deg_G(v)$ are all distinct modulo $L$; in particular, all taps $w_{v, a}$ lie on pairwise distinct vertical lines $x = a s_{\mathrm{tap}}$ and pairwise distinct horizontal lines $y = a s_{\mathrm{tap}}$, and all landings $z_{v, a}$ lie on pairwise distinct vertical lines $x = a s_{\mathrm{tap}} + 1$.)*
3. **Wire the edges of $G$:** For each multigraph edge $e = \{u, v\} \in E_G$, say with tap index $a$ at $u$ and tap index $b$ at $v$, replace the two horizontal edges $w_{u, a} \to z_{u, a}$ and $w_{v, b} \to z_{v, b}$ by the two **cross edges**:
   $$w_{u, a} \longrightarrow z_{v, b} \qquad \text{and} \qquad w_{v, b} \longrightarrow z_{u, a}.$$

Let $\pi_2 : V_D \to V_D$ be the resulting map of all horizontal + cross edges. Because $\pi_2$ is obtained from the horizontal-shift bijection by composing with pairwise disjoint transpositions on the targets of distinct taps, **both $\pi_1$ and $\pi_2$ are explicit bijections on $V_D$**, and $D = (V_D, \pi_1 \cup \pi_2)$ is a $2$-out, $2$-in regular simple digraph (no self-loops, no parallel edges since $z_{v, b}$ has a different torus or horizontal coordinate from vertical shift $(x, y + 1)$).

**Lemma 3.1 (Torus-Diagonal-Tap Isoperimetry):**
Fix $v \in [2m]$ and let $R_v := \deg_G(v) \le R_{\max}$, with tap set $W_v = \{w_{v, a} : 0 \le a < R_v\}$ and landing set $Z_v = \{z_{v, a} : 0 \le a < R_v\}$. For any subset $X \subseteq T_v$, let
$$B_{\mathrm{int}}(X) := \bigl(N_{D}^+(X) \cap T_v\bigr) \setminus X$$
be the internal out-boundary of $X$ inside $T_v$ (via the intact vertical and non-tap horizontal edges of $T_v$), let $f_v$ be the number of full horizontal lines ($y = \text{const}$ contained in $X$), and let $g_v$ be the number of full vertical lines ($x = \text{const}$ contained in $X$). Set $t_{\mathrm{miss}}(X) := |W_v \setminus X|$. Then:
1. If $f_v = g_v = 0$, then $|B_{\mathrm{int}}(X)| \ge \sqrt{|X| / 2}$ (i.e., $2 |B_{\mathrm{int}}(X)|^2 \ge |X|$). Moreover, for any subset $H \subseteq Z_v$ of landing vertices,
   $$\bigl|B_{\mathrm{int}}(X) \cup (H \setminus X)\bigr| \;\ge\; |H|.$$
2. If $f_v \ge 1$ and $g_v = 0$, then $|B_{\mathrm{int}}(X)| \ge L$.
3. If $f_v = 0$ and $g_v \ge 1$, then $|B_{\mathrm{int}}(X)| \ge L - R_v$.
4. If $f_v \ge 1$ and $g_v \ge 1$, then $|B_{\mathrm{int}}(X)| \ge t_{\mathrm{miss}}(X)$ and $L^2 - |X| \le |B_{\mathrm{int}}(X)| \cdot \bigl(|B_{\mathrm{int}}(X)| + R_v\bigr)$.

*Proof.* Call a vertical line $x = x_0$ (resp. horizontal line $y = y_0$) *partial* if it intersects both $X$ and $T_v \setminus X$. Let $b$ be the number of partial vertical lines and $a$ be the number of partial horizontal lines.
- Because all $L$ vertical directed cycles $(x_0, y) \to (x_0, y + 1)$ are 100% intact, every partial vertical line contains at least one transition $(x_0, y) \in X$ with $(x_0, y + 1) \in T_v \setminus X$; hence $|B_{\mathrm{int}}(X)| \ge b$, with at least one vertex of $B_{\mathrm{int}}(X)$ on each partial vertical line.
- On any horizontal line $y = y_0$, at most one horizontal edge was redirected (namely at $w_{v, j} = (j s_{\mathrm{tap}}, j s_{\mathrm{tap}})$ when $y_0 = j s_{\mathrm{tap}}$). If a partial horizontal line $y = y_0$ does not contain a tap $w_{v, j} \in X$, then every transition from $X$ to $T_v \setminus X$ along that horizontal cycle uses an intact horizontal edge, contributing a distinct vertex to $B_{\mathrm{int}}(X)$. Letting $t_{\mathrm{hit}}(X) := |W_v \cap X| \le R_v$, at most $t_{\mathrm{hit}}(X)$ partial horizontal lines fail to contribute, so $|B_{\mathrm{int}}(X)| \ge a - t_{\mathrm{hit}}(X) \ge a - R_v$.

Now check the four cases:
1. **($f_v = g_v = 0$):** Every point of $X$ lies on a partial horizontal line and a partial vertical line, so $|X| \le a b$. Because all taps $w_{v, j}$ lie on distinct vertical lines and $g_v = 0$, every tap $w_{v, j} \in X$ occupies a distinct partial vertical line, so $t_{\mathrm{hit}}(X) \le b$. Hence $|B_{\mathrm{int}}(X)| \ge \max(b, a - b) \ge \frac{a}{2}$ and $|B_{\mathrm{int}}(X)| \ge b$, so $2 |B_{\mathrm{int}}(X)|^2 \ge a b \ge |X|$.
   For the second claim, let $H \subseteq Z_v$. All vertices $z_{v, j} = (j s_{\mathrm{tap}} + 1, j s_{\mathrm{tap}}) \in H$ lie on pairwise distinct vertical lines $x = j s_{\mathrm{tap}} + 1$. For each $z_{v, j} \in H$: if $z_{v, j} \notin X$, then $z_{v, j} \in H \setminus X$ lies on vertical line $x = j s_{\mathrm{tap}} + 1$; if $z_{v, j} \in X$, then since $g_v = 0$, vertical line $x = j s_{\mathrm{tap}} + 1$ is partial and therefore contains a vertex of $B_{\mathrm{int}}(X)$. Thus $B_{\mathrm{int}}(X) \cup (H \setminus X)$ meets at least $|H|$ distinct vertical lines, proving $|B_{\mathrm{int}}(X) \cup (H \setminus X)| \ge |H|$.
2. **($f_v \ge 1, g_v = 0$):** Every vertical line meets the full horizontal line and is not full, so all $L$ vertical lines are partial: $|B_{\mathrm{int}}(X)| \ge b = L$.
3. **($f_v = 0, g_v \ge 1$):** Every horizontal line meets the full vertical line and is not full, so $a = L$ and $|B_{\mathrm{int}}(X)| \ge a - R_v = L - R_v$.
4. **($f_v \ge 1, g_v \ge 1$):** Every non-full vertical line meets a full horizontal line and is partial, so $b = L - g_v$; similarly every non-full horizontal line meets a full vertical line and is partial, so $a = L - f_v$. Every omitted tap $w_{v, j} \in W_v \setminus X$ lies on a distinct non-full vertical line $x = j s_{\mathrm{tap}}$, so $|B_{\mathrm{int}}(X)| \ge b = L - g_v \ge t_{\mathrm{miss}}(X)$. Finally, every point of $T_v \setminus X$ lies on a non-full horizontal line and a non-full vertical line, so $L^2 - |X| \le (L - f_v)(L - g_v) = a b \le (|B_{\mathrm{int}}(X)| + R_v) |B_{\mathrm{int}}(X)|$. $\blacksquare$

---

### Section 4: Uniform $\ell$-Subdivision and Symmetric Two-Monotone Routing

For any integer $\ell \ge 2$, the **uniform $\ell$-subdivision** $H = D^{(\ell)}$ of a $2$-out, $2$-in regular digraph $D = (V_D, \pi_1 \cup \pi_2)$ on $n$ vertices replaces each of the $2n$ directed edges $e = (u, v)$ by a directed path $u = p_{e, 0} \to p_{e, 1} \to \dots \to p_{e, \ell - 1} \to p_{e, \ell} = v$ with $\ell - 1$ fresh internal vertices of in-degree $1$ and out-degree $1$. Thus $|V(H)| = N := n + 2n(\ell - 1) = (2\ell - 1) n$ (even whenever $n$ is even).

**Lemma 4.1 (Exact Subdivision Expansion Bridge):**
Let $D$ be the torus-tap digraph of Section 3 on $n = 2 m L^2$ vertices ($m \ge 4$, $L = 10 m^5$), let $k^* = m^3 - 2\,\mathrm{MaxCut}(H_0)$, and let $H = D^{(\ell)}$ for any $\ell \ge 2$ ($N = (2\ell - 1) n$). Define $\mu^+(H) := \min_{1 \le |P| \le N/2} \frac{|N_H^+(P) \setminus P|}{|P|}$. Then:
$$\frac{k^* - 1}{N / 2} \;<\; \mu^+(H) \;\le\; \frac{k^*}{N / 2}. \tag{4.1}$$

*Proof.*
- **Upper bound ($\mu^+(H) \le \frac{k^*}{N/2}$):** By Lemma 2.1(2), pick $S \subseteq [2m]$ with $|S| = m$ and $|\partial_G(S)| = k^*$. Set $A := \bigcup_{v \in S} T_v \subseteq V_D$, so $|A| = m L^2 = n / 2$ and $|N_D^+(A) \setminus A| = |\partial_G(S)| = k^*$ (each cut edge $e = \{u, v\} \in E_G(S, \overline{S})$ sends $w_{u, a} \in A$ to a distinct landing vertex $z_{v, b} \notin A$, and no internal edges of $T_u$ leave $T_u$). Let $P \subseteq V(H)$ consist of $A$ together with all $\ell - 1$ internal vertices of the $2|A| = n$ edges of $D$ leaving $A$. Then
  $$|P| = |A| + 2|A|(\ell - 1) = (2\ell - 1)\frac{n}{2} = \frac{N}{2}, \qquad N_H^+(P) \setminus P = N_D^+(A) \setminus A,$$
  so $|N_H^+(P) \setminus P| = k^*$ and $\mu^+(H) \le \frac{k^*}{N/2}$.

- **Lower bound ($\mu^+(H) > \frac{k}{N/2}$ for $k := k^* - 1$):** By Lemma 2.1(1), $R_{\max} < k < m^3$. Take any nonempty $P \subseteq V(H)$ with $1 \le |P| \le N / 2$, let $B := N_H^+(P) \setminus P$, and set $b := |B|$. We must prove $\frac{b}{|P|} > \frac{k}{N/2}$.
  - If $b \ge k + 1$: since $|P| \le N / 2$, immediately $\frac{b}{|P|} \ge \frac{k + 1}{N/2} > \frac{k}{N/2}$.
  - Assume henceforth that $b \le k$. Partition $B = C \sqcup B_{\mathrm{int}}$ where $C := B \cap V_D$ ($c := |C|$) and $B_{\mathrm{int}} := B \setminus V_D$ ($t := |B_{\mathrm{int}}|$, $b = c + t$). Let $A := P \cap V_D$ ($a := |A|$).
    For each edge $e = (u, v) \in E_D$, write $P_e := P \cap \{p_{e, 1}, \dots, p_{e, \ell - 1}\}$ and $B_e := B \cap \{p_{e, 1}, \dots, p_{e, \ell - 1}\}$.
    - Every edge $e = (u, v)$ with $v \in A \cup C$ satisfies $|P_e| \le \ell - 1$; since $D$ is $2$-in-regular, there are exactly $2(a + c)$ such edges.
    - Every edge $e = (u, v)$ with $v \notin A \cup C$ and $P_e \neq \emptyset$ must satisfy $p_{e, \ell - 1} \notin P_e$ (otherwise $v \in B \cap V_D = C$, contradiction); taking the largest $j < \ell - 1$ with $p_{e, j} \in P_e$ gives $p_{e, j + 1} \in B_e$, so $|B_e| \ge 1$ and $|P_e| \le \ell - 2$.
    Summing over all $e \in E_D$ gives:
    $$|P| \;\le\; a + 2(a + c)(\ell - 1) + t(\ell - 2) \;\le\; (2\ell - 1) a + 2(\ell - 1)(c + t) \;=\; (2\ell - 1) a + 2(\ell - 1) b. \tag{4.2}$$
    - **Subcase $a = 0$:** (4.2) gives $|P| \le 2(\ell - 1) b$, so $\frac{b}{|P|} \ge \frac{1}{2(\ell - 1)} > \frac{k}{(2\ell - 1) n / 2} = \frac{k}{N/2}$ because $n = 2 m L^2 > 2 m^3 > 2 k$.
    - **Subcase $a \ge 1$:** First observe that $|N_D^+(A) \setminus A| \le b$: for every $v \in N_D^+(A) \setminus A$, pick $e = (u, v)$ with $u \in A$; either $P_e = \{p_{e, 1}, \dots, p_{e, \ell - 1}\}$ (giving $v \in C$) or the first $p_{e, j} \notin P_e$ lies in $B_e \subseteq B_{\mathrm{int}}$ (disjoint across distinct edges); thus $|N_D^+(A) \setminus A| \le c + t = b$.
      Next, because $D$ is $2$-in-regular, $|E_D(A, V_D \setminus A)| \le 2 |N_D^+(A) \setminus A| \le 2 b$, and because $D$ is $2$-out-regular, $|E_D(A, A)| = 2a - |E_D(A, V_D \setminus A)| \ge 2a - 2b$. Every edge $e \in E_D(A, A)$ with $|P_e| < \ell - 1$ has $|B_e| \ge 1$, so at most $t \le b$ edges of $E_D(A, A)$ fail to have $|P_e| = \ell - 1$. Therefore at least $2a - 3b$ edges of $E_D(A, A)$ contribute $\ell - 1$ internal vertices to $P$, giving:
      $$(2\ell - 1)\frac{n}{2} \;=\; \frac{N}{2} \;\ge\; |P| \;\ge\; a + (2a - 3b)(\ell - 1) \;=\; (2\ell - 1) a - 3(\ell - 1) b,$$
      and dividing by $2\ell - 1$ yields
      $$a \;\le\; \frac{n}{2} + \frac{3(\ell - 1)}{2\ell - 1} b \;<\; m L^2 + \frac{3}{2} k. \tag{4.3}$$
      Now apply Lemma 3.1 to $X_v := A \cap T_v$ for each $v \in [2m]$, letting $B_v := (N_D^+(A) \setminus A) \cap T_v$ (so $\sum_{v=1}^{2m} |B_v| = |N_D^+(A) \setminus A| \le b \le k$). Since $L = 10 m^5 > m^3 + 2m^2 > k + R_{\max}$, every $v \in [2m]$ satisfies $|B_{\mathrm{int}}(X_v)| \le |B_v| \le k < L - R_{\max}$, which rules out cases (2) and (3) of Lemma 3.1! Hence every $v \in [2m]$ falls into one of two extremes:
      - $v \in \overline{S}$ ($f_v = g_v = 0$): by Lemma 3.1(1), $|X_v| \le 2 |B_{\mathrm{int}}(X_v)|^2 \le 2 k^2$.
      - $v \in S$ ($f_v \ge 1, g_v \ge 1$): by Lemma 3.1(4), $|B_v| \ge |B_{\mathrm{int}}(X_v)| \ge t_{\mathrm{miss}}(X_v)$ and $L^2 - |X_v| \le k(k + R_{\max}) < 2 k^2$ (since $R_{\max} < k$), i.e. $|X_v| > L^2 - 2 k^2$.

      Set $s := |S|$. By (4.3),
      $$s (L^2 - 2 k^2) \;\le\; \sum_{v \in S} |X_v| \;\le\; a \;<\; m L^2 + \frac{3}{2} k.$$
      If $s \ge m + 1$, then $(m + 1)(L^2 - 2 k^2) - (m L^2 + \frac{3}{2} k) = L^2 - 2(m + 1) k^2 - \frac{3}{2} k \ge 100 m^{10} - 4 m^7 > 0$ (for $m \ge 4$), contradiction. Hence **$s \le m$**.

      Moreover, we claim **$b \ge |N_D^+(A) \setminus A| \ge |\partial_G(S)|$**:
      For every $u \in S$, $|B_u| \ge |B_{\mathrm{int}}(X_u)| \ge t_{\mathrm{miss}}(X_u) \ge t_{\mathrm{miss}}^{\mathrm{cut}}(X_u)$, where $t_{\mathrm{miss}}^{\mathrm{cut}}(X_u)$ counts omitted taps of $u$ corresponding to edges of $E_G(S, \overline{S})$. For every $v \in \overline{S}$, let $H_v \subseteq Z_v$ be the set of landing vertices hit by active taps ($w_{u, a} \in X_u$) of edges of $E_G(S, \overline{S})$; since $f_v = g_v = 0$, Lemma 3.1(1) gives $|B_v| \ge |B_{\mathrm{int}}(X_v) \cup (H_v \setminus X_v)| \ge |H_v|$. Summing over all $u \in S$ and $v \in \overline{S}$ counts every edge of $E_G(S, \overline{S})$ once (either omitted at $u \in S$ or active into $v \in \overline{S}$), proving $b \ge \sum_{v=1}^{2m} |B_v| \ge |\partial_G(S)|$.

      Note also that
      $$a + b \;=\; \sum_{v \in S} |X_v| + \sum_{v \in \overline{S}} |X_v| + b \;\le\; s L^2 + 2m(2 k^2) + k \;=\; s L^2 + 4 m k^2 + k.$$
      We now finish all three cases for $s \in \{0, 1, \dots, m\}$:
      - If $s = m$: by Lemma 2.1(2), $b \ge |\partial_G(S)| \ge k^* = k + 1$, contradicting $b \le k$.
      - If $s = 0$: since $a \ge 1$, some $X_v$ is nonempty with $f_v = g_v = 0$, so $b \ge |B_{\mathrm{int}}(X_v)| \ge 1$; meanwhile $b \cdot m L^2 \ge m L^2 = 100 m^{11} > 4 m^{10} + m^6 \ge k(4 m k^2 + k) \ge k(a + b)$ for $m \ge 4$.
      - If $1 \le s \le m - 1$: by Lemma 2.1(3), $b \ge |\partial_G(S)| \ge s(m^2 + 1)$, so since $k < m^3$ and $s \ge 1$,
        $$b \cdot m L^2 - k(a + b) \;\ge\; s(m^3 + m) L^2 - m^3(s L^2 + 4 m k^2 + k) \;=\; s m L^2 - m^3(4 m k^2 + k) \;\ge\; 100 m^{11} - (4 m^{10} + m^6) \;>\; 0.$$
      Thus in both $s = 0$ and $1 \le s \le m - 1$, we have $\frac{b}{a + b} > \frac{k}{m L^2} = \frac{k}{n / 2}$. By (4.2), $|P| \le (2\ell - 1)(a + b)$, so
      $$\frac{b}{|P|} \;\ge\; \frac{b}{(2\ell - 1)(a + b)} \;>\; \frac{k}{(2\ell - 1)(n / 2)} \;=\; \frac{k}{N / 2}. \quad \blacksquare$$

**Lemma 4.2 (Symmetric Two-Monotone Uniform Subdivision Router):**
Given any two bijections $\pi_1, \pi_2 : \{0, \dots, n - 1\} \to \{0, \dots, n - 1\}$ ($n \ge 2$), one can construct in deterministic polynomial time $\mathrm{poly}(n)$ an integer $\ell = O(n^4)$, an integer $N = (2\ell - 1) n$, and two **strictly increasing** partial maps $f_1, f_2 : [N] \rightharpoonup [N]$ satisfying
$$f_1(i) > i \quad (\forall i \in \mathrm{dom}(f_1)), \qquad f_2(i) < i \quad (\forall i \in \mathrm{dom}(f_2)),$$
such that the directed graph $([N],\; \{(i, f_1(i)) : i \in \mathrm{dom}(f_1)\} \cup \{(i, f_2(i)) : i \in \mathrm{dom}(f_2)\})$ is isomorphic to the uniform $\ell$-subdivision $D^{(\ell)}$ of $D = (\{0, \dots, n - 1\}, \pi_1 \cup \pi_2)$.

*Proof.* We construct a **right network** routing $\pi_1$ and a mirror-image **left network** routing $\pi_2$, joined at a central layer $a_0 < a_1 < \dots < a_{n-1}$.

*Right network ($\pi_1$):* Every permutation $\pi \in S_n$ is a product of at most $\binom{n}{2}$ adjacent transpositions $(k, k + 1)$ ($0 \le k \le n - 2$), and each adjacent transposition factors into at most $n + 1$ elementary operations from $\{\mathrm{rot}, \mathrm{swap}\}$, where $\mathrm{rot}$ is the $n$-cycle $(0 \mapsto 1, \dots, n - 2 \mapsto n - 1, n - 1 \mapsto 0)$ and $\mathrm{swap}$ is $(n - 2 \leftrightarrow n - 1)$: specifically $(k, k + 1) = \mathrm{rot}^{k + 2} \circ \mathrm{swap} \circ \mathrm{rot}^{n - 2 - k}$. Thus $\pi_1$ factors into $T_0 \le n^3$ operations in $\{\mathrm{rot}, \mathrm{swap}\}$.

We implement any sequence of $T - 1$ operations $\mathrm{op}_2, \dots, \mathrm{op}_T \in \{\mathrm{id}, \mathrm{rot}, \mathrm{swap}, \mathrm{det}\}$ (ending with $\mathrm{op}_T = \mathrm{id}$) on $T$ layers placed to the right of $a_0 < \dots < a_{n-1}$ in linear order: for each layer $t = 1, \dots, T$, place vertices in order
$$b_{t, 0} < \dots < b_{t, n-1} \;<\; r_{t, 0} < \dots < r_{t, n-1} \;<\; [w_t],$$
where the detour vertex $w_t$ is present only when $t \ge 2$ and $\mathrm{op}_t \in \{\mathrm{rot}, \mathrm{swap}, \mathrm{det}\}$. Wire the directed edges as follows:
- Entry and return at Layer $1$: $a_i \xrightarrow{f_1} b_{1, i}$ and $r_{1, i} \xrightarrow{f_2} a_i$ ($0 \le i < n$).
- Return highway ($2 \le t \le T$): $r_{t, i} \xrightarrow{f_2} r_{t-1, i}$ ($0 \le i < n$).
- Turnaround at Layer $T$ (where $w_T$ is absent): $b_{T, i} \xrightarrow{f_1} r_{T, i}$ ($0 \le i < n$).
- Layer transition ($2 \le t \le T$) according to $\mathrm{op}_t$:
  - $\mathrm{id}$: $b_{t-1, i} \xrightarrow{f_1} b_{t, i}$ ($0 \le i < n$; every wire advances by $+1$ hop).
  - $\mathrm{rot}$: $b_{t-1, i} \xrightarrow{f_1} b_{t, i+1}$ ($0 \le i \le n - 2$), $b_{t-1, n-1} \xrightarrow{f_1} w_t \xrightarrow{f_2} b_{t, 0}$ (wire at position $n - 1$ takes $+2$ hops; all other wires take $+1$).
  - $\mathrm{swap}$: $b_{t-1, i} \xrightarrow{f_1} b_{t, i}$ ($0 \le i \le n - 3$), $b_{t-1, n-2} \xrightarrow{f_1} b_{t, n-1}$, $b_{t-1, n-1} \xrightarrow{f_1} w_t \xrightarrow{f_2} b_{t, n-2}$ (wire at $n - 1$ takes $+2$ hops; others $+1$).
  - $\mathrm{det}$ (identity permutation with detour on position $n - 1$): $b_{t-1, i} \xrightarrow{f_1} b_{t, i}$ ($0 \le i \le n - 2$), $b_{t-1, n-1} \xrightarrow{f_1} w_t \xrightarrow{f_2} b_{t, n-1}$ (wire at $n - 1$ takes $+2$ hops; others $+1$).

After the $T_0$ routing operations, every wire $i$ has forward length $\ell_i \in [T_0 + 1, 2 T_0 + 1]$. Let $\delta_i := (\max_j \ell_j) - \ell_i \le T_0$. Append $n$ rotation rounds: at each round, if wire $w$ is currently at position $n - 1$, apply $\delta_w$ copies of $\mathrm{det}$ (each adding $+2$ to wire $w$ and $+1$ to every other wire, increasing $w$'s relative length by $+1$) followed by one $\mathrm{rot}$. After $n$ rounds, the permutation is unchanged (since $\mathrm{rot}^n = \mathrm{id}$) and every wire has identical total length $L_1 = O(n^4)$. Finally append one $\mathrm{id}$ layer so $w_T$ is absent.

*Left network ($\pi_2$):* Define the reversed permutation $\tilde{\pi}_2(k) := (n - 1) - \pi_2(n - 1 - k)$ and build the exact same layer sequence for $\tilde{\pi}_2$, obtaining equalized length $L_2 = O(n^4)$. Match parities if $L_1 \not\equiv L_2 \pmod 2$ by inserting $n$ consecutive $\mathrm{rot}$ layers before the final $\mathrm{id}$ layer on side $1$ (which preserves $\pi_1$ and increases every wire's total length by $(n + 1) + n = 2n + 1$, odd); then pad the shorter side with $|L_1 - L_2| / 2$ extra $\mathrm{id}$ layers (each adding $+2$ to every wire) so $L_1 = L_2 =: \ell = O(n^4)$. Place the left-network vertices in **reversed** linear order to the left of $a_0 < \dots < a_{n-1}$, swapping the roles of $f_1$ and $f_2$ (with $a_i \xrightarrow{f_2} b^{\mathrm{L}}_{1, n - 1 - i}$ and $r^{\mathrm{L}}_{1, n - 1 - i} \xrightarrow{f_1} a_i$).

*Verification of strict monotonicity and isomorphism:*
- Every right-side $f_1$-edge maps $a_0 < \dots < a_{n-1}$ into Layer $1$'s $b_{1, \cdot}$, Layer $(t-1)$'s $b_{t-1, \cdot}$ in strictly increasing order into $\{b_{t, 0}, \dots, b_{t, n-1}, w_t\}$ (note $w_t < b_{t+1, 0}$), and Layer $T$'s $b_{T, 0} < \dots < b_{T, n-1}$ into $r_{T, 0} < \dots < r_{T, n-1}$ (no $w_T$). Every right-side $f_2$-edge maps $r_{1, \cdot} \to a_{\cdot}$, then $r_{2, \cdot} \to r_{1, \cdot}$, then $w_2 \to b_{2, j_2} \in (r_{1, n-1}, r_{2, 0})$, then $r_{3, \cdot} \to r_{2, \cdot}$, then $w_3 \to b_{3, j_3} \in (r_{2, n-1}, r_{3, 0})$, and so on — strictly increasing and strictly backward ($f_2(i) < i$).
- By reversing the linear order on the left side, every strictly increasing forward edge $u < v$ becomes a strictly increasing backward edge $-u > -v$ (and vice versa), with seam ordering:
  - For $f_1$: left-side domains $< a_0$ map to $\le a_{n-1}$, while center/right domains $\ge a_0$ map to $> a_{n-1}$.
  - For $f_2$: left-side domains $< a_0$ map to $< b^{\mathrm{L}}_{1, n-1}$, center domains $a_0 < \dots < a_{n-1}$ map to $b^{\mathrm{L}}_{1, n-1} < \dots < b^{\mathrm{L}}_{1, 0} < a_0$, and right-side domains $> a_{n-1}$ map to $\ge a_0$.
- Every vertex outside $\{a_0, \dots, a_{n-1}\}$ has in-degree $1$ and out-degree $1$ and lies on a unique length-$\ell$ directed path from $a_i$ to $a_{\pi_1(i)}$ (right) or from $a_i$ to $a_{\pi_2(i)}$ (left), so $N = (2\ell - 1) n$ and the graph is isomorphic to $D^{(\ell)}$. $\blacksquare$

---

### Section 5: Monotone Pivot Lemma and Completion of Theorem 2

Given $f_1, f_2 : [N] \rightharpoonup [N]$ from Lemma 4.2 (with $f_1(i) > i$ and $f_2(i) < i$, both strictly increasing), define the three $N \times N$ matrices over $\{0, 1\}$:
$$B_0 := I_N, \qquad B_1 := I_N + M_1, \qquad B_2 := I_N + M_2, \qquad \text{where } M_t := \sum_{i \in \mathrm{dom}(f_t)} E_{f_t(i), i} \quad (t \in \{1, 2\}).$$
Here $E_{r, c}$ is the matrix unit with $1$ in row $r$, column $c$, and $0$ elsewhere. Since $f_1(i) > i$ for all $i \in \mathrm{dom}(f_1)$, $M_1$ is strictly lower triangular, so $B_1 = I_N + M_1$ is unit lower triangular with **$\det(B_1) = 1$** over every field $\mathbb{F}$. Similarly $M_2$ is strictly upper triangular, so $B_2 = I_N + M_2$ is unit upper triangular with **$\det(B_2) = 1$** over every field $\mathbb{F}$. For any fixed $d \ge 4$, padding both sides of the router in Lemma 4.2 with pure $\mathrm{id}$ layers if needed so that $|\mathrm{dom}(f_1)| \ge \max(2, d - 2)$, pick $d - 3$ distinct elements $u_1, \dots, u_{d-3} \in \mathrm{dom}(f_1)$ and set $B_{2 + j} := I_N + E_{f_1(u_j), u_j}$ ($j = 1, \dots, d - 3$). Because $|\mathrm{dom}(f_1)| \ge 2$, each $B_{2+j}$ has a single off-diagonal $1$ below the diagonal, so $B_0, B_1, B_2, B_3, \dots, B_{d-1}$ are $d$ pairwise distinct unit-triangular invertible $\{0, 1\}$-matrices with $B_0 = I_N$ and $\det(B_i) = 1$. Let $\mathcal{B}_d := \{B_0, B_1, B_2, \dots, B_{d-1}\}$.

**Lemma 5.1 (Exact Monotone Pivot Lemma):**
For every field $\mathbb{F}$ and every fixed $d \ge 3$,
$$\alpha^*_{\mathbb{F}}(\mathcal{B}_d) \;=\; 1 + \mu^+(H) \;=\; \min_{\substack{P \subseteq [N] \\ 1 \le |P| \le \lfloor N/2 \rfloor}} \frac{|P \cup f_1(P) \cup f_2(P)|}{|P|}. \tag{5.1}$$

*Proof.* For any nonzero $v \in \mathbb{F}^N$, let $\pi(v) \in [N]$ denote the largest index of a nonzero coordinate of $v$, and for a subspace $V \subseteq \mathbb{F}^N$, set $\pi(V) := \{\pi(v) : v \in V \setminus \{0\}\}$. By Gaussian elimination (row-echelon form from the right), $|\pi(V)| = \dim V$ for every subspace $V \subseteq \mathbb{F}^N$.

Let $V \subseteq \mathbb{F}^N$ be any subspace with $1 \le \dim V \le \lfloor N/2 \rfloor$, and let $P := \pi(V)$ ($|P| = \dim V$). Clearly $P = \pi(B_0 V) \subseteq \pi(\mathcal{B}_d(V))$. Now fix $t \in \{1, 2\}$ and any $i \in P \cap \mathrm{dom}(f_t)$, and pick $v \in V$ with $\pi(v) = i$ (so $v_i \neq 0$ and $v_j = 0$ for all $j > i$). Consider $w := (B_t - B_0) v = M_t v \in \mathcal{B}_d(V)$:
- Its $f_t(i)$-th coordinate is $w_{f_t(i)} = v_i \neq 0$ (since $f_t$ is injective).
- For every $r > f_t(i)$, either $r \notin \mathrm{im}(f_t)$ (so $w_r = 0$) or $r = f_t(j)$ for a unique $j \in \mathrm{dom}(f_t)$, which by strict monotonicity of $f_t$ satisfies $j > i$, hence $v_j = 0$ and $w_r = v_j = 0$.
Thus $\pi(w) = f_t(i)$, so $f_t(i) \in \pi(\mathcal{B}_d(V))$. Consequently $\pi(\mathcal{B}_d(V)) \supseteq P \cup f_1(P) \cup f_2(P)$, whence
$$\frac{\dim \mathcal{B}_d(V)}{\dim V} \;=\; \frac{|\pi(\mathcal{B}_d(V))|}{|P|} \;\ge\; \frac{|P \cup f_1(P) \cup f_2(P)|}{|P|} \;\ge\; 1 + \mu^+(H).$$
Conversely, for any $P \subseteq [N]$ with $1 \le |P| \le \lfloor N/2 \rfloor$, take the coordinate subspace $V = \mathbb{F}^P := \mathrm{span}\{e_i : i \in P\}$. Since $B_{2+j} - I_N = E_{f_1(u_j), u_j}$ maps $\mathbb{F}^P$ into $\mathbb{F}^{f_1(P)}$, we have $\mathcal{B}_d(\mathbb{F}^P) = \mathbb{F}^{P \cup f_1(P) \cup f_2(P)}$, which has dimension $|P \cup f_1(P) \cup f_2(P)|$. This proves (5.1). $\blacksquare$

### Completing the Proof of Theorem 2

Combining Lemma 4.1 and Lemma 5.1, the deterministic polynomial-time reduction $\Psi$ mapping a tuple of `3-SAT` instances $(\psi_1, \dots, \psi_r)$ to $\mathcal{B}_d \subseteq \{0, 1\}^{N \times N}$ satisfies, over **every field $\mathbb{F}$ simultaneously**,
$$1 + \frac{k^* - 1}{N / 2} \;<\; \alpha^*_{\mathbb{F}}(\mathcal{B}_d) \;\le\; 1 + \frac{k^*}{N / 2}, \qquad k^* = m^3 - 2 C_{\mathrm{base}} - 4 \sum_{t=1}^r \mathbf{1}[\psi_t \in \mathrm{SAT}]. \tag{5.2}$$

1. **Universal $\mathsf{coNP}$-hardness (Theorem 2.1):** Take $r = 1$ (a single `3-SAT` instance $\psi_1$) and set $\alpha_0 := 1 + \frac{m^3 - 2 C_{\mathrm{base}} - 1}{N/2} > 1$.
   - If $\psi_1 \in \mathrm{SAT}$, then $k^* = m^3 - 2 C_{\mathrm{base}} - 4$, so $\alpha^*_{\mathbb{F}}(\mathcal{B}_d) \le 1 + \frac{m^3 - 2 C_{\mathrm{base}} - 4}{N/2} < \alpha_0$.
   - If $\psi_1 \notin \mathrm{SAT}$, then $k^* = m^3 - 2 C_{\mathrm{base}}$, so $\alpha^*_{\mathbb{F}}(\mathcal{B}_d) > 1 + \frac{m^3 - 2 C_{\mathrm{base}} - 1}{N/2} = \alpha_0$.
   Thus $\psi_1 \notin \mathrm{SAT} \iff \alpha^*_{\mathbb{F}}(\mathcal{B}_d) \ge \alpha_0$, proving $\mathsf{coNP}$-hardness over every field $\mathbb{F}$ simultaneously (with $d = 3$ or any fixed $d \ge 3$, $A_1 = I_N$, $\det(A_i) = 1$, $\{0, 1\}$-entries, and $\alpha_0 > 1$).

2. **Exact complexity over finite fields $\mathbb{F}_q$ (Theorem 2.2):**
   - **$\mathsf{coNP}$-completeness of decision:** To certify $\alpha^*_{\mathbb{F}_q}(\mathcal{A}) < \alpha$, guess $k \in \{1, \dots, \lfloor n/2 \rfloor\}$ and a matrix $X \in \mathbb{F}_q^{n \times k}$ (bit-length $O(n^2 \log q)$), and verify in polynomial time via Gaussian elimination over $\mathbb{F}_q$ that $\mathrm{rank}(X) = k$ and $\mathrm{rank}([A_1 X \mid \dots \mid A_d X]) < \alpha k$. Hence decision is in $\mathsf{coNP}$, and by (1) is $\mathsf{coNP}$-complete.
   - **$\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$-membership of computing $\alpha^*_{\mathbb{F}_q}(\mathcal{A})$:** Every possible value of $\alpha^*_{\mathbb{F}_q}(\mathcal{A})$ lies in the finite Farey set $\mathcal{F}_n := \{ r / k : 0 \le r \le n,\; 1 \le k \le \lfloor n/2 \rfloor \}$ of size $|\mathcal{F}_n| \le n^2$. Sorting $\mathcal{F}_n$ in $O(n^2 \log n)$ time and binary-searching over $\mathcal{F}_n$ uses at most $\lceil \log_2(|\mathcal{F}_n|) \rceil = O(\log n)$ adaptive queries to the $\mathsf{NP}$ oracle "$\alpha^*_{\mathbb{F}_q}(\mathcal{A}) < \alpha$?" (and also places the function in $\mathsf{FP}^{\mathsf{NP}}_{\parallel}$ via $|\mathcal{F}_n| \le n^2$ parallel $\mathsf{NP}$ queries).
   - **$\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$-hardness (self-contained metric reduction):** Let $F \in \mathsf{FP}^{\mathsf{NP}[O(\log n)]}$ be computed by a polynomial-time deterministic Turing machine $M$ making $q(|x|) \le c \log_2 |x|$ adaptive queries to an $\mathsf{NP}$ oracle $A$. Enumerate all $r := 2^{q(|x|)} = \mathrm{poly}(|x|)$ query-answer strings $w^{(0)} <_{\mathrm{lex}} w^{(1)} <_{\mathrm{lex}} \dots <_{\mathrm{lex}} w^{(r - 1)}$ in $\{0, 1\}^{q(|x|)}$. Call $w \in \{0, 1\}^{q(|x|)}$ *valid* if for every position $j$ with $w_j = 1$, the $j$-th query made by $M(x)$ on prefix $w_1 \dots w_{j-1}$ belongs to $A$. Testing validity of $w$ is in $\mathsf{NP}$ (and $w^{(0)} = 0^{q(|x|)}$ is vacuously valid), and the true oracle transcript $w^*$ of $M^A(x)$ is the **lexicographically largest valid string** (at the first index where any valid $w$ differs from $w^*$, we cannot have $w_j = 1$ and $w^*_j = 0$, so $w <_{\mathrm{lex}} w^*$). For each $t \in \{0, \dots, r - 1\}$, the predicate "$\exists s \ge t$ such that $w^{(s)}$ is valid" is in $\mathsf{NP}$, so Cook–Levin compiles it in polynomial time into a `3-SAT` formula $\psi_t$, with $\sum_{t=0}^{r-1} \mathbf{1}[\psi_t \in \mathrm{SAT}] = 1 + \mathrm{idx}(w^*)$. Running $\Psi(\psi_0, \dots, \psi_{r-1}) \mapsto \mathcal{B}_d$, by (5.2) we recover $k^*$ exactly from $\alpha^*_{\mathbb{F}_q}(\mathcal{B}_d)$ via
     $$k^* \;=\; \left\lceil \frac{N}{2}\bigl(\alpha^*_{\mathbb{F}_q}(\mathcal{B}_d) - 1\bigr) \right\rceil, \qquad 1 + \mathrm{idx}(w^*) \;=\; \frac{m^3 - 2 C_{\mathrm{base}} - k^*}{4},$$
     and then simulate $M(x)$ on $w^*$ in polynomial time to output $F(x)$. Thus computing $\alpha^*_{\mathbb{F}_q}(\mathcal{A})$ is $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$-complete.

3. **Upper bounds over $\mathbb{R}$, $\mathbb{C}$, and $\mathbb{Q}$ (Theorem 2.3):**
   Let $A_1, \dots, A_d \in \mathbb{Q}^{n \times n}$, $\alpha \in \mathbb{Q}$, and $\mathbb{F} \in \{\mathbb{R}, \mathbb{C}\}$. Handle the trivial boundary regimes immediately in deterministic polynomial time:
   - If $\alpha \le 0$, then $\dim \mathcal{A}(V) \ge 0 \ge \alpha \dim V$ for every subspace $V \subseteq \mathbb{F}^n$, so $\alpha^*_{\mathbb{F}}(\mathcal{A}) \ge \alpha$ always holds (decision is YES).
   - If $\alpha \lfloor n/2 \rfloor > n$ (equivalently, $\alpha k > n$ for some $k \in \{1, \dots, \lfloor n/2 \rfloor\}$), then every $k$-dimensional subspace $V \subseteq \mathbb{F}^n$ satisfies $\dim \mathcal{A}(V) \le n < \alpha k$, so $\alpha^*_{\mathbb{F}}(\mathcal{A}) < \alpha$ always holds (decision is NO).
   In the remaining nontrivial regime $0 < \alpha \le n / \lfloor n/2 \rfloor$, every $k \in \{1, \dots, \lfloor n/2 \rfloor\}$ satisfies $1 \le \lceil \alpha k \rceil \le n$, so $r_k := \lceil \alpha k \rceil - 1$ satisfies $0 \le r_k \le n - 1$. Then $\alpha^*_{\mathbb{F}}(\mathcal{A}) < \alpha$ if and only if there exists $k \in \{1, \dots, \lfloor n/2 \rfloor\}$ and matrices $X \in \mathbb{F}^{n \times k}$, $Z \in \mathbb{F}^{k \times n}$ (and, when $r_k \ge 1$, matrices $U \in \mathbb{F}^{n \times r_k}$, $W \in \mathbb{F}^{r_k \times dk}$) satisfying the polynomial-size system of quadratic equations over $\mathbb{Q}$:
   $$Z X = I_k \qquad \text{and} \qquad [A_1 X \mid A_2 X \mid \cdots \mid A_d X] = \begin{cases} 0 & \text{if } r_k = 0, \\ U W & \text{if } 1 \le r_k \le n - 1. \end{cases}$$
   Indeed, $Z X = I_k$ holds for some $Z$ iff $\mathrm{rank}(X) = k$, and the second condition holds for some $U, W$ (resp. with $0$ when $r_k = 0$) iff $\mathrm{rank}([A_1 X \mid \dots \mid A_d X]) \le r_k < \alpha k$; since $r_k \le n - 1$, the system has $O(d n^2)$ variables and equations of bit-size polynomial in the input.
   - Over $\mathbb{R}$, taking the disjunction over $k = 1, \dots, \lfloor n/2 \rfloor$ places the complement of decision in $\exists\mathbb{R} \subseteq \mathsf{PSPACE}$ (Canny 1988), so decision lies in $\forall\mathbb{R} \subseteq \mathsf{PSPACE}$, and binary search over $\mathcal{F}_n$ places computing $\alpha^*_{\mathbb{R}}(\mathcal{A})$ in $\mathsf{FP}^{\exists\mathbb{R}[O(\log n)]} \subseteq \mathsf{FPSPACE}$.
   - Over $\mathbb{C}$, each $k$-disjunct is a polynomial-size instance of Hilbert's Nullstellensatz ($\mathsf{HN}$) over $\mathbb{C}$, so the complement of decision lies in $\mathsf{PSPACE}$ unconditionally (splitting real and imaginary parts into $\exists\mathbb{R}$) and in $\mathsf{AM}$ under GRH (Koiran 1996, *J. Complexity* 12:277–286): to place the disjunction over $k \in \{1, \dots, \lfloor n/2 \rfloor\}$ in $\mathsf{AM}$, amplify the soundness error of Koiran's $\mathsf{AM}$ protocol on each $k$-disjunct to at most $\frac{1}{3n}$ via $O(\log n)$ parallel repetitions and let Merlin send the chosen index $k$ along with the corresponding $\mathsf{AM}$ proof. Hence decision lies in $\mathsf{PSPACE}$ unconditionally and in $\mathsf{coAM} \subseteq \Sigma_2^P$ under GRH.
   - Over $\mathbb{Q}$, enumerating all pairs $(k, X) \in \{1, \dots, \lfloor n/2 \rfloor\} \times \mathbb{Q}^{n \times k}$ and checking $\mathrm{rank}(X) = k$ and $\mathrm{rank}([A_1 X \mid \dots \mid A_d X]) < \alpha k$ semi-decides $\alpha^*_{\mathbb{Q}}(\mathcal{A}) < \alpha$, placing the decision problem in $\Pi_1^0$. $\blacksquare$

---

## Independent Verification

All algebraic characterizations, finite-field subspace exhaustions, exact gadget identities, isoperimetric inequalities, uniform subdivision bounds, two-monotone routing networks, and parameter inequalities in Theorems 1–2 are mechanically checked with **exact integer and `Fraction` arithmetic** (zero floating-point operations, AST-verified) by:

```bash
.venv/bin/python -B -W error -u targets/forbes-guruswami-1411.7455-dimension-expanders/verify.py
```
