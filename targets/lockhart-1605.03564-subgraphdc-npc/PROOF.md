# NP-Completeness of `SingletonSubsetSum`, `SingletonMatrixSubsetSum`, `SubgraphDC`, and `SubsetPPT` (`arXiv:1605.03564v1`)

## Problem Statements

Primary source: Joshua Lockhart and Simone Severini, *Combinatorial Entanglement*, `arXiv:1605.03564v1` (`quant-ph`, May 2016), `main.tex`, Definitions at L1097–1114 and Appendix A at L1928–2002.

For an $m \times n$ grid $[m] \times [n]$ with standard basis vectors $e_r \in \mathbb{Z}^m$ and $e_c \in \mathbb{Z}^n$, a **singleton matrix** (the contribution matrix $A_e$ of a diagonal edge $e$ with endpoints on two distinct rows $r_1 < r_2$ and two distinct columns $c_1 < c_2$) is a matrix of the form
$$+(e_{r_1} - e_{r_2})(e_{c_1} - e_{c_2})^T \quad\text{(cross: } e = \{(r_1, c_1), (r_2, c_2)\}\text{)}$$
or
$$-(e_{r_1} - e_{r_2})(e_{c_1} - e_{c_2})^T = (e_{r_1} - e_{r_2})(e_{c_2} - e_{c_1})^T \quad\text{(lasso: } e = \{(r_1, c_2), (r_2, c_1)\}\text{)}.$$
Its **$2 \times 2$ support** is the pair of sets $(\{r_1, r_2\}, \{c_1, c_2\})$. Note that two distinct diagonal edges share the same $2 \times 2$ support iff they form a *criss-cross* (one cross and one lasso on the same rectangle).

The four open problems in Appendix A (L1928–2002) are:
1. **`SingletonSubsetSum`:** Given a finite set $S$ of singleton setups, does there exist a nonempty subset $R \subseteq S$ such that $\sum_{t \in R} t$ is complete?
2. **`SingletonMatrixSubsetSum`** (equivalent to `SingletonSubsetSum` by Lemma at L1961–1970): Given a finite set $S$ of $m \times n$ singleton matrices, does there exist a nonempty subset $R \subseteq S$ such that $\sum_{t \in R} t = M_0$ (the zero matrix)?
3. **`SubgraphDC`** (equivalent to `SingletonSubsetSum` by L1983–1989): Given a grid-labelled graph $G_l^{m,n}$, does $G_l^{m,n}$ have a nonempty subgraph $H$ satisfying the degree criterion (i.e., $H$ and its partial transpose $H^{\Gamma_A}$ have identical vertex degrees, equivalently $\sum_{e \in E(H)} A_e = M_0$)?
4. **`SubsetPPT`** (L1991–2000): Given a finite set of pure quantum states $S \subset \mathbb{C}^m \otimes \mathbb{C}^n$, does there exist a nonempty subset $R \subseteq S$ such that $\rho_R := \frac{1}{|R|} \sum_{|\psi\rangle \in R} |\psi\rangle\langle\psi|$ satisfies $\rho_R^{\Gamma_A} \ge 0$?

*(In all four problems, "subset" means nonempty subset; otherwise $R = \emptyset$ is vacuous, and $\rho_\emptyset$ is undefined.)*

---

## Main Theorem

**Theorem 1.**
1. `SingletonSubsetSum`, `SingletonMatrixSubsetSum`, and `SubgraphDC` are **$\mathsf{NP}$-complete**. Hardness already holds when restricted to square grids ($m = n$), simple graphs with **only diagonal edges**, and **no criss-cross pairs** (every $2 \times 2$ support occurs at most once in $S$).
2. `SubsetPPT` is **$\mathsf{NP}$-hard** (already for sets of normalized two-term edge states $|\psi_e\rangle = \frac{1}{\sqrt{2}}(|r_1, c_1\rangle - |r_2, c_2\rangle)$ with disjoint $2 \times 2$ supports, on which the problem is $\mathsf{NP}$-complete).

