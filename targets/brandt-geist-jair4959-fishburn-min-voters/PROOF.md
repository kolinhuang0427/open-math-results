# Exact Minimum Odd Voter Count ($n^* = 5$) for Fishburn-Strategyproof Majoritarian Impossibility

## Problem Statement

Let $A$ be a finite set of $m \ge 5$ alternatives and $N = \{1, \dots, n\}$ a set of $n \ge 3$ voters with $n$ odd, as in Brandt & Geist (*JAIR* **55**, 2016, pp. 565–602, `doi:10.1613/jair.4959`, §2.1 p. 568). Each voter $i \in N$ submits a strict linear order $R_i$ on $A$ (strict part $P_i$). For a profile $R = (R_1, \dots, R_n) \in \mathcal{R}(A)^n$, define the majority margin $w_R(x, y) := |\{i \in N : x R_i y\}| - |\{i \in N : y R_i x\}|$ and the strict majority relation $P_M(R) := \{(x, y) \in A \times A : w_R(x, y) > 0\}$. Since $n$ is odd, $P_M(R)$ is a strict tournament on $A$.

Let $\mathcal{T}_{m, n}$ denote the set of strict tournaments on $A$ that are realizable as $P_M(R)$ for some $R \in \mathcal{R}(A)^n$. An **$n$-voter majoritarian social choice function (SCF)** on $A$ is a map $f : \mathcal{R}(A)^n \to 2^A \setminus \{\emptyset\}$ that is neutral ($f(\pi(R)) = \pi(f(R))$ for every permutation $\pi$ of $A$) and depends only on $P_M(R)$; we write $f(T) := f(R)$ for $T = P_M(R) \in \mathcal{T}_{m, n}$.

- **Pareto-optimality (PO):** For every $R \in \mathcal{R}(A)^n$ and $x, y \in A$, if $y P_i x$ for all $i \in N$, then $x \notin f(R)$.
- **Fishburn preference extension ($R^{\mathbf{F}}_i$):** For nonempty $X, Y \subseteq A$, $Y R^{\mathbf{F}}_i X$ holds iff:
  1. $y R_i w$ for all $y \in Y \setminus X$ and $w \in X \cap Y$,
  2. $w R_i x$ for all $w \in X \cap Y$ and $x \in X \setminus Y$, and
  3. $y R_i x$ for all $y \in Y \setminus X$ and $x \in X \setminus Y$.
  Write $Y P^{\mathbf{F}}_i X$ for the strict part ($Y R^{\mathbf{F}}_i X$ and not $X R^{\mathbf{F}}_i Y$).
