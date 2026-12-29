# `TEST-(i)` of Hangos–Tuza–Yeo (BRICS RS-01-18, Proposition 2(i)) is `coNP`-Complete

## 1. Source Problem Statement

From K. M. Hangos, Zs. Tuza, and A. Yeo, *"Some Complexity Problems on Single Input Double Output Controllers"*, BRICS Report Series RS-01-18 (Version of 2001-05-18; journal version *Discrete Applied Mathematics* 157(5):1146–1158, 2009, `doi:10.1016/j.dam.2008.03.028`), Section 3 (printed pp. 4–5, PDF pp. 6–7) and Section 3.2 (printed pp. 8–9, PDF pp. 10–11):

A graph or digraph $G = (V, E)$ satisfies the structural assumptions of Section 3 if:
1. $V = X \cup Y$ with $X \cap Y = \emptyset$,
2. $X$ is an independent set in $G$,
3. $|Y| = 2|X|$,
4. in the directed case, all $X$–$Y$ arcs are oriented from $X$ to $Y$ (while pairs inside $Y$ may be connected in either or both directions),
5. every vertex of $G$ lies in at least one *feasible $P_3$*, defined as a path of length $2$ containing precisely one vertex of $X$ (in the directed case, either an alternating path $y_1 \leftarrow x \to y_2$ with $x \in X$, $y_1, y_2 \in Y$ distinct, or a directed path $x \to y_1 \to y_2$ with $x \in X$, $y_1, y_2 \in Y$ distinct; in the undirected case, either $y_1 - x - y_2$ or $x - y_1 - y_2$ with $x \in X$, $y_1, y_2 \in Y$ distinct).

For $A \subset V$:
- $A$ is *strongly $P_3$-independent* if no two distinct vertices of $A$ are contained in the same feasible $P_3$ of $G$.
- $\mathcal{P}(A)$ is the set of vertices $v \in V$ for which there exist $w \in A$ and a feasible $P_3$ in $G$ containing both $v$ and $w$. (By assumption (5), taking $w = v$ gives $A \subseteq \mathcal{P}(A)$.)

Condition (i) of Proposition 2 requires:
$$|\mathcal{P}(A)| \ge 3|A| \qquad \text{for all strongly } P_3\text{-independent sets } A \subset V.$$
(Note that $A = \emptyset$ holds trivially, and $A = V$ is never strongly $P_3$-independent since every vertex lies in a feasible $P_3$ of size $3$.)

**Decision problem `TEST-(i)`:** Given $G = (V, E)$ satisfying assumptions (1)–(5) (either in the directed setting or in the undirected setting), does condition (i) hold for all strongly $P_3$-independent sets $A \subset V$?

Hangos–Tuza–Yeo (BRICS RS-01-18, printed p. 9 / PDF p. 11) write: *"Though we do not know the time complexity of testing (i) in general, we can prove the following related assertion. Proposition 3: It can be tested in polynomial time whether the condition (i) of Proposition 2 holds for all subsets $A \subseteq X$."*

---

## 2. Main Theorem

**Theorem.** *`TEST-(i)` is `coNP`-complete in both the directed and the undirected versions. Equivalently, its complement `¬TEST-(i)` (deciding whether there exists a strongly $P_3$-independent set $A \subset V$ with $|\mathcal{P}(A)| < 3|A|$) is `NP`-complete. Hardness holds already on simple 3-layered instances $V = X \sqcup L_2 \sqcup L_3$ (with $Y = L_2 \sqcup L_3$, $L_2$ and $L_3$ independent, and all edges/arcs strictly from $X$ to $L_2$ or from $L_2$ to $L_3$, forming a DAG in the directed case) that additionally pass the polynomial-time test of Proposition 3 ($|\mathcal{P}(A)| \ge 3|A|$ for all $A \subseteq X$).*

*(Remark: As a side observation, the Neighborhood-Matching Condition `(*)` of Proposition 1 is not assumed by Proposition 2(i) or by the open question in Section 3.2; our reduced instances do not satisfy `(*)` on $X^* \cup X^+$, so the complexity of `TEST-(i)` restricted to graphs already satisfying `(*)` remains a natural narrower variant.)*

---

## 3. Membership in `coNP`

