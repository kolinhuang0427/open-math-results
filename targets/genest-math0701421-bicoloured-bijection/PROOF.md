# Disproof of Genest's Bijection Conjecture (`arXiv:math/0701421v1`, `words.tex` L1103–1106)

## Statement

From François Genest, *Eulerian graphs and local complementation* (`arXiv:math/0701421v1 [math.CO]`, 15 Jan 2007; Ph.D. thesis, Université de Montréal, 2002), `words.tex` Section `Complementation and symmetry`, L1103–1106:

> Given a bicoloured graph $G$ without isolated vertices or twins, $[G]$ is in bijection with the complementation sets of $G$.

**Verdict: FALSE (unconditionally).** We construct an infinite family of connected, regular, bipartite, naturally bicoloured, twin-free graphs $G_k = K_{2k,2k} - M$ ($k \ge 2$, order $n = 4k$) satisfying $G_k^{-1} = G_k$, so that $\emptyset$ and $V(G_k)$ are distinct complementation sets mapping to the same bicoloured graph $G_k$.

---

## Theorem (Infinite Counterexample Family)

Let $k \ge 2$ be an integer, and let $m = 2k \ge 4$. Define the crown graph $G_k = K_{m,m} - M$ on vertex set $V_k = X \sqcup Y$, where $X = \{x_0, \dots, x_{m-1}\}$ and $Y = \{y_0, \dots, y_{m-1}\}$, with edge set
$$E(G_k) = \big\{\{x_i, y_j\} : 0 \le i, j \le m-1,\; i \ne j\big\}.$$
Endow $G_k$ with its **natural bicolouring**: every vertex has degree $m - 1 = 2k - 1$, which is odd, so every vertex of $G_k$ is coloured **black**.

Then:
1. $G_k$ is connected, has no isolated vertices, and has no twins (neither $N(u) = N(v)$ nor $\overline{N(u)} = \overline{N(v)}$ for any distinct $u, v \in V_k$).
2. The word
   $$s_k = [x_0 y_1][x_1 y_0][x_2 y_3][x_3 y_2] \cdots [x_{2k-2} y_{2k-1}][x_{2k-1} y_{2k-2}]$$
   (where $[uv] = uvu$) is a **reduced parity word** in $W^\circ(G_k)$ with $V(s_k) = V_k$.
3. $G_k s_k = G_k$ (exact equality of both edge sets and bicolourings).
4. Consequently, $\emptyset$ and $V_k$ are two distinct complementation sets of $G_k$ with $G_k \emptyset = G_k = G_k V_k$. Hence the canonical map $S \mapsto G_k S$ from complementation sets of $G_k$ to $[G_k]$ is not injective, and $|[G_k]|$ is strictly smaller than the number of complementation sets of $G_k$ (under both labelled and unlabelled interpretations of $[G_k]$).

### Proof

