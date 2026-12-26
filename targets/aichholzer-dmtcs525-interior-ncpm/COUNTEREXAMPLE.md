# Disproof of Conjecture 1 (Aichholzer et al., *DMTCS* 12:1, 2010)

**Theorem.** *For every integer $n \ge 4$, there exists a set $V_n \subset \mathbb{Z}^2$ of $2n$ points in general position, with $k = 2n - 3$ points strictly in the interior of $\operatorname{conv}(V_n)$ (so $k \ge n - 2$), and a subgraph $H_n$ of the complete geometric graph $G_n$ on $V_n$ having $|E(H_n)| = k + 1 = 2n - 2$ edges, such that $G_n - H_n$ contains no non-crossing perfect matching.*

---

## 1. Explicit Construction

Fix any integer $n \ge 4$, and set $m := 2n - 2$ (so $m$ is even and $m \ge 6$). Define $V_n := C \cup \{x, y\} \subset \mathbb{Z}^2$, where $C = \{C_0, C_1, \dots, C_{m-1}\}$ and:
$$C_j := \bigl(2j,\; 4j(m - 1 - j)\bigr) \quad \text{for } j \in \{0, 1, \dots, m - 1\},$$
$$x := (m - 1,\; 4m - 7), \qquad y := (m - 1,\; 4m^2 + 1).$$
Clearly all $2n = m + 2$ points are pairwise distinct (the $x$-coordinates of $C_0, \dots, C_{m-1}$ are the distinct even integers $0, 2, \dots, 2(m-1)$, while $x$ and $y$ have odd $x$-coordinate $m - 1$ and distinct $y$-coordinates since $4m^2 + 1 - (4m - 7) = 4m^2 - 4m + 8 = 4m(m - 1) + 8 > 0$).

Let $G_n$ be the complete geometric graph on $V_n$, and let $H_n$ be the $m$-edge cycle
$$E(H_n) := \{C_j C_{j+1} : j \in \{0, 1, \dots, m - 1\}\}$$
(with indices taken modulo $m$). Then $|E(H_n)| = m = 2n - 2$.

---

## 2. Orientation Identities

For $p, q, r \in \mathbb{R}^2$, write the signed doubled area
$$\operatorname{orient}(p, q, r) := (q_x - p_x)(r_y - p_y) - (q_y - p_y)(r_x - p_x).$$
Notice that $\operatorname{orient}(p, q, r)$ is alternating in $(p, q, r)$ and invariant under cyclic permutations: $\operatorname{orient}(p, q, r) = \operatorname{orient}(q, r, p) = -\operatorname{orient}(p, r, q)$.

### Lemma 1 (Closed-Form Orientations)
For any $a, b, d \in \{0, 1, \dots, m - 1\}$:
1. $\operatorname{orient}(C_a, C_b, C_d) = -8(b - a)(d - a)(d - b)$.
2. For any $t \in \mathbb{Z}$, writing $S(a, b) := 2\bigl(ab + (m - 1 - a)(m - 1 - b)\bigr) \in 2\mathbb{Z}$,
   $$\operatorname{orient}\bigl(C_a, C_b, (m - 1, t)\bigr) = 2(b - a)\bigl(t - S(a, b)\bigr).$$
3. $\operatorname{orient}(x, y, C_a) = (4m^2 - 4m + 8)(m - 1 - 2a)$.

*Proof.*
1. The points $C_j = (u_j, v_j)$ satisfy $u_j = 2j$ and $v_j = 4j(m - 1 - j) = 2(m - 1)u_j - u_j^2$. Subtracting $2(m - 1)$ times column 2 from column 3 of the orientation determinant leaves it unchanged:
   $$\operatorname{orient}(C_a, C_b, C_d) = \det\!\begin{pmatrix} 1 & u_a & v_a \\ 1 & u_b & v_b \\ 1 & u_d & v_d \end{pmatrix} = \det\!\begin{pmatrix} 1 & u_a & -u_a^2 \\ 1 & u_b & -u_b^2 \\ 1 & u_d & -u_d^2 \end{pmatrix} = -(u_b - u_a)(u_d - u_a)(u_d - u_b) = -8(b - a)(d - a)(d - b).$$
