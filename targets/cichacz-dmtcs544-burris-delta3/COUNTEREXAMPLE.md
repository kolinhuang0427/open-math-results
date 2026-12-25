# Disproof of Burris's Conjecture for Every Maximum Degree $\Delta(G) \ge 3$

## Theorem 1

Burris's conjecture (Conjecture 3 in S. Cichacz and J. Przybyło, *DMTCS* **13:1**, 2011, p. 2) is **false** for every maximum degree $\Delta \ge 3$, answering negatively the open question raised in Section 6, p. 10 (*"whether the conjecture by Burris holds for graphs with $\Delta(G) \ge 3$"*).

More precisely:

1. **(Compact $2$-connected-components and leaf-bearing witnesses for $\Delta = 3$):**
   - The simple graph $G_0 = 2C_3 \cup K_4$ ($10$ vertices, $12$ edges, $\delta(G_0) = 2$, $\Delta(G_0) = 3$, no isolated vertices, no isolated edges, no leaves, every component $2$-connected) has Burris parameter $k(G_0) = 3$ and exact irregular coloring number $c(G_0) = 5 = k(G_0) + 2$. (Similarly, $G'_0 = 2C_3 \cup K_{1,3}$ has $10$ vertices, $9$ edges, $\Delta(G'_0) = 3$, $k(G'_0) = 3$, and $c(G'_0) = 5 = k(G'_0) + 2$.)
   - The $r = 4, \Delta = 3$ family base member $G_{4,3} = 3C_3 \cup K_4$ ($13$ vertices, $15$ edges, $\delta = 2$, $\Delta = 3$, every component $2$-connected) has Burris parameter $k(G_{4,3}) = 4$ and exact irregular coloring number $c(G_{4,3}) = 6 = k(G_{4,3}) + 2$. (Likewise, $G' = 3C_3 \cup K_{1,3}$ has $13$ vertices, $12$ edges, $\Delta = 3$, $k = 4$, and $c = 6 = k + 2$.)

   *(We make no claim of global minimality in vertex or edge count among all $\Delta = 3$ counterexamples.)*

2. **(Infinite family for every $\Delta \ge 3$):** For every integer $\Delta \ge 3$ and every integer $r \ge 4$ with $r \equiv 4 \pmod 6$, let
   $$t = \frac{1}{3}\left(\binom{r+1}{2} - 1\right) \in \mathbb{Z}_{\ge 3},$$
   and define the simple graph $G_{r,\Delta} = tC_3 \cup K_{\Delta+1}$ (the disjoint union of $t$ triangles and one complete graph $K_{\Delta+1}$). Then $G_{r,\Delta}$ has no isolated edges, no isolated vertices, $\delta(G_{r,\Delta}) = 2$, $\Delta(G_{r,\Delta}) = \Delta$, Burris parameter $k(G_{r,\Delta}) = r$, and finite irregular coloring number satisfying
   $$c(G_{r,\Delta}) \ge r + 2 = k(G_{r,\Delta}) + 2.$$

Note that Conjecture 3 imposes no connectedness requirement (indeed, the paper's own $\Delta = 2$ counterexamples are the disconnected graphs $tC_3$).

---

## Proof

### Lemma 1 (Edge-disjoint triangle lower bound for $tC_3$)

Let $t \ge 1$ and $c \ge 1$ be integers. If $tC_3$ admits an irregular edge coloring with colors from $\{1, \dots, c\}$, then the complete graph $K_c$ contains $t$ pairwise edge-disjoint triangles.

*Proof.* Let $w : E(tC_3) \to \{1, \dots, c\}$ be an irregular edge coloring. Consider any triangle component $T$ of $tC_3$ with edge colors $a, b, e \in \{1, \dots, c\}$. The color multisets at the three vertices of $T$ are $\{a, b\}$, $\{b, e\}$, and $\{a, e\}$. If any two edge colors agree — say $a = b$ (whether $e = a$ or $e \neq a$) — then the two vertices incident to the edge of color $e$ both have color multiset $\{a, e\}$, contradicting irregularity. Therefore $a, b, e$ are pairwise distinct, so the three edges of $T$ determine a triangle in $K_c$ (whose vertex set is $\{1, \dots, c\}$).

Furthermore, the three color pairs $\{a, b\}, \{b, e\}, \{a, e\}$ are precisely the three vertex multisets of $T$. Since all $3t$ vertices of $tC_3$ must have pairwise distinct color multisets, no two distinct triangle components can share an edge in $K_c$. Hence the $t$ triangles in $K_c$ are pairwise edge-disjoint. $\square$

---

### Lemma 2 (General lower bound $c(tC_3) \ge r + 2$ for $r \equiv 4 \pmod 6$)

Let $r \ge 4$ satisfy $r \equiv 4 \pmod 6$, and let $t = \frac{1}{3}\bigl(\binom{r+1}{2} - 1\bigr)$. Then $t$ is a positive integer satisfying $t \ge 3$, $\binom{r}{2} < 3t < \binom{r+1}{2}$, and
$$c(tC_3) \ge r + 2.$$

*Proof.* Writing $r = 6q + 4$ ($q \ge 0$), we compute
$$\binom{r+1}{2} - 1 = \frac{(6q+4)(6q+5)}{2} - 1 = (3q+2)(6q+5) - 1 = 18q^2 + 27q + 9 = 3(6q^2 + 9q + 3),$$
so $t = 6q^2 + 9q + 3 \in \mathbb{Z}_{\ge 3}$. Also $\binom{r+1}{2} - \binom{r}{2} = r \ge 4 > 1$, so $\binom{r}{2} < 3t = \binom{r+1}{2} - 1 < \binom{r+1}{2}$.

By Lemma 1, if $c(tC_3) \le c$, then $K_c$ contains $t$ pairwise edge-disjoint triangles, which occupy exactly $3t$ edges of $K_c$.
- For $c \le r$: $|E(K_c)| = \binom{c}{2} \le \binom{r}{2} < 3t$, impossible.
- For $c = r + 1$: $|E(K_{r+1})| = \binom{r+1}{2} = 3t + 1$. Removing $t$ pairwise edge-disjoint triangles from $K_{r+1}$ leaves a simple subgraph $R$ on $r + 1$ vertices with exactly $1$ edge. Since $r$ is even, every vertex of $K_{r+1}$ has even degree $r$, and each removed triangle subtracts either $2$ or $0$ from the degree of every vertex; hence every vertex of $R$ must have even degree. However, a graph with exactly $1$ edge has two vertices of odd degree $1$, a contradiction.

Thus $c(tC_3) \ge r + 2$. $\square$

*(Remark: This matches the exact value given by Aigner and Triesch (1990), cited in the paper on pp. 2 and 10, while keeping the present proof completely self-contained.)*

---

### Proof of Theorem 1

**Part 2 (Infinite family for every $\Delta \ge 3$).**
Fix any integer $\Delta \ge 3$ and any integer $r \ge 4$ with $r \equiv 4 \pmod 6$, and let $t = \frac{1}{3}\bigl(\binom{r+1}{2} - 1\bigr)$ and $G_{r,\Delta} = tC_3 \cup K_{\Delta+1}$.

1. **Hypotheses of Conjecture 3:** $G_{r,\Delta}$ is a simple undirected graph whose components are $t$ copies of $C_3$ ($2$-regular) and one copy of $K_{\Delta+1}$ ($\Delta$-regular, $\Delta \ge 3$). Thus $G_{r,\Delta}$ has no isolated vertices, no isolated edges, $\delta(G_{r,\Delta}) = 2$, and $\Delta(G_{r,\Delta}) = \Delta$. Its degree counts are
   $$n_2(G_{r,\Delta}) = 3t, \qquad n_\Delta(G_{r,\Delta}) = \Delta + 1, \qquad n_d(G_{r,\Delta}) = 0 \text{ for all } d \notin \{2, \Delta\}.$$

2. **Burris parameter $k(G_{r,\Delta}) = r$:** Recall that $k$ is the smallest positive integer with $\binom{k+d-1}{d} \ge n_d(G_{r,\Delta})$ for all $1 \le d \le \Delta$.
   - For $k \le r - 1$ and $d = 2$: $\binom{k+1}{2} \le \binom{r}{2} < 3t = n_2(G_{r,\Delta})$, so $k(G_{r,\Delta}) \ge r$.
   - For $k = r$: the condition holds trivially for $d \notin \{2, \Delta\}$ (since $n_d = 0$); for $d = 2$, $\binom{r+1}{2} = 3t + 1 \ge 3t = n_2(G_{r,\Delta})$; and for $d = \Delta$, since $r \ge 4$ and $\Delta \ge 3$,
     $$\binom{r + \Delta - 1}{\Delta} \ge \binom{\Delta + 3}{\Delta} = \binom{\Delta + 3}{3} = \frac{(\Delta+3)(\Delta+2)(\Delta+1)}{6} \ge \frac{6 \cdot 5}{6}(\Delta + 1) = 5(\Delta + 1) > \Delta + 1 = n_\Delta(G_{r,\Delta}).$$
   Hence $k(G_{r,\Delta}) = r$.

3. **Lower bound $c(G_{r,\Delta}) \ge r + 2$:** Let $w : E(G_{r,\Delta}) \to \{1, \dots, c\}$ be any irregular edge coloring of $G_{r,\Delta}$. Every vertex $v$ in the subgraph $tC_3$ has no edges leaving $tC_3$, so its incident color multiset under $w|_{E(tC_3)}$ equals $MS_w(v)$. Hence $w|_{E(tC_3)}$ is an irregular edge coloring of $tC_3$ using at most $c$ colors. By Lemma 2, $c \ge c(tC_3) \ge r + 2$.

4. **Finiteness $c(G_{r,\Delta}) < \infty$:** Assigning a distinct color to every edge of $G_{r,\Delta}$ gives a trivial irregular edge coloring (since every vertex has degree at least $2$, distinct vertices cannot share the same set of incident edge colors), so $c(G_{r,\Delta}) \le |E(G_{r,\Delta})| < \infty$.

Therefore $c(G_{r,\Delta}) \ge r + 2 = k(G_{r,\Delta}) + 2$, refuting Conjecture 3 ($c(G) \in \{k, k+1\}$) for every $\Delta \ge 3$.

**Part 1 (Exact values for the $\Delta = 3$ witnesses $2C_3 \cup K_4$, $2C_3 \cup K_{1,3}$, $3C_3 \cup K_4$, and $3C_3 \cup K_{1,3}$).**

*Ten-vertex witnesses:* For $G_0 = 2C_3 \cup K_4$ ($10$ vertices, $12$ edges, $n_2 = 6, n_3 = 4$), we have $\binom{4}{2} = 6 \ge 6$ and $\binom{5}{3} = 10 \ge 4$ at $k = 3$, while $\binom{3}{2} = 3 < 6$ at $k = 2$, so $k(G_0) = 3$. By Lemma 1, any irregular edge coloring of $2C_3$ with $c$ colors gives $2$ pairwise edge-disjoint triangles in $K_c$. For $c \le 3$, $|E(K_c)| \le 3 < 6$. For $c = 4$, $2$ edge-disjoint triangles would partition all $6$ edges of $K_4$, contradicting that every vertex of $K_4$ has odd degree $3$ (every vertex of a union of triangles has even degree). Hence $c(G_0) \ge c(2C_3) \ge 5$. Conversely, coloring the two triangles $(1,2,3)$ and $(1,4,5)$ (six distinct degree-$2$ multisets $\{1,2\}, \{1,3\}, \{2,3\}, \{1,4\}, \{1,5\}, \{4,5\}$) and coloring $K_4$ by $u_0u_1 \mapsto 1$, $u_0u_2 \mapsto 2$, $u_0u_3 \mapsto 3$, $u_1u_2 \mapsto 4$, $u_1u_3 \mapsto 5$, $u_2u_3 \mapsto 1$ (four distinct degree-$3$ multisets $\{1,2,3\}, \{1,4,5\}, \{1,2,4\}, \{1,3,5\}$) proves $c(G_0) = 5 = k(G_0) + 2$. Replacing $K_4$ by $K_{1,3}$ with edge colors $1, 2, 3$ yields $G'_0 = 2C_3 \cup K_{1,3}$ ($10$ vertices, $9$ edges, $n_1 = 3 \le \binom{3}{1} = 3$, $n_2 = 6$, $n_3 = 1$, $k(G'_0) = 3$) with $c(G'_0) = 5 = k(G'_0) + 2$.

*Thirteen-vertex witnesses ($r = 4, \Delta = 3$ family base member):* Setting $r = 4$ and $\Delta = 3$ gives $t = 3$ and $G_{4,3} = 3C_3 \cup K_4$ ($13$ vertices, $15$ edges, $n_2 = 9, n_3 = 4$), with $k(G_{4,3}) = 4$ and $c(G_{4,3}) \ge 6$ by Part 2. To see $c(G_{4,3}) \le 6$, color the edges using $\{1, 2, 3, 4, 5, 6\}$ as follows:
- Triangle 1: edge colors $1, 2, 3 \implies$ vertex multisets $\{1, 2\}, \{1, 3\}, \{2, 3\}$.
- Triangle 2: edge colors $1, 4, 5 \implies$ vertex multisets $\{1, 4\}, \{1, 5\}, \{4, 5\}$.
- Triangle 3: edge colors $2, 4, 6 \implies$ vertex multisets $\{2, 4\}, \{2, 6\}, \{4, 6\}$.
- $K_4$ on $\{u_0, u_1, u_2, u_3\}$: $u_0u_1 \mapsto 1$, $u_0u_2 \mapsto 2$, $u_0u_3 \mapsto 3$, $u_1u_2 \mapsto 4$, $u_1u_3 \mapsto 5$, $u_2u_3 \mapsto 6 \implies$ vertex multisets $\{1,2,3\}, \{1,4,5\}, \{2,4,6\}, \{3,5,6\}$.

All $9$ degree-$2$ multisets are pairwise distinct, all $4$ degree-$3$ multisets are pairwise distinct, and multisets of different cardinalities are automatically distinct. Hence $c(3C_3 \cup K_4) = 6 = k(G_{4,3}) + 2$.

Similarly, for $G' = 3C_3 \cup K_{1,3}$ ($13$ vertices, $12$ edges, $n_1 = 3, n_2 = 9, n_3 = 1$), we have $\binom{4}{1} = 4 \ge 3$, $\binom{5}{2} = 10 \ge 9$, $\binom{6}{3} = 20 \ge 1$, and $\binom{4}{2} = 6 < 9$, so $k(G') = 4$. The restriction argument yields $c(G') \ge c(3C_3) \ge 6$, and coloring the three edges of $K_{1,3}$ with $1, 2, 3$ (giving degree-$1$ multisets $\{1\}, \{2\}, \{3\}$ and degree-$3$ multiset $\{1, 2, 3\}$) achieves $c(G') = 6 = k(G') + 2$. $\blacksquare$

---

## Scope and Non-Claims

- This disproof literally resolves the open question stated in Section 6, p. 10, of Cichacz and Przybyło (*DMTCS* **13:1**, 2011) — *"whether the conjecture by Burris holds for graphs with $\Delta(G) \ge 3$"* — in the negative for every $\Delta \ge 3$, using simple graphs with no isolated vertices, no isolated edges, and (for $G_{r,\Delta}$) minimum degree $2$ and $2$-connected components.
- It does **not** settle whether Burris's Conjecture 3 holds when restricted to **connected** graphs with $\Delta(G) \ge 3$.
- It does **not** disprove the paper's weaker Conjecture 13 ($c(G) \in \{k, k+1, k+2\}$) or Conjecture 14 ($c(G) \le k + A$), which remain open; all four explicit $\Delta = 3$ witnesses satisfy $c = k + 2$.
- It makes no claim of global minimality in vertex or edge count among all $\Delta(G) = 3$ counterexamples.
- This is an internally audited written proof verified by exact integer computation on finite witnesses in [verify.py](verify.py), against the primary statement recorded in [TARGET.md](TARGET.md); it is not external peer review and not formalized in Lean 4.