- **Fishburn-strategyproofness ($P^{\mathbf{F}}$-SP):** There do not exist profiles $R, R' \in \mathcal{R}(A)^n$ and a voter $j \in N$ such that $R_i = R'_i$ for all $i \neq j$ and $f(R') P^{\mathbf{F}}_j f(R)$.

*Note on a minor typo in the source paper:* Brandt & Geist (p. 569) state "$x$ covers $y$ iff $x P_M y$ and for all $z \in A$, $y P_M z$ implies $y P_M z$"; we use the standard definition "$y P_M z$ implies $x P_M z$". The uncovered set $\mathrm{UC}(T)$ consists of all $y \in A$ covered by no $x \in A$.

Brandt & Geist Theorem 3 (p. 591) proved that for all $m \ge 5$ and all odd $n \ge 7$, no $n$-voter majoritarian SCF satisfies PO and $P^{\mathbf{F}}$-SP, and left open (§5.2 p. 593, §6 p. 594) whether $n \ge 7$ can be lowered below $7$.

## Main Theorem

**Theorem.** In the odd-$n$ framework of Brandt & Geist (2016), the exact minimum odd number of voters for which no $n$-voter majoritarian SCF on $m \ge 5$ alternatives satisfies both Pareto-optimality and Fishburn-strategyproofness is **$n^* = 5$**:

1. **(Impossibility)** For all $m \ge 5$ and all odd $n \ge 5$, no $n$-voter majoritarian SCF on $m$ alternatives satisfies PO and $P^{\mathbf{F}}$-SP.
2. **(Sharpness)** For $n = 3$ and $m = 5$, there exists an explicit neutral $3$-voter majoritarian SCF $f_3$ satisfying PO and $P^{\mathbf{F}}$-SP (whereas the uncovered set $\mathrm{UC}$ itself fails $P^{\mathbf{F}}$-SP at $n = 3, m = 5$).

## Encoding Convention

Take $A = \{0, 1, 2, 3, 4\}$ and fix the ordered list of $10$ unordered pairs:
$$\text{PAIRS} = \bigl((0,1), (0,2), (0,3), (0,4), (1,2), (1,3), (1,4), (2,3), (2,4), (3,4)\bigr).$$
A tournament $T$ on $A$ is encoded by a $10$-tuple $v \in \{0, 1\}^{10}$ where $v_k = 0$ if $(i, j) \in T$ and $v_k = 1$ if $(j, i) \in T$ for $\text{PAIRS}[k] = (i, j)$. For a permutation $\pi$ of $A$, $\pi(T)$ denotes the relabeled tournament $\{(\pi(a), \pi(b)) : (a, b) \in T\}$ (so $\pi$ maps labels of $T$ to labels of $\pi(T)$). Canonical representatives of the $12$ isomorphism classes $T_0, \dots, T_{11}$ of $5$-tournaments are ordered by LSB integer value $\sum_{k=0}^9 v_k 2^k$. A linear order is written as a tuple from top (most preferred) to bottom (least preferred).

Five canonical tournaments appear in the proof:

| ID | Vector over `PAIRS` | Directed edges differing from transitive $0>1>2>3>4$ | $\mathrm{UC}(T)$ | $\|\mathrm{Aut}(T)\|$ / orbits |
| :--- | :--- | :--- | :--- | :--- |
| $T_0$ | `(0,0,0,0,0,0,0,0,0,0)` | *(none)* | $\{0\}$ | $1$ / singletons |
| $T_4$ | `(0,0,0,1,0,0,0,0,0,0)` | $4 \to 0$ | $\{0, 1, 4\}$ | $1$ / singletons |
| $T_8$ | `(0,0,1,1,0,0,0,0,0,0)` | $3 \to 0,\; 4 \to 0$ | $\{0, 1, 3\}$ | $1$ / singletons |
| $T_9$ | `(0,0,0,1,0,1,0,0,0,0)` | $4 \to 0,\; 3 \to 1$ | $\{0, 1, 2, 3, 4\}$ | $3$ / $\{0\},\{1,2,3\},\{4\}$ |
| $T_{10}$ | `(1,0,0,1,0,1,0,0,0,0)` | $1 \to 0,\; 4 \to 0,\; 3 \to 1$ | $\{0, 1, 2, 3\}$ | $1$ / singletons |

*(Verify $\mathrm{Aut}(T_9)$: the permutation $\alpha = (0)(1\,2\,3)(4)$ fixes $0$ and $4$, preserves $0 \to \{1,2,3\}$, $\{1,2,3\} \to 4$, $4 \to 0$, and cycles $1 \to 2 \to 3 \to 1$.)*

## Proof of Part 1 (Impossibility for $m \ge 5$, odd $n \ge 5$)

Our proof is completely self-contained and does not invoke Brandt & Geist's Theorem 1 or Lemma 2.

### Step 1: Base case $(m = 5, n = 5)$

Assume for contradiction that $f$ is a $5$-voter majoritarian SCF on $A = \{0, 1, 2, 3, 4\}$ satisfying PO and $P^{\mathbf{F}}$-SP.

**Direct $5$-voter PO witnesses (forcing $f(T) \subseteq \mathrm{UC}(T)$ for $T \in \{T_0, T_4, T_8\}$).**
- **$T_0$:** In the unanimous $5$-voter profile $((0,1,2,3,4))^5$, the strict majority tournament is $T_0$ and $0$ strictly beats $1, 2, 3, 4$ in every voter's ranking. By PO, $1, 2, 3, 4 \notin f(T_0)$. By nonemptiness, $f(T_0) = \{0\}$.
- **$T_4$:** In the $5$-voter profile
  $$R^{(T_4)} = \bigl((0,1,2,3,4),\; (0,1,2,3,4),\; (4,0,1,2,3),\; (4,0,1,2,3),\; (1,2,3,4,0)\bigr),$$
  voters $3, 4, 5$ rank $4 > 0$ ($3$ vs $2$), so $4 \to 0$; voters $1, 2, 3, 4$ rank $0 > 1$ ($4$ vs $1$), so $0 \to 1$; for every other pair $(i, j)$ with $i < j$, at least $3$ voters rank $i > j$ (e.g., $4$ beats $\{1,2,3\}$ only in voters $3, 4$, so $1, 2, 3 \to 4$ by $3$ vs $2$). Thus $P_M(R^{(T_4)}) = T_4$. Moreover, $1$ ranks strictly above both $2$ and $3$ in all $5$ voters, so by PO, $2, 3 \notin f(T_4)$, hence $f(T_4) \subseteq \{0, 1, 4\}$.
- **$T_8$:** In the $5$-voter profile
  $$R^{(T_8)} = \bigl((0,1,2,3,4),\; (0,1,2,3,4),\; (3,4,0,1,2),\; (3,4,0,1,2),\; (1,2,3,4,0)\bigr),$$
  voters $3, 4, 5$ rank $3 > 0$ and $4 > 0$ (3 vs 2), while for every other pair $(i, j)$ with $i < j$ at least 3 voters rank $i > j$, so $P_M(R^{(T_8)}) = T_8$. Moreover, $1$ ranks strictly above $2$ and $3$ ranks strictly above $4$ in all $5$ voters, so by PO, $2, 4 \notin f(T_8)$, hence $f(T_8) \subseteq \{0, 1, 3\}$.
- **$T_9$:** By neutrality under $\alpha = (0)(1\,2\,3)(4)$, $f(T_9)$ is a nonempty union of the orbits $\{0\}, \{1, 2, 3\}, \{4\}$ (7 possibilities).

*(All $8$ direct $5$-voter PO domination checks are re-verified mechanically in `verify.py`.)*

**19-clause minimal unsatisfiable core (MUS) of $5$-voter $P^{\mathbf{F}}$-manipulations.**
Each row below gives a pair of $5$-voter profiles $R = (R_1, R_2, R_3, R_4, \mu)$ and $R' = (R_1, R_2, R_3, R_4, \mu')$ differing only in voter $5$, such that $P_M(R) = T_{s_1}$ and $P_M(R') = \pi(T_{s_2})$ (so neutrality gives $f(R') = \pi(f(T_{s_2}))$). Whenever $f(T_{s_1}) = X_1$ and $f(T_{s_2}) = X_2$, setting $Y := \pi(X_2)$ satisfies $Y P^{\mathbf{F}}_\mu X_1$, contradicting $P^{\mathbf{F}}$-SP.

