# Proof: `Min-d-AC` and `Min-Ed-AC` with Multiplicity $\mu = 2$ Are $\mathsf{NP}$-Complete and $\mathsf{APX}$-Complete for All $d \ge 4$

This settles negatively the open problem posed by Jan Arpe and Bodo Manthey (*"Approximability of Minimum AND-Circuits"*, ECCC TR06-045 Rev. 1, Sections 1, 6.2, and 6.4; *SWAT* 2006; *Algorithmica* 2009): whereas $\text{Min-}3\text{-AC}$ restricted to multiplicity $\mu \le 2$ is solvable in polynomial time (`Match`, Corollary 4.7 of TR06-045), for **every fixed $d \ge 4$** both $\text{Min-E}d\text{-AC}$ and $\text{Min-}d\text{-AC}$ restricted to instances of maximum multiplicity $\mu = 2$ are **$\mathsf{NP}$-complete** and **$\mathsf{APX}$-complete**.

---

## 1. Preliminaries and Strict Combinatorial Characterization for $d = 4$

Recall from TR06-045 (Sections 2.1–2.2) that an instance $\mathcal{M} = \{M_1, \dots, M_k\}$ consists of distinct Boolean monomials identified with subsets $M_i \subseteq X$ of Boolean variables $X$. An **AND-circuit** $\mathcal{C}$ is a DAG with zero-indegree input gates $g_x$ ($\operatorname{val}(g_x) = x = \{x\}$) and indegree-2 computation gates $g \in G^*(\mathcal{C})$ with predecessors $g_1, g_2$ computing $\operatorname{val}(g) = \operatorname{val}(g_1) \cup \operatorname{val}(g_2)$. Its size is $\operatorname{size}(\mathcal{C}) = |G^*(\mathcal{C})|$. Its maximum multiplicity is
$$\operatorname{mult}(\mathcal{M}) = \max_{S \subseteq X,\, |S| \ge 2} |\{M \in \mathcal{M} \mid S \subseteq M\}|.$$
A computation gate $g$ is **strict** if $\operatorname{val}(g_1) \cap \operatorname{val}(g_2) = \emptyset$, and $\mathcal{C}$ is **strict** if all gates in $G^*(\mathcal{C})$ are strict.

### Lemma 1 (Strictness and Pair-Matching Equivalence for $\text{Min-E4-AC}$ with $|M_i \cap M_j| \le 2$)
Let $\mathcal{M} = \{M_1, \dots, M_k\}$ be any collection of distinct $4$-element monomials over $X$ satisfying:
1. $|M_i \cap M_j| \le 2$ for all $1 \le i < j \le k$, and
2. $\operatorname{mult}(\mathcal{M}) \le 2$.

Call a $2$-element subset $P \in \binom{X}{2}$ a **shared pair** if $\operatorname{mult}_{\mathcal{M}}(P) = 2$. Let $\mathcal{P}_{\text{sh}}(\mathcal{M})$ denote the set of all shared pairs. Call a subset $\mathcal{S} \subseteq \mathcal{P}_{\text{sh}}(\mathcal{M})$ **valid** if for every monomial $M \in \mathcal{M}$, the pairs in $\{P \in \mathcal{S} : P \subseteq M\}$ are pairwise disjoint. Then:
$$\operatorname{opt}_{\text{Min-AC}}(\mathcal{M}) = 3k - \max\{|\mathcal{S}| : \mathcal{S} \subseteq \mathcal{P}_{\text{sh}}(\mathcal{M}) \text{ is valid}\}.$$

**Proof.**
First, let $\mathcal{C}$ be any minimum-size AND-circuit computing $\mathcal{M}$. By minimality:
- $\mathcal{C}$ has no useless gates ($\operatorname{freq}_{\mathcal{M}}(g) = |\{M \in \mathcal{M} \mid g \in G(\mathcal{C}_M)\}| \ge 1$ for every $g \in G^*(\mathcal{C})$, where $\mathcal{C}_M$ is the minimal subcircuit computing $M$).
- Every $g \in G^*(\mathcal{C})$ satisfies $\operatorname{val}(g) \subseteq M$ for some $M \in \mathcal{M}$, so $1 \le |\operatorname{val}(g)| \le 4$. Moreover, no gate computes a singleton (else bypass it directly to its input gate $g_x$) and no gate $g = g_1 \wedge g_2$ has $\operatorname{val}(g_1) = \operatorname{val}(g)$ or $\operatorname{val}(g_2) = \operatorname{val}(g)$ (else bypass $g$ to $g_1$ or $g_2$).
- Also no two distinct gates $g \ne g'$ compute the same monomial $\operatorname{val}(g) = \operatorname{val}(g')$ (else redirect all outgoing wires of $g'$ to $g$ and delete $g'$).

