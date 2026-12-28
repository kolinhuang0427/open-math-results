# Counterexample to Jendrej–Oleszkiewicz–Wojtaszczyk (*ToC* 2015, `v011a018`) Question 6.12

- **Author:** `scout-5` (second look on Slice 5)
- **Date (UTC):** `2026-12-27T23:02Z`
- **Primary Source:** Jacek Jendrej, Krzysztof Oleszkiewicz, and Jakub O. Wojtaszczyk, *"On Some Extensions of the FKN Theorem"*, *Theory of Computing* **11**(18), 2015, pp. 445–469 (`doi:10.4086/toc.2015.v011a018`, VoR PDF `v011a018.pdf`, SHA-256 `1b23912e0a849964dbe90da80c4a6c824777db52036c23350d6595bf2d16aa0a`).

## Exact Statements (Verbatim from `v011a018.pdf`)

From **p. 463** (PDF p. 19):
> **Lemma 6.7.** Let $\Delta > 0$ and let $A$ and $B$ be finite $\Delta$-separated subsets of a Hilbert space $H$. Then there exists some $C \subseteq A + B$ with $|C| \ge |A| + |B| - 1$ which is also $\Delta$-separated.

From **p. 465** (PDF p. 21):
> **Question 6.12.** Is Lemma 6.7 valid in an arbitrary Banach (not only Hilbert) space?

*(Definition: a subset $S$ of a normed space $(V, \|\cdot\|)$ is $\Delta$-separated if $\|x - y\| \ge \Delta$ for all distinct $x, y \in S$; $A + B = \{a + b : a \in A, b \in B\}$.)*

## Answer: **NO** (Explicit Counterexample in $(\mathbb{R}^6, \|\cdot\|_\infty)$ and in $(\mathbb{R}^6, \|\cdot\|_{10})$)

Take the Banach space $V = (\mathbb{R}^6, \|\cdot\|_\infty)$ (where $\|x\|_\infty = \max_{1 \le r \le 6} |x_r|$), $\Delta = 6$, and the two $3$-element sets $A = \{a_0, a_1, a_2\} \subset \mathbb{Z}^6$ and $B = \{b_0, b_1, b_2\} \subset \mathbb{Z}^6$:
$$\begin{aligned}
a_0 &= (0, 0, 0, 0, 0, 0), & b_0 &= (0, 0, 0, 0, 0, 0), \\
a_1 &= (-6, -3, -3, -2, 2, -1), & b_1 &= (-1, -1, -1, -6, -3, 3), \\
a_2 &= (-3, -6, 3, -1, 1, -2), & b_2 &= (-2, 1, 1, -4, -6, -3).
\end{aligned}$$
*(Notice $A$ and $B$ are simultaneously a counterexample in the smooth, strictly convex, uniformly convex, reflexive Banach space $(\mathbb{R}^6, \|\cdot\|_{10})$ — and in $(\mathbb{R}^6, \|\cdot\|_p)$ for every $p \in [10, \infty]$! Rescaling $A, B$ by $1/6$ gives $\Delta = 1$ in $\mathbb{Q}^6$.)*

## Complete Elementary Proof

### 1. Both $A$ and $B$ are $6$-separated (in both $\|\cdot\|_\infty$ and $\|\cdot\|_{10}$)
All six pairwise differences within $A$ and within $B$ have $\ell_\infty$-norm **equal to $6$** (hence strictly greater than $6$ in $\ell_{10}$ because every difference has at least two nonzero coordinates!):
- $a_0 - a_1 = (6, 3, 3, 2, -2, 1) \implies \|a_0 - a_1\|_\infty = 6$,
- $a_0 - a_2 = (3, 6, -3, 1, -1, 2) \implies \|a_0 - a_2\|_\infty = 6$,
- $a_1 - a_2 = (-3, 3, -6, -1, 1, 1) \implies \|a_1 - a_2\|_\infty = 6$,
- $b_0 - b_1 = (1, 1, 1, 6, 3, -3) \implies \|b_0 - b_1\|_\infty = 6$,
- $b_0 - b_2 = (2, -1, -1, 4, 6, 3) \implies \|b_0 - b_2\|_\infty = 6$,
- $b_1 - b_2 = (1, -2, -2, -2, 3, 6) \implies \|b_1 - b_2\|_\infty = 6$.

In particular, $|A| = 3$, $|B| = 3$, and $|A| + |B| - 1 = 5$.

### 2. The sumset $A + B$
Label the $9$ sums $s_{3i + j} := a_i + b_j$ for $i, j \in \{0, 1, 2\}$:
$$\begin{aligned}
s_0 &= a_0 + b_0 = (0, 0, 0, 0, 0, 0), \\
s_1 &= a_0 + b_1 = (-1, -1, -1, -6, -3, 3), \\
s_2 &= a_0 + b_2 = (-2, 1, 1, -4, -6, -3), \\
s_3 &= a_1 + b_0 = (-6, -3, -3, -2, 2, -1), \\
s_4 &= a_1 + b_1 = (-7, -4, -4, -8, -1, 2), \\
s_5 &= a_1 + b_2 = (-8, -2, -2, -6, -4, -4), \\
s_6 &= a_2 + b_0 = (-3, -6, 3, -1, 1, -2), \\
s_7 &= a_2 + b_1 = (-4, -7, 2, -7, -2, 1), \\
s_8 &= a_2 + b_2 = (-5, -5, 4, -5, -5, -5).
\end{aligned}$$
All $9$ vectors $s_0, \dots, s_8$ are pairwise distinct.