| # | Forbidden pair $(f(T_{s_1})=X_1,\; f(T_{s_2})=X_2)$ | $\pi$ | $Y = \pi(X_2)$ | $R_1, R_2, R_3, R_4$ | $\mu$ | $\mu'$ |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | $T_0:\{0\},\; T_4:\{0\}$ | `(1,2,3,4,0)` | `{1}` | `(4,3,2,1,0), (4,3,2,0,1), (0,1,2,3,4), (0,1,2,3,4)` | `(1,0,2,3,4)` | `(1,2,3,4,0)` |
| 1 | $T_0:\{0\},\; T_4:\{1\}$ | `(0,1,2,3,4)` | `{1}` | `(4,3,2,1,0), (3,2,4,0,1), (0,1,2,3,4), (0,1,2,3,4)` | `(1,0,2,3,4)` | `(1,4,0,2,3)` |
| 2 | $T_0:\{0\},\; T_4:\{4\}$ | `(2,0,3,4,1)` | `{1}` | `(0,1,2,3,4), (0,1,2,3,4), (2,0,3,4,1), (2,0,3,4,1)` | `(1,0,2,3,4)` | `(3,4,1,2,0)` |
| 3 | $T_0:\{0\},\; T_4:\{0,1\}$ | `(0,1,2,3,4)` | `{0,1}` | `(4,3,2,1,0), (3,2,4,0,1), (0,1,2,3,4), (0,1,2,3,4)` | `(1,0,2,3,4)` | `(1,4,0,2,3)` |
| 4 | $T_0:\{0\},\; T_4:\{0,4\}$ | `(1,2,3,4,0)` | `{0,1}` | `(4,3,2,1,0), (4,3,2,0,1), (0,1,2,3,4), (0,1,2,3,4)` | `(1,0,2,3,4)` | `(1,2,3,4,0)` |
| 5 | $T_0:\{0\},\; T_4:\{1,4\}$ | `(2,0,3,4,1)` | `{0,1}` | `(0,1,2,3,4), (0,1,2,3,4), (2,0,3,4,1), (2,0,3,4,1)` | `(1,0,2,3,4)` | `(3,4,1,2,0)` |
| 6 | $T_0:\{0\},\; T_8:\{0\}$ | `(1,2,3,0,4)` | `{1}` | `(0,1,2,3,4), (0,1,2,3,4), (2,3,0,4,1), (2,3,0,4,1)` | `(1,0,2,3,4)` | `(4,1,2,3,0)` |
| 7 | $T_0:\{0\},\; T_8:\{1\}$ | `(0,1,2,3,4)` | `{1}` | `(4,3,2,1,0), (2,4,3,0,1), (0,1,2,3,4), (0,1,2,3,4)` | `(1,0,2,3,4)` | `(1,3,4,0,2)` |
| 8 | $T_0:\{0\},\; T_8:\{3\}$ | `(2,0,3,1,4)` | `{1}` | `(0,3,1,4,2), (1,2,0,3,4), (0,1,2,3,4), (4,2,3,0,1)` | `(1,0,2,3,4)` | `(4,3,2,1,0)` |
| 9 | $T_0:\{0\},\; T_8:\{0,1\}$ | `(0,1,2,3,4)` | `{0,1}` | `(4,3,2,1,0), (2,4,3,0,1), (0,1,2,3,4), (0,1,2,3,4)` | `(1,0,2,3,4)` | `(1,3,4,0,2)` |
| 10 | $T_0:\{0\},\; T_8:\{0,3\}$ | `(1,2,3,0,4)` | `{0,1}` | `(0,1,2,3,4), (0,1,2,3,4), (2,3,0,4,1), (2,3,0,4,1)` | `(1,0,2,3,4)` | `(4,1,2,3,0)` |
| 11 | $T_0:\{0\},\; T_8:\{1,3\}$ | `(2,0,3,1,4)` | `{0,1}` | `(0,3,1,4,2), (1,2,0,3,4), (0,1,2,3,4), (4,2,3,0,1)` | `(1,0,2,3,4)` | `(4,3,2,1,0)` |
| 12 | $T_0:\{0\},\; T_9:\{0\}$ | `(1,2,3,4,0)` | `{1}` | `(4,3,2,1,0), (3,4,2,0,1), (0,1,2,3,4), (0,1,2,3,4)` | `(1,0,2,3,4)` | `(1,4,2,3,0)` |
| 13 | $T_0:\{0\},\; T_9:\{1,2,3\}$ | `(0,1,2,3,4)` | `{1,2,3}` | `(4,3,2,1,0), (4,0,2,3,1), (0,1,2,3,4), (0,1,2,3,4)` | `(1,2,3,0,4)` | `(3,1,2,4,0)` |
| 14 | $T_0:\{0\},\; T_9:\{4\}$ | `(2,0,3,4,1)` | `{1}` | `(0,1,2,3,4), (0,1,2,3,4), (2,4,0,3,1), (2,4,0,3,1)` | `(1,0,2,3,4)` | `(3,4,1,2,0)` |
| 15 | $T_0:\{0\},\; T_9:\{0,1,2,3\}$ | `(0,1,2,3,4)` | `{0,1,2,3}` | `(4,3,2,1,0), (4,0,2,3,1), (0,1,2,3,4), (0,1,2,3,4)` | `(1,2,3,0,4)` | `(3,1,2,4,0)` |
| 16 | $T_0:\{0\},\; T_9:\{0,4\}$ | `(1,2,3,4,0)` | `{0,1}` | `(4,3,2,1,0), (3,4,2,0,1), (0,1,2,3,4), (0,1,2,3,4)` | `(1,0,2,3,4)` | `(1,4,2,3,0)` |
| 17 | $T_4:\{0,1,4\},\; T_9:\{1,2,3,4\}$ | `(3,0,1,4,2)` | `{0,1,2,4}` | `(0,1,2,3,4), (4,0,1,2,3), (3,4,0,1,2), (2,3,1,4,0)` | `(2,0,1,3,4)` | `(3,0,1,4,2)` |
| 18 | $T_8:\{0,1,3\},\; T_9:\{0,1,2,3,4\}$ | `(0,1,2,3,4)` | `{0,1,2,3,4}` | `(0,1,2,3,4), (0,1,2,3,4), (3,4,0,1,2), (3,1,4,0,2)` | `(2,4,1,3,0)` | `(2,4,0,3,1)` |

