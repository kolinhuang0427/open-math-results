# Complete Complexity Settlement of Bar-Tiling Tomography on Rectangles and Tori

We completely resolve all remaining open cases in:
1. **Dürr, Goles, Rapaport, and Rémila**, *"Tiling with bars under tomographic constraints"*, `arXiv:cs/9903020v3` / *Theoretical Computer Science* **290**(3):1317–1329 (2003), Table L147–155 & §Definitions L162–204 (all three `open` entries: general rectangle, general torus, and torus with uniform $\mathbf{m}$).
2. **Dürr, Guíñez, and Matamala**, *"Reconstructing 3-colored grids from horizontal and vertical projections is NP-hard"*, `arXiv:0904.3169v1` / *SIAM J. Discrete Math.* **26**(1):330–352 (2012), §Rectangular tiles L645–683 (the sole remaining open case $p_1 = q_2 = 1$, $p_2 \ge 2$, $q_1 \ge 3$ of the two-rectangular-tile classification).

---

## 1. Notation and Exact Equivalence of Formulations

For integers $a, b, h, v \ge 1$, let $R_{a \times b} = \{0, \dots, a-1\} \times \{0, \dots, b-1\}$ denote the rectangle with **$a$ columns** (indexed $i \in \{0, \dots, a-1\}$, left to right) and **$b$ rows** (indexed $j \in \{0, \dots, b-1\}$, top to bottom), and let $T_{a \times b} = \mathbb{Z}_a \times \mathbb{Z}_b$ denote the corresponding torus. Cell $(i, j)$ lies in column $i$ and row $j$.

A **horizontal bar** of length $h$ starting at $(i, j)$ is the set of $h$ distinct cells
$$H(i, j) = \{(i + u, j) : 0 \le u \le h - 1\}$$
(indices taken literally in $\{0, \dots, a-1\}$ on $R_{a \times b}$, or modulo $a$ on $T_{a \times b}$, requiring $h \le a$ for the $h$ cells to be distinct). A **vertical bar** of height $v$ starting at $(i, j)$ is the set of $v$ distinct cells
$$V(i, j) = \{(i, j + t) : 0 \le t \le v - 1\}$$
(indices taken literally in $\{0, \dots, b-1\}$ on $R_{a \times b}$, or modulo $b$ on $T_{a \times b}$, requiring $v \le b$ for the $v$ cells to be distinct).

A **tiling** $\mathcal{T}$ of $R_{a \times b}$ (respectively $T_{a \times b}$) with $\{R_{h \times 1}, R_{1 \times v}\}$ is a partition of all $ab$ cells into horizontal bars of length $h$ and vertical bars of height $v$. Its **2-vector projections** (`cs/9903020v3`, `bars02.tex` L185–189) are $(\mathbf{m}, \mathbf{n}) \in \mathbb{N}^a \times \mathbb{N}^b$, where
$$m_i := |\{j : V(i, j) \in \mathcal{T}\}| \quad (0 \le i < a), \qquad n_j := |\{i : H(i, j) \in \mathcal{T}\}| \quad (0 \le j < b).$$
Its **tile-start counts** are
$$c_i := |\{j : H(i, j) \in \mathcal{T}\}| \quad (0 \le i < a), \qquad d_j := |\{i : V(i, j) \in \mathcal{T}\}| \quad (0 \le j < b).$$
In the 4-vector formulation of `0904.3169v1` (`nphard3Gutter.tex` L613–626) with $T_1 = 1 \times h$ (horizontal) and $T_2 = v \times 1$ (vertical), the four projection vectors are $(r^1, s^1, r^2, s^2) = (\mathbf{n}, \mathbf{c}, \mathbf{d}, \mathbf{m})$ (up to 0-based vs. 1-based indexing).

### Lemma 1 (Unique Start-Counts and Realization-Independent Separation on $R_{a \times b}$)
*Let $a, b, h, v \ge 1$ and $(\mathbf{m}, \mathbf{n}) \in \mathbb{N}^a \times \mathbb{N}^b$. In every tiling $\mathcal{T}$ of $R_{a \times b}$ with projections $(\mathbf{m}, \mathbf{n})$, the start-count vectors $\mathbf{c} = (c_0, \dots, c_{a-1})$ and $\mathbf{d} = (d_0, \dots, d_{b-1})$ are uniquely determined by $(\mathbf{m}, \mathbf{n})$ via the linear recurrences (taking $c_i = 0$ for $i < 0$ and $d_j = 0$ for $j < 0$):*
$$c_i = b - v m_i - \sum_{u=1}^{h-1} c_{i-u} \quad (0 \le i < a), \qquad d_j = a - h n_j - \sum_{t=1}^{v-1} d_{j-t} \quad (0 \le j < b).$$
*In particular, on $R_{a \times b}$, the 2-vector problem of `cs/9903020v3` and the 4-vector problem of `0904.3169v1` for $\{1 \times h, v \times 1\}$ are identical (linear-time equivalent), and no horizontal bar crosses between columns $i$ and $i+1$ if and only if $c_{i-h+2} + \dots + c_i = 0$ (and symmetrically, no vertical bar crosses between rows $j$ and $j+1$ if and only if $d_{j-v+2} + \dots + d_j = 0$).*

**Proof.** Every cell in column $i$ is covered either by one of the $m_i$ vertical bars in column $i$ ($v m_i$ cells in total) or by a horizontal bar starting in some column $i - u$ with $0 \le u \le h - 1$ (accounting for $\sum_{u=0}^{h-1} c_{i-u}$ cells, with $c_k = 0$ for $k < 0$). Solving for $c_i$ gives the first recurrence, which determines $c_0, c_1, \dots, c_{a-1}$ uniquely by induction on $i$. The exact symmetric count in row $j$ yields the recurrence for $d_j$. A horizontal bar covers both $(i, j)$ and $(i+1, j)$ if and only if it starts in some column $k \in \{i - h + 2, \dots, i\}$, so zero bars cross between columns $i$ and $i+1$ iff $\sum_{k=i-h+2}^i c_k = 0$ (as $c_k \ge 0$). The row separation statement is symmetric. $\square$

---

## 2. Theorem 1: $\mathsf{NP}$-Completeness on Rectangles for Every Fixed $(h, v)$ with $\max(h, v) \ge 3$ and $\min(h, v) \ge 2$

### Theorem 1
*For every fixed pair of integers $(h, v)$ with $h \ge 3$ and $v \ge 2$ (and symmetrically, $h \ge 2$ and $v \ge 3$), the decision problem for $\{R_{h \times 1}, R_{1 \times v}\}$-tiling tomography on rectangles $R_{a \times b}$ is $\mathsf{NP}$-complete (under both the 2-vector input $(\mathbf{m}, \mathbf{n})$ of `cs/9903020v3` and the 4-vector input $(r^1, s^1, r^2, s^2)$ of `0904.3169v1`).*

