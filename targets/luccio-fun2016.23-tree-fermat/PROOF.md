# Proof: $X^k + Y^k = Z^k$ Has No Non-trivial Rooted Tree Solutions for Any $k \ge 2$

This document proves the negative resolution recorded in [TARGET.md](TARGET.md) for Section 4, Equation (5) (p. 23:10) of Fabrizio Luccio, *An Arithmetic for Rooted Trees*, *FUN 2016*, *LIPIcs* **49**, pp. 23:1–23:14 (`doi:10.4230/LIPIcs.FUN.2016.23`). All arithmetic and tree-structural checks are independently verified by [verify.py](verify.py).

## Notation

To avoid clashing with vertex counts $n_T$, we write the exponent as $k \ge 2$. We identify rooted unordered trees up to rooted isomorphism. For any positive tree $T$, let:

- $r(T)$ be the root of $T$ and $n_T = |V(T)| \ge 1$ be its number of vertices;
- $s(T)$ be the **multiset** of (isomorphism classes of) rooted subtrees rooted at the children of $r(T)$;
- $r_T = |s(T)|$ be the root degree (number of children of $r(T)$, counted with multiplicity in $s(T)$).

Two positive trees $T_1, T_2$ are isomorphic if and only if $s(T_1) = s(T_2)$ as multisets. For any positive trees $A, B$, $A + B$ satisfies $s(A + B) = s(A) \uplus s(B)$ (multiset union), $r_{A+B} = r_A + r_B$, and $n_{A+B} = n_A + n_B - 1$. Also $n_T = 1 \iff T = \mathbf{1} \iff s(T) = \emptyset \iff r_T = 0$.

For any signed tree $T$ (positive or negative, as defined on p. 23:8), let $|T|$ denote the positive tree obtained by making all non-root vertices positive (with $|\mathbf{1}| = \mathbf{1}$), and set $n_T = n_{|T|}$. Note that for any $S \in s(T)$, $n_S \le n_T - 1 < n_T$.

---

## Claim 1 (Root-Subtree Decomposition of $T \cdot U$)

For all positive trees $T$ and $U$:
$$s(T \cdot U) = s(U) \uplus \{T_i \cdot U : T_i \in s(T)\}$$
(as a multiset union), and consequently
$$r_{T \cdot U} = r_T + r_U \qquad \text{and} \qquad n_{T \cdot U} = n_T \cdot n_U.$$

**Proof.** By definition (Section 2, p. 23:4), $T \cdot U$ is obtained by starting with $T$ and, for each vertex $x \in V(T)$ independently, attaching a disjoint copy of each subtree in $s(U)$ as new children of $x$. Consider the children of the root $r(T \cdot U) = r(T)$:

1. The newly attached copies of the subtrees in $s(U)$ placed at $x = r(T)$. No vertices inside these copies belong to $V(T)$, so none receives any further attachment; thus these rooted subtrees remain exact copies of the elements of $s(U)$.
2. The original children $r(T_i)$ of $r(T)$ in $T$, for each $T_i \in s(T)$. In $T \cdot U$, the subtree rooted at $r(T_i)$ consists of $T_i$ with a disjoint copy of $s(U)$ attached to every vertex of $T_i$ — which by definition is $T_i \cdot U$.

These two sets of children are disjoint and exhaust all children of $r(T \cdot U)$, giving $s(T \cdot U) = s(U) \uplus \{T_i \cdot U : T_i \in s(T)\}$ and $r_{T \cdot U} = r_U + r_T$.

For $n_{T \cdot U}$, we induct on $n_T$. If $n_T = 1$ ($T = \mathbf{1}$, $s(T) = \emptyset$), then $s(\mathbf{1} \cdot U) = s(U)$, so $n_{\mathbf{1} \cdot U} = n_U = 1 \cdot n_U$. For $n_T \ge 2$, every $T_i \in s(T)$ has $n_{T_i} < n_T$, so by the induction hypothesis:
$$n_{T \cdot U} = 1 + \sum_{S \in s(U)} n_S + \sum_{T_i \in s(T)} n_{T_i \cdot U} = n_U + \left(\sum_{T_i \in s(T)} n_{T_i}\right) n_U = n_U + (n_T - 1) n_U = n_T n_U. \qquad \square$$

