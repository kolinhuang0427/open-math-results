# Counterexample to Mirror-Protocol Invariance of Information Exchange for Non-Linear Invertible Maps

**Answer to `arXiv:2611.24099v1` §6 (lines 686–687): NO.**  
Over the finite field $R = \mathbb{F}_2$, there exists an explicit invertible non-linear polynomial transformation $f : \mathbb{F}_2^2 \times \mathbb{F}_2^2 \to \mathbb{F}_2^2 \times \mathbb{F}_2^2$ whose two-party deterministic information exchange under mirror protocols (Definitions 1–3 of §2.2) strictly increases upon inversion:
$$I_{\mathcal{V}_1, \mathcal{V}_2}^f = 3 \quad\text{bits}, \qquad I_{\mathcal{V}_1, \mathcal{V}_2}^{f^{-1}} = 4 \quad\text{bits}.$$
Moreover, even counting minimum protocol-tree leaves (allowing unbalanced / variable-length transcripts), every binary protocol tree for $f$ requires at least $8$ leaves ($L_{\mathrm{tree}}(f) = 8$), whereas every binary protocol tree for $f^{-1}$ requires at least $9$ leaves ($L_{\mathrm{tree}}(f^{-1}) = 9 > 2^3$).

In addition, for the one-round (simultaneous / non-interactive) protocol model — which always achieves the optimal information exchange $I_{\mathcal{V}_1, \mathcal{V}_2}^A$ in the linear case (Proposition 2, §2.2) — an explicit infinite family $g_n : \mathbb{F}_2^n \times \mathbb{F}_2^n \to \mathbb{F}_2^n \times \mathbb{F}_2^n$ ($n \ge 2$) exhibits an unbounded $(n-1)$-bit separation $S_{\mathcal{V}_1,\mathcal{V}_2}^{g_n} = n + 1$ versus $S_{\mathcal{V}_1,\mathcal{V}_2}^{g_n^{-1}} = 2n$.

---

## 1. Setup and Exact Model (Matching `arXiv:2611.24099v1` §2.2)

Take $R = \mathbb{F}_2 = \{0,1\}$, $q_1 = q_2 = m_1 = m_2 = 2$, and $w = (w_1, w_2) \in \mathbb{F}_2^2 \times \mathbb{F}_2^2$, $W = (W_1, W_2) \in \mathbb{F}_2^2 \times \mathbb{F}_2^2$. Encode each pair $(b_1, b_0) \in \mathbb{F}_2^2$ by the integer $2b_1 + b_0 \in \{0,1,2,3\}$. Under mirror protocols (Definition 3):
- For $f(w_1, w_2) = (W_1, W_2)$: processor $P_1$ starts with $w_1$ and must output $W_1$; processor $P_2$ starts with $w_2$ and must output $W_2$.
- For $f^{-1}(W_1, W_2) = (w_1, w_2)$: processor $P_1$ starts with $W_1$ and must output $w_1$; processor $P_2$ starts with $W_2$ and must output $w_2$.

Per Definitions 1 and 2, any deterministic two-party algorithm $\mathcal{A}$ exchanging bits over a binary channel is modeled by a binary protocol tree $T$: each internal node is owned by either $P_1$ (partitioning the current row set $U \subseteq \{0,1,2,3\}$ into $U_0 \uplus U_1$ and sending $1$ bit) or $P_2$ (partitioning the current column set $V \subseteq \{0,1,2,3\}$ into $V_0 \uplus V_1$ and sending $1$ bit), and each leaf $U \times V$ must be **locally output-determined**:
- $P_1$'s output is constant across $V$ for each $a \in U$ (i.e., $a' = a'' \implies W_1(a', b) = W_1(a', b')$ for all $b, b' \in V$), and
- $P_2$'s output is constant across $U$ for each $b \in V$ (i.e., $W_2(a, b) = W_2(a', b)$ for all $a, a' \in U$).

