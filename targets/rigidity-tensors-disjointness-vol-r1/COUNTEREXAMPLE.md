# Counterexample to `rigidity-tensors-disjointness-vol-r1`

**Result:** The conjecture `rigidity-tensors-disjointness-vol-r1` is **FALSE**.

An explicit counterexample is given by the symmetric Boolean matrix $M_{11} \in \{0, 1\}^{N \times N}$ of size $N = 2^{121}$ defined on $\mathbb{F}_2^{11 \times 11}$ by
$$M_{11}[X, Y] \;:=\; \mathbf{1}\!\left[\det_{\mathbb{F}_2}(X + Y) \neq 0\right].$$
More generally, the family $M_d \in \{0, 1\}^{2^{d^2} \times 2^{d^2}}$ refutes not only $p = 6/5$, but **every Schatten exponent $p \in [1, 4/3)$** and every constant $c > 0$, even when $\mathrm{S}_{\mathbb{R}, 1/2}(M_d)$ is replaced by the full depth-2 wire size $\mathrm{S}_{\mathbb{R}}(M_d)$.

*(Status note: written counterexample proof with exact-arithmetic verification in `verify.py` of all integer inequalities and small-case dense matrix identities; not yet externally peer-reviewed or Lean-checked.)*

---

## 1. Exact Verbatim Statement & Definitions

Quoted verbatim from the primary source `kolinhuang0427/open-conjectures`, `conjectures/rigidity-tensors-disjointness-vol-r1/CONJECTURE.md` (commit `63ab8e4b32124d356c09c4c80e429758b8965359`, sections *Formal Definitions* and *Main Conjecture Statement*; reproduced in `targets/rigidity-tensors-disjointness-vol-r1/TARGET.md`):