2. We have $C_b - C_a = \bigl(2(b - a),\, 4(b - a)(m - 1 - a - b)\bigr)$ and $(m - 1, t) - C_a = \bigl(m - 1 - 2a,\, t - 4a(m - 1 - a)\bigr)$. Thus
   $$\operatorname{orient}\bigl(C_a, C_b, (m - 1, t)\bigr) = 2(b - a)\bigl(t - 4a(m - 1 - a) - 2(m - 1 - a - b)(m - 1 - 2a)\bigr).$$
   Simplifying the subtracted expression gives
   \begin{align*}
   2\bigl[2a(m - 1 - a) + (m - 1 - a - b)(m - 1 - 2a)\bigr]
   &= 2\bigl[2a(m - 1) - 2a^2 + (m - 1)^2 - 3a(m - 1) - b(m - 1) + 2a^2 + 2ab\bigr] \\
   &= 2\bigl[(m - 1)^2 - (a + b)(m - 1) + 2ab\bigr] \\
   &= 2\bigl[ab + (m - 1 - a)(m - 1 - b)\bigr] = S(a, b).
   \end{align*}
3. Since $y - x = (0,\, 4m^2 - 4m + 8)$ and $C_a - x = (2a - (m - 1),\, *)$,
   $$\operatorname{orient}(x, y, C_a) = 0 - (4m^2 - 4m + 8)\bigl(2a - (m - 1)\bigr) = (4m^2 - 4m + 8)(m - 1 - 2a). \qquad \square$$

---

## 3. Geometric Properties of $V_n$

### Lemma 2 (General Position, Convex Hull, and Interior Points)
For every $n \ge 4$ ($m = 2n - 2 \ge 6$):
1. $V_n$ is in **general position** (no three points collinear).
2. $C_0, C_1, \dots, C_{m-1}$ are the vertices of a **strictly convex $m$-gon** $P = \operatorname{conv}(C)$ in clockwise order.
3. $\operatorname{conv}(V_n)$ is the triangle $\triangle(C_0, C_{m-1}, y)$. Consequently, exactly $k = 2n - 3 = m - 1$ vertices of $V_n$ (namely $C_1, \dots, C_{m-2}$ and $x$) lie strictly in the interior of $\operatorname{conv}(V_n)$, and $k \ge n - 2$ with $|E(H_n)| = k + 1$.

*Proof.*
1. There are four types of triples in $V_n = C \cup \{x, y\}$:
   - $(C_a, C_b, C_d)$ with $0 \le a < b < d \le m - 1$: by Lemma 1(1), $\operatorname{orient}(C_a, C_b, C_d) = -8(b-a)(d-a)(d-b) < 0$.
   - $(C_a, C_b, x)$ with $0 \le a < b \le m - 1$: by Lemma 1(2), $\operatorname{orient}(C_a, C_b, x) = 2(b - a)\bigl((4m - 7) - S(a, b)\bigr)$. Since $4m - 7$ is odd and $S(a, b)$ is even, $(4m - 7) - S(a, b) \neq 0$, so $\operatorname{orient}(C_a, C_b, x) \neq 0$.
   - $(C_a, C_b, y)$ with $0 \le a < b \le m - 1$: similarly $4m^2 + 1$ is odd and $S(a, b)$ is even, so $\operatorname{orient}(C_a, C_b, y) \neq 0$.
   - $(x, y, C_a)$ with $0 \le a \le m - 1$: since $m = 2n - 2$ is even, $m - 1$ is odd and $2a$ is even, so $m - 1 - 2a \neq 0$. Also $4m^2 - 4m + 8 = 4m(m - 1) + 8 > 0$. By Lemma 1(3), $\operatorname{orient}(x, y, C_a) \neq 0$.

