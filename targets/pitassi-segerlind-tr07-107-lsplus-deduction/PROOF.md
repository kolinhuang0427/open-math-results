# Disproof of the Rank-Efficient Deduction Theorem and the Tree-Size/Rank Trade-Off for Arbitrary $\mathrm{LS}_+$ Derivations

**Target:** Pitassi and Segerlind, *"Exponential lower bounds and integrality gaps for tree-like Lovász–Schrijver procedures"*, ECCC TR07-107 (October 25, 2007), §3.5 (pp. 14–15) and §7 (p. 32); journal version *SIAM J. Comput.* 41(1):128–159 (2012), `DOI:10.1137/100816833`.

We construct an explicit family of CNF inequality systems $I_{n,m}$ on $N = n + m$ Boolean variables (with all coefficients in $\{-1, 0, 1\}$) and a single linear inequality $C(Y) \ge 0$ (also a CNF clause) that gives exact $\mathrm{LS}_+$ analogues of Theorems 3.13 and 3.14 of TR07-107. This simultaneously resolves in the negative:
1. whether there is a rank-efficient deduction theorem for $\mathrm{LS}_+$ (§3.5, p. 15; §7, p. 32),
2. whether the tree-size/rank trade-off holds for arbitrary $\mathrm{LS}_+$ derivations (§3.5, p. 14; §7, p. 32), and
3. whether the tree-size/rank trade-off holds for $\mathrm{LS}_+$ eliminations of points (§3.5, p. 15).

*(No claim is made regarding the other open problems of §7: DAG-like $\mathrm{LS}_+$ lower bounds, asymptotic tightness of Theorem 3.10 for $\mathrm{LS}_+$ refutations, or tree-size integrality gaps for set cover / max-cut.)*

---

## 1. Conventions and Definitions (Matching TR07-107 §2.2)

For a system $I$ of linear inequalities on variables $Z_1, \dots, Z_N$ containing $0 \le Z_k \le 1$ for all $k \in [N]$:
- Write each inequality in the nonnegative form $g(Z) \ge 0$ (i.e., $a^T Z - b \ge 0$ for $a^T Z \ge b$; note that TR07-107 Definition 2.9 has the harmless sign typo $b_i - a_i^T X$ instead of $a_i^T X - b_i$, while the intended meaning is that every hypothesis $g_i(Z) \ge 0$ multiplied by $Z_j$ or $1 - Z_j$ is nonnegative).
- An **$N_0$-cut** deriving $h(Z) \ge 0$ from $\{g_i(Z) \ge 0\}_{i=1}^s$ is a formal **non-commutative** polynomial identity
  $$h(Z) = \sum_{i=1}^s \sum_{j=1}^N \alpha_{i,j} g_i(Z) Z_j + \sum_{i=1}^s \sum_{j=1}^N \beta_{i,j} g_i(Z) (1 - Z_j) + \sum_{j=1}^N \lambda_j (Z_j^2 - Z_j)$$
  with $\alpha_{i,j}, \beta_{i,j} \in \mathbb{R}_{\ge 0}$ and $\lambda_j \in \mathbb{R}$, holding when $Z_a Z_b$ and $Z_b Z_a$ are treated as distinct for $a \neq b$. Every $N_0$-cut is also a valid $N$-cut and $N_+$-cut.
- A derivation is **tree-like** if each derived (non-initial) inequality is used as a hypothesis at most once. The **size** is the number of nodes in the derivation DAG/tree and the **rank** is its depth (Definition 2.11).
- The **homogenized cone** is $K_I = \{z = (z_0, z_1, \dots, z_N) \in \mathbb{R}^{N+1} : z_0 \ge 0, \ a_i^T z - b_i z_0 \ge 0 \ \forall i\}$.
- An **$\mathrm{LS}_+$ protection matrix** for $z \in \mathbb{R}^{N+1}$ with respect to a cone $K \subseteq \mathbb{R}^{N+1}$ (Definition 2.15) is a symmetric positive semidefinite matrix $M \in \mathbb{R}^{(N+1)\times(N+1)}$ such that:
  1. $M e_0 = \mathrm{diag}(M) = M^T e_0 = z$;
  2. $M e_k \in K$ and $M(e_0 - e_k) \in K$ for all $k = 0, 1, \dots, N$;
  3. if $z_k = 0$ then $M e_k = 0$, and if $z_k = z_0$ then $M e_k = z$.
- Inductively, $N_+^0(K) = K$ and $N_+^{r+1}(K) = N_+(N_+^r(K))$, where $N_+(K)$ is the set of $z \in \mathbb{R}^{N+1}$ admitting an $\mathrm{LS}_+$ protection matrix with respect to $K$.
- By Theorem 2.18 and Corollary 2.19 of TR07-107 (Lovász–Schrijver [23]), if $I$ contains $0 \le Z_k \le 1$ for all $k \in [N]$, then:
  - an inequality $h(Z) \ge 0$ has an $\mathrm{LS}_+$ derivation from $I$ of rank $\le r$ if and only if $h(z) \ge 0$ for all $(1, z) \in N_+^r(K_I)$;
  - a point $p \in [0, 1]^N$ has an $\mathrm{LS}_+$ elimination from $I$ of rank $\le r$ if and only if $(1, p) \notin N_+^r(K_I)$.

