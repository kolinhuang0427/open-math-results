# $\mathsf{DP}$-Completeness of $\mathrm{Exact}\text{-}(4, \{0,1\}, \mathbb{N})\text{-Partition}$ and $\mathsf{BH}_{2r}(\mathsf{NP})$-Completeness

## Notation

All graphs considered are finite, simple, and undirected. For a graph $G = (V, E)$, a **$(k, \{0,1\}, \mathbb{N})$-partition** (equivalently, a $1$-defective $k$-coloring) is a coloring $c : V(G) \to \{1, \dots, k\}$ such that every vertex $v \in V(G)$ has at most one neighbor of color $c(v)$, i.e.,
$$\bigl|\{u \in N_G(v) : c(u) = c(v)\}\bigr| \in \{0, 1\} \qquad \text{for all } v \in V(G).$$
(Since $\rho = \mathbb{N}$, there is no restriction on neighbors of other colors.) As in `arXiv:cs/0212016v3` (`main.tex` L2414–L2421), define
$$\alpha(G) := \min \bigl\{k \in \mathbb{Z}_{>0} \mid G \in (k, \{0,1\}, \mathbb{N})\text{-Partition}\bigr\}.$$
The exact decision problem is
$$\mathrm{Exact}\text{-}(k, \{0,1\}, \mathbb{N})\text{-Partition} := \{G \mid \alpha(G) = k\},$$
and for a finite set $M \subseteq \mathbb{Z}_{>0}$,
$$\mathrm{Exact}\text{-}M\text{-}(\{0,1\}, \mathbb{N})\text{-Partition} := \{G \mid \alpha(G) \in M\}.$$

For a graph $H = (V, E)$, the **lexicographic product** $H[K_2]$ has vertex set $V(H) \times \{1, 2\}$ (writing $v_1 := (v, 1)$ and $v_2 := (v, 2)$) and edge set
$$E\bigl(H[K_2]\bigr) := \bigl\{\{v_1, v_2\} : v \in V(H)\bigr\} \;\cup\; \bigl\{\{u_a, v_b\} : \{u, v\} \in E(H),\; a, b \in \{1, 2\}\bigr\}.$$
Thus $|V(H[K_2])| = 2|V(H)|$, $|E(H[K_2])| = |V(H)| + 4|E(H)|$, and $H[K_2]$ is always finite, simple, and isolate-free (every vertex $v_a$ is adjacent to $v_{3-a}$). Moreover, if $H$ is connected, then $H[K_2]$ is connected.

---

## Theorem 1 (Universal Exact Defective-1 Equivalence)

For every finite simple graph $H$ with $|V(H)| \ge 1$,
$$\alpha\bigl(H[K_2]\bigr) \;=\; \chi(H).$$

### Proof

**Upper bound $\alpha(H[K_2]) \le \chi(H)$.**
Let $\phi : V(H) \to \{1, \dots, k\}$ be a proper $k$-coloring of $H$ with $k = \chi(H)$. Define $c : V(H[K_2]) \to \{1, \dots, k\}$ by $c(v_1) = c(v_2) := \phi(v)$ for every $v \in V(H)$. For each $v \in V(H)$ and $a \in \{1, 2\}$, the neighbors of $v_a$ in $H[K_2]$ are $v_{3-a}$ (which has color $\phi(v) = c(v_a)$) and $\{u_1, u_2 : u \in N_H(v)\}$ (each of which has color $\phi(u) \neq \phi(v)$ because $\phi$ is proper). Hence $|\{w \in N_{H[K_2]}(v_a) : c(w) = c(v_a)\}| = 1 \in \{0, 1\}$. Thus $c$ is a $(k, \{0,1\}, \mathbb{N})$-partition of $H[K_2]$, giving $\alpha(H[K_2]) \le \chi(H)$.

**Lower bound $\chi(H) \le \alpha(H[K_2])$.**
Let $c : V(H[K_2]) \to \{1, \dots, k\}$ be a $(k, \{0,1\}, \mathbb{N})$-partition of $H[K_2]$ with $k = \alpha(H[K_2])$. We construct a proper $k$-coloring $\phi : V(H) \to \{1, \dots, k\}$ of $H$.