2. By Lemma 1(1), for all $0 \le a < b < d \le m - 1$ we have $\operatorname{orient}(C_a, C_b, C_d) < 0$. Hence every consecutive triple $(C_j, C_{j+1}, C_{j+2})$ (indices mod $m$) is strictly clockwise (for $0 \le j \le m - 3$, directly; for $j = m - 2$, $\operatorname{orient}(C_{m-2}, C_{m-1}, C_0) = \operatorname{orient}(C_0, C_{m-2}, C_{m-1}) < 0$; for $j = m - 1$, $\operatorname{orient}(C_{m-1}, C_0, C_1) = \operatorname{orient}(C_0, C_1, C_{m-1}) < 0$), and $C_0, \dots, C_{m-1}$ lie strictly on the parabola $v = 2(m-1)u - u^2$ with strictly increasing $u$-coordinates, so they form a strictly convex $m$-gon $P$ in clockwise order.

3. First, $\operatorname{orient}(C_0, C_{m-1}, y) = 2(m - 1)\bigl((4m^2 + 1) - S(0, m - 1)\bigr) = 2(m - 1)(4m^2 + 1) > 0$, so $(C_0, C_{m-1}, y)$ is a strictly counterclockwise triangle. A point $p$ lies strictly inside $\triangle(C_0, C_{m-1}, y)$ iff $\operatorname{orient}(C_0, C_{m-1}, p) > 0$, $\operatorname{orient}(C_{m-1}, y, p) > 0$, and $\operatorname{orient}(y, C_0, p) > 0$.
   - For $p = C_j$ with $1 \le j \le m - 2$:
     - $\operatorname{orient}(C_0, C_{m-1}, C_j) = -\operatorname{orient}(C_0, C_j, C_{m-1}) = 8j(m - 1)(m - 1 - j) > 0$.
     - $\operatorname{orient}(C_{m-1}, y, C_j) = \operatorname{orient}(C_j, C_{m-1}, y) = 2(m - 1 - j)\bigl((4m^2 + 1) - S(j, m - 1)\bigr)$. Here $S(j, m - 1) = 2j(m - 1) < 2m^2 < 4m^2 + 1$, so this is strictly positive.
     - $\operatorname{orient}(y, C_0, C_j) = \operatorname{orient}(C_0, C_j, y) = 2j\bigl((4m^2 + 1) - S(0, j)\bigr)$. Here $S(0, j) = 2(m - 1 - j)(m - 1) < 2m^2 < 4m^2 + 1$, so this is strictly positive.
   - For $p = x = (m - 1, 4m - 7)$:
     - $\operatorname{orient}(C_0, C_{m-1}, x) = 2(m - 1)(4m - 7) > 0$ (since $m \ge 6$).
     - $\operatorname{orient}(C_{m-1}, y, x) = \operatorname{orient}(x, C_{m-1}, y) = \operatorname{orient}(x, y, C_{m-1}) \cdot (-1) = (4m^2 - 4m + 8)(m - 1) > 0$.
     - $\operatorname{orient}(y, C_0, x) = \operatorname{orient}(x, y, C_0) = (4m^2 - 4m + 8)(m - 1) > 0$.

   Thus all $m - 2$ points $C_1, \dots, C_{m-2}$ and $x$ lie strictly inside $\triangle(C_0, C_{m-1}, y)$, while $C_0, C_{m-1}, y$ are the three vertices of $\operatorname{conv}(V_n)$. Hence $k = (m - 2) + 1 = m - 1 = 2n - 3$. Since $n \ge 4$, we have $k = 2n - 3 \ge n + 1 > n - 2$, and $|E(H_n)| = m = k + 1$. $\square$

---

### Lemma 3 (Ear-Separation Property of $x$)
For every $n \ge 4$ ($m = 2n - 2 \ge 6$):
1. The point $x$ lies strictly in the interior of the convex $m$-gon $P = \operatorname{conv}(C)$.
2. For every $j \in \{0, 1, \dots, m - 1\}$ (indices mod $m$), the open straight-line segment $x C_j$ strictly intersects the open ear chord $C_{j-1} C_{j+1}$.

