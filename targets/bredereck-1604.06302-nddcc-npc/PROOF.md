# Proof: `#DDCC` Is Weakly NP-Complete

This document settles the conjecture in Section 4.1 (`directed-degree-completion-arxiv.tex:1150`) of Bredereck, Froese, Koseler, Millani, Nichterlein, and Niedermeier, *A Parameterized Algorithmics Framework for Degree Sequence Completion Problems in Directed Graphs* (`arXiv:1604.06302v3`, *IPEC 2016* / *Algorithmica* 81(4):1584–1614, 2019).

> **Conjecture (`arXiv:1604.06302v3`, line 1150):** `#DDCC` is weakly NP-hard, and a reduction from `Partition` is possible (as for `#DA` in Theorem `thm:nDAhard`).

See [TARGET.md](TARGET.md) for verbatim definitions and [verify.py](verify.py) for exhaustive exact-arithmetic verification.

---

## Theorem

**Theorem 1.** *`Numbers Only Digraph Degree Constraint Completion` (`#DDCC`) is weakly NP-complete (under standard binary encoding of integers and explicit listing of the sets $\tau(i)$). Moreover, NP-hardness holds even when restricted to instances in which:*
1. *$\tau$ is a constant function ($\tau(i) = T$ for all $i \in \{1, \dots, n\}$),*
2. *all input tuples $(c_1, d_1), \dots, (c_n, d_n)$ are strictly positive and pairwise distinct,*
3. *all tuples in $T$ are pairwise distinct, lie in $\{0, \dots, r\}^2$, and each is reachable from some input tuple $(c_i, d_i)$ within budget $s$.*

*(Both reductions below work verbatim whether `Partition` is formulated over multisets—as in `arXiv:1604.06302v3:1615–1619`—or over sets of distinct positive integers as in Garey–Johnson [SP12].)*

---

## 1. Membership in `NP` and Pseudo-Polynomial-Time Solvability

**Membership in `NP`.** Given a `#DDCC` instance $I = (\sigma, s, \tau)$ with $\sigma = (c_1, d_1), \dots, (c_n, d_n)$, a candidate solution $\sigma' = (c'_1, d'_1), \dots, (c'_n, d'_n)$ satisfies $(c'_i, d'_i) \in \tau(i) \subseteq \{0, \dots, r\}^2$ for every $i \in \{1, \dots, n\}$, so its binary encoding size is bounded by a polynomial in the input size of $I$. A deterministic verifier checks in polynomial time that, for every $1 \le i \le n$,
$$
c_i \le c'_i, \qquad d_i \le d'_i, \qquad (c'_i, d'_i) \in \tau(i),
$$
and that
$$
\sum_{i=1}^n (c'_i - c_i) = s \qquad \text{and} \qquad \sum_{i=1}^n (d'_i - d_i) = s.
$$
Hence `#DDCC` $\in$ `NP`.

**Pseudo-polynomial-time solvability (weakness).** By Lemma `lem:nDDCC-poly` (`arXiv:1604.06302v3:1151–1154`), `#DDCC` is solvable in $O(n(sr)^2)$ arithmetic operations (i.e., $O(n(sr)^2 \operatorname{polylog}(sr))$ time in the bit model, because each DP entry $(i, j, l) \in \{1,\dots,n\}\times\{0,\dots,s\}^2$ scans at most $|\tau(i)| \le (r+1)^2$ pairs using integers bounded by $s + r$ — and checking $j - (c'_i - c_i) \ge 0$, $l - (d'_i - d_i) \ge 0$ in the recurrence at lines 1164–1166). Because the runtime is polynomial in the numeric values $s, r$ and in $n$, `#DDCC` is solvable in pseudo-polynomial time; hence NP-hardness implies **weak** NP-completeness (and `#DDCC` is not strongly NP-hard unless `P = NP`, with the standard unary/numeric convention).

*(Note: when `#DDCC` instances originate from `DDCC`, all coordinates and `r` are bounded by $O(n^2)$ and `s` by $O(n^2)$, so the same DP runs in polynomial time. Weak NP-hardness arises under binary encoding of arbitrary integer inputs.)*

---

## 2. Primary Reduction from `Partition`

Recall `Partition` (`arXiv:1604.06302v3:1615–1619`): given a multiset (indexed sequence) $A = \{a_1, \dots, a_n\}$ of positive integers with $\sum_{i=1}^n a_i = 2B$ (so $B \ge 1$ and $n \ge 1$), decide whether there exists an index subset $J \subseteq \{1, \dots, n\}$ such that $\sum_{i \in J} a_i = B$. (Because every $a_i > 0$ and $\sum_{i=1}^n a_i = 2B$, any such $J$ is automatically nonempty and proper.)

