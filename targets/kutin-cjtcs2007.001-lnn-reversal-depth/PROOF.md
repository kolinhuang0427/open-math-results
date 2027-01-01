# Optimal LNN CNOT Size and Depth for Reversal

- **Target:** [TARGET.md](TARGET.md) — S. A. Kutin, D. P. Moulton, and L. M. Smithline, *Computation at a Distance*, *Chicago Journal of Theoretical Computer Science* **2007**, Art. 1, pp. 1–17, §8 p. 16 (`doi:10.4086/cjtcs.2007.001`, `arXiv:quant-ph/0701194`, `distance-d.tex` L1233–1234).
- **Answer:** For every integer $n \ge 3$, the optimal linear nearest-neighbor (LNN) CNOT depth of the $n$-wire reversal matrix $P_n \in \mathrm{GL}_n(\mathbb{F}_2)$ (no ancillas) is **$2n + 2$**. More strongly, for every integer $n \ge 1$, the optimal LNN CNOT size of $P_n$ is **$n^2 - 1$**.
- **Scope and disclaimer:** Complete, self-contained elementary proof. **Not** externally peer-reviewed, **not** published, and **not** formalized in Lean 4.

---

## 1. Model, Conventions, and Main Theorem

Consider $n \ge 1$ wires arranged in a line, indexed $0, \dots, n - 1$ (corresponding to KMS's 1-indexed wires $\langle 1 \rangle, \dots, \langle n \rangle$). An LNN CNOT circuit consists of time-slices, where each time-slice is a set of vertex-disjoint adjacent CNOT gates applied in parallel; the *depth* is the number of time-slices and the *size* is the total number of gates. No ancilla wires, single-qubit gates, or non-CNOT SWAP primitives are allowed.

### 1.1 Row-Vector Matrix Convention

In Kutin–Moulton–Smithline (KMS; `arXiv:quant-ph/0701194`, `distance-d.tex` L85–91), gates act on *column* vectors (so circuits act on the right, and an upward gate $\langle k \rangle \oplus= \langle k+1 \rangle$ adds column $k+1$ into column $k$). Here we use the exact transposed **row-vector** convention, writing each wire's current $\mathbb{F}_2$-linear combination of inputs as a row of $M \in \mathrm{GL}_n(\mathbb{F}_2)$:
- For each cut $i \in \{0, \dots, n - 2\}$ (between wires $i$ and $i+1$), the upward gate $\langle i \rangle \oplus= \langle i+1 \rangle$ left-multiplies $M$ by $U_i := I_n + E_{i,i+1}$ (replacing row $i$ with row $i$ plus row $i+1$), and the downward gate $\langle i+1 \rangle \oplus= \langle i \rangle$ left-multiplies $M$ by $D_i := I_n + E_{i+1,i}$ (replacing row $i+1$ with row $i+1$ plus row $i$).
- A gate sequence $g_1, \dots, g_L$ applied in order maps $I_n$ to $g_L \cdots g_1$.
- The reversal matrix $P_n$ has $(P_n)_{r,c} = 1$ iff $r + c = n - 1$.

Because matrix transposition satisfies $U_i^T = D_i$, $I_n^T = I_n$, $P_n^T = P_n$, and $(g_L \cdots g_1)^T = g_1^T \cdots g_L^T$, reversing the roles of $U_i$ and $D_i$ gives an exact bijection with KMS's column-vector model preserving depth, size, and the bipartite support graph $G(M)$ defined below.

### 1.2 Main Theorem

**Theorem.**
1. *For every integer $n \ge 1$, every LNN CNOT circuit $R$ (of arbitrary depth, no ancillas) implementing $P_n$ satisfies $\mathrm{size}(R) \ge n^2 - 1$. Equality holds for all $n \ge 1$ (trivial at $n = 1$; KMS Figure 8 achieves size $n^2 - 1$ for all $n \ge 2$).*
2. *For every integer $n \ge 3$, the optimal LNN CNOT depth of $P_n$ is exactly $2n + 2$.*

*Remark (excess gate counts).* Writing $\#U(R) = \binom{n}{2} + a$ and $\#D(R) = \binom{n}{2} + b$, the proof of Part 1 establishes $a + b \ge n - 1$ for every $n \ge 1$. Note that the cut-pairing inequalities of §5 rule out depth $2n + 1$ whenever $a + b$ meets or exceeds the per-case threshold: $r + 1$ for odd $n = 2r + 1$ ($r \ge 1$), $r$ for even $n = 2r$ with even $r = 2m$ ($m \ge 1$), and $r + 2$ for even $n = 2r$ with odd $r = 2m + 1$ ($m \ge 1$). Since $n - 1$ equals $2r \ge r + 1$ in the first case, $2r - 1 \ge r$ in the second, and $2r - 1 \ge r + 2$ in the third, Part 1 meets or exceeds the exact threshold in every case $n \ge 3$ (with equality at $n = 3$ and $n = 6$).

---

## 2. Bruhat Length and Bipartite Connected Components

Let $B_U$ (resp. $B_L$) be the subgroup of invertible upper-triangular (resp. lower-triangular) matrices in $\mathrm{GL}_n(\mathbb{F}_2)$. For each permutation $w \in S_n$ of $\{0, \dots, n - 1\}$, let $W_w$ be the permutation matrix with $(W_w)_{r,c} = \delta_{c, w(r)}$, and let $\ell(w) := \#\{(r_1, r_2) : 0 \le r_1 < r_2 < n,\; w(r_1) > w(r_2)\}$ denote its inversion count.

### 2.1 Bruhat Decomposition and Elementary Bounds

**Proposition 1.** *Every $X \in \mathrm{GL}_n(\mathbb{F}_2)$ belongs to a unique double coset $B_U W_w B_U$ ($w \in S_n$), where $w =: w_U(X)$ is computed by bottom-to-top leftmost-pivot Gaussian elimination over $\mathbb{F}_2$: for $r = n - 1, n - 2, \dots, 0$ in order, let $w_U(X)(r) := \min \mathrm{supp}(\text{current row } r)$, and add current row $r$ to every higher row $r' < r$ whose entry in column $w_U(X)(r)$ is $1$.*

*Proof.* Because $X$ is invertible and each step is an invertible row operation, the current row $r$ is always nonzero, so its leftmost $1$ index $p_r$ is well defined. Adding row $r$ only to rows $r' < r$ is left-multiplication by an element of $B_U$. Once all $n$ steps complete, the resulting matrix $Y = E X$ ($E \in B_U$) has $Y_{r, p_r} = 1$, $Y_{r, c} = 0$ for $c < p_r$, and $Y_{r', p_r} = 0$ for all $r' < r$ (cleared at step $r$, and subsequent steps $r'' < r$ add only rows whose entry in column $p_r$ is already $0$). Hence the indices $p_0, \dots, p_{n-1}$ are pairwise distinct and define a permutation $w \in S_n$. Setting $U' := W_w^{-1} Y$, row $w(r)$ of $U'$ equals row $r$ of $Y$, which has a $1$ in column $w(r)$ and $0$s to its left; hence $U' \in B_U$ and $X = E^{-1} W_w U' \in B_U W_w B_U$.

