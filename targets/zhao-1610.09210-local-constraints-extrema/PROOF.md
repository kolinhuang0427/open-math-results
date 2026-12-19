# Disproof of Yufei Zhao's Conjecture "Local Constraints Imply Bounded Extrema"

## 1. Statement and Main Result

We refute the following conjecture from Yufei Zhao, *"Extremal regular graphs: independent sets and graph homomorphisms"*, `arXiv:1610.09210v2` (10 Apr 2017; published in *Amer. Math. Monthly* **124**(9):827–843, 2017), Section 9 (`extremal_regular.tex`, L1264–1269; Conjecture 9.6 in the published article). Following Section 2 of the paper (`extremal_regular.tex`, L284), all graphs $G$ are finite, nonempty, simple graphs (no loops or parallel edges), $v(G) := |V(G)|$, and $i(G) := |\mathcal{I}(G)|$ denotes the number of independent sets of $G$.

> **Conjecture (Zhao, 2017 — Local constraints imply bounded extrema).**
> Let $d \ge 3$ be an integer and $\mathcal{F}$ be a finite list of graphs. Let $\mathcal{G}_d(\mathcal{F})$ denote the set of finite $d$-regular graphs that do not contain any element of $\mathcal{F}$ as an induced subgraph. Then there exist $G_{\min}, G_{\max} \in \mathcal{G}_d(\mathcal{F})$ such that for all $G \in \mathcal{G}_d(\mathcal{F})$,
> $$i(G_{\min})^{1/v(G_{\min})} \;\le\; i(G)^{1/v(G)} \;\le\; i(G_{\max})^{1/v(G_{\max})}.$$

**Main Theorem (Disproof).** *For $d = 3$, there exists an explicit finite list $\mathcal{F}$ of simple graphs such that $\mathcal{G}_3(\mathcal{F})$ is infinite (in particular, nonempty) and*
$$\beta \;:=\; \inf_{G \in \mathcal{G}_3(\mathcal{F})} i(G)^{1/v(G)}$$
*is not attained by any finite graph $G \in \mathcal{G}_3(\mathcal{F})$: every $G \in \mathcal{G}_3(\mathcal{F})$ satisfies the strict inequality $i(G)^{1/v(G)} > \beta$, while an explicit sequence $G_N \in \mathcal{G}_3(\mathcal{F})$ satisfies $\lim_{N \to \infty} i(G_N)^{1/v(G_N)} = \beta$. Consequently, no $G_{\min} \in \mathcal{G}_3(\mathcal{F})$ exists, and Zhao's conjecture is false.*

### Proof Overview

1. **Neutral-tag encoding of aperiodic Wang tiles (§2–§3).** Fix any finite aperiodic Wang tile set $\mathcal{T}$ with $|\mathcal{T}| \le 16$—for instance, the $11$-tile set of Jeandel and Rao (*Adv. Comb.* 2021, Paper No. 1, `arXiv:1506.06492`) or the $13$-tile set of Culik (*Discrete Math.* **160**, 1996, 245–251). We encode each tile $t \in \mathcal{T}$ into a $3$-regular-except-4-ports graph $B(t)$ built on a common $8$-cycle skeleton with pendant tags. Using an explicit $8$-vertex asymmetric $2$-port gadget $U$ whose $2 \times 2$ independent-set transfer matrix $T(U) = \begin{pmatrix} 16 & 8 \\ 8 & 3 \end{pmatrix}$ is symmetric, we construct $2^k$ pairwise non-isomorphic rooted tags of identical vertex count $8k + 5$ and identical independent-set signature. Consequently, the partition function $i(G)$ of any tiled graph is completely independent of the tile assignment $\tau$ (zero tile-frequency discrepancy) and reduces to a $D_4$-symmetric vertex-weighted skeleton.
2. **Local-to-global classification (§4).** Defining $\mathcal{F}$ to forbid all graphs on at most $1 + 3(2^R - 1)$ vertices ($R = 50$) that do not occur as induced subgraphs of valid capped rectangular tilings $G([1, W] \times [1, H], \tau)$ ($W, H \ge 2$), an intrinsic short-cycle dichotomy (every pendant vertex lies on a cycle of length $\le 5$; no core vertex lies on a cycle of length $\le 7$) and a local degree-saturation lemma force every connected $G \in \mathcal{G}_3(\mathcal{F})$ to be either a capped rectangle $P_W \times P_H$, a capped horizontal cylinder $C_p \times P_H$, or a capped vertical cylinder $P_W \times C_q$. Cap-free tori are ruled out because commuting tile-step bijections on a finite set would generate a doubly periodic tiling of $\mathbb{Z}^2$, contradicting the aperiodicity of $\mathcal{T}$.
3. **Reflection positivity and strict boundary gain (§5–§6).** By midline reflection symmetry of the weighted tile skeleton and strict positive definiteness of the length-$2$ bridge matrix $M = \begin{pmatrix} 15 & 9 \\ 9 & 9 \end{pmatrix}$, every cyclic row transfer matrix $K_p$ of the canonical torus $T_{p, q}$ is real symmetric positive semidefinite. Elementary Schatten-$q$ monotonicity implies that $a(p, q) := i(T_{p, q})^{1/(p q v_{\text{cell}})}$ is non-increasing in both $p$ and $q$, so $\beta := \inf_{p,q \ge 1} a(p,q) = \lim_{N \to \infty} a(N, N) \le a(1, 1)$. Choosing boundary caps $A$ made from five $K_{3,3}^-$ blocks (whose independent-set density exceeds $a(1, 1)$), a single exact integer inequality verified by pure integer arithmetic shows that replacing wrap-around bridges of a torus by boundary caps strictly increases $i(G)^{1/v(G)}$ above $\beta$ for every rectangle and cylinder, while $N \times N$ capped rectangles extracted from a full-plane tiling converge down to $\beta$.

---

## 2. Primitive Gadgets and Neutral Rooted Tags

Throughout, $W := \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$ denotes the single-edge hard-core transfer matrix (row/column indices $0, 1 \in \{0, 1\}$ indicate exclusion/inclusion in an independent set). For a graph $H$ with a designated root vertex $r \in V(H)$, we write $N_H[r] := \{r\} \cup N_H(r)$ for its closed neighborhood and define its rooted independent-set vector
$$z(H, r) \;:=\; \begin{pmatrix} i(H - r) \\ i(H - N_H[r]) \end{pmatrix},$$
so that $i(H) = i(H - r) + i(H - N_H[r])$. Whenever $(H, r)$ is attached as a pendant to a host vertex $u$ via a single bridge edge $(u, r)$, summing over independent sets of $H$ multiplies any independent set of the host graph by $i(H)$ if $u \notin I$ and by $i(H - r)$ if $u \in I$.

For a graph $H$ with two distinct designated port vertices $p_{\text{in}}, p_{\text{out}} \in V(H)$, its $2 \times 2$ transfer matrix $T(H)$ has $(a, b)$-entry ($a, b \in \{0, 1\}$) equal to the number of independent sets $I \in \mathcal{I}(H)$ satisfying $\mathbf{1}_{p_{\text{in}} \in I} = a$ and $\mathbf{1}_{p_{\text{out}} \in I} = b$.

We define four explicit simple primitive graphs:

1. **Balancer / tag-endcap $Q$ ($5$ vertices, $7$ edges).**
   $V(Q) = \{0, 1, 2, 3, 4\}$, $E(Q) = \{(0,3),(0,4),(1,2),(1,3),(1,4),(2,3),(2,4)\}$, root $r_Q = 0$.
   - Degrees: $\deg_Q(0) = 2$; $\deg_Q(v) = 3$ for $v \in \{1,2,3,4\}$.
   - $2$-edge-connected: $0\text{--}3\text{--}1\text{--}2\text{--}4\text{--}0$ is a Hamiltonian cycle.
   - Short cycles ($\le 4$): cycles $0\text{--}3\text{--}1\text{--}4\text{--}0$, $1\text{--}2\text{--}3\text{--}1$, and $1\text{--}2\text{--}4\text{--}1$ cover all $5$ vertices.
   - Depth from $r_Q$: $\max_{v \in V(Q)} \mathrm{dist}_Q(0, v) = 2$.
   - Independent sets: $Q - 0 \cong K_4^-$ on $\{1,2,3,4\}$ (missing $(3,4)$) has $6$ independent sets ($\emptyset, \{1\}, \{2\}, \{3\}, \{4\}, \{3,4\}$), and $Q - N_Q[0] \cong K_2$ on $\{1,2\}$ has $3$ independent sets. Hence $z(Q, 0) = (6, 3)^T$ and $i(Q) = 9$.

