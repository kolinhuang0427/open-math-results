# Polynomial-Time Decidability of Fair Simulation for Finite-State PBWAs

This document resolves the open problem in §7.1 (p. 42) of Natsuki Urabe and Ichiro Hasuo, *"Fair Simulation for Nondeterministic and Probabilistic Büchi Automata: a Coalgebraic Perspective"*, *Logical Methods in Computer Science* 13(3:20)2017 (`doi:10.23638/LMCS-13(3:20)2017`, `arXiv:1606.04680v4`):

> *"On decidability and complexity, while the obtained simulation notion for NBTAs is decidable if the state spaces are finite, the decidability of that for PBWAs is still open even for finite-state systems."*

We prove a complete, elementary characterization of Definition 4.12 for finite-state PBWAs in terms of a finite linear seeding sequence of length $K' = |Y_1||X| + 1$. Consequently:
1. Existence of a fair simulation between finite-state PBWAs with **rational** transition matrices and initial distributions is decidable in **polynomial time** (`PTIME`), and whenever one exists there is a rational fair simulation matrix computable in polynomial time.
2. Existence of a fair simulation between finite-state PBWAs with **real-algebraic** weights is **decidable** (in `PSPACE`, via the existential theory of the reals $\exists\mathrm{FO}(\mathbb{R})$).

---

## 1. Definitions and Notation

Following Urabe–Hasuo Definitions 4.1 and 4.12 (pp. 13, 17), a (generative) finite-state PBWA is a quintuple $X = (X, \Sigma, M_X, \iota_X, \mathrm{Acc}_X)$ with finite state space $X$, alphabet $\Sigma$ (we use $\Sigma$ instead of $A$ to avoid clashing with the simulation matrix $A$), transition matrices $M_X(a) \in [0, 1]^{X \times X}$ for $a \in \Sigma$, initial row vector $\iota_X \in [0, 1]^X$, and accepting set $\mathrm{Acc}_X \subseteq X$, satisfying $\sum_{a \in \Sigma, x' \in X} M_X(a)_{x,x'} \le 1$ for all $x \in X$ and $\sum_{x \in X} (\iota_X)_x \le 1$. (Our proof uses only nonnegativity $M_X(a), M_Y(a) \ge O$, so it applies verbatim to reactive PBWAs as well. If $\Sigma$ is countably infinite, any letter $a$ with $M_X(a) = O$ makes every transition inequality read $O \le \text{nonnegative}$ and hold automatically, so only the finite active alphabet $\Sigma_0 := \{a \in \Sigma : M_X(a) \neq O\}$ enters.)

Given finite-state PBWAs $X$ and $Y$ over the same finite alphabet $\Sigma$, partition
$$X_1 := X \setminus \mathrm{Acc}_X,\quad X_2 := \mathrm{Acc}_X,\qquad Y_1 := Y \setminus \mathrm{Acc}_Y,\quad Y_2 := \mathrm{Acc}_Y.$$
Decompose $M_X(a), M_Y(a)$, and any matrix $A \in [0, 1]^{Y \times X}$ into the corresponding blocks:
$$M_{X,i}(a) \in [0, 1]^{X_i \times X},\quad M_{Y,j}(a) \in [0, 1]^{Y_j \times Y},\quad M_{Y,jk}(a) \in [0, 1]^{Y_j \times Y_k},\quad A_{ji} \in [0, 1]^{Y_j \times X_i}$$
for $i, j, k \in \{1, 2\}$. We write $A_1 := (A_{11} \mid A_{12}) \in [0, 1]^{Y_1 \times X}$ and $A_2 := (A_{21} \mid A_{22}) \in [0, 1]^{Y_2 \times X}$. Matrix inequalities $\le$ are entrywise, $O$ denotes the zero matrix of appropriate dimensions, and for any matrix $M$, $\mathrm{supp}(M) := \{(y, x) : M_{y,x} > 0\}$.

For fixed $A \in [0, 1]^{Y \times X}$ and $a \in \Sigma$, define the affine operator on $Z = (Z_{11} \mid Z_{12}) \in [0, 1]^{Y_1 \times X}$:
$$R_A(Z, a) := M_{Y,1}(a) \begin{pmatrix} Z_{11} & Z_{12} \\ A_{21} & A_{22} \end{pmatrix} = M_{Y,11}(a)\,Z + C_A(a), \qquad C_A(a) := M_{Y,12}(a)\,A_2.$$
Because $M_Y(a) \ge O$ and $A \ge O$, we have $C_A(a) \ge O$ entrywise, and $R_A(\cdot, a)$ is monotone ($Z \le Z' \implies R_A(Z, a) \le R_A(Z', a)$) and affine.

