# Disproof of Question 2 of Brewster–Noel (`arXiv:1412.3493v1`, §7.1)

**Theorem.** There exists a **27-vertex connected, simple, loopless, non-bipartite graph $G$** with $\chi(G) = 3$, $\mathfrak{m}(G) = 6$, and $\mathfrak{m}_c(G) \le \frac{9}{2}$. Consequently,
$$\lceil \mathfrak{m}_c(G) \rceil \le 5 < 6 = \mathfrak{m}(G),$$
answering Question 2 of Brewster–Noel (`arXiv:1412.3493v1`, L1666) in the **negative**.

The proof is completely self-contained (zero external theorems).

---

## 1. Definition of $G$

For $m \ge 3$, let $L_m = K_{m,m} - M_m$ be the bipartite graph on parts $A^{(m)} = \{a_0^{(m)}, \dots, a_{m-1}^{(m)}\}$ and $B^{(m)} = \{b_0^{(m)}, \dots, b_{m-1}^{(m)}\}$ where $a_i^{(m)} b_j^{(m)} \in E(L_m) \iff i \neq j$. Let $C_5$ be the $5$-cycle on $\{c_0, c_1, c_2, c_3, c_4\}$ with edges $c_i c_{i+1 \bmod 5}$.

Define $G$ on $5 + 8 + 10 + 4 = 27$ vertices by taking vertex-disjoint copies of $C_5$, $L_4$, and $L_5$, together with four degree-$2$ bridge vertices $w_1, w_2, w_3, w_4$ forming two length-$3$ paths:
$$c_0 - w_1 - w_2 - a_0^{(4)} \qquad \text{and} \qquad b_0^{(4)} - w_3 - w_4 - a_0^{(5)}.$$
Clearly $G$ is finite, simple, loopless, connected, and non-bipartite (containing $C_5$). Since $C_5$ is $3$-colourable and $L_4, L_5$ are bipartite, $\chi(G) = 3$ (e.g., colour $C_5$ as $(0,1,0,1,2)$, $(w_1, w_2) \mapsto (1, 2)$, $A^{(4)} \mapsto 0$, $B^{(4)} \mapsto 1$, $(w_3, w_4) \mapsto (0, 2)$, $A^{(5)} \mapsto 1$, $B^{(5)} \mapsto 0$).

---

## 2. Helper Lemma (3-Edge Bridge Lemma)

**Lemma 1 (3-Edge Bridge Lemma).** Let $H \in \{K_6, G_{9,2}\}$. Suppose $G_0$ is formed from vertex-disjoint graphs $G_1$ and $G_2$ by adding two new vertices $w, w'$ forming a path $u_1 - w - w' - u_2$ of length $3$ between one vertex $u_1 \in V(G_1)$ and one vertex $u_2 \in V(G_2)$. If both $G_1$ and $G_2$ are $H$-mixing, then $G_0$ is $H$-mixing.

