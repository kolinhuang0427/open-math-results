# `Connected Grundy Coloring` is $\mathsf{NP}$-Complete for $k = 6$ Colors (`arXiv:1407.5336v1`, §5)

Resolves the **$k = 6$** case of the open problem in Édouard Bonnet, Florent Foucaud, Eun Jung Kim, and Florian Sikora, *"Complexity of Grundy coloring and its variants"*, `arXiv:1407.5336v1` (*COCOON 2015*; *Discrete Applied Mathematics* **243** (2018), pp. 99–114), `conclusions.tex` L19:

> "Regarding $\mathrm{Connected Grundy Coloring}$, we showed that it remains $\mathsf{NP}$-complete even for $k=7$. As $\mathrm{Connected Grundy Coloring}$ is polynomial-time solvable for $k\leqslant 3$, its complexity status for $k=4,5,6$ remains open."

*(Note: the cases $k = 4$ and $k = 5$ remain open and are not addressed here.)*

---

## Theorem

**Theorem.** $\mathrm{Connected Grundy Coloring}$ is $\mathsf{NP}$-complete for $k = 6$ (on simple connected graphs).

---

## Proof

Membership in $\mathsf{NP}$ is immediate: a connected vertex ordering $\sigma = (v_1, \dots, v_{|V|})$ of $G$ can be verified in polynomial time by checking that each $v_i$ ($i \ge 2$) has a neighbor in $\{v_1, \dots, v_{i-1}\}$, running first-fit greedy coloring along $\sigma$, and verifying that some vertex receives color $\ge 6$. (Note also that any connected prefix ordering of $G$ assigning color $6$ to some vertex can be extended arbitrarily to a full connected ordering of $G$ when $G$ is connected, without altering the colors of previously colored vertices.)

For $\mathsf{NP}$-hardness, we reduce from **$\mathrm{3-SAT 3-OCC}$** (Papadimitriou 1994, cited in `arXiv:1407.5336v1` `negative.tex` L408): given a $3$-CNF formula $\phi$ with variables $X = \{x_0, \dots, x_{n-1}\}$ ($n \ge 1$) and clauses $\mathcal{C} = \{C_0, \dots, C_{m-1}\}$ ($m \ge 1$) such that each variable occurs in at most $3$ clauses and never always with the same polarity (so each literal occurs in at most $2$ clauses), decide whether $\phi$ is satisfiable.

*(Note: $1$-, $2$-, or $3$-literal clauses are handled identically; we assume repeated literals within any single clause are removed beforehand, so each clause $C_j$ consists of $1 \le |C_j| \le 3$ distinct literals and each literal vertex appears in at most $2$ clauses.)*

### 1. Construction of $G_\phi$

We construct a simple connected graph $G_\phi = (V, E)$ with $31 + 2n + 3m + \sum_{j=0}^{m-1} |C_j|$ vertices in polynomial time. (For $m = 1$, $c_{m-1} = c_0$ and there are no $p_{j,a}, p_{j,b}$ vertices for $j \ge 1$.)

1. **Start-lock & variable gadget (LEFT):**
   - A triangle $\{a_1, a_2, a_3\}$ (`a_1a_2, a_2a_3, a_1a_3`), with $a_3$ connected to $u_5$ and to $a_4$, and $a_4$ connected to $v$ (so $\deg(a_1) = \deg(a_2) = \deg(a_4) = 2$, $\deg(a_3) = 4$).
   - For each variable $i \in \{0, \dots, n-1\}$, two literal vertices $x_i, \bar{x}_i$ forming a triangle with $v$ ($vx_i, v\bar{x}_i, x_i\bar{x}_i$).
   - One bridge vertex $a_0$ adjacent to $v$.

2. **Clause chain $P_2$ and degree-$3$ literal copies:**
   - Clause vertices $C_{\mathrm{cl}} := \{c_0, \dots, c_{m-1}\}$ and a sentinel set $S := \{s_1, s_2, s_3\}$. Add all $3m$ edges between $C_{\mathrm{cl}}$ and $S$.
   - For $j = 0$: add vertex $p_{0,b}$ and edges $a_0 p_{0,b},\, p_{0,b} c_0,\, a_0 c_0$.
   - For each $j \in \{1, \dots, m-1\}$: add vertices $p_{j,a}, p_{j,b}$ and edges $c_{j-1} p_{j,a},\, p_{j,a} p_{j,b},\, p_{j,b} c_j,\, p_{j,a} c_j$.
   - For each clause $C_j$ and each $r \in \{0, \dots, |C_j|-1\}$ corresponding to literal $\lambda \in \{x_i, \bar{x}_i\}$: add a private literal-copy vertex $\ell_{j,r}$ with **exactly $3$ neighbors**: $v$, $\lambda$, and $c_j$.