*(In addition, $\mathbf{1} \cdot U = U$ since $s(\mathbf{1}) = \emptyset$, and $T \cdot \mathbf{1} = T$ since $s(\mathbf{1}) = \emptyset$ attaches no subtrees to any vertex of $T$.)*

---

## Claim 2 (Associativity and Structure of $T^k$)

For all positive trees $T, U, V$, $(T \cdot U) \cdot V = T \cdot (U \cdot V)$. Hence, for every integer $k \ge 1$, the power $T^k$ is unambiguously defined, satisfies $T^k = T^{k-1} \cdot T$ for $k \ge 2$, and obeys:
$$r_{T^k} = k \cdot r_T, \qquad n_{T^k} = n_T^k, \qquad s(T^k) = s(T) \uplus \{U \cdot T : U \in s(T^{k-1})\}.$$

**Proof.** We prove $(T \cdot U) \cdot V = T \cdot (U \cdot V)$ by induction on $n_T$. If $n_T = 1$ ($T = \mathbf{1}$), both sides equal $U \cdot V$. For $n_T \ge 2$, applying Claim 1 twice to each side gives:
$$\begin{aligned}
s((T \cdot U) \cdot V) &= s(V) \uplus \{S \cdot V : S \in s(T \cdot U)\} \\
&= s(V) \uplus \{U_j \cdot V : U_j \in s(U)\} \uplus \{(T_i \cdot U) \cdot V : T_i \in s(T)\},
\end{aligned}$$
and
$$\begin{aligned}
s(T \cdot (U \cdot V)) &= s(U \cdot V) \uplus \{T_i \cdot (U \cdot V) : T_i \in s(T)\} \\
&= s(V) \uplus \{U_j \cdot V : U_j \in s(U)\} \uplus \{T_i \cdot (U \cdot V) : T_i \in s(T)\}.
\end{aligned}$$
Since $n_{T_i} < n_T$ for every $T_i \in s(T)$, the induction hypothesis gives $(T_i \cdot U) \cdot V = T_i \cdot (U \cdot V)$, so $s((T \cdot U) \cdot V) = s(T \cdot (U \cdot V))$, and hence $(T \cdot U) \cdot V = T \cdot (U \cdot V)$.

For $k \ge 2$, writing $T^k = T^{k-1} \cdot T$ and applying Claim 1 yields $s(T^k) = s(T) \uplus \{U \cdot T : U \in s(T^{k-1})\}$, and by induction on $k$, $r_{T^k} = r_{T^{k-1}} + r_T = k r_T$ and $n_{T^k} = n_{T^{k-1}} n_T = n_T^k$. $\square$

---

## Claim 3 (Right-Suffix Divisibility)

Let $U, W, X, Z$ be positive trees with $1 \le n_X < n_Z$. If $U \cdot X = W \cdot Z$, then there exists a positive tree $Q$ with $n_Q \ge 2$ such that $Z = Q \cdot X$. In particular, $n_X \mid n_Z$ and $n_Z \ge 2 n_X$.

**Proof.** Put $T = U \cdot X = W \cdot Z$. By Claim 1 applied to $T = W \cdot Z$,
$$s(T) = s(Z) \uplus \{W_j \cdot Z : W_j \in s(W)\}.$$
Every tree $S \in s(Z)$ has $n_S \le n_Z - 1 < n_Z$, whereas every tree $W_j \cdot Z$ has $n_{W_j \cdot Z} = n_{W_j} n_Z \ge n_Z$ (since $n_{W_j} \ge 1$). Therefore, keeping only trees of vertex count strictly less than $n_Z$ recovers $s(Z)$ exactly:
$$s(Z) = \{S \in s(T) : n_S < n_Z\}$$
(as a sub-multiset of $s(T)$).

