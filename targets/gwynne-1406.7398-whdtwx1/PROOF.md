# Disproof of Gwynne–Kullmann Conjecture `conj:whdtwX1` ($\whardness(X_1(F)) \le \twidthin(F) + 1$)

**Theorem.** For every integer $k \ge 4$, there exists an unsatisfiable XOR-clause-set $F_{k, k} \in \Cls$ with $c(F_{k, k}) = k$ clauses, $n(F_{k, k}) = k^2$ variables, and exact incidence treewidth $\twidthin(F_{k, k}) = 2$, such that under a single global linear order $\le$ on $\Va$ the standard CNF translation $X_1^{\le}(F_{k, k})$ (`arXiv:1406.7398v2`, `def:1softxor` `L2881–2892` and `L2932`) is unsatisfiable and satisfies
$$\wid(X_1^{\le}(F_{k, k})) \ge \frac{k}{4}.$$
Moreover, for every integer $k \ge 28$,
$$\whardness(X_1^{\le}(F_{k, k})) \ge \frac{k}{8}.$$
In particular, at $k = 32$ we have $\whardness(X_1^{\le}(F_{32, 32})) \ge 4 > 3 = \twidthin(F_{32, 32}) + 1$, and $\whardness(X_1^{\le}(F_{k, k})) - (\twidthin(F_{k, k}) + 1) \to +\infty$ as $k \to \infty$. This refutes `Conjecture conj:whdtwX1` of `arXiv:1406.7398v2` (`L3305–3307`) unconditionally (and shows that the linear upper bound $\whardness(X_1^{\le}(F)) \le c(F) + 2$ of `gwynne-1309.3060-whardc` Theorem 1 is tight up to a constant factor of $8$).

The proof is completely self-contained.

---

## 1. Construction of $F_{k, k}$ and Exact Incidence Treewidth