3. **One-way valve $F$ (connecting $c_{m-1}$ to $f_0$):**
   - Add vertices $f_{\mathrm{pre0}}, f_{\mathrm{pre}}, f_a, f_d, f_{d2}, f_b, f_{b2}, f_c, f_0$ with edges:
     - $c_{m-1} f_{\mathrm{pre0}},\, f_{\mathrm{pre0}} f_{\mathrm{pre}}$;
     - $f_{\mathrm{pre}} f_a,\, f_a f_0$;
     - $f_{\mathrm{pre}} f_d,\, f_d f_{d2},\, f_{d2} f_0$;
     - $f_{\mathrm{pre}} f_b,\, f_b f_{b2},\, f_{b2} f_c,\, f_b f_c,\, f_c f_0$.

4. **Target gadget (RIGHT):**
   - Add vertices $e_{1a}, e_{1b}, e_2, e_{3a}, e_{3b}, d_{1u5}, q_{2a}, d_{2u5}, u_1, u_2, u_3, u_4, u_5, t$ with edges:
     - $f_0 e_{1a},\, e_{1a} e_{1b},\, e_{1b} s_1$;
     - $f_0 e_2,\, e_2 s_2$;
     - $f_0 e_{3a},\, e_{3a} e_{3b},\, e_{3b} s_3,\, e_{3a} s_3$;
     - $f_0 u_5,\, f_0 d_{1u5},\, d_{1u5} u_5,\, f_0 q_{2a},\, q_{2a} d_{2u5},\, d_{2u5} u_5$;
     - $f_0 u_1,\, u_1 t$;
     - $s_1 u_2,\, u_2 t$;
     - $s_1 u_3,\, s_2 u_3,\, u_3 t$;
     - $s_1 u_4,\, s_2 u_4,\, s_3 u_4,\, u_4 t$;
     - $u_5 t$.

Clearly $G_\phi$ is simple (no self-loops or parallel edges) and connected. Let $\Gamma_c(G_\phi)$ denote the connected Grundy number of $G_\phi$. We record the exact neighborhoods and degrees of key vertices:
- $\deg(v) = 2 + 2n + \sum_j |C_j|$, and its neighbors are $a_4$ (deg $2$), $a_0$ (deg $3$), all $\ell_{j,r}$ (deg $3$), and all $x_i, \bar{x}_i$ (deg $\le 2 + 2 = 4$, since each literal occurs in at most $2$ clauses).
- Every $c_j$ has neighbors $S = \{s_1, s_2, s_3\}$, plus non-$S$ neighbors all of degree $\le 3$: $a_0$ (deg $3$) or $p_{j,a}$ (deg $3$), $p_{j,b}$ (deg $2$), $p_{j+1,a}$ (deg $3$) or $f_{\mathrm{pre0}}$ (deg $2$), and $|C_j| \le 3$ vertices $\ell_{j,r}$ (deg $3$).
- Non-$C_{\mathrm{cl}}$ neighbors of $S$: $N(s_1) \setminus C_{\mathrm{cl}} = \{e_{1b}(2), u_2(2), u_3(3), u_4(4)\}$; $N(s_2) \setminus C_{\mathrm{cl}} = \{e_2(2), u_3(3), u_4(4)\}$; $N(s_3) \setminus C_{\mathrm{cl}} = \{e_{3a}(3), e_{3b}(2), u_4(4)\}$.
- $N(f_0) = \{f_a(2), f_{d2}(2), f_c(3), e_{1a}(2), e_2(2), e_{3a}(3), u_1(2), d_{1u5}(2), q_{2a}(2), u_5(5)\}$ (every neighbor except $u_5$ has degree $\le 3$).
- $N(t) = \{u_1(2), u_2(2), u_3(3), u_4(4), u_5(5)\}$ (deg $5$).
- $N(u_5) = \{a_3(4), d_{1u5}(2), d_{2u5}(2), f_0, t(5)\}$ (deg $5$).

---