**(1) No isolated vertices, connected, no twins.**
Every vertex has degree $m - 1 = 2k - 1 \ge 3$, so there are no isolated vertices. For connectedness: any $x_i, x_{i'}$ ($i \ne i'$) share a common neighbour $y_j$ with $j \notin \{i, i'\}$ (possible since $m \ge 4$); symmetrically any $y_j, y_{j'}$ share a common neighbour $x_i$ with $i \notin \{j, j'\}$; and every $x_i$ is adjacent to $y_j$ for any $j \ne i$.

For twins, let $u, v \in V_k$ be distinct:
- If $u = x_i, v = x_j$ ($i \ne j$), then $y_j \in N(x_i) \setminus N(x_j)$ and $x_i \in \overline{N(x_i)} \setminus \overline{N(x_j)}$.
- If $u = y_i, v = y_j$ ($i \ne j$), then $x_j \in N(y_i) \setminus N(y_j)$ and $y_i \in \overline{N(y_i)} \setminus \overline{N(y_j)}$.
- If $u = x_i, v = y_j$, then $N(x_i) \subseteq Y$ and $N(y_j) \subseteq X$ are nonempty disjoint sets, so $N(x_i) \ne N(y_j)$. Moreover, $\overline{N(x_i)} \cap X = \{x_i\}$ has size $1$, whereas $\overline{N(y_j)} \cap X = X \setminus \{x_j\}$ has size $m - 1 \ge 3$, so $\overline{N(x_i)} \ne \overline{N(y_j)}$.

Thus $G_k$ has no twins (under both open-neighbourhood and closed-neighbourhood definitions; note that $V \setminus N(u) = V \setminus N(v) \iff N(u) = N(v)$ and $V \setminus \overline{N(u)} = V \setminus \overline{N(v)} \iff \overline{N(u)} = \overline{N(v)}$).

**(2)–(3) Exact induction for $G_k s_k = G_k$.**
Since every vertex of $G_k$ is black, local complementation at any vertex leaves the bicolouring unchanged (every vertex remains black at every step). For each $t \in \{0, 1, \dots, k\}$, partition $\{0, \dots, m-1\} = A_t \sqcup B_t$ with $A_t = \{0, \dots, 2t-1\}$ and $B_t = \{2t, \dots, m-1\}$, and define the all-black graph $H_t$ on $V_k = X \sqcup Y$ with edge set:
- $\{x_i, y_j\}$ for all $i, j \in A_t$ with $i \ne j$;
- $\{x_i, y_j\}$ for all $i, j \in B_t$ with $i \ne j$;
- $\{x_i, x_j\}$ for all $i \in A_t$ and $j \in B_t$;
- $\{y_i, y_j\}$ for all $i \in A_t$ and $j \in B_t$;
and no other edges. (So $H_t$ has $K_{|A_t|,|A_t|}-M$ on $A_t$, $K_{|B_t|,|B_t|}-M$ on $B_t$, complete bipartite graphs $X_{A_t} \times X_{B_t}$ and $Y_{A_t} \times Y_{B_t}$, and no edges between $X_{A_t}$ and $Y_{B_t}$ or between $Y_{A_t}$ and $X_{B_t}$, where $X_I = \{x_i : i \in I\}$ and $Y_I = \{y_i : i \in I\}$.)

Observe that $H_0 = G_k$ (since $A_0 = \emptyset$) and $H_k = G_k$ (since $B_k = \emptyset$). We show by induction on $t$ that for every $0 \le t \le k - 1$, letting $a = 2t$, $b = 2t + 1 \in B_t$, $A = A_t$, and $C = B_{t+1} = B_t \setminus \{a, b\}$:
- $\{x_a, y_b\} \in E(H_t)$,
- $\{x_b, y_a\} \in E(H_t[x_a y_b])$, and
- $H_t[x_a y_b][x_b y_a] = H_{t+1}$.

Recall Lemma `\ref{lemme_arete}` (`words.tex` L176–183): for any edge $\{u, v\} \in E(G)$,
$$G[uv] = Guvu = G \triangle K_{\{u,v\},\, V_u \cup V_v} \triangle K_{V_u, V_v} \triangle K_{V_u, V_{uv}} \triangle K_{V_v, V_{uv}},$$
where $V_u = N_G(u) \setminus \overline{N_G(v)}$, $V_v = N_G(v) \setminus \overline{N_G(u)}$, and $V_{uv} = N_G(u) \cap N_G(v)$.

*First pivot $[x_a y_b]$ on $H_t$:*
Since $a, b \in B_t$ are distinct, $\{x_a, y_b\} \in E(H_t)$. Their open neighbourhoods in $H_t$ are
$$N_{H_t}(x_a) = X_A \cup Y_C \cup \{y_b\}, \qquad N_{H_t}(y_b) = Y_A \cup X_C \cup \{x_a\}.$$
Since $A, C, \{a, b\}$ are pairwise disjoint and $X \cap Y = \emptyset$, we have $V_{x_a y_b} = \emptyset$, $V_{x_a} = X_A \cup Y_C$, and $V_{y_b} = Y_A \cup X_C$. Therefore $H'_t := H_t[x_a y_b]$ is obtained from $H_t$ by taking the symmetric difference with
$$K_{\{x_a, y_b\},\, X_A \cup Y_C \cup Y_A \cup X_C} \;\triangle\; K_{X_A \cup Y_C,\, Y_A \cup X_C}.$$
Explicitly, in $H'_t$:
- $x_a$ is adjacent to $Y_A \cup X_C \cup \{y_b\}$, and $y_b$ is adjacent to $X_A \cup Y_C \cup \{x_a\}$;
- on $(X_A \cup Y_A \cup X_C \cup Y_C)$, the edge set is toggled by $K_{X_A, Y_A} \triangle K_{X_C, Y_C} \triangle K_{X_A, X_C} \triangle K_{Y_A, Y_C}$;
- all adjacencies incident to $\{x_b, y_a\}$ are completely unchanged (since $\{x_b, y_a\}$ is disjoint from $\{x_a, y_b\} \cup V_{x_a} \cup V_{y_b}$).

*Second pivot $[x_b y_a]$ on $H'_t$:*
Since $\{x_b, y_a\}$ and all its incident edges are unchanged from $H_t$ to $H'_t$, we have $\{x_b, y_a\} \in E(H'_t)$, and
$$N_{H'_t}(x_b) = X_A \cup Y_C \cup \{y_a\}, \qquad N_{H'_t}(y_a) = Y_A \cup X_C \cup \{x_b\}.$$
Again $V_{x_b y_a} = \emptyset$, $V_{x_b} = X_A \cup Y_C$, and $V_{y_a} = Y_A \cup X_C$. Hence $H'_t[x_b y_a]$ is obtained from $H'_t$ by taking the symmetric difference with
$$K_{\{x_b, y_a\},\, X_A \cup Y_C \cup Y_A \cup X_C} \;\triangle\; K_{X_A \cup Y_C,\, Y_A \cup X_C}.$$
Let us check every pair of vertices in $H'_t[x_b y_a]$:
- On $X_A \cup Y_A \cup X_C \cup Y_C$: the toggle $K_{X_A \cup Y_C,\, Y_A \cup X_C}$ is applied twice, so the induced subgraph equals that of $H_t$ (matching $K_{|A|,|A|}-M$ on $A$, $K_{|C|,|C|}-M$ on $C$, complete bipartite $X_A \times X_C$ and $Y_A \times Y_C$, and no edges $X_A \times Y_C$ or $Y_A \times X_C$).
- Between $\{x_a, y_a, x_b, y_b\}$ themselves: untouched by either toggle, so the induced edges are precisely $\{x_a, y_b\}$ and $\{x_b, y_a\}$, which is $K_{2,2} - M$ on $\{a, b\}$.
- Between $\{x_a, x_b\}$ and $X_A \cup Y_A \cup X_C \cup Y_C$: both $x_a$ and $x_b$ are now adjacent to $Y_A \cup X_C$ (and not to $X_A \cup Y_C$), i.e., to $y_j$ for all $j \in A$ and to $x_j$ for all $j \in C$.
- Between $\{y_a, y_b\}$ and $X_A \cup Y_A \cup X_C \cup Y_C$: both $y_a$ and $y_b$ are now adjacent to $X_A \cup Y_C$ (and not to $Y_A \cup X_C$), i.e., to $x_j$ for all $j \in A$ and to $y_j$ for all $j \in C$.

