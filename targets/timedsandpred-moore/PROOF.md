# Proof: `TIMEDSANDPRED` (Full Moore Neighborhood) Is $\mathsf{P}$-Complete

**Theorem.** *The Two-Dimensional Timed Sandpile Prediction problem (`TIMEDSANDPRED`) for the full $8$-cell Moore neighborhood $N_M = \{-1, 0, 1\}^2 \setminus \{(0, 0)\}$ on $\mathbb{Z}^2$ is $\mathsf{P}$-complete under deterministic logspace many-one reductions ($\le_m^{\mathsf{L}}$) for unary time horizon $t$ (matching the standard `N-TIMED-PRED` formulation of Concha-Vega and Perrot, `arXiv:2506.21084v1`), and $\mathsf{P}$-hard even when $t$ is given in binary (since our reduction produces $t^* = O(m)$).*

*(Scope remark regarding Concha-Vega & Perrot's formal timed-crossover definition, `timed-sandpiles.tex` L244–270 & L300–306: our $7 \times 7$ crossover gadget $G_{\mathrm{cross}}$ below **back-emits** at the orthogonal input port — triggering $N = (0, 3)$ topples $W = (3, 0) \in S_1$ at step $s = 3 \le 7$, and symmetrically triggering $W$ topples $N \in S_0$ at $s = 3 \le 7$; in the padded $11 \times 11$ `CROSSOVER` tile, these back-emissions occur at $s = 7 \le 11$. Therefore $G_{\mathrm{cross}}$ is **not** a formal timed crossover gate in Concha-Vega & Perrot's sense, and we do **not** claim to refute their L878–880 conjecture. Rather, our proof bypasses the no-input-backfiring constraint — directly illustrating their remark on `timed-sandpiles.tex` L238–241 & L893–895 — and establishes full $\mathsf{P}$-completeness of `TIMEDSANDPRED` for the Moore neighborhood nonetheless!)*

*(Remark on round indexing: in `TIMEDSANDPRED`, round $1$ is the first synchronous update after adding $1$ grain to $u$. Internally we index update steps from $s = 0$ [so round $r = s + 1$]: at step $s = 0$, every site with $\ge 8$ grains after adding $1$ grain to $u$ topples simultaneously, and we query whether $v$ topples at step $s^*$ — equivalently, round $t^* = s^* + 1$.)*

---

## Section 1: Membership in $\mathsf{P}$

For any instance with $t$ given in unary (and on all $t = O(m)$ instances produced by our reduction), direct synchronous simulation on the active support runs in $\mathrm{poly}(|x|, t)$ time because each step touches at most $|x| + O(t^2)$ sites (speed of light $1$ in the $\ell_\infty$ norm), and every site topples at most $t$ times, so all grain counts remain bounded by $7 + 8t$. Thus `TIMEDSANDPRED` (with unary $t$) is in $\mathsf{P}$. *(Note: for binary $t$ on arbitrary instances, our $t^* = O(m)$ reduction establishes $\mathsf{P}$-hardness; note also that the problem statement in `yancouto/p-completeness-compendium` / `arXiv:2506.21084v1` uses unary $t$ as `N-TIMED-PRED`, and we do not rely on any external polynomial-stabilization theorem.)*

---

## Section 2: The Back-Emitting $7 \times 7$ Crossover and Universal $11 \times 11$ Tile Library

### 2.1 Explicit $7 \times 7$ Moore Back-Emitting Timed Crossover (`G_cross`)

Define the $7 \times 7$ stable configuration $G_{\mathrm{cross}} \in \{0, \dots, 7\}^{7 \times 7}$ (padded with $0$s on $\mathbb{Z}^2 \setminus \{0, \dots, 6\}^2$):

$$G_{\mathrm{cross}} = \begin{pmatrix}
0 & 0 & 0 & 7 & 0 & 0 & 0 \\
0 & 4 & 7 & 4 & 4 & 5 & 0 \\
0 & 7 & 4 & 7 & 6 & 4 & 0 \\
7 & 6 & 7 & 7 & 7 & 7 & 5 \\
0 & 5 & 4 & 7 & 7 & 7 & 0 \\
0 & 6 & 4 & 7 & 3 & 6 & 0 \\
0 & 0 & 0 & 5 & 0 & 0 & 0
\end{pmatrix}$$