**Definition (Urabe–Hasuo Definition 4.12).** A matrix $A \in [0, 1]^{Y \times X}$ is a *fair simulation* from $X$ to $Y$ iff:
1. *(Substochastic)* $\sum_{x \in X} A_{y,x} \le 1$ for every $y \in Y$.
2. *(Forward simulation)* $\iota_X \le \iota_Y A$, and $A M_X(a) \le M_Y(a) A$ for every $a \in \Sigma$.
3. *(Approximation sequences)* There exist an ordinal $\alpha \le \omega$ and entrywise increasing sequences $A^{(0)}_1 \le A^{(1)}_1 \le \cdots \le A^{(\alpha)}_1 \in [0, 1]^{Y_1 \times X}$ (writing $A^{(\beta)}_1 = (A^{(\beta)}_{11} \mid A^{(\beta)}_{12})$) such that:
   - **(3a)** $A^{(\alpha)}_{11} = A_{11}$ and $A^{(\alpha)}_{12} = A_{12}$.
   - **(3b)** $A^{(\beta)}_{11} M_{X,1}(a) \le R_A(A^{(\beta)}_1, a)$ for all $\beta \le \alpha$ and $a \in \Sigma$.
   - **(3c)** $A^{(0)}_{12} = O$.
   - **(3d)** $A^{(\beta+1)}_{12} M_{X,2}(a) \le R_A(A^{(\beta)}_1, a)$ for all $\beta < \alpha$ and $a \in \Sigma$.
   - **(3e)** If $\alpha = \omega$, then $(A^{(\omega)}_{12})_{y,x} = \sup_{n < \omega} (A^{(n)}_{12})_{y,x}$ for all $y \in Y_1$ and $x \in X_2$.

*(Note: In Definition 4.12 of the paper, the bound variable $\beta$ in (3b)–(3e) is printed as $\alpha$; we use $\beta$ to avoid shadowing the sequence length. Crucially, (3e) constrains only $A^{(\omega)}_{12}$, not $A^{(\omega)}_{11}$; our proof handles this explicitly.)*

Observe that from condition (2), restricting $A M_X(a) \le M_Y(a) A$ to rows in $Y_1$ gives
$$A_{11} M_{X,1}(a) + A_{12} M_{X,2}(a) \le M_{Y,1}(a) A = R_A(A_1, a).$$
Since all matrices are nonnegative, both summands individually satisfy
$$A_{11} M_{X,1}(a) \le R_A(A_1, a) \qquad\text{and}\qquad A_{12} M_{X,2}(a) \le R_A(A_1, a) \qquad \forall a \in \Sigma. \tag{1}$$

---

## 2. Exact Finite Linear Characterization

**Theorem 1.** *Let $X, Y$ be finite-state PBWAs over a finite alphabet $\Sigma$, and let $K := |Y_1||X|$ and $K' := K + 1$. A matrix $A \in [0, 1]^{Y \times X}$ is a fair simulation from $X$ to $Y$ if and only if $A$ satisfies Conditions (1)–(2) of Definition 4.12 and there exist matrices $Z^{(0)}, Z^{(1)}, \dots, Z^{(K')} \in [0, 1]^{Y_1 \times X}$ (writing $Z^{(d)} = (Z^{(d)}_{11} \mid Z^{(d)}_{12})$) such that:*
- **(S1)** $O \le Z^{(0)} \le Z^{(1)} \le \cdots \le Z^{(K')} \le A_1$.
- **(S2)** $Z^{(0)}_{12} = O$.
- **(S3)** $Z^{(d)}_{11} M_{X,1}(a) \le R_A(Z^{(d)}, a)$ for all $0 \le d \le K'$ and $a \in \Sigma$.
- **(S4)** $Z^{(d+1)}_{12} M_{X,2}(a) \le R_A(Z^{(d)}, a)$ for all $0 \le d < K'$ and $a \in \Sigma$.
- **(S5)** $\mathrm{supp}(Z^{(K')}) = \mathrm{supp}(A_1)$ (equivalently, $(A_1)_{y,x} > 0 \implies (Z^{(K')})_{y,x} > 0$ for all $(y, x) \in Y_1 \times X$, given **(S1)**).

*Remark.* Unlike naive approaches that take entrywise maxima of feasible vectors, the feasible set of $Z$ satisfying (S3) is a convex polytope that is **not** closed under entrywise maximum. Our proof uses only convex combinations and geometric damping.

### Proof of ($\implies$)

Suppose $A$ is a fair simulation witnessed by $A^{(0)}_1 \le \cdots \le A^{(\alpha)}_1$ ($\alpha \le \omega$).

- **Edge case $K = 0$** (i.e. $Y_1 = \emptyset$ or $X = \emptyset$): $Z^{(0)}, Z^{(1)}$ are empty matrices, and (S1)–(S5) hold vacuously. Assume henceforth $K \ge 1$.
- **Case $\alpha = 0$:** By (3a) and (3c), $A_{12} = A^{(0)}_{12} = O$ and $A_{11} = A^{(0)}_{11}$. Set $Z^{(d)} := A^{(0)}_1 = (A_{11} \mid O)$ for all $0 \le d \le K'$. Then (S1) and (S2) hold, (S3) holds by (3b) at $\beta = 0$, (S4) reads $O \le R_A(Z^{(d)}, a)$ (true by nonnegativity), and (S5) holds since $Z^{(K')} = A_1$.
- **Case $1 \le \alpha < \omega$:** Extend the sequence to length $\omega$ by setting $A^{(n)}_1 := A^{(\alpha)}_1 = A_1$ for all $n > \alpha$, and $A^{(\omega)}_1 := A_1$. Monotonicity and (3a)–(3c), (3e) are immediate; (3b) holds for $n \ge \alpha$ by (3b) at $\alpha$; and (3d) holds for $n = \alpha$ since $A^{(\alpha+1)}_{12} M_{X,2}(a) = A^{(\alpha)}_{12} M_{X,2}(a) \le R_A(A^{(\alpha-1)}_1, a) \le R_A(A^{(\alpha)}_1, a)$ (by monotonicity and $M_{Y,11}(a) \ge O$), and identically for $n > \alpha$.

