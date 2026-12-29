# Strict Separation: $\mathrm{hbramble\text{-}no}(H_7) = 2 < 3 = \mathrm{mw}(H_7)$

**Answer to Adler–Gottlob–Grohe (2005, Theorem 8; *EuroComb 2005*, DMTCS proc. AE, pp. 5–10, `doi:10.46298/dmtcs.3424`, p. 9):** **Yes.** There exists a hypergraph $H$ for which the second inequality in
$$\mathrm{hlink}(H) \le \mathrm{hbramble\text{-}no}(H) \le \mathrm{mw}(H) \le \mathrm{ghw}(H) \le \mathrm{hw}(H) \le 3 \cdot \mathrm{hlink}(H) + 1$$
is strict. In fact, there is a simple, connected, Sperner, vertex- and edge-minimal $7$-vertex, $9$-edge hypergraph $H_7$ satisfying
$$\mathrm{hlink}(H_7) = \mathrm{hbramble\text{-}no}(H_7) = 2 \;<\; 3 = \mathrm{mw}(H_7) = \mathrm{ghw}(H_7) = \mathrm{hw}(H_7).$$

---

## 1. Definitions (verbatim from Adler–Gottlob–Grohe 2005, §§2–5)

Let $H = (V, E)$ be a finite hypergraph with $V \neq \emptyset$ and $E \subseteq 2^V$.
- The **primal graph** of $H$ is $\underline{H} = (V, \{\{u, v\} : u \neq v,\; \exists e \in E,\; \{u, v\} \subseteq e\})$.
- A subset $C \subseteq V$ is **connected** (in $H$) if the induced subhypergraph $H[C] = (C, \{e \cap C : e \in E\})$ has a connected primal graph (equivalently, $\underline{H}[C]$ is connected). For $X \subseteq V$, we write $H \setminus X := H[V \setminus X]$.
- Sets $X_1, X_2 \subseteq V$ **touch** if $X_1 \cap X_2 \neq \emptyset$ or there exists $e \in E$ with $e \cap X_1 \neq \emptyset$ and $e \cap X_2 \neq \emptyset$. (Equivalently, $X_1$ meets the closed primal neighborhood $N_{\underline{H}}[X_2]$.)
- A **bramble** of $H$ is a collection $\mathcal{B}$ of pairwise touching connected subsets of $V$. (Since $\emptyset$ touches nothing, all elements of a nonempty bramble are nonempty; the empty bramble has hyper-order $0$.)
- The **hyper-order** of $\mathcal{B}$ is the least integer $k \ge 0$ for which there exists $R \subseteq E$ with $|R| = k$ and $(\bigcup R) \cap X \neq \emptyset$ for all $X \in \mathcal{B}$.
- The **hyperbramble number** $\mathrm{hbramble\text{-}no}(H)$ is the maximum hyper-order over all brambles of $H$.
- The **Robber and $k$ Marshals Game** on $H$ is played by Player I ($k$ marshals) and Player II (robber). At each step the marshals occupy a subset $M \subseteq E$ with $|M| \le k$ and the robber occupies a vertex $r \in V \setminus \bigcup M$. In a move, some of the marshals fly to new hyperedges so the marshals occupy $N \subseteq E$ with $|N| \le k$. Seeing $N$ before landing, the robber may run arbitrarily fast along paths of $H$ avoiding $(\bigcup M) \cap (\bigcup N)$ — the vertices occupied by a marshal both before and after the flight — to a vertex $r' \in V \setminus \bigcup N$. (Note: under the weaker-for-marshals convention blocking only $\bigcup(M \cap N) \subseteq (\bigcup M) \cap (\bigcup N)$, the robber has a superset of legal paths.) Player I wins by capturing the robber (leaving no reachable vertex outside $\bigcup N$); Player II wins by eluding capture forever. The **marshal-width** $\mathrm{mw}(H)$ is the least integer $k$ for which Player I has a winning strategy.

---

## 2. The Counterexample $H_7$