*(Remark: Under the non-diagonal restriction, `SubgraphDC` asks for a nonempty edge subset $R \subseteq E(G)$ satisfying the degree criterion. Note that a subgraph with no edges has empty edge set and is excluded; a subgraph with at least one edge contains no isolated-vertex ambiguity since isolated vertices contribute $0$ to both pre- and post-transpose degrees.)*

---

## Lemma 1 (The Telescoping Forcing Bundle)

Let $U$ be a finite set disjoint from a distinguished index $0$, and let $k \ge 2$ be an integer. Let $u_1, \dots, u_k \in U$ (not necessarily distinct), let $p_1, \dots, p_k$ be $k$ pairwise distinct row indices outside $\{0\} \cup U$, and let $q_1, \dots, q_k$ be $k$ pairwise distinct column indices outside $\{0\} \cup U$. Define the following $5k - 1$ singleton matrices (over rows $\{0\} \cup U \cup \{p_1, \dots, p_k\}$ and columns $\{0\} \cup U \cup \{q_1, \dots, q_k\}$):
$$\begin{aligned}
A_a &:= (e_{u_a} - e_{p_a})(e_{u_a} - e_{q_a})^T && (1 \le a \le k), \\
B_a &:= (e_{p_a} - e_0)(e_{u_a} - e_{q_a})^T && (1 \le a \le k), \\
C_a &:= (e_{u_a} - e_{p_a})(e_{q_a} - e_0)^T && (1 \le a \le k), \\
E_a &:= (e_{p_1} - e_{p_a})(e_{q_{a-1}} - e_{q_a})^T && (2 \le a \le k), \\
F_a &:= (e_{p_a} - e_0)(e_{q_{a-1}} - e_0)^T && (2 \le a \le k), \\
G   &:= (e_{p_1} - e_0)(e_{q_k} - e_0)^T.
\end{aligned}$$
Let $\mathcal{B}$ denote this collection of $5k - 1$ matrices, and call any cell $(r, c)$ with $r \in \{p_1, \dots, p_k\}$ or $c \in \{q_1, \dots, q_k\}$ a **private cell** of $\mathcal{B}$ (and all cells in $(\{0\} \cup U) \times (\{0\} \cup U)$ **base cells**). Then:

1. **Valid distinct singleton matrices with no criss-crosses:** Every $M \in \mathcal{B}$ is a singleton matrix (each of its two factors is a difference of two distinct basis vectors), and all $5k - 1$ matrices have **pairwise distinct $2 \times 2$ supports**.
2. **Exact forcing:** Let $x_M \in \{0, 1\}$ ($M \in \mathcal{B}$) be any binary assignment such that the matrix $T := \sum_{M \in \mathcal{B}} x_M M$ vanishes on every private cell of $\mathcal{B}$. Then all $5k - 1$ variables take a single common value $y \in \{0, 1\}$:
   $$x_M = y \qquad \text{for all } M \in \mathcal{B}.$$
3. **Exact base-grid sum:** Conversely, setting $x_M = y \in \{0, 1\}$ for all $M \in \mathcal{B}$ makes $T = \sum_{M \in \mathcal{B}} x_M M$ vanish on every private cell of $\mathcal{B}$, and satisfy
   $$T = y \sum_{a=1}^k (e_{u_a} - e_0)(e_{u_a} - e_0)^T.$$

### Proof of Lemma 1

