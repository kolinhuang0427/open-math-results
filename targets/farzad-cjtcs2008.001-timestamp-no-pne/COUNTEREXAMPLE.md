# Counterexample to Pure Nash Equilibrium Existence in Multicommodity Timestamp Games

This document proves that the multicommodity timestamp-game conjecture stated in [TARGET.md](TARGET.md) (Farzad, Olver, and Vetta, *CJTCS* 2008, Article 1, Section 2.4, p. 10) is **FALSE**. Every finite calculation below is checked by exact pure-integer arithmetic in [verify.py](verify.py).

## 1. Main Theorem

**Theorem 1.** *There exists a 2-player (2-commodity), unweighted ($w_1 = w_2 = 1$) atomic unsplittable timestamp game on a 12-vertex, 16-edge directed graph $G = (V, E)$ with homogeneous strictly increasing linear latency functions $f_e(x) = a_e x$ ($a_e \in \{2, 6\}$) and starting times $\tau_1 = \tau_2 = 0$ that has **no pure Nash equilibrium**. Moreover, in every one of the $16$ simple-path strategy profiles, the two players never arrive simultaneously at any shared edge (their arrival times differ by at least $4$), so edge priorities are strictly determined without tie-breaking.*

---

## 2. Construction of the Counterexample Instance

### 2.1 Network, Players, and Latency Functions

Define the directed graph $G = (V, E)$ on $|V| = 12$ vertices:
$$V = \{s_1, t_1, s_2, t_2\} \cup \{u_0, v_0, u_1, v_1, u_2, v_2, u_3, v_3\}.$$
There are $n = 2$ unweighted players ($w_1 = w_2 = 1$) with origin-destination pairs $(s_1, t_1)$ and $(s_2, t_2)$ and starting times $\tau_1 = \tau_2 = 0$.

The edge set $E$ consists of $|E| = 16$ directed edges partitioned into four symmetric groups of four (with indices $i \in \{0, 1, 2, 3\}$ taken modulo $4$):

| Group | Directed edges | Slope $a_e$ in $f_e(x) = a_e x$ | 1st-player cost ($x = 0$) | 2nd-player cost ($x = 1$) |
| :--- | :--- | :---: | :---: | :---: |
| **Shared ring edges** | $e_i = (u_i, v_i)$ for $i = 0, 1, 2, 3$ | $2$ | $1$ | $3$ |
| **Connector edges** | $c_i = (v_i, u_{i+1})$ for $i = 0, 1, 2, 3$ | $6$ | $3$ | $9$ |
| **Entry edges** | $(s_1, u_0),\ (s_1, u_2),\ (s_2, u_1),\ (s_2, u_3)$ | $2$ | $1$ | — (private) |
| **Exit edges** | $(v_1, t_1),\ (v_3, t_1),\ (v_2, t_2),\ (v_0, t_2)$ | $2$ | $1$ | — (private) |

Every latency function $f_e(x) = a_e x$ ($a_e \in \{2, 6\}$) is nonnegative, continuous, strictly increasing, and homogeneous linear ($f_e(0) = 0$).

### 2.2 Exact Edge Traversal Costs and Delays

Under Equation (2) of Section 2.1 (p. 5), an unweighted player $j$ ($w_j = 1$) encountering prior higher-priority flow $x = x_e^{(j)}(\mathcal{P}) \in \{0, 1\}$ on edge $e$ with $f_e(z) = a_e z$ incurs edge cost (and, since $w_j = 1$, edge traversal delay $C_{j,e}(\mathcal{P})/w_j$) equal to
$$\int_{x}^{x+1} a_e z\,dz = \frac{a_e}{2}\bigl((x+1)^2 - x^2\bigr) = \frac{a_e}{2}(2x + 1).$$
Substituting $a_e = 2$ and $a_e = 6$ gives exact integer edge traversal times:
- For $a_e = 2$ (entry, exit, and shared edges $e_i$): delay $1$ when $x = 0$, and delay $3$ when $x = 1$.
- For $a_e = 6$ (connector edges $c_i$): delay $3$ when $x = 0$, and delay $9$ when $x = 1$.

