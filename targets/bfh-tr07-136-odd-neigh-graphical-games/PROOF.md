# `NP`-Completeness for Strongly Anonymous Graphical Games with Every Odd Neighborhood Size $d \ge 5$

**Target:** Felix Brandt, Felix Fischer, and Markus Holzer, *"Equilibria of Graphical Games with Symmetries"*, ECCC TR07-136 (2007), §6 (pp. 13–14); *WINE 2008* (`DOI:10.1007/978-3-540-92185-1_27`); *Theoret. Comput. Sci.* 412(8–10):675–685, 2011 (`DOI:10.1016/j.tcs.2010.11.002`), §6 (pp. 23–24).

Following `TR07-136` §2 (`TCS 2011` §2, Definition 2), a **2-action, 2-payoff strongly anonymous** (called *self-symmetric* in `TCS 2011`) **graphical game** of exact neighborhood size $d$ consists of a finite player set $N$, a directed neighborhood map $\nu : N \to 2^N$ with $i \notin \nu(i)$ and $|\nu(i)| = d$ for every $i \in N$ (simple directed graph, no self-loops, no parallel edges), action set $\{0, 1\}$ for every player, and a single shared payoff function $p : \{0, 1, \dots, d + 1\} \to \{0, 1\}$ such that under any profile $s \in \{0, 1\}^N$, player $i$ receives payoff $p(s_i + w_i(s))$, where $w_i(s) := \sum_{j \in \nu(i)} s_j \in \{0, \dots, d\}$.

Define the best-response correspondence $\mathrm{br}_p : \{0, \dots, d\} \to \{\{0\}, \{1\}, \{0, 1\}\}$ by
$$\mathrm{br}_p(w) := \begin{cases} \{1\} & \text{if } p(w + 1) > p(w), \\ \{0\} & \text{if } p(w) > p(w + 1), \\ \{0, 1\} & \text{if } p(w) = p(w + 1). \end{cases}$$
A profile $s \in \{0, 1\}^N$ is a **pure Nash equilibrium** if and only if $s_i \in \mathrm{br}_p(w_i(s))$ for every $i \in N$.

**Main Theorem.** For **every** fixed odd integer $d \ge 5$, there exists an explicit palindromic payoff function $p_d : \{0, \dots, d + 1\} \to \{0, 1\}$ (satisfying $p_d(0) = p_d(d+1) = 0$ and $p_d(1) = p_d(d) = 1$) such that deciding whether a strongly anonymous (self-symmetric) 2-action, 2-payoff graphical game with payoff $p_d$ and exact neighborhood size $|\nu(i)| = d$ for all $i \in N$ admits a pure Nash equilibrium is **`NP`-complete** (and counting pure Nash equilibria is **`#P`-hard**).

Combined with Corollary 3 of `TR07-136` ($d \le 3$ in `P`) and Theorem 4 of `TR07-136` / Theorem 5 of `TCS 2011` (all even $d \ge 4$ `NP`-complete), the exact complexity threshold for constant neighborhood size $d$ is: **in `P` for $d \le 3$, and `NP`-complete for every fixed integer $d \ge 4$.**

*(Scope note: this settles all constant odd neighborhood sizes $d \ge 5$ and the constant-$d$ threshold. Growing neighborhood sizes $d = d(n)$, mixed equilibria for weak symmetry/anonymity, and generalized SAT with matchings are not addressed.)*

---

## 1. The Universal Payoff Family $p_d$ (All Odd $d \ge 5$)

Fix any odd integer $d \ge 5$, and write $k := \frac{d - 5}{2} \in \mathbb{Z}_{\ge 0}$. Define $p_d : \{0, \dots, d + 1\} \to \{0, 1\}$ by:

- **Case A ($d = 4q + 1$, $q \ge 1$, so $k = 2q - 2$ is even):**
  Place the $7$-tuple $(0, 1, 1, 0, 1, 1, 0)$ at indices $k, k+1, \dots, k+6$, and alternate outside:
  $$p_d(s) := \begin{cases}
  (0, 1, 1, 0, 1, 1, 0)_{s - k} & \text{if } k \le s \le k + 6, \\
  s \bmod 2 & \text{if } s < k \text{ or } s > k + 6.
  \end{cases}$$
  Check boundaries: $p_d(k) = 0 = k \bmod 2$ and $p_d(k+6) = 0 = (k+6) \bmod 2$, so $p_d$ strictly alternates on $\{0, \dots, k\}$ and on $\{k+6, \dots, d+1\}$. Thus $p_d(0) = 0$, $p_d(1) = 1$, $p_d(d) = 1$, $p_d(d+1) = 0$ (since $d + 1 = 4q + 2$ is even). Also $p_d(d + 1 - s) = p_d(s)$ for all $s$ (palindromic, since $d + 1 - (k + j) = k + (6 - j)$).

  Its best-response table $\mathrm{br}_{p_d}(w)$ has **exactly two** ties, at $w \in \{k + 1, k + 4\} = \{2q - 1, 2q + 2\}$:
  $$\mathrm{br}_{p_d}(k + j) = \begin{cases}
  \{1\} & j = 0, \\ \{0, 1\} & j = 1, \\ \{0\} & j = 2, \\ \{1\} & j = 3, \\ \{0, 1\} & j = 4, \\ \{0\} & j = 5,
  \end{cases}$$
  and for $w < k$ or $w > k + 5$: $\mathrm{br}_{p_d}(w) = \{1 - (w \bmod 2)\}$. In particular, $\mathrm{br}_{p_d}(2q) = \mathrm{br}_{p_d}(k+2) = \{0\}$ and $\mathrm{br}_{p_d}(2q+1) = \mathrm{br}_{p_d}(k+3) = \{1\}$.