2. **Asymmetric symmetric-transfer $2$-port gadget $U$ ($8$ vertices, $11$ edges).**
   $V(U) = \{0, 1, 2, 3, 4, 5, 6, 7\}$, ports $p_{\text{in}} = 0$, $p_{\text{out}} = 1$, and
   $$E(U) = \{(0,2),(0,7),(1,3),(1,5),(2,3),(2,5),(3,6),(4,5),(4,6),(4,7),(6,7)\}.$$
   - Degrees: $\deg_U(0) = \deg_U(1) = 2$; $\deg_U(v) = 3$ for $v \in \{2,3,4,5,6,7\}$.
   - $2$-edge-connected: $0\text{--}2\text{--}3\text{--}1\text{--}5\text{--}4\text{--}6\text{--}7\text{--}0$ is a Hamiltonian cycle.
   - Short cycles ($\le 5$): cycles $4\text{--}6\text{--}7\text{--}4$ ($C_3$), $1\text{--}3\text{--}2\text{--}5\text{--}1$ ($C_4$), and $0\text{--}2\text{--}3\text{--}6\text{--}7\text{--}0$ ($C_5$) cover all $8$ vertices.
   - Distances: $\mathrm{dist}_U(0, 1) = 3$, and $\max_v \mathrm{dist}_U(0, v) = \max_v \mathrm{dist}_U(1, v) = 3$.
   - **Asymmetry:** Each of $0, 1, 2, 3, 5$ has an independent neighborhood in $U$ ($N_U(0)=\{2,7\}$, $N_U(1)=\{3,5\}$, $N_U(2)=\{0,3,5\}$, $N_U(3)=\{1,2,6\}$, $N_U(5)=\{1,2,4\}$), so $\{4, 6, 7\}$ is the *unique* triangle in $U$. Vertex $p_{\text{in}} = 0$ is adjacent to $7 \in \{4, 6, 7\}$, whereas $N_U(p_{\text{out}}) = \{3, 5\}$ is disjoint from $\{4, 6, 7\}$. Hence no graph automorphism of $U$ maps $p_{\text{in}}$ to $p_{\text{out}}$.
   - **Exact symmetric transfer matrix:**
     - $(1, 1)$: $0, 1 \in I$ forbids $\{2, 3, 5, 7\}$, leaving $K_2$ on $\{4, 6\}$, so $T_{1,1}(U) = i(K_2) = 3$.
     - $(1, 0)$: $0 \in I, 1 \notin I$ forbids $\{2, 7\}$, leaving the $4$-vertex path $3\text{--}6\text{--}4\text{--}5$, so $T_{1,0}(U) = i(P_4) = 8$.
     - $(0, 1)$: $0 \notin I, 1 \in I$ forbids $\{3, 5\}$, leaving the isolated vertex $\{2\}$ plus the triangle $\{4, 6, 7\}$, so $T_{0,1}(U) = i(K_1 \sqcup K_3) = 2 \cdot 4 = 8$.
     - $(0, 0)$: on $\{2, 3, 4, 5, 6, 7\}$, setting $2 \in I$ forbids $\{3, 5\}$ and leaves triangle $\{4, 6, 7\}$ ($4$ sets); setting $2 \notin I$ leaves triangle $\{4, 6, 7\}$ with pendant leaves $3$ on $6$ and $5$ on $4$ ($4 + 2 + 2 + 4 = 12$ sets, by conditioning on which vertex of $\{4,6,7\}$, if any, is in $I$). Thus $T_{0,0}(U) = 4 + 12 = 16$.

     Hence
     $$T(U) \;=\; \begin{pmatrix} 16 & 8 \\ 8 & 3 \end{pmatrix} \;=\; T(U)^T.$$

3. **Cap block $K_{3,3}^-$ ($6$ vertices, $8$ edges).**
   Complete bipartite graph between $\{0, 2, 3\}$ and $\{1, 4, 5\}$ minus edge $(0, 1)$, with ports $p_{\text{in}} = 0$, $p_{\text{out}} = 1$.
   - Degrees: $\deg(0) = \deg(1) = 2$; all other vertices have degree $3$.
   - $2$-edge-connected: $0\text{--}4\text{--}2\text{--}1\text{--}3\text{--}5\text{--}0$ is a Hamiltonian cycle.
   - Short cycles ($\le 4$): cycles $0\text{--}4\text{--}2\text{--}5\text{--}0$ and $1\text{--}2\text{--}4\text{--}3\text{--}1$ cover all $6$ vertices.
   - Distances: $\mathrm{dist}(0, 1) = 3$, $\max_v \mathrm{dist}(0, v) = 3$.
   - Transfer matrix: $T_{0,0} = i(K_{2,2}) = 7$, $T_{1,0} = T_{0,1} = 2^2 = 4$, $T_{1,1} = 1$, i.e., $T(K_{3,3}^-) = \begin{pmatrix} 7 & 4 \\ 4 & 1 \end{pmatrix}$.

4. **Cap endcap $E_{\text{cap}}$ ($7$ vertices, $10$ edges).**
   $K_{3,3}$ between $\{1, 2, 3\}$ and $\{4, 5, 6\}$ with edge $(1, 4)$ subdivided by root $r_{\text{end}} = 0$ (edges $(0, 1)$ and $(0, 4)$).
   - Degrees: $\deg(0) = 2$; all other vertices have degree $3$.
   - $2$-edge-connected: $0\text{--}1\text{--}5\text{--}2\text{--}6\text{--}3\text{--}4\text{--}0$ is a Hamiltonian cycle.
   - Short cycles ($\le 5$): cycles $0\text{--}1\text{--}5\text{--}2\text{--}4\text{--}0$ ($C_5$) and $2\text{--}5\text{--}3\text{--}6\text{--}2$ ($C_4$) cover all $7$ vertices.
   - Depth from $0$: $\max_v \mathrm{dist}(0, v) = 2$.
   - Independent sets: $E_{\text{cap}} - 0 \cong K_{3,3}^-$ has $i(K_{3,3}^-) = 7 + 4 + 4 + 1 = 16$, and $E_{\text{cap}} - N[0] \cong K_{2,2}$ on $\{2,3\} \times \{5,6\}$ has $i(K_{2,2}) = 7$. Thus $z(E_{\text{cap}}, 0) = (16, 7)^T$ and $i(E_{\text{cap}}) = 23$.

### Neutral Rooted Tags

For any integer $k \ge 1$ and any bitstring $\sigma = (\sigma_1, \dots, \sigma_k) \in \{0, 1\}^k$, define the rooted graph $(M_\sigma, r_\sigma)$ by taking $k$ disjoint copies $U^{(1)}, \dots, U^{(k)}$ of $U$ and one disjoint copy of $Q$, setting
$$(a_j, b_j) := \begin{cases} (p_{\text{in}}^{(j)}, p_{\text{out}}^{(j)}) & \text{if } \sigma_j = 0, \\ (p_{\text{out}}^{(j)}, p_{\text{in}}^{(j)}) & \text{if } \sigma_j = 1, \end{cases}$$
adding the $k$ edges $(b_1, a_2), \dots, (b_{k-1}, a_k), (b_k, r_Q)$, and taking root $r_\sigma := a_1$.

**Lemma 1 (Neutrality and non-isomorphism of rooted tags).** *For every $k \ge 1$ and every $\sigma \in \{0, 1\}^k$:*
1. *$M_\sigma$ is a simple graph on $8k + 5$ vertices with $\deg_{M_\sigma}(r_\sigma) = 2$ and $\deg_{M_\sigma}(v) = 3$ for all $v \neq r_\sigma$.*
2. *Every vertex of $M_\sigma$ lies on a cycle of length $\le 5$, and $\max_{v \in V(M_\sigma)} \mathrm{dist}_{M_\sigma}(r_\sigma, v) = 4k + 2$ (depth $4k + 3$ from a host attachment vertex).*
3. *The rooted independent-set vector $z(M_\sigma, r_\sigma) = (T(U) W)^k (6, 3)^T$ is independent of $\sigma$. In particular:*
   - *for $k = 2$ ($21$ vertices, depth $11$): $i(M_\sigma) = 8{,}880$ and $i(M_\sigma - r_\sigma) = 6{,}048$ for all $4$ strings $\sigma \in \{0, 1\}^2$;*
   - *for $k = 4$ ($37$ vertices, depth $19$): $i(M_\sigma) = 8{,}806{,}656$ and $i(M_\sigma - r_\sigma) = 5{,}998{,}080$ for all $16$ strings $\sigma \in \{0, 1\}^4$.*
