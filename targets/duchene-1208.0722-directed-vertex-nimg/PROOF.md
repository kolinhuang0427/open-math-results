# `PSPACE`-Completeness of Directed `Vertex NimG`

**Target:** Duchêne–Renault (`arXiv:1208.0722v1` / *Theoretical Computer Science* 516 (2014), pp. 20–27), §2 Remark (`v6.tex` L135–137).

## Main Theorem

Stockman's **Directed `Vertex NimG`** (normal play, remove-then-move, vertices of weight $0$ are never removed, and a player who must move from a vertex of weight $0$ or out-degree $0$ loses) is:
1. **`PSPACE`-complete** when all initial weights are bounded by any fixed constant $c \ge 1$ — indeed, even when $w(v) = 1$ for every vertex $v \in V$ and the input digraph $G$ is **strongly connected and oriented** (no self-loops and no antiparallel arcs / directed $2$-cycles).
2. **`PSPACE`-hard** for arbitrary unbounded (binary-encoded) weights $w : V \to \mathbb{Z}_{\ge 0}$, even on strongly connected oriented digraphs.

*(Remark: Under the alternate convention that forbids moving onto a weight-$0$ vertex, $w \equiv 1$ coincides immediately with `Directed Vertex Geography`, which is `PSPACE`-complete by Lichtenstein–Sipser 1980.)*

---

## Proof

### 1. Membership in `PSPACE` (Bounded Weights)

For any fixed constant $c \ge 1$ and any input $(G, w, s)$ with $0 \le w(v) \le c$ for all $v \in V$, every legal move strictly decreases $\sum_{v \in V} w(v) \le c |V|$. Thus every play has length at most $c|V|$ and each position has at most $c |V|$ legal moves (choose a new weight $k \in \{0, \dots, w(u)-1\}$ and an out-neighbor $v$). A recursive minimax traversal stores at most $c |V|$ active positions along a root-to-leaf path, running in polynomial space.

### 2. Polynomial-Time Reduction from `TQBF` ($w \equiv 1$, Strongly Connected, Oriented)

Consider an instance of `TQBF` in prenex CNF:
$$\Phi = Q_0 x_0\, Q_1 x_1 \cdots Q_{n-1} x_{n-1}\;\bigwedge_{j=0}^{m-1} C_j.$$
By standard polynomial-time normalization:
- Ensure quantifiers strictly alternate starting with $\exists$ and ending with $\forall$ (introducing dummy unused variables if needed), so $n = 2k \ge 2$ is even, $Q_i = \exists$ for even $i$, and $Q_i = \forall$ for odd $i$.
- If $m = 0$ ($\Phi$ is true), output the directed $3$-cycle $C_3$ with $w \equiv 1$ (from $v_0$: $P_1$ moves $v_0 \to v_1$, $P_2$ moves $v_1 \to v_2$, $P_1$ moves $v_2 \to v_0$ where $w(v_0) = 0$, so $P_1$ wins).
- If some clause $C_j$ is empty ($\Phi$ is false), output the directed $4$-cycle $C_4$ with $w \equiv 1$ ($P_1 \to v_1$, $P_2 \to v_2$, $P_1 \to v_3$, $P_2 \to v_0$ where $w(v_0) = 0$, so $P_1$ loses).
- Otherwise, $m \ge 1$ and every clause $C_j$ is a nonempty disjunction of literals over $\{x_0, \dots, x_{n-1}\}$. (Without loss of generality we may assume no clause is tautological, though the proof works verbatim even if a clause contains both $x_i$ and $\neg x_i$!)

Construct a directed graph $G = (V, E)$ with constant initial weight $w(v) := 1$ for all $v \in V$ and starting vertex $s := a_0$:

- **Global vertices:** $c$, $c'$, and $\mathrm{RET}$, with arcs $c \to c'$ and $\mathrm{RET} \to a_0$.
- **Variable gadgets** (for each $i \in \{0, \dots, n - 1\}$; write $a_n := c$):
  Nine vertices $a_i, t_i, f_i, d_i, e_i, p_i, q_i, r_i, s_i$, with arcs:
  - Branching & advance: $a_i \to t_i,\; a_i \to f_i,\; t_i \to d_i,\; d_i \to a_{i+1},\; f_i \to e_i,\; e_i \to a_{i+1}$.
  - Oriented $6$-cycle (literal enforcement): $t_i \to p_i \to q_i \to f_i \to r_i \to s_i \to t_i$.
  - Return arcs: $t_i \to \mathrm{RET},\; f_i \to \mathrm{RET}$.
- **Clause gadgets** (for each $j \in \{0, \dots, m - 1\}$):
  One vertex $C_j$, with arc $c' \to C_j$, plus arcs:
  - $C_j \to t_i$ for each positive literal $x_i \in C_j$;
  - $C_j \to f_i$ for each negative literal $\neg x_i \in C_j$.

Clearly $|V| = 9n + m + 3$ and $|E| \le 14n + 2 + m + \sum_j |C_j|$ (polynomial time and linear size). Note that every vertex has out-degree at least $1$, so a player loses exclusively by starting their turn at a vertex of weight $0$. Also note that in a $w \equiv 1$ game, every move sets the departed vertex's weight from $1$ to $0$ permanently.

### 3. Structural Properties of $G$

1. **Oriented (no self-loops or $2$-cycles):** All arcs are between distinct named vertices. Every pair of vertices appears in at most one orientation:
   - The variable-gadget arcs $a_i \to \{t_i, f_i\} \to \{d_i, e_i\} \to a_{i+1}$ advance in topological order $a_i < \{t_i, f_i\} < \{d_i, e_i\} < a_{i+1}$.
   - Each $6$-cycle $t_i \to p_i \to q_i \to f_i \to r_i \to s_i \to t_i$ uses distinct vertices $p_i, q_i, r_i, s_i$ and only the single pair $\{t_i, f_i\}$ already linked via $a_i$ and $a_{i+1}$ (neither $t_i \to f_i$ nor $f_i \to t_i$ is present).
   - $\mathrm{RET}$ has out-neighbor $a_0$ only, and in-neighbors $\{t_i, f_i\}$; $a_0$ has out-neighbors $\{t_0, f_0\}$, and neither $t_0 \to a_0$ nor $f_0 \to a_0$ is present.
   - Clause arcs go strictly $c \to c' \to C_j \to \{t_i, f_i\}$, and no arc leaves any variable gadget to $c'$ or any $C_j$ (only $d_{n-1}, e_{n-1} \to c$).
   Hence $G$ is a simple oriented digraph (and $C_3, C_4$ are simple oriented digraphs as well).

2. **Strongly connected:**
   - *Forward reachability from $a_0$:* Walking the spine $a_0 \to t_0 \to d_0 \to a_1 \to \dots \to a_{n-1} \to t_{n-1} \to d_{n-1} \to c \to c' \to C_j$ reaches all $a_i$, $c$, $c'$, and $C_j$. From each $a_i$ we reach $t_i, f_i$ and hence $d_i, e_i$ and the entire $6$-cycle $\{p_i, q_i, r_i, s_i\}$. From $t_0$ we reach $\mathrm{RET}$.
   - *Backward reachability to $a_0$:* $\mathrm{RET} \to a_0$; every $t_i, f_i \to \mathrm{RET} \to a_0$; every $p_i, q_i$ reaches $f_i \to \mathrm{RET} \to a_0$; every $r_i, s_i$ reaches $t_i \to \mathrm{RET} \to a_0$; every $a_i$ reaches $t_i$; every $C_j$ is nonempty so it reaches some $t_i$ or $f_i$; $c, c'$ reach $C_0$ (as $m \ge 1$); and every $d_i, e_i$ reaches $a_{i+1}$ and by backward induction reaches $c$ (or directly $t_{i+1}$).
   Hence $G$ is strongly connected. (Note this holds even if some variable $x_i$ never appears in any clause!)

### 4. Correctness: First Player Wins $(G, \mathbf{1}, a_0) \iff \Phi$ Is True

Call the first player $\exists$ (Player $1$) and the second player $\forall$ (Player $2$).

