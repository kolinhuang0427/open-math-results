# Uniform Tree Networks Extension of the Tree-Correction Theorem

## Summary of Results

We answer in the affirmative the conjecture of Varghese, Arora, and Gouda (*Chicago Journal of Theoretical Computer Science* **1997**, Article `3`, §7 ¶7-7, printed p. 28 / PDF p. 31; `doi:10.4086/cjtcs.1997.003`, `Zbl 0924.68148`) within their exact interleaved shared-memory timed I/O automaton model, and record a sharp negative boundary outside that model:

| Setting | Answer | Result & Bound |
| :--- | :---: | :--- |
| **Interleaved (central-daemon) model** (VAG97 §2-6, Appendix A) | **YES** | **Theorem 1** — uniform 7-variable automaton $T^{++}$ stabilizes to $T_r\|L$ (for a unique dynamically elected center $r \in C(T)$) in time $\le (4R + 9)\, t_{\mathrm{node}} = O(\mathrm{diam}(T))\, t_{\mathrm{node}}$ ($R = \lfloor \mathrm{diam}(T)/2 \rfloor$), with $O(\log(M+1) + |S| + \log \Delta)$ bits per node |
| **Simultaneous distributed daemon** (adjacent nodes move simultaneously) | **NO** | **Proposition 2** — already symmetric 2-coloring on the 2-center tree $K_2$ admits no uniform non-randomized stabilizing protocol (while the height-finding layer of Lemma 1 itself still stabilizes synchronously) |

---

## 1. Model, Hypotheses, and Scope Disclosures

We work directly in the timed I/O automaton shared-memory model of Varghese, Arora, and Gouda (1997, hereafter VAG97), §2-6, §2-8, §3, and Appendix A (PDF pp. 7–19, 29–31):

1. **Interleaved single-node atomic execution (central daemon):** The network over a finite unrooted tree $T = (V, E)$ is a single timed I/O automaton whose locally controlled actions are internal actions partitioned into sets $A_u$ ($u \in V$). Each action $\pi \in A_u$ reads $s|u$ and $\{s|v : v \in N(u)\}$ (strictly $1$-hop locality) and modifies only $s|u$. Actions are grouped into equivalence classes $c$, each with a positive real upper bound $t_c$: whenever any action in $c$ is enabled in a state $s_i$, within time $s_i.\mathrm{time} + t_c$ either some action in $c$ executes or every action in $c$ becomes disabled (Definition A.1(4)).
2. **Locally identified neighbor ports:** As required by `parent(i)` in VAG97 §2-8 and by Karaata, Pemmaraju, Bruell, and Ghosh (*PODC 1994*, `[KPBG94]`; journal version: Bruell, Ghosh, Karaata, and Pemmaraju, *SIAM J. Comput.* **29**(2):600–614, 1999, `[BGKP99]`), each node locally distinguishes its incident edges so it can maintain a parent pointer $p_u \in N(u) \cup \{\mathrm{nil}\}$ and observe which neighbors point to it. No global node identifiers are used.
3. **Uniform locally checkable protocol schema $(T, \mathcal{L})$:** No uniform protocol can break a global tree automorphism (for example, distinguishing the fixed endpoints `bottom = 0` and `top = n - 1` of Dijkstra's automaton $D_2$ on $P_n$). Accordingly, we take $(T, \mathcal{L})$ to be a *uniform* locally checkable protocol schema (as in Arora–Gouda distributed reset, VAG97 §5, where the root is identified solely by `parent(u) = nil`, and as in 2-coloring or maximal independent set) with:
   - a fixed finite local state domain $S$ (identical across all nodes);
   - symmetric link predicates $L_{u,v} \subseteq S \times S$ determined solely by directed edge role (`child` $\to$ `parent` vs. `parent` $\to$ `child`) and local endpoint properties (`is_root`, `deg`), where $(a, b) \in L_{u,v} \iff (b, a) \in L_{v,u}$;
   - uniform actions $a_u$ defined identically at every node from $x_u$, $p_u$, $\mathrm{Ch}(u) := \{w \in N(u) : p_w = u\}$, and the neighbor states;
   - for every center-rooted orientation $T_r$ of $T$, a closed intersection predicate $L' := \{s \in S^V : \forall (u, v) \in E,\; (s|u, s|v) \in L_{u,v}\} \subseteq L$ satisfying **global satisfiability $L' \neq \emptyset$**.

   *(Scope disclosure on $L' \neq \emptyset$: VAG97 §4.2-1, PDF p. 13, states that $L' \neq \emptyset$ follows from link-wise nontriviality, i.e., $\forall (u,v)\,\exists s,\,(s|u,s|v) \in L_{u,v}$. In fact, link-wise nontriviality does not imply global satisfiability — e.g., on $P_3$ with $L_{0,1} = \{(0,0)\}$ and $L_{1,2} = \{(1,1)\}$, every link predicate is nonempty yet $L' = \emptyset$. Global satisfiability $L' \neq \emptyset$ is the exact hypothesis used in VAG97 Theorem 1 itself.)*
4. **State-space finiteness:** For any fixed finite tree $T$ (matching VAG97 §2-6, which defines the network automaton for a fixed graph $G = (V, E)$), choosing any integer cap $M \ge R := \lfloor \mathrm{diam}(T)/2 \rfloor$ makes every node's state set $S_u(T^{++})$ strictly **finite** and identical across all nodes (using $\lceil \log_2(M+1) \rceil$ bits for $h_u$, $1$ bit for $\mathrm{rank}_u$, $\lceil \log_2(\Delta+2) \rceil$ bits each for $p_u$ and $d_u$, $2|S|$ bits for $A_u, B_u$, and $\lceil \log_2 |S| \rceil$ bits for $x_u$). Replacing $\min(M, \cdot)$ by the uncapped rule ($h_u \in \mathbb{N}$, matching `[KPBG94]`'s exact state space) yields a single protocol independent of $T$ that works on all finite trees. *(No claim is made regarding strictly $O(1)$-state protocols independent of $\mathrm{diam}(T)$.)*