### 2.3 Rotational Symmetry

The graph and player data admit an order-4 automorphism $\rho$ acting by
$$u_i \mapsto u_{i+1},\quad v_i \mapsto v_{i+1} \pmod 4, \qquad s_1 \leftrightarrow s_2,\quad t_1 \leftrightarrow t_2.$$
Thus $\rho$ preserves all edge latencies and starting times while swapping Player 1 and Player 2; $\rho^2$ fixes each player while shifting indices by $+2 \pmod 4$.

---

## 3. Complete Enumeration of Simple Paths

**Lemma 1.** *Player 1 has exactly $4$ simple $s_1 - t_1$ paths in $G$, and Player 2 has exactly $4$ simple $s_2 - t_2$ paths in $G$.*

*Proof.* Every vertex $u_i$ has out-degree $1$ (unique outgoing edge $e_i = (u_i, v_i)$). Every vertex $v_i$ has out-degree $2$: one connector edge $c_i = (v_i, u_{i+1})$ along the directed 8-cycle
$$u_0 \xrightarrow{e_0} v_0 \xrightarrow{c_0} u_1 \xrightarrow{e_1} v_1 \xrightarrow{c_1} u_2 \xrightarrow{e_2} v_2 \xrightarrow{c_2} u_3 \xrightarrow{e_3} v_3 \xrightarrow{c_3} u_0,$$
and one exit edge to a sink of out-degree $0$ (to $t_1$ when $i \in \{1, 3\}$, and to $t_2$ when $i \in \{0, 2\}$). The sources $s_1, s_2$ have in-degree $0$ and out-degree $2$.

Consider any simple $s_1 - t_1$ path. Its first edge is either $(s_1, u_0)$ or $(s_1, u_2)$. Starting from $u_0$, the path is forced along $u_0 \to v_0 \to u_1 \to v_1$ (since $v_0$ only exits to $t_2 \neq t_1$, which has out-degree $0$). At $v_1$, the path either exits via $(v_1, t_1)$ or continues along $v_1 \to u_2 \to v_2 \to u_3 \to v_3$. At $v_3$, continuing via $c_3 = (v_3, u_0)$ would revisit $u_0$, violating simplicity, so the path must exit via $(v_3, t_1)$. By $\rho^2$-symmetry, starting from $u_2$ likewise yields exactly two simple paths. Thus Player 1's exact simple-path strategy set $\mathcal{P}_1$ consists of:

- **Short 5-edge paths:**
  $$S_1^0 = (s_1, u_0, v_0, u_1, v_1, t_1), \qquad S_1^2 = (s_1, u_2, v_2, u_3, v_3, t_1).$$
- **Long 9-edge paths:**
  $$L_1^0 = (s_1, u_0, v_0, u_1, v_1, u_2, v_2, u_3, v_3, t_1), \qquad L_1^2 = (s_1, u_2, v_2, u_3, v_3, u_0, v_0, u_1, v_1, t_1).$$

By the automorphism $\rho$, Player 2's exact simple-path strategy set $\mathcal{P}_2$ consists of:

- **Short 5-edge paths:**
  $$S_2^1 = (s_2, u_1, v_1, u_2, v_2, t_2), \qquad S_2^3 = (s_2, u_3, v_3, u_0, v_0, t_2).$$
- **Long 9-edge paths:**
  $$L_2^1 = (s_2, u_1, v_1, u_2, v_2, u_3, v_3, u_0, v_0, t_2), \qquad L_2^3 = (s_2, u_3, v_3, u_0, v_0, u_1, v_1, u_2, v_2, t_2).$$

This gives $|\mathcal{P}_1| \times |\mathcal{P}_2| = 16$ simple-path strategy profiles. $\square$

---

## 4. Proof of Nonexistence of Pure Nash Equilibria

