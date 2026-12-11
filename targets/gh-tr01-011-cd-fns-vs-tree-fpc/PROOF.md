# Constant-Depth $\mathcal{F}\text{-}\mathcal{NS}$ Polynomially Simulates Tree-Like Constant-Depth $\mathcal{F}\text{-}\mathcal{PC}$

## Problem Statement and Main Results

In *Algebraic proof systems over formulas* (D. Grigoriev and E. A. Hirsch, `ECCC TR01-011`, Jan. 2001, §8, p. 16; published in *Theoretical Computer Science* 303(1):83–102, 2003, §8), Grigoriev and Hirsch introduced the Cook–Reckhow formula-based algebraic proof systems $\mathcal{F}\text{-}\mathcal{PC}$ and $\mathcal{F}\text{-}\mathcal{NS}$ together with their constant-depth (unbounded-arity $+/\cdot$) versions. In §4 (`TR01-011` Theorem 2; `GH03` Theorem 6), they proved that unbounded-depth $\mathcal{F}\text{-}\mathcal{NS}$ is polynomially equivalent to tree-like unbounded-depth $\mathcal{F}\text{-}\mathcal{PC}$, and in §8 they asked:

> *"We know even less about constant-depth $\mathcal{F}\text{-}\mathcal{NS}$. Does it simulate tree-like constant-depth $\mathcal{F}\text{-}\mathcal{PC}$?"*

We resolve this question **affirmatively** over every field $\mathbb{F} \in \{\mathbb{Q}\} \cup \{\mathbb{Z}_p : p \text{ prime}\}$ (in fact, over any commutative ring with unity $1$), establishing a full polynomial equivalence with small constant additive depth overhead, and we also isolate an exact-depth-$k$ syntactic obstruction showing that additive depth overhead $+O(1)$ is unavoidable.

### Summary of Theorems

Let $\mathbb{F}$ be $\mathbb{Q}$ or $\mathbb{Z}_p$ ($p$ prime), let $k \ge 3$ be a fixed integer, and let $\mathcal{F} = \{F_1, \dots, F_m\}$ be an insolvable system of algebraic formulas over $\mathbb{F}$ of depth at most $k - 1$ and total bit-size $S_F = \sum_{i=1}^m |F_i|$. Suppose $\pi$ is a tree-like depth-$k$ $\mathcal{F}\text{-}\mathcal{PC}$ proof of $1$ from $\mathcal{F}$ of total bit-size $S$.

- **Theorem 1 (Main Theorem — Constant-Depth Polynomial Simulation).**
  There is a deterministic polynomial-time algorithm compiling $\pi$ into a constant-depth $\mathcal{F}\text{-}\mathcal{NS}$ proof of $1$ from $\mathcal{F}$ under **both** standard formalizations of `TR01-011` §2.3:
  1. **Formalization A** (arbitrary-arity $+/\cdot$ formulas bounded by raw tree height, using *only* the exact binary primitive rules `(2.2)–(2.8)` of `TR01-011`/`GH03` together with associative slice flattening/grouping): the compiled $\mathcal{F}\text{-}\mathcal{NS}$ proof has raw tree height at most **$k + 4$** (alternation depth at most **$k + 3$**) and total bit-size $O(S_F^2 + S_F S^2 + S^4)$.
  2. **Formalization B** (strictly alternating unbounded-arity $\Sigma/\Pi$-formulas with arbitrary-arity primitive rules): the compiled $\mathcal{F}\text{-}\mathcal{NS}$ proof has depth at most **$k + 3$** (with every intermediate formula after expanding $\sum_{i=1}^m F_i G_i$ having depth at most **$k + 2$**) and total bit-size $O(S_F^2 + S_F S^2 + S^3)$.

- **Corollary 1 (Constant-Depth Polynomial Equivalence).**
  Conversely, every depth-$d$ $\mathcal{F}\text{-}\mathcal{NS}$ proof of size $S$ compiles in deterministic polynomial time into a tree-like depth-$d$ $\mathcal{F}\text{-}\mathcal{PC}$ proof in Formalization B (and tree-like depth-$(d+1)$ in unflattened-binary Formalization A) of size $O(S^2)$. Hence, over every field $\mathbb{F}$, constant-depth $\mathcal{F}\text{-}\mathcal{NS}$ and tree-like constant-depth $\mathcal{F}\text{-}\mathcal{PC}$ are **polynomially equivalent**.

- **Proposition 2 (Exact-Depth-$k$ Syntactic Obstruction).**
  For every integer $k \ge 3$ and every field $\mathbb{F}$, there is an explicit insolvable system $\{F_1, F_2\}$ of depth-$(k-1)$ algebraic formulas that admits an $O(2^k)$-size tree-like depth-$k$ $\mathcal{F}\text{-}\mathcal{PC}$ proof, yet admits **no** depth-$k$ $\mathcal{F}\text{-}\mathcal{NS}$ proof of *any* size, because every semantically valid Nullstellensatz starting formula $F_1 G_1 + F_2 G_2$ has depth at least $k + 1$. Thus the $+O(1)$ additive depth overhead is necessary, confirming that constant-depth simulation ($k \mapsto k + O(1)$, matching `TR01-011` §5) is the unique well-posed interpretation of the question.

### Why `TR01-011` Theorem 2 Fails at Constant Depth, and the Key Idea

In `TR01-011` §4 (`GH03` §4), Theorem 2 converts a tree-like $\mathcal{F}\text{-}\mathcal{PC}$ proof $\pi$ into $\mathcal{F}\text{-}\mathcal{NS}$ in two stages: first it pushes *all* primitive-rule steps after *all* main $\mathcal{F}\text{-}\mathcal{PC}$ rules `(2.1)` to obtain a single formula $T$ whose syntactic tree mirrors the derivation tree $T_\pi$, and then it constructs the multipliers $G_i = M_i(\pi_T)$ recursively along $T_\pi$. Whenever $\pi$ alternates additions and multiplications along a path of length $L$ (simplifying back to depth $k$ after each step), both $T$ and $G_i = M_i(\pi_T)$ have alternation depth $\Omega(L)$, completely destroying constant depth.

**Key Idea (Flat Frontier Simulation).** We *never* form $T$. Instead:
1. For each node $v$ of the proof tree $T_\pi$, let $P(v)$ be the ordered sequence of strict ancestors of $v$ that apply the multiplication rule `(2.1b)`. Define the **flat path multiplier** $W_v$ to be the single unbounded-arity product of the multiplier factors contributed by every $w \in P(v)$, terminated by a sentinel factor $1$. Because $T_\pi$ is a tree, each multiplication node appears at most once on $P(v)$, so $|W_v| = O(S)$ and $\mathrm{ht}(W_v) \le k$.
2. Define each Nullstellensatz multiplier $G_i$ as the **flat sum** of $W_\ell$ over all leaves $\ell$ of $T_\pi$ labeled by axiom $F_i$ (or $0$ if $F_i$ is unused). Then $\mathrm{ht}(G_i) \le k + 1$ and $\sum_{i=1}^m |G_i| = O(m + S^2)$.
3. Starting from $\sum_{i=1}^m F_i G_i$, we expand each $F_i G_i$ into leaf terms $F_{a(\ell)} \cdot W_\ell$, eliminate unused $F_i \cdot 0$ terms, and sort the $L$ leaf terms into the left-to-right DFS leaf order of $T_\pi$.
4. We then traverse the internal nodes of $T_\pi$ in **post-order**, maintaining an active antichain (frontier) $\mathcal{F} \subseteq V(T_\pi)$ via the **flat frontier sum**
   $$\Phi(\mathcal{F}) \;=\; \sum_{v \in \mathcal{F}} A_v \cdot W_v.$$
   Crucially, primitive rules of $\pi$ are **interleaved in place** on $A_v$ inside $\Phi(\mathcal{F})$ while $A_v$ still has depth $\le k$:
   - An **addition node** $v$ merges two *immediately adjacent* frontier terms $A_{u_1} \cdot W_v + A_{u_2} \cdot W_v$ into $A_v \cdot W_v$ by factoring out their identical multiplier $W_v$.
   - A **multiplication node** $v$ ($A_v = A_u \cdot Q_v$) reassociates $A_u \cdot (Q_v \cdot W_v) \to (A_u \cdot Q_v) \cdot W_v = A_v \cdot W_v$ (zero steps in strictly alternating syntax!).
   - A **primitive-rule node** $v$ ($A_u \to A_v$) applies the rule directly to $A_u$ inside $A_u \cdot W_v$ (using a 2-step `Expand` + `Factor` sandwich in strictly alternating syntax when a root distributivity/factoring step crosses a $\cdot$-boundary).
   At the root $r$, $\mathcal{F} = \{r\}$, $A_r = 1$, $W_r = 1$, and one multiplicative-unit step $1 \cdot 1 \to 1$ completes the $\mathcal{F}\text{-}\mathcal{NS}$ proof. Every intermediate formula has size $O(S_F + S^2)$ and depth at most $k + O(1)$.

