# Proof: Sharp Complexity Dichotomy for $\Pi_s^3(5, c)$ at $c_5^* = \frac{11 - \sqrt{21}}{25}$

## Theorem Statement

Define the irrational constant
$$c_5^* := \frac{11 - \sqrt{21}}{25} \approx 0.2566969722\ldots, \qquad r^* := \frac{6 - \sqrt{21}}{5} \approx 0.2834848610\ldots$$
Note that $c_5^*$ is the smaller root of $25c^2 - 22c + 4 = 0$, $r^*$ is the smaller root of $5r^2 - 12r + 3 = 0$, and the exact identities
$$c_5^* = \frac{(1 - r^*)^2}{2} = r^* - \frac{(r^*)^2}{3}, \qquad \frac{2}{9} < \frac{1}{4} < c_5^* < \frac{4}{9}$$
hold in $\mathbb{Q}(\sqrt{21})$ (since $4.58257 < \sqrt{21} < 4.58258$, giving $0.2566968 < c_5^* < 0.2566972$ and $0.283484 < r^* < 0.283486$).

**Theorem 1 (Sharp dichotomy for $k = 5$).**
1. For every fixed real $c \in [0, c_5^*)$, the problem $\Pi_s^3(5, c)$ is $\mathrm{NP}$-complete.
2. For every fixed real $c \in (c_5^*, 1]$, the problem $\Pi_s^3(5, c)$ belongs to deterministic $\mathrm{P}$ (running time $n^{O_c(1)}$).

*(We also prove Proposition 2 below: for every fixed $k \ge 5$, $\Pi_s^3(k, c)$ is $\mathrm{NP}$-complete for all $c \in [0, c_k^*)$ where $c_k^* > \frac{(k-3)(k-4)}{(k-2)^2}$, and Remark 3 notes $\Pi_s^3(k, c) \in \mathrm{P}$ for $c > \frac{(k-3)^2}{(k-1)(k-2)}$. The single boundary point $c = c_5^*$ and the $k \ge 6$ gap $[c_k^*, \frac{(k-3)^2}{(k-1)(k-2)}]$ are left open.)*

---

## Preliminaries and Notation

For a $3$-graph $H = (V, E)$ on $n = |V|$ vertices:
- The *link graph* of $v \in V$ is $G(v) = (V \setminus \{v\}, \{\{u, w\} : \{v, u, w\} \in E(H)\})$, so $e(G(v)) = d_H(v) \ge \delta_1(H)$.
- The *shadow (clique) graph* is $G_3(H) = (V, \{\{u, w\} : \exists e \in E(H) \text{ with } u, w \in e\})$. By Remark 1.7 of Szymańska (2013), $\chi : V \to \{1, \dots, k\}$ is a strong $k$-coloring of $H$ iff $\chi$ is a proper vertex $k$-coloring of $G_3(H)$.
- For a vertex subset $S \subseteq V$ and graph $G$, $G[S]$ denotes the induced subgraph, $e(G)$ the number of edges, $t(G)$ the number of triangles ($K_3$ subgraphs), $d_S(x) = |N_G(x) \cap S|$, and $e(G[X, Y])$ the number of edges with one endpoint in $X$ and one in $Y$.
- For real numbers $z_1, \dots, z_t$, write $e_2(z_1, \dots, z_t) := \sum_{1 \le p < q \le t} z_p z_q = \frac{1}{2}\bigl((\sum z_p)^2 - \sum z_p^2\bigr)$. By Cauchy–Schwarz, $e_2(z_1, \dots, z_t) \le \frac{t - 1}{2t}\bigl(\sum_{p=1}^t z_p\bigr)^2$ (so $\le \frac{1}{4} S^2$ for $t = 2$, $\le \frac{1}{3} S^2$ for $t = 3$, and $\le \frac{3}{8} S^2$ for $t = 4$, where $S = \sum z_p$).

---

## Part 1: $\mathrm{NP}$-Completeness for $c \in [0, c_k^*)$ (Including $k = 5$)

**Proposition 2.** For every integer $k \ge 5$, let $a_k^*$ be the unique positive root of
$$(2k^2 - 12k + 15)\,a^2 - (k - 6)\,a - 1 = 0,$$
and set $c_k^* := (k - 3)(k - 4)(a_k^*)^2$. Then $c_k^* > \frac{(k-3)(k-4)}{(k-2)^2}$, and for every real $c \in [0, c_k^*)$, $\Pi_s^3(k, c)$ is $\mathrm{NP}$-complete. In particular, for $k = 5$, $5a^2 + a - 1 = 0$ gives $a_5^* = \frac{\sqrt{21} - 1}{10}$ and $c_5^* = 2(a_5^*)^2 = \frac{11 - \sqrt{21}}{25}$.

*Proof.* Clearly $\Pi_s^3(k, c) \in \mathrm{NP}$: a coloring $\chi : V(H) \to \{1, \dots, k\}$ is verified in $O(|E(H)|)$ time.

Let $b_k^* := \frac{1 - (k-3)a_k^*}{3}$. Note that at $a = \frac{1}{k-2}$, we have $b = \frac{1}{3(k-2)} > 0$ and $(k-3)a + 3b = 1$, while
$$(2k^2 - 12k + 15)\frac{1}{(k-2)^2} - \frac{k-6}{k-2} - 1 = \frac{(2k^2 - 12k + 15) - (k-6)(k-2) - (k-2)^2}{(k-2)^2} = \frac{-1}{(k-2)^2} < 0.$$
Since the quadratic $Q_k(a) = (2k^2 - 12k + 15)a^2 - (k-6)a - 1$ has positive leading coefficient (at $k \ge 5$, $2k^2 - 12k + 15 \ge 5 > 0$) and $Q_k(0) = -1 < 0$, its unique positive root satisfies $a_k^* > \frac{1}{k-2}$, so $c_k^* = (k-3)(k-4)(a_k^*)^2 > \frac{(k-3)(k-4)}{(k-2)^2}$.

Also verify $b_k^* > 0$: at $a = \frac{1}{k-3}$,
$$Q_k\!\left(\tfrac{1}{k-3}\right) = \frac{2k^2 - 12k + 15 - (k-6)(k-3) - (k-3)^2}{(k-3)^2} = \frac{3(k-4)}{(k-3)^2} > 0,$$
so $\frac{1}{k-2} < a_k^* < \frac{1}{k-3}$ and therefore $b_k^* > 0$. Moreover, $Q_k(a_k^*) = 0$ is algebraically identical to
$$3(k-4)(a_k^*)^2 = 3(k-4)a_k^*(1 - (k-3)a_k^*) + (1 - (k-3)a_k^*)^2,$$
i.e., substituting $1 - (k-3)a_k^* = 3b_k^*$,
$$(k-3)(k-4)(a_k^*)^2 = (k-4)(k-5)(a_k^*)^2 + 6(k-4)a_k^* b_k^* + 6(b_k^*)^2 = c_k^*.$$
Furthermore, for the third degree expression below,
$$\bigl[(k-3)(k-4)(a_k^*)^2 + 4(k-3)a_k^* b_k^* + 2(b_k^*)^2\bigr] - c_k^* = 4(k-3)a_k^* b_k^* + 2(b_k^*)^2 > 0.$$
(For $k = 5$, $b_5^* = \frac{6 - \sqrt{21}}{15}$, and $a_5^* - b_5^* = \frac{\sqrt{21} - 3}{6} > 0$.)

