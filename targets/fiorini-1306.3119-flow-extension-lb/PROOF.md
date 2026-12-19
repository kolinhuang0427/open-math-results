# Explicit $0/1$-Polytopes Requiring Uncapacitated Flow-Based Extension Size $2^{\Omega(d)}$

This proof resolves Open Problem (iii) of Fiorini and Pashkovich (*"Uncapacitated Flow-based Extended Formulations"*, `arXiv:1306.3119v1`, §5, L490; *Math. Program.* 2015) affirmatively and unconditionally: we exhibit an explicit infinite family of $0/1$-polytopes $P_q \subseteq \{0, 1\}^{E_q}$ of dimension $d_q = \Theta(|E_q|) \to \infty$ such that **every** uncapacitated flow-based extension of $P_q$ has size $2^{\Omega(d_q)}$.

---

## 1. Main Theorem

**Theorem.** *Fix the prime $p := 4093$ (so $p \equiv 1 \pmod 4$) and set $c := p + 1 = 4094$. For every prime $q > p$ satisfying $q \equiv 1 \pmod 4$ and Legendre symbol $\left(\frac{p}{q}\right) = -1$ (of which there are infinitely many), let $G_q = X^{p, q}$ be the Lubotzky–Phillips–Sarnak bipartite $(p+1)$-regular Ramanujan graph on $L \sqcup R$ with $|L| = |R| = n := \frac{q(q^2 - 1)}{2}$, and let $P_q := \mathrm{PM}(G_q) = \mathrm{conv}\{\chi^M : M \text{ is a perfect matching of } G_q\} \subseteq \{0, 1\}^{E(G_q)}$. Then:*
1. *$P_q$ is an explicit, polynomial-time constructible $0/1$-polytope of exact dimension $d_q = (c - 2) n + 1 = 4092 n + 1$ (and ambient dimension $|E(G_q)| = c n = 4094 n$).*
2. *Every uncapacitated flow-based extension of $P_q$ has size (number of arcs) at least*
   $$\frac{1}{2}\bigl(e^{n / 150} - 1\bigr) \;\ge\; \frac{1}{2}\bigl(e^{d_q / 615{,}000} - 1\bigr) \;=\; 2^{\Omega(d_q)}.$$

*(Remark: The same proof already works for $p = 1021$, $c = 1022$, giving exponent $\approx n/260$; we choose $p = 4093$ to give wide, transparent constant margins. Note also that $P_q$ has exact vertex count $\mathrm{pm}(G_q) \le (c!)^{n/c} = 2^{O(n)} = 2^{O(d_q)}$, so the bound $2^{\Omega(d_q)}$ is tight up to the constant in the exponent.)*

---

## 2. Explicit Construction and Classical Inputs

### 2.1. The Family $G_q = X^{p, q}$ (Lubotzky–Phillips–Sarnak 1988)
Fix $p = 4093$ (prime, $p \equiv 1 \pmod 4$; verified in `verify.py`). Since $p$ is odd and $p \equiv 1 \pmod 4$, pick any quadratic nonresidue $r \in \{1, \dots, p - 1\}$ modulo $p$. By Dirichlet's theorem on primes in arithmetic progressions (since $\gcd(r, p) = 1$ and $\gcd(4, p) = 1$, the system $q \equiv 1 \pmod 4$, $q \equiv r \pmod p$ defines a single residue class coprime to $4p$), there are infinitely many primes $q > p$ with $q \equiv 1 \pmod 4$ and $q \equiv r \pmod p$. For every such $q$, quadratic reciprocity gives $\left(\frac{p}{q}\right) = \left(\frac{q}{p}\right) = \left(\frac{r}{p}\right) = -1$.