### 2. Completeness ($\phi$ satisfiable $\implies \Gamma_c(G_\phi) \ge 6$)

Let $\tau : X \to \{\mathsf{TRUE}, \mathsf{FALSE}\}$ satisfy $\phi$. Define the connected ordering $\sigma$ of all vertices of $G_\phi$ as follows (recording the color assigned by first-fit to each vertex):
1. $a_1 (1),\, a_2 (2),\, a_3 (3),\, a_4 (1),\, v (2)$.
2. For each $i \in \{0, \dots, n-1\}$: if $\tau(x_i) = \mathsf{TRUE}$, order $x_i (1),\, \bar{x}_i (3)$; otherwise order $\bar{x}_i (1),\, x_i (3)$.
3. For each clause $C_j$ and each $r$ with literal $\lambda$: order $\ell_{j,r}$ (connected via $v$): it receives color $3$ if $\tau(\lambda) = \mathsf{TRUE}$ (neighbors $v(2), \lambda(1)$), and color $1$ if $\tau(\lambda) = \mathsf{FALSE}$ (neighbors $v(2), \lambda(3)$).
4. Order $a_0 (1)$ (neighbor $v(2)$).
5. For $j = 0$: order $p_{0,b} (2)$ (neighbor $a_0(1)$), then $c_0$. Its colored neighbors are $a_0(1), p_{0,b}(2)$, and $\{\ell_{0,r}\}$, which contain only colors in $\{1, 3\}$ and include at least one $3$ (since $\tau$ satisfies $C_0$). Thus $c_0$ receives color $4$.
6. For $j = 1, \dots, m-1$: order $p_{j,a} (1)$ (neighbor $c_{j-1}(4)$), $p_{j,b} (2)$ (neighbor $p_{j,a}(1)$), then $c_j$. Its colored neighbors are $p_{j,a}(1), p_{j,b}(2)$, and $\{\ell_{j,r}\} \subseteq \{1, 3\}$ containing at least one $3$. Thus $c_j$ receives color $4$.
7. Valve: $f_{\mathrm{pre0}} (1),\, f_{\mathrm{pre}} (2),\, f_a (1),\, f_d (1),\, f_{d2} (2),\, f_b (1),\, f_{b2} (2),\, f_c (3),\, f_0 (4)$ (at $f_0$, colored neighbors are $f_a(1), f_{d2}(2), f_c(3)$).
8. Right gadget:
   - $e_{1a} (1),\, e_{1b} (2),\, s_1 (1)$ (at $s_1$, colored neighbors are $e_{1b}(2)$ and all $c_j(4)$);
   - $e_2 (1),\, s_2 (2)$ (at $s_2$, colored neighbors are $e_2(1)$ and all $c_j(4)$);
   - $e_{3a} (1),\, e_{3b} (2),\, s_3 (3)$ (at $s_3$, colored neighbors are $e_{3a}(1), e_{3b}(2)$, and all $c_j(4)$);
   - $u_2 (2)$ (neighbor $s_1(1)$), $u_3 (3)$ (neighbors $s_1(1), s_2(2)$), $u_4 (4)$ (neighbors $s_1(1), s_2(2), s_3(3)$), $u_1 (1)$ (neighbor $f_0(4)$);
   - $d_{1u5} (1)$ (neighbor $f_0(4)$), $q_{2a} (1)$ (neighbor $f_0(4)$), $d_{2u5} (2)$ (neighbor $q_{2a}(1)$), $u_5 (5)$ (neighbors $d_{1u5}(1), d_{2u5}(2), a_3(3), f_0(4)$);
   - $t (6)$ (neighbors $u_1(1), u_2(2), u_3(3), u_4(4), u_5(5)$).

Every vertex has an earlier neighbor, all vertices of $G_\phi$ are included, and $t$ receives color $6$. Hence $\Gamma_c(G_\phi) \ge 6$. $\square$

---

### 3. Soundness ($\Gamma_c(G_\phi) \ge 6 \implies \phi$ satisfiable)

Fix a connected vertex ordering $\sigma$ of $G_\phi$ whose first-fit coloring $\varphi$ assigns color $6$ to some vertex $w^*$. For any vertex $u$, $\varphi(u) \le \deg(u) + 1$, and if $\varphi(u) = c$, then $u$ has earlier neighbors of all colors $1, \dots, c-1$ (each of degree at least its color). Write $x \prec y$ if $x$ precedes $y$ in $\sigma$.

