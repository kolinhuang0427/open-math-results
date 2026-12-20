# Proof: $K_3 \notin \mathfrak{N}$ and $P_{10} \notin \mathfrak{N}$, Yet $K_3 \boxtimes P_{10} \in \mathfrak{N}$

## Theorem

**Answer: YES.** Let $G = K_3$ (the complete graph on $3$ vertices) and $H = P_{10}$ (the Petersen graph on $10$ vertices). Then $G, H$, and $G \boxtimes H$ are finite, undirected, simple, connected, regular graphs satisfying:
1. $K_3 \notin \mathfrak{N}$;
2. $P_{10} \notin \mathfrak{N}$;
3. $K_3 \boxtimes P_{10} \in \mathfrak{N}_{11} \subseteq \mathfrak{N}$ (and hence $w(K_3 \boxtimes P_{10}) = 11$).

This resolves Problem 4 (Section 6, lines 890–893) of Petrosyan (`arXiv:0911.4459v2`; *Discuss. Math. Graph Theory* **31**(2), 2011, 357–373, `doi:10.7151/dmgt.1551`), restated as open Problem 3 in Petrosyan–Khachatrian–Yepremyan–Tananyan (`arXiv:1110.1165v2`, *CSIT 2011*, p. 3, §5).

---

## Notation and Lemma 1 (Asratian–Kamalian Necessary Condition)

For a proper edge coloring $\alpha$ of a finite simple graph $F$ and a vertex $v \in V(F)$, let $S(v, \alpha)$ denote the set of colors of edges incident to $v$. Let $\mathfrak{N}_t$ ($t \ge 1$) be the class of graphs admitting an interval $t$-coloring, $\mathfrak{N} = \bigcup_{t \ge 1} \mathfrak{N}_t$, and for $F \in \mathfrak{N}$ let $w(F) = \min\{t \ge 1 : F \in \mathfrak{N}_t\}$.

