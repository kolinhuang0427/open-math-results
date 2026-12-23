# Complete Proof: Many-One Hardness and $\mathrm{PP}$-Completeness of `[SP20]` and `[SP21]`

**Target:** C. Haase and S. Kiefer, *"The Complexity of the $K$th Largest Subset Problem and Related Problems"*, `arXiv:1501.06729v2` [cs.CC] (30 Sep 2015) / *Information Processing Letters* **116**(2):111–115 (Feb 2016), `doi:10.1016/j.ipl.2015.09.015`, Section 1 (`intro.tex`, lines 7–28), citing Homer & Selman (2011, p. 148) and Garey & Johnson (1979, p. 225, `[SP20]`/`[SP21]`).

---

## 0. Exact Problem Definitions

We recall the two decision problems verbatim from `intro.tex` (L7–16), noting that our reductions produce strictly positive integers in $\mathbb{Z}^+ = \{1, 2, \ldots\} \subseteq \mathbb{N}$ (thus satisfying both the $\mathbb{N} = \{0, 1, \ldots\}$ convention of Haase & Kiefer and the $\mathbb{Z}^+$ convention of Garey & Johnson `[SP20]`/`[SP21]`):

- **`KthLargestSubset` (`[SP20]`):** Given a finite set $X = \{x_1, \ldots, x_m\} \subseteq \mathbb{N}$ (pairwise distinct integers) and $K, B \in \mathbb{N}$, decide whether
  $$\#\left\{ Y \subseteq X : \sum_{x \in Y} x \le B \right\} \ge K.$$
- **`KthLargestMTuple` (`[SP21]`):** Given finite sets $X_1, \ldots, X_m \subseteq \mathbb{N}$ and $K, B \in \mathbb{N}$, decide whether
  $$\#\left\{ (x_1, \ldots, x_m) \in X_1 \times \cdots \times X_m : \sum_{i=1}^m x_i \ge B \right\} \ge K.$$
- **`SetSubsetSum`:** Given a finite set $A = \{a_1, \ldots, a_n\} \subseteq \mathbb{Z}^+$ (pairwise distinct positive integers) and $T \in \mathbb{N}$, decide whether $\#\{S \subseteq A : \sum_{a \in S} a = T\} \ge 1$.
- **`MajSAT`** (as in `pp-completeness.tex`, L204–206, citing Gill 1977 and Papadimitriou 1994): Given a Boolean formula $\phi$ over Boolean variables $x_1, \ldots, x_N$ ($N \ge 1$), decide whether
  $$\#\mathrm{sat}(\phi) := \#\left\{ \alpha \in \{0,1\}^N : \phi(\alpha) = 1 \right\} \ge 2^{N-1} + 1.$$
  *(For completeness, if $N = 0$ then $\phi$ is a constant formula evaluated directly in polynomial time.)*

All integers are encoded in binary.

---

## 1. The Master Counting Identity & $\mathrm{NP}$-Hardness of `[SP20]` under $\le_m^p$

**Lemma 1 (Exact Complement-Mirroring Identity).** Let $A = \{a_1, \ldots, a_n\} \subseteq \mathbb{Z}^+$ be a set of $n \ge 1$ pairwise distinct positive integers, let $W := \sum_{i=1}^n a_i$, and let $T \in \mathbb{N}$ satisfy $0 < T < W$ and $2T \ge W$. Define
$$H := 4T - 2W + 1, \qquad X := \{2a_1, \ldots, 2a_n, H\}, \qquad B := 2T + 1.$$
Then:
1. $H \in \mathbb{Z}^+$ is odd, $X \subseteq \mathbb{Z}^+$ is a set of $n + 1$ pairwise distinct positive integers, and $B \in \mathbb{Z}^+$.
2. The subset count satisfies the exact identity
   $$\#\left\{ Y \subseteq X : \sum_{x \in Y} x \le B \right\} = 2^n + \#\left\{ S \subseteq A : \sum_{a \in S} a = T \right\}.$$
