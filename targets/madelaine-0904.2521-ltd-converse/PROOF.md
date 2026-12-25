# Proof of the Converse of Proposition 3.7 (Madelaine 2009, Remark 3.8)

**Source:** Florent R. Madelaine, *"Universal Structures and the Logic of Forbidden Patterns"*, *LMCS* **5**(2:13):1–25 (2009), `arXiv:0904.2521v2`, `doi:10.2168/LMCS-5(2:13)2009`, §3.3 Proposition 3.7 and **Remark 3.8** (p. 16).

## 1. Definitions and Conventions

Let $\sigma$ be a fixed **finite** relational signature (§1.1, p. 5), and let
$$
a := \begin{cases} \max_{R \in \sigma} \mathrm{ar}(R) & \text{if } \sigma \neq \emptyset, \\ 0 & \text{if } \sigma = \emptyset. \end{cases}
$$
All structures considered are finite $\sigma$-structures.

1. **Gaifman graph** (§1.3, p. 8): For a $\sigma$-structure $S$, $G_S$ is the simple loopless graph with vertex set $|S|$ in which distinct $x, y \in |S|$ are adjacent iff there exists a relation symbol $R \in \sigma$ and a tuple $\bar{t} \in R^S$ whose set of distinct entries $\mathrm{supp}(\bar{t})$ contains both $x$ and $y$. Note that $|\mathrm{supp}(\bar{t})| \le \mathrm{ar}(R) \le a$.
2. **Induced substructure:** For $U \subseteq |S|$, $S[U]$ denotes the $\sigma$-structure with domain $U$ and relations $R^{S[U]} := R^S \cap U^{\mathrm{ar}(R)}$ for each $R \in \sigma$. Thus a tuple $\bar{t} \in R^S$ survives in $S[U]$ iff $\mathrm{supp}(\bar{t}) \subseteq U$.
3. **Tree-depth** (§3.1, pp. 12–13): For a finite $\sigma$-structure $S$ (resp. finite simple graph $G$), $\mathrm{td}(S)$ (resp. $\mathrm{td}(G)$) is the minimum height (number of vertices on a longest root-to-leaf path, with $\mathrm{td}(\emptyset) = 0$) of a rooted forest $F$ on $|S|$ (resp. $V(G)$) such that $S$ is a substructure of $\mathrm{clos}(F, \sigma)$ (resp. every edge of $G$ joins an ancestor and a descendant in $F$).
4. **Low tree-depth decomposition** (§3.3, p. 16): A class $\mathcal{K}$ of $\sigma$-structures has *low tree-depth decomposition* iff for every integer $p \ge 1$ there exists an integer $q = q(p) \ge 1$ such that every $S \in \mathcal{K}$ admits a coloring $c : |S| \to [q] := \{1, \dots, q\}$ (i.e., a partition of $|S|$ into at most $q$ possibly empty parts $V_\ell := c^{-1}(\ell)$) such that for every subset $I \subseteq [q]$ with $|I| \le p$, the induced substructure $S[U_I]$ on $U_I := \bigcup_{\ell \in I} V_\ell$ satisfies $\mathrm{td}(S[U_I]) \le p$.
   *(Remark on empty parts: even if a partition is required to consist of nonempty parts whenever $|S| \ge q$, when $|S| < q$ one can take an injective coloring $c : |S| \to [q]$; then $|U_I| \le |I| \le p$ so $\mathrm{td}(S[U_I]) \le |U_I| \le p$ automatically.)*