with input ports $N = (0, 3)$ and $W = (3, 0)$ (both initially $7$), and output ports $S = (6, 3)$ and $E = (3, 6)$ (both initially $5$).

**Lemma 1 (Properties of $G_{\mathrm{cross}}$ on $\mathbb{Z}^2$).** *Place $G_{\mathrm{cross}}$ on $\mathbb{Z}^2$ surrounded everywhere by $0$s:*
1. *(Output timing under isolated single triggers):*
   - *$(b_N, b_W) = (0, 0)$: configuration stays completely stable.*
   - *$(b_N, b_W) = (1, 0)$: $N$ topples at $s = 0$, $W$ back-emits at $s = 3$, $S$ first topples at $s = 7$, $E$ first topples at $s = 8 > 7$ (stops at $s = 8$).*
   - *$(b_N, b_W) = (0, 1)$: $W$ topples at $s = 0$, $N$ back-emits at $s = 3$, $E$ first topples at $s = 7$, $S$ first topples at $s = 8 > 7$ (stops at $s = 8$).*
   - *$(b_N, b_W) = (1, 1)$: $N, W$ topple at $s = 0$, $S, E$ both first topple at $s = 7$ (stops at $s = 7$).*
2. *(Flood-proof timing):* *For any $(b_N, b_W) \in \{0, 1\}^2$, adding $b_N$ to $N$ and $b_W$ to $W$ at step $s = 0$, **plus** $+1$ grain to **both** $N$ and $W$ at every step $s \in \{1, \dots, 7\}$, yields: $S$ first topples at $s = 7$ iff $b_N = 1$ (and not at any $s \le 7$ if $b_N = 0$); $E$ first topples at $s = 7$ iff $b_W = 1$ (and not at any $s \le 7$ if $b_W = 0$); and no site outside $\{0, \dots, 6\}^2$ topples at any $s \le 7$.*
3. *(4-port Abelian super-stable cap):* *Adding $+1$ grain simultaneously to all four ports $N, W, S, E$ and stabilizing $G_{\mathrm{cross}}$ on $\mathbb{Z}^2$ yields a unique toppling indicator $N_{\mathrm{cross}} \in \{0, 1\}^{\mathbb{Z}^2}$ with **$\max_p N_{\mathrm{cross}}(p) = 1$**, supported strictly inside $\{0, \dots, 6\}^2$, and leaving final grain count $\le 7$ everywhere on $\mathbb{Z}^2$ (in particular, all non-port perimeter cells remain $0$ and never topple).*

*Proof.* Verified directly by exact-integer simulation in `verify.py`. $\square$

### 2.2 General Monotonicity and Abelian Super-Stability Lemmas

**Lemma 2 (Time-Step Monotonicity).** *For any initial configuration $g_0 : \mathbb{Z}^2 \to \{0, \dots, 7\}$ and any two external injection streams $e(s, p) \le e'(s, p)$ (for all $s \ge 0, p \in \mathbb{Z}^2$), let $N(s, p)$ be the cumulative number of topplings of site $p$ strictly before step $s$. Then $N(s, p) \le N'(s, p)$ for all $s \ge 0$ and $p \in \mathbb{Z}^2$.*

*Proof.* Letting $I(s, p) = \sum_{j=0}^{s} e(j, p)$, the grain count at step $s$ is $g(s, p) = g_0(p) + I(s, p) + \sum_{q \in p + N_M} N(s, q) - 8\, N(s, p)$, so
$$N(s + 1, p) = \min\!\left(N(s, p) + 1,\; \left\lfloor \frac{g_0(p) + I(s, p) + \sum_{q \in p + N_M} N(s, q)}{8} \right\rfloor\right).$$
This is jointly non-decreasing in $N(s, p)$, $I(s, p)$, and all $N(s, q)$; induction on $s$ concludes the proof. $\square$

