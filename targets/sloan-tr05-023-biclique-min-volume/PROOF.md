# Proof: Exact Characterization of Minimal-Volume $(r-1)$-Biclique Partitions of $K_r$

Let $r \ge 1$ and let $V = V(K_r)$ be the vertex set of size $r$. A *partition* of $K_r$ into $n$ complete bipartite graphs (bicliques) is a family $\mathcal{G} = \{G_1, \dots, G_n\}$ of pairwise edge-disjoint nonempty complete bipartite subgraphs $G_i = (A_i, B_i)$ ($A_i, B_i \neq \emptyset$, $A_i \cap B_i = \emptyset$) whose edge sets partition $E(K_r)$. By the Graham–Pollak Theorem (1971), $n \ge r - 1$ for every partition of $K_r$.

For a partition $\mathcal{G} = \{G_1, \dots, G_{r-1}\}$ into $r - 1$ bicliques, let $d_{\mathcal{G}}(v) := |\{i \in \{1, \dots, r-1\} : v \in A_i \cup B_i\}|$ be the number of bicliques containing $v$, and let
$$\mathrm{vol}(\mathcal{G}) := \sum_{v \in V} 2^{-d_{\mathcal{G}}(v)}.$$

Define for all $r \ge 1$:
$$V_{\min}(r) := \begin{cases}
(r - 1)\, 2^{-r/2} + 2^{-(r - 1)}, & r \text{ even}, \\[4pt]
\dfrac{3(r - 1)}{2}\, 2^{-(r + 1)/2} + 2^{-(r - 1)}, & r \text{ odd}.
\end{cases}$$

---

## Theorem (Main Characterization)

For every $r \ge 1$:
1. Every partition $\mathcal{G}$ of $K_r$ into $r - 1$ complete bipartite graphs satisfies $\mathrm{vol}(\mathcal{G}) \ge V_{\min}(r)$.
2. For $r = 1$ ($\mathcal{G} = \emptyset$, $\mathrm{vol} = 1$) and $r = 2$ ($\mathcal{G} = \{(\{v_1\}, \{v_2\})\}$, $\mathrm{vol} = 1$), this minimum is achieved uniquely.
3. For every $r \ge 3$, a partition $\mathcal{G}$ of $K_r$ into $r - 1$ complete bipartite graphs achieves $\mathrm{vol}(\mathcal{G}) = V_{\min}(r)$ **if and only if** $\mathcal{G}$ is a **star-tournament partition**: there exist a vertex $u^* \in V$ and an orientation (tournament) $T$ of $K_{V \setminus \{u^*\}}$ that is *almost-regular*, meaning
   $$\deg_T^-(v) \in \left\{\left\lfloor \frac{r - 2}{2} \right\rfloor,\; \left\lceil \frac{r - 2}{2} \right\rceil\right\} \qquad \forall v \in V \setminus \{u^*\},$$
   such that
   $$\mathcal{G} = \Big\{ \big(\{v\},\; N_T^+(v) \cup \{u^*\}\big) \;\Big|\; v \in V \setminus \{u^*\} \Big\},$$
   where $N_T^+(v)$ is the out-neighborhood of $v$ in $T$. (Explicitly, for $r$ even, all $r-1$ vertices in $V \setminus \{u^*\}$ have $d_{\mathcal{G}}(v) = r/2$; for $r$ odd, $(r-1)/2$ vertices have $d_{\mathcal{G}}(v) = (r-1)/2$ and $(r-1)/2$ have $d_{\mathcal{G}}(v) = (r+1)/2$; and in both cases $d_{\mathcal{G}}(u^*) = r - 1$.)
4. Moreover, an almost-regular tournament on $n = r - 1$ vertices exists for every $r \ge 1$, so the bound $V_{\min}(r)$ is tight for every $r \ge 1$.

*(Uniqueness note for $r \ge 4$: in any almost-regular tournament on $r - 1 \ge 3$ vertices, $\deg_T^+(v) \ge \lfloor (r-2)/2 \rfloor \ge 1$, so $|N_T^+(v) \cup \{u^*\}| \ge 2$ for every $v \in V \setminus \{u^*\}$. Thus no biclique in $\mathcal{G}$ is $K_{1,1}$, so $u^*$ and $T$ are uniquely determined by $\mathcal{G}$. For $r = 3$, the single $K_{1,1}$ star allows swapping the center label between $u^*$ and the vertex of out-degree $0$.)*