#### Claim 1 (Only $t$ or $u_5$ can receive color $6$)
We have $w^* \in \{t, u_5\}$.

*Proof.* Every vertex outside $\{v, f_0, t, u_5\} \cup S \cup C_{\mathrm{cl}}$ has degree $\le 4$, so receives color $\le 5$. We rule out the remaining vertices:
- **$v$:** Every neighbor of $v$ has degree $\le 4$. When $v$ is still uncolored, each neighbor $x_i$ (or $\bar{x}_i$) has at most $\deg(x_i) - 1 \le 3$ already-colored neighbors, so $\varphi(x_i) \le 4$; similarly $a_4, a_0, \ell_{j,r}$ have degree $\le 3$. Thus $\varphi(v) \le 5$.
- **$f_0$:** Every neighbor of $f_0$ except $u_5$ has degree $\le 3$. Suppose $u_5 \prec f_0$. Removing $\{f_0, u_5\}$ isolates the two components $D_1 := \{d_{1u5}\}$ and $D_2 := \{q_{2a}, d_{2u5}\}$ from the rest of $G_\phi$ (which contains $\{a_3, t\}$). If $v_1 \notin D_1 \cup D_2$, then neither $d_{1u5}$ nor $d_{2u5}$ can precede $u_5$ while $f_0$ is uncolored, so $u_5$ has at most $2$ colored neighbors ($a_3, t$) and $\varphi(u_5) \le 3$. If $v_1 \in D_r$ for some $r \in \{1, 2\}$, then neither $\{a_3, t\}$ nor the other component $D_{3-r}$ can precede $u_5$ while $f_0$ is uncolored, so $u_5$ has at most $1$ colored neighbor (from $D_r$) and $\varphi(u_5) \le 2 \le 3$. Thus every neighbor of $f_0$ colored before $f_0$ receives color $\le 3$, so **$\varphi(f_0) \le 4$** (and $f_0 \neq w^*$).
- **Key property of $S = \{s_1, s_2, s_3\}$:** *No two vertices $s_\alpha, s_\beta \in S$ can receive distinct colors $p < q$ with $p, q \ge 4$.* Suppose $\varphi(s_\alpha) = p < q = \varphi(s_\beta)$ with $p, q \ge 4$. Then $s_\beta$ has an earlier neighbor $z$ with $\varphi(z) = p$. We cannot have $z \in C_{\mathrm{cl}}$ because every $c_j \in C_{\mathrm{cl}}$ is adjacent to $s_\alpha$ (color $p$): whichever of $z, s_\alpha$ comes later sees color $p$ in its neighborhood and cannot receive color $p$. Hence $z \in N(s_\beta) \setminus C_{\mathrm{cl}}$ and $\deg(z) \ge p \ge 4$, which forces $z = u_4$ and $p = 4$. Since $u_4 \prec s_\beta$ and $N(u_4) = \{s_\alpha, s_\beta, s_\gamma, t\}$, the three vertices $\{s_\alpha, s_\gamma, t\}$ must all precede $u_4$ and receive colors $\{1, 2, 3\}$, contradicting $\varphi(s_\alpha) = 4$.
- **$C_{\mathrm{cl}}$:** For any $c_j \in C_{\mathrm{cl}}$, every neighbor in $N(c_j) \setminus S$ has degree $\le 3$ (so brings color $\le 3$). By the key property of $S$, the set $S$ contributes at most one distinct color $\ge 4$. Hence $c_j$ sees at most $4$ distinct colors before it, so $\varphi(c_j) \le 5$.
- **$S$:** Suppose some $s_\beta \in S$ receives color $6$; then $s_\beta$ has earlier neighbors $z_4, z_5$ with $\varphi(z_4) = 4$ and $\varphi(z_5) = 5$. Every neighbor in $N(s_\beta) \setminus C_{\mathrm{cl}}$ has degree $\le 4$ (with $u_4$ the unique one of degree $4$); when $s_\beta$ is uncolored, $u_4$ has at most $3$ colored neighbors, so $\varphi(u_4) \le 4$. Hence $z_5 \in C_{\mathrm{cl}}$. Because $N(z_5) \setminus S$ consists solely of vertices of degree $\le 3$, $z_5$ must have an earlier neighbor $s_\alpha \in S \setminus \{s_\beta\}$ with $\varphi(s_\alpha) = 4$. Now $z_4$ cannot lie in $C_{\mathrm{cl}}$ (all vertices of $C_{\mathrm{cl}}$ are adjacent to $s_\alpha = 4$), so $z_4 \in N(s_\beta) \setminus C_{\mathrm{cl}}$ with $\deg(z_4) \ge 4$, forcing $z_4 = u_4$. Since $u_4 \prec s_\beta$ and $\varphi(u_4) = 4$, its three remaining neighbors $\{s_\alpha, s_\gamma, t\}$ must receive colors $\{1, 2, 3\}$, contradicting $\varphi(s_\alpha) = 4$.

