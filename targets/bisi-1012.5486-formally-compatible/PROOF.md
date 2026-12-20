# Disproof of Open Problems Q2 and Q3 of Bisi–Chiaselotti (`arXiv:1012.5486v1`)

**Theorem.** For $(n, r) = (7, 3)$, there exist explicit boolean total maps
$$A_+ \in \mathcal{FC}_+(7, 3) \setminus \chi(W_+CTSyst(7, 3))
\quad\text{and}\quad
A_- \in \mathcal{FC}_-(7, 3) \setminus \chi(W_-CTSyst(7, 3)).$$
Hence the answer to **both** Open Problem Q2 ($\chi(W_+CTSyst(n, r)) = \mathcal{FC}_+(n, r)$?) and Open Problem Q3 ($\chi(W_-CTSyst(n, r)) = \mathcal{FC}_-(n, r)$?) of `arXiv:1012.5486v1` (`ExtBoolArxiv.tex` L1538–1540) is **NO (`FALSE`)**.

---

## 1. Setup and Exact Criteria for $(n, r) = (7, 3)$

Identify each element $w \in S(7, 3)$ with the subset $w^* \subseteq I(7, 3) = \{\tilde{3}, \tilde{2}, \tilde{1}, \overline{1}, \overline{2}, \overline{3}, \overline{4}\}$ of its non-$0^\wedge$ symbols (`ExtBoolArxiv.tex` L1502–1510). Writing $X(w) = w^* \cap \{\tilde{1}, \tilde{2}, \tilde{3}\}$ (abbreviated with $x_i$ for $\tilde{i}$) and $Y(w) = \{j \in \{1, 2, 3, 4\} : \overline{j} \in w^*\}$, the string representation is $i_3 i_2 i_1 \mid j_1 j_2 j_3 j_4$ where $i_3 \ge i_2 \ge i_1 \ge 0$ lists $X(w)$ in descending order padded on the right with zeros, and $0 \le j_1 \le j_2 \le j_3 \le j_4$ lists $Y(w)$ in ascending order padded on the left with zeros.

Under the total order $\overline{4} \prec \overline{3} \prec \overline{2} \prec \overline{1} \prec 0^\wedge \prec \tilde{1} \prec \tilde{2} \prec \tilde{3}$, the partial order $\sqsubseteq$ on $S(7, 3)$ is coordinatewise comparison on these $7$-symbol strings.

A total map $A : S(7, 3) \to \{P, N\}$ (with $N < P$) belongs to $\mathcal{FC}_+(7, 3)$ (resp. $\mathcal{FC}_-(7, 3)$) iff:
1. **(Boundary / $\mathcal{BT}(7, 3)$)** $A(\xi_0) = A(\xi_1) = A(\xi_2) = A(\xi_3) = P$ and $A(\eta_1) = A(\eta_2) = A(\eta_3) = A(\eta_4) = N$.
2. **(Order-preserving / $\mathcal{OP}(7, 3)$)** For all $u, v \in S(7, 3)$, $u \sqsubseteq v \implies A(u) \le A(v)$.
3. **(Complemented pointwise)** For every $w \in S(7, 3)$ with $A(w) = T \in \{P, N\}$ and every set-partition $w^* = w_1^* \sqcup \dots \sqcup w_k^*$, there exists $i \in \{1, \dots, k\}$ with $A(w_i) = T$.
   *(Note: for a total map $A$ satisfying (1), this condition holds for all $k \ge 1$ — both for proper partitions into nonempty parts and if empty parts $w_i^* = \emptyset$ are permitted — as soon as for all disjoint nonempty $u^*, v^* \subseteq I(7, 3)$, $A(u) = A(v) = T \implies A(u \cup v) = T$. Indeed, given any $w^* = w_1^* \sqcup \dots \sqcup w_k^*$ with $A(w) = T$, if $T = P$ and some $w_i^* = \emptyset$ then $A(w_i) = A(\xi_0) = P$; otherwise, removing any empty parts leaves nonempty parts whose union is $w^*$, and if all of them had value $\bar{T} \ne T$, repeated application of the pairwise rule would yield $A(w) = \bar{T}$, contradiction.)*
4. **(Total-sum sign)** $A(321 \mid 1234) = P$ for $\mathcal{FC}_+(7, 3)$, or $A(321 \mid 1234) = N$ for $\mathcal{FC}_-(7, 3)$.

