# Proof: Polynomial Kernels for Lobbying Parameterized by $(m, k')$ and $(t, k')$

**Problem Reference:** Robert Bredereck, Jiehua Chen, Sepp Hartung, Stefan Kratsch, Rolf Niedermeier, Ondřej Suchý, and Gerhard J. Woeginger, *A Multivariate Complexity Analysis of Lobbying in Multiple Referenda*, *Journal of Artificial Intelligence Research* **50** (2014), 409–446, Section 4 (p. 423), Table 1 (p. 414), and Section 7 (p. 442).

## Definitions

Given a binary matrix $A \in \{0, 1\}^{n \times m}$ and an integer $k \ge 0$, **Lobbying** asks whether there exists a subset $S \subseteq \{1, \dots, n\}$ of size $|S| \le k$ such that after setting $A_{i, j} := 1$ for all $i \in S$ and $j \in \{1, \dots, m\}$, every column $j \in \{1, \dots, m\}$ contains strictly more $1$s than $0$s.

For $n \ge 1$, let $T := \lceil (n + 1)/2 \rceil$. For any integer $c$, we have $c > n - c \iff 2c \ge n + 1 \iff c \ge T$. Note also the exact identities:
$$T = \lfloor n/2 \rfloor + 1, \qquad n - T = \lfloor (n - 1)/2 \rfloor, \qquad n - (T - 1) = \lceil n/2 \rceil.$$
(Indeed, writing $n = 2q$ gives $T = q + 1$, $n - T = q - 1 = \lfloor (2q - 1)/2 \rfloor$, and $n - (T - 1) = q = \lceil 2q/2 \rceil$; writing $n = 2q + 1$ gives $T = q + 1$, $n - T = q = \lfloor 2q/2 \rfloor$, and $n - (T - 1) = q + 1 = \lceil (2q + 1)/2 \rceil$.)

Define:
- $k' := \max(0, T - k)$ for $n \ge 1$ (the below-guarantee parameter, since $k \ge T$ is trivially a yes-instance; in the proof we also write $T - k$ directly when $T - k \ge 1$), and $k' := 0$ when $n = 0$;
- $t := \max_{1 \le i \le n} \big|\{j \in \{1, \dots, m\} : A_{i, j} = 0\}\big|$ for $n \ge 1, m \ge 1$ (the maximum number of $0$s per row), and $t := 0$ whenever $n = 0$ or $m = 0$.

(For completeness, if $n = 0$ then the instance is a yes-instance iff $m = 0$.)

## Theorem