---

## Proof

The cases $r = 1$ (zero edges, $d = 0$, $\mathrm{vol} = 1 = V_{\min}(1)$) and $r = 2$ (one edge $\{v_1, v_2\}$, single biclique $K_{1,1}$, $d(v_1) = d(v_2) = 1$, $\mathrm{vol} = 1 = V_{\min}(2)$) are immediate. Assume henceforth that $r \ge 3$.

### Step 1: Existence of Almost-Regular Tournaments (Upper Bound Construction)

Let $n = r - 1 \ge 2$ and label $V \setminus \{u^*\} = \mathbb{Z}_n$:
- If $r$ is even, $n = 2t + 1$ ($t \ge 1$) is odd. Direct $i \to i + s \pmod{n}$ for each $i \in \mathbb{Z}_n$ and $s \in \{1, \dots, t\}$. Then $\deg_T^+(i) = \deg_T^-(i) = t = \frac{r-2}{2}$ for all $i \in \mathbb{Z}_n$.
- If $r$ is odd, $n = 2t$ ($t \ge 1$) is even. Direct $i \to i + s \pmod{2t}$ for each $i \in \mathbb{Z}_n$ and $s \in \{1, \dots, t - 1\}$, and for the $t$ antipodal pairs $\{i, i + t\}$ ($0 \le i < t$) direct $i \to i + t$. Then vertices $0, \dots, t - 1$ have $\deg_T^+ = t, \deg_T^- = t - 1 = \frac{r-3}{2}$ and vertices $t, \dots, 2t - 1$ have $\deg_T^+ = t - 1, \deg_T^- = t = \frac{r-1}{2}$.

For the resulting star family $\mathcal{G} = \{G_v\}_{v \in V \setminus \{u^*\}}$, each edge $\{u^*, v\}$ belongs solely to $G_v$, and each edge $\{v, w\}$ in $V \setminus \{u^*\}$ belongs solely to $G_v$ if $v \to w$ in $T$ or to $G_w$ if $w \to v$. Thus $\mathcal{G}$ is an $(r-1)$-biclique partition of $K_r$ with $d_{\mathcal{G}}(u^*) = r - 1$ and $d_{\mathcal{G}}(v) = 1 + \deg_T^-(v)$ for $v \neq u^*$. Summing $2^{-d_{\mathcal{G}}(w)}$ gives $\mathrm{vol}(\mathcal{G}) = V_{\min}(r)$.

### Step 2: Star/Non-Star Structure via Graham–Pollak

Let $\mathcal{G} = \{G_1, \dots, G_{r-1}\}$ be any partition of $K_r$ ($r \ge 3$) into $r - 1$ nonempty bicliques $G_i = (A_i, B_i)$. Call $G_i$ a *star* if $\min(|A_i|, |B_i|) = 1$, and a *non-star* if $|A_i| \ge 2$ and $|B_i| \ge 2$. For each star, designate a singleton part as its *center* (either vertex if $G_i \cong K_{1,1}$).

Let $k$ be the number of stars in $\mathcal{G}$, let $m := (r - 1) - k$ be the number of non-stars $H_1, \dots, H_m$, let $C \subseteq V$ be the set of vertices that serve as the center of at least one star, and let $S := V \setminus C$. Then $|C| \le k$, so $|S| = r - |C| \ge r - k = m + 1$.

**Lemma 1.** *$|S| = m + 1$, $|C| = k$ (distinct star centers), and for every $j \in \{1, \dots, m\}$, both $p_j := |A_j \cap S| \ge 1$ and $q_j := |B_j \cap S| \ge 1$.*

*Proof.* Every edge $\{u, v\} \subseteq S$ has neither endpoint in $C$, so it cannot belong to any star. Hence the pairs $(A_j \cap S, B_j \cap S)$ for $1 \le j \le m$ cover and partition $E(K_S)$. Retaining only those $j$ with $A_j \cap S \neq \emptyset$ and $B_j \cap S \neq \emptyset$ yields a partition of $E(K_S)$ into at most $m$ nonempty bicliques. By the Graham–Pollak Theorem, $E(K_{|S|})$ requires at least $|S| - 1$ bicliques, so $|S| - 1 \le m$. Combined with $|S| \ge m + 1$, we obtain $|S| = m + 1$, which forces $|C| = k$ (no two stars share a center) and forces all $m$ sets $(A_j \cap S, B_j \cap S)$ to be nonempty, i.e., $p_j, q_j \ge 1$. $\square$