Partition $V(H) = M \sqcup B$, where
$$M := \{v \in V(H) : c(v_1) = c(v_2)\}, \qquad B := \{v \in V(H) : c(v_1) \neq c(v_2)\}.$$
For each $v \in M$, set $\phi(v) := c(v_1)$. For each $v \in B$, define the $2$-element color list $L(v) := \{c(v_1), c(v_2)\} \subseteq \{1, \dots, k\}$.

1. **Color exclusion around $M$.**
   Take any $v \in M$ and let $\gamma := \phi(v) = c(v_1) = c(v_2)$. Because $\{v_1, v_2\} \in E(H[K_2])$, vertex $v_1$ already has one neighbor ($v_2$) of color $\gamma$. Since $v_1$ has at most one neighbor of color $\gamma$ in $H[K_2]$ and is adjacent to both $u_1$ and $u_2$ for every $u \in N_H(v)$, we obtain
   $$\gamma \notin \{c(u_1), c(u_2)\} \qquad \text{for every } u \in N_H(v).$$
   Consequently:
   - For every edge $\{u, v\} \in E(H)$ with $u, v \in M$, $\phi(u) \neq \phi(v)$.
   - For every edge $\{u, v\} \in E(H)$ with $v \in M$ and $u \in B$, $\phi(v) \notin L(u)$, so any choice $\phi(u) \in L(u)$ satisfies $\phi(u) \neq \phi(v)$.

2. **Conflicting subgraph $(B, F)$ has maximum degree at most $2$.**
   Define the edge subset
   $$F := \bigl\{\{u, v\} \in E(H[B]) : L(u) \cap L(v) \neq \emptyset\bigr\},$$
   and consider the simple graph $\mathcal{B} := (B, F)$. Fix any vertex $v \in B$ and any color $\gamma \in L(v)$. There is a unique $a \in \{1, 2\}$ with $c(v_a) = \gamma$. For every neighbor $u \in N_H(v) \cap B$ such that $\gamma \in L(u)$, there is a vertex $u_b \in \{u_1, u_2\}$ with $c(u_b) = \gamma$, and $\{v_a, u_b\} \in E(H[K_2])$. Because distinct vertices $u \in N_H(v) \cap B$ yield distinct vertices $u_b$, and $v_a$ has at most one neighbor of color $\gamma$ in $H[K_2]$, we have
   $$\bigl|\{u \in N_H(v) \cap B : \gamma \in L(u)\}\bigr| \;\le\; 1.$$
   Every neighbor $u$ of $v$ in $\mathcal{B}$ satisfies $L(u) \cap L(v) \neq \emptyset$, so summing over the two elements $\gamma \in L(v)$ yields
   $$\deg_{\mathcal{B}}(v) \;\le\; \sum_{\gamma \in L(v)} \bigl|\{u \in N_H(v) \cap B : \gamma \in L(u)\}\bigr| \;\le\; 1 + 1 \;=\; 2.$$

3. **List-coloring every component of $\mathcal{B}$.**
   Because $\Delta(\mathcal{B}) \le 2$, every connected component $C$ of $\mathcal{B}$ is an isolated vertex, a path, or a cycle.
   - **Isolated vertex or path:** Write $C = (w_1, w_2, \dots, w_t)$ ($t \ge 1$). Pick any $\phi(w_1) \in L(w_1)$, and for $s = 2, \dots, t$, since $|L(w_s)| = 2$, pick any $\phi(w_s) \in L(w_s) \setminus \{\phi(w_{s-1})\}$. Every edge of $C$ receives distinct colors.
   - **Cycle:** Write $C = (w_1, w_2, \dots, w_t, w_1)$ ($t \ge 3$). We claim that the lists $L(w_1), \dots, L(w_t)$ cannot all be identical. Indeed, if $L(w_1) = L(w_2) = L(w_t) = \{\gamma_1, \gamma_2\}$, then since $t \ge 3$, $w_2$ and $w_t$ are two distinct neighbors of $w_1$ in $H[B]$ both containing $\gamma_1$ in their lists, contradicting the bound $|\{u \in N_H(w_1) \cap B : \gamma_1 \in L(u)\}| \le 1$ from Step 2. Hence there is an index $s$ with $L(w_s) \neq L(w_{s-1})$ (indices modulo $t$). Relabel cyclically so that $L(w_1) \neq L(w_t)$. Since $|L(w_1)| = |L(w_t)| = 2$, the set $L(w_1) \setminus L(w_t)$ is nonempty; choose $\phi(w_1) \in L(w_1) \setminus L(w_t)$. Then for $s = 2, \dots, t$, greedily choose $\phi(w_s) \in L(w_s) \setminus \{\phi(w_{s-1})\}$. For the closing edge $\{w_t, w_1\}$, we have $\phi(w_t) \in L(w_t)$ while $\phi(w_1) \notin L(w_t)$, so $\phi(w_t) \neq \phi(w_1)$. Every edge of $C$ receives distinct colors.