Thus $w^* \in \{t, u_5\}$. $\square$

#### Claim 2 (Forced colors on the boundary)
Regardless of whether $w^* = t$ or $w^* = u_5$, we have:
$$\varphi(a_3) = 3, \quad \varphi(f_0) = 4, \quad \varphi(u_4) = 4, \quad \varphi(u_3) = 3, \quad \{\varphi(u_1), \varphi(u_2)\} = \{1, 2\},$$
$$\varphi(s_3) = 3, \quad \{\varphi(s_1), \varphi(s_2)\} = \{1, 2\}, \quad \text{and } a_3, f_0 \prec u_5, \quad s_1, s_2, s_3 \prec u_4 \prec t, \quad s_1, s_2 \prec u_3 \prec t.$$

*Proof.*
- **If $w^* = t$:** The five neighbors $\{u_1(2), u_2(2), u_3(3), u_4(4), u_5(5)\}$ of $t$ precede $t$ and take colors $\{1, 2, 3, 4, 5\}$. By degree bounds, $\varphi(u_5) = 5$, $\varphi(u_4) = 4$, $\varphi(u_3) = 3$, and $\{\varphi(u_1), \varphi(u_2)\} = \{1, 2\}$. Then $u_5$'s remaining four neighbors $\{d_{1u5}(2), d_{2u5}(2), a_3(4), f_0\}$ precede $u_5$ and take $\{1, 2, 3, 4\}$; by degree bounds, $\{\varphi(d_{1u5}), \varphi(d_{2u5})\} = \{1, 2\}$ and $\{\varphi(a_3), \varphi(f_0)\} = \{3, 4\}$. Since $N(a_3) \setminus \{u_5\} = \{a_1(2), a_2(2), a_4(2)\}$ consists of degree-$2$ vertices, $\varphi(a_3) \le 3$ while $u_5$ is uncolored. Hence $\varphi(a_3) = 3$ and $\varphi(f_0) = 4$.
- **If $w^* = u_5$:** The five neighbors $\{d_{1u5}(2), d_{2u5}(2), a_3(4), f_0, t(5)\}$ of $u_5$ precede $u_5$ and take $\{1, 2, 3, 4, 5\}$. By Claim 1, $\varphi(f_0) \le 4$ while $u_5$ is uncolored; and $\varphi(a_3) \le 3$ while $u_5$ is uncolored. Hence $\varphi(t) = 5$, $\varphi(f_0) = 4$, $\varphi(a_3) = 3$, and $\{\varphi(d_{1u5}), \varphi(d_{2u5})\} = \{1, 2\}$. Then $t$'s remaining four neighbors $\{u_1(2), u_2(2), u_3(3), u_4(4)\}$ precede $t$ and take $\{1, 2, 3, 4\}$, forcing $\varphi(u_4) = 4$, $\varphi(u_3) = 3$, and $\{\varphi(u_1), \varphi(u_2)\} = \{1, 2\}$.

In both cases, $u_3, u_4 \prec t$ and $a_3, f_0 \prec u_5$.
- Since $\varphi(u_3) = 3$ and $N(u_3) \setminus \{t\} = \{s_1, s_2\}$, both $s_1, s_2 \prec u_3$ and $\{\varphi(s_1), \varphi(s_2)\} = \{1, 2\}$.
- Since $\varphi(u_4) = 4$ and $N(u_4) \setminus \{t\} = \{s_1, s_2, s_3\}$, we have $s_3 \prec u_4$ and $\varphi(s_3) = 3$. $\square$

*(In particular, $s_1, s_2, s_3$ take colors $\{1, 2, 3\}$ and are all adjacent to every $c_j \in C_{\mathrm{cl}}$, so **no $c_j$ receives color $1$, $2$, or $3$**.)*

