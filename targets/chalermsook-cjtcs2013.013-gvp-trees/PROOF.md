# Exact Polynomial-Time Algorithm for Graph Vertex Pricing on Trees

**Theorem 1.** *Let $T = (V, E)$ be a simple tree with $|V| = n$ vertices and non-negative rational edge budgets $B_e \in \mathbb{Q}_{\ge 0}$ ($e \in E$). Let $Q = \operatorname{lcm}_{e \in E} \operatorname{denom}(B_e)$, $\widetilde{B}_e = Q B_e \in \mathbb{Z}_{\ge 0}$, $\widetilde{W} = \sum_{e \in E} \widetilde{B}_e$, and let $L = \lceil \log_2(\widetilde{W} + 2) \rceil$ (polynomial in the input encoding size). Then the Graph Vertex Pricing (GVP) problem on $(T, \{B_e\}_{e \in E})$ can be solved exactly in $O(n^3 \log n)$ arithmetic operations and comparisons on rationals of bit-length $O(L + \log n)$ (hence in time polynomial in $n$ and the binary input length), returning both the optimal revenue $\mathrm{OPT}(T)$ and an optimal pricing $p : V \to \mathbb{Q}_{\ge 0}$ such that $Q p(v) \in \mathbb{Z}_{\ge 0} \cap [0, \max_e \widetilde{B}_e]$ for all $v \in V$. In particular, in the real-RAM model the algorithm is strongly polynomial ($O(n^3 \log n)$ operations).*

**Corollary.** *GVP on (simple) trees belongs to $\mathrm{P}$ and is therefore **not** $\mathrm{NP}$-hard unless $\mathrm{P} = \mathrm{NP}$, refuting the conjecture in Section 7 of Chalermsook–Kintali–Lipton–Nanongkai (CJTCS 2013, Art. 13): "We believe that this problem remains NP-hard even on trees."*

---

## 1. Reduction to Non-Negative Integer Budgets and Trivial Cases

If $n = 1$ ($E = \emptyset$), then $\mathrm{OPT}(T) = 0$ with $p(v_0) = 0$. Assume $n \ge 2$.

Write each budget $B_e = a_e / q_e$ in lowest terms with $a_e \in \mathbb{Z}_{\ge 0}$, $q_e \in \mathbb{Z}_{\ge 1}$. Let $Q = \operatorname{lcm}_{e \in E} q_e \ge 1$. Since $Q \le \prod_{e \in E} q_e$, the bit-length of $Q$ is at most $\sum_{e \in E} \lceil \log_2(q_e + 1) \rceil$, so every $\widetilde{B}_e = Q B_e \in \mathbb{Z}_{\ge 0}$ and $\widetilde{W} = \sum_{e \in E} \widetilde{B}_e$ have bit-length polynomial in the binary input length. Scaling all budgets and prices by $Q > 0$ satisfies $p(u) + p(v) \le B_e \iff Q p(u) + Q p(v) \le \widetilde{B}_e$ and scales total revenue by $Q$. Thus it suffices to solve the case $B_e \in \mathbb{Z}_{\ge 0}$ (with $W := \sum_{e \in E} B_e$, $B_{\max} := \max_{e \in E} B_e$, and $L = \lceil \log_2(W + 2) \rceil$), outputting an integer optimal pricing $p : V \to \mathbb{Z}_{\ge 0} \cap [0, B_{\max}]$.

(Note: in the real-RAM model with arbitrary $B_e \in \mathbb{R}_{\ge 0}$, the scaling step is omitted and every statement of Lemmas 1–3 and the $O(n^3 \log n)$ operation count carry over verbatim.)

---

## 2. Bottom-Up Dynamic Programming Recurrence

Root $T$ at an arbitrary vertex $r \in V$. For each $v \in V$, let $C(v)$ be the set of children of $v$, $d_v := |C(v)|$, $T_v$ the subtree rooted at $v$, and $s_v := |V(T_v)|$. For $v \ne r$, let $u_v$ be the parent of $v$, $B_v := B_{u_v v}$, and $\widetilde{T}_v$ the edge-induced subgraph consisting of $E(T_v) \cup \{u_v v\}$, with total budget $W_v := \sum_{e \in E(\widetilde{T}_v)} B_e$.

For each $v \in V$ and $y \in [0, \infty)$, define $R_v(y)$ to be the maximum revenue achievable from the edges of $E(T_v)$ subject to $p(v) = y$ and $p(w) \ge 0$ for all $w \in V(T_v) \setminus \{v\}$. (For a leaf $v$, $E(T_v) = \emptyset$, so $R_v(y) \equiv 0$.) For each $v \ne r$ and $x \in [0, \infty)$, define $h_v(x)$ to be the maximum revenue achievable from the edges of $E(\widetilde{T}_v)$ subject to $p(u_v) = x$ and $p(w) \ge 0$ for all $w \in V(T_v)$. Clearly $\mathrm{OPT}(T) = \sup_{y \ge 0} R_r(y)$, and we have $R_v(y) = \sum_{c \in C(v)} h_c(y)$ because the subgraphs $\widetilde{T}_c$ ($c \in C(v)$) partition $E(T_v)$ and share only the vertex $v$.

Also define, for each $v \in V$ with $R_v$ attaining its global maximum,
$$M_v := \max_{y \ge 0} R_v(y),$$
and for each $v \ne r$, define $f_v(y) := y + R_v(y)$ and the prefix maximum
$$G_v(z) := \max_{0 \le y \le z} f_v(y) \qquad (z \ge 0).$$

