# Proof: 1-Evader Acyclic Budgeted Interdiction is Strongly NP-Complete

## 1. Problem Statement (`PMC4201385`, §3)

Following Johnson, Gutfraind & Ahmadizadeh, *Evader Interdiction: Algorithms, Complexity and Collateral Damage*, *Ann. Oper. Res.* **222**(1):341–359 (2014; online Apr 19, 2013; `doi:10.1007/s10479-013-1372-x`, `PMCID:PMC4201385`), an instance of **1-Evader Acyclic Budgeted Interdiction** (`1-AcyBI`, decision version) consists of:
- a finite directed acyclic graph (DAG) $D = (V(D), E(D))$ with a designated killing target vertex $t \in V(D)$ of out-degree $0$ (no self-loops or parallel edges),
- a rational initial distribution $a : V(D) \to [0, 1] \cap \mathbb{Q}$ with $\sum_x a(x) = 1$,
- a rational transition matrix $M : E(D) \to (0, 1] \cap \mathbb{Q}$ with $\sum_{(x,y) \in E(D)} M(x, y) = 1$ for every non-target vertex $x \in V(D) \setminus \{t\}$ (with $M(x, y) = 0$ for $(x, y) \notin E(D)$),
- unit interdiction efficiencies ($d_{xy} = 1$ on all edges) and unit sensor costs ($c_x = 1$),
- an integer budget $B \ge 0$ and a rational threshold $\theta \in [0, 1] \cap \mathbb{Q}$.

In **node interdiction** (the default model of `PMC4201385`), placing sensors on a set $Q \subseteq V(D)$ sets $r_{xy} = 1$ for every outgoing edge $(x, y)$ with $x \in Q$ (so a sensor on $t$ captures nothing, while a sensor on any $x \in Q \setminus \{t\}$ captures the evader with probability $1$ upon reaching or starting at $x$). The capture probability is
$$J(Q) := 1 - \bigl(a [I - (M - M \odot r)]^{-1}\bigr)_t.$$
Equivalently, defining $p_Q(x)$ as the probability that an evader starting at $x$ is captured before reaching $t$:
$$p_Q(t) = 0, \qquad p_Q(x) = \begin{cases} 1 & \text{if } x \in Q \setminus \{t\}, \\ \sum_{(x,y) \in E(D)} M(x, y) \, p_Q(y) & \text{if } x \notin Q \cup \{t\}, \end{cases}$$
and $J(Q) = \sum_{x \in V(D)} a(x) \, p_Q(x)$. Since $D$ is a DAG, $I - (M - M \odot r)$ is strictly triangular up to topological permutation and hence invertible, and every trajectory reaches $t$ or a sensor in at most $|V(D)|$ steps (assuming every non-target vertex can reach $t$, as holds in all our constructions).

The question asks whether there exists $Q \subseteq V(D)$ with $|Q| \le B$ such that $J(Q) \ge \theta$.

*(In **edge interdiction**, one chooses $R \subseteq E(D)$ with $|R| \le B$, and $p_R(x) = \sum_{(x,y) \in E(D)} M(x, y)\bigl(\mathbf{1}[(x,y) \in R] + \mathbf{1}[(x,y) \notin R] \, p_R(y)\bigr)$, with $p_R(t) = 0$.)*

---

## 2. Main Result

**Theorem 1.** *`1-AcyBI` (node interdiction) is strongly NP-complete, even when restricted to simple DAGs $D$ where $a$ is uniform over $V(D) \setminus \{t\}$, $M(x, y) = 1/\deg^+_D(x)$ is uniform over all out-neighbors of every $x \in V(D) \setminus \{t\}$, $d_{xy} = 1$ on all edges, $c_x = 1$ on all vertices, and every non-target vertex reaches $t$.*

### Proof of Theorem 1

