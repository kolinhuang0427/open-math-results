# Polynomial-Time Equivalence of Canonical Augmented Resolution and Subgroup Intersection

## Main Result and Scope

We prove that computing a generating set for the **canonical augmented resolvent group** in ZAP (Dixon, Ginsberg, Luks, and Parkes, *JAIR* **22**, 2004, Definitions 5.7 and 5.9, Appendix A Footnote 18) is **deterministically polynomial-time equivalent** ($\equiv_p^m$) to the classical `Subgroup Intersection` problem for permutation groups given by generators. As immediate corollaries, `Setwise Stabilizer` and `Graph Automorphism` reduce via $\le_p^m$, and `Graph Isomorphism` (`GI`) reduces via $\le_p$ (a single call), to canonical augmented resolution.

- **Primary source:** Heidi E. Dixon, Matthew L. Ginsberg, Eugene M. Luks, and Andrew J. Parkes, *"Generalizing Boolean Satisfiability II: Theory"* (`ZAP 2`), *Journal of Artificial Intelligence Research* **22** (2004), pp. 481–534, `doi:10.1613/jair.1555` (`arXiv:1109.2134v1`; VoR SHA-256 `c3df411a728e850518e9a52f1a04712f74ec08cf1610c65149d396a1ba860815`). See [TARGET.md](TARGET.md).
- **Exact open remark addressed** (`ZAP 2`, Appendix A, Footnote 18, p. 531, PDF p. 51):
  > *"In general, augmented resolution is not known to be polynomial in the number of generators of the groups in question. But it is polynomial for groups of restricted form being considered here."*
- **Credit for prior forward decomposition:** `ZAP 2` (§5, p. 506) and its companion implementation paper `ZAP 3` (Dixon, Ginsberg, Hofer, Luks, and Parkes, *"Implementing a Generalized Version of Resolution"*, *JAIR* **23** (2005), pp. 441–531, `doi:10.1613/jair.1656`, `arXiv:1109.2142v1`, §4 pp. 460–462 and Footnote 7) already decompose computing $\mathrm{stab}(c_i, G_i)$ into four subtasks — setwise stabilizer, pointwise stabilizer, group intersection, and lifting a restriction — noting that polynomial-time algorithms are known only for the second and fourth (and citing Babai and Moran, 1988, that neither setwise stabilizer nor group intersection is likely to be $\mathsf{NP}$-hard). Neither `ZAP 2` nor `ZAP 3` contains any converse reduction from `Subgroup Intersection`, `Setwise Stabilizer`, or `GI`. The new contribution proved here is the **converse reduction** establishing full $\equiv_p^m$ equivalence with `Subgroup Intersection` (and the exact single-call membership reduction using hyperoctahedral extensions).
- **Strict scope and non-claims:**
  1. This result applies **strictly** to **canonical** augmented resolution (Definition 5.9): computing a generating set for $\mathrm{stab}(\{c_1, c_2\}, \{G_1, G_2\}) \cap W_n$ from generating sets of $G_1, G_2 \le W_n$. It does **not** apply to *checking* a noncanonical resolvent given intermediate subgroups $H_1, H_2$, which `ZAP 2` Proposition 5.10(4) (p. 519) proves is in $\mathsf{P}$ via restriction membership testing (nor to picking the trivial resolvent $H_1 = H_2 = 1$).
  2. This is a **conditional disproof / $\equiv_p^m$ equivalence**, **not** an unconditional proof that canonical augmented resolution lies outside $\mathsf{P}$: whether `Subgroup Intersection` (or `Setwise Stabilizer` or `GI`) lies in $\mathsf{P}$ remains open (Babai, 2015, places `GI` in quasipolynomial time, while neither `Subgroup Intersection` nor `Setwise Stabilizer` is expected to be $\mathsf{NP}$-complete).
  3. This proof is **not externally peer reviewed** and **not formalized in Lean 4**.

---

## 1. Definitions from `ZAP 2` and Problem Statements

Let $n \ge 1$ be an integer, let $X_n = \{x_1, \dots, x_n\}$ be a set of Boolean variables, and let
$$L_n := \{x_1, \neg x_1, \dots, x_n, \neg x_n\}$$
be the corresponding literal set of size $2n$, equipped with the fixed-point-free involution $\ell \mapsto \neg \ell$ (with $\neg(\neg x_j) = x_j$). We write permutations on the right: $\ell^\omega$ denotes the image of $\ell \in L_n$ under $\omega \in \mathrm{Sym}(L_n)$, and $K^\omega := \{\ell^\omega : \ell \in K\}$. For $K \subseteq L_n$ and $G \le \mathrm{Sym}(L_n)$, the $G$-closure of $K$ is $K^G := \{\ell^g : \ell \in K,\; g \in G\}$.