**Lemma 1 (Exact recurrence and attainment).** *For every $v \ne r$, assuming $M_v = \max_{y \ge 0} R_v(y)$ is attained at some $y_M \ge 0$ and $G_v(z)$ is attained on $[0, z]$ for every $z \ge 0$:*
1. *For a leaf $v$ ($C(v) = \emptyset$),*
   $$h_v(x) = \begin{cases} B_v & \text{if } 0 \le x \le B_v, \\ 0 & \text{if } x > B_v. \end{cases}$$
2. *For every $v \ne r$ (including leaves),*
   $$h_v(x) = \begin{cases} \max\bigl(x + G_v(B_v - x),\, M_v\bigr) & \text{if } 0 \le x \le B_v, \\ M_v & \text{if } x > B_v, \end{cases}$$
   *and the supremum defining $h_v(x)$ is attained.*

*Proof.* For a fixed $p(u_v) = x \ge 0$ and any choice $p(v) = y \ge 0$, the edge $u_v v$ contributes $x + y$ if $x + y \le B_v$ and $0$ otherwise, while $E(T_v)$ yields optimal revenue $R_v(y)$. Thus
$$h_v(x) = \sup_{y \ge 0} \bigl( R_v(y) + \mathbf{1}[x + y \le B_v](x + y) \bigr).$$
If $x > B_v$, then $x + y > B_v$ for all $y \ge 0$, so the supremum equals $\sup_{y \ge 0} R_v(y) = M_v$, attained at $y = y_M$.

If $0 \le x \le B_v$, splitting the domain into $0 \le y \le B_v - x$ and $y > B_v - x$ gives
$$h_v(x) = \max\Bigl( \max_{0 \le y \le B_v - x} (x + y + R_v(y)),\; \sup_{y > B_v - x} R_v(y) \Bigr).$$
Let $\mathrm{RHS} = \max(x + G_v(B_v - x), M_v)$. Clearly $h_v(x) \le \mathrm{RHS}$ because $\sup_{y > B_v - x} R_v(y) \le M_v$. Conversely, the first term equals $x + G_v(B_v - x)$ (attained at a maximizer $y_G \in [0, B_v - x]$ of $f_v$ on $[0, B_v - x]$). For $M_v = R_v(y_M)$: if $y_M > B_v - x$, then $M_v \le \sup_{y > B_v - x} R_v(y) \le h_v(x)$ (attained at $y_M$); if $0 \le y_M \le B_v - x$, then since $x, y_M \ge 0$, $M_v = R_v(y_M) \le x + y_M + R_v(y_M) \le x + G_v(B_v - x) \le h_v(x)$ (attained at $y_G$). Thus $h_v(x) = \mathrm{RHS}$ and is attained.

For a leaf, $R_v \equiv 0$, $M_v = 0$, $G_v(z) = z$, so $x + G_v(B_v - x) = B_v$ on $[0, B_v]$ (attained at $y = B_v - x$) and $M_v = 0$ on $(B_v, \infty)$ (attained at $y = 0$). (This also holds when $B_v = 0$: $h_v(x) = 0$ for all $x \ge 0$.) $\square$

---

## 3. Structural Invariants: Breakpoints, Piecewise Linearity, and Integrality

Say a function $f : [0, \infty) \to \mathbb{R}$ is *admissible* if:
- There is a finite partition $0 = t_0 < t_1 < \dots < t_k < t_{k+1} = \infty$ such that $f$ is affine ($f(t) = m_j t + c_j$) on each open interval $(t_j, t_{j+1})$, and constant ($m_k = 0$) on $(t_k, \infty)$.
- $f$ is **left-continuous** on $(0, \infty)$ (so $f(t_j) = m_{j-1} t_j + c_{j-1}$ for $1 \le j \le k$), right-continuous at $0$ (so $f(0) = c_0$), and **upper semicontinuous** on $[0, \infty)$ (i.e., at every $t_j$ with $1 \le j \le k$, $f(t_j) \ge \lim_{t \to t_j^+} f(t) = m_j t_j + c_j$, so every discontinuity is a downward jump).

For an admissible function $f$ (taken with its minimal partition, where consecutive intervals do not share the same affine line), denote its left and right derivatives at $t \in (0, \infty)$ (where $f$ is continuous) by $f'_-(t)$ and $f'_+(t)$, and partition its interior breakpoints $\{t_1, \dots, t_k\} \subseteq (0, \infty)$ into:
- **Non-convex breakpoints** $\mathrm{NC}(f)$: points $t \in (0, \infty)$ where either $f$ has a downward jump ($f(t) > \lim_{s \to t^+} f(s)$) or $f$ is continuous at $t$ and $f'_-(t) > f'_+(t)$.
- **Convex breakpoints** $\mathrm{Conv}(f)$: points $t \in (0, \infty)$ where $f$ is continuous at $t$ and $f'_-(t) < f'_+(t)$.

The number of minimal affine segments is $k + 1 = 1 + |\mathrm{NC}(f)| + |\mathrm{Conv}(f)|$.

We prove Lemmas 2, 3, and 4 simultaneously by bottom-up induction on $T$. Note that any admissible function $f$ attains its global maximum on $[0, \infty)$ and its maximum on every compact interval $[0, z]$ ($z \ge 0$): on each piece $(t_j, t_{j+1}]$, the affine function is maximized at an endpoint, and $f(t_j) \ge \lim_{t \to t_j^+} f(t)$ (while $f$ is constant on $[t_k, \infty)$). In fact, $\{0\} \cup \mathrm{NC}(f)$ always contains a global maximizer of $f$:

**Claim A (Maximizers at non-convex points).** *Let $f$ be admissible, and let $G(z) = \max_{0 \le y \le z} f(y)$ (or more generally, let $f(y) = R(y)$ or $f(y) = y + R(y)$ with $R$ admissible). Then:*
1. *If $f$ is admissible, $\max_{y \ge 0} f(y)$ is attained at some $y_M \in \{0\} \cup (\mathrm{NC}(f) \cap [0, t_k])$.*
2. *For every maximal interval $[a, b]$ ($a < b$) on which $G$ is constant, $G(a) = f(y_0)$ for some $y_0 \in \{0\} \cup (\mathrm{NC}(f) \cap [0, a])$.*
3. *$G$ is continuous, non-decreasing, and piecewise affine on $[0, \infty)$.*

*Proof.* (i) Let $y^*$ be the smallest global maximizer of $f$ on $[0, \infty)$ (which exists since $f$ is piecewise affine, upper semicontinuous, and constant on $[t_k, \infty)$, so the set of global maximizers is non-empty and closed, and if it meets $[t_k, \infty)$ it contains $t_k$). If $y^* = 0$, we are done. If $y^* > 0$ and $y^* \notin \mathrm{NC}(f)$, then $f$ is continuous at $y^*$ and $f'_-(y^*) \le f'_+(y^*)$. Optimality forces $f'_-(y^*) \ge 0$ and $f'_+(y^*) \le 0$, so $f'_-(y^*) = f'_+(y^*) = 0$; hence $f$ is constant equal to $f(y^*)$ on a left neighborhood $[y^* - \varepsilon, y^*]$, contradicting minimality of $y^*$. Thus $y^* \in \{0\} \cup (\mathrm{NC}(f) \cap [0, t_k])$.

(ii) Let $y_0$ be the smallest maximizer of $f$ on $[0, a]$ (non-empty and closed by upper semicontinuity). If $y_0 = 0$, done. Otherwise $0 < y_0 \le a$, and by minimality $f(y) < f(y_0)$ for $y$ in a left neighborhood $(y_0 - \varepsilon, y_0)$. Since $f$ is piecewise affine, either $f$ is discontinuous at $y_0$ (hence $y_0 \in \mathrm{NC}(f)$) or $f$ is continuous at $y_0$ with $f'_-(y_0) > 0$. In the latter case: if $y_0 < a$, optimality on $[0, a]$ forces $f'_+(y_0) \le 0 < f'_-(y_0)$, so $y_0 \in \mathrm{NC}(f)$; if $y_0 = a$, then since $G$ is constant on $[a, b]$ ($a < b$), we have $f(y) \le G(y) = G(a) = f(a)$ for all $y \in (a, b]$, so either $f$ jumps downward at $a$ or $f'_+(a) \le 0 < f'_-(a)$ — again $a \in \mathrm{NC}(f)$.

(iii) Clearly $G$ is non-decreasing. For continuity at $z > 0$: left-continuity follows from left-continuity of $f$ (as $f(z) = \lim_{y \to z^-} f(y) \le \lim_{y \to z^-} G(y)$); right-continuity holds because $f(z^+) = \lim_{y \to z^+} f(y) \le f(z) \le G(z)$ (no upward jumps!) and $f$ is affine on $(z, z + \varepsilon)$. On each piece $(t_j, t_{j+1}]$ where $f(y) = m y + c$: if $m \le 0$, then $f(y) \le f(t_j^+) \le f(t_j) \le G(t_j)$, so $G(y) = G(t_j)$; if $m > 0$, then $G(y) = \max(G(t_j), m y + c)$, which is either constant $G(t_j)$, equal to $m y + c$, or constant $G(t_j)$ on $[t_j, x_c]$ and equal to $m y + c$ on $[x_c, t_{j+1}]$ where $x_c = (G(t_j) - c)/m \in (t_j, t_{j+1})$. Thus $G$ is continuous and piecewise affine. $\square$

---

### Lemma 2 (Non-convex breakpoint bound)

*For every $v \ne r$, $h_v$ is admissible and satisfies:*
1. $\mathrm{NC}(h_v) \subseteq \bigl\{ B_v - z : z \in \bigcup_{c \in C(v)} \mathrm{NC}(h_c) \cap (0, B_v) \bigr\} \cup \bigl( \{B_v\} \text{ if } B_v > 0 \text{ else } \emptyset \bigr)$.
2. $h_v$ is continuous on $[0, B_v]$ and constant equal to $M_v$ on $(B_v, \infty)$ with $h_v(B_v) \ge M_v$.
3. $|\mathrm{NC}(h_v)| \le s_v$ (hence $|\mathrm{NC}(h_v)| \le n - 1$).

*Proof.* By induction on $s_v$.

**Base case** (leaf $v$, $s_v = 1$): If $B_v = 0$, $h_v \equiv 0$, so $\mathrm{NC}(h_v) = \emptyset$. If $B_v > 0$, $h_v(x) = B_v$ on $[0, B_v]$ and $0$ on $(B_v, \infty)$; it is admissible, continuous on $[0, B_v]$, constant $M_v = 0 \le B_v$ on $(B_v, \infty)$, and $\mathrm{NC}(h_v) = \{B_v\}$, size $1 = s_v$.