Given $G = (V, E)$ satisfying (1)–(5), define the undirected *conflict graph* $H = (V, E_H)$ where distinct $u, v \in V$ are adjacent in $H$ if and only if some feasible $P_3$ of $G$ contains both $u$ and $v$. Since every feasible $P_3$ has the form $(x, y_1, y_2)$ with $x \in X$ and distinct $y_1, y_2 \in Y$, $H$ is constructed in polynomial time $O(|X| \cdot |Y|^2) \le O(|V|^3)$ by enumerating all pairs $(y_1, y_2)$ of distinct neighbors (out-neighbors) of each $x \in X$ and all pairs $(y_1, y_2)$ where $y_1$ is a neighbor (out-neighbor) of $x$ and $y_2 \in Y \setminus \{y_1\}$ is a neighbor (out-neighbor) of $y_1$.

In terms of $H$:
- $A \subset V$ is strongly $P_3$-independent iff $A$ is an independent set in $H$.
- $\mathcal{P}(A) = N_H[A] = A \cup \bigcup_{w \in A} N_H(w)$ is the closed neighborhood of $A$ in $H$.

Therefore, a certificate for `¬TEST-(i)` is simply a subset $A \subset V$, which can be verified in polynomial time by constructing $H$, checking that no edge of $H$ has both endpoints in $A$, and checking $|N_H[A]| < 3|A|$. Hence `¬TEST-(i)` $\in \mathrm{NP}$, so `TEST-(i)` $\in \mathrm{coNP}$.

---

## 4. `NP`-Hardness of `¬TEST-(i)`

We give a polynomial-time many-one reduction from `MAX-CUT` (Karp 1972): given a simple undirected graph $F = (U, W)$ with $n_0 = |U| \ge 2$, $m_0 = |W| \ge 1$, and an integer $q$ with $1 \le q \le m_0$, decide whether there exists a partition $(S, U \setminus S)$ with at least $q$ edges crossing between $S$ and $U \setminus S$. (Cases with $n_0 < 2$, $m_0 = 0$, $q \le 0$, or $q > m_0$ are trivially decidable in polynomial time.)

### 4.1 Step 1: Padded `MAX-2-CONJ` instance