**Lemma 3 (Abelian Least-Action Cap).** *Let $g_0 : \mathbb{Z}^2 \to \{0, \dots, 7\}$ be finite, let $u \in \mathbb{Z}^2$, and suppose $N^* : \mathbb{Z}^2 \to \mathbb{N}$ has finite support and satisfies the super-stability inequality*
$$g_0(p) + \mathbf{1}[p = u] + \sum_{q \in p + N_M} N^*(q) - 8\, N^*(p) \le 7 \qquad \text{for all } p \in \mathbb{Z}^2.$$
*Then under the synchronous Moore sandpile starting from $g_0 + \mathbf{1}_u$, the cumulative toppling count satisfies $N(s, p) \le N^*(p)$ for all $s \ge 0$ and all $p \in \mathbb{Z}^2$.*

*Proof.* Induction on $s$: at $s = 0$, $N(0, p) = 0 \le N^*(p)$. Assuming $N(s, q) \le N^*(q)$ for all $q$, if $N(s, p) = N^*(p)$ then $g(s, p) = g_0(p) + \mathbf{1}[p = u] + \sum_{q \in p + N_M} N(s, q) - 8\, N^*(p) \le g_0(p) + \mathbf{1}[p = u] + \sum_{q \in p + N_M} N^*(q) - 8\, N^*(p) \le 7$, so $p$ does **not** topple at step $s$, and hence $N(s + 1, p) = N(s, p) = N^*(p)$; if $N(s, p) < N^*(p)$, then $N(s + 1, p) \le N(s, p) + 1 \le N^*(p)$. $\square$

### 2.3 Universal $11 \times 11$ Drop-In Tile Library ($10$ Tiles, Delay $T = 11$, Clock $\Delta = 13$)

Every tile occupies $\{0, \dots, 10\}^2$ with standard port coordinates
$$N = (0, 5), \qquad S = (10, 5), \qquad W = (5, 0), \qquad E = (5, 10),$$
and $0$ at every non-port perimeter cell. Below are the **exact** specifications of all **10** tiles (all unspecified cells are $0$):

1. **`CROSSOVER`** (active inputs $N, W$; active outputs $S, E$; $(S, E) = (N, W)$):
   - Place $7$ at the $8$ stub cells $(0,5), (1,5), (9,5), (10,5), (5,0), (5,1), (5,9), (5,10)$.
   - Stamp $G_{\mathrm{cross}}$ into $\{2, \dots, 8\}^2$: entry $(r+2, c+2) = G_{\mathrm{cross}}[r, c]$ for $0 \le r, c \le 6$.
2. **`WIRE_V`** (active input $N$; active output $S$; $S = N$):
   - Place $7$ at the $12$ cells:
     $$P_V := \{(0,5),(1,4),(1,3),(2,2),(3,2),(4,2),(5,2),(6,2),(7,2),(8,3),(9,4),(10,5)\}.$$
3. **`WIRE_H`** (active input $W$; active output $E$; $E = W$): transpose of `WIRE_V`, i.e., $7$ at $\{(c, r) : (r, c) \in P_V\}$.
4. **`TURN_NE`** (active input $N$; active output $E$; $E = N$):
   - Place $7$ at the $12$ cells:
     $$P_{NE} := \{(0,5),(1,4),(2,3),(3,2),(4,3),(5,4),(6,5),(6,6),(6,7),(6,8),(5,9),(5,10)\}.$$
5. **`TURN_WS`** (active input $W$; active output $S$; $S = W$): transpose of `TURN_NE`, i.e., $7$ at $\{(c, r) : (r, c) \in P_{NE}\}$.
6. **`FANOUT_NS_E`** (active input $N$; active outputs $S, E$; $(S, E) = (N, N)$):
   - Place $7$ at $P_V \cup P_{E\text{-arm}}$, where
     $$P_{E\text{-arm}} := \{(1,6),(2,6),(3,6),(4,6),(5,6),(6,6),(7,7),(8,8),(7,9),(6,9),(5,10)\}.$$