### 2.1. The Universal $(2h+1) \times 2v$ Block Gadget

Fix any integers $h \ge 3$ and $v \ge 2$. Let $\mathcal{B}_{h, v}$ denote the set of all valid $\{R_{h \times 1}, R_{1 \times v}\}$-tilings of the constant-size block
$$R_{(2h+1) \times 2v} = \{0, 1, \dots, 2h\} \times \{0, 1, \dots, 2v - 1\}$$
(having $2h + 1$ columns and $2v$ rows). Define three horizontal bar column-intervals of length $h$:
$$H_L := [0, h - 1], \qquad H_M := [2, h + 1], \qquad H_R := [h + 1, 2h],$$
and three vertical bar row-intervals of height $v$:
$$V_0 := [0, v - 1], \qquad V_1 := [1, v], \qquad V_v := [v, 2v - 1].$$

Check all boundary and overlap relations using $h \ge 3$ and $v \ge 2$:
- Since $h \ge 3$: $0 < 2 \le h - 1 < h < h + 1 < 2h$. Hence $H_L, H_M, H_R \subseteq [0, 2h]$ each have length $h$, $H_L \cap H_M = [2, h-1] \ne \emptyset$, $H_M \cap H_R = \{h + 1\} \ne \emptyset$, and $H_L \cap H_R = \emptyset$. Moreover, column $0$ belongs only to $H_L$, column $h$ belongs only to $H_M$, and column $2h$ belongs only to $H_R$.
- Since $v \ge 2$: $0 < 1 \le v - 1 < v < 2v - 1$. Hence $V_0, V_1, V_v \subseteq [0, 2v - 1]$ each have height $v$, $V_0 \cap V_1 = [1, v - 1] \ne \emptyset$, $V_1 \cap V_v = \{v\} \ne \emptyset$, and $V_0 \cap V_v = \emptyset$.

Define three explicit block tilings $\bar{M}^R, \bar{M}^Y, \bar{M}^G \in \mathcal{B}_{h, v}$:

1. **$\bar{M}^R$ (Red):**
   - Horizontal bars: $H_M = [2, h + 1]$ in **every** row $j \in \{0, 1, \dots, 2v - 1\}$.
   - Vertical bars: $V_0$ and $V_v$ in every column $i \notin [2, h + 1]$.
   - Projections:
     - $n_j(\bar{M}^R) = 1$ for all $0 \le j \le 2v - 1$;
     - $m_i(\bar{M}^R) = 0$ for $i \in [2, h+1]$, and $m_i(\bar{M}^R) = 2$ for $i \notin [2, h+1]$;
     - $c_2(\bar{M}^R) = 2v$ and $c_i(\bar{M}^R) = 0$ for $i \ne 2$;
     - $d_0(\bar{M}^R) = d_v(\bar{M}^R) = h + 1$ and $d_j(\bar{M}^R) = 0$ for $j \notin \{0, v\}$.

2. **$\bar{M}^Y$ (Yellow):**
   - Horizontal bars: $H_M = [2, h + 1]$ in rows $j \in \{0\} \cup \{v + 1, \dots, 2v - 1\}$ (note $\{v+1, \dots, 2v-1\}$ has $v - 1 \ge 1$ rows since $v \ge 2$).
   - Vertical bars: $V_1 = [1, v]$ in every column $i \in [2, h + 1]$; $V_0$ and $V_v$ in every column $i \notin [2, h + 1]$.
   - Projections:
     - $n_j(\bar{M}^Y) = 1$ for $j \in \{0\} \cup \{v+1, \dots, 2v-1\}$, and $n_j(\bar{M}^Y) = 0$ for $j \in [1, v]$;
     - $m_i(\bar{M}^Y) = 1$ for $i \in [2, h+1]$, and $m_i(\bar{M}^Y) = 2$ for $i \notin [2, h+1]$;
     - $c_2(\bar{M}^Y) = v$ and $c_i(\bar{M}^Y) = 0$ for $i \ne 2$;
     - $d_0(\bar{M}^Y) = d_v(\bar{M}^Y) = h + 1$, $d_1(\bar{M}^Y) = h$, and $d_j(\bar{M}^Y) = 0$ for $j \notin \{0, 1, v\}$.

3. **$\bar{M}^G$ (Green):**
   - Horizontal bars: **both** $H_L = [0, h - 1]$ and $H_R = [h + 1, 2h]$ in rows $j \in \{0\} \cup \{v + 1, \dots, 2v - 1\}$.
   - Vertical bars: $V_0$ and $V_v$ in center column $i = h$; $V_1 = [1, v]$ in every column $i \in \{0, \dots, 2h\} \setminus \{h\}$.
   - Projections:
     - $n_j(\bar{M}^G) = 2$ for $j \in \{0\} \cup \{v+1, \dots, 2v-1\}$, and $n_j(\bar{M}^G) = 0$ for $j \in [1, v]$;
     - $m_h(\bar{M}^G) = 2$, and $m_i(\bar{M}^G) = 1$ for $i \ne h$;
     - $c_0(\bar{M}^G) = c_{h+1}(\bar{M}^G) = v$ and $c_i(\bar{M}^G) = 0$ for $i \notin \{0, h+1\}$;
     - $d_0(\bar{M}^G) = d_v(\bar{M}^G) = 1$, $d_1(\bar{M}^G) = 2h$, and $d_j(\bar{M}^G) = 0$ for $j \notin \{0, 1, v\}$.

Each of $\bar{M}^R, \bar{M}^Y, \bar{M}^G$ is visibly a disjoint partition of $R_{(2h+1) \times 2v}$ into horizontal bars of length $h$ and vertical bars of height $v$. Note the two-coordinate summaries:

| Tiling $B$ | $(n_v(B), \, n_{2v-1}(B))$ | $(m_0(B), \, m_h(B))$ | $\Psi(B) = n_v - n_{2v-1} + m_h$ |
|---|---|---|---|
| $\bar{M}^R$ | $(1, \, 1)$ | $(2, \, 0)$ | $1 - 1 + 0 = 0$ |
| $\bar{M}^Y$ | $(0, \, 1)$ | $(2, \, 1)$ | $0 - 1 + 1 = 0$ |
| $\bar{M}^G$ | $(0, \, 2)$ | $(1, \, 2)$ | $0 - 2 + 2 = 0$ |

### Lemma 2 (Universal 3-Term Supporting Hyperplane Lemma)
*Let $h \ge 3$ and $v \ge 2$, and let $B \in \mathcal{B}_{h, v}$ be any valid tiling of $R_{(2h+1) \times 2v}$ satisfying:*
- **(S1)** *$c_i(B) = 0$ for all $i \in \{0, \dots, 2h\} \setminus \{0, 2, h + 1\}$, and*
- **(S2)** *$d_j(B) = 0$ for all $j \in \{0, \dots, 2v - 1\} \setminus \{0, 1, v\}$.*