Set $p = 2m_0 + 3$, $n = n_0 + 2p$, $M = 2m_0 + p = 4m_0 + 3$, and $k = q + p$.
Introduce $n$ Boolean variables: $v_u$ for each $u \in U$, and fresh pairs $w_r, w_r'$ for $r = 1, \dots, p$.
Form $M$ ordered 2-conjunctions $C_1, \dots, C_M$, each over two **distinct** variables:
- For each edge $e = \{u, u'\} \in W$, include the two conjunctions $(v_u \wedge \neg v_{u'})$ and $(\neg v_u \wedge v_{u'})$.
- For each $r \in \{1, \dots, p\}$, include the conjunction $(w_r \wedge w_r')$.

**Claim 1.** *$F$ has a cut of size $\ge q$ if and only if there is a truth assignment $\tau$ to the $n$ variables satisfying at least $k$ of $C_1, \dots, C_M$.*

*Proof.* For each edge $e = \{u, u'\} \in W$, the conjunctions $(v_u \wedge \neg v_{u'})$ and $(\neg v_u \wedge v_{u'})$ are mutually exclusive, and one of them is satisfied by $\tau$ iff $\tau(v_u) \neq \tau(v_{u'})$. Hence the number of edge conjunctions satisfied by $\tau$ equals the size of the cut $\{u \in U : \tau(v_u) = \mathrm{true}\}$. Each of the $p$ padding conjunctions $(w_r \wedge w_r')$ contributes at most $1$, and setting $\tau(w_r) = \tau(w_r') = \mathrm{true}$ satisfies all $p$ of them without affecting any edge conjunction. Thus the maximum number of satisfied conjunctions equals $\mathrm{maxcut}(F) + p$, so it is $\ge q + p = k$ iff $\mathrm{maxcut}(F) \ge q$. $\square$

Index the $n$ variables as $1, \dots, n$, and write each conjunction as $C_j = (\ell_{j,1} \wedge \ell_{j,2})$ on two distinct variable indices. Observe the inequalities:
$$n \ge 2, \qquad M \ge 7, \qquad 1 \le k \le M, \qquad 2k - M - 2 = 2q + 1 \ge 3.$$

### 4.2 Step 2: Construction of the 3-layered graph/digraph $G = (V, E)$

Define positive integer parameters:
$$L = 3M + 1, \qquad D = 2nL + M, \qquad a = 2k - M - 2, \qquad b = nL + M - k + 1.$$
Note that $a = 2q + 1 \ge 3$, $b \ge 1$ (since $k \le M$ and $n, L \ge 1$), and all parameters are polynomial in $n_0, m_0$ (specifically $L = O(m_0)$, $D = O(m_0^2)$, $a, b = O(m_0^2)$). Moreover, direct algebra yields the two exact identities:
$$a + 2b = (2k - M - 2) + (2nL + 2M - 2k + 2) = 2nL + M, \tag{1}$$
$$2a + b = (4k - 2M - 4) + (nL + M - k + 1) = nL - M + 3k - 3. \tag{2}$$
In particular, since $n \ge 2$, $L = 3M + 1$, and $k \ge 1$,
$$2a + b = n(3M + 1) - M + 3k - 3 \ge 5M + 2 \ge 37 > 0. \tag{3}$$

Construct three pairwise disjoint vertex layers $X$, $L_2$, and $L_3$, and set $Y = L_2 \cup L_3$, $V = X \cup Y$:

1. **Variable gadgets** (for each $i \in \{1, \dots, n\}$):
   - $X_i = \{x_{i,1}, \dots, x_{i,D}\} \subseteq X$,
   - $T_i = \{t_{i,1}, \dots, t_{i,D}\} \subseteq L_2$ and $F_i = \{f_{i,1}, \dots, f_{i,D}\} \subseteq L_2$,
   - $U_i^+ = \{u_{i,1}^+, \dots, u_{i,L}^+\} \subseteq L_3$ and $U_i^- = \{u_{i,1}^-, \dots, u_{i,L}^-\} \subseteq L_3$.
   Write $V_i = X_i \cup T_i \cup F_i$, $T_{i,d} = \{x_{i,d}, t_{i,d}, f_{i,d}\}$, and $B_i = V_i \cup U_i^+ \cup U_i^-$.
2. **Conjunction vertices** (for each $j \in \{1, \dots, M\}$):
   - $c_j \in L_3$. Write $C = \{c_1, \dots, c_M\}$.
3. **Threshold gadget**:
   - $X^* = \{x_1^*, \dots, x_a^*\} \subseteq X$,
   - $Z^* = \{z_1, \dots, z_a\} \subseteq L_2$,
   - $X^+ = \{x_1^+, \dots, x_b^+\} \subseteq X$.

Add the following directed arcs (for the undirected version of `TEST-(i)`, simply drop all orientations):
- **Inside each variable gadget $i$:**
  - $x_{i,d} \to t_{i,d}$ and $x_{i,d} \to f_{i,d}$ for all $d \in \{1, \dots, D\}$.
  - $f_{i,d} \to u_{i,r}^+$ and $t_{i,d} \to u_{i,r}^-$ for all $d \in \{1, \dots, D\}$ and $r \in \{1, \dots, L\}$.
- **For each conjunction $C_j = (\ell_{j,1} \wedge \ell_{j,2})$:**
  - For each literal $\ell \in \{\ell_{j,1}, \ell_{j,2}\}$ on variable $i$: if $\ell = v_i$ (positive), add $f_{i,d} \to c_j$ for all $d \in \{1, \dots, D\}$; if $\ell = \neg v_i$ (negative), add $t_{i,d} \to c_j$ for all $d \in \{1, \dots, D\}$.
- **Threshold gadget:**
  - $x_s^* \to z_s$ for all $s \in \{1, \dots, a\}$.
  - $x_r^+ \to z_1$ for all $r \in \{1, \dots, b\}$.
  - $z_s \to w$ for all $s \in \{1, \dots, a\}$ and all $w \in L_3$.

*(Notice the exact opposition convention: a positive literal $v_i$ receives arcs from $F_i$, and a negative literal $\neg v_i$ receives arcs from $T_i$. Similarly $U_i^+$ represents the unary positive conjunction $(v_i \wedge v_i)$ and receives arcs from $F_i$, while $U_i^-$ represents $(\neg v_i \wedge \neg v_i)$ and receives arcs from $T_i$.)*

### 4.3 Verification of structural assumptions and polynomial size

- **3-layered simple DAG:** All arcs go strictly from $X$ to $L_2$ or from $L_2$ to $L_3$, with no self-loops, parallel edges, or antiparallel arcs. In particular, $X$, $L_2$, and $L_3$ are all independent sets, and all $X$–$Y$ arcs are oriented from $X$ to $Y$.
- **Size condition $|Y| = 2|X|$:** Using (1), $|L_3| = 2nL + M = a + 2b$, so
  $$|X| = nD + a + b, \qquad |Y| = |L_2| + |L_3| = (2nD + a) + (a + 2b) = 2nD + 2a + 2b = 2|X|.$$
- **Every vertex lies in a feasible $P_3$:**
  - Each $x_{i,d}, t_{i,d}, f_{i,d}$ lies in $t_{i,d} \leftarrow x_{i,d} \to f_{i,d}$.
  - Each $u_{i,r}^+$ lies in $x_{i,1} \to f_{i,1} \to u_{i,r}^+$, and each $u_{i,r}^-$ lies in $x_{i,1} \to t_{i,1} \to u_{i,r}^-$ (since $D \ge 1$).
  - Each $c_j$ lies in $x_1^* \to z_1 \to c_j$ (since $a \ge 1$).
  - Each $x_s^*, z_s$ lies in $x_s^* \to z_s \to u_{1,1}^+$ (since $n, L \ge 1$).
  - Each $x_r^+$ lies in $x_r^+ \to z_1 \to u_{1,1}^+$ (since $a, n, L \ge 1$).
- **Polynomial construction time:** Since $n = n_0 + 4m_0 + 6 = O(n_0 + m_0)$, $L = O(m_0)$, $D = O((n_0 + m_0) m_0)$, and $a, b = O((n_0 + m_0) m_0)$, we have $|X| = O((n_0 + m_0)^2 m_0)$, $|L_2| = O((n_0 + m_0)^2 m_0)$, $|L_3| = D = O((n_0 + m_0) m_0)$, and $|V| = 3|X| = O((n_0 + m_0)^2 m_0)$. Every vertex of $X$ has out-degree at most $2$, so $|E| \le 2|X| + |L_2| \cdot |L_3| = O((n_0 + m_0)^3 m_0^2)$. The entire graph is constructed in time polynomial in $n_0 + m_0$.

### 4.4 Exact characterization of the conflict graph $H$

**Claim 2.** *The directed version $G_{\mathrm{dir}}$ and the undirected version $G_{\mathrm{und}}$ have the exact same set of feasible $P_3$'s, and therefore the exact same conflict graph $H$. Its edge set $E_H$ consists precisely of the following pairs:*
1. *For each $i \in \{1, \dots, n\}$ and $d \in \{1, \dots, D\}$: the triangle $T_{i,d} = \{x_{i,d}, t_{i,d}, f_{i,d}\}$.*
2. *For each $i \in \{1, \dots, n\}$, $d \in \{1, \dots, D\}$, and $r \in \{1, \dots, L\}$: $\{u_{i,r}^+, x_{i,d}\}$, $\{u_{i,r}^+, f_{i,d}\}$, $\{u_{i,r}^-, x_{i,d}\}$, $\{u_{i,r}^-, t_{i,d}\}$.*
3. *For each $j \in \{1, \dots, M\}$, each literal $\ell \in \{\ell_{j,1}, \ell_{j,2}\}$ on variable $i$, and each $d \in \{1, \dots, D\}$: $\{c_j, x_{i,d}\}$ and $\{c_j, f_{i,d}\}$ if $\ell = v_i$; $\{c_j, x_{i,d}\}$ and $\{c_j, t_{i,d}\}$ if $\ell = \neg v_i$.*
4. *Every pair $\{w, v\}$ with $w \in L_3$ and $v \in X^* \cup Z^* \cup X^+$.*
5. *For each $s \in \{1, \dots, a\}$: $\{x_s^*, z_s\}$; and for each $r \in \{1, \dots, b\}$: $\{x_r^+, z_1\}$.*

*Proof.* Every feasible $P_3$ contains exactly one vertex $x \in X$. Since $X$ has edges only to $L_2$, $L_2$ is independent, and $L_3$ is independent, any length-2 path in $G_{\mathrm{und}}$ containing $x \in X$ either has $x$ in the middle with both endpoints in $L_2$ (type A: $y_1 - x - y_2$, same as $y_1 \leftarrow x \to y_2$) or has $x$ at an end, its middle vertex $y_1$ in $L_2$, and its other endpoint $y_2$ in $L_3$ (type B: $x - y_1 - y_2$, same as $x \to y_1 \to y_2$). Hence the feasible $P_3$'s of $G_{\mathrm{dir}}$ and $G_{\mathrm{und}}$ coincide identically.

Now enumerate all vertices of $X$:
- For $x = x_{i,d}$: its only $L_2$-neighbors are $t_{i,d}, f_{i,d}$. Type A gives the unique triple $\{x_{i,d}, t_{i,d}, f_{i,d}\}$ (item 1). Type B from $y_1 = f_{i,d}$ pairs $\{x_{i,d}, f_{i,d}\}$ with every $u_{i,r}^+$ (item 2) and every $c_j$ containing $v_i$ (item 3). Type B from $y_1 = t_{i,d}$ pairs $\{x_{i,d}, t_{i,d}\}$ with every $u_{i,r}^-$ (item 2) and every $c_j$ containing $\neg v_i$ (item 3).
- For $x = x_s^*$: its unique $L_2$-neighbor is $z_s$. There are no type A paths. Type B gives $\{x_s^*, z_s, w\}$ for every $w \in L_3$, yielding $\{x_s^*, z_s\}$ (item 5) and $\{x_s^*, w\}, \{z_s, w\}$ for all $w \in L_3$ (item 4).
- For $x = x_r^+$: its unique $L_2$-neighbor is $z_1$. There are no type A paths. Type B gives $\{x_r^+, z_1, w\}$ for every $w \in L_3$, yielding $\{x_r^+, z_1\}$ (item 5) and $\{x_r^+, w\}, \{z_1, w\}$ for all $w \in L_3$ (item 4).

This exhausts all feasible $P_3$'s and yields precisely items 1–5. (In particular, $L_3$ is an independent set in $H$, and no edge of $H$ connects two distinct $V_i, V_{i'}$ or connects $V_i$ to $X^* \cup Z^* \cup X^+$.) $\square$

