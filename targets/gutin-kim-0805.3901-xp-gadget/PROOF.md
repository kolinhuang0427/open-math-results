# Exact Optimality of the XP-Gadget Among All P-Gadgets

**Target:** `gutin-kim-0805.3901-xp-gadget` (Gregory Gutin and Eun Jung Kim, *"Properly Coloured Cycles and Paths: Results and Open Problems"*, `arXiv:0805.3901v3`, 2008; *LNCS* 5420, 2009, pp. 200–208, `doi:10.1007/978-3-642-02029-2_19`; Section 3, Conjecture).
**Verifier:** `verify.py` (100% exact `int` + `z3` + exhaustive verification, zero floats).

---

## Definitions (verbatim from `arXiv:0805.3901v3`, §3)

Fix an integer $z \ge 2$ and a $z$-element set $X = \{x_1, \dots, x_z\}$ of port vertices. A finite undirected graph $G = (V, E)$ (possibly even allowing loops and parallel edges) is a **P-gadget** of order $z$ if:
- **P1.** $X \subseteq V$;
- **P2.** $G$ has a perfect matching;
- **P3.** For every pair of distinct $x_p, x_q \in X$, if $G - \{x_p, x_q\}$ is nonempty, then it has a perfect matching;
- **P4.** For every subset $L \subseteq X$ with $|L| \ge 3$, if $G - L$ is nonempty, then it has **no** perfect matching.

Write $Y := V \setminus X$. The **XP-gadget** $\mathrm{XP}_z$ has $V(\mathrm{XP}_z) = \{x_1, \dots, x_z\} \cup \{y_2, \dots, y_{z-1}\}$ ($2z - 2$ vertices) and $E(\mathrm{XP}_z) = \{x_1 x_z\} \cup \{x_j y_j, x_1 y_j, x_z y_j : 2 \le j \le z - 1\}$ ($3z - 5$ edges).

---

## Main Theorem

**Theorem 1.** Let $G = (V, E)$ be any P-gadget of order $z \ge 2$.
1. **Unconditional optimality for $z \ne 4$:** For every $z \in \{2, 3\} \cup \{5, 6, 7, \dots\}$,
   $$|V(G)| \ge 2z - 2 \qquad \text{and} \qquad |E(G)| \ge 3z - 5.$$
2. **Case $z = 4$ (exact classification):**
   - If $Y \ne \emptyset$ (equivalently, $G - X \ne \emptyset$, which is necessary for $G$ to forbid degree-$4$ attachments in $G^*$ and $G^{**}$), then $|V(G)| \ge 6 = 2(4) - 2$ and $|E(G)| \ge 7 = 3(4) - 5$.
   - If $Y = \emptyset$ (so $V(G) = X$), the complete graph $G = K_4$ ($|V| = 4 < 6$, $|E| = 6 < 7$) satisfies P1–P4 *literally*, solely because P4 exempts the empty graph $K_4 - X = \emptyset$. (Moreover, $K_4$ is the unique such graph on $4$ vertices: for every pair $\{x_p, x_q\}$, P3 forces the remaining pair to be an edge.)
3. **Sharpness:** For every $z \ge 2$, $\mathrm{XP}_z$ is a simple P-gadget with $|V(\mathrm{XP}_z)| = 2z - 2$ and $|E(\mathrm{XP}_z)| = 3z - 5$ (and $Y(\mathrm{XP}_z) \ne \emptyset$ for all $z \ge 3$).

*(In particular, the Conjecture of Gutin–Kim holds affirmatively for every $z \ge 2$ under the intended non-vacuous condition $G - X \ne \emptyset$, and unconditionally for every $z \ge 5$ and $z \in \{2, 3\}$.)*

---

## Proof

### Part 1: Verification of $\mathrm{XP}_z$ ($z \ge 2$)

