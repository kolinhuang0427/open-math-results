# Counterexample — Exact Asymmetric Staircase Number $\operatorname{st}(n, N)$ (Csányi, Hajnal & Nagy, *E-JC* 2016)

- **Target:** [TARGET.md](TARGET.md) (`csanyi-hajnal-nagy-ejc5697-gyarfas-staircases`)
- **Primary source:** János Csányi, Péter Hajnal, and Gábor V. Nagy, *"On the staircases of Gyárfás"*, *The Electronic Journal of Combinatorics* **23(2)** (2016), #P2.17 (`doi:10.37236/5697`; published VoR PDF `318,293` bytes, `10` pp., SHA-256 `28f7a62a6976185655aeff00c5b41310424a34062cabbecac1eed282e4547885`; preprint `arXiv:1511.03504v1`).
- **Verification script:** [verify.py](verify.py) — pure-integer standalone verifier (`ast`, `signal`, `sys` only; zero floats or `/`; SHA-256 `7d8aa24167c077a3b6caa56db2f382dac9ffb7cfc42304ff9ff52457a3f7ff8e`, `3329` AST nodes, `429` lines; independent DP == memoized DAG confirming $\operatorname{st}_0(M) = \operatorname{st}_1(M) = 10 < 11$, $R^{(10,13)}$ check giving $(11, 11)$ and Hamming distance `34`, all `260` $d_0$/$d_1$ table cells, both length-$10$ witnesses, all `4` symmetries, adjacent-only `(9, 9)`, `turns <= 0..4` giving `[(0, 9, 9), (1, 10, 10), (2, 10, 10), (3, 10, 10), (4, 10, 10)]`, and `130/130` single-cell flips raising $\operatorname{st}$ to $\ge 11$; `ALL_CHECKS_PASSED`, `RC=0`).
- **Headline result (elementary, solver-free):** **FALSE.** There exists an explicit $10 \times 13$ binary matrix $M \in \{0, 1\}^{10 \times 13}$ satisfying
  $$\operatorname{st}(10, 13) \le \operatorname{st}(M) = 10 < 11 = \left\lceil \frac{2 \cdot 10 + 13 - 2}{3} \right\rceil,$$
  refuting the paper's conjecture that $\operatorname{st}(n, N) = \left\lceil \frac{2n + N - 2}{3} \right\rceil$ holds for all $n < N < \left\lfloor \frac{5}{2} n \right\rfloor - 1$.

> **Source-version & orientation disclosure:** All definitions, environment numbers, page citations, and verbatim quotes below match the published *E-JC* **23(2)** #P2.17 VoR PDF (`2016-04-15`, `doi:10.37236/5697`, `10` pp., SHA-256 `28f7a62a6976185655aeff00c5b41310424a34062cabbecac1eed282e4547885`). The earlier preprint `arXiv:1511.03504v1` agrees in all definitions and mathematical statements (the published VoR uses a single sequential environment counter: Theorem 2 on p. 3 is the $5n/6 - 7/12$ square lower bound, Theorem 5 on p. 4 is the $\operatorname{st}_\Sigma(n, N)$ formula, and Construction 9 / Claim 10 / Corollary 11 on p. 6 give $R^{(n, N)}$). Following Section 1 (p. 2), staircases move strictly **right** or **down** (SE orientation; equivalent to NW by reversal), not SW/NE.

## 1. Exact Definitions and Conjectured Statement (*E-JC* **23(2)** #P2.17)

**Homogeneous staircase (Section 1, p. 2, verbatim):**

> "Let $M$ be a $0\text{-}1$ matrix. A $0$-staircase is a sequence $\{s_i\}_{i=1}^\ell$ of zeroes in $M$ such that $s_{i+1}$ is either to the right of $s_i$ in the same row, or it is below $s_i$ in the same column ($i=1,2,\ldots,\ell-1$). (We emphasize that $s_i$ and $s_{i+1}$ do not have to be neighbouring elements in $M$.) A $1$-staircase is defined similarly on ones of $M$. ... The length of a homogeneous staircase $S$ is the number of elements in it, we denote it as $|S|$. $S$ can be viewed as $|S|-1$ steps, where the steps can be right steps or down steps, formed by the consecutive elements of $S$."

Note in particular that steps need **not** be adjacent and **arbitrarily many turns** are permitted ($\operatorname{turn}(S)$ is introduced separately on p. 2). Under step count $|S|-1$, our counterexample likewise gives $9 < 10$.