Thus we may assume $\alpha = \omega$. Define entrywise
$$W_{11} := \sup_{n < \omega} A^{(n)}_{11} \in [O, A_{11}], \qquad W_1 := (W_{11} \mid A_{12}) \le A_1.$$
By (3e), $\sup_{n < \omega} A^{(n)}_1 = W_1$. Let $S_n := \mathrm{supp}(A^{(n)}_1) \subseteq Y_1 \times X$. Since $A^{(n)}_1$ is entrywise increasing, $S_0 \subseteq S_1 \subseteq \cdots$ and $\bigcup_{n < \omega} S_n = \mathrm{supp}(W_1)$.

**Step 1 (Support-jump compaction to length $K$).** Let $0 = n_0 < n_1 < \cdots < n_L$ be all indices where the support strictly increases:
$$S_{n_0} \subsetneq S_{n_1} \subsetneq \cdots \subsetneq S_{n_L} = \mathrm{supp}(W_1),$$
with $S_m = S_{n_d}$ whenever $n_d \le m < n_{d+1}$ ($0 \le d < L$). Since $|S_0| \ge 0$, each strict inclusion increases cardinality by at least $1$, and $|S_{n_L}| \le |Y_1||X| = K$, we have $0 \le L \le K$. Moreover, for each $0 \le d < L$, we have $n_d \le n_{d+1} - 1 < n_{d+1}$, so $S_{n_{d+1}-1} = S_{n_d}$.

For each $0 \le d < L$, define
$$\lambda_d := \min\Bigl(\{1\} \cup \Bigl\{ \frac{(A^{(n_d)}_1)_{y,x}}{(A^{(n_{d+1}-1)}_1)_{y,x}} : (y, x) \in S_{n_d} \Bigr\}\Bigr) \in (0, 1].$$
For every $(y, x) \in S_{n_d} = S_{n_{d+1}-1}$, both numerator and denominator are strictly positive and $(A^{(n_d)}_1)_{y,x} \le (A^{(n_{d+1}-1)}_1)_{y,x}$; for $(y, x) \notin S_{n_d}$, both entries are $0$. Hence
$$A^{(n_{d+1}-1)}_1 \le \lambda_d^{-1} A^{(n_d)}_1 \qquad (0 \le d < L). \tag{2}$$

Define positive weights inductively by $\mu_0 := \frac{1}{2}$ and
$$\mu_{d+1} := \min\bigl(2^{-d-2},\; \tfrac{1}{2} \mu_d \lambda_d\bigr) \qquad (0 \le d < L).$$
Then $\mu_j > 0$ for all $j$, $\mu_j \lambda_{j-1}^{-1} \le \frac{1}{2} \mu_{j-1} \le \mu_{j-1}$ for all $1 \le j \le L$, and
$$\sum_{j=0}^d \mu_j \le \frac{1}{2} + \sum_{j=1}^d 2^{-j-1} = 1 - 2^{-d-1} < 1 \qquad (0 \le d \le L). \tag{3}$$

Define $Y^{(d)} := \sum_{j=0}^d \mu_j A^{(n_j)}_1$ for $0 \le d \le L$, and pad $Y^{(d)} := Y^{(L)}$ for $L < d \le K$. We verify:
- $O \le Y^{(0)} \le \cdots \le Y^{(K)} \le W_1$ (by $\mu_j > 0$, $A^{(n_j)}_1 \in [O, W_1]$, and (3)).
- $Y^{(0)}_{12} = \mu_0 A^{(0)}_{12} = O$ (by (3c)).
- For $0 \le d \le L$ and $a \in \Sigma$, by (3b), (3), and $C_A(a) \ge O$:
  $$Y^{(d)}_{11} M_{X,1}(a) = \sum_{j=0}^d \mu_j A^{(n_j)}_{11} M_{X,1}(a) \le \sum_{j=0}^d \mu_j \bigl(M_{Y,11}(a) A^{(n_j)}_1 + C_A(a)\bigr) = M_{Y,11}(a) Y^{(d)} + \Bigl(\sum_{j=0}^d \mu_j\Bigr) C_A(a) \le R_A(Y^{(d)}, a).$$
  The same holds for $L < d \le K$ since $Y^{(d)} = Y^{(L)}$.
- For $0 \le d < L$ and $a \in \Sigma$, using $A^{(n_0)}_{12} = A^{(0)}_{12} = O$, (3d), (2), $\mu_j \lambda_{j-1}^{-1} \le \mu_{j-1}$, (3), and $C_A(a) \ge O$:
  $$\begin{aligned}
  Y^{(d+1)}_{12} M_{X,2}(a) &= \sum_{j=1}^{d+1} \mu_j A^{(n_j)}_{12} M_{X,2}(a) \le \sum_{j=1}^{d+1} \mu_j \bigl(M_{Y,11}(a) A^{(n_j-1)}_1 + C_A(a)\bigr) \\
  &\le \sum_{j=1}^{d+1} (\mu_j \lambda_{j-1}^{-1}) M_{Y,11}(a) A^{(n_{j-1})}_1 + \Bigl(\sum_{j=1}^{d+1} \mu_j\Bigr) C_A(a) \\
  &\le \sum_{j=1}^{d+1} \mu_{j-1} M_{Y,11}(a) A^{(n_{j-1})}_1 + C_A(a) = M_{Y,11}(a) Y^{(d)} + C_A(a) = R_A(Y^{(d)}, a).
  \end{aligned}$$
  For $L \le d < K$: if $L = 0$, then $Y^{(d+1)}_{12} = Y^{(0)}_{12} = O \le R_A(Y^{(d)}, a)$; if $L \ge 1$, then $Y^{(d+1)}_{12} M_{X,2}(a) = Y^{(L)}_{12} M_{X,2}(a) \le R_A(Y^{(L-1)}, a) \le R_A(Y^{(L)}, a) = R_A(Y^{(d)}, a)$.
