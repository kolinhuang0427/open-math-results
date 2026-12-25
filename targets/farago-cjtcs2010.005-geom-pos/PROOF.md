# Disproof of Open Problem 2 (Faragó, CJTCS 2010, Art. 5)

## Target Statement

From Section 5 (p. 14) of András Faragó, *"On the Structure of Classes of Random Graphs"*, *CJTCS* 2010, Article 5 (`doi:10.4086/cjtcs.2010.005`):

> **Open problem 2.** Is it true that in every local and name invariant geometric model the edges are positively correlated? In other words, does $\mathbf{GEOM}(loc, inv) \preceq \mathbf{POS}$ hold? Or does at least $\mathbf{GEOM}(loc, free) \preceq \mathbf{POS}$ hold?

**Theorem.** Both containments are **false**:
$$\mathbf{GEOM}(loc, inv) \not\preceq \mathbf{POS} \qquad\text{and}\qquad \mathbf{GEOM}(loc, free) \not\preceq \mathbf{POS}.$$
In fact, a single model $M^* \in \mathbf{GEOM}(loc, inv) \cap \mathbf{GEOM}(loc, free)$ admits no model $\widetilde{M} \in \mathbf{POS}$ with $\widetilde{M} \sim M^*$ (even under Definition 2.3 isomorphism equivalence).

---

## Proof

### 1. Construction of $M^*$

Define the random complete bipartite graph model $M^* = (G_n^*; n \in \mathbb{N})$ as follows:
- **Domain:** $S = \{0, 1\}$.
- **Node variables:** $X_1, X_2, \dots$ are i.i.d. $\mathrm{Bernoulli}(1/2)$ random variables on $S$, i.e., mutually independent with $\Pr(X_i = 0) = \Pr(X_i = 1) = 1/2$ for all $i \ge 1$.
- **Edge functions:** For every $n \in \mathbb{N}$ and all $1 \le i \neq j \le n$, set
  $$f^{(n)}(x, y, z) = \mathbf{1}[x \neq y] \in \{0, 1\}, \qquad Y_{ij}^{(n)} = f^{(n)}(X_i, X_j, \xi_{ij}) = \mathbf{1}[X_i \neq X_j].$$
  (The independent randomization $\xi_{ij}$ is unused, and loops are excluded since $i \neq j$.)

We verify membership in both subclasses:
1. **Undirectedness (Section 2.2):** $\mathbf{1}[X_i \neq X_j] = \mathbf{1}[X_j \neq X_i]$, so $Y_{ij}^{(n)} = Y_{ji}^{(n)}$.
2. **Locality (Definition 2.5):** $Y_{ij}^{(n)}$ is given by the single function $f^{(n)}(X_i, X_j, \xi_{ij})$ independent of $i, j$ and all other node variables $X_k$ ($k \notin \{i, j\}$). Hence $M^* \in \mathbf{GEOM}(loc)$.
3. **Freeness (Definition 2.8):** $X_1, X_2, \dots$ are mutually independent. Hence $M^* \in \mathbf{GEOM}(loc, free)$.
4. **Name invariance (Definitions 2.6–2.7):** Every i.i.d. sequence is exchangeable (for any $n$ and permutation $\sigma$ of $[n]$, $(X_{\sigma(1)}, \dots, X_{\sigma(n)})$ has the same uniform distribution $2^{-n}$ on $\{0,1\}^n$ as $(X_1, \dots, X_n)$). Hence $M^* \in \mathbf{GEOM}(loc, inv)$.

Thus $M^* \in \mathbf{GEOM}(loc, inv) \cap \mathbf{GEOM}(loc, free)$.

### 2. Direct failure of $\mathbf{POS}$ for $M^*$ ($n \ge 3$)

For any $n \ge 3$, consider the three distinct edges $e_{12}, e_{23}, e_{13}$ on vertices $\{1, 2, 3\}$. Each edge has marginal probability
$$\Pr(e_{ij} = 1) = \Pr(X_i \neq X_j) = \frac{1}{2},$$
so $\Pr(e_{12})\Pr(e_{23})\Pr(e_{13}) = (1/2)^3 = 1/8$. On the other hand, the event $\{e_{12} = e_{23} = e_{13} = 1\} = \{X_1 \neq X_2,\, X_2 \neq X_3,\, X_1 \neq X_3\}$ is empty because $X_1, X_2, X_3$ take values in the $2$-element set $\{0,1\}$ (by the pigeonhole principle, at least two coincide). Hence
$$\Pr(e_{12}, e_{23}, e_{13}) = 0 < \frac{1}{8} = \Pr(e_{12})\Pr(e_{23})\Pr(e_{13}),$$
so $M^* \notin \mathbf{POS}$ (Definition 2.14).