7. **`FANOUT_WE_S`** (active input $W$; active outputs $E, S$; $(E, S) = (W, W)$): transpose of `FANOUT_NS_E`.
8. **`AND`** (active inputs $N, W$; active output $E$; $E = N \land W$):
   - Place $7$ at $P_{N\text{-arm}} \cup P_{W\text{-arm}}$ and **$6$** at $E = (5, 10)$, where
     $$P_{N\text{-arm}} := \{(0,5),(1,4),(2,3),(3,4),(4,5),(3,6),(2,7),(1,8),(2,9),(3,9),(4,9)\},$$
     $$P_{W\text{-arm}} := \{(5,0),(6,1),(7,2),(8,3),(8,4),(8,5),(8,6),(8,7),(8,8),(7,9),(6,9)\}.$$
9. **`OR`** (active inputs $N, W$; active output $E$; $E = N \lor W$):
   - Identical to `AND`, except place **$7$** (instead of $6$) at $E = (5, 10)$.
10. **`EMPTY`** (no active ports): all $0$s.

**Lemma 4 (Tile Contract & Super-Stable Cap).** *For every tile $\tau$ in the $10$-tile library, let $P_{\mathrm{in}}(\tau) \subseteq \{N, W\}$, $P_{\mathrm{out}}(\tau) \subseteq \{S, E\}$, and $P(\tau) := P_{\mathrm{in}}(\tau) \cup P_{\mathrm{out}}(\tau)$:*
1. *(4-port super-stable cap):* *Stabilizing $\tau + \sum_{p \in P(\tau)} \mathbf{1}_p$ on $\mathbb{Z}^2$ yields a toppling vector $N_\tau \in \{0, 1\}^{\mathbb{Z}^2}$ with $\max_p N_\tau(p) \le 1$, supported strictly inside $\{0, \dots, 10\}^2$ and vanishing at every non-port perimeter cell, leaving final grain count $\le 7$ at every site of $\mathbb{Z}^2$.*
2. *(Exact forward timing under `+1` input flooding):* *Suppose each active input port $p \in P_{\mathrm{in}}(\tau)$ receives $b_p \in \{0, 1\}$ grains at step $s = 0$ and at most $1$ grain at each step $s \in \{1, \dots, 11\}$, and **no** external grains arrive at any other site of $\tau$ (including $P_{\mathrm{out}}(\tau)$) during steps $s \in \{0, \dots, 11\}$. Then for every $q \in P_{\mathrm{out}}(\tau)$: $q$ first topples at $s = 11$ if $f_\tau(b)_q = 1$, and does **not** topple at any $s \le 11$ if $f_\tau(b)_q = 0$.*

*Proof.* Verified directly by exact-integer simulation in `verify.py` (for (2), testing both extremal streams — $0$ at $s \ge 1$ and $+1$ at every $s \in \{1, \dots, 11\}$ — and applying Lemma 2). *(For all 9 non-`CROSSOVER` tiles, (1) also follows immediately by checking `init + deg_in_tile + 1_{port} <= 10 <= 15` on every nonzero cell and `nbrs_in_tile <= 4 <= 7` on every zero cell.)* $\square$

---

## Section 3: Deterministic Logspace Reduction from `MCVP`

Let $C$ be an instance of the topologically ordered **Monotone Circuit Value Problem (`MCVP`, `GHR95 A.1.3`, $\mathsf{P}$-complete)** with Boolean inputs $x_0, \dots, x_{n-1} \in \{0, 1\}$ ($n \ge 1$), monotone gates $g_n, \dots, g_{m-1}$ ($m > n$) where $g_k = \mathrm{op}_k(g_{a_k}, g_{b_k})$ with $\mathrm{op}_k \in \{\land, \lor\}$ and $0 \le a_k < b_k < k$, and output gate $g_{m-1}$.

### Grid Embedding (Stride $12$, Wavefront Clock $s_0(r, c) = 13(r + c)$)

Place tiles $(r, c)$ for $0 \le r < m$ and $0 \le c \le C_{\max} := 2(m - n)$:
- Tile $(r, c)$ occupies $[12r, 12r + 10] \times [12c, 12c + 10] \subset \mathbb{Z}^2$; all other sites default to $0$.
- Whenever tile $(r, c)$ has $S \in P_{\mathrm{out}}(\tau_{r,c})$ and $N \in P_{\mathrm{in}}(\tau_{r+1,c})$ (with $r + 1 < m$), place a **bridge cell** of value $7$ at $(12r + 11, 12c + 5)$.
- Whenever tile $(r, c)$ has $E \in P_{\mathrm{out}}(\tau_{r,c})$ and $W \in P_{\mathrm{in}}(\tau_{r,c+1})$ (with $c + 1 \le C_{\max}$), place a **bridge cell** of value $7$ at $(12r + 5, 12c + 11)$.

