# NP-Completeness and APX-Hardness of Unweighted $\mathrm{SCSS}_4$

- **Target:** [TARGET.md](TARGET.md) — S. Khuller, B. Raghavachari, and N. Young, *"Approximating the Minimum Equivalent Digraph"*, *SIAM J. Comput.* **24**(4):859–872 (1995), §7 Theorems 7.1–7.3 (`doi:10.1137/s0097539793256685`, `arXiv:cs/0205040v1`); paired with S. Khuller, B. Raghavachari, and N. Young, *"On strongly connected digraphs with bounded cycle length"*, *Discrete Appl. Math.* **69**(3):281–289 (1996) (`doi:10.1016/0166-218x(95)00105-z`, `arXiv:cs/0205011`, `DAM.tex` L160–212).
- **Answer:** **Unweighted (and undirected 2-connected) $\mathrm{SCSS}_4$ is NP-complete and APX-hard** (admits no PTAS unless $\mathsf{P} = \mathsf{NP}$).
- **Scope and disclaimer:** Complete, self-contained, purely analytic elementary proof (no computer casework required). No claim of `MAX SNP`-hardness via an L-reduction is made (Theorem 2 proves APX-hardness / no PTAS via a gap-preserving reduction from `GAP-3SAT(B)`), and no unproved `SCSS_4 in P` subclass theorems are claimed here. **Not** externally peer-reviewed, **not** published, and **not** formalized in Lean 4.

---

## 1. Problem Definition and Main Theorems

For any integer $c \ge 2$, an instance of (unweighted) **$\mathrm{SCSS}_c$** consists of:
- a strongly connected simple digraph $G = (V, E)$ (no self-loops and no parallel arcs; directed 2-cycles $(u, v), (v, u)$ are permitted, as in Khuller–Raghavachari–Young 1995/1996 `DAM.tex` L160–212) such that every simple directed cycle in $G$ has length at most $c$; and
- (decision version) an integer $K \ge 1$.

The objective is to find a strongly connected spanning subgraph $(V, H)$ ($H \subseteq E$) of minimum cardinality $|H|$ (decision: whether $|H| \le K$). Let $\mathrm{OPT}(G)$ denote this minimum cardinality. Clearly the decision problem belongs to $\mathsf{NP}$ (given $H \subseteq E$, verifying $|H| \le K$ and strong connectivity takes $O(|V| + |E|)$ time via two breadth-first searches).

- **Theorem 1 (NP-Completeness).** *Deciding $\mathrm{OPT}(G) \le K$ for strongly connected, undirected 2-connected, simple unweighted digraphs $G$ of maximum simple directed cycle length $\le 4$ is NP-complete.*
- **Theorem 2 (APX-Hardness).** *There exists a universal constant $\delta > 0$ such that approximating $\mathrm{OPT}(G)$ within factor $1 + \delta$ on strongly connected, undirected 2-connected, simple unweighted $\mathrm{SCSS}_4$ digraphs is NP-hard. In particular, unweighted $\mathrm{SCSS}_4$ admits no PTAS unless $\mathsf{P} = \mathsf{NP}$.*

*(Context on the $\mathrm{SCSS}_c$ dichotomy: $c \le 3$ is in $\mathsf{P}$ via Minimum Bipartite Edge Cover [Khuller–Raghavachari–Young 1995 §7 Thm. 7.1; 1996, `DAM.tex` L169–176]; $c = 4$ is NP-complete and APX-hard by Theorems 1–2; and $c \ge 5$ is NP-complete [KRY 1995 §7 Thm. 7.2] and `MAX SNP`-hard [KRY 1995 §7 Thm. 7.3 for $c = 17$, via Vertex Cover of maximum degree $7$; Berman–DasGupta–Karpinski 2009, `doi:10.1007/978-3-642-03367-4_7` / `arXiv:0809.0188v1`, for $c = 5$].)*

---

## 2. Step 1: Reduction `3-SAT -> (<=2 pos, =1 neg)-SAT`

Define **`(<=2, 1)-SAT`** to be CNF satisfiability in which every clause is nonempty with pairwise distinct variables, and every variable occurs **once or twice positively** and **exactly once negatively**. For any CNF formula $\Psi$, let $B(\Psi)$ be its bipartite variable-clause incidence graph, and let $u(\Psi)$ denote the minimum number of clauses falsified by any truth assignment to $\Psi$.