**Extremal functions (Section 1, p. 2):** $\operatorname{st}_0(M)$ (resp. $\operatorname{st}_1(M)$) is the maximum length of a $0$-staircase (resp. $1$-staircase) in $M$, $\operatorname{st}(M) = \max\{\operatorname{st}_0(M), \operatorname{st}_1(M)\}$, and $\operatorname{st}(n, N) = \min\{\operatorname{st}(M) : M \in \{0, 1\}^{n \times N}\}$ (with $N \ge n$).

**Conjecture (Section 1, p. 3; Section 3, pp. 4–6):**

> "In section 3 we deal with $st(n,N)$. We present two constructions (hence we give upper bounds on $st(n,N)$). We conjecture that our matrices gives the right value of $st(n,N)$. Our conjecture is consistent with Gyárfás' conjecture. We will be able to prove our conjecture in certain range. Unfortunately the case of square and “near-square” matrices is still unsolved."

For $N \ge \lfloor \frac{5}{2} n \rfloor - 1$, Section 3 (Construction 6, Claim 7, Theorem 8, pp. 4–6) proves $\operatorname{st}(n, N) = \left\lceil \frac{\lceil n/2 \rceil + N - 1}{2} \right\rceil$ via $Q^{(n,N)}$. For the remaining range $n < N < \lfloor \frac{5}{2} n \rfloor - 1$, Construction 9, Claim 10, and Corollary 11 (p. 6) establish
$$\operatorname{st}(R^{(n,N)}) = \left\lceil \frac{2n + N - 2}{3} \right\rceil, \qquad \operatorname{st}(n, N) \le \left\lceil \frac{2n + N - 2}{3} \right\rceil,$$
with no $n \ge n_0$ threshold or parity restriction (Section 3, p. 4 remarks only that *"The sharpness of the bound has been validated by computer for a few additional dimensions, too, but only for small $n$ and $N$ values."*).

## 2. Explicit Counterexample $M \in \{0, 1\}^{10 \times 13}$

Take $(n, N) = (10, 13)$. First check the hypotheses:
- $n < N < \left\lfloor \frac{5}{2} n \right\rfloor - 1$: $10 < 13 < \lfloor 25 \rfloor - 1 = 24$.
- Conjectured value: $\left\lceil \frac{2 \cdot 10 + 13 - 2}{3} \right\rceil = \left\lceil \frac{31}{3} \right\rceil = 11$.
- For reference, $R^{(10,13)}$ has parameters $a = \lfloor (13 - 10 + 2)/3 \rfloor = 1$, $b = \lceil (13 - 10 - 1)/3 \rceil = 1$, $a + 11 + b = 13$, and $\operatorname{st}(R^{(10,13)}) = 11$.

Define $M \in \{0, 1\}^{10 \times 13}$ explicitly (65 ones, 65 zeros; row sums `[4, 4, 5, 6, 6, 7, 7, 8, 9, 9]`; column sums `[3, 2, 2, 3, 3, 3, 5, 7, 7, 7, 8, 8, 7]`; Hamming distance `34` from $R^{(10,13)}$):

```text
1100000000011
1000000000111
0000000111110
0000001111101
0001001101011
0010110010111
0100000111111
1000001111111
0001111111110
0011111111100
```

## 3. Elementary, Solver-Free Proof that $\operatorname{st}(M) = 10 < 11$

For $c \in \{0, 1\}$, define $d_c(r, k)$ (for $1 \le r \le 10$, $1 \le k \le 13$ with $M_{r,k} = c$) to be the maximum length of a $c$-staircase ending at $(r, k)$. Since every step moves strictly right along the same row or strictly down along the same column, $(r, k)$ satisfies the exact dynamic-programming recurrence
$$d_c(r, k) = 1 + \max\!\Big(\{0\} \cup \{d_c(r, k') : 1 \le k' < k,\ M_{r,k'} = c\} \cup \{d_c(r', k) : 1 \le r' < r,\ M_{r',k} = c\}\Big),$$
and $\operatorname{st}_c(M) = \max \{d_c(r, k) : M_{r,k} = c\}$. Each entry below is verifiable directly by inspecting the strictly earlier entries in its row and column (`.` marks $M_{r,k} \ne c$):

**Table $d_0(r, k)$ (rows $1$–$10$, columns $1$–$13$; maximum $= 10$):**