*Proof.*
1. Because $C_0, \dots, C_{m-1}$ is strictly clockwise, $x \in \operatorname{int}(P)$ iff $\operatorname{orient}(C_j, C_{j+1}, x) < 0$ for every $j \in \{0, \dots, m - 1\}$ (mod $m$).
   - For $j = m - 1$: $\operatorname{orient}(C_{m-1}, C_0, x) = -\operatorname{orient}(C_0, C_{m-1}, x) = -2(m - 1)(4m - 7) < 0$.
   - For $0 \le j \le m - 2$: by Lemma 1(2), $\operatorname{orient}(C_j, C_{j+1}, x) = 2\bigl((4m - 7) - S(j, j + 1)\bigr)$. Using the identity $2(u^2 + v^2) = (u + v)^2 + (u - v)^2$ with $u = j$ and $v = m - 2 - j$ (so $u + v = m - 2$),
     $$S(j, j + 1) = 2\bigl[j(j + 1) + (m - 1 - j)(m - 2 - j)\bigr] = 2\bigl[j^2 + (m - 2 - j)^2 + (m - 2)\bigr] = (m - 2)^2 + (m - 2 - 2j)^2 + 2(m - 2) = m^2 - 2m + (m - 2 - 2j)^2.$$
     Hence $S(j, j + 1) - (4m - 7) \ge m^2 - 6m + 7 = (m - 3)^2 - 2 \ge 9 - 2 = 7 > 0$ for all $m \ge 6$. Thus $\operatorname{orient}(C_j, C_{j+1}, x) < 0$.

2. Fix any $j \in \{0, \dots, m - 1\}$ (mod $m$). Two open segments $x C_j$ and $C_{j-1} C_{j+1}$ strictly intersect iff $C_{j-1}$ and $C_{j+1}$ lie on strictly opposite sides of line $x C_j$, AND $x$ and $C_j$ lie on strictly opposite sides of line $C_{j-1} C_{j+1}$.
   - **Opposite sides of line $x C_j$:** By part (1), $\operatorname{orient}(C_{j-1}, C_j, x) < 0$ and $\operatorname{orient}(C_j, C_{j+1}, x) < 0$. Therefore
     $$\operatorname{orient}(x, C_j, C_{j-1}) = \operatorname{orient}(C_{j-1}, x, C_j) = -\operatorname{orient}(C_{j-1}, C_j, x) > 0,$$
     $$\operatorname{orient}(x, C_j, C_{j+1}) = \operatorname{orient}(C_j, C_{j+1}, x) < 0.$$
   - **Opposite sides of line $C_{j-1} C_{j+1}$:** By Lemma 2(2), $(C_{j-1}, C_j, C_{j+1})$ is strictly clockwise, so $\operatorname{orient}(C_{j-1}, C_{j+1}, C_j) = -\operatorname{orient}(C_{j-1}, C_j, C_{j+1}) > 0$. It remains to show $\operatorname{orient}(C_{j-1}, C_{j+1}, x) < 0$ for every $j$:
     - *Case $1 \le j \le m - 2$:* By Lemma 1(2), $\operatorname{orient}(C_{j-1}, C_{j+1}, x) = 4\bigl((4m - 7) - S(j - 1, j + 1)\bigr)$. Setting $u = j$ and $v = m - 1 - j$ (so $u + v = m - 1$),
       $$S(j - 1, j + 1) = 2\bigl[(j^2 - 1) + ((m - 1 - j)^2 - 1)\bigr] = (m - 1)^2 + (m - 1 - 2j)^2 - 4.$$
       Hence $S(j - 1, j + 1) - (4m - 7) \ge (m - 1)^2 - 4 - (4m - 7) = m^2 - 6m + 4 = (m - 3)^2 - 5 \ge 9 - 5 = 4 > 0$ for all $m \ge 6$. Thus $\operatorname{orient}(C_{j-1}, C_{j+1}, x) < 0$.
     - *Case $j = 0$:* We have $C_{j-1} = C_{m-1}$ and $C_{j+1} = C_1$. By Lemma 1(2), $S(1, m - 1) = 2(1 \cdot (m - 1) + (m - 2) \cdot 0) = 2m - 2$, so
       $$\operatorname{orient}(C_{m-1}, C_1, x) = -\operatorname{orient}(C_1, C_{m-1}, x) = -2(m - 2)\bigl((4m - 7) - (2m - 2)\bigr) = -2(m - 2)(2m - 5) < 0$$
       since $m \ge 6$.
     - *Case $j = m - 1$:* We have $C_{j-1} = C_{m-2}$ and $C_{j+1} = C_0$. By Lemma 1(2), $S(0, m - 2) = 2(0 + (m - 1) \cdot 1) = 2m - 2$, so
       $$\operatorname{orient}(C_{m-2}, C_0, x) = -\operatorname{orient}(C_0, C_{m-2}, x) = -2(m - 2)(2m - 5) < 0$$
       since $m \ge 6$.

   In every case, the two pairs of orientations have opposite strict signs, so $x C_j$ strictly crosses $C_{j-1} C_{j+1}$. $\square$