4. **Validity of $\phi$ on all of $E(H)$.**
   Let $\{u, v\} \in E(H)$. If at least one endpoint lies in $M$, then $\phi(u) \neq \phi(v)$ by Step 1. If $u, v \in B$ and $\{u, v\} \in F$, then $\phi(u) \neq \phi(v)$ by Step 3. If $u, v \in B$ and $\{u, v\} \notin F$, then $L(u) \cap L(v) = \emptyset$, so $\phi(u) \in L(u)$ and $\phi(v) \in L(v)$ automatically satisfy $\phi(u) \neq \phi(v)$.

Therefore $\phi : V(H) \to \{1, \dots, k\}$ is a proper $k$-coloring of $H$, so $\chi(H) \le k = \alpha(H[K_2])$. Combining both bounds gives $\alpha(H[K_2]) = \chi(H)$. $\square$

---

## Lemma 1 (Nonempty-Parts Convention)

Let $H$ be a finite simple graph with $|V(H)| \ge 1$, and let $k \in \mathbb{Z}_{>0}$ satisfy $k \le 2|V(H)|$. Then $H[K_2]$ admits a partition into $k$ **nonempty** $(\{0,1\}, \mathbb{N})$-sets if and only if $\chi(H) \le k$.

### Proof

($\Rightarrow$) Any nonempty-part $(k, \{0,1\}, \mathbb{N})$-partition is a $(k, \{0,1\}, \mathbb{N})$-partition, so $\chi(H) = \alpha(H[K_2]) \le k$ by Theorem 1.

($\Leftarrow$) Suppose $\chi(H) \le k \le 2|V(H)|$. Take a proper $\chi(H)$-coloring $\phi : V(H) \to \{1, \dots, \chi(H)\}$ (by minimality of $\chi(H)$, every color class is nonempty) and set $V_i := \{v_1, v_2 : \phi(v) = i\}$ for $1 \le i \le \chi(H)$. As in Theorem 1, these form $\chi(H)$ nonempty $(\{0,1\}, \mathbb{N})$-sets partitioning $V(H[K_2])$. While the current number of parts $r$ is strictly less than $k$, since $\sum_{i=1}^r |V_i| = 2|V(H)| \ge k > r$, some part $V_i$ has $|V_i| \ge 2$. Move one vertex $x \in V_i$ into a new singleton part $V_{r+1} := \{x\}$. Deleting $x$ from $V_i$ cannot increase the degree of any remaining vertex in $V_i$, the singleton $\{x\}$ has internal degree $0 \in \{0, 1\}$, and both $V_i \setminus \{x\}$ and $\{x\}$ remain nonempty. After $k - \chi(H)$ steps we obtain $k$ nonempty $(\{0,1\}, \mathbb{N})$-sets partitioning $V(H[K_2])$. $\square$

---

## Lemma 2 (Connectedness & Size Padding)

For any finite simple graph $H$ with $\chi(H) \ge 2$ and any target integer $N \ge 1$, let $H'$ be constructed in polynomial time from $H$ by:
1. if $H$ has more than one connected component, adding one new vertex $z$ adjacent to exactly one chosen vertex $r_j$ from each connected component $C_j$ of $H$;
2. if the resulting graph has fewer than $N$ vertices, attaching a pendant path of the required length to a single vertex.

