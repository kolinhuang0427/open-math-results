# Counterexample to $f(n) \le 2^n - 1$ for Locally Equivalent Matroid Transversals

## Statement Refuted

In D. Fon-Der-Flaass, *"Local equivalence of transversals in matroids"*, *Electron. J. Combin.* **3** (1996), `#R24`, pp. 1–7 (`doi:10.37236/1248`), Section 3 (p. 5) defines $f(n)$ as the maximum possible distance (under single-coordinate local replacements) between any two locally equivalent independent transversals $(v_1, \dots, v_n)$ of any system $\mathcal{V} = (V_1, \dots, V_n)$ of $n$ subsets in any matroid $M$. Page 6 concludes with the conjecture:

> Finally, I conjecture that $f(n) \le 2^n - 1$.

## Explicit Counterexample at $n = 3$ ($f(3) \ge 9 > 7$)

Let $M$ be the linear matroid over $\mathbb{F}_2$ on the $6$-element ground set
$$U = \{a,\, b,\, c,\, d,\, e,\, f\} \subset \mathbb{F}_2^3,$$
where
$$\begin{aligned}
a &= (1, 0, 0), & b &= (1, 1, 0), & c &= (0, 0, 1), \\
d &= (0, 1, 1), & e &= (1, 0, 1), & f &= (1, 1, 1).
\end{aligned}$$
Because $M$ is defined by linear independence over $\mathbb{F}_2$, $M$ is a simple binary matroid of rank $3$. Its independent $3$-element sets are precisely the triples $\{u, v, w\} \subseteq U$ with $\det(u, v, w) \equiv 1 \pmod{2}$.

Define the set system $\mathcal{V} = (V_1, V_2, V_3)$ by
$$V_1 = \{a,\, b\}, \qquad V_2 = \{c,\, d,\, e\}, \qquad V_3 = \{c,\, d,\, e,\, f\}.$$
*(Just as in Example 1 on p. 5 of Fon-Der-Flaass, where $V_1$ and $V_2$ overlap, the sets need not be disjoint. If pairwise disjoint sets are desired, take the $9$-element binary vector matroid with disjoint columns $V_1 = \{a_1, b_1\}$, $V_2 = \{c_2, d_2, e_2\}$, $V_3 = \{c_3, d_3, e_3, f_3\}$ labeled by the exact same vectors in $\mathbb{F}_2^3$: parallel pairs are linearly dependent, so the independent transversals and their adjacency graph are identically isomorphic.)*

### Complete Enumeration of the 12 Independent Transversals

There are $|V_1| \cdot |V_2| \cdot |V_3| = 2 \cdot 3 \cdot 4 = 24$ tuples $(v_1, v_2, v_3) \in V_1 \times V_2 \times V_3$. The $12$ linearly **dependent** triples are:
- $6$ triples with a repeated vector ($v_2 = v_3 \in \{c, d, e\}$, with $v_1 \in \{a, b\}$);
- $6$ triples of three distinct vectors whose $\mathbb{F}_2$-sum is $(0, 0, 0)$:
  - $(a, c, e)$ since $a + c + e = (0,0,0)$;
  - $(a, d, f)$ since $a + d + f = (0,0,0)$;
  - $(a, e, c)$ since $a + e + c = (0,0,0)$;
  - $(b, c, f)$ since $b + c + f = (0,0,0)$;
  - $(b, d, e)$ since $b + d + e = (0,0,0)$;
  - $(b, e, d)$ since $b + e + d = (0,0,0)$.

The remaining **$12$ independent transversals** and all their exact local-replacement adjacencies (pairs differing in exactly one coordinate) are:

| Label | Transversal $(v_1, v_2, v_3)$ | $\det \bmod 2$ | Neighbors (changing coord $1$, $2$, or $3$) |
| :--- | :--- | :---: | :--- |
| $t_0$ | $(a, d, e)$ | $1$ | $t_1$ (coord 3) |
| $t_1$ | $(a, d, c)$ | $1$ | $t_0$ (coord 3), $t_2$ (coord 1) |
| $t_2$ | $(b, d, c)$ | $1$ | $t_1$ (coord 1), $t_{3a}$ (coord 3), $t_{3b}$ (coord 2) |
| $t_{3a}$ | $(b, d, f)$ | $1$ | $t_2$ (coord 3), $t_4$ (coord 2) |
| $t_{3b}$ | $(b, e, c)$ | $1$ | $t_2$ (coord 2), $t_4$ (coord 3) |
| $t_4$ | $(b, e, f)$ | $1$ | $t_{3a}$ (coord 2), $t_{3b}$ (coord 3), $t_5$ (coord 1) |
| $t_5$ | $(a, e, f)$ | $1$ | $t_4$ (coord 1), $t_{6a}$ (coord 2), $t_{6b}$ (coord 3) |
| $t_{6a}$ | $(a, c, f)$ | $1$ | $t_5$ (coord 2), $t_7$ (coord 3) |
| $t_{6b}$ | $(a, e, d)$ | $1$ | $t_5$ (coord 3), $t_7$ (coord 2) |
| $t_7$ | $(a, c, d)$ | $1$ | $t_{6a}$ (coord 3), $t_{6b}$ (coord 2), $t_8$ (coord 1) |
| $t_8$ | $(b, c, d)$ | $1$ | $t_7$ (coord 1), $t_9$ (coord 3) |
| $t_9$ | $(b, c, e)$ | $1$ | $t_8$ (coord 3) |

*(Note: verify each missing edge directly: for instance, from $t_0 = (a, d, e)$, changing coord 1 yields $(b, d, e)$ which is dependent; changing coord 2 yields $(a, c, e)$ or $(a, e, e)$, both dependent; changing coord 3 yields $(a, d, d)$ or $(a, d, f)$, both dependent, leaving only $(a, d, c) = t_1$.)*

### Distance Proof

The adjacency graph consists of a single connected component on these $12$ vertices partitioned into distance layers from $t_0$:
$$L_0 = \{t_0\},\quad L_1 = \{t_1\},\quad L_2 = \{t_2\},\quad L_3 = \{t_{3a}, t_{3b}\},\quad L_4 = \{t_4\},$$
$$L_5 = \{t_5\},\quad L_6 = \{t_{6a}, t_{6b}\},\quad L_7 = \{t_7\},\quad L_8 = \{t_8\},\quad L_9 = \{t_9\}.$$
Every edge in the table above joins vertices between consecutive layers $L_i$ and $L_{i+1}$ (there are no intra-layer edges and no edges skipping a layer). Therefore:
- $t_0 = (a, d, e)$ and $t_9 = (b, c, e)$ are locally equivalent (connected, for example, by $t_0 - t_1 - t_2 - t_{3a} - t_4 - t_5 - t_{6a} - t_7 - t_8 - t_9$);
- every path between $t_0$ and $t_9$ has length at least $9$, so $\mathrm{dist}(t_0, t_9) = 9$.

Consequently,
$$f(3) \ge 9 > 7 = 2^3 - 1,$$
disproving the conjecture $f(n) \le 2^n - 1$. $\blacksquare$

## Verification Summary

[verify.py](verify.py) (pure integer arithmetic, zero floats/rationals/external packages) independently verifies:
1. All three matroid independent-set axioms (I1, I2, I3) exhaustively over all $2^6 = 64$ subsets of $U$ (and all $2^9 = 512$ subsets of the disjoint parallel-copy ground set $U_{\mathrm{disj}}$).
2. Complete enumeration of all $24$ tuples in $V_1 \times V_2 \times V_3$, confirming exactly $12$ independent and $12$ dependent transversals matching the table above.
3. Exact adjacency graph, single connected component of size $12$, layer structure $L_0, \dots, L_9$, exact all-pairs shortest-path diameter $9$, and $\mathrm{dist}(t_0, t_9) = 9 > 7 = 2^3 - 1$ (on both the $6$-element overlapping system and the $9$-element disjoint parallel-copy system).
4. Dropping any single element from $V_2$ or $V_3$ strictly reduces the maximum finite distance below $9$ (and all subsets satisfy Rado's condition (1) because transversals exist).

## Scope and Non-Claims

- Disproves $f(n) \le 2^n - 1$ at $n = 3$ ($f(3) \ge 9 > 7$).
- Does not settle whether $f(n)$ is finite for all $n$ (the first conjecture on p. 5).
- Does not determine whether $f(3) = 9$ or whether $12$ transversals / $6$ ground elements are minimal for distance $\ge 8$ or $9$.
- The 9-element disjoint presentation contains parallel pairs (non-simple); no simple pairwise-disjoint counterexample at $n = 3$ is presented here.
- Internal proof and exact integer verification are not external peer review or a Lean formalization.