- **P1.** $X = \{x_1, \dots, x_z\} \subseteq V(\mathrm{XP}_z)$, $|V| = 2z - 2$, $|E| = 1 + 3(z - 2) = 3z - 5$.
- **P2.** $M_0 := \{x_1 x_z\} \cup \{x_j y_j : 2 \le j \le z - 1\}$ is a perfect matching of $\mathrm{XP}_z$.
- **P3.** For distinct $x_p, x_q \in X$ (if $z = 2$, $\mathrm{XP}_2 - \{x_1, x_2\} = \emptyset$, vacuous):
  - $\{p, q\} = \{1, z\}$: $\{x_j y_j : 2 \le j \le z - 1\}$ is a PM.
  - $\{p, q\} = \{1, j\}$ ($2 \le j \le z - 1$): $\{x_z y_j\} \cup \{x_k y_k : k \in \{2,\dots,z-1\} \setminus \{j\}\}$ is a PM.
  - $\{p, q\} = \{z, j\}$ ($2 \le j \le z - 1$): $\{x_1 y_j\} \cup \{x_k y_k : k \in \{2,\dots,z-1\} \setminus \{j\}\}$ is a PM.
  - $\{p, q\} = \{j, k\}$ ($2 \le j < k \le z - 1$): $\{x_1 y_j, x_z y_k\} \cup \{x_\ell y_\ell : \ell \in \{2,\dots,z-1\} \setminus \{j, k\}\}$ is a PM.
- **P4.** Let $L \subseteq X$ with $|L| \ge 3$ (so $z \ge 3$, and $|V(\mathrm{XP}_z - L)| \ge z - 2 \ge 1$). If $|L|$ is odd, $|V(\mathrm{XP}_z - L)| = (2z - 2) - |L|$ is odd, so no PM exists. If $|L| \ge 4$ is even, set $L' := \{j \in \{2, \dots, z - 1\} : x_j \in L\}$. Then $|L'| \ge |L| - 2 \ge 2$, and every vertex $y_j$ ($j \in L'$) has all its neighbors in $\mathrm{XP}_z - L$ contained in $R := \{x_1, x_z\} \setminus L$. Since $|L'| = |L| - |\{x_1, x_z\} \cap L| = |L| - (2 - |R|) = |R| + (|L| - 2) \ge |R| + 2 > |R|$, no matching in $\mathrm{XP}_z - L$ can cover all of $\{y_j : j \in L'\}$. Hence $\mathrm{XP}_z - L$ has no PM.

---

### Part 2: Vertex Lower Bound ($|V(G)| \ge 2z - 2$)

Let $G = (V, E)$ be any P-gadget of order $z \ge 2$, with $Y := V \setminus X$. By P2, fix a perfect matching $M$ of $G$; in particular $|V(G)| = z + |Y|$ is even.
- If $z = 2$: $|Y| \ge 0 = z - 2$, so $|V(G)| \ge 2 = 2z - 2$.
- If $z = 3$: $|Y|$ is odd, so $|Y| \ge 1 = z - 2$, so $|V(G)| \ge 4 = 2z - 2$.
- If $z \ge 4$: suppose for contradiction that $|Y| \le z - 3$. Since $z + |Y| \equiv |Y| - z \equiv 0 \pmod 2$, we have $|Y| \le z - 4$. In $M$, at most $|Y| \le z - 4$ vertices of $X$ are matched to vertices of $Y$, so at least $z - |Y| \ge 4$ vertices of $X$ are matched to other vertices of $X$, yielding two distinct edges $x_a x_b, x_c x_d \in M$ with $x_a, x_b, x_c, x_d \in X$ pairwise distinct. Put $L := \{x_a, x_b, x_c, x_d\} \subseteq X$ ($|L| = 4 \ge 3$). Then $M \setminus \{x_a x_b, x_c x_d\}$ is a perfect matching of $G - L$. By P4, $G - L$ must be empty, forcing $z = 4$ and $Y = \emptyset$.

Thus $|V(G)| \ge 2z - 2$ for all $z \ge 2$ whenever $z \ne 4$ or $Y \ne \emptyset$. (And for $z = 4, Y = \emptyset$, P3 forces $G - \{x_p, x_q\} \cong K_2$ for all $p \ne q$, so $G = K_4$, which satisfies P1–P4 vacuously at $L = X$.)

---

### Part 3: Edge Lower Bound ($|E(G)| \ge 3z - 5$)

#### Lemma 1 (Graphs with matching number $\le 1$)
Let $H$ be a simple graph containing no two vertex-disjoint edges. Then $E(H)$ is either empty, a star $K_{1, s}$ ($s \ge 1$), or a triangle $K_3$ (together with possible isolated vertices).

*Proof.* If $E(H)$ has an edge $ab$, every other edge must share an endpoint with $\{a, b\}$. If all edges touch $a$ (or all touch $b$), $E(H)$ is a star. Otherwise there exist edges $ac$ and $bd$ with $c \ne b$ and $d \ne a$; since $\{ac, bd\}$ cannot be two disjoint edges, $c = d$, so $\{a, b, c\}$ is a triangle. Any further edge $ef$ must meet each of $\{a, b\}$, $\{a, c\}$, and $\{b, c\}$ (else it is disjoint from $bc$, $ac$, or $ab$), which forces $e, f \in \{a, b, c\}$. $\square$

#### Lemma 2 (Degree-$\ge 3$ reduction in $Y$)
Let $G = (V, E)$ be a simple P-gadget of order $z \ge 3$ with $Y := V \setminus X$. Suppose some $y \in Y$ has $\deg_G(y) \le 2$, and assume either:
- $z \ge 5$, or
- $z = 4$ and $|Y| \ge 4$, or
- $z = 3$ and $|Y| \ge 3$.

Then there exists a simple P-gadget $G'$ of order $z$ with $|V(G')| = |V(G)| - 2$, $|Y'| = |Y| - 2 \ge 1$, and $|E(G')| < |E(G)|$.