3. For the $m$-tuple instance with $m := n + 1$, $X_i := \{1, 2a_i + 1\}$ ($1 \le i \le n$), $X_{n+1} := \{1, H + 1\}$, and $B' := 2T + n + 1$, every $X_i \subseteq \mathbb{Z}^+$ has size $2$, $B' \in \mathbb{Z}^+$, and
   $$\#\left\{ (x_1, \ldots, x_{n+1}) \in X_1 \times \cdots \times X_{n+1} : \sum_{i=1}^{n+1} x_i \ge B' \right\} = 2^n + \#\left\{ S \subseteq A : \sum_{a \in S} a = T \right\}.$$

*Proof.*
(1) Since $2T \ge W$, we have $H = 2(2T - W) + 1 \ge 1$ and $H$ is odd. Because $a_1, \ldots, a_n \in \mathbb{Z}^+$ are pairwise distinct, $2a_1, \ldots, 2a_n$ are $n$ pairwise distinct positive **even** integers. Hence $H \notin \{2a_1, \ldots, 2a_n\}$, so $|X| = n + 1$ and $X \subseteq \mathbb{Z}^+$. Clearly $B = 2T + 1 \ge 3$.

(2) Write $[n] := \{1, \ldots, n\}$ and identify subsets $S \subseteq [n]$ with subsets $\{a_i : i \in S\} \subseteq A$ (a bijection since the $a_i$ are distinct). Partition all $2^{n+1}$ subsets $Y \subseteq X$ into two disjoint families according to whether $H \in Y$:
- **Family 1 ($H \notin Y$):** $Y = \{2a_i : i \in S\}$ for a unique $S \subseteq [n]$. Then
  $$\sum_{x \in Y} x \le B \iff 2\sum_{i \in S} a_i \le 2T + 1 \iff \sum_{i \in S} a_i \le T,$$
  because $\sum_{i \in S} a_i$ and $T$ are integers (an even integer is at most $2T+1$ iff it is at most $2T$).