*Then the linear functional*
$$\Psi(B) := n_v(B) - n_{2v-1}(B) + m_h(B)$$
*satisfies $\Psi(B) \ge 0$, with equality $\Psi(B) = 0$ **if and only if** $B \in \{\bar{M}^R, \bar{M}^Y, \bar{M}^G\}$.*

**Proof.** By **(S2)**, every vertical bar in any column $i$ of $B$ must belong to $\{V_0, V_1, V_v\}$. Because $V_0 \cap V_1 \ne \emptyset$, $V_1 \cap V_v \ne \emptyset$, and $V_0 \cap V_v = \emptyset$, the set of vertical bars in column $i$ must be one of exactly **five** pairwise-disjoint subsets: $\emptyset$, $\{V_0, V_v\}$, $\{V_1\}$, $\{V_0\}$, or $\{V_v\}$. Accordingly, the horizontal-cell indicator vector $w = (w_0, \dots, w_{2v-1}) \in \{0, 1\}^{2v}$ of column $i$ (where $w_j = 1$ iff cell $(i, j)$ is covered by a horizontal bar) belongs to the 5-element set $\mathcal{P} = \{\mathbf{0}, \mathbf{1}, \mathbf{u}_1, \mathbf{u}_0, \mathbf{u}_v\}$ listed below (with $m(w)$ denoting the number of vertical bars in that column):

| Profile $w \in \mathcal{P}$ | Vertical bars | $m(w)$ | $w_0$ | $w_v$ | $w_{2v-1}$ | $w_v - w_{2v-1}$ |
|---|---|---:|---:|---:|---:|---:|
| $\mathbf{1}$ | $\emptyset$ | $0$ | $1$ | $1$ | $1$ | $0$ |
| $\mathbf{0}$ | $\{V_0, V_v\}$ | $2$ | $0$ | $0$ | $0$ | $0$ |
| $\mathbf{u}_1$ | $\{V_1\}$ | $1$ | $1$ | $0$ | $1$ | $-1$ |
| $\mathbf{u}_0$ | $\{V_0\}$ | $1$ | $0$ | $1$ | $1$ | $0$ |
| $\mathbf{u}_v$ | $\{V_v\}$ | $1$ | $1$ | $0$ | $0$ | $0$ |

In particular, note two immediate facts from this table:
- **(F1)** For every $w \in \mathcal{P}$, we have $w_v - w_{2v-1} \ge -1$, with $w_v - w_{2v-1} = -1$ **if and only if** $w = \mathbf{u}_1$ (and $w_v - w_{2v-1} = 0$ for all four other profiles).
- **(F2)** The unique profile $w \in \mathcal{P}$ with $w_0 = w_{2v-1} = 0$ is $w = \mathbf{0}$.

By **(S1)**, every horizontal bar in row $j$ is one of $H_L, H_M, H_R$; let $x_j, y_j, z_j \in \{0, 1\}$ indicate the presence of $H_L, H_M, H_R$ in row $j$, respectively. Since $H_L \cap H_M \ne \emptyset$ and $H_M \cap H_R \ne \emptyset$, we have
$$x_j + y_j \le 1 \qquad \text{and} \qquad y_j + z_j \le 1 \qquad \text{for every } j \in \{0, \dots, 2v - 1\}.$$
Because column $0$ is covered only by $H_L$, column $h$ only by $H_M$, and column $2h$ only by $H_R$, the vectors $x = (x_0, \dots, x_{2v-1})$, $y = (y_0, \dots, y_{2v-1})$, and $z = (z_0, \dots, z_{2v-1})$ are precisely the horizontal-cell indicators of columns $0$, $h$, and $2h$, respectively. Therefore $x, y, z \in \mathcal{P}$, $m_h(B) = m(y)$, and $n_j(B) = x_j + y_j + z_j$ for all $j$, yielding
$$\Psi(B) = (x_v - x_{2v-1}) + (z_v - z_{2v-1}) + \bigl(y_v - y_{2v-1} + m(y)\bigr).$$
Moreover, since each vertical run in a column of height $2v$ is tiled uniquely (a full $2v$-column must be $\{V_0, V_v\}$, and a $v$-run is a single vertical bar), the triple $(x, y, z)$ uniquely determines the entire block tiling $B$. We check all five possibilities for $y \in \mathcal{P}$:

1. **$y = \mathbf{1}$:** Then $y_j = 1$ for all $j$, forcing $x_j = z_j = 0$ for all $j$, so $x = z = \mathbf{0}$. Hence $B = \bar{M}^R$ and $\Psi(B) = 0$.
2. **$y = \mathbf{u}_1$:** Then $y_0 = y_{2v-1} = 1$, forcing $x_0 = x_{2v-1} = 0$ and $z_0 = z_{2v-1} = 0$. By **(F2)**, $x = z = \mathbf{0}$. Hence $B = \bar{M}^Y$ and $\Psi(B) = 0$.
3. **$y = \mathbf{u}_0$:** Then $y_v = 1$, $y_{2v-1} = 1$, and $m(y) = 1$. Since $y_{2v-1} = 1$, we have $x_{2v-1} = z_{2v-1} = 0$, so $x_v - x_{2v-1} = x_v \ge 0$ and $z_v - z_{2v-1} = z_v \ge 0$. Hence $\Psi(B) = x_v + z_v + (1 - 1 + 1) \ge 1 > 0$.
4. **$y = \mathbf{u}_v$:** Then $y_0 = 1$, $y_v = y_{2v-1} = 0$, and $m(y) = 1$. Since $y_0 = 1$, we have $x_0 = z_0 = 0$, so $x \ne \mathbf{u}_1$ and $z \ne \mathbf{u}_1$ (as $(\mathbf{u}_1)_0 = 1$). By **(F1)**, $x_v - x_{2v-1} = 0$ and $z_v - z_{2v-1} = 0$. Hence $\Psi(B) = 0 + 0 + (0 - 0 + 1) = 1 > 0$.
5. **$y = \mathbf{0}$:** Then $y_v = y_{2v-1} = 0$ and $m(y) = 2$. By **(F1)**, $x_v - x_{2v-1} \ge -1$ and $z_v - z_{2v-1} \ge -1$, so $\Psi(B) \ge (-1) + (-1) + 2 = 0$, with equality if and only if $x = \mathbf{u}_1$ and $z = \mathbf{u}_1$, i.e., $B = \bar{M}^G$.

In all five cases $\Psi(B) \ge 0$, with equality if and only if $B \in \{\bar{M}^R, \bar{M}^Y, \bar{M}^G\}$. $\square$

### 2.2. Proof of Theorem 1