**Membership in NP.**
Given a candidate sensor set $Q \subseteq V(D)$ of size $|Q| \le B$, we compute $p_Q(x)$ for all $x \in V(D)$ in reverse topological order of $D$. For each non-target vertex $x$, let $\Delta_x \ge 1$ be the least common multiple of the denominators of $\{M(x, y) : (x, y) \in E(D)\}$, and let $\Delta_a \ge 1$ be the least common multiple of the denominators of $\{a(x) : x \in V(D)\}$. By induction in reverse topological order, $p_Q(x) \cdot \prod_{y \succeq x} \Delta_y$ is an integer in $[0, \prod_{y \succeq x} \Delta_y]$ (where $y \succeq x$ ranges over vertices reachable from $x$, excluding $t$). Thus the numerator and denominator of every $p_Q(x)$, and of $J(Q) = \sum_x a(x) p_Q(x)$, have bit-length bounded by $\log_2 \Delta_a + \sum_{x \ne t} \log_2 \Delta_x$, which is polynomial in the encoding length of $(D, a, M, B, \theta)$. Hence $J(Q) \ge \theta$ can be checked in exact polynomial time (and in particular, in the unweighted uniform case, every denominator divides $K^n \cdot Z$ with $K = 8n^3$).

**Reduction from `INDEPENDENT SET`.**
Recall that `INDEPENDENT SET` (given a simple undirected graph $G = (V, E)$ and an integer $B$, decide whether $G$ contains a subset $Q \subseteq V$ of size $|Q| = B$ with no internal edges) is NP-complete (Garey & Johnson). Write $V = \{0, 1, \dots, n-1\}$ and $m = |E|$. Without loss of generality assume $n \ge 2$ and $1 \le B \le n$ (instances with $n \le 1$, $B \le 0$, or $B > n$ are solved trivially in $O(1)$ time and mapped to a fixed YES or NO instance of constant size).

Orient every edge of $G$ from its smaller endpoint to its larger endpoint, obtaining the directed edge set
$$\vec{E} := \{(u, v) : \{u, v\} \in E,\; u < v\}.$$
For each $v \in V$, let $\deg^-(v) := |\{u < v : (u, v) \in \vec{E}\}|$ and $\deg^+(v) := |\{w > v : (v, w) \in \vec{E}\}|$. Notice $\sum_{v \in V} \deg^-(v) = \sum_{v \in V} \deg^+(v) = m$, and $0 \le \deg^-(v), \deg^+(v) \le n - 1 < K$.

Set
$$K := 8n^3.$$
(For $n \ge 2$, we have $K \ge 64$, $n/K = 1/(8n^2) \le 1/32$, $n^2/K = 1/(8n) \le 1/16$, and $n^3/K = 1/8$.)

Construct a simple directed graph $D = (V(D), E(D))$ with vertex set $V(D) = S \sqcup V \sqcup U \sqcup \{t\}$ consisting of:
1. a target vertex $t$;
2. the $n$ original vertices $V = \{0, \dots, n-1\}$;
3. for each $v \in V$, a set $S_v$ of $K - \deg^-(v)$ fresh source vertices, with $S := \bigsqcup_{v \in V} S_v$ (so $|S| = Kn - m$);
4. for each $v \in V$, a set $U_v$ of $K - \deg^+(v)$ fresh buffer vertices, with $U := \bigsqcup_{v \in V} U_v$ (so $|U| = Kn - m$).

Define the directed edge set $E(D)$ as:
1. $(s, v)$ for every $v \in V$ and $s \in S_v$ (so $\deg^+_D(s) = 1$);
2. $(u, v)$ for every $(u, v) \in \vec{E}$;
3. $(v, z)$ for every $v \in V$ and $z \in U_v$ (so $\deg^+_D(v) = \deg^+(v) + (K - \deg^+(v)) = K$);
4. $(z, t)$ for every $z \in U$ (so $\deg^+_D(z) = 1$).

Let
$$Z := |V(D) \setminus \{t\}| = n + 2(Kn - m).$$
Define the uniform initial distribution $a(x) := 1/Z$ for all $x \in V(D) \setminus \{t\}$ and $a(t) := 0$, and the uniform transition probabilities $M(x, y) := 1/\deg^+_D(x)$ for every $(x, y) \in E(D)$. Finally, set the budget to $B$ and the threshold to
$$\theta := \frac{B(K + 1) - 1/2}{Z} = \frac{2B(K + 1) - 1}{2Z}.$$