- **Family 2 ($H \in Y$):** $Y = \{2a_i : i \in S\} \cup \{H\}$ for a unique $S \subseteq [n]$. Then
  $$\begin{aligned}
  \sum_{x \in Y} x \le B
  &\iff (4T - 2W + 1) + 2\sum_{i \in S} a_i \le 2T + 1 \\
  &\iff 2\sum_{i \in S} a_i \le 2W - 2T \\
  &\iff \sum_{i \in S} a_i \le W - T \\
  &\iff W - \sum_{i \in S} a_i \ge T \iff \sum_{i \in [n] \setminus S} a_i \ge T.
  \end{aligned}$$
  Applying the complement bijection $S \mapsto S' := [n] \setminus S$ on $2^{[n]}$, Family 2 contains exactly $\#\{S' \subseteq [n] : \sum_{i \in S'} a_i \ge T\}$ subsets.

Adding the two disjoint counts and partitioning $2^{[n]}$ by whether $\sum_{i \in S} a_i$ is $< T$, $= T$, or $> T$:
$$\begin{aligned}
\#\left\{ Y \subseteq X : \sum_{x \in Y} x \le B \right\}
&= \#\left\{ S \subseteq [n] : \sum_{i \in S} a_i \le T \right\} + \#\left\{ S' \subseteq [n] : \sum_{i \in S'} a_i \ge T \right\} \\
&= \Bigl(\#\{S : \textstyle\sum_{i \in S} a_i < T\} + \#\{S : \sum_{i \in S} a_i = T\} + \#\{S : \sum_{i \in S} a_i > T\}\Bigr) \\
&\qquad + \#\{S : \textstyle\sum_{i \in S} a_i = T\} \\
&= 2^n + \#\left\{ S \subseteq A : \sum_{a \in S} a = T \right\}.
\end{aligned}$$

(3) Since $a_i \ge 1$ and $H \ge 1$, each $X_i$ consists of two distinct positive integers, and $B' = 2T + n + 1 \ge 1$. Subtracting $1$ from each coordinate is a bijection between $X_1 \times \cdots \times X_{n+1}$ and $\{0, 2a_1\} \times \cdots \times \{0, 2a_n\} \times \{0, H\}$ under which $\sum_{i=1}^{n+1} x_i \ge 2T + n + 1$ holds iff $\sum_{i=1}^{n+1} y_i \ge 2T$. Partition by $y_{n+1} \in \{0, H\}$, indexing $(y_1, \ldots, y_n)$ by $S := \{i \in [n] : y_i = 2a_i\}$:
- **Case $y_{n+1} = 0$:** $2\sum_{i \in S} a_i \ge 2T \iff \sum_{i \in S} a_i \ge T$.
- **Case $y_{n+1} = H$:** $(4T - 2W + 1) + 2\sum_{i \in S} a_i \ge 2T \iff 2\sum_{i \in S} a_i \ge 2W - 2T - 1 \iff 2\sum_{i \in S} a_i \ge 2W - 2T$ (by parity, as both $2\sum_{i \in S} a_i$ and $2W - 2T$ are even integers) $\iff \sum_{i \in S} a_i \ge W - T \iff \sum_{i \in [n] \setminus S} a_i \le T$.

Re-indexing $S' := [n] \setminus S$ and summing the two disjoint counts gives again
$$\#\left\{ S \subseteq [n] : \sum_{i \in S} a_i \ge T \right\} + \#\left\{ S' \subseteq [n] : \sum_{i \in S'} a_i \le T \right\} = 2^n + \#\left\{ S \subseteq A : \sum_{a \in S} a = T \right\}. \quad \square$$

---

**Theorem 1 ($\mathrm{NP}$-hardness of `[SP20]` under $\le_m^p$).** There is a polynomial-time many-one reduction from `SetSubsetSum` to `KthLargestSubset` (`[SP20]`). Consequently, `[SP20]` is $\mathrm{NP}$-hard under polynomial-time many-one reductions (answering Haase & Kiefer `intro.tex` L26–28 / Homer & Selman 2011, p. 148).

*Proof.* Given a `SetSubsetSum` instance $(A, T)$ with $A = \{a_1, \ldots, a_n\} \subseteq \mathbb{Z}^+$ and $T \in \mathbb{N}$, compute $W := \sum_{i=1}^n a_i$.
- If $T = 0$ or $T = W$, then $\emptyset$ or $A$ respectively witnesses a yes-instance; output the fixed yes-instance $(X, B, K) = (\{1\}, 1, 1)$ (which has count $2 \ge 1$).
- If $T > W$, no subset sums to $T$; output the fixed no-instance $(X, B, K) = (\{1\}, 1, 3)$ (which has count $2 < 3$).
- Otherwise $0 < T < W$ (forcing $n \ge 1$). Set
  $$T^* := \begin{cases} T & \text{if } 2T \ge W, \\ W - T & \text{if } 2T < W. \end{cases}$$
  When $2T < W$, the bijection $S \mapsto A \setminus S$ preserves the exact count of subsets summing to $T$, since $\sum_{a \in A \setminus S} a = W - \sum_{a \in S} a$, and satisfies $0 < T^* < W$ and $2T^* = 2W - 2T > W$. Thus in both cases $0 < T^* < W$, $2T^* \ge W$, and $\#\{S \subseteq A : \sum_{a \in S} a = T^*\} = \#\{S \subseteq A : \sum_{a \in S} a = T\}$.
- Apply Lemma 1(1)–(2) to $(A, T^*)$ to obtain $H = 4T^* - 2W + 1$, $X = \{2a_1, \ldots, 2a_n, H\}$, $B = 2T^* + 1$, and set
  $$K := 2^n + 1.$$

By Lemma 1(2),
$$\#\left\{ Y \subseteq X : \sum_{x \in Y} x \le B \right\} = 2^n + \#\left\{ S \subseteq A : \sum_{a \in S} a = T \right\} \ge 2^n + 1 \iff \#\left\{ S \subseteq A : \sum_{a \in S} a = T \right\} \ge 1.$$
Note $1 \le K = 2^n + 1 \le 2^{n+1} = 2^{|X|}$ (since $n \ge 1$). In binary encoding, $H \le 2W + 1$, $B \le 2W - 1$, and $K$ uses $n + 1$ bits, so $(X, B, K)$ is computed in time polynomial in the input size.

Since `SetSubsetSum` is $\mathrm{NP}$-complete (for completeness, Lemma 2 below gives a self-contained parsimonious polynomial-time reduction from arbitrary Boolean formulas $\mathrm{SAT}$ to `SetSubsetSum`, bypassing even any distinction between set and multiset `SubsetSum`), `[SP20]` is $\mathrm{NP}$-hard under $\le_m^p$. $\square$

*(Remark: The exact same reduction with Lemma 1(3) and $K = 2^n + 1$ proves `SetSubsetSum` $\le_m^p$ `[SP21]`. Both are strictly strengthened by Theorem 2 below.)*

---

## 2. Self-Contained Parsimonious Reduction `SAT` $\to$ `SetSubsetSum`

To make both Theorem 1 and Theorem 2 completely self-contained (and to guarantee pairwise distinct positive integers $a_i$ regardless of unconstrained variables, tautologies, or duplicate literals), we include the explicit Tseitin + carry-free base-$7$ Sipser reduction.

**Lemma 2 (Parsimonious Reduction to `SetSubsetSum`).** There is a polynomial-time computable function mapping any Boolean formula $\phi$ over variables $x_1, \ldots, x_N$ ($N \ge 1$; grammar: variables $x_i$, constants $0, 1$, and connectives $\neg, \land, \lor, \to, \leftrightarrow$) to a `SetSubsetSum` instance $(A, T)$ with $A \subseteq \mathbb{Z}^+$ of size $n := |A| \ge 3N$, $W := \sum_{a \in A} a$, $0 < T < W$, $2T \ge W$, and
$$\#\left\{ S \subseteq A : \sum_{a \in S} a = T \right\} = \#\mathrm{sat}(\phi).$$

*Proof.*
**Step 1 (Parsimonious Tseitin transformation to at-most-3-CNF).** Keep the original variables $x_1, \ldots, x_N$ as $y_1, \ldots, y_N$. Traversing the syntax tree of $\phi$ bottom-up, assign a wire literal $w_u$ to each subformula node $u$:
- If $u$ is a variable $x_i$, set $w_u := x_i$ (no fresh variable).
- Otherwise introduce a fresh variable $z_u$ (appended to $y_{N+1}, \ldots, y_{N'}$), set $w_u := z_u$, and emit clauses enforcing $z_u \leftrightarrow \mathrm{op}(\text{children})$:
  - $u = 0$: $(\neg z_u)$;
  - $u = 1$: $(z_u)$;
  - $u = \neg v$: $(\neg z_u \lor \neg w_v),\; (z_u \lor w_v)$;
  - $u = v_1 \land v_2$: $(\neg z_u \lor w_{v_1}),\; (\neg z_u \lor w_{v_2}),\; (z_u \lor \neg w_{v_1} \lor \neg w_{v_2})$;
  - $u = v_1 \lor v_2$: $(z_u \lor \neg w_{v_1}),\; (z_u \lor \neg w_{v_2}),\; (\neg z_u \lor w_{v_1} \lor w_{v_2})$;
  - $u = v_1 \to v_2$: $(\neg z_u \lor \neg w_{v_1} \lor w_{v_2}),\; (z_u \lor w_{v_1}),\; (z_u \lor \neg w_{v_2})$;
  - $u = v_1 \leftrightarrow v_2$: $(\neg z_u \lor \neg w_{v_1} \lor w_{v_2}),\; (\neg z_u \lor w_{v_1} \lor \neg w_{v_2}),\; (z_u \lor w_{v_1} \lor w_{v_2}),\; (z_u \lor \neg w_{v_1} \lor \neg w_{v_2})$.
- Finally emit the root unit clause $(w_{\mathrm{root}})$.

Let $\psi$ be the resulting conjunction of clauses $C_1, \ldots, C_M$ over $y_1, \ldots, y_{N'}$. Clearly $N' \ge N \ge 1$, $M \ge 1$, each clause $C_j$ has width $k_j \in \{1, 2, 3\}$ (counting literal occurrences), and $N', M = O(|\phi|)$. (Check of $u = v_1 \to v_2$: if $(w_{v_1}, w_{v_2}) = (1, 0)$ then the first clause forces $z_u = 0$; otherwise the second or third clause forces $z_u = 1$. Check of $u = v_1 \leftrightarrow v_2$: if $w_{v_1} = w_{v_2}$ then the third or fourth clause forces $z_u = 1$; if $w_{v_1} \neq w_{v_2}$ then the first or second clause forces $z_u = 0$. Similarly $\neg, \land, \lor, 0, 1$ force the unique truth value of $z_u$.) Hence every assignment $\alpha \in \{0, 1\}^N$ extends **uniquely** to an assignment $\hat{\alpha} \in \{0, 1\}^{N'}$ satisfying all gate equivalence clauses, and $\hat{\alpha}$ satisfies $(w_{\mathrm{root}})$ iff $\phi(\alpha) = 1$. Therefore $\#\mathrm{sat}(\psi) = \#\mathrm{sat}(\phi)$.

**Step 2 (Carry-free base-$7$ Sipser reduction to `SetSubsetSum`).** Use $D := 2N' + M$ base-$7$ digit positions:
- Two variable columns $\mathrm{col}(i, 1) := 2(i - 1)$ and $\mathrm{col}(i, 2) := 2(i - 1) + 1$ for each $i \in \{1, \ldots, N'\}$;
- One clause column $\mathrm{col}_C(j) := 2N' + (j - 1)$ for each $j \in \{1, \ldots, M\}$.

For each variable $y_i$ and clause $C_j$, let $\mathrm{occ}^+(i, j)$ (resp. $\mathrm{occ}^-(i, j)$) be the number of occurrences of literal $y_i$ (resp. $\neg y_i$) in $C_j$. Define the elements of $A$:
- For each $i \in \{1, \ldots, N'\}$:
  $$t_i := 7^{\mathrm{col}(i,1)} + 7^{\mathrm{col}(i,2)} + \sum_{j=1}^M \mathrm{occ}^+(i, j)\, 7^{\mathrm{col}_C(j)},$$
  $$f_i := 7^{\mathrm{col}(i,1)} + 2 \cdot 7^{\mathrm{col}(i,2)} + \sum_{j=1}^M \mathrm{occ}^-(i, j)\, 7^{\mathrm{col}_C(j)},$$
  $$d_i := 7^{\mathrm{col}(i,2)}.$$
- For each clause $j \in \{1, \ldots, M\}$ of width $k_j \in \{1, 2, 3\}$:
  - if $k_j = 1$: no slack elements, target digit $\tau_j := 1$;
  - if $k_j = 2$: one slack $s_{j,1} := 7^{\mathrm{col}_C(j)}$, target digit $\tau_j := 2$;
  - if $k_j = 3$: two slacks $s_{j,1} := 7^{\mathrm{col}_C(j)}$ and $s_{j,2} := 2 \cdot 7^{\mathrm{col}_C(j)}$, target digit $\tau_j := 4$.

Set the target to
$$T := \sum_{i=1}^{N'} \bigl(7^{\mathrm{col}(i,1)} + 2 \cdot 7^{\mathrm{col}(i,2)}\bigr) + \sum_{j=1}^M \tau_j\, 7^{\mathrm{col}_C(j)}.$$

We verify every required property:
- **Positivity and pairwise distinctness:** Every element of $A$ has nonnegative integer coefficients and at least one positive coefficient, so $A \subseteq \mathbb{Z}^+$. Since $\mathrm{occ}^\pm(i, j) \le k_j \le 3 < 7$, the displayed coefficients are the exact base-$7$ digits. In the column pair $(\mathrm{col}(i,1), \mathrm{col}(i,2))$, the element $t_i$ has digits $(1, 1)$, $f_i$ has $(1, 2)$, $d_i$ has $(0, 1)$, and every other element of $A$ (for $i' \neq i$ or any slack) has $(0, 0)$. Every slack $s_{j,r}$ ($r \in \{1, 2\}$) has digit $0$ in all variable columns, digit $r$ in $\mathrm{col}_C(j)$, and digit $0$ in all other clause columns. Thus all elements of $A$ are **pairwise distinct**, and $n := |A| = 3N' + \sum_{j=1}^M (k_j - 1) \ge 3N' \ge 3N$.
- **Zero carries in base $7$:** Summing the digits of *all* elements of $A$ column by column gives:
  - $\mathrm{col}(i, 1)$: $1 + 1 = 2 \le 6$;
  - $\mathrm{col}(i, 2)$: $1 + 2 + 1 = 4 \le 6$;
  - $\mathrm{col}_C(j)$: $k_j + (k_j\text{-slack sum}) \in \{1+0,\, 2+1,\, 3+3\} = \{1, 3, 6\}$, all $\le 6$.
  Therefore no carries ever occur when summing any subset $S \subseteq A$ in base $7$, so $\sum_{a \in S} a = T$ iff the sum of digits of $S$ equals the target digit of $T$ in every column independently.
- **Bounds $0 < T < W$ and $2T \ge W$:** Let $W_c, T_c$ denote the column-$c$ digits of $W = \sum_{a \in A} a$ and $T$. Every $T_c \ge 1$ so $T > 0$. In $\mathrm{col}(i, 1)$, $T_c = 1 < 2 = W_c$ (so $T < W$ and $2T_c = W_c$). In $\mathrm{col}(i, 2)$, $T_c = 2 < 4 = W_c$ (so $2T_c = W_c$). In $\mathrm{col}_C(j)$, $(T_c, W_c) \in \{(1, 1), (2, 3), (4, 6)\}$, so $2T_c \ge W_c$ in every case. Summing over all columns with weights $7^c$ yields $0 < T < W$ and $2T \ge W$.
- **Exact parsimonious bijection:**
  - In variable columns $(\mathrm{col}(i,1), \mathrm{col}(i,2))$ with target $(1, 2)$, checking all $8$ subsets of $\{t_i, f_i, d_i\}$ gives sums $(0,0), (0,1), (1,1), (1,2), (1,2), (1,3), (2,3), (2,4)$ for $\emptyset, \{d_i\}, \{t_i\}, \{t_i, d_i\}, \{f_i\}, \{f_i, d_i\}, \{t_i, f_i\}, \{t_i, f_i, d_i\}$ respectively. Thus exactly two local selections match $(1, 2)$: $\{t_i, d_i\}$ (encode $\hat{\alpha}(y_i) = 1$) and $\{f_i\}$ (encode $\hat{\alpha}(y_i) = 0$).
  - Given the variable selection encoding $\hat{\alpha} \in \{0, 1\}^{N'}$, the contribution of the selected variable elements to clause column $\mathrm{col}_C(j)$ is precisely $u_j(\hat{\alpha}) \in \{0, \ldots, k_j\}$, the number of true literal occurrences in $C_j$. For each width $k_j \in \{1, 2, 3\}$:
    - $k_j = 1$ ($\tau_j = 1$, slack sums $\{0\}$): $u_j = 0$ has $0$ matches; $u_j = 1$ matches uniquely with $\emptyset$.
    - $k_j = 2$ ($\tau_j = 2$, slack sums $\{0, 1\}$ uniquely realized by $\emptyset, \{s_{j,1}\}$): $u_j = 0$ has $0$ matches; $u_j = 1$ matches uniquely with $\{s_{j,1}\}$; $u_j = 2$ matches uniquely with $\emptyset$.
    - $k_j = 3$ ($\tau_j = 4$, slack sums $\{0, 1, 2, 3\}$ uniquely realized by $\emptyset, \{s_{j,1}\}, \{s_{j,2}\}, \{s_{j,1}, s_{j,2}\}$): $u_j = 0$ has $0$ matches; $u_j = 1$ matches uniquely with $\{s_{j,1}, s_{j,2}\}$; $u_j = 2$ matches uniquely with $\{s_{j,2}\}$; $u_j = 3$ matches uniquely with $\{s_{j,1}\}$.
  Hence each satisfying assignment $\hat{\alpha}$ of $\psi$ corresponds to a **unique** subset $S \subseteq A$ with $\sum_{a \in S} a = T$, and each falsifying assignment corresponds to none. Thus $\#\{S \subseteq A : \sum_{a \in S} a = T\} = \#\mathrm{sat}(\psi) = \#\mathrm{sat}(\phi)$.
- **Polynomial time:** $D = O(|\phi|)$, $n \le 3N' + 2M = O(|\phi|)$, and each integer in $A$ and $T$ is strictly less than $7^D$ (at most $\lceil D \log_2 7 \rceil = O(|\phi|)$ bits), so the output size and construction time are $O(|\phi|^2)$. $\square$

---

## 3. $\mathrm{PP}$-Completeness of `[SP20]` and `[SP21]` under $\le_m^p$

**Theorem 2 ($\mathrm{PP}$-completeness under $\le_m^p$).** Both the $K$th largest subset problem (`[SP20]`) and the $K$th largest $m$-tuple problem (`[SP21]`) are $\mathrm{PP}$-complete under polynomial-time many-one reductions ($\le_m^p$). In particular, both are $\mathrm{NP}$-hard and $\mathrm{coNP}$-hard under $\le_m^p$.

*Proof.*
**Membership in $\mathrm{PP}$.** Established by Haase & Kiefer (`arXiv:1501.06729v2`, **Theorem 3**, `pp-completeness.tex` L170–200, using **Lemma 1**):
- For `[SP20]`, pick $Y \subseteq X$ uniformly at random and accept iff $\sum_{x \in Y} x \le B$; the instance is a yes-instance iff the acceptance probability is at least $K / 2^{|X|}$ (handling trivial cases $K = 0$ and $K > 2^{|X|}$ directly so the threshold lies in $(0, 1)$).
- For `[SP21]`, pick $(x_1, \ldots, x_m) \in X_1 \times \cdots \times X_m$ uniformly at random (using biases $1 / |X_i|$) and accept iff $\sum_{i=1}^m x_i \ge B$; the instance is a yes-instance iff the acceptance probability is at least $K / \prod_{i=1}^m |X_i|$ (handling $K = 0$, empty product, and $K > \prod_i |X_i|$ directly).

**$\mathrm{PP}$-hardness under $\le_m^p$.** We reduce from `MajSAT` (PP-complete under $\le_m^p$; Gill 1977, Papadimitriou 1994; `pp-completeness.tex` L204–206). Given a Boolean formula $\phi$ over $N$ variables:
- If $N = 0$, evaluate the constant formula $\phi$ directly in polynomial time and emit a fixed yes-instance ($X = \{1\}, B = 1, K = 1$ for `[SP20]`; $X_1 = \{1, 2\}, B' = 1, K = 1$ for `[SP21]`) or fixed no-instance ($K = 3$ in both cases).
- Otherwise $N \ge 1$. Apply Lemma 2 to obtain $(A, T)$ with $A = \{a_1, \ldots, a_n\} \subseteq \mathbb{Z}^+$ pairwise distinct, $n \ge 3N$, $W = \sum_{i=1}^n a_i$, $0 < T < W$, $2T \ge W$, and $\#\{S \subseteq A : \sum_{a \in S} a = T\} = \#\mathrm{sat}(\phi)$. Set
  $$K := 2^n + 2^{N-1} + 1.$$
  Notice $1 \le K \le 2^{n+1}$, since $n \ge 3N \ge N + 2$ implies $2^{N-1} + 1 < 2^n$. (For the weak-majority variant $\#\mathrm{sat}(\phi) \ge 2^{N-1}$, simply take $K := 2^n + 2^{N-1}$.)
  - **For `[SP20]`:** Apply Lemma 1(1)–(2) to obtain $(X, B)$ with $X = \{2a_1, \ldots, 2a_n, H\}$, $H = 4T - 2W + 1$, $B = 2T + 1$, and output $(X, B, K)$. Then
    $$\#\left\{ Y \subseteq X : \sum_{x \in Y} x \le B \right\} = 2^n + \#\mathrm{sat}(\phi) \ge 2^n + 2^{N-1} + 1 \iff \#\mathrm{sat}(\phi) \ge 2^{N-1} + 1 \iff \phi \in \mathrm{MajSAT}.$$
  - **For `[SP21]`:** Apply Lemma 1(3) to obtain $X_i = \{1, 2a_i + 1\}$ ($1 \le i \le n$), $X_{n+1} = \{1, H + 1\}$, $B' = 2T + n + 1$, and output $(X_1, \ldots, X_{n+1}, B', K)$. Then
    $$\#\left\{ (x_1, \ldots, x_{n+1}) \in \prod_{i=1}^{n+1} X_i : \sum_{i=1}^{n+1} x_i \ge B' \right\} = 2^n + \#\mathrm{sat}(\phi) \ge 2^n + 2^{N-1} + 1 \iff \#\mathrm{sat}(\phi) \ge 2^{N-1} + 1 \iff \phi \in \mathrm{MajSAT}.$$

In both reductions, all output integers are strictly positive (`>= 1`), all sets are duplicate-free, $n = O(|\phi|)$, $H \le 2W + 1$, $B, B' \le 2W + n + 1$, and $K \le 2^{n+1}$, so the reduction runs in polynomial time in $|\phi|$ under binary encoding. Finally, $\mathrm{NP} \subseteq \mathrm{PP}$ and $\mathrm{coNP} \subseteq \mathrm{PP}$ (Gill 1977) immediately imply $\mathrm{NP}$-hardness and $\mathrm{coNP}$-hardness of both `[SP20]` and `[SP21]` under $\le_m^p$. $\square$

---

## 4. Machine-Verification Summary

See `verify.py` (pure Python stdlib, exact integer arithmetic, zero floating point, invoked via `.venv/bin/python -B -W error -u verify.py`):
- **Suite 1 (`Lemma 1` & `Theorem 1`):** Exhaustively checks `H > 0`, `H` odd, pairwise distinctness and positivity of `X` and all `X_i`, `1 <= K <= 2^{n+1}`, and exact identity `count_sp20 == count_sp21 == 2^n + exact_ss_count` on edge cases (`n=1`, `T=0`, `T=W`, `T>W`, `2T < W`, `2T = W`, `2T > W`, `0/1/2+` solutions) plus 200 deterministic random `SetSubsetSum` instances with `n in {1..10}`.
- **Suite 2 (`Lemma 2`, Tseitin + base-7 Sipser):** Exhaustively verifies exact Tseitin equisatisfiability/parsimony, base-`7` digit bounds (`<= 6`), zero-carry column sums, positivity & pairwise distinctness of `A`, `n >= 3N`, `0 < T < W`, `2T >= W`, and exact equality `#{S subseteq A : sum S = T} == #sat(phi)` across constants (`0`, `1`), unconstrained variables, duplicate subformulas, tautologies, unsatisfiable formulas, `->`, `<->`, and 100 deterministic random Boolean formulas over `N in {1..4}`.
- **Suite 3 (`Theorem 2`, end-to-end `MajSAT -> [SP20]` and `MajSAT -> [SP21]`):** Verifies the full composed reductions across all `11/11` structured cases (including `N=0` constants and exact threshold boundaries `#sat == 2^{N-1}` -> NO and `#sat == 2^{N-1} + 1` -> YES, using brute-force enumeration for `len(X) <= 13` and exact integer DP for `14 <= len(X) <= 24`, asserting `checked_cases == len(test_cases)` so nothing is skipped), `6` small CNFs by brute force, `30` deterministic random formulas over `N in {1..3}` (`len(X) <= 16`) by exact integer DP, and an extra brute-force check on the `N=2` `or`-formula (`len(X) = 14`, `16,384` subsets). Inline `PP`-threshold sanity checks (`0 < K < 2^{|X|}` and `0 < K < prod |X_i|`) run inside `maj_sat_reduce` and Suites 1 and 3.

---

## References

- C. Haase and S. Kiefer, *The complexity of the $K$th largest subset problem and related problems*, *Inf. Process. Lett.* **116**(2):111–115, Feb. 2016, `doi:10.1016/j.ipl.2015.09.015` (`arXiv:1501.06729v2`).
- D. S. Johnson and S. D. Kashdan, *Lower Bounds for Selection in $X + Y$ and Other Multisets*, *J. ACM* **25**(4):556–570, Oct. 1978, `doi:10.1145/322092.322097`.
- D. B. Johnson and T. Mizoguchi, *Selecting the $K$th Element in $X + Y$ and $X_1 + X_2 + \cdots + X_m$*, *SIAM J. Comput.* **7**(2):147–153, May 1978, `doi:10.1137/0207013`.
- M. R. Garey and D. S. Johnson, *Computers and Intractability: A Guide to the Theory of NP-Completeness*, W. H. Freeman, 1979 (pp. 115, 225, `[SP20]`/`[SP21]`).
- S. Homer and A. L. Selman, *Computability and Complexity Theory*, 2nd ed., Springer, 2011 (p. 148), `doi:10.1007/978-1-4614-0682-2`.
- J. Gill, *Computational Complexity of Probabilistic Turing Machines*, *SIAM J. Comput.* **6**(4):675–695, Dec. 1977, `doi:10.1137/0206049`.
- C. H. Papadimitriou, *Computational Complexity*, Addison-Wesley, 1994.