**Deduction of the contradiction:**
1. Since $f(T_0) = \{0\}$ and $f(T_4)$ is a nonempty subset of $\{0, 1, 4\}$, rows **0–5** eliminate all six proper nonempty subsets $\{0\}, \{1\}, \{4\}, \{0,1\}, \{0,4\}, \{1,4\}$ (in each row, $\mu$ ranks $1$ above $0$, so both $\{1\} P^{\mathbf{F}}_\mu \{0\}$ and $\{0,1\} P^{\mathbf{F}}_\mu \{0\}$ hold). Thus **$f(T_4) = \{0, 1, 4\}$**.
2. Since $f(T_0) = \{0\}$ and $f(T_8)$ is a nonempty subset of $\{0, 1, 3\}$, rows **6–11** eliminate all six proper nonempty subsets $\{0\}, \{1\}, \{3\}, \{0,1\}, \{0,3\}, \{1,3\}$ (similarly, $\{1\} P^{\mathbf{F}}_\mu \{0\}$ and $\{0,1\} P^{\mathbf{F}}_\mu \{0\}$). Thus **$f(T_8) = \{0, 1, 3\}$**.
3. Since $f(T_0) = \{0\}$ and $f(T_9)$ is a nonempty union of the orbits $\{0\}, \{1,2,3\}, \{4\}$, rows **12–16** eliminate $\{0\}, \{1,2,3\}, \{4\}, \{0,1,2,3\}, \{0,4\}$ (for rows 12, 14, 16, $1 \succ_\mu 0$; for rows 13, 15, $\{1,2,3\} \succ_\mu 0$). Thus **$f(T_9) \in \{\{1,2,3,4\}, \{0,1,2,3,4\}\}$**.
4. If $f(T_9) = \{1,2,3,4\}$, row **17** compares $Y = \{0,1,2,4\}$ against $X = f(T_4) = \{0,1,4\}$ under $\mu = (2,0,1,3,4)$: here $Y \setminus X = \{2\}$, $X \cap Y = \{0,1,4\}$, $X \setminus Y = \emptyset$, and $2$ ranks strictly above $\{0,1,4\}$, so $Y P^{\mathbf{F}}_\mu X$. Contradiction.
5. If $f(T_9) = \{0,1,2,3,4\}$, row **18** compares $Y = \{0,1,2,3,4\}$ against $X = f(T_8) = \{0,1,3\}$ under $\mu = (2,4,1,3,0)$: here $Y \setminus X = \{2,4\}$, $X \cap Y = \{0,1,3\}$, $X \setminus Y = \emptyset$, and both $2, 4$ rank strictly above $\{0,1,3\}$, so $Y P^{\mathbf{F}}_\mu X$. Contradiction.

