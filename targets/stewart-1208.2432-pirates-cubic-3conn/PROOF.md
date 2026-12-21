# Proof of Conjecture 10 of Stewart (`arXiv:1208.2432v2` / *Integers* 13, 2013, G3)

**Theorem.** *Pirates and Treasure* (on finite simple connected graphs, with one ship per player starting at specified unnumbered vertices $L$ and $R$, positive integer vertex weights $w(v) \in \mathbb{Z}^+$, Left moving first) is **strongly NP-hard**:
1. **(3-connected case)** even when restricted to **3-connected** graphs (in fact with vertex connectivity $\kappa(G) = 3$) and weights in $\{1, 2n\}$; and
2. **(cubic case)** even when restricted to **cubic** (3-regular) graphs and weights in $\{1, 2\}$.

Both parts are proved by explicit polynomial-time many-one (Karp) reductions. Together they completely settle Conjecture 10 (`pirates_treasure.tex` L363–L365) under both the disjunctive and conjunctive readings of *"either cubic, or 3-connected."*

**Rule convention note.** Following Rules 1–6 (`pirates_treasure.tex` L77–L84) and the problem definition (L305–L313): $L$ and $R$ are distinct vertices that start visited and unnumbered (neither player can move onto $L$ or $R$). Every other vertex $v \in V \setminus \{L, R\}$ carries a positive integer weight $w(v) \in \mathbb{Z}^+$. Players alternate moves starting with Left; on a player's turn, if the player's ship has no unvisited neighbor, the game immediately ends (Rule 5); otherwise the player moves to an adjacent unvisited vertex $v$, marks $v$ visited, and adds $w(v)$ to their score. Left wins iff Left's final score is strictly greater than Right's (Rule 6).

---

## Part 1: 3-Connected Graphs (Weights in $\{1, 2n\}$)

We reduce from **Hamiltonian Path** on **connected** simple graphs (NP-complete, since general Hamiltonian Path reduces trivially by mapping disconnected inputs to a fixed connected non-Hamiltonian graph such as $K_{1,3}$). Let $H = (V_H, E_H)$ be a connected simple graph on $n = |V_H|$ vertices. If $n \le 3$, decide whether $H$ has a Hamiltonian path in $O(1)$ time and output the construction below applied to $K_4$ (yes) or $K_{1,3}$ (no). Hence assume $n \ge 4$.

### Construction of $G_A(H)$

Let $K_n$ be a complete graph on $n$ fresh vertices $V_K = \{q_1, q_2, \dots, q_n\}$, pick an arbitrary vertex $h_2 \in V_H$, and introduce three fresh vertices $L, R, x$. Set
$$V(G_A) = V_H \sqcup V_K \sqcup \{L, R, x\} \qquad (|V(G_A)| = 2n + 3).$$
Define the undirected simple edges of $G_A$ to be:
- all edges of $H$ and all $\binom{n}{2}$ edges of $K_n$ (with **no** edges directly between $V_H$ and $V_K$);
- the triangle $\{LR, Lx, Rx\}$;
- $Lv$ for all $v \in V_H$, and $Lq_2$;
- $Ru$ for all $u \in V_K$, and $Rh_2$;
- $xv$ for all $v \in V_H$, and $xq_1$.

Assign weights $w(x) = w(q_1) = 2n$, and $w(v) = 1$ for every $v \in V_H \cup (V_K \setminus \{q_1\})$. Leave $L$ and $R$ unnumbered as the starting vertices of Left and Right. Clearly $G_A$ is a finite simple graph constructible in polynomial time, with all weights in $\{1, 2n\} \subset \mathbb{Z}^+$.

### Lemma 1.1 ($G_A$ is 3-connected; in fact $\kappa(G_A) = 3$)

*Proof.* First, $|V(G_A)| = 2n + 3 \ge 11 > 3$. Removing $\{L, R, x\}$ separates $V_H$ from $V_K$, so $\kappa(G_A) \le 3$.

