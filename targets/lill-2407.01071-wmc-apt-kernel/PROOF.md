# Polynomial Kernel for Weighted Max-Cut Above Poljak–Turzík (`WMC-APT`)

- **Target:** `lill-2407.01071-wmc-apt-kernel`
- **Primary Sources:**
  - Jonas Lill, Kalina Petrova, and Simon Weber, *"Linear-Time MaxCut in Multigraphs Parameterized Above the Poljak-Turzík Bound"*, *IPEC 2024* / *Algorithmica* **87**:983–1007 (2025), `arXiv:2407.01071v1`, §5 (*Kernelization*, `main.tex:423`).
  - Michael Etscheid and Matthias Mnich, *"Linear Kernels and Linear-Time Algorithms for Finding Large Cuts"*, *ISAAC 2016* / *Algorithmica* **80**(9):2574–2615 (2018), `doi:10.1007/s00453-017-0388-z`, §6 (p. 2613).
  - Robert Crowston, Mark Jones, Gabriele Muciaccia, Geevarghese Philip, Ashutosh Rai, and Saket Saurabh, *"Polynomial Kernels for $\lambda$-extendible Properties Parameterized Above the Poljak-Turzík Bound"*, `LIPIcs.FSTTCS.2013.43`, pp. 43–54 (`doi:10.4230/LIPIcs.FSTTCS.2013.43`; `arXiv:1310.2928v1`, `lambdakernel.tex:305–312`), §6 (weighted Max-Cut case).
- **Verdict:** **RESOLVED (AFFIRMATIVE).** Weighted Max-Cut Above Poljak–Turzík (`WMC-APT`, positive integer edge weights $w : E \to \mathbb{Z}_{\ge 1}$, equivalently loopless multigraphs) admits a deterministic $\mathrm{poly}(|V| + |E| + \log w_{\max} + \log k)$-time kernel with **$O(k^9)$ vertices**, **positive integer edge weights $\le O(k^5)$** (total bit-size $O(k^{18} \log k)$), and integer parameter $k^* \le k$.
- **Scope Exclusions (NOT claimed):** General weighted $\lambda$-extendible `APT(\Pi)` beyond Max-Cut and unnormalized positive real edge weights $w : E \to \mathbb{R}_{>0}$ remain open / outside scope.
- **Verification Script:** `verify.py` (exact, deterministic, zero-float; `.venv/bin/python -B -W error -u targets/lill-2407.01071-wmc-apt-kernel/verify.py`).
- **Date:** 2026-12-30.

---

# Part I: Polynomial Kernel for Weighted Max-Cut Above Poljak–Turzík

## 1.1 Formal Problem Definition & Notation

Let $G = (V, E)$ be a finite simple graph with positive edge weights $w : E \to \mathbb{R}_{> 0}$ (for kernelization, positive integers $w : E \to \mathbb{Z}_{\ge 1}$; note that positive integer-weighted simple graphs are equivalent to unweighted multigraphs without loops by interpreting $w(e)$ as edge multiplicity). For any subgraph $H \subseteq G$, write $w(H) := \sum_{e \in E(H)} w(e)$, and let $\mathrm{msf}(H, w)$ denote the weight of a minimum-weight spanning forest of $H$ (written $\mathrm{mst}(H, w)$ when $H$ is connected). For a cut $(A, V \setminus A)$, its weight is $w(E_G(A, V \setminus A))$, and $\mathrm{mc}(G, w)$ is the maximum cut weight. The **Poljak–Turzík bound** (Poljak & Turzík 1986) is
$$\mathrm{pt}(G, w) := \frac{w(G)}{2} + \frac{\mathrm{msf}(G, w)}{4},$$
and the **excess** of $(G, w)$ above the Poljak–Turzík bound is
$$\mathrm{ex}_w(G) := \mathrm{mc}(G, w) - \mathrm{pt}(G, w) \ge 0.$$
Notice that for any graph $G$ with $w : E \to \mathbb{Z}_{\ge 1}$, we have $4\,\mathrm{ex}_w(G) \in \mathbb{Z}_{\ge 0}$.

**Weighted Max-Cut Above Poljak–Turzík (`WMC-APT`):**
- **Input:** A connected simple graph $G = (V, E)$, edge weights $w : E \to \mathbb{Z}_{\ge 1}$, and parameter $k \in \frac{1}{4}\mathbb{Z}_{\ge 0}$ (or $k \in \mathbb{Z}_{\ge 0}$; see Section 1.6 for exact integer-parameter output).
  *(Disconnected inputs, as in Lill–Petrova–Weber 2024/2025 Thm. 3, are handled identically because $\mathrm{ex}_w(G)$ sums over all blocks of all connected components.)*
- **Question:** Is $\mathrm{ex}_w(G) \ge k$?

For any edge-weighted graph $(G, w)$ with $E(G) \neq \emptyset$, denote $w_{\max}(G) := \max_{e \in E(G)} w(e)$ and $w_{\min}(G) := \min_{e \in E(G)} w(e)$. A weighted graph is **$c$-uniform** (or **uniform**) if $w(e) = c$ for all $e \in E(G)$. A **uniform-clique-forest** is a weighted graph whose $2$-connected components (blocks) are all uniform cliques (possibly with different uniform weights on different blocks).

---

## 1.2 Two Fundamental Structural Excess Theorems for $2$-Connected Weighted Graphs

We first give a short, completely self-contained proof of the DFS-tree cut bound (Gutin & Yeo 2024; noted in `arXiv:2407.01071v1` §5), and then establish two new universal structural lower bounds on $\mathrm{ex}_w(G)$ for $2$-connected weighted graphs.

### Lemma 1.1 (DFS-Tree Cut Bound)
Let $(G, w)$ be a connected weighted simple graph ($w : E \to \mathbb{R}_{> 0}$) and let $D$ be any rooted DFS-tree of $G$. Then
$$\mathrm{mc}(G, w) \ge \frac{w(G)}{2} + \frac{w(D)}{4}, \qquad \text{and hence} \qquad \mathrm{ex}_w(G) \ge \frac{w(D) - \mathrm{mst}(G, w)}{4}.$$

**Proof.**
Let $r$ be the root of $D$, and for each $v \in V(G)$ let $\mathrm{depth}_D(v)$ be its distance from $r$ in $D$. Partition $E(D)$ into
$$F_{\mathrm{even}} := \bigl\{(p, c) \in E(D) : \mathrm{depth}_D(p) \text{ is even}\bigr\}, \qquad F_{\mathrm{odd}} := \bigl\{(p, c) \in E(D) : \mathrm{depth}_D(p) \text{ is odd}\bigr\},$$
where $p$ denotes the parent of $c$ in $D$.

Consider the spanning subgraph $(V(G), F_{\mathrm{even}})$. Every vertex of odd depth $2d + 1$ has a unique parent in $D$ (of even depth $2d$) and has no incident edge of $F_{\mathrm{even}}$ going to its children; every vertex of even depth $2d$ is incident only to its children in $F_{\mathrm{even}}$. Hence the connected components $S_1, \dots, S_t$ of $(V(G), F_{\mathrm{even}})$ are pairwise vertex-disjoint stars (possibly singletons $K_1$). Moreover, each star $S_j$ is an **induced** star in $G$: any two leaves $c_1, c_2$ of $S_j$ are distinct children of the same parent $p$ in the DFS-tree $D$, so neither is an ancestor of the other, and the DFS-tree property forbids any edge $\{c_1, c_2\} \in E(G)$.

Construct a random cut $(A, V \setminus A)$ of $G$ by choosing an independent uniform bit $b_j \in \{0, 1\}$ for each star $S_j$: place the center of $S_j$ on side $b_j$ and all leaves of $S_j$ on side $1 - b_j$.
- Every edge $e \in F_{\mathrm{even}}$ joins the center and a leaf of some $S_j$, so it crosses the cut with probability $1$.
- Every edge $e \in E(G) \setminus F_{\mathrm{even}}$ has its two endpoints in **distinct** components $S_i \neq S_j$ (because each $S_j$ is an induced star!), so its endpoints receive independent uniform bits and $e$ crosses the cut with probability $\frac{1}{2}$.

By linearity of expectation,
$$\mathrm{mc}(G, w) \ge \mathbb{E}\bigl[w(E_G(A, V \setminus A))\bigr] = w(F_{\mathrm{even}}) + \frac{1}{2}\bigl(w(G) - w(F_{\mathrm{even}})\bigr) = \frac{w(G)}{2} + \frac{w(F_{\mathrm{even}})}{2}.$$
The identical argument on $(V(G), F_{\mathrm{odd}})$ (whose components are $\{r\}$ plus induced stars centered at odd-depth vertices) yields $\mathrm{mc}(G, w) \ge \frac{w(G)}{2} + \frac{w(F_{\mathrm{odd}})}{2}$. Since $w(F_{\mathrm{even}}) + w(F_{\mathrm{odd}}) = w(D)$, we have $\max(w(F_{\mathrm{even}}), w(F_{\mathrm{odd}})) \ge \frac{w(D)}{2}$, giving $\mathrm{mc}(G, w) \ge \frac{w(G)}{2} + \frac{w(D)}{4}$. Subtracting $\mathrm{pt}(G, w)$ gives $\mathrm{ex}_w(G) \ge \frac{w(D) - \mathrm{mst}(G, w)}{4}$. $\blacksquare$