Tile assignment (manifestly computable in $O(\log m)$ space):
- **Input column $c = 0$:**
  - $0 \le r < n - 1$: `FANOUT_NS_E` if $x_r = 1$, else `WIRE_V`.
  - $r = n - 1$: `TURN_NE` if $x_{n-1} = 1$, else `EMPTY`. *(In particular, if $n = 1$ and $x_0 = 0$, tile $(0, 0)$ is `EMPTY`, so $u = (0, 5)$ starts at $0$, adding $1$ grain yields $1 < 8$, nothing ever topples, and indeed a monotone circuit on a single false input evaluates to $0$!)*
  - $r \ge n$: `EMPTY`.
- **Gate bus columns $(c_k, c_k + 1)$ for $k = n, \dots, m - 1$, where $c_k := 2(k - n) + 1$:**
  - Column $c_k$ (tapping $a_k$): `WIRE_H` ($r < a_k$), `FANOUT_WE_S` ($r = a_k$), `CROSSOVER` ($a_k < r < k$), `TURN_NE` ($r = k$), `EMPTY` ($r > k$).
  - Column $c_k + 1$ (tapping $b_k$ and computing $g_k$): `WIRE_H` ($r < b_k$), `FANOUT_WE_S` ($r = b_k$), `CROSSOVER` ($b_k < r < k$), `AND` or `OR` ($r = k$), `EMPTY` ($r > k$).

Let $\mathcal{B}$ be the set of all placed bridge cells, set
$$u := (0, 5), \qquad v := \bigl(12(m - 1) + 5,\; 12 C_{\max} + 10\bigr), \qquad s^* := 13(m - 1 + C_{\max}) + 11,$$
and query round $t^* := s^* + 1 = 13(3m - 2n - 1) + 12$.

### Global Exactness Proof (Two Clean Steps)

**Step 1 (Global At-Most-Once Toppling & Zero Leakage for All $s \in [0, \infty)$).**
Define $N^* : \mathbb{Z}^2 \to \{0, 1\}$ to equal $N_{\tau_{r,c}}(p - (12r, 12c))$ inside each tile box $[12r, 12r+10] \times [12c, 12c+10]$, $1$ on each bridge cell $B \in \mathcal{B}$, and $0$ everywhere else. Notice the tile boxes and $\mathcal{B}$ are pairwise disjoint, and verify the super-stability inequality of Lemma 3 at every site $p \in \mathbb{Z}^2$:
- *Inside a tile box $\tau_{r,c}$:* Every non-port site $p$ has all its $N_M$-neighbors in $\mathrm{supp}(N^*)$ strictly inside the same tile box (since non-port perimeter cells of every tile have $N_\tau = 0$ and gap cells are not in $\mathcal{B}$). Every active port $p \in P(\tau_{r,c})$ has at most $1$ external $N_M$-neighbor in $\mathrm{supp}(N^*)$, namely its incident bridge cell $B \in \mathcal{B}$ (with $N^*(B) = 1$; note for $p = u = (0, 5)$, there is no incoming bridge, so the external term is $\mathbf{1}[p = u] = 1$!). Thus $g_0(p) + \mathbf{1}[p = u] + \sum_{q \in p + N_M} N^*(q) - 8\, N^*(p) \le 7$ by Lemma 4(1)!
- *On a bridge cell $B \in \mathcal{B}$:* $g_0(B) = 7$, $N^*(B) = 1$, and $B$ has exactly $2$ neighbors in $\mathrm{supp}(N^*)$ (its two incident port cells, each with $N^* \le 1$, since all flanking gap cells are $0$ and non-port perimeter cells have $N^* = 0$). Hence $7 + 2 - 8 = 1 \le 7$.
- *On any site $p \notin \mathrm{supp}(N^*) \cup \bigcup \text{tiles}$ (gap or exterior cell):* $g_0(p) = 0$ and $N^*(p) = 0$. Every gap cell is adjacent to at most $1$ bridge cell (since bridges lie at $(12r+11, 12c+5)$ and $(12r+5, 12c+11)$, whose mutual Chebyshev distance is $6 \ge 2$), its at most $2$ incident port cells, and possibly $1$ additional adjacent interior active cell of a flanking tile (e.g., on `FANOUT` / `WIRE` / `AND` / `OR`, a port-flanking gap cell sees at most $4$ active neighbors total; note every non-port perimeter cell has $N^* = 0$!). Hence the LHS is at most $0 + 4 = 4 \le 7$ everywhere! (Even at a tile corner $(12r+11, 12c+11)$, distance to every active port and bridge is $\ge 6$, giving $0$ neighbors in $\mathrm{supp}(N^*)$.)

