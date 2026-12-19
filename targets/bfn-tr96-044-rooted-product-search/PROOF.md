# Disproof of Ben-Asher–Farchi–Newman (1996) Open Problem 3 on Rooted Poset Product Search

## 1. Problem Statement and Result

In Yosi Ben-Asher, Eitan Farchi, and Ilan Newman, *"Optimal Search in Trees"*, `ECCC TR96-044` (1996, §5 Claim 5.1 & §6 Open Problem 3, p. 10; Revision 1, March 1997, §5 Claim 5.1 & §6 Open Problem 4, pp. 11–13; journal version *SIAM J. Comput.* **28**(6):2090–2102, 1999, `DOI:10.1137/S009753979731858X`), the authors prove:

> **Claim 5.1 (`TR96-044`, p. 10).** *Let $P_1, P_2$ be two rooted Posets and let $P = P_1 \times P_2$ be the (rooted) product Poset of $P_1$ and $P_2$, then $w(P) \le w(P_1) + w(P_2)$.*

and pose the following open question verbatim:

> **Open Problem 3 (`TR96-044`, p. 10; Rev. 1, Open Problem 4, p. 13).** *"For product of rooted Posets we have seen that the cost is at most the sum of the costs. Is this tight (up to an additive $O(1)$ term) for every rooted product?"*

We answer this question in the **negative**, already for Cartesian products of **rooted trees**:

> **Main Theorem.** For every integer $k \ge 1$, there exists an explicit finite rooted tree $T_k = P_k(k + 2)$ (hence a finite rooted poset and meet-semilattice) satisfying
> $$w(T_k) \;=\; (k + 1)(k + 2) + 1 \;=\; k^2 + 3k + 3$$
> and
> $$w(T_k \times T_k) \;\le\; 2\,w(T_k) - (k + 1).$$
> Consequently, the additive gap
> $$w(T_k) + w(T_k) - w(T_k \times T_k) \;\ge\; k + 1 \;=\; \Omega\!\left(\sqrt{w(T_k)}\right)$$
> is unbounded as $k \to \infty$, refuting any $O(1)$ additive lower bound $w(P_1 \times P_2) \ge w(P_1) + w(P_2) - O(1)$.

In particular:
- For $k = 1$, the 21-node rooted tree $T_1 = P_1(3)$ has $w(T_1) = 7$ and $w(T_1 \times T_1) \le 12 = 7 + 7 - 2$ (gap $\ge 2$).
- For $k = 2$, the 404-node rooted tree $T_2 = P_2(4)$ has $w(T_2) = 13$ and $w(T_2 \times T_2) \le 23 = 13 + 13 - 3$ (gap $\ge 3$).

---

## 2. Exact Definitions and Conventions

- A finite **rooted poset** $(P, \le)$ is a finite partially ordered set with a unique greatest element $\top_P$. For $x \in P$, its principal downset is $P(x) := \{u \in P : u \le x\}$.
- A finite **rooted tree** $T$ is a rooted poset whose Hasse diagram is a tree with root $\top_T$ (every $v \in T \setminus \{\top_T\}$ has a unique parent $p(v)$ covering $v$, and $u \le v$ iff $u$ lies in the subtree $T(v)$ rooted at $v$). We write $E(T) := \{\{p(v), v\} : v \in T \setminus \{\top_T\}\}$ for its edge set.
- The **Cartesian product** $P_1 \times P_2$ carries the coordinatewise order $(a_1, a_2) \le (b_1, b_2) \iff a_1 \le b_1 \land a_2 \le b_2$, with unique greatest element $(\top_{P_1}, \top_{P_2})$.
- For disjoint posets $A, B$, their **ordinal sum** $A \oplus B$ places every element of $A$ strictly below every element of $B$ while preserving the internal orders of $A$ and $B$. We write $L_m$ for the $m$-element chain ($m \ge 1$), $\mathbf{1} = L_1$ for the 1-element poset, and $S_d$ for the rooted star with root $\top_{S_d}$ and $d$ incomparable leaf children ($|S_d| = d + 1$). Note that if $T$ is a rooted tree, then $T \oplus L_m$ is a rooted tree obtained by attaching a chain of $m$ vertices directly above $\top_T$.
- **Search model (`TR96-044`, Def. 2.1 p. 3 & §5 p. 10):** An unknown target $t \in P$ is fixed. A deterministic adaptive search strategy is a rooted binary decision tree $\mathcal{A}$ in which each internal node is labeled by a query $q \in P$ (branching to its `YES` child if $t \le q$ and its `NO` child if $t \not\le q$), and each leaf is labeled by a single element of $P$ such that every $t \in P$ reaches the leaf labeled $t$. The cost $w(\mathcal{A})$ is the height of $\mathcal{A}$ (maximum number of queries over all $t \in P$), and $w(P) := \min_{\mathcal{A}} w(\mathcal{A})$.
  - **Scope of query set ($q \in P$ vs. $q \in S$):** At any internal node of $\mathcal{A}$, let $S \subseteq P$ be the set of candidate targets consistent with all answers on the path from the root to that node. Our upper-bound strategies for $T_k \times T_k$ query **only elements $q \in S$**, while Lemma 0 below shows that on any rooted tree $T$, allowing queries $q \in T \setminus S$ never decreases $w(T)$. Hence the Main Theorem holds identically under both query conventions (whether queries are restricted to the current candidate set $S$ or allowed anywhere in the ambient poset).