---

### Theorem A (Universal $2$-Connected Heavy-DFS Spread Theorem)
Let $(G, w)$ be any $2$-connected simple graph ($|V(G)| \ge 3$) with $w : E(G) \to \mathbb{R}_{> 0}$. Let $e_{\min} = \{r, y\} \in E(G)$ satisfy $w(e_{\min}) = w_{\min}(G)$, and let $D$ be any **heavy-first DFS-tree** of $(G, w)$ rooted at $r$ (at every step, whenever DFS explores from a vertex $u$ to an unvisited neighbor, it selects an unvisited neighbor $v \in N_G(u)$ maximizing $w(u, v)$, breaking ties arbitrarily). Then:
$$w(D) - \mathrm{mst}(G, w) \ge w_{\max}(G) - w_{\min}(G),$$
and consequently
$$\mathrm{ex}_w(G) \ge \frac{w_{\max}(G) - w_{\min}(G)}{4}.$$

**Proof.**
If $w_{\max}(G) = w_{\min}(G)$, the inequality is trivial ($0 \ge 0$). Assume $w_{\max}(G) > w_{\min}(G)$. Let $n = |V(G)|$. For every $\tau \in [w_{\min}(G), w_{\max}(G))$, let $G_{\le \tau} := (V(G), \{e \in E(G) : w(e) \le \tau\})$, let $D_{\le \tau} := (V(G), \{e \in E(D) : w(e) \le \tau\})$, and let $c(H)$ denote the number of connected components of a graph $H$.

First, we express $w(D) - \mathrm{mst}(G, w)$ via the exact layer-cake integral:
- For any spanning tree $S$ of $G$, each edge $e \in S$ satisfies $w(e) = w_{\min}(G) + \int_{w_{\min}(G)}^{w_{\max}(G)} \mathbf{1}_{w(e) > \tau}\, d\tau$, so summing over all $n - 1$ edges of $S$ yields
  $$w(S) = (n - 1) w_{\min}(G) + \int_{w_{\min}(G)}^{w_{\max}(G)} \bigl|\{e \in S : w(e) > \tau\}\bigr|\, d\tau.$$
- Let $T$ be an MST produced by Kruskal's algorithm. After processing all edges of weight $\le \tau$, the forest $T_{\le \tau}$ spans every connected component of $G_{\le \tau}$, so $|E(T_{\le \tau})| = n - c(G_{\le \tau})$ and hence $|\{e \in T : w(e) > \tau\}| = (n - 1) - (n - c(G_{\le \tau})) = c(G_{\le \tau}) - 1$.
- Likewise, since $D_{\le \tau}$ is a spanning forest of $G_{\le \tau}$, $|\{e \in D : w(e) > \tau\}| = c(D_{\le \tau}) - 1$.

Therefore,
$$w(D) - \mathrm{mst}(G, w) = \int_{w_{\min}(G)}^{w_{\max}(G)} \bigl(c(D_{\le \tau}) - c(G_{\le \tau})\bigr)\, d\tau.$$

We now claim that **$c(D_{\le \tau}) \ge c(G_{\le \tau}) + 1$ for every $\tau \in [w_{\min}(G), w_{\max}(G))$**. Fix any such $\tau$.

1. **$D$ contains at least one edge of weight $> \tau$:**
   Pick $e_{\max} = \{u, v\} \in E(G)$ with $w(e_{\max}) = w_{\max}(G) > \tau$. Since $D$ is a DFS-tree, one endpoint is an ancestor of the other; without loss of generality $u$ is a strict ancestor of $v$ in $D$. At the moment DFS first arrives at $u$, $v$ is unvisited, so the first recursive call from $u$ explores a tree edge $(u, w_1) \in E(D)$ with $w(u, w_1) \ge w(u, v) = w_{\max}(G) > \tau$ by the heavy-first rule.

2. **Choose a minimum-depth heavy tree edge:**
   Among all tree edges $(p, q) \in E(D)$ (parent $p$, child $q$) with $w(p, q) > \tau$, pick $f = (z_i, z_{i+1})$ minimizing $i := \mathrm{depth}_D(z_i)$. Let $r = z_0, z_1, \dots, z_i$ be the tree path in $D$ from $r$ to $z_i$. By minimality of $i$, every edge $(z_j, z_{j+1})$ for $0 \le j < i$ has weight $w(z_j, z_{j+1}) \le \tau$. Let $T_{z_{i+1}} \subseteq V(G)$ be the vertex set of the subtree of $D$ rooted at $z_{i+1}$.

   - **Case 1 ($i = 0$, so $z_i = r$):**
     Since $G$ is $2$-connected, $G - r$ is connected. When DFS starts at $r$ and moves to its first child $z_1$, all of $V(G) \setminus \{r\}$ is unvisited and connected in $G - r$, so the recursive call on $z_1$ visits every vertex of $V(G) \setminus \{r\}$ before returning to $r$. Hence $z_1$ is the unique child of $r$ in $D$, $z_{i+1} = z_1$, and $T_{z_1} = V(G) \setminus \{r\}$. Since $w(r, z_1) > \tau \ge w_{\min}(G) = w(r, y)$, we have $y \in T_{z_1} \setminus \{z_1\}$. The unique path between $r$ and $y$ in $D$ starts with $(r, z_1) \notin E(D_{\le \tau})$, so $r$ and $y$ lie in **different** connected components of $D_{\le \tau}$. Yet $e_{\min} = \{r, y\} \in E(G_{\le \tau})$, so $r$ and $y$ lie in the **same** connected component of $G_{\le \tau}$. Since $D_{\le \tau} \subseteq G_{\le \tau}$, this component of $G_{\le \tau}$ splits into at least two components in $D_{\le \tau}$, giving $c(D_{\le \tau}) \ge c(G_{\le \tau}) + 1$.

   - **Case 2 ($i \ge 1$, so $z_i \neq r$):**
     Then $r \notin \{z_i\} \cup T_{z_{i+1}}$, so both $T_{z_{i+1}}$ and $V(G) \setminus (\{z_i\} \cup T_{z_{i+1}})$ are nonempty. Since $G$ is $2$-connected, $G - z_i$ is connected, so there exists an edge $b = \{x, t\} \in E(G)$ with $t \in T_{z_{i+1}}$ and $x \in V(G) \setminus (\{z_i\} \cup T_{z_{i+1}})$. Because $D$ is a DFS-tree and every descendant of $t$ lies inside $T_{z_{i+1}}$, $x$ must be a strict ancestor of $t$ outside $T_{z_{i+1}} \cup \{z_i\}$; hence $x = z_j$ for some $0 \le j < i$.
     Consider the moment during heavy-first DFS when DFS is at $z_j$ and chooses to traverse the tree edge $(z_j, z_{j+1})$. Because $j + 1 \le i$, $t$ lies in the subtree $T_{z_{j+1}}$ and was therefore **unvisited** at that moment. By the heavy-first rule and minimality of $i$,
     $$w(z_j, t) \le w(z_j, z_{j+1}) \le \tau.$$
     Hence $b = \{z_j, t\} \in E(G_{\le \tau})$, so $z_j$ and $t$ lie in the **same** connected component of $G_{\le \tau}$. Yet the unique path in $D$ from $z_j$ to $t$ contains $(z_i, z_{i+1}) \notin E(D_{\le \tau})$, so $z_j$ and $t$ lie in **different** connected components of $D_{\le \tau}$. Again $D_{\le \tau} \subseteq G_{\le \tau}$ implies $c(D_{\le \tau}) \ge c(G_{\le \tau}) + 1$.

Integrating $c(D_{\le \tau}) - c(G_{\le \tau}) \ge 1$ over $[w_{\min}(G), w_{\max}(G))$ gives $w(D) - \mathrm{mst}(G, w) \ge w_{\max}(G) - w_{\min}(G)$. Combining with Lemma 1.1 yields $\mathrm{ex}_w(G) \ge \frac{w_{\max}(G) - w_{\min}(G)}{4}$. $\blacksquare$

---

We next prove two short auxiliary lemmas needed for Theorem B.

### Lemma 1.2 (Induced $P_3$ with Connected Complement)
Every $2$-connected simple graph $G$ that is not a clique contains an induced $3$-vertex path $P = (a, b, c)$ ($ab, bc \in E(G)$, $ac \notin E(G)$) such that $G - \{a, b, c\}$ is connected and nonempty.