Now let $S \subset V(G_A)$ be any subset with $|S| = 2$. We show $G_A - S$ is connected.
- Since $|V_K| = n \ge 4$ and $K_n$ is a clique, $K_n - S$ is connected and nonempty (at least $2$ vertices).
- Let $T = \{L, R, x\} \setminus S$. Since $\{L, R, x\}$ is a triangle, $T$ is a clique (hence connected) and nonempty ($|T| \ge 1$).
- **Connection between $T$ and $K_n - S$:** If $R \notin S$, then $R \in T$ is adjacent to every vertex of $K_n - S$ (nonempty). If $R \in S$, then $|S \setminus \{R\}| = 1$, so $S$ cannot intersect both disjoint edges $Lq_2$ and $xq_1$; thus at least one of $Lq_2, xq_1$ lies entirely in $G_A - S$ and joins $T$ to $K_n - S$.
- **Connection from every $v \in V_H \setminus S$ to $T$:** Since both $L$ and $x$ are adjacent to every vertex of $V_H$, if $S \ne \{L, x\}$ then at least one of $L, x$ lies in $T$ and is adjacent to every vertex of $V_H \setminus S$. If $S = \{L, x\}$, then $T = \{R\}$ and $H$ itself is untouched ($V_H \cap S = \emptyset$); because $H$ is connected, every $v \in V_H$ reaches $h_2$ inside $H$ and hence reaches $R \in T$ via the edge $h_2 R$.

Since every vertex of $V_H \setminus S$ reaches $T$, $T$ is connected, and $T$ has an edge to the connected subgraph $K_n - S$, the entire graph $G_A - S$ is connected. Thus $\kappa(G_A) = 3$. $\square$

### Lemma 1.2 (Correctness of $G_A$)

Left can win moving first on $G_A(H)$ if and only if $H$ contains a Hamiltonian path.

*Proof.* Initially the visited set is $\{L, R\}$. Note that the only edges leaving $V_H$ go to $\{L, R, x\}$, and the only edges leaving $V_K$ go to $\{L, R, x\}$. Left's legal first moves are to $x$, to $q_2$, or to some $h \in V_H$.

1. **If Left plays $L \to h$ for some $h \in V_H$ (score $1$):** Right replies $R \to x$ (score $2n$). Now $\{L, R, h, x\}$ are visited, so $V_H$ has no unvisited edges to $V_K \cup \{q_1, x\}$. Left can only visit vertices in $V_H$ for the rest of the game, scoring at most $|V_H| = n < 2n$, while Right already has score $2n$ (regardless of when the game ends). Thus Right strictly wins.

2. **If Left plays $L \to q_2$ (score $1$):** Right replies $R \to q_1$ (score $2n$). Now $\{L, R, q_2, q_1\}$ are visited. Notice $N(q_2) = \{L, R, q_1\} \cup (V_K \setminus \{q_1, q_2\})$, and no vertex of $V_K \setminus \{q_1\}$ is adjacent to $x$ or to $V_H$. On Turn 2, Left must move to some $q_j \in V_K \setminus \{q_1, q_2\}$ (score $2$), since $n \ge 4$ (and even if Left had no move, the game would end with $1 < 2n$). Right then replies $q_1 \to x$ (score $4n$). Now both $2n$-weight vertices are taken by Right; the remaining unvisited vertices all have weight $1$ and sum to $n + (n - 3) = 2n - 3$. Hence Left's final score is at most $2 + (2n - 3) = 2n - 1 < 4n$, so Right strictly wins.

3. **Therefore Left must play $L \to x$ (score $2n$) to have any chance of winning.** Now consider Right's reply from $R$ (neighbors $q_1$, $q_j$ for $j \ge 2$, or $h_2$):
   - If Right plays to any vertex other than $q_1$ (scoring $1$), Left replies $x \to q_1$ (score $4n$). All remaining unvisited vertices have weight $1$ and sum to $2n - 2$, so Right's final score is at most $1 + (2n - 2) = 2n - 1 < 4n$. Thus Left strictly wins (regardless of when the game ends).
   - Therefore Right must reply $R \to q_1$ (score $2n$).