---

## 2. Uniform Stabilizing Construction $T^{++}$

Let $T = (V, E)$ be a finite unrooted tree with $|V| \ge 2$ and $R := \lfloor \mathrm{diam}(T)/2 \rfloor$. (The trivial case $|V| = 1$ is handled separately at the end of Section 3: set $d_u = 0$, $h_u = 0$, $p_u = \mathrm{nil}$, $A_u = B_u = S$, and normalize $x_u$ into nonempty $L' \subseteq S$ within $t_{\mathrm{node}}$.)

Every node $u \in V$ executes **identical code** over the seven local variables $(d_u, h_u, \mathrm{rank}_u, p_u, A_u, B_u, x_u)$:

1. **Degree estimate $d_u \in \{0, \dots, \Delta\}$:** Whenever $d_u \neq \deg(u)$, set $d_u := \deg(u)$.
2. **Peeling height $h_u \in \{0, \dots, M\}$ ($M \ge R$; or $h_u \in \mathbb{N}$ uncapped):** Define
   $$\mathrm{tgt}_h(u) := \begin{cases} 0 & \text{if } \deg(u) = 1, \\ \min\!\left(M,\; 1 + \mathrm{second\_max}_{v \in N(u)} h_v\right) & \text{if } \deg(u) \ge 2 \end{cases}$$
   (where $\mathrm{second\_max}$ returns the second largest element of the multiset $\{h_v : v \in N(u)\}$). Whenever $h_u \neq \mathrm{tgt}_h(u)$, set $h_u := \mathrm{tgt}_h(u)$.
3. **Bicenter tie-breaker $\mathrm{rank}_u \in \{0, 1\}$ (`BreakTie_u`):** *(Note: the 1-bit flip $B \leftarrow \neg B$ for breaking symmetry between the two centers of `[BGKP99]` under central/weak stabilization also appears in Devismes, Tixeuil, and Yamashita, `arXiv:0711.3672v2`, IJFCS 2015.)* Whenever $\{v \in N(u) : h_v > h_u\} = \emptyset$, $\{v \in N(u) : h_v = h_u\} = \{v^*\}$ is a singleton, and $\mathrm{rank}_u = \mathrm{rank}_{v^*}$, flip $\mathrm{rank}_u := 1 - \mathrm{rank}_u$.
4. **Parent pointer $p_u \in N(u) \cup \{\mathrm{nil}\}$:** Define $\mathrm{cp}(u)$ to be:
   - the unique neighbor $v \in N(u)$ with $h_v > h_u$, if $|\{v \in N(u) : h_v > h_u\}| = 1$;
   - else the unique neighbor $v \in N(u)$ with $h_v = h_u$, if $\{w \in N(u) : h_w > h_u\} = \emptyset$, $|\{w \in N(u) : h_w = h_u\}| = 1$, $\mathrm{rank}_u = 0$, and $\mathrm{rank}_v = 1$;
   - else $\mathrm{nil}$.

   Whenever $p_u \neq \mathrm{cp}(u)$, set $p_u := \mathrm{cp}(u)$.
5. **Exact $1$-hop arc-consistency sets $A_u, B_u \subseteq S$:** Let $\mathrm{Ch}(u) := \{w \in N(u) : p_w = u\}$. In evaluating $L_{w,u}$ and $L_{u,p_u}$ below (and in `Correct_u` and modified normal actions $a_u$), each node reads `is_root(z)` as $(p_z = \mathrm{nil})$ and `deg(z)` as $d_z$ for $z \in \{u\} \cup N(u)$ (strictly $1$-hop, agreeing identically with the rooted tree $T_r$ once $(d, p)$ stabilize):
   $$\mathrm{exp}_A(u) := \{a \in S : \forall w \in \mathrm{Ch}(u),\; \exists b \in A_w,\; (b, a) \in L_{w,u}\},$$
   $$\mathrm{exp}_B(u) := \begin{cases} A_u & \text{if } p_u = \mathrm{nil}, \\ \{a \in A_u : \exists b \in B_{p_u},\; (a, b) \in L_{u, p_u}\} & \text{if } p_u \neq \mathrm{nil}. \end{cases}$$
   Whenever $A_u \neq \mathrm{exp}_A(u)$, set $A_u := \mathrm{exp}_A(u)$. Whenever $B_u \neq \mathrm{exp}_B(u)$, set $B_u := \mathrm{exp}_B(u)$.
6. **Application variable $x_u \in S$:** Define the strictly $1$-hop consistency guard
   $$\mathrm{loc}(u) :\equiv \big(d_u = \deg(u) \;\land\; h_u = \mathrm{tgt}_h(u) \;\land\; \neg \mathrm{en}(\mathtt{BreakTie}_u) \;\land\; p_u = \mathrm{cp}(u) \;\land\; A_u = \mathrm{exp}_A(u) \;\land\; B_u = \mathrm{exp}_B(u)\big).$$
   Add two correction families and guard each original action $a_u$ of $T$:
   - **`Norm_u`:** Precondition $\mathrm{loc}(u) \land B_u \neq \emptyset \land x_u \notin B_u$. Effect: set $x_u := a$ for any $a \in B_u$.
   - **`Correct_u`:** Precondition $\mathrm{loc}(u) \land B_u \neq \emptyset \land p_u = v \neq \mathrm{nil} \land x_u \in B_u \land x_v \in B_v \land (x_u, x_v) \notin L_{u,v} \land (\exists a \in B_u : (a, x_v) \in L_{u,v})$. Effect: set $x_u := a$ for any $a \in B_u$ with $(a, x_v) \in L_{u,v}$. *(The explicit existential clause ensures `Correct_u` is always well-defined even under corrupted transient $A_u, B_u, B_v$ before $\tau_B$; once $\tau_B$ passes, it holds identically by VAG97 Lemma 1.)*
   - **Modified normal action $a_u$:** Same effect on $x_u$ as in $T$ (using $p_u$, $\mathrm{Ch}(u)$, `is_root(z) := (p_z = nil)`, `deg(z) := d_z` for $z \in \{u\} \cup N(u)$), enabled iff enabled in $T$ **and**
     $$\mathrm{loc}(u) \;\land\; x_u \in B_u \;\land\; \forall v \in N(u),\; \big(x_v \in B_v \land (x_u, x_v) \in L_{u,v}\big).$$

**Fairness / timing classes:** Assign each node's update actions for $d_u, h_u, \mathrm{rank}_u, p_u, A_u, B_u$, as well as `Norm_u` and `Correct_u`, to separate singleton equivalence classes, each with time upper bound $t_{\mathrm{node}} > 0$. Leave all modified normal actions $a_u$ in their original classes from $T$. Because none of $(d, h, \mathrm{rank}, p, A, B)$ ever reads $x$, the lower layers stabilize completely independently of $x$ from every initial global state (including cyclic initial $p_u$).

---

## 3. Proof of Theorem 1 (`YES` Under VAG97's Interleaved Model)

**Theorem 1.** *Let $(T, \mathcal{L})$ be a uniform locally checkable protocol schema on a finite tree $T = (V, E)$ with $L' \neq \emptyset$ for every center-rooted orientation $T_r$ of $T$. Then the unrestricted uniform automaton $T^{++}$ stabilizes to executions of $T_r|L$ (for a unique dynamically elected center $r \in C(T)$) in time at most $(4R + 9)\, t_{\mathrm{node}} = O(\mathrm{diam}(T))\, t_{\mathrm{node}}$, where $R = \lfloor \mathrm{diam}(T)/2 \rfloor$.*

The proof follows three self-contained lemmas plus VAG97 Theorem 1.

**Lemma 1 (Iterative Leaf-Peeling and Height Stabilization).** *Assume $|V| \ge 2$ and $M \ge R = \lfloor \mathrm{diam}(T)/2 \rfloor$ (or $h_u \in \mathbb{N}$ uncapped). Define $V_0 := V$, $L_k := \{u \in V_k : \deg_{T[V_k]}(u) \le 1\}$, and $V_{k+1} := V_k \setminus L_k$. Then $L_0, \dots, L_R$ partitions $V$, with $|L_R| = 1$ (unique center $c$) if $\mathrm{diam}(T) = 2R$ and $|L_R| = 2$ (adjacent centers $c_1, c_2$) if $\mathrm{diam}(T) = 2R + 1$. Setting $h^*(u) := k$ for $u \in L_k$, there exists $\tau_R \le (R + 1)\, t_{\mathrm{node}}$ such that $h_u = h^*(u)$ holds at every node $u \in V$ in every state at or after $\tau_R$.*

*Proof.* Deleting all leaves from a connected tree with at least $3$ vertices leaves a connected tree and reduces the diameter by exactly $2$: any longest path $(v_0, \dots, v_d)$ ($d \ge 2$) retains its interior $(v_1, \dots, v_{d-1})$ in $V_{k+1}$ (each interior vertex has degree $\ge 2$ in $T[V_k]$), while any longest path in $T[V_{k+1}]$ extends by one distinct neighbor in $V_k$ at each endpoint (by acyclicity). Thus $\mathrm{diam}(T[V_k]) = \mathrm{diam}(T) - 2k$ for all $0 \le k \le R$, so $V_R = L_R$ has diameter $0$ ($|L_R| = 1$) or $1$ ($|L_R| = 2$), and $L_0, \dots, L_R$ partitions $V$.

Write $S_k := \bigcup_{j=0}^k L_j$. We prove by induction on $0 \le k \le R$ that from some time $\tau_k \le (k + 1)\, t_{\mathrm{node}}$ onward: (i) $h_u = h^*(u)$ for all $u \in S_k$, and (ii) $h_u \ge k + 1$ for all $u \notin S_k$.

- *Base case ($k = 0$):* Every $u \in L_0$ has $\deg(u) = 1$, so $\mathrm{tgt}_h(u) = 0$ permanently; within $t_{\mathrm{node}}$, $h_u = 0$ forever. Every $u \notin L_0$ has $\deg(u) \ge 2$ (which implies $|V_1| \ge 1$, hence $\mathrm{diam}(T) \ge 2$ and $M \ge R \ge 1$) and all neighbors have $h_v \ge 0$, so $\mathrm{tgt}_h(u) \ge \min(M, 1) = 1$ permanently; within $t_{\mathrm{node}}$, $h_u \ge 1$ forever.
- *Inductive step ($1 \le k \le R$):* Assume (i)–(ii) hold from $\tau_{k-1} \le k\, t_{\mathrm{node}}$ onward, so $h_w = h^*(w) \le k - 1$ for all $w \in S_{k-1}$ and $h_v \ge k$ for all $v \in V_k = V \setminus S_{k-1}$.
  - If $u \in L_k$: since $u \notin L_{k-1}$ and $u \in L_k$, we have $\deg_{V_{k-1}}(u) \ge 2$ and $\deg_{V_k}(u) \le 1$. Thus at most one neighbor of $u$ lies in $V_k$ (having $h \ge k$), all other neighbors lie in $S_{k-1}$ (having $h = h^* \le k - 1$), and at least one neighbor lies in $L_{k-1}$ (having $h = k - 1$; at least two if $\deg_{V_k}(u) = 0$). Hence $\mathrm{second\_max}_{v \in N(u)} h_v = k - 1$, so $\mathrm{tgt}_h(u) = \min(M, k) = k = h^*(u)$ permanently (since $k \le R \le M$). Within $t_{\mathrm{node}}$, $h_u = k$ forever.
  - If $u \notin S_k$: then $u \in V_{k+1}$, so $V_{k+1} \neq \emptyset$ and hence $k + 1 \le R \le M$. Moreover $u \notin L_k$, so $\deg_{V_k}(u) \ge 2$: $u$ has at least two neighbors in $V_k$, both with $h \ge k$ forever. Thus $\mathrm{second\_max}_{v \in N(u)} h_v \ge k$ and $\mathrm{tgt}_h(u) \ge \min(M, k + 1) = k + 1$ permanently. Within $t_{\mathrm{node}}$, $h_u \ge k + 1$ forever.

Setting $k = R$ (so $S_R = V$) gives $h_u = h^*(u)$ for all $u \in V$ from $\tau_R \le (R + 1)\, t_{\mathrm{node}}$ onward. (Omitting $\min(M, \cdot)$ gives the identical argument for uncapped $h_u \in \mathbb{N}$; indeed, the same induction even holds under a simultaneous distributed daemon.) $\square$

**Lemma 2 (Silent Center-Rooted Tree Election).** *There exists $\tau_p \le (R + 3)\, t_{\mathrm{node}}$ such that from $\tau_p$ onward, $(d, h, \mathrm{rank}, p)$ is silently frozen, $d_u = \deg(u)$ for all $u \in V$, and $p$ defines a rooted tree $T_r$ rooted at a center $r \in L_R$ with height $H := \mathrm{height}(T_r) = \lceil \mathrm{diam}(T)/2 \rceil \in \{R, R + 1\}$.*

*Proof.* Independently, each node sets $d_u := \deg(u)$ within $t_{\mathrm{node}}$ and leaves it unchanged thereafter. From $\tau_R \le (R + 1)\, t_{\mathrm{node}}$ onward, $h = h^*$ is frozen. For every $u \in L_k$ with $k < R$, connectedness of $T[V_k]$ (containing $V_R \neq \emptyset$) implies $\deg_{V_k}(u) = 1$, so $u$ has a unique neighbor $v \in V_{k+1}$ with $h^*(v) > h^*(u)$ and all other neighbors in $S_{k-1}$ with $h^* < h^*(u)$. Hence `BreakTie_u` is permanently disabled at $u$ and $\mathrm{cp}(u) = v$.

- If $|L_R| = 1$ ($L_R = \{c\}$): all neighbors of $c$ have $h^* < R$, so `BreakTie_c` is disabled and $\mathrm{cp}(c) = \mathrm{nil}$. Setting $r := c$ gives $T_r$ with $H = R$.
- If $|L_R| = 2$ ($L_R = \{c_1, c_2\}$): for each $c_i$, its unique neighbor with $h^* \ge R$ is $c_{3-i}$ (with $h^*(c_{3-i}) = R$). Thus from $\tau_R$ onward, `BreakTie` can be enabled only at $c_1, c_2$, and only when $\mathrm{rank}_{c_1} = \mathrm{rank}_{c_2}$. Because every action is a single-node atomic move, if $\mathrm{rank}_{c_1} = \mathrm{rank}_{c_2}$ at $\tau_R$, within $t_{\mathrm{node}}$ one center flips its own `rank` while the other remains unchanged, establishing $\mathrm{rank}_{c_1} \neq \mathrm{rank}_{c_2}$ and permanently disabling `BreakTie` everywhere. Letting $r$ be the unique center with $\mathrm{rank}_r = 1$ and $c'$ the other, $\mathrm{cp}(r) = \mathrm{nil}$ and $\mathrm{cp}(c') = r$, giving $T_r$ with $H = R + 1$.

