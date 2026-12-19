# Normal-Play Geodesic and $\ell_2$-Convexity Interval Games Are $\mathsf{PSPACE}$-Complete on Diameter-$2$ Graphs

**Target:** `harary-1984-geodesic-interval-game` (Harary 1984 / Buckley–Harary 1985; confirmed open in `arXiv:2609.30302v1`, Sept. 21, 2026, §1 L73, L89 & Conclusion L1450)
**Resolution:** **$\mathsf{PSPACE}$-complete** — both the normal-play **Geodesic Convexity Interval Game** $\mathrm{CIG}_{\mathfrak{g}}$ (also known as the **Closed Geodetic Game**) and the normal-play **$\ell_2$-Convexity Interval Game** $\mathrm{CIG}_{\ell_2}$ are $\mathsf{PSPACE}$-complete, even when restricted to simple undirected graphs of diameter $2$.

---

## 1. Definitions and Main Theorem

Let $G = (V, E)$ be a finite simple undirected graph. For vertices $u, w \in V$, let:
- $I_{\mathfrak{g}}(u, w)$ be the set of all vertices lying on at least one shortest $u$–$w$ path (geodesic) in $G$ (if $u$ and $w$ lie in distinct connected components, $I_{\mathfrak{g}}(u, w) = \{u, w\}$);
- $I_{\ell_2}(u, w)$ be the set of all vertices lying on at least one induced $u$–$w$ path of length at most $2$ in $G$ (again $\{u, w\}$ if $\operatorname{dist}_G(u, w) > 2$).

For any subset $S \subseteq V$, the **geodesic interval** (geodetic closure) of $S$ and the **$\ell_2$-interval** of $S$ are
$$I_{\mathfrak{g}}(S) := S \cup \bigcup_{u, w \in S} I_{\mathfrak{g}}(u, w), \qquad I_{\ell_2}(S) := S \cup \bigcup_{u, w \in S} I_{\ell_2}(u, w).$$

In the **normal-play convexity interval game** $\mathrm{CIG}_{\mathcal{C}}(G)$ ($\mathcal{C} \in \{\mathfrak{g}, \ell_2\}$), introduced by Harary [1] and Buckley–Harary [2, 3]:
- Initially the set of selected vertices is $S = \emptyset$.
- Two players, **Alice** (first player) and **Bob** (second player), alternate turns. On each turn, the current player selects a **playable** vertex $v \in V \setminus I_{\mathcal{C}}(S)$, updating $S \leftarrow S \cup \{v\}$.
- The game ends when $I_{\mathcal{C}}(S) = V$ (no playable vertex remains). Under normal play, the first player unable to move loses; equivalently, for $|V| \ge 1$, the last player to move wins.

The decision problem $\mathrm{CIG}_{\mathcal{C}}$ asks, given a finite simple undirected graph $G$, whether Alice has a winning strategy in normal-play $\mathrm{CIG}_{\mathcal{C}}(G)$.

We reduce from the classical impartial game **Node Kayles** on finite simple undirected graphs $H_0 = (V_0, E_0)$: starting from $S = \emptyset$, Alice and Bob alternate selecting a vertex $v \in V_0 \setminus N_{H_0}[S]$ (so that $S$ remains an independent set of $H_0$), and the last player to move wins. By Thomas J. Schaefer (*J. Comput. Syst. Sci.* **16**(2):185–225, 1978, Theorem 4.1) [4], deciding whether Alice has a winning strategy in **Node Kayles** is $\mathsf{PSPACE}$-complete.

### Theorem 1 (Main Result)
*Normal-play $\mathrm{CIG}_{\mathfrak{g}}$ (the Geodesic Convexity Interval Game / Closed Geodetic Game) and normal-play $\mathrm{CIG}_{\ell_2}$ are $\mathsf{PSPACE}$-complete, even when restricted to simple undirected graphs of diameter $2$.*

---

## 2. Reduction Construction

Let $H_0 = (V_0, E_0)$ be an arbitrary finite simple undirected graph given as an instance of **Node Kayles**.

**Step 1 (Ensuring $|E_0| \ge 2$ without changing the outcome).**
If $|E_0| \le 1$, we replace $H_0$ by $H_0' := H_0 \sqcup K_2 \sqcup K_2$, the disjoint union of $H_0$ with two disjoint single-edge components $e^*_1 = \{p_1, q_1\}$ and $e^*_2 = \{p_2, q_2\}$.