**Proof.**
We first recall the elementary DFS-tree sublemma (Etscheid & Mnich 2018, Lemma 2): *if $H$ is $2$-connected and $H - r$ is not $2$-connected for some $r \in V(H)$, then $H - r$ contains an induced $P_3$ $P''$ such that $H - V(P'')$ is connected (and contains $r$).*
Indeed, let $v$ be a cut vertex of $H - r$ and $Z_1, Z_2$ be two distinct blocks of $H - r$ containing $v$. For $i \in \{1, 2\}$, let $u_i \in V(Z_i) \setminus \{v\}$ minimize distance to $r$ in $H - v$ along a shortest $[r, u_i]$-path $P_i \subseteq H - v$ (note $P_i$ is disjoint from $V(Z_{3-i}) \setminus \{v\}$ because $v$ separates $Z_1 \setminus \{v\}$ from $Z_2 \setminus \{v\}$ in $H - r$). Let $T_i$ be a DFS-tree of $Z_i$ rooted at $v$ with $u_i$ as the first child of $v$ whenever $v u_i \in E(H)$, and let $w_i$ be a deepest neighbor of $v$ in $T_i$. Then $P'' = (w_1, v, w_2)$ is an induced $P_3$ in $H - r$. To see that $H - V(P'')$ is connected, take any $x \in V(H) \setminus V(P'')$:
- If $x \in V(Z_1) \setminus \{v, w_1\}$ (so $|V(Z_1)| \ge 3$ and $Z_1$ is $2$-connected): $v$ has at least two neighbors in $Z_1$, so $u_1 \neq w_1$ (by choice of $T_1$); every child subtree of $w_1$ in $T_1$ has a back-edge strictly above $w_1$ (since $Z_1$ is $2$-connected) and not to $v$ (since $w_1$ is the deepest neighbor of $v$), so $Z_1 - \{v, w_1\}$ is connected and reaches $r$ via $P_1 \subseteq H - V(P'')$. Symmetrically for $x \in V(Z_2) \setminus \{v, w_2\}$.
- If $x \notin V(Z_1) \cup V(Z_2)$: by $2$-connectedness of $H$, there are two internally vertex-disjoint $[x, r]$-paths $Q_1, Q_2$ in $H$. If $x$ reaches $V(Z_1) \cup V(Z_2)$ in $H - r$, let $y \in V(Z_1) \cup V(Z_2)$ be nearest to $x$ in $H - r$; since $Z_1, Z_2$ are blocks of $H - r$, $y$ separates $x$ from $(V(Z_1) \cup V(Z_2)) \setminus \{y\}$ in $H - r$. Thus every $[x, r]$-path intersecting $V(Z_1) \cup V(Z_2)$ contains $y$, so at most one of $Q_1, Q_2$ can intersect $V(Z_1) \cup V(Z_2)$, leaving the other wholly inside $H - V(P'')$.

Now let $G$ be any $2$-connected non-clique (hence $|V(G)| \ge 4$). Pick any induced $P_3$ $(a, b, c)$ in $G$.
- If $G - \{a, b, c\}$ is connected, we are done (it is nonempty since $|V(G)| \ge 4$).
- Otherwise $G - \{a, b, c\}$ is disconnected (so necessarily $|V(G)| \ge 5$).
  - If $G - a$ is not $2$-connected, applying the sublemma to $(G, a)$ yields an induced $P_3$ $P''$ in $G - a$ with $G - V(P'')$ connected and containing $a$.
  - If $G - a$ is $2$-connected, set $H := G - a$. Then $H - b = G - \{a, b\}$ has order $|V(G)| - 2 \ge 3$ and cannot be $2$-connected (otherwise $(H - b) - c = G - \{a, b, c\}$ would be connected, contradiction). Applying the sublemma to $(H, b)$ yields an induced $P_3$ $P''$ in $H - b \subseteq G$ such that $H - V(P'')$ is connected and contains $b$. Since $ab \in E(G)$ and $a \notin V(P'')$, $G - V(P'') = (H - V(P'')) + a$ is connected and nonempty. $\blacksquare$

### Lemma 1.3 (Even-Clique Minimum-Weight Excess)
For every integer $s \ge 1$ and every positive weighting $w : E(K_{2s}) \to \mathbb{R}_{> 0}$,
$$\mathrm{ex}_w(K_{2s}) \ge \frac{\mathrm{mst}(K_{2s}, w)}{4(2s - 1)} \ge \frac{w_{\min}(K_{2s})}{4}.$$

**Proof.**
Let $P$ be a uniformly random Hamiltonian path of $K_{2s}$ ($2s - 1$ edges). By symmetry, every edge of $K_{2s}$ belongs to $P$ with probability $\frac{2s - 1}{\binom{2s}{2}} = \frac{1}{s}$. Since every Hamiltonian path is a spanning tree of $K_{2s}$,
$$\mathrm{mst}(K_{2s}, w) \le \mathbb{E}[w(P)] = \frac{1}{s} w(K_{2s}) \implies w(K_{2s}) \ge s\,\mathrm{mst}(K_{2s}, w).$$
Now let $(A, B)$ be a uniformly random balanced cut of $K_{2s}$ with $|A| = |B| = s$. Every edge crosses $(A, B)$ with probability $\frac{s^2}{\binom{2s}{2}} = \frac{s}{2s - 1} = \frac{1}{2} + \frac{1}{2(2s - 1)}$. Hence
$$\mathrm{mc}(K_{2s}, w) \ge \mathbb{E}[w(A, B)] = \frac{w(K_{2s})}{2} + \frac{w(K_{2s})}{2(2s - 1)} \ge \frac{w(K_{2s})}{2} + \frac{s}{2(2s - 1)}\mathrm{mst}(K_{2s}, w).$$
Writing $\frac{s}{2(2s - 1)} = \frac{2s}{4(2s - 1)} = \frac{1}{4} + \frac{1}{4(2s - 1)}$ and using $\mathrm{mst}(K_{2s}, w) \ge (2s - 1) w_{\min}(K_{2s})$ gives
$$\mathrm{ex}_w(K_{2s}) \ge \frac{\mathrm{mst}(K_{2s}, w)}{4(2s - 1)} \ge \frac{w_{\min}(K_{2s})}{4}. \qquad \blacksquare$$

---

### Theorem B (Universal $2$-Connected Non-Odd-Clique Excess Theorem)
Let $(G, w)$ be any $2$-connected simple graph ($|V(G)| \ge 3$) with $w : E(G) \to \mathbb{R}_{> 0}$ such that $G$ is **not** an odd clique ($G \not\cong K_{2r+1}$). Then:
1. If $G \cong K_{2s}$ is an even clique, $\mathrm{ex}_w(G) \ge \frac{w_{\max}(G)}{8}$.
2. In general (for every $2$-connected non-odd-clique $G$),
   $$\mathrm{ex}_w(G) \ge \frac{w_{\max}(G)}{12}.$$
*(Remark on sharpness: on the weighted diamond $K_4 - e$ with chord weight $2$ and four outer edges of weight $1$, we have $w(G) = 6$, $\mathrm{mst} = 3$, $\mathrm{pt} = \frac{15}{4}$, $\mathrm{mc} = 4$, and $\mathrm{ex}_w = \frac{1}{4} = \frac{w_{\max}}{8}$; thus no constant larger than $\frac{1}{8}$ can hold in general.)*

**Proof.**
Write $W := w_{\max}(G)$ and $w_0 := w_{\min}(G)$. By Theorem A, $\mathrm{ex}_w(G) \ge \frac{W - w_0}{4}$.
1. **If $G \cong K_{2s}$ is an even clique:** By Lemma 1.3, $\mathrm{ex}_w(G) \ge \frac{w_0}{4}$. Hence
   $$\mathrm{ex}_w(G) \ge \max\left(\frac{W - w_0}{4},\; \frac{w_0}{4}\right) \ge \frac{1}{2}\cdot\frac{W - w_0}{4} + \frac{1}{2}\cdot\frac{w_0}{4} = \frac{W}{8}.$$