4. *All $2^k$ rooted graphs $(M_\sigma, r_\sigma)$ ($\sigma \in \{0, 1\}^k$) are pairwise non-isomorphic.*

*Proof.* Claims (1) and (2) are immediate from the corresponding properties of $U$ and $Q$ (each block $U^{(j)}$ advances the distance by $\mathrm{dist}_U(a_j, b_j) + 1 = 4$, and $Q$ has depth $2$ from $r_Q$, giving $4k + 2$). For (3), induct on $k$: the base $k = 0$ is $z(Q, r_Q) = (6, 3)^T$. In the step from $k - 1$ to $k$, deleting the first copy $U^{(1)}$ leaves the suffix $M'$ rooted at $a_2$ (or $r_Q$ if $k = 1$), connected to $b_1$ by the single edge $(b_1, a_2)$. Summing over $a_2$ and $U^{(1)} \setminus \{a_1\}$ gives $z(M_\sigma, r_\sigma) = T_{\sigma_1}(U) W z(M', a_2)$, where $T_0(U) = T(U)$ and $T_1(U) = T(U)^T$. Since $T(U) = T(U)^T$, both orientations multiply by the exact same matrix $T(U) W = \begin{pmatrix} 24 & 16 \\ 11 & 8 \end{pmatrix}$. Direct matrix multiplication yields $(T(U) W)^2 (6, 3)^T = (6048, 2832)^T$ (sum $8880$) and $(T(U) W)^4 (6, 3)^T = (5998080, 2808576)^T$ (sum $8806656$).

For (4), since $U$ and $Q$ are $2$-edge-connected, the cut-edges of $M_\sigma$ are precisely the $k$ connecting edges $(b_1, a_2), \dots, (b_k, r_Q)$, and its $2$-edge-connected components form a unique path $U^{(1)}\text{--}\cdots\text{--}U^{(k)}\text{--}Q$ starting at the block containing $r_\sigma$. Any rooted isomorphism $\psi : (M_\sigma, r_\sigma) \xrightarrow{\sim} (M_{\sigma'}, r_{\sigma'})$ must preserve cut-edges and $2$-edge-connected components in path order, hence restricts for each $j \in \{1, \dots, k\}$ to a graph isomorphism $\psi_j : U^{(j)} \xrightarrow{\sim} (U')^{(j)}$ sending the entry port $a_j$ to $a'_j$. Because $p_{\text{in}}$ has a neighbor in the unique triangle of $U$ while $p_{\text{out}}$ does not, $\sigma_j = \sigma'_j$ for every $j$, so $\sigma = \sigma'$. $\square$

---

## 3. Tile Gadgets, Boundary Caps, Model Family $\mathcal{M}$, and Forbidden Set $\mathcal{F}$

Fix a finite aperiodic Wang tile set $\mathcal{T}$ with $|\mathcal{T}| \le 16$ (for concreteness, Jeandel–Rao's $11$-tile set or Culik's $13$-tile set) and an injection $\sigma : \mathcal{T} \hookrightarrow \{0, 1\}^4$. Each tile $t \in \mathcal{T}$ carries four edge colors $(\mathrm{north}(t), \mathrm{east}(t), \mathrm{south}(t), \mathrm{west}(t))$.

### Construction of Tile $B(t)$, Bridge $E_{\text{br}}$, and Cap $A$

- **Bulk tile gadget $B(t)$ ($v_B = 244$ vertices).**
  Start with an $8$-cycle $C = (u_{NW}, u_N, u_{NE}, u_E, u_{SE}, u_S, u_{SW}, u_W)$ and four port vertices $p_N, p_E, p_S, p_W$ joined respectively to $u_N, u_E, u_S, u_W$.
  - Attach the four pairwise non-isomorphic $k = 2$ port tags $D_N := M_{(0,0)}$, $D_E := M_{(0,1)}$, $D_S := M_{(1,0)}$, $D_W := M_{(1,1)}$ ($21$ vertices each) to $p_N, p_E, p_S, p_W$ via single edges $(p_{\text{dir}}, r_{D_{\text{dir}}})$.
  - Attach the $k = 4$ tile-type tag $M_{\sigma(t)}$ ($37$ vertices) to $u_{NW}$ via $(u_{NW}, r_{M_{\sigma(t)}})$, and attach copies of the fixed $k = 4$ tag $M_{(0,0,0,0)}$ ($37$ vertices each) to $u_{NE}, u_{SE}, u_{SW}$.

  Every internal vertex of $B(t)$ has degree $3$, and each of the four ports $p_N, p_E, p_S, p_W$ has degree $2$ inside $B(t)$. The vertex count is $v_B = 8 + 4 + 4 \cdot 21 + 4 \cdot 37 = 244$.

- **Inter-tile bridge $E_{\text{br}}$ ($v_{\text{br}} = 6$ vertices).**
  Take a single midpoint vertex $m$ joined to the root $r_Q$ of a disjoint copy of $Q$ ($5$ vertices). Connecting two opposing ports $p_1, p_2$ by $E_{\text{br}}$ adds the edges $(p_1, m)$ and $(p_2, m)$, saturating $\deg(m) = 3$. As an isolated $6$-vertex graph, $i(E_{\text{br}}) = i(Q) + i(Q - r_Q) = 9 + 6 = 15$. Conditioning on whether $m \in I$, the $2 \times 2$ bridge transfer matrix between $p_1$ and $p_2$ is
  $$M \;=\; i(Q)\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} + i(Q - r_Q)\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} \;=\; \begin{pmatrix} 15 & 9 \\ 9 & 9 \end{pmatrix}.$$
  Since $M$ is symmetric with $\mathrm{tr}(M) = 24 > 0$ and $\det(M) = 54 > 0$, $M$ is strictly positive definite ($M \succ 0$).

- **Boundary cap $A$ ($v_A = 37$ vertices).**
  Chain $L = 5$ disjoint copies of $K_{3,3}^-$ by connecting $p_{\text{out}}^{(j)}$ to $p_{\text{in}}^{(j+1)}$ ($1 \le j \le 4$), connect $p_{\text{out}}^{(5)}$ to the root $0$ of a disjoint copy of $E_{\text{cap}}$, and set root $r_A := p_{\text{in}}^{(1)}$.
  - Degrees: $\deg_A(r_A) = 2$, all other vertices have degree $3$; $v_A = 5 \cdot 6 + 7 = 37$.
  - Every vertex of $A$ lies on a cycle of length $\le 5$, and the depth from an attached port is $1 + 5 \cdot 4 + 2 = 23$.
  - Independent sets: $z(A, r_A) = (T(K_{3,3}^-) W)^5 (16, 7)^T$, where $T(K_{3,3}^-) W = \begin{pmatrix} 11 & 7 \\ 5 & 4 \end{pmatrix}$. Direct integer multiplication gives
    $$i(A - r_A) \;=\; 9{,}594{,}855, \qquad i(A - N_A[r_A]) \;=\; 4{,}624{,}533, \qquad i(A) \;=\; 14{,}219{,}388.$$

### Model Family $\mathcal{M}$ and Forbidden Set $\mathcal{F}$

For integers $W, H \ge 2$ and any valid Wang tiling $\tau : [1, W] \times [1, H] \to \mathcal{T}$ (satisfying $\mathrm{east}(\tau(i,j)) = \mathrm{west}(\tau(i+1,j))$ for $1 \le i < W$ and $\mathrm{north}(\tau(i,j)) = \mathrm{south}(\tau(i,j+1))$ for $1 \le j < H$), define the **capped rectangular model graph** $G([1, W] \times [1, H], \tau)$ as follows:
1. Take disjoint tiles $B(\tau(i, j))$ for all $(i, j) \in [1, W] \times [1, H]$.
2. For each $1 \le i < W, 1 \le j \le H$, join $p_E(i, j)$ to $p_W(i+1, j)$ by a bridge $E_{\text{br}}$; for each $1 \le i \le W, 1 \le j < H$, join $p_N(i, j)$ to $p_S(i, j+1)$ by a bridge $E_{\text{br}}$.
3. To each of the $2W + 2H$ remaining boundary ports ($p_W(1, j)$, $p_E(W, j)$, $p_S(i, 1)$, $p_N(i, H)$), attach a disjoint copy of the cap $A$ by a single edge from the port to $r_A$.