The **hyperoctahedral (signed symmetric) group** $W_n \le \mathrm{Sym}(L_n)$ (of order $2^n n!$) is the group of all negation-equivariant permutations of $L_n$:
$$W_n := \bigl\{\omega \in \mathrm{Sym}(L_n) : \forall \ell \in L_n,\; (\neg \ell)^\omega = \neg(\ell^\omega)\bigr\}.$$
Equivalently, $W_n \cong (\mathbb{Z}/2\mathbb{Z})^n \rtimes \mathrm{Sym}(X_n)$ acts by permuting variables and flipping the signs of arbitrary subsets of variables. Note `ZAP 2` Footnote 13 (p. 506) represents subgroups $G \le W_n$ directly by their negation-equivariant generators (each generator acts consistently on complementary literal pairs).

We quote Definitions 5.7 and 5.9 from `ZAP 2` (pp. 503–504, PDF pp. 23–24) verbatim:

> **Definition 5.7 (Stable Extensions, p. 503).** *For $K_1, \dots, K_n \subseteq L$ and $G_1, \dots, G_n \le \mathrm{Sym}(L)$, we will say that a permutation $\omega \in \mathrm{Sym}(L)$ is a stable extension of $\{G_1, \dots, G_n\}$ for $\{K_1, \dots, K_n\}$ if there are $g_i \in G_i$ such that for all $i$, $\omega|_{K_i^{G_i}} = g_i|_{K_i^{G_i}}$. We will denote the set of stable extensions of $\{G_1, \dots, G_n\}$ for $\{K_1, \dots, K_n\}$ by $\mathrm{stab}(K_i, G_i)$.*

> **Definition 5.9 (Canonical Augmented Resolvent, p. 504).** *Suppose that $(c_1, G_1)$ and $(c_2, G_2)$ are augmented clauses where $c_1$ and $c_2$ resolve in the conventional sense. Then a resolvent of $(c_1, G_1)$ and $(c_2, G_2)$ is any augmented clause of the form $(\mathrm{resolve}(c_1, c_2), G)$ where $G \le \mathrm{stab}(c_i, H_i) \cap W_n$ for some $H_i \le G_i$ for $i = 1, 2$. The canonical resolvent of $(c_1, G_1)$ and $(c_2, G_2)$, to be denoted by $\mathrm{resolve}((c_1, G_1), (c_2, G_2))$, is the augmented clause $(\mathrm{resolve}(c_1, c_2), \mathrm{stab}(c_i, G_i) \cap W_n)$.*

*(Here each clause $c_i$ is identified with its set of literals $c_i \subseteq L_n$, and $G_1, G_2 \le W_n$ are given by finite generating sets $S_1, S_2 \subseteq W_n$.)*

We consider the following functional computational problems (in each case, inputs and outputs are given by generating sets of permutations in explicit list/action representation, of size polynomial in the domain size and number of generators):

- **`Canonical Augmented Resolution` (`CAR`):** Given $n \ge 1$, two conventionally resolvable clauses $c_1, c_2 \subseteq L_n$, and finite generating sets $S_1, S_2 \subseteq W_n$ for $G_1 = \langle S_1 \rangle$ and $G_2 = \langle S_2 \rangle$, output a finite generating set for $\mathrm{stab}(\{c_1, c_2\}, \{G_1, G_2\}) \cap W_n$.
- **`Subgroup Intersection` (`SI`):** Given a finite set $\Omega$ and finite generating sets $S_A, S_B \subseteq \mathrm{Sym}(\Omega)$ for $A = \langle S_A \rangle$ and $B = \langle S_B \rangle$, output a finite generating set for $A \cap B$.
- **`Setwise Stabilizer` (`SS`):** Given a finite set $\Omega$, a subset $S \subseteq \Omega$, and a finite generating set $S_G \subseteq \mathrm{Sym}(\Omega)$ for $G = \langle S_G \rangle$, output a finite generating set for $G_{\{S\}} := \{g \in G : S^g = S\}$.
- **`Graph Automorphism` (`Aut`):** Given a simple undirected graph $X = (V, E)$, output a finite generating set for $\mathrm{Aut}(X) \le \mathrm{Sym}(V)$.
- **`Graph Isomorphism` (`GI`):** Given two simple undirected graphs $X_1 = (V_1, E_1)$ and $X_2 = (V_2, E_2)$, decide whether $X_1 \cong X_2$.

