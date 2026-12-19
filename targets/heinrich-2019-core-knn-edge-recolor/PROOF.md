# Disproof: Proper $4$-Edge-Colorings of $K_{3,3}$ Are Disconnected Under Single-Edge Recoloring

## Theorem

Let $K_{3,3}$ have bipartition $R \sqcup S$ with $R = S = \{0, 1, 2\}$ and edge set $E = R \times S$. Let $\mathcal{C}_4$ be the set of all proper $4$-edge-colorings $f : E \to \{0, 1, 2, 3\}$ (i.e., $f(r, s_1) \neq f(r, s_2)$ for $s_1 \neq s_2$ and $f(r_1, s) \neq f(r_2, s)$ for $r_1 \neq r_2$). Call two colorings $f, f' \in \mathcal{C}_4$ *adjacent* if they differ on exactly one edge of $E$.

Then the two proper $3$-edge-colorings (Latin squares of order $3$ on $\{0, 1, 2\}$)
$$f_0 = \begin{pmatrix} 0 & 1 & 2 \\ 1 & 2 & 0 \\ 2 & 0 & 1 \end{pmatrix}, \qquad f_1 = \begin{pmatrix} 0 & 1 & 2 \\ 2 & 0 & 1 \\ 1 & 2 & 0 \end{pmatrix}$$
lie in different connected components of the reconfiguration graph on $\mathcal{C}_4$.

In particular, this gives a negative answer to Marc Heinrich's question in *CoRe 2019 - Open Problems* (p. 5): *"can we go from any coloring of $K_{n,n}$ with $n$ colors, where every color class forms a perfect matching, to any other one, using $n + 1$ colors?"* — it fails already for $n = 3$.

(Moreover, our invariant applies to *all* colorings in $\mathcal{C}_4$, so even allowing the $4$th color to be used as the unused color of a $3$-edge-coloring cannot transform any of the $24$ proper $3$-edge-colorings with invariant $-1$ into any of the $24$ with invariant $+1$.)

---

## Proof

For $f \in \mathcal{C}_4$ and each color $c \in \{0, 1, 2, 3\}$, let $M_c(f) = f^{-1}(c) \subseteq R \times S$ be the color class of $c$. Since $f$ is proper, $M_c(f)$ is a matching of $K_{3,3}$, so $0 \le |M_c(f)| \le 3$.

Whenever $|M_c(f)| \ge 2$, the matching $M_c(f)$ extends **uniquely** to a perfect matching of $K_{3,3}$, i.e., to the graph $\{(r, \bar{\pi}_c(f)(r)) : r \in R\}$ of a unique permutation $\bar{\pi}_c(f) \in S_3$:
- if $|M_c(f)| = 3$, then $M_c(f)$ is already the graph of $\bar{\pi}_c(f)$;
- if $|M_c(f)| = 2$, then $M_c(f)$ leaves exactly one vertex $r_c \in R$ and one vertex $s_c \in S$ uncovered, and $M_c(f) \cup \{(r_c, s_c)\}$ is the graph of $\bar{\pi}_c(f)$.

In both cases, define the color sign $\sigma_c(f) = \operatorname{sgn}(\bar{\pi}_c(f)) \in \{+1, -1\}$. (If $|M_c(f)| \le 1$, $\sigma_c(f)$ is undefined.)

### Lemma 1 (Color-class multiplicities)
For every $f \in \mathcal{C}_4$, the sorted tuple of color-class sizes $\{|M_c(f)| : c \in \{0,1,2,3\}\}$ is one of
$$(0, 3, 3, 3), \qquad (1, 2, 3, 3), \qquad (2, 2, 2, 3).$$

