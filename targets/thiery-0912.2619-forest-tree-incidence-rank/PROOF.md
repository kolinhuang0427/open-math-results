# Proof of Thiéry's Conjecture 1.4 (`arXiv:0912.2619v1`): Full Row Rank of the Forest–Tree Incidence Matrix $M_n$

## Theorem (Main Result)

Let $n \ge 2$ be an integer, and let $V$ be a finite set of cardinality $n$ (without loss of generality $V = [n] = \{1, \dots, n\}$). Denote by:
- $\mathcal{F}(V)$ the set of all labeled simple graphs on vertex set $V$ that are forests with exactly $n - 2$ edges (equivalently, spanning forests of the complete graph $K_V$ having exactly two connected components, each a tree);
- $\mathcal{T}(V)$ the set of all labeled simple graphs on vertex set $V$ that are spanning trees of $K_V$ (equivalently, connected acyclic graphs on $V$, each having exactly $n - 1$ edges).

Let $M_V = (m_{F, T})_{F \in \mathcal{F}(V),\, T \in \mathcal{T}(V)}$ be the $0\text{--}1$ incidence matrix with
$$
m_{F, T} = \begin{cases} 1 & \text{if } E(F) \subseteq E(T), \\ 0 & \text{otherwise.} \end{cases}
$$
Write $M_n := M_{[n]}$ (and $\mathcal{F}_n := \mathcal{F}([n])$, $\mathcal{T}_n := \mathcal{T}([n])$).

1. **(Labeled case.)** For every integer $n \ge 2$ and every field $\mathbb{F}$ with $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) \ge n$ (in particular, $\mathbb{F} = \mathbb{Q}, \mathbb{R}, \mathbb{C}$), the matrix $M_n$ has **full row rank** over $\mathbb{F}$: its rows are linearly independent over $\mathbb{F}$. (Equivalently, $\operatorname{rank}_{\mathbb{F}}(M_n) = |\mathcal{F}_n|$, and $|\mathcal{F}_n| \le |\mathcal{T}_n|$.)
2. **(Unlabeled case.)** For every integer $n \ge 2$, let $\mathcal{U}^{\mathcal{F}}_n$ and $\mathcal{U}^{\mathcal{T}}_n$ denote the sets of isomorphism classes of graphs in $\mathcal{F}_n$ and $\mathcal{T}_n$, respectively. Define the unlabeled incidence matrix $\widetilde{M}_n = (\tilde{m}_{[F], [T]})_{[F] \in \mathcal{U}^{\mathcal{F}}_n,\, [T] \in \mathcal{U}^{\mathcal{T}}_n}$ by
   $$
   \tilde{m}_{[F], [T]} := \bigl|\{F' \in [F] : E(F') \subseteq E(T)\}\bigr| = \bigl|\{e \in E(T) : T - e \cong F\}\bigr|,
   $$
   which is well-defined independently of the representative $T \in [T]$. Then for every field $\mathbb{F}$ with $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) \ge n$, the matrix $\widetilde{M}_n$ has **full row rank** over $\mathbb{F}$.

*(For $n \in \{0, 1\}$, $\mathcal{F}_n = \emptyset$, so the statement holds vacuously. If one instead defines the unlabeled entry as the number of labeled subgraph embeddings of $F$ into $T$, row $[F]$ is multiplied by $|\operatorname{Aut}(F)|$; see Remark 2 below.)*

---

## Proof of Part 1 (Labeled Case)

Full row rank of $M_V$ over $\mathbb{F}$ is equivalent to injectivity of its transpose $M_V^T : \mathbb{F}^{\mathcal{F}(V)} \to \mathbb{F}^{\mathcal{T}(V)}$. Let $v \in \mathbb{F}^{\mathcal{F}(V)}$ be any vector. For every spanning tree $T \in \mathcal{T}(V)$, the spanning subgraphs $F \in \mathcal{F}(V)$ satisfying $E(F) \subseteq E(T)$ are in bijection with the edges $e \in E(T)$ via $e \mapsto T - e$: removing any single edge from a tree on $n$ vertices yields an acyclic graph on $n$ vertices with $n - 2$ edges (two connected components), and conversely any $(n - 2)$-edge subgraph of $T$ omits a unique edge of $T$. Hence
$$
(M_V^T v)(T) = \sum_{e \in E(T)} v(T - e) \qquad \text{for all } T \in \mathcal{T}(V).
$$
Thus $M_V$ has full row rank over $\mathbb{F}$ if and only if:
$$
\Bigl(\forall T \in \mathcal{T}(V),\; \sum_{e \in E(T)} v(T - e) = 0\Bigr) \implies v(F) = 0 \quad \forall F \in \mathcal{F}(V). \tag{$\star_V$}
$$

