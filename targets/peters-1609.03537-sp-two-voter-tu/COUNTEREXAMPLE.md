# Counterexample to Peters (arXiv:1609.03537 / AAAI-18, §6)

## Conjecture Refuted

From Dominik Peters, *"Single-Peakedness and Total Unimodularity: New Polynomial-Time Algorithms for Multi-Winner Elections"*, arXiv:1609.03537 (§6, *"Some Extensions — More than Single-Peakedness"*; also published in *AAAI-18*):

> "Our polynomial-time results apply to a slightly larger class than just single-peaked profiles: they also apply when $M^P_{\text{SP}}$ (with an all-1s row appended) is totally unimodular but does not necessarily have the consecutive ones property. It can be shown that this is the case whenever $P$ contains only two distinct voters, or, more generally, when the set of all top-initial segments of $P$ can also be induced by a two-voter profile. Together with single-peaked profiles, we conjecture that these classes of profiles are precisely the profiles for which the relevant constraint matrices are totally unimodular."

*(Note: in §2 of the paper, a profile $P = (\succeq_1, \dots, \succeq_n)$ over a finite set of alternatives $C$ with $|C| = m$ is explicitly defined as a list of **weak orders**, including dichotomous approval preferences as in §3. The paper's definition line contains a harmless typo `rank(x) >= t` for top-initial segments; Figure 1 and §3–§5 make clear that a top-initial segment is $\{x \in C : \mathrm{rank}_i(x) \le t\}$, i.e., a union of the first $t$ indifference classes $A_1 \cup \dots \cup A_t$. The "relevant constraint matrices" $A_{\text{PAV-IP}}$, $A_{\text{CC-IP}}$, and $A_{\text{OWA-IP}}$ are obtained from $\widetilde{M}^P := \begin{bmatrix} M_{\text{SP}}^P \\ \mathbf{1}_m \end{bmatrix}$ by duplicating rows and appending negative unit columns $-e_r$, which preserves total unimodularity in both directions.)*

## Primary Counterexample ($K_{2,3}$: $m = 6$, $n = 5$ dichotomous weak orders)

Let $C = \{0, 1, 2, 3, 4, 5\}$ and let $P = (\succeq_1, \dots, \succeq_5)$ be the dichotomous approval profile with approval sets:

| Voter | Approved set $v_i$ | Weak order |
|---|---|---|
| $1$ | $\{0, 1, 2\}$ | $\{0,1,2\} \succ \{3,4,5\}$ |
| $2$ | $\{3, 4, 5\}$ | $\{3,4,5\} \succ \{0,1,2\}$ |
| $3$ | $\{0, 3\}$ | $\{0,3\} \succ \{1,2,4,5\}$ |
| $4$ | $\{1, 4\}$ | $\{1,4\} \succ \{0,2,3,5\}$ |
| $5$ | $\{2, 5\}$ | $\{2,5\} \succ \{0,1,3,4\}$ |

The distinct rows of $\widetilde{M}^P = \begin{bmatrix} M_{\text{SP}}^P \\ \mathbf{1}_6 \end{bmatrix}$ are:
$$
M = \begin{bmatrix}
1 & 1 & 1 & 0 & 0 & 0 \\
0 & 0 & 0 & 1 & 1 & 1 \\
1 & 0 & 0 & 1 & 0 & 0 \\
0 & 1 & 0 & 0 & 1 & 0 \\
0 & 0 & 1 & 0 & 0 & 1 \\
1 & 1 & 1 & 1 & 1 & 1
\end{bmatrix}.
$$

### Proof that this refutes the conjecture

1. **The relevant constraint matrices are totally unimodular.**
   Rows $1$–$5$ form the vertex–edge incidence matrix of the bipartite graph $K_{2,3}$ (bipartition $\{\text{row }1, \text{row }2\} \cup \{\text{row }3, \text{row }4, \text{row }5\}$; each column has exactly one $1$ in $\{\text{row }1, \text{row }2\}$ and one $1$ in $\{\text{row }3, \text{row }4, \text{row }5\}$). Hence rows $1$–$5$ form a totally unimodular matrix $B$. Appending row $6 = \mathbf{1}_6$ preserves total unimodularity: for any square submatrix $S$ containing row $6$, either:
   - $S$ contains both rows $1$ and $2$, in which case $\text{row }1 + \text{row }2 = \text{row }6$ so $\det(S) = 0$;
   - $S$ contains all three rows $3, 4, 5$, in which case $\text{row }3 + \text{row }4 + \text{row }5 = \text{row }6$ so $\det(S) = 0$; or
   - $S$ is missing at least one row from $\{1,2\}$ and at least one row from $\{3,4,5\}$. If exactly one row from $\{1,2\}$ is present (say row $1$), replacing row $6$ by $\text{row }6 - \text{row }1 = \text{row }2$ produces a square submatrix of $B$ with the same determinant; if neither row $1$ nor row $2$ is present and two rows from $\{3,4,5\}$ are present (say rows $3, 4$), replacing row $6$ by $\text{row }6 - \text{row }3 - \text{row }4 = \text{row }5$ again produces a square submatrix of $B$ with the same determinant; if neither row $1$ nor row $2$ is present and at most one row from $\{3,4,5\}$ is present, then $S$ is a $\{0,1\}$-matrix of order at most $2$, so $\det(S) \in \{-1, 0, 1\}$.
   In addition, `verify.py` directly computes $\det(S) \in \{-1, 0, 1\}$ for **all** square submatrices of $M$ (all sizes $1 \le k \le 6$) in exact integer arithmetic via the fraction-free Bareiss algorithm.
   Finally, for any $k \ge 1$, the constraint matrices $A_{\text{PAV-IP}}$, $A_{\text{CC-IP}}$, and $A_{\text{OWA-IP}}$ are obtained from $M$ by duplicating rows (which can only introduce $\det = 0$ minors) and appending negative unit columns (which preserves total unimodularity by repeated Laplace expansion). Therefore every relevant constraint matrix for $P$ is totally unimodular.

2. **$P$ is NOT single-peaked** (and not even single-peaked on a circle, `SPOC`).
   No linear ordering of $\{0,1,2,3,4,5\}$ makes all five sets $\{0,1,2\}, \{3,4,5\}, \{0,3\}, \{1,4\}, \{2,5\}$ contiguous intervals: indeed, $\{0,1,2\}$ and $\{3,4,5\}$ force a split between the two triples, so at most one edge between them (one of $\{0,3\}, \{1,4\}, \{2,5\}$) can be adjacent! (In fact, even on a circle, at most two of the three edges between two contiguous triples can be adjacent, so $P$ is not even `SPOC`.) Verified exhaustively over all $6! = 720$ linear orders and all $5! = 120$ cyclic orders in `verify.py`.

3. **The set of top-initial segments of $P$ CANNOT be induced by any two-voter profile** (even allowing weak orders, and even ignoring singletons and the full set $C$).
   For any single voter (weak or strict), all top-initial segments form a chain under set inclusion $\subseteq$. Therefore, the top-initial segments of any two-voter profile are a union of at most two chains, so they cannot contain an antichain of size $3$. Here the three proper non-singleton segments $\{0,3\}, \{1,4\}, \{2,5\}$ are pairwise disjoint and nonempty, hence form an antichain of size $3$. Thus no two-voter profile can induce the top-initial segments of $P$ (nor even its proper non-singleton top-initial segments).

## Two Additional Witnesses Checked in `verify.py`

1. **Minimal-size weak-order witness ($C_4$: $m = 4$, $n = 4$ dichotomous weak orders):**
   Approval sets $\{0,1\}, \{1,2\}, \{2,3\}, \{3,0\}$.
   - $\widetilde{M}^P$ (all $5$ distinct rows) is totally unimodular (all minors in $\{-1,0,1\}$; also checked explicitly for $[M_{\text{uniq}} \mid -I_5]$ and $A_{\text{PAV-IP}}$).
   - Not single-peaked (no linear order gives C1P).
   - Not 2-voter-inducible (size-4 antichain — in fact needs at least $4$ voters, even ignoring singletons and $C$).
   - *(Note: $C_4$ is `SPOC`, which is why $K_{2,3}$ is chosen as the primary witness.)*

2. **Strict linear-order witness ($m = 4$, $n = 3$ strict linear orders):**
   $v_1: 0 \succ 1 \succ 2 \succ 3$, $v_2: 1 \succ 0 \succ 2 \succ 3$, $v_3: 3 \succ 0 \succ 2 \succ 1$.
   - $\widetilde{M}^P$ (all $8$ distinct rows) is totally unimodular.
   - Not single-peaked (no linear order gives C1P).
   - Its set of all top-initial segments includes three distinct singletons $\{0\}, \{1\}, \{3\}$ (a size-3 antichain), so it cannot be induced by any two-voter profile.
   - *(Caveat: if one simultaneously restricts to strict linear orders AND discards singletons and the full set $C$, the remaining proper segments $\{0,1\} \subset \{0,1,2\}$ and $\{0,3\} \subset \{0,2,3\}$ of this $m=4$ example form two chains. Thus $K_{2,3}$ is the strictly stronger witness against the paper's actual weak-order definition.)*

## Verification

Run:
```bash
.venv/bin/python targets/peters-1609.03537-sp-two-voter-tu/verify.py
```
Uses exact integer Bareiss determinants (zero floating point) and exits `0` printing `PASS`.
