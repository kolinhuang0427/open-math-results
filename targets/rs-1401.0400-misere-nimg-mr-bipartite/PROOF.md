# Proof: Misère `NimG-MR` (`+NL`, `+L`, and Mixed) Is `PSPACE`-Complete (for Bounded Weights) on Planar Bipartite Graphs

## Exact Statement Resolved

**Source:** Gabriel Renault and Simon Schmidt, *"On the Complexity of the Misère Version of Three Games Played on Graphs"*, `arXiv:1401.0400v2` (2014; revised 2015) / *Theoretical Computer Science* (2015), `doi:10.1016/j.tcs.2015.06.034`, Section 4 (Conclusion):

> *"Our reductions for **Vertex Geography** on undirected graphs, **NimG-RM** and **NimG-MR** made an intensive use of odd cycles. Hence we investigated the restriction of those games to bipartite graphs. For **NimG-RM**, we showed that the game becomes polynomial in that case, whereas for **Vertex Geography** and **NimG-MR** the complexity is still unknown."*

**Rules of Misère `NimG-MR`:**
An instance is a tuple $(G, s, w)$ where $G = (V, E)$ is a finite undirected graph (simple except for optional self-loops; in `NimG-MR+NL` no vertex has a self-loop, in `NimG-MR+L` every vertex has a self-loop, and in general `NimG-MR` an arbitrary subset of vertices has self-loops), $w : V \to \mathbb{Z}_{\ge 0}$ is a vertex weight function, and $s \in V$ is the starting vertex. Two players alternate turns. On a turn starting at current vertex $u$, a player selects a neighbor $v$ of $u$ (allowing $v = u$ iff $u$ has a self-loop) with $w(v) \ge 1$, chooses an integer $k \in \{0, \dots, w(v) - 1\}$, sets $w(v) \leftarrow k$, and moves the pointer to $v$; we denote this move by $(u, k, v)$. Under **misère play**, a player who starts their turn at a vertex having no neighbor of positive weight **wins**.

We call a position an **$\mathcal{N}$-position** if the next player to move has a winning strategy, and a **$\mathcal{P}$-position** otherwise (the opponent has a winning strategy).

**Theorem.**
On finite **planar** graphs whose non-loop subgraph is **bipartite** with **maximum non-loop degree at most $5$**:
1. **`Misère NimG-MR+NL`** (no self-loops) is $\mathsf{PSPACE}$-complete even with **constant weight $w \equiv 1$** (and hence for every fixed weight bound $c \ge 1$), and $\mathsf{PSPACE}$-hard for unbounded weights.
2. **`Misère NimG-MR+L`** (every vertex has a self-loop) is $\mathsf{PSPACE}$-complete even with **strictly positive weights $w : V \to \{1, 2\}$** (with only a single vertex of weight $2$, and all others of weight $1$; hence for every fixed bound $c \ge 2$), and $\mathsf{PSPACE}$-hard for unbounded weights. (Moreover, if initial $w(s) = 0$ is permitted, it is already $\mathsf{PSPACE}$-complete with $w(v) \in \{0, 1\}$, $w(s) = 0$, and maximum non-loop degree at most $4$.)
3. **`Misère NimG-MR`** (arbitrary loop set) is $\mathsf{PSPACE}$-complete for every fixed weight bound $c \ge 2$ (using strictly positive weights in $\{1, 2\}$) and $\mathsf{PSPACE}$-hard for unbounded weights.

---

## Proof

### Step 1: Membership in $\mathsf{PSPACE}$ for Bounded Weights

If $w(v) \le c$ for a fixed constant $c \ge 1$, then every legal move strictly decreases $\sum_{v \in V} w(v) \le c|V|$ by at least $1$, so every play terminates in at most $c|V|$ moves. An alternating depth-first search over the game tree stores only the current vertex and current weight vector along the path from the root, using $O(c|V| \cdot (|V| \log(c+1))) = \mathrm{poly}(|V|)$ space. Thus every fixed-weight-bound variant lies in $\mathsf{PSPACE}$.

