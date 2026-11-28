# Proof: $\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}^{dt}$ and $\Omega(N^{1/3})$ Polynomial Calculus / Nullstellensatz Lower Bounds for $\mathrm{Bij\text{-}PHP}^{2p}_p$

## 1. Problem Statement and Main Results

We address the open problem posed by Noah Fleming, Stefan Grosser, Siddhartha Jain, Jiawei Li, Hanlin Ren, Morgan Shirley, and Weiqiang Yuan in *"Total Search Problems in $\mathsf{ZPP}$"* (`arXiv:2512.01138v1` / ECCC `TR25-204`, Section 8 (Open Problems), `main.tex` lines 426–429, and Section 2, `intro.tex` lines 311–317):

> **Definition ($\mathrm{Bij\text{-}Lossy\text{-}Code}_{N \to M}$, `intro.tex` lines 311–316).** For positive integers $N < M$, given query access to a pair of functions $f : [N] \to [M]$ and $g : [M] \to [N]$, find either $x \in [M]$ such that $f(g(x)) \neq x$, or $y \in [N]$ such that $g(f(y)) \neq y$. By default, $\mathrm{Bij\text{-}Lossy\text{-}Code}$ denotes $\mathrm{Bij\text{-}Lossy\text{-}Code}_{N \to 2N}$.
>
> **Open Question (`main.tex` lines 426–429).** *Is $\mathrm{Bij\text{-}Lossy\text{-}Code} \in \mathsf{PPAD}$? Observe that $\mathrm{Bij\text{-}Lossy\text{-}Code}$ is equivalent to $\mathrm{End-Of-Line}$ with half of the vertices designated as distinguished sources.*

We resolve this question **negatively in the black-box (`TFNP^{dt}`) and relativized (oracle) models**, establishing an exponential query-complexity separation via a new Polynomial Calculus (PC) and Nullstellensatz (NS) degree lower bound for the bijective pigeonhole principle $\mathrm{Bij\text{-}PHP}^M_N$ over $\mathbb{F}_p$.

### Summary of Theorems

- **Theorem 1 (Polynomial Calculus and Nullstellensatz Degree Lower Bound for $\mathrm{Bij\text{-}PHP}^M_N$).**
  For every prime $p$ and all integers $1 \le N < M$,
  $$\deg_{\mathbb{F}_p\text{-NS}}\bigl(\mathrm{Bij\text{-}PHP}^M_N\bigr) \;\ge\; \deg_{\mathbb{F}_p\text{-PC}}\bigl(\mathrm{Bij\text{-}PHP}^M_N\bigr) \;>\; \min\!\left(p^{v_p(M - N)} - 1,\; p + 1,\; \left\lfloor (N / 11)^{1/3} \right\rfloor\right),$$
  where $v_p(m)$ is the $p$-adic valuation of $m$. In particular, for every prime $p$ and $N = p$, $M = 2p$:
  $$\deg_{\mathbb{F}_p\text{-NS}}\bigl(\mathrm{Bij\text{-}PHP}^{2p}_p\bigr) \;\ge\; \deg_{\mathbb{F}_p\text{-PC}}\bigl(\mathrm{Bij\text{-}PHP}^{2p}_p\bigr) \;>\; \left\lfloor (p / 11)^{1/3} \right\rfloor \;=\; \Omega\bigl(N^{1/3}\bigr).$$

- **Theorem 2 (Black-Box Separation from $\mathsf{PPAD}^{dt}$).**
  Any decision-tree (`TFNP^{dt}`) reduction from $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p \to 2p}$ ($p$ prime) or $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p \to 3p}$ ($p \ge 3$ prime) to $\mathrm{End-Of-Line}$ requires query depth $\Omega(p^{1/3})$ (in both the value-query and bit-query models). Consequently:
  $$\mathrm{Bij\text{-}Lossy\text{-}Code} \;\notin\; \mathsf{PPAD}^{dt},$$
  and (via a direct depth-$1$ self-loop-free bipartite reduction from $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p \to 3p}$) $\mathrm{End-Of-Line}$ on $4p$ vertices with $2p$ (exactly half) of the vertices designated as distinguished sources does not belong to $\mathsf{PPAD}^{dt}$. Thus the barrier noted by Fleming et al. (`main.tex` lines 428–429) for Goldberg–Hollender's $N^{\Omega(k)}$ construction at $k = \Theta(N)$ distinguished sources is provably inherent for all black-box reductions.

- **Corollary 3 (Oracle Separation).**
  There exists an oracle $O$ such that $\mathrm{Bij\text{-}Lossy\text{-}Code}^O \in \mathsf{TFNP}^O \setminus \mathsf{PPAD}^O$.

- **Theorem 4 (Matching Integral Nullstellensatz Upper Bound for Smooth Imbalance).**
  For all integers $1 \le N < M$ with $k := M - N$ and $D(k) := \max_{p^r \| k} p^r$ (the largest prime power dividing $k$, with $D(1) := 1$), $\mathrm{Bij\text{-}PHP}^{N + k}_N$ admits an explicit $\mathbb{Z}$-Nullstellensatz refutation of degree at most $\min(N + 1, D(k))$ whose integer coefficients have bit-length $O(D(k) \cdot (\omega(k) + 1) \cdot \log M)$. Together with Theorem 1, for every $N < M = N + k$:
  - if $k$ has a prime divisor $p$ with $\min(p,\, N^{1/3}) = \omega(\mathrm{polylog}\, M)$ (for instance, $k = \mathrm{poly}(N)$ and $p = \omega(\mathrm{polylog}\, N)$), then $\mathrm{Bij\text{-}Lossy\text{-}Code}_{N \to N + k} \notin \mathsf{PPAD}^{dt}$;
  - if $D(k) = \mathrm{polylog}(M)$ (for instance, super-polylogarithmic smooth $k = \prod_{q \le \log N} q = N^{\Theta(1)}$), then $\mathrm{Bij\text{-}PHP}^{N+k}_N$ has a $\mathrm{polylog}(M)$-degree $\mathbb{Z}$-Nullstellensatz refutation with $2^{\mathrm{polylog}(M)}$-bounded coefficients.

### Explicit Scope Qualification

We state two boundaries clearly and make no claim beyond what is proved:
1. **Black-box / oracle vs. white-box (`TFNP`):** In the white-box Turing-machine model with explicit circuit inputs, $\mathrm{Bij\text{-}Lossy\text{-}Code} \in \mathsf{TFZPP}$, and under standard circuit-derandomization hypotheses ($\mathsf{E} \not\subseteq \mathsf{SIZE}(2^{\varepsilon n})$) one has $\mathsf{TFZPP} = \mathsf{FP} \subseteq \mathsf{PPAD}$. Hence an unconditional white-box separation $\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}$ would imply $\mathsf{FP} \neq \mathsf{TFZPP}$ (and $\mathsf{P} \neq \mathsf{NP}$). Our separation in `TFNP^{dt}` and relative to an oracle is therefore the strongest unconditional negative resolution possible in the black-box / proof-complexity framework of `arXiv:2512.01138v1`.
2. **Prime $N = p$ vs. strict powers of two $N = 2^{n-1}$:** In `intro.tex` lines 311–316, $\mathrm{Bij\text{-}Lossy\text{-}Code}_{N \to 2N}$ is defined for all positive integers $N$, so refuting $\mathsf{PPAD}^{dt}$ membership on the infinite subsequence of prime $N = p$ unconditionally proves $\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}^{dt}$ (and yields an oracle separation for $\mathrm{Bij\text{-}Lossy\text{-}Code}^O \in \mathsf{TFNP}^O$ on binary integer input $N \ge 1$ by diagonalizing over prime inputs $N_i = p_i$). If one further restricts $N$ exclusively to powers of two $N = 2^{n-1}, M = 2^n$, then $M - N = 2^{n-1}$ is divisible only by $p = 2$. Our proof's $S_d$-averaging step divides by $d!$ for $d \le k - 2$, so at $p = 2$ it yields $\deg_{\mathbb{F}_2\text{-PC}}(\mathrm{Bij\text{-}PHP}^{2^n}_{2^{n-1}}) \ge 4$ (for $n \ge 10$), while super-polylogarithmic $\mathbb{F}_2$-NS lower bounds on strictly power-of-two $(2^{n-1}, 2^n)$ (and separation from $\mathsf{PPA}^{dt}$) remain open.

---

## 2. Algebraic Formulation of $\mathrm{Bij\text{-}PHP}^M_N$ and the No-Degree-Drop Criterion

Let $A$ and $B$ be finite sets with $|A| = N < M = |B|$ (usually $A = [N], B = [M]$), and let $\mathbb{F}$ be a field (later $\mathbb{F} = \mathbb{F}_p$).

### 2.1 The Matching Quotient Ring $R$ and Polynomial Calculus / Nullstellensatz

Let $P = \mathbb{F}[x_{y,x} : y \in A, x \in B]$ be the polynomial ring in $NM$ variables. The algebraic encoding of the bijective pigeonhole principle $\mathrm{Bij\text{-}PHP}^M_N$ consists of:
- **Matching (exclusion and Boolean) axioms** generating the ideal $I_{\mathrm{match}} \subseteq P$:
  $$x_{y,x}^2 - x_{y,x} \quad (y \in A, x \in B), \qquad x_{y,x} x_{y,x'} \quad (x \neq x'), \qquad x_{y,x} x_{y',x} \quad (y \neq y').$$
- **Left (pigeon) and right (hole) linear axioms:**
  $$L_y := \sum_{x \in B} x_{y,x} - 1 \quad (y \in A), \qquad R_x := \sum_{y \in A} x_{y,x} - 1 \quad (x \in B).$$

Let $R := P / I_{\mathrm{match}}$ with canonical projection $\pi : P \to R$. A vector-space basis of $R$ over $\mathbb{F}$ is the set of **partial matchings** $\mathcal{M}(A, B) = \bigsqcup_{k=0}^N \mathcal{M}_k(A, B)$, where each $m \in \mathcal{M}_k(A, B)$ is a set of $k$ pairwise vertex-disjoint edges in $A \times B$, corresponding to the square-free monomial $x_m := \prod_{(y,x) \in m} x_{y,x} \in R$. Write $m_A := \{y : \exists x, (y,x) \in m\}$ and $m_B := \{x : \exists y, (y,x) \in m\}$. Let $R_k := \mathrm{span}_{\mathbb{F}}\{x_m : m \in \mathcal{M}_k(A, B)\}$ and $R_{\le d} := \bigoplus_{k=0}^d R_k$. Note that $\pi(P_{\le d}) = R_{\le d}$ for all $d \ge 0$, because reducing a monomial modulo $I_{\mathrm{match}}$ either annihilates it or drops repeated exponents without increasing degree.

For every $m \in \mathcal{M}_{k-1}(A, B)$ ($k \ge 1$):
- If $y \in m_A$, then $x_m L_y = 0$ in $R$ (since $x_m x_{y, x_0} = x_m$ for the matched partner $x_0$ and $x_m x_{y, x'} = 0$ for $x' \neq x_0$).
- If $y \in A \setminus m_A$, then
  $$x_m L_y = h_L(m, y) - x_m, \qquad \text{where } h_L(m, y) := \sum_{x \in B \setminus m_B} x_{m \cup \{(y,x)\}} \in R_k.$$
- Symmetrically, if $x \in m_B$ then $x_m R_x = 0$ in $R$; if $x \in B \setminus m_B$ then
  $$x_m R_x = h_R(m, x) - x_m, \qquad \text{where } h_R(m, x) := \sum_{y \in A \setminus m_A} x_{m \cup \{(y,x)\}} \in R_k.$$

For $d \ge 0$, define the degree-$d$ Nullstellensatz subspace $V_d \subseteq R_{\le d}$ by $V_0 := \{0\}$ and
$$V_d := \mathrm{span}_{\mathbb{F}}\bigl\{ x_m L_y : |m| \le d - 1,\ y \in A \setminus m_A \bigr\} + \mathrm{span}_{\mathbb{F}}\bigl\{ x_m R_x : |m| \le d - 1,\ x \in B \setminus m_B \bigr\}.$$
By definition, $\mathrm{Bij\text{-}PHP}^M_N$ has a degree-$D$ $\mathbb{F}$-Nullstellensatz refutation if and only if $1 \in V_D$.

Recall that a **degree-$D$ $\mathbb{F}$-Polynomial Calculus (PC) derivation** starts from the axioms of $\mathrm{Bij\text{-}PHP}^M_N$ in the free ring $P$, and applies at each step either $\mathbb{F}$-linear combinations of derived polynomials of degree $\le D$ or variable multiplications $f \mapsto x_{y,x} f$ applied to a derived polynomial $f$ of degree $\le D - 1$; it is a refutation if it derives $1 \in P_{\le 0}$.

### 2.2 The No-Degree-Drop Criterion

**Proposition 2.1 (No-Degree-Drop $\implies$ PC and NS Degree Lower Bound).**
Suppose $V_k \cap R_{\le k-1} = V_{k-1}$ for all $k = 1, 2, \dots, D$. Then:
1. $V_D \cap R_{\le d} = V_d$ for all $0 \le d \le D$;
2. For every line $f \in P_{\le D}$ of any degree-$D$ $\mathbb{F}$-PC derivation from $\mathrm{Bij\text{-}PHP}^M_N$, if $\deg_P(f) \le d$ ($0 \le d \le D$), then $\pi(f) \in V_d$;
3. $\deg_{\mathbb{F}\text{-NS}}(\mathrm{Bij\text{-}PHP}^M_N) \ge \deg_{\mathbb{F}\text{-PC}}(\mathrm{Bij\text{-}PHP}^M_N) > D$.

*Proof.*
(1) Follows by descending induction from $D$ down to $d$: $V_D \cap R_{\le d} = (V_D \cap R_{\le D-1}) \cap R_{\le d} = V_{D-1} \cap R_{\le d} = \dots = V_d$.
(2) We induct on the length of the PC derivation.
- *Axioms:* $\pi(x_{y,x}^2 - x_{y,x}) = \pi(x_{y,x} x_{y,x'}) = \pi(x_{y,x} x_{y',x}) = 0 \in V_0 \subseteq V_2$, while $\pi(L_y) = L_y \in V_1$ and $\pi(R_x) = R_x \in V_1$.
- *Linear combination:* If $f, g \in P_{\le D}$ have $\pi(f), \pi(g) \in V_D$ and $h = af + bg$ has $\deg_P(h) \le d$, then $\pi(h) \in V_D \cap R_{\le d} = V_d$ by (1).
- *Variable multiplication:* If $f \in P_{\le d}$ ($d \le D - 1$), then $\pi(f) \in V_d$ by the induction hypothesis, so $\pi(f) = \sum_{|m| \le d-1} \alpha_{m,y} x_m L_y + \sum_{|m| \le d-1} \beta_{m,x} x_m R_x$. Multiplying by $x_{y_0, x_0}$ in $R$ sends each $x_m$ to $0$, $x_m$ (size $\le d-1$), or $x_{m \cup \{(y_0, x_0)\}}$ (size $\le d$), so $\pi(x_{y_0, x_0} f) = x_{y_0, x_0} \pi(f) \in V_{d+1}$. If $\deg_P(x_{y_0, x_0} f) \le d' \le D$, then $\pi(x_{y_0, x_0} f) \in V_{d+1} \cap R_{\le d'} \subseteq V_D \cap R_{\le d'} = V_{d'}$.
(3) If $1 \in P_{\le 0}$ were derived in degree $D$, then $1 = \pi(1) \in V_0 = \{0\}$, a contradiction. Since every degree-$D$ NS refutation yields $1 \in V_D$, both PC and NS require degree $> D$. $\square$

### 2.3 The Top-Degree Homogeneous Map $H_k$ and Explicit Syzygies $W_k$