Recall the explicit Cayley graph construction of Lubotzky–Phillips–Sarnak (1988, *Combinatorica* 8(3):261–277, Theorem 4.1; see also Davidoff–Sarnak–Valette 2003, *Elementary Number Theory, Group Theory, and Ramanujan Graphs*, Theorem 4.2.2):
- Since $q \equiv 1 \pmod 4$, fix $\iota \in \mathbb{F}_q$ with $\iota^2 = -1$. (Found deterministically in $\mathrm{poly}(q)$ time.)
- Let $\mathcal{Q}_p = \{(a_0, a_1, a_2, a_3) \in \mathbb{Z}^4 : a_0^2 + a_1^2 + a_2^2 + a_3^2 = p,\ a_0 > 0 \text{ odd},\ a_1, a_2, a_3 \text{ even}\}$. By Jacobi's four-square theorem, $|\mathcal{Q}_p| = p + 1 = c$.
- Associate to each $(a_0, a_1, a_2, a_3) \in \mathcal{Q}_p$ the matrix
  $$g(a_0, a_1, a_2, a_3) := \begin{pmatrix} a_0 + \iota a_1 & a_2 + \iota a_3 \\ -a_2 + \iota a_3 & a_0 - \iota a_1 \end{pmatrix} \in \mathrm{PGL}_2(\mathbb{F}_q).$$
  Note $\det g = a_0^2 + a_1^2 + a_2^2 + a_3^2 = p$ is a non-square in $\mathbb{F}_q$, so every generator lies in the non-trivial coset $\mathrm{PGL}_2(\mathbb{F}_q) \setminus \mathrm{PSL}_2(\mathbb{F}_q)$. Let $S_q = \{g(a) : a \in \mathcal{Q}_p\}$.
- $S_q$ is symmetric ($g(a_0, -a_1, -a_2, -a_3) = p\, g(a)^{-1} = g(a)^{-1}$ in $\mathrm{PGL}_2(\mathbb{F}_q)$), contains no identity element (as $0 < a_1^2 + a_2^2 + a_3^2 < p < q^2$), and has $c = p + 1$ distinct elements (if $g(a) \equiv \lambda g(b) \pmod q$, taking determinants gives $\lambda^2 \equiv 1 \implies \lambda \equiv \pm 1 \pmod q$, hence $a_i \equiv \pm b_i \pmod q$; since $|a_i|, |b_i| \le \sqrt{p}$ and $q > p > 2\sqrt{p}$, we get $a_i = \pm b_i$ in $\mathbb{Z}$, and $a_0, b_0 > 0$ forces $a = b$).
- Define $G_q = X^{p, q}$ to be the Cayley graph $\mathrm{Cay}(\mathrm{PGL}_2(\mathbb{F}_q), S_q)$.

By LPS (1988, Theorem 4.1) and Davidoff–Sarnak–Valette (2003, Theorem 4.2.2), $G_q$ satisfies:
1. **Simple, bipartite, $c$-regular, connected:** with bipartition $L = \mathrm{PSL}_2(\mathbb{F}_q)$ and $R = \mathrm{PGL}_2(\mathbb{F}_q) \setminus \mathrm{PSL}_2(\mathbb{F}_q)$, each of size $n = \frac{|\mathrm{PGL}_2(\mathbb{F}_q)|}{2} = \frac{q(q^2 - 1)}{2}$. (Note $8 \mid (q^2 - 1)$ since $q \equiv 1 \pmod 4$, so $4 \mid n$; in particular $n/2$ is an even integer.)
2. **Explicit:** constructed in time $O(p n) = O(n)$ given $q$ (and a prime $q$ of any desired bit-length is found in time polynomial in $q$, hence polynomial in $n$).
3. **Ramanujan:** every eigenvalue $\mu$ of the adjacency matrix $A(G_q)$ other than $\pm c$ satisfies $|\mu| \le 2\sqrt{p}$. Since $A(G_q) = \begin{pmatrix} 0 & B \\ B^T & 0 \end{pmatrix}$ where $B \in \{0, 1\}^{n \times n}$ is the biadjacency matrix ($L$ vs. $R$), the eigenvalues of $A(G_q)$ are $\pm \sigma_1(B), \dots, \pm \sigma_n(B)$, so the second largest singular value of $B$ satisfies
   $$\sigma_2(B) \le \lambda := 2\sqrt{p} = 2\sqrt{4093} < 128.$$
   *(Check: $128^2 = 16384 > 16372 = 4 \cdot 4093$.)*

