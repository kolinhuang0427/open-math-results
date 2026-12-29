# Disproof of $\mathrm{pw}(T_D) \le \mathrm{lrw}(G)$ for Distance-Hereditary Graphs (`arXiv:1508.04718v2`)

## Theorem (Negative Answer to Question 1)

There exists a connected distance-hereditary graph $G$ on **$25$ vertices** whose unique canonical split decomposition $D$ has $22$ bags and satisfies
$$\mathrm{pw}(T_D) = 3 > 2 = \mathrm{lrw}(G).$$
Hence Question 1 of Kanté and Kwon (`arXiv:1508.04718v2`, `journalobs-arxiv.tex` lines 1066–1069; *European Journal of Combinatorics* **74**:110–139, 2018) has a **negative** answer: $\mathrm{pw}(T_D) \le \mathrm{lrw}(G)$ does **not** hold in general.

---

## 1. Construction of $D$ and $G$

We specify a split decomposition $D$ consisting of $22$ vertex-disjoint bags (each a complete graph $K_m$ or star $S_m = K_{1, m-1}$ with $m \ge 3$), connected by $21$ marked edges forming a tree $T_D$, with exactly $25$ unmarked vertices constituting $V(G)$:

- **Unmarked vertex set $V(G)$ ($25$ vertices):**
  $$V(G) = \{c_0\} \cup \bigcup_{i=1}^{3} \{x_{1,i}, x_{2,i}, q_{1,i}, b_{1,i}, b_{2,i}, q_{2,i}, x_{3,i}, x_{4,i}\}.$$