- **Case B ($d = 4q + 3$, $q \ge 1$, so $k = 2q - 1$ is odd):**
  Place the $7$-tuple $(1, 0, 0, 1, 0, 0, 1)$ at indices $k, k+1, \dots, k+6$, and alternate outside:
  $$p_d(s) := \begin{cases}
  (1, 0, 0, 1, 0, 0, 1)_{s - k} & \text{if } k \le s \le k + 6, \\
  s \bmod 2 & \text{if } s < k \text{ or } s > k + 6.
  \end{cases}$$
  Check boundaries: $p_d(k) = 1 = k \bmod 2$ and $p_d(k+6) = 1 = (k+6) \bmod 2$, so $p_d(0) = 0$, $p_d(1) = 1$, $p_d(d) = 1$, $p_d(d+1) = 0$ (since $d + 1 = 4q + 4$ is even), and $p_d(d + 1 - s) = p_d(s)$ for all $s$ (palindromic).

  Its best-response table $\mathrm{br}_{p_d}(w)$ has **exactly two** ties, at $w \in \{k + 1, k + 4\} = \{2q, 2q + 3\}$:
  $$\mathrm{br}_{p_d}(k + j) = \begin{cases}
  \{0\} & j = 0, \\ \{0, 1\} & j = 1, \\ \{1\} & j = 2, \\ \{0\} & j = 3, \\ \{0, 1\} & j = 4, \\ \{1\} & j = 5,
  \end{cases}$$
  and for $w < k$ or $w > k + 5$: $\mathrm{br}_{p_d}(w) = \{1 - (w \bmod 2)\}$. In particular, $\mathrm{br}_{p_d}(2q+1) = \mathrm{br}_{p_d}(k+2) = \{1\}$ and $\mathrm{br}_{p_d}(2q+2) = \mathrm{br}_{p_d}(k+3) = \{0\}$.

*(Note: in both cases, for all $w \in \{0, \dots, d\} \setminus \{k+1, k+4\}$, $\mathrm{br}_{p_d}(w)$ is a singleton.)*

---

## 2. Reduction Overview (From Monotone `NAE-3-SAT`)

Recall **Monotone `NAE-3-SAT`** (equivalently, 2-colorability of 3-uniform hypergraphs; Schaefer 1978, Lovász 1973): given $n$ Boolean variables $z_1, \dots, z_n$ and $m$ clauses $C_r = \{z_{i_r}, z_{j_r}, z_{\ell_r}\}$ ($i_r, j_r, \ell_r$ distinct), decide whether there is an assignment $z \in \{0, 1\}^n$ such that in every clause $C_r$, $z_{i_r} + z_{j_r} + z_{\ell_r} \in \{1, 2\}$. This problem is `NP`-complete (and its counting version `#Monotone-NAE-3-SAT` is `#P`-complete).

Membership of our graphical-game problem in `NP` is immediate: guess $s \in \{0, 1\}^N$ and check $s_i \in \mathrm{br}_{p_d}(w_i(s))$ for every $i \in N$ in polynomial time.

For hardness, fix an odd $d \ge 5$. For each variable $z_i$ ($1 \le i \le n$), we construct a **self-contained variable gadget $V_i$** (all neighborhoods inside $V_i$, size $O_d(1)$) whose pure equilibria project onto **precisely two** complementary assignments on designated disjoint subsets $A_i, B_i \subseteq V_i$ of size $|A_i|, |B_i| \ge 2q + 2$ — namely $(A_i \equiv 0, B_i \equiv 1)$ and $(A_i \equiv 1, B_i \equiv 0)$, representing $z_i = 0$ and $z_i = 1$ respectively — each with exactly $2^{B_d}$ internal extensions (giving $2^{B_d + 1}$ pure equilibria total, where $B_d = 0$ for $d = 5$ and $d = 4q + 3$, and $B_d = \binom{d}{2q}^3\binom{d}{2q-1}$ for $d = 4q + 1, q \ge 2$). (We construct $V_i$ in §4 below.)