Every graph in the model family
$$\mathcal{M} \;:=\; \bigl\{\, G([1, W] \times [1, H], \tau) \;:\; W, H \ge 2,\; \tau : [1, W] \times [1, H] \to \mathcal{T} \text{ valid} \,\bigr\}$$
is a finite, connected, simple $3$-regular graph. Let $v_{\text{cell}} := v_B + 2 v_{\text{br}} = 256$; then
$$v\bigl(G([1, W] \times [1, H], \tau)\bigr) \;=\; WH v_B + (2WH - W - H) v_{\text{br}} + 2(W + H) v_A \;=\; WH v_{\text{cell}} + (W + H)(2 v_A - v_{\text{br}}),$$
where $2 v_A - v_{\text{br}} = 68 > 0$.

Set $R := 50$ and $N_R := 1 + 3(2^R - 1)$. Define $\mathcal{F}$ to be the set of all isomorphism classes of simple graphs on at most $N_R$ vertices that do **not** occur as an induced subgraph of any graph in $\mathcal{M}$. Then:
- $\mathcal{F}$ is a finite list of simple graphs;
- every $M \in \mathcal{M}$ lies in $\mathcal{G}_3(\mathcal{F})$ by definition;
- since $\mathcal{T}$ admits a full-plane tiling $\tau^* : \mathbb{Z}^2 \to \mathcal{T}$, the restrictions $G_N := G([1, N]^2, \tau^*|_{[1, N]^2})$ lie in $\mathcal{M} \subseteq \mathcal{G}_3(\mathcal{F})$ for every integer $N \ge 2$, so $\mathcal{G}_3(\mathcal{F})$ is infinite and nonempty.

---

## 4. Local-to-Global Structure Theorem

For any graph $G$, vertex $v \in V(G)$, and integer $r \ge 0$, let $B_G(v, r) := \{u \in V(G) : \mathrm{dist}_G(v, u) \le r\}$ denote the closed $r$-ball around $v$.

**Lemma 2 (Degree-saturation / exact ball matching).** *For every $G \in \mathcal{G}_3(\mathcal{F})$ and every $v \in V(G)$, there exist $M \in \mathcal{M}$, $w \in V(M)$, and a rooted graph isomorphism $\phi : (G[B_G(v, R)], v) \xrightarrow{\sim} (M[B_M(w, R)], w)$.*

*Proof.* Since $G$ is $3$-regular, $|B_G(v, R)| \le 1 + 3 \sum_{j=0}^{R-1} 2^j = 1 + 3(2^R - 1) = N_R$. Because $G \in \mathcal{G}_3(\mathcal{F})$, $G[B_G(v, R)] \notin \mathcal{F}$, so there exist $M \in \mathcal{M}$, a subset $S \subseteq V(M)$, and a graph isomorphism $\phi : G[B_G(v, R)] \xrightarrow{\sim} M[S]$. Set $w := \phi(v)$. We prove $\phi(B_G(v, r)) = B_M(w, r)$ by induction on $r \in \{0, 1, \dots, R\}$. The case $r = 0$ is immediate. Assuming $\phi(B_G(v, k)) = B_M(w, k)$ for all $0 \le k \le r$ with $r \le R - 1$:
- If $x \in B_G(v, r+1) \setminus B_G(v, r)$, then $x$ has a neighbor $y \in B_G(v, r)$, so $\phi(x)$ is adjacent to $\phi(y) \in B_M(w, r)$ and $\phi(x) \notin B_M(w, r)$ (by injectivity of $\phi$), giving $\phi(x) \in B_M(w, r+1) \setminus B_M(w, r)$.
- Conversely, if $z \in B_M(w, r+1) \setminus B_M(w, r)$, pick a neighbor $z' \in B_M(w, r)$ of $z$ and let $y := \phi^{-1}(z') \in B_G(v, r)$. Because $r \le R - 1$, all $3$ neighbors of $y$ in $G$ lie in $B_G(v, r+1) \subseteq B_G(v, R)$. Their images under $\phi$ are $3$ distinct neighbors of $z'$ in $M$ lying inside $\phi(B_G(v, r+1)) \subseteq S$. Since $M$ is $3$-regular, these account for all neighbors of $z'$ in $M$, so $z \in \phi(B_G(v, r+1))$.

Hence $\phi(B_G(v, R)) = B_M(w, R) = S$. $\square$

For any graph $H$, define the intrinsic vertex partition
$$V_{\text{core}}(H) := \{v \in V(H) : v \text{ lies on no cycle of length } \le 7 \text{ in } H\}, \qquad V_{\text{pend}}(H) := V(H) \setminus V_{\text{core}}(H).$$