---

## 3. Exact Lower-Bound Machinery for Rooted Trees

### Lemma 0 (No outside-query advantage on rooted trees)
*Let $T$ be a finite rooted tree and let $S \subseteq T$ be any nonempty connected induced subtree of $T$ (with root $r_S = \max S$). For every $x \in T$, either $S \cap T(x) = \emptyset$, $S \cap T(x) = S$, or $x \in S$. Consequently, restricting queries to $q \in S$ does not change $w(T)$.*

**Proof.** Suppose $S \cap T(x) \neq \emptyset$ and pick $u \in S \cap T(x)$. If $r_S \le x$, then every $v \in S$ satisfies $v \le r_S \le x$, so $S \cap T(x) = S$. Otherwise $r_S \not\le x$. Since the ancestors of $u$ in the tree $T$ form a chain containing both $x$ and $r_S$, we must have $u \le x < r_S$. Because $S$ is a connected subtree of $T$ containing both $u$ and $r_S$, the unique path in $T$ from $u$ to $r_S$ lies in $S$, whence $x \in S$. Any query $x \in T \setminus S$ therefore leaves $S$ unchanged on one branch and yields $\emptyset$ on the other, so omitting it never increases height. $\square$

### Lemma 1 (Exact equivalence between tree search and edge ranking)
*Let $T$ be a finite rooted tree. A **valid $r$-ranking** of $T$ is a map $\rho : E(T) \to \{1, 2, \dots, r\}$ such that for every two distinct edges $e \neq e'$ with $\rho(e) = \rho(e')$, the unique simple path in $T$ between $e$ and $e'$ contains an edge $e''$ with $\rho(e'') > \rho(e)$. For every integer $r \ge 0$,*
$$w(T) \le r \quad \Longleftrightarrow \quad T \text{ admits a valid } r\text{-ranking.}$$

**Proof.**
- *($\Rightarrow$, induction on $|T|$):* If $|T| = 1$, $E(T) = \emptyset$ and the empty map is a valid $0$-ranking. If $|T| \ge 2$ and $w(T) \le r$, by Lemma 0 an optimal decision tree begins with a nontrivial query $v \in T \setminus \{\top_T\}$. Removing the parent edge $e_v = \{p(v), v\}$ splits $T$ into the two vertex-disjoint rooted subtrees $T_1 = T(v)$ (rooted at $v$) and $T_2 = T \setminus T(v)$ (rooted at $\top_T$), with $w(T_1) \le r - 1$ and $w(T_2) \le r - 1$. By induction, $T_1$ and $T_2$ admit valid $(r - 1)$-rankings $\rho_1, \rho_2$. Setting $\rho(e_v) := r$ and $\rho|_{E(T_i)} := \rho_i$ defines a valid $r$-ranking of $T$: any two distinct edges of equal label either lie in the same $T_i$ (separated by a larger label by validity of $\rho_i$) or in opposite subtrees $T_1, T_2$, in which case the unique path between them passes through $e_v$ of strictly larger label $r$.
- *($\Leftarrow$, induction on $r$):* If $E(T) = \emptyset$, then $|T| = 1$ and $w(T) = 0$. Otherwise let $m := \max_{e \in E(T)} \rho(e) \le r$. By validity of $\rho$, the maximum label $m$ is achieved by a unique edge $e_v = \{p(v), v\}$ (two edges of label $m$ could have no strictly larger edge between them). Querying $v$ splits $T$ into $T(v)$ and $T \setminus T(v)$, on both of which $\rho$ restricts to a valid $(m - 1)$-ranking; by induction $w(T) \le 1 + (m - 1) = m \le r$. $\square$