### 3. Failure of $\mathbf{POS}$ up to isomorphism equivalence $\sim$ (Definition 2.3–2.4)

To rule out the stronger possibility that some relabeled (possibly non-symmetric) model $\widetilde{M} \in \mathbf{POS}$ satisfies $\widetilde{M} \sim M^*$, suppose for contradiction that $\widetilde{M} = (\widetilde{G}_n; n \in \mathbb{N}) \in \mathbf{POS}$ satisfies $\widetilde{M} \sim M^*$.

Fix any $n \ge 4$ (for concreteness, $n = 4$ suffices). For every realization $(X_1, \dots, X_n) \in \{0,1\}^n$, letting $r = |\{i \in [n] : X_i = 0\}|$, the graph $G_n^*$ is the complete bipartite graph $K_{r, n-r}$ (with $K_{0,n} = \overline{K}_n$). Consequently:
1. Every realization of $G_n^*$ is bipartite and therefore contains no triangle ($K_3$).
2. $\Pr(G_n^* \cong K_{1, n-1}) = \Pr(r \in \{1, n-1\}) = \frac{2n}{2^n} > 0$ (for $n = 4$: $\frac{8}{16} = \frac{1}{2}$).
3. $\Pr(G_n^* \cong K_{2, n-2}) = \Pr(r \in \{2, n-2\}) > 0$ (exact value: $\frac{\binom{4}{2}}{16} = \frac{3}{8}$ for $n = 4$, and $\frac{2\binom{n}{2}}{2^n}$ for $n \ge 5$).

Since $\widetilde{M} \sim M^*$ (Definition 2.3), $\widetilde{G}_n$ has the same probability distribution over isomorphism classes of $n$-vertex graphs as $G_n^*$. Hence:
1. $\Pr(\widetilde{G}_n \text{ contains } K_3) = 0$;
2. there exists a labeled graph $H_1$ on $[n]$ with $H_1 \cong K_{1, n-1}$ and $\Pr(\widetilde{G}_n = H_1) > 0$;
3. there exists a labeled graph $H_2$ on $[n]$ with $H_2 \cong K_{2, n-2}$ and $\Pr(\widetilde{G}_n = H_2) > 0$.

Let $a \in [n]$ be a center vertex of the star $H_1$ (adjacent in $H_1$ to every vertex in $[n] \setminus \{a\}$; unique for $n \ge 3$). Let $(A, B)$ be the bipartition of $H_2$ with $|A| = 2$ and $|B| = n - 2 \ge 2$. Consider the graph $H_2 - a$ obtained by deleting vertex $a$:
- If $a \in A$, then $|A \setminus \{a\}| = 1$ and $|B| = n - 2 \ge 2$, so $H_2 - a \cong K_{1, n-2}$ has $n - 2 \ge 2$ edges.
- If $a \in B$, then $|A| = 2$ and $|B \setminus \{a\}| = n - 3 \ge 1$, so $H_2 - a \cong K_{2, n-3}$ has $2(n - 3) \ge 2$ edges.

In both cases, $H_2 - a$ contains at least one edge $bc \in E(H_2)$ with distinct $b, c \in [n] \setminus \{a\}$. Because $a$ is the center of $H_1$, both $ab$ and $ac$ belong to $E(H_1)$.

Now let $\widetilde{e}_1, \widetilde{e}_2, \widetilde{e}_3$ be the edge indicators of the three distinct edges $ab, ac, bc$ in $\widetilde{G}_n$. Then:
$$\Pr(\widetilde{e}_1 = 1) \ge \Pr(\widetilde{G}_n = H_1) > 0, \qquad \Pr(\widetilde{e}_2 = 1) \ge \Pr(\widetilde{G}_n = H_1) > 0, \qquad \Pr(\widetilde{e}_3 = 1) \ge \Pr(\widetilde{G}_n = H_2) > 0,$$
so $\Pr(\widetilde{e}_1)\Pr(\widetilde{e}_2)\Pr(\widetilde{e}_3) > 0$. On the other hand, $\{\widetilde{e}_1 = \widetilde{e}_2 = \widetilde{e}_3 = 1\}$ implies that $\{a, b, c\}$ induces a triangle $K_3$ in $\widetilde{G}_n$, whence
$$\Pr(\widetilde{e}_1, \widetilde{e}_2, \widetilde{e}_3) \le \Pr(\widetilde{G}_n \text{ contains } K_3) = 0 < \Pr(\widetilde{e}_1)\Pr(\widetilde{e}_2)\Pr(\widetilde{e}_3).$$
This contradicts $\widetilde{M} \in \mathbf{POS}$ (Definition 2.14).