### 4.5 Correctness of the reduction

**Claim 3.** *There exists a strongly $P_3$-independent set $A \subset V$ with $|\mathcal{P}(A)| < 3|A|$ if and only if there exists a truth assignment $\tau$ satisfying at least $k$ of $C_1, \dots, C_M$.*

*Proof.* ($\Leftarrow$) Suppose $\tau$ satisfies $t^* \ge k$ of $C_1, \dots, C_M$. Define
$$A = \bigcup_{\tau(v_i)=\mathrm{true}} (T_i \cup U_i^+) \;\cup\; \bigcup_{\tau(v_i)=\mathrm{false}} (F_i \cup U_i^-) \;\cup\; \{c_j \in C : \tau \text{ satisfies } C_j\}.$$
We check that $A$ is independent in $H$ using Claim 2:
- $A \cap (X^* \cup Z^* \cup X^+) = \emptyset$, so items 4 and 5 produce no internal edge.
- $A \cap X_i = \emptyset$, and for each $i$, $A$ meets only one of $T_i, F_i$, so item 1 produces no internal edge.
- For item 2: if $\tau(v_i) = \mathrm{true}$, then $A$ contains neither $F_i$ nor $U_i^-$; if $\tau(v_i) = \mathrm{false}$, then $A$ contains neither $T_i$ nor $U_i^+$.
- For item 3: if $c_j \in A$, then $\tau$ satisfies both literals of $C_j$, so for each literal $\ell$ of $C_j$ on variable $i$, if $\ell = v_i$ then $\tau(v_i) = \mathrm{true}$ (so $F_i \cap A = \emptyset$), and if $\ell = \neg v_i$ then $\tau(v_i) = \mathrm{false}$ (so $T_i \cap A = \emptyset$).

