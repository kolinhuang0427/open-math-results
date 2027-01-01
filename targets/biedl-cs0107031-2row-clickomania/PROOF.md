# Two-Row Clickomania Is Solvable in Polynomial Time

- **Target problem:** T. C. Biedl, E. D. Demaine, M. L. Demaine, R. Fleischer, L. Jacobsen, and J. I. Munro, *"The Complexity of Clickomania,"* `arXiv:cs/0107031` (*More Games of No Chance*, 2002), Section *Conclusion* (`paper.tex:L960`), Problem 2 (first part):
  > *"What is the complexity of Clickomania with two rows? $O(1)$ rows?"*
- **Main result:** **Theorem 1.** The decision version of Clickomania (deciding whether all blocks can be removed) on any $2 \times n$ board over an arbitrary number of colors $k$ (including boards with height-$1$ columns) is solvable in time $O(n^3 \min(k, n)) = O(n^4)$ and space $O(n^2 \min(k, n)) = O(n^3)$, and a valid sequence of clicks can be reconstructed in the same time bound.

*(Scope note: This settles the two-row decision question from Problem 2 of Biedl et al. for arbitrary $k$. Both the optimization version—maximizing the number of removed blocks—and $r \ge 3$ constant rows are not claimed here; see Section 5 for brief remarks.)*

---

## 1. Exact Rules and Model

Following Biedl et al. (`paper.tex:L118-137`), a $2 \times n$ Clickomania instance is indexed by columns $p \in \{0, 1, \dots, n - 1\}$ and rows $r \in \{0, 1\}$ (row $0$ is the bottom row, row $1$ is the top row). Each column $p$ initially holds either two blocks $(b_p, t_p)$ with $b_p, t_p \in \{1, \dots, k\}$, or a single block $(b_p, 0)$ on row $0$ (empty columns are removed in $O(n)$ preprocessing).

- A **group** is a maximal orthogonally connected monochromatic set of surviving blocks.
- A **move** selects a group of size at least $2$ and removes all of its blocks simultaneously.
- **Settling:** in each remaining column, if row $0$ was removed and row $1$ survives, the row-$1$ block falls to row $0$.
- **Column shifting:** every column that becomes completely empty is deleted, making its nearest surviving left and right columns orthogonally adjacent along matching rows.
- **Goal (decision):** decide whether there exists a finite sequence of valid moves removing all blocks.

We identify every block throughout the game by its original coordinates $(p, r)$ and color $\mathrm{col}(p, r) \in \{1, \dots, k\}$.

---

## 2. Structural Characterization

### Lemma 1 (Column-Identity and Two-Row Profile)

At every point during any legal move sequence, the surviving columns maintain their original left-to-right order, and each surviving column $p$ is in exactly one of four states:

1. **Full (`BT`):** $(p, 0)$ sits on row $0$ and $(p, 1)$ sits on row $1$, displaying $(b_p, t_p)$.
2. **Bottom-only (`B`):** $(p, 0)$ sits on row $0$ and row $1$ is empty, displaying $(b_p, 0)$.
3. **Top-only (`T`):** $(p, 1)$ has settled onto row $0$ and row $1$ is empty, displaying $(t_p, 0)$.
4. **Deleted:** both blocks have been removed.

*Proof.* Settling moves a block only within its own column (from row $1$ to row $0$), and column shifting only deletes empty columns without reordering surviving columns. $\square$

### Lemma 2 (Wall-Contiguity and Non-Crossing Leftovers)

Fix a valid move sequence $\sigma$ and any move $M$ of color $c$ in $\sigma$, touching original columns $q_1 < q_2 < \dots < q_s$ ($s \ge 1$). For each $a \in \{1, \dots, s\}$, column $q_a$ belongs to one of three modes with respect to $M$:

- **Mode `BT`:** $b_{q_a} = t_{q_a} = c$; $M$ removes both blocks, leaving no leftover block $o_{q_a}$. Here $q_a$ displays $(c, c)$ throughout all moves strictly before $M$, exposing row mask $\mathrm{mask}(q_a) = \{0, 1\}$.
- **Mode `B`:** $b_{q_a} = c$ and either $t_{q_a} = 0$ (no leftover $o_{q_a}$) or $t_{q_a} \neq c$ (leftover $o_{q_a} = (t_{q_a}, 1)$ on row $1$). Throughout all moves strictly before $M$, $(q_a, 0)$ remains on row $0$, so $q_a$ displays $(c, t_{q_a})$ before $o_{q_a}$ is removed and $(c, 0)$ afterward. When $M$ fires, $q_a$ exposes row mask $\mathrm{mask}(q_a) = \{0\}$.
- **Mode `T`:** $t_{q_a} = c$ and $b_{q_a} \neq c$ (note $b_{q_a} \neq 0$, since a single-block column sits on row $0$ and is classified as mode `B`), with leftover $o_{q_a} = (b_{q_a}, 0)$ on row $0$. Before $o_{q_a}$ is removed, $q_a$ displays $(b_{q_a}, c)$; after $o_{q_a}$ is removed, $(q_a, 1)$ settles onto row $0$, so $q_a$ displays $(c, 0)$. When $M$ fires, $q_a$ exposes row mask $\mathrm{mask}(q_a) = \{0\}$.

Moreover:

