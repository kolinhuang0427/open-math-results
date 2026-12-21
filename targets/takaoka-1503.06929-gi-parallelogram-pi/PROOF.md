# Polynomial-Time Graph Isomorphism and Canonical Labeling for Simple-Triangle ($\mathrm{PI}$) and Parallelogram (Bounded Tolerance) Graphs

## Primary Problem Statement & Resolution Summary

**Primary Source:** Asahi Takaoka, *"Graph isomorphism completeness for trapezoid graphs"*, `arXiv:1503.06929v1` (*IEICE Trans. Fundamentals* **E98.A**(8):1838–1840, 2015, `doi:10.1587/transfun.E98.A.1838`), §*Concluding remarks* (`main.tex` L239–253):

> "We show in this paper that the graph isomorphism problem is GI-complete for trapezoid graphs. Since the problem can be solved in linear time for interval graphs and permutation graphs, it is an interesting open question to determine the complexity of the problem for graph classes between trapezoid graphs and interval graphs or between trapezoid graphs and permutation graphs. Examples of such graphs are *parallelogram graphs*, *triangle graphs* and *simple-triangle graphs*."

*(Restated specifically for simple-triangle graphs in Takaoka, `arXiv:1611.09003`, Discrete Math. 2018; `arXiv:1710.06559`, Discrete Appl. Math. 2020; and `arXiv:1907.07845v2`.)*

### Main Theorem (Settlement of 2 of the 3 Itemized Classes)

**Theorem (Main Result).**
Let $\mathcal{S}$ be the hereditary class of *$2+2$-linearly-separable trapezoid graphs* (Definition 1.4). Then:
1. **Every simple-triangle ($\mathrm{PI}$) graph belongs to $\mathcal{S}$** (Lemma 2.1).
2. **Every parallelogram graph — equivalently, every bounded tolerance graph — belongs to $\mathcal{S}$** (Lemma 2.2).
3. **Graph Isomorphism and Canonical Labeling for $\mathcal{S}$** — and hence for **both simple-triangle ($\mathrm{PI}$) graphs and parallelogram (= bounded tolerance) graphs** — are solvable in **deterministic polynomial time**, taking **only the unlabeled abstract graph(s)** as input (no geometric representation is required or computed, even though recognition of parallelogram / bounded tolerance graphs is $\mathsf{NP}$-complete [Mertzios–Sau–Zaks 2011] while recognition of $\mathrm{PI}$ graphs is polynomial [Mertzios 2015; Takaoka 2020]): specifically in $O(n^3 \log n)$ time using Hopcroft-style $O(n^3 \log n)$ 2-dimensional Weisfeiler–Leman (`2-WL`) refinement (Immerman–Lander 1990; Immerman–Sengupta 2019), or $O(n^5 \log n)$ time using the elementary self-contained `2-WL` procedure.

### Explicit Non-Claims

1. **Triangle graphs ($\mathrm{PI}^*$):** The complexity of Graph Isomorphism for **triangle graphs** ($\mathrm{PI}^*$, where triangles may have their apex on either $L_1$ or $L_2$) is **not settled** by this work and remains open. As shown in Section 5, $\mathrm{PI}^* \not\subseteq \mathcal{S}$: Takaoka's 8-vertex graph $H(C_4)$ and 12-vertex graph $H(C_6)$ belong to $\mathrm{PI}^*$, yet $H(C_4)$ admits no $2+2$-separating function $f: V \to \mathbb{R}$, and on both $H(C_4)$ and $H(C_6)$ the 2-WL Type-3 graph $H_{\mathrm{Type3}}$ has a single connected component of size $n$.
2. **General (unbounded) tolerance graphs:** Not claimed (only *bounded* tolerance graphs coincide with parallelogram graphs and lie inside trapezoid graphs).

---

## 1. Definitions and Preliminaries

All graphs in this proof are finite, simple, and undirected. For a graph $G = (V, E)$, $\overline{G} = (V, \overline{E})$ denotes its complement. A *strict partial order (poset)* $P = (V, \prec_P)$ is an irreflexive, transitive binary relation on a finite set $V$. Two distinct vertices $u, v \in V$ are *incomparable* ($u \parallel_P v$) if neither $u \prec_P v$ nor $v \prec_P u$. The *incomparability graph* of $P$ is $G(P) = (V, \{uv : u \parallel_P v\})$, and its complement $\overline{G(P)}$ is the *comparability graph* of $P$. The *reversal* of $P$ is $P^{\mathrm{rev}} = (V, \prec_P^{-1})$, which has the same incomparability graph $G(P^{\mathrm{rev}}) = G(P)$.

**Definition 1.1 (Trapezoid, Simple-Triangle, and Parallelogram Graphs).**
Let $L_1$ and $L_2$ be two parallel horizontal lines in the plane. A *trapezoid representation* $R$ assigns to each $v \in V$ closed intervals $[l_1(v), r_1(v)] \subset L_1$ and $[l_2(v), r_2(v)] \subset L_2$ with $l_1(v) \le r_1(v)$ and $l_2(v) \le r_2(v)$, forming the closed convex hull (trapezoid) $T_v$ between them. Two distinct trapezoids $T_u, T_v$ are disjoint with $T_u$ lying strictly to the left of $T_v$ if and only if
$$u \prec_R v \;\;:\Longleftrightarrow\;\; r_1(u) < l_1(v) \;\;\text{and}\;\; r_2(u) < l_2(v).$$
Clearly $P_R = (V, \prec_R)$ is a strict partial order, and the intersection graph of $\{T_v : v \in V\}$ is $G(P_R)$. A poset $P$ is a *trapezoid poset* if $P = P_R$ for some trapezoid representation $R$, and a graph $G$ is a *trapezoid graph* if $G = G(P_R)$ for some $R$.
- $R$ is a **simple-triangle ($\mathrm{PI}$) representation** if $l_1(v) = r_1(v)$ for every $v \in V$; we write $p(v) := l_1(v) = r_1(v)$ for the *apex* on $L_1$ and $[l_2(v), r_2(v)]$ for the *base* on $L_2$. Its poset $P_R$ is a *linear-interval order* and $G(P_R)$ is a *simple-triangle ($\mathrm{PI}$) graph*.
- $R$ is a **parallelogram representation** if $r_1(v) - l_1(v) = r_2(v) - l_2(v)$ for every $v \in V$. We call $\sigma(v) := l_1(v) - l_2(v) = r_1(v) - r_2(v)$ the *shift* of $T_v$. Its poset $P_R$ is a *parallelogram poset* and $G(P_R)$ is a *parallelogram graph*.

*(Convention note: Allowing zero-length bases $l_k(v) = r_k(v)$ vs. requiring strictly positive lengths $l_k(v) < r_k(v)$ defines the exact same class of finite simple graphs for trapezoid, parallelogram, and $\mathrm{PI}$ graphs by $\varepsilon$-thickening; all proofs below work directly for arbitrary $l_k(v) \le r_k(v)$ with no distinctness or strict-positivity assumption needed.)*

**Fact 1.2 (Parallelogram = Bounded Tolerance, Golumbic–Monma–Trotter 1984 / Bogart et al. 1995).**
A graph $G = (V, E)$ is a *bounded tolerance graph* if there exist closed intervals $I_v = [a_v, b_v] \subset \mathbb{R}$ and tolerances $t_v \in (0, b_v - a_v]$ such that for all $u \neq v$, $uv \in E \iff |I_u \cap I_v| \ge \min(t_u, t_v)$. Setting
$$l_1(v) := a_v, \quad r_1(v) := b_v - t_v, \quad l_2(v) := a_v + t_v, \quad r_2(v) := b_v$$
gives $r_1(v) - l_1(v) = r_2(v) - l_2(v) = (b_v - a_v) - t_v \ge 0$, shift $\sigma(v) = -t_v$, and for all $u \neq v$:
$$u \prec_R v \iff b_u - a_v < \min(t_u, t_v).$$
Since $b_u - a_u \ge t_u \ge \min(t_u, t_v)$ and $b_v - a_v \ge t_v \ge \min(t_u, t_v)$, we have $|I_u \cap I_v| = \max(0, \min(b_u - a_u, b_v - a_v, b_u - a_v, b_v - a_u)) \ge \min(t_u, t_v) \iff (u \not\prec_R v \text{ and } v \not\prec_R u)$. Conversely, any parallelogram representation with $r_1(v) - l_1(v) = r_2(v) - l_2(v)$ yields a bounded tolerance representation by translating $L_2$ rightward by a sufficiently large constant $C > \max_v (l_1(v) - l_2(v))$ so that $t_v := C + l_2(v) - l_1(v) > 0$, $a_v := l_1(v)$, $b_v := r_2(v) + C$. Thus parallelogram graphs and bounded tolerance graphs are identical.

