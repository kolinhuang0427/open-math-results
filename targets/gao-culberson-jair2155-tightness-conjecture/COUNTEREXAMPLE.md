# Disproof of Gao & Culberson's Maximal Tightness Conjecture (JAIR 2007, §3.4)

**Target:** Yong Gao and Joseph Culberson, *Consistency and Random Constraint Satisfaction Models*, *Journal of Artificial Intelligence Research* **28** (2007), pp. 517–557, §3.4 (p. 529, PDF p. 13) (`doi:10.1613/jair.2155`, `jair:10495/25147`, `arXiv:1110.2204v1`, `Zbl 1182.68239`).

**Answer:** **Disproved (`NO`)** — the conjectured maximal tightness $t = d^2 - 6$ for random binary CSPs with exponential resolution complexity is **false** for every fixed integer domain size $d > 3$ (and also for $d = 3$, where $t = 4 > 3$) under the paper's ordered-pair / bipartite-graph model $B_{n,m}^{d,t}[\mathcal{L}]$ (§2.1, §3.2). Simultaneously, $t = d^2 - 6$ **is** sharp under the stronger restriction that $|\mathcal{L}| = 1$ and the unique relation is **symmetric** and irreflexive:

1. **Theorem 1 (Disproof at $t = d^2 - 5$ for all fixed $d \ge 3$):** Using the single irreflexive relation $H_5 = K_3 \setminus \{(1, 0)\} = \{(0,1),(0,2),(1,2),(2,0),(2,1)\}$ on $\{0, 1, 2\}$ (padded with isolated values $\{3, \dots, d-1\}$ when $d \ge 4$), $\mathcal{L} = \{H_5\}$ achieves tightness **$t = d^2 - 5 > d^2 - 6$**, satisfies $(a, a) \notin H_5$ for all $a \in D$, exhibits a non-trivial linear satisfiability threshold (`SAT` a.a.s. for $c < 1/2$, `UNSAT` a.a.s. for $c > c^*(d)$), and satisfies that for every fixed constant $c = m/n > 0$ (under **any** edge orientation of $G(n, m)$), almost surely $\mathrm{CNF}(I)$ admits no subexponential resolution refutation — specifically, for $c < 1/2$ (and below the threshold) $I$ is `SAT` a.a.s. (vacuously having no short refutation, matching Gao & Culberson p. 520 and Theorem 3.1 p. 522), while for $c > c^*(d)$ it is `UNSAT` a.a.s. and every genuine resolution refutation has width $\Omega(n)$ and size $2^{\Omega(n)}$ a.a.s. The proof is self-contained (zero black-box dependency on Molloy & Salavatipour Lemma 11 or Barto–Kozik–Niven 2009).
2. **Theorem 2 (Symmetric Sharpness at $t = d^2 - 6$):** If $|\mathcal{L}| = 1$ and the unique relation $L \in \mathcal{L}$ on $D = \{0, \dots, d-1\}$ ($d \ge 3$) is **symmetric** ($L = L^\top$) and irreflexive, then $t > d^2 - 6$ forces $|L| \le 4$ (at most $2$ undirected edges: isomorphic to $\emptyset$, $K_2$, $2K_2$ [for $d \ge 4$], or $P_3$). Every such template has $\mathrm{CSP}(\{L\}) \in \mathrm{P}$, and for every fixed constant $c > 1$, random $I \sim B_{n,m}^{d,t}[\{L\}]$ ($m = \lfloor cn \rfloor$) is unsatisfiable a.a.s. and admits an explicit resolution refutation of $\mathrm{CNF}(I)$ of size $O(d^2 n)$ (i.e., $O(n)$ for fixed $d$).

---

## 1. Model Conventions Verified Against the VoR