4. **Subgame after $L \to x$ and $R \to q_1$:** The visited set is $\{L, R, x, q_1\}$, Left is at $x$ (score $2n$), and Right is at $q_1$ (score $2n$). The unvisited vertices partition into $V_H$ (all weight $1$, size $n$) and $V_K \setminus \{q_1\}$ (all weight $1$, size $n - 1$), with no edges between them. Moreover, $x$'s unvisited neighbors are exactly $V_H$, and $q_1$'s unvisited neighbors are exactly $V_K \setminus \{q_1\}$. Thus Left is confined to tracing a simple path in $H$ (choosing any starting vertex), and Right is confined to tracing a simple path in the clique $K_n \setminus \{q_1\}$.
   - **($\Leftarrow$) Suppose $H$ has a Hamiltonian path $(v_1, \dots, v_n)$.** Left commits to moving to $v_1, v_2, \dots, v_n$ on Left's next $n$ turns. After Left's $r$-th move in $V_H$ ($1 \le r \le n$), Left's score is $2n + r$ while Right has made $r - 1$ moves in $V_K \setminus \{q_1\}$ and has score $2n + r - 1$. So if Right ever runs out of moves on Right's $r$-th turn (in particular at $r = n$, when all $n - 1$ vertices of $V_K \setminus \{q_1\}$ are exhausted), the game ends with Left at $2n + r > 2n + r - 1$ for Right. Left is never stuck on turns $1, \dots, n$. Thus Left wins.
   - **($\Rightarrow$) Suppose $H$ has no Hamiltonian path.** Right follows any fixed ordering $(u_1, \dots, u_{n-1})$ of the clique $K_n \setminus \{q_1\}$. Since $H$ has no Hamiltonian path, any simple path $(v_1, \dots, v_k)$ traced by Left in $V_H$ satisfies $k \le n - 1$. Right therefore always has an unvisited neighbor $u_r$ available after Left's $r$-th move ($1 \le r \le k \le n - 1$), achieving score $2n + r$ matching Left's score $2n + r$. When Left runs out of unvisited neighbors on Left's $(k+1)$-th turn, the game ends in a tie ($2n + k$ to $2n + k$). Thus Left does not win. $\square$

---

## Part 2: Cubic Graphs (Weights in $\{1, 2\}$)

We reduce from **Hamiltonian Cycle** on **3-connected cubic** simple graphs (NP-complete; Garey–Johnson–Tarjan 1976, *SIAM J. Comput.* 5(4):704–714; in particular $H$ is 2-edge-connected). Let $H = (V_H, E_H)$ be a 3-connected cubic simple graph on $n = |V_H|$ vertices (note $n$ is even since $3n = 2|E_H|$). If $n < 8$, decide whether $H$ is Hamiltonian in $O(1)$ time and output the construction below applied to the cube graph $Q_3$ ($n = 8$, Hamiltonian) or the Petersen graph ($n = 10$, non-Hamiltonian). Hence assume $n = 2k$ with $k \ge 4$.

### Construction of $G_B(H)$

Pick any vertex $u \in V_H$ and two distinct neighbors $a, b \in N_H(u)$; let $e_1 = ua$ and $e_2 = ub$. (Every Hamiltonian cycle in $H$ uses exactly two of the three edges incident to $u$, so $H$ has a Hamiltonian cycle if and only if $H$ has a Hamiltonian cycle using $e_1$ or using $e_2$ — equivalently, $H - e_1$ has a Hamiltonian path from $u$ to $a$, or $H - e_2$ has a Hamiltonian path from $u$ to $b$.)

Define a **5-vertex end-cap gadget** $D_5$ on vertices $\{z, x, y, p, q\}$ with edges
$$\{zx, zy, xp, xq, yp, yq, pq\}.$$
Notice $\deg_{D_5}(z) = 2$ and $\deg_{D_5}(x) = \deg_{D_5}(y) = \deg_{D_5}(p) = \deg_{D_5}(q) = 3$. Moreover, $D_5$ admits the Hamiltonian path $z \to x \to p \to q \to y$ of length $5$ starting at $z$.

Define a **$(2k + 4)$-vertex ladder-cap gadget** $Q$ on vertices $\{u_1, \dots, u_k, v_1, \dots, v_k, d_{Q1}, d_{Q2}, x_Q, y_Q\}$ with edges:
- ladder paths $u_i u_{i+1}$ and $v_i v_{i+1}$ for $1 \le i \le k - 1$, and rungs $u_i v_i$ for $1 \le i \le k$;
- diamond $d_{Q1} x_Q, d_{Q1} y_Q, d_{Q2} x_Q, d_{Q2} y_Q, x_Q y_Q$, attached by edges $u_k d_{Q1}$ and $v_k d_{Q2}$.