*(We note that $N_+^s(K)$ is a convex cone for every $s \ge 0$, and every integral vector $v = (1, z)$ with $z \in \{0, 1\}^N$ and $v \in K$ belongs to $N_+^s(K)$ for all $s \ge 0$, witnessed inductively by the symmetric PSD rank-1 matrix $M = v v^T$, which satisfies $M e_0 = \mathrm{diag}(M) = v$, $M e_k = v_k v \in \{0, v\} \subseteq K$, and $M(e_0 - e_k) = (1 - v_k) v \in \{0, v\} \subseteq K$. Hence any convex combination of integral vectors in $K$ belongs to $N_+^s(K)$ for all $s \ge 0$.)*

---

## 2. The System $I_{n,m}$ and Main Theorem

For integers $n \ge 3$ and $m \ge 1$, introduce $N = n + m$ variables $X_1, \dots, X_n, Y_1, \dots, Y_m$, and define the inequality system $I_{n,m}$ (encoding the CNF formula $\bigl(\bigvee_{i=1}^n X_i\bigr) \wedge \bigwedge_{i=1}^n \bigl(\neg X_i \vee \bigvee_{j=1}^m \neg Y_j\bigr)$):
$$\begin{aligned}
g_{\mathrm{or}} &:= \sum_{i=1}^n X_i - 1 \ge 0, \\
g_i &:= m - X_i - \sum_{j=1}^m Y_j \ge 0 \qquad (i \in [n]), \\
X_i &\ge 0, \quad 1 - X_i \ge 0 \qquad\qquad\;\, (i \in [n]), \\
Y_j &\ge 0, \quad 1 - Y_j \ge 0 \qquad\qquad\;\, (j \in [m]).
\end{aligned}$$
Let the target inequality (encoding $\bigvee_{j=1}^m \neg Y_j$, i.e. $\sum_{j=1}^m Y_j \le m - 1$) be
$$C := m - 1 - \sum_{j=1}^m Y_j \ge 0.$$
Define the rational denominator $D_{n,m} := m n (n - 1) + 1$ and the point $p_{n,m} \in \mathbb{Q}^{n+m}$ by
$$x_{n,m} := \frac{2m(n-1)}{D_{n,m}}, \qquad y_{n,m} := \frac{(m-1)n(n-1) + 1}{D_{n,m}} = 1 - \frac{n(n-1)}{D_{n,m}},$$
with $X_i = x_{n,m}$ for all $i \in [n]$ and $Y_j = y_{n,m}$ for all $j \in [m]$. Notice that
$$\sum_{j=1}^m y_{n,m} = m y_{n,m} = \frac{m(m-1)n(n-1) + m}{mn(n-1)+1} = (m - 1) + \frac{1}{D_{n,m}} > m - 1,$$
so $C(p_{n,m}) = -1 / D_{n,m} < 0$.

**Theorem.** For all integers $r \ge 0$, $m \ge r + 1$, and $n \ge r + 3$:
1. **($\mathrm{LS}_+$-rank lower bound)** $(1, p_{n,m}) \in N_+^r(K_{I_{n,m}})$. Consequently, both deriving $C \ge 0$ from $I_{n,m}$ in $\mathrm{LS}_+$ and eliminating $p_{n,m}$ from $I_{n,m}$ in $\mathrm{LS}_+$ require rank at least $r + 1$.
2. **(Rank-1 $\mathrm{LS}_0$ deduction refutation)** For every real $\epsilon > 0$, the system $I_{n,m} \cup \{\sum_{j=1}^m Y_j - (m - 1) - \epsilon \ge 0\}$ admits a rank-1 $\mathrm{LS}_0$ (hence rank-1 $\mathrm{LS}_+$) refutation.
3. **(Polynomial tree-like $\mathrm{LS}_0$ derivation)** There is a tree-like $\mathrm{LS}_0$ (hence tree-like $\mathrm{LS}_+$) derivation of $C \ge 0$ from $I_{n,m}$ of rank $n + 1$, containing $n + 1$ $N_0$-cut nodes, $2(m + 1) + \frac{1}{2}n(n + 3)$ total lifted-axiom terms, and derived-inequality integer coefficients bounded in absolute value by $\max(1, m - 1)$ (square multipliers $\lambda_k = 2$). In particular, this derivation eliminates $p_{n,m}$ in polynomial tree-size (and polynomial bit-size).