Notice that for **self-contained** subgames, if a newly added player $u$ has $\nu(u) \subseteq N_{\text{old}}$, then $s$ is a pure equilibrium of $N_{\text{old}} \cup \{u\}$ iff $s|_{N_{\text{old}}}$ is a pure equilibrium of $N_{\text{old}}$ and $s_u \in \mathrm{br}_{p_d}(w_u(s))$.

---

## 3. Cloning and the 3-Player `NAE(a, b, c)` Clause Gadget

**Lemma 1 (1-player cloning and negation).** Given $V_i$ with $|A_i|, |B_i| \ge 2q + 2$ ($A_i \equiv z_i$, $B_i \equiv 1 - z_i$):
- **Case A ($d = 4q + 1, q \ge 1$):** Adding a fresh player $u$ observing $2q$ distinct vertices of $B_i$ and $2q + 1$ distinct vertices of $A_i$ (total $4q + 1 = d$) forces $s_u = z_i$ uniquely (for $z_i = 0$, $w_u = 2q = k+2$ gives $\mathrm{br} = \{0\}$; for $z_i = 1$, $w_u = 2q+1 = k+3$ gives $\mathrm{br} = \{1\}$). Swapping the roles of $A_i$ and $B_i$ forces $s_u = 1 - z_i$ uniquely.
- **Case B ($d = 4q + 3, q \ge 1$):** Adding a fresh player $u$ observing $2q + 2$ distinct vertices of $B_i$ and $2q + 1$ distinct vertices of $A_i$ (total $4q + 3 = d$) forces $s_u = z_i$ uniquely (for $z_i = 0$, $w_u = 2q+2 = k+3$ gives $\mathrm{br} = \{0\}$; for $z_i = 1$, $w_u = 2q+1 = k+2$ gives $\mathrm{br} = \{1\}$). Swapping $A_i$ and $B_i$ forces $s_u = 1 - z_i$ uniquely.

In particular, for every variable $z_i$, we can create arbitrarily many distinct fresh clones of $z_i$ and of $1 - z_i$ (each using only $1$ player, with all edges directed into $V_i$). $\square$