**Definition 1.3 (Induced $2+2$).**
An *induced $2+2$* in a poset $P = (V, \prec_P)$ is an unordered pair $\{\{a, c\}, \{b, d\}\}$ of disjoint comparable pairs $a \prec_P c$ and $b \prec_P d$ such that $a \parallel_P b$, $a \parallel_P d$, $c \parallel_P b$, and $c \parallel_P d$ (equivalently, $(a, b, c, d)$ is a chordless 4-cycle in $G(P)$).

**Definition 1.4 ($2+2$-Linearly-Separable Trapezoid Posets and Graphs, Class $\mathcal{S}$).**
A trapezoid poset $P = (V, \prec_P)$ is *$2+2$-linearly-separable* (written $P \in \mathcal{S}_{\mathrm{pos}}$) if there exists a function $f: V \to \mathbb{R}$ such that for every induced $2+2$ $\{a \prec_P c,\; b \prec_P d\}$ in $P$,
$$\max\bigl(f(a), f(c)\bigr) < \min\bigl(f(b), f(d)\bigr) \qquad\text{or}\qquad \max\bigl(f(b), f(d)\bigr) < \min\bigl(f(a), f(c)\bigr).$$
A graph $G$ belongs to $\mathcal{S}$ if $G = G(P)$ for some $P \in \mathcal{S}_{\mathrm{pos}}$.

---

## 2. Geometric Inclusion and Closure Lemmas

### Lemma 2.1 (Simple-Triangle / $\mathrm{PI}$ Inclusion)
*Every simple-triangle ($\mathrm{PI}$) poset $P = P_R$ belongs to $\mathcal{S}_{\mathrm{pos}}$.*

**Proof.**
Let $R = \{(p(v), [l_2(v), r_2(v)]) : v \in V\}$ be a $\mathrm{PI}$ representation of $P$. We first perturb tied apices without changing $P$. Let $\delta > 0$ be half the minimum positive difference among all unequal values in $\{p(v) : v \in V\}$ (or $\delta = 1$ if all $p(v)$ are equal), and set $\varepsilon := \delta / (|V| + 1)$. For each distinct apex value $p_0$, enumerate the set $S_{p_0} = \{v \in V : p(v) = p_0\}$ in non-increasing order of right base endpoint:
$$r_2(v_1) \ge r_2(v_2) \ge \dots \ge r_2(v_k),$$
and define $p'(v_i) := p_0 + i \varepsilon$ for $1 \le i \le k$. Then all $p'(v)$ are pairwise distinct.
- For $u \in S_{p_0}$ and $w \notin S_{p_0}$, $|p'(u) - p_0| < \delta$ and $|p'(w) - p(w)| < \delta$, so $p'(u) < p'(w) \iff p(u) < p(w)$; thus all comparabilities between distinct groups are unchanged.
- For $v_i, v_j \in S_{p_0}$ with $i < j$, originally $v_i \parallel_P v_j$ (since $p(v_i) = p(v_j)$). After perturbation, $p'(v_i) < p'(v_j)$ rules out $v_j \prec_{R'} v_i$, while $r_2(v_i) \ge r_2(v_j) \ge l_2(v_j)$ rules out $v_i \prec_{R'} v_j$. Thus $v_i \parallel_{R'} v_j$, so $P_{R'} = P$.

Now set $f(v) := p'(v)$ and let $\{a \prec_P c,\; b \prec_P d\}$ be any induced $2+2$ in $P$. Then $p'(a) < p'(c)$, $r_2(a) < l_2(c)$, $p'(b) < p'(d)$, and $r_2(b) < l_2(d)$. Since $a \not\prec_P d$, either $p'(a) \ge p'(d)$ or $r_2(a) \ge l_2(d)$. Since $b \not\prec_P c$, either $p'(b) \ge p'(c)$ or $r_2(b) \ge l_2(c)$.
- We cannot have both $p'(a) \ge p'(d)$ and $p'(b) \ge p'(c)$, since that yields $p'(a) \ge p'(d) > p'(b) \ge p'(c) > p'(a)$.
- We cannot have both $r_2(a) \ge l_2(d)$ and $r_2(b) \ge l_2(c)$, since that yields $r_2(a) \ge l_2(d) > r_2(b) \ge l_2(c) > r_2(a)$.

Hence either $p'(b) \ge p'(c)$ (and $r_2(a) \ge l_2(d)$), or $p'(a) \ge p'(d)$ (and $r_2(b) \ge l_2(c)$). Because all $p'(v)$ are strictly distinct, in the first case $p'(a) < p'(c) < p'(b) < p'(d)$, giving $\max(f(a), f(c)) < \min(f(b), f(d))$; in the second case $p'(b) < p'(d) < p'(a) < p'(c)$, giving $\max(f(b), f(d)) < \min(f(a), f(c))$. $\square$

### Lemma 2.2 (Parallelogram / Bounded Tolerance Inclusion)
*Every parallelogram poset $P = P_R$ belongs to $\mathcal{S}_{\mathrm{pos}}$, witnessed directly by the shift function $f(v) := \sigma(v) = l_1(v) - l_2(v) = r_1(v) - r_2(v)$ (equivalently $f(v) = -t_v$ in a bounded tolerance representation), with no perturbation needed.*

**Proof.**
Let $R = \{([l_1(v), r_1(v)], [l_2(v), r_2(v)]) : v \in V\}$ be a parallelogram representation of $P$, so $\sigma(v) = l_1(v) - l_2(v) = r_1(v) - r_2(v)$ for all $v \in V$. Let $\{a \prec_P c,\; b \prec_P d\}$ be any induced $2+2$ in $P$. Then:
$$r_1(a) < l_1(c), \quad r_2(a) < l_2(c), \quad r_1(b) < l_1(d), \quad r_2(b) < l_2(d).$$
Since $a \not\prec_P d$, either $r_1(a) \ge l_1(d)$ or $r_2(a) \ge l_2(d)$; since $b \not\prec_P c$, either $r_1(b) \ge l_1(c)$ or $r_2(b) \ge l_2(c)$.
- Both $r_1(a) \ge l_1(d)$ and $r_1(b) \ge l_1(c)$ would give $r_1(a) \ge l_1(d) > r_1(b) \ge l_1(c) > r_1(a)$, impossible.
- Both $r_2(a) \ge l_2(d)$ and $r_2(b) \ge l_2(c)$ would give $r_2(a) \ge l_2(d) > r_2(b) \ge l_2(c) > r_2(a)$, impossible.

Therefore, exactly one of two symmetric cases holds:
- **Case I:** $r_1(b) \ge l_1(c)$ and $r_2(a) \ge l_2(d)$. Combining with the strict inequalities from $a \prec_P c$ and $b \prec_P d$ gives
  $$r_1(a) < l_1(c) \le r_1(b) < l_1(d) \qquad\text{and}\qquad r_2(b) < l_2(d) \le r_2(a) < l_2(c).$$
  Subtracting the second chain from the first yields all four strict inequalities:
  $$\begin{aligned}
  \sigma(a) &= r_1(a) - r_2(a) < r_1(b) - r_2(b) = \sigma(b), & \sigma(a) &= r_1(a) - r_2(a) < l_1(d) - l_2(d) = \sigma(d), \\
  \sigma(c) &= l_1(c) - l_2(c) < r_1(b) - r_2(b) = \sigma(b), & \sigma(c) &= l_1(c) - l_2(c) < l_1(d) - l_2(d) = \sigma(d).
  \end{aligned}$$
  Thus $\max(\sigma(a), \sigma(c)) < \min(\sigma(b), \sigma(d))$.
- **Case II:** $r_1(a) \ge l_1(d)$ and $r_2(b) \ge l_2(c)$. Swapping $(a, c) \leftrightarrow (b, d)$ in Case I yields $\max(\sigma(b), \sigma(d)) < \min(\sigma(a), \sigma(c))$. $\square$

