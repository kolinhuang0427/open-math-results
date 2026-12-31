# No Polynomial Kernel for $\mathcal{T}_{h+1}$-Free Edge Deletion Parameterized by Vertex Cover

## 1. Problem Statement and Main Result

In *Edge Deletion to Restrict the Size of an Epidemic* (`arXiv:2102.06068v1`, Section 6 *Conclusions and Open Problems*, line 793), Ajinkya Gaikwad and Soumen Maity ask:

> *"does {\sc $\mathcal{T}_{h+1}$-Free Edge Deletion} admit a polynomial kernel in vertex cover?"*

Following `arXiv:2102.06068v1` (Section 1, lines 158–167; Section 4, Theorem `\ref{theoremnd}`), the problem is defined as follows:

> **$\mathcal{T}_{h+1}$-Free Edge Deletion**  
> **Input:** A simple undirected graph $G = (V, E)$ and two positive integers $k$ and $h$ (both part of the input).  
> **Parameter:** The vertex cover number $\mathrm{vc}(G)$, i.e., the minimum size of a set $S \subseteq V(G)$ such that $V(G) \setminus S$ is an independent set.  
> **Question:** Does there exist $E' \subseteq E(G)$ with $|E'| = k$ such that every connected component of $G \setminus E'$ has at most $h$ vertices (equivalently, $G \setminus E'$ contains no tree on $h + 1$ vertices as a subgraph)?

Note that whenever $0 \le k \le |E(G)|$, requiring $|E'| = k$ is strictly equivalent to requiring $|E'| \le k$, because deleting additional arbitrary edges from $E(G) \setminus E'$ can only split connected components further and never increases the maximum component size.

Gaikwad and Maity proved that $\mathcal{T}_{h+1}$-Free Edge Deletion is fixed-parameter tractable ($\mathrm{FPT}$) parameterized by $\mathrm{vc}(G)$ (via partitioning the independent set into at most $2^{\mathrm{vc}(G)}$ twin classes and solving an integer linear program for each partition of the vertex cover) and admits an $O(hk)$-vertex, $O(h^2 k)$-edge polynomial kernel for the combined parameter $(h, k)$. We resolve their open question negatively:

> **Theorem 1 (No Polynomial Kernel in Vertex Cover).** *Unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$ (and the polynomial hierarchy collapses to its third level), $\mathcal{T}_{h+1}$-Free Edge Deletion parameterized by the vertex cover number $\mathrm{vc}(G)$ admits no polynomial kernel (and no polynomial compression), even when restricted to simple bipartite graphs. The result holds identically under both the exact-budget formulation $|E'| = k$ and the at-most formulation $|E'| \le k$.*

Our proof constructs an $\mathrm{OR}$-cross-composition (Bodlaender, Jansen, and Kratsch, *SIAM J. Discrete Math.* **28**(1):277–305, 2014, `doi:10.1137/120880240`) from $\mathrm{Clique}$ (NP-complete by Karp 1972, `doi:10.1007/978-1-4684-2001-2_9`) into $\mathcal{T}_{h+1}$-Free Edge Deletion on simple bipartite graphs with $\mathrm{vc}(G) = O(n + \log t)$.

### Proof Overview: Two-Hub Complementary Capacity Locking