**Membership in $\mathsf{NP}$.** Given $(\mathbf{m}, \mathbf{n}) \in \mathbb{N}^a \times \mathbb{N}^b$ (or $(r^1, s^1, r^2, s^2)$), the input length is at least $a + b$, so the grid size $ab \le (a + b)^2$ is polynomial in the input size (even under binary encoding of the entries). A tiling $\mathcal{T}$ consists of at most $ab$ bars, whose disjoint coverage of $R_{a \times b}$ and projections $(\mathbf{m}, \mathbf{n})$ (and $(r^1, s^1, r^2, s^2)$) are verifiable in $O(ab)$ time.

**$\mathsf{NP}$-hardness.** By row-column transposition $(a, b, h, v, \mathbf{m}, \mathbf{n}) \leftrightarrow (b, a, v, h, \mathbf{n}, \mathbf{m})$, it suffices to treat the case $h \ge 3$ and $v \ge 2$. We reduce from the **3-Color Tomography Problem** with color set $\mathcal{C} = \{R, Y, G\}$, proved $\mathsf{NP}$-complete by Dürr, Guíñez, and Matamala (`arXiv:0904.3169v1` Theorem 1 / *SIDMA* **26**(1):330–352, 2012): given $P, Q \ge 1$ and nonnegative integer vectors $\rho^c \in \mathbb{N}^P$, $\sigma^c \in \mathbb{N}^Q$ ($c \in \{R, Y, G\}$) satisfying
$$\sum_{c \in \mathcal{C}} \rho^c_x = Q \quad (0 \le x < P), \qquad \sum_{c \in \mathcal{C}} \sigma^c_y = P \quad (0 \le y < Q), \qquad \sum_{x=0}^{P-1} \rho^c_x = \sum_{y=0}^{Q-1} \sigma^c_y \quad (c \in \mathcal{C}),$$
decide whether there exists $M^* \in \{R, Y, G\}^{P \times Q}$ with $|\{y : M^*_{x,y} = c\}| = \rho^c_x$ and $|\{x : M^*_{x,y} = c\}| = \sigma^c_y$ for all $x, y, c$.

Construct the rectangle instance on $R_{a \times b}$ with $a := Q(2h + 1)$ columns and $b := P(2v)$ rows, and projections $(\mathbf{m}, \mathbf{n}) \in \mathbb{N}^a \times \mathbb{N}^b$ defined for $0 \le y < Q$, $0 \le i \le 2h$, $0 \le x < P$, $0 \le j \le 2v - 1$ by:
$$m_{y(2h+1) + i} := \sum_{c \in \mathcal{C}} \sigma^c_y \, m_i(\bar{M}^c), \qquad n_{x(2v) + j} := \sum_{c \in \mathcal{C}} \rho^c_x \, n_j(\bar{M}^c).$$
(For the 4-vector input of `0904.3169v1`, set $r^1 = \mathbf{n}$, $s^2 = \mathbf{m}$, $s^1_{y(2h+1)+i} = \sum_c \sigma^c_y c_i(\bar{M}^c)$, and $r^2_{x(2v)+j} = \sum_c \rho^c_x d_j(\bar{M}^c)$.) Since $h, v$ are fixed constants (and even if $h, v$ are part of the input, $a, b = O(Q h + P v)$), the reduction runs in $O(PQ(h + v))$ time.

- **($\implies$) Completeness:** Given a valid 3-coloring $M^* \in \{R, Y, G\}^{P \times Q}$, tile each $(2h+1) \times 2v$ block $\{y(2h+1), \dots, y(2h+1)+2h\} \times \{x(2v), \dots, x(2v)+2v-1\}$ with a copy of $\bar{M}^{M^*_{x,y}}$. The resulting union is a valid tiling of $R_{a \times b}$ with exact projections $(\mathbf{m}, \mathbf{n})$ (and $(r^1, s^1, r^2, s^2)$).

- **($\Longleftarrow$) Soundness:** Let $\mathcal{T}$ be any valid tiling of $R_{a \times b}$ with projections $(\mathbf{m}, \mathbf{n})$.
  1. *Forced start-counts and block separation:* Define $c^*_{y(2h+1)+i} := \sum_{c \in \mathcal{C}} \sigma^c_y c_i(\bar{M}^c)$ for $0 \le y < Q$ and $0 \le i \le 2h$ (and $c^*_I = 0$ for $I < 0$). Because each $\bar{M}^c$ is a valid tiling of $R_{(2h+1) \times 2v}$, it satisfies $c_i(\bar{M}^c) = 0$ for $i \in \{h+2, \dots, 2h\}$ (the last $h - 1$ columns of the block) and $c_i(\bar{M}^c) = 2v - v m_i(\bar{M}^c) - \sum_{u=1}^{h-1} c_{i-u}(\bar{M}^c)$ for $0 \le i \le 2h$ (with $c_k(\bar{M}^c) = 0$ for $k < 0$). Multiplying by $\sigma^c_y$ and summing over $c \in \mathcal{C}$ (using $\sum_c \sigma^c_y = P$, so $P \cdot 2v = b$, and noting that for $i < h - 1$ the trailing $h - 1$ entries of block $y - 1$ are zero) shows that $c^*$ satisfies the exact column recurrence of Lemma 1 on all of $R_{a \times b}$. By uniqueness in Lemma 1, the actual horizontal start-counts of $\mathcal{T}$ satisfy $c_{y(2h+1)+i}(\mathcal{T}) = c^*_{y(2h+1)+i}$ for all $y, i$.
     In particular, $c_{y(2h+1)+i}(\mathcal{T}) = 0$ for all $i \in \{0, \dots, 2h\} \setminus \{0, 2, h+1\}$. Since $\{h+2, \dots, 2h\}$ is disjoint from $\{0, 2, h+1\}$, no horizontal bar crosses any block boundary between columns $y(2h+1) - 1$ and $y(2h+1)$.
     By exact symmetry (using $\sum_c \rho^c_x = Q$, so $Q(2h+1) = a$, and $d_j(\bar{M}^c) = 0$ for $j \notin \{0, 1, v\}$), the vertical start-counts satisfy $d_{x(2v)+j}(\mathcal{T}) = \sum_{c \in \mathcal{C}} \rho^c_x d_j(\bar{M}^c)$ for all $x, j$, so $d_{x(2v)+j}(\mathcal{T}) = 0$ for all $j \in \{0, \dots, 2v-1\} \setminus \{0, 1, v\}$, and no vertical bar crosses any block boundary between rows $x(2v) - 1$ and $x(2v)$.
     Consequently, $\mathcal{T}$ decomposes into $PQ$ independent valid block tilings $B_{x, y} \in \mathcal{B}_{h, v}$ ($0 \le x < P, 0 \le y < Q$). Because start-counts are nonnegative and sum to zero across each block column $y$ for $i \notin \{0, 2, h+1\}$ and across each block row $x$ for $j \notin \{0, 1, v\}$, **every** block $B_{x, y}$ satisfies **(S1)** and **(S2)** of Lemma 2!

  2. *Global sum of $\Psi(B_{x, y})$:* Let $N_c := \sum_{x=0}^{P-1} \rho^c_x = \sum_{y=0}^{Q-1} \sigma^c_y$ for each $c \in \mathcal{C}$. Summing $\Psi(B_{x, y}) = n_v(B_{x, y}) - n_{2v-1}(B_{x, y}) + m_h(B_{x, y})$ over all $(x, y) \in \{0, \dots, P-1\} \times \{0, \dots, Q-1\}$ gives:
     $$\begin{aligned}
     \sum_{x=0}^{P-1} \sum_{y=0}^{Q-1} \Psi(B_{x, y})
     &= \sum_{x=0}^{P-1} \bigl(n_{x(2v)+v} - n_{x(2v)+2v-1}\bigr) + \sum_{y=0}^{Q-1} m_{y(2h+1)+h} \\
     &= \sum_{c \in \mathcal{C}} \left(\sum_{x=0}^{P-1} \rho^c_x\right) \bigl(n_v(\bar{M}^c) - n_{2v-1}(\bar{M}^c)\bigr) + \sum_{c \in \mathcal{C}} \left(\sum_{y=0}^{Q-1} \sigma^c_y\right) m_h(\bar{M}^c) \\
     &= \sum_{c \in \mathcal{C}} N_c \, \Psi(\bar{M}^c) = 0.
     \end{aligned}$$
     Since $\Psi(B_{x, y}) \ge 0$ for every $(x, y)$ by Lemma 2, we must have $\Psi(B_{x, y}) = 0$ for every $(x, y)$, and therefore $B_{x, y} \in \{\bar{M}^R, \bar{M}^Y, \bar{M}^G\}$ for every $(x, y)$.

  3. *Exact color recovery:* Define $M^* \in \{R, Y, G\}^{P \times Q}$ by setting $M^*_{x, y} = c$ where $B_{x, y} = \bar{M}^c$.
     - Fix any row $x \in \{0, \dots, P-1\}$ and let $a_c := |\{y : M^*_{x, y} = c\}|$. Then $a_R + a_Y + a_G = Q$, while
       $$a_R = n_{x(2v)+v} = \rho^R_x \cdot 1 + \rho^Y_x \cdot 0 + \rho^G_x \cdot 0 = \rho^R_x,$$
       $$Q + a_G = a_R + a_Y + 2 a_G = n_{x(2v)+2v-1} = \rho^R_x + \rho^Y_x + 2 \rho^G_x = Q + \rho^G_x \implies a_G = \rho^G_x,$$
       and hence $a_Y = Q - a_R - a_G = \rho^Y_x$.
     - Fix any column $y \in \{0, \dots, Q-1\}$ and let $b_c := |\{x : M^*_{x, y} = c\}|$. Then $b_R + b_Y + b_G = P$, while
       $$2P - b_G = 2 b_R + 2 b_Y + b_G = m_{y(2h+1)+0} = 2 \sigma^R_y + 2 \sigma^Y_y + \sigma^G_y = 2P - \sigma^G_y \implies b_G = \sigma^G_y,$$
       $$b_Y + 2 b_G = m_{y(2h+1)+h} = \sigma^Y_y + 2 \sigma^G_y \implies b_Y = \sigma^Y_y,$$
       and hence $b_R = P - b_Y - b_G = \sigma^R_y$.

     Thus $M^*$ solves the 3-Color Tomography instance. This completes the proof of Theorem 1. $\square$