Notice $\deg_Q(u_1) = \deg_Q(v_1) = 2$, and every other vertex of $Q$ has degree $3$ (since $k \ge 4$, $Q$ is simple). Moreover, $Q$ admits the Hamiltonian path
$$P_Q:\quad u_1 \to u_2 \to \dots \to u_k \to d_{Q1} \to x_Q \to y_Q \to d_{Q2} \to v_k \to v_{k-1} \to \dots \to v_1$$
visiting all $2k + 4 = n + 4$ vertices of $Q$.

Now construct $G_B(H)$ on $|V(G_B)| = 2(n + 5) + (n + 4) + 2 = 3n + 16$ vertices as the disjoint union of:
- $H^{(1)} = H - e_1$ (copy 1, vertices $v^{(1)}$), plus a copy $D_5^{(1)}$ attached by the single bridge edge $a^{(1)} z^{(1)}$;
- $H^{(2)} = H - e_2$ (copy 2, vertices $v^{(2)}$), plus a copy $D_5^{(2)}$ attached by the single bridge edge $b^{(2)} z^{(2)}$;
- $Q$;
- starting vertices $L, R$ (unnumbered), with edges $LR$, $Lu^{(1)}$, $Lu^{(2)}$, $Ru_1$, $Rv_1$.

Assign weights $w \in \{1, 2\}$ as follows:
- $w(v) = 2$ for every $v \in V(H^{(1)}) \cup V(H^{(2)})$;
- $w(v) = 1$ for every $v \in V(D_5^{(1)}) \cup V(D_5^{(2)})$;
- $w(v_1) = w(v_2) = w(v_3) = w(v_4) = 1$ (valid since $k \ge 4$), and $w(v) = 2$ for all other $2k = n$ vertices of $Q$.

### Lemma 2.1 ($G_B$ is finite, simple, connected, and cubic)

*Proof.* Each constituent is simple and no parallel edges or loops are added. Since $H$ is 3-connected (hence 2-edge-connected), both $H - e_1$ and $H - e_2$ are connected, so $H^{(1)} \cup D_5^{(1)}$ and $H^{(2)} \cup D_5^{(2)}$ are connected and joined to $L$, which is joined to $R$, which is joined to the connected gadget $Q$. Thus $G_B(H)$ is connected.

Degree check:
- $L$: neighbors $\{u^{(1)}, u^{(2)}, R\}$ (degree $3$).
- $R$: neighbors $\{L, u_1, v_1\}$ (degree $3$).
- In $H^{(1)} \cup D_5^{(1)}$: $u^{(1)}$ has $2$ edges in $H - e_1$ plus $L$ (degree $3$); $a^{(1)}$ has $2$ edges in $H - e_1$ plus $z^{(1)}$ (degree $3$); $z^{(1)}$ has $2$ edges in $D_5^{(1)}$ plus $a^{(1)}$ (degree $3$); all other vertices keep degree $3$. Identically for $H^{(2)} \cup D_5^{(2)}$.
- In $Q$: $u_1$ and $v_1$ each have $2$ edges in $Q$ plus $R$ (degree $3$); all other vertices of $Q$ have degree $3$.

Thus $G_B(H)$ is simple, connected, cubic, and constructible in polynomial time with weights in $\{1, 2\}$. $\square$

### Lemma 2.2 (Correctness of $G_B$)

Left can win moving first on $G_B(H)$ if and only if $H$ contains a Hamiltonian cycle.

*Proof.* Initially $\{L, R\}$ are visited, so the edge $LR$ is unusable and the unvisited graph splits into three disconnected components: $C_1 = H^{(1)} \cup D_5^{(1)}$ (entered only at $u^{(1)}$), $C_2 = H^{(2)} \cup D_5^{(2)}$ (entered only at $u^{(2)}$), and $Q$ (entered only at $u_1$ or $v_1$). Thus Left picks $i \in \{1, 2\}$ on Turn 1 and traces a simple path inside $C_i$ starting at $u^{(i)}$; simultaneously, Right traces a simple path inside $Q$ starting at $u_1$ or $v_1$.

