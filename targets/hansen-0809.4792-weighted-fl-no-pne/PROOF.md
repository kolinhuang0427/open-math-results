# Proof: Weighted Fair-Cost Facility Location Games Need Not Have Pure Nash Equilibria

This resolves the open problem in Section 8 (`L1151`) of Thomas Dueholm Hansen and Orestis A. Telelis, *On Pure and (approximate) Strong Equilibria of Facility Location Games*, `arXiv:0809.4792` (`v2`, March 8, 2009; short version in *WINE 2008*, pp. 490–497).

## Theorem 1
There exists an instance $\mathcal{I} = (G, d, \beta, A, (u_i, w_i)_{i \in A})$ of the weighted Facility Location game with fair (Shapley) cost allocation (Hansen–Telelis Section 2, `L292–307`) such that:
1. $G = (V, E) = K_7$ is a complete undirected graph on $7$ vertices,
2. $d : V \times V \to \mathbb{Z}_{\ge 0}$ is a symmetric, strictly positive **metric** ($d(x, x) = 0$, $d(x, y) = d(y, x) > 0$ for all $x \neq y$, and $d(x, z) \le d(x, y) + d(y, z)$ for all $x, y, z \in V$),
3. all facility opening costs $\beta_v$ ($v \in V$) and all $n = 4$ agent demand weights $w_i$ ($i \in \{1, 2, 3, 4\}$) are strictly positive integers,
4. every agent $i$'s strategy space is the entire vertex set $V$, and
5. $\mathcal{I}$ admits **no pure Nash equilibrium** (and, indeed, no $\alpha$-approximate pure Nash equilibrium for any $1 \le \alpha < \frac{436}{435}$).

In particular, pure Nash equilibria need not exist in either the **general (non-metric)** weighted game or the **metric** weighted game.

---

## Construction

Let $V = \{u_1, u_2, u_3, u_4, v_1, v_2, v_3\}$ and $A = \{1, 2, 3, 4\}$, where agent $i$ resides at node $u_i$.

- **Agent weights:**
  $$(w_1, w_2, w_3, w_4) = (1, 1, 1, 2), \qquad W_{\mathrm{tot}} = \sum_{i=1}^4 w_i = 5.$$
- **Facility opening costs:**
  $$\beta_{u_1} = \beta_{u_2} = \beta_{u_3} = \beta_{u_4} = 1000, \qquad (\beta_{v_1}, \beta_{v_2}, \beta_{v_3}) = (19, 41, 23).$$
- **Symmetric distance matrix $d$ on $K_7$** (rows and columns ordered $u_1, u_2, u_3, u_4, v_1, v_2, v_3$):

| | $u_1$ | $u_2$ | $u_3$ | $u_4$ | $v_1$ | $v_2$ | $v_3$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $u_1$ | 0 | 73 | 54 | 40 | 51 | 14 | 55 |
| $u_2$ | 73 | 0 | 56 | 53 | 23 | 78 | 18 |
| $u_3$ | 54 | 56 | 0 | 66 | 79 | 40 | 38 |
| $u_4$ | 40 | 53 | 66 | 0 | 30 | 26 | 42 |
| $v_1$ | 51 | 23 | 79 | 30 | 0 | 56 | 41 |
| $v_2$ | 14 | 78 | 40 | 26 | 56 | 0 | 68 |
| $v_3$ | 55 | 18 | 38 | 42 | 41 | 68 | 0 |

*(Note: $d$ is the shortest-path metric closure of the complete bipartite graph $K_{4,3}$ on $\{u_1, u_2, u_3, u_4\} \times \{v_1, v_2, v_3\}$ with the displayed $4 \times 3$ edge lengths: $d(u_i, u_k) = \min_j (d(u_i, v_j) + d(u_k, v_j))$ for $i \neq k$ and $d(v_j, v_l) = \min_i (d(u_i, v_j) + d(u_i, v_l))$ for $j \neq l$.)*