---

## 1. Formal Definitions (`TR01-011` / `GH03` §2.1–§2.3)

Fix a ground field $\mathbb{F} \in \{\mathbb{Q}\} \cup \{\mathbb{Z}_p : p \text{ prime}\}$ and a set of indeterminates $X$. Constants from $\mathbb{F}$ are encoded in binary (rationals as pairs of binary integers).

> **Note on `TR01-011` vs. `GH03` (*TCS* 2003) rule numbering.** In `TR01-011` §2.1 (pp. 4–5), the prose explicitly includes commutativity (*"yielding associativity, commutativity, distributivity, etc."*) and uses it on pp. 3 and 5, while displaying equations `(2.2)–(2.7)`. In the journal version `GH03` §2.1 (*TCS* 303(1):83–102, 2003), commutativity $(P+Q) \leftrightarrow (Q+P)$ and $(P\cdot Q) \leftrightarrow (Q\cdot P)$ is explicitly numbered `(2.4)`, yielding primitive rules `(2.2)–(2.8)`, and the sum index typo $i=0$ in `TR01-011` §2.2 is corrected to $\sum_{i=1}^m F_i G_i$. We follow `GH03`'s exact numbering `(2.1)–(2.8)` throughout. Notably, additive zero $(P + 0) \leftrightarrow P$ is *not* assumed as an axiom; we derive it explicitly from `(2.4)–(2.8)`.

### 1.1 Unbounded-Arity Formulas and Depth Measures

An *unbounded-arity algebraic formula* over $(\mathbb{F}, X)$ is a rooted ordered tree whose leaves are constants $c \in \mathbb{F}$ or variables $x \in X$ and whose internal nodes are labeled by $+$ or $\cdot$ with arity $r \ge 2$. Write $\mathrm{Add}(C_0, \dots, C_{r-1})$ and $\mathrm{Mul}(C_0, \dots, C_{r-1})$ for internal nodes.
- The **raw tree height** is $\mathrm{ht}(\text{leaf}) = 0$ and $\mathrm{ht}(\mathrm{op}(C_0, \dots, C_{r-1})) = 1 + \max_{0 \le j < r} \mathrm{ht}(C_j)$.
- A formula is **strictly alternating** if no $\mathrm{Add}$-node has an $\mathrm{Add}$-child and no $\mathrm{Mul}$-node has a $\mathrm{Mul}$-child. The **alternation depth** $\mathrm{adepth}(F)$ is the height of the unique strictly alternating formula obtained from $F$ by recursively collapsing nested same-operator gates. Clearly $\mathrm{adepth}(F) \le \mathrm{ht}(F)$, with equality for strictly alternating formulas.
- Define the single-layer flattening constructors:
  - $\mathrm{add\_flat}(P_1, \dots, P_r)$ collects the children of each $\mathrm{Add}$-argument and keeps non-$\mathrm{Add}$ arguments intact, returning the single element if length $1$ or an $\mathrm{Add}$-node otherwise;
  - $\mathrm{mul\_flat}(P_1, \dots, P_r)$ is defined analogously for $\mathrm{Mul}$.
  For a formula $P$, let $\mathrm{factors}(P) := (P_0, \dots, P_{t-1})$ if $P = \mathrm{Mul}(P_0, \dots, P_{t-1})$, and $\mathrm{factors}(P) := (P)$ otherwise.
- The **size** $|F|$ is the total bit-length of the encoding of $F$ (bounded below by the number of tree nodes and including binary encodings of constants).

### 1.2 Two Formalizations of Constant-Depth $\mathcal{F}\text{-}\mathcal{PC}$ and $\mathcal{F}\text{-}\mathcal{NS}$

Because `TR01-011` §2.3 states that *"multiplication and addition have arbitrary arity (i.e., we omit unnecessary brackets). The primitive rules must be modified accordingly"* without fixing one syntactic convention for intermediate brackets, we treat **both** canonical formalizations explicitly.

#### Formalization A (Arbitrary-Arity Syntax + Exact Binary Rules `(2.2)–(2.8)` + `Assoc-Slice`)
- **Formulas:** Arbitrary-arity $+/\cdot$ trees with raw tree height $\mathrm{ht}(F) \le d$.
- **Main $\mathcal{F}\text{-}\mathcal{PC}$ rules `(2.1)` (root-level only):**
  - Addition: from $P_1, P_2$, derive $\mathrm{Add}(P_1, P_2)$ or $\mathrm{add\_flat}(P_1, P_2)$.
  - Multiplication: from $P$ and any formula $Q$, derive $\mathrm{Mul}(P, Q)$ or $\mathrm{mul\_flat}(P, Q)$.
  (Our compiler supports both binary and single-layer-flattened variants of `(2.1)`.)
- **Primitive rules (invertible, applied to any subterm at tree path $\alpha$, requiring the resulting formula to have $\mathrm{ht} \le d$):**
  1. `Assoc-Bin` `(2.2)–(2.3)`: $\mathrm{op}(\mathrm{op}(P, Q), R) \leftrightarrow \mathrm{op}(P, \mathrm{op}(Q, R))$ for $\mathrm{op} \in \{\mathrm{Add}, \mathrm{Mul}\}$.
  2. `Assoc-Slice` (arbitrary-arity associativity): for $\mathrm{op} \in \{\mathrm{Add}, \mathrm{Mul}\}$, $r \ge 2$, and $0 \le a < b \le r$ with $2 \le b - a < r$,
     $$\mathrm{op}(X_0, \dots, X_{a-1}, \mathrm{op}(X_a, \dots, X_{b-1}), X_b, \dots, X_{r-1}) \;\longleftrightarrow\; \mathrm{op}(X_0, \dots, X_{r-1}).$$
     (Note: `Assoc-Bin` is itself derivable from two `Assoc-Slice` steps; we include both.)
  3. `Comm` `(2.4)`: $\mathrm{Add}(P, Q) \leftrightarrow \mathrm{Add}(Q, P)$ and $\mathrm{Mul}(P, Q) \leftrightarrow \mathrm{Mul}(Q, P)$.
  4. `Dist` `(2.5)`: $\mathrm{Mul}(\mathrm{Add}(P, Q), R) \leftrightarrow \mathrm{Add}(\mathrm{Mul}(P, R), \mathrm{Mul}(Q, R))$.
  5. `Unit` `(2.6)`: $\mathrm{Mul}(P, 1) \leftrightarrow P$.
  6. `Zero` `(2.7)`: $\mathrm{Mul}(P, 0) \leftrightarrow 0$.
  7. `Const` `(2.8)`: $C \leftrightarrow c_C$ for any constant-only subterm $C$ evaluating to $c_C \in \mathbb{F}$.

#### Formalization B (Strictly Alternating $\Sigma/\Pi$-Trees + Arbitrary-Arity Primitive Rules)
- **Formulas:** Strictly alternating unbounded-arity $+/\cdot$ trees of height $\mathrm{ht}(F) \le d$.
- **Main $\mathcal{F}\text{-}\mathcal{PC}$ rules `(2.1)` (root-level only):**
  - Addition: from $P_1, P_2$, derive $\mathrm{add\_flat}(P_1, P_2)$.
  - Multiplication: from $P$ and any strictly alternating formula $Q$ of height $\le d$, derive $\mathrm{mul\_flat}(P, Q)$.
