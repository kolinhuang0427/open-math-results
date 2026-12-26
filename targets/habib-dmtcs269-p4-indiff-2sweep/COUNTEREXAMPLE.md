# Counterexample to 2-Sweep (and All $k$-Sweep) Lex-BFS on Prime $P_4$-Indifference Graphs

> **Disclaimer:** Written proof and exact finite pure-integer verification only; **not** externally peer reviewed and **not** formalized in Lean 4.

## Statement Refuted

In Michel Habib, Christophe Paul, and Laurent Viennot, *"Linear time recognition of $P_4$-indifference graphs"*, *DMTCS* **4:2** (2001), pp. 173–178, Section 4 (*Conclusions*), p. 177, the authors write:

> *"It seems that restricted to prime $P_4$-indifference graphs, 2 sweeps of Lex-BFS computes a $P_4$-indifference ordering (it can be a simplification of the presented algorithm). But up to now, we do not know how to avoid the modular decomposition."*

We prove a strictly stronger negative result:

**Theorem.** *There exists a $7$-vertex, $9$-edge prime $P_4$-indifference (interval) graph $G_7$ such that **no** Lex-BFS ordering of $G_7$—and hence no reversal of a Lex-BFS ordering, and no output of $k$-sweep Lex-BFS for any $k \ge 1$ under any starting vertex or any tie-breaking rule (including Lex-BFS$^+$, Lex-BFS$^-$, and Lex-BFS$^*$)—is a $P_4$-indifference ordering. Furthermore, $n = 7$ is the smallest possible number of vertices among all prime $P_4$-indifference graphs with this property.*

## Construction of $G_7$

Let $V(G_7) = \{0, 1, 2, 3, 4, 5, 6\}$ with the integer interval representation on $[1, 5]$ given by

$$I_0 = [2, 2], \quad I_1 = [1, 1], \quad I_2 = [1, 3], \quad I_3 = [2, 5], \quad I_4 = [3, 4], \quad I_5 = [4, 4], \quad I_6 = [5, 5].$$

Two distinct vertices $u, v$ are adjacent iff $I_u \cap I_v \neq \emptyset$. The $9$ edges of $G_7$ are

$$E(G_7) = \{02,\, 03,\, 12,\, 23,\, 24,\, 34,\, 35,\, 36,\, 45\},$$

so the open neighborhoods are

$$N(0) = \{2, 3\}, \quad N(1) = \{2\}, \quad N(2) = \{0, 1, 3, 4\}, \quad N(3) = \{0, 2, 4, 5, 6\},$$
$$N(4) = \{2, 3, 5\}, \quad N(5) = \{3, 4\}, \quad N(6) = \{3\}.$$

## Proof

### Step 1: $G_7$ is a connected, $C_4$-free, minimal-representation interval graph

Because $G_7$ is defined by intersecting intervals on $\mathbb{R}$, it is an interval graph (hence chordal and $C_4$-free). It is connected since $3$ is adjacent to $\{0, 2, 4, 5, 6\}$ and $2$ is adjacent to $1$. The representation on $[1, 5]$ is minimal: deleting any single point $p \in \{1, 2, 3, 4, 5\}$ either collapses a singleton interval ($p \in \{1, 2, 4, 5\}$) or eliminates the edge $24$ ($p = 3$, since $I_2 \cap I_4 = \{3\}$).

### Step 2: $G_7$ is prime

A module (homogeneous set) is a subset $M \subseteq V(G_7)$ such that every $x \notin M$ is either adjacent to all of $M$ or non-adjacent to all of $M$. Suppose $M$ is a non-trivial module ($2 \le |M| \le 6$).

Notice that the four pairs of degree-1/degree-2 endpoints satisfy $N(1) = \{2\} \subsetneq \{2, 3\} = N(0)$ and $N(6) = \{3\} \subsetneq \{3, 4\} = N(5)$, and every vertex has a distinct open neighborhood, so no pair of vertices are true or false twins. More directly, let us rule out all non-trivial modules via vertex distinguishers:

- If $1 \in M$, $6 \notin M$, and $2 \notin M$: since $2 \notin M$ is adjacent to $1$ and non-adjacent to $\{5, 6\}$, we have $M \subseteq N(2) = \{0, 1, 3, 4\}$. If $3 \notin M$, then $3$ separates $1$ from $\{0, 4\}$, forcing $M = \{1\}$, contradicting $|M| \ge 2$; if $3 \in M$, then $5 \notin M$ is adjacent to $3$ and non-adjacent to $1$, contradiction!
- If $1 \in M$, $6 \notin M$, and $2 \in M$: then $6 \notin M$ is adjacent to $3$ and non-adjacent to $1$, so $3 \notin M$; then $3 \notin M$ is adjacent to $2 \in M$ and non-adjacent to $1 \in M$, contradiction!
- If $6 \in M$ and $1 \notin M$: since $1 \notin M$ is adjacent to $2$ and non-adjacent to $6$, we have $2 \notin M$; then $2 \notin M$ is adjacent to $\{0, 3, 4\}$ and non-adjacent to $6$, so $M \subseteq \{5, 6\}$; since $|M| \ge 2$, we have $M = \{5, 6\}$; finally $4 \notin M$ is adjacent to $5$ and non-adjacent to $6$, contradiction!
- If $\{1, 6\} \subseteq M$: since $M \neq V(G_7)$, pick $x \notin M$. Because $N(1) \cap N(6) = \{2\} \cap \{3\} = \emptyset$, no vertex is adjacent to both $1$ and $6$, so $\{2, 3\} \subseteq M$. Thus $x \in \{0, 4, 5\}$, and each of $0, 4, 5$ is adjacent to $3 \in M$ and non-adjacent to $1 \in M$, contradiction!
- If $M \subseteq \{0, 2, 3, 4, 5\}$: since $1 \notin M$ is adjacent only to $2$, we have $2 \notin M$, leaving $M \subseteq \{0, 3, 4, 5\}$. Since $6 \notin M$ is adjacent only to $3$, we have $3 \notin M$, leaving $M \subseteq \{0, 4, 5\}$. Since $2 \notin M$ is adjacent to $\{0, 4\}$ and non-adjacent to $5$, we have $5 \notin M$, forcing $M = \{0, 4\}$ (as $|M| \ge 2$). Finally $5 \notin M$ is adjacent to $4$ and non-adjacent to $0$, contradiction!

Hence $G_7$ has no non-trivial modules and is prime. (Also checked exhaustively over all $119$ subsets of size $2 \le |M| \le 6$.)

### Step 3: $G_7$ is $P_4$-indifference

Exhaustive inspection of all induced $4$-vertex subgraphs yields exactly **four** induced $P_4$s:

$$P^{(1)} = (0, 2, 4, 5), \qquad P^{(2)} = (1, 2, 3, 5), \qquad P^{(3)} = (1, 2, 3, 6), \qquad P^{(4)} = (1, 2, 4, 5).$$

*(Verification that each is an induced $P_4$: edges $02, 24, 45$ with non-edges $04, 05, 25$; edges $12, 23, 35$ with non-edges $13, 15, 25$; edges $12, 23, 36$ with non-edges $13, 16, 26$; edges $12, 24, 45$ with non-edges $14, 15, 25$. Exhaustive check over all $4$-tuples confirms there are no others.)*

Under the identity ordering $\pi^* = (0, 1, 2, 3, 4, 5, 6)$, all four paths have strictly increasing vertex indices: $0 < 2 < 4 < 5$, $1 < 2 < 3 < 5$, $1 < 2 < 3 < 6$, and $1 < 2 < 4 < 5$. Thus $\pi^*$ is a $P_4$-indifference ordering, and $G_7$ is a prime $P_4$-indifference graph. (Equivalently, the relation $\prec$ of Corollary 3 of Habib–Paul–Viennot 2001 consists of $\{(0,2), (1,2), (2,3), (2,4), (3,5), (3,6), (4,5)\}$, which is strictly increasing under $\pi^*$ and hence acyclic.)

### Step 4: No Lex-BFS ordering of $G_7$ is a $P_4$-indifference ordering

Let $\sigma = (v_1, v_2, \dots, v_7)$ be **any** $P_4$-indifference ordering of $G_7$, and write $x <_\sigma y$ when $x$ precedes $y$ in $\sigma$. Because $P_4$-indifference is preserved under reversal of $\sigma$, assume without loss of generality that $1 <_\sigma 2$ (otherwise reverse $\sigma$).

1. From $P^{(2)} = (1, 2, 3, 5)$ and $1 <_\sigma 2$, we get $1 <_\sigma 2 <_\sigma 3 <_\sigma 5$.
2. From $P^{(3)} = (1, 2, 3, 6)$ and $1 <_\sigma 2$, we get $1 <_\sigma 2 <_\sigma 3 <_\sigma 6$.
3. From $P^{(4)} = (1, 2, 4, 5)$ and $1 <_\sigma 2$, we get $1 <_\sigma 2 <_\sigma 4 <_\sigma 5$.
4. From $P^{(1)} = (0, 2, 4, 5)$ and $2 <_\sigma 4$, we get $0 <_\sigma 2 <_\sigma 4 <_\sigma 5$.