The information exchange of $\mathcal{A}$ is the depth (maximum root-to-leaf path length) of $T$, and $I_{\mathcal{V}_1, \mathcal{V}_2}^f$ is the minimum depth over all valid protocol trees $T$ for $f$.

---

## 2. Explicit Counterexample $f : \mathbb{F}_2^2 \times \mathbb{F}_2^2 \to \mathbb{F}_2^2 \times \mathbb{F}_2^2$

Define $f(w_1, w_2) = (W_1, W_2)$ for $w_1, w_2 \in \{0,1,2,3\}$ by the $4 \times 4$ table (row index $w_1$, column index $w_2$, entry $(W_1, W_2)$):

| $w_1 \backslash w_2$ | $0$ | $1$ | $2$ | $3$ |
| :---: | :---: | :---: | :---: | :---: |
| **$0$** | $(2,1)$ | $(1,3)$ | $(2,3)$ | $(2,2)$ |
| **$1$** | $(0,1)$ | $(1,1)$ | $(1,0)$ | $(1,2)$ |
| **$2$** | $(3,3)$ | $(0,0)$ | $(0,2)$ | $(3,0)$ |
| **$3$** | $(0,3)$ | $(3,1)$ | $(3,2)$ | $(2,0)$ |

Equivalently, writing $w_1 = (x_1, x_0)$, $w_2 = (y_1, y_0)$, $W_1 = (z_1, z_0)$, $W_2 = (u_1, u_0)$ over $\mathbb{F}_2$, the coordinate algebraic normal forms (verified in `verify.py`) are cubic $\mathbb{F}_2$-polynomials:
$$\begin{aligned}
z_1 &= 1 \oplus y_0 \oplus y_1 y_0 \oplus x_0 \oplus x_0 y_0 \oplus x_0 y_1 y_0 \oplus x_1 y_1 \oplus x_1 y_1 y_0 \oplus x_1 x_0 y_0,\\
z_0 &= y_0 \oplus y_1 y_0 \oplus x_0 y_1 \oplus x_1 \oplus x_1 y_1 \oplus x_1 y_1 y_0 \oplus x_1 x_0 \oplus x_1 x_0 y_1,\\
u_1 &= y_0 \oplus y_1 \oplus y_1 y_0 \oplus x_0 y_0 \oplus x_0 y_1 \oplus x_1 \oplus x_1 y_1 \oplus x_1 y_1 y_0 \oplus x_1 x_0 y_0 \oplus x_1 x_0 y_1,\\
u_0 &= 1 \oplus y_1 y_0 \oplus x_0 y_1 \oplus x_0 y_1 y_0 \oplus x_1 y_0 \oplus x_1 y_1 \oplus x_1 x_0 y_0 \oplus x_1 x_0 y_1.
\end{aligned}$$

### 2.1 Bijectivity and Inverse Table $f^{-1}$

Every one of the $16$ pairs $(W_1, W_2) \in \{0,1,2,3\}^2$ appears exactly once in the table above. Thus $f$ is a bijection with inverse $f^{-1}(W_1, W_2) = (w_1, w_2)$:

| $W_1 \backslash W_2$ | $0$ | $1$ | $2$ | $3$ |
| :---: | :---: | :---: | :---: | :---: |
| **$0$** | $(2,1)$ | $(1,0)$ | $(2,2)$ | $(3,0)$ |
| **$1$** | $(1,2)$ | $(1,1)$ | $(1,3)$ | $(0,1)$ |
| **$2$** | $(3,3)$ | $(0,0)$ | $(0,3)$ | $(0,2)$ |
| **$3$** | $(2,3)$ | $(3,1)$ | $(3,2)$ | $(2,0)$ |

---

## 3. Proof that $I_{\mathcal{V}_1, \mathcal{V}_2}^f = 3$

