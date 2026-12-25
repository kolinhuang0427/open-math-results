# Polynomial-Time Solvability of Cross-Free Non-Convex VCSPs with Assignment-Sets of Size at Most 2

## 1. Setup and Notation

Let $\mathcal{P}$ be an explicit general-valued VCSP instance over variables $V = \{v_1, \dots, v_n\}$ with finite domains $D_1, \dots, D_n$ (Cooper and Živný, *JAIR* **44**, 2012, §§2.1–2.2, 4.1, pp. 458–459, 475). Write
$$A := \{\langle u, a \rangle : u \in V,\; a \in D_u\}, \qquad N := |A| = \sum_{u \in V} |D_u|.$$
We call elements $\langle u, a \rangle \in A$ **ports**. A solution $\mathbf{x} = (x_u)_{u \in V} \in \prod_{u \in V} D_u$ is identified with the subset $\{\langle u, x_u \rangle : u \in V\} \subseteq A$. The input specifies explicit assignment-sets $A_1, \dots, A_r \subseteq A$ with $|A_i| \le 2$ forming a **cross-free** family — i.e., for every $1 \le i, j \le r$,
$$A_i \subseteq A_j \quad \text{or} \quad A_i \supseteq A_j \quad \text{or} \quad A_i \cap A_j = \emptyset \quad \text{or} \quad A_i \cup A_j = A$$
— together with arbitrary (not necessarily convex) cost functions $g_i : \{0, \dots, s_i\} \to \overline{\mathbb{Q}}$ (where $\overline{\mathbb{Q}} := \mathbb{Q} \cup \{\infty\}$ strictly generalizes $\overline{\mathbb{Q}}_+ = \mathbb{Q}_+ \cup \{\infty\}$, with $a + \infty = \infty + a = \infty$ for all $a \in \overline{\mathbb{Q}}$, and $s_i \in \{0, 1, 2\}$ is the number of distinct variables appearing in $A_i$). The objective is to compute
$$\mathrm{OPT}(\mathcal{P}) := \min_{\mathbf{x} \in \prod_{u \in V} D_u} \operatorname{cost}_{\mathcal{P}}(\mathbf{x}), \qquad \operatorname{cost}_{\mathcal{P}}(\mathbf{x}) := \sum_{i=1}^r g_i(|\mathbf{x} \cap A_i|),$$
together with an optimal assignment $\mathbf{x}^*$ whenever $\mathrm{OPT}(\mathcal{P}) < \infty$ (with the standard convention $\min \emptyset = \infty$).

---

## 2. Structural Characterization (Lemma 1)

**Lemma 1 (Small-universe vs. pairwise-disjoint structure).**
*Let $\mathcal{P}$ be a cross-free VCSP instance with $|A_i| \le 2$ for all $1 \le i \le r$.*
1. *If some $D_u = \emptyset$, then $\mathrm{OPT}(\mathcal{P}) = \infty$. If $n = 0$, then the unique empty assignment has cost $\sum_{i=1}^r g_i(0)$.*
2. *If every $D_u \neq \emptyset$ and $N = |A| \le 3$, then $\prod_{u \in V} |D_u| \le 3$, so $\mathcal{P}$ can be solved (and its cross-freeness checked) by direct enumeration in $O(r)$ arithmetic operations.*
3. *If $N = |A| \ge 4$, then every two distinct size-$2$ assignment-sets $A_i \neq A_j$ ($|A_i| = |A_j| = 2$) are pairwise disjoint: $A_i \cap A_j = \emptyset$. Conversely, any family of subsets of $A$ of size $\le 2$ whose distinct size-$2$ members are pairwise disjoint is laminar, hence cross-free.*

*Proof.*
Part (1) is immediate. For Part (2), every integer tuple $(d_1, \dots, d_n)$ with $d_u \ge 1$ and $\sum_{u=1}^n d_u \le 3$ belongs to $\{(), (1), (2), (1, 1), (3), (2, 1), (1, 1, 1)\}$, all of which satisfy $\prod_{u=1}^n d_u \le 3$. Evaluating $\operatorname{cost}_{\mathcal{P}}(\mathbf{x})$ on all at most $3$ assignments takes $O(r)$ arithmetic operations.

For Part (3), suppose $N \ge 4$ and let $A_i, A_j \subseteq A$ be distinct sets with $|A_i| = |A_j| = 2$. Because $|A_i| = |A_j| = 2$ and $A_i \neq A_j$, neither $A_i \subseteq A_j$ nor $A_j \subseteq A_i$ holds. If $A_i \cap A_j \neq \emptyset$, then $|A_i \cap A_j| = 1$, whence
$$|A_i \cup A_j| = |A_i| + |A_j| - |A_i \cap A_j| = 2 + 2 - 1 = 3 < 4 \le |A|,$$
so $A_i \cup A_j \neq A$, contradicting cross-freeness. Thus $A_i \cap A_j = \emptyset$. Conversely, if all distinct size-$2$ sets are pairwise disjoint, then every size-$0$ or size-$1$ set is either disjoint from or a subset of every other set, so the entire family is laminar and therefore cross-free. $\blacksquare$

---

## 3. Linear-Time Normalization and Propagation (Lemma 2)

Assume henceforth that every $D_u \neq \emptyset$ and $N \ge 4$.