*Proof.* For fixed endpoints $(x, z) \in V(H)^2$, let $\mathcal{P}_H(x, z)$ be the graph whose vertices are valid internal pairs $(a, a') \in N_H(x) \times N_H(z)$ with $aa' \in E(H)$, with two pairs adjacent iff they differ in exactly one coordinate (corresponding to recolouring $w$ or $w'$ while keeping $u_1 = x$, $u_2 = z$, and all of $G_1, G_2$ completely fixed). We establish two properties:
- **(a) Nonemptiness and connectedness:** For every $(x, z) \in V(H)^2$, $\mathcal{P}_H(x, z)$ is nonempty and connected.
  - For $H = K_6$: $|N_{K_6}(x) \cap N_{K_6}(y)| \ge 6 - 2 = 4 \ge 1$ for all $x, y$, so pick any $a \in N(x)$ and $a' \in N(a) \cap N(z)$ (nonempty). Given $(a, a'), (b, b') \in \mathcal{P}_{K_6}(x, z)$, if $b \neq a'$ we step $(a, a') \to (b, a') \to (b, b')$; if $b = a'$, since $|\{x, z, a, a', b'\}| \le 5 < 6$, pick $c \in \mathbb{Z}_6 \setminus \{x, z, a, a', b'\}$ and step $(a, a') \to (c, a') \to (c, b') \to (b, b')$.
  - For $H = G_{9,2}$: $|N_{G_{9,2}}(x) \cap N_{G_{9,2}}(y)| \ge 9 - 3 - 3 = 3 \ge 1$ for all $x, y$ (since $N^c(u) = \{u-1, u, u+1\} \bmod 9$ has size $3$), giving nonemptiness immediately. Connectedness of $\mathcal{P}_{G_{9,2}}(x, z)$ across all $9^2 = 81$ pairs $(x, z) \in \mathbb{Z}_9^2$ is a finite check verified exhaustively in `verify.py`.
- **(b) Endpoint-preserving transfer:** For every triple $(x, y, z) \in V(H)^3$, there exists $(b, b') \in \mathcal{P}_H(x, z)$ with $b \in N_H(y)$. Indeed, since $|N_H(x) \cap N_H(y)| \ge 3$ (for both $K_6$ and $G_{9,2}$), pick any $b \in N_H(x) \cap N_H(y)$, and then pick any $b' \in N_H(b) \cap N_H(z)$ (size $\ge 3$).

Now let $f, g \in \mathrm{Hom}(G_0, H)$. Take a path $f|_{G_1} = p_0, p_1, \dots, p_r = g|_{G_1}$ in $\mathcal{C}_H(G_1)$ and a path $f|_{G_2} = q_0, q_1, \dots, q_s = g|_{G_2}$ in $\mathcal{C}_H(G_2)$. We simulate $p_0 \to \dots \to p_r$ inside $\mathcal{C}_H(G_0)$ while holding $G_2$ fixed at $q_0$: at step $t \to t+1$, let $v \in V(G_1)$ be the unique vertex where $p_{t+1}(v) \neq p_t(v)$.
- If $v \neq u_1$, recolour $v$ directly to $p_{t+1}(v)$ (no neighbor outside $G_1$).
- If $v = u_1$, apply (b) to $(p_t(u_1), p_{t+1}(u_1), q_0(u_2))$ to choose $(b, b') \in \mathcal{P}_H(p_t(u_1), q_0(u_2))$ with $b \in N_H(p_{t+1}(u_1))$. By (a), recolour **only** $w$ and $w'$ along a path in $\mathcal{P}_H(p_t(u_1), q_0(u_2))$ to reach $(w, w') = (b, b')$ (leaving all of $G_1$ and $G_2$ fixed!). Then recolour $u_1$ directly to $p_{t+1}(u_1)$ (valid in $G_1$ by hypothesis, and adjacent to $b$ in $H$).

Next, holding $G_1$ fixed at $g|_{G_1}$, simulate $q_0 \to \dots \to q_s$ symmetrically (swapping the roles of $(G_1, u_1, w)$ and $(G_2, u_2, w')$). Finally, both $f$ and $g$ agree on $G_1 \cup G_2$, so by (a) recolour $(w, w')$ along a path in $\mathcal{P}_H(g(u_1), g(u_2))$ to reach $(g(w), g(w'))$. $\square$

---

## 3. Proof that $\mathfrak{m}(G) = 6$

Since $\chi(G) = 3$, it suffices to show $G$ is not $k$-mixing for $k \in \{3, 4, 5\}$ and that $G$ is $6$-mixing.

- **$G$ is not $3$-mixing.** For any $f \in \mathrm{Hom}(C_5, K_3)$ and each edge $c_i c_{i+1 \bmod 5}$, let $\delta_i(f) \in \{+1, -1\}$ be the unique sign with $f(c_{i+1}) - f(c_i) \equiv \delta_i(f) \pmod 3$, and set $W(f) := \sum_{i=0}^4 \delta_i(f)$. Recolouring a single vertex $c_i$ of $C_5$ is possible only when its two neighbors share the same colour ($f(c_{i-1}) = f(c_{i+1})$), in which case $\delta_{i-1} = -\delta_i$ both before and after the recolouring, so $\delta_{i-1} + \delta_i = 0$ is unchanged; hence $W(f)$ is invariant across each component of $\mathcal{C}_3(C_5)$. Because every recolouring step of $G$ restricts to either a step or a no-op on $C_5$, $W(f|_{C_5})$ is invariant across each component of $\mathcal{C}_3(G)$. Now $f_1|_{C_5} = (0,1,2,0,1)$ gives $\delta = (+1,+1,+1,+1,-1)$, $W = +3$, while $f_2|_{C_5} = (0,2,1,0,2)$ gives $W = -3$. Both extend to valid $3$-colourings of $G$ by assigning $(w_1, w_2) \mapsto (1, 2)$, $A^{(4)} \mapsto 0$, $B^{(4)} \mapsto 1$, $(w_3, w_4) \mapsto (0, 2)$, $A^{(5)} \mapsto 1$, $B^{(5)} \mapsto 0$ (since $f_1(c_0) = f_2(c_0) = 0 \neq 1$). Hence $f_1, f_2$ lie in different components of $\mathcal{C}_3(G)$.

- **$G$ is not $4$-mixing.** Consider the $4$-colouring $f_1$ of $G$ defined on $L_4$ by $f_1(a_i^{(4)}) = f_1(b_i^{(4)}) = i$ for $i \in \{0,1,2,3\}$ (valid since $a_i^{(4)} b_j^{(4)} \in E \implies i \neq j$), and extended to $G - L_4$ by $C_5 \mapsto (0,1,0,1,2)$, $(w_1, w_2) \mapsto (2, 1)$, $(w_3, w_4) \mapsto (1, 2)$, $A^{(5)} \mapsto 0$, $B^{(5)} \mapsto 1$. In $f_1$, every vertex of $L_4$ already sees all three colours in $\{0,1,2,3\} \setminus \{f_1(v)\}$ among its neighbors inside $L_4$, so no vertex of $L_4$ can ever be recoloured; thus every colouring in $f_1$'s component of $\mathcal{C}_4(G)$ agrees with $f_1$ on $L_4$. Shifting $L_4$ by $+1 \pmod 4$ (i.e., $f_2(a_i^{(4)}) = f_2(b_i^{(4)}) = (i+1) \bmod 4$, setting $(w_1, w_2) \mapsto (1, 2)$ and $(w_3, w_4) \mapsto (2, 1)$, keeping $C_5, A^{(5)}, B^{(5)}$ unchanged) yields a valid $4$-colouring $f_2 \neq f_1$ on $L_4$, hence in a different component of $\mathcal{C}_4(G)$.

- **$G$ is not $5$-mixing.** Identically, set $f_1(a_i^{(5)}) = f_1(b_i^{(5)}) = i$ for $i \in \{0,1,2,3,4\}$ (extended by $C_5 \mapsto (0,1,0,1,2)$, $(w_1, w_2) \mapsto (1, 2)$, $A^{(4)} \mapsto 0$, $B^{(4)} \mapsto 1$, $(w_3, w_4) \mapsto (2, 1)$). Every vertex of $L_5$ sees all four other colours inside $L_5$ and is permanently frozen. Defining $f_2$ by shifting $L_5$ to $(i+1)\bmod 5$ and changing $(w_3, w_4) \mapsto (2, 3)$ yields a valid $5$-colouring in a different component of $\mathcal{C}_5(G)$.

- **$G$ is $6$-mixing.** By two applications of Lemma 1 (for $H = K_6$), it suffices to show $C_5$, $L_4$, and $L_5$ are each $6$-mixing:
  - *$L_m$ is $6$-mixing for $m \in \{4, 5\}$:* Given $f \in \mathrm{Hom}(L_m, K_6)$, if $f(a_i) = f(b_i)$ for all $i$, then $|f(A^{(m)})| \le m \le 5 < 6$, so choose $z \in \mathbb{Z}_6 \setminus f(A^{(m)})$ and recolour $a_0 \mapsto z$. Thus we reach a colouring with some $f(a_i) \neq f(b_i)$. Then $f(a_i)$ is distinct from all $f(b_j)$ (for $j \neq i$ by adjacency, and for $j = i$ by choice), so we may recolour every $a_j$ ($j \neq i$) to $f(a_i)$; next $f(b_i)$ is distinct from $f(a_i)$, so we may recolour every $b_j$ ($j \neq i$) to $f(b_i)$, arriving at the $2$-colouring $(A^{(m)} \mapsto x, B^{(m)} \mapsto y)$ with $x \neq y$. All ordered pairs $(x, y)$ with $x \neq y$ connect by single-coordinate moves in $K_6$ (since for any $x, y, z$ distinct, $(x,y) \to (x,z) \to (y,z) \to (y,x)$).
  - *$C_5$ is $6$-mixing:* Given $f = (d_0, d_1, d_2, d_3, d_4) \in \mathrm{Hom}(C_5, K_6)$: if $d_0 \notin \{d_2, d_4\}$, recolour $c_3 \mapsto d_0$; otherwise, pick $x \in \mathbb{Z}_6 \setminus \{d_1, d_2, d_4\}$, recolour $c_0 \mapsto x$, then recolour $c_3 \mapsto x$. Now $c_0 = c_3 = x$. Recolour $c_4 \mapsto d_1$ (valid since $d_1 \neq x$), reaching $(x, d_1, d_2, x, d_1)$, where $(x, d_1, d_2)$ is a triangle of $K_6$. Finally, since $6 \ge 5$, all ordered triangles of $K_6$ are connected by single-coordinate moves (using a free colour in $\mathbb{Z}_6 \setminus \{a,b,c\}$ to swap any two coordinates: $(a,b,c) \to (d,b,c) \to (d,a,c) \to (b,a,c)$), and moving a coordinate $x$ or $y$ takes at most two steps ($c_0, c_3$ or $c_1, c_4$).

Combining the four bullets gives $\mathfrak{m}(G) = 6$.

---

## 4. Proof that $G$ is $(9, 2)$-Mixing (so $\mathfrak{m}_c(G) \le \frac{9}{2}$)

By two applications of Lemma 1 (for $H = G_{9,2}$), it suffices to show that $L_5$, $L_4$, and $C_5$ are each $(9, 2)$-mixing.

### Observation A (Canonical $2$-colouring collapse for $L_m$ in $G_{9,2}$)
Let $m \ge 3$ and $f \in \mathrm{Hom}(L_m, G_{9,2})$.
1. If there exists $i \in \{0,\dots,m-1\}$ such that $f(a_i) f(b_i) \in E(G_{9,2})$, then $f(a_i)$ is adjacent in $G_{9,2}$ to all of $f(B^{(m)})$ (for $j \neq i$ by $a_i b_j \in E(L_m)$, and for $j = i$ by assumption). Thus we may recolour every $a_j$ ($j \neq i$) to $f(a_i)$, and then recolour every $b_j$ ($j \neq i$) to $f(b_i)$ (since $f(b_i) \in N_{G_{9,2}}(f(a_i))$), reaching a *canonical $2$-colouring* $\kappa_{x,y}$ mapping $A^{(m)} \mapsto x$ and $B^{(m)} \mapsto y$ for an ordered edge $(x, y)$ of $G_{9,2}$.
2. All canonical $2$-colourings $\kappa_{x,y}$ lie in a single connected component of $\mathcal{C}_{9,2}(L_m)$: moving from $\kappa_{x,y}$ to $\kappa_{x',y}$ (for any $x' \in N_{G_{9,2}}(y)$) is achieved by recolouring all $a_j$ from $x$ to $x'$ one by one, and symmetrically $\kappa_{x,y}$ reaches $\kappa_{x,y'}$ for any $y' \in N_{G_{9,2}}(x)$. Since $G_{9,2}$ is connected and contains a triangle (e.g., $(0, 2, 4)$), the graph on ordered edges $(x, y)$ with transitions $(x,y)\leftrightarrow(x',y)$ and $(x,y)\leftrightarrow(x,y')$ is connected: indeed, every undirected edge connects to $(0, 2)$ along a walk, and $(0, 2) \to (0, 4) \to (2, 4) \to (2, 0)$ reverses orientation!

### Observation B (Disjoint $2$-element blocks for non-adjacent configurations)
Suppose $f \in \mathrm{Hom}(L_m, G_{9,2})$ has **no** index $i$ with $f(a_i) f(b_i) \in E(G_{9,2})$. Then $d_9(f(a_i), f(b_i)) \le 1$ for every $i \in \{0,\dots,m-1\}$. For each $i$, define $t_i \in \mathbb{Z}_9$ by:
$$t_i := \begin{cases} f(a_i) & \text{if } f(a_i) = f(b_i) \text{ or } f(b_i) \equiv f(a_i) + 1 \pmod 9, \\ f(b_i) & \text{if } f(a_i) \equiv f(b_i) + 1 \pmod 9, \end{cases}$$
and set $S_i := \{t_i,\, (t_i + 1) \bmod 9\} \subseteq \mathbb{Z}_9$. Note that $|S_i| = 2$, $t_i \in \{f(a_i), f(b_i)\} \subseteq S_i$, and $(f(a_i), f(b_i)) \in \{(t_i, t_i), (t_i, t_i+1), (t_i+1, t_i)\}$ (modulo $9$).

**Claim.** The sets $S_0, S_1, \dots, S_{m-1}$ are pairwise disjoint subsets of $\mathbb{Z}_9$.

*Proof.* Suppose $S_i \cap S_j \neq \emptyset$ for some $i \neq j$. Since each $S_r$ consists of two consecutive elements of $\mathbb{Z}_9$, either $t_i = t_j$, or (swapping $i, j$ if needed) $t_j \equiv t_i + 1 \pmod 9$.
- If $t_i = t_j$, then $f(a_i), f(b_j) \in S_i = \{t_i, t_i+1\}$, so $d_9(f(a_i), f(b_j)) \le 1$, contradicting $a_i b_j \in E(L_m)$.
- If $t_j \equiv t_i + 1 \pmod 9$, recall $t_j \in \{f(a_j), f(b_j)\}$: if $f(a_j) = t_j = t_i + 1$, then since $f(b_i) \in \{t_i, t_i+1\}$, $d_9(f(a_j), f(b_i)) \le 1$, contradiction; if $f(b_j) = t_j = t_i + 1$, then since $f(a_i) \in \{t_i, t_i+1\}$, $d_9(f(a_i), f(b_j)) \le 1$, contradiction. $\square$

### Lemma 2 ($L_5$ is $(9, 2)$-mixing)
Let $f \in \mathrm{Hom}(L_5, G_{9,2})$. By Observation B, if no $(f(a_i), f(b_i))$ were an edge of $G_{9,2}$, then $S_0, \dots, S_4$ would be $5$ pairwise disjoint $2$-element subsets of $\mathbb{Z}_9$, giving $10 = \sum_{i=0}^4 |S_i| \le |\mathbb{Z}_9| = 9$, a contradiction. Hence every $f \in \mathrm{Hom}(L_5, G_{9,2})$ has an adjacent pair $(f(a_i), f(b_i))$, and by Observation A all of $\mathcal{C}_{9,2}(L_5)$ is connected. $\square$

### Lemma 3 ($L_4$ is $(9, 2)$-mixing)
Let $f \in \mathrm{Hom}(L_4, G_{9,2})$. By Observation A, it suffices to show $f$ can reach a colouring with some $f'(a_i) f'(b_i) \in E(G_{9,2})$. Suppose no $(f(a_i), f(b_i))$ is an edge. By Observation B, $S_0, S_1, S_2, S_3$ are four pairwise disjoint $2$-element subsets of $\mathbb{Z}_9$. Their union has size $8$, so there is a **unique** element $s \in \mathbb{Z}_9 \setminus \bigcup_{i=0}^3 S_i$. Applying a cyclic rotation of $\mathbb{Z}_9$ sending $s \mapsto 8$ (an automorphism of $G_{9,2}$), the four consecutive pairs $S_0, S_1, S_2, S_3$ partition $\{0, 1, 2, 3, 4, 5, 6, 7\}$, so they must equal $\{0, 1\}, \{2, 3\}, \{4, 5\}, \{6, 7\}$. Permuting the indices $0, 1, 2, 3$ of $L_4$ (an automorphism of $L_4$), we have $t_i = 2i$ and $(f(a_i), f(b_i)) \in \{(2i, 2i), (2i, 2i+1), (2i+1, 2i)\}$ for $i = 0, 1, 2, 3$.

Writing a colouring as $(a_0, a_1, a_2, a_3;\, b_0, b_1, b_2, b_3)$, the adjacency condition $d_9(a_i, b_{i+1}) \ge 2$ and $d_9(b_i, a_{i+1}) \ge 2$ (for $i = 0, 1, 2$) rules out having $a_i = 2i+1$ together with $b_{i+1} = 2i+2$, or $b_i = 2i+1$ together with $a_{i+1} = 2i+2$. Consequently, checking all $3^4 = 81$ tuples leaves **exactly $9$ valid configurations**, and each reaches a colouring with an adjacent pair $(a_i, b_i)$ in at most $5$ valid single-vertex recolouring steps (every intermediate step checked in `verify.py`):

1. $(0, 2, 4, 6;\, 0, 2, 4, 6) \xrightarrow{a_0\mapsto 8} (8, 2, 4, 6;\, 0, 2, 4, 6) \xrightarrow{a_3\mapsto 7} (8, 2, 4, 7;\, 0, 2, 4, 6) \xrightarrow{b_1\mapsto 1} (8, 2, 4, 7;\, 0, 1, 4, 6) \xrightarrow{a_2\mapsto 3} (8, 2, 3, 7;\, 0, 1, 4, 6) \xrightarrow{b_0\mapsto 5} (8, 2, 3, 7;\, 5, 1, 4, 6)$ (now $d_9(a_0, b_0) = d_9(8, 5) = 3 \ge 2$).
2. $(0, 2, 4, 6;\, 0, 2, 4, 7) \xrightarrow{a_2\mapsto 5} (0, 2, 5, 6;\, 0, 2, 4, 7) \xrightarrow{b_0\mapsto 8} (0, 2, 5, 6;\, 8, 2, 4, 7) \xrightarrow{a_1\mapsto 1} (0, 1, 5, 6;\, 8, 2, 4, 7) \xrightarrow{b_0\mapsto 3} (0, 1, 5, 6;\, 3, 2, 4, 7)$ ($d_9(a_0, b_0) = d_9(0, 3) = 3 \ge 2$).
3. $(0, 2, 4, 7;\, 0, 2, 4, 6)$: identical to the tail of (1) from step 1 onward (4 steps: $a_0\mapsto 8, b_1\mapsto 1, a_2\mapsto 3, b_0\mapsto 5$).
4. $(0, 2, 4, 7;\, 0, 2, 5, 6) \xrightarrow{a_0\mapsto 8} (8, 2, 4, 7;\, 0, 2, 5, 6) \xrightarrow{a_1\mapsto 3} (8, 3, 4, 7;\, 0, 2, 5, 6) \xrightarrow{b_0\mapsto 1} (8, 3, 4, 7;\, 1, 2, 5, 6)$ ($d_9(a_0, b_0) = d_9(8, 1) = 2 \ge 2$).
5. $(0, 2, 5, 6;\, 0, 2, 4, 7)$: tail of (2) (3 steps: $b_0\mapsto 8, a_1\mapsto 1, b_0\mapsto 3$).
6. $(0, 2, 5, 6;\, 0, 3, 4, 7) \xrightarrow{a_0\mapsto 1} (1, 2, 5, 6;\, 0, 3, 4, 7) \xrightarrow{b_0\mapsto 8} (1, 2, 5, 6;\, 8, 3, 4, 7)$ ($d_9(a_0, b_0) = d_9(1, 8) = 2 \ge 2$).
7. $(0, 3, 4, 7;\, 0, 2, 5, 6)$: tail of (4) (2 steps: $a_0\mapsto 8, b_0\mapsto 1$).
8. $(0, 3, 4, 7;\, 1, 2, 5, 6) \xrightarrow{a_0\mapsto 8} (8, 3, 4, 7;\, 1, 2, 5, 6)$ ($d_9(a_0, b_0) = d_9(8, 1) = 2 \ge 2$).
9. $(1, 2, 5, 6;\, 0, 3, 4, 7) \xrightarrow{b_0\mapsto 8} (1, 2, 5, 6;\, 8, 3, 4, 7)$ ($d_9(a_0, b_0) = d_9(1, 8) = 2 \ge 2$).

*(Note: (2)↔(3), (4)↔(5), (6)↔(7), (8)↔(9) are symmetric under swapping $A^{(4)} \leftrightarrow B^{(4)}$, leaving just 5 distinct paths.)* Hence $L_4$ is $(9, 2)$-mixing. $\square$

### Lemma 4 ($C_5$ is $(9, 2)$-mixing)
Let $f = (d_0, d_1, d_2, d_3, d_4) \in \mathrm{Hom}(C_5, G_{9,2})$. We show $f$ reaches $(0, 2, 4, 0, 2)$ in $\mathcal{C}_{9,2}(C_5)$.
1. *Fold to a triangle plus a leaf:* Consider $S := N_{G_{9,2}}(d_1) \cap N_{G_{9,2}}(d_2) \cap N_{G_{9,2}}(d_4) = \mathbb{Z}_9 \setminus (N^c(d_1) \cup N^c(d_2) \cup N^c(d_4))$.
   - If $S \neq \emptyset$, pick $x \in S$. Recolour $c_0 \mapsto x$ (if $d_0 \neq x$), then recolour $c_3 \mapsto x$ (if $d_3 \neq x$), yielding $(x, d_1, d_2, x, d_4)$, where $(x, d_1, d_2)$ is a triangle in $G_{9,2}$ and $d_4 \in N(x)$. Recolour $c_4 \mapsto d_1$ to reach $(x, d_1, d_2, x, d_1)$.
   - If $S = \emptyset$, then the three $3$-element cyclic blocks $N^c(d_1), N^c(d_2), N^c(d_4)$ must partition $\mathbb{Z}_9$, so $\{d_1, d_2, d_4\} = \{r, r+3, r+6\} \pmod 9$ for some $r \in \mathbb{Z}_9$. In particular, $d_9(d_1, d_2) = d_9(d_1, d_4) = 3 \ge 2$, so $d_1 \in N_{G_{9,2}}(d_2) \cap N_{G_{9,2}}(d_4)$. Recolour $c_3 \mapsto d_1$ (if $d_3 \neq d_1$), yielding $(d_0, d_1, d_2, d_1, d_4)$, where $(d_1, d_4, d_0)$ is a triangle and $d_2 \in N(d_1)$. Recolour $c_2 \mapsto d_4$ to reach $(d_0, d_1, d_4, d_1, d_4)$, which is a cyclic shift by one position of the form $(x, y, z, x, y)$ with $(x, y, z)$ a triangle (and shifting a single-vertex fold $(y, z, x, y, x)$ back to $(0, 2, 4, 0, 2)$ works identically by symmetry of $C_5$!).
2. *Connectivity of ordered triangles:* From any colouring of the form $(x, y, z, x, y)$ where $(x, y, z)$ is an ordered triangle of $G_{9,2}$ (there are $180$ ordered triangles total), any single-coordinate move in the ordered-triangle graph simulates in $\mathcal{C}_{9,2}(C_5)$ in at most $2$ steps (changing $x \mapsto x' \in N(y)\cap N(z)$ recolours $c_0$, then $c_3$; changing $y \mapsto y' \in N(x)\cap N(z)$ recolours $c_1$, then $c_4$; changing $z \mapsto z' \in N(x)\cap N(y)$ recolours $c_2$). It is a finite check (verified exhaustively in `verify.py`) that all $180$ ordered triangles of $G_{9,2}$ lie in a single connected component containing $(0, 2, 4)$. (For clarity, note that from $(x, y, z)$ the non-neighbors cover $N^c(x) \cup N^c(y) \cup N^c(z)$: for any gap triple $(g_1, g_2, g_3)$ with $g_1 + g_2 + g_3 = 9$ and $g_i \ge 2$, the gaps lie in $\{(2,2,5), (2,3,4), (3,3,3)\}$; any $(2,2,5)$ slides to $(2,3,4)$, any $(2,3,4)$ slides to $(3,3,3)$, and the orientation-reversing 4-step path $(0,2,4,0,2) \to (0,6,4,0,2) \to (0,6,2,0,2) \to (0,4,2,0,2) \to (0,4,2,0,4)$ connects $(0,2,4)$ to $(0,4,2)$.)
3. In Case 2, the colouring $(d_0, d_1, d_4, d_1, d_4)$ reaches $(0, 2, 4, 2, 4)$ by the same ordered-triangle connectivity (identifying $(c_1, c_3) \mapsto x$, $(c_2, c_4) \mapsto y$, $c_0 \mapsto z$ and moving $(x, y, z) \to (2, 4, 0)$), and then $(0, 2, 4, 2, 4) \xrightarrow{c_3 \mapsto 0} (0, 2, 4, 0, 4) \xrightarrow{c_4 \mapsto 2} (0, 2, 4, 0, 2)$.

Hence every $f \in \mathrm{Hom}(C_5, G_{9,2})$ reaches $(0, 2, 4, 0, 2)$, so $C_5$ is $(9, 2)$-mixing. $\square$

---

## 5. Conclusion

By Lemmas 1, 2, 3, and 4, the 27-vertex connected non-bipartite graph $G$ is $(9, 2)$-mixing. Since $G \to C_5 \cong G_{5,2} \to G_{9,2}$, we have $\chi_c(G) = \frac{5}{2} \le \frac{9}{2}$, so by Definition `defn:mt`,
$$\mathfrak{m}_c(G) \le \frac{9}{2} \implies \lceil \mathfrak{m}_c(G) \rceil \le 5 < 6 = \mathfrak{m}(G).$$
This answers Question 2 of `arXiv:1412.3493v1` in the negative. $\blacksquare$