### Step 2: Self-Contained Base Hardness (Misère Undirected Vertex Geography)

We first recall and prove in full that **Misère Undirected Vertex Geography** is $\mathsf{PSPACE}$-complete on finite simple planar bipartite graphs of maximum degree at most $4$ (for full exposition, see also the proof below, which is completely self-contained).

Reduce from normal-play **Directed Vertex Geography** on a finite loopless directed graph $D = (V, A)$ starting at $s \in V$ whose underlying graph is planar, bipartite ($V = V_0 \sqcup V_1$), and has maximum total degree $\Delta(D) \le 3$ ($\mathsf{PSPACE}$-complete by Lichtenstein and Sipser, *J. ACM* **27**(2):393–401, 1980).

Define the $8$-vertex, $10$-edge planar bipartite arc gadget $H$ with bipartition $L = \{a, c, d, e\}$, $R = \{b, f, g, \ell\}$, entry $a \in L$, exit $b \in R$, and edges
$$E(H) = \{af,\, ag,\, ef,\, eg,\, df,\, dg,\, d\ell,\, db,\, cg,\, cb\}.$$
Degrees in $H$: $\deg_H(a) = \deg_H(b) = \deg_H(c) = \deg_H(e) = 2$, $\deg_H(f) = 3$, $\deg_H(d) = \deg_H(g) = 4$, $\deg_H(\ell) = 1$.
Straight-line planar embedding with $a, b$ on the outer face:
$$a=(0,2),\; f=(2,4),\; g=(2,0),\; e=(2,2),\; \ell=(3,2),\; d=(4,2),\; c=(4,0),\; b=(6,2).$$
(The outer boundary is the simple polygon $a\!-\!f\!-\!d\!-\!b\!-\!c\!-\!g\!-\!a$; the interior edges $ef, eg, dg, d\ell$ are pairwise interior-disjoint; $a$ has unique minimum $x = 0$ and $b$ has unique maximum $x = 6$, so both lie on the outer face.)