We recall a standard elementary lemma on generating sets of symmetric and hyperoctahedral groups (used in Sections 3 and 4):

> **Lemma 1 (Small Generating Sets).** For any finite set $U$ with $|U| = k$, $\mathrm{Sym}(U)$ has a generating set of size at most $2$ computable in $O(k)$ time: $\emptyset$ for $k \le 1$, one transposition $(u_1, u_2)$ for $k = 2$, and $\{(u_1, u_2),\, (u_1, u_2, \dots, u_k)\}$ for $k \ge 3$ (where $U = \{u_1, \dots, u_k\}$). Likewise, for any subset of variables $U \subseteq X_n$ with $|U| = k$, the hyperoctahedral subgroup $W(U) \le W_n$ acting on $U \cup \neg U$ and fixing $L_n \setminus (U \cup \neg U)$ pointwise has a generating set of size at most $3$ computable in $O(n)$ time.

*Proof.* The statement for $\mathrm{Sym}(U)$ is standard (conjugating $(u_1, u_2)$ by powers of $(u_1, \dots, u_k)$ yields all adjacent transpositions $(u_j, u_{j+1})$). For $W(U)$ with $k = 0$, take $\emptyset$. For $k \ge 1$, lift the at-most-$2$ generators of $\mathrm{Sym}(U)$ into $W(U)$ by acting identically on $U$ and $\neg U$ (and fixing $L_n \setminus (U \cup \neg U)$), and adjoin the single sign-flip involution $\tau_{u_1} := (u_1, \neg u_1)$. Conjugating $\tau_{u_1}$ by elements of $\mathrm{Sym}(U)$ produces every individual sign-flip $\tau_u = (u, \neg u)$ ($u \in U$), which generate the full sign-flip normal subgroup $N \cong (\mathbb{Z}/2\mathbb{Z})^k$. Since $W(U) = N \rtimes \mathrm{Sym}(U)$, the resulting set of at most $3$ permutations generates $W(U)$. $\square$

---

## 2. Hardness: `Subgroup Intersection` $\le_p^m$ `Canonical Augmented Resolution`

**Theorem 2.** *There is a deterministic polynomial-time functional many-one reduction from `SI` to `CAR`. Specifically, any instance $(\Omega, S_A, S_B)$ maps in $O(|\Omega|(|S_A| + |S_B| + 1))$ time to a single `CAR` instance $(n, c_1, c_2, S_1, S_2)$ with $|S_1| = |S_A|$, $|S_2| = |S_B|$, non-tautological resolvable clauses $c_1, c_2$, and an isomorphism $\rho$ recovering a generating set of $A \cap B$ from any generating set of $\mathrm{stab}(\{c_1, c_2\}, \{G_1, G_2\}) \cap W_n$ in linear time.*

*Proof.*
Let $m := |\Omega|$.

- **Degenerate case $m = 0$:** Here $A = B = A \cap B = \{1\}$. Set $n := 1$, $L_1 = \{p, \neg p\}$, $c_1 := \{p\}$, $c_2 := \{\neg p\}$, and $S_1 = S_2 := \emptyset$. Then $c_1, c_2$ are non-tautological and resolve on $p$ to the empty clause, and the map $\rho$ sends every output generator to the unique permutation of $\emptyset$.

