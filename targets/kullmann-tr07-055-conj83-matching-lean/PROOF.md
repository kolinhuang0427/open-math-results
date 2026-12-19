# Disproof of Kullmann's Exact-Distance-Matrix Matching-Leanness Conjecture (`ECCC TR07-055 Rev. 1` Conjecture 8.3 / `arXiv:1103.3693v1` Conjecture 2.7.3)

**Target:** Oliver Kullmann, *"Constraint satisfaction problems in clausal form: Autarkies, deficiency and minimal unsatisfiability"*, `ECCC TR07-055` Revision 1 (November 16, 2008), §8 Conjecture 8.3 (p. 73); bundled as `arXiv:1103.3693v1` (March 18, 2011; compiled May 2, 2018; *Fundamenta Informaticae* 109, 2011, Part II), §2.7 Conjecture 2.7.3:

> *"One of the early problems in the area of addressing graphs, the 'squashed cube conjecture' solved by Peter Winkler (see Chapter 9 in [84]), is generalised by the following conjecture (where a clause-set $F$ is called **exact**, if its deficiency is maximal amongst all clause-sets with the same conflict matrix (or conflict multigraph)):*
>
> ***Conjecture 2.7.3 [Rev. 1: Conjecture 8.3].*** *Consider an exact clause-set $F$, whose conflict matrix is the distance matrix of some connected graph. Then $F$ is matching lean.*
>
> *What Winkler originally proved is equivalent to the statement that $\delta(F) \ge 1$ holds under these assumptions (for non-empty $F$)."*

---

## Main Result

**Theorem (Counterexamples on $K_{2,3}$ and $K_{2,4}$).**
Conjecture 8.3 (`TR07-055` Rev. 1) / Conjecture 2.7.3 (`arXiv:1103.3693v1`) is **false**. Moreover, it fails already for a **Boolean** clause-set on $5$ clauses and $4$ variables whose conflict matrix is the distance matrix $D(K_{2,3})$ of the connected bipartite graph $K_{2,3}$ (and also for a Boolean clause-set on $6$ clauses and $5$ variables for $D(K_{2,4})$).

Both counterexamples are:
- **Boolean** (every variable has domain $\{0, 1\}$, so $wn(F) = n(F)$ and $\delta(F) = c(F) - n(F)$);
- **exact** among **all generalised** clause-sets (not merely Boolean ones!) having the same conflict matrix;
- **hitting** (every pair of distinct clauses conflicts at least once), **clause-distinct** (genuine clause-sets, not merely multi-clause-sets), and **pure-variable-free** (every variable takes both values $0$ and $1$);
- **not matching lean** — witnessed both by a strict nonempty sub-clause-set $S \subsetneq F$ with $\delta(S) = \delta(F)$ (violating Lemma 1.9.4 / Lemma 4.17) and by an explicit nonempty **matching autarky** $\varphi$ (and hence also not ordinary lean).

*(Note: $F$ is satisfiable; Conjecture 8.3 / 2.7.3 imposes no unsatisfiability hypothesis, generalizing Winkler's theorem $\delta(F) \ge 1$ for all exact clause-sets with $CM(F) = D(G)$. Note also that $\delta(F) = 1$, matching Winkler's bound tightly.)*

---

## Definitions (from `arXiv:1103.3693v1` / `TR07-055` Rev. 1)

