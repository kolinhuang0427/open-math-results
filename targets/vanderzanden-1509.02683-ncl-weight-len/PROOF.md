# Proof: Unbounded C2E, Bounded C2E, and Unbounded C2C NCL Remain $\mathsf{W}[1]$-Hard Parameterized by $l + W_{\max}$

Resolves the open problem in Tom C. van der Zanden, *"Parameterized Complexity of Graph Constraint Logic"*, `arXiv:1509.02683v1` (IPEC 2015), §4 (`arxiv-versie.tex` L850):

> "We note that hardness is in the strong sense, since the weights of the edges and vertices are polynomial in the input size. However, the problems may become fixed parameter tractable if we include the maximum weight of an edge or vertex as parameter. This is an open problem."

**Theorem.** Unbounded C2E, bounded C2E (`bC2E`), and unbounded C2C `Nondeterministic Constraint Logic` are all $\mathsf{W}[1]$-hard when parameterized jointly by the solution length $l$ and the maximum edge or vertex weight $W_{\max} = \max\{\max_e w(e),\, \max_v W(v)\}$ (even on simple constraint graphs). In particular, none of these problems is in $\mathsf{FPT}$ parameterized by $l + W_{\max}$ unless $\mathsf{FPT} = \mathsf{W}[1]$.

*(Scope note: here $W_{\max}$ is part of the parameter, i.e., bounded by a computable function of $k$ — specifically $W_{\max} = k(k - 1)$ — directly matching the quoted question of parameterizing by $l + W_{\max}$. We do not settle the strictly stronger question where $W_{\max}$ is a fixed constant independent of $l$.)*

---

## Proof for Unbounded C2E and Bounded C2E

We give a parameterized reduction from **`k`-Clique** (which is $\mathsf{W}[1]$-complete, Downey–Fellows 1995). Let $(G = (V, E), k)$ be an instance of `k`-Clique. We may assume $k \ge 3$ (otherwise solve in polynomial time and output a trivial constant-size YES/NO instance). Write $n = |V|$ and $m = |E|$.

### Construction of $(G', C_1, e^*, l)$

Construct a simple undirected graph $G'$ with nonnegative integer vertex weights (minimum inflows) $W(x)$, positive integer edge weights $w(e)$, and initial orientation $C_1$ (written $\mathrm{tail} \to \mathrm{head}$) as follows:

- **Vertices and minimum inflows:**
  - `sink`: $W(\mathrm{sink}) = 0$.
  - `T`: $W(T) = k(k - 1)$.
  - For each $v \in V$: a vertex $v$ with $W(v) = k - 1$.
  - For each $e = \{u, v\} \in E$: a vertex $v_e$ with $W(v_e) = 2$.
  - `S`: $W(S) = 0$.
- **Edges, weights, and initial orientation $C_1$:**
  - Target edge $e^* = (\mathrm{sink} \to T)$ of weight $k(k - 1)$.
  - For each $v \in V$: an edge $(T \to v)$ of weight $k - 1$.
  - For each $e = \{u, v\} \in E$: two edges $(u \to v_e)$ and $(v \to v_e)$, each of weight $1$.
  - For each $e \in E$: an edge $(v_e \to S)$ of weight $2$.
- **Length bound:**
  $$l := 1 + k + k(k - 1) + \binom{k}{2} = \frac{3k^2 - k + 2}{2}.$$