By Lemma 3, **$N(s, p) \le N^*(p) \le 1$ for all $s \ge 0$ and all $p \in \mathbb{Z}^2$**! In particular, **every bridge cell $B \in \mathcal{B}$ topples at most once over all $s \in [0, \infty)$** (hence delivers at most $1$ grain per step to either endpoint), and **no non-port perimeter cell or gap/exterior cell ever topples over all $s \in [0, \infty)$** — so tiles interact **solely** through active bridges $\mathcal{B}$!

*(Note: if $n = 1$ and $x_0 = 0$, $u = (0, 5)$ lies in `EMPTY`, so $N^* = 0$ everywhere and nothing ever topples, correctly returning $0$.)*

**Step 2 (Causal Wavefront Induction for Exact Timing at $s_0(d) + 11$).**
Let $s_0(d) := 13d$. For every tile $(r, c)$ of depth $d = r + c$, let $\mathrm{val}_N(r, c), \mathrm{val}_W(r, c) \in \{0, 1\}$ denote the Boolean value of the circuit wire entering its active $N, W$ ports (with $\mathrm{val}_N(r, 0) = 1$ for all $0 \le r < n$ in the clock column, and $0$ if an active port has no incident bridge), and let $\mathrm{val}_q(r, c) = f_{\tau_{r,c}}(\mathrm{val})_q$ for $q \in P_{\mathrm{out}}(\tau_{r,c})$.

**Claim.** *For every $d = 0, 1, \dots, m - 1 + C_{\max}$, every tile $(r, c)$ with $r + c = d$, and every bridge $B \in \mathcal{B}$ leaving an active output port $q \in P_{\mathrm{out}}(\tau_{r,c})$:*
1. *(Silence before wavefront):* *No site inside tile $(r, c)$ topples at any step $s < s_0(d)$, and no bridge leaving $(r, c)$ topples at any step $s \le s_0(d) + 11$.*
2. *(Exact forward firing):* *$q$ first topples at step $s = s_0(d) + 11$ if $\mathrm{val}_q(r, c) = 1$, and does not topple at any step $s \le s_0(d) + 11$ if $\mathrm{val}_q(r, c) = 0$. Consequently, the outgoing bridge $B$ (if present) first topples at $s = s_0(d) + 12$ if $\mathrm{val}_q(r, c) = 1$, and does not topple at any $s \le s_0(d) + 12$ if $\mathrm{val}_q(r, c) = 0$.*