Now apply Claim 1 to $T = U \cdot X$:
$$s(T) = s(X) \uplus \{U_i \cdot X : U_i \in s(U)\}.$$
Every $S \in s(X)$ satisfies $n_S < n_X < n_Z$. Setting $\mathcal{M} = \{U_i \in s(U) : n_{U_i} n_X < n_Z\}$ (as a sub-multiset of $s(U)$), we obtain:
$$s(Z) = \{S \in s(T) : n_S < n_Z\} = s(X) \uplus \{U_i \cdot X : U_i \in \mathcal{M}\}.$$
Let $Q$ be the positive rooted unordered tree whose multiset of root subtrees is $s(Q) = \mathcal{M}$ (i.e., a single root with the trees in $\mathcal{M}$ attached as its children). By Claim 1,
$$s(Q \cdot X) = s(X) \uplus \{U_i \cdot X : U_i \in \mathcal{M}\} = s(Z),$$
so $Z = Q \cdot X$. Hence $n_Z = n_Q \cdot n_X$ by Claim 1. Because $n_Z > n_X$, we must have $n_Q \ge 2$, and therefore $n_X \mid n_Z$ and $n_Z \ge 2 n_X$. $\square$

---

## Theorem (No Non-trivial Solutions to $X^k + Y^k = Z^k$ for Any $k \ge 2$)

For every integer $k \ge 2$, there exist no (positive or negative) rooted unordered trees $X, Y, Z$ with $n_X, n_Y, n_Z \ge 2$ satisfying $X^k + Y^k = Z^k$.

### Step 1: Reduction to Positive Trees

By the sign rules in Section 4 (p. 23:8), $A \cdot B$ has underlying positive tree $|A| \cdot |B|$ and sign $\mathrm{sgn}(A)\mathrm{sgn}(B) \in \{+1, -1\}$ whenever $n_A, n_B \ge 2$. Hence for any signed tree $T$ with $n_T \ge 2$ and any $k \ge 2$, $T^k$ is a signed tree with $|T^k| = |T|^k$, sign $\mathrm{sgn}(T)^k$, and $n_{T^k} = n_T^k \ge 2^k \ge 4 > 1$.

Now suppose $X^k + Y^k = Z^k$ with $n_X, n_Y, n_Z \ge 2$. Consider the signs of $X^k$ and $Y^k$:

- If $X^k$ and $Y^k$ have the same sign $\sigma$, then $Z^k$ has sign $\sigma$ and $|X|^k + |Y|^k = |Z|^k$.
- If $X^k$ and $Y^k$ have opposite signs, relabeling $X, Y$ if necessary so that the larger multiset contains the smaller (by definition of addition of opposite-signed trees on p. 23:8), we have $s(|Y|^k) \subseteq s(|X|^k)$ (as multisets) and $s(|Z|^k) = s(|X|^k) \setminus s(|Y|^k)$. (Equality $s(|Y|^k) = s(|X|^k)$ would give $Z^k = \mathbf{1}$, contradicting $n_{Z^k} \ge 4$.) Hence $s(|X|^k) = s(|Y|^k) \uplus s(|Z|^k)$, so $|Y|^k + |Z|^k = |X|^k$.

In every case, there exist **positive** trees $A, B, C$ with $n_A, n_B, n_C \ge 2$ such that
$$A^k + B^k = C^k.$$

### Step 2: Contradiction for Positive Trees

Assume without loss of generality that $n_A \le n_B$. By Claim 2 and the vertex-count formula for addition,
$$n_C^k = n_A^k + n_B^k - 1.$$
Since $n_A \ge 2$ and $k \ge 2$, we have $n_A^k - 1 \ge 3 > 0$, so $n_C^k > n_B^k$ and therefore
$$2 \le n_A \le n_B < n_C.$$

From $A^k + B^k = C^k$, we have the multiset equality
$$s(C^k) = s(A^k) \uplus s(B^k). \tag{$\ast$}$$
Taking cardinalities and applying Claim 2 gives
$$k r_C = r_{C^k} = r_{A^k} + r_{B^k} = k r_A + k r_B,$$
and dividing by $k \ge 2$ yields
$$r_C = r_A + r_B.$$
Since $n_A, n_B \ge 2$, we have $r_A \ge 1$ and $r_B \ge 1$, so $r_C > r_A$. Because $k - 1 \ge 1$, it follows that
$$(k - 1) r_C > (k - 1) r_A.$$