### 2.2. Dimension of $P_q = \mathrm{PM}(G_q)$
By the Birkhoff–von Neumann theorem, the fractional perfect matching polytope of any bipartite graph equals its perfect matching polytope:
$$P_q = \mathrm{PM}(G_q) = \{x \in \mathbb{R}_{\ge 0}^{E(G_q)} : x(\delta(u)) = 1\ \forall u \in V(G_q)\}.$$
Since $G_q$ is $c$-regular, the vector $x^* = \frac{1}{c} \mathbf{1}_{E(G_q)}$ lies in $P_q$ and has every coordinate strictly positive. Therefore $P_q$ is nonempty, and its affine hull is precisely $\{x \in \mathbb{R}^{E(G_q)} : x(\delta(u)) = 1\ \forall u \in V(G_q)\}$. Since $G_q$ is connected and bipartite, the vertex-edge incidence matrix of $G_q$ has kernel of dimension $1$ (spanned by $+1$ on $L$ and $-1$ on $R$), hence rank $2n - 1$. Therefore:
$$d_q = \dim(P_q) = |E(G_q)| - (2n - 1) = c n - 2n + 1 = 4092 n + 1.$$
In particular, $d_q \le 4093 n$ (as $n \ge 1$), so $n / 150 \ge d_q / 613{,}950 > d_q / 615{,}000$.

### 2.3. Two Classical Permanent Bounds
Let $\mathrm{pm}(H)$ denote the number of perfect matchings of a bipartite graph $H$; if $|V(H) \cap L| = |V(H) \cap R| = k$, then $\mathrm{pm}(H) = \mathrm{perm}(B_H)$ where $B_H \in \{0, 1\}^{k \times k}$ is its biadjacency matrix (with $\mathrm{pm}(\emptyset) = 1$, and $\mathrm{pm}(H) = 0$ if $|V(H) \cap L| \ne |V(H) \cap R|$).