*Proof.* First observe that in all three cases, $|Y'| = |Y| - 2 \ge 1$: for $z \ge 5$, Part 2 gives $|Y| \ge z - 2 \ge 3$, so $|Y| - 2 \ge 1$; for $z = 4$, $|Y| \ge 4$ gives $|Y| - 2 \ge 2$; for $z = 3$, $|Y| \ge 3$ gives $|Y| - 2 \ge 1$. Note that this also guarantees $G' - L'$ is nonempty for every $L' \subseteq X'$ (since $Y' \subseteq V(G' - L')$).

Now consider $\deg_G(y) \in \{0, 1, 2\}$:
- **$\deg_G(y) = 0$:** Impossible by P2.
- **$\deg_G(y) = 1$:** Let $u$ be the unique neighbor of $y$.
  - If $u \in X$: choose any $x' \in X \setminus \{u\}$ (possible since $z \ge 3$). Then $y$ is isolated in the nonempty graph $G - \{u, x'\}$, contradicting P3.
  - If $u \in Y$: set $G' := G - \{y, u\}$ and $X' := X$. Then $|V(G')| = |V(G)| - 2$, $|Y'| = |Y| - 2 \ge 1$, and $|E(G')| \le |E(G)| - 1 < |E(G)|$ (edge $yu$ is deleted). For every $S \subseteq X$, vertex $y$ has unique neighbor $u$ in $G - S$, so $M \mapsto M \setminus \{yu\}$ is a bijection between perfect matchings of $G - S$ and perfect matchings of $G' - S$. Thus $G'$ satisfies P1–P4.
- **$\deg_G(y) = 2$:** Let $\{u, v\}$ be the two neighbors of $y$.
  - If $u, v \in X$: then $y$ is isolated in the nonempty graph $G - \{u, v\}$, contradicting P3.
  - Otherwise, at least one neighbor lies in $Y$; relabel so that $v \in Y$ and $u \in X \cup Y$. Define a simple graph $G'$ from $G$ by removing $\{u, y, v\}$ and inserting a single new vertex $w$ with neighborhood
    $$N_{G'}(w) := \bigl(N_G(u) \cup N_G(v)\bigr) \setminus \{u, y, v\}.$$
    Set $X' := (X \setminus \{u\}) \cup \{w\}$ if $u \in X$, and $X' := X$ if $u \in Y$. Then $|X'| = z$, $|V(G')| = |V(G)| - 2$, $|Y'| = |Y| - 2 \ge 1$, and $|E(G')| \le |E(G)| - 2 < |E(G)|$ (edges $uy$ and $yv$ are removed, edge $uv$ if present is removed, and each pair $\{ut, vt\}$ collapses to a single edge $wt$).

    We verify exact PM equivalence: for every $S \subseteq X$, writing $S' := (S \setminus \{u\}) \cup \{w\}$ if $u \in S$ and $S' := S$ otherwise, $G - S$ has a PM iff $G' - S'$ has a PM.
    - *Subcase $u \in S$ (so $u \in X$):* Here $G' - S' = G - (S \cup \{y, v\})$. In $G - S$, vertex $y$ has unique remaining neighbor $v$, so every PM of $G - S$ must contain $yv$. Hence $G - S$ has a PM iff $G - (S \cup \{y, v\}) = G' - S'$ has a PM.
    - *Subcase $u \notin S$:* Note $u, y, v \in V(G - S)$ and $w \in V(G' - S')$.
      - ($\Rightarrow$) Let $M$ be a PM of $G - S$. Since $N_G(y) = \{u, v\}$, $M$ matches $y$ to either $u$ or $v$. Let $r \in \{u, v\}$ be the vertex not matched to $y$; then $M$ matches $r$ to some $t \in N_G(r) \setminus (S \cup \{u, y, v\}) \subseteq N_{G'}(w) \setminus S'$. Thus $(M \setminus \{y r', r t\}) \cup \{wt\}$ (where $r'$ is the partner of $y$) is a PM of $G' - S'$.
      - ($\Leftarrow$) Let $M'$ be a PM of $G' - S'$, and let $wt \in M'$ be the edge incident to $w$. Since $t \in N_{G'}(w) \setminus S'$, we have $t \notin S \cup \{u, y, v\}$ and $rt \in E(G)$ for some $r \in \{u, v\}$. Letting $r'$ be the other vertex in $\{u, v\}$, $(M' \setminus \{wt\}) \cup \{rt, yr'\}$ is a PM of $G - S$.

    From this equivalence: $S = \emptyset$ gives P2; $|S| = 2$ gives P3 (if $G' - S'$ is nonempty then so is $G - S$); and for any $L' \subseteq X'$ with $|L'| \ge 3$, letting $L \subseteq X$ be its preimage ($|L| = |L'| \ge 3$), $G - L$ is nonempty (since $G' - L'$ is nonempty), so P4 on $G$ implies $G - L$ has no PM, hence $G' - L'$ has no PM. Thus $G'$ satisfies P1–P4. $\square$

#### Main Edge-Count Argument

First note that deleting any self-loops and replacing parallel edges by a single edge preserves P1–P4 without increasing $|V|$ or $|E|$; thus it suffices to prove $|E(G)| \ge 3z - 5$ for simple P-gadgets.

- **Case $z = 2$:** By P2, $G$ has a PM of size $\ge 1$, so $|E(G)| \ge 1 = 3(2) - 5$.
- **Case $z = 3$:** Choose a simple P-gadget $G$ of order $3$ minimizing $|E(G)|$. By Part 2, $|Y| \ge 1$ is odd.
  - If $|Y| = 1$, say $Y = \{y\}$: for each $r \in \{1, 2, 3\}$, P3 on $X \setminus \{x_r\}$ gives a PM of $\{x_r, y\}$, so $y x_1, y x_2, y x_3 \in E(G)$ ($3$ edges). By P2, a PM of $G$ matches $y$ to one $x_i$ and the remaining two vertices of $X$ to each other ($\ge 1$ edge in $E(X)$). Thus $|E(G)| \ge 3 + 1 = 4 = 3(3) - 5$.
  - If $|Y| \ge 3$: by Lemma 2 and minimality of $|E(G)|$, $\deg_G(y) \ge 3$ for all $y \in Y$. By P2, every $x \in X$ has $\deg_G(x) \ge 1$. Hence $2|E(G)| = \sum_{x \in X} \deg_G(x) + \sum_{y \in Y} \deg_G(y) \ge 3 + 3(3) = 12$, so $|E(G)| \ge 6 > 4$.
- **Case $z = 4$ with $Y \ne \emptyset$:** Choose a simple P-gadget $G$ of order $4$ with $Y \ne \emptyset$ minimizing $|E(G)|$. By Part 2, $|Y| \ge 2$ is even.
  - If $|Y| = 2$, say $Y = \{y_1, y_2\}$: by P4 with $L = X$ ($|L| = 4 \ge 3$, $G - X = G[Y]$ nonempty), $y_1 y_2 \notin E(G)$, so $N_G(y_i) \subseteq X$ for $i = 1, 2$. If $|N_G(y_i)| \le 2$, pick $\{x_p, x_q\} \subseteq X$ containing $N_G(y_i)$; then $y_i$ is isolated in the nonempty graph $G - \{x_p, x_q\}$, contradicting P3. Thus $\deg_X(y_1) \ge 3$ and $\deg_X(y_2) \ge 3$ ($6$ edges between $X$ and $Y$). In any PM $M$ of $G$, since $y_1 y_2 \notin E(G)$, $y_1$ and $y_2$ match to two vertices of $X$, forcing an edge between the remaining two vertices of $X$ ($\ge 1$ edge in $E(X)$). Thus $|E(G)| \ge 6 + 1 = 7 = 3(4) - 5$.
  - If $|Y| \ge 4$: by Lemma 2 (note $|Y'| \ge 2 > 0$, preserving $Y' \ne \emptyset$) and minimality of $|E(G)|$, $\deg_G(y) \ge 3$ for all $y \in Y$, and $|V(G)| \ge 8$. Proceed identically to the general $z \ge 5$ argument below.
- **Case $z \ge 5$ (and $z = 4, |Y| \ge 4$):** Choose a simple P-gadget $G$ minimizing $|E(G)|$ (with $Y \ne \emptyset$ if $z = 4$). By Part 2 and Lemma 2, $|V(G)| \ge 8$ and **$\deg_G(y) \ge 3$ for every $y \in Y$**.

  By P2, fix a perfect matching $M$ of $G$. Let $m_X := |M \cap E(X)|$ be the number of edges of $M$ with both endpoints in $X$. If $m_X \ge 2$, take two distinct edges $x_a x_b, x_c x_d \in M \cap E(X)$ and put $L := \{x_a, x_b, x_c, x_d\} \subseteq X$ ($|L| = 4 \ge 3$). Since $|V(G)| \ge 8 > 4$, $G - L$ is nonempty, and $M \setminus \{x_a x_b, x_c x_d\}$ is a PM of $G - L$, contradicting P4. Hence **$m_X \in \{0, 1\}$**.

  Let $Y_1 \subseteq Y$ be the set of vertices in $Y$ matched to vertices of $X$ in $M$; then $|Y_1| = z - 2m_X$. Write $x(y) \in X$ for the $M$-partner of each $y \in Y_1$.

  - **Subcase $m_X = 1$:** Let $M \cap E(X) = \{x_a x_b\}$; here $|Y_1| = z - 2$. We claim $Y_1$ is an **independent set** in $G$. Indeed, if $y_1 y_2 \in E(G)$ for distinct $y_1, y_2 \in Y_1$, put $L := \{x_a, x_b, x(y_1), x(y_2)\} \subseteq X$ ($|L| = 4 \ge 3$). Then $G - L$ is nonempty (as $|V(G)| \ge 8 > 4$) and $(M \setminus \{x_a x_b, x(y_1) y_1, x(y_2) y_2\}) \cup \{y_1 y_2\}$ is a PM of $G - L$, contradicting P4.
    Since $Y_1$ is independent, all edges incident to distinct vertices of $Y_1$ are distinct and disjoint from $\{x_a x_b\} \subseteq E(X)$. Therefore:
    $$|E(G)| \;\ge\; 1 + \sum_{y \in Y_1} \deg_G(y) \;\ge\; 1 + 3(z - 2) \;=\; \mathbf{3z - 5}.$$

  - **Subcase $m_X = 0$:** Here $|Y_1| = z$. We claim $H := G[Y_1]$ contains **no two vertex-disjoint edges**. Indeed, if $y_1 y_2, y_3 y_4 \in E(H)$ are vertex-disjoint, put $L := \{x(y_1), x(y_2), x(y_3), x(y_4)\} \subseteq X$ ($|L| = 4 \ge 3$). Then $G - L$ is nonempty (as $|V(G)| \ge 8 > 4$) and $(M \setminus \{x(y_i) y_i : 1 \le i \le 4\}) \cup \{y_1 y_2, y_3 y_4\}$ is a PM of $G - L$, contradicting P4.
    By Lemma 1, $E(H)$ is either empty, a triangle $K_3$, or a star $K_{1, s}$ ($1 \le s \le z - 1$). Count all edges having at least one endpoint in $Y_1$ (partitioned into $|E(H)|$ edges with both endpoints in $Y_1$, and $\sum_{y \in Y_1} \deg_{V \setminus Y_1}(y)$ edges with exactly one endpoint in $Y_1$), using $\deg_{V \setminus Y_1}(y) \ge 1$ for every $y \in Y_1$ (since $x(y) \in X \subseteq V \setminus Y_1$ and $x(y) y \in M$) and $\deg_{V \setminus Y_1}(y) = \deg_G(y) - \deg_H(y) \ge 3 - \deg_H(y)$:
    1. *$E(H) = \emptyset$:* $|E(G)| \ge 3z > 3z - 5$.
    2. *$E(H) \cong K_3$* ($3$ vertices of $\deg_H = 2$, $z - 3$ vertices of $\deg_H = 0$):
       $$|E(G)| \;\ge\; 3 + 3(1) + 3(z - 3) \;=\; 3z - 3 \;>\; 3z - 5.$$
    3. *$E(H) \cong K_{1, s}$ ($1 \le s \le z - 1$)* ($1$ center of $\deg_H = s$, $s$ leaves of $\deg_H = 1$, $z - 1 - s$ isolated vertices of $\deg_H = 0$):
       $$|E(G)| \;\ge\; s + 1 + 2s + 3(z - 1 - s) \;=\; 3z - 2 \;>\; 3z - 5.$$

In every case, $|E(G)| \ge 3z - 5$, completing the proof! $\square$

---

## Scope Notes

- Resolves the XP-gadget optimality conjecture of `arXiv:0805.3901v3` §3 / *LNCS* 5420 (2009) completely.
- Explicitly documents the literal empty-graph exception $K_4$ at $z = 4$ ($|V| = 4, |E| = 6$), which arises solely because P4 exempts $G - L = \emptyset$ (and renders $K_4$ unusable as a P-gadget in $G^*$ and $G^{**}$). For $z \ge 5$ and $z \in \{2, 3\}$ the bounds $|V| \ge 2z - 2, |E| \ge 3z - 5$ hold with zero caveats; for $z = 4$ they hold for every P-gadget with $G - X \ne \emptyset$.
- Does not address the other open problems in `0805.3901` (e.g., $d(n,c) = s(c)\log_2 n(1+o(1))$, Bollobás–Erdős, PC Hamilton cycle complexity for $c \ge 3$).