**Inductive step** ($s_v \ge 2$): Assume (1)–(3) hold for all $c \in C(v)$.
- **Sum $R_v = \sum_{c \in C(v)} h_c$:** A finite sum of admissible functions is admissible (left-continuity, right-continuity at $0$, upper semicontinuity, and eventual constancy are preserved). If $t \in (0, \infty) \setminus \bigcup_{c} \mathrm{NC}(h_c)$, then each $h_c$ is continuous at $t$ with $(h_c)'_-(t) \le (h_c)'_+(t)$; summing gives continuity of $R_v$ at $t$ and $(R_v)'_-(t) \le (R_v)'_+(t)$. Hence $\mathrm{NC}(R_v) \subseteq \bigcup_{c \in C(v)} \mathrm{NC}(h_c)$.
- **Adding $y$ ($f_v(y) = y + R_v(y)$):** Adding an affine function leaves continuity, jumps, and $f'_-(t) - f'_+(t)$ unchanged. Thus $\mathrm{NC}(f_v) = \mathrm{NC}(R_v)$. (Notice $f_v$ has slope $1$ on $(t_k, \infty)$ since $R_v$ is constant there.)
- **Prefix maximum $G_v(z) = \max_{0 \le y \le z} f_v(y)$:** By Claim A(iii), $G_v$ is continuous and piecewise affine on $[0, \infty)$ (no downward jumps). Take any $t \in (0, \infty) \setminus \mathrm{NC}(f_v)$, so $f_v$ is continuous at $t$ with $(f_v)'_-(t) \le (f_v)'_+(t)$.
  - If $f_v(t) < G_v(t)$, then by continuity $f_v < G_v$ near $t$, so $G_v$ is locally constant at $t$: $(G_v)'_-(t) = 0 = (G_v)'_+(t)$.
  - If $f_v(t) = G_v(t)$, then for $y < t$ close to $t$, $G_v(y) \ge f_v(y)$ implies $(G_v(t) - G_v(y))/(t - y) \le (f_v(t) - f_v(y))/(t - y)$, so $0 \le (G_v)'_-(t) \le (f_v)'_-(t)$. Meanwhile, for $y > t$ close to $t$, $G_v(y) = \max(f_v(t), \max_{t \le u \le y} f_v(u))$, so $(G_v)'_+(t) = \max(0, (f_v)'_+(t))$. Since $(f_v)'_-(t) \le (f_v)'_+(t)$, we obtain $(G_v)'_-(t) \le \max(0, (f_v)'_-(t)) \le \max(0, (f_v)'_+(t)) = (G_v)'_+(t)$.
  Hence $\mathrm{NC}(G_v) \subseteq \mathrm{NC}(f_v) = \mathrm{NC}(R_v)$.
- **Reflect and add $x$ ($g_v(x) = x + G_v(B_v - x)$ on $[0, B_v]$):** Since $G_v$ is continuous, $g_v$ is continuous on $[0, B_v]$. For $t \in (0, B_v)$, $(g_v)'_-(t) = 1 - (G_v)'_+(B_v - t)$ and $(g_v)'_+(t) = 1 - (G_v)'_-(B_v - t)$, so $(g_v)'_-(t) > (g_v)'_+(t) \iff B_v - t \in \mathrm{NC}(G_v)$. Thus $\mathrm{NC}(g_v) = \{B_v - z : z \in \mathrm{NC}(G_v) \cap (0, B_v)\}$.
- **Maximum with $M_v$ ($\hat{h}_v(x) = \max(g_v(x), M_v)$ on $[0, B_v]$):** Clearly $\hat{h}_v$ is continuous on $[0, B_v]$ and $\hat{h}_v(B_v) \ge M_v$. Take $t \in (0, B_v) \setminus \mathrm{NC}(g_v)$, so $(g_v)'_-(t) \le (g_v)'_+(t)$. If $g_v(t) \ne M_v$, then $\hat{h}_v$ equals $g_v$ or $M_v$ near $t$, so $(\hat{h}_v)'_-(t) \le (\hat{h}_v)'_+(t)$. If $g_v(t) = M_v$, then for $x < t$ near $t$, $\hat{h}_v(x) = \max(g_v(x), M_v) \ge M_v = \hat{h}_v(t)$, so $(\hat{h}_v)'_-(t) = \min(0, (g_v)'_-(t)) \le 0$; and for $x > t$ near $t$, $(\hat{h}_v)'_+(t) = \max(0, (g_v)'_+(t)) \ge 0$; hence $(\hat{h}_v)'_-(t) \le 0 \le (\hat{h}_v)'_+(t)$. Thus $\mathrm{NC}(\hat{h}_v) \subseteq \mathrm{NC}(g_v)$.
- **Append constant $M_v$ on $(B_v, \infty)$:** By Lemma 1, $h_v(x) = \hat{h}_v(x)$ on $[0, B_v]$ and $h_v(x) = M_v$ on $(B_v, \infty)$. Since $h_v(B_v) \ge M_v$, $h_v$ is left-continuous at $B_v$ and upper semicontinuous at $B_v$, hence admissible, and at most one point ($B_v$, if $B_v > 0$) is added to $\mathrm{NC}(h_v)$.

This establishes (1) and (2). For (3), $|\mathrm{NC}(h_v)| \le 1 + \sum_{c \in C(v)} |\mathrm{NC}(h_c)| \le 1 + \sum_{c \in C(v)} s_c = s_v \le n - 1$. $\square$

---

### Lemma 3 (Convex breakpoint and total segment bound)

*For every $v \ne r$, $|\mathrm{Conv}(h_v)| \le 6 s_v^2$. Consequently, the minimal piecewise-affine representation of $h_v$ has at most $6 s_v^2 + s_v + 1$ segments, and for every $v \in V$ (including $r$), the total number of segments across all children $c \in C(v)$ is at most $6(s_v - 1)^2 + 2(s_v - 1) \le 6 n^2$.*

*Proof.* By induction on $s_v$. For a leaf ($s_v = 1$), $|\mathrm{Conv}(h_v)| = 0 \le 6$.

For $s_v \ge 2$, track convex breakpoints through the steps of Lemma 2:
- **Sum and $+y$:** Every breakpoint of $R_v$ belongs to $\bigcup_{c \in C(v)} (\mathrm{NC}(h_c) \cup \mathrm{Conv}(h_c))$, and adding $y$ preserves $\mathrm{Conv}$. Hence
  $$|\mathrm{Conv}(f_v)| = |\mathrm{Conv}(R_v)| \le \sum_{c \in C(v)} |\mathrm{Conv}(h_c)| + \sum_{c \in C(v)} |\mathrm{NC}(h_c)| \le \sum_{c \in C(v)} |\mathrm{Conv}(h_c)| + (s_v - 1).$$
