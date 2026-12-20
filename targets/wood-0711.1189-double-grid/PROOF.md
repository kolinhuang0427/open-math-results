# Disproof of David R. Wood's Double-Grid Conjecture (`arXiv:0711.1189v4`, §3, eq. (2))

## Statement Refuted

In *Clique Minors in Cartesian Products of Graphs*, `arXiv:0711.1189v4` (v1: 2007-11-08, v4: 2011-09-23; *New York J. Mathematics* **17**:627–682, 2011), Section 3 (*Hadwiger Number of Grid Graphs*, `\seclabel{Grids}`), Wood considers the *double-grid* $P_n \square P_m \square P_2$ for integers $n \ge m \ge 2$, where $P_k = (1, 2, \dots, k)$ is the $k$-vertex path (Section 2 *Preliminaries*) and $\square$ is the Cartesian product:
- Vertex set: $\{0, \dots, n-1\} \times \{0, \dots, m-1\} \times \{0, 1\}$ (shifting Wood's 1-based indices $[n]\times[m]\times[2]$ by $-1$ in each coordinate).
- Edges: two vertices $(x_1, y_1, z_1)$ and $(x_2, y_2, z_2)$ are adjacent iff $|x_1 - x_2| + |y_1 - y_2| + |z_1 - z_2| = 1$.

Wood proves $m + 2 \le \eta(P_n \square P_m \square P_2) \le 2m + 1$ (eq. (2), `\eqnlabel{DoubleGrid}`, *NYJM* VoR p. 634 eq. (2)) and conjectures:
$$\eta(P_n \square P_m \square P_2) = m + 2,$$
where $\eta(G)$ is the Hadwiger number of $G$, i.e., the largest integer $k$ such that $G$ contains a $K_k$-minor (equivalently, $k$ pairwise disjoint, nonempty, connected branch sets $B_0, \dots, B_{k-1} \subseteq V(G)$ such that for every $0 \le i < j < k$ there is an edge $uv \in E(G)$ with $u \in B_i$ and $v \in B_j$).

**Result:** The conjecture is **false**. We exhibit explicit finite counterexamples for both rectangular and square double-grids:
1. **$P_4 \square P_3 \square P_2$ ($n = 4, m = 3$)** contains a **$K_6$-minor** ($\eta \ge 6 > 5 = m + 2$, using 23 of 24 vertices).
2. **$P_4 \square P_4 \square P_2$ ($n = m = 4$)** contains a **$K_7$-minor** ($\eta \ge 7 > 6 = m + 2$, using all 32 vertices). In particular, even the square sub-conjecture $n = m$ is false!
3. **$P_5 \square P_4 \square P_2$ ($n = 5, m = 4$)** also contains a **$K_7$-minor** ($\eta \ge 7 > 6 = m + 2$, using all 40 vertices).

(In fact, by the edge-deletion/subgraph monotonicity of $\eta$, Theorems 2 and 1 immediately yield $\eta(P_n \square P_3 \square P_2) \ge 6$ for all $n \ge 4$ and $\eta(P_n \square P_4 \square P_2) \ge 7$ for all $n \ge 4$.)

---

## Theorem 1 (Square Counterexample: $\eta(P_4 \square P_4 \square P_2) \ge 7$)

Consider $P_4 \square P_4 \square P_2$ on vertex set $\{0,1,2,3\} \times \{0,1,2,3\} \times \{0,1\}$, with vertices partitioned into 7 branch sets $B_0, \dots, B_6$ specified by the two layers $z = 0$ and $z = 1$ (rows $y = 0,1,2,3$ top-to-bottom, columns $x = 0,1,2,3$ left-to-right):

```
z = 0:          z = 1:
  0  0  0  5      4  4  4  4
  0  1  5  5      3  1  2  6
  0  0  2  3      3  6  2  6
  3  3  3  3      3  6  6  6
```

Explicitly:
- $B_0 = \{(0,0,0), (0,1,0), (0,2,0), (1,0,0), (1,2,0), (2,0,0)\}$ (size 6; path $(2,0,0)-(1,0,0)-(0,0,0)-(0,1,0)-(0,2,0)-(1,2,0)$).
- $B_1 = \{(1,1,0), (1,1,1)\}$ (size 2; single edge $(1,1,0)-(1,1,1)$).
- $B_2 = \{(2,1,1), (2,2,0), (2,2,1)\}$ (size 3; path $(2,2,0)-(2,2,1)-(2,1,1)$).
- $B_3 = \{(0,1,1), (0,2,1), (0,3,0), (0,3,1), (1,3,0), (2,3,0), (3,2,0), (3,3,0)\}$ (size 8; path $(0,1,1)-(0,2,1)-(0,3,1)-(0,3,0)-(1,3,0)-(2,3,0)-(3,3,0)-(3,2,0)$).
- $B_4 = \{(0,0,1), (1,0,1), (2,0,1), (3,0,1)\}$ (size 4; path $(0,0,1)-(1,0,1)-(2,0,1)-(3,0,1)$).
- $B_5 = \{(2,1,0), (3,0,0), (3,1,0)\}$ (size 3; path $(3,0,0)-(3,1,0)-(2,1,0)$).
- $B_6 = \{(1,2,1), (1,3,1), (2,3,1), (3,1,1), (3,2,1), (3,3,1)\}$ (size 6; path $(1,2,1)-(1,3,1)-(2,3,1)-(3,3,1)-(3,2,1)-(3,1,1)$).

**Verification.** The sets $B_0, \dots, B_6$ are nonempty, pairwise disjoint (total size $6+2+3+8+4+3+6 = 32$), and every $B_c$ induces a connected subgraph (in fact a path, as listed above). Every pair $(i, j)$ with $0 \le i < j \le 6$ is joined by an explicit edge of $P_4 \square P_4 \square P_2$ ($\ell_1$-distance $1$):

| Pair | Edge | Pair | Edge | Pair | Edge |
|---|---|---|---|---|---|
| $(0,1)$ | $(0,1,0)-(1,1,0)$ | $(1,3)$ | $(1,1,1)-(0,1,1)$ | $(2,6)$ | $(2,1,1)-(3,1,1)$ |
| $(0,2)$ | $(1,2,0)-(2,2,0)$ | $(1,4)$ | $(1,1,1)-(1,0,1)$ | $(3,4)$ | $(0,1,1)-(0,0,1)$ |
| $(0,3)$ | $(0,1,0)-(0,1,1)$ | $(1,5)$ | $(1,1,0)-(2,1,0)$ | $(3,5)$ | $(3,2,0)-(3,1,0)$ |
| $(0,4)$ | $(0,0,0)-(0,0,1)$ | $(1,6)$ | $(1,1,1)-(1,2,1)$ | $(3,6)$ | $(0,2,1)-(1,2,1)$ |
| $(0,5)$ | $(2,0,0)-(3,0,0)$ | $(2,3)$ | $(2,2,0)-(3,2,0)$ | $(4,5)$ | $(3,0,1)-(3,0,0)$ |
| $(0,6)$ | $(1,2,0)-(1,2,1)$ | $(2,4)$ | $(2,1,1)-(2,0,1)$ | $(4,6)$ | $(3,0,1)-(3,1,1)$ |
| $(1,2)$ | $(1,1,1)-(2,1,1)$ | $(2,5)$ | $(2,1,1)-(2,1,0)$ | $(5,6)$ | $(3,1,0)-(3,1,1)$ |

Hence $P_4 \square P_4 \square P_2$ contains a $K_7$-minor (all $\binom{7}{2} = 21$ pairs realized), so $\eta(P_4 \square P_4 \square P_2) \ge 7 > 6 = 4 + 2$. $\square$

---

## Theorem 2 (Smallest Rectangular Counterexample: $\eta(P_4 \square P_3 \square P_2) \ge 6$)

Consider $P_4 \square P_3 \square P_2$ on vertex set $\{0,1,2,3\} \times \{0,1,2\} \times \{0,1\}$, with 6 branch sets $B_0, \dots, B_5$ and one unused vertex $(0,1,1)$ (denoted `.`):

```
z = 0:          z = 1:
  0  3  3  5      5  5  5  5
  0  1  3  5      .  1  3  3
  0  2  2  5      0  4  4  4
```

Explicitly (every branch set is a path):
- $B_0 = \{(0,0,0), (0,1,0), (0,2,0), (0,2,1)\}$ (size 4; path $(0,0,0)-(0,1,0)-(0,2,0)-(0,2,1)$).
- $B_1 = \{(1,1,0), (1,1,1)\}$ (size 2; edge $(1,1,0)-(1,1,1)$).
- $B_2 = \{(1,2,0), (2,2,0)\}$ (size 2; edge $(1,2,0)-(2,2,0)$).
- $B_3 = \{(1,0,0), (2,0,0), (2,1,0), (2,1,1), (3,1,1)\}$ (size 5; path $(1,0,0)-(2,0,0)-(2,1,0)-(2,1,1)-(3,1,1)$).
- $B_4 = \{(1,2,1), (2,2,1), (3,2,1)\}$ (size 3; path $(1,2,1)-(2,2,1)-(3,2,1)$).
- $B_5 = \{(0,0,1), (1,0,1), (2,0,1), (3,0,1), (3,0,0), (3,1,0), (3,2,0)\}$ (size 7; path $(0,0,1)-(1,0,1)-(2,0,1)-(3,0,1)-(3,0,0)-(3,1,0)-(3,2,0)$).

**Verification.** The sets $B_0, \dots, B_5$ are nonempty, pairwise disjoint (total size $4+2+2+5+3+7 = 23$, leaving $(0,1,1)$ unused), and each induces a path. All $\binom{6}{2} = 15$ pairwise edges ($\ell_1$-distance $1$) are:

| Pair | Edge | Pair | Edge | Pair | Edge |
|---|---|---|---|---|---|
| $(0,1)$ | $(0,1,0)-(1,1,0)$ | $(1,2)$ | $(1,1,0)-(1,2,0)$ | $(2,4)$ | $(1,2,0)-(1,2,1)$ |
| $(0,2)$ | $(0,2,0)-(1,2,0)$ | $(1,3)$ | $(1,1,0)-(2,1,0)$ | $(2,5)$ | $(2,2,0)-(3,2,0)$ |
| $(0,3)$ | $(0,0,0)-(1,0,0)$ | $(1,4)$ | $(1,1,1)-(1,2,1)$ | $(3,4)$ | $(2,1,1)-(2,2,1)$ |
| $(0,4)$ | $(0,2,1)-(1,2,1)$ | $(1,5)$ | $(1,1,1)-(1,0,1)$ | $(3,5)$ | $(1,0,0)-(1,0,1)$ |
| $(0,5)$ | $(0,0,0)-(0,0,1)$ | $(2,3)$ | $(2,2,0)-(2,1,0)$ | $(4,5)$ | $(3,2,1)-(3,2,0)$ |

Hence $P_4 \square P_3 \square P_2$ contains a $K_6$-minor, so $\eta(P_4 \square P_3 \square P_2) \ge 6 > 5 = 3 + 2$. $\square$

---

## Remark (Additional Witness $P_5 \square P_4 \square P_2$)

$P_5 \square P_4 \square P_2$ also contains a $K_7$-minor (verified directly in `verify.py`, alongside a second $K_6$-minor in $P_5 \square P_3 \square P_2$):
```
z = 0:               z = 1:
  0  5  5  5  5        4  4  4  4  4
  0  1  5  3  5        4  1  1  6  4
  0  3  2  3  5        4  4  2  6  5
  0  3  3  3  3        0  0  0  6  6
```
(This also follows immediately from Theorem 1 since $P_4 \square P_4 \square P_2 \subseteq P_5 \square P_4 \square P_2$.)

---

## Corollary

For all $n \ge m \ge 2$ with $m \in \{3, 4\}$ and $n \ge 4$, $\eta(P_n \square P_m \square P_2) \ge m + 3 > m + 2$. David R. Wood's conjecture in `arXiv:0711.1189v4`, §3, eq. (2) (`\eqnlabel{DoubleGrid}`) is therefore **disproved** (both in general and in the square restriction $n = m$).

## Computational Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/wood-0711.1189-double-grid/verify.py
```
`verify.py` is pure stdlib with zero floats, zero complex numbers, zero `ast.Div`, zero `ast.Pow`/`pow`, and an AST self-audit. It independently checks every witness grid's dimensions, vertex disjointness, nonemptiness, stack-based DFS connectivity of each branch set, the explicit Hamiltonian path ordering inside each branch set (for Theorems 1 and 2), and every single $\binom{k}{2}$ witness edge by exact $\ell_1$-distance $1$, plus verifies two independent larger witnesses ($K_7$ in $P_5 \square P_4 \square P_2$ and $K_6$ in $P_5 \square P_3 \square P_2$) and Wood's $K_{m+2}$ lower bound sanity check for $(n,m) \in \{(2,2),(3,3),(4,4)\}$.