Construct $G_0 = G_0(D)$ by attaching a degree-$1$ vertex $u'$ to each $u \in V$, and replacing each arc $(u, v) \in A$ with a disjoint copy $H_{uv}$ of $H$ connected via edges $ua_{uv}$ and $b_{uv}v$. Then:
- **Simple:** disjoint gadget per arc (even for opposite arcs $(u,v), (v,u)$).
- **Bipartite:** $\chi(u) = i$ for $u \in V_i$; $\chi(u') = 1 - \chi(u)$; $\chi(a_{uv}) = \chi(c_{uv}) = \chi(d_{uv}) = \chi(e_{uv}) = 1 - \chi(u)$; $\chi(b_{uv}) = \chi(f_{uv}) = \chi(g_{uv}) = \chi(\ell_{uv}) = \chi(u)$ (valid since $\chi(v) = 1 - \chi(u)$).
- **Planar:** embed each $H_{uv}$ in a thin neighborhood of arc $(u, v)$ and each leaf $u'$ inside an incident face of $u$.
- **Max degree $\le 4$:** $\deg_{G_0}(u) = \deg_D(u) + 1 \le 4$; $\deg_{G_0}(a_{uv}) = \deg_{G_0}(b_{uv}) = 3$; all other degrees $\le 4$.

**Gadget Misère Lemmas** (for an unvisited copy $H^*$ of $H$ in $K$, $\mathrm{P}_2$ to move inside $H^*$, external edges incident only to $a, b$):
- **Backward entry ($b$ has no unvisited external neighbor, $\mathrm{P}_2$ at $b$):** $\mathrm{P}_2$ wins unconditionally without visiting $a$: $\mathrm{P}_2$ plays $b \to c$ (forces $\mathrm{P}_1$: $c \to g$), $\mathrm{P}_2$ plays $g \to e$ (forces $e \to f$), $\mathrm{P}_2$ plays $f \to d$ (forces $d \to \ell$); at $\ell$, $\mathrm{P}_2$ has no move and wins.
- **Dangling forward entry ($a, b$ have no unvisited external neighbors, $\mathrm{P}_2$ at $a$):** $\mathrm{P}_2$ plays $a \to g$ and wins:
  - $g \to d$: $\mathrm{P}_2$ plays $d \to f$ (forces $f \to e$), $\mathrm{P}_2$ has no move at $e$ and wins.
  - $g \to e$: $\mathrm{P}_2$ plays $e \to f$ (forces $f \to d$), $\mathrm{P}_2$ plays $d \to b$ (forces $b \to c$), $\mathrm{P}_2$ has no move at $c$ and wins.
  - $g \to c$: $\mathrm{P}_2$ plays $c \to b$ (forces $b \to d$), $\mathrm{P}_2$ plays $d \to f$ (forces $f \to e$), $\mathrm{P}_2$ has no move at $e$ and wins.
- **Live forward entry ($a$ has no unvisited external neighbor, $b$'s unique unvisited external neighbor is $v$, $K_0 = K - V(H^*)$, $\mathrm{P}_2$ at $a$):**
  - If $(K_0, v)$ is a misère $\mathcal{P}$-position, $\mathrm{P}_1$ wins: against $a \to f$, $\mathrm{P}_1$ plays $f \to e$ (forces $e \to g$), $g \to c$ (forces $c \to b$), $b \to d$ (forces $d \to \ell$), and wins at $\ell$; against $a \to g$, $\mathrm{P}_1$ plays $g \to c$ (forces $c \to b$), then $b \to v$, isolating $\{d, e, f, \ell\}$ from $K_0$ and leaving $\mathrm{P}_2$ at the $\mathcal{P}$-position $(K_0, v)$.
  - If $(K_0, v)$ is a misère $\mathcal{N}$-position, $\mathrm{P}_2$ plays $a \to g$ and wins: against $g \to d$, play $d \to f$ (forces $f \to e$, win); against $g \to e$, play $e \to f$ (forces $f \to d$), $d \to b$ (if $b \to c$, $\mathrm{P}_2$ wins immediately; if $b \to v$, $c$ is isolated and $\mathrm{P}_2$ wins at $(K_0, v)$); against $g \to c$, play $c \to b$ (if $b \to d$, play $d \to f$, forcing $f \to e$, win; if $b \to v$, $\{d, e, f, \ell\}$ are isolated and $\mathrm{P}_2$ wins at $(K_0, v)$).

By strong induction on $|V(D)|$ over the class $\mathcal{C}(D, s)$ obtained from $G_0(D)$ by attaching arbitrary finite numbers of dangling forward (at $a$) and backward (at $b$) copies of $H$ to vertices of $D$: for $|V| = 1$, every move from $s$ goes to $s'$ or a dangling gadget and loses (matching normal $\mathcal{P}$-position); for $|V| \ge 2$, moving to $s'$, any dangling gadget, or any real incoming $b_{ws}$ loses, while moving to a real outgoing $a_{sv}$ reduces to the reachable component of $v$ in $G^* - s - V(H_{sv})$, which belongs to $\mathcal{C}(D - s, v)$ (with remaining arcs incident to $s$, including any reverse arc $(v, s)$, becoming dangling gadgets). Hence $(G_0(D), s)$ is a misère $\mathcal{N}$-position iff $(D, s)$ is a normal $\mathcal{N}$-position.

---

### Step 3: Equivalence When $w(s) = 0$ and $w(v) = 1$ for $v \neq s$

Let $(G, s)$ be any finite simple undirected graph (in particular, $G = G_0(D)$, planar, bipartite, $\Delta(G) \le 4$) and let $L_0 \subseteq V(G)$ be **any** subset of vertices given self-loops. Define $w_0 : V(G) \to \{0, 1\}$ by $w_0(s) = 0$ and $w_0(v) = 1$ for all $v \in V(G) \setminus \{s\}$.

**Lemma A.** For every $L_0 \subseteq V(G)$, the misère outcome of `NimG-MR` on $(G, s, w_0)$ (with self-loops at $L_0$) equals the misère outcome of Undirected Vertex Geography on $(G, s)$.

*Proof.* We maintain the invariant that at the start of every turn, the pointer lies on a vertex $u$ with $w(u) = 0$, and the set of vertices with weight $1$ is precisely the set of unvisited vertices of $G$ (while all visited vertices, including $u$, have weight $0$). This holds initially. Because $w(u) = 0$, the self-loop at $u$ (if $u \in L_0$) is not a legal move. Every legal move $(u, k, v)$ must choose a distinct neighbor $v \in N_G(u)$ with $w(v) = 1$ and set $w(v) \leftarrow k = 0$. This preserves the invariant and establishes an exact isomorphism between the two game trees (a player has no legal move iff the current vertex has no unvisited neighbors). $\square$

*(This already yields $\mathsf{PSPACE}$-completeness of Misère `NimG-MR+NL`, `NimG-MR+L`, and mixed `NimG-MR` on planar bipartite graphs of maximum non-loop degree $\le 4$ whenever $w(s) = 0$ is permitted.)*

---

### Step 4: Eliminating the Zero Weight at $s$ (Strictly Positive Weights)

To ensure **strictly positive** initial weights $w(v) \ge 1$ for every vertex $v$ (matching the strict-positivity convention used elsewhere in `arXiv:1401.0400v2`), we attach a tiny entry gadget to $s$:

#### Case 1: `Misère NimG-MR+NL` (and any `NimG-MR` where the new start vertex $s_1$ has no loop)

Given $(G, s)$ from Step 2 (planar, bipartite, $\Delta(G) \le 4$), construct $(G^+, s_1, w^+)$ by adding two fresh vertices $s_0, s_1$ and two edges $s_1 s_0$ and $s_0 s$, setting $w^+(v) = 1$ for **all** $v \in V(G^+) = V(G) \cup \{s_0, s_1\}$, and starting at $s_1$. (We allow any loop set $L_0 \subseteq V(G) \cup \{s_0\}$, with $s_1$ loopless.)

Clearly $G^+$ is planar (draw the $2$-edge path $s_1\!-\!s_0\!-\!s$ in any face incident to $s$), its non-loop subgraph is bipartite ($\chi(s_0) = 1 - \chi(s)$, $\chi(s_1) = \chi(s)$), and its maximum non-loop degree is at most $\max(\Delta(G), \deg_G(s) + 1) \le 5$.

**Claim 1.** $(G^+, s_1, w^+)$ is a misère $\mathcal{N}$-position iff $(G, s)$ is a misère $\mathcal{N}$-position in Undirected Vertex Geography.

*Proof.*
- Turn 1 ($\mathrm{P}_1$ at $s_1$): since $s_1$ has no self-loop and its unique neighbor is $s_0$ with $w^+(s_0) = 1$, $\mathrm{P}_1$'s unique legal move is $(s_1, 0, s_0)$, setting $w(s_0) = 0$.
- Turn 2 ($\mathrm{P}_2$ at $s_0$): since $w(s_0) = 0$, any self-loop at $s_0$ is unusable. Thus $\mathrm{P}_2$'s only two legal moves are $(s_0, 0, s_1)$ and $(s_0, 0, s)$:
  - If $\mathrm{P}_2$ plays $(s_0, 0, s_1)$, setting $w(s_1) = 0$, then $\mathrm{P}_1$ is at $s_1$ with $w(s_1) = 0$ and unique neighbor $s_0$ with $w(s_0) = 0$. Thus $\mathrm{P}_1$ has no legal move and **wins** in misère play.
  - If $\mathrm{P}_2$ plays $(s_0, 0, s)$, setting $w(s) = 0$, then $\mathrm{P}_1$ is at $s$ with $w(s_0) = w(s) = 0$, $w(s_1) = 1$ (permanently disconnected from $s$ by $w(s_0) = 0$), and $w(v) = 1$ for all $v \in V(G) \setminus \{s\}$. The reachable component is precisely $(G, s, w_0)$ from Lemma A, so $\mathrm{P}_1$ wins iff $(G, s)$ is a misère $\mathcal{N}$-position.
- Therefore, if $(G, s)$ is an $\mathcal{N}$-position, $\mathrm{P}_1$ wins against both replies of $\mathrm{P}_2$; if $(G, s)$ is a $\mathcal{P}$-position, $\mathrm{P}_2$ wins by replying $(s_0, 0, s)$. $\square$

#### Case 2: `Misère NimG-MR+L` (and any `NimG-MR` where the new start vertex $t$ has a self-loop)

Given $(G, s)$ from Step 2 (planar, bipartite, $\Delta(G) \le 4$), construct $(G^\sharp, t, w^\sharp)$ by adding a single fresh vertex $t$ with a self-loop and one edge $ts$, setting $w^\sharp(t) = 2$ and $w^\sharp(v) = 1$ for all $v \in V(G)$, and starting at $t$. (We allow any loop set on $V(G)$, in particular all vertices of $V(G)$ in `NimG-MR+L`.)

Clearly $G^\sharp$ is planar, its non-loop subgraph is bipartite ($\chi(t) = 1 - \chi(s)$), its maximum non-loop degree is at most $\max(\Delta(G), \deg_G(s) + 1) \le 5$, and $w^\sharp(v) \in \{1, 2\}$ for all $v \in V(G^\sharp)$.

**Claim 2.** $(G^\sharp, t, w^\sharp)$ is a misère $\mathcal{N}$-position iff $(G, s)$ is a misère $\mathcal{N}$-position in Undirected Vertex Geography.

*Proof.* From $t$ with $w^\sharp(t) = 2$ and $w^\sharp(s) = 1$, $\mathrm{P}_1$ has exactly three legal moves: $(t, 0, t)$, $(t, 1, t)$, and $(t, 0, s)$.

- **If $(G, s)$ is a misère $\mathcal{N}$-position:** $\mathrm{P}_1$ plays $(t, 0, t)$, setting $w(t) = 0$. Now $\mathrm{P}_2$ is at $t$ with $w(t) = 0$, so its unique legal move is $(t, 0, s)$, setting $w(s) = 0$. Then $\mathrm{P}_1$ is at $s$ with $w(t) = w(s) = 0$ and $w(v) = 1$ for all $v \in V(G) \setminus \{s\}$. Since $w(t) = 0$, the remaining game is identical to $(G, s, w_0)$, so by Lemma A, $\mathrm{P}_1$ wins.

- **If $(G, s)$ is a misère $\mathcal{P}$-position:** We show $\mathrm{P}_2$ wins against all three first moves of $\mathrm{P}_1$:
  1. **$\mathrm{P}_1$ plays $(t, 0, t)$:** $\mathrm{P}_2$ plays $(t, 0, s)$, leaving $\mathrm{P}_1$ at $(G, s, w_0)$ (since $w(t) = 0$). By Lemma A and the assumption that $(G, s)$ is a $\mathcal{P}$-position, $\mathrm{P}_2$ wins.
  2. **$\mathrm{P}_1$ plays $(t, 0, s)$** (setting $w(s) = 0$, leaving $w(t) = 2$): $\mathrm{P}_2$ plays $(s, 1, t)$, setting $w(t) = 1$. Now $\mathrm{P}_1$ is at $t$ with $w(t) = 1$ and $w(s) = 0$, so $\mathrm{P}_1$'s unique legal move is $(t, 0, t)$, setting $w(t) = 0$. Then $\mathrm{P}_2$ is at $t$ with $w(t) = w(s) = 0$ and has no legal move, so $\mathrm{P}_2$ **wins** in misère play.
  3. **$\mathrm{P}_1$ plays $(t, 1, t)$** (setting $w(t) = 1$, $w(s) = 1$): $\mathrm{P}_2$ plays $(t, 0, s)$, setting $w(s) = 0$ while $w(t) = 1$ remains. Now $\mathrm{P}_1$ is at $s$ with $w(s) = 0$ (so any loop at $s$ is unusable). Consider $\mathrm{P}_1$'s legal moves from $s$:
     - If $\mathrm{P}_1$ plays $(s, 0, t)$, setting $w(t) = 0$, then $\mathrm{P}_2$ is at $t$ with $w(t) = w(s) = 0$ and has no legal move, so $\mathrm{P}_2$ **wins**.
     - If $\mathrm{P}_1$ plays $(s, 0, v)$ for some $v \in N_G(s)$ (note that in $G = G_0(D)$ the pendant leaf $s'$ exists, and if $s$ were isolated in $G$ then $(G, s)$ would be an $\mathcal{N}$-position, contradicting assumption), setting $w(v) = 0$, then $w(s) = 0$ permanently disconnects $t$ from $v$. Thus the remaining game is identical to Misère `NimG-MR` on $(G - s, v, w_0')$ where $w_0'(v) = 0$ and $w_0'(x) = 1$ for $x \in V(G) \setminus \{s, v\}$. By Lemma A, this has the same misère outcome as $(G - s, v)$ in Undirected Vertex Geography. Since $(G, s)$ is a misère $\mathcal{P}$-position, every move $(G - s, v)$ is a misère $\mathcal{N}$-position, and it is $\mathrm{P}_2$'s turn at $v$, so $\mathrm{P}_2$ **wins**. $\square$

Combining Steps 1–4 establishes all three parts of the theorem (polynomial-time many-one reduction of size $|V(G^+)| = 2|V(D)| + 8|A(D)| + 2$ for `+NL`, and $|V(G^\sharp)| = 2|V(D)| + 8|A(D)| + 1$ for `+L`). $\blacksquare$

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/rs-1401.0400-misere-nimg-mr-bipartite/verify.py
```
Exact-arithmetic pure-stdlib Python (`0 float`, `0 ast.Div`), checking:
1. Lemma A (`w(s)=0, w=1` with `+NL`, `+L`, and random loop sets) equals Misère Undirected Vertex Geography across all connected bipartite graphs on $n \le 5$ vertices (all starts).
2. Claim 1 (`+NL` and mixed loops with $s_1$ loopless, constant weight $w^+ \equiv 1$) equals Misère UVG across all small bipartite graphs (including isolated `s`, paths, cycles, trees, random bipartite graphs up to $n = 7$) AND explicitly verifies the proof's winning strategies.
3. Claim 2 (`+L` and mixed loops with $t$ looped, $w^\sharp(t) = 2$ and $w^\sharp(v) = 1$) equals Misère UVG across all small bipartite graphs (including isolated `s`!) AND explicitly verifies $\mathrm{P}_2$'s winning strategy against all three first moves on $\mathcal{P}$-positions.
4. Full end-to-end check from `D` (Directed Vertex Geography) through `G_0(D)` to `G^+(D)` (`+NL`, `w ≡ 1`) and `G^\sharp(D)` (`+L`, `w in {1, 2}`), verifying exact outcome equality, bipartiteness (2-coloring), and max non-loop degree $\le 5$.

## Note on What This Is Not

This is a self-contained written proof with exact-arithmetic verification on finite instances; it is not peer-reviewed and has not yet been formalized in Lean. It does not settle Burke & George's separate question (`arXiv:1101.1507v3` Open Problem 1) of whether **unbounded** binary-encoded `NimG-MR` lies in $\mathsf{PSPACE}$.