**Corollary (Specializing to $n = m + 2$, $r = m - 1$).** For every integer $m \ge 1$, the system $I_{m+2, m}$ has $N = 2m + 2$ variables and $5m + 7 = \frac{5}{2}N + 2$ inequalities (all coefficients in $\{-1, 0, 1\}$, right-hand sides in $\{0, 1, m\}$), and satisfies:
- every $\mathrm{LS}_+$ derivation of $\sum_{j=1}^m Y_j \le m - 1$ from $I_{m+2, m}$ requires rank $\ge m = N/2 - 1 = \Omega(N)$;
- for every $\epsilon > 0$, $I_{m+2, m} \cup \{\sum_{j=1}^m Y_j \ge m - 1 + \epsilon\}$ has a rank-1 $\mathrm{LS}_0$ (and $\mathrm{LS}_+$) refutation;
- there is a tree-like $\mathrm{LS}_0$ (and $\mathrm{LS}_+$) derivation of $\sum_{j=1}^m Y_j \le m - 1$ from $I_{m+2, m}$ with $m + 3$ $N_0$-cut nodes, $O(N^2)$ total lifted-axiom terms, and bit-size $O(N^2 \log N)$;
- the explicit point $p_{m+2, m} \in [0, 1]^N$ requires $\mathrm{LS}_+$-rank $\ge m = \Omega(N)$ to eliminate from $I_{m+2, m}$, yet is eliminated by the above polynomial tree-size $\mathrm{LS}_0$ (and $\mathrm{LS}_+$) derivation.

---

## 3. Proof of Part 1 ($\mathrm{LS}_+$-Rank Lower Bound)

We prove a slightly more general inductive statement to handle pinned coordinates cleanly. Fix ambient integers $n_0 \ge 3$ and $m_0 \ge 1$, and write $K = K_{I_{n_0, m_0}} \subseteq \mathbb{R}^{1 + n_0 + m_0}$.

**Claim.** Let $r \ge 0$, let $S_X \subseteq [n_0]$ with $n := |S_X| \ge r + 3$, and let $S_Y \subseteq [m_0]$ with $m := |S_Y| \ge r + 1$. Set $T_X := [n_0] \setminus S_X$ and $T_Y := [m_0] \setminus S_Y$. Define $z = z(S_X, S_Y) \in \mathbb{R}^{1 + n_0 + m_0}$ by
$$z_0 = 1, \qquad z_{X_i} = \begin{cases} x_{n,m} & i \in S_X, \\ 0 & i \in T_X, \end{cases} \qquad z_{Y_j} = \begin{cases} y_{n,m} & j \in S_Y, \\ 1 & j \in T_Y. \end{cases}$$
Then $z \in N_+^r(K)$.

*(Taking $S_X = [n_0]$, $S_Y = [m_0]$ gives $(1, p_{n_0, m_0}) \in N_+^r(K_{I_{n_0, m_0}})$.)*

### Proof by induction on $r$

**Base case ($r = 0$).** Here $n \ge 3$ and $m \ge 1$. Write $D = D_{n,m} = mn(n-1)+1 > 0$. We verify $z \in K$:
- $z_0 = 1 \ge 0$, and $z_{X_i} = 0 \in [0,1]$ ($i \in T_X$), $z_{Y_j} = 1 \in [0,1]$ ($j \in T_Y$).
- For $i \in S_X$: $0 < x_{n,m} = \frac{2m(n-1)}{D} < 1$ because $D - 2m(n-1) = m(n-1)(n-2) + 1 > 0$ (as $n \ge 3, m \ge 1$).
- For $j \in S_Y$: $0 < y_{n,m} = \frac{(m-1)n(n-1)+1}{D} < 1$ because $m \ge 1$ and $n(n-1) \ge 6 > 1$.
- $\sum_{i=1}^{n_0} z_{X_i} = n x_{n,m} = \frac{2mn(n-1)}{mn(n-1)+1} > 1 = z_0$ (as $mn(n-1) \ge 6 > 1$).
- Note that $\sum_{j=1}^{m_0} z_{Y_j} = |T_Y| + m y_{n,m} = (m_0 - m) + (m - 1) + \frac{1}{D} = m_0 - 1 + \frac{1}{D}$.
  - For $i \in T_X$: $z_{X_i} + \sum_{j=1}^{m_0} z_{Y_j} = m_0 - 1 + \frac{1}{D} < m_0$ (as $D > 1$).
  - For $i \in S_X$:
    $$z_{X_i} + \sum_{j=1}^{m_0} z_{Y_j} = m_0 - 1 + \frac{2m(n-1) + 1}{D} = m_0 - \frac{m(n-1)(n-2)}{D} < m_0,$$
    since $m(n-1)(n-2) \ge 2 > 0$.

Thus $z \in K = N_+^0(K)$.