A naive single-hub binary-selector cross-composition from $t = 2^\ell$ instances $(G_1, r), \dots, (G_t, r)$ of $\mathrm{Clique}$ on $V = [n]$ puts $2\ell + n$ vertices in the vertex cover $S = A \cup V$ and encodes each edge $e = \{u, w\} \in E(G_i)$ by an independent-set vertex $y_{i,e}$ adjacent to $T_i \cup \{u, w\}$. That naive attempt fails because the complement $A \setminus T_{i^*} = T_{t+1-i^*}$ sits in a second component $C_2$ alongside $V \setminus K$ and can absorb edge-checker vertices $y_{j, e'}$ to compensate for missing clique edges in $C_1$.

We eliminate this leakage completely using a **two-hub bipartite construction** with vertex cover $S = U_1 \uplus U_2 \uplus A \uplus V$ of size $8\ell + n + 20$:
1. **Twin hubs $U_1, U_2$ of size $D_{\mathrm{big}} = 3\ell + 10$** with dedicated private fillers $I_{U_1}, I_{U_2}$ ($N(z) = U_1$ and $N(z) = U_2$), and **two-hub anchor fillers** $I_x$ for every $x \in A \cup V$ with $N(z) = \{x\} \cup U_1 \cup U_2$. A short bilinear upper bound on the kept edges forces $U_1$ and $U_2$ into two distinct components $C_1 \neq C_2$ (without splitting or merging), and forces every $x \in A \cup V$ into $C_1 \cup C_2$ (creating a third component $C_3$ containing any $x \in A \cup V$ loses at least $W_x \gg E_Y$ edges on $I_x$).
2. **Exact complementary capacity locking:** We set the component size cap $h$ and filler counts so that $|S| + |I_{\mathrm{fill}}| = 2h - M$ (where $M = \binom{r}{2}$), with $C_1$'s intended fillers occupying $h - M$ vertices and $C_2$'s intended fillers occupying all $h$ vertices. Because $W_A = (n+2) W_V \gg E_Y$, the capacity constraints on $C_1$ and $C_2$ simultaneously force $|C_1 \cap A| = \ell$, $|C_1 \cap V| = r$, and $|C_1 \cap Y| + |C_2 \cap Y| \le M + L_{\mathrm{out}}$, where $L_{\mathrm{out}}$ counts displaced filler vertices.
3. **Asymmetric hub coupling for $Y$:** Each edge-checker vertex $y_{i,e} \in Y$ connects only to a smaller subset $U_1^{\mathrm{sub}} \subseteq U_1$ of size $D_{\mathrm{small}} = \ell + 3$ (plus $T_i \cup e$), giving total degree $2\ell + 5 < D_{\mathrm{big}} = 3\ell + 10$. Thus:
   - evicting any filler vertex to make an extra slot for $Y$ strictly loses at least $D_{\mathrm{big}} - (2\ell + 5) = \ell + 5 > 0$ edges;
   - placing any $y_{i,e}$ into $C_2$ instead of $C_1$ loses at least $D_{\mathrm{small}} = \ell + 3 > 0$ edges;
   - placing any imperfectly matched $y_{i,e}$ into $C_1$ loses at least $1$ edge.
   Hence reaching the kept-edge target $K^*$ forces $L_{\mathrm{out}} = L_{\mathrm{mis}} = 0$, $C_2 \cap Y = \emptyset$, and $M$ fully matched vertices $y_{i^*, e} \in C_1 \cap Y$, witnessing an $r$-clique in $G_{i^*}$.

---

## 2. Polynomial Equivalence Relation and Padding

Recall the standard NP-complete problem $\mathrm{Clique}$: given a simple undirected graph $H$ and a positive integer $r$, decide whether $H$ contains a clique of size $r$.

Define an equivalence relation $\mathcal{R}$ on $\Sigma^*$ as follows: two strings $x, y \in \Sigma^*$ satisfy $x \sim_{\mathcal{R}} y$ iff one of the following holds:
1. neither $x$ nor $y$ is a valid encoding of a $\mathrm{Clique}$ instance;
2. both $x$ and $y$ encode valid $\mathrm{Clique}$ instances $(H_1, r_1)$ and $(H_2, r_2)$ that are *trivial*, meaning $r_i \le 2$ or $r_i \ge |V(H_i)|$ for $i \in \{1, 2\}$;
3. both $x$ and $y$ encode valid *nontrivial* $\mathrm{Clique}$ instances $(H_1, r_1)$ and $(H_2, r_2)$ with $3 \le r_1 \le |V(H_1)| - 1$, $3 \le r_2 \le |V(H_2)| - 1$, $|V(H_1)| = |V(H_2)|$, and $r_1 = r_2$.

**Verification that $\mathcal{R}$ is a polynomial equivalence relation:** Testing $x \sim_{\mathcal{R}} y$ takes time polynomial in $|x| + |y|$. Restricted to strings of length at most $N$, every valid instance has $|V(H)| \le N$ and $r \le N$, so $\mathcal{R}$ partitions $\Sigma^{\le N}$ into at most $N^2 + 2 = O(N^2)$ equivalence classes.

Given $t \ge 1$ $\mathcal{R}$-equivalent strings $x_1, \dots, x_t$:
- **Malformed class:** Output the constant-size simple bipartite NO-instance $(P_3, k = 1, h = 1)$ of $\mathcal{T}_{h+1}$-Free Edge Deletion (where $P_3$ is the $3$-vertex path with $2$ edges: $h = 1$ requires deleting both edges, so $k = 1$ is a NO-instance under both $|E'| = k$ and $|E'| \le k$, with $0 < k < |E(P_3)|$ and $\mathrm{vc}(P_3) = 1$).
- **Trivial class ($r_i \le 2$ or $r_i \ge |V(H_i)|$):** Each instance $(H_i, r_i)$ is decidable in $O(|V(H_i)|^2)$ time ($r_i = 1$ iff $|V(H_i)| \ge 1$; $r_i = 2$ iff $|E(H_i)| \ge 1$; $r_i = |V(H_i)|$ iff $H_i$ is complete; $r_i > |V(H_i)|$ is always NO). If at least one $x_i$ is a YES-instance, output the constant-size simple bipartite YES-instance $(P_3, k = 1, h = 2)$ (deleting $1$ edge leaves $K_2 \uplus K_1$, every component of size $\le 2$, $|E'| = 1 = k$, $\mathrm{vc}(P_3) = 1$); otherwise output $(P_3, k = 1, h = 1)$.
- **Nontrivial class:** All $x_i$ encode simple graphs $G_1, \dots, G_t$ on $n \ge 4$ vertices with the same clique size $r$ satisfying $3 \le r \le n - 1$. Relabel every $V(G_i)$ to $[n] := \{1, \dots, n\}$. Set
  $$\ell := \max\big(1, \lceil \log_2 t \rceil\big), \qquad t' := 2^\ell \in \big[\max(t, 2),\, \max(2t, 2)\big].$$
  Pad the sequence to $t'$ instances $G_1, \dots, G_{t'}$ by repeating $G_1$ exactly $t' - t$ times. Clearly $\bigvee_{i=1}^{t'} [(G_i, r) \in \mathrm{Clique}] \iff \bigvee_{i=1}^{t} [(G_i, r) \in \mathrm{Clique}]$. We now construct an equivalent bipartite instance $(G, k, h)$ of $\mathcal{T}_{h+1}$-Free Edge Deletion from $(G_1, \dots, G_{t'}, n, r)$.

---

## 3. The Two-Hub Cross-Composition Construction

Fix $t' = 2^\ell$ ($\ell \ge 1$), $n \ge 4$, $3 \le r \le n - 1$, and graphs $G_1, \dots, G_{t'}$ on vertex set $V = [n]$. Set the exact integer parameters:
$$\begin{aligned}
M &:= \binom{r}{2} \ge 3, \\
D_{\mathrm{small}} &:= \ell + 3, & D_{\mathrm{big}} &:= 3\ell + 10, \\
s_S &:= 2 D_{\mathrm{big}} + 2\ell + n = 8\ell + n + 20, \\
Y_{\max} &:= t' \binom{n}{2}, & E_Y^{\max} &:= Y_{\max} \cdot (D_{\mathrm{small}} + \ell + 2) = t' \binom{n}{2} (2\ell + 5), \\
W_V &:= 10 E_Y^{\max} + 10 (M + s_S), & W_A &:= (n + 2) W_V, \\
f &:= 2\ell W_A + n W_V, & h &:= 4 f, \\
W_{U_1} &:= h - M - (D_{\mathrm{big}} + \ell + r) - \ell W_A - r W_V, \\
W_{U_2} &:= h - (D_{\mathrm{big}} + \ell + n - r) - \ell W_A - (n - r) W_V.
\end{aligned}$$

### Basic Parameter Checks

Since $n \ge 4$, $3 \le r \le n - 1$, and $\ell \ge 1$:
- $E_Y^{\max} \ge 2 \cdot 6 \cdot 7 = 84$, so $W_V > 10(M + s_S) > 0$.
- $f = \big(2\ell(n+2) + n\big) W_V \ge 16 W_V$.
- $\ell W_A + r W_V < f$, $\ell W_A + (n - r) W_V < f$, and $M + D_{\mathrm{big}} + \ell + n < M + s_S < \frac{1}{10} W_V < f$, so
  $$W_{U_1} > 4f - f - \frac{1}{10} W_V > 2f > s_S, \qquad W_{U_2} > 4f - f - \frac{1}{10} W_V > 2f > s_S.$$
- Let $N_{\mathrm{fill}} := W_{U_1} + W_{U_2} + f$. Summing the definitions of $W_{U_1}$ and $W_{U_2}$ gives the exact identity
  $$N_{\mathrm{fill}} + s_S = (W_{U_1} + \ell W_A + r W_V + D_{\mathrm{big}} + \ell + r) + (W_{U_2} + \ell W_A + (n - r) W_V + D_{\mathrm{big}} + \ell + n - r) = (h - M) + h = 2h - M.$$

### Graph $G = (S \uplus I, E)$

We construct a simple bipartite graph $G$ with bipartition $(S, I)$ as follows:

1. **Left side (vertex cover) $S = U_1 \uplus U_2 \uplus A \uplus V$** of size $|S| = s_S = 8\ell + n + 20$:
   - **Hub 1 ($U_1$):** $D_{\mathrm{big}}$ vertices, with a designated subset $U_1^{\mathrm{sub}} \subseteq U_1$ of size $D_{\mathrm{small}} = \ell + 3$.
   - **Hub 2 ($U_2$):** $D_{\mathrm{big}}$ vertices.
   - **Instance selector ($A$):** $2\ell$ vertices $A := \{a_{j, 0}, a_{j, 1} : j \in [\ell]\}$. For each $i \in [t']$, write the $\ell$-bit binary representation of $i - 1$ as $(b_1(i), \dots, b_\ell(i)) \in \{0, 1\}^\ell$, and define the $\ell$-element subset
     $$T_i := \{a_{j, b_j(i)} : j \in [\ell]\} \subseteq A.$$
     Notice that $T_1, \dots, T_{t'}$ are pairwise distinct $\ell$-element subsets of $A$.
   - **Vertex set ($V$):** $n$ vertices representing $[n]$.

2. **Right side (independent set) $I = I_{\mathrm{fill}} \uplus Y$**, where $I_{\mathrm{fill}} := I_{U_1} \uplus I_{U_2} \uplus I_F$ and $I_F := \biguplus_{x \in A \cup V} I_x$:
   - **Hub-1 fillers ($I_{U_1}$):** $W_{U_1}$ vertices, each adjacent to all of $U_1$ (degree $D_{\mathrm{big}}$).
   - **Hub-2 fillers ($I_{U_2}$):** $W_{U_2}$ vertices, each adjacent to all of $U_2$ (degree $D_{\mathrm{big}}$).
   - **Anchor fillers ($I_a$ for $a \in A$, $I_v$ for $v \in V$):** For each $a \in A$, $W_A$ vertices in $I_a$ each adjacent to $\{a\} \cup U_1 \cup U_2$ (degree $2 D_{\mathrm{big}} + 1$); for each $v \in V$, $W_V$ vertices in $I_v$ each adjacent to $\{v\} \cup U_1 \cup U_2$ (degree $2 D_{\mathrm{big}} + 1$). Note $|I_F| = 2\ell W_A + n W_V = f$ and $|I_{\mathrm{fill}}| = N_{\mathrm{fill}} = 2h - M - s_S$.
   - **Edge-checker vertices ($Y$):** For each $i \in [t']$ and each edge $e = \{u, w\} \in E(G_i)$, one vertex $y_{i, e} \in Y$ with neighborhood
     $$N_G(y_{i, e}) := U_1^{\mathrm{sub}} \cup T_i \cup \{u, w\} \qquad (\text{degree } D_{\mathrm{small}} + \ell + 2 = 2\ell + 5).$$
     Note $|Y| = \sum_{i=1}^{t'} |E(G_i)| \le Y_{\max}$, and the total number of edges of $G$ incident to $Y$ is
     $$E_Y := |Y| \cdot (D_{\mathrm{small}} + \ell + 2) \le E_Y^{\max}.$$

3. **Target kept edges and deletion budget:**
   Define the target kept-edge count and edge-deletion budget
   $$K^* := D_{\mathrm{big}} N_{\mathrm{fill}} + f + M (D_{\mathrm{small}} + \ell + 2), \qquad k := |E(G)| - K^*.$$
   Let us verify that $0 < k < |E(G)|$. The total edge count of $G$ is
   $$|E(G)| = D_{\mathrm{big}} (W_{U_1} + W_{U_2}) + (2 D_{\mathrm{big}} + 1) f + E_Y = D_{\mathrm{big}} N_{\mathrm{fill}} + (D_{\mathrm{big}} + 1) f + E_Y,$$
   so
   $$k = D_{\mathrm{big}} f + E_Y - M (D_{\mathrm{small}} + \ell + 2).$$
   Since $D_{\mathrm{big}} > D_{\mathrm{small}} + \ell + 2$, $f \ge 16 W_V > 160 M$, and $E_Y \ge 0$, we have $k > 0$. Since $K^* > 0$, we also have $k < |E(G)|$.

### Lemma 1 (Size, Runtime, and Exact Vertex Cover Number)

*The graph $G$ is simple and bipartite, is constructible in time $\mathrm{poly}(t + n)$, and has exact vertex cover number*
$$\mathrm{vc}(G) = |S| = 8\ell + n + 20 = O(n + \log t).$$

*Proof.* By construction $G$ has bipartition $(S, I)$ with no parallel edges or self-loops. Its vertex count is $|V(G)| = s_S + N_{\mathrm{fill}} + |Y| = 2h - M + |Y| = O(t' n^3 \log^2 t') = \mathrm{poly}(t, n)$ and its edge count is $|E(G)| \le |V(G)| \cdot s_S = O(t' n^4 \log^3 t') = \mathrm{poly}(t, n)$, so $(G, k, h)$ is built in time $\mathrm{poly}(t + n) = \mathrm{poly}\big(\sum_{i=1}^t |x_i|\big)$.

For $\mathrm{vc}(G)$, $S$ is a vertex cover so $\mathrm{vc}(G) \le |S|$. Conversely, every vertex of $U_1$ can be matched to a distinct vertex of $I_{U_1}$ (since $W_{U_1} > D_{\mathrm{big}}$), every vertex of $U_2$ to a distinct vertex of $I_{U_2}$ ($W_{U_2} > D_{\mathrm{big}}$), every $a \in A$ to a distinct vertex of $I_a$ ($W_A \ge 1$), and every $v \in V$ to a distinct vertex of $I_v$ ($W_V \ge 1$). Because $I_{U_1}, I_{U_2}, (I_a)_{a \in A}, (I_v)_{v \in V}$ are pairwise disjoint, this yields a matching in $G$ of size $|S|$, so $\mathrm{vc}(G) \ge |S|$. Thus $\mathrm{vc}(G) = |S| = 8\ell + n + 20$. $\square$

---

## 4. Correctness of the Cross-Composition

### Lemma 2 (Equivalence)

*The constructed instance $(G, k, h)$ is a YES-instance of $\mathcal{T}_{h+1}$-Free Edge Deletion (under $|E'| = k$, equivalently $|E'| \le k$) if and only if at least one of $(G_1, r), \dots, (G_{t'}, r)$ is a YES-instance of $\mathrm{Clique}$.*

*Proof.*

#### Forward Direction ($\Rightarrow$)

Suppose $G_{i^*}$ ($i^* \in [t']$) contains an $r$-clique $K \subseteq V$ ($|K| = r$). Let $Y^* := \{y_{i^*, e} : e \in E(G_{i^*}[K])\} \subseteq Y$, so $|Y^*| = \binom{r}{2} = M$. Partition $V(G)$ into:
$$\begin{aligned}
C_1 &:= U_1 \cup T_{i^*} \cup K \cup I_{U_1} \cup \bigcup_{a \in T_{i^*}} I_a \cup \bigcup_{v \in K} I_v \cup Y^*, \\
C_2 &:= U_2 \cup (A \setminus T_{i^*}) \cup (V \setminus K) \cup I_{U_2} \cup \bigcup_{a \in A \setminus T_{i^*}} I_a \cup \bigcup_{v \in V \setminus K} I_v,
\end{aligned}$$
together with one singleton part $\{y\}$ for each $y \in Y \setminus Y^*$. Check the part sizes:
- $|C_1| = (D_{\mathrm{big}} + \ell + r) + W_{U_1} + \ell W_A + r W_V + M = h$;
- $|C_2| = (D_{\mathrm{big}} + \ell + n - r) + W_{U_2} + \ell W_A + (n - r) W_V = h$;
- $|\{y\}| = 1 \le h$ for every $y \in Y \setminus Y^*$.

Let $E' \subseteq E(G)$ be the set of all edges of $G$ whose endpoints lie in different parts of this partition. Then every connected component of $G \setminus E'$ is contained in a single part and therefore has at most $h$ vertices. Because $G$ is bipartite between $S$ and $I$, we count the edges in $E(G) \setminus E'$ by summing over all vertices in $I$:
- each $z \in I_{U_1}$ lies in $C_1$ with $U_1 \subseteq C_1$, keeping $D_{\mathrm{big}}$ edges;
- each $z \in I_{U_2}$ lies in $C_2$ with $U_2 \subseteq C_2$, keeping $D_{\mathrm{big}}$ edges;
- each $z \in I_x$ ($x \in T_{i^*} \cup K$) lies in $C_1$ with $N_G(z) \cap C_1 = \{x\} \cup U_1$, keeping $D_{\mathrm{big}} + 1$ edges;
- each $z \in I_x$ ($x \in (A \setminus T_{i^*}) \cup (V \setminus K)$) lies in $C_2$ with $N_G(z) \cap C_2 = \{x\} \cup U_2$, keeping $D_{\mathrm{big}} + 1$ edges;
- each $y_{i^*, e} \in Y^*$ lies in $C_1$ with $N_G(y_{i^*, e}) = U_1^{\mathrm{sub}} \cup T_{i^*} \cup e \subseteq C_1$, keeping $D_{\mathrm{small}} + \ell + 2$ edges;
- each $y \in Y \setminus Y^*$ is isolated, keeping $0$ edges.

Thus $|E(G) \setminus E'| = D_{\mathrm{big}} N_{\mathrm{fill}} + f + M (D_{\mathrm{small}} + \ell + 2) = K^*$, so $|E'| = |E(G)| - K^* = k$. Hence $(G, k, h)$ is a YES-instance.

---

#### Backward Direction ($\Leftarrow$)

Suppose there exists $E' \subseteq E(G)$ with $|E'| \le k$ (in particular, $|E'| = k$) such that every connected component of $G \setminus E'$ has at most $h$ vertices. Let $\mathcal{C} = \{C_1, \dots, C_q\}$ be the connected components of $G \setminus E'$, so $|C_j| \le h$ for all $j \in [q]$ and the number of kept edges satisfies
$$K_{\mathrm{kept}} := |E(G) \setminus E'| \ge |E(G)| - k = K^* = D_{\mathrm{big}} N_{\mathrm{fill}} + f + M (D_{\mathrm{small}} + \ell + 2).$$

For each component $C_j$ ($j \in [q]$), define the exact nonnegative integers:
- $\alpha_j := |C_j \cap U_1|$ and $\beta_j := |C_j \cap U_2|$ (so $\sum_{j=1}^q \alpha_j = \sum_{j=1}^q \beta_j = D_{\mathrm{big}}$);
- $m^{(1)}_j := |C_j \cap I_{U_1}|$, $m^{(2)}_j := |C_j \cap I_{U_2}|$, $m^{(x)}_j := |C_j \cap I_x|$ for $x \in A \cup V$, and $m^{(F)}_j := |C_j \cap I_F| = \sum_{x \in A \cup V} m^{(x)}_j$;
- $p_j := m^{(1)}_j + m^{(F)}_j$ and $q_j := m^{(2)}_j + m^{(F)}_j$;
- $g_j := \sum_{x \in C_j \cap (A \cup V)} m^{(x)}_j$.

Because $G$ is bipartite between $S$ and $I$, every edge in $E(G) \setminus E'$ has both endpoints in some $C_j$ and is incident to a unique vertex in $C_j \cap (I_{U_1} \uplus I_{U_2} \uplus I_F \uplus Y)$. For each $z \in C_j \cap I_{U_1}$, $|N_G(z) \cap C_j| = \alpha_j$; for each $z \in C_j \cap I_{U_2}$, $|N_G(z) \cap C_j| = \beta_j$; and for each $z \in C_j \cap I_x$ ($x \in A \cup V$), $|N_G(z) \cap C_j| = \alpha_j + \beta_j + \mathbf{1}[x \in C_j]$. Letting $E_Y^{\mathrm{kept}} \le E_Y \le E_Y^{\max}$ be the number of kept edges incident to $Y$, we obtain the exact upper bound
$$K_{\mathrm{kept}} \le \sum_{j=1}^q \Big(\alpha_j m^{(1)}_j + \beta_j m^{(2)}_j + (\alpha_j + \beta_j) m^{(F)}_j + g_j\Big) + E_Y^{\mathrm{kept}} = B + G_{\mathrm{match}} + E_Y^{\mathrm{kept}},$$
where
$$B := \sum_{j=1}^q \alpha_j p_j + \sum_{j=1}^q \beta_j q_j, \qquad G_{\mathrm{match}} := \sum_{j=1}^q g_j = \sum_{x \in A \cup V} m^{(x)}_{\mathrm{comp}(x)} \le \sum_{x \in A \cup V} |I_x| = f,$$
and $\mathrm{comp}(x) \in [q]$ denotes the unique index $j$ with $x \in C_j$.

##### Step A: $U_1$ and $U_2$ lie intact in two distinct components

Pick $j_1 \in \arg\max_{j \in [q]} p_j$ and $j_2 \in \arg\max_{j \in [q]} q_j$. Then $B \le D_{\mathrm{big}}(p_{j_1} + q_{j_2})$.

*Claim A.1: $j_1 \neq j_2$.* Suppose for contradiction that $j_1 = j_2$. Then
$$p_{j_1} + q_{j_1} = \big(m^{(1)}_{j_1} + m^{(2)}_{j_1} + m^{(F)}_{j_1}\big) + m^{(F)}_{j_1} \le |C_{j_1}| + |I_F| \le h + f = 5f,$$
whereas $N_{\mathrm{fill}} = 2h - M - s_S = 8f - M - s_S$. Hence
$$K^* - K_{\mathrm{kept}} \ge D_{\mathrm{big}}(N_{\mathrm{fill}} - 5f) - E_Y^{\max} = D_{\mathrm{big}}(3f - M - s_S) - E_Y^{\max}.$$
Since $f \ge 16 W_V$, $M + s_S < \frac{1}{10} W_V$, $E_Y^{\max} < \frac{1}{10} W_V$, and $D_{\mathrm{big}} \ge 13$, we have $D_{\mathrm{big}}(3f - M - s_S) - E_Y^{\max} > 13 \cdot 47 W_V - W_V > 0$, contradicting $K_{\mathrm{kept}} \ge K^*$. Thus $j_1 \neq j_2$.

Relabel the components so that $j_1 = 1$ and $j_2 = 2$. Because $C_1$ and $C_2$ are disjoint, counting every vertex of $I_{\mathrm{fill}} = I_{U_1} \uplus I_{U_2} \uplus I_F$ yields the exact identity
$$L_{\mathrm{out}} := N_{\mathrm{fill}} - (p_1 + q_2) = m^{(2)}_1 + m^{(1)}_2 + \big|I_{\mathrm{fill}} \setminus (C_1 \cup C_2)\big| \ge 0. \tag{1}$$
From $K^* \le K_{\mathrm{kept}} \le D_{\mathrm{big}}(p_1 + q_2) + f + E_Y^{\mathrm{kept}}$, we obtain
$$D_{\mathrm{big}} L_{\mathrm{out}} \le E_Y^{\mathrm{kept}} - M(D_{\mathrm{small}} + \ell + 2) < E_Y^{\max} < \frac{1}{10} W_V, \qquad \text{hence } L_{\mathrm{out}} < \frac{1}{10 D_{\mathrm{big}}} W_V < \frac{1}{100} W_V.$$

Since $q_2 \le |C_2| \le h = 4f$, equation (1) gives
$$p_1 = N_{\mathrm{fill}} - q_2 - L_{\mathrm{out}} \ge (8f - M - s_S) - 4f - \frac{1}{100} W_V > 4f - W_V > 3.9 f,$$
and symmetrically $q_2 > 3.9 f$. On the other hand:
- for $j = 2$: $p_2 = m^{(1)}_2 + m^{(F)}_2 \le L_{\mathrm{out}} + f < f + \frac{1}{100} W_V < 1.01 f$;
- for every $j \ge 3$: $p_j = m^{(1)}_j + m^{(F)}_j \le |I_{\mathrm{fill}} \setminus (C_1 \cup C_2)| \le L_{\mathrm{out}} < \frac{1}{100} W_V < 0.01 f$.

Thus $p_1 - p_j > 2f$ for all $j \neq 1$, and symmetrically $q_2 - q_j > 2f$ for all $j \neq 2$.

*Claim A.2: $U_1 \subseteq C_1$ and $U_2 \subseteq C_2$.* Notice that
$$B = D_{\mathrm{big}}(p_1 + q_2) - \sum_{j \neq 1} \alpha_j (p_1 - p_j) - \sum_{j \neq 2} \beta_j (q_2 - q_j).$$
If $\sum_{j \neq 1} \alpha_j \ge 1$ or $\sum_{j \neq 2} \beta_j \ge 1$, then $B < D_{\mathrm{big}}(p_1 + q_2) - 2f \le D_{\mathrm{big}} N_{\mathrm{fill}} - 2f$, whence
$$K_{\mathrm{kept}} \le B + f + E_Y^{\max} < D_{\mathrm{big}} N_{\mathrm{fill}} - f + E_Y^{\max} < D_{\mathrm{big}} N_{\mathrm{fill}} < K^*$$
(as $f \ge 16 W_V > E_Y^{\max}$), a contradiction. Therefore $\alpha_1 = D_{\mathrm{big}}$ and $\beta_2 = D_{\mathrm{big}}$, i.e., $U_1 \subseteq C_1$ and $U_2 \subseteq C_2$.

##### Step B: $A \cup V \subseteq C_1 \cup C_2$, $|C_1 \cap A| = \ell$, and $|C_1 \cap V| = r$

By Claim A.2, $B = D_{\mathrm{big}}(p_1 + q_2) = D_{\mathrm{big}} N_{\mathrm{fill}} - D_{\mathrm{big}} L_{\mathrm{out}}$. Define
$$L_{\mathrm{mis}} := f - G_{\mathrm{match}} = \sum_{x \in A \cup V} \big|I_x \setminus C_{\mathrm{comp}(x)}\big| \ge 0.$$
Then $K^* \le K_{\mathrm{kept}} \le D_{\mathrm{big}} N_{\mathrm{fill}} + f - D_{\mathrm{big}} L_{\mathrm{out}} - L_{\mathrm{mis}} + E_Y^{\mathrm{kept}}$, which rearranges to
$$E_Y^{\mathrm{kept}} - D_{\mathrm{big}} L_{\mathrm{out}} - L_{\mathrm{mis}} \ge M (D_{\mathrm{small}} + \ell + 2). \tag{2}$$
In particular, since $E_Y^{\mathrm{kept}} \le E_Y^{\max}$ and $M(D_{\mathrm{small}} + \ell + 2) > 0$,
$$L_{\mathrm{out}} + L_{\mathrm{mis}} \le D_{\mathrm{big}} L_{\mathrm{out}} + L_{\mathrm{mis}} < E_Y^{\max} < \frac{1}{10} W_V. \tag{3}$$

*Claim B.1: $A \cup V \subseteq C_1 \cup C_2$.* Suppose some $x \in A \cup V$ lies in $C_j$ with $j \ge 3$. For each of the $W_x \ge W_V$ vertices $z \in I_x$, either $z \in C_j$ (so $z \in I_{\mathrm{fill}} \setminus (C_1 \cup C_2)$, contributing $+1$ to $L_{\mathrm{out}}$) or $z \notin C_j$ (so $z \in I_x \setminus C_{\mathrm{comp}(x)}$, contributing $+1$ to $L_{\mathrm{mis}}$). Hence $L_{\mathrm{out}} + L_{\mathrm{mis}} \ge W_x \ge W_V$, contradicting (3). Thus $A \cup V \subseteq C_1 \cup C_2$, and hence $S = (C_1 \cap S) \uplus (C_2 \cap S)$.

*Claim B.2: $|C_1 \cap A| = \ell$ and $|C_1 \cap V| = r$.* Write $c_A := |C_1 \cap A|$ and $c_V := |C_1 \cap V|$, so $|C_2 \cap A| = 2\ell - c_A$ and $|C_2 \cap V| = n - c_V$. From (1) and the definition of $L_{\mathrm{mis}}$:
$$\begin{aligned}
m^{(1)}_1 &= W_{U_1} - m^{(1)}_2 - |I_{U_1} \setminus (C_1 \cup C_2)| \ge W_{U_1} - L_{\mathrm{out}}, \\
m^{(F)}_1 &\ge \sum_{x \in C_1 \cap (A \cup V)} m^{(x)}_1 = \sum_{x \in C_1 \cap (A \cup V)} \big(|I_x| - |I_x \setminus C_1|\big) \ge c_A W_A + c_V W_V - L_{\mathrm{mis}}.
\end{aligned}$$
Since $|C_1| \ge |C_1 \cap S| + m^{(1)}_1 + m^{(F)}_1$ and $|C_1| \le h = (D_{\mathrm{big}} + \ell + r) + W_{U_1} + \ell W_A + r W_V + M$, subtracting gives
$$(c_A - \ell)(W_A + 1) + (c_V - r)(W_V + 1) \le M + L_{\mathrm{out}} + L_{\mathrm{mis}} < M + E_Y^{\max} < \frac{1}{5} W_V, \tag{4}$$
where $M + E_Y^{\max} < \frac{1}{5} W_V = 2 E_Y^{\max} + 2(M + s_S)$. Symmetrically, using $m^{(2)}_2 \ge W_{U_2} - L_{\mathrm{out}}$, $m^{(F)}_2 \ge (2\ell - c_A) W_A + (n - c_V) W_V - L_{\mathrm{mis}}$, and $|C_2| \le h = (D_{\mathrm{big}} + \ell + n - r) + W_{U_2} + \ell W_A + (n - r) W_V$:
$$(\ell - c_A)(W_A + 1) + (r - c_V)(W_V + 1) \le L_{\mathrm{out}} + L_{\mathrm{mis}} < \frac{1}{10} W_V. \tag{5}$$

Recall $W_A = (n + 2) W_V$ and $3 \le r \le n - 1$:
- If $c_A \ge \ell + 1$, the left-hand side of (4) is at least $(W_A + 1) - r(W_V + 1) = (n + 2 - r) W_V - (r - 1) \ge 3 W_V - s_S > 2.9 W_V > \frac{1}{5} W_V$, contradicting (4).
- If $c_A \le \ell - 1$, the left-hand side of (5) is at least $(W_A + 1) - (n - r)(W_V + 1) = (r + 2) W_V - (n - r - 1) \ge 5 W_V - s_S > 4.9 W_V > \frac{1}{10} W_V$, contradicting (5).

Hence $c_A = \ell$. Substituting $c_A = \ell$ into (4) and (5) yields $(c_V - r)(W_V + 1) < \frac{1}{5} W_V < W_V + 1$ (so $c_V \le r$) and $(r - c_V)(W_V + 1) < \frac{1}{10} W_V < W_V + 1$ (so $c_V \ge r$). Therefore $c_V = r$.

##### Step C: Zero leakage and $r$-clique extraction

Let $y_1 := |C_1 \cap Y|$ and $y_2 := |C_2 \cap Y|$. Because $S \subseteq C_1 \cup C_2$ and $|C_1| \le h$, $|C_2| \le h$:
$$s_S + \big|I_{\mathrm{fill}} \cap (C_1 \cup C_2)\big| + y_1 + y_2 = |C_1| + |C_2| \le 2h.$$
Using $s_S + N_{\mathrm{fill}} = 2h - M$ and $|I_{\mathrm{fill}} \setminus (C_1 \cup C_2)| \le L_{\mathrm{out}}$ (from (1)), we obtain
$$y_1 + y_2 \le M + \big|I_{\mathrm{fill}} \setminus (C_1 \cup C_2)\big| \le M + L_{\mathrm{out}}. \tag{6}$$

Now bound $E_Y^{\mathrm{kept}}$ by partitioning $Y$:
- Every $y \in Y \setminus (C_1 \cup C_2)$ lies in a component $C_j$ ($j \ge 3$) disjoint from $S$, hence keeps $0$ edges.
- Every $y \in C_2 \cap Y$ has $U_1^{\mathrm{sub}} \cap C_2 = \emptyset$ (since $U_1^{\mathrm{sub}} \subseteq U_1 \subseteq C_1$), hence keeps at most $|N_G(y) \setminus U_1^{\mathrm{sub}}| = \ell + 2$ edges.
- Partition $C_1 \cap Y$ into the $y_1^{\mathrm{full}}$ vertices whose entire neighborhood lies in $C_1$ (keeping at most $D_{\mathrm{small}} + \ell + 2$ edges each) and the remaining $y_1^{\mathrm{part}} := y_1 - y_1^{\mathrm{full}}$ vertices missing at least one neighbor in $C_1$ (keeping at most $D_{\mathrm{small}} + \ell + 1$ edges each).

Combining these bounds with (6):
$$\begin{aligned}
E_Y^{\mathrm{kept}} &\le y_1^{\mathrm{full}}(D_{\mathrm{small}} + \ell + 2) + y_1^{\mathrm{part}}(D_{\mathrm{small}} + \ell + 1) + y_2(\ell + 2) \\
&= (y_1 + y_2)(D_{\mathrm{small}} + \ell + 2) - y_1^{\mathrm{part}} - D_{\mathrm{small}} y_2 \\
&\le (M + L_{\mathrm{out}})(D_{\mathrm{small}} + \ell + 2) - y_1^{\mathrm{part}} - D_{\mathrm{small}} y_2.
\end{aligned}$$
Substituting this inequality into (2) and canceling $M(D_{\mathrm{small}} + \ell + 2)$ from both sides yields
$$\big(D_{\mathrm{big}} - (D_{\mathrm{small}} + \ell + 2)\big) L_{\mathrm{out}} + L_{\mathrm{mis}} + y_1^{\mathrm{part}} + D_{\mathrm{small}} y_2 \le 0.$$
Because $D_{\mathrm{big}} - (D_{\mathrm{small}} + \ell + 2) = (3\ell + 10) - (2\ell + 5) = \ell + 5 > 0$ and $D_{\mathrm{small}} = \ell + 3 > 0$, every term on the left-hand side is nonnegative with strictly positive coefficient. Hence
$$L_{\mathrm{out}} = L_{\mathrm{mis}} = y_1^{\mathrm{part}} = y_2 = 0,$$
and equality holds in (6), giving $y_1^{\mathrm{full}} = y_1 = M$.

Thus there exist $M = \binom{r}{2} \ge 3$ distinct vertices $y_{i_1, e_1}, \dots, y_{i_M, e_M} \in C_1 \cap Y$ such that $T_{i_s} \cup e_s \subseteq C_1$ for every $s \in [M]$. Because $|C_1 \cap A| = \ell = |T_{i_s}|$ for every $s$, we have $T_{i_s} = C_1 \cap A$ for all $s \in [M]$. Since $T_1, \dots, T_{t'}$ are pairwise distinct subsets of $A$, all $M$ vertices share the same instance index $i^* := i_1 = \dots = i_M \in [t']$. Consequently, $e_1, \dots, e_M$ are $\binom{r}{2}$ distinct edges of $G_{i^*}$ all having both endpoints in $K := C_1 \cap V$. As $|K| = r$, $K$ is an $r$-clique in $G_{i^*}$, so $(G_{i^*}, r)$ is a YES-instance of $\mathrm{Clique}$. $\square$

---

## 5. Proof of Theorem 1

By Section 2, Lemma 1, and Lemma 2, the NP-complete problem $\mathrm{Clique}$ (Karp 1972, `doi:10.1007/978-1-4684-2001-2_9`) $\mathrm{OR}$-cross-composes into $\mathcal{T}_{h+1}$-Free Edge Deletion on simple bipartite graphs parameterized by $\mathrm{vc}(G) = O(n + \log t)$, under both $|E'| = k$ and $|E'| \le k$. By the Cross-Composition Theorem of Bodlaender, Jansen, and Kratsch (*SIAM J. Discrete Math.* **28**(1):277–305, 2014, `doi:10.1137/120880240`), $\mathcal{T}_{h+1}$-Free Edge Deletion parameterized by $\mathrm{vc}(G)$ admits no polynomial kernel (and no polynomial compression) unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$ and the polynomial hierarchy collapses to its third level. $\square$

---

## 6. Independent Machine Verification

The standalone Python verifier [verify.py](verify.py) (strictly checked by AST for zero floating-point literals, zero `float`/`Decimal`/`Fraction` names, and zero true-division `/` operators, with deterministic canonical ordering and `random_seed=0` for Z3) validates the construction and proof end-to-end:
1. **Exact inequality sweep:** Verifies all parameter and proof inequalities of Section 3 and Lemma 2 (Steps A–C) in exact integer arithmetic across all $\ell \in \{1, \dots, 8\}$, $n \in \{4, \dots, 16\}$, $3 \le r \le n - 1$.
2. **Literal full-graph instantiation, BFS, and exact vertex cover:** Instantiates the literal unscaled bipartite graph $G$ (`152,326` vertices for $t = 2, n = 4, r = 3$), verifies simplicity and bipartiteness, certifies $\mathrm{vc}(G) = |S| = 32$ via an explicit matching of size $|S|$, verifies the forward YES witness deletes literally $k$ edges with all BFS components of size $\le h$, and brute-forces the constant-size simple bipartite fallback gadgets $(P_3, 1, 2)$ and $(P_3, 1, 1)$.
3. **Adversarial exact Z3 integer optimization (`QF_LIA`):** Solves $\mathcal{T}_{h+1}$-Free Edge Deletion **directly** on the exact unscaled twin-class representation of $G$ across **11 YES and NO multi-instance suites** (including extreme Turán $C_2$-leakage traps $(K_{2,2}, K_{2,2})$, four distinct $K_{2,2}$ copies at $t = 4$, empty graphs $Y = \emptyset$, odd-$t$ power-of-$2$ padding $t = 3 \to 4$, $(K_{2,3}, K_{2,3})$ at $n = 5, r = 3$, and $(T(5, 3), T(5, 3))$ at $n = 5, r = 4$ where every $4$-subset has $5 = M - 1$ edges), confirming exact equivalence (`kept >= K*` is `SAT` iff some $G_i$ has an $r$-clique, `kept >= K* + 1` is `UNSAT` on YES-instances, and `kept >= K*` is `UNSAT` on NO-instances — plus 2 exact bit-linearized `QF_LIA` checks proving arbitrary splits and merges of $U_1$ and $U_2$ across 4 components are `UNSAT`).

Running `.venv/bin/python -B -W error -u targets/gaikwad-2102.06068-th1-ed-vc-polykernel/verify.py` exits with code `0`.

---

## 7. Scope and Literature Notes

- **Scope:** Theorem 1 answers Gaikwad and Maity's verbatim open question (`arXiv:2102.06068v1`, Section 6, line 793) for $\mathcal{T}_{h+1}$-Free Edge Deletion parameterized by $\mathrm{vc}(G)$, where both $k$ and $h$ are part of the input (matching the problem box on lines 158–167 of `main.tex`).
- **What is not established:** In our cross-composition, $h = \Theta(t n^3 \log^2 t)$ grows polynomially with $t$. Whether $\mathcal{T}_{h+1}$-Free Edge Deletion admits a polynomial kernel for the *combined* parameter $\mathrm{vc}(G) + h$ (or for a fixed constant $h \ge 3$, noting that $h = 1$ is trivial and $h = 2$ reduces to maximum matching in polynomial time) is left open.
- **Primary source disclosure:** Definitions and the verbatim open question were verified directly against `arXiv:2102.06068v1` (`main.tex`, lines 158–167, 665–750, and 790–801; no separate journal version is listed on arXiv). Related foundational work includes Enright and Meeks (*Algorithmica* **80**(6):1857–1889, 2018, `doi:10.1007/s00453-017-0311-7`).