*Proof.* Write the sizes in nondecreasing order as $m_0 \le m_1 \le m_2 \le m_3$, with $0 \le m_i \le 3$ and $m_0 + m_1 + m_2 + m_3 = |E| = 9$. Since $m_2 + m_3 \le 6$, we have $m_0 + m_1 \ge 3$, so $m_1 \ge 2$. Checking $m_0 \in \{0, 1, 2, 3\}$:
- $m_0 = 0$: $m_1 + m_2 + m_3 = 9$ with each $m_i \le 3$ forces $(0, 3, 3, 3)$.
- $m_0 = 1$: $m_1 + m_2 + m_3 = 8$ with $2 \le m_1 \le m_2 \le m_3 \le 3$ forces $(1, 2, 3, 3)$.
- $m_0 = 2$: $m_1 + m_2 + m_3 = 7$ with $2 \le m_1 \le m_2 \le m_3 \le 3$ forces $(2, 2, 2, 3)$.
- $m_0 = 3$: $m_0 + m_1 + m_2 + m_3 = 12 \neq 9$, impossible. $\square$

### Lemma 2 (Disjoint perfect matchings in $K_{3,3}$ share the same sign)
If $\pi_1, \pi_2 \in S_3$ have disjoint graphs in $R \times S$ (i.e., $\pi_1(r) \neq \pi_2(r)$ for all $r \in R$), then $\operatorname{sgn}(\pi_1) = \operatorname{sgn}(\pi_2)$. Moreover, the complement $E \setminus (\operatorname{graph}(\pi_1) \cup \operatorname{graph}(\pi_2))$ is the graph of a third permutation $\pi_3 \in S_3$ with $\operatorname{sgn}(\pi_3) = \operatorname{sgn}(\pi_1)$.

*Proof.* The permutation $\tau = \pi_1^{-1} \circ \pi_2 \in S_3$ has no fixed points. The only derangements in $S_3$ are the two $3$-cycles $(0\;1\;2)$ and $(0\;2\;1)$, both of which are even ($\operatorname{sgn}(\tau) = +1$). Hence $\operatorname{sgn}(\pi_2) = \operatorname{sgn}(\pi_1)\operatorname{sgn}(\tau) = \operatorname{sgn}(\pi_1)$. Removing two disjoint perfect matchings from the $3$-regular bipartite graph $K_{3,3}$ leaves a $1$-regular spanning subgraph, i.e., a third perfect matching $\pi_3$ disjoint from $\pi_1$, so $\operatorname{sgn}(\pi_3) = \operatorname{sgn}(\pi_1)$ as well. $\square$

### Lemma 3 (Existence and uniqueness of the majority sign $\Phi(f)$)
For every $f \in \mathcal{C}_4$, there exists a unique sign $\Phi(f) \in \{+1, -1\}$ such that at least $3$ distinct colors $c \in \{0, 1, 2, 3\}$ satisfy $|M_c(f)| \ge 2$ and $\sigma_c(f) = \Phi(f)$.

*Proof.* Uniqueness is immediate because there are only $4$ colors, so $+1$ and $-1$ cannot both appear at least $3$ times. For existence, examine the three size types from Lemma 1:

1. **Type $(0, 3, 3, 3)$:** The three colors of size $3$ form pairwise disjoint perfect matchings. By Lemma 2, all three have the same sign.
2. **Type $(1, 2, 3, 3)$:** Let $a, b$ be the colors of size $3$, $c$ the color of size $2$, and $d$ the color of size $1$. By Lemma 2, $E \setminus (M_a(f) \cup M_b(f))$ is a perfect matching $\pi_3$ satisfying $\operatorname{sgn}(\pi_3) = \sigma_a(f) = \sigma_b(f)$. Since $M_c(f) \subseteq E \setminus (M_a(f) \cup M_b(f))$ has size $2$, its unique completion is $\bar{\pi}_c(f) = \pi_3$, so $\sigma_c(f) = \sigma_a(f) = \sigma_b(f)$.
3. **Type $(2, 2, 2, 3)$:** Let $d$ be the color of size $3$, and let $a, b, c$ be the three colors of size $2$, with unique missing edges $e_a = (r_a, s_a)$, $e_b = (r_b, s_b)$, $e_c = (r_c, s_c)$ respectively.
   - *Subcase 3a:* Some missing edge, say $e_a$, does not belong to $M_d(f)$. Then $f(e_a) \in \{b, c\}$; without loss of generality $f(e_a) = b$. Recoloring $e_a$ from $b$ to $a$ gives a proper $4$-edge-coloring $g$ (valid since neither endpoint of $e_a$ is covered by $M_a(f)$). Its color-class sizes are $|M_a(g)| = 3$, $|M_b(g)| = 1$, $|M_c(g)| = 2$, $|M_d(g)| = 3$, so $g$ has type $(1, 2, 3, 3)$. Moreover, $M_a(g) = M_a(f) \cup \{e_a\}$ gives $\bar{\pi}_a(g) = \bar{\pi}_a(f)$, while $M_c(g) = M_c(f)$ and $M_d(g) = M_d(f)$. By Case 2 applied to $g$, $\sigma_a(f) = \sigma_c(f) = \sigma_d(f)$.
   - *Subcase 3b:* All three missing edges $e_a, e_b, e_c$ lie in $M_d(f)$. For every row $r \in R$, the three edges incident to $r$ receive three distinct colors from $\{a, b, c, d\}$, one of which is $d$ (since $M_d(f)$ is a perfect matching); hence exactly one color in $\{a, b, c\}$ is missing at $r$. Thus $r_a, r_b, r_c$ are pairwise distinct, and therefore $e_a, e_b, e_c$ are the three distinct edges of $M_d(f)$. Now for $a$, its completion $\bar{\pi}_a(f)$ contains $e_a$ and is disjoint from $M_d(f) \setminus \{e_a\} = \{e_b, e_c\}$ (because $e_b$ and $e_c$ are colored $d \neq a$). Thus $\bar{\pi}_a(f)$ agrees with $\bar{\pi}_d(f)$ on $r_a$ and disagrees with $\bar{\pi}_d(f)$ on both remaining rows $r_b$ and $r_c$. Hence $\bar{\pi}_d(f)^{-1} \circ \bar{\pi}_a(f)$ is the single transposition $(r_b\;r_c)$, so $\sigma_a(f) = -\sigma_d(f)$. By symmetry, $\sigma_b(f) = \sigma_c(f) = -\sigma_d(f)$, so the three colors $a, b, c$ all share the sign $-\sigma_d(f)$. $\square$

### Proof of the Theorem (Invariance of $\Phi$)
Let $f, f' \in \mathcal{C}_4$ be adjacent, differing on a single edge $e \in E$ with $a = f(e) \neq f'(e) = b$. Let $c, d$ be the remaining two colors. Note two immediate facts:
- $M_c(f') = M_c(f)$ and $M_d(f') = M_d(f)$, so $\sigma_c$ and $\sigma_d$ are unchanged (with the exact same sizes).
- If a color $x \in \{a, b\}$ satisfies $|M_x(f)| \ge 2$ and $|M_x(f')| \ge 2$, then $\bar{\pi}_x(f') = \bar{\pi}_x(f)$ and hence $\sigma_x(f') = \sigma_x(f)$ (removing an edge from a size-$3$ matching leaves the remaining $2$ edges with the same unique completion; adding an edge to a size-$2$ matching must add its unique missing edge).

By swapping $f$ and $f'$ if necessary (which replaces $(|M_a(f)|, |M_b(f)|)$ by $(|M_b(f)| + 1, |M_a(f)| - 1)$), we may assume without loss of generality that $|M_a(f)| \ge |M_b(f)| + 1$. Since $1 \le |M_a(f)| \le 3$ and $0 \le |M_b(f)| \le 2$, the pair $(|M_a(f)|, |M_b(f)|)$ is one of:

1. **$(3, 2)$:** Then $(|M_a(f')|, |M_b(f')|) = (2, 3)$, so every color has multiplicity $\ge 2$ in $f$ iff it has multiplicity $\ge 2$ in $f'$, and every such color keeps its exact same sign $\sigma_x(f') = \sigma_x(f)$. Hence $\Phi(f') = \Phi(f)$.
2. **$(3, 1)$:** By Lemma 1, $f$ has type $(1, 2, 3, 3)$, so $\{|M_c(f)|, |M_d(f)|\} = \{2, 3\}$. Thus the three colors $a, c, d$ all have multiplicity $\ge 2$ in both $f$ and $f'$ and retain their signs. By Case 2 of Lemma 3, $\sigma_a(f) = \sigma_c(f) = \sigma_d(f) = \Phi(f)$, so in $f'$ the three colors $a, c, d$ all still have sign $\Phi(f)$. By uniqueness in Lemma 3, $\Phi(f') = \Phi(f)$.
3. **$(3, 0)$:** By Lemma 1, $f$ has type $(0, 3, 3, 3)$, so $|M_c(f)| = |M_d(f)| = 3$. Again $a, c, d$ all have multiplicity $\ge 2$ in both $f$ and $f'$, retain their signs, and all equal $\Phi(f)$ in $f$, so $\Phi(f') = \Phi(f)$.
4. **$(2, 1)$:** By Lemma 1, $f$ has type $(1, 2, 3, 3)$, so $|M_c(f)| = |M_d(f)| = 3$. Thus $c$ and $d$ stay of size $3$ with unchanged matchings in $f'$, while $M_a(f) \subseteq E \setminus (M_c(f) \cup M_d(f))$ has size $2$ and $M_b(f') \subseteq E \setminus (M_c(f) \cup M_d(f))$ has size $2$. By Lemma 2, $\sigma_a(f) = \sigma_c(f) = \sigma_d(f)$ and $\sigma_b(f') = \sigma_c(f') = \sigma_d(f') = \sigma_c(f)$. Therefore $\Phi(f') = \sigma_c(f) = \Phi(f)$.