*(Remark: $\mathcal{FC}_\pm(7, 3) \subseteq \mathcal{W}_\pm(7, 3)$ automatically by `ExtBoolArxiv.tex` L1532, because for any $w \in S(7, 3)$ with $w^* \ne \emptyset, I(7, 3)$, $I(7, 3) : w \wr w^c$ is a partition.)*

If $A \in \chi(W_+CTSyst(7, 3))$ (resp. $\chi(W_-CTSyst(7, 3))$), then there exist real numbers $x_3, x_2, x_1, y_1, y_2, y_3, y_4 \in \mathbb{R}$ (with $x_3 \ge x_2 \ge x_1 \ge 0 > y_1 \ge y_2 \ge y_3 \ge y_4$) such that for every $w \in S(7, 3)$ with $|w^*| \ge 2$:
$$A(w) = P \implies \sum_{i \in w^*} t_i \ge 0,
\qquad
A(w) = N \implies \sum_{i \in w^*} t_i < 0.$$

---

## 2. Counterexample to Q2: $A_+ \in \mathcal{FC}_+(7, 3) \setminus \chi(W_+CTSyst(7, 3))$

Define $A_+ : S(7, 3) \to \{P, N\}$ (with $|A_+^{-1}(P)| = 67$ and $|A_+^{-1}(N)| = 61$) by specifying, for each of the $8$ subsets $X(w) \subseteq \{x_1, x_2, x_3\}$, the exact family of subsets $Y(w) \subseteq \{1, 2, 3, 4\}$ mapped to $P$ (or, where fewer, to $N$):

| $X(w)$ | Specified set | Elements $Y(w) \subseteq \{1, 2, 3, 4\}$ | Count ($P$/$N$) |
| :--- | :--- | :--- | :---: |
| $\emptyset$ | $P$ | $\emptyset$ | $1 / 15$ |
| $\{x_1\}$ | $P$ | $\emptyset, \{1\}, \{2\}, \{1,2\}, \{3\}$ | $5 / 11$ |
| $\{x_2\}$ | $P$ | $\emptyset, \{1\}, \{2\}, \{1,2\}, \{3\}, \{1,3\}$ | $6 / 10$ |
| $\{x_1, x_2\}$ | $N$ | $\{2,4\}, \{1,2,4\}, \{3,4\}, \{1,3,4\}, \{2,3,4\}, \{1,2,3,4\}$ | $10 / 6$ |
| $\{x_3\}$ | $P$ | $\emptyset, \{1\}, \{2\}, \{1,2\}, \{3\}, \{1,3\}, \{2,3\}, \{1,2,3\}$ | $8 / 8$ |
| $\{x_1, x_3\}$ | $N$ | $\{2,4\}, \{1,2,4\}, \{3,4\}, \{1,3,4\}, \{2,3,4\}, \{1,2,3,4\}$ | $10 / 6$ |
| $\{x_2, x_3\}$ | $N$ | $\{1,2,4\}, \{3,4\}, \{1,3,4\}, \{2,3,4\}, \{1,2,3,4\}$ | $11 / 5$ |
| $\{x_1, x_2, x_3\}$ | $N$ | $\emptyset$ (i.e. all $16$ subsets map to $P$) | $16 / 0$ |

Equivalently, $A_+$ is the unique order-preserving total map on $S(7, 3)$ with
$$\mathrm{Max}(A_+^{-1}(N)) = \{\, 000\!\mid\!0001,\; 100\!\mid\!0013,\; 200\!\mid\!0023,\; 300\!\mid\!0004,\; 310\!\mid\!0024,\; 320\!\mid\!0124,\; 320\!\mid\!0034 \,\},$$
and
$$\mathrm{Min}(A_+^{-1}(P)) = \{\, 000\!\mid\!0000,\; 100\!\mid\!0012,\; 100\!\mid\!0003,\; 200\!\mid\!0013,\; 210\!\mid\!0123,\; 300\!\mid\!0123,\; 210\!\mid\!0014,\; 320\!\mid\!0024,\; 321\!\mid\!1234 \,\}.$$

### Proof that $A_+ \in \mathcal{FC}_+(7, 3)$