Clearly, $(\star_V)$ depends only on $|V|$. We prove by induction on $n \ge 2$ that for every field $\mathbb{F}$ with $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) \ge n$, property $(\star_V)$ holds for every $n$-element set $V$.

### Base Case ($n = 2$)

Let $V = \{x, y\}$. Then $\mathcal{F}(V)$ consists solely of the empty graph $F_0 = (V, \emptyset)$ (0 edges, 2 isolated vertices), and $\mathcal{T}(V)$ consists solely of the single-edge tree $T_0 = (V, \{\{x, y\}\})$. Thus $M_2 = (1)$, which has full row rank over every field $\mathbb{F}$ (indeed, $v(F_0) = v(T_0 - \{x, y\}) = 0$).

### Inductive Step ($n - 1 \to n$, for $n \ge 3$)

Let $n \ge 3$, let $V$ be an $n$-element set, and let $\mathbb{F}$ be a field with $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) \ge n$. Note that then also $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) \ge n - 1$, so by the induction hypothesis, property $(\star_{V'})$ holds for every $(n - 1)$-element set $V'$.

Let $v \in \mathbb{F}^{\mathcal{F}(V)}$ satisfy
$$
\sum_{e \in E(T)} v(T - e) = 0 \qquad \text{for all } T \in \mathcal{T}(V). \tag{1}
$$

#### Lemma 1 (Leaf-reattachment invariance)

Let $F \in \mathcal{F}(V)$, let $w \in V$ be a vertex of degree $1$ in $F$, and let $u_1 \in V \setminus \{w\}$ be the unique neighbor of $w$ in $F$. For any vertex $u_2 \in V \setminus \{w\}$, let
$$
\widetilde{F} := \bigl(V,\; (E(F) \setminus \{\{w, u_1\}\}) \cup \{\{w, u_2\}\}\bigr).
$$
Then $\widetilde{F} \in \mathcal{F}(V)$ and $v(F) = v(\widetilde{F})$.

*Proof of Lemma 1.* Set $V' := V \setminus \{w\}$ (so $|V'| = n - 1$) and let $F' := F - w$ be the graph obtained by deleting $w$ and its unique incident edge $\{w, u_1\}$. Then $F'$ is an acyclic graph on $V'$ with $(n - 2) - 1 = n - 3$ edges, so $F' \in \mathcal{F}(V')$. For any $u \in V'$ and any $H' \in \mathcal{F}(V')$, the graph $H' + \{w, u\} := (V, E(H') \cup \{\{w, u\}\})$ attaches $w$ as a vertex of degree $1$ to $H'$, which creates no cycles and yields $n$ vertices and $(n - 3) + 1 = n - 2$ edges; hence $H' + \{w, u\} \in \mathcal{F}(V)$. In particular, $\widetilde{F} = F' + \{w, u_2\} \in \mathcal{F}(V)$, while $F = F' + \{w, u_1\}$.