### 4.1 The Four Short-Path Profiles Form a Strict Best-Response 4-Cycle

**Lemma 2.** *None of the four short-path profiles $(S_1^0, S_2^1)$, $(S_1^2, S_2^1)$, $(S_1^2, S_2^3)$, $(S_1^0, S_2^3)$ is a pure Nash equilibrium.*

*Proof.* Simulate the profile $(S_1^0, S_2^1)$ according to Section 2.2 (p. 6):
- The two paths share exactly one edge: $e_1 = (u_1, v_1)$. All other edges of $S_1^0$ and $S_2^1$ are unshared.
- Both players start at $t = 0$.
  1. Player 1 traverses $(s_1, u_0)$ (cost $1$), arriving at $u_0$ at $t = 1$; Player 2 traverses $(s_2, u_1)$ (cost $1$), arriving at $u_1$ at $t = 1$. These are distinct edges, so the order of these two updates has no effect on any load or timestamp.
  2. At $t = 1$, Player 1 traverses unshared edge $e_0 = (u_0, v_0)$ (cost $1$, arriving at $v_0$ at $t = 2$), while Player 2 traverses the shared edge $e_1 = (u_1, v_1)$ with prior load $x = 0$ (cost $1$, arriving at $v_1$ at $t = 2$).
  3. At $t = 2$, Player 1 traverses unshared connector $c_0 = (v_0, u_1)$ (cost $3$, arriving at $u_1$ at $t = 5$), while Player 2 traverses unshared connector $c_1 = (v_1, u_2)$ (cost $3$, arriving at $u_2$ at $t = 5$).
  4. At $t = 5$, Player 1 traverses $e_1 = (u_1, v_1)$. Since Player 2 already traversed $e_1$ at $t = 1 < 5$, we have strict priority $2 \succ_{e_1} 1$ (arrival-time gap $5 - 1 = 4$), so Player 1 sees prior load $x = 1$ and pays $3$ (arriving at $v_1$ at $t = 8$). Meanwhile, at $t = 5$ Player 2 traverses unshared $e_2 = (u_2, v_2)$ (cost $1$, arriving at $v_2$ at $t = 6$) and then $(v_2, t_2)$ (cost $1$, finishing at $t = 7$).
  5. Finally, at $t = 8$ Player 1 traverses $(v_1, t_1)$ (cost $1$, finishing at $t = 9$).

Hence in $(S_1^0, S_2^1)$, we have $C_1(S_1^0, S_2^1) = 9$ and $C_2(S_1^0, S_2^1) = 7$. Applying the rotational automorphism $\rho$ successively yields the remaining three short-path profiles:

| Profile | Unique shared edge | Arrival times $(t_1, t_2)$ | Strict priority | Costs $(C_1, C_2)$ | Improving unilateral deviation |
| :--- | :---: | :---: | :---: | :---: | :--- |
| $(S_1^0, S_2^1)$ | $e_1 = (u_1, v_1)$ | $(5, 1)$ | $2 \succ 1$ | $(9, 7)$ | Player 1 switches to $S_1^2$: cost $9 \to 7$ |
| $(S_1^2, S_2^1)$ | $e_2 = (u_2, v_2)$ | $(1, 5)$ | $1 \succ 2$ | $(7, 9)$ | Player 2 switches to $S_2^3$: cost $9 \to 7$ |
| $(S_1^2, S_2^3)$ | $e_3 = (u_3, v_3)$ | $(5, 1)$ | $2 \succ 1$ | $(9, 7)$ | Player 1 switches to $S_1^0$: cost $9 \to 7$ |
| $(S_1^0, S_2^3)$ | $e_0 = (u_0, v_0)$ | $(1, 5)$ | $1 \succ 2$ | $(7, 9)$ | Player 2 switches to $S_2^1$: cost $9 \to 7$ |

Every short-path profile has a player paying $9$ who strictly lowers her cost to $7$ by switching to her other short path. Thus no short-path profile is a pure Nash equilibrium. $\square$