- **Primitive rules (applied at any node path $\alpha$, requiring strict alternation and height $\le d$):**
  1. `Swap`: swap children $i$ and $j$ of an $\mathrm{Add}$ or $\mathrm{Mul}$ node.
  2. `Expand` / `Factor` (arbitrary-arity distributivity):
     - `Expand-Root`: at a $\mathrm{Mul}$-node $\mathrm{Mul}(\vec{L}, \mathrm{Add}(P_0, \dots, P_{r-1}), \vec{R})$ (parent not $\mathrm{Add}$), replace by $\mathrm{add\_flat}(\mathrm{mul\_flat}(\vec{L}, P_0, \vec{R}), \dots, \mathrm{mul\_flat}(\vec{L}, P_{r-1}, \vec{R}))$.
     - `Expand-In-Add`: at an $\mathrm{Add}$-node, apply `Expand-Root` to a $\mathrm{Mul}$-child $k$ and flatten the resulting summands into the enclosing $\mathrm{Add}$-node.
     - `Factor-Root`: inverse of `Expand-Root` at an $\mathrm{Add}$-node whose summands all share a non-empty common factor prefix $\vec{L}$ and/or suffix $\vec{R}$ (with non-empty middle factors).
     - `Factor-In-Add`: at an $\mathrm{Add}$-node, factor a proper contiguous slice $[a:b]$ ($2 \le b - a < \text{arity}$) of summands sharing common prefix $\vec{L}$ and/or suffix $\vec{R}$ into a single $\mathrm{Mul}$-child.
  3. `Unit`: insert or remove a factor $1$ in a $\mathrm{Mul}$-node (collapsing arity $1$ to its sole child if strict alternation holds), or wrap a non-$\mathrm{Mul}$ subterm $X$ (parent not $\mathrm{Mul}$) as $\mathrm{Mul}(X, 1)$.
  4. `Zero`: replace any $\mathrm{Mul}$-node containing $0$ by $0$, and vice versa ($0 \to \mathrm{Mul}(\vec{B}, 0, \vec{B}')$ when parent is not $\mathrm{Mul}$).
  5. `Const`: replace any constant-only subterm $C$ by its value $c_C \in \mathbb{F}$ (or a contiguous slice of constant-only children of an $\mathrm{Add}$/$\mathrm{Mul}$ node by its constant value), and vice versa (respecting strict alternation).

#### Tree-Like Depth-$k$ $\mathcal{F}\text{-}\mathcal{PC}$ and Depth-$d$ $\mathcal{F}\text{-}\mathcal{NS}$
For an insolvable system $\mathcal{F} = \{F_1, \dots, F_m\}$ of depth-$(k-1)$ algebraic formulas ($k \ge 3$):
- A **tree-like depth-$k$ $\mathcal{F}\text{-}\mathcal{PC}$ proof** $\pi$ is a finite rooted ordered tree $T_\pi$ whose nodes $v \in V(T_\pi)$ are labeled by formulas $A_v$ with $\mathrm{ht}(A_v) \le k$, such that every leaf $\ell$ has $A_\ell = F_{a(\ell)}$ for some $a(\ell) \in [m]$, every internal node is obtained from its child(ren) by a single main rule `(2.1)` or primitive rule, and the root $r$ satisfies $A_r = 1$. Its size is $S = \sum_{v \in V(T_\pi)} |A_v|$. Let $N = |V(T_\pi)| \le S$ and let $L \le N$ be the number of leaves of $T_\pi$.
- A **depth-$d$ $\mathcal{F}\text{-}\mathcal{NS}$ proof** consists of a tuple $(G_1, \dots, G_m)$ of formulas together with a sequence of formulas $E_0, E_1, \dots, E_T = 1$, all of height $\le d$, where:
  - $E_0 = \mathrm{Add}(\mathrm{Mul}(F_1, G_1), \dots, \mathrm{Mul}(F_m, G_m))$ (or $\mathrm{Mul}(F_1, G_1)$ if $m=1$) in Formalization A;
  - $E_0 = \mathrm{add\_flat}(\mathrm{mul\_flat}(F_1, G_1), \dots, \mathrm{mul\_flat}(F_m, G_m))$ in Formalization B;
  and every transition $E_t \to E_{t+1}$ is a single **primitive-rule** step (zero uses of main rules `(2.1)`). Its size is $\sum_{i=1}^m |G_i| + \sum_{t=0}^T |E_t|$.

---

## 2. Proof of Theorem 1 in Formalization A (Depth $\le k + 4$)

Let $\pi$ be a tree-like depth-$k$ $\mathcal{F}\text{-}\mathcal{PC}$ proof of $1$ from $\mathcal{F} = \{F_1, \dots, F_m\}$ in Formalization A, with $\mathrm{ht}(F_i) \le k - 1$ for all $i \in [m]$ and $k \ge 3$.

### 2.1 Path Multipliers and Elementary Bounds

For each multiplication node $w \in V(T_\pi)$ with child $u$ and multiplier $Q_w$, define its **factor tuple** $\vec{q}(w)$ by:
- $\vec{q}(w) := (Q_w)$ if $w$ applies binary multiplication $A_w = \mathrm{Mul}(A_u, Q_w)$;
- $\vec{q}(w) := \mathrm{factors}(Q_w)$ if $w$ applies single-layer flattened multiplication $A_w = \mathrm{mul\_flat}(A_u, Q_w)$.

For every node $v \in V(T_\pi)$, let $P(v) = (w_1, \dots, w_s)$ be the sequence of strict ancestors of $v$ in $T_\pi$ that are multiplication nodes, ordered from closest to $v$ up to closest to the root $r$. Let $\vec{\mu}(v) := \vec{q}(w_1) \,\|\, \dots \,\|\, \vec{q}(w_s)$ be the concatenation of their factor tuples, and define the **path multiplier**:
$$W_v \;:=\; \begin{cases} 1 & \text{if } \vec{\mu}(v) = (), \\[3pt] \mathrm{Mul}\bigl(\vec{\mu}(v),\, 1\bigr) & \text{if } \vec{\mu}(v) \ne (). \end{cases}$$

**Lemma 2.1 (Height and size of $W_v$).** For every node $v \in V(T_\pi)$:
1. Every factor $Y$ occurring in $\vec{\mu}(v)$ satisfies $\mathrm{ht}(Y) \le k - 1$, and hence $\mathrm{ht}(W_v) \le k$.
2. $|W_v| = O(S)$.

*Proof.*
(1) Let $Y$ appear in $\vec{q}(w)$ for a multiplication node $w \in P(v)$. In both the binary case ($A_w = \mathrm{Mul}(A_u, Q_w)$ with $Y = Q_w$) and the flattened case ($A_w = \mathrm{mul\_flat}(A_u, Q_w)$ with $Y \in \mathrm{factors}(Q_w)$), $Y$ is a direct child of the node $A_w$. Since $\mathrm{ht}(A_w) \le k$, we have $\mathrm{ht}(Y) \le \mathrm{ht}(A_w) - 1 \le k - 1$. The trailing sentinel $1$ has $\mathrm{ht}(1) = 0 \le k - 1$. Hence if $\vec{\mu}(v) = ()$ then $\mathrm{ht}(W_v) = 0 \le k$, and otherwise $\mathrm{ht}(W_v) = 1 + \max(\{\mathrm{ht}(Y) : Y \in \vec{\mu}(v)\} \cup \{0\}) \le k$.

(2) Because $T_\pi$ is a tree, each multiplication node $w \in V(T_\pi)$ appears at most once in $P(v)$. Moreover, the elements of $\vec{q}(w)$ are disjoint subterms of $A_w$, so $\sum_{Y \in \vec{q}(w)} |Y| \le |A_w|$. Summing over $w \in P(v)$ yields
$$|W_v| \;\le\; O(1) + \sum_{w \in P(v)} \bigl(|A_w| + O(1)\bigr) \;\le\; O(S). \qquad \square$$

**Lemma 2.2 (8-step binary additive-zero elimination).** For any formula $X$, there is an 8-step Formalization A primitive-rule derivation from $\mathrm{Add}(X, 0)$ to $X$ using only rules `(2.4)–(2.8)` in which every intermediate formula has raw tree height at most $\max(\mathrm{ht}(X) + 2,\, 2)$ and size $O(|X|)$:
$$\begin{aligned}
\mathrm{Add}(X, 0)
&\xrightarrow{\mathrm{Unit}^{-1}} \mathrm{Add}(\mathrm{Mul}(X, 1), 0)
\xrightarrow{\mathrm{Zero}^{-1}} \mathrm{Add}(\mathrm{Mul}(X, 1), \mathrm{Mul}(X, 0)) \\
&\xrightarrow{\mathrm{Comm} \times 2} \mathrm{Add}(\mathrm{Mul}(1, X), \mathrm{Mul}(0, X))
\xrightarrow{\mathrm{Dist}^{-1}} \mathrm{Mul}(\mathrm{Add}(1, 0), X) \\
&\xrightarrow{\mathrm{Const}} \mathrm{Mul}(1, X)
\xrightarrow{\mathrm{Comm}} \mathrm{Mul}(X, 1)
\xrightarrow{\mathrm{Unit}} X.
\end{aligned}$$

*Proof.* Each arrow is a literal application of `(2.4)–(2.8)`. The maximum raw tree height occurs at $\mathrm{Add}(\mathrm{Mul}(X, 1), \mathrm{Mul}(X, 0))$ and $\mathrm{Add}(\mathrm{Mul}(1, X), \mathrm{Mul}(0, X))$, which have height $\mathrm{ht}(X) + 2$, and at $\mathrm{Mul}(\mathrm{Add}(1, 0), X)$, which has height $1 + \max(1, \mathrm{ht}(X)) \le \max(\mathrm{ht}(X) + 2, 2)$. $\square$

### 2.2 Construction of $(G_1, \dots, G_m)$ and the Primitive-Rule Derivation

Order the $L$ leaves of $T_\pi$ in left-to-right DFS order as $\ell_0, \ell_1, \dots, \ell_{L-1}$. For each $i \in \{1, \dots, m\}$, let $L_i = \{\ell_j : a(\ell_j) = i\}$ (preserving DFS order within $L_i$).

#### Step 0: Defining the $\mathcal{F}\text{-}\mathcal{NS}$ Multipliers
For each $i \in \{1, \dots, m\}$, define:
$$G_i \;:=\; \begin{cases}
0 & \text{if } |L_i| = 0, \\
W_\ell & \text{if } L_i = \{\ell\}, \\
\mathrm{Add}\bigl(W_{\ell^{(1)}}, \dots, W_{\ell^{(t)}}\bigr) & \text{if } L_i = \{\ell^{(1)}, \dots, \ell^{(t)}\} \text{ with } t \ge 2.
\end{cases}$$
By Lemma 2.1, $\mathrm{ht}(G_i) \le k + 1$, and $\sum_{i=1}^m |G_i| \le O(m + L \cdot S) = O(m + S^2)$.
The initial $\mathcal{F}\text{-}\mathcal{NS}$ formula is
$$E_0 \;=\; \begin{cases}
\mathrm{Mul}(F_1, G_1) & \text{if } m = 1, \\
\mathrm{Add}\bigl(\mathrm{Mul}(F_1, G_1), \dots, \mathrm{Mul}(F_m, G_m)\bigr) & \text{if } m \ge 2.
\end{cases}$$
Since $\mathrm{ht}(F_i) \le k - 1$ and $\mathrm{ht}(G_i) \le k + 1$, every $\mathrm{Mul}(F_i, G_i)$ has height $\le k + 2$, so $\mathrm{ht}(E_0) \le k + 3$.

#### Step 1a–1b: Expanding $\mathrm{Mul}(F_i, G_i)$ and Converting Unused Terms
Process $i = 1, \dots, m$ in order:
- If $|L_i| = 0$ (which implies $m \ge 2$, as $L \ge 1$): apply `Zero` to $\mathrm{Mul}(F_i, 0) \to 0$ (1 step).
- If $|L_i| = 1$: leave $\mathrm{Mul}(F_i, W_\ell)$ untouched (0 steps).
- If $|L_i| = t \ge 2$: write $G_i = \mathrm{Add}(W_1, \dots, W_t)$.
  1. Apply `Comm` to $\mathrm{Mul}(F_i, G_i) \to \mathrm{Mul}(G_i, F_i)$ (height of subterm $\le k + 2$, whole formula $\le k + 3$).
  2. Repeatedly peel off $W_1, \dots, W_{t-2}$: while the remaining sum has arity $r \ge 3$, apply `Assoc-Slice` (group) to children $1 \dots r-1$ of the sum to form $\mathrm{Mul}(\mathrm{Add}(W_1, \mathrm{Add}(W_2, \dots, W_r)), F_i)$, apply `Dist` to obtain $\mathrm{Add}(\mathrm{Mul}(W_1, F_i), \mathrm{Mul}(\mathrm{Add}(W_2, \dots, W_r), F_i))$, flatten this binary $\mathrm{Add}$ into the top $\mathrm{Add}$ via `Assoc-Slice` (if $m \ge 2$, or on every iteration after the first when $m = 1$), and apply `Comm` to $\mathrm{Mul}(W_1, F_i) \to \mathrm{Mul}(F_i, W_1)$.
  3. On the final binary sum $\mathrm{Mul}(\mathrm{Add}(W_{t-1}, W_t), F_i)$, apply `Dist`, flatten into the top $\mathrm{Add}$ (if not already the root), and apply `Comm` to both resulting products.

*Height bound for Step 1b.* In step (2), $\mathrm{ht}(W_j) \le k$, so $\mathrm{ht}(\mathrm{Add}(W_2, \dots, W_r)) \le k + 1$, $\mathrm{ht}(\mathrm{Add}(W_1, \mathrm{Add}(W_2, \dots, W_r))) \le k + 2$, and $\mathrm{ht}(\mathrm{Mul}(\dots, F_i)) \le k + 3$. After `Dist`, $\mathrm{Add}(\mathrm{Mul}(W_1, F_i), \mathrm{Mul}(\mathrm{Add}(W_2, \dots, W_r), F_i))$ has height $1 + \max(k+1, k+2) = k + 3$. Inside the top $\mathrm{Add}$-node, every intermediate formula therefore has raw tree height at most **$k + 4$** (and alternation depth at most $k + 3$). Step 1b uses at most $4L + m$ primitive steps (accounting for 1 `Zero` step per unused axiom $|L_i| = 0$).

After Step 1b finishes, every child of the top $\mathrm{Add}$-node (or the whole formula if $L = 1$ and $m = 1$) is either $0$ (height $0$) or a leaf term $\mathrm{Mul}(F_{a(\ell)}, W_\ell)$ of height at most $1 + \max(k-1, k) = k + 1$.

#### Step 1c: Eliminating Unused $0$ Summands
While any $0$ summand remains in the top $\mathrm{Add}$ (say at index $z$ among $s \ge 2$ children):
- If $s = 2$: swap to $\mathrm{Add}(X, 0)$ if $z = 0$ (here $X$ is a leaf term since $L \ge 1$), and apply Lemma 2.2 to derive $X$ (removing the top $\mathrm{Add}$).
- If $s \ge 3$: pick an adjacent index ($z - 1$ if $z > 0$, else $z + 1$), group the adjacent pair via `Assoc-Slice`:
  - If the neighbor is also $0$, apply `Const` to $\mathrm{Add}(0, 0) \to 0$ (1 step, height $\le k + 2$).
  - If the neighbor is a leaf term $X = \mathrm{Mul}(F_{a(\ell)}, W_\ell)$ ($\mathrm{ht}(X) \le k + 1$), apply `Comm` if $z = 0$ to put $0$ on the right, and apply Lemma 2.2 to $\mathrm{Add}(X, 0) \to X$.

*Height bound for Step 1c.* By Lemma 2.2, the grouped binary subterm reaches height at most $\mathrm{ht}(X) + 2 \le k + 3$; inside the top $\mathrm{Add}$-node, the raw tree height is at most **$k + 4$** (and alternation depth at most $k + 3$, because every formula in Lemma 2.2 has alternation depth at most $\mathrm{adepth}(X) + 2 \le k + 2$ inside top $\mathrm{Add}$, giving $\le k + 3$). Step 1c uses at most $10m$ primitive steps.

#### Step 1d: Sorting Leaf Terms into DFS Order
We now hold either the single term $\mathrm{Mul}(F_{a(\ell_0)}, W_{\ell_0})$ (if $L = 1$) or the flat sum $\mathrm{Add}(T_0, \dots, T_{L-1})$ of all $L$ leaf terms $\mathrm{Mul}(F_{a(\ell)}, W_\ell)$. Using adjacent-swap insertion sort (at most $\binom{L}{2}$ adjacent swaps):
- If $L = 2$: one `Comm` step at the root (height $\le k + 2$).
- If $L \ge 3$: to swap adjacent children $T_{j-1}, T_j$, group them via `Assoc-Slice`, swap via `Comm`, and flatten via `Assoc-Slice` (3 steps; grouped pair has height $\le k + 2$, whole formula has height at most **$k + 3$**).

At the end of Step 1d, the current formula is precisely the leaf-frontier formula $\Phi(\mathcal{F}_0)$ for $\mathcal{F}_0 = (\ell_0, \ell_1, \dots, \ell_{L-1})$, where for any ordered antichain (frontier) $\mathcal{F} = (v_0, \dots, v_{s-1})$ of $T_\pi$ in left-to-right DFS order, we define:
$$\Phi(\mathcal{F}) \;:=\; \begin{cases}
\mathrm{Mul}(A_{v_0}, W_{v_0}) & \text{if } s = 1, \\
\mathrm{Add}\bigl(\mathrm{Mul}(A_{v_0}, W_{v_0}), \dots, \mathrm{Mul}(A_{v_{s-1}}, W_{v_{s-1}})\bigr) & \text{if } s \ge 2.
\end{cases}$$
Notice that $\mathrm{ht}(\mathrm{Mul}(A_v, W_v)) \le 1 + \max(k, k) = k + 1$, so $\mathrm{ht}(\Phi(\mathcal{F})) \le k + 2$.

#### Step 2: Iterative Post-Order Frontier Contraction
Visit every internal node $v$ of $T_\pi$ in post-order (children before parent). At the moment $v$ is visited, its child(ren) appear in the current frontier $\mathcal{F}$; moreover, if $v$ has two children $u_1, u_2$, then by left-to-right DFS ordering they occupy *consecutive* positions $idx, idx + 1$ in $\mathcal{F}$. Let $\mathcal{F}'$ be the frontier obtained by replacing the child(ren) of $v$ with $v$.

- **Case 2a ($v$ is an Addition node: $u_1, u_2 \to v$).**
  Because neither edge $(u_1, v)$ nor $(u_2, v)$ is a multiplication edge, $P(u_1) = P(u_2) = P(v)$, hence $W_{u_1} = W_{u_2} = W_v$. The adjacent terms at indices $idx, idx+1$ are $\mathrm{Mul}(A_{u_1}, W_v)$ and $\mathrm{Mul}(A_{u_2}, W_v)$.
  1. If $|\mathcal{F}| = 2$, they are the entire root binary $\mathrm{Add}$; apply `Dist`$^{-1}$ directly to obtain $\mathrm{Mul}(\mathrm{Add}(A_{u_1}, A_{u_2}), W_v)$ (dropping the top $\mathrm{Add}$). If $|\mathcal{F}| \ge 3$, group children $idx, idx+1$ via `Assoc-Slice` and apply `Dist`$^{-1}$ to obtain $\mathrm{Mul}(\mathrm{Add}(A_{u_1}, A_{u_2}), W_v)$ at index $idx$.
  2. If $v$ used single-layer flattened addition `add_flat`, apply `Assoc-Slice` (flatten) to child $1$ of $\mathrm{Add}(A_{u_1}, A_{u_2})$ if $A_{u_2}$ is an $\mathrm{Add}$-node, and then to child $0$ if $A_{u_1}$ is an $\mathrm{Add}$-node, yielding $\mathrm{Mul}(A_v, W_v)$.
  *Height:* $\mathrm{ht}(\mathrm{Add}(\mathrm{Mul}(A_{u_1}, W_v), \mathrm{Mul}(A_{u_2}, W_v))) \le k + 2$ and $\mathrm{ht}(\mathrm{Mul}(\mathrm{Add}(A_{u_1}, A_{u_2}), W_v)) \le 1 + \max(k+1, k) = k + 2$. Inside the top $\mathrm{Add}$, raw tree height is at most **$k + 3$**. Takes $\le 4$ steps.

- **Case 2b ($v$ is a Multiplication node: $u \to v$ with multiplier $Q_v$).**
  Here $\vec{\mu}(u) = \vec{q}(v) \,\|\, \vec{\mu}(v)$. Let $p = |\vec{q}(v)| \ge 1$ and $q = |\vec{\mu}(v)| \ge 0$, so $W_u = \mathrm{Mul}(Y_1, \dots, Y_p, Z_1, \dots, Z_q, 1)$ where $\vec{q}(v) = (Y_1, \dots, Y_p)$ and $\vec{\mu}(v) = (Z_1, \dots, Z_q)$.
  1. If $p \ge 2$, apply `Assoc-Slice` (group) to children $0 \dots p-1$ of $W_u$, forming $Q'_v := \mathrm{Mul}(Y_1, \dots, Y_p)$ of height $\le k$; otherwise set $Q'_v := Y_1$ (height $\le k - 1$).
  2. If $q \ge 1$, apply `Assoc-Slice` (group) to the remaining tail $(Z_1, \dots, Z_q, 1)$ of $W_u$, forming $W_v$ of height $\le k$; if $q = 0$, the remaining tail is already $W_v = 1$.
     The term at $idx$ is now $\mathrm{Mul}(A_u, \mathrm{Mul}(Q'_v, W_v))$.
  3. Apply `Assoc-Bin` (`assoc_bin_rl`) to obtain $\mathrm{Mul}(\mathrm{Mul}(A_u, Q'_v), W_v)$.
  4. If $v$ used single-layer flattened multiplication `mul_flat`, flatten child $1$ ($Q'_v$) if $p \ge 2$ and then child $0$ ($A_u$) if $A_u$ is a $\mathrm{Mul}$-node via `Assoc-Slice`, producing $\mathrm{Mul}(A_v, W_v)$. (If $v$ used binary multiplication, then $p = 1$, $Q'_v = Q_v$, and $\mathrm{Mul}(A_u, Q'_v) = A_v$ already!)
  *Height:* Both $\mathrm{Mul}(Q'_v, W_v)$ and $\mathrm{Mul}(A_u, Q'_v)$ have height $\le k + 1$, so $\mathrm{Mul}(A_u, \mathrm{Mul}(Q'_v, W_v))$ and $\mathrm{Mul}(\mathrm{Mul}(A_u, Q'_v), W_v)$ have height $\le k + 2$; inside the top $\mathrm{Add}$, raw tree height is at most **$k + 3$**. Takes $\le 5$ steps.

- **Case 2c ($v$ is a Primitive-Rule node: $A_u \to A_v$ at subterm path $\alpha$).**
  Here $P(u) = P(v)$, so $W_u = W_v$, and $A_u$ sits intact as the left child `0` of $\mathrm{Mul}(A_u, W_v)$. Apply the **exact same primitive rule** at path `(idx, 0) + alpha` (if $|\mathcal{F}| \ge 2$) or `(0,) + alpha` (if $|\mathcal{F}| = 1$), yielding $\mathrm{Mul}(A_v, W_v)$ in **1 step** at raw tree height at most **$k + 2$**.

#### Step 3: Root Cleanup
After the root $r$ is processed, $\mathcal{F} = (r)$, $A_r = 1$, and $W_r = 1$, so the current formula is $\mathrm{Mul}(1, 1)$. One application of `Unit` yields $1$.

### 2.3 Size and Runtime Analysis (Formalization A)

- **Bit-size of every intermediate formula:** No new constants other than $0$ and $1$ are ever introduced. At every step of Steps 1–3, the sum of sizes of all active $A_v$ (or unexpanded $F_i$) is at most $S_F + S$, and there are at most $L \le S$ active $W_v$-terms each of bit-size $O(S)$ by Lemma 2.1. Hence every formula $E_t$ has bit-size
  $$|E_t| \;=\; O(S_F + L \cdot S) \;=\; O(S_F + S^2).$$
- **Total number of primitive steps:**
  $$T \;\le\; 4L + 11m + 3\binom{L}{2} + 5N + 1 \;=\; O(m + L^2 + N) \;=\; O(m + S^2).$$
- **Total $\mathcal{F}\text{-}\mathcal{NS}$ proof bit-size:**
  $$\sum_{i=1}^m |G_i| + \sum_{t=0}^T |E_t| \;=\; O\bigl((m + S^2)(S_F + S^2)\bigr) \;=\; O(S_F^2 + S_F S^2 + S^4)$$
  (using $m \le S_F$). The entire compilation executes iteratively in deterministic polynomial time in $S_F + S$, establishing Theorem 1(1). $\square$

---

## 3. Proof of Theorem 1 in Formalization B (Depth $\le k + 3$)

Now suppose $\pi$ is a strictly alternating tree-like depth-$k$ $\mathcal{F}\text{-}\mathcal{PC}$ proof of $1$ from strictly alternating depth-$(k-1)$ axioms $\mathcal{F} = \{F_1, \dots, F_m\}$ ($k \ge 3$) in Formalization B.

For each node $v \in V(T_\pi)$, let $\vec{\mu}(v)$ be the concatenation of $\mathrm{factors}(Q_w)$ over all strict multiplication ancestors $w \in P(v)$ (closest-to-$v$ first), and let $\vec{w}(v) := \vec{\mu}(v) \,\|\, (1)$ be the non-empty factor tuple with trailing sentinel $1$. Define $W_v := 1$ if $\vec{\mu}(v) = ()$ and $W_v := \mathrm{Mul}(\vec{w}(v))$ otherwise.

**Lemma 3.1.** Every factor $Y$ in $\vec{w}(v)$ is strictly alternating, is *not* a $\mathrm{Mul}$-node, and satisfies $\mathrm{ht}(Y) \le k - 1$. Consequently, $W_v$ is strictly alternating of height $\le k$, and for every formula $A$ of height $\le k$, $\mathrm{mul\_flat}(A, \vec{w}(v))$ is a strictly alternating $\mathrm{Mul}$-node of height at most $k$ (if $A$ is a $\mathrm{Mul}$-node) or at most $k + 1$ (if $A$ is not a $\mathrm{Mul}$-node).

*Proof.* Every factor $Y \in \mathrm{factors}(Q_w)$ is a direct child of the strictly alternating $\mathrm{Mul}$-node $A_w = \mathrm{mul\_flat}(A_u, Q_w)$ of height $\le k$, so $Y$ is non-$\mathrm{Mul}$ and $\mathrm{ht}(Y) \le k - 1$. The trailing $1$ is a leaf (non-$\mathrm{Mul}$, height $0$). Because $\vec{w}(v)$ has length $\ge 1$, $\mathrm{mul\_flat}(A, \vec{w}(v))$ always has at least $2$ non-$\mathrm{Mul}$ children, so it is always a strictly alternating $\mathrm{Mul}$-node; its children have height $\le k - 1$ if $A$ is a $\mathrm{Mul}$-node, and height $\le k$ (from $A$ itself) otherwise. $\square$

### 3.1 Construction and Depth Verification

#### Step 0: Defining $(G_1, \dots, G_m)$
Define $G_i = 0$ if $L_i = \emptyset$, $G_i = W_\ell$ if $L_i = \{\ell\}$, and $G_i = \mathrm{Add}(W_{\ell^{(1)}}, \dots, W_{\ell^{(t)}})$ if $|L_i| = t \ge 2$. Since each $W_\ell$ is either $1$ or a $\mathrm{Mul}$-node (never an $\mathrm{Add}$-node), $G_i$ is strictly alternating of height $\le k + 1$. The starting formula
$$E_0 \;=\; \mathrm{add\_flat}\bigl(\mathrm{mul\_flat}(F_1, G_1), \dots, \mathrm{mul\_flat}(F_m, G_m)\bigr)$$
has each term $\mathrm{mul\_flat}(F_i, G_i)$ of height $\le k$ (if $|L_i| \le 1$) or $\le k + 2$ (if $|L_i| \ge 2$, since $G_i$ is an $\mathrm{Add}$-node of height $\le k + 1$ and every factor of $F_i$ has height $\le k - 1$). Therefore $\mathrm{ht}(E_0) \le$ **$k + 3$**.

#### Step 1: Expansion, Zero-Elimination, and Sorting (Depth Drops to $\le k + 1$)
1. **Expansion (`Expand-In-Add` / `Expand-Root`) and `Zero` on unused axioms:**
   - For each $i$ with $|L_i| = 0$: apply `Zero` to $\mathrm{mul\_flat}(F_i, 0) \to 0$ (1 step).
   - For each $i$ with $|L_i| \ge 2$: $G_i$ is the last child of the $\mathrm{Mul}$-node $\mathrm{mul\_flat}(F_i, G_i)$; apply `Expand-In-Add` (or `Expand-Root` if $m = 1$) **once** to expand it directly into the $|L_i|$ leaf terms $\mathrm{mul\_flat}(F_i, \vec{w}(\ell))$.
   Because $\mathrm{ht}(F_i) \le k - 1$ and every factor of $\vec{w}(\ell)$ has height $\le k - 1$, every leaf term $\mathrm{mul\_flat}(F_i, \vec{w}(\ell))$ has height at most $k$! Thus after $\le m$ steps, the whole formula has height at most **$k + 1$**.
2. **Eliminating $0$ summands at ZERO depth overhead (at most $2m + 3$ steps total for $m \ge 2$):**
   - Merge pairs of $0$ summands via `Swap` + `Const` (`const_eval_slice`, $\mathrm{Add}(0, 0) \to 0$) until at most one $0$ remains (at most $2(m - 2)$ steps).
   - If one $0$ remains, swap a leaf $\mathrm{Mul}$-term $X = \mathrm{Mul}(\vec{x})$ to index $0$ and $0$ to index $1$, then eliminate $0$ in 5 steps:
     $$\begin{aligned}
     \mathrm{Mul}(\vec{x}) + 0
     &\xrightarrow{\mathrm{Unit}} \mathrm{Mul}(\vec{x}, 1) + 0
     \xrightarrow{\mathrm{Zero}^{-1}} \mathrm{Mul}(\vec{x}, 1) + \mathrm{Mul}(\vec{x}, 0) \\
     &\xrightarrow{\mathrm{Factor}} \mathrm{Mul}(\vec{x}, \mathrm{Add}(1, 0))
     \xrightarrow{\mathrm{Const}} \mathrm{Mul}(\vec{x}, 1)
     \xrightarrow{\mathrm{Unit}} \mathrm{Mul}(\vec{x}).
     \end{aligned}$$
     Since $\mathrm{ht}(\mathrm{Add}(1, 0)) = 1 \le k - 1$ (as $k \ge 3$) and every factor in $\vec{x}$ has height $\le k - 1$, $\mathrm{Mul}(\vec{x}, \mathrm{Add}(1, 0))$ still has height $\le k$, so the whole formula stays at height **$\le k + 1$**!
3. **Sorting into DFS order:** Selection sort using `Swap` on the top $\mathrm{Add}$-node takes at most $L - 1$ swaps (only $O(L)$ steps, NOT $O(L^2)$!), preserving height $\le k + 1$.

#### Step 2: Iterative Post-Order Frontier Contraction (Depth $\le k + 2$)
Maintain the invariant that for the active frontier $\mathcal{F} = (v_0, \dots, v_{s-1})$, the current formula is
$$\Phi_B(\mathcal{F}) \;:=\; \mathrm{add\_flat}\bigl(\mathrm{mul\_flat}(A_{v_0}, \vec{w}(v_0)), \dots, \mathrm{mul\_flat}(A_{v_{s-1}}, \vec{w}(v_{s-1}))\bigr).$$
Because each $\mathrm{mul\_flat}(A_v, \vec{w}(v))$ is a $\mathrm{Mul}$-node of height $\le k + 1$ (Lemma 3.1), it never merges into the enclosing $\mathrm{Add}$-node, and $\mathrm{ht}(\Phi_B(\mathcal{F})) \le k + 2$.

Visit each internal node $v$ of $T_\pi$ in post-order:
- **`Add` node ($u_1, u_2 \to v$, $A_v = \mathrm{add\_flat}(A_{u_1}, A_{u_2})$):**
  Since $\vec{w}(u_1) = \vec{w}(u_2) = \vec{w}(v)$, the adjacent summands at $idx, idx+1$ are $\mathrm{mul\_flat}(A_{u_1}, \vec{w}(v))$ and $\mathrm{mul\_flat}(A_{u_2}, \vec{w}(v))$. Apply `Factor-In-Add` (or `Factor-Root` if $|\mathcal{F}| = 2$) with common suffix $\vec{w}(v)$ in **1 step** to obtain $\mathrm{mul\_flat}(A_v, \vec{w}(v))$.
  *(Remark on stricter `Factor`: even if one restricts `Factor` so that the remaining middle factors $A_{u_1}, A_{u_2}$ cannot themselves be $\mathrm{Add}$-nodes, one first applies `Expand-In-Add` to any of $A_{u_1}, A_{u_2}$ that is an $\mathrm{Add}$-node — dropping those summands' heights to $\le k$ — and then applies `Factor-In-Add` to all resulting summands with common suffix $\vec{w}(v)$, achieving the exact same result in $\le 3$ steps and depth $\le k + 2$.)*
- **`Mul` node ($u \to v$, $A_v = \mathrm{mul\_flat}(A_u, Q_v)$):**
  Since $\vec{w}(u) = \mathrm{factors}(Q_v) \,\|\, \vec{w}(v)$, we have the literal syntactic identity
  $$\mathrm{mul\_flat}\bigl(A_u,\, \vec{w}(u)\bigr) \;=\; \mathrm{mul\_flat}\bigl(\mathrm{mul\_flat}(A_u, Q_v),\, \vec{w}(v)\bigr) \;=\; \mathrm{mul\_flat}\bigl(A_v,\, \vec{w}(v)\bigr).$$
  **Zero primitive steps needed!**
- **`Prim` node ($u \to v$, single primitive step $\sigma$ at path $\alpha$ transforming $A_u \to A_v$):**
  Here $\vec{w}(u) = \vec{w}(v) =: \vec{w}$. Let `term_path` be `(idx,)` if $|\mathcal{F}| \ge 2$ or `()` if $|\mathcal{F}| = 1$.
  - **Subcase I ($A_u$ is not a $\mathrm{Mul}$-node):** Then $A_u$ is child `0` of $\mathrm{Mul}(A_u, \vec{w})$.
    - If $\alpha \ne ()$ or $A_v$ is not a $\mathrm{Mul}$-node: apply $\sigma$ verbatim at `term_path + (0,) + alpha` (1 step, height $\le k + 2$).
    - If $\alpha = ()$ and $A_v$ is a $\mathrm{Mul}$-node, there are four possible rules for $\sigma$:
      1. `Unit` wrap ($A_u \to \mathrm{Mul}(A_u, 1)$): insert $1$ at position $1$ of $\mathrm{Mul}(A_u, \vec{w})$ via `unit_intro_mul` (1 step, height $\le k + 2$).
      2. `Zero` intro ($0 \to \mathrm{Mul}(\vec{B}, 0, \vec{B}')$): apply `Zero` ($\mathrm{Mul}(0, \vec{w}) \to 0$) followed by `Zero`$^{-1}$ ($0 \to \mathrm{Mul}(\vec{B}, 0, \vec{B}', \vec{w})$) (2 steps, height $\le k + 1$).
      3. `Const` expand ($c \to \mathrm{Mul}(c_0, \dots, c_{r-1})$): apply `const_expand_slice` at child `0` of $\mathrm{Mul}(c, \vec{w})$ (1 step, height $\le k + 1$).
      4. `Factor-Root` ($A_u = \mathrm{Add}(T_0, \dots, T_{r-1}) \to A_v = \mathrm{Mul}(\vec{L}, \mathrm{Add}(P_0, \dots, P_{r-1}), \vec{R})$):
         First apply `Expand-In-Add` (or `Expand-Root`) to child `0` ($A_u$) of $\mathrm{Mul}(A_u, \vec{w})$, expanding it into $r$ summands $\mathrm{mul\_flat}(T_j, \vec{w})$ (since $\mathrm{ht}(T_j) \le k - 1$, each summand has height $\le k$ and outer $\mathrm{Add}$ has height $\le k + 1$). Then apply `Factor-In-Add` (or `Factor-Root`) to those $r$ summands with common factors $(\vec{L}, \vec{R} \,\|\, \vec{w})$ to obtain $\mathrm{mul\_flat}(A_v, \vec{w})$ (2 steps, height $\le k + 1$, transient size increase $\le r \cdot |\vec{w}| \le |A_u| \cdot O(S) = O(S^2)$).
  - **Subcase II ($A_u = \mathrm{Mul}(B_0, \dots, B_{t-1})$ is a $\mathrm{Mul}$-node):** Then $\mathrm{mul\_flat}(A_u, \vec{w}) = \mathrm{Mul}(B_0, \dots, B_{t-1}, \vec{w})$.
    - If $\alpha \ne ()$: since $A_v$ is strictly alternating, $\sigma$ transforms $B_{\alpha_0}$ into a non-$\mathrm{Mul}$ formula $B'_{\alpha_0}$ of height $\le k - 1$ (or modifies strictly inside it); apply $\sigma$ verbatim at `term_path + alpha` (1 step, height $\le k + 1$).
    - If $\alpha = ()$:
      1. `Swap`, `unit_elim_mul`, `unit_intro_mul`, `const_eval_slice`, `const_expand_slice`: apply verbatim to the prefix $[0:t]$ of $\mathrm{Mul}(B_0, \dots, B_{t-1}, \vec{w})$ (1 step; note that even if `unit_elim_mul` or `const_eval_slice` collapses $A_u$ to a single non-$\mathrm{Mul}$ formula $A_v$, the non-empty suffix $\vec{w}$ keeps the enclosing node a valid $\mathrm{Mul}$-node of height $\le k + 1$!).
      2. `Zero` elim ($A_u \to 0$): apply `Zero` ($\to 0$) followed by `Zero`$^{-1}$ ($\to \mathrm{Mul}(0, \vec{w})$) (2 steps, height $\le k + 1$).
      3. `Const` full eval ($A_u \to c$, where every $B_j$ is constant-only): evaluate each non-constant-leaf child $B_j \to c_j$ via `const_eval_full` (lowering height), then apply `const_eval_slice` on $[0:t]$ to replace $c_0, \dots, c_{t-1}$ by $c$ (at most $t + 1 \le |A_u|$ steps, height $\le k + 1$).
      4. `Expand-Root` ($A_u = \mathrm{Mul}(B_0, \dots, \mathrm{Add}(P_0, \dots, P_{r-1}), \dots, B_{t-1}) \to A_v$):
         First apply `Expand-In-Add` (or `Expand-Root`) on child $cidx$ of $\mathrm{Mul}(B_0, \dots, B_{t-1}, \vec{w})$, expanding it into $r$ summands $\mathrm{mul\_flat}(B_0, \dots, P_j, \dots, B_{t-1}, \vec{w})$ (each of height $\le k$, since $\mathrm{ht}(P_j) \le k - 2$; outer $\mathrm{Add}$ has height $\le k + 1$). Then apply `Factor-In-Add` (or `Factor-Root`) on those $r$ summands with common suffix $\vec{w}$ to obtain $\mathrm{Mul}(A_v, \vec{w})$ (2 steps, height $\le k + 2$, transient size $\le |A_v| + r |\vec{w}| = O(S^2)$).
      *(Remark: the exact same 2-step `Expand` + `Factor` sandwich also simulates partial-product distributivity inside a $\mathrm{Mul}$-node at depth $\le k + 2$, by expanding over all factors including $\vec{w}$ and factoring out the un-distributed subset together with $\vec{w}$.)*

#### Step 3: Root Cleanup
At the root $r$, $\mathcal{F} = (r)$, $A_r = 1$, $\vec{w}(r) = (1)$, so the current formula is $\mathrm{Mul}(1, 1)$. One `unit_elim_mul` step yields $1$.

### 3.2 Size and Runtime Analysis (Formalization B)
- **Per-line bit-size:** Every formula $E_t$ has bit-size $O(S_F + S^2)$ (even transiently during the 2-step `Expand` + `Factor` sandwich, the $r$ expanded summands satisfy $\sum_{j=0}^{r-1} |T_j| \le |A_u| + |A_v| \le S$ and $r \cdot |\vec{w}| \le |A_u| \cdot O(S) = O(S^2)$).
- **Total primitive steps:** Step 1 takes $O(m + L)$ steps (because `Swap` sorts $L$ elements in $\le L - 1$ steps!). In Step 2, every node $v$ uses $O(1)$ steps except `const_eval_full` on a $\mathrm{Mul}$-node, which uses $\le |A_u|$ steps, so $\sum_{v} (\text{steps at } v) \le O(S)$. Thus $T = O(m + S)$.
- **Total $\mathcal{F}\text{-}\mathcal{NS}$ proof bit-size:**
  $$\sum_{i=1}^m |G_i| + \sum_{t=0}^T |E_t| \;=\; O\bigl((m + S)(S_F + S^2)\bigr) \;=\; O(S_F^2 + S_F S^2 + S^3).$$
The compiler runs in deterministic polynomial time, proving Theorem 1(2). $\square$

---

## 4. Reverse Simulation (Corollary 1) and Exact-Depth Obstruction (Proposition 2)

### 4.1 Proof of Corollary 1 (Reverse Simulation)

Given a depth-$d$ $\mathcal{F}\text{-}\mathcal{NS}$ proof $(G_1, \dots, G_m;\, E_0, E_1, \dots, E_T = 1)$ of $\mathcal{F} = \{F_1, \dots, F_m\}$ of size $S$:
1. For each $i = 1, \dots, m$, derive $P_i := \mathrm{Mul}(F_i, G_i)$ (Form A) or $\mathrm{mul\_flat}(F_i, G_i)$ (Form B) from axiom $F_i$ using one multiplication step `(2.1b)`. Every $P_i$ is a subterm of $E_0$, hence has height $\le d$ (in fact $\le d - 1$ when $m \ge 2$).
2. Combine $P_1, \dots, P_m$ into $E_0$ via $m - 1$ sequential applications of flattened addition `(2.1a)`: $Q_1 := P_1$, $Q_i := \mathrm{add\_flat}(Q_{i-1}, P_i)$ (so $Q_m = E_0$ has height $\le d$ — and in Form A, if only binary unflattened `(2.1a)` is allowed, each step adds `Add(Q_{i-1}, P_i)` of height $\le d + 1$ followed by one `Assoc-Slice` flattening step back to height $\le d$).
3. Append the primitive-rule chain $E_0 \to E_1 \to \dots \to E_T = 1$.

Every derived line is used at most once, so the resulting $\mathcal{F}\text{-}\mathcal{PC}$ proof is **tree-like**, has size $O(m \cdot |E_0| + S) = O(S^2)$, and has depth $\le d$ in Formalization B (and $\le d + 1$ under unflattened binary `(2.1a)` in Formalization A). Combining with Theorem 1 establishes polynomial equivalence over every field $\mathbb{F}$. $\square$

### 4.2 Proof of Proposition 2 (Exact-Depth-$k$ Obstruction)

Fix any integer $k \ge 3$ and any field $\mathbb{F}$. Construct two variable-disjoint strictly alternating $\mathrm{Mul}$-formulas $T_1, T_2$ of exact height $k - 2 \ge 1$ (with fresh variables $x_1, \dots, x_r$):
- For $d = 1$: $M_1 = x_a \cdot x_b$ (height $1$).
- For $d = 2$: $M_2 = (x_a + x_b) \cdot (x_c + x_d)$ (height $2$).
- For $d \ge 3$: $M_d = \mathrm{Mul}(\mathrm{Add}(M'_{d-2}, M''_{d-2}),\, \mathrm{Add}(M'''_{d-2}, M''''_{d-2}))$ on disjoint fresh variable sets (height $d$, size $O(2^d)$).

Let $y$ be a fresh variable not occurring in $T_1, T_2$, and define the two depth-$(k-1)$ formulas:
$$F_1 \;:=\; \mathrm{Add}(T_1,\, T_2), \qquad F_2 \;:=\; \mathrm{Add}\bigl(\mathrm{mul\_flat}(-1, y, T_1),\, \mathrm{mul\_flat}(-1, y, T_2),\, 1\bigr).$$
(Over $\mathbb{Z}_2$, $-1$ denotes $1$, and $\mathrm{mul\_flat}(1, y, T_j)$ still has height $k - 2$.)

1. **Axiom depth and unsatisfiability:** Since $T_1, T_2$ are $\mathrm{Mul}$-nodes of height $k - 2$, flattening $-1$ and $y$ into $T_j$ preserves height $k - 2$, so $\mathrm{ht}(F_1) = \mathrm{ht}(F_2) = k - 1$ (both strictly alternating). Semantically, $F_2 = 1 - y \cdot F_1$, so $\{F_1, F_2\}$ has no common roots in $\overline{\mathbb{F}}$. Moreover, $F_1$ is a non-constant polynomial in $\mathbb{F}[x_1, \dots, x_r]$ over *every* field $\mathbb{F}$ (including $\mathbb{Z}_2$): setting every variable to $0$ evaluates $M_d$ (and hence $F_1$) to $0$; conversely, since $T_1$ and $T_2$ use disjoint variables and each $M_d$ is built from variable-disjoint subformulas, we may set all variables of $T_2$ to $0$ (giving $T_2 \mapsto 0$) and inductively assign $\{0, 1\}$-values to the variables of $T_1$ so that every $\mathrm{Add}(A, B)$ evaluates one summand to $1$ and the other to $0$, yielding $T_1 \mapsto 1$ and $F_1 \mapsto 1 \ne 0$. Hence $F_1$ is non-constant in $\mathbb{F}[x_1, \dots, x_r]$.
2. **Short tree-like depth-$k$ $\mathcal{F}\text{-}\mathcal{PC}$ proof:**
   - Multiply $F_1$ by $y$ to derive $\mathrm{Mul}(F_1, y)$ (height $k$).
   - Apply `Expand-Root` to obtain $\mathrm{Add}(\mathrm{mul\_flat}(T_1, y),\, \mathrm{mul\_flat}(T_2, y))$ (height $k - 1$).
   - Rotate $y$ to the front of both summands via `Swap`, add $F_2$ (height $k - 1$), and cancel $\mathrm{mul\_flat}(y, T_j)$ against $\mathrm{mul\_flat}(-1, y, T_j)$ via `Unit`, `Factor-In-Add` (depth $\max(3, k) = k$), `Const` ($1 + (-1) \to 0$), `Zero`, and additive-zero elimination, arriving at $1$. Every line has height $\le k$ and total size is $O(2^k)$.
3. **Impossibility of depth-$k$ $\mathcal{F}\text{-}\mathcal{NS}$:**
   Suppose $G_1, G_2$ are any algebraic formulas whose polynomials satisfy the Nullstellensatz identity $F_1 G_1 + F_2 G_2 = 1$ in $\mathbb{F}[x_1, \dots, x_r, y]$.
   - We claim $G_1$ cannot compute a constant $c \in \mathbb{F}$. Indeed, if $G_1 = c \in \mathbb{F}$, then $(1 - y F_1) G_2 = 1 - c F_1$ in $\mathbb{F}[x_1, \dots, x_r][y]$. Since $F_1 \neq 0$, the polynomial $1 - y F_1$ has degree $1$ in $y$, whereas $1 - c F_1$ has degree $0$ in $y$. Hence $1 - y F_1$ divides $1 - c F_1$ only if $1 - c F_1 = 0$, forcing $F_1 = c^{-1}$ to be constant, contradicting that $F_1$ is non-constant!
   - Similarly, $G_2$ cannot be the zero polynomial, since $F_1 G_1 = 1$ would force $F_1$ to be a unit (hence constant) in $\mathbb{F}[x_1, \dots, x_r, y]$.
   - Therefore $G_1$ is a non-constant formula (in particular $G_1 \notin \{0, 1\}$) and $G_2$ is syntactically non-zero. Since $F_1 = \mathrm{Add}(T_1, T_2)$ has height $k - 1$ and top gate $\mathrm{Add}$, the product $\mathrm{mul\_flat}(F_1, G_1)$ (or $\mathrm{Mul}(F_1, G_1)$) has top gate $\mathrm{Mul}$ with child $F_1$, so $\mathrm{ht}(\mathrm{mul\_flat}(F_1, G_1)) \ge k$. Since $G_2 \neq 0$, the starting formula $\mathrm{add\_flat}(\mathrm{mul\_flat}(F_1, G_1), \mathrm{mul\_flat}(F_2, G_2))$ has top gate $\mathrm{Add}$ with child $\mathrm{mul\_flat}(F_1, G_1)$ of height $\ge k$, giving height **at least $k + 1$**. Thus no depth-$k$ $\mathcal{F}\text{-}\mathcal{NS}$ proof of $\{F_1, F_2\}$ exists. $\square$

### 4.3 Remarks on Scope and Consequences

1. **Dependence on tree-likeness:** Our proof relies essentially on $T_\pi$ being a tree in two places: (i) the number of leaves $L$ satisfies $L \le N \le S$ (whereas unfolding a DAG can produce $2^{\Omega(S)}$ root-to-leaf paths), and (ii) each internal node $v$ is contracted once under a single multiplier $W_v$. Consequently, the question of whether constant-depth $\mathcal{F}\text{-}\mathcal{NS}$ simulates *DAG-like* constant-depth $\mathcal{F}\text{-}\mathcal{PC}$ remains untouched (and genuinely distinct).
2. **Consequence for $\mathrm{AC}^0[p]$-Frege:** Combined with the standard polynomial simulation of DAG-like depth-$d$ Frege (with $\mathrm{MOD}_p$ gates) by tree-like depth-$(d+1)$ Frege with $\mathrm{MOD}_p$ gates ([Kra95, Lemma 4.4.8]) and Grigoriev–Hirsch's simulation of constant-depth Frege with $\mathrm{MOD}_p$ gates by constant-depth $\mathcal{F}\text{-}\mathcal{PC}$ over $\mathbb{Z}_p$ (`TR01-011` §5 / `GH03` Theorem 8, whose translation of Lemma 1 / Theorem 3 preserves tree-likeness for constant-depth formulas), Theorem 1 implies that constant-depth $\mathcal{F}\text{-}\mathcal{NS}$ over $\mathbb{Z}_p$ polynomially simulates $\mathrm{AC}^0[p]$-Frege. This provides a structural explanation for why proving lower bounds against constant-depth $\mathcal{F}\text{-}\mathcal{NS}$ over finite fields (without multilinearity or low individual-degree restrictions) is at least as hard as proving $\mathrm{AC}^0[p]$-Frege lower bounds.

---

## 5. Mechanical Verification

The standalone exact-arithmetic Cook–Reckhow checker and compiler [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/gh-tr01-011-cd-fns-vs-tree-fpc/verify.py) implements both Formalization A and Formalization B (independent iterative zero-trust verifiers for tree-like depth-$k$ $\mathcal{F}\text{-}\mathcal{PC}$ and depth-$d$ $\mathcal{F}\text{-}\mathcal{NS}$, plus both forward and reverse compilers) using exact `int`/`Fraction` arithmetic only. Running `.venv/bin/python -B -W error -u targets/gh-tr01-011-cd-fns-vs-tree-fpc/verify.py` verifies:
1. **Deep alternating chains ($L = 1, 2, 5, 10, 20$ over $\mathbb{Q}, \mathbb{Z}_5$):** `TR01-011` Theorem 2's intermediate term $T$ reaches alternation depth $2L = 40$, while our compiler yields verified $\mathcal{F}\text{-}\mathcal{NS}$ proofs of constant height $\le 6$ (Form A, $k=4$) and $\le 5$ (Form B, $k=3$).
2. **Tseitin tautologies on odd cycles $C_3, C_5, C_7$ (`TR01-011` §7, over $\mathbb{Q}, \mathbb{Z}_3, \mathbb{Z}_5$):** Verified tree-like depth-$3$ $\mathcal{F}\text{-}\mathcal{PC}$ proofs compile to verified depth-$5$ $\mathcal{F}\text{-}\mathcal{NS}$ proofs and compile back to tree-like depth-$5$ $\mathcal{F}\text{-}\mathcal{PC}$.
3. **Subset-Sum / PHP (`TR01-011` §6, eqs. (6.8)–(6.11), over $\mathbb{Q}$ for $n = 2, 3, 4$):** Verified tree-like depth-$4$ $\mathcal{F}\text{-}\mathcal{PC}$ proofs (up to $1298$ nodes) compile to verified depth-$6$ $\mathcal{F}\text{-}\mathcal{NS}$ proofs ($1295$ primitive steps for $n=4$) and compile back.
4. **Adversarial & branching edge cases (over $\mathbb{Q}, \mathbb{Z}_2, \mathbb{Z}_3, \mathbb{Z}_5, \mathbb{Z}_7$):** $m=1, L=1$, many unused axioms, multiplication by $Q_v = 0$, reverse-zero, depth-$k$ $\mathrm{Mul}$-gate multipliers, root constant evaluation/expansion, peak depth-$k$ $\mathrm{Add}$-nodes under active multiplication ancestors, and 30-leaf balanced branching proof trees with scrambled repeated axioms (both Form A and Form B).
5. **Exact-depth-$k$ obstruction ($k = 3, 4, 5, 6$ over $\mathbb{Q}, \mathbb{Z}_2, \mathbb{Z}_5$)** and **negative soundness tests** (confirming both verifiers reject DAG sharing, depth excess, and malformed steps).