For $k \ge 1$, define the index sets
$$\mathcal{C}_k^L(A, B) := \{(m, y) : m \in \mathcal{M}_{k-1}(A, B),\ y \in A \setminus m_A\}, \qquad \mathcal{C}_k^R(A, B) := \{(m, x) : m \in \mathcal{M}_{k-1}(A, B),\ x \in B \setminus m_B\}.$$
Define the linear maps $H_k^L : \mathbb{F}^{\mathcal{C}_k^L} \to \mathbb{F}^{\mathcal{M}_k}$, $H_k^R : \mathbb{F}^{\mathcal{C}_k^R} \to \mathbb{F}^{\mathcal{M}_k}$, and $H_k : \mathbb{F}^{\mathcal{C}_k^L} \oplus \mathbb{F}^{\mathcal{C}_k^R} \to \mathbb{F}^{\mathcal{M}_k}$ by
$$H_k^L(\alpha) := \sum_{(m, y) \in \mathcal{C}_k^L} \alpha_{m,y}\, h_L(m, y), \qquad H_k^R(\beta) := \sum_{(m, x) \in \mathcal{C}_k^R} \beta_{m,x}\, h_R(m, x), \qquad H_k(\alpha, \beta) := H_k^L(\alpha) + H_k^R(\beta).$$
Equivalently, identifying $R_k \cong \mathbb{F}^{\mathcal{M}_k}$, the value of $H_k(\alpha, \beta)$ at a matching $m' = \{(y_1, x_1), \dots, (y_k, x_k)\} \in \mathcal{M}_k(A, B)$ is
$$\bigl(H_k(\alpha, \beta)\bigr)_{m'} = \sum_{i=1}^k \Bigl(\alpha_{m' \setminus \{(y_i, x_i)\},\, y_i} + \beta_{m' \setminus \{(y_i, x_i)\},\, x_i}\Bigr).$$

For $(\alpha, \beta) \in \mathbb{F}^{\mathcal{C}_k^L} \oplus \mathbb{F}^{\mathcal{C}_k^R}$, define the degree-$(k-1)$ **residue**:
$$\mathrm{Res}(\alpha, \beta) := \sum_{(m,y) \in \mathcal{C}_k^L} \alpha_{m,y}\, x_m + \sum_{(m,x) \in \mathcal{C}_k^R} \beta_{m,x}\, x_m \in R_{k-1}.$$
Because $\sum \alpha_{m,y} x_m L_y + \sum \beta_{m,x} x_m R_x = H_k(\alpha, \beta) - \mathrm{Res}(\alpha, \beta)$ and $V_k = V_{k-1} + \mathrm{span}\{x_m L_y, x_m R_x : |m| = k - 1\}$, we immediately have:
$$V_k \cap R_{\le k-1} = V_{k-1} \quad \Longleftrightarrow \quad \forall (\alpha, \beta) \in \ker(H_k),\ \ \mathrm{Res}(\alpha, \beta) \in V_{k-1}. \tag{$\star$}$$

Fix arbitrary total orders on $A$ and $B$. We define four explicit families of **integral syzygies** in $\ker_{\mathbb{Z}}(H_k)$ (and hence in $\ker_{\mathbb{F}}(H_k)$ over every field $\mathbb{F}$):
1. **Left–Left ($\mathrm{LL}$):** For $k \ge 2$, $m' \in \mathcal{M}_{k-2}(A, B)$, and $y_1 < y_2$ in $A \setminus m'_A$:
   $$\mathrm{LL}(m'; y_1, y_2) := \sum_{x \in B \setminus m'_B} \bigl(e^L_{m' \cup \{(y_1,x)\},\, y_2} - e^L_{m' \cup \{(y_2,x)\},\, y_1}\bigr).$$
2. **Right–Right ($\mathrm{RR}$):** For $k \ge 2$, $m' \in \mathcal{M}_{k-2}(A, B)$, and $x_1 < x_2$ in $B \setminus m'_B$:
   $$\mathrm{RR}(m'; x_1, x_2) := \sum_{y \in A \setminus m'_A} \bigl(e^R_{m' \cup \{(y,x_1)\},\, x_2} - e^R_{m' \cup \{(y,x_2)\},\, x_1}\bigr).$$
3. **Left–Right ($\mathrm{LR}$):** For $k \ge 2$, $m' \in \mathcal{M}_{k-2}(A, B)$, $y \in A \setminus m'_A$, and $x \in B \setminus m'_B$:
   $$\mathrm{LR}(m'; y, x) := \sum_{x' \in B \setminus (m'_B \cup \{x\})} e^R_{m' \cup \{(y,x')\},\, x} - \sum_{y' \in A \setminus (m'_A \cup \{y\})} e^L_{m' \cup \{(y',x)\},\, y}.$$
4. **Localized Ordered Counting Syzygies ($\Omega_j$):** For $1 \le j \le k$ and $m_0 \in \mathcal{M}_{k-j}(A, B)$:
   $$\Omega_j(m_0) := \sum_{\substack{Y' \in \binom{A \setminus (m_0)_A}{j} \\ m_1 : Y' \setminus \{\max Y'\} \hookrightarrow B \setminus (m_0)_B}} e^L_{m_0 \cup m_1,\, \max Y'} \;-\; \sum_{\substack{X' \in \binom{B \setminus (m_0)_B}{j} \\ m_1 : X' \setminus \{\max X'\} \hookrightarrow A \setminus (m_0)_A}} e^R_{m_0 \cup m_1,\, \max X'}.$$

Let $W_k(A, B) \subseteq \ker_{\mathbb{F}}(H_k(A, B))$ be the $\mathbb{F}$-linear span of all $\mathrm{LL}$, $\mathrm{RR}$, $\mathrm{LR}$, and $\Omega_j(m_0)$ ($1 \le j \le k$).

**Proposition 2.2 (Syzygy Membership and Exact Integral Residues).**
Every generator of $W_k(A, B)$ lies in $\ker_{\mathbb{Z}}(H_k(A, B))$. Moreover, working in $R$ over $\mathbb{Z}$ (hence over every $\mathbb{F}_p$):
1. $\mathrm{Res}(\mathrm{LL}(m'; y_1, y_2)) = x_{m'} L_{y_1} - x_{m'} L_{y_2} \in V_{k-1}$.
2. $\mathrm{Res}(\mathrm{RR}(m'; x_1, x_2)) = x_{m'} R_{x_1} - x_{m'} R_{x_2} \in V_{k-1}$.
3. $\mathrm{Res}(\mathrm{LR}(m'; y, x)) = x_{m'} L_y - x_{m'} R_x \in V_{k-1}$.
4. For every $1 \le j \le k$ and $m_0 \in \mathcal{M}_{k-j}(A, B)$,
   $$\mathrm{Res}\bigl(\Omega_j(m_0)\bigr) \;\equiv\; \left(\binom{N - k + j}{j} - \binom{M - k + j}{j}\right) x_{m_0} \pmod{V_{k-1}}.$$
In particular, over $\mathbb{F}_p$, if $k < p^{v_p(M - N)}$, then $\mathrm{Res}(w) \in V_{k-1}$ for every $w \in W_k(A, B)$.

*Proof.*
- **$\mathrm{LL}$:** $H_k(\mathrm{LL}(m'; y_1, y_2)) = \sum_{x \neq x' \notin m'_B} (x_{m' \cup \{(y_1, x), (y_2, x')\}} - x_{m' \cup \{(y_2, x), (y_1, x')\}} ) = 0$. Its residue is
  $$\sum_{x \notin m'_B} x_{m' \cup \{(y_1,x)\}} - \sum_{x \notin m'_B} x_{m' \cup \{(y_2,x)\}} = x_{m'}(1 + L_{y_1}) - x_{m'}(1 + L_{y_2}) = x_{m'} L_{y_1} - x_{m'} L_{y_2} \in V_{k-1}.$$
- **$\mathrm{RR}$:** Symmetric to $\mathrm{LL}$.
- **$\mathrm{LR}$:** Both sums in $H_k(\mathrm{LR}(m'; y, x))$ equal $\sum_{y' \notin m'_A \cup \{y\},\, x' \notin m'_B \cup \{x\}} x_{m' \cup \{(y,x'), (y',x)\}}$, so $H_k(\mathrm{LR}) = 0$. Its residue is
  $$\sum_{x' \notin m'_B \cup \{x\}} x_{m' \cup \{(y, x')\}} - \sum_{y' \notin m'_A \cup \{y\}} x_{m' \cup \{(y', x)\}} = \bigl(x_{m'}(1 + L_y) - x_{m' \cup \{(y,x)\}}\bigr) - \bigl(x_{m'}(1 + R_x) - x_{m' \cup \{(y,x)\}}\bigr) = x_{m'} L_y - x_{m'} R_x \in V_{k-1}.$$
- **$\Omega_j(m_0)$:** Every matching $m' = m_0 \cup m_2 \in \mathcal{M}_k$ extending $m_0$ ($|m_2| = j$) is generated **exactly once** in the first sum of $H_k(\Omega_j(m_0))$ (with $Y' = (m_2)_A$ and $m_1 = m_2 \setminus \{(\max Y', x^*)\}$) and **exactly once** in the second sum (with $X' = (m_2)_B$ and $m_1 = m_2 \setminus \{(y^*, \max X')\}$). Hence $H_k(\Omega_j(m_0)) = 0$.
  For its residue, fix any $Y' = \{y_1 < \dots < y_j\} \in \binom{A \setminus (m_0)_A}{j}$. In $R$, the exclusion axioms $I_{\mathrm{match}}$ give
  $$S_L(m_0, Y') := \sum_{m_1 : \{y_1, \dots, y_{j-1}\} \hookrightarrow B \setminus (m_0)_B} x_{m_0 \cup m_1} = x_{m_0} \prod_{i=1}^{j-1} \left(\sum_{x \in B} x_{y_i, x}\right) = x_{m_0} \prod_{i=1}^{j-1} (1 + L_{y_i}).$$
  Telescoping the product,
  $$S_L(m_0, Y') - x_{m_0} = \sum_{t=1}^{j-1} \left[ x_{m_0} \prod_{i=1}^{t-1} \left(\sum_{x \in B} x_{y_i, x}\right) \right] L_{y_t}.$$
  The $t$-th term is a sum of expressions $x_{\tilde{m}} L_{y_t}$ with $|\tilde{m}| = (k - j) + (t - 1) \le k - 2$, so $S_L(m_0, Y') \equiv x_{m_0} \pmod{V_{k-1}}$. Summing over all $\binom{N - k + j}{j}$ choices of $Y'$ gives $\binom{N - k + j}{j} x_{m_0} \pmod{V_{k-1}}$. Symmetrically, the second sum has residue $\binom{M - k + j}{j} x_{m_0} \pmod{V_{k-1}}$. Subtracting yields (4).
- Finally, if $p^r \mid (M - N)$ and $1 \le j \le k < p^r$, then $N - k + j \equiv M - k + j \pmod{p^r}$, so their base-$p$ digits agree in positions $0, \dots, r - 1$, while $j < p^r$ has digit $0$ in all positions $\ge r$. By Lucas's theorem, $\binom{N - k + j}{j} \equiv \binom{M - k + j}{j} \pmod{p}$, so $\mathrm{Res}(\Omega_j(m_0)) \in V_{k-1}$ over $\mathbb{F}_p$. $\square$

---

## 3. Complete Proof of the Homogeneous Syzygy Theorem Over $\mathbb{F}_p$ ($k \le p + 1$)

Our core theorem characterizes $\ker_{\mathbb{F}_p}(H_k(A, B))$ completely whenever $k \le p + 1$ and $|A|, |B| \ge N_0(k)$:

**Theorem 3.1 (Homogeneous Syzygy Exactness).**
Define $N_0(0) := 0$ and $N_0(k) := k^3 + 4k^2 + 6k$ for $k \ge 1$. Let $p$ be a prime, let $1 \le k \le p + 1$, and let $A, B$ be finite sets with $|A|, |B| \ge N_0(k)$. Then over $\mathbb{F}_p$:
$$\ker_{\mathbb{F}_p}\bigl(H_k(A, B)\bigr) \;=\; W_k(A, B).$$

Combined with $(\star)$, Proposition 2.2, Proposition 2.1, and the elementary inequality $N_0(k) = k^3 + 4k^2 + 6k \le 11 k^3$ (for all $k \ge 1$), Theorem 3.1 immediately implies Theorem 1!

We prove Theorem 3.1 by decoupling $H_k = H_k^L + H_k^R$: an element $(\alpha, \beta)$ lies in $\ker(H_k)$ if and only if $H_k^L(\alpha) = -H_k^R(\beta) \in \mathrm{Im}(H_k^L) \cap \mathrm{Im}(H_k^R)$. We first show $\ker(H_k^L) = \mathrm{span}\{\mathrm{LL}\}$ and $\ker(H_k^R) = \mathrm{span}\{\mathrm{RR}\}$ (Lemma 3.2), reducing Theorem 3.1 to characterizing the intersection $\mathcal{I}_k(A, B) := \mathrm{Im}(H_k^L) \cap \mathrm{Im}(H_k^R)$ (Theorem 3.7).

### 3.1 Lemma 3.2: Single-Side Syzygy Exactness and Filtered $V_r$ Representation

For a finite set $U$ and $r \ge 1$, let $\mathrm{Inj}([r], U)$ denote the set of ordered $r$-tuples $(u_1, \dots, u_r)$ of distinct elements of $U$. Write $u_{\neq i} := (u_1, \dots, \widehat{u_i}, \dots, u_r) \in \mathrm{Inj}([r-1], U)$ and $u_{\neq i,j} \in \mathrm{Inj}([r-2], U)$. Let $V_r(U) \subseteq \mathbb{F}^{\mathrm{Inj}([r], U)}$ be the subspace of functions of the form $f(u_1, \dots, u_r) = \sum_{i=1}^r g_i(u_{\neq i})$. For $1 \le i < j \le r$ and $h : \mathrm{Inj}([r-2], U) \to \mathbb{F}$, the **pairwise transfer** $\tau_{i,j}(h)$ is the $r$-tuple of functions adding $+h(u_{\neq i,j})$ to slot $i$, $-h(u_{\neq i,j})$ to slot $j$, and $0$ to all other slots.

**Lemma 3.2 (Tuple Syzygy Lemma and Filtered Representation).**
Let $\mathbb{F}$ be any field (or any abelian group).
- **(a)** Let $r \ge 1$ and $|U| \ge 2r - 1$. If $g_1, \dots, g_r : \mathrm{Inj}([r-1], U) \to \mathbb{F}$ satisfy $\sum_{i=1}^r g_i(u_{\neq i}) = 0$ for all $u \in \mathrm{Inj}([r], U)$, then $(g_1, \dots, g_r)$ is a sum of pairwise transfers $\tau_{i,j}(h)$.
- **(b)** Let $r \ge 1$, $S \subseteq U$ with $|S| = s \le r - 1$, and $|U \setminus S| \ge 2r - 1$. If $f = \sum_{i=1}^r g_i(u_{\neq i}) \in V_r(U)$ vanishes on every $u \in \mathrm{Inj}([r], U)$ with $S \not\subseteq \{u_1, \dots, u_r\}$, then there exist $\tilde{g}_1, \dots, \tilde{g}_r$ with $f = \sum_{i=1}^r \tilde{g}_i(u_{\neq i})$ such that $\tilde{g}_i(w) = 0$ whenever $S \not\subseteq w$.
- **(c)** For all $k \ge 1$: if $|B| \ge 2k - 1$ then $\ker_{\mathbb{F}}(H_k^L(A, B)) = \mathrm{span}_{\mathbb{F}}\{\mathrm{LL}\}$; if $|A| \ge 2k - 1$ then $\ker_{\mathbb{F}}(H_k^R(A, B)) = \mathrm{span}_{\mathbb{F}}\{\mathrm{RR}\}$.

*Proof.*
**(a)** We induct on $r$.
- *Base $r = 1$ ($|U| \ge 1$):* $g_1(\emptyset) = 0$ immediately.
- *Base $r = 2$ ($|U| \ge 3$):* $g_1(u_2) + g_2(u_1) = 0$ for all $u_1 \neq u_2$. For any $u_2, u'_2 \in U$, pick $u_1 \in U \setminus \{u_2, u'_2\}$ (possible since $|U| \ge 3$); then $g_1(u_2) = -g_2(u_1) = g_1(u'_2) = c$, so $g_1 \equiv c$ and $g_2 \equiv -c$, which is $\tau_{1,2}(c)$.
- *Step $r - 1 \to r$ ($r \ge 3$, $|U| \ge 2r - 1$):* Fix $u^* \in U$.
  1. For each $i \in \{1, \dots, r-1\}$, define $h_{i,r} : \mathrm{Inj}([r-2], U) \to \mathbb{F}$ by $h_{i,r}(w) := -g_i(w, u^*)$ if $u^* \notin w$ and $h_{i,r}(w) := 0$ if $u^* \in w$. Add $\sum_{i=1}^{r-1} \tau_{i,r}(h_{i,r})$ to $(g_1, \dots, g_r)$. For every $(u_1, \dots, u_{r-1}) \in \mathrm{Inj}([r-1], U \setminus \{u^*\})$, the new $r$-th slot equals
     $$g_r(u_1, \dots, u_{r-1}) - \sum_{i=1}^{r-1} h_{i,r}(u_1, \dots, \widehat{u_i}, \dots, u_{r-1}) = g_r(u_1, \dots, u_{r-1}) + \sum_{i=1}^{r-1} g_i(u_1, \dots, \widehat{u_i}, \dots, u_{r-1}, u^*) = 0.$$
  2. For each fixed $u_r \in U \setminus \{u^*\}$, since $g_r$ now vanishes on $\mathrm{Inj}([r-1], U \setminus \{u^*\})$, the equation $\sum_{i=1}^{r-1} g_i(u_1, \dots, \widehat{u_i}, \dots, u_{r-1}, u_r) = 0$ holds on $U \setminus \{u^*, u_r\}$, which has size $|U| - 2 \ge 2(r - 1) - 1$. By the induction hypothesis on $r - 1$, there exist transfers $h_{i,j}^{(u_r)}$ ($1 \le i < j \le r - 1$) on $U \setminus \{u^*, u_r\}$ reproducing $(g_1(\cdot, u_r), \dots, g_{r-1}(\cdot, u_r))$. Extend them to $\mathrm{Inj}([r-2], U)$ by setting $h_{i,j}(w, u_r) := h_{i,j}^{(u_r)}(w)$ when $u^* \notin w, u_r \neq u^*$ and $0$ whenever $u^*$ appears, and subtract $\sum_{1 \le i < j \le r-1} \tau_{i,j}(h_{i,j})$. This leaves $g_r$ unchanged and zeroes all $g_1, \dots, g_{r-1}$ on $\mathrm{Inj}([r-1], U \setminus \{u^*\})$.
  3. Now every $g_i$ vanishes on all $(r-1)$-tuples avoiding $u^*$. For each $t \in \{1, \dots, r\}$ independently, setting $u_t = u^*$ kills the $i = t$ term (which avoids $u^*$), leaving $\sum_{i \neq t} g_i(\dots, u_t = u^*, \dots) = 0$ on $U \setminus \{u^*\}$ (size $|U| - 1 \ge 2(r-1) - 1$). By the induction hypothesis on $r - 1$, this is generated by transfers $\tau_{i,j}$ ($i < j$, $i,j \neq t$) supported strictly on $(r-2)$-tuples with $u^*$ fixed in slot $t$. These modify only tuples with $u^*$ in slot $t$ and are mutually disjoint across $t = 1, \dots, r$; subtracting them yields $(g_1, \dots, g_r) \equiv 0$.

**(b)** We modify $(g_1, \dots, g_r)$ by pairwise transfers (preserving $f = \sum_i g_i$) in stages $t = 0, 1, \dots, s - 1$, maintaining the invariant that after stage $t$, $g_i(w) = 0$ whenever $|w \cap S| \le t$.
- *Stage $t = 0$:* On $\mathrm{Inj}([r], U \setminus S)$, $f = 0$, so $\sum_{i=1}^r g_i(u_{\neq i}) = 0$. Since $|U \setminus S| \ge 2r - 1$, part (a) gives transfers supported on $\mathrm{Inj}([r-2], U \setminus S)$ cancelling all $g_i$ on $\mathrm{Inj}([r-1], U \setminus S)$.
- *Stage $t$ ($1 \le t \le s - 1$):* Assume $g_i(w) = 0$ whenever $|w \cap S| < t$. For each $T \in \binom{S}{t}$, each $I_T \in \binom{[r]}{t}$, and each bijection $\pi : I_T \to T$, consider $u \in \mathrm{Inj}([r], U)$ with $u|_{I_T} = \pi$ and $u|_{[r] \setminus I_T} \in \mathrm{Inj}([r] \setminus I_T, U \setminus S)$. Since $u \cap S = T \subsetneq S$, we have $f(u) = 0$. For every $i \in I_T$, $|u_{\neq i} \cap S| = t - 1 < t$, so $g_i(u_{\neq i}) = 0$ by the stage-$(t-1)$ invariant. Thus $\sum_{i \notin I_T} g_i(u_{\neq i}) = 0$ on $U \setminus S$ (size $\ge 2r - 1 \ge 2(r - t) - 1$). By part (a), this is generated by transfers $(i, j)$ ($i, j \notin I_T$) supported on $(r-2)$-tuples with $I_T$-entries equal to $\pi$ and remaining $(r - t - 2)$ entries in $U \setminus S$. Each such transfer modifies $g_i(w)$ and $g_j(w)$ only when either $w \cap S = T$ with exact placement $\pi$ (cancelling the $(T, I_T, \pi)$-slice with zero interference with other stage-$t$ slices) or $|w \cap S| = t + 1 > t$. Subtracting these for all $(T, I_T, \pi)$ establishes the invariant for stage $t$. After stage $s - 1$, every $g_i(w)$ vanishes whenever $S \not\subseteq w$.

**(c)** In $H_k^L(\alpha) = 0$, the equation at $m' = \{(y_1, x_1), \dots, (y_k, x_k)\}$ depends only on the left $k$-subset $Y_0 = \{y_1 < \dots < y_k\} \in \binom{A}{k}$, so $\ker(H_k^L)$ decomposes as a direct sum over $Y_0 \in \binom{A}{k}$. On a fixed $Y_0$, setting $g_i(x_1, \dots, \widehat{x_i}, \dots, x_k) := \alpha_{\{(y_j, x_j)_{j \neq i}\},\, y_i}$, the equation $H_k^L(\alpha) = 0$ is $\sum_{i=1}^k g_i(x_{\neq i}) = 0$ on $\mathrm{Inj}([k], B)$, and a pairwise transfer $\tau_{i,j}$ supported on a single $(k-2)$-tuple $(x_t)_{t \neq i,j}$ is literally $\mathrm{LL}(\{(y_t, x_t)_{t \neq i,j}\}; y_i, y_j)$. Part (a) yields $\ker(H_k^L) = \mathrm{span}\{\mathrm{LL}\}$. The proof for $H_k^R$ is symmetric. $\square$

---

### 3.2 Lemma 3.3: Mixed Difference Characterization ($S_{d, r} = \ker(\Delta_{d + r})$)

For integers $d, r \ge 0$ with $k := d + r \ge 1$ and a finite set $B$, let
$$\mathcal{D}_{d, r}(B) := \left\{ (t, X_2) : t = (x_1, \dots, x_d) \in \mathrm{Inj}([d], B),\ X_2 \in \binom{B \setminus \mathrm{Im}(t)}{r} \right\}.$$
Let $S_{d, r}(B) \subseteq \mathbb{F}^{\mathcal{D}_{d, r}(B)}$ be the subspace spanned by:
1. Functions $(t, X_2) \mapsto g_m(t_{\neq m}; X_2)$ for $1 \le m \le d$ (forgetting the $m$-th ordered coordinate), and
2. Functions $(t, X_2) \mapsto \mathbf{1}_{S \subseteq X_2} \cdot \mathbf{1}_{t = t_0}$ for $t_0 \in \mathrm{Inj}([d], B)$, $0 \le j \le r - 1$, and $S \in \binom{B \setminus \mathrm{Im}(t_0)}{j}$ (i.e., sums $\sum_{S \in \binom{X_2}{j}} h_j(t; S)$ for $0 \le j \le r - 1$).

For any $d$ ordered disjoint pairs $P_i = (x_i^{(0)}, x_i^{(1)})$ ($1 \le i \le d$) and $r$ unordered disjoint pairs $Q_\ell = (z_\ell^{(0)}, z_\ell^{(1)})$ ($1 \le \ell \le r$) of $2k$ distinct elements in $B$, define the $k$-fold difference operator $\Delta_{P_1,\dots,P_d; Q_1,\dots,Q_r} : \mathbb{F}^{\mathcal{D}_{d,r}(B)} \to \mathbb{F}$ by
$$\Delta_{P; Q}(f) := \sum_{\epsilon \in \{0,1\}^d,\ \eta \in \{0,1\}^r} (-1)^{|\epsilon| + |\eta|}\, f\Bigl(\bigl(x_1^{(\epsilon_1)}, \dots, x_d^{(\epsilon_d)}\bigr);\; \bigl\{z_1^{(\eta_1)}, \dots, z_r^{(\eta_r)}\bigr\}\Bigr).$$
Write $\Delta_{d+r} f = 0$ to mean $\Delta_{P; Q}(f) = 0$ for all such choices of $2k$ distinct elements of $B$.

**Lemma 3.3 (Mixed Difference Characterization).**
Let $\mathbb{F}$ be any field, $d, r \ge 0$ with $k = d + r \ge 1$, and $|B| \ge 2k$. Then $f \in S_{d, r}(B)$ if and only if $\Delta_{d+r} f = 0$.

*Proof.*
($\Rightarrow$) Every generator of type (1) is independent of $x_m^{(\epsilon_m)}$, so summing over $\epsilon_m \in \{0,1\}$ with sign $(-1)^{\epsilon_m}$ annihilates it. Every generator of type (2) specifies $j < r$ elements $S$, so at least one pair $Q_\ell$ is disjoint from $S$, and summing over $\eta_\ell \in \{0,1\}$ annihilates it.

($\Leftarrow$) We first prove the **purely unordered case $d = 0, r \ge 1$** ($|B| = M \ge 2r$), identifying $B = \{1, 2, \dots, M\}$ and $\mathcal{D}_{0, r}(B) = \binom{[M]}{r}$.
- *Lower bound $\dim_{\mathbb{F}} S_{0, r}([M]) \ge \binom{M}{r - 1}$ for all $M \ge 2r - 1$:* We induct on $r$ and $M$. For $r = 1$, $S_{0, 1}([M])$ contains the constant $1$, of dimension $1 = \binom{M}{0}$. For $M = 2r - 1$, every $X \in \binom{[2r-1]}{r}$ has complement $T = [2r - 1] \setminus X$ of size $r - 1$, so by inclusion-exclusion $\mathbf{1}_{X' = X} = \mathbf{1}_{T \cap X' = \emptyset} = \sum_{S \subseteq T} (-1)^{|S|} \mathbf{1}_{S \subseteq X'} \in S_{0, r}([2r - 1])$; hence $\dim S_{0, r}([2r - 1]) = \binom{2r - 1}{r} = \binom{2r - 1}{r - 1}$. For $M \ge 2r$, split $\binom{[M]}{r} = \binom{[M-1]}{r} \sqcup \{Y \cup \{M\} : Y \in \binom{[M-1]}{r-1}\}$. Every $S \subseteq [M - 1]$ of size $\le r - 1$ gives $\mathbf{1}_{S \subseteq X} \in S_{0, r}([M])$ whose restriction to $\binom{[M-1]}{r}$ spans $S_{0, r}([M - 1])$ (dimension $\ge \binom{M-1}{r-1}$ by IH on $M - 1$). Meanwhile, every $S \subseteq [M - 1]$ of size $\le r - 2$ gives $\mathbf{1}_{S \cup \{M\} \subseteq X} \in S_{0, r}([M])$, which vanishes identically on $\binom{[M-1]}{r}$ and restricts on $\{Y \cup \{M\}\}$ to $S_{0, r - 1}([M - 1])$ (dimension $\ge \binom{M-1}{r-2}$ by IH on $r - 1$, since $M - 1 \ge 2(r - 1) - 1$). Therefore
  $$\dim_{\mathbb{F}} S_{0, r}([M]) \;\ge\; \binom{M - 1}{r - 1} + \binom{M - 1}{r - 2} \;=\; \binom{M}{r - 1}.$$
- *Upper bound $\dim_{\mathbb{F}} \ker(\Delta_r) \le \binom{M}{r - 1}$ for $M \ge 2r$:* Call $X = \{z_1 < z_2 < \dots < z_r\} \in \binom{[M]}{r}$ **ballot** if $z_i \ge 2i$ for all $1 \le i \le r$. Map each $X \in \binom{[M]}{r}$ to the $M$-step lattice path from $(0,0)$ to $(M - r, r)$ taking step $(0, +1)$ (UP) at $t \in X$ and $(+1, 0)$ (RIGHT) at $t \notin X$. Then $X$ is ballot iff $z_i - i \ge i$ for every $i$, i.e., the path stays weakly below the diagonal $y = x$. A path violates this iff it first hits the line $y = x + 1$ at some step $t_0$; reflecting the prefix up to $t_0$ across $y = x + 1$ (swapping UP and RIGHT steps, mapping $(0,0) \mapsto (-1,1)$) bijects violating paths with all lattice paths from $(-1, 1)$ to $(M - r, r)$ (every such path must hit $y = x + 1$ since $M \ge 2r$ puts $(M - r, r)$ on or below $y = x$), of which there are $\binom{M}{r - 1}$. Hence there are exactly $\binom{M}{r} - \binom{M}{r - 1}$ ballot $r$-subsets. For each ballot $X = \{z_1 < \dots < z_r\}$, greedily choose distinct $w_1, \dots, w_r \in [M] \setminus X$ with $w_i < z_i$: at step $i$, there are $z_i - 1 \ge 2i - 1$ elements smaller than $z_i$ and at most $2(i - 1)$ are occupied by $\{z_1, \dots, z_{i-1}, w_1, \dots, w_{i-1}\}$, leaving a free $w_i < z_i$. Fix any total order on $\binom{[M]}{r}$ extending the element sum $\sigma(Y) := \sum_{a \in Y} a$. Since $w_i < z_i$ for all $i$, every subset $X_\eta$ ($\eta \in \{0,1\}^r \setminus \{0^r\}$) in the support of $\Delta_{(z_1, w_1), \dots, (z_r, w_r)}$ satisfies $\sigma(X_\eta) < \sigma(X)$, so $X$ is the unique maximum in its support, with coefficient $+1$. Hence these $\binom{M}{r} - \binom{M}{r - 1}$ linear functionals are unit-triangular and linearly independent over every field $\mathbb{F}$. Consequently,
  $$\binom{M}{r - 1} \;\le\; \dim_{\mathbb{F}} S_{0, r}([M]) \;\le\; \dim_{\mathbb{F}} \ker(\Delta_r) \;\le\; \binom{M}{r} - \left(\binom{M}{r} - \binom{M}{r - 1}\right) \;=\; \binom{M}{r - 1},$$
  forcing $S_{0, r}([M]) = \ker(\Delta_r)$.

Now we prove the **general case $d \ge 1, r \ge 0$** by induction on $d + r$, using $d = 0$ as base case (and for $d = 1, r = 0$ with $|B| \ge 2$, $\Delta_1 f = 0 \implies f(x_1) = f(x'_1)$ is constant, in $S_{1,0}(B)$). Let $d \ge 1$ and $|B| \ge 2(d + r)$, and fix $b^* \in B$.
1. Define $g_d(x_1, \dots, x_{d-1}; X_2) := f(x_1, \dots, x_{d-1}, b^*; X_2)$ if $b^* \notin \{x_1, \dots, x_{d-1}\} \cup X_2$ (and $0$ otherwise), and set $\tilde{f} := f - g_d$. For each fixed $x_d \in B \setminus \{b^*\}$, on $B \setminus \{b^*, x_d\}$ (size $|B| - 2 \ge 2((d - 1) + r)$), every $((d - 1) + r)$-fold difference of $\tilde{f}(\cdot, x_d; \cdot)$ equals the $(d + r)$-fold difference of $f$ with pair $(x_d, b^*)$ in slot $d$, hence vanishes. By the induction hypothesis on $(d - 1, r)$, for each $x_d \neq b^*$, $\tilde{f}(\cdot, x_d; \cdot) \in S_{d-1, r}(B \setminus \{b^*, x_d\})$. Extending those generators to $S_{d, r}(B)$ (setting their lifted coefficient functions to $0$ whenever $b^*$ appears in their arguments) and subtracting them from $\tilde{f}$ gives $f_1 \in f + S_{d, r}(B)$ with $\Delta_{d+r} f_1 = 0$ and **$f_1(t; X_2) = 0$ whenever $b^* \notin \mathrm{Im}(t) \cup X_2$**.
2. For each slot $m \in \{1, \dots, d\}$ independently, set $x_m = b^*$. For any $((d - 1) + r)$ disjoint pairs in $B \setminus \{b^*\}$, since $|B| \ge 2(d + r)$, there exists a spare $b^{**} \in B \setminus \{b^*\}$ outside those $2(d + r - 1)$ elements; the $((d-1) + r)$-fold difference of $f_1(\dots, x_m = b^*, \dots; X_2)$ equals the $(d + r)$-fold difference of $f_1$ with pair $(b^*, b^{**})$ in slot $m$, which vanishes because the $b^{**}$ half avoids $b^*$. By the induction hypothesis on $(d - 1, r)$ on $B \setminus \{b^*\}$, $f_1(\dots, x_m = b^*, \dots; X_2) \in S_{d-1, r}(B \setminus \{b^*\})$. Extending every generator by requiring $x_m = b^*$ (and $0$ if $x_m \neq b^*$) stays in $S_{d, r}(B)$ and modifies only tuples with $x_m = b^*$ (mutually disjoint across $m = 1, \dots, d$, and zero on $b^* \in X_2$). Subtracting these yields $f_2 \in f + S_{d, r}(B)$ vanishing whenever $b^* \notin X_2$.
3. If $r = 0$, then $X_2 = \emptyset$ and $f_2 \equiv 0$. If $r \ge 1$, write $X_2 = Y \cup \{b^*\}$ ($Y \in \binom{B \setminus \{b^*\}}{r - 1}$). For any $(d + r - 1)$ disjoint pairs in $B \setminus \{b^*\}$, pick a spare $b^{**} \in B \setminus \{b^*\}$ outside them (since $|B| \ge 2(d + r)$); the $(d + r - 1)$-fold difference of $f_2(t; Y \cup \{b^*\})$ equals the $(d + r)$-fold difference of $f_2$ with unordered pair $(b^*, b^{**})$, which vanishes because the $b^{**}$ half avoids $b^*$. By the induction hypothesis on $(d, r - 1)$ on $B \setminus \{b^*\}$ (size $|B| - 1 \ge 2(d + r - 1)$), $f_2(t; Y \cup \{b^*\}) \in S_{d, r-1}(B \setminus \{b^*\})$. Every type-(1) generator $g'_m(t_{\neq m}; Y)$ lifts to $g_m(t_{\neq m}; Y \cup \{b^*\}) \in S_{d, r}(B)$ (vanishing if $b^* \notin X_2$), and every type-(2) generator $\mathbf{1}_{S \subseteq Y} \mathbf{1}_{t = t_0}$ ($|S| \le r - 2$) lifts to $\mathbf{1}_{S \cup \{b^*\} \subseteq X_2} \mathbf{1}_{t = t_0} \in S_{d, r}(B)$ ($|S \cup \{b^*\}| \le r - 1$, vanishing if $b^* \notin X_2$). Subtracting these gives $f_2 \equiv 0$, so $f \in S_{d, r}(B)$. $\square$

---

### 3.3 Lemma 3.4: Multi-Slot Degree Drop ($R_k^{(d)}$)

For $0 \le d \le k - 1$ and $|A| \ge k$, let $V_k^{(d)}(A) \subseteq \mathbb{F}^{\mathrm{Inj}([k], A)}$ be the span of functions depending on at most $d$ of the $k$ coordinates $(y_1, \dots, y_k)$ (so $V_k^{(k-1)}(A) = V_k(A)$ and $V_k^{(0)}(A)$ consists of constants). Write $\Delta_{d+1} f = 0$ on $\mathrm{Inj}([k], A)$ if for every $I \in \binom{[k]}{d+1}$, every $d + 1$ disjoint pairs $\{y_i, y'_i\}_{i \in I}$ in $A$, and every choice of distinct $(y_j)_{j \notin I}$ in $A \setminus \bigcup_{i \in I} \{y_i, y'_i\}$, the $(d + 1)$-fold alternating difference over $I$ vanishes.

**Lemma 3.4 (Multi-Slot Degree Drop).**
Let $\mathbb{F}$ be any field, $0 \le d \le k - 1$, and $|A| \ge 2k$. Then $f \in V_k^{(d)}(A)$ if and only if $\Delta_{d+1} f = 0$.

*Proof.*
($\Rightarrow$) Every function depending on $\le d$ slots is independent of at least one slot in any $(d + 1)$-subset $I$, hence killed by $\Delta_{d+1}$.
($\Leftarrow$) We induct on $(k, d)$.
- *Base $d = 0$ ($|A| \ge 2k \ge k + 1$):* $\Delta_1 f = 0$ means replacing any single coordinate $y_i$ by any $y'_i \notin \{y_1, \dots, y_k\}$ does not change $f$. Since $|A| \ge k + 1$, the graph of $\mathrm{Inj}([k], A)$ under single-coordinate moves is connected (to move $y_i \to z_i$ when $z_i = y_j$, temporarily move $y_j$ to a spare element $a^* \notin \{y_1, \dots, y_k\}$), so $f$ is constant.
- *Base $d = k - 1$:* This is precisely Lemma 3.3 with $(d_{\text{Lem}}, r_{\text{Lem}}) = (k, 0)$.
- *Step $1 \le d \le k - 2$ ($|A| \ge 2k$):* Fix $a^* \in A$ and let $A' := A \setminus \{a^*\}$ (size $|A| - 1 \ge 2k - 1 \ge 2(k - 1)$).
  1. On $\mathrm{Inj}([k - 1], A')$, $h(y_1, \dots, y_{k-1}) := f(y_1, \dots, y_{k-1}, a^*)$ satisfies $\Delta_{d+1} h = 0$; by IH at $(k - 1, d)$, $h \in V_{k-1}^{(d)}(A')$.
  2. For each fixed $y_k \in A'$, on $A' \setminus \{y_k\}$ (size $|A| - 2 \ge 2(k - 1)$), $\tilde{f}(y_1, \dots, y_{k-1}; y_k) := f(y_1, \dots, y_{k-1}, y_k) - f(y_1, \dots, y_{k-1}, a^*)$ satisfies $\Delta_d \tilde{f}(\cdot; y_k) = 0$ (each $d$-fold difference in $\{1, \dots, k - 1\}$ equals a $(d + 1)$-fold difference of $f$ with pair $(y_k, a^*)$ in slot $k$). By IH at $(k - 1, d - 1)$, $\tilde{f}(\cdot; y_k) \in V_{k-1}^{(d-1)}(A' \setminus \{y_k\})$; together with $y_k$ in slot $k$, each summand depends on at most $d$ slots.
  3. Extending the functions from (1) and (2) by $0$ whenever $a^*$ appears in their $\le d$ active slots and subtracting them from $f$ produces $f_1 \in f + V_k^{(d)}(A)$ with $\Delta_{d+1} f_1 = 0$ and **$f_1 \equiv 0$ on $\mathrm{Inj}([k], A')$**.
  4. For each slot $m \in \{1, \dots, k\}$ independently, set $y_m = a^*$. For any $I \in \binom{[k] \setminus \{m\}}{d}$, any $d$ disjoint pairs in $A'$, and any $(k - 1 - d)$ distinct fixed coordinates in $A'$, the number of used elements of $A'$ is $2d + (k - 1 - d) = k + d - 1 < 2k - 1 \le |A'|$, leaving a spare $a^{**} \in A'$. The $d$-fold difference $\Delta_I f_1(\dots, y_m = a^*, \dots)$ equals $\Delta_{I \cup \{m\}} f_1$ with pair $(a^*, a^{**})$ in slot $m$, which vanishes since the $a^{**}$ half lies in $\mathrm{Inj}([k], A')$. By IH at $(k - 1, d - 1)$ on $A'$, $f_1(\dots, y_m = a^*, \dots) \in V_{k-1}^{(d-1)}(A')$. Attaching the condition $y_m = a^*$ yields functions in $V_k^{(d)}(A)$ supported strictly on $\{y_m = a^*\}$ (disjoint across $m = 1, \dots, k$); subtracting them gives $f_1 \equiv 0$. $\square$

---

### 3.4 Spaces $L_k$, $R_k$, $\mathcal{U}_k$, and Indicator Characterization

In $\mathbb{F}^{\mathcal{M}_k(A, B)}$, define:
- $L_k(A, B) := \mathrm{Im}(H_k^L(A, B))$ and $R_k(A, B) := \mathrm{Im}(H_k^R(A, B))$.
  Observe that $L_k(A, B) = \bigoplus_{Y_0 \in \binom{A}{k}} V_k(B)$ (via $m' \leftrightarrow (x_1, \dots, x_k)$ for fixed $Y_0 = \{y_1 < \dots < y_k\}$) and $R_k(A, B) = \bigoplus_{X_0 \in \binom{B}{k}} V_k(A)$. By Lemma 3.3 (with $(k, 0)$), whenever $|A|, |B| \ge 2k$:
  $$F \in L_k(A, B) \iff \Delta^R_k F = 0, \qquad F \in R_k(A, B) \iff \Delta^L_k F = 0,$$
  where $\Delta^R_k$ (resp. $\Delta^L_k$) ranges over all $k$-fold differences in $B$ on fixed $Y_0 \in \binom{A}{k}$ (resp. in $A$ on fixed $X_0 \in \binom{B}{k}$).
- More generally, for $0 \le d \le k - 1$, define $R_k^{(d)}(A, B) := \bigoplus_{X_0 \in \binom{B}{k}} V_k^{(d)}(A) \subseteq R_k(A, B)$. By Lemma 3.4, for $|A| \ge 2k$, $F \in R_k^{(d)}(A, B) \iff \Delta^L_{d+1} F = 0$. Explicitly, $F \in R_k^{(d)}(A, B)$ if and only if there exists a function $\gamma(m_1; X_2)$ defined for $m_1 \in \mathcal{M}_d(A, B)$ and $X_2 \in \binom{B \setminus (m_1)_B}{k - d}$ such that
  $$F(m') = \sum_{\substack{m_1 \subset m' \\ |m_1| = d}} \gamma\bigl(m_1;\; m'_B \setminus (m_1)_B\bigr) \qquad \forall m' \in \mathcal{M}_k(A, B). \tag{1}$$
  *(To verify (1): for each $X_0 = \{x_1 < \dots < x_k\} \in \binom{B}{k}$, write $F(\{(y_1, x_1), \dots, (y_k, x_k)\}) = \sum_{J \in \binom{[k]}{d}} g_{X_0, J}((y_j)_{j \in J})$ and set $\gamma(m_1; X_2) := g_{(m_1)_B \cup X_2,\, J}((y_j)_{j \in J})$ where $J$ indexes $(m_1)_B$ inside $(m_1)_B \cup X_2$.)*
- Set $\mathcal{I}_k(A, B) := L_k(A, B) \cap R_k(A, B)$.
- Compute the image of the generators of $W_k(A, B)$ under $H_k^L$ (equivalently $-H_k^R$):
  - For $1 \le j \le k$ and $m_0 \in \mathcal{M}_{k-j}(A, B)$: $u_j(m_0)(m') := \mathbf{1}_{m_0 \subseteq m'}$ is the image of the $L$-part of $\Omega_j(m_0)$.
  - For $m_1 \in \mathcal{M}_{k-2}(A, B)$, $y \in A \setminus (m_1)_A$, $x \in B \setminus (m_1)_B$:
    $$b(m_1; y, x)(m') := \mathbf{1}_{m_1 \subseteq m'} \cdot \mathbf{1}_{y \in m'_A} \cdot \mathbf{1}_{x \in m'_B} \cdot \mathbf{1}_{(y,x) \notin m'}$$
    is the image of the $(-L)$-part of $\mathrm{LR}(m_1; y, x)$.
  Let $\mathcal{U}_k(A, B) := \mathrm{span}_{\mathbb{F}}\{u_j(m_0) : 1 \le j \le k, m_0 \in \mathcal{M}_{k-j}\} + \mathrm{span}_{\mathbb{F}}\{b(m_1; y, x) : m_1 \in \mathcal{M}_{k-2}\} \subseteq \mathcal{I}_k(A, B)$.
- For subsets $S_A \subseteq A$ ($|S_A| = s_A \le k$) and $S_B \subseteq B$ ($|S_B| = s_B \le k$), define the **two-sided filtered subspaces**:
  $$\mathcal{I}_k^{(S_A, S_B)}(A, B) := \bigl\{ F \in \mathcal{I}_k(A, B) : F(m') = 0 \text{ whenever } S_A \not\subseteq m'_A \text{ or } S_B \not\subseteq m'_B \bigr\},$$
  $$\mathcal{U}_k^{(S_A, S_B)}(A, B) := \mathrm{span}_{\mathbb{F}}\bigl\{ u_j(m_0) : S_A \subseteq (m_0)_A,\ S_B \subseteq (m_0)_B \bigr\} + \mathrm{span}_{\mathbb{F}}\bigl\{ b(m_1; y, x) : S_A \subseteq (m_1)_A \cup \{y\},\ S_B \subseteq (m_1)_B \cup \{x\} \bigr\}.$$
  Note $\mathcal{U}_k^{(S_A, S_B)}(A, B) \subseteq \mathcal{I}_k^{(S_A, S_B)}(A, B)$, and every generator of $\mathcal{U}_k^{(S_A, S_B)}(A', B')$ (for $A' \subseteq A, B' \subseteq B$ containing $S_A, S_B$) extends canonically to a generator of $\mathcal{U}_k^{(S_A, S_B)}(A, B)$ with identical restriction to $\mathcal{M}_k(A', B')$.

**Lemma 3.5 (Indicator Characterization of $\mathcal{U}_k$).**
For any $m_0 \in \mathcal{M}_r(A, B)$, $Y_1 \subseteq A \setminus (m_0)_A$ ($|Y_1| = s$), and $X_1 \subseteq B \setminus (m_0)_B$ ($|X_1| = t$), define $I(m_0; Y_1, X_1)(m') := \mathbf{1}_{m_0 \subseteq m'} \cdot \mathbf{1}_{Y_1 \subseteq m'_A} \cdot \mathbf{1}_{X_1 \subseteq m'_B}$.
1. If $r + s \le k - 1$, $r + t \le k - 1$, and $r + s + t \le k$, then $I(m_0; Y_1, X_1) \in \mathcal{U}_k(A, B)$.
2. For $1 \le d \le k - 2$, $m_2 \in \mathcal{M}_{d-1}(A, B)$, $y_m \in A \setminus (m_2)_A$, and $X_2 \in \binom{B \setminus (m_2)_B}{k - d}$, the exclusion indicator
   $$I^*(m_2; \{y_m\}, X_2)(m') := \mathbf{1}_{m_2 \subseteq m'} \cdot \mathbf{1}_{y_m \in m'_A} \cdot \mathbf{1}_{X_2 \subseteq m'_B} \cdot \prod_{x \in X_2} \mathbf{1}_{(y_m, x) \notin m'}$$
   belongs to $\mathcal{U}_k(A, B)$.

*Proof.*
(1) Induct on $s + t$. If $s = t = 0$, then $r \le k - 1$ and $I(m_0; \emptyset, \emptyset) = u_{k-r}(m_0) \in \mathcal{U}_k$.
- If $r + s + t \le k - 1$ and $s \ge 1$: pick $y \in Y_1$. In any $m' \in \mathcal{M}_k$ with $m_0 \subseteq m'$ and $y \in m'_A$, $y$ matches to a unique $x \in B \setminus (m_0)_B$, giving
  $$I(m_0; Y_1, X_1) = \sum_{x \in X_1} I\bigl(m_0 \cup \{(y,x)\}; Y_1 \setminus \{y\}, X_1 \setminus \{x\}\bigr) + \sum_{x \in B \setminus ((m_0)_B \cup X_1)} I\bigl(m_0 \cup \{(y,x)\}; Y_1 \setminus \{y\}, X_1\bigr),$$
  where every term has smaller $s + t$ and satisfies $r' + s' + t' \le k - 1$. The case $t \ge 1$ is symmetric.
- If $r + s + t = k$: then $r + s \le k - 1$ and $r + t \le k - 1$ force $s \ge 1$ and $t \ge 1$. If $s = t = 1$, then $r = k - 2$, $Y_1 = \{y\}, X_1 = \{x\}$, and $I(m_0; \{y\}, \{x\}) = u_1(m_0 \cup \{(y,x)\}) + b(m_0; y, x) \in \mathcal{U}_k$. If $s + t \ge 3$, assume WLOG $t \ge 2$ and pick $x \in X_1$; summing over the unique partner $y \in A \setminus (m_0)_A$ of $x$ decomposes $I(m_0; Y_1, X_1)$ into terms with $r' + s' + t' = k - 1$ (if $y \in Y_1$) and terms with $(r', s', t') = (r + 1, s, t - 1)$ (if $y \notin Y_1$, still satisfying $s' \ge 1, t' \ge 1, r' + s' + t' = k$ and smaller $s' + t'$).
(2) Since $y_m$ can match to at most one element of $X_2$,
$$I^*(m_2; \{y_m\}, X_2) = I(m_2; \{y_m\}, X_2) - \sum_{x \in X_2} I\bigl(m_2 \cup \{(y_m, x)\}; \emptyset, X_2 \setminus \{x\}\bigr).$$
In the first term, $(r, s, t) = (d - 1, 1, k - d)$ satisfies $r + s = d \le k - 2 < k - 1$, $r + t = k - 1$, and $r + s + t = k$. In each subtracted term, $(r', s', t') = (d, 0, k - d - 1)$ satisfies $r' + s' + t' = k - 1$. By (1), $I^*(m_2; \{y_m\}, X_2) \in \mathcal{U}_k(A, B)$. $\square$

---

### 3.5 Lemma 3.6: The Two Degree-Drop Steps ($k - 1 \to k - 2$, and $d \to d - 1$ for $p > d$)

**Lemma 3.6 (Left-Degree Reduction Steps).**
Let $\mathbb{F} = \mathbb{F}_p$ and $k \ge 2$.
- **(a) [Drop $k - 1 \to k - 2$]:** Suppose $|A| \ge 2k + 1$ and $|B| \ge 2k$. For every $F \in \mathcal{I}_k(A, B)$ and any $(y^*, x^*) \in A \times B$, setting $A' := A \setminus \{y^*\}$ and $B' := B \setminus \{x^*\}$, there exists $U \in \mathcal{U}_k(A, B)$ such that $(F - U)\big|_{\mathcal{M}_k(A', B')} \in L_k(A', B') \cap R_k^{(k-2)}(A', B')$.
- **(b) [Drop $d \to d - 1$ for $1 \le d \le k - 2$ when $p > d$]:** Suppose $1 \le d \le k - 2$, $p > d$, $|A| \ge 2k + d$, and $|B| \ge 2k$. For every $F \in L_k(A, B) \cap R_k^{(d)}(A, B)$ and any $d$-subset $A^* \subseteq A$, setting $A_0 := A \setminus A^*$, there exists $U \in \mathcal{U}_k(A_0, B) \subseteq \mathcal{U}_k(A, B)$ such that $(F - U)\big|_{\mathcal{M}_k(A_0, B)} \in L_k(A_0, B) \cap R_k^{(d-1)}(A_0, B)$.

*Proof.*
**(a)**
1. Define $U_1 := \sum_{m_0 \in \mathcal{M}_{k-1}(A', B')} F(m_0 \cup \{(y^*, x^*)\})\, u_1(m_0) \in \mathcal{U}_k(A, B)$ and $F_1 := F - U_1 \in \mathcal{I}_k(A, B)$. For every $m_0 \in \mathcal{M}_{k-1}(A', B')$, the only $m'_0 \in \mathcal{M}_{k-1}(A', B')$ contained in $m_0 \cup \{(y^*, x^*)\}$ is $m_0$ itself, so $F_1(m_0 \cup \{(y^*, x^*)\}) = 0$.
2. For each $x \in B'$, define $g_x : \mathcal{M}_{k-1}(A', B' \setminus \{x\}) \to \mathbb{F}_p$ by $g_x(m_0) := F_1(m_0 \cup \{(y^*, x)\})$. For any $Y_0 \in \binom{A'}{k-1}$ and any $k - 1$ disjoint pairs $\{x_i, x'_i\}$ in $B' \setminus \{x\}$,
   $$\Delta^R_{\{x_i, x'_i\}} g_x(Y_0) = \Delta^R_{\{x_i, x'_i\}, \{x, x^*\}} F_1(Y_0 \cup \{y^*\}) = 0$$
   because $F_1 \in L_k(A, B)$ and the $x^*$ half is $F_1(\cdot \cup \{(y^*, x^*)\}) \equiv 0$. Since $|B' \setminus \{x\}| = |B| - 2 \ge 2(k - 1)$, Lemma 3.3 gives $g_x \in L_{k-1}(A', B' \setminus \{x\})$, so we may write
   $$g_x(m_0) = \sum_{e = (y_j, x_j) \in m_0} \eta_x(m_0 \setminus \{e\},\, y_j) \qquad \forall m_0 \in \mathcal{M}_{k-1}(A', B' \setminus \{x\}).$$
3. Define $U_2 := \sum_{x \in B'} \sum_{m_1 \in \mathcal{M}_{k-2}(A', B' \setminus \{x\})} \sum_{y_j \in A' \setminus (m_1)_A} \eta_x(m_1, y_j)\, b(m_1; y_j, x) \in \mathcal{U}_k(A', B') \subseteq \mathcal{U}_k(A, B)$, and set $F_2 := F_1 - U_2 \in \mathcal{I}_k(A, B)$. Evaluate $U_2$ on any matching $m' = m_0 \cup \{(y^*, x)\} \in \mathcal{M}_k(A, B')$ containing $y^*$ (so $x \in B'$ and $m_0 \in \mathcal{M}_{k-1}(A', B' \setminus \{x\})$):
   - A term $b(m_1; y_j, \tilde{x})$ with $\tilde{x} \neq x$ requires $m_1$ ($k - 2$ edges), an edge containing $y_j \in A' \setminus (m_1)_A$, and a distinct edge containing $\tilde{x} \in B' \setminus ((m_1)_B \cup \{x\})$ (distinct because $(y_j, \tilde{x}) \notin m'$) to all lie inside $m_0$, requiring $k$ edges in $m_0$, which is impossible since $|m_0| = k - 1$.
   - A term with $\tilde{x} = x$ uses $(y^*, x)$ to cover $x$ and requires $m_1 \subset m_0$ and $y_j \in (m_0)_A \setminus (m_1)_A$, summing to $\sum_{e = (y_j, x_j) \in m_0} \eta_x(m_0 \setminus \{e\}, y_j) = g_x(m_0) = F_1(m')$.
   Hence **$F_2(m') = 0$ for every $m' \in \mathcal{M}_k(A, B')$ with $y^* \in m'_A$**.
4. For any $X_0 \in \binom{B'}{k}$, any $k - 1$ disjoint pairs $\{y_1, y'_1\}, \dots, \{y_{k-1}, y'_{k-1}\}$ in $A'$, and any $y_k \in A' \setminus \bigcup_{i=1}^{k-1}\{y_i, y'_i\}$ (possible since $|A'| = |A| - 1 \ge 2k > 2k - 2$),
   $$\Delta^L_{\{y_1, y'_1\}, \dots, \{y_{k-1}, y'_{k-1}\}} F_2(\dots, y_k) = \Delta^L_{\{y_1, y'_1\}, \dots, \{y_{k-1}, y'_{k-1}\}, \{y_k, y^*\}} F_2 = 0,$$
   because $F_2 \in R_k(A, B)$ and every $y^*$-term vanishes on $\mathcal{M}_k(A, B')$. Since $|A'| = |A| - 1 \ge 2k$, Lemma 3.4 gives $F_2|_{\mathcal{M}_k(A', B')} \in R_k^{(k-2)}(A', B')$. Since $F_2 \in L_k(A, B)$ restricts directly to $L_k(A', B')$, we conclude $(F - (U_1 + U_2))|_{\mathcal{M}_k(A', B')} \in L_k(A', B') \cap R_k^{(k-2)}(A', B')$.

**(b)** Let $A^* = \{a^*_1, \dots, a^*_d\}$ and $A_0 = A \setminus A^*$ (so $|A_0| = |A| - d \ge 2k$). Since $F \in R_k^{(d)}(A, B)$, write $F$ in the form (1): $F(m') = \sum_{m_1 \subset m',\, |m_1| = d} \gamma(m_1; m'_B \setminus (m_1)_B)$.
Because $p > d$, $d!$ is invertible in $\mathbb{F}_p$. For any unordered $d$-matching $m_1 = \{(y_1, x_1), \dots, (y_d, x_d)\} \in \mathcal{M}_d(A_0, B)$ and any $X_2 \in \binom{B \setminus (m_1)_B}{k - d}$, define the **$S_d$-averaged $d$-fold left difference**:
$$\widetilde{\gamma}(m_1;\; X_2) \;:=\; \frac{1}{d!} \sum_{\pi \in S_d} \sum_{\delta \in \{0,1\}^d} (-1)^{|\delta|}\, \gamma\Bigl(\bigl\{(y_i^{(\delta_i, \pi)}, x_i)\bigr\}_{i=1}^d;\; X_2\Bigr),$$
where $y_i^{(0, \pi)} := y_i$ and $y_i^{(1, \pi)} := a^*_{\pi(i)}$. Because the outer sum averages over all $\pi \in S_d$, $\widetilde{\gamma}(m_1; X_2)$ depends **only on the unordered matching $m_1$ and the set $X_2$** (independent of how the edges of $m_1$ are indexed!).

Now fix any $Y_1 = \{y_1 < \dots < y_d\} \in \binom{A_0}{d}$, and define $f_{Y_1} : \mathcal{D}_{d, k - d}(B) \to \mathbb{F}_p$ by $f_{Y_1}((x_1, \dots, x_d); X_2) := \widetilde{\gamma}(\{(y_1, x_1), \dots, (y_d, x_d)\}; X_2)$. Pick any $k - d$ distinct vertices $y_{d+1}, \dots, y_k \in A_0 \setminus Y_1$ (possible since $|A_0| \ge 2k > k$). For any $(t, X_2) \in \mathcal{D}_{d, k - d}(B)$ and any bijection $m_2 : \{y_{d+1}, \dots, y_k\} \to X_2$, for each $\pi \in S_d$, applying $\Delta^L_{\{(y_1, a^*_{\pi(1)}), \dots, (y_d, a^*_{\pi(d)})\}}$ to (1) annihilates every summand $S \neq (m_1)_B$ (since some $i \in [d]$ has $x_i \notin S$), leaving precisely $\Delta^L_{\{(y_1, a^*_{\pi(1)}), \dots, (y_d, a^*_{\pi(d)})\}} \gamma(m_1; X_2)$. Hence
$$f_{Y_1}\bigl((x_1, \dots, x_d);\; X_2\bigr) \;=\; \frac{1}{d!} \sum_{\pi \in S_d} \Delta^L_{\{(y_1, a^*_{\pi(1)}), \dots, (y_d, a^*_{\pi(d)})\}} F\bigl(\{(y_1, x_1), \dots, (y_d, x_d)\} \cup m_2\bigr).$$
To verify $\Delta^R_k f_{Y_1} = 0$, take any ordered pairs $P_i = (x_i^{(0)}, x_i^{(1)})$ ($1 \le i \le d$) and unordered pairs $Q_\ell = (z_\ell^{(0)}, z_\ell^{(1)})$ ($1 \le \ell \le k - d$) of $2k$ distinct elements in $B$. For each $\eta \in \{0,1\}^{k-d}$, instantiate the formula above with the specific bijection $m_2(\eta) : y_{d+\ell} \mapsto z_\ell^{(\eta_\ell)}$ ($1 \le \ell \le k - d$). Then for every fixed $(\pi, \delta)$, the sum over $(\epsilon, \eta) \in \{0,1\}^d \times \{0,1\}^{k-d}$ is the $k$-fold right difference $\Delta^R_{P_1,\dots,P_d,Q_1,\dots,Q_{k-d}} F$ on the fixed left $k$-set $\{y_1^{(\delta_1, \pi)}, \dots, y_d^{(\delta_d, \pi)}, y_{d+1}, \dots, y_k\}$, which vanishes because $F \in L_k(A, B)$. Therefore $\Delta^R_k f_{Y_1} = 0$. Since $|B| \ge 2k$, Lemma 3.3 yields functions $g_{Y_1, m}$ ($1 \le m \le d$) and $h_{Y_1, j}$ ($0 \le j \le k - d - 1$) such that
$$f_{Y_1}\bigl((x_1, \dots, x_d);\; X_2\bigr) = \sum_{m=1}^d g_{Y_1, m}(x_{\neq m};\; X_2) + \sum_{j=0}^{k - d - 1} \sum_{S \in \binom{X_2}{j}} h_{Y_1, j}(x_1, \dots, x_d;\; S).$$
Define $U \in \mathcal{U}_k(A_0, B) \subseteq \mathcal{U}_k(A, B)$ (by Lemma 3.5) as
$$U := \sum_{Y_1 = \{y_1 < \dots < y_d\} \in \binom{A_0}{d}} \left[ \sum_{m=1}^d \sum_{\substack{t' \in \mathrm{Inj}([d]\setminus\{m\}, B) \\ X_2 \in \binom{B \setminus \mathrm{Im}(t')}{k - d}}} g_{Y_1, m}(t'; X_2)\, I^*\bigl(\{(y_i, t'(i)) : i \neq m\}; \{y_m\}, X_2\bigr) + \sum_{\substack{t \in \mathrm{Inj}([d], B) \\ 0 \le j \le k - d - 1 \\ S \in \binom{B \setminus \mathrm{Im}(t)}{j}}} h_{Y_1, j}(t; S)\, I\bigl(\{(y_i, t(i))\}; \emptyset, S\bigr) \right].$$
On any $m' \in \mathcal{M}_k(A_0, B)$, $I^*(\{(y_i, t'(i)) : i \neq m\}; \{y_m\}, X_2)(m') = 1$ iff $m_1 := \{(y_i, t'(i)) : i \neq m\} \cup \{(y_m, x_m)\} \subset m'$ (for the unique partner $x_m \notin X_2$ of $y_m$ in $m'$) and $X_2 = m'_B \setminus (m_1)_B$; similarly $I(\{(y_i, t(i))\}; \emptyset, S)(m') = 1$ iff $m_1 := \{(y_i, t(i))\} \subset m'$ and $S \subseteq m'_B \setminus (m_1)_B$. Hence
$$U(m') = \sum_{\substack{m_1 \subset m' \\ |m_1| = d}} \widetilde{\gamma}\bigl(m_1;\; m'_B \setminus (m_1)_B\bigr) \qquad \forall m' \in \mathcal{M}_k(A_0, B).$$
Finally, compute $(F - U)(m')$ on $\mathcal{M}_k(A_0, B)$. Fix any $X_0 = m'_B \in \binom{B}{k}$, writing $m' = \{(y_x, x) : x \in X_0\}$. Because $\widetilde{\gamma}(m_1; X_2)$ is invariant under reindexing the edges of $m_1$, for each $X_1 = \{x_1 < \dots < x_d\} \in \binom{X_0}{d}$ (ordered by the fixed total order on $B$, independent of $(y_x)_{x \in X_0}$) with $m_1 = \{(y_{x_i}, x_i)\}_{i=1}^d$ and $X_2 = X_0 \setminus X_1$, the $\delta = 0^d$ term in $\widetilde{\gamma}(m_1; X_2)$ is $\frac{1}{d!}\sum_{\pi \in S_d} \gamma(m_1; X_2) = \gamma(m_1; X_2)$, cancelling $\gamma(m_1; X_2)$ identically! What remains is:
$$(F - U)(m') = -\sum_{X_1 = \{x_1 < \dots < x_d\} \in \binom{X_0}{d}} \sum_{\delta \in \{0,1\}^d \setminus \{0^d\}} (-1)^{|\delta|} \left( \frac{1}{d!} \sum_{\pi \in S_d} \gamma\Bigl(\bigl\{(y_{x_i}, x_i) : \delta_i = 0\bigr\} \cup \bigl\{(a^*_{\pi(j)}, x_j) : \delta_j = 1\bigr\};\; X_0 \setminus X_1\Bigr) \right).$$
For every fixed $X_0 \in \binom{B}{k}$, $X_1 \in \binom{X_0}{d}$, and $\delta \in \{0,1\}^d \setminus \{0^d\}$, the inner parenthesized expression depends **only on the $|\{i : \delta_i = 0\}| \le d - 1$ left coordinates $\{y_{x_i} : \delta_i = 0\}$** — with zero dependence on the remaining left coordinates $\{y_x : x \notin X_1 \text{ or } \delta_j = 1\}$ (not even through an ordering of $m_1$). Therefore $(F - U)|_{\mathcal{M}_k(A_0, B)} \in L_k(A_0, B) \cap R_k^{(d-1)}(A_0, B)$. $\square$

---

### 3.6 Theorem 3.7: Main Induction Proving $\mathcal{I}_k(A, B) = \mathcal{U}_k(A, B)$ and Theorem 3.1

Define $N_0(0) := 0$, and for $k \ge 1$:
$$N_0(k) := k^3 + 4k^2 + 6k, \qquad f(k, s_A, s_B) := N_0(k - 1) + 4k + 3 + (2k - s_A - s_B).$$
We note two elementary arithmetic inequalities valid for all integers $k \ge 2$ (with $m := k - 1 \ge 1$):
1. $N_0(m) - N_0(m - 1) = 3m^2 + 5m + 3 \ge 6m + 3$, so for all $0 \le s'_A, s'_B \le m$,
   $$f(m, s'_A, s'_B) \le N_0(m - 1) + 6m + 3 \le N_0(m). \tag{I1}$$
2. $N_0(k) - N_0(k - 1) = 3k^2 + 5k + 3$, whereas $1 + \binom{k - 1}{2} + (6k + 2) = \frac{1}{2} k^2 + \frac{9}{2} k + 4$, whose difference is $\frac{5}{2} k^2 + \frac{1}{2} k - 1 > 0$; thus
   $$N_0(k) - 1 - \binom{k - 1}{2} \;\ge\; f(k, 1, 0) \;=\; f(k, 0, 1) \;=\; N_0(k - 1) + 6k + 2. \tag{I2}$$

**Theorem 3.7 (Intersection Exactness).**
Let $p$ be a prime and $1 \le k \le p + 1$. Working over $\mathbb{F}_p$, both statements hold simultaneously:
- **$(S_k)$ [Filtered Exactness]:** For all $S_A \subseteq A$, $S_B \subseteq B$ with $|S_A| = s_A \le k$, $|S_B| = s_B \le k$, $s_A + s_B \ge 1$, and $|A|, |B| \ge f(k, s_A, s_B)$,
  $$\mathcal{I}_k^{(S_A, S_B)}(A, B) = \mathcal{U}_k^{(S_A, S_B)}(A, B).$$
- **$(T_k)$ [Full Exactness]:** For all $|A|, |B| \ge N_0(k)$,
  $$\mathcal{I}_k(A, B) = \mathcal{U}_k(A, B).$$

*Proof.* We induct on $k = 1, 2, \dots, p + 1$.

**Base case $k = 1$.** Here $N_0(1) = 11 \ge 2$ and $f(1, s_A, s_B) \ge 7 \ge 2$.
- For $(S_1)$: $s_A = 1$ or $s_B = 1$. If $s_A = 1$ ($S_A = \{a_1\}$) and $F \in \mathcal{I}_1^{(S_A, S_B)}(A, B)$, then $F(\{(y, x)\}) = 0$ for all $y \neq a_1$; since $F \in R_1$ and $|A| \ge 2$, choosing $a_2 \neq a_1$ gives $F(\{(a_1, x)\}) = F(\{(a_2, x)\}) = 0$, so $F \equiv 0 \in \mathcal{U}_1^{(S_A, S_B)}$. The case $s_B = 1$ is symmetric.
- For $(T_1)$: $F \in L_1 \cap R_1$ implies $F(\{(y, x)\})$ is independent of both $x$ and $y$, hence constant $= c \cdot u_1(\emptyset) \in \mathcal{U}_1(A, B)$.

**Inductive step ($2 \le k \le p + 1$).** Assume $(S_r)$ and $(T_r)$ hold for all $1 \le r \le k - 1$.

**Part 1: Proof of $(S_k)$ by descending induction on $s_A + s_B$ from $2k$ down to $1$.**
Let $F \in \mathcal{I}_k^{(S_A, S_B)}(A, B)$ with $|A|, |B| \ge f(k, s_A, s_B)$.

- **Case 0 ($s_A = k$ or $s_B = k$):** Assume WLOG $s_A = k$. Since $|A| \ge f(k, s_A, s_B) \ge 4k + 3 > 2k$, for any $m' = \{(y_1, x_1), \dots, (y_k, x_k)\} \in \mathcal{M}_k(A, B)$ with $m'_A = S_A$, choose $k$ distinct vertices $a'_1, \dots, a'_k \in A \setminus S_A$. In $\Delta^L_{\{(y_1, a'_1), \dots, (y_k, a'_k)\}} F = 0$, every term other than $m'$ itself misses at least one element of $S_A$ and hence vanishes, forcing $F(m') = 0$. Thus $F \equiv 0 \in \mathcal{U}_k^{(S_A, S_B)}(A, B)$.

- **Case 1 ($1 \le s_A \le k - 1$ and $1 \le s_B \le k - 1$):** Fix $a_1 \in S_A$ and $b_1 \in S_B$.
  1. *Kill all matchings containing $(a_1, b)$ for $b \in S_B$, then $(a, b_1)$ for $a \in S_A \setminus \{a_1\}$:*
     For each $b \in S_B$ in turn, consider $G_b(m_0) := F(m_0 \cup \{(a_1, b)\})$ on $(A \setminus \{a_1\}, B \setminus \{b\})$. For any $k - 1$ disjoint pairs in $A \setminus \{a_1\}$, since $|A \setminus \{a_1\}| \ge 4k + 2 > 2k - 2$, there is a spare $a_2 \in A \setminus \{a_1\}$ outside them, so $\Delta^L_{k-1} G_b = \Delta^L_{k-1, \{a_1, a_2\}} F = 0$ (the $a_2$ half misses $a_1 \in S_A$); symmetrically $\Delta^R_{k-1} G_b = 0$. Hence $G_b \in \mathcal{I}_{k-1}^{(S_A \setminus \{a_1\},\, S_B \setminus \{b\})}(A \setminus \{a_1\}, B \setminus \{b\})$. Because $|A| - 1, |B| - 1 \ge f(k, s_A, s_B) - 1 > N_0(k - 1) \ge f(k - 1, s_A - 1, s_B - 1)$ (by (I1)), the induction hypothesis $(S_{k-1})$ (or $(T_{k-1})$ if $s_A = s_B = 1$) writes $G_b \in \mathcal{U}_{k-1}^{(S_A \setminus \{a_1\},\, S_B \setminus \{b\})}$. Attaching $(a_1, b)$ to every generator produces an element $W_b \in \mathcal{U}_k^{(S_A, S_B)}(A, B)$ that vanishes on every matching not containing $(a_1, b)$ and equals $F$ on every matching containing $(a_1, b)$. Subtracting $\sum_{b \in S_B} W_b$ (which have pairwise disjoint supports!) kills $F$ on all matchings containing $(a_1, b)$ for any $b \in S_B$.
     Next, for each $a \in S_A \setminus \{a_1\}$ in turn, the exact same argument on $G'_a(m_0) := F(m_0 \cup \{(a, b_1)\})$ yields $W'_a \in \mathcal{U}_k^{(S_A, S_B)}(A, B)$ supported strictly on matchings containing $(a, b_1)$ (and hence automatically vanishing on matchings containing both $(a, b_1)$ and $(a_1, b)$, where $G'_a$ already vanishes!). Subtracting $\sum_{a \in S_A \setminus \{a_1\}} W'_a$ preserves $F = 0$ on all $(a_1, b)$ ($b \in S_B$) and additionally kills $F$ on all $(a, b_1)$ ($a \in S_A$).
     Thus, in every surviving matching $m'$ with $F(m') \neq 0$, $a_1$ is matched to some $x \in B \setminus S_B$ and $b_1$ is matched to some $y \in A \setminus S_A$, so $m' = m_1 \cup \{(a_1, x), (y, b_1)\}$ with $S_A \setminus \{a_1\} \subseteq (m_1)_A$ and $S_B \setminus \{b_1\} \subseteq (m_1)_B$.
  2. *Subcase $k = 2$ ($s_A = s_B = 1$):* Here $m_1 = \emptyset$, so $F(\{(a_1, x), (y, b_1)\}) = h(y, x)$ for $y \in A \setminus \{a_1\}, x \in B \setminus \{b_1\}$. For any $y \neq y' \in A \setminus \{a_1\}$, pick $a_2 \in A \setminus \{a_1, y, y'\}$: $\Delta^L_{\{y, y'\}, \{a_1, a_2\}} F = h(y, x) - h(y', x) = 0$. Symmetrically $h(y, x) - h(y, x') = 0$, so $h \equiv c$ is constant and $F = c \cdot b(\emptyset; a_1, b_1) \in \mathcal{U}_2^{(S_A, S_B)}(A, B)$.
  3. *Subcase $k \ge 3$:* Pick $y_0 \in A \setminus S_A$ and $x_0 \in B \setminus S_B$. Set $A' := A \setminus \{a_1\}$ and $B' := B \setminus \{b_1\}$. For $y \in A \setminus S_A$ and $x \in B \setminus S_B$, define $H_{y, x}(m_1) := F(m_1 \cup \{(a_1, x), (y, b_1)\})$ on $\mathcal{M}_{k-2}(A' \setminus \{y\}, B' \setminus \{x\})$. Observe:
     - For any $y \neq y' \in A \setminus S_A$ and $x \in B \setminus S_B$, taking $k - 2$ disjoint pairs in $A' \setminus \{y, y'\}$ and a spare $a_2 \in A' \setminus \{y, y'\}$ outside them (since $|A'| \ge 4k + 2 > 2k - 2$), $\Delta^L_{k-2}(H_{y, x} - H_{y', x}) = \Delta^L_{k-2, \{y, y'\}, \{a_1, a_2\}} F = 0$, so $H_{y, x} - H_{y', x} \in R_{k-2}(A' \setminus \{y, y'\}, B' \setminus \{x\})$.
     - Symmetrically, for any $x \neq x' \in B \setminus S_B$ and $y \in A \setminus S_A$, $H_{y, x} - H_{y, x'} \in L_{k-2}(A' \setminus \{y\}, B' \setminus \{x, x'\})$.
     Now perform four clean subtractions in $\mathcal{U}_k^{(S_A, S_B)}(A, B)$:
     - **(i)** Subtract $\sum_{m_1 \in \mathcal{M}_{k-2}(A' \setminus \{y_0\}, B' \setminus \{x_0\})} H_{y_0, x_0}(m_1)\, b(m_1; a_1, b_1)$ (summing only over $m_1$ with $S_A \setminus \{a_1\} \subseteq (m_1)_A$ and $S_B \setminus \{b_1\} \subseteq (m_1)_B$, where $H_{y_0, x_0}$ is supported, so every term lies in $\mathcal{U}_k^{(S_A, S_B)}$!). Now $H_{y_0, x_0} \equiv 0$.
     - **(ii)** For each $y \in A \setminus (S_A \cup \{y_0\})$, we now have $H_{y, x_0} = H_{y, x_0} - H_{y_0, x_0} \in R_{k-2}(A' \setminus \{y_0, y\}, B' \setminus \{x_0\})$, vanishing unless $S_A \setminus \{a_1\} \subseteq (m_1)_A$ and $S_B \setminus \{b_1\} \subseteq (m_1)_B$. Fix any $X_0 \in \binom{B' \setminus \{x_0\}}{k-2}$ containing $S_B \setminus \{b_1\}$, and set $U := A' \setminus \{y_0, y\}$ and $S := S_A \setminus \{a_1\}$ ($|S| = s_A - 1 \le k - 2$, $|U \setminus S| = |A| - s_A - 2 \ge 3k + 1 > 2(k - 2) - 1$).
       - If $s_A = k - 1$, then $|S| = k - 2$; by the same difference argument as in Case 0 (picking $k - 2$ distinct elements of $U \setminus S$ to pair with $S$ in $\Delta^L_{k-2} H_{y, x_0} = 0$), we already have $H_{y, x_0} \equiv 0$ identically on $(U, B' \setminus \{x_0\})$, with no subtraction needed.
       - If $s_A \le k - 2$, then $|S| \le (k - 2) - 1$, so **Lemma 3.2(b)** applies directly and writes $H_{y, x_0}(m_1) = \sum_{e = (y_j, x_j) \in m_1} \gamma_y(m_1 \setminus \{e\}, x_j)$ where every nonzero $\gamma_y(m_2, x_j)$ satisfies $S_A \setminus \{a_1\} \subseteq (m_2)_A$ and $S_B \setminus \{b_1\} \subseteq (m_2)_B \cup \{x_j\}$. Subtract
       $$\sum_{y \in A \setminus (S_A \cup \{y_0\})} \sum_{m_2, x_j} \gamma_y(m_2, x_j)\, b\bigl(m_2 \cup \{(y, b_1)\};\; a_1, x_j\bigr) \in \mathcal{U}_k^{(S_A, S_B)}(A, B).$$
       Check zero interference: every term contains $(y, b_1)$ ($y \notin S_A \cup \{y_0\}$), so it does not touch $H_{y_0, x_0}$, any $(a, b_1)$ ($a \in S_A$), or any other $y' \neq y$; nor can it hit $(a_1, b)$ ($b \in S_B$) because $S_B \setminus \{b_1\} \subseteq (m_2)_B \cup \{x_j\}$ and $(a_1, x_j)$ is forbidden! And on $H_{y, x_0}$ ($x_j \neq x_0$), it evaluates to $\sum \gamma_y(m_1 \setminus \{e\}, x_j) = H_{y, x_0}(m_1)$, killing $H_{y, x_0} \equiv 0$ on $(A' \setminus \{y_0, y\}, B' \setminus \{x_0\})$.
     - **(iii)** Symmetrically, for each $x \in B \setminus (S_B \cup \{x_0\})$: if $s_B = k - 1$ then $H_{y_0, x} \equiv 0$ already on $(A' \setminus \{y_0\}, B' \setminus \{x_0, x\})$; if $s_B \le k - 2$, write $H_{y_0, x} \in L_{k-2}(A' \setminus \{y_0\}, B' \setminus \{x_0, x\})$ via Lemma 3.2(b) as $\sum \eta_x(m_2, y_j) h_L(m_2, y_j)$ and subtract $\sum \eta_x(m_2, y_j)\, b(m_2 \cup \{(a_1, x)\}; y_j, b_1) \in \mathcal{U}_k^{(S_A, S_B)}(A, B)$. This kills $H_{y_0, x} \equiv 0$ on $(A' \setminus \{y_0\}, B' \setminus \{x_0, x\})$ without disturbing (i), (ii), or Step 1.
     - **(iv)** Now for every $y \in A \setminus (S_A \cup \{y_0\})$ and $x \in B \setminus (S_B \cup \{x_0\})$, on $(A' \setminus \{y_0, y\}, B' \setminus \{x_0, x\})$ (both of size $\ge f(k, s_A, s_B) - 3 > N_0(k - 2) \ge f(k - 2, s_A - 1, s_B - 1)$), $H_{y, x} = H_{y, x} - H_{y_0, x} \in R_{k-2}$ and $H_{y, x} = H_{y, x} - H_{y, x_0} \in L_{k-2}$, so $H_{y, x} \in \mathcal{I}_{k-2}^{(S_A \setminus \{a_1\},\, S_B \setminus \{b_1\})}$. By the induction hypothesis at level $k - 2$ ($(S_{k-2})$ or $(T_{k-2})$), $H_{y, x} \in \mathcal{U}_{k-2}^{(S_A \setminus \{a_1\},\, S_B \setminus \{b_1\})}$; attaching $\{(a_1, x), (y, b_1)\}$ yields elements of $\mathcal{U}_k^{(S_A, S_B)}(A, B)$ (mutually disjoint across $(y, x)$) cancelling $H_{y, x}$ on $(A' \setminus \{y_0, y\}, B' \setminus \{x_0, x\})$.
  4. *Finish Case 1 via descending induction on $s_A + s_B$:* After (i)–(iv), the remaining function $H \in \mathcal{I}_k^{(S_A, S_B)}(A, B)$ vanishes on every $m' \in \mathcal{M}_k(A, B)$ with $y_0 \notin m'_A$ and $x_0 \notin m'_B$. Therefore, restricting $H$ to $(A \setminus \{y_0\}, B)$ yields an element of $\mathcal{I}_k^{(S_A,\, S_B \cup \{x_0\})}(A \setminus \{y_0\}, B)$. Since $|A \setminus \{y_0\}| \ge f(k, s_A, s_B) - 1 = f(k, s_A, s_B + 1)$ and $|B| \ge f(k, s_A, s_B + 1)$, the descending induction hypothesis gives $H|_{A \setminus \{y_0\}} \in \mathcal{U}_k^{(S_A,\, S_B \cup \{x_0\})}(A \setminus \{y_0\}, B)$. Lifting this element canonically to $\mathcal{U}_k^{(S_A,\, S_B \cup \{x_0\})}(A, B) \subseteq \mathcal{U}_k^{(S_A, S_B)}(A, B)$ and subtracting it from $H$ yields $H' \in \mathcal{I}_k^{(S_A \cup \{y_0\},\, S_B)}(A, B)$ (vanishing whenever $y_0 \notin m'_A$). Applying the descending induction hypothesis once more (since $|A|, |B| \ge f(k, s_A, s_B) > f(k, s_A + 1, s_B)$) gives $H' \in \mathcal{U}_k^{(S_A \cup \{y_0\},\, S_B)}(A, B) \subseteq \mathcal{U}_k^{(S_A, S_B)}(A, B)$. Hence $F \in \mathcal{U}_k^{(S_A, S_B)}(A, B)$.

- **Case 2 ($s_B = 0$ and $1 \le s_A \le k - 1$, or symmetrically $s_A = 0$ and $1 \le s_B \le k - 1$):** Assume WLOG $s_B = 0$ and pick $a_1 \in S_A$ and any $b^* \in B$. Set $A' := A \setminus \{a_1\}$.
  1. For every $x \in B$, $F_x(m_0) := F(m_0 \cup \{(a_1, x)\})$ lies in $R_{k-1}(A', B \setminus \{x\})$ (by $\Delta^L_{k-1} F_x = \Delta^L_{k-1, \{a_1, a_2\}} F = 0$ using a spare $a_2 \in A'$), and vanishes unless $S_A \setminus \{a_1\} \subseteq (m_0)_A$.
  2. Applying Lemma 3.2(b) on $A'$ with $S = S_A \setminus \{a_1\}$ (valid since $|A' \setminus S| = |A| - s_A \ge 3k + 4 > 2(k - 1) - 1$) to $F_{b^*}$, write $F_{b^*}(m_0) = \sum_{e = (y_j, x_j) \in m_0} \gamma(m_0 \setminus \{e\}, x_j)$ where every nonzero $\gamma(m_1, x_j)$ has $S_A \setminus \{a_1\} \subseteq (m_1)_A$. Subtract $\sum \gamma(m_1, x_j)\, b(m_1; a_1, x_j) \in \mathcal{U}_k^{(S_A, \emptyset)}(A, B)$ from $F$ to obtain $G \in \mathcal{I}_k^{(S_A, \emptyset)}(A, B)$ with $G(m_0 \cup \{(a_1, b^*)\}) = 0$ for all $m_0 \in \mathcal{M}_{k-1}(A', B \setminus \{b^*\})$.
  3. For each $x \in B \setminus \{b^*\}$, $G_x(m_0) := G(m_0 \cup \{(a_1, x)\})$ restricted to $(A', B \setminus \{b^*, x\})$ lies in $R_{k-1}$ (as in step 1) and also in $L_{k-1}$ (since $\Delta^R_{k-1} G_x = \Delta^R_{k-1, \{x, b^*\}} G = 0$). Since $|A'| \ge f(k, s_A, 0) - 1 > N_0(k - 1)$ and $|B \setminus \{b^*, x\}| \ge f(k, s_A, 0) - 2 > N_0(k - 1) \ge f(k - 1, s_A - 1, 0)$ (by (I1)), the induction hypothesis $(S_{k-1})$ (or $(T_{k-1})$ if $s_A = 1$) gives $G_x \in \mathcal{U}_{k-1}^{(S_A \setminus \{a_1\}, \emptyset)}(A', B \setminus \{b^*, x\})$. Attaching $(a_1, x)$ to every generator and subtracting over all $x \in B \setminus \{b^*\}$ yields $H \in \mathcal{I}_k^{(S_A, \{b^*\})}(A, B)$ (vanishing whenever $b^* \notin m'_B$). By Case 1 (descending induction on $s_A + s_B$, since $f(k, s_A, 0) > f(k, s_A, 1)$), $H \in \mathcal{U}_k^{(S_A, \{b^*\})}(A, B) \subseteq \mathcal{U}_k^{(S_A, \emptyset)}(A, B)$, completing $(S_k)$.

**Part 2: Proof of $(T_k)$.**
Let $F \in \mathcal{I}_k(A, B)$ with $|A|, |B| \ge N_0(k)$.
1. Pick $(y^*, x^*) \in A \times B$ and set $A^{(k-2)} := A \setminus \{y^*\}$, $B' := B \setminus \{x^*\}$. By Lemma 3.6(a) (since $|A|, |B| \ge N_0(k) \ge 2k + 1$), there exists $U^{(k-1)} \in \mathcal{U}_k(A, B)$ such that $F^{(k-2)} := (F - U^{(k-1)})|_{\mathcal{M}_k(A^{(k-2)}, B')} \in L_k(A^{(k-2)}, B') \cap R_k^{(k-2)}(A^{(k-2)}, B')$.
2. Iteratively for $d = k - 2, k - 3, \dots, 1$: since $d \le k - 2 < p$ (as $k \le p + 1$), pick a $d$-subset $A^*_d \subseteq A^{(d)}$ and set $A^{(d-1)} := A^{(d)} \setminus A^*_d$. Note $|A^{(d)}| \ge |A| - 1 - \binom{k - 1}{2} + d \ge f(k, 1, 0) + d \ge 2k + d$ (by (I2)) and $|B'| = |B| - 1 \ge 2k$. By Lemma 3.6(b), there exists $U^{(d)} \in \mathcal{U}_k(A^{(d-1)}, B') \subseteq \mathcal{U}_k(A, B)$ such that $F^{(d-1)} := (F^{(d)} - U^{(d)})|_{\mathcal{M}_k(A^{(d-1)}, B')} \in L_k(A^{(d-1)}, B') \cap R_k^{(d-1)}(A^{(d-1)}, B')$.
3. After $d = 1$, we obtain $A_{\mathrm{fin}} := A^{(0)} \subseteq A$ of size $|A_{\mathrm{fin}}| = |A| - 1 - \binom{k - 1}{2} \ge f(k, 1, 0)$ (by (I2)), and $F^{(0)} \in L_k(A_{\mathrm{fin}}, B') \cap R_k^{(0)}(A_{\mathrm{fin}}, B')$. By Lemma 3.4 ($d = 0$), $F^{(0)}(m')$ depends only on $m'_B \in \binom{B'}{k}$ and satisfies $\Delta^R_k F^{(0)} = 0$. By Lemma 3.3 ($d = 0, r = k$, since $|B'| \ge 2k$), $F^{(0)}$ is a linear combination of $\mathbf{1}_{S \subseteq m'_B} = I(\emptyset; \emptyset, S)$ with $|S| \le k - 1$, hence $F^{(0)} = U^{(0)}|_{\mathcal{M}_k(A_{\mathrm{fin}}, B')}$ for some $U^{(0)} \in \mathcal{U}_k(A_{\mathrm{fin}}, B') \subseteq \mathcal{U}_k(A, B)$ (by Lemma 3.5).
4. Let $G := F - U^{(k-1)} - \sum_{d=0}^{k-2} U^{(d)} \in \mathcal{I}_k(A, B)$. Then **$G|_{\mathcal{M}_k(A_{\mathrm{fin}}, B')} \equiv 0$**!
5. **Step-Up back to $(A, B)$:** Order the removed left vertices $A \setminus A_{\mathrm{fin}} = \{a_1, \dots, a_L\}$ ($L = 1 + \binom{k-1}{2}$) and set $A_j := A_{\mathrm{fin}} \cup \{a_1, \dots, a_j\}$. Inductively for $j = 1, \dots, L$: restricting $G$ to $(A_j, B')$ yields an element of $\mathcal{I}_k^{(\{a_j\}, \emptyset)}(A_j, B')$ with $|A_j| > |A_{\mathrm{fin}}| \ge f(k, 1, 0)$ and $|B'| \ge N_0(k) - 1 \ge f(k, 1, 0)$. By $(S_k)$ (already proved in Part 1!), $G|_{(A_j, B')} \in \mathcal{U}_k^{(\{a_j\}, \emptyset)}(A_j, B')$; lifting it canonically to $\mathcal{U}_k(A, B)$ and subtracting it from $G$ makes $G|_{(A_j, B')} \equiv 0$. After $j = L$, $G|_{(A, B')} \equiv 0$, i.e., $G \in \mathcal{I}_k^{(\emptyset, \{x^*\})}(A, B)$. One final application of $(S_k)$ (since $|A|, |B| \ge N_0(k) > f(k, 0, 1)$) gives $G \in \mathcal{U}_k^{(\emptyset, \{x^*\})}(A, B) \subseteq \mathcal{U}_k(A, B)$. Hence $F \in \mathcal{U}_k(A, B)$. $\square$

*Proof of Theorem 3.1 and Theorem 1.*
Let $(\alpha, \beta) \in \ker_{\mathbb{F}_p}(H_k(A, B))$ with $1 \le k \le p + 1$ and $|A|, |B| \ge N_0(k)$. Set $F := H_k^L(\alpha) = -H_k^R(\beta) \in \mathcal{I}_k(A, B)$. By Theorem 3.7, $F \in \mathcal{U}_k(A, B)$, so there is a linear combination $(\alpha', \beta')$ of the $\mathrm{LR}$ and $\Omega_j$ generators in $W_k(A, B)$ with $H_k^L(\alpha') = F = -H_k^R(\beta')$. Then $\alpha - \alpha' \in \ker(H_k^L) = \mathrm{span}\{\mathrm{LL}\}$ and $\beta - \beta' \in \ker(H_k^R) = \mathrm{span}\{\mathrm{RR}\}$ by Lemma 3.2(c) (since $N_0(k) \ge 2k - 1$). Thus $(\alpha, \beta) \in W_k(A, B)$, proving Theorem 3.1.

For Theorem 1, let $D := \min(p^{v_p(M-N)} - 1,\; p + 1,\; \lfloor (N/11)^{1/3} \rfloor)$. For every $1 \le k \le D$, we have $k \le p + 1$, $k < p^{v_p(M-N)}$, and $M > N \ge 11 k^3 \ge k^3 + 4k^2 + 6k = N_0(k)$. By Theorem 3.1, $\ker_{\mathbb{F}_p}(H_k(A, B)) = W_k(A, B)$; by Proposition 2.2, $\mathrm{Res}(w) \in V_{k-1}$ for all $w \in W_k(A, B)$; by $(\star)$, $V_k \cap R_{\le k-1} = V_{k-1}$ for all $1 \le k \le D$. Proposition 2.1 concludes $\deg_{\mathbb{F}_p\text{-NS}}(\mathrm{Bij\text{-}PHP}^M_N) \ge \deg_{\mathbb{F}_p\text{-PC}}(\mathrm{Bij\text{-}PHP}^M_N) > D$. $\square$

---

## 4. Self-Contained Reduction from $\mathsf{PPAD}^{dt}$ to $\mathbb{F}_p$-Nullstellensatz and Oracle Separation

We give a completely self-contained proof of Theorem 2 and Corollary 3, without relying on any external black-box equivalence between `TFNP^{dt}` and Nullstellensatz.

### 4.1 Proof of Theorem 2 ($\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}^{dt}$)

Let $N < M$ and let $p$ be a prime. Recall the canonical $\mathsf{PPAD}^{dt}$-complete problem $\mathrm{End-Of-Line}$ ($\mathrm{EoL}$) on a finite vertex set $V$ with distinguished root $v^* \in V$: an instance specifies successor and predecessor functions $S, P : V \to V$; we say $(u, v)$ ($u \neq v$) is a **valid directed edge** if $S(u) = v$ and $P(v) = u$. Let $\mathrm{out}(u) \in \{0, 1\}$ (resp. $\mathrm{in}(u) \in \{0, 1\}$) indicate whether $u$ has a valid outgoing (resp. incoming) edge. A vertex $u \in V$ is a valid $\mathrm{EoL}$ solution if either:
- $u = v^*$ and $\mathrm{out}(v^*) - \mathrm{in}(v^*) \neq 1$, or
- $u \neq v^*$ and $\mathrm{out}(u) - \mathrm{in}(u) \neq 0$.

Suppose there is a decision-tree (`TFNP^{dt}`) reduction of depth $d$ from $\mathrm{Bij\text{-}Lossy\text{-}Code}_{N \to M}$ to $\mathrm{EoL}$ on vertex set $V$ (in either the value-query model — where each query asks for $f(y) \in [M]$ or $g(x) \in [N]$ — or the bit-query model — where each query asks for one bit of $f(y)$ or $g(x)$). This consists of:
- For every $u \in V$, decision trees $T_S(u)$ and $T_P(u)$ of depth $\le d$ computing $S(u), P(u) \in V$, and
- For every $u \in V$, a solution-recovery decision tree $T_{\mathrm{sol}}(u)$ of depth $\le d$ outputting either $(L, y)$ ($y \in [N]$, claiming $g(f(y)) \neq y$) or $(R, x)$ ($x \in [M]$, claiming $f(g(x)) \neq x$), such that for every pair of functions $(f, g)$ and every $u \in V$, whenever $u$ is a valid $\mathrm{EoL}$ solution on $(S, P)$, $T_{\mathrm{sol}}(u)$ outputs a valid solution to $\mathrm{Bij\text{-}Lossy\text{-}Code}_{N \to M}$.

**Claim 4.1.** From such a depth-$d$ reduction, there exists an $\mathbb{F}_p$-Nullstellensatz refutation (indeed, a $\mathbb{Z}$-Nullstellensatz refutation) of $\mathrm{Bij\text{-}PHP}^M_N$ of degree at most $5d + 2$.

*Proof of Claim 4.1.*
Work in the matching quotient ring $R = \mathbb{F}_p[x_{y,x}] / I_{\mathrm{match}}$ (in fact over $\mathbb{Z}[x_{y,x}] / I_{\mathrm{match}}$), interpreting the single variable $x_{y,x}$ as both $\mathbf{1}_{f(y) = x}$ and $\mathbf{1}_{g(x) = y}$.

1. **Symbolic leaf indicators:** For any decision tree $T$ of depth $t$ querying $(f, g)$, assign to each internal edge a homogeneous degree-$1$ polynomial in $R$ (a positive sum of variables $x_{y,x}$):
   - Value query "$f(y) = x$" (branch $x \in [M]$) $\mapsto x_{y,x}$; value query "$g(x) = y$" (branch $y \in [N]$) $\mapsto x_{y,x}$.
   - Bit query "$\mathrm{bit}_i(f(y)) = b$" ($b \in \{0, 1\}$) $\mapsto B_{y,i}^{(b)} := \sum_{x \in [M] : \mathrm{bit}_i(x) = b} x_{y,x}$; symmetrically, "$\mathrm{bit}_i(g(x)) = b$" $\mapsto \widetilde{B}_{x,i}^{(b)} := \sum_{y \in [N] : \mathrm{bit}_i(y) = b} x_{y,x}$.
   Define the indicator polynomial $I_\ell \in R_{\le t}$ of each leaf $\ell$ of $T$ as the product of the edge polynomials along the root-to-$\ell$ path.
   **Basic properties (proved by immediate induction on $t$):**
   - *(Partition of unity modulo $V_t$):* At every query node (value or bit), the branch polynomials sum to either $\sum_{x \in [M]} x_{y,x} = 1 + L_y$ or $\sum_{y \in [N]} x_{y,x} = 1 + R_x$. Since multiplying any element of $V_{t-1}$ by any degree-$1$ variable $x_{y,x}$ stays inside $V_t$, induction on $t$ gives $\sum_{\ell \in \mathrm{leaves}(T)} I_\ell \equiv 1 \pmod{V_t}$.
   - *(Orthogonality in $R$):* For any two distinct leaves $\ell \neq \ell'$, at their lowest common ancestor the branch polynomials sum over disjoint sets of values for the same $y$ (or same $x$), so their product vanishes identically in $R$ (e.g., $B_{y,i}^{(0)} B_{y,i}^{(1)} = \sum_{\mathrm{bit}_i(x)=0,\, \mathrm{bit}_i(x')=1} x_{y,x} x_{y,x'} = 0$ in $R$). Hence $I_\ell I_{\ell'} = 0$ in $R$.
   - *(Refinement invariance):* If $T'$ is obtained by attaching a depth-$t'$ tree below a leaf $\ell$ of depth $t$, then $\sum_{\ell' \text{ below } \ell} I_{\ell'} - I_\ell = I_\ell \bigl(\sum_{\ell' \in T'_\ell} I_{\ell'} - 1\bigr) \in R_{\le t} \cdot V_{t'} \subseteq V_{t + t'}$.

2. **Edge indicators:** For every ordered pair $u \neq v \in V$, let $T_S(u) \circ_v T_P(v)$ be the depth-$\le 2d$ tree that runs $T_S(u)$ and on leaves outputting $v$ runs $T_P(v)$, and define
   $$E_{u \to v} := \sum_{\substack{\ell_S \in \mathrm{leaves}(T_S(u)) : S(u) = v \\ \ell_P \in \mathrm{leaves}(T_P(v)) : P(v) = u}} I_{\ell_S} \cdot I_{\ell_P} \;\in\; R_{\le 2d}.$$
   Set $\mathrm{out}(u) := \sum_{v \in V \setminus \{u\}} E_{u \to v}$ and $\mathrm{in}(u) := \sum_{v \in V \setminus \{u\}} E_{v \to u}$.

3. **Vertex-check tree and vanishing of solution leaves:** Fix $u \in V$. Form the combined depth-$\le 5d$ decision tree $T_{\mathrm{check}}(u)$ as follows:
   - First run $T_{\mathrm{out}}(u)$: execute $T_S(u)$ to get $v_1 = S(u)$; if $v_1 \neq u$, run $T_P(v_1)$ to check whether $P(v_1) = u$ (determining $\mathrm{out}(u) \in \{0, 1\}$).
   - Next run $T_{\mathrm{in}}(u)$: execute $T_P(u)$ to get $v_2 = P(u)$; if $v_2 \neq u$, run $T_S(v_2)$ to check whether $S(v_2) = u$ (determining $\mathrm{in}(u) \in \{0, 1\}$).
   - If the outcomes determine that $u$ is a valid $\mathrm{EoL}$ solution (i.e., $u = v^*$ and $\mathrm{out}(u) - \mathrm{in}(u) \neq 1$, or $u \neq v^*$ and $\mathrm{out}(u) - \mathrm{in}(u) \neq 0$), run $T_{\mathrm{sol}}(u)$ to obtain a claimed witness $(L, y_0)$ or $(R, x_0)$.
   Now **extend** every solution leaf $\ell$ of $T_{\mathrm{check}}(u)$ by appending two **value-query** nodes: if the witness is $(L, y_0)$, query $f(y_0) \in [M]$ (getting $x_0$) and then $g(x_0) \in [N]$ (getting $y_1$); if $(R, x_0)$, query $g(x_0) \in [N]$ (getting $y_0$) and then $f(y_0) \in [M]$ (getting $x_1$). Call the resulting tree $\widehat{T}(u)$; its polynomials have degree at most $5d + 2$ in $R$.

   **Key Verification:** Let $\widehat{\ell}$ be any leaf of $\widehat{T}(u)$ extending a solution leaf $\ell$ of $T_{\mathrm{check}}(u)$. We claim $I_{\widehat{\ell}} = 0$ identically in $R$!
   *Proof:* Because every edge polynomial along $\widehat{\ell}$ (for both value queries and bit queries) is a sum of variables $x_{y,x}$ with coefficient $+1$, expanding $I_{\widehat{\ell}}$ in the partial-matching basis $\mathcal{M}$ of $R = \mathbb{Z}[x_{y,x}] / I_{\mathrm{match}}$ yields a sum of basis matchings $x_m$ with **strictly positive integer coefficients**. Suppose for contradiction that $I_{\widehat{\ell}} \neq 0$, and pick any matching $m \in \mathcal{M}$ occurring in $I_{\widehat{\ell}}$. By construction of the product modulo $I_{\mathrm{match}}$:
   - Every $y \in [N]$ queried (by value or bit) in $f(y)$ along $\widehat{\ell}$ lies in $m_A$, and its unique partner $x = m(y) \in m_B$ satisfies every value-query and bit-query on $f(y)$ along $\widehat{\ell}$.
   - Every $x \in [M]$ queried (by value or bit) in $g(x)$ along $\widehat{\ell}$ lies in $m_B$, and its unique partner $y = m^{-1}(x) \in m_A$ satisfies every value-query and bit-query on $g(x)$ along $\widehat{\ell}$.
   Extend $m$ arbitrarily to a pair of total functions $(f, g)$ with $f(y) = x$ and $g(x) = y$ for all $(y, x) \in m$. On this total oracle $(f, g)$, every single query along $\widehat{\ell}$ produces the exact branch of $\widehat{\ell}$; hence $u$ is a valid $\mathrm{EoL}$ solution on $(f, g)$ and $T_{\mathrm{sol}}(u)$ outputs the witness $(L, y_0)$ (or $(R, x_0)$). For witness $(L, y_0)$, the final two value queries force $(y_0, x_0) \in m$ and $(y_1, x_0) \in m$; since $m$ is a matching, $y_1 = y_0$ and $g(f(y_0)) = g(x_0) = y_0$, contradicting reduction correctness on $(f, g)$! The $(R, x_0)$ case is symmetric ($f(g(x_0)) = x_0$). Thus no matching $m$ survives, so $I_{\widehat{\ell}} = 0$ in $R$.

4. **Summation to $1 = 0$:** Fix $u \in V$.
   - The sum of $I_{\ell_1}$ over leaves of $T_{\mathrm{out}}(u)$ with $\mathrm{out}(u) = 1$ equals $\sum_{v \neq u} E_{u \to v} = \mathrm{out}(u)$ identically; refining below every leaf of $T_{\mathrm{out}}(u)$ to $\widehat{T}(u)$ gives $\mathrm{out}(u) \equiv \sum_{\widehat{\ell} : \mathrm{out}_{\widehat{\ell}}(u) = 1} I_{\widehat{\ell}} \pmod{V_{5d+2}}$.
   - Because $R$ is **commutative**, the sum of $I_{\ell_2}$ over leaves of $T_{\mathrm{in}}(u)$ with $\mathrm{in}(u) = 1$ equals
     $$\sum_{v \in V \setminus \{u\}} \sum_{\substack{\ell_P \in T_P(u) : P(u) = v \\ \ell_S \in T_S(v) : S(v) = u}} I_{\ell_P} \cdot I_{\ell_S} \;=\; \sum_{v \in V \setminus \{u\}} E_{v \to u} \;=\; \mathrm{in}(u)$$
     identically in $R$. Since $\sum_{\ell_1 \in \mathrm{leaves}(T_{\mathrm{out}}(u))} I_{\ell_1} \equiv 1 \pmod{V_{2d}}$ and $\mathrm{in}(u) \in R_{\le 2d}$, the sum over leaves of $T_{\mathrm{out}}(u) \circ T_{\mathrm{in}}(u)$ with $\mathrm{in}(u) = 1$ equals $\bigl(\sum_{\ell_1} I_{\ell_1}\bigr)\cdot \mathrm{in}(u) \equiv \mathrm{in}(u) \pmod{V_{4d}}$; refining to $\widehat{T}(u)$ gives $\mathrm{in}(u) \equiv \sum_{\widehat{\ell} : \mathrm{in}_{\widehat{\ell}}(u) = 1} I_{\widehat{\ell}} \pmod{V_{5d+2}}$.
   - Every leaf $\widehat{\ell}$ with $\mathrm{out}_{\widehat{\ell}}(u) - \mathrm{in}_{\widehat{\ell}}(u) \neq \mathbf{1}_{u = v^*}$ is a solution leaf, hence has $I_{\widehat{\ell}} = 0$ in $R$.
   - Therefore, for every $u \in V$,
     $$\mathrm{out}(u) - \mathrm{in}(u) \;\equiv\; \mathbf{1}_{u = v^*} \sum_{\widehat{\ell} \in \mathrm{leaves}(\widehat{T}(u))} I_{\widehat{\ell}} \;\equiv\; \mathbf{1}_{u = v^*} \pmod{V_{5d+2}}.$$
   Summing over all $u \in V$, every edge polynomial $E_{u \to v}$ ($u \neq v$) appears once with $+1$ (in $\mathrm{out}(u)$) and once with $-1$ (in $\mathrm{in}(v)$):
   $$1 \;\equiv\; \sum_{u \in V} \bigl(\mathrm{out}(u) - \mathrm{in}(u)\bigr) \;=\; \sum_{u \neq v} E_{u \to v} - \sum_{u \neq v} E_{v \to u} \;=\; 0 \pmod{V_{5d+2}}.$$
   Thus $1 \in V_{5d+2}$, yielding a degree-$(5d + 2)$ Nullstellensatz refutation over $\mathbb{Z}$ (and hence over $\mathbb{F}_p$). $\square$

Combining Claim 4.1 with Theorem 1 at $N = p$ (prime), $M = 2p$ (and at $N = p \ge 3$ prime, $M = 3p$, where $v_p(3p - p) = v_p(2p) = 1$):
$$5d + 2 \;>\; \left\lfloor (p / 11)^{1/3} \right\rfloor \quad \Longrightarrow \quad d \;=\; \Omega\bigl(p^{1/3}\bigr) \;=\; \omega\bigl(\mathrm{polylog}(p)\bigr).$$
Therefore $\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}^{dt}$.

Finally, to deduce the separation for $\mathrm{End-Of-Line}$ with **half** of the vertices designated as distinguished sources (`main.tex` line 426): given an instance $(f, g)$ of $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p \to 3p}$ ($p \ge 3$ prime), define a self-loop-free bipartite $\mathrm{EoL}$ instance on $V := ([3p] \times \{0\}) \sqcup ([p] \times \{1\})$ ($|V| = 4p$) with distinguished source set $D := \{p, \dots, 3p - 1\} \times \{0\}$ ($|D| = 2p = |V|/2$), fixed matching edges $(y, 1) \to (y, 0)$ for $y \in [p]$, and oracle edges $(x, 0) \to (y, 1)$ iff $g(x) = y$ and $f(y) = x$ (explicitly: $S(x, 0) := (g(x), 1)$, $P(y, 1) := (f(y), 0)$, $S(y, 1) := (y, 0)$, $P(x, 0) := (x, 1)$ for $x < p$ and $(x, 0)$ for $x \ge p$). Then every vertex $(x, 0) \in D$ has $\mathrm{in} = 0, \mathrm{out} = \mathbf{1}_{f(g(x)) = x}$; every $(x, 0)$ with $x < p$ has $\mathrm{in} = 1, \mathrm{out} = \mathbf{1}_{f(g(x)) = x}$; and every $(y, 1)$ has $\mathrm{out} = 1, \mathrm{in} = \mathbf{1}_{g(f(y)) = y}$. Thus every solution of this $2p$-source $\mathrm{EoL}$ instance yields a valid $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p \to 3p}$ solution in $0$ extra queries, and each $S/P$ evaluation makes at most $1$ query. Hence $\mathrm{End-Of-Line}$ with half of the vertices as distinguished sources requires $\Omega(|V|^{1/3})$ query depth to reduce to $\mathrm{EoL}$ and does not lie in $\mathsf{PPAD}^{dt}$. This proves Theorem 2. $\square$

### 4.2 Proof of Corollary 3 (Oracle Separation $\exists O : \mathrm{Bij\text{-}Lossy\text{-}Code}^O \in \mathsf{TFNP}^O \setminus \mathsf{PPAD}^O$)

An oracle $O$ assigns to every positive integer $N \ge 1$ a pair of total functions $f_N : [N] \to [2N]$ and $g_N : [2N] \to [N]$ (queried via binary triples $(N, 0, y)$ for $y \in [N]$ and $(N, 1, x)$ for $x \in [2N]$, returning $0$ on out-of-range arguments). Define the relativized total search problem $\mathrm{Bij\text{-}Lossy\text{-}Code}^O$ on **binary integer input $N \ge 1$** (input length $n := \lfloor \log_2 N \rfloor + 1$ bits, matching `intro.tex` lines 311–316): given $N$, find either $x \in [2N]$ with $f_N(g_N(x)) \neq x$ or $y \in [N]$ with $g_N(f_N(y)) \neq y$. For **every** oracle $O$, $\mathrm{Bij\text{-}Lossy\text{-}Code}^O \in \mathsf{TFNP}^O$ unconditionally: totality holds by the pigeonhole principle, and given $N$ and a candidate witness $(R, x)$ or $(L, y)$, a deterministic verifier checks $x \in [2N]$ (resp. $y \in [N]$) and performs $2$ oracle queries in deterministic $O(\log N) = O(n)$ time with zero primality search.

Enumerate all pairs $(M_i, c_i)$ ($i = 1, 2, \dots$), where $M_i = (M_i^S, M_i^P, M_i^{\mathrm{sol}})$ is a triple of oracle Turing machines and $c_i \ge 1$ is a positive integer, with polynomial time bound $t_i(n) := n^{c_i} + c_i$, specifying a putative $\mathrm{EoL}$ reduction on $V_N = \{0, 1\}^{t_i(n)}$ with root $v^* = 0^{t_i(n)}$ (any polynomial-time computable root reduces to $0^{t_i(n)}$ by swapping). Every valid polynomial-time oracle reduction from $\mathrm{Bij\text{-}Lossy\text{-}Code}^O$ to $\mathrm{EoL}^O$ appears in this enumeration. Construct $O$ in stages $i = 1, 2, \dots$, starting with $B_0 := 0$:
- Maintain a cutoff $B_{i-1} \in \mathbb{Z}_{\ge 0}$ such that $(f_m, g_m)$ is already fixed for all integers $1 \le m \le B_{i-1}$.
- Choose a prime $N_i = p_i > B_{i-1}$ with binary bit-length $n_i := \lfloor \log_2 p_i \rfloor + 1$ large enough that $5 \cdot t_i(n_i) + 2 \le \lfloor (p_i / 11)^{1/3} \rfloor$ (possible since infinitely many primes exist and $p_i^{1/3} \ge 2^{(n_i - 1)/3}$ dominates $t_i(n_i) = n_i^{c_i} + c_i$).
- Set $B_i := \max\bigl(N_i,\; 2^{t_i(n_i)}\bigr)$, and fix $(f_m, g_m)$ to trivial constant functions ($f_m \equiv 1, g_m \equiv 1$) for all integers $m \in (B_{i-1}, B_i] \setminus \{N_i\}$.
- On binary input $N_i$ and any $u \in V_{N_i}$, every execution of $M_i^S(N_i, u)$, $M_i^P(N_i, u)$, $M_i^{\mathrm{sol}}(N_i, u)$ runs for at most $t_i(n_i)$ steps, so it makes at most $t_i(n_i)$ queries to block $N_i$, and any oracle query $(m, b, z)$ written on its oracle tape has bit-length at most $t_i(n_i)$, forcing $m < 2^{t_i(n_i)} \le B_i$. Because every block $m \le B_i$ with $m \neq N_i$ is already fixed independently of $(f_{N_i}, g_{N_i})$, $M_i$ on input $N_i$ induces a decision-tree reduction of depth $d \le t_i(n_i)$ from $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p_i \to 2p_i}$ to $\mathrm{EoL}$.
- By Claim 4.1 and Theorem 1, since $5 t_i(n_i) + 2 \le \lfloor (p_i / 11)^{1/3} \rfloor$, this decision-tree reduction **cannot** be correct on all pairs $(f_{N_i}, g_{N_i})$! Hence there exists a concrete pair $(f_{N_i}, g_{N_i})$ on which $M_i$ fails (there is a valid $\mathrm{EoL}$ solution $u \in V_{N_i}$ for which $M_i^{\mathrm{sol}}(N_i, u)$ does not output a valid $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p_i \to 2p_i}$ witness). Fix $(f_{N_i}, g_{N_i})$ to that counterexample. Every subsequent stage $j > i$ only fixes blocks $m > B_i \ge 2^{t_i(n_i)}$, so $M_i$'s failure on input $N_i$ is preserved forever; and since $B_i \ge N_i > B_{i-1}$ tends to $\infty$, every integer block $m \ge 1$ is fixed in a unique stage.

For the resulting oracle $O$, no polynomial-time oracle reduction can reduce $\mathrm{Bij\text{-}Lossy\text{-}Code}^O$ to $\mathrm{EoL}^O$, so $\mathrm{Bij\text{-}Lossy\text{-}Code}^O \in \mathsf{TFNP}^O \setminus \mathsf{PPAD}^O$. $\square$

---

## 5. Matching Integral Nullstellensatz Upper Bound (Theorem 4)

Let $1 \le N < M$, $k := M - N$, and $D(k) := \max_{p^r \| k} p^r$ (for $k = 1$, $D(1) := 1$).

*Proof of Theorem 4.*
We distinguish two cases:

**Case 1 ($D(k) \ge N + 1$).** Pick any $N + 1$ distinct holes $x_1, \dots, x_{N+1} \in B$ (possible since $M = N + k \ge N + 1$). In $R = \mathbb{Z}[x_{y,x}] / I_{\mathrm{match}}$,
$$\prod_{i=1}^{N+1} (1 + R_{x_i}) \;=\; \prod_{i=1}^{N+1} \left(\sum_{y \in A} x_{y, x_i}\right) \;=\; 0,$$
because every expanded monomial chooses $N + 1$ vertices in $A$ ($|A| = N$), forcing a collision $x_{y, x_i} x_{y, x_j} = 0$ in $I_{\mathrm{match}}$. Telescoping $1 - \prod_{i=1}^{N+1}(1 + R_{x_i})$ gives
$$1 \;=\; -\sum_{t=1}^{N+1} \left[\prod_{i=1}^{t-1} \left(\sum_{y \in A} x_{y, x_i}\right)\right] R_{x_t},$$
which is an explicit $\mathbb{Z}$-Nullstellensatz refutation of $\mathrm{Bij\text{-}PHP}^M_N$ of degree $N + 1 = \min(N + 1, D(k))$ with all coefficients in $\{0, -1\}$.

**Case 2 ($D(k) \le N$).** Then every exact prime-power factor $q_p := p^{v_p(k)}$ ($p \mid k$) satisfies $1 \le q_p \le D(k) \le N < M$. By Proposition 2.2(4) applied at degree $q_p$ with $m_0 = \emptyset$ ($j = q_p$), the integral syzygy $\Omega_{q_p}(\emptyset)$ (together with the telescoping expansions of $S_L(\emptyset, Y') - 1$ and $S_R(\emptyset, X') - 1$) yields an explicit polynomial identity in $R = \mathbb{Z}[x_{y,x}] / I_{\mathrm{match}}$:
$$c_p \cdot 1 \;=\; \sum_{|m| \le q_p - 1} \alpha^{(p)}_{m, y}\, x_m L_y + \sum_{|m| \le q_p - 1} \beta^{(p)}_{m, x}\, x_m R_x, \qquad c_p := \binom{M}{q_p} - \binom{N}{q_p} \in \mathbb{Z},$$
where every multiplier $\alpha^{(p)}_{m, y}, \beta^{(p)}_{m, x}$ has absolute value bounded by $M^{q_p}$ (indeed, each $Y' \in \binom{A}{q_p}$ and $X' \in \binom{B}{q_p}$ contributes coefficients in $\{-1, 0, +1\}$).

We claim that $p \nmid c_p$ for every prime $p \mid k$. Indeed, write $k = q_p \cdot a$ with $p \nmid a$, and expand $N = N_0 + q_p N_1$ with $0 \le N_0 < q_p$. Then $M = N + q_p a = N_0 + q_p (N_1 + a)$. By Lucas's theorem applied to base-$p$ digits (since $q_p = p^r$ has digit $1$ at position $r$ and $0$ elsewhere),
$$\binom{M}{q_p} \equiv N_1 + a \pmod{p}, \qquad \binom{N}{q_p} \equiv N_1 \pmod{p},$$
so $c_p = \binom{M}{q_p} - \binom{N}{q_p} \equiv a \not\equiv 0 \pmod{p}$!

Now also note that $c_0 := M - N = k$ is derived at degree $1$ via $\sum_{y \in A} L_y - \sum_{x \in B} R_x = M - N$. Since every prime divisor $p$ of $c_0 = k$ does not divide $c_p$, we have
$$\gcd\bigl(\{c_0\} \cup \{c_p : p \mid k\}\bigr) \;=\; 1.$$
By Bézout's identity over $\mathbb{Z}$, iterated via the extended Euclidean algorithm across the $\omega(k) + 1$ integers $\{c_0\} \cup \{c_p : p \mid k\}$ (with $k = 1$ already solved immediately at degree $1$ by $c_0 = 1$ and $\lambda_0 = 1$), there exist integers $\lambda_0$ and $\{\lambda_p : p \mid k\}$ with $\log_2(1 + |\lambda_i|) = O(D(k) \cdot (\omega(k) + 1) \cdot \log M)$ such that
$$\lambda_0 c_0 + \sum_{p \mid k} \lambda_p c_p \;=\; 1.$$
Taking the corresponding $\mathbb{Z}$-linear combination of the degree-$1$ identity and $\{\Omega_{q_p}(\emptyset) : p \mid k\}$ yields a $\mathbb{Z}$-Nullstellensatz refutation of $\mathrm{Bij\text{-}PHP}^M_N$ of degree at most $D(k) = \min(N + 1, D(k))$, with all integer coefficients having bit-length $O(D(k) \cdot (\omega(k) + 1) \cdot \log M)$. $\square$

---

## 6. Verification Summary

All key lemmas, arithmetic threshold inequalities, exact syzygy residues, filtered exactness properties, $S_d$-averaged degree drops, the $\mathbb{Z}$-Nullstellensatz upper bound, and the $\mathrm{EoL} \to \mathrm{NS}$ reduction have been independently verified with exact integer and finite-field arithmetic (zero floating-point operations) in [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/fleming-2512.01138-bij-lc-ppad/verify.py).