**Claim 1 (Suicide moves).**
1. *In any position where $w(a_0) = 0$ and $w(\mathrm{RET}) = 1$, taking an arc $u \to \mathrm{RET}$ loses immediately.*
   *Proof:* The opponent starts at $\mathrm{RET}$ (weight $1$) and moves $\mathrm{RET} \to a_0$ (weight $0$), winning immediately.
2. *In any position where the token sits at $t_i$ (with $w(t_i) = 1$) and $f_i, p_i, q_i, r_i, s_i$ all have weight $1$, taking the arc $t_i \to p_i$ loses immediately (and symmetrically, from $f_i$ taking $f_i \to r_i$ loses immediately).*
   *Proof:* Let $P$ be the player taking $t_i \to p_i$ (setting $w(t_i) = 0$) and $Q$ the opponent. Since $p_i$ has unique out-neighbor $q_i$ and $q_i$ has unique out-neighbor $f_i$, the next two moves are forced: $Q$ moves $p_i \to q_i$ ($w(p_i) = 0$) and $P$ moves $q_i \to f_i$ ($w(q_i) = 0$). Now it is $Q$'s turn at $f_i$ (weight $1$), so $Q$ chooses $f_i \to r_i$ ($w(f_i) = 0$). Since $r_i$ has unique out-neighbor $s_i$ and $s_i$ has unique out-neighbor $t_i$, $P$ is forced to move $r_i \to s_i$ and $Q$ moves $s_i \to t_i$, placing $P$ at $t_i$ with $w(t_i) = 0$. Thus $P$ loses immediately. The case $f_i \to r_i$ is symmetric (replacing $(p_i, q_i, f_i, r_i, s_i, t_i)$ by $(r_i, s_i, t_i, p_i, q_i, f_i)$).

**Claim 2 (Phase 1: Variable selection).**
We show by induction on $i = 0, \dots, n$ that, as long as neither player commits an immediately losing move (Claim 1), play proceeds from $a_0$ to $a_i$ such that:
- Upon arriving at $a_i$, it is player $Q_i$'s turn (taking $Q_n := \exists$).
- For every $j < i$, exactly one of $\{t_j, f_j\}$ has weight $0$ (along with its corresponding $d_j$ or $e_j$), while the other literal vertex, its spacer ($e_j$ or $d_j$), and all of $p_j, q_j, r_j, s_j$ still have weight $1$.
- All vertices $a_0, \dots, a_{i-1}$ have weight $0$, while $a_i, \dots, a_n = c$, $c'$, all $C_j$, $\mathrm{RET}$, and all vertices of gadgets $j \ge i$ still have weight $1$.
- At $a_i$ (for $i < n$), player $Q_i$ freely chooses whether to set $w(t_i) = 0$ (assigning $x_i := \text{true}$) or $w(f_i) = 0$ (assigning $x_i := \text{false}$), and play deterministically reaches $a_{i+1}$.

*Proof.* For $i = 0$, the token starts at $a_0$ with $\exists = Q_0$ to move and all weights equal to $1$. Assume the invariant holds at $a_i$ ($0 \le i < n$) with player $P := Q_i$ to move and opponent $Q := 1 - P = Q_{i+1}$.
- $P$ moves from $a_i$ (setting $w(a_i) = 0$; in particular, from the very first move $i = 0$ onward, $w(a_0) = 0$ holds permanently!) to either $t_i$ or $f_i$. Without loss of generality assume $P$ chooses $t_i$ (assigning $x_i := \text{true}$; the choice $f_i$ is symmetric).
- At $t_i$ (weight $1$), $Q$ has out-neighbors $\{d_i, p_i, \mathrm{RET}\}$. By Claim 1(1) (since $w(a_0) = 0$ and $w(\mathrm{RET}) = 1$), $t_i \to \mathrm{RET}$ loses immediately for $Q$. By Claim 1(2) (since $f_i, p_i, q_i, r_i, s_i$ all have weight $1$), $t_i \to p_i$ loses immediately for $Q$. Thus, unless $Q$ wishes to lose immediately, $Q$ moves $t_i \to d_i$ (setting $w(t_i) = 0$).
- At $d_i$ (weight $1$), the unique out-neighbor is $a_{i+1}$, so $P$ is forced to move $d_i \to a_{i+1}$ (setting $w(d_i) = 0$).
- Now the token is at $a_{i+1}$ with player $Q = Q_{i+1}$ to move, and the weight invariant holds for $i + 1$.