- **Model $B_{n,m}^{d,t}[\mathcal{L}]$ (§2.1, p. 519):** The constraint graph is $G(n, m)$ chosen uniformly among simple graphs on $n$ vertices with $m$ edges; each edge chooses a relation $L \in \mathcal{L}$ (defined as a set of ordered pairs in $D \times D$) and adds $t$ random nogoods from $D \times D \setminus L$, with $(a, a) \notin \bigcup_{L \in \mathcal{L}} L$ for all $a \in D$ (condition (A.13)).
- **Bipartite-graph relations (§3.2, §3.4–§3.5):** Relations $L(G, \iota_\ell, \iota_r)$ come from arbitrary bipartite graphs $G = (V_\ell \cup V_r, E)$ with bijections $\iota_\ell : V_\ell \to D$ and $\iota_r : V_r \to D$, so relations are **not** required to be symmetric between $V_\ell$ and $V_r$ (§3.5 p. 530 explicitly discusses asymmetry induced by consistent variable ordering). Taking $V_\ell = V_r = \{0, \dots, d-1\}$, $E = H_5$, and $\iota_\ell = \iota_r = \mathrm{id}$ yields a single relation with $|E| = 5$ and $t = d^2 - 5$.
- **Conjecture (§3.4, p. 529):** The paper writes *"To embed 3-coloring in a domain of size $d$ [introduced for $d > 3$], let $G$ be constructed as in the 3-coloring construction on the sub-domain $\{1, 2, 3\}$ and then pad $G$ with independent vertices $\{v_i, w_i \mid 4 \le i \le d\}$. We construct one triple $(G, \iota_\ell, \iota_r)$ and again we have one relation in $\mathcal{L}$. We set tightness to its maximum possible value, $t = d^2 - 6$. We conjecture this to be the maximal possible tightness with exponential complexity, but it is of little relevance for larger $d$."*
- **CNF encoding and resolution complexity (§3.1 pp. 521–522, Appendix A.2 pp. 548–549):** $\mathrm{CNF}(I)$ has Boolean variables $x_i : \alpha$ ($i \in V(I)$, $\alpha \in D$), domain clauses $\bigvee_{\alpha \in D} (x_i : \alpha)$ of width $d$, and binary nogood clauses $\neg(x_i : \alpha) \lor \neg(x_j : \beta)$ of width $2$ for each forbidden pair $(\alpha, \beta)$ (printed without negation signs as a harmless typo in item 2 of p. 522; Definition A.3 defines $J \models C$ over CSP assignments $\phi : V(I) \to D$). $\mathrm{Res}(\mathrm{CNF}(I))$ is the minimum size of a resolution refutation of $\mathrm{CNF}(I)$; satisfiable instances vacuously have no short refutation (p. 520, Theorem 3.1 p. 522).

---

## 2. Theorem 1: Disproof at $t = d^2 - 5$ for All Fixed $d \ge 3$

Fix an integer $d \ge 3$, let $D = \{0, 1, \dots, d - 1\}$, and define
$$H_5 = \{(0, 1), (0, 2), (1, 2), (2, 0), (2, 1)\} \subseteq D \times D$$
(the complete irreflexive digraph $K_3$ on $\{0, 1, 2\}$ minus the single arc $(1, 0)$, with values $\{3, \dots, d - 1\}$ isolated when $d \ge 4$). Set $\mathcal{L} = \{H_5\}$ and $t = d^2 - 5 = |D \times D \setminus H_5|$.

**Theorem 1.** *Fix an integer $d \ge 3$ and a constant $c > 0$, and let $I \sim B_{n,m}^{d, d^2-5}[\{H_5\}]$ with $m = \lfloor c n \rfloor$ (under **any** rule orienting each edge of $G(n, m)$ into an ordered constraint $(u, v)$ requiring $(\phi(u), \phi(v)) \in H_5$). Then:*
1. *$I$ has tightness $t = d^2 - 5 > d^2 - 6$ (for every $d > 3$ as in §3.4, and also for $d = 3$ where $t = 4 > 3$) and satisfies $(a, a) \notin H_5$ for all $a \in D$.*
2. *$I$ has a non-trivial linear satisfiability threshold: $I$ is satisfiable a.a.s. for $c < 1/2$, and unsatisfiable a.a.s. for $c > c^*(d)$ (e.g., $c^*(d) = \lceil d^2 \ln d \rceil + 1$).*
3. *Almost surely as $n \to \infty$, $\mathrm{CNF}(I)$ admits no subexponential resolution refutation. Specifically, for $c < 1/2$ (and below the threshold) $I$ is satisfiable a.a.s. (so no refutation exists, matching p. 520 and Theorem 3.1), while for every $c > c^*(d)$, $I$ is unsatisfiable a.a.s. and every genuine resolution refutation of $\mathrm{CNF}(I)$ has width $\Omega(n)$ and size $2^{\Omega(n)}$ a.a.s. (More generally, for every fixed $c > 0$, whenever $I$ is unsatisfiable on the high-probability event of Part 3 below, every refutation of $\mathrm{CNF}(I)$ has width $\Omega(n)$ and size $2^{\Omega(n)}$.)*

### Lemma 1 (Smoothness, 4-path fullness, and cycle satisfiability of $H_5$)