### Lemma 2.3 (Hereditary and Reversal Closure of $\mathcal{S}_{\mathrm{pos}}$ and $\mathcal{S}$)
*If $P \in \mathcal{S}_{\mathrm{pos}}$ with trapezoid representation $R$ and $2+2$-separating function $f$, then:*
1. *For every subset $W \subseteq V(P)$, the induced subposet $P[W]$ belongs to $\mathcal{S}_{\mathrm{pos}}$ (witnessed by $R|_W$ and $f|_W$).*
2. *The reversed poset $P^{\mathrm{rev}}$ belongs to $\mathcal{S}_{\mathrm{pos}}$ (witnessed by reflecting both lines via $[l_k'(v), r_k'(v)] = [-r_k(v), -l_k(v)]$, with the same $2+2$-separating function $f$).*
3. *Consequently, $\mathcal{S}$ is hereditary (closed under induced subgraphs).*

**Proof.** Immediate from Definitions 1.1 and 1.4: restricting $R$ to $W$ preserves all comparabilities on $W$ and every induced $2+2$ of $P[W]$ is an induced $2+2$ of $P$; negating coordinates reverses every inequality $r_k(u) < l_k(v) \iff -l_k(v) < -r_k(u)$ and preserves the set of induced $2+2$'s. $\square$

---

## 3. Two-Dimensional Weisfeiler–Leman Structure of $\mathcal{S}_{\mathrm{pos}}$

Let $(P, \chi)$ be a vertex-colored poset on $V$ ($|V| = n$) with initial vertex coloring $\chi: V \to \mathbb{Z}$.

### 3.1. Canonical 2-WL Refinement and Coherent Configuration Closure

Define the sequence of pair colorings $\chi_2^{(0)}, \chi_2^{(1)}, \dots$ on $V \times V$ by:
- **Round 0:** $\chi_2^{(0)}(u, v) := \bigl(\mathbf{1}[u = v],\; \chi(u),\; \chi(v),\; \mathbf{1}[u \prec_P v],\; \mathbf{1}[v \prec_P u]\bigr)$.
- **Round $t + 1$:**
  $$\chi_2^{(t+1)}(u, v) := \Bigl(\,\chi_2^{(t)}(u, v),\; \bigl\{\!\!\bigl\{\,\bigl(\chi_2^{(t)}(u, w),\, \chi_2^{(t)}(w, v)\bigr) : w \in V\,\bigr\}\!\!\bigr\}\,\Bigr),$$
  followed at each round by canonical relabeling of the distinct tuple values into $\{0, 1, \dots, q_t - 1\}$ in lexicographic order.

The partition of $V \times V$ strictly refines until some round $T \le n^2$ where the number of color classes ceases to increase; let $\chi_2 := \chi_2^{(T)}$ be the resulting stable pair coloring. Define the *vertex color classes* $C_1, \dots, C_r$ as the equivalence classes of $V$ under the diagonal color $\chi^*(v) := \chi_2(v, v)$, ordered by increasing canonical color ID.

We say a binary relation $U \subseteq V \times V$ is **2-WL-definable** if it is a union of color classes of $\chi_2$ (i.e., whether $(u, v) \in U$ depends solely on $\chi_2(u, v)$).

**Lemma 3.1 (Coherent Configuration Closure).**
*The family $\mathcal{A}(\chi_2)$ of 2-WL-definable binary relations on $V$ contains $\{(u, v) : u \in C_i, v \in C_j\}$ for all $i, j$ and $\{(u, v) : u \prec_P v\}$, and satisfies:*
1. *$\mathcal{A}(\chi_2)$ is closed under Boolean operations ($\cup, \cap, \setminus$).*
2. *$\mathcal{A}(\chi_2)$ is closed under transpose $U^\top := \{(v, u) : (u, v) \in U\}$.*
3. *$\mathcal{A}(\chi_2)$ is closed under relational composition $U_1 \circ U_2 := \{(u, v) : \exists w \in V,\; (u, w) \in U_1 \text{ and } (w, v) \in U_2\}$.*
4. *For every $U \in \mathcal{A}(\chi_2)$ and every vertex color class $C_i$, the out-degree $|\{v \in V : (u, v) \in U\}|$ is constant across all $u \in C_i$.*

**Proof.**
Notice first that for any $u, v$, $\chi_2(u, u)$ is determined by $\chi_2(u, v)$: in the stable multiset $\{(\chi_2(u, w), \chi_2(w, v)) : w \in V\}$, the unique pair whose first coordinate has the diagonal flag $\mathbf{1}[u = w] = 1$ (inherited from round 0) is $(\chi_2(u, u), \chi_2(u, v))$. Symmetrically, $\chi_2(v, v)$ is determined by $\chi_2(u, v)$. Hence $C_i \times C_j \in \mathcal{A}(\chi_2)$, and $\{(u, v) : u \prec_P v\} \in \mathcal{A}(\chi_2)$ from round 0.
1. Immediate from the definition of union of color classes.
2. By induction on round $t$, there is a bijection $\rho_t$ on colors such that $\chi_2^{(t)}(v, u) = \rho_t(\chi_2^{(t)}(u, v))$. For $t = 0$, swapping $u \leftrightarrow v$ swaps coordinates $(2, 3)$ and $(4, 5)$ of the 5-tuple. Assuming $\rho_t$ exists, the round-$(t+1)$ multiset at $(v, u)$ is $\{(\chi_2^{(t)}(v, w), \chi_2^{(t)}(w, u))\} = \{(\rho_t(\chi_2^{(t)}(w, v)), \rho_t(\chi_2^{(t)}(u, w)))\}$, which is uniquely determined by the multiset at $(u, v)$; thus $\rho_{t+1}$ exists. Hence $U \in \mathcal{A}(\chi_2) \implies U^\top \in \mathcal{A}(\chi_2)$.
3. Let $U_1, U_2 \in \mathcal{A}(\chi_2)$ correspond to color sets $S_1, S_2$. Then $(u, v) \in U_1 \circ U_2$ iff the stable multiset $\{(\chi_2(u, w), \chi_2(w, v)) : w \in V\}$ contains at least one pair in $S_1 \times S_2$, which depends only on $\chi_2(u, v)$.
4. Let $U \in \mathcal{A}(\chi_2)$ correspond to color set $S$. For any $u \in C_i$, $|\{v \in V : (u, v) \in U\}|$ equals the number of entries $(c_1, c_2)$ in the stable multiset $\{(\chi_2(u, w), \chi_2(w, u)) : w \in V\}$ with $c_1 \in S$, which depends only on $\chi_2(u, u)$, hence is constant across $u \in C_i$. $\square$

### Lemma 3.2 (Color Classes are Antichains and Pairwise Unidirectional)
*For any 2-WL-stable coloring of a poset $P$:*
1. *Every vertex color class $C_i$ is an antichain in $P$.*
2. *For any two color classes $C_i, C_j$, at most one of $P[C_i \to C_j] := \{(u, v) \in C_i \times C_j : u \prec_P v\}$ and $P[C_j \to C_i]$ is non-empty.*

**Proof.**
1. Because $P$ is a finite strict partial order, $C_i$ contains a minimal element $u_0$ with $|\{v \in C_i : v \prec_P u_0\}| = 0$. By Lemma 3.1(4) applied to $U = \{(u, v) \in C_i \times C_i : v \prec_P u\}$, every $u \in C_i$ has 0 predecessors in $C_i$, so $C_i$ is an antichain.
2. If both $P[C_i \to C_j]$ and $P[C_j \to C_i]$ were non-empty, then by Lemma 3.1(4) every $u \in C_i$ has some $v \in C_j$ with $u \prec_P v$, and every $v \in C_j$ has some $u' \in C_i$ with $v \prec_P u'$. Starting at any $u_0 \in C_i$ produces an infinite strictly increasing chain $u_0 \prec_P v_0 \prec_P u_1 \prec_P \dots$, impossible in a finite poset. $\square$