**Lemma 1 (Occurrence-Splitting Ring Reduction).** *Given any 3-CNF formula $\Phi$ with $n_0$ variables and $m_0 \ge 1$ nonempty clauses (each clause having $\le 3$ distinct variables, and every variable occurring at least once in $\Phi$), one can construct in $O(n_0 + m_0)$ time a `(<=2, 1)-SAT` formula $\Phi'$ with $N \le 6 m_0$ variables and $M \le 7 m_0$ clauses such that:*
1. *$\Phi'$ is satisfiable if and only if $\Phi$ is satisfiable.*
2. *Every variable of $\Phi'$ occurs in $\{1, 2\}$ positive literals and exactly $1$ negative literal, and every clause of $\Phi'$ is nonempty with $\le 3$ distinct variables.*
3. *If $B(\Phi)$ is connected, then $B(\Phi')$ is connected.*
4. *If every variable of $\Phi$ occurs at most $B \ge 1$ times in $\Phi$, then $u(\Phi') \ge u(\Phi) / B$.*

*Proof.* For each variable $x$ of $\Phi$, let $p_x$ and $q_x$ be its numbers of positive and negative occurrences ($p_x + q_x \ge 1$), and set $k_x := \max(p_x, q_x) \ge 1$. Introduce $2 k_x$ fresh Boolean variables $u_{x,0}, \dots, u_{x,k_x-1}$ and $v_{x,0}, \dots, v_{x,k_x-1}$, and add the $2 k_x$ ring 2-clauses (indices modulo $k_x$):
$$(u_{x,t} \lor v_{x,t}) \quad\text{and}\quad (\neg v_{x,t} \lor \neg u_{x,t+1}) \qquad (t = 0, \dots, k_x - 1).$$
In the original clauses of $\Phi$, replace the $p_x$ occurrences of $x$ by $+u_{x,0}, \dots, +u_{x,p_x-1}$ and the $q_x$ occurrences of $\neg x$ by $+v_{x,0}, \dots, +v_{x,q_x-1}$ (all positive literals).

- **Size and occurrence counts:** Because $k_x \le p_x + q_x$ and $\sum_x (p_x + q_x) \le 3 m_0$, we obtain $N = \sum_x 2 k_x \le 6 m_0$ and $M = m_0 + N \le 7 m_0$. In the ring clauses, every $u_{x,t}$ and $v_{x,t}$ occurs once positively and once negatively; in the replaced original clauses, each occurs at most once positively and zero times negatively. Hence every variable of $\Phi'$ has $1$ or $2$ positive occurrences and exactly $1$ negative occurrence. Even when $k_x = 1$, $u_{x,0}$ and $v_{x,0}$ are distinct variables, so both ring clauses $(u_{x,0} \lor v_{x,0})$ and $(\neg v_{x,0} \lor \neg u_{x,0})$ pair distinct variables; likewise, replaced original clauses inherit distinctness of variables.
- **Ring semantics:** Fix $x$, and suppose an assignment $\tau'$ satisfies all $2 k_x$ ring clauses of $x$. If $\tau'(u_{x,0}) = 0$, then $(u_{x,0} \lor v_{x,0})$ forces $\tau'(v_{x,0}) = 1$, then $(\neg v_{x,0} \lor \neg u_{x,1})$ forces $\tau'(u_{x,1}) = 0$, and inductively $\tau'(u_{x,t}) = 0, \tau'(v_{x,t}) = 1$ for all $t$ (including $k_x = 1$). If $\tau'(u_{x,0}) = 1$, tracing backward via $(\neg v_{x,t-1} \lor \neg u_{x,t})$ and $(u_{x,t-1} \lor v_{x,t-1})$ forces $\tau'(u_{x,t}) = 1, \tau'(v_{x,t}) = 0$ for all $t$. Conversely, both constant assignments $(\mathbf{1}, \mathbf{0})$ and $(\mathbf{0}, \mathbf{1})$ satisfy all $2 k_x$ ring clauses. Since a replaced original clause evaluates to the same value under $\tau'$ as the original clause under $\tau(x) := \tau'(u_{x,0})$, $\Phi'$ is satisfiable iff $\Phi$ is satisfiable.
- **Connectivity:** For each $x$, the ring clauses form a single cycle connecting all $u_{x,t}, v_{x,t}$ in $B(\Phi')$; contracting each ring yields $B(\Phi)$, so $B(\Phi)$ connected implies $B(\Phi')$ connected.
- **Gap preservation:** Take any assignment $\tau'$ to $\Phi'$ falsifying $u' = u(\Phi')$ clauses, consisting of $u'_{\mathrm{orig}}$ replaced original clauses and $u' - u'_{\mathrm{orig}}$ ring clauses. Let $r$ be the number of original variables $x$ whose ring contains at least one falsified clause; because the rings are pairwise disjoint and disjoint from the original clauses, $u' \ge u'_{\mathrm{orig}} + r$. Define $\tau(x) := \tau'(u_{x,0})$ if all ring clauses of $x$ are satisfied by $\tau'$, and $\tau(x) := 0$ otherwise. Any clause of $\Phi$ falsified by $\tau$ either corresponds to one of the $u'_{\mathrm{orig}}$ replaced original clauses already falsified by $\tau'$, or contains at least one of the $r$ ring-violated variables (at most $B$ clauses per such variable). Thus
  $$u(\Phi) \le u'_{\mathrm{orig}} + B r \le B(u'_{\mathrm{orig}} + r) \le B u'. \qquad \square$$

---

## 3. Step 2: The 10-Vertex Unweighted $\mathrm{SCSS}_4$ `NOR`-Splitter Gadget $H_0$

### 3.1 Definition of $H_0$ and Construction of $G_{\Phi'}$

Define the 10-vertex, 18-arc simple digraph $H_0 = (\{0, 1, \dots, 9\}, E_0)$ with root $0$, internal vertices $V_{\mathrm{int}} = \{1, \dots, 9\}$, and arc set
$$E_0 := \bigl\{\, (1,0),\; (2,1),\; (1,4),(4,1),(3,4),(4,3),\; (2,6),(6,2),(5,6),(6,5),\; (3,7),(7,1),\; (1,8),(8,3),\; (1,5),(5,9),(9,2),(8,9) \,\bigr\}.$$
Its three **input ports** are:
- positive port 1: vertex $7$;
- negative port: vertex $1$;
- positive port 2: vertex $2$.