**Part 1.** Since $0, u_a, p_1, \dots, p_k$ are distinct (except possibly repeated $u_a$'s) and $0, u_a, q_1, \dots, q_k$ are distinct, each factor is a difference of two distinct basis vectors, so every $M \in \mathcal{B}$ is a singleton matrix. Classify the $2 \times 2$ support $(\{r, r'\}, \{c, c'\})$ of each matrix by how its row pair and column pair split between $U$, $\{0\}$, and $P := \{p_1, \dots, p_k\}$ (resp. $Q := \{q_1, \dots, q_k\}$):

| Family | Count | Row-pair type | Col-pair type | Unique identifier |
| :--- | :---: | :--- | :--- | :--- |
| $A_a$ ($1 \le a \le k$) | $k$ | $U \times P$ | $U \times Q$ | $p_a$ |
| $B_a$ ($1 \le a \le k$) | $k$ | $\{0\} \times P$ | $U \times Q$ | $p_a$ |
| $C_a$ ($1 \le a \le k$) | $k$ | $U \times P$ | $\{0\} \times Q$ | $p_a$ |
| $E_a$ ($2 \le a \le k$) | $k - 1$ | $P \times P$ | $Q \times Q$ | $p_a$ |
| $F_a$ ($2 \le a \le k$) | $k - 1$ | $\{0\} \times P$ | $\{0\} \times Q$ | $p_a$ |
| $G$ | $1$ | $\{0\} \times P$ | $\{0\} \times Q$ | $p_1$ |

The five type pairs are disjoint, and within each type pair the matrices have pairwise distinct private row indices (for $F_2, \dots, F_k, G$, these are $p_2, \dots, p_k, p_1$). Thus all $5k - 1$ supports are pairwise distinct.

**Part 2.** We list every nonzero contribution to each private cell (using the convention $(e_i - e_j)(e_s - e_t)^T = +E_{i,s} - E_{i,t} - E_{j,s} + E_{j,t}$). Note that since $u_a \in U$ and $P, Q$ are disjoint from $\{0\} \cup U$, the indices below are guaranteed pairwise distinct:

- **$(p_a, u_a)$** ($1 \le a \le k$): only $A_a$ ($-1$) and $B_a$ ($+1$) contribute. Thus $-x_{A_a} + x_{B_a} = 0$, so $x_{B_a} = x_{A_a}$.
- **$(u_a, q_a)$** ($1 \le a \le k$): only $A_a$ ($-1$) and $C_a$ ($+1$) contribute. Thus $-x_{A_a} + x_{C_a} = 0$, so $x_{C_a} = x_{A_a}$.

Set $y_a := x_{A_a} = x_{B_a} = x_{C_a} \in \{0, 1\}$ for each $1 \le a \le k$.

- **$(p_a, q_a)$** ($2 \le a \le k$): only $A_a$ ($+1$), $B_a$ ($-1$), $C_a$ ($-1$), and $E_a$ ($+1$) contribute. (Check: $E_{a'}$ for $a' \ne a$ uses row pair $\{p_1, p_{a'}\}$ not containing $p_a$ since $a \ge 2$.) Thus $y_a - y_a - y_a + x_{E_a} = 0$, so $x_{E_a} = y_a$.
- **$(p_a, q_{a-1})$** ($2 \le a \le k$): only $E_a$ ($-1$) and $F_a$ ($+1$) contribute. Thus $-x_{E_a} + x_{F_a} = 0$, so $x_{F_a} = x_{E_a} = y_a$.
- **$(p_1, q_1)$**: only $A_1$ ($+1$), $B_1$ ($-1$), $C_1$ ($-1$), and $E_2$ ($+1$) contribute. (Check: $E_a$ for $a \ge 3$ uses column pair $\{q_{a-1}, q_a\}$ not containing $q_1$.) Thus $-y_1 + x_{E_2} = 0$, so $y_1 = x_{E_2} = y_2$.
- **$(p_1, q_a)$** ($2 \le a \le k - 1$): only $E_a$ ($-1$) and $E_{a+1}$ ($+1$) contribute. Thus $-x_{E_a} + x_{E_{a+1}} = 0$, so $y_a = y_{a+1}$.
- **$(p_1, q_k)$**: only $E_k$ ($-1$) and $G$ ($+1$) contribute. Thus $-x_{E_k} + x_G = 0$, so $x_G = y_k$.

Chaining these equalities gives $y_1 = y_2 = \cdots = y_k =: y$, and every $x_M$ equals $y$.

**Part 3.** We compute $\sum_{M \in \mathcal{B}} M$ algebraically. First, for each $1 \le a \le k$:
$$A_a + B_a + C_a = (e_{u_a} - e_0)(e_{u_a} - e_0)^T - (e_{p_a} - e_0)(e_{q_a} - e_0)^T.$$
*(Direct check: $\bigl((e_{u_a} - e_{p_a}) + (e_{p_a} - e_0)\bigr)\bigl((e_{u_a} - e_{q_a}) + (e_{q_a} - e_0)\bigr)^T = A_a + B_a + C_a + (e_{p_a} - e_0)(e_{q_a} - e_0)^T$.)*

Second, for each $2 \le a \le k$, writing $e_{p_1} - e_{p_a} = (e_{p_1} - e_0) - (e_{p_a} - e_0)$ and $e_{q_{a-1}} - e_{q_a} = (e_{q_{a-1}} - e_0) - (e_{q_a} - e_0)$:
$$\begin{aligned}
E_a + F_a &= \bigl[(e_{p_1} - e_0) - (e_{p_a} - e_0)\bigr]\bigl[(e_{q_{a-1}} - e_0) - (e_{q_a} - e_0)\bigr]^T + (e_{p_a} - e_0)(e_{q_{a-1}} - e_0)^T \\
&= (e_{p_1} - e_0)(e_{q_{a-1}} - e_0)^T - (e_{p_1} - e_0)(e_{q_a} - e_0)^T + (e_{p_a} - e_0)(e_{q_a} - e_0)^T.
\end{aligned}$$
Summing over $a = 2, \dots, k$ telescopes the first two terms to $(e_{p_1} - e_0)(e_{q_1} - e_0)^T - (e_{p_1} - e_0)(e_{q_k} - e_0)^T$. Adding $G = (e_{p_1} - e_0)(e_{q_k} - e_0)^T$ cancels the latter term and yields
$$\sum_{a=2}^k (E_a + F_a) + G = \sum_{a=1}^k (e_{p_a} - e_0)(e_{q_a} - e_0)^T.$$
Adding $\sum_{a=1}^k (A_a + B_a + C_a)$ cancels all $(e_{p_a} - e_0)(e_{q_a} - e_0)^T$ terms and gives
$$\sum_{M \in \mathcal{B}} M = \sum_{a=1}^k (e_{u_a} - e_0)(e_{u_a} - e_0)^T.$$
Since this matrix is supported entirely on the base cells $(\{0\} \cup U)^2$, multiplying by $y \in \{0, 1\}$ proves Part 3. $\square$

---

## Proof of Theorem 1

### Part 1: Membership in $\mathsf{NP}$

For `SingletonMatrixSubsetSum` (and equivalently `SingletonSubsetSum` and `SubgraphDC`), a certificate is a nonempty subset $R \subseteq S$ (resp. nonempty edge subset $E(H) \subseteq E(G)$). Checking $R \ne \emptyset$ and $\sum_{M \in R} M = M_0$ takes $O(|S| \cdot mn)$ time. (For `SubgraphDC` on a general grid-labelled graph $G_l^{m,n}$, non-diagonal edges contribute $0$ to the contribution matrix, so the degree criterion holds iff $\sum_{e \in E(H) \cap D} A_e = M_0$, checkable in polynomial time.)

### Part 2: $\mathsf{NP}$-hardness via Reduction from `X3C`

Let $(U, \mathcal{T})$ be an instance of **Exact Cover by 3-Sets (`X3C`)** (Garey–Johnson, SP2): $U = \{1, \dots, 3q\}$ and $\mathcal{T} = \{T_1, \dots, T_t\}$ is a family of distinct $3$-element subsets of $U$. Without loss of generality assume $q \ge 1$ and $t \ge 1$ (if $q = 0$ the instance is trivially YES; if $t = 0$ it is trivially NO). We ask whether there exists $\mathcal{R} \subseteq \mathcal{T}$ whose members are pairwise disjoint and cover $U$ (necessarily $|\mathcal{R}| = q$).

Construct a square grid of dimension $m = n = (3q + 1) + 3t + 3q = 6q + 3t + 1$ with rows and columns both indexed by
$$\{0\} \cup U \cup \bigsqcup_{j=1}^t P_j \cup P_0 \qquad (\text{rows}), \qquad \{0\} \cup U \cup \bigsqcup_{j=1}^t Q_j \cup Q_0 \qquad (\text{columns}),$$
where $|P_j| = |Q_j| = 3$ for each $1 \le j \le t$, and $|P_0| = |Q_0| = 3q$, with all private index sets pairwise disjoint and disjoint from $\{0\} \cup U$.

Define $t + 1$ bundles of singleton matrices:
- For each triple $T_j = \{u_{j,1}, u_{j,2}, u_{j,3}\} \in \mathcal{T}$ ($1 \le j \le t$), let $\mathcal{B}_j$ be the bundle of $5 \cdot 3 - 1 = 14$ singleton matrices given by Lemma 1 with $k = 3$, elements $(u_{j,1}, u_{j,2}, u_{j,3})$, and private sets $(P_j, Q_j)$.
- For the master trigger, let $\mathcal{B}_0^{\mathrm{pos}}$ be the bundle of $5 \cdot 3q - 1 = 15q - 1$ singleton matrices given by Lemma 1 with $k = 3q$, elements $(1, 2, \dots, 3q)$, and private sets $(P_0, Q_0)$, and define the negated bundle
  $$\mathcal{B}_0 := \{-M : M \in \mathcal{B}_0^{\mathrm{pos}}\}.$$
  Since negating a singleton matrix simply swaps cross and lasso on the same $2 \times 2$ support, every element of $\mathcal{B}_0$ is a valid singleton matrix with the same $2 \times 2$ support as in $\mathcal{B}_0^{\mathrm{pos}}$.

Let
$$S := \mathcal{B}_0 \cup \bigcup_{j=1}^t \mathcal{B}_j.$$

**Size and distinctness.** We have $|S| = (15q - 1) + 14t$ and $m = n = 6q + 3t + 1$, clearly computable in polynomial time. Every matrix in $\mathcal{B}_j$ ($0 \le j \le t$) has at least one row index in $P_j$ and at least one column index in $Q_j$, and uses no index from any $P_{j'}$ or $Q_{j'}$ with $j' \ne j$. Together with Lemma 1(1), all $|S|$ matrices in $S$ have **pairwise distinct $2 \times 2$ supports** (no duplicates, no criss-crosses).

**Correctness.** We claim $(U, \mathcal{T})$ is a YES-instance of `X3C` iff there exists a nonempty subset $R \subseteq S$ such that $\sum_{M \in R} M = M_0$.

- **($\Rightarrow$)** Suppose $\mathcal{R} \subseteq \mathcal{T}$ is an exact $3$-cover of $U$ (so $|\mathcal{R}| = q$ and every $u \in U$ lies in a unique $T_j \in \mathcal{R}$). Set
  $$R := \mathcal{B}_0 \cup \bigcup_{T_j \in \mathcal{R}} \mathcal{B}_j.$$
  Clearly $R \subseteq S$ is nonempty (since $\mathcal{B}_0 \ne \emptyset$). By Lemma 1(3) (and linearity for the negated bundle $\mathcal{B}_0$),
  $$\sum_{M \in R} M = -\sum_{u \in U} (e_u - e_0)(e_u - e_0)^T + \sum_{T_j \in \mathcal{R}} \sum_{u \in T_j} (e_u - e_0)(e_u - e_0)^T = \sum_{u \in U} \bigl(\underbrace{|\{T_j \in \mathcal{R} : u \in T_j\}|}_{=\, 1} - 1\bigr)(e_u - e_0)(e_u - e_0)^T = M_0.$$

- **($\Leftarrow$)** Conversely, suppose $R \subseteq S$ is a nonempty subset with $\sum_{M \in R} M = M_0$. Write $x_M := \mathbf{1}[M \in R] \in \{0, 1\}$. For each $j \in \{0, 1, \dots, t\}$, the private cells of $\mathcal{B}_j$ (those touching $P_j$ or $Q_j$) receive zero contribution from every bundle $\mathcal{B}_{j'}$ with $j' \ne j$. Hence $\sum_{M \in \mathcal{B}_j} x_M M$ vanishes on all private cells of $\mathcal{B}_j$. By Lemma 1(2) (applied directly to $\mathcal{B}_j$ for $j \ge 1$, and to the negated equations of $\mathcal{B}_0^{\mathrm{pos}}$ for $j = 0$, since $-x_a + x_b = 0 \iff x_a - x_b = 0$), there exist $z \in \{0, 1\}$ and $y_1, \dots, y_t \in \{0, 1\}$ such that $x_M = z$ for all $M \in \mathcal{B}_0$ and $x_M = y_j$ for all $M \in \mathcal{B}_j$ ($1 \le j \le t$).

  By Lemma 1(3), the equation $\sum_{M \in R} M = M_0$ becomes
  $$\sum_{j=1}^t y_j \sum_{u \in T_j} (e_u - e_0)(e_u - e_0)^T - z \sum_{u \in U} (e_u - e_0)(e_u - e_0)^T = M_0.$$
  Evaluating the $(u, u)$ entry for each $u \in U$ gives (since $(e_{u'} - e_0)(e_{u'} - e_0)^T$ has entry $\delta_{u, u'}$ at $(u, u)$):
  $$\sum_{j : u \in T_j} y_j = z \qquad \text{for all } u \in U.$$
  If $z = 0$, then since $y_j \ge 0$ and every $T_j$ is nonempty, we get $y_j = 0$ for all $1 \le j \le t$, contradicting $R \ne \emptyset$. Therefore $z = 1$, and $\sum_{j : u \in T_j} y_j = 1$ for every $u \in U$. Thus $\mathcal{R} := \{T_j : y_j = 1\}$ is an exact $3$-cover of $U$.

Since `SingletonSubsetSum`, `SingletonMatrixSubsetSum`, and `SubgraphDC` are mutually polynomial-time equivalent (and the reduction outputs a simple graph $G$ whose edges correspond bijectively to the distinct singleton matrices of $S$, with no horizontal/vertical edges and no criss-crosses), all three are $\mathsf{NP}$-complete.

### Part 3: `SubsetPPT` is $\mathsf{NP}$-hard

Given the simple grid-labelled graph $G = ([m] \times [n], E)$ produced by Part 2 (all edges diagonal), associate to each diagonal edge $e = \{(r_1, c_1), (r_2, c_2)\} \in E$ the normalized pure bipartite state
$$|\psi_e\rangle := \frac{1}{\sqrt{2}}\bigl(|r_1, c_1\rangle - |r_2, c_2\rangle\bigr) \in \mathbb{C}^m \otimes \mathbb{C}^n,$$
and let $S_{\mathrm{PPT}} := \{|\psi_e\rangle : e \in E\}$. (Note that $|S_{\mathrm{PPT}}| = |E| = |S|$ and each state has only two nonzero rational-scaled amplitudes.)

For any nonempty subset $R \subseteq E$, the density matrix $\rho_R = \frac{1}{|R|} \sum_{e \in R} |\psi_e\rangle\langle\psi_e|$ equals $\frac{1}{2|R|} L(H_R)$, where $L(H_R)$ is the combinatorial Laplacian of the subgraph $H_R = ([m] \times [n], R)$. We verify directly (Hildebrand–Mancini–Severini, `arXiv:cs/0607036`, Theorem 1) that $\rho_R^{\Gamma_A} \ge 0$ iff $\sum_{e \in R} A_e = M_0$:
- **($\Rightarrow$)** Let $|\mathbf{1}\rangle := \sum_{r=1}^m \sum_{c=1}^n |r, c\rangle = |\mathbf{1}_m\rangle \otimes |\mathbf{1}_n\rangle$. Since $L(H_R) |\mathbf{1}\rangle = 0$ and the partial transpose satisfies $\langle \alpha \otimes \beta | X^{\Gamma_A} | \alpha \otimes \beta \rangle = \langle \bar{\alpha} \otimes \beta | X | \bar{\alpha} \otimes \beta \rangle$ for real vectors, we have $\langle \mathbf{1} | \rho_R^{\Gamma_A} | \mathbf{1} \rangle = \langle \mathbf{1} | \rho_R | \mathbf{1} \rangle = 0$. Since $\rho_R^{\Gamma_A}$ is positive semidefinite, this forces $\rho_R^{\Gamma_A} |\mathbf{1}\rangle = 0$, i.e., every row sum of $\bigl(L(H_R)\bigr)^{\Gamma_A}$ is $0$. For each edge $e = \{(r_1, c_1), (r_2, c_2)\}$ (where $r_1 \ne r_2, c_1 \ne c_2$), the contribution of $2|\psi_e\rangle\langle\psi_e|$ to $\bigl(L(H_R)\bigr)^{\Gamma_A}$ is
  $$|r_1,c_1\rangle\langle r_1,c_1| + |r_2,c_2\rangle\langle r_2,c_2| - |r_2,c_1\rangle\langle r_1,c_2| - |r_1,c_2\rangle\langle r_2,c_1|,$$
  whose row-sum vector at $(p, q)$ is precisely $[A_e]_{p, q}$ (namely $+1$ at $(r_1, c_1), (r_2, c_2)$, $-1$ at $(r_1, c_2), (r_2, c_1)$, and $0$ elsewhere). Summing over $e \in R$ gives $\bigl(\bigl(L(H_R)\bigr)^{\Gamma_A} |\mathbf{1}\rangle\bigr)_{(p,q)} = \sum_{e \in R} [A_e]_{p, q}$, so $\rho_R^{\Gamma_A} |\mathbf{1}\rangle = 0 \iff \sum_{e \in R} A_e = M_0$.
- **($\Leftarrow$)** Conversely, suppose $\sum_{e \in R} A_e = M_0$. The matrix $L_R^{\Gamma_A} := \bigl(L(H_R)\bigr)^{\Gamma_A}$ is real symmetric. Since $H_R$ contains no criss-crosses, no off-diagonal entry $|r_2, c_1\rangle\langle r_1, c_2|$ cancels with any other edge, and every off-diagonal entry is in $\{0, -1\}$ (in fact, even with criss-crosses, triangle inequality applies: the sum of absolute values of off-diagonal entries in row $(p, q)$ is at most the count of incident post-transpose edges $\deg_{H_R^{\Gamma_A}}(p, q)$). Since $\sum_{e \in R} [A_e]_{p,q} = 0$, the diagonal entry satisfies $[L_R^{\Gamma_A}]_{(p,q),(p,q)} = \deg_{H_R}(p, q) = \deg_{H_R^{\Gamma_A}}(p, q) \ge \sum_{(p',q') \ne (p,q)} |[L_R^{\Gamma_A}]_{(p,q),(p',q')}|$. By Gershgorin's circle theorem, every eigenvalue of $L_R^{\Gamma_A}$ is nonnegative, so $\rho_R^{\Gamma_A} = \frac{1}{2|R|} L_R^{\Gamma_A} \ge 0$.

Thus $R \subseteq E$ satisfies $\rho_R^{\Gamma_A} \ge 0$ iff $R$ is a YES-witness for `SubgraphDC`, proving `SubsetPPT` is $\mathsf{NP}$-hard. (On rational pure edge-state instances, exact positive semidefiniteness of $\rho_R^{\Gamma_A}$ is decidable in polynomial time via Gaussian elimination / symmetric $LDL^T$ factorization, so this restricted version is $\mathsf{NP}$-complete.) $\square$

---

## Exact Verification

`verify.py` (pure Python stdlib, exact integer arithmetic — zero floats) verifies:
1. Lemma 1 exhaustively on $k = 2, 3$ (both signs, including repeated $u_a$): pairwise distinct $2 \times 2$ supports (zero duplicates / criss-crosses), all $2^{5k-1}$ binary subsets (confirming **exactly 2** subsets vanish on all private cells: $\emptyset$ and the full bundle!), exact base-grid sum identity, plus pairwise-forcing chain check on $k = 4, 6$;
2. Full end-to-end `X3C` reduction on 25 test instances (both YES and NO, including $q = 1, 2, 3$, overlapping triples, multiple covers, and near-miss NO instances with exact-but-overlapping triples): compares brute-force `X3C` truth against brute-force zero-sum subset search (using private-cell elimination + all $2^{t+1} - 1$ bundle subsets), checks zero duplicate/criss-cross supports, checks exact match of $\bigl(L(H_R)\bigr)^{\Gamma_A}$ row sums with $\sum A_e$, and checks diagonal dominance on YES witnesses (exact Gershgorin certificate $\rho_R^{\Gamma_A} \ge 0$) and negative Rayleigh quotient $\langle v | \rho_R^{\Gamma_A} | v \rangle < 0$ on sample NO subsets;

printing `PASS`.