### 4.2 Strict Elimination of All Long-Path Profiles

**Lemma 3.** *For every simple path $P_2 \in \mathcal{P}_2$, Player 1 has a short path achieving cost exactly $7$; symmetrically, for every $P_1 \in \mathcal{P}_1$, Player 2 has a short path achieving cost exactly $7$. Conversely, every long path $L_j^k$ incurs cost at least $15$ (in fact, at least $17$). Consequently, no strategy profile in which either player chooses a long path is a pure Nash equilibrium.*

*Proof.* Every long 9-edge path contains $1$ entry edge (unloaded cost $1$), $4$ shared ring edges (unloaded cost $1$ each), $3$ connector edges (unloaded cost $3$ each), and $1$ exit edge (unloaded cost $1$). Because congestion only increases traversal cost, every long path has cost at least
$$1 + 4 \cdot 1 + 3 \cdot 3 + 1 = 15.$$

Now fix any simple path $P_2 \in \mathcal{P}_2$.
- If $P_2 \in \{S_2^3, L_2^3\}$, then $P_2$ enters the ring at $u_3$ via $(s_2, u_3)$ (cost $1$), traverses $e_3$ (cost $\ge 1$) and $c_3$ (cost $\ge 3$), and therefore arrives at $u_0$ no earlier than $t = 5$, at $v_0$ no earlier than $t = 6$, and (if $P_2 = L_2^3$) at $u_1$ no earlier than $t = 9$. Meanwhile, under $S_1^0$, Player 1 arrives at $u_0$ at $t = 1 < 5$, at $v_0$ at $t = 2 < 6$, and at $u_1$ at $t = 5 < 9$. Hence Player 1 strictly precedes Player 2 on every edge shared between $S_1^0$ and $P_2$ (namely $e_0$ for $P_2 = S_2^3$, and $e_0, c_0, e_1$ for $P_2 = L_2^3$), incurring zero congestion on all five edges of $S_1^0$ and total cost $C_1(S_1^0, P_2) = 1 + 1 + 3 + 1 + 1 = 7 < 15$.
- Symmetrically (by $\rho^2$), if $P_2 \in \{S_2^1, L_2^1\}$, then $C_1(S_1^2, P_2) = 7 < 15$.

By the automorphism $\rho$, Player 2 likewise always has a short path of cost $7 < 15$ against any $P_1 \in \mathcal{P}_1$. Therefore, in any profile where at least one player uses a long path, that player pays $\ge 15$ and can strictly improve to cost $7$ by deviating to a short path. $\square$

### 4.3 Complete 16-Profile Payoff and Shared-Edge Arrival-Time Table

For full transparency (and to confirm tie-freeness across all $16$ profiles), the exact simulation outcomes for all $16$ profiles under $\tau_1 = \tau_2 = 0$ are:

| Profile $(P_1, P_2)$ | Costs $(C_1, C_2)$ | Shared edges with arrival-time pairs $(t_1, t_2)$ | Minimum gap $|t_1 - t_2|$ |
| :--- | :---: | :--- | :---: |
| $(S_1^0, S_2^1)$ | $(9, 7)$ | $e_1:(5,1)$ | $4$ |
| $(S_1^0, S_2^3)$ | $(7, 9)$ | $e_0:(1,5)$ | $4$ |
| $(S_1^0, L_2^1)$ | $(9, 17)$ | $e_0:(1,13),\ e_1:(5,1)$ | $4$ |
| $(S_1^0, L_2^3)$ | $(7, 25)$ | $e_0:(1,5),\ c_0:(2,8),\ e_1:(5,17)$ | $4$ |
| $(S_1^2, S_2^1)$ | $(7, 9)$ | $e_2:(1,5)$ | $4$ |
| $(S_1^2, S_2^3)$ | $(9, 7)$ | $e_3:(5,1)$ | $4$ |
| $(S_1^2, L_2^1)$ | $(7, 25)$ | $e_2:(1,5),\ c_2:(2,8),\ e_3:(5,17)$ | $4$ |
| $(S_1^2, L_2^3)$ | $(9, 17)$ | $e_2:(1,13),\ e_3:(5,1)$ | $4$ |
| $(L_1^0, S_2^1)$ | $(25, 7)$ | $e_1:(5,1),\ c_1:(8,2),\ e_2:(17,5)$ | $4$ |
| $(L_1^0, S_2^3)$ | $(17, 9)$ | $e_0:(1,5),\ e_3:(13,1)$ | $4$ |
| $(L_1^0, L_2^1)$ | $(33, 17)$ | $e_0:(1,13),\ e_1:(5,1),\ c_1:(8,2),\ e_2:(17,5),\ c_2:(20,6),\ e_3:(29,9)$ | $4$ |
| $(L_1^0, L_2^3)$ | $(17, 33)$ | $e_0:(1,5),\ c_0:(2,8),\ e_1:(5,17),\ c_1:(6,20),\ e_2:(9,29),\ e_3:(13,1)$ | $4$ |
| $(L_1^2, S_2^1)$ | $(17, 9)$ | $e_1:(13,1),\ e_2:(1,5)$ | $4$ |
| $(L_1^2, S_2^3)$ | $(25, 7)$ | $e_0:(17,5),\ e_3:(5,1),\ c_3:(8,2)$ | $4$ |
| $(L_1^2, L_2^1)$ | $(17, 33)$ | $e_0:(9,29),\ e_1:(13,1),\ e_2:(1,5),\ c_2:(2,8),\ e_3:(5,17),\ c_3:(6,20)$ | $4$ |
| $(L_1^2, L_2^3)$ | $(33, 17)$ | $e_0:(17,5),\ c_0:(20,6),\ e_1:(29,9),\ e_2:(1,13),\ e_3:(5,1),\ c_3:(8,2)$ | $4$ |

Combining Lemmas 1–3 proves Theorem 1: **zero** of the $16$ simple-path profiles is a pure Nash equilibrium, and **zero** shared-edge arrival-time ties occur anywhere in the game (minimum arrival-time gap is $4$). $\square$

---

## 5. Robustness Across Model Variants

**Proposition 2.** *The same 12-vertex, 16-edge directed graph $G = (V, E)$ refutes the conjecture under three natural strengthenings and alternative conventions:*

1. **Strictly distinct starting times ($\tau_1 = 0, \tau_2 = 1$):**
   On the exact same network and linear latencies $f_e(x) = a_e x$ ($a_e \in \{2, 6\}$), shifting Player 2's starting time to $\tau_2 = 1$ shifts every arrival time of Player 2 by $+1$. Since every shared-edge arrival-time pair $(t_1, t_2)$ in Section 4.3 satisfies $|t_1 - t_2| \ge 4$, adding $+1$ to $t_2$ preserves the strict inequality on every shared edge in every profile (with minimum arrival-time gap $\ge 3$), yields the exact same $4 \times 4$ cost matrix, and therefore admits **no pure Nash equilibrium**.