Now expand both sides of $(\ast)$ using Claim 2:
$$s(C) \uplus M_C = s(A) \uplus M_A \uplus s(B) \uplus M_B,$$
where
$$M_C = \{W \cdot C : W \in s(C^{k-1})\}, \quad M_A = \{U \cdot A : U \in s(A^{k-1})\}, \quad M_B = \{V \cdot B : V \in s(B^{k-1})\}.$$
Note the following:

1. Every tree in $M_C$ has the form $W \cdot C$ with $n_W \ge 1$, hence has vertex count $n_W n_C \ge n_C$.
2. Every tree in $s(A)$ has vertex count $< n_A < n_C$, and every tree in $s(B)$ has vertex count $< n_B < n_C$.
3. Therefore, $M_C$ is a sub-multiset of $M_A \uplus M_B$.
4. By Claim 2, $|M_C| = r_{C^{k-1}} = (k - 1) r_C > (k - 1) r_A = r_{A^{k-1}} = |M_A|$.

If $M_C$ shared no element with $M_B$, then every tree $S$ would satisfy $\mathrm{mult}_{M_C}(S) \le \mathrm{mult}_{M_A}(S)$, implying $|M_C| \le |M_A|$, a contradiction. Therefore, $M_C$ and $M_B$ share at least one tree: there exist $W \in s(C^{k-1})$ and $V \in s(B^{k-1})$ such that
$$W \cdot C = V \cdot B.$$

Since $1 \le n_B < n_C$, Claim 3 implies $n_C \ge 2 n_B$ (and in fact $n_B \mid n_C$; by the same argument with $r_C > r_B$, also $n_A \mid n_C$, though $n_C \ge 2 n_B$ alone already suffices). Finally, since $k \ge 2$ and $n_A \le n_B$:
$$n_C^k \ge (2 n_B)^k = 2^k n_B^k \ge 4 n_B^k > 2 n_B^k - 1 \ge n_A^k + n_B^k - 1 = n_C^k,$$
a contradiction. $\square$

---

## Corollary (Pythagorean Trees and $\{4, 7, 8\}$)

Setting $k = 2$, no positive or negative rooted unordered trees $X, Y, Z$ with $n_X, n_Y, n_Z \ge 2$ satisfy $X^2 + Y^2 = Z^2$. In particular, there are no Pythagorean trees with vertex counts $\{4, 7, 8\}$ (nor for any other quasi-Pythagorean triple with all entries $\ge 2$).

*(Remark: A stronger divisibility contradiction also follows immediately from the same argument: since $r_C > r_B$ as well, $M_C$ also meets $M_A$, giving both $n_A \mid n_C$ and $n_B \mid n_C$ with $n_A \le n_B < n_C$, so $A$ and $B$ are both right factors of $C$. If $n_A = n_B$, then $2 n_A^k - 1 = n_C^k$ gives $n_A^k \mid 1$, contradicting $n_A \ge 2$; if $n_A < n_B$, then Claim 3 yields $n_A \mid n_B$, so substituting into $n_A^k + n_B^k - 1 = n_C^k$ again yields $n_A^k \mid 1$, contradicting $n_A \ge 2$.)*

## Scope and Non-Claims

- This proof covers all non-trivial solutions ($n_X, n_Y, n_Z \ge 2$) over both positive and negative trees in Luccio's rooted tree arithmetic, for every integer $k \ge 2$.
- Degenerate solutions involving the additive identity $\mathbf{1}$ (namely $\mathbf{1}^k + Y^k = Y^k$, $X^k + \mathbf{1}^k = X^k$, and for odd $k$, $X^k + (-X)^k = \mathbf{1}^k$) are valid because $\mathbf{1} + A = A$ and $\mathbf{1} = -\mathbf{1}$.
- The exponent $k = 1$ is excluded by the problem statement ($k \ge 2$); indeed $X + Y = Z$ has infinitely many solutions.
- This proof does not address counting mult-prime trees, Equation (4), or shorter tree encodings.