- $\mathrm{supp}(Y^{(K)}) = \mathrm{supp}(Y^{(L)}) = \bigcup_{j=0}^L S_{n_j} = S_{n_L} = \mathrm{supp}(W_1)$.

**Step 2 (Geometric damping).** For $0 \le d \le K$, define
$$Z_*^{(d)} := \frac{1}{8} \sum_{j=0}^d 2^{-j} Y^{(j)}.$$
Since $\frac{1}{8}\sum_{j=0}^d 2^{-j} = \frac{1}{8}(2 - 2^{-d}) < \frac{1}{4}$, we have $O \le Z_*^{(0)} \le \cdots \le Z_*^{(K)} \le \frac{1}{4} W_1$, $Z_*^{(0)}_{12} = O$, and for all $0 \le d \le K$ and $a \in \Sigma$:
$$(Z_*^{(d)})_{11} M_{X,1}(a) \le M_{Y,11}(a) Z_*^{(d)} + \frac{1}{8}(2 - 2^{-d}) C_A(a) \le R_A(Z_*^{(d)}, a).$$
For all $0 \le d < K$ and $a \in \Sigma$, using $Y^{(0)}_{12} = O$ and $\frac{1}{8}\sum_{j=1}^{d+1} 2^{-j} = \frac{1}{8}(1 - 2^{-d-1}) < \frac{1}{8} < \frac{1}{2}$:
$$\begin{aligned}
(Z_*^{(d+1)})_{12} M_{X,2}(a) &= \frac{1}{8} \sum_{j=1}^{d+1} 2^{-j} Y^{(j)}_{12} M_{X,2}(a) \le \frac{1}{8} \sum_{j=1}^{d+1} 2^{-j} \bigl(M_{Y,11}(a) Y^{(j-1)} + C_A(a)\bigr) \\
&= \frac{1}{2} M_{Y,11}(a) \Bigl(\frac{1}{8} \sum_{i=0}^d 2^{-i} Y^{(i)}\Bigr) + \frac{1}{8}(1 - 2^{-d-1}) C_A(a) \\
&\le \frac{1}{2} M_{Y,11}(a) Z_*^{(d)} + \frac{1}{2} C_A(a) = \frac{1}{2} R_A(Z_*^{(d)}, a).
\end{aligned} \tag{4}$$
In particular, at $d = K - 1$ (valid since $K \ge 1$), monotonicity gives
$$(Z_*^{(K)})_{12} M_{X,2}(a) \le \frac{1}{2} R_A(Z_*^{(K-1)}, a) \le \frac{1}{2} R_A(Z_*^{(K)}, a). \tag{5}$$
Define
$$\lambda := \frac{1}{8} \cdot 2^{-K} \cdot \min\Bigl(\{1\} \cup \Bigl\{ \frac{Y^{(K)}_{y,x}}{(W_1)_{y,x}} : (y, x) \in \mathrm{supp}(W_1) \Bigr\}\Bigr) \in \Bigl(0, \frac{1}{8}\Bigr].$$
Since $Z_*^{(K)} \ge \frac{1}{8} 2^{-K} Y^{(K)}$ and $\mathrm{supp}(Y^{(K)}) = \mathrm{supp}(W_1)$, we have $Z_*^{(K)} \ge \lambda W_1$ entrywise; in particular, $(Z_*^{(K)})_{12} \ge \lambda A_{12}$.