**Lemma 2 (3-player `NAE(a, b, c)` clause gadget).** For any clause $C = \{z_i, z_j, z_\ell\}$, let $a, b, c$ be three fresh clones of $z_i, z_j, z_\ell$ (by Lemma 1). Set
$$p_x := \begin{cases} 2q & \text{in Case A } (d = 4q+1), \\ 2q + 1 & \text{in Case B } (d = 4q+3), \end{cases} \qquad p_y := k = \frac{d - 5}{2} \ge 0.$$
Using Lemma 1 anchored on $V_i$ (or any fixed variable gadget, e.g. $V_1$), create $p_x$ fresh complementary clone pairs $(u_r, \bar{u}_r)$ ($s_{u_r} + s_{\bar{u}_r} = 1$) forming a set $P_x$ of $2p_x = d - 1$ distinct vertices, and $p_y$ fresh complementary clone pairs $(v_r, \bar{v}_r)$ ($s_{v_r} + s_{\bar{v}_r} = 1$) forming a set $P_y$ of $2p_y = d - 5$ distinct vertices (all disjoint from $\{a, b, c\}$ and from other clauses). Add three fresh players $x, x', y$ with
$$\nu(x) := P_x \cup \{y\}, \qquad \nu(x') := P_x \cup \{y\}, \qquad \nu(y) := P_y \cup \{x, x', a, b, c\}.$$
Then $|\nu(x)| = |\nu(x')| = (d - 1) + 1 = d$ and $|\nu(y)| = (d - 5) + 5 = d$, with no self-loops and no multi-edges. Moreover, given any equilibrium values $(z_i, z_j, z_\ell) \in \{0, 1\}^3$, let $\Sigma := z_i + z_j + z_\ell \in \{0, 1, 2, 3\}$. Then:
- if $\Sigma \in \{0, 3\}$, there is **no** valid extension $(s_x, s_{x'}, s_y) \in \{0, 1\}^3$;
- if $\Sigma \in \{1, 2\}$, there are **exactly two** valid extensions $(s_x, s_{x'}, s_y) \in \{0, 1\}^3$.

*Proof.* Since $P_x$ has sum $p_x$ and $P_y$ has sum $p_y$ in every equilibrium, we have $w_x = w_{x'} = p_x + s_y$ and $w_y = k + s_x + s_{x'} + \Sigma$.

- **Case A ($d = 4q+1$, $p_x = 2q = k+2$):** $\mathrm{br}_{p_d}(k+2) = \{0\}$ and $\mathrm{br}_{p_d}(k+3) = \{1\}$, so $x$ and $x'$ are forced to $s_x = s_{x'} = s_y$. Thus $w_y = k + 2s_y + \Sigma$, and $(s_y, s_y, s_y)$ is valid iff $s_y \in \mathrm{br}_{p_d}(k + 2s_y + \Sigma)$. Checking $\mathrm{br}_{p_d}(k + \cdot) = (\{1\}, \{0,1\}, \{0\}, \{1\}, \{0,1\}, \{0\})$:
  - $\Sigma = 0$: $s_y = 0 \Rightarrow \mathrm{br}(k+0) = \{1\}$ (✗); $s_y = 1 \Rightarrow \mathrm{br}(k+2) = \{0\}$ (✗). Count: $0$.
  - $\Sigma = 1$: $s_y = 0 \Rightarrow \mathrm{br}(k+1) = \{0,1\}$ (✓); $s_y = 1 \Rightarrow \mathrm{br}(k+3) = \{1\}$ (✓). Valid: $(0,0,0), (1,1,1)$. Count: $2$.
  - $\Sigma = 2$: $s_y = 0 \Rightarrow \mathrm{br}(k+2) = \{0\}$ (✓); $s_y = 1 \Rightarrow \mathrm{br}(k+4) = \{0,1\}$ (✓). Valid: $(0,0,0), (1,1,1)$. Count: $2$.
  - $\Sigma = 3$: $s_y = 0 \Rightarrow \mathrm{br}(k+3) = \{1\}$ (✗); $s_y = 1 \Rightarrow \mathrm{br}(k+5) = \{0\}$ (✗). Count: $0$.

- **Case B ($d = 4q+3$, $p_x = 2q+1 = k+2$):** $\mathrm{br}_{p_d}(k+2) = \{1\}$ and $\mathrm{br}_{p_d}(k+3) = \{0\}$, so $x$ and $x'$ are forced to $s_x = s_{x'} = 1 - s_y$. Thus $w_y = k + 2(1 - s_y) + \Sigma$, and $(1-s_y, 1-s_y, s_y)$ is valid iff $s_y \in \mathrm{br}_{p_d}(k + 2 - 2s_y + \Sigma)$. Checking $\mathrm{br}_{p_d}(k + \cdot) = (\{0\}, \{0,1\}, \{1\}, \{0\}, \{0,1\}, \{1\})$:
  - $\Sigma = 0$: $s_y = 0 \Rightarrow \mathrm{br}(k+2) = \{1\}$ (✗); $s_y = 1 \Rightarrow \mathrm{br}(k+0) = \{0\}$ (✗). Count: $0$.
  - $\Sigma = 1$: $s_y = 0 \Rightarrow \mathrm{br}(k+3) = \{0\}$ (✓); $s_y = 1 \Rightarrow \mathrm{br}(k+1) = \{0,1\}$ (✓). Valid: $(1,1,0), (0,0,1)$. Count: $2$.
  - $\Sigma = 2$: $s_y = 0 \Rightarrow \mathrm{br}(k+4) = \{0,1\}$ (✓); $s_y = 1 \Rightarrow \mathrm{br}(k+2) = \{1\}$ (✓). Valid: $(1,1,0), (0,0,1)$. Count: $2$.
  - $\Sigma = 3$: $s_y = 0 \Rightarrow \mathrm{br}(k+5) = \{1\}$ (✗); $s_y = 1 \Rightarrow \mathrm{br}(k+3) = \{0\}$ (✗). Count: $0$.

Notice that distinct clause gadgets do not observe one another, so the number of pure equilibria of the full game is exactly $2^{n B_d + m}$ times the number of satisfying assignments of the monotone `NAE-3-SAT` instance! $\square$

---

## 4. Construction of the Variable Gadget $V_a$

It remains to exhibit, for every odd $d \ge 5$, a constant-size simple $d$-outregular directed graph $V_a$ with payoff $p_d$ whose pure equilibria project onto **precisely two** assignments $(A \equiv 0, B \equiv 1)$ and $(A \equiv 1, B \equiv 0)$ on disjoint subsets $A, B \subseteq V_a$ of size $|A|, |B| \ge 2q + 2$, each with exactly $2^{B_d}$ extensions ($2^{B_d + 1}$ pure equilibria total).

### 4.1. Subcase $d = 5$ ($q = 1, k = 0$)

Let $V_a = \{0, 1, \dots, 9\}$ with $A = \{0, 2, 4, 6, 8\}$ and $B = \{1, 3, 5, 7, 9\}$ ($|A| = |B| = 5 \ge 4 = 2q + 2$). For each $i \in \{0, 1, 2, 3, 4\}$ (indices mod $5$), set
$$\nu(2i) := \{2((i+j)\bmod 5)+1 : j \in \{0,1,2,3\}\} \cup \{2((i+1)\bmod 5)\},$$
$$\nu(2i+1) := \{2((i+j)\bmod 5) : j \in \{0,1,2,3\}\} \cup \{2((i+1)\bmod 5)+1\}.$$
Each vertex has exactly $5$ distinct neighbors (no self-loops). Recall $\mathrm{br}_{p_5} = (\{1\}, \{0,1\}, \{0\}, \{1\}, \{0,1\}, \{0\})$. Exhaustive enumeration over all $2^{10} = 1024$ profiles (verified in `verify.py`) confirms that the **only** two pure Nash equilibria are $(0,1,0,1,0,1,0,1,0,1)$ and $(1,0,1,0,1,0,1,0,1,0)$.

### 4.2. Subcase $d = 4q + 3$ ($q \ge 1, k = 2q - 1$)

Let $n := d + 3 = 4q + 6$, $V_a := \mathbb{Z}_n$, $A := \{0, 2, \dots, n - 2\}$, $B := \{1, 3, \dots, n - 1\}$ (so $|A| = |B| = 2q + 3 \ge 2q + 2$), and set
$$\nu(i) := \{i + 1, i + 2, \dots, i + d\} \bmod n = \mathbb{Z}_n \setminus \{i, i - 1, i - 2\}.$$
Clearly $|\nu(i)| = d$ and $i \notin \nu(i)$.

**Lemma 3.** The pure Nash equilibria of $(V_a, \nu, p_d)$ are precisely the two alternating profiles $\mathrm{alt}_0$ ($s_i = i \bmod 2$) and $\mathrm{alt}_1$ ($s_i = 1 - (i \bmod 2)$).

*Proof.* Let $s \in \{0, 1\}^{\mathbb{Z}_n}$ be any pure equilibrium, and set $W := \sum_{j \in \mathbb{Z}_n} s_j$. For every $i \in \mathbb{Z}_n$, we have
$$w_i(s) = W - (s_{i-2} + s_{i-1} + s_i).$$
1. **Tail exclusion ($W \ge 2q + 7$ or $W \le 2q - 1$):** Suppose $W \ge 2q + 7$. Then $w_i(s) \ge W - 3 \ge 2q + 4 = k + 5$ for all $i$. On $\{k+5, \dots, d\}$, $\mathrm{br}_{p_d}(w) = \{1 - (w \bmod 2)\}$, so every $i$ satisfies
   $$s_i \equiv 1 + W - s_{i-2} - s_{i-1} - s_i \pmod 2 \iff s_{i-2} + s_{i-1} \equiv W + 1 \pmod 2.$$
   If $W$ is even, then $s_{i-2} \neq s_{i-1}$ for all $i$, forcing $s$ to alternate and hence $W = n/2 = 2q + 3 < 2q + 7$, a contradiction. If $W$ is odd, then $s_{i-2} = s_{i-1}$ for all $i$, forcing $s \in \{0^n, 1^n\}$ and hence $W \in \{0, n\}$ (even), a contradiction.
   If $W \le 2q - 1$, then by palindromic symmetry $p_d(d + 1 - s) = p_d(s)$, the complement $\bar{s} = 1^n - s$ is also a pure equilibrium with weight $n - W \ge (4q + 6) - (2q - 1) = 2q + 7$, impossible.

2. **Middle window ($W \in \{2q, \dots, 2q + 6\}$):** By palindromic symmetry, we may assume $W = 2q + 3 + \delta$ with $\delta \in \{0, 1, 2, 3\}$. Write $w_i(s) = 2q + w_{\mathrm{rel}}(s_{i-2}, s_{i-1}, s_i)$, where $w_{\mathrm{rel}}(a, b, c) := 3 + \delta - (a + b + c)$. Since $\mathrm{br}_{p_d}(2q + t)$ equals $\{0, 1\}$ for $t \in \{0, 3\}$, $\{1\}$ for $t = 1$, $\{0\}$ for $t = 2$, and $\{1 - (t \bmod 2)\}$ for all other $t \in [-2q, 2q + 3]$ (note $2q$ is even, so $(2q + t) \bmod 2 = t \bmod 2$; and $0 \le w_i \le d$ holds for all reachable triples — the sole exception $q = 1, \delta = 3, (a,b,c) = (0,0,0)$ would require $3$ consecutive zeros when $n - W = 10 - 8 = 2$), the condition $c \in \mathrm{br}_{p_d}(2q + w_{\mathrm{rel}}(a,b,c))$ defines a directed graph $D_\delta$ on the $4$ states $\{0, 1\}^2$ with edges $(a, b) \to (b, c)$ such that every equilibrium $s$ corresponds to a closed walk of length $n = 4q + 6$ and total edge-label sum $\sum c = W$:
   - **$\delta = 3$ ($W = 2q + 6$):** Edges are $(0,1)\to(1,0),(1,1)$, $(1,0)\to(0,0),(0,1)$, $(1,1)\to(1,1)$, and $(0,0)$ has no outgoing edge. Any closed walk either stays at $(1,1)$ forever ($W = n = 4q + 6 \neq 2q + 6$, since $q \ge 1$) or stays in $\{(0,1),(1,0)\}$ ($W = n/2 = 2q + 3 \neq 2q + 6$). No equilibrium.
   - **$\delta = 2$ ($W = 2q + 5$):** Edges are $(0,0)\to(0,0),(0,1)$, $(0,1)\to(1,1)$, $(1,1)\to(1,0)$, $(1,0)\to(0,1)$. Since no edge enters $(0,0)$ from outside, any closed walk either stays at $(0,0)$ forever ($W = 0 \neq 2q + 5$) or traverses the unique 3-cycle $(0,1)\to(1,1)\to(1,0)\to(0,1)$, which has weight $W = \frac{2}{3}n = \frac{8q+12}{3}$. Setting $\frac{8q+12}{3} = 2q + 5$ yields $2q = 3$, impossible for integer $q$. No equilibrium.
   - **$\delta = 1$ ($W = 2q + 4$):** Edges are $(0,0)\to(0,1)$, $(0,1)\to(1,0)$, $(1,0)\to(0,0)$, $(1,1)\to(1,0),(1,1)$. Since no edge enters $(1,1)$ from outside, any closed walk either stays at $(1,1)$ forever ($W = n = 4q + 6 \neq 2q + 4$) or traverses the unique 3-cycle $(0,0)\to(0,1)\to(1,0)\to(0,0)$, which has weight $W = \frac{1}{3}n = \frac{4q+6}{3} < 2q + 4$ for all $q \ge 1$. No equilibrium.
   - **$\delta = 0$ ($W = 2q + 3$):** Edges are $(0,0)\to(0,0)$, $(0,1)\to(1,0),(1,1)$, $(1,0)\to(0,0),(0,1)$, $(1,1)\to(1,1)$. Both $(0,0)$ and $(1,1)$ are absorbing sinks; any closed walk visiting either stays there forever ($W \in \{0, n\} \neq 2q + 3$). Thus every step lies in $(0,1) \leftrightarrow (1,0)$, so $s \in \{\mathrm{alt}_0, \mathrm{alt}_1\}$.

Conversely, in both $\mathrm{alt}_0$ and $\mathrm{alt}_1$, every $s_i = 0$ sees $w_i = (2q+3) - 1 = 2q+2 = k+3$ ($\mathrm{br} = \{0\}$), and every $s_i = 1$ sees $w_i = (2q+3) - 2 = 2q+1 = k+2$ ($\mathrm{br} = \{1\}$). Hence $\{\mathrm{alt}_0, \mathrm{alt}_1\}$ is the exact equilibrium set. $\square$

### 4.3. Subcase $d = 4q + 1$ ($q \ge 2, k = 2q - 2$)

Start with a complete bipartite graph $K_{d, d}$ on disjoint sets $A, B$ of size $|A| = |B| = d = 4q + 1 \ge 2q + 2$: every $a \in A$ has $\nu(a) := B$ and every $b \in B$ has $\nu(b) := A$ (each of exact size $d$).

Let $W_A := \sum_{a \in A} s_a$ and $W_B := \sum_{b \in B} s_b$. In any pure equilibrium of $K_{d, d}$, if $W_B \notin \{k+1, k+4\}$, then $\mathrm{br}_{p_d}(W_B)$ is a singleton $\{c\}$, forcing $W_A = cd \in \{0, d\}$, whereupon $\mathrm{br}_{p_d}(W_A) = \{1 - c\}$ forces $W_B = (1 - c)d$. By symmetry if $W_A \notin \{k+1, k+4\}$, every equilibrium of $K_{d, d}$ satisfies
$$(W_A, W_B) \in \{(0, d), (d, 0)\} \cup \{2q - 1, 2q + 2\}^2.$$

Now define a **balanced pair** $(S_1, S_2)$ to be any pair of subsets $S_1 = S_{1A} \sqcup S_{1B}$ and $S_2 = S_{2A} \sqcup S_{2B}$ of $A \cup B$ with
$$|S_{1A}| = |S_{1B}| = 2q, \qquad |S_{2A}| = 2q, \qquad |S_{2B}| = 2q - 1$$
(note $|S_1| = 4q = d - 1$ and $|S_2| = 4q - 1 = d - 2$). For **every** balanced pair $(S_1, S_2)$, add three fresh gadget vertices $x, x', y$ with
$$\nu(x) := S_1 \cup \{y\}, \qquad \nu(x') := S_1 \cup \{y\}, \qquad \nu(y) := S_2 \cup \{x, x'\}$$
(each of exact size $d$; since $d$ is a fixed constant, the total size of $V_a$ is a fixed constant $2d + 3\binom{d}{2q}^3\binom{d}{2q-1} = O_d(1)$).

Write $\sigma_1 := \sum_{v \in S_1} s_v$ and $\sigma_2 := \sum_{v \in S_2} s_v$. Note that for any balanced pair $(S_1, S_2)$:
- **Survival of $(0, d)$ and $(d, 0)$:** In both $(A \equiv 0, B \equiv 1)$ and $(A \equiv 1, B \equiv 0)$, we have $\sigma_1 = 2q = k + 2$ and $\sigma_2 \in \{2q - 1, 2q\} = \{k + 1, k + 2\}$.
  - Since $\mathrm{br}_{p_d}(k+2) = \{0\}$ and $\mathrm{br}_{p_d}(k+3) = \{1\}$, $x$ and $x'$ satisfy $s_x = s_{x'} = s_y$, giving $w_y = k + 2s_y + (\sigma_2 - k)$.
  - If $\sigma_2 = k + 1$: both $(0,0,0)$ ($w_y = k + 1$, $0 \in \{0, 1\}$) and $(1,1,1)$ ($w_y = k + 3$, $1 \in \{1\}$) are valid;
  - If $\sigma_2 = k + 2$: both $(0,0,0)$ ($w_y = k + 2$, $0 \in \{0\}$) and $(1,1,1)$ ($w_y = k + 4$, $1 \in \{0, 1\}$) are valid.
  Hence both $(A \equiv 0, B \equiv 1)$ and $(A \equiv 1, B \equiv 0)$ extend to **exactly $2^{B_d}$** pure equilibria of $V_a$ (where $B_d := \binom{d}{2q}^3\binom{d}{2q-1}$ is the constant number of balanced pairs; distinct triples $(x, x', y)$ do not observe one another), giving $2^{B_d + 1}$ pure equilibria of $V_a$ in total.

- **Elimination of all four bad pairs $(W_A, W_B) \in \{2q - 1, 2q + 2\}^2$:** Notice that if a balanced pair $(S_1, S_2)$ achieves $\sigma_1 = 2q = k+2$ and $\sigma_2 \in \{2q - 2, 2q + 1\} = \{k, k + 3\}$, then $s_x = s_{x'} = s_y$ is forced, leaving no valid $s_y$:
  - if $\sigma_2 = k$: $s_y = 0 \Rightarrow w_y = k$ ($\mathrm{br} = \{1\}$, ✗); $s_y = 1 \Rightarrow w_y = k+2$ ($\mathrm{br} = \{0\}$, ✗).
  - if $\sigma_2 = k + 3$: $s_y = 0 \Rightarrow w_y = k+3$ ($\mathrm{br} = \{1\}$, ✗); $s_y = 1 \Rightarrow w_y = k+5$ ($\mathrm{br} = \{0\}$, ✗).

  We exhibit explicit counts $(o_{1A}, o_{1B})$ (number of $1$s chosen in $S_{1A}, S_{1B}$) and $(o_{2A}, o_{2B})$ (number of $1$s chosen in $S_{2A}, S_{2B}$) feasible for every $q \ge 2$ (recall $|A| = |B| = 4q + 1$, $|S_{1A}| = |S_{1B}| = |S_{2A}| = 2q$, $|S_{2B}| = 2q - 1$):
  1. $(W_A, W_B) = (2q-1, 2q-1)$ ($2q-1$ ones, $2q+2$ zeros in each part): take $(o_{1A}, o_{1B}) = (q, q)$ ($\sigma_1 = 2q$) and $(o_{2A}, o_{2B}) = (q-1, q-1)$ ($\sigma_2 = 2q - 2 = k$). Zero counts needed: $(q, q)$ and $(q+1, q)$, all within $[0, 2q-1]$ and $[0, 2q+2]$ for all $q \ge 2$.
  2. $(W_A, W_B) = (2q+2, 2q+2)$ ($2q+2$ ones, $2q-1$ zeros in each part): take $(o_{1A}, o_{1B}) = (q, q)$ ($\sigma_1 = 2q$) and $(o_{2A}, o_{2B}) = (q+1, q)$ ($\sigma_2 = 2q + 1 = k+3$). Zero counts needed: $(q, q)$ and $(q-1, q-1)$, all within $[0, 2q+2]$ and $[0, 2q-1]$ for all $q \ge 2$.
  3. $(W_A, W_B) = (2q-1, 2q+2)$ ($A$: $2q-1$ ones, $2q+2$ zeros; $B$: $2q+2$ ones, $2q-1$ zeros): take $(o_{1A}, o_{1B}) = (q-1, q+1)$ ($\sigma_1 = 2q$; zeros: $q+1 \le 2q+2$, $q-1 \le 2q-1$) and $(o_{2A}, o_{2B}) = (q-1, q-1)$ ($\sigma_2 = 2q-2 = k$; zeros: $q+1 \le 2q+2$, $q \le 2q-1$ since $q \ge 2$).
  4. $(W_A, W_B) = (2q+2, 2q-1)$ ($A$: $2q+2$ ones, $2q-1$ zeros; $B$: $2q-1$ ones, $2q+2$ zeros): take $(o_{1A}, o_{1B}) = (q+1, q-1)$ ($\sigma_1 = 2q$; zeros: $q-1 \le 2q-1$, $q+1 \le 2q+2$) and $(o_{2A}, o_{2B}) = (q-1, q-1)$ ($\sigma_2 = 2q-2 = k$; zeros: $q+1 \le 2q-1$ since $q \ge 2$, $q \le 2q+2$).

Therefore every pure equilibrium of $V_a$ restricts to either $(A \equiv 0, B \equiv 1)$ or $(A \equiv 1, B \equiv 0)$, and each extends in exactly $2^{B_d}$ ways to a pure equilibrium of $V_a$. $\square$

---

## 5. Proof of Main Theorem

Given a fixed odd $d \ge 5$ and a Monotone `NAE-3-SAT` instance $\varphi$ on $n$ variables and $m$ clauses:
1. Create $n$ disjoint copies $V_1, \dots, V_n$ of the variable gadget $V_a$ from §4 (size $O_d(n)$).
2. For each of the $m$ clauses $C_r = \{z_{i_r}, z_{j_r}, z_{\ell_r}\}$, create the fresh clones and 3-player `NAE` gadget from Lemma 1 and Lemma 2 (size $O_d(m)$).

The resulting directed graph has size $O_d(n + m)$, is constructed in polynomial time (linear time for fixed $d$), has no self-loops or multi-edges, has exact out-degree $|\nu(i)| = d$ at every player, and every player shares the single 2-payoff anonymous function $p_d$. Setting $B_d := 0$ for $d = 5$ and $d = 4q + 3$ ($q \ge 1$) and $B_d := \binom{d}{2q}^3\binom{d}{2q-1}$ for $d = 4q + 1$ ($q \ge 2$), the pure equilibria of the game project $2^{n B_d + m}$-to-$1$ onto the satisfying assignments of $\varphi$: the game has a pure Nash equilibrium iff $\varphi$ is satisfiable, proving `NP`-completeness, and counting pure Nash equilibria is `#P`-hard (since `#Monotone-NAE-3-SAT` is `#P`-complete). $\square$

---

## 6. Exact Machine Verification

The zero-float script [`verify.py`](verify.py) verifies:
1. $p_d$, palindromic symmetry, exact tie positions $\{k+1, k+4\}$, cloning/negation, and all $8 \times 8$ truth-table cases of the 3-player `NAE(a, b, c)` gadget for all odd $d \in \{5, 7, 9, 11, 13, 15, 17, 19, 21\}$.
2. Full $2^{10}$ brute-force equilibrium enumeration for $d = 5$'s twisted-bipartite $V_a$ (exactly $2$ equilibria: $\mathrm{alt}_0, \mathrm{alt}_1$).
3. Exact 4-state de Bruijn graph transitions for $\delta \in \{0, 1, 2, 3\}$ and correspondence with $p_d$ ($q = 1..5$), plus full $2^{10}$ and $2^{14}$ brute-force verification on $C_{d+3}(1..d)$ for $d = 7$ and $d = 11$ (exactly $2$ equilibria each).
4. Exact $K_{d,d}$ weight restriction and explicit balanced-pair killer witness feasibility and survival for all $d = 4q + 1$ with $q = 2..15$ ($d = 9..61$).
5. End-to-end simple $d$-outregular game construction and equilibrium verification for $d = 5$ and $d = 7$ on a satisfiable 1-clause formula ($6/8$ satisfying assignments, $2$ equilibria each) and the pigeonhole-UNSAT 5-variable complete 3-uniform hypergraph $K_5^{(3)}$ ($0$ equilibria across all $32$ assignments).

All assertions pass with exit code `0` and output `PASS`.

---

## References

- F. Brandt, F. Fischer, and M. Holzer, *Equilibria of Graphical Games with Symmetries*, ECCC TR07-136 (2007); *WINE 2008*, `DOI:10.1007/978-3-540-92185-1_27`; *Theoret. Comput. Sci.* 412(8–10):675–685 (2011), `DOI:10.1016/j.tcs.2010.11.002`.
- L. Lovász, *Coverings and colorings of hypergraphs*, Proc. 4th Southeastern Conf. Combinatorics, Graph Theory, and Computing (1973), pp. 3–12.
- T. J. Schaefer, *The complexity of satisfiability problems*, Proc. 10th STOC (1978), pp. 216–226.