Under a strategy profile $s = (s_1, s_2, s_3, s_4) \in V^4$, let $W_s(v) := \sum_{j : s_j = v} w_j$. Agent $i$'s cost is
$$c_i(s) = w_i\, d(u_i, s_i) + \frac{w_i\, \beta_{s_i}}{W_s(s_i)}.$$

---

## Proof of Theorem 1

### Step 1: Metricity
By inspection of the matrix above, $d(x, x) = 0$, $d(x, y) = d(y, x) > 0$ for all $x \neq y$, and $d(x, z) \le d(x, y) + d(y, z)$ for all $7^3 = 343$ triples $(x, y, z) \in V^3$. Indeed, to check the triangle inequality for a metric closure of a bipartite graph $K_{4,3}$, it suffices to check the $4$-cycle inequalities $d(u_i, v_j) \le d(u_i, v_l) + d(u_k, v_l) + d(u_k, v_j)$ for all $i, k \in \{1,2,3,4\}$ and $j, l \in \{1,2,3\}$ (all $343$ triples are also exhaustively verified by `verify.py`). Note that the tightest bipartite values are:
- For $(u_1, v_1)$: $51 \le 14 + 26 + 30 = 70$; for $(u_1, v_3)$: $55 \le 14 + 40 + 38 = 92$ and $55 \le 51 + 23 + 18 = 92$.
- For $(u_2, v_2)$: $78 \le 23 + 30 + 26 = 79$ and $78 \le 18 + 38 + 40 = 96$.
- For $(u_3, v_1)$: $79 \le 40 + 26 + 30 = 96$ and $79 \le 38 + 18 + 23 = 79$ (equality!).

Every remaining entry in the $4 \times 4$ block $(u_i, u_k)$ and $3 \times 3$ block $(v_j, v_l)$ is the exact minimum $2$-hop path length in $K_{4,3}$, so the shortest-path metric on the weighted $K_{4,3}$ realizes the displayed $7 \times 7$ matrix $d$ without changing any $d(u_i, v_j)$.

### Step 2: Strict domination of $\{u_1, u_2, u_3, u_4\}$
Let $s \in V^4$ be any strategy profile, and suppose $s_i \in \{u_1, u_2, u_3, u_4\}$ for some agent $i \in A$. Since $W_s(s_i) \le W_{\mathrm{tot}} = 5$ and $d(u_i, s_i) \ge 0$,
$$c_i(s) \ge \frac{w_i\, \beta_{s_i}}{W_s(s_i)} \ge \frac{1000\, w_i}{5} = 200\, w_i.$$
If agent $i$ unilaterally deviates to $v_1$ (forming $s' = (v_1, s_{-i})$), then $W_{s'}(v_1) \ge w_i$, so
$$c_i(s') = w_i\, d(u_i, v_1) + \frac{w_i\, \beta_{v_1}}{W_{s'}(v_1)} \le w_i\, (79 + 19) = 98\, w_i < 200\, w_i \le c_i(s).$$
Hence agent $i$ strictly decreases its cost by at least $102\, w_i \ge 102$ (and by a multiplicative factor of at least $200/98 = 100/49 > 2$). Therefore, no profile in $V^4 \setminus \{v_1, v_2, v_3\}^4$ is a pure Nash equilibrium (or even a $2$-approximate PNE).