Let $V = \{0, 1, 2, 3, 4, 5, 6\}$ and $E = \{e_0, e_1, \dots, e_8\}$, where:
$$\begin{aligned}
e_0 &= \{1, 2\}, & e_1 &= \{1, 5\}, & e_2 &= \{2, 6\}, \\
e_3 &= \{3, 4\}, & e_4 &= \{3, 5\}, & e_5 &= \{4, 6\}, \\
e_6 &= \{5, 6\}, & e_7 &= \{0, 1, 3\}, & e_8 &= \{0, 2, 4\}.
\end{aligned}$$
$H_7$ is a simple Sperner hypergraph (no edge is a subset of another), has edge sizes $(2,2,2,2,2,2,2,3,3)$ and vertex degrees $(2,3,3,3,3,3,3)$, and admits the automorphisms $(1\;2)(3\;4)(5\;6)$ and $(1\;3)(2\;4)$. Its closed primal neighborhoods $N[v] = \bigcup\{e \in E : v \in e\}$ are:
$$\begin{aligned}
N[0] &= \{0, 1, 2, 3, 4\}, & N[1] &= \{0, 1, 2, 3, 5\}, & N[2] &= \{0, 1, 2, 4, 6\}, \\
N[3] &= \{0, 1, 3, 4, 5\}, & N[4] &= \{0, 2, 3, 4, 6\}, & N[5] &= \{1, 3, 5, 6\}, \\
N[6] &= \{2, 4, 5, 6\}.
\end{aligned}$$

---

## 3. Proof that $\mathrm{hbramble\text{-}no}(H_7) = 2$

**Lower bound ($\mathrm{hbramble\text{-}no}(H_7) \ge 2$).** Consider $\mathcal{B}_2 = \{\{0\}, \{1\}, \{2\}\}$. Each set is a connected singleton. They pairwise touch via $e_7 = \{0,1,3\}$ (for $\{0\},\{1\}$), $e_8 = \{0,2,4\}$ (for $\{0\},\{2\}$), and $e_0 = \{1,2\}$ (for $\{1\},\{2\}$). No single edge in $E$ contains $\{0,1,2\}$. Hence $\mathcal{B}_2$ has hyper-order $2$, so $\mathrm{hbramble\text{-}no}(H_7) \ge 2$.

**Upper bound ($\mathrm{hbramble\text{-}no}(H_7) \le 2$).** Suppose for contradiction that $\mathcal{B}$ is a bramble of $H_7$ of hyper-order at least $3$. Then for every pair $R \subseteq E$ with $|R| = 2$, there exists a connected set $X \in \mathcal{B}$ with $X \cap (\bigcup R) = \emptyset$. Consider four pairs:

1. $R_1 = \{e_6, e_7\} = \{\{5,6\}, \{0,1,3\}\}$ has complement $V \setminus \bigcup R_1 = \{2, 4\}$. Thus $\mathcal{B}$ contains some nonempty $A \subseteq \{2, 4\}$.
2. $R_2 = \{e_6, e_8\} = \{\{5,6\}, \{0,2,4\}\}$ has complement $V \setminus \bigcup R_2 = \{1, 3\}$. Thus $\mathcal{B}$ contains some nonempty $B \subseteq \{1, 3\}$.
3. $R_3 = \{e_1, e_8\} = \{\{1,5\}, \{0,2,4\}\}$ has complement $V \setminus \bigcup R_3 = \{3, 6\}$. Since $6 \notin N[3] = \{0,1,3,4,5\}$, the subset $\{3,6\}$ is disconnected in $H_7$, so its only nonempty connected subsets are $\{3\}$ and $\{6\}$. Thus $\{3\} \in \mathcal{B}$ or $\{6\} \in \mathcal{B}$. However, $N[6] = \{2,4,5,6\}$ is disjoint from $\{1,3\} \supseteq B$, so $\{6\}$ does not touch $B$. Therefore $\{3\} \in \mathcal{B}$.
4. $R_4 = \{e_5, e_7\} = \{\{4,6\}, \{0,1,3\}\}$ has complement $V \setminus \bigcup R_4 = \{2, 5\}$. Since $5 \notin N[2] = \{0,1,2,4,6\}$, the subset $\{2,5\}$ is disconnected in $H_7$, so $\{2\} \in \mathcal{B}$ or $\{5\} \in \mathcal{B}$.
   - If $\{2\} \in \mathcal{B}$, then $\{2\}$ does not touch $\{3\} \in \mathcal{B}$ since $3 \notin N[2] = \{0,1,2,4,6\}$.
   - If $\{5\} \in \mathcal{B}$, then $\{5\}$ does not touch $A \in \mathcal{B}$ since $N[5] = \{1,3,5,6\}$ is disjoint from $\{2,4\} \supseteq A$.

In both cases we obtain a contradiction. Therefore no bramble of $H_7$ has hyper-order $\ge 3$, so $\mathrm{hbramble\text{-}no}(H_7) = 2$. $\square$