1. **Connectivity at $M$:** Every column strictly between $q_a$ and $q_{a+1}$ ($1 \le a < s$) is deleted strictly before $M$ fires, every leftover $o_{q_a}$ is removed strictly before $M$ fires, and $\mathrm{mask}(q_a) \cap \mathrm{mask}(q_{a+1}) \neq \emptyset$ for all $1 \le a < s$.
2. **Wall-separation:** For every move $M'$ strictly earlier than $M$, no column $q_a$ is deleted before $M'$ fires. Therefore, the set of blocks removed by $M'$ can never jump across $q_a$ without containing the leftover block $o_{q_a}$ itself (since after $o_{q_a}$ is removed, the $c$-block of $q_a$ still occupies row $0$ while row $1$ is empty, and $c \neq \mathrm{col}(M')$). Consequently:
   - the indices $\{a : o_{q_a} \in M'\}$ form a **contiguous** interval in $\{1, \dots, s\}$;
   - every column in any gap $(q_a, q_{a+1})$ interacts with the outside of $(q_a, q_{a+1})$ solely through the boundary leftovers $o_{q_a}$ and $o_{q_{a+1}}$ (if present), and the moves touching $(q_a, q_{a+1})$ only interact with columns $q_a, q_{a+1}$ via the exact maximality requirement that no move of color $c'$ touches an exposed block of color $c'$ on $q_a$ or $q_{a+1}$ at the moment that move fires.

*Proof.* (1) Suppose a column $p$ with $q_a < p < q_{a+1}$ survived when $M$ fired. Then $p$ would separate $q_a$ from $q_{a+1}$ along both rows, so $M$'s component could not span from $q_a$ to $q_{a+1}$ unless $p$ itself belonged to $M$, contradicting the choice of consecutive columns of $M$. Likewise, every leftover $o_{q_a}$ has color $\neq c$; if it survived when $M$ fired in mode `B` or `T`, it would still sit in column $q_a$ and would have to be removed later. More precisely, in the subproblem where $M$ is the **last** move clearing all surviving blocks in an interval $(i, j)$ (together with active boundary leftovers $L, R$), no block of $q_a$ can remain after $M$ fires, so every $o_{q_a}$ must be removed strictly before $M$. Once every $o_{q_a}$ and every column strictly between $q_a$ and $q_{a+1}$ has been removed, $q_a$ and $q_{a+1}$ are adjacent columns occupying row sets $\mathrm{mask}(q_a)$ and $\mathrm{mask}(q_{a+1})$ of color $c$, so they are orthogonally adjacent in color $c$ if and only if $\mathrm{mask}(q_a) \cap \mathrm{mask}(q_{a+1}) \neq \emptyset$.

(2) At every move $M'$ strictly before $M$, each $q_a$ contains at least one surviving block of color $c$ (never deleted). If $M'$ removes some block strictly left of $q_a$ and some block strictly right of $q_a$, then $M'$'s connected component at the time $M'$ fires must traverse column $q_a$ via some surviving block of $q_a$. Since $M'$ is monochromatic of color $\mathrm{col}(M')$, it cannot traverse a $c$-block of $q_a$ unless $\mathrm{col}(M') = c$; and $\mathrm{col}(M') = c$ is impossible because the $c$-block of $q_a$ would then be absorbed into $M'$ (maximality of groups), contradicting that it survives until $M$. Hence $M'$ can cross $q_a$ if and only if $o_{q_a}$ still survives at $M'$ and $o_{q_a} \in M'$ (which automatically implies $\mathrm{col}(M') = \mathrm{col}(o_{q_a}) \neq c$). Thus $M'$ touches a contiguous subset of $\{q_1, \dots, q_s\}$ (for if $o_{q_a}, o_{q_d} \in M'$ with $a < b < d$, then $M'$ crosses $q_b$, forcing $o_{q_b} \in M'$). $\square$

### Lemma 3 (Gap Decomposition and Boundary Display)

For any pair of columns $i < j$ (allowing sentinel indices $i = -1$ and $j = n$ with empty displays $(0, 0)$ and no leftovers), define a **boundary state** on $i$ as a pair $(L, b_L)$ where:

- $b_L = (b_L[0], b_L[1]) \in \{0, \dots, k\}^2$ is the exact color pair displayed by column $i$ on rows $(0, 1)$ at the start of the subproblem (with $b_L = (0, 0)$ when $i = -1$, and $b_L \in \{(b_i, t_i), (b_i, 0), (t_i, 0)\}$ for $i \ge 0$);
- $L$ is either $\bot$ (no active leftover block at $i$ remains to be removed during this subproblem), or a triple $(c_L, r_L, \nu_L)$ where $r_L \in \{0, 1\}$, $c_L = b_L[r_L] \neq 0$, $b_L[1 - r_L] \neq c_L$ (when $i$ is a wall of a parent move, its wall block has color $\neq c_L$), and $\nu_L \in \{0, 1\}$ is a **demand flag**: $\nu_L = 1$ requires the move $M_L$ removing $(i, r_L)$ to include at least one block strictly inside $(i, j)$ (or to join $R$ directly), whereas $\nu_L = 0$ permits $M_L$ to take zero blocks inside $(i, j)$ (because $M_L$ already receives at least one other block outside $(i, j)$).

Define $\mathrm{drop}(b, L)$ as the display of the boundary column immediately after its leftover $L$ is removed:

$$\mathrm{drop}(b, L) = \begin{cases} b & \text{if } L = \bot, \\ (b[1], 0) & \text{if } L = (c_L, 0, \nu_L), \\ (b[0], 0) & \text{if } L = (c_L, 1, \nu_L). \end{cases}$$

Define $\mathrm{hit}(b, c, m) \iff (0 \in m \land b[0] = c) \lor (1 \in m \land b[1] = c)$.

A boundary state $(R, b_R)$ on $j$ is defined symmetrically. A **relative-order constraint** is $\mathrm{rel} \in \{\mathrm{ANY}, \mathrm{SAME}\}$, constraining the moves $M_L$ and $M_R$ (when both $L, R \neq \bot$) to fire in any order (including possibly $M_L = M_R$), or as the same move $M_L = M_R$, respectively.

---

## 3. Dynamic Program