In both cases, $\mathrm{rank}$ and $\mathrm{cp}$ are frozen by time $\tau_R + t_{\mathrm{node}} \le (R + 2)\, t_{\mathrm{node}}$, and within one further $t_{\mathrm{node}}$ every node updates $p_u := \mathrm{cp}(u)$ permanently. Thus $\tau_p \le (R + 3)\, t_{\mathrm{node}}$. $\square$

**Lemma 3 (Uniform Exact Arc Consistency).** *There exists $\tau_B \le \tau_p + (2H + 2)\, t_{\mathrm{node}}$ such that from $\tau_B$ onward, $(A, B)$ is silently frozen and $B_u = B_u^* := \{s|u : s \in L'\} \neq \emptyset$ for every $u \in V$, where $L'$ is the intersection predicate on $T_r$.*

*Proof.* From $\tau_p$ onward, $T_r$, `is_root(z) = (p_z = nil)`, and `deg(z) = d_z` are frozen, and $\mathrm{exp}_A(u)$ depends only on $\{A_w : w \in \mathrm{Ch}(u)\}$. By bottom-up induction on subtree height $j \in \{0, \dots, H\}$ in $T_r$, all nodes of subtree height $\le j$ freeze at their unique fixed-point value $A_u^*$ by time $\tau_p + (j + 1)\, t_{\mathrm{node}}$; hence $A = A^*$ silently by $\tau_A \le \tau_p + (H + 1)\, t_{\mathrm{node}}$. Next, $\mathrm{exp}_B(u)$ depends only on $A_u^*$ and (if $p_u \neq \mathrm{nil}$) $B_{p_u}$. By top-down induction on depth $j \in \{0, \dots, H\}$ in $T_r$, all nodes of depth $\le j$ freeze at their unique fixed-point value $B_u^*$ by time $\tau_A + (j + 1)\, t_{\mathrm{node}}$; hence $B = B^*$ silently by $\tau_B \le \tau_A + (H + 1)\, t_{\mathrm{node}}$.

We show $B_u^* = \{s|u : s \in L'\}$. If $s \in L'$, bottom-up induction gives $s|u \in A_u^*$ for all $u$ and top-down induction gives $s|u \in B_u^*$ for all $u$. Conversely, given any $a \in B_u^*$, assign $s|u := a$ and extend across $T_r$:
- downward into $u$'s subtree using $A^*$: whenever a node $z$ is assigned $c \in A_z^*$, each child $w \in \mathrm{Ch}(z)$ admits some $b \in A_w^*$ with $(b, c) \in L_{w,z}$, so recurse to all leaves;
- upward along the ancestor path from $u$ to $r$: whenever a non-root node $z$ is assigned $c \in B_z^*$, its parent $q = p_z$ admits some $b \in B_q^* \subseteq A_q^*$ with $(c, b) \in L_{z,q}$; assign $s|q := b$, extend downward into every sibling subtree $w \in \mathrm{Ch}(q) \setminus \{z\}$ using $b \in A_q^*$, and continue upward from $q$.

Because $T_r$ is a tree, all subtrees visited are pairwise disjoint and cover $V$, and every edge $(x, y)$ satisfies $(s|x, s|y) \in L_{x,y}$. Hence $s \in L'$ with $s|u = a$. Finally, $L' \neq \emptyset$ gives $B_u^* \neq \emptyset$ for all $u \in V$. $\square$

*Proof of Theorem 1.* For $|V| = 1$, $d_u = 0, h_u = 0, p_u = \mathrm{nil}, A_u = B_u = S$ stabilize in $t_{\mathrm{node}}$ and `Norm_u` chooses $x_u \in L'$ in one more $t_{\mathrm{node}}$ (bounded by $9\, t_{\mathrm{node}}$ since $R = 0$). For $|V| \ge 2$, from $\tau_B$ onward, $(d, h, \mathrm{rank}, p, A, B)$ are frozen silently at $(\deg, h^*, \mathrm{rank}^*, p^*, A^*, B^*)$, $\mathrm{loc}(u)$ holds permanently at every node, and $B_u^* = S_u(T_r^+) \neq \emptyset$.

1. **Normalization ($\tau_N \le \tau_B + t_{\mathrm{node}}$):** After $\tau_B$, once a node $u$ satisfies $x_u \in B_u^*$, no action can move $x_u$ outside $B_u^*$: `Norm_u` and `Correct_u` select values in $B_u^*$, and any modified normal action $a_u$ requires $x_u \in B_u^*$ and $\forall v \in N(u),\; x_v \in B_v^* \land (x_u, x_v) \in L_{u,v}$, which by VAG97 Lemma 2 (on $T_r$) extends to some $s' \in L'$; by closedness of $L'$ under $T$ and locality property 3 of network automata, the post-state satisfies $\tilde{s}' \in L'$, so $\tilde{x}_u = \tilde{s}'|u \in B_u^*$. Since `Norm_u` is enabled whenever $x_u \notin B_u^*$, within $t_{\mathrm{node}}$ every node satisfies $x_u \in B_u^*$ permanently, and `Norm_u` is permanently disabled.
2. **Tree correction ($\tau_{L'} \le \tau_N + H\, t_{\mathrm{node}}$):** From $\tau_N$ onward, $\forall u,\; x_u \in B_u^* = S_u(T_r^+)$, so the existential guard in `Correct_u` holds identically by VAG97 Lemma 1 and every transition of $T^{++}$ is identically a transition of VAG97's Theorem 1 automaton $T_r^+$ on $T_r$. By VAG97 Lemmas 4, 5, and 3 (using the ancestor partial order on $L'_{u,v}$ over $T_r$), $x \in L'$ holds and stays true forever by time
   $$\tau_{L'} \le \tau_N + H\, t_{\mathrm{node}} \le (R + 3 + 2H + 2 + 1 + H)\, t_{\mathrm{node}} = (R + 3H + 6)\, t_{\mathrm{node}} \le (4R + 9)\, t_{\mathrm{node}},$$
   since $H \le R + 1$. From $\tau_{L'}$ onward, all lower-layer actions, `Norm_u`, and `Correct_u` are permanently disabled, and all extra guards on modified normal actions hold identically on $L'$. Because $L' \subseteq L$, every execution suffix starting at or after $\tau_{L'}$ is an execution of $T_r|L'$ (hence of $T_r|L$). $\square$

---

## 4. Simultaneous Distributed Daemon Separation (`NO` on $K_2$)

**Proposition 2.** *Outside VAG97's interleaved model, if a scheduler may execute adjacent nodes simultaneously, then no uniform non-randomized protocol (even with countably infinite state space) stabilizes symmetric $2$-coloring on the $2$-center tree $K_2$.*

*Proof.* Take $T = K_2 = (\{0, 1\}, \{\{0, 1\}\})$ with $S = \{0, 1\}$, no normal actions (empty transition relation, so every predicate is closed), and $L_{0,1} = L_{1,0} = L = L' = \{(0, 1), (1, 0)\}$. This satisfies symmetry, nontriviality, $L' \neq \emptyset$, closed intersection, and uniformity. Let $\mathcal{A}$ be any uniform non-randomized (deterministic *or* nondeterministic) protocol on $K_2$ with state set $Q$. Start from any identical configuration $(q_0, q_0) \in Q^2$. At each synchronous step $t \ge 0$, the scheduler activates $\{0, 1\}$ simultaneously. Because $\mathcal{A}$ is uniform and both nodes observe the identical pair $(\text{self} = q_t, \text{neighbor} = q_t)$, the same transition $(q_t, q_t) \to q_{t+1}$ is enabled at both nodes; taking that same choice at both nodes preserves $\mathrm{state}(0) = \mathrm{state}(1) = q_{t+1}$ forever. (Note: if no transition is enabled at $(q_t, q_t)$, the execution stays stuck at $(q_t, q_t)$.) Thus the execution never reaches $L = \{(0, 1), (1, 0)\}$. $\square$

*(Remark: by contrast, Lemma 1's height layer $h_u$ still stabilizes synchronously in at most $R + 1$ rounds — so the failure under simultaneous scheduling arises purely from symmetry breaking between the two centers $c_1, c_2$, not from `[KPBG94]`.)*

---

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/varghese-arora-gouda-cjtcs1997-uniform-tree-correction/verify.py
```

Verbatim output (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=5421 | KPBG_TREES=8 KPBG_STATES=2857 | AC_CHECKS=7 | TRANSIENT_GUARD_OK=1 | TPP_ROUNDS=4,6,4,5 | RESET_WAVE_OK=1 K2_SYNC_RULES_FAIL=16 | ALL_CHECKS_PASSED
```

[verify.py](verify.py) (`542` lines) uses strictly pure-integer arithmetic: `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=[]`, `open_calls=[6]`, `nodes=5421`. It checks:
- exhaustive `[KPBG94]` acyclicity, unique fixed point $=$ iterative leaf-peeling $h^*$, and synchronous convergence $\le R + 1$ across `8` trees (`K_1, P_2, P_3, P_4, P_5, K_{1,3}`, bicenter `ext1`, unique-center `ext2`; `2,857` total states);
- all `4` initial `BreakTie` rank pairs on $K_2$;
- exact equality $B_u^* = \{s|u : s \in L'\}$ against brute-force enumeration on `7` tree/predicate pairs (incl. `K_1`, non-arc-consistent chain, and asymmetric root/degree-dependent predicates using strictly $1$-hop `p_w = nil` and `d_w`);
- transient `Correct_u` empty-effect guard (`TRANSIENT_GUARD_OK=1`);
- end-to-end 7-variable `T^{++}` stabilization from heavily corrupted states (incl. cyclic `p_u = [1, 2, 3, 0]`) on `2`-coloring ($P_4$), chain ($P_5$), and Arora–Gouda Reset ($P_4$ and `ext2`) within $\le 4R + 9$ rounds (`4, 6, 4, 5`), plus a full `init -> reset -> normal` wave on `ext2` preserving $L_{u, p_u}$ after every move and flipping `sbit` $0 \to 1$;
- exhaustive $K_2$ simultaneous-daemon failure across all `16/16` deterministic uniform 2-state rules.

Strict word-boundary audited keyword lines in `verify.py`: `L6` (`open` call), `L10`–`L18` (`banned` string set: `float`, `complex`, `pow`, `round`, `eval`, `exec`, `compile`, `divmod`, `__import__`), `L39` (`"float"`, `"complex"` type-name check), `L43` (`"open"` attribute check), `L46` (`"open"` func-id check), and `L49` (`"open"` assertion message) — all inside `ast_self_audit`. Substring-only hits: `L20`/`L47`–`L48` (`open_calls`), and `round` (`L308`, `L310`, `L344`).

## Disclaimers & Scope

This proof is **not** peer-reviewed and **not** formally verified in Lean 4 or Coq. It resolves the conjecture in VAG97's exact interleaved shared-memory timed I/O automaton model (with disclosed assumptions: uniform schema $(T, \mathcal{L})$, global satisfiability $L' \neq \emptyset$, locally identified neighbor ports, and $h_u \in \{0, \dots, M\}$ with $M \ge R$ for fixed $T$ or uncapped $h_u \in \mathbb{N}$). Strictly $O(1)$-state protocols independent of $\mathrm{diam}(T)$ are not addressed.