### Step 3: Exact Characterization When $m = 0$ (All Bicliques Are Stars)

Suppose $m = 0$, so $k = r - 1$, $|S| = 1$, and $|C| = r - 1$. Write $S = \{u^*\}$, and for each $v \in C = V \setminus \{u^*\}$ let $G_v = (\{v\}, L_v)$ be the unique star centered at $v$.
- Because $u^* \notin C$, every edge $\{u^*, v\}$ ($v \in C$) must lie in $G_v$, so $u^* \in L_v$ for all $v \in C$ and $d_{\mathcal{G}}(u^*) = r - 1$.
- Each edge $\{v, w\} \subseteq C$ lies in either $G_v$ (i.e., $w \in L_v$) or $G_w$ (i.e., $v \in L_w$), defining a tournament $T$ on $C$ with $N_T^+(v) = L_v \setminus \{u^*\}$.
- For each $v \in C$, $v$ lies in $G_v$ and in $G_w$ iff $w \to v$ in $T$, so $d_{\mathcal{G}}(v) = 1 + \deg_T^-(v)$ and $\sum_{v \in C} d_{\mathcal{G}}(v) = (r - 1) + \binom{r-1}{2} = \frac{r(r-1)}{2}$.

For any integers $a < b$ with $b - a \ge 2$, strict discrete convexity gives
$$2^{-(a+1)} + 2^{-(b-1)} < 2^{-a} + 2^{-b} \iff 2^{b-a-1} + 2 < 2^{b-a} + 1 \iff 1 < 2^{b-a-1},$$
which holds since $b - a - 1 \ge 1$. Thus $\sum_{v \in C} 2^{-d_{\mathcal{G}}(v)}$ over integer vectors $(d_{\mathcal{G}}(v))_{v \in C}$ with fixed sum $\frac{r(r-1)}{2}$ is minimized **if and only if** $|d_{\mathcal{G}}(v) - d_{\mathcal{G}}(w)| \le 1$ for all $v, w \in C$, which is equivalent to $T$ being almost-regular and yields $\mathrm{vol}(\mathcal{G}) = V_{\min}(r)$. (Notice at $r = 3$, every biclique on $\le 3$ vertices has $\min(|A_i|, |B_i|) = 1$, so $m = 0$ holds unconditionally.)

### Step 4: Strict Suboptimality of Every Partition with $m \ge 1$ ($r \ge 4$)

Assume $r \ge 4$ and $m \ge 1$. We prove $\mathrm{vol}(\mathcal{G}) > V_{\min}(r)$ strictly. First note the elementary integer chord inequality:

**Lemma 2.** *For every integer $q \ge 0$ and every integer $d \in \mathbb{Z}$,*
$$2^{-d} \ge 2^{-q}\left(1 - \frac{d - q}{2}\right).$$

*Proof.* Multiplying by $2^q$ gives $2^{q - d} \ge 1 - \frac{d - q}{2}$. Let $s = d - q \in \mathbb{Z}$.
- If $s \le 0$, let $n = -s \ge 0$; by induction $2^n \ge 1 + \frac{n}{2}$ (equality at $n = 0$, strict inequality $2 > \frac{3}{2}$ at $n = 1$, and $2^{n+1} \ge 2 + n \ge 1 + \frac{n+1}{2}$ for $n \ge 1$).
- If $s = 1$, both sides equal $\frac{1}{2}$.
- If $s \ge 2$, the left-hand side is $2^{-s} > 0 \ge 1 - \frac{s}{2}$. $\square$

#### Case 4a: $m = r - 1$ ($k = 0$, no stars)

Every biclique $G_j = (A_j, B_j)$ satisfies $a_j := |A_j| \ge 2$ and $b_j := |B_j| \ge 2$, so $(a_j - 1)(b_j - 1) \ge 1$, giving $a_j + b_j \le a_j b_j$. Summing over $j = 1, \dots, r - 1$ yields
$$\sum_{v \in V} d_{\mathcal{G}}(v) = \sum_{j=1}^{r-1} (a_j + b_j) \le \sum_{j=1}^{r-1} a_j b_j = \binom{r}{2}.$$
- If $r = 2t$ ($t \ge 2$), apply Lemma 2 with $q = t - 1$:
  $$\mathrm{vol}(\mathcal{G}) \ge 2^{-(t-1)}\left(2t\left(1 + \frac{t-1}{2}\right) - \frac{1}{2}\binom{2t}{2}\right) = 2^{-(t-1)} \cdot \frac{3t}{2} = 3t \cdot 2^{-t} > (2t - 1)2^{-t} + 2^{-(2t-1)} = V_{\min}(2t),$$
  since $t + 1 > 2^{-(t-1)}$ for all $t \ge 2$.