Therefore, under $1 <_\sigma 2$, the first vertex $v_1$ of $\sigma$ must lie in $\{0, 1\}$ (since every vertex in $\{2, 3, 4, 5, 6\}$ is strictly preceded by $1$); symmetrically, under $2 <_\sigma 1$, we have $v_1 \in \{5, 6\}$. Thus **every** $P_4$-indifference ordering of $G_7$ begins with a vertex in $\{0, 1, 5, 6\}$.

Now suppose $\sigma$ is a **Lex-BFS** ordering of $G_7$. In any Lex-BFS ordering starting at $v_1$, every neighbor of $v_1$ receives the highest possible lexicographic digit at step $1$, while non-neighbors receive no digit; therefore all vertices of $N(v_1)$ appear strictly before all vertices of $V(G_7) \setminus (\{v_1\} \cup N(v_1))$. We check the four possible choices of $v_1$:

- **$v_1 = 0$:** Since $N(0) = \{2, 3\}$, we have $2 <_\sigma 1$ (as $1 \notin N(0)$), while $0 = v_1 <_\sigma 2$. This contradicts $0 <_\sigma 2 <_\sigma 4 <_\sigma 5$ vs. $1 <_\sigma 2 <_\sigma 4 <_\sigma 5$ (specifically, $P^{(1)} = (0, 2, 4, 5)$ forces $0 <_\sigma 2 <_\sigma 4 <_\sigma 5$, which forces $1 <_\sigma 2$ by $P^{(4)} = (1, 2, 4, 5)$ since $4 <_\sigma 5$, contradicting $2 <_\sigma 1$).
- **$v_1 = 1$:** Since $N(1) = \{2\}$, we have $v_2 = 2$, so $2 <_\sigma 0$ (as $0 \notin N(1)$), while $1 = v_1 <_\sigma 2$. Then $P^{(2)} = (1, 2, 3, 5)$ and $P^{(4)} = (1, 2, 4, 5)$ force $2 <_\sigma 4 <_\sigma 5$, so $P^{(1)} = (0, 2, 4, 5)$ forces $0 <_\sigma 2$, contradicting $2 <_\sigma 0$.
- **$v_1 = 5$:** Since $N(5) = \{3, 4\}$, we have $3 <_\sigma 6$ (as $6 \notin N(5)$), while $5 = v_1 <_\sigma 3$. Then $P^{(2)} = (1, 2, 3, 5)$ with $3 <_\sigma 5$ forces $5 <_\sigma 3 <_\sigma 2 <_\sigma 1$, and then $P^{(3)} = (1, 2, 3, 6)$ with $2 <_\sigma 1$ forces $6 <_\sigma 3 <_\sigma 2 <_\sigma 1$, contradicting $3 <_\sigma 6$.
- **$v_1 = 6$:** Since $N(6) = \{3\}$, we have $v_2 = 3$, so $3 <_\sigma 5$ (as $5 \notin N(6)$), while $6 = v_1 <_\sigma 3$. Then $P^{(3)} = (1, 2, 3, 6)$ with $3 <_\sigma 6$ forces $6 <_\sigma 3 <_\sigma 2 <_\sigma 1$, and then $P^{(2)} = (1, 2, 3, 5)$ with $2 <_\sigma 1$ forces $5 <_\sigma 3 <_\sigma 2 <_\sigma 1$, contradicting $3 <_\sigma 5$.

All four cases yield a contradiction. Hence **no** Lex-BFS ordering of $G_7$ is a $P_4$-indifference ordering. $\square$

### Step 5: Consequence for 2-sweep and all $k$-sweep Lex-BFS

By definition, the final sweep of any $k$-sweep Lex-BFS algorithm ($k \ge 1$)—for any choice of initial vertex, any rule selecting the start vertex of subsequent sweeps, and any tie-breaking rule (including plain Lex-BFS, Lex-BFS$^+$, Lex-BFS$^-$, and Lex-BFS$^*$)—produces a valid Lex-BFS ordering of the input graph. By Step 4, no such ordering of $G_7$ (nor its reversal, since $P_4$-indifference is reversal-invariant) is a $P_4$-indifference ordering.

Concretely, executing 2-sweep Lex-BFS$^+$ (first sweep breaking ties by smallest vertex index; second sweep starting at the last vertex of the first sweep and breaking ties by rightmost position in the first sweep) fails from all $7$ starting vertices:

| Start $s$ | Sweep 1 ($\sigma_1$) | Sweep 2 ($\sigma_2$, Lex-BFS$^+$) | Violated $P_4$ in $\sigma_2$ |
|---|---|---|---|
| $0$ | $(0,2,3,4,1,5,6)$ | $(6,3,5,4,2,0,1)$ | $(1,2,3,5)$ |
| $1$ | $(1,2,0,3,4,5,6)$ | $(6,3,5,4,2,0,1)$ | $(1,2,3,5)$ |
| $2$ | $(2,0,3,4,1,5,6)$ | $(6,3,5,4,2,0,1)$ | $(1,2,3,5)$ |
| $3$ | $(3,0,2,4,5,6,1)$ | $(1,2,4,3,0,5,6)$ | $(0,2,4,5)$ |
| $4$ | $(4,2,3,5,0,1,6)$ | $(6,3,0,2,4,5,1)$ | $(1,2,3,5)$ |
| $5$ | $(5,3,4,2,0,6,1)$ | $(1,2,0,3,4,5,6)$ | $(0,2,4,5)$ |
| $6$ | $(6,3,0,2,4,5,1)$ | $(1,2,4,3,0,5,6)$ | $(0,2,4,5)$ |

*(Notice the exact mechanism mirrors the non-prime 6-vertex example in Section 4 of the paper: in $G_7$, the twin pairs $\{a, a'\}$ and $\{d, d'\}$ are replaced by asymmetric endpoint pairs $\{0, 1\}$ and $\{5, 6\}$ whose neighborhoods overlap via $2 = [1,3]$ and $3 = [2,5]$ with an intermediate interval $4 = [3,4]$, destroying all non-trivial modules while forcing the same simultaneous-side constraint on $\{0, 1\}$ and $\{5, 6\}$.)*

## Remark on Minimality ($n = 7$)

Every connected interval graph on $n \ge 2$ vertices admits a minimal integer interval representation on $[1, M]$ with $M \le n - 1$: by minimality of $M$, every $i \in \{1, \dots, M\}$ must be the right endpoint of some interval and the left endpoint of some interval; if $M = n$, both $l$ and $r$ are bijections onto $\{1, \dots, n\}$ with $l(v) \le r(v)$, forcing $l(v) = r(v)$ for all $v$ and thus no edges. Moreover, a prime graph contains no identical intervals (true twins form a module of size $2$) and is connected for $n \ge 3$.

- For $n \le 4$: the only prime graph with a $P_4$ is $P_4$ itself, for which every Lex-BFS starting at an endpoint is a $P_4$-indifference ordering.
- For $n = 5$ ($M \le 4$): there are only two prime $P_4$-indifference graphs, $P_5$ and the bull. Exhaustive enumeration confirms that **every** $2$-sweep Lex-BFS$^+$ ordering on both graphs is a $P_4$-indifference ordering ($0/8$ fail on $P_5$, $0/14$ fail on the bull), whereas $1$-sweep Lex-BFS fails on both ($6/8$ fail on $P_5$, $10/14$ fail on the bull, e.g., $(1,0,2,3,4)$). In particular, both admit valid $P_4$-indifference Lex-BFS orderings.
- For $n = 6$ ($M \le 5$): exhaustive enumeration confirms that **every** prime $P_4$-indifference graph admits at least one $P_4$-indifference Lex-BFS ordering. *(However, the 6-vertex prime $P_4$-indifference graph represented by $[3,3], [4,4], [1,2], [1,1], [2,3], [2,4]$ already causes 2-sweep Lex-BFS$^+$ to fail from certain starting vertices, e.g., $s = 2$ or $s = 3$.)*

Thus $n = 7$ is the smallest order of a prime $P_4$-indifference graph having no $P_4$-indifference Lex-BFS ordering.

## Scope and Non-Claims

- We refute the literal statement in Section 4 (p. 177) of Habib, Paul, and Viennot (*DMTCS* **4:2**, 2001): *"It seems that restricted to prime $P_4$-indifference graphs, 2 sweeps of Lex-BFS computes a $P_4$-indifference ordering"*, and in fact refute all $k$-sweep Lex-BFS variants ($k \ge 1$), tie-breaking rules, and reversals.
- We do **not** claim that modular decomposition cannot be avoided by another linear-time algorithm, nor that Lex-BFS cannot be combined with post-processing (for example, computing a minimal interval representation and applying Corollary 3) to recognize prime $P_4$-indifference graphs.
- We do **not** address the separate concluding question on p. 178 regarding $P_4$-comparability and $P_4$-simplicial graphs.
- Written proof and exact finite checks only; not externally peer reviewed and not formalized in Lean 4.