**Properties of $D$ and polynomial size.**
- $D$ is simple (no self-loops, no parallel edges) and strictly acyclic under the topological ordering: all vertices in $S$, then $0, 1, \dots, n-1$, then all vertices in $U$, then $t$.
- Every non-target vertex reaches $t$ (every $s \in S_v$ reaches $v$, every $v \in V$ has $K - \deg^+(v) \ge 1$ edges to $U_v$, and every $z \in U$ has an edge to $t$).
- $|V(D)| = 2Kn + n + 1 - 2m = O(n^4)$ and $|E(D)| = (Kn - m) + m + (Kn - m) + (Kn - m) = 3Kn - 2m = O(n^4)$, so the construction runs in polynomial time with unary-bounded representation size (and every probability is $1/Z$, $1/K$, or $1$).

**Step 1: Reduction to canonical subsets $Q \subseteq V$ with $|Q| = B$.**
Let $Q \subseteq V(D)$ be any subset with $|Q| \le B$ maximizing $J(Q)$ (equivalently maximizing $\Phi(Q) := Z \cdot J(Q)$). We claim we may assume $Q \subseteq V$ and $|Q| = B$.

1. *Target removal:* Removing $t$ from $Q$ leaves $p_Q(x)$ unchanged for every $x$ (since $t$ has no outgoing edges), so assume $t \notin Q$.
2. *Removing vertices in $S \cup U$:* Let $Q_0 := Q \cap V$, and let $q_S := |Q \cap S|$ and $q_U := |Q \cap U|$. We bound $\Phi(Q) - \Phi(Q_0)$ by counting the scaled probability mass of trajectories that hit $Q \setminus Q_0$ before reaching $Q_0$:
   - Every vertex $s \in Q \cap S$ has in-degree $0$ and start mass $1$, so all trajectories hitting $s$ start at $s$, contributing at most $q_S$ in total.
   - Fix any $v \in V$ and any $z \in Q \cap U_v$. Every trajectory entering $z$ either starts at $z$ (scaled mass $1$) or arrives along the unique incoming edge $(v, z)$ with transition probability $M(v, z) = 1/K$. What is the total scaled mass ever visiting $v$? Vertices in $S_v \cup \{v\}$ contribute $1 + |S_v| = K + 1 - \deg^-(v) \le K + 1$. Every vertex in $V \setminus \{v\}$ (and each of its source vertices in $S_u$, $u \ne v$) can reach $v$ only by taking at least one edge of $\vec{E}$ leaving $u$, which happens with probability $\deg^+(u)/K \le (n - 1)/K$. Hence the total scaled mass visiting $v$ is at most
     $$(K + 1) + \sum_{u \in V \setminus \{v\}} (1 + |S_u|) \cdot \frac{n - 1}{K} \le (K + 1) + (n - 1)(K + 1) \cdot \frac{n - 1}{K} \le K + 1 + n^2$$
     (since $(n - 1)^2 (K + 1)/K = (n^2 - 2n + 1)(1 + 1/K) \le n^2$ for all $n \ge 2$ and $K = 8n^3$). Multiplying by $1/K$ and adding $1$ for starting at $z$, the total scaled mass ever visiting $z$ is at most
     $$1 + \frac{K + 1 + n^2}{K} = 2 + \frac{1 + n^2}{K} < 3$$
     (since $1 + n^2 < 8n^3 = K$ for all $n \ge 2$). By a union bound over all $z \in Q \cap U$,
     $$\Phi(Q) - \Phi(Q_0) \le q_S + 3 q_U \le 3(q_S + q_U).$$
   - Since $|Q_0| = |Q| - q_S - q_U \le B - (q_S + q_U) \le n - (q_S + q_U)$, pick any subset $W \subseteq V \setminus Q_0$ of size $q_S + q_U$ and set $Q_1 := Q_0 \cup W \subseteq V$, so $|Q_1| = |Q| \le B$. Because $Q_0$ contains no vertex of $U$, for every $w \in W$ an evader starting at $w$ can hit $Q_0$ only by first taking an edge of $\vec{E}$ leaving $w$, so $p_{Q_0}(w) \le \deg^+(w)/K \le n/K$. Moreover, adding $w$ raises the capture probability of $w$ and of every $s \in S_w$ from $p_{Q_0}(w)$ to $1$, and leaves all other vertices non-decreasing. Thus
     $$\Phi(Q_1) - \Phi(Q_0) \ge \sum_{w \in W} (1 + |S_w|)\bigl(1 - p_{Q_0}(w)\bigr) \ge (q_S + q_U)(K + 1 - n)\left(1 - \frac{n}{K}\right).$$
   - For $n \ge 2$ and $K = 8n^3 \ge 64$, we have $K + 1 - n \ge 63$ and $1 - n/K \ge 31/32$, so $(K + 1 - n)(1 - n/K) \ge 63 \cdot 31/32 > 61 > 3$. Therefore, if $q_S + q_U \ge 1$, then $\Phi(Q_1) - \Phi(Q) > 58(q_S + q_U) > 0$, contradicting optimality of $Q$.