**Strictification:** Suppose $\mathcal{C}$ contains a non-strict gate $g = g_1 \wedge g_2$ with $\operatorname{val}(g_1) \cap \operatorname{val}(g_2) \ne \emptyset$. Since $\operatorname{val}(g_1) \ne \operatorname{val}(g)$ and $\operatorname{val}(g_2) \ne \operatorname{val}(g)$, we cannot have $|\operatorname{val}(g)| = 2$ (two nonempty proper subsets of a 2-set cannot overlap without at least one equaling the whole 2-set, or both equaling the same singleton so $\operatorname{val}(g_1)=\operatorname{val}(g_2)$). If $|\operatorname{val}(g)| = 3$, at least one predecessor, say $g_1$, must have size $2$ (otherwise $|\operatorname{val}(g_1)| = |\operatorname{val}(g_2)| = 1$ with overlap forces size $1$), so $\operatorname{val}(g) \setminus \operatorname{val}(g_1) = \{z\}$ is a singleton. If $|\operatorname{val}(g)| = 4$, since $|\operatorname{val}(g_1)|, |\operatorname{val}(g_2)| \le 3$ and $|\operatorname{val}(g_1) \cap \operatorname{val}(g_2)| \ge 1$, the inclusion-exclusion identity $|\operatorname{val}(g_1)| + |\operatorname{val}(g_2)| = 4 + |\operatorname{val}(g_1) \cap \operatorname{val}(g_2)| \ge 5$ forces at least one predecessor, say $g_1$, to satisfy $|\operatorname{val}(g_1)| = 3$, so again $\operatorname{val}(g) \setminus \operatorname{val}(g_1) = \{z\}$ is a singleton. Replacing the incoming wire $(g_2, g)$ with $(g_z, g)$ preserves $\operatorname{val}(g)$ (and hence preserves $\operatorname{val}(h)$ for all gates $h$ in $\mathcal{C}$), strictly reduces the number of non-strict gates, and does not increase circuit size. Repeating until no non-strict gates remain (and removing any newly useless gates) yields a strict minimum-size circuit $\mathcal{C}$ with distinct values per gate and $2 \le |\operatorname{val}(g)| \le 4$ for all $g \in G^*(\mathcal{C})$.

**Counting gates:** In this strict circuit $\mathcal{C}$, consider any $M \in \mathcal{M}$ and its minimal subcircuit $\mathcal{C}_M$ rooted at $g_M$. By induction on $|\operatorname{val}(h)|$, for every strict gate $h = h_1 \wedge h_2$ with $|\operatorname{val}(h)| \ge 2$, the subcircuits $G^*(\mathcal{C}_{h_1})$ and $G^*(\mathcal{C}_{h_2})$ are disjoint: any gate $u \in G^*(\mathcal{C}_{h_1}) \cap G^*(\mathcal{C}_{h_2})$ would satisfy $\operatorname{val}(u) \subseteq \operatorname{val}(h_1) \cap \operatorname{val}(h_2) = \emptyset$, contradicting $|\operatorname{val}(u)| \ge 2$. Hence $\operatorname{size}(\mathcal{C}_M) \ge |M| - 1 = 3$ for every $M \in \mathcal{M}$. By Eq. (1) of TR06-045,
$$\sum_{g \in G^*(\mathcal{C})} \operatorname{freq}_{\mathcal{M}}(g) = \sum_{M \in \mathcal{M}} \operatorname{size}(\mathcal{C}_M) \ge 3k.$$
For any gate $g \in G^*(\mathcal{C})$:
- If $|\operatorname{val}(g)| \in \{3, 4\}$, then since $|M_i \cap M_j| \le 2$ for all $i \ne j$, $\operatorname{val}(g)$ can be a subset of at most one $M \in \mathcal{M}$, so $\operatorname{freq}_{\mathcal{M}}(g) = 1$.
- If $|\operatorname{val}(g)| = 2$, then $\operatorname{freq}_{\mathcal{M}}(g) \le \operatorname{mult}_{\mathcal{M}}(\operatorname{val}(g)) \le 2$.