---

## 4. Proof That $G_n - H_n$ Has No Non-Crossing Perfect Matching

Suppose for the sake of contradiction that $G_n - H_n$ contains a non-crossing perfect matching $M$ (so $|M| = n$ and $M \cap E(H_n) = \emptyset$).

For any chord $e = C_u C_v$ ($u \neq v$) joining two vertices of $C$, deleting $\{u, v\}$ from the cyclic sequence $(C_0, C_1, \dots, C_{m-1})$ partitions $C \setminus \{C_u, C_v\}$ into two disjoint open cyclic arcs, $L(e)$ and $R(e)$. Note that $e \in E(H_n)$ iff one of $L(e), R(e)$ is empty; thus for every chord $e$ with endpoints in $C$ and $e \notin E(H_n)$, both $L(e)$ and $R(e)$ are non-empty. Also, two vertex-disjoint chords $e, e'$ with endpoints in $C$ are non-crossing iff both endpoints of $e'$ lie in the same open arc of $e$ (either both in $L(e)$ or both in $R(e)$).

- **Case 1: $xy \in M$.** Then $M' := M \setminus \{xy\}$ is a non-crossing perfect matching of the convex $m$-gon $C$ ($m = 2n - 2 \ge 6$, so $|M'| = n - 1 \ge 3$) containing no edge of $E(H_n)$. Choose a chord $e \in M'$ and an open arc $A \in \{L(e), R(e)\}$ minimizing $|A|$. Because $e \notin E(H_n)$, we have $|A| \ge 1$. Pick any vertex $C_w \in A$. Since $M'$ covers $C$, $C_w$ is matched by some chord $e' \in M' \setminus \{e\}$. Because $M'$ is non-crossing and vertex-disjoint, the other endpoint of $e'$ also lies in $A$, so the open arc of $e'$ contained in $A$ has strictly fewer than $|A|$ vertices, contradicting minimality.