*Proof (by strong induction on $d$).*
Fix a tile $(r, c)$ of depth $d = r + c$.
- **Incoming grains on $P_{\mathrm{in}}(\tau_{r,c})$:** If $(r, c) = (0, 0)$, port $N = u$ receives $1$ grain at $s = 0$ and $0$ thereafter (and $W \notin P_{\mathrm{in}}$). Otherwise, each active input port $p \in P_{\mathrm{in}}(\tau_{r,c})$ is fed solely by a bridge $B_p$ leaving a depth-$(d - 1)$ tile (or has no incident bridge, hence receives $0$ grains forever). By the induction hypothesis at $d - 1$, $B_p$ does not topple at any $s \le s_0(d - 1) + 11 = s_0(d) - 2$, topples at $s_0(d - 1) + 12 = s_0(d) - 1$ iff $\mathrm{val}_p(r, c) = 1$ (delivering $+1$ grain to $p$ at step $s_0(d)$), and by Step 1 topples at most once over all $s \in [0, \infty)$ (delivering at most $1$ grain to $p$ at any step $s \ge s_0(d) + 1$).
- **Zero backward grains on $P_{\mathrm{out}}(\tau_{r,c})$ during $s \le s_0(d) + 11$:** We verify by contradiction (simultaneously across all depth-$d$ tiles) that no site in any tile of depth $d'' \ge d + 1$, and no bridge leaving any tile of depth $\ge d$, topples at any step $s \le s_0(d) + 11$. Suppose otherwise, and let $s_{\mathrm{bad}} \le s_0(d) + 11$ be the **smallest** such step. At all steps $s < s_{\mathrm{bad}}$, no bridge leaving depth $d$ has toppled yet, so every depth-$d$ tile has received zero backward grains on $P_{\mathrm{out}}$ throughout $[0, s_{\mathrm{bad}} - 1]$ (and received $\le 1$ grain/step on $P_{\mathrm{in}}$ from $s_0(d) + 1$ onward, with $\mathrm{val}_p$ at $s_0(d)$). Hence by Lemma 4(2) (and causality at steps $< s_{\mathrm{bad}}$), no output port $q$ of any depth-$d$ tile topples at any step $s \le s_{\mathrm{bad}} - 1 \le s_0(d) + 10$. Consequently, every bridge leaving depth $d$ receives $0$ grains from **both** sides at all steps $s \le s_{\mathrm{bad}} - 1$ (it stays $7 < 8$, so it cannot topple at $s_{\mathrm{bad}}$), and every site in every tile of depth $\ge d + 1$ receives $0$ grains at all steps $s \le s_{\mathrm{bad}} - 1$ (since no bridge leaving depth $d$ has toppled, so it cannot topple at $s_{\mathrm{bad}}$) — contradiction!
  - Therefore, throughout $s \in [s_0(d), s_0(d) + 11]$, tile $(r, c)$ receives **exactly** $\mathrm{val}_p(r, c)$ at $s = s_0(d)$ on $p \in P_{\mathrm{in}}(\tau_{r,c})$, at most $1$ grain/step on $P_{\mathrm{in}}(\tau_{r,c})$ at $s \in [s_0(d) + 1, s_0(d) + 11]$, and **zero** grains on $P_{\mathrm{out}}(\tau_{r,c})$!
  - By Lemma 4(2) (shifted by $s_0(d)$), every active output port $q \in P_{\mathrm{out}}(\tau_{r,c})$ first topples at $s = s_0(d) + 11$ iff $\mathrm{val}_q(r, c) = 1$, and does not topple at any $s \le s_0(d) + 11$ iff $\mathrm{val}_q(r, c) = 0$.
  - Moreover, no site in any depth-$\ge (d + 1)$ tile receives any grain before $s_0(d) + 13$ (because bridges leaving depth $d$ do not topple before $s_0(d) + 12$), so every outgoing bridge $B_q$ receives $0$ grains from depth $d + 1$ at all $s \le s_0(d) + 12$. Hence $B_q$ becomes $8$ and topples at $s_0(d) + 12$ iff $\mathrm{val}_q(r, c) = 1$ (delivering $+1$ to depth $d + 1$ at $s_0(d) + 13 = s_0(d + 1)$), and stays $7$ through $s_0(d) + 12$ iff $\mathrm{val}_q(r, c) = 0$! This completes the induction step to $d + 1$.

Applying the Claim at the output tile $(m - 1, C_{\max})$ yields: $v$ topples at step $s^* = 13(m - 1 + C_{\max}) + 11$ (round $t^* = s^* + 1 = 13(3m - 2n - 1) + 12$) **if and only if** $C(x_0, \dots, x_{n-1}) = 1$!

Finally, the active configuration fits inside $[0, 12m] \times [0, 24m]$ (at most $O(m^2)$ nonzero sites in $\{0, \dots, 7\}$), $t^* = O(m)$, and every site's value is determined locally by inspecting at most one gate $g_k$ (or one input $x_r$) and the fixed $10$-tile lookup table. Hence the reduction is computable in deterministic logspace ($\le_m^{\mathsf{L}}$). $\blacksquare$