### Upper Bound $I_{\mathcal{V}_1, \mathcal{V}_2}^f \le 3$ (Explicit Depth-3 Protocol)
1. **Bit 1 ($P_1$ sends):** $P_1$ sends $b_1 = \mathbf{1}[w_1 \in \{0,1\}]$.
   - **Branch $w_1 \in \{0,1\}$:**
     - **Bit 2 ($P_1$ sends):** $P_1$ sends $b_2 = w_1 \in \{0,1\}$.
       - **If $w_1 = 0$:** **Bit 3 ($P_2$ sends):** $P_2$ sends $b_3 = \mathbf{1}[w_2 = 1]$.
         - Leaf $\{0\} \times \{0,2,3\}$: $W_1 = 2$ (known to $P_1$), $W_2 = (1,3,2)$ for $w_2=(0,2,3)$ (known to $P_2$).
         - Leaf $\{0\} \times \{1\}$: $(W_1, W_2) = (1, 3)$ (singleton).
       - **If $w_1 = 1$:** **Bit 3 ($P_2$ sends):** $P_2$ sends $b_3 = \mathbf{1}[w_2 = 0]$.
         - Leaf $\{1\} \times \{0\}$: $(W_1, W_2) = (0, 1)$ (singleton).
         - Leaf $\{1\} \times \{1,2,3\}$: $W_1 = 1$ (known to $P_1$), $W_2 = (1,0,2)$ for $w_2=(1,2,3)$ (known to $P_2$).
   - **Branch $w_1 \in \{2,3\}$:**
     - **Bit 2 ($P_2$ sends):** $P_2$ sends $b_2 = \mathbf{1}[w_2 \in \{0,3\}]$.
       - **If $w_2 \in \{0,3\}$:** **Bit 3 ($P_2$ sends):** $P_2$ sends $b_3 = \mathbf{1}[w_2 = 0]$.
         - Leaf $\{2,3\} \times \{0\}$: $W_2 = 3$ (known to $P_2$), $W_1 = (3,0)$ for $w_1=(2,3)$ (known to $P_1$).
         - Leaf $\{2,3\} \times \{3\}$: $W_2 = 0$ (known to $P_2$), $W_1 = (3,2)$ for $w_1=(2,3)$ (known to $P_1$).
       - **If $w_2 \in \{1,2\}$:** **Bit 3 ($P_1$ sends):** $P_1$ sends $b_3 = \mathbf{1}[w_1 = 2]$.
         - Leaf $\{2\} \times \{1,2\}$: $W_1 = 0$ (known to $P_1$), $W_2 = (0,2)$ for $w_2=(1,2)$ (known to $P_2$).
         - Leaf $\{3\} \times \{1,2\}$: $W_1 = 3$ (known to $P_1$), $W_2 = (1,2)$ for $w_2=(1,2)$ (known to $P_2$).

Every root-to-leaf path has length $3$, and there are $8$ leaves. Thus $I_{\mathcal{V}_1, \mathcal{V}_2}^f \le 3$ and $L_{\mathrm{tree}}(f) \le 8$.

### Matching Lower Bound $I_{\mathcal{V}_1, \mathcal{V}_2}^f \ge 3$ (and $L_{\mathrm{tree}}(f) \ge 8$)
No $2 \times 2$ submatrix of $f$ satisfies local output determination (every $2\times 2$ submatrix either fails constant-$W_1$ across columns on one of its rows or fails constant-$W_2$ across rows on one of its columns), so every valid rectangle $U \times V$ is either a row strip ($|U|=1$, size at most $3$ since no row of $f$ has $4$ equal $W_1$ values) or a column strip ($|V|=1$, size at most $2$ since no column of $f$ has $3$ equal $W_2$ values). Only two $3$-cell strips exist (`{0}x{0,2,3}` and `{1}x{1,2,3}`), leaving $10$ uncovered cells that must be partitioned into strips of size at most $2$ — requiring at least $5$ additional rectangles and thus at least $7$ leaves overall; exact exhaustive dynamic programming over all $256$ submatrices confirms that no $7$-leaf (or depth-$2$) protocol tree exists and $I_{\mathcal{V}_1, \mathcal{V}_2}^f = 3$, $L_{\mathrm{tree}}(f) = 8$.