**Step 3 (Lifting $W_{11}$ to $A_{11}$ at step $K' = K + 1$).** Define
$$Z^{(d)} := \frac{1}{2} Z_*^{(d)} \quad (0 \le d \le K), \qquad Z^{(K+1)} := \Bigl(\frac{1}{2}(Z_*^{(K)})_{11} + \frac{\lambda}{2} A_{11} \;\Big|\; (Z_*^{(K)})_{12}\Bigr).$$
We verify (S1)–(S5):
- **(S1):** $O \le Z^{(0)} \le \cdots \le Z^{(K)} \le Z^{(K+1)}$ is immediate from monotonicity of $Z_*^{(d)}$ and nonnegativity of $Z_*^{(K)}, A_{11}$. Moreover, $Z^{(K+1)}_{11} \le (\frac{1}{8} + \frac{1}{16}) A_{11} = \frac{3}{16} A_{11} \le A_{11}$ (since $(Z_*^{(K)})_{11} \le \frac{1}{4} W_{11} \le \frac{1}{4} A_{11}$ and $\lambda \le \frac{1}{8}$) and $Z^{(K+1)}_{12} = (Z_*^{(K)})_{12} \le \frac{1}{4} A_{12} \le A_{12}$.
- **(S2):** $Z^{(0)}_{12} = \frac{1}{2}(Z_*^{(0)})_{12} = O$.
- **(S3):** For $0 \le d \le K$, scaling the inequality for $Z_*^{(d)}$ by $\frac{1}{2}$ preserves it since $C_A(a) \ge O$. For $d = K + 1$, combining (S3) for $Z_*^{(K)}$ with (1) gives:
  $$\begin{aligned}
  Z^{(K+1)}_{11} M_{X,1}(a) &= \frac{1}{2} (Z_*^{(K)})_{11} M_{X,1}(a) + \frac{\lambda}{2} A_{11} M_{X,1}(a) \\
  &\le \frac{1}{2}\bigl(M_{Y,11}(a) Z_*^{(K)} + C_A(a)\bigr) + \frac{\lambda}{2}\bigl(M_{Y,11}(a) A_1 + C_A(a)\bigr) \\
  &= M_{Y,11}(a) \Bigl(\frac{1}{2}(Z_*^{(K)})_{11} + \frac{\lambda}{2} A_{11} \;\Big|\; \frac{1}{2}(Z_*^{(K)})_{12} + \frac{\lambda}{2} A_{12}\Bigr) + \frac{1 + \lambda}{2} C_A(a) \\
  &\le M_{Y,11}(a) Z^{(K+1)} + C_A(a) = R_A(Z^{(K+1)}, a),
  \end{aligned}$$
  using $\lambda A_{12} \le (Z_*^{(K)})_{12}$ (so $\frac{1}{2}(Z_*^{(K)})_{12} + \frac{\lambda}{2} A_{12} \le (Z_*^{(K)})_{12} = Z^{(K+1)}_{12}$), $\frac{1 + \lambda}{2} \le 1$, $M_{Y,11}(a) \ge O$, and $C_A(a) \ge O$.
- **(S4):** For $0 \le d < K$, scaling (4) by $\frac{1}{2}$ gives $Z^{(d+1)}_{12} M_{X,2}(a) \le \frac{1}{4} R_A(Z_*^{(d)}, a) \le R_A(Z^{(d)}, a)$. For $d = K$, by (5):
  $$Z^{(K+1)}_{12} M_{X,2}(a) = (Z_*^{(K)})_{12} M_{X,2}(a) \le \frac{1}{2} R_A(Z_*^{(K)}, a) = M_{Y,11}(a)\bigl(\tfrac{1}{2} Z_*^{(K)}\bigr) + \frac{1}{2} C_A(a) \le R_A(Z^{(K)}, a).$$
- **(S5):** Since $Z^{(K+1)} \le A_1$, $\mathrm{supp}(Z^{(K+1)}) \subseteq \mathrm{supp}(A_1)$. Conversely, for $(y, x) \in Y_1 \times X_1$ with $A_{y,x} > 0$, we have $(Z^{(K+1)}_{11})_{y,x} \ge \frac{\lambda}{2} A_{y,x} > 0$; for $(y, x) \in Y_1 \times X_2$ with $A_{y,x} > 0$, we have $(Z^{(K+1)}_{12})_{y,x} = (Z_*^{(K)})_{y,x} \ge \lambda A_{y,x} > 0$.

This completes the proof of ($\implies$). $\square$

### Proof of ($\Longleftarrow$)

Suppose $A$ satisfies Conditions (1)–(2) of Definition 4.12 and $Z^{(0)}, \dots, Z^{(K')}$ satisfy (S1)–(S5). If $K = 0$, Definition 4.12(3) holds vacuously with $\alpha = 0$. Assume $K \ge 1$ (so $K' = K + 1 \ge 2$).

Apply the same geometric damping as in Step 2:
$$Z_*^{(d)} := \frac{1}{8} \sum_{j=0}^d 2^{-j} Z^{(j)} \qquad (0 \le d \le K').$$
Exactly as before:
- $O \le Z_*^{(0)} \le \cdots \le Z_*^{(K')} \le \frac{1}{4} A_1$ and $(Z_*^{(0)})_{12} = O$.
- $(Z_*^{(d)})_{11} M_{X,1}(a) \le R_A(Z_*^{(d)}, a)$ for all $0 \le d \le K'$ and $a \in \Sigma$.
- $(Z_*^{(d+1)})_{12} M_{X,2}(a) \le \frac{1}{2} R_A(Z_*^{(d)}, a) \le R_A(Z_*^{(d)}, a)$ for all $0 \le d < K'$ and $a \in \Sigma$.
- In particular, at $d = K' - 1$, monotonicity gives $(Z_*^{(K')})_{12} M_{X,2}(a) \le \frac{1}{2} R_A(Z_*^{(K')}, a)$, i.e.,
  $$R_A(Z_*^{(K')}, a) - (Z_*^{(K')})_{12} M_{X,2}(a) \ge \frac{1}{2} R_A(Z_*^{(K')}, a). \tag{6}$$

Set
$$\lambda := \frac{1}{8} \cdot 2^{-K'} \cdot \min\Bigl(\{1\} \cup \Bigl\{ \frac{Z^{(K')}_{y,x}}{(A_1)_{y,x}} : (y, x) \in \mathrm{supp}(A_1) \Bigr\}\Bigr) \in \Bigl(0, \frac{1}{8}\Bigr].$$
By (S5), every ratio is strictly positive, and $Z_*^{(K')} \ge \frac{1}{8} 2^{-K'} Z^{(K')} \ge \lambda A_1$ entrywise. Since $\lambda \le 1$, $M_{Y,11}(a) \ge O$, and $C_A(a) \ge O$,
$$R_A(Z_*^{(K')}, a) = M_{Y,11}(a) Z_*^{(K')} + C_A(a) \ge \lambda M_{Y,11}(a) A_1 + \lambda C_A(a) = \lambda R_A(A_1, a). \tag{7}$$

Now set $\alpha := \omega$, define $s_m := 1 - \bigl(1 - \frac{\lambda}{2}\bigr)^m$ for all integers $m \ge 0$, and construct:
$$A^{(d)}_1 := Z_*^{(d)} \quad (0 \le d \le K'), \qquad A^{(K'+m)}_1 := (1 - s_m) Z_*^{(K')} + s_m A_1 \quad (m \ge 0), \qquad A^{(\omega)}_1 := A_1.$$
Note that $s_0 = 0$, so both formulas agree at index $K'$. Since $0 < \frac{\lambda}{2} \le \frac{1}{16} < 1$, the sequence $s_m$ is strictly increasing in $[0, 1)$ with $\lim_{m \to \infty} s_m = 1$ and $s_{m+1} - s_m = \frac{\lambda}{2}(1 - s_m)$.

We check all conditions of Definition 4.12(3):
- **Monotonicity and range $[O, A_1]$:** Holds for $0 \le d < K'$ by monotonicity of $Z_*^{(d)}$ and $Z_*^{(K')} \le \frac{1}{4} A_1 \le A_1$. For $m \ge 0$, $A^{(K'+m+1)}_1 - A^{(K'+m)}_1 = (s_{m+1} - s_m)(A_1 - Z_*^{(K')}) \ge O$ and $A^{(K'+m)}_1 \le A_1 = A^{(\omega)}_1$.
- **(3a):** $A^{(\omega)}_1 = A_1$ by definition.
- **(3b):** Holds for $0 \le d \le K'$ as shown above, holds for $\beta = \omega$ by (1), and holds for $K' + m$ ($m \ge 0$) because $A^{(K'+m)}_1$ is a convex combination of $Z_*^{(K')}$ and $A_1$, both of which satisfy (3b), and (3b) is linear/convex.
- **(3c):** $A^{(0)}_{12} = (Z_*^{(0)})_{12} = O$.
- **(3d):** Holds for $0 \le d < K'$ as shown above. For $n = K' + m$ ($m \ge 0$) and any $a \in \Sigma$, using affinity of $R_A(\cdot, a)$, (6), (1), and (7):
  $$\begin{aligned}
  R_A(A^{(K'+m)}_1, a) - A^{(K'+m)}_{12} M_{X,2}(a)
  &= (1 - s_m)\bigl(R_A(Z_*^{(K')}, a) - (Z_*^{(K')})_{12} M_{X,2}(a)\bigr) + s_m\bigl(R_A(A_1, a) - A_{12} M_{X,2}(a)\bigr) \\
  &\ge \frac{1 - s_m}{2} R_A(Z_*^{(K')}, a) + 0 \\
  &\ge \frac{\lambda}{2}(1 - s_m) R_A(A_1, a).
  \end{aligned}$$
  On the other hand, since $Z_*^{(K')} \ge O$, $M_{X,2}(a) \ge O$, and by (1):
  $$\begin{aligned}
  A^{(K'+m+1)}_{12} M_{X,2}(a) - A^{(K'+m)}_{12} M_{X,2}(a)
  &= (s_{m+1} - s_m)\bigl(A_{12} - (Z_*^{(K')})_{12}\bigr) M_{X,2}(a) \\
  &\le \frac{\lambda}{2}(1 - s_m) A_{12} M_{X,2}(a) \le \frac{\lambda}{2}(1 - s_m) R_A(A_1, a).
  \end{aligned}$$
  Combining the two displays yields $A^{(K'+m+1)}_{12} M_{X,2}(a) \le R_A(A^{(K'+m)}_1, a)$.
- **(3e):** Since $A^{(K'+m)}_{12} = (1 - s_m)(Z_*^{(K')})_{12} + s_m A_{12}$ with $0 \le (Z_*^{(K')})_{12} \le A_{12}$ and $s_m \uparrow 1$, we have $\sup_{n < \omega} (A^{(n)}_{12})_{y,x} = (A_{12})_{y,x} = (A^{(\omega)}_{12})_{y,x}$ for all $y \in Y_1, x \in X_2$. (In fact, $\sup_{n < \omega} A^{(n)}_{11} = A_{11}$ holds as well.)

Hence $A$ is a fair simulation from $X$ to $Y$. $\square$

---

## 3. Decidability and Polynomial-Time Algorithm

**Corollary 1 (`PTIME` for rational PBWAs).** *Given finite-state PBWAs $X, Y$ over a finite alphabet $\Sigma$ with rational transition matrices and initial distributions, deciding whether there exists a fair simulation from $X$ to $Y$ is in `PTIME`. Moreover, whenever one exists, a rational fair simulation matrix $A$ is computable in polynomial time.*

*Proof.* For any subset $S \subseteq Y_1 \times X$, let $\mathcal{P}(S)$ be the bounded polytope of tuples $(A, Z^{(0)}, \dots, Z^{(K')})$ satisfying Conditions (1)–(2) of Definition 4.12, (S1)–(S4), and the zero constraints $(A_1)_e = 0$ for all $e \in (Y_1 \times X) \setminus S$. All constraints are non-strict linear inequalities/equalities with rational coefficients (each coefficient is $0$, $\pm 1$, or an entry of $M_X(a), M_Y(a), \iota_X, \iota_Y$), and every variable lies in $[0, 1]$. Thus $\mathcal{P}(S)$ has $N_{\mathrm{var}} = |Y||X| + (K'+1)|Y_1||X| = O(|Y|^2|X|^2)$ variables and $N_{\mathrm{con}} = O((|\Sigma|+1)|Y|^2|X|^2)$ constraints, with encoding bit-length polynomial in the input size.

Run greatest-support pruning:
1. Initialize $S := Y_1 \times X$.
2. If $S = \emptyset$: test feasibility of $\mathcal{P}(\emptyset)$ via linear programming. Return `YES` (with any feasible rational $A$) if feasible, and `NO` otherwise.
3. For each $e \in S$, solve the bounded rational LP $\mathrm{opt}_e := \max \{ (Z^{(K')})_e : (A, Z^{(0..K')}) \in \mathcal{P}(S) \}$ (if $\mathcal{P}(S)$ is infeasible, return `NO`).
4. Let $S' := \{ e \in S : \mathrm{opt}_e > 0 \}$.
   - If $S' \subsetneq S$, set $S := S'$ and go to Step 2.
   - If $S' = S$, let $(A^{(e)}, Z^{(e, 0..K')}) \in \mathcal{P}(S)$ be a rational optimal witness with $(Z^{(e, K')})_e = \mathrm{opt}_e > 0$ for each $e \in S$, and return `YES` with the uniform average $(\bar A, \bar Z^{(0..K')}) := \frac{1}{|S|} \sum_{e \in S} (A^{(e)}, Z^{(e, 0..K')})$.

*Correctness:*
- **Soundness (`YES`):** If the algorithm returns at Step 2 ($S = \emptyset$), then $A_1 = O$ and $Z^{(0..K')} = O$, so (S1)–(S5) hold. If it returns at Step 4 ($S' = S \neq \emptyset$), then $(\bar A, \bar Z^{(0..K')}) \in \mathcal{P}(S)$ by convexity of $\mathcal{P}(S)$; for every $e \in S$, $(\bar A_1)_e \ge (\bar Z^{(K')})_e \ge \frac{1}{|S|} \mathrm{opt}_e > 0$; and for every $e \notin S$, $(\bar A_1)_e = 0$, hence $(\bar Z^{(K')})_e = 0$. Thus $\mathrm{supp}(\bar Z^{(K')}) = S = \mathrm{supp}(\bar A_1)$, verifying (S5). By Theorem 1, $\bar A$ is a rational fair simulation from $X$ to $Y$.
- **Completeness (`NO`):** We show by induction that every tuple $(A, Z^{(0..K')})$ satisfying (1)–(2) and (S1)–(S5) satisfies $\mathrm{supp}(A_1) \subseteq S$ at the start of every iteration. This holds initially for $S = Y_1 \times X$. At Step 3, any such tuple lies in $\mathcal{P}(S)$ by the induction hypothesis; therefore $\mathcal{P}(S)$ is feasible, and for every $e \in S \setminus S'$ we have $\mathrm{opt}_e = 0$, forcing $(Z^{(K')})_e = 0$, which by (S5) forces $(A_1)_e = 0$. Thus $\mathrm{supp}(A_1) \subseteq S'$. Consequently, if the algorithm ever returns `NO` (at Step 2 or Step 3), no fair simulation exists.

*Complexity:* Since $|S|$ strictly decreases on every non-terminal iteration, there are at most $K + 1$ iterations, each solving at most $K$ bounded rational LPs (at most $O(K^2)$ LPs total, or $1$ feasibility LP if $S = \emptyset$). Each bounded rational LP is solvable—and a rational optimal vertex is computable—in polynomial time in the input bit-length (e.g. via Khachiyan's ellipsoid method or interior-point methods with basis rounding; Schrijver 1986). Note that since $\mathcal{P}(S)$ is compact, $\mathrm{opt}_e$ is attained at a rational vertex, so testing $\mathrm{opt}_e > 0$ is exact with zero tolerance ambiguity. $\square$

*(Remark: The same pruning algorithm also decides in `PTIME` whether a **given** rational matrix $A$ is a fair simulation, simply by fixing $A$ as constants in $\mathcal{P}(S)$.)*

**Corollary 2 (Real-algebraic PBWAs).** *Given finite-state PBWAs $X, Y$ over a finite alphabet $\Sigma$ with real-algebraic transition and initial weights, existence of a fair simulation from $X$ to $Y$ is decidable (in fact, in `PSPACE`).*

*Proof.* By Theorem 1, existence of a fair simulation is equivalent to the closed sentence
$$\exists A \in [0, 1]^{Y \times X}\,\exists Z^{(0)}, \dots, Z^{(K')} \in [0, 1]^{Y_1 \times X}\;\Bigl[\text{(1)–(2)} \land \text{(S1)–(S4)} \land \bigwedge_{e \in Y_1 \times X} \bigl((A_1)_e = 0 \lor (Z^{(K')})_e > 0\bigr)\Bigr],$$
which is a purely existential formula in the first-order theory of the reals $(\mathbb{R}, +, \cdot, 0, 1, <)$ (replacing each real-algebraic parameter by a fresh existentially quantified variable constrained by its square-free defining polynomial over $\mathbb{Z}$ and strict isolating rational interval $(l, u)$, or equality $t = l$ if rational). Decidability follows from Tarski–Seidenberg quantifier elimination (Tarski 1948; Seidenberg 1954), and membership in `PSPACE` follows from Canny's decision procedure for the existential theory of the reals (Canny 1988). $\square$

---

## 4. Verification Artifacts and Worked Instances

[verify.py](file:///Users/kolin/Documents/open-math/targets/urabe-1606.04680-pbwa-fair-sim-decidability/verify.py) implements zero-float, division-free exact rational arithmetic (`(num, den)` integer pairs with `math.gcd` and `//` only) and an exact two-phase simplex solver (Dantzig rule with Bland's-rule anti-cycling fallback), together with the greatest-support pruning algorithm `decide_fair_simulation(X, Y)` and explicit damped-sequence constructor `build_damped_sequence(X, Y, A, Z)`. It verifies:
1. **Urabe–Hasuo Example 4.14** ($|X| = |Y| = 2$, $X_1 = \{x_1\}, X_2 = \{x_2\}, Y_1 = \{y_1\}, Y_2 = \{y_2\}$, $M_X(a) = \begin{pmatrix}0&1\\1&0\end{pmatrix}$, $M_Y(a) = \begin{pmatrix}1/2&1/2\\0&1\end{pmatrix}$, $A = \frac{1}{2}\mathbf{1}_{2\times 2}$, with $\iota_X = (1/2, 1/2), \iota_Y = (1, 0)$): verifies both the paper's sequence $A^{(i)}_{11} = A^{(i)}_{12} = \frac{1}{2} - 2^{-i-1}$ and our algorithm's `YES` output and exact constructed sequence ($m = 0, \dots, 20$).
2. **Forward-simulation vs. fair-simulation separation (`NO`):** $X_1 = \emptyset, X_2 = \{x\}, Y_1 = \{y\}, Y_2 = \emptyset$, $M_X(a) = M_Y(a) = (1)$, $\iota_X = \iota_Y = (1)$. Forward simulation $A = (1)$ exists, yet pruning eliminates $(y, x)$ and returns `NO` (consistent with $L(X)(\{a^\omega\}) = 1 > 0 = L(Y)(\{a^\omega\})$).
3. **Multi-step seeding (`YES`, $K' = 3$):** $X_1 = \emptyset, X_2 = \{x\}, Y_1 = \{y_1, y_2\}, Y_2 = \{y_3\}$, $M_X(a) = (1)$, $M_Y(a) = \begin{pmatrix}1/2&1/2&0\\0&1/2&1/2\\0&0&1\end{pmatrix}$, $\iota_X = (1), \iota_Y = (1, 0, 0)$. Entry $(y_1, x)$ cannot be seeded at step $1$ and requires step $2$; solver returns `YES` and explicit damping+interpolation checks pass.
4. **Coupled $X_1 / X_2$ instance (`YES`, testing the $Z^{(K+1)}$ lift):** $X_1 = \{x_1\}, X_2 = \{x_2\}, Y_1 = \{y_1\}, Y_2 = \{y_2\}$, $M_X(a) = \begin{pmatrix}1/2&1/2\\0&1\end{pmatrix}$, $M_Y(a) = \begin{pmatrix}1/2&1/2\\0&1\end{pmatrix}$, $\iota_X = \iota_Y = (1, 0)$.
5. **Partial support pruning (`YES` and `NO` pair):** $X_1 = \emptyset, X_2 = \{x_1, x_2\}, Y_1 = \{y_1\}, Y_2 = \{y_2\}$, where $x_1$ can be simulated via $y_2$ while $x_2$ is trapped in a non-accepting self-loop; pruning strictly removes $(y_1, x_2)$ and keeps $(y_1, x_1)$, returning `YES` when $\iota_X = (1, 0)$ and `NO` when $\iota_X = (0, 1)$.
6. **Non-lattice witness for (S3):** Explicit $X_1 = \{x_1, x_2, x_3\}, X_2 = \emptyset, Y_1 = \{y_1\}, Y_2 = \{y_2\}$ showing two matrices $V^{(1)}, V^{(2)}$ satisfying (S3) whose entrywise maximum violates (S3).
7. **Strict $W_{11} < A_{11}$ lifting check ($\implies$ Step 3):** Explicit verification of the inequality chain for $Z^{(K+1)} = \bigl(\frac{1}{2}(Z_*^{(K)})_{11} + \frac{\lambda}{2} A_{11} \mid (Z_*^{(K)})_{12}\bigr)$ and $\alpha = 0$ / finite-$\alpha$ padding.
8. **Multi-letter ($|\Sigma| = 2$) instances:** 2-letter `YES` and `NO` instances verifying exact cross-letter coupling.
9. **Exact algebraic check of Theorem 1 ($\Longleftarrow$) inequalities** on every returned witness for $m = 0, \dots, 20$, including strict progress toward $A_1$.