#### Claim 3 (Ordering lock: start in $\{a_1, a_2, a_3\}$, valve forces $c_{m-1} \prec f_0$, and $v$ gets color $2$)
1. The first vertex $v_1$ of $\sigma$ lies in $\{a_1, a_2, a_3\}$.
2. Let $s^* \in \{s_1, s_2\}$ be the vertex with $\varphi(s^*) = 2$, and $s^0 \in \{s_1, s_2\}$ the one with $\varphi(s^0) = 1$. Then **$f_0 \prec s^*$ and $f_0 \prec s_3$**.
3. **$c_{m-1} \prec f_0$**.
4. **$a_4 \prec v \prec w$ for every $w \in P_1 \cup L \cup C_{\mathrm{cl}} \cup \{a_0, f_0, s_1, s_2, s_3\}$, with $\varphi(a_4) = 1$ and $\varphi(v) = 2$** (where $P_1 := \{x_i, \bar{x}_i : 0 \le i < n\}$ and $L := \{\ell_{j,r}\}$).

*Proof.*
1. By Claim 2, $\varphi(a_3) = 3$ with $a_3 \prec u_5$. Its three neighbors besides $u_5$ are $a_1, a_2$ (a triangle with $a_3$) and $a_4$ (degree $2$). Thus $a_3$ must have earlier neighbors of colors $1$ and $2$ among $\{a_1, a_2, a_4\}$, so at least one of $a_1, a_2$ precedes $a_3$. Since $a_3$ separates $\{a_1, a_2\}$ from $G_\phi \setminus \{a_1, a_2, a_3\}$, connectedness forces $v_1 \in \{a_1, a_2, a_3\}$.
2. Vertex $s^*$ receives color $2$, so it has an earlier $1$-neighbor in $N(s^*) \subseteq C_{\mathrm{cl}} \cup \{u_2, u_3, u_4, e_{1b}, e_2\}$.
   - No $c_j \in C_{\mathrm{cl}}$ receives color $1$.
   - $\varphi(u_3) = 3$ and $\varphi(u_4) = 4$.
   - If $s^* = s_1$, since $N(u_2) = \{s_1, t\}$ and $u_2 \prec t$ (Claim 2), $u_2$ cannot precede $s_1$ (remember $v_1 \in \{a_1, a_2, a_3\}$, so $u_2 \neq v_1$!).
   - Thus $s^*$'s earlier $1$-neighbor is $e_{1b}$ (if $s^* = s_1$) or $e_2$ (if $s^* = s_2$). Since $s^*$ and $f_0$ separate $\{e_{1a}, e_{1b}\}$ (resp. $\{e_2\}$) from the rest of $G_\phi$ and $v_1 \in \{a_1, a_2, a_3\}$, connectedness forces $f_0 \prec s^*$.
   - Similarly, $s_3$ receives color $3$, so it has earlier $1$- and $2$-neighbors in $N(s_3) = C_{\mathrm{cl}} \cup \{u_4, e_{3a}, e_{3b}\}$. Neither $C_{\mathrm{cl}}$ nor $u_4$ supplies color $1$ or $2$, so both must be $\{e_{3a}, e_{3b}\}$. Since $s_3$ and $f_0$ separate $\{e_{3a}, e_{3b}\}$ from the rest of $G_\phi$, connectedness forces $f_0 \prec s_3$.
