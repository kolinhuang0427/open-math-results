# Proof: Minimality of $F_{k_1,k_2,k_3}$ as Forbidden Induced Subgraphs for IDD-Perfect Graphs

- **Problem:** Martin Milanič, *"A note on domination and independence-domination numbers of graphs"*, *Ars Mathematica Contemporanea* **6**(1) (2013), 89–97 (`doi:10.26493/1855-3974.282.71c`, `amc:282`), §4, p. 96 (PDF p. 8), Problem 1.
- **Outcome:** **`proved` (answer: YES)** — for all integers $k_1, k_2, k_3 > 1$, $F_{k_1,k_2,k_3}$ is a minimal forbidden induced subgraph for the class of IDD-perfect graphs.
- **Scope:** Answers only Problem 1 of §4. Problems 2 and 3 (determining the full set of minimal forbidden induced subgraphs and the recognition complexity of IDD-perfect graphs) are not addressed here.

> **Disclaimer:** This proof and the accompanying verification script are **not externally peer-reviewed and not formalized in Lean 4**.

---

## Definitions and Notation

All graphs are finite, simple, and undirected. For a graph $G = (V, E)$ and $v \in V$, write $N_G[v] = \{v\} \cup \{u \in V : uv \in E\}$ for the closed neighborhood of $v$.
- A **dominating set** is a set $D \subseteq V$ such that $\bigcup_{v \in D} N_G[v] = V$; the **domination number** is $\gamma(G) = \min |D|$.
- The **independence-domination number** is $\gamma^i(G) = \max_{I \text{ indep.}} \gamma_G(I)$, where $\gamma_G(I)$ is the minimum size of a set $S \subseteq V$ with $I \subseteq \bigcup_{v \in S} N_G[v]$.
- A **$2$-packing** is a set $I \subseteq V$ such that $N_G[a] \cap N_G[b] = \emptyset$ for all distinct $a, b \in I$; the **$2$-packing number** is $\rho(G) = \max |I|$.
- Every $2$-packing $I$ is an independent set (since $ab \in E \implies a \in N_G[a] \cap N_G[b]$), and any set $S$ dominating $I$ must contain at least one vertex from each of the $|I|$ pairwise disjoint sets $N_G[a]$ ($a \in I$), so $\gamma_G(I) \ge |I|$. Hence, for every finite graph $G$,
  $$\rho(G) \le \gamma^i(G) \le \gamma(G).$$
  In particular, **$\rho(G) = \gamma(G)$ implies $\gamma^i(G) = \gamma(G)$.**
- A graph $G$ is **IDD-perfect** if $\gamma^i(H) = \gamma(H)$ for every induced subgraph $H$ of $G$. Note that both $\gamma$ and $\gamma^i$ are additive over connected components: for a disjoint union $G_1 \sqcup G_2$, $\gamma(G_1 \sqcup G_2) = \gamma(G_1) + \gamma(G_2)$ and $\gamma^i(G_1 \sqcup G_2) = \max_{I_1, I_2} (\gamma_{G_1}(I_1) + \gamma_{G_2}(I_2)) = \gamma^i(G_1) + \gamma^i(G_2)$. Thus $G$ is IDD-perfect iff every connected induced subgraph $H$ of $G$ satisfies $\gamma^i(H) = \gamma(H)$.

---

## Theorem

For all integers $k_1, k_2, k_3 > 1$, the graph $F_{k_1,k_2,k_3}$ is a minimal forbidden induced subgraph for the class of IDD-perfect graphs.

(Recall from Milanič 2013, p. 94: $F_{k_1,k_2,k_3}$ is obtained from the disjoint union of three cycles $C_1, C_2, C_3$ of lengths $3k_1, 3k_2, 3k_3$, with cyclic orders $(v^p_1, \dots, v^p_{3k_p})$, by identifying $x := v^1_{3k_1} = v^2_1$, $y := v^2_{3k_2} = v^3_1$, and $z := v^3_{3k_3} = v^1_1$.)

---

## Two Reduction Lemmas

### Lemma 1 (3-vertex pendant-path removal)
Let $G$ be a simple graph containing an induced pendant path $w - v_1 - v_2 - v_3$ where $w \in V(G) \setminus \{v_1, v_2, v_3\}$, $\deg_G(v_1) = \deg_G(v_2) = 2$, and $\deg_G(v_3) = 1$. Let $G' = G - \{v_1, v_2, v_3\}$. Then
$$\gamma(G) = \gamma(G') + 1 \quad\text{and}\quad \rho(G) = \rho(G') + 1.$$
In particular, $\rho(G) = \gamma(G) \iff \rho(G') = \gamma(G')$.