Combining the four bullet points, the edges of $H'_t[x_b y_a]$ are precisely: $\{x_i, y_j\}$ for distinct $i, j \in A \cup \{a, b\} = A_{t+1}$; $\{x_i, y_j\}$ for distinct $i, j \in C = B_{t+1}$; all of $X_{A_{t+1}} \times X_{B_{t+1}}$; and all of $Y_{A_{t+1}} \times Y_{B_{t+1}}$. Thus $H'_t[x_b y_a] = H_{t+1}$.

By induction, starting from $H_0 = G_k$, every block $[x_{2t} y_{2t+1}]$ and $[x_{2t+1} y_{2t}]$ acts on two adjacent black vertices in the current graph, all $2m = 4k$ vertices appear in pairwise disjoint blocks, so $s_k$ is a reduced parity word in $W^\circ(G_k)$ with $V(s_k) = V_k$, and $G_k s_k = H_k = G_k$ (both edges and all-black colouring agree identically).

**(4) Failure of bijection.**
The empty word $\epsilon \in W^\circ(G_k)$ is reduced with $V(\epsilon) = \emptyset$ and $G_k \epsilon = G_k$. The word $s_k \in W^\circ(G_k)$ is reduced with $V(s_k) = V_k \ne \emptyset$ and $G_k s_k = G_k$. Thus $\emptyset$ and $V_k$ are two distinct complementation sets of $G_k$ satisfying $G_k \emptyset = G_k = G_k V_k$. Because $G_k$ is finite, the canonical surjection $S \mapsto G_k S$ from the set of complementation sets of $G_k$ onto $[G_k]$ is not injective, so $|[G_k]| < |\{\text{complementation sets of } G_k\}|$. This fails whether $[G_k]$ denotes labelled bicoloured graphs or unlabelled isomorphism classes (passing to isomorphism classes can only decrease $|[G_k]|$). $\square$