**Construction.** Given $(a_1, \dots, a_n)$ with $\sum_{i=1}^n a_i = 2B$, construct the `#DDCC` instance $I = (\sigma, s, \tau)$ with bound $r$:
- $s := B$ (positive integer),
- $r := \max_{1 \le i \le n} a_i$,
- $(c_i, d_i) := (0, 0)$ for every $i \in \{1, \dots, n\}$,
- $\tau(i) := \{(a_i, 0), (0, a_i)\} \subseteq \{0, \dots, r\}^2$ for every $i \in \{1, \dots, n\}$.

**Polynomial time & encoding size.** Each list $\tau(i)$ contains exactly $2$ tuples with coordinates at most $r \le 2B$, and $s = B$. Under standard binary encoding, the constructed instance has bit-length $O(n \log(B+1))$ and is computable in polynomial time.

*(Remark on exact parameter consistency: every tuple $(c_i, d_i) = (0, 0)$ is a nonnegative integer tuple, $s = B \ge 1$ is positive, and every element of $\tau(i)$ lies in $\{0, \dots, r\}^2$. Even if $a_i > B$ for some $i$—including $n = 1$, where $a_1 = 2B > B$—the construction remains valid without preprocessing.)*

**Correctness ($\Rightarrow$).** Suppose $J \subseteq \{1, \dots, n\}$ satisfies $\sum_{i \in J} a_i = B$. Then
$$
\sum_{i \in \{1,\dots,n\}\setminus J} a_i = \sum_{i=1}^n a_i - \sum_{i \in J} a_i = 2B - B = B.
$$
Define $\sigma' = (c'_1, d'_1), \dots, (c'_n, d'_n)$ by
$$
(c'_i, d'_i) := \begin{cases}
(a_i, 0) & \text{if } i \in J, \\
(0, a_i) & \text{if } i \notin J.
\end{cases}
$$
For every $i \in \{1, \dots, n\}$, we have $(c'_i, d'_i) \in \tau(i)$ and $c'_i \ge 0 = c_i$, $d'_i \ge 0 = d_i$ (as $a_i > 0$). Furthermore,
$$
\sum_{i=1}^n (c'_i - c_i) = \sum_{i \in J} a_i = B = s, \qquad
\sum_{i=1}^n (d'_i - d_i) = \sum_{i \notin J} a_i = B = s.
$$
Thus $\sigma'$ is a valid solution for $I$.

**Correctness ($\Leftarrow$).** Conversely, suppose $\sigma' = (c'_1, d'_1), \dots, (c'_n, d'_n)$ is a valid solution for $I$. Since $a_i > 0$, the two tuples $(a_i, 0)$ and $(0, a_i)$ in $\tau(i)$ are distinct for every $i$. Set
$$
J := \{i \in \{1, \dots, n\} : (c'_i, d'_i) = (a_i, 0)\}.
$$
Then for every $i \notin J$ we must have $(c'_i, d'_i) = (0, a_i)$. Therefore,
$$
\sum_{i \in J} a_i = \sum_{i=1}^n c'_i = \sum_{i=1}^n (c'_i - c_i) = s = B.
$$
(In particular, no $i$ can have $a_i > B$, since $c'_i - c_i \le s = B$ and $d'_i - d_i \le s = B$.) Since $a_i > 0$ and $\sum_{i=1}^n a_i = 2B$, $J$ is a nonempty proper subset of $\{1, \dots, n\}$ solving the `Partition` instance. $\square$

---

## 3. Strengthened Reduction (Constant $\tau$, Distinct Positive Tuples)

To verify that hardness does not rely on varying lists $\tau(i)$, zero tuples $(0,0)$, or repeated input tuples, we also give a reduction satisfying properties (1)–(3) of Theorem 1.

**Construction.** Given a `Partition` instance $A = (a_1, \dots, a_n)$ of positive integers with $\sum_{i=1}^n a_i = 2B$:
- **Case 1 (some $a_i > B$, including $n = 1$):** $A$ is necessarily a no-instance (any subset containing $a_i$ exceeds $B$, and any subset omitting $a_i$ sums to at most $2B - a_i < B$). Output the fixed trivial no-instance $n' = 1$, $\sigma = ((1, 1))$, $s = 1$, $r = 2$, $T = \{(1, 1)\}$, $\tau(1) = T$ (clearly satisfies (1)–(3), and has no solution since the only valid choice yields $c'_1 - c_1 = 0 \neq 1$).
- **Case 2 ($1 \le a_i \le B$ for all $i \in \{1, \dots, n\}$):** Note $n \ge 2$ and $B \ge 1$. Set
  - $s := B$,
  - $r := 2Bn + B$,
  - $(c_i, d_i) := (2Bi, 2Bi)$ for every $i \in \{1, \dots, n\}$,
  - $T := \bigcup_{i=1}^n \{(2Bi + a_i, 2Bi),\; (2Bi, 2Bi + a_i)\}$,
  - $\tau(i) := T$ for every $i \in \{1, \dots, n\}$.