Hence $A$ is strongly $P_3$-independent, and $|A| = nD + nL + t^*$.

Next, compute $\mathcal{P}(A) = N_H[A]$:
- Since $A$ contains $U_1^+$ or $U_1^-$ (as $L \ge 1$), item 4 gives $X^* \cup Z^* \cup X^+ \subseteq \mathcal{P}(A)$.
- For every $i$, $A$ contains $T_i$ or $F_i$, so item 1 gives $V_i \subseteq \mathcal{P}(A)$, and item 2 gives $U_i^- \subseteq \mathcal{P}(A)$ (if $\tau(v_i) = \mathrm{true}$) or $U_i^+ \subseteq \mathcal{P}(A)$ (if $\tau(v_i) = \mathrm{false}$). Together with $A \cap (U_i^+ \cup U_i^-) \subseteq \mathcal{P}(A)$, we get $U_i^+ \cup U_i^- \subseteq \mathcal{P}(A)$ for every $i$.
- Every $c_j$ satisfied by $\tau$ lies in $A \subseteq \mathcal{P}(A)$. Every $c_j$ falsified by $\tau$ has some literal $\ell$ (on some variable $i$) falsified by $\tau$: if $\ell = v_i$ then $\tau(v_i) = \mathrm{false}$, so $f_{i,1} \in A$ and $\{c_j, f_{i,1}\} \in E_H$; if $\ell = \neg v_i$ then $\tau(v_i) = \mathrm{true}$, so $t_{i,1} \in A$ and $\{c_j, t_{i,1}\} \in E_H$. Hence $C \subseteq \mathcal{P}(A)$.