Clearly $G'$ is a simple graph (no self-loops, no parallel edges) with $|V(G')| = 3 + n + m$ and $|E(G')| = 1 + n + 3m$, constructible in time $O(n + m)$. The maximum edge weight and maximum vertex weight both satisfy
$$W_{\max} = \max\{0, 1, 2, k - 1, k(k - 1)\} = k(k - 1)$$
(since $k \ge 3 \implies k(k - 1) \ge 6 > k - 1 \ge 2$). Thus the combined parameter $l + W_{\max} = \frac{5}{2}k^2 - \frac{3}{2}k + 1$ depends only on $k$.

*(Remark: if strictly positive vertex minimum inflows are desired, attach a single dummy edge of weight $1$ pointing into `S` and set $W(S) = 1$, and similarly for `sink`, without changing $W_{\max}$, $l$, or any legal move.)*

### Validity of $C_1$

In $C_1$, the incoming weights are:
- $\mathrm{in}_{C_1}(\mathrm{sink}) = 0 = W(\mathrm{sink})$;
- $\mathrm{in}_{C_1}(T) = k(k - 1) = W(T)$ (from $e^*$);
- $\mathrm{in}_{C_1}(v) = k - 1 = W(v)$ for each $v \in V$ (from $T \to v$);
- $\mathrm{in}_{C_1}(v_e) = 1 + 1 = 2 = W(v_e)$ for each $e = \{u, v\} \in E$ (from $u \to v_e$ and $v \to v_e$);
- $\mathrm{in}_{C_1}(S) = 2m \ge 0 = W(S)$ (from all $v_e \to S$).

Hence $C_1$ is a legal configuration.

### ($\Rightarrow$) Completeness

Suppose $G$ contains a $k$-clique $K \subseteq V$, with $|K| = k$ and edge set $E(K) = \{\{u, v\} \in E : u, v \in K\}$ of size $\binom{k}{2}$. Perform the following four phases of edge reversals, reversing each edge at most once:

1. **Phase 1 ($\binom{k}{2}$ moves):** For each $e \in E(K)$, reverse $(v_e \to S)$ to $(S \to v_e)$. This is legal because $W(S) = 0$. After Phase 1, each $v_e$ ($e \in E(K)$) has inflow $2 + 2 = 4$.
2. **Phase 2 ($2\binom{k}{2} = k(k - 1)$ moves):** For each $e = \{u, v\} \in E(K)$, reverse $(u \to v_e)$ to $(v_e \to u)$ and $(v \to v_e)$ to $(v_e \to v)$. Each reversal decreases $\mathrm{in}(v_e)$ by $1$, so $\mathrm{in}(v_e)$ moves $4 \to 3 \to 2 = W(v_e)$ and stays legal. Since every $v \in K$ is incident to exactly $k - 1$ edges of $E(K)$, after Phase 2 each $v \in K$ has inflow $(k - 1) + (k - 1) = 2(k - 1)$.
3. **Phase 3 ($k$ moves):** For each $v \in K$, reverse $(T \to v)$ to $(v \to T)$. This is legal because $\mathrm{in}(v)$ drops from $2(k - 1)$ to $k - 1 = W(v)$. After Phase 3, $\mathrm{in}(T) = k(k - 1) + k(k - 1) = 2k(k - 1)$.
4. **Phase 4 ($1$ move):** Reverse $e^* = (\mathrm{sink} \to T)$ to $(T \to \mathrm{sink})$. This is legal because $\mathrm{in}(T)$ drops from $2k(k - 1)$ to $k(k - 1) = W(T)$.

The total number of reversals is $\binom{k}{2} + k(k - 1) + k + 1 = l$, and each edge is reversed at most once. Thus $(G', C_1, e^*, l)$ is a YES-instance of both bounded and unbounded C2E NCL.

### ($\Leftarrow$) Soundness

Suppose there is a legal sequence of at most $l$ edge reversals in $G'$ starting from $C_1$ that reverses $e^*$ (bounded or unbounded). Let $C^*$ be a legal configuration in this sequence in which $e^*$ is oriented $(T \to \mathrm{sink})$ (reached in at most $l$ moves from $C_1$). Define:
- $A := \{v \in V : (v \to T) \in C^*\}$,
- $D := \{(u, e) : u \in e \in E,\; (v_e \to u) \in C^*\}$,
- $F := \{e \in E : (S \to v_e) \in C^*\}$.

Since each move reverses one edge, the number of moves from $C_1$ to $C^*$ is at least the Hamming distance between $C_1$ and $C^*$, which equals $1 + |A| + |D| + |F|$. Hence
$$1 + |A| + |D| + |F| \le l = 1 + k + k(k - 1) + \binom{k}{2}. \tag{1}$$

Now apply the minimum-inflow constraints in the legal configuration $C^*$:
1. **At $T$:** Since $e^* = (T \to \mathrm{sink}) \in C^*$, the only edges entering $T$ in $C^*$ are $\{(v \to T) : v \in A\}$, each of weight $k - 1$. Thus $|A|(k - 1) \ge W(T) = k(k - 1)$. Since $k \ge 3$ ($k - 1 > 0$),
   $$|A| \ge k. \tag{2}$$
2. **At each $v \in A$:** Since $(v \to T) \in C^*$, the only edges entering $v$ in $C^*$ are $\{(v_e \to v) : (v, e) \in D\}$, each of weight $1$. Thus $|\{e \in E : (v, e) \in D\}| \ge W(v) = k - 1$ for every $v \in A$. Summing over $v \in A$ gives
   $$|D| \ge \sum_{v \in A} |\{e \in E : (v, e) \in D\}| \ge |A|(k - 1) \ge k(k - 1). \tag{3}$$
3. **At each $e = \{u, v\} \in E$:** Suppose at least one of $(u, e), (v, e)$ belongs to $D$. Then at most one of the two weight-$1$ edges incident to $v_e$ points into $v_e$ in $C^*$. Since $W(v_e) = 2$, the remaining weight-$2$ edge $(v_e, S)$ must be oriented $(S \to v_e)$ in $C^*$, i.e., $e \in F$. Therefore every $(u, e) \in D$ satisfies $e \in F$. Because each edge $e \in F$ has exactly $2$ endpoints,
   $$|D| \le 2|F|, \qquad\text{so}\qquad |F| \ge \frac{|D|}{2} \ge \frac{k(k - 1)}{2} = \binom{k}{2}. \tag{4}$$

Combining (2), (3), and (4) yields
$$1 + |A| + |D| + |F| \ge 1 + k + k(k - 1) + \binom{k}{2} = l.$$
Together with (1), every inequality in (2), (3), and (4) must hold with equality:
- $|A| = k$,
- $|D| = k(k - 1) = \sum_{v \in A} |\{e \in E : (v, e) \in D\}|$, so every $(u, e) \in D$ has $u \in A$,
- $|F| = \binom{k}{2}$ and $|D| = 2|F|$, so since every $(u, e) \in D$ has $e \in F$ and each $e \in F$ has $2$ endpoints, **both** endpoints of every $e \in F$ belong to $D$, and hence to $A$.

Therefore $F \subseteq \{\{u, v\} \in E : u, v \in A\}$. Since $|A| = k$ and $|F| = \binom{k}{2}$, $A$ is a $k$-clique in $G$. $\square$

---

## Proof for Unbounded C2C

Modify the construction above (with $M := \binom{k}{2} = k(k - 1)/2$, an integer) by removing `sink` and replacing it with a $4$-vertex simple **latch gadget** on $\{L_A, L_T, L_B, L_E\}$ with minimum inflows
$$W(L_A) = 2M, \qquad W(L_T) = 2M, \qquad W(L_B) = 2M, \qquad W(L_E) = M,$$
edge $L = (L_A \to T)$ of weight $2M = k(k - 1)$ (replacing $e^*$), and five internal latch edges:
$$e_1 = (L_A, L_T)\text{ wt }2M, \quad e_2 = (L_B, L_A)\text{ wt }2M, \quad a = (L_T, L_B)\text{ wt }M, \quad e_3 = (L_T, L_E)\text{ wt }M, \quad e_4 = (L_E, L_B)\text{ wt }M.$$

Let $H_0 := G' \setminus \{\mathrm{sink}\}$, so $E(G_{\mathrm{C2C}}) = E(H_0) \cup \{L\} \cup \Lambda$ where $\Lambda := \{e_1, e_2, a, e_3, e_4\}$.
- In the **initial configuration** $C_1$: keep the same orientations on $E(H_0)$, orient $L$ as $(L_A \to T)$, and orient $\Lambda$ as
  $$e_1: L_A \to L_T, \quad e_2: L_B \to L_A, \quad a: L_T \to L_B, \quad e_3: L_T \to L_E, \quad e_4: L_E \to L_B.$$
  Initial inflows in the latch: $\mathrm{in}(L_A) = 2M$ ($e_2$), $\mathrm{in}(L_T) = 2M$ ($e_1$), $\mathrm{in}(L_B) = 2M$ ($a, e_4$), $\mathrm{in}(L_E) = M$ ($e_3$). All meet their minimums.
- In the **goal configuration** $C_2$: keep $E(H_0) \cup \{L\}$ identical to $C_1$, and reverse all five edges of $\Lambda$:
  $$e_1: L_T \to L_A, \quad e_2: L_A \to L_B, \quad a: L_B \to L_T, \quad e_3: L_E \to L_T, \quad e_4: L_B \to L_E.$$
  Goal inflows in the latch: $\mathrm{in}(L_A) = 2M$ ($e_1$), $\mathrm{in}(L_T) = 2M$ ($a, e_3$), $\mathrm{in}(L_B) = 2M$ ($e_2$), $\mathrm{in}(L_E) = M$ ($e_4$). All meet their minimums.
- **Length bound:** $l' := 2l + 5 = 3k^2 - k + 7$. Still $W_{\max} = 2M = k(k - 1)$, $|V| = 6 + n + m$, $|E| = 6 + n + 3m$, and the graph is simple.

### ($\Rightarrow$) Completeness
If $G$ has a $k$-clique $K$, let $\sigma$ be the $l$-move sequence from the C2E proof (with $L$ playing the role of $e^*$). Execute $\sigma$ (ending with $L: T \to L_A$, so $\mathrm{in}(L_A) = 4M$), then reverse in order:
1. $e_2$ ($L_A: 4M \to 2M$, $L_B: 2M \to 4M$),
2. $a$ ($L_B: 4M \to 3M$, $L_T: 2M \to 3M$),
3. $e_4$ ($L_B: 3M \to 2M$, $L_E: M \to 2M$),
4. $e_3$ ($L_E: 2M \to M$, $L_T: 3M \to 4M$),
5. $e_1$ ($L_T: 4M \to 2M$, $L_A: 2M \to 4M$),

and finally execute the reverse sequence $\sigma^{\mathrm{rev}}$ (starting by flipping $L$ back to $L_A \to T$, leaving $\mathrm{in}(L_A) = 2M$ from $e_1$, and returning every edge of $E(H_0)$ to its $C_1$ orientation). All moves are legal and total length is $l + 5 + l = 2l + 5 = l'$.

### ($\Leftarrow$) Soundness
Suppose a legal sequence of $N \le 2l + 5$ reversals transforms $C_1$ into $C_2$. Observe that when the latch edges $\Lambda$ are in their $C_1$ orientation and $L$ points $(L_A \to T)$, **no** edge of $\Lambda$ can legally reverse: reversing $e_1$ drops $\mathrm{in}(L_T)$ to $0$, reversing $e_2$ drops $\mathrm{in}(L_A)$ to $0$, reversing $a$ or $e_4$ drops $\mathrm{in}(L_B)$ to $M$, and reversing $e_3$ drops $\mathrm{in}(L_E)$ to $0$.

Since all five edges of $\Lambda$ differ between $C_1$ and $C_2$, at least one step reverses an edge of $\Lambda$; let $t_{\mathrm{first}}$ be the earliest such step. Immediately before $t_{\mathrm{first}}$, the latch is in its $C_1$ orientation, so $L$ must be oriented $(T \to L_A)$ at step $t_0 := t_{\mathrm{first}} - 1$. Let $C^*$ be the legal configuration at step $t_0$, and let $X \subseteq E(H_0) \cup \{L\}$ be the set of edges whose orientation in $C^*$ differs from $C_1$. Since $L = (T \to L_A) \in C^*$, the exact same inequalities (2)–(4) from the C2E soundness proof give $|X| \ge l$.

Every edge of $X$ must flip at least once during steps $\{1, \dots, t_0\}$ (moving from $C_1$ to $C^*$) and at least once during steps $\{t_0 + 1, \dots, N\}$ (returning from $C^*$ to $C_2$, which equals $C_1$ on $E(H_0) \cup \{L\}$). Moreover, all $5$ edges of $\Lambda$ (disjoint from $E(H_0) \cup \{L\}$) must flip at least once. Thus
$$2l + 5 \ge N \ge |X| + |X| + 5 \ge 2l + 5,$$
forcing $|X| = l$ and $1 + |A| + |D| + |F| = l$. By the equality case of the C2E soundness proof, $A$ is a $k$-clique in $G$. $\square$

---

## Mechanical Verification

Executed via pure stdlib, zero-float script `verify.py` (`.venv/bin/python -B -W error -u targets/vanderzanden-1509.02683-ncl-weight-len/verify.py`):
- Exhaustively confirms the $4$-vertex scaled latch is completely frozen when locked in both $C_1$ and $C_2$ for $k = 3, \dots, 8$.
- Simulates every move of the C2E/bC2E ($l$ moves, each edge flipped at most once) and C2C ($2l + 5$ moves) sequences on $K_3, K_4 - e, \text{bull-like}, K_4, K_5, K_6 - e$, verifying simplicity, $W_{\max} = k(k-1)$, and all inflow invariants at every step.
- Verifies 0 legal orientations $C^*$ within Hamming distance $l$ on NO-instances $P_3, C_4, C_5, K_{1,3}, K_{3,3}$ ($k=3$) and $K_4 - e, K_{2,3}+e$ ($k=4$).
- Runs an exact unpruned BFS on $K_3$ (finds minimum depth `13 = l`) and $P_3$ (confirms no solution within depth `13`).

## What Is Not Established

- Does not determine the complexity when $W_{\max}$ is a fixed constant independent of $l$ (e.g., $W_{\max} = 2$ with parameter $l$ alone).
- Internal verification and auditing are not external peer review.
