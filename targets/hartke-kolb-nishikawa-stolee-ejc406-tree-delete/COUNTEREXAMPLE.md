# Counterexample — Automorphism Groups of a Tree and a Vertex-Deleted Subgraph

> **Disclaimer:** Not externally peer-reviewed and not formalized in Lean 4.
>
> **Nature of `verify.py`:** The companion script `verify.py` is a **finite-check sanity verifier only** (checking the witness trees $K_{1,3}$, $T(2)$, and $R_7$, the wreath-product order equations for $6$, and exhaustively checking all `42` trees with $\mathrm{Aut}(T) \cong S_3$ on $n = 1..11$ vertices). The complete disproof for **all** finite trees $T$ is the self-contained analytic/group-theoretic proof below.

- **Target:** Stephen G. Hartke, Hannah Kolb, Jared Nishikawa, and Derrick Stolee, *"Automorphism groups of a graph and a vertex-deleted subgraph"*, *The Electronic Journal of Combinatorics* **17**(1), `#R134`, pp. 1–8 (2010; submitted Sep. 17, 2009; accepted Sep. 24, 2010; published Oct. 5, 2010; `doi:10.37236/406`, `ejc:v17i1r134`, `Zbl 1277.05082`, `arXiv:0909.3252v1`), Section 5 (*Future Work*), p. 6.
- **Verbatim open problems (§5, p. 6):**
  > *"Let $\mathcal{G}_T$ be the class of groups that are represented by the automorphism groups of trees and $\mathcal{G}_F$ represented by automorphisms of forests$^2$. The constructions in this paper are not trees, so new methods will be required to answer the following questions. If we restrict to trees, can any group in $\mathcal{G}_T$ delete to any group in $\mathcal{G}_F$? Or, if we restrict to deleting leaves (and hence stay connected) can all pairs of groups in $\mathcal{G}_T$ delete to each other?"*
  > *(Footnote 2: "An elementary proof shows that $\mathcal{G}_T = \mathcal{G}_F$.")*

## Answer: **NO** (Both Questions Disproved via $S_3 \not\to I$)

Let $S_3$ be the symmetric group of order $6$ and let $I = \{\varepsilon\}$ be the trivial group. Both $S_3$ and $I$ belong to $\mathcal{G}_T$ (hence also $I \in \mathcal{G}_F$), yet **no** finite tree $T$ with $\mathrm{Aut}(T) \cong S_3$ admits **any** vertex $v \in V(T)$ (leaf or non-leaf, whether $T - v$ is a tree or a forest) with $\mathrm{Aut}(T - v) \cong I$. In fact, $2 \mid |\mathrm{Aut}(T - v)|$ for every finite tree $T$ with $\mathrm{Aut}(T) \cong S_3$ and every vertex $v \in V(T)$.

*(Note: Definition 2.1, p. 2 requires $|V(G)| \ge 3$ and abstract group isomorphisms $\mathrm{Aut}(G) \cong \Gamma_1$ and $\mathrm{Aut}(G - v) \cong \Gamma_2$. Every tree with $|V(T)| \le 3$ has $|\mathrm{Aut}(T)| \in \{1, 2\}$, and all witness trees below satisfy $|V| \ge 4 > 3$.)*

---

## Complete Self-Contained Proof

### Step 1 (Membership: $S_3 \in \mathcal{G}_T$ and $I \in \mathcal{G}_T \subseteq \mathcal{G}_F$)
- The star $K_{1,3}$ is a tree on $4 \ge 3$ vertices (center $0$, leaves $1, 2, 3$) whose automorphisms fix $0$ and permute $\{1, 2, 3\}$ arbitrarily; hence $\mathrm{Aut}(K_{1,3}) \cong S_3 \in \mathcal{G}_T$.
- The rigid tree $T(2)$ from §2, p. 3 of the paper ($11 \ge 3$ vertices: path $u_0 - z_1 - z_2$ with paths of lengths $3$ and $5$ attached to $z_1$ and $z_2$, respectively; likewise the $7$-vertex rigid tree $R_7$ formed by path $0$–$1$–$2$–$3$–$4$–$5$ with edge $2$–$6$) has $\mathrm{Aut} \cong I$, so $I \in \mathcal{G}_T \subseteq \mathcal{G}_F$.