3. By Claim 2, $\varphi(f_0) = 4$ with $f_0 \prec u_5$. So $f_0$ has an earlier $3$-neighbor in $N(f_0) \setminus \{u_5\}$. Every vertex in $\{f_a, f_{d2}, e_{1a}, e_2, u_1, d_{1u5}, q_{2a}\}$ has degree $2$ (cannot receive color $3$). Vertex $e_{3a}$ has $N(e_{3a}) = \{f_0, e_{3b}, s_3\}$; since $f_0$ is uncolored and $\varphi(s_3) = 3$, $e_{3a}$ cannot receive color $3$. Hence $f_0$'s earlier $3$-neighbor **must be $f_c$**. Since $\{f_{\mathrm{pre}}, f_0\}$ separates $\{f_a, f_d, f_{d2}, f_b, f_{b2}, f_c\}$ from the rest of $G_\phi$ and $v_1 \in \{a_1, a_2, a_3\}$, connectedness forces $f_{\mathrm{pre}} \prec f_c \prec f_0$. Since $\{c_{m-1}, f_0\}$ separates $f_{\mathrm{pre0}}$ and $\{f_{\mathrm{pre}}, f_a, f_d, f_{d2}, f_b, f_{b2}, f_c\}$ from the rest of $G_\phi$, connectedness forces $c_{m-1} \prec f_{\mathrm{pre0}} \prec f_{\mathrm{pre}} \prec f_0$.
4. By Claim 2 and part (2), we have $f_0 \prec s^* \prec u_3 \prec t$ and $f_0 \prec s_3 \prec u_4 \prec t$ and $f_0 \prec u_5$. In particular, no vertex of $\{u_5, t, s^*, s_3, u_3, u_4\}$ precedes $f_0$. Removing $\{a_4, u_5\}$ disconnects $\{a_1, a_2, a_3\}$ from the rest of $G_\phi$. Since $v_1 \in \{a_1, a_2, a_3\}$ and $f_0 \prec u_5$ while $c_{m-1} \prec f_0$ (part (3)), the first vertex outside $\{a_1, a_2, a_3\}$ to appear in $\sigma$ must be $a_4$ (before $u_5$, and hence before $f_0$ and before all of $P_1 \cup L \cup C_{\mathrm{cl}} \cup \{a_0, s^0, s^*, s_3\}$). Its unique earlier neighbor is $a_3(3)$, so **$\varphi(a_4) = 1$**. Next, removing $\{v, u_5\}$ disconnects $\{a_1, a_2, a_3, a_4\}$ from the rest of $G_\phi$, so the first vertex outside $\{a_1, a_2, a_3, a_4\}$ must be $v$ (before $u_5$ and before all of $P_1 \cup L \cup C_{\mathrm{cl}} \cup \{a_0, f_0, s_1, s_2, s_3\}$). Its unique earlier neighbor is $a_4(1)$, so **$\varphi(v) = 2$**. $\square$

#### Claim 4 (Clause-by-clause induction yields a satisfying assignment)
For every $j \in \{0, 1, \dots, m-1\}$, we have $c_j \prec f_0$ and there exists $r \in \{0, \dots, |C_j|-1\}$ such that $\ell_{j,r} \prec c_j$ and $\varphi(\ell_{j,r}) = 3$.

*Proof.* For any $c_j \prec f_0$, we have $\varphi(c_j) \ge 4$ (since $S$ takes $\{1, 2, 3\}$), so $c_j$ has earlier neighbors of colors $2$ and $3$. By Claim 3(2), neither $s^*$ nor $s_3$ precedes $f_0$, so among $S$ only $s^0$ (color $1$) can precede $c_j$. By Claim 3(4), $v \prec \ell_{j,r}$ with $\varphi(v) = 2$, so **no literal-copy vertex $\ell_{j,r}$ receives color $2$**.