For uniqueness, observe that for every $0 \le r, c < n$, left-multiplication by $B_U$ performs row operations from lower rows into higher rows (preserving the row span of rows $\{r, \dots, n - 1\}$), and right-multiplication by $B_U$ performs column operations from left columns into right columns (preserving the column span of columns $\{0, \dots, c\}$). Hence the bottom-left submatrix rank $\mathrm{rank}(X_{[r..n-1],[0..c]})$ is invariant on each double coset $B_U W_w B_U$, and equals $\#\{r' \ge r : w(r') \le c\}$. These counts uniquely determine $w$. $\square$

Define the upper and lower Bruhat lengths by
$$\ell_U(X) := \ell(w_U(X)), \qquad \ell_L(X) := \ell_U(P_n X P_n).$$
Notice that $\ell_U(I_n) = \ell_L(I_n) = 0$ (since $w_U(I_n) = \mathrm{id}$) and $\ell_U(P_n) = \ell_L(P_n) = \binom{n}{2}$ (since $w_U(P_n)(r) = n - 1 - r$ and $P_n^3 = P_n$).

**Proposition 2.** *For every $n \ge 2$, every $M \in \mathrm{GL}_n(\mathbb{F}_2)$, and every $i \in \{0, \dots, n - 2\}$:*
1. *$\ell_U(U_i M) = \ell_U(M)$ and $\ell_U(D_i M) - \ell_U(M) \in \{-1, 0, +1\}$.*
2. *$\ell_L(D_i M) = \ell_L(M)$ and $\ell_L(U_i M) - \ell_L(M) \in \{-1, 0, +1\}$.*