---

## 4. Proof that $\mathrm{mw}(H_7) = \mathrm{ghw}(H_7) = \mathrm{hw}(H_7) = 3$

**Upper bound ($\mathrm{hw}(H_7) \le 3$).** Since $e_6 \cup e_7 \cup e_8 = \{5,6\} \cup \{0,1,3\} \cup \{0,2,4\} = V$, the single-node tree decomposition with bag $B_r = V$ and edge cover $C_r = \{e_6, e_7, e_8\}$ satisfies the special condition trivially and has width $3$. By Theorem 5 of Adler–Gottlob–Grohe (2005), $\mathrm{mw}(H_7) \le \mathrm{ghw}(H_7) \le \mathrm{hw}(H_7) \le 3$.

**Lower bound ($\mathrm{mw}(H_7) \ge 3$).** Define a map $\sigma$ assigning to each of the $\binom{9}{0} + \binom{9}{1} + \binom{9}{2} = 46$ subsets $M \subseteq E$ with $|M| \le 2$ a nonempty connected component $\sigma(M)$ of $H_7 \setminus \bigcup M$:

- For $|M| = 0$: $\sigma(\emptyset) = V$.
- For $|M| = 1$: $\sigma(\{e_i\}) = V \setminus e_i$ for all $0 \le i \le 8$ (each is connected).
- For $|M| = 2$ (all $36$ pairs $\{e_i, e_j\}$):
  - For the $31$ pairs where $H_7 \setminus (e_i \cup e_j)$ is connected, $\sigma(\{e_i, e_j\}) = V \setminus (e_i \cup e_j)$.
  - For the remaining $5$ pairs where $H_7 \setminus (e_i \cup e_j)$ has two connected components:
    $$\begin{aligned}
    \sigma(\{e_0, e_3\}) &= \{5, 6\} && (\text{components: } \{0\}, \{5, 6\}), \\
    \sigma(\{e_1, e_8\}) &= \{3\} && (\text{components: } \{3\}, \{6\}), \\
    \sigma(\{e_2, e_7\}) &= \{4\} && (\text{components: } \{4\}, \{5\}), \\
    \sigma(\{e_4, e_8\}) &= \{1\} && (\text{components: } \{1\}, \{6\}), \\
    \sigma(\{e_5, e_7\}) &= \{2\} && (\text{components: } \{2\}, \{5\}).
    \end{aligned}$$

Notice the exact symmetry of the $4$ singleton states: $\sigma(\{e_1, e_8\}) = \{3\}$, $\sigma(\{e_2, e_7\}) = \{4\}$, $\sigma(\{e_4, e_8\}) = \{1\}$, $\sigma(\{e_5, e_7\}) = \{2\}$ — and notice that $\{3\}$ does not touch $\{2\}$ and $\{4\}$ does not touch $\{1\}$ (which is why $\{\sigma(M)\}$ is not a bramble!). Yet $\sigma$ is a **winning robber strategy** (in fact, even a **hyper-haven**: $M_1 \subseteq M_2 \implies \sigma(M_2) \subseteq \sigma(M_1)$): whenever the marshals occupy $M$ ($|M| \le 2$) and the robber is in $\sigma(M)$, and the marshals fly to $N$ ($|N| \le 2$), there exists a path in $H_7 \setminus ((\bigcup M) \cap (\bigcup N))$ from $\sigma(M)$ to $\sigma(N)$. Since $\sigma(M)$ is connected and disjoint from $\bigcup M$ and $\sigma(N)$ is connected and disjoint from $\bigcup N$, every vertex in $\sigma(M)$ can reach every vertex in $\sigma(N)$ avoiding $(\bigcup M) \cap (\bigcup N)$.

All $46 \times 46 = 2116$ ordered transitions $(M, N)$ can be verified directly (and are exhaustively checked in `verify.py`). The only non-touching pairs among the $46$ components are $(\{e_1, e_8\}, \{e_5, e_7\})$ ($\{3\}$ vs. $\{2\}$) and $(\{e_2, e_7\}, \{e_4, e_8\})$ ($\{4\}$ vs. $\{1\}$); for the first pair:
$$(\bigcup\{e_1, e_8\}) \cap (\bigcup\{e_5, e_7\}) = \{0,1,2,4,5\} \cap \{0,1,3,4,6\} = \{0, 1, 4\},$$
and the path $3 - 5 - 6 - 2$ (using $e_4, e_6, e_2$) avoids $\{0, 1, 4\}$ completely! By the automorphism $(1\;2)(3\;4)(5\;6)$, the second pair uses the path $4 - 6 - 5 - 1$ avoiding $\{0, 2, 3\}$.