- **Case 2: $xy \notin M$.** Then $x$ is matched in $M$ to some vertex $C_a \in C$, and $y$ is matched in $M$ to some vertex $C_b \in C \setminus \{C_a\}$. Let $M' := M \setminus \{x C_a, y C_b\}$. Then $M'$ consists of $n - 2 \ge 2$ pairwise vertex-disjoint, non-crossing chords of $C$ covering $C \setminus \{C_a, C_b\}$, with $M' \cap E(H_n) = \emptyset$.

  Call a pair $(e, A)$ with $e \in M'$ and $A \in \{L(e), R(e)\}$ an **empty side** if no chord in $M' \setminus \{e\}$ has an endpoint in $A$.
  1. Among all pairs $(e, A)$ with $e \in M'$ and $A \in \{L(e), R(e)\}$, choose $(e_1, A_1)$ minimizing $|A_1|$. If some $e' \in M' \setminus \{e_1\}$ had an endpoint in $A_1$, then by non-crossing and vertex-disjointness both endpoints of $e'$ would lie in $A_1$, and the open arc of $e'$ contained in $A_1$ would have size strictly smaller than $|A_1|$, contradicting minimality. Hence $(e_1, A_1)$ is an empty side.
  2. Let $B_1 := C \setminus (A_1 \cup e_1)$ be the other open arc of $e_1$ (where by slight abuse we write $e_1$ for its two endpoints). Since $|M'| = n - 2 \ge 2$ and $A_1$ is empty, every chord $e \in M' \setminus \{e_1\}$ (and there is at least one) has both endpoints in $B_1$, so one of its two open arcs, call it $A(e)$, is strictly contained in $B_1$. Choose $e_2 \in M' \setminus \{e_1\}$ minimizing $|A(e_2)|$, and set $A_2 := A(e_2)$. By the exact same non-crossing argument, no chord in $M' \setminus \{e_2\}$ has an endpoint in $A_2$ (note $e_1$ has both endpoints outside $B_1 \supseteq A_2$). Hence $(e_2, A_2)$ is an empty side, and $A_1 \cap A_2 = \emptyset$ because $A_2 \subseteq B_1$.

  Because $M'$ covers all of $C \setminus \{C_a, C_b\}$ and neither $A_1$ nor $A_2$ contains any endpoint of a chord in $M'$, we have $A_1 \cup A_2 \subseteq \{C_a, C_b\}$. Because $e_1, e_2 \notin E(H_n)$, we have $|A_1| \ge 1$ and $|A_2| \ge 1$. Since $A_1 \cap A_2 = \emptyset$ and $|\{C_a, C_b\}| = 2$, it follows that $|A_1| = |A_2| = 1$ and $A_1 \cup A_2 = \{C_a, C_b\}$.

  In particular, one of $A_1, A_2$ equals $\{C_a\}$; write $e_* \in \{e_1, e_2\} \subseteq M'$ for the corresponding chord. Because the open arc between the endpoints of $e_*$ contains the single vertex $C_a$, the chord $e_*$ must be the ear chord $C_{a-1} C_{a+1}$ (indices mod $m$). By Lemma 3(2), the edge $x C_a \in M$ strictly crosses the edge $e_* = C_{a-1} C_{a+1} \in M' \subseteq M$, contradicting that $M$ is non-crossing.

In both cases we obtain a contradiction. Therefore $G_n - H_n$ admits no non-crossing perfect matching, disproving Conjecture 1 for every $n \ge 4$. $\blacksquare$

---

## 5. Concrete Smallest Instance ($n = 4$, $2n = 8$, $k = 5$, $|E(H_4)| = 6$)

Setting $n = 4$ ($m = 6$) yields:
- $C_0 = (0, 0)$, $C_1 = (2, 16)$, $C_2 = (4, 24)$, $C_3 = (6, 24)$, $C_4 = (8, 16)$, $C_5 = (10, 0)$;
- $x = (5, 17)$, $y = (5, 145)$;
- $\operatorname{conv}(V_4) = \triangle\bigl((0, 0), (10, 0), (5, 145)\bigr)$, with $k = 5 \ge n - 2 = 2$ strictly interior vertices $\{C_1, C_2, C_3, C_4, x\}$;
- $E(H_4) = \{C_0 C_1, C_1 C_2, C_2 C_3, C_3 C_4, C_4 C_5, C_5 C_0\}$ ($6 = k + 1$ edges).

As verified exhaustively by `verify.py`, among all $7 \times 5 \times 3 = 105$ perfect matchings of $K_8$, $G_4$ has $37$ non-crossing perfect matchings and $G_4 - H_4$ has **$0$** (and similarly for $n = 5$, $2n = 10$, among all $945$ perfect matchings of $K_{10}$, $G_5$ has $141$ non-crossing perfect matchings and $G_5 - H_5$ has **$0$**; and for $n = 6$, $2n = 12$, exhaustive backtracking confirms $G_6 - H_6$ has **$0$** non-crossing perfect matchings).