- **General case $m \ge 1$:** Identify $\Omega = \{1, \dots, m\}$, set $n := m + 1$, and write the literal set as
  $$L_{m+1} := \{p, \neg p\} \cup X \cup \neg X, \qquad X := \{x_1, \dots, x_m\},\quad \neg X := \{\neg x_1, \dots, \neg x_m\}.$$
  Define the embedding $\iota : \mathrm{Sym}(\Omega) \to W_{m+1}$ by setting, for each $\sigma \in \mathrm{Sym}(\Omega)$,
  $$p^{\iota(\sigma)} := p, \qquad (\neg p)^{\iota(\sigma)} := \neg p, \qquad x_i^{\iota(\sigma)} := x_{i^\sigma}, \qquad (\neg x_i)^{\iota(\sigma)} := \neg x_{i^\sigma} \qquad (1 \le i \le m).$$
  By inspection, $\iota(\sigma)$ preserves the negation involution on all of $L_{m+1}$ (so $\iota(\sigma) \in W_{m+1}$), and $\iota$ is an injective group homomorphism. Set
  $$S_1 := \{\iota(a) : a \in S_A\}, \qquad S_2 := \{\iota(b) : b \in S_B\}, \qquad G_1 := \langle S_1 \rangle = \iota(A), \qquad G_2 := \langle S_2 \rangle = \iota(B).$$
  Clearly $G_1, G_2 \le W_{m+1}$, $|S_1| = |S_A|$, and $|S_2| = |S_B|$.

  Using breadth-first search (or union-find) over the actions of $S_A$ and $S_B$ on $\Omega$, compute the orbit partitions of $A$ and $B$ in $O(m(|S_A| + |S_B| + 1))$ time, and choose one representative from each orbit to form nonempty subsets $R_A, R_B \subseteq \Omega$. Define the clauses
  $$c_1 := \{p\} \cup \{x_r : r \in R_A\}, \qquad c_2 := \{\neg p\} \cup \{x_r : r \in R_B\}.$$
  Check validity:
  1. Both $c_1$ and $c_2$ are **non-tautological** (neither contains both a variable and its negation, as $R_A, R_B$ contribute only positive literals from $X$).
  2. Their unique complementary literal pair is $\{p, \neg p\}$, so $c_1$ and $c_2$ **resolve conventionally** on $p$ to the nonempty non-tautological clause $\{x_r : r \in R_A \cup R_B\}$ (and $\{c_1, c_2\}$ is satisfiable, e.g., by setting $x_1 = \dots = x_m = \mathrm{true}$).
  3. Because $R_A$ meets every $A$-orbit on $\Omega$ and $\iota(A)$ fixes $p$, the $G_1$-closure is $c_1^{G_1} = \{p\} \cup X$. Symmetrically, $c_2^{G_2} = \{\neg p\} \cup X$.

  We claim the exact group equality
  $$\mathrm{stab}(\{c_1, c_2\}, \{G_1, G_2\}) \cap W_{m+1} = \iota(A \cap B).$$
  - *($\supseteq$):* For any $\sigma \in A \cap B$, we have $\iota(\sigma) \in G_1 \cap G_2 \subseteq W_{m+1}$. Choosing $g_1 = g_2 = \iota(\sigma)$ shows $\iota(\sigma) \in \mathrm{stab}(\{c_1, c_2\}, \{G_1, G_2\}) \cap W_{m+1}$.
  - *($\subseteq$):* Let $\omega \in \mathrm{stab}(\{c_1, c_2\}, \{G_1, G_2\}) \cap W_{m+1}$. By Definition 5.7, there exist $\alpha \in A$ and $\beta \in B$ such that
    $$\omega|_{\{p\} \cup X} = \iota(\alpha)|_{\{p\} \cup X} \qquad \text{and} \qquad \omega|_{\{\neg p\} \cup X} = \iota(\beta)|_{\{\neg p\} \cup X}.$$
    Evaluating at $p$ gives $p^\omega = p^{\iota(\alpha)} = p$, and negation equivariance ($\omega \in W_{m+1}$) gives $(\neg p)^\omega = \neg(p^\omega) = \neg p = (\neg p)^{\iota(\alpha)}$. For every $i \in \Omega$, evaluating both identities at $x_i$ yields
    $$x_{i^\alpha} = x_i^{\iota(\alpha)} = x_i^\omega = x_i^{\iota(\beta)} = x_{i^\beta},$$
    so $i^\alpha = i^\beta$ for all $i \in \Omega$; hence $\alpha = \beta \in A \cap B$. Finally, negation equivariance yields $(\neg x_i)^\omega = \neg(x_i^\omega) = \neg x_{i^\alpha} = (\neg x_i)^{\iota(\alpha)}$ for all $i \in \Omega$. Therefore $\omega = \iota(\alpha) \in \iota(A \cap B)$.

  Define the inverse isomorphism $\rho : \iota(\mathrm{Sym}(\Omega)) \to \mathrm{Sym}(\Omega)$ by $i^{\rho(\omega)} = j \iff x_i^\omega = x_j$. Given any finite generating set $T$ of $\mathrm{stab}(\{c_1, c_2\}, \{G_1, G_2\}) \cap W_{m+1} = \iota(A \cap B)$, since group homomorphisms send generating sets to generating sets, $\rho(T) := \{\rho(t) : t \in T\}$ is a generating set of $\rho(\iota(A \cap B)) = A \cap B$, computable in $O(m|T|)$ time. $\square$

