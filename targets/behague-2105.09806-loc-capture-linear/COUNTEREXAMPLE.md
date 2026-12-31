# Disproof of the Localization Capture Time Conjecture (LCTC)

- **Target:** Natalie C. Behague, Anthony Bonato, Melissa A. Huggan, Trent G. Marbach, and Brittany Pittman, *"The localization capture time of a graph"*, `arXiv:2105.09806v1` (*Theoret. Comput. Sci.* **911** (2022), pp. 80–91, `doi:10.1016/j.tcs.2022.02.007`; verified against `arXiv:2105.09806v1`, `CaptureTime0520.tex`, §1–§2; paywalled *TCS* **911** VoR PDF not separately inspected).
- **Conjecture Statement (`CaptureTime0520.tex`, §2, line 91):**
  > **Localization Capture Time Conjecture (LCTC):** If $G$ is a graph of order $n$, then $\mathrm{capt}_\zeta(G) = O(n)$.
- **Verdict:** **DISPROVED, unconditionally.** We construct an explicit infinite family $\{G_{p,q}\}_{p,q \ge 2}$ of finite, simple, connected, diameter-$2$ graphs of order $n(p, q) = 13p + 7q + 5d + 2$ (where $d = \Theta(\log(p+q))$) with exact localization number $\zeta(G_{p,q}) = p + q + d$ and exact localization capture time
  $$\mathrm{capt}_{\zeta}(G_{p,q}) = pq + 1.$$
  Setting $p = q = m$ gives an infinite family of connected diameter-$2$ graphs of order $n_m = 20m + 5\log_2 m + O(1)$ satisfying
  $$\mathrm{capt}_{\zeta}(G_{m,m}) = m^2 + 1 = \left(\frac{1}{400} - o(1)\right) n_m^2 = \Omega(n_m^2),$$
  refuting both LCTC ($\mathrm{capt}_\zeta(G) = O(n)$) and the authors' remark (`CaptureTime0520.tex`, line 88) that $\mathrm{capt}_\zeta(G) \le n$ (already breached at $m = 25$: $n = 547$, $\zeta = 59$, $\mathrm{capt}_\zeta = 626 > n$; and $\mathrm{capt}_\zeta > 2n$ at $m = 45$: $n = 947$, $\zeta = 99$, $\mathrm{capt}_\zeta = 2026 > 2 \cdot 947$).

---

## 1. Exact Game Rules and Diameter-2 Reformulation

Following Behague et al. (`arXiv:2105.09806v1`, §2, lines 63–65; capture-time counting at lines 71–73; standing graph assumptions at line 81), the localization game with $k$ cops on a finite, simple, undirected, connected graph $G = (V, E)$ proceeds in discrete rounds against an invisible, omniscient robber:

1. Before Round 1, the robber chooses an arbitrary starting vertex $r_0 \in V$, so the initial belief set (set of possible robber locations) is $S_0 = V$.
2. In Round $t \ge 1$ (from belief set $S_{t-1} \subseteq V$), the cops choose a subset $U_t \subseteq V$ with $|U_t| \le k$ (placing two cops on the same vertex gives no extra distance information, so $|U_t| = k$ without loss of generality) and observe the distance vector $(d_G(u, r_{t-1}))_{u \in U_t}$.
3. This partitions $S_{t-1}$ into equivalence classes $C \subseteq S_{t-1}$ sharing the same distance vector to $U_t$. If every class satisfies $|C| \le 1$, the robber's vertex is uniquely determined and the cops **capture** the robber in Round $t$.
4. Otherwise, the robber selects any equivalence class $C$ with $|C| \ge 2$ (and a vertex $r_{t-1} \in C$) and moves to any vertex $r_t \in N_G[r_{t-1}]$, yielding the next belief set $S_t = N_G[C] = \bigcup_{v \in C} N_G[v]$.

The localization number $\zeta(G)$ is the least $k$ for which $k$ cops have a winning strategy; $\mathrm{capt}_{\zeta, k}(G)$ is the minimum number of rounds $k$ cops require against optimal robber play, and $\mathrm{capt}_\zeta(G) = \mathrm{capt}_{\zeta, \zeta(G)}(G)$.

### Lemma 1 (Cleared-Set Formulation for Diameter-2 Complement Graphs)
Let $H = (V, E_H)$ be a simple graph whose complement $G = \overline{H}$ is connected of diameter $2$. For any belief set $S \subseteq V$, define its **cleared set** $F = V \setminus S$. Then:
1. For any $u, v \in V$, $d_G(u, v) = 0$ if $u = v$, $d_G(u, v) = 2$ if $uv \in E_H$, and $d_G(u, v) = 1$ if $u \ne v$ and $uv \notin E_H$.
2. Two distinct vertices $v, w \in S \setminus U$ belong to the same distance-equivalence class under cop set $U \subseteq V$ if and only if $N_H(v) \cap U = N_H(w) \cap U$. Equivalently, a vertex $x \in V$ **separates** $\{v, w\}$ (i.e., $d_G(x, v) \ne d_G(x, w)$) if and only if $x \in \mathrm{sep}(v, w) := \{v, w\} \cup (N_H(v) \mathbin{\triangle} N_H(w))$.
3. For every nonempty class $C \subseteq S \setminus U$ with $|C| \ge 2$, the next cleared set after robber expansion $S' = N_G[C]$ is
   $$F' = V \setminus N_G[C] = \bigcap_{v \in C} \bigl(V \setminus N_G[v]\bigr) = \bigcap_{v \in C} N_H(v).$$

*Proof.* Since $\mathrm{diam}(G) = 2$, non-adjacent distinct vertices in $G$ (i.e., edges of $H$) lie at distance $2$ in $G$, giving (1). For $v \in S \setminus U$, $d_G(u, v) \in \{1, 2\}$ for all $u \in U$, with $d_G(u, v) = 2 \iff u \in N_H(v)$, giving (2). Finally, $V \setminus N_G[v] = N_H(v)$ for every $v \in V$, so $V \setminus \bigcup_{v \in C} N_G[v] = \bigcap_{v \in C} N_H(v)$, giving (3). $\square$

Note monotonicity: if $S_1 \supseteq S_2$ (equivalently $F_1 \subseteq F_2$), then the robber can survive at least as many rounds from $S_1$ as from $S_2$.