Notice that at $i = n$ (since $n = 2k$ is even), play arrives at $a_n = c$ with $\exists$ to move, and $c$ has unique out-neighbor $c'$, so $\exists$ is forced to move $c \to c'$ (setting $w(c) = 0$). Then play arrives at $c'$ with $\forall$ to move, and the remaining weights correspond exactly to the chosen truth assignment $\alpha : \{x_0, \dots, x_{n-1}\} \to \{\text{true}, \text{false}\}$: for every $i$, $w(t_i) = 0 \iff \alpha(x_i) = \text{true}$, $w(f_i) = 0 \iff \alpha(x_i) = \text{false}$, and all of $p_i, q_i, r_i, s_i, \mathrm{RET}, C_0, \dots, C_{m-1}$ have weight $1$, while $w(a_0) = 0$.

**Claim 3 (Phase 2: Clause verification).**
From $c'$ (with $\forall$ to move) under the weight configuration determined by $\alpha$:
$$\exists \text{ wins } \iff \alpha \text{ satisfies } \bigwedge_{j=0}^{m-1} C_j.$$

*Proof.* At $c'$, $\forall$ chooses any clause $C_j$ ($0 \le j < m$) and moves $c' \to C_j$ (weight $1$). Now $\exists$ is at $C_j$, whose out-neighbors are the literal vertices occurring in $C_j$.
- *If $\alpha$ satisfies $\bigwedge_j C_j$:* For whichever $C_j$ player $\forall$ chooses, there is some literal $\ell \in C_j$ satisfied by $\alpha$. Its corresponding vertex $v_\ell \in \{t_i, f_i\}$ already has $w(v_\ell) = 0$. Player $\exists$ moves $C_j \to v_\ell$, forcing $\forall$ to start at $v_\ell$ with weight $0$; hence $\exists$ wins immediately.
- *If $\alpha$ falsifies $\bigwedge_j C_j$:* Player $\forall$ chooses a falsified clause $C_j$. Every literal $\ell \in C_j$ is false under $\alpha$, so its vertex $v_\ell$ has $w(v_\ell) = 1$, while its complementary literal vertex $v_{\bar{\ell}}$ has $w(v_{\bar{\ell}}) = 0$ (and $p_i, q_i, r_i, s_i$ all have weight $1$). Whichever out-neighbor $v_\ell$ player $\exists$ picks (say $v_\ell = t_i$ for a falsified positive literal $x_i$, so $w(t_i) = 1$ and $w(f_i) = 0$):
  - Player $\forall$ moves $t_i \to p_i$ (setting $w(t_i) = 0$).
  - Player $\exists$ has unique out-neighbor $q_i$, so $\exists$ moves $p_i \to q_i$.
  - Player $\forall$ has unique out-neighbor $f_i$, so $\forall$ moves $q_i \to f_i$, placing $\exists$ at $f_i$ with $w(f_i) = 0$. Thus $\exists$ loses immediately.
  (The case $v_\ell = f_i$ for a falsified negative literal $\neg x_i$ is symmetric via $f_i \to r_i \to s_i \to t_i$ with $w(t_i) = 0$.)

Combining Claims 2 and 3, an optimal strategy for $\exists$ in $(G, \mathbf{1}, a_0)$ avoids all suicide moves of Claim 1 and chooses $t_i/f_i$ at even $i$ so that, for every choice of $t_i/f_i$ by $\forall$ at odd $i$, the resulting assignment $\alpha$ satisfies $\bigwedge_j C_j$. Such a strategy exists if and only if $\Phi$ is true.

Hence Stockman's Directed `Vertex NimG` is `PSPACE`-complete for $w \equiv 1$ (and for any fixed weight bound $c \ge 1$) and `PSPACE`-hard for unbounded weights, even on strongly connected oriented digraphs. $\blacksquare$