---

## 3. Membership: `Canonical Augmented Resolution` $\le_p^m$ `Subgroup Intersection`

**Theorem 3.** *There is a deterministic polynomial-time many-one reduction from `CAR` to `SI` (making a single call to `SI` on domain $\Omega = L_n$ of size $2n$, with zero post-processing of the returned generating set). Specifically, any `CAR` instance $(n, c_1, c_2, S_1, S_2)$ maps in $O(n(|S_1| + |S_2| + 1))$ time to an `SI` instance $(L_n, \widetilde{S}_1, \widetilde{S}_2)$ with $|\widetilde{S}_i| \le |S_i| + 3$ such that $\langle \widetilde{S}_1 \rangle \cap \langle \widetilde{S}_2 \rangle = \mathrm{stab}(\{c_1, c_2\}, \{G_1, G_2\}) \cap W_n$.*

*Proof.*
Let $G_i = \langle S_i \rangle \le W_n$ for $i \in \{1, 2\}$. For each $i \in \{1, 2\}$:
1. Compute the $G_i$-closure $K_i := c_i^{G_i} \subseteq L_n$ via BFS from $c_i$ under $S_i$ in $O(n(|S_i| + 1))$ time. Note that $K_i$ is $G_i$-invariant ($K_i^{G_i} = K_i$).
2. Define the symmetrized closure
   $$T_i := K_i \cup \neg K_i \subseteq L_n, \qquad \neg K_i := \{\neg \ell : \ell \in K_i\}.$$
   Clearly $T_i$ is closed under negation, so $T_i = U_i \cup \neg U_i$ for a subset of variables $U_i \subseteq X_n$, and its complement $L_n \setminus T_i = (X_n \setminus U_i) \cup \neg(X_n \setminus U_i)$ is also closed under negation. *(This handles both cases uniformly: variables $x \in X_n$ for which only one of $x, \neg x$ lies in $K_i$, and variables for which both $x$ and $\neg x$ lie in $K_i$.)* Moreover, $T_i$ is $G_i$-invariant: for any $g \in G_i$ and $\ell \in K_i$, we have $\ell^g \in K_i \subseteq T_i$ and $(\neg \ell)^g = \neg(\ell^g) \in \neg K_i \subseteq T_i$ (as $g \in W_n$). Hence $L_n \setminus T_i$ is also $G_i$-invariant.
3. Define the truncation map $\pi_i : G_i \to W_n$ by
   $$\ell^{\pi_i(g)} := \begin{cases} \ell^g & \text{if } \ell \in T_i, \\ \ell & \text{if } \ell \in L_n \setminus T_i. \end{cases}$$
   Because $g \in W_n$ maps $T_i$ bijectively onto $T_i$ and both $T_i$ and $L_n \setminus T_i$ are negation-closed, $\pi_i(g)$ is a negation-equivariant bijection on $L_n$, so $\pi_i(g) \in W(U_i) \le W_n$. Clearly $\pi_i$ is a group homomorphism, so $\pi_i(G_i) = \langle \pi_i(s) : s \in S_i \rangle$.
4. Using Lemma 1, compute a generating set $S_{W, i}$ of size at most $3$ for $W(X_n \setminus U_i) \le W_n$ in $O(n)$ time, and set
   $$\widetilde{S}_i := \{\pi_i(s) : s \in S_i\} \cup S_{W, i}, \qquad \widetilde{G}_i := \langle \widetilde{S}_i \rangle = \pi_i(G_i) \times W(X_n \setminus U_i) \le W_n.$$
   (The product is direct because $\pi_i(G_i)$ and $W(X_n \setminus U_i)$ act on disjoint supports $T_i$ and $L_n \setminus T_i$, so they commute elementwise and intersect trivially.) Note $|\widetilde{S}_i| \le |S_i| + 3$, and computing $\widetilde{S}_i$ takes $O(n(|S_i| + 1))$ time.