*Proof.*
- $\gamma(G) \le \gamma(G') + 1$: if $D'$ dominates $G'$, then $D' \cup \{v_2\}$ dominates $G$.
- $\gamma(G) \ge \gamma(G') + 1$: let $D$ be a minimum dominating set of $G$. To dominate $v_3$, $D \cap \{v_2, v_3\} \neq \emptyset$.
  - If $v_1 \notin D$, then $D' = D \setminus \{v_2, v_3\}$ has size $\le |D| - 1$ and dominates $G'$, since neither $v_2$ nor $v_3$ has a neighbor in $V(G')$.
  - If $v_1 \in D$, then $|D \cap \{v_1, v_2, v_3\}| \ge 2$, so $D' = (D \setminus \{v_1, v_2, v_3\}) \cup \{w\}$ has size $\le |D| - 1$ and dominates $G'$, since $w$ is the only vertex of $V(G')$ adjacent to $\{v_1, v_2, v_3\}$.
  Thus $\gamma(G') \le \gamma(G) - 1$.
- $\rho(G) \ge \rho(G') + 1$: let $I'$ be a $2$-packing of $G'$, and set $I = I' \cup \{v_3\}$. For any distinct $a, b \in I'$, $N_G[a] \cap N_G[b] \cap V(G') = N_{G'}[a] \cap N_{G'}[b] = \emptyset$, and $v_1$ belongs to $N_G[a]$ for at most one $a \in I'$ (namely $a = w$, since $w$ is $v_1$'s only neighbor in $V(G')$), while $v_2, v_3 \notin N_G[a]$. Moreover, $N_G[v_3] = \{v_2, v_3\}$ is disjoint from $N_G[a] \subseteq V(G') \cup \{v_1\}$ for every $a \in I'$. Hence $I$ is a $2$-packing of $G$ of size $|I'| + 1$.
- $\rho(G) \le \rho(G') + 1$: for any $2$-packing $I$ of $G$, we have $|I \cap \{v_1, v_2, v_3\}| \le 1$ because $v_2 \in N_G[v_1] \cap N_G[v_2] \cap N_G[v_3]$. Thus $I \setminus \{v_1, v_2, v_3\}$ is a $2$-packing of $G'$ of size $\ge |I| - 1$. $\square$

### Lemma 2 (3-subdivision preserves $\rho = \gamma$)
Let $G'$ be a simple graph, let $wu \in E(G')$, and let $G$ be obtained from $G'$ by replacing the edge $wu$ with a path $w - v_1 - v_2 - v_3 - u$ (adding three new degree-$2$ vertices $v_1, v_2, v_3$). If $\rho(G') = \gamma(G')$, then $\rho(G) = \gamma(G) = \rho(G') + 1$.

*Proof.*
- $\gamma(G) \le \gamma(G') + 1$: let $D'$ be a minimum dominating set of $G'$.
  - If $w \in D'$ and $u \notin D'$, set $D = D' \cup \{v_3\}$: every vertex of $V(G') \setminus \{u\}$ stays dominated by $D'$ (using unchanged edges), $v_1$ is dominated by $w$, and $v_2, v_3, u$ are dominated by $v_3$.
  - Symmetrically, if $u \in D'$ and $w \notin D'$, set $D = D' \cup \{v_1\}$.
  - If $w, u \in D'$ or $w, u \notin D'$, set $D = D' \cup \{v_2\}$: the deleted edge $wu$ is not needed to dominate $V(G')$, and $v_1, v_2, v_3$ are dominated by $v_2$.
  In all cases, $|D| = \gamma(G') + 1$.
- $\rho(G) \ge \rho(G') + 1$: let $I'$ be a maximum $2$-packing of $G'$. Since $wu \in E(G')$, we cannot have both $w, u \in I'$. For distinct $a, b \in I'$, $N_G[a] \cap N_G[b] \cap V(G') \subseteq N_{G'}[a] \cap N_{G'}[b] = \emptyset$, and no vertex of $\{v_1, v_2, v_3\}$ lies in both $N_G[a]$ and $N_G[b]$ (only $v_1$ touches $w$, only $v_3$ touches $u$, and $v_2$ touches neither).
  - If $w \in I'$ (hence $u \notin I'$), set $I = I' \cup \{v_3\}$. Check $N_G[v_3] = \{v_2, v_3, u\}$ against $N_G[a]$ for all $a \in I'$: $v_2 \notin N_G[a]$; $v_3 \notin N_G[a]$ (since $u \notin I'$); $u \notin N_G[w]$ (since $wu \notin E(G)$); and for $a \in I' \setminus \{w\}$, $u \notin N_{G'}[a]$ because $u \in N_{G'}[w]$ and $I'$ is a $2$-packing of $G'$.
  - Symmetrically, if $u \in I'$, set $I = I' \cup \{v_1\}$.
  - If $w, u \notin I'$, set $I = I' \cup \{v_2\}$: $N_G[v_2] = \{v_1, v_2, v_3\}$ is disjoint from $N_G[a]$ for all $a \in I'$.
  In all cases, $I$ is a $2$-packing of $G$ of size $\rho(G') + 1$.
- Combining gives $\rho(G') + 1 \le \rho(G) \le \gamma(G) \le \gamma(G') + 1 = \rho(G') + 1$, so $\rho(G) = \gamma(G) = \rho(G') + 1$. $\square$

---

## Proof of the Theorem

By Theorem 10 of Milanič (2013), $\gamma^i(F_{k_1,k_2,k_3}) = k_1 + k_2 + k_3 - 2 < k_1 + k_2 + k_3 - 1 = \gamma(F_{k_1,k_2,k_3})$, so $F = F_{k_1,k_2,k_3}$ is not IDD-perfect. By additivity of $\gamma$ and $\gamma^i$ over connected components (and since IDD-perfect is hereditary), it suffices to show that every connected proper induced subgraph $H \subsetneq F$ satisfies $\gamma^i(H) = \gamma(H)$.

Partition $V(F)$ into the triangle $T = \{x, y, z\}$ and the three pairwise disjoint internal vertex sets:
- $Q_1 = \{v^1_2, \dots, v^1_{3k_1 - 1}\}$ (an induced path of $3k_1 - 2 \ge 4$ vertices connecting $z$ to $x$),
- $Q_2 = \{v^2_2, \dots, v^2_{3k_2 - 1}\}$ (connecting $x$ to $y$),
- $Q_3 = \{v^3_2, \dots, v^3_{3k_3 - 1}\}$ (connecting $y$ to $z$).

The edges of $F$ are precisely $\{xy, yz, zx\}$ together with the edges of the three paths $z - Q_1 - x$, $x - Q_2 - y$, and $y - Q_3 - z$. Note that $F_{k_1,k_2,k_3}$ is symmetric under every permutation of $\{x, y, z\}$ (accompanied by the induced permutation of $(k_1, k_2, k_3)$, which preserves $k_p > 1$ for all $p$).

Let $H$ be any connected proper induced subgraph of $F$. Set $S = V(H) \cap T$, and let $t \in \{0, 1, 2, 3\}$ be the number of cycles $C_p$ fully contained in $H$. Since $H$ is proper and connected, $t \le 2$.

For any $p \in \{1, 2, 3\}$ such that $C_p \not\subseteq H$ (assuming $S \neq \emptyset$; if $S = \emptyset$, connectedness forces $H$ to be a subpath of a single $Q_q$):
- If both endpoints of $e_p$ lie in $S$, then since $H$ is induced and $C_p \not\subseteq H$, we must have $Q_p \not\subseteq V(H)$. Thus $H[Q_p \cap V(H)]$ is a disjoint union of induced subpaths of $Q_p$; by connectedness of $H$, each component must contain a neighbor of an endpoint of $e_p$ (the only vertices of $V(F) \setminus Q_p$ adjacent to $Q_p$). Hence each endpoint of $e_p$ receives at most one pendant path (length $\ell \ge 0$, with $\ell = 0$ meaning no vertices from that end of $Q_p$), and the two paths are disjoint and nonadjacent (since $Q_p$ misses at least one vertex).
- If exactly one endpoint $u$ of $e_p$ lies in $S$, then $u$ is the unique vertex of $V(H) \setminus Q_p$ adjacent to $Q_p$ (with a single neighbor in $Q_p$). Whether $Q_p \subseteq V(H)$ or $Q_p \not\subseteq V(H)$, connectedness of $H$ forces $H[Q_p \cap V(H)]$ to be a single pendant path of length $\ell \in \{0, 1, \dots, 3k_p - 2\}$ attached to $u$.
- If neither endpoint of $e_p$ lies in $S$, then no vertex of $V(H) \setminus Q_p$ is adjacent to $Q_p$, so connectedness and $S \neq \emptyset$ force $Q_p \cap V(H) = \emptyset$.

For any $p \in \{1, 2, 3\}$ such that $C_p \subseteq H$:
- Both endpoints of $e_p$ belong to $S$ and $Q_p \subseteq V(H)$. Whenever $k_p \ge 3$, $Q_p$ contains five consecutive vertices $w = v^p_2, v_1 = v^p_3, v_2 = v^p_4, v_3 = v^p_5, u = v^p_6$ (note $6 \le 3k_p - 1$ for $k_p \ge 3$), where $v_1, v_2, v_3$ have degree $2$ in $H$ and $wu \notin E(H)$ (as $C_p$ is an induced cycle of length $3k_p \ge 9$). Deleting $\{v_1, v_2, v_3\}$ and adding edge $wu$ turns $C_p$ into an induced cycle of length $3(k_p - 1)$, and $H$ is recovered from the reduced graph by a $3$-subdivision of $wu$. Repeating $k_p - 2$ times reduces $C_p$ to an induced $6$-cycle $C_6$ (with $4$ internal degree-$2$ vertices).

We now exhaust all possibilities for $(|S|, t)$:

1. **Forests ($t = 0$ and $|S| \le 2$):** For any vertex $w \in T$, let $e_p$ be the unique edge of $T \setminus \{w\}$; deleting $w$ from $F$ leaves the cycle $C_p = e_p \cup Q_p$ together with the two remaining paths $Q_q$ ($q \neq p$) attached as pendant paths to the two endpoints of $e_p$. Hence $F - w$ is unicyclic with unique cycle $C_p$. Consequently, every cycle $C$ of $F$ missing at least one vertex of $T$ (i.e., $|V(C) \cap T| \le 2$, excluding only the central triangle $T = \{x, y, z\}$) equals $C_p$ for some $p \in \{1, 2, 3\}$. Thus if $t = 0$ and $|S| \le 2$, picking $w \in T \setminus S$ yields $H \subseteq F - w$ with $C_p \not\subseteq H$, so $H$ is acyclic (a forest). Every forest is chordal, hence IDD-perfect by Theorem 9 of Milanič (2013), so $\gamma^i(H) = \gamma(H)$.
   - (This covers $|S| = 0$ [subpath of a single $Q_p$], $|S| = 1$ [subdivided star with at most $2$ branches], and $|S| = 2$ with $Q_p \not\subseteq V(H)$ for the unique edge $e_p \subseteq S$.)

2. **Remaining non-forest cases:** Apply Lemma 1 repeatedly to replace every pendant path length $\ell \ge 3$ by $\ell \bmod 3 \in \{0, 1, 2\}$, and apply Lemma 2 repeatedly to replace every intact cycle $C_p$ ($k_p \ge 3$) by $C_6$. By Lemmas 1 and 2, if the resulting base graph $H_0$ satisfies $\rho(H_0) = \gamma(H_0)$, then $\rho(H) = \gamma(H)$, hence $\gamma^i(H) = \gamma(H)$. Up to the $S_3$ symmetry of $T = \{x, y, z\}$, $H_0$ belongs to one of four finite families totaling $6 + 54 + 56 + 6 = 122$ base graphs:

   - **Case A ($|S| = 3, t = 2$):** WLOG the two intact cycles are $C_2$ (on $xy$) and $C_3$ (on $yz$), and $Q_1$ is broken into pendant paths of lengths $a$ at $x$ and $b$ at $z$. Swapping $x \leftrightarrow z$ gives $0 \le a \le b \le 2$ (**$6$ graphs**).
     - Vertex numbering: $x=0, y=1, z=2$; $C_2$ internal $3-4-5-6$ ($0-3-4-5-6-1$); $C_3$ internal $7-8-9-10$ ($1-7-8-9-10-2$); pendant path of length $a$ attached to $0$, then pendant path of length $b$ attached to $2$.
   - **Case B ($|S| = 3, t = 1$):** WLOG the intact cycle is $C_2$ (on $xy$), and $Q_1, Q_3$ are broken, giving pendant path length $a$ at $x$, length $b$ at $y$, and two pendant paths of lengths $c_1, c_2$ at $z$. Ordering the two paths at $z$ gives $a, b \in \{0, 1, 2\}$ and $0 \le c_1 \le c_2 \le 2$ (**$3 \cdot 3 \cdot 6 = 54$ graphs**).
     - Vertex numbering: $x=0, y=1, z=2$; $C_2$ internal $3-4-5-6$ ($0-3-4-5-6-1$); pendant paths attached sequentially: length $a$ at $0$, length $b$ at $1$, length $c_1$ at $2$, length $c_2$ at $2$.
   - **Case C ($|S| = 3, t = 0$):** All three $Q_1, Q_2, Q_3$ are broken, giving each vertex in $T$ an unordered pair of pendant path lengths in $\{0, 1, 2\}$ ($6$ sorted pairs $(0,0), (0,1), (0,2), (1,1), (1,2), (2,2)$). By $S_3$ symmetry of $T$, we order the three pairs lexicographically: $p_x \le_{\mathrm{lex}} p_y \le_{\mathrm{lex}} p_z$ (**$\binom{6+2}{3} = 56$ graphs**).
     - Vertex numbering: $x=0, y=1, z=2$; pendant paths attached sequentially: $p_x[0], p_x[1]$ at $0$; $p_y[0], p_y[1]$ at $1$; $p_z[0], p_z[1]$ at $2$.
   - **Case D ($|S| = 2, t = 1$):** WLOG $x \notin V(H)$, $S = \{y, z\}$, and $C_3$ (on $yz$) is intact, while $Q_1$ contributes a pendant path of length $a$ at $z$ and $Q_2$ contributes a pendant path of length $b$ at $y$. Swapping $y \leftrightarrow z$ gives $0 \le a \le b \le 2$ (**$6$ graphs**).
     - Vertex numbering: $C_6$ is $0-1-2-3-4-5-0$; pendant path of length $a$ attached to $0$, then pendant path of length $b$ attached to $1$.

3. **Explicit certificates for all $122$ base graphs:** For every one of the $122$ base graphs below, an explicit dominating set $D$ and an explicit $2$-packing $I$ of equal size $|D| = |I|$ exist, proving $\rho(H_0) = \gamma(H_0) = |D|$. All $122$ certificates are verified with zero search in `verify.py`. $\square$

---

## Computational Verification

Running `.venv/bin/python -B -W error -u targets/milanic-amc282-f-minimal-idd-perfect/verify.py` (strict pure-integer arithmetic, zero floats/division/modulo/power operators; exit `0`, `0.027s` total) yields:

```text
AST_OK imports=['ast', 'sys'] binops=['Add'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1
CERTS_122_OK A=6 B=54 C=56 D=6 total=122
LEMMAS_1_2_OK pendant_ext=4 subdiv3_ext=4
F222_THM10_OK n=15 gamma=5 pack_witness=4 no_dom4=True
ALL_CHECKS_PASSED
```

---

## Certificate Table (All 122 Base Graphs)

| Case | Params | $|D|=|I|$ | Dominating set $D$ | $2$-packing $I$ |
|---|---|---:|---|---|
| `A` | `(0, 0)` | 3 | `[1, 4, 9]` | `[0, 5, 8]` |
| `A` | `(0, 1)` | 4 | `[0, 2, 5, 8]` | `[3, 6, 8, 11]` |
| `A` | `(0, 2)` | 4 | `[1, 4, 9, 11]` | `[0, 5, 8, 12]` |
| `A` | `(1, 1)` | 4 | `[0, 2, 5, 8]` | `[3, 6, 8, 12]` |
| `A` | `(1, 2)` | 5 | `[0, 1, 4, 9, 12]` | `[4, 7, 10, 11, 13]` |
| `A` | `(2, 2)` | 5 | `[1, 4, 9, 11, 13]` | `[1, 4, 9, 12, 14]` |
| `B` | `(0, 0, 0, 0)` | 2 | `[0, 5]` | `[0, 5]` |
| `B` | `(0, 0, 0, 1)` | 3 | `[0, 5, 7]` | `[3, 6, 7]` |
| `B` | `(0, 0, 0, 2)` | 3 | `[0, 5, 7]` | `[0, 5, 8]` |
| `B` | `(0, 0, 1, 1)` | 3 | `[0, 2, 5]` | `[3, 6, 7]` |
| `B` | `(0, 0, 1, 2)` | 4 | `[0, 5, 7, 8]` | `[3, 6, 7, 9]` |
| `B` | `(0, 0, 2, 2)` | 4 | `[0, 5, 7, 9]` | `[0, 5, 8, 10]` |
| `B` | `(0, 1, 0, 0)` | 2 | `[1, 4]` | `[0, 5]` |
| `B` | `(0, 1, 0, 1)` | 3 | `[1, 4, 8]` | `[3, 6, 8]` |
| `B` | `(0, 1, 0, 2)` | 3 | `[1, 4, 8]` | `[0, 5, 9]` |
| `B` | `(0, 1, 1, 1)` | 3 | `[1, 2, 4]` | `[3, 6, 8]` |
| `B` | `(0, 1, 1, 2)` | 4 | `[1, 4, 8, 9]` | `[3, 6, 8, 10]` |
| `B` | `(0, 1, 2, 2)` | 4 | `[1, 4, 8, 10]` | `[0, 5, 9, 11]` |
| `B` | `(0, 2, 0, 0)` | 3 | `[0, 5, 7]` | `[0, 5, 8]` |
| `B` | `(0, 2, 0, 1)` | 4 | `[0, 5, 7, 9]` | `[3, 6, 8, 9]` |
| `B` | `(0, 2, 0, 2)` | 4 | `[0, 5, 7, 9]` | `[0, 5, 8, 10]` |
| `B` | `(0, 2, 1, 1)` | 4 | `[0, 2, 5, 7]` | `[3, 6, 8, 9]` |
| `B` | `(0, 2, 1, 2)` | 5 | `[0, 5, 7, 9, 10]` | `[3, 6, 8, 9, 11]` |
| `B` | `(0, 2, 2, 2)` | 5 | `[0, 5, 7, 9, 11]` | `[0, 5, 8, 10, 12]` |
| `B` | `(1, 0, 0, 0)` | 2 | `[0, 5]` | `[0, 5]` |
| `B` | `(1, 0, 0, 1)` | 3 | `[0, 5, 8]` | `[3, 6, 8]` |
| `B` | `(1, 0, 0, 2)` | 3 | `[0, 5, 8]` | `[0, 5, 9]` |
| `B` | `(1, 0, 1, 1)` | 3 | `[0, 2, 5]` | `[3, 6, 8]` |
| `B` | `(1, 0, 1, 2)` | 4 | `[0, 5, 8, 9]` | `[3, 6, 8, 10]` |
| `B` | `(1, 0, 2, 2)` | 4 | `[0, 5, 8, 10]` | `[0, 5, 9, 11]` |
| `B` | `(1, 1, 0, 0)` | 3 | `[0, 1, 4]` | `[4, 7, 8]` |
| `B` | `(1, 1, 0, 1)` | 4 | `[0, 1, 4, 9]` | `[4, 7, 8, 9]` |
| `B` | `(1, 1, 0, 2)` | 4 | `[0, 1, 4, 9]` | `[4, 7, 8, 9]` |
| `B` | `(1, 1, 1, 1)` | 4 | `[0, 1, 2, 4]` | `[4, 7, 8, 9]` |
| `B` | `(1, 1, 1, 2)` | 5 | `[0, 1, 4, 9, 10]` | `[4, 7, 8, 9, 11]` |
| `B` | `(1, 1, 2, 2)` | 5 | `[0, 1, 4, 9, 11]` | `[4, 7, 8, 9, 12]` |
| `B` | `(1, 2, 0, 0)` | 3 | `[0, 5, 8]` | `[0, 5, 9]` |
| `B` | `(1, 2, 0, 1)` | 4 | `[0, 5, 8, 10]` | `[3, 6, 9, 10]` |
| `B` | `(1, 2, 0, 2)` | 4 | `[0, 5, 8, 10]` | `[0, 5, 9, 11]` |
| `B` | `(1, 2, 1, 1)` | 4 | `[0, 2, 5, 8]` | `[3, 6, 9, 10]` |
| `B` | `(1, 2, 1, 2)` | 5 | `[0, 5, 8, 10, 11]` | `[3, 6, 9, 10, 12]` |
| `B` | `(1, 2, 2, 2)` | 5 | `[0, 5, 8, 10, 12]` | `[0, 5, 9, 11, 13]` |
| `B` | `(2, 0, 0, 0)` | 3 | `[0, 5, 8]` | `[1, 4, 8]` |
| `B` | `(2, 0, 0, 1)` | 4 | `[0, 5, 8, 9]` | `[3, 6, 8, 9]` |
| `B` | `(2, 0, 0, 2)` | 4 | `[0, 5, 8, 9]` | `[1, 4, 8, 10]` |
| `B` | `(2, 0, 1, 1)` | 4 | `[0, 2, 5, 8]` | `[3, 6, 8, 9]` |
| `B` | `(2, 0, 1, 2)` | 5 | `[0, 5, 8, 9, 10]` | `[3, 6, 8, 9, 11]` |
| `B` | `(2, 0, 2, 2)` | 5 | `[0, 5, 8, 9, 11]` | `[1, 4, 8, 10, 12]` |
| `B` | `(2, 1, 0, 0)` | 3 | `[1, 4, 7]` | `[1, 4, 8]` |
| `B` | `(2, 1, 0, 1)` | 4 | `[1, 4, 7, 10]` | `[3, 6, 8, 10]` |
| `B` | `(2, 1, 0, 2)` | 4 | `[1, 4, 7, 10]` | `[1, 4, 8, 11]` |
| `B` | `(2, 1, 1, 1)` | 4 | `[1, 2, 4, 7]` | `[3, 6, 8, 10]` |
| `B` | `(2, 1, 1, 2)` | 5 | `[1, 4, 7, 10, 11]` | `[3, 6, 8, 10, 12]` |
| `B` | `(2, 1, 2, 2)` | 5 | `[1, 4, 7, 10, 12]` | `[1, 4, 8, 11, 13]` |
| `B` | `(2, 2, 0, 0)` | 4 | `[0, 5, 8, 9]` | `[2, 4, 8, 10]` |
| `B` | `(2, 2, 0, 1)` | 5 | `[0, 5, 8, 9, 11]` | `[3, 6, 8, 10, 11]` |
| `B` | `(2, 2, 0, 2)` | 5 | `[0, 5, 8, 9, 11]` | `[3, 6, 8, 10, 11]` |
| `B` | `(2, 2, 1, 1)` | 5 | `[0, 2, 5, 8, 9]` | `[3, 6, 8, 10, 11]` |
| `B` | `(2, 2, 1, 2)` | 6 | `[0, 5, 8, 9, 11, 12]` | `[3, 6, 8, 10, 11, 13]` |
| `B` | `(2, 2, 2, 2)` | 6 | `[0, 5, 8, 9, 11, 13]` | `[3, 6, 8, 10, 11, 14]` |
| `C` | `(0, 0, 0, 0, 0, 0)` | 1 | `[0]` | `[0]` |
| `C` | `(0, 0, 0, 0, 0, 1)` | 1 | `[2]` | `[0]` |
| `C` | `(0, 0, 0, 0, 0, 2)` | 2 | `[0, 3]` | `[0, 4]` |
| `C` | `(0, 0, 0, 0, 1, 1)` | 1 | `[2]` | `[0]` |
| `C` | `(0, 0, 0, 0, 1, 2)` | 2 | `[2, 5]` | `[0, 5]` |
| `C` | `(0, 0, 0, 0, 2, 2)` | 3 | `[0, 3, 5]` | `[0, 4, 6]` |
| `C` | `(0, 0, 0, 1, 0, 1)` | 2 | `[1, 4]` | `[3, 4]` |
| `C` | `(0, 0, 0, 1, 0, 2)` | 2 | `[1, 4]` | `[0, 5]` |
| `C` | `(0, 0, 0, 1, 1, 1)` | 2 | `[1, 2]` | `[3, 4]` |
| `C` | `(0, 0, 0, 1, 1, 2)` | 3 | `[1, 4, 5]` | `[3, 4, 6]` |
| `C` | `(0, 0, 0, 1, 2, 2)` | 3 | `[1, 4, 6]` | `[0, 5, 7]` |
| `C` | `(0, 0, 0, 2, 0, 2)` | 3 | `[0, 3, 5]` | `[0, 4, 6]` |
| `C` | `(0, 0, 0, 2, 1, 1)` | 2 | `[2, 3]` | `[0, 4]` |
| `C` | `(0, 0, 0, 2, 1, 2)` | 3 | `[2, 3, 7]` | `[0, 4, 7]` |
| `C` | `(0, 0, 0, 2, 2, 2)` | 4 | `[0, 3, 5, 7]` | `[0, 4, 6, 8]` |
| `C` | `(0, 0, 1, 1, 1, 1)` | 2 | `[1, 2]` | `[3, 5]` |
| `C` | `(0, 0, 1, 1, 1, 2)` | 3 | `[1, 5, 6]` | `[3, 5, 7]` |
| `C` | `(0, 0, 1, 1, 2, 2)` | 3 | `[1, 5, 7]` | `[0, 6, 8]` |
| `C` | `(0, 0, 1, 2, 1, 2)` | 4 | `[1, 5, 6, 7]` | `[3, 5, 6, 8]` |
| `C` | `(0, 0, 1, 2, 2, 2)` | 4 | `[1, 5, 6, 8]` | `[0, 5, 7, 9]` |
| `C` | `(0, 0, 2, 2, 2, 2)` | 5 | `[0, 3, 5, 7, 9]` | `[0, 4, 6, 8, 10]` |
| `C` | `(0, 1, 0, 1, 0, 1)` | 3 | `[0, 4, 5]` | `[3, 4, 5]` |
| `C` | `(0, 1, 0, 1, 0, 2)` | 3 | `[0, 4, 5]` | `[3, 4, 5]` |
| `C` | `(0, 1, 0, 1, 1, 1)` | 3 | `[0, 2, 4]` | `[3, 4, 5]` |
| `C` | `(0, 1, 0, 1, 1, 2)` | 4 | `[0, 4, 5, 6]` | `[3, 4, 5, 7]` |
| `C` | `(0, 1, 0, 1, 2, 2)` | 4 | `[0, 4, 5, 7]` | `[3, 4, 5, 8]` |
| `C` | `(0, 1, 0, 2, 0, 2)` | 3 | `[0, 4, 6]` | `[0, 5, 7]` |
| `C` | `(0, 1, 0, 2, 1, 1)` | 3 | `[0, 2, 4]` | `[3, 4, 6]` |
| `C` | `(0, 1, 0, 2, 1, 2)` | 4 | `[0, 4, 6, 7]` | `[3, 4, 6, 8]` |
| `C` | `(0, 1, 0, 2, 2, 2)` | 4 | `[0, 4, 6, 8]` | `[0, 5, 7, 9]` |
| `C` | `(0, 1, 1, 1, 1, 1)` | 3 | `[0, 1, 2]` | `[3, 4, 6]` |
| `C` | `(0, 1, 1, 1, 1, 2)` | 4 | `[0, 1, 6, 7]` | `[3, 4, 6, 8]` |
| `C` | `(0, 1, 1, 1, 2, 2)` | 4 | `[0, 1, 6, 8]` | `[3, 4, 6, 9]` |
| `C` | `(0, 1, 1, 2, 1, 2)` | 5 | `[0, 4, 5, 7, 8]` | `[3, 4, 6, 7, 9]` |
| `C` | `(0, 1, 1, 2, 2, 2)` | 5 | `[0, 4, 5, 7, 9]` | `[3, 4, 6, 7, 10]` |
| `C` | `(0, 1, 2, 2, 2, 2)` | 5 | `[0, 4, 6, 8, 10]` | `[0, 5, 7, 9, 11]` |
| `C` | `(0, 2, 0, 2, 0, 2)` | 3 | `[3, 5, 7]` | `[0, 6, 8]` |
| `C` | `(0, 2, 0, 2, 1, 1)` | 3 | `[2, 3, 5]` | `[2, 4, 6]` |
| `C` | `(0, 2, 0, 2, 1, 2)` | 4 | `[2, 3, 5, 9]` | `[3, 5, 7, 9]` |
| `C` | `(0, 2, 0, 2, 2, 2)` | 4 | `[3, 5, 7, 9]` | `[0, 6, 8, 10]` |
| `C` | `(0, 2, 1, 1, 1, 1)` | 3 | `[1, 2, 3]` | `[3, 5, 7]` |
| `C` | `(0, 2, 1, 1, 1, 2)` | 4 | `[1, 3, 7, 8]` | `[3, 5, 7, 9]` |
| `C` | `(0, 2, 1, 1, 2, 2)` | 4 | `[1, 3, 7, 9]` | `[1, 4, 8, 10]` |
| `C` | `(0, 2, 1, 2, 1, 2)` | 5 | `[1, 3, 7, 8, 9]` | `[3, 5, 7, 8, 10]` |
| `C` | `(0, 2, 1, 2, 2, 2)` | 5 | `[1, 3, 7, 8, 10]` | `[3, 5, 7, 8, 11]` |
| `C` | `(0, 2, 2, 2, 2, 2)` | 5 | `[3, 5, 7, 9, 11]` | `[0, 6, 8, 10, 12]` |
| `C` | `(1, 1, 1, 1, 1, 1)` | 3 | `[0, 1, 2]` | `[3, 5, 7]` |
| `C` | `(1, 1, 1, 1, 1, 2)` | 4 | `[0, 1, 7, 8]` | `[3, 5, 7, 9]` |
| `C` | `(1, 1, 1, 1, 2, 2)` | 4 | `[0, 1, 7, 9]` | `[3, 5, 7, 10]` |
| `C` | `(1, 1, 1, 2, 1, 2)` | 5 | `[0, 5, 6, 8, 9]` | `[3, 5, 7, 8, 10]` |
| `C` | `(1, 1, 1, 2, 2, 2)` | 5 | `[0, 5, 6, 8, 10]` | `[3, 5, 7, 8, 11]` |
| `C` | `(1, 1, 2, 2, 2, 2)` | 5 | `[0, 5, 7, 9, 11]` | `[0, 6, 8, 10, 12]` |
| `C` | `(1, 2, 1, 2, 1, 2)` | 6 | `[0, 5, 6, 7, 9, 10]` | `[3, 5, 6, 8, 9, 11]` |
| `C` | `(1, 2, 1, 2, 2, 2)` | 6 | `[0, 5, 6, 7, 9, 11]` | `[3, 5, 6, 8, 9, 12]` |
| `C` | `(1, 2, 2, 2, 2, 2)` | 6 | `[0, 5, 6, 8, 10, 12]` | `[3, 5, 6, 9, 10, 13]` |
| `C` | `(2, 2, 2, 2, 2, 2)` | 6 | `[3, 5, 7, 9, 11, 13]` | `[3, 6, 7, 10, 11, 14]` |
| `D` | `(0, 0)` | 2 | `[0, 3]` | `[0, 3]` |
| `D` | `(0, 1)` | 2 | `[1, 4]` | `[0, 3]` |
| `D` | `(0, 2)` | 3 | `[0, 3, 6]` | `[0, 3, 7]` |
| `D` | `(1, 1)` | 3 | `[0, 1, 3]` | `[3, 6, 7]` |
| `D` | `(1, 2)` | 3 | `[0, 3, 7]` | `[0, 3, 8]` |
| `D` | `(2, 2)` | 4 | `[0, 3, 7, 8]` | `[2, 5, 7, 9]` |