Then $H'$ is finite, simple, connected, satisfies $|V(H')| \ge N$, and satisfies $\chi(H') = \chi(H)$.

### Proof

Since $H$ is an induced subgraph of $H'$, $\chi(H') \ge \chi(H)$. Conversely, given a proper $k$-coloring ($k = \chi(H) \ge 2$) of $H$, permute the color labels independently on each connected component $C_j$ of $H$ so that every chosen representative $r_j$ receives color $1$. Assign color $2$ (which exists since $k \ge 2$) to the hub vertex $z$. Finally, properly $2$-color the attached pendant path alternately with colors $\{1, 2\}$ starting opposite its attachment vertex. Thus $\chi(H') \le k = \chi(H)$. $\square$

---

## Theorem 2 ($\mathsf{DP}$-Completeness for Every Fixed $k \ge 4$)

For every fixed integer $k \ge 4$, $\mathrm{Exact}\text{-}(k, \{0,1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{DP}$-complete (even restricted to finite, simple, connected, isolate-free graphs, and identically whether empty parts are permitted or all parts are required to be nonempty).

### Proof

**Membership in $\mathsf{DP}$.**
We have
$$\mathrm{Exact}\text{-}(k, \{0,1\}, \mathbb{N})\text{-Partition} = \{G : G \in (k, \{0,1\}, \mathbb{N})\text{-Partition}\} \cap \overline{\{G : G \in (k-1, \{0,1\}, \mathbb{N})\text{-Partition}\}}.$$
Testing whether a given $k$-partition of $V(G)$ has maximum internal degree $\le 1$ in every part takes polynomial time, so $(t, \{0,1\}, \mathbb{N})\text{-Partition} \in \mathsf{NP}$ for every fixed $t \ge 1$ (under either part-nonemptiness convention). Thus $\mathrm{Exact}\text{-}(k, \{0,1\}, \mathbb{N})\text{-Partition} \in \mathsf{DP}$.

**$\mathsf{DP}$-hardness.**
By Rothe (`arXiv:cs/0109018v1`, `main.tex` L1136–L1140, IPL 87(1):7–12, 2003), $\mathrm{Exact}\text{-}\{4\}\text{-Colorability}$ is $\mathsf{DP}$-complete. For any fixed $k \ge 4$, $\mathrm{Exact}\text{-}\{k\}\text{-Colorability}$ is also $\mathsf{DP}$-complete via the polynomial-time join map $H \mapsto H \oplus K_{k-4}$ (taking $H \oplus K_0 := H$), since $\chi(H \oplus K_{k-4}) = \chi(H) + (k - 4)$.

Given an instance $H$ of $\mathrm{Exact}\text{-}\{k\}\text{-Colorability}$:
- If $E(H) = \emptyset$ (so $\chi(H) \le 1 < k$), output the fixed connected isolate-free NO-instance $K_2$ (which has $\alpha(K_2) = 1 < 4 \le k$, and does not admit a nonempty-part $(k, \{0,1\}, \mathbb{N})$-partition since $k > 2 = |V(K_2)|$).
- Otherwise $\chi(H) \ge 2$. Construct $H'$ via Lemma 2 with $N = k + 1$, and output $G := H'[K_2]$.

The map $H \mapsto G$ is computable in polynomial time (and the core map $H \mapsto H[K_2]$ is logspace-computable), and $G$ is finite, simple, connected, and isolate-free with $|V(G)| = 2|V(H')| \ge 2(k + 1) > k + 1$. By Theorem 1 and Lemma 2,
$$\alpha(G) = \alpha\bigl(H'[K_2]\bigr) = \chi(H') = \chi(H).$$
Since both $k \le |V(G)|$ and $k - 1 \le |V(G)|$, Lemma 1 implies that under *either* the possibly-empty-parts or nonempty-parts convention, $G \in (t, \{0,1\}, \mathbb{N})\text{-Partition} \iff \chi(H) \le t$ for $t \in \{k - 1, k\}$. Hence
$$G \in \mathrm{Exact}\text{-}(k, \{0,1\}, \mathbb{N})\text{-Partition} \;\Longleftrightarrow\; \chi(H) = k.$$
Thus $\mathrm{Exact}\text{-}(k, \{0,1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{DP}$-complete for every fixed $k \ge 4$. $\square$

---

## Theorem 3 ($\mathsf{BH}_{2r}(\mathsf{NP})$-Completeness)

For every fixed integer $r \ge 1$, let $M_r := \{3r + 1, 3r + 3, \dots, 5r - 1\}$. Then $\mathrm{Exact}\text{-}M_r\text{-}(\{0,1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{BH}_{2r}(\mathsf{NP})$-complete (even on finite, simple, connected, isolate-free graphs, and under both part-nonemptiness conventions).

### Proof

**Membership in $\mathsf{BH}_{2r}(\mathsf{NP})$.**
Since $M_r$ consists of $r$ integers, $\mathrm{Exact}\text{-}M_r\text{-}(\{0,1\}, \mathbb{N})\text{-Partition} = \bigcup_{i \in M_r} \mathrm{Exact}\text{-}(i, \{0,1\}, \mathbb{N})\text{-Partition}$ is a union of $r$ languages in $\mathsf{DP}$ (each $\mathrm{Exact}\text{-}(i, \{0,1\}, \mathbb{N})\text{-Partition} = \{G : G \in (i, \{0,1\}, \mathbb{N})\text{-Partition}\} \cap \overline{\{G : G \in (i-1, \{0,1\}, \mathbb{N})\text{-Partition}\}} \in \mathsf{DP}$), and therefore belongs to $\mathsf{BH}_{2r}(\mathsf{NP})$ (analogously to `arXiv:cs/0212016v3`, `main.tex` L2705–L2715).

**$\mathsf{BH}_{2r}(\mathsf{NP})$-hardness.**
By Rothe (`arXiv:cs/0109018v1`, `main.tex` L1136–L1140), $\mathrm{Exact}\text{-}M_r\text{-Colorability}$ is $\mathsf{BH}_{2r}(\mathsf{NP})$-complete. Given an instance $H$ of $\mathrm{Exact}\text{-}M_r\text{-Colorability}$:
- If $E(H) = \emptyset$ (so $\chi(H) \le 1 < 3r + 1 = \min M_r$), output the fixed connected isolate-free NO-instance $K_2$ (which has $\alpha(K_2) = 1 \notin M_r$).
- Otherwise $\chi(H) \ge 2$. Construct $H'$ via Lemma 2 with $N = 5r$ (so $|V(H'[K_2])| \ge 10r > 5r = \max M_r + 1$), and output $G := H'[K_2]$.

By Theorem 1 and Lemma 2, $\alpha(G) = \chi(H') = \chi(H)$. By Lemma 1, for every $t \in M_r \cup \{m - 1 : m \in M_r\}$, since $t \le 5r - 1 < |V(G)|$, $G$ has a (possibly-empty or nonempty) $(t, \{0,1\}, \mathbb{N})$-partition iff $\chi(H) \le t$. Hence $\alpha(G) \in M_r \iff \chi(H) \in M_r$, completing the reduction. $\square$

*(Remark: This matches the optimal known range $M_r = \{3r+1, 3r+3, \dots, 5r-1\}$ for $\mathrm{Exact}\text{-}M_r\text{-Colorability}$ in `cs/0109018v1`, improving the `cs/0212016v3` lift pattern $\{4r+1, 4r+3, \dots, 6r-1\}$ down by $r$ at every element.)*

---

## Verification & Non-Claims

Run `.venv/bin/python -B -W error -u targets/riege-cs0212016-exact-def1-partition/verify.py`. It uses exact integer/SAT arithmetic (zero floats, zero divisions) to verify Theorem 1 exhaustively on all $1099$ labeled graphs on $n = 1, \dots, 5$ plus $8$ named graphs up to $\chi = 5$ (including Grötzsch $M_4$, $M_4 \oplus K_1$, $C_5[K_2]$, and Kneser $\mathrm{KG}(7,2)$), stress-tests the constructive extractor $\phi$ on $144$ forced-bichromatic $(k, \{0,1\}, \mathbb{N})$-colorings (exercising $M$/$B$ exclusion, disjoint-list edges in $E(H[B]) \setminus F$, $\Delta(\mathcal{B}) \le 2$, and cycle list-coloring), checks Lemmas 1–2 and Theorem 2 on `SAT-UNSAT` proxy graphs for $k = 4, 5, 6$, and verifies Rothe's join-sum identity $\sum_{i=1}^r \max(\chi(\rho), \chi(\sigma)) = 5r - s$ for $M_r$ ($r = 1, \dots, 5$).

**Non-claims:** Whether $\mathrm{Exact}\text{-}(3, \{0,1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{DP}$-complete remains open. Row $\sigma = \{1\}, \rho = \mathbb{N}$ ($k \ge 4$) and row $\sigma = \mathbb{N}^+, \rho = \mathbb{N}^+$ ($k \ge 2$) are already settled in separate repo targets and are not claimed here.