**Lemma 2 (Normalization and fixed-point propagation).**
*Given an explicit VCSP instance $\mathcal{P}$ with $|A_i| \le 2$ and $N \ge 4$, in $O(r + N)$ arithmetic operations one can verify that $\{A_1, \dots, A_r\}$ is cross-free and either certify $\mathrm{OPT}(\mathcal{P}) = \infty$ or produce:*
- *a finite constant offset $K \in \mathbb{Q}$,*
- *nonempty active domains $D'_u \subseteq D_u$ for every $u \in V$,*
- *finite unary port costs $h(u, a) \in \mathbb{Q}$ for every $u \in V$ and $a \in D'_u$, and*
- *a set $\mathcal{E}$ of pairwise-disjoint distinct-variable active port pairs $e = \{\langle u, a \rangle, \langle v, b \rangle\}$ ($u \neq v$, $a \in D'_u$, $b \in D'_v$) equipped with cost functions $g_e : \{0, 1, 2\} \to \overline{\mathbb{Q}}$ whose cost triples $(c_0, c_1, c_2) := (g_e(0), g_e(1), g_e(2))$ each belong to one of the six non-trivial types:*
  - ***Case 4 (`NEQ`):** $(\infty, c_1, \infty)$ with $c_1 \in \mathbb{Q}$,*
  - ***Case 5 (`NAND`):** $(c_0, c_1, \infty)$ with $c_0, c_1 \in \mathbb{Q}$,*
  - ***Case 6 (`OR`):** $(\infty, c_1, c_2)$ with $c_1, c_2 \in \mathbb{Q}$ (allowing $c_2 < c_1$, $c_2 = c_1$, or $c_2 > c_1$),*
  - ***Case 7 (`EQ`):** $(c_0, \infty, c_2)$ with $c_0, c_2 \in \mathbb{Q}$,*
  - ***Case 8a (`Convex`):** $(c_0, c_1, c_2) \in \mathbb{Q}^3$ with $\Delta_e := c_0 + c_2 - 2 c_1 \ge 0$,*
  - ***Case 8b (`Strictly Concave`):** $(c_0, c_1, c_2) \in \mathbb{Q}^3$ with $\Delta_e := c_0 + c_2 - 2 c_1 < 0$,*

*such that for every $\mathbf{x} \in \prod_{u \in V} D_u$:*
$$\operatorname{cost}_{\mathcal{P}}(\mathbf{x}) = \begin{cases} K + \displaystyle\sum_{u \in V} h(u, x_u) + \sum_{e \in \mathcal{E}} g_e(|\mathbf{x} \cap e|) & \text{if } \mathbf{x} \in \prod_{u \in V} D'_u, \\ \infty & \text{otherwise.} \end{cases}$$

*Proof.*
Initialize $D'_u := D_u$, $h(u, a) := 0$, $K := 0$, and a port-ownership array $\operatorname{owner}[\langle u, a \rangle] := \bot$ indexed directly by $A$.

**Step 1 (Cross-free check, merging duplicates, and absorbing $|A_i| \le 1$ and same-variable pairs).**
Process each constraint $(A_i, g_i)$ for $i = 1, \dots, r$:
- If $A_i = \emptyset$: if $g_i(0) = \infty$, halt and return $\mathrm{OPT}(\mathcal{P}) = \infty$; else set $K \leftarrow K + g_i(0)$.
- If $A_i = \{\langle u, a \rangle\}$: let $(c_0, c_1) = (g_i(0), g_i(1))$.
  - If $c_0 = c_1 = \infty$, return $\infty$.
  - If $c_0 = \infty, c_1 < \infty$: intersect $D'_u \leftarrow D'_u \cap \{a\}$ (if empty, return $\infty$) and set $K \leftarrow K + c_1$.
  - If $c_0 < \infty, c_1 = \infty$: delete $a$ from $D'_u$ (if empty, return $\infty$) and set $K \leftarrow K + c_0$.
  - If $c_0, c_1 < \infty$: set $K \leftarrow K + c_0$ and $h(u, a) \leftarrow h(u, a) + (c_1 - c_0)$.
- If $A_i = \{p, q\}$ with $p \neq q$: inspect $\operatorname{owner}[p]$ and $\operatorname{owner}[q]$.
  - If both are $\bot$: allocate a new canonical pair $e = \{p, q\}$ with table $g_e := g_i$ and set $\operatorname{owner}[p] = \operatorname{owner}[q] := e$.
  - If $\operatorname{owner}[p] = \operatorname{owner}[q] = e \neq \bot$: $A_i$ duplicates $e$, so merge coordinatewise $g_e(k) \leftarrow g_e(k) + g_i(k)$ for $k \in \{0, \dots, s_i\}$.
  - Otherwise: $A_i$ overlaps a previously seen distinct size-$2$ set in one port, which violates cross-freeness by Lemma 1(3).

After scanning all $r$ constraints, the distinct size-$2$ sets are verified pairwise disjoint in $O(r + N)$ worst-case time. Now inspect every canonical size-$2$ set $e = \{\langle u, a \rangle, \langle u, b \rangle\}$ ($a \neq b$) on a **single variable** $u$: here $s_e = 1$, because any assignment $\mathbf{x}$ has $|\mathbf{x} \cap e| = 1$ iff $x_u \in \{a, b\}$ and $0$ otherwise. Let $(c_0, c_1) = (g_e(0), g_e(1))$:
- If $c_0 = c_1 = \infty$, return $\infty$.
- If $c_0 = \infty, c_1 < \infty$: intersect $D'_u \leftarrow D'_u \cap \{a, b\}$ (if empty, return $\infty$) and set $K \leftarrow K + c_1$.
- If $c_0 < \infty, c_1 = \infty$: delete $a, b$ from $D'_u$ (if empty, return $\infty$) and set $K \leftarrow K + c_0$.
- If $c_0, c_1 < \infty$: set $K \leftarrow K + c_0$, $h(u, a) \leftarrow h(u, a) + (c_1 - c_0)$, and $h(u, b) \leftarrow h(u, b) + (c_1 - c_0)$.
Discard $e$. Let $\mathcal{E}$ be the remaining canonical distinct-variable pairs ($u \neq v$).

