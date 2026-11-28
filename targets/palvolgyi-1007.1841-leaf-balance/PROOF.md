# Sharpness of Pálvölgyi's $\frac{3}{2}$ Protocol-Tree Leaf-Balance Bound

## 1. Exact Primary-Source Statement and Resolution

In his 2005 Eötvös Loránd University MSc thesis *"Communication Complexity"* (posted to arXiv as `arXiv:1007.1841v1`, `szakdolgozat.tex`), Dömötör Pálvölgyi defines deterministic communication protocol trees (`szakdolgozat.tex`, line 144) and leaf-count partition numbers (`szakdolgozat.tex`, lines 188 and 195–196):

> **Definition (`szakdolgozat.tex`, line 144):** *A Protocol is a binary tree. There is a function $X \rightarrow \{0,1\}$ or $Y \rightarrow \{0,1\}$ associated to each of the internal nodes and there is an element from $Z$ belonging to each leaf. If we start from the root of the tree and turn at each node at the direction determined by the function, we have to end in a leaf with the value $f(x,y)$.*
>
> **Convention (`szakdolgozat.tex`, line 157):** *From now on, $Z$ will be $\{0,1\}$ because these are the most studied functions and the ones we are dealing with in this paper. We also assume, unless we state otherwise, that $X = Y = \{0,1\}^n$.*
>
> **Definitions (`szakdolgozat.tex`, lines 188, 195–196):** *We call the leaves that lead to a 0-rectangle 0-leaves and those that lead to a 1-rectangle 1-leaves.*
> - *The protocol partition number of $f$, $C^P(f)$, is the smallest number of leaves in a protocol-tree that computes $f$.*
> - *The protocol 0-partition number of $f$, $C_0^P(f)$, is the smallest number of 0-leaves in a protocol-tree that computes $f$. Similarly, $C_1^P(f)$ is the smallest number of 1-leaves.*

In Section 1.3 (`szakdolgozat.tex`, lines 452–458), Pálvölgyi proves:

```tex
\begin{lem} $C^P_0(f) \leq \frac{3}{2} C^P_1(f)$ unless $C^P(f) \leq 3$.
\end{lem}
\begin{cor} $C^P_1(f) \leq \frac{3}{2} C^P_0(f)$ unless $C^P(f) \leq 3$.
\end{cor}
```

and explicitly states the following open question (`szakdolgozat.tex`, line 458):

> *"However, it still remains an open question whether the $\frac{3}{2}$ can be improved or not. Even $C^P_0(f)/C^P_1(f) \stackrel{C^P(f) \rightarrow \infty}{\longrightarrow} 1$ is possible, but we do not think that is likely."*

### Main Theorem (Complete Negative Answer to Improvement of $\frac{3}{2}$)

**Theorem 1.** For every integer $m \ge 2$, there is an explicit symmetric Boolean function $W_m : X_m \times Y_m \to \{0,1\}$ with $|X_m| = |Y_m| = 3m$ satisfying
$$C^P_0(W_m) = 3m, \qquad C^P_1(W_m) = 2m, \qquad C^P(W_m) = 5m, \qquad \frac{C^P_0(W_m)}{C^P_1(W_m)} = \frac{3}{2}.$$
Moreover, for every integer $n \ge 3$ and $m := \lfloor 2^n / 3 \rfloor \ge 2$, padding $W_m$ by row/column duplication yields an explicit function $f_n : \{0,1\}^n \times \{0,1\}^n \to \{0,1\}$ satisfying
$$C^P_0(f_n) = 3m, \qquad C^P_1(f_n) = 2m, \qquad C^P(f_n) = 5m, \qquad \frac{C^P_0(f_n)}{C^P_1(f_n)} = \frac{3}{2},$$
with $C^P(f_n) = 5\lfloor 2^n/3\rfloor \to \infty$ as $n \to \infty$. The complementary functions $\overline{W_m} = 1 - W_m$ and $\overline{f_n} = 1 - f_n$ swap $C^P_0$ and $C^P_1$, yielding $C^P_1(\overline{f_n}) / C^P_0(\overline{f_n}) = \frac{3}{2}$ with $C^P(\overline{f_n}) = 5m \to \infty$.