---

## 2. Explicit Construction of the Counterexample Family $G_{p,q} = \overline{H_{p,q}}$

Fix integers $p \ge 2$ and $q \ge 2$. Let $d = d(p, q)$ be the smallest positive integer satisfying
$$2^d \ge 6p + 3q + 4d + 16.$$
Since $p, q \ge 2$, we have $2^d \ge 34 + 4d$, so $d \ge 6$ and $2^{d-1} > 4d$ for all $p, q \ge 2$ (at $d = 6$: $32 > 24$; by induction, $2^d = 2 \cdot 2^{d-1} > 8d \ge 4(d+1)$).

### Vertex Partition of $H_{p,q}$
We partition $V = V(H_{p,q})$ into the following pairwise disjoint vertex sets (all indices $1$-based except $\ell \in \{0, \dots, d-1\}$ and copy indices $c$):

- **Probe registers:**
  - $P_A = \{p_1, \dots, p_p\}$ ($p$ vertices),
  - $P_B = \{q_1, \dots, q_q\}$ ($q$ vertices),
  - $D = \{d_0, \dots, d_{d-1}\}$ ($d$ vertices),
  - $\{p_{S_1}, p_{S_2}\}$ ($2$ vertices).
- **Start guard pairs:**
  - $S_1$-pairs: $(s_{1,0}, s'_{1,0}), (s_{1,1}, s'_{1,1})$ ($4$ vertices; write $V(S_1) = \{s_{1,0}, s'_{1,0}, s_{1,1}, s'_{1,1}\}$),
  - $S_2$-pairs: $(s_{2,0}, s'_{2,0}), (s_{2,1}, s'_{2,1})$ ($4$ vertices; write $V(S_2) = \{s_{2,0}, s'_{2,0}, s_{2,1}, s'_{2,1}\}$).
- **$D$-guard double-pairs:** For each $\ell \in \{0, \dots, d-1\}$, two pairs $(u_{\ell,a}, u'_{\ell,a})$ and $(u_{\ell,b}, u'_{\ell,b})$ ($4d$ vertices total; write $U_D$).
- **State double-pairs:**
  - For each $r \in \{1, \dots, p\}$, two pairs $(a_{r,a}, a'_{r,a})$ and $(a_{r,b}, a'_{r,b})$ ($4p$ vertices total; write $A_r^+ = \{a_{r,a}, a_{r,b}\}$, $A_r = \{a_{r,a}, a'_{r,a}, a_{r,b}, a'_{r,b}\}$, and $A = \bigcup_{r=1}^p A_r$).
  - For each $s \in \{1, \dots, q\}$, two pairs $(b_{s,a}, b'_{s,a})$ and $(b_{s,b}, b'_{s,b})$ ($4q$ vertices total; write $B_s^+ = \{b_{s,a}, b_{s,b}\}$, $B_s = \{b_{s,a}, b'_{s,a}, b_{s,b}, b'_{s,b}\}$, and $B = \bigcup_{s=1}^q B_s$).
- **Transition vertices:**
  - Two copies of $(X, Y)$: $X^{(c)} = \{x_1^{(c)}, \dots, x_p^{(c)}\}$ and $Y^{(c)} = \{y_2^{(c)}, \dots, y_q^{(c)}\}$ for $c \in \{0, 1\}$ ($2p + 2(q-1)$ vertices; write $X_r = \{x_r^{(0)}, x_r^{(1)}\}$, $Y_s = \{y_s^{(0)}, y_s^{(1)}\}$ for $s \ge 2$, $X = \bigcup_r X_r$, $Y = \bigcup_{s \ge 2} Y_s$).
  - Three copies of carry pairs $(Z, Z')$: $Z^{(c)} = \{z_1^{(c)}, \dots, z_{p-1}^{(c)}\}$ and $Z'^{(c)} = \{z'^{(c)}_1, \dots, z'^{(c)}_{p-1}\}$ for $c \in \{0, 1, 2\}$ ($6(p-1)$ vertices; write $Z_r = \{z_r^{(0)}, z_r^{(1)}, z_r^{(2)}\}$, $Z'_r = \{z'^{(0)}_r, z'^{(1)}_r, z'^{(2)}_r\}$, $Z = \bigcup_{r=1}^{p-1} Z_r$, $Z' = \bigcup_{r=1}^{p-1} Z'_r$).

Summing all sets gives the exact order
$$n(p, q) = p + q + d + 2 + 8 + 4d + 4p + 4q + 2p + 2(q-1) + 6(p-1) = 13p + 7q + 5d + 2.$$
Set $k := p + q + d$.