*(Remark on structure: ordering the ports as $(b_0, b_1, b_2)$ for $[7, 1, 2]$, the minimum-cost port set of $H_0$ is $S_{\min} = \{001, 010, 100, 101\}$ at cost $13$, which violates the jump-system 2-step axiom at $x = 101, y = 010, i = 1$ and is not submodular in any of the $8$ variable polarities.)*

Given a `(<=2, 1)-SAT` formula $\Phi'$ with $N$ variables $x_1, \dots, x_N$ and $M$ clauses $C_1, \dots, C_M$, construct the unweighted simple digraph $G_{\Phi'} = (V, E)$ on $|V| = 1 + 9N + M$ vertices as follows:
1. Create one global root vertex $0$.
2. For each $i \in \{1, \dots, N\}$, create a copy $H_i$ of $H_0$ on fresh vertices $\{1_i, \dots, 9_i\}$ sharing only the root $0$ (via $(1_i, 0)$).
3. For each $j \in \{1, \dots, M\}$, create a clause vertex $c_j$ with arc $(0, c_j)$, and for each literal $\ell \in C_j$:
   - if $\ell = +x_i$ is the first positive occurrence of $x_i$, add $(c_j, 7_i)$;
   - if $\ell = +x_i$ is the second positive occurrence of $x_i$, add $(c_j, 2_i)$;
   - if $\ell = \neg x_i$ (the unique negative occurrence of $x_i$), add $(c_j, 1_i)$.

