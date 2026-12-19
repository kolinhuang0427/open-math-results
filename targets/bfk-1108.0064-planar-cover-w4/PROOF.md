# $\mathsf{NP}$-Completeness of $\mathrm{Planar-Cover}(W_4)$

## Problem Statement and Main Result

Let $W_4$ denote the $4$-wheel graph on five vertices $V(W_4) = \{0, 1, 2, 3, 4\}$, where $0$ is the degree-$4$ central hub adjacent to every vertex of the $4$-cycle $1\text{--}2\text{--}3\text{--}4\text{--}1$:
$$E(W_4) = \{01,\, 02,\, 03,\, 04,\, 12,\, 23,\, 34,\, 41\}.$$
A simple undirected graph $G$ *covers* $W_4$ (written $G \to W_4$) if there exists a graph homomorphism $f : V(G) \to V(W_4)$ that restricts at every vertex $v \in V(G)$ to a bijection $f|_{N_G(v)} : N_G(v) \to N_{W_4}(f(v))$. The decision problem $\mathrm{Planar-Cover}(W_4)$ asks whether a given simple planar graph $G$ covers $W_4$.

In their study of Kratochvíl's question (*"Is it true that $\mathrm{PlanarCover}(H)$ is $\mathsf{NP}$-complete if and only if $\mathrm{Cover}(H)$ is $\mathsf{NP}$-complete and the graph $H$ admits a planar cover?"*, Question 1 of `arXiv:1108.0064v1`), Ondřej Bílka, Jozef Jirásek, Pavel Klavík, Martin Tancer, and Jan Volec (*On the Complexity of Planar Covering of Small Graphs*, *WG 2011*, LNCS 6986, pp. 83–94; `arXiv:1108.0064v1`, Section 5 "Conclusions", `planar_covering.tex` L542–547) settled $\mathrm{Planar-Cover}(H)$ for all graphs $H$ on at most five vertices except $W_4$, writing verbatim:

> *"Our results give a positive answer to Question 1 for all graphs with at most five vertices except for $W_4$, the wheel graph with four outer vertices ($\mathrm{Cover}(W_4)$ is $\mathsf{NP}$-complete; see [KPT98]). ... Since the symmetries of $W_4$ are different from the symmetries of other graphs solved in this paper, a reduction would require a new technique. We note that we were able to prove hardness of partial $\mathrm{PlanarCover}(W_4)$."*

**Theorem 1.** *$\mathrm{Planar-Cover}(W_4)$ is $\mathsf{NP}$-complete, even when restricted to simple, connected, planar graphs $G$ of degree set $\{3, 4\}$.*