- **Lower bound (Falikman 1981; Egorychev 1981 — van der Waerden's conjecture):** For every $n \times n$ doubly stochastic matrix $D$, $\mathrm{perm}(D) \ge \frac{n!}{n^n}$. Applying this to $D = \frac{1}{c} B$ gives
  $$\mathrm{pm}(G_q) = c^n \mathrm{perm}\!\left(\frac{1}{c} B\right) \ge c^n \frac{n!}{n^n} > \left(\frac{c}{e}\right)^n, \tag{1}$$
  since $e^n = \sum_{j=0}^{\infty} \frac{n^j}{j!} > \frac{n^n}{n!}$.

- **Upper bound (Brégman 1973):** For every $k \times k$ $\{0, 1\}$-matrix $M$ with row sums $d_1, \dots, d_k$,
  $$\mathrm{perm}(M) \le \prod_{i=1}^k g(d_i), \qquad \text{where } g(r) := (r!)^{1/r} \text{ for } r \ge 1,\quad g(0) := 0. \tag{2}$$
  *(Check $g(0) = 0$: if any row is identically zero, $\mathrm{perm}(M) = 0$, so (2) holds trivially.)*

Note that $g(r)$ is **strictly increasing** for integers $r \ge 1$:
$$g(r) < g(r+1) \iff (r!)^{r+1} < \bigl((r+1)!\bigr)^r = (r!)^r (r+1)^r \iff r! < (r+1)^r,$$
which holds since each of the $r$ factors in $r! = 1 \cdot 2 \cdots r$ is strictly smaller than $r + 1$.

---

## 3. Lemmas

### Lemma 1 (Bipartite Expander Mixing Lemma)
Let $G = (L \sqcup R, E)$ be a $c$-regular bipartite graph with $|L| = |R| = n$ and biadjacency matrix $B$ satisfying $\sigma_2(B) \le \lambda$. For any $A \subseteq L$ and $C \subseteq R$,
$$e_G(A, C) \ge \frac{c}{n} |A| |C| - \lambda \frac{\sqrt{|A|(n - |A|)\, |C|(n - |C|)}}{n}.$$
In particular, if $|A| = k$ and $|C| = n - k$, then $e_G(A, C) \ge \frac{c - \lambda}{n} k(n - k)$.

*Proof.* Write $\mathbf{1}_A = \frac{|A|}{n} \mathbf{1} + u$ and $\mathbf{1}_C = \frac{|C|}{n} \mathbf{1} + v$, where $\mathbf{1} \in \mathbb{R}^n$ is the all-ones vector and $u, v \perp \mathbf{1}$. Since $B \mathbf{1} = c \mathbf{1}$ and $B^T \mathbf{1} = c \mathbf{1}$, the cross terms $u^T B \mathbf{1} = c\, u^T \mathbf{1} = 0$ and $\mathbf{1}^T B v = c\, \mathbf{1}^T v = 0$ vanish, so
$$e_G(A, C) = \mathbf{1}_A^T B \mathbf{1}_C = \frac{c}{n} |A| |C| + u^T B v.$$
Note that $\|u\|_2^2 = \|\mathbf{1}_A\|_2^2 - \frac{|A|^2}{n} = \frac{|A|(n - |A|)}{n}$, and similarly $\|v\|_2^2 = \frac{|C|(n - |C|)}{n}$. By the singular value decomposition of $B$, since $\mathbf{1} / \sqrt{n}$ is both a left and right singular vector for the largest singular value $\sigma_1(B) = c$, and $u, v \perp \mathbf{1}$, we have $|u^T B v| \le \sigma_2(B) \|u\|_2 \|v\|_2 \le \lambda \|u\|_2 \|v\|_2$. (When $B$ has repeated singular value $c$, $\sigma_2(B) = c$ and the bound still holds since $u^T B v$ lies in the orthogonal complement of the chosen pair $(\mathbf{1}/\sqrt{n}, \mathbf{1}/\sqrt{n})$.) Substituting $\|u\|_2 \|v\|_2$ yields the inequality. When $|A| = k$ and $|C| = n - k$, $\|u\|_2 \|v\|_2 = \frac{k(n - k)}{n}$, giving $\frac{c - \lambda}{n} k(n - k)$. $\square$

---

### Lemma 2 (Balanced Bipartite Cut-Product Bound)
Let $G_q = X^{4093, q}$ ($c = 4094$, $\lambda = 2\sqrt{4093} < 128$, $|L| = |R| = n$). Let $S', U' \subseteq V(G_q)$ be any two disjoint vertex subsets such that $|S'| \le n$, $|U'| \le n$, and both $G_q[S']$ and $G_q[U']$ admit a perfect matching (with convention $\mathrm{pm}(\emptyset) = 1$). Then
$$\frac{\mathrm{pm}(G_q[S']) \cdot \mathrm{pm}(G_q[U'])}{\mathrm{pm}(G_q)} \;\le\; e^{-n / 150}.$$

*Proof.* Set $k_1 := |S' \cap L| = |S' \cap R|$ and $k_2 := |U' \cap L| = |U' \cap R|$ (equalities hold because $G_q$ is bipartite and both induced subgraphs contain a perfect matching). Since $|S'| = 2 k_1 \le n$ and $|U'| = 2 k_2 \le n$, we have $0 \le k_1, k_2 \le n / 2$. Put $m := n - k_1 - k_2 \ge 0$. Set $r_1 := \lfloor 7c / 8 \rfloor = 3582$.

We first record two exact numerical inequalities (verified with pure integer arithmetic in `verify.py`, and following directly from Stirling's upper bound $r! < \sqrt{2\pi r}(r/e)^r e^{1/(12r)} < 3\sqrt{r}(r/e)^r$ for all $r \ge 1$):
- For $c = 4094$: $\frac{g(c)}{c / e} = \frac{e (c!)^{1/c}}{c} \le (3\sqrt{c})^{1/c} < e^{0.0013}$.
  *(Check: $\ln(3\sqrt{4094}) = \ln 3 + \frac{1}{2}\ln 4094 < 1.099 + 4.159 = 5.258$, and $5.258 / 4094 < 0.00129 < 0.0013$.)*
- For $r_1 = 3582$: $\frac{g(r_1)}{c / e} = \frac{r_1}{c} \cdot \frac{e (r_1!)^{1/r_1}}{r_1} \le \frac{7}{8} (3\sqrt{r_1})^{1/r_1} < e^{-0.132}$.
  *(Check: $\ln(8/7) > 0.1335$, $\ln(3\sqrt{3582}) < 1.099 + 4.092 = 5.191$, $5.191 / 3582 < 0.00145$, and $-0.1335 + 0.00145 = -0.13205 < -0.132$.)*

Note also $g(c) = (4094!)^{1/4094} \ge 1$. We split into two cases.

**Case 1: $m \ge n / 8$.** Then $k_1 + k_2 = n - m \le \frac{7}{8} n$. Applying Brégman's bound (2) to $G_q[S']$ and $G_q[U']$, using that every vertex has degree at most $c$ and $g$ is increasing (and $g(c) \ge 1$), gives
$$\mathrm{pm}(G_q[S']) \cdot \mathrm{pm}(G_q[U']) \le g(c)^{k_1 + k_2} \le g(c)^{7n / 8}.$$
Dividing by (1), $\mathrm{pm}(G_q) > (c / e)^n$:
$$\frac{\mathrm{pm}(G_q[S']) \cdot \mathrm{pm}(G_q[U'])}{\mathrm{pm}(G_q)} \le \left(\frac{g(c)}{c / e}\right)^{7n / 8} \left(\frac{e}{c}\right)^{n / 8} < \exp\!\left(n\left(\frac{7}{8} \cdot 0.0013 - \frac{1}{8}\ln\frac{4094}{e}\right)\right).$$
Since $4094 / e > 1500 > e^7$ (as $e^7 < 1100$), $\ln(4094/e) > 7$, so the exponent is at most $n(0.0012 - 0.875) < -0.8 n < -n / 150$.

**Case 2: $m < n / 8$.** Then $k_1 + k_2 = n - m > \frac{7}{8} n$. Since $k_2 \le \frac{n}{2}$, we obtain
$$\frac{3}{8} n < k_1 \le \frac{n}{2}.$$
Because $t \mapsto t(n - t)$ is increasing on $[0, n/2]$, we have $k_1(n - k_1) \ge \frac{3}{8} n \cdot \frac{5}{8} n = \frac{15}{64} n^2$. Set $A := S' \cap L$ ($|A| = k_1$) and $C := R \setminus S'$ ($|C| = n - k_1$). By Lemma 1 (using $\lambda < 128$),
$$\sum_{u \in A} \bigl(c - d_{G_q[S']}(u)\bigr) = e_{G_q}(A, C) \ge \frac{c - \lambda}{n} k_1(n - k_1) \ge \frac{15}{64}(4094 - 128) n = \frac{59490}{64} n > 512 n > \frac{c}{8} n.$$
Let $B := \{u \in A : d_{G_q[S']}(u) \le r_1\}$. Since $d_{G_q[S']}(u)$ is an integer and $r_1 = \lfloor 7c / 8 \rfloor$, every $u \in A \setminus B$ satisfies $d_{G_q[S']}(u) > 7c / 8$, i.e., $c - d_{G_q[S']}(u) < c / 8$, whereas every $u \in B$ satisfies $c - d_{G_q[S']}(u) \le c$. Using $|A| = k_1 \le n / 2$:
$$\frac{c}{8} n < |B| \cdot c + (k_1 - |B|) \cdot \frac{c}{8} \le |B| \cdot c + \frac{n}{2} \cdot \frac{c}{8} = |B| \cdot c + \frac{c}{16} n,$$
whence $|B| > \frac{n}{16}$.

Since $G_q[S']$ and $G_q[U']$ both admit a perfect matching, every vertex $u \in (S' \cup U') \cap L$ has induced degree at least $1$ (and at most $c$) in its subgraph, and every $u \in B$ has induced degree in $[1, r_1]$. Applying Brégman's bound (2) to $G_q[S']$ and $G_q[U']$, using monotonicity of $g$, $g(r_1) < g(c)$, $g(c) \ge 1$, $|B| > n / 16$, and $k_1 + k_2 \le n$:
$$\mathrm{pm}(G_q[S']) \cdot \mathrm{pm}(G_q[U']) \le g(r_1)^{|B|} \cdot g(c)^{k_1 + k_2 - |B|} \le g(r_1)^{|B|} \cdot g(c)^{n - |B|} \le g(r_1)^{n / 16} \cdot g(c)^{15n / 16}.$$
Dividing by (1), $\mathrm{pm}(G_q) > (c / e)^n$:
$$\frac{\mathrm{pm}(G_q[S']) \cdot \mathrm{pm}(G_q[U'])}{\mathrm{pm}(G_q)} \le \left(\frac{g(r_1)}{c / e}\right)^{n / 16} \left(\frac{g(c)}{c / e}\right)^{15n / 16} < \exp\!\left(n\left(-\frac{0.132}{16} + \frac{15}{16} \cdot 0.0013\right)\right).$$
Compute the coefficient: $-\frac{0.132}{16} + \frac{0.0195}{16} = -\frac{0.1125}{16} = -0.00703125 < -\frac{1}{150} = -0.006666\dots$. Thus the ratio is strictly less than $e^{-n / 150}$. $\square$

---

## 4. Proof of the Main Theorem

Let $Q \subseteq \mathbb{R}^A$ be a minimum-size uncapacitated flow-based extension of $P_q = \mathrm{PM}(G_q)$ with network $N = (V, A)$, source $s$, sink $t$, and linear projection $\pi : \mathbb{R}^A \to \mathbb{R}^{E(G_q)}$. By `arXiv:1306.3119v1` Lemmas 2 and 3 (`lem:nonnegative_pi`, `lem:acyclic`), we may assume that:
- $\pi$ is entrywise nonnegative ($\pi_e(\chi^{\{a\}}) \ge 0$ for all $e \in E(G_q)$ and $a \in A$),
- $N$ is acyclic, and $Q$ is the $s$–$t$ path polytope of $N$ (with flow value $k = 1$; note $P_q \ne \{0\}$ since $n \ge 1$).

By minimality of $N$, every node $v \in V$ and every arc $a \in A$ lies on at least one directed $s$–$t$ path in $N$ (otherwise deleting it preserves $Q$ and reduces size). In particular, every node $v \in V \setminus \{s\}$ has in-degree at least $1$, so $|A| \ge |V| - 1$, and therefore
$$|A| \ge \frac{|V| + |A| - 1}{2}. \tag{3}$$
*(Note that in `arXiv:1306.3119v1`, the size of $Q$ is the number of arcs $|A|$, i.e., the number of nonnegativity inequalities $\phi_a \ge 0$.)*

For each vertex $u \in V(G_q)$, the equation $\sum_{e \in \delta(u)} x_e = 1$ is valid for $P_q$. By `arXiv:1306.3119v1` Lemma 4 (`lem:equations`), for every node $v \in V$ there is a unique vector $\epsilon^v \in \mathbb{R}^{V(G_q)}$ such that for every directed $s$–$v$ path $\sigma_1$ in $N$ and every $u \in V(G_q)$,
$$\sum_{e \in \delta(u)} \pi_e(\chi^{\sigma_1}) = \epsilon_u^v.$$
Since $\pi$ is nonnegative:
- $\epsilon^v \ge 0$ for all $v \in V$, with $\epsilon^s = \mathbf{0}$ and $\epsilon^t = \mathbf{1}$;
- for every arc $a = (v_1, v_2) \in A$, picking any $s$–$v_1$ path $\sigma_1$ shows $\epsilon^{v_2}_u = \epsilon^{v_1}_u + \sum_{e \in \delta(u)} \pi_e(\chi^{\{a\}}) \ge \epsilon^{v_1}_u$, hence $\mathrm{supp}(\epsilon^{v_1}) \subseteq \mathrm{supp}(\epsilon^{v_2})$.

Define the cut set of nodes and arcs:
$$\mathcal{V}^* := \{v \in V : |\mathrm{supp}(\epsilon^v)| = n\}, \qquad \mathcal{A}^* := \{a = (v_1, v_2) \in A : |\mathrm{supp}(\epsilon^{v_1})| < n < |\mathrm{supp}(\epsilon^{v_2})|\}.$$

For every perfect matching $M$ of $G_q$, since $\chi^M$ is a vertex of $P_q = \pi(Q)$ and the vertices of $Q$ are the characteristic vectors $\chi^\sigma$ of directed $s$–$t$ paths in $N$, there exists an $s$–$t$ path $\sigma_M = (w_0, w_1, \dots, w_\ell)$ ($w_0 = s, w_\ell = t$) with $\pi(\chi^{\sigma_M}) = \chi^M$. Because the integers $|\mathrm{supp}(\epsilon^{w_j})|$ are nondecreasing from $0$ to $2n$, the path $\sigma_M$ must either contain a node $v \in \mathcal{V}^*$ or traverse an arc $a \in \mathcal{A}^*$. Assign each $M \in \mathrm{PM}(G_q)$ to one such element of $\mathcal{V}^* \cup \mathcal{A}^*$.

We prove that **every** element of $\mathcal{V}^* \cup \mathcal{A}^*$ receives at most $e^{-n / 150} \cdot \mathrm{pm}(G_q)$ perfect matchings.

### Claim 1 (Node bound).
*For every $v \in \mathcal{V}^*$, at most $e^{-n / 150} \cdot \mathrm{pm}(G_q)$ perfect matchings are assigned to $v$.*

*Proof.* Set $S := \mathrm{supp}(\epsilon^v)$ and $U := V(G_q) \setminus S$, so $S, U$ are disjoint and $|S| = |U| = n$. Let $M$ be any perfect matching assigned to $v$, and split its path $\sigma_M = \sigma_1 \cdot \sigma_2$ at $v$. Consider any edge $e = \{x, y\} \in E(G_q)$ with $x \in S$ and $y \in U$:
- Since $y \notin S$, we have $\epsilon^v_y = 0$, so by $\pi \ge 0$ we get $\pi_e(\chi^{\sigma_1}) = 0$.
- Since $x \in S$, we have $\epsilon^v_x = \sum_{e' \in \delta(x)} \pi_{e'}(\chi^{\sigma_1}) > 0$, so there exists an edge $e' \in \delta(x)$ with $\pi_{e'}(\chi^{\sigma_1}) > 0$. Necessarily $e' \ne e$.
- By $\pi \ge 0$, $\chi^M_{e'} = \pi_{e'}(\chi^{\sigma_1}) + \pi_{e'}(\chi^{\sigma_2}) \ge \pi_{e'}(\chi^{\sigma_1}) > 0$, so $e' \in M$.
- Because $M$ is a matching and $e \ne e'$ shares endpoint $x$ with $e'$, we have $e \notin M$.

Hence $M$ contains no edge between $S$ and $U$, so $M = M_1 \sqcup M_2$ with $M_1$ a perfect matching of $G_q[S]$ and $M_2$ a perfect matching of $G_q[U]$. If no perfect matching is assigned to $v$, the bound $0 \le e^{-n/150}\mathrm{pm}(G_q)$ is trivial. Otherwise both $G_q[S]$ and $G_q[U]$ admit a perfect matching, so the number of matchings assigned to $v$ is at most $\mathrm{pm}(G_q[S]) \cdot \mathrm{pm}(G_q[U]) \le e^{-n / 150} \cdot \mathrm{pm}(G_q)$ by Lemma 2. $\square$

### Claim 2 (Arc bound).
*For every $a = (v_1, v_2) \in \mathcal{A}^*$, at most $e^{-n / 150} \cdot \mathrm{pm}(G_q)$ perfect matchings are assigned to $a$.*

*Proof.* Set $S := \mathrm{supp}(\epsilon^{v_1})$ ($|S| < n$), $S_2 := \mathrm{supp}(\epsilon^{v_2})$ ($|S_2| > n$), $U := V(G_q) \setminus S_2$ ($|U| < n$), and $M_0 := \mathrm{supp}(\pi(\chi^{\{a\}})) \subseteq E(G_q)$. (Notice $S, S_2 \setminus S, U$ partition $V(G_q)$ since $S \subseteq S_2$.)

If no perfect matching is assigned to $a$, the bound is trivial. Otherwise let $M$ be any perfect matching assigned to $a$, and split $\sigma_M = \sigma_1 \cdot a \cdot \sigma_2$.
1. For every $e \in M_0$, $\chi^M_e \ge \pi_e(\chi^{\{a\}}) > 0$ (as $\pi \ge 0$), so $M_0 \subseteq M$. (In particular, $M_0$ is a matching determined solely by the arc $a$.)
2. For every $w \in S_2 \setminus S$, $\sum_{e \in \delta(w)} \pi_e(\chi^{\{a\}}) = \epsilon^{v_2}_w - \epsilon^{v_1}_w > 0$, so some edge of $M_0$ is incident to $w$. Thus $S_2 \setminus S \subseteq V(M_0)$.
3. Define $S' := S \setminus V(M_0)$ and $U' := U \setminus V(M_0)$ (note both sets depend only on $a$, are disjoint, satisfy $|S'| \le |S| < n$ and $|U'| \le |U| < n$, and partition $V(G_q) \setminus V(M_0)$).
4. Since $M_0 \subseteq M$ covers $V(M_0)$, every edge $e \in M \setminus M_0$ has both endpoints in $S' \sqcup U'$. We claim no edge $e = \{x, y\} \in M \setminus M_0$ has $x \in S'$ and $y \in U'$:
   - Since $y \in U' \subseteq U = V(G_q) \setminus S_2$ and $S \subseteq S_2$, we have $\epsilon^{v_1}_y = 0$, hence $\pi_e(\chi^{\sigma_1}) = 0$.
   - Since $x \in S' \subseteq S = \mathrm{supp}(\epsilon^{v_1})$, we have $\epsilon^{v_1}_x = \sum_{e' \in \delta(x)} \pi_{e'}(\chi^{\sigma_1}) > 0$, so some $e' \in \delta(x) \setminus \{e\}$ has $\pi_{e'}(\chi^{\sigma_1}) > 0$, hence $e' \in M$, contradicting that $M$ is a matching containing $e$.

Therefore every perfect matching $M$ assigned to $a$ decomposes uniquely as $M = M_0 \sqcup M_1 \sqcup M_2$, where $M_0$ is fixed (independent of $M$), $M_1$ is a perfect matching of $G_q[S']$, and $M_2$ is a perfect matching of $G_q[U']$. Since at least one such $M$ exists, both $G_q[S']$ and $G_q[U']$ admit a perfect matching, so the number of matchings assigned to $a$ is at most $\mathrm{pm}(G_q[S']) \cdot \mathrm{pm}(G_q[U']) \le e^{-n / 150} \cdot \mathrm{pm}(G_q)$ by Lemma 2. $\square$

### Conclusion
By Claims 1 and 2, summing over all elements of $\mathcal{V}^* \cup \mathcal{A}^*$ yields
$$\mathrm{pm}(G_q) \;\le\; \bigl(|\mathcal{V}^*| + |\mathcal{A}^*|\bigr) \cdot e^{-n / 150} \cdot \mathrm{pm}(G_q).$$
Since $\mathrm{pm}(G_q) > 0$ (by (1)), dividing gives $|V| + |A| \ge |\mathcal{V}^*| + |\mathcal{A}^*| \ge e^{n / 150}$. Finally, by (3) and $d_q = 4092 n + 1 \le 4093 n$,
$$|A| \;\ge\; \frac{1}{2}\bigl(e^{n / 150} - 1\bigr) \;\ge\; \frac{1}{2}\bigl(e^{d_q / 615{,}000} - 1\bigr) \;=\; 2^{\Omega(d_q)}.$$
This resolves Open Problem (iii) of `arXiv:1306.3119v1`. $\square$