2. **Arbitrary non-simple $s_j - t_j$ walks:**
   Suppose each player's strategy set is enlarged from simple $s_j - t_j$ paths to all finite directed $s_j - t_j$ walks (allowing repeated vertices and edges). Because every entry edge leads to $u_0, u_2$ (for Player 1) or $u_1, u_3$ (for Player 2), every exit edge leaves $v_1, v_3$ (for Player 1) or $v_2, v_0$ (for Player 2), and the interior forms a single directed 8-cycle of unloaded traversal time $4(1) + 4(3) = 16$:
   - Every non-simple $s_j - t_j$ walk completes at least one full traversal of the 8-cycle in addition to at least a short 5-edge path, so it traverses at least $1$ entry edge, $6$ shared edges, $5$ connectors, and $1$ exit edge, giving cost at least
     $$1 + 6(1) + 5(3) + 1 = 23.$$
   - Conversely, against **any** finite $s_2 - t_2$ walk $W_2$ of Player 2, consider Player 1 playing the simple short path $S_1^0 = (s_1, u_0, v_0, u_1, v_1, t_1)$:
     - Player 1 arrives at $u_0$ at $t = 1$. Since Player 2 starts at $s_2$ and must traverse at least $(s_2, u_3), e_3, c_3$ to reach $u_0$, Player 2 cannot reach $u_0$ before $t = 1 + 1 + 3 = 5 > 1$. Thus Player 1 traverses $e_0$ first (prior load $0$, cost $1$, arriving at $v_0$ at $t = 2$).
     - Similarly, Player 2 cannot reach $v_0$ before $t = 6 > 2$, so Player 1 traverses $c_0$ first (prior load $0$, cost $3$, arriving at $u_1$ at $t = 5$).
     - At $e_1 = (u_1, v_1)$, Player 2's first arrival at $u_1$ is at $t \ge 1$, and any second traversal of $e_1$ by $W_2$ requires completing an entire 8-cycle (delay $\ge 16$), so Player 2 cannot start a second traversal of $e_1$ before $t = 1 + 16 = 17 > 5$. Thus before $t = 5$, Player 2 has traversed $e_1$ at most once (prior load $x_{e_1}^{(1)} \le 1$, cost $\le 3$).
     - Therefore $C_1(S_1^0, W_2) \le 1 + 1 + 3 + 3 + 1 = 9 < 23$.
   - Symmetrically (by $\rho$), against any finite $s_1 - t_1$ walk $W_1$ of Player 1, Player 2 achieves $C_2(W_1, S_2^1) \le 9 < 23$.

   Hence no profile containing a non-simple walk can be a pure Nash equilibrium, and by Theorem 1 no profile of simple paths is a pure Nash equilibrium either.

3. **Alternative edge-delay conventions (Section 2.1, p. 5 remark):**
   - Under post-load point evaluation $d_e(x) = f_e(x + 1)$ with the exact same linear latencies $f_e(x) = a_e x$ ($a_e \in \{2, 6\}$), each edge traversal takes time $a_e(x + 1) \in \{2, 4\}$ (for $a_e = 2$) or $\{6, 12\}$ (for $a_e = 6$). All four short-path profiles have costs $(16, 14)$ or $(14, 16)$ with unique shared-edge arrival times $(10, 2)$ or $(2, 10)$ (minimum gap $8$ across all $16$ profiles), while every long path costs $\ge 32 > 14$, giving zero pure Nash equilibria.
   - Under pre-load point evaluation $d_e(x) = f_e(x)$ (mentioned on p. 5), replacing $f_e(x) = a_e x$ by the strictly positive increasing affine latencies $f_e(x) = a_e(x + 1)$ ($a_e \in \{2, 6\}$) reproduces the exact same edge delays $a_e(x + 1)$ as above, hence again yields zero arrival-time ties and zero pure Nash equilibria (and this affine instance simultaneously has zero pure Nash equilibria under Eq. (2) integral latency and under $f_e(x + 1)$ as well). $\square$

---

## Scope and Non-Claims

- Disproves the multicommodity timestamp-game pure Nash equilibrium existence conjecture of Farzad, Olver, and Vetta (*CJTCS* 2008, Article 1, Section 2.4, p. 10) for unweighted atomic unsplittable networks with homogeneous linear latencies $f_e(x) = a_e x$ (as well as distinct starting times, non-simple walks, and alternative p. 5 edge-delay conventions).
- Does **not** contradict the paper's single-commodity or global-priority existence results (Section 2.4, pp. 9–10), continuous nonatomic existence theorem (Theorem 2.1, p. 10), or price-of-anarchy bounds (Sections 3–4).
- Does **not** resolve whether pure Nash equilibria always exist in multicommodity timestamp games on directed *acyclic* graphs (DAGs), and does not establish minimality of $(|V|, |E|) = (12, 16)$.
- Not external peer review and not formalized in Lean 4.