Let $P_L$ be any simple path in $C_i$ starting at $u^{(i)}$ that visits $t_H$ vertices of $H^{(i)}$ and $t_D$ vertices of $D_5^{(i)}$, so $|P_L| = t = t_H + t_D$ and Left's score is $f(t_H, t_D) = 2t_H + t_D$. Note $1 \le t_H \le n$ and $0 \le t_D \le 5$. Because $D_5^{(i)}$ has only $5$ vertices and is joined to $H^{(i)}$ by a single bridge ($a^{(i)} z^{(i)}$ for $i=1$, $b^{(i)} z^{(i)}$ for $i=2$), we can have $(t_H, t_D) = (n, 5)$ **only if** $P_L$ first visits all $n$ vertices of $H^{(i)}$ from $u^{(i)}$ to $a^{(i)}$ (resp. $b^{(i)}$) and then crosses the bridge into $D_5^{(i)}$ — i.e., only if $H$ has a Hamiltonian cycle containing $e_i$.

- **($\Leftarrow$) Suppose $H$ has a Hamiltonian cycle.** It uses at least one of $e_1, e_2$, say $e_i$. Then $H - e_i$ has a Hamiltonian path from $u^{(i)}$ to $a^{(i)}$ (resp. $b^{(i)}$). Concatenating it with the bridge into $z^{(i)}$ and the path $z^{(i)} \to x^{(i)} \to p^{(i)} \to q^{(i)} \to y^{(i)}$ gives a simple path $P_L$ in $C_i$ starting at $u^{(i)}$ of length $n + 5$ whose first $n$ vertices have weight $2$ and whose last $5$ vertices have weight $1$. Left commits to following $P_L$.
  Suppose the game ends on Right's $(r+1)$-th turn (after Left's $(r+1)$-th move and Right's $r$-th move, for some $0 \le r \le n + 4$; Left is never stuck on turns $1, \dots, n+5$ since $|P_L| = n+5$, and Right can make at most $|V(Q)| = n+4$ moves):
  - If $r + 1 \le n$, then Left's score is $2(r+1) = 2r + 2$, whereas Right has visited $r$ vertices of weight at most $2$, scoring at most $2r < 2r + 2$.
  - If $n + 1 \le r + 1 \le n + 5$ (so $n \le r \le n + 4$), then Left's score is $2n + (r + 1 - n) = n + r + 1$, whereas $Q$ has only $n$ vertices of weight $2$ (all remaining vertices have weight $1$), so Right's $r$ moves score at most $2n + (r - n) = n + r < n + r + 1$.
  In every case Left strictly wins (even if Right terminates early).

- **($\Rightarrow$) Suppose $H$ has no Hamiltonian cycle.** Then neither $e_1$ nor $e_2$ lies in a Hamiltonian cycle, so no simple path $P_L$ in $C_1$ or $C_2$ starting at $u^{(i)}$ can achieve $(t_H, t_D) = (n, 5)$. Right commits to following the Hamiltonian path $P_Q$ of $Q$ starting at $u_1$. Because the last $4$ vertices of $P_Q$ are $v_4, v_3, v_2, v_1$ (the four weight-$1$ vertices) and the first $n$ vertices of $P_Q$ all have weight $2$, after Right's $t$-th move ($1 \le t \le n + 4$) Right's score is
  $$g(t) = \begin{cases} 2t & \text{if } 1 \le t \le n, \\ n + t & \text{if } n + 1 \le t \le n + 4. \end{cases}$$
  Since $|P_L| \le n + 4$, Right is never stuck before Left runs out of moves. Hence the game ends on Left's $(t+1)$-th turn after both players have made $t = t_H + t_D \le n + 4$ moves, with Left scoring $f(t_H, t_D) = 2t_H + t_D$ and Right scoring $g(t)$:
  - If $t \le n$: $g(t) = 2t = 2t_H + 2t_D \ge 2t_H + t_D = f(t_H, t_D)$.
  - If $n + 1 \le t \le n + 4$: $g(t) = n + t = n + t_H + t_D \ge 2t_H + t_D = f(t_H, t_D)$, since $t_H \le n$.
  In every case $f(t_H, t_D) \le g(t)$, so Left cannot win. $\square$