Thus $\mathcal{P}(A) = V$, so by (2),
$$|\mathcal{P}(A)| - 3|A| = |V| - 3|A| = \big((2a + b) + 3nD + 2nL + M\big) - 3(nD + nL + t^*) = (2a + b) - nL + M - 3t^* = 3(k - t^* - 1) \le -3 < 0.$$
(And clearly $A \subsetneq V$ since $X \cap A = \emptyset$.)

($\Rightarrow$) Conversely, let $A \subset V$ be any strongly $P_3$-independent set, and write $\Delta(S) := |\mathcal{P}(A) \cap S| - 3|A \cap S|$ for any subset $S \subseteq V$. Note that $\Delta$ is additive over partitions of $V$, and because $A \subseteq \mathcal{P}(A)$, we always have the trivial lower bound $\Delta(S) \ge -2|A \cap S| \ge -2|S|$. Also, for every triangle $T_{i,d} = \{x_{i,d}, t_{i,d}, f_{i,d}\}$ (item 1 of Claim 2), $|A \cap T_{i,d}| \le 1$; if $|A \cap T_{i,d}| = 0$ then $\Delta(T_{i,d}) \ge 0$, and if $|A \cap T_{i,d}| = 1$ then $T_{i,d} \subseteq \mathcal{P}(A)$, so $\Delta(T_{i,d}) = 3 - 3 = 0$. Therefore, for every $i \in \{1, \dots, n\}$,
$$\Delta(V_i) = \sum_{d=1}^D \Delta(T_{i,d}) \ge 0. \tag{4}$$

Assume for contradiction (or to deduce a satisfying assignment) that $\Delta(V) = |\mathcal{P}(A)| - 3|A| < 0$. In particular $A \neq \emptyset$.

**Case 1: $A \cap L_3 = \emptyset$.**
- *Subcase 1a: $A \cap (X^* \cup Z^* \cup X^+) = \emptyset$.* Then $A \subseteq \bigcup_{i=1}^n V_i$, so by (4), $\Delta(V) \ge \sum_{i=1}^n \Delta(V_i) \ge 0$, contradiction.
- *Subcase 1b: $A \cap (X^* \cup Z^* \cup X^+) \neq \emptyset$.* By item 4, $L_3 \subseteq \mathcal{P}(A)$ while $A \cap L_3 = \emptyset$, so $\Delta(L_3) = |L_3| = 2nL + M = a + 2b$ by (1). Partition $X^* \cup Z^* \cup X^+$ into:
  - the $a - 1$ pairs $P_s = \{x_s^*, z_s\}$ for $s = 2, \dots, a$: each is an edge in $H$ (item 5), so $|A \cap P_s| \le 1$; if $|A \cap P_s| = 0$ then $\Delta(P_s) \ge 0$, and if $|A \cap P_s| = 1$ then $P_s \subseteq \mathcal{P}(A)$ so $\Delta(P_s) = 2 - 3 = -1$. Hence $\sum_{s=2}^a \Delta(P_s) \ge -(a - 1)$.
  - the star $P_1 = \{z_1\} \cup \{x_1^*, x_1^+, \dots, x_b^+\}$ of size $b + 2$ centered at $z_1$ (item 5): if $z_1 \in A$, then $A \cap P_1 = \{z_1\}$ and $P_1 \subseteq \mathcal{P}(A)$, giving $\Delta(P_1) = (b + 2) - 3 = b - 1 \ge 0 > -(2b + 1)$; if $z_1 \notin A$, let $u = |A \cap \{x_1^*, x_1^+, \dots, x_b^+\}| \le b + 1$. If $u = 0$ then $\Delta(P_1) \ge 0 > -(2b + 1)$; if $u \ge 1$ then $z_1 \in \mathcal{P}(A)$ and $A \cap P_1 \subseteq \mathcal{P}(A)$, giving $\Delta(P_1) \ge (u + 1) - 3u = 1 - 2u \ge 1 - 2(b + 1) = -(2b + 1)$.

  Summing over $V = L_3 \sqcup \bigsqcup_{i=1}^n V_i \sqcup \bigsqcup_{s=2}^a P_s \sqcup P_1$ and using (4):
  $$\Delta(V) \ge (a + 2b) + 0 - (a - 1) - (2b + 1) = 0,$$
  contradiction.