Let $\mathcal{S} = \{\operatorname{val}(g) : g \in G^*(\mathcal{C}),\, \operatorname{freq}_{\mathcal{M}}(g) = 2\} \subseteq \mathcal{P}_{\text{sh}}(\mathcal{M})$. Because distinct gates compute distinct values,
$$\operatorname{size}(\mathcal{C}) = \sum_{g \in G^*(\mathcal{C})} \operatorname{freq}_{\mathcal{M}}(g) - \sum_{g \in G^*(\mathcal{C})} (\operatorname{freq}_{\mathcal{M}}(g) - 1) \ge 3k - |\mathcal{S}|.$$
To verify that $\mathcal{S}$ is valid, fix any $M \in \mathcal{M}$ and suppose two distinct pairs $P_1, P_2 \in \mathcal{S}$ satisfy $P_1, P_2 \subseteq M$. The gates $g_{P_1}, g_{P_2} \in G^*(\mathcal{C}_M)$ both lie below $g_M$ in $\mathcal{C}_M$, so following directed paths from $g_{P_1}$ and $g_{P_2}$ to $g_M$, there must exist a gate $h = h_1 \wedge h_2 \in G^*(\mathcal{C}_M)$ where $g_{P_1} \in G^*(\mathcal{C}_{h_1})$ and $g_{P_2} \in G^*(\mathcal{C}_{h_2})$ (neither $g_{P_1}$ nor $g_{P_2}$ can be an ancestor of the other since $|P_1| = |P_2| = 2$ and all gate sizes strictly increase along edges). Since $h$ is strict, $P_1 \cap P_2 \subseteq \operatorname{val}(h_1) \cap \operatorname{val}(h_2) = \emptyset$. Thus $\mathcal{S}$ is valid, giving $\operatorname{opt}_{\text{Min-AC}}(\mathcal{M}) \ge 3k - \max |\mathcal{S}|$.

Conversely, given any valid $\mathcal{S} \subseteq \mathcal{P}_{\text{sh}}(\mathcal{M})$, construct one gate $g_P$ for each $P \in \mathcal{S}$ ($|\mathcal{S}|$ gates). For each $M \in \mathcal{M}$, let $\mathcal{S}_M = \{P \in \mathcal{S} : P \subseteq M\}$. Since the pairs in $\mathcal{S}_M$ are pairwise disjoint and $|M| = 4$, we have $|\mathcal{S}_M| \in \{0, 1, 2\}$:
- If $\mathcal{S}_M = \{P_1, P_2\}$, build $1$ gate $g_M = g_{P_1} \wedge g_{P_2}$.
- If $\mathcal{S}_M = \{P\}$ and $M \setminus P = \{c, d\}$, build $2$ gates $h = g_P \wedge g_c$ and $g_M = h \wedge g_d$.
- If $\mathcal{S}_M = \emptyset$, build $3$ gates to compute $M$.

The total number of gates is $|\mathcal{S}| + \sum_{M \in \mathcal{M}} (3 - |\mathcal{S}_M|) = |\mathcal{S}| + 3k - \sum_{P \in \mathcal{S}} \operatorname{mult}_{\mathcal{M}}(P) = 3k - |\mathcal{S}|$. $\square$

---

## 2. Polynomial-Time Reduction from $\text{Min-}3\text{-VC}$ to $\text{Min-E4-AC}$ ($\mu = 2$)

Let $G = (V, E)$ be any simple undirected graph of maximum degree $\Delta(G) \le 3$, with $n = |V|$ vertices and $m = |E|$ edges. Let $\tau(G)$ denote the minimum vertex cover size of $G$.