### Step 2 (Direct indecomposability of $S_3$)
Suppose $S_3 \cong A \times B$ with $|A|, |B| > 1$. Since $|A| \cdot |B| = 6$, we must have $\{|A|, |B|\} = \{2, 3\}$. Every group of order $2$ or $3$ is cyclic and hence abelian, so $A \times B$ is abelian, contradicting that $S_3$ is non-abelian. Thus in any finite direct-product decomposition $S_3 \cong \prod_{j=1}^t G_j$, exactly one factor is isomorphic to $S_3$ and all remaining factors are trivial.

### Step 3 (Jordan center of $T$)
Let $T$ be any finite tree with $\mathrm{Aut}(T) \cong S_3$. Define $T_0 = T$, and while $|V(T_i)| > 2$, let $T_{i+1}$ be obtained from $T_i$ by deleting all vertices of degree $1$. Each $T_{i+1}$ is a non-empty tree (every tree on at least $3$ vertices contains a vertex of degree at least $2$, and every path between two vertices of degree at least $2$ uses only vertices of degree at least $2$), and $|V(T_{i+1})| < |V(T_i)|$, so the process terminates at some $T_k$ with $|V(T_k)| \in \{1, 2\}$. Because every automorphism preserves vertex degrees, induction on $i$ shows every $\sigma \in \mathrm{Aut}(T)$ preserves $V(T_k)$.

### Step 4 (Reducing to a rooted tree $(T', x_0)$ with $\mathrm{Aut}_r(T') \cong S_3$)
For any rooted tree $(R, r)$, write $\mathrm{Aut}_r(R) = \mathrm{Stab}_R(r)$ for the group of automorphisms fixing $r$.
- **Case A ($|V(T_k)| = 1$):** Say $V(T_k) = \{c\}$. Every automorphism fixes $c$. Set $x_0 = c$ and $T' = (T, c)$, so $\mathrm{Aut}_r(T') = \mathrm{Aut}(T) \cong S_3$.
- **Case B ($|V(T_k)| = 2$):** Say $V(T_k) = \{u, w\}$ (adjacent in $T$). Deleting edge $uw$ splits $T$ into two connected components $T_u \ni u$ and $T_w \ni w$. The action of $\mathrm{Aut}(T)$ on $\{u, w\}$ defines a homomorphism $\rho : \mathrm{Aut}(T) \to S_2$ whose kernel $K$ fixes both $u$ and $w$, and since $uw$ is the unique edge between $T_u$ and $T_w$, restriction yields $K \cong \mathrm{Aut}_r(T_u) \times \mathrm{Aut}_r(T_w)$.
  - If $\rho$ were surjective, some $\sigma \in \mathrm{Aut}(T)$ would swap $u$ and $w$, restricting to a rooted isomorphism $(T_u, u) \xrightarrow{\sim} (T_w, w)$. Then $|K| = |\mathrm{Aut}_r(T_u)|^2$ and $6 = |\mathrm{Aut}(T)| = 2|K| = 2|\mathrm{Aut}_r(T_u)|^2$, impossible since $3$ is not a square.
  - Hence $\rho$ is trivial, so $S_3 \cong \mathrm{Aut}(T) = K \cong \mathrm{Aut}_r(T_u) \times \mathrm{Aut}_r(T_w)$. By Step 2, relabeling $u, w$ if needed, we have $\mathrm{Aut}_r(T_u) \cong S_3$ and $\mathrm{Aut}_r(T_w) \cong I$. Set $x_0 = u$ and $T' = (T_u, u)$.