3. *Saturating the budget:* If $Q \subseteq V$ and $|Q| < B \le n$, adding any $w \in V \setminus Q$ increases $\Phi$ by at least $(K + 1 - n)(1 - n/K) > 61 > 0$, again contradicting optimality of $Q$.

   Therefore **every** optimal sensor set $Q$ of size $|Q| \le B$ satisfies $Q \subseteq V$ and $|Q| = B$ (since $S, V, U, \{t\}$ are pairwise disjoint).

**Step 2: Exact expansion of $\Phi(Q)$ for $Q \subseteq V$ with $|Q| = B$.**
Let $Q \subseteq V$ with $|Q| = B$. Since $Q \cap U = \emptyset$ and $p_Q(t) = 0$, we have $p_Q(z) = 0$ for every $z \in U$, and $p_Q(s) = p_Q(v)$ for every $v \in V$ and $s \in S_v$. Defining $a_v := 1 + |S_v| = K + 1 - \deg^-(v)$, we get
$$\Phi(Q) = \sum_{v \in V} a_v \, p_Q(v).$$
(Note $K + 1 - n < a_v \le K + 1$ for every $v \in V$, since $0 \le \deg^-(v) \le n - 1$.)

For every $v \in Q$, $p_Q(v) = 1$. For every $v \in V \setminus Q$:
$$p_Q(v) = \frac{1}{K} \sum_{\substack{w \in V \\ (v, w) \in \vec{E}}} p_Q(w) = \frac{1}{K} \sum_{\substack{w \in Q \\ (v, w) \in \vec{E}}} 1 + r_v, \qquad \text{where } r_v := \frac{1}{K} \sum_{\substack{w \in V \setminus Q \\ (v, w) \in \vec{E}}} p_Q(w).$$
Note that for every $w \in V \setminus Q$, $p_Q(w) \le \deg^+(w)/K \le n/K$ (since $p_Q(y) \le 1$ for all $y \in V$), and hence
$$0 \le r_v \le \frac{n - 1}{K} \cdot \frac{n}{K} < \frac{n^2}{K^2}.$$

Let $E_G(Q, Q) := \{(u, v) \in \vec{E} : u \in Q \text{ and } v \in Q\}$ (which is in bijection with undirected edges of $G$ having both endpoints in $Q$). Observe the exact identity:
$$-\sum_{w \in Q} \deg^-(w) + \sum_{\substack{v \in V \setminus Q,\; w \in Q \\ (v, w) \in \vec{E}}} 1 = -\sum_{\substack{v \in V,\; w \in Q \\ (v, w) \in \vec{E}}} 1 + \sum_{\substack{v \in V \setminus Q,\; w \in Q \\ (v, w) \in \vec{E}}} 1 = -|E_G(Q, Q)|.$$

Substituting $a_v = K + 1 - \deg^-(v)$ into $\Phi(Q)$ yields:
$$\Phi(Q) = B(K + 1) - \sum_{w \in Q} \deg^-(w) + \sum_{\substack{v \in V \setminus Q,\; w \in Q \\ (v, w) \in \vec{E}}} \frac{K + 1 - \deg^-(v)}{K} + \sum_{v \in V \setminus Q} a_v r_v.$$

Define the remainder
$$R_1 := \sum_{\substack{v \in V \setminus Q,\; w \in Q \\ (v, w) \in \vec{E}}} \frac{1 - \deg^-(v)}{K}, \qquad R_2 := \sum_{v \in V \setminus Q} a_v r_v,$$
so that identically:
$$\Phi(Q) = B(K + 1) - |E_G(Q, Q)| + R_1 + R_2.$$