**Inductive step ($r \ge 1$).** Assume the claim holds for $r - 1$. Here $n \ge r + 3 \ge 4$ and $m \ge r + 1 \ge 2$. Write $D = D_{n,m} = mn(n-1)+1$, $x = x_{n,m}$, $y = y_{n,m}$, and define the three additional rational parameters:
$$u := \frac{2m}{D}, \qquad v := 2y - 1 = \frac{(m-2)n(n-1) + 1}{D}, \qquad w := \frac{m-1}{m} x = \frac{2(m-1)(n-1)}{D}.$$
Define the symmetric matrix $M \in \mathbb{R}^{(1 + n_0 + m_0) \times (1 + n_0 + m_0)}$ as follows:
- $M_{0,0} = 1$, and $M_{0, k} = M_{k, 0} = M_{k, k} = z_k$ for all coordinates $k \in \{X_i, Y_j\}$;
- for $i \in T_X$, the entire row and column $X_i$ are $0$ (consistent with $z_{X_i} = 0$);
- for $j \in T_Y$, the entire row and column $Y_j$ equal row and column $0$, i.e. $M_{Y_j, k} = M_{k, Y_j} = z_k$ (consistent with $z_{Y_j} = 1$);
- for distinct $i, i' \in S_X$: $M_{X_i, X_{i'}} = u$;
- for distinct $j, j' \in S_Y$: $M_{Y_j, Y_{j'}} = v$;
- for $i \in S_X$ and $j \in S_Y$: $M_{X_i, Y_j} = M_{Y_j, X_i} = w$.

Clearly $M$ is symmetric and satisfies Definition 2.15(1) ($M e_0 = \mathrm{diag}(M) = M^T e_0 = z$) and Definition 2.15(3) (since $z_k = 0$ iff $k \in T_X$, where $M e_k = 0$, and $z_k = 1$ iff $k \in T_Y$, where $M e_k = z$; and $x, y \in (0, 1)$).

**Verification that $M \succeq 0$.** Let $\Pi_X$ be the orthogonal projection onto $\{a \in \mathbb{R}^{1+n_0+m_0} : \mathrm{supp}(a) \subseteq S_X, \ \sum_{i \in S_X} a_{X_i} = 0\}$ (so $(\Pi_X)_{X_i, X_{i'}} = \delta_{i,i'} - \frac{1}{n}$ for $i, i' \in S_X$, and $0$ elsewhere), and let $\Pi_Y$ be the analogous orthogonal projection on $S_Y$ (so $(\Pi_Y)_{Y_j, Y_{j'}} = \delta_{j,j'} - \frac{1}{m}$ for $j, j' \in S_Y$, and $0$ elsewhere). Let $q \in \mathbb{R}^{1+n_0+m_0}$ be given by $q_{X_i} = 2m$ ($i \in S_X$), $q_{Y_j} = -n$ ($j \in S_Y$), and $0$ on entry $0$ and on $T_X \cup T_Y$. Set
$$\alpha_X := \frac{2m(n-2)}{D}, \qquad \alpha_Y := \frac{n(n-1)}{D}, \qquad \beta := \frac{n-1}{nm D^2}.$$
Since $n \ge 4$ and $m \ge 2$, all three coefficients are strictly positive ($\alpha_X > 0$, $\alpha_Y > 0$, $\beta > 0$). We claim the exact identity
$$M = z z^T + \alpha_X \Pi_X + \alpha_Y \Pi_Y + \beta q q^T.$$
Checking every block:
- **Rows/columns $0$ and $T_X \cup T_Y$:** $\Pi_X, \Pi_Y, q$ vanish on $\{0\} \cup T_X \cup T_Y$, and $(z z^T)_{a, b} = z_a z_b$ equals $z_b$ when $a \in \{0\} \cup T_Y$ and $0$ when $a \in T_X$, matching $M_{a,b}$ identically.
- **Diagonal of $S_X$:**
  $$x^2 + \alpha_X\left(1 - \frac{1}{n}\right) + \beta (2m)^2 = \frac{4m^2(n-1)^2 + \frac{2m(n-2)(n-1)}{n} D + \frac{4m(n-1)}{n}}{D^2}.$$
  Since $D = mn(n-1) + 1$, the last two numerator terms combine as $\frac{2m(n-1)}{n}\bigl((n-2)(mn(n-1)+1) + 2\bigr) = \frac{2m(n-1)}{n}\bigl(m n (n-1)(n-2) + n\bigr) = 2m(n-1)\bigl(m(n-1)(n-2) + 1\bigr)$. Adding $4m^2(n-1)^2 = 2m(n-1) \cdot 2m(n-1)$ gives $2m(n-1)\bigl(mn(n-1) + 1\bigr) = 2m(n-1) D$, so the entry equals $\frac{2m(n-1)}{D} = x = M_{X_i, X_i}$.