For each $u \in V'$, define a function $g_u \in \mathbb{F}^{\mathcal{F}(V')}$ by
$$
g_u(H') := v(H' + \{w, u\}) \qquad (H' \in \mathcal{F}(V')).
$$
Now let $T' \in \mathcal{T}(V')$ be any spanning tree on $V'$, and let $u \in V'$. Attaching $w$ via the single edge $\{w, u\}$ yields a spanning tree $T := T' + \{w, u\} \in \mathcal{T}(V)$ whose edge set is the disjoint union $E(T') \sqcup \{\{w, u\}\}$. Applying $(1)$ to $T$ gives:
$$
v(T' \sqcup \{w\}) + \sum_{f \in E(T')} v\bigl((T' - f) + \{w, u\}\bigr) = 0,
$$
where $T' \sqcup \{w\} := T - \{w, u\} = (V, E(T')) \in \mathcal{F}(V)$ is independent of $u$, and for every $f \in E(T')$, we have $T' - f \in \mathcal{F}(V')$ and $T - f = (T' - f) + \{w, u\}$. Rewriting in terms of $g_u$:
$$
\sum_{f \in E(T')} g_u(T' - f) = -v(T' \sqcup \{w\}) \qquad \text{for all } T' \in \mathcal{T}(V').
$$
Since the right-hand side does not depend on $u$, subtracting the equation for $u_2$ from the equation for $u_1$ yields
$$
\sum_{f \in E(T')} \bigl(g_{u_1} - g_{u_2}\bigr)(T' - f) = 0 \qquad \text{for all } T' \in \mathcal{T}(V').
$$
By the induction hypothesis $(\star_{V'})$, we conclude that $g_{u_1}(H') = g_{u_2}(H')$ for all $H' \in \mathcal{F}(V')$. Taking $H' = F'$ gives $v(F) = g_{u_1}(F') = g_{u_2}(F') = v(\widetilde{F})$. $\square$

*(Remark: Even for $n = 3$, this step works verbatim! Here $|V'| = 2$, $V' = \{u_1, u_2\}$, $\mathcal{F}(V')$ contains only the empty graph $F' = (V', \emptyset)$, and $\mathcal{T}(V')$ contains only $T' = (V', \{\{u_1, u_2\}\})$; the equation reads $v(T' \sqcup \{w\}) + v(\{w, u_1\}) = 0 = v(T' \sqcup \{w\}) + v(\{w, u_2\})$, giving $v(\{w, u_1\}) = v(\{w, u_2\})$.)*

#### Lemma 2 (Transitivity of leaf-reattachments)

Define a move on $\mathcal{F}(V)$ to be any replacement $F \mapsto \widetilde{F}$ of the form in Lemma 1 (detaching a vertex of degree $1$ and reattaching it to any other vertex in $V \setminus \{w\}$). Since $n \ge 3$, fix two distinct vertices $r, z^* \in V$, and let $F^* \in \mathcal{F}(V)$ be the forest consisting of the star centered at $r$ on $V \setminus \{z^*\}$ together with the isolated vertex $z^*$:
$$
E(F^*) := \bigl\{\{r, x\} : x \in V \setminus \{r, z^*\}\bigr\}.
$$
Every $F \in \mathcal{F}(V)$ can be transformed into $F^*$ by a finite sequence of leaf-reattachment moves.

*Proof of Lemma 2.* Notice every move preserves membership in $\mathcal{F}(V)$ (by Lemma 1). We proceed in three stages:

- **Stage 1 (Obtain an isolated vertex).** A forest $F \in \mathcal{F}(V)$ has exactly two connected components $C_1, C_2$, each a tree, with $|C_1| + |C_2| = n$. While both $|C_1| \ge 2$ and $|C_2| \ge 2$, label the components so that $|C_2| \le |C_1|$. Since the tree $F[C_2]$ has at least two leaves, pick a leaf $w \in C_2$ (so $\deg_F(w) = 1$) and any vertex $u \in C_1$, and reattach $w$ to $u$. This removes $w$ from $C_2$ (leaving a connected tree of size $|C_2| - 1 \ge 1$) and attaches $w$ as a leaf to $C_1$ (yielding a connected tree of size $|C_1| + 1$). Thus $\min(|C_1|, |C_2|) = |C_2|$ strictly decreases by $1$ at each step, so this terminates at a forest of the form $T \sqcup \{z\}$ for some $z \in V$ and some spanning tree $T \in \mathcal{T}(V \setminus \{z\})$.

- **Stage 2 (Make $z^*$ the isolated vertex).** Suppose the current forest is $T \sqcup \{z\}$ with $z \ne z^*$. We transform it into a forest whose isolated vertex is $z^*$:
  - Start with components $A := V \setminus \{z\}$ (containing $z^*$) and $B := \{z\}$.
  - While $|A| \ge 2$: since the induced subgraph on $A$ is a tree with at least two vertices, it has at least two leaves, so we may choose a leaf $w \in A$ with $w \ne z^*$ (thus $\deg(w) = 1$ in the current forest). Reattach $w$ to $z \in B$. This removes $w$ from $A$ (leaving a tree on $A \setminus \{w\}$, which still contains $z^*$) and attaches $w$ as a leaf to $B$ (yielding a tree on $B \cup \{w\}$).
  - Since $|A|$ strictly decreases by $1$ at each step, this terminates with $A = \{z^*\}$ and $B = V \setminus \{z^*\}$, i.e., a forest of the form $T_1 \sqcup \{z^*\}$ where $T_1 \in \mathcal{T}(V \setminus \{z^*\})$. (Note this works uniformly for $n = 3$ as well: $|A| = 2$ has one leaf $w \ne z^*$, and moving $w$ to $z$ isolates $z^*$ in a single step.)

- **Stage 3 (Turn $T_1$ into the star centered at $r$).** Let the current forest be $T_1 \sqcup \{z^*\}$ with $T_1 \in \mathcal{T}(V \setminus \{z^*\})$. For each $x \in V \setminus \{z^*\}$, let $\operatorname{dist}_{T_1}(x, r)$ be the length of the unique path from $x$ to $r$ in $T_1$, and define
  $$
  \Phi(T_1) := \sum_{x \in V \setminus \{z^*\}} \operatorname{dist}_{T_1}(x, r).
  $$
  Note $\operatorname{dist}_{T_1}(r, r) = 0$ and $\operatorname{dist}_{T_1}(x, r) \ge 1$ for all $x \in V \setminus \{r, z^*\}$, so $\Phi(T_1) \ge n - 2$, with equality if and only if every $x \in V \setminus \{r, z^*\}$ is adjacent to $r$ in $T_1$, i.e., $T_1 \sqcup \{z^*\} = F^*$.
  While $\Phi(T_1) > n - 2$, let $w \in V \setminus \{z^*\}$ maximize $\operatorname{dist}_{T_1}(w, r)$. Then $d := \operatorname{dist}_{T_1}(w, r) \ge 2$, and $w$ is necessarily a leaf of $T_1$ (if $w$ had a neighbor $y$ other than its predecessor on the unique $r$–$w$ path, then the unique $r$–$y$ path would pass through $w$, giving $\operatorname{dist}_{T_1}(y, r) = d + 1$, contradicting maximality). Reattach $w$ to $r$. This leaves $z^*$ isolated, keeps $T_1$ a tree on $V \setminus \{z^*\}$ (removing a leaf and reattaching it to $r \in V \setminus \{z^*, w\}$), does not alter the unique $r$–$x$ path for any $x \in V \setminus \{z^*, w\}$ (since $w$ was a leaf, it lay on no such path), and reduces $\operatorname{dist}(w, r)$ from $d \ge 2$ to $1$. Hence $\Phi(T_1)$ strictly decreases by $d - 1 \ge 1$. Therefore Stage 3 terminates at $F^*$. $\square$

#### Conclusion of the Inductive Step

Combining Lemma 1 and Lemma 2, $v(F) = v(F^*)$ for every $F \in \mathcal{F}(V)$. Let $c := v(F^*) \in \mathbb{F}$. Pick any spanning tree $T \in \mathcal{T}(V)$ (which exists since $n \ge 3$; e.g., a star). Applying $(1)$ to $T$ gives
$$
0 = \sum_{e \in E(T)} v(T - e) = |E(T)| \cdot c = (n - 1) c.
$$
Because $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) \ge n$, we have $n - 1 \ne 0$ in $\mathbb{F}$. Hence $c = 0$, so $v(F) = 0$ for every $F \in \mathcal{F}(V)$. This establishes $(\star_V)$ and completes the induction! $\blacksquare$

---

## Proof of Part 2 (Unlabeled Case)

Let $n \ge 2$ and let $\mathbb{F}$ be a field with $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) \ge n$. The symmetric group $S_n$ acts on $\mathcal{F}_n$ and $\mathcal{T}_n$ by permuting vertex labels, and its orbits are precisely the isomorphism classes $\mathcal{U}^{\mathcal{F}}_n$ and $\mathcal{U}^{\mathcal{T}}_n$.

To show that $\widetilde{M}_n$ has full row rank over $\mathbb{F}$, it suffices to show $\widetilde{M}_n^T : \mathbb{F}^{\mathcal{U}^{\mathcal{F}}_n} \to \mathbb{F}^{\mathcal{U}^{\mathcal{T}}_n}$ is injective. Suppose $\tilde{v} \in \mathbb{F}^{\mathcal{U}^{\mathcal{F}}_n}$ satisfies $\widetilde{M}_n^T \tilde{v} = 0$, i.e.,
$$
\sum_{[F] \in \mathcal{U}^{\mathcal{F}}_n} \tilde{m}_{[F], [T]} \, \tilde{v}([F]) = 0 \qquad \text{for all } [T] \in \mathcal{U}^{\mathcal{T}}_n.
$$
Define $v \in \mathbb{F}^{\mathcal{F}_n}$ by pulling back along the orbit quotient map: $v(F) := \tilde{v}([F])$ for all $F \in \mathcal{F}_n$. For every labeled tree $T \in \mathcal{T}_n$, partitioning the spanning forests $F \in \mathcal{F}_n$ with $E(F) \subseteq E(T)$ according to their isomorphism class $[F] \in \mathcal{U}^{\mathcal{F}}_n$ gives
$$
(M_n^T v)(T) = \sum_{\substack{F \in \mathcal{F}_n \\ E(F) \subseteq E(T)}} \tilde{v}([F]) = \sum_{[F] \in \mathcal{U}^{\mathcal{F}}_n} \bigl|\{F' \in [F] : E(F') \subseteq E(T)\}\bigr| \, \tilde{v}([F]) = \sum_{[F] \in \mathcal{U}^{\mathcal{F}}_n} \tilde{m}_{[F], [T]} \, \tilde{v}([F]) = 0.
$$
Note that $\tilde{m}_{[F], [T]}$ is indeed independent of the representative $T \in [T]$: any isomorphism $\sigma : T_1 \xrightarrow{\sim} T_2$ induces a bijection between $\{F' \in [F] : E(F') \subseteq E(T_1)\}$ and $\{F' \in [F] : E(F') \subseteq E(T_2)\}$.

Thus $M_n^T v = 0$. By Part 1, $M_n^T$ is injective over $\mathbb{F}$, so $v(F) = 0$ for all $F \in \mathcal{F}_n$. Since every orbit $[F] \in \mathcal{U}^{\mathcal{F}}_n$ is nonempty, $\tilde{v}([F]) = 0$ for all $[F] \in \mathcal{U}^{\mathcal{F}}_n$. Hence $\widetilde{M}_n$ has full row rank over $\mathbb{F}$. $\blacksquare$

---

## Remarks

1. **Sharpness of the characteristic bound.** If $p$ is a prime dividing $n - 1$, then the constant vector $v = \mathbf{1}$ lies in $\ker(M_n^T)$ over $\mathbb{F}_p$, because $(M_n^T \mathbf{1})(T) = |E(T)| = n - 1 \equiv 0 \pmod{p}$ for every $T \in \mathcal{T}_n$. Thus $M_n$ fails to have full row rank over $\mathbb{F}_p$ whenever $p \mid (n - 1)$. Verified exact rank drops in `verify.py` include: $\operatorname{rank}_{\mathbb{F}_2}(M_3) = 2 < 3$, $\operatorname{rank}_{\mathbb{F}_2}(M_4) = 10 < 15$, $\operatorname{rank}_{\mathbb{F}_3}(M_4) = 14 < 15$, $\operatorname{rank}_{\mathbb{F}_2}(M_5) = 74 < 110$, $\operatorname{rank}_{\mathbb{F}_3}(M_5) = 101 < 110$, $\operatorname{rank}_{\mathbb{F}_3}(M_6) = 990 < 1080$, and $\operatorname{rank}_{\mathbb{F}_5}(M_6) = 1079 < 1080$; moreover, $\det(\widetilde{M}_6) = -60 = -2^2 \cdot 3 \cdot 5$. Over $\mathbb{Q}$ (and over $\mathbb{F}_p$ for every prime $p \ge n$), $M_n$ and $\widetilde{M}_n$ always have full row rank.
2. **Alternative unlabeled normalization (embedding counts).** If $\tilde{m}_{[F], [T]}$ were instead defined as the number of injective graph homomorphisms (embeddings) $F \hookrightarrow T$, each row $[F]$ of $\widetilde{M}_n$ would be multiplied by $|\operatorname{Aut}(F)|$. Since every $F \in \mathcal{F}_n$ consists of two tree components of sizes $a, b \ge 1$ with $a + b = n$ (so $a, b \le n - 1$), $|\operatorname{Aut}(F)|$ divides $a!\,b!$ if $a \ne b$ and $2(a!)^2$ if $a = b$. For $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) = p \ge n$ (note that if $p = n \ge 3$ is prime, $n$ is odd so $a \ne b$; if $p = n = 2$, $F = \overline{K_2}$ has $|\operatorname{Aut}(F)| = 2$, so for $p = 2$ embedding-count normalization scales row $1$ by $2 \equiv 0$, whereas subgraph-count normalization has $\widetilde{M}_2 = (1)$), we have $|\operatorname{Aut}(F)| \ne 0$ in $\mathbb{F}$ for all $n \ge 3$ (and all $n \ge 2$ in char $0$ or $p \ge 3$). In the paper's Figure `fig.incidence.arbres` (`main.tex` L1479–1516), the entries are exact subgraph counts $|\{F' \in [F] : E(F') \subseteq E(T)\}|$, verified entry-by-entry ($36/36$) in `verify.py`.
3. **Note on `n = 2`:** $M_2 = \widetilde{M}_2 = (1)$ has full row rank over every field. Note also that the proof of Part 1 implies the elementary counting inequality $|\mathcal{F}_n| \le |\mathcal{T}_n| = n^{n-2}$ for all $n \ge 2$.