**Corollary 2.** The constant $\frac{3}{2}$ in both Pálvölgyi's Lemma (`szakdolgozat.tex`, line 452) and Corollary (`szakdolgozat.tex`, line 455) **cannot be improved**, neither by a smaller multiplicative constant nor by subtracting any additive constant, even asymptotically as $C^P(f) \to \infty$ (and under the domain restriction $X = Y = \{0,1\}^n$ of line 157):
$$\limsup_{C^P(f) \to \infty} \frac{C^P_0(f)}{C^P_1(f)} = \limsup_{C^P(f) \to \infty} \frac{C^P_1(f)}{C^P_0(f)} = \frac{3}{2}.$$
In particular, the possibility $C^P_0(f)/C^P_1(f) \xrightarrow{C^P(f)\to\infty} 1$ is **false** (confirming Pálvölgyi's expectation).

---

## 2. Construction of $W_m$ and Fundamental Identities

Fix an integer $m \ge 2$, and write $[m] := \{1, 2, \dots, m\}$. Let
$$X_m := A \sqcup B \sqcup C, \qquad Y_m := D \sqcup E \sqcup F,$$
where $A = \{a_1, \dots, a_m\}$, $B = \{b_1, \dots, b_m\}$, $C = \{c_1, \dots, c_m\}$ are disjoint $m$-element row sets and $D = \{d_1, \dots, d_m\}$, $E = \{e_1, \dots, e_m\}$, $F = \{f_1, \dots, f_m\}$ are disjoint $m$-element column sets, so $|X_m| = |Y_m| = 3m$.

Let $I_m$ be the $m \times m$ identity matrix, $J_m$ the $m \times m$ all-ones matrix, and $\mathbf{0}$ the $m \times m$ all-zeros matrix. Define $W_m : X_m \times Y_m \to \{0,1\}$ by its $3m \times 3m$ matrix (with rows ordered $A, B, C$ and columns ordered $D, E, F$):
$$W_m := \begin{pmatrix}
J_m - I_m & J_m - I_m & \mathbf{0} \\
J_m - I_m & J_m & I_m \\
\mathbf{0} & I_m & I_m
\end{pmatrix}.$$
Explicitly, for all $i, j \in [m]$:
$$\begin{aligned}
W_m(a_i, d_j) &= \mathbf{1}[i \neq j], & W_m(a_i, e_j) &= \mathbf{1}[i \neq j], & W_m(a_i, f_j) &= 0, \\
W_m(b_i, d_j) &= \mathbf{1}[i \neq j], & W_m(b_i, e_j) &= 1, & W_m(b_i, f_j) &= \mathbf{1}[i = j], \\
W_m(c_i, d_j) &= 0, & W_m(c_i, e_j) &= \mathbf{1}[i = j], & W_m(c_i, f_j) &= \mathbf{1}[i = j].
\end{aligned}$$
Let $\overline{W_m} := J_{3m} - W_m$ be the $\{0,1\}$-matrix of $0$-entries of $W_m$ (so $\overline{W_m}(x, y) = 1 - W_m(x, y)$):
$$\overline{W_m} = \begin{pmatrix}
I_m & I_m & J_m \\
I_m & \mathbf{0} & J_m - I_m \\
J_m & J_m - I_m & J_m - I_m
\end{pmatrix}.$$

Two elementary identities hold immediately from the definition:

1. **Symmetry:** Under the bijection $\tau : X_m \to Y_m$ sending $a_i \mapsto d_i$, $b_i \mapsto e_i$, $c_i \mapsto f_i$, both $W_m$ and $\overline{W_m}$ are symmetric matrices:
   $$W_m(x, \tau(x')) = W_m(x', \tau(x)) \quad \text{and} \quad \overline{W_m}(x, \tau(x')) = \overline{W_m}(x', \tau(x)) \qquad \forall x, x' \in X_m.$$
2. **Row-triple linear identity:** For every $i \in [m]$ and every $y \in Y_m$,
   $$W_m(a_i, y) + W_m(c_i, y) = W_m(b_i, y),$$
   and equivalently,
   $$\overline{W_m}(a_i, y) - \overline{W_m}(b_i, y) + \overline{W_m}(c_i, y) = 1.$$
   *Verification:* For fixed $i \in [m]$ and all $j \in [m]$:
   - $y = d_i$: $W_m$ gives $0 + 0 = 0$ ($\overline{W_m}$ gives $1 - 1 + 1 = 1$);
   - $y = d_j$ ($j \neq i$): $1 + 0 = 1$ ($0 - 0 + 1 = 1$);
   - $y = e_i$: $0 + 1 = 1$ ($1 - 0 + 0 = 1$);
   - $y = e_j$ ($j \neq i$): $1 + 0 = 1$ ($0 - 0 + 1 = 1$);
   - $y = f_i$: $0 + 1 = 1$ ($1 - 0 + 0 = 1$);
   - $y = f_j$ ($j \neq i$): $0 + 0 = 0$ ($1 - 1 + 1 = 1$).

---

## 3. Upper Bounds: An Explicit Protocol Tree with $3m$ Zero-Leaves and $2m$ One-Leaves

**Proposition 3.** For every $m \ge 2$, there is a deterministic protocol tree computing $W_m$ that has exactly $3m$ zero-leaves and $2m$ one-leaves ($5m$ leaves in total). Consequently,
$$C^P_0(W_m) \le 3m, \qquad C^P_1(W_m) \le 2m, \qquad C^P(W_m) \le 5m.$$

*Proof.* Partition $X_m$ into the $m$ disjoint row-triples $B_i := \{a_i, b_i, c_i\}$ for $i \in [m]$.
1. **Top phase (Alice):** Using $m - 1$ internal Alice nodes (for instance, testing $x \in B_1$, then $x \in B_2$, $\dots$, up to $x \in B_{m-1}$), Alice identifies the unique index $i \in [m]$ such that $x \in B_i$. This partitions $X_m \times Y_m$ into the $m$ strips $B_i \times Y_m$.
2. **Strip protocol on $B_i \times Y_m$:** For each fixed $i \in [m]$, Alice and Bob run the following 5-leaf subtree:
   - **Step 1 (Bob):** Test whether $y \in \{e_i, f_i\}$.
     - **If $y \in \{e_i, f_i\}$ (Step 2a, Alice):** Test whether $x = a_i$.
       - If $x = a_i$: output **$0$** (leaf rectangle $\{a_i\} \times \{e_i, f_i\}$).
       - If $x \in \{b_i, c_i\}$: output **$1$** (leaf rectangle $\{b_i, c_i\} \times \{e_i, f_i\}$).
     - **If $y \notin \{e_i, f_i\}$ (Step 2b, Alice):** Test whether $x = c_i$.
       - If $x = c_i$: output **$0$** (leaf rectangle $\{c_i\} \times (Y_m \setminus \{e_i, f_i\})$).
       - If $x \in \{a_i, b_i\}$ (**Step 3, Bob**): Test whether $y \in (D \setminus \{d_i\}) \cup (E \setminus \{e_i\})$.
         - If yes: output **$1$** (leaf rectangle $\{a_i, b_i\} \times ((D \setminus \{d_i\}) \cup (E \setminus \{e_i\}))$).
         - If no (so $y \in \{d_i\} \cup (F \setminus \{f_i\})$): output **$0$** (leaf rectangle $\{a_i, b_i\} \times (\{d_i\} \cup (F \setminus \{f_i\}))$).

*Correctness:* Note that $Y_m \setminus \{e_i, f_i\} = ((D \setminus \{d_i\}) \cup (E \setminus \{e_i\})) \sqcup (\{d_i\} \cup (F \setminus \{f_i\}))$. Checking each of the five leaf rectangles directly against the definition of $W_m$:
- On $\{a_i\} \times \{e_i, f_i\}$: $W_m(a_i, e_i) = W_m(a_i, f_i) = 0$.
- On $\{b_i, c_i\} \times \{e_i, f_i\}$: $W_m(b_i, e_i) = W_m(b_i, f_i) = W_m(c_i, e_i) = W_m(c_i, f_i) = 1$.
- On $\{c_i\} \times (Y_m \setminus \{e_i, f_i\})$: $W_m(c_i, d_j) = 0$ for all $j$, and $W_m(c_i, e_j) = W_m(c_i, f_j) = 0$ for all $j \neq i$.
- On $\{a_i, b_i\} \times ((D \setminus \{d_i\}) \cup (E \setminus \{e_i\}))$: $W_m(a_i, d_j) = W_m(a_i, e_j) = W_m(b_i, d_j) = W_m(b_i, e_j) = 1$ for all $j \neq i$.
- On $\{a_i, b_i\} \times (\{d_i\} \cup (F \setminus \{f_i\}))$: $W_m(a_i, d_i) = W_m(b_i, d_i) = 0$, $W_m(a_i, f_j) = 0$ for all $j$, and $W_m(b_i, f_j) = 0$ for all $j \neq i$.

Each strip subtree has $3$ zero-leaves and $2$ one-leaves, so the combined protocol tree computes $W_m$ with $3m$ zero-leaves and $2m$ one-leaves ($5m$ total). $\square$

---

## 4. Exact Ranks Over $\mathbb{Q}$ and the Lower Bound $C^P_1(W_m) = 2m$

Throughout, matrix ranks are taken over the field $\mathbb{Q}$ of rational numbers.

**Lemma 4.** For every $m \ge 2$, $\mathrm{rank}_{\mathbb{Q}}(W_m) = 2m$, and therefore $C^P_1(W_m) = 2m$.

*Proof.* Consider the $2m \times 2m$ submatrix of $W_m$ on rows $A \cup C$ and columns $D \cup F$:
$$W_m[(A \cup C) \times (D \cup F)] = \begin{pmatrix} J_m - I_m & \mathbf{0} \\ \mathbf{0} & I_m \end{pmatrix}.$$
To see that $J_m - I_m$ is nonsingular over $\mathbb{Q}$ for $m \ge 2$, suppose $(J_m - I_m)v = 0$ for $v = (v_1, \dots, v_m)^\top \in \mathbb{Q}^m$, and set $S := \sum_{j=1}^m v_j$. Then $S - v_i = 0$, so $v_i = S$ for every $i \in [m]$. Summing over $i \in [m]$ gives $S = mS$, i.e., $(m - 1)S = 0$. Since $m \ge 2$, we obtain $S = 0$ and thus $v = 0$. Hence $\mathrm{diag}(J_m - I_m, I_m)$ is invertible, so $\mathrm{rank}_{\mathbb{Q}}(W_m) \ge 2m$. (Together with the $m$ row relations $W_m(b_i, \cdot) = W_m(a_i, \cdot) + W_m(c_i, \cdot)$, we have $\mathrm{rank}_{\mathbb{Q}}(W_m) = 2m$.)

Now let $T$ be any deterministic protocol tree computing $W_m$. Each leaf $\ell$ of $T$ corresponds to a rectangle $R_\ell \times C_\ell \subseteq X_m \times Y_m$, and the rectangles of all reachable leaves partition $X_m \times Y_m$. Thus $W_m$ equals the sum of the indicator matrices $\mathbf{1}_{R_\ell \times C_\ell}$ over all reachable $1$-leaves $\ell$ of $T$. Each indicator matrix $\mathbf{1}_{R_\ell \times C_\ell}$ has rank $1$ over $\mathbb{Q}$, so by subadditivity of matrix rank, the number of $1$-leaves in $T$ is at least $\mathrm{rank}_{\mathbb{Q}}(W_m) = 2m$. Taking the minimum over all protocol trees $T$ gives $C^P_1(W_m) \ge 2m$. Combining with Proposition 3 yields $C^P_1(W_m) = 2m$. $\square$

**Lemma 5.** For every $m \ge 2$, $\mathrm{rank}_{\mathbb{Q}}(\overline{W_m}) \ge 2m + 1$.

*Proof.* Consider the $(2m + 1) \times (2m + 1)$ submatrix $N := \overline{W_m}[(A \cup B \cup \{c_1\}) \times (D \cup E \cup \{f_1\})]$. Letting $\mathbf{1}_m \in \mathbb{Q}^m$ be the all-ones column vector and $e_1 = (1, 0, \dots, 0)^\top \in \mathbb{Q}^m$, we have
$$N = \begin{pmatrix}
I_m & I_m & \mathbf{1}_m \\
I_m & \mathbf{0} & \mathbf{1}_m - e_1 \\
\mathbf{1}_m^\top & (\mathbf{1}_m - e_1)^\top & 0
\end{pmatrix}.$$
Suppose $N \begin{pmatrix} x \\ y \\ z \end{pmatrix} = 0$ with $x, y \in \mathbb{Q}^m$ and $z \in \mathbb{Q}$. The three block equations read:
1. $x + y + z \mathbf{1}_m = 0$,
2. $x + z(\mathbf{1}_m - e_1) = 0$,
3. $\mathbf{1}_m^\top x + (\mathbf{1}_m - e_1)^\top y = 0$.

Equation (2) gives $x = -z(\mathbf{1}_m - e_1)$. Substituting into (1) gives $y = -x - z\mathbf{1}_m = -z e_1$. Substituting both into (3) gives
$$0 = \mathbf{1}_m^\top \big(-z(\mathbf{1}_m - e_1)\big) + (\mathbf{1}_m - e_1)^\top (-z e_1) = -z(m - 1) + 0 = -(m - 1)z.$$
Since $m \ge 2$, it follows that $z = 0$, and hence $x = 0$ and $y = 0$. Thus $N$ is invertible over $\mathbb{Q}$, proving $\mathrm{rank}_{\mathbb{Q}}(\overline{W_m}) \ge 2m + 1$. $\square$

---

## 5. The Subadditive Protocol-Tree Invariant $\Psi$ and Lower Bound $C^P_0(W_m) = 3m$

As shown in Section 7, $C^D_0(W_m) = \mathrm{rank}_{\mathbb{Q}}(\overline{W_m}) = 2m + 1$, so neither matrix rank nor arbitrary rectangle partitions can prove $C^P_0(W_m) = 3m$. Instead, we define a subadditive potential function $\Psi$ on subrectangles $R \times C \subseteq X_m \times Y_m$ that strengthens rank by tracking intact index blocks.

For any subsets $R \subseteq X_m$ and $C \subseteq Y_m$:
- Define the set of **complete blocks** of $(R, C)$ by
  $$K(R, C) := \big\{ i \in [m] : \{a_i, b_i, c_i\} \subseteq R \text{ and } \{d_i, e_i, f_i\} \subseteq C \big\}, \qquad k(R, C) := |K(R, C)|.$$
- Define the integer-valued invariant $\Psi(R, C)$ by setting $\Psi(R, C) := 0$ whenever $R = \emptyset$ or $C = \emptyset$, and otherwise:
  $$\Psi(R, C) := \mathrm{rank}_{\mathbb{Q}}\big(\overline{W_m}[R \times C]\big) + \max\big(0,\, k(R, C) - 1\big).$$

**Lemma 6 (Symmetry and Leaf Values).** Fix $m \ge 2$.
1. For all $R \subseteq X_m$ and $C \subseteq Y_m$, writing $\tau(R) \subseteq Y_m$ and $\tau^{-1}(C) \subseteq X_m$ via the symmetry bijection $\tau$ of Section 2, we have $\Psi(R, C) = \Psi(\tau^{-1}(C), \tau(R))$.
2. If $R \times C$ is a monochromatic $1$-rectangle of $W_m$ (or is empty), then $\Psi(R, C) = 0$.
3. If $R \times C$ is a nonempty monochromatic $0$-rectangle of $W_m$, then $\Psi(R, C) = 1$.

*Proof.* (1) Under $\tau$, the matrix $\overline{W_m}[R \times C]$ is the transpose of $\overline{W_m}[\tau^{-1}(C) \times \tau(R)]$, so they have equal rank over $\mathbb{Q}$, and $K(R, C) = K(\tau^{-1}(C), \tau(R))$.

(2) If $R = \emptyset$ or $C = \emptyset$, $\Psi(R, C) = 0$ by definition. If $R, C \neq \emptyset$ and $W_m$ is identically $1$ on $R \times C$, then $\overline{W_m}[R \times C]$ is the zero matrix (rank $0$), and $k(R, C) = 0$ since for every $i \in [m]$ we have $W_m(a_i, d_i) = 0 \neq 1$. Hence $\Psi(R, C) = 0 + 0 = 0$.

(3) If $R, C \neq \emptyset$ and $W_m$ is identically $0$ on $R \times C$, then $\overline{W_m}[R \times C]$ is the all-ones matrix $J_{|R| \times |C|}$ (rank $1$), and $k(R, C) = 0$ since for every $i \in [m]$ we have $W_m(b_i, e_i) = 1 \neq 0$. Hence $\Psi(R, C) = 1 + 0 = 1$. $\square$

**Lemma 7 (Subadditivity of $\Psi$ under Row and Column Partitions).** Fix $m \ge 2$ and subsets $R \subseteq X_m$, $C \subseteq Y_m$.
1. For every disjoint partition $R = R_1 \sqcup R_2$, we have $\Psi(R_1, C) + \Psi(R_2, C) \ge \Psi(R, C)$.
2. For every disjoint partition $C = C_1 \sqcup C_2$, we have $\Psi(R, C_1) + \Psi(R, C_2) \ge \Psi(R, C)$.

*Proof.* By Lemma 6(1), part (2) follows immediately from part (1) by swapping rows and columns via $\tau$. We now prove part (1).

If $C = \emptyset$, $R_1 = \emptyset$, or $R_2 = \emptyset$, the inequality is an equality ($\Psi(\emptyset, \cdot) = \Psi(\cdot, \emptyset) = 0$). Assume therefore that $R_1, R_2, C$ are all nonempty. Let
$$M := \overline{W_m}[R \times C], \qquad M_1 := \overline{W_m}[R_1 \times C], \qquad M_2 := \overline{W_m}[R_2 \times C],$$
and let $\mathrm{Row}(M_1), \mathrm{Row}(M_2) \subseteq \mathbb{Q}^{|C|}$ denote the row spaces of $M_1, M_2$ over $\mathbb{Q}$. Since $\mathrm{Row}(M) = \mathrm{Row}(M_1) + \mathrm{Row}(M_2)$, Grassmann's dimension formula gives
$$\mathrm{rank}_{\mathbb{Q}}(M_1) + \mathrm{rank}_{\mathbb{Q}}(M_2) - \mathrm{rank}_{\mathbb{Q}}(M) = \dim_{\mathbb{Q}}\big(\mathrm{Row}(M_1) \cap \mathrm{Row}(M_2)\big) =: d.$$

Write $K := K(R, C)$, $K_1 := K(R_1, C)$, $K_2 := K(R_2, C)$, and set $k := |K|$, $k_1 := |K_1|$, $k_2 := |K_2|$. Because $R = R_1 \sqcup R_2$, the sets $K_1$ and $K_2$ are disjoint subsets of $K$. Let $K_S := K \setminus (K_1 \cup K_2)$ be the set of indices whose row-triple $\{a_i, b_i, c_i\}$ is split across $R_1$ and $R_2$, and let $s := |K_S| = k - k_1 - k_2$.

If $k \le 1$, then $\max(0, k - 1) = 0$, while $d \ge 0$, $\max(0, k_1 - 1) \ge 0$, and $\max(0, k_2 - 1) \ge 0$, so $\Psi(R_1, C) + \Psi(R_2, C) - \Psi(R, C) \ge 0$ holds immediately.

Assume now that $k \ge 2$. We must prove
$$d \ge (k - 1) - \max(0, k_1 - 1) - \max(0, k_2 - 1). \tag{$\star$}$$

For each $x \in R$, let $r(x) \in \mathbb{Q}^{|C|}$ denote the row of $M$ indexed by $x$, and let $\mathbf{1}_C \in \mathbb{Q}^{|C|}$ be the all-ones vector. Define signs $\epsilon(a_i) := +1$, $\epsilon(b_i) := -1$, $\epsilon(c_i) := +1$. By the row-triple identity of Section 2, for every $i \in K$:
$$r(a_i) - r(b_i) + r(c_i) = \mathbf{1}_C.$$
For each split index $i \in K_S$, the two sets $S_i^{(1)} := \{a_i, b_i, c_i\} \cap R_1$ and $S_i^{(2)} := \{a_i, b_i, c_i\} \cap R_2$ form a partition of $\{a_i, b_i, c_i\}$ into two nonempty proper subsets. Define
$$w_i^{(1)} := \sum_{x \in S_i^{(1)}} \epsilon(x)\, r(x) \in \mathrm{Row}(M_1), \qquad w_i^{(2)} := \sum_{x \in S_i^{(2)}} \epsilon(x)\, r(x) \in \mathrm{Row}(M_2),$$
so that $w_i^{(1)} + w_i^{(2)} = \mathbf{1}_C$ for every $i \in K_S$.

To establish linear independence of vectors in $\mathrm{Row}(M_1) \cap \mathrm{Row}(M_2)$, consider the $3k$-element column subset
$$C_K := \bigcup_{j \in K} \{d_j, e_j, f_j\} \subseteq C,$$
and let $\pi_K : \mathbb{Q}^{|C|} \to \mathbb{Q}^{C_K}$ be the coordinate restriction map. Write $D_K := \{d_j : j \in K\}$, $E_K := \{e_j : j \in K\}$, $F_K := \{f_j : j \in K\}$, with indicator vectors $\mathbf{1}_{D_K}, \mathbf{1}_{E_K}, \mathbf{1}_{F_K} \in \mathbb{Q}^{C_K}$ and standard basis vectors $e_y \in \mathbb{Q}^{C_K}$ ($y \in C_K$). Directly from the definition of $\overline{W_m}$, for every $i \in K$:
$$\begin{aligned}
\pi_K\big(r(a_i)\big) &= \mathbf{1}_{F_K} + (e_{d_i} + e_{e_i}), \\
\pi_K\big(-r(b_i)\big) &= -\mathbf{1}_{F_K} + (-e_{d_i} + e_{f_i}), \\
\pi_K\big(r(c_i)\big) &= \mathbf{1}_{D_K} + \mathbf{1}_{E_K} + \mathbf{1}_{F_K} + (-e_{e_i} - e_{f_i}).
\end{aligned}$$
Consequently, for every $i \in K$ and every nonempty proper subset $S \subsetneq \{a_i, b_i, c_i\}$, writing $w(S) := \sum_{x \in S} \epsilon(x) r(x)$, we have the decomposition
$$\pi_K\big(w(S)\big) = c_D(S)\,\mathbf{1}_{D_K} + c_E(S)\,\mathbf{1}_{E_K} + c_F(S)\,\mathbf{1}_{F_K} + \delta_i(S),$$
where $\delta_i(S) \in \mathbb{Q}^{C_K}$ is supported strictly on $\{d_i, e_i, f_i\}$ and is given (in coordinates $(d_i, e_i, f_i)$) by the following complete table:

| $S \subsetneq \{a_i, b_i, c_i\}$ | $(c_D(S), c_E(S), c_F(S))$ | $\delta_i(S)$ on $(d_i, e_i, f_i)$ |
|---|---|---|
| $\{a_i\}$ | $(0, 0, 1)$ | $(+1, +1, 0)$ |
| $\{b_i, c_i\}$ | $(1, 1, 0)$ | $(-1, -1, 0)$ |
| $\{b_i\}$ | $(0, 0, -1)$ | $(-1, 0, +1)$ |
| $\{a_i, c_i\}$ | $(1, 1, 2)$ | $(+1, 0, -1)$ |
| $\{c_i\}$ | $(1, 1, 1)$ | $(0, -1, -1)$ |
| $\{a_i, b_i\}$ | $(0, 0, 0)$ | $(0, +1, +1)$ |

Note in particular that $\delta_i(S) \neq (0, 0, 0)$ for all six proper nonempty subsets $S$. We now verify $(\star)$ in three exhaustive cases.

- **Case 1: $k_1 \ge 1$ and $k_2 \ge 1$.**
  Here the right-hand side of $(\star)$ is $(k - 1) - (k_1 - 1) - (k_2 - 1) = s + 1$. Pick $i_1 \in K_1$ and $i_2 \in K_2$. Then $\mathbf{1}_C = r(a_{i_1}) - r(b_{i_1}) + r(c_{i_1}) \in \mathrm{Row}(M_1)$ and $\mathbf{1}_C = r(a_{i_2}) - r(b_{i_2}) + r(c_{i_2}) \in \mathrm{Row}(M_2)$, so $\mathbf{1}_C \in \mathrm{Row}(M_1) \cap \mathrm{Row}(M_2)$. For every $i \in K_S$, we have $w_i^{(1)} \in \mathrm{Row}(M_1)$ and $w_i^{(1)} = \mathbf{1}_C - w_i^{(2)} \in \mathrm{Row}(M_2)$. Thus the $s + 1$ vectors $\{\mathbf{1}_C\} \cup \{w_i^{(1)} : i \in K_S\}$ lie in $\mathrm{Row}(M_1) \cap \mathrm{Row}(M_2)$.

  Suppose $\nu \mathbf{1}_C + \sum_{i \in K_S} \mu_i w_i^{(1)} = 0$ for scalars $\nu, \mu_i \in \mathbb{Q}$. Applying $\pi_K$ yields
  $$\alpha \mathbf{1}_{D_K} + \beta \mathbf{1}_{E_K} + \gamma \mathbf{1}_{F_K} + \sum_{i \in K_S} \mu_i \delta_i(S_i^{(1)}) = 0,$$
  where $(\alpha, \beta, \gamma) := (\nu, \nu, \nu) + \sum_{i \in K_S} \mu_i \big(c_D(S_i^{(1)}), c_E(S_i^{(1)}), c_F(S_i^{(1)})\big)$. Since $i_1 \in K_1$ implies $i_1 \notin K_S$, evaluating this vector at the three coordinates $(d_{i_1}, e_{i_1}, f_{i_1})$ gives $(\alpha, \beta, \gamma) = (0, 0, 0)$. Next, for each $i \in K_S$, evaluating at $(d_i, e_i, f_i)$ gives $\mu_i \delta_i(S_i^{(1)}) = (0, 0, 0)$, so $\mu_i = 0$ because $\delta_i(S_i^{(1)}) \neq (0, 0, 0)$. Finally $(\nu, \nu, \nu) = (\alpha, \beta, \gamma) = (0, 0, 0)$ gives $\nu = 0$. Therefore $d \ge s + 1$.

- **Case 2: Exactly one of $k_1, k_2$ is positive.**
  By swapping $R_1$ and $R_2$ if necessary, assume $k_1 \ge 1$ and $k_2 = 0$. The right-hand side of $(\star)$ is $(k - 1) - (k_1 - 1) = s$. If $s = 0$, $d \ge 0$ is trivial, so assume $s \ge 1$. Pick $i_1 \in K_1$; then $\mathbf{1}_C = r(a_{i_1}) - r(b_{i_1}) + r(c_{i_1}) \in \mathrm{Row}(M_1)$. For every $i \in K_S$, we have $w_i^{(2)} \in \mathrm{Row}(M_2)$ and $w_i^{(2)} = \mathbf{1}_C - w_i^{(1)} \in \mathrm{Row}(M_1)$, so the $s$ vectors $\{w_i^{(2)} : i \in K_S\}$ lie in $\mathrm{Row}(M_1) \cap \mathrm{Row}(M_2)$.

  Suppose $\sum_{i \in K_S} \mu_i w_i^{(2)} = 0$. Applying $\pi_K$ gives
  $$\alpha \mathbf{1}_{D_K} + \beta \mathbf{1}_{E_K} + \gamma \mathbf{1}_{F_K} + \sum_{i \in K_S} \mu_i \delta_i(S_i^{(2)}) = 0,$$
  where $(\alpha, \beta, \gamma) := \sum_{i \in K_S} \mu_i \big(c_D(S_i^{(2)}), c_E(S_i^{(2)}), c_F(S_i^{(2)})\big)$. Evaluating at $(d_{i_1}, e_{i_1}, f_{i_1})$ ($i_1 \notin K_S$) gives $(\alpha, \beta, \gamma) = (0, 0, 0)$, and then evaluating at $(d_i, e_i, f_i)$ for each $i \in K_S$ gives $\mu_i \delta_i(S_i^{(2)}) = (0, 0, 0)$, hence $\mu_i = 0$. Therefore $d \ge s$.

- **Case 3: $k_1 = 0$ and $k_2 = 0$.**
  Here $s = k \ge 2$, and the right-hand side of $(\star)$ is $k - 1 = s - 1$. Fix an index $i_0 \in K_S$, and for each $i \in K_S \setminus \{i_0\}$ define
  $$z_i := w_i^{(1)} - w_{i_0}^{(1)}.$$
  Clearly $z_i \in \mathrm{Row}(M_1)$, and since $w_i^{(1)} + w_i^{(2)} = \mathbf{1}_C = w_{i_0}^{(1)} + w_{i_0}^{(2)}$, we also have $z_i = w_{i_0}^{(2)} - w_i^{(2)} \in \mathrm{Row}(M_2)$. Thus the $s - 1$ vectors $\{z_i : i \in K_S \setminus \{i_0\}\}$ lie in $\mathrm{Row}(M_1) \cap \mathrm{Row}(M_2)$.

  Suppose $\sum_{i \in K_S \setminus \{i_0\}} \mu_i z_i = 0$ for scalars $\mu_i \in \mathbb{Q}$. Setting $\mu_{i_0} := -\sum_{i \in K_S \setminus \{i_0\}} \mu_i$, we obtain
  $$\sum_{j \in K_S} \mu_j = 0 \qquad \text{and} \qquad \sum_{j \in K_S} \mu_j w_j^{(1)} = 0.$$
  Applying $\pi_K$ gives
  $$\alpha \mathbf{1}_{D_K} + \beta \mathbf{1}_{E_K} + \gamma \mathbf{1}_{F_K} + \sum_{j \in K_S} \mu_j \delta_j(S_j^{(1)}) = 0,$$
  where $(\alpha, \beta, \gamma) := \sum_{j \in K_S} \mu_j \big(c_D(S_j^{(1)}), c_E(S_j^{(1)}), c_F(S_j^{(1)})\big)$. Evaluating at $(d_j, e_j, f_j)$ for every $j \in K_S$ gives
  $$\mu_j \delta_j(S_j^{(1)}) = -(\alpha, \beta, \gamma) \qquad \forall j \in K_S. \tag{$\dagger$}$$
  If $(\alpha, \beta, \gamma) = (0, 0, 0)$, then since $\delta_j(S_j^{(1)}) \neq (0, 0, 0)$ for all $j \in K_S$, equation $(\dagger)$ immediately yields $\mu_j = 0$ for all $j \in K_S$.

  Suppose for contradiction that $(\alpha, \beta, \gamma) \neq (0, 0, 0)$. By $(\dagger)$, every $j \in K_S$ satisfies $\mu_j \neq 0$ and $\delta_j(S_j^{(1)}) \in \mathbb{Q} \cdot (\alpha, \beta, \gamma)$. Because the three 1-dimensional subspaces spanned by $(1, 1, 0)$, $(-1, 0, 1)$, and $(0, -1, -1)$ in $\mathbb{Q}^3$ are pairwise distinct, all $j \in K_S$ must fall into the same complementary row-pair of the table above:
  - **Subcase 3a ($S_j^{(1)} \in \{\{a_j\}, \{b_j, c_j\}\}$ for all $j \in K_S$):** By $(\dagger)$, $\gamma = 0$, $\alpha = \beta \neq 0$, $\mu_j = -\alpha$ whenever $S_j^{(1)} = \{a_j\}$ (where $c_F = 1$), and $\mu_j = +\alpha$ whenever $S_j^{(1)} = \{b_j, c_j\}$ (where $c_F = 0$). Writing $n_a := |\{j \in K_S : S_j^{(1)} = \{a_j\}\}|$, we get
    $$0 = \gamma = \sum_{j \in K_S} \mu_j c_F(S_j^{(1)}) = -\alpha\, n_a.$$
    Since $\alpha \neq 0$, $n_a = 0$, so every $j \in K_S$ has $\mu_j = +\alpha$. Then $0 = \sum_{j \in K_S} \mu_j = s\alpha$, contradicting $s \ge 2$ and $\alpha \neq 0$.
  - **Subcase 3b ($S_j^{(1)} \in \{\{b_j\}, \{a_j, c_j\}\}$ for all $j \in K_S$):** By $(\dagger)$, $\beta = 0$, $\gamma = -\alpha \neq 0$, $\mu_j = +\alpha$ whenever $S_j^{(1)} = \{b_j\}$ (where $c_E = 0$), and $\mu_j = -\alpha$ whenever $S_j^{(1)} = \{a_j, c_j\}$ (where $c_E = 1$). Writing $n_{ac} := |\{j \in K_S : S_j^{(1)} = \{a_j, c_j\}\}|$, we get
    $$0 = \beta = \sum_{j \in K_S} \mu_j c_E(S_j^{(1)}) = -\alpha\, n_{ac}.$$
    Since $\alpha \neq 0$, $n_{ac} = 0$, so every $j \in K_S$ has $\mu_j = +\alpha$, giving $0 = \sum_{j \in K_S} \mu_j = s\alpha$, a contradiction.
  - **Subcase 3c ($S_j^{(1)} \in \{\{c_j\}, \{a_j, b_j\}\}$ for all $j \in K_S$):** By $(\dagger)$, $\alpha = 0$, $\beta = \gamma \neq 0$, $\mu_j = +\beta$ whenever $S_j^{(1)} = \{c_j\}$ (where $c_D = 1$), and $\mu_j = -\beta$ whenever $S_j^{(1)} = \{a_j, b_j\}$ (where $c_D = 0$). Writing $n_c := |\{j \in K_S : S_j^{(1)} = \{c_j\}\}|$, we get
    $$0 = \alpha = \sum_{j \in K_S} \mu_j c_D(S_j^{(1)}) = +\beta\, n_c.$$
    Since $\beta \neq 0$, $n_c = 0$, so every $j \in K_S$ has $\mu_j = -\beta$, giving $0 = \sum_{j \in K_S} \mu_j = -s\beta$, a contradiction.

  All three subcases are impossible, so $(\alpha, \beta, \gamma) = (0, 0, 0)$ and hence $\mu_i = 0$ for all $i \in K_S \setminus \{i_0\}$. Thus $d \ge s - 1$, completing the proof of $(\star)$ and Lemma 7. $\square$

### Proof of Theorem 1 for $W_m$

Let $T$ be any deterministic protocol tree computing $W_m$ ($m \ge 2$). Associate to each node $v$ of $T$ the rectangle $R_v \times C_v \subseteq X_m \times Y_m$ of input pairs reaching $v$. At the root $r$, $R_r \times C_r = X_m \times Y_m$. At every internal node $v$ with children $v_0, v_1$, either $R_v = R_{v_0} \sqcup R_{v_1}$ with $C_{v_0} = C_{v_1} = C_v$ (Alice node), or $C_v = C_{v_0} \sqcup C_{v_1}$ with $R_{v_0} = R_{v_1} = R_v$ (Bob node). By Lemma 7, $\Psi(R_v, C_v) \le \Psi(R_{v_0}, C_{v_0}) + \Psi(R_{v_1}, C_{v_1})$ at every internal node $v$.

By induction on the height of $T$ from the leaves to the root,
$$\Psi(X_m, Y_m) \le \sum_{\ell \in \mathrm{Leaves}(T)} \Psi(R_\ell, C_\ell).$$
For every leaf $\ell$ of $T$, its label $b_\ell \in \{0,1\}$ agrees with $W_m$ on $R_\ell \times C_\ell$, so Lemma 6(2)–(3) yields $\Psi(R_\ell, C_\ell) \le 1$ if $b_\ell = 0$ and $\Psi(R_\ell, C_\ell) = 0$ if $b_\ell = 1$. Therefore the number of $0$-leaves of $T$ is at least
$$\Psi(X_m, Y_m) = \mathrm{rank}_{\mathbb{Q}}(\overline{W_m}) + \max(0, m - 1) \ge (2m + 1) + (m - 1) = 3m,$$
using Lemma 5 and $m \ge 2$. Taking the minimum over all protocol trees $T$ gives $C^P_0(W_m) \ge 3m$.

Combining this with Proposition 3 and Lemma 4 yields
$$C^P_0(W_m) = 3m, \qquad C^P_1(W_m) = 2m, \qquad \frac{C^P_0(W_m)}{C^P_1(W_m)} = \frac{3}{2}.$$
Finally, since every leaf of any protocol tree is either a $0$-leaf or a $1$-leaf, $C^P(W_m) \ge C^P_0(W_m) + C^P_1(W_m) = 5m$ (`szakdolgozat.tex`, line 209), while Proposition 3 gives $C^P(W_m) \le 5m$; thus $C^P(W_m) = 5m$. $\square$

---

## 6. Domain Convention $X = Y = \{0,1\}^n$ and Boolean Complement

To satisfy Pálvölgyi's domain convention $X = Y = \{0,1\}^n$ (`szakdolgozat.tex`, line 157), let $n \ge 3$ and set $m := \lfloor 2^n / 3 \rfloor \ge 2$, so $3m \le 2^n$. Fix any surjection $\pi_X : \{0,1\}^n \to X_m$ and $\pi_Y : \{0,1\}^n \to Y_m$ (for example, identifying $\{0,1\}^n$ with $\{0, 1, \dots, 2^n - 1\}$ and mapping $t \mapsto \min(t, 3m - 1)$ under a fixed indexing of $X_m$ and $Y_m$), and define
$$f_n : \{0,1\}^n \times \{0,1\}^n \to \{0,1\}, \qquad f_n(x, y) := W_m(\pi_X(x), \pi_Y(y)).$$

- **Upper bounds:** Given any protocol tree $T$ computing $W_m$, replacing each Alice node function $g : X_m \to \{0,1\}$ by $g \circ \pi_X$ and each Bob node function $h : Y_m \to \{0,1\}$ by $h \circ \pi_Y$ produces a protocol tree computing $f_n$ with the exact same leaf multiset. Hence $C^P_0(f_n) \le 3m$, $C^P_1(f_n) \le 2m$, and $C^P(f_n) \le 5m$.
- **Lower bounds:** Choose right inverses $\sigma_X : X_m \to \{0,1\}^n$ and $\sigma_Y : Y_m \to \{0,1\}^n$ with $\pi_X \circ \sigma_X = \mathrm{id}_{X_m}$ and $\pi_Y \circ \sigma_Y = \mathrm{id}_{Y_m}$. Then $f_n(\sigma_X(x), \sigma_Y(y)) = W_m(x, y)$ for all $(x, y) \in X_m \times Y_m$. Given any protocol tree $T$ computing $f_n$, composing each Alice node function with $\sigma_X$ and each Bob node function with $\sigma_Y$ yields a valid protocol tree computing $W_m$ with the exact same leaves and labels. Hence $C^P_0(f_n) \ge C^P_0(W_m) = 3m$, $C^P_1(f_n) \ge C^P_1(W_m) = 2m$, and $C^P(f_n) \ge C^P(W_m) = 5m$.

Thus $C^P_0(f_n) = 3m$, $C^P_1(f_n) = 2m$, and $C^P(f_n) = 5m$ for every $n \ge 3$.

Finally, negating all leaf labels of a protocol tree establishes a bijection between protocol trees computing $f$ and protocol trees computing $\bar{f} := 1 - f$ that swaps $0$-leaves and $1$-leaves. Hence $C^P_1(\overline{W_m}) = C^P_0(W_m) = 3m$, $C^P_0(\overline{W_m}) = C^P_1(W_m) = 2m$, and $C^P(\overline{W_m}) = 5m$ (and likewise for $\overline{f_n}$), proving Theorem 1 and Corollary 2 in full. $\square$

---

## 7. Structural Remark: Separation from Non-Protocol Partitions ($C^D_0(W_m) = 2m + 1$)

Although $C^P_0(W_m) = 3m$, the non-protocol $0$-partition number $C^D_0(W_m)$ (`szakdolgozat.tex`, line 198) is strictly smaller for all $m \ge 2$:
$$C^D_0(W_m) = \mathrm{rank}_{\mathbb{Q}}(\overline{W_m}) = 2m + 1.$$
Indeed, the lower bound $C^D_0(W_m) \ge \mathrm{rank}_{\mathbb{Q}}(\overline{W_m}) \ge 2m + 1$ follows from Lemma 5, and the upper bound is witnessed by the following explicit partition of all $0$-entries of $W_m$ into $2m + 1$ pairwise-disjoint monochromatic $0$-rectangles:
$$\begin{aligned}
E &:= A \times F && (1 \text{ rectangle}), \\
P_j &:= \big(\{a_j\} \cup (C \setminus \{c_j\})\big) \times \{d_j, e_j\} && (j = 1, \dots, m), \\
Q_i &:= \{b_i, c_i\} \times \big(\{d_i\} \cup (F \setminus \{f_i\})\big) && (i = 1, \dots, m).
\end{aligned}$$
Direct block-by-block inspection confirms that $E, P_1, \dots, P_m, Q_1, \dots, Q_m$ are pairwise disjoint and cover precisely the $0$-entries of $W_m$ (for instance, in $C \times D$, the diagonal entry $(c_i, d_i)$ is covered uniquely by $Q_i$, while every off-diagonal entry $(c_i, d_j)$ with $i \neq j$ is covered uniquely by $P_j$). Together with $C^D_1(W_m) = \mathrm{rank}_{\mathbb{Q}}(W_m) = 2m$, we obtain $C^D(W_m) = 4m + 1$ versus $C^P(W_m) = 5m$. This demonstrates why no rank-based or non-protocol partition bound can establish $C^P_0(W_m) = 3m$ and why the protocol-tree subadditivity of $\Psi$ in Lemma 7 is essential.