### Lemma 3.3 (Biregular Bipartite Subposet Collapse for All Trapezoid Posets)
*Let $P = P_R$ be any trapezoid poset with 2-WL-stable vertex color classes $C_1, \dots, C_r$. For every ordered pair $(C_i, C_j)$, the bipartite relation $P[C_i \to C_j]$ is one of three types:*
- ***Empty:** $P[C_i \to C_j] = \emptyset$.*
- ***Complete:** $P[C_i \to C_j] = C_i \times C_j$.*
- ***Type-3:** There exist an integer $t = t(i, j) \ge 2$ and partitions $C_i = A_1 \sqcup \dots \sqcup A_t$ and $C_j = B_1 \sqcup \dots \sqcup B_t$ with $|A_1| = \dots = |A_t| = |C_i|/t$ and $|B_1| = \dots = |B_t| = |C_j|/t$ such that*
  $$P[C_i \to C_j] = \bigsqcup_{a=1}^t (A_a \times B_a).$$

**Proof.**
Suppose $P[C_i \to C_j]$ is neither Empty nor Complete. For $u \in C_i$ write $N^+(u) := \{v \in C_j : u \prec_P v\}$, and for $v \in C_j$ write $N^-(v) := \{u \in C_i : u \prec_P v\}$. By Lemma 3.1(4), there exist constants $d, d'$ with $0 < d < |C_j|$ and $0 < d' < |C_i|$ such that $|N^+(u)| = d$ for all $u \in C_i$ and $|N^-(v)| = d'$ for all $v \in C_j$.