### Corollary 1 (Complete Two-Rectangular-Tile Dichotomy for `0904.3169v1` §Rectangular tiles)
*Let $T_1 = p_1 \times q_1$ and $T_2 = p_2 \times q_2$ be two rectangular tiles with $\gcd(p_1, p_2) = \gcd(q_1, q_2) = 1$ (without loss of generality by scaling as in `0904.3169v1` L653–660). Up to swapping $T_1 \leftrightarrow T_2$ and row-column transposition, $\{T_1, T_2\}$-tiling tomography on rectangles is:*
- *in $\mathsf{P}$ if $p_1 = p_2 = 1$ (`0904.3169v1` Theorem `alg` / `cs/9903020v3` §4) or $(p_1, q_1, p_2, q_2) = (1, 2, 2, 1)$ (dominoes, Thiant 2006);*
- *$\mathsf{NP}$-complete in every other case: when $p_1, q_1 \ge 2$ (`0904.3169v1` Theorem `tiling-np-hard`) AND when $p_1 = q_2 = 1$, $p_2 \ge 2$, $q_1 \ge 3$ (Theorem 1 above).*

*In particular, Dürr's conjecture (`0904.3169v1` L673) holds, Guíñez and Matamala's $\mathsf{P}$ conjecture (L674–676) is false unless $\mathsf{P} = \mathsf{NP}$, and the general rectangle bar-tiling problem of `cs/9903020v3` Table L150 is $\mathsf{NP}$-complete.*

---

## 3. Theorem 2: $\mathsf{NP}$-Completeness on the Torus $T_{a \times b}$ (`cs/9903020v3` Table L150)

### Lemma 3 (1-Column $\times$ $v$-Row Wall Embedding from $R_{a' \times b'}$ to $T_{a \times b}$)
*Let $a', b', h, v \ge 1$ satisfy $h \mid a'$ and $v \mid b'$, and let $(\mathbf{m}', \mathbf{n}') \in \mathbb{N}^{a'} \times \mathbb{N}^{b'}$. Set $a := a' + 1$ and $b := b' + v$, and define $(\mathbf{m}, \mathbf{n}) \in \mathbb{N}^a \times \mathbb{N}^b$ by*
$$m_i := \begin{cases} m'_i & (0 \le i < a'), \\ b / v & (i = a'), \end{cases} \qquad n_j := \begin{cases} n'_j & (0 \le j < b'), \\ a' / h & (b' \le j < b' + v). \end{cases}$$
*Then the torus $T_{a \times b}$ admits an $(\mathbf{m}, \mathbf{n})$-tiling with $\{R_{h \times 1}, R_{1 \times v}\}$ if and only if the rectangle $R_{a' \times b'}$ admits an $(\mathbf{m}', \mathbf{n}')$-tiling with $\{R_{h \times 1}, R_{1 \times v}\}$.*

**Proof.** Note that $b / v = b' / v + 1 \in \mathbb{Z}_{\ge 2}$ (so $v \le b$) and $a' / h \in \mathbb{Z}_{\ge 1}$ (so $h \le a' < a$).
- **($\implies$)** Given a valid tiling of $R_{a' \times b'}$ with $(\mathbf{m}', \mathbf{n}')$, place it on $\{0, \dots, a'-1\} \times \{0, \dots, b'-1\} \subset T_{a \times b}$; tile the entire wall column $\{a'\} \times \{0, \dots, b-1\}$ with $b/v$ disjoint vertical bars $V(a', k v)$ ($0 \le k < b/v$); and tile each wall row segment $\{0, \dots, a'-1\} \times \{j\}$ ($b' \le j < b$) with $a'/h$ disjoint horizontal bars $H(k h, j)$ ($0 \le k < a'/h$). These three regions partition $T_{a \times b}$ disjointly and have exact projections $(\mathbf{m}, \mathbf{n})$.
- **($\Longleftarrow$)** Given any valid tiling $\mathcal{T}$ of $T_{a \times b}$ with projections $(\mathbf{m}, \mathbf{n})$, column $a'$ contains $m_{a'} = b / v$ disjoint vertical bars, covering $v (b / v) = b$ cells — i.e., **all** $b$ cells of column $a'$. Hence no horizontal bar in $\mathcal{T}$ intersects column $a'$, so every horizontal bar lies strictly inside $\{0, \dots, a'-1\}$ (no horizontal bar wraps past column $a'$). Now fix any wall row $j \in \{b', \dots, b' + v - 1\}$. It contains $n_j = a'/h$ disjoint horizontal bars, covering $h(a'/h) = a'$ cells, all of which must lie in $\{0, \dots, a'-1\} \times \{j\}$. Since that segment has only $a'$ cells, every cell of $\{0, \dots, a'-1\} \times \{b', \dots, b'+v-1\}$ is covered by a horizontal bar. Therefore no vertical bar in any column $i \in \{0, \dots, a'-1\}$ intersects rows $\{b', \dots, b'+v-1\}$, so every such vertical bar lies strictly inside $\{0, \dots, b'-1\}$ (no vertical bar wraps past rows $\{b', \dots, b'+v-1\}$). Restricting $\mathcal{T}$ to $\{0, \dots, a'-1\} \times \{0, \dots, b'-1\}$ yields a valid tiling of $R_{a' \times b'}$ with exact projections $(\mathbf{m}', \mathbf{n}')$. $\square$