### Step 3: Exhaustive exact certificate for all $3^4 = 81$ profiles in $\{v_1, v_2, v_3\}^4$
For every profile $s = (s_1, s_2, s_3, s_4) \in \{v_1, v_2, v_3\}^4$, the table below exhibits the facility load vector $(W_s(v_1), W_s(v_2), W_s(v_3))$, a deviating agent $i \in \{1, 2, 3, 4\}$, a unilateral deviation $s_i \to v' \in \{v_1, v_2, v_3\}$, the exact rational current cost $c_i(s)$, the exact rational deviated cost $c_i(v', s_{-i})$, and the exact positive cost reduction $c_i(s) - c_i(v', s_{-i}) > 0$.

| Profile $s$ | $(W_1,W_2,W_3)$ | Agent $i$ | Move | $c_i(s)$ | $c_i(v',s_{-i})$ | Gain |
|---|---|---:|---|---:|---:|---:|
| $(v_1,v_1,v_1,v_1)$ | $(5,0,0)$ | 3 | $v_1 \to v_3$ | $414/5$ | $61$ | $109/5$ |
| $(v_1,v_1,v_1,v_2)$ | $(3,2,0)$ | 1 | $v_1 \to v_2$ | $172/3$ | $83/3$ | $89/3$ |
| $(v_1,v_1,v_1,v_3)$ | $(3,0,2)$ | 3 | $v_1 \to v_3$ | $256/3$ | $137/3$ | $119/3$ |
| $(v_1,v_1,v_2,v_1)$ | $(4,1,0)$ | 1 | $v_1 \to v_2$ | $223/4$ | $69/2$ | $85/4$ |
| $(v_1,v_1,v_2,v_2)$ | $(2,3,0)$ | 1 | $v_1 \to v_2$ | $121/2$ | $97/4$ | $145/4$ |
| $(v_1,v_1,v_2,v_3)$ | $(2,1,2)$ | 3 | $v_2 \to v_3$ | $81$ | $137/3$ | $106/3$ |
| $(v_1,v_1,v_3,v_1)$ | $(4,0,1)$ | 1 | $v_1 \to v_2$ | $223/4$ | $55$ | $3/4$ |
| $(v_1,v_1,v_3,v_2)$ | $(2,2,1)$ | 1 | $v_1 \to v_2$ | $121/2$ | $83/3$ | $197/6$ |
| $(v_1,v_1,v_3,v_3)$ | $(2,0,3)$ | 4 | $v_3 \to v_1$ | $298/3$ | $139/2$ | $179/6$ |
| $(v_1,v_2,v_1,v_1)$ | $(4,1,0)$ | 2 | $v_2 \to v_1$ | $119$ | $134/5$ | $461/5$ |
| $(v_1,v_2,v_1,v_2)$ | $(2,3,0)$ | 2 | $v_2 \to v_1$ | $275/3$ | $88/3$ | $187/3$ |
| $(v_1,v_2,v_1,v_3)$ | $(2,1,2)$ | 2 | $v_2 \to v_3$ | $119$ | $77/3$ | $280/3$ |
| $(v_1,v_2,v_2,v_1)$ | $(3,2,0)$ | 2 | $v_2 \to v_1$ | $197/2$ | $111/4$ | $283/4$ |
| $(v_1,v_2,v_2,v_2)$ | $(1,4,0)$ | 1 | $v_1 \to v_2$ | $70$ | $111/5$ | $239/5$ |
| $(v_1,v_2,v_2,v_3)$ | $(1,2,2)$ | 2 | $v_2 \to v_3$ | $197/2$ | $77/3$ | $437/6$ |
| $(v_1,v_2,v_3,v_1)$ | $(3,1,1)$ | 2 | $v_2 \to v_1$ | $119$ | $111/4$ | $365/4$ |
| $(v_1,v_2,v_3,v_2)$ | $(1,3,1)$ | 2 | $v_2 \to v_3$ | $275/3$ | $59/2$ | $373/6$ |
| $(v_1,v_2,v_3,v_3)$ | $(1,1,3)$ | 2 | $v_2 \to v_3$ | $119$ | $95/4$ | $381/4$ |
| $(v_1,v_3,v_1,v_1)$ | $(4,0,1)$ | 3 | $v_1 \to v_3$ | $335/4$ | $99/2$ | $137/4$ |
| $(v_1,v_3,v_1,v_2)$ | $(2,2,1)$ | 1 | $v_1 \to v_2$ | $121/2$ | $83/3$ | $197/6$ |
| $(v_1,v_3,v_1,v_3)$ | $(2,0,3)$ | 3 | $v_1 \to v_3$ | $177/2$ | $175/4$ | $179/4$ |
| $(v_1,v_3,v_2,v_1)$ | $(3,1,1)$ | 1 | $v_1 \to v_2$ | $172/3$ | $69/2$ | $137/6$ |
| $(v_1,v_3,v_2,v_2)$ | $(1,3,1)$ | 1 | $v_1 \to v_2$ | $70$ | $97/4$ | $183/4$ |
| $(v_1,v_3,v_2,v_3)$ | $(1,1,3)$ | 1 | $v_1 \to v_2$ | $70$ | $69/2$ | $71/2$ |
| $(v_1,v_3,v_3,v_1)$ | $(3,0,2)$ | 2 | $v_3 \to v_1$ | $59/2$ | $111/4$ | $7/4$ |
| $(v_1,v_3,v_3,v_2)$ | $(1,2,2)$ | 1 | $v_1 \to v_2$ | $70$ | $83/3$ | $127/3$ |
| $(v_1,v_3,v_3,v_3)$ | $(1,0,4)$ | 4 | $v_3 \to v_1$ | $191/2$ | $218/3$ | $137/6$ |
| $(v_2,v_1,v_1,v_1)$ | $(4,1,0)$ | 3 | $v_1 \to v_2$ | $335/4$ | $121/2$ | $93/4$ |
| $(v_2,v_1,v_1,v_2)$ | $(2,3,0)$ | 3 | $v_1 \to v_2$ | $177/2$ | $201/4$ | $153/4$ |
| $(v_2,v_1,v_1,v_3)$ | $(2,1,2)$ | 3 | $v_1 \to v_3$ | $177/2$ | $137/3$ | $257/6$ |
| $(v_2,v_1,v_2,v_1)$ | $(3,2,0)$ | 4 | $v_1 \to v_2$ | $218/3$ | $145/2$ | $1/6$ |
| $(v_2,v_1,v_2,v_2)$ | $(1,4,0)$ | 2 | $v_1 \to v_3$ | $42$ | $41$ | $1$ |
| $(v_2,v_1,v_2,v_3)$ | $(1,2,2)$ | 2 | $v_1 \to v_3$ | $42$ | $77/3$ | $49/3$ |
| $(v_2,v_1,v_3,v_1)$ | $(3,1,1)$ | 3 | $v_3 \to v_2$ | $61$ | $121/2$ | $1/2$ |
| $(v_2,v_1,v_3,v_2)$ | $(1,3,1)$ | 2 | $v_1 \to v_3$ | $42$ | $59/2$ | $25/2$ |
| $(v_2,v_1,v_3,v_3)$ | $(1,1,3)$ | 2 | $v_1 \to v_3$ | $42$ | $95/4$ | $73/4$ |
| $(v_2,v_2,v_1,v_1)$ | $(3,2,0)$ | 2 | $v_2 \to v_1$ | $197/2$ | $111/4$ | $283/4$ |
| $(v_2,v_2,v_1,v_2)$ | $(1,4,0)$ | 2 | $v_2 \to v_1$ | $353/4$ | $65/2$ | $223/4$ |
| $(v_2,v_2,v_1,v_3)$ | $(1,2,2)$ | 2 | $v_2 \to v_3$ | $197/2$ | $77/3$ | $437/6$ |
| $(v_2,v_2,v_2,v_1)$ | $(2,3,0)$ | 2 | $v_2 \to v_1$ | $275/3$ | $88/3$ | $187/3$ |
| $(v_2,v_2,v_2,v_2)$ | $(0,5,0)$ | 2 | $v_2 \to v_3$ | $431/5$ | $41$ | $226/5$ |
| $(v_2,v_2,v_2,v_3)$ | $(0,3,2)$ | 2 | $v_2 \to v_3$ | $275/3$ | $77/3$ | $66$ |
| $(v_2,v_2,v_3,v_1)$ | $(2,2,1)$ | 2 | $v_2 \to v_1$ | $197/2$ | $88/3$ | $415/6$ |
| $(v_2,v_2,v_3,v_2)$ | $(0,4,1)$ | 2 | $v_2 \to v_3$ | $353/4$ | $59/2$ | $235/4$ |
| $(v_2,v_2,v_3,v_3)$ | $(0,2,3)$ | 2 | $v_2 \to v_3$ | $197/2$ | $95/4$ | $299/4$ |
| $(v_2,v_3,v_1,v_1)$ | $(3,1,1)$ | 3 | $v_1 \to v_3$ | $256/3$ | $99/2$ | $215/6$ |
| $(v_2,v_3,v_1,v_2)$ | $(1,3,1)$ | 3 | $v_1 \to v_3$ | $98$ | $99/2$ | $97/2$ |
| $(v_2,v_3,v_1,v_3)$ | $(1,1,3)$ | 3 | $v_1 \to v_3$ | $98$ | $175/4$ | $217/4$ |
| $(v_2,v_3,v_2,v_1)$ | $(2,2,1)$ | 2 | $v_3 \to v_1$ | $41$ | $88/3$ | $35/3$ |
| $(v_2,v_3,v_2,v_2)$ | $(0,4,1)$ | 3 | $v_2 \to v_3$ | $201/4$ | $99/2$ | $3/4$ |
| $(v_2,v_3,v_2,v_3)$ | $(0,2,3)$ | 3 | $v_2 \to v_3$ | $121/2$ | $175/4$ | $67/4$ |
| $(v_2,v_3,v_3,v_1)$ | $(2,1,2)$ | 2 | $v_3 \to v_1$ | $59/2$ | $88/3$ | $1/6$ |
| $(v_2,v_3,v_3,v_2)$ | $(0,3,2)$ | 4 | $v_2 \to v_1$ | $238/3$ | $79$ | $1/3$ |
| $(v_2,v_3,v_3,v_3)$ | $(0,1,4)$ | 4 | $v_3 \to v_1$ | $191/2$ | $79$ | $33/2$ |
| $(v_3,v_1,v_1,v_1)$ | $(4,0,1)$ | 3 | $v_1 \to v_3$ | $335/4$ | $99/2$ | $137/4$ |
| $(v_3,v_1,v_1,v_2)$ | $(2,2,1)$ | 1 | $v_3 \to v_2$ | $78$ | $83/3$ | $151/3$ |
| $(v_3,v_1,v_1,v_3)$ | $(2,0,3)$ | 3 | $v_1 \to v_3$ | $177/2$ | $175/4$ | $179/4$ |
| $(v_3,v_1,v_2,v_1)$ | $(3,1,1)$ | 1 | $v_3 \to v_2$ | $78$ | $69/2$ | $87/2$ |
| $(v_3,v_1,v_2,v_2)$ | $(1,3,1)$ | 1 | $v_3 \to v_2$ | $78$ | $97/4$ | $215/4$ |
| $(v_3,v_1,v_2,v_3)$ | $(1,1,3)$ | 3 | $v_2 \to v_3$ | $81$ | $175/4$ | $149/4$ |
| $(v_3,v_1,v_3,v_1)$ | $(3,0,2)$ | 1 | $v_3 \to v_2$ | $133/2$ | $55$ | $23/2$ |
| $(v_3,v_1,v_3,v_2)$ | $(1,2,2)$ | 1 | $v_3 \to v_2$ | $133/2$ | $83/3$ | $233/6$ |
| $(v_3,v_1,v_3,v_3)$ | $(1,0,4)$ | 2 | $v_1 \to v_3$ | $42$ | $113/5$ | $97/5$ |
| $(v_3,v_2,v_1,v_1)$ | $(3,1,1)$ | 2 | $v_2 \to v_1$ | $119$ | $111/4$ | $365/4$ |
| $(v_3,v_2,v_1,v_2)$ | $(1,3,1)$ | 1 | $v_3 \to v_2$ | $78$ | $97/4$ | $215/4$ |
| $(v_3,v_2,v_1,v_3)$ | $(1,1,3)$ | 2 | $v_2 \to v_3$ | $119$ | $95/4$ | $381/4$ |
| $(v_3,v_2,v_2,v_1)$ | $(2,2,1)$ | 2 | $v_2 \to v_1$ | $197/2$ | $88/3$ | $415/6$ |
| $(v_3,v_2,v_2,v_2)$ | $(0,4,1)$ | 1 | $v_3 \to v_2$ | $78$ | $111/5$ | $279/5$ |
| $(v_3,v_2,v_2,v_3)$ | $(0,2,3)$ | 2 | $v_2 \to v_3$ | $197/2$ | $95/4$ | $299/4$ |
| $(v_3,v_2,v_3,v_1)$ | $(2,1,2)$ | 2 | $v_2 \to v_3$ | $119$ | $77/3$ | $280/3$ |
| $(v_3,v_2,v_3,v_2)$ | $(0,3,2)$ | 2 | $v_2 \to v_3$ | $275/3$ | $77/3$ | $66$ |
| $(v_3,v_2,v_3,v_3)$ | $(0,1,4)$ | 2 | $v_2 \to v_3$ | $119$ | $113/5$ | $482/5$ |
| $(v_3,v_3,v_1,v_1)$ | $(3,0,2)$ | 3 | $v_1 \to v_3$ | $256/3$ | $137/3$ | $119/3$ |
| $(v_3,v_3,v_1,v_2)$ | $(1,2,2)$ | 1 | $v_3 \to v_2$ | $133/2$ | $83/3$ | $233/6$ |
| $(v_3,v_3,v_1,v_3)$ | $(1,0,4)$ | 3 | $v_1 \to v_3$ | $98$ | $213/5$ | $277/5$ |
| $(v_3,v_3,v_2,v_1)$ | $(2,1,2)$ | 1 | $v_3 \to v_2$ | $133/2$ | $69/2$ | $32$ |
| $(v_3,v_3,v_2,v_2)$ | $(0,3,2)$ | 1 | $v_3 \to v_2$ | $133/2$ | $97/4$ | $169/4$ |
| $(v_3,v_3,v_2,v_3)$ | $(0,1,4)$ | 3 | $v_2 \to v_3$ | $81$ | $213/5$ | $192/5$ |
| $(v_3,v_3,v_3,v_1)$ | $(2,0,3)$ | 1 | $v_3 \to v_2$ | $188/3$ | $55$ | $23/3$ |
| $(v_3,v_3,v_3,v_2)$ | $(0,2,3)$ | 1 | $v_3 \to v_2$ | $188/3$ | $83/3$ | $35$ |
| $(v_3,v_3,v_3,v_3)$ | $(0,0,5)$ | 4 | $v_3 \to v_1$ | $466/5$ | $79$ | $71/5$ |

Since every one of the $7^4 = 2401$ profiles in $V^4$ admits a strictly improving unilateral deviation, $\mathcal{I}$ has **no pure Nash equilibrium**.

### Step 4: Quantitative non-existence (approximate PNE)
Evaluating all $4 \times 6 = 24$ unilateral deviations from every profile in $V^4$ (performed exactly over $\mathbb{Q}$ by `verify.py`) shows that:
- The minimum over all $s \in V^4$ of the best unilateral cost reduction $\max_{i, v} (c_i(s) - c_i(v, s_{-i}))$ is exactly $\frac{1}{6}$ (so no profile is stable against deviations gaining $\ge \frac{1}{6}$).
- The minimum over all $s \in V^4$ of the best multiplicative improvement ratio $\max_{i, v} \frac{c_i(s)}{c_i(v, s_{-i})}$ is exactly $\frac{436}{435} \approx 1.00229885$, attained at $s = (v_2, v_1, v_2, v_1)$ where agent $4$ deviates $v_1 \to v_2$ (reducing cost from $218/3$ to $145/2$). Hence $\mathcal{I}$ has no $\alpha$-approximate pure Nash equilibrium for any $1 \le \alpha < \frac{436}{435}$. $\square$