Partition $C_i$ into neighborhood-equivalence classes $A_1, \dots, A_t$ ($u \sim u' \iff N^+(u) = N^+(u')$), and partition $C_j$ into neighborhood-equivalence classes $B_1, \dots, B_{t'}$ ($v \sim v' \iff N^-(v) = N^-(v')$). Since $0 < d < |C_j|$ and $|N^+(u)| = d$ is constant, we have $t \ge 2$ and $t' \ge 2$. Pick one representative $u_a \in A_a$ for each $a \in \{1, \dots, t\}$ and one representative $v_b \in B_b$ for each $b \in \{1, \dots, t'\}$.

We claim that the values $r_1(u_1), \dots, r_1(u_t)$ are pairwise distinct and, when indexed so that $r_1(u_1) < r_1(u_2) < \dots < r_1(u_t)$, they satisfy $r_2(u_1) > r_2(u_2) > \dots > r_2(u_t)$. Indeed, let $a \neq a'$ with $r_1(u_a) \le r_1(u_{a'})$. Because $|N^+(u_a)| = |N^+(u_{a'})| = d$ and $N^+(u_a) \neq N^+(u_{a'})$, there exists $v \in N^+(u_{a'}) \setminus N^+(u_a)$. From $u_{a'} \prec_P v$ we obtain $r_1(u_a) \le r_1(u_{a'}) < l_1(v)$ and $r_2(u_{a'}) < l_2(v)$. Since $u_a \not\prec_P v$ despite $r_1(u_a) < l_1(v)$, we must have $l_2(v) \le r_2(u_a)$, and hence $r_2(u_{a'}) < r_2(u_a)$. If $r_1(u_a) = r_1(u_{a'})$, symmetry gives both $r_2(u_{a'}) < r_2(u_a)$ and $r_2(u_a) < r_2(u_{a'})$, a contradiction. Thus $r_1(u_a) < r_1(u_{a'})$ strictly, and $r_2(u_a) > r_2(u_{a'})$ strictly.

Symmetrically, the values $l_1(v_1), \dots, l_1(v_{t'})$ are pairwise distinct: for any $b \neq b'$ with $l_1(v_b) \le l_1(v_{b'})$, picking $u \in N^-(v_b) \setminus N^-(v_{b'})$ yields $r_1(u) < l_1(v_b) \le l_1(v_{b'})$ and $r_2(u) < l_2(v_b)$, so $u \not\prec_P v_{b'}$ forces $l_2(v_{b'}) \le r_2(u) < l_2(v_b)$; thus $l_1(v_b) = l_1(v_{b'})$ is impossible, and indexing $l_1(v_1) < \dots < l_1(v_{t'})$ forces $l_2(v_1) > \dots > l_2(v_{t'})$.

Now define the $t \times t'$ reduced adjacency matrix $M[a, b] := \mathbf{1}[u_a \prec_P v_b]$, with positive row weights $w_a := |A_a| > 0$ and column weights $y_b := |B_b| > 0$. By monotonicity:
- $r_1(u_a) < l_1(v_b) \iff b \ge f(a)$ for a non-decreasing function $f: \{1, \dots, t\} \to \{1, \dots, t'\}$;
- $r_2(u_a) < l_2(v_b) \iff b \le g(a)$ for a non-decreasing function $g: \{1, \dots, t\} \to \{1, \dots, t'\}$ (since both $r_2(u_a)$ and $l_2(v_b)$ strictly decrease).

Hence row $a$ of $M$ has $1$'s precisely on the non-empty interval $[f(a), g(a)]$, with $\sum_{b=f(a)}^{g(a)} y_b = d$ for every $a$, $\sum_{a : f(a) \le b \le g(a)} w_a = d'$ for every $b$, and no two identical rows or identical columns. We prove by induction on $t + t'$ that $t = t'$ and $M = I_t$ (the $t \times t$ identity matrix):
1. Since column $1$ has positive sum $d' > 0$ and $f$ is non-decreasing, $f(1) = 1$. Let $q \ge 1$ be the largest index with $f(q) = 1$. For all $1 \le a \le q$, $\sum_{b=1}^{g(a)} y_b = d$; because every $y_b > 0$, this forces $g(1) = g(2) = \dots = g(q)$. Thus rows $1, \dots, q$ all equal $[1, g(1)]$. Since $M$ has distinct rows, $q = 1$, so row $1$ is the unique row covering column $1$, giving $w_1 = d'$ and $f(a) \ge 2$ for all $a \ge 2$.
2. If $g(1) \ge 2$, then row $1$ also covers column $2$, contributing $w_1 = d'$ to column $2$; since column $2$ has total weight $d'$ and every $w_a > 0$, no other row can cover column $2$. Thus column $1$ and column $2$ both have support $\{1\}$, contradicting distinct columns. Hence $g(1) = 1$, so row $1$ covers only column $1$ (giving $y_1 = d$), and column $1$ is covered only by row $1$ (giving $w_1 = d'$).
3. Deleting row $1$ and column $1$ leaves a $(t-1) \times (t'-1)$ matrix satisfying the exact same hypotheses (with $f, g$ still non-decreasing on $\{2, \dots, t\}$). By induction, $t = t'$, $M = I_t$, and $|A_a| = w_a = d' = |C_i|/t$, $|B_a| = y_a = d = |C_j|/t$ for every $a \in \{1, \dots, t\}$. $\square$

### Lemma 3.4 (Contiguous Block Separation in $\mathcal{S}_{\mathrm{pos}}$)
*Let $P \in \mathcal{S}_{\mathrm{pos}}$ with $2+2$-separating function $f: V \to \mathbb{R}$, and let $\tau: V \to \{1, \dots, n\}$ be any linear ordering compatible with $f$ ($f(u) < f(v) \implies \tau(u) < \tau(v)$). Let $P[C_i \to C_j] = \bigsqcup_{a=1}^t (A_a \times B_a)$ ($t \ge 2$) be any Type-3 pair of 2-WL color classes. Then:*
1. *For every $a \neq b \in \{1, \dots, t\}$, either $\max_{z \in A_a \cup B_a} f(z) < \min_{z' \in A_b \cup B_b} f(z')$ or $\max_{z' \in A_b \cup B_b} f(z') < \min_{z \in A_a \cup B_a} f(z)$.*
2. *Consequently, in the linear order $\tau$, each $A_a$ is a contiguous interval of $(C_i, \tau|_{C_i})$, each $B_a$ is a contiguous interval of $(C_j, \tau|_{C_j})$, and the left-to-right ordering of $A_1, \dots, A_t$ along $\tau|_{C_i}$ coincides with the left-to-right ordering of $B_1, \dots, B_t$ along $\tau|_{C_j}$.*

**Proof.**
Fix $a \neq b \in \{1, \dots, t\}$. By Lemma 3.2, $C_i$ and $C_j$ are antichains and $P[C_j \to C_i] = \emptyset$. Therefore, for any $x \in A_a$, $y \in B_a$, $x' \in A_b$, $y' \in B_b$, we have $x \prec_P y$, $x' \prec_P y'$, and all other four pairs among $\{x, y, x', y'\}$ are incomparable; hence $\{x \prec_P y,\; x' \prec_P y'\}$ is an induced $2+2$ in $P$.

Pick base elements $x_0 \in A_a, y_0 \in B_a, x'_0 \in A_b, y'_0 \in B_b$. By Definition 1.4, without loss of generality $\max(f(x_0), f(y_0)) < \min(f(x'_0), f(y'_0))$.
- For any $x \in A_a$, applying Definition 1.4 to $\{x \prec_P y_0,\; x'_0 \prec_P y'_0\}$ rules out $\max(f(x'_0), f(y'_0)) < \min(f(x), f(y_0))$ (since $f(y_0) < \min(f(x'_0), f(y'_0))$), forcing $f(x) < \min(f(x'_0), f(y'_0))$.
- Symmetrically, for any $y \in B_a$, $\{x_0 \prec_P y,\; x'_0 \prec_P y'_0\}$ forces $f(y) < \min(f(x'_0), f(y'_0))$.
- Now for any $x' \in A_b$ and $z \in A_a \cup B_a$: choosing $w \in A_a \cup B_a$ from the opposite side of $A_a \times B_a$ so $\{z, w\}$ is a comparable pair $\{x_1 \prec_P y_1\}$ with $x_1 \in A_a, y_1 \in B_a$, applying Definition 1.4 to $\{x_1 \prec_P y_1,\; x' \prec_P y'_0\}$ rules out $\max(f(x'), f(y'_0)) < \min(f(x_1), f(y_1))$ (since we already showed $\max(f(x_1), f(y_1)) < f(y'_0)$!), forcing $\max(f(x_1), f(y_1)) < f(x')$, hence $f(z) < f(x')$.
- Symmetrically, using $\{x_1 \prec_P y_1,\; x'_0 \prec_P y'\}$ for any $y' \in B_b$ forces $f(z) < f(y')$.

This proves (1). Because the inequalities in (1) are strict, $\tau$ strictly orders the blocks $A_a \cup B_a$ identically to $f$ regardless of how ties in $f$ are broken; (2) follows immediately. $\square$

### Lemma 3.5 (Laminarity and Superblock Decomposition of $H_{\mathrm{Type3}}$)
*Let $P \in \mathcal{S}_{\mathrm{pos}}$ be a 2-WL-stable poset on $n \ge 2$ vertices with vertex color classes $C_1, \dots, C_r$. Define the undirected graph $H_{\mathrm{Type3}}(P)$ on $V(P)$ whose edges are all pairs $\{u, v\}$ such that $u \prec_P v$ (or $v \prec_P u$) belongs to a Type-3 relation $P[C_i \to C_j]$ (or $P[C_j \to C_i]$). If $P$ has at least one Type-3 relation, then **every** connected component $K_\alpha$ of $H_{\mathrm{Type3}}(P)$ satisfies*
$$|K_\alpha| \le \lfloor n / 2 \rfloor.$$

**Proof.**
Let $\mathcal{G}_{\mathrm{col}}$ be the undirected graph on vertex set $\{C_1, \dots, C_r\}$ with an edge between $C_i$ and $C_j$ whenever $P[C_i \to C_j]$ or $P[C_j \to C_i]$ is Type-3. Clearly every connected component $K_\alpha$ of $H_{\mathrm{Type3}}(P)$ lies inside $\bigcup_{C_i \in \mathcal{M}} C_i$ for a single connected component $\mathcal{M}$ of $\mathcal{G}_{\mathrm{col}}$.
- If $\mathcal{M} = \{C_i\}$ is an isolated vertex of $\mathcal{G}_{\mathrm{col}}$ (no incident Type-3 edges), then every vertex $v \in C_i$ is isolated in $H_{\mathrm{Type3}}(P)$, so its component is $K = \{v\}$ of size $1 \le \lfloor n/2 \rfloor$ (since $n \ge 2$).
- Otherwise, $\mathcal{M}$ has at least one Type-3 edge. Let
  $$t^* := \min \bigl\{\, t(i, j) : (C_i, C_j) \text{ is a Type-3 edge in } \mathcal{M} \,\bigr\} \ge 2,$$
  and fix a linear ordering $\tau$ compatible with a $2+2$-separating function $f$ of $P$ (Lemma 3.4).

We prove by BFS induction from an edge $(C_{i_0}, C_{j_0})$ attaining $t(i_0, j_0) = t^*$ that for **every** color class $C_i \in \mathcal{M}$, the equivalence relation $\mathcal{E}^*(C_i)$ partitioning $(C_i, \tau|_{C_i})$ into $t^*$ equal-sized contiguous intervals $E^*_1(C_i) <_\tau E^*_2(C_i) <_\tau \dots <_\tau E^*_{t^*}(C_i)$ (each of size $|C_i| / t^*$, so $t^* \mid |C_i|$) is **2-WL-definable**, AND every Type-3 edge $(C_i, C_j)$ in $\mathcal{M}$ maps $E^*_q(C_i)$ exclusively to $E^*_q(C_j)$ for each $q \in \{1, \dots, t^*\}$.

1. **Base vertex $C_{i_0}$:** Let $R_0 \subseteq C_{i_0} \times C_{j_0}$ be the Type-3 relation achieving $t^*$ blocks (either $P[C_{i_0} \to C_{j_0}]$ or $P[C_{j_0} \to C_{i_0}]^\top$). Then $R_0 \in \mathcal{A}(\chi_2)$, so the block-equivalence relation $R_0 \circ R_0^\top$ on $C_{i_0}$ belongs to $\mathcal{A}(\chi_2)$ by Lemma 3.1(2, 3). By Lemma 3.4(2), its $t^*$ equivalence classes are equal-sized contiguous intervals of $(C_{i_0}, \tau|_{C_{i_0}})$, so $R_0 \circ R_0^\top = \mathcal{E}^*(C_{i_0})$.

2. **Inductive step along any Type-3 edge $(C_i, C_j)$ in $\mathcal{M}$:** Assume $\mathcal{E}^*(C_i) \in \mathcal{A}(\chi_2)$ partitions $(C_i, \tau|_{C_i})$ into $t^*$ equal-sized contiguous intervals $E^*_1(C_i) <_\tau \dots <_\tau E^*_{t^*}(C_i)$. Let $R \subseteq C_i \times C_j$ be the Type-3 relation on $(C_i, C_j)$ with $t = t(i, j) \ge t^*$ blocks $A_1 \times B_1 \sqcup \dots \sqcup A_t \times B_t$ indexed left-to-right in $\tau$ (Lemma 3.4(2)).
   - **Laminarity on $C_i$:** The block-equivalence relation $\mathcal{A} := R \circ R^\top$ on $C_i$ belongs to $\mathcal{A}(\chi_2)$ and partitions $(C_i, \tau|_{C_i})$ into $t$ equal-sized contiguous intervals of size $|C_i|/t$. Consider the $\tau$-minimum vertex $u_1 \in C_i$. Since $t \ge t^*$ implies $|C_i|/t \le |C_i|/t^*$, the leftmost block $A_1$ of $\mathcal{A}$ is contained in the leftmost block $E^*_1(C_i)$ of $\mathcal{E}^*(C_i)$; hence
     $$\bigl|\{v \in C_i : (u_1, v) \in \mathcal{E}^*(C_i) \cap \mathcal{A}\}\bigr| = |A_1| = |C_i|/t.$$
     By Lemma 3.1(1, 4), $\mathcal{E}^*(C_i) \cap \mathcal{A} \in \mathcal{A}(\chi_2)$ has constant out-degree across all $u \in C_i$. Therefore every $u \in C_i$ satisfies $|\mathcal{E}^*(u) \cap \mathcal{A}(u)| = |C_i|/t = |\mathcal{A}(u)|$, i.e., $\mathcal{A}(u) \subseteq \mathcal{E}^*(u)$. Thus $\mathcal{A}$ refines $\mathcal{E}^*(C_i)$: $t^*$ divides $t$, and each $E^*_q(C_i)$ ($1 \le q \le t^*$) is the union of the $q$-th contiguous group of $t/t^*$ blocks $A_a$.
   - **Push-forward to $C_j$:** Define $\mathcal{E}_{\mathrm{push}} := R^\top \circ (\mathcal{E}^*(C_i) \circ R) \subseteq C_j \times C_j$. By Lemma 3.1(2, 3), $\mathcal{E}_{\mathrm{push}} \in \mathcal{A}(\chi_2)$. Since $R$ pairs $A_a \leftrightarrow B_a$ preserving the left-to-right $\tau$-order (Lemma 3.4(2)), the equivalence classes of $\mathcal{E}_{\mathrm{push}}$ are precisely the $t^*$ contiguous groups of $t/t^*$ blocks $B_a$ in $(C_j, \tau|_{C_j})$, each of size $(t/t^*) \cdot (|C_j|/t) = |C_j|/t^*$. Thus $\mathcal{E}_{\mathrm{push}} = \mathcal{E}^*(C_j)$ (independent of the path from $C_{i_0}$!), and every edge of $R$ links $E^*_q(C_i)$ exclusively to $E^*_q(C_j)$ for the same index $q \in \{1, \dots, t^*\}$.

Consequently, the $t^*$ superblocks $S_q := \bigcup_{C_i \in \mathcal{M}} E^*_q(C_i)$ ($q = 1, \dots, t^*$) are pairwise disconnected in $H_{\mathrm{Type3}}(P)$, and each has equal size
$$|S_q| = \frac{1}{t^*} \sum_{C_i \in \mathcal{M}} |C_i| \le \frac{n}{t^*} \le \left\lfloor \frac{n}{2} \right\rfloor.$$
Every connected component $K_\alpha$ of $H_{\mathrm{Type3}}(P)$ inside $\mathcal{M}$ lies inside a single $S_q$, so $|K_\alpha| \le \lfloor n/2 \rfloor$. $\square$

---

## 4. Algorithms `Canon2WL` and `CanonGraph`, Correctness, and Complexity

### 4.1. Canonical Poset Labeling `Canon2WL(P, χ)`

**Input:** A colored poset $(P, \chi)$ with $P \in \mathcal{S}_{\mathrm{pos}}$ on $n$ vertices.  
**Output:** A vertex ordering $\sigma = (v_1, \dots, v_n)$ of $V(P)$.

1. If $n \le 1$, return the unique ordering of $V(P)$.
2. Run canonical 2-WL on $(P, \chi)$ until stabilization, obtaining diagonal colors $\chi^*(v) = \chi_2(v, v)$ and color classes $C_1, \dots, C_r$ ordered by increasing canonical color ID.
3. Classify every ordered pair $(C_i, C_j)$ ($i \neq j$) as Empty, Complete, or Type-3 (Lemma 3.3).
4. **Base case:** If there are no Type-3 pairs, concatenate $C_1, C_2, \dots, C_r$ in order (within each $C_i$ arbitrarily) and return the resulting ordering $\sigma$.
5. **Recursive case:** Form $H_{\mathrm{Type3}}(P)$ and compute its connected components $K_1, \dots, K_m$. (By Lemma 3.5, every $|K_\alpha| \le \lfloor n/2 \rfloor$, and by Lemma 2.3(1), each $P[K_\alpha] \in \mathcal{S}_{\mathrm{pos}}$.)
   - For each $\alpha \in \{1, \dots, m\}$, recursively compute $\sigma_\alpha := \mathrm{Canon2WL}(P[K_\alpha], \chi^*|_{K_\alpha})$, and form the component signature
     $$\mathrm{sig}(\alpha) := \bigl(\,|K_\alpha|,\; (\chi^*(\sigma_\alpha(a)))_{a=1}^{|K_\alpha|},\; (\mathbf{1}[\sigma_\alpha(a) \prec_P \sigma_\alpha(b)])_{a,b=1}^{|K_\alpha|}\,\bigr).$$
   - Sort the components $K_1, \dots, K_m$ in lexicographically non-decreasing order of $\mathrm{sig}(\alpha)$ to obtain $K_{\pi(1)}, \dots, K_{\pi(m)}$, and return the concatenated ordering $\sigma := \sigma_{\pi(1)} \Vert \dots \Vert \sigma_{\pi(m)}$.

For any ordering $\sigma$ of $(P, \chi)$, let $\mathrm{Mat}(P, \chi, \sigma) := \bigl((\chi(\sigma(a)))_{a=1}^n,\; (\mathbf{1}[\sigma(a) \prec_P \sigma(b)])_{a,b=1}^n\bigr)$.

**Theorem 4.1 (Correctness and Runtime of `Canon2WL`).**
*For any two colored posets $(P, \chi)$ and $(P', \chi')$ in $\mathcal{S}_{\mathrm{pos}}$, letting $\sigma = \mathrm{Canon2WL}(P, \chi)$ and $\sigma' = \mathrm{Canon2WL}(P', \chi')$:*
1. *$(P, \chi) \cong (P', \chi') \iff \mathrm{Mat}(P, \chi, \sigma) = \mathrm{Mat}(P', \chi', \sigma')$; and when equality holds, $\varphi := \sigma' \circ \sigma^{-1}$ is an explicit isomorphism $(P, \chi) \xrightarrow{\sim} (P', \chi')$.*
2. *`Canon2WL` runs in $O(n^3 \log n)$ time using $O(n^3 \log n)$ 2-WL refinement (or $O(n^5 \log n)$ time using naive 2-WL).*

**Proof.**
1. *Soundness ($\Leftarrow$):* If $\mathrm{Mat}(P, \chi, \sigma) = \mathrm{Mat}(P', \chi', \sigma')$, then $\varphi = \sigma' \circ \sigma^{-1}$ directly preserves $\chi$ and $\prec_P$ by definition of $\mathrm{Mat}$.

   *Completeness ($\Rightarrow$):* Suppose $\psi: (P, \chi) \xrightarrow{\sim} (P', \chi')$ is an isomorphism. We proceed by strong induction on $n$. Because 2-WL is canonical (round-by-round lexicographic relabeling depends only on isomorphism class), $\psi$ preserves $\chi_2$ identically: $\chi_2^P(u, v) = \chi_2^{P'}(\psi(u), \psi(v))$ for all $u, v \in V(P)$. Thus $P$ and $P'$ have the same canonical diagonal color IDs $d_1 < \dots < d_r$, $\psi(C_i) = C'_i$ for all $i$, and every pair $(C_i, C_j)$ has the exact same Empty/Complete/Type-3 status as $(C'_i, C'_j)$.
   - In the *base case* (no Type-3 pairs), every $C_i$ is an antichain (Lemma 3.2(1)), $\chi$ is constant on $C_i$ (as $\chi^*$ refines $\chi$), and $u \prec_P v$ for $u \in C_i, v \in C_j$ depends only on whether $(C_i, C_j)$ is Complete. Hence any ordering listing $C_1, \dots, C_r$ yields the same $\mathrm{Mat}$ as listing $C'_1, \dots, C'_r$.
   - In the *recursive case*, $\psi$ is an isomorphism $H_{\mathrm{Type3}}(P) \xrightarrow{\sim} H_{\mathrm{Type3}}(P')$, inducing a bijection $\tau: \{1, \dots, m\} \to \{1, \dots, m\}$ with $\psi|_{K_\alpha}: (P[K_\alpha], \chi^*|_{K_\alpha}) \xrightarrow{\sim} (P'[K'_{\tau(\alpha)}], \chi'^*|_{K'_{\tau(\alpha)}})$. Since every $|K_\alpha| \le \lfloor n/2 \rfloor < n$ (Lemma 3.5), the induction hypothesis implies $\mathrm{sig}_P(\alpha) = \mathrm{sig}_{P'}(\tau(\alpha))$ for all $\alpha$. Thus the sorted sequences of signatures are identical: for every $s \in \{1, \dots, m\}$, $\mathrm{sig}_P(\pi(s)) = \mathrm{sig}_{P'}(\pi'(s))$.
     Let $p, q \in \{1, \dots, n\}$ correspond to vertices $x = \sigma(p), y = \sigma(q)$ in $P$ and $x' = \sigma'(p), y' = \sigma'(q)$ in $P'$.
     - Position $p$ belongs to the same sorted component index $s$ and local offset $a$ in both $\sigma$ and $\sigma'$. Equal component signatures give $\chi^*(x) = \chi'^*(x')$, so $x \in C_i \iff x' \in C'_i$ (and hence $\chi(x) = \chi'(x')$).
     - If $p$ and $q$ belong to the *same* component $s$, equal component signatures immediately give $\mathbf{1}[x \prec_P y] = \mathbf{1}[x' \prec_{P'} y']$.
     - If $p$ and $q$ belong to *different* components $s \neq s'$ (with $x \in C_i, y \in C_j$ and $x' \in C'_i, y' \in C'_j$), then $(x, y)$ cannot be a Type-3 edge (otherwise $x, y$ would lie in the same component of $H_{\mathrm{Type3}}(P)$!), and similarly $(x', y')$ cannot be a Type-3 edge. Thus $x \prec_P y \iff (C_i, C_j)\text{ is Complete} \iff (C'_i, C'_j)\text{ is Complete} \iff x' \prec_{P'} y'$.
     Therefore $\mathrm{Mat}(P, \chi, \sigma) = \mathrm{Mat}(P', \chi', \sigma')$.

2. *Runtime:* Let $W(n) = C n^c \log(n + 2)$ ($c \ge 2$) bound the non-recursive work at a node of size $n$ (2-WL stabilization plus $O(n^2)$ Type-3 classification, component extraction, and sorting signatures of total size $\sum_\alpha |K_\alpha|^2 \le n^2$). Using Hopcroft-style smaller-half color splitting on pairs (Immerman–Lander 1990; explicit $O(n^{k+1} \log n)$ runtime proof in Immerman–Sengupta 2019, `arXiv:1907.09582`), each of the $n^2$ ordered pairs enters a smaller split class at most $\log_2(n^2) = O(\log n)$ times, each triggering $O(n)$ triple updates $(u, w, v)$, giving $W(n) = O(n^3 \log n)$ ($c = 3$); with the elementary round-by-round 2-WL implementation of Section 3.1 (at most $n^2$ rounds, $O(n^3 \log n)$ per round), $W(n) = O(n^5 \log n)$ ($c = 5$). Since $\sum_{\alpha=1}^m |K_\alpha| = n$ and $|K_\alpha| \le n/2$ (Lemma 3.5), assuming inductively $T(k) \le 2 W(k)$ for $k < n$ gives
   $$\sum_{\alpha=1}^m T(|K_\alpha|) \le 2 C \log(n+2) \sum_{\alpha=1}^m |K_\alpha|^c \le 2 C \log(n+2) \left(\frac{n}{2}\right)^{c-1} \sum_{\alpha=1}^m |K_\alpha| = 2^{2-c} W(n) \le W(n),$$
   so $T(n) \le W(n) + W(n) = 2 W(n) = O(W(n))$. $\square$

### 4.2. Full Graph Canonical Labeling `CanonGraph(G)` via Modular Decomposition

Given an unlabeled abstract graph $G = (V, E) \in \mathcal{S}$ on $n$ vertices:
1. Compute the canonical modular decomposition tree $T(G)$ (Gallai 1967; linear time $O(n + m)$ by McConnell–Spinrad 1999, or elementary $O(n^3)$). Each internal node $M$ of $T(G)$ is **Parallel** (disjoint union of children), **Series** (join of children), or **Prime** (quotient graph $Q_M$ on $s \ge 4$ children has no nontrivial modules).
2. Bottom-up on $T(G)$, compute for each node $M$ a canonical vertex ordering $\sigma_M$ of $G[M]$ and its induced canonical adjacency matrix $A_M = (|M|, (\mathbf{1}[\sigma_M(a)\sigma_M(b) \in E])_{a,b=1}^{|M|})$:
   - **Leaf** $\{v\}$: $\sigma_M := (v)$.
   - **Parallel / Series** node with children $M_1, \dots, M_s$: sort children lexicographically by $A_{M_i}$ and concatenate $\sigma_M := \sigma_{M_{\pi(1)}} \Vert \dots \Vert \sigma_{M_{\pi(s)}}$.
   - **Prime** node with quotient $Q$ on children $M_1, \dots, M_s$ ($s \ge 4$):
     - Assign each quotient vertex $u \in V(Q)$ the integer color $\chi(u) \in \{0, \dots, s-1\}$ equal to the rank of $A_{M_u}$ in the sorted deduplicated list of $\{A_{M_1}, \dots, A_{M_s}\}$.
     - Since $Q$ is an induced subgraph of $G \in \mathcal{S}$, by Lemma 2.3(3) $Q \in \mathcal{S}$, so $Q$ is a prime cocomparability graph and $\overline{Q}$ is a prime comparability graph. By **Gallai's Theorem (1967)** (see also Golumbic 2004, Ch. 5, §§5.1–5.2), $\overline{Q}$ has a **unique transitive orientation $F$ up to complete reversal $F^{-1}$** (computable in $O(s^2)$ time by McConnell–Spinrad 1999, or elementary $O(s^3)$ implication-class BFS).
     - Moreover, since $Q = G(P_0)$ for some $P_0 \in \mathcal{S}_{\mathrm{pos}}$ and $P_0$ is a transitive orientation of $\overline{Q}$, we must have $F \in \{P_0, P_0^{\mathrm{rev}}\}$; hence by Lemma 2.3(2), **both $F$ and $F^{-1}$ belong to $\mathcal{S}_{\mathrm{pos}}$**!
     - Run $\sigma^{(1)} := \mathrm{Canon2WL}(F, \chi)$ and $\sigma^{(2)} := \mathrm{Canon2WL}(F^{-1}, \chi)$. Each $\sigma^{(k)}$ induces a full ordering $\tilde{\sigma}^{(k)}$ of $M$ by concatenating $\sigma_{M_{\sigma^{(k)}(1)}} \Vert \dots \Vert \sigma_{M_{\sigma^{(k)}(s)}}$ and an adjacency matrix $A^{(k)}$ of $G[M]$. Select $\sigma_M := \tilde{\sigma}^{(k^*)}$ minimizing $A^{(k)}$ lexicographically over $k \in \{1, 2\}$.

**Theorem 4.2 (Main Theorem — Proof Completed).**
*For any two unlabeled graphs $G_1, G_2 \in \mathcal{S}$ (in particular, any two simple-triangle graphs or any two parallelogram / bounded tolerance graphs):*
1. *$G_1 \cong G_2 \iff A_{\mathrm{root}}(G_1) = A_{\mathrm{root}}(G_2)$, and when equal, $\sigma_{\mathrm{root}}(G_2) \circ \sigma_{\mathrm{root}}(G_1)^{-1}$ is an explicit isomorphism $G_1 \xrightarrow{\sim} G_2$.*
2. *`CanonGraph` runs in $O(n^3 \log n)$ total time (or $O(n^5 \log n)$ with naive 2-WL), without needing any geometric representation of $G_1$ or $G_2$.*

**Proof.**
1. Soundness ($\Leftarrow$) is immediate from the explicit bijection. For completeness ($\Rightarrow$), an isomorphism $\varphi: G_1 \xrightarrow{\sim} G_2$ induces a type-preserving isomorphism $T(G_1) \xrightarrow{\sim} T(G_2)$. By bottom-up induction on $T(G_1)$, corresponding child modules have identical canonical adjacency matrices $A_M$. Parallel and Series nodes preserve $A_M$ by canonical sorting. At corresponding Prime nodes $Q_1, Q_2$, the induced isomorphism $Q_1 \xrightarrow{\sim} Q_2$ preserves the multiset of child matrices (hence preserves the rank coloring $\chi$) and maps the unique unordered pair $\{F_1, F_1^{-1}\}$ onto $\{F_2, F_2^{-1}\}$. By Theorem 4.1(1), the unordered pair $\{A^{(1)}(Q_1), A^{(2)}(Q_1)\}$ equals $\{A^{(1)}(Q_2), A^{(2)}(Q_2)\}$, so their lexicographic minimum $A_M$ is identical.
2. The modular decomposition tree $T(G)$ has at most $2n - 1$ nodes and $\sum_{Q\text{ prime}} |V(Q)| \le 2n$. By Theorem 4.1(2), the sum of `Canon2WL` times over all prime nodes is at most $\sum_Q O(|V(Q)|^3 \log |V(Q)|) = O(n^3 \log n)$ (resp. $O(n^5 \log n)$ naive). Computing and sorting canonical adjacency matrices of sizes $|M_i|^2$ at each of the at most $2n - 1$ internal nodes takes at most $O(|M|^2 \log n)$ per node, summing to $O(n^3 \log n)$. Together with Lemmas 2.1 and 2.2 (and Fact 1.2), this proves the Main Theorem. $\square$

---

## 5. Exact Boundary Witness for Triangle Graphs ($\mathrm{PI}^* \not\subseteq \mathcal{S}$)

To document precisely why **triangle graphs ($\mathrm{PI}^*$)** remain an explicit Non-Claim, consider Takaoka's height-3 poset $P(C_4)$ on 8 vertices $A = \{a_0, a_1\}$, $C = \{c_{00}, c_{01}, c_{10}, c_{11}\}$, $B = \{b_0, b_1\}$ with $a_i \prec b_j$ for all $i, j \in \{0, 1\}$ and $a_i \prec c_{ij} \prec b_j$ for all $(i, j) \in \{0, 1\}^2$.

**Proposition 5.1.** *$P(C_4)$ is a triangle ($\mathrm{PI}^*$) poset, yet $P(C_4) \notin \mathcal{S}_{\mathrm{pos}}$ and $H_{\mathrm{Type3}}(P(C_4))$ is a single connected component of size $8$.*

**Proof.**
1. *$\mathrm{PI}^*$ representation:* Assigning $(l_1, r_1, l_2, r_2)$ as
   - $a_0 = (0, 197, 0, 0)$, $a_1 = (0, 0, 0, 197)$,
   - $c_{00} = (198, 198, 1, 199)$, $c_{01} = (199, 199, 1, 1)$, $c_{10} = (1, 1, 199, 199)$, $c_{11} = (1, 199, 198, 198)$,
   - $b_0 = (199, 200, 200, 200)$, $b_1 = (200, 200, 199, 200)$
   satisfies $l_1 = r_1$ or $l_2 = r_2$ for every vertex (all 8 shapes are valid triangles!) and realizes $P(C_4)$ exactly. (Similarly, `verify.py` certifies an exact integer $\mathrm{PI}^*$ representation of the 12-vertex Takaoka poset $P(C_6)$.)
2. *Non-separability ($P(C_4) \notin \mathcal{S}_{\mathrm{pos}}$):* Suppose $f: V \to \mathbb{R}$ separates every induced $2+2$ of $P(C_4)$. Applying Definition 1.4 to the induced $2+2$ $\{a_0 \prec c_{00},\; a_1 \prec c_{10}\}$, assume WLOG $f(a_0) < f(a_1)$. Then the induced $2+2$'s $\{a_0 \prec c_{00},\; a_1 \prec c_{11}\}$ and $\{a_0 \prec c_{01},\; a_1 \prec c_{10}\}$ force both $f(c_{00}) < f(c_{11})$ and $f(c_{01}) < f(c_{10})$. Now apply Definition 1.4 to $\{c_{00} \prec b_0,\; c_{11} \prec b_1\}$ and $\{c_{10} \prec b_0,\; c_{01} \prec b_1\}$:
   - If $f(b_0) < f(b_1)$, then $\{c_{10} \prec b_0,\; c_{01} \prec b_1\}$ forces $f(c_{10}) < f(c_{01})$, contradicting $f(c_{01}) < f(c_{10})$.
   - If $f(b_1) < f(b_0)$, then $\{c_{00} \prec b_0,\; c_{11} \prec b_1\}$ forces $f(c_{11}) < f(c_{00})$, contradicting $f(c_{00}) < f(c_{11})$.
   (Equality $f(b_0) = f(b_1)$ is already excluded by $\{c_{00} \prec b_0,\; c_{11} \prec b_1\}$.) Contradiction!
3. *Connected $H_{\mathrm{Type3}}$:* By symmetry, $A, C, B$ are three 2-WL color classes, and $P[A \to C]$ (2 blocks of size 2) and $P[C \to B]$ (2 crossing blocks of size 2) are both Type-3, connecting all 8 vertices into one component in $H_{\mathrm{Type3}}(P(C_4))$. $\square$

---

## 6. Mechanical Verification

The self-contained zero-float Python script [`verify.py`](verify.py) (pure stdlib; zero floats, `/`, `//`, `**`; passes `.venv/bin/python -B -W error -u verify.py` with exit `0` and `AST_BAD: []`) certifies:
- **Suite A (Simple-Triangle / $\mathrm{PI}$):** 110 $\mathrm{PI}$ graphs (random distinct/coincident apices up to $n = 20$, prime $S_m \times S_m$ graphs `Ex3_PI(3..5)`, prime depth-2 recursive `PrimeDepth2_PI`, and the 12-vertex prime multi-$G^+$-component $\mathrm{PI}$ graph), certifying exact apex perturbation, 1,602 induced $2+2$ separations, Gallai uniqueness, Claim 2 & Claim 4 (`2 * max_sz <= n`), canonical invariance under random relabelings, and explicit recovered isomorphisms.
- **Suite B (Parallelogram / Bounded Tolerance):** 109 parallelogram graphs (105 direct bounded-tolerance instances certifying the exact Golumbic–Monma–Trotter bijection + 4 prime positive-width symmetric/depth-2 parallelogram graphs `Ex3_Para(3..5)` and `PrimeDepth2_Para`), certifying 267 induced $2+2$ strict shift separations, Claim 2 & Claim 4, canonical invariance, and explicit recovered isomorphisms.
- **Suite C (Brute-Force GI Agreement):** Exhaustive brute-force GI verification on 34 same-degree-sequence non-isomorphic pairs (15 $\mathrm{PI}$, 19 parallelogram) and 138 same-degree-sequence isomorphic pairs.
- **Suite D ($\mathrm{PI}^*$ Non-Claim Witness):** Exact integer $\mathrm{PI}^*$ representations of $H(C_4)$ ($n=8$) and $H(C_6)$ ($n=12$), full connected $H_{\mathrm{Type3}}$, and exhaustive verification over all $8! = 40{,}320$ permutations that $H(C_4)$ admits no $2+2$-separating linear ordering.

---

## References

1. A. Takaoka, *Graph isomorphism completeness for trapezoid graphs*, `arXiv:1503.06929v1` / *IEICE Trans. Fundamentals* **E98.A**(8):1838–1840 (2015), `doi:10.1587/transfun.E98.A.1838`.
2. A. Takaoka, *A vertex ordering characterization of simple-triangle graphs*, `arXiv:1611.09003` / *Discrete Mathematics* **341**(12):3281–3287 (2018).
3. A. Takaoka, *A recognition algorithm for simple-triangle graphs*, `arXiv:1710.06559` / *Discrete Applied Mathematics* **282**:196–207 (2020).
4. A. Takaoka, *Linear-semiorders and their incomparability graphs*, `arXiv:1907.07845v2` (2019/2021).
5. M. C. Golumbic, C. L. Monma, and W. T. Trotter, *Tolerance graphs*, *Discrete Applied Mathematics* **9**(2):157–170 (1984).
6. K. P. Bogart, P. C. Fishburn, G. Isaak, and L. Langley, *Proper and unit tolerance graphs*, *Discrete Applied Mathematics* **60**(1–3):99–117 (1995).
7. T. Gallai, *Transitiv orientierbare Graphen*, *Acta Math. Acad. Sci. Hungar.* **18**(1–2):25–66 (1967).
8. M. C. Golumbic, *Algorithmic Graph Theory and Perfect Graphs* (2nd ed.), Annals of Discrete Mathematics **57**, Elsevier (2004).
9. R. M. McConnell and J. P. Spinrad, *Modular decomposition and transitive orientation*, *Discrete Mathematics* **201**(1–3):189–241 (1999).
10. N. Immerman and E. Lander, *Describing graphs: A first-order approach to graph canonization*, in *Complexity Theory Retrospective*, Springer, pp. 59–81 (1990).
11. N. Immerman and R. Sengupta, *The $k$-dimensional Weisfeiler-Leman algorithm*, `arXiv:1907.09582` (2019).
12. G. B. Mertzios, I. Sau, and S. Zaks, *The recognition of tolerance and bounded tolerance graphs*, `arXiv:1001.3251` / *SIAM J. Comput.* **40**(5):1234–1257 (2011).
13. G. B. Mertzios, *The recognition of simple-triangle graphs and of linear-interval orders is polynomial*, `arXiv:1210.4352` / *SIAM J. Discrete Math.* **29**(3):1150–1185 (2015).