**Theorem 1.** *There is an $O(nm + n + \log(k + 2))$-time (linear in the input size) kernelization algorithm for **Lobbying** that, on any instance $(A, k)$ with $A \in \{0, 1\}^{n \times m}$ and $k \ge 0$, outputs an equivalent instance $(A_{\mathrm{out}}, k_{\mathrm{out}})$ with $n_{\mathrm{out}}$ rows, $m_{\mathrm{out}}$ columns, maximum $0$s per row $t_{\mathrm{out}}$, and below-guarantee parameter $k'_{\mathrm{out}}$ such that:*
1. *(Parameter monotonicity)* $m_{\mathrm{out}} \le m$, $t_{\mathrm{out}} \le t$, and $k'_{\mathrm{out}} \le k'$;
2. *(Polynomial size in $(m, k')$)* $n_{\mathrm{out}} m_{\mathrm{out}} \le \max\bigl(1,\; 2m(m - 1)k'\bigr)$, and total encoding size is $O(m^2 k' + 1)$ bits;
3. *(Polynomial size in $(t, k')$)* $n_{\mathrm{out}} m_{\mathrm{out}} \le \max\bigl(1,\; 4t(2t - 1)k'\bigr)$, and total encoding size is $O(t^2 k' + 1)$ bits.

In particular, **Lobbying** admits a polynomial kernel with respect to both $(m, k')$ and $(t, k')$.

## Proof

Define the five constant-size canonical instances:
- $I_{\mathrm{YES}}^{(1)} := (A = (1) \in \{0, 1\}^{1 \times 1},\; k_{\mathrm{out}} = 0)$, which is a yes-instance with $n_{\mathrm{out}} = 1$, $m_{\mathrm{out}} = 1$, $t_{\mathrm{out}} = 0$, and $k'_{\mathrm{out}} = 1$;
- $I_{\mathrm{YES}}^{(0)} := (A \in \{0, 1\}^{1 \times 0},\; k_{\mathrm{out}} = 1)$, which is a yes-instance with $n_{\mathrm{out}} = 1$, $m_{\mathrm{out}} = 0$, $t_{\mathrm{out}} = 0$, and $k'_{\mathrm{out}} = 0$;
- $I_{\mathrm{YES}}^{(1,0)} := (A = (1) \in \{0, 1\}^{1 \times 1},\; k_{\mathrm{out}} = 1)$, which is a yes-instance with $n_{\mathrm{out}} = 1$, $m_{\mathrm{out}} = 1$, $t_{\mathrm{out}} = 0$, and $k'_{\mathrm{out}} = 0$;
- $I_{\mathrm{NO}} := (A = (0) \in \{0, 1\}^{1 \times 1},\; k_{\mathrm{out}} = 0)$, which is a no-instance with $n_{\mathrm{out}} = 1$, $m_{\mathrm{out}} = 1$, $t_{\mathrm{out}} = 1$, and $k'_{\mathrm{out}} = 1$;
- $I_{\mathrm{NO}}^{(0)} := (A \in \{0, 1\}^{0 \times 1},\; k_{\mathrm{out}} = 0)$, which is a no-instance with $n_{\mathrm{out}} = 0$, $m_{\mathrm{out}} = 1$, $t_{\mathrm{out}} = 0$, and $k'_{\mathrm{out}} = 0$.

### Step 1: Reduction Rules

Given $(A, k)$ with $n \ge 0$, $m \ge 0$, and $k \ge 0$:

- **Rule 0 (Empty matrix, empty columns, or guarantee reached).**
  - If $n = 0$ and $m = 0$, return $I_{\mathrm{YES}}^{(0)}$ (vacuously a yes-instance; $m_{\mathrm{out}} = 0 = m$, $t_{\mathrm{out}} = 0 = t$, $k'_{\mathrm{out}} = 0 = k'$).
  - If $n = 0$ and $m \ge 1$, return $I_{\mathrm{NO}}^{(0)}$ (no rows exist to give any column a strict majority of $1$s; $m_{\mathrm{out}} = 1 \le m$, $t_{\mathrm{out}} = 0 = t$, $k'_{\mathrm{out}} = 0 = k'$).
  - Otherwise $n \ge 1$; set $T := \lceil (n + 1)/2 \rceil$ and $k'_{\mathrm{raw}} := T - k$ (so $k' = \max(0, k'_{\mathrm{raw}})$).
  - If $m = 0$, return $I_{\mathrm{YES}}^{(0)}$ (since vacuously every column has a majority of $1$s; $m_{\mathrm{out}} = 0 = m$, $t_{\mathrm{out}} = 0 = t$, $k'_{\mathrm{out}} = 0 \le k'$).
  - If $k'_{\mathrm{raw}} \le 0$ (i.e., $k \ge T$) and $m \ge 1$, return $I_{\mathrm{YES}}^{(1,0)}$. *Safeness:* modifying any $T$ rows (which exist since $T \le n$) sets all entries in those rows to $1$, giving at least $T$ ones in every column. Parameters: $m_{\mathrm{out}} = 1 \le m$, $t_{\mathrm{out}} = 0 \le t$, $k'_{\mathrm{out}} = 0 = k'$.

Henceforth $n \ge 1$, $m \ge 1$, $k' = k'_{\mathrm{raw}} = T - k \ge 1$, and $0 \le k = T - k' \le T - 1 < n$.

- **Rule 1 (Delete columns that already have a strict majority of $1$s).**
  Let $J := \{j \in \{1, \dots, m\} : \sum_{i=1}^n A_{i, j} < T\}$, and let $A' \in \{0, 1\}^{n \times m'}$ be the submatrix of $A$ restricted to columns in $J$, where $m' := |J| \le m$. Note $n$ and $k$ (hence $T$ and $k'$) are unchanged, and $t' := \max_{1 \le i \le n} |\{j \in J : A_{i, j} = 0\}| \le t$.
  - *Safeness:* Modifying a row replaces $0$s with $1$s and never decreases any column sum, so every column $j \notin J$ already contains at least $T$ ones and continues to do so regardless of which rows are modified. Thus $(A, k)$ is a yes-instance iff $(A', k)$ is a yes-instance.
  - If $m' = 0$, every column of $A$ already has at least $T$ ones, so return $I_{\mathrm{YES}}^{(1)}$ (parameters: $m_{\mathrm{out}} = 1 \le m$, $t_{\mathrm{out}} = 0 \le t$, $k'_{\mathrm{out}} = 1 \le k'$).

Henceforth $m' \ge 1$, $k' \ge 1$, and every column of $A'$ has at most $T - 1$ ones, hence at least $n - (T - 1) = \lceil n/2 \rceil \ge 1$ zeros. In particular, $t' \ge 1$ (so $t \ge 1$).

- **Reformulation via unmodified rows.**
  Since modifying additional rows never decreases any column sum and $k < n$, the instance $(A', k)$ has a valid subset $S \subseteq \{1, \dots, n\}$ of size $|S| \le k$ iff it has one of size $|S| = k$. Let $R := \{1, \dots, n\} \setminus S$ be the set of $n - k$ unmodified rows. After replacing every row in $S$ with $1^{m'}$, column $j \in \{1, \dots, m'\}$ contains
  $$|S| + \sum_{i \in R} A'_{i, j} = k + \sum_{i \in R} A'_{i, j}$$
  ones. Thus $(A', k)$ is a yes-instance iff there exists $R \subseteq \{1, \dots, n\}$ of size $|R| = n - k$ such that
  $$\sum_{i \in R} A'_{i, j} \ge T - k = k' \qquad \text{for every } j \in \{1, \dots, m'\}. \tag{$\star$}$$

- **Rule 2 (Column lacks $k'$ ones).**
  If there exists $j \in \{1, \dots, m'\}$ with $\sum_{i=1}^n A'_{i, j} < k'$, return $I_{\mathrm{NO}}$.
  - *Safeness:* For every $R \subseteq \{1, \dots, n\}$, we have $\sum_{i \in R} A'_{i, j} \le \sum_{i=1}^n A'_{i, j} < k'$, so $(\star)$ cannot hold. Parameters: $m_{\mathrm{out}} = 1 \le m' \le m$, $t_{\mathrm{out}} = 1 \le t' \le t$, $k'_{\mathrm{out}} = 1 \le k'$.

Henceforth every column $j \in \{1, \dots, m'\}$ satisfies $\sum_{i=1}^n A'_{i, j} \ge k'$.

- **Rule 3 (Sufficiently many rows).**
  If $n \ge 2(m' - 1)k' + 1$, return $I_{\mathrm{YES}}^{(1)}$.
  - *Safeness:* Because $n - 1 \ge 2(m' - 1)k'$ and $2(m' - 1)k'$ is an even integer,
    $$\lfloor (n - 1)/2 \rfloor \ge (m' - 1)k'.$$
    Adding $k'$ to both sides and using $n - T = \lfloor (n - 1)/2 \rfloor$ yields
    $$n - k = n - T + k' = \lfloor (n - 1)/2 \rfloor + k' \ge m' k'.$$
    Since Rule 2 did not apply, for each column $j \in \{1, \dots, m'\}$ we may choose a subset $R_j \subseteq \{1, \dots, n\}$ of size $|R_j| = k'$ such that $A'_{i, j} = 1$ for all $i \in R_j$. Define $U := \bigcup_{j=1}^{m'} R_j \subseteq \{1, \dots, n\}$. Then
    $$|U| \le \sum_{j=1}^{m'} |R_j| = m' k' \le n - k \le n,$$
    where the last inequality uses $k \ge 0$. Extending $U$ arbitrarily to a subset $R \subseteq \{1, \dots, n\}$ of size $|R| = n - k$, every column $j \in \{1, \dots, m'\}$ satisfies
    $$\sum_{i \in R} A'_{i, j} \ge \sum_{i \in R_j} A'_{i, j} = k'.$$
    Hence $(\star)$ holds, so $(A', k)$ (and therefore $(A, k)$) is a yes-instance. (In particular, when $m' = 1$, $2(m' - 1)k' + 1 = 1 \le n$, so Rule 3 always applies.) Parameters: $m_{\mathrm{out}} = 1 \le m' \le m$, $t_{\mathrm{out}} = 0 \le t' \le t$, $k'_{\mathrm{out}} = 1 \le k'$.

- **Output when no rule applies.** Return $(A', k)$.

### Step 2: Size Bounds and Running Time

When no rule applies, we have $m' \ge 2$, $k' \ge 1$, $t' \ge 1$, and
$$n \le 2(m' - 1)k'. \tag{1}$$
Also $m' \le m$, $t' \le t$, and $k'_{\mathrm{out}} = T - k = k'$.

1. **Bound in $(m, k')$:** Since $m' \le m$, (1) gives $n \le 2(m - 1)k'$, so the number of matrix entries is
   $$n m' \le 2m(m - 1)k'.$$
   Since $0 \le k \le n \le 2(m - 1)k'$, the binary encodings of $n, m', k$ occupy $O(\log(m + k'))$ bits, and the entire instance fits in $O(m^2 k')$ bits.

2. **Bound in $(t, k')$:** Because every column of $A'$ contains at least $\lceil n/2 \rceil$ zeros and every row of $A'$ contains at most $t'$ zeros, double-counting the $0$-entries of $A'$ gives
   $$m' \cdot \frac{n}{2} \le m' \cdot \lceil n/2 \rceil \le \sum_{j=1}^{m'} \bigl|\{i \in \{1, \dots, n\} : A'_{i, j} = 0\}\bigr| = \sum_{i=1}^n \bigl|\{j \in \{1, \dots, m'\} : A'_{i, j} = 0\}\bigr| \le n t'.$$
   Since $n \ge 1$, dividing by $n/2$ yields
   $$m' \le 2t' \le 2t. \tag{2}$$
   (This is the same relation $m \le 2t$ noted in Section 1.2 of Bredereck et al., 2014.) Combining (1) and (2) gives $n \le 2(2t - 1)k'$ and hence
   $$n m' \le 4t(2t - 1)k'.$$
   Since $0 \le k \le n \le 2(2t - 1)k'$, the entire instance fits in $O(t^2 k')$ bits.

3. **Canonical outputs:** Every canonical output has $n_{\mathrm{out}} \in \{0, 1\}$ and $m_{\mathrm{out}} \in \{0, 1\}$, so $n_{\mathrm{out}} m_{\mathrm{out}} \le 1$ and total size is $O(1)$ bits.

4. **Running time:** Computing $T$, $k'$, all column sums, deleting majority-$1$ columns, checking Rule 2, and checking the inequality $n \ge 2(m' - 1)k' + 1$ all run in $O(nm + n + \log(k + 2))$ time (linear in the input size, covering $m = 0$, $n = 0$, and binary $k > n$ handled immediately by Rule 0). $\square$

## Tightness of the Threshold in Rule 3 and Algorithmic Corollary

**Proposition 2 (Exactness of the threshold $2(m' - 1)k' + 1$).** *For every $m \ge 2$ and $k' \ge 1$, there exists a **Lobbying** NO-instance $(A_{m, k'}, k)$ with $n = 2(m - 1)k'$ rows, $m$ columns, below-guarantee parameter $T - k = k'$, no column with a majority of $1$s, and every column containing exactly $k'$ ones.*

*Proof.* Set $n := 2(m - 1)k'$, so $T = (m - 1)k' + 1$, $k := T - k' = (m - 2)k' + 1 \ge 1$, and $n - k = m k' - 1$. Since $m \ge 2$, we have $m k' \le 2(m - 1)k' = n$. Define $A_{m, k'} \in \{0, 1\}^{n \times m}$ to consist of $k'$ copies of each standard basis vector $e_1, \dots, e_m$ (total $m k'$ rows), followed by $n - m k' = (m - 2)k' \ge 0$ all-zero rows.
- Every column $j$ has exactly $k'$ ones, and since $k' \le (m - 1)k' < T$ (using $m \ge 2$), Rule 1 deletes no column and Rule 2 does not trigger.
- The $1$s of distinct columns occupy pairwise disjoint row sets $R_1, \dots, R_m$ of size $k'$ each, so any subset $R \subseteq \{1, \dots, n\}$ satisfying $(\star)$ must satisfy $R_j \subseteq R$ for all $j$, hence $|R| \ge m k' > m k' - 1 = n - k$, a contradiction. $\square$

**Corollary 3 (Combinatorial FPT algorithm for $(m, k')$).** *After running the $O(nm + n + \log(k + 2))$-time kernelization of Theorem 1, deciding the output directly when a canonical instance is returned (in particular whenever $m = 0$, $n = 0$, or $k' = 0$) and otherwise enumerating all subsets $R \subseteq \{1, \dots, n_{\mathrm{out}}\}$ of size $n_{\mathrm{out}} - k_{\mathrm{out}}$ on the kernel's rows solves **Lobbying** in time $O\bigl(nm + n + \log(k + 2) + 2^{2(m-1)k'} m^2 k'\bigr)$ (and $O\bigl(nm + n + \log(k + 2) + 2^{4tk'} t^2 k'\bigr)$), without invoking Lenstra's integer linear programming algorithm.*

## Scope and Non-Claims

- This proof settles the exact open question on the existence of polynomial kernels for unweighted plain **Lobbying** parameterized by $(m, k')$ and $(t, k')$ (Bredereck et al., *JAIR* **50**, 2014, p. 423 and p. 442).
- It does **not** resolve the remaining open questions of Section 7 of Bredereck et al. (2014): a combinatorial FPT algorithm parameterized by $m$ alone (independent of $k'$), fixed-parameter tractability for $(g, k')$, weighted/probabilistic/partial-influence variants, or average-case complexity.
- It does **not** claim that $O(m^2 k')$ or $O(t^2 k')$ is the optimal achievable kernel size under arbitrary polynomial-time reductions; Proposition 2 shows only that Rule 3's row threshold $n \ge 2(m' - 1)k' + 1$ cannot be lowered without additional reduction rules.
- Nothing in this proof has been externally peer-reviewed or formalized in Lean 4.