- **Off-diagonal of $S_X$ ($i \neq i'$):**
  The difference from the diagonal entry is $\alpha_X = \frac{2m(n-2)}{D}$, so the entry equals $x - \alpha_X = \frac{2m(n-1) - 2m(n-2)}{D} = \frac{2m}{D} = u = M_{X_i, X_{i'}}$.
- **Diagonal of $S_Y$:**
  Since $y = 1 - \frac{n(n-1)}{D}$, write $d := \frac{n(n-1)}{D} = \alpha_Y$. Then:
  $$y^2 + \alpha_Y\left(1 - \frac{1}{m}\right) + \beta n^2 = (1 - d)^2 + d - \frac{d}{m} + \frac{n(n-1)}{m D^2} = 1 - d + d^2 - \frac{d(D - 1)}{m D}.$$
  Since $D - 1 = mn(n-1) = m d D$, we have $\frac{d(D - 1)}{m D} = d^2$, so the last two terms cancel identically, leaving $1 - d = y = M_{Y_j, Y_j}$.
- **Off-diagonal of $S_Y$ ($j \neq j'$):**
  The difference from the diagonal entry is $\alpha_Y = d = 1 - y$, so the entry equals $y - (1 - y) = 2y - 1 = v = M_{Y_j, Y_{j'}}$.
- **Cross block $S_X \times S_Y$:**
  $$x y + \beta (2m)(-n) = \frac{2m(n-1)}{D}\left(1 - \frac{n(n-1)}{D}\right) - \frac{2(n-1)}{D^2} = \frac{2m(n-1)}{D} - \frac{2(n-1)\bigl(mn(n-1) + 1\bigr)}{D^2} = \frac{2(m-1)(n-1)}{D} = w = M_{X_i, Y_j}.$$

Since $z z^T$, $\Pi_X$, $\Pi_Y$, and $q q^T$ are all positive semidefinite and $\alpha_X, \alpha_Y, \beta > 0$, $M$ is positive semidefinite.

**Verification of Definition 2.15(2) with respect to $N_+^{r-1}(K)$.** We must show $M e_k \in N_+^{r-1}(K)$ and $M(e_0 - e_k) \in N_+^{r-1}(K)$ for every $k \in \{0\} \cup [n_0] \cup [m_0]$. (Since $N_+^{r-1}(K) \subseteq K$, this also guarantees membership in $K$.)
- For $k = 0$: $M(e_0 - e_0) = 0 \in N_+^{r-1}(K)$, and once Case 1 below establishes $M e_{X_{i^*}}, M(e_0 - e_{X_{i^*}}) \in N_+^{r-1}(K)$ for some $i^* \in S_X$ (note $n \ge 4$, so $S_X \neq \emptyset$), convexity of the cone $N_+^{r-1}(K)$ yields $M e_0 = M e_{X_{i^*}} + M(e_0 - e_{X_{i^*}}) \in N_+^{r-1}(K)$.
- For $k = X_i$ with $i \in T_X$: $M e_{X_i} = 0$ and $M(e_0 - e_{X_i}) = z$, handled by $k = 0$.
- For $k = Y_j$ with $j \in T_Y$: $M e_{Y_j} = z$ and $M(e_0 - e_{Y_j}) = 0$, handled by $k = 0$.
- **Case 1: $k = X_{i^*}$ with $i^* \in S_X$.**
  - *Vector $M e_{X_{i^*}}$:* Its $0$-entry is $x > 0$. Set $v^{(1)} := \frac{1}{x} M e_{X_{i^*}}$. Its entries are: $v^{(1)}_0 = 1$; $v^{(1)}_{X_{i^*}} = 1$; $v^{(1)}_{X_i} = 0$ ($i \in T_X$); $v^{(1)}_{X_i} = \frac{u}{x} = \frac{1}{n-1}$ ($i \in S_X \setminus \{i^*\}$); $v^{(1)}_{Y_j} = 1$ ($j \in T_Y$); $v^{(1)}_{Y_j} = \frac{w}{x} = \frac{m-1}{m}$ ($j \in S_Y$).
    We express $v^{(1)}$ explicitly as a convex combination of $\{0, 1\}$-vectors in $K$: for each $j_0 \in S_Y$, let $a^{(j_0)}$ set $X_i = 1$ for all $i \in S_X$, $X_i = 0$ for $i \in T_X$, $Y_j = 1$ for $j \in T_Y \cup (S_Y \setminus \{j_0\})$, and $Y_{j_0} = 0$; let $b^{(j_0)}$ be the same except $X_i = 0$ for all $i \in S_X \setminus \{i^*\}$ (keeping $X_{i^*} = 1$). Each $a^{(j_0)}, b^{(j_0)}$ is a $\{0, 1\}$-vector with $\sum X_i \ge X_{i^*} = 1$ and $\sum Y_j = m_0 - 1$ (so $X_i + \sum Y_j \le 1 + (m_0 - 1) = m_0$ for all $i$), hence lies in $K$. Assigning weight $\frac{1}{m(n-1)} > 0$ to each $a^{(j_0)}$ and $\frac{n-2}{m(n-1)} > 0$ to each $b^{(j_0)}$ (weights sum to $m \cdot \frac{n-1}{m(n-1)} = 1$, valid since $n \ge 4$), the average matches $v^{(1)}$ coordinate-wise (for $i \in S_X \setminus \{i^*\}$: $\frac{m}{m(n-1)} = \frac{1}{n-1}$; for $j \in S_Y$: $\frac{m-1}{m}$). Hence $v^{(1)} \in N_+^{r-1}(K)$, and since $x > 0$ and $N_+^{r-1}(K)$ is a cone, $M e_{X_{i^*}} \in N_+^{r-1}(K)$.
  - *Vector $M(e_0 - e_{X_{i^*}})$:* Its $0$-entry is $1 - x = \frac{m(n-1)(n-2)+1}{D} = \frac{D_{n-1, m}}{D} > 0$. Set $v^{(0)} := \frac{1}{1-x} M(e_0 - e_{X_{i^*}})$. Compute its coordinates:
    - $v^{(0)}_0 = 1$, $v^{(0)}_{X_{i^*}} = 0$, $v^{(0)}_{X_i} = 0$ ($i \in T_X$), $v^{(0)}_{Y_j} = 1$ ($j \in T_Y$);
    - for $i \in S_X \setminus \{i^*\}$: $v^{(0)}_{X_i} = \frac{x - u}{1 - x} = \frac{2m(n-2)/D}{D_{n-1, m}/D} = \frac{2m(n-2)}{D_{n-1, m}} = x_{n-1, m}$;
    - for $j \in S_Y$: $v^{(0)}_{Y_j} = \frac{y - w}{1 - x} = \frac{[(m-1)n(n-1) + 1 - 2(m-1)(n-1)]/D}{D_{n-1, m}/D} = \frac{(m-1)(n-1)(n-2) + 1}{D_{n-1, m}} = y_{n-1, m}$.
    Thus $v^{(0)} = z(S_X \setminus \{i^*\}, S_Y)$. Since $|S_X \setminus \{i^*\}| = n - 1 \ge (r - 1) + 3$ and $|S_Y| = m \ge (r - 1) + 1$, the induction hypothesis gives $v^{(0)} \in N_+^{r-1}(K)$, and hence $M(e_0 - e_{X_{i^*}}) \in N_+^{r-1}(K)$.
- **Case 2: $k = Y_{j^*}$ with $j^* \in S_Y$.**
  - *Vector $M e_{Y_{j^*}}$:* Its $0$-entry is $y = \frac{(m-1)n(n-1)+1}{D} = \frac{D_{n, m-1}}{D} > 0$. Set $u^{(1)} := \frac{1}{y} M e_{Y_{j^*}}$. Its coordinates are:
    - $u^{(1)}_0 = 1$, $u^{(1)}_{Y_{j^*}} = 1$, $u^{(1)}_{X_i} = 0$ ($i \in T_X$), $u^{(1)}_{Y_j} = 1$ ($j \in T_Y$);
    - for $i \in S_X$: $u^{(1)}_{X_i} = \frac{w}{y} = \frac{2(m-1)(n-1)/D}{D_{n, m-1}/D} = \frac{2(m-1)(n-1)}{D_{n, m-1}} = x_{n, m-1}$;
    - for $j \in S_Y \setminus \{j^*\}$: $u^{(1)}_{Y_j} = \frac{v}{y} = \frac{[(m-2)n(n-1)+1]/D}{D_{n, m-1}/D} = \frac{(m-2)n(n-1)+1}{D_{n, m-1}} = y_{n, m-1}$.
    Thus $u^{(1)} = z(S_X, S_Y \setminus \{j^*\})$. Since $|S_X| = n \ge (r - 1) + 3$ and $|S_Y \setminus \{j^*\}| = m - 1 \ge (r - 1) + 1$, the induction hypothesis gives $u^{(1)} \in N_+^{r-1}(K)$, and hence $M e_{Y_{j^*}} \in N_+^{r-1}(K)$.
  - *Vector $M(e_0 - e_{Y_{j^*}})$:* Its $0$-entry is $1 - y = \frac{n(n-1)}{D} > 0$. Set $u^{(0)} := \frac{1}{1-y} M(e_0 - e_{Y_{j^*}})$. Its coordinates are:
    - $u^{(0)}_0 = 1$, $u^{(0)}_{Y_{j^*}} = 0$, $u^{(0)}_{X_i} = 0$ ($i \in T_X$), $u^{(0)}_{Y_j} = 1$ ($j \in T_Y$);
    - for $i \in S_X$: $u^{(0)}_{X_i} = \frac{x - w}{1 - y} = \frac{2(n-1)/D}{n(n-1)/D} = \frac{2}{n}$;
    - for $j \in S_Y \setminus \{j^*\}$: $u^{(0)}_{Y_j} = \frac{y - v}{1 - y} = \frac{1 - y}{1 - y} = 1$.
    For each unordered pair $\{a, b\} \subseteq S_X$ ($a \neq b$), let $c^{(a, b)}$ be the $\{0, 1\}$-vector with $c^{(a,b)}_0 = 1$, $X_a = X_b = 1$, $X_i = 0$ for all other $i \in [n_0]$, $Y_{j^*} = 0$, and $Y_j = 1$ for all $j \in [m_0] \setminus \{j^*\}$. Each $c^{(a, b)}$ has $\sum X_i = 2 \ge 1$ and $\sum Y_j = m_0 - 1$ (so $X_i + \sum Y_j \le m_0$ for all $i$), hence lies in $K$. The uniform average over all $\binom{n}{2}$ pairs (valid since $n \ge 4$) assigns coordinate $\frac{n-1}{\binom{n}{2}} = \frac{2}{n}$ to each $i \in S_X$ and matches $u^{(0)}$ on every other coordinate. Hence $u^{(0)} \in N_+^{r-1}(K)$, and since $1 - y > 0$, $M(e_0 - e_{Y_{j^*}}) \in N_+^{r-1}(K)$.

Combining Cases 1–2 with $k = 0$ and $T_X \cup T_Y$, $M$ is a valid $\mathrm{LS}_+$ protection matrix for $z$ with respect to $N_+^{r-1}(K)$, proving $z \in N_+^r(K)$. This completes the induction and Part 1. $\square$

---

## 4. Proof of Part 2 (Rank-1 $\mathrm{LS}_0$ Refutation of $I_{n,m} \cup \{\sum Y_j \ge m - 1 + \epsilon\}$)

Fix any real $\epsilon > 0$, and write $g_\epsilon := \sum_{j=1}^m Y_j - (m - 1) - \epsilon \ge 0$. Consider the single $N_0$-cut (non-commutative, multipliers strictly on the right, coefficients nonnegative):
$$\begin{aligned}
&\sum_{i=1}^n g_i X_i + \sum_{i=1}^n g_\epsilon X_i + \sum_{i=1}^n (X_i^2 - X_i) + \epsilon\, g_{\mathrm{or}} X_1 + \epsilon\, g_{\mathrm{or}} (1 - X_1).
\end{aligned}$$
For each $i \in [n]$, expand non-commutatively:
$$\begin{aligned}
g_i X_i + g_\epsilon X_i + (X_i^2 - X_i)
&= \Bigl(m - X_i - \sum_{j=1}^m Y_j\Bigr) X_i + \Bigl(\sum_{j=1}^m Y_j - m + 1 - \epsilon\Bigr) X_i + (X_i^2 - X_i) \\
&= (1 - \epsilon) X_i - X_i^2 + (X_i^2 - X_i) = -\epsilon X_i.
\end{aligned}$$
*(Every $Y_j X_i$ cancels with $-Y_j X_i$ in the exact same non-commutative order.)* Summing over $i = 1, \dots, n$ gives $-\epsilon \sum_{i=1}^n X_i$. Adding $\epsilon\, g_{\mathrm{or}} X_1 + \epsilon\, g_{\mathrm{or}}(1 - X_1) = \epsilon g_{\mathrm{or}} = \epsilon \sum_{i=1}^n X_i - \epsilon$ yields identically $-\epsilon$. Dividing all nonnegative multipliers and $\lambda_i$ by $\epsilon > 0$ produces $-1 \ge 0$ (equivalently $0 \ge 1$) in a single $N_0$-cut (rank 1 in $\mathrm{LS}_0$, hence rank 1 in $\mathrm{LS}$ and $\mathrm{LS}_+$). $\square$

---

## 5. Proof of Part 3 (Polynomial Tree-Like $\mathrm{LS}_0$ Derivation of $C \ge 0$)

For $k = 0, 1, \dots, n$, define the linear polynomial
$$H_k := C + \sum_{i=k+1}^n X_i = (m - 1) - \sum_{j=1}^m Y_j + \sum_{i=k+1}^n X_i.$$
Notice $H_n = C$. We derive $H_0, H_1, \dots, H_n$ sequentially as a tree-like $\mathrm{LS}_0$ derivation (in fact, a path of $n + 1$ $N_0$-cut nodes whose remaining leaves are initial inequalities from $I_{n,m}$):

- **Node $0$ ($H_0 \ge 0$, rank 1):** Using only the initial inequalities $g_{\mathrm{or}} \ge 0$ and $1 - Y_j \ge 0$ ($j \in [m]$) with literal multipliers $X_1$ and $1 - X_1$:
  $$g_{\mathrm{or}} X_1 + g_{\mathrm{or}}(1 - X_1) + \sum_{j=1}^m (1 - Y_j) X_1 + \sum_{j=1}^m (1 - Y_j)(1 - X_1) = \Bigl(\sum_{i=1}^n X_i - 1\Bigr) + \Bigl(m - \sum_{j=1}^m Y_j\Bigr) = H_0.$$
  *(Total lifted-axiom terms: $2(m + 1)$.)*

- **Node $k$ ($H_k \ge 0$ from $H_{k-1} \ge 0$, for $k = 1, \dots, n$):** Apply one $N_0$-cut using $H_{k-1} \ge 0$ **exactly once** (multiplied on the right by $1 - X_k$), the initial inequality $g_k \ge 0$ (multiplied on the right by $X_k$), and the initial inequalities $X_i \ge 0$ for $i = k+1, \dots, n$ (each multiplied on the right by $X_k$), plus $2(X_k^2 - X_k)$:
  $$H_{k-1}(1 - X_k) + g_k X_k + \sum_{i=k+1}^n X_i X_k + 2(X_k^2 - X_k).$$
  Let us verify this identity **non-commutatively**! Write $H_{k-1} = C + X_k + \sum_{i=k+1}^n X_i$ and $g_k = (C + 1) - X_k$:
  $$\begin{aligned}
  H_{k-1}(1 - X_k) &= C + X_k + \sum_{i=k+1}^n X_i - C X_k - X_k^2 - \sum_{i=k+1}^n X_i X_k, \\
  g_k X_k &= C X_k + X_k - X_k^2, \\
  \sum_{i=k+1}^n X_i X_k &= +\sum_{i=k+1}^n X_i X_k, \\
  2(X_k^2 - X_k) &= +2 X_k^2 - 2 X_k.
  \end{aligned}$$
  Summing all four lines: $-C X_k$ cancels $+C X_k$ (exact same non-commutative order $Y_j X_k$!), $-\sum X_i X_k$ cancels $+\sum X_i X_k$ (exact same order $X_i X_k$!), $(-1 - 1 + 2) X_k^2 = 0$, $(1 + 1 - 2) X_k = 0$, leaving
  $$C + \sum_{i=k+1}^n X_i = H_k.$$
  *(Total lifted-axiom/hypothesis terms at node $k$: $n - k + 2$.)*

**Tree-likeness, size, and bit-size:**
- Every non-initial inequality $H_{k-1}$ ($1 \le k \le n$) is used strictly once (at node $k$), and all other hypotheses are initial inequalities of $I_{n,m}$. Hence the derivation is strictly **tree-like** in $\mathrm{LS}_0$ (and therefore in $\mathrm{LS}$ and $\mathrm{LS}_+$).
- Number of $N_0$-cut nodes: $n + 1$. (Even counting every individual lifted-axiom term, the total is $2(m + 1) + \sum_{k=1}^n (n - k + 2) = 2(m + 1) + \frac{1}{2}n(n + 3)$.)
- Rank (depth): $n + 1$.
- Every coefficient in every $H_k$ lies in $\{-1, 0, 1, m - 1\}$, and every multiplier $\alpha_{i,j}, \beta_{i,j} \in \{0, 1\}$, $\lambda_k \in \{0, 2\}$. Thus the total bit-size of the derivation is $O\bigl(n(n + m) + m \log m\bigr)$ (for $n = m + 2$, $O(m^2) = O(N^2)$ terms and $O(m^2 \log m) = O(N^2 \log N)$ bits).
- Since $C(p_{n,m}) = -1/D_{n,m} < 0$, this derivation also eliminates $p_{n,m}$ in polynomial tree-size. $\square$

---

## 6. Exact Machine Verification

Two independent zero-float Python scripts verify every claim above:
1. `notes/verify_lsplus_counterexample.py`:
   - Symbolically verifies (`sympy.cancel`) all child-recurrence identities, $\det(S) = 0$, and exact parameter expressions in $(n, m, K)$.
   - Builds the full $(1 + n + m) \times (1 + n + m)$ matrices $M$ and recursively checks Definition 2.15(1–3), membership in $K$, explicit $\{0, 1\}$-convex combinations for the $X_{i^*}=1$ and $Y_{j^*}=0$ children, and exact PSDness via exact `Fraction` pivoted $LDL^T$ for $(r, n, m) \in \{(0,3,1), (1,4,2), (2,5,3), (3,6,4), (4,7,5)\}$.
   - Verifies non-commutatively (treating $Z_a Z_b \neq Z_b Z_a$) both the tree-like $\mathrm{LS}_0$ derivation of $C \ge 0$ and the rank-1 $\mathrm{LS}_0$ refutation of $I_{n,m} \cup \{\sum Y_j \ge m - 1 + \epsilon\}$ (symbolically in $\epsilon$) for $m = 1, \dots, 9$.
2. `notes/verify_psd_and_tree.py`:
   - Directly verifies the exact rational identity $M = z z^T + \alpha_X \Pi_X + \alpha_Y \Pi_Y + \beta q q^T$ and all Definition 2.15(1–3) column checks on 330 triples $(n, m, |T_Y|)$ ($2 \le m \le 11$, $3 \le n \le 13$, $0 \le |T_Y| \le 2$).
   - Explicitly builds the tree-like $\mathrm{LS}_0$ derivation DAG using only literal multipliers $Z_j$ and $1 - Z_j$ (no implicit multiplier $1$), verifies non-commutatively every node against Definition 2.9(2), checks use-count $\le 1$ for every non-axiom node, and verifies exact node/term/coefficient bounds for $m = 1, \dots, 14$.