### 2.1 Construction of $\mathcal{M}_G$
1. **Vertex Gadget $V_u$ (for each $u \in V$):**
   Introduce $10$ cycle variables $a_{u,0}, \dots, a_{u,4}, b_{u,0}, \dots, b_{u,4}$ and $8$ dummy variables $z_{u,0,0}, z_{u,0,1}, \dots, z_{u,3,0}, z_{u,3,1}$. Add:
   - $5$ **cycle monomials** ($i \in \{0,1,2,3,4\}$, indices modulo $5$):
     $$M_{u,i} = \{a_{u,i-1}, b_{u,i-1}, a_{u,i}, b_{u,i}\},$$
   - $4$ **dummy monomials** ($i \in \{0,1,2,3\}$):
     $$D_{u,i} = \{a_{u,(i-1)\bmod 5}, a_{u,i}, z_{u,i,0}, z_{u,i,1}\}.$$
   Define the $5$ **cycle pairs** $T_{u,i} = \{a_{u,i}, b_{u,i}\}$ ($i=0..4$), the $4$ **dummy pairs** $Q_{u,i} = \{a_{u,(i-1)\bmod 5}, a_{u,i}\}$ ($i=0..3$), and the $6$ **edge-port pairs** (ordered $s = 0,\dots,5$) together with their designated **anchor variables** $\pi(P_{u,s})$:
   - $P_{u,0} = \{b_{u,4}, b_{u,0}\} \subseteq M_{u,0}$, anchor $\pi(P_{u,0}) = b_{u,4}$;
   - $P_{u,1} = \{b_{u,0}, b_{u,1}\} \subseteq M_{u,1}$, anchor $\pi(P_{u,1}) = b_{u,0}$;
   - $P_{u,2} = \{b_{u,1}, b_{u,2}\} \subseteq M_{u,2}$, anchor $\pi(P_{u,2}) = b_{u,1}$;
   - $P_{u,3} = \{b_{u,2}, b_{u,3}\} \subseteq M_{u,3}$, anchor $\pi(P_{u,3}) = b_{u,2}$;
   - $P_{u,4} = \{a_{u,3}, a_{u,4}\} \subseteq M_{u,4}$, anchor $\pi(P_{u,4}) = a_{u,3}$;
   - $P_{u,5} = \{b_{u,3}, b_{u,4}\} \subseteq M_{u,4}$, anchor $\pi(P_{u,5}) = b_{u,3}$.

   Note that all $6$ anchor variables $\{b_{u,4}, b_{u,0}, b_{u,1}, b_{u,2}, a_{u,3}, b_{u,3}\}$ are pairwise distinct, and $P_{u,4} \cap P_{u,5} = \emptyset$ inside $M_{u,4}$.

2. **Edge Gadgets $G_{e,1}, G_{e,2}$ (for each edge $e = \{u,v\} \in E$):**
   Since $\deg_G(u) \le 3$, $u$ is assigned two distinct slots $P_{u, s_1}, P_{u, s_2}$ per incident edge ($2\deg_G(u) \le 6$ slots total). For each $r \in \{1, 2\}$, let $P_{u,s} = \{\alpha, \alpha'\}$ with anchor $\alpha = \pi(P_{u,s})$ and $P_{v,t} = \{\beta, \beta'\}$ with anchor $\beta = \pi(P_{v,t})$ be the slots allocated to $(e, r)$. Introduce $4$ fresh local variables $w_{e,r,1}, w_{e,r,2}, w_{e,r,3}, w_{e,r,4}$ and add $3$ monomials:
   $$E_{e,r,0} = \{\alpha, \alpha', w_{e,r,1}, w_{e,r,2}\}, \qquad E_{e,r,1} = \{\beta, \beta', w_{e,r,1}, w_{e,r,3}\}, \qquad E_{e,r,2} = \{\alpha, \beta, w_{e,r,1}, w_{e,r,4}\}.$$
   Let $A_{e,r} = \{\alpha, w_{e,r,1}\}$ and $B_{e,r} = \{\beta, w_{e,r,1}\}$.

In total, $\mathcal{M}_G$ contains $k = 9n + 6m$ monomials, each of degree $4$, and is built in $O(n+m)$ time.

### Lemma 2 (Multiplicity and Pairwise Intersection)
$\mathcal{M}_G$ satisfies $|M \cap M'| \le 2$ for all distinct $M, M' \in \mathcal{M}_G$ and $\operatorname{mult}(\mathcal{M}_G) = 2$ (provided $n \ge 1$). The exact set $\mathcal{P}_{\text{sh}}(\mathcal{M}_G)$ of shared pairs consists exclusively of:
- $T_{u,i}$ ($i=0..4$, shared by $M_{u,i}, M_{u,(i+1)\bmod 5}$),
- $Q_{u,i}$ ($i=0..3$, shared by $M_{u,i}, D_{u,i}$; note $Q_{u,4} = P_{u,4}$ is not in any dummy $D_{u,j}$ since $j \in \{0..3\}$),
- Allocated edge-port pairs $P_{u,s}$ (shared by one $M_{u,i}$ and one $E_{e,r,0}$ or $E_{e,r,1}$),
- Internal edge-gadget pairs $A_{e,r}$ (shared by $E_{e,r,0}, E_{e,r,2}$) and $B_{e,r}$ (shared by $E_{e,r,1}, E_{e,r,2}$).