*(Note: rows 0–16 even hold under the weaker Kelly extension, while rows 17–18 are strict-superset Fishburn manipulations — every single row is human-checkable and verified independently by exact vote tallying in `verify.py`. Dropping any single one of the 19 rows leaves at least one surviving tuple among the $1 \cdot 7 \cdot 7 \cdot 7 = 343$ orbit-respecting candidates.)*

### Step 2: Extension to all odd $n \ge 5$ (for $m = 5$)

Let $n = 5 + 2r$ with integer $r \ge 0$. Suppose $f$ is an $n$-voter majoritarian SCF on $A = \{0,1,2,3,4\}$ satisfying PO and $P^{\mathbf{F}}$-SP.

- **Preserving every PO witness:** For each $5$-voter PO witness $(R_1, \dots, R_5)$ realizing $T \in \{T_0, T_4, T_8\}$ with $y$ strictly above $x$ in all $5$ voters, enumerate $A \setminus \{x, y\} = \{v_1, v_2, v_3\}$ and define
  $$Q^+_{y,x} := (y, x, v_1, v_2, v_3), \qquad Q^-_{y,x} := (v_3, v_2, v_1, y, x).$$
  Adding the pair $(Q^+_{y,x}, Q^-_{y,x})$ increases $w(y, x)$ by $+2$ (preserving $y P_M x$, since $w(y, x) \ge 1$ already), adds $0$ to $w(a, b)$ for every other pair $\{a, b\} \neq \{y, x\}$ (since $Q^+$ and $Q^-$ reverse $\{y, x\}$ vs $\{v_s\}$ and reverse all pairs inside $\{v_1, v_2, v_3\}$), and keeps $y$ strictly above $x$ in both added voters. Appending $r$ copies of $(Q^+_{y,x}, Q^-_{y,x})$ yields an $n$-voter profile with exact strict majority tournament $T$ in which $y$ strictly Pareto-dominates $x$. Hence $f(T_0) = \{0\}$, $f(T_4) \subseteq \{0, 1, 4\}$, and $f(T_8) \subseteq \{0, 1, 3\}$ still hold (and neutrality still constrains $f(T_9)$ to the $7$ unions of orbits).