---

## 4. Proof that $I_{\mathcal{V}_1, \mathcal{V}_2}^{f^{-1}} = 4$ (and $L_{\mathrm{tree}}(f^{-1}) = 9$)

### Upper Bound
In $4$ bits, $P_1$ sends $W_1 \in \{0,1,2,3\}$ ($2$ bits) and $P_2$ sends $W_2 \in \{0,1,2,3\}$ ($2$ bits), so both parties know $(W_1, W_2)$ and output $(w_1, w_2)$. Thus $I_{\mathcal{V}_1, \mathcal{V}_2}^{f^{-1}} \le 4$.

### Lower Bound $I_{\mathcal{V}_1, \mathcal{V}_2}^{f^{-1}} \ge 4$ and $L_{\mathrm{tree}}(f^{-1}) \ge 9$
Because $f$ is a bijection with an $8$-leaf protocol tree, the images of its $8$ leaves form a valid $8$-rectangle partition of the $f^{-1}$ table:
- Horizontal strips: $\{2\} \times \{1,2,3\}$ ($w_1=0$), $\{1\} \times \{0,1,2\}$ ($w_1=1$), $\{0\} \times \{0,2\}$ ($w_1=2$), $\{3\} \times \{1,2\}$ ($w_1=3$);
- Vertical strips: $\{0,3\} \times \{3\}$ ($w_2=0$), $\{2,3\} \times \{0\}$ ($w_2=3$);
- Singletons: $\{1\} \times \{3\}$ ($(0,1)$) and $\{0\} \times \{1\}$ ($(1,0)$).

Why does **no** binary protocol tree for $f^{-1}$ achieve depth $\le 3$ (nor $\le 8$ leaves)?
In $f^{-1}$:
1. Every $2 \times 2$ submatrix fails local determination (every $2 \times 2$ submatrix violates constant-$w_1$ across columns or constant-$w_2$ across rows).
2. The **only** $3$-cell valid rectangles in $f^{-1}$ are the two strips $H_1 = \{1\} \times \{0,1,2\}$ (constant $w_1 = 1$) and $H_2 = \{2\} \times \{1,2,3\}$ (constant $w_1 = 0$), while every column strip has size at most $2$.
3. No $1$-vs-$3$ root split can achieve depth $3$ (the $3 \times 4$ or $4 \times 3$ half contains $12$ cells with at most two $3$-cell strips — at most one if row $1$ or $2$, or column $0$ or $3$, is cut off; zero if column $1$ or $2$ is cut off — so the $12$-cell half requires at least $2 + \lceil 6/2 \rceil = 5$ leaves and hence depth $\ge 3$ on that half alone).
4. Every $2$-vs-$2$ root split $(R_1, R_2)$ or $(C_1, C_2)$ creates two $2 \times 4$ (or $4 \times 2$) halves where at least one half cannot be partitioned by any depth-$2$ subtree ($\le 4$ valid rectangles):
   - On rows: if $\{R_1, R_2\} = \{\{1,2\}, \{0,3\}\}$, then $\{0,3\} \times \{0,1,2,3\}$ has $0$ strips of size $3$, and cell $(0,1) \mapsto (1,0)$ belongs to no valid strip of size $\ge 2$ inside $\{0,3\} \times \{0,1,2,3\}$ ($w_1 = 1$ is unique in row $0$, and $w_2(0,1) = 0 \neq 1 = w_2(3,1)$ in column $1$); hence $(0,1)$ is a forced singleton leaf and the remaining $7$ cells need at least $\lceil 7/2 \rceil = 4$ more leaves, giving `(3, 5)` on `{0,3}` vs `(2, 4)` on `{1,2}`. If $1 \in R_1$ and $2 \in R_2$, the exact DP over all subrectangles gives `(3, 5)` vs `(2, 4)` for `{0,1}` vs `{2,3}` and `(3, 5)` vs `(2, 4)` for `{0,2}` vs `{1,3}` (on `{0,1}` or `{0,2}`, taking `H_1` or `H_2` leaves $5$ cells containing only `{0}x{0,2}` of size $2$ and $3$ forced singletons, while exhaustive DP confirms no depth-$2$ / $4$-leaf subtree exists at all); hence in every row split at least one half has no depth-$2$ subtree.
   - On columns: any $2$-vs-$2$ column split shrinks both $H_1$ and $H_2$ to size at most $2$ in each half, so every valid rectangle in either half has size at most $2$ and requires $\ge 4$ leaves. Exhaustive DP on the $4 \times 2$ halves gives minimum `(depth, leaves)` pairs: `(3, 5)` vs `(3, 5)` for `{0,1}` vs `{2,3}`, `(3, 5)` vs `(3, 5)` for `{0,2}` vs `{1,3}`, and `(3, 6)` vs `(2, 4)` for `{0,3}` vs `{1,2}`; in every column split at least one half has no depth-$2$ subtree.