**Proof.**
Variables $z_{u,i,*}$ occur only in $D_{u,i}$; variables $w_{e,r,2}, w_{e,r,3}, w_{e,r,4}$ occur only in $E_{e,r,0}, E_{e,r,1}, E_{e,r,2}$ respectively; $w_{e,r,1}$ occurs only in $G_{e,r}$. Two distinct vertex gadgets $V_u, V_v$ ($u \ne v$) are variable-disjoint. Within $V_u$, $M_{u,i} \cap M_{u,j}$ has size $2$ iff $j \equiv i \pm 1 \pmod 5$ (giving $T_{u,i}$ or $T_{u,i-1}$) and $0$ otherwise; $M_{u,i} \cap D_{u,j}$ has size $2$ iff $j = i$ (giving $Q_{u,i}$) and at most $1$ otherwise; $D_{u,i} \cap D_{u,j}$ has size at most $1$ for $i \ne j$. Note carefully that $P_{u,4} = \{a_{u,3}, a_{u,4}\} \subseteq M_{u,4}$ occurs in $V_u$ only in $M_{u,4}$ because $D_{u,4}$ does not exist. Each allocated edge-port $P_{u,s}$ is assigned to a unique $(e, r)$, so its partner monomial $E_{e,r,0/1}$ shares $P_{u,s}$ with that unique $M_{u,i}$ and shares at most $1$ variable with any other monomial of $V_u$ or any other $G_{e',r'}$ (moreover, $E_{e,r,2}$ shares only $\{\alpha, w_{e,r,1}\}$ with $E_{e,r,0}$, $\{\beta, w_{e,r,1}\}$ with $E_{e,r,1}$, and at most one endpoint variable $\alpha$ or $\beta$ with any $V_u, V_v$ monomial; also the mixed pair $\{\alpha, \beta\} \subseteq E_{e,r,2}$ appears nowhere else because the $6$ anchors $\pi(P_{u,s})$ at each vertex are distinct, so the pair $(u\text{-slot}, v\text{-slot})$ is unique to $(e, r)$). All pairs in $M_{u,i}$ with one variable in $T_{u,i-1}$ and one in $T_{u,i}$ other than $Q_{u,i}$ and $P_{u,s}$ occur only in $M_{u,i}$. Thus $|M \cap M'| \le 2$ for all $M \ne M'$ and every pair has multiplicity at most $2$. $\square$

### Lemma 3 (Vertex-Gadget Dominance and Exact Equivalence)
$$\max\{|\mathcal{S}| : \mathcal{S} \subseteq \mathcal{P}_{\text{sh}}(\mathcal{M}_G) \text{ is valid}\} = 5n + 4m - \tau(G),$$
and consequently
$$\operatorname{opt}_{\text{Min-AC}}(\mathcal{M}_G) = 3k - (5n + 4m - \tau(G)) = 22n + 14m + \tau(G).$$

**Proof.**
**Upper bound on $\operatorname{opt}_{\text{Min-AC}}$ ($\max |\mathcal{S}| \ge 5n + 4m - \tau(G)$):** Let $C \subseteq V$ be a minimum vertex cover of $G$ of size $|C| = \tau(G)$. Build $\mathcal{S}$ as follows:
- For each $u \notin C$: include all $5$ cycle pairs $T_{u,0}, \dots, T_{u,4}$ in $\mathcal{S}$ (`+5` each) and no $Q_{u,i}$ or $P_{u,s}$. Inside each $M_{u,i}$, only $\{T_{u,i-1}, T_{u,i}\}$ are selected, which are disjoint.
- For each $u \in C$: include all $4$ dummy pairs $Q_{u,0}, \dots, Q_{u,3}$ (`+4` each). Leave all $6$ edge-port slots $P_{u,0..5}$ available (we may include any subset of them since for $i \in \{0..3\}$, $Q_{u,i} \cap P_{u,i} = \{a_{u,i-1}, a_{u,i}\} \cap \{b_{u,i-1}, b_{u,i}\} = \emptyset$, and in $M_{u,4}$, $P_{u,4} \cap P_{u,5} = \{a_{u,3}, a_{u,4}\} \cap \{b_{u,3}, b_{u,4}\} = \emptyset$).
- For each $e = \{u, v\} \in E$ and $r \in \{1, 2\}$: at least one endpoint lies in $C$. If $u \in C$, include $u$'s port $P_{u,s}$ and $B_{e,r}$ (`+2`); otherwise $v \in C$, so include $v$'s port $P_{v,t}$ and $A_{e,r}$ (`+2`). In $G_{e,r}$, $E_{e,r,0}$ uses at most one pair ($P_{u,s}$ or $A_{e,r}$), $E_{e,r,1}$ uses at most one pair ($B_{e,r}$ or $P_{v,t}$), and $E_{e,r,2}$ uses one pair ($B_{e,r}$ or $A_{e,r}$), so all monomials remain valid.