- **Preserving every MUS manipulation witness:** Fix $S := (0,1,2,3,4)$ and $S^{\mathrm{rev}} := (4,3,2,1,0)$. For each row $0, \dots, 18$, append $r$ copies of $(S, S^{\mathrm{rev}})$ to both $R$ and $R'$. Every pair $(S, S^{\mathrm{rev}})$ contributes $0$ to all pairwise margins, leaving $P_M(R^{(n)}) = T_{s_1}$ and $P_M(R'^{(n)}) = \pi(T_{s_2})$ unchanged while keeping $R^{(n)}$ and $R'^{(n)}$ identical on all voters except voter $5$ ($\mu$ vs $\mu'$). Thus the exact same $19$ clauses forbid all $343$ assignments, a contradiction.

*(Verified concretely at $n = 7$ and $n = 9$ in `verify.py`.)*

### Step 3: Induction to all $m \ge 5$ (for every fixed odd $n \ge 5$)

Fix any odd $n \ge 5$. We prove by induction on $m \ge 5$ that no $n$-voter majoritarian SCF on $m$ alternatives satisfies PO and $P^{\mathbf{F}}$-SP. The base case $m = 5$ is Step 2.

For the inductive step, suppose $f$ is an $n$-voter majoritarian SCF on $A^+ := A \cup \{e\}$ (where $|A| = m \ge 5$ and $e \notin A$) satisfying PO and $P^{\mathbf{F}}$-SP. Note that when $n$ is fixed and $m$ grows, not every tournament on $A$ lies in $\mathcal{T}_{m, n}$; we define $f_e : \mathcal{R}(A)^n \to 2^A \setminus \{\emptyset\}$ directly on $n$-voter profiles as follows. Given any $R = (R_1, \dots, R_n) \in \mathcal{R}(A)^n$, form $R^{+e} = (R_1^{+e}, \dots, R_n^{+e}) \in \mathcal{R}(A^+)^n$ by appending $e$ to the bottom of every voter's ranking, and set $f_e(R) := f(R^{+e})$.