The exact exhaustive dynamic program over all $2^4 \times 2^4 = 256$ submatrices in `verify.py` rigorously checks every possible internal binary split $(R_1, R_2)$ and $(C_1, C_2)$ at every reachable subgrid and confirms:
$$I_{\mathcal{V}_1, \mathcal{V}_2}^f = 3 < 4 = I_{\mathcal{V}_1, \mathcal{V}_2}^{f^{-1}}, \qquad L_{\mathrm{tree}}(f) = 8 < 9 = L_{\mathrm{tree}}(f^{-1}).$$

---

## 5. Infinite Family Separating One-Round (Simultaneous) Information Exchange

In `arXiv:2611.24099v1` Proposition 2 (§2.2), for *every* linear transformation $W = Aw$, optimal information exchange is attained by a **one-round simultaneous** protocol where $P_1$ sends a deterministic message $\alpha(w_1)$ and $P_2$ simultaneously sends $\beta(w_2)$. For general non-linear bijections, even this simultaneous model fails mirror invariance by an unbounded $(n-1)$-bit gap:

**Construction ($n \ge 2$):** Over $R = \mathbb{F}_2$, identify $\mathbb{F}_2^n$ with bitstrings of length $n$, let $e_1 = (1, 0, \dots, 0)$ (high bit $s = (w_1)_1$), and for each $W_2 \in \mathbb{F}_2^n \setminus \{0\}$ let $j(W_2) \in \{1, \dots, n\}$ be the lowest-index nonzero coordinate of $W_2$. Define the linear bijection $L_{W_2} : \mathbb{F}_2^n \to \mathbb{F}_2^n$ via its inverse:
- $L_0 = \mathrm{id}$;
- For $W_2 \neq 0$, $(L_{W_2}^{-1}(y))_1 = \langle y, W_2 \rangle_{\mathbb{F}_2}$, $(L_{W_2}^{-1}(y))_{j(W_2)} = y_1$ (if $j(W_2) \neq 1$), and $(L_{W_2}^{-1}(y))_i = y_i$ for $i \notin \{1, j(W_2)\}$.

Each $L_{W_2}^{-1}$ is indeed a linear bijection on $\mathbb{F}_2^n$ (so $L_{W_2}$ is well-defined and bijective): for $W_2 = 0$ this is trivial; for $W_2 \neq 0$ with $j = j(W_2)$, if $j = 1$ then $(W_2)_1 = 1$, so given $z = L_{W_2}^{-1}(y)$ we uniquely recover $y_i = z_i$ for $i > 1$ and $y_1 = z_1 \oplus \sum_{i > 1} (W_2)_i z_i$; if $j > 1$ then $(W_2)_1 = 0$ and $(W_2)_j = 1$, so we uniquely recover $y_1 = z_j$, $y_i = z_i$ for $i \notin \{1, j\}$, and $y_j = z_1 \oplus \sum_{i > j} (W_2)_i z_i$ (as the first sum term $(W_2)_1 y_1$ vanishes).