- A *generalised clause-set* $F$ consists of finite sets (clauses) of *negative monosigned literals* $(v \neq \varepsilon)$ where each variable $v \in \mathrm{var}(F)$ has a finite domain $D_v$ and $\varepsilon \in D_v$. (No clause repeats a variable with the same value; two clauses $C, C' \in F$ *conflict* on variable $v$ if there exist distinct $\varepsilon, \varepsilon' \in D_v$ with $(v \neq \varepsilon) \in C$ and $(v \neq \varepsilon') \in C'$.)
- The *weighted number of variables* is $wn(F) := \sum_{v \in \mathrm{var}(F)} (|D_v| - 1)$ (equal to $n(F) = |\mathrm{var}(F)|$ when all variables are Boolean, $|D_v| = 2$), and the *deficiency* is $\delta(F) := c(F) - wn(F)$, where $c(F) = |F|$.
- The *conflict matrix* $CM(F)$ is the $c(F) \times c(F)$ symmetric matrix with $0$ on the diagonal and off-diagonal entry $(i, j)$ equal to the number of clashes (conflicts summed over all variables) between clauses $C_i$ and $C_j$ (for a Boolean clause-set, the number of variables occurring with opposite values in $C_i$ and $C_j$).
- $F$ is *exact* if $\delta(F)$ is maximal among all generalised clause-sets $F'$ with $CM(F') = CM(F)$ (equivalently, $wn(F)$ is minimal). Note that each variable $v$ occurring with $k_v \ge 2$ distinct values in $F'$ contributes a complete $k_v$-partite subgraph (a *multiclique*) on the clauses of $F'$, of *cost* $k_v - 1 \le |D_v| - 1$, and these edge-disjoint multicliques partition the conflict multigraph $\mathrm{cmg}(F')$. Thus $wn(F')$ is at least the minimum multiclique partition cost $\sum_i (k_i - 1)$ of $\mathrm{cmg}(F')$ (and equals it when each $D_v$ is shrunk to the values actually occurring in $F'$, or by Lemma 2.6.2 equals $\mathrm{bcp}(\mathrm{cmg}(F'))$ over Boolean clause-sets!).
- A partial assignment $\varphi$ is a *matching autarky* for $F$ if for every clause $C \in F$ touched by $\varphi$ (i.e. $\mathrm{var}(C) \cap \mathrm{var}(\varphi) \neq \emptyset$) one can choose a literal $(v \neq \varepsilon) \in C$ satisfied by $\varphi$ (i.e. $\varphi(v) \neq \varepsilon$) such that each variable $v \in \mathrm{var}(\varphi)$ is chosen at most $|D_v| - 1$ times (at most once for Boolean $v$). By Lemma 1.9.4 (`1103.3693v1`; Lemma 4.17 in `TR07-055` Rev. 1), $F$ is *matching lean* (has no nonempty matching autarky) iff every strict sub-clause-set $S \subsetneq F$ satisfies $\delta(S) < \delta(F)$.

*(Note on `CM(F)` with non-Boolean variables: in `TR07-055` Rev. 1 §3.1 / `1103.3693v1` §1.2, each clause contains at most one literal per variable, so each variable contributes a complete $k_v$-partite subgraph. Even under the weaker convention permitting multiple excluded values $S_{i,v} \subseteq D_v$ of the same variable $v$ inside one clause $C_i$, two clauses $C_i, C_j$ have $|S_{i,v}| |S_{j,v}| - |S_{i,v} \cap S_{j,v}|$ conflicts on $v$; Lemma 2.6.2 of `1103.3693v1` converts any generalised clause-set into a Boolean clause-set preserving $CM$ and never decreasing $\delta$.)*

---

## Counterexample 1: $G = K_{2,3}$ ($5$ vertices, $4$ Boolean variables)

Label the vertices of $K_{2,3}$ as $\{0, 1\} \sqcup \{2, 3, 4\}$ (edges $\{i, j\}$ for $i \in \{0, 1\}$ and $j \in \{2, 3, 4\}$). It is connected, and its distance matrix is:
$$D(K_{2,3}) \;=\; \begin{pmatrix}
0 & 2 & 1 & 1 & 1 \\
2 & 0 & 1 & 1 & 1 \\
1 & 1 & 0 & 2 & 2 \\
1 & 1 & 2 & 0 & 2 \\
1 & 1 & 2 & 2 & 0
\end{pmatrix}.$$

Define the $5$-clause Boolean clause-set $F = \{C_0, C_1, C_2, C_3, C_4\}$ over $4$ Boolean variables $v_1, v_2, v_3, v_4$ (all domains $\{0, 1\}$):
$$\begin{aligned}
C_0 &= \{v_1 \neq 0,\; v_2 \neq 0\}, \\
C_1 &= \{v_1 \neq 1,\; v_2 \neq 1\}, \\
C_2 &= \{v_1 \neq 0,\; v_2 \neq 1,\; v_3 \neq 0,\; v_4 \neq 0\}, \\
C_3 &= \{v_1 \neq 0,\; v_2 \neq 1,\; v_3 \neq 1,\; v_4 \neq 1\}, \\
C_4 &= \{v_1 \neq 1,\; v_2 \neq 0\}.
\end{aligned}$$

### Step 1. Conflict matrix equals $D(K_{2,3})$.
The four Boolean variables contribute the four bicliques:
- $v_1$: $(\{0, 2, 3\},\, \{1, 4\})$ — edges $\{0,1\}, \{0,4\}, \{1,2\}, \{1,3\}, \{2,4\}, \{3,4\}$;
- $v_2$: $(\{0, 4\},\, \{1, 2, 3\})$ — edges $\{0,1\}, \{0,2\}, \{0,3\}, \{1,4\}, \{2,4\}, \{3,4\}$;
- $v_3$: $(\{2\},\, \{3\})$ — edge $\{2, 3\}$;
- $v_4$: $(\{2\},\, \{3\})$ — edge $\{2, 3\}$.

Summing multiplicities gives:
- $\{0, 1\}$: $1 + 1 = 2$; $\{2, 4\}$: $1 + 1 = 2$; $\{3, 4\}$: $1 + 1 = 2$; $\{2, 3\}$: $1 + 1 = 2$;
- $\{0, 2\}, \{0, 3\}, \{0, 4\}, \{1, 2\}, \{1, 3\}, \{1, 4\}$: each $1$.

Thus $CM(F) = D(K_{2,3})$ exactly. Clearly $c(F) = 5$, $wn(F) = n(F) = 4$, and $\delta(F) = 5 - 4 = 1$. Also every variable takes both values $0$ and $1$ (no pure variables), and the $5$ clauses are pairwise distinct (and satisfiable, e.g. $\langle v_1 \to 0, v_2 \to 1, v_3 \to 1, v_4 \to 0 \rangle$).

### Step 2. $F$ is exact ($\max \delta(F') = 1$ among all generalised clause-sets $F'$ with $CM(F') = D(K_{2,3})$).
Let $F'$ be any generalised clause-set with $CM(F') = D(K_{2,3})$ (so $c(F') = 5$ and $F'$ has no clause repeating a variable, by definition of generalised clause in `TR07-055` Rev. 1 §3.1 / `1103.3693v1` §1.2). Removing any unused variable values can only decrease $wn(F')$ without changing $CM(F')$, and removing variables occurring with at most one value contributes $0$ conflicts and can only decrease $wn(F')$. The remaining variables induce an edge-disjoint partition of the conflict multigraph $\mathcal{D}(K_{2,3})$ into complete $k_r$-partite graphs $H_r$ ($k_r \ge 2$) of total cost $wn(F') \ge \sum_r (k_r - 1)$.

**Claim:** Every multiclique partition of $\mathcal{D}(K_{2,3})$ has total cost $\sum_r (k_r - 1) \ge 4$.

*Self-contained proof (6 lines, zero computer needed).*
The sum of edge multiplicities of $\mathcal{D}(K_{2,3})$ is $6 \cdot 1 + 4 \cdot 2 = 14$. On $5$ vertices, the maximum number of edges in a simple complete $k$-partite graph (Turán's bound) is:
$$e_{\max}(5, 2) = 6\;\;(K_{3,2}), \qquad e_{\max}(5, 3) = 8\;\;(K_{2,2,1}), \qquad e_{\max}(5, 4) = 9\;\;(K_{2,1,1,1}), \qquad e_{\max}(5, 5) = 10\;\;(K_5).$$
Note that $k_r \le 5$ since there are only $5$ vertices. Assume for contradiction that some multiclique partition has total cost $\sum_r (k_r - 1) \le 3$.
- *Total cost $\le 2$:* The possible multisets of $k_r$'s are $\emptyset, \{2\}, \{3\}, \{2, 2\}$, whose maximum edge counts are $0, 6, 8, 12$, all strictly less than $14$.
- *Total cost $= 3$, partition $(4)$:* At most $e_{\max}(5, 4) = 9 < 14$ edges.
- *Total cost $= 3$, partition $(3, 2)$:* Total edges $\le 8 + 6 = 14$, so we must have $H_1 \cong K_{2,2,1}$ and $H_2 \cong K_{3,2}$. Since $H_1$ is a simple graph, it contributes at most $1$ edge to each of the three pairs in the triangle $T = \{2, 3, 4\}$. Because each pair in $T$ has multiplicity $2$ in $\mathcal{D}(K_{2,3})$, the graph $H_2$ must contain all three edges of $T$, impossible since $H_2$ is bipartite!
- *Total cost $= 3$, partition $(2, 2, 2)$:* Let the three bicliques be $H_1, H_2, H_3$. Each $H_r$ is bipartite, so it contains at most $2$ edges of the triangle $T = \{2, 3, 4\}$ (whose total multiplicity is $3 \cdot 2 = 6$). Hence every $H_r$ contains all three vertices of $T$ and splits $T$ into parts of sizes $2$ and $1$. Because each pair inside $T$ has multiplicity $2 = 3 - 1$, each of the three pairs $\{2,3\}, \{2,4\}, \{3,4\}$ is omitted by a distinct $H_r$. Relabeling $H_1, H_2, H_3$, their partitions of $T$ are:
  $$H_1|_T = (\{2,3\}, \{4\}), \qquad H_2|_T = (\{2,4\}, \{3\}), \qquad H_3|_T = (\{3,4\}, \{2\}).$$
  Next, the pair $\{0, 1\}$ has multiplicity $2$, so at least two of $H_1, H_2, H_3$ place $0$ and $1$ in opposite parts. By the $S_3$-symmetry of $T = \{2, 3, 4\}$ (permuting $H_1, H_2, H_3$ correspondingly), assume without loss of generality that both $H_1$ and $H_2$ separate $0$ from $1$. By the symmetry $0 \leftrightarrow 1$, assume $H_1$ places $0$ with $\{2,3\}$ and $1$ with $\{4\}$; then $H_1$ contains the edges $\{0,4\}, \{1,2\}, \{1,3\}$. Now consider $H_2$, which separates $0$ from $1$ across $(\{2,4\}, \{3\})$:
  - if $0$ is placed with $\{2,4\}$ and $1$ with $\{3\}$, then $H_2$ contains $\{1,2\}$, giving multiplicity $\ge 2 > 1 = d_{K_{2,3}}(1,2)$;
  - if $1$ is placed with $\{2,4\}$ and $0$ with $\{3\}$, then $H_2$ contains $\{1,3\}$, giving multiplicity $\ge 2 > 1 = d_{K_{2,3}}(1,3)$.
  Both cases contradict $CM(F') = D(K_{2,3})$. $\square$

*(Remark: Even if we double-check the alternative via Lemma 2.6.2 of `1103.3693v1`, $\Theta_n(F')$ is a Boolean clause-set with $CM(\Theta_n(F')) = D(K_{2,3})$ and $\delta(\Theta_n(F')) \ge \delta(F')$; the above proof directly establishes $\mathrm{bcp}(\mathcal{D}(K_{2,3})) = 4$ and multiclique cost $= 4$ simultaneously!)*

Therefore every generalised clause-set $F'$ with $CM(F') = D(K_{2,3})$ satisfies $wn(F') \ge 4$, hence $\delta(F') \le 5 - 4 = 1 = \delta(F)$. So $F$ is **exact**.

### Step 3. $F$ is NOT matching lean (and not even ordinary lean).
1. *Via Lemma 1.9.4 (`1103.3693v1`) / Lemma 4.17 (`TR07-055` Rev. 1):* Consider the nonempty strict sub-clause-set $S := \{C_0, C_1, C_4\} \subsetneq F$. We have $c(S) = 3$ and $\mathrm{var}(S) = \{v_1, v_2\}$, so $wn(S) = 2$ and
   $$\delta(S) \;=\; 3 - 2 \;=\; 1 \;=\; \delta(F).$$
   Thus $F$ has a strict tight sub-clause-set, so $F$ is **not matching lean**.
2. *Directly via the definition of matching autarky:* Consider the nonempty partial assignment $\varphi := \langle v_3 \to 1, v_4 \to 0 \rangle$ ($\mathrm{var}(\varphi) = \{v_3, v_4\}$). The clauses of $F$ touched by $\varphi$ are exactly $C_2$ and $C_3$ (none of $C_0, C_1, C_4$ mention $v_3$ or $v_4$). Selecting literal $(v_3 \neq 0) \in C_2$ (satisfied since $\varphi(v_3) = 1 \neq 0$) and literal $(v_4 \neq 1) \in C_3$ (satisfied since $\varphi(v_4) = 0 \neq 1$) uses each variable $v_3, v_4$ exactly $1 = |D_v| - 1$ time. Hence $\varphi$ is a nonempty matching autarky (and in particular a nonempty ordinary autarky!) of $F$, with $\varphi * F = \{C_0, C_1, C_4\} \neq \emptyset$. Therefore $F$ is **not matching lean** (in fact, $\mathrm{mlean}(F) = \{C_0, C_1, C_4\} \subsetneq F$). $\square$

---

## Second Counterexample: $G = K_{2,4}$ ($6$ vertices, $5$ Boolean variables)

With bipartition $\{0, 1\} \sqcup \{2, 3, 4, 5\}$, the $5$ bicliques
$$(\{1,2,3,4\}, \{0,5\}),\quad (\{1,5\}, \{0,2,3,4\}),\quad (\{2\}, \{3,4\}),\quad (\{2,4\}, \{3\}),\quad (\{4\}, \{2,3\})$$
define a $6$-clause, $5$-variable Boolean clause-set $F_{2,4}$ with $CM(F_{2,4}) = D(K_{2,4})$, $\delta(F_{2,4}) = 6 - 5 = 1$, no pure variables, and strict tight sub-clause-set $S = \{C_0, C_1, C_5\}$ ($\mathrm{var}(S) = \{v_1, v_2\}$, $\delta(S) = 3 - 2 = 1 = \delta(F_{2,4})$), with matching autarky $\varphi = \langle v_3 \to 1, v_4 \to 1, v_5 \to 0 \rangle$ satisfying $C_2$ (via $v_3$), $C_3$ (via $v_5$), and $C_4$ (via $v_4$). Exhaustive exact search in [`verify.py`](verify.py) confirms no multiclique partition of $\mathcal{D}(K_{2,4})$ has cost $\le 4$ (all partitions $(5), (4,2), (3,3), (3,2,2), (2,2,2,2)$ return `NONE`), so $F_{2,4}$ is also **exact** and **not matching lean**.

---

## Verification

[`verify.py`](verify.py) (100% pure integer arithmetic, zero floats) checks:
1. $K_{2,3}$ is connected; $F$ is a clause-distinct Boolean clause-set with no pure variables; exact $CM(F) = D(K_{2,3})$ on all $25$ entries; $\delta(F) = 1$; satisfiability witness; exact matching autarky $\varphi = \langle v_3 \to 1, v_4 \to 0 \rangle$; $\delta(F[S]) = 1$ for $S = \{0, 1, 4\}$ (plus complete table of $\max_{|S|=s} \delta(F[S])$ for $s = 1..5$).
2. Exhaustive proof over **all** valid multicliques of $\mathcal{D}(K_{2,3})$ that NO multiclique partition of cost $\le 3$ exists (checking $(2), (3), (2,2), (4), (3,2), (2,2,2)$; total edge count $14$ rules out cost $\le 1$ and $(5)$ doesn't fit in cost $\le 3$).
3. Second counterexample $K_{2,4}$: exact $CM(F_{2,4}) = D(K_{2,4})$, no pure variables, matching autarky $\langle v_3 \to 1, v_4 \to 1, v_5 \to 0 \rangle$, strict tight subset $\{0, 1, 5\}$, and exhaustive verification that NO multiclique partition of $\mathcal{D}(K_{2,4})$ has cost $\le 4$ (partitions $(4,2), (3,3), (3,2,2), (2,2,2,2)$ via exact lookup/backtracking).

Command: `.venv/bin/python -B -W error -u targets/kullmann-tr07-055-conj83-matching-lean/verify.py` → `PASS` (zero floats).