*(a) Every vertex $a \in \{0, 1, 2\}$ has in-degree $\ge 1$ and out-degree $\ge 1$ in $H_5$: in-neighborhoods are $\{2\}, \{0, 2\}, \{0, 1\}$ and out-neighborhoods are $\{1, 2\}, \{2\}, \{0, 1\}$.*

*(b) Let $P = (v_0, v_1, v_2, v_3, v_4)$ be a $4$-edge path with **any** of the $2^4 = 16$ edge orientations ($v_i \to v_{i+1}$ or $v_{i+1} \to v_i$). Then for every pair $(a, b) \in \{0, 1, 2\}^2$, there exists a homomorphism $\phi : \{v_0, v_1, v_2, v_3, v_4\} \to \{0, 1, 2\}$ into $H_5$ with $\phi(v_0) = a$ and $\phi(v_4) = b$.*

*(c) Every oriented cycle of length $L \ge 2$ admits a homomorphism into $H_5$.*

*Proof.* (a) Direct inspection. (b) Exhaustive computation over all $16$ Boolean relational compositions of $H_5$ and $H_5^\top$ shows all $16/16$ equal $\{0, 1, 2\}^2$ (checked by `verify.py`). (c) For $L = 2$, $(0, 2)$ and $(2, 0)$ both lie in $H_5$ (and all $4$ two-edge compositions contain a diagonal pair $(a, a)$). For $L = 3$ and $L = 4$, all $8$ and $16$ oriented cycles contain a diagonal pair $(a, a)$ (checked by `verify.py`, along with $L = 5, 6$). For $L \ge 5$, pick one cycle edge $\{u, v\}$ and map $(u, v) \mapsto (0, 1)$ if $u \to v$, or $(v, u) \mapsto (0, 1)$ if $v \to u$. The remaining path has length $L - 1 \ge 4$: if $L - 1 = 4$, apply (b) directly; if $L - 1 > 4$, extend greedily from one end using (a) until a $4$-edge path remains, and then apply (b) to connect to the other endpoint. $\square$

### Proof of Part 2 (Non-trivial linear threshold)

For $c < 1/2$, w.h.p. every connected component of $G(n, m)$ is a tree or unicyclic (Bollobás 2001). Every oriented cycle admits a homomorphism into $H_5$ by Lemma 1(c), and every attached tree extends greedily outward from the cycle (or an arbitrarily colored root in $\{0, 1, 2\}$) by Lemma 1(a). Hence $I$ is satisfiable a.a.s. for $c < 1/2$. For $c > c^*(d)$, since $(a, a) \notin H_5$ for all $a \in D$, every constraint contains $(a, a)$ as a nogood with probability $p = 1$. By Gao & Culberson's Theorem A.5 (p. 554, with $p = 1$), $I$ is unsatisfiable a.a.s. whenever $d(1 - 1/d^2)^c < 1$; taking $c^*(d) = \lceil d^2 \ln d \rceil + 1$ gives $(1 - 1/d^2)^c \le e^{-c/d^2} < 1/d$, so $d(1 - 1/d^2)^c < 1$. $\square$

### Lemma 2 (Structural boundary lower bound for $H_5$)

*Let $J$ be any sub-instance of $I$ (with $d \ge 3$) that minimally implies a clause $C$ over $\mathrm{var}(\mathrm{CNF}(I))$ in the sense of Definition A.3 (i.e., $J \models C$ and $|V(J)| = \mu(C, I)$). Let $R_{\mathrm{cyc}}(J)$ be the union of all cycle components of length $3$ or $4$ in the underlying undirected graph of $J$. Then:*
$$|V(J)| \;\le\; 18\, w(C) \;+\; |R_{\mathrm{cyc}}(J)| \;+\; 8\,(|E(J)| - |V(J)|).$$
*In particular, when $C = \emptyset$ (a minimally unsatisfiable sub-instance $J$ of $I$), we have $|E(J)| \ge \frac{9}{8}\, |V(J)|$.*

*Proof.* Partition $V(J) = S_0 \sqcup S_1 \sqcup S_2 \sqcup S_{\ge 3}$ by degree in the underlying undirected graph of $J$ ($S_i = \{v \in V(J) \mid \deg_J(v) = i\}$, $S_{\ge 3}$ for $\deg_J(v) \ge 3$), and write $s_i = |S_i|$. For every vertex $x \in V(J)$ with $\deg_J(x) \ge 1$, every CSP assignment $\phi$ satisfying $J$ maps $\phi(x) \in \{0, 1, 2\}$, since the isolated values $\{3, \dots, d - 1\}$ appear in no arc of $H_5$. Let $M(C)$ be the set of CSP variables mentioned by $C$ (i.e., appearing in some literal $x : \alpha$ or $\neg(x : \alpha)$ of $C$); clearly $w(C) \ge |M(C)|$.