**Step 2 (Iterative worklist propagation).**
Maintain a worklist initialized with all pairs $e \in \mathcal{E}$. Whenever a port $\langle w, d \rangle$ is removed from $D'_w$, if $D'_w$ becomes empty then halt and return $\infty$; otherwise, if $\langle w, d \rangle$ belongs to a surviving pair $e' \in \mathcal{E}$ (at most one by pairwise disjointness), enqueue $e'$. Pop $e = \{\langle u, a \rangle, \langle v, b \rangle\} \in \mathcal{E}$ with triple $(c_0, c_1, c_2)$:
- **Both ports inactive ($a \notin D'_u$ and $b \notin D'_v$):** For all $\mathbf{x} \in \prod D'_w$, $|\mathbf{x} \cap e| = 0$. Remove $e$ from $\mathcal{E}$; if $c_0 = \infty$ return $\infty$, else $K \leftarrow K + c_0$.
- **One port inactive (w.l.o.g. $a \in D'_u, b \notin D'_v$):** For all $\mathbf{x} \in \prod D'_w$, $|\mathbf{x} \cap e| = \mathbf{1}[x_u = a]$. Remove $e$ from $\mathcal{E}$ and absorb the singleton constraint $(c_0, c_1)$ on $\langle u, a \rangle$ exactly as in Step 1 (removing $a$, forcing $D'_u \leftarrow \{a\}$ by deleting all $a' \neq a$, or updating $K$ and $h(u, a)$).
- **Both ports active ($a \in D'_u$ and $b \in D'_v$):** Check the three trivial infinity patterns:
  - *Case 1:* $(\infty, \infty, \infty) \implies$ return $\infty$.
  - *Case 2:* $(c_0, \infty, \infty)$ ($c_0 \in \mathbb{Q}$) $\implies$ $|\mathbf{x} \cap e| = 0$ is forced ($x_u \neq a$ and $x_v \neq b$). Remove $e$ from $\mathcal{E}$, set $K \leftarrow K + c_0$, and delete $a$ from $D'_u$ and $b$ from $D'_v$.
  - *Case 3:* $(\infty, \infty, c_2)$ ($c_2 \in \mathbb{Q}$) $\implies$ $|\mathbf{x} \cap e| = 2$ is forced ($x_u = a$ and $x_v = b$). Remove $e$ from $\mathcal{E}$, set $K \leftarrow K + c_2$, and delete all $a' \in D'_u \setminus \{a\}$ and all $b' \in D'_v \setminus \{b\}$.
  - Otherwise $(c_0, c_1, c_2)$ belongs to one of Cases 4, 5, 6, 7, 8a, 8b and remains in $\mathcal{E}$.

Every transformation preserves the claimed objective identity on $\prod D_u$. Because each re-enqueue corresponds to permanently deleting a port from $\bigsqcup_{w \in V} D'_w$ (at most $N$ deletions total, each touching at most one $e' \in \mathcal{E}$), the worklist terminates in $O(N)$ operations; total time is $O(r + N)$. $\blacksquare$

---

## 4. Exact Reduction to $U$-Covering Matching (Lemma 3)

Given a simple undirected weighted graph $H = (U \sqcup O, E, w)$ whose vertex set is partitioned into **mandatory** vertices $U$ and **optional** vertices $O$, a matching $M \subseteq E$ is **$U$-covering** if every $u \in U$ is incident to an edge of $M$ (vertices in $O$ may be left unmatched at cost $0$). Define
$$\mathrm{OPT}_U(H) := \min \{w(M) : M \subseteq E \text{ is a } U\text{-covering matching}\}, \qquad w(M) := \sum_{e \in M} w(e),$$
with $\mathrm{OPT}_U(H) = \infty$ if no $U$-covering matching exists.