### Edge Set of $H_{p,q}$
We assign each group of non-$D$ vertices a unique **$D$-code** $\gamma \in \{0, 1\}^d$ (meaning a vertex $v$ with code $\gamma$ is adjacent in $H_{p,q}$ to $\{d_\ell \in D : \gamma_\ell = 1\}$) as follows:
1. Assign two distinct codes $\gamma(X^{(0)} \cup Y^{(0)}) = 0^d$ and $\gamma(X^{(1)} \cup Y^{(1)})$ to the two copies of $X \cup Y$.
2. For each $\ell = 0, \dots, d-1$ and $m \in \{a, b\}$, greedily pick an unused code $\gamma^0_{\ell,m}$ with bit $\ell$ equal to $0$ such that $\gamma^1_{\ell,m} := \gamma^0_{\ell,m} \oplus e_\ell$ is also unused; assign $\gamma^0_{\ell,m}$ to $u'_{\ell,m}$ and $\gamma^1_{\ell,m}$ to $u_{\ell,m}$. (At every step at most $2 + 4\ell + 2 \le 4d < 2^{d-1}$ codes are used, so such a pair always exists.)
3. Assign a fresh, pairwise-distinct unused code to each of the following objects (both vertices of a pair receive the same code):
   - every individual vertex of $P_A \cup P_B \cup \{p_{S_1}, p_{S_2}\}$ ($p + q + 2$ codes),
   - every pair $(s_{t,m}, s'_{t,m})$ for $t \in \{1, 2\}, m \in \{0, 1\}$ ($4$ codes),
   - every carry pair $(z_r^{(c)}, z'^{(c)}_r)$ for $r \in \{1, \dots, p-1\}, c \in \{0, 1, 2\}$ ($3(p-1)$ codes),
   - every state pair $(a_{r,m}, a'_{r,m})$ and $(b_{s,m}, b'_{s,m})$ for $r \in [p], s \in [q], m \in \{a, b\}$ ($2p + 2q$ codes).

Total codes used: $2 + 4d + (p+q+2) + 4 + 3(p-1) + 2p + 2q = 6p + 3q + 4d + 5 < 2^d$, so all codes exist and are pairwise distinct.

Now add the remaining edges of $H_{p,q}$ (no edges exist inside $D$, inside $U_D$, or inside $X \cup Y \cup Z \cup Z'$):
- **Start pairs ($t \in \{1, 2\}, m \in \{0, 1\}$):**
  - $s_{t,m}$ is adjacent to $p_{S_t}$ (while $s'_{t,m}$ is not).
  - Every vertex in $V(S_1) \cup V(S_2)$ is adjacent to $A_1^+ \cup B_1^+ = \{a_{1,a}, a_{1,b}, b_{1,a}, b_{1,b}\}$.
  - Every vertex in $V(S_1)$ is adjacent to $\{a'_{1,a}, b'_{1,a}\}$ (and not to $\{a'_{1,b}, b'_{1,b}\}$).
  - Every vertex in $V(S_2)$ is adjacent to $\{a'_{1,b}, b'_{1,b}\}$ (and not to $\{a'_{1,a}, b'_{1,a}\}$).
- **State pairs $A_r$ ($r \in \{1, \dots, p\}$, $m \in \{a, b\}$):**
  - $a_{r,m}$ is adjacent to $p_r$, $X_r$, all of $Y$, and (if $r \ge 2$) $Z_{r-1} \cup Z'_{r-1}$.
  - $a'_{r,m}$ is adjacent to all of $Y$ and (if $r \ge 2$) $Z_{r-1}$ (missing $p_r$, $X_r$, and $Z'_{r-1}$).
- **State pairs $B_s$ ($s \in \{1, \dots, q\}$, $m \in \{a, b\}$):**
  - $b_{s,m}$ is adjacent to $q_s$, all of $X$, $Y_s$ (if $s \ge 2$), and (if $s = 1$) all of $Z \cup Z'$.
  - $b'_{s,m}$ is adjacent to all of $X$ and (if $s = 1$) all of $Z'$ (missing $q_s$, $Y_s$ if $s \ge 2$, and all of $Z$ if $s = 1$).
- **Transition vertices to $P_A \cup P_B$:**
  - For $c \in \{0, 1\}$, $r \in \{1, \dots, p\}$: $x_r^{(c)}$ is adjacent to $(P_A \setminus \{p_r\}) \cup P_B$.
  - For $c \in \{0, 1\}$, $s \in \{2, \dots, q\}$: $y_s^{(c)}$ is adjacent to $P_A \cup (P_B \setminus \{q_{s-1}\})$.
  - For $c \in \{0, 1, 2\}$, $r \in \{1, \dots, p-1\}$: $z_r^{(c)}$ is adjacent to $(P_A \setminus \{p_r\}) \cup P_B$, and $z'^{(c)}_r$ is adjacent to $P_A \cup (P_B \setminus \{q_q\})$.

Finally, define $G_{p,q} := \overline{H_{p,q}}$.

---

## 3. Exact Structural Lemmas

### Lemma 2 (Diameter 2)
For all $p, q \ge 2$, $G_{p,q}$ is connected and $\mathrm{diam}(G_{p,q}) = 2$.

*Proof.* $E(H_{p,q}) \ne \emptyset$, so $\mathrm{diam}(G_{p,q}) \ge 2$. Let $uv \in E(H_{p,q})$ be any non-edge of $G_{p,q}$. Since $D$ is an independent set in $H_{p,q}$, at most one of $u, v$ lies in $D$.
- If neither $u$ nor $v$ lies in $D$, then since vertices of $U_D$ have $H$-neighbors exclusively in $D$, every $w \in U_D \setminus \{u, v\}$ (at least $4d - 2 \ge 22$ vertices) satisfies $uw, vw \notin E(H_{p,q})$, giving a path $u - w - v$ of length $2$ in $G_{p,q}$.
- If $u = d_\ell \in D$ and $v \notin D$, both $u'_{\ell,a}$ and $u'_{\ell,b}$ have bit $\ell$ equal to $0$ (so neither is $H$-adjacent to $d_\ell$) and have no $H$-edges to $V \setminus D$. Picking $w \in \{u'_{\ell,a}, u'_{\ell,b}\} \setminus \{v\}$ yields a path $u - w - v$ of length $2$ in $G_{p,q}$. $\square$

### Lemma 3 (Exact Separator Partition)
Define the following $k + 2 = d + p + q + 2$ pairwise-disjoint subsets of $V$:
- $W_{D,\ell} := \{d_\ell, u_{\ell,a}, u'_{\ell,a}, u_{\ell,b}, u'_{\ell,b}\}$ for $\ell \in \{0, \dots, d-1\}$;
- $W_{S_1} := \{p_{S_1}\} \cup V(S_1)$ and $W_{S_2} := \{p_{S_2}\} \cup V(S_2)$;
- $\widetilde{E}_r := \{p_r\} \cup X_r \cup Z'_{r-1}$ (with $Z'_0 := \emptyset$) and $W_{A,r} := \widetilde{E}_r \cup A_r$ for $r \in \{1, \dots, p\}$;
- $\widetilde{F}_1 := \{q_1\} \cup Z$, $\widetilde{F}_s := \{q_s\} \cup Y_s$ ($s \ge 2$), and $W_{B,s} := \widetilde{F}_s \cup B_s$ for $s \in \{1, \dots, q\}$.

Then these $k + 2$ sets partition $V$, and by direct inspection of symmetric differences $N_H(u) \mathbin{\triangle} N_H(v)$:
1. $\mathrm{sep}(u_{\ell,m}, u'_{\ell,m}) = \{d_\ell, u_{\ell,m}, u'_{\ell,m}\} \subseteq W_{D,\ell}$ for all $\ell \in \{0, \dots, d-1\}, m \in \{a, b\}$.
2. $\mathrm{sep}(s_{t,m}, s'_{t,m}) = \{p_{S_t}, s_{t,m}, s'_{t,m}\} \subseteq W_{S_t}$ for all $t \in \{1, 2\}, m \in \{0, 1\}$. (Notice $a'_{1,a}, b'_{1,a}$ are adjacent to all of $V(S_1)$ and none of $V(S_2)$, while $a'_{1,b}, b'_{1,b}$ are adjacent to all of $V(S_2)$ and none of $V(S_1)$, so no vertex of $A \cup B$ separates $s_{t,m}$ from $s'_{t,m}$.)
3. For $r \ge 2$, $\mathrm{sep}(a_{r,m}, a'_{r,m}) = \widetilde{E}_r \cup \{a_{r,m}, a'_{r,m}\} \subseteq W_{A,r}$ ($m \in \{a, b\}$). For $r = 1$:
   $$\mathrm{sep}(a_{1,a}, a'_{1,a}) = \widetilde{E}_1 \cup \{a_{1,a}, a'_{1,a}\} \cup V(S_2), \qquad \mathrm{sep}(a_{1,b}, a'_{1,b}) = \widetilde{E}_1 \cup \{a_{1,b}, a'_{1,b}\} \cup V(S_1).$$
4. For $s \ge 2$, $\mathrm{sep}(b_{s,m}, b'_{s,m}) = \widetilde{F}_s \cup \{b_{s,m}, b'_{s,m}\} \subseteq W_{B,s}$ ($m \in \{a, b\}$). For $s = 1$:
   $$\mathrm{sep}(b_{1,a}, b'_{1,a}) = \widetilde{F}_1 \cup \{b_{1,a}, b'_{1,a}\} \cup V(S_2), \qquad \mathrm{sep}(b_{1,b}, b'_{1,b}) = \widetilde{F}_1 \cup \{b_{1,b}, b'_{1,b}\} \cup V(S_1).$$
5. Setting $W_{\mathrm{core}} := D \cup W_{S_1} \cup W_{S_2} \cup \bigcup_{r=1}^p \widetilde{E}_r \cup \bigcup_{s=1}^q \widetilde{F}_s$:
   - For every $i \in [p]$, $j \in \{1, \dots, q-1\}$, $c \in \{0, 1\}$:
     $$\mathrm{sep}\bigl(x_i^{(c)}, y_{j+1}^{(c)}\bigr) \cap W_{\mathrm{core}} = \{p_i, q_j, x_i^{(c)}, y_{j+1}^{(c)}\}.$$
   - For every $i \in \{1, \dots, p-1\}$, $c \in \{0, 1, 2\}$:
     $$\mathrm{sep}\bigl(z_i^{(c)}, z'^{(c)}_i\bigr) \cap W_{\mathrm{core}} = \{p_i, q_q, z_i^{(c)}, z'^{(c)}_i\}.$$

*Proof.* Every claim is an immediate check from the edge definition of $H_{p,q}$: vertices in the same pair share the exact same $D$-code (except $(u_{\ell,m}, u'_{\ell,m})$ differing only at $d_\ell$); $X \cup Y \cup Z \cup Z'$ is independent in $H_{p,q}$ and has no $H$-edges to $W_{S_1} \cup W_{S_2}$; and on $P_A \cup P_B$, $N_H(x_i^{(c)}) \mathbin{\triangle} N_H(y_{j+1}^{(c)}) = \{p_i, q_j\}$ while $N_H(z_i^{(c)}) \mathbin{\triangle} N_H(z'^{(c)}_i) = \{p_i, q_q\}$. $\square$

---

## 4. Upper Bound: $\zeta(G_{p,q}) \le k$ and $\mathrm{capt}_{\zeta, k}(G_{p,q}) \le pq + 1$

### Proposition 1 (Explicit $k$-Cop Strategy in $pq + 1$ Rounds)
On $G_{p,q}$, $k = p + q + d$ cops capture the robber in at most $pq + 1$ rounds.

*Proof.* We specify the $k$-cop placements explicitly and track the equivalence classes via Lemma 1:

- **Round 1 (from $S_0 = V$):** Play $U_0 := P_A \cup P_B \cup D$ (size $p + q + d = k$).
  - Because $D \subseteq U_0$, vertices with different $D$-codes lie in different classes.
  - Every vertex of $P_A \cup P_B \cup D$ is occupied (distance $0$).
  - Every $D$-guard pair $(u_{\ell,m}, u'_{\ell,m})$ is separated by $d_\ell \in U_0$.
  - Every state pair $(a_{r,m}, a'_{r,m})$ is separated by $p_r \in U_0$, and every $(b_{s,m}, b'_{s,m})$ is separated by $q_s \in U_0$.
  - Inside each copy $X^{(c)} \cup Y^{(c)}$, $x_r^{(c)}$ misses only $p_r \in U_0$ while $y_s^{(c)}$ misses only $q_{s-1} \in U_0$, so all $p + q - 1$ vertices have pairwise distinct signatures on $P_A \cup P_B$.
  - Inside each carry pair $(z_r^{(c)}, z'^{(c)}_r)$, $p_r \in U_0$ separates $z_r^{(c)}$ from $z'^{(c)}_r$.
  - Since $p_{S_1}, p_{S_2} \notin U_0$, the only equivalence classes of size $\ge 2$ are the four start pairs $(s_{t,m}, s'_{t,m})$ ($t \in \{1, 2\}, m \in \{0, 1\}$), each having unique $D$-code and no $H$-edges to $P_A \cup P_B$.
  - Whichever start pair $(s_{t,m}, s'_{t,m})$ the robber chooses, $F_1 = N_H(s_{t,m}) \cap N_H(s'_{t,m})$ contains $A_1^+ \cup B_1^+$ (so $A_1^+ \cup B_1^+$ is cleared, i.e., $S_1 \cap (A_1^+ \cup B_1^+) = \emptyset$).

- **Rounds $2$ through $pq + 1$:** Visit all pairs $(i, j) \in [p] \times [q]$ in lexicographic order $(1,1), (1,2), \dots, (1,q), (2,1), \dots, (p,q)$. At step $(i, j)$, we maintain the invariant that $A_i^+ \cup B_j^+ \subseteq F$ (cleared). Play
  $$U_{i,j} := \{p_{S_1}, p_{S_2}\} \cup D \cup (P_A \setminus \{p_i\}) \cup (P_B \setminus \{q_j\}), \qquad |U_{i,j}| = 2 + d + (p-1) + (q-1) = k.$$
  - Since $D \subseteq U_{i,j}$, only vertices with the same $D$-code can collide.
  - All $D$-guard pairs are separated by $D$; all four start pairs are separated by $p_{S_1}, p_{S_2} \in U_{i,j}$.
  - Every state pair in $A_r$ ($r \ne i$) is separated by $p_r \in U_{i,j}$; for $r = i$, $a_{i,a}, a_{i,b} \in F$ are already cleared, leaving only the singletons $a'_{i,a}, a'_{i,b}$ in their respective $D$-code classes. Symmetrically, all $B_s$ ($s \ne j$) are separated by $q_s \in U_{i,j}$, and $b_{j,a}, b_{j,b} \in F$ are already cleared.
  - Every unoccupied probe vertex $p_i, q_j$ has its own unique $D$-code.
  - Inside each copy $c \in \{0, 1\}$ of $X^{(c)} \cup Y^{(c)}$: every $x_r^{(c)}$ ($r \ne i$) misses $p_r \in U_{i,j}$, every $y_s^{(c)}$ ($s \ne j+1$) misses $q_{s-1} \in U_{i,j}$, whereas $x_i^{(c)}$ has signature $(P_A \setminus \{p_i\}) \cup (P_B \setminus \{q_j\})$ on $P_A \cup P_B$.
    - If $j < q$: $y_{j+1}^{(c)}$ also misses only $q_j \notin U_{i,j}$, so $\{x_i^{(c)}, y_{j+1}^{(c)}\}$ collides for $c \in \{0, 1\}$, and every carry pair $(z_r^{(c)}, z'^{(c)}_r)$ is separated by $q_q \in U_{i,j}$. Thus the only colliding classes are $\{x_i^{(0)}, y_{j+1}^{(0)}\}$ and $\{x_i^{(1)}, y_{j+1}^{(1)}\}$; both have $N_H(x_i^{(c)}) \cap N_H(y_{j+1}^{(c)}) \supseteq A_i^+ \cup B_{j+1}^+$, advancing the invariant to $(i, j+1)$.
    - If $j = q$ and $i < p$: no $y_s^{(c)}$ misses $q_q$, so $X^{(c)} \cup Y^{(c)}$ is completely separated! Every carry pair $(z_r^{(c)}, z'^{(c)}_r)$ with $r \ne i$ is separated by $p_r \in U_{i,q}$, while for $r = i$ neither $p_i$ nor $q_q$ is in $U_{i,q}$. Thus the only colliding classes are $\{z_i^{(c)}, z'^{(c)}_i\}$ ($c \in \{0, 1, 2\}$); all three have $N_H(z_i^{(c)}) \cap N_H(z'^{(c)}_i) \supseteq A_{i+1}^+ \cup B_1^+$, advancing the invariant to $(i+1, 1)$.
    - If $(i, j) = (p, q)$: no $y_s^{(c)}$ misses $q_q$ and there is no carry pair for $r = p$, so **every** equivalence class has size at most $1$ and the robber is captured on Round $pq + 1$. $\square$

---

## 5. Lower Bounds: $\zeta(G_{p,q}) \ge k$ and $\mathrm{capt}_{\zeta, k}(G_{p,q}) \ge pq + 1$

Define the following explicit robber belief-state lower-bound invariants (subsets of $V$):
- Let $T := X \cup Y \cup Z \cup Z'$.
- For $\sigma \in \{0, 1, 2\}$, define the **reset invariants**:
  $$\mathcal{R}_0 := U_D \cup A \cup B \cup V(S_1) \cup V(S_2), \qquad \mathcal{R}_1 := U_D \cup A \cup B \cup V(S_2), \qquad \mathcal{R}_2 := U_D \cup A \cup B \cup V(S_1).$$
- For $(i, j) \in [p] \times [q]$, define the **counter invariants**:
  $$\mathcal{I}_{i,j} := T \cup U_D \cup V(S_1) \cup V(S_2) \cup \bigcup_{r \ne i} A_r \cup \bigcup_{s \ne j} B_s.$$

By direct inspection of $N_H(u) \cap N_H(v)$ for every pair $(u, v)$:
- **Reset transitions:**
  - Every guard pair $(u, u')$ in $U_D$, in $A_r$ ($r \ge 2$), or in $B_s$ ($s \ge 2$) has $(N_H(u) \cap N_H(u')) \cap \mathcal{R}_0 = \emptyset$, so choosing $(u, u')$ yields $N_G[\{u, u'\}] \supseteq \mathcal{R}_0$.
  - Pairs $(a_{1,a}, a'_{1,a})$ and $(b_{1,a}, b'_{1,a})$ have $(N_H(u) \cap N_H(u')) \cap \mathcal{R}_1 = \emptyset$ (they clear only vertices in $V(S_1)$ among $\mathcal{R}_0$), so choosing either yields $N_G[\{u, u'\}] \supseteq \mathcal{R}_1$.
  - Symmetrically, choosing $(a_{1,b}, a'_{1,b})$ or $(b_{1,b}, b'_{1,b})$ yields $N_G[\{u, u'\}] \supseteq \mathcal{R}_2$.
- **Start transitions:** Every start pair $(s_{t,m}, s'_{t,m})$ has $(N_H(s_{t,m}) \cap N_H(s'_{t,m})) \cap \mathcal{I}_{1,1} = \emptyset$, so choosing it yields $N_G[\{s_{t,m}, s'_{t,m}\}] \supseteq \mathcal{I}_{1,1}$.
- **Counter transitions:** Every pair $\{x_i^{(c)}, y_{j+1}^{(c)}\}$ ($i \in [p], j < q, c \in \{0, 1\}$) yields $N_G[\{x_i^{(c)}, y_{j+1}^{(c)}\}] \supseteq \mathcal{I}_{i, j+1}$, and every carry pair $\{z_i^{(c)}, z'^{(c)}_i\}$ ($i < p, c \in \{0, 1, 2\}$) yields $N_G[\{z_i^{(c)}, z'^{(c)}_i\}] \supseteq \mathcal{I}_{i+1, 1}$.

### Lemma 4 (No-Escape at Reset Invariants)
From any belief set $S \supseteq \mathcal{R}_\sigma$ ($\sigma \in \{0, 1, 2\}$), **no** cop placement $U \subseteq V$ of size $|U| \le k$ can simultaneously separate all guard pairs in $U_D \cup A \cup B$ and all uncleared start pairs in $\mathcal{R}_\sigma \cap (V(S_1) \cup V(S_2))$.

*Proof.* Suppose for contradiction that $|U| \le k$ separates all these pairs. Let $c_t := |U \cap W_{S_t}|$ and $e_t := \mathbf{1}[U \cap V(S_t) \ne \emptyset]$ for $t \in \{1, 2\}$.
- Whenever $V(S_t) \subseteq \mathcal{R}_\sigma$, $U$ must separate both pairs $(s_{t,0}, s'_{t,0})$ and $(s_{t,1}, s'_{t,1})$. By Lemma 3(2), if $p_{S_t} \notin U$ then $c_t \ge 2 \ge 1 + e_t$; if $p_{S_t} \in U$ then $c_t \ge 1 + e_t$ immediately. Thus $c_t \ge 1 + e_t$ whenever $V(S_t) \subseteq \mathcal{R}_\sigma$, and $c_t \ge e_t$ otherwise.
- Since at least one of $V(S_1), V(S_2)$ lies in $\mathcal{R}_\sigma$, we always have $c_1 + c_2 \ge 1 + e_1 + e_2$ (and $c_1 + c_2 \ge 2 + e_1 + e_2$ if $\sigma = 0$).
- By Lemma 3(1), $|U \cap W_{D,\ell}| \ge 1$ for every $\ell \in \{0, \dots, d-1\}$.
- By Lemma 3(3)–(4), $|U \cap W_{A,r}| \ge 1$ for every $r \ge 2$ and $|U \cap W_{B,s}| \ge 1$ for every $s \ge 2$.
- **Case 1 ($e_1 = 0$ or $e_2 = 0$):** Say $e_2 = 0$, so $U \cap V(S_2) = \emptyset$. By Lemma 3(3)–(4), $\mathrm{sep}(a_{1,a}, a'_{1,a}) \cap U \subseteq W_{A,1}$ and $\mathrm{sep}(b_{1,a}, b'_{1,a}) \cap U \subseteq W_{B,1}$, forcing $|U \cap W_{A,1}| \ge 1$ and $|U \cap W_{B,1}| \ge 1$ as well. (Symmetric if $e_1 = 0$, using $(a_{1,b}, a'_{1,b})$ and $(b_{1,b}, b'_{1,b})$.) Summing over all $k + 2$ disjoint regions of Lemma 3 gives
  $$|U| \ge d + p + q + (c_1 + c_2) \ge d + p + q + 1 = k + 1 > k,$$
  a contradiction.
- **Case 2 ($e_1 = 1$ and $e_2 = 1$):** Then $c_1 + c_2 \ge 1 + 1 + 1 = 3$. Summing over $W_{S_1}, W_{S_2}, W_{D,\ell}$ ($\ell < d$), $W_{A,r}$ ($r \ge 2$), and $W_{B,s}$ ($s \ge 2$) yields
  $$|U| \ge 3 + d + (p - 1) + (q - 1) = d + p + q + 1 = k + 1 > k,$$
  again a contradiction. $\square$

### Theorem 1 (Exact Localization Number)
For all $p, q \ge 2$, $\zeta(G_{p,q}) = k = p + q + d$.

*Proof.* Proposition 1 gives $\zeta(G_{p,q}) \le k$. For $\zeta(G_{p,q}) \ge k$, we show that against any $k - 1$ cops, the robber maintains the invariant $S \supseteq \mathcal{R}_\sigma$ (for some $\sigma \in \{0, 1, 2\}$) or $S \supseteq \mathcal{I}_{1,1}$ forever. Initially $S_0 = V \supseteq \mathcal{R}_0$.
- From $S \supseteq \mathcal{R}_\sigma$: by Lemma 4 (since $|U| \le k - 1 < k$), either some guard pair in $U_D \cup A \cup B$ is unseparated (robber moves into some $\mathcal{R}_{\sigma'}$) or some uncleared start pair in $S_1 \cup S_2$ is unseparated (robber moves into $\mathcal{I}_{1,1}$).
- From $S \supseteq \mathcal{I}_{1,1}$: the $k$ pairwise-disjoint regions $W_{D,0}, \dots, W_{D,d-1}, W_{S_1}, W_{S_2}, W_{A,2}, \dots, W_{A,p}, W_{B,2}, \dots, W_{B,q}$ each contain an uncleared double-pair whose separator sets lie **entirely inside that region** (Lemma 3(1)–(4), since $r, s \ge 2$). By pigeonhole, $|U| \le k - 1$ fails to hit at least one of these $k$ regions, leaving either a guard pair in $U_D \cup \bigcup_{r \ge 2} A_r \cup \bigcup_{s \ge 2} B_s$ unseparated (robber moves into $\mathcal{R}_0$) or a start pair in $S_1 \cup S_2$ unseparated (robber stays in $\mathcal{I}_{1,1}$).

Hence $k - 1$ cops can never capture the robber, so $\zeta(G_{p,q}) = k$. $\square$

### Theorem 2 (Exact Capture Time and Refutation of LCTC)
For all $p, q \ge 2$, $\mathrm{capt}_{\zeta}(G_{p,q}) = pq + 1$.

*Proof.* By Theorem 1 and Proposition 1, $\mathrm{capt}_{\zeta}(G_{p,q}) = \mathrm{capt}_{\zeta,k}(G_{p,q}) \le pq + 1$. For the lower bound, let $\tau(S)$ denote the optimal capture time from belief set $S$ with $k$ cops. Define the remaining-step rank of $(i, j) \in [p] \times [q]$ by
$$\rho(i, j) := (p - i)q + (q - j) + 1 \in \{1, 2, \dots, pq\},$$
so $\rho(p, q) = 1$, $\rho(1, 1) = pq$, $\rho(i, j) = \rho(i, j+1) + 1$ for $j < q$, and $\rho(i, q) = \rho(i+1, 1) + 1$ for $i < p$. We prove by induction on $M = 1, 2, \dots, pq + 1$ that:
- $\tau(S) \ge \min(\rho(i, j), M)$ whenever $S \supseteq \mathcal{I}_{i,j}$, and
- $\tau(S) \ge M$ whenever $S \supseteq \mathcal{R}_\sigma$ ($\sigma \in \{0, 1, 2\}$).

The base case $M = 1$ is immediate since $|\mathcal{I}_{i,j}|, |\mathcal{R}_\sigma| \ge 2$, so at least $1$ round is always needed. Assume the claim holds for $M - 1$ (with $2 \le M \le pq + 1$).

1. **Reset states ($S \supseteq \mathcal{R}_\sigma$):** Let $U \subseteq V$ have $|U| \le k$. By Lemma 4, either some guard pair in $U_D \cup A \cup B$ is unseparated (yielding $S' \supseteq \mathcal{R}_{\sigma'}$, with $\tau(S') \ge M - 1$ by induction) or some uncleared start pair is unseparated (yielding $S' \supseteq \mathcal{I}_{1,1}$, with $\tau(S') \ge \min(pq, M - 1) = M - 1$ since $M \le pq + 1$). Thus $\tau(S) \ge 1 + (M - 1) = M$.

2. **Counter states ($S \supseteq \mathcal{I}_{i,j}$ with $\rho(i, j) \ge 2$, i.e., $(i, j) \ne (p, q)$):** Let $U \subseteq V$ have $|U| \le k$. If $U$ fails to separate any uncleared guard pair in $U_D \cup \bigcup_{r \ne i} A_r \cup \bigcup_{s \ne j} B_s$, the robber moves into some $\mathcal{R}_\sigma$, giving $\tau(S') \ge M - 1 \ge \min(\rho(i,j), M) - 1$. If $U$ fails to separate any start pair in $S_1 \cup S_2$, the robber moves into $\mathcal{I}_{1,1}$, giving $\tau(S') \ge \min(pq, M - 1) \ge \min(\rho(i,j), M) - 1$.

   Assume now that $U$ separates all these guard and start pairs. Again set $c_t := |U \cap W_{S_t}| \ge 1 + e_t$ where $e_t := \mathbf{1}[U \cap V(S_t) \ne \emptyset]$ ($t \in \{1, 2\}$), so $c_1 + c_2 \ge 2 + e_1 + e_2$. By Lemma 3(1)–(4), $|U \cap W_{D,\ell}| \ge 1$ ($\ell < d$), $|U \cap W_{A,r}| \ge 1$ ($r \ge 2, r \ne i$), and $|U \cap W_{B,s}| \ge 1$ ($s \ge 2, s \ne j$).

   - **Case A ($e_1 = 0$ or $e_2 = 0$):** As in Lemma 4, if $i \ne 1$ then $|U \cap W_{A,1}| \ge 1$, and if $j \ne 1$ then $|U \cap W_{B,1}| \ge 1$. Summing over all $k$ active regions ($W_{D,\ell}$, $W_{S_1}$, $W_{S_2}$, $W_{A,r}$ for $r \ne i$, $W_{B,s}$ for $s \ne j$) yields
     $$k \ge |U| \ge d + (2 + e_1 + e_2) + (p - 1) + (q - 1) = k + e_1 + e_2.$$
     Hence $e_1 = e_2 = 0$, every active region receives **exactly one** cop, and the two cleared regions $W_{A,i}$ and $W_{B,j}$ receive **zero** cops ($U \cap (W_{A,i} \cup W_{B,j}) = \emptyset$). Moreover, for a single cop in an active region to separate both pairs of its double-pair (Lemma 3(1)–(4)), we must have $U \cap W_{D,\ell} = \{d_\ell\}$, $U \cap W_{S_t} = \{p_{S_t}\}$, $U \cap W_{A,r} \subseteq \widetilde{E}_r$ ($r \ne i$), and $U \cap W_{B,s} \subseteq \widetilde{F}_s$ ($s \ne j$). In particular $U \subseteq W_{\mathrm{core}}$.
     - If $j < q$: since $U \cap (W_{A,i} \cup W_{B,j}) = \emptyset$, we have $p_i, q_j, x_i^{(0)}, x_i^{(1)} \notin U$. Since $|U \cap W_{B, j+1}| = 1$, at most one of $y_{j+1}^{(0)}, y_{j+1}^{(1)}$ lies in $U$. Picking $c \in \{0, 1\}$ with $y_{j+1}^{(c)} \notin U$, Lemma 3(5) gives $\mathrm{sep}(x_i^{(c)}, y_{j+1}^{(c)}) \cap U = \emptyset$. The robber moves into $S' \supseteq \mathcal{I}_{i, j+1}$, where by induction $\tau(S') \ge \min(\rho(i, j+1), M - 1) = \min(\rho(i, j), M) - 1$.
     - If $j = q$ (so $i < p$): we have $p_i, q_q \notin U$. Since $|U \cap W_{B, 1}| = 1$, $U$ contains at most one vertex of $\{z_i^{(0)}, z_i^{(1)}, z_i^{(2)}\} \subseteq \widetilde{F}_1$; since $|U \cap W_{A, i+1}| = 1$, $U$ contains at most one vertex of $\{z'^{(0)}_i, z'^{(1)}_i, z'^{(2)}_i\} \subseteq \widetilde{E}_{i+1}$. Thus some $c \in \{0, 1, 2\}$ satisfies $z_i^{(c)}, z'^{(c)}_i \notin U$. By Lemma 3(5), $\mathrm{sep}(z_i^{(c)}, z'^{(c)}_i) \cap U = \emptyset$. The robber moves into $S' \supseteq \mathcal{I}_{i+1, 1}$, giving $\tau(S') \ge \min(\rho(i+1, 1), M - 1) = \min(\rho(i, q), M) - 1$.

   - **Case B ($e_1 = 1$ and $e_2 = 1$):** Then $c_1 + c_2 \ge 4$.
     - If $i = 1$ or $j = 1$, the remaining uncleared regions $W_{D,\ell}$ ($\ell < d$), $W_{A,r}$ ($r \ge 2, r \ne i$), and $W_{B,s}$ ($s \ge 2, s \ne j$) number at least $d + (p + q - 3)$, forcing $|U| \ge 4 + d + p + q - 3 = k + 1 > k$, impossible.
     - If $i \ge 2$ and $j \ge 2$, the remaining uncleared regions $W_{D,\ell}$, $W_{A,r}$ ($r \notin \{1, i\}$), and $W_{B,s}$ ($s \notin \{1, j\}$) number $d + (p - 2) + (q - 2) = k - 4$, matching the remaining budget $k - 4$ exactly! Hence $c_1 = c_2 = 2$, every region among $W_{D,\ell}$, $W_{A,r}$ ($r \notin \{1, i\}$), and $W_{B,s}$ ($s \notin \{1, j\}$) receives exactly one cop (in $D$, $\widetilde{E}_r$, or $\widetilde{F}_s$ respectively), and **$W_{A,1} \cup W_{B,1} \cup W_{A,i} \cup W_{B,j}$ receives zero cops**! Therefore $U \subseteq W_{\mathrm{core}}$, $p_1, q_1, x_1^{(0)}, x_1^{(1)} \notin U$, and $|U \cap W_{B,2}| \le 1$ (either $0$ if $j = 2$, or $1$ if $j > 2$). Choosing $c \in \{0, 1\}$ with $y_2^{(c)} \notin U$, Lemma 3(5) gives $\mathrm{sep}(x_1^{(c)}, y_2^{(c)}) \cap U = \emptyset$. The robber moves into $S' \supseteq \mathcal{I}_{1, 2}$. Since $i \ge 2$ and $j \ge 2$, we have $\rho(1, 2) = pq - 1 > pq - q - 1 \ge \rho(i, j)$, so by induction
       $$\tau(S') \ge \min(\rho(1, 2), M - 1) \ge \min(\rho(i, j), M) - 1.$$

In every case $\tau(S) \ge \min(\rho(i, j), M)$, completing the induction. Evaluating at $M = pq + 1$ on $S_0 = V \supseteq \mathcal{R}_0$ yields $\mathrm{capt}_\zeta(G_{p,q}) = \tau(V) \ge pq + 1$. Combined with Proposition 1, $\mathrm{capt}_\zeta(G_{p,q}) = pq + 1$. $\square$

### Corollary (Quadratic Lower Bound Refuting LCTC)
Taking $p = q = m$ for all $m \ge 2$ yields an infinite family of connected diameter-$2$ graphs $G_{m,m}$ of order $n_m = 20m + 5d(m) + 2 = (20 + o(1))m$ with $\zeta(G_{m,m}) = 2m + d(m) = \Theta(n_m)$ and
$$\mathrm{capt}_{\zeta}(G_{m,m}) = m^2 + 1 = \left(\frac{1}{400} - o(1)\right) n_m^2 = \omega(n_m).$$
In particular, the Localization Capture Time Conjecture ($\mathrm{capt}_\zeta(G) = O(n)$) is **false**. $\square$

---

## 6. Computational Verification

The standalone pure-stdlib, exact-arithmetic (zero floats, zero `/` division) script [`verify.py`](verify.py) constructs $G_{p,q} = \overline{H_{p,q}}$, computes literal all-pairs shortest paths via BFS, and independently verifies:
1. **Game-rule sanity check:** exact $2^n$ minimax on $K_{1,5}$ ($\zeta = 1, \mathrm{capt}_\zeta = 4$) and $C_5$ ($\zeta = 2, \mathrm{capt}_\zeta = 1$), matching `arXiv:2105.09806v1` §1 verbatim.
2. **Exact diameter $2$ & graph well-formedness:** verified on $11$ parameter pairs $(p, q) \in \{(2,2), (2,3), (3,2), (3,3), (5,5), (10,10), (20,20), (25,25), (30,30), (40,40), (45,45)\}$.
3. **Literal $k$-cop winning trace (Proposition 1):** simulates every round from $S_0 = V$ through all $pq + 1$ rounds using actual BFS distance vectors and closed-neighborhood expansions in $G_{p,q}$ (checking both $S_1$- and $S_2$-branches and verifying all transition copies match).
4. **Exhaustive separator, disjointness, and invariant checks (Lemmas 3–4, Theorems 1–2):** verifies exact $\mathrm{sep}(u, v)$ identities over all $n$ vertices for every guard pair, start pair, and transition pair, verifies the exact $n$-vertex disjointness partition of all $k + 2$ regions, and verifies zero invariant leakage for all reset and transition pairs.
5. **Explicit superlinear witnesses:** $G_{25,25}$ ($n = 547, \zeta = 59, \mathrm{capt}_\zeta = 626 > n$), $G_{40,40}$ ($n = 847, \zeta = 89, \mathrm{capt}_\zeta = 1601 \approx 1.890n$), and $G_{45,45}$ ($n = 947, \zeta = 99, \mathrm{capt}_\zeta = 2026 > 2n$).

---

## 7. Remarks and Scope Disclosures

- **What is established:** LCTC ($\mathrm{capt}_\zeta(G) = O(n)$ for all connected graphs $G$ of order $n$) is unconditionally refuted, even when restricted to connected graphs of diameter $2$, with an explicit $\Omega(n^2)$ lower bound (with $\zeta(G_{m,m}) = \Theta(n)$).
- **What is not established:** Whether LCTC fails already for **bounded** localization number (e.g. $\zeta(G) = 2$ or $\zeta(G) = O(1)$), and whether $\mathrm{capt}_\zeta(G)$ can grow faster than $\Theta(n^2)$ (note: informally, generalizing the two-register counter $(p, q)$ to $r$ registers may suggest higher-degree or superpolynomial lower bounds; this is not proved or claimed here).
- **Verification note:** Checked against `arXiv:2105.09806v1` (`CaptureTime0520.tex`); the published *Theoretical Computer Science* **911** (2022) pp. 80–91 VoR PDF is paywalled and was not separately inspected. All checks in [`verify.py`](verify.py) are deterministic exact computations; no external peer review or formal proof-assistant mechanization has been performed.