Now fix any real $c \in [0, c_k^*)$. By continuity of the three degree polynomials
$$f_V(a) := (k-3)(k-4)a^2, \qquad f_B(a) := (k-4)(k-5)a^2 + 6(k-4)ab + 6b^2, \qquad f_A(a) := (k-3)(k-4)a^2 + 4(k-3)ab + 2b^2$$
(with $b = \frac{1 - (k-3)a}{3}$) at $a = a_k^*$, there exist fixed positive integers $p_a, p_b, q$ satisfying $(k-3)p_a + 3p_b = q$ such that
$$\mu := \min\bigl\{f_V(p_a/q),\; f_B(p_a/q),\; f_A(p_a/q)\bigr\} > c.$$
Choose a fixed integer $C \ge 1$ large enough that $\mu \cdot C^2 \ge c \cdot \bigl(C + \frac{1}{q}\bigr)^2$, i.e., $\mu \cdot q^2 C^2 \ge c(qC + 1)^2$.

Given an arbitrary simple graph $G = (V_0, E)$ with $n = |V_0| \ge 1$ (an instance of the $\mathrm{NP}$-complete graph `3-COLORING` problem), construct a $3$-graph $H' = (V', E')$ as follows. Set $t := C n \ge 1$, $m_B := p_a t \ge 1$, $m_A := p_b t \ge 1$. Let $V'$ be the disjoint union of $V_0$, three sets $A_1, A_2, A_3$ of size $m_A$ each, and $k - 3$ sets $B_1, \dots, B_{k-3}$ of size $m_B$ each. Thus
$$N := |V'| = q t + n = (qC + 1)n.$$
Include in $E'$ three disjoint families of $3$-element subsets:
1. *(Backbone triples)* Every $\{x, y, z\}$ with $x, y, z$ chosen from three distinct sets among $\{A_1, A_2, A_3, B_1, \dots, B_{k-3}\}$.
2. *(Palette-restriction triples)* Every $\{v, x, y\}$ with $v \in V_0$, $x \in B_i$, and $y \in B_j$ ($1 \le i < j \le k - 3$).
3. *(Edge triples)* Every $\{u, v, x\}$ with $uv \in E(G)$ and $x \in B_1 \cup \dots \cup B_{k-3}$.

Clearly $|V'| = O_{k,c}(n)$ and $|E'| \le \binom{N}{3} = O_{k,c}(n^3)$, so $H'$ is constructed in polynomial time.

**Minimum vertex degree.** Every vertex lies in at least the following number of triples:
- For $v \in V_0$ (Type 2): $\binom{k-3}{2} m_B^2 = \frac{1}{2} f_V(p_a/q) q^2 t^2 \ge \frac{1}{2} \mu q^2 t^2$.
- For $x \in B_j$ (Type 1): $\binom{k-4}{2} m_B^2 + 3(k-4) m_A m_B + 3 m_A^2 = \frac{1}{2} f_B(p_a/q) q^2 t^2 \ge \frac{1}{2} \mu q^2 t^2$.
- For $x \in A_i$ (Type 1): $\binom{k-3}{2} m_B^2 + 2(k-3) m_A m_B + m_A^2 = \frac{1}{2} f_A(p_a/q) q^2 t^2 \ge \frac{1}{2} \mu q^2 t^2$.

