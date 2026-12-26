# Counterexample to Question 5 of Bartnicki et al. (*E-JC* 15, 2008, #R72)

## Statement Refuted

In Section 4 (items 2–3, pp. 11–12) of T. Bartnicki, B. Brešar, J. Grytczuk, M. Kovše, Z. Miechowicz, and I. Peterin, *Game Chromatic Number of Cartesian Product Graphs*, *The Electronic Journal of Combinatorics* **15** (2008), `#R72` (`doi:10.37236/796`):

- The *product* $G \times H$ of two hypergraphs $G = (V(G), E(G))$ and $H = (V(H), E(H))$ has vertex set $V(G) \times V(H)$ and hyperedge set
  $$E(G \times H) = \{X \times Y : X \in E(G),\; Y \in E(H)\}.$$
- In the *hypergraph coloring game* with $k$ colors on a hypergraph $F$, Alice and Bob alternate coloring an uncolored vertex of $F$ with one of $k$ colors, with **Alice moving first**. Creating a monochromatic hyperedge of $F$ is forbidden for either player. Alice wins if all vertices of $F$ are eventually colored; Bob wins if some uncolored vertex cannot be assigned any of the $k$ colors without creating a monochromatic hyperedge. (Equivalently, since colors are never erased, Bob wins as soon as such a *stuck* vertex exists.) The *game chromatic number* $\chi_g(F)$ is the smallest $k$ for which Alice has a winning strategy.

> **Question 5 (p. 12).** Is it true that $\chi_g(G \times H) \le \min\{\chi_g(G), \chi_g(H)\}$ for arbitrary hypergraphs $G$ and $H$?

**Answer: NO.** We construct a simple $3$-uniform hypergraph $G$ on $6$ vertices with $7$ edges and take $H = K_{100}$ (a complete graph, viewed as a simple $2$-uniform hypergraph on $100$ vertices), proving:
$$\chi_g(G) = 2, \qquad \chi_g(K_{100}) = 100, \qquad \chi_g(G \times K_{100}) \ge 3 > 2 = \min\{\chi_g(G), \chi_g(K_{100})\}.$$

---

## Construction

Let $G = (V, E)$ be the simple $3$-uniform hypergraph with vertex set $V = \{0, 1, 2, 3, 4, 5\}$ and edge set ($|E| = 7$):
$$E = \bigl\{\{1,2,4\},\; \{0,1,3\},\; \{1,2,3\},\; \{1,3,4\},\; \{3,4,5\},\; \{0,2,4\},\; \{2,3,5\}\bigr\}.$$
The vertex degrees are $(2, 4, 4, 5, 4, 2)$ (every vertex lies in at least $2$ edges, all $7$ edges are distinct $3$-element subsets of $V$).

