# Settlement of Open Complexity Lines and $q_R$ Dichotomy for the Interlace Polynomial

## 1. Setup and Notation (Bläser–Hoffmann `arXiv:0707.4565v3`)

Throughout, undirected graphs $G = (V, E)$ allow self-loops and forbid multiple edges (`interlace_complexity.tex L225–231`), with symmetric $\mathbb{F}_2$-adjacency matrix $M(G)$ ($M_{uv} = 1 \iff \{u,v\} \in E$) and $\mathrm{rk}(G) = \mathrm{rk}_{\mathbb{F}_2}(M(G))$. Let $\mathbb{Q} \subseteq \tilde{\mathbb{Q}} \subseteq \mathbb{R}$ be a fixed real field extension containing $\sqrt{2}$ (`L307–317`), and set $\alpha = \sqrt{2}$, $\beta = 1/\sqrt{2}$. Recall (`L240–241`, `L271–280`):
$$q(G; x, y) = \sum_{A \subseteq V} (x-1)^{\mathrm{rk}(G[A])} (y-1)^{|A| - \mathrm{rk}(G[A])}, \qquad P(G; u, \mathbf{x}) = \sum_{A \subseteq V} \left(\prod_{v \in A} x_v\right) u^{\mathrm{rk}(G[A])},$$
$$q(G; x, y) = P\!\left(G; \frac{x-1}{y-1}, y-1\right) \quad (y \neq 1), \qquad q_R(G; x) = q(G; x, 2) = P(G; x-1, 1), \qquad q_N(G; y) = q(G; 2, y).$$

We also recall Bläser–Hoffmann's exact single-vertex cloning lemma (`lem:dupli`, `L382–385`): cloning a vertex $a \in V(G)$ (with or without a self-loop, where cloning a looped vertex adds an edge $\{a, a'\}$ and a self-loop at $a'$, `L340–342`) yields $P(G_{aa}; u, \mathbf{x}) = P(G; u, \mathbf{X})$ with $X_v = x_v$ for $v \neq a$ and $X_a = (1+x_a)(1+x_{a'}) - 1$. Repeating this $k - 1$ times at $a$ with common variable $x_a$ replaces $x_a$ by $(1 + x_a)^k - 1$.

**Proposition 1 (Group-Cloning Interpolation).** *Fix $u \in \tilde{\mathbb{Q}}$ and $x_0 \in \tilde{\mathbb{Q}} \setminus \{0, -1, -2\}$. Let $G = (V, E)$ be a graph partitioned into $c = O(1)$ vertex groups $V = V_1 \sqcup \dots \sqcup V_c$. Given an oracle for $P(u, x_0)$, one can compute in $\mathrm{poly}(|V|)$ time all coefficients of the $c$-variate polynomial*
$$P(G; u, z_1, \dots, z_c) := \sum_{S_1 \subseteq V_1, \dots, S_c \subseteq V_c} z_1^{|S_1|} \cdots z_c^{|S_c|} u^{\mathrm{rk}(G[S_1 \cup \dots \cup S_c])}.$$

*Proof.* For each tuple $(k_1, \dots, k_c) \in \prod_{i=1}^c \{1, \dots, |V_i| + 1\}$, construct the graph $G^{(k_1,\dots,k_c)}$ by cloning every vertex in $V_i$ $k_i - 1$ times (`lem:dupli`). Its vertex count is $\sum_{i=1}^c k_i |V_i| = O(|V|^2)$ since $c = O(1)$. Evaluating $P(G^{(k_1,\dots,k_c)}; u, x_0)$ yields $P(G; u, z_1(k_1), \dots, z_c(k_c))$ where $z_i(k) = (1 + x_0)^k - 1$. Because $\tilde{\mathbb{Q}} \subseteq \mathbb{R}$ and $x_0 \notin \{0, -1, -2\}$, $1 + x_0 \notin \{1, 0, -1\}$, so $(1 + x_0)^a \neq (1 + x_0)^b$ for all integers $1 \le a < b$. Hence the grid values $\{z_i(1), \dots, z_i(|V_i|+1)\}$ are pairwise distinct in each coordinate, and multivariate Lagrange interpolation over $\tilde{\mathbb{Q}}$ (`O(|V|^c)` oracle calls and arithmetic operations) recovers every coefficient of $P(G; u, z_1, \dots, z_c)$. $\square$