Clearly $G_{\Phi'}$ is built in $O(N + M)$ time with $|V| = 1 + 9N + M$ and $|E| \le 21 N + M$, and is a simple digraph (no self-loops; no parallel arcs because distinct literals in each clause target distinct variable gadgets).

### 3.2 Cycle Bound $\le 4$ and Connectivity

**Lemma 2 (Cycle Bound and Connectivity).** *For every `(<=2, 1)-SAT` formula $\Phi'$:*
1. *Every simple directed cycle in $G_{\Phi'}$ has length at most $4$.*
2. *$G_{\Phi'}$ is strongly connected.*
3. *If $B(\Phi')$ is connected, then $G_{\Phi'}$ is undirected 2-connected.*

*Proof.*
1. *(Cycle length $\le 4$.)* Let $C$ be any simple directed cycle in $G_{\Phi'}$.
   - **Case 1: $0 \in V(C)$.** Every arc out of $0$ is $(0, c_j)$, every arc out of $c_j$ enters some $H_i$ at a port $p \in \{1_i, 7_i, 2_i\}$, and the unique arc leaving $V(H_i) \setminus \{0\}$ is $(1_i, 0)$. Hence $C$ has the form $0 \to c_j \to p \xrightarrow{P} 1_i \to 0$, where $P$ is a simple directed path from $p$ to $1_i$ inside $H_i - 0$, so $|C| = 3 + |P|$:
     - $p = 1_i$: $|P| = 0 \implies |C| = 3$;
     - $p = 7_i$: $\delta_{H_i}^+(7_i) = \{(7_i, 1_i)\} \implies |P| = 1 \implies |C| = 4$;
     - $p = 2_i$: put $K_{2,i} := \{2_i, 5_i, 6_i, 9_i\}$. Since $\delta_{G_{\Phi'}}^+(K_{2,i}) = \{(2_i, 1_i)\}$, any simple path starting at $2_i$ cannot step inside $K_{2,i}$ before leaving (exiting $K_{2,i}$ would revisit $2_i$), so $P = (2_i, 1_i)$ has $|P| = 1 \implies |C| = 4$.
   - **Case 2: $0 \notin V(C)$.** Because $\delta^-(c_j) = \{(0, c_j)\}$, no clause vertex lies on $C$; because distinct $H_i - 0$ share no arcs, $C$ lies inside $H_i - 0$ for a single $i$.
     - **Subcase 2a: $1_i \notin V(C)$.** In $H_i - \{0, 1_i\}$, vertex $8_i$ has in-degree $0$ and vertex $7_i$ has out-degree $0$, so the only nontrivial SCCs are $\{3_i, 4_i\}$ (size $2$) and $K_{2,i} = \{2_i, 5_i, 6_i, 9_i\}$ (size $4$). Hence $|C| \le 4$.
     - **Subcase 2b: $1_i \in V(C)$.** The out-neighbors of $1_i$ in $H_i - 0$ are $\{4_i, 8_i, 5_i\}$ and its in-neighbors are $\{4_i, 7_i, 2_i\}$. Using $\delta^+(3_i) \setminus \{4_i\} = \{7_i\}$, $\delta^+(7_i) = \{1_i\}$, and $\delta^+(K_{2,i}) = \{(2_i, 1_i)\}$, the simple cycles $1_i \leadsto 1_i$ in $H_i - 0$ are precisely:
       - via $(1_i, 4_i)$: $1_i \to 4_i \to 1_i$ (length $2$) and $1_i \to 4_i \to 3_i \to 7_i \to 1_i$ (length $4$);
       - via $(1_i, 8_i)$: $1_i \to 8_i \to 3_i \to 4_i \to 1_i$ (length $4$), $1_i \to 8_i \to 3_i \to 7_i \to 1_i$ (length $4$), and $1_i \to 8_i \to 9_i \to 2_i \to 1_i$ (length $4$);
       - via $(1_i, 5_i)$: $1_i \to 5_i \to 6_i \to 2_i \to 1_i$ (length $4$) and $1_i \to 5_i \to 9_i \to 2_i \to 1_i$ (length $4$).
       Every simple cycle has length at most $4$.
2. *(Strong connectivity.)* Each $c_j$ is reached via $(0, c_j)$ and has at least one outgoing arc into some $H_i$. Each $H_i$ receives an arc at $1_i$ from its negative clause vertex $c_{j_1}$, from which all of $\{1_i, \dots, 9_i\}$ are reached and return to $0$ via $(1_i, 0)$ (explicitly witnessed by mask `010` in §3.4 below).
3. *(Undirected 2-connectivity when $B(\Phi')$ is connected.)* First observe that the **9-vertex underlying undirected graph of $H_i - 0$** (edges $\{1,4\},\{3,4\},\{3,7\},\{7,1\},\{1,8\},\{8,3\},\{1,5\},\{5,6\},\{6,2\},\{2,1\},\{5,9\},\{9,2\},\{8,9\}$, dropping subscript $i$) is itself undirected 2-connected: deleting any single vertex leaves the remaining 8 connected:
   - $-1$: path $4\text{-}3\text{-}8\text{-}9\text{-}2\text{-}6\text{-}5\text{-}9$ with $3\text{-}7$;
   - $-2$: $4\text{-}3\text{-}7$, $1\text{-}4$, $1\text{-}8\text{-}3$, $1\text{-}5\text{-}6$, $1\text{-}8\text{-}9\text{-}5$;
   - $-3$: $7\text{-}1\text{-}4$ and $1\text{-}8\text{-}9\text{-}2\text{-}6\text{-}5\text{-}1$;
   - $-4$: $7\text{-}3\text{-}8\text{-}1$ and $1\text{-}5\text{-}6\text{-}2\text{-}9\text{-}8$;
   - $-5$: $7\text{-}3\text{-}4\text{-}1$, $1\text{-}8\text{-}3$, $1\text{-}8\text{-}9\text{-}2\text{-}6$;
   - $-6$: $7\text{-}3\text{-}4\text{-}1$, $1\text{-}8\text{-}3$, $1\text{-}5\text{-}9\text{-}2$;
   - $-7$: cycle $1\text{-}4\text{-}3\text{-}8\text{-}9\text{-}2\text{-}6\text{-}5\text{-}1$;
   - $-8$: $7\text{-}3\text{-}4\text{-}1$ and $1\text{-}5\text{-}6\text{-}2\text{-}9\text{-}5$;
   - $-9$: $7\text{-}3\text{-}4\text{-}1$, $1\text{-}8\text{-}3$, $1\text{-}5\text{-}6\text{-}2$.

   Now check every single-vertex deletion in the underlying undirected graph of $G_{\Phi'}$:
   - Deleting $0$ leaves each $H_i - 0$ connected and linked through clause vertices according to $B(\Phi')$, hence connected.
   - Deleting any $c_j$ leaves all other $c_{j'}$ adjacent to $0$ via $(0, c_{j'})$ and all $H_i - 0$ connected and adjacent to $0$ via $(1_i, 0)$.
   - Deleting any $w \in V(H_i - 0)$ leaves $V \setminus V(H_i - 0)$ connected via $0$ (every other $H_{i'} - 0$ via $(1_{i'}, 0)$ and every $c_j$ via $(0, c_j)$), while $H_i - \{0, w\}$ is connected and still reaches $0$ via $(1_i, 0)$ if $w \ne 1_i$, or via its positive port arc $(c_{j_0}, 7_i)$ and $(0, c_{j_0})$ if $w = 1_i$ (as every variable of $\Phi'$ has at least one positive occurrence). $\square$

### 3.3 Analytic Cut-Counting Lower Bound and `NOR` Rigidity

Partition $E(G_{\Phi'})$ into pairwise disjoint sets
$$E(G_{\Phi'}) = \bigl\{(0, c_j) : 1 \le j \le M\bigr\} \;\sqcup\; \bigsqcup_{i=1}^{N} E_i,$$
where $E_i$ consists of the 18 internal arcs of $H_i$ together with the (2 or 3) clause-to-port arcs entering $\{7_i, 1_i, 2_i\}$. For any strongly connected spanning subgraph $H \subseteq E(G_{\Phi'})$, put $E_i(H) := H \cap E_i$ and define the port-bit triple $(b_{i,0}, b_{i,1}, b_{i,2}) \in \{0, 1\}^3$ (matching port order $[7_i, 1_i, 2_i]$) by
$$b_{i,0} := |H \cap (\{c_1, \dots, c_M\} \times \{7_i\})|, \quad b_{i,1} := |H \cap (\{c_1, \dots, c_M\} \times \{1_i\})|, \quad b_{i,2} := |H \cap (\{c_1, \dots, c_M\} \times \{2_i\})|$$
(with $b_{i,2} = 0$ if $x_i$ has only one positive occurrence).

**Lemma 3 (Exact Gadget Lower Bound and `NOR` Rigidity).** *For every strongly connected spanning subgraph $H \subseteq E(G_{\Phi'})$ and every $i \in \{1, \dots, N\}$:*
1. *$|E_i(H)| \ge 13$.*
2. *If $|E_i(H)| = 13$, then $(b_{i,0}, b_{i,1}, b_{i,2}) \in \{001, 010, 100, 101\}$, i.e., $b_{i,1} = \mathrm{NOR}(b_{i,0}, b_{i,2})$. In particular, $b_{i,1} = 1$ and $(b_{i,0} = 1 \text{ or } b_{i,2} = 1)$ implies $|E_i(H)| \ge 14$.*

*Proof.* Fix $i$ and drop subscripts $i$ on $\{1, \dots, 9\}$ and $b_0, b_1, b_2$.
1. **Five necessary arcs:** Every nontrivial cut of $G_{\Phi'}$ must be crossed by $H$. Five cuts have size $1$, forcing all five arcs into $E_i(H)$:
   $$\delta^+(V(H_i) \setminus \{0\}) = \{(1,0)\}, \quad \delta^+(K_2) = \{(2,1)\}, \quad \delta^+(7) = \{(7,1)\}, \quad \delta^-(8) = \{(1,8)\}, \quad \delta^+(9) = \{(9,2)\},$$
   where $K_2 = \{2, 5, 6, 9\}$.
2. **Two block deficits ($D_1, D_2 \ge 0$):** Let $B_1 := \{(1,4),(4,1),(3,4),(4,3)\}$, $e_1 := |E_i(H) \cap B_1|$, $x_{83} := \mathbf{1}[(8,3) \in H]$, and $x_{37} := \mathbf{1}[(3,7) \in H]$.
   - All arcs incident to $4$ lie in $B_1$, so $\delta_H^-(4) \ge 1$ and $\delta_H^+(4) \ge 1$ give $e_1 \ge 2$.
   - The only arcs entering $\{3, 4\}$ are $(1,4)$ and $(8,3)$, and the only arcs entering $3$ are $(4,3)$ and $(8,3)$; hence $x_{83} = 0 \implies (1,4), (4,3) \in H$.
   - Symmetrically, the only arcs leaving $\{3, 4\}$ are $(4,1)$ and $(3,7)$, and the only arcs leaving $3$ are $(3,4)$ and $(3,7)$; hence $x_{37} = 0 \implies (4,1), (3,4) \in H$.
   - Thus $x_{83} = x_{37} = 0 \implies e_1 = 4$, while always $e_1 \ge 2$. Defining $D_1 := e_1 + x_{83} + x_{37} - 3$, we have $D_1 \ge 0$ and ($D_1 = 0 \implies x_{83} + x_{37} = 1$).
   - Identically, for $B_2 := \{(2,6),(6,2),(5,6),(6,5)\}$ with $e_2 := |E_i(H) \cap B_2|$, $x_{15} := \mathbf{1}[(1,5) \in H]$, and $x_{59} := \mathbf{1}[(5,9) \in H]$, defining $D_2 := e_2 + x_{15} + x_{59} - 3$ yields $D_2 \ge 0$ and ($D_2 = 0 \implies x_{15} + x_{59} = 1$).
3. **Exact accounting identity:** Writing $x_{89} := \mathbf{1}[(8,9) \in H]$ and partitioning $E_i(H)$ into the 5 necessary arcs, $B_1$, $B_2$, $\{x_{37}, x_{83}, x_{89}, x_{15}, x_{59}\}$, and $\{b_0, b_1, b_2\}$ yields
   $$|E_i(H)| = 5 + (e_1 + x_{83} + x_{37}) + (e_2 + x_{15} + x_{59}) + x_{89} + (b_0 + b_1 + b_2) = 11 + D_1 + D_2 + x_{89} + (b_0 + b_1 + b_2).$$
4. **Five direct cut inequalities:**
   - `(C1)` $\delta_H^-(7) \ge 1 \implies x_{37} + b_0 \ge 1$;
   - `(C2)` $\delta_H^+(8) \ge 1 \implies x_{83} + x_{89} \ge 1$;
   - `(C3)` $\delta_H^-(9) \ge 1 \implies x_{59} + x_{89} \ge 1$;
   - `(C4)` $\delta_H^-(K_2) \ge 1 \implies x_{15} + x_{89} + b_2 \ge 1$;
   - `(C5)` $\delta_H^-(V(H_i) \setminus \{0\}) \ge 1 \implies b_0 + b_1 + b_2 \ge 1$.
5. **Key implication:** If $D_1 = D_2 = x_{89} = 0$, then `(C2)` gives $x_{83} = 1 \xrightarrow{D_1 = 0} x_{37} = 0 \xrightarrow{\text{(C1)}} b_0 = 1$, and `(C3)` gives $x_{59} = 1 \xrightarrow{D_2 = 0} x_{15} = 0 \xrightarrow{\text{(C4)}} b_2 = 1$, forcing $b_0 = b_2 = 1$.
6. **Conclusion:**
   - If $D_1 + D_2 + x_{89} = 0$, then $b_0 + b_2 = 2$, so $|E_i(H)| = 13 + b_1 \ge 13$, with equality iff $(b_0, b_1, b_2) = (1, 0, 1)$.
   - If $D_1 + D_2 + x_{89} \ge 1$, then `(C5)` gives $b_0 + b_1 + b_2 \ge 1$, so $|E_i(H)| \ge 11 + 1 + 1 = 13$, with equality only when $b_0 + b_1 + b_2 = 1$, i.e., $(b_0, b_1, b_2) \in \{001, 010, 100\}$.

In both cases $|E_i(H)| \ge 13$, and $|E_i(H)| = 13 \implies (b_0, b_1, b_2) \in \{001, 010, 100, 101\}$. $\square$

### 3.4 Explicit Constructive Subgraphs for All 7 Nonempty Port Masks

Using consistent $(b_0, b_1, b_2)$ order (ports $[7_i, 1_i, 2_i]$), let $\mathrm{NEC}_i := \{(1,0),(2,1),(7,1),(1,8),(9,2)\}$ (5 arcs; dropping subscript $i$ on internal vertices), and let $c_{j_0}, c_{j_1}, c_{j_2}$ denote the clause vertices feeding $7_i, 1_i, 2_i$ (when present):

| $(b_0, b_1, b_2)$ | Role | Size | Internal arcs beyond $\mathrm{NEC}_i$ | Port arcs | Reachability cycles back to $0$ |
| :-: | :-: | :-: | :--- | :--- | :--- |
| `001` | (unused) | `13` | `(1,4),(4,1),(3,7),(8,3),(2,6),(6,5),(5,9)` | `(c_{j_2}, 2)` | $0 \to c_{j_2} \to 2 \to 1 \to 0$; $1 \to 4 \to 1$; $1 \to 8 \to 3 \to 7 \to 1$; $2 \to 6 \to 5 \to 9 \to 2$ |
| `010` | `FALSE` | `13` | `(1,4),(4,3),(3,7),(8,9),(1,5),(5,6),(6,2)` | `(c_{j_1}, 1)` | $0 \to c_{j_1} \to 1 \to 0$; $1 \to 4 \to 3 \to 7 \to 1$; $1 \to 8 \to 9 \to 2 \to 1$; $1 \to 5 \to 6 \to 2 \to 1$ |
| `100` | `TRUE` (1 pos) | `13` | `(8,3),(3,4),(4,1),(1,5),(5,9),(2,6),(6,2)` | `(c_{j_0}, 7)` | $0 \to c_{j_0} \to 7 \to 1 \to 0$; $1 \to 8 \to 3 \to 4 \to 1$; $1 \to 5 \to 9 \to 2 \to 1$; $2 \to 6 \to 2$ |
| `101` | `TRUE` (2 pos) | `13` | `(8,3),(3,4),(4,1),(2,6),(6,5),(5,9)` | `(c_{j_0}, 7), (c_{j_2}, 2)` | $0 \to c_{j_0} \to 7 \to 1 \to 0$; $0 \to c_{j_2} \to 2 \to 1 \to 0$; $1 \to 8 \to 3 \to 4 \to 1$; $2 \to 6 \to 5 \to 9 \to 2$ |
| `011` | `FALSE` + $p_2$ | `14` | same as `001` | `(c_{j_1}, 1), (c_{j_2}, 2)` | superset of `001` |
| `110` | `FALSE` + $p_1$ | `14` | same as `100` | `(c_{j_0}, 7), (c_{j_1}, 1)` | superset of `100` |
| `111` | `FALSE` + $p_1, p_2$ | `14` | same as `101` | `(c_{j_0}, 7), (c_{j_1}, 1), (c_{j_2}, 2)` | superset of `101` |

Every arc listed lies in $E_0$ (plus its clause-to-port arcs), and in each row all 10 vertices $\{0, 1_i, \dots, 9_i\}$ are mutually reachable with $0$.

---

## 4. Proofs of Theorems 1 and 2

**Lemma 4 (Exact Two-Sided Gap Bound).** *For every `(<=2, 1)-SAT` formula $\Phi'$ with $N$ variables, $M$ clauses, and minimum falsified clause count $u(\Phi')$:*
$$M + 13 N + \left\lceil \frac{u(\Phi')}{2} \right\rceil \le \mathrm{OPT}(G_{\Phi'}) \le M + 13 N + u(\Phi').$$
*In particular, $\mathrm{OPT}(G_{\Phi'}) = M + 13 N$ if and only if $\Phi'$ is satisfiable.*

*Proof.*
- **Lower bound:** Let $H \subseteq E(G_{\Phi'})$ be any strongly connected spanning subgraph. Since $\delta^-(c_j) = \{(0, c_j)\}$, all $M$ arcs $(0, c_j)$ lie in $H$. Let $S_{\mathrm{bad}} := \{i \in \{1, \dots, N\} : |E_i(H)| \ge 14\}$. By Lemma 3(1),
  $$|H| = M + \sum_{i=1}^N |E_i(H)| \ge M + 13 N + |S_{\mathrm{bad}}|.$$
  Define the truth assignment $\tau(x_i) := 1 - b_{i,1} \in \{0, 1\}$, and consider any clause $C_j$ falsified by $\tau$. Strong connectivity forces $\delta_H^+(c_j) \ge 1$, so $H$ contains a cross-arc $(c_j, \mathrm{port}(\ell))$ for some literal $\ell \in C_j$ that evaluates to `FALSE` under $\tau$. This literal cannot be $\neg x_i$ (because $(c_j, 1_i) \in H$ sets $b_{i,1} = 1$, hence $\tau(x_i) = 0$ and $\neg x_i$ is `TRUE`). Thus $\ell = +x_i$ with $\tau(x_i) = 0$ (so $b_{i,1} = 1$) and $(b_{i,0} = 1 \text{ or } b_{i,2} = 1)$, whence $i \in S_{\mathrm{bad}}$ by Lemma 3(2). Each variable $i \in S_{\mathrm{bad}}$ has at most $2$ positive ports ($7_i, 2_i$), so at most $2 |S_{\mathrm{bad}}|$ clauses are falsified by $\tau$. Therefore $u(\Phi') \le 2 |S_{\mathrm{bad}}|$, giving $|S_{\mathrm{bad}}| \ge \lceil u(\Phi') / 2 \rceil$ and $|H| \ge M + 13 N + \lceil u(\Phi') / 2 \rceil$.
- **Upper bound:** Let $\tau$ be a truth assignment falsifying exactly $u(\Phi')$ clauses of $\Phi'$. Include all $M$ arcs $(0, c_j)$, all cross-arcs $(c_j, \mathrm{port}(\ell))$ for literals $\ell$ that are `TRUE` under $\tau$, and one arbitrarily chosen cross-arc $(c_j, \mathrm{port}(\ell_j))$ for each clause $C_j$ falsified by $\tau$.
  - Every variable $x_i$ not receiving an extra arc from a falsified clause has active port mask `010` (if $\tau(x_i) = 0$), `101` (if $\tau(x_i) = 1$ with 2 positive occurrences), or `100` (if $\tau(x_i) = 1$ with 1 positive occurrence); completing $E_i(H)$ using §3.4 costs `13` arcs.
  - Every variable $x_i$ receiving one or two extra arcs from falsified clauses has active port mask in $\{011, 110, 111\}$: if $\tau(x_i) = 0$, its negative port arc ($b_{i,1} = 1$) is already included and the extra arc(s) enter positive port(s) ($7_i$, $2_i$, or both), giving mask in $\{011, 110, 111\}$; if $\tau(x_i) = 1$, its positive port arc(s) are already included (`100` for one positive occurrence, `101` for two) and the extra arc enters its unique negative port $1_i$ ($b_{i,1} = 1$), giving mask `110` or `111`. In both cases completing $E_i(H)$ using §3.4 costs `14` arcs (an excess of $+1$ per such variable; since each falsified clause contributes one extra arc, the total excess is at most $+u(\Phi')$).
  By §3.4, every $V(H_i)$ is mutually reachable with $0$ (via $(0, c_j)$ and its active port arcs), and every $c_j$ reaches $0$ via its chosen outgoing cross-arc into some $V(H_i)$. Hence $H$ is strongly connected with $|H| \le M + 13 N + u(\Phi')$. $\square$

*Preprocessing for 3-CNF formulas.* Given a 3-CNF formula $\Phi$, drop all tautological clauses (containing both $x$ and $\neg x$, satisfied by every assignment, leaving $u(\Phi)$ unchanged), deduplicate repeated literals within each clause, and discard unused variables (leaving $u(\Phi)$ unchanged). If an empty clause is present, $\Phi$ is unsatisfiable (output a fixed NO-instance such as $G_{\Phi_{\mathrm{mini}}}$ in §5 with $K = 58$); if $m_0 = 0$, $\Phi$ is satisfiable (output a fixed YES-instance such as a directed 3-cycle with $K = 3$, which is simple, strongly connected, undirected 2-connected with underlying graph $K_3$, and has maximum cycle length $3 \le 4$). Otherwise $m_0 \ge 1$, every clause is nonempty with $\le 3$ distinct variables, and every variable occurs at least once.

**Proof of Theorem 1 (NP-Completeness).** Membership in $\mathsf{NP}$ was noted in §1. Preprocess an arbitrary 3-CNF formula $\Phi$ as above, and let $\Phi_1, \dots, \Phi_r$ be the connected components of $B(\Phi)$. Because every component contains at least one clause, $1 \le r \le m_0$. If $r = 1$, set $\Phi_{\mathrm{conn}} := \Phi$; otherwise pick one variable $x^{(s)}$ in each $\Phi_s$, introduce fresh variables $z_1, \dots, z_r$, and set
$$\Phi_{\mathrm{conn}} := \Phi \;\land\; \bigwedge_{s=1}^{r} (z_s \lor x^{(s)}) \;\land\; \bigwedge_{s=1}^{r-1} (z_s \lor z_{s+1}).$$
Every added clause has size $2$ with distinct variables, $B(\Phi_{\mathrm{conn}})$ is connected, and $u(\Phi_{\mathrm{conn}}) = u(\Phi)$ (adding clauses cannot decrease $u$, while setting $z_1 = \dots = z_r = 1$ satisfies all added clauses without constraining $\Phi$). Applying Lemma 1 to $\Phi_{\mathrm{conn}}$ produces a connected `(<=2, 1)-SAT` formula $\Phi'$ in linear time, and §3.1 produces $G_{\Phi'}$ in linear time. By Lemma 2, $G_{\Phi'}$ is strongly connected, undirected 2-connected, simple, and has maximum simple directed cycle length $\le 4$. By Lemma 4, $\mathrm{OPT}(G_{\Phi'}) \le M + 13 N$ iff $\Phi$ is satisfiable. $\blacksquare$

**Proof of Theorem 2 (APX-Hardness).** By the PCP Theorem (Arora–Lund–Motwani–Sudan–Szegedy 1998) combined with bounded-occurrence expander replacement (Papadimitriou–Yannakakis 1991), there exist universal constants $B \in \mathbb{N}$ ($B \ge 1$) and $\varepsilon > 0$ such that distinguishing satisfiable 3-CNF formulas $\Phi$ with at most $B$ occurrences per variable ($u(\Phi) = 0$) from those with $u(\Phi) \ge \varepsilon m_0$ is NP-hard. Preprocess $\Phi$ as above; if an empty clause is present or $m_0 = 0$, decide $\Phi$ directly in polynomial time before invoking any approximation algorithm. Otherwise $m_0 \ge 1$ and, because dropping tautological clauses preserves $u(\Phi)$ without increasing $m_0$ or variable occurrences, the two cases remain $u(\Phi) = 0$ versus $u(\Phi) \ge \varepsilon m_0$. Forming $\Phi_{\mathrm{conn}}$ yields a connected 3-CNF formula with $m_0' \le 3 m_0 - 1 < 3 m_0$ clauses (equal to $m_0 \le 3 m_0 - 1$ if $r = 1$, and $m_0 + 2r - 1 \le 3 m_0 - 1$ if $2 \le r \le m_0$), at most $B' := \max(B + 1, 3)$ occurrences per variable (each $x^{(s)}$ gains at most $1$ occurrence, each $z_s$ has at most $3$ occurrences), and $u(\Phi_{\mathrm{conn}}) = u(\Phi)$. Applying Lemma 1 and Lemma 4 produces a strongly connected, undirected 2-connected unweighted $\mathrm{SCSS}_4$ digraph $G_{\Phi'}$ with $N \le 6 m_0'$, $M \le 7 m_0'$, and hence $M + 13 N \le (7 + 78) m_0' = 85 m_0'$:
- **Completeness ($u(\Phi) = 0$):** $\mathrm{OPT}(G_{\Phi'}) = M + 13 N$.
- **Soundness ($u(\Phi) \ge \varepsilon m_0 > \frac{\varepsilon}{3} m_0'$):** By Lemma 1(4) and Lemma 4,
  $$\mathrm{OPT}(G_{\Phi'}) \ge M + 13 N + \frac{u(\Phi')}{2} \ge M + 13 N + \frac{u(\Phi_{\mathrm{conn}})}{2 B'} > M + 13 N + \frac{\varepsilon m_0'}{6 B'} \ge \left(1 + \frac{\varepsilon}{510 B'}\right)(M + 13 N)$$
  (using $6 \cdot 85 = 510$).

Setting $\delta := \varepsilon / (510 B') > 0$, any polynomial-time $(1 + \delta)$-approximation algorithm for unweighted, undirected-2-connected $\mathrm{SCSS}_4$ returns a solution of size $\le (1 + \delta)(M + 13 N)$ on YES-instances and strictly $> (1 + \delta)(M + 13 N)$ on NO-instances, distinguishing the two cases and contradicting $\mathsf{P} \ne \mathsf{NP}$. $\blacksquare$

---

## 5. Concrete Minimal Example and Verification

Consider the connected `(2 pos, 1 neg)`-2-SAT formula
$$\Phi_{\mathrm{mini}} := (x_1 \lor x_3) \land (x_1 \lor x_4) \land (x_2 \lor x_3) \land (x_2 \lor x_4) \land (\neg x_1 \lor \neg x_2) \land (\neg x_3 \lor \neg x_4)$$
($N = 4, M = 6, u(\Phi_{\mathrm{mini}}) = 1$). Its digraph $G_{\Phi_{\mathrm{mini}}}$ has $|V| = 43, |E| = 90$, is strongly connected, undirected 2-connected, has maximum simple cycle length $4$, target $M + 13 N = 58$, and $\mathrm{OPT}(G_{\Phi_{\mathrm{mini}}}) = 59$. Deleting any one clause yields a satisfiable instance ($|V| = 42, |E| = 87$) with $\mathrm{OPT} = 57 = 5 + 13 \cdot 4$.

Companion pure-integer verification checks are provided in [verify.py](verify.py) (checking $H_0$'s simple-cycle distribution, exhaustive `8 * 2^13` minimum-cost port profile, Lemma 3 cuts and accounting identity, all 7 explicit witness arc sets, Lemma 1 edge cases, and end-to-end `3-SAT -> G_{\Phi'}` reductions).

---

## 6. Related Work

- **S. Khuller, B. Raghavachari, and N. Young (1995/1996):** *SIAM J. Comput.* **24**(4):859–872 (§7, `doi:10.1137/s0097539793256685`, `arXiv:cs/0205040v1`, `journal.tex` L971–1007, L1059–1070, L1242–1244) prove $\mathrm{SCSS}_3 \in \mathsf{P}$ (Theorem 7.1), $\mathrm{SCSS}_5$ is NP-hard (Theorem 7.2), and $\mathrm{SCSS}_{17}$ is `MAX SNP`-hard via Vertex Cover of maximum degree $7$ (Theorem 7.3), making no conjecture on $\mathrm{SCSS}_4$. The companion paper *Discrete Appl. Math.* **69**(3):281–289 (`doi:10.1016/0166-218x(95)00105-z`, `arXiv:cs/0205011`, `DAM.tex` L160–212) reduces $\mathrm{SCSS}_3$ to Minimum Bipartite Edge Cover (and conversely) and cites the same $c = 5$ NP-hardness and $c = 17$ `MAX-SNP`-hardness.
- **P. Berman, B. DasGupta, and M. Karpinski (2009):** *"Approximating Transitive Reductions for Directed Networks"*, *WADS* 2009, LNCS 5664, pp. 74–85 (`doi:10.1007/978-3-642-03367-4_7`; preprint *"Approximating Transitivity in Directed Networks"*, `arXiv:0809.0188v1`, `digraphx.tex` L1947–1951, L2764) prove `MAX-SNP`-hardness for $\mathrm{SCSS}_5$ (leaving open only $\gamma = 4$).
- **J. Bang-Jensen and T. M. Larsen (2016):** *"DAG-Width and Circumference of Digraphs"*, *J. Graph Theory* **82**(2):194–206 (`arXiv:1502.03241`) study bounded-cycle-length digraph problems (stopping at DAG-width $\le 5$).