1. **Boundary ($\mathcal{BT}(7, 3)$):** From the table, $A_+(\emptyset) = A_+(\{x_1\}) = A_+(\{x_2\}) = A_+(\{x_3\}) = P$, and $A_+(\{y_j\}) = N$ for all $j \in \{1, 2, 3, 4\}$ (row $X = \emptyset$).
2. **Order-preserving ($\mathcal{OP}(7, 3)$):** Verified across all $128 \times 128$ pairs $(u, v) \in S(7, 3)^2$ (and directly from the cover relations: replacing $x_i$ with $x_{i+1}$ or adding $x_1$ weakly enlarges the $P$-slice at every step; removing $1$ or replacing $j+1$ with $j$ preserves membership in each $P$-slice; every row's $P$-slice is an up-set in the $Y$-poset). All $128 \times 128$ pairs are exhaustively checked in `verify.py`.
   *(Direct check of the row inclusions: $\mathcal{P}(\emptyset) \subseteq \mathcal{P}(\{x_1\}) \subseteq \mathcal{P}(\{x_2\}) \subseteq \mathcal{P}(\{x_3\}) \subseteq \mathcal{P}(\{x_1, x_3\}) \subseteq \mathcal{P}(\{x_2, x_3\}) \subseteq \mathcal{P}(\{x_1, x_2, x_3\})$, and $\mathcal{P}(\{x_2\}) \subseteq \mathcal{P}(\{x_1, x_2\}) = \mathcal{P}(\{x_1, x_3\})$, since the $N$-slice of $\{x_2\}$ contains $\{2, 4\}, \{3, 4\}$ and all supersets with $4$.)*
3. **Complemented pointwise:** By the remark in Section 1, it suffices to verify for all disjoint nonempty $u^*, v^* \subseteq I(7, 3)$ that $A_+(u) = A_+(v) \implies A_+(u \cup v) = A_+(u)$.
   - **Case $T = P$:** Let $u, v$ be nonempty disjoint with $A_+(u) = A_+(v) = P$. Since every nonempty $P$-set contains at least one element of $\{x_1, x_2, x_3\}$, we have $|X(u)| \ge 1$ and $|X(v)| \ge 1$.
     - If $|X(u)| + |X(v)| = 3$, then $X(u \cup v) = \{x_1, x_2, x_3\}$, where $A_+$ is identically $P$.
     - Otherwise $|X(u)| = |X(v)| = 1$, so $X(u \cup v) \in \{\{x_1, x_2\}, \{x_1, x_3\}, \{x_2, x_3\}\}$. Notice that for all three $2$-element $X$-sets, $A_+(u \cup v) = N$ implies $4 \in Y(u \cup v)$ and either $3 \in Y(u \cup v)$ or $2 \in Y(u \cup v)$ (more specifically, for $\{x_1, x_2\}$ and $\{x_1, x_3\}$, $\{2, 4\} \subseteq Y(u \cup v)$ or $\{3, 4\} \subseteq Y(u \cup v)$; for $\{x_2, x_3\}$, $\{1, 2, 4\} \subseteq Y(u \cup v)$ or $\{3, 4\} \subseteq Y(u \cup v)$). However, for every $1$-element $X$-set ($\{x_1\}, \{x_2\}, \{x_3\}$), **no** $P$-set contains $4$! Thus $4 \notin Y(u)$ and $4 \notin Y(v)$, so $4 \notin Y(u \cup v)$, hence $A_+(u \cup v) = P$.
   - **Case $T = N$:** Let $u, v$ be nonempty disjoint with $A_+(u) = A_+(v) = N$. Note $X(u), X(v) \ne \{x_1, x_2, x_3\}$.
     - If $X(u) = \emptyset$ (so $Y(u) \ne \emptyset$), adding elements of $Y(u)$ to $v$ can only move $v$ weakly downward in $\sqsubseteq$ (since each added $\overline{j}$ inserts into the sorted right-hand list, shifting smaller indices left into positions formerly holding $0^\wedge$ or larger symbols, and $\overline{j} \prec 0^\wedge$), so $A_+(u \cup v) \le A_+(v) = N$. Similarly if $X(v) = \emptyset$.
     - Otherwise $|X(u)| \ge 1$ and $|X(v)| \ge 1$. Since $u, v$ are disjoint, $|X(u \cup v)| \in \{2, 3\}$. If $X(u \cup v) = \{x_1, x_2, x_3\}$, then one of $u, v$ has $|X| = 2$ and the other has $|X| = 1$. Every $N$-set with $|X| = 2$ contains $4$ (and either $\{2, 4\}$ or $\{3, 4\}$), while every $N$-set with $|X| = 1$ contains either $4$ (impossible by disjointness) or a subset of $\{1, 2, 3\}$: specifically, the $N$-sets of $\{x_1\}$ without $4$ are $\{1,3\}, \{2,3\}, \{1,2,3\}$; of $\{x_2\}$ are $\{2,3\}, \{1,2,3\}$; of $\{x_3\}$ are none! Thus the only possibility is $4 \in Y$ of the $|X|=2$ set and $Y$ of the $|X|=1$ set contains $3$, so by disjointness $3 \notin Y$ of the $|X|=2$ set! Looking at the $N$-slices of $|X|=2$ without $3$: for $\{x_1, x_2\}$ and $\{x_1, x_3\}$ it is $\{\{2,4\}, \{1,2,4\}\}$ (contains $2$, leaving no disjoint $N$-set in $\{x_3\}$ or $\{x_2\}$ — in fact $\{x_2\}$'s $N$-sets without $4$ are $\{2,3\}, \{1,2,3\}$, both containing $2$!); for $\{x_2, x_3\}$ it is $\{\{1,2,4\}\}$ (contains $1, 2$, leaving no disjoint $N$-set in $\{x_1\}$ since $\{x_1\}$'s $N$-sets without $4$ are $\{1,3\}, \{2,3\}, \{1,2,3\}$, all containing $1$ or $2$!). Contradiction!
     - Finally, if $|X(u)| = |X(v)| = 1$, then $X(u \cup v) \in \{\{x_1, x_2\}, \{x_1, x_3\}, \{x_2, x_3\}\}$. Every $N$-set with $|X| = 1$ contains either $4$ or $3$ (for $\{x_3\}$, every $N$-set contains $4$; for $\{x_1\}$ and $\{x_2\}$, every $N$-set without $4$ contains $3$). By disjointness, $u$ and $v$ cannot both contain $4$ and cannot both contain $3$; thus exactly one of them contains $4$ and the other contains $3$, so $\{3, 4\} \subseteq Y(u \cup v)$. Since every $2$-element $X$-set maps all subsets containing $\{3, 4\}$ to $N$, we conclude $A_+(u \cup v) = N$.
   *(All $4{,}139$ nonempty set-partitions across all $128$ elements are also exhaustively verified in `verify.py`, plus all partitions augmented with $\emptyset$.)*
4. **Total-sum sign:** $A_+(321 \mid 1234) = P$ (row $X = \{x_1, x_2, x_3\}$).

Thus $A_+ \in \mathcal{FC}_+(7, 3)$.

### Proof that $A_+ \notin \chi(W_+CTSyst(7, 3))$

Suppose for contradiction that $(x_3, x_2, x_1, y_1, y_2, y_3, y_4) \in \mathbb{R}^7$ satisfies $\mathcal{S}_{A_+} = \tau(A_+)$. Reading four subsets of size $\ge 2$ directly from the table of $A_+$:
- $300 \mid 0123$ ($X = \{x_3\}, Y = \{1, 2, 3\}$): $A_+ = P \implies x_3 + y_1 + y_2 + y_3 \ge 0$,
- $210 \mid 0014$ ($X = \{x_1, x_2\}, Y = \{1, 4\}$): $A_+ = P \implies x_2 + x_1 + y_1 + y_4 \ge 0$,
- $100 \mid 0013$ ($X = \{x_1\}, Y = \{1, 3\}$): $A_+ = N \implies x_1 + y_1 + y_3 < 0$,
- $320 \mid 0124$ ($X = \{x_2, x_3\}, Y = \{1, 2, 4\}$): $A_+ = N \implies x_3 + x_2 + y_1 + y_2 + y_4 < 0$.

Adding the first two inequalities and comparing with the sum of the last two gives
$$0 \le (x_3 + y_1 + y_2 + y_3) + (x_2 + x_1 + y_1 + y_4) = x_3 + x_2 + x_1 + 2y_1 + y_2 + y_3 + y_4 = (x_1 + y_1 + y_3) + (x_3 + x_2 + y_1 + y_2 + y_4) < 0,$$
a contradiction. Therefore $A_+ \notin \chi(W_+CTSyst(7, 3))$, disproving **Q2**.

---

## 3. Counterexample to Q3: $A_- \in \mathcal{FC}_-(7, 3) \setminus \chi(W_-CTSyst(7, 3))$

Define $A_- : S(7, 3) \to \{P, N\}$ (with $|A_-^{-1}(P)| = 33$ and $|A_-^{-1}(N)| = 95$) by:

| $X(w)$ | Specified set | Elements $Y(w) \subseteq \{1, 2, 3, 4\}$ | Count ($P$/$N$) |
| :--- | :--- | :--- | :---: |
| $\emptyset, \{x_1\}, \{x_2\}, \{x_1, x_2\}$ | $P$ | $\emptyset$ | $1 / 15$ each |
| $\{x_3\}, \{x_1, x_3\}, \{x_2, x_3\}$ | $P$ | $\emptyset, \{1\}, \{2\}, \{1,2\}, \{3\}, \{4\}$ | $6 / 10$ each |
| $\{x_1, x_2, x_3\}$ | $N$ | $\{1,2,3\}, \{1,2,4\}, \{1,3,4\}, \{2,3,4\}, \{1,2,3,4\}$ (i.e. $P \iff |Y(w)| \le 2$) | $11 / 5$ |

Equivalently, $A_-$ is the unique order-preserving total map on $S(7, 3)$ with
$$\mathrm{Min}(A_-^{-1}(P)) = \{\, 000\!\mid\!0000,\; 300\!\mid\!0012,\; 300\!\mid\!0004,\; 321\!\mid\!0034 \,\}$$
and
$$\mathrm{Max}(A_-^{-1}(N)) = \{\, 210\!\mid\!0001,\; 320\!\mid\!0013,\; 321\!\mid\!0123 \,\}.$$

### Proof that $A_- \in \mathcal{FC}_-(7, 3)$

1. **Boundary ($\mathcal{BT}(7, 3)$):** $A_-(\emptyset) = A_-(\{x_1\}) = A_-(\{x_2\}) = A_-(\{x_3\}) = P$, and $A_-(\{y_j\}) = N$ for all $j \in \{1, 2, 3, 4\}$.
2. **Order-preserving ($\mathcal{OP}(7, 3)$):** In the $X$-direction, the $P$-slices form a chain $\{\emptyset\} \subseteq \{\emptyset, \{1\}, \{2\}, \{1,2\}, \{3\}, \{4\}\} \subseteq \{Y : |Y| \le 2\}$, monotonically nondecreasing with respect to adding $x_1$ and replacing $x_i$ by $x_{i+1}$. In the $Y$-direction, each of these three sets is manifestly an up-set in the $Y$-poset (removing any element or decreasing an index preserves membership in $\{\emptyset\}$, in $\{\emptyset, \{1\}, \{2\}, \{1,2\}, \{3\}, \{4\}\}$, and in $\{Y : |Y| \le 2\}$).
3. **Complemented pointwise:** Again it suffices to check all disjoint nonempty $u^*, v^* \subseteq I(7, 3)$ with $A_-(u) = A_-(v) = T$:
   - **Case $T = P$:** Let $u, v$ be nonempty disjoint with $A_-(u) = A_-(v) = P$. By disjointness, at most one of $u, v$ contains $x_3$.
     - If neither contains $x_3$, then $Y(u) = Y(v) = \emptyset$, so $Y(u \cup v) = \emptyset$ and $A_-(u \cup v) = P$.
     - If one (say $u$) contains $x_3$ and the other ($v$) does not, then $Y(v) = \emptyset$, so $Y(u \cup v) = Y(u)$. Since $x_3 \in X(u \cup v)$, the $P$-slice of $X(u \cup v)$ contains the $P$-slice of $X(u)$ (namely $\{\emptyset, \{1\}, \{2\}, \{1,2\}, \{3\}, \{4\}\} \subseteq \{Y : |Y| \le 2\}$), so $Y(u \cup v)$ belongs to the $P$-slice of $X(u \cup v)$ and $A_-(u \cup v) = P$.
   - **Case $T = N$:** Let $u, v$ be nonempty disjoint with $A_-(u) = A_-(v) = N$. Note every $N$-set has $Y \ne \emptyset$. By disjointness, at most one of $u, v$ contains $x_3$.
     - If neither contains $x_3$, then $X(u \cup v) \subseteq \{x_1, x_2\}$ and $Y(u \cup v) \ne \emptyset$, so $A_-(u \cup v) = N$.
     - If one (say $u$) contains $x_3$ and the other ($v$) does not, then $Y(v) \ne \emptyset$ and $Y(u) \cap Y(v) = \emptyset$. Since $u$ is in the $N$-slice of $\{x_3\}$ (i.e., $Y(u)$ is not a subset of $\{1, 2\}$ and has $|Y(u)| \ge 2$), $Y(u)$ contains at least one element of $\{3, 4\}$ and has $|Y(u)| \ge 2$. Since $Y(v)$ is nonempty and disjoint from $Y(u)$, we have $|Y(u \cup v)| = |Y(u)| + |Y(v)| \ge 3$. Thus $Y(u \cup v)$ lies outside both $\{\emptyset, \{1\}, \{2\}, \{1,2\}, \{3\}, \{4\}\}$ (whose sets all have size $\le 2$) and $\{Y : |Y| \le 2\}$, so $A_-(u \cup v) = N$.
4. **Total-sum sign:** $A_-(321 \mid 1234) = N$ (since $|Y| = 4 > 2$).

Thus $A_- \in \mathcal{FC}_-(7, 3)$.

### Proof that $A_- \notin \chi(W_-CTSyst(7, 3))$

Suppose for contradiction that $(x_3, x_2, x_1, y_1, y_2, y_3, y_4) \in \mathbb{R}^7$ satisfies $\mathcal{S}_{A_-} = \tau(A_-)$. Reading four subsets of size $\ge 2$ directly from the table of $A_-$:
- $300 \mid 0012$ ($X = \{x_3\}, Y = \{1, 2\}$): $A_- = P \implies x_3 + y_1 + y_2 \ge 0$,
- $321 \mid 0034$ ($X = \{x_1, x_2, x_3\}, Y = \{3, 4\}$): $A_- = P \implies x_3 + x_2 + x_1 + y_3 + y_4 \ge 0$,
- $310 \mid 0013$ ($X = \{x_1, x_3\}, Y = \{1, 3\}$): $A_- = N \implies x_3 + x_1 + y_1 + y_3 < 0$,
- $320 \mid 0024$ ($X = \{x_2, x_3\}, Y = \{2, 4\}$): $A_- = N \implies x_3 + x_2 + y_2 + y_4 < 0$.

Adding the first two inequalities and comparing with the sum of the last two gives
$$0 \le (x_3 + y_1 + y_2) + (x_3 + x_2 + x_1 + y_3 + y_4) = 2x_3 + x_2 + x_1 + y_1 + y_2 + y_3 + y_4 = (x_3 + x_1 + y_1 + y_3) + (x_3 + x_2 + y_2 + y_4) < 0,$$
a contradiction. Therefore $A_- \notin \chi(W_-CTSyst(7, 3))$, disproving **Q3**.

---

## 4. Verification Note

Running `.venv/bin/python -B -W error -u targets/bisi-1012.5486-formally-compatible/verify.py` (pure Python, zero imports, zero floats, zero `ast.Div`, zero `ast.Pow`) verifies:
- exact equivalence between the slice tables, the $\mathrm{Min}(P)$/$\mathrm{Max}(N)$ antichain definitions, and the $128$-element bitstrings for both $A_+$ and $A_-$,
- $\mathcal{BT}(7, 3)$, $\mathcal{OP}(7, 3)$ across all $128 \times 128 = 16{,}384$ pairs, and $\mathcal{W}_\pm(7, 3)$ complementation,
- pointwise complementation across all $4{,}139$ nonempty set-partitions of every $w \in S(7, 3)$ (and all partitions augmented with $\emptyset$),
- the total-sum sign ($P$ for $A_+$, $N$ for $A_-$), and
- exact coefficient-by-coefficient equality of both $4$-set Farkas identities (each witness having cardinality in $\{3, 4, 5\} \ge 2$).

*(Note: neither Farkas identity uses the ordering or sign constraints $x_3 \ge x_2 \ge x_1 \ge 0 > y_1 \ge y_2 \ge y_3 \ge y_4$, so both counterexamples remain valid under the strict-positivity variant $x_1 > 0$ as well.)*