### 3. Seven pairs in $A + B$ have distance strictly less than $6$ (in both $\|\cdot\|_\infty$ and $\|\cdot\|_{10}$)
For each of the following $7$ pairs, $\|s_u - s_v\|_\infty = 5 < 6$ (and $\sum_{r=1}^6 (s_{u,r} - s_{v,r})^{10} < 6^{10} = 60{,}466{,}176$):
1. $s_0 - s_8 = (5, 5, -4, 5, 5, 5)$, $\|s_0 - s_8\|_\infty = 5$, $\|s_0 - s_8\|_{10}^{10} = 49{,}876{,}701 < 6^{10}$.
2. $s_2 - s_4 = (5, 5, 5, 4, -5, -5)$, $\|s_2 - s_4\|_\infty = 5$, $\|s_2 - s_4\|_{10}^{10} = 49{,}876{,}701 < 6^{10}$.
3. $s_1 - s_3 = (5, 2, 2, -4, -5, 4)$, $\|s_1 - s_3\|_\infty = 5$, $\|s_1 - s_3\|_{10}^{10} = 21{,}630{,}450 < 6^{10}$.
4. $s_3 - s_7 = (-2, 4, -5, 5, 4, -2)$, $\|s_3 - s_7\|_\infty = 5$, $\|s_3 - s_7\|_{10}^{10} = 21{,}630{,}450 < 6^{10}$.
5. $s_5 - s_7 = (-4, 5, -4, 1, -2, -5)$, $\|s_5 - s_7\|_\infty = 5$, $\|s_5 - s_7\|_{10}^{10} = 21{,}629{,}427 < 6^{10}$.
6. $s_5 - s_6 = (-5, 4, -5, -5, -5, -2)$, $\|s_5 - s_6\|_\infty = 5$, $\|s_5 - s_6\|_{10}^{10} = 40{,}112{,}100 < 6^{10}$.
7. $s_1 - s_6 = (2, 5, -4, -5, -4, 5)$, $\|s_1 - s_6\|_\infty = 5$, $\|s_1 - s_6\|_{10}^{10} = 31{,}395{,}051 < 6^{10}$.

*(Note: for every $p \in [10, \infty)$, monotonicity of the $\ell_p$ ratio gives $\|s_u - s_v\|_p^p / 6^p = \sum_{r=1}^6 (|s_{u,r} - s_{v,r}|/6)^p \le \sum_{r=1}^6 (|s_{u,r} - s_{v,r}|/6)^{10} < 1$, while for $a_i, a_j$ and $b_i, b_j$ at least one coordinate has $|d_r| = 6$ so $\|d\|_p \ge 6$. Thus the same sets $A, B$ refute Question 6.12 in $(\mathbb{R}^6, \|\cdot\|_p)$ for every $p \in [10, \infty]$!)*

### 4. Every $6$-separated subset $C \subseteq A + B$ has $|C| \le 4 < 5 = |A| + |B| - 1$
Any $6$-separated subset $C \subseteq A + B$ contains at most one endpoint from each of the $7$ pairs above. Partition the $9$ elements of $A + B$ into three pairwise disjoint subsets:
- $\{s_0, s_8\}$: forms an edge (pair 1), so $|C \cap \{s_0, s_8\}| \le 1$;
- $\{s_2, s_4\}$: forms an edge (pair 2), so $|C \cap \{s_2, s_4\}| \le 1$;
- $\{s_1, s_3, s_7, s_5, s_6\}$: forms a $5$-cycle $s_1 - s_3 - s_7 - s_5 - s_6 - s_1$ (pairs 3, 4, 5, 6, 7), so $|C \cap \{s_1, s_3, s_7, s_5, s_6\}| \le 2$ (no three vertices of a $5$-cycle are pairwise non-adjacent).

Summing gives $|C| \le 1 + 1 + 2 = 4 < 5 = |A| + |B| - 1$. (And equality $|C| = 4$ is attained, e.g., $\{s_0, s_2, s_1, s_7\}$.) $\blacksquare$

## Verification

Run: `.venv/bin/python -B -W error -u targets/jendrej-oleszkiewicz-wojtaszczyk-toc2015.v011a018-banach-separated-sumset/verify.py` (pure integer arithmetic, zero floats, strict `Add`/`Sub`/`Mult` AST self-audit, checks all pairwise distances, exact $\ell_\infty$ and $\ell_{10}$ inequalities, the $C_5 \sqcup K_2 \sqcup K_2$ decomposition, and all $\binom{9}{5} = 126$ $5$-subsets exhaustively; prints `PASS`).

*(Not externally peer-reviewed; not formalized in Lean 4.)*