### Theorem 2
*For every fixed pair $(h, v)$ with $\max(h, v) \ge 3$ and $\min(h, v) \ge 2$, $\{R_{h \times 1}, R_{1 \times v}\}$-tiling tomography on the torus $T_{a \times b}$ is $\mathsf{NP}$-complete. In particular, the general torus bar-tiling problem of `cs/9903020v3` Table L150 is $\mathsf{NP}$-complete.*

**Proof.** Membership in $\mathsf{NP}$ is identical to Theorem 1 (grid size $ab \le (a+b)^2$). By transpose symmetry, assume $h \ge 3, v \ge 2$. Given any $P \times Q$ instance $(\rho, \sigma)$ of 3-Color Tomography, let $q := (-Q) \bmod h \in \{0, \dots, h-1\}$ and $Q' := Q + q$ (so $h \mid Q'$). Form the $P \times Q'$ instance $(\rho', \sigma')$ by appending $q$ all-$R$ columns: $\rho'^R_x = \rho^R_x + q$, $\rho'^Y_x = \rho^Y_x$, $\rho'^G_x = \rho^G_x$; $\sigma'^c_y = \sigma^c_y$ for $y < Q$, and $(\sigma'^R_y, \sigma'^Y_y, \sigma'^G_y) = (P, 0, 0)$ for $Q \le y < Q'$. Clearly $(\rho', \sigma')$ is feasible iff $(\rho, \sigma)$ is feasible (any solution to $(\rho', \sigma')$ must color every cell in columns $Q, \dots, Q'-1$ with $R$). Applying the reduction of Theorem 1 to $(\rho', \sigma')$ produces an equivalent rectangle instance on $R_{a' \times b'}$ with $a' = Q'(2h+1)$ (divisible by $h$) and $b' = P(2v)$ (divisible by $v$). Applying Lemma 3 yields an equivalent torus instance on $T_{(a'+1) \times (b'+v)}$ in $O(P Q'(h + v))$ time. $\square$

---

## 4. Theorem 3: Exact Characterization and Polynomial-Time Algorithm for Uniform $\mathbf{m}$ on the Torus $T_{a \times b}$ (`cs/9903020v3` Table L151)

### Theorem 3
*Let $a, b, h, v \ge 1$, let $\mathbf{m} = (m, \dots, m) \in \mathbb{N}^a$ be uniform, and let $\mathbf{n} = (n_0, \dots, n_{b-1}) \in \mathbb{N}^b$ be arbitrary. Define $r_j := a - h n_j$ for $j \in \{0, \dots, b-1\}$.*
1. *If $m = 0$, then $T_{a \times b}$ is $(\mathbf{m}, \mathbf{n})$-tillable if and only if $h n_j = a$ for all $j \in \{0, \dots, b-1\}$.*
2. *If $m \ge 1$, let $g := \gcd(b, v)$, $q := b / g$, and $p := v / g$. Define for each $c \in \{0, \dots, g-1\}$ and $0 \le t \le q$:*
   $$\Delta_{c, 0} := 0, \qquad \Delta_{c, t} := \sum_{s=1}^{t} \bigl(r_{(c + s v) \bmod b} - r_{(c + s v - 1) \bmod b}\bigr), \qquad L_c := \max_{0 \le t < q} (-\Delta_{c, t}),$$
   *and for each $u \in \{0, \dots, b-1\}$, let $t(u) \in \{0, \dots, q-1\}$ be the unique index with $(u \bmod g) + t(u) v \equiv u \pmod b$. Then $T_{a \times b}$ is $(\mathbf{m}, \mathbf{n})$-tillable if and only if ALL three conditions hold:*
   - **(C1)** *$0 \le r_j \le a$ for all $j \in \{0, \dots, b-1\}$;*
   - **(C2)** *$\sum_{u \equiv c \pmod g} r_u = a p m$ for every $c \in \{0, \dots, g-1\}$;*
   - **(C3)** *$\sum_{c=0}^{g-1} L_c \le T$, where (given (C1)–(C2), which automatically force $v \le v m \le b$ so that $r_{v-1}$ and $t(u)$ for $0 \le u < v$ are well-defined) $T := \frac{1}{p}\!\left(r_{v-1} - \sum_{u=0}^{v-1} \Delta_{u \bmod g, \, t(u)}\right)$ is automatically an integer.*

*Moreover, deciding tillability takes $O(a + b)$ integer arithmetic operations, and whenever tillable, an explicit tiling of $T_{a \times b}$ with projections $(\mathbf{m}, \mathbf{n})$ is constructed in $O(ab)$ time. (By transpose symmetry, the identical characterization and complexity hold when $\mathbf{n}$ is uniform and $\mathbf{m}$ is arbitrary.)*

### Proof of Theorem 3

Case 1 ($m = 0$) is immediate: with zero vertical bars, every row $j \in \mathbb{Z}_b$ must be partitioned into $n_j$ disjoint horizontal bars of length $h$, which is possible iff $h n_j = a$ (forcing $h \le a$ since $a \ge 1$), tiled by $H(k h, j)$ for $0 \le k < n_j$.

Assume now that $m \ge 1$.