- **Claim 1 (Padding invariance).** *Alice has a winning strategy in **Node Kayles**$(H_0')$ if and only if Alice has a winning strategy in **Node Kayles**$(H_0)$.*
- *Proof.* Since **Node Kayles** is a finite, deterministic, impartial normal-play game, one player $X \in \{\text{Alice}, \text{Bob}\}$ has a winning strategy $\sigma_X$ in **Node Kayles**$(H_0)$. In $H_0'$, $X$ follows $\sigma_X$ whenever it is $X$'s turn in $H_0$, and pairs the two disjoint $K_2$ components by a mirror response: whenever the opponent $Y$ plays a vertex in $e^*_1$ (blocking both vertices of $e^*_1$), $X$ immediately replies in $e^*_2$ (blocking both vertices of $e^*_2$), and vice versa. Because $e^*_1$ and $e^*_2$ have no edges to $H_0$ or to each other, this mirror strategy guarantees that $X$ always has a legal move whenever $Y$ moves, so $X$ wins **Node Kayles**$(H_0')$. $\square$

Henceforth we assume $|E_0| \ge 2$ (replacing $H_0$ by $H_0'$ if necessary).

**Step 2 (The $4$-vertex diamond complement construction).**
Construct an auxiliary simple graph $H = (V(H), E(H))$ on $|V_0| + 4|E_0|$ vertices as follows:
1. **Vertex set:**
   $$V(H) := V_0 \;\sqcup\; \bigsqcup_{e \in E_0} Z_e, \qquad \text{where } Z_e := \{a_e, b_e, c_e, d_e\}$$
   is a fresh $4$-vertex gadget associated with each edge $e \in E_0$.
2. **Edge set of $H$:**
   - $V_0$ is an **independent set** in $H$ (no edges of $H_0$ are placed inside $V_0$).
   - For each edge $e = \{x, y\} \in E_0$:
     - $Z_e$ induces a **diamond** $K_4 - \{a_e, d_e\}$ in $H$, consisting of the five edges
       $$a_e b_e,\quad a_e c_e,\quad b_e c_e,\quad b_e d_e,\quad c_e d_e$$
       (the sole non-edge inside $Z_e$ is $a_e d_e$).
     - The attachment vertex $a_e$ is joined in $H$ to the two endpoints $x$ and $y$ of $e$ (edges $x a_e$ and $y a_e$).
   - There are no other edges in $H$.
3. **Output graph:** Set
   $$G := \overline{H}$$
   (the complement graph of $H$, with $V(G) = V(H)$ and $uv \in E(G) \iff uv \notin E(H)$ for distinct $u, v$).

Clearly $G$ has $|V(G)| = |V_0| + 4|E_0| = O(|V_0|^2)$ vertices and is constructed in polynomial time.

For convenient reference, the open neighborhoods in $H$ of the gadget vertices for each $e = \{x, y\} \in E_0$ are:
$$N_H(a_e) = \{x, y, b_e, c_e\}, \quad N_H(b_e) = \{a_e, c_e, d_e\}, \quad N_H(c_e) = \{a_e, b_e, d_e\}, \quad N_H(d_e) = \{b_e, c_e\}.$$
Moreover, because $V_0$ is independent in $H$ and $H_0$ is a simple graph (no parallel edges), for every edge $e = \{x, y\} \in E_0$:
$$N_H(x) \cap N_H(y) = \{a_e\}. \tag{$\star$}$$
Indeed, $N_H(x) = \{a_{e'} : e' \in E_0,\; x \in e'\}$ and $N_H(y) = \{a_{e'} : e' \in E_0,\; y \in e'\}$, whose intersection contains $a_{e'}$ if and only if $e' = \{x, y\} = e$.

---

## 3. Diameter-$2$ Playability Law

### Lemma 1 (Diameter $2$ and Exact Playability Characterization)
*For any simple graph $H_0 = (V_0, E_0)$ with $|E_0| \ge 2$, the graph $G = \overline{H}$ satisfies:*
1. *$\operatorname{diam}(G) = 2$, and hence $I_{\mathfrak{g}}(S) = I_{\ell_2}(S)$ for every $S \subseteq V(G)$.*
2. *For every $S \subseteq V(G)$, the set $P(S) := V(G) \setminus I_{\mathfrak{g}}(S)$ of playable vertices in $\mathrm{CIG}_{\mathfrak{g}}(G)$ (and in $\mathrm{CIG}_{\ell_2}(G)$) is given precisely by*
   $$P(S) \;=\; \bigl(V(H) \setminus S\bigr) \;\cap\; \bigcap_{uw \in E(H[S])} \bigl(N_H(u) \cup N_H(w)\bigr),$$
   *where the empty intersection over $E(H[S]) = \emptyset$ equals $V(H)$.*

### Proof
1. Since $|E_0| \ge 2$, $E(H) \neq \emptyset$, so $G = \overline{H}$ is not complete and $\operatorname{diam}(G) \ge 2$. Let $u, w \in V(G)$ be any pair of distinct vertices that are non-adjacent in $G$, i.e., $uw \in E(H)$. By construction of $H$, every edge of $H$ has both endpoints inside $Z_e \cup e$ for a unique edge $e \in E_0$. Since $|E_0| \ge 2$, there exists an edge $e' \in E_0 \setminus \{e\}$. Consider the vertex $d_{e'} \in Z_{e'}$. Because $N_H[d_{e'}] = \{b_{e'}, c_{e'}, d_{e'}\} \subseteq Z_{e'}$ is disjoint from $Z_e \cup V_0 \supseteq \{u, w\}$, we have $u d_{e'} \notin E(H)$ and $w d_{e'} \notin E(H)$. Thus $u - d_{e'} - w$ is a path of length $2$ in $G$, proving $\operatorname{dist}_G(u, w) = 2$. Hence $\operatorname{diam}(G) = 2$.

   Because $\operatorname{diam}(G) = 2$, every shortest path between distinct vertices $u, w \in V(G)$ has length $1$ (if $uw \in E(G)$) or $2$ (if $uw \notin E(G)$), and conversely every induced path of length at most $2$ is a shortest path. Thus $I_{\mathfrak{g}}(u, w) = I_{\ell_2}(u, w)$ for all $u, w \in V(G)$, whence $I_{\mathfrak{g}}(S) = I_{\ell_2}(S)$ for all $S \subseteq V(G)$.

2. Let $u, w \in S$ be distinct vertices.
   - If $uw \notin E(H)$, then $uw \in E(G)$ and $\operatorname{dist}_G(u, w) = 1$, so $I_{\mathfrak{g}}(u, w) = \{u, w\}$.
   - If $uw \in E(H)$, then $uw \notin E(G)$ and $\operatorname{dist}_G(u, w) = 2$ by (1). The vertices lying strictly inside a shortest $u$–$w$ path in $G$ are precisely the common neighbors $N_G(u) \cap N_G(w) = V(H) \setminus (N_H[u] \cup N_H[w])$. Hence
     $$I_{\mathfrak{g}}(u, w) = \{u, w\} \cup \bigl(V(H) \setminus (N_H[u] \cup N_H[w])\bigr) = V(H) \setminus \bigl((N_H(u) \cup N_H(w)) \setminus \{u, w\}\bigr).$$

   Taking the union over all pairs $u, w \in S$, a vertex $v \in V(H) \setminus S$ belongs to $I_{\mathfrak{g}}(S)$ if and only if there exists an edge $uw \in E(H[S])$ with $v \notin N_H(u) \cup N_H(w)$. Taking complements in $V(H) \setminus S$ gives
   $$P(S) = (V(H) \setminus S) \cap \bigcap_{uw \in E(H[S])} \bigl(N_H(u) \cup N_H(w)\bigr). \qquad \square$$

**Immediate consequence (Independence Invariant).** Whenever $S \subseteq V_0$, we have $E(H[S]) = \emptyset$ (since $V_0$ is an independent set in $H$), and therefore $P(S) = V(H) \setminus S$. Furthermore, for any fixed $e = \{x, y\} \in E_0$ and any $S_0 \subseteq V_0 \setminus \{x, y\}$, no vertex of $S_0$ has any edge in $H$ to any vertex of $Z_e \cup \{x, y\}$; therefore, during any continuation of play confined to $Z_e \cup \{x, y\}$, the vertices of $S_0$ never contribute any edge to $H[S]$ and can be ignored when evaluating $E(H[S])$ in Lemma 1.

---

## 4. Exact Local Deviation-Punishment Endgame

### Lemma 2 (Universal Local Endgame inside $Z_e \cup \{x, y\}$)
*Suppose the current set of selected vertices $S \subseteq V_0$ is an independent set of $H_0$, and player $Y$ makes a move $v \in P(S) = V(H) \setminus S$ that is **not** a legal **Node Kayles** move in $H_0$ — that is, either:*
- *(Case 1) $v = y \in V_0 \setminus S$ is adjacent in $H_0$ to some $x \in S$ (so $e = \{x, y\} \in E_0$), or*
- *(Case 2) $v \in Z_e$ for some $e = \{x, y\} \in E_0$ with $|S \cap \{x, y\}| = 1$, or*
- *(Case 3) $v \in Z_e$ for some $e = \{x, y\} \in E_0$ with $S \cap \{x, y\} = \emptyset$.*

*Then player $X$ (moving next from $S' := S \cup \{v\}$) has an explicit winning strategy in normal-play $\mathrm{CIG}_{\mathfrak{g}}(G)$ (equivalently $\mathrm{CIG}_{\ell_2}(G)$), forcing a win in at most four additional plies.*

### Proof
Let $e = \{x, y\} \in E_0$ be the edge witnessing Case 1, 2, or 3, and let $S_0 := S \setminus \{x, y\} \subseteq V_0 \setminus \{x, y\}$. As noted above, every vertex in $S_0$ has zero neighbors in $H$ inside $Z_e \cup \{x, y\}$, so for any $R \subseteq Z_e \cup \{x, y\}$ we have $E(H[S_0 \cup R]) = E(H[R])$, and by Lemma 1,
$$P(S_0 \cup R) = (V(H) \setminus (S_0 \cup R)) \cap \bigcap_{uw \in E(H[R])} (N_H(u) \cup N_H(w)).$$
Notice that once $E(H[R])$ forces $P(S_0 \cup R) \subseteq Z_e \cup \{x, y\}$, all subsequent moves stay inside $Z_e \cup \{x, y\}$ and $S_0$ has no further effect. We verify all three cases explicitly.

---

#### Case 1: $x \in S$ and $Y$ plays $y$ (so $S' = S_0 \cup \{x, y\}$)
Since $S' \subseteq V_0$, $E(H[S']) = \emptyset$ and $a_e \in P(S')$.
1. **$X$ plays $a_e$.** Now $R_1 = \{x, y, a_e\}$ with $E(H[R_1]) = \{x a_e,\; y a_e\}$. By Lemma 1 and $(\star)$ ($N_H(x) \cap N_H(y) = \{a_e\}$):
   $$\begin{aligned}
   \bigl(N_H(x) \cup N_H(a_e)\bigr) \cap \bigl(N_H(y) \cup N_H(a_e)\bigr)
   &= \bigl(N_H(x) \cap N_H(y)\bigr) \cup N_H(a_e) \\
   &= \{a_e\} \cup \{x, y, b_e, c_e\} = \{x, y, a_e, b_e, c_e\}.
   \end{aligned}$$
   Removing $S_0 \cup R_1$ (note $\{b_e, c_e\} \cap (S_0 \cup R_1) = \emptyset$) gives
   $$P(S_0 \cup R_1) = \{b_e, c_e\}.$$
2. **$Y$ must play $b_e$ or $c_e$.** By symmetry between $b_e$ and $c_e$, assume $Y$ plays $b_e$. Set $R_2 = \{x, y, a_e, b_e\}$; the only new edge in $H[R_2]$ is $a_e b_e$. Since $c_e \in N_H(a_e) \cap N_H(b_e) \subseteq N_H(a_e) \cup N_H(b_e)$, we have $P(S_0 \cup R_2) = \{c_e\}$.
3. **$X$ plays $c_e$.** Now $P(S_0 \cup R_2 \cup \{c_e\}) = \emptyset$, so $Y$ has no legal move and **$X$ wins**.

---

#### Case 2: $x \in S$, $y \notin S$ (WLOG by symmetry of $x, y$), and $Y$ plays $v \in Z_e$
We consider the three choices for $v \in \{a_e, d_e, b_e\}$ (with $v = c_e$ symmetric to $v = b_e$).

- **Subcase 2a ($v = a_e$):** Here $R' = \{x, a_e\}$ and $E(H[R']) = \{x a_e\}$. Since $y \in N_H(a_e)$ and $y \notin S_0 \cup R'$, we have $y \in P(S_0 \cup R')$.
  **$X$ plays $y$.** The resulting selected set is $S_0 \cup \{x, y, a_e\} = S_0 \cup R_1$, which is **identical** to the position after Step 1 of Case 1. Hence $P(S_0 \cup R_1) = \{b_e, c_e\}$ and **$X$ wins** exactly as in Steps 2–3 of Case 1.

- **Subcase 2b ($v = d_e$):** Here $R' = \{x, d_e\}$ has $E(H[R']) = \emptyset$ (as $x d_e \notin E(H)$), so $b_e \in P(S_0 \cup R')$.
  1. **$X$ plays $b_e$.** Now $R_1 = \{x, b_e, d_e\}$ with $E(H[R_1]) = \{b_e d_e\}$. Since $N_H(b_e) \cup N_H(d_e) = \{a_e, b_e, c_e, d_e\} = Z_e$, Lemma 1 yields
     $$P(S_0 \cup R_1) = Z_e \setminus \{b_e, d_e\} = \{a_e, c_e\}.$$
  2. **$Y$ must play $a_e$ or $c_e$.**
     - If $Y$ plays $c_e$: $R_2 = \{x, b_e, c_e, d_e\}$ adds edges $b_e c_e, c_e d_e$. Since $a_e \in N_H(b_e) \cap N_H(c_e)$, $a_e \in N_H(b_e) \cup N_H(c_e)$ and $a_e \in N_H(c_e) \cup N_H(d_e)$. Thus $P(S_0 \cup R_2) = \{a_e\}$, and **$X$ plays $a_e$ and wins**.
     - If $Y$ plays $a_e$: $R_2 = \{x, a_e, b_e, d_e\}$ adds edges $x a_e, a_e b_e$. Since $c_e \in N_H(a_e)$, we have $c_e \in N_H(x) \cup N_H(a_e)$ and $c_e \in N_H(a_e) \cup N_H(b_e)$. Thus $P(S_0 \cup R_2) = \{c_e\}$, and **$X$ plays $c_e$ and wins**.

- **Subcase 2c ($v = b_e$, symmetrically $v = c_e$):** Here $R' = \{x, b_e\}$ has $E(H[R']) = \emptyset$, so $d_e \in P(S_0 \cup R')$.
  **$X$ plays $d_e$.** The resulting selected set is $S_0 \cup \{x, b_e, d_e\}$, which is **identical** to $S_0 \cup R_1$ in Subcase 2b. Hence $P(S_0 \cup R_1) = \{a_e, c_e\}$ and **$X$ wins** exactly as in Step 2 of Subcase 2b.

---

#### Case 3: $S \cap \{x, y\} = \emptyset$ and $Y$ plays $v \in Z_e$
Since $S \subseteq V_0 \setminus \{x, y\}$, $E(H[S \cup \{v\}]) = \emptyset$ and every vertex of $Z_e \setminus \{v\}$ is playable.

- **Subcase 3a ($v \in \{b_e, c_e, d_e\}$):**
  If $v = d_e$, **$X$ plays $b_e$**; if $v = b_e$ (resp. $v = c_e$), **$X$ plays $d_e$**. By symmetry of $b_e$ and $c_e$, assume $R_1 = \{b_e, d_e\}$, so $E(H[R_1]) = \{b_e d_e\}$ and
  $$P(S_0 \cup R_1) = \bigl(N_H(b_e) \cup N_H(d_e)\bigr) \setminus \{b_e, d_e\} = \{a_e, c_e\}.$$
  - If $Y$ plays $c_e$: new edges are $b_e c_e, c_e d_e$; since $a_e \in N_H(b_e) \cap N_H(c_e)$, $P(S_0 \cup \{b_e, c_e, d_e\}) = \{a_e\}$, and **$X$ plays $a_e$ and wins**.
  - If $Y$ plays $a_e$: the only new edge is $a_e b_e$ (since $x, y \notin S_0$); since $c_e \in N_H(a_e) \cap N_H(b_e)$, $P(S_0 \cup \{a_e, b_e, d_e\}) = \{c_e\}$, and **$X$ plays $c_e$ and wins**.

- **Subcase 3b ($v = a_e$):**
  1. **$X$ plays $b_e$.** Now $R_1 = \{a_e, b_e\}$ with $E(H[R_1]) = \{a_e b_e\}$. Since $N_H(a_e) \cup N_H(b_e) = \{x, y, a_e, b_e, c_e, d_e\} = Z_e \cup \{x, y\}$ and $(Z_e \cup \{x, y\}) \cap S_0 = \emptyset$, Lemma 1 yields
     $$P(S_0 \cup R_1) = \{x, y, c_e, d_e\}.$$
  2. **$Y$ must play one of $\{x, y, c_e, d_e\}$.** We check all possibilities (with $y$ symmetric to $x$):
     - **If $Y$ plays $d_e$:** $R_2 = \{a_e, b_e, d_e\}$ adds edge $b_e d_e$. Since $N_H(b_e) \cup N_H(d_e) = Z_e$ contains neither $x$ nor $y$, both $x$ and $y$ are eliminated, while $c_e \in N_H(b_e) \cap N_H(d_e)$ survives. Thus $P(S_0 \cup R_2) = \{c_e\}$, and **$X$ plays $c_e$ and wins immediately**.
     - **If $Y$ plays $c_e$:** $R_2 = \{a_e, b_e, c_e\}$ adds edges $a_e c_e, b_e c_e$. Since $d_e \in N_H(b_e) \cap N_H(c_e)$, $d_e \in P(S_0 \cup R_2)$. **$X$ plays $d_e$!** Now $R_3 = \{a_e, b_e, c_e, d_e\}$ contains edge $b_e d_e$ with $N_H(b_e) \cup N_H(d_e) = Z_e \subseteq R_3$, which eliminates both $x$ and $y$ and leaves $P(S_0 \cup R_3) = \emptyset$. Thus **$X$ wins immediately**.
     - **If $Y$ plays $x$ (symmetrically $y$):** $R_2 = \{a_e, b_e, x\}$ adds edge $x a_e$. Since $d_e \notin N_H(x) \cup N_H(a_e)$ while $y, c_e \in N_H(a_e)$, we have $P(S_0 \cup R_2) = \{y, c_e\}$. **$X$ plays $c_e$!** Now $R_3 = \{a_e, b_e, c_e, x\}$ adds edges $a_e c_e$ and $b_e c_e$. Because $N_H(b_e) \cup N_H(c_e) = Z_e \not\ni y$, the edge $b_e c_e$ immediately eliminates $y$, leaving $P(S_0 \cup R_3) = \emptyset$. Thus **$X$ wins immediately**.

In every case and subcase, $X$ forces a win within at most four plies after $Y$'s move $v$. $\square$

---

## 5. Proof of Theorem 1

### Proof of Theorem 1
**Membership in $\mathsf{PSPACE}$.**
Both $\mathrm{CIG}_{\mathfrak{g}}$ and $\mathrm{CIG}_{\ell_2}$ are finite, two-player, perfect-information impartial games on $G = (V, E)$ lasting at most $|V|$ moves. At any game state $S \subseteq V$, computing $I_{\mathfrak{g}}(S)$ (via $|S|$ breadth-first searches) or $I_{\ell_2}(S)$ (via checking common neighbors of non-adjacent pairs in $S$) takes polynomial time $O(|V|^3)$. Standard recursive alternating game-tree evaluation (minimax search) therefore decides whether Alice has a winning strategy in polynomial space.

**$\mathsf{PSPACE}$-hardness.**
Given an arbitrary instance $H_0 = (V_0, E_0)$ of **Node Kayles** (which is $\mathsf{PSPACE}$-complete by Schaefer [4, Theorem 4.1]), apply Step 1 if $|E_0| \le 1$ (preserving the winner by Claim 1) and construct the diameter-$2$ graph $G = \overline{H}$ of Step 2 in polynomial time. By Lemma 1(1), normal-play $\mathrm{CIG}_{\mathfrak{g}}(G)$ and normal-play $\mathrm{CIG}_{\ell_2}(G)$ have identical legal moves at every position, hence identical winners.

We prove that Alice has a winning strategy in $\mathrm{CIG}_{\mathfrak{g}}(G)$ if and only if Alice has a winning strategy in **Node Kayles**$(H_0)$. Since both games are finite, deterministic, impartial, and admit no draws, exactly one player $X \in \{\text{Alice}, \text{Bob}\}$ has a winning strategy $\sigma_X$ in **Node Kayles**$(H_0)$; let $Y$ be $X$'s opponent. It suffices to show that $X$ also has a winning strategy in $\mathrm{CIG}_{\mathfrak{g}}(G)$.

Define $X$'s strategy in $\mathrm{CIG}_{\mathfrak{g}}(G)$ as follows:
1. **Main phase (simulating **Node Kayles**$(H_0)$):** As long as the current selected set $S$ satisfies $S \subseteq V_0$ and $S$ is an independent set of $H_0$, Lemma 1 gives $P(S) = V(H) \setminus S \supseteq V_0 \setminus N_{H_0}[S]$. On $X$'s turn, $X$ plays the vertex $u := \sigma_X(S) \in V_0 \setminus N_{H_0}[S]$ prescribed by $X$'s winning strategy in **Node Kayles**$(H_0)$. Because $S$ was reached by a legal play in **Node Kayles**$(H_0)$ consistent with $\sigma_X$, such a vertex $u$ always exists, is playable in $\mathrm{CIG}_{\mathfrak{g}}(G)$, and keeps $S \cup \{u\} \subseteq V_0$ an independent set of $H_0$.
2. **Deviation / endgame phase:** Because $V_0$ is finite and $X$ never runs out of legal moves in **Node Kayles**$(H_0)$ while $Y$ plays legally in **Node Kayles**$(H_0)$, the game must eventually reach a turn of $Y$ at which $S \subseteq V_0$ is an independent set of $H_0$ and $Y$ cannot or chooses not to make a legal **Node Kayles** move in $H_0$. At that turn, $P(S) = V(H) \setminus S \neq \emptyset$ (for instance, $Z_e \subseteq P(S)$ for all $e \in E_0$), so $Y$ must select some vertex $v \in V(H) \setminus S$ that either belongs to $N_{H_0}(S) \subseteq V_0$ (Case 1) or belongs to $Z_e$ for some $e \in E_0$ (Case 2 or Case 3). By Lemma 2, $X$ immediately switches to the explicit local winning strategy inside $Z_e \cup \{x, y\}$ and wins $\mathrm{CIG}_{\mathfrak{g}}(G)$.

Hence $X$ wins $\mathrm{CIG}_{\mathfrak{g}}(G)$ whenever $X$ wins **Node Kayles**$(H_0)$, so Alice wins $\mathrm{CIG}_{\mathfrak{g}}(G)$ (and $\mathrm{CIG}_{\ell_2}(G)$) if and only if Alice wins **Node Kayles**$(H_0)$. Therefore both $\mathrm{CIG}_{\mathfrak{g}}$ and $\mathrm{CIG}_{\ell_2}$ are $\mathsf{PSPACE}$-complete even on graphs of diameter $2$. $\blacksquare$

---

## 6. Scope Notes and Remaining Open Variants

- **Resolved here:** Normal-play **Geodesic Convexity Interval Game** $\mathrm{CIG}_{\mathfrak{g}}$ (Harary 1984 / Buckley–Harary 1985 / Closed Geodetic Game) and normal-play **$\ell_2$-Convexity Interval Game** $\mathrm{CIG}_{\ell_2}$, both proved $\mathsf{PSPACE}$-complete on diameter-$2$ simple undirected graphs, relying exclusively on peer-reviewed **Node Kayles** $\mathsf{PSPACE}$-completeness (Schaefer [4, Theorem 4.1]).
- **Explicitly NOT claimed here (remain open):**
  - Normal-play monophonic $\mathrm{CIG}_{\mathfrak{m}}$ and $\mathrm{CIG}_{\ell_k}$ for $k \ge 3$ (the diamond gadget $G = \overline{H}$ admits induced $P_4$'s $a_e - d_e - x - b_e$, so $I_{\mathfrak{m}}$ and $I_{\ell_k}$ for $k \ge 3$ differ from $I_{\mathfrak{g}}$ on $G$).
  - Misère-play $\mathrm{CIG}_{\mathfrak{g}}$ (the avoidance variant).

---

## References

1. F. Harary, *Convexity in graphs: achievement and avoidance games*, Annals of Discrete Mathematics **20** (Convexity and Graph Theory, North-Holland Mathematics Studies **87**), p. 323, 1984.
2. F. Buckley and F. Harary, *Geodetic games for graphs*, Quaestiones Mathematicae **8**(4):321–334, 1985. (`doi:10.1080/16073606.1985.9631921`)
3. F. Buckley and F. Harary, *Closed geodetic games for graphs*, Congressus Numerantium **47**:131–138, 1985.
4. T. J. Schaefer, *On the complexity of some two-person perfect-information games*, Journal of Computer and System Sciences **16**(2):185–225, 1978. (`doi:10.1016/0022-0000(78)90045-4`)