> ## Formal Definitions
>
> Let $N \ge 1$ be an integer. All matrices below have entries in $\mathbb{R}$.
>
> 1. **Depth-2 Synchronous Real Linear Circuit and Wire Size:**
>    Following Alman–Li ([`arXiv:2509.14489v1`](https://arxiv.org/abs/2509.14489), Sec. 3.2) and Ye ([`arXiv:2603.15565v2`](https://arxiv.org/abs/2603.15565), Sec. 1.1.1), a *depth-2 synchronous linear circuit* over $\mathbb{R}$ computing $M \in \mathbb{R}^{N \times N}$ is a pair $C = (A, B)$ with $A \in \mathbb{R}^{N \times w}$ and $B \in \mathbb{R}^{w \times N}$ ($w \in \mathbb{Z}_{\ge 0}$) satisfying
>    $$M \;=\; A B \;=\; \sum_{k=1}^w A[*, k]\, B[k, *]$$
>    (where $A[*, k] \in \mathbb{R}^N$ is the $k$-th column of $A$, $B[k, *] \in \mathbb{R}^{1 \times N}$ is the $k$-th row of $B$, and the empty sum $w = 0$ computes $0_{N \times N}$). Its *wire size* is $\mathrm{S}(C) := \operatorname{nnz}(A) + \operatorname{nnz}(B)$, where $\operatorname{nnz}(\cdot)$ denotes the number of nonzero real entries, and $\mathrm{S}_{\mathbb{R}}(M) := \min_{AB = M} \mathrm{S}(C)$.
>
> 2. **Balanced ($1/2$)-Volume ($\mathrm{S}_{\mathbb{R}, 1/2}(M)$):**
>    For a depth-2 circuit $C = (A, B)$ with $w$ intermediate nodes, its *$(1/2)$-volume* ([`arXiv:2509.14489v1`](https://arxiv.org/abs/2509.14489), Sec. 4.1, $\alpha = 1/2$) is
>    $$\rho_C(1/2) \;:=\; \sum_{k=1}^w \sqrt{\operatorname{nnz}(A[*, k]) \cdot \operatorname{nnz}(B[k, *])}.$$
>    The *real $(1/2)$-volume complexity* of $M \in \mathbb{R}^{N \times N}$ is
>    $$\mathrm{S}_{\mathbb{R}, 1/2}(M) \;:=\; \inf\!\left\{ \rho_{(A, B)}(1/2) \;:\; w \in \mathbb{Z}_{\ge 0},\; A \in \mathbb{R}^{N \times w},\; B \in \mathbb{R}^{w \times N},\; A B = M \right\}.$$
>    By AM–GM applied termwise, $\mathrm{S}_{\mathbb{R}, 1/2}(M) \le \frac{1}{2} \mathrm{S}_{\mathbb{R}}(M)$, and for every $M \in \mathbb{R}^{N \times N}$ with real spiky rank $\operatorname{spiky}^{\mathbb{R}}(M)$ (or equality/blocky rank $\mathrm{Q}_{\mathbb{R}}(M) = \operatorname{br}^{\mathbb{R}}(M)$), $\mathrm{S}_{\mathbb{R}, 1/2}(M) \le N \cdot \operatorname{spiky}^{\mathbb{R}}(M) \le N \cdot \mathrm{Q}_{\mathbb{R}}(M)$.
>
> 3. **Schatten-$p$ Norm ($\|M\|_{S_p}$):**
>    For any real $p \ge 1$ and any $M \in \mathbb{R}^{N \times N}$ with singular values $\sigma_1(M) \ge \dots \ge \sigma_N(M) \ge 0$ (the nonnegative square roots of the eigenvalues of $M^T M$), the *Schatten-$p$ norm* of $M$ is
>    $$\|M\|_{S_p} \;:=\; \left(\sum_{i=1}^N \sigma_i(M)^p\right)^{1/p}.$$
>    In particular, $\|M\|_{S_1} = \|M\|_*$ (nuclear norm), $\|M\|_{S_2} = \|M\|_F$ (Frobenius norm), and for $p = 6/5$, $\|M\|_{S_{6/5}} = \bigl(\sum_{i=1}^N \sigma_i(M)^{6/5}\bigr)^{5/6}$.
>
> ## Main Conjecture Statement
>
> > **Conjecture (`rigidity-tensors-disjointness-vol-r1`)**
> >
> > For every positive integer $N \ge 1$ and every Boolean matrix $M \in \{0, 1\}^{N \times N}$,
> > $$\mathrm{S}_{\mathbb{R}, 1/2}(M) \;\ge\; \|M\|_{S_{6/5}}.$$

---

## 2. Construction of the Counterexample Family $M_d$

For any integer $d \ge 1$, let $G_d := \mathbb{F}_2^{d \times d}$ be the vector space of $d \times d$ matrices over $\mathbb{F}_2$, with cardinality
$$N \;:=\; |G_d| \;=\; 2^{d^2} \;\ge\; 1.$$
Fix an arbitrary bijection between $G_d$ and $\{1, \dots, N\}$, and define the matrix $M_d \in \{0, 1\}^{N \times N}$ (indexed by $G_d \times G_d$) by
$$M_d[X, Y] \;:=\; \begin{cases} 1 & \text{if } X + Y \in \mathrm{GL}_d(\mathbb{F}_2)\ \text{(equivalently, } \det_{\mathbb{F}_2}(X + Y) \neq 0\text{)}, \\ 0 & \text{otherwise.} \end{cases}$$
Clearly $M_d \in \{0, 1\}^{N \times N}$ is a Boolean matrix, and since $X + Y = Y + X$ in $G_d$, $M_d$ is real symmetric ($M_d^T = M_d$).

For integers $m \ge 0$ and $j \in \mathbb{Z}$, define the $2$-binomial (Gaussian binomial) coefficient
$$\binom{m}{j}_2 \;:=\; \begin{cases} \displaystyle\prod_{i=0}^{j-1} \frac{2^{m-i} - 1}{2^{j-i} - 1} & \text{if } 0 \le j \le m, \\ 0 & \text{otherwise,} \end{cases}$$
with the empty product ($j = 0$) equal to $1$, and set
$$r(d, 2) \;:=\; \sum_{j=0}^d \binom{d}{j}_2, \qquad |\mathrm{GL}_d(\mathbb{F}_2)| \;=\; \prod_{i=0}^{d-1} (2^d - 2^i).$$
We note the standard counting fact that $\binom{m}{j}_2$ equals the number of $j$-dimensional $\mathbb{F}_2$-linear subspaces of an $m$-dimensional $\mathbb{F}_2$-vector space: there are $\prod_{i=0}^{j-1}(2^m - 2^i)$ ordered $j$-tuples of linearly independent vectors in $\mathbb{F}_2^m$, and each $j$-dimensional subspace has $\prod_{i=0}^{j-1}(2^j - 2^i)$ ordered bases, whose quotient is $\prod_{i=0}^{j-1}\frac{2^{m-i} - 1}{2^{j-i} - 1} = \binom{m}{j}_2$. In particular, $r(d, 2)$ is the total number of linear subspaces of $\mathbb{F}_2^d$.

---

## 3. Main Refutation Theorems

**Theorem 1 (Concrete Counterexample at $d = 11$, $N = 2^{121}$).**
For $d = 11$ and $N = 2^{121} = 2{,}658{,}455{,}991{,}569{,}831{,}745{,}807{,}614{,}120{,}560{,}689{,}152$, the Boolean matrix $M_{11} \in \{0, 1\}^{N \times N}$ satisfies
$$\mathrm{S}_{\mathbb{R}, 1/2}(M_{11}) \;\le\; r(11, 2)\cdot 2^{121} \;<\; |\mathrm{GL}_{11}(\mathbb{F}_2)|^{5/6}\cdot 2^{55} \;\le\; \|M_{11}\|_{S_{6/5}}.$$
Equivalently, in exact sixth powers of positive integers,
$$\mathrm{S}_{\mathbb{R}, 1/2}(M_{11})^6 \;\le\; r(11, 2)^6 \cdot 2^{726}, \qquad \|M_{11}\|_{S_{6/5}}^6 \;\ge\; |\mathrm{GL}_{11}(\mathbb{F}_2)|^5 \cdot 2^{330},$$
and $|\mathrm{GL}_{11}(\mathbb{F}_2)|^5 > 3 \cdot r(11, 2)^6 \cdot 2^{396}$, so $\|M_{11}\|_{S_{6/5}} > 3^{1/6}\,\mathrm{S}_{\mathbb{R}, 1/2}(M_{11}) > 1.20\,\mathrm{S}_{\mathbb{R}, 1/2}(M_{11})$. Thus the conjecture fails at $N = 2^{121}$.

**Theorem 2 (Asymptotic Refutation for All $p \in [1, 4/3)$ and Full Wire Size).**
For every real $p \in [1, 4/3)$, the Boolean family $M_d \in \{0, 1\}^{2^{d^2} \times 2^{d^2}}$ satisfies
$$\mathrm{S}_{\mathbb{R}, 1/2}(M_d) \;\le\; \frac{1}{2}\,\mathrm{S}_{\mathbb{R}}(M_d) \;\le\; r(d, 2)\cdot 2^{d^2} \;<\; 4(d + 1)\, 2^{\frac{5}{4} d^2},$$
$$\|M_d\|_{S_p} \;\ge\; |\mathrm{GL}_d(\mathbb{F}_2)|^{1/p}\cdot 2^{\binom{d}{2}} \;>\; 4^{-1/p}\, 2^{\left(\frac{1}{2} + \frac{1}{p}\right) d^2 - \frac{1}{2} d},$$
and consequently
$$\lim_{d \to \infty} \frac{\|M_d\|_{S_p}}{\mathrm{S}_{\mathbb{R}}(M_d)} \;=\; \lim_{d \to \infty} \frac{\|M_d\|_{S_p}}{\mathrm{S}_{\mathbb{R}, 1/2}(M_d)} \;=\; +\infty.$$
In particular, the critical Schatten exponent satisfies $p_{\mathrm{crit}} \ge 4/3$, strictly exceeding the Disjointness bridge cutoff $p^* = 1.244622685989\dots$ (where $\|R_1\|_{S_{p^*}} = 2$).

---

## 4. Complete Self-Contained Proof

### Lemma 1 ($2$-Pascal and Cauchy $2$-Binomial Identity)

For every integer $m \ge 0$ and every $x \in \mathbb{R}$,
$$\prod_{i=0}^{m-1} (1 + x\, 2^i) \;=\; \sum_{j=0}^{m} \binom{m}{j}_2 2^{\binom{j}{2}} x^j,$$
where $\binom{0}{2} = \binom{1}{2} = 0$ and the empty product for $m = 0$ equals $1$. In particular, setting $x = -1$ gives
$$\sum_{j=0}^{m} (-1)^j\, 2^{\binom{j}{2}} \binom{m}{j}_2 \;=\; \prod_{i=0}^{m-1} (1 - 2^i) \;=\; \begin{cases} 1 & \text{if } m = 0, \\ 0 & \text{if } m \ge 1. \end{cases}$$

**Proof.**
We first verify the $2$-Pascal recurrence: for all integers $m \ge 1$ and $0 \le j \le m$,
$$\binom{m}{j}_2 \;=\; \binom{m-1}{j}_2 + 2^{m-j}\binom{m-1}{j-1}_2.$$
For $j = 0$, both sides equal $1$ (since $\binom{m-1}{-1}_2 = 0$). For $j = m$, both sides equal $1$ (since $\binom{m-1}{m}_2 = 0$ and $2^0 \binom{m-1}{m-1}_2 = 1$). For $1 \le j \le m - 1$,
$$\begin{aligned}
\binom{m-1}{j}_2 + 2^{m-j}\binom{m-1}{j-1}_2
&= \frac{\prod_{i=0}^{j-2}(2^{m-1-i} - 1)}{\prod_{i=1}^{j}(2^i - 1)}\Bigl[(2^{m-j} - 1) + 2^{m-j}(2^j - 1)\Bigr] \\
&= \frac{\prod_{i=0}^{j-2}(2^{m-1-i} - 1)}{\prod_{i=1}^{j}(2^i - 1)}\cdot (2^m - 1) \;=\; \binom{m}{j}_2,
\end{aligned}$$
where the empty product ($j = 1$) equals $1$.

We now prove the polynomial identity by induction on $m \ge 0$. For $m = 0$, both sides equal $1$. Assuming the identity for $m - 1 \ge 0$, we obtain
$$\begin{aligned}
\prod_{i=0}^{m-1}(1 + x\,2^i)
&= (1 + x\,2^{m-1})\sum_{j=0}^{m-1} \binom{m-1}{j}_2 2^{\binom{j}{2}} x^j \\
&= \sum_{j=0}^{m} \left(\binom{m-1}{j}_2 2^{\binom{j}{2}} + \binom{m-1}{j-1}_2 2^{\binom{j-1}{2} + m - 1}\right) x^j.
\end{aligned}$$
For $j = 0$, the coefficient of $x^0$ is $\binom{m-1}{0}_2 2^0 + 0 = 1 = \binom{m}{0}_2 2^{\binom{0}{2}}$. For every $1 \le j \le m$, we have $\binom{j-1}{2} + (m - 1) = \binom{j}{2} - (j - 1) + (m - 1) = \binom{j}{2} + (m - j)$, so the coefficient of $x^j$ is
$$2^{\binom{j}{2}}\left(\binom{m-1}{j}_2 + 2^{m-j}\binom{m-1}{j-1}_2\right) \;=\; 2^{\binom{j}{2}}\binom{m}{j}_2.$$
Finally, substituting $x = -1$ yields $\prod_{i=0}^{m-1}(1 - 2^i)$, which is the empty product $1$ when $m = 0$ and vanishes when $m \ge 1$ due to the $i = 0$ factor $1 - 2^0 = 0$. $\square$

---

### Lemma 2 (Explicit Depth-2 Circuit and $(1/2)$-Volume Upper Bound)

For every integer $d \ge 1$, there exists an explicit depth-2 synchronous real linear circuit $C = (A, B)$ computing $M_d$ with
$$\rho_C(1/2) \;=\; r(d, 2)\cdot 2^{d^2} \qquad\text{and}\qquad \mathrm{S}(C) \;=\; 2\, r(d, 2)\cdot 2^{d^2}.$$
Consequently,
$$\mathrm{S}_{\mathbb{R}, 1/2}(M_d) \;\le\; r(d, 2)\cdot 2^{d^2} \qquad\text{and}\qquad \mathrm{S}_{\mathbb{R}}(M_d) \;\le\; 2\, r(d, 2)\cdot 2^{d^2}.$$

**Proof.**
Let $\mathcal{L}_d$ denote the finite set of all $\mathbb{F}_2$-linear subspaces $V \le \mathbb{F}_2^d$. Define the middle-gate index set
$$\mathcal{I} \;:=\; \bigl\{(V, \varphi) \;:\; V \in \mathcal{L}_d,\; \varphi \in \operatorname{Hom}_{\mathbb{F}_2}(V, \mathbb{F}_2^d)\bigr\}, \qquad w := |\mathcal{I}| = \sum_{j=0}^d \binom{d}{j}_2 2^{d j}.$$
For each $(V, \varphi) \in \mathcal{I}$, define the fiber
$$F_{V, \varphi} \;:=\; \bigl\{X \in \mathbb{F}_2^{d \times d} \;:\; X v = \varphi(v) \text{ for all } v \in V\bigr\} \;=\; \{X \in G_d : X|_V = \varphi\},$$
and define the real matrices $A \in \mathbb{R}^{G_d \times \mathcal{I}}$ and $B \in \mathbb{R}^{\mathcal{I} \times G_d}$ by
$$A[X, (V, \varphi)] \;:=\; \begin{cases} (-1)^{\dim V} 2^{\binom{\dim V}{2}} & \text{if } X \in F_{V, \varphi}, \\ 0 & \text{otherwise,} \end{cases}
\qquad
B[(V, \varphi), Y] \;:=\; \begin{cases} 1 & \text{if } Y \in F_{V, \varphi}, \\ 0 & \text{otherwise.} \end{cases}$$

**Correctness ($A B = M_d$).**
For every pair $X, Y \in G_d$,
$$(A B)[X, Y] \;=\; \sum_{V \in \mathcal{L}_d} (-1)^{\dim V} 2^{\binom{\dim V}{2}} \sum_{\varphi \in \operatorname{Hom}_{\mathbb{F}_2}(V, \mathbb{F}_2^d)} \mathbf{1}[X|_V = \varphi]\, \mathbf{1}[Y|_V = \varphi].$$
For each fixed $V \in \mathcal{L}_d$, the restriction $X|_V$ is a unique element of $\operatorname{Hom}_{\mathbb{F}_2}(V, \mathbb{F}_2^d)$, so the inner sum equals $\mathbf{1}[X|_V = Y|_V]$. Over $\mathbb{F}_2$, $X v = Y v$ holds for all $v \in V$ if and only if $(X + Y) v = 0$ for all $v \in V$, i.e., $V \subseteq \ker(X + Y)$. Setting $K := \ker(X + Y) \le \mathbb{F}_2^d$ and $m := \dim K \in \{0, 1, \dots, d\}$, the number of $j$-dimensional subspaces $V \le K$ is $\binom{m}{j}_2$, whence by Lemma 1,
$$(A B)[X, Y] \;=\; \sum_{V \le K} (-1)^{\dim V} 2^{\binom{\dim V}{2}} \;=\; \sum_{j=0}^{m} (-1)^j 2^{\binom{j}{2}} \binom{m}{j}_2 \;=\; \mathbf{1}[m = 0] \;=\; \mathbf{1}[\det_{\mathbb{F}_2}(X + Y) \neq 0] \;=\; M_d[X, Y].$$
Thus $A B = M_d$ holds identically.

**Exact $(1/2)$-volume and wire size.**
Fix $V \in \mathcal{L}_d$ of dimension $j = \dim V$, and choose a basis $v_1, \dots, v_j$ of $V$, extended to a basis $v_1, \dots, v_d$ of $\mathbb{F}_2^d$. A linear map $\varphi : V \to \mathbb{F}_2^d$ is uniquely specified by $(\varphi(v_1), \dots, \varphi(v_j)) \in (\mathbb{F}_2^d)^j$, so $|\operatorname{Hom}_{\mathbb{F}_2}(V, \mathbb{F}_2^d)| = 2^{d j}$. Likewise, a matrix $X \in \mathbb{F}_2^{d \times d}$ is uniquely specified by $(X v_1, \dots, X v_d) \in (\mathbb{F}_2^d)^d$, so fixing $X|_V = \varphi$ determines $X v_1, \dots, X v_j$ uniquely and leaves $X v_{j+1}, \dots, X v_d \in \mathbb{F}_2^d$ completely free; hence $|F_{V, \varphi}| = 2^{d(d - j)}$ for every $\varphi$.

Because $(-1)^j 2^{\binom{j}{2}} \neq 0$ and $1 \neq 0$, every middle gate $k = (V, \varphi)$ satisfies
$$\operatorname{nnz}\bigl(A[*, k]\bigr) \;=\; \operatorname{nnz}\bigl(B[k, *]\bigr) \;=\; |F_{V, \varphi}| \;=\; 2^{d(d - j)}.$$
Therefore,
$$\rho_C(1/2) \;=\; \sum_{V \in \mathcal{L}_d} \sum_{\varphi \in \operatorname{Hom}_{\mathbb{F}_2}(V, \mathbb{F}_2^d)} \sqrt{2^{d(d - \dim V)} \cdot 2^{d(d - \dim V)}} \;=\; \sum_{j=0}^{d} \binom{d}{j}_2 \cdot 2^{d j} \cdot 2^{d(d - j)} \;=\; r(d, 2)\cdot 2^{d^2},$$
and $\mathrm{S}(C) = \operatorname{nnz}(A) + \operatorname{nnz}(B) = 2\,\rho_C(1/2) = 2\, r(d, 2)\cdot 2^{d^2}$. $\square$

---

### Lemma 3 (Exact Real Orthonormal Eigenbasis and Singular Values of $M_d$)

For every integer $d \ge 1$, the real symmetric matrix $M_d \in \{0, 1\}^{2^{d^2} \times 2^{d^2}}$ has an orthonormal eigenbasis $\{u_W : W \in G_d\} \subset \mathbb{R}^{G_d}$ with real eigenvalues $\{\lambda_W : W \in G_d\}$ given by
$$\lambda_W \;=\; \sum_{\substack{V \in \mathcal{L}_d \\ \operatorname{rowspace}(W) \subseteq V}} (-1)^{\dim V}\, 2^{\binom{\dim V}{2} + d(d - \dim V)}.$$
In particular:
1. The singular values of $M_d$ (with multiplicity) are $\{|\lambda_W| : W \in G_d\}$.
2. For every full-rank matrix $W \in \mathrm{GL}_d(\mathbb{F}_2)$,
   $$\lambda_W \;=\; (-1)^d\, 2^{\binom{d}{2}}, \qquad\text{hence}\qquad |\lambda_W| \;=\; 2^{\binom{d}{2}}.$$
3. For every matrix $W \in G_d$ of rank $d - 1$,
   $$\lambda_W \;=\; (-1)^{d-1}\, 2^{\binom{d}{2}}, \qquad\text{hence}\qquad |\lambda_W| \;=\; 2^{\binom{d}{2}}.$$

**Proof.**
For $W, X \in G_d = \mathbb{F}_2^{d \times d}$, define the $\mathbb{F}_2$-valued inner product
$$\langle W, X \rangle \;:=\; \sum_{a=1}^d \sum_{b=1}^d W_{a,b} X_{a,b} \in \mathbb{F}_2,$$
and define the real vector $u_W \in \mathbb{R}^{G_d}$ by
$$u_W[X] \;:=\; 2^{-d^2 / 2}\, (-1)^{\langle W, X \rangle}.$$

**Orthonormality.**
For any $W_1, W_2 \in G_d$, setting $\Delta := W_1 + W_2 \in G_d$,
$$u_{W_1}^T u_{W_2} \;=\; 2^{-d^2} \sum_{X \in G_d} (-1)^{\langle \Delta, X \rangle} \;=\; 2^{-d^2} \prod_{a=1}^d \prod_{b=1}^d \sum_{x \in \mathbb{F}_2} (-1)^{\Delta_{a,b} x} \;=\; \begin{cases} 1 & \text{if } \Delta = 0\ (\text{i.e., } W_1 = W_2), \\ 0 & \text{otherwise.} \end{cases}$$
Thus $\{u_W : W \in G_d\}$ is an orthonormal basis of $\mathbb{R}^{N}$.

**Eigenvector equation and singular values.**
For any $W, X \in G_d$, substituting $Z = X + Y$ (a bijection $Y = X + Z$ on $G_d$) gives
$$\begin{aligned}
(M_d u_W)[X]
&= 2^{-d^2 / 2} \sum_{Y \in G_d} \mathbf{1}[X + Y \in \mathrm{GL}_d(\mathbb{F}_2)]\, (-1)^{\langle W, Y \rangle} \\
&= 2^{-d^2 / 2} \sum_{Z \in G_d} \mathbf{1}[Z \in \mathrm{GL}_d(\mathbb{F}_2)]\, (-1)^{\langle W, X + Z \rangle} \\
&= \left(\sum_{Z \in G_d} \mathbf{1}[Z \in \mathrm{GL}_d(\mathbb{F}_2)]\, (-1)^{\langle W, Z \rangle}\right) u_W[X] \;=\; \lambda_W\, u_W[X],
\end{aligned}$$
where $\lambda_W := \sum_{Z \in G_d} \mathbf{1}[Z \in \mathrm{GL}_d(\mathbb{F}_2)]\, (-1)^{\langle W, Z \rangle} \in \mathbb{Z}$. Since $M_d$ is real symmetric, $M_d^T M_d u_W = M_d^2 u_W = \lambda_W^2 u_W$. Because $\{u_W : W \in G_d\}$ is an orthonormal basis of $\mathbb{R}^N$, the orthogonal matrix $U$ with columns $u_W$ diagonalizes $M_d^T M_d$ as $U^T (M_d^T M_d) U = \operatorname{diag}(\lambda_W^2 : W \in G_d)$. Hence the eigenvalues of $M_d^T M_d$ (with multiplicity) are $\{\lambda_W^2 : W \in G_d\}$, and the singular values of $M_d$ are their nonnegative square roots $\{|\lambda_W| : W \in G_d\}$.

**Evaluation of $\lambda_W$.**
Applying Lemma 1 to $K = \ker(Z)$ (exactly as in Lemma 2 with $Y = 0$) gives the pointwise identity
$$\mathbf{1}[Z \in \mathrm{GL}_d(\mathbb{F}_2)] \;=\; \sum_{V \in \mathcal{L}_d} (-1)^{\dim V} 2^{\binom{\dim V}{2}}\, \mathbf{1}[Z V = 0].$$
Substituting this into the definition of $\lambda_W$ and exchanging the finite sums yields
$$\lambda_W \;=\; \sum_{V \in \mathcal{L}_d} (-1)^{\dim V} 2^{\binom{\dim V}{2}} \sum_{Z \in \mathcal{K}_V} (-1)^{\langle W, Z \rangle},$$
where $\mathcal{K}_V := \{Z \in \mathbb{F}_2^{d \times d} : Z v = 0\ \forall v \in V\}$.

Write $w_1^T, \dots, w_d^T$ and $z_1^T, \dots, z_d^T$ for the rows of $W$ and $Z$, respectively, and let $V^\perp := \{z \in \mathbb{F}_2^d : z^T v = 0\ \forall v \in V\}$ with respect to the standard dot product $(u, v) \mapsto u^T v = \sum_{c=1}^d u_c v_c$ on $\mathbb{F}_2^d$. Because the Gram matrix of this bilinear form is $I_d$ (invertible over $\mathbb{F}_2$), the linear map $\Phi : \mathbb{F}_2^d \to (\mathbb{F}_2^d)^*$ defined by $\Phi(u)(v) = u^T v$ is an isomorphism; hence $V^\perp = \ker(\mathrm{res}_V \circ \Phi)$ has dimension $d - \dim V$, and similarly $\dim((V^\perp)^\perp) = \dim V$. Since $V \subseteq (V^\perp)^\perp$, it follows that $(V^\perp)^\perp = V$.

Now $Z \in \mathcal{K}_V$ holds if and only if $z_a \in V^\perp$ for every $a \in \{1, \dots, d\}$, so $\mathcal{K}_V$ is an $\mathbb{F}_2$-linear subspace of $G_d$ of dimension $d(d - \dim V)$ and cardinality $2^{d(d - \dim V)}$. Moreover, $Z \mapsto \langle W, Z \rangle = \sum_{a=1}^d w_a^T z_a$ is an $\mathbb{F}_2$-linear functional on $\mathcal{K}_V$. If this functional takes the value $1$ on some $Z_0 \in \mathcal{K}_V$, then the bijection $Z \mapsto Z + Z_0$ on $\mathcal{K}_V$ negates the sum $\sum_{Z \in \mathcal{K}_V} (-1)^{\langle W, Z \rangle}$, forcing it to be $0$; otherwise it is identically $0$ on $\mathcal{K}_V$ and the sum equals $|\mathcal{K}_V| = 2^{d(d - \dim V)}$. Finally, $\sum_{a=1}^d w_a^T z_a = 0$ for all $(z_1, \dots, z_d) \in (V^\perp)^d$ if and only if $w_a^T z = 0$ for all $z \in V^\perp$ and all $a \in \{1, \dots, d\}$, i.e., $w_a \in (V^\perp)^\perp = V$ for all $a$, i.e., $\operatorname{rowspace}(W) \subseteq V$. Therefore,
$$\lambda_W \;=\; \sum_{\substack{V \in \mathcal{L}_d \\ \operatorname{rowspace}(W) \subseteq V}} (-1)^{\dim V}\, 2^{\binom{\dim V}{2} + d(d - \dim V)}.$$

**Claims (2) and (3).**
- If $W \in \mathrm{GL}_d(\mathbb{F}_2)$, then $\operatorname{rowspace}(W) = \mathbb{F}_2^d$, so the unique subspace $V \in \mathcal{L}_d$ containing $\operatorname{rowspace}(W)$ is $V = \mathbb{F}_2^d$ ($\dim V = d$). The sum has a single term:
  $$\lambda_W \;=\; (-1)^d\, 2^{\binom{d}{2} + 0} \;=\; (-1)^d\, 2^{\binom{d}{2}}.$$
- If $\operatorname{rank}(W) = d - 1$, then $H := \operatorname{rowspace}(W)$ has dimension $d - 1$, so the only subspaces $V \in \mathcal{L}_d$ containing $H$ are $V = H$ ($\dim V = d - 1$) and $V = \mathbb{F}_2^d$ ($\dim V = d$). Since $\binom{d-1}{2} + d = \frac{(d-1)(d-2) + 2d}{2} = \frac{d^2 - d + 2}{2} = \binom{d}{2} + 1$, the two-term sum simplifies to
  $$\lambda_W \;=\; (-1)^{d-1}\, 2^{\binom{d}{2} + 1} + (-1)^d\, 2^{\binom{d}{2}} \;=\; (-1)^{d-1}\, 2^{\binom{d}{2}}. \qquad \square$$

---

### Proof of Theorem 1 (Primary Counterexample $M_{11}$ at $d = 11$, $N = 2^{121}$)

For any $d \ge 1$, discarding all nonnegative terms $W \notin \mathrm{GL}_d(\mathbb{F}_2)$ from the Schatten-$6/5$ sum and applying Lemma 3(1)–(2) gives
$$\|M_d\|_{S_{6/5}} \;=\; \left(\sum_{W \in G_d} |\lambda_W|^{6/5}\right)^{5/6} \;\ge\; \left(\sum_{W \in \mathrm{GL}_d(\mathbb{F}_2)} \left(2^{\binom{d}{2}}\right)^{6/5}\right)^{5/6} \;=\; |\mathrm{GL}_d(\mathbb{F}_2)|^{5/6}\cdot 2^{\binom{d}{2}}.$$
On the other hand, Lemma 2 gives $\mathrm{S}_{\mathbb{R}, 1/2}(M_d) \le r(d, 2)\cdot 2^{d^2}$. Raising both sides to the $6$-th power (both sides are positive reals), we obtain
$$\|M_d\|_{S_{6/5}}^6 \;\ge\; |\mathrm{GL}_d(\mathbb{F}_2)|^5 \cdot 2^{3 d(d - 1)}, \qquad \mathrm{S}_{\mathbb{R}, 1/2}(M_d)^6 \;\le\; r(d, 2)^6 \cdot 2^{6 d^2}.$$
Dividing out the common factor $2^{3 d(d - 1)}$ (noting $6 d^2 - 3 d(d - 1) = 3 d(d + 1)$), the strict refutation $\mathrm{S}_{\mathbb{R}, 1/2}(M_d) < \|M_d\|_{S_{6/5}}$ follows from the single exact integer inequality
$$|\mathrm{GL}_d(\mathbb{F}_2)|^5 \;>\; r(d, 2)^6 \cdot 2^{3 d(d + 1)}.$$

Now take $d = 11$ ($N = 2^{121}$, $3 d(d + 1) = 396$). Exact integer evaluation yields:
- Gaussian binomials $\binom{11}{j}_2$ for $j = 0, \dots, 11$:
  $$1,\; 2047,\; 698027,\; 50955971,\; 866251507,\; 3548836819,\; 3548836819,\; 866251507,\; 50955971,\; 698027,\; 2047,\; 1,$$
  whose sum is
  $$r(11, 2) \;=\; 8{,}933{,}488{,}744.$$
- Order of $\mathrm{GL}_{11}(\mathbb{F}_2)$:
  $$|\mathrm{GL}_{11}(\mathbb{F}_2)| \;=\; \prod_{i=0}^{10} (2^{11} - 2^i) \;=\; 768{,}105{,}432{,}118{,}265{,}670{,}534{,}631{,}586{,}896{,}281{,}600.$$
- Exact $180$-digit integer comparison (verified in `verify.py`):
  $$|\mathrm{GL}_{11}(\mathbb{F}_2)|^5 \;=\; 267364771047424101734776530419754367504738128838554753661727833565103672167708254328817934551659143496645789732413208584094940260436361496500474633696696544914449377525760000000000,$$
  $$r(11, 2)^6 \cdot 2^{396} \;=\; 82036070603659598920939917413526348510833212804727127526880550841086140016722249767965731752008044881958649644680978030956062838676005788066128103952708500975808113846357554364416.$$
Indeed, $|\mathrm{GL}_{11}(\mathbb{F}_2)|^5 > 3 \cdot r(11, 2)^6 \cdot 2^{396}$ (with exact integer quotient $3$, ratio $\approx 3.259112$), proving
$$\|M_{11}\|_{S_{6/5}} \;>\; 3^{1/6}\,\mathrm{S}_{\mathbb{R}, 1/2}(M_{11}) \;>\; \mathrm{S}_{\mathbb{R}, 1/2}(M_{11}). \qquad \square$$

---

### Additional Concrete Witnesses (Also Verified in `verify.py`)

1. **Smaller dimension ($d = 10$, $N = 2^{100}$) via ranks $9$ and $10$:**
   By Lemma 3(2)–(3), every $W \in G_d$ of rank $d$ or $d - 1$ has $|\lambda_W| = 2^{\binom{d}{2}}$. The number of rank-$(d-1)$ matrices in $\mathbb{F}_2^{d \times d}$ is $\binom{d}{d-1}_2 \prod_{i=0}^{d-2}(2^d - 2^i) = (2^d - 1)\,|\mathrm{GL}_d(\mathbb{F}_2)| / 2^{d-1}$, so the combined count of matrices with rank $\ge d - 1$ is
   $$K_d \;:=\; |\mathrm{GL}_d(\mathbb{F}_2)| + (2^d - 1)\frac{|\mathrm{GL}_d(\mathbb{F}_2)|}{2^{d-1}}.$$
   At $d = 10$ ($r(10, 2) = 229{,}755{,}605$, $K_{10} = 1{,}098{,}604{,}708{,}506{,}680{,}424{,}080{,}080{,}896{,}000$), exact integer arithmetic verifies $K_{10}^5 \cdot 2^{270} > 4 \cdot (r(10, 2)\cdot 2^{100})^6$, giving $\|M_{10}\|_{S_{6/5}} > 4^{1/6}\,\mathrm{S}_{\mathbb{R}, 1/2}(M_{10}) > 1.259\,\mathrm{S}_{\mathbb{R}, 1/2}(M_{10})$.

2. **Full wire-size refutation ($\mathrm{S}_{\mathbb{R}}(M) < \|M\|_{S_{6/5}}$):**
   Since $\mathrm{S}_{\mathbb{R}}(M_d) \le 2\, r(d, 2)\, 2^{d^2}$ by Lemma 2, exact integer arithmetic verifies:
   - at $d = 11$ (using $K_{11}$): $K_{11}^5 \cdot 2^{330} > 12 \cdot (2\, r(11, 2)\, 2^{121})^6$, so $\|M_{11}\|_{S_{6/5}} > 12^{1/6}\,\mathrm{S}_{\mathbb{R}}(M_{11}) > 1.51\,\mathrm{S}_{\mathbb{R}}(M_{11})$;
   - at $d = 12$ (using pure $\mathrm{GL}_{12}(\mathbb{F}_2)$ alone): $|\mathrm{GL}_{12}(\mathbb{F}_2)|^5 \cdot 2^{396} > 16 \cdot (2\, r(12, 2)\, 2^{144})^6$, so $\|M_{12}\|_{S_{6/5}} > 2^{2/3}\,\mathrm{S}_{\mathbb{R}}(M_{12}) > 1.58\,\mathrm{S}_{\mathbb{R}}(M_{12})$.

3. **Odd-prime witness ($d = 7$, $p = 5$, $N = 5^{49}$):**
   The exact same construction over $\mathbb{F}_p$ ($M_{d, p}[X, Y] = \mathbf{1}[\det_{\mathbb{F}_p}(X - Y) \neq 0]$) has $\mathrm{S}_{\mathbb{R}, 1/2}(M_{d, p}) \le r(d, p)\, p^{d^2}$ and $|\lambda_W| = p^{\binom{d}{2}}$ for all $W \in \mathrm{GL}_d(\mathbb{F}_p)$, giving $|\mathrm{GL}_7(\mathbb{F}_5)|^5 > r(7, 5)^6 \cdot 5^{168}$ already at $d = 7$.

---

### Proof of Theorem 2 (Asymptotic Refutation for All $p \in [1, 4/3)$)

We establish elementary, self-contained bounds on $|\mathrm{GL}_d(\mathbb{F}_2)|$ and $r(d, 2)$ for every $d \ge 1$. First, for any reals $x_1, \dots, x_k \in [0, 1]$, an immediate induction gives $\prod_{i=1}^k (1 - x_i) \ge 1 - \sum_{i=1}^k x_i$. Applying this to $x_t = 2^{-t}$ ($2 \le t \le m$) yields, for every integer $m \ge 1$,
$$\prod_{t=1}^{m} (1 - 2^{-t}) \;=\; \frac{1}{2}\prod_{t=2}^{m} (1 - 2^{-t}) \;\ge\; \frac{1}{2}\left(1 - \sum_{t=2}^{m} 2^{-t}\right) \;>\; \frac{1}{2}\left(1 - \frac{1}{2}\right) \;=\; \frac{1}{4}.$$

1. **Lower bound on $|\mathrm{GL}_d(\mathbb{F}_2)|$:**
   $$|\mathrm{GL}_d(\mathbb{F}_2)| \;=\; \prod_{i=0}^{d-1} (2^d - 2^i) \;=\; 2^{d^2}\prod_{t=1}^{d} (1 - 2^{-t}) \;>\; \frac{1}{4}\, 2^{d^2}.$$
   Therefore, by Lemma 3(1)–(2), for every $p \ge 1$,
   $$\|M_d\|_{S_p} \;\ge\; |\mathrm{GL}_d(\mathbb{F}_2)|^{1/p}\cdot 2^{\binom{d}{2}} \;>\; 4^{-1/p}\, 2^{\left(\frac{1}{2} + \frac{1}{p}\right) d^2 - \frac{1}{2} d}.$$

2. **Upper bound on $r(d, 2)$:**
   For every $0 \le j \le d$, factoring out powers of $2$ from numerator and denominator gives
   $$\binom{d}{j}_2 \;=\; \prod_{i=0}^{j-1} \frac{2^{d-i} - 1}{2^{j-i} - 1} \;=\; 2^{j(d - j)} \prod_{i=0}^{j-1} \frac{1 - 2^{-(d-i)}}{1 - 2^{-(j-i)}} \;\le\; \frac{2^{j(d - j)}}{\prod_{t=1}^{j} (1 - 2^{-t})} \;<\; 4\cdot 2^{j(d - j)} \;\le\; 4\cdot 2^{d^2 / 4},$$
   using $1 - 2^{-(d-i)} \le 1$, $\prod_{t=1}^j (1 - 2^{-t}) > 1/4$ (trivially $1 > 1/4$ for $j = 0$), and $j(d - j) = \frac{d^2}{4} - \left(j - \frac{d}{2}\right)^2 \le \frac{d^2}{4}$. Summing over $j = 0, \dots, d$ yields
   $$r(d, 2) \;<\; 4(d + 1)\, 2^{d^2 / 4},$$
   and hence by Lemma 2,
   $$\mathrm{S}_{\mathbb{R}, 1/2}(M_d) \;\le\; \frac{1}{2}\,\mathrm{S}_{\mathbb{R}}(M_d) \;\le\; r(d, 2)\cdot 2^{d^2} \;<\; 4(d + 1)\, 2^{\frac{5}{4} d^2}.$$

3. **Diverging ratio for all $p \in [1, 4/3)$:**
   Combining the two bounds gives
   $$\frac{\|M_d\|_{S_p}}{\mathrm{S}_{\mathbb{R}}(M_d)} \;\ge\; \frac{\|M_d\|_{S_p}}{2\,r(d, 2)\,2^{d^2}} \;>\; \frac{1}{8\cdot 4^{1/p}(d + 1)}\, 2^{\left(\frac{1}{p} - \frac{3}{4}\right) d^2 - \frac{1}{2} d}.$$
   Whenever $1 \le p < 4/3$, the leading quadratic coefficient $\frac{1}{p} - \frac{3}{4}$ is strictly positive, so the right-hand side diverges to $+\infty$ as $d \to \infty$ (and likewise for $\|M_d\|_{S_p} / \mathrm{S}_{\mathbb{R}, 1/2}(M_d)$, which is at least twice as large). $\square$

---

## 5. Exact-Arithmetic Verification

The standalone script [`verify.py`](verify.py) (pure Python arbitrary-precision `int` arithmetic; zero floating-point operations) independently verifies:
1. The $q$-Pascal and Cauchy $q$-binomial identities (Lemma 1) for $0 \le m \le 12$ and $q \in \{2, 3, 5\}$.
2. Explicit dense construction of $M_{d, p}$, entrywise verification of the explicit depth-2 circuit $A B = M_{d, p}$, and exact equality $\rho_C(1/2) = r(d, p)\, p^{d^2}$ (Lemma 2) on $(d, p) \in \{(2, 2), (2, 3), (3, 2)\}$ ($N = 16, 81, 512$; widths $w = 29, 118, 1017$).
3. Exact Walsh-Hadamard orthogonality and eigenvector equations $M_d \chi_W = \lambda_W \chi_W$ for **all** $W \in \mathbb{F}_2^{d \times d}$ at $d = 2$ ($N = 16$) and $d = 3$ ($N = 512$), matching Lemma 3 on every rank class.
4. The exact integer counterexample inequalities (zero floats) for the primary witness $M_{11}$ ($N = 2^{121}$, pure $\mathrm{GL}_{11}(\mathbb{F}_2)$), the smaller witness $M_{10}$ ($N = 2^{100}$, ranks $9$ and $10$), the full wire-size witnesses $M_{11}$ and $M_{12}$, and the odd-prime witness $M_{7, 5}$ ($N = 5^{49}$).

Command:
```bash
.venv/bin/python targets/rigidity-tensors-disjointness-vol-r1/verify.py
```
Expected final output line: `PASS`.
