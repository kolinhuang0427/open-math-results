# Proof: `Digraph Degree Anonymity` (`DA`) Is Fixed-Parameter Tractable with Respect to $\Delta_D$

## Main Theorem

**Theorem.** *`Digraph Degree Anonymity` (`DA`) is fixed-parameter tractable with respect to $\Delta_D$ alone (i.e., solvable in $f(\Delta_D) \cdot n^{O(1)}$ time for a computable function $f$, where $n = |V(D)|$ and $\Delta_D = \max_{v \in V(D)} \max\{\deg_D^-(v), \deg_D^+(v)\}$).*

This settles the exact open problem stated in Bredereck, Froese, Koseler, Millani, Nichterlein, and Niedermeier (`arXiv:1604.06302v3`, Section 4.3, line 1810; rendered acronym `DDA` via `\newcommand{\DA}{\textsc{DDA}\xspace}` at line 219): *"It remains open whether `DA` is fixed-parameter tractable with respect to $\Delta_D$."*

### Proof Overview

We prove a **uniform upper bound** on the maximum degree of an optimal solution solely in terms of $\Delta_D$: for every simple digraph $D$ with $\Delta_D \ge 1$ and every $k \ge 1$, if $D$ admits a $k$-insertion set, then every $k$-insertion set $S$ minimizing $(|S|, \Delta_{D+S})$ lexicographically satisfies
$$\Delta_{D+S} \le B(\Delta_D) := \Delta_D + 8(8\Delta_D + 2)^2(\Delta_D + 2)^2.$$
The proof splits into:
1. **Large support** ($|V(S)| \ge 4k(\Delta_D+2)^2$): we prove $\Delta_{D+S} \le \Delta_D + 4 < B(\Delta_D)$ by capping degrees at $\Delta_D + 1$ and balancing the degree deficit with at most one extra $+1$ layer (also repairing two minor gaps in the source paper's Lemma `lem:DA-kernel-k-delta-bound`, noted in Remark 1 below).
2. **Small support** ($|V(S)| < 4k(\Delta_D+2)^2$):
   - If $k \le 2(8\Delta_D+2)^2$, the degree increase on any vertex in $V(S)$ is at most $|V(S)| - 1 < 4k(\Delta_D+2)^2 \le B(\Delta_D) - \Delta_D$.
   - If $k > 2(8\Delta_D+2)^2$, assuming $\Delta_{D+S} > B(\Delta_D)$ forces $|S| \ge k(\Delta_{D+S} - \Delta_D) > K(\Delta_D) k$. We absorb any incomplete residual blocks $B_D(t)\setminus U$ (at most $(\Delta_D+1)^2(k-1)$ vertices) and greedily enlarge the set by untouched blocks (preserving size $0$ or $\ge k$ outside $U'$) to reduce the in/out-degree imbalance $T(U') = \sum_{v \in U'} (\deg_D^-(v) - \deg_D^+(v))$ down to $|T'| < 7k\Delta_D$ while keeping $|U'| < (5(\Delta_D+2)^2(\Delta_D+1)+2)k$, then assign 3 target degree blocks in $[\Delta_D+2, 8\Delta_D+2]^2$ on $U'$ that balance $T'$ exactly and realize them strictly inside $D[U']$ via flow realization (Lemma 1) with total size $|S'| < K(\Delta_D) k < |S|$, contradiction.

Once $\Delta_{D+S} \le B(\Delta_D)$ is guaranteed, Lemma 3 decides `DA` in $f(\Delta_D) \cdot n^{O(1)}$ time using Lenstra–Kannan–Frank–Tardos ILP solving (for $s' > 2B(\Delta_D)^2$) and exhaustive search inside a $2s_0(\Delta_D+1)$-block set (for $s \le 2B(\Delta_D)^2$).

Everything below is self-contained (modulo the standard Lenstra–Kannan–Frank–Tardos fixed-dimension ILP theorem).

---

## Definitions and Notation

All digraphs $D = (V, A)$ are simple (no self-loops, no multiarcs). For $v \in V$, $\deg_D(v) := (\deg_D^-(v), \deg_D^+(v))$, and $\Delta_D := \max_{v \in V} \max\{\deg_D^-(v), \deg_D^+(v)\}$ (with $\Delta_D = 0$ if $V = \emptyset$). For $d \in \mathbb{N}^2$, $B_D(d) := \{v \in V : \deg_D(v) = d\}$ is the block of degree $d$, and $\lambda_D(d) := |B_D(d)|$. For an arc set $S \subseteq \{(u,v) \in V^2 \setminus A : u \neq v\}$, we write $D + S := (V, A \cup S)$ and $V(S) := \{v \in V : \exists w \in V,\; (v,w) \in S \text{ or } (w,v) \in S\}$. An arc set $S \subseteq \{(u,v) \in V^2 \setminus A : u \neq v\}$ is a *$k$-insertion set* for $D$ if every non-empty block of $D + S$ has size at least $k$ (equivalently, $D + S$ is $k$-anonymous). Note that for every digraph $D$ and every $W \subseteq V$, $\sum_{v \in V} (\deg_D^-(v) - \deg_D^+(v)) = |A| - |A| = 0$, so
$$\sum_{v \in W} (\deg_D^-(v) - \deg_D^+(v)) = \sum_{v \in V \setminus W} (\deg_D^+(v) - \deg_D^-(v)). \tag{1}$$
Also, for any arc set $S$ disjoint from $A$,
$$|S| = \sum_{v \in V} (\deg_{D+S}^-(v) - \deg_D^-(v)) = \sum_{v \in V} (\deg_{D+S}^+(v) - \deg_D^+(v)). \tag{2}$$

---

## Lemma 1 (Flow Realization of Large Balanced Demands)

*(Self-contained, tightened version of `lem:factor` in `arXiv:1604.06302v3`, lines 862–963.)*

Let $D = (V, A)$ be a simple digraph with $n = |V|$, and let $r \ge 0$ and $x_v, y_v \ge 0$ ($v \in V$) be integers such that:
- (I) $r \le n - 1$;
- (II) $\deg_D^-(v) + x_v \le r$ and $\deg_D^+(v) + y_v \le r$ for all $v \in V$;
- (III) $\sum_{v \in V} x_v = \sum_{v \in V} y_v =: s$;
- (IV) $s > 2r^2$.

Then there exists an arc set $A' \subseteq \{(u, w) \in V^2 \setminus A : u \neq w\}$ of size $s$ such that $\deg_{D+A'}(v) = \deg_D(v) + (x_v, y_v)$ for all $v \in V$.

**Proof.** Note $r \ge 1$ (since $r = 0$ forces $s = 0$, contradicting (IV)). Construct a directed flow network $N = (V_N, A_N)$ with source $v_s$, sink $v_t$, two disjoint copies $V_N^+ = \{v^+ : v \in V\}$ and $V_N^- = \{v^- : v \in V\}$ of $V$, and capacities:
- $(v_s, v^+)$ with capacity $y_v$ for each $v \in V$;
- $(v^-, v_t)$ with capacity $x_v$ for each $v \in V$;
- $(u^+, w^-)$ with capacity $1$ for each $(u, w) \in V^2 \setminus A$ with $u \neq w$.

Since all capacities are nonnegative integers, there exists an integral maximum $v_s$-$v_t$ flow $f$ in $N$ (Ford–Fulkerson integrality). Clearly $|f| \le \sum_{v \in V} y_v = s$.

Suppose for contradiction that $|f| < s$. By (III), there exist vertices $u_0, w_0 \in V$ such that $f(v_s, u_0^+) \le y_{u_0} - 1$ and $f(w_0^-, v_t) \le x_{w_0} - 1$ (unsaturated). Define
$$X := \{w^- \in V_N^- : (u_0^+, w^-) \in A_N \text{ and } f(u_0^+, w^-) = 0\},$$
$$Y := \{u^+ \in V_N^+ : (u^+, w_0^-) \in A_N \text{ and } f(u^+, w_0^-) = 0\}.$$
There are $n - 1 - \deg_D^+(u_0)$ arcs in $A_N$ leaving $u_0^+$ (excluding $(u_0, u_0)$ and the $\deg_D^+(u_0)$ existing out-arcs of $u_0$ in $A$), and the number of them carrying flow $1$ equals $f(v_s, u_0^+) \le y_{u_0} - 1$. By (II) and (I),
$$|X| = (n - 1 - \deg_D^+(u_0)) - f(v_s, u_0^+) \ge n - (\deg_D^+(u_0) + y_{u_0}) \ge n - r \ge 1.$$
Symmetrically,
$$|Y| = (n - 1 - \deg_D^-(w_0)) - f(w_0^-, v_t) \ge n - (\deg_D^-(w_0) + x_{w_0}) \ge n - r \ge 1.$$

We observe four consequences of maximality of $f$:
1. $w_0^- \notin X$: otherwise $v_s \to u_0^+ \to w_0^- \to v_t$ is an augmenting path in the residual graph $N_f$.
2. $u_0^+ \notin Y$: otherwise $v_s \to u_0^+ \to w_0^- \to v_t$ is an augmenting path in $N_f$. (Note (1) and (2) also hold automatically when $u_0 = w_0$, since $(u_0^+, u_0^-) \notin A_N$.)
3. Every $w^- \in X$ is saturated ($f(w^-, v_t) = x_w$): otherwise $v_s \to u_0^+ \to w^- \to v_t$ is an augmenting path in $N_f$.
4. No arc $(u^+, w^-) \in A_N$ with $u^+ \in Y$ and $w^- \in X$ carries flow $1$: otherwise, since $u_0^+ \notin Y$ (so $u^+ \neq u_0^+$), $w_0^- \notin X$ (so $w^- \neq w_0^-$), and $\{v_s\}, \{v_t\}, V_N^+, V_N^-$ are pairwise disjoint, $v_s \to u_0^+ \to w^- \to u^+ \to w_0^- \to v_t$ is a simple augmenting path in $N_f$ (using the backward residual arc $(w^-, u^+)$).

Moreover, by definition of $X$, no arc $(u_0^+, w^-)$ with $w^- \in X$ carries flow $1$. Therefore every unit of flow entering $X$ originates in $Z := V_N^+ \setminus (Y \cup \{u_0^+\})$. Because $u_0^+ \notin Y$, we have $|Z| = n - |Y| - 1 \le r - 1$. By (II), each $u^+ \in Z$ satisfies $f(v_s, u^+) \le y_u \le r$, and by (3) each $w^- \in X$ satisfies $f(w^-, v_t) = x_w$. Flow conservation on $X$ gives
$$\sum_{w^- \in X} x_w = \sum_{w^- \in X} f(w^-, v_t) \le \sum_{u^+ \in Z} f(v_s, u^+) \le |Z| \cdot r \le r(r - 1).$$
Meanwhile $|V_N^- \setminus X| = n - |X| \le r$, and $x_w \le r$ for all $w \in V$ by (II). Hence
$$s = \sum_{w^- \in X} x_w + \sum_{w^- \in V_N^- \setminus X} x_w \le r(r - 1) + r^2 = 2r^2 - r < 2r^2,$$
contradicting (IV).

Thus $|f| = s$. Setting $A' := \{(u, w) \in V^2 : (u^+, w^-) \in A_N \text{ and } f(u^+, w^-) = 1\}$ yields $A' \subseteq \{(u, w) \in V^2 \setminus A : u \neq w\}$ of size $|f| = s$ with every source/sink arc saturated, so $\deg_{D+A'}(v) = \deg_D(v) + (x_v, y_v)$ for all $v \in V$. $\square$

---

## Lemma 2 (Uniform Maximum-Degree Bound for Optimal `DA` Solutions)

Let $D = (V, A)$ be a simple digraph with $n = |V|$ and $\Delta_D \ge 1$, and let $k \ge 1$ be an integer. Define
$$B(\Delta_D) := \Delta_D + 8(8\Delta_D + 2)^2(\Delta_D + 2)^2.$$
If $D$ admits a $k$-insertion set, then every $k$-insertion set $S$ for $D$ that minimizes $(|S|, \Delta_{D+S})$ lexicographically satisfies
$$\Delta_{D+S} \le B(\Delta_D).$$

**Proof.** If $k = 1$, then $S = \emptyset$ is $1$-anonymous, so $\Delta_{D+S} = \Delta_D \le B(\Delta_D)$. Assume henceforth that $k \ge 2$. Let $c := 4(\Delta_D + 2)^2$ and $U := V(S)$. We consider two cases.

### Case 1: $|U| \ge c k = 4k(\Delta_D + 2)^2$.

We prove the stronger bound $\Delta_{D+S} \le \Delta_D + 4 < B(\Delta_D)$. Suppose for contradiction that $\Delta_{D+S} \ge \Delta_D + 5$. Define an initial target degree function $\tau_0 : V \to \{0, \dots, \Delta_D + 1\}^2$ by
$$\tau_0(v) := \bigl(\min\{\Delta_D + 1, \deg_{D+S}^-(v)\},\; \min\{\Delta_D + 1, \deg_{D+S}^+(v)\}\bigr).$$
Observe that:
- $\deg_D^-(v) \le \tau_0^-(v) \le \Delta_D + 1$ and $\deg_D^+(v) \le \tau_0^+(v) \le \Delta_D + 1$ for all $v \in V$ (since $\deg_D^\pm(v) \le \Delta_D < \Delta_D + 1$ and $\deg_D^\pm(v) \le \deg_{D+S}^\pm(v)$).
- The multiset $\sigma(\tau_0) := \{\tau_0(v) : v \in V\}$ is $k$-anonymous, since $\tau_0$ maps equal degree pairs in $D + S$ to equal degree pairs, so every block of $\tau_0$ is a union of blocks of $D + S$ and thus has size $\ge k$.
- Since $\Delta_{D+S} \ge \Delta_D + 5$, some vertex $v^*$ attains $\deg_{D+S}^-(v^*) = \Delta_{D+S}$ or $\deg_{D+S}^+(v^*) = \Delta_{D+S}$; all at least $k$ vertices in its block $B_{D+S}(\deg_{D+S}(v^*))$ lose at least $(\Delta_D + 5) - (\Delta_D + 1) = 4$ in that coordinate, so
$$\max\Bigl\{\sum_{v \in V} (\deg_{D+S}^-(v) - \tau_0^-(v)),\; \sum_{v \in V} (\deg_{D+S}^+(v) - \tau_0^+(v))\Bigr\} \ge 4k. \tag{3}$$

By reversing all arcs of $D$ and $S$ if necessary (which swaps in- and out-degrees while preserving simplicity, $\Delta_D$, $k$-anonymity, $|S|$, $|U|$, and $\Delta_{D+S}$), we may assume without loss of generality that
$$\mathrm{diff}(\tau_0) := \sum_{v \in V} (\tau_0^+(v) - \tau_0^-(v)) \ge 0.$$
Since $\sum_{v \in V} \deg_{D+S}^-(v) = \sum_{v \in V} \deg_{D+S}^+(v)$, we have
$$\sum_{v \in V} (\deg_{D+S}^-(v) - \tau_0^-(v)) - \sum_{v \in V} (\deg_{D+S}^+(v) - \tau_0^+(v)) = \mathrm{diff}(\tau_0) \ge 0,$$
and therefore by (3),
$$\sum_{v \in V} (\deg_{D+S}^-(v) - \tau_0^-(v)) \ge 4k. \tag{4}$$

We now construct a final target degree function $\tau : V \to \{0, \dots, \Delta_D + 2\}^2$ by only *increasing* coordinates of $\tau_0$, preserving $k$-anonymity and achieving $\sum_{v \in V} \tau^-(v) = \sum_{v \in V} \tau^+(v)$:

- **Subcase 1.0: $\mathrm{diff}(\tau_0) = 0$.** Set $\tau := \tau_0$. Then $\tau^\pm(v) \le \Delta_D + 1 \le \Delta_D + 2$ and $\sum_{v \in V} \tau^+(v) = \sum_{v \in V} \tau^-(v) \le \sum_{v \in V} \deg_{D+S}^-(v) - 4k < \sum_{v \in V} \deg_{D+S}^+(v)$.

- **Subcase 1.1: $\mathrm{diff}(\tau_0) \ge k$.** Initialize $\tau := \tau_0$.
  *Round 1:* While $\mathrm{diff}(\tau) := \sum_{v \in V} (\tau^+(v) - \tau^-(v)) \ge 3k$:
  Because $\tau^+(v) \le \Delta_D + 1$ and $\tau^-(v) \le \Delta_D + 1$ for all $v \in V$ and $\sum_{v \in V} \tau^-(v) < \sum_{v \in V} \tau^+(v)$, there exists a vertex $v \in V$ with $\tau^-(v) \le \Delta_D$. Let $B := B_\tau(\tau(v))$ (so $|B| \ge k$).
  - If $|B| \le 2k$, increase $\tau^-(u)$ by $1$ for all $u \in B$.
  - If $|B| > 2k$, pick any $k$ vertices $B' \subseteq B$ and increase $\tau^-(u)$ by $1$ for all $u \in B'$.
  Each iteration keeps $\tau(u) \in \{0, \dots, \Delta_D + 1\}^2$, preserves $k$-anonymity (every emptied block has size $0$; any split leaves $> k$ vertices; the destination block grows by $|B| \ge k$ or $k$), leaves $\tau^+$ unchanged, and decreases $\mathrm{diff}(\tau)$ by an integer in $[k, 2k]$. Thus Round 1 terminates with $k \le \mathrm{diff}(\tau) < 3k$.

  *Round 2:* After Round 1, every vertex of $U$ has $\tau(v) \in \{0, \dots, \Delta_D + 1\}^2$, a set of size $(\Delta_D + 2)^2$. Since $|U| \ge 4k(\Delta_D + 2)^2$, by the pigeonhole principle some block $B := B_\tau(t)$ contains at least $4k$ vertices of $U$ (hence $|B| \ge 4k$). Increase $\tau^-(u)$ by $1$ for exactly $\mathrm{diff}(\tau)$ vertices of $B$. Since $\mathrm{diff}(\tau) \ge k$ and $|B| - \mathrm{diff}(\tau) > 4k - 3k = k$, $k$-anonymity is preserved; all target degrees lie in $\{0, \dots, \Delta_D + 2\}^2$; $\mathrm{diff}(\tau)$ becomes $0$; and because $\tau^+$ was never modified, $\sum_{v \in V} \tau^+(v) = \sum_{v \in V} \tau_0^+(v) \le \sum_{v \in V} \deg_{D+S}^+(v)$.

- **Subcase 1.2: $1 \le \mathrm{diff}(\tau_0) < k$.** Set $\tau := \tau_0$. By the pigeonhole principle on $U$ mapped into $\{0, \dots, \Delta_D + 1\}^2$, there exists a block $B := B_{\tau_0}(t)$ of size $|B| \ge 4k$. Pick disjoint subsets $B_1, B_2 \subseteq B$ with $|B_1| = k + \mathrm{diff}(\tau_0)$ and $|B_2| = k$ (possible since $|B_1| + |B_2| = 2k + \mathrm{diff}(\tau_0) \le 3k - 1 < 4k$). Increase $\tau^-(u)$ by $1$ for all $u \in B_1$ and increase $\tau^+(u)$ by $1$ for all $u \in B_2$. Then:
  - The leftover part $B \setminus (B_1 \cup B_2)$ has size $\ge 4k - (3k - 1) = k + 1 > k$, while $B_1$ moves to $t + (1,0)$ (size added $\ge k$) and $B_2$ moves to $t + (0,1)$ (size added $k$); note $t$, $t+(1,0)$, $t+(0,1)$ are pairwise distinct. So $\sigma(\tau)$ is $k$-anonymous and lies in $\{0, \dots, \Delta_D + 2\}^2$.
  - $\sum_{v \in V} \tau^-(v) - \sum_{v \in V} \tau^+(v) = -\mathrm{diff}(\tau_0) + (k + \mathrm{diff}(\tau_0)) - k = 0$.
  - Using (4) and $\mathrm{diff}(\tau_0) < k$, we have $\sum_{v \in V} (\deg_{D+S}^+(v) - \tau_0^+(v)) = \sum_{v \in V} (\deg_{D+S}^-(v) - \tau_0^-(v)) - \mathrm{diff}(\tau_0) > 4k - k = 3k$, so
  $$\sum_{v \in V} \tau^+(v) = \sum_{v \in V} \tau_0^+(v) + k < \sum_{v \in V} \deg_{D+S}^+(v) - 2k < \sum_{v \in V} \deg_{D+S}^+(v).$$

In all three subcases, set $x_v := \tau^-(v) - \deg_D^-(v) \ge 0$, $y_v := \tau^+(v) - \deg_D^+(v) \ge 0$, $s' := \sum_{v \in V} x_v = \sum_{v \in V} y_v$, and $r := \Delta_D + 2$. Check Lemma 1 on $D$:
- (I) $r = \Delta_D + 2 < \Delta_D + 5 \le \Delta_{D+S} \le n - 1$ (since $D + S$ is simple).
- (II) $\deg_D^-(v) + x_v = \tau^-(v) \le r$ and $\deg_D^+(v) + y_v = \tau^+(v) \le r$ for all $v \in V$.
- (III) $\sum_{v \in V} x_v = \sum_{v \in V} y_v = s'$.
- (IV) For every $v \in U = V(S)$, since $S \cap A = \emptyset$, at least one of $\deg_{D+S}^-(v) > \deg_D^-(v)$ or $\deg_{D+S}^+(v) > \deg_D^+(v)$ holds. Because $\deg_D^\pm(v) \le \Delta_D < \Delta_D + 1$, capping at $\Delta_D + 1$ preserves that strict inequality, and later steps only increase $\tau$. Hence $x_v + y_v \ge 1$ for every $v \in U$, giving
$$2s' = \sum_{v \in V} (x_v + y_v) \ge |U| \ge 4k(\Delta_D + 2)^2 \implies s' \ge 2k(\Delta_D + 2)^2 > 2(\Delta_D + 2)^2 = 2r^2$$
since $k \ge 2$.

By Lemma 1, there exists a simple arc set $S' \subseteq V^2 \setminus A$ of size $s'$ such that $\sigma(D + S') = \sigma(\tau)$, so $S'$ is a $k$-insertion set for $D$. Moreover, $\Delta_{D+S'} \le \Delta_D + 2 < \Delta_D + 5 \le \Delta_{D+S}$, and by (2),
$$|S'| = s' = \sum_{v \in V} \tau^+(v) - |A| \le \sum_{v \in V} \deg_{D+S}^+(v) - |A| = |S|.$$
Thus $(|S'|, \Delta_{D+S'}) <_{\mathrm{lex}} (|S|, \Delta_{D+S})$, contradicting the lexicographic minimality of $S$.

*(Remark 1: Notice this self-contained Case 1 proof avoids two subtle issues in `arXiv:1604.06302v3`'s Lemma `lem:DA-kernel-k-delta-bound`: (a) lines 1766–1769 raise outdegrees of a block $B_\tau(\tau(v))$ of size $< 2k$ when $\mathrm{diff}_\tau < k$, which can raise vertices whose outdegree in $D+S$ was $\Delta_D + 1$, so $\sum \tau^+ < \sum \deg_{D+S}^+$ need not follow from reducing a single block; (b) lines 1794–1797 claim $\sum (\tau^+ - \deg_D^+) \ge |V(S)|$, whereas vertices in $V(S)$ that only gained incoming arcs can have $\tau^+(v) = \deg_D^+(v)$ — using $2s' = \sum (x_v + y_v) \ge |V(S)|$ fixes this cleanly.)*

---

### Case 2: $|U| < c k = 4k(\Delta_D + 2)^2$.

**Subcase 2a: $k \le 2(8\Delta_D + 2)^2$.**
If $U = \emptyset$, then $S = \emptyset$ and $\Delta_{D+S} = \Delta_D < B(\Delta_D)$. Otherwise $|U| \ge 1$; every arc of $S$ has both endpoints in $U$ and $S$ has no self-loops, so each $v \in U$ gains at most $|U| - 1$ new incoming arcs and at most $|U| - 1$ new outgoing arcs. Therefore
$$\Delta_{D+S} \le \Delta_D + |U| - 1 < \Delta_D + 4k(\Delta_D + 2)^2 \le \Delta_D + 8(8\Delta_D + 2)^2(\Delta_D + 2)^2 = B(\Delta_D).$$

**Subcase 2b: $k > 2(8\Delta_D + 2)^2$.**
Set $c' := 5(\Delta_D + 2)^2$ and $K := \bigl(c'(\Delta_D + 1) + 2\bigr)(8\Delta_D + 2)$. Note that for all $\Delta_D \ge 1$,
$$B(\Delta_D) - \Delta_D = 8(8\Delta_D + 2)^2(\Delta_D + 2)^2 = (64\Delta_D + 16)(\Delta_D + 2)^2(8\Delta_D + 2) > \bigl((5\Delta_D + 5)(\Delta_D + 2)^2 + 2\bigr)(8\Delta_D + 2) = K.$$
Suppose for contradiction that $\Delta_{D+S} > B(\Delta_D)$, so $\Delta_{D+S} - \Delta_D > K$.

Let $v^* \in V$ achieve $\deg_{D+S}^-(v^*) = \Delta_{D+S}$ or $\deg_{D+S}^+(v^*) = \Delta_{D+S}$. Every vertex $v$ in the block $B_{D+S}(\deg_{D+S}(v^*))$ satisfies $\deg_D^\pm(v) \le \Delta_D < \Delta_{D+S}$, so $B_{D+S}(\deg_{D+S}(v^*)) \subseteq U$. Since $D + S$ is $k$-anonymous, $|B_{D+S}(\deg_{D+S}(v^*))| \ge k$. Therefore:
$$|U| \ge k \qquad\text{and}\qquad |S| \ge k(\Delta_{D+S} - \Delta_D) > K k \tag{5}$$
(by (2), since every $v \in B_{D+S}(\deg_{D+S}(v^*))$ contributes at least $\Delta_{D+S} - \Delta_D$ to either $\sum (\deg_{D+S}^- - \deg_D^-)$ or $\sum (\deg_{D+S}^+ - \deg_D^+)$).

For any set $U' \subseteq V$, define its imbalance $T(U') := \sum_{v \in U'} (\deg_D^-(v) - \deg_D^+(v))$. Initialize
$$U_0 := U \;\cup\; \bigcup_{\substack{t \in \{0, \dots, \Delta_D\}^2 \\ 0 < |B_D(t) \setminus U| < k}} \bigl(B_D(t) \setminus U\bigr).$$
(Note that a residual set $B_D(t) \setminus U$ can have size strictly between $0$ and $k$ if vertices from $U$ land on degree $t$ in $D + S$ to bring $|B_{D+S}(t)| \ge k$.) Because $|\{0, \dots, \Delta_D\}^2| = (\Delta_D + 1)^2$ and each absorbed set has size at most $k - 1$, we have
$$k \le |U| \le |U_0| < 4k(\Delta_D + 2)^2 + k(\Delta_D + 1)^2 < 5k(\Delta_D + 2)^2 = c' k.$$
By reversing all arcs of $D$ and $S$ if necessary, assume without loss of generality that $T_0 := T(U_0) \ge 0$. Note $T_0 \le \Delta_D |U_0| < c' \Delta_D k$.

Moreover, setting $U' := U_0$ satisfies the **block invariant**:
> For every $t \in \{0, \dots, \Delta_D\}^2$, either $B_D(t) \setminus U' = \emptyset$ or $|B_D(t) \setminus U'| \ge k$.

(Indeed, every $t$ with $0 < |B_D(t) \setminus U| < k$ now has $B_D(t) \setminus U_0 = \emptyset$, and every $t$ with $|B_D(t) \setminus U| \ge k$ is untouched so $|B_D(t) \setminus U_0| = |B_D(t) \setminus U| \ge k$.)

**Step A (Reduce $|T(U')|$ to at most $k\Delta_D$).**
While $T(U') > k\Delta_D$:
By (1), $\sum_{v \in V \setminus U'} (\deg_D^+(v) - \deg_D^-(v)) = T(U') > 0$. Hence there exists $t = (t^-, t^+) \in \{0, \dots, \Delta_D\}^2$ such that $B := B_D(t) \setminus U'$ is nonempty and $d_B := t^+ - t^- \in \{1, \dots, \Delta_D\}$. By the block invariant, $|B| \ge k$.
- If $|B| \ge 2k$, let $u := \min\{|B| - k,\; \lfloor T(U') / d_B \rfloor\}$ and add $u$ arbitrary vertices of $B$ to $U'$. Since $T(U') > k\Delta_D \ge k d_B$, we have $\lfloor T(U') / d_B \rfloor \ge k$, and $|B| - k \ge k$, so $u \ge k$. Also $|B \setminus U'_{\mathrm{new}}| = |B| - u \ge k$, preserving the block invariant.
- If $k \le |B| < 2k$, set $u := |B|$ and add all vertices of $B$ to $U'$. Now $B \setminus U'_{\mathrm{new}} = \emptyset$, preserving the block invariant.

In each iteration, $T(U')$ changes to $T_{\mathrm{new}} = T_{\mathrm{old}} - u d_B \le T_{\mathrm{old}} - u$ (since $d_B \ge 1$ and $u \ge k$), so Step A terminates in finitely many iterations. Say it executes $m \ge 0$ iterations adding $u_1, \dots, u_m$ vertices with imbalances $T_0, T_1, \dots, T_m$:
- For every $i < m$, we have $T_i > k\Delta_D > 0$, so $u_i \le T_{i-1} - T_i$.
- At termination ($i = m$, if $m \ge 1$):
  - If $|B_m| \ge 2k$ and $u_m = \lfloor T_{m-1} / d_{B_m} \rfloor$, then $u_m \le T_{m-1}$ and $0 \le T_m < d_{B_m} \le \Delta_D \le k\Delta_D$.
  - If $|B_m| \ge 2k$ and $u_m = |B_m| - k < \lfloor T_{m-1} / d_{B_m} \rfloor$, then $T_m > 0$, $u_m \le T_{m-1} - T_m$, and termination gives $T_m \le k\Delta_D$.
  - If $k \le |B_m| < 2k$, then $u_m = |B_m| < 2k$, and since $T_{m-1} > k\Delta_D$ and $u_m d_{B_m} < 2k\Delta_D$, we have $-k\Delta_D < T_m \le k\Delta_D$.

Hence, when Step A ends (including the case $m = 0$ where $0 \le T_0 \le k\Delta_D$), we have
$$|T(U')| \le k\Delta_D \qquad\text{and}\qquad |U'| \le |U_0| + T_0 + 2k < c' k + c'\Delta_D k + 2k = \bigl(c'(\Delta_D + 1) + 2\bigr)k.$$

**Step B (Ensure $|U'| \ge 4k$).**
While $|U'| < 4k$ and $V \setminus U' \neq \emptyset$:
Pick any $t \in \{0, \dots, \Delta_D\}^2$ with $B := B_D(t) \setminus U' \neq \emptyset$ (so $|B| \ge k$ by the block invariant). If $|B| \ge 2k$, add $k$ arbitrary vertices of $B$ to $U'$; otherwise add all $|B| \in [k, 2k - 1]$ vertices of $B$ to $U'$. Both branches preserve the block invariant and increase $|U'|$ by an integer in $[k, 2k - 1]$.

Because $|U'| \ge |U_0| \ge k$ at the start of Step B, the loop executes at most $3$ times. Each iteration alters $T(U')$ by at most $(2k - 1)\Delta_D < 2k\Delta_D$ (since $|\deg_D^-(v) - \deg_D^+(v)| \le \Delta_D$ for all $v \in V$). Moreover, if Step B runs at least once and stops with $|U'| \ge 4k$, then $|U'| \le (4k - 1) + (2k - 1) < 6k < (c'(\Delta_D + 1) + 2)k$ (since $c' = 5(\Delta_D + 2)^2 \ge 45$).

When Step B terminates, there are two complementary possibilities:

- **Possibility (i): $|U'| < 4k$.** Because Step B's `while` loop terminated, $|U'| < 4k$ forces $V \setminus U' = \emptyset$. Thus $U' = V$, $n = |U'| < 4k$, and $T(U') = 0$ by (1). Set $\tau(v) := (\Delta_D + 2, \Delta_D + 2)$ for all $v \in V$, $r' := \Delta_D + 2$, $x_v := r' - \deg_D^-(v) \ge 2$, and $y_v := r' - \deg_D^+(v) \ge 2$. Check Lemma 1 on $D$:
  - (I) $r' = \Delta_D + 2 < 2(8\Delta_D + 2)^2 < k \le |U| \le n$, so $r' \le n - 1$;
  - (II) $\deg_D^\pm(v) + (r' - \deg_D^\pm(v)) = r'$;
  - (III) $\sum_{v \in V} x_v = \sum_{v \in V} y_v = n r' - |A| =: s'$;
  - (IV) $s' \ge 2n \ge 2k > 2(8\Delta_D + 2)^2 > 2(\Delta_D + 2)^2 = 2(r')^2$.
  By Lemma 1, there is a simple arc set $S' \subseteq V^2 \setminus A$ of size $s'$ making all $n \ge k$ vertices have degree $(\Delta_D + 2, \Delta_D + 2)$, so $S'$ is a $k$-insertion set. Yet $|S'| = s' \le n(\Delta_D + 2) < 4k(\Delta_D + 2) < Kk < |S|$ by (5), contradicting minimality of $|S|$.

- **Possibility (ii): $|U'| \ge 4k$** (whether $V \setminus U'$ is nonempty or empty; when $V \setminus U' = \emptyset$, $D_0 = D[U'] = D$ and $T' = 0$). Then we have
  $$4k \le |U'| < \bigl(c'(\Delta_D + 1) + 2\bigr)k \qquad\text{and}\qquad |T'| < k\Delta_D + 6k\Delta_D = 7k\Delta_D,$$
  where $T' := T(U')$. Write $|T'| = qk + R$ with integers $q \in \{0, \dots, 7\Delta_D - 1\}$ and $R \in \{0, \dots, k - 1\}$. Partition $U'$ into three disjoint subsets $A_1, A_2, A_3$ with
  $$|A_1| = k + R, \qquad |A_2| = k, \qquad |A_3| = |U'| - 2k - R.$$
  Since $|U'| \ge 4k$ and $R \le k - 1$, we have $|A_1| \ge k$, $|A_2| = k$, and $|A_3| \ge k + 1 > k$. Define $\tau : U' \to \mathbb{N}^2$ by:
  - If $T' \ge 0$:
    $$\tau(v) := \begin{cases} (\Delta_D + 3,\; \Delta_D + 2) & v \in A_1, \\ (\Delta_D + 2 + q,\; \Delta_D + 3) & v \in A_2, \\ (\Delta_D + 2,\; \Delta_D + 2) & v \in A_3. \end{cases}$$
    Then $\sum_{v \in U'} (\tau^-(v) - \tau^+(v)) = (k + R)(1) + k(q - 1) + |A_3|(0) = qk + R = |T'| = T'$.
  - If $T' < 0$:
    $$\tau(v) := \begin{cases} (\Delta_D + 2,\; \Delta_D + 3) & v \in A_1, \\ (\Delta_D + 3,\; \Delta_D + 2 + q) & v \in A_2, \\ (\Delta_D + 2,\; \Delta_D + 2) & v \in A_3. \end{cases}$$
    Then $\sum_{v \in U'} (\tau^-(v) - \tau^+(v)) = (k + R)(-1) + k(1 - q) + |A_3|(0) = -(qk + R) = -|T'| = T'$.

  Set $r' := 8\Delta_D + 2$. Since $\Delta_D \ge 1$ and $0 \le q \le 7\Delta_D - 1$, we have
  $$\Delta_D + 2 \le \tau^-(v), \tau^+(v) \le \max\{\Delta_D + 3,\; \Delta_D + 2 + q\} \le 8\Delta_D + 1 < r' \qquad \forall v \in U'.$$
  Set $x_v := \tau^-(v) - \deg_D^-(v) \ge 2$ and $y_v := \tau^+(v) - \deg_D^+(v) \ge 2$ for each $v \in U'$. Notice
  $$\sum_{v \in U'} x_v - \sum_{v \in U'} y_v = \sum_{v \in U'} (\tau^-(v) - \tau^+(v)) - \sum_{v \in U'} (\deg_D^-(v) - \deg_D^+(v)) = T' - T' = 0,$$
  so $s' := \sum_{v \in U'} x_v = \sum_{v \in U'} y_v$.

  Apply Lemma 1 to the induced subdigraph $D_0 := D[U']$ with parameter $r' = 8\Delta_D + 2$:
  - (I) Since $k > 2(r')^2$ and $|U'| \ge 4k$, we have $|U'| - 1 \ge 4k - 1 > 8(r')^2 - 1 \ge r'$.
  - (II) For every $v \in U'$, $\deg_{D_0}^-(v) + x_v \le \deg_D^-(v) + x_v = \tau^-(v) < r'$, and similarly $\deg_{D_0}^+(v) + y_v \le \tau^+(v) < r'$.
  - (III) $\sum_{v \in U'} x_v = \sum_{v \in U'} y_v = s'$.
  - (IV) Since $x_v \ge 2$ for all $v \in U'$, we have $s' \ge 2|U'| \ge 8k > 2(r')^2$.

  By Lemma 1, there exists an arc set $S' \subseteq \{(u, w) \in (U')^2 \setminus A(D_0) : u \neq w\}$ of size $s'$ such that $\deg_{D_0 + S'}(v) = \deg_{D_0}(v) + (x_v, y_v)$ for all $v \in U'$. Since $A(D_0) = A \cap (U')^2$, we have $S' \cap A = \emptyset$ and $S'$ contains no self-loops. In $D + S'$:
  - Every $v \in U'$ has $\deg_{D + S'}(v) = \deg_D(v) + (x_v, y_v) = \tau(v) \in \{\Delta_D + 2, \dots, r'\}^2$. Each of the sets $A_1, A_2, A_3$ has size $\ge k$, and the three target tuples assigned to $A_1, A_2, A_3$ are pairwise distinct for all $q \ge 0$ (even for $q = 1$, where they are $(\Delta_D+3,\Delta_D+2)$, $(\Delta_D+3,\Delta_D+3)$, $(\Delta_D+2,\Delta_D+2)$ when $T' \ge 0$, or the transposed triples when $T' < 0$), so every block contained in $U'$ has size $\ge k$.
  - Every $v \in V \setminus U'$ is untouched and keeps $\deg_{D + S'}(v) = \deg_D(v) \in \{0, \dots, \Delta_D\}^2$, which is disjoint from $\{\Delta_D + 2, \dots, r'\}^2$. By the block invariant, every nonempty block $B_D(t) \setminus U'$ has size $\ge k$ (vacuously satisfied if $V \setminus U' = \emptyset$).

  Thus $S'$ is a $k$-insertion set for $D$. Finally,
  $$|S'| = s' = \sum_{v \in U'} x_v \le |U'| \cdot r' < \bigl(c'(\Delta_D + 1) + 2\bigr)(8\Delta_D + 2)k = Kk < |S|$$
  by (5), contradicting the minimality of $|S|$. $\square$

---

## Lemma 3 (FPT Algorithm Under Bounded Solution Maximum Degree)

*(Self-contained instantiation of `thm:PiEAfptDeltak` + `thm:FPT_transfer` + `thm:nDA-FPT` from `arXiv:1604.06302v3`.)*

Let $r : \mathbb{N} \to \mathbb{N}$ be a computable function with $r(d) \ge d$ for all $d$. Given a simple digraph $D = (V, A)$ with $n = |V|$ and $\Delta_D \ge 1$, and integers $2 \le k \le n$ and $0 \le s \le n(n - 1)$, one can decide in $g(\Delta_D) \cdot n^{O(1)}$ time (for a computable function $g$) whether $D$ admits a $k$-insertion set $S$ with $|S| \le s$ and $\Delta_{D+S} \le r(\Delta_D)$.

**Proof.** Set $R := r(\Delta_D)$. If $s = 0$, check directly in $O(n + |A|)$ time whether $D$ is $k$-anonymous. Assume $s \ge 1$.

**Phase 1 (Large solutions: $s' \in \{2R^2 + 1, \dots, s\}$).**
If $s > 2R^2$, then $n(n - 1) \ge s > 2R^2$, so $R \le n - 1$ (since $R \ge 1$ and $R \ge n$ gives $n(n-1) < n^2 \le R^2 < 2R^2$). For each integer $s' \in \{2R^2 + 1, \dots, s\}$ (at most $n^2$ values), construct the following integer linear program $\mathrm{ILP}(s')$ over $T := \{0, \dots, R\}^2$:
- Integer variables $x_{t, t'} \ge 0$ for all $t, t' \in T$ with $t^- \le (t')^-$ and $t^+ \le (t')^+$ (at most $(R+1)^4$ variables).
- Integer variables $u_{t'} \in \{0, 1\}$ for all $t' \in T$ (i.e., $0 \le u_{t'} \le 1$; $(R+1)^2$ variables).
- Constraints:
  1. $\sum_{t' \in T : t' \ge t} x_{t, t'} = \lambda_D(t)$ for all $t \in T$;
  2. $\sum_{t, t' \in T : t' \ge t} ((t')^- - t^-) x_{t, t'} = s'$ and $\sum_{t, t' \in T : t' \ge t} ((t')^+ - t^+) x_{t, t'} = s'$;
  3. $\sum_{t \in T : t \le t'} x_{t, t'} \ge k u_{t'}$ and $\sum_{t \in T : t \le t'} x_{t, t'} \le n u_{t'}$ for all $t' \in T$.

Note that the number of variables is $\rho \le (R+1)^4 + (R+1)^2$, the number of structural constraints (Constraints 1–3 plus $u_{t'} \le 1$, with $x_{t, t'}, u_{t'} \ge 0$ in standard form) is $O(R^2)$ (or $O(R^4)$ if nonnegativity rows are written explicitly in dense matrix form), and all coefficients have absolute value at most $\max\{n, k, s'\} \le n^2$, so the total bit-length is $\ell = O(R^6 \log n)$ in standard form (and $O(R^8 \log n)$ in explicit dense matrix form; for $n \ge 2$). By Lenstra (1983), Kannan (1987), and Frank–Tardos (1987), feasibility of $\mathrm{ILP}(s')$ is decidable in $O(\rho^{2.5\rho + o(\rho)} \ell) = g_1(R) \cdot \log n$ time. If $\mathrm{ILP}(s')$ is feasible for some $s'$, then:
- Assign each block $B_D(t)$ target degrees $t' \ge t$ with exact counts $x_{t, t'}$ (valid by Constraint 1), giving demands $(x_v, y_v) := t' - t \ge (0,0)$ with $\deg_D^-(v) + x_v = (t')^- \le R$ and $\deg_D^+(v) + y_v = (t')^+ \le R$.
- Constraint 2 gives $\sum_{v \in V} x_v = \sum_{v \in V} y_v = s' > 2R^2$, and $R \le n - 1$, so Lemma 1 yields a simple arc set $A' \subseteq V^2 \setminus A$ of size $s' \le s$ with $\lambda_{D+A'}(t') = \sum_{t \le t'} x_{t, t'}$.
- Constraint 3 ensures that whenever $\lambda_{D+A'}(t') > 0$, we have $u_{t'} = 1$ and hence $\lambda_{D+A'}(t') \ge k$. Thus $D + A'$ is $k$-anonymous with $\Delta_{D+A'} \le R$ and $|A'| = s' \le s$, so we return **YES**.

Conversely, if $D$ has a $k$-insertion set $S$ with $2R^2 < |S| \le s$ and $\Delta_{D+S} \le R$, then setting $s' := |S|$, $x_{t, t'} := |\{v \in V : \deg_D(v) = t \text{ and } \deg_{D+S}(v) = t'\}|$, and $u_{t'} := \mathbf{1}[\lambda_{D+S}(t') > 0]$ satisfies all constraints of $\mathrm{ILP}(s')$, so Phase 1 returns **YES**.

**Phase 2 (Small solutions: $s_0 := \min\{s, 2R^2\}$).**
If Phase 1 does not return **YES**, then $D$ has a $k$-insertion set $S$ with $|S| \le s$ and $\Delta_{D+S} \le R$ if and only if $D$ has a $k$-insertion set $S$ with $|S| \le s_0$ and $\Delta_{D+S} \le R$.

Compute a $2s_0(\Delta_D + 1)$-block set $C \subseteq V$ in $O(n + |A|)$ time by retaining $\min\{\lambda_D(t),\, 2s_0(\Delta_D + 1)\}$ arbitrary vertices from each block $B_D(t)$ ($t \in \{0, \dots, \Delta_D\}^2$). Notice $|C| \le (\Delta_D + 1)^2 \cdot 2s_0(\Delta_D + 1) \le 4R^2(\Delta_D + 1)^3$.

*Claim (Block-Set Localization; cf. `lem:PiDDSC-block-set` in `arXiv:1604.06302v3`, lines 811–814):* If $D$ admits a $k$-insertion set of size $\le s_0$ and maximum degree $\le R$, then it admits one contained in $C^2$.
*Proof of Claim:* Choose a $k$-insertion set $A'$ with $|A'| \le s_0$ and $\Delta_{D+A'} \le R$ minimizing $|V(A') \setminus C|$. Suppose there exists $v \in V(A') \setminus C$, with $t := \deg_D(v)$, $V_v^- := \{u : (u,v) \in A'\}$, and $V_v^+ := \{w : (v,w) \in A'\}$. Since $v \notin C$, $|B_D(t) \cap C| = 2s_0(\Delta_D + 1)$. Each of the at most $s_0$ vertices in $V_v^- \cup V_v^+$ has at most $\Delta_D$ in-neighbors and at most $\Delta_D$ out-neighbors in $D$, ruling out at most $2s_0\Delta_D$ vertices of $B_D(t) \cap C$; and since $v \in V(A')$ and $|A'| \le s_0$, $|V(A') \setminus \{v\}| \le 2s_0 - 1$, ruling out at most $2s_0 - 1$ additional vertices. Because $2s_0(\Delta_D + 1) > 2s_0\Delta_D + 2s_0 - 1$, there exists $v^* \in (B_D(t) \cap C) \setminus V(A')$ with $N_D^-(v^*) \cap V_v^- = \emptyset$ and $N_D^+(v^*) \cap V_v^+ = \emptyset$ (note $v^* \notin V(A')$ also ensures $v^* \notin V_v^- \cup V_v^+$, avoiding self-loops). Replacing $v$ by $v^*$ in every arc of $A'$ yields a simple arc set $A^* \subseteq V^2 \setminus A$ with $|A^*| = |A'| \le s_0$, $\sigma(D + A^*) = \sigma(D + A')$ (so $D + A^*$ is $k$-anonymous and $\Delta_{D+A^*} = \Delta_{D+A'} \le R$), and $|V(A^*) \setminus C| < |V(A') \setminus C|$, a contradiction.

We therefore enumerate all subsets $A' \subseteq \{(u, w) \in C^2 \setminus A : u \neq w\}$ with $|A'| \le s_0$ (at most $2^{|C|^2}$ subsets) and return **YES** if any $D + A'$ is $k$-anonymous and satisfies $\Delta_{D+A'} \le R$ (checked in $O(n + |A| + |C|^2)$ time per subset by counting degree multiplicities), else return **NO**.

Total running time across both phases is $n^2 \cdot g_1(R) \log n + 2^{|C|^2} \cdot O(n + |A| + |C|^2) = g(\Delta_D) \cdot n^{O(1)}$. $\square$

---

## Proof of the Main Theorem

Given an instance $(D, k, s)$ of `DA` with $n = |V(D)|$, $|A(D)| \le n\Delta_D$, and positive integers $k, s$:
1. If $n = 0$, return **YES** (the $k$-anonymity quantifier over $v \in V$ holds vacuously with $S = \emptyset$). If $k > n \ge 1$, return **NO** (no block can have size $\ge k$).
2. If $k = 1$ or $\Delta_D = 0$, return **YES** (for $k = 1$, $D$ is $1$-anonymous; for $\Delta_D = 0$, all $n \ge k$ vertices have degree $(0, 0)$, so $D$ is $n$-anonymous; in both cases $S = \emptyset$ suffices since $s \ge 0$).
3. Otherwise $2 \le k \le n$ and $\Delta_D \ge 1$. Replace $s$ by $\min\{s, n(n - 1)\}$ (since a simple digraph on $n$ vertices has at most $n(n - 1)$ arcs).
4. Run the algorithm of Lemma 3 with $r(\Delta_D) := B(\Delta_D) = \Delta_D + 8(8\Delta_D + 2)^2(\Delta_D + 2)^2$.

**Correctness.** If Lemma 3 returns **YES**, then $D$ has a $k$-insertion set of size $\le s$. Conversely, if $D$ admits a $k$-insertion set of size $\le s$, let $S$ be a $k$-insertion set for $D$ minimizing $(|S|, \Delta_{D+S})$ lexicographically. Then $|S| \le s$ (and $|S| \le n(n - 1)$), and by Lemma 2 we have $\Delta_{D+S} \le B(\Delta_D) = r(\Delta_D)$, so Lemma 3 returns **YES**.

**Running time.** Steps 1–3 take $O(n + |A|)$ time, and Step 4 runs in $g(\Delta_D) \cdot n^{O(1)}$ time (note that $s$ and $k$ are capped to $n^2$ and $n$ respectively, so the dependency is strictly polynomial in $n$ and the input encoding size). Thus `DA` is fixed-parameter tractable with respect to $\Delta_D$. $\square$

---

## References

- R. Bredereck, V. Froese, M. Koseler, M. G. Millani, A. Nichterlein, and R. Niedermeier, *A Parameterized Algorithmics Framework for Degree Sequence Completion Problems in Directed Graphs*, `arXiv:1604.06302v3` (2018); *IPEC 2016*, *LIPIcs* **63**:10:1–10:14 (2017), `doi:10.4230/LIPIcs.IPEC.2016.10`; *Algorithmica* **81**(4):1584–1614 (2019; online 21 August 2018), `doi:10.1007/s00453-018-0494-6`.
- A. Frank and É. Tardos, *An application of simultaneous diophantine approximation in combinatorial optimization*, *Combinatorica* **7**(1):49–65 (1987), `doi:10.1007/bf02579200`.
- R. Kannan, *Minkowski's convex body theorem and integer programming*, *Mathematics of Operations Research* **12**(3):415–440 (1987), `doi:10.1287/moor.12.3.415`.
- H. W. Lenstra Jr., *Integer programming with a fixed number of variables*, *Mathematics of Operations Research* **8**(4):538–548 (1983), `doi:10.1287/moor.8.4.538`.
- J. Edmonds and R. M. Karp, *Theoretical improvements in algorithmic efficiency for network flow problems*, *Journal of the ACM* **19**(2):248–264 (1972), `doi:10.1145/321694.321699`.