1. **Well-defined and nonempty:** Every $a \in A$ ranks strictly above $e$ in all $n$ voters of $R^{+e}$, so by PO of $f$, $e \notin f(R^{+e})$. Since $f(R^{+e}) \neq \emptyset$, we have $\emptyset \neq f_e(R) \subseteq A$.
2. **Majoritarian:** For any $a, b \in A$, $w_{R^{+e}}(a, b) = w_R(a, b)$, and for every $a \in A$, $w_{R^{+e}}(a, e) = n > 0$. Hence $P_M(R^{+e})$ is uniquely determined by $P_M(R)$ (it is $P_M(R)$ with Condorcet loser $e$ appended), so $f_e(R)$ depends only on $P_M(R)$. For any permutation $\pi$ of $A$, extending it to $\pi^+$ on $A^+$ with $\pi^+(e) = e$ gives $(\pi(R))^{+e} = \pi^+(R^{+e})$, so $f_e(\pi(R)) = f(\pi^+(R^{+e})) = \pi^+(f(R^{+e})) = \pi(f_e(R))$ (since $e \notin f(R^{+e})$).
3. **Pareto-optimal:** If $y P_i x$ for all $i \in N$ in $R$ ($x, y \in A$), then $y P_i^{+e} x$ for all $i \in N$ in $R^{+e}$, so by PO of $f$, $x \notin f(R^{+e}) = f_e(R)$.
4. **$P^{\mathbf{F}}$-strategyproof:** If $R, R' \in \mathcal{R}(A)^n$ differ only in voter $j$'s ranking and $f_e(R') P^{\mathbf{F}}_{R_j} f_e(R)$, then $R^{+e}, R'^{+e} \in \mathcal{R}(A^+)^n$ differ only in voter $j$'s ranking. Since $e \notin f_e(R) \cup f_e(R')$ and $R_j^{+e}|_A = R_j$, IIA of Fishburn's extension yields $f(R'^{+e}) = f_e(R') P^{\mathbf{F}}_{R_j^{+e}} f_e(R) = f(R^{+e})$, contradicting $P^{\mathbf{F}}$-SP of $f$.

This contradicts the induction hypothesis for $m$ alternatives, completing Part 1. $\square$

## Proof of Part 2 (Sharpness: $n = 3, m = 5$)

Define $f_3 : \mathcal{T}_{5, 3} \to 2^A \setminus \{\emptyset\}$ (in fact on all $1024$ tournaments on $A = \{0, 1, 2, 3, 4\}$) by:
- $f_3(T_i) := \mathrm{UC}(T_i)$ for all $i \in \{0, 1, \dots, 11\} \setminus \{10\}$, and
- $f_3(T_{10}) := \{0, 1, 3\} \subsetneq \mathrm{UC}(T_{10}) = \{0, 1, 2, 3\}$ (where $T_{10} = (1,0,0,1,0,1,0,0,0,0)$ has edges $0\to\{2,3\},\; 1\to\{0,2,4\},\; 2\to\{3,4\},\; 3\to\{1,4\},\; 4\to\{0\}$),
extended equivariantly to every $5$-tournament $T = \pi(T_i)$ by $f_3(T) := \pi(f_3(T_i))$.

1. **Well-defined, nonempty, and neutral:** For $i \neq 10$, $\mathrm{UC}$ is automorphism-invariant and nonempty. For $i = 10$, $|\mathrm{Aut}(T_{10})| = 1$ (uniquely verified in `verify.py`: out-degrees are $\deg^+(1)=3$, $\deg^+(0)=\deg^+(2)=\deg^+(3)=2$, $\deg^+(4)=1$, and the remaining three vertices have distinct in-neighbors $0 \leftarrow \{1,4\}$, $2 \leftarrow \{0,1\}$, $3 \leftarrow \{0,2\}$), so the isomorphism $\pi$ from $T_{10}$ to any copy of $T_{10}$ is unique. Hence $f_3$ is well-defined, nonempty ($|f_3(T_{10})| = 3$), depends only on $P_M(R)$, and is neutral (also explicitly checked for the generating set $\{(0\,1), (0\,1\,2\,3\,4)\}$ of $S_5$ across all $1024$ tournaments in `verify.py`).
2. **Pareto-optimal:** For any odd $n$ and any profile $R \in \mathcal{R}(A)^n$, if $y$ strictly Pareto-dominates $x$ ($y P_i x$ for all $i \in N$), then $y P_M x$, and for every $z \in A$, transitivity of each $P_i$ implies $\{i \in N : x P_i z\} \subseteq \{i \in N : y P_i z\}$, so $x P_M z \implies y P_M z$. Thus $y$ covers $x$ in $P_M(R)$, meaning $x \notin \mathrm{UC}(P_M(R))$. Since $f_3(T) \subseteq \mathrm{UC}(T)$ for every $T$, $f_3$ is Pareto-optimal.
3. **$P^{\mathbf{F}}$-strategyproof for $n = 3, m = 5$:** Suppose for contradiction that some profile $(R_1, R_2, R_3) \in \mathcal{R}(A)^3$ is $P^{\mathbf{F}}$-manipulated by voter $j \in \{1, 2, 3\}$ submitting $R'_j$. Since $f_3$ is majoritarian, it is anonymous (depends only on pairwise majority counts), so we may relabel the voters so that $j = 3$. By neutrality of $f_3$ and relabeling invariance of $R^{\mathbf{F}}$, applying the permutation $\pi$ sending $R_1$ to $(0, 1, 2, 3, 4)$ reduces the claim to profiles with $R_1 = (0, 1, 2, 3, 4)$. `verify.py` exhaustively checks all $120$ choices of $R_2 \in S_5$, all $120$ choices of $R_3 \in S_5$, and all reachable manipulated tournaments $T_2 = P_M(R_1, R_2, R'_3)$ (up to $120$ distinct tournaments when $R_2 = R_1^{\mathrm{rev}}$), finding **$0$** $P^{\mathbf{F}}$-manipulations.

