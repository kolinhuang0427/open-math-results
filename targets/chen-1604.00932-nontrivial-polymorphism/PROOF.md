# $\mathsf{NEXP}$-Completeness of Deciding Non-Trivial and Non-Essentially-Unary Polymorphisms (Chen–Larose 2016)

## 1. Exact Primary-Source Statements and Main Results

### 1.1 Primary Source (Verbatim Quotation)

From **Hubie Chen and Benoît Larose**, *"Asking the metaquestions in constraint tractability"*, `arXiv:1604.00932v2` (`metaquestion-paper.tex`, Section 8 *"Open issues"*, lines 2161–2186; published in *ACM Transactions on Computation Theory* **9**(3), Article 13, 2017, DOI `10.1145/3134757`):

> "Let us here say that a polymorphism is non-trivial if it is not a projection. What is the complexity of deciding if a given structure has a non-trivial polymorphism? The following observations can be made.
>
> **Lemma.** It is decidable to determine if a structure has a non-trivial idempotent polymorphism.
>
> *Proof.* Let $\mathbb{H}$ be a finite structure. We show that if it admits a non-trivial idempotent polymorphism, it has one of arity at most $\max(3,|H|)$. Let $f$ be such a polymorphism with minimal arity. Then if we identify any two variables, we obtain a projection. By Swierczkowski's lemma, if $f$ has arity 4 or more, then in fact, there exists a unique $i$ such that $f$ projects onto the $i$-th coordinate when we apply it to a tuple containing a repetition. In particular, if the arity is greater than $|H|$, $f$ is a projection, a contradiction.
>
> Observe that this lemma implies the decidability of determining presence of a non-trivial polymorphism: one can first check for a non-trivial polymorphism of arity $1$; if there is none, then every polymorphism is idempotent, and one can then invoke the algorithm of this lemma.
>
> Relatedly, one can inquire about the complexity of deciding if a given structure has a polymorphism that is not essentially unary."

As specified in the same paper (§8, lines 2187–2189), finite relational structures $\mathbb{H} = (H; R_1, \dots, R_s)$ are given in the *explicit representation*, where the domain $H$ and each relation $R_j \subseteq H^{r_j}$ are listed explicitly by tuples.

### 1.2 Main Theorem and Corollary