Let $H = K_{100} = (W, E_H)$ with $W = \{0, 1, \dots, 99\}$ and $E_H = \{\{r, r'\} \subseteq W : r < r'\}$ ($|E_H| = 4950$). Thus $G \times K_{100}$ is a simple $6$-uniform hypergraph on $600$ vertices with $7 \times 4950 = 34650$ hyperedges of the form $e \times \{r, r'\}$ ($e \in E$, $r \ne r'$ in $W$).

We call $V \times \{r\}$ the *row* (or *fiber*) indexed by $r \in W$.

---

## Proof

### Lemma 1. $\chi_g(G) = 2$.

**Proof.** Since $E$ is nonempty (and every edge has size $3$), no $1$-coloring avoids monochromatic edges, so $\chi_g(G) \ge 2$.

For the upper bound $\chi_g(G) \le 2$, Alice plays using the explicit $35$-state strategy map `STRAT_A` in [`verify.py`](verify.py) with colors $\{0, 1\}$ (representing each partial coloring as a $6$-tuple in $\{0, 1, 2\}^6$, where $2$ denotes uncolored). Starting from $(2, 2, 2, 2, 2, 2)$ on Alice's turn, `verify.py` exhaustively traverses every reachable game state across all legal non-monochromatic moves of Bob and verifies that:
1. every reachable Alice state belongs to `STRAT_A` and specifies an uncolored vertex $v$ and color $c \in \{0, 1\}$ that creates no monochromatic edge in $G$;
2. no reachable non-terminal state contains a stuck uncolored vertex (i.e., an uncolored vertex $v$ for which both colors $0$ and $1$ would complete a monochromatic edge in $G$);
3. every terminal state has all $6$ vertices colored with no monochromatic edge in $G$.

Hence Alice wins the $2$-color game on $G$, proving $\chi_g(G) = 2$. $\square$

---

### Lemma 2. $\chi_g(K_{100}) = 100$.

**Proof.** Every pair of distinct vertices in $W$ forms an edge of $K_{100}$, so no two vertices may receive the same color. Thus $\chi_g(K_{100}) \ge 100$. With $100$ colors, whenever Alice plays she simply assigns any unused color to an uncolored vertex; since Bob can only use distinct colors as well, every vertex is legally colored and $\chi_g(K_{100}) = 100$. $\square$

---

### Lemma 3 (Pass-Allowed Single-Fiber Game).

Consider the following auxiliary $2$-color game $\Gamma^*(G)$ on $G$ with colors $\{0, 1\}$:
- **Bob moves first**, Alice moves second, alternating turns.
- On Bob's turn, Bob must color an uncolored vertex of $V$ without creating any monochromatic edge of $G$.
- On Alice's turn, Alice may either **pass** (leaving the coloring unchanged) or color an uncolored vertex of $V$ without creating any monochromatic edge of $G$.
- Bob wins as soon as there exists an uncolored *stuck* vertex $v \in V$ — that is, there exist edges $e_0, e_1 \in E$ containing $v$ such that every vertex of $e_0 \setminus \{v\}$ has color $0$ and every vertex of $e_1 \setminus \{v\}$ has color $1$. Alice wins if all $6$ vertices of $V$ are colored with no monochromatic edge.

Then Bob has a winning strategy $\sigma$ in $\Gamma^*(G)$ that reaches a stuck vertex after **at most $4$ moves by Bob**.

**Proof.** Bob plays using the explicit $39$-state strategy map `STRAT_B` in [`verify.py`](verify.py). Starting from $(2, 2, 2, 2, 2, 2)$ on Bob's turn with Bob-move counter $d = 0$, `verify.py` exhaustively explores every reachable non-terminal state across all legal non-monochromatic moves of Alice **as well as Alice's pass move**, and verifies that:
1. every reachable non-terminal Bob state belongs to `STRAT_B` and specifies an uncolored vertex $v$ and color $c \in \{0, 1\}$ that creates no monochromatic edge in $G$;
2. every terminal state is incomplete (at least one vertex remains uncolored) and contains an explicit stuck vertex $v$ witnessed by explicit edges $e_0, e_1 \in E$ with $v \in e_0 \cap e_1$, $e_0 \setminus \{v\}$ all color $0$, and $e_1 \setminus \{v\}$ all color $1$;
3. every terminal state is reached with $d \le 4$ moves by Bob.

Thus $\sigma$ is a winning strategy for Bob in $\Gamma^*(G)$ requiring at most $4$ moves by Bob. $\square$

---

### Theorem 4. $\chi_g(G \times K_{100}) \ge 3$.

**Proof.** Suppose Alice and Bob play the $2$-color hypergraph coloring game on $G \times K_{100}$ with colors $\{0, 1\}$ and Alice moving first. At any moment $t$ (before a move is played), define the *burned set*
$$S(t) = \bigl\{(e, c) \in E \times \{0, 1\} : \exists r \in W \text{ such that every vertex of } e \times \{r\} \text{ has color } c \text{ at moment } t\bigr\}.$$
Because colors are never erased, $S(t)$ is monotonically non-decreasing in $t$, and $|S(t)| \le 2|E| = 14$.

**Key observation on strict growth of $S$.** Suppose a player makes a legal move in $G \times K_{100}$ at moment $t$ coloring some uncolored vertex $(u, r)$ with color $c$, and suppose this move completes a monochromatic edge $e \times \{r\}$ of color $c$ inside row $r$. At moment $t$ (just before the move), $e \times \{r\}$ was not all color $c$ (since $(u, r)$ was uncolored), and no other row $r' \ne r$ had $e \times \{r'\}$ all color $c$ (otherwise coloring $(u, r)$ with $c$ would have completed the monochromatic hyperedge $e \times \{r, r'\}$ of $G \times K_{100}$, violating legality). Therefore $(e, c) \notin S(t)$ and $(e, c) \in S(t+1)$, so $|S(t+1)| \ge |S(t)| + 1$.

**Bob's strategy.** Bob operates in sequential *phases* $p = 1, 2, \dots$. Before phase $1$ begins, Alice makes her single opening move (coloring one vertex, so at most $1$ row is non-empty). At the start of phase $p$ (immediately before Bob's turn), assuming at least one row in $W$ is completely uncolored, Bob picks any completely uncolored row $r_p^* \in W$ and simulates his strategy $\sigma$ from Lemma 3 on the fiber $V \times \{r_p^*\}$:

1. **Normal Bob turn** (no uncolored vertex in $V \times \{r_p^*\}$ is stuck inside the fiber): Bob reads $(u, c) = \sigma(s)$ from the current coloring $s$ of the fiber $V \times \{r_p^*\}$ and colors $(u, r_p^*)$ with $c$. Because $\sigma$ never creates a monochromatic edge $e \times \{r_p^*\}$ inside the fiber, coloring $(u, r_p^*)$ with $c$ cannot complete any hyperedge $e \times \{r_p^*, r'\}$ of $G \times K_{100}$, so this move is always legal.
2. **Alice turn during phase $p$:**
   - If at any point any uncolored vertex of $G \times K_{100}$ has no legal color, Bob has already won.
   - If Alice colors a vertex outside $V \times \{r_p^*\}$, Bob feeds **pass** to $\sigma$ and continues phase $p$.
   - If Alice colors a vertex inside $V \times \{r_p^*\}$ without creating any monochromatic edge $e \times \{r_p^*\}$ inside the fiber, Bob feeds that move to $\sigma$ and continues phase $p$.
   - If Alice colors a vertex inside $V \times \{r_p^*\}$ and completes a monochromatic edge $e \times \{r_p^*\}$ of color $c$, then by the key observation $|S|$ strictly increases by at least $1$. Bob ends phase $p$ immediately; since it is now Bob's turn, phase $p + 1$ begins immediately.
3. **Bob turn with an uncolored vertex $v \in V$ stuck inside the fiber $V \times \{r_p^*\}$** (i.e., there exist $e_0, e_1 \in E$ containing $v$ such that $e_0 \setminus \{v\}$ is all color $0$ and $e_1 \setminus \{v\}$ is all color $1$ inside row $r_p^*$):
   - If $(v, r_p^*)$ has no legal color in $G \times K_{100}$ (neither $0$ nor $1$ avoids creating a monochromatic hyperedge), then **Bob wins immediately**.
   - Otherwise, Bob picks any legal color $c \in \{0, 1\}$ for $(v, r_p^*)$ in $G \times K_{100}$ and plays it. Because $v$ is stuck inside the fiber, this move completes the monochromatic edge $e_c \times \{r_p^*\}$ of color $c$ inside row $r_p^*$. By the key observation, $|S|$ strictly increases by at least $1$. Bob ends phase $p$; after Alice plays one move (which cannot win while completely uncolored rows remain), phase $p + 1$ begins.

(Note that if $v$ becomes stuck inside the fiber on Bob's turn and it is then Alice's turn, either some uncolored vertex already has no legal color and Bob has won, or Alice ends phase $p$ via case 2's fourth bullet — which includes playing on $(v, r_p^*)$ itself — or Alice leaves $v$ uncolored and stuck inside the fiber so that case 3 executes on Bob's very next turn.)

**Row-availability bound.** By Lemma 3, before reaching a stuck vertex inside $V \times \{r_p^*\}$ (or Alice creating a monochromatic edge inside $V \times \{r_p^*\}$), Bob plays $b \le 4$ moves $B_1, \dots, B_b$ in phase $p$ (all inside $r_p^*$). Consider the number of rows that change from completely uncolored to non-empty between Bob's opening move $B_1$ of phase $p$ and Bob's opening move $B_1$ of phase $p + 1$:
- If phase $p$ ends on Alice's move $A_k$ ($1 \le k \le b$) creating a monochromatic edge inside $r_p^*$: then $A_k$ is inside $r_p^*$, so among $A_1, \dots, A_k$ at most $k - 1 \le 3$ moves lie outside $r_p^*$. Together with $r_p^*$ itself, at most $1 + 3 = 4 \le 6$ rows become non-empty.
- If phase $p$ ends on Bob's retiring move $B_{b+1}$ on a stuck vertex $v$ (followed by one move $A_{b+1}$ of Alice before phase $p + 1$ starts): then between $B_1$ of phase $p$ and $B_1$ of phase $p + 1$, Alice plays $b + 1 \le 5$ moves $A_1, \dots, A_{b+1}$. Together with $r_p^*$ itself, at most $1 + 5 = 6$ rows become non-empty.

Before phase $1$ begins, Alice's opening move makes at most $1$ row non-empty. Hence, for every $p \in \{1, \dots, 15\}$, right before phase $p$ starts (assuming the game has not already ended in a win for Bob), the number of non-empty rows is at most
$$1 + 6(p - 1) \le 1 + 6 \cdot 14 = 85 < 100.$$
Thus at least $15$ rows remain completely uncolored whenever phase $p \le 15$ begins (and in particular Alice cannot finish coloring all $600$ vertices before phase $15$).

**Conclusion.** Every completed phase strictly increases $|S|$ and $|S| \le 14$, so at most $14$ phases can complete without Bob winning. If $14$ phases complete, then $|S| = 14$ at the start of phase $15$, so every pair $(e, c) \in E \times \{0, 1\}$ is already monochromatic in some row other than $r_{15}^*$. Consequently, no legal move by either player can create any monochromatic edge inside $V \times \{r_{15}^*\}$. By Lemma 3, Bob's simulation of $\sigma$ inside $V \times \{r_{15}^*\}$ must reach an uncolored vertex $(v, r_{15}^*)$ that is stuck inside the fiber. Because both $(e_0, 0)$ and $(e_1, 1)$ lie in $S$, neither color $0$ nor color $1$ is legal for $(v, r_{15}^*)$ in $G \times K_{100}$. Thus Bob wins, proving $\chi_g(G \times K_{100}) \ge 3$. $\square$

---

## Combining Lemmas 1, 2, and Theorem 4

$$\chi_g(G \times K_{100}) \ge 3 > 2 = \min\{2, 100\} = \min\{\chi_g(G), \chi_g(K_{100})\}.$$
Therefore Question 5 has a negative answer.

---

## Verification

Run `.venv/bin/python -B -W error -u targets/bartnicki-ejc796-hypergraph-prod-chig/verify.py`. The script imports strictly `ast` and `sys`, performs an AST self-audit confirming zero floating-point, division, modulo, or bitwise operations, checks the structural properties of $G$ and $K_{100}$, exhaustively verifies both `STRAT_A` ($35$ states, Lemma 1) and `STRAT_B` ($39$ states, Lemma 3, confirming `max_bob_moves = 4`), and verifies the exact row-count inequality $1 + 6 \cdot 14 = 85 < 100$.