**Step 1: Necessity of the cyclic $v$-window system $(\star)$.**
Suppose $\mathcal{T}$ is a valid $(\mathbf{m}, \mathbf{n})$-tiling of $T_{a \times b}$. Since $m \ge 1$, each column contains $m$ disjoint vertical bars of height $v$, so $v \le v m \le b$. For each row $j \in \mathbb{Z}_b$, the $n_j$ horizontal bars cover $h n_j \le a$ cells, leaving $r_j = a - h n_j \in [0, a]$ cells covered by vertical bars; thus **(C1)** holds. Let $y_j := d_j(\mathcal{T}) \in \mathbb{Z}_{\ge 0}$ be the number of vertical bars starting in row $j$. Since $v \le b$, a vertical bar starting in row $j'$ covers row $j$ iff $j' \in \{j, j-1, \dots, j-v+1\} \pmod b$. Counting vertical cells in row $j$ gives
$$(\star) \qquad \sum_{t=0}^{v-1} y_{(j - t) \bmod b} = r_j \qquad \text{for all } j \in \{0, \dots, b-1\},$$
and summing over all $j$ yields $v \sum_{j=0}^{b-1} y_j = \sum_{j=0}^{b-1} r_j = a b - h \sum_j n_j = a v m$, so $\sum_{j=0}^{b-1} y_j = a m$.

**Step 2: Exact equivalence between solvability of $(\star)$ in $\mathbb{Z}_{\ge 0}^b$ with $\sum_{j=0}^{b-1} y_j = am$ and (C2)–(C3).**
Note first that **(C1)** and **(C2)** imply $\sum_{j=0}^{b-1} r_j = \sum_{c=0}^{g-1} a p m = g a p m = a v m$; since $r_j \le a$ for all $j$, this forces $a v m \le a b$, hence $v \le v m \le b$ automatically!

For any vector $y \in \mathbb{Q}^b$, taking consecutive differences of $(\star)$ yields
$$(\dagger) \qquad y_j - y_{(j - v) \bmod b} = r_j - r_{(j - 1) \bmod b} \qquad \text{for all } j \in \mathbb{Z}_b.$$
Conversely, if $y$ satisfies $(\dagger)$ for all $j \in \mathbb{Z}_b$, then $w_j := \sum_{t=0}^{v-1} y_{(j-t) \bmod b} - r_j$ satisfies $w_j - w_{j-1} = (y_j - y_{j-v}) - (r_j - r_{j-1}) = 0$, so $w_j$ is constant in $j$. Therefore, $y \in \mathbb{Q}^b$ satisfies $(\star)$ if and only if $y$ satisfies $(\dagger)$ and the single window equation $\sum_{u=0}^{v-1} y_u = r_{v-1}$.

Because $\gcd(p, q) = 1$, for each $c \in \{0, \dots, g-1\}$, the map $t \mapsto (c + t v) \bmod b$ is a bijection from $\{0, \dots, q-1\}$ onto the residue class $\{u \in \{0, \dots, b-1\} : u \equiv c \pmod g\}$. Unrolling $(\dagger)$ along the cycle starting at $c$ shows that $(\dagger)$ has a solution on residue class $c$ iff
$$\Delta_{c, q} = \sum_{s=1}^{q} r_{(c+sv) \bmod b} - \sum_{s=1}^{q} r_{(c+sv-1) \bmod b} = \sum_{u \equiv c \pmod g} r_u - \sum_{u \equiv c-1 \pmod g} r_u = 0,$$
in which case every entry on residue class $c$ is uniquely parameterized by $y_c$ via
$$y_{(c + t v) \bmod b} = y_c + \Delta_{c, t} \qquad (0 \le t < q).$$
Thus $(\dagger)$ is solvable iff all $g$ residue-class sums $R_c := \sum_{u \equiv c \pmod g} r_u$ are equal. Together with $\sum_{c=0}^{g-1} R_c = \sum_{j=0}^{b-1} r_j = a v m = g a p m$, this is equivalent to **(C2)**: $R_c = a p m$ for every $c \in \{0, \dots, g-1\}$.

Assume now that **(C1)** and **(C2)** hold. Because $v = p g$, the interval $\{0, 1, \dots, v - 1\}$ hits each residue class $c \pmod g$ exactly $p$ times. Substituting $y_u = y_{u \bmod g} + \Delta_{u \bmod g, t(u)}$ into the single window equation $\sum_{u=0}^{v-1} y_u = r_{v-1}$ yields
$$p \sum_{c=0}^{g-1} y_c = r_{v-1} - \sum_{u=0}^{v-1} \Delta_{u \bmod g, \, t(u)} =: D \in \mathbb{Z}, \qquad \text{i.e.,} \qquad \sum_{c=0}^{g-1} y_c = \frac{D}{p} =: T.$$
*Proof that $T \in \mathbb{Z}$ automatically:* Set the rational vector $\tilde{y}_c := T / g \in \mathbb{Q}$ and $\tilde{y}_{(c + tv) \bmod b} := \tilde{y}_c + \Delta_{c, t}$. Since $\Delta_{c, q} = 0$ and $\sum_{u=0}^{v-1} \tilde{y}_u = p T + \sum_{u=0}^{v-1} \Delta_{u \bmod g, t(u)} = r_{v-1}$, $\tilde{y}$ satisfies $(\star)$ everywhere. Summing $(\star)$ over $j \in \mathbb{Z}_b$ gives $v \sum_{j=0}^{b-1} \tilde{y}_j = \sum_{j=0}^{b-1} r_j = a v m$, so $\sum_{j=0}^{b-1} \tilde{y}_j = a m \in \mathbb{Z}$. On the other hand, $\sum_{j=0}^{b-1} \tilde{y}_j = q \sum_{c=0}^{g-1} \tilde{y}_c + \sum_{c, t} \Delta_{c, t} = q T + \sum_{c, t} \Delta_{c, t}$, whence $q T \in \mathbb{Z}$. Since both $p T = D \in \mathbb{Z}$ and $q T \in \mathbb{Z}$ while $\gcd(p, q) = 1$, Bézout's identity ($u_0 p + w_0 q = 1$) implies $T = u_0(p T) + w_0(q T) \in \mathbb{Z}$.

Finally, an integer solution $y \in \mathbb{Z}^b$ to $(\star)$ is nonnegative iff $y_c + \Delta_{c, t} \ge 0$ for all $c, t$, i.e., iff $y_c \ge L_c = \max_{0 \le t < q} (-\Delta_{c, t})$ for all $c \in \{0, \dots, g-1\}$. Since $\sum_{c=0}^{g-1} y_c = T \in \mathbb{Z}$ is the sole constraint on $(y_0, \dots, y_{g-1}) \in \mathbb{Z}^g$, such nonnegative integers exist **if and only if** $\sum_{c=0}^{g-1} L_c \le T$, i.e., **(C3)**! (When **(C3)** holds, setting $y_0 := L_0 + (T - \sum_{c=0}^{g-1} L_c)$, $y_c := L_c$ for $1 \le c < g$, and $y_{(c+tv) \bmod b} := y_c + \Delta_{c, t}$ produces an explicit $y \in \mathbb{Z}_{\ge 0}^b$ solving $(\star)$ in $O(b)$ time.)

