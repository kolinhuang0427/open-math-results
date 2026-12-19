# Proof: Misère Undirected Vertex Geography Is `PSPACE`-Complete on Planar Bipartite Graphs of Maximum Degree 4

## Exact Statement Resolved

**Source:** Gabriel Renault and Simon Schmidt, *"On the Complexity of the Misère Version of Three Games Played on Graphs"*, `arXiv:1401.0400v2` (2014; revised 2015) / *Theoretical Computer Science* (2015), `doi:10.1016/j.tcs.2015.06.034`, Section 4 (Conclusion):

> *"Our reductions for **Vertex Geography** on undirected graphs, **NimG-RM** and **NimG-MR** made an intensive use of odd cycles. Hence we investigated the restriction of those games to bipartite graphs. For **NimG-RM**, we showed that the game becomes polynomial in that case, whereas for **Vertex Geography** and **NimG-MR** the complexity is still unknown."*

**Problem (`Misère Undirected Vertex Geography`):**
Given a finite simple undirected graph $G = (V, E)$ and a starting vertex $s \in V$, two players alternate moving a token from its current vertex $u$ along an edge to an unvisited neighbor $v$, marking $u$ as visited (equivalently, deleting $u$ from the graph and placing the token at $v$). Under **misère play**, a player who starts their turn at a vertex with no unvisited neighbors **wins**. (We call a position an **$\mathcal{N}$-position** if the next player to move has a winning strategy, and a **$\mathcal{P}$-position** if the previous player—i.e., the opponent of the player to move—has a winning strategy.)

**Theorem.**
Determining whether $(G, s)$ is an $\mathcal{N}$-position in Misère Undirected Vertex Geography is $\mathsf{PSPACE}$-complete, even when $G$ is **planar**, **bipartite**, and has **maximum degree at most $4$**.

This resolves Renault & Schmidt's (2014/2015) open problem on bipartite graphs and strengthens their Corollary 2.4 (planar undirected graphs of maximum degree $5$, non-bipartite).

---

## Proof

### 1. Membership in $\mathsf{PSPACE}$

Every move permanently deletes one vertex from $G$, so every play lasts at most $|V(G)| - 1$ moves. A standard alternating depth-first search over the game tree maintains only the current vertex and the set of visited vertices, using $O(|V(G)|^2)$ bits (in fact $O(|V(G)| \log |V(G)|)$ bits). Hence the problem lies in $\mathsf{PSPACE}$.

### 2. Source Problem

We reduce from **normal-play Directed Vertex Geography**: given a finite loopless directed graph $D = (V, A)$ and a starting vertex $s \in V$, players alternate moving a token along an outgoing arc $(u, v) \in A$ and deleting $u$; the first player with no outgoing arc from the current vertex **loses**. By Lichtenstein and Sipser (*"Go is polynomial-space hard"*, *J. ACM* **27**(2):393–401, 1980), normal-play Directed Vertex Geography is $\mathsf{PSPACE}$-complete even when the underlying undirected graph of $D$ is **planar**, **bipartite**, and has **maximum (total) degree at most $3$** (and no self-loops; self-loops can never be traversed anyway).

### 3. The 8-Vertex Planar Bipartite Arc Gadget $H$

Define the undirected graph $H$ on $8$ vertices and $10$ edges with bipartition
$$L = \{a, c, d, e\}, \qquad R = \{b, f, g, \ell\},$$
designated **entry** vertex $a \in L$ and **exit** vertex $b \in R$, and edge set:
$$E(H) = \{af,\, ag,\, ef,\, eg,\, df,\, dg,\, d\ell,\, db,\, cg,\, cb\}.$$

Vertex degrees inside $H$:
$$\deg_H(a) = \deg_H(b) = \deg_H(c) = \deg_H(e) = 2, \quad \deg_H(f) = 3, \quad \deg_H(d) = \deg_H(g) = 4, \quad \deg_H(\ell) = 1.$$