*(In particular, every $A \subseteq X$ has $A \cap L_3 = \emptyset$, so Case 1 already proves that $|\mathcal{P}(A)| \ge 3|A|$ for all $A \subseteq X$ — i.e., Proposition 3 holds on every reduced instance!)*

**Case 2: $A \cap L_3 \neq \emptyset$.**
By item 4, $A \cap (X^* \cup Z^* \cup X^+) = \emptyset$ and $X^* \cup Z^* \cup X^+ \subseteq \mathcal{P}(A)$, so by (2),
$$\Delta(X^* \cup Z^* \cup X^+) = 2a + b = nL - M + 3k - 3.$$
For each variable $i \in \{1, \dots, n\}$, define
$$A_i^+ = A \cap \big(U_i^+ \cup \{c_j \in C : v_i \text{ appears positively in } C_j\}\big), \qquad A_i^- = A \cap \big(U_i^- \cup \{c_j \in C : v_i \text{ appears negatively in } C_j\}\big).$$
(Because every conjunction uses two distinct variables, the two sets inside $A_i^+$ and $A_i^-$ are disjoint for each $i$.) By items 2 and 3, every vertex in $A_i^+$ is adjacent in $H$ to all of $X_i \cup F_i$, and every vertex in $A_i^-$ is adjacent in $H$ to all of $X_i \cup T_i$.

- *Subcase 2a: For some $i$, both $A_i^+ \neq \emptyset$ and $A_i^- \neq \emptyset$.* Then $V_i = X_i \cup T_i \cup F_i \subseteq \mathcal{P}(A)$ and $A \cap V_i = \emptyset$, so $\Delta(V_i) = 3D$. By (4) on all $i' \neq i$ and the trivial bound $\Delta(L_3) \ge -2|L_3| = -2D$,
  $$\Delta(V) \ge (2a + b) + 3D - 2D = (2a + b) + D > 0,$$
  contradiction (using (3)).

- *Subcase 2b: For some $i$, either ($A_i^+ \neq \emptyset$, $A_i^- = \emptyset$, and $A \cap T_i = \emptyset$) or ($A_i^- \neq \emptyset$, $A_i^+ = \emptyset$, and $A \cap F_i = \emptyset$).* By symmetry assume the first. Then $X_i \cup F_i \subseteq \mathcal{P}(A)$ and $A \cap (X_i \cup F_i) = \emptyset$; together with $A \cap T_i = \emptyset$, this gives $A \cap V_i = \emptyset$ and $\Delta(V_i) \ge |X_i \cup F_i| = 2D$. Again by (4) on $i' \neq i$ and $\Delta(L_3) \ge -2|L_3| = -2D$,
  $$\Delta(V) \ge (2a + b) + 2D - 2D = 2a + b > 0,$$
  contradiction (using (3)).