### Lemma 2 (Visible-label integer invariant)
*Let $\rho : E(T) \to \mathbb{Z}_{\ge 1}$ be any valid ranking of a finite rooted tree $T$. For each $u \in T$, define the **visible label set** $V_\rho(u) \subseteq \mathbb{Z}_{\ge 1}$ to be the set of labels $\rho(e)$ of edges $e \in E(T(u))$ such that no edge strictly between $e$ and $u$ on the path from $e$ to $u$ has label $> \rho(e)$, and define the **visible integer***
$$N_\rho(u) \;:=\; \sum_{c \in V_\rho(u)} 2^{c - 1} \;\in\; \mathbb{Z}_{\ge 0}.$$
*Then:*
1. *(Bit-length lower bound)* If $N_\rho(\top_T) \ge 2^m$ for some integer $m \ge 0$, then $\max_{e \in E(T)} \rho(e) \ge m + 1$.
2. *(Chain extension)* For $T' = T \oplus L_m$ ($m \ge 0$) and any valid ranking $\rho$ of $T'$,
   $$N_\rho(\top_{T'}) \;\ge\; N_\rho(\top_T) + m.$$
3. *(Star branching)* Let $Q$ be formed by attaching $d \ge 2$ disjoint copies $T_1, \dots, T_d$ of a rooted tree $T$ as the children of a new root $r$. Let $s \ge 1$ be an integer, and let $\rho$ be any valid ranking of $Q$.
   - If $N_\rho(\top_{T_i}) \ge 2^s - 1$ for all $i \in \{1, \dots, d\}$, then $N_\rho(r) \ge (2^d - 1) 2^s$.
   - If $N_\rho(\top_{T_i}) \ge 2^s$ for all $i \in \{1, \dots, d\}$, then $N_\rho(r) \ge (2^d - 1) 2^s + 1$.

**Proof.**
1. If $\max_{e \in E(T)} \rho(e) \le m$, then $V_\rho(\top_T) \subseteq \{1, \dots, m\}$, so $N_\rho(\top_T) \le \sum_{c = 1}^m 2^{c - 1} = 2^m - 1 < 2^m$.
2. By induction on $m$, it suffices to prove the case $m = 1$, where $T' = T \oplus \{r'\}$ adds a single edge $e = \{r', \top_T\}$ of label $c := \rho(e) \ge 1$. First, $c \notin V_\rho(\top_T)$: if some edge $f \in E(T)$ had $\rho(f) = c$ with no edge strictly between $f$ and $\top_T$ exceeding $c$, then the path in $T'$ between $f$ and $e$ would contain no edge exceeding $c$, contradicting validity of $\rho$. Second, an edge $f \in E(T)$ is visible at $r'$ iff it is visible at $\top_T$ and $\rho(f) > c$, while $e$ itself is visible at $r'$. Thus $V_\rho(r') = \{c\} \sqcup \{x \in V_\rho(\top_T) : x > c\}$, so
   $$N_\rho(r') - N_\rho(\top_T) \;=\; 2^{c - 1} - \sum_{\substack{x \in V_\rho(\top_T) \\ x < c}} 2^{x - 1} \;\ge\; 2^{c - 1} - \sum_{x = 1}^{c - 1} 2^{x - 1} \;=\; 2^{c - 1} - (2^{c - 1} - 1) \;=\; 1.$$
3. For each $i \in \{1, \dots, d\}$, let $T_i^+ := T_i \oplus \{r\}$ be the $i$-th branch (with root edge $e_i = \{r, \top_{T_i}\}$) and let $A_i := V_{\rho|_{T_i^+}}(r) \subseteq \mathbb{Z}_{\ge 1}$. Clearly $V_\rho(r) = \bigcup_{i = 1}^d A_i$. We claim that $A_1, \dots, A_d$ are pairwise disjoint. Indeed, suppose $x \in A_i \cap A_{i'}$ with $i \neq i'$. Witness edges $f_i \in E(T_i^+)$ and $f_{i'} \in E(T_{i'}^+)$ satisfy $\rho(f_i) = \rho(f_{i'}) = x$ with no edge strictly between $f_i$ and $r$ (or between $f_{i'}$ and $r$) having label $> x$; hence no edge on the unique simple path in $Q$ between $f_i$ and $f_{i'}$ (which passes through $r$) has label $> x$, contradicting validity of $\rho$.

   Write $N(A_i) := \sum_{x \in A_i} 2^{x - 1}$. By pairwise disjointness, $N_\rho(r) = \sum_{i = 1}^d N(A_i)$. By Part (2) applied to $T_i^+ = T_i \oplus \{r\}$, we have $N(A_i) \ge N_\rho(\top_{T_i}) + 1$ for every $i$.
   - *First subcase ($N_\rho(\top_{T_i}) \ge 2^s - 1$):* Then $N(A_i) \ge 2^s$ for every $i$, so $m_i := \max(A_i) \ge s + 1$ (since $\sum_{x = 1}^s 2^{x - 1} = 2^s - 1 < 2^s$). Because $A_1, \dots, A_d$ are pairwise disjoint, $m_1, \dots, m_d$ are $d$ distinct integers $\ge s + 1$, giving
     $$N_\rho(r) \;\ge\; \sum_{i = 1}^d 2^{m_i - 1} \;\ge\; \sum_{t = s}^{s + d - 1} 2^t \;=\; (2^d - 1) 2^s.$$
   - *Second subcase ($N_\rho(\top_{T_i}) \ge 2^s$):* Then $N(A_i) \ge 2^s + 1$ for every $i$, so again $m_1, \dots, m_d$ are $d$ distinct integers $\ge s + 1$.
     - If $\max_i m_i \ge s + d + 1$, then $N_\rho(r) \ge 2^{s + d} = (2^d - 1) 2^s + 2^s > (2^d - 1) 2^s + 1$ (since $s \ge 1$).
     - Otherwise $\{m_1, \dots, m_d\} = \{s + 1, \dots, s + d\}$. Let $i^*$ be the unique index with $m_{i^*} = s + 1$. Since $N(A_{i^*}) \ge 2^s + 1 > 2^s = 2^{m_{i^*} - 1}$, the set $A_{i^*}$ must contain an element $y < s + 1$, so $y \notin \{m_1, \dots, m_d\}$. Because $\{m_1, \dots, m_d\} \cup \{y\} \subseteq V_\rho(r)$, we obtain
       $$N_\rho(r) \;\ge\; \sum_{i = 1}^d 2^{m_i - 1} + 2^{y - 1} \;\ge\; (2^d - 1) 2^s + 1. \qquad \square$$

---

## 4. Construction of the Counterexample Family $P_k(d)$ and Exact Single-Tree Costs

Fix an integer $d \ge 3$, and define finite rooted trees $P_j = P_j(d)$ and $Q_j = Q_j(d)$ recursively for $j \ge 0$:
- **Base ($j = 0$):** $P_0 := S_d$ (the rooted star with $d$ leaves, $|P_0| = d + 1$).
- **Step ($j \ge 0$):**
  1. Let $Q_j$ be the rooted tree formed by attaching $d$ disjoint copies of $P_j$ as the $d$ children of a new root $\top_{Q_j}$.
  2. Set
     $$M_0 := 2^d, \qquad M_j := 2^{(j + 1) d} - 1 \quad (j \ge 1),$$
     and define $P_{j + 1} := Q_j \oplus L_{M_j}$.

Recall that for the $m$-element chain $L_m$ ($m \ge 1$), binary search gives $w(L_m) = \lceil \log_2 m \rceil$: specifically, $w(L_{2^r}) = r$ for all $r \ge 0$, $w(L_{2^r - 1}) = r$ for all $r \ge 2$, and $w(L_{2^r + 1}) = r + 1$ for all $r \ge 0$.

### Proposition 3 (Exact single-tree costs)
*For every $d \ge 3$ and every $j \ge 0$:*
1. $w(P_0) = d$ *and* $w(P_0 \oplus \mathbf{1}) = d + 1$.
2. $w(Q_j) = (j + 2) d$, *and every valid ranking $\rho$ of $Q_j$ satisfies $N_\rho(\top_{Q_0}) \ge (2^d - 1) 2^d$ (for $j = 0$) and $N_\rho(\top_{Q_j}) \ge (2^d - 1) 2^{(j + 1) d} + 1$ (for $j \ge 1$).*
3. $w(P_{j + 1}) = w(P_{j + 1} \oplus \mathbf{1}) = (j + 2) d + 1$, *and every valid ranking $\rho$ of $P_{j + 1}$ satisfies $N_\rho(\top_{P_{j + 1}}) \ge 2^{(j + 2) d}$.*

**Proof.**
*Lower bounds (induction on $j \ge 0$):*
- For $P_0 = S_d$, all $d$ edges meet at $\top_{P_0}$, so in any valid ranking $\rho$ of $P_0$, all $d$ edges are visible at $\top_{P_0}$ and have pairwise distinct positive labels; hence $N_\rho(\top_{P_0}) \ge \sum_{c = 1}^d 2^{c - 1} = 2^d - 1$, giving $w(P_0) \ge d$ by Lemma 1 and Lemma 2(1). Similarly, in $P_0 \oplus \mathbf{1} = Y_d$, Lemma 2(2) gives $N_\rho(\top_{Y_d}) \ge 2^d$, so $w(Y_d) \ge d + 1$.
- For $j = 0$: applying Lemma 2(3) (first subcase, $s = d$) to $Q_0$ gives $N_\rho(\top_{Q_0}) \ge (2^d - 1) 2^d \ge 2^{2d - 1}$, so $w(Q_0) \ge 2d$. Applying Lemma 2(2) to $P_1 = Q_0 \oplus L_{2^d}$ gives $N_\rho(\top_{P_1}) \ge (2^d - 1) 2^d + 2^d = 2^{2d}$, so $w(P_1) \ge 2d + 1$ (and by monotonicity $w(P_1 \oplus \mathbf{1}) \ge w(P_1) \ge 2d + 1$).
- For $j \ge 1$: by induction, every valid ranking of $P_j$ satisfies $N_\rho(\top_{P_j}) \ge 2^s$ where $s = (j + 1) d \ge 6$. Applying Lemma 2(3) (second subcase) to $Q_j$ gives
  $$N_\rho(\top_{Q_j}) \;\ge\; (2^d - 1) 2^s + 1 \;>\; 2^{s + d - 1} \;=\; 2^{(j + 2) d - 1},$$
  so $w(Q_j) \ge (j + 2) d$. Applying Lemma 2(2) to $P_{j + 1} = Q_j \oplus L_{M_j}$ with $M_j = 2^s - 1$ gives
  $$N_\rho(\top_{P_{j + 1}}) \;\ge\; \bigl((2^d - 1) 2^s + 1\bigr) + (2^s - 1) \;=\; 2^{s + d} \;=\; 2^{(j + 2) d},$$
  whence $w(P_{j + 1} \oplus \mathbf{1}) \ge w(P_{j + 1}) \ge (j + 2) d + 1$ by Lemma 1 and Lemma 2(1).

*Upper bounds (induction on $j \ge 0$):*
- $w(S_d) \le d$ (query the $d$ leaves sequentially) and $w(Y_d) \le d + 1$ (query $\top_{S_d}$ first, leaving $S_d$ on `YES` and $\{\top_{Y_d}\}$ on `NO`).
- For $Q_0$: query the roots of the first $d - 1$ children sequentially ($d - 1$ queries). A `YES` at query $i \le d - 1$ leaves $S_d$ (total $i + d \le 2d - 1$); $d - 1$ `NO`s leave $S_d \oplus \mathbf{1} = Y_d$ (total $(d - 1) + (d + 1) = 2d$). Thus $w(Q_0) \le 2d$.
- For $P_1$ and $P_1 \oplus \mathbf{1} = Q_0 \oplus L_{2^d + 1}$: query $\top_{Q_0}$. On `YES` we search $Q_0$ (total $\le 1 + 2d = 2d + 1$); on `NO` we search $L_{2^d}$ or $L_{2^d + 1}$ (total $\le 1 + (d + 1) = d + 2 \le 2d + 1$). Thus $w(P_1) \le w(P_1 \oplus \mathbf{1}) \le 2d + 1$.
- For $j \ge 1$, assuming $w(P_j) \le w(P_j \oplus \mathbf{1}) \le (j + 1) d + 1$:
  - On $Q_j$, query the roots of the first $d - 1$ children sequentially. A `YES` at query $i \le d - 1$ leaves $P_j$ (total $\le (d - 1) + (j + 1) d + 1 = (j + 2) d$); $d - 1$ `NO`s leave $P_j \oplus \mathbf{1}$ (total $\le (d - 1) + (j + 1) d + 1 = (j + 2) d$). Thus $w(Q_j) \le (j + 2) d$.
  - On $P_{j + 1} \oplus \mathbf{1} = Q_j \oplus L_{2^{(j + 1) d}}$ (and $P_{j + 1} \subset P_{j + 1} \oplus \mathbf{1}$), query $\top_{Q_j}$. On `YES` we search $Q_j$ (total $\le 1 + (j + 2) d$); on `NO` we search $L_{2^{(j + 1) d}}$ (total $\le 1 + (j + 1) d < (j + 2) d + 1$). Thus $w(P_{j + 1}) \le w(P_{j + 1} \oplus \mathbf{1}) \le (j + 2) d + 1$. $\square$

---

## 5. Recursive Product Upper Bound and Proof of the Main Theorem

First recall the coordinatewise upper bound (`TR96-044`, Claim 5.1): for any two finite rooted trees $A, B$, searching $B$ via queries $(\top_A, y)$ (each strictly inside the current rectangle $A \times S_B$, since $S_B$ remains a rooted subtree containing $y$ and $\top_A \in A$) identifies $t_2 \in B$ in at most $w(B)$ queries, leaving $A \times \{t_2\} \cong A$, which is searched in at most $w(A)$ further queries via $(x, t_2) \in S_A \times \{t_2\}$. Thus
$$w(A \times B) \;\le\; w(A) + w(B),$$
using only queries inside the current candidate set $S$.

### Proposition 4 (Recursive gap amplification on $Q_j \times Q_j$ and $P_{j + 1} \times P_{j + 1}$)
*Let $d \ge 3$. Using only queries strictly inside the current candidate set:*
1. *(Base, $j = 0$, all $d \ge 3$)* $w(Y_d \times Y_d) \le 2d + 1$, $w(Q_0 \times Q_0) \le 4d - 1$, and $w(P_1 \times P_1) \le 4d = 2\,w(P_1) - 2$.
2. *(General amplification, $d \ge 4$)* For every integer $j$ with $0 \le j \le d - 3$:
   - *(a)* $w(Q_j \times Q_j) \le 2(j + 2) d - (j + 1) = 2\,w(Q_j) - (j + 1)$;
   - *(b)* For all four pairs $(A, B) \in \{P_{j + 1}, P_{j + 1} \oplus \mathbf{1}\}^2$,
     $$w(A \times B) \;\le\; 2(j + 2) d - j \;=\; 2\,w(P_{j + 1}) - (j + 2).$$

**Proof.**
**Step 1 (Base $Y_d \times Y_d$ and $Q_0 \times Q_0$ for all $d \ge 3$).**
- *On $Y_d \times Y_d$ ($Y_d = S_d \oplus \{\top_{Y_d}\}$):*
  - Query 1: $(\top_{S_d}, \top_{S_d}) \in Y_d \times Y_d$.
    - `YES` leaves $S_d \times S_d$: by Claim 5.1, $\le 2d$ more queries, total $1 + 2d = 2d + 1$.
    - `NO` leaves $(Y_d \times Y_d) \setminus (S_d \times S_d) = (S_d \times \{\top_{Y_d}\}) \sqcup (\{\top_{Y_d}\} \times Y_d)$.
  - Query 2 (on `NO`): $(\top_{S_d}, \top_{Y_d}) \in S_d \times \{\top_{Y_d}\} \subseteq \text{NO}$.
    - `NO-YES` leaves $S_d \times \{\top_{Y_d}\} \cong S_d$: total $2 + d \le 2d + 1$.
    - `NO-NO` leaves $\{\top_{Y_d}\} \times Y_d \cong Y_d$: total $2 + (d + 1) = d + 3 \le 2d + 1$ (since $d \ge 2$).
  Hence $w(Y_d \times Y_d) \le 2d + 1$.
- *On $Q_0 \times Q_0$:* Let $c_1, \dots, c_d$ be the roots of the $d$ copies of $S_d$ in $Q_0$.
  - Phase 1 queries $(c_1, \top_{Q_0}), \dots, (c_{d - 1}, \top_{Q_0})$ sequentially (at most $d - 1$ queries). A `YES` at query $i \le d - 1$ leaves $S_d \times Q_0$, finished by Claim 5.1 in $d + 2d = 3d$ more queries (total $\le (d - 1) + 3d = 4d - 1$). After $d - 1$ `NO`s, the remaining set is $Y_d \times Q_0$.
  - Phase 2 (on $Y_d \times Q_0$) queries $(\top_{Q_0}, c_1), \dots, (\top_{Q_0}, c_{d - 1})$ sequentially (at most $d - 1$ queries). A `YES` at query $i' \le d - 1$ leaves $Y_d \times S_d$, finished by Claim 5.1 in $(d + 1) + d = 2d + 1$ more queries (total $\le (2d - 2) + (2d + 1) = 4d - 1$). After $d - 1$ `NO`s, the remaining set is $Y_d \times Y_d$, finished in $\le 2d + 1$ queries (total $\le (2d - 2) + (2d + 1) = 4d - 1$).
  Hence $w(Q_0 \times Q_0) \le 4d - 1$.

**Step 2 (2-Query Amplification: (a) at $j \implies$ (b) at $j$).**
Suppose $0 \le j \le d - 3$ and $w(Q_j \times Q_j) \le 2(j + 2) d - (j + 1)$. Take $A = Q_j \oplus L_a$ and $B = Q_j \oplus L_b$ in $\{P_{j + 1}, P_{j + 1} \oplus \mathbf{1}\}$, so $a, b \ge 1$ and $w(B) = (j + 2) d + 1$ by Proposition 3(3).
- **Query 1:** $(\top_{Q_j}, \top_{Q_j}) \in A \times B$.
  - `YES` leaves $Q_j \times Q_j$, finished by hypothesis in total queries
    $$1 + \bigl(2(j + 2) d - (j + 1)\bigr) \;=\; 2(j + 2) d - j.$$
  - `NO` leaves $(A \times B) \setminus (Q_j \times Q_j) = (Q_j \times L_b) \sqcup (L_a \times B)$.
- **Query 2 (on `NO`):** $(\top_{Q_j}, \top_B)$. Since $b \ge 1$, $\top_B \in L_b$, so $(\top_{Q_j}, \top_B) \in Q_j \times L_b \subseteq \text{NO}$. Because $(A \times B)(\top_{Q_j}, \top_B) = Q_j \times B$:
  - `NO-YES` leaves $(Q_j \times B) \setminus (Q_j \times Q_j) = Q_j \times L_b$, finished by Claim 5.1 in total queries
    $$2 + w(Q_j) + w(L_b) \;=\; 2 + (j + 2) d + w(L_b).$$
  - `NO-NO` leaves $(A \times B) \setminus (Q_j \times B) = L_a \times B$, finished by Claim 5.1 in total queries
    $$2 + w(L_a) + w(B) \;=\; 3 + (j + 2) d + w(L_a).$$

Now check the chain costs $w(L_a), w(L_b)$:
- *Case $j = 0$, $A = B = P_1(d)$ ($d \ge 3$):* $a = b = 2^d$, so $w(L_a) = w(L_b) = d$. Both `NO-YES` ($2 + 3d$) and `NO-NO` ($3 + 3d$) are $\le 4d = 2(2) d - 0$ because $d \ge 3$. This completes Part (1).
- *Case $j = 0$, general $A, B \in \{P_1(d), P_1(d) \oplus \mathbf{1}\}$ ($d \ge 4$):* $a, b \in \{2^d, 2^d + 1\}$, so $w(L_a), w(L_b) \le d + 1$. Both `NO-YES` ($\le 3 + 3d$) and `NO-NO` ($\le 4 + 3d$) are $\le 4d$ because $d \ge 4$.
- *Case $1 \le j \le d - 3$, general $A, B \in \{P_{j + 1}(d), P_{j + 1}(d) \oplus \mathbf{1}\}$ ($d \ge 4$):* $a, b \in \{2^{(j + 1) d} - 1, 2^{(j + 1) d}\}$, so $w(L_a) = w(L_b) = (j + 1) d$ (since $(j + 1) d \ge 8 \ge 2$). Hence
  $$\text{NO-YES} = 2 + (j + 2) d + (j + 1) d = 2(j + 2) d - d + 2 \;\le\; 2(j + 2) d - j,$$
  $$\text{NO-NO} = 3 + (j + 2) d + (j + 1) d = 2(j + 2) d - d + 3 \;\le\; 2(j + 2) d - j,$$
  both holding since $j \le d - 3$. Thus $w(A \times B) \le 2(j + 2) d - j = 2\,w(P_{j + 1}) - (j + 2)$.

**Step 3 (Branching Lift: (b) at $j - 1 \implies$ (a) at $j$, for $1 \le j \le d - 3$).**
Write $m := j$, so $1 \le m \le d - 3$, and by (b) at $j - 1 = m - 1$ we have $w(A \times B) \le 2(m + 1) d - (m - 1)$ for all $A, B \in \{P_m, P_m \oplus \mathbf{1}\}$. Let $c_1, \dots, c_d$ be the roots of the $d$ child copies of $P_m$ in $Q_m$.
- Phase 1 queries $(c_1, \top_{Q_m}), \dots, (c_{d - 1}, \top_{Q_m})$ sequentially. Stopping at the first `YES` (at step $i \le d - 1$) yields $A \times Q_m$ with $A = P_m$; $d - 1$ `NO`s yield $A \times Q_m$ with $A = P_m \oplus \mathbf{1}$ (at $i = d - 1$).
- Phase 2 (on $A \times Q_m$) queries $(\top_A, c_1), \dots, (\top_A, c_{d - 1})$ sequentially. Stopping at the first `YES` (at step $i' \le d - 1$) yields $A \times B$ with $B = P_m$; $d - 1$ `NO`s yield $A \times B$ with $B = P_m \oplus \mathbf{1}$ (at $i' = d - 1$).
- Phase 3 finishes $A \times B$ in at most $2(m + 1) d - (m - 1)$ queries.
Summing all three phases gives total queries at most
$$(d - 1) + (d - 1) + 2(m + 1) d - (m - 1) \;=\; 2(m + 2) d - (m + 1) \;=\; 2\,w(Q_m) - (m + 1).$$
Every query in Phases 1–3 lies strictly inside the current candidate set. Induction on $j = 0, 1, \dots, d - 3$ completes the proof of Proposition 4. $\square$

### Proof of the Main Theorem
For each integer $k \ge 1$, set $d := k + 2 \ge 3$ and $T_k := P_k(k + 2)$.
- By Proposition 3(3) with $j = k - 1$, $w(T_k) = (k + 1)(k + 2) + 1 = k^2 + 3k + 3$.
- For $k = 1$ ($d = 3$), Proposition 4(1) gives $w(T_1 \times T_1) \le 12 = 2\,w(T_1) - 2$.
- For $k \ge 2$ ($d = k + 2 \ge 4$), Proposition 4(2b) with $j = k - 1 = d - 3$ gives
  $$w(T_k \times T_k) \;\le\; 2(k + 1)(k + 2) - (k - 1) \;=\; 2\,w(T_k) - (k + 1).$$
Hence for all $k \ge 1$, $w(T_k) + w(T_k) - w(T_k \times T_k) \ge k + 1 \to \infty$ as $k \to \infty$. $\square$

---

## 6. Verification and Scope Notes

- **Machine verification ([`verify.py`](verify.py)):** Verified with zero floating-point arithmetic under `.venv/bin/python -B -W error -u targets/bfn-tr96-044-rooted-product-search/verify.py` (`PASS`):
  1. Cross-checks the exact visible-label integer DP against brute-force subtree DP and verifies $N^*(T \oplus \mathbf{1}) = N^*(T) + 1$ across 300 deterministic pseudo-random rooted trees.
  2. Explicitly builds $T_1 = P_1(3)$ ($21$ nodes), verifies $w(T_1) = 7$ by brute-force subset DP and edge-ranking DP, and exhaustively verifies our explicit decision tree on all $441$ targets of $T_1 \times T_1$ (height $12 = 7 + 7 - 2$, every query strictly inside $S$).
  3. Explicitly builds $T_2 = P_2(4)$ ($404$ nodes), verifies $w(T_2) = 13$ ($N^*(T_2) = 2^{12}$), and exhaustively verifies our explicit decision tree on all $163{,}216$ targets of $T_2 \times T_2$ (height $23 = 13 + 13 - 3$, every query strictly inside $S$).
  4. Explicitly builds $T_3 = P_3(5)$ ($39{,}463$ nodes, $w(T_3) = 21$, $N^*(T_3) = 2^{20}$, theorem gap $\ge 4$) and checks the exact symbolic induction for $k = 1 \dots 10$ (up to gap $\ge 11$).
- **What is not established:** While our family establishes an unbounded additive gap of $\Omega(\sqrt{w(T_k)})$ for products of rooted trees (completely settling Open Problem 3 of `TR96-044` in the negative), we do not determine the maximum possible asymptotic gap as a function of $w(P_1) + w(P_2)$ (in particular, whether $w(P_1 \times P_2) \le (2 - \varepsilon) w(P_1)$ is achievable for some constant $\varepsilon > 0$ on rooted trees or general rooted posets, versus the trivial lower bound $w(P_1 \times P_2) \ge \max(w(P_1), w(P_2))$).
