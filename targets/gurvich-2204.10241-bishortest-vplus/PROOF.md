# Proof of the Bi-Shortest Path Conjecture

## Statement of Results

We prove the Bi-Shortest Path (Bi-SP) Conjecture of Gurvich (`arXiv:2111.07177`) and Gurvich–Naumova (`arXiv:2204.10241`, Section *"Shortest path games and bi-shortest path conjecture"*), together with its terminal Nash-solvability and multi-terminal formulations of Boros–Elbassioni–Gurvich–Vyalyi (`arXiv:2410.09257`, Conjectures `cnj-Bi-SP-game` and `cnj-Bi-SP`; *Dynamic Games and Applications*, 2026, `doi:10.1007/s13235-026-00699-x`).

**Definition (Finite positive two-person shortest path game).**
A *finite positive two-person shortest path (SP) game* $\Gamma = (G, s, r_1, r_2)$ consists of:
- a finite directed multigraph $G = (V, E)$ (allowing self-loops and parallel arcs; each arc $e \in E$ has a tail $\mathrm{tail}(e) \in V$ and a head $\mathrm{head}(e) \in V$),
- a partition $V = V_1 \sqcup V_2 \sqcup V_T$ into three pairwise disjoint (possibly empty) sets, where $V_1$ and $V_2$ are the positions controlled by Players $1$ and $2$ and $V_T$ is the set of terminal positions,
- an initial position $s \in V$, and
- two strictly positive local cost functions $r_1, r_2 : E \to \mathbb{R}_{>0}$,

such that:
- **(I1)** for every $x \in V_1 \cup V_2$, the set of outgoing arcs $E^+(x) := \{e \in E : \mathrm{tail}(e) = x\}$ is nonempty, whereas $E^+(x) = \emptyset$ for every $x \in V_T$;
- **(I2)** $G$ contains a directed $(s, V_T)$-path (a directed path starting at $s$ and ending at some vertex in $V_T$).

A *(pure) stationary strategy* of Player $i \in \{1, 2\}$ is a map $\sigma_i : V_i \to E$ with $\sigma_i(x) \in E^+(x)$ for all $x \in V_i$; let $\mathcal{S}_i$ be the set of all such strategies. For $\sigma_i \in \mathcal{S}_i$, let $G(\sigma_i)$ be the sub-multigraph obtained from $G$ by retaining only the arc $\sigma_i(x)$ from $E^+(x)$ for every $x \in V_i$, while keeping all arcs leaving $V_{3-i}$. A profile $(\sigma_1, \sigma_2) \in \mathcal{S}_1 \times \mathcal{S}_2$ determines a unique walk $p(\sigma_1, \sigma_2)$ starting at $s$ that repeatedly follows $\sigma_i(x)$ from each $x \in V_i$: either a simple directed $(s, V_T)$-path (*terminal play*), or an infinite $s$-lasso revisiting a vertex and cycling forever (*cyclic play*). For a finite directed path $p = (x_0, e_1, x_1, \dots, e_k, x_k)$ ($k \ge 0$, $\mathrm{tail}(e_j) = x_{j-1}$, $\mathrm{head}(e_j) = x_j$), write $V(p) := \{x_0, \dots, x_k\}$, $E(p) := \{e_1, \dots, e_k\}$, $R_i(p) := \sum_{j=1}^k r_i(e_j)$ (with $R_i(p) := 0$ for $k = 0$), and $p[x_a, x_b] := (x_a, e_{a+1}, \dots, e_b, x_b)$ for $0 \le a \le b \le k$. Every cyclic play has effective cost $+\infty$ for both players. A profile $(\sigma_1, \sigma_2)$ is a *terminal Nash equilibrium (NE)* from $s$ if $p(\sigma_1, \sigma_2)$ is terminal and, for each $i \in \{1, 2\}$ and every $\tilde\sigma_i \in \mathcal{S}_i$, the effective cost of Player $i$ in $(\tilde\sigma_i, \sigma_{3-i})$ is at least $R_i(p(\sigma_1, \sigma_2))$.