**Theorem 1 ($\mathsf{NEXP}$-Completeness for Explicit Relational Structures, Even Binary).**
*Given an explicitly represented finite relational structure $\mathbb{H} = (H; R_1, \dots, R_s)$, each of the following four decision problems is **$\mathsf{NEXP}$-complete** under deterministic polynomial-time Karp reductions, **even when every relation $R_j$ is binary (arity $2$)**:*
1. *(**Q1**, `HasNonTrivialPolymorphism`): Does $\mathbb{H}$ admit a polymorphism that is not a projection?*
2. *(**Q1'**, `HasNonTrivialIdempotentPolymorphism`): Does $\mathbb{H}$ admit an idempotent polymorphism that is not a projection?*
3. *(**Q2**, `NotEssentiallyUnary`): Does $\mathbb{H}$ admit a polymorphism that is not essentially unary (depends on at least two coordinates)?*
4. *(**Q3**, `HasNonTrivialSemiprojection`): Does $\mathbb{H}$ admit a non-trivial semiprojection polymorphism (of arity $\ge 3$)?*

**Corollary 2 (Linear Tightness of the Arity Bound for Explicit Binary Structures).**
*There exists a polynomial-time constructible infinite family $\{\mathbb{H}_m\}_{m \ge 1}$ of binary relational structures on $n_m = |H_m| = 4m + 5$ elements (each having $O(n_m^4)$ total tuples) such that $\mathbb{H}_m$ admits a non-trivial polymorphism (and a non-essentially-unary polymorphism), yet every polymorphism of $\mathbb{H}_m$ of arity strictly less than $k_m := 2m + 3 = \frac{1}{2}n_m + \frac{1}{2}$ is a projection. Thus Chen–Larose's arity bound $\max(3, |H|)$ is asymptotically tight up to a constant factor even for explicitly represented polynomial-size binary structures.*

**Scope and Related Open Questions (What Is Not Claimed).**
Theorem 1 settles the exact complexity of all open questions posed in Chen–Larose (`arXiv:1604.00932v2` §8, lines 2161–2186) for general explicitly represented relational structures (and even for binary signatures). Our reduction uses $O(|H|^4)$ distinct binary relations; the restricted complexity when the signature consists of a *single* binary relation (a single digraph, e.g., Kunos–Larose–Pazmiño Pullas `arXiv:2407.18167v1` §6 Problem 3 on recognizing Słupecki/idempotent-trivial reflexive digraphs) or a fixed finite signature of $O(1)$ relations is not settled here and remains open.

---

## 2. Preliminaries and Self-Contained $\mathsf{NEXP}$ Upper Bound

### 2.1 Definitions

Let $H$ be a finite nonempty set with $n := |H|$. A *finite relational structure* $\mathbb{H} = (H; R_1, \dots, R_s)$ consists of a domain $H$ and finitely many relations $R_j \subseteq H^{r_j}$ ($r_j \ge 1$). In the *explicit representation*, $\mathbb{H}$ is encoded by listing $H$ and listing all tuples of each $R_j$; thus the encoding length $N = \|\mathbb{H}\|$ satisfies $n \le N$, $s \le N$, $|R_j| \le N$, and $r_j \le N$ for every $j \in \{1, \dots, s\}$.

An operation $f : H^k \to H$ ($k \ge 1$) *preserves* an $r$-ary relation $R \subseteq H^r$ (and is a *$k$-ary polymorphism* of $\mathbb{H}$ if it preserves every $R_j$) if for every $r \times k$ matrix $M = (a_{p,q})_{1 \le p \le r,\, 1 \le q \le k}$ whose columns $(a_{1,q}, \dots, a_{r,q}) \in R$ ($1 \le q \le k$), the row-wise image tuple
$$\big(f(a_{1,1}, \dots, a_{1,k}),\; \dots,\; f(a_{r,1}, \dots, a_{r,k})\big)$$
belongs to $R$. Denote by $\mathrm{Pol}_k(\mathbb{H})$ the set of all $k$-ary polymorphisms of $\mathbb{H}$, and $\mathrm{Pol}(\mathbb{H}) := \bigcup_{k \ge 1} \mathrm{Pol}_k(\mathbb{H})$.

- $f : H^k \to H$ is *idempotent* if $f(x, \dots, x) = x$ for all $x \in H$.
- $f : H^k \to H$ is the *$i$-th projection* $\pi_i^{(k)}$ ($1 \le i \le k$) if $f(x_1, \dots, x_k) = x_i$ for all $(x_1, \dots, x_k) \in H^k$; $f$ is *non-trivial* if it is not a projection.
- Coordinate $i \in \{1, \dots, k\}$ is *essential* in $f : H^k \to H$ if there exist $\mathbf{x}, \mathbf{y} \in H^k$ differing only at coordinate $i$ such that $f(\mathbf{x}) \ne f(\mathbf{y})$. The operation $f$ is *essentially at most unary* (or *essentially unary*) if it has at most one essential coordinate — equivalently, there exist $p \in \{1, \dots, k\}$ and a unary map $u : H \to H$ such that $f(x_1, \dots, x_k) = u(x_p)$ for all $(x_1, \dots, x_k) \in H^k$.
- For $k \ge 1$, write $H^{\underline{k}} := \{(x_1, \dots, x_k) \in H^k : x_a \ne x_b \text{ for all } 1 \le a < b \le k\}$ for the set of *injective* $k$-tuples, and $H^k_= := H^k \setminus H^{\underline{k}}$ for the set of *non-injective* $k$-tuples (tuples with a repetition).
- For $k \ge 3$, $f : H^k \to H$ is a *$k$-ary semiprojection* (onto coordinate $i$) if $f(x_1, \dots, x_k) = x_i$ for every $(x_1, \dots, x_k) \in H^k_=$.
- For $1 \le i \ne j \le k$, the *variable-identification minor* $f_{i \leftarrow j} : H^{k-1} \to H$ is the $(k-1)$-ary operation obtained by identifying coordinates $i$ and $j$ of $f$ (restricting $f$ to the hyperplane $H_{ij} := \{\mathbf{x} \in H^k : x_i = x_j\}$). Notice that if $f \in \mathrm{Pol}_k(\mathbb{H})$, then every $f_{i \leftarrow j}$ (and every operation obtained by permuting coordinates or dropping an inessential coordinate) also belongs to $\mathrm{Pol}(\mathbb{H})$.

### 2.2 Self-Contained Generalized Świerczkowski / Couceiro–Lehtonen Lemma

To establish $\mathsf{NEXP}$ membership of Q2 (`NotEssentiallyUnary`) even for non-cores with non-trivial unary polymorphisms — as well as Q1, Q1', and Q3 — we give a complete self-contained proof of the generalized Świerczkowski lemma (Świerczkowski 1960; Willard 1996, Lemma 1.2; Couceiro–Lehtonen 2009, `arXiv:0712.1753v2`, Theorem 3).

**Lemma 1 (Generalized Świerczkowski Lemma).**
*Let $A$ be a finite set with $|A| \ge 2$, let $k \ge 4$, and let $f : A^k \to A$ be a $k$-ary operation such that every variable-identification minor $f_{i \leftarrow j}$ ($1 \le i \ne j \le k$) is essentially at most unary. Let $u(a) := f(a, \dots, a)$ be the diagonal of $f$. Then there exists a coordinate $p \in \{1, \dots, k\}$ such that*
$$f(x_1, \dots, x_k) = u(x_p) \qquad \text{for every } (x_1, \dots, x_k) \in A^k_=.$$
*In particular: (i) if $f$ is idempotent, then $u = \mathrm{id}_A$ and $f$ is a $k$-ary semiprojection onto coordinate $p$; (ii) if $k > |A|$, then $A^k_= = A^k$, so $f$ is essentially at most unary.*

**Proof.**
Write $[k] := \{1, \dots, k\}$, and for each unordered pair $e = \{i, j\} \in \binom{[k]}{2}$ let $H_e := \{\mathbf{x} \in A^k : x_i = x_j\}$.

*Case 1: $u$ is constant, say $u(a) = c$ for all $a \in A$.*
For any $e = \{i, j\} \in \binom{[k]}{2}$, since $f|_{H_e}$ is essentially at most unary, there exist $r \in [k]$ and $v : A \to A$ with $f(\mathbf{x}) = v(x_r)$ for all $\mathbf{x} \in H_e$. Evaluating at the constant tuple $(a, \dots, a) \in H_e$ gives $v(a) = u(a) = c$ for all $a \in A$. Thus $f(\mathbf{x}) = c = u(x_1)$ on every $H_e$, hence on $A^k_= = \bigcup_e H_e$.

*Case 2: $u$ is nonconstant; fix $a, b \in A$ with $u(a) \ne u(b)$.*
For each $e = \{i, j\} \in \binom{[k]}{2}$, $f|_{H_e}$ is essentially at most unary, so $f(\mathbf{x}) = v(x_r)$ on $H_e$ for some $r \in [k]$ and $v : A \to A$. Evaluating on $(x, \dots, x) \in H_e$ forces $v = u$. Define the *owner* of $e = \{i, j\}$ by
$$\operatorname{own}(e) := \begin{cases} \{i, j\} & \text{if } f(\mathbf{x}) = u(x_i) = u(x_j) \text{ on } H_e, \\ \{r\} & \text{if } f(\mathbf{x}) = u(x_r) \text{ on } H_e \text{ for some } r \in [k] \setminus \{i, j\}. \end{cases}$$
To check uniqueness of $\operatorname{own}(e)$, suppose $r_1, r_2 \in [k]$ both satisfy $f(\mathbf{x}) = u(x_{r_1}) = u(x_{r_2})$ on $H_e$. If $\{r_1, r_2\} \ne \{i, j\}$ and $r_1 \ne r_2$, then we can pick $\mathbf{x} \in H_e$ with $x_{r_1} = a$ and $x_{r_2} = b$, yielding $u(a) = u(b)$, a contradiction.

Now let $e_1, e_2 \in \binom{[k]}{2}$ be any two distinct pairs, and consider the graph $G(e_1, e_2) := ([k], \{e_1, e_2\})$. For any $r_1 \in \operatorname{own}(e_1)$ and $r_2 \in \operatorname{own}(e_2)$, we have $u(x_{r_1}) = f(\mathbf{x}) = u(x_{r_2})$ for all $\mathbf{x} \in H_{e_1} \cap H_{e_2}$. If $r_1$ and $r_2$ lay in different connected components of $G(e_1, e_2)$, assigning $a$ to $r_1$'s component and $b$ to all other vertices would give $\mathbf{x} \in H_{e_1} \cap H_{e_2}$ with $u(a) = u(b)$, a contradiction. Hence $\operatorname{own}(e_1) \cup \operatorname{own}(e_2)$ is contained in a single connected component of $G(e_1, e_2)$. This yields two properties:
- **(P1) Disjoint pairs ($e_1 \cap e_2 = \emptyset$):** The connected components of $G(e_1, e_2)$ are $e_1$, $e_2$, and singletons $\{t\}$ ($t \notin e_1 \cup e_2$). Since $\operatorname{own}(e_1)$ is either $e_1$ or a singleton $\{r\}$ ($r \notin e_1$), and $\operatorname{own}(e_2)$ is either $e_2$ or a singleton $\{r'\}$ ($r' \notin e_2$), lying in the same component forces $\operatorname{own}(e_1) \cap \operatorname{own}(e_2) \ne \emptyset$ (indeed, either $\operatorname{own}(e_1) = \operatorname{own}(e_2) = \{r\}$ for some $r \notin e_1 \cup e_2$, or one equals $e_1$ and the other is a singleton inside $e_1$, or vice versa).
- **(P2) Overlapping pairs ($e_1 = \{i, j\}$, $e_2 = \{i, s\}$, $j \ne s$):** The connected components of $G(e_1, e_2)$ are $\{i, j, s\}$ and singletons $\{t\}$ ($t \notin \{i, j, s\}$). In particular, if $\operatorname{own}(e_1) = \{p\}$ with $p \notin \{i, j, s\}$, then $\{p\}$ is a singleton component, forcing $\operatorname{own}(e_2) = \{p\}$.

Because $k \ge 4$, there exist disjoint pairs $\{1, 2\}$ and $\{3, 4\}$. By (P1), we cannot have both $\operatorname{own}(\{1, 2\}) = \{1, 2\}$ and $\operatorname{own}(\{3, 4\}) = \{3, 4\}$. Hence at least one pair $e_0 = \{i, j\} \in \binom{[k]}{2}$ has a singleton owner $\operatorname{own}(e_0) = \{p\}$ with $p \notin \{i, j\}$. We verify $p \in \operatorname{own}(e)$ for every $e \in \binom{[k]}{2}$:
1. If $e = e_0$: $\operatorname{own}(e_0) = \{p\}$.
2. If $p \notin e$ and $e \cap e_0 = \emptyset$: by (P1) on $e_0$ and $e$, $\operatorname{own}(e) \cap \{p\} \ne \emptyset$, so $\operatorname{own}(e) = \{p\}$.
3. If $p \notin e$ and $|e \cap e_0| = 1$ (say $e = \{i, s\}$ with $s \notin \{i, j, p\}$): by (P2) on $e_0 = \{i, j\}$ and $e = \{i, s\}$, $\operatorname{own}(e) = \{p\}$.
4. If $p \in e$ and $e = \{p, s\}$ with $s \notin \{i, j\}$: $e$ is disjoint from $e_0$, so by (P1), $p \in \operatorname{own}(e)$, hence $\operatorname{own}(e) = \{p, s\}$.
5. If $p \in e$ and $e = \{p, i\}$ (symmetrically $\{p, j\}$): since $k \ge 4$, pick $t \in [k] \setminus \{i, j, p\}$. By (3), $\operatorname{own}(\{j, t\}) = \{p\}$. Since $\{p, i\}$ is disjoint from $\{j, t\}$, (P1) gives $p \in \operatorname{own}(\{p, i\})$, hence $\operatorname{own}(\{p, i\}) = \{p, i\}$.

Thus $p \in \operatorname{own}(e)$ for every $e \in \binom{[k]}{2}$. On each $H_e$, whether $\operatorname{own}(e) = \{p\}$ or $\operatorname{own}(e) = e \ni p$, we have $f(\mathbf{x}) = u(x_p)$. Since $A^k_= = \bigcup_e H_e$, $f(\mathbf{x}) = u(x_p)$ on all of $A^k_=$. $\square$

### 2.3 Universal Arity Cap and $\mathsf{NEXP}$ Membership

**Corollary 2.1 (Arity Cap $\max(3, |H|)$ for All Four Problems).**
*Let $\mathbb{H} = (H; R_1, \dots, R_s)$ be any finite relational structure with $|H| \ge 2$, and set $K := \max(3, |H|)$.*
1. *$\mathbb{H}$ admits a non-trivial polymorphism iff it admits one of arity $k \in \{1, \dots, K\}$.*
2. *$\mathbb{H}$ admits a non-trivial idempotent polymorphism iff it admits one of arity $k \in \{2, \dots, K\}$.*
3. *$\mathbb{H}$ admits a non-essentially-unary polymorphism iff it admits one of arity $k \in \{2, \dots, K\}$.*
4. *$\mathbb{H}$ admits a non-trivial semiprojection polymorphism (of arity $\ge 3$) iff it admits one of arity $k \in \{3, \dots, K\}$.*

**Proof.**
(4) If $f : H^k \to H$ is a semiprojection of arity $k > |H|$, then $H^k_= = H^k$, so $f$ is a projection.
(2) Let $f \in \mathrm{Pol}_k(\mathbb{H})$ be a non-trivial idempotent polymorphism of minimum arity $k \ge 2$. Every variable-identification minor $f_{i \leftarrow j}$ is an idempotent $(k-1)$-ary polymorphism, hence by minimality of $k$ a projection (so essentially unary). If $k > K \ge 3$, then $k \ge 4$ and $k > |H|$, so Lemma 1(i)–(ii) forces $f$ to be a projection, a contradiction.
(1) If $\mathbb{H}$ has a non-trivial unary polymorphism ($k = 1 \le K$), done. Otherwise $\mathrm{Pol}_1(\mathbb{H}) = \{\mathrm{id}_H\}$, so every polymorphism $f \in \mathrm{Pol}(\mathbb{H})$ has diagonal $u \in \mathrm{Pol}_1(\mathbb{H}) = \{\mathrm{id}_H\}$, i.e., is idempotent, and (2) applies.
(3) Let $f \in \mathrm{Pol}_k(\mathbb{H})$ be a non-essentially-unary polymorphism of minimum arity $k \ge 2$. Every minor $f_{i \leftarrow j}$ has arity $k - 1$, hence by minimality of $k$ is essentially at most unary. If $k > K \ge 3$, then $k \ge 4$ and $k > |H|$, so Lemma 1(ii) forces $f$ to be essentially at most unary, a contradiction. $\square$

*(Edge case $|H| = 1$: every operation on a 1-element set is a projection and essentially unary, so all four problems trivially answer NO in $O(1)$ time.)*

**Proposition 2.2 ($\mathsf{NEXP}$ Upper Bound).**
*All four decision problems Q1, Q1', Q2, and Q3 belong to $\mathsf{NEXP}$.*

**Proof.**
Let $N = \|\mathbb{H}\|$ be the explicit input length, with $n = |H| \le N$, $s \le N$, and each $R_j \subseteq H^{r_j}$ having $|R_j| \le N$ and $r_j \le N$. If $n \le 1$, reject immediately. Otherwise, by Corollary 2.1, a nondeterministic Turing machine guesses an arity $k \in \{1, \dots, \max(3, n)\}$ (restricted to $k \ge 2$ for Q1'/Q2 and $k \ge 3$ for Q3) and guesses the full truth table of an operation $f : H^k \to H$, consisting of $n^k \le N^{\max(3, N)} = 2^{O(N \log N)}$ entries of $O(\log N)$ bits each. It then verifies deterministically:
1. *Preservation of each $R_j$:* Enumerate all $|R_j|^k \le N^{\max(3, N)}$ $k$-tuples of columns from $R_j$, evaluate $f$ on each of the $r_j \le N$ rows via truth-table lookup, and check membership of the resulting $r_j$-tuple in $R_j$. Across all $s \le N$ relations, this takes time $O(s \cdot N^k \cdot \operatorname{poly}(N)) = 2^{O(N \log N)}$.
2. *Problem-specific property:*
   - For Q1: verify for every $i \in \{1, \dots, k\}$ that $\exists \mathbf{x} \in H^k$ with $f(\mathbf{x}) \ne x_i$; time $O(k \cdot n^k \log n)$.
   - For Q1': additionally verify $f(a, \dots, a) = a$ for all $a \in H$; time $O(n \log n)$.
   - For Q2: verify for every $i \in \{1, \dots, k\}$ that $f$ does not depend solely on coordinate $i$ (equivalently, $\exists \mathbf{x}, \mathbf{y} \in H^k$ with $x_i = y_i$ and $f(\mathbf{x}) \ne f(\mathbf{y})$, checked in $O(k \cdot n^k \log n)$ time by scanning all tuples grouped by $x_i$).
   - For Q3: guess $i \in \{1, \dots, k\}$, verify $f(\mathbf{x}) = x_i$ for all $\mathbf{x} \in H^k_=$, and verify $\exists \mathbf{x} \in H^{\underline{k}}$ with $f(\mathbf{x}) \ne x_i$; time $O(k \cdot n^k \log n)$.

Total nondeterministic running time is $2^{O(N \log N)} \subseteq \mathsf{NTIME}(2^{O(N^2)}) \subseteq \mathsf{NEXP}$. $\square$

---

## 3. Binary Low-Arity Projective Gadget $B_0(4)$

Consider the $4$-vertex, $6$-edge directed graph $B_0(4)$ on $\{0, 1, 2, 3\}$ defined by
$$B_0(4) := \big\{(0, 1),\, (1, 2),\, (2, 3),\, (3, 0),\, (0, 2),\, (2, 1)\big\}.$$
Its out- and in-neighborhoods are:
$$N^+(0) = \{1, 2\},\quad N^+(1) = \{2\},\quad N^+(2) = \{1, 3\},\quad N^+(3) = \{0\},$$
$$N^-(0) = \{3\},\quad N^-(1) = \{0, 2\},\quad N^-(2) = \{0, 1\},\quad N^-(3) = \{2\}.$$
Notice that $B_0(4)$ is loopless (no $(x, x) \in B_0(4)$), has a unique directed $2$-cycle $\{1, 2\}$ (since $(1, 2), (2, 1) \in B_0(4)$ and no other reverse edge pair exists), and is *neighborhood-separated*: for all distinct $x, y \in \{0, 1, 2, 3\}$, either $N^+(x) \not\subseteq N^+(y)$ or $N^-(x) \not\subseteq N^-(y)$.

**Lemma 2 (Exact Low-Arity Rigidity of $B_0(4)$).**
*The digraph $(\{0, 1, 2, 3\}; B_0(4))$ satisfies:*
$$\mathrm{Pol}_1(B_0(4)) = \{\mathrm{id}\}, \qquad \mathrm{Pol}_2(B_0(4)) = \{\pi_1^{(2)}, \pi_2^{(2)}\}, \qquad \mathrm{Pol}_3(B_0(4)) = \{\pi_1^{(3)}, \pi_2^{(3)}, \pi_3^{(3)}\}.$$

**Proof.**
**Arity $k = 1$:** Let $h \in \mathrm{Pol}_1(B_0(4))$. Since $(1, 2), (2, 1) \in B_0(4)$ and $B_0(4)$ is loopless with unique $2$-cycle $\{1, 2\}$, we have $\{h(1), h(2)\} = \{1, 2\}$. Now $0 \in N^-(1) \cap N^-(2)$, so $h(0) \in N^-(h(1)) \cap N^-(h(2)) = N^-(1) \cap N^-(2) = \{0\}$, giving $h(0) = 0$. Since $(3, 0) \in B_0(4)$ and $N^-(0) = \{3\}$, we get $h(3) = 3$. Since $(2, 3) \in B_0(4)$ and $N^-(3) = \{2\}$, we get $h(2) = 2$, hence $h(1) = 1$. Thus $h = \mathrm{id}$.

**Arity $k = 2$:** Let $f \in \mathrm{Pol}_2(B_0(4))$. Since $\mathrm{Pol}_1(B_0(4)) = \{\mathrm{id}\}$, $f$ is idempotent ($f(x, x) = x$).
Apply $f$ to the $2 \times 2$ matrices with columns $(1, 2), (2, 1) \in B_0(4)$ and $(2, 1), (1, 2) \in B_0(4)$: both $(f(1, 2), f(2, 1))$ and $(f(2, 1), f(1, 2))$ belong to $B_0(4)$, so $\{f(1, 2), f(2, 1)\} = \{1, 2\}$. By symmetry between the two coordinates, assume without loss of generality that $f(1, 2) = 1$ and $f(2, 1) = 2$; we prove $f = \pi_1^{(2)}$ in six short steps:
1. **$f(2, 3) = 2$:** Columns $(1, 2), (2, 3)$ give $(f(1, 2), f(2, 3)) = (1, f(2, 3)) \in B_0(4) \implies f(2, 3) \in N^+(1) = \{2\}$.
2. **$f(0, 1) = 0$ and $f(0, 2) = 0$:** Columns $(0, 1), (1, 2)$ give $(f(0, 1), 1) \in B_0(4) \implies f(0, 1) \in \{0, 2\}$, while columns $(0, 2), (1, 2)$ give $(f(0, 1), 2) \in B_0(4) \implies f(0, 1) \in \{0, 1\}$, hence $f(0, 1) = 0$. Similarly, columns $(0, 1), (2, 1)$ give $(f(0, 2), 1) \in B_0(4) \implies f(0, 2) \in \{0, 2\}$, while columns $(0, 2), (2, 1)$ give $(f(0, 2), 2) \in B_0(4) \implies f(0, 2) \in \{0, 1\}$, hence $f(0, 2) = 0$.
3. **Row $3$ ($f(3, y) = 3$ for all $y$):** Already $f(3, 3) = 3$. Columns $(3, 0), (0, 1)$ give $(f(3, 0), f(0, 1)) = (f(3, 0), 0) \in B_0(4) \implies f(3, 0) \in N^-(0) = \{3\}$; columns $(3, 0), (1, 2)$ give $(f(3, 1), f(0, 2)) = (f(3, 1), 0) \in B_0(4) \implies f(3, 1) = 3$; columns $(3, 0), (2, 1)$ give $(f(3, 2), f(0, 1)) = (f(3, 2), 0) \in B_0(4) \implies f(3, 2) = 3$.
4. **Row $0$ ($f(0, y) = 0$ for all $y$):** Already $f(0, 0) = f(0, 1) = f(0, 2) = 0$. Columns $(3, 0), (2, 3)$ give $(f(3, 2), f(0, 3)) = (3, f(0, 3)) \in B_0(4) \implies f(0, 3) \in N^+(3) = \{0\}$.
5. **Row $2$ ($f(2, y) = 2$ for all $y$):** Already $f(2, 1) = f(2, 2) = f(2, 3) = 2$. Columns $(2, 3), (0, 1)$ give $(f(2, 0), f(3, 1)) = (f(2, 0), 3) \in B_0(4) \implies f(2, 0) \in N^-(3) = \{2\}$.
6. **Row $1$ ($f(1, y) = 1$ for all $y$):** Already $f(1, 1) = f(1, 2) = 1$. For each $y \in \{0, 3\}$, pick $(y^-, y), (y, y^+) \in B_0(4)$ (for $y = 0$: $(3, 0), (0, 1)$; for $y = 3$: $(2, 3), (3, 0)$). Columns $(0, 1), (y^-, y)$ give $(0, f(1, y)) \in B_0(4) \implies f(1, y) \in N^+(0) = \{1, 2\}$, while columns $(1, 2), (y, y^+)$ give $(f(1, y), 2) \in B_0(4) \implies f(1, y) \in N^-(2) = \{0, 1\}$; intersecting yields $f(1, y) = 1$.

Thus $f = \pi_1^{(2)}$.

**Arity $k = 3$:** Let $f \in \mathrm{Pol}_3(B_0(4))$. Every variable-identification minor $f(x, x, y)$, $f(x, y, x)$, $f(y, x, x)$ belongs to $\mathrm{Pol}_2(B_0(4)) = \{\pi_1^{(2)}, \pi_2^{(2)}\}$. Hence the triple $(f(x, x, y), f(x, y, x), f(y, x, x))$ is one of the $8$ triples over $\{x, y\}$, falling into $4$ symmetry classes (up to permuting coordinates):
1. *Minority $(y, y, y)$ or Maltsev $(y, x, y)$:* Apply $f$ to the $2 \times 3$ matrix with columns $(0, 1), (2, 1), (2, 3) \in B_0(4)$. Row 1 is $(0, 2, 2)$ (form $(y, x, x)$ with $y = 0, x = 2$), which maps to $y = 0$ under both Minority $(y, y, y)$ and Maltsev $(y, x, y)$; Row 2 is $(1, 1, 3)$ (form $(x, x, y)$ with $x = 1, y = 3$), which maps to $y = 3$ under both Minority $(y, y, y)$ and Maltsev $(y, x, y)$. This yields $(0, 3) \notin B_0(4)$, a contradiction.
2. *Majority $(x, x, x)$:* Consider $v := f(0, 1, 2)$.
   - Columns $(0, 1), (1, 2), (2, 1) \in B_0(4)$ have Row 1 $= (0, 1, 2)$ and Row 2 $= (1, 2, 1) \mapsto 1$, giving $(v, 1) \in B_0(4) \implies v \in N^-(1) = \{0, 2\}$.
   - Columns $(0, 2), (1, 2), (2, 3) \in B_0(4)$ have Row 1 $= (0, 1, 2)$ and Row 2 $= (2, 2, 3) \mapsto 2$, giving $(v, 2) \in B_0(4) \implies v \in N^-(2) = \{0, 1\}$.
   - Columns $(3, 0), (0, 1), (0, 2) \in B_0(4)$ have Row 1 $= (3, 0, 0) \mapsto 0$ and Row 2 $= (0, 1, 2)$, giving $(0, v) \in B_0(4) \implies v \in N^+(0) = \{1, 2\}$.
   - Thus $v \in \{0, 2\} \cap \{0, 1\} \cap \{1, 2\} = \emptyset$, a contradiction.
3. *Semiprojection onto coordinate $1$: $(x, x, y)$* (i.e., $f(x_1, x_2, x_3) = x_1$ on every non-injective triple).
   For any injective triple $(a, b, c) \in \{0, 1, 2, 3\}^{\underline{3}}$:
   - Whenever there exist $w \in N^+(a)$, $w_b \in N^+(b)$, $w_c \in N^+(c)$ with $|\{w, w_b, w_c\}| \le 2$, the matrix with columns $(a, w), (b, w_b), (c, w_c)$ has non-injective Row 2 starting with $w$, forcing $f(a, b, c) \in N^-(w)$. Symmetrically, whenever $u \in N^-(a), u_b \in N^-(b), u_c \in N^-(c)$ satisfy $|\{u, u_b, u_c\}| \le 2$, we get $f(a, b, c) \in N^+(u)$.
   - Checking all $4$ values of $a$ (noting symmetry between $b$ and $c$):
     - **$a = 1$:** Using $N^+(1) = \{2\}$, $N^+(0) = \{1, 2\}$, $N^-(1) = \{0, 2\}$, $N^-(2) = \{0, 1\}$, and $N^-(3) = \{2\}$:
       - $\{b, c\} = \{0, 2\}$: $w=2$ collides with $N^+(0) \ni 2 \implies N^-(2)=\{0,1\}$; $u=0$ collides with $N^-(2) \ni 0 \implies N^+(0)=\{1,2\}$; intersection $\{1\} \implies f(1, b, c) = 1$.
       - $\{b, c\} = \{0, 3\}$: $w=2$ collides with $N^+(0) \ni 2 \implies \{0, 1\}$; $u=2$ collides with $N^-(3) \ni 2 \implies \{1, 3\}$; intersection $\{1\} \implies f(1, b, c) = 1$.
       - $\{b, c\} = \{2, 3\}$: $u=0$ collides with $N^-(2) \ni 0 \implies \{1, 2\}$; $u=2$ collides with $N^-(3) \ni 2 \implies \{1, 3\}$; intersection $\{1\} \implies f(1, b, c) = 1$.
     - **$a = 0$:**
       - $\{b, c\} = \{1, 2\}$: $w=1$ collides with $N^+(2)\ni 1 \implies N^-(1)=\{0,2\}$; $w=2$ collides with $N^+(1)\ni 2 \implies N^-(2)=\{0,1\}$; intersection $\{0\} \implies f(0, b, c) = 0$.
       - $\{b, c\} = \{1, 3\}$: columns $(3, 0), (2, 1), (2, 3)$ have Row 1 $= (3, 2, 2) \mapsto 3$ and Row 2 $= (0, 1, 3)$, forcing $(3, f(0, 1, 3)) \in B_0(4) \implies f(0, 1, 3) \in N^+(3) = \{0\}$ (and symmetrically $f(0, 3, 1) = 0$).
       - $\{b, c\} = \{2, 3\}$: handled right below after $a = 3$.
     - **$a = 3$:**
       - $\{b, c\} = \{0, 1\}$: $w=0$ with $(3,0),(0,2),(1,2)$ (Row 2 collides at $2$) $\implies f(3, 0, 1) \in N^-(0) = \{3\} \implies f(3, 0, 1) = 3$.
       - $\{b, c\} = \{0, 2\}$: $w=0$ with $(3,0),(0,1),(2,1)$ (Row 2 collides at $1$) $\implies f(3, 0, 2) \in N^-(0) = \{3\} \implies f(3, 0, 2) = 3$.
       - $\{b, c\} = \{1, 2\}$: cols $(3, 0), (1, 2), (2, 1)$ have Row 1 $= (3, 1, 2)$ and Row 2 $= (0, 2, 1) \mapsto 0$ (proved above), forcing $(f(3, 1, 2), 0) \in B_0(4) \implies f(3, 1, 2) \in N^-(0) = \{3\}$ (symmetrically $f(3, 2, 1) = 3$).
     - **Finish $a = 0, \{b, c\} = \{2, 3\}$:** Cols $(3, 0), (1, 2), (2, 3)$ have Row 1 $= (3, 1, 2) \mapsto 3$ (just proved) and Row 2 $= (0, 2, 3)$, forcing $(3, f(0, 2, 3)) \in B_0(4) \implies f(0, 2, 3) \in N^+(3) = \{0\}$ (symmetrically $f(0, 3, 2) = 0$).
     - **$a = 2$:**
       - $\{b, c\} = \{0, 1\}$: $w=3$ with $(2,3),(0,2),(1,2)$ (Row 2 collides at $2$) $\implies f(2, 0, 1) \in N^-(3) = \{2\} \implies f(2, 0, 1) = 2$.
       - $\{b, c\} = \{1, 3\}$: $u=1$ with $(1,2),(2,1),(2,3)$ (Row 1 collides at $2$) $\implies f(2, 1, 3) \in N^+(1) = \{2\} \implies f(2, 1, 3) = 2$.
       - $\{b, c\} = \{0, 3\}$: cols $(2, 3), (0, 1), (3, 0)$ have Row 1 $= (2, 0, 3)$ and Row 2 $= (3, 1, 0) \mapsto 3$ (proved above), forcing $(f(2, 0, 3), 3) \in B_0(4) \implies f(2, 0, 3) \in N^-(3) = \{2\}$ (symmetrically $f(2, 3, 0) = 2$).

   Thus $f(a, b, c) = a$ for all $(a, b, c) \in \{0, 1, 2, 3\}^{\underline{3}}$, so $f = \pi_1^{(3)}$. $\square$

**Lemma 3 (Gluing $B_0(4)$ Over All $4$-Subsets).**
*Let $H$ be any finite set with $|H| = n \ge 5$. For each $4$-element subset $T = \{t_0, t_1, t_2, t_3\} \in \binom{H}{4}$ (with a fixed ordering), let $B_0(T) \subseteq H^2$ be the isomorphic copy of $B_0(4)$ on $T$ (with $6$ directed edges). Let $\mathcal{B}_4(H) := \{B_0(T) : T \in \binom{H}{4}\}$ (which has $\binom{n}{4}$ binary relations and $6\binom{n}{4} = O(n^4)$ total tuples). Then:*
1. *Every polymorphism of $(H; \mathcal{B}_4(H))$ of arity $k \in \{1, 2, 3\}$ is a projection.*
2. *For every $k \ge 5$, every $k$-ary semiprojection $f : H^k \to H$ preserves every relation in $\mathcal{B}_4(H)$.*

**Proof.**
**(1)** Let $f \in \mathrm{Pol}_k(H; \mathcal{B}_4(H))$ with $k \in \{1, 2, 3\}$. For any $4$-subset $T \in \binom{H}{4}$ and any tuple $(x_1, \dots, x_k) \in T^k$: every vertex $x_q \in T$ has at least one outgoing edge $(x_q, y_q) \in B_0(T)$, so $(f(x_1, \dots, x_k), f(y_1, \dots, y_k)) \in B_0(T)$, whence $f(x_1, \dots, x_k) \in T$. Thus $f$ restricts to a $k$-ary polymorphism $f|_{T^k} \in \mathrm{Pol}_k(T; B_0(T))$; by Lemma 2, there is a unique coordinate $i(T) \in \{1, \dots, k\}$ such that $f|_{T^k} = \pi_{i(T)}^{(k)}$.
If $k = 1$, then $i(T) = 1$ for all $T$, so $f = \mathrm{id}_H$. If $k \in \{2, 3\}$, whenever two $4$-subsets $T, T' \in \binom{H}{4}$ satisfy $|T \cap T'| \ge 2$ (say $u \ne v$ in $T \cap T'$), evaluating $f$ on all tuples over $\{u, v\}^k \subseteq T^k \cap (T')^k$ forces $i(T) = i(T')$. Since any $4$-subset can be transformed into any other $4$-subset by swapping one element at a time (each step preserves $3 \ge 2$ common elements), $i(T) = i_0$ is constant across all $T \in \binom{H}{4}$. Finally, every tuple $(x_1, \dots, x_k) \in H^k$ uses at most $k \le 3$ distinct elements of $H$, hence lies in $T^k$ for some $T \in \binom{H}{4}$, giving $f(x_1, \dots, x_k) = x_{i_0}$. Thus $f = \pi_{i_0}^{(k)}$.

**(2)** Let $k \ge 5$, let $f : H^k \to H$ be a $k$-ary semiprojection onto coordinate $i$, and take any $2 \times k$ matrix over $B_0(T)$ ($T \in \binom{H}{4}$). Each of its two rows consists of $k \ge 5$ elements from the $4$-element set $T$, so by the pigeonhole principle both rows belong to $H^k_=$. Hence $f$ outputs column $i$ of the matrix, which belongs to $B_0(T)$. $\square$

---

## 4. Corner-Constrained Exponential Tiling ($\mathsf{NEXP}$-Hardness Base)

Define the **Corner-Constrained Exponential Tiling** problem ($\mathsf{ExpTile}$):
- **Input:** An integer $m \ge 1$ in unary ($1^m$), a finite set of tiles $Q$ ($|Q| \ge 2$), horizontal and vertical compatibility relations $H_{\mathrm{adj}}, V_{\mathrm{adj}} \subseteq Q \times Q$, and three nonempty boundary subsets $Q_{\mathrm{start}}, Q_{\mathrm{right}}, Q_{\mathrm{acc}} \subseteq Q$.
- **Question:** Does there exist a tiling $T : \{0, 1, \dots, 2^m - 1\} \times \{0, 1, \dots, 2^m - 1\} \to Q$ such that:
  1. $T(0, 0) \in Q_{\mathrm{start}}$, $T(2^m - 1, 0) \in Q_{\mathrm{right}}$, and $T(0, 2^m - 1) \in Q_{\mathrm{acc}}$;
  2. $(T(x, y), T(x + 1, y)) \in H_{\mathrm{adj}}$ for all $0 \le x \le 2^m - 2$ and $0 \le y \le 2^m - 1$;
  3. $(T(x, y), T(x, y + 1)) \in V_{\mathrm{adj}}$ for all $0 \le x \le 2^m - 1$ and $0 \le y \le 2^m - 2$?

**Lemma 4 ($\mathsf{ExpTile}$ Is $\mathsf{NEXP}$-Hard).**
*Every language $L \in \mathsf{NEXP}$ reduces to $\mathsf{ExpTile}$ via a deterministic polynomial-time Karp reduction.*

**Proof.**
Let $L \in \mathsf{NEXP}$ be decided by a $1$-tape nondeterministic Turing machine $\mathcal{M} = (Q_{\mathcal{M}}, \Sigma, \Gamma_{\mathcal{M}}, \triangleright, \sqcup, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ running in time at most $2^{p(|w|)} - 2$ on every input $w \in \Sigma^*$, where $p$ is a polynomial with $p(r) \ge r + 2$. Without loss of generality (standard left-endmarker normalization):
- $\mathcal{M}$ operates on a one-way infinite tape $\{0, 1, 2, \dots\}$ where cell $0$ permanently holds a dedicated left-endmarker $\triangleright \in \Gamma_{\mathcal{M}} \setminus (\Sigma \cup \{\sqcup\})$, and input $w = w_0 \dots w_{|w|-1}$ is placed in cells $1, \dots, |w|$ followed by blanks $\sqcup$;
- $\mathcal{M}$ starts at cell $0$ in state $q_0$ reading $\triangleright$, never overwrites $\triangleright$, never writes $\triangleright$ in any cell $x > 0$, and never moves left ($d \in \{0, +1\}$) when reading $\triangleright$;
- every $(q, \sigma) \in Q_{\mathcal{M}} \times \Gamma_{\mathcal{M}}$ has at least one transition $(q, \sigma, q', \sigma', d) \in \delta$ ($d \in \{-1, 0, +1\}$, with $d \ne -1$ when $\sigma = \triangleright$);
- from $q_{\mathrm{acc}}$, $\mathcal{M}$ deterministically moves left (`(q_acc, sigma, q_acc, sigma, -1)`) for every $\sigma \ne \triangleright$, and loops in place (`(q_acc, \triangleright, q_acc, \triangleright, 0)`) on $\triangleright$; from $q_{\mathrm{rej}}$, it deterministically loops in place (`d = 0`, state $q_{\mathrm{rej}}$).

Given $w = w_0 \dots w_{|w|-1} \in \Sigma^*$, pad $w$ with blanks to length $r := \max(1, |w|)$ (setting $w_0 := \sqcup$ if $w$ is empty, and $w_r := \sqcup$), and set $m := p(|w|) + r + 3$. Then $m = \mathrm{poly}(|w|)$, $2^m \ge r + 5$, and $2^{m-1} - 1 \ge 2^{p(|w|)} - 2$. If $\mathcal{M}$ enters $q_{\mathrm{acc}}$ within $2^{p(|w|)} - 2$ steps, its head is at some cell $x \le 2^{p(|w|)} - 2 \le 2^{m-1} - 1$, so returning left to cell $0$ ($\triangleright$) takes at most $2^{m-1} - 1$ additional steps, reaching $(q_{\mathrm{acc}}, \text{cell } 0)$ by step $2^m - 2$ and looping there at step $2^m - 1$. Conversely, if $(q_{\mathrm{acc}}, \text{cell } 0)$ occurs at step $2^m - 1$ of a valid run, $w \in L$. Thus $w \in L$ iff $\mathcal{M}$ has a valid $2^m$-step run on $\triangleright w$ (within cells $0, \dots, 2^m - 1$) whose configuration at step $y = 2^m - 1$ has head at cell $0$ in state $q_{\mathrm{acc}}$.

To eliminate nondeterministic-choice ambiguity across adjacent $3$-cell windows, define the extended symbol alphabet
$$\Lambda := \Gamma_{\mathcal{M}} \;\sqcup\; \delta \;\sqcup\; \{\#\},$$
where a transition tuple $\tau = (q, \sigma, q', \sigma', d) \in \delta$ placed at cell $x$ of row $y$ represents the head being at cell $x$ in state $q$ reading $\sigma$ and executing transition $\tau$ from step $y$ to step $y + 1$, and $\#$ marks the out-of-bounds sentinels at $x = -1$ and $x = 2^m$. Let $W_{\mathrm{valid}} \subseteq \Lambda^3$ consist of all triples $(a, b, c)$ such that:
- $b \in \Gamma_{\mathcal{M}} \cup \delta$ (never $\#$), and at most one of $a, b, c$ belongs to $\delta$;
- if $a = \#$ and $b = (q, \sigma, q', \sigma', d) \in \delta$, then $d \ne -1$;
- if $c = \#$ and $b = (q, \sigma, q', \sigma', d) \in \delta$, then $d \ne +1$.

For $(a, b, c) \in W_{\mathrm{valid}}$ and $b' \in \Gamma_{\mathcal{M}} \cup \delta$, say that *$b'$ is locally consistent with $(a, b, c)$* if:
- (i) $b = (q, \sigma, q', \sigma', 0) \in \delta \implies b' = (q', \sigma', *, *, *) \in \delta$;
- (ii) $b = (q, \sigma, q', \sigma', d) \in \delta$ with $d \in \{-1, +1\} \implies b' = \sigma'$;
- (iii) $a = (q, \sigma, q', \sigma', +1) \in \delta$ and $b \in \Gamma_{\mathcal{M}} \implies b' = (q', b, *, *, *) \in \delta$;
- (iv) $c = (q, \sigma, q', \sigma', -1) \in \delta$ and $b \in \Gamma_{\mathcal{M}} \implies b' = (q', b, *, *, *) \in \delta$;
- (v) in all other cases ($b \in \Gamma_{\mathcal{M}}$ and no head enters from $a$ or $c$) $\implies b' = b$.

Let $\delta_0 := \{\tau = (q_0, \triangleright, q', \triangleright, d) \in \delta : d \in \{0, +1\}\}$ (nonempty by normalization). Define the finite tile set $Q$ as the disjoint union of Row-$0$ tiles and Body tiles ($y \ge 1$):
$$Q := \big\{(\mathrm{R0}, 0, \tau),\, (\mathrm{R0}, 1, \tau) : \tau \in \delta_0\big\} \;\sqcup\; \big\{(\mathrm{R0}, i) : 2 \le i \le r + 1\big\} \;\sqcup\; \big\{(\mathrm{R0}, \mathrm{blk}),\, (\mathrm{R0}, \mathrm{end})\big\} \;\sqcup\; \big\{(\mathrm{B}, a, b, c) : (a, b, c) \in W_{\mathrm{valid}}\big\}.$$
Assign each tile $t \in Q$ its associated $3$-cell window $\mathrm{win}(t) \in W_{\mathrm{valid}}$ (with $w_r := \sqcup$):
- $\mathrm{win}(\mathrm{R0}, 0, \tau) := (\#, \tau, w_0)$, $\;\mathrm{win}(\mathrm{R0}, 1, \tau) := (\tau, w_0, w_1)$,
- $\mathrm{win}(\mathrm{R0}, i) := (w_{i-2}, w_{i-1}, w_i)$ for $2 \le i \le r$, $\;\mathrm{win}(\mathrm{R0}, r + 1) := (w_{r-1}, \sqcup, \sqcup)$,
- $\mathrm{win}(\mathrm{R0}, \mathrm{blk}) := (\sqcup, \sqcup, \sqcup)$, $\;\mathrm{win}(\mathrm{R0}, \mathrm{end}) := (\sqcup, \sqcup, \#)$,
- $\mathrm{win}(\mathrm{B}, a, b, c) := (a, b, c)$.

Define $H_{\mathrm{adj}}, V_{\mathrm{adj}} \subseteq Q \times Q$ and boundary sets as follows:
- **$H_{\mathrm{adj}}$:** consists of the Row-$0$ transitions $((\mathrm{R0}, 0, \tau), (\mathrm{R0}, 1, \tau))$ ($\tau \in \delta_0$), $((\mathrm{R0}, 1, \tau), (\mathrm{R0}, 2))$ ($\tau \in \delta_0$), $((\mathrm{R0}, i), (\mathrm{R0}, i+1))$ ($2 \le i \le r$), $((\mathrm{R0}, r + 1), (\mathrm{R0}, \mathrm{blk}))$, $((\mathrm{R0}, \mathrm{blk}), (\mathrm{R0}, \mathrm{blk}))$, and $((\mathrm{R0}, \mathrm{blk}), (\mathrm{R0}, \mathrm{end}))$; together with all Body pairs $((\mathrm{B}, a, b, c), (\mathrm{B}, a', b', c'))$ satisfying $b = a'$, $c = b'$, $c \ne \#$, and $a' \ne \#$.
- **$V_{\mathrm{adj}}$:** consists of all pairs $(t, (\mathrm{B}, a', b', c')) \in Q \times Q$ such that, writing $(a, b, c) := \mathrm{win}(t)$, we have $(a' = \# \iff a = \#)$, $(c' = \# \iff c = \#)$, and $b'$ is locally consistent with $(a, b, c)$.
- **Boundary sets:** $Q_{\mathrm{start}} := \{(\mathrm{R0}, 0, \tau) : \tau \in \delta_0\}$, $Q_{\mathrm{right}} := \{(\mathrm{R0}, \mathrm{end})\}$, and $Q_{\mathrm{acc}} := \{(\mathrm{B}, \#, \tau, c) \in Q : \tau = (q_{\mathrm{acc}}, \triangleright, *, *, *) \in \delta\}$.

Note $|Q| \le 2|\delta| + r + 2 + |\Lambda|^3 = O(r)$ (for fixed $\mathcal{M}$), so the entire instance is constructed in polynomial time.

*Correctness:* If $\mathcal{M}$ has an accepting $2^m$-step run with configurations $\gamma^{(0)}, \dots, \gamma^{(2^m - 1)}$ (encoding each step's head + transition choice in $\delta$ and setting $\gamma^{(y)}_{-1} = \gamma^{(y)}_{2^m} = \#$), setting Row $0$ to the unique Row-$0$ tile chain for $\tau_0 = \gamma^{(0)}_0$ and setting $T(x, y) := (\mathrm{B}, \gamma^{(y)}_{x-1}, \gamma^{(y)}_x, \gamma^{(y)}_{x+1})$ for $y \ge 1$ directly satisfies all horizontal, vertical, and corner constraints (since $2^m \ge r + 5$, at least two $(\mathrm{R0}, \mathrm{blk})$ tiles lie between $x = r + 1$ and $x = 2^m - 1$).

Conversely, let $T$ be any valid tiling. Since $T(0, 0) = (\mathrm{R0}, 0, \tau_0) \in Q_{\mathrm{start}}$, $H_{\mathrm{adj}}$ forces $T(1, 0) = (\mathrm{R0}, 1, \tau_0)$, $T(i, 0) = (\mathrm{R0}, i)$ for $2 \le i \le r + 1$, $T(x, 0) = (\mathrm{R0}, \mathrm{blk})$ for $r + 2 \le x \le 2^m - 2$ (as $(\mathrm{R0}, \mathrm{end})$ has out-degree $0$ in $H_{\mathrm{adj}}$), and $T(2^m - 1, 0) = (\mathrm{R0}, \mathrm{end})$ (by $Q_{\mathrm{right}}$). Thus $\mathrm{win}(T(x, 0))$ matches the exact initial configuration $\gamma^{(0)}$ of $\mathcal{M}$ on $\triangleright w$ with unique head $\tau_0$ at $x = 0$. By induction on $y = 0, \dots, 2^m - 2$, $V_{\mathrm{adj}}$ forces every tile in row $y + 1$ to be a Body tile $(\mathrm{B}, a'_x, b'_x, c'_x)$ with $a'_x = \# \iff x = 0$ and $c'_x = \# \iff x = 2^m - 1$; $H_{\mathrm{adj}}$ forces $a'_{x+1} = b'_x$ and $b'_{x+1} = c'_x$, so the row encodes a single string $\gamma^{(y+1)} = (b'_0, \dots, b'_{2^m-1})$ with $\mathrm{win}(T(x, y+1)) = (\gamma^{(y+1)}_{x-1}, \gamma^{(y+1)}_x, \gamma^{(y+1)}_{x+1})$; and local consistency (i)–(v) forces $\gamma^{(y+1)}$ to be a valid successor configuration of $\gamma^{(y)}$ (preserving uniqueness of the single head in $\delta$, which never steps off the tape by $W_{\mathrm{valid}}$). Finally, $T(0, 2^m - 1) \in Q_{\mathrm{acc}}$ certifies that $\mathcal{M}$ is in state $q_{\mathrm{acc}}$ at cell $0$ at time $2^m - 1$, hence $w \in L$. $\square$

---

## 5. Polynomial-Time Reduction from $\mathsf{ExpTile}$ to Binary Structures $\mathbb{H}_{\mathrm{tile}}$

Given an instance $\mathcal{I} = (1^m, Q, H_{\mathrm{adj}}, V_{\mathrm{adj}}, Q_{\mathrm{start}}, Q_{\mathrm{right}}, Q_{\mathrm{acc}})$ of $\mathsf{ExpTile}$ (with $m \ge 1$ and $|Q| = q \ge 2$), we construct a finite **binary** relational structure $\mathbb{H}_{\mathcal{I}} = (H; \mathcal{R}_{\mathcal{I}})$ as follows.

### 5.1 Domain, Target Arity, and Valid Subsets

Set $M := 2m$ and $k := M + 3 = 2m + 3 \ge 5$. Define the domain $H$ of size $n := 3 + 2M + q = 4m + 3 + q$ as the disjoint union
$$H := \{s_0, s_1, s_2\} \;\sqcup\; A_{\mathrm{addr}} \;\sqcup\; Q, \qquad A_{\mathrm{addr}} := \{a_0, b_0, a_1, b_1, \dots, a_{M-1}, b_{M-1}\}.$$
We identify each $M$-bit string $z = (z_0, \dots, z_{M-1}) \in \{0, 1\}^M$ with a grid point $(x, y) \in \{0, \dots, 2^m - 1\}^2$ via binary representations $x = \sum_{j=0}^{m-1} z_j 2^j$ and $y = \sum_{j=0}^{m-1} z_{m+j} 2^j$. For each $z \in \{0, 1\}^M$, define the **valid $k$-subset**
$$S(z) := \{s_0, s_1, s_2\} \;\cup\; \{a_i : z_i = 0\} \;\cup\; \{b_i : z_i = 1\} \;\in\; \binom{H}{k}.$$
Observe that $S(z) \cap Q = \emptyset$, and $|S(z) \cap \{a_i, b_i\}| = 1$ for every $i \in \{0, \dots, M - 1\}$.

### 5.2 The Nine Families of Binary Relations $\mathcal{R}_{\mathcal{I}}$

Every relation in $\mathcal{R}_{\mathcal{I}}$ is a subset of $H^2$ (strictly binary):

1. **Low-arity killers $\mathcal{B}_4(H)$:** For every $4$-subset $T \in \binom{H}{4}$, include the $6$-edge binary relation $B_0(T)$ from Lemma 3. ($\binom{n}{4}$ relations, $6\binom{n}{4}$ tuples.)
2. **Corner boundary diagonals:** For each $U \in \{S(0, 0) \cup Q_{\mathrm{start}},\; S(2^m - 1, 0) \cup Q_{\mathrm{right}},\; S(0, 2^m - 1) \cup Q_{\mathrm{acc}}\}$, include the diagonal binary relation
   $$\Delta(U) := \{(v, v) : v \in U\}.$$
   ($3$ relations, $\le 3n$ tuples.)
3. **Value-clamping relations $E_{\mathrm{clamp}, 1}, E_{\mathrm{clamp}, 2}$:**
   $$E_{\mathrm{clamp}, 1} := \big\{(v, v) : v \in A_{\mathrm{addr}} \cup \{s_2\}\big\} \;\cup\; \big\{(s_0, s_1),\, (s_1, s_1)\big\} \;\cup\; \big(Q \times \{s_1\}\big),$$
   $$E_{\mathrm{clamp}, 2} := \big\{(v, v) : v \in A_{\mathrm{addr}} \cup \{s_1\}\big\} \;\cup\; \big\{(s_0, s_2),\, (s_2, s_2)\big\} \;\cup\; \big(Q \times \{s_2\}\big).$$
   ($2$ relations, $2n$ tuples.)
4. **Missing-element killers $E_{\mathrm{kill}, F, v}$:** Let $\mathcal{F} := \big\{\{s_0\}, \{s_1\}, \{s_2\}\big\} \cup \big\{\{a_i, b_i\} : 0 \le i < M\big\}$. For every $F \in \mathcal{F}$ and every $v \in W_F := H \setminus F$ (note $|W_F| \ge n - 2 \ge 7 \ge 2$), fix an arbitrary witness element $w_{F, v} \in W_F \setminus \{v\}$ and include
   $$E_{\mathrm{kill}, F, v} := \{(v, v)\} \;\cup\; \big\{(w, w_{F, v}) : w \in W_F \setminus \{v\}\big\}.$$
   ($\le (M + 3)n$ relations, $O(n^3)$ tuples.)
5. **Color-coordinate fixers $E_{\mathrm{fixQ}, c}$:** For every $c \in Q$, include
   $$E_{\mathrm{fixQ}, c} := \{(c, c)\} \;\cup\; \big(H \times \{s_1\}\big).$$
   ($q$ relations, $q(n + 1) = O(n^2)$ tuples.)
6. **Color-in-subset killers $E_{\mathrm{noQ}, c}$:** For every $c \in Q$, include
   $$E_{\mathrm{noQ}, c} := \{(v, v) : v \in H\} \;\cup\; \{(c, s_1)\} \;\cup\; \big(\{s_0\} \times Q\big) \;\cup\; (Q \times Q).$$
   ($q$ relations, $O(q(n + q^2)) = O(n^3)$ tuples.)
7. **Duplicate-bit killers $E_{\mathrm{noBoth}, i}$:** For every $i \in \{0, \dots, M - 1\}$, include
   $$E_{\mathrm{noBoth}, i} := \big\{(v, v) : v \in H \setminus \{b_i\}\big\} \;\cup\; \{(b_i, a_i)\} \;\cup\; \big(\{s_0\} \times Q\big) \;\cup\; (Q \times Q).$$
   ($M$ relations, $O(M(n + q^2)) = O(n^3)$ tuples.)
8. **Horizontal increment relations $E^{\mathrm{hor}}_j$ ($0 \le j < m$):** Let
   $$\mathrm{dom}(\tau_j) := \{s_0, s_1, s_2\} \;\cup\; \{b_r : 0 \le r < j\} \;\cup\; \{a_j\} \;\cup\; \{a_r, b_r : j < r < M\},$$
   and define the partial bijection $\tau_j$ on $\mathrm{dom}(\tau_j)$ by $\tau_j(b_r) := a_r$ ($0 \le r < j$), $\tau_j(a_j) := b_j$, and $\tau_j(v) := v$ for all other $v \in \mathrm{dom}(\tau_j)$. Include
   $$E^{\mathrm{hor}}_j := \big\{(v, \tau_j(v)) : v \in \mathrm{dom}(\tau_j)\big\} \;\cup\; H_{\mathrm{adj}}.$$
   ($m$ relations, $O(m(n + q^2)) = O(n^3)$ tuples.)
9. **Vertical increment relations $E^{\mathrm{ver}}_j$ ($0 \le j < m$):** Let
   $$\mathrm{dom}(\sigma_j) := \{s_0, s_1, s_2\} \;\cup\; \{a_r, b_r : 0 \le r < m\} \;\cup\; \{b_{m+r} : 0 \le r < j\} \;\cup\; \{a_{m+j}\} \;\cup\; \{a_{m+r}, b_{m+r} : j < r < m\},$$
   and define $\sigma_j(b_{m+r}) := a_{m+r}$ ($0 \le r < j$), $\sigma_j(a_{m+j}) := b_{m+j}$, and $\sigma_j(v) := v$ for all other $v \in \mathrm{dom}(\sigma_j)$. Include
   $$E^{\mathrm{ver}}_j := \big\{(v, \sigma_j(v)) : v \in \mathrm{dom}(\sigma_j)\big\} \;\cup\; V_{\mathrm{adj}}.$$
   ($m$ relations, $O(m(n + q^2)) = O(n^3)$ tuples.)

Clearly $\mathbb{H}_{\mathcal{I}}$ has $n = 4m + 3 + q$ domain elements, $O(n^4)$ total binary tuples, and is constructed in deterministic polynomial time in $m + q$.

### 5.3 Forward Direction

**Lemma 5 (Valid Tiling $\implies$ Non-Trivial $k$-ary Semiprojection).**
*If $\mathcal{I}$ admits a valid tiling $T : \{0, \dots, 2^m - 1\}^2 \to Q$, then the $k$-ary semiprojection $f : H^k \to H$ defined by*
$$f(u_1, \dots, u_k) := \begin{cases} T(x, y) & \text{if } (u_1, \dots, u_k) \in H^{\underline{k}},\; u_1 = s_0,\; \text{and } \{u_1, \dots, u_k\} = S(x, y), \\ u_1 & \text{otherwise} \end{cases}$$
*is a non-trivial (and non-essentially-unary, idempotent) $k$-ary semiprojection polymorphism of $\mathbb{H}_{\mathcal{I}}$.*

**Proof.**
Call a tuple $\mathbf{u} = (u_1, \dots, u_k) \in H^k$ *active* if $\mathbf{u} \in H^{\underline{k}}$, $u_1 = s_0$, and $\mathrm{set}(\mathbf{u}) = S(z)$ for some $z \in \{0, 1\}^M$ (then $f(\mathbf{u}) = T(z) \in Q$); otherwise call $\mathbf{u}$ *inactive* (then $f(\mathbf{u}) = u_1$). Clearly $f$ is a $k$-ary semiprojection onto coordinate $1$ (every non-injective tuple is inactive), hence idempotent, and $f$ is non-trivial (for any ordering $\mathbf{u}$ of $S(0, 0)$ with $u_1 = s_0$, $f(\mathbf{u}) = T(0, 0) \in Q$ while $u_\ell \notin Q$ for all $\ell$, so $f \ne \pi_\ell^{(k)}$ for all $\ell$ — and since $\mathrm{Pol}_1 = \{\mathrm{id}\}$, $f$ is also not essentially unary).

Take any binary relation $R \in \mathcal{R}_{\mathcal{I}}$ and any $2 \times k$ matrix $\binom{\mathbf{u}}{\mathbf{v}}$ with columns $(u_\ell, v_\ell) \in R$ ($\ell = 1, \dots, k$). If both $\mathbf{u}$ and $\mathbf{v}$ are inactive, $(f(\mathbf{u}), f(\mathbf{v})) = (u_1, v_1) \in R$. We verify all nine families when at least one of $\mathbf{u}, \mathbf{v}$ is active:
1. **$B_0(T) \in \mathcal{B}_4(H)$:** Preserved by Lemma 3(2) since $k \ge 5$.
2. **$\Delta(U)$ where $U = S(z_0) \cup Q_0$:** Every column has $u_\ell = v_\ell \in U$, so $\mathbf{u} = \mathbf{v}$. If $\mathbf{u}$ is active on $S(z)$, then $S(z) \subseteq U \setminus Q = S(z_0)$ forces $z = z_0$, so $f(\mathbf{u}) = T(z_0) \in Q_0 \subseteq U$, giving $(f(\mathbf{u}), f(\mathbf{u})) \in \Delta(U)$.
3. **$E_{\mathrm{clamp}, 1}$ (symmetrically $E_{\mathrm{clamp}, 2}$):** Since $s_0$ has in-degree $0$ in $E_{\mathrm{clamp}, 1}$, $\mathbf{v}$ never contains $s_0$ and is always inactive ($f(\mathbf{v}) = v_1$). If $\mathbf{u}$ is active on $S(z)$, then $u_1 = s_0$ forces $v_1 = s_1$ (the unique out-neighbor of $s_0$), so $(f(\mathbf{u}), f(\mathbf{v})) = (T(z), s_1) \in Q \times \{s_1\} \subseteq E_{\mathrm{clamp}, 1}$.
4. **$E_{\mathrm{kill}, F, v}$:** Every active tuple $\mathbf{u}$ satisfies $\mathrm{set}(\mathbf{u}) \cap F \ne \emptyset$, whereas $\mathrm{proj}_1(E_{\mathrm{kill}, F, v}) = H \setminus F$ misses $F$, so $\mathbf{u}$ is never active; meanwhile $|\mathrm{proj}_2(E_{\mathrm{kill}, F, v})| = 2 < k$, so $\mathbf{v}$ is never injective (hence never active).
5. **$E_{\mathrm{fixQ}, c}$:** Since $|\mathrm{proj}_2(E_{\mathrm{fixQ}, c})| = 2 < k$, $\mathbf{v}$ is always inactive ($f(\mathbf{v}) = v_1$). If $\mathbf{u}$ is active, then $u_1 = s_0 \ne c$ has unique out-neighbor $v_1 = s_1$, so $(f(\mathbf{u}), f(\mathbf{v})) = (T(z), s_1) \in H \times \{s_1\} \subseteq E_{\mathrm{fixQ}, c}$.
6. **$E_{\mathrm{noQ}, c}$:**
   - If $\mathbf{u}$ is active on $S(z)$ ($S(z) \cap Q = \emptyset$, $u_1 = s_0$): every $u_\ell$ ($\ell \ge 2$) lies in $H \setminus (\{s_0\} \cup Q)$, whose unique out-neighbor in $E_{\mathrm{noQ}, c}$ is $u_\ell$ itself, so $v_\ell = u_\ell$ ($\ell \ge 2$). Column $1$ has $v_1 \in \{s_0\} \cup Q$: if $v_1 = s_0$ then $\mathbf{v} = \mathbf{u}$ is active and $(f(\mathbf{u}), f(\mathbf{v})) = (T(z), T(z)) \in Q \times Q \subseteq E_{\mathrm{noQ}, c}$; if $v_1 = q' \in Q$ then $\mathbf{v}$ is inactive and $(f(\mathbf{u}), f(\mathbf{v})) = (T(z), q') \in Q \times Q \subseteq E_{\mathrm{noQ}, c}$.
   - If $\mathbf{v}$ is active on $S(z)$ ($S(z) \cap Q = \emptyset$, $v_1 = s_0$): the unique in-neighbor of $s_0$ is $s_0$ (so $u_1 = s_0$), every $v_\ell \notin \{s_0, s_1\}$ has unique in-neighbor $v_\ell$, and the column with $v_{\ell_1} = s_1$ has $u_{\ell_1} \in \{s_1, c\}$. If $u_{\ell_1} = s_1$, then $\mathbf{u} = \mathbf{v}$ is active and $(T(z), T(z)) \in Q \times Q$; if $u_{\ell_1} = c$, then $\mathrm{set}(\mathbf{u})$ misses $s_1$ (and contains $c \in Q$), so $\mathbf{u}$ is inactive with $f(\mathbf{u}) = s_0$, giving $(s_0, T(z)) \in \{s_0\} \times Q \subseteq E_{\mathrm{noQ}, c}$.
7. **$E_{\mathrm{noBoth}, i}$:**
   - If $\mathbf{u}$ is active on $S(z)$ ($S(z) \cap Q = \emptyset$, $u_1 = s_0$): for $\ell \ge 2$, $u_\ell \notin \{s_0\} \cup Q$ maps deterministically to $u_\ell$ (if $u_\ell \ne b_i$) or $a_i$ (if $u_\ell = b_i$), so $\{v_2, \dots, v_k\} = S(z[i \leftarrow 0]) \setminus \{s_0\}$ (still injective and disjoint from $\{s_0\} \cup Q$). If $v_1 = s_0$, then $\mathbf{v}$ is active on $S(z[i \leftarrow 0])$, giving $(T(z), T(z[i \leftarrow 0])) \in Q \times Q$; if $v_1 = q' \in Q$, then $\mathbf{v}$ is inactive, giving $(T(z), q') \in Q \times Q$.
   - If $\mathbf{v}$ is active on $S(z)$ ($S(z) \cap Q = \emptyset$, $v_1 = s_0$): since $b_i$ has in-degree $0$, we must have $a_i \in S(z)$ (i.e., $z_i = 0$); $u_1 = s_0$; every $v_\ell \notin \{s_0, a_i\}$ has unique in-neighbor $v_\ell$; and the column with $v_{\ell_a} = a_i$ has $u_{\ell_a} \in \{a_i, b_i\}$. If $u_{\ell_a} = a_i$, then $\mathbf{u} = \mathbf{v}$ is active; if $u_{\ell_a} = b_i$, then $\mathbf{u}$ is active on $S(z[i \leftarrow 1])$; in both cases $(f(\mathbf{u}), f(\mathbf{v})) \in Q \times Q \subseteq E_{\mathrm{noBoth}, i}$.
8. **$E^{\mathrm{hor}}_j$ (symmetrically $E^{\mathrm{ver}}_j$):** Because $\mathrm{dom}(\tau_j), \mathrm{im}(\tau_j)$ are both disjoint from $Q$, while $H_{\mathrm{adj}} \subseteq Q \times Q$:
   - If $\mathbf{u}$ is active on $S(x, y)$ ($S(x, y) \cap Q = \emptyset$, $u_1 = s_0$), every column must lie in the bijection part of $E^{\mathrm{hor}}_j$, so $S(x, y) \subseteq \mathrm{dom}(\tau_j)$ (which holds iff bits $0, \dots, j - 1$ of $x$ are $1$ and bit $j$ is $0$, hence $x < 2^m - 1$) and $\mathbf{v} = \tau_j(\mathbf{u})$ is active on $S(x + 1, y)$ (since $\tau_j$ is injective, fixes $s_0$, and maps $S(x, y)$ onto $S(x + 1, y)$). Thus $(f(\mathbf{u}), f(\mathbf{v})) = (T(x, y), T(x + 1, y)) \in H_{\mathrm{adj}} \subseteq E^{\mathrm{hor}}_j$.
   - Symmetrically, if $\mathbf{v}$ is active on $S(x', y')$, then $S(x', y') \subseteq \mathrm{im}(\tau_j)$ (bits $0, \dots, j - 1$ of $x'$ are $0$ and bit $j$ is $1$, hence $x' \ge 1$) and $\mathbf{u} = \tau_j^{-1}(\mathbf{v})$ is active on $S(x' - 1, y')$, giving $(T(x' - 1, y'), T(x', y')) \in H_{\mathrm{adj}} \subseteq E^{\mathrm{hor}}_j$.

Thus $f \in \mathrm{Pol}_k(\mathbb{H}_{\mathcal{I}})$. $\square$

### 5.4 Reverse Direction

**Lemma 6 (Any Non-Trivial Polymorphism $\implies$ Valid Tiling).**
*If $\mathbb{H}_{\mathcal{I}}$ admits a non-trivial polymorphism (or a non-essentially-unary polymorphism), then $\mathcal{I}$ admits a valid tiling $T : \{0, \dots, 2^m - 1\}^2 \to Q$.*

**Proof.**
By Lemma 3(1), $\mathrm{Pol}_1(\mathbb{H}_{\mathcal{I}}) = \{\mathrm{id}_H\}$, $\mathrm{Pol}_2(\mathbb{H}_{\mathcal{I}}) = \{\pi_1^{(2)}, \pi_2^{(2)}\}$, and $\mathrm{Pol}_3(\mathbb{H}_{\mathcal{I}}) = \{\pi_1^{(3)}, \pi_2^{(3)}, \pi_3^{(3)}\}$. In particular, every polymorphism of $\mathbb{H}_{\mathcal{I}}$ is idempotent, and a polymorphism is non-trivial iff it is not essentially unary.

Let $f \in \mathrm{Pol}_{k'}(\mathbb{H}_{\mathcal{I}})$ be a non-trivial polymorphism of minimum arity $k'$. Then $k' \ge 4$, and every variable-identification minor of $f$ has arity $k' - 1$, hence is a projection. By Lemma 1(i), $4 \le k' \le n$ and (after permuting coordinates) $f$ is a non-trivial $k'$-ary semiprojection onto coordinate $1$. Choose an injective $k'$-tuple $\mathbf{u}^* = (u^*_1, \dots, u^*_{k'}) \in H^{\underline{k'}}$ such that $f(\mathbf{u}^*) \ne u^*_1$, and let $S^* := \{u^*_1, \dots, u^*_{k'}\} \in \binom{H}{k'}$.

**Step 1 (Every $F \in \mathcal{F}$ intersects $S^*$; hence $k' \ge k$).**
Suppose for contradiction that $S^* \cap F = \emptyset$ for some $F \in \mathcal{F}$, i.e., $S^* \subseteq W_F = H \setminus F$. Consider the $2 \times k'$ matrix over $E_{\mathrm{kill}, F, u^*_1}$ with Row $1 = \mathbf{u}^*$, column $1 = (u^*_1, u^*_1)$, and column $\ell = (u^*_\ell, w_{F, u^*_1})$ for all $2 \le \ell \le k'$. Since $k' - 1 \ge 3 \ge 2$, Row $2$ has at least $3$ occurrences of $w_{F, u^*_1}$, hence is non-injective with first entry $u^*_1$. Preservation of $E_{\mathrm{kill}, F, u^*_1}$ yields $(f(\mathbf{u}^*), u^*_1) \in E_{\mathrm{kill}, F, u^*_1}$. Since the unique in-neighbor of $u^*_1$ in $E_{\mathrm{kill}, F, u^*_1}$ is $u^*_1$, this forces $f(\mathbf{u}^*) = u^*_1$, contradiction.

Thus $s_0, s_1, s_2 \in S^*$ and $|S^* \cap \{a_i, b_i\}| \ge 1$ for every $0 \le i < M$. In particular, $k' = |S^*| \ge M + 3 = k$.

**Step 2 ($u^*_1 = s_0$ and $f(\mathbf{u}^*) \in Q$).**
- If $u^*_1 = c \in Q$, consider the $2 \times k'$ matrix over $E_{\mathrm{fixQ}, c}$ with Row $1 = \mathbf{u}^*$, column $1 = (c, c)$, and column $\ell = (u^*_\ell, s_1)$ for $2 \le \ell \le k'$. Row $2$ is non-injective (at least $3$ copies of $s_1$) with first entry $c$, forcing $(f(\mathbf{u}^*), c) \in E_{\mathrm{fixQ}, c} \implies f(\mathbf{u}^*) = c = u^*_1$, contradiction.
- Now $u^*_1 \in A_{\mathrm{addr}} \cup \{s_0, s_1, s_2\}$. In $E_{\mathrm{clamp}, 1}$, every $v \in H$ has a unique out-neighbor $e_1(v)$ (with $e_1(s_0) = e_1(s_1) = s_1$). Since $s_0, s_1 \in S^*$ by Step 1, the unique $2 \times k'$ matrix over $E_{\mathrm{clamp}, 1}$ with Row $1 = \mathbf{u}^*$ has Row $2$ colliding at $s_1$ (hence non-injective) with first entry $e_1(u^*_1)$, forcing $(f(\mathbf{u}^*), e_1(u^*_1)) \in E_{\mathrm{clamp}, 1}$.
  - If $u^*_1 \in A_{\mathrm{addr}} \cup \{s_2\}$, then $e_1(u^*_1) = u^*_1$ has unique in-neighbor $u^*_1$ in $E_{\mathrm{clamp}, 1}$, forcing $f(\mathbf{u}^*) = u^*_1$, contradiction.
  - Symmetrically, using $E_{\mathrm{clamp}, 2}$ (where $s_0, s_2 \in S^*$ collide at $s_2$), if $u^*_1 = s_1$ then $e_2(s_1) = s_1$ has unique in-neighbor $s_1$, forcing $f(\mathbf{u}^*) = s_1$, contradiction.
- Therefore $u^*_1 = s_0$. Moreover, $E_{\mathrm{clamp}, 1}$ forces $f(\mathbf{u}^*) \in N^-_{E_{\mathrm{clamp}, 1}}(s_1) = \{s_0, s_1\} \cup Q$ and $E_{\mathrm{clamp}, 2}$ forces $f(\mathbf{u}^*) \in N^-_{E_{\mathrm{clamp}, 2}}(s_2) = \{s_0, s_2\} \cup Q$. Intersecting gives $f(\mathbf{u}^*) \in \{s_0\} \cup Q$, and since $f(\mathbf{u}^*) \ne s_0$, we obtain $f(\mathbf{u}^*) \in Q$.

*(Note: the exact same argument of Step 2 applies to any injective $k'$-tuple $\mathbf{u} \in H^{\underline{k'}}$ containing $s_0, s_1, s_2$ with $u_1 = s_0$, yielding $f(\mathbf{u}) \in \{s_0\} \cup Q$.)*

**Step 3 ($S^* \cap Q = \emptyset$ and $|S^* \cap \{a_i, b_i\}| = 1$ for all $i$; hence $k' = k$ and $S^* = S(z^*)$).**
- Suppose $c \in S^* \cap Q$. Form the $2 \times k'$ matrix over $E_{\mathrm{noQ}, c}$ with Row $1 = \mathbf{u}^*$, column $1 = (s_0, s_0)$, column $c = (c, s_1)$, and $(v, v)$ in every other column (including $(s_1, s_1)$ since $s_1 \in S^*$). Row $2$ collides at $s_1$ (hence non-injective) with first entry $s_0$, forcing $(f(\mathbf{u}^*), s_0) \in E_{\mathrm{noQ}, c}$. Since $N^-_{E_{\mathrm{noQ}, c}}(s_0) = \{s_0\}$, this forces $f(\mathbf{u}^*) = s_0$, contradicting Step 2. Thus $S^* \cap Q = \emptyset$.
- Suppose $\{a_i, b_i\} \subseteq S^*$ for some $0 \le i < M$. Form the $2 \times k'$ matrix over $E_{\mathrm{noBoth}, i}$ with Row $1 = \mathbf{u}^*$, column $b_i = (b_i, a_i)$, and $(v, v)$ in every other column (including $(s_0, s_0)$ and $(a_i, a_i)$). Row $2$ collides at $a_i$ (hence non-injective) with first entry $s_0$, forcing $(f(\mathbf{u}^*), s_0) \in E_{\mathrm{noBoth}, i}$. Since $N^-_{E_{\mathrm{noBoth}, i}}(s_0) = \{s_0\}$, this forces $f(\mathbf{u}^*) = s_0$, contradicting Step 2.

Combining Steps 1 and 3, $S^* \subseteq \{s_0, s_1, s_2\} \cup A_{\mathrm{addr}}$ contains $s_0, s_1, s_2$ and exactly one element from each pair $\{a_i, b_i\}$. Therefore $k' = |S^*| = M + 3 = k$, and $S^* = S(z^*)$ for a unique $z^* = (x^*, y^*) \in \{0, \dots, 2^m - 1\}^2$.

**Step 4 (Grid Propagation and Tiling Extraction).**
In $\mathbf{u}^* = (s_0, u^*_2, \dots, u^*_k)$, the coordinates $\{2, \dots, k\}$ are partitioned into two coordinates $\ell_{s_1}, \ell_{s_2}$ holding $s_1, s_2$ and $M$ distinct coordinates $\ell_0, \dots, \ell_{M-1}$ holding the chosen bit representatives from $\{a_0, b_0\}, \dots, \{a_{M-1}, b_{M-1}\}$. For every grid point $z = (x, y) \in \{0, \dots, 2^m - 1\}^2$, define the injective $k$-tuple $\mathbf{u}(x, y) \in H^{\underline{k}}$ with the same fixed coordinate layout:
- coordinate $1$ is $s_0$, coordinates $\ell_{s_1}, \ell_{s_2}$ are $s_1, s_2$, and
- for each $0 \le i < M$, coordinate $\ell_i$ is $a_i$ if $z_i = 0$ and $b_i$ if $z_i = 1$.

Then $\mathbf{u}(x^*, y^*) = \mathbf{u}^*$, $\mathrm{set}(\mathbf{u}(x, y)) = S(x, y)$, and by Step 2 every $T(x, y) := f(\mathbf{u}(x, y))$ lies in $\{s_0\} \cup Q$, with $T(x^*, y^*) = f(\mathbf{u}^*) \in Q$.

- **Horizontal edges:** For any $0 \le x \le 2^m - 2$ and $0 \le y \le 2^m - 1$, let $j \in \{0, \dots, m - 1\}$ be the least index where bit $j$ of $x$ is $0$ (so bits $0, \dots, j - 1$ of $x$ are $1$, and incrementing $x \mapsto x + 1$ flips bits $0, \dots, j$ while fixing all other bits). Then $S(x, y) \subseteq \mathrm{dom}(\tau_j)$ and $\tau_j(\mathbf{u}(x, y)) = \mathbf{u}(x + 1, y)$ coordinate-by-coordinate. Applying $f$ to the $2 \times k$ matrix over $E^{\mathrm{hor}}_j$ with Row $1 = \mathbf{u}(x, y)$ and Row $2 = \mathbf{u}(x + 1, y)$ gives
  $$\big(T(x, y),\; T(x + 1, y)\big) \in E^{\mathrm{hor}}_j \cap (\{s_0\} \cup Q)^2 = \{(s_0, s_0)\} \cup H_{\mathrm{adj}}.$$
  In particular, $T(x, y) \in Q \iff T(x + 1, y) \in Q$.
- **Vertical edges:** Symmetrically, for any $0 \le x \le 2^m - 1$ and $0 \le y \le 2^m - 2$, letting $j$ be the least $0$-bit of $y$, applying $f$ to Row $1 = \mathbf{u}(x, y)$ and Row $2 = \sigma_j(\mathbf{u}(x, y)) = \mathbf{u}(x, y + 1)$ over $E^{\mathrm{ver}}_j$ gives
  $$\big(T(x, y),\; T(x, y + 1)\big) \in E^{\mathrm{ver}}_j \cap (\{s_0\} \cup Q)^2 = \{(s_0, s_0)\} \cup V_{\mathrm{adj}},$$
  so $T(x, y) \in Q \iff T(x, y + 1) \in Q$.

Because the $2^m \times 2^m$ grid is connected and $T(x^*, y^*) \in Q$, it follows that $T(x, y) \in Q$ for **every** $(x, y) \in \{0, \dots, 2^m - 1\}^2$, and therefore $(T(x, y), T(x + 1, y)) \in H_{\mathrm{adj}}$ and $(T(x, y), T(x, y + 1)) \in V_{\mathrm{adj}}$ everywhere on the grid.

Finally, for each of the three corners $z_0 \in \{(0, 0), (2^m - 1, 0), (0, 2^m - 1)\}$ with boundary set $Q_0 \in \{Q_{\mathrm{start}}, Q_{\mathrm{right}}, Q_{\mathrm{acc}}\}$, all $k$ entries of $\mathbf{u}(z_0)$ lie in $S(z_0) \subseteq U := S(z_0) \cup Q_0$. Applying $f$ to the $2 \times k$ matrix over $\Delta(U)$ with both rows equal to $\mathbf{u}(z_0)$ gives $(T(z_0), T(z_0)) \in \Delta(U)$, so $T(z_0) \in Q \cap U = Q_0$. Thus $T$ is a valid tiling for $\mathcal{I}$. $\square$

### 5.5 Proof of Theorem 1 and Corollary 2

**Proof of Theorem 1.**
Containment of all four problems (Q1, Q1', Q2, Q3) in $\mathsf{NEXP}$ is Proposition 2.2. For $\mathsf{NEXP}$-hardness, compose the deterministic polynomial-time reduction of Lemma 4 ($L \le_p \mathsf{ExpTile}$) with the deterministic polynomial-time construction $\mathcal{I} \mapsto \mathbb{H}_{\mathcal{I}}$ of Section 5 (producing a binary relational structure). By Lemma 3(1), $\mathrm{Pol}_1(\mathbb{H}_{\mathcal{I}}) = \{\mathrm{id}_H\}$ and $\mathrm{Pol}_2(\mathbb{H}_{\mathcal{I}}) = \{\pi_1, \pi_2\}, \mathrm{Pol}_3(\mathbb{H}_{\mathcal{I}}) = \{\pi_1, \pi_2, \pi_3\}$, so all four conditions — admitting a non-trivial polymorphism (Q1), admitting a non-trivial idempotent polymorphism (Q1'), admitting a non-essentially-unary polymorphism (Q2), and admitting a non-trivial semiprojection (Q3) — are mutually equivalent on $\mathbb{H}_{\mathcal{I}}$, and by Lemmas 5 and 6 each holds if and only if $\mathcal{I} \in \mathsf{ExpTile}$. $\square$

**Proof of Corollary 2.**
For each $m \ge 1$, apply the construction of Section 5 to the checkerboard $2$-coloring $\mathsf{ExpTile}$ instance $\mathcal{I}_m$ with $Q = \{c_0, c_1\}$ ($q = 2$), $H_{\mathrm{adj}} = V_{\mathrm{adj}} = \{(c_0, c_1), (c_1, c_0)\}$, $Q_{\mathrm{start}} = \{c_0\}$, $Q_{\mathrm{right}} = \{c_1\}$, and $Q_{\mathrm{acc}} = \{c_1\}$. Then $n_m = |H_m| = 4m + 5$, $k_m = 2m + 3 = \frac{1}{2}n_m + \frac{1}{2}$, and $\mathcal{I}_m$ admits the valid checkerboard tiling $T(x, y) = c_{(x + y) \bmod 2}$ (since $2^m - 1$ is odd for every $m \ge 1$, $T(0, 0) = c_0$ and $T(2^m - 1, 0) = T(0, 2^m - 1) = c_1$). By Lemma 5, $\mathbb{H}_{\mathcal{I}_m}$ admits a non-trivial $k_m$-ary semiprojection; by Lemma 3(1) and Lemma 6 Step 1, every polymorphism of $\mathbb{H}_{\mathcal{I}_m}$ of arity strictly less than $k_m$ is a projection. $\square$

---

## 6. Companion Verification Script (`verify.py`)

The standalone exact-arithmetic verification script `verify.py` (strictly integer and Boolean/SAT logic, zero floating-point operations) independently verifies:
1. **Suite 1 (Lemma 2 — $B_0(4)$ Rigidity):** Exhaustive SAT proof that $\mathrm{Pol}_k(B_0(4)) = \{\text{projections}\}$ for $k = 1, 2, 3$, plus direct verification of every matrix cited in the pen-and-paper proof of Lemma 2.
2. **Suite 2 (Lemma 1 — Generalized Świerczkowski / Couceiro–Lehtonen):** Exhaustive SAT verification on $|A| = 2, k = 4$ and $|A| = 3, k = 4$ that no non-essentially-unary operation has all variable-identification minors essentially at most unary.
3. **Suite 3 (Lemma 4 — 1-Tape NTM $\to$ $\mathsf{ExpTile}$ Reduction):** Builds the exact tiling instance of Lemma 4 for a concrete nondeterministic 1-tape TM with left-endmarker $\triangleright$ (accepting $\{w \in \{0, 1\}^+ : w \text{ contains } 1\}$ by nondeterministically continuing right or entering $q_{\mathrm{acc}}$ upon reading $1$, then rewinding left to $\triangleright$), and verifies via SAT on an $8 \times 8$ grid ($m = 3$) across all $7$ test strings (`1`, `01`, `10`, `001` accepted; `0`, `00`, `000` rejected) that $\mathsf{ExpTile}$ is satisfiable iff the NTM accepts.
4. **Suite 4 (Lemmas 5 & 6 — Full Binary $\mathbb{H}_{\mathcal{I}}$ Reduction):**
   - On $m = 1, q = 2$ ($n = 9, k = 5$, all binary relations): exhaustively checks that the explicit $5$-ary checkerboard semiprojection preserves **every** relation of $\mathbb{H}_{\mathcal{I}}$ across **all** matrices with an injective row; verifies via full SAT that the NO instance has **no** non-trivial polymorphism of arity $k' \in \{1, 2, 3\}$ and **no** non-trivial $k'$-ary semiprojection for **every** $k' \in \{4, 5, 6, 7, 8, 9\}$ (including full SAT over all $5$-ary semiprojections on the $4$ valid subsets).
   - On $m = 2, q = 2$ ($n = 13, k = 7$, Corollary 2 instance): verifies that for every $k' \in \{4, \dots, 13\}$, the collision-forced unary domain equals $\{u_1\}$ for every $(u_1, S)$ except the exact $2^4 = 16$ valid $(s_0, S(x, y))$ pairs at $k' = 7$, and verifies the explicit $7$-ary checkerboard semiprojection preserves every binary relation of $\mathbb{H}_{\mathcal{I}_2}$!