**Corollary 2.** *For every connected simple graph $H$ on at most $5$ vertices that admits a planar cover (indeed, every connected simple graph on at most $5$ vertices embeds in the projective plane and hence admits a planar cover), $\mathrm{Planar-Cover}(H)$ is $\mathsf{NP}$-complete if and only if $\mathrm{Cover}(H)$ is $\mathsf{NP}$-complete: in particular, Question 1 (Kratochvíl's question) holds affirmatively for all connected simple graphs on at most $5$ vertices.*

**Scope and Exclusions.** This proof resolves the exact open problem for full (locally bijective) planar graph covering $\mathrm{Planar-Cover}(W_4)$ for simple connected planar input graphs. It does not establish a general dichotomy for $\mathrm{Planar-Cover}(H)$ on graphs $H$ with $|V(H)| \ge 6$ (such as larger wheels $W_k$ with $k \ge 5$, prisms, or arbitrary $3$-connected planar graphs), nor does it address counting complexity ($\#\mathrm{Planar-Cover}(W_4)$) or regular planar covers.

**Attribution.** The $5$-vertex planar crossover skeleton underlying Lemma 4 (`3` vertices of type $2$-in-$4$ and `2` degree-$4$ synchronizer vertices) is inspired by the planar graph orientation crossover of MIT Hardness Group (Abel, Demaine, Diomidova, Li, and Zhou, *Planar Graph Orientation Frameworks, Applied to KPlumber and Polyomino Tiling*, `arXiv:2603.03488`, March 2026, Lemma 3.13(1) / Fig. 4(a)). All gadgets, embeddings, bipartite $C_4$-tunnel realizations, the $9$-vertex $A_9$ synchronizer atom, the Two-Matching Automatic Layer-2 Theorem, and the complete reduction from $\mathrm{2-in-4-SAT}$ are constructed and proved self-containedly below.

---

## 1. Exact Two-Layer Characterization and the Two-Matching Lemma

Let $G$ be a simple graph. Since $N_{W_4}(0)$ has size $4$ and $N_{W_4}(c)$ has size $3$ for each $c \in \{1, 2, 3, 4\}$, any covering $f : V(G) \to V(W_4)$ forces a unique bipartition-like vertex partition $V(G) = B \sqcup W$, where:
- $B := \{v \in V(G) : \deg_G(v) = 4\} = f^{-1}(0)$ (*black* vertices) must be an independent set in $G$, and
- $W := \{v \in V(G) : \deg_G(v) = 3\} = f^{-1}(\{1, 2, 3, 4\})$ (*white* vertices) must satisfy that every $w \in W$ has exactly one neighbor in $B$ and two neighbors in $W$.

Thus $G[W]$ is a vertex-disjoint union of simple cycles $C_1, \dots, C_r$ (*white cycles*). Along any white cycle $C = (w_0, w_1, \dots, w_{L-1})$, consecutive labels in $\{1, 2, 3, 4\}$ must be adjacent on the $4$-cycle $1\text{--}2\text{--}3\text{--}4\text{--}1$ and no vertex can have two equal neighbors, so $f(w_{j+1}) \equiv f(w_j) \pm 1 \pmod 4$ with constant step direction $+1$ or $-1$ around $C$. Consequently $4 \mid L$, and the valid restrictions of $f$ to $C$ are in bijection with the $8$ pairs $(f(w_0), \delta) \in \{1, 2, 3, 4\} \times \{+1, -1\}$, which satisfy:
$$f(w_j) \equiv f(w_0) + \delta j \pmod 4 \quad (0 \le j < L).$$
In particular, writing $\mathrm{par}(w) := f(w) \bmod 2 \in \{0, 1\}$ (where $1$ denotes odd labels $\{1, 3\}$ and $0$ denotes even labels $\{2, 4\}$):
1. Along every white cycle $C = (w_0, \dots, w_{L-1})$, $\mathrm{par}(w_j) = p_C \oplus (j \bmod 2)$ alternates strictly, where $p_C := \mathrm{par}(w_0) \in \{0, 1\}$.
2. Vertices at distance $2 \pmod 4$ along $C$ always receive distinct labels of the same parity ($\{1, 3\}$ or $\{2, 4\}$), while vertices at distance $0 \pmod 4$ always receive the exact same label.
3. At every black vertex $b \in B$, the multiset $\{f(w) : w \in N_G(b)\}$ equals $\{1, 2, 3, 4\}$ if and only if $b$ has exactly two neighbors with $\mathrm{par} = 1$ carrying distinct labels in $\{1, 3\}$ and two neighbors with $\mathrm{par} = 0$ carrying distinct labels in $\{2, 4\}$.

We call an assignment $p : W \to \{0, 1\}$ a **valid Layer-1 parity assignment** if $p(u) \neq p(v)$ for every white–white edge $uv \in E(G[W])$ and $\sum_{w \in N_G(b)} p(w) = 2$ for every black vertex $b \in B$.

### Lemma 1 (The $9$-Vertex Planar Synchronizer Atom $A_9$)

*Define the simple $9$-vertex graph $A_9$ consisting of a white $8$-cycle $v_0\text{--}v_1\text{--}v_2\text{--}v_3\text{--}v_4\text{--}v_5\text{--}v_6\text{--}v_7\text{--}v_0$ together with one internal black vertex $b_{\mathrm{in}}$ adjacent to $\{v_1, v_4, v_6, v_7\}$. Then:*
1. *$A_9$ embeds in the closed disk with its four remaining degree-$2$ white vertices $(v_0, v_2, v_3, v_5)$ (the **external ports**) on the outer boundary in clockwise order.*
2. *In every valid $W_4$-labeling of the white $8$-cycle, $f(N(b_{\mathrm{in}})) = \{1, 2, 3, 4\}$ holds automatically.*
3. *Under any valid Layer-1 parity assignment $p$, writing $p_A := p(v_0) \in \{0, 1\}$, the clockwise outer port parities are:*
   $$\bigl(p(v_0),\, p(v_2),\, p(v_3),\, p(v_5)\bigr) \;=\; (p_A,\, p_A,\, 1 - p_A,\, 1 - p_A).$$
4. *For any choice of distinct labels $\{f(v_0), f(v_2)\} = \{1, 3\}$ (resp. $\{2, 4\}$) and distinct labels $\{f(v_3), f(v_5)\} = \{2, 4\}$ (resp. $\{1, 3\}$), there is a unique valid $W_4$-labeling of $A_9$ extending them.*

**Proof.**
1. Draw the $8$-cycle $v_0\text{--}\cdots\text{--}v_7\text{--}v_0$ as a convex octagon in the plane and place $b_{\mathrm{in}}$ at its center with straight segments to $v_1, v_4, v_6, v_7$. The vertices $v_0, v_2, v_3, v_5$ remain incident to the unbounded face in clockwise order.
2. Since $\{1, 4, 6, 7\} \equiv \{1, 0, 2, 3\} \pmod 4$, for any $(f(v_0), \delta) \in \{1, 2, 3, 4\} \times \{+1, -1\}$ the values $f(v_j) \equiv f(v_0) + \delta j \pmod 4$ over $j \in \{1, 4, 6, 7\}$ hit all four residues $\{1, 2, 3, 4\}$ bijectively.
3. Since $p(v_j) = p_A \oplus (j \bmod 2)$, we get $(p(v_0), p(v_2), p(v_3), p(v_5)) = (p_A, p_A, 1 - p_A, 1 - p_A)$.
4. Given distinct $f(v_0), f(v_2)$ of parity $p_A$ and distinct $f(v_3), f(v_5)$ of parity $1 - p_A$, there is a unique step $\delta \in \{+1, -1\}$ such that $f(v_3) \equiv f(v_0) + 3\delta \equiv f(v_0) - \delta \pmod 4$ (because $f(v_3) \not\equiv f(v_0) \pmod 2$). Setting $f(v_4) := f(v_0)$, $f(v_6) := f(v_2)$, $f(v_1) := f(v_5)$, and $f(v_7) := f(v_3)$ satisfies $f(v_{j+1}) \equiv f(v_j) + \delta \pmod 4$ for all $0 \le j < 8$: checking $j = 0, \dots, 7$ gives $(c, c+\delta, c+2\delta, c+3\delta, c, c+\delta, c+2\delta, c+3\delta)$ with $c = f(v_0)$, $c + 2\delta = f(v_2)$, $c + 3\delta = f(v_3)$, and $c + \delta = f(v_5)$. By (2), $b_{\mathrm{in}}$ is automatically locally bijective. $\square$

### Lemma 2 (Two-Matching Automatic Layer-2 Theorem)

*Let $G$ be a simple graph with degree set $\{3, 4\}$ whose white subgraph $G[W]$ is a disjoint union of copies of $C_4$ and $A_9$-cycles (each $A_9$-cycle having its own internal black vertex $b_{\mathrm{in}}$ adjacent to $\{v_1, v_4, v_6, v_7\}$, and every other black vertex $b \in B_{\mathrm{ext}} := B \setminus B_{\mathrm{in}}$ having four neighbors among the external white ports $W_{\mathrm{ext}}$, where $W_{\mathrm{ext}}$ consists of all $4$ vertices of every $C_4$ and the $4$ vertices $\{v_0, v_2, v_3, v_5\}$ of every $A_9$). Then $G$ covers $W_4$ if and only if $G$ admits a valid Layer-1 parity assignment $p : W \to \{0, 1\}$.*

**Proof.**
($\Rightarrow$) If $f : V(G) \to V(W_4)$ is a covering, then $p(w) := f(w) \bmod 2$ is a valid Layer-1 parity assignment.

($\Leftarrow$) Let $p : W \to \{0, 1\}$ be any valid Layer-1 parity assignment. Set $f(b) := 0$ for all $b \in B$. Partition the external white ports into $W_{\mathrm{odd}} := \{w \in W_{\mathrm{ext}} : p(w) = 1\}$ and $W_{\mathrm{even}} := \{w \in W_{\mathrm{ext}} : p(w) = 0\}$.

Construct an auxiliary multigraph $\mathcal{B}_{\mathrm{odd}}$ on vertex set $W_{\mathrm{odd}}$ with edge set $M_1 \sqcup M_2$ defined as follows:
- For every white cycle $C$ ($C_4$ or $A_9$), $C$ has exactly two external ports in $W_{\mathrm{odd}}$ (either $\{v_0, v_2\}$ or $\{v_1, v_3\}$ on $C_4$; either $\{v_0, v_2\}$ or $\{v_3, v_5\}$ on $A_9$). Add one edge in $M_1$ joining these two vertices.
- For every external black vertex $b \in B_{\mathrm{ext}}$, by validity of $p$, $b$ has exactly two neighbors in $W_{\mathrm{odd}}$. Add one edge in $M_2$ joining these two vertices.

Since every vertex $w \in W_{\mathrm{ext}}$ belongs to a unique white cycle and has a unique external black neighbor in $B_{\mathrm{ext}}$, both $M_1$ and $M_2$ are perfect matchings on $W_{\mathrm{odd}}$. Every connected component of the union of two perfect matchings is an alternating cycle of even length (possibly a $2$-cycle when an $M_1$-edge and an $M_2$-edge coincide), hence $\mathcal{B}_{\mathrm{odd}}$ is bipartite and admits a proper $2$-coloring $f : W_{\mathrm{odd}} \to \{1, 3\}$.

By the exact same construction on $W_{\mathrm{even}}$, $\mathcal{B}_{\mathrm{even}}$ is the union of two perfect matchings and admits a proper $2$-coloring $f : W_{\mathrm{even}} \to \{2, 4\}$.

We verify local bijectivity at every vertex of $G$:
- On every $C_4 = (v_0, v_1, v_2, v_3)$, the $M_1$-edges force $\{f(v_0), f(v_2)\}$ and $\{f(v_1), f(v_3)\}$ to be $\{1, 3\}$ and $\{2, 4\}$ (in one order), so consecutive vertices along $C_4$ alternate parity and opposite vertices differ, yielding a valid $W_4$-labeling of $C_4$.
- On every $A_9$, the $M_1$-edges force $\{f(v_0), f(v_2)\}$ and $\{f(v_3), f(v_5)\}$ to be $\{1, 3\}$ and $\{2, 4\}$ (in one order); by Lemma 1(4), setting $f(v_4) := f(v_0)$, $f(v_6) := f(v_2)$, $f(v_1) := f(v_5)$, and $f(v_7) := f(v_3)$ yields a valid $W_4$-labeling on the entire $A_9$ including $b_{\mathrm{in}}$.
- At every external black vertex $b \in B_{\mathrm{ext}}$, the $M_2$-edges in $\mathcal{B}_{\mathrm{odd}}$ and $\mathcal{B}_{\mathrm{even}}$ force $b$'s two odd neighbors to receive $\{1, 3\}$ and its two even neighbors to receive $\{2, 4\}$, so $f(N_G(b)) = \{1, 2, 3, 4\}$.

Thus $f : V(G) \to V(W_4)$ is a valid covering of $W_4$. $\square$

---

## 2. Planar Gadgets: Variable Splitter Trees and the $40$-Vertex Crossover

By Lemma 2, every graph we construct will be assembled strictly from $C_4$-cycles, $A_9$-atoms, and external black vertices $b \in B_{\mathrm{ext}}$; it therefore suffices to verify simplicity, planarity, and Layer-1 parity behavior.

### Lemma 3 (Planar Balanced Variable Splitter Tree $V(x, k)$)

*For every even integer $k \ge 2$, there exists a simple planar graph $V(x, k)$ built from $k - 1$ copies of $A_9$ and $\frac{k}{2} - 1$ external black vertices (total $9(k-1) + \frac{k}{2} - 1$ vertices) that embeds in the upper half-plane with $2k$ open external white ports along its bottom boundary — $k$ designated **positive** ($+$) and $k$ designated **negative** ($-$) — such that under any valid Layer-1 parity assignment $p$, there is a unique bit $x \in \{0, 1\}$ with $p(w) = x$ on all $k$ positive ports and $p(w) = 1 - x$ on all $k$ negative ports, and both $x \in \{0, 1\}$ are achievable.*

**Proof.**
We proceed by induction on even $k \ge 2$, maintaining the stronger embedding invariant that the $2k$ open white ports lie along the bottom boundary $y = 1$ in a left-to-right sequence $\mathcal{C}$ (equivalently, counterclockwise along the outer boundary of the upper-half-plane disk) such that every remaining leaf $A_9$ has its two positive ports $(p_0, p_1)$ appearing consecutively in $\mathcal{C}$.

- **Base case ($k = 2$).** Take a single copy of $A_9$ embedded (after reflection in the plane) so that its four outer ports $(v_0, v_2, v_3, v_5)$ appear in counterclockwise order along its outer boundary, labeled with signs $(+, +, -, -)$ along $y = 1$. By Lemma 1(3), setting $x := p(v_0)$ gives $(p(v_0), p(v_2), p(v_3), p(v_5)) = (x, x, 1-x, 1-x)$, both values $x \in \{0, 1\}$ are realized, and $(v_0, v_2)$ is a consecutive $(+, +)$ pair in $\mathcal{C}$.

- **Inductive step ($k \to k + 2$).** Select a consecutive $(+, +)$ pair $(u_0, u_1)$ in $\mathcal{C}$ belonging to a single $A_9$ atom (so $u_0 \neq u_1$ and $p(u_0) = p(u_1) = x$). Create two fresh reflected copies of $A_9$, denoted $A_L$ with counterclockwise ports $(a_{L,0}^+, a_{L,1}^+, a_{L,0}^-, a_{L,1}^-)$ and $A_R$ with counterclockwise ports $(a_{R,0}^+, a_{R,1}^+, a_{R,0}^-, a_{R,1}^-)$, and one fresh external black vertex $b_s$ adjacent to the four distinct white vertices $\{u_0, u_1, a_{L,0}^-, a_{R,0}^-\}$.
  - *Simplicity:* The four neighbors of $b_s$ are pairwise distinct ($u_0 \neq u_1$ are vertices $v_0, v_2$ of the parent $A_9$, while $a_{L,0}^-$ and $a_{R,0}^-$ belong to the two new disjoint $A_9$ copies).
  - *Planarity and contour order:* Place $b_s$ immediately below the adjacent bottom-boundary pair $(u_0, u_1)$, and place the disks $A_L, A_R$ below $b_s$ side by side, attaching $b_s$ in counterclockwise cyclic order $(u_0, a_{L,0}^-, a_{R,0}^-, u_1)$. Walking left to right along the bottom boundary past $b_s$ (counterclockwise around $A_L$ starting from $a_{L,0}^-$ and then counterclockwise around $A_R$ starting from $a_{R,0}^-$) replaces the contiguous slice $[u_0, u_1]$ in $\mathcal{C}$ with the six-port slice
    $$\bigl[(a_{L,1}^-, -),\, (a_{L,0}^+, +),\, (a_{L,1}^+, +),\, (a_{R,1}^-, -),\, (a_{R,0}^+, +),\, (a_{R,1}^+, +)\bigr].$$
    The graph remains embedded in the upper half-plane, the positive/negative port counts each increase by $+2$ (consuming $2$ positive and $2$ negative ports while adding $4$ positive and $4$ negative ports), and both new pairs $(a_{L,0}^+, a_{L,1}^+)$ and $(a_{R,0}^+, a_{R,1}^+)$ are consecutive in $\mathcal{C}$.
  - *Parity lock:* Let $x_L := p(a_{L,0}^+)$ and $x_R := p(a_{R,0}^+)$. At $b_s$, the Layer-1 balance condition reads
    $$p(u_0) + p(u_1) + p(a_{L,0}^-) + p(a_{R,0}^-) = 2 \iff 2x + (1 - x_L) + (1 - x_R) = 2 \iff 2x = x_L + x_R.$$
    Since $x, x_L, x_R \in \{0, 1\}$, this holds if and only if $x_L = x_R = x$. Thus all $k + 2$ positive ports carry $x$ and all $k + 2$ negative ports carry $1 - x$. $\square$

### Lemma 4 (The $40$-Vertex Simple Planar Crossover Gadget $X$)

*There exists a simple planar graph $X$ on $40$ vertices ($32$ white vertices forming two $A_9$-cycles and four $C_4$-cycles, and $8$ black vertices: $2$ internal to $A_9$ and $6$ external) and $62$ edges, embedded in a closed disk with four designated outer-face boundary ports in clockwise order:*
$$\bigl(\mathrm{NW} \text{ [black, deg } 3\text{]},\; \mathrm{NE} \text{ [black, deg } 3\text{]},\; \mathrm{SE} \text{ [white, deg } 2\text{]},\; \mathrm{SW} \text{ [white, deg } 2\text{]}\bigr),$$
*where $\mathrm{NW}$ and $\mathrm{NE}$ each accept one incident external white port ($w_{\mathrm{NW}}, w_{\mathrm{NE}}$) and $\mathrm{SE}$ and $\mathrm{SW}$ each connect to one external black vertex, such that for every quadruple of boundary parities $(a, b, a', b') := (p(w_{\mathrm{NW}}), p(w_{\mathrm{NE}}), p(\mathrm{SE}), p(\mathrm{SW})) \in \{0, 1\}^4$:*
1. *(Soundness & Completeness)* $X$ admits a valid Layer-1 parity assignment extending $(a, b, a', b')$ **if and only if** $a' = a$ and $b' = b$.
2. *(Unique Internal Parity)* For each $(a, b) \in \{0, 1\}^2$, the Layer-1 parities of all $6$ white cycles in $X$ are uniquely determined by $(a, b)$ in closed form.

**Construction of $X$.**
Instantiate the following $40$ vertices ($32$ white, $8$ black):
- Two $A_9$ atoms:
  - $T$ (top synchronizer, $9$ vertices) with clockwise outer white ports $(t_N, t_R, t_M, t_L)$ of parities $(t, t, 1-t, 1-t)$;
  - $B$ (bottom synchronizer, $9$ vertices) with clockwise outer white ports $(b_L, b_M, b_R, b_S)$ of parities $(s, s, 1-s, 1-s)$.
- Four white $4$-cycles ($16$ white vertices):
  - $u = (u_0, u_1, u_2, u_3)$, $w = (w_0, w_1, w_2, w_3)$, $u' = (u'_0, u'_1, u'_2, u'_3)$, and $q = (q_0, q_1, q_2, q_3)$.
- Six external black vertices: $L, M, R, b_1, b_2, b_N$.

Add the following external black–white incidences (in addition to the $12$ edges inside each of $T$ and $B$ [$24$ edges] and the $4$ cycle edges of each of $u, w, u', q$ [$16$ edges]; the six external black vertices contribute $4 + 4 + 3 + 4 + 4 + 3 = 22$ internal edges, giving $24 + 16 + 22 = 62$ edges in $X$):
$$\begin{aligned}
N_X(L) &= \{t_L,\, b_L,\, u_0,\, q_0\}, & N_X(M) &= \{b_M,\, u_1,\, w_1,\, u'_0\}, & N_X(R) &= \{t_R,\, b_R,\, u'_1\} \cup \{w_{\mathrm{NE}}\}, \\
N_X(b_1) &= \{t_M,\, u_2,\, u_3,\, w_0\}, & N_X(b_2) &= \{w_2,\, w_3,\, u'_2,\, u'_3\}, & N_X(b_N) &= \{t_N,\, q_2,\, q_3\} \cup \{w_{\mathrm{NW}}\}.
\end{aligned}$$
Set the four outer ports to be $\mathrm{NW} := b_N$ (black, internal degree $3$), $\mathrm{NE} := R$ (black, internal degree $3$), $\mathrm{SE} := b_S$ (white, internal degree $2$), and $\mathrm{SW} := q_1$ (white, internal degree $2$).

**Proof.**
*Simplicity and degrees.* Every black vertex in $\{L, M, R, b_1, b_2, b_N\}$ is adjacent to pairwise distinct white vertices (at most two from any single $C_4$ and at most one from $T$ or $B$). Every white vertex other than $b_S$ and $q_1$ appears in exactly one black neighborhood above (or in $b_{\mathrm{in}}$ of $T, B$), so internal degrees are $3$ on all non-port white vertices, $2$ on $\mathrm{SE}, \mathrm{SW}$, $4$ on all internal black vertices ($L, M, b_1, b_2$ and $b_{\mathrm{in}}(T), b_{\mathrm{in}}(B)$), and $3$ on $\mathrm{NW}, \mathrm{NE}$.

*Planarity with outer-face port order $(\mathrm{NW}, \mathrm{NE}, \mathrm{SE}, \mathrm{SW})$.* Start with the straight-line planar embedding of the $5$-vertex skeleton $T = (0, 1)$, $B = (0, -1)$, $L = (-1, 0)$, $M = (0, 0)$, $R = (1, 0)$ with straight segments $T\text{--}L$, $T\text{--}M$, $T\text{--}R$, $B\text{--}L$, $B\text{--}M$, $B\text{--}R$, $L\text{--}M$, and $M\text{--}R$. Its interior is partitioned into four triangular faces: upper-left $(T, L, M)$, upper-right $(T, M, R)$, lower-left $(B, L, M)$, and lower-right $(B, M, R)$. Its outer boundary contains $T$ (north), $R$ (east), $B$ (south), and $L$ (west) in clockwise order.
1. Replace $T$ and $B$ by small $A_9$ disks oriented so that the clockwise port order around $T$ is $(t_N \text{ [outer north]},\; t_R \text{ [to } R],\; t_M \text{ [to } M],\; t_L \text{ [to } L])$ and around $B$ is $(b_L \text{ [to } L],\; b_M \text{ [to } M],\; b_R \text{ [to } R],\; b_S \text{ [outer south]})$.
2. Replace edge $L\text{--}M$ by the path $L\text{--}u_0\text{--}u_1\text{--}M$ and draw $u_2\text{--}u_3$ inside face $(T, L, M)$, forming the $4$-cycle $u$.
3. Replace edge $M\text{--}R$ by the path $M\text{--}u'_0\text{--}u'_1\text{--}R$ and draw $u'_2\text{--}u'_3$ inside face $(T, M, R)$, forming the $4$-cycle $u'$.
4. Replace edge $t_M\text{--}M$ by the **$C_4$-tunnel**: place $b_1$ on segment $t_M\text{--}M$ slightly shifted into face $(T, L, M)$ with edges to $t_M, u_2, u_3, w_0$; draw the $4$-cycle $w = (w_0, w_1, w_2, w_3)$ with $w_1$ joined downward to $M$ and the arc $w_2\text{--}w_3$ bulging into face $(T, M, R)$; place $b_2$ inside face $(T, M, R)$ joined to $w_2, w_3, u'_2, u'_3$. Since $u_2, u_3$ face $b_1$ inside $(T, L, M)$ and $w_2, w_3$ face $u'_2, u'_3$ inside $(T, M, R)$, zero edges cross.
5. In the unbounded face, $L$ (west) and $t_N$ (north) are consecutive along the outer boundary. Embed the $4$-cycle $q = (q_0, q_1, q_2, q_3)$ as a square in the NW outer sector with bottom-right corner $q_0$ joined to $L$, bottom-left corner $q_1$ exposed outward to the SW (between $B$ and $b_N$), and top edge $q_2\text{--}q_3$ facing $t_N$; place $b_N$ above $q_2\text{--}q_3$ and left of $t_N$, joined to $t_N, q_2, q_3$ and exposed outward to the NW.

Reading clockwise around the unbounded face yields $(\mathrm{NW} = b_N,\; \mathrm{NE} = R,\; \mathrm{SE} = b_S,\; \mathrm{SW} = q_1)$ with zero crossings.

*Exact Layer-1 algebra.* Let $a := p(w_{\mathrm{NW}})$, $b := p(w_{\mathrm{NE}})$, $a' := p(b_S)$, $b' := p(q_1)$, and let $t := p(t_N)$, $s := p(b_L)$, $x := p(u_0)$, $y := p(u'_0)$, all in $\{0, 1\}$. By Lemma 1(3) and alternation along $C_4$'s:
- $p(t_N) = p(t_R) = t$, $p(t_M) = p(t_L) = 1 - t$;
- $p(b_L) = p(b_M) = s$, $p(b_R) = p(b_S) = 1 - s$, so $a' = 1 - s$;
- $p(u_1) = 1 - x$, $p(u'_1) = 1 - y$, $p(q_0) = 1 - b'$;
- Every adjacent pair on a $C_4$ sums to $1$: $p(q_2) + p(q_3) = 1$, $p(u_2) + p(u_3) = 1$, $p(w_2) + p(w_3) = 1$, and $p(u'_2) + p(u'_3) = 1$.

Now evaluate the `sum = 2` constraint at all six external black vertices:
1. At $b_2$: $(p(w_2) + p(w_3)) + (p(u'_2) + p(u'_3)) = 1 + 1 = 2$ holds automatically.
2. At $b_N$: $a + t + (p(q_2) + p(q_3)) = 2 \iff a + t = 1 \iff t = 1 - a$.
3. At $b_1$: $(1 - t) + (p(u_2) + p(u_3)) + p(w_0) = 2 \iff p(w_0) = t \iff p(w_1) = 1 - t = a$.
4. Substituting $1 - t = a$, $t = 1 - a$, $p(w_1) = a$ into the equations at $L$, $M$, and $R$:
   $$\begin{aligned}
   \text{at } L:\quad & a + s + x + (1 - b') = 2 &&\iff a + s + x = 1 + b', \\
   \text{at } M:\quad & a + s + (1 - x) + y = 2 &&\iff a + s + y = 1 + x, \\
   \text{at } R:\quad & (1 - a) + (1 - s) + (1 - y) + b = 2 &&\iff a + s + y = 1 + b.
   \end{aligned}$$
Comparing the equations at $M$ and $R$ immediately forces $x = b$. Substituting $x = b$ into the equation at $L$ yields $a + s + b = 1 + b'$, while the equation at $R$ reads $a + s + y = 1 + b$.
- If $b = 0$: then $a + s = 1 + b' \ge 1$ (from $L$) and $a + s = 1 - y \le 1$ (from $R$), forcing $a + s = 1$, $b' = 0$, and $y = 0$.
- If $b = 1$: then $a + s = b' \le 1$ (from $L$) and $a + s = 2 - y \ge 1$ (from $R$), forcing $a + s = 1$, $b' = 1$, and $y = 1$.

In both cases, the system has a solution if and only if $b' = b$ and $a + s = 1$ (equivalently $a' = 1 - s = a$), and when $a' = a, b' = b$, the unique internal Layer-1 assignment is
$$(t,\, s,\, x,\, y,\, p(w_0),\, p(q_0)) \;=\; (1 - a,\, 1 - a,\, b,\, b,\, 1 - a,\, 1 - b).$$
This satisfies every black vertex in $X$. $\square$

---

## 3. Complete Polynomial-Time Reduction and Proof of Theorem 1

**Source problem.** We reduce from $\mathrm{2-in-4-SAT}$: given a Boolean formula $\Phi = (V_{\Phi}, \mathcal{C}_{\Phi})$ where each clause $C = (\ell_{C,1}, \ell_{C,2}, \ell_{C,3}, \ell_{C,4}) \in \mathcal{C}_{\Phi}$ consists of four signed literals over $V_{\Phi} = \{x_1, \dots, x_n\}$ (allowing repeated variables), decide whether there exists an assignment $\alpha : V_{\Phi} \to \{0, 1\}$ such that every clause $C \in \mathcal{C}_{\Phi}$ has exactly two true literals ($\sum_{r=1}^4 \alpha(\ell_{C,r}) = 2$). $\mathrm{2-in-4-SAT}$ is $\mathsf{NP}$-complete (even for monotone clauses, by Schaefer's Dichotomy Theorem, *STOC 1978*, Theorem 2.1, since $2$-in-$4$ is neither $0$-valid, $1$-valid, Horn, dual-Horn, bijunctive, nor affine; also Kára–Kratochvíl–Wood 2007).

### Construction of $G(\Phi)$

Given a $\mathrm{2-in-4-SAT}$ instance $\Phi = (V_{\Phi}, \mathcal{C}_{\Phi})$ with $n = |V_{\Phi}| \ge 1$ and $m = |\mathcal{C}_{\Phi}| \ge 1$ (discarding any unused variables; if $m = 0$, output the single $5$-vertex wheel $W_4$, which trivially covers $W_4$):

1. **Connectivity tautology bridges (optional for connectedness).** Let $H_{\Phi}$ be the variable–clause incidence graph of $\Phi$. If $H_{\Phi}$ has $c > 1$ connected components with representative variables $r_1, \dots, r_c$, append the $c - 1$ tautology clauses $(r_j, \neg r_j, r_{j+1}, \neg r_{j+1})$ for $1 \le j < c$. Each tautology clause evaluates identically to $1 + 1 = 2$ for every $\alpha \in \{0, 1\}^{V_{\Phi}}$, leaving satisfiability unchanged while making the incidence graph connected. Denote the resulting clause multiset by $\mathcal{C}_0$ ($m_0 := |\mathcal{C}_0| \le m + n$).
2. **Balanced even replication.** Form the clause list $\mathcal{C}'$ of size $4 m_0$ containing two identical copies of $C$ and two identical copies of $\neg C := (\neg \ell_{C,1}, \neg \ell_{C,2}, \neg \ell_{C,3}, \neg \ell_{C,4})$ for every $C \in \mathcal{C}_0$. Because a $2$-in-$4$ clause is self-complementary ($\sum_{r=1}^4 \alpha(\ell_r) = 2 \iff \sum_{r=1}^4 (1 - \alpha(\ell_r)) = 2$), $\mathcal{C}'$ has the exact same set of satisfying assignments as $\Phi$. Moreover, every variable $x_i \in V_{\Phi}$ appears in $\mathcal{C}'$ an equal number $k_i = 2 \cdot \mathrm{occ}_{\mathcal{C}_0}(x_i)$ of times positively and $k_i$ times negatively, where $k_i \ge 2$ is **even**.
3. **Top row (variable gadgets) and bottom row (clause vertices).** Let $M := \sum_{i=1}^n 2 k_i = 16 m_0$.
   - Along the horizontal line $y = 1$, place the $n$ disjoint planar variable splitter trees $V(x_1, k_1), \dots, V(x_n, k_n)$ from Lemma 3 side by side from left to right. Concatenate their bottom boundary contours into an ordered sequence of $M$ open white ports $(w_1^{(0)}, \dots, w_M^{(0)})$ from left to right.
   - Along the horizontal line $y = 0$, place $4 m_0$ isolated external black vertices $b_{C_1}, \dots, b_{C_{4m_0}}$ from left to right, assigning to each $b_{C_j}$ the four consecutive bottom slots $4(j - 1) + 1, \dots, 4(j - 1) + 4$.
   - Choose a bijection $\pi : \{1, \dots, M\} \to \{1, \dots, M\}$ matching the $k_i$ positive ports of $V(x_i, k_i)$ to the $k_i$ bottom slots of positive occurrences of $x_i$ in $\mathcal{C}'$, and matching its $k_i$ negative ports to the $k_i$ bottom slots of negative occurrences of $\neg x_i$ in $\mathcal{C}'$.
4. **Monotone permutation network of $40$-vertex crossovers.** Decompose the permutation $\pi$ into $K \le \binom{M}{2}$ adjacent transpositions using bubble sort (for each inversion at adjacent wire indices $(i, i+1)$ in turn, swap the two strands). Place the $K$ swaps on $K$ strictly decreasing horizontal levels $1 > y_1 > y_2 > \dots > y_K > 0$:
   - Maintain a current array of $M$ open white ports $(w_1, \dots, w_M)$ ordered left to right.
   - At level $t \in \{1, \dots, K\}$ swapping adjacent strands $i$ and $i + 1$, instantiate a fresh copy $X_t$ of the $40$-vertex planar crossover gadget (Lemma 4), add the two edges $w_i \mathrm{NW}(X_t)$ and $w_{i+1} \mathrm{NE}(X_t)$, and update $(w_i, w_{i+1}) \leftarrow (\mathrm{SW}(X_t), \mathrm{SE}(X_t))$.
   - After all $K$ levels, strand $s$ carries the literal assigned to bottom slot $s$; add the edge $w_s b_{C_{\lceil s / 4 \rceil}}$ for each $s = 1, \dots, M$.

Let $G(\Phi)$ denote the resulting graph.

### Proof of Theorem 1

**Membership in $\mathsf{NP}$.** Given $f : V(G) \to \{0, 1, 2, 3, 4\}$, verifying that $f$ is a local bijection at every vertex takes $O(|V(G)| + |E(G)|)$ time.

**Polynomial size.** We have $M = 16 m_0 = O(n + m)$, $K \le \binom{M}{2} = O((n + m)^2)$, variable gadgets use $\sum_{i=1}^n (9(k_i - 1) + \frac{k_i}{2} - 1) = O(M)$ vertices, crossovers use $40 K = O((n + m)^2)$ vertices, and clauses use $4 m_0$ vertices. Hence $|V(G(\Phi))| = O((n + m)^2)$ and $G(\Phi)$ is constructed in polynomial time.

**Simplicity, degree structure, planarity, and connectedness.**
- *Simplicity and degrees:* Every wire segment connects a distinct white port above ($w_i$, which has internal degree $2$ on a $C_4$ or $A_9$) to a distinct open black slot below ($\mathrm{NW}(X_t)$, $\mathrm{NE}(X_t)$, or one of the four slots of $b_{C_j}$). Since the $4$ ports connected to any clause black vertex $b_{C_j}$ are the endpoints of $4$ distinct strands (distinct vertices $w_s$ after all crossovers, or distinct white ports of variable gadgets when no crossover occurs on those strands), no parallel edges or self-loops ever arise. Every white vertex has degree $3$ and lies on a $C_4$ or $A_9$-cycle; every black vertex has degree $4$ and is adjacent only to white vertices.
- *Planarity:* By Lemmas 3 and 4, each variable splitter tree embeds in the upper half-plane $y \ge 1$ with its ports in exact left-to-right order along $y = 1$; each crossover $X_t$ embeds in a small box at level $y_t$ between strands $i$ and $i + 1$ with clockwise outer ports $(\mathrm{NW}, \mathrm{NE}, \mathrm{SE}, \mathrm{SW})$ matching the two incoming strands from above and the two outgoing strands below without crossing; and the bottom clause vertices lie on $y = 0$, each joined to its $4$ consecutive incoming strands. Hence $G(\Phi)$ is planar.
- *Connectedness:* Each $A_9$, $C_4$, variable splitter tree $V(x_i, k_i)$, and crossover $X_t$ is connected (for $X_t$, $L, M, R$ connect to $T$ and $B$, $u, u', w, b_1, b_2$ connect to $L, M, R, T$, and $q, b_N$ connect to $L, T$). Every clause $C \in \mathcal{C}'$ is connected via wire strands to the variable gadgets of all variables appearing in $C$. Since $H_{\mathcal{C}_0}$ is connected (Step 1) and every variable connects to both its positive and negative clauses in $\mathcal{C}'$, the entire graph $G(\Phi)$ is connected.

**Completeness ($\Phi$ satisfiable $\implies$ $G(\Phi)$ covers $W_4$).**
Let $\alpha : V_{\Phi} \to \{0, 1\}$ satisfy $\Phi$, and hence also $\mathcal{C}'$.
- For each variable $x_i$, set the parity of every $A_9$ in $V(x_i, k_i)$ to $\alpha(x_i)$; by Lemma 3, every internal black vertex $b_s$ of $V(x_i, k_i)$ sees sum $2$, every positive port has parity $\alpha(x_i)$, and every negative port has parity $1 - \alpha(x_i)$.
- Proceeding inductively down levels $t = 1, \dots, K$, let $(a, b)$ be the parities of the two strands entering $\mathrm{NW}(X_t)$ and $\mathrm{NE}(X_t)$. By Lemma 4(2), assigning the closed-form internal parities $(t, s, x, y, p(w_0), p(q_0)) = (1 - a, 1 - a, b, b, 1 - a, 1 - b)$ satisfies every black vertex in $X_t$ and sets $p(\mathrm{SE}(X_t)) = a$ and $p(\mathrm{SW}(X_t)) = b$, transporting each strand's literal value unchanged down to its target clause slot.
- At each clause black vertex $b_{C_j}$ ($C_j \in \mathcal{C}'$), its four incoming white neighbors carry the four literal values of $C_j$ under $\alpha$, whose sum is $2$.

Thus $G(\Phi)$ admits a valid Layer-1 parity assignment $p : W \to \{0, 1\}$. Since every white cycle of $G(\Phi)$ is a $C_4$ or an $A_9$-atom, Lemma 2 (Two-Matching Automatic Layer-2 Theorem) guarantees that $p$ extends to a valid graph covering $f : V(G(\Phi)) \to V(W_4)$.

**Soundness ($G(\Phi)$ covers $W_4$ $\implies$ $\Phi$ satisfiable).**
Let $f : V(G(\Phi)) \to V(W_4)$ be a covering, and let $p(w) := f(w) \bmod 2$ be the induced valid Layer-1 parity assignment.
- By Lemma 3, for each variable $x_i$ there exists a well-defined bit $\alpha(x_i) \in \{0, 1\}$ such that every positive port of $V(x_i, k_i)$ has parity $\alpha(x_i)$ and every negative port has parity $1 - \alpha(x_i)$.
- By Lemma 4(1), at every crossover $X_t$ ($1 \le t \le K$), $p(\mathrm{SE}(X_t)) = p(w_{\mathrm{NW}})$ and $p(\mathrm{SW}(X_t)) = p(w_{\mathrm{NE}})$; by induction on $t$, every strand delivers the exact parity $\alpha(\ell)$ of its originating literal $\ell$ to its destination clause slot.
- For every clause $C \in \mathcal{C}_{\Phi}$, its positive copy $C \in \mathcal{C}'$ has black vertex $b_C$ satisfying $\sum_{r=1}^4 \alpha(\ell_{C,r}) = \sum_{w \in N(b_C)} p(w) = 2$.

Therefore $\alpha$ satisfies $\Phi$. This completes the proof of Theorem 1. $\square$

### Proof of Corollary 2

Bílka, Jirásek, Klavík, Tancer, and Volec (*WG 2011*, `arXiv:1108.0064v1`, Section 5) proved that Question 1 holds affirmatively for every connected simple graph $H$ on at most $5$ vertices other than $W_4$ (note that every graph on at most $5$ vertices is a subgraph of $K_5$, which embeds in the projective plane and therefore admits a planar cover). Since $\mathrm{Cover}(W_4)$ is $\mathsf{NP}$-complete (Kratochvíl–Proskurowski–Telle 1998) and Theorem 1 establishes that $\mathrm{Planar-Cover}(W_4)$ is $\mathsf{NP}$-complete, $\mathrm{Planar-Cover}(H)$ is $\mathsf{NP}$-complete if and only if $\mathrm{Cover}(H)$ is $\mathsf{NP}$-complete for every connected simple graph $H$ on at most $5$ vertices that admits a planar cover. $\square$