We verify that
$$\widetilde{G}_i = \bigl\{\omega \in W_n : \exists g_i \in G_i,\; \omega|_{K_i} = g_i|_{K_i}\bigr\}.$$
First observe that for any $\omega, g_i \in W_n$,
$$\omega|_{K_i} = g_i|_{K_i} \iff \omega|_{T_i} = g_i|_{T_i}:$$
the reverse implication holds since $K_i \subseteq T_i$, and for the forward implication, if $\ell \in \neg K_i$ then $\neg \ell \in K_i$, so $\ell^\omega = \neg((\neg \ell)^\omega) = \neg((\neg \ell)^{g_i}) = \ell^{g_i}$ by negation equivariance.
- *($\subseteq$):* Every $\omega \in \widetilde{G}_i$ factors as $\omega = \pi_i(g_i)\tau$ with $g_i \in G_i$ and $\tau \in W(X_n \setminus U_i)$. Since $\tau$ fixes $T_i$ pointwise, $\omega|_{T_i} = \pi_i(g_i)|_{T_i} = g_i|_{T_i}$, hence $\omega|_{K_i} = g_i|_{K_i}$.
- *($\supseteq$):* Conversely, let $\omega \in W_n$ satisfy $\omega|_{K_i} = g_i|_{K_i}$ for some $g_i \in G_i$. Then $\omega|_{T_i} = g_i|_{T_i}$, so $T_i^\omega = T_i^{g_i} = T_i$ and $(L_n \setminus T_i)^\omega = L_n \setminus T_i$. Set $\tau := \pi_i(g_i)^{-1} \omega \in W_n$. For every $\ell \in T_i$, $\ell^\tau = (\ell^{\pi_i(g_i)^{-1}})^\omega = (\ell^{g_i^{-1}})^\omega = (\ell^{g_i^{-1}})^{g_i} = \ell$, so $\tau$ fixes $T_i$ pointwise and thus $\tau \in W(X_n \setminus U_i)$. Therefore $\omega = \pi_i(g_i)\tau \in \pi_i(G_i) \times W(X_n \setminus U_i) = \widetilde{G}_i$.

*(Note: this also covers the edge case $c_i = \emptyset$, where $K_i = T_i = \emptyset$, $U_i = \emptyset$, $\pi_i(G_i) = \{1\}$, and $\widetilde{G}_i = W_n$, as well as $U_i = X_n$, where $S_{W, i} = \emptyset$ and $\widetilde{G}_i = G_i$.)*

Intersecting over $i = 1, 2$ yields
$$\widetilde{G}_1 \cap \widetilde{G}_2 = \bigl\{\omega \in W_n : \forall i \in \{1, 2\},\; \exists g_i \in G_i,\; \omega|_{K_i} = g_i|_{K_i}\bigr\} = \mathrm{stab}(\{c_1, c_2\}, \{G_1, G_2\}) \cap W_n.$$
Thus any generating set returned by `SI` on $(L_n, \widetilde{S}_1, \widetilde{S}_2)$ is immediately a generating set of $\mathrm{stab}(\{c_1, c_2\}, \{G_1, G_2\}) \cap W_n$. $\square$

*(Remark: The same construction generalizes verbatim to any constant or polynomial number $k$ of clauses $(c_1, G_1), \dots, (c_k, G_k)$, reducing to $k$-way intersection $\bigcap_{i=1}^k \widetilde{G}_i$, which in turn reduces to $k - 1$ calls to binary `SI`.)*