Every other pair $(M, N)$ of the $46$ states has $\sigma(M)$ and $\sigma(N)$ touching directly: if $x \in \sigma(M) \cap \sigma(N)$, then $x \notin (\bigcup M) \cap (\bigcup N)$ (trivial length-$0$ path); if $e \in E$ meets $x \in \sigma(M)$ and $y \in \sigma(N)$, then $x \notin \bigcup M$ and $y \notin \bigcup N$, so neither $x$ nor $y$ lies in $(\bigcup M) \cap (\bigcup N)$, giving the length-$1$ path $x - y$.

This confirms $\sigma$ is a valid winning strategy for the robber against $2$ marshals (under both the verbatim blocked set $(\bigcup M) \cap (\bigcup N)$ and the weaker-for-marshals blocked set $\bigcup(M \cap N)$). Note also that starting from $M = \emptyset$, the robber simply picks any vertex of $V$ (or after an opening landing $M_0$ with $|M_0| \le 2$, any vertex of $\sigma(M_0)$). Therefore $\mathrm{mw}(H_7) \ge 3$, and combining with the upper bound gives $\mathrm{mw}(H_7) = \mathrm{ghw}(H_7) = \mathrm{hw}(H_7) = 3$. $\square$

---

## 5. Additional Remarks (verified in `verify.py`)

- **Tightness of the separation at $k = 1$:** For any finite hypergraph $H$, $\mathrm{hbramble\text{-}no}(H) = 1 \iff \mathrm{mw}(H) = 1 \iff \mathrm{hw}(H) = 1$. Indeed, if $\mathrm{hw}(H) > 1$ (i.e., $H$ is not $\alpha$-acyclic), then by Beeri–Fagin–Maier–Yannakakis (1983), either $\underline{H}$ contains a clique $K$ ($|K| \ge 3$) contained in no single hyperedge (so $\{\{v\} : v \in K\}$ is a bramble of hyper-order $\ge 2$), or $\underline{H}$ contains an induced cycle $v_1 - v_2 - \dots - v_\ell - v_1$ with $\ell \ge 4$ (so $\{\{v_1\}, \{v_2, \dots, v_{\ell-1}\}, \{v_\ell\}\}$ is a bramble of hyper-order $\ge 2$, as any edge hitting all three creates a chord). Thus $(2, 3)$ is the smallest possible strict gap.
- **Exact hyperlinkedness:** $\mathrm{hlink}(H_7) = 2$ (witnessed by $M_0 = \{e_0, e_1, e_2\}$ for the lower bound, and exhaustive check over all $511$ nonempty $M \subseteq E$ for the upper bound).
- **Minimality:** Deleting any single edge or any single vertex of $H_7$ reduces $\mathrm{mw}$ to $\le 2$ (and keeps $\mathrm{hbramble\text{-}no} \le 2$).
- **Why graph-style bramble extraction fails:** Unlike graphs, $\sigma$ satisfies the monotone hyper-haven axiom ($M_1 \subseteq M_2 \implies \sigma(M_2) \subseteq \sigma(M_1)$) and still fails to be a bramble because the two pairs $(\{e_1, e_8\}, \{e_5, e_7\})$ and $(\{e_2, e_7\}, \{e_4, e_8\})$ do not touch; each pair is separated by a $3$-vertex intersection $\{0,1,4\}$ (resp. $\{0,2,3\}$) where the marshals can swap hyperedges covering $0$ along with distinct boundary vertices, leaving the length-$3$ escape path $3-5-6-2$ (resp. $4-6-5-1$) open.
- **Note on the primal graph:** The primal graph $\underline{H}_7$ has $13$ edges (the seven $2$-edges $e_0, \dots, e_6$ together with the two triangles $\{0,1,3\}$ and $\{0,2,4\}$). In particular, even in $\underline{H}_7$, the vertices $2$ and $3$ are non-adjacent, and $1$ and $4$ are non-adjacent.

---

## 6. Verification Receipt

Independent pure-Python, zero-float, integer-only, AST-audited verification script: [`verify.py`](verify.py) (imports only `ast` and `sys`; allowed arithmetic operators restricted to `+`, `-`, `*`; zero floats, divisions, remainders, powers, or bitwise operators). Run with `.venv/bin/python -B -W error -u verify.py`.