We prove by induction on $j = 0, 1, \dots, m-1$ that $c_j$ is the earliest-colored vertex in $\{c_j, \dots, c_{m-1}\}$, that $c_j \prec f_0$, and that some $\ell_{j,r} \prec c_j$ has $\varphi(\ell_{j,r}) = 3$.
- Let $j^* \in \{j, \dots, m-1\}$ minimize the position of $c_{j^*}$ in $\sigma$. Since $c_{m-1} \prec f_0$ (Claim 3(3)), we have $c_{j^*} \prec f_0$.
- Since all $c_{j'}$ with $j' > j^*$ and $f_0$ are still uncolored when $c_{j^*}$ is colored, the vertex $p_{j^*+1, a}$ (or $f_{\mathrm{pre0}}$ if $j^* = m-1$) is cut off from the colored prefix by $c_{j^*}$ (remember $v_1 \in \{a_1, a_2, a_3\}$), so cannot precede $c_{j^*}$.
- Suppose for contradiction that $j^* > j$. Then $c_{j^*-1}$ is also uncolored when $c_{j^*}$ is colored, so $\{p_{j^*, a}, p_{j^*, b}\}$ is separated from the colored prefix by $c_{j^*}$ and cannot precede $c_{j^*}$. Thus every earlier neighbor of $c_{j^*}$ lies in $\{s^0\} \cup \{\ell_{j^*, r}\}$. None of these receives color $2$ ($\varphi(s^0) = 1$, and $\varphi(\ell_{j^*, r}) \neq 2$), contradicting $\varphi(c_{j^*}) \ge 4$.
- Thus $j^* = j$, so $c_j \prec f_0$ and $c_j \prec c_{j'}$ for all $j' > j$.
- Now inspect the possible earlier $3$-neighbor of $c_j$:
  - $s^0$ has color $1$, and $s^*, s_3$ come after $f_0$.
  - $p_{j+1, a}$ (or $f_{\mathrm{pre0}}$) does not precede $c_j$.
  - If $j = 0$: $N(a_0) \setminus \{c_0\} = \{v, p_{0,b}\}$ and $N(p_{0,b}) = \{a_0, c_0\}$. While $c_0$ is uncolored, $a_0$ precedes $p_{0,b}$, so $a_0$ has unique earlier neighbor $v(2)$ and receives $\varphi(a_0) = 1$; then $p_{0,b}$ has unique earlier neighbor $a_0(1)$ and receives $\varphi(p_{0,b}) = 2$. Neither receives color $3$.
  - If $j \ge 1$: $N(p_{j,a}) \setminus \{c_j\} = \{c_{j-1}, p_{j,b}\}$ and $N(p_{j,b}) = \{p_{j,a}, c_j\}$. While $c_j$ is uncolored, $p_{j,a}$ precedes $p_{j,b}$, so each has at most one earlier neighbor before it, giving $\varphi(p_{j,a}) \le 2$ and $\varphi(p_{j,b}) \le 2$. Neither receives color $3$.
  - Therefore, $c_j$'s earlier $3$-neighbor must be $\ell_{j,r}$ for some $r \in \{0, \dots, |C_j|-1\}$. $\square$

Finally, define $\tau(x_i) := \mathsf{TRUE}$ iff $\varphi(x_i) = 1$. Since $x_i$ and $\bar{x}_i$ are adjacent, they cannot both receive color $1$, so if a literal $\lambda \in \{x_i, \bar{x}_i\}$ satisfies $\varphi(\lambda) = 1$, then $\tau(\lambda) = \mathsf{TRUE}$.

For each clause $C_j$, Claim 4 gives some $\ell_{j,r} \prec c_j$ with $\varphi(\ell_{j,r}) = 3$. Since $N(\ell_{j,r}) = \{v, \lambda, c_j\}$ (where $\lambda$ is the literal represented by $\ell_{j,r}$), $c_j$ is uncolored when $\ell_{j,r}$ is colored, and $\varphi(v) = 2$ (Claim 3(4)), the earlier $1$-neighbor of $\ell_{j,r}$ must be $\lambda$, forcing $\varphi(\lambda) = 1$ and hence $\tau(\lambda) = \mathsf{TRUE}$. Thus $\tau$ satisfies $\phi$. $\square$

---

## Mechanical Verification

Executed via pure stdlib, zero-float script `verify.py` (`.venv/bin/python -B -W error -u targets/bfks-1407.5336-cgc-k6/verify.py`):
- Checks simplicity, connectedness, exact vertex count $31 + 2n + 3m + \sum_j |C_j|$, and exact degree/neighborhood invariants required by Claims 1–3 on $G_\phi$ for diverse `3-SAT 3-OCC` formulas ($m = 1..4$, $n = 1..4$).
- Verifies complete connected Grundy $6$-colorings (completeness) on **4** satisfiable instances: $m=1$ (`(x0)`), $m=2$ (`(x0) ∧ (x0)`), $m=3$ (`(x0 ∨ x1) ∧ (¬x0) ∧ (x1)`), and a genuine 3-SAT 3-OCC formula with $n=4, m=4$ (`(x0 ∨ ¬x1 ∨ x2) ∧ (¬x0 ∨ x1 ∨ x3) ∧ (¬x2 ∨ ¬x3 ∨ x0) ∧ (x1 ∨ ¬x2 ∨ ¬x3)`).
- Exhaustively checks the local forcing lemmas (literal copy $\ell_{j,r}$ when $v=2$, valve degrees, and start-lock $a_4 \to a_3$ giving $\varphi(a_3) \le 2$).
- Independently cross-checked with Z3 during development: on UNSAT `[(x0), (¬x0)]` ($m=2, |V|=41$), **all 9/9** vertices of degree $\ge 5$ (`c0, c1, f_0, s1, s2, s3, t, u5, v`) returned `unsat` for achieving color $6$.