---

## Minimal Verified Instance: $G_2 = K_{4,4} - M \cong Q_3$ ($8$ vertices)

Labelling $X = \{0, 1, 2, 3\}$ and $Y = \{4, 5, 6, 7\}$ (with edges $(i, 4+j)$ for $i \ne j$), $G_2$ is isomorphic to the $3$-cube $Q_3$ via $x_0 \mapsto 000$, $x_1 \mapsto 011$, $x_2 \mapsto 101$, $x_3 \mapsto 110$, $y_0 \mapsto 111$, $y_1 \mapsto 100$, $y_2 \mapsto 010$, $y_3 \mapsto 001$. All $8$ vertices have degree $3$ (odd), so the natural bicolouring is all black. The reduced parity word is
$$s_2 = [0, 5][1, 4][2, 7][3, 6] = 0\,5\,0\,1\,4\,1\,2\,7\,2\,3\,6\,3.$$
As independently verified by `verify.py` (exact pure-integer stdlib):
- Total complementation sets of $G_2$: **`56`** (agrees identically with $\{S \subseteq V(G_2) : \det_{\mathbb{F}_2}(A[S,S]) = 1\}$).
- Exact size of parity class $|[G_2]|$ (via full BFS over all parity words $W^\circ(G_2)$): **`28`** (labelled bicoloured graphs).
- Exact $2$-to-$1$ pairing: every single graph in $[G_2]$ is obtained from exactly two complementation sets $S$ and $V(G_2) \setminus S$ (e.g., $\emptyset$ and $\{0,\dots,7\}$ both map to $G_2$).

Note also that for all non-isomorphic twin-free graphs without isolated vertices on $n \in \{4, 5, 6\}$ vertices (across all $2^n$ bicolourings), no collision occurs (exploratory check), so $G_2 = Q_3$ is a small minimal example among the crown family.

## Scope Note

This proof establishes unconditionally that the conjecture in `words.tex` L1103–1106 is **false** even under the strongest natural extra hypotheses (connected, bipartite, regular, naturally bicoloured, and both labelled and unlabelled interpretations of $[G]$). It does **not** claim anything about the other conjectures in `math/0701421v1` (`\ref{conjA}`, `\ref{conjB}`, the $p = 4q+1$ conjecture, or `\ref{primitive_prime}`/`\ref{edge_cut}`/`\ref{nada}` in `transition.tex`). Note that `G_k` also supplies a new elementary infinite family of graphs satisfying Problem `\ref{prob1}` (`words.tex` L771–775) with $s_k \sim_{G_k} \epsilon$ and natural bicolouring $G_k^{-1} = G_k$.