**Lemma 3 (Core–pendant dichotomy and induced $C_8$'s in $\mathcal{M}$).** *In every model graph $M = G([1, W] \times [1, H], \tau) \in \mathcal{M}$:*
1. *$V_{\text{core}}(M)$ is precisely the union of all tile base $8$-cycles $C(i, j)$, all ports $p_{\text{dir}}(i, j)$, and all interior bridge midpoints $m$. Every vertex of $V_{\text{pend}}(M)$ lies on a cycle of length $\le 5$.*
2. *The induced subgraphs of $M$ isomorphic to $C_8$ are precisely the base $8$-cycles $C(i, j)$ ($(i, j) \in [1, W] \times [1, H]$). In particular, they are pairwise vertex-disjoint.*

*Proof.* Every vertex inside any tag ($U$ or $Q$ blocks), cap ($K_{3,3}^-$ or $E_{\text{cap}}$ blocks), or bridge balancer ($Q$) lies on a cycle of length $\le 5$ by §2 and Lemma 1(2). Every edge connecting a pendant to the remainder of $M$, as well as every edge between consecutive blocks within a tag or cap, is a cut-edge of $M$ and therefore lies on no cycle of $M$. Consequently, every cycle of $M$ is contained either within a single primitive block ($Q$, $U$, $K_{3,3}^-$, or $E_{\text{cap}}$) or within the remaining subgraph $M_{\text{core}}$ induced by all base $8$-cycles, ports, and bridge midpoints.

Consider any cycle $\Gamma$ in $M_{\text{core}}$ that is not a single base $8$-cycle $C(i, j)$. Since $C(i, j)$ is chordless, $\Gamma$ must traverse at least one $4$-edge inter-tile path $u_{\text{dir}}(x)\text{--}p_{\text{dir}}(x)\text{--}m\text{--}p_{\overline{\text{dir}}}(x')\text{--}u_{\overline{\text{dir}}}(x')$. Because $\Gamma$ is simple, upon entering a base $8$-cycle at a side vertex $u_{\text{in}}$ it cannot immediately exit via the same side vertex, so it must traverse at least $2$ edges along that $8$-cycle to reach a distinct side vertex before leaving. Contracting each base $8$-cycle to its grid coordinate $(i, j) \in [1, W] \times [1, H]$ projects $\Gamma$ to a nontrivial closed walk without backtracking in the bipartite simple grid graph $[1, W] \times [1, H]$, which has length at least $4$. Thus $|E(\Gamma)| \ge 4(4 + 2) = 24$.

This proves that no vertex of $M_{\text{core}}$ lies on any cycle of length $\le 7$, establishing (1). For (2), every base $8$-cycle $C(i, j)$ is an induced $C_8$ in $M$, and no other cycle in $M_{\text{core}}$ has length $8$. Finally, no primitive block contains an induced $C_8$: $Q, K_{3,3}^-, E_{\text{cap}}$ have fewer than $8$ vertices, and $U$ has $8$ vertices and $11 \neq 8$ edges. $\square$

**Theorem 4 (Global classification of connected graphs in $\mathcal{G}_3(\mathcal{F})$).** *Every finite connected graph $G \in \mathcal{G}_3(\mathcal{F})$ is isomorphic to a valid $\mathcal{T}$-tiled capped graph of one of exactly three topological shapes:*
1. *a capped rectangle $P_W \times P_H$ ($W, H \ge 2$, with $WH$ tiles, $2WH - W - H$ bridges, and $2W + 2H$ caps);*
2. *a capped horizontal cylinder $C_p \times P_H$ ($p, H \ge 2$, with $pH$ tiles, $2pH - p$ bridges, and $2p$ caps);*
3. *a capped vertical cylinder $P_W \times C_q$ ($W, q \ge 2$, with $Wq$ tiles, $2Wq - q$ bridges, and $2q$ caps).*

*Proof.* Let $G \in \mathcal{G}_3(\mathcal{F})$ be finite and connected, and let $X$ be the set of all induced subgraphs of $G$ isomorphic to $C_8$. Observe that any cycle of length $\le 7$ (resp. $8$) through a vertex $u$ lies inside $B_G(u, 3)$ (resp. $B_G(u, 4)$). Hence for any $v \in V(G)$ and the local ball isomorphism $\phi : (G[B_G(v, R)], v) \xrightarrow{\sim} (M[B_M(w, R)], w)$ of Lemma 2, every vertex $u \in B_G(v, R - 4) = B_G(v, 46)$ satisfies
$$u \in V_{\text{core}}(G) \iff \phi(u) \in V_{\text{core}}(M),$$
and every induced $C_8$ of $G$ intersecting $B_G(v, 46)$ maps via $\phi$ to a base $8$-cycle of $M$ (by Lemma 3(2)); conversely, every base $8$-cycle of $M$ contained in $B_M(w, 46)$ pulls back via $\phi^{-1}$ to an element of $X$ (because $G[B_G(v, R)]$ is an induced subgraph of $G$).

**Step 1 ($X$ is nonempty and pairwise vertex-disjoint).** Pick any vertex $v \in V(G)$ and apply Lemma 2. In any $M \in \mathcal{M}$, every vertex has distance at most $23$ (max cap depth) $+ 1$ (port to side vertex) $+ 4$ (across base $8$-cycle) $= 28 \le 46$ to all $8$ vertices of its tile's base $8$-cycle. Thus $B_M(w, 28)$ contains a base $8$-cycle, whose preimage under $\phi^{-1}$ belongs to $X$; hence $X \neq \emptyset$. If $C_1, C_2 \in X$ share a vertex $v$, then $V(C_1) \cup V(C_2) \subseteq B_G(v, 4) \subseteq B_G(v, R)$, so $\phi(C_1), \phi(C_2)$ are base $8$-cycles of $M$ sharing $\phi(v)$, whence $\phi(C_1) = \phi(C_2)$ by Lemma 3(2) and $C_1 = C_2$.

**Step 2 (Canonical tile, bridge, and cap decomposition).** Fix $x \in X$ and $v \in V(x)$, and apply Lemma 2 to obtain $\phi : B_G(v, R) \xrightarrow{\sim} B_M(w, R)$ with $\phi(x) = C(i, j)$. Every vertex of $B(i, j)$ and its $4$ incident caps or bridges lies within distance $4 + 1 + 23 = 28 \le 46 = R - 4$ of $w$. Pulling back via $\phi^{-1}$:
- Every pendant subgraph $P_M$ attached to a core vertex $a_M$ of $B(i, j)$ (or to an incident bridge midpoint $m_M$) satisfies $P_M \cup \{a_M\} \subseteq B_M(w, 46) \subseteq B_M(w, R - 1)$. Because every vertex of $P_M$ already has all $3$ of its neighbors inside $P_M \cup \{a_M\}$ and $G$ is $3$-regular, $P := \phi^{-1}(P_M) \subseteq V_{\text{pend}}(G)$ has no edges to $V(G) \setminus (P \cup \{\phi^{-1}(a_M)\})$, so $P$ is a connected component of $G[V_{\text{pend}}(G)]$ attached to $V_{\text{core}}(G)$ by the single edge $(\phi^{-1}(a_M), \phi^{-1}(r_P))$.
- On the $8$-cycle $x$, the $4$ corner vertices are each attached to a connected component of $G[V_{\text{pend}}(G)]$ isomorphic to a $k = 4$ corner tag ($37$ vertices), while the $4$ alternating side vertices are each adjacent to a port vertex $p \in V_{\text{core}}(G)$ carrying a connected component $D_p$ of $G[V_{\text{pend}}(G)]$ isomorphic to one of $D_N, D_E, D_S, D_W$. By Lemma 1(4), $D_N, D_E, D_S, D_W$ are pairwise non-isomorphic as rooted graphs, so $u_N(x), u_E(x), u_S(x), u_W(x)$ and $p_N(x), p_E(x), p_S(x), p_W(x)$ are uniquely determined by $G$ alone (independent of $\phi$). Then $u_{NW}(x)$ is uniquely determined as the common neighbor of $u_N(x)$ and $u_W(x)$ on $x$, and the rooted tag attached to $u_{NW}(x)$ uniquely determines a tile type $\tau(x) \in \mathcal{T}$ (again by Lemma 1(4)).
- For each $\text{dir} \in \{N, E, S, W\}$, the third neighbor $z$ of $p_{\text{dir}}(x)$ (other than $u_{\text{dir}}(x)$ and the root of $D_{\text{dir}}$) is either:
  - in $V_{\text{pend}}(G)$, in which case $z$ is the root of a connected component $A(x, \text{dir})$ of $G[V_{\text{pend}}(G)]$ isomorphic to the $37$-vertex cap $A$ (write $\mathrm{dir}(x) := \bot$), or
  - in $V_{\text{core}}(G)$, in which case $m := z$ is a bridge midpoint whose other two neighbors are a connected component $Q_m$ of $G[V_{\text{pend}}(G)]$ isomorphic to $Q$ and a port $p_{\overline{\text{dir}}}(x')$ of a tile $x' \in X \setminus \{x\}$ (write $\mathrm{dir}(x) := x'$, where $\overline{N}=S, \overline{E}=W$ and vice versa). Here all vertices of $B(x')$ lie within distance $4 + 4 + 4 + 19 = 31 \le 46$ of $v$, so $\phi$ maps $B(x')$ onto the adjacent tile in $M$, confirming both $x' \neq x$ and Wang edge-color matching between $\tau(x)$ and $\tau(x')$.

Applying Lemma 2 at $p_{\text{dir}}(x)$ (where $p_{\text{dir}}(x) \in V_{\text{core}}(G)$ is adjacent to the induced $C_8$ $x$ and does not lie on $x$, so $\phi(p_{\text{dir}}(x))$ must be a port vertex of $M$) shows that every port $p_{\text{dir}}(x)$ has $u_{\text{dir}}(x)$ as its unique neighbor lying on any induced $C_8$ of $G$. Applying Lemma 2 at $m$ (where $m \in V_{\text{core}}(G)$ is adjacent to the $5$-vertex pendant component $Q_m$, and the only core vertices of $M$ adjacent to a $5$-vertex component of $M[V_{\text{pend}}(M)]$ are bridge midpoints) shows that every bridge midpoint $m$ has no neighbor on any induced $C_8$ of $G$. Hence all ports $p_{\text{dir}}(x)$ are pairwise distinct and disjoint from $\bigcup_{x \in X} V(x)$ and from all bridge midpoints; each bridge midpoint $m$ is shared exclusively by the opposing pair $(x, \text{dir})$ and $(\mathrm{dir}(x), \overline{\text{dir}})$; and all pendants ($T_u, D_p, A(x, \text{dir}), Q_m$) are pairwise disjoint connected components of $G[V_{\text{pend}}(G)]$.

Let $V_{\text{cov}} \subseteq V(G)$ be the union of all tiles $B(x)$ ($x \in X$), all incident bridges $\{m\} \cup V(Q_m)$, and all incident caps $A(x, \text{dir})$. Every vertex in $V_{\text{cov}}$ already has all $3$ of its $G$-neighbors inside $V_{\text{cov}}$. Since $G$ is connected and $V_{\text{cov}} \neq \emptyset$, we have $V_{\text{cov}} = V(G)$, and every edge of $G$ is accounted for.

**Step 3 (Local grid laws on $(X; N, E, S, W)$).** By Step 2, the partial maps $N, E, S, W : X \to X \cup \{\bot\}$ satisfy:
- **(L1) Symmetry and no self-loops:** $E(x) = y \iff W(y) = x$, $N(x) = y \iff S(y) = x$, and $E(x) \neq x$, $N(x) \neq x$.
- **(L2) Wang matching:** if $E(x) = y \in X$ then $\mathrm{east}(\tau(x)) = \mathrm{west}(\tau(y))$; if $N(x) = y \in X$ then $\mathrm{north}(\tau(x)) = \mathrm{south}(\tau(y))$.
- **(L3) Width and height $\ge 2$:** no $x \in X$ has both $E(x) = W(x) = \bot$ or both $N(x) = S(x) = \bot$ (since every $M \in \mathcal{M}$ has $W, H \ge 2$).
- **(L4) Rectangularity and local commutativity:** whenever $x, y \in X$ satisfy $y = E(x)$, apply Lemma 2 at $v := u_E(x)$ to obtain $\phi : B_G(v, R) \xrightarrow{\sim} B_M(w, R)$ with $M = G([1, W_M] \times [1, H_M], \tau_M)$ and $\phi(x) = C(i, j)$, $\phi(y) = C(i+1, j)$. Every vertex of the tiles, tags, bridges, and caps in the $2 \times 2$ neighborhood $\{(i,j), (i+1,j), (i,j+1), (i+1,j+1)\} \cap ([1, W_M] \times [1, H_M])$ lies within distance $4 + 2 + 4 + 4 + 24 = 38 \le 46 = R - 4$ of $w$.
  - If $j = H_M$, then in $M$ both $p_N(i,j)$ and $p_N(i+1,j)$ carry caps $A$, so pulling back via $\phi^{-1}$ gives $N(x) = N(y) = \bot$.
  - If $j < H_M$, then $(i, j+1)$ and $(i+1, j+1)$ both lie in $[1, W_M] \times [1, H_M]$ and are joined horizontally by a bridge; pulling back via $\phi^{-1}$ gives $N(x) \in X$, $N(y) \in X$, and $E(N(x)) = N(y) = N(E(x))$.

  Symmetrically, $S(x) = S(y) = \bot$ or $E(S(x)) = S(y) = S(E(x)) \in X$; and whenever $z = N(x) \in X$, either $E(x) = E(z) = \bot$ or $N(E(x)) = E(z) = E(N(x)) \in X$ (and analogously for $W$).

**Step 4 (Global classification).** Consider the horizontal components (connected components of $(X; E, W)$). By (L1) and finiteness of $X$, each horizontal component is either a path $x_1 \xrightarrow{E} \cdots \xrightarrow{E} x_W$ ($W \ge 2$ by (L3)) or a cycle $x_1 \xrightarrow{E} \cdots \xrightarrow{E} x_p \xrightarrow{E} x_1$ ($p \ge 2$ by (L1)). By (L4), on any horizontal component $R_0$, either $N(x) = \bot$ for all $x \in R_0$, or $N$ maps $R_0$ bijectively onto a horizontal component $N(R_0)$ preserving $E$ and $W$ (and symmetrically for $S$). Since $G$ is connected, $X$ is connected under $\{N, E, S, W\}$, so all horizontal components are isomorphic (all paths of the same length $W \ge 2$, or all cycles of the same length $p \ge 2$), and the vertical transitions $N, S$ arrange the horizontal components into either a path $R_1 \xrightarrow{N} \cdots \xrightarrow{N} R_H$ ($H \ge 2$ by (L3)) or a cycle $R_1 \xrightarrow{N} \cdots \xrightarrow{N} R_q \xrightarrow{N} R_1$.

This gives four cases:
1. *Horizontal paths ($W \ge 2$), vertical path ($H \ge 2$):* Taking the unique left endpoint $x_{1,1}$ of $R_1$, the map $(i, j) \mapsto E^{i-1} N^{j-1}(x_{1,1})$ gives an isomorphism from $[1, W] \times [1, H]$ to $X$, so $G$ has shape $P_W \times P_H$.
2. *Horizontal cycles ($p \ge 2$), vertical path ($H \ge 2$):* Picking any $x_{0,1} \in R_1$, the $E$-equivariance of $N : R_j \to R_{j+1}$ gives an isomorphism $(i, j) \mapsto E^{i \bmod p} N^{j-1}(x_{0,1})$ from $(\mathbb{Z}/p\mathbb{Z}) \times [1, H]$ to $X$, so $G$ has shape $C_p \times P_H$.
3. *Horizontal paths ($W \ge 2$), vertical cycle ($q$):* Since $N$ preserves the unique left endpoint ($W(\cdot) = \bot$) of each horizontal path, $N$ permutes the $q$ left endpoints cyclically; by $N(x) \neq x$ we have $q \ge 2$, and $N^q(x_{1,0}) = x_{1,0}$ where $x_{1,0}$ is the left endpoint of $R_1$. Thus $(i, j) \mapsto E^{i-1} N^{j \bmod q}(x_{1,0})$ gives an isomorphism from $[1, W] \times (\mathbb{Z}/q\mathbb{Z})$ to $X$, so $G$ has shape $P_W \times C_q$.
4. *Horizontal cycles, vertical cycle (no caps anywhere):* Then $E, N : X \to X$ are everywhere-defined bijections on the finite nonempty set $X$ (with inverses $W, S$), and $E \circ N = N \circ E$ everywhere by (L4). Pick any $x_0 \in X$ and define $\tilde{\tau} : \mathbb{Z}^2 \to \mathcal{T}$ by
   $$\tilde{\tau}(a, b) \;:=\; \tau\bigl(E^a N^b(x_0)\bigr) \qquad ((a, b) \in \mathbb{Z}^2).$$
   By (L2) and commutativity of $E$ and $N$, $\tilde{\tau}$ is a valid Wang tiling of $\mathbb{Z}^2$. Because $E$ and $N$ are permutations of finite $X$, they have finite orders $r_E, r_N \ge 1$, so $\tilde{\tau}(a + r_E, b) = \tilde{\tau}(a, b) = \tilde{\tau}(a, b + r_N)$ for all $(a, b) \in \mathbb{Z}^2$. This yields a doubly periodic valid tiling of $\mathbb{Z}^2$ by $\mathcal{T}$, contradicting the aperiodicity of $\mathcal{T}$.

Hence Case 4 is impossible, and every connected $G \in \mathcal{G}_3(\mathcal{F})$ belongs to Cases 1–3. $\square$

---

## 5. Reflection Positivity and Torus Monotonicity

For all integers $p, q \ge 1$, define the **canonical torus graph** $T_{p, q}$ on $p q v_{\text{cell}}$ vertices by taking $p q$ copies of the fixed tile $B^*$ (with all $4$ corner tags set to $M_{(0,0,0,0)}$ and port tags $D_N, D_E, D_S, D_W$) indexed by $(i, j) \in (\mathbb{Z}/p\mathbb{Z}) \times (\mathbb{Z}/q\mathbb{Z})$, joining $p_E(i, j)$ to $p_W(i+1, j)$ by a bridge $E_{\text{br}}$, and joining $p_N(i, j)$ to $p_S(i, j+1)$ by a bridge $E_{\text{br}}$. Even for $p = 1$ or $q = 1$, $T_{p, q}$ is a simple $3$-regular graph (since $p_E \neq p_W$ and $p_N \neq p_S$ are distinct vertices of $B^*$). Set
$$Z(p, q) \;:=\; i(T_{p, q}), \qquad a(p, q) \;:=\; Z(p, q)^{1/(p q v_{\text{cell}})}.$$

By Lemma 1(3), summing out all pendant tags and bridge balancers reduces $i(G)$ (for any $G$ of shape $P_W \times P_H$, $C_p \times P_H$, $P_W \times C_q$, or $T_{p, q}$, and *any* tile assignment $\tau$) to the weighted independent-set partition function on its skeleton (base $8$-cycles, ports, bridge midpoints, and any attached caps), where:
- every corner vertex $u_{NW}, u_{NE}, u_{SE}, u_{SW}$ receives weight $(w_c(0), w_c(1)) = (8{,}806{,}656,\; 5{,}998{,}080)$;
- every side vertex $u_N, u_E, u_S, u_W$ receives weight $(1, 1)$;
- every port vertex $p_N, p_E, p_S, p_W$ receives weight $(w_p(0), w_p(1)) = (8{,}880,\; 6{,}048)$;
- every bridge midpoint $m$ receives weight $(w_Q(0), w_Q(1)) = (9, 6)$.

In particular, **$i(G)$ is completely independent of the Wang tiling $\tau$**, and the weighted skeleton of $T_{p, q}$ is invariant under the $90^\circ$ rotation swapping horizontal and vertical axes, giving
$$Z(p, q) \;=\; Z(q, p) \qquad \text{for all } p, q \ge 1.$$

**Lemma 5 (Reflection positivity of row transfer matrices).** *For every integer $p \ge 1$, let $R_p$ be the $2^p \times 2^p$ transfer matrix of a single cyclic row of $p$ tiles (including all $p$ tiles' weighted skeletons and all $p$ horizontal bridges, excluding vertical bridges), indexed by South port spins $s \in \{0, 1\}^p$ and North port spins $t \in \{0, 1\}^p$. Then $R_p$ is real symmetric positive semidefinite ($R_p \succeq 0$). Consequently, $K_p := (M^{1/2})^{\otimes p} R_p (M^{1/2})^{\otimes p}$ is real symmetric positive semidefinite ($K_p \succeq 0$) and satisfies $Z(p, q) = \mathrm{Tr}(K_p^q)$ for every $q \ge 1$.*

*Proof.* Partition the skeleton vertices of a single cyclic row of $p$ tiles into three disjoint sets:
- **Horizontal midline:** $\Sigma := \{u_E(i), p_E(i), u_W(i), p_W(i), m_i^h : i \in \mathbb{Z}/p\mathbb{Z}\}$;
- **Top half:** $V_{\text{top}} := \{u_{NW}(i), u_N(i), u_{NE}(i), p_N(i) : i \in \mathbb{Z}/p\mathbb{Z}\}$;
- **Bottom half:** $V_{\text{bot}} := \{u_{SW}(i), u_S(i), u_{SE}(i), p_S(i) : i \in \mathbb{Z}/p\mathbb{Z}\}$.

There are no edges between $V_{\text{top}}$ and $V_{\text{bot}}$. Moreover, the reflection bijection $\rho : V_{\text{top}} \to V_{\text{bot}}$ sending $(u_{NW}(i), u_N(i), u_{NE}(i), p_N(i)) \mapsto (u_{SW}(i), u_S(i), u_{SE}(i), p_S(i))$ is an isomorphism of vertex-weighted graphs that preserves all adjacencies to $\Sigma$ (specifically $u_{NW}(i) \sim u_W(i), u_{NE}(i) \sim u_E(i)$ correspond to $u_{SW}(i) \sim u_W(i), u_{SE}(i) \sim u_E(i)$) and sends North ports to South ports.

For each independent set $\sigma \in \mathcal{I}(\Sigma)$ with midline weight $W_\Sigma(\sigma) > 0$, let $v_\sigma \in \mathbb{R}_{\ge 0}^{\{0,1\}^p}$ be the vector whose $t$-entry is the total weight of all independent sets of $V_{\text{top}}$ compatible with $\sigma$ having North port spins $t$. By the symmetry $\rho$, the corresponding vector for $V_{\text{bot}}$ with South port spins $s$ is the exact same vector $v_\sigma$. Because $V_{\text{top}}$ and $V_{\text{bot}}$ have no edges between them,
$$R_p(s, t) \;=\; \sum_{\sigma \in \mathcal{I}(\Sigma)} W_\Sigma(\sigma)\, (v_\sigma)_s (v_\sigma)_t, \qquad \text{i.e.} \qquad R_p \;=\; \sum_{\sigma \in \mathcal{I}(\Sigma)} W_\Sigma(\sigma)\, v_\sigma v_\sigma^T \;\succeq\; 0.$$

Since $M = \begin{pmatrix} 15 & 9 \\ 9 & 9 \end{pmatrix} \succ 0$ has a real symmetric positive definite square root $M^{1/2}$, the matrix $K_p = (M^{1/2})^{\otimes p} R_p (M^{1/2})^{\otimes p}$ is real symmetric positive semidefinite. Summing $T_{p, q}$ row by row across the $q$ layers of $p$ vertical bridges (each contributing $M^{\otimes p} = ((M^{1/2})^{\otimes p})^2$) and using cyclicity of the trace yields
$$Z(p, q) \;=\; \mathrm{Tr}\bigl((R_p M^{\otimes p})^q\bigr) \;=\; \mathrm{Tr}(K_p^q). \qquad \square$$

**Lemma 6 (Schatten-$q$ monotonicity for PSD matrices).** *If $A$ is a real symmetric positive semidefinite matrix with $\mathrm{Tr}(A) > 0$, then for all integers $1 \le q_1 \le q_2$,*
$$\mathrm{Tr}(A^{q_2})^{1/q_2} \;\le\; \mathrm{Tr}(A^{q_1})^{1/q_1}.$$

*Proof.* Let $\lambda_1, \dots, \lambda_N \ge 0$ be the eigenvalues of $A$, and set $S := \mathrm{Tr}(A^{q_1}) = \sum_j \lambda_j^{q_1} > 0$ and $x_j := \lambda_j^{q_1} / S \in [0, 1]$, so $\sum_j x_j = 1$. Since $q_2 / q_1 \ge 1$, we have $x_j^{q_2 / q_1} \le x_j$ for every $j$, hence
$$\frac{\mathrm{Tr}(A^{q_2})}{S^{q_2 / q_1}} \;=\; \sum_{j=1}^N x_j^{q_2 / q_1} \;\le\; \sum_{j=1}^N x_j \;=\; 1.$$
Taking $q_2$-th roots gives $\mathrm{Tr}(A^{q_2})^{1/q_2} \le S^{1/q_1} = \mathrm{Tr}(A^{q_1})^{1/q_1}$. $\square$

**Corollary 7 (Monotonicity and bulk limit).** *The double sequence $a(p, q) = Z(p, q)^{1/(p q v_{\text{cell}})}$ is non-increasing in both $p$ and $q$. Defining $\beta := \inf_{p, q \ge 1} a(p, q) \ge 1$, we have:*
1. *$Z(p, q) \ge \beta^{p q v_{\text{cell}}}$ for all $p, q \ge 1$;*
2. *$\beta \le a(1, 1) = Z(1, 1)^{1/v_{\text{cell}}}$;*
3. *$\lim_{N \to \infty} a(N, N) = \beta$.*

*Proof.* For any fixed $p \ge 1$ and $1 \le q_1 \le q_2$, Lemmas 5 and 6 give $Z(p, q_2)^{1/q_2} \le Z(p, q_1)^{1/q_1}$ (since $\mathrm{Tr}(K_p) = Z(p, 1) \ge 1 > 0$); taking $(p v_{\text{cell}})$-th roots yields $a(p, q_2) \le a(p, q_1)$. Since $a(p, q) = a(q, p)$, $a$ is also non-increasing in $p$. Claims (1) and (2) follow immediately from the definition of infimum. For (3), $a(N, N)$ is non-increasing and bounded below by $\beta$, and for every $p, q \ge 1$ choosing $N = \max(p, q)$ gives $\beta \le a(N, N) \le a(p, q)$, so $\lim_{N \to \infty} a(N, N) = \beta$. $\square$

---

## 6. Strict Separation and Completion of the Disproof

Exact evaluation on the $12$-vertex weighted skeleton of $T_{1, 1}$ (verified directly by `verify.py`) yields
$$Z(1, 1) \;=\; 779{,}378{,}967{,}443{,}569{,}649{,}436{,}295{,}561{,}219{,}409{,}073{,}150{,}955{,}094{,}016.$$
Recall the exact parameters $v_{\text{cell}} = 256$, $v_{\text{br}} = 6$, $v_A = 37$, $2 v_A - v_{\text{br}} = 68$, $i(E_{\text{br}}) = 15$, and $i(A - r_A) = 9{,}594{,}855$.

**Lemma 8 (Master strict integer inequality).** *Define*
$$\Gamma \;:=\; \frac{i(A - r_A)^2}{i(E_{\text{br}}) \cdot \beta^{2 v_A - v_{\text{br}}}}.$$
*Then $\Gamma > 1$.*

*Proof.* By Corollary 7(2), $\beta^{v_{\text{cell}}} \le Z(1, 1)$, and since $2 v_A - v_{\text{br}} = 68 > 0$,
$$\Gamma^{v_{\text{cell}}} \;=\; \frac{i(A - r_A)^{2 v_{\text{cell}}}}{i(E_{\text{br}})^{v_{\text{cell}}} \cdot (\beta^{v_{\text{cell}}})^{2 v_A - v_{\text{br}}}} \;\ge\; \frac{i(A - r_A)^{512}}{15^{256} \cdot Z(1, 1)^{68}}.$$
Exact integer arithmetic (`verify.py`) confirms that
$$i(A - r_A)^{512} \;=\; 9{,}594{,}855^{512} \;>\; 15^{256} \cdot Z(1, 1)^{68}$$
(the left-hand side has $11{,}876$ binary bits while the right-hand side has $11{,}819$ binary bits, a factor exceeding $2^{56}$). Thus $\Gamma^{v_{\text{cell}}} > 1$, so $\Gamma > 1$. $\square$

**Proof of the Main Theorem.** First, let $G \in \mathcal{G}_3(\mathcal{F})$ be any finite connected graph. By Theorem 4 and Tag Neutrality (Lemma 1(3)), $G$ has the same vertex count and independent-set count as the canonical (all-$B^*$) graph of one of three shapes:
- **Shape 1 ($P_W \times P_H$, $W, H \ge 2$):** Let $b := W + H \ge 4$. Deleting the $b$ wrap-around bridges ($W$ vertical, $H$ horizontal) from the torus $T_{W, H}$ yields the open rectangle $G_{\text{open}}$, which is also obtained from $G$ by deleting its $2b$ boundary caps $A$.
  - Restricting an independent set of $T_{W, H}$ to $V(G_{\text{open}})$ is at most $i(E_{\text{br}})^b$-to-$1$ (the $b$ deleted bridges are pairwise disjoint induced copies of $E_{\text{br}}$), so $i(G_{\text{open}}) \ge Z(W, H) / i(E_{\text{br}})^b$.
  - Conversely, for every $I_0 \in \mathcal{I}(G_{\text{open}})$ and every choice of $J_1, \dots, J_{2b} \in \mathcal{I}(A - r_A)$ inside the $2b$ disjoint caps, $I_0 \cup J_1 \cup \cdots \cup J_{2b}$ is a valid independent set of $G$ (since the only vertex of each cap adjacent to $V(G_{\text{open}})$ is its root $r_A \notin J_r$). Hence $i(G) \ge i(G_{\text{open}}) \cdot i(A - r_A)^{2b}$.
  - Combining these with Corollary 7(1) ($Z(W, H) \ge \beta^{W H v_{\text{cell}}}$), $v(G) = WH v_{\text{cell}} + b(2 v_A - v_{\text{br}})$, and Lemma 8 ($\Gamma > 1$):
    $$i(G) \;\ge\; Z(W, H) \cdot \left(\frac{i(A - r_A)^2}{i(E_{\text{br}})}\right)^b \;\ge\; \beta^{WH v_{\text{cell}}} \cdot \left(\frac{i(A - r_A)^2}{i(E_{\text{br}})}\right)^b \;=\; \beta^{v(G)} \cdot \Gamma^b \;>\; \beta^{v(G)}.$$
- **Shape 2 ($C_p \times P_H$, $p, H \ge 2$):** Exactly the same argument with $b := p \ge 2$ vertical wrap-around bridges deleted from $T_{p, H}$ and $2p$ boundary caps attached gives $v(G) = pH v_{\text{cell}} + p(2 v_A - v_{\text{br}})$ and
  $$i(G) \;\ge\; Z(p, H) \cdot \left(\frac{i(A - r_A)^2}{i(E_{\text{br}})}\right)^p \;\ge\; \beta^{v(G)} \cdot \Gamma^p \;>\; \beta^{v(G)}.$$
- **Shape 3 ($P_W \times C_q$, $W, q \ge 2$):** Identically, deleting $b := q \ge 2$ horizontal wrap-around bridges from $T_{W, q}$ and attaching $2q$ caps gives $v(G) = Wq v_{\text{cell}} + q(2 v_A - v_{\text{br}})$ and
  $$i(G) \;\ge\; Z(W, q) \cdot \left(\frac{i(A - r_A)^2}{i(E_{\text{br}})}\right)^q \;\ge\; \beta^{v(G)} \cdot \Gamma^q \;>\; \beta^{v(G)}.$$

Now let $G \in \mathcal{G}_3(\mathcal{F})$ be arbitrary (possibly disconnected), with connected components $G_1, \dots, G_m$ ($m \ge 1$). Since $\mathcal{G}_3(\mathcal{F})$ is closed under taking connected components, each $G_r \in \mathcal{G}_3(\mathcal{F})$ satisfies $i(G_r) > \beta^{v(G_r)}$. Multiplying over $r = 1, \dots, m$ yields
$$i(G) \;=\; \prod_{r=1}^m i(G_r) \;>\; \prod_{r=1}^m \beta^{v(G_r)} \;=\; \beta^{v(G)}, \qquad \text{so} \qquad i(G)^{1/v(G)} \;>\; \beta \quad \forall G \in \mathcal{G}_3(\mathcal{F}).$$

Finally, consider the sequence $G_N = G([1, N]^2, \tau^*|_{[1, N]^2}) \in \mathcal{M} \subseteq \mathcal{G}_3(\mathcal{F})$ ($N \ge 2$). By Lemma 1(3), replacing every tile $B(\tau^*(i, j))$ of $G_N$ by the canonical tile $B^*$ yields a graph $G_N^*$ with $v(G_N^*) = v(G_N)$ and $i(G_N^*) = i(G_N)$. Let $G_{N, \text{open}}^*$ be the open $N \times N$ rectangle obtained by deleting all $4N$ caps of $G_N^*$. Since $G_{N, \text{open}}^*$ is an induced subgraph of the canonical torus $T_{N, N}$, every independent set of $G_{N, \text{open}}^*$ is an independent set of $T_{N, N}$, so $i(G_{N, \text{open}}^*) \le Z(N, N)$. Restricting any independent set of $G_N^*$ to $V(G_{N, \text{open}}^*)$ is at most $i(A)^{4N}$-to-$1$, hence
$$i(G_N) \;=\; i(G_N^*) \;\le\; i(G_{N, \text{open}}^*) \cdot i(A)^{4N} \;\le\; Z(N, N) \cdot i(A)^{4N}.$$
Because $v(G_N) = N^2 v_{\text{cell}} + 2N(2 v_A - v_{\text{br}}) > N^2 v_{\text{cell}}$ and $Z(N, N) \ge 1$, taking $v(G_N)$-th roots gives
$$\beta \;<\; i(G_N)^{1/v(G_N)} \;\le\; Z(N, N)^{1/(N^2 v_{\text{cell}})} \cdot i(A)^{\frac{4N}{v(G_N)}} \;\le\; a(N, N) \cdot i(A)^{\frac{4}{N v_{\text{cell}}}}.$$
Letting $N \to \infty$, Corollary 7(3) gives $a(N, N) \to \beta$ and $i(A)^{4/(N v_{\text{cell}})} \to 1$, so $\lim_{N \to \infty} i(G_N)^{1/v(G_N)} = \beta$. Therefore $\inf_{G \in \mathcal{G}_3(\mathcal{F})} i(G)^{1/v(G)} = \beta$ is never attained by any finite graph $G \in \mathcal{G}_3(\mathcal{F})$, refuting Zhao's conjecture. $\blacksquare$

---

## 7. Verification Status

- **Exact zero-float verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/zhao-1610.09210-local-constraints-extrema/verify.py
  ```
- **What `verify.py` mechanically checks (pure `int`/`Fraction`, zero floats):**
  1. All primitive gadget properties ($Q$, $U$, $K_{3,3}^-$, $E_{\text{cap}}$): simplicity, exact degrees, $2$-edge-connectivity, short-cycle bounds ($\le 5$), exact distances, unique triangle of $U$, complete $8! = 40{,}320$-permutation automorphism check confirming no automorphism swaps $p_{\text{in}} \leftrightarrow p_{\text{out}}$, and brute-force independent-set counts / transfer matrices.
  2. Explicit construction of all $4$ port tags ($k = 2$, $21$ vertices), all $16$ corner tags ($k = 4$, $37$ vertices), and cap $A$ ($L = 5$, $37$ vertices), verifying exact neutrality via independent cut-edge block decomposition DP from raw edge lists and pairwise non-isomorphism via canonical unlabeled orientation decoding.
  3. Exact $D_4$ symmetry of the $16$-entry bulk tile tensor $Z_B$, exact equality of $R_1$ and $R_2$ with the midline reflection-positivity Gram sums, exact rational $LDL^T$ strict positive definiteness of $M, R_1, R_2$, exact symmetry $Z(1, 2) = Z(2, 1)$, and exact monotonicity $Z(1, 1)^2 > Z(1, 2)$ and $Z(1, 2)^2 > Z(2, 2)$.
  4. The master strict integer inequality $i(A - r_A)^{512} > 15^{256} \cdot Z(1, 1)^{68}$ (margin $+57$ binary bits).
  5. Explicit $1{,}296$-vertex $3$-regular model graph $M_{2 \times 2}$ and $1{,}160$-vertex capped cylinder $C_2 \times P_2$: core–pendant short-cycle dichotomy, midpoint girth $= 24$, exact distance bounds $\le 40 \le 49 = R - 1$, and all exact lower/upper/separation inequalities.
- **Label:** Written proof with exact zero-float verification of all finite gadgets, tag families, transfer matrices, master integer inequality, and explicit $2 \times 2$ model graphs; pending independent checker, blind Pro audit, and Gate 2/3 novelty checks (not peer-reviewed).