**Planar embedding with $a$ and $b$ on the outer face:**
Place the vertices in $\mathbb{R}^2$ at
$$a = (0, 2),\; f = (2, 4),\; g = (2, 0),\; e = (2, 2),\; \ell = (3, 2),\; d = (4, 2),\; c = (4, 0),\; b = (6, 2)$$
with straight-line edges. The outer face boundary is the simple polygon $a\!-\!f\!-\!d\!-\!b\!-\!c\!-\!g\!-\!a$ (top chain $(0,2)\!\to\!(2,4)\!\to\!(4,2)\!\to\!(6,2)$ lies strictly above bottom chain $(0,2)\!\to\!(2,0)\!\to\!(4,0)\!\to\!(6,2)$ for all $x \in (0, 6)$). The remaining four edges $ef, eg$ (vertical segment $x = 2$, $y \in [0, 4]$), $dg$ (diagonal from $(4,2)$ to $(2,0)$, lying below $y=2$ for $x < 4$), and $d\ell$ (horizontal segment $y = 2$, $x \in [3, 4]$) lie inside this polygon and are pairwise interior-disjoint (sharing only intended endpoints $d, f, g$). Both $a$ (unique minimum $x = 0$) and $b$ (unique maximum $x = 6$) lie on the outer face.

### 4. Reduction Construction

Given a loopless directed graph $D = (V, A)$ and starting vertex $s \in V$, construct the undirected graph $G' = G'(D)$ as follows:
1. Include every vertex $u \in V$, together with a fresh degree-$1$ vertex $u'$ and edge $uu'$.
2. For every arc $(u, v) \in A$, create a fresh disjoint copy $H_{uv}$ of $H$ with vertices $\{a_{uv}, b_{uv}, c_{uv}, d_{uv}, e_{uv}, f_{uv}, g_{uv}, \ell_{uv}\}$, and add the two edges $u a_{uv}$ and $b_{uv} v$.