*Remark (pure $\mathrm{UC}$ fails at $n = 3, m = 5$):* For $R = ((0,1,2,3,4), (1,3,4,0,2), (2,4,3,0,1))$ and voter $3$ reporting $R'_3 = (4,2,3,0,1)$, $\mathrm{UC}(P_M(R)) = \{0,1,3\}$ and $\mathrm{UC}(P_M(R')) = \{0,1,3,4\}$, with $\{0,1,3,4\} P^{\mathbf{F}}_3 \{0,1,3\}$ since $4 \succ_3 \{0,1,3\}$.

Together, Parts 1 and 2 establish that the exact minimum odd voter count in Brandt & Geist Theorem 3 is $n^* = 5$. $\square$

## Computational Verification

Run:
```text
.venv/bin/python -B -W error -u targets/brandt-geist-jair4959-fishburn-min-voters/verify.py
```
`verify.py` imports only `ast` and `sys`, passes an AST self-audit forbidding floats, complex numbers, division, modulo, exponentiation, shifts, and bitwise operators, and verifies every claim above in pure integer arithmetic (`ALL_CHECKS_PASSED`).

## Scope and Non-Claims

- This proof settles Brandt & Geist's exact odd-$n$ framework ($n \ge 3$ odd, $m \ge 5$, neutral majoritarian SCFs, strict linear individual preferences), improving Theorem 3 from $n \ge 7$ to $n \ge 5$ and proving $n = 3, m = 5$ is satisfiable.
- It does **not** settle even voter counts ($n = 4, 6$, where weak majority relations admit ties), nor non-neutral $n = 5$ majoritarian SCFs (though Remark 1 of Brandt & Geist notes neutrality is unnecessary for unrestricted $n$), nor $n = 3$ for $m \ge 6$.
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4 / Isabelle.