**Properties (1)–(3) and encoding size.**
1. $\tau(i) = T$ is constant across all $i$.
2. For all $i \ge 1$, $c_i = d_i = 2Bi \ge 2 > 0$, and $i \neq j \implies (2Bi, 2Bi) \neq (2Bj, 2Bj)$.
3. For each $i$, since $1 \le a_i \le B$, both $(2Bi + a_i, 2Bi)$ and $(2Bi, 2Bi + a_i)$ are distinct and lie in the box $[2Bi, 2Bi + B]^2 \subseteq \{0, \dots, r\}^2$. For any $i < j$,
   $$
   2Bi + B < 2Bi + 2B = 2B(i+1) \le 2Bj,
   $$
   so the boxes $[2Bi, 2Bi + B]^2$ ($i = 1, \dots, n$) are pairwise disjoint. Hence all $2n$ tuples in $T$ are pairwise distinct. Moreover, each tuple in the $i$-th pair differs from $(c_i, d_i)$ by $(a_i, 0)$ or $(0, a_i)$, with $a_i \le B = s$, so every tuple in $T$ is reachable from $(c_i, d_i)$ within budget $s$.
4. Even if $\tau(i) = T$ is encoded explicitly as a separate list for every $i \in \{1, \dots, n\}$, the output contains $n$ input tuples and $n \cdot |T| = 2n^2$ list entries, each with coordinates at most $r = 2Bn + B$, giving bit-length $O(n^2 \log(nB))$, polynomial in the input size of `Partition`.

**Correctness (Case 2).**
- **($\Rightarrow$):** Given $J \subseteq \{1, \dots, n\}$ with $\sum_{i \in J} a_i = B$, define $(c'_i, d'_i) := (2Bi + a_i, 2Bi)$ if $i \in J$ and $(2Bi, 2Bi + a_i)$ if $i \notin J$. Then $(c'_i, d'_i) \in T = \tau(i)$, $(c'_i - c_i, d'_i - d_i)$ equals $(a_i, 0)$ for $i \in J$ and $(0, a_i)$ for $i \notin J$ (both coordinatewise nonnegative), and $\sum_{i=1}^n (c'_i - c_i) = \sum_{i \in J} a_i = B = s$, $\sum_{i=1}^n (d'_i - d_i) = \sum_{i \notin J} a_i = B = s$.
- **($\Leftarrow$):** Let $\sigma' = (c'_1, d'_1), \dots, (c'_n, d'_n)$ be any valid solution. Because $c'_p - c_p \ge 0$ for all $p$ and $\sum_{p=1}^n (c'_p - c_p) = s = B$, we have $0 \le c'_i - c_i \le B$ for every $i$; symmetrically, $0 \le d'_i - d_i \le B$. Therefore $(c'_i, d'_i) \in [2Bi, 2Bi + B]^2$ for every $i \in \{1, \dots, n\}$. By the strict disjointness of the boxes $[2Bj, 2Bj + B]^2$ proved above, the intersection $T \cap [2Bi, 2Bi + B]^2$ equals exactly $\{(2Bi + a_i, 2Bi), (2Bi, 2Bi + a_i)\}$. Setting $J := \{i \in \{1, \dots, n\} : (c'_i, d'_i) = (2Bi + a_i, 2Bi)\}$, every $i \notin J$ has $(c'_i, d'_i) = (2Bi, 2Bi + a_i)$, so $\sum_{i \in J} a_i = \sum_{i=1}^n (c'_i - c_i) = s = B$. $\square$

---

## 4. Note on `Partition` Variant & Verification

Because `Partition` is NP-complete even when the input consists of distinct positive integers (Garey–Johnson [SP12], cited in `arXiv:1604.06302v3` as `\cite{GJ79}`), and both reductions handle duplicate values cleanly by indexing elements $1, \dots, n$, NP-hardness holds under either the set or multiset convention.

All claims above are independently cross-checked in exact integer arithmetic (zero floats) by [verify.py](verify.py): exhaustive verification over small `Partition` instances (including edge cases $n=1$, $a_i = B$, $a_i > B$, and duplicates), equivalence of brute-force `#DDCC` solving and the Lemma `lem:nDDCC-poly` DP recurrence, structural invariants (1)–(3), forward/backward witness bijections, and corrupted-certificate rejections.