- **Bags of $D$ ($22$ bags):**
  1. Central star bag $B_v$ of type $S$ (size $4$): center $c_0$ (unmarked), leaves $m_{B_v, 1}, m_{B_v, 2}, m_{B_v, 3}$ (marked).
  2. For each branch $i \in \{1, 2, 3\}$, seven bags of size $3$:
     - $B'_i$ (type $S$): center $m_{B'_i, v_1}$ (marked), leaves $m_{B'_i, B_v}$ and $m_{B'_i, v_2}$ (marked).
     - $v_{1, i}$ (type $K$): vertices $m_{v_{1, i}, B'}$, $m_{v_{1, i}, z_1}$, $m_{v_{1, i}, z_2}$ (all marked).
     - $v_{2, i}$ (type $K$): vertex $m_{v_{2, i}, B'}$ (marked) and $b_{1, i}, b_{2, i}$ (unmarked).
     - $z_{1, i}$ (type $S$): center $q_{1, i}$ (unmarked), leaves $m_{z_{1, i}, v_1}$ and $m_{z_{1, i}, w_1}$ (marked).
     - $w_{1, i}$ (type $K$): vertex $m_{w_{1, i}, z_1}$ (marked) and $x_{1, i}, x_{2, i}$ (unmarked).
     - $z_{2, i}$ (type $S$): center $q_{2, i}$ (unmarked), leaves $m_{z_{2, i}, v_1}$ and $m_{z_{2, i}, w_2}$ (marked).
     - $w_{2, i}$ (type $K$): vertex $m_{w_{2, i}, z_2}$ (marked) and $x_{3, i}, x_{4, i}$ (unmarked).

- **Marked edges of $D$ ($21$ edges):** For each $i \in \{1, 2, 3\}$, the $7$ marked edges are:
  1. $m_{B_v, i} \text{---} m_{B'_i, B_v}$ (type $S_p S_p$);
  2. $m_{B'_i, v_1} \text{---} m_{v_{1, i}, B'}$ (type $S_c K$);
  3. $m_{B'_i, v_2} \text{---} m_{v_{2, i}, B'}$ (type $S_p K$);
  4. $m_{v_{1, i}, z_1} \text{---} m_{z_{1, i}, v_1}$ (type $K S_p$);
  5. $m_{v_{1, i}, z_2} \text{---} m_{z_{2, i}, v_1}$ (type $K S_p$);
  6. $m_{z_{1, i}, w_1} \text{---} m_{w_{1, i}, z_1}$ (type $S_p K$);
  7. $m_{z_{2, i}, w_2} \text{---} m_{w_{2, i}, z_2}$ (type $S_p K$).

- **Resulting graph $G$ (obtained from $D$ by alternating-path linkedness, i.e., recomposing all $21$ marked edges):**
  The edge set of $G$ ($42$ edges total) consists of, for each $i \in \{1, 2, 3\}$, the $14$ edges:
  - $c_0 q_{1, i}, \; c_0 q_{2, i}$ (linking $c_0$ across $B_v - B'_i - v_{1, i} - z_{t, i}$ to $q_{t, i}$ for $t \in \{1, 2\}$; note $m_{B'_i, B_v}$ and $m_{B'_i, v_2}$ are non-adjacent leaves in $B'_i$, so $c_0$ is non-adjacent to $b_{1, i}, b_{2, i}$);
  - $q_{1, i} q_{2, i}$ (linked through $z_{1, i} - v_{1, i} - z_{2, i}$);
  - $q_{1, i} b_{1, i}, \; q_{1, i} b_{2, i}, \; q_{2, i} b_{1, i}, \; q_{2, i} b_{2, i}$ (linked through $z_{t, i} - v_{1, i} - B'_i - v_{2, i}$);
  - $b_{1, i} b_{2, i}$ (inside $v_{2, i}$);
  - $q_{1, i} x_{1, i}, \; q_{1, i} x_{2, i}, \; x_{1, i} x_{2, i}$ (a triangle via $z_{1, i} - w_{1, i}$);
  - $q_{2, i} x_{3, i}, \; q_{2, i} x_{4, i}, \; x_{3, i} x_{4, i}$ (a triangle via $z_{2, i} - w_{2, i}$).

  No edge connects distinct branches $i \ne j$ (since $B_v$ is a star centered at $c_0$, leaves $m_{B_v, i}$ and $m_{B_v, j}$ are non-adjacent). Thus $|E(G)| = 3 \times 14 = 42$.

  Check that $G$ is connected: every vertex in branch $i$ reaches $q_{1, i}$ in at most $2$ steps ($x_{1,i}, x_{2,i}, b_{1,i}, b_{2,i}, q_{2,i}$ are adjacent to $q_{1,i}$; $x_{3,i}, x_{4,i}$ are adjacent to $q_{2,i}$), and each $q_{1, i}$ is adjacent to $c_0$.

  Check that $D$ is indeed a **split decomposition** of $G$: by definition of recomposition (equivalently, linkedness of unmarked vertices in a split decomposition whose marked edges form a tree, `journalobs-arxiv.tex` lines 574–585), each bag has size $\ge 3$, every marked vertex is incident to exactly one marked edge, and the alternating-path relation defines $E(G)$ exactly. (In `verify.py`, we also directly check every one of the $21$ marked edges induces a valid split $(A, B)$ of $G$ with $|A|, |B| \ge 2$ and $\mathrm{rank}_{\mathbb{F}_2}(A_G[A, B]) = 1$.)

---

## 2. Canonicality and Distance-Hereditary Property

- Every bag of $D$ has size at least $3$ ($|V(B_v)| = 4$, and all other $21$ bags have size $3$), and every bag is of type $K$ or $S$.
- Every marked edge of $D$ has type $S_p S_p$, $S_c K$, $S_p K$, or $K S_p$. In particular, **$D$ has no marked edge of type $KK$ and no marked edge of type $S_p S_c$**.
- By Bouchet's theorem (`thm:can-forbid`, `journalobs-arxiv.tex` line 555) and the uniqueness theorem of Cunningham–Edmonds and Dahlhaus (`thm:CED`, line 542), **$D$ is the unique canonical split decomposition of $G$**.
- By Bouchet's characterization (`thm:Bouchet88`(1), `journalobs-arxiv.tex` line 561), since every bag of $D$ is of type $K$ or $S$, **$G$ is a connected distance-hereditary graph**.

*(Remark on the design mechanism: the canonical limb $\tilde{\mathcal{L}}_D[B_v, y]$ of each branch $C_i$ deletes the leaf $m_{B'_i, B_v}$ from the star $B'_i$ (`journalobs-arxiv.tex` line 661), removes the resulting size-$2$ bag, adds a $KK$ marked edge between $v_{1,i}$ and $v_{2,i}$, and recomposes them into a single $K_4$ bag (`journalobs-arxiv.tex` line 686). Its decomposition tree is the $5$-vertex path $w_{1,i} - z_{1,i} - (v_{1,i}v_{2,i}) - z_{2,i} - w_{2,i}$, so $f_D(B_v, C_i) = 1$ even though $\mathrm{pw}(T_{C_i}) = 2$. Attaching three copies to $B_v$ raises $\mathrm{pw}(T_D)$ to $3$ while keeping $\mathrm{lrw}(G) = 2$!)*

---

## 3. Proof that $\mathrm{pw}(T_D) = 3$

The decomposition tree $T_D$ consists of the central vertex $B_v$ adjacent to $B'_1, B'_2, B'_3$, where each branch $C_i$ ($i \in \{1, 2, 3\}$) is the $7$-vertex subdivided star $S_{2, 2, 2}$ centered at $v_{1, i}$ with three length-$2$ arms:
$$v_{1, i} - z_{1, i} - w_{1, i}, \qquad v_{1, i} - z_{2, i} - w_{2, i}, \qquad v_{1, i} - B'_i - v_{2, i}.$$

### Lemma 1 ($\mathrm{pw}(S_{2, 2, 2}) \ge 2$)

Suppose for contradiction that $S_{2, 2, 2}$ (center $v$, arms $A_t = \{z_t, w_t\}$ with edges $vz_t, z_t w_t$ for $t \in \{1, 2, 3\}$) has a path decomposition $(X_1, \dots, X_m)$ of width at most $1$, so $|X_j| \le 2$ for all $j$. Let $I(v) = [p, q]$ be the nonempty interval of bag indices containing $v$, and for each $t \in \{1, 2, 3\}$, let $I_t = [l_t, r_t]$ be the interval of bag indices intersecting $A_t$. Because $v z_t$ is an edge, $I_t \cap [p, q] \ne \emptyset$.

We cannot have $I_t \subseteq [p, q]$: otherwise $v \in X_j$ for all $j \in I_t$, leaving at most $|X_j \setminus \{v\}| \le 1$ vertex of $A_t$ in every bag, so no bag could cover the edge $z_t w_t$. Thus for each $t \in \{1, 2, 3\}$, either $l_t < p$ or $r_t > q$. By the pigeonhole principle, at least two arms fall on the same side; without loss of generality (reversing the path if needed), $l_1 < p$ and $l_2 < p$. Since $I_1, I_2$ are intervals meeting $[p, q]$, we have $p \in I_1 \cap I_2$. Hence $X_p$ contains $v$, a vertex of $A_1$, and a vertex of $A_2$, giving $|X_p| \ge 3$, a contradiction. $\square$

### Lemma 2 ($\mathrm{pw}(T_D) \ge 3$)

Suppose for contradiction that $T_D$ has a path decomposition $(X_1, \dots, X_m)$ of width at most $2$, so $|X_j| \le 3$ for all $j$. Let $I(B_v) = [p, q]$ be the interval of bag indices containing $B_v$, and for each $i \in \{1, 2, 3\}$, let $I_i = [l_i, r_i]$ be the interval of bag indices intersecting $V(C_i)$. Because $B_v$ has a neighbor in $C_i$, we have $I_i \cap [p, q] \ne \emptyset$.

Notice that for any $i \in \{1, 2, 3\}$, we cannot have every bag $X_j$ ($j \in I_i$) containing at least one vertex outside $V(C_i)$: otherwise restricting to $(X_j \cap V(C_i))_{j \in I_i}$ would yield a path decomposition of $C_i \cong S_{2, 2, 2}$ with all bags of size at most $2$ (width $\le 1$), contradicting Lemma 1.

In particular, $I_i \not\subseteq [p, q]$ for every $i \in \{1, 2, 3\}$ (since $B_v \in X_j$ for all $j \in [p, q]$). Thus for each $i$, either $l_i < p$ or $r_i > q$. Moreover, at most two components satisfy $l_i < p$ (otherwise $p \in I_1 \cap I_2 \cap I_3$ and $X_p$ contains $B_v$ plus one vertex from each of $C_1, C_2, C_3$, so $|X_p| \ge 4$), and symmetrically at most two components satisfy $r_i > q$.

Relabeling $C_1, C_2, C_3$ and reversing the path decomposition if necessary, we may assume that $C_1, C_2$ satisfy $l_1 < p$ and $l_2 < p$, while $C_3$ satisfies $r_3 > q$ and $l_3 \ge p$. Consider the two cases:
- **Subcase 1:** Neither $C_1$ nor $C_2$ satisfies $r_i > q$ (so $r_1 \le q$ and $r_2 \le q$). Relabel so $l_1 \le l_2 < p$. Then every bag $X_j$ with $j \in I_2 = [l_2, r_2]$ contains a vertex outside $C_2$: if $j < p$, then $l_1 \le l_2 \le j < p \in I_1$, so $X_j$ meets $C_1$; if $j \ge p$, then $j \le r_2 \le q$, so $B_v \in X_j$. Contradiction with Lemma 1!
- **Subcase 2:** At least one of $C_1, C_2$ satisfies $r_i > q$. They cannot both satisfy $r_i > q$, because then $q \in I_1 \cap I_2 \cap I_3$ and $X_q$ would contain $B_v$ plus one vertex from each of $C_1, C_2, C_3$, giving $|X_q| \ge 4$. Relabeling $C_1, C_2$ if needed, we have $l_1 < p, \; r_1 \le q$, and $l_2 < p \le q < r_2$, and $p \le l_3, \; r_3 > q$.
  - If $l_2 \le l_1$, then every bag in $I_1 = [l_1, r_1]$ meets $C_2$ (for $j < p$) or contains $B_v$ (for $j \in [p, q]$), contradicting Lemma 1 for $C_1$. Hence $l_1 < l_2 < p$.
  - If $r_2 \ge r_3$, then every bag in $I_3 = [l_3, r_3]$ contains $B_v$ (for $j \in [p, q]$) or meets $C_2$ (for $j > q$), contradicting Lemma 1 for $C_3$. Hence $q < r_2 < r_3$.
  - Now every bag $X_j$ with $j \in I_2 = [l_2, r_2]$ contains a vertex outside $C_2$: for $j \in [l_2, p - 1]$ it meets $C_1$ (since $l_1 < l_2 \le j < p \in I_1$); for $j \in [p, q]$ it contains $B_v$; and for $j \in [q + 1, r_2]$ it meets $C_3$ (since $q \in I_3$ and $j \le r_2 < r_3$). Contradiction with Lemma 1 for $C_2$!

Therefore $\mathrm{pw}(T_D) \ge 3$. (In fact, $\mathrm{pw}(T_D) = 3$: each $C_i \cong S_{2, 2, 2}$ has a width-$2$ path decomposition, and adding $B_v$ to every bag of $C_1, C_2, C_3$ placed sequentially gives a width-$3$ path decomposition of $T_D$, verified explicitly in `verify.py`.) $\square$

---

## 4. Proof that $\mathrm{lrw}(G) = 2$

### Upper bound ($\mathrm{lrw}(G) \le 2$)

For each $i \in \{1, 2, 3\}$, order the $8$ vertices of branch $i$ as
$$\beta_i := (x_{1,i}, \; x_{2,i}, \; q_{1,i}, \; b_{1,i}, \; b_{2,i}, \; q_{2,i}, \; x_{3,i}, \; x_{4,i}),$$
and take the $25$-vertex linear ordering
$$\pi := (\beta_1, \; c_0, \; \beta_2, \; \beta_3).$$

Let $M_t$ be the binary adjacency matrix between the prefix $L_t = \{\pi_1, \dots, \pi_t\}$ and the suffix $R_t = V(G) \setminus L_t$ for each $t \in \{1, \dots, 24\}$. We list a spanning set of at most $2$ nonzero row vectors (represented by their support sets in $R_t$) for every cut $t$:

- **Cuts inside $\beta_1$ ($t = 1, \dots, 8$):**
  1. After $x_{1,1}$: only $x_{1,1}$ has right neighbors $\{x_{2,1}, q_{1,1}\}$ (rank $1$).
  2. After $x_{2,1}$: $x_{1,1}, x_{2,1}$ both have right neighbors $\{q_{1,1}\}$ (rank $1$).
  3. After $q_{1,1}$: only $q_{1,1}$ has right neighbors $\{b_{1,1}, b_{2,1}, q_{2,1}, c_0\}$ (rank $1$).
  4. After $b_{1,1}$: nonzero rows are $r(q_{1,1}) = \{b_{2,1}, q_{2,1}, c_0\}$ and $r(b_{1,1}) = \{b_{2,1}, q_{2,1}\}$ (rank $2$).
  5. After $b_{2,1}$: nonzero rows are $r(q_{1,1}) = \{q_{2,1}, c_0\}$ and $r(b_{1,1}) = r(b_{2,1}) = \{q_{2,1}\}$ (rank $2$).
  6. After $q_{2,1}$: nonzero rows are $r(q_{1,1}) = \{c_0\}$ and $r(q_{2,1}) = \{x_{3,1}, x_{4,1}, c_0\}$ (rank $2$).
  7. After $x_{3,1}$: nonzero rows are $r(q_{1,1}) = \{c_0\}$, $r(q_{2,1}) = \{x_{4,1}, c_0\}$, and $r(x_{3,1}) = \{x_{4,1}\} = r(q_{1,1}) \oplus r(q_{2,1})$ over $\mathbb{F}_2$ (rank $2$).
  8. After $x_{4,1}$: $q_{1,1}, q_{2,1}$ both have right neighbors $\{c_0\}$ (rank $1$).

- **Cut after $c_0$ ($t = 9$):**
  9. Only $c_0$ has right neighbors $\{q_{1,2}, q_{2,2}, q_{1,3}, q_{2,3}\}$ (rank $1$).

- **Cuts inside $\beta_2$ ($t = 10, \dots, 17$) and $\beta_3$ ($t = 18, \dots, 24$):**
  For $i \in \{2, 3\}$, write $Q_{>i}$ for $\{q_{1,3}, q_{2,3}\}$ if $i = 2$ and $\emptyset$ if $i = 3$. No vertex in $\beta_1$ or $\beta_{i-1}$ has neighbors in $R_t$, so the only cross-edges from outside $\beta_i$ come from $c_0$:
  - After $x_{1,i}$: $r(c_0) = \{q_{1,i}, q_{2,i}\} \cup Q_{>i}$ and $r(x_{1,i}) = \{x_{2,i}, q_{1,i}\}$ (rank $\le 2$).
  - After $x_{2,i}$: $r(c_0) = \{q_{1,i}, q_{2,i}\} \cup Q_{>i}$ and $r(x_{1,i}) = r(x_{2,i}) = \{q_{1,i}\}$ (rank $\le 2$).
  - After $q_{1,i}$: $r(c_0) = \{q_{2,i}\} \cup Q_{>i}$ and $r(q_{1,i}) = \{b_{1,i}, b_{2,i}, q_{2,i}\}$ (rank $\le 2$).
  - After $b_{1,i}$: $r(c_0) = \{q_{2,i}\} \cup Q_{>i}$ and $r(q_{1,i}) = r(b_{1,i}) = \{b_{2,i}, q_{2,i}\}$ (rank $\le 2$).
  - After $b_{2,i}$: $r(c_0) = \{q_{2,i}\} \cup Q_{>i}$ and $r(q_{1,i}) = r(b_{1,i}) = r(b_{2,i}) = \{q_{2,i}\}$ (rank $\le 2$).
  - After $q_{2,i}$: $r(c_0) = Q_{>i}$ and $r(q_{2,i}) = \{x_{3,i}, x_{4,i}\}$ (rank $\le 2$).
  - After $x_{3,i}$: $r(c_0) = Q_{>i}$ and $r(q_{2,i}) = r(x_{3,i}) = \{x_{4,i}\}$ (rank $\le 2$).
  - After $x_{4,2}$ ($t = 17$): only $r(c_0) = \{q_{1,3}, q_{2,3}\}$ (rank $1$).

Thus every prefix cut-rank of $\pi$ over $\mathbb{F}_2$ is at most $2$, so $\mathrm{lrw}(G) \le 2$.

### Lower bound ($\mathrm{lrw}(G) \ge 2$)

The $7$ vertices $\{c_0, q_{1,1}, x_{1,1}, q_{1,2}, x_{1,2}, q_{1,3}, x_{1,3}\}$ induce a copy of $S_{2, 2, 2}$ in $G$ (edges: $c_0 q_{1,i}$ and $q_{1,i} x_{1,i}$ for $i \in \{1, 2, 3\}$, and no other edges). Because linear rank-width does not increase on taking induced subgraphs, it suffices to show $\mathrm{lrw}(S_{2, 2, 2}) \ge 2$.

Consider any linear ordering $\sigma$ of these $7$ vertices. By the pigeonhole principle, at least two of $\{q_{1,1}, q_{1,2}, q_{1,3}\}$ lie on the same side of $c_0$. Reversing $\sigma$ and relabeling branches if needed, assume $q_{1,1} <_\sigma q_{1,2} <_\sigma c_0$.
- If $q_{1,2} <_\sigma x_{1,2}$, then at the cut immediately after $q_{1,2}$, the submatrix with rows $(q_{1,1}, q_{1,2})$ and columns $(c_0, x_{1,2})$ is $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$, which has rank $2$ over $\mathbb{F}_2$.
- If $x_{1,2} <_\sigma q_{1,2}$, then at the cut immediately before $q_{1,2}$, the submatrix with rows $(q_{1,1}, x_{1,2})$ and columns $(c_0, q_{1,2})$ is $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$, which has rank $2$ over $\mathbb{F}_2$.

Hence $\mathrm{lrw}(G) \ge 2$, so $\mathrm{lrw}(G) = 2 < 3 = \mathrm{pw}(T_D)$. $\square$