**Theorem 1 (Terminal Nash-solvability in strongly polynomial time).**
*Every finite positive two-person SP game $\Gamma = (G, s, r_1, r_2)$ satisfying (I1)–(I2) admits a terminal Nash equilibrium $(\sigma_1, \sigma_2) \in \mathcal{S}_1 \times \mathcal{S}_2$ from $s$. Moreover:*
1. *$(\sigma_1, \sigma_2)$ remains a Nash equilibrium even against arbitrary history-dependent deviations and under the strong condition $(\mathrm{C}')$ in which distinct strongly connected components (cyclic plays) are assigned distinct outcomes, each strictly worse than every terminal play for both players.*
2. *If $s \notin V_T$, such a terminal Nash equilibrium can be computed in $O(|V||E|\log|V|)$ arithmetic operations (and in strongly polynomial time for rational inputs, as all intermediate arc weights remain bounded by $1 + \sum_{e \in E} r_i(e)$).*

For $\sigma_i \in \mathcal{S}_i$, let $P_{3-i}(\sigma_i)$ denote the set of all directed $(s, V_T)$-paths in $G(\sigma_i)$ minimizing $R_{3-i}$ (or $\{\infty\}$ if $G(\sigma_i)$ has no $(s, V_T)$-path), and set $P_{3-i} := \bigcup_{\sigma_i \in \mathcal{S}_i} P_{3-i}(\sigma_i)$.

**Corollary 1 (Bi-Shortest Path Conjecture).**
*Under the hypotheses of Theorem 1, $(P_1 \cap P_2) \setminus \{\infty\} \neq \emptyset$. In particular, for every finite digraph $G = (V, E)$ with distinct $s, t \in V$, partition $V \setminus \{t\} = V_A \sqcup V_B$ ($V_A, V_B \neq \emptyset$), positive real edge lengths $(u^A(e), u^B(e)) \in \mathbb{R}_{>0}^2$, and assumptions (j)–(jjj) of Gurvich–Naumova (`arXiv:2204.10241`), there exist mappings $x$ on $V_A$ and $y$ on $V_B$ and a simple directed $(s, t)$-path $p$ that is simultaneously a shortest $(s, t)$-path under $u^B$ in $G(x)$ and a shortest $(s, t)$-path under $u^A$ in $G(y)$ (and the unique such path in each whenever all simple $(s, t)$-paths have pairwise distinct $u^A$-lengths and pairwise distinct $u^B$-lengths). By the equivalence of `arXiv:2204.10241`, the strong $(\mathrm{C}')$ version of the Bi-SP conjecture also holds, and every finite two-person SP game form is Nash-solvable under positive local costs.*

The proof is completely self-contained and proceeds by induction on $|V|$ after reducing to a single terminal $V_T = \{t\}$. The single-step crux (Lemma 3) is that whenever both players can cut $t$ from $s$ and Player $1$'s safe region $U_1$ satisfies $U_1 \setminus \{t\} \neq \emptyset$, contracting $U_1$ into a new sink $t'$ while assigning **constant** Player-$1$ cost $1$ to every arc entering $t'$ allows any off-path Player-$2$ threat arc entering $t'$ in the contracted game to be redirected safely back inside $B_1 = V \setminus U_1$, turning the single exit arc of the inductive equilibrium path into a unique bottleneck from $B_1$ to $U_1$.

---

## 1. Self-Contained Preliminaries

Throughout Sections 1–2, assume $V_T = \{t\}$ is a singleton, $s \in V \setminus \{t\}$, and (I1)–(I2) hold. Note that for any $i \in \{1, 2\}$, any $\sigma_{3-i} \in \mathcal{S}_{3-i}$, and any simple directed $(s, t)$-path $\tilde p$ in $G(\sigma_{3-i})$, there exists $\tilde\sigma_i \in \mathcal{S}_i$ with $p(\tilde\sigma_i, \sigma_{3-i}) = \tilde p$: define $\tilde\sigma_i(x)$ to be the unique arc of $E(\tilde p)$ leaving $x$ for each $x \in V_i \cap V(\tilde p)$, and choose $\tilde\sigma_i(x) \in E^+(x)$ arbitrarily for $x \in V_i \setminus V(\tilde p)$. Conversely, for every $\tilde\sigma_i \in \mathcal{S}_i$, if $p(\tilde\sigma_i, \sigma_{3-i})$ is terminal then it is a simple directed $(s, t)$-path in $G(\sigma_{3-i})$. Hence $(\sigma_1, \sigma_2)$ with terminal play $p$ is a terminal NE from $s$ if and only if, for each $i \in \{1, 2\}$, every simple directed $(s, t)$-path $\tilde p$ in $G(\sigma_{3-i})$ satisfies $R_i(\tilde p) \ge R_i(p)$.

**Lemma 1 (Minimax potential via Modified Dijkstra).**
*Fix $i \in \{1, 2\}$ and set $j := 3 - i$. There exist a partition $V = U_i \sqcup B_i$ with $t \in U_i$, a function $\phi_i : V \to \mathbb{R}_{\ge 0} \cup \{+\infty\}$ with $\phi_i(t) = 0$, and an arc $h_i(x) \in E^+(x)$ for every $x \in U_i \setminus \{t\}$, computable in $O(|E|\log|V|)$ operations, such that:*
1. *$U_i = \{x \in V : \phi_i(x) < +\infty\}$ and $B_i = \{x \in V : \phi_i(x) = +\infty\}$.*
2. *For every $x \in V_i \cap U_i$, $\phi_i(x) = \min_{e \in E^+(x)} \bigl(r_i(e) + \phi_i(\mathrm{head}(e))\bigr) = r_i(h_i(x)) + \phi_i(\mathrm{head}(h_i(x)))$, and in particular $\mathrm{head}(h_i(x)) \in U_i$.*
3. *For every $x \in V_j \cap U_i$, every arc $e \in E^+(x)$ satisfies $\mathrm{head}(e) \in U_i$, and $\phi_i(x) = \max_{e \in E^+(x)} \bigl(r_i(e) + \phi_i(\mathrm{head}(e))\bigr) = r_i(h_i(x)) + \phi_i(\mathrm{head}(h_i(x)))$.*
4. *For every $x \in V_i \cap B_i$ and every $e \in E^+(x)$, $\mathrm{head}(e) \in B_i$. For every $x \in V_j \cap B_i$, there exists at least one arc $e \in E^+(x)$ with $\mathrm{head}(e) \in B_i$.*
5. *Writing $H_i := \{h_i(x) : x \in V_i \cap U_i\}$ and $E_j(U_i) := \bigcup_{x \in V_j \cap U_i} E^+(x)$, the sub-multigraph $D_i := (U_i, H_i \cup E_j(U_i))$ is acyclic and every vertex $u \in U_i$ has a finite shortest $r_j$-distance $d_j(u) \ge 0$ to $t$ in $D_i$ (with $d_j(t) = 0$), attained by a simple directed $(u, t)$-path $q_u$ in $D_i$.*

*Proof.* Set $S_0 := \{t\}$, $x_0 := t$, and $\phi_i(t) := 0$. For $m = 1, 2, \dots$, given $S_{m-1} = \{x_0, \dots, x_{m-1}\}$, define for each $x \in V \setminus S_{m-1}$:
- if $x \in V_i$: $c_m(x) := \min\bigl(\{+\infty\} \cup \{r_i(e) + \phi_i(\mathrm{head}(e)) : e \in E^+(x),\; \mathrm{head}(e) \in S_{m-1}\}\bigr)$;
- if $x \in V_j$: $c_m(x) := \max\{r_i(e) + \phi_i(\mathrm{head}(e)) : e \in E^+(x)\}$ if $\mathrm{head}(e) \in S_{m-1}$ for all $e \in E^+(x)$ (note $E^+(x) \neq \emptyset$ by (I1)), and $c_m(x) := +\infty$ otherwise.

If $\min_{x \in V \setminus S_{m-1}} c_m(x) = +\infty$ (or $S_{m-1} = V$), terminate and set $M := m - 1$, $U_i := S_M$, $B_i := V \setminus S_M$, and $\phi_i(x) := +\infty$ for all $x \in B_i$. Otherwise select $x_m \in \arg\min_{x \in V \setminus S_{m-1}} c_m(x)$, set $\phi_i(x_m) := c_m(x_m)$, record an arc $h_i(x_m) \in E^+(x_m)$ with $\mathrm{head}(h_i(x_m)) \in S_{m-1}$ and $r_i(h_i(x_m)) + \phi_i(\mathrm{head}(h_i(x_m))) = c_m(x_m)$, and put $S_m := S_{m-1} \cup \{x_m\}$. Clearly the process terminates after $M \le |V| - 1$ steps and satisfies (1).

We prove $\phi_i(x_0) \le \phi_i(x_1) \le \dots \le \phi_i(x_M)$ by induction on $m$. For $m = 1$, $\phi_i(x_1) = r_i(h_i(x_1)) + 0 > 0 = \phi_i(x_0)$ since $r_i > 0$. For $m \ge 2$, suppose first $x_m \in V_i$. If $\mathrm{head}(h_i(x_m)) = x_{m-1}$, then $\phi_i(x_m) = r_i(h_i(x_m)) + \phi_i(x_{m-1}) > \phi_i(x_{m-1})$; otherwise $\mathrm{head}(h_i(x_m)) \in S_{m-2}$, so $c_{m-1}(x_m) \le c_m(x_m) = \phi_i(x_m)$, and minimality of $x_{m-1}$ yields $\phi_i(x_{m-1}) = c_{m-1}(x_{m-1}) \le c_{m-1}(x_m) \le \phi_i(x_m)$. Suppose next $x_m \in V_j$. If some $e \in E^+(x_m)$ has $\mathrm{head}(e) = x_{m-1}$, then $\phi_i(x_m) = c_m(x_m) \ge r_i(e) + \phi_i(x_{m-1}) > \phi_i(x_{m-1})$; otherwise every $e \in E^+(x_m)$ already has $\mathrm{head}(e) \in S_{m-2}$, so $\phi_i(x_m) = c_m(x_m) = c_{m-1}(x_m) \ge c_{m-1}(x_{m-1}) = \phi_i(x_{m-1})$.

Property (2) follows: for $x_m \in V_i \cap U_i$ and any $e \in E^+(x_m)$ with $y := \mathrm{head}(e)$, if $y \in S_{m-1}$ then $r_i(e) + \phi_i(y) \ge c_m(x_m) = \phi_i(x_m)$; if $y = x_\ell$ with $\ell \ge m$ then $r_i(e) + \phi_i(x_\ell) > \phi_i(x_\ell) \ge \phi_i(x_m)$; if $y \in B_i$ then $r_i(e) + \phi_i(y) = +\infty > \phi_i(x_m)$; and $e = h_i(x_m)$ achieves equality, forcing $\mathrm{head}(h_i(x_m)) \in S_{m-1} \subseteq U_i$. Property (3) holds directly by the definition of $c_m(x_m)$ and $h_i(x_m)$ for $x_m \in V_j \cap U_i$. Property (4) holds because $c_{M+1}(x) = +\infty$ for every $x \in B_i$ at termination.

For (5), every arc $e \in H_i \cup E_j(U_i)$ leaves some $x_m$ ($m \ge 1$) and enters $S_{m-1}$, strictly decreasing the index $m$ (so $D_i$ is a DAG); moreover every $u \in U_i \setminus \{t\}$ has positive out-degree in $D_i$ (via $h_i(u)$ if $u \in V_i$, and via $E^+(u) \neq \emptyset$ if $u \in V_j$). Thus every $u \in U_i$ reaches $t$ in $D_i$, and $0 \le d_j(u) < +\infty$ is attained by a simple path $q_u$ in $D_i$ (computed in $O(|V| + |E|)$ time by dynamic programming in increasing order of $m$).

For the running time, maintaining a reverse adjacency list, a counter of remaining unsettled outgoing arcs for each $x \in V_j$, and a vertex-indexed decrease-key binary min-heap of size at most $|V|$ keyed by $c_m(x)$ inspects each arc at most once upon settling its head, performing at most $|V| + |E|$ heap insertions/decrease-key operations and at most $|V|$ extractions, hence $O((|V| + |E|)\log|V|) = O(|E|\log|V|)$ operations (since $|V| \ge 2$ and $|E| \ge |V| - 1$ by (I1)). $\square$

**Lemma 2 (Potential inequality inside $U_i$ and base case $s \in U_1 \cup U_2$).**
*Retain the notation of Lemma 1 for $i \in \{1, 2\}$ and $j = 3 - i$.*
1. *Let $u^* \in U_i$, let $q_{u^*}$ be a simple directed $(u^*, t)$-path in $D_i$, and let $\sigma_j \in \mathcal{S}_j$ satisfy $\sigma_j(x) \in E(q_{u^*})$ for every $x \in V_j \cap V(q_{u^*})$ and $\sigma_j(x) = h_i(x)$ for every $x \in V_j \cap (U_i \setminus V(q_{u^*}))$. Then every simple directed $(u^*, t)$-path $\tilde q$ in $G(\sigma_j)$ with $V(\tilde q) \subseteq U_i$ satisfies $R_i(\tilde q) \ge R_i(q_{u^*})$.*
2. *If $s \in U_1 \cup U_2$, then $\Gamma$ admits a terminal NE $(\sigma_1, \sigma_2)$ from $s$ computable in $O(|E|\log|V|)$ operations.*

*Proof.*
(1) For every arc $e \in E$ with $\mathrm{tail}(e), \mathrm{head}(e) \in U_i$, define the reduced cost
$$\bar r_i(e) := r_i(e) + \phi_i(\mathrm{head}(e)) - \phi_i(\mathrm{tail}(e)) \in \mathbb{R}.$$
By Lemma 1(2)–(3), $\bar r_i(e) \ge 0$ if $\mathrm{tail}(e) \in V_i$ (with equality for $e \in H_i$), and $\bar r_i(e) \le 0$ if $\mathrm{tail}(e) \in V_j$ (with equality for $e = h_i(\mathrm{tail}(e))$). Because both $\tilde q$ and $q_{u^*}$ are simple directed paths from $u^*$ to $t$ inside $U_i$, telescoping cancels $\phi_i(u^*) - \phi_i(t)$ and yields
$$R_i(\tilde q) - R_i(q_{u^*}) = \sum_{e \in E(\tilde q)} \bar r_i(e) - \sum_{e \in E(q_{u^*})} \bar r_i(e) = \sum_{e \in E(\tilde q) \setminus E(q_{u^*})} \bar r_i(e) - \sum_{e \in E(q_{u^*}) \setminus E(\tilde q)} \bar r_i(e).$$
Let $e \in E(\tilde q) \setminus E(q_{u^*})$ with $x := \mathrm{tail}(e) \in U_i \setminus \{t\}$. If $x \in V_i$, then $\bar r_i(e) \ge 0$. If $x \in V_j$, then $e = \sigma_j(x)$ (as $\tilde q$ lies in $G(\sigma_j)$); since $e \notin E(q_{u^*})$ whereas $\sigma_j(y) \in E(q_{u^*})$ for all $y \in V_j \cap V(q_{u^*})$, we have $x \in V_j \cap (U_i \setminus V(q_{u^*}))$, so $e = h_i(x)$ and $\bar r_i(e) = 0$. On the other hand, every $e \in E(q_{u^*}) \setminus E(\tilde q)$ lies in $H_i \cup E_j(U_i)$, so $\bar r_i(e) \le 0$. Thus $R_i(\tilde q) - R_i(q_{u^*}) \ge 0$.

(2) Choose $i \in \{1, 2\}$ with $s \in U_i$, set $j := 3 - i$, and apply Lemma 1 to obtain $U_i, B_i, \phi_i, h_i, D_i, d_j$ and a shortest $r_j$-path $q_s$ from $s$ to $t$ in $D_i$. Define:
- $\sigma_i(x) := h_i(x)$ for $x \in V_i \cap U_i$, and an arbitrary $e \in E^+(x)$ for $x \in V_i \cap B_i$;
- $\sigma_j(x) :=$ the unique arc of $E(q_s)$ leaving $x$ for $x \in V_j \cap V(q_s)$; $\sigma_j(x) := h_i(x)$ for $x \in V_j \cap (U_i \setminus V(q_s))$; and an arc $e \in E^+(x)$ with $\mathrm{head}(e) \in B_i$ (existing by Lemma 1(4)) for $x \in V_j \cap B_i$.

Since $q_s$ lies in $D_i = (U_i, H_i \cup E_j(U_i))$, every arc of $q_s$ leaving $V_i$ equals $h_i(x) = \sigma_i(x)$, so $p(\sigma_1, \sigma_2) = q_s$. For any simple $(s, t)$-path $\tilde p$ in $G(\sigma_i)$, since $s \in U_i$ and no arc of $H_i \cup E_j(U_i)$ leaves $U_i$ (Lemma 1(2)–(3)), $\tilde p$ stays in $D_i$, giving $R_j(\tilde p) \ge d_j(s) = R_j(q_s)$. For any simple $(s, t)$-path $\tilde p$ in $G(\sigma_j)$, by Lemma 1(4) and the definition of $\sigma_j$ on $V_j \cap B_i$, no arc of $G(\sigma_j)$ has tail in $B_i$ and head in $U_i$; since $s, t \in U_i$, $\tilde p$ can never enter $B_i$, so $V(\tilde p) \subseteq U_i$ and part (1) gives $R_i(\tilde p) \ge R_i(q_s)$. Thus $(\sigma_1, \sigma_2)$ is a terminal NE from $s$. $\square$

---

## 2. The Constant-Weight Contraction Lemma and Proof of Theorem 1

**Lemma 3 (Safe-region contraction).**
*Suppose $V_T = \{t\}$, $s \in V \setminus \{t\}$, and (I1)–(I2) hold. Fix $i \in \{1, 2\}$, set $j := 3 - i$, and let $U_i, B_i, \phi_i, h_i, D_i, d_j$ be given by Lemma 1. Assume that $s \in B_i$ and $U_i \setminus \{t\} \neq \emptyset$. Define a new finite directed multigraph $G' = (V', E')$ with $V' := B_i \sqcup \{t'\}$ ($t' \notin B_i$), partitioned into $V'_1 := V_1 \cap B_i$, $V'_2 := V_2 \cap B_i$, and $V'_T := \{t'\}$, as follows:*
- *For every arc $e \in E$ with $\mathrm{tail}(e), \mathrm{head}(e) \in B_i$, include $e$ in $E'$ with the same endpoints and weights $r'_1(e) := r_1(e)$, $r'_2(e) := r_2(e)$.*
- *For every arc $e \in E$ with $v := \mathrm{tail}(e) \in V_j \cap B_i$ and $u := \mathrm{head}(e) \in U_i$, include a corresponding arc $\pi(e) \in E'$ with $\mathrm{tail}(\pi(e)) := v$, $\mathrm{head}(\pi(e)) := t'$, and weights*
  $$r'_i(\pi(e)) := 1, \qquad r'_j(\pi(e)) := r_j(e) + d_j(u).$$
*(Extend $\pi$ to be the identity on arcs inside $B_i$, so $\pi$ is a bijection from $\{e \in E : \mathrm{tail}(e) \in B_i\}$ onto $E'$ by Lemma 1(4).)*

*Then $\Gamma' = (G', s, r'_1, r'_2)$ is a finite positive two-person SP game satisfying (I1)–(I2) with $|V'| < |V|$ and $|E'| \le |E|$. Moreover, from any terminal NE $(\sigma'_1, \sigma'_2)$ of $\Gamma'$ from $s$, one can construct in $O(|V| + |E|)$ time a terminal NE $(\sigma_1, \sigma_2)$ of $\Gamma$ from $s$.*

*Proof.*
**Validity and size of $\Gamma'$.** Since $t \in U_i$ and $U_i \setminus \{t\} \neq \emptyset$, we have $|U_i| \ge 2$, hence $|V'| = |B_i| + 1 = |V| - |U_i| + 1 \le |V| - 1$. By Lemma 1(4), no arc of $E$ has tail in $V_i \cap B_i$ and head in $U_i$, so $\pi$ maps $\{e \in E : \mathrm{tail}(e) \in B_i\}$ bijectively onto $E'$, giving $|E'| \le |E|$ and establishing (I1) for $\Gamma'$ (with no arcs leaving $t'$). By Lemma 1(5), $0 \le d_j(u) < +\infty$ for all $u \in U_i$, so $r'_j(\pi(e)) = r_j(e) + d_j(u) > 0$, while $r'_i(\pi(e)) = 1 > 0$; thus $r'_1, r'_2 > 0$. For (I2), take a directed $(s, t)$-path $P$ in $G$. Since $s \in B_i$ and $t \in U_i$, let $e$ be the first arc of $P$ with $\mathrm{head}(e) \in U_i$. Then all vertices of $P[s, \mathrm{tail}(e)]$ lie in $B_i$, and $\mathrm{tail}(e) \in V_j \cap B_i$ by Lemma 1(4), so appending $\pi(e)$ to $P[s, \mathrm{tail}(e)]$ yields a directed $(s, t')$-path in $G'$.

**Step 1: Redirecting off-path Player-$j$ arcs entering $t'$.**
Let $(\sigma'_1, \sigma'_2)$ be a terminal NE of $\Gamma'$ from $s$ with play
$$p' = (x_0, e'_1, x_1, \dots, x_{k-1}, e'_k, t'),$$
where $k \ge 1$, $x_0 = s$, and $x_0, \dots, x_{k-1} \in B_i$ are pairwise distinct. Set $p_B := (x_0, e'_1, \dots, x_{k-1})$ and $v^* := x_{k-1}$. Since every arc in $E'$ entering $t'$ has tail in $V_j \cap B_i$, we have $v^* \in V_j \cap B_i$ and $\sigma'_j(v^*) = e'_k$. Let $e^* := \pi^{-1}(e'_k) \in E^+(v^*)$, and set $u^* := \mathrm{head}(e^*) \in U_i$.