*Proof.* Let $s_i \in S_n$ be the adjacent transposition swapping $i$ and $i + 1$, and write $S_i := W_{s_i}$. For (1), $U_i \in B_U$ immediately yields $U_i M \in B_U W_{w_U(M)} B_U$, so $\ell_U(U_i M) = \ell_U(M)$. For $D_i$, direct calculation over $\mathbb{F}_2$ shows $D_i = U_i S_i U_i$ and $S_i U_i = U_i D_i$. Write $M \in B_U W_w B_U$, so $D_i M \in U_i S_i B_U W_w B_U$. Every $b \in B_U$ factors as $b = b' U_i^{\alpha}$ with $\alpha := b_{i,i+1} \in \{0, 1\}$ and $b' \in B_U$ satisfying $b'_{i,i+1} = 0$ (since right-multiplying by $U_i$ adds column $i$ into column $i+1$, toggling $(i, i+1)$ while preserving upper triangularity). Conjugating $b'$ by $S_i$ swaps rows $i, i+1$ and columns $i, i+1$; since $b'_{i,i+1} = b'_{i+1,i} = 0$, we have $S_i b' S_i \in B_U$. Moreover, $W_w^{-1} U_i W_w = I_n + E_{w(i), w(i+1)}$ and $W_w^{-1} D_i W_w = I_n + E_{w(i+1), w(i)}$.
- If $\alpha = 0$, then $S_i b W_w = (S_i b' S_i)(S_i W_w) \in B_U W_{w \circ s_i}$.
- If $\alpha = 1$ and $w(i) < w(i + 1)$, then $W_w^{-1} U_i W_w \in B_U$, so $S_i b W_w = (S_i b' S_i)(S_i W_w)(W_w^{-1} U_i W_w) \in B_U W_{w \circ s_i} B_U$.
- If $\alpha = 1$ and $w(i) > w(i + 1)$, then $W_w^{-1} D_i W_w \in B_U$, so $S_i b W_w = (S_i b' S_i)(U_i D_i W_w) = (S_i b' S_i) U_i W_w (W_w^{-1} D_i W_w) \in B_U W_w B_U$.

In every case $D_i M \in B_U W_{w \circ s_i} B_U \cup B_U W_w B_U$. Because $w \circ s_i$ swaps the adjacent entries $w(i)$ and $w(i+1)$, we have $\ell(w \circ s_i) = \ell(w) \pm 1$, proving (1).

For (2), observe that $(P_n U_i P_n)_{a,b} = (U_i)_{n-1-a, n-1-b} = \delta_{a,b} + \delta_{a, n-1-i}\delta_{b, n-2-i} = (D_{n-2-i})_{a,b}$, and symmetrically $P_n D_i P_n = U_{n-2-i}$. Applying (1) to $P_n M P_n$ with $n - 2 - i$ yields (2). $\square$

*(As an immediate consequence of Proposition 2, any LNN CNOT circuit $R$ for $P_n$ already satisfies $\#U(R) \ge \ell_L(P_n) = \binom{n}{2}$ and $\#D(R) \ge \ell_U(P_n) = \binom{n}{2}$, hence $\mathrm{size}(R) \ge n^2 - n$.)*

### 2.2 Bipartite Support Graph

For any $M \in \mathrm{GL}_n(\mathbb{F}_2)$, let $G(M)$ be the bipartite graph on disjoint vertex sets $R_{\mathrm{idx}} = \{0, \dots, n - 1\}$ (rows) and $C_{\mathrm{idx}} = \{0, \dots, n - 1\}$ (columns) with an edge $(r, c)$ iff $M_{r,c} = 1$. Let $c(M)$ be the number of connected components of $G(M)$. Since $M$ is invertible, no row or column is identically zero, so every connected component contains at least one row vertex and at least one column vertex, and $1 \le c(M) \le n$. Clearly $c(I_n) = c(P_n) = n$, and $G(P_n M P_n) \cong G(M)$, so $c(P_n M P_n) = c(M)$.

---

## 3. Key Lemma (Component-Split Penalty on Bruhat Length)

**Lemma 1.** *For every $n \ge 2$, every $M \in \mathrm{GL}_n(\mathbb{F}_2)$, and every $i \in \{0, \dots, n - 2\}$:*
1. *$c(D_i M) - c(M) \in \{-1, 0, +1\}$, and $c(D_i M) = c(M) + 1$ if and only if rows $i$ and $i + 1$ lie in distinct connected components of $G(D_i M)$.*
2. *If $c(D_i M) = c(M) + 1$, then $\ell_U(D_i M) \in \{\ell_U(M) - 1, \ell_U(M)\}$. Consequently, $\Delta c + \Delta \ell_U \le 1$ under $D_i$.*
3. *Symmetrically, $c(U_i M) - c(M) \in \{-1, 0, +1\}$, and if $c(U_i M) = c(M) + 1$, then $\ell_L(U_i M) \in \{\ell_L(M) - 1, \ell_L(M)\}$. Consequently, $\Delta c + \Delta \ell_L \le 1$ under $U_i$.*

*Proof.* Set $M' := D_i M$. Since $D_i^2 = I_n$ over $\mathbb{F}_2$, we also have $M = D_i M'$. Write $r_0, \dots, r_{n-1}$ for the rows of $M$ and $r'_0, \dots, r'_{n-1}$ for the rows of $M'$; then $r'_t = r_t$ for all $t \ne i + 1$, and $r'_{i+1} = r_i + r_{i+1}$ (equivalently $r_{i+1} = r_i + r'_{i+1}$).

**Proof of (1).**
Let $K'$ be any connected component of $G(M')$ containing neither row $i$ nor row $i + 1$. For every column $c \in K'$, we have $M'_{i,c} = 0$ and $M'_{i+1,c} = 0$; since $M_{i,c} = M'_{i,c} = 0$, it follows that $M_{i+1,c} = M'_{i+1,c} + M_{i,c} = 0$. All rows $t \ne i + 1$ are identical in $M$ and $M'$, so $K'$ has identical adjacency in $G(M)$ and $G(M')$, and is therefore a connected component of $G(M)$. By the exact same argument with $M$ and $M'$ swapped (as $M = D_i M'$), every connected component of $G(M)$ avoiding rows $\{i, i + 1\}$ is already a connected component of $G(M')$. Thus $G(M)$ and $G(M')$ share the exact same $k$ connected components avoiding $\{i, i + 1\}$; every remaining component contains row $i$ or row $i + 1$, so each graph has either $1$ or $2$ remaining components. Hence $c(M), c(M') \in \{k + 1, k + 2\}$, and $c(M') - c(M) \in \{-1, 0, +1\}$.