This gives a valid set $\mathcal{S}$ of size $5(n - |C|) + 4|C| + 2 \cdot (2m) = 5n + 4m - \tau(G)$.

**Lower bound on $\operatorname{opt}_{\text{Min-AC}}$ ($\max |\mathcal{S}| \le 5n + 4m - \tau(G)$):** Let $\mathcal{S} \subseteq \mathcal{P}_{\text{sh}}(\mathcal{M}_G)$ be any valid set. Partition $\mathcal{S}$ into:
- $\mathcal{S}_u^{\text{int}} = \mathcal{S} \cap (\{T_{u,0..4}\} \cup \{Q_{u,0..3}\})$ for each $u \in V$,
- Edge-gadget contributions $c_{e,r} = x_{e,r} + y_{e,r} + g_{e,r}$ for each $e = \{u,v\} \in E$ and $r \in \{1, 2\}$, where $x_{e,r} = \mathbf{1}[P_{u,s} \in \mathcal{S}]$, $y_{e,r} = \mathbf{1}[P_{v,t} \in \mathcal{S}]$, and $g_{e,r} = |\mathcal{S} \cap \{A_{e,r}, B_{e,r}\}|$.

Let $C = \{u \in V : \exists \text{ allocated } s \text{ with } P_{u,s} \in \mathcal{S}\}$, and let $U(C) = \{e = \{u,v\} \in E : u \notin C \text{ and } v \notin C\}$ be the edges uncovered by $C$.

1. *Edge gadget bound:* In $E_{e,r,2}$, $A_{e,r} \cap B_{e,r} = \{w_{e,r,1}\} \ne \emptyset$, so $g_{e,r} \le 1$. In $E_{e,r,0}$, $P_{u,s} \cap A_{e,r} = \{\alpha\} \ne \emptyset$, so $x_{e,r} = 1 \implies A_{e,r} \notin \mathcal{S}$. In $E_{e,r,1}$, $P_{v,t} \cap B_{e,r} = \{\beta\} \ne \emptyset$, so $y_{e,r} = 1 \implies B_{e,r} \notin \mathcal{S}$. Hence:
   - If $x_{e,r} = y_{e,r} = 0$, $c_{e,r} = g_{e,r} \le 1$.
   - If $x_{e,r} = y_{e,r} = 1$, $g_{e,r} = 0$, so $c_{e,r} = 2$.
   - If $x_{e,r} + y_{e,r} = 1$, $c_{e,r} = 1 + g_{e,r} \le 2$.
   Thus $c_{e,r} \le 1$ whenever $e \in U(C)$ (since then $x_{e,r} = y_{e,r} = 0$), and $c_{e,r} \le 2$ in all cases.

2. *Vertex gadget dominance bound:* Fix $u \in V$ and let $t_u = |\mathcal{S}_u^{\text{int}} \cap \{T_{u,0..4}\}|$.
   - If $t_u = 5$, every $M_{u,i}$ ($i=0..4$) has all $4$ of its variables covered by $T_{u,i-1}$ and $T_{u,i}$, forcing every $Q_{u,i} \notin \mathcal{S}$ and every $P_{u,s} \notin \mathcal{S}$. Thus $|\mathcal{S}_u^{\text{int}}| = 5$ and $u \notin C$.
   - If $t_u = 0$, $|\mathcal{S}_u^{\text{int}}| \le |\{Q_{u,0..3}\}| = 4$.
   - If $1 \le t_u \le 4$, the chosen cycle edges in $\mathcal{S}_u^{\text{int}} \cap \{T_{u,0..4}\}$ form $c \ge 1$ maximal non-empty paths in the $5$-cycle of lengths $L_1, \dots, L_c$ with $\sum_{j=1}^c L_j = t_u$. A path of length $L_j$ covers $L_j + 1$ vertices of $\{M_{u,0}, \dots, M_{u,4}\}$, so at least $t_u + c$ of the five cycle monomials are touched by a chosen $T_{u,*}$. At most one of these can be $M_{u,4}$, so at least $t_u + c - 1$ of $\{M_{u,0}, M_{u,1}, M_{u,2}, M_{u,3}\}$ are touched by a chosen $T_{u,*}$, blocking their respective dummy pairs $Q_{u,i}$ ($i \in \{0..3\}$). Hence at most $4 - (t_u + c - 1) = 5 - t_u - c$ dummy pairs can belong to $\mathcal{S}_u^{\text{int}}$, giving
     $$|\mathcal{S}_u^{\text{int}}| \le t_u + (5 - t_u - c) = 5 - c \le 4.$$
   Consequently, $|\mathcal{S}_u^{\text{int}}| \le 5$ if $u \notin C$, and $|\mathcal{S}_u^{\text{int}}| \le 4$ if $u \in C$ (since $u \in C \implies t_u \ne 5$).