- *Subcase 2c: Every $i \in \{1, \dots, n\}$ falls into one of three types:*
  - **Type (A):** $A_i^+ = A_i^- = \emptyset$. Then $A \cap (U_i^+ \cup U_i^-) = \emptyset$, so $\Delta(U_i^+) \ge 0$, $\Delta(U_i^-) \ge 0$, and with (4), $\Delta(B_i) \ge 0$.
  - **Type (C+):** $A_i^+ \neq \emptyset$, $A_i^- = \emptyset$, and $A \cap T_i \neq \emptyset$. By item 2, $U_i^- \subseteq \mathcal{P}(A)$ and $A \cap U_i^- = \emptyset$, so $\Delta(U_i^-) = L$. Trivially $\Delta(U_i^+) \ge -2|U_i^+| = -2L$, and by (4), $\Delta(V_i) \ge 0$. Thus $\Delta(B_i) \ge 0 + L - 2L = -L$.
  - **Type (C-):** $A_i^- \neq \emptyset$, $A_i^+ = \emptyset$, and $A \cap F_i \neq \emptyset$. Symmetrically, $U_i^+ \subseteq \mathcal{P}(A) \setminus A$ gives $\Delta(U_i^+) = L$, $\Delta(U_i^-) \ge -2L$, and $\Delta(V_i) \ge 0$, so $\Delta(B_i) \ge -L$.

  Let $u$ be the number of variables of Type (A).
  - If $u \ge 1$: using $\Delta(C) \ge -2|C| = -2M$, (2), $L = 3M + 1$, and $k \ge 1$,
    $$\Delta(V) \ge (2a + b) - (n - u)L - 2M = (nL - M + 3k - 3) - nL + uL - 2M = 3(k - 1) + uL - 3M \ge 0 + (3M + 1) - 3M = 1 > 0,$$
    contradiction.
  - Therefore $u = 0$: every variable $i \in \{1, \dots, n\}$ is of Type (C+) or Type (C-). Define the truth assignment $\tau$ by $\tau(v_i) = \mathrm{true}$ if $i$ is of Type (C+), and $\tau(v_i) = \mathrm{false}$ if $i$ is of Type (C-).
    - Every $c_j \in A \cap C$ is satisfied by $\tau$: if $C_j$ contained a positive literal $v_i$ with $\tau(v_i) = \mathrm{false}$ (Type (C-)), then $c_j \in A_i^+ = \emptyset$, impossible; if $C_j$ contained a negative literal $\neg v_i$ with $\tau(v_i) = \mathrm{true}$ (Type (C+)), then $c_j \in A_i^- = \emptyset$, impossible.
    - Every $c_j \in C$ falsified by $\tau$ lies in $\mathcal{P}(A) \setminus A$: some literal $\ell$ of $C_j$ (on variable $i$) is falsified by $\tau$. If $\ell = v_i$, then $i$ is of Type (C-), so $A \cap F_i \neq \emptyset$, and item 3 puts $c_j \in \mathcal{P}(A) \setminus A$. If $\ell = \neg v_i$, then $i$ is of Type (C+), so $A \cap T_i \neq \emptyset$, and item 3 puts $c_j \in \mathcal{P}(A) \setminus A$.

    Let $t^*$ be the number of conjunctions among $C_1, \dots, C_M$ satisfied by $\tau$, and let $t = |A \cap C| \le t^*$. Then
    $$\Delta(C) = |\mathcal{P}(A) \cap C| - 3|A \cap C| \ge \big((M - t^*) + t\big) - 3t = M - t^* - 2t \ge M - 3t^*.$$
    Summing over $V = (X^* \cup Z^* \cup X^+) \sqcup \bigsqcup_{i=1}^n B_i \sqcup C$ and applying (2):
    $$0 > \Delta(V) \ge (nL - M + 3k - 3) - nL + (M - 3t^*) = 3(k - t^* - 1).$$
    Hence $k - t^* - 1 < 0$, so $t^* \ge k$. $\square$

### 4.6 Conclusion

Combining Claims 1–3 with Section 3: `MAX-CUT` reduces in polynomial time to `¬TEST-(i)` (in both the directed and undirected versions, even on simple 3-layered graphs/DAGs satisfying Proposition 3), and `TEST-(i)` $\in \mathrm{coNP}$. Therefore `TEST-(i)` is **`coNP`-complete**. $\blacksquare$

---

## 5. References

- K. M. Hangos, Zs. Tuza, and A. Yeo, *"Some Complexity Problems on Single Input Double Output Controllers"*, BRICS Report Series RS-01-18, University of Aarhus, May 2001 (Version of 2001-05-18; ISSN 0909-0878, `doi:10.7146/brics.v8i18.20475`); journal version *Discrete Applied Mathematics* 157(5):1146–1158, 2009 (`doi:10.1016/j.dam.2008.03.028`).
- R. M. Karp, *"Reducibility among combinatorial problems"*, in R. E. Miller and J. W. Thatcher (eds.), *Complexity of Computer Computations*, Plenum Press, 1972, pp. 85–103. (`MAX-CUT` `NP`-completeness.)