Define the set of off-path Player-$j$ vertices whose strategy in $\Gamma'$ enters $t'$:
$$S := \bigl\{v \in V_j \cap (B_i \setminus V(p_B)) : \mathrm{head}(\sigma'_j(v)) = t'\bigr\}.$$
By Lemma 1(4), for every $v \in S$ we may select an arc $a_v \in E^+(v)$ with $\mathrm{head}(a_v) \in B_i$ (so $a_v \in E'$ with $r'_i(a_v) = r_i(a_v) > 0$). Define a modified strategy $\hat\sigma'_j \in \mathcal{S}_j(\Gamma')$ by
$$\hat\sigma'_j(v) := \begin{cases} a_v & \text{if } v \in S, \\ \sigma'_j(v) & \text{if } v \in (V_j \cap B_i) \setminus S. \end{cases}$$
We claim that $(\sigma'_i, \hat\sigma'_j)$ is still a terminal NE of $\Gamma'$ from $s$ with the same play $p'$ (writing $(\sigma'_i, \hat\sigma'_j)$ for the profile assigning $\sigma'_i$ to Player $i$ and $\hat\sigma'_j$ to Player $j$). Because $S \cap V(p_B) = \emptyset$, the play remains $p'$. Because $\sigma'_i$ is unchanged, Player $j$ has no profitable deviation. Now let $\tilde p'$ be any simple directed $(s, t')$-path in $G'(\hat\sigma'_j)$.
- If $V(\tilde p') \cap S = \emptyset$, then $\tilde p'$ is also a path in $G'(\sigma'_j)$, so $R'_i(\tilde p') \ge R'_i(p')$.
- If $V(\tilde p') \cap S \neq \emptyset$, let $v$ be the first vertex of $S$ encountered along $\tilde p'$. Then $\tilde p'[s, v]$ lies in $G'(\sigma'_j)$ and avoids $t'$, so appending $\sigma'_j(v)$ produces a simple directed $(s, t')$-path in $G'(\sigma'_j)$. Since $(\sigma'_1, \sigma'_2)$ is a NE of $\Gamma'$ and $r'_i(\sigma'_j(v)) = 1$,
  $$R'_i(\tilde p'[s, v]) + 1 = R'_i\bigl(\tilde p'[s, v] \cdot \sigma'_j(v)\bigr) \ge R'_i(p').$$
  Meanwhile, the suffix $\tilde p'[v, t']$ begins with the arc $\hat\sigma'_j(v) = a_v$ (whose head lies in $B_i$) and ends with some arc $b \in E'$ with $\mathrm{head}(b) = t'$. Because $\mathrm{head}(a_v) \neq t'$, we have $b \neq a_v$, and all arcs of $\tilde p'[v, t']$ have positive $r'_i$-cost while $r'_i(b) = 1$ (since *every* arc of $E'$ entering $t'$ has $r'_i$-cost $1$). Therefore
  $$R'_i(\tilde p'[v, t']) \ge r'_i(a_v) + r'_i(b) = r_i(a_v) + 1 > 1.$$
  Adding the two inequalities gives $R'_i(\tilde p') = R'_i(\tilde p'[s, v]) + R'_i(\tilde p'[v, t']) > R'_i(p')$.

Thus $(\sigma'_i, \hat\sigma'_j)$ is a terminal NE of $\Gamma'$ from $s$ with play $p'$.

**Step 2: Lifting $(\sigma'_i, \hat\sigma'_j)$ to $\Gamma$.**
Let $q_{u^*}$ be a shortest $r_j$-path from $u^*$ to $t$ in $D_i$ (so $R_j(q_{u^*}) = d_j(u^*)$; if $u^* = t$, $q_{u^*} = (t)$ has $0$ arcs and $R_j(q_{u^*}) = 0$). Consider the concatenated walk
$$p := p_B \cdot e^* \cdot q_{u^*}.$$
Since $p_B$ is simple in $B_i$, $q_{u^*}$ is simple in $U_i$, and $B_i \cap U_i = \emptyset$, $p$ is a simple directed $(s, t)$-path in $G$, with $R_j(p) = R_j(p_B) + r_j(e^*) + d_j(u^*) = R'_j(p')$. Define $(\sigma_1, \sigma_2) \in \mathcal{S}_1 \times \mathcal{S}_2$ in $\Gamma$ by:
- for $x \in V_i$: $\sigma_i(x) := \sigma'_i(x)$ if $x \in V_i \cap B_i$, and $\sigma_i(x) := h_i(x)$ if $x \in V_i \cap U_i$;
- for $x \in V_j$:
  $$\sigma_j(x) := \begin{cases} \pi^{-1}(\hat\sigma'_j(x)) & \text{if } x \in V_j \cap B_i, \\ \text{the unique arc of } E(q_{u^*}) \text{ leaving } x & \text{if } x \in V_j \cap V(q_{u^*}), \\ h_i(x) & \text{if } x \in V_j \cap (U_i \setminus V(q_{u^*})). \end{cases}$$

Observe that $\sigma_1, \sigma_2$ are well-defined: for $x \in V_j \cap B_i$, $\pi^{-1}(\hat\sigma'_j(x)) \in E^+(x)$ (in particular $\sigma_j(v^*) = \pi^{-1}(e'_k) = e^*$); for $x \in V_j \cap V(q_{u^*})$, $x \neq t$ so $q_{u^*}$ has a unique arc leaving $x$; and for $x \in U_i \setminus \{t\}$, $h_i(x) \in E^+(x)$. By construction, $p(\sigma_1, \sigma_2) = p$ (following $p_B$ via $(\sigma'_i, \hat\sigma'_j)$, crossing $e^* = \sigma_j(v^*)$ to $u^*$, and following $q_{u^*}$ via $h_i$ on $V_i \cap V(q_{u^*})$ and $\sigma_j$ on $V_j \cap V(q_{u^*})$).

*No profitable deviation for Player $j$.* Let $\tilde p$ be any simple directed $(s, t)$-path in $G(\sigma_i)$. Since $s \in B_i$ and $t \in U_i$, let $e$ be the first arc of $\tilde p$ with $u := \mathrm{head}(e) \in U_i$, and set $v := \mathrm{tail}(e) \in B_i$. By Lemma 1(4), $v \in V_j \cap B_i$, so $\pi(e) \in E'$ enters $t'$ with $r'_j(\pi(e)) = r_j(e) + d_j(u)$. Thus $\tilde p' := \tilde p[s, v] \cdot \pi(e)$ is a simple directed $(s, t')$-path in $G'(\sigma'_i)$. Furthermore, once $\tilde p$ reaches $u \in U_i$, it can never leave $U_i$ (as $\sigma_i(x) = h_i(x)$ lands in $U_i$ for all $x \in V_i \cap U_i$ by Lemma 1(2), and every arc of $E^+(x)$ lands in $U_i$ for all $x \in V_j \cap U_i$ by Lemma 1(3)), so $\tilde p[u, t]$ is a directed $(u, t)$-path in $D_i$. By definition of $d_j$, $R_j(\tilde p[u, t]) \ge d_j(u)$. Consequently,
$$R_j(\tilde p) = R_j(\tilde p[s, v]) + r_j(e) + R_j(\tilde p[u, t]) \ge R'_j(\tilde p[s, v]) + r_j(e) + d_j(u) = R'_j(\tilde p') \ge R'_j(p') = R_j(p).$$

*No profitable deviation for Player $i$.* First inspect all arcs $e$ of $G(\sigma_j)$ with $\mathrm{tail}(e) \in B_i$ and $\mathrm{head}(e) \in U_i$:
- if $\mathrm{tail}(e) \in V_i \cap B_i$, no such arc exists by Lemma 1(4);
- if $\mathrm{tail}(e) = v \in V_j \cap (B_i \setminus V(p_B))$, then $\mathrm{head}(\hat\sigma'_j(v)) \in B_i$ by construction of $\hat\sigma'_j$, so $\mathrm{head}(\sigma_j(v)) \in B_i$;
- if $\mathrm{tail}(e) = x_r \in V_j \cap (V(p_B) \setminus \{v^*\})$ ($0 \le r \le k - 2$), then $\sigma_j(x_r) = \pi^{-1}(e'_{r+1}) = e'_{r+1}$ has head $x_{r+1} \in B_i$;
- if $\mathrm{tail}(e) = v^*$, then $\sigma_j(v^*) = e^*$, which has head $u^* \in U_i$.

Therefore **$e^*$ is the unique arc of $G(\sigma_j)$ with tail in $B_i$ and head in $U_i$**. Now let $\tilde p$ be any simple directed $(s, t)$-path in $G(\sigma_j)$. Since $s \in B_i$ and $t \in U_i$, $\tilde p$ must traverse $e^*$ at least once; since $\tilde p$ is simple, $\tilde p$ traverses $e^*$ exactly once, decomposing as
$$\tilde p = \tilde p[s, v^*] \cdot e^* \cdot \tilde p[u^*, t].$$
Because $e^*$ is the unique arc from $B_i$ to $U_i$ in $G(\sigma_j)$, the prefix $\tilde p[s, v^*]$ cannot leave $B_i$ (so $V(\tilde p[s, v^*]) \subseteq B_i$), and the suffix $\tilde p[u^*, t]$ cannot enter $B_i$ (otherwise, to reach $t \in U_i$, it would have to traverse $e^*$ a second time; hence $V(\tilde p[u^*, t]) \subseteq U_i$).

On $B_i$, $\tilde p[s, v^*] \cdot e'_k$ is a simple directed $(s, t')$-path in $G'(\hat\sigma'_j)$. Since $(\sigma'_i, \hat\sigma'_j)$ is a NE of $\Gamma'$ and $r'_i(e'_k) = 1$,
$$R_i(\tilde p[s, v^*]) + 1 = R'_i\bigl(\tilde p[s, v^*] \cdot e'_k\bigr) \ge R'_i(p') = R_i(p_B) + 1,$$
so $R_i(\tilde p[s, v^*]) \ge R_i(p_B)$. On $U_i$, Lemma 2(1) yields $R_i(\tilde p[u^*, t]) \ge R_i(q_{u^*})$. Combining these gives
$$R_i(\tilde p) = R_i(\tilde p[s, v^*]) + r_i(e^*) + R_i(\tilde p[u^*, t]) \ge R_i(p_B) + r_i(e^*) + R_i(q_{u^*}) = R_i(p).$$

Hence $(\sigma_1, \sigma_2)$ is a terminal NE of $\Gamma$ from $s$. Both building $\Gamma'$ and lifting $(\sigma'_1, \sigma'_2)$ clearly take $O(|V| + |E|)$ time. $\square$

---

*Proof of Theorem 1.*
First handle the case $s \in V_T$: the empty $0$-arc path $(s)$ is terminal of cost $0$ for both players, so any $(\sigma_1, \sigma_2) \in \mathcal{S}_1 \times \mathcal{S}_2$ (nonempty by (I1)) is a terminal NE (and no deviation can achieve cost $< 0$ since $r_1, r_2 > 0$).

Assume henceforth $s \notin V_T$. If $|V_T| \ge 2$ (note $V_T \neq \emptyset$ by (I2)), contract $V_T$ to a single new terminal $t$: replace $V$ by $\widetilde V := V_1 \sqcup V_2 \sqcup \{t\}$, and redirect each arc $e \in E$ with $\mathrm{head}(e) \in V_T$ to have head $t$ (preserving $\mathrm{tail}(e)$, $r_1(e)$, $r_2(e)$, and creating parallel arcs if needed; by (I1) no arc leaves $V_T$). This induces a cost-preserving bijection on arcs, on $\mathcal{S}_1 \times \mathcal{S}_2$, and between simple $(s, V_T)$-paths in $G$ (which visit $V_T$ only at their final vertex) and simple $(s, t)$-paths in the contracted multigraph $\widetilde G$, while preserving cyclic plays and (I1)–(I2). Thus we may assume $V_T = \{t\}$ and $s \in V \setminus \{t\}$ (so $|V| \ge 2$ and $|E| \ge |V| - 1 \ge 1$).

We prove existence of a terminal NE from $s$ by strong induction on $|V| \ge 2$. Apply Lemma 1 for both $i = 1$ and $i = 2$, obtaining $V = U_1 \sqcup B_1 = U_2 \sqcup B_2$ with $t \in U_1 \cap U_2$.
- **Case 1 ($s \in U_1 \cup U_2$):** Lemma 2(2) immediately produces a terminal NE $(\sigma_1, \sigma_2)$ from $s$. (Note that this always covers the base case $|V| = 2$: $V = \{s, t\}$, and by (I2) there is an arc from $s$ to $t$, so $s \in U_1$ if $s \in V_1$ and $s \in U_2$ if $s \in V_2$.)
- **Case 2 ($s \in B_1 \cap B_2$):** By (I2), $G$ contains a simple directed $(s, t)$-path. Since $s \neq t$, this path has a last arc $e$ with $\mathrm{head}(e) = t$ and $x := \mathrm{tail}(e) \in V_1 \cup V_2$. Choose $i \in \{1, 2\}$ such that $x \in V_i$. In Lemma 1 for this $i$, $c_1(x) \le r_i(e) + \phi_i(t) = r_i(e) < +\infty$, so $x \in U_i \setminus \{t\}$; in particular $U_i \setminus \{t\} \neq \emptyset$. Applying Lemma 3 for this $i$ yields a valid instance $\Gamma' = (G', s, r'_1, r'_2)$ with $|V'| \le |V| - 1$ and $|E'| \le |E|$. By the inductive hypothesis, $\Gamma'$ admits a terminal NE $(\sigma'_1, \sigma'_2)$ from $s$, and Lemma 3 lifts it to a terminal NE $(\sigma_1, \sigma_2)$ of $\Gamma$ from $s$.

*(1) History-dependent deviations and condition $(\mathrm{C}')$.* Let $(\sigma_1, \sigma_2)$ be the resulting terminal NE with play $p = p(\sigma_1, \sigma_2)$. Against stationary $\sigma_{3-i}$, any history-dependent strategy of Player $i$ generates either a cyclic play (strictly worse than $p$ under both $+\infty$ cost and $(\mathrm{C}')$) or a finite directed $(s, V_T)$-walk in $G(\sigma_{3-i})$. Deleting cycles from this walk yields a simple directed $(s, V_T)$-path $\tilde p$ in $G(\sigma_{3-i})$ of no greater $r_i$-cost (since $r_i > 0$), so its $r_i$-cost is at least $R_i(\tilde p) \ge R_i(p)$.

*(2) Complexity and weight bound.* Each recursive call performs two runs of Lemma 1, one DAG shortest-path computation, and (in Case 2) one $O(|V| + |E|)$ construction and lift, totaling $O(|E|\log|V|)$ arithmetic operations. Since $|V'| \le |V| - 1$ and $|E'| \le |E|$, the recursion depth is at most $|V| - 1$, giving $O(|V||E|\log|V|)$ arithmetic operations in total. Furthermore, let $G^{(d)} = (V^{(d)}, E^{(d)})$ denote the multigraph at recursion depth $d \ge 0$, with unique terminal $t^{(d)}$ and $V^{(0)} = \widetilde V$, and write $C^{(d)} := (V_1 \cup V_2) \setminus (V^{(d)} \setminus \{t^{(d)}\})$ for the set of non-terminal vertices already contracted before depth $d$. We prove by induction on $d$ that every arc $a \in E^{(d)}$ with $\mathrm{head}(a) \neq t^{(d)}$ is an original arc of $\widetilde G$ with its original weights, while every arc $e' \in E^{(d)}$ with $\mathrm{head}(e') = t^{(d)}$ satisfies
$$r_\ell^{(d)}(e') \le 1 + \sum_{\substack{a \in E \\ \mathrm{tail}(a) \in C^{(d)} \cup \{\mathrm{tail}(e')\}}} r_\ell(a) \qquad (\ell \in \{1, 2\}).$$
At $d = 0$, $C^{(0)} = \emptyset$ and every $e'$ entering $t$ satisfies $r_\ell^{(0)}(e') = r_\ell(e')$, so the bound holds. Passing from $G^{(d)}$ to $G^{(d+1)}$ via Lemma 3 for player $i \in \{1, 2\}$ (with $j = 3 - i$ and $C^{(d+1)} = C^{(d)} \sqcup (U_i \setminus \{t^{(d)}\})$), arcs inside $B_i$ retain their original weights, while any arc $\pi(e)$ entering $t^{(d+1)}$ satisfies $r_i^{(d+1)}(\pi(e)) = 1$ (trivially satisfying the bound) and $r_j^{(d+1)}(\pi(e)) = r_j^{(d)}(e) + R_j^{(d)}(q_u)$. Write the simple path $e \cdot q_u$ as $(y_0, a_1, y_1, \dots, a_k, y_k)$ ($k \ge 1$), where $y_0 = \mathrm{tail}(\pi(e)) \in B_i$, $y_1, \dots, y_{k-1}$ are pairwise distinct vertices in $U_i \setminus \{t^{(d)}\}$, and $y_k = t^{(d)}$. Then $a_1, \dots, a_{k-1}$ are original arcs of $\widetilde G$ with pairwise distinct tails $y_0, \dots, y_{k-2} \in \{y_0\} \cup (U_i \setminus \{t^{(d)}\}) \setminus \{y_{k-1}\}$, whereas $a_k$ enters $t^{(d)}$ with $\mathrm{tail}(a_k) = y_{k-1}$, so the inductive hypothesis gives
$$r_j^{(d)}(a_k) \le 1 + \sum_{\substack{a \in E \\ \mathrm{tail}(a) \in C^{(d)} \cup \{y_{k-1}\}}} r_j(a).$$
Because $\{y_0, \dots, y_{k-2}\}$ is disjoint from $C^{(d)} \cup \{y_{k-1}\}$ and $\{y_0, \dots, y_{k-1}\} \subseteq (U_i \setminus \{t^{(d)}\}) \cup \{y_0\}$, summing $r_j^{(d)}(a_1) + \dots + r_j^{(d)}(a_k)$ yields
$$r_j^{(d+1)}(\pi(e)) \le 1 + \sum_{\substack{a \in E \\ \mathrm{tail}(a) \in C^{(d+1)} \cup \{y_0\}}} r_j(a) \le 1 + \sum_{a \in E} r_j(a).$$
(Note also that $U_i(G') = \{t'\}$ by Lemma 1(4), so the contracted index $i$ strictly alternates between $1$ and $2$ along the recursion.) Moreover, every intermediate weight is either an original arc weight or $1$ plus a sum of at most $|V| - 1$ original arc weights along a simple path, so for rational inputs all intermediate numerators and denominators (over the product/lcm of the at most $|V| - 1$ participating denominators) have bit-length polynomial in the input size, and the algorithm runs in strongly polynomial time. $\square$

---

*Proof of Corollary 1.*
Let $(\sigma_1, \sigma_2)$ be the terminal NE from Theorem 1, with terminal play $p = p(\sigma_1, \sigma_2)$. Then $p$ is a simple directed $(s, V_T)$-path belonging to both $G(\sigma_1)$ and $G(\sigma_2)$. For each $i \in \{1, 2\}$ and every directed $(s, V_T)$-path $\tilde p$ in $G(\sigma_{3-i})$, eliminating cycles if any produces a simple $(s, V_T)$-path $\tilde p_0$ in $G(\sigma_{3-i})$ with $R_i(\tilde p) \ge R_i(\tilde p_0) \ge R_i(p)$ (since $r_i > 0$ and $(\sigma_1, \sigma_2)$ is a NE). Thus $p \in P_1(\sigma_2) \cap P_2(\sigma_1) \subseteq (P_1 \cap P_2) \setminus \{\infty\}$.

For the formulation of Gurvich–Naumova (`arXiv:2204.10241`), setting $V_1 := V_A$, $V_2 := V_B$, $V_T := \{t\}$, $r_1 := u^A$, and $r_2 := u^B$, assumptions (j) and (jj) immediately imply (I1) and (I2), yielding $x := \sigma_1$, $y := \sigma_2$, and $p \in P_1(y) \cap P_2(x)$. Whenever all simple $(s, t)$-paths have pairwise distinct $u^A$-lengths and pairwise distinct $u^B$-lengths (noting every shortest $(s, t)$-path is simple because $u^A, u^B > 0$), $P_1(y) = \{p\}$ and $P_2(x) = \{p\}$. The strong $(\mathrm{C}')$ version holds directly by Theorem 1(1). $\square$

---

## 3. References

1. V. Gurvich, *"On Nash-solvability of finite $n$-person shortest path games; bi-shortest path conjecture"*, `arXiv:2111.07177` (2021).
2. V. Gurvich and M. Naumova, *"On Nash-Solvability of Finite Two-Person Tight Vector Game Forms"*, `arXiv:2204.10241` (2022).
3. E. Boros, K. Elbassioni, V. Gurvich, and M. Vyalyi, *"Two-person Positive Shortest Path Games Have Nash Equilibria in Pure Stationary Strategies"*, `arXiv:2410.09257` (2024; v4 revised 2025); published in *Dynamic Games and Applications* **16**(4), 1097–1115 (2026), `doi:10.1007/s13235-026-00699-x`.