- **Prefix maximum $G_v$:** Consider any $t \in \mathrm{Conv}(G_v)$.
  - If $t \in \mathrm{Conv}(f_v) \cup \mathrm{NC}(f_v)$, it is accounted for by $|\mathrm{Conv}(f_v)| + |\mathrm{NC}(f_v)|$.
  - Otherwise $t \notin \mathrm{Conv}(f_v) \cup \mathrm{NC}(f_v)$, so $f_v$ is continuous and affine near $t$ with derivative $\alpha := (f_v)'_-(t) = (f_v)'_+(t)$. We must have $f_v(t) = G_v(t)$ (otherwise $G_v$ is locally constant at $t$, contradicting $(G_v)'_-(t) < (G_v)'_+(t)$). Then $(G_v)'_+(t) = \max(0, \alpha)$, so $(G_v)'_-(t) < \max(0, \alpha)$ forces $\alpha > 0$ and $(G_v)'_-(t) < \alpha$. For $y < t$ sufficiently close to $t$, $f_v(y) = f_v(t) - \alpha(t - y)$, so $G_v(y) > f_v(y)$ on $(t - \varepsilon, t)$ (otherwise $G_v(y) = f_v(y)$ on a left neighborhood, giving $(G_v)'_-(t) = \alpha$). Therefore $G_v$ is constant on $(t - \varepsilon, t)$, so $t$ is the right endpoint of a maximal interval $[a, t]$ on which $G_v$ is constant.
  - For any maximal constant interval $[a, b]$ ($a < b$) of $G_v$ with $a > 0$, maximality and monotonicity imply $(G_v)'_-(a) > 0 = (G_v)'_+(a)$ (since $G_v$ is continuous), so $a \in \mathrm{NC}(G_v) \subseteq \mathrm{NC}(f_v)$. Including the possible interval with $a = 0$, there are at most $|\mathrm{NC}(f_v)| + 1$ maximal constant intervals, hence at most $|\mathrm{NC}(f_v)| + 1$ right endpoints.
  - Therefore,
    $$|\mathrm{Conv}(G_v)| \le |\mathrm{Conv}(f_v)| + 2|\mathrm{NC}(f_v)| + 1.$$
- **Reflect and add $x$ ($g_v$):** $|\mathrm{Conv}(g_v)| = |\mathrm{Conv}(G_v \text{ on } (0, B_v))| \le |\mathrm{Conv}(G_v)|$.
- **Maximum with $M_v$ ($\hat{h}_v$ on $[0, B_v]$):** Take any $t \in \mathrm{Conv}(\hat{h}_v) \setminus \mathrm{Conv}(g_v)$ with $t \in (0, B_v)$. Then $g_v(t) = M_v$ (otherwise $\hat{h}_v$ equals $g_v$ or $M_v$ near $t$, contradicting $t \notin \mathrm{Conv}(g_v)$). Since $t \notin \mathrm{Conv}(g_v)$, we have $(g_v)'_-(t) \ge (g_v)'_+(t)$. If $(g_v)'_-(t) > (g_v)'_+(t)$, then $t \in \mathrm{NC}(g_v)$. Otherwise $(g_v)'_-(t) = (g_v)'_+(t) =: \beta$:
  - If $\beta = 0$, then $\hat{h}_v = M_v$ near $t$, impossible.
  - If $\beta > 0$, then $g_v(x) < M_v$ on $(t - \varepsilon, t)$ and $g_v(x) > M_v$ on $(t, t + \varepsilon)$, so $t$ is the right endpoint of a maximal connected component of $U := \{x \in [0, B_v] : g_v(x) < M_v\}$.
  - If $\beta < 0$, then $t$ is the left endpoint of a maximal connected component of $U$.
  Let $I_1, \dots, I_r$ be the maximal connected components of $U$ in $[0, B_v]$, ordered left to right (note $U$ is open in $[0, B_v]$ and piecewise-linear, so $r$ is finite). Write $\sup I_j = q_j$ and $\inf I_{j+1} = p_{j+1}$ for $1 \le j \le r - 1$. Then $q_j \le p_{j+1}$, $g_v(q_j) = g_v(p_{j+1}) = M_v$, $g_v \ge M_v$ on $[q_j, p_{j+1}]$, $(g_v)'_-(q_j) > 0$ (since $g_v < M_v$ just left of $q_j$ and $g_v$ is piecewise affine), and $(g_v)'_+(p_{j+1}) < 0$ (since $g_v < M_v$ just right of $p_{j+1}$). Thus $[q_j, p_{j+1}]$ must contain at least one point of $\mathrm{NC}(g_v)$: if $q_j = p_{j+1}$, then $(g_v)'_-(q_j) > 0 > (g_v)'_+(q_j)$ so $q_j \in \mathrm{NC}(g_v)$; if $q_j < p_{j+1}$, then either $(g_v)'_+(q_j) < (g_v)'_-(q_j)$ ($q_j \in \mathrm{NC}(g_v)$), or $(g_v)'_-(p_{j+1}) > (g_v)'_+(p_{j+1})$ ($p_{j+1} \in \mathrm{NC}(g_v)$), or $(g_v)'_+(q_j) > 0 > (g_v)'_-(p_{j+1})$, forcing a strict slope decrease at some interior breakpoint in $(q_j, p_{j+1})$. Since the closed intervals $[q_j, p_{j+1}]$ are pairwise disjoint (separated by the non-empty open components $I_2, \dots, I_{r-1}$), we obtain $r - 1 \le |\mathrm{NC}(g_v)|$, i.e., $r \le |\mathrm{NC}(g_v)| + 1$. Each component has at most $2$ endpoints in $(0, B_v)$, so $|\mathrm{Conv}(\hat{h}_v) \setminus \mathrm{Conv}(g_v)| \le |\mathrm{NC}(g_v)| + 2(|\mathrm{NC}(g_v)| + 1) = 3|\mathrm{NC}(g_v)| + 2$.