We define the Boolean predicate $\mathrm{Can}(i, j, L, R, b_L, b_R, \mathrm{rel})$ to hold if and only if there is a valid sequence of moves on the blocks in $(i, j) \cup \{L, R\}$ (treating $i$ and $j$'s non-leftover wall blocks as immovable obstacles displaying $b_L, b_R$ before $L, R$ are removed and $\mathrm{drop}(b_L, L), \mathrm{drop}(b_R, R)$ afterward, and treating a leftover with $\nu = 0$ as already possessing an external partner block so that even removing it alone counts as a move of size $\ge 2$) that deletes every column in $(i, j)$, removes $L$ (if $L \neq \bot$) and $R$ (if $R \neq \bot$), respects $\mathrm{rel}$, and satisfies maximality against columns $i$ and $j$ at every step.

Notice that the original $2 \times n$ board is solvable if and only if $\mathrm{Can}(-1, n, \bot, \bot, (0, 0), (0, 0), \mathrm{ANY}) = \mathrm{true}$.

### 3.1. Base Case ($i + 1 = j$)

No columns lie strictly between $i$ and $j$, so $i$ and $j$ are immediately adjacent:

- $L = \bot, R = \bot$: `true`.
- $L \neq \bot, R = \bot$: `true` iff $\nu_L = 0$ and $\neg \mathrm{hit}(b_R, c_L, \{r_L\})$.
- $L = \bot, R \neq \bot$: `true` iff $\nu_R = 0$ and $\neg \mathrm{hit}(b_L, c_R, \{r_R\})$.
- $L \neq \bot, R \neq \bot$:
  - If $\mathrm{rel} = \mathrm{SAME}$, or if $\mathrm{rel} = \mathrm{ANY}$ and $c_L = c_R \land r_L = r_R$: `true` iff $c_L = c_R \land r_L = r_R$ (both blocks merge into one move of size $\ge 2$, and since $b_L[1 - r_L] \neq c_L$ and $b_R[1 - r_R] \neq c_R$, neither wall absorbs them).
  - Otherwise ($M_L \neq M_R$): requires $\mathrm{rel} = \mathrm{ANY}$, $\nu_L = \nu_R = 0$, $\neg (c_L = c_R \land r_L = r_R)$, and at least one valid order:
    - $\neg \mathrm{hit}(b_R, c_L, \{r_L\})$ and $\neg \mathrm{hit}(\mathrm{drop}(b_L, L), c_R, \{r_R\})$ ($M_L$ before $M_R$); or
    - $\neg \mathrm{hit}(b_L, c_R, \{r_R\})$ and $\neg \mathrm{hit}(\mathrm{drop}(b_R, R), c_L, \{r_L\})$ ($M_R$ before $M_L$).

### 3.2. Recursive Case ($i + 1 < j$): Branching on the Last Move $M$

Among all moves clearing $(i, j) \cup \{L, R\}$, let $M$ be the **last** move. There are four mutually exclusive possibilities for $M \cap \{L, R\}$:

1. **$\mathrm{SAME}$ ($M = M_L = M_R$):** allowed when $L, R \neq \bot$, $c_L = c_R$, and $\mathrm{rel} \in \{\mathrm{ANY}, \mathrm{SAME}\}$. Start a chain for color $c = c_L$ from $i$ with $m_{\text{start}} = \mathrm{true}$, $\mathrm{prev\_mask} = \{r_L\}$, $\mathrm{prev\_o} = \bot$, $\mathrm{hit\_j} = \mathrm{true}$, $\mathrm{end\_mask} = \{r_R\}$, $\mathrm{got2} = \mathrm{true}$ (since $L$ and $R$ already provide $2$ blocks), and $R_{\text{rem}} = \bot$.
2. **$\mathrm{TL}$ ($M = M_L$, $R \notin M$):** allowed when $L \neq \bot$ and $\mathrm{rel} = \mathrm{ANY}$. Start a chain for $c = c_L$ with $m_{\text{start}} = \mathrm{true}$, $\mathrm{prev\_mask} = \{r_L\}$, $\mathrm{prev\_o} = \bot$, $\mathrm{hit\_j} = \mathrm{false}$, $\mathrm{got2} = (\nu_L = 0)$, $R_{\text{rem}} = R$, and $R_b = b_R$.
3. **$\mathrm{TR}$ ($M = M_R$, $L \notin M$):** allowed when $R \neq \bot$ and $\mathrm{rel} = \mathrm{ANY}$. Start a chain for $c = c_R$ with $m_{\text{start}} = \mathrm{false}$, $\mathrm{prev\_o} = (c_L, r_L)$ (or $\bot$ if $L = \bot$), $\mathrm{prev\_need} = \nu_L$ (or $0$), $\mathrm{hit\_j} = \mathrm{true}$, $\mathrm{end\_mask} = \{r_R\}$, $\mathrm{got2} = (\nu_R = 0)$, $R_{\text{rem}} = \bot$, and $R_b = b_R$.
4. **$\mathrm{INT}$ ($L, R \notin M$):** allowed when $\mathrm{rel} = \mathrm{ANY}$. For every color $c$ appearing in $(i, j)$, start a chain for $c$ with $m_{\text{start}} = \mathrm{false}$, $\mathrm{prev\_o} = (c_L, r_L)$ (or $\bot$), $\mathrm{prev\_need} = \nu_L$ (or $0$), $\mathrm{hit\_j} = \mathrm{false}$, $\mathrm{got2} = \mathrm{false}$, $R_{\text{rem}} = R$, and $R_b = b_R$.

### 3.3. The Wall-Chain Predicate $\mathrm{Chain}$

The predicate $\mathrm{Chain}(\mathrm{pos}, m_{\text{start}}, \mathrm{prev\_mask}, \mathrm{prev\_o}, \mathrm{prev\_need}, b_{\mathrm{pos}}, j, c, \mathrm{hit\_j}, \mathrm{end\_mask}, \mathrm{got2}, R_{\text{rem}}, R_b)$ decides whether $M$ (of color $c$) can select zero or more remaining wall columns $\mathrm{pos} < q_1 < \dots < q_t < j$, clearing every intermediate gap strictly before $M$ (with `prev_o` at `pos` already having demand `prev_need`, and `R_rem` at $j$ still pending if $\neg \mathrm{hit\_j}$). Write $p_L = (c_p, r_p, \mathrm{prev\_need})$ if $\mathrm{prev\_o} = (c_p, r_p)$, or $\bot$ if $\mathrm{prev\_o} = \bot$.

**Closing at $j$** (selecting $t = 0$ further columns in $(\mathrm{pos}, j)$):

- If $\mathrm{hit\_j} = \mathrm{true}$:
  - When $m_{\text{start}} = \mathrm{true}$: require $(\mathrm{prev\_mask} \cap \mathrm{end\_mask}) \neq \emptyset$, $\mathrm{got2} = \mathrm{true}$, and $\mathrm{Can}(\mathrm{pos}, j, p_L, \bot, b_{\mathrm{pos}}, R_b, \mathrm{ANY})$.
  - When $m_{\text{start}} = \mathrm{false}$: require $\mathrm{got2} = \mathrm{true}$, $\neg \mathrm{hit}(\mathrm{drop}(b_{\mathrm{pos}}, p_L), c, \mathrm{end\_mask})$ (since $M = M_R$ becomes directly adjacent to $\mathrm{pos}$ after $p_L$ is removed!), and $\mathrm{Can}(\mathrm{pos}, j, p_L, \bot, b_{\mathrm{pos}}, R_b, \mathrm{ANY})$.
- If $\mathrm{hit\_j} = \mathrm{false}$: require $m_{\text{start}} = \mathrm{true}$, $\mathrm{got2} = \mathrm{true}$, $\neg \mathrm{hit}(\mathrm{drop}(R_b, R_{\text{rem}}), c, \mathrm{prev\_mask})$ (since $M$'s rightmost wall at $\mathrm{pos}$ becomes adjacent to $j$ after $R_{\text{rem}}$ is removed!), and $\mathrm{Can}(\mathrm{pos}, j, p_L, R_{\text{rem}}, b_{\mathrm{pos}}, R_b, \mathrm{ANY})$.

**Advancing to the next wall $q \in (\mathrm{pos}, j)$:** For each $q \in \{\mathrm{pos} + 1, \dots, j - 1\}$, column $q$ matches color $c$ in at most one mode $(\mathrm{cnt}, q_{\text{mask}}, q_o, q_b)$:

- if $t_q = 0$ and $b_q = c$: $(1, \{0\}, \bot, (c, 0))$;
- if $b_q = t_q = c$: $(2, \{0, 1\}, \bot, (c, c))$;
- if $b_q = c$ and $t_q \notin \{0, c\}$: $(1, \{0\}, (t_q, 1), (c, t_q))$;
- if $t_q = c$ and $b_q \neq c$: $(1, \{0\}, (b_q, 0), (b_q, c))$.

Check adjacency/maximality at $q$:

- If $m_{\text{start}} = \mathrm{true}$: require $(\mathrm{prev\_mask} \cap q_{\text{mask}}) \neq \emptyset$.
- If $m_{\text{start}} = \mathrm{false}$: $q$ is the leftmost column of $M$ inside $(i, j)$ (so $\mathrm{pos} = i$ and $p_L = L$), so require $\neg \mathrm{hit}(\mathrm{drop}(b_{\mathrm{pos}}, p_L), c, q_{\text{mask}})$.

Set $\mathrm{ngot2} = \mathrm{true}$ if $m_{\text{start}} = \mathrm{true}$, else $(\mathrm{got2} \lor \mathrm{hit\_j} \lor \mathrm{cnt} \ge 2)$. (Note: if $m_{\text{start}} = \mathrm{false}$ and $\mathrm{hit\_j} = \mathrm{true}$, then $q$ plus $R$ already yields $\ge 2$ blocks; if $m_{\text{start}} = \mathrm{true}$, then $\mathrm{pos}$ already contributed $\ge 1$ block, so adding $q$ yields $\ge 2$ blocks; if $m_{\text{start}} = \mathrm{false}$ and $\mathrm{hit\_j} = \mathrm{false}$, then $M$ reaches $\ge 2$ blocks iff $\mathrm{cnt} \ge 2$ or a subsequent wall is added.)

Then recurse into $\mathrm{Chain}(q, \mathrm{true}, q_{\text{mask}}, q_o, \nu'_q, q_b, j, c, \mathrm{hit\_j}, \mathrm{end\_mask}, \mathrm{ngot2}, R_{\text{rem}}, R_b)$ whenever one of the following gap checks holds:

- If $q_o = \bot$: $\mathrm{Can}(\mathrm{pos}, q, p_L, \bot, b_{\mathrm{pos}}, q_b, \mathrm{ANY})$, setting $\nu'_q = 0$.
- If $q_o = (q_c, q_r)$:
  1. **(Left-satisfied, `QA`):** $\mathrm{Can}(\mathrm{pos}, q, p_L, (q_c, q_r, 1), b_{\mathrm{pos}}, q_b, \mathrm{ANY})$ with $\nu'_q = 0$ ($M(q_o)$ takes $\ge 1$ block in $(\mathrm{pos}, q)$ and $0$ or more blocks right of $q$).
  2. **(Right-demanded, `QB`):** $\mathrm{Can}(\mathrm{pos}, q, p_L, (q_c, q_r, 0), b_{\mathrm{pos}}, q_b, \mathrm{ANY})$ with $\nu'_q = 1$ ($M(q_o)$ takes $0$ or more blocks in $(\mathrm{pos}, q)$ and must take $\ge 1$ block right of $q$).
  3. **(Joined across gap, `QC`):** if $p_L \neq \bot$ and $c_p = q_c$, $\mathrm{Can}(\mathrm{pos}, q, (c_p, r_p, 0), (q_c, q_r, 0), b_{\mathrm{pos}}, q_b, \mathrm{SAME})$ with $\nu'_q = 0$ ($M(p_L) = M(q_o)$ already contains both blocks $p_L$ and $q_o$, so size $\ge 2$).

---

## 4. Proof of Correctness and Running Time

### Theorem 1 (Soundness, Completeness, and Complexity)

For every $2 \times n$ board over $k$ colors, $\mathrm{Can}(-1, n, \bot, \bot, (0, 0), (0, 0), \mathrm{ANY})$ returns `true` if and only if the board is solvable. Evaluating the memoized DP runs in $O(n^3 \min(k, n)) = O(n^4)$ time and $O(n^2 \min(k, n)) = O(n^3)$ space.

*Proof.*

**Completeness ($\Rightarrow$).** Proceed by strong induction on $(j - i, \text{number of moves})$. Suppose a valid move sequence $\sigma$ clears all columns in $(i, j)$ and removes active leftovers $L, R$ (respecting $\mathrm{rel}$ and boundary displays $b_L, b_R$ and maximality against $i, j$).

- If $i + 1 = j$, then $\sigma$ consists of $0$, $1$, or $2$ moves removing $L$ and/or $R$ alone; by definition of maximality, settling $\mathrm{drop}(b, \cdot)$, and the demand flags $\nu_L, \nu_R$, the base case conditions in Section 3.1 hold.
- If $i + 1 < j$, let $M$ be the **last** move in $\sigma$ (with color $c$). According to $M \cap \{L, R\} \in \{\{L, R\}, \{L\}, \{R\}, \emptyset\}$, the matching branch ($\mathrm{SAME}$, $\mathrm{TL}$, $\mathrm{TR}$, or $\mathrm{INT}$) is allowed by $\mathrm{rel}$. Let $q_1 < \dots < q_t$ ($t \ge 0$) be the columns in $(i, j)$ touched by $M$. By Lemma 2, every column in each gap $(q_a, q_{a+1})$ (setting $q_0 = i, q_{t+1} = j$) is cleared strictly before $M$, every leftover $o_{q_a}$ is removed strictly before $M$, and $M$ forms a valid connected component of size $\ge 2$ at the end of $\sigma$, so consecutive row masks overlap and the leftmost/rightmost adjacency tests against $\mathrm{drop}(b_L, L)$ (when $L \notin M$) and $\mathrm{drop}(b_R, R)$ (when $R \notin M$) pass.
  For each leftover $o_{q_a} = (q_c, q_r)$ ($1 \le a \le t$), let $M_a$ be the unique move in $\sigma$ removing $o_{q_a}$. By Lemma 2(2), $M_a$ touches a contiguous interval of $M$'s walls (and possibly $L$ on the left of $q_1$ or $R$ on the right of $q_t$). For each gap $(q_{a-1}, q_a)$ ($1 \le a \le t + 1$), let $\sigma_a$ be the restriction of $\sigma$ to the blocks strictly inside $(q_{a-1}, q_a)$ together with the active boundary leftovers $p_L$ (at $q_{a-1}$, where $p_L = L$ if $a = 1$ and $p_L = o_{q_{a-1}}$ if $a \ge 2$) and $p_R$ (at $q_a$, where $p_R = o_{q_a}$ if $a \le t$ and $p_R = R$ if $a = t + 1$). Note that each gap inherits a demand `prev_need` $\in \{0, 1\}$ on $p_L$ (equal to $\nu_L$ for $a = 1$, and $\nu'_{a-1}$ for $a \ge 2$). At each internal wall $q_a$ ($1 \le a \le t$) with leftover $o_{q_a}$ (setting $\nu'_a = 0$ if $o_{q_a} = \bot$), consider whether $M_a$ contains $p_L$ (meaning $a = 1$ with $L \in M_1$, or $a \ge 2$ with $o_{q_{a-1}} \in M_a$):
  - **Case 1 ($p_L \in M_a$):** Then $M_a$ already has size $\ge 2$ (containing both $p_L$ and $o_{q_a}$).
    - *Subcase 1a ($M_a$ is the last move of $\sigma_a$):* Branch `QC` ($\mathrm{rel} = \mathrm{SAME}$, setting $\nu = 0$ on both $p_L$ and $o_{q_a}$, which clears even `prev_need` $= 1$ on $p_L$) applies and sets $\nu'_a = 0$. *(This always covers the case where $M_a$ takes $0$ blocks strictly inside $(q_{a-1}, q_a)$.)*
    - *Subcase 1b ($M_a$ is not the last move of $\sigma_a$):* Let $M^*$ be the last move of $\sigma_a$. Because $M_a$ removes both $p_L$ and $o_{q_a}$ strictly before $M^*$, $M^*$ is purely internal (`INT`) to $(q_{a-1}, q_a)$. Every wall $u \in (q_{a-1}, q_a)$ of $M^*$ survives when $M_a$ fires and separates $p_L$ from $o_{q_a}$, so Lemma 2(2) forces $M_a$ to contain a leftover block $o_u$ of **every** wall $u$ of $M^*$. Hence $M^*$ has no mode-`BT` wall; since $|M^*| \ge 2$, $M^*$ has at least $2$ walls $u_1 < u_2$ in $(q_{a-1}, q_a)$, so $M_a$ removes at least $2$ blocks ($o_{u_1}, o_{u_2}$) strictly inside $(q_{a-1}, q_a)$. Thus $\sigma_a$ satisfies both $\nu_L = \text{prev\_need}$ (even if $\text{prev\_need} = 1$) and $\nu_R = 1$, so branch **`QA`** ($\mathrm{rel} = \mathrm{ANY}$, $\nu_R = 1$, $\nu'_a = 0$) applies!
  - **Case 2 ($p_L \notin M_a$):**
    - If $M_a$ removes at least one block strictly inside $(q_{a-1}, q_a)$, branch `QA` ($\nu_R = 1$, $\nu'_a = 0$) applies.
    - Otherwise $M_a$ removes $0$ blocks strictly inside $(q_{a-1}, q_a)$. Since $p_L \notin M_a$ and $|M_a| \ge 2$, $M_a$ must remove at least one block strictly to the right of $q_a$, so branch `QB` ($\nu_R = 0$, $\nu'_a = 1$) applies!
  - **Symmetric closing check at the final gap $(q_t, j)$:** If $t \ge 1$ and $\nu'_t = 1$ (so `QB` fired at $q_t$, guaranteeing $M_t$ removes at least one block strictly right of $q_t$), split on whether $R \in M_t$ (note $M_t$ cannot pass $j$ without containing $R$, by Lemma 2(2)):
    - If $R \in M_t$ (i.e., $M_t = M_R$): either $M_t$ is the last move of $\sigma_{t+1}$ (so branch `SAME` or base case `J` applies, ignoring $\nu_L = 1$), or the last move $M^*$ of $\sigma_{t+1}$ is purely `INT` and separates $o_{q_t}$ from $R$, forcing $M_t$ to contain $\ge 2$ leftovers strictly inside $(q_t, j)$ (so $\nu_L = 1$ and $\nu_R$ hold, and branch `INT` applies).
    - If $R \notin M_t$ (i.e., $M_t \neq M_R$): then $M_t$ must remove at least one block strictly inside $(q_t, j)$ (satisfying $\nu_L = 1$ directly), so $\sigma_{t+1}$ satisfies the inductive hypothesis for $\mathrm{Can}(q_t, j, (q_c, q_r, 1), R, q_b, b_R, \mathrm{ANY})$ (whether its last move is `TL`, `TR`, or `INT`).

  Restricting $\sigma$ to the blocks inside each gap $(q_{a-1}, q_a)$ (together with its active boundary leftovers $p_L, p_R$) yields a valid sequence satisfying all boundary displays and maximality constraints, because each wall $q_a$ remains alive with display $q_b$ before $M_a$ and $\mathrm{drop}(q_b, o_{q_a})$ afterward. Note that when $o_{q_a}$ enters gap $(q_a, q_{a+1})$ with `prev_need = 0` and takes $0$ blocks in $(q_a, q_{a+1})$, the subproblem still passes $o_{q_a}$ cleanly with $\nu = 0$, and the maximality test against $q_{a+1}$ (if $M_a$ ends as `TL` at $q_a$) is satisfied because $M_a$ indeed does not absorb any block of $q_{a+1}$. Thus every gap call succeeds by induction (strictly decreasing $(j - i, \mathbf{1}[L \neq \bot] + \mathbf{1}[R \neq \bot])$ or the number of moves: every `Can` child inside `Chain` either has strictly smaller gap $q - \mathrm{pos} < j - i$ when $t \ge 1$, or has $q = j, \mathrm{pos} = i$ with $t = 0$ and strictly fewer active leftovers because at least one of $L, R$ belongs to $M$ and is dropped), so $\mathrm{Chain}$ and $\mathrm{Can}$ return `true`.

**Soundness ($\Leftarrow$).** Define the strictly decreasing lexicographic measure $\mu(\mathrm{Can}(i, j, L, R, \dots)) := (j - i,\; \mathbf{1}[L \neq \bot] + \mathbf{1}[R \neq \bot])$, and observe that every recursive $\mathrm{Chain}$ step strictly decreases $j - \mathrm{pos}$ (while any $\mathrm{Can}$ call invoked by $\mathrm{Chain}$ has either strictly smaller gap width $< j - i$, or equal width $j - i$ at $t = 0$ where `TL`, `TR`, or `SAME` removes at least one active leftover from $\{L, R\}$ so $\mathbf{1}[L \neq \bot] + \mathbf{1}[R \neq \bot]$ strictly decreases). Thus the recursion DAG is finite and acyclic. By strong induction on $\mu$, every accepting call $\mathrm{Can}(i, j, L, R, b_L, b_R, \mathrm{rel})$ admits a valid move sequence $\sigma$ clearing $(i, j) \cup \{L, R\}$ respecting $\mathrm{rel}$ and maximality against $b_L, b_R$ (and $\mathrm{drop}(b_L, L), \mathrm{drop}(b_R, R)$ after $L, R$ are removed), where every move has size $\ge 2$ once any boundary leftover with $\nu = 0$ is credited with its external partner block(s).

- **Base case ($i + 1 = j$):** direct from Section 3.1.
- **Splicing across a wall $q$:** Suppose gap $(q_{a-1}, q_a)$ yields sequence $\sigma_L$ and the suffix from $q_a$ onward yields sequence $\sigma_R$, where wall $q_a$ holds a block of $M$ (color $c$, never touched by $\sigma_L$ or $\sigma_R$) and, if $q_o = (q_c, q_r) \neq \bot$, the leftover block $o_{q_a}$ (color $q_c \neq c$). Let $M'_L$ be the move removing $o_{q_a}$ in $\sigma_L$ (write $\sigma_L = \alpha_L \cdot M'_L \cdot \beta_L$), and let $M'_R$ be the move removing $o_{q_a}$ in $\sigma_R$ (write $\sigma_R = \alpha_R \cdot M'_R \cdot \beta_R$). Because $q_a$ is never deleted during $\sigma_L$ or $\sigma_R$, no move of $\sigma_L$ is adjacent to any move of $\sigma_R$ at any time (they are separated by $q_a$'s surviving $c$-block on row $0$ or row $1$, and $q_c \neq c$). Moreover, all moves in $\alpha_L, \alpha_R$ run while $o_{q_a}$ is still present (seeing $q_b$), and all moves in $\beta_L, \beta_R$ run after $o_{q_a}$ is removed (seeing $\mathrm{drop}(q_b, o_{q_a}) = (c, 0)$). Consider the combined move $M' = M'_L \cup M'_R$ (which contains $o_{q_a}$ on row $r_q$ from both sides):
  - In branch `QA`, $|M'_L \setminus \{o_{q_a}\}| \ge 1$ (since $\nu = 1$ on the left), so $|M'| \ge 2$ (and $M'$ satisfies the external-partner assumption on the right).
  - In branch `QB`, $|M'_R \setminus \{o_{q_a}\}| \ge 1$ (since $\nu = 1$ on the right), so $|M'| \ge 2$ (and $M'$ satisfies the external-partner assumption on the left).
  - In branch `QC`, $M'_L$ contains both $p_L$ and $o_{q_a}$ (since $\mathrm{rel} = \mathrm{SAME}$), so $|M'| \ge 2$ (and satisfies the external-partner assumptions on both sides).
  - By maximality of $M'_L$ against $q_a$ (and left walls) and of $M'_R$ against $q_a$ (and right walls), $M'$ is an exact maximal monochromatic connected component! Note that even in the edge case where $M'_L$ (say) removes **only** $\{o_{q_a}\}$ (possible only when $\nu = 0$ on the right boundary of gap $(q_{a-1}, q_a)$), the inductive hypothesis on $\sigma_L$ already guarantees maximality of $M'_L$ against column $i$ and against every surviving block in $(q_{a-1}, q_a)$ at the moment $M'_L$ fires (and symmetrically the inductive hypothesis on $\sigma_R$ guarantees maximality of $M'_R$ against column $j$ and $(q_a, q_{a+1})$), so $M' = M'_L \cup M'_R$ cannot merge with any unintended block on either side.
  - **General multi-wall acyclicity (single-vertex DAG gluing):** Inductively, each gap $(q_{a-1}, q_a)$ ($a = 1, \dots, t + 1$, with $q_0 = i, q_{t+1} = j$) admits a valid total order $\sigma_a$ (viewed as a directed path/DAG) on pairwise-disjoint move sets $V_a$. Splicing sequentially across walls $q_1, \dots, q_t$ glues, for each $a \in \{1, \dots, t\}$ with $o_{q_a} \neq \bot$, the **single** vertex $M_{a, R} \in V_a$ (the move removing $o_{q_a}$ in $\sigma_a$) to the **single** vertex $M_{a+1, L} \in V_{a+1}$ (the move removing $o_{q_a}$ in $\sigma_{a+1}$). Gluing two vertex-disjoint DAGs along a single cut-vertex can never create a directed cycle (any cycle visiting both sides would have to enter and exit the newly attached DAG through that single cut-vertex, already forming a cycle inside that DAG). By induction on $a = 1, \dots, t$, the combined precedence graph across all gaps is a DAG — even when $M_{a, L} = M_{a, R}$ inside arbitrary gaps via `QC` or via nested `QA`/`INT` merges (so a single merged move may span $\ge 3$ consecutive walls with arbitrary combinations of `QA`, `QB`, `QC`, and `INT`). Choosing any topological order schedules all pre-$M'$ moves strictly before every merged move $M'$ and all post-$M'$ moves strictly after it, preserving all wall displays throughout.
- **Appending $M$ at the end:** Repeating the splice across all walls $q_1, \dots, q_t$ produces a valid sequence $\sigma_{\text{pre}}$ clearing every gap $(q_a, q_{a+1})$ and every leftover $o_{q_a}$ (plus $R$ if $\neg \mathrm{hit\_j}$, and $L$ if $\neg m_{\text{start}}$), while leaving the $c$-blocks of $q_1, \dots, q_t$ (and $L$ if $m_{\text{start}}$, $R$ if $\mathrm{hit\_j}$) intact. At the end of $\sigma_{\text{pre}}$, these surviving $c$-blocks are consecutive and adjacent on overlapping row masks (with $\mathrm{got2} = \mathrm{true}$, guaranteeing size $\ge 2$ once any $\nu = 0$ boundary block is credited), and do not merge into $i$ or $j$ (by the explicit $\mathrm{hit}(\mathrm{drop}(\cdot), c, \cdot)$ checks at the leftmost and rightmost walls, including the $t = 0$ case where $\mathrm{hit\_j} = \mathrm{true}$ and $m_{\text{start}} = \mathrm{false}$). Hence $\sigma_{\text{pre}} \cdot M$ is a valid move sequence for $\mathrm{Can}(i, j, L, R, b_L, b_R, \mathrm{rel})$.

(Applying this to the root call $(-1, n, \bot, \bot, (0, 0), (0, 0), \mathrm{ANY})$, where no $\nu = 0$ external partners exist, yields a genuine, complete Clickomania solution.)

**Complexity.** Fix any column index $p \in \{-1, \dots, n\}$. The pair $(L, b_L)$ takes at most $7$ values:
- for $p = -1$ or $n$: $1$ value $(\bot, (0, 0))$;
- for $t_p = 0$: $1$ reachable value $(\bot, (b_p, 0))$ (a height-$1$ wall column has only row $0$ and therefore carries no leftover block $o_p$);
- for $t_p \neq 0$: at most $3$ values with $L = \bot$ ($b_L \in \{(b_p, t_p), (b_p, 0), (t_p, 0)\}$) plus at most $4$ values with $L \neq \bot$ ($b_L = (b_p, t_p)$ and $L \in \{(b_p, 0, \nu), (t_p, 1, \nu)\}$ for $\nu \in \{0, 1\}$).

Thus:
- $\mathrm{Can}$ has at most $2 \cdot 7 \cdot 7 \cdot (n + 2)^2 = O(n^2)$ distinct states (independent of $k$!). Each state iterates over the global precomputed set of at most $\min(k, 2n)$ distinct board colors $c$ in $O(1)$ time per color (via $\mathrm{Chain}$); scanning $(i, j)$ to restrict colors (as in `verify.py`) adds only $O(n)$ per $\mathrm{Can}$ state, i.e., $O(n^3)$ total, still dominated by $O(n^3 \min(k, n))$.
- In $\mathrm{Chain}(\mathrm{pos}, m_{\text{start}}, \mathrm{prev\_mask}, \mathrm{prev\_o}, \mathrm{prev\_need}, b_{\mathrm{pos}}, j, c, \mathrm{hit\_j}, \mathrm{end\_mask}, \mathrm{got2}, R_{\text{rem}}, R_b)$, the tuple $(m_{\text{start}}, \mathrm{prev\_mask}, \mathrm{prev\_o}, \mathrm{prev\_need}, b_{\mathrm{pos}})$ takes $O(1)$ values given $\mathrm{pos}$ and $c$ (when $m_{\text{start}} = \mathrm{true}$, $\mathrm{prev\_mask}$ is $\{0\}$, $\{1\}$, or $\{0, 1\}$, $\mathrm{prev\_o}$ is either $\bot$ or the unique leftover of $\mathrm{pos}$ for color $c$, $\mathrm{prev\_need} \in \{0, 1\}$, and $b_{\mathrm{pos}}$ is determined by $\mathrm{pos}$ and $c$; when $m_{\text{start}} = \mathrm{false}$, $\mathrm{prev\_mask} = \emptyset$ and $(\mathrm{prev\_o}, \mathrm{prev\_need}, b_{\mathrm{pos}})$ is one of the $\le 7$ boundary states of $\mathrm{pos}$). Likewise, $(\mathrm{hit\_j}, \mathrm{end\_mask}, \mathrm{got2}, R_{\text{rem}}, R_b)$ takes $O(1)$ values given $j$. Since $c$ ranges over the at most $\min(k, 2n)$ colors present in the board, $\mathrm{Chain}$ has $O(n^2 \min(k, n))$ states. Each $\mathrm{Chain}$ state iterates over at most $n$ values of $q \in (\mathrm{pos}, j)$ with $O(1)$ work per $q$.

Therefore, total time is $O(n^3 \min(k, n)) = O(n^4)$ and total space is $O(n^2 \min(k, n)) = O(n^3)$. Storing the winning branch at each state reconstructs a valid move sequence (via the splicing construction above) in the same asymptotic time. $\square$

---

## 5. Computational Verification and Remarks

A standalone pure-integer verifier (`verify.py`, zero floating point, AST-audited) confirms:

- **Handcrafted stress cases** (incl. 3-way merges, dropped-wall chains, maximality-ban cases, height-$1$ columns, the `QC=False, QA=True (INT)` 5-column regression case `((2,1),(2,3),(2,2),(2,3),(2,1))`, and the 9-column `QB->QA->QA` nested-`INT` case): `16/16` exact match with BFS (for $n \le 7$) and strict simulation for all solvable cases.
- **Exhaustive equivalence vs. exact BFS:**
  - all `1,024` $2 \times 5$ boards over $2$ colors: `1,024/1,024` match (`0` FN, `0` FP);
  - all `1,094` canonical $2 \times 4$ boards over $3$ colors: `1,094/1,094` match (`0` FN, `0` FP);
  - all `187` canonical $2 \times 3$ boards over $4$ colors: `187/187` match (`0` FN, `0` FP).
- **Random equivalence vs. exact BFS:** `2,000/2,000` random boards ($n \in \{3, \dots, 6\}$, $k \in \{2, \dots, 6\}$, `1,000` full and `1,000` with height-$1$ columns): `0` mismatches.
- **Strict exact-component simulation (soundness):** on `4,000` random boards ($n \in \{3, \dots, 14\}$, $k \in \{2, \dots, 5\}$, full and height-$1$ columns), all `1,288/1,288` `DP=True` instances reconstructed a valid click sequence where **every** click removes the exact maximal connected component predicted by the DP (`NO_EXACT = 0`).
- **Reverse-generated guaranteed-solvable boards (completeness):** `2,000/2,000` deeply interleaved solvable boards ($n \le 14$, $k \in \{2, \dots, 6\}$) accepted with `EXACT_OK` (`0` FN).
- **State counts:** `n=10, k=2: can=171, chain=437`; `n=14, k=4: can=828, chain=4128`; `n=18, k=4: can=1174, chain=4830` (well inside $O(n^2)$ and $O(n^2 \min(k, n))$).

**Remarks on remaining parts of Problem 2 (not claimed here):**
1. *Optimization version (maximum blocks removed in $2$ rows):* naturally amenable to the same wall-chain DP by allowing any column $p$ to remain unremoved in state `BT`, `B`, or `T` (contributing permanent boundary displays and $0$ removed blocks).
2. *Constant rows $r \ge 3$:* generalizing Lemma 2 requires tracking up to $r - 1$ ordered leftovers per wall column and their vertical settling transitions when an interior block drops onto a surviving lower block; whether this stays polynomial for all fixed $r = O(1)$ merits separate analysis.