- If $r = 2t + 1$ ($t \ge 2$), apply Lemma 2 with $q = t$:
  $$\mathrm{vol}(\mathcal{G}) \ge 2^{-t}\left((2t+1)\left(1 + \frac{t}{2}\right) - \frac{1}{2}\binom{2t+1}{2}\right) = (2t + 1) \cdot 2^{-t} > \frac{3t}{2} \cdot 2^{-t} + 2^{-2t} = V_{\min}(2t+1),$$
  since $\frac{t}{2} + 1 > 2^{-t}$ for all $t \ge 2$.

#### Case 4b: $1 \le m \le r - 2$ ($k = r - 1 - m \ge 1$)

By Lemma 1, $|S| = m + 1$, $|C| = k$, and $p_j = |A_j \cap S| \ge 1, q_j = |B_j \cap S| \ge 1$ for all $j = 1, \dots, m$. Write $x_j := |A_j \cap C|$ and $y_j := |B_j \cap C|$. Partition $\{1, \dots, m\} = I_0 \sqcup I_A \sqcup I_B \sqcup I_{00}$ by:
- $I_0 := \{j : x_j \ge 1,\; y_j \ge 1\}$ ($m_0 := |I_0|$),
- $I_A := \{j : x_j \ge 1,\; y_j = 0\}$,
- $I_B := \{j : x_j = 0,\; y_j \ge 1\}$,
- $I_{00} := \{j : x_j = y_j = 0\}$ ($m_{00} := |I_{00}|$).

Let $D_A := \sum_{j \in I_A} x_j + \sum_{j \in I_B} y_j$. Because each $H_j$ is a non-star ($|A_j|, |B_j| \ge 2$):
- For $j \in I_0$: $x_j + y_j - x_j y_j = 1 - (x_j - 1)(y_j - 1) \le 1$, and $p_j y_j + q_j x_j \ge 1 + 1 = 2$.
- For $j \in I_A$: $x_j + y_j - x_j y_j = x_j$, and $|B_j| = q_j \ge 2 \implies p_j y_j + q_j x_j = q_j x_j \ge 2 x_j$.
- For $j \in I_B$: $x_j + y_j - x_j y_j = y_j$, and $|A_j| = p_j \ge 2 \implies p_j y_j + q_j x_j = p_j y_j \ge 2 y_j$.
- For $j \in I_{00}$: $x_j + y_j - x_j y_j = 0$, $p_j \ge 2, q_j \ge 2 \implies (p_j - 1)(q_j - 1) \ge 1$, and $p_j y_j + q_j x_j = 0$.

Now compute exact degree sums on $C$ and $S$:
1. **On $C$:** Each $v \in C$ belongs to its own star $G_v$ ($k$ incidences total), the $\binom{k}{2} - \sum_{j=1}^m x_j y_j$ stars covering $C \times C$ edges not in $\bigcup_j H_j$, and $H_j$ ($x_j + y_j$ incidences). Hence:
   $$\sum_{v \in C} d_{\mathcal{G}}(v) = k + \binom{k}{2} + \sum_{j=1}^m (x_j + y_j - x_j y_j) \le \frac{k(k+1)}{2} + m_0 + D_A.$$
2. **On $S$:** Inside $S$, $\{H_j|_S\}_{j=1}^m$ partitions $E(K_{m+1})$, so $\sum_{j=1}^m (p_j + q_j) = \sum_{j=1}^m p_j q_j + m - \sum_{j=1}^m (p_j - 1)(q_j - 1) \le \frac{(m+1)(m+2)}{2} - 1 - m_{00}$. Across $S \times C$, every edge not in $\bigcup_{j=1}^m H_j$ is covered by a star centered in $C$ (contributing $+1$ to its $S$-endpoint), leaving $k(m+1) - \sum_{j=1}^m (p_j y_j + q_j x_j)$ star incidences on $S$. Hence:
   $$\sum_{u \in S} d_{\mathcal{G}}(u) \le \frac{(m+1)(m+2)}{2} - 1 - m_{00} + k(m+1) - 2 m_0 - 2 D_A.$$