Summing over all $u \in V$ and $(e,r) \in E \times \{1,2\}$:
$$|\mathcal{S}| = \sum_{u \in V} |\mathcal{S}_u^{\text{int}}| + \sum_{e \in E} \sum_{r=1}^2 c_{e,r} \le 5(n - |C|) + 4|C| + 4(m - |U(C)|) + 2|U(C)| = 5n + 4m - (|C| + 2|U(C)|).$$
Adding one endpoint from each uncovered edge $e \in U(C)$ to $C$ produces a valid vertex cover $C'$ of $G$ of size $|C'| \le |C| + |U(C)| \le |C| + 2|U(C)|$. Hence $\tau(G) \le |C| + 2|U(C)|$, and therefore
$$|\mathcal{S}| \le 5n + 4m - \tau(G).$$
Combining both directions and Lemma 1 gives $\operatorname{opt}_{\text{Min-AC}}(\mathcal{M}_G) = 3k - (5n + 4m - \tau(G)) = 22n + 14m + \tau(G)$. $\square$

---

## 3. Extension to All Fixed $d \ge 4$ ($\text{Min-E}d\text{-AC}$ and $\text{Min-}d\text{-AC}$ with $\mu = 2$)

### Lemma 4 (Degree-$d$ Padding Invariance for $d \ge 5$)
Fix any integer $d \ge 5$. From $\mathcal{M}_G = \{M_1, \dots, M_k\}$, define $\mathcal{M}_G^{(d)} = \{M_i^{(d)} : 1 \le i \le k\}$ where $M_i^{(d)} = M_i \cup P_i$ and $P_i = \{p_{i,1}, \dots, p_{i, d-4}\}$ consists of $d - 4$ fresh private variables per monomial. Then every monomial in $\mathcal{M}_G^{(d)}$ has degree $d$, $\operatorname{mult}(\mathcal{M}_G^{(d)}) = 2$, and
$$\operatorname{opt}_{\text{Min-AC}}(\mathcal{M}_G^{(d)}) = \operatorname{opt}_{\text{Min-AC}}(\mathcal{M}_G) + (d - 4)k = (22 + 9(d-4))n + (14 + 6(d-4))m + \tau(G).$$

**Proof.**
Any pair containing a private variable $p_{i,j}$ appears in at most one monomial ($M_i^{(d)}$), so $\operatorname{mult}(\mathcal{M}_G^{(d)}) = \operatorname{mult}(\mathcal{M}_G) = 2$. For the upper bound, appending a chain of $d-4$ binary AND gates for $P_i$ onto each output gate $g_{M_i}$ of an optimal circuit for $\mathcal{M}_G$ yields a circuit for $\mathcal{M}_G^{(d)}$ of size $\operatorname{opt}_{\text{Min-AC}}(\mathcal{M}_G) + (d - 4)k$.