**Step 3: Sufficiency via cyclic-modular vertical placement and circular-arc horizontal tiling.**
Suppose **(C1)**–**(C3)** hold, and let $y \in \mathbb{Z}_{\ge 0}^b$ be the explicit solution to $(\star)$ constructed in Step 2 (satisfying $\sum_{j=0}^{b-1} y_j = a m$ and $1 \le v \le b$). Define prefix sums $P_j := \sum_{u=0}^{j} y_u$ for $0 \le j < b$ (with $P_{-1} := 0$ and $P_{b-1} = a m$). List the $a m$ vertical bar starting rows in nondecreasing order $0 \le s_0 \le s_1 \le \dots \le s_{am-1} \le b - 1$ so that row $j$ occurs exactly $y_j$ times (i.e., $s_k = j$ for $P_{j-1} \le k < P_j$).

For each $k \in \{0, 1, \dots, am - 1\}$, place the vertical bar $V(k \bmod a, \, s_k)$ in column $k \bmod a$ covering rows $\{(s_k + t) \bmod b : 0 \le t < v\}$.

- *Exact column counts:* As $k$ runs over $\{0, \dots, am - 1\}$, each residue class $i \in \{0, \dots, a-1\}$ modulo $a$ is hit exactly $m$ times, so column $i$ receives exactly $m$ vertical bars.
- *Disjointness of vertical bars and contiguous row footprints:* Fix any row $j \in \{0, \dots, b - 1\}$. The set $I_j \subseteq \{0, \dots, am - 1\}$ of indices $k$ whose vertical bar covers row $j$ consists of those $k$ with $s_k \in \{j - v + 1, \dots, j\} \pmod b$:
  - If $j \ge v - 1$, then $I_j = [P_{j-v}, P_j - 1]$, which has size $P_j - P_{j-v} = \sum_{t=0}^{v-1} y_{j-t} = r_j$.
  - If $j < v - 1$, then $I_j = [P_{b+j-v}, am - 1] \cup [0, P_j - 1]$, which has size $(am - P_{b+j-v}) + P_j = \sum_{t=0}^{v-1} y_{(j-t) \bmod b} = r_j$, so $P_{b+j-v} = am + P_j - r_j$.

  In **both** cases (including $r_j = 0$, $r_j = a$, and $v = b$), $I_j$ is the contiguous cyclic block of $\mathbb{Z}_{am}$:
  $$I_j = \{(P_j - r_j + \ell) \bmod am : 0 \le \ell < r_j\}.$$
  Because $r_j \le a$ and $a \mid am$, the $r_j$ elements of $I_j$ have **pairwise distinct** residues modulo $a$! Therefore:
  1. No two vertical bars placed in the same column can both cover row $j$; since $j$ was arbitrary, all vertical bars are pairwise disjoint.
  2. The set $V_j \subseteq \mathbb{Z}_a$ of columns covered by vertical bars in row $j$ is the single contiguous cyclic arc $\{(P_j - r_j + \ell) \bmod a : 0 \le \ell < r_j\}$ of length $r_j$.

- *Horizontal tiling of every row:* For each row $j \in \mathbb{Z}_b$, the uncovered columns form the single contiguous cyclic arc
  $$\mathbb{Z}_a \setminus V_j = \{(P_j + \ell) \bmod a : 0 \le \ell < a - r_j = h n_j\}$$
  of length $h n_j \le a$. Partition this arc into $n_j$ disjoint horizontal bars $H((P_j + \ell h) \bmod a, \, j)$ for $0 \le \ell < n_j$ (when $n_j > 0$, we have $h \le h n_j \le a$, so each bar covers $h$ distinct columns).

Every cell of $T_{a \times b}$ is covered by exactly one bar, every column contains $m$ vertical bars, and every row $j$ contains $n_j$ horizontal bars. Computing $r_j$, $g = \gcd(b, v)$, $R_c$, $\Delta_{c, t}$, $L_c$, $D$, $T$, and $y_j$ takes $O(a + b)$ integer operations (checking uniform $\mathbf{m}$ in $O(a)$ time, solving for $y$ in $O(b)$ time), and writing the $a m + \sum_j n_j \le a b$ bars (or the $a \times b$ grid) takes $O(ab)$ time. $\square$

### Remark (Immediate Recovery of `cs/9903020v3` Theorem `prop:unif-torus`)
When $\mathbf{n} = (n, \dots, n)$ is also uniform with $m, n \ge 1$, $r_j = a - hn$ is constant, so $\Delta_{c, t} = 0$ and $L_c = 0$ for all $c, t$. Condition **(C2)** reads $(b/g)(a - hn) = a (v/g) m \iff ab = amv + bnh$, and **(C3)** reads $0 \le T = (g/v)(a - hn) = g a m / b$ (an integer automatically since $b \mid amv \implies (b/g) \mid am$), recovering `cs/9903020v3` Theorem `prop:unif-torus` in two lines.

---

## 5. Summary and Explicit Non-Claims

- **Settled completely:**
  1. `0904.3169v1` §Rectangular tiles L672–676: $\mathsf{NP}$-complete for every fixed $(p_1, q_1, p_2, q_2) = (1, h, v, 1)$ with $h \ge 3, v \ge 2$ (Theorem 1), completing the entire two-rectangular-tile dichotomy (Corollary 1).
  2. `cs/9903020v3` Table L150 (general rectangle): $\mathsf{NP}$-complete (Theorem 1).
  3. `cs/9903020v3` Table L150 (general torus): $\mathsf{NP}$-complete (Theorem 2).
  4. `cs/9903020v3` Table L151 (torus with uniform $\mathbf{m}$, arbitrary $\mathbf{n}$): exact algebraic characterization in $O(a+b)$ operations and explicit reconstruction in $O(ab)$ time (Theorem 3).
- **Explicit non-claims:**
  - Already-known polynomial-time rectangle cases (`(h = 1, v)` from `cs/9903020v3` §4 and `(h = 2, v = 2)` from Thiant 2006) are not claimed.
  - The complexity of fixed $(h = 2, v = 2)$ or fixed $(h = 1, v)$ on the torus $T_{a \times b}$ with *non-uniform* $(\mathbf{m}, \mathbf{n})$ is not claimed.
  - The non-rectangular tile conjecture (`0904.3169v1` L639–642) is not claimed.
- **Verification:** All constructions, block-polytope exhaustive checks, end-to-end 3-color-to-rectangle and 3-color-to-torus YES/NO reductions, and exhaustive ground-truth checks of Theorem 3 are verified in pure integer arithmetic (zero floats) by `verify.py`.