Apply Lemma 2 with $q_C = q$ to every $v \in C$ and $q_S = q + 1$ to every $u \in S$ (for an integer $q \ge 0$ chosen below):
$$\begin{aligned}
2^q\, \mathrm{vol}(\mathcal{G})
&\ge k\left(1 + \frac{q}{2}\right) - \frac{1}{2}\sum_{v \in C} d_{\mathcal{G}}(v) + \frac{1}{2}\left[(m+1)\left(1 + \frac{q+1}{2}\right) - \frac{1}{2}\sum_{u \in S} d_{\mathcal{G}}(u)\right] \\
&\ge k\left(1 + \frac{q}{2}\right) - \frac{k(k+1)}{4} + \frac{m+1}{2}\left(1 + \frac{q+1}{2}\right) - \frac{(m+1)(m+2) - 2 + 2k(m+1)}{8} \\
&\qquad + \underbrace{\left(-\frac{1}{2}(m_0 + D_A) + \frac{1}{4}(m_{00} + 2m_0 + 2D_A)\right)}_{=\, \frac{1}{4} m_{00}\, \ge\, 0}.
\end{aligned}$$
Substituting $k = r - 1 - m$ and dropping $\frac{1}{4} m_{00} \ge 0$ (since $m_0$ and $D_A$ cancel identically!) gives
$$2^q\, \mathrm{vol}(\mathcal{G}) \ge \frac{-m^2 - 2mq + 2mr - 3m + 4qr - 2q - 2r^2 + 8r}{8}.$$
Evaluating this exact polynomial in the three subcases:
- **Subcase $r = 2t$ ($t \ge 2$), $q = t - 1$, $1 \le m \le 2t - 2$:**
  $$2^{t-1} \mathrm{vol}(\mathcal{G}) \ge \frac{-m^2 + (2t - 1)m + 6t + 2}{8} = \frac{(m - 1)(2t - 2 - m) + 8t}{8} \ge t.$$
  Since $t \ge 2$ and $1 \le m \le 2t - 2$, $(m-1)(2t - 2 - m) \ge 0$. Multiplying by $2^{-(t-1)} = 2 \cdot 2^{-t}$ gives
  $$\mathrm{vol}(\mathcal{G}) \ge 2t \cdot 2^{-t} > (2t - 1)2^{-t} + 2^{-(2t-1)} = V_{\min}(2t).$$
- **Subcase $r = 2t + 1$ ($t \ge 2$), $1 \le m \le 2t - 2$, $q = t$:**
  $$2^t \mathrm{vol}(\mathcal{G}) \ge \frac{-m^2 + (2t - 1)m + 10t + 6}{8} = \frac{(m - 1)(2t - 2 - m) + 12t + 4}{8} \ge \frac{3t + 1}{2}.$$
  Multiplying by $2^{-t}$ gives
  $$\mathrm{vol}(\mathcal{G}) \ge \frac{3t}{2} \cdot 2^{-t} + \frac{1}{2} \cdot 2^{-t} > \frac{3t}{2} \cdot 2^{-t} + 2^{-2t} = V_{\min}(2t + 1) \qquad (\text{since } t \ge 2).$$
- **Subcase $r = 2t + 1$ ($t \ge 2$), $m = 2t - 1$ ($k = 1$), $q = t - 1$:**
  $$2^{t-1} \mathrm{vol}(\mathcal{G}) \ge \frac{6t + 2}{8} = \frac{3t + 1}{4}.$$
  Multiplying by $2^{-(t-1)} = 2 \cdot 2^{-t}$ gives
  $$\mathrm{vol}(\mathcal{G}) \ge \frac{3t}{2} \cdot 2^{-t} + \frac{1}{2} \cdot 2^{-t} > \frac{3t}{2} \cdot 2^{-t} + 2^{-2t} = V_{\min}(2t + 1).$$

*(Note: in `verify.py`, the exact algebraic identity linking the unexpanded LHS of the 2-chord bound, the expanded $-m^2 - 2mq + 2mr - 3m + 4qr - 2q - 2r^2 + 8r$ polynomial, and all three subcase polynomials above is checked across all $r = 4..200$, $1 \le m \le r - 2$.)*

Thus no partition with $m \ge 1$ can achieve $V_{\min}(r)$ for any $r \ge 4$. Together with Steps 1–3, this completes the characterization for all $r \ge 1$. $\blacksquare$