*(The remaining pairs $(2, 0)$ and $(1, 0)$ cannot occur by Lemma 1, since multiplicity $0$ only appears in type $(0, 3, 3, 3)$.)*

Thus $\Phi(f) = \Phi(f')$ for every edge of the reconfiguration graph on $\mathcal{C}_4$, so $\Phi$ is constant on every connected component.

Finally, compute $\Phi(f_0)$ and $\Phi(f_1)$:
- For $f_0$: $M_0(f_0) = \{(0,0),(1,2),(2,1)\}$, corresponding to the transposition $(1\;2)$, which has sign $-1$; likewise $M_1(f_0)$ corresponds to $(0\;1)$ (sign $-1$) and $M_2(f_0)$ to $(0\;2)$ (sign $-1$). Hence $\Phi(f_0) = -1$.
- For $f_1$: $M_0(f_1) = \{(0,0),(1,1),(2,2)\}$, the identity permutation (sign $+1$); $M_1(f_1)$ corresponds to the $3$-cycle $(0\;1\;2)$ (sign $+1$) and $M_2(f_1)$ to $(0\;2\;1)$ (sign $+1$). Hence $\Phi(f_1) = +1$.

Since $\Phi(f_0) = -1 \neq +1 = \Phi(f_1)$, there is no sequence of single-edge recolorings in $\mathcal{C}_4$ from $f_0$ to $f_1$. $\blacksquare$

---

## Verification & Structure of Small Cases

See `verify.py` (exhaustive check; a draft Lean 4 formalization is in `notes/Heinrich2019K33.lean`, not yet type-checked):
- $n = 2$ ($K_{2,2}$, $3$ colors): the two Latin squares of order $2$ are connected at distance $6$.
- $n = 3$ ($K_{3,3}$, $4$ colors): $|\mathcal{C}_4| = 1{,}056$ ($4{,}320$ directed recoloring edges), splitting into exactly two connected components of size $528$ each ($\Phi = -1$ and $\Phi = +1$), with color-class multiplicity counts `(0,3,3,3): 24`, `(1,2,3,3): 216`, `(2,2,2,3): 288` in each component (`6` Latin squares on $\{0,1,2\}$ per component).
- $n = 4$ ($K_{4,4}$, $5$ colors): all $576$ Latin squares of order $4$ lie in a single connected component (connected already by $2 \times 2$ intercalate swaps, each of which is realizable in $6$ single-edge moves using the $5$th color: recolor both diagonal $a$-cells to the $5$th color, recolor both $b$-cells to $a$, then recolor both diagonal cells to $b$).
- $n = 5$ ($K_{5,5}$, $6$ colors): open whether disconnected or connected (a 50,000-step random walk from $\mathbb{Z}_5$ only observed Latin squares with $\prod_c \operatorname{sgn}(\pi_c) = \prod_r \operatorname{sgn}(r) = \prod_s \operatorname{sgn}(s) = +1$, though this is too short to conjecture).