1. **Isolated vertices ($S_0$):** Every $x \in S_0$ lies in $M(C)$. Otherwise, any CSP assignment $\phi$ satisfying $J - x$ extends to $J$ by setting $\phi(x) = 0$ (no constraint touches $x$) and still satisfies $C$, giving $J - x \models C$, contradicting $|V(J)| = \mu(C, I)$. Thus $|M(C) \cap S_0| = s_0$.

2. **Degree-1 vertices ($S_1$):** Consider $x \in S_1$ with unique neighbor $y \in V(J)$.
   - If $\deg_J(y) \ge 2$, then $x \in M(C)$: otherwise, in $J' = J - x$ we have $\deg_{J'}(y) \ge 1$, so every satisfying assignment $\phi$ to $J'$ maps $\phi(y) \in \{0, 1, 2\}$; by Lemma 1(a), $\phi$ extends to $\phi(x) \in \{0, 1, 2\}$ satisfying the single constraint between $x$ and $y$, giving $J' \models C$, contradiction.
   - If $\deg_J(y) = 1$ (so $\{x, y\}$ is an isolated edge component of $J$), then $M(C) \cap \{x, y\} \neq \emptyset$: otherwise $J' = J - \{x, y\}$ implies $C$, since any satisfying assignment to $J'$ extends by mapping $(x, y) \mapsto (0, 1)$ if $x \to y$, or $(y, x) \mapsto (0, 1)$ if $y \to x$, contradiction.
   Partitioning $S_1$ into such singletons and isolated pairs gives $|M(C) \cap S_1| \ge s_1 / 2$.