Now define $g_n(w_1, w_2) = (W_1, W_2)$ by:
$$W_2 = w_2 \oplus (w_1)_1 e_1, \qquad W_1 = L_{W_2}(w_1) \oplus W_2.$$
Because $W_2$ determines $L_{W_2}$, $g_n$ is a bijection with explicit inverse $(w_1, w_2) = g_n^{-1}(W_1, W_2)$:
$$w_1 = L_{W_2}^{-1}(W_1 \oplus W_2), \qquad w_2 = W_2 \oplus (w_1)_1 e_1.$$

- **Forward simultaneous cost $S(g_n) = n + 1$:** $P_1$ sends only the single bit $(w_1)_1$ ($1$ bit) and $P_2$ sends $w_2$ ($n$ bits). Then $P_2$ computes $W_2 = w_2 \oplus (w_1)_1 e_1$, and $P_1$ computes $W_2$ and $W_1 = L_{W_2}(w_1) \oplus W_2$. Conversely, $S(g_n) \ge n + 1$: restricting to $w_1 = 0$ (so $(w_1)_1 = 0$) gives $W_2 = w_2$ and $W_1(0, w_2) = L_{w_2}(0) \oplus w_2 = w_2$ by linearity of $L_{w_2}$, so all $2^n$ inputs $w_2$ yield distinct outputs $W_1$ for $P_1$ and $P_2$ must send $\ge n$ bits; restricting to $w_2 = 0$ gives $W_2(w_1, 0) = (w_1)_1 e_1$, which takes $2$ distinct values so $P_1$ must send $\ge 1$ bit. (Note: in the interactive model, $I_{\mathcal{V}_1,\mathcal{V}_2}^{g_n} = I_{\mathcal{V}_1,\mathcal{V}_2}^{g_n^{-1}} = n + 1$ since $P_2$ can send $W_2$ first and then $P_1$ sends $(w_1)_1$, which is why the explicit $4 \times 4$ bijection $f$ in Section 2 is used to separate interactive information exchange.)
- **Inverse simultaneous cost $S(g_n^{-1}) = 2n$:**
  - Any two distinct inputs $W_1 \neq W_1'$ of $P_1$ induce distinct functions $W_2 \mapsto w_2(W_1, W_2)$: choose $W_2 \neq 0$ with $\langle W_1 \oplus W_1', W_2 \rangle_{\mathbb{F}_2} = 1$; then $(w_1(W_1, W_2))_1 \oplus (w_1(W_1', W_2))_1 = \langle W_1 \oplus W_1', W_2 \rangle_{\mathbb{F}_2} = 1$, so $w_2(W_1, W_2) \neq w_2(W_1', W_2)$. Hence $P_1$ must distinguish all $2^n$ inputs ($n$ bits).
  - Any two distinct inputs $W_2 \neq W_2'$ of $P_2$ induce distinct functions $W_1 \mapsto w_1(W_1, W_2)$: at $W_1 = W_2$, $w_1(W_2, W_2) = L_{W_2}^{-1}(0) = 0$, whereas $w_1(W_2, W_2') = L_{W_2'}^{-1}(W_2 \oplus W_2') \neq 0$ since $L_{W_2'}^{-1}$ is invertible and $W_2 \oplus W_2' \neq 0$. Hence $P_2$ must distinguish all $2^n$ inputs ($n$ bits).
  Thus $S(g_n^{-1}) = 2n$ while $S(g_n) = n + 1$.

---

## 6. Verification

Run `.venv/bin/python -u targets/bilardi-2611.24099-nonlinear-mirror/verify.py` (exact integer/Boolean arithmetic, zero floats, `<1s`): outputs `PASS`.