Now bound $|R_1|$ and $R_2$ using $K = 8n^3$ and $n \ge 2$:
- For every $v \in V$, $|1 - \deg^-(v)| \le \max(1, n - 2) \le n$. There are at most $|\vec{E}| = m \le \binom{n}{2} < n^2$ pairs $(v, w)$ in $R_1$, so
  $$|R_1| \le \frac{m \cdot n}{K} < \frac{n^3}{K} = \frac{1}{8}.$$
- Since $a_v \le K + 1$ and $0 \le r_v < n^2/K^2$ and $|V \setminus Q| \le n$:
  $$0 \le R_2 < n \cdot (K + 1) \cdot \frac{n^2}{K^2} = \frac{n^3}{K} + \frac{n^3}{K^2} = \frac{1}{8} + \frac{1}{64n^3} < \frac{1}{4}.$$

**Step 3: Equivalence.**
- **($\Rightarrow$) YES instance:** Suppose $G$ has an independent set $Q \subseteq V$ of size $B$, so $|E_G(Q, Q)| = 0$. Then
  $$\Phi(Q) = B(K + 1) + R_1 + R_2 \ge B(K + 1) - |R_1| + 0 > B(K + 1) - \frac{1}{8} > B(K + 1) - \frac{1}{2},$$
  so $J(Q) = \Phi(Q)/Z > \theta$.
- **($\Leftarrow$) NO instance:** Suppose $G$ has no independent set of size $B$. Let $Q^*$ maximize $J(Q)$ over all $Q \subseteq V(D)$ with $|Q| \le B$. By Step 1, $Q^* \subseteq V$ and $|Q^*| = B$, so $|E_G(Q^*, Q^*)| \ge 1$. Then
  $$\Phi(Q^*) = B(K + 1) - |E_G(Q^*, Q^*)| + R_1 + R_2 < B(K + 1) - 1 + \frac{1}{8} + \frac{1}{4} = B(K + 1) - \frac{5}{8} < B(K + 1) - \frac{1}{2},$$
  so $\max_{|Q| \le B} J(Q) = J(Q^*) < \theta$.

Therefore $G$ has an independent set of size $B$ if and only if there exists $Q \subseteq V(D)$ with $|Q| \le B$ and $J(Q) \ge \theta$. Since all numbers in the constructed instance are bounded by $O(n^4)$ (in fact $a$ and $M$ are uniform on their supports), `1-AcyBI` is strongly NP-complete. $\square$

---

## 3. Corollary 2: Edge Interdiction and Single-Source Variants

**Corollary 2.** *`1-AcyBI` remains strongly NP-complete for:*
1. ***Edge interdiction*** *on a simple strictly acyclic DAG $D'$ with $2n + 1$ vertices, $d_{xy} = 1$ on all edges, unit edge sensor costs $c_{xy} = 1$, and $O(\log n)$-bit rational probabilities ($a, M$ with denominators $O(n^4)$).*
2. ***Single-source node interdiction*** *($a(s) = 1$, sensors restricted to $V(D) \setminus \{s, t\}$) with uniform $M(x, y) = 1/\deg^+(x)$ (or rational $M$ on $n+2$ vertices).*