3. **Degree-2 chains ($S_2$):** Each connected component of the induced subgraph $J[S_2]$ is either a path $P = (w_1, \dots, w_\ell)$ ($\ell \ge 1$, sending exactly $2$ outer edges into $S_1 \sqcup S_{\ge 3}$) or a cycle $Q = (w_1, \dots, w_\ell)$ ($\ell \ge 3$, a cycle component of $J$; note $G(n, m)$ is simple, so no $2$-cycles or loops exist).
   - From each path component $P = (w_1, \dots, w_\ell)$, extract $\lfloor \ell / 3 \rfloor$ pairwise disjoint consecutive triples $T_j = \{w_{3j-2}, w_{3j-1}, w_{3j}\}$ ($1 \le j \le \lfloor \ell / 3 \rfloor$). Discard any triple $T_j$ incident to an edge whose other endpoint lies in $S_1$. Since each vertex of $S_1$ has degree $1$ and touches at most one edge entering $S_2$, at most $s_1$ triples are discarded in total. Let $t_P'$ be the number of surviving path triples.
   - From each cycle component $Q = (w_1, \dots, w_\ell)$ with $\ell \ge 5$, extract $t_Q = \lfloor (\ell - 1) / 3 \rfloor$ pairwise disjoint consecutive triples $\{w_{3j-2}, w_{3j-1}, w_{3j}\}$ ($1 \le j \le t_Q$). Let $t_C = \sum_{|Q| \ge 5} t_Q$.
   - Retain all cycle components of length $3$ or $4$ in $R_{\mathrm{cyc}}(J)$.

   **Claim:** Every surviving triple $T = \{w_a, w_{a+1}, w_{a+2}\}$ (counted in $t_P'$ or $t_C$) satisfies $M(C) \cap T \neq \emptyset$.

   *Proof of Claim.* Suppose $M(C) \cap T = \emptyset$, and set $J' = J - T$. Let $u, v \in V(J')$ be the two outer neighbors of $T$ in $J$ (adjacent to $w_a$ and $w_{a+2}$ respectively; since every vertex in $T$ has degree $2$ in $J$, $T$ has no other incident edges). Both keep degree $\ge 1$ in $J'$:
   - If $T$ lies in a cycle component $Q$ of length $\ell \ge 5$, then $u$ and $v$ are distinct vertices of $Q \setminus T$ (since $\ell \ge 5$), each retaining its other cycle edge in $J'$, so $\deg_{J'}(u) = \deg_{J'}(v) = 1$.
   - If $T$ lies in a path component $P$, then $u$ is either another vertex of $P \setminus T$ (losing only its edge to $w_a$, leaving $\deg_{J'}(u) = 1$) or an outer endpoint of $P$ not in $S_1$ (since $T$ was not discarded), hence in $S_{\ge 3}$, so $\deg_J(u) \ge 3$ and removing $T$ deletes at most $2$ edges incident to $u$ (at most $1$ if $u \neq v$, at most $2$ if $u = v$), leaving $\deg_{J'}(u) \ge 1$. Identical for $v$.
   Hence every satisfying assignment $\phi$ to $J'$ maps $\phi(u), \phi(v) \in \{0, 1, 2\}$. By Lemma 1(b), regardless of the orientations of the $4$ edges along $(u, w_a, w_{a+1}, w_{a+2}, v)$, $\phi$ extends to $w_a, w_{a+1}, w_{a+2} \in \{0, 1, 2\}$ satisfying all $4$ constraints (including when $u = v$, since $(\phi(u), \phi(u)) \in \{0, 1, 2\}^2$). This gives a satisfying assignment to $J$ agreeing with $\phi$ on $J'$, hence satisfying $C$, proving $J' \models C$ — contradicting $|V(J)| = \mu(C, I)$. $\square$

   Since $S_0$, $S_1$, and all $t_P' + t_C$ surviving triples are pairwise disjoint subsets of $V(J)$:
   $$w(C) \;\ge\; |M(C)| \;\ge\; s_0 + \frac{s_1}{2} + t_P' + t_C.$$

4. **Counting inequality:** Let $p$ be the number of path components of $J[S_2]$. Each path component sends exactly $2$ edges out of $S_2$ into $S_1 \sqcup S_{\ge 3}$ (even when $\ell = 1$), so $2p \le s_1 + \sum_{v \in S_{\ge 3}} \deg_J(v)$. Each path satisfies $|P| \le 3\lfloor |P|/3 \rfloor + 2$, and at most $s_1$ triples were discarded, so
   $$s_{2,\mathrm{path}} \;\le\; 3(t_P' + s_1) + 2p \;\le\; 3 t_P' + 4 s_1 + \sum_{v \in S_{\ge 3}} \deg_J(v).$$
   For every cycle component $Q$ of length $\ell \ge 5$, writing $\ell - 1 = 3q + r$ ($r \in \{0, 1, 2\}$, $q \ge 1$) yields $\ell = 3q + r + 1 \le 3q + 3 \le 6q = 6 t_Q$, so $s_{2,\mathrm{cyc}\ge 5} \le 6 t_C$. Also $s_{\ge 3} \le \frac{1}{3} \sum_{v \in S_{\ge 3}} \deg_J(v)$. Summing:
   $$|V(J)| \;=\; s_0 + s_1 + s_{2,\mathrm{path}} + s_{2,\mathrm{cyc}\ge 5} + |R_{\mathrm{cyc}}(J)| + s_{\ge 3} \;\le\; s_0 + 5 s_1 + 3 t_P' + 6 t_C + |R_{\mathrm{cyc}}(J)| + \frac{4}{3} \sum_{v \in S_{\ge 3}} \deg_J(v).$$
   Since $2(|E(J)| - |V(J)|) = \sum_{v \in S_{\ge 3}} (\deg_J(v) - 2) - s_1 - 2s_0 \ge \frac{1}{3} \sum_{v \in S_{\ge 3}} \deg_J(v) - s_1 - 2s_0$ (using $3(k - 2) \ge k$ for all $k \ge 3$), multiplying by $4$ gives $\frac{4}{3} \sum_{v \in S_{\ge 3}} \deg_J(v) \le 8(|E(J)| - |V(J)|) + 4 s_1 + 8 s_0$. Substituting yields
   $$|V(J)| \;\le\; 9 s_0 + 9 s_1 + 3 t_P' + 6 t_C + |R_{\mathrm{cyc}}(J)| + 8(|E(J)| - |V(J)|) \;\le\; 18\, w(C) + |R_{\mathrm{cyc}}(J)| + 8(|E(J)| - |V(J)|).$$
   When $C = \emptyset$, $w(C) = 0$ (forcing $s_0 = s_1 = t_P' = t_C = 0$), and $|R_{\mathrm{cyc}}(J)| = 0$ because every cycle component $Q$ of length $3$ or $4$ is disconnected from $J \setminus Q$ and is satisfiable by Lemma 1(c), so deleting $Q$ preserves unsatisfiability and contradicts minimality of $J$. Thus $|V(J)| \le 8(|E(J)| - |V(J)|)$, i.e., $|E(J)| \ge \frac{9}{8}\, |V(J)|$. $\square$

### Proof of Part 3 (Exponential resolution complexity)

Fix constant $d \ge 3$ and constant $c > 0$. Set $\gamma = 1/16$ and $A = e(2ec)^{1+\gamma}$, and choose constant $\alpha^* > 0$ small enough that $2ec\alpha^* < 1$ and $A(\alpha^*)^\gamma \le 1/2$. Let $m = \lfloor cn \rfloor$ and $N = \binom{n}{2}$.

1. **Local sparsity of $G(n, m)$:** For $1 \le r \le \alpha^* n$, set $q_r = \lceil (1 + \gamma) r \rceil$. For $r \in \{1, 2, 3\}$, $\binom{r}{2} < q_r$, so no $(r, q_r)$-dense subgraph exists. For $r \ge 4$ (and $n \ge 2$, so $m/N \le 4c/n$, and $q_r \le m$):
   $$\Pr[G(n, m) \text{ is } (r, q_r)\text{-dense}] \;\le\; \binom{n}{r}\binom{\binom{r}{2}}{q_r}\frac{\binom{N-q_r}{m-q_r}}{\binom{N}{m}} \;\le\; \left(\frac{en}{r}\right)^r \left(\frac{er^2}{2q_r}\cdot\frac{4c}{n}\right)^{q_r} \;\le\; \left(\frac{en}{r}\right)^r \left(\frac{2ecr}{n}\right)^{(1+\gamma)r} \;=\; \left(A\left(\frac{r}{n}\right)^\gamma\right)^r,$$
   using $\frac{\binom{N-q}{m-q}}{\binom{N}{m}} = \prod_{j=0}^{q-1} \frac{m-j}{N-j} \le (m/N)^q$, $\frac{r}{2q_r} \le \frac{1}{2}$, and $\frac{2ecr}{n} \le 2ec\alpha^* < 1$. Summing over $4 \le r \le \log^2 n$ gives at most $(\log^2 n) \cdot \bigl(A(\log^2 n / n)^\gamma\bigr)^4 = O((\log^{10} n)/n^{1/4}) = o(1)$; summing over $\log^2 n < r \le \alpha^* n$ gives at most $n \cdot 2^{-\log^2 n} = o(1)$. Hence w.h.p. every sub-instance $J$ with $|V(J)| \le \alpha^* n$ satisfies $|E(J)| < \frac{17}{16} |V(J)|$.

2. **Short cycles:** The expected total number of $3$- and $4$-cycles in $G(n, m)$ is at most $\binom{n}{3}(4c/n)^3 + 3\binom{n}{4}(4c/n)^4 \le \frac{(4c)^3}{6} + \frac{(4c)^4}{8} = O(1)$. By Markov's inequality, w.h.p. $G(n, m)$ has at most $\log n$ cycles of length $3$ or $4$, hence $|R_{\mathrm{cyc}}(J)| \le 4 \log n$ for every sub-instance $J$ of $I$.

3. **Width and size:** Assume both high-probability events hold (probability $1 - o(1)$). Since $\frac{9}{8} > \frac{17}{16}$, Lemma 2 implies no minimally unsatisfiable sub-instance has size $\le \alpha^* n$, so $\mu(\emptyset, I) > \alpha^* n$ (if $I$ is satisfiable, no refutation exists at all). For any resolution refutation $\pi$ of $\mathrm{CNF}(I)$, Lemma 1 of Mitchell (2002b) (Gao & Culberson p. 549, Theorem A.2) guarantees a clause $C \in \pi$ with $\frac{\alpha^*}{2} n \le \mu(C, I) \le \alpha^* n$. Taking a sub-instance $J$ minimally implying $C$ with $|V(J)| = \mu(C, I)$, we have $|E(J)| < \frac{17}{16}|V(J)|$, hence $|V(J)| - 8(|E(J)| - |V(J)|) > \frac{1}{2}|V(J)| \ge \frac{\alpha^*}{4} n$. By Lemma 2, for all sufficiently large $n$:
   $$w(C) \;\ge\; \frac{\alpha^* n / 4 - 4 \log n}{18} \;\ge\; \frac{\alpha^*}{80} n.$$
   Since $\mathrm{CNF}(I)$ has $d n$ Boolean variables and initial clause width $w(\mathrm{CNF}(I)) = \max(d, 2) = d$ (constant for fixed $d$), Ben-Sasson & Wigderson (2001) yields
   $$\mathrm{Res}(\mathrm{CNF}(I)) \;\ge\; \exp\!\left(\Omega\!\left(\frac{(\alpha^* n / 80 - d)^2}{d n}\right)\right) \;=\; 2^{\Omega(n)}.$$
   Together with Part 2, $I$ is `UNSAT` a.a.s. for $c > c^*(d)$, so genuine refutations exist and all have size $2^{\Omega(n)}$ a.a.s. $\square$

*(Remark: $H_5$ is also a strongly connected smooth core digraph with no $2$-WNU polymorphism, checked by `verify.py`, so worst-case $\mathrm{CSP}(\{H_5\})$ is `NP`-complete by Barto, Kozik, & Niven 2009.)*

---

## 3. Theorem 2: Sharp Contrast — Single Symmetric Irreflexive Relation

**Theorem 2.** *If $|\mathcal{L}| = 1$ and the unique relation $L \in \mathcal{L}$ on $D = \{0, \dots, d - 1\}$ ($d \ge 3$) is **symmetric** ($L = L^\top$) and irreflexive, then $t > d^2 - 6$ implies $|L| \le 4$ (at most $2$ undirected edges: isomorphic to $\emptyset$, $K_2$, $2K_2$ [only for $d \ge 4$], or $P_3$). Every such template satisfies $\mathrm{CSP}(\{L\}) \in \mathrm{P}$, and for every fixed constant $c > 1$, random $I \sim B_{n,m}^{d,t}[\{L\}]$ ($m = \lfloor cn \rfloor$) is unsatisfiable a.a.s. and admits a resolution refutation of $\mathrm{CNF}(I)$ of size $O(d^2 n)$ (hence $O(n)$ for fixed $d$).*

*Proof.* Since $L$ is symmetric and irreflexive, $|L| = 2|E(L)|$ is even. Thus $t = d^2 - |L| > d^2 - 6$ implies $|L| \le 4$, i.e., $|E(L)| \le 2$. Up to relabeling $D$, the only possibilities are $\emptyset$ ($0$ edges), $K_2$ ($1$ edge $\{a, b\}$), $2K_2$ ($2$ disjoint edges $\{a, b\}, \{c, d\}$, possible only when $d \ge 4$), and $P_3$ ($2$ adjacent edges $\{a, b\}, \{b, c\}$). All four are bipartite (hence 2-colorable in linear time, $\mathrm{CSP}(\{L\}) \in \mathrm{P}$).

For any fixed $c > 1$ (chosen so the elementary bipartition union bound suffices without supercritical giant-component machinery), summing over all $2^n$ bipartitions $(A, B)$ of $V$ gives
$$\Pr[G(n, m) \text{ bipartite}] \;\le\; 2^n \cdot \frac{\binom{\lfloor n^2/4 \rfloor}{m}}{\binom{\binom{n}{2}}{m}} \;\le\; 2^n \left(\frac{n^2/4}{n(n-1)/2}\right)^m \;=\; 2^n \left(\frac{n}{2(n-1)}\right)^m \;\le\; 2 \cdot 2^{(1-c)n} e^{cn/(n-1)} \;=\; 2^{(1-c)n} e^{O(c)} \;\to\; 0.$$
Thus $G(n, m)$ a.a.s. contains an odd cycle $x_0, x_1, \dots, x_{2k}, x_0$ ($2k + 1 \le n$, indices modulo $2k + 1$). On this cycle, $\mathrm{CNF}(I)$ is refuted in $O(d^2 k) = O(d^2 n)$ resolution steps:

1. **Active-domain reduction ($O(d^2 k)$ steps):** For each cycle vertex $x_i$ ($2k + 1$ vertices) and each isolated value $q \in D$ ($d - |V(L)|$ values with no incident edge in $L$), resolve the $d$ nogood clauses $\neg(x_i : q) \lor \neg(x_{i+1} : r)$ ($r \in D$) with the domain clause $\bigvee_{r \in D} (x_{i+1} : r)$ to derive the unit clause $\neg(x_i : q)$ in $d$ steps, and then resolve with $\bigvee_{r \in D} (x_i : r)$ to delete $(x_i : q)$ in $1$ step. This produces the active-domain clause $D_i = \bigvee_{r \in V(L)} (x_i : r)$ of width $|V(L)| \le 4$ for every $i$, costing $(2k + 1)(d - |V(L)|)(d + 1) = O(d^2 k) = O(d^2 n)$ steps. (On $C_5$ with $d = 4$ and $L = \emptyset$, this is $5 \times 4 \times 5 = 100$ steps.)
2. **Case $\emptyset$:** $D_0 = \emptyset$ already concludes the refutation ($O(d^2)$ steps if performed only at $x_0$).
3. **Case $K_2$ ($\{a, b\}$):** From $D_{i+1} = (x_{i+1} : a \lor x_{i+1} : b)$ and $\neg(x_i : a) \lor \neg(x_{i+1} : a)$, derive $\neg(x_i : a) \lor x_{i+1} : b$ (and symmetrically $a \leftrightarrow b$). Chaining across $2k$ edges derives $\neg(x_0 : a) \lor x_{2k} : a$, which resolves with $\neg(x_{2k} : a) \lor \neg(x_0 : a)$ to yield $\neg(x_0 : a)$; symmetrically derive $\neg(x_0 : b)$; resolve both with $D_0$ to get $\emptyset$ ($O(k)$ steps).
4. **Case $2K_2$ ($\{a, b\}, \{c, d\}$, $d \ge 4$):** For each edge $(x_i, x_{i+1})$, resolve $D_{i+1}$ with the $3$ nogoods forbidding $a, c, d$ alongside $x_i : a$ to derive $\neg(x_i : a) \lor x_{i+1} : b$, and symmetrically for $b \to a$, $c \to d$, $d \to c$. Chaining independently on $\{a, b\}$ and $\{c, d\}$ derives the four unit clauses $\neg(x_0 : a), \neg(x_0 : b), \neg(x_0 : c), \neg(x_0 : d)$, which resolve with $D_0$ to yield $\emptyset$ ($O(k)$ steps).
5. **Case $P_3$ ($\{a, b\}, \{b, c\}$):** From $D_{i+1} = (x_{i+1} : a \lor x_{i+1} : b \lor x_{i+1} : c)$ and nogoods, derive $\neg(x_i : b) \lor x_{i+1} : a \lor x_{i+1} : c$, $\neg(x_i : a) \lor x_{i+1} : b$, and $\neg(x_i : c) \lor x_{i+1} : b$ ($O(1)$ steps per edge). Composing two steps gives $\neg(x_i : b) \lor x_{i+2} : b$ and $\neg(x_i : a) \lor x_{i+2} : a \lor x_{i+2} : c$ (and for $c$). Chaining across $2k$ edges and closing with the nogoods on $(x_{2k}, x_0)$ derives $\neg(x_0 : b)$, $\neg(x_0 : a)$, and $\neg(x_0 : c)$, which resolve with $D_0$ to yield $\emptyset$ ($O(k)$ steps).

Total refutation size is $O(d^2 k + k) = O(d^2 n)$. $\square$

---

## 4. Scope and Non-Claims

- Disproves Gao & Culberson's §3.4 (p. 529) conjecture $t = d^2 - 6$ for **all** fixed $d > 3$ (and $d = 3$, $t = 4 > 3$) under the paper's §2.1 & §3.2 ordered-pair / bipartite-graph model $B_{n,m}^{d,t}[\{L(G, \iota_\ell, \iota_r)\}]$ via $H_5 = K_3 \setminus \{(1, 0)\}$ at $t = d^2 - 5$.
- Simultaneously proves $t = d^2 - 6$ **is** sharp under the stronger single-symmetric-irreflexive-relation restriction ($|\mathcal{L}| = 1, L = L^\top$), with explicit $O(d^2 n)$ resolution refutations for every fixed $c > 1$.
- Does **not** settle whether $t = d^2 - 4$ is achievable for a single asymmetric relation: in particular, the smooth irreflexive $4$-arc relation $H_4 = K_3 \setminus \{(1, 2), (2, 0)\} = \{(0,1),(0,2),(1,0),(2,1)\}$ fails $4$-path fullness for all $16/16$ orientations (checked by `verify.py`) and has $1$-step forcing arcs.
- Does **not** classify $|\mathcal{L}| \ge 2$ symmetric relations of size $4$ ($t = d^2 - 4$), nor growing domain size $d = d(n)$.
- **Disclaimer:** Nothing in this file has been externally peer-reviewed or formalized in Lean 4.

---

## 5. Computational Verification (`verify.py`)

Command (exit code `0`):
```text
.venv/bin/python -B -W error -u targets/gao-culberson-jair2155-tightness-conjecture/verify.py
```

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=3908 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] open_calls=[31] | H5=CORE_SMOOTH_NO2WNU P4_FULL=16/16 CYC23456=124 | H4_P4_NONFULL=16/16 | LEM2_ARITH=OK | SYM_LE4=22(2K2=3,P3=12) | RES_C5_D4=EMP:100,K2:70,2K2:80,P3:71 | ALL_CHECKS_PASSED
```