Furthermore:
- If rows $i$ and $i + 1$ lie in **distinct** components $B = (R_B, C_B)$ and $A = (R_A, C_A)$ of $G(M')$ (with $i \in R_B$, $i + 1 \in R_A$, and $C_A \cap C_B = \emptyset$), then $\mathrm{supp}(r_i) = \mathrm{supp}(r'_i) \subseteq C_B$ and $\mathrm{supp}(r'_{i+1}) \subseteq C_A$ are nonempty and disjoint. Thus $\mathrm{supp}(r_{i+1}) = \mathrm{supp}(r_i) \sqcup \mathrm{supp}(r'_{i+1})$, so $G(M)$ is obtained from $G(M')$ strictly by adding edges between row $i + 1 \in R_A$ and a nonempty subset of $C_B$. This merges $A$ and $B$ into one component and leaves all other components unchanged, yielding $c(M) = c(M') - 1$, i.e., $c(M') = c(M) + 1$.
- If rows $i$ and $i + 1$ lie in the **same** component $A = (R_A, C_A)$ of $G(M')$, then $\mathrm{supp}(r_i), \mathrm{supp}(r'_{i+1}) \subseteq C_A$, so $\mathrm{supp}(r_{i+1}) \subseteq C_A$. Every component of $G(M')$ other than $A$ is completely unchanged in $G(M)$, while the nonempty vertex set of $A$ splits into at least $1$ component in $G(M)$; hence $c(M) \ge c(M')$, i.e., $c(M') \le c(M)$.

This establishes (1).

**Proof of (2).**
Assume $c(M') = c(M) + 1$. By (1), in $G(M')$ row $i + 1$ belongs to a component $A = (R_A, C_A)$ and row $i$ belongs to a distinct component $B = (R_B, C_B)$, with $R_A \cap R_B = \emptyset$ and $C_A \cap C_B = \emptyset$. For every $t \in R_{\mathrm{idx}}$, let $K_t = (R(K_t), C(K_t))$ denote the component of $G(M')$ containing row $t$. Run bottom-to-top leftmost-pivot Gaussian elimination (Proposition 1) simultaneously on $M'$ and $M$, writing $w' := w_U(M')$ and $w := w_U(M)$.

- **Phase 1 ($r = n - 1, n - 2, \dots, i + 2$; empty if $i = n - 2$).** We maintain by descending induction on $r$ two invariants just before step $r$:
  1. Every row $t$ of the current matrix for $M'$ is supported inside $C(K_t)$ (since rows in distinct components never share a pivot column, row additions occur strictly within each component).
  2. Every row $t \ne i + 1$ of the current matrix for $M$ equals row $t$ of the current matrix for $M'$, while row $i + 1$ of the current matrix for $M$ equals $(\text{row } i + 1 \text{ of } M') + (\text{row } i \text{ of } M')$ (mod $2$).

  At $r = n - 1$ both invariants hold by definition of $G(M')$ and $M = D_i M'$. At step $r > i + 1$, row $r$ is identical in both matrices, so both choose the same pivot column $p := w'(r) = w(r) \in C(K_r)$ and perform the identical update on every row $t < r$ with $t \notin \{i, i + 1\}$. Invariant (1) is preserved because row $r$ only modifies rows $t \in R(K_r)$, which already allow support in $C(K_r) = C(K_t)$. For Invariant (2), consider the three possibilities for $K_r$:
  - If $K_r = A$, then $p \in C_A$, so row $i$ of $M'$ (supported in $C_B$) has $0$ in column $p$ and is untouched in both matrices, while row $i + 1$ has the same bit in column $p$ in both matrices (since $C_A \cap C_B = \emptyset$), preserving the sum mod $2$.
  - If $K_r = B$, then $p \in C_B$, so row $i + 1$ of $M'$ (supported in $C_A$) has $0$ in column $p$ and is untouched in $M'$, while row $i + 1$ of $M$ has the same bit in column $p$ as row $i$ of $M'$. Whenever that bit is $1$, $M$ adds row $r$ to *both* rows $i$ and $i + 1$ whereas $M'$ adds row $r$ to row $i$ only; the two additions to row $i$ and row $i + 1$ in $M$ cancel mod $2$, preserving the sum.
  - If $K_r \notin \{A, B\}$, then $p \notin C_A \cup C_B$, so neither row $i$ nor row $i + 1$ has a $1$ in column $p$ in either matrix.

  Let $Q_0, \dots, Q_{i+1}$ be the reduced rows of $M'$ just before step $i + 1$. By the invariants, $Q_{i+1}$ is supported in $C_A$, $Q_i$ is supported in $C_B$, both are nonzero (by invertibility), and the reduced rows of $M$ just before step $i + 1$ are $Q_0, \dots, Q_i$ together with $Q_{i+1} + Q_i$ in row $i + 1$.

- **Phase 2 (steps $r = i + 1$ and $r = i$).** Let $c_A := \min \mathrm{supp}(Q_{i+1}) \in C_A$ and $c_B := \min \mathrm{supp}(Q_i) \in C_B$. Since $C_A \cap C_B = \emptyset$, we have $c_A \ne c_B$, $Q_{i, c_A} = 0$, $Q_{i+1, c_B} = 0$, $Q_{i+1, c_A} = 1$, and $Q_{i, c_B} = 1$.
  - In $M'$, row $i + 1$ pivots at $w'(i + 1) = c_A$ (leaving row $i$ equal to $Q_i$ because $Q_{i, c_A} = 0$), and then row $i$ pivots at $w'(i) = c_B$. Every row $r < i$ becomes (mod $2$)
    $$Q'_r := Q_r + Q_{r, c_A} Q_{i+1} + Q_{r, c_B} Q_i.$$
  - In $M$, row $i + 1$ is $Q_{i+1} + Q_i$, whose support is $\mathrm{supp}(Q_{i+1}) \sqcup \mathrm{supp}(Q_i)$ and whose leftmost $1$ is at $\min(c_A, c_B)$.
    - **Case 2a ($c_A < c_B$):** Row $i + 1$ pivots at $w(i + 1) = c_A$. Because $Q_{i, c_A} = 0$, row $i$ remains $Q_i$ and pivots at $w(i) = c_B$. After step $i + 1$, each row $r < i$ equals $Q_r + Q_{r, c_A}(Q_{i+1} + Q_i)$, whose entry in column $c_B$ is $Q_{r, c_B} + Q_{r, c_A} \pmod 2$; step $i$ then adds $(Q_{r, c_B} + Q_{r, c_A}) Q_i$, yielding (mod $2$)
      $$Q_r + Q_{r, c_A} Q_{i+1} + Q_{r, c_A} Q_i + (Q_{r, c_B} + Q_{r, c_A}) Q_i = Q_r + Q_{r, c_A} Q_{i+1} + Q_{r, c_B} Q_i = Q'_r.$$
      Thus rows $0, \dots, i - 1$ agree identically in $M$ and $M'$ entering Phase 3 ($r = i - 1, \dots, 0$; empty if $i = 0$), giving $w' = w$ and $\ell_U(M') = \ell_U(M)$.
    - **Case 2b ($c_B < c_A$):** Row $i + 1$ pivots at $w(i + 1) = c_B$. Because $Q_{i, c_B} = 1$, row $i$ becomes $Q_i + (Q_{i+1} + Q_i) = Q_{i+1}$ and pivots at $w(i) = c_A$. After step $i + 1$, each row $r < i$ equals $Q_r + Q_{r, c_B}(Q_{i+1} + Q_i)$, whose entry in column $c_A$ is $Q_{r, c_A} + Q_{r, c_B} \pmod 2$; step $i$ then adds $(Q_{r, c_A} + Q_{r, c_B}) Q_{i+1}$, yielding (mod $2$)
      $$Q_r + Q_{r, c_B} Q_{i+1} + Q_{r, c_B} Q_i + (Q_{r, c_A} + Q_{r, c_B}) Q_{i+1} = Q_r + Q_{r, c_A} Q_{i+1} + Q_{r, c_B} Q_i = Q'_r.$$
      Thus rows $0, \dots, i - 1$ again agree identically entering Phase 3, so $w'$ and $w$ agree on all indices outside $\{i, i + 1\}$ and swap the adjacent values $(w(i), w(i + 1)) = (c_A, c_B)$ (with $c_A > c_B$) to $(w'(i), w'(i + 1)) = (c_B, c_A)$ (with $c_B < c_A$). Therefore $w' = w \circ s_i$ and $\ell_U(M') = \ell_U(M) - 1$.

In both cases $\ell_U(M') \le \ell_U(M)$. Combining this with Proposition 2(1) and (1) gives $\Delta c + \Delta \ell_U \le 1$ under $D_i$ (if $\Delta c \le 0$, then $\Delta c + \Delta \ell_U \le 0 + 1 = 1$; if $\Delta c = +1$, then $\Delta c + \Delta \ell_U \le 1 + 0 = 1$).

**Proof of (3).** Apply (1) and (2) to $P_n M P_n$ with $D_{n-2-i}$, using $P_n U_i P_n = D_{n-2-i}$, $c(P_n X P_n) = c(X)$, and $\ell_L(X) = \ell_U(P_n X P_n)$. $\square$

---

## 4. Proof of Part 1 ($\mathrm{size}(P_n) \ge n^2 - 1$ for All $n \ge 1$)

The case $n = 1$ is trivial ($0 \ge 0$). Assume $n \ge 2$, and let $R$ be any LNN CNOT circuit of size $L$ implementing $P_n$. Because vertex-disjoint gates within each time-slice commute, we may serialize $R$ into a single sequence of adjacent gates $g_1, \dots, g_L \in \{U_i, D_i : 0 \le i \le n - 2\}$ without changing either $L$ or the computed matrix. Set $M_0 := I_n$ and $M_t := g_t M_{t-1}$ for $1 \le t \le L$, so $M_L = P_n$.

Define
$$m_- := \#\{1 \le t \le L : c(M_t) = c(M_{t-1}) - 1\}, \qquad m_+ := \#\{1 \le t \le L : c(M_t) = c(M_{t-1}) + 1\}.$$
By Lemma 1(1, 3), $c(M_t) - c(M_{t-1}) \in \{-1, 0, +1\}$ for every $t$. Since $c(M_0) = c(I_n) = n = c(P_n) = c(M_L)$, telescoping gives $0 = m_+ - m_-$, hence $m_+ = m_-$.

For each cut $k \in \{0, \dots, n - 2\}$, the circuit must contain at least one gate on cut $k$ (either $U_k$ or $D_k$): otherwise every $g_t$ preserves block-diagonality with respect to the partition $\{0, \dots, k\} \sqcup \{k + 1, \dots, n - 1\}$, contradicting $(P_n)_{0, n-1} = 1$. Let $t_k \in \{1, \dots, L\}$ be the *first* step at which a gate on cut $k$ fires. Because each serialized step applies one gate on one cut, the $n - 1$ indices $t_0, \dots, t_{n-2}$ are pairwise distinct. At step $t_k - 1$, no gate on cut $k$ has fired yet, so $M_{t_k - 1}$ is block-diagonal with respect to $\{0, \dots, k\} \sqcup \{k + 1, \dots, n - 1\}$; in particular, rows $k$ and $k + 1$ lie in distinct connected components of $G(M_{t_k - 1})$. Since $g_{t_k}^2 = I_n$, we have $M_{t_k - 1} = g_{t_k} M_{t_k}$. Applying Lemma 1(1) (if $g_{t_k} = D_k$) or Lemma 1(3) (if $g_{t_k} = U_k$) to $M = M_{t_k}$ and $M' = M_{t_k - 1}$ yields $c(M_{t_k - 1}) = c(M_{t_k}) + 1$, i.e., $c(M_{t_k}) = c(M_{t_k - 1}) - 1$. Therefore every $t_k$ is counted in $m_-$, giving
$$m_+ = m_- \ge n - 1.$$

Now consider the combined potential $\Phi(M) := \ell_U(M) + \ell_L(M)$. For every $t \in \{1, \dots, L\}$:
- if $g_t = U_i$, then $\ell_U(M_t) = \ell_U(M_{t-1})$ (Proposition 2(1)) and $\ell_L(M_t) - \ell_L(M_{t-1}) \le 1 - \mathbf{1}[c(M_t) - c(M_{t-1}) = +1]$ (Lemma 1(3));
- if $g_t = D_i$, then $\ell_L(M_t) = \ell_L(M_{t-1})$ (Proposition 2(2)) and $\ell_U(M_t) - \ell_U(M_{t-1}) \le 1 - \mathbf{1}[c(M_t) - c(M_{t-1}) = +1]$ (Lemma 1(2)).

Summing over $t = 1, \dots, L$ gives
$$n^2 - n = 2\binom{n}{2} = \Phi(P_n) - \Phi(I_n) \le \sum_{t=1}^{L} \bigl(1 - \mathbf{1}[c(M_t) - c(M_{t-1}) = +1]\bigr) = L - m_+.$$
Hence $L \ge n^2 - n + m_+ \ge n^2 - n + (n - 1) = n^2 - 1$. (Splitting the sum into $U_i$ and $D_i$ steps separately yields $a \ge m_+^U$ and $b \ge m_+^D$, so $a + b \ge m_+ \ge n - 1$.) $\square$

---

## 5. Proof of Part 2 ($\mathrm{depth}(P_n) = 2n + 2$ for All $n \ge 3$)

For the upper bound, KMS Figure 8 (`arXiv:quant-ph/0701194`, `distance-d.tex` L543–583, L642–644) implements $P_n$ with size $n^2 - 1$ for all $n \ge 2$, using depth $3$ at $n = 2$ and depth $2n + 2$ for all $n \ge 3$. Explicitly, in rounds $T = 0, \dots, n$: for even $T$, apply slice $\{U_{2j} : 0 \le j < \lfloor n/2 \rfloor\}$ followed by slice $\{D_{2j+1} : 0 \le j < \lfloor (n-1)/2 \rfloor\}$; for odd $T$, apply slice $\{D_{2j} : 0 \le j < \lfloor n/2 \rfloor\}$ followed by slice $\{U_{2j+1} : 0 \le j < \lfloor (n-1)/2 \rfloor\}$ (dropping empty slices).

For the lower bound, let $n \ge 3$ and suppose for contradiction that some LNN CNOT circuit $R$ implements $P_n$ in depth at most $2n + 1$. Padding with empty time-slices if necessary (depth $\le 2n$ is also excluded by KMS Theorem 5.3), we may assume $R$ has depth exactly $T = 2n + 1$. For each cut $k \in \{0, \dots, n - 2\}$, let $g_k := \#U_k + \#D_k$ denote the total number of gates on cut $k$ in $R$.

### 5.1 Wire Contention

For every $i \in \{0, \dots, n - 3\}$, adjacent cuts $i$ and $i + 1$ share wire $i + 1$ (0-indexed; $\langle i + 2 \rangle$ in KMS's 1-indexing), so they cannot both fire in the same time-slice. Hence
$$g_i + g_{i+1} \le T = 2n + 1 \qquad (0 \le i \le n - 3).$$

### 5.2 Per-Cut Lower Bound (KMS Lemma 5.2)

For each cut $k \in \{0, \dots, n - 2\}$, we have
$$g_k \ge 2\min(k + 1, n - 1 - k) + 1.$$
*Self-contained proof (row-vector convention; cf. `distance-d.tex` L655–684).* Set $q := \min(k + 1, n - 1 - k)$, and partition every $M \in \mathrm{GL}_n(\mathbb{F}_2)$ as $M = \begin{pmatrix} W & X \\ Y & Z \end{pmatrix}$ with $W$ of size $(k + 1) \times (k + 1)$ and $Z$ of size $(n - 1 - k) \times (n - 1 - k)$. Passing from $I_n$ to $P_n$:
- $\mathrm{rank}(X)$ and $\mathrm{rank}(Y)$ each rise from $0$ to $q$;
- $\mathrm{rank}(W)$ drops from $k + 1$ to $\max(0, 2k + 2 - n)$ (a drop of $q$);
- $\mathrm{rank}(Z)$ drops from $n - 1 - k$ to $\max(0, n - 2 - 2k)$ (a drop of $q$).

Only $U_k$ modifies the block row $[W \; X]$ (altering row $k$ only, hence changing each block's rank by at most $1$), and only $D_k$ modifies $[Y \; Z]$ (altering row $k + 1$ only, hence changing each block's rank by at most $1$). Thus $\#U_k \ge q$ and $\#D_k \ge q$. Moreover, immediately before the very first gate on cut $k$, the matrix is block-diagonal ($X = 0$ and $Y = 0$):
- if the first gate on cut $k$ is $U_k$, it adds row $k + 1$ (whose $W$-entries are all $0$) into row $k$, leaving $W$ unchanged at full rank $k + 1$, so the remaining $\#U_k - 1$ upward gates must reduce $\mathrm{rank}(W)$ by $q$, forcing $\#U_k \ge q + 1$;
- if the first gate on cut $k$ is $D_k$, it adds row $k$ (whose $Z$-entries are all $0$) into row $k + 1$, leaving $Z$ unchanged at full rank $n - 1 - k$, so the remaining $\#D_k - 1$ downward gates must reduce $\mathrm{rank}(Z)$ by $q$, forcing $\#D_k \ge q + 1$.

In either case, $g_k = \#U_k + \#D_k \ge 2q + 1 = 2\min(k + 1, n - 1 - k) + 1$. $\square$

### 5.3 Cut-Pairing Contradiction

Partition the $n - 1$ cuts $\{0, \dots, n - 2\}$ into disjoint adjacent pairs and at most one middle triple or singleton, and apply §5.1 and §5.2 with $T = 2n + 1$:

- **Case 1: Odd $n = 2r + 1$ ($r \ge 1$).** Here $T = 4r + 3$ and there are $n - 1 = 2r$ cuts. Pairing $(0, 1), (2, 3), \dots, (2r - 2, 2r - 1)$ yields
  $$\mathrm{size}(R) = \sum_{j=0}^{r-1} (g_{2j} + g_{2j+1}) \le r(4r + 3) = 4r^2 + 3r = (n^2 - 1) - r < n^2 - 1.$$

- **Case 2: Even $n = 2r$ with even $r = 2m$ ($m \ge 1$).** Here $T = 4r + 1$ and there are $n - 1 = 4m - 1$ cuts. Form $m - 1$ left pairs $(0, 1), \dots, (2m - 4, 2m - 3)$, the middle triple $(2m - 2, 2m - 1, 2m)$ (centered at $r - 1 = 2m - 1$), and $m - 1$ right pairs $(2m + 1, 2m + 2), \dots, (4m - 3, 4m - 2)$. For the middle triple, $(g_{r-2} + g_{r-1}) + (g_{r-1} + g_r) \le 2T$ gives $g_{r-2} + g_{r-1} + g_r \le 2T - g_{r-1}$, and §5.2 gives $g_{r-1} \ge 2\min(r, r) + 1 = 2r + 1$. Summing gives
  $$\mathrm{size}(R) \le 2(m - 1)T + (2T - (2r + 1)) = 2mT - (2r + 1) = r(4r + 1) - (2r + 1) = 4r^2 - r - 1 = (n^2 - 1) - r < n^2 - 1.$$

- **Case 3: Even $n = 2r$ with odd $r = 2m + 1$ ($m \ge 1$, so $r \ge 3$).** Here $T = 4r + 1$ and there are $n - 1 = 4m + 1$ cuts. Form $m$ left pairs $(0, 1), \dots, (2m - 2, 2m - 1)$, the singleton $r - 1 = 2m$, and $m$ right pairs $(2m + 1, 2m + 2), \dots, (4m - 1, 4m)$. For the singleton, $g_{r-2} + g_{r-1} \le T$ and §5.2 at $k = r - 2$ gives $g_{r-2} \ge 2\min(r - 1, r + 1) + 1 = 2r - 1$, so $g_{r-1} \le T - (2r - 1) = 2r + 2$. Summing gives
  $$\mathrm{size}(R) \le 2mT + (2r + 2) = (r - 1)(4r + 1) + (2r + 2) = 4r^2 - r + 1 = (n^2 - 1) - (r - 2) < n^2 - 1.$$

Every case contradicts Part 1 ($\mathrm{size}(R) \ge n^2 - 1$). Therefore no LNN CNOT circuit computes $P_n$ in depth $\le 2n + 1$, and the optimal LNN CNOT depth of $P_n$ is exactly $2n + 2$ for all $n \ge 3$. $\blacksquare$

---

## 6. Related Work and Computational Verification

- **Related work:**
  - S. A. Kutin, D. P. Moulton, and L. M. Smithline, *Computation at a Distance*, *CJTCS* **2007**, Art. 1 (`doi:10.4086/cjtcs.2007.001`, `arXiv:quant-ph/0701194`), prove depth $\ge 2n + 1$, size $\ge \lfloor (n^2 + 2n)/2 \rfloor$ (Theorem 5.3), and the depth-$(2n + 2)$, size-$(n^2 - 1)$ Figure 8 upper bound (`distance-d.tex` L543–583, L642–644, L655–734), and pose the depth $2n + 1$ vs. $2n + 2$ question (`distance-d.tex` L1233–1234).
  - The public GitHub repository `StarryCode-Lang/quantum-peephole-ceiling` (created `2026-07-14`, pushed `2026-12-30`; `formal/proofs/lnn_diameter_reversal.md`) establishes **finite-$n$** exact LNN CNOT size optimality $\mathrm{size}(P_n) = n^2 - 1$ for $n \le 6$ (full-space BFS for $n = 2..5$, bounded-A* for $n = 6$, and archived lower bound $\mathrm{size}(P_7) \ge 38$), without using Bruhat or bipartite-component methods and explicitly leaving general-$n$ size optimality and depth $2n + 2$ open.
  - D. Maslov and M. Roetteler (`arXiv:1705.09176`, *IEEE TIT* 2018) and T. Goubault de Brugière, A. Javadi-Abhari, and T. Cam (`arXiv:2612.39560`, 2026) use the Bruhat decomposition for stabilizer/CNOT *upper-bound* synthesis rather than LNN reversal lower bounds.
- **Verification:** The proof above holds unconditionally for all $n$ without computer assistance. Companion pure-integer checks are placed in [verify.py](verify.py) (verifying finite instances, Lemma 1 exhaustively on $\mathrm{GL}_3(\mathbb{F}_2)$ and $\mathrm{GL}_4(\mathbb{F}_2)$, KMS Figure 8 exact tightness, and the cut-pairing arithmetic).