*(Remark on `ZAP 2` vs. `ZAP 3` idle-variable convention: Theorem 3 matches `ZAP 2` Definitions 5.7 and 5.9 literally, where idle variables in $X_n \setminus (U_1 \cup U_2)$ carry an unconstrained $W(X_n \setminus (U_1 \cup U_2))$ factor. Under `ZAP 3` Procedure 4.1's support-restricted convention (fixing idle variables pointwise), replacing $W(X_n \setminus U_i)$ by $W((U_1 \cup U_2) \setminus U_i)$ yields the exact same single-call $\le_p^m$ reduction, and Theorem 2 is completely unaffected because $U_1 = U_2 = X_{m+1}$.)*

Combining Theorems 2 and 3 yields:

> **Corollary 4.** *`CAR` $\equiv_p^m$ `SI` (under deterministic polynomial-time functional many-one reductions).*

---

## 4. Corollaries: `Setwise Stabilizer`, `Graph Automorphism`, and `Graph Isomorphism`

**Corollary 5.**
1. *`Setwise Stabilizer` $\le_p^m$ `SI` $\le_p^m$ `CAR`.*
2. *`Graph Automorphism` $\le_p^m$ `SI` $\le_p^m$ `CAR`.*
3. *`Graph Isomorphism` $\le_p$ `Graph Automorphism` $\le_p$ `SI` $\le_p$ `CAR` (via a single call).*

*Proof.*
1. **Setwise Stabilizer:** Given $(\Omega, S, S_G)$ with $G = \langle S_G \rangle \le \mathrm{Sym}(\Omega)$ and $S \subseteq \Omega$, apply Lemma 1 to obtain generating sets of size at most $2$ each for $\mathrm{Sym}(S)$ and $\mathrm{Sym}(\Omega \setminus S)$ (each extended to fix the complementary set pointwise), and let $S_H$ be their union ($|S_H| \le 4$), generating $H := \mathrm{Sym}(S) \times \mathrm{Sym}(\Omega \setminus S)$. Then $H = \{g \in \mathrm{Sym}(\Omega) : S^g = S\}$, so $G \cap H = G_{\{S\}}$ verbatim. Composing with Theorem 2 yields `SS` $\le_p^m$ `CAR`.

2. **Graph Automorphism:** Given a simple graph $X = (V, E)$ with $v := |V|$:
   - If $v \le 2$, every permutation of $V$ is an automorphism of $X$ (since a simple graph on $\le 2$ vertices is either edgeless or complete), so directly output the generating set of $\mathrm{Sym}(V)$ from Lemma 1 (size at most $1$).
   - If $v \ge 3$, let $\Omega := \binom{V}{2}$ be the set of all unordered pairs of distinct vertices ($|\Omega| = \binom{v}{2}$). Define the pair-action homomorphism $\phi : \mathrm{Sym}(V) \to \mathrm{Sym}(\Omega)$ by $\{u, w\}^{\phi(\pi)} := \{u^\pi, w^\pi\}$. We verify $\phi$ is **injective** for $v \ge 3$: suppose $\pi \in \ker(\phi)$ and $u \in V$ satisfied $u^\pi = w \neq u$. Since $v \ge 3$, pick $z \in V \setminus \{u, w\}$. Then $\{u, z\} = \{u, z\}^{\phi(\pi)} = \{w, z^\pi\}$, forcing $w \in \{u, z\}$, a contradiction.

     Let $S_A := \phi(S_{\mathrm{Sym}(V)})$ (size $2$ by Lemma 1), generating $A := \phi(\mathrm{Sym}(V))$, and let $S_B$ be the union of the generating sets (Lemma 1, $|S_B| \le 4$) for $\mathrm{Sym}(E)$ and $\mathrm{Sym}(\Omega \setminus E)$, generating $B := \mathrm{Sym}(E) \times \mathrm{Sym}(\Omega \setminus E)$. Then $\alpha \in A \cap B$ iff $\alpha = \phi(\pi)$ for a unique $\pi \in \mathrm{Sym}(V)$ satisfying $E^{\phi(\pi)} = E$, i.e., $\pi \in \mathrm{Aut}(X)$. Hence $A \cap B = \phi(\mathrm{Aut}(X))$.

     Moreover, $\phi^{-1}$ is computable in $O(v)$ time per generator: given $\alpha = \phi(\pi) \in A \cap B$ and any $u \in V$, since $v \ge 3$ pick two distinct vertices $w_1, w_2 \in V \setminus \{u\}$; then
     $$\{u, w_1\}^\alpha \cap \{u, w_2\}^\alpha = \{u^\pi, w_1^\pi\} \cap \{u^\pi, w_2^\pi\} = \{u^\pi\}$$
     (as $w_1^\pi \neq w_2^\pi$). Thus applying $\phi^{-1}$ to any generating set of $A \cap B$ recovers a generating set of $\mathrm{Aut}(X)$ in polynomial time. Composing with Theorem 2 yields `Aut` $\le_p^m$ `CAR`.

3. **Graph Isomorphism:** Given two simple graphs $X_1 = (V_1, E_1)$ and $X_2 = (V_2, E_2)$ (relabeling if needed so $V_1 \cap V_2 = \emptyset$):
   - If $|V_1| \neq |V_2|$, output `NO`.
   - If $|V_1| = |V_2| \le 1$, output `YES`.
   - Otherwise $|V_1| = |V_2| = v \ge 2$. Test connectivity of $X_1$ and $X_2$ by BFS in $O(v + |E_1| + |E_2|)$ time:
     - If one of $X_1, X_2$ is connected and the other is disconnected, output `NO`.
     - If both are connected, set $(Y_1, Y_2) := (X_1, X_2)$.
     - If both are disconnected, pass to their complements $(Y_1, Y_2) := (\overline{X_1}, \overline{X_2})$ on $V_1, V_2$ (where $E(\overline{X_i}) = \binom{V_i}{2} \setminus E_i$). Clearly $X_1 \cong X_2 \iff \overline{X_1} \cong \overline{X_2}$. To verify that $\overline{X_i}$ is connected: take any two distinct vertices $u, w \in V_i$; if $uw \notin E_i$ then $uw \in E(\overline{X_i})$, while if $uw \in E_i$ then $u$ and $w$ lie in the same component of $X_i$, so picking any vertex $z \in V_i$ in a different component (which exists because $X_i$ is disconnected) yields $uz, wz \notin E_i$, hence the path $u - z - w$ in $\overline{X_i}$.

   Form the disjoint union $Y := Y_1 \sqcup Y_2$ on vertex set $V_1 \sqcup V_2$ (size $2v \ge 4$). Query `Aut` (equivalently `SI` or `CAR` via part 2) once to obtain a generating set $T$ of $\mathrm{Aut}(Y)$, and output `YES` iff there exists $\pi \in T$ and $u \in V_1$ with $u^\pi \in V_2$.

   *Correctness:* Since $Y_1$ and $Y_2$ are the exact connected components of $Y$, every $\pi \in \mathrm{Aut}(Y)$ permutes $\{V_1, V_2\}$: either $V_1^\pi = V_1$ (and $V_2^\pi = V_2$), or $V_1^\pi = V_2$ (and $V_2^\pi = V_1$). The stabilizer $H := \{\pi \in \mathrm{Aut}(Y) : V_1^\pi = V_1\}$ is a subgroup of $\mathrm{Aut}(Y)$. Therefore $\mathrm{Aut}(Y) = H$ iff $T \subseteq H$, i.e., iff no generator $\pi \in T$ maps any vertex of $V_1$ into $V_2$. Consequently, some $\pi \in T$ maps a vertex of $V_1$ into $V_2$ iff $\mathrm{Aut}(Y)$ contains an automorphism swapping $V_1$ and $V_2$, which holds iff $Y_1 \cong Y_2$, iff $X_1 \cong X_2$. $\square$

*(Remark on necessity of the connected-complement step: without it, the disjoint-union test fails on disconnected pairs such as $X_1 = K_2 \sqcup P_3$ and $X_2 = K_2 \sqcup K_3$, where swapping the two $K_2$ components lies in $\mathrm{Aut}(X_1 \sqcup X_2)$ even though $X_1 \not\cong X_2$. Passing to $\overline{X_1}, \overline{X_2}$ makes both graphs connected and non-isomorphic, eliminating spurious component swaps.)*

---

## 5. Summary

By Theorems 2 and 3 and Corollary 5, computing a generating set for the canonical augmented resolvent group in `ZAP 2` (`resolve((c_1, G_1), (c_2, G_2))` for arbitrary $G_1, G_2 \le W_n$) is deterministically polynomial-time equivalent to `Subgroup Intersection`, and therefore cannot run in polynomial time in the number of generators unless `Subgroup Intersection`, `Setwise Stabilizer`, `Graph Automorphism`, and `Graph Isomorphism` all lie in $\mathsf{P}$. Conversely, any polynomial-time algorithm for `Subgroup Intersection` immediately yields a polynomial-time algorithm for canonical augmented resolution via a single call (Theorem 3).

- **Mechanical verification:** [verify.py](verify.py) (strict integer-only arithmetic, zero floats) checks Lemma 1, Theorem 2 (including full $W_1$–$W_4$ and a negative control outside $W_3$), Theorem 3 (including dual-literal closures, empty clauses, and full $U_i = X_n$), and Corollary 5 (`SS`, `Aut` for $v = 0\text{–}5$, and connected-complement `GI` including the $K_2 \sqcup P_3$ vs. $K_2 \sqcup K_3$ negative control).