2. **If $G$ is not a clique:** By Lemma 1.2, $G$ contains an induced $P_3$ $(a, b, c)$ ($ab, bc \in E(G)$, $ac \notin E(G)$) such that $G' := G - \{a, b, c\}$ is connected and nonempty. Take a cut $C'$ of $G'$ of weight $w(C') \ge \frac{w(G')}{2} + \frac{\mathrm{mst}(G', w)}{4}$. Consider the two cuts of $G$ extending $C'$ that place $\{a, c\}$ on one side and $b$ on the opposite side: both cut $ab$ and $bc$, and every edge of $E_G(\{a, b, c\}, V(G'))$ crosses in exactly one of the two cuts. Thus the better extension cuts at least
   $$w(C') + w(ab) + w(bc) + \frac{w(E_G(\{a, b, c\}, V(G')))}{2} \ge \frac{w(G)}{2} + \frac{\mathrm{mst}(G', w)}{4} + \frac{w(ab) + w(bc)}{2}.$$
   Since $G$ is connected and $V(G') \neq \emptyset$, pick any edge $e_{\mathrm{att}} \in E_G(\{a, b, c\}, V(G'))$. Then $\mathrm{MST}(G') \cup \{ab, bc, e_{\mathrm{att}}\}$ is a spanning tree of $G$, so
   $$\mathrm{mst}(G, w) \le \mathrm{mst}(G', w) + w(ab) + w(bc) + w(e_{\mathrm{att}}).$$
   Subtracting $\mathrm{pt}(G, w) = \frac{w(G)}{2} + \frac{\mathrm{mst}(G, w)}{4}$ yields
   $$\mathrm{ex}_w(G) \ge \frac{w(ab) + w(bc) - w(e_{\mathrm{att}})}{4} \ge \frac{2 w_0 - W}{4}.$$
   Combining with Theorem A gives
   $$\mathrm{ex}_w(G) \ge \max\left(\frac{W - w_0}{4},\; \frac{2 w_0 - W}{4}\right) \ge \frac{2}{3}\cdot\frac{W - w_0}{4} + \frac{1}{3}\cdot\frac{2 w_0 - W}{4} = \frac{W}{12}. \qquad \blacksquare$$

---

## 1.3 Weighted Partition Inequality & Exact 2-Safe Reduction Rules

### Lemma 1.4 (Weighted Partition Excess Inequality)
Let $(G, w)$ be a connected weighted simple graph with $w_{\max}(G) \le W$, and let $V(G) = U_1 \sqcup U_2$ be a partition into nonempty subsets such that $G[U_1]$ and $G[U_2]$ have $c_1$ and $c_2$ connected components, respectively. Then
$$\mathrm{ex}_w(G) \ge \mathrm{ex}_w(G[U_1]) + \mathrm{ex}_w(G[U_2]) - \frac{W}{4}(c_1 + c_2 - 1).$$

**Proof.**
Choose optimal cuts $A_1, A_2$ of $G[U_1], G[U_2]$ with $w(A_i) = \frac{w(G[U_i])}{2} + \frac{\mathrm{msf}(G[U_i], w)}{4} + \mathrm{ex}_w(G[U_i])$. The better alignment of $A_1$ and $A_2$ cuts at least $\frac{1}{2} w(E_G(U_1, U_2))$, so $\mathrm{mc}(G, w) \ge \frac{w(G)}{2} + \frac{\mathrm{msf}(G[U_1], w) + \mathrm{msf}(G[U_2], w)}{4} + \mathrm{ex}_w(G[U_1]) + \mathrm{ex}_w(G[U_2])$. Extending $\mathrm{MSF}(G[U_1]) \cup \mathrm{MSF}(G[U_2])$ to a spanning tree of the connected graph $G$ adds $c_1 + c_2 - 1$ edges, each of weight $\le W$, so $\mathrm{mst}(G, w) \le \mathrm{msf}(G[U_1], w) + \mathrm{msf}(G[U_2], w) + (c_1 + c_2 - 1) W$. Subtracting $\mathrm{pt}(G, w)$ completes the proof. $\blacksquare$

---

### Reduction Rule W1 (Block Decomposition, Uniform Odd Clique Contraction, and Bridge Deletion)
Let $(G, w, k)$ be an instance of `WMC-APT`, and let $B_1, \dots, B_q$ be the blocks ($2$-connected components, including bridges $K_2$) of $G$.
- Because $w(G) = \sum_{i=1}^q w(B_i)$, $\mathrm{mst}(G, w) = \sum_{i=1}^q \mathrm{mst}(B_i, w)$, and $\mathrm{mc}(G, w) = \sum_{i=1}^q \mathrm{mc}(B_i, w)$ (cuts align independently across cut vertices), we have the exact identity $\mathrm{ex}_w(G) = \sum_{i=1}^q \mathrm{ex}_w(B_i)$.
- **W1a (Uniform odd clique block):** If $B_i \cong K_{2r+1}$ is $c$-uniform, then $\mathrm{ex}_w(B_i) = 0$; remove $B_i$ (equivalently contract $V(B_i)$ to a single vertex).
- **W1b (Bridge $K_2$):** If $B_i \cong K_2$ has weight $c_i$, then $\mathrm{ex}_w(B_i) = c_i - (\frac{c_i}{2} + \frac{c_i}{4}) = \frac{c_i}{4}$; remove $B_i$ and set $k \leftarrow k - \frac{c_i}{4}$.
- **W1c (Block-count and weight-bound termination):** Every remaining block $B_i$ is $2$-connected ($|V(B_i)| \ge 3$) and not a uniform odd clique. By Theorems A and B and $4\,\mathrm{ex}_w(B_i) \in \mathbb{Z}_{\ge 0}$, every remaining block satisfies $\mathrm{ex}_w(B_i) \ge \frac{1}{4}$.
  - If $k \le 0$ or the number $r$ of remaining blocks satisfies $r \ge 4k$, return a trivial **YES**-instance.
  - For each remaining block $B_i$:
    - **Type A ($B_i \not\cong K_{2s+1}$):** if $w_{\max}(B_i) \ge 12k$, return **YES** (Theorem B); else $w_{\max}(B_i) \le 12k - 1$.
    - **Type B ($B_i \cong K_{2s+1}$, non-uniform):** if $w_{\max}(B_i) - w_{\min}(B_i) \ge 4k$, return **YES** (Theorem A); else $1 \le w_{\max}(B_i) - w_{\min}(B_i) \le 4k - 1$.

Notice that because $\mathrm{ex}_w(G) = \sum_{i=1}^r \mathrm{ex}_w(B_i)$ depends only on the multiset of remaining blocks, we may reduce each remaining block $B_i$ independently to a smaller graph $B_i^*$ (with exact excess shift $\Delta k_i \in \frac{1}{4}\mathbb{Z}_{\ge 0}$ satisfying $\mathrm{ex}_w(B_i) = \mathrm{ex}_{w_i^*}(B_i^*) + \Delta k_i$) and finally reassemble $G^*$ by identifying one vertex from each surviving $B_i^*$ at a common cut vertex $v_0$.

---

### Reduction Rule W2 (Exact Single-Block Degree-$2$ Clique Elimination on a $2$-Connected Block $B$)
Let $B$ be a $2$-connected weighted block ($|V(B)| \ge 3$) and let $S \subseteq V(B)$ be a nonempty set such that $B - S$ is a uniform-clique-forest. Let $Q$ be the set of cut vertices of $B - S$, and for each block $C$ of $B - S$ let $\mathrm{int}(C) := V(C) \setminus Q$.

Suppose $C$ is a $c$-uniform clique block of $B - S$ with $|V(C)| \ge 3$ such that $|V(C) \cap Q| = 2$ (say $V(C) \cap Q = \{u_1, u_2\}$) and $\mathrm{int}(C) \cap N_B(S) = \emptyset$. Let
$$B' := \bigl(V(B) \setminus \mathrm{int}(C),\; E(B) \setminus E(C)\bigr).$$
*(Note: since $B$ is simple and two blocks of $B - S$ share at most one vertex, the unique edge $u_1 u_2$ of $B$ lies in $E(C)$.)*

**Lemma 1.5 (Exact 2-Safeness of Rule W2).**
Under the hypotheses above, $B'$ is connected. Letting $m_{\mathrm{ext}}$ be the maximum edge weight on the unique $u_1$–$u_2$ path in an MST of $B'$, we have the exact identity
$$\mathrm{ex}_w(B) = \mathrm{ex}_w(B') + \frac{\max(c, m_{\mathrm{ext}})}{4} + \begin{cases} 0 & \text{if } |V(C)| \text{ is odd}, \\ \frac{c}{4} & \text{if } |V(C)| \text{ is even}. \end{cases}$$

**Proof.**
1. *Connectivity of $B'$:* Since $C$ attaches to $V(B) \setminus \mathrm{int}(C)$ only at $\{u_1, u_2\}$, if $B'$ were disconnected it would have two components $K_1 \ni u_1, K_2 \ni u_2$. Because $u_1 \in Q$ belongs to another block of $B - S$ besides $C$, $|V(K_1)| \ge 2$, and then $u_1$ separates $K_1 \setminus \{u_1\}$ from $V(B) \setminus V(K_1)$ in $B$, contradicting $2$-connectedness of $B$. Hence $B'$ is connected.
2. *Exact MST relation:* Compare Kruskal's algorithm on $B$ and $B'$. For edge weights $< c$, no edge of $E(C)$ is present, so both graphs form the same forest $F_{< c}$. At weight $c$:
   - If $m_{\mathrm{ext}} < c$, $u_1$ and $u_2$ are already connected in $F_{< c}$; hence $C$ adds $|V(C)| - 2$ edges of weight $c$ (attaching $\mathrm{int}(C)$ to $u_1$) and all subsequent edges behave identically, so $\mathrm{mst}(B) = \mathrm{mst}(B') + (|V(C)| - 2) c = \mathrm{mst}(B') + (|V(C)| - 1) c - \max(c, m_{\mathrm{ext}})$.
   - If $m_{\mathrm{ext}} \ge c$, $C$ adds $|V(C)| - 1$ edges of weight $c$ spanning $V(C)$ and connecting $u_1, u_2$ at weight $c$; this merges the two components of $B'_{< m_{\mathrm{ext}}}$ separated by the unique bottleneck edge (weight $m_{\mathrm{ext}}$) of the $u_1$–$u_2$ path in $\mathrm{MST}(B')$, saving exactly $m_{\mathrm{ext}} = \max(c, m_{\mathrm{ext}})$.
   In both cases, $\mathrm{mst}(B) = \mathrm{mst}(B') + (|V(C)| - 1) c - \max(c, m_{\mathrm{ext}})$.
3. *Exact Max-Cut relation:* Since $E(B) = E(B') \sqcup E(C)$, $\mathrm{mc}(B) \le \mathrm{mc}(B') + \mathrm{mc}(C)$. Conversely, since $|V(C)| \ge 3$ and $C$ is a $c$-uniform clique, any bipartition of $V(B')$ extends to $\mathrm{int}(C)$ ($|V(C)| - 2 \ge 1$ vertices) to achieve a balanced split $(\lfloor |V(C)|/2 \rfloor, \lceil |V(C)|/2 \rceil)$ of $V(C)$ regardless of whether $u_1, u_2$ lie on the same side (using $\lceil |V(C)|/2 \rceil \ge 2$) or opposite sides (using $\lfloor |V(C)|/2 \rfloor \ge 1$), achieving exactly $\mathrm{mc}(C) = \lfloor |V(C)|^2/4 \rfloor \cdot c$. Hence $\mathrm{mc}(B) = \mathrm{mc}(B') + \mathrm{mc}(C)$.
4. Subtracting $\mathrm{pt}(B) - \mathrm{pt}(B') = \mathrm{pt}(C) - \frac{1}{4}\max(c, m_{\mathrm{ext}})$ and recalling $\mathrm{ex}_w(C) = 0$ (odd $|V(C)|$) and $\mathrm{ex}_w(C) = \frac{c}{4}$ (even $|V(C)|$) yields the stated exact identity. $\blacksquare$

*(When Rule W2 fires on $B$, we replace $B$ by $B'$ [strictly fewer vertices], decrease $k$ by the exact positive quarter-integer $\Delta k$, and restart from Rule W1 so $2$-connectedness of all active blocks is immediately restored.)*

---

### Reduction Rule W3 (Exact Weighted True-Twin Pair Deletion)
Let $B$ be a connected weighted graph, $S \subseteq V(B)$, and $C$ a $c$-uniform clique block of $B - S$ (with $c \ge 1$). Let $X_0 \subseteq \mathrm{int}(C)$ be a set of vertices that all have the **exact same edge weight** $w^*(s) \in \{0\} \cup [c, \infty)$ to each $s \in S$ (where $w^*(s) = 0$ denotes non-adjacency). Let $W_S := \sum_{s \in S} w^*(s)$.

**Lemma 1.6 (Exact 2-Safeness of Rule W3).**
If $|X_0| \ge \max\bigl(3,\; |V(C) \setminus X_0| + \lceil W_S / c \rceil + 2\bigr)$, then for any two distinct vertices $u_0, v_0 \in X_0$, the graph $B' := B - \{u_0, v_0\}$ is connected and satisfies
$$\mathrm{mst}(B, w) - \mathrm{mst}(B', w) = 2c \qquad \text{and} \qquad \mathrm{ex}_w(B) = \mathrm{ex}_w(B').$$

**Proof.**
Since $|X_0| \ge 3$, fix a third vertex $x_3 \in X_0 \setminus \{u_0, v_0\}$ remaining in $B'$; $x_3$ is a weighted true twin of $u_0, v_0$ in $B$, so $B'$ is connected.
1. *Exact MST drop (layer-cake proof):* Every edge incident to $u_0$ or $v_0$ has weight $\ge c$, and both $u_0, v_0$ are connected to $x_3$ by edges of weight $c$. For every threshold $\tau < c$, $u_0$ and $v_0$ are isolated vertices of $B_{\le \tau}$, so $c(B_{\le \tau}) = c(B'_{\le \tau}) + 2$. For every threshold $\tau \ge c$, $u_0, v_0, x_3$ have identical neighborhoods in $B_{\le \tau}$ and lie in the same connected component of $B_{\le \tau}$ (any path in $B_{\le \tau}$ using $u_0$ or $v_0$ reroutes through $x_3$), so $c(B_{\le \tau}) = c(B'_{\le \tau})$. By the Kruskal layer-cake formula $\mathrm{mst}(H) = \int_0^\infty (c(H_{\le \tau}) - 1)\, d\tau$,
   $$\mathrm{mst}(B) - \mathrm{mst}(B') = \int_0^\infty \bigl(c(B_{\le \tau}) - c(B'_{\le \tau})\bigr)\, d\tau = \int_0^c 2\, d\tau = 2c.$$
2. *Exact Poljak–Turzík drop:* Let $n_C := |V(C)|$. Deleting $\{u_0, v_0\}$ removes $2(n_C - 2) + 1 = 2n_C - 3$ edges of weight $c$ inside $C$ and total weight $2 W_S$ to $S$, so
   $$\mathrm{pt}(B) - \mathrm{pt}(B') = \frac{(2n_C - 3) c + 2 W_S}{2} + \frac{2c}{4} = (n_C - 1) c + W_S.$$
3. *Exact Max-Cut drop:* Fix any bipartition $(A_0, D_0)$ of $V(B) \setminus X_0$. Let $a := |(V(C) \setminus X_0) \cap A_0|$, $b := |(V(C) \setminus X_0) \cap D_0|$ ($a + b = |V(C) \setminus X_0|$), and let $W_A := \sum_{s \in S \cap A_0} w^*(s)$, $W_D := \sum_{s \in S \cap D_0} w^*(s)$ ($W_A + W_D = W_S$). Putting $x \in \{0, \dots, p\}$ vertices of $X_0$ ($p := |X_0|$) into $A_0$ and $p - x$ into $D_0$ contributes to the cut weight on edges incident to $X_0$ the concave quadratic
   $$g_p(x) := c\bigl(x(b + p - x) + (p - x) a\bigr) + x W_D + (p - x) W_A = -c x^2 + \bigl(c(p + b - a) + W_D - W_A\bigr) x + p(c a + W_A).$$
   Its real maximizer is $x^*(p) = \frac{p + b - a}{2} + \frac{W_D - W_A}{2c}$. Since $|b - a| \le |V(C) \setminus X_0|$ and $\frac{|W_D - W_A|}{c} \le \frac{W_S}{c} \le \lceil W_S/c \rceil$, the hypothesis $p \ge |V(C) \setminus X_0| + \lceil W_S/c \rceil + 2$ guarantees $1 \le x^*(p) \le p - 1$. Hence the integer maximizer $x_{\mathrm{opt}}(p) \in \{0, \dots, p\}$ satisfies $1 \le x_{\mathrm{opt}}(p) \le p - 1$, and because $x^*(p - 2) = x^*(p) - 1$ we have $x_{\mathrm{opt}}(p - 2) = x_{\mathrm{opt}}(p) - 1$ (preserving concavity and exact symmetry around $x^*$). Setting $x := x_{\mathrm{opt}}(p)$, a direct expansion gives
   $$g_p(x) - g_{p - 2}(x - 1) = c(a + b + p - 1) + (W_D + W_A) = (n_C - 1) c + W_S.$$
   Maximizing over all bipartitions $(A_0, D_0)$ of $V(B) \setminus X_0$ gives $\mathrm{mc}(B) - \mathrm{mc}(B') = (n_C - 1) c + W_S = \mathrm{pt}(B) - \mathrm{pt}(B')$, so $\mathrm{ex}_w(B) = \mathrm{ex}_w(B')$. $\blacksquare$

---

## 1.4 Kernelizing a Single Type B Block ($B \cong K_{2s+1}$, $1 \le w_{\max} - w_{\min} \le 4k - 1$)

Let $B = (K_{2s+1}, w)$ be a Type B block with $W := w_{\min}(B) \ge 1$ and $1 \le w_{\max}(B) - W \le 4k - 1$. Define the shifted weights $w'(e) := w(e) - (W - 1) \in \{1, 2, \dots, 4k\}$. For **every balanced cut** $(A, D)$ of $K_{2s+1}$ ($|A| = s, |D| = s + 1$), shifting all weights by $-(W - 1)$ decreases $w(A, D)$ by $s(s + 1)(W - 1)$ and decreases $\mathrm{pt}(B, w) = \frac{w(E)}{2} + \frac{\mathrm{mst}(B)}{4}$ by $\bigl(\frac{s(2s + 1)}{2} + \frac{2s}{4}\bigr)(W - 1) = s(s + 1)(W - 1)$, so we have the **exact balanced shift-invariance identity**:
$$w(A, D) - \mathrm{pt}(B, w) = w'(A, D) - \mathrm{pt}(B, w') \qquad \text{for every balanced cut } (A, D).$$

**Proposition 1.7 (Polynomial Vertex & Weight Kernel for Type B Blocks).**
In polynomial time $O(|V(B)|^3 \log w_{\max})$ (or $O(|V(B)|^2 \log(|V(B)| \cdot w_{\max}))$ with incremental edge-pair maintenance), we either certify $\mathrm{ex}_w(B) \ge k$ (YES) or replace $B$ by an odd clique $B^* \cong K_{2s^*+1}$ with exact excess preservation $\mathrm{ex}_{w^*}(B^*) = \mathrm{ex}_w(B)$, order $|V(B^*)| \le 128 k^2 + 8k + 2$, and positive integer weights bounded by $w_{\max}^*(B^*) \le \binom{|V(B^*)|}{2}(4k - 1) + 4k = O(k^5)$.

**Proof.**
1. *Uniform-clique modulator $S$ ($|S| \le 8k$):* Initialize $S := \emptyset$, $k_0 := k$, $H := B$. While $|V(H)| \ge 3$ and $H$ is not uniform, pick adjacent edges $\{x, y\}, \{y, z\} \in E(H)$ with $w(x, y) > w(y, z)$. Since $H$ is a clique of order $\ge 3$, $H - \{x, y\}$ is connected; by Lill–Petrova–Weber Claim 1 (`rule:edge`, putting $x, y$ on opposite sides and orienting to cut $\ge \frac{1}{2} w(E(\{x, y\}, H - \{x, y\}))$), $\mathrm{ex}_w(H) \ge \mathrm{ex}_w(H - \{x, y\}) + \frac{w(x, y) - w(y, z)}{4} \ge \mathrm{ex}_w(H - \{x, y\}) + \frac{1}{4}$. Add $\{x, y\}$ to $S$, delete $\{x, y\}$ from $H$, and set $k_0 \leftarrow k_0 - \frac{1}{4}$. If $k_0 \le 0$, return **YES** ($\mathrm{ex}_w(B) \ge k$). Otherwise $|S| \le 8k$ (at most $\min(4k, |V(B)|/2)$ iterations!), and $C := B - S$ is a $c$-uniform clique with $c \in [W, W + 4k - 1]$. (If $|V(B)| \le 128 k^2 + 8k + 2$, skip straight to Step 4.)
2. *Bounding non-mode exceptions ($|V(B) \setminus X_0| \le 48 k^2 + 8k$):* For each $v \in S$, let $w^*(v)$ be a most frequent value in $\{w(v, x) : x \in C\}$, and let $E_v := \{x \in C : w(v, x) \neq w^*(v)\}$. By the standard multiset pairing lemma (if max multiplicity $M \le |C|/2$, sort and pair $(a_i, a_{i + \lfloor |C|/2 \rfloor})$; if $M > |C|/2$, pair each non-mode with a distinct mode), there exist $r_0 := \min(\lfloor |C|/2 \rfloor, |E_v|)$ disjoint pairs $(a_i, b_i)$ in $C$ with $w(v, a_i) > w(v, b_i)$. (If $r_0 = 0$, then $|E_v| = 0 < 6k$ immediately, since $|C| > 12k$ implies $\lfloor |C|/2 \rfloor \ge 6k > 0$; assume $r_0 \ge 1$ below.) Let $Z := \{v, a_1, b_1, \dots, a_{r_0}, b_{r_0}\}$ ($|Z| = 2 r_0 + 1$) and $R := V(B) \setminus Z$ (even size $2t := 2(s - r_0)$).
   Consider the random balanced cut $(A, D)$ with $A = \{a_1, \dots, a_{r_0}\} \cup R_A$, $D = \{v, b_1, \dots, b_{r_0}\} \cup R_D$, where $(R_A, R_D)$ is a uniformly random balanced split ($|R_A| = |R_D| = t$) of $R$. Let $c' := c - (W - 1) \in [1, 4k]$.
   - Inside $Z$: cut weight under $w'$ is $r_0^2 c' + \sum_{i=1}^{r_0} w'(v, a_i) = \frac{w'(Z)}{2} + \frac{r_0 c'}{2} + \frac{1}{2}\sum_{i=1}^{r_0}(w(v, a_i) - w(v, b_i))$.
   - Inside $R$: by Lemma 1.3 (if $t \ge 1$; trivially $0$ if $t = 0$), $\mathbb{E}[w'(R_A, R_D)] \ge \frac{w'(R)}{2} + \frac{\mathrm{mst}_{w'}(R)}{4}$.
   - Between $Z$ and $R$: every edge crosses with probability $\frac{1}{2}$, contributing $\frac{1}{2} w'(E(Z, R))$.
   - MST upper bound in $w'$: $\mathrm{mst}_{w'}(Z) \le (2r_0 - 1) c' + 4k$ (spanning $Z - v$ with $c'$-edges plus one edge from $v$), and if $t \ge 1$ connecting $Z$ to $R$ adds $\le 4k$, so $\mathrm{mst}_{w'}(B) \le (2r_0 - 1) c' + \mathrm{mst}_{w'}(R) + 8k$.
   By balanced shift-invariance,
   $$\mathrm{ex}_w(B) \ge \mathbb{E}[w'(A, D)] - \mathrm{pt}(B, w') \ge \frac{c'}{4} + \frac{1}{2}\sum_{i=1}^{r_0} \bigl(w(v, a_i) - w(v, b_i)\bigr) - 2k \ge \frac{r_0}{2} - 2k.$$
   If $r_0 \ge 6k$, return **YES**. Otherwise $r_0 < 6k$; since $|V(B)| > 128 k^2 + 8k + 2$ implies $|C| > 12k$, we have $\lfloor |C|/2 \rfloor \ge 6k > r_0$, forcing $|E_v| = r_0 < 6k$. Setting $X_0 := C \setminus \bigcup_{v \in S} E_v$ gives $|C \setminus X_0| \le 8k \cdot 6k = 48 k^2$.
3. *Handling $w^*(v) < c$ and applying Rule W3:*
   - If some $v \in S$ has $w^*(v) < c$, set $r_1 := \lfloor |X_0|/2 \rfloor$ (if $r_1 = 0$, then $|X_0| \le 1 < 8k - 1$ immediately; assume $r_1 \ge 1$ below), pick $X_0' \subseteq X_0$ of even size $2r_1$, and set $Z' := \{v\} \cup X_0'$, $R' := V(B) \setminus Z'$. Putting $r_1$ vertices of $X_0'$ in $A$, $\{v\}$ plus the other $r_1$ in $D$, and taking a random balanced split of $R'$, we have $\mathrm{mst}_{w'}(Z') = 2 r_1 w'^*(v)$ (since $w'^*(v) < c'$), giving cut weight $r_1^2 c' + r_1 w'^*(v) = \frac{w'(Z')}{2} + \frac{\mathrm{mst}_{w'}(Z')}{4} + \frac{r_1}{2}(c - w^*(v))$. Connecting $Z'$ to $R'$ costs $\le 4k$ in $\mathrm{mst}_{w'}$, so $\mathrm{ex}_w(B) \ge \frac{r_1}{2} - k$. If $r_1 \ge 4k$, return **YES**; else $|X_0| \le 8k - 1$, so $|V(B)| \le 48 k^2 + 16k$.
   - Otherwise $w^*(v) \ge c$ for every $v \in S$. Note $\frac{w^*(v)}{c} \le \frac{c + 4k - 1}{c} \le 4k$ (since $c \ge 1$), so $W_S / c \le |S| \cdot 4k \le 32 k^2$. Applying Rule W3 (Lemma 1.6) exhaustively to $X_0$ deletes twin pairs until $|X_0^*| \le |C \setminus X_0| + \lceil W_S/c \rceil + 1 \le 48 k^2 + 32 k^2 + 1 = 80 k^2 + 1$ (since $V(C) \setminus X_0 = C \setminus X_0$). Thus the reduced odd clique $B^*$ has $|V(B^*)| = |S| + |C \setminus X_0| + |X_0^*| \le 8k + 48 k^2 + 80 k^2 + 1 \le 128 k^2 + 8k + 2$ vertices.
4. *Exact weight-shift compression:* Let $W^* := w_{\min}(B^*)$ and $\Delta_{\mathrm{sum}} := \sum_{e \in E(B^*)} (w(e) - W^*) \le \binom{|V(B^*)|}{2}(4k - 1) = O(k^5)$. If $W^* > \Delta_{\mathrm{sum}} + 1$, set $D := W^* - (\Delta_{\mathrm{sum}} + 1) > 0$ and define $w^*(e) := w(e) - D \ge \Delta_{\mathrm{sum}} + 1$ for all $e \in E(B^*)$. In both $(B^*, w)$ and $(B^*, w^*)$, any unbalanced cut $(A, V \setminus A)$ of $K_{2s^*+1}$ has $|A|(2s^* + 1 - |A|) \le s^*(s^* + 1) - 2$, so its weight under $w^*$ is at most $(s^*(s^* + 1) - 2)(\Delta_{\mathrm{sum}} + 1) + \Delta_{\mathrm{sum}} < s^*(s^* + 1)(\Delta_{\mathrm{sum}} + 1) \le$ any balanced cut (and similarly under $w$). Hence every optimal cut of both $(B^*, w)$ and $(B^*, w^*)$ is balanced, and balanced shift-invariance gives $\mathrm{ex}_{w^*}(B^*) = \mathrm{ex}_w(B^*)$ with $w_{\max}^*(B^*) \le \Delta_{\mathrm{sum}} + 4k = O(k^5)$. $\blacksquare$

---

## 1.5 Kernelizing a Single Type A Block ($B$ $2$-Connected, $B \not\cong K_{2s+1}$, $w_{\max}(B) \le 12k - 1$)

Let $B$ be a Type A block ($2$-connected, $|V(B)| \ge 3$, $B \not\cong K_{2s+1}$, $W := w_{\max}(B) \le 12k - 1$).
1. Run Lill–Petrova–Weber's `Lemma 1` (Rules 1–8 of `arXiv:2407.01071v1`) on $(B, w, k)$. Since every rule deletes at least one vertex, this terminates in at most $\min(4k, |V(B)|) \le |V(B)|$ iterations (total time $O(|V(B)| \cdot |E(B)|)$ — strongly polynomial in graph size regardless of the bit-length of $k$!), and either certifies $\mathrm{ex}_w(B) \ge k$ (**YES**) or returns $S \subseteq V(B)$ with $|S| \le 12k$ such that $B - S$ is a uniform-clique-forest.
   *(If $S = \emptyset$, then $B$ is a $c$-uniform even clique $K_{2s}$ with exact excess $\frac{c}{4}$; remove $B$ and set $k \leftarrow k - \frac{c}{4}$. Thus assume $|S| \ge 1$.)*
2. Apply **Rule W2** (Lemma 1.5) if applicable (if it fires, return to Rule W1 to re-decompose $B'$ into $2$-connected blocks).
3. For each block $C$ of $B - S$ ($c$-uniform clique with $1 \le c \le W$), group vertices of $\mathrm{int}(C)$ by their weight vectors $(w(s, x))_{s \in S}$. For any equivalence class $X_0 \subseteq \mathrm{int}(C)$ satisfying $w^*(s) \in \{0\} \cup [c, W]$ for all $s \in S$ and $|X_0| \ge \max(3, |V(C) \setminus X_0| + \lceil W_S / c \rceil + 2)$, apply **Rule W3** (Lemma 1.6) to delete two vertices of $X_0$ (and restart from Rule W1).

**Proposition 1.8 (Vertex Bound for a Reduced Type A Block).**
If neither Rule W2 nor Rule W3 applies to $(B, S)$ and $\mathrm{ex}_w(B) < k$, then $|V(B)| = O(k^8)$.

**Proof.**
Let $\mathcal{B} = \mathcal{B}(B - S)$ be the blocks of $B - S$, $Q$ its cut vertices, and $\mathcal{B}_{\mathrm{spec}} := \{C \in \mathcal{B} : \mathrm{int}(C) \cap N_B(S) \neq \emptyset\}$ its special blocks.

1. **Special blocks ($|\mathcal{B}_{\mathrm{spec}}| \le 3456 k^3 + 96 k^2$):**
   Fix $s \in S$, let $\mathcal{B}_s := \{C \in \mathcal{B} : \mathrm{int}(C) \cap N_B(s) \neq \emptyset\}$, and let $d := |\mathcal{B}_s|$. Construct an induced star $U = \{s\} \cup \{v_1, \dots, v_{d'}\}$ ($v_j \in \mathrm{int}(C_j)$ for distinct $C_j \in \mathcal{B}_s$) component-by-component on $B - S$:
   - If $|S| = 1$: since $B$ is $2$-connected, $B - s$ is a single component $K$. If $K$ is a single block ($|V(K)| \ge 2$), pick one $v_1 \in V(K) \cap N_B(s)$; if $K$ has $\ge 2$ blocks, pick one $v_C \in \mathrm{int}(C) \cap N_B(s)$ from each $C \in \mathcal{B}_s$. Then $d' = d$ and $B - U = K - U$ is connected ($c(B - U) = 1$).
   - If $|S| \ge 2$: consider each connected component $K$ of $B - S$ containing $r_K \ge 1$ blocks of $\mathcal{B}_s$:
     - *If $|V(K)| = 1$ ($K = \{v\}$):* add $v$ to $U$; then $K - U = \emptyset$ contributes $0$ components to $B - U$ (picked $1 = r_K$ block).
     - *If $K$ is a single block with $|V(K)| \ge 2$ ($r_K = 1$):* since $B$ is $2$-connected, $K$ has a vertex $z_K$ adjacent to $S \setminus \{s\}$, and not all edges between $K$ and $S$ can be incident to $z_K$ alone. If $N_B(s) \cap K$ contains $v \neq z_K$, add $v$ to $U$ (leaving $z_K \in K - U$ adjacent to $S \setminus \{s\}$); otherwise $N_B(s) \cap K = \{z_K\}$, so there exists $z'_K \in K \setminus \{z_K\}$ adjacent to $S \setminus \{s\}$, and adding $z_K$ to $U$ leaves $z'_K \in K - U$ adjacent to $S \setminus \{s\}$ (picked $1 = r_K$ block).
     - *If $K$ has $\ge 2$ blocks and $r_K = 1$ (unique block $C_1 \in \mathcal{B}_s$):* $K$ has at least two leaf blocks, so some leaf block $L \neq C_1$ has $\mathrm{int}(L) \cap N_B(S) \neq \emptyset$ (by $2$-connectedness of $B$), hence some $z_K \in \mathrm{int}(L)$ is adjacent to $S \setminus \{s\}$. Picking any $v_1 \in \mathrm{int}(C_1) \cap N_B(s)$ leaves $K - \{v_1\}$ connected and containing $z_K$ (picked $1 = r_K$ block).
     - *If $K$ has $\ge 2$ blocks and $r_K \ge 2$:* by $2$-connectedness of $B$, some $z_K \in V(K)$ is adjacent to $S \setminus \{s\}$. Since $z_K$ belongs to $\mathrm{int}(C)$ for at most one block $C$ of $K$, at least $r_K - 1 \ge \frac{r_K}{2}$ blocks $C$ of $K$ in $\mathcal{B}_s$ satisfy $z_K \notin \mathrm{int}(C)$; pick one $v_C \in \mathrm{int}(C) \cap N_B(s)$ from each. Since all $v_C$'s are internal vertices of distinct blocks of size $\ge 2$, $K - U$ remains connected and contains $z_K$.
   In every case, $d' \ge \frac{d}{2}$, $B[U]$ is an induced star (internal vertices of distinct blocks of $B - S$ are non-adjacent!), so $\mathrm{ex}_w(B[U]) = \frac{1}{4}\sum_{j=1}^{d'} w(s, v_j) \ge \frac{d'}{4} \ge \frac{d}{8}$, and every component of $B - U$ contains a vertex of $S \setminus \{s\}$ (or $c(B - U) = 1$ if $|S| = 1$), so $c(B - U) \le \max(1, |S| - 1) \le 12k$. By Lemma 1.4 on $(U, V(B) \setminus U)$,
   $$k > \mathrm{ex}_w(B) \ge \frac{d}{8} - \frac{W}{4} \cdot c(B - U) > \frac{d}{8} - 36 k^2 \implies d < 288 k^2 + 8k.$$
   Summing over $|S| \le 12k$ yields $|\mathcal{B}_{\mathrm{spec}}| \le 3456 k^3 + 96 k^2$.

2. **Total block count ($|\mathcal{B}| = O(k^4)$):**
   If $V(B - S) = \emptyset$, then $|V(B)| = |S| \le 12k$ trivially; assume $V(B - S) \neq \emptyset$. Let $\mathcal{B}_{\ge 3} := \{C \in \mathcal{B} : |V(C) \cap Q| \ge 3\}$ (and $\mathcal{B}_0, \mathcal{B}_1$ those with $0$ or $1$ cut vertex of $B - S$). Because $B$ is $2$-connected and $S \neq \emptyset$, every block in $\mathcal{B}_0 \cup \mathcal{B}_1$ must lie in $\mathcal{B}_{\mathrm{spec}}$, so $c(B - S) \le |\mathcal{B}_0| + |\mathcal{B}_1| \le |\mathcal{B}_{\mathrm{spec}}|$ and $|\mathcal{B}_{\ge 3}| \le |\mathcal{B}_1| \le |\mathcal{B}_{\mathrm{spec}}|$.
   Because Rule W2 does not apply, every non-special degree-$2$ block of $B - S$ is a $K_2$ block. Let $\mathcal{E}_2$ be the set of all $K_2$ blocks in $B - S$ and $t := |\mathcal{E}_2|$. Every $e \in \mathcal{E}_2$ has $\mathrm{ex}_w(e) = \frac{w(e)}{4} \ge \frac{1}{4}$, so $\mathrm{ex}_w(B - S) \ge \frac{t}{4}$. Applying Lemma 1.4 to $(V(B - S), S)$ (with $c_1 = c(B - S) \le |\mathcal{B}_{\mathrm{spec}}|$ and $c_2 = c(B[S]) \le 12k$):
   $$k > \mathrm{ex}_w(B) \ge \frac{t}{4} - \frac{W}{4}(c_1 + c_2 - 1) > \frac{t}{4} - 3k(3456 k^3 + 96 k^2 + 12k) \implies t = O(k^4).$$
   Thus $|\mathcal{B}| \le 3|\mathcal{B}_{\mathrm{spec}}| + t = O(k^4)$, and $|Q| \le |\mathcal{B}| = O(k^4)$.

3. **Block sizes ($|V(B)| = O(k^8)$):**
   - *Non-special blocks $C \notin \mathcal{B}_{\mathrm{spec}}$:* Here $W_S = 0$ and $X_0 = \mathrm{int}(C)$. Since Rule W3 does not apply, $|\mathrm{int}(C)| \le \max(2, |V(C) \cap Q| + 1) \le |V(C) \cap Q| + 2$. Summing over all $C \notin \mathcal{B}_{\mathrm{spec}}$ gives $\le \sum_{C \in \mathcal{B}} (|V(C) \cap Q| + 2) < 4|\mathcal{B}| = O(k^4)$ vertices.
   - *Special blocks $C \in \mathcal{B}_{\mathrm{spec}}$ ($c$-uniform clique):* Fix $s \in S$. Let $w^*(s, C) \in \{0, 1, \dots, W\}$ be a most frequent value of $w(s, x)$ over $x \in \mathrm{int}(C)$, let $E_s(C) := \{x \in \mathrm{int}(C) : w(s, x) \neq w^*(s, C)\}$, and let $r_0 := \min(\lfloor |\mathrm{int}(C)|/2 \rfloor, |E_s(C)|)$. If $r_0 \ge 1$, pick $r_0$ disjoint pairs $(a_i, b_i)$ in $\mathrm{int}(C)$ with $w(s, a_i) > w(s, b_i) \ge 0$ and set $Z := \{s, a_1, b_1, \dots, a_{r_0}, b_{r_0}\}$. Then $B[Z]$ is connected ($w(s, a_1) > 0$ and $Z - s$ is a clique). Placing $a_1, \dots, a_{r_0}$ on one side and $s, b_1, \dots, b_{r_0}$ on the other cuts $r_0^2 c + \sum_{i=1}^{r_0} w(s, a_i)$, while $\mathrm{mst}(B[Z]) \le (2r_0 - 1) c + W$, yielding
     $$\mathrm{ex}_w(B[Z]) \ge \frac{c}{4} + \frac{1}{2}\sum_{i=1}^{r_0}(w(s, a_i) - w(s, b_i)) - \frac{W}{4} \ge \frac{r_0}{2} - \frac{W}{4}.$$
     Moreover, deleting $Z \setminus \{s\} \subseteq \mathrm{int}(C)$ does not increase $c(B - S)$, so $c(B - Z) \le c(B - S) + |S| - 1 = O(k^3)$. By Lemma 1.4 on $(Z, V(B) \setminus Z)$ (or directly if $V(B) = Z$),
     $$k > \mathrm{ex}_w(B) \ge \frac{r_0}{2} - \frac{W}{4}(1 + c(B - Z)) = \frac{r_0}{2} - O(k^4) \implies r_0 = O(k^4).$$
     Hence either $|\mathrm{int}(C)| = O(k^4)$ already, or $|E_s(C)| = r_0 = O(k^4)$ for every $s \in S$. Setting $X_0(C) := \mathrm{int}(C) \setminus \bigcup_{s \in S} E_s(C)$ gives $|\mathrm{int}(C) \setminus X_0(C)| \le 12k \cdot O(k^4) = O(k^5)$.
     Next, if some $s \in S$ has $0 < w^*(s, C) < c$, set $r_1 := \lfloor |X_0(C)|/2 \rfloor$ (if $r_1 = 0$, then $|X_0(C)| \le 1$ immediately; assume $r_1 \ge 1$), take $X_0' \subseteq X_0(C)$ of even size $2r_1$, and set $Z' := \{s\} \cup X_0'$. Splitting $X_0'$ evenly gives cut weight $r_1^2 c + r_1 w^*(s, C)$, while $\mathrm{mst}(B[Z']) = 2r_1 w^*(s, C)$ (as $w^*(s, C) < c$), yielding $\mathrm{ex}_w(B[Z']) \ge \frac{r_1}{2}(c - w^*(s, C)) \ge \frac{r_1}{2}$. Again $c(B - Z') \le c(B - S) + |S| - 1 = O(k^3)$, so Lemma 1.4 (or directly if $V(B) = Z'$) forces $r_1 = O(k^4)$ and $|X_0(C)| = O(k^4)$.
     Otherwise, $w^*(s, C) \in \{0\} \cup [c, W]$ for all $s \in S$, with $W_S / c \le |S| W \le 144 k^2$. Since Rule W3 does not apply to $X_0(C)$,
     $$|X_0(C)| \le |V(C) \cap Q| + |\mathrm{int}(C) \setminus X_0(C)| + 144 k^2 + 1 = |V(C) \cap Q| + O(k^5).$$
     Thus every special block $C \in \mathcal{B}_{\mathrm{spec}}$ has $|\mathrm{int}(C)| \le |V(C) \cap Q| + O(k^5)$.
   Summing over all $|\mathcal{B}_{\mathrm{spec}}| = O(k^3)$ special blocks, all non-special blocks, $Q$, and $S$ yields
   $$|V(B)| = |S| + |Q| + \sum_{C \in \mathcal{B}} |\mathrm{int}(C)| \le O(k^3) \cdot O(k^5) + O(k^4) = O(k^8). \qquad \blacksquare$$

---

## 1.6 Main Theorem for Weighted Max-Cut Above Poljak–Turzík

### Theorem C (True Polynomial Kernel for `WMC-APT`)
**Weighted Max-Cut Above Poljak–Turzík** (with positive integer edge weights $w : E \to \mathbb{Z}_{\ge 1}$ and parameter $k \in \mathbb{Z}_{\ge 0}$, or $k \in \frac{1}{4}\mathbb{Z}_{\ge 0}$) admits a deterministic polynomial-time kernelization algorithm running in time $\mathrm{poly}(|V(G)| + |E(G)| + \log w_{\max}(G) + \log k)$ that produces an equivalent connected simple instance $(G^*, w^*, k^*)$ with:
1. **Vertices:** $|V(G^*)| = O(k^9)$,
2. **Positive integer edge weights:** $w_{\max}^*(G^*) = O(k^5)$ (hence total bit-size $O(k^{18} \log k)$), and
3. **Parameter:** $k^* \le k$ (with $k^* \in \mathbb{Z}_{\ge 0}$ whenever the input parameter $k \in \mathbb{Z}_{\ge 0}$).

**Proof.**
Given $(G, w, k)$ (possibly disconnected; Rule W1 decomposes all blocks of all connected components), if $k \le 0$ output the trivial YES-instance $(K_1, \emptyset, 0)$. Otherwise iterate the following priority loop:
1. Apply **Rule W1** to decompose the current graph into blocks, discard uniform odd cliques, delete bridges (updating $k$), and check the block count ($r \ge 4k \implies$ YES) and weight thresholds (Type A: $w_{\max} \ge 12k \implies$ YES; Type B: $w_{\max} - w_{\min} \ge 4k \implies$ YES).
2. For each Type B block $B_i$: apply **Proposition 1.7** (if it returns YES, output YES; if it shrinks $|V(B_i)|$, replace $B_i$ and continue).
3. For each Type A block $B_i$: run Lill–Petrova–Weber `Lemma 1` in $O(|V(B_i)| \cdot |E(B_i)|)$ time (if YES, output YES); check **Rule W2** and **Rule W3** on $(B_i, S_i)$ — if either fires, update $(B_i, k)$ and restart at Step 1. If neither fires and $|V(B_i)|$ exceeds the explicit $O(k^8)$ bound of Proposition 1.8, output **YES**.

Every restart strictly reduces the total number of vertices or blocks, so the loop executes at most $|V(G)| + |E(G)|$ times, each in time $\mathrm{poly}(|V(G)| + |E(G)| + \log w_{\max}(G) + \log k)$. Upon termination:
- There are $r \le 4k - 1$ blocks $B_1^*, \dots, B_r^*$.
- Each Type A block has $O(k^8)$ vertices and $w_{\max} \le 12k - 1$; each Type B block (after Step 4 of Proposition 1.7) has $O(k^2)$ vertices and $w_{\max} = O(k^5)$.
- If $r = 0$ and $k' > 0$ (NO-instance after discarding all bridges and uniform odd cliques), set $G^* := (\{v_0\}, \emptyset) = K_1$ with $\mathrm{ex}_{w^*}(G^*) = 0 < k'$. Otherwise, glue $B_1^*, \dots, B_r^*$ at a single shared cut vertex $v_0$ to form a connected simple graph $G^*$ with $|V(G^*)| \le 1 + \sum_{i=1}^r (|V(B_i^*)| - 1) = O(k^9)$, $w_{\max}^*(G^*) = O(k^5)$, and $\mathrm{ex}_{w^*}(G^*) = \sum_{i=1}^r \mathrm{ex}_{w_i^*}(B_i^*)$ satisfying $\mathrm{ex}_{w^*}(G^*) \ge k' \iff \mathrm{ex}_w(G) \ge k$ (where $k' \in \frac{1}{4}\mathbb{Z}_{> 0}$ satisfies $k' \le k$).
- Finally, if an integer output parameter $k^* \in \mathbb{Z}_{\ge 0}$ is required and $k' = \lfloor k' \rfloor + \frac{j}{4}$ with $j \in \{1, 2, 3\}$, attach $4 - j \in \{1, 2, 3\}$ pendant edges of weight $1$ to $v_0$ (adding $\frac{4 - j}{4}$ to the exact excess!) and set $k^* := \lceil k' \rceil \le k$. $\blacksquare$

---