Notice that $G'$ is a finite **simple** graph (even if $D$ contains opposite arcs $(u,v)$ and $(v,u)$, each gets its own disjoint gadget copy), has $|V(G')| = 2|V| + 8|A|$ vertices and $|E(G')| = |V| + 12|A|$ edges, and is constructed in polynomial time.

**Preservation of bipartiteness, planarity, and maximum degree $4$:**
Suppose $D$ is bipartite with vertex partition $V = V_0 \sqcup V_1$, planar, and has maximum total degree $\Delta(D) \le 3$.
- **Bipartite:** Define $\chi : V(G') \to \{0, 1\}$ by $\chi(u) = i$ for $u \in V_i$, $\chi(u') = 1 - \chi(u)$, and for each arc $(u, v) \in A$ (so $\chi(v) = 1 - \chi(u)$):
  $$\chi(a_{uv}) = \chi(c_{uv}) = \chi(d_{uv}) = \chi(e_{uv}) = 1 - \chi(u), \qquad \chi(b_{uv}) = \chi(f_{uv}) = \chi(g_{uv}) = \chi(\ell_{uv}) = \chi(u).$$
  Every edge $uu'$ joins colors $\chi(u)$ and $1 - \chi(u)$; every edge $ua_{uv}$ joins $\chi(u)$ and $1 - \chi(u)$; every edge $b_{uv}v$ joins $\chi(u)$ and $\chi(v) = 1 - \chi(u)$; and every internal edge of $H_{uv}$ joins $\{a_{uv}, c_{uv}, d_{uv}, e_{uv}\}$ to $\{b_{uv}, f_{uv}, g_{uv}, \ell_{uv}\}$, which have opposite colors. Thus $G'$ is bipartite.
- **Planar:** Take a planar drawing of $D$. Replace each arc $(u, v)$ by the planar drawing of $H_{uv}$ embedded inside a thin neighborhood of the curve $(u, v)$ (possible since $a_{uv}$ and $b_{uv}$ lie on the outer face of $H_{uv}$), connecting $u$ to $a_{uv}$ and $b_{uv}$ to $v$ without crossings. Draw each pendant edge $uu'$ inside any face incident to $u$. Thus $G'$ is planar.
- **Maximum degree $\le 4$:** Each $u \in V$ has $\deg_{G'}(u) = \deg_D^{\mathrm{in}}(u) + \deg_D^{\mathrm{out}}(u) + 1 \le 3 + 1 = 4$; each $u'$ has degree $1$; in each $H_{uv}$, $\deg_{G'}(a_{uv}) = \deg_{G'}(b_{uv}) = 2 + 1 = 3$, $\deg_{G'}(d_{uv}) = \deg_{G'}(g_{uv}) = 4$, $\deg_{G'}(f_{uv}) = 3$, $\deg_{G'}(c_{uv}) = \deg_{G'}(e_{uv}) = 2$, and $\deg_{G'}(\ell_{uv}) = 1$. Hence $\Delta(G') \le 4$.

### 5. Gadget Behavior Lemmas (Misère Play)

In any graph $K$ containing an unvisited copy $H^*$ of $H$ (with vertices $a, b, c, d, e, f, g, \ell$) whose only possible edges to $V(K) \setminus V(H^*)$ are incident to $a$ or $b$, let $\mathrm{P}_1$ denote the player who enters $H^*$ from outside (so it is $\mathrm{P}_2$'s turn inside $H^*$).

#### Lemma 1 (Backward Entry Always Loses)
Suppose $K$ contains an unvisited copy $H^*$ of $H$ such that $b$ has no unvisited neighbors outside $H^*$, and suppose $\mathrm{P}_2$ starts their turn at $b$ (for example, $\mathrm{P}_1$ just moved from some vertex $v$ to $b$, deleting $v$). Then **$\mathrm{P}_2$ has a winning strategy** that never visits $a$ (and hence never leaves $H^*$).

*Proof.* Regardless of whether $a$ has any neighbors outside $H^*$, $\mathrm{P}_2$ plays the following completely forced sequence inside $H^*$:
1. $\mathrm{P}_2$ moves $b \to c$. Since $N_H(c) = \{b, g\}$ and $b$ is now visited, $\mathrm{P}_1$'s unique legal move is $c \to g$.
2. $\mathrm{P}_2$ moves $g \to e$. Since $N_H(e) = \{f, g\}$ and $g$ is now visited, $\mathrm{P}_1$'s unique legal move is $e \to f$.
3. $\mathrm{P}_2$ moves $f \to d$. Since $N_H(d) = \{b, f, g, \ell\}$ and $b, f, g$ are all visited, $\mathrm{P}_1$'s unique legal move is $d \to \ell$.
4. Now $\mathrm{P}_2$ is at $\ell$. Since $N_H(\ell) = \{d\}$ and $d$ is visited, $\mathrm{P}_2$ has no legal move and **wins** in misère play. $\square$

#### Lemma 2 (Dangling Forward Entry Always Loses)
Suppose $K$ contains an unvisited copy $H^*$ of $H$ such that neither $a$ nor $b$ has any unvisited neighbors outside $H^*$ (so $V(H^*)$ is connected to the rest of $K$ by nothing), and suppose $\mathrm{P}_2$ starts their turn at $a$ (for example, $\mathrm{P}_1$ just moved from some vertex $u$ to $a$, deleting $u$, when $b$ has no unvisited external neighbor). Then **$\mathrm{P}_2$ has a winning strategy** inside $H^*$.

*Proof.* $\mathrm{P}_2$ moves $a \to g$ (visited so far: $\{a, g\}$). The unvisited neighbors of $g$ are $\{c, d, e\}$, giving three cases for $\mathrm{P}_1$:
- **Case 1 ($\mathrm{P}_1$ moves $g \to d$):** $\mathrm{P}_2$ moves $d \to f$. Since $N_H(f) = \{a, d, e\}$ and $a, d$ are visited, $\mathrm{P}_1$'s unique legal move is $f \to e$. Now $N_H(e) = \{f, g\}$ are both visited, so $\mathrm{P}_2$ has no legal move and **wins**.
- **Case 2 ($\mathrm{P}_1$ moves $g \to e$):** $\mathrm{P}_2$ moves $e \to f$. Since $N_H(f) = \{a, d, e\}$ and $a, e$ are visited, $\mathrm{P}_1$'s unique legal move is $f \to d$. $\mathrm{P}_2$ then moves $d \to b$. Since $b$ has no unvisited neighbors outside $H^*$ and $N_H(b) = \{c, d\}$ with $d$ visited, $\mathrm{P}_1$'s unique legal move is $b \to c$. Now $N_H(c) = \{b, g\}$ are both visited, so $\mathrm{P}_2$ has no legal move and **wins**.
- **Case 3 ($\mathrm{P}_1$ moves $g \to c$):** $\mathrm{P}_2$ moves $c \to b$. Since $b$ has no unvisited neighbors outside $H^*$ and $N_H(b) = \{c, d\}$ with $c$ visited, $\mathrm{P}_1$'s unique legal move is $b \to d$. $\mathrm{P}_2$ then moves $d \to f$, forcing $\mathrm{P}_1$'s unique legal move $f \to e$ (as $N_H(f) = \{a, d, e\}$ and $a, d$ are visited). Now $N_H(e) = \{f, g\}$ are both visited, so $\mathrm{P}_2$ has no legal move and **wins**. $\square$

#### Lemma 3 (Live Forward Entry Simulates an Arc)
Suppose $K$ contains an unvisited copy $H^*$ of $H$ such that $a$ has no unvisited neighbors outside $H^*$ and $b$'s unique unvisited neighbor outside $H^*$ is a vertex $v \in V(K) \setminus V(H^*)$. Let $K_0 = K - V(H^*)$. If $\mathrm{P}_2$ starts their turn at $a$, then:
1. If $(K_0, v)$ is a misère $\mathcal{P}$-position, then **$\mathrm{P}_1$ has a winning strategy** from $(K, a)$.
2. If $(K_0, v)$ is a misère $\mathcal{N}$-position, then **$\mathrm{P}_2$ has a winning strategy** from $(K, a)$.

*Proof.*
**(1) Assume $(K_0, v)$ is a misère $\mathcal{P}$-position.** $\mathrm{P}_2$'s legal moves from $a$ are $a \to f$ and $a \to g$:
- **Subcase 1a ($\mathrm{P}_2$ moves $a \to f$):** $\mathrm{P}_1$ wins without even using $v$: $\mathrm{P}_1$ moves $f \to e$, forcing $\mathrm{P}_2$'s unique move $e \to g$ ($N_H(e) = \{f, g\}$); $\mathrm{P}_1$ moves $g \to c$, forcing $\mathrm{P}_2$'s unique move $c \to b$ ($N_H(c) = \{b, g\}$); $\mathrm{P}_1$ moves $b \to d$, forcing $\mathrm{P}_2$'s unique move $d \to \ell$ ($N_H(d) = \{b, f, g, \ell\}$ and $b, f, g$ are all visited). At $\ell$, $\mathrm{P}_1$ has no legal move and **wins**.
- **Subcase 1b ($\mathrm{P}_2$ moves $a \to g$):** $\mathrm{P}_1$ moves $g \to c$, forcing $\mathrm{P}_2$'s unique move $c \to b$ ($N_H(c) = \{b, g\}$). $\mathrm{P}_1$ then moves $b \to v$. At this point the visited vertices of $H^*$ are $\{a, g, c, b\}$, and the unvisited vertices $\{d, e, f, \ell\}$ have no edges to $V(K_0)$ (since every edge between $V(H^*)$ and $V(K_0)$ is incident to $a$ or $b$, both visited). Hence the game continues strictly on the connected component of $v$ inside $K_0$, which has the exact same misère outcome as $(K_0, v)$—a $\mathcal{P}$-position. Since it is $\mathrm{P}_2$'s turn at $v$, **$\mathrm{P}_1$ wins**.

**(2) Assume $(K_0, v)$ is a misère $\mathcal{N}$-position.** $\mathrm{P}_2$ moves $a \to g$, giving $\mathrm{P}_1$ the three options $\{c, d, e\}$:
- **Subcase 2a ($\mathrm{P}_1$ moves $g \to d$):** Identical to Case 1 of Lemma 2: $\mathrm{P}_2$ moves $d \to f$, forcing $f \to e$, leaving $\mathrm{P}_2$ with no legal move, so **$\mathrm{P}_2$ wins**.
- **Subcase 2b ($\mathrm{P}_1$ moves $g \to e$):** $\mathrm{P}_2$ moves $e \to f$, forcing $f \to d$, and $\mathrm{P}_2$ moves $d \to b$. From $b$, $\mathrm{P}_1$'s legal moves are $b \to c$ and $b \to v$:
  - If $\mathrm{P}_1$ moves $b \to c$, then $N_H(c) = \{b, g\}$ are both visited, so $\mathrm{P}_2$ has no move and **wins**.
  - If $\mathrm{P}_1$ moves $b \to v$, the remaining unvisited vertex $c$ of $H^*$ is isolated from $V(K_0)$ (its neighbors $b, g$ are visited), so the game continues on the component of $v$ in $K_0$. Since $(K_0, v)$ is a misère $\mathcal{N}$-position and it is $\mathrm{P}_2$'s turn at $v$, **$\mathrm{P}_2$ wins**.
- **Subcase 2c ($\mathrm{P}_1$ moves $g \to c$):** $\mathrm{P}_2$ moves $c \to b$. From $b$, $\mathrm{P}_1$'s legal moves are $b \to d$ and $b \to v$:
  - If $\mathrm{P}_1$ moves $b \to d$, then $\mathrm{P}_2$ moves $d \to f$, forcing $f \to e$, leaving $\mathrm{P}_2$ with no move, so **$\mathrm{P}_2$ wins**.
  - If $\mathrm{P}_1$ moves $b \to v$, the remaining unvisited vertices $\{d, e, f, \ell\}$ of $H^*$ are disconnected from $V(K_0)$ (their only possible boundary vertices $a, b$ are visited), so the game continues on the component of $v$ in $K_0$. Since $(K_0, v)$ is a misère $\mathcal{N}$-position and it is $\mathrm{P}_2$'s turn at $v$, **$\mathrm{P}_2$ wins**. $\square$

### 6. Inductive Proof of Correctness

To make the induction completely airtight (including dangling gadgets created when earlier vertices of $D$ are visited), define $\mathcal{C}(D, s)$ for a finite loopless directed graph $D = (V, A)$ and $s \in V$ to be the family of all undirected graphs $G^*$ obtained from $G'(D)$ by additionally attaching to each vertex $w \in V$ any finite (possibly zero) number of fresh, pairwise vertex-disjoint copies of $H$, each attached either:
- as a **dangling forward gadget** (edge $wa$ only, with $b$ having no external neighbor), or
- as a **dangling backward gadget** (edge $wb$ only, with $a$ having no external neighbor).

Clearly $G'(D) \in \mathcal{C}(D, s)$ (zero dangling gadgets).

**Claim.** For every finite loopless directed graph $D = (V, A)$, every $s \in V$, and every $G^* \in \mathcal{C}(D, s)$, the position $(G^*, s)$ in Misère Undirected Vertex Geography is an $\mathcal{N}$-position if and only if $(D, s)$ in normal-play Directed Vertex Geography is an $\mathcal{N}$-position.

*Proof.* By strong induction on $|V|$.

**Base case ($|V| = 1$, $V = \{s\}$):** Since $D$ is loopless, $A = \emptyset$, so $(D, s)$ has no legal move and is a normal $\mathcal{P}$-position. In $(G^*, s)$, every neighbor of $s$ is either:
- the pendant leaf $s'$ (moving $s \to s'$ leaves $\mathrm{P}_2$ with no move, so $\mathrm{P}_2$ wins);
- the entry $a$ of a dangling forward gadget (by Lemma 2, $\mathrm{P}_2$ wins); or
- the exit $b$ of a dangling backward gadget (by Lemma 1, $\mathrm{P}_2$ wins).

Hence every move from $s$ loses for $\mathrm{P}_1$ (and if $s$ had no neighbors at all, impossible since $s'$ exists, $\mathrm{P}_1$ would win). Thus $(G^*, s)$ is a misère $\mathcal{P}$-position.

**Inductive step ($|V| \ge 2$):** In $(G^*, s)$, consider every legal move of $\mathrm{P}_1$ from $s$ (which marks $s$ as visited):
1. Moving $s \to s'$: $\mathrm{P}_2$ has no legal move and wins immediately.
2. Moving $s \to a$ of a dangling forward gadget: neither $a$ nor $b$ now has any unvisited neighbor outside the gadget, so by Lemma 2, $\mathrm{P}_2$ wins.
3. Moving $s \to b$ of a dangling backward gadget: $b$ has no unvisited neighbor outside the gadget, so by Lemma 1, $\mathrm{P}_2$ wins.
4. Moving $s \to b_{ws}$ for a real incoming arc $(w, s) \in A$: since $s$ is now visited, $b_{ws}$ has no unvisited neighbor outside $H_{ws}$, so by Lemma 1, $\mathrm{P}_2$ wins (regardless of the status of $w$).
5. Moving $s \to a_{sv}$ for a real outgoing arc $(s, v) \in A$: let $K = G^* - s$ and $K_0 = K - V(H_{sv})$. Since $s$ is deleted, $a_{sv}$ has no unvisited neighbor outside $H_{sv}$, and $b_{sv}$'s unique unvisited neighbor outside $H_{sv}$ is $v$.
   Examine the connected component of $v$ in $K_0$:
   - The vertex $s'$, all dangling gadgets on $s$, and $H_{sv}$ are deleted or disconnected from $v$.
   - For every other real outgoing arc $(s, w) \in A$ ($w \neq v$), since $s$ is deleted, $H_{sw}$ becomes a dangling backward gadget attached to $w \in V \setminus \{s\}$.
   - For every real incoming arc $(w, s) \in A$ (including $(v, s)$ if $D$ has a $2$-cycle on $\{s, v\}$!), since $s$ is deleted, $H_{ws}$ becomes a dangling forward gadget attached to $w \in V \setminus \{s\}$.
   - Every arc $(x, y) \in A$ with $x, y \in V \setminus \{s\}$ remains a live gadget $H_{xy}$ of $G'(D - s)$.
   Therefore, $K_0$ (up to isolated components not containing $v$, which are unreachable and do not affect play from $v$) belongs to $\mathcal{C}(D - s, v)$!
   By the inductive hypothesis applied to $D - s$ (since $|V \setminus \{s\}| = |V| - 1$), $(K_0, v)$ is a misère $\mathcal{N}$-position iff $(D - s, v)$ is a normal $\mathcal{N}$-position.
   By Lemma 3 applied to $(K, a_{sv})$, moving $s \to a_{sv}$ is a winning move for $\mathrm{P}_1$ if and only if $(K_0, v)$ is a misère $\mathcal{P}$-position, i.e., if and only if $(D - s, v)$ is a normal $\mathcal{P}$-position.

Combining cases (1)–(5), $\mathrm{P}_1$ has a winning move from $(G^*, s)$ if and only if there exists $(s, v) \in A$ such that $(D - s, v)$ is a normal $\mathcal{P}$-position, which holds if and only if $(D, s)$ is a normal $\mathcal{N}$-position. This completes the induction. $\square$

Applying the Claim to $G^* = G'(D)$ gives a polynomial-time many-one reduction from planar bipartite max-degree-$3$ normal-play Directed Vertex Geography to planar bipartite max-degree-$4$ Misère Undirected Vertex Geography. Combined with membership in $\mathsf{PSPACE}$, the theorem is proved. $\blacksquare$

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/rs-1401.0400-misere-uvg-bipartite/verify.py
```
Exact-arithmetic pure-stdlib Python (`0 float`, `0 ast.Div`), checking:
1. Gadget $H$ properties: 8 vertices, 10 edges, bipartite, max degree 4, outer-face straight-line planar embedding (exact integer orientation/cross-product intersection tests on all 45 edge pairs + outer-face rays from $a$ and $b$).
2. Exhaustive verification of Lemmas 1, 2, and 3 across all endpoint configurations (`del`, `N`, `P`) AND explicit verification that the stated strategies in Lemmas 1–3 win against **every** legal opponent response.
3. Full end-to-end game-tree equivalence `misere_outcome(G*, s) == normal_outcome(D, s)` on all loopless digraphs on $n \le 3$ vertices (including 2-cycles) and random digraphs on $n = 4$ vertices (including random dangling forward/backward gadgets in $\mathcal{C}(D, s)$).
4. Verification of bipartiteness (explicit 2-coloring) and $\Delta(G') \le 4$ on random bipartite max-degree-3 digraphs up to $n = 12$ vertices.

## Note on What This Is Not

This is a self-contained written proof with exact-arithmetic computational verification on finite instances; it is not peer-reviewed and has not yet been formalized in Lean. It does not settle the complexity of `Misère NimG-MR` on bipartite graphs (also mentioned in Renault & Schmidt 2014/2015 §4), nor whether Misère Undirected Vertex Geography remains $\mathsf{PSPACE}$-complete on planar bipartite graphs of maximum degree **$3$**.