On the other hand,
$$c\binom{N-1}{2} < \frac{c}{2} N^2 = \frac{c}{2}(qC + 1)^2 n^2 \le \frac{\mu}{2} q^2 C^2 n^2 = \frac{\mu}{2} q^2 t^2 \le \delta_1(H').$$
Thus $H'$ is a valid instance of $\Pi_s^3(k, c)$.

**Correctness.**
- *($G$ is $3$-colorable $\implies \chi_s(H') \le k$):* Given a proper $3$-coloring $\phi : V_0 \to \{1, 2, 3\}$, assign color $i$ to $A_i$ ($i = 1, 2, 3$), color $3 + j$ to $B_j$ ($j = 1, \dots, k - 3$), and color $\phi(v)$ to each $v \in V_0$. Every Type 1 triple meets three distinct parts, hence gets three distinct colors. Every Type 2 triple meets $V_0$ (color in $\{1, 2, 3\}$) and two distinct $B_i, B_j$ (distinct colors in $\{4, \dots, k\}$). Every Type 3 triple meets an edge $uv \in E(G)$ (distinct colors in $\{1, 2, 3\}$) and some $B_j$ (color in $\{4, \dots, k\}$). Thus this is a strong $k$-coloring of $H'$.
- *($\chi_s(H') \le k \implies G$ is $3$-colorable):* Let $\chi : V' \to \{1, \dots, k\}$ be a strong $k$-coloring of $H'$. Fix one representative $a_i \in A_i$ ($i = 1, 2, 3$) and $b_j \in B_j$ ($j = 1, \dots, k - 3$), which exist since $m_A, m_B \ge 1$. Since $k \ge 5$, any two of these $k$ representatives lie together with a third representative in a Type 1 triple, so they receive $k$ distinct colors; by permuting colors, assume $\chi(a_i) = i$ and $\chi(b_j) = 3 + j$. For any vertex $x \in A_i$ (resp. $x \in B_j$), every other part has a representative, and pairing $x$ with any two of the other $k - 1$ representatives forms a Type 1 triple, so $\chi(x)$ differs from all $k - 1$ other colors; hence $A_i$ is monochromatic of color $i$ and $B_j$ is monochromatic of color $3 + j$. Now for any $v \in V_0$ and any $j \in \{1, \dots, k - 3\}$, since $k - 3 \ge 2$ there exists $i \in \{1, \dots, k - 3\} \setminus \{j\}$, and $\{v, b_i, b_j\}$ is a Type 2 triple, forcing $\chi(v) \ne 3 + j$. Hence $\chi(v) \in \{1, 2, 3\}$ for all $v \in V_0$. Finally, for every $uv \in E(G)$, $\{u, v, b_1\}$ is a Type 3 triple, so $\chi(u) \ne \chi(v)$. Thus $\chi|_{V_0}$ is a proper $3$-coloring of $G$. $\blacksquare$

*(For $k = 6$, $15a^2 - 1 = 0$ gives $c_6^* = 6/15 = 2/5 = 0.4 > 3/8 = 0.375$.)*

---

## Part 2: Deterministic Polynomial-Time Algorithm for $k = 5$ and $c \in (c_5^*, 1]$

Fix any real $c \in (c_5^*, 1]$. Set
$$\eta := c - c_5^* > 0, \qquad \varepsilon := \min\!\left\{\frac{\eta}{2},\; \frac{1}{10000}\right\} > 0, \qquad \delta := \left(\frac{\varepsilon}{1000}\right)^8 > 0.$$
Notice $c' := c - \varepsilon \ge c_5^* + \eta/2 > c_5^* - \frac{1}{10000} > \frac{25659}{100000}$ and $c > c_5^* > \frac{25669}{100000} > \frac{1}{4}$. (Also $\delta \le 10^{-56}$, $\beta := 3\sqrt{\delta}$, and $\gamma := \beta^{1/4} = 3^{1/4}\delta^{1/8} \le \frac{2\varepsilon}{1000}$, since $3 < 16$.)

### Lemma 1 (Core Continuous Inequality for $k = 5$)

Let $I_X, I_Y$ be nonempty (not necessarily disjoint) subsets of $\{1, 2, 3, 4, 5\}$. Let $x_i > 0$ ($i \in I_X$), $y_j > 0$ ($j \in I_Y$), and $r_m \ge 0$ ($m \in \{1, \dots, 5\}$) satisfy (setting $x_i = 0$ for $i \notin I_X$ and $y_j = 0$ for $j \notin I_Y$)
$$a + b + r = 1, \qquad a := \sum_{i=1}^5 x_i, \quad b := \sum_{j=1}^5 y_j, \quad r := \sum_{m=1}^5 r_m.$$
Then it is **impossible** that all three of the following hold simultaneously:
1. $2 \sum_{i \ne j} x_i y_j \ge c'$;
2. for every $i \in I_X$, $\;2\Bigl(\sum_{j \in I_Y \setminus \{i\}} y_j(r - r_i - r_j) + e_2(r_m : m \ne i)\Bigr) \ge c'$;
3. for every $j \in I_Y$, $\;2\Bigl(\sum_{i \in I_X \setminus \{j\}} x_i(r - r_j - r_i) + e_2(r_m : m \ne j)\Bigr) \ge c'$.

*Proof.* Assume for contradiction that (1)–(3) hold. By symmetry between $X$ and $Y$, assume without loss of generality that $a \le b$.

**Step 1 (Upper bound on $r$).** From (1), $c' \le 2 \sum_{i \ne j} x_i y_j \le 2ab \le \frac{1}{2}(a + b)^2 = \frac{1}{2}(1 - r)^2$. Thus $(1 - r)^2 \ge 2c' > \frac{51318}{100000} > \left(\frac{7163}{10000}\right)^2$, so
$$r \le r_{\max} := \frac{2837}{10000} = 0.2837.$$

**Step 2 (Lower bound on $r$ and upper bound on $r_j$ for $j \in I_Y$).** Fix any $j \in I_Y$ and set $u := r - r_j \in [0, r]$. Since $a \le b$ and $a + b = 1 - r \le 1 - u$, we have $a \le \frac{1 - u}{2}$. Dropping the non-positive terms $-x_i r_i$ and $-x_j r$ in (3) and applying $e_2(r_m : m \ne j) \le \frac{3}{8} u^2$ (four terms) gives
$$c' \le 2\Bigl(a u + \frac{3}{8} u^2\Bigr) \le 2\Bigl(\frac{1 - u}{2} u + \frac{3}{8} u^2\Bigr) = u - \frac{u^2}{4}.$$
The function $u \mapsto u - \frac{u^2}{4}$ is strictly increasing on $[0, 2]$, and at $u_{\min} := \frac{2755}{10000} = 0.2755$ we have $u_{\min} - \frac{u_{\min}^2}{4} = 0.2565249375 < \frac{25659}{100000} < c'$. Hence $u > u_{\min}$, which yields
$$r > r_{\min} := 0.2755 \qquad \text{and} \qquad r_j = r - u < r_{\max} - r_{\min} = \frac{82}{10000} = 0.0082 \quad (\forall j \in I_Y).$$

**Step 3 (Bounds on $a, b$, on $r_i$ for $i \in I_X$, and on $x_i$ for $i \in I_X \cap I_Y$).**
- Since $a \le b$ and $a + b = 1 - r < 1 - r_{\min} = 0.7245$, we have $a \le a_{\max} := \frac{0.7245}{2} = 0.36225$. Also $c' \le 2ab \le 2a(0.7245 - a)$. Since $a \mapsto 2a(0.7245 - a)$ is strictly increasing on $[0, 0.36225]$ and equals $2(0.308)(0.4165) = 0.256564 < \frac{25659}{100000} < c'$ at $a_{\min} := 0.308$, we obtain
  $$0.308 < a \le 0.36225 \qquad \text{and} \qquad b = (1 - r) - a < 0.7245 - 0.308 = 0.4165 =: b_{\max}.$$
- For any $i \in I_X$, setting $u := r - r_i \le r_{\max} - r_i$, inequality (2) yields $c' \le 2(b_{\max} u + \frac{3}{8} u^2)$. If $r_i \ge r_{i,\max} := 0.036$, then $u \le 0.2477$, giving $2(0.4165 \cdot 0.2477 + \frac{3}{8} \cdot 0.2477^2) = 0.2523505675 < \frac{25659}{100000} < c'$, impossible. Hence
  $$r_i < 0.036 \quad (\forall i \in I_X).$$
- For any shared color $i \in I_X \cap I_Y$, inequality (3) drops $x_i$ from $\sum_{i' \in I_X \setminus \{i\}} x_{i'}$ and yields $c' \le 2((a_{\max} - x_i) r_{\max} + \frac{3}{8} r_{\max}^2)$. If $x_i \ge x_{\mathrm{sh}} := 0.017$, the right-hand side is $2((0.36225 - 0.017)(0.2837) + \frac{3}{8}(0.2837)^2) = 0.2562591175 < \frac{25659}{100000} < c'$, impossible. Hence
  $$x_i < 0.017 \quad (\forall i \in I_X \cap I_Y).$$

**Step 4 (Case analysis on $f := 5 - |I_X \cup I_Y|$).** Let $U := I_X \cup I_Y$ and $F := \{1, \dots, 5\} \setminus U$, so $|F| = f \in \{0, 1, 2, 3, 4\}$. (Since $I_X, I_Y \ne \emptyset$, $|U| \ge 1$ and $f \le 4$.) Let $r_U := \sum_{m \in U} r_m$. Note $|I_Y| \ge 1$, every $j \in I_Y$ has $r_j < 0.0082$, and every $i \in I_X \setminus I_Y$ has $r_i < 0.036$.

- **$f = 0$ ($|U| = 5$):** Since $|I_X \setminus I_Y| \le 4$ and $|I_Y| \ge 1$, $r = r_U < 0.0082 + 4(0.036) = 0.1522 < 0.2755 = r_{\min}$, contradiction.
- **$f = 1$ ($|U| = 4$, $F = \{m_0\}$):** Pick any $j \in I_Y$, and set $t := \sum_{m \in U \setminus \{j\}} r_m$. Since $|U \setminus \{j\}| = 3$ and every color in $U$ has $r_m < 0.036$, we have $t \le 3(0.036) = 0.108$. Now $r_{m_0} \le r - t$, and $e_2(r_m : m \ne j) \le r_{m_0} t + \frac{1}{3} t^2 \le (r - t)t + \frac{1}{3} t^2 = r t - \frac{2}{3} t^2$ (using the 3-term Cauchy–Schwarz bound on $U \setminus \{j\}$). Since $t \le 0.108 < \frac{3}{4} r_{\min} \le \frac{3}{4} r$, the quadratic $t \mapsto rt - \frac{2}{3}t^2$ is strictly increasing on $[0, 0.108]$, so
  $$e_2(r_m : m \ne j) \le r_{\max}(0.108) - \tfrac{2}{3}(0.108)^2 = 0.0228636.$$
  Then (3) gives $c' \le 2(a_{\max} r_{\max} + 0.0228636) = 0.25126785 < \frac{25659}{100000} < c'$, contradiction.
- **$f = 2$ ($|U| = 3$, $F = \{f_1, f_2\}$):** Let $s := r_{f_1} + r_{f_2}$. Since $|I_Y| \ge 1$ and $|U| = 3$, we have $|I_X \setminus I_Y| \in \{0, 1, 2\}$.
  - *Subcase $|I_X \setminus I_Y| = 0$ ($I_X \subseteq I_Y$, $|I_Y| = 3$):* Pick any $j \in I_Y$ and set $t := \sum_{m \in I_Y \setminus \{j\}} r_m < 2(0.0082) = 0.0164$. Since $s \le r_{\max} - t$,
    $$e_2(r_m : m \ne j) \le s t + \tfrac{1}{2} t^2 + \tfrac{1}{4} s^2 \le (r_{\max} - t)t + \tfrac{1}{2} t^2 + \tfrac{1}{4}(r_{\max} - t)^2 = \tfrac{1}{4} r_{\max}^2 + \tfrac{1}{2} r_{\max} t - \tfrac{1}{4} t^2 \le \tfrac{1}{4} r_{\max}^2 + \tfrac{1}{2} r_{\max} t + \tfrac{1}{4} t^2.$$
    At $t = 0.0164$, this is $\le 0.0225150025$, so (3) gives $c' \le 2(a_{\max} r_{\max} + 0.0225150025) = 0.250570655 < \frac{25659}{100000} < c'$, contradiction.
  - *Subcase $|I_X \setminus I_Y| = 1$ (write $I_X \setminus I_Y = \{i_1\}$, $|I_Y| = 2$, $|I_X \cap I_Y| \le 2$):* Pick any $j \in I_Y$, set $t := \sum_{m \in I_Y \setminus \{j\}} r_m < 0.0082$, and set $S := t + s \le r_{\max} - r_{i_1}$. In (3),
    $$\sum_{i \in I_X \setminus \{j\}} x_i(r - r_j - r_i) + e_2(r_m : m \ne j) \le a(S + r_{i_1}) - x_{i_1} r_{i_1} + r_{i_1} S + e_2(r_m : m \notin \{j, i_1\})$$
    $$= (a + r_{i_1}) S + (a - x_{i_1}) r_{i_1} + e_2(r_m : m \notin \{j, i_1\}) \le a r_{\max} + r_{i_1}(r_{\max} - x_{i_1} - r_{i_1}) + e_2(r_m : m \notin \{j, i_1\}).$$
    By Step 3, $x_{i_1} = a - \sum_{i \in I_X \cap I_Y} x_i > 0.308 - 2(0.017) = 0.274$, so $r_{i_1}(r_{\max} - x_{i_1} - r_{i_1}) \le 0.036(0.2837 - 0.274) = 0.0003492$. Bounding $e_2(r_m : m \notin \{j, i_1\}) \le \frac{1}{4} r_{\max}^2 + \frac{1}{2} r_{\max} t + \frac{1}{4} t^2$ with $t < 0.0082$ gives $\le 0.0213014025$. Hence (3) yields
    $$c' \le 2(a_{\max} r_{\max} + 0.0213014025 + 0.0003492) = 0.248841855 < \tfrac{25659}{100000} < c',$$
    contradiction.
  - *Subcase $|I_X \setminus I_Y| = 2$ (so $I_X = \{i_1, i_2\}$ and $I_Y = \{j_0\}$ are disjoint):* Let $u := \min(r_{i_1}, r_{i_2})$, $U_0 := \max(r_{i_1}, r_{i_2})$, so $0 \le u \le U_0 < 0.036$. Set $S := s + u + U_0 = r - r_{j_0} \le r_{\max}$. In (3) for $j = j_0$, using $x_{i_1} r_{i_1} + x_{i_2} r_{i_2} \ge a u$ and $e_2(r_{f_1}, r_{f_2}) \le \frac{1}{4} s^2 = \frac{1}{4}(S - u - U_0)^2$, we get
    $$\tfrac{1}{2} c' \le a_{\max}(S - u) + u U_0 + (u + U_0)(S - u - U_0) + \tfrac{1}{4}(S - u - U_0)^2.$$
    Call the right-hand side $g(u, U_0, S)$. Its partial derivative with respect to $u$ is
    $$\frac{\partial g}{\partial u} = -a_{\max} + \frac{S}{2} - \frac{3}{2} u - \frac{1}{2} U_0 \le \frac{r_{\max}}{2} - a_{\max} < 0,$$
    so $g(u, U_0, S) \le g(0, U_0, S) = a_{\max} S + \frac{1}{4} S^2 + \frac{1}{2} S U_0 - \frac{3}{4} U_0^2$. This is strictly increasing in $S$ (derivative $a_{\max} + \frac{1}{2} S + \frac{1}{2} U_0 > 0$), so $g(0, U_0, S) \le g(0, U_0, r_{\max})$. Its derivative in $U_0$ is $\frac{1}{2} r_{\max} - \frac{3}{2} U_0 \ge 0$ for all $U_0 \le \frac{1}{3} r_{\max}$ (and $0.036 < \frac{0.2837}{3}$). Plugging in $U_0 = 0.036$ yields
    $$c' \le 2 g(0, 0.036, r_{\max}) = 0.254052695 < \tfrac{25659}{100000} < c',$$
    contradiction.
- **$f = 3$ ($|U| = 2$, say $U = \{1, 2\}$ and $F = \{3, 4, 5\}$):** Set $s := r_3 + r_4 + r_5$.
  - If $I_X \subseteq I_Y$, then Step 3 yields $a = \sum_{i \in I_X} x_i < |I_X|(0.017) \le 0.034 < 0.308 < a$, a contradiction.
  - Otherwise, up to relabeling colors in $U$, either ($I_X = \{1, 2\}$, $I_Y = \{1\}$) or ($I_X = \{1\}$, $I_Y = \{2\}$).
    - If $I_X = \{1, 2\}$ and $I_Y = \{1\}$, set $A := a + r_2$ and $B := b + r_1$. Then $A, B, s \ge 0$, $A + B + s = 1$, and (1) gives $2AB \ge 2ab \ge c'$. Inequality (2) at $i = 2$ gives $c' \le 2(y_1 s + e_2(r_1, r_3, r_4, r_5)) = 2(b s + r_1 s + e_2(r_3, r_4, r_5)) \le 2(B s + \frac{1}{3} s^2)$, and inequality (3) at $j = 1$ gives $c' \le 2(x_2 s + e_2(r_2, r_3, r_4, r_5)) \le 2(a s + r_2 s + \frac{1}{3} s^2) = 2(A s + \frac{1}{3} s^2)$.
    - If $I_X = \{1\}$ and $I_Y = \{2\}$, set $A := a + r_1$ and $B := b + r_2$. Then $A, B, s \ge 0$, $A + B + s = 1$, and (1) gives $2AB \ge 2ab \ge c'$. Inequality (2) at $i = 1$ gives $c' \le 2(b s + r_2 s + e_2(r_3, r_4, r_5)) \le 2(B s + \frac{1}{3} s^2)$, and inequality (3) at $j = 2$ gives $c' \le 2(a s + r_1 s + e_2(r_3, r_4, r_5)) \le 2(A s + \frac{1}{3} s^2)$.
  - In **both** remaining cases, we have $A, B, s \ge 0$ with $A + B + s = 1$, $2AB \ge c'$, and $\min(A, B) s + \frac{1}{3} s^2 \ge \frac{1}{2} c'$. Since $AB \le \left(\frac{1 - s}{2}\right)^2$ and $\min(A, B) \le \frac{1 - s}{2}$,
    $$c' \le \min\!\left\{\frac{(1 - s)^2}{2},\;\; s - \frac{s^2}{3}\right\}.$$
    On $[0, 1]$, $s \mapsto \frac{(1 - s)^2}{2}$ is strictly decreasing (from $\frac{1}{2}$ to $0$) and $s \mapsto s - \frac{s^2}{3}$ is strictly increasing (derivative $1 - \frac{2}{3} s \ge \frac{1}{3} > 0$, from $0$ to $\frac{2}{3}$). Their unique intersection occurs at $s = r^* = \frac{6 - \sqrt{21}}{5}$, where both equal $c_5^* = \frac{11 - \sqrt{21}}{25}$. Hence $c' \le c_5^*$, contradicting $c' \ge c_5^* + \eta/2 > c_5^*$!
- **$f = 4$ ($|U| = 1$):** Then $I_X = I_Y = \{m_1\}$, so $\sum_{i \ne j} x_i y_j = 0 < c'$, contradicting (1).

This exhausts all cases and proves Lemma 1. $\blacksquare$

---

### Lemma 2 (Triangle Supersaturation in Every Shadow Neighborhood)

For every fixed $c \in (c_5^*, 1]$, with $\eta, \varepsilon, \delta$ as above, let $H$ be a $3$-graph on $n \ge n_0(\delta) := \lceil 4 / \delta \rceil$ vertices with $\delta_1(H) \ge c \binom{n-1}{2}$. If $H$ admits a strong $5$-coloring $\chi : V(H) \to \{1, 2, 3, 4, 5\}$ (color classes $C_1, \dots, C_5$), then **every** vertex $v \in V(H)$ satisfies
$$t\bigl(G_3(H)[N_{G_3(H)}(v)]\bigr) \ge \delta n^3.$$

*Proof.* Suppose for contradiction that some $v \in V(H)$ has $t(G_S) < \delta n^3$, where $S := N_{G_3(H)}(v)$, $G_S := G_3(H)[S]$, $R := V(H) \setminus S$, $s := |S|/n$, and $r := |R|/n = 1 - s$.

**Step A (Size bounds on $s$ and $r$).** Since $n \ge 4/\delta$,
$$e(G_S) \ge e(G(v)) \ge c\binom{n-1}{2} = \frac{c}{2}(n^2 - 3n + 2) > \frac{c}{2} n^2 - \frac{3}{2} n \ge \left(\frac{c}{2} - \delta\right) n^2.$$
Since $e(G_S) \le \binom{|S|}{2} \le \frac{1}{2} s^2 n^2$, we have $s^2 \ge c - 2\delta > \frac{1}{4}$, so $s > \frac{1}{2}$ (and $\frac{c}{2} - \delta > \frac{1}{8}$).

For every edge $uw \in E(G_S)$, $|N_S(u) \cap N_S(w)| = d_S(u) + d_S(w) - |N_S(u) \cup N_S(w)| \ge d_S(u) + d_S(w) - |S|$. Summing over all $uw \in E(G_S)$ and applying Cauchy–Schwarz gives
$$3 t(G_S) \ge \sum_{u \in S} d_S(u)^2 - |S| e(G_S) \ge \frac{4 e(G_S)^2}{|S|} - |S| e(G_S) = \frac{e(G_S)}{|S|}\bigl(4 e(G_S) - |S|^2\bigr).$$
Since $t(G_S) < \delta n^3$, $|S| \le n$, and $e(G_S) > \frac{1}{8} n^2$, we get $4 e(G_S) - |S|^2 \le \frac{3\delta n^3 \cdot n}{(1/8) n^2} = 24\delta n^2$, so
$$e(G_S) \le \frac{s^2}{4} n^2 + 6\delta n^2.$$
Comparing with $e(G_S) > (\frac{c}{2} - \delta) n^2$ gives $\frac{s^2}{2} > c - 14\delta > \frac{25659}{100000}$, so $s > 0.7163$ and $r = 1 - s < 0.2837$.

Moreover, for every $x \in S$, every edge $\{u, w\} \in E(G(x))$ either has both endpoints in $S$ (counted in $e(G(x)[S])$), one endpoint in $S$ (necessarily in $N_{G_S}(x)$) and one in $R$ (at most $d_S(x) |R|$), or both endpoints in $R$ (at most $\binom{|R|}{2} \le \frac{1}{2} r^2 n^2$). Summing over $x \in S$ and noting $\sum_{x \in S} e(G(x)[S]) \le 3 t(G_S) < 3\delta n^3$ (each triangle in $G_S$ comes from at most one hyperedge, counted once per vertex of the hyperedge), we get
$$|S|\left(\frac{c}{2} - \delta\right) n^2 \le \sum_{x \in S} e(G(x)) \le 3\delta n^3 + 2 e(G_S) r n + \frac{1}{2}|S| r^2 n^2.$$
Dividing by $\frac{1}{2}|S| n^2 = \frac{1}{2} s n^3$ and substituting $e(G_S) \le (\frac{s^2}{4} + 6\delta) n^2$ yields
$$c - 2\delta \le \frac{6\delta}{s} + \left(s + \frac{24\delta}{s}\right)(1 - s) + (1 - s)^2 = (1 - s) + \frac{6\delta + 24\delta(1 - s)}{s}.$$
Since $s > \frac{1}{2}$ and $1 - s < \frac{1}{2}$, the error term is $< 36\delta < 60\delta$, so $r = 1 - s > c - 62\delta > \frac{1}{4}$.

**Step B (High-minimum-degree cleaned subgraph $G'$).** Define
$$B_1 := \{x \in S : e(G(x)[S]) > \sqrt{\delta}\, n^2\}, \qquad B_2 := \{x \in S : e(G_S[N_S(x)]) > \sqrt{\delta}\, n^2\}.$$
Since $\sum_{x \in S} e(G(x)[S]) \le 3 t(G_S) < 3\delta n^3$ and $\sum_{x \in S} e(G_S[N_S(x)]) = 3 t(G_S) < 3\delta n^3$, we have $|B_1| < 3\sqrt{\delta}\, n$ and $|B_2| < 3\sqrt{\delta}\, n$. Set $S' := S \setminus (B_1 \cup B_2)$, $G' := G_S[S']$, and $m := |S'|$. Then $|S \setminus S'| \le 6\sqrt{\delta}\, n$, so $m \ge (0.7163 - 6\sqrt{\delta}) n > 0.7 n$. Since $m^2 > 0.49 n^2 > \frac{1}{3} n^2$ and $m^3 > 0.343 n^3 > \frac{1}{3} n^3$, recalling $\beta = 3\sqrt{\delta}$, every $x \in S'$ satisfies:
1. $e(G'[N_{G'}(x)]) \le e(G_S[N_S(x)]) \le \sqrt{\delta}\, n^2 \le \beta m^2$, and $t(G') \le t(G_S) < \delta n^3 \le 3\delta m^3$.
2. Since $x \notin B_1$, $(\frac{c}{2} - \delta) n^2 \le e(G(x)) \le \sqrt{\delta}\, n^2 + d_S(x) r n + \frac{1}{2} r^2 n^2$. Since $\sqrt{\delta} + \delta \le 2\sqrt{\delta}$ and $r > \frac{1}{4}$,
   $$\frac{d_S(x)}{n} \ge \frac{c - r^2}{2r} - \frac{2\sqrt{\delta}}{r} \ge \frac{c - r^2}{2r} - 8\sqrt{\delta}.$$
   Because $d_{G'}(x) \ge d_S(x) - 6\sqrt{\delta}\, n$ and $m \le s n = (1 - r) n$ with $1 - r > 0.7$,
   $$\frac{d_{G'}(x)}{m} \ge \frac{c - r^2}{2r(1 - r)} - \frac{14\sqrt{\delta}}{1 - r} \ge \frac{c - r^2}{2r(1 - r)} - 20\sqrt{\delta}.$$
   Since $c > \frac{25669}{100000}$ and $r < 0.2837$, we have
   $$7c - (6r + r^2) > 7(0.25669) - \bigl(6(0.2837) + 0.2837^2\bigr) = 1.79683 - 1.78268569 > \frac{14}{1000}.$$
   Since $2r(1 - r) \le \frac{1}{2}$ (so $14 r(1 - r) \le \frac{7}{2}$),
   $$\frac{c - r^2}{2r(1 - r)} - \frac{3}{7} = \frac{7c - 6r - r^2}{14 r(1 - r)} > \frac{14/1000}{7/2} = \frac{4}{1000}.$$
   As $20\sqrt{\delta} < \frac{1}{1000}$ (since $\delta \le 10^{-56}$), every $x \in S'$ satisfies
   $$d_{G'}(x) \ge \delta_0 m, \qquad \delta_0 := \frac{3}{7} + \frac{3}{1000} = \frac{3021}{7000} > 0.431.$$

**Step C (4-line robust bipartition of $G'$).** Fix any vertex $u_0 \in S'$. Since
$$\sum_{v_0 \in N_{G'}(u_0)} |N_{G'}(u_0) \cap N_{G'}(v_0)| = 2 e(G'[N_{G'}(u_0)]) \le 2\beta m^2$$
and $|N_{G'}(u_0)| \ge \delta_0 m > \frac{3}{7} m$, some $v_0 \in N_{G'}(u_0)$ satisfies $|N_{G'}(u_0) \cap N_{G'}(v_0)| \le \frac{2\beta}{\delta_0} m < 5\beta m$. Set
$$X := N_{G'}(v_0), \qquad Y := N_{G'}(u_0), \qquad Z := S' \setminus (X \cup Y).$$
Then $|X| \ge \delta_0 m$, $|Y| \ge \delta_0 m$, $|X \cap Y| < 5\beta m$, $e(G'[X]) \le \beta m^2$, $e(G'[Y]) \le \beta m^2$, and
$$|Z| = m - |X| - |Y| + |X \cap Y| \le (1 - 2\delta_0 + 5\beta) m.$$

We claim that every $z \in Z$ satisfies $\min(d_X(z), d_Y(z)) \le 4\sqrt{\beta}\, m$. Suppose for contradiction that some $z \in Z$ has $|X_1| := d_X(z) > 4\sqrt{\beta}\, m$ and $|Y_1| := d_Y(z) > 4\sqrt{\beta}\, m$, where $X_1 = N_{G'}(z) \cap X$ and $Y_1 = N_{G'}(z) \cap Y$. Since $e(G'[X]) \le \beta m^2$, at most $\sqrt{\beta}\, m$ vertices of $X$ have $d_X(x) > 2\sqrt{\beta}\, m$. Since $e(G'[X_1, Y_1]) \le e(G'[N_{G'}(z)]) \le \beta m^2$ (note: edges in $G'[X_1, Y_1]$ are counted in $e(G'[N_{G'}(z)])$ because $X_1 \cup Y_1 \subseteq N_{G'}(z)$; any vertex in $X_1 \cap Y_1$ gives an edge inside $N_{G'}(z)$ too, and counting ordered pairs $(x, y) \in X_1 \times Y_1$ with $xy \in E(G')$ gives at most $2 e(G'[N_{G'}(z)]) \le 2\beta m^2$, so at most $2\sqrt{\beta}\, m$ vertices of $X_1$ have $d_{Y_1}(x) > \sqrt{\beta}\, m$). Since $|X_1| > 4\sqrt{\beta}\, m > 3\sqrt{\beta}\, m$, there exists $x \in X_1$ with $d_X(x) \le 2\sqrt{\beta}\, m$ and $d_{Y_1}(x) \le \sqrt{\beta}\, m$. Since $S' = X \cup Y \cup Z$,
$$\delta_0 m \le d_{G'}(x) \le d_X(x) + \bigl(|Y| - |Y_1| + d_{Y_1}(x)\bigr) + |Z| \le |Y| - |Y_1| + |Z| + 3\sqrt{\beta}\, m.$$
Using $|Y| + |Z| = m - |X| + |X \cap Y| \le m - |X| + 5\beta m$, we get
$$|X| + |Y_1| \le (1 - \delta_0 + 3\sqrt{\beta} + 5\beta) m.$$
Symmetrically, $|Y| + |X_1| \le (1 - \delta_0 + 3\sqrt{\beta} + 5\beta) m$. Adding these two inequalities gives
$$(|X| + |Y|) + (|X_1| + |Y_1|) \le (2 - 2\delta_0 + 6\sqrt{\beta} + 10\beta) m.$$
On the other hand, $|X| + |Y| = m - |Z| + |X \cap Y| \ge m - |Z|$ and $|X_1| + |Y_1| = d_X(z) + d_Y(z) \ge d_{G'}(z) - |Z| \ge \delta_0 m - |Z|$. Hence $m + \delta_0 m - 2|Z| \le (2 - 2\delta_0 + 6\sqrt{\beta} + 10\beta) m$, so
$$3\delta_0 - 1 - 6\sqrt{\beta} - 10\beta \le \frac{2|Z|}{m} \le 2(1 - 2\delta_0 + 5\beta),$$
which simplifies to $7\delta_0 \le 3 + 6\sqrt{\beta} + 20\beta$. This contradicts $7\delta_0 = 3 + \frac{21}{1000}$ and $6\sqrt{\beta} + 20\beta < \frac{1}{1000}$ (as $\delta \le 10^{-56}$).

Now partition $Z = Z_X \sqcup Z_Y$ by putting $z \in Z_X$ if $d_X(z) \le 4\sqrt{\beta}\, m$, and $z \in Z_Y$ otherwise (so $d_Y(z) \le 4\sqrt{\beta}\, m$). Set
$$X_2 := (X \setminus Y) \cup Z_X, \qquad Y_2 := Y \cup Z_Y,$$
which is a disjoint partition of $S'$. For any edge $z_1 z_2 \in E(G'[Z_X])$, each $z \in Z_X$ has $d_Y(z) \ge \delta_0 m - |Z| - 4\sqrt{\beta}\, m$, while $|Y| = m - |X| - |Z| + |X \cap Y| \le (1 - \delta_0 + 5\beta) m - |Z|$. Therefore
$$|N_Y(z_1) \cap N_Y(z_2)| \ge d_Y(z_1) + d_Y(z_2) - |Y| \ge (3\delta_0 - 1 - 8\sqrt{\beta} - 5\beta) m - |Z| \ge (5\delta_0 - 2 - 8\sqrt{\beta} - 10\beta) m.$$
Since $\delta_0 > 0.431$, we have $5\delta_0 - 2 > 0.155$ and $8\sqrt{\beta} + 10\beta < 0.005$, so every edge in $G'[Z_X]$ lies in at least $0.15 m$ triangles of $G'$. Hence $0.15 m \cdot e(G'[Z_X]) \le 3 t(G') < 9\delta m^3$, so $e(G'[Z_X]) < 60\delta m^2$. Therefore
$$e(G'[X_2]) \le e(G'[X]) + |Z_X| \cdot 4\sqrt{\beta}\, m + e(G'[Z_X]) \le (\beta + 4\sqrt{\beta} + 60\delta) m^2 \le 5\sqrt{\beta}\, m^2.$$
Symmetrically, $e(G'[Y_2]) \le 5\sqrt{\beta}\, m^2$. (Note $|X_2|, |Y_2| \ge (\delta_0 - 5\beta) m > 0.42 m > 0.29 n$.)

**Step D (Degree cleanup and application of Lemma 1).** Recall $\gamma = \beta^{1/4} = 3^{1/4} \delta^{1/8} \le \frac{2\varepsilon}{1000}$. Delete from $X_2$ all vertices with $d_{X_2}(x) > \gamma m$ (since $\sum_{x \in X_2} d_{X_2}(x) = 2 e(G'[X_2]) \le 10\sqrt{\beta}\, m^2$, at most $10\frac{\sqrt{\beta}}{\gamma} m = 10\gamma m$ vertices are deleted) to obtain $X_3$. Similarly delete at most $10\gamma m$ vertices from $Y_2$ with $d_{Y_2}(y) > \gamma m$ to obtain $Y_3$. Finally, remove any color class $X_3 \cap C_i$ or $Y_3 \cap C_j$ of size $< 4\sqrt{\delta}\, n$ (at most $10 \cdot 4\sqrt{\delta}\, n = 40\sqrt{\delta}\, n \le \gamma n$ vertices total) to obtain $X_4 \subseteq X_3$, $Y_4 \subseteq Y_3$, and set $R_4 := V(H) \setminus (X_4 \cup Y_4)$.

Notice $|S \setminus (X_4 \cup Y_4)| \le 6\sqrt{\delta}\, n + 20\gamma m + 40\sqrt{\delta}\, n \le 22\gamma n$ (as $46\sqrt{\delta} \le \gamma$). Also $|X_4|, |Y_4| \ge 0.29 n - 11\gamma n > 0$, so the active color sets $I_X := \{i : X_4 \cap C_i \ne \emptyset\}$ and $I_Y := \{j : Y_4 \cap C_j \ne \emptyset\}$ are both nonempty. Define $x_i := |X_4 \cap C_i|/n$, $y_j := |Y_4 \cap C_j|/n$, $r_m := |R_4 \cap C_m|/n$. Clearly $\sum x_i + \sum y_j + \sum r_m = 1$.

- *Check Lemma 1 (1):* Every edge of $G_S$ either crosses between $X_4$ and $Y_4$ (joining distinct colors, at most $\sum_{i \ne j} |X_4 \cap C_i||Y_4 \cap C_j|$ edges), lies inside $X_4$ or $Y_4$ (at most $e(G'[X_2]) + e(G'[Y_2]) \le 10\sqrt{\beta}\, n^2$ edges), or touches $S \setminus (X_4 \cup Y_4)$ (at most $22\gamma n^2$ edges). Thus
  $$\left(\frac{c}{2} - \delta\right) n^2 \le e(G_S) \le \sum_{i \ne j} |X_4 \cap C_i||Y_4 \cap C_j| + (22\gamma + 10\sqrt{\beta}) n^2.$$
  Dividing by $n^2/2$ and using $2\delta + 20\sqrt{\beta} \le 2\gamma$ and $46\gamma \le \frac{92\varepsilon}{1000} < \varepsilon$, we get $2 \sum_{i \ne j} x_i y_j \ge c - \varepsilon = c'$.
- *Check Lemma 1 (2) and (3):* For any $i \in I_X$, $|X_4 \cap C_i| \ge 4\sqrt{\delta}\, n > 3\sqrt{\delta}\, n > |B_1|$, so there exists $x \in (X_4 \cap C_i) \setminus B_1$. Since $x \notin B_1$, $e(G(x)[S]) \le \sqrt{\delta}\, n^2$; since $x \in X_3$, $d_{X_4}(x) \le d_{X_2}(x) \le \gamma m \le \gamma n$. Every edge $\{u, w\} \in E(G(x))$ either: (a) has both endpoints in $S$ ($\le \sqrt{\delta}\, n^2$); (b) has one endpoint in $X_4$ (necessarily in $N_{X_4}(x)$) and one in $R_4$ ($\le \gamma n^2$); (c) has one endpoint in $S \setminus (X_4 \cup Y_4)$ and one in $R_4$ ($\le 22\gamma n^2$); (d) has one endpoint in $Y_4 \cap C_j$ ($j \in I_Y \setminus \{i\}$) and one in $R_4 \setminus (C_i \cup C_j)$ ($\le \sum_{j \in I_Y \setminus \{i\}} |Y_4 \cap C_j| \cdot (|R_4| - |R_4 \cap C_i| - |R_4 \cap C_j|)$); or (e) has both endpoints in $R_4 \setminus C_i$ ($\le e_2(|R_4 \cap C_m| : m \ne i)$). Dividing by $n^2/2$ and noting $2\delta + 2\sqrt{\delta} + 46\gamma \le 48\gamma \le \frac{96\varepsilon}{1000} < \varepsilon$, we obtain Lemma 1 (2). The proof of Lemma 1 (3) is completely symmetric.

This contradicts Lemma 1, completing the proof of Lemma 2. $\blacksquare$

---

### Deterministic Polynomial-Time Algorithm (Proof of Theorem 1, Part 2)

Fix $c \in (c_5^*, 1]$, and let $\eta, \varepsilon, \delta, n_0(\delta)$ be as above. Given a $3$-graph $H = (V, E)$ on $n = |V|$ vertices with $\delta_1(H) \ge c \binom{n-1}{2}$:

1. **Small inputs ($n < n_0(\delta)$):** Since $n_0(\delta) = O_c(1)$, check all $5^n = O_c(1)$ colorings $\chi : V \to \{1, \dots, 5\}$ by brute force and return the answer.
2. **Construct $G_3(H)$ and triangle hitting set $K$:** Compute the shadow graph $G_3(H)$ in $O(n^3)$ time. Let $\mathcal{T}$ be the family of all triangles ($3$-element cliques) in $G_3(H)$, so $|\mathcal{T}| \le \binom{n}{3} < \frac{1}{6} n^3$. For each $v \in V$, compute $\mathcal{T}_v := \{T \in \mathcal{T} : T \subseteq N_{G_3(H)}(v)\}$ in $O(n^4)$ total time. If any $v \in V$ satisfies $|\mathcal{T}_v| < \delta n^3$, immediately return **NO** (valid by Lemma 2).
   Otherwise, run the deterministic greedy hitting-set loop (Lemma 4.1 of Szymańska 2013): initialize $U := V$ and $\mathcal{D} := \emptyset$. While $U \ne \emptyset$, select $T \in \mathcal{T}$ maximizing $|\{v \in U : T \in \mathcal{T}_v\}|$, add $T$ to $\mathcal{D}$, and replace $U$ by $U \setminus \{v \in U : T \in \mathcal{T}_v\}$. At each step,
   $$\sum_{T \in \mathcal{T}} |\{v \in U : T \in \mathcal{T}_v\}| = \sum_{v \in U} |\mathcal{T}_v| \ge |U| \cdot \delta n^3 > 6\delta |\mathcal{T}| |U|,$$
   so the chosen $T$ removes at least a $6\delta$-fraction of $U$. Hence after $t \le \lfloor \frac{\ln n}{6\delta} \rfloor + 1$ steps, $|U| \le n(1 - 6\delta)^t \le n e^{-6\delta t} < 1$, so $U = \emptyset$. Set $K := \bigcup_{T \in \mathcal{D}} T$; then $|K| \le 3t = O_c(\log n)$.
3. **Enumerate proper $5$-colorings of $G_3(H)[K]$ and solve `2-SAT`:** For each proper vertex $5$-coloring $f : K \to \{1, \dots, 5\}$ of the **induced shadow graph** $G_3(H)[K]$ (at most $5^{|K|} \le 5^{3t} = n^{O_c(1)}$ colorings):
   - For each $v \in V \setminus K$, let $S(v) := \{1, \dots, 5\} \setminus \{f(u) : u \in K,\; \{v, u\} \in E(G_3(H))\}$. Because $v$ is hit by some triangle $T_v = \{u_1, u_2, u_3\} \in \mathcal{D}$ with $T_v \subseteq K \cap N_{G_3(H)}(v)$, and $f$ is a proper coloring of $G_3(H)[K]$, the colors $f(u_1), f(u_2), f(u_3)$ are pairwise distinct; hence $|S(v)| \le 5 - 3 = 2$.
   - If any $v \in V \setminus K$ has $S(v) = \emptyset$, continue to the next $f$.
   - Otherwise, construct the `2-SAT` formula $\phi(f)$ on Boolean variables $\{x_{v, j} : v \in V \setminus K,\; j \in S(v)\}$ (representing "$\chi(v) = j$"):
     - If $S(v) = \{p\}$, add the unit clause $(x_{v, p})$.
     - If $S(v) = \{p, q\}$ ($p \ne q$), add $(x_{v, p} \lor x_{v, q})$ and $(\neg x_{v, p} \lor \neg x_{v, q})$.
     - For every edge $\{u, w\} \in E(G_3(H))$ with $u, w \in V \setminus K$ and every $j \in S(u) \cap S(w)$, add $(\neg x_{u, j} \lor \neg x_{w, j})$.
   - Test satisfiability of $\phi(f)$ in linear time $O(n^2)$ (Aspvall–Plass–Tarjan 1979). If $\phi(f)$ is satisfiable, return **YES**.
4. If no $f$ produces a satisfiable $\phi(f)$, return **NO**.

**Correctness.**
- *Soundness:* If the algorithm returns **YES** on some $f$ and satisfying assignment of $\phi(f)$, define $\chi(u) = f(u)$ for $u \in K$ and $\chi(v) = j$ for the unique $j \in S(v)$ with $x_{v, j} = \mathrm{true}$ for $v \in V \setminus K$. No edge of $G_3(H)$ inside $K$ is monochromatic ($f$ is proper on $G_3(H)[K]$), no edge between $K$ and $V \setminus K$ is monochromatic (definition of $S(v)$), and no edge inside $V \setminus K$ is monochromatic (edge clauses of $\phi(f)$). Thus $\chi$ is a proper $5$-coloring of $G_3(H)$, i.e., a strong $5$-coloring of $H$.
- *Completeness:* If $H$ has a strong $5$-coloring $\chi : V \to \{1, \dots, 5\}$, then $\chi$ is a proper $5$-coloring of $G_3(H)$. By Lemma 2, Step 2 does not reject early and produces $K$. In Step 3, $f := \chi|_K$ is a proper $5$-coloring of $G_3(H)[K]$, every $v \in V \setminus K$ satisfies $\chi(v) \in S(v)$ (so $S(v) \ne \emptyset$), and setting $x_{v, j} := [\chi(v) = j]$ satisfies every clause of $\phi(f)$. Hence the algorithm returns **YES**.

**Running time.** Building $G_3(H)$, computing $\mathcal{T}_v$, and running the greedy hitting-set loop take $O(n^4 + t n^4) = O_c(n^4 \log n)$ time. Enumerating $f$ and solving $\phi(f)$ takes $O(5^{3t} \cdot n^2) = O_c(n^{2 + \frac{\ln 5}{2\delta}})$ time. Total time is deterministic polynomial in $n$. $\blacksquare$

---

## Remark 3 (Improved Turán Upper Bound for General $k \ge 5$)

For any $k \ge 5$ and any strongly $k$-colorable $3$-graph $H$, each link graph $G(v)$ is $(k - 1)$-colorable on its $d_{G_3(H)}(v)$ non-isolated vertices. By Turán's theorem,
$$c\binom{n-1}{2} \le e(G(v)) \le \frac{k - 2}{2(k - 1)} d_{G_3(H)}(v)^2 \implies \delta(G_3(H)) \ge \sqrt{\frac{k - 1}{k - 2}\, c}\cdot(n - 1) - O(1).$$
Combining with Edwards's threshold $\delta(G_3(H)) > \frac{k - 3}{k - 2} n$ (Theorem 1.2 of Szymańska 2013) gives $\Pi_s^3(k, c) \in \mathrm{P}$ for every $c > \frac{(k-3)^2}{(k-1)(k-2)} = \frac{k-2}{k-1}\bigl(\frac{k-3}{k-2}\bigr)^2$ (e.g., $c > 1/3$ for $k = 5$, $c > 9/20 = 0.45$ for $k = 6$), strictly improving $\bigl(\frac{k-3}{k-2}\bigr)^2$. Closing $[c_k^*, \frac{(k-3)^2}{(k-1)(k-2)}]$ for $k \ge 6$ and deciding $c = c_5^*$ remain open.
