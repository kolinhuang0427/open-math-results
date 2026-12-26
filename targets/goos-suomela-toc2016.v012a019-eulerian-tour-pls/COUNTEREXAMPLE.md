# Disproof: No $O(\log n)$-Bit Proof Labeling Scheme / LCP for Eulerian Tours

**Target:** Mika Göös and Jukka Suomela, *"Locally Checkable Proofs in Distributed Computing"*, *Theory of Computing*, Vol. **12** (19), 2016, pp. 1–33 (`doi:10.4086/toc.2016.v012a019`, `CC-BY 3.0`), Section 8 Open Problem 3 (p. 29), covering **both** the locally checkable proof (LCP) model with arbitrary local horizon $r \ge 0$ (Sections 2.1–2.2, pp. 5–6, Definition 2.2) **and** the Korman–Kutten–Peleg (KKP) 1-round strong proof labeling scheme (PLS) model (Section 3.1, p. 8).

## Theorem (Main Result)

For every integer $m \ge 1$ and every local horizon $r \ge 1$, there exists a simple, connected, bipartite, even-degree graph $G_m^{(r)}$ on $n = (20r + 8)m$ vertices with $|E(G_m^{(r)})| = 10(2r + 1)m^2$ edges and maximum degree $\Delta = 4m$ such that **every** locally checkable proof scheme (Definition 2.2, p. 6) with local horizon $r$ — where each node $v$ sees the entire induced labeled subgraph $G[v, r]$ and proof labels $P[v, r]$ within distance $r$ (and even if every node is given full knowledge of the fixed graph topology $G_m^{(r)}$, all node identifiers, and unbounded local computation) — verifying whether an adversarially given local edge-pairing $X = (X_v)_{v \in V}$ defines a single Eulerian tour requires proof size
$$s(n) > \frac{m}{20r} - 1 = \frac{\Delta}{80r} - 1 = \frac{n}{20r(20r + 8)} - 1$$
bits per node. In particular:
1. **Constant horizon $r$ (LogLCP / LCP with any constant radius $r \ge 0$):** No $O(\log n)$-bit (nor even $o(n)$-bit) locally checkable proof exists for Eulerian tours (taking $r' = \max(r, 1)$ gives $s(n) = \Omega(n) = \Omega(\Delta)$). Even for growing horizon $r = o(\sqrt{n / \log n})$, $s(n) = \omega(\log n)$.
2. **KKP 1-round strong PLS (§3.1, p. 8, neighbors' inputs hidden):** The unsubdivided base graph $G_m$ ($n = 8m$, $10m^2$ edges, $\Delta = 4m$) gives the sharper constant
   $$s(n) > \frac{m}{8} - 1 = \frac{n}{64} - 1 = \frac{\Delta}{32} - 1 = \Omega(n) = \Omega(\Delta).$$
   (KKP strong PLS is also strictly weaker than LCP with horizon $r = 1$.)
3. **Intermediate degree $\Delta$ ($G_{m,t}$ and $G_{m,t}^{(r)}$):** Attaching a cycle $C_t$ ($t \ge 3$) at $w^0_0 \in L$ gives $n = (20r + 8)m + t - 1$ (or $n = 8m + t - 1$ for KKP), $\Delta = 4m$, and $s(n) > \frac{\Delta}{80r} - 1 = \Omega(\Delta / r)$ (resp. $s(n) > \frac{\Delta}{32} - 1 = \Omega(\Delta)$) for every $m \ge 1$ and $t \ge 3$.
4. **Directed Eulerian tours ($G_m^{\mathrm{dir}}$ and $G_m^{\mathrm{dir},(r)}$):** Using $3$-degree switches with fixed edge orientations yields simple (no self-loops, parallel, or antiparallel edges), connected, bipartite, balanced directed graphs requiring $s(12m) > \frac{m}{12} - 1 = \frac{n}{144} - 1$ in KKP strong PLS ($n = 12m$, $16m^2$ arcs, $\Delta = 6m$), and $s((32r + 12)m) > \frac{m}{32r} - 1 = \frac{n}{32r(32r + 12)} - 1$ in LCP with horizon $r$ ($n = (32r + 12)m$, $16(2r + 1)m^2$ arcs, $\Delta = 6m$).

## Proof (Base Construction $G_m$ and KKP Lower Bound)

### 1. Models

In a local verifier with horizon $r \in \mathbb{N}$ (Göös–Suomela §§2.1–2.2, pp. 5–6, Def. 2.2), each node $v$ of a graph $G = (V, E)$ has a unique identifier $\mathrm{id}(v)$, a local input label $X_v$, and a proof label $P(v) \in \{0, 1\}^{\le s(n)}$. Node $v$'s output $A(G, P, v) = A(G[v, r], P[v, r], v)$ depends only on the radius-$r$ ball $V[v, r] = \{u \in V : \mathrm{dist}_G(v, u) \le r\}$, the induced labeled subgraph $G[v, r]$, and the restricted proof $P[v, r]$ (and our proof allows $A$ to depend arbitrarily on the entire fixed graph topology $G$, all identifiers, and the identity of $v$). In the KKP strong PLS model (§3.1, p. 8), $v$ sees only $(\mathrm{id}(v), X_v, P(v), \{P(u) : u \in N_G(v)\})$ (not neighbors' local inputs $X_u$).

A local input $X = (X_v)_{v \in V}$ encodes a partition of the edges incident to each $v$ into pairs (an *edge-pairing*). The union of these pairings defines a $2$-regular graph $\mathcal{T}(X)$ on the edge set $E(G)$, whose connected components are edge-disjoint closed trails partitioning $E(G)$; $X$ is a single **Eulerian tour** of $G$ if and only if $\mathcal{T}(X)$ is connected (has exactly $1$ component). Completeness requires that whenever $\mathcal{T}(X)$ has $1$ component, there exists $P : V \to \{0,1\}^{\le s(n)}$ accepted by all $v \in V$. Soundness requires that whenever $\mathcal{T}(X)$ has at least $2$ components, every $P$ is rejected by at least one $v \in V$.

### 2. Base Graph $G_m$

Fix an integer $m \ge 1$. Let $G_m = (L \cup R, E)$ be the bipartite graph on $n = 8m$ vertices with bipartition
$$L = \{u^0_i, u^1_i, w^0_i, w^1_i : 0 \le i < m\}, \qquad R = \{v^0_j, v^1_j, z^0_j, z^1_j : 0 \le j < m\}.$$
Order $[m] \times [m]$ cyclically by setting
$$\mathrm{next}(i, j) = \begin{cases} (i, j+1) & \text{if } j + 1 < m, \\ ((i + 1) \bmod m,\, 0) & \text{if } j + 1 = m, \end{cases}$$
and write $(i', j') = \mathrm{next}(i, j)$. For each $(i, j) \in [m]^2$, include the following $10$ undirected edges between $L$ and $R$:
$$e^1_{i,j} = \{u^0_i, v^0_j\},\quad e^2_{i,j} = \{u^0_i, v^1_j\},\quad e^3_{i,j} = \{u^1_i, v^0_j\},\quad e^4_{i,j} = \{u^1_i, v^1_j\},$$
$$a_{i,j} = \{u^1_i, z^0_j\},\quad b_{i,j} = \{u^1_i, z^1_j\},\quad c_{i,j} = \{v^1_j, w^0_i\},\quad d_{i,j} = \{v^1_j, w^1_i\},$$
$$p_{i,j} = \{w^0_i, z^1_j\},\quad q_{i,j} = \{w^1_i, z^0_{j'}\}.$$

**Simplicity, bipartiteness, degrees:** All $10$ edge families connect disjoint pairs of vertex-type sets between $L$ and $R$ as exact copies of $K_{m, m}$ (for $q_{i,j}$, $i$ is given by $w^1_i$ and $j$ is uniquely determined from $j' = (j+1) \bmod m$ at $z^0_{j'}$). Thus $G_m$ is simple and bipartite with $|E(G_m)| = 10m^2$. The vertex degrees are
$$\deg(u^0_i) = \deg(v^0_j) = \deg(w^0_i) = \deg(w^1_i) = \deg(z^0_j) = \deg(z^1_j) = 2m, \qquad \deg(u^1_i) = \deg(v^1_j) = 4m,$$
all even, with maximum degree $\Delta = 4m$.

### 3. Reduction from $\mathrm{DISJ}_{m^2}$

Given two bit vectors $x, y \in \{0, 1\}^{m^2}$ indexed by $(i, j) \in [m]^2$, define the edge-pairing $X(x, y)$ as follows:

- **Fixed pairings (independent of $x, y$):** For every $(i, j) \in [m]^2$ with $(i', j') = \mathrm{next}(i, j)$,
  - at $u^0_i$: pair $\{e^1_{i,j}, e^2_{i,j}\}$;
  - at $v^0_j$: pair $\{e^1_{i,j}, e^3_{i,j}\}$;
  - at $w^0_i$: pair $\{c_{i,j}, p_{i,j}\}$;
  - at $z^1_j$: pair $\{b_{i,j}, p_{i,j}\}$;
  - at $w^1_i$: pair $\{d_{i,j}, q_{i,j}\}$;
  - at $z^0_{j'}$: pair $\{q_{i,j}, a_{i',j'}\}$.
- **Alice's pairings on $u^1_i \in L$ (depend only on $x$):** For each $(i, j)$,
  - if $x_{i,j} = 1$: pair $\{a_{i,j}, b_{i,j}\}$ and $\{e^3_{i,j}, e^4_{i,j}\}$;
  - if $x_{i,j} = 0$: pair $\{a_{i,j}, e^3_{i,j}\}$ and $\{b_{i,j}, e^4_{i,j}\}$.
- **Bob's pairings on $v^1_j \in R$ (depend only on $y$):** For each $(i, j)$,
  - if $y_{i,j} = 1$: pair $\{c_{i,j}, d_{i,j}\}$ and $\{e^2_{i,j}, e^4_{i,j}\}$;
  - if $y_{i,j} = 0$: pair $\{c_{i,j}, e^2_{i,j}\}$ and $\{d_{i,j}, e^4_{i,j}\}$.

**Lemma 1 (Exact $\mathrm{DISJ}_{m^2}$ equivalence and connectedness).** *For every $m \ge 1$ and all $x, y \in \{0, 1\}^{m^2}$, the edge-pairing $X(x, y)$ partitions every vertex's incident edges into valid pairs, and $\mathcal{T}(X(x, y))$ has exactly $1 + |\{(i, j) \in [m]^2 : x_{i,j} = y_{i,j} = 1\}|$ connected components. In particular, $X(x, y)$ is a single Eulerian tour of $G_m$ iff $x_{i,j} y_{i,j} = 0$ for all $(i, j)$, and $G_m$ is connected.*

*Proof.* Partition the $10m^2$ edges into $m^2$ disjoint $10$-edge blocks $B_{i,j} = \{e^1_{i,j}, e^2_{i,j}, e^3_{i,j}, e^4_{i,j}, a_{i,j}, b_{i,j}, c_{i,j}, d_{i,j}, p_{i,j}, q_{i,j}\}$. Every pairing rule is internal to a single block $B_{i,j}$ except $\{q_{i,j}, a_{i',j'}\}$ at $z^0_{j'}$, which links $q_{i,j}$ of $B_{i,j}$ to $a_{i',j'}$ of $B_{\mathrm{next}(i,j)}$. Each incident edge at every vertex appears in exactly one pair. Tracing within $B_{i,j}$ (using fixed transitions $e^3 - e^1 - e^2$, $b - p - c$, and $d - q$):

- $(x_{i,j}, y_{i,j}) = (1, 0)$: $a_{i,j} - b_{i,j} - p_{i,j} - c_{i,j} - e^2_{i,j} - e^1_{i,j} - e^3_{i,j} - e^4_{i,j} - d_{i,j} - q_{i,j}$ (single $10$-edge path).
- $(x_{i,j}, y_{i,j}) = (0, 1)$: $a_{i,j} - e^3_{i,j} - e^1_{i,j} - e^2_{i,j} - e^4_{i,j} - b_{i,j} - p_{i,j} - c_{i,j} - d_{i,j} - q_{i,j}$ (single $10$-edge path).
- $(x_{i,j}, y_{i,j}) = (0, 0)$: $a_{i,j} - e^3_{i,j} - e^1_{i,j} - e^2_{i,j} - c_{i,j} - p_{i,j} - b_{i,j} - e^4_{i,j} - d_{i,j} - q_{i,j}$ (single $10$-edge path).
- $(x_{i,j}, y_{i,j}) = (1, 1)$: $a_{i,j} - b_{i,j} - p_{i,j} - c_{i,j} - d_{i,j} - q_{i,j}$ ($6$-edge path) plus detached $4$-cycle $(e^1_{i,j}, e^2_{i,j}, e^4_{i,j}, e^3_{i,j})$.

Since $\mathrm{next}$ is a single cycle of length $m^2$ on $[m]^2$, the number of components of $\mathcal{T}(X(x, y))$ is exactly $1 + |\{(i, j) \in [m]^2 : x_{i,j} = y_{i,j} = 1\}|$. Setting $x = y = 0$ gives a single closed trail covering all edges (and every vertex has degree $\ge 2m \ge 2$), so $G_m$ is connected. $\square$

### 4. Fooling-Set Bound for KKP Strong PLS

Fix any KKP strong PLS on $G_m$ with proof labels in $\{0, 1\}^{\le s}$. For each $x \in \{0, 1\}^{m^2}$, write $\bar{x} = (1 - x_{i,j})_{i,j}$; by Lemma 1, $X(x, \bar{x})$ admits an accepting proof $P_x : V(G_m) \to \{0, 1\}^{\le s}$.

If $x \neq x'$ had $P_x = P_{x'} = P$, then on $(G_m, X(x, \bar{x}'), P)$ every $u \in L$ sees the same local input and neighbor proof labels as in $(X(x, \bar{x}), P_x)$ and accepts, and every $v \in R$ sees the same as in $(X(x', \bar{x}'), P_{x'})$ and accepts. Symmetrically every node accepts $(G_m, X(x', \bar{x}), P)$. By soundness and Lemma 1, $x_{i,j} \le x'_{i,j}$ and $x'_{i,j} \le x_{i,j}$ for all $(i, j)$, contradicting $x \neq x'$. Since $|\{0,1\}^{\le s}| = 2^{s+1} - 1 < 2^{s+1}$,
$$2^{m^2} \le (2^{s+1} - 1)^{8m} < 2^{8m(s+1)} \implies s > \frac{m}{8} - 1 = \frac{n}{64} - 1 = \frac{\Delta}{32} - 1.$$

## Proof Upgrade: Layered Relay Construction $G_m^{(r)}$ for LCP with Arbitrary Horizon $r \ge 1$

To rule out the stronger **LCP model** (Definition 2.2, p. 6) in which every node sees *all* IDs, *all* local input pairings $X_u$, and *all* proof labels within distance $r$, we separate $L$ from $R$ by distance exactly $2r + 1$ without introducing parallel edges or increasing $\Delta$.

### 5. Relay Subdivision Lemma

**Lemma 2 (Simple bipartite $(2r)$-layer relay subdivision).** *For any integers $m \ge 1$ and $r \ge 1$, replace each edge $\{\ell(i_{\mathrm{enc}}), \rho(j_{\mathrm{enc}})\}$ of a complete bipartite copy $K_{m,m}$ (indexed by $(i_{\mathrm{enc}}, j_{\mathrm{enc}}) \in \mathbb{Z}_m^2$ between a left type and a right type) by a disjoint family of $2r$ relay layers $M_{\tau, k} = \{m_{\tau, k, t} : t \in \mathbb{Z}_m\}$ ($k = 1, \dots, 2r$) and the $(2r+1)$-edge path*
$$\ell(i_{\mathrm{enc}}) - m_{\tau, 1, (i_{\mathrm{enc}} + j_{\mathrm{enc}}) \bmod m} - m_{\tau, 2, (i_{\mathrm{enc}} + 2j_{\mathrm{enc}}) \bmod m} - \cdots - m_{\tau, 2r, (i_{\mathrm{enc}} + 2rj_{\mathrm{enc}}) \bmod m} - \rho(j_{\mathrm{enc}}).$$
*Then (for all $m \ge 1$, with no primality requirement) the subdivided graph is simple and bipartite (with layer indices $0, 1, \dots, 2r+1$ alternating parity), every relay vertex has degree $2m$, endpoints in $L$ and $R$ retain their original degrees, and every path between $L$ and $R$ has length at least $2r + 1$.*

*Proof.* Distinct families $\tau \neq \tau'$ use disjoint relay vertex sets, and edges connect only consecutive layers $k$ and $k+1$ (so layer parity gives bipartiteness and every $L$–$R$ path has length $\ge 2r + 1$). Within a single family $\tau$:
- **Hop $0$** ($\ell(i_{\mathrm{enc}})$ to $m_{\tau, 1, u}$): $u \equiv i_{\mathrm{enc}} + j_{\mathrm{enc}} \pmod m$ uniquely determines $j_{\mathrm{enc}} = (u - i_{\mathrm{enc}}) \bmod m$.
- **Hop $k$** ($1 \le k \le 2r - 1$, $m_{\tau, k, u}$ to $m_{\tau, k+1, v}$): $u \equiv i_{\mathrm{enc}} + kj_{\mathrm{enc}}$ and $v \equiv i_{\mathrm{enc}} + (k+1)j_{\mathrm{enc}} \pmod m$ uniquely determine $j_{\mathrm{enc}} = (v - u) \bmod m$ and $i_{\mathrm{enc}} = (u - kj_{\mathrm{enc}}) \bmod m$.
- **Hop $2r$** ($m_{\tau, 2r, u}$ to $\rho(j_{\mathrm{enc}})$): $u \equiv i_{\mathrm{enc}} + 2rj_{\mathrm{enc}} \pmod m$ uniquely determines $i_{\mathrm{enc}} = (u - 2rj_{\mathrm{enc}}) \bmod m$.

Thus no two distinct pairs $(i_{\mathrm{enc}}, j_{\mathrm{enc}})$ share any edge. Each relay vertex $m_{\tau, k, u}$ has exactly $m$ edges toward layer $k-1$ and $m$ edges toward layer $k+1$ (one per $j_{\mathrm{enc}} \in \mathbb{Z}_m$), hence degree $2m$. $\square$

### 6. Applying Lemma 2 to $G_m$

Every one of the $10$ edge families $\tau \in \{e^1, e^2, e^3, e^4, a, b, c, d, p, q\}$ of $G_m$ is a complete bipartite graph $K_{m,m}$ between a vertex type in $L$ and a vertex type in $R$ (for $\tau = q$, encode $i_{\mathrm{enc}} = i$ at $w^1_i$ and $j_{\mathrm{enc}} = j' = (j+1) \bmod m$ at $z^0_{j'}$; for the other $9$ families, $i_{\mathrm{enc}} = i$ and $j_{\mathrm{enc}} = j$). Applying Lemma 2 produces $G_m^{(r)}$ with:
- $V(G_m^{(r)}) = L \cup \mathcal{M} \cup R$, where $\mathcal{M} = \bigcup_{k=1}^{2r} V_k$ ($V_k = \bigcup_\tau M_{\tau, k}$), so $|\mathcal{M}| = 20rm$ and $n = |V(G_m^{(r)})| = (20r + 8)m$;
- $|E(G_m^{(r)})| = 10(2r + 1)m^2$;
- all degrees even ($2m$ on $\mathcal{M}$ and $u^0, v^0, w^0, w^1, z^0, z^1$; $4m$ on $u^1, v^1$), so $\Delta = 4m$;
- $\mathrm{dist}_{G_m^{(r)}}(L, R) = 2r + 1$.

Define $X^{(r)}(x, y)$ by keeping the exact same pairings at $L$ (using each strand's first relay edge) and $R$ (using each strand's last relay edge), and assigning at every relay vertex $m_{\tau, k, u} \in \mathcal{M}$ the **fixed** straight-through pairing (independent of $x, y$) linking the layer-$(k-1)$ edge of strand $(\tau, i_{\mathrm{enc}}, j_{\mathrm{enc}})$ to its layer-$(k+1)$ edge for each $j_{\mathrm{enc}} \in \mathbb{Z}_m$. Since every original edge of $G_m$ becomes a rigid length-$(2r+1)$ path in the transition graph, $\mathcal{T}(X^{(r)}(x, y))$ has the exact same component count $1 + |\{(i, j) : x_{i,j} = y_{i,j} = 1\}|$ as $\mathcal{T}(X(x, y))$, and setting $x = y = 0$ shows $G_m^{(r)}$ is connected.

### 7. Fooling-Set Lower Bound for LCP with Horizon $r$

Fix any LCP verifier $A$ with local horizon $r$ and proof size $s$ on $G_m^{(r)}$. For each $x \in \{0, 1\}^{m^2}$, let $P_x : V(G_m^{(r)}) \to \{0, 1\}^{\le s}$ be an accepting proof for $(G_m^{(r)}, X^{(r)}(x, \bar{x}))$.

**Claim.** *If $x \neq x'$, then $P_x|_{\mathcal{M}} \neq P_{x'}|_{\mathcal{M}}$.*

*Proof.* Suppose for contradiction that $P_x|_{\mathcal{M}} = P_{x'}|_{\mathcal{M}}$. Define the spliced proof $P : V(G_m^{(r)}) \to \{0, 1\}^{\le s}$ by
$$P(w) = \begin{cases} P_x(w) & \text{if } w \in L \cup \mathcal{M}, \\ P_{x'}(w) & \text{if } w \in R. \end{cases}$$
Evaluate $A$ on $(G_m^{(r)}, X^{(r)}(x, \bar{x}'), P)$ at every vertex $w \in V(G_m^{(r)})$:
- If $w \in L \cup V_1 \cup \dots \cup V_r$ (layer index $\le r$), every vertex in the closed ball $V[w, r]$ has layer index $\le 2r$, so $V[w, r] \subseteq L \cup \mathcal{M}$. On $L \cup \mathcal{M}$, both $X^{(r)}(x, \bar{x}')$ and $P$ agree identically with $(X^{(r)}(x, \bar{x}), P_x)$ (and the graph topology and IDs are fixed). Thus $A(G_m^{(r)}[w, r], P[w, r], w) = A(G_m^{(r)}[w, r], P_x[w, r], w) = 1$.
- If $w \in V_{r+1} \cup \dots \cup V_{2r} \cup R$ (layer index $\ge r + 1$), every vertex in $V[w, r]$ has layer index $\ge 1$, so $V[w, r] \subseteq \mathcal{M} \cup R$. On $\mathcal{M} \cup R$, both $X^{(r)}(x, \bar{x}')$ and $P$ agree identically with $(X^{(r)}(x', \bar{x}'), P_{x'})$. Thus $A$ outputs $1$ at $w$.

(Even if a verifier could also inspect the *names* of edges crossing out of $V[w, r]$, the graph topology and the pairings at $V_{2r}$ and $V_1$ are fixed independently of $x, y$.) Hence all vertices accept $(X^{(r)}(x, \bar{x}'), P)$, and symmetrically all vertices accept $(X^{(r)}(x', \bar{x}), P)$. By soundness and Lemma 1, $x_{i,j} \le x'_{i,j}$ and $x'_{i,j} \le x_{i,j}$ for all $(i, j)$, contradicting $x \neq x'$. $\square$

Counting proof assignments on $\mathcal{M}$ ($|\mathcal{M}| = 20rm$) gives
$$2^{m^2} \le (2^{s+1} - 1)^{20rm} < 2^{20rm(s+1)} \implies s > \frac{m}{20r} - 1 = \frac{\Delta}{80r} - 1 = \frac{n}{20r(20r + 8)} - 1.$$

## Extensions: Intermediate $\Delta$ and Directed Eulerian Tours

- **Intermediate $\Delta$ ($G_{m,t}$ and $G_{m,t}^{(r)}$):** For any $m \ge 1$ and $t \ge 3$, attach a simple cycle $C_t = (w^0_0, \gamma_1, \dots, \gamma_{t-1})$ to $w^0_0 \in L$, splicing $C_t$ into the fixed pairing at $w^0_0$ between the $c_{0,0}$ and $p_{0,0}$ (first relay) edges, with fixed pairings at $\gamma_1, \dots, \gamma_{t-1}$. This keeps simplicity, connectedness, even degrees, $\Delta = 4m$ (since $\deg(w^0_0) = 2m + 2 \le 4m$ for $m \ge 1$), $\mathrm{dist}(L, R) = 2r + 1$, and exact component count $1 + |\{(i,j) : x_{i,j} = y_{i,j} = 1\}|$. Putting $P(w) = P_x(w)$ for $w \in L \cup \mathcal{M} \cup (V(C_t) \setminus \{w^0_0\})$ and $P(w) = P_{x'}(w)$ for $w \in R$ preserves acceptance at every node (since $\mathrm{dist}(V(C_t) \setminus \{w^0_0\}, R) \ge 2r + 2$), yielding $s(n) > \frac{\Delta}{80r} - 1 = \Omega(\Delta / r)$ for $n = (20r + 8)m + t - 1$ (and for KKP on $G_{m,t}$, matching $P_x, P_{x'}$ on $L \cup R$ [$8m$ vertices] while keeping $P_x$ on $V(C_t) \setminus \{w^0_0\}$ gives $s(n) > \frac{\Delta}{32} - 1 = \Omega(\Delta)$ for $n = 8m + t - 1$, covering all $n = 8m$ and $n \ge 8m + 2$).
- **Directed Eulerian tours ($G_m^{\mathrm{dir}}$ and $G_m^{\mathrm{dir},(r)}$):** Replace each $2$-degree switch by a $3$-degree switch on $12$ vertex types ($L = \{u^1_i, u^0_i, u^2_i, u^3_i, w^0_i, w^1_i\}$, $R = \{v^1_j, v^0_j, v^2_j, v^3_j, z^0_j, z^1_j\}$, $n = 12m$) with $16$ directed edges per block ($16m^2$ total, simple even ignoring orientations — zero self-loops, parallel, or antiparallel edges):
  - $o^1 = (u^1_i, v^1_j)$; $o^2 = (u^1_i, v^0_j, u^0_i, v^1_j)$;
  - $p^1 = (v^1_j, u^2_i, v^2_j, u^1_i)$; $p^2 = (v^1_j, u^3_i, v^3_j, u^1_i)$;
  - $a_{\mathrm{out}} \to b_{\mathrm{in}} = (u^1_i, z^0_j, w^0_i, v^1_j)$; $b_{\mathrm{out}} \to a_{\mathrm{in,next}} = (v^1_j, w^1_i, z^1_j, u^1_{i'})$.
  Alice switches at $u^1_i$ (mapping $(a_{\mathrm{in}}, p^1_{\mathrm{in}}, p^2_{\mathrm{in}})$ to $(a_{\mathrm{out}}, o^1, o^2_{\mathrm{out}})$ if $x_{i,j}=1$, and to $(o^1, o^2_{\mathrm{out}}, a_{\mathrm{out}})$ if $x_{i,j}=0$); Bob switches at $v^1_j$ (mapping $(b_{\mathrm{in}}, o^1, o^2_{\mathrm{in}})$ to $(b_{\mathrm{out}}, p^1_{\mathrm{out}}, p^2_{\mathrm{out}})$ if $y_{i,j}=1$, and to $(p^1_{\mathrm{out}}, p^2_{\mathrm{out}}, b_{\mathrm{out}})$ if $y_{i,j}=0$). All internal length-$3$ paths are fixed, giving exact component count $1 + 2|\{(i, j) : x_{i,j} = y_{i,j} = 1\}|$:
  - $(1, 1)$: $a_{\mathrm{in}} \to a_{\mathrm{out}} \to b_{\mathrm{in}} \to b_{\mathrm{out}} \to a_{\mathrm{in,next}}$ plus two detached directed cycles $o^1 \to p^1 \to o^1$ and $o^2 \to p^2 \to o^2$;
  - $(1, 0)$: $a_{\mathrm{in}} \to a_{\mathrm{out}} \to b_{\mathrm{in}} \to p^1 \to o^1 \to p^2 \to o^2 \to b_{\mathrm{out}} \to a_{\mathrm{in,next}}$;
  - $(0, 1)$: $a_{\mathrm{in}} \to o^1 \to p^1 \to o^2 \to p^2 \to a_{\mathrm{out}} \to b_{\mathrm{in}} \to b_{\mathrm{out}} \to a_{\mathrm{in,next}}$;
  - $(0, 0)$: $a_{\mathrm{in}} \to o^1 \to p^2 \to a_{\mathrm{out}} \to b_{\mathrm{in}} \to p^1 \to o^2 \to b_{\mathrm{out}} \to a_{\mathrm{in,next}}$.
  For KKP strong PLS, $2^{m^2} < 2^{12m(s+1)}$ yields $s(12m) > \frac{m}{12} - 1 = \frac{n}{144} - 1$. All $16$ arc families cross between $L$ and $R$ as exact $K_{m,m}$ copies (for $a_{\mathrm{in,next}} = (z^1_j, u^1_{i'})$, encode $i_{\mathrm{enc}} = i'$ at $u^1_{i'} \in L$ and $j_{\mathrm{enc}} = j$ at $z^1_j \in R$, orienting the relay path from layer $2r+1$ down to layer $0$: $z^1_j \to m_{\mathrm{an}, 2r, (i' + 2rj) \bmod m} \to \dots \to m_{\mathrm{an}, 1, (i' + j) \bmod m} \to u^1_{i'}$). Applying Lemma 2 yields $G_m^{\mathrm{dir},(r)}$ on $n = (32r + 12)m$ vertices ($|\mathcal{M}| = 32rm$, $16(2r+1)m^2$ arcs, $\Delta = 6m$, simple even ignoring orientations, balanced, $\mathrm{dist}(L, R) = 2r + 1$), giving $s(n) > \frac{m}{32r} - 1 = \frac{n}{32r(32r + 12)} - 1$.

## Scope and Non-Claims

- This proof is **not externally peer-reviewed and not formalized in Lean 4**.
- It disproves $O(\log n)$-bit (and $o(n)$-bit) proofs for Eulerian tours (encoded as local edge-pairings $X_v$) in the **strong** formulation (§2.3, p. 7) of **both** the LCP model (§§2.1–2.2, pp. 5–6, Def. 2.2) for every constant local horizon $r \ge 0$ (and indeed all $r = o(\sqrt{n / \log n})$) **and** the Korman–Kutten–Peleg 1-round strong PLS model (§3.1, p. 8) — holding even when all nodes know the entire graph topology $G$, all node identifiers, and have unbounded local computation.
- It does **not** apply to the **weak** proof variant (§2.3, p. 7): under Göös–Suomela's definition, a weak PLS still must reject every invalid edge-pairing $X \notin \mathcal{P}(G)$ for every proof $P$, so it does not merely reduce to certifying connectedness and even degrees; our fooling-set lower bound fails for weak PLS only because a weak prover may choose a single valid tour $X^*(G)$ per graph rather than having to accept $2^{m^2}$ adversarially chosen tours. Nor does it apply to alternative non-pairing tour encodings whose local input already supplies global traversal order (such as global edge timestamps $1, \dots, |E|$).
- The remaining open problems in Section 8 of Göös–Suomela (Problems 1, 2, 4, and 5) are out of scope of this target.