- **Append constant $M_v$ on $(B_v, \infty)$:** At most $1$ new convex breakpoint can appear at $x = B_v$ (when $B_v > 0$ and $\hat{h}_v(B_v) = M_v$ with $(\hat{h}_v)'_-(B_v) < 0$).

Combining all steps and using $|\mathrm{NC}(g_v)| \le |\mathrm{NC}(f_v)| \le s_v - 1$:
$$|\mathrm{Conv}(h_v)| \le \sum_{c \in C(v)} |\mathrm{Conv}(h_c)| + (s_v - 1) + (2(s_v - 1) + 1) + (3(s_v - 1) + 2) + 1 = \sum_{c \in C(v)} |\mathrm{Conv}(h_c)| + 6 s_v - 2.$$
By the induction hypothesis, $|\mathrm{Conv}(h_c)| \le 6 s_c^2$. Since $s_v = 1 + \sum_{c \in C(v)} s_c$ with $s_c \ge 1$, we have $\sum_c s_c^2 \le (\sum_c s_c)^2 = (s_v - 1)^2 = s_v^2 - 2 s_v + 1$, so
$$|\mathrm{Conv}(h_v)| \le 6(s_v^2 - 2 s_v + 1) + 6 s_v - 2 = 6 s_v^2 - 6 s_v + 4 \le 6 s_v^2 \qquad (\text{for all } s_v \ge 1).$$

Thus $h_v$ has at most $1 + |\mathrm{NC}(h_v)| + |\mathrm{Conv}(h_v)| \le 6 s_v^2 + s_v + 1$ minimal segments. For any $v \in V$, summing over $c \in C(v)$ gives
$$\sum_{c \in C(v)} \bigl(6 s_c^2 + s_c + 1\bigr) \le 6(s_v - 1)^2 + 2(s_v - 1) \le 6 n^2. \qquad \square$$

---

### Lemma 4 (Integrality, slope, and bit-length bounds)

*Suppose $B_e \in \mathbb{Z}_{\ge 0}$ for all $e \in E$. Then for every $v \ne r$:*
1. $\mathrm{NC}(h_v) \subseteq \mathbb{Z} \cap [0, B_v]$.
2. *Every affine piece $(a, b, m, c)$ of $h_v$ has integer slope $m \in [-d_v, 1]$ and integer intercept $c \in \mathbb{Z}$.*
3. *Every breakpoint $t \in \mathrm{NC}(h_v) \cup \mathrm{Conv}(h_v)$ is a rational number in $[0, B_v]$ with denominator $1 \le \operatorname{denom}(t) \le \max_{w \in V(T_v)} (d_w + 1) \le n - 1$ (and for $t = 0$ or $t = B_v$, $\operatorname{denom}(t) = 1$).*
4. *For every $x \in [0, \infty)$, $0 \le h_v(x) \le W_v$; consequently every intercept satisfies $|c| \le W_v + d_v B_v \le (n - 1) W_v$.*

*Moreover, for every $v \in V$ (including $r$), $M_v \in \mathbb{Z} \cap [0, W]$ and is attained at an integer $y_M \in \mathbb{Z} \cap [0, B_{\max}]$ (with $y_M = 0$ if $v$ is a leaf).*

*Proof.* By induction on $s_v$.

**Base case** (leaf $v$, $d_v = 0$): If $B_v = 0$, $h_v \equiv 0$ (no breakpoints, $m = c = 0$). If $B_v > 0$, the pieces are $(0, B_v, 0, B_v)$ and $(B_v, \infty, 0, 0)$, with single breakpoint $B_v \in \mathbb{Z} \cap [0, B_v]$, $m = 0 \in [0, 1]$, $c \in \{0, B_v\} \subseteq \mathbb{Z}$, $0 \le h_v(x) \le B_v = W_v$, and $M_v = 0$ attained at $y_M = 0$.

**Inductive step** ($s_v \ge 2$): Assume (1)–(4) hold for every $c \in C(v)$.
- By the inductive step of Lemma 2 and IH(1), $\mathrm{NC}(R_v) \subseteq \bigcup_{c \in C(v)} \mathrm{NC}(h_c) \subseteq \mathbb{Z} \cap [0, \max_c B_c] \subseteq \mathbb{Z} \cap [0, B_{\max}]$.
- Every piece of $R_v = \sum_{c \in C(v)} h_c$ is a sum of pieces of the $h_c$, so by IH(2) it has integer slope $m_R \le \sum_{c \in C(v)} 1 = d_v$ and integer intercept $c_R \in \mathbb{Z}$. Thus every piece of $f_v(y) = y + R_v(y)$ has integer slope $m_f = m_R + 1 \le d_v + 1$ and integer intercept $c_f = c_R \in \mathbb{Z}$.
- By Claim A(i), $M_v = \max_{y \ge 0} R_v(y)$ is attained at some $y_M \in \{0\} \cup \mathrm{NC}(R_v) \subseteq \mathbb{Z} \cap [0, B_{\max}]$. Evaluating the left-continuous function $R_v$ at the integer $y_M$ uses a piece $(a, b, m_R, c_R)$ (with $a = 0$ if $y_M = 0$, or $b = y_M$ if $y_M > 0$) whose slope $m_R$ and intercept $c_R$ are integers; hence $M_v = m_R y_M + c_R \in \mathbb{Z}$. Since $0 \le R_v(y) \le \sum_{c \in C(v)} W_c \le W$, we have $M_v \in \mathbb{Z} \cap [0, W]$.
- If $v = r$, we are done. Otherwise $v \ne r$ with parent edge budget $B_v \in \mathbb{Z}_{\ge 0}$.
- For $G_v(z) = \max_{0 \le y \le z} f_v(y)$: every piece of $G_v$ is either:
  - *rising*, following a piece of $f_v$ with integer slope $m_G = m_f \in \{1, \dots, d_v + 1\}$ and integer intercept $c_G = c_f \in \mathbb{Z}$; or
  - *flat*, with slope $m_G = 0$ and constant value $c_G = f_v(y_0)$ where, by Claim A(ii), $y_0 \in \{0\} \cup \mathrm{NC}(R_v) \subseteq \mathbb{Z} \cap [0, a]$ (with $a$ the left endpoint of the maximal flat interval). Evaluating the left-continuous $f_v$ at the integer $y_0$ yields $c_G = m_f' y_0 + c_f' \in \mathbb{Z}$!
  - Every new breakpoint $x_c$ of $G_v$ (not already a breakpoint of some $h_c$) satisfies $m_f x_c + c_f = c_{\text{flat}}$ for integers $c_{\text{flat}}, c_f \in \mathbb{Z}$ and an integer $m_f \in \{1, \dots, d_v + 1\}$. Thus $x_c = (c_{\text{flat}} - c_f) / m_f \in \mathbb{Q}$ with denominator at most $m_f \le d_v + 1$.
- For $g_v(x) = x + G_v(B_v - x)$ on $[0, B_v]$: each piece $(a, b, m_G, c_G)$ of $G_v$ with $a < B_v$ maps to a piece on $[B_v - \min(b, B_v), B_v - a]$ with slope $m_g = 1 - m_G$ and intercept $c_g = m_G B_v + c_G$. Since $m_G \in \{0, 1, \dots, d_v + 1\}$, $c_G \in \mathbb{Z}$, and $B_v \in \mathbb{Z}_{\ge 0}$, we have $m_g \in \{-d_v, \dots, 0, 1\} \subseteq \mathbb{Z}$ and $c_g \in \mathbb{Z}$. Every breakpoint $B_v - t$ has the same denominator as $t$ (since $B_v \in \mathbb{Z}$).
- For $\hat{h}_v(x) = \max(g_v(x), M_v)$ on $[0, B_v]$: each piece of $\hat{h}_v$ inherits either $(m_g, c_g)$ or $(0, M_v)$, both pairs of integers with slope in $[-d_v, 1]$. Any new breakpoint $x_c$ satisfies $m_g x_c + c_g = M_v$ with $m_g \in \{-d_v, \dots, 1\} \setminus \{0\}$ and $M_v, c_g \in \mathbb{Z}$, so $x_c = (M_v - c_g) / m_g \in \mathbb{Q}$ has denominator at most $|m_g| \le d_v < d_v + 1$.
- Appending the piece $(B_v, \infty, 0, M_v)$ adds only the integer breakpoint $B_v$ (if $B_v > 0$), with slope $0$ and intercept $M_v \in \mathbb{Z}$.
- This proves (1), (2), and (3) (note $d_w + 1 \le s_w \le n - 1$ for every $w \in V(T_v)$ since $r \notin V(T_v)$).
- For (4): $h_v(x)$ is the maximum revenue of a subset of $E(\widetilde{T}_v)$, so $0 \le h_v(x) \le W_v$. On the final piece $(B_v, \infty, 0, M_v)$, $|c| = M_v \le W_v$. On any bounded piece $(a, b, m, c)$ with $0 \le a < b \le B_v$, left-continuity gives $h_v(b) = m b + c \in [0, W_v]$; since $|m| \le \max(d_v, 1)$ (and $m = 0$ if $d_v = 0$), we get $|c| = |h_v(b) - m b| \le W_v + d_v B_v \le (n - 1) W_v$ (as $B_v \le W_v$ and $d_v \le n - 2$). $\square$

---

## 4. Optimal Integer Price Recovery and Polynomial Running Time

**Optimal price recovery.** During the bottom-up pass, store for each node $v$ the integer maximizer $y_M(v) \in \{0\} \cup \mathrm{NC}(R_v) \subseteq \mathbb{Z} \cap [0, B_{\max}]$ attaining $M_v = R_v(y_M(v))$, and store with each segment $(a, b, m, c)$ of $h_v$ a witness rule for an optimal price $y^*(x)$ of $v$ given $p(u_v) = x$:
- If the segment came from $h_v(x) = M_v$ (including $(B_v, \infty)$), record `const` with $y^*(x) = y_M(v)$.
- If the segment came from $x + G_v(B_v - x)$ on a flat piece of $G_v$ with constant value $f_v(y_0)$ (for an integer $y_0 \in \{0\} \cup \mathrm{NC}(R_v) \cap [0, a_G]$), record `const` with $y^*(x) = y_0$. Note that for every $x$ in this segment, $B_v - x \ge a_G \ge y_0$, so $x + y_0 \le B_v$ and the edge $u_v v$ plus $E(T_v)$ yield exact revenue $x + y_0 + R_v(y_0) = x + f_v(y_0) = h_v(x)$.
- If the segment came from $x + G_v(B_v - x)$ on a rising piece of $G_v$ (following $f_v$), record `match` with $y^*(x) = B_v - x \ge 0$. Then $x + y^*(x) = B_v$, yielding exact revenue $B_v + R_v(B_v - x) = x + f_v(B_v - x) = h_v(x)$.
- For a leaf $v$ with $B_v > 0$, record `match` ($B_v - x$) on $[0, B_v]$ and `const` ($0$) on $(B_v, \infty)$.

In a top-down pass from $r$, set $p(r) = y_M(r) \in \mathbb{Z} \cap [0, B_{\max}]$. For each child $c \in C(u)$ in BFS order, locate the unique segment $(a, b, m, c_0)$ of $h_c$ containing $x = p(u)$ (using left-continuity: the first segment with $b = \infty$ or $x \le b$) and set $p(c) = y^*(x)$. By induction, $p(v) \in \mathbb{Z} \cap [0, B_{\max}]$ for all $v \in V$ (since $y_M(v), y_0 \in \mathbb{Z} \cap [0, B_{\max}]$, and for `match` segments $0 \le x \le B_v$ gives $B_v - x \in \mathbb{Z} \cap [0, B_v]$), and the total revenue equals $R_r(p(r)) = M_r = \mathrm{OPT}(T)$.

**Running time and bit complexity.** At each non-leaf node $v \in V$:
1. Build $R_v = \sum_{c \in C(v)} h_c$ by an event sweep: initialize $(m_0, c_0) = \sum_{c \in C(v)} (m_{c,0}, c_{c,0})$, emit an event $(t, \Delta m, \Delta c)$ at each finite breakpoint $t$ of each $h_c$, sort events by $t$, and sweep left to right merging equal timestamps. By Lemma 3, the total number of events is at most $6 n^2$, so sorting takes $O(n^2 \log n)$ comparisons and the sweep takes $O(n^2)$ arithmetic operations.
2. Compute $M_v$ and an integer maximizer $y_M(v) \in \{0\} \cup \mathrm{NC}(R_v)$ by scanning the $O(n^2)$ segments of $R_v$ (explicitly evaluating only $y = 0$ and left endpoints of non-convex drops / concave kinks, or updating on strict `>` since by Claim A(i) the final maximizer lies in $\{0\} \cup \mathrm{NC}(R_v)$).
3. If $v \ne r$, compute $G_v$, reflect to $g_v$, take $\max(g_v, M_v)$, append $(B_v, \infty, 0, M_v)$, and merge adjacent identical segments/rules. Each step is a single linear pass over $O(n^2)$ segments.
4. By Lemma 4, every integer appearing in the algorithm has absolute value at most $O(n W)$ (hence bit-length $O(L + \log n)$), and every rational breakpoint has denominator at most $n - 1$ (hence numerator at most $(n - 1) B_{\max}$ and bit-length $O(L + \log n)$). Intermediate evaluations $m_R a + c_R$ have denominator at most $n - 1$ and numerator of bit-length $O(L + \log n)$.

(Note on storing $y_0$ in step 3: during the left-to-right scan building $G_v$, maintain the running maximum `cur` and its argmax `cur_y` by updating `cur_y` whenever a strict new record is reached at $a$ or at the right endpoint $b$ of a rising piece. Whenever a flat piece is actually emitted, Claim A(ii) guarantees that the recorded `cur_y` belongs to $\{0\} \cup \mathrm{NC}(R_v) \subseteq \mathbb{Z}$ and `cur` $\in \mathbb{Z}$: specifically, if a rising piece ended at a convex breakpoint $b$ and continued rising on the next piece, `cur_y` is overwritten further right before any flat piece begins; thus every emitted flat piece inherits an integer `cur_y` $\in [0, a]$ and integer `cur`.)

Summing over all $n$ nodes, the DP performs $O(n^3 \log n)$ exact arithmetic operations and comparisons on integers/rationals of bit-length $O(L + \log n)$. Top-down price recovery performs a linear scan over each $h_v$ ($O(n^3)$ total, or $O(n \log n)$ with binary search). Hence the total bit complexity is $O(n^3 \log n \cdot \mathsf{M}(L + \log n))$, which is polynomial in the binary encoding length of $(T, \{B_e\}_{e \in E})$ (and strongly polynomial, $O(n^3 \log n)$ operations, in the real-RAM model). This completes the proof of Theorem 1. $\square$

---

## 5. Remarks

**Remark 1 (Parallel edges / multi-trees).** In standard graph theory and in §6.2 of Chalermsook–Kintali–Lipton–Nanongkai (*"graphs of degree at most two, i.e., when it consists of paths and cycles"*), trees are simple graphs. When the paper uses parallel edges in Theorem 4.1 (p. 7), it states so explicitly. Note that on a *multigraph* path where step $d \ge 1$ has two parallel edges with budgets $(W_{d-1} + 100, 2 W_{d-1} + 100)$ (starting from a single edge of budget $10$, where $W_{d-1}$ is the right-most breakpoint of the previous DP curve), the exact DP curve grows exponentially in segment count ($5, 9, 15, 27, 53, 101, 201, 393, 785, 1553, 3105$ segments at $d = 1, \dots, 11$; verified in `verify.py`). Thus Lemma 2 depends crucially on simplicity ($t = 1$ edge per parent–child pair), and the parallel-edge ("multi-tree") variant is outside Theorem 1.

**Remark 2 (Why the natural LP / half-integrality intuition aligns).** For any fixed active forest $F \subseteq E(T)$, the price LP $\max \sum_{uv \in F} (p(u) + p(v))$ subject to $p(u) + p(v) \le B_{uv}$, $p \ge 0$, is totally unimodular because $T$ is bipartite, so every instance on a tree with integer budgets admits an integral optimal pricing. Theorem 1 shows that one can optimize over all $2^{n-1}$ subsets $F \subseteq E(T)$ simultaneously in $O(n^3 \log n)$ time because the convex envelope $G_v$ never creates new non-convex breakpoints.