```text
 .  .  1  2  3  4  5  6  7  8  9  .  .
 .  1  2  3  4  5  6  7  8  9  .  .  .
 1  2  3  4  5  6  7  .  .  .  .  .  8
 2  3  4  5  6  7  .  .  .  .  .  8  .
 3  4  5  .  7  8  .  .  9  . 10  .  .
 4  5  .  6  .  .  8  9  . 10  .  .  .
 5  .  6  7  8  9 10  .  .  .  .  .  .
 .  6  7  8  9 10  .  .  .  .  .  .  .
 6  7  8  .  .  .  .  .  .  .  .  .  9
 7  8  .  .  .  .  .  .  .  .  .  9 10
```

**Table $d_1(r, k)$ (rows $1$–$10$, columns $1$–$13$; maximum $= 10$):**

```text
 1  2  .  .  .  .  .  .  .  .  .  3  4
 2  .  .  .  .  .  .  .  .  .  3  4  5
 .  .  .  .  .  .  .  1  2  3  4  5  .
 .  .  .  .  .  .  1  2  3  4  5  .  6
 .  .  .  1  .  .  2  3  .  5  .  6  7
 .  .  1  .  2  3  .  .  4  .  6  7  8
 .  3  .  .  .  .  .  4  5  6  7  8  9
 3  .  .  .  .  .  4  5  6  7  8  9 10
 .  .  .  2  3  4  5  6  7  8  9 10  .
 .  .  2  3  4  5  6  7  8  9 10  .  .
```

Since $\operatorname{st}_0(M) \le 10$ and $\operatorname{st}_1(M) \le 10$ directly from the two tables above, we conclude $\operatorname{st}(M) \le 10$. Equality $\operatorname{st}_0(M) = \operatorname{st}_1(M) = 10$ is witnessed by:
- $0$-staircase of length $10$ (`1`-indexed; subtract `1` for `0`-indexed):
  `[(1,3), (1,4), (1,5), (1,6), (2,6), (3,6), (4,6), (5,6), (7,6), (7,7)]`
  (`0`-indexed: `[(0,2), (0,3), (0,4), (0,5), (1,5), (2,5), (3,5), (4,5), (6,5), (6,6)]`).
- $1$-staircase of length $10$ (`1`-indexed):
  `[(1,1), (1,2), (1,12), (1,13), (2,13), (4,13), (5,13), (6,13), (7,13), (8,13)]`
  (`0`-indexed: `[(0,0), (0,1), (0,11), (0,12), (1,12), (3,12), (4,12), (5,12), (6,12), (7,12)]`).

Every consecutive pair in each witness stays in the same row with strictly larger column or in the same column with strictly larger row, and every listed entry equals its color. Therefore:
$$\operatorname{st}(10, 13) \le \operatorname{st}(M) = 10 < 11 = \left\lceil \frac{2 \cdot 10 + 13 - 2}{3} \right\rceil.$$
(As a consistency check with Theorem 5 of *E-JC* **23(2)** #P2.17, p. 4, $\operatorname{st}_0(M) + \operatorname{st}_1(M) = 20 \ge \lceil 10/2 \rceil + 13 - 1 = 17$. The same matrix also satisfies $\operatorname{st}(M) = 10$ for $1$-turn staircases, $9$ for adjacent-only staircases, and $10$ for $M^\top$, $1-M$, and $180^\circ$-rotated $M$ / $1-M$.) $\square$

## 4. Secondary SAT-Computed Remarks (Not Required for the Refutation)

The following additional facts were computed with SAT solvers and are **not** needed for the solver-free disproof $\operatorname{st}(10, 13) \le 10 < 11$ above (no DRAT certificates archived):
- Both `Cadical153` (`0.423s`) and an independent `Glucose4` run (`0.480s`, `4,810` variables, `12,845` clauses) returned `UNSAT` for $(n, N, L) = (10, 13, 10)$ (where $L = 10$ encodes the strict upper bound $\operatorname{st}(M) < 10$, i.e., no $10 \times 13$ binary matrix with $\operatorname{st}(M) \le 9$), indicating $\operatorname{st}(10, 13) = 10$ exactly.
- A `Cadical153` scan over all $4 \le n \le 10$, $n < N < \lfloor 5n/2 \rfloor - 1$ returned `UNSAT` on every pair other than $(10, 13)$, indicating $(10, 13)$ is the unique smallest counterexample.