### Proof of Corollary 2
1. **Edge interdiction:** Given $G = (V, E)$ ($n \ge 2$, $1 \le B \le n$), orient $\vec{E} = \{(u, v) : \{u, v\} \in E, u < v\}$ and set $\varepsilon := 1/(8n^3)$ and $Z' := n - \varepsilon m > 0$. Construct the simple DAG $D'$ on vertex set $\{v_{\mathrm{in}}, v_{\mathrm{out}} : v \in V\} \cup \{t\}$ with directed edges:
   - split edges $e_v := (v_{\mathrm{in}}, v_{\mathrm{out}})$ with $M(e_v) = 1$ for each $v \in V$;
   - graph edges $(u_{\mathrm{out}}, v_{\mathrm{in}})$ with $M(u_{\mathrm{out}}, v_{\mathrm{in}}) = \varepsilon$ for each $(u, v) \in \vec{E}$;
   - escape edges $(v_{\mathrm{out}}, t)$ with $M(v_{\mathrm{out}}, t) = 1 - \varepsilon \deg^+(v)$ for each $v \in V$.
   Set $a(v_{\mathrm{in}}) := (1 - \varepsilon \deg^-(v))/Z'$ for each $v \in V$ and $a = 0$ elsewhere, budget $B$, and threshold $\theta' := (B - \varepsilon/2)/Z'$.
   *(Note $a(v_{\mathrm{in}}) > 0$, $\sum_x a(x) = 1$, $M(v_{\mathrm{out}}, t) > 0$, and every row sums to $1$; denominators are $8n^3$ and $8n^4 - m$.)*
   - *Canonicalization:* Let $R \subseteq E(D')$ with $|R| \le B$ maximize $J(R)$. Every path traversing $(v_{\mathrm{out}}, y)$ (for $y \in V_{\mathrm{in}} \cup \{t\}$) immediately traverses $e_v = (v_{\mathrm{in}}, v_{\mathrm{out}})$ right before it. If $R$ contains $(v_{\mathrm{out}}, y)$ and $e_v \notin R$, replacing $(v_{\mathrm{out}}, y)$ with $e_v$ does not decrease $J(R)$. If $R$ contains $(v_{\mathrm{out}}, y)$ and $e_v \in R$, then $(v_{\mathrm{out}}, y)$ captures $0$ additional probability; deleting it (and adding any unselected $e_w$ if $|R| < B$, which strictly increases $Z' J$ by at least $(1 - n\varepsilon)(1 - n\varepsilon) > 0$, since $B \le n$) does not decrease $J(R)$. Thus an optimal $R$ of size $\le B$ consists solely of split edges $\{e_v : v \in Q\}$ with $Q \subseteq V$ and $|Q| = B$.
   - *Expansion:* For $Q \subseteq V$ with $|Q| = B$, write $p(v)$ for the capture probability starting at $v_{\mathrm{in}}$; then $p(v) = 1$ for $v \in Q$, and $p(v) = \varepsilon |\{w \in Q : (v, w) \in \vec{E}\}| + r'_v$ for $v \notin Q$, where $0 \le r'_v = \varepsilon \sum_{w \notin Q, (v,w)\in\vec{E}} p(w) \le (n-1)\varepsilon \cdot (n\varepsilon) < n^2 \varepsilon^2$. Thus
     $$Z' J(Q) = B - \varepsilon |E_G(Q, Q)| - \varepsilon^2 \sum_{\substack{v \notin Q,\; w \in Q \\ (v, w) \in \vec{E}}} \deg^-(v) + \sum_{v \notin Q} (1 - \varepsilon \deg^-(v)) r'_v.$$
     The negative error term satisfies $\varepsilon^2 \sum_{v\notin Q, w\in Q, (v,w)\in\vec{E}} \deg^-(v) \le \varepsilon^2 m n < n^3 \varepsilon^2 = \varepsilon/8$, and the positive error term satisfies $0 \le \sum_{v\notin Q} (1 - \varepsilon \deg^-(v)) r'_v < n \cdot n^2 \varepsilon^2 = n^3 \varepsilon^2 = \varepsilon/8$.
     - If $|E_G(Q, Q)| = 0$: $Z' J(Q) > B - \varepsilon/8 > B - \varepsilon/2$, so $J(Q) > \theta'$.
     - If $|E_G(Q, Q)| \ge 1$: $Z' J(Q) < B - \varepsilon + \varepsilon/8 = B - 7\varepsilon/8 < B - \varepsilon/2$, so $J(Q) < \theta'$.
   - *NP membership:* identical reverse-topological rational DP.

2. **Single-source node interdiction:** Take the construction of Theorem 1 (or the $n+1$-node graph from part 1 before splitting) and add a single start vertex $s^*$ with $a(s^*) = 1$ and $M(s^*, x) = a(x)$ for every $x$ in the support of $a$, forbidding sensors on $\{s^*, t\}$. The capture probability $J(Q)$ is identical for every $Q \subseteq V(D) \setminus \{s^*, t\}$, and the proof carries over verbatim. $\square$