**Lemma 1.** Let $F$ be a finite, simple, $r$-regular graph ($r \ge 1$) with $E(F) \ne \emptyset$. If $F \in \mathfrak{N}$, then $F$ admits a proper $r$-edge-coloring (i.e., $\chi'(F) = r$).

*Proof.* Let $\alpha : E(F) \to \{1, \dots, t\}$ be an interval $t$-coloring of $F$. Define $\beta : E(F) \to \{0, 1, \dots, r - 1\}$ by $\beta(e) := \alpha(e) \bmod r$. For every vertex $v \in V(F)$, the set $S(v, \alpha)$ consists of $r$ consecutive integers, so their residues modulo $r$ are pairwise distinct (covering all of $\{0, 1, \dots, r - 1\}$). Hence $\beta$ is a proper $r$-edge-coloring of $F$. $\square$

*(Conversely, if an $r$-regular graph $F$ with $r \ge 1$ and $V(F) \ne \emptyset$ admits a proper $r$-edge-coloring $\gamma : E(F) \to \{1, \dots, r\}$, then every color appears at every vertex — hence on at least one edge — and the set of colors incident to every vertex is exactly $\{1, \dots, r\}$, a contiguous interval. Since every proper edge coloring requires at least $\Delta(F) = r$ colors, $\gamma$ is an interval $r$-coloring and $F \in \mathfrak{N}_r \subseteq \mathfrak{N}$ with $w(F) = r$.)*

---

## Lemma 2 ($K_3 \notin \mathfrak{N}$)

The triangle $K_3$ is finite, simple, connected, and $2$-regular. Any two edges of $K_3$ share a vertex, so no proper $2$-edge-coloring of $K_3$ exists ($\chi'(K_3) = 3 > 2$). By Lemma 1, $K_3 \notin \mathfrak{N}$. $\square$

---

## Lemma 3 ($P_{10} \notin \mathfrak{N}$)

Label the vertices of the Petersen graph $P_{10}$ by $\{0, 1, \dots, 9\}$ with its $15$ edges consisting of:
- outer $5$-cycle: $\{0, 1\}, \{1, 2\}, \{2, 3\}, \{3, 4\}, \{4, 0\}$;
- spokes: $\{0, 5\}, \{1, 6\}, \{2, 7\}, \{3, 8\}, \{4, 9\}$;
- inner $5$-cycle: $\{5, 7\}, \{7, 9\}, \{9, 6\}, \{6, 8\}, \{8, 5\}$.

Then $P_{10}$ is finite, simple, connected, and $3$-regular. We prove that $P_{10}$ has no proper $3$-edge-coloring.

*Proof.* Suppose for contradiction that $P_{10}$ has a proper $3$-edge-coloring with color classes $M_1, M_2, M_3$. Since $P_{10}$ is $3$-regular, each $M_c$ is a perfect matching of $P_{10}$ (covering all $10$ vertices). Consider the cut between the outer $5$-cycle $O = \{0, 1, 2, 3, 4\}$ and the inner $5$-cycle $I = \{5, 6, 7, 8, 9\}$, which consists precisely of the $5$ spokes. Every edge of $M_c$ with both endpoints in $O$ covers $2$ vertices of $O$, so since $|O| = 5$ is odd, each $M_c$ contains an odd number of spokes.

Three positive odd integers summing to $5$ must be $(3, 1, 1)$ up to reordering. Relabeling colors, assume $M_1$ contains exactly $3$ spokes. The remaining $2$ vertices of $O$ must be matched to each other by an edge of $M_1$ lying in the outer $5$-cycle $O$. Hence those $2$ vertices are adjacent in the cyclic order $(0, 1, 2, 3, 4)$, say $\{a, a+1 \bmod 5\}$. Then the $2$ vertices of $I$ not covered by the $3$ spokes of $M_1$ are $\{a+5, (a+1 \bmod 5) + 5\}$, which must be joined by an edge of $M_1$ in the inner $5$-cycle $I$. However, in the inner $5$-cycle $(5, 7, 9, 6, 8)$, the neighbors of $a+5$ are $5 + (a \pm 2 \bmod 5)$, never $5 + (a + 1 \bmod 5)$. Contradiction.

Thus $\chi'(P_{10}) > 3$, and by Lemma 1, $P_{10} \notin \mathfrak{N}$. $\square$

---

## Proposition 4 ($K_3 \boxtimes P_{10} \in \mathfrak{N}_{11} \subseteq \mathfrak{N}$)

Label the vertices of $K_3$ by $\{0, 1, 2\}$ (edges $\{0,1\}, \{1,2\}, \{0,2\}$) and the vertices of $P_{10}$ by $\{0, 1, \dots, 9\}$ as in Lemma 3. Write the vertex $(u, v) \in V(K_3) \times V(P_{10})$ compactly as the two-character pair `uv` (e.g., `27` denotes $(2, 7)$).

By the definition of the strong product, $K_3 \boxtimes P_{10}$ has $|V| = 3 \times 10 = 30$ vertices, is simple and connected (since $K_3$ and $P_{10}$ are connected and $K_3 \boxtimes P_{10}$ contains all Cartesian-product edges), and is $r$-regular with
$$r = 2 + 3 + 2 \cdot 3 = 11, \qquad |E(K_3 \boxtimes P_{10})| = \frac{30 \times 11}{2} = 165.$$

Define an edge coloring $\alpha : E(K_3 \boxtimes P_{10}) \to \{1, 2, \dots, 11\}$ by assigning color $c$ to all $15$ edges of the set $M_c$ listed below:

- **Color 1:** `(00,01), (02,11), (03,24), (04,14), (05,20), (06,08), (07,19), (09,17), (10,15), (12,22), (13,23), (16,28), (18,25), (21,26), (27,29)`
- **Color 2:** `(00,04), (01,02), (03,23), (05,17), (06,09), (07,22), (08,13), (10,11), (12,27), (14,19), (15,18), (16,21), (20,24), (25,28), (26,29)`
- **Color 3:** `(00,05), (01,10), (02,07), (03,04), (06,11), (08,16), (09,19), (12,21), (13,14), (15,20), (17,22), (18,23), (24,29), (25,27), (26,28)`
- **Color 4:** `(00,10), (01,20), (02,03), (04,09), (05,25), (06,26), (07,17), (08,18), (11,16), (12,13), (14,24), (15,27), (19,29), (21,22), (23,28)`
- **Color 5:** `(00,11), (01,06), (02,12), (03,13), (04,20), (05,15), (07,25), (08,28), (09,24), (10,21), (14,23), (16,18), (17,29), (19,26), (22,27)`
- **Color 6:** `(00,14), (01,22), (02,13), (03,18), (04,29), (05,10), (06,21), (07,27), (08,23), (09,16), (11,26), (12,17), (15,28), (19,24), (20,25)`
- **Color 7:** `(00,15), (01,16), (02,23), (03,08), (04,24), (05,18), (06,28), (07,12), (09,26), (10,20), (11,21), (13,22), (14,29), (17,25), (19,27)`
- **Color 8:** `(00,20), (01,21), (02,27), (03,28), (04,10), (05,08), (06,16), (07,29), (09,14), (11,12), (13,24), (15,25), (17,19), (18,26), (22,23)`
- **Color 9:** `(00,21), (01,12), (02,22), (03,14), (04,19), (05,07), (06,18), (08,26), (09,27), (10,25), (11,20), (13,28), (15,17), (16,29), (23,24)`
- **Color 10:** `(00,24), (01,11), (02,17), (03,22), (04,13), (05,27), (06,19), (07,15), (08,25), (09,29), (10,14), (12,23), (16,26), (18,28), (20,21)`
- **Color 11:** `(00,25), (01,26), (02,21), (03,12), (04,23), (05,28), (06,29), (07,09), (08,15), (10,24), (11,22), (13,18), (14,20), (16,19), (17,27)`

Every pair `(uv, u'v')` listed in $M_1, \dots, M_{11}$ satisfies either $u = u'$ and $vv' \in E(P_{10})$, or $v = v'$ and $u \ne u'$, or $u \ne u'$ and $vv' \in E(P_{10})$, so $M_c \subseteq E(K_3 \boxtimes P_{10})$. Each $M_c$ contains every one of the $30$ vertices exactly once (so each $M_c$ is a perfect matching of size $15$), and the $11$ sets $M_1, \dots, M_{11}$ are pairwise disjoint. Thus $\left|\bigcup_{c=1}^{11} M_c\right| = 11 \times 15 = 165 = |E(K_3 \boxtimes P_{10})|$, so $\alpha$ is a proper $11$-edge-coloring of $K_3 \boxtimes P_{10}$ in which every color $1, \dots, 11$ is used (15 times) and every vertex has incident color set $S((u,v), \alpha) = \{1, 2, \dots, 11\}$.

Therefore $\alpha$ is an interval $11$-coloring of $K_3 \boxtimes P_{10}$, so $K_3 \boxtimes P_{10} \in \mathfrak{N}_{11} \subseteq \mathfrak{N}$ (and $w(K_3 \boxtimes P_{10}) = 11$ since $\Delta(K_3 \boxtimes P_{10}) = 11$).

All claims above (including exhaustive non-$2$-edge-colorability of $K_3$, exhaustive non-$3$-edge-colorability of $P_{10}$, exact construction of $K_3 \boxtimes P_{10}$, and complete verification of $M_1, \dots, M_{11}$) are independently verified by `verify.py`. $\blacksquare$