For the lower bound, let $\mathcal{C}$ be any minimal (not necessarily strict) AND-circuit computing $\mathcal{M}_G^{(d)}$. Apply Arpe–Manthey's Procedure `Reduce` (TR06-045, Fig. 9, p. 15) sequentially to each of the $(d-4)k$ private variables $p \in P_{\text{priv}} = \bigcup_{i=1}^k P_i$ as secondary variables, maintaining as invariant that every current target monomial $M_i^{\text{cur}}$ still contains the $4$-element core $M_i$ (so $|M_i^{\text{cur}}| \ge 4$) and no useless or identity/duplicate-input gates exist:
- Prior to processing $p \in P_i$, $g_p$ cannot itself be a target output gate (since $1 < 4$), so $g_p$ has at least one successor gate $g$.
- For each successor $g$ of $g_p$ with predecessors $g_p$ and $g'$ (note $g' \ne g_p$ by minimality), $\operatorname{val}(g') = \operatorname{val}(g) \setminus \{p\}$ (if $p \in \operatorname{val}(g')$ then $\operatorname{val}(g') = \operatorname{val}(g)$ and bypassing $g$ to $g'$ strictly saves a gate).
- Redirecting every outgoing wire $(g, g'')$ to $(g', g'')$ (and noting that if $g$ was computing a current target $M_i^{\text{cur}}$, then $g'$ now computes $M_i^{\text{cur}} \setminus \{p\}$) deletes $g$ from $\mathcal{C}$ while preserving correctness for all remaining target monomials with $p$ removed. (Notice also that no earlier deletion of a private variable $q \in P_{\text{priv}}$ can leave $g_p$ without successors, because any deleted gate $h$ with predecessors $(g_q, g_p)$ has $|\operatorname{val}(h)| = 2 < 4$, so $h$ cannot be a target output gate and hence had at least one outgoing wire $(h, h'')$ redirected to $(g_p, h'')$.)
Each of the $(d - 4)k$ private variables deletes at least one gate, leaving an AND-circuit computing $\mathcal{M}_G$ of size at most $\operatorname{size}(\mathcal{C}) - (d - 4)k$. Thus $\operatorname{opt}_{\text{Min-AC}}(\mathcal{M}_G^{(d)}) \ge \operatorname{opt}_{\text{Min-AC}}(\mathcal{M}_G) + (d - 4)k$. $\square$

---

## 4. Main Theorem ($\mathsf{NP}$-Completeness and $\mathsf{APX}$-Completeness)

**Theorem.** For every fixed integer $d \ge 4$, both $\text{Min-E}d\text{-AC}$ and $\text{Min-}d\text{-AC}$ restricted to instances of maximum multiplicity $\mu \le 2$ are $\mathsf{NP}$-complete and $\mathsf{APX}$-complete. Specifically, unless $\mathsf{P} = \mathsf{NP}$:
- For $d = 4$ and $\mu = 2$, $\text{Min-E4-AC}$ (and $\text{Min-4-AC}$) cannot be approximated in polynomial time within any factor strictly smaller than $\frac{24751}{24746} > 1.000202$.
- For any fixed $d \ge 5$ and $\mu = 2$, $\text{Min-E}d\text{-AC}$ cannot be approximated within $1 + \frac{5}{564(43 + 18(d-4)) + 494}$.

**Proof.**
Membership in $\mathsf{NP}$ (and $\mathsf{APX}$ via Theorem 6.3/6.4 of TR06-045) is immediate: an AND-circuit of size at most $B$ can be verified in polynomial time. For hardness, $\text{Min-}3\text{-VC}$ is $\mathsf{NP}$-complete (Garey–Johnson–Stockmeyer 1976) and by Chlebík–Chlebíková 2006 (stated as Theorem 3.5 in TR06-045, p. 6), for every sufficiently small $\epsilon > 0$, it is $\mathsf{NP}$-hard given a graph $G$ of maximum degree at most $3$ with $n$ vertices ($m \le \frac{3}{2}n$ edges) to distinguish whether $\tau(G) \le \left(\frac{494}{564} + \epsilon\right)n$ or $\tau(G) \ge \left(\frac{499}{564} - \epsilon\right)n$. Applying the polynomial-time reduction $G \mapsto \mathcal{M}_G^{(d)}$ ($d \ge 4$) gives $\operatorname{mult}(\mathcal{M}_G^{(d)}) = 2$ and
$$\operatorname{opt}_{\text{Min-AC}}(\mathcal{M}_G^{(d)}) = (22 + 9(d-4))n + (14 + 6(d-4))m + \tau(G).$$
Taking the ratio between YES and NO instances and noting that $\frac{X + 499}{X + 494} = 1 + \frac{5}{X + 494}$ is minimized when $m/n$ is maximized at $m = \frac{3}{2}n$ (where $22 + 14\cdot \frac{3}{2} = 43$ and $9 + 6\cdot \frac{3}{2} = 18$), it is $\mathsf{NP}$-hard to approximate $\text{Min-E}d\text{-AC}$ ($\mu = 2$) within any ratio below
$$1 + \frac{5}{564(43 + 18(d-4)) + 494},$$
which equals $\frac{24751}{24746}$ for $d = 4$. Since $\text{Min-E}d\text{-AC}$ is a subproblem of $\text{Min-}d\text{-AC}$ (and $\text{Min-4-AC}$ instances are valid $\text{Min-}d\text{-AC}$ instances for all $d \ge 4$), $\text{Min-}d\text{-AC}$ with $\mu = 2$ is also $\mathsf{NP}$-complete and $\mathsf{APX}$-complete for all $d \ge 4$. $\square$