5. **Shallow minors and bounded expansion** (§1.2, p. 7; §1.3, p. 8; Nešetřil–Ossona de Mendez [27]): For a simple graph $G$ and an integer $r \ge 0$, the *grad of rank $r$* is
   $$
   \nabla_r(G) := \max_{\mathcal{P}} \frac{|E(G | \mathcal{P})|}{|\mathcal{P}|},
   $$
   (with $\nabla_r(G) := 0$ if $V(G) = \emptyset$), where $\mathcal{P} = \{P_1, \dots, P_m\}$ ($m \ge 1$) ranges over families of pairwise disjoint nonempty subsets of $V(G)$ such that each induced subgraph $G[P_i]$ is connected of **radius at most $r$** — i.e., there exists a center $v_i \in P_i$ with $\mathrm{dist}_{G[P_i]}(v_i, u) \le r$ for all $u \in P_i$ — and $G | \mathcal{P}$ is the simple loopless graph with vertex set $[m]$ (identifying each $P_i$ to a vertex) and edge set
   $$
   E(G | \mathcal{P}) := \bigl\{\{i, j\} \subseteq [m] : i \neq j \text{ and } \exists\, u_i \in P_i,\ u_j \in P_j \text{ with } \{u_i, u_j\} \in E(G)\bigr\}.
   $$
   *(Disclosure of source typo: `lmcs5_2_13.pdf` p. 7 omits the clause "of radius at most $r$", which is essential in [27] and restored verbatim in Madelaine's own 2012 HDR `tel-01096078`, p. 114.)*
   A class $\mathcal{K}$ of $\sigma$-structures has *bounded expansion* iff there exists $f : \mathbb{N} \to \mathbb{R}$ such that $\nabla_r(G_S) \le f(r)$ for all $S \in \mathcal{K}$ and all $r \ge 1$ (in fact our proof covers all $r \ge 0$).

## 2. Auxiliary Lemmas

**Lemma 1 (Componentwise Lemma 3.2).** *For every finite $\sigma$-structure $S$, $\mathrm{td}(G_S) = \mathrm{td}(S)$.*

*Proof.* If $S = \emptyset$, both sides are $0$. Otherwise, two distinct elements of $|S|$ lie in the same connected component of $S$ (defined via tuples) iff they are connected by a path in $G_S$, so $S$ and $G_S$ have the same connected components (on the same vertex subsets). By Lemma 3.1 and Lemma 3.2 of Madelaine (2009), a rooted tree is an elimination tree of a connected component $C$ of $S$ iff it is an elimination tree of $G_C$, so $\mathrm{td}(C) = \mathrm{td}(G_C)$. Since the tree-depth of a disjoint union is the maximum of the tree-depths of its connected components, $\mathrm{td}(S) = \mathrm{td}(G_S)$. $\square$

**Lemma 2 (Minor-monotonicity of tree-depth).** *Let $G$ be a finite simple graph with $\mathrm{td}(G) \le p$ ($p \ge 1$), and let $\mathcal{Q} = \{Q_1, \dots, Q_t\}$ be a family of pairwise disjoint nonempty subsets of $V(G)$ each inducing a connected subgraph of $G$. Then $\mathrm{td}(G | \mathcal{Q}) \le p$.*

*Proof.* Let $F$ be a rooted forest on $V(G)$ of height at most $p$ such that every edge of $G$ joins two vertices comparable under the ancestor partial order $\le_F$ ($x <_F y$ means $x$ is a proper ancestor of $y$). We show three elementary operations preserve height $\le p$ and the comparability property:

1. **Vertex deletion ($G - v$):** Delete $v$ from $F$ and reattach each child of $v$ to $\mathrm{parent}_F(v)$ (or make it a root if $v$ was a root). For all $u, w \in V(F) \setminus \{v\}$, $u \le_{F'} w \iff u \le_F w$, and every root-to-vertex path only loses $v$, so $\mathrm{height}(F') \le \mathrm{height}(F) \le p$.
2. **Edge deletion:** Keep $F$ unchanged.
3. **Edge contraction ($G / \{x, y\}$ for $\{x, y\} \in E(G)$):** Since $\{x, y\} \in E(G)$, $x$ and $y$ are comparable in $F$; without loss of generality $x <_F y$. In particular, $y$ is not a root. Form $F'$ on $V(G) \setminus \{y\}$ (identifying $x$ with the contracted vertex $z_{xy}$) by deleting $y$ and setting $\mathrm{parent}_{F'}(w) := \mathrm{parent}_F(y)$ for every child $w$ of $y$ in $F$, leaving all other parent pointers unchanged. Then $F'$ is a rooted forest with the same roots as $F$, satisfying $u \le_{F'} w \iff u \le_F w$ for all $u, w \in V(F')$, and $\mathrm{height}(F') \le \mathrm{height}(F) \le p$. Let $\{u, w\}$ be any edge of the simple contracted graph $G / \{x, y\}$:
   - If $z_{xy} \notin \{u, w\}$, then $\{u, w\} \in E(G)$, so $u, w$ are comparable in $F$, hence in $F'$.
   - If $u = z_{xy}$ and $w \notin \{x, y\}$, then either $\{x, w\} \in E(G)$ (so $x, w$ are comparable in $F$, hence in $F'$) or $\{y, w\} \in E(G)$ (so $y, w$ are comparable in $F$). In the latter case:
     - if $y <_F w$, then $x <_F y <_F w$ gives $x <_{F'} w$;
     - if $w <_F y$, then both $w$ and $x$ belong to the chain $\{s \in V(F) : s <_F y\}$ of proper ancestors of $y$, so $w$ and $x$ are comparable in $F$, hence in $F'$.

Now $G | \mathcal{Q}$ is obtained from $G$ by deleting all vertices in $V(G) \setminus \bigcup_{i=1}^t Q_i$, contracting the edges of a spanning tree of each connected subgraph $G[Q_i]$ (discarding self-loops and collapsing parallel edges to simple edges as they arise), and deleting any remaining non-tree edges whose endpoints lie in the same $Q_i$. By induction on the number of operations, $\mathrm{td}(G | \mathcal{Q}) \le p$. $\square$

**Lemma 3 (Edge density of bounded tree-depth graphs).** *If $H$ is a finite simple graph with $\mathrm{td}(H) \le p$ ($p \ge 1$), then $|E(H)| \le (p - 1)\,|V(H)|$.*

*Proof.* Let $F$ be a rooted forest on $V(H)$ of height at most $p$ such that every edge of $H$ joins two comparable vertices. Orient each edge $\{x, y\} \in E(H)$ from the deeper vertex to its proper ancestor. Every vertex of $F$ has at most $p - 1$ proper ancestors (since any root-to-vertex path contains at most $p$ vertices), so every vertex has out-degree at most $p - 1$. Summing over $V(H)$ gives $|E(H)| \le (p - 1)\,|V(H)|$. $\square$

## 3. Main Theorem

**Theorem.** *Let $\sigma$ be a finite relational signature with maximum arity $a$, and let $\mathcal{K}$ be a class of finite $\sigma$-structures. If $\mathcal{K}$ has low tree-depth decomposition, then $\mathcal{K}$ has bounded expansion. Explicitly, for every integer $r \ge 0$ and every $S \in \mathcal{K}$:*
- *if $a \le 1$, then $\nabla_r(G_S) = 0$;*
- *if $a \ge 2$, letting $p := (2r + 1)(a - 1) + 1$, $q := q(p) \ge 1$, and $k := \min(p, q)$, we have*
$$
\nabla_r(G_S) \le \binom{q}{k}\,(p - 1).
$$

*Proof.* If $a \le 1$, no tuple of any relation in $\sigma$ contains two distinct elements, so $E(G_S) = \emptyset$ and $\nabla_r(G_S) = 0$ for every $S \in \mathcal{K}$ and every $r \ge 0$.

Assume now $a \ge 2$. Fix any integer $r \ge 0$, set $p := (2r + 1)(a - 1) + 1 \ge 2$, let $q := q(p) \ge 1$ be given by the low tree-depth decomposition property of $\mathcal{K}$, and set $k := \min(p, q) \in \{1, \dots, p\}$.

Take any $S \in \mathcal{K}$. If $|S| = 0$, then $\nabla_r(G_S) = 0$. Otherwise, let $c : |S| \to [q]$ be a coloring such that for every $I \subseteq [q]$ with $|I| \le p$, the induced substructure $S_I := S[U_I]$ on $U_I := c^{-1}(I)$ satisfies $\mathrm{td}(S_I) \le p$.

Let $\mathcal{P} = \{P_1, \dots, P_m\}$ ($m \ge 1$) be any family of pairwise disjoint nonempty subsets of $|S|$ such that each $G_S[P_i]$ is connected of radius at most $r$. For each $i \in [m]$, pick a center $v_i \in P_i$ such that $\mathrm{dist}_{G_S[P_i]}(v_i, u) \le r$ for all $u \in P_i$.

For each edge $e = \{i, j\} \in E(G_S | \mathcal{P})$ (with $1 \le i < j \le m$):
1. Choose $u_i \in P_i$ and $u_j \in P_j$ with $\{u_i, u_j\} \in E(G_S)$, and choose a relation $R_e \in \sigma$ and a tuple $\bar{t}_e \in R_e^S$ with $u_i, u_j \in \mathrm{supp}(\bar{t}_e)$.
2. Choose a shortest path $v_i = x_0, x_1, \dots, x_s = u_i$ in $G_S[P_i]$ ($0 \le s \le r$). For each $\nu \in \{1, \dots, s\}$, choose a tuple $\bar{t}^{(i)}_{e,\nu}$ in some relation of $S$ with $x_{\nu-1}, x_\nu \in \mathrm{supp}(\bar{t}^{(i)}_{e,\nu})$.
3. Choose a shortest path $u_j = y_0, y_1, \dots, y_t = v_j$ in $G_S[P_j]$ ($0 \le t \le r$). For each $\nu \in \{1, \dots, t\}$, choose a tuple $\bar{t}^{(j)}_{e,\nu}$ in some relation of $S$ with $y_{\nu-1}, y_\nu \in \mathrm{supp}(\bar{t}^{(j)}_{e,\nu})$.
4. Define the witness vertex set
   $$
   W_e := \mathrm{supp}(\bar{t}_e) \;\cup\; \bigcup_{\nu=1}^s \mathrm{supp}(\bar{t}^{(i)}_{e,\nu}) \;\cup\; \bigcup_{\nu=1}^t \mathrm{supp}(\bar{t}^{(j)}_{e,\nu}).
   $$

**Claim 1 (Witness size bound).** *$v_i, v_j \in W_e$ and $|W_e| \le p$.*

*Proof of Claim 1.* If $s = 0$ then $v_i = u_i \in \mathrm{supp}(\bar{t}_e) \subseteq W_e$; if $s \ge 1$ then $v_i = x_0 \in \mathrm{supp}(\bar{t}^{(i)}_{e,1}) \subseteq W_e$. Similarly $v_j \in W_e$. Consider the ordered sequence of $s + 1 + t$ sets
$$
A_1, \dots, A_{s+1+t} := \mathrm{supp}(\bar{t}^{(i)}_{e,1}), \dots, \mathrm{supp}(\bar{t}^{(i)}_{e,s}),\ \mathrm{supp}(\bar{t}_e),\ \mathrm{supp}(\bar{t}^{(j)}_{e,1}), \dots, \mathrm{supp}(\bar{t}^{(j)}_{e,t}).
$$
Each $A_\ell$ has cardinality at most $a$. Moreover, for every $\ell \in \{2, \dots, s + 1 + t\}$, the sets $A_{\ell-1}$ and $A_\ell$ share at least one element:
- $x_\nu \in \mathrm{supp}(\bar{t}^{(i)}_{e,\nu}) \cap \mathrm{supp}(\bar{t}^{(i)}_{e,\nu+1})$ for $1 \le \nu \le s - 1$;
- $x_s = u_i \in \mathrm{supp}(\bar{t}^{(i)}_{e,s}) \cap \mathrm{supp}(\bar{t}_e)$ (if $s \ge 1$);
- $u_j = y_0 \in \mathrm{supp}(\bar{t}_e) \cap \mathrm{supp}(\bar{t}^{(j)}_{e,1})$ (if $t \ge 1$);
- $y_\nu \in \mathrm{supp}(\bar{t}^{(j)}_{e,\nu}) \cap \mathrm{supp}(\bar{t}^{(j)}_{e,\nu+1})$ for $1 \le \nu \le t - 1$.

Therefore $|A_\ell \setminus A_{\ell-1}| \le a - 1$ for all $\ell \ge 2$, and
$$
|W_e| = \Bigl|\bigcup_{\ell=1}^{s+1+t} A_\ell\Bigr| \le |A_1| + \sum_{\ell=2}^{s+1+t} |A_\ell \setminus A_{\ell-1}| \le a + (s + t)(a - 1) = (s + t + 1)(a - 1) + 1 \le (2r + 1)(a - 1) + 1 = p. \quad \square
$$

Since $|c(W_e)| \le \min(|W_e|, q) \le \min(p, q) = k$ and $|[q]| = q \ge k$, for every $e \in E(G_S | \mathcal{P})$ there exists at least one $k$-element subset $I \in \binom{[q]}{k}$ such that $c(W_e) \subseteq I$, i.e., $W_e \subseteq U_I$. For each $I \in \binom{[q]}{k}$, set
$$
E_I := \{e \in E(G_S | \mathcal{P}) : W_e \subseteq U_I\}.
$$
Then $E(G_S | \mathcal{P}) = \bigcup_{I \in \binom{[q]}{k}} E_I$.

**Claim 2 (Minor embedding on each $k$-color block).** *For every $I \in \binom{[q]}{k}$, $|E_I| \le (p - 1)\,m$.*

*Proof of Claim 2.* Fix $I \in \binom{[q]}{k}$ and let $M_I := \{i \in [m] : v_i \in U_I\}$. For each $i \in M_I$, let $P_i^{(I)}$ be the vertex set of the connected component of $v_i$ in the induced subgraph $G_{S_I}[P_i \cap U_I]$, and put $\mathcal{Q}_I := \{P_i^{(I)} : i \in M_I\}$. The sets $P_i^{(I)}$ are nonempty (each contains $v_i$), pairwise disjoint (since $P_i^{(I)} \subseteq P_i$), and each induces a connected subgraph of $G_{S_I}$. Furthermore, $|\mathcal{Q}_I| = |M_I| \le m$.

Consider any edge $e = \{i, j\} \in E_I$. Since $W_e \subseteq U_I$:
- $v_i, v_j \in W_e \subseteq U_I$, so $i, j \in M_I$.
- For every $\nu \in \{1, \dots, s\}$, $\mathrm{supp}(\bar{t}^{(i)}_{e,\nu}) \subseteq W_e \subseteq U_I$, so the tuple $\bar{t}^{(i)}_{e,\nu}$ survives in the induced substructure $S_I = S[U_I]$. Hence $\{x_{\nu-1}, x_\nu\} \in E(G_{S_I})$ (note $x_{\nu-1} \neq x_\nu$ because the path is shortest), and $x_0, \dots, x_s \in P_i \cap U_I$. Therefore $v_i = x_0, \dots, x_s = u_i$ is a path in $G_{S_I}[P_i \cap U_I]$, so $u_i \in P_i^{(I)}$.
- Symmetrically, $u_j \in P_j^{(I)}$.
- Finally, $\mathrm{supp}(\bar{t}_e) \subseteq W_e \subseteq U_I$, so $\bar{t}_e$ survives in $S_I$. Since $u_i \in P_i$ and $u_j \in P_j$ with $i \neq j$, we have $u_i \neq u_j$, so $\{u_i, u_j\} \in E(G_{S_I})$.

Thus $\{P_i^{(I)}, P_j^{(I)}\}$ is an edge of $H_I := G_{S_I} | \mathcal{Q}_I$. Since the sets $P_i^{(I)}$ ($i \in M_I$) are pairwise disjoint and nonempty, the map $\{i, j\} \mapsto \{P_i^{(I)}, P_j^{(I)}\}$ is injective from $E_I$ into $E(H_I)$, giving $|E_I| \le |E(H_I)|$.

Because $|I| = k \le p$, the low tree-depth decomposition gives $\mathrm{td}(S_I) \le p$. By Lemma 1, $\mathrm{td}(G_{S_I}) = \mathrm{td}(S_I) \le p$. By Lemma 2, $\mathrm{td}(H_I) \le p$. By Lemma 3,
$$
|E_I| \le |E(H_I)| \le (p - 1)\,|V(H_I)| = (p - 1)\,|M_I| \le (p - 1)\,m. \quad \square
$$

Summing Claim 2 over all $I \in \binom{[q]}{k}$ yields
$$
|E(G_S | \mathcal{P})| \le \sum_{I \in \binom{[q]}{k}} |E_I| \le \binom{q}{k}\,(p - 1)\,m = \binom{q}{k}\,(p - 1)\,|\mathcal{P}|.
$$
Dividing by $|\mathcal{P}| = m \ge 1$ and taking the maximum over all valid $\mathcal{P}$ gives
$$
\nabla_r(G_S) \le \binom{q(p)}{\min(p, q(p))}\,(p - 1).
$$
Since the right-hand side depends only on $r$ (and the fixed constants $a$ and $q(\cdot)$ of $\sigma$ and $\mathcal{K}$), not on $S$, the class $\mathcal{K}$ has bounded expansion. $\blacksquare$

## 4. Sharpness Remarks

1. **Finiteness of $\sigma$ (bounded maximum arity $a$) is essential.** Over the infinite signature $\sigma_\infty = \{R_n : n \ge 1\}$ with $\mathrm{ar}(R_n) = n$, let $\mathcal{K}_\infty = \{S_n : n \ge 1\}$ where $|S_n| = \{1, \dots, n\}$ and $R_n^{S_n} = \{(1, 2, \dots, n)\}$. Then $G_{S_n} = K_n$, so $\nabla_0(G_{S_n}) = (n - 1)/2 \to \infty$ ($\mathcal{K}_\infty$ does **not** have bounded expansion). Yet $\mathcal{K}_\infty$ satisfies Madelaine's low tree-depth decomposition with $q(p) := p + 1$: partition $|S_n|$ into $p + 1$ nonempty parts when $n > p$ (or singletons plus empty parts when $n \le p$). Every union of at most $p$ parts either has size $\le p$ (so $\mathrm{td} \le p$) or omits at least one element of $\{1, \dots, n\}$, deleting the sole tuple and leaving an edgeless structure of tree-depth $1 \le p$.
2. **Tightness of the witness size $p = (2r + 1)(a - 1) + 1$.** For any $a \ge 2$ and $r \ge 0$, take a chain of $2r + 1$ distinct $a$-element hyperedges sharing only consecutive backbone vertices $v_i = x_0, x_1, \dots, x_r = u_i, u_j = y_0, \dots, y_r = v_j$ (and $a - 2$ private non-backbone elements per hyperedge), with $P_i = \{x_0, \dots, x_r\}$ and $P_j = \{y_0, \dots, y_r\}$. The total domain has exactly $(2r + 1)(a - 1) + 1$ vertices, and deleting **any single** vertex destroys either a witnessing tuple in the induced substructure $S[U_I]$ or one of the backbone vertices, disconnecting the witnessing path from $v_i$ to $v_j$ or removing the crossing edge $\{u_i, u_j\}$.
3. **Edge case $q < p$.** When $q(p) \le p$, we have $k = q$, $\binom{q}{k} = 1$, and $U_{[q]} = |S|$ directly gives $\mathrm{td}(G_S) = \mathrm{td}(S) \le p$, hence $\nabla_r(G_S) \le p - 1$, matching the formula verbatim.
4. **Non-claims.** This proof establishes the qualitative converse (bounded expansion) with the explicit elementary bound $\binom{q(p)}{\min(p, q(p))}(p - 1)$. It does not optimize the dependence of $f(r)$ on $q(p)$ or $a$, and does not address Madelaine's separate question on structural minors (Conclusion §5, p. 23) or whether all restricted dualities imply all restricted coloured dualities (p. 23).