### Step 5 (Existence of three isomorphic rigid child subtrees at a vertex $x$)
For each $y \in V(T')$, let $T'_y$ be the rooted descendant subtree of $T'$ rooted at $y$ (consisting of $y$ and all vertices $z \in V(T')$ whose unique path to $x_0$ in $T'$ passes through $y$). The set $\{y \in V(T') : \mathrm{Aut}_r(T'_y) \cong S_3\}$ is non-empty (it contains $x_0$) and finite, so choose a vertex $x$ in it of **maximum distance** from $x_0$ in $T'$.

Let the connected components of $T'_x - x$ (each rooted at its unique neighbor of $x$ in $T'_x$) be partitioned into rooted-isomorphism classes $C_1, \dots, C_t$, where class $C_j$ consists of $m_j \ge 1$ copies of a rooted tree $B_j$. Every $\sigma \in \mathrm{Aut}_r(T'_x)$ fixes $x$, permutes the $m_j$ copies in each class $C_j$ among themselves, and maps each copy to its image via a rooted isomorphism. Fixing one rooted isomorphism from each copy in $C_j$ to $B_j$ gives the group isomorphism
$$S_3 \cong \mathrm{Aut}_r(T'_x) \cong \prod_{j=1}^t \bigl(\mathrm{Aut}_r(B_j) \wr S_{m_j}\bigr),$$
where the $j$-th factor has order $|\mathrm{Aut}_r(B_j)|^{m_j} \cdot m_j!$. By Step 2, there is a unique index $j^*$ such that $\mathrm{Aut}_r(B_{j^*}) \wr S_{m_{j^*}} \cong S_3$, hence $|\mathrm{Aut}_r(B_{j^*})|^{m_{j^*}} \cdot m_{j^*}! = 6$. Checking all $m_{j^*} \ge 1$:
- $m_{j^*} = 1$: then $\mathrm{Aut}_r(B_{j^*}) \cong S_3$; since the root of the copy of $B_{j^*}$ in $C_{j^*}$ lies strictly farther from $x_0$ than $x$ and its descendant subtree is $B_{j^*}$, this contradicts the choice of $x$.
- $m_{j^*} = 2$: then $2|\mathrm{Aut}_r(B_{j^*})|^2 = 6$, impossible since $3$ is not a square.
- $m_{j^*} \ge 4$: then $m_{j^*}! \ge 24 > 6$, impossible.
- Therefore $m_{j^*} = 3$ (and $|\mathrm{Aut}_r(B_{j^*})| = 1$).

Thus $x$ has three distinct rooted child subtrees $H_1, H_2, H_3$ in $T'_x - x$ (with respective roots $r_1, r_2, r_3$, neighbors of $x$) that are pairwise isomorphic as rooted trees; choose a rooted isomorphism between any two of them. Because $T$ is a tree, each $H_i$ is a connected component of $T'_x - x$, and in Case B the unique edge between $T'$ and $T_w$ is $x_0 w$ (incident to $x_0 \notin V(H_i)$), for each $i \in \{1, 2, 3\}$ the **unique** edge in $T$ between $V(H_i)$ and $V(T) \setminus V(H_i)$ is the edge $x r_i$.

### Step 6 (Every vertex deletion leaves an even-order automorphism group)
Let $v \in V(T)$ be **any** vertex (leaf or non-leaf).
- **Subcase 1 ($v = x$):** In the forest $T - x$, the subgraphs $H_1, H_2, H_3$ are distinct connected components with no edges to $V(T - x) \setminus (V(H_1) \cup V(H_2) \cup V(H_3))$. Fixing a rooted isomorphism $\varphi : H_1 \xrightarrow{\sim} H_2$ (with $\varphi(r_1) = r_2$) and defining $\psi : V(T - x) \to V(T - x)$ by $\psi(u) = \varphi(u)$ for $u \in V(H_1)$, $\psi(u) = \varphi^{-1}(u)$ for $u \in V(H_2)$, and $\psi(u) = u$ for all other vertices gives an automorphism of $T - x$ of order $2$ (since $\psi(r_1) = r_2 \neq r_1$). Indeed, permuting $H_1, H_2, H_3$ shows $S_3 \hookrightarrow \mathrm{Aut}(T - x)$.
- **Subcase 2 ($v \neq x$):** Since $V(H_1), V(H_2), V(H_3)$ are pairwise disjoint, $v$ lies in at most one of them. Relabeling $H_1, H_2, H_3$ if necessary, assume $v \notin V(H_1) \cup V(H_2)$, and let $\varphi : H_1 \xrightarrow{\sim} H_2$ be a rooted isomorphism with $\varphi(r_1) = r_2$. Then $x, H_1, H_2$, and the edges $xr_1, xr_2$ all remain in $T - v$, and no other edge joins $V(H_1)$ or $V(H_2)$ to $V(T - v) \setminus (V(H_1) \cup V(H_2))$. Defining $\psi(u) = \varphi(u)$ for $u \in V(H_1)$, $\psi(u) = \varphi^{-1}(u)$ for $u \in V(H_2)$, and $\psi(u) = u$ for all other vertices (including $x$) preserves all edges and non-edges of $T - v$ (in particular $xr_1 \leftrightarrow xr_2$) and satisfies $\psi(r_1) = r_2 \neq r_1$ and $\psi^2 = \mathrm{id}$.

Thus in every case $\mathrm{Aut}(T - v)$ contains an element of order $2$, so $2 \mid |\mathrm{Aut}(T - v)|$ and hence $\mathrm{Aut}(T - v) \not\cong I$.

Therefore $S_3 \not\to I$ for trees (under arbitrary vertex deletions into forests, and a fortiori under leaf deletions into trees). Both questions in §5, p. 6 of Hartke–Kolb–Nishikawa–Stolee (*E-JC* **17**, `#R134`, 2010) are answered **NO**. $\square$

*(Remark: By Lemma 3.3 of the paper, p. 4, $\mathrm{Stab}_T(v) \le \mathrm{Aut}(T - v)$; since $\mathrm{Aut}_r(H_i) = I$, every vertex of $T$ has stabilizer $S_3$ [outside $H_1 \cup H_2 \cup H_3$] or $C_2$ [inside $H_i$], yielding the same conclusion directly.)*

---

## Scope Limits & Non-Claims

- This disproof settles both §5, p. 6 questions negatively by exhibiting the forbidden pair $(S_3, I) \in \mathcal{G}_T \times \mathcal{G}_T$.
- It does **not** classify all realizable pairs $(\Gamma_1, \Gamma_2) \in \mathcal{G}_T \times \mathcal{G}_T$ under vertex deletion or leaf deletion.
- It does **not** address the separate §5, p. 7 question on recognizing $\mathrm{Aut}(G)$ from the multiset of vertex-deleted automorphism groups (or from a vertex deck).

---

## Finite-Check Verification Script (`verify.py`)

`verify.py` is a pure-integer deterministic sanity checker (zero floats, zero divisions, strict AST self-audit) validating:
1. Wreath-product arithmetic ($a^m m! = 6$ for $m \ge 2 \iff (m, a) = (3, 1)$, and $2a^2 \neq 6$);
2. Witness trees $K_{1,3}$ (`4` vertices, brute-force `4!` confirmation of `|Aut| = 6` non-abelian $\cong S_3$, deletion orders `[6, 2, 2, 2]`), $T(2)$ (`11` vertices, `|Aut| = 1`), and $R_7$ (`7` vertices, `|Aut| = 1`);
3. Exhaustive check over all non-isomorphic finite trees on $n = 1..11$ vertices (exact OEIS `A000055` counts `[1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235]`): all `42` trees with $\mathrm{Aut}(T) \cong S_3$ have even $|\mathrm{Aut}(T - v)| \in \{2, 4, 6, 12, 24, 48, 96\}$ for every vertex $v$ and even $|\mathrm{Aut}(T - v)| \in \{2, 4, 6, 12, 24\}$ for every leaf $v$.

Command (exit `0`, wall time `0.05s`):

```sh
.venv/bin/python -B -W error -u targets/hartke-kolb-nishikawa-stolee-ejc406-tree-delete/verify.py
```

Exact stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=3187
EJC406_PUSH_OK k13_aut=6_nonabel t2_aut=1 r7_aut=1 a000055_n1_11=[1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235] s3_trees=42 s3_del_orders=[2, 4, 6, 12, 24, 48, 96] s3_leaf_del_orders=[2, 4, 6, 12, 24] ALL_CHECKS_PASSED
```