Therefore no $\widetilde{M} \in \mathbf{POS}$ satisfies $\widetilde{M} \sim M^*$. Since $M^* \in \mathbf{GEOM}(loc, inv)$ and $M^* \in \mathbf{GEOM}(loc, free)$, Definition 2.4 yields both
$$\mathbf{GEOM}(loc, inv) \not\preceq \mathbf{POS} \qquad\text{and}\qquad \mathbf{GEOM}(loc, free) \not\preceq \mathbf{POS}. \qquad\square$$

---

## Sharpness Remarks (not needed for the disproof)

1. **$n = 4$ is minimal for $M^*$ under $\sim$:** For $n = 1, 2$, $G_n^*$ has at most one edge so $\mathbf{POS}$ holds vacuously. For $n = 3$, $G_3^*$ is isomorphic to $\overline{K}_3$ with probability $1/4$ and to $P_3$ with probability $3/4$. The non-symmetric distribution $\widetilde{G}_3$ placing probability $1/4$ on $\emptyset$ and $3/4$ on the single labeled path $\{e_{13}, e_{23}\}$ has the same isomorphism-class distribution and satisfies $\mathbf{POS}$ (since $p_{12} = 0$, $p_{13} = p_{23} = 3/4$, and $\Pr(e_{13}, e_{23}) = 3/4 \ge 9/16 = p_{13} p_{23}$).

2. **Behavior for pairs of edges ($k = 2$):** If Definition 2.14 were weakened to $k = 2$ only:
   - For every $M \in \mathbf{GEOM}(loc, inv)$, pairwise positive correlation $\Pr(e_1, e_2) \ge \Pr(e_1)\Pr(e_2)$ actually **holds** directly for $M$ (without passing to $\sim$):
     - *Adjacent edges* $e_{12}, e_{13}$: fix $X_1$; as in the proof of Theorem 3.4 (p. 10), $e_j = f^{(n)}(X_1, X_j, \xi_{1j})$ ($j = 2, 3, \dots$) is an infinite exchangeable $\{0,1\}$-valued sequence, so by de Finetti's theorem (pp. 9–10) there is $\eta \in [0,1]$ such that $\Pr(e_{12}, e_{13}) = \mathbb{E}[\xi^2] \ge (\mathbb{E}[\xi])^2 = \Pr(e_{12})\Pr(e_{13})$ where $\xi = \Pr(e_2 = 1 \mid \eta)$.
     - *Disjoint edges* $e_{12}, e_{34}$: the sequence $g_m = f^{(n)}(X_{2m-1}, X_{2m}, \xi_{2m-1,2m})$ ($m = 1, 2, \dots$) is also an infinite exchangeable $\{0,1\}$-valued sequence, so de Finetti's theorem again gives $\Pr(e_{12}, e_{34}) = \Pr(g_1 = g_2 = 1) = \mathbb{E}[\zeta^2] \ge (\mathbb{E}[\zeta])^2 = \Pr(e_{12})\Pr(e_{34})$ where $\zeta = \Pr(g_1 = 1 \mid \eta')$.
     (For $M^*$ specifically, pairs of distinct edges are in fact independent: $\Pr(e_1, e_2) = 1/4 = (1/2)^2$ for both adjacent and disjoint pairs.)
   - For $\mathbf{GEOM}(loc, free)$ (Definition 2.8, which does not require identical distributions), even $k = 2$ fails directly: take $S = \{0,1\}$, $X_1 \sim \mathrm{Bernoulli}(1/2)$, $X_2 \equiv 0$, $X_3 \equiv 1$, $X_i \equiv 0$ for $i \ge 4$, and $f^{(n)}(x,y,z) = \mathbf{1}[x = y]$. Then for every $n \ge 3$, $\Pr(e_{12}) = \Pr(e_{13}) = 1/2$ while $\Pr(e_{12}, e_{13}) = 0 < 1/4$. (Here $n = 3$ still has a deterministic $K_2 \cup K_1$ representative under $\sim$, so this remark concerns $M$ directly rather than $\preceq$.)