**Lemma 3 (Gadget reduction to simple $U$-covering matching).**
*Given the normalized output $(K, \{D'_u\}, h, \mathcal{E})$ of Lemma 2, in $O(N)$ arithmetic operations one can construct a **simple** undirected weighted graph $H = (U \sqcup O, E, w)$ and an updated offset $K' \in \mathbb{Q}$ satisfying:*
1. $|V(H)| \le n + \lfloor 3 N / 2 \rfloor \le \lfloor 5 N / 2 \rfloor$, $|O| \le \lfloor 3 N / 2 \rfloor$, *and* $|E(H)| \le 2 N$;
2. $\mathrm{OPT}(\mathcal{P}) = K' + \mathrm{OPT}_U(H)$ *(with both sides equal to $\infty$ iff $\mathcal{P}$ is infeasible)*;
3. *From any $U$-covering matching $M$ of $H$, the unique edge of $M$ incident to each variable vertex $u \in V \subseteq U$ identifies a port $x_u \in D'_u$ such that $\operatorname{cost}_{\mathcal{P}}(\mathbf{x}) \le K' + w(M)$, with equality whenever $M$ is optimal.*

*Proof.*
Start with variable vertices $V \subseteq U$, $O := \emptyset$, $E := \emptyset$, and $K' := K$. Let $N_{\mathrm{uncov}}$ be the number of active ports $\langle u, a \rangle$ ($a \in D'_u$) not contained in any pair $e \in \mathcal{E}$, and let $m := |\mathcal{E}|$. Since the pairs in $\mathcal{E}$ are pairwise disjoint subsets of the active ports, $N_{\mathrm{uncov}} + 2 m \le N$.

- **Uncovered active ports:** For each active port $\langle u, a \rangle$ not in $\bigcup \mathcal{E}$, add a fresh degree-$1$ optional leaf $\ell_{u, a} \in O$ and the edge $(u, \ell_{u, a})$ of weight $h(u, a)$, tagged with port $\langle u, a \rangle$.
- **Pair gadgets:** For each pair $e = \{\langle u, a \rangle, \langle v, b \rangle\} \in \mathcal{E}$ ($u \neq v$), write $h_u := h(u, a)$ and $h_v := h(v, b)$, and add a vertex-disjoint gadget $G_e$ with fresh internal vertices $U_e \subseteq U$ and $O_e \subseteq O$, edges $E_e$ (tagging every edge incident to $u$ with port $\langle u, a \rangle$ and every edge incident to $v$ with port $\langle v, b \rangle$), and constant offset $K_e$ added to $K'$, according to its type:

| Type | $(c_0, c_1, c_2)$ | $U_e$ | $O_e$ | Offset $K_e$ | Edges $E_e$ and Weights |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **4 (`NEQ`)** | $(\infty, c_1, \infty)$ | $\{w_e\}$ | $\emptyset$ | $c_1$ | $(u, w_e): h_u$, $\;(v, w_e): h_v$ |
| **5 (`NAND`)** | $(c_0, c_1, \infty)$ | $\emptyset$ | $\{w_e\}$ | $c_0$ | $(u, w_e): (c_1 - c_0) + h_u$, $\;(v, w_e): (c_1 - c_0) + h_v$ |
| **6 (`OR`)** | $(\infty, c_1, c_2)$ | $\{w_e\}$ | $\{u_e, v_e\}$ | $c_1$ | $(u, w_e): h_u$, $\;(v, w_e): h_v$, $\;(u, u_e): (c_2 - c_1) + h_u$, $\;(v, v_e): (c_2 - c_1) + h_v$ |
| **7 (`EQ`)** | $(c_0, \infty, c_2)$ | $\{p_e, q_e\}$ | $\emptyset$ | $0$ | $(u, p_e): h_u$, $\;(v, q_e): c_2 + h_v$, $\;(p_e, q_e): c_0$ |
| **8a (`Convex`, $\Delta_e \ge 0$)** | $(c_0, c_1, c_2)$ | $\emptyset$ | $\{w_e, u_e, v_e\}$ | $c_0$ | $(u, w_e): (c_1 - c_0) + h_u$, $\;(v, w_e): (c_1 - c_0) + h_v$, $\;(u, u_e): (c_2 - c_1) + h_u$, $\;(v, v_e): (c_2 - c_1) + h_v$ |
| **8b (`Concave`, $\Delta_e < 0$)** | $(c_0, c_1, c_2)$ | $\emptyset$ | $\{p_e, q_e\}$ | $2 c_1 - c_2$ | $(u, p_e): (c_2 - c_1) + h_u$, $\;(v, q_e): (c_2 - c_1) + h_v$, $\;(p_e, q_e): \Delta_e$ |

**Simplicity and size bounds.**
Every edge in $H$ connects either a variable vertex to a fresh vertex belonging exclusively to one port or one gadget, or two fresh internal vertices $(p_e, q_e)$ of the same gadget; no two variables are directly joined, and within each gadget all endpoints are distinct (since $u \neq v$). Thus $H$ has zero self-loops and zero parallel edges, even when multiple disjoint pairs in $\mathcal{E}$ share the same underlying variable pair $\{u, v\}$. Each uncovered port adds $1$ optional vertex and $1$ edge; each gadget adds at most $3$ vertices (all at most $3$ optional) and at most $4$ edges. Using $N_{\mathrm{uncov}} + 2 m \le N$ and $n \le N$ (all $D_u \neq \emptyset$):
$$|V(H)| \le n + N_{\mathrm{uncov}} + 3 m \le n + N + m \le n + \lfloor 3 N / 2 \rfloor \le \lfloor 5 N / 2 \rfloor,$$
$$|O| \le N_{\mathrm{uncov}} + 3 m \le \lfloor 3 N / 2 \rfloor, \qquad |E(H)| \le N_{\mathrm{uncov}} + 4 m \le 2(N_{\mathrm{uncov}} + 2 m) \le 2 N.$$

**Exact local gadget fidelity.**
In any $U$-covering matching $M$ of $H$, every variable vertex $u \in V \subseteq U$ is matched by exactly one edge of $M$, which uniquely specifies an active port $x_u \in D'_u$. For any assignment $\mathbf{x} \in \prod_{u \in V} D'_u$, define the indicator bits $y_u := \mathbf{1}[x_u = a]$ and $y_v := \mathbf{1}[x_v = b]$ for each pair $e = \{\langle u, a \rangle, \langle v, b \rangle\} \in \mathcal{E}$. Because the internal vertex sets of all gadgets and uncovered leaves are pairwise disjoint, the set of $U$-covering matchings $M$ inducing a fixed assignment $\mathbf{x}$ is the Cartesian product of:
- for each uncovered port $\langle u, x_u \rangle$: the forced leaf edge $(u, \ell_{u, x_u})$ of weight $h(u, x_u)$ (and no edge on $\ell_{u, a}$ for $a \neq x_u$), and
- for each pair $e \in \mathcal{E}$: a local matching $M_e \subseteq E_e$ covering $U_e$ and touching $u$ (resp. $v$) iff $y_u = 1$ (resp. $y_v = 1$).

Let $W_e(y_u, y_v) := K_e + \min_{M_e} w(M_e)$ denote the minimum local cost of gadget $G_e$ (with $\infty$ if no valid $M_e$ exists). We verify $W_e(y_u, y_v) = y_u h_u + y_v h_v + g_e(y_u + y_v)$ for every $(y_u, y_v) \in \{0, 1\}^2$ in all six cases:

1. **Case 4 (`NEQ`, $(\infty, c_1, \infty)$):**
   - $(0, 0)$: $w_e \in U_e$ cannot be covered $\implies \infty$.
   - $(1, 0)$: unique $M_e = \{(u, w_e)\}$ $\implies c_1 + h_u$.
   - $(0, 1)$: unique $M_e = \{(v, w_e)\}$ $\implies c_1 + h_v$.
   - $(1, 1)$: $u$ and $v$ cannot both match the single vertex $w_e$ $\implies \infty$.
2. **Case 5 (`NAND`, $(c_0, c_1, \infty)$):**
   - $(0, 0)$: unique $M_e = \emptyset$ ($w_e \in O_e$) $\implies c_0$.
   - $(1, 0)$: unique $M_e = \{(u, w_e)\}$ $\implies c_0 + (c_1 - c_0) + h_u = h_u + c_1$.
   - $(0, 1)$: unique $M_e = \{(v, w_e)\}$ $\implies h_v + c_1$.
   - $(1, 1)$: impossible (only one neighbor $w_e$) $\implies \infty$.
3. **Case 6 (`OR`, $(\infty, c_1, c_2)$ — valid for every sign of $c_2 - c_1$):**
   - $(0, 0)$: $w_e \in U_e$ cannot be covered $\implies \infty$.
   - $(1, 0)$: $u$ must match inside $G_e$ and $w_e \in U_e$ MUST be covered; since $v$ does not match inside $G_e$, the only valid matching is $M_e = \{(u, w_e)\}$ (even if $c_2 < c_1$, choosing $(u, u_e)$ is forbidden because it leaves $w_e \in U_e$ uncovered!) $\implies c_1 + h_u$.
   - $(0, 1)$: symmetrically unique $M_e = \{(v, w_e)\}$ $\implies c_1 + h_v$.
   - $(1, 1)$: both $u$ and $v$ match inside $G_e$ and one of them must cover $w_e$; the two valid matchings $\{(u, w_e), (v, v_e)\}$ and $\{(v, w_e), (u, u_e)\}$ both have total cost $c_1 + h_u + h_v + (c_2 - c_1) = h_u + h_v + c_2$.
4. **Case 7 (`EQ`, $(c_0, \infty, c_2)$):**
   - $(0, 0)$: both $p_e, q_e \in U_e$ must be covered without touching $u, v$, forcing $M_e = \{(p_e, q_e)\}$ $\implies c_0$.
   - $(1, 0)$: $u$ matches $p_e$, leaving $q_e \in U_e$ isolated and uncoverable $\implies \infty$.
   - $(0, 1)$: $v$ matches $q_e$, leaving $p_e \in U_e$ uncoverable $\implies \infty$.
   - $(1, 1)$: unique $M_e = \{(u, p_e), (v, q_e)\}$ $\implies h_u + c_2 + h_v$.
5. **Case 8a (`Convex`, $\Delta_e = c_0 + c_2 - 2 c_1 \ge 0$, i.e. $c_1 - c_0 \le c_2 - c_1$):**
   - $(0, 0)$: unique $M_e = \emptyset$ $\implies c_0$.
   - $(1, 0)$: $M_e \in \{\{(u, w_e)\}, \{(u, u_e)\}\}$; since $c_1 - c_0 \le c_2 - c_1$, minimum is $c_0 + (c_1 - c_0) + h_u = h_u + c_1$.
   - $(0, 1)$: symmetrically minimum is $h_v + c_1$.
   - $(1, 1)$: $u$ and $v$ cannot both match $w_e$; the three valid matchings are $\{(u, w_e), (v, v_e)\}$ and $\{(v, w_e), (u, u_e)\}$ (each giving total $h_u + h_v + c_2$), and $\{(u, u_e), (v, v_e)\}$ (giving $c_0 + 2(c_2 - c_1) + h_u + h_v = h_u + h_v + c_2 + \Delta_e \ge h_u + h_v + c_2$). Hence minimum is $h_u + h_v + c_2$.
6. **Case 8b (`Strictly Concave`, $\Delta_e = c_0 + c_2 - 2 c_1 < 0$):**
   - $(0, 0)$: $M_e \in \{\emptyset, \{(p_e, q_e)\}\}$; since $\Delta_e < 0$, the minimum picks $(p_e, q_e)$, giving $(2 c_1 - c_2) + \Delta_e = (2 c_1 - c_2) + (c_0 + c_2 - 2 c_1) = c_0$.
   - $(1, 0)$: $u$ must match $p_e$, blocking $(p_e, q_e)$ and leaving $q_e \in O_e$ unmatched $\implies (2 c_1 - c_2) + (c_2 - c_1) + h_u = h_u + c_1$.
   - $(0, 1)$: symmetrically unique $M_e = \{(v, q_e)\}$ $\implies h_v + c_1$.
   - $(1, 1)$: unique $M_e = \{(u, p_e), (v, q_e)\}$ $\implies (2 c_1 - c_2) + 2(c_2 - c_1) + h_u + h_v = h_u + h_v + c_2$.

Summing over all uncovered ports and all $e \in \mathcal{E}$ gives, for every $\mathbf{x} \in \prod_{u \in V} D'_u$,
$$\min_{M \text{ induces } \mathbf{x}} \bigl(K' + w(M)\bigr) = K + \sum_{u \in V} h(u, x_u) + \sum_{e \in \mathcal{E}} g_e(|\mathbf{x} \cap e|) = \operatorname{cost}_{\mathcal{P}}(\mathbf{x}).$$
Taking the minimum over all $\mathbf{x} \in \prod_{u \in V} D'_u$ yields Parts (2) and (3). $\blacksquare$

---

## 5. Exact Doubling Reduction to Minimum Weight Perfect Matching (Lemma 4)

**Lemma 4 (Exact doubling reduction to MWPM).**
*Given the simple graph $H = (U \sqcup O, E, w)$ from Lemma 3, construct the simple undirected graph $\widetilde{H}$ by taking two vertex-disjoint copies $H^{(1)}, H^{(2)}$ of $H$ (with identical edge weights) and adding a $0$-weight cross-edge $(o^{(1)}, o^{(2)})$ for every optional vertex $o \in O$. Then:*
1. $\widetilde{H}$ *is simple with even vertex count* $|V(\widetilde{H})| = 2 |V(H)| \le 5 N$ *and edge count* $|E(\widetilde{H})| = 2 |E(H)| + |O| \le \lfloor 11 N / 2 \rfloor$.
2. $\widetilde{H}$ *admits a perfect matching iff $H$ admits a $U$-covering matching, and*
   $$\mathrm{OPT}_{\mathrm{PM}}(\widetilde{H}) := \min_{\widetilde{M} \text{ PM of } \widetilde{H}} w(\widetilde{M}) = 2\,\mathrm{OPT}_U(H).$$
3. *For any minimum-weight perfect matching $\widetilde{M}^*$ of $\widetilde{H}$, its restriction $M_1^* := \{e \in E(H) : e^{(1)} \in \widetilde{M}^*\}$ is an optimal $U$-covering matching of $H$.*

*Proof.*
Part (1) follows directly from Lemma 3(1), since cross-edges connect distinct copies $H^{(1)}$ and $H^{(2)}$ and no two cross-edges share endpoints.

For Part (2), given any $U$-covering matching $M$ of $H$, define
$$\widetilde{M} := M^{(1)} \cup M^{(2)} \cup \{(o^{(1)}, o^{(2)}) : o \in O \text{ is unmatched by } M\}.$$
Every $u^{(i)}$ ($u \in U, i \in \{1, 2\}$) is matched inside $M^{(i)}$, every $o^{(i)}$ ($o \in O$) is matched either inside $M^{(i)}$ or by its cross-edge $(o^{(1)}, o^{(2)})$, and no vertex is covered twice. Hence $\widetilde{M}$ is a perfect matching of $\widetilde{H}$ with $w(\widetilde{M}) = 2 w(M)$, giving $\mathrm{OPT}_{\mathrm{PM}}(\widetilde{H}) \le 2\,\mathrm{OPT}_U(H)$.

Conversely, let $\widetilde{M}$ be any perfect matching of $\widetilde{H}$, and set $M_i := \{e \in E(H) : e^{(i)} \in \widetilde{M}\}$ for $i \in \{1, 2\}$. Because no cross-edge is incident to any mandatory vertex $u^{(i)}$ ($u \in U$), every $u^{(i)}$ must be covered by an edge of $\widetilde{M}$ inside $H^{(i)}$; thus both $M_1$ and $M_2$ are $U$-covering matchings of $H$. Since all cross-edges have weight $0$,
$$w(\widetilde{M}) = w(M_1) + w(M_2) \ge 2\,\mathrm{OPT}_U(H).$$
Hence $\mathrm{OPT}_{\mathrm{PM}}(\widetilde{H}) = 2\,\mathrm{OPT}_U(H)$ (with both $\infty$ iff no $U$-covering matching exists). Finally, if $\widetilde{M}^*$ attains $w(\widetilde{M}^*) = 2\,\mathrm{OPT}_U(H)$, then $w(M_1^*) \ge \mathrm{OPT}_U(H)$, $w(M_2^*) \ge \mathrm{OPT}_U(H)$, and $w(M_1^*) + w(M_2^*) = 2\,\mathrm{OPT}_U(H)$ force $w(M_1^*) = w(M_2^*) = \mathrm{OPT}_U(H)$, proving Part (3). $\blacksquare$

*(Remark on non-negative weights: if a matching subroutine expects non-negative weights, since every perfect matching of $\widetilde{H}$ uses exactly $|V(H)|$ edges, adding $\max(0, -\min_{e \in E(\widetilde{H})} w(e))$ to every edge shifts every perfect matching's weight by the exact same constant.)*

---

## 6. Main Theorem and Complete Complexity Dichotomy

**Theorem 1 (Polynomial-time solvability).**
*Every general-valued cross-free (not necessarily convex) VCSP instance $\mathcal{P}$ with explicit assignment-sets $A_1, \dots, A_r$ of size $|A_i| \le 2$ and arbitrary cost functions $g_i : \{0, \dots, s_i\} \to \overline{\mathbb{Q}}$ over arbitrary finite domains $D_1, \dots, D_n$ can be solved to global optimality (or certified infeasible) in strongly polynomial time $O(r + N^2 \log N)$ arithmetic operations — and polynomial time in the input bit-length — where $N = \sum_{u=1}^n |D_u|$.*

*Proof.*
If some $D_u = \emptyset$, $n = 0$, or $N \le 3$, solve directly in $O(r)$ operations by Lemma 1(1)–(2). Otherwise ($N \ge 4$), apply Lemma 2 in $O(r + N)$ operations to verify cross-freeness and either certify $\mathrm{OPT}(\mathcal{P}) = \infty$ or construct $(K, \{D'_u\}, h, \mathcal{E})$, then build $H$ (Lemma 3) and $\widetilde{H}$ (Lemma 4) in $O(N)$ operations. Since $\widetilde{n} := |V(\widetilde{H})| \le 5 N$ and $\widetilde{m} := |E(\widetilde{H})| \le \lfloor 11 N / 2 \rfloor = O(N)$, solving Minimum Weight Perfect Matching on $\widetilde{H}$ via Gabow's implementation of Edmonds' blossom algorithm (Edmonds, 1965; Gabow, 1990; Schrijver, 2003, Ch. 26) takes $O(\widetilde{n}(\widetilde{m} + \widetilde{n} \log \widetilde{n})) = O(N^2 \log N)$ strongly polynomial arithmetic operations (or $O(N^3)$ via standard Edmonds 1965). By Lemmas 3 and 4, $\widetilde{H}$ has a perfect matching iff $\mathcal{P}$ is feasible, in which case $\mathrm{OPT}(\mathcal{P}) = K' + \frac{1}{2} w(\widetilde{M}^*)$ and restricting $\widetilde{M}^*$ to $H^{(1)}$ decodes an optimal assignment $\mathbf{x}^*$ in $O(N)$ time.

For bit-complexity, every edge weight in $\widetilde{H}$ is an integer linear combination of at most $3$ normalized values from $h$ and $g_e$, where each normalized cost is a sum of at most $r$ input rationals; clearing a single common denominator yields integers of bit-length polynomial in the input encoding size, so Edmonds'/Gabow's algorithm runs in polynomial bit-time. $\blacksquare$

Combining Theorem 1 with Cooper and Živný (2012, Theorems 4.5, 4.10, 4.11, Proposition 4.12, and Theorem 4.21) completes the full complexity dichotomy:

**Theorem 2 (Complete complexity dichotomy for cross-free and convex VCSPs).**
*For explicit VCSP instances with objective $\sum_{i=1}^r g_i(|\mathbf{x} \cap A_i|)$ over general valuation structure $\overline{\mathbb{Q}}_+$:*

| Assignment-sets $\{A_i\}$ | Cost functions $\{g_i\}$ | Max set size $\max_i |A_i|$ | Domain size $d$ | Complexity | Reference |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Cross-free | Convex | Unbounded | Arbitrary finite $d$ | **P** (network flows) | Cooper & Živný (2012), Thm. 4.5 |
| Arbitrary (overlapping) | Convex | $\ge 2$ | $\ge 2$ (even Boolean) | **NP-hard** (from Max-2SAT) | Cooper & Živný (2012), Thm. 4.10 |
| Cross-free (even laminar) | Arbitrary (non-convex) | $\ge 3$ | $\ge 2$ (even Boolean) | **NP-hard** (from 3SAT) | Cooper & Živný (2012), Thm. 4.11 |
| Cross-free (even laminar) | Arbitrary (non-convex) | $\le 2$ | $d = 2$ (Boolean) | **P** (Knuth-nested / tw $\le 3$) | Cooper & Živný (2012), Thm. 4.21 |
| **Cross-free (incl. laminar)** | **Arbitrary (non-convex)** | **$\le 2$** | **Arbitrary finite $d \ge 1$ (incl. $d = 3$)** | **P ($O(r + N^2 \log N)$, MWPM)** | **Theorem 1 (this work)** |

---

## 7. Worked Examples: Example 4.22 and Non-Planar Petersen Blossoms

### 7.1 Cooper and Živný's Example 4.22 (VoR p. 485)

Cooper and Živný introduced Example 4.22 to demonstrate that domain size $3$ breaks Knuth-nestedness: variables $V = \{x, y, z, w\}$ ($v_0, v_1, v_2, v_3$) with common domain $\{0, 1, 2\}$ ($N = 12$) and pairwise-disjoint sets
$$A_1 = \{\langle x, 0 \rangle, \langle y, 0 \rangle\}, \quad A_2 = \{\langle y, 1 \rangle, \langle z, 0 \rangle\}, \quad A_3 = \{\langle x, 1 \rangle, \langle z, 1 \rangle\}, \quad A_4 = \{\langle y, 2 \rangle, \langle w, 0 \rangle\}.$$
Assign four strictly concave cost functions $g_1 = (0, 5, 1)$ ($\Delta_1 = -9$), $g_2 = (2, 6, 0)$ ($\Delta_2 = -10$), $g_3 = (1, 7, 2)$ ($\Delta_3 = -11$), and $g_4 = (0, 4, 0)$ ($\Delta_4 = -8$), with zero unary costs. Applying Lemma 3 (Case 8b on all four pairs plus four $0$-weight optional leaves for the uncovered ports $\langle x, 2 \rangle, \langle z, 2 \rangle, \langle w, 1 \rangle, \langle w, 2 \rangle$) produces a simple graph $H$ with $|V(H)| = 16$ ($|U| = 4$, $|O| = 12$), $|E(H)| = 16$, and total offset $K' = 9 + 12 + 12 + 8 = 41$:
- $G_{A_1}$: $(x, p_1): -4$, $(y, q_1): -4$, $(p_1, q_1): -9$;
- $G_{A_2}$: $(y, p_2): -6$, $(z, q_2): -6$, $(p_2, q_2): -10$;
- $G_{A_3}$: $(x, p_3): -5$, $(z, q_3): -5$, $(p_3, q_3): -11$;
- $G_{A_4}$: $(y, p_4): -4$, $(w, q_4): -4$, $(p_4, q_4): -8$;
- Uncovered leaves: $(x, \ell_{x,2}): 0$, $(z, \ell_{z,2}): 0$, $(w, \ell_{w,1}): 0$, $(w, \ell_{w,2}): 0$.

The minimum-weight $U$-covering matching $M^* = \{(x, \ell_{x,2}), (y, p_2), (z, q_2), (w, \ell_{w,1}), (p_1, q_1), (p_3, q_3), (p_4, q_4)\}$ has weight $w(M^*) = 0 - 6 - 6 + 0 - 9 - 11 - 8 = -40$, yielding $K' + w(M^*) = 41 - 40 = 1$. Decoding $M^*$ gives $\mathbf{x}^* = (x=2, y=1, z=0, w=1)$ with exact objective $g_1(0) + g_2(2) + g_3(0) + g_4(0) = 0 + 0 + 1 + 0 = 1$, matching exhaustive enumeration over all $3^4 = 81$ assignments (`SUITE2` in `verify.py`).

### 7.2 Why Non-Bipartite Blossoms Are Essential (3-Regular Petersen Graph)

Any $3$-regular graph $G = (V, E)$ embeds as a cross-free (laminar) size-$2$ VCSP over domain $\{0, 1, 2\}$ by assigning each vertex's $3$ incident edges to its $3$ distinct domain values, producing unbounded treewidth and non-planar topologies (such as $K_{3,3}$-minors). In particular, on the $10$-vertex, $15$-edge **Petersen graph** ($N = 30$, all $30$ ports partitioned into $15$ disjoint size-$2$ sets exercising all six gadget types simultaneously — strictly concave, `EQ`, non-monotone `OR` with $c_2 < c_1$, `NEQ`, `NAND`, and convex — plus unary costs on spoke ports, verified in `SUITE4` of `verify.py`):
- Exhaustive enumeration over all $3^{10} = 59,049$ assignments yields $700$ feasible solutions and $\mathrm{OPT}(\mathcal{P}) = 44$.
- Lemma 3 builds $H$ with $|V(H)| = 40$ ($|U| = 22$, $|O| = 18$), $|E(H)| = 45$, $K' = 83$, and Lemma 4 builds $\widetilde{H}$ with $|V(\widetilde{H})| = 80$ and $|E(\widetilde{H})| = 108$.
- The optimal perfect matching $\widetilde{M}^*$ of $\widetilde{H}$ has exact weight $w(\widetilde{M}^*) = -78$, satisfying $2 K' + w(\widetilde{M}^*) = 166 - 78 = 88 = 2\,\mathrm{OPT}(\mathcal{P})$, and its restriction to $H^{(1)}$ decodes to a VCSP assignment of exact cost $44$.
- **Strict blossom necessity:** The standard bipartite/2-matching LP relaxation of $\widetilde{H}$ (without Edmonds' odd-set cut constraints $\sum_{e \in \delta(B)} x_e \ge 1$) admits a half-integral fractional solution $x_e \in \{0, \frac{1}{2}, 1\}$ (putting $\frac{1}{2}$ on the $15$-edge subdivided outer $5$-cycle in each copy) of objective $-86 < -78$, a strict integrality gap of $8$. Adding two symmetric odd-$15$ blossom duals $z_{B_1} = z_{B_2} = 4$ closes the gap to zero, giving a pure-integer Edmonds primal-dual certificate $\sum_{v \in V(\widetilde{H})} y_v + z_{B_1} + z_{B_2} = -78 = w(\widetilde{M}^*)$.

---

## 8. Exact Machine Verification Summary

The self-contained pure-integer script [verify.py](verify.py) (strict import allowlist `{'__future__', 'ast', 'itertools', 'pathlib'}`, zero floating-point, division, modulo, or exponentiation operations) verifies every component of the proof under `.venv/bin/python -B -W error -u targets/cooper-jair3598-crossfree-size2-poly/verify.py`:

- **`SUITE0` (AST self-audit):** Confirms strict import allowlist and absence of float/complex literals, division/modulo/power operators, and dynamic-eval calls.
- **`SUITE1` (Gadget truth tables, Lemma 3):** Exhaustively checks all $6$ gadget types across $22$ cost triples (covering `NEQ`, `NAND`, `OR` including $c_2 < c_1$, `EQ`, `Convex` including $\Delta = 0$, and `Strictly Concave` $\Delta < 0$) $\times$ $7$ asymmetric/signed unary cost pairs $(h_u, h_v)$ = $616$ exact local truth-table states, plus simplicity and internal size counts.
- **`SUITE2` (Example 4.22 & 12 edge cases):** Verifies Cooper & Živný's Example 4.22 across $6$ non-convex/infeasible/duplicate cost profiles plus a full doubled-graph $\widetilde{H}$ bitmask DP check (`opt = 7`), together with $12$ explicit boundary/edge cases ($n = 0$, empty domain, overlapping $N = 3$ cross-free instances for $1, 2, 3$ variables, duplicate merging to `EQ` and $\infty$, same-variable size-$2$ pairs, empty sets, domain size $4$ with parallel variable pairs confirming zero parallel edges in $H$, and multi-step cascading propagation).
- **`SUITE3` (Deterministic random stress test):** Verifies $300/300$ deterministic random cross-free non-convex instances ($193$ finite, $107$ infeasible, $128$ full doubled-graph $\widetilde{H}$ bitmask DP checks, $194$ strictly concave pairs) against exhaustive VCSP brute force, verifying graph simplicity, size bounds, exact objective equality, and decoded assignment optimality.
- **`SUITE4` (Petersen graph primal-dual blossom certificate):** Verifies the $10$-variable, $3$-regular, domain-$3$, all-$6$-gadget Petersen instance against exhaustive $3^{10} = 59,049$ VCSP enumeration ($\mathrm{OPT} = 44$, $700$ feasible), verifies the optimal matching $\widetilde{M}^*$ ($w(\widetilde{M}^*) = -78$), verifies the scale-$1$ pure-integer Edmonds blossom dual ($2$ odd-$15$ blossoms, $z = 4$, dual objective $-78$), and verifies the half-integral $2$-matching certifying the strict LP integrality gap of $8$.
- **`SUITE5` (Negative/mutation controls):** Confirms all $4$ targeted mutations fail as expected (routing strictly concave through the convex gadget, making $w_e$ optional in non-monotone `OR`, making $p_e, q_e$ optional in `EQ`, and supplying overlapping size-$2$ sets when $N \ge 4$).

---

## References

- M. C. Cooper and S. Živný (2012), *Tractable Triangles and Cross-Free Convexity in Discrete Optimisation*, *Journal of Artificial Intelligence Research* **44**, pp. 455–490, `doi:10.1613/jair.3598`.
- J. Edmonds (1965), *Maximum Matching and a Polyhedron with $0,1$-Vertices*, *Journal of Research of the National Bureau of Standards* **69B**, pp. 125–130.
- H. N. Gabow (1990), *Data Structures for Weighted Matching and Nearest Common Ancestors with Linking*, *Proceedings of the 1st Annual ACM-SIAM Symposium on Discrete Algorithms (SODA '90)*, pp. 434–443 (full journal version: *Journal of the ACM* **65**(4), 2018).
- A. Schrijver (2003), *Combinatorial Optimization: Polyhedra and Efficiency*, Vol. 24 of *Algorithms and Combinatorics*, Springer (Chapters 25–26).