Fix an integer $k \ge 4$. Introduce $k^2$ distinct boolean variables $x_{i, j}$ indexed by $(i, j) \in V := \{1, \dots, k\} \times \{1, \dots, k\}$, identified with $\{1, \dots, k^2\}$ via $x_{i, j} \mapsto (j - 1)k + i$. Thus the standard global linear order $\le$ orders the variables **column by column**:
$$x_{i, j} < x_{i', j'} \iff (j < j') \;\text{ or }\; (j = j' \text{ and } i < i').$$

Define $k$ XOR-clauses $C_1, \dots, C_k$ (each representing $\bigoplus_{x \in C_i} x = 0$ over $\mathbb{Z}_2$) by placing each variable $x_{i, j}$ in $C_i$ and in $C_{(i \bmod k) + 1}$, with all literals positive except that $x_{k, 1}$ appears negated as $\ol{x_{k, 1}}$ in $C_k$. Explicitly, writing $a_{i, j}, b_{i, j}$ for the two literals of $C_i$ in column $j$ in increasing $\le$-order:
- for $i = 1$: $a_{1, j} := x_{1, j}$ and $b_{1, j} := x_{k, j}$ (since $1 < k$);
- for $2 \le i \le k - 1$: $a_{i, j} := x_{i-1, j}$ and $b_{i, j} := x_{i, j}$ (since $i - 1 < i$);
- for $i = k$: $a_{k, j} := x_{k-1, j}$ and $b_{k, j} := x_{k, j}$ for $j \ge 2$, while $a_{k, 1} := x_{k-1, 1}$ and $b_{k, 1} := \ol{x_{k, 1}}$ (since $k - 1 < k$).

Thus, ordered by $\le$, each clause is
$$C_i = (a_{i, 1}, b_{i, 1}, a_{i, 2}, b_{i, 2}, \dots, a_{i, k}, b_{i, k}), \qquad |C_i| = 2k \ge 8.$$
Set $F_{k, k} := \{C_1, \dots, C_k\}$. Every $C_i$ is clash-free, and the clauses are pairwise distinct (for $k \ge 4$, $x_{i, 1} \in \var(C_i) \cap \var(C_{(i \bmod k)+1})$ only, and $C_i \neq C_{(i \bmod k)+1}$ because $x_{(i-2 \bmod k)+1, 1} \in \var(C_i) \setminus \var(C_{(i \bmod k)+1})$ since $k \ge 4 > 2$). Thus $c(F_{k, k}) = k$ and $n(F_{k, k}) = k^2$.

**Lemma 1 ($\twidthin(F_{k, k}) = 2$).** For every $k \ge 4$, the bipartite incidence graph $B(F_{k, k}) = (\var(F_{k, k}) \sqcup F_{k, k}, E_B)$ has treewidth exactly $2$.

*Proof.* For the lower bound, the four vertices $\{C_1, C_2, x_{1, 1}, x_{1, 2}\}$ induce the $4$-cycle $C_4$ ($K_{2, 2}$), which has treewidth $2$; hence $\twidthin(F_{k, k}) \ge 2$.

For the upper bound, construct a tree decomposition $(T, \{B_t\})$ as follows:
- Create $k - 2$ path bags $P_i := \{C_1, C_i, C_{i+1}\}$ for $i = 2, 3, \dots, k - 1$, joined in the path $P_2 - P_3 - \dots - P_{k-1}$.
- For each $(i, j) \in V$, create a leaf bag $L_{i, j} := \{C_i, C_{(i \bmod k)+1}, x_{i, j}\}$, attached to:
  - $P_2 = \{C_1, C_2, C_3\}$ if $i = 1$ (which contains $\{C_1, C_2\}$);
  - $P_i = \{C_1, C_i, C_{i+1}\}$ if $2 \le i \le k - 1$ (which contains $\{C_i, C_{i+1}\}$);
  - $P_{k-1} = \{C_1, C_{k-1}, C_k\}$ if $i = k$ (which contains $\{C_k, C_1\}$).

Every bag has cardinality $3$ (width $2$). Every edge of $B(F_{k, k})$ is $\{x_{i, j}, C_i\}$ or $\{x_{i, j}, C_{(i \bmod k)+1}\}$, both contained in $L_{i, j}$. For running intersection:
- each variable $x_{i, j}$ appears only in the single bag $L_{i, j}$;
- $C_1$ appears in the full path $P_2, \dots, P_{k-1}$ together with leaves $L_{1, j}$ (attached to $P_2$) and $L_{k, j}$ (attached to $P_{k-1}$);
- $C_2$ appears in $P_2$ together with leaves $L_{1, j}, L_{2, j}$ (attached to $P_2$);
- for each $3 \le i \le k - 1$, $C_i$ appears in the adjacent bags $P_{i-1}, P_i$ together with leaves $L_{i-1, j}$ (attached to $P_{i-1}$) and $L_{i, j}$ (attached to $P_i$);
- $C_k$ appears in $P_{k-1}$ together with leaves $L_{k-1, j}, L_{k, j}$ (attached to $P_{k-1}$).

In every case the bags containing a given vertex induce a nonempty connected subtree of $T$. Hence $\twidthin(F_{k, k}) = 2$. $\square$

---

## 2. Decomposition of $X_1^{\le}(F_{k, k})$ over the $k \times k$ Cylinder Grid

Apply `def:1softxor` (`1406.7398v2` `L2881–2892`) with the single global order $\le$ to each $C_i$ ($1 \le i \le k$), introducing pairwise disjoint fresh auxiliary variable sets $\{y_{i, 2}, y_{i, 3}, \dots, y_{i, 2k-1}\}$ ($2k - 2$ variables per clause). Rename them as:
- $h_{i, j} := y_{i, 2j}$ for $1 \le j \le k - 1$ (horizontal edge variables), and
- $z_{i, j} := y_{i, 2j - 1}$ for $2 \le j \le k$ (local vertex variables).

Define the simple $k \times k$ cylinder grid graph $G_k = (V, E)$ on $V = \{1, \dots, k\} \times \{1, \dots, k\}$ with edge set $E = E_{\mathrm{vert}} \sqcup E_{\mathrm{horiz}}$, where:
- $E_{\mathrm{vert}} := \{x_{i, j} = \{(i, j), ((i \bmod k) + 1, j)\} : 1 \le i \le k,\; 1 \le j \le k\}$ (each column $j$ is a $k$-cycle, $k \ge 4$, so no loops or parallel edges);
- $E_{\mathrm{horiz}} := \{h_{i, j} = \{(i, j), (i, j + 1)\} : 1 \le i \le k,\; 1 \le j \le k - 1\}$ (each row $i$ is a path of length $k - 1$).

Notice $G_k$ is simple, connected, and has maximum degree $4$ (degree $4$ for $2 \le j \le k - 1$, degree $3$ for $j \in \{1, k\}$). Assign vertex charges $c_{(k, 1)} := 1$ and $c_v := 0$ for all $v \in V \setminus \{(k, 1)\}$.

For each vertex $v = (i, j) \in V$, let $Z_v := \emptyset$ if $j = 1$ and $Z_v := \{z_{i, j}\}$ if $2 \le j \le k$, and let $\mathcal{A}_v$ be the set of CNF clauses in $X_1^{\le}(C_i)$ belonging to column $j$:
- if $j = 1$: $\mathcal{A}_{(i, 1)} := X_0(\{a_{i, 1}, b_{i, 1}, h_{i, 1}\})$ ($4$ clauses, enforcing $a_{i, 1} \oplus b_{i, 1} \oplus h_{i, 1} = 0$);
- if $2 \le j \le k - 1$: $\mathcal{A}_{(i, j)} := X_0(\{h_{i, j-1}, a_{i, j}, z_{i, j}\}) \cup X_0(\{z_{i, j}, b_{i, j}, h_{i, j}\})$ ($8$ clauses);
- if $j = k$: $\mathcal{A}_{(i, k)} := X_0(\{h_{i, k-1}, a_{i, k}, z_{i, k}\}) \cup X_0(\{z_{i, k}, b_{i, k}\})$ ($6$ clauses).

Then $H := X_1^{\le}(F_{k, k}) = \bigsqcup_{v \in V} \mathcal{A}_v$ is a $3$-CNF (with $k(4 + 8(k-2) + 6) = k(8k - 6)$ clauses and $k^2 + k(2k - 2) = 3k^2 - 2k$ variables), the sets $Z_v$ ($v \in V$) and $\{e\}$ ($e \in E$) are pairwise disjoint, and for every $v = (i, j) \in V$ we have:
> **($\star$)** Given any assignment $\alpha$ to the edges $E$ of $G_k$, there is a unique assignment to $Z_v$ such that (a) if $j = 1$, $\mathcal{A}_v$ is satisfied iff $\bigoplus_{e \ni v} \alpha(e) = c_v$; (b) if $2 \le j \le k$, setting $z_{i, j} := \alpha(h_{i, j-1}) \oplus \alpha(a_{i, j})$ satisfies the first sub-XOR of $\mathcal{A}_v$, and the second holds iff $\bigoplus_{e \ni v} \alpha(e) = c_v$.

(Check the unique odd charge: for $v = (k, 1)$, $b_{k, 1} = \ol{x_{k, 1}}$ has value $1 \oplus \alpha(x_{k, 1})$, so $\alpha(x_{k-1, 1}) \oplus (1 \oplus \alpha(x_{k, 1})) \oplus \alpha(h_{k, 1}) = 0 \iff \alpha(x_{k-1, 1}) \oplus \alpha(x_{k, 1}) \oplus \alpha(h_{k, 1}) = 1 = c_{(k, 1)}$; all other literals of $E$ are positive, giving $c_v = 0$.)

---

## 3. Isoperimetry and Width Lower Bound

**Lemma 2 (Cylinder-grid edge expansion).** For every $k \ge 4$ and every subset $U \subseteq V$ with $k^2 / 4 < |U| \le k^2 / 2$, the edge boundary $\partial U := \{e \in E : |e \cap U| = 1\}$ satisfies $|\partial U| \ge k$.

*Proof.* Call a row $i \in \{1, \dots, k\}$ *mixed* if $\{(i, j) : j \in [k]\}$ intersects both $U$ and $V \setminus U$, and *pure* otherwise; define *mixed* and *pure* columns analogously. Let $R_{\mathrm{mix}}$ and $C_{\mathrm{mix}}$ be the numbers of mixed rows and mixed columns, respectively.

- Every mixed row forms a connected path of horizontal edges in $G_k$, so it contains at least $1$ edge of $\partial U$.
- Every mixed column forms a $k$-cycle of vertical edges in $G_k$, so it contains at least $2$ edges of $\partial U$.
- Because horizontal and vertical edges are disjoint (and distinct rows/columns have disjoint edge sets),
  $$|\partial U| \ge R_{\mathrm{mix}} + 2 C_{\mathrm{mix}}.$$

Suppose for contradiction that $|\partial U| < k$, so $R_{\mathrm{mix}} + 2 C_{\mathrm{mix}} < k$. Then $R_{\mathrm{mix}} < k$ and $C_{\mathrm{mix}} < k / 2 < k$, so both the set $R_{\mathrm{pure}}$ of pure rows and the set $C_{\mathrm{pure}}$ of pure columns are nonempty. Every pure row $i \in R_{\mathrm{pure}}$ meets every pure column $j \in C_{\mathrm{pure}}$ at the single vertex $(i, j)$; hence all pure rows and all pure columns lie on the same side of the partition $(U, V \setminus U)$:
- If all pure rows and columns lie in $V \setminus U$, then every vertex of $U$ must lie in a mixed row and a mixed column, so by AM-GM,
  $$|U| \le R_{\mathrm{mix}} \cdot C_{\mathrm{mix}} = \frac{1}{2} R_{\mathrm{mix}} (2 C_{\mathrm{mix}}) \le \frac{(R_{\mathrm{mix}} + 2 C_{\mathrm{mix}})^2}{8} < \frac{k^2}{8} < \frac{k^2}{4},$$
  contradicting $|U| > k^2 / 4$.
- If all pure rows and columns lie in $U$, then every vertex of $V \setminus U$ must lie in a mixed row and a mixed column, so symmetrically $|V \setminus U| \le R_{\mathrm{mix}} \cdot C_{\mathrm{mix}} < k^2 / 8$, giving $|U| > \frac{7}{8} k^2 > k^2 / 2$, contradicting $|U| \le k^2 / 2$.

Therefore $|\partial U| \ge k$. $\square$

**Proof of the Theorem.** For each subset $U \subseteq V$, put $\mathcal{A}_U := \bigcup_{v \in U} \mathcal{A}_v$, and for any clause $D$ over $\var(H)$ define the Ben-Sasson–Wigderson measure
$$\mu(D) := \min\{|U| : U \subseteq V,\; \mathcal{A}_U \models D\}$$
(with $\mu(D) = +\infty$ if $H \not\models D$). We verify:
1. *$H \in \Usat$ and $\mu(\bot) = k^2$:* If an assignment satisfied $H = \mathcal{A}_V$, then by ($\star$) summing $\bigoplus_{e \ni v} \alpha(e) = c_v$ over all $v \in V$ would yield $0 \equiv 2 \sum_{e \in E} \alpha(e) = \sum_{v \in V} c_v = 1 \pmod 2$, impossible. Conversely, for any proper subset $U \subsetneq V$, pick any $w \in V \setminus U$ and a spanning tree $T$ of the connected graph $G_k$ rooted at $w$. Set all non-tree edge variables to $0$, and assign the tree edge variables bottom-up toward $w$ so that $\bigoplus_{e \ni v} \alpha(e) = c_v$ holds for every $v \in V \setminus \{w\}$. Extending $\alpha$ to every $Z_v$ via ($\star$) produces a satisfying assignment of $\mathcal{A}_{V \setminus \{w\}}$ and hence of $\mathcal{A}_U$. Thus $\mu(\bot) = |V| = k^2$.
2. *Axioms:* Every clause $D \in H$ lies in $\mathcal{A}_v$ for some $v \in V$, so $\mu(D) \le 1$.
3. *Subadditivity:* If $\mathcal{A}_{U_1} \models D_1$ and $\mathcal{A}_{U_2} \models D_2$, then $\mathcal{A}_{U_1 \cup U_2} \models D_1 \land D_2 \models D_1 \res D_2$, so $\mu(D_1 \res D_2) \le \mu(D_1) + \mu(D_2)$.

Now let $\pi$ be any resolution refutation of $H$. Since $\mu(D) \le 1 < k^2 / 4$ for every axiom $D \in H$ (as $k \ge 4$) and $\mu(\bot) = k^2 > k^2 / 4$, choose a clause $D$ in $\pi$ with $\mu(D) > k^2 / 4$ whose two resolution parents $D_1, D_2$ satisfy $\mu(D_1), \mu(D_2) \le k^2 / 4$. By subadditivity, $k^2 / 4 < \mu(D) \le k^2 / 2$. Pick $U \subseteq V$ with $|U| = \mu(D)$ and $\mathcal{A}_U \models D$. By Lemma 2, $|\partial U| \ge k$.

We claim $|D| \ge |\partial U| / 4$. Suppose for contradiction that $|D| < |\partial U| / 4$. Let
$$B_V := \{v \in U : Z_v \cap \var(D) \neq \emptyset\}, \qquad B_E := \{e \in \partial U : e \in \var(D)\}.$$
Because the sets $Z_v$ ($v \in U$) and $\{e\}$ ($e \in \partial U$) are pairwise disjoint, $|B_V| + |B_E| \le |\var(D)| \le |D|$. Each vertex $v \in B_V$ is incident to at most $4$ edges of $\partial U$ (since $\Delta(G_k) \le 4$), and each edge $e \in B_E$ contributes $1 \le 4$ edge of $\partial U$. Hence the number of edges $e = \{u, w\} \in \partial U$ ($u \in U$, $w \in V \setminus U$) such that $u \in B_V$ or $e \in B_E$ is at most
$$4|B_V| + |B_E| \le 4(|B_V| + |B_E|) \le 4|D| < |\partial U|.$$
Thus there exists an edge $e^* = \{u^*, w^*\} \in \partial U$ with $u^* \in U \setminus B_V$, $w^* \in V \setminus U$, and $e^* \notin \var(D)$.

By minimality of $U$, $\mathcal{A}_{U \setminus \{u^*\}} \not\models D$, so there exists a total assignment $\tau : \var(H) \to \{0, 1\}$ satisfying $\mathcal{A}_{U \setminus \{u^*\}}$ and falsifying $D$. Construct $\tau' : \var(H) \to \{0, 1\}$ from $\tau$ by:
- flipping $\tau'(e^*) := 1 - \tau(e^*)$ if $\bigoplus_{e \ni u^*} \tau(e) \neq c_{u^*}$ (and keeping all other edge variables equal to $\tau$);
- recomputing the variable in $Z_{u^*}$ (if $Z_{u^*} \neq \emptyset$) according to ($\star$) so that $\tau'$ satisfies the first sub-XOR of $\mathcal{A}_{u^*}$ (and keeping $Z_v$ unchanged for all $v \neq u^*$).

Then:
- $\tau'$ satisfies $\mathcal{A}_{u^*}$ by ($\star$), since $\bigoplus_{e \ni u^*} \tau'(e) = c_{u^*}$;
- $\tau'$ satisfies $\mathcal{A}_{U \setminus \{u^*\}}$ because $e^*$ has its other endpoint $w^* \notin U$ (so $e^*$ is not incident to any $v \in U \setminus \{u^*\}$) and $Z_{u^*}$ is disjoint from $\var(\mathcal{A}_{U \setminus \{u^*\}})$, hence $\tau'$ agrees with $\tau$ on $\var(\mathcal{A}_{U \setminus \{u^*\}})$;
- $\tau'$ falsifies $D$ because $\tau'$ differs from $\tau$ only on $\{e^*\} \cup Z_{u^*}$, which is disjoint from $\var(D)$ (as $e^* \notin \var(D)$ and $u^* \notin B_V$).

This contradicts $\mathcal{A}_U \models D$. Hence $|D| \ge |\partial U| / 4 \ge k / 4$, proving
$$\wid(X_1^{\le}(F_{k, k})) \ge \frac{k}{4} \qquad \text{for every } k \ge 4.$$

Finally, since $H = X_1^{\le}(F_{k, k})$ is a $3$-CNF, `1406.7398v2` `L2137` gives $\wid(H) \le \whardness(H) + \max(\whardness(H), 3)$. For every $k \ge 28$, we have $\wid(H) \ge k / 4 \ge 7 > 6$. If $\whardness(H) \le 3$, then $\wid(H) \le 3 + 3 = 6$, contradiction. Thus $\whardness(H) \ge 4$, so $\wid(H) \le 2 \whardness(H)$, yielding
$$\whardness(X_1^{\le}(F_{k, k})) \ge \frac{\wid(X_1^{\le}(F_{k, k}))}{2} \ge \frac{k}{8} \qquad \text{for every } k \ge 28.$$
In particular, at $k = 32$ we obtain $\whardness(X_1^{\le}(F_{32, 32})) \ge 4 > 3 = \twidthin(F_{32, 32}) + 1$, refuting `conj:whdtwX1`. $\square$

---

## Remark

- `F_{k, k}` uses a single global linear order $\le$ on $\Va$ and requires no partial assignment restriction ($\vp = \emptyset$); hence it refutes `conj:whdtwX1` under both the global-order and per-clause-order conventions for $X_1$.
- The related conjecture `conj:whdtw` (`arXiv:1406.7398v2` `L3324–3326`, $\whardness(F) \le \twidthin(F)$) is not addressed here.
- Internal auditing and exact computation do not constitute external peer review.