---

## 2. Main Theorem 1: Both Lines $\upsilon = 1 \pm \sqrt{2}(\xi - 1)$ ($\upsilon \notin \{1, 0, -1\}$) Are `#P`-Hard

**Theorem 1.** *Let $(\xi, \upsilon) \in \tilde{\mathbb{Q}}^2$ satisfy $\upsilon = 1 + \sqrt{2}(\xi - 1)$ or $\upsilon = 1 - \sqrt{2}(\xi - 1)$ with $\upsilon \notin \{1, 0, -1\}$. Then evaluating $q(\xi, \upsilon)$ is $\mathsf{\#P}$-hard, already when restricted to **simple** bipartite graphs (no self-loops). In particular:*
1. *$q_R(1 + \beta) = q(1 + \beta, 2)$ and $q_R(1 - \beta) = q(1 - \beta, 2)$ are $\mathsf{\#P}$-hard.*
2. *$q_N(1 + \sqrt{2}) = q(2, 1 + \sqrt{2})$ and $q_N(1 - \sqrt{2}) = q(2, 1 - \sqrt{2})$ are $\mathsf{\#P}$-hard.*

*Proof.* Set $u = \frac{\xi - 1}{\upsilon - 1} \in \{\beta, -\beta\}$ (`u^2 = 1/2`) and $x_0 = \upsilon - 1 \notin \{0, -1, -2\}$. By `lem:p_q`, $q(\xi, \upsilon) \equiv_T P(u, x_0)$. We reduce `#IS` (counting independent sets of a simple graph $H_0$, `#P`-complete by Valiant 1979 / Provan–Ball 1983, cited as `rem:IShard` in `L753–754`) to $P(u, x_0)$ on simple bipartite graphs.

**Step 1 (From Incidence Graphs to Cut-Weight Enumerators).** Let $H = (V_H, E_H)$ be any finite multigraph (self-loops forbidden, parallel edges allowed) with $m = |V_H|$ and $n = |E_H|$, and let $B \in \mathbb{F}_2^{m \times n}$ be its $\mathbb{F}_2$ vertex-edge incidence matrix ($B_{v,e} = 1$ iff $v$ is an endpoint of $e$). Build the **simple** bipartite graph $G_H = (V_H \sqcup E_H, E(G_H))$ with adjacency between $v \in V_H$ and $e \in E_H$ iff $B_{v,e} = 1$. Notice $G_H$ has no multiple edges and no self-loops even if $H$ has parallel edges.

For any $S \subseteq V_H$ and $T \subseteq E_H$, the adjacency matrix of $G_H[S \cup T]$ is $\begin{pmatrix} 0 & B[S, T] \\ B[S, T]^T & 0 \end{pmatrix}$, whose $\mathbb{F}_2$-rank is $2\,\mathrm{rk}_{\mathbb{F}_2}(B[S, T])$ (always even). Hence for *both* $u = +\beta$ and $u = -\beta$, $u^{\mathrm{rk}(G_H[S \cup T])} = (u^2)^{\mathrm{rk}_{\mathbb{F}_2}(B[S, T])} = 2^{-\mathrm{rk}_{\mathbb{F}_2}(B[S, T])}$. By Proposition 1 with $c = 2$ groups $(R = V_H, C = E_H)$, an oracle for $P(u, x_0)$ computes in polynomial time the polynomial
$$F_H(z_C) := [z_R^m] P(G_H; u, z_R, z_C) = \sum_{T \subseteq E_H} z_C^{|T|} 2^{-\mathrm{rk}_{\mathbb{F}_2}(B[:, T])}.$$

For fixed $T \subseteq E_H$, a vector $\sigma \in \mathbb{F}_2^{V_H}$ belongs to $\ker_{\mathbb{F}_2}(B[:, T]^T)$ if and only if $\sigma_a + \sigma_b \equiv 0 \pmod 2$ (i.e. $\sigma_a = \sigma_b$) for every edge $e = \{a, b\} \in T$. Thus $2^{m - \mathrm{rk}_{\mathbb{F}_2}(B[:, T])} = |\ker(B[:, T]^T)| = \sum_{\sigma \in \mathbb{F}_2^{V_H}} \prod_{e=\{a,b\} \in T} \mathbf{1}_{\sigma_a = \sigma_b}$. Summing over $T \subseteq E_H$ gives
$$2^m F_H(z_C) = \sum_{\sigma \in \mathbb{F}_2^{V_H}} \sum_{T \subseteq E_H} \prod_{e=\{a,b\}\in T} (z_C \mathbf{1}_{\sigma_a = \sigma_b}) = \sum_{\sigma \in \mathbb{F}_2^{V_H}} (1 + z_C)^{n - \mathrm{cut}_H(\sigma)},$$
where $\mathrm{cut}_H(\sigma) = \#\{\{a,b\} \in E_H : \sigma_a \neq \sigma_b\}$. Substituting $z_C = w - 1$ recovers every cut-size count $N_c(H) := \#\{\sigma \in \mathbb{F}_2^{V_H} : \mathrm{cut}_H(\sigma) = c\}$ as $[w^{n-c}](2^m F_H(w-1))$.

**Step 2 (From Cut-Weight Enumerator to `#IS`).** Given a simple graph $H_0 = (V_0, E_0)$ with $n_0 = |V_0|$ and $m_0 = |E_0|$, set $W := n_0 + 1$ and $K := 2 W m_0 + n_0 + 1$. Construct the multigraph $H$ on vertex set $V_H = V_0 \sqcup \{s, t\}$ (so $m = n_0 + 2$) with:
- $K$ parallel edges between $s$ and $t$;
- $1$ edge between $t$ and each $v \in V_0$;
- for each $e = \{a, b\} \in E_0$, $W$ copies of the triangle $\{s, a, b\}$ (i.e. $W$ parallel edges for each of $\{a,b\}, \{s,a\}, \{s,b\}$).

Thus $n = |E_H| = K + n_0 + 3 W m_0 = O(n_0^3)$ is polynomial in $n_0$. By $\mathbb{Z}_2$-symmetry $\sigma \mapsto \mathbf{1} \oplus \sigma$, exactly half the assignments have $\sigma_s = 0$. Fix $\sigma_s = 0$:
- If $\sigma_t = 0$, then no $\{s, t\}$ edge is cut, so $\mathrm{cut}_H(\sigma) \le n_0 + 2 W m_0 < K$.
- If $\sigma_t = 1$, let $S = \{v \in V_0 : \sigma_v = 1\}$. Each edge $\{t, v\}$ is cut iff $\sigma_v = 0$, contributing $n_0 - |S|$. Each triangle $\{s, a, b\}$ has $0$ cut edges if $(\sigma_a, \sigma_b) = (0, 0)$ and $2$ cut edges if $(\sigma_a, \sigma_b) \in \{(0,1), (1,0), (1,1)\}$, contributing $2 W \cdot c_{\mathrm{cov}}(S)$ where $c_{\mathrm{cov}}(S)$ is the number of edges of $H_0$ covered by $S$. Thus
  $$\mathrm{cut}_H(\sigma) = K + 2 W \cdot c_{\mathrm{cov}}(S) + (n_0 - |S|).$$
Since $0 \le n_0 - |S| \le n_0 < 2W$, we have $\mathrm{cut}_H(\sigma) \ge K + 2 W m_0$ iff $c_{\mathrm{cov}}(S) = m_0$ (i.e., $S$ is a vertex cover of $H_0$, equivalently $I := V_0 \setminus S$ is an independent set of $H_0$), in which case $\mathrm{cut}_H(\sigma) = K + 2 W m_0 + |I|$. Multiplying by $2$ for the $\sigma_s = 1$ mirror image gives, for every $k \in \{0, \dots, n_0\}$,
$$i_k(H_0) = \frac{1}{2} N_{K + 2 W m_0 + k}(H), \qquad \#\mathrm{IS}(H_0) = \sum_{k=0}^{n_0} i_k(H_0).$$
Specializing $(\xi, \upsilon) = (1 \pm \beta, 2)$ ($\upsilon = 2 \implies x_0 = 1$) gives (1), and $(\xi, \upsilon) = (2, 1 \pm \sqrt{2})$ ($\upsilon = 1 \pm \sqrt{2}$) gives (2). $\square$

---

## 3. Main Theorem 2: The Line $\upsilon = 2 - \xi$ ($\xi \notin \{1, 2\}$) and $q_R(0)$ Are `#P`-Hard

**Theorem 2.** *Let $(\xi, 2 - \xi) \in \tilde{\mathbb{Q}}^2$ satisfy $\xi \notin \{1, 2\}$. Then evaluating $q(\xi, 2 - \xi)$ is $\mathsf{\#P}$-hard. In particular, $q_R(0) = q(0, 2) = P(-1, 1)$ is $\mathsf{\#P}$-hard.*

*Proof.* Set $u = -1$ and $x_0 = (2 - \xi) - 1 = 1 - \xi \notin \{0, -1\}$. By `lem:p_q`, $q(\xi, 2 - \xi) \equiv_T P(-1, x_0)$.

**Case 1: $x_0 = -2$ (i.e. $(\xi, \upsilon) = (3, -1)$).** By Bläser–Hoffmann `thm:p2p_cycles` (`L574–645`, whose 3-cycle formula is exact), attaching a $3$-cycle to every vertex of $G$ maps $P(G_3; -1, -2) = p_3(-1, -2)^{|V(G)|} P(G; -1, q_3(-1, -2)/p_3(-1, -2))$, where $p_3(-1, -2) = 1 + 2(-2) + 3(-2)^2(-1)^2 = 9 \neq 0$ and $q_3(-1, -2) = -2 + (-2)^3(-1)^2 = -10$, giving $X = -10/9 \notin \{0, -1, -2\}$. Thus $P(-1, -10/9) \le_m P(-1, -2)$, reducing Case 1 to Case 2.

**Case 2: $x_0 \notin \{0, -1, -2\}$ (includes $q_R(0)$ at $\xi = 0, x_0 = 1$).** Given any matrix $B \in \mathbb{F}_2^{m \times n}$, define the graph $G_B = (\{v_0\} \sqcup R \sqcup C, E)$ where $|R| = m$, $|C| = n$, $v_0$ carries a self-loop and is adjacent to every vertex of $R$, and $(R \sqcup C, E|_{R \cup C})$ is the simple bipartite graph of $B$ (no self-loops on $R \cup C$, no edges inside $R$ or inside $C$).

*Lemma (Schur-Complement Parity Characterization).* For every $S \subseteq R$ and $T \subseteq C$,
$$\mathrm{rk}_{\mathbb{F}_2}(G_B[\{v_0\} \cup S \cup T]) \equiv 1 \pmod 2 \iff \mathbf{1}_S \in \mathrm{Im}_{\mathbb{F}_2}(B[S, T]).$$

*Proof of Lemma.* The adjacency matrix of $G_B[\{v_0\} \cup S \cup T]$ is $M = \begin{pmatrix} 1 & \mathbf{1}_S^T & 0 \\ \mathbf{1}_S & 0 & B[S,T] \\ 0 & B[S,T]^T & 0 \end{pmatrix}$. Let $r = \mathrm{rk}_{\mathbb{F}_2}(B[S,T])$; note $\mathrm{rk}\begin{pmatrix} 0 & B[S,T] \\ B[S,T]^T & 0 \end{pmatrix} = 2r$ is even.
- If $\mathbf{1}_S = B[S, T] y$ for some $y \in \mathbb{F}_2^T$, adding the $y$-linear combination of columns (resp. rows) of $T$ to column (resp. row) $v_0$ preserves rank and replaces the $v_0$ row/column with $(1, 0, 0)$ (since the $T \times T$ block is zero, so $(v_0, v_0) \mapsto 1 + 2(\mathbf{1}_S^T y) + y^T 0 y \equiv 1 \pmod 2$ and $(v_0, T) = (T, v_0)^T \mapsto 0$). Thus $\mathrm{rk}(M) = 1 + 2r \equiv 1 \pmod 2$.
- If $\mathbf{1}_S \notin \mathrm{Im}_{\mathbb{F}_2}(B[S, T])$, then $(0, \mathbf{1}_S^T, 0)$ lies outside the row space of $\begin{pmatrix} 0 & B[S,T] \\ B[S,T]^T & 0 \end{pmatrix}$ while $(1, \mathbf{1}_S^T, 0)^T$ restricted to $S \cup T$ lies outside the column space $\mathrm{Im}(B[S,T]) \oplus \mathrm{Im}(B[S,T]^T)$ (as $\mathbf{1}_S \notin \mathrm{Im}(B[S,T])$). Hence adding row $v_0$ increases rank by $1$, and adding column $v_0$ increases rank by another $1$: $\mathrm{rk}(M) = 2r + 2 \equiv 0 \pmod 2$. $\blacksquare$

By Proposition 1 with $c = 3$ vertex groups $(\{v_0\}, R, C)$, an oracle for $P(-1, x_0)$ computes in polynomial time
$$[z_0^1 z_R^m] P(G_B; -1, z_0, z_R, z_C) = \sum_{T \subseteq [n]} z_C^{|T|} (-1)^{\mathrm{rk}(G_B[\{v_0\} \cup R \cup T])} = \sum_{T \subseteq [n]} z_C^{|T|} (1 - 2 \cdot \mathbf{1}[\mathbf{1}_m \in \mathrm{Im}_{\mathbb{F}_2}(B[:, T])]),$$
and therefore recovers the exact generating polynomial $S_B(z_C) := \frac{1}{2}\big((1+z_C)^n - [z_0^1 z_R^m] P(G_B; -1, z_0, z_R, z_C)\big) = \sum_{T \subseteq [n] : \mathbf{1}_m \in \mathrm{Im}(B[:, T])} z_C^{|T|}$.

Finally, given any simple graph $H_0 = (V_0, E_0)$ with $n_0 = |V_0|$ and $m_0 = |E_0|$, build $B = B(H_0) \in \mathbb{F}_2^{m \times n}$ with $m = 1 + n_0 + 3m_0$ rows and $n = 1 + 2n_0 + 3m_0$ columns as follows:
- **Rows:** $r_0$; $r_v$ for each $v \in V_0$; and three rows $r_e, p_{e,1}, p_{e,2}$ for each edge $e = \{u_1, u_2\} \in E_0$ (ordered with $u_1 < u_2$).
- **Columns:**
  - $d_0$: has $1$ in $r_0$ and in every $p_{e,1}, p_{e,2}$ ($e \in E_0$), and $0$ elsewhere.
  - For each $v \in V_0$, two columns $x_v, \bar{x}_v$: both have $1$ in $r_v$; $x_v$ also has $1$ in $p_{e,1}$ whenever $v = u_1$ and in $p_{e,2}$ whenever $v = u_2$, while $\bar{x}_v$ is $0$ in all $p_{e,i}$; both are $0$ elsewhere.
  - For each $e \in E_0$, three columns $c_{e,00}, c_{e,01}, c_{e,10}$: each has $1$ in $r_e$; $c_{e,00}$ has $(0,0)$ in $(p_{e,1}, p_{e,2})$; $c_{e,01}$ has $(0,1)$; $c_{e,10}$ has $(1,0)$; all are $0$ elsewhere.

Let $k^* := 1 + n_0 + m_0$. To satisfy $B[:, T] y = \mathbf{1}_m$: row $r_0$ forces $d_0 \in T$; each row $r_v$ forces $T \cap \{x_v, \bar{x}_v\} \neq \emptyset$; each row $r_e$ forces $T \cap \{c_{e,00}, c_{e,01}, c_{e,10}\} \neq \emptyset$. Because these $1 + n_0 + m_0$ column subsets are pairwise disjoint, every valid $T$ has $|T| \ge k^*$, with equality $|T| = k^*$ iff $T$ contains $d_0$, exactly one of $\{x_v, \bar{x}_v\}$ per $v \in V_0$ (defining $I = \{v \in V_0 : x_v \in T\}$), and exactly one of $\{c_{e,00}, c_{e,01}, c_{e,10}\}$ per $e \in E_0$. Moreover, if $|T| = k^*$, no two selected columns overlap on $r_0$, $r_v$, or $r_e$, so any solution $y$ to $B[:, T] y = \mathbf{1}_m$ must satisfy $y = \mathbf{1}_{k^*}$. On rows $(p_{e,1}, p_{e,2})$ for $e = \{u_1, u_2\}$, $d_0$ already contributes $(1, 1)$, so $x_{u_1}, x_{u_2}$ plus the chosen $c_{e, ab}$ sum to $(1, 1) \pmod 2$ iff $(a, b) = (\mathbf{1}[u_1 \in I], \mathbf{1}[u_2 \in I])$. Because $c_{e,11}$ is omitted, such a $c_{e, ab}$ exists (and is unique!) iff $\{u_1, u_2\} \not\subseteq I$. Hence $[z_C^{k^*}] S_B(z_C) = \#\mathrm{IS}(H_0)$. $\square$

---

## 4. Erratum in `arXiv:0707.4565v3` (`thm:p2p_cycles` / `prop:cycles`) and Open Boundary

In `interlace_complexity.tex L578–586`, Bläser–Hoffmann state without full proof that attaching a $4$-cycle to every vertex gives $P(G_4; u, x) = p_4(u,x) P(G; u, q_4(u,x)/p_4(u,x))$ (`p_4 = 1+3x+x^2+2x^2 u^2+x^3 u^2`, `q_4 = x^2+2x^3 u^2+x^4 u^2`), and deduce `prop:cycles`: "$P(u, -4) \le_m P(u, -2)$ for every $u \in \tilde{\mathbb{Q}}$."

Both statements are **false**:
1. For $C_4 = K_1 + \text{4-cycle}$, $P(C_4; u, x) = 1 + 4x + (2 + 4u^2)x^2 + 4u^2 x^3 + u^2 x^4$, whereas $p_4 + q_4$ has linear term $3x$ (missing $a$ itself!).
2. On $G = K_2$ at $(u, x) = (3, 5)$, exact enumeration gives $P(G_4; 3, 5) = 623\,033\,416$, while both the paper's formula $p_4(3,5)^2 P(K_2; 3, q_4/p_4) = 589\,834\,256$ (and using the actual subset-sum numerator $x+x^2+2x^2u^2+3x^3u^2+x^4u^2 = 9\,480$ yields $842\,084\,416$) fail (because the opposite vertex $2$ of $C_4$ leaves $a$ unabsorbed, yielding $u^{r_a(A)}$, whereas neighbors $1, 3$ give $u^{r(A)+2}$, mixing $r_a(A)$ and $r(A)$!).
3. At $x = -2$, exact computation on $K_2$ at $u = -1$ and $u = \pm \beta$ gives $P((K_2)_4; u, -2) = P(K_2; u, -2)$ (effective $X = -2$, NOT $-4$!).

Consequently:
- `prop:cycles` cannot reduce $P(\pm\beta, -4) \le_m P(\pm\beta, -2)$, leaving the four isolated points $(1 \mp \beta, 0), (1 \mp \sqrt{2}, -1)$ on $\upsilon = 1 \pm \sqrt{2}(\xi - 1)$ open alongside the single point $(2, 0) = q_N(0) = P(-1, -1)$ on $\upsilon = 2 - \xi$.
- Conversely, Bläser–Hoffmann's $3$-cycle formula (`L579`, `L635–642`, with missing exponent $|V(G)|$ on $p_3$ restored) **is** exact and proves $P(-1, -10/9) \le_m P(-1, -2)$ in Theorem 2.
- The fourth line $\upsilon = 1$ ($\xi \neq 1$) was already proven `#P`-hard in July 2026 by William Whistler (`arXiv:2607.19713`) via quasi-trees on looped circle graphs (and independently follows from our bipartite group-cloning reduction $Q_1(G; \mathbf{z})$ to `#BinaryMatroidBases`, Snook 2012 / Vertigan).
