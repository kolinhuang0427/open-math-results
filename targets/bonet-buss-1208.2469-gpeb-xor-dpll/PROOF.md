# Polynomial-Time Greedy, Unit-Propagating CDCL Without Restarts for $\mathrm{GPeb}^{k\oplus}(G)$

**Status:** Complete affirmative settlement of the open conjecture of Bonet, Buss, and Johannsen (*arXiv:1208.2469v1*, §5 L2176–2179; *JAIR* **49** (2014), §1 p. 672).

---

## Main Result

### Exact Conjecture Settled

In *Improved Separations of Regular Resolution from Clause Learning Proof Systems*, Maria Luisa Bonet, Sam Buss, and Jan Johannsen proved that the guarded xor-ified pebbling tautologies $\mathrm{GPeb}^{k\oplus}(G)$ (introduced by Urquhart 2011 to require exponential-size regular resolution refutations) admit polynomial-size `regRTI` and pool resolution refutations (*JAIR* **49** (2014), Theorem 10), and that the guarded graph tautologies $\mathrm{GGT}_n$ admit polynomial-time greedy, unit-propagating CDCL refutations without restarts (*JAIR* **49** (2014), Theorem 31; *arXiv:1208.2469v1*, Theorem `DPLLpolySizeThm`). They posed the following open conjecture:

> **Published statement (*JAIR* 49 (2014), §1, p. 672, `doi:10.1613/jair.4260`):**
> *"We conjecture that the guarded xor-ified pebbling tautologies $\mathrm{GPeb}^{k\oplus}$ can also be refuted by polynomial size greedy and unit propagating CDCL without restarts."*
>
> **Preprint statement (`arXiv:1208.2469v1`, §5, lines 2176–2179):**
> *"We conjecture that, analogously to Theorem `DPLLpolySizeThm`, the $\mathrm{GPeb}^{k\oplus}(G)$ principles can be shown unsatisfiable by polynomial size, greedy, unit propagating DPLL clause learning; however, we have not attempted to prove this."*

We prove this conjecture affirmatively for **every** pointed DAG $G$, **every** xor-ification parameter $k = k(n) \ge 1$, and **every** valid guard function $\rho$.

---

### Theorem 1 (Main Theorem)

*Let $G = (V, E)$ be any pointed DAG on $n = |V|$ vertices, let $k \ge 1$ be any integer, and let $\rho : \mathrm{Peb}^{k\oplus}(G) \to \{x_{v,i} : v \in V,\, 1 \le i \le k\}$ be any valid guard function ($\rho(C) \notin \mathrm{var}(C)$ for every $C \in \mathrm{Peb}^{k\oplus}(G)$). Let $M = |\mathrm{GPeb}^{k\oplus}(G)|$. Then there is a deterministic greedy, unit-propagating CDCL procedure without restarts (in the exact model of Bonet–Buss–Johannsen, JAIR 49 (2014), §5, p. 696) that refutes $\mathrm{GPeb}^{k\oplus}(G)$ with:*

1. **For $k = 1$:** *at most $n$ conflicts (and $n$ decisions), maximum decision depth at most $1$, zero garbage collection ($\Delta^- = \emptyset$), and runtime polynomial in $M = 2(n+1)$ (the multiset clause count of $\Gamma$, with deduplicated set cardinality $|\Gamma| \in [n+1, 2(n+1)] = \Theta(n)$).*
2. **For all $k \ge 2$:**
   - *strictly fewer than $\frac{3}{2} M^3$ conflicts (and equally many decisions; also bounded by $n^2 \cdot 2^{9k}$),*
   - *active learned clause database size $|\Delta| \le 2M$ at every step,*
   - *at most $n + 2$ learned clauses and at most $nk + 1$ binary resolution steps per conflict (each learned clause derived by an explicit conflict-graph input-resolution chain from $\Gamma \cup \Delta$), and*
   - *total running time strictly polynomial in $M = |\mathrm{GPeb}^{k\oplus}(G)|$: $O(M^4 nk) = O(M^5)$ with literal occurrence lists, and $O(M^4 n^2 k^2) = O(M^6)$ even under naive linear-scan unit propagation.*

*Furthermore, the conflict and proof bounds hold under **arbitrary** (even adversarial) clause-scanning orders during greedy unit propagation.*

**Model Alignment Note.** In the published paper (*JAIR* **49** (2014), §5, pp. 695–700), Bonet, Buss, and Johannsen defined greedy, unit-propagating CDCL without restarts explicitly on p. 696 (including clause garbage collection $\Delta \leftarrow \Delta \setminus \Delta^-$) and used this exact model to prove Theorem 31 for $\mathrm{GGT}_n$ (where at each unfinished clause stage, only previously learned transitivity clauses $T_{i,j,k}$ remain in $\Delta$). Our algorithm operates in this exact *JAIR* 2014 §5 p. 696 model, permanently retaining only unguarded pebbling clauses $\Delta_{\text{perm}} \subseteq \mathrm{Peb}^{k\oplus}(G)$ and garbage-collecting temporary stack and local memoization clauses upon backtracking out of their scope. (We note explicitly that removing garbage collection altogether—i.e., a static no-deletion `regWRTI` proof, which BBJ themselves removed from the published *JAIR* version—is not claimed here; see §6 for the exact reason.)

---

## 1. Preliminaries: $\mathrm{GPeb}^{k\oplus}(G)$ and the Exact CDCL Model

### 1.1 Pointed DAGs and $\mathrm{GPeb}^{k\oplus}(G)$ (*JAIR* 49 (2014), Defs. 6–9 & 14)

- A **pointed DAG** $G = (V, E)$ is a finite directed acyclic graph with $|V| = n$ vertices, a **unique sink** $t \in V$ (every vertex $v \in V$ has a directed path to $t$, and $t$ has outdegree $0$), such that every vertex $v \in V$ has indegree either $0$ (a *source*) or $2$ (an *internal* vertex with two distinct immediate predecessors). Fix a topological ordering $V = \{0, 1, \dots, n - 1\}$ so that every edge $(u, v) \in E$ satisfies $u < v$ and the unique sink is $t = n - 1$.
- For each vertex $v \in V$ and integer $k \ge 1$, introduce $k$ Boolean variables $x_{v,1}, \dots, x_{v,k}$. Write $x_{v,j}^1 := x_{v,j}$ and $x_{v,j}^{-1} := \overline{x}_{v,j}$.
  - $x_v^{k\oplus}$ is the set of $2^{k-1}$ clauses $x_{v,1}^{i_1} \lor \dots \lor x_{v,k}^{i_k}$ having an **even** number of $-1$ signs (falsified precisely by the $2^{k-1}$ **parity-$0$** assignments to $(x_{v,1},\dots,x_{v,k})$, i.e., those with $\bigoplus_{j=1}^k x_{v,j} = 0$).
  - $\overline{x}_v^{k\oplus}$ is the set of $2^{k-1}$ clauses $x_{v,1}^{i_1} \lor \dots \lor x_{v,k}^{i_k}$ having an **odd** number of $-1$ signs (falsified precisely by the $2^{k-1}$ **parity-$1$** assignments to $(x_{v,1},\dots,x_{v,k})$, i.e., those with $\bigoplus_{j=1}^k x_{v,j} = 1$).
  - Following BBJ's convention, for any vertex $v$, an uppercase letter $V$ (or $V'$) denotes a clause in $x_v^{k\oplus}$ (falsified by a parity-$0$ assignment to $v$), while $\overline{V}$ (or $\overline{V}'$) denotes a clause in $\overline{x}_v^{k\oplus}$ (falsified by a parity-$1$ assignment to $v$).
- The **xor-ified pebbling formula** $\mathrm{Peb}^{k\oplus}(G)$ consists of:
  - $(\alpha)$ for each source $s \in V$: all $2^{k-1}$ clauses $S \in x_s^{k\oplus}$;
  - $(\beta)$ for each internal vertex $v \in V$ with immediate predecessors $a, b$: all $2^{3(k-1)}$ clauses $\overline{A} \lor \overline{B} \lor V$ with $\overline{A} \in \overline{x}_a^{k\oplus}$, $\overline{B} \in \overline{x}_b^{k\oplus}$, $V \in x_v^{k\oplus}$;
  - $(\gamma)$ for the unique sink $t$: all $2^{k-1}$ clauses $\overline{T} \in \overline{x}_t^{k\oplus}$.
  Let $\mathrm{Peb}_{\alpha\beta}^{k\oplus}(G)$ denote the $(\alpha)$ and $(\beta)$ clauses of $\mathrm{Peb}^{k\oplus}(G)$ (omitting $(\gamma)$).
- A **valid guard function** is any map $\rho : \mathrm{Peb}^{k\oplus}(G) \to \{x_{v,j} : v \in V,\, 1 \le j \le k\}$ such that $\rho(C) \notin \mathrm{var}(C)$ for all $C \in \mathrm{Peb}^{k\oplus}(G)$. The **guarded xor-ified pebbling formula** is
  $$\Gamma := \mathrm{GPeb}^{k\oplus}(G) = \bigl\{\, C \lor \rho(C),\; C \lor \overline{\rho(C)} \;:\; C \in \mathrm{Peb}^{k\oplus}(G) \,\bigr\}.$$
- For a vertex $w \in V$ and a subset $U \subseteq V \setminus \{w\}$, let $H = (G \upharpoonright w)[U]$ denote the set of vertices $v \in V$ from which there is a directed path to $w$ whose vertices *other than its start vertex $v$* avoid $U$ (equivalently, the vertices reaching $w$ after deleting all incoming edges into $U$). Write $H_{\text{int}} := H \setminus (U \cup \{w\})$. Vertices $U = \{u_1, \dots, u_\ell\}$ are **independent ancestors of $w$** if for every $u_i \in U$ there is a directed path from $u_i$ to $w$ avoiding $U \setminus \{u_i\}$.

### Proposition 1 (Exact Formula Size Lower Bounds)

*Let $G$ be a pointed DAG on $n$ vertices admitting a valid guard function $\rho$, with $n_{\text{src}}$ sources and $n_{\text{int}} = n - n_{\text{src}}$ internal vertices. Let $M_{\text{peb}} = |\mathrm{Peb}^{k\oplus}(G)|$ and $M = 2 M_{\text{peb}}$ (noting that for all $k \ge 2$, every clause $C \lor \pm\rho(C) \in \Gamma$ has a unique singleton-vertex variable $\rho(C)$ while every vertex of $C$ contributes all $k \ge 2$ variables, so all $2 M_{\text{peb}}$ clauses of $\Gamma$ are strictly pairwise distinct as sets, i.e., $|\Gamma| = M$; for $k = 1$, two mutually guarded source clauses such as $x_{s_1} \lor x_{s_2}$ and $x_{s_2} \lor x_{s_1}$ can coincide as sets, so $M = 2(n+1)$ is the multiset clause count with deduplicated set cardinality $|\Gamma| \in [n+1, 2(n+1)] = \Theta(n)$). Then:*
1. $n \ge 4$ *and* $n_{\text{int}} \ge \max\!\bigl(2, \lceil (n-1)/2 \rceil\bigr) \ge \frac{3}{8} n$.
2. *For all $k \ge 2$:*
   $$M = 2\bigl((n_{\text{src}} + 1)\cdot 2^{k-1} + n_{\text{int}}\cdot 2^{3(k-1)}\bigr) \ge \frac{3}{32}\, n \cdot 2^{3k} \qquad \text{and} \qquad M > 2^{3k-1}.$$

*Proof.* Every vertex $v \in V \setminus \{t\}$ has outdegree at least $1$ (since $t$ is the unique sink of the finite acyclic graph $G$), so $|E| = \sum_{v \in V} \mathrm{outdeg}(v) \ge n - 1$. On the other hand, every vertex has indegree $0$ or $2$, so $|E| = 2 n_{\text{int}}$. Hence $2 n_{\text{int}} \ge n - 1$, giving $n_{\text{int}} \ge \lceil (n - 1)/2 \rceil$.

Can $n \le 3$ admit a valid guard function $\rho$?
- If $n = 1$, then $t$ is a source and every clause $C \in x_t^{k\oplus}$ uses all $k$ variables of the formula, leaving no variable outside $\mathrm{var}(C)$.
- If $n = 2$, $2 n_{\text{int}} \ge 1 \implies n_{\text{int}} \ge 1$, impossible since an internal vertex requires two distinct predecessors.
- If $n = 3$, then $n_{\text{int}} = 1$ (only $t$ is internal, with the two sources as predecessors), so every $(\beta)$-clause uses all $3k$ variables of the formula, leaving no valid guard variable.

Thus $n \ge 4$, whence $n_{\text{int}} \ge \lceil (n-1)/2 \rceil \ge 2$ and $\frac{n_{\text{int}}}{n} \ge \frac{n-1}{2n} \ge \frac{3}{8}$. Finally, for $k \ge 2$:
$$M = 2(n_{\text{src}} + 1)2^{k-1} + 2 n_{\text{int}} 2^{3k-3} \ge 2 \cdot \frac{3n}{8} \cdot 2^{3k-3} = \frac{3}{32} n \cdot 2^{3k},$$
and since $n_{\text{int}} \ge 2$ and $n_{\text{src}} \ge 2$, $M \ge 2 \cdot 3 \cdot 2^{k-1} + 4 \cdot 2^{3k-3} = 3 \cdot 2^k + 2^{3k-1} > 2^{3k-1}$. $\square$

---

### 1.2 Exact CDCL Without Restarts Model (*JAIR* 49 (2014), §5, p. 696)

Given input CNF $\Gamma$, the solver maintains a decision stack of literals assigned $\mathrm{True}$ and a database $\Delta$ of learned clauses (initially $\Delta := \emptyset$):

```text
Loop:
  1. If unit propagation from Gamma U Delta yields a contradiction,
       Halt: Gamma is unsatisfiable.
  2. Else if unit propagation from the assigned decision literals and Gamma U Delta
     yields a contradiction,
       Infer zero or more clauses by input resolution based on the conflict,
       and add them to Delta.                                     (Learning)
       Select Delta^- subseteq Delta, and set Delta := Delta \ Delta^-. (Garbage collection)
       Unassign the last decision literal (and all literals propagated at that level). (Backtracking)
  3. Else if all variables are assigned,
       Halt: Gamma is satisfiable.
  4. Else
       Choose an unassigned literal and push it onto the decision stack as True. (Decision)
```

Notice the strict rules enforced at every iteration:
- **Greedy unit propagation:** Step 4 (making a decision) is permitted *only* when full unit propagation over **all** of $\Gamma \cup \Delta$ has reached fixpoint without conflict.
- **Zero restarts:** Step 2 unassigns *only* the single top decision literal on the stack (decreasing decision depth by exactly $1$).
- **Conflict-based input resolution:** Every clause learned at Step 2 is derived by a linear input-resolution chain $[C_0, C_1, \dots, C_m]$ with every premise $C_i \in \Gamma \cup \Delta$, resolving sequentially on a single clashing variable per step (all resolvents non-tautological), and yielding a clause falsified by the current trail.

### 1.3 Subsumption-Clean Current-Level Conflict Analysis

Whenever $\Delta$ contains a permanently learned unguarded clause $D \in \Delta_{\text{perm}} \subseteq \mathrm{Peb}^{k\oplus}(G)$, its two guarded copies $D \lor y, D \lor \overline{y}$ remain in $\Gamma$. Under an arbitrary (even adversarial) unit-propagation scan order, unit propagation might record a subsumed clause $D \lor \ell_y \in \Gamma$ (with $\ell_y \in \{y, \overline{y}\}$) as the conflict clause or as the reason clause of a propagated literal $\ell$.

**Subsumption-Clean Reason Substitution:** For any clause $C \in \Gamma$, define
$$\mathrm{clean}(C) := \begin{cases} D & \text{if } C = D \lor \ell_y \in \Gamma \text{ with } D \in \Delta_{\text{perm}} \subseteq \Delta, \\ C & \text{otherwise.} \end{cases}$$

**Claim 1.1 (Validity of Subsumption-Clean Conflict Chains).** *Suppose unit propagation halts in conflict at decision level $d \ge 1$ with trail $\tau$ and conflict clause $C^* \in \Gamma \cup \Delta$. Starting from $R_0 = \mathrm{clean}(C^*)$ and walking $\tau$ backwards strictly across decision level $d$: whenever a propagated literal $(\ell, d, \mathrm{rsn})$ has $\overline{\ell} \in R_j$, let $C' = \mathrm{clean}(\mathrm{rsn}) \in \Gamma \cup \Delta$.*
- *If $\ell \notin C'$, then $C'$ is already falsified by $\tau$ strictly prior to $\ell$ on $\tau$; restart the backward walk from $C'$ (which can happen at most once per trail element).*
- *If $\ell \in C'$, resolve $R_{j+1} = \mathrm{Res}(R_j, C', |\ell|)$.*

*Then every intermediate clause $R_j$ (and the final clause) is validly derived by an input-resolution chain from $\Gamma \cup \Delta$, is falsified by $\tau$, and contains no guard variable $y$ introduced solely by a subsumed clause $D \lor \ell_y \in \Gamma$ with $D \in \Delta_{\text{perm}}$.*

*Proof.* Because $C' \subseteq \mathrm{rsn}$ and $\mathrm{rsn}$ propagated $\ell$, every literal in $C' \setminus \{\ell\}$ was already falsified on $\tau$ strictly before $\ell$ was assigned. If $\ell \notin C'$, then $C'$ itself is already falsified strictly before $\ell$, so restarting at $C'$ strictly moves backward along $\tau$ and terminates. If $\ell \in C'$, then every literal of $R_j \setminus \{\overline{\ell}\}$ and every literal of $C' \setminus \{\ell\}$ is falsified by $\tau$, so $|\ell|$ is the *unique* clashing variable between $R_j$ and $C'$, the resolvent $R_{j+1}$ is non-tautological and falsified by $\tau$, and $C' \in \Gamma \cup \Delta$. $\square$

---

## 2. Base Case $k = 1$: Topological Sweep at Decision Depth $1$

### Proposition 2 (Exact Settlement for $k = 1$)

*For $k = 1$, every $\mathrm{GPeb}^{1\oplus}(G)$ is refuted by greedy, unit-propagating CDCL without restarts in at most $n$ conflicts, maximum decision depth $1$, and zero garbage collection ($\Delta^- = \emptyset$).*

*Proof.* For $k = 1$, each vertex $v \in \{0, \dots, n - 1\}$ has a single variable $x_v$, and $\mathrm{Peb}^{1\oplus}(G) = \mathrm{Peb}(G)$ has clauses $\{x_s\}$ for sources $s$, $\{\overline{x}_a, \overline{x}_b, x_v\}$ for internal $v$ with predecessors $a, b < v$, and $\{\overline{x}_t\}$ for the sink $t = n - 1$.

We sweep $v = 0, 1, \dots, n - 1$ in topological order, maintaining the invariant at decision level $0$: **unless level-$0$ unit propagation has already derived a contradiction, every $u < v$ is assigned $x_u = \mathrm{True}$ at decision level $0$.**

At step $v$ (decision level $0$):
1. If level-$0$ unit propagation has already halted with a contradiction, we are done.
2. If $x_v$ is already assigned $\mathrm{True}$ at level $0$, advance to $v + 1$.
3. Can $x_v$ be assigned $\mathrm{False}$ at level $0$ without contradiction? No: letting $D_v \in \mathrm{Peb}_{\alpha\beta}(G)$ be the unique $(\alpha)$ or $(\beta)$ clause for $v$ and $y_v = \rho(D_v)$, every literal of $D_v$ is falsified at level $0$ (by the invariant on predecessors $a, b < v$ together with $x_v = \mathrm{False}$). Hence $D_v \lor y_v$ and $D_v \lor \overline{y}_v$ in $\Gamma$ immediately force a level-$0$ contradiction!
4. Otherwise $x_v$ is unassigned at level $0$. Decide $\overline{x}_v$ (setting $x_v = \mathrm{False}$) at decision level $1$. By the same reasoning, all literals of $D_v$ are now falsified at levels $\le 1$, so $D_v \lor y_v$ and $D_v \lor \overline{y}_v$ immediately trigger a conflict under unit propagation at decision level $1$.
5. Apply current-level (level-$1$) conflict-graph input resolution (Claim 1.1) to eliminate all level-$1$ propagated literals, obtaining a clause $C_v \subseteq \{x_v\} \cup F_0$ where every literal of $F_0$ is falsified at decision level $0$. Add $C_v$ to $\Delta$ (with $\Delta^- = \emptyset$) and backtrack to level $0$.
   - If $x_v \notin C_v$, then $C_v$ is falsified at level $0$, so level-$0$ unit propagation immediately derives UNSAT.
   - If $x_v \in C_v$, then $C_v$ is unit on $x_v$ at level $0$ and immediately propagates $x_v = \mathrm{True}$ at level $0$, restoring the invariant for $v + 1$.

Once $v = t = n - 1$ has $x_t = \mathrm{True}$ at level $0$, the two guarded sink clauses $\{\overline{x}_t, y_t\}, \{\overline{x}_t, \overline{y}_t\} \in \Gamma$ immediately force a level-$0$ contradiction (UNSAT). Each vertex incurs at most $1$ decision and $1$ conflict, all at depth $1$, with zero garbage collection. $\square$

---

## 3. Structural Invariants, Vertex-Atomicity, and Non-$H$ Quarantine ($k \ge 2$)

Fix $k \ge 2$. Our CDCL algorithm starts at the root by exploring a complete binary decision tree of height $k$ over the sink variables $x_{t,1}, \dots, x_{t,k}$ (ordering each parity-$1$ leaf before its sibling parity-$0$ leaf at bit $k$). Every parity-$1$ leaf falsifies a sink clause $\overline{T} \in \overline{x}_t^{k\oplus}$ and therefore immediately conflicts on $\overline{T} \lor \rho(\overline{T})$ and $\overline{T} \lor \overline{\rho(\overline{T})}$. Every parity-$0$ leaf enters the recursive procedure `SOLVE_LEAF`$(w, U, P_0, P_1)$ with initial state $(w, U, P_0, P_1) = (t, \emptyset, \{t\}, \emptyset)$.

At every moment outside `REFUTE`, the learned database partitions as $\Delta = \Delta_{\text{perm}} \cup \Delta_{\text{stack}}$, where:
- $\Delta_{\text{perm}} \subseteq \mathrm{Peb}^{k\oplus}(G)$ consists of permanently learned unguarded pebbling clauses (never deleted), and
- $\Delta_{\text{stack}}$ consists of temporary asserting clauses learned from completed left branches of active ancestor decision nodes on the current search path. Whenever backtracking pops decision level $d$, every clause in $\Delta_{\text{stack}}$ recorded at level $d$ (as well as any $\Delta_{\text{refute}}$ clauses from a finished `REFUTE` call at level $d$) is deleted via garbage collection $\Delta^-$ immediately after being available to resolve the conflict at level $d$.

### 3.1 The Four Structural Invariants at Every Unfinished Leaf

Whenever `SOLVE_LEAF`$(w, U, P_0, P_1)$ is entered (not in conflict), let $\tau_L$ be the current trail and $L$ the set of literals falsified by $\tau_L$. Set $H := (G \upharpoonright w)[U]$ and $H_{\text{int}} := H \setminus (U \cup \{w\})$. The solver maintains:

- **(Inv 1 — Stack Quiescence):** Every clause in $\Delta \setminus \Delta_{\text{perm}}$ is already **satisfied** by $\tau_L$.
- **(Inv 2 — Vertex-Atomicity and Parity Partition):** Every vertex $v \in V$ has either all $k$ of its variables assigned in $\tau_L$ or all $k$ unassigned. The assigned vertices partition into $P_0$ (assigned parity $0$) and $P_1$ (assigned parity $1$), with $w \in P_0$ and $U \subseteq P_1$.
- **(Inv 3 — Clean Subgraph):** The vertices of $U$ are independent ancestors of $w$ in $G$, and $H_{\text{int}}$ is disjoint from $P_0 \cup P_1$ (so every variable of every $v \in H_{\text{int}}$ is unassigned in $\tau_L$).
- **(Inv 4 — Universal Parity-$0$ Path-Avoidance):** For every vertex $z \in P_0 \setminus \{w\}$, there exists a directed path in $G$ from $w$ to $z$ that avoids every vertex of $P_1$.

At the root's parity-$0$ leaves $(t, \emptyset, \{t\}, \emptyset)$: (Inv 1) holds because each clause in $\Delta_{\text{stack}}$ just propagated the negated decision literal that satisfies it; (Inv 2) holds by Lemma 1 below; (Inv 3) holds since $H_{\text{int}} = V \setminus \{t\}$ is unassigned; (Inv 4) holds vacuously since $P_0 \setminus \{t\} = \emptyset$.

### Lemma 1 (Vertex-Atomicity of Unit Propagation for $k \ge 2$)

*Suppose $k \ge 2$, every clause in $\Delta \setminus \Delta_{\text{perm}}$ is satisfied by the current trail $\tau$, and every vertex $u \in V$ has either all $k$ variables assigned or all $k$ unassigned, except possibly one active vertex $v \in V$ which has $0 \le j \le k - 1$ variables assigned. Then:*
1. *No clause $C \in \Gamma \cup \Delta$ can unit-propagate any variable of a vertex $u \neq v$, except when some $D \in \mathrm{Peb}^{k\oplus}(G)$ has all its literals falsified and $D \lor \ell_y \in \Gamma$ propagates its unassigned guard $\ell_y \in \{y, \overline{y}\}$—in which case the twin clause $D \lor \overline{\ell}_y \in \Gamma$ is immediately falsified, halting propagation in a **conflict** at the current decision level.*
2. *Consequently, whenever unit propagation terminates **without conflict** after assigning one or more variables of $v$, only variables of $v$ (specifically, when $j = k - 1$, the single remaining variable of $v$) can be propagated.*

*Proof.* Inspect every clause $C \in \Gamma \cup \Delta$:
- If $C \in \Delta \setminus \Delta_{\text{perm}}$, $C$ is already satisfied by $\tau$ and cannot propagate.
- If $C = D \in \Delta_{\text{perm}} \subseteq \mathrm{Peb}^{k\oplus}(G)$: if $D$ contains any completely unassigned vertex $u \neq v$, then $D$ has all $k \ge 2$ literals of $u$ unassigned and cannot be unit. Otherwise every vertex in $D$ is completely assigned or equals $v$. If $v \notin D$, then all literals of $D$ were already assigned before touching $v$ (so $D$ was already satisfied or would already have conflicted). If $v \in D$, then the unassigned literals of $D$ are precisely the $k - j$ unassigned variables of $v$; thus $D$ can be unit only when $j = k - 1$, propagating $v$'s $k$-th variable.
- If $C = D \lor \ell_y \in \Gamma$ with $D \in \mathrm{Peb}^{k\oplus}(G)$ and $\ell_y \in \{y, \overline{y}\}$ for $y = \rho(D) \notin \mathrm{var}(D)$:
  - If $D$ touches any completely unassigned vertex $u \neq v$, then $D$ has $\ge k \ge 2$ unassigned literals, so $C$ cannot be unit.
  - If $v \in D$ and $j \le k - 2$, then $D$ has $k - j \ge 2$ unassigned literals, so $C$ cannot be unit.
  - If $v \in D$ and $j = k - 1$, then $D$ has $1$ unassigned literal (the $k$-th variable of $v$); hence $C = D \lor \ell_y$ can be unit only if $\ell_y$ is already falsified, propagating the $k$-th variable of $v$.
  - If all literals of $D$ are falsified: if $y$ is already assigned then one of $D \lor y, D \lor \overline{y}$ is falsified (conflict); if $y$ is unassigned then $D \lor \ell_y$ propagates $\ell_y$ and its twin $D \lor \overline{\ell}_y \in \Gamma$ is immediately falsified, guaranteeing a conflict at the current decision level.

Once $v$'s $k$-th bit is assigned ($j = k$), applying the exact same case analysis with no half-assigned vertex ($j = 0$) shows that no non-guard variable can propagate, and any guard propagation immediately forces a conflict. By induction on propagation steps, (1) and (2) hold for the entire unit-propagation closure. $\square$

### Lemma 2 (Non-$H$ Quarantine Theorem)

*Suppose $(w, U, P_0, P_1)$ satisfies (Inv 1)–(Inv 4), with $H = (G \upharpoonright w)[U]$ and $H_{\text{int}} = H \setminus (U \cup \{w\})$. Let $D \in \mathrm{Peb}^{k\oplus}(G) \setminus \mathrm{Peb}_{\alpha\beta}^{k\oplus}(H)$ be any pebbling clause whose head vertex does not lie in $H_{\text{int}} \cup \{w\}$ (or which is a $(\gamma)$-clause). Then **either**:*
1. *$D$ is already satisfied by $\tau_L$, **or***
2. *$D$ contains all $k$ literals of some vertex $x \notin H \cup P_0 \cup P_1$.*

*Consequently, throughout any partial assignment extending $\tau_L$ that assigns only variables of $H_{\text{int}}$, no non-$H$ clause $D$ (nor either of its guarded copies $D \lor \pm \rho(D) \in \Gamma$) can ever become unit or falsified.*

*Proof.* There are three cases for $D \in \mathrm{Peb}^{k\oplus}(G) \setminus \mathrm{Peb}_{\alpha\beta}^{k\oplus}(H)$:
1. **$D \in \overline{x}_t^{k\oplus}$ is a $(\gamma)$-clause.** By construction of the root tree, the sink $t$ always belongs to $P_0$ (parity $0$). Every clause in $\overline{x}_t^{k\oplus}$ is satisfied by every parity-$0$ assignment to $t$, so $D$ is satisfied by $\tau_L$.
2. **$D \in x_v^{k\oplus}$ is an $(\alpha)$-clause for a source $v \notin H_{\text{int}} \cup \{w\}$.**
   - If $v \in P_1$ (in particular if $v \in U$): $v$ has parity $1$, so $D \in x_v^{k\oplus}$ is satisfied by $\tau_L$.
   - Can $v \in P_0 \setminus \{w\}$? By (Inv 4), there is a directed path from $w$ to $v$ in $G$; since $v \neq w$, this gives $v$ indegree $\ge 1$, contradicting that $v$ is a source.
   - Otherwise $v \notin H \cup P_0 \cup P_1$, so $x := v$ witnesses (2).
3. **$D = \overline{A} \lor \overline{B} \lor V$ is a $(\beta)$-clause for an internal vertex $v \notin H_{\text{int}} \cup \{w\}$ with immediate predecessors $a, b$.**
   - If $v \in P_1$: $V \in x_v^{k\oplus}$ is satisfied by $\tau_L$.
   - If $v \notin P_0 \cup P_1$: then $v \notin H \cup P_0 \cup P_1$ (since $v \notin H_{\text{int}} \cup \{w\}$ and $U \subseteq P_1$), so $x := v$ witnesses (2).
   - Finally, suppose $v \in P_0 \setminus \{w\}$. By (Inv 4), there exists a directed path $\pi$ from $w$ to $v$ in $G$ avoiding all vertices of $P_1$. Let $(x, v)$ be the last edge of $\pi$, so $x \in \{a, b\}$ and $x \notin P_1$.
     - If $x \in P_0$ (which includes the case $x = w$): then $x$ has parity $0$, so the $\overline{x}_x^{k\oplus}$ subclause ($\overline{A}$ or $\overline{B}$) of $D$ is satisfied by $\tau_L$.
     - If $x \notin P_0$: then $x \neq w$ and $x$ is reachable from $w$ in $G$, so $x$ is a proper descendant of $w$. Since every vertex of $H \subseteq G \upharpoonright w$ is $w$ or a proper ancestor of $w$, acyclicity of $G$ implies $x \notin H$. Combined with $x \notin P_0 \cup P_1$, we have $x \notin H \cup P_0 \cup P_1$, witnessing (2).

In case (2), because $x \notin H \cup P_0 \cup P_1$, all $k \ge 2$ variables of $x$ remain unassigned under any extension of $\tau_L$ over $\mathrm{var}(H_{\text{int}})$, so $D$ and $D \lor \pm\rho(D)$ each have at least $k \ge 2$ unassigned literals. $\square$

---

## 4. Case (iv): The Guard-Splitting Subtree $Q(C_0, D)$

At an unfinished leaf $(w, U, P_0, P_1)$ with $H = (G \upharpoonright w)[U]$ and $H_{\text{int}} = H \setminus (U \cup \{w\})$, every clause $D \in \mathrm{Peb}_{\alpha\beta}^{k\oplus}(H)$ that is not already satisfied by $\tau_L$ falls into one of four cases (analogous to *JAIR* 2014, §3, pp. 679–680):
- **Case (i):** $D \in \Delta_{\text{perm}}$ (already permanently learned).
- **Case (ii):** $D \notin \Delta_{\text{perm}}$, and its guard $y = \rho(D)$ is already assigned in $\tau_L$ (so one of $D \lor y, D \lor \overline{y} \in \Gamma$ has its guard literal falsified by $\tau_L$).
- **Case (iii):** $D \notin \Delta_{\text{perm}}$, $y = \rho(D)$ is unassigned in $\tau_L$, and $y \notin \mathrm{var}(H_{\text{int}})$.
- **Case (iv):** $D \notin \Delta_{\text{perm}}$, $y = \rho(D)$ is unassigned in $\tau_L$, and $y \in \mathrm{var}(H_{\text{int}})$.

If **no** clause $D \in \mathrm{Peb}_{\alpha\beta}^{k\oplus}(H)$ falls into Case (iv), `SOLVE_LEAF` invokes `REFUTE`$(w, W)$ (§5). Otherwise, fix any Case (iv) clause $D \in \mathrm{Peb}_{\alpha\beta}^{k\oplus}(H)$ and run the guard-splitting procedure $Q(C_0, D)$ below.

### 4.1 Specification of $Q(C_0, D)$ (Repairing *JAIR* 2014 Eq. (4))

Notice that at any node of a vertex-branching binary tree (height $k$) on a vertex $v$ with optional target bitstring $\beta^* \in \{0, 1\}^k$: at depth $i \in \{0, \dots, k-1\}$, if we are still on the target path we try $x_{v, i+1} = \beta^*_{i+1}$ first (left branch) and $1 - \beta^*_{i+1}$ second (right branch); off the target path we try parity-$1$ first at bit $k$. Whenever a decision literal $\ell$ at level $d$ is popped after its left subtree conflicts, we:
1. Check if the conflict tip resolves a guarded pair $(C \lor \ell_y, C \lor \overline{\ell}_y) \in \Gamma$ to a new clause $C \in \mathrm{Peb}^{k\oplus}(G) \setminus \Delta_{\text{perm}}$; if so, add $C$ permanently to $\Delta_{\text{perm}}$ via the 2-clause chain $[C \lor \overline{\ell}_y, C \lor \ell_y]$.
2. Derive the current-level cut clause $M_L$ by Claim 1.1, add $M_L$ to $\Delta_{\text{stack}}$, garbage-collect all temporary clauses recorded at level $d + 1$, record $M_L$ for garbage collection at level $d$, and backtrack to level $d$.

There are two cases for the Case (iv) clause $D$:

1. **Source Split ($D = E \in x_e^{k\oplus}$ for source $e \in H_{\text{int}} \cup \{w\}$).**
   Note $e \neq w$ (if $e = w$, then $D$ is already falsified by $\tau_L$ since $D$ is unsatisfied and $w \in P_0$, which would already have caused a conflict before entering `SOLVE_LEAF`). Hence $e \in H_{\text{int}}$.
   - Branch on $e$'s $k$ variables with target bitstring $\beta^*_e$ falsifying $D$.
   - Every parity-$0$ leaf of $e$ falsifies some $E' \in x_e^{k\oplus}$ and conflicts immediately (with the leftmost leaf falsifying $D$ itself!).
   - Every parity-$1$ leaf of $e$ recursively invokes `SOLVE_LEAF`$(w,\; U \cup \{e\},\; P_0,\; P_1 \cup \{e\})$.

2. **Internal Split ($D = \overline{A} \lor \overline{B} \lor E$ for internal $e \in H_{\text{int}} \cup \{w\}$ with predecessors $a, b \in H$).**
   Since $G$ is acyclic, at most one of "$b$ is an ancestor of $a$" and "$a$ is an ancestor of $b$" can hold. **If $b$ is an ancestor of $a$ in $G$, swap the labels of $a$ and $b$** so that $b$ is *not* an ancestor of $a$.

   Define three (possibly overlapping!) restricted-ancestor subsets of $U$:
   $$U_w := \{u \in U : u \in (G \upharpoonright w)[U \cup \{e\}]\}, \qquad U_b := \{u \in U : u \in (G \upharpoonright b)[U]\}, \qquad U_a := \{u \in U : u \in (G \upharpoonright a)[U]\}.$$
   *(Remark: In JAIR 2014 p. 682 Eq. (4), BBJ defined $U_a, U_b, U_w$ as a disjoint partition of $U$, which can leave an unselected $u \in U$ strictly inside $(G \upharpoonright a)[U_a]$ when $u$ has paths to both $a$ and $b$. Taking all restricted ancestors in $U_a, U_b, U_w$ eliminates that defect completely.)*

   Now branch in order $e \to b \to a$ (skipping $e$ if $e = w$, skipping $b$ if $b \in U$, and skipping $a$ if $a \in U$), with target bitstrings $(\beta^*_e, \beta^*_b, \beta^*_a)$ falsifying $D$ along the leftmost path:
   - **Stage $e$ (if $e \neq w$):** Branch on $e$ with target $\beta^*_e$ (parity $0$).
     - At each **parity-$1$** leaf of $e$: invoke `SOLVE_LEAF`$(w,\; U_w \cup \{e\},\; P_0,\; P_1 \cup \{e\})$ (**Type-1 sub-leaf**).
     - At each **parity-$0$** leaf of $e$: proceed to Stage $b$ with updated parity-$0$ set $P_0 \cup \{e\}$.
   - **Stage $b$ (if $b \notin U$):** Branch on $b$ with target $\beta^*_b$ (parity $1$) if still on the target path.
     - At each **parity-$0$** leaf of $b$: invoke `SOLVE_LEAF`$(b,\; U_b,\; P_0 \cup \{e, b\},\; P_1)$ (**Type-2 sub-leaf**).
     - At each **parity-$1$** leaf of $b$: proceed to Stage $a$ with updated parity-$1$ set $P_1 \cup \{b\}$.
   - **Stage $a$ (if $a \notin U$):** Branch on $a$ with target $\beta^*_a$ (parity $1$) if still on the target path.
     - At each **parity-$0$** leaf of $a$: invoke `SOLVE_LEAF`$(a,\; U_a,\; P_0 \cup \{e, a\},\; P_1 \cup \{b\})$ (**Type-3 sub-leaf**).
     - At each **parity-$1$** leaf of $a$: falsifies some $(\beta)$-clause $D' = (\overline{A}', \overline{B}', E')$ for $e$ and conflicts immediately (with the leftmost leaf falsifying $D$ itself!).
   - (If $a \in U$, reaching Stage $a$ already has $e$ parity-$0$ and $a, b$ parity-$1$, so $D'$ is already falsified and conflicts immediately.)

### Lemma 3 (Leftmost-Path Immunity & Permanent Learning of $D$)

*Along the leftmost (target) path of $Q(C_0, D)$ prior to assigning the final bit of the final active vertex ($e$ in the $(\alpha)$ case; the last of $e, b, a$ not in $U \cup \{w\}$ in the $(\beta)$ case):*
1. *No clause in $\Gamma \cup \Delta$ becomes falsified, and no variable of the target path is prematurely forced away from the target bitstring.*
2. *Immediately upon assigning that final target bit, **$D$ is the unique clause of $\mathrm{Peb}^{k\oplus}(G)$ whose literals are all falsified**, its guard $y = \rho(D)$ is still unassigned, and $D \lor y, D \lor \overline{y} \in \Gamma$ immediately force a conflict from which $D$ is permanently added to $\Delta_{\text{perm}}$.*

*Proof.* On the leftmost path of $Q(C_0, D)$, no backtracking has yet occurred inside $Q(C_0, D)$, so by (Inv 1) every clause in $\Delta \setminus \Delta_{\text{perm}}$ is satisfied by $\tau_L$. Thus only clauses in $\Gamma \cup \Delta_{\text{perm}}$ can fire. Moreover, by Lemma 2 (Non-$H$ Quarantine), no clause $C \in \mathrm{Peb}^{k\oplus}(G) \setminus \mathrm{Peb}_{\alpha\beta}^{k\oplus}(H)$ can ever become unit or falsified while assigning only vertices $\{e, b, a\} \subseteq H_{\text{int}}$.

Check every clause $C \in \mathrm{Peb}_{\alpha\beta}^{k\oplus}(H)$ at any intermediate point along the leftmost path (assigning subsets of $\{e, b, a\}$ with $e$ parity-$0$ and $b, a$ parity-$1$):
- **Head vertex $v \notin \{w, e\}$:**
  - If $v \in H_{\text{int}} \setminus \{e, b, a\}$, all $k \ge 2$ variables of $v$ are unassigned.
  - If $v \in \{b, a\}$: once completely assigned, $v$ has parity $1$, satisfying its $x_v^{k\oplus}$ subclause. Before its $k$-th bit is set (specifically at $k - 1$ bits assigned), any $(\alpha)$-clause $S \in x_v^{k\oplus}$ or $(\beta)$-clause for $v$ sharing the first $k - 1$ bits of $\beta^*_v$ is falsified by the parity-$0$ completion of those $k - 1$ bits, so if it becomes unit it propagates the $k$-th bit to parity $1$—which **equals** $\beta^*_{v,k}$ (staying strictly on the target path $\beta^*_v$, never contradicting it!).
- **Head vertex $v = w$ (when $e \neq w$):** Since $e \in H_{\text{int}}$, there is a directed path $\sigma$ from $e$ to $w$ avoiding $U$ (and hence avoiding $P_1$, since $H_{\text{int}} \cap P_1 = \emptyset$). Let $(x', w)$ be the last edge of $\sigma$. Then $x'$ is reachable from $e$ in $H_{\text{int}} \cup \{e\}$.
  - Could $x' \in \{a, b\}$? No, because $a \to e$ and $b \to e$ are edges in $G$, so $e \rightsquigarrow x' \to e$ would form a directed cycle.
  - Since $x' \in H_{\text{int}}$, $x' \notin P_1$. Therefore either $x' \in H_{\text{int}} \setminus \{e, b, a\}$ (whose $k \ge 2$ variables remain unassigned throughout the leftmost path, so no $(\beta)$-clause of $w$ can become unit or falsified), or $x' = e$. In the case $x' = e$: before Stage $e$ reaches $k - 1$ assigned bits, $e$ has at least $2$ unassigned variables so no $(\beta)$-clause of $w$ can be unit or falsified; at bit $k - 1$ of Stage $e$ (if $w$'s other immediate predecessor lies in $U$), any $(\beta)$-clause $(\overline{E}', \overline{C}, W)$ of $w$ sharing the first $k - 1$ bits of $\beta^*_e$ is falsified by the parity-$1$ completion of those $k - 1$ bits, so if it becomes unit it propagates $x_{e, k}$ to parity $0$—which **equals** $\beta^*_{e, k}$, staying strictly on the target path; and once $e$ finishes parity $0$, every $(\beta)$-clause of $w$ is satisfied on $e$. Hence no $(\beta)$-clause of $w$ can ever be falsified or force any bit away from $\beta^*$.
- **Head vertex $v = e$:**
  - Before the final vertex of $\{e, b, a\} \setminus (U \cup \{w\})$ reaches $k - 1$ assigned bits, every clause for $e$ has at least $2$ unassigned literals (on an untouched vertex of $\{e, b, a\}$ or on the remaining $\ge 2$ bits of the active vertex).
  - When the final active vertex $v_{\text{last}}$ has its first $k - 1$ bits assigned to $\beta^*_{v_{\text{last}}}[1..k-1]$: every *other* clause $D' \neq D$ for $e$ sharing the same assignments on the already-set vertices of $\{e, b, a\}$ has the **same parity** on $v_{\text{last}}$ as $D$. Any two distinct $k$-bit strings of the same parity have even Hamming distance $\ge 2$, so they must differ in at least one of the first $k - 1$ coordinates! Hence every $D' \neq D$ for $e$ is **already satisfied** before the $k$-th bit of $v_{\text{last}}$ is set.
  - Meanwhile $D$ itself is not in $\Delta_{\text{perm}}$, and its guard $y = \rho(D)$ lies outside $\mathrm{var}(D) = \mathrm{var}(\{e, b, a\})$ (and in $\mathrm{var}(H_{\text{int}})$), so $y$ is still unassigned! Thus $D \lor y$ and $D \lor \overline{y}$ each have $2$ unassigned literals (the $k$-th bit of $v_{\text{last}}$ and $\pm y$) and cannot prematurely force the $k$-th bit away from $\beta^*$.

Finally, once the $k$-th bit of $v_{\text{last}}$ is assigned to $\beta^*_{v_{\text{last}}, k}$, all literals of $D$ are falsified while $y = \rho(D)$ is unassigned, and no other clause of $\mathrm{Peb}^{k\oplus}(G)$ is falsified. Thus $D \lor y$ and $D \lor \overline{y}$ immediately force a conflict on $y$, and resolving $[D \lor \overline{y}, D \lor y]$ on $y$ permanently learns $D \in \Delta_{\text{perm}}$. (Even under an adversarial UP ordering that propagates additional clauses from $y$ before checking $D \lor \overline{y}$, both $D \lor y$ and $D \lor \overline{y}$ belong to $\Gamma$ with all literals of $D$ falsified on the trail, so $[D \lor y, D \lor \overline{y}]$ is a valid 1-step conflict-based input-resolution derivation of $D$.) $\square$

### Lemma 4 (Preservation of Invariants (Inv 1)–(Inv 4) Across $Q(C_0, D)$)

*Every unfinished sub-leaf $(w', U', P_0', P_1')$ on which $Q(C_0, D)$ invokes `SOLVE_LEAF` satisfies (Inv 1)–(Inv 4).*

*Proof.* (Inv 1) holds at every non-conflicting leaf of $Q(C_0, D)$ because every newly learned clause $M_L \in \Delta_{\text{stack}}$ just propagated the negated decision literal $\overline{\ell}$ that satisfies it, while older stack clauses remain satisfied. (Inv 2) holds by Lemma 1 (Vertex-Atomicity): branching through all $k$ bits of each active vertex leaves only completely assigned vertices, matching $(P_0', P_1')$. It remains to check (Inv 3) and (Inv 4) for each sub-leaf type:

1. **Source split ($D = E$, $e \in H_{\text{int}}$): $(w', U', P_0', P_1') = (w, U \cup \{e\}, P_0, P_1 \cup \{e\})$.**
   - *Independence:* $e \in H_{\text{int}}$ has a path to $w$ avoiding $U$. Each $u \in U$ has a path to $w$ avoiding $U \setminus \{u\}$; since $e$ is a source (indegree $0$) and $e \neq u$, this path cannot visit $e$. Thus $U \cup \{e\}$ are independent ancestors of $w$.
   - *Clean subgraph (Inv 3):* $H'_{\text{int}} = (G \upharpoonright w)[U \cup \{e\}] \setminus (U \cup \{e, w\}) \subseteq H_{\text{int}} \setminus \{e\}$, disjoint from $P_0 \cup P_1 \cup \{e\}$.
   - *Path-avoidance (Inv 4):* For any $z \in P_0 \setminus \{w\}$, by (Inv 4) for $C_0$ there is a path $\pi$ from $w$ to $z$ avoiding $P_1$. Since $e$ is a proper ancestor of $w$ and every vertex of $\pi$ is reachable from $w$, acyclicity gives $e \notin \pi$, so $\pi$ avoids $P_1 \cup \{e\}$.

2. **Internal split, Type 1 ($e \neq w$, $e$ parity-$1$): $(w', U', P_0', P_1') = (w, U_w \cup \{e\}, P_0, P_1 \cup \{e\})$.**
   - *Independence:* $e \in H_{\text{int}}$ has a path to $w$ avoiding $U \supseteq U_w$. Every $u \in U_w$ by definition has a path to $w$ avoiding $(U \setminus \{u\}) \cup \{e\} \supseteq (U_w \setminus \{u\}) \cup \{e\}$.
   - *Clean subgraph (Inv 3):* Take any $v \in H'_{\text{int}} = (G \upharpoonright w)[U_w \cup \{e\}] \setminus (U_w \cup \{e, w\})$, and let $\pi$ be a path from $v$ to $w$ avoiding $U_w \cup \{e\}$ (except possibly at $v$). Could $\pi$ contain any vertex of $U \setminus U_w$? Suppose so, and let $u^*$ be the *last* vertex of $U$ along $\pi$ (closest to $w$). Then the suffix of $\pi$ from $u^*$ to $w$ avoids both $U \setminus \{u^*\}$ and $e$, implying $u^* \in U_w$ by definition of $U_w$—contradiction! Hence $\pi$ avoids all of $U \cup \{e\}$, so $v \in H_{\text{int}} \setminus \{e\}$, disjoint from $P_0 \cup P_1 \cup \{e\}$.
   - *(Inv 4):* Identical to the source split: $e$ is a proper ancestor of $w$, so no $P_1$-avoiding path from $w$ to $z \in P_0 \setminus \{w\}$ can visit $e$.

3. **Internal split, Type 2 ($b \notin U$, $e$ parity-$0$, $b$ parity-$0$): $(w', U', P_0', P_1') = (b, U_b, P_0 \cup \{e, b\}, P_1)$.**
   - *Independence:* Every $u \in U_b$ by definition has a path to $b$ avoiding $U \setminus \{u\} \supseteq U_b \setminus \{u\}$.
   - *Clean subgraph (Inv 3):* Take any $v \in H'_{\text{int}} = (G \upharpoonright b)[U_b] \setminus (U_b \cup \{b\})$, with path $\pi$ from $v$ to $b$ avoiding $U_b$. By the same last-vertex argument, $\pi$ cannot visit any vertex of $U \setminus U_b$, so $\pi$ avoids all of $U$. Concatenating $\pi$ with a $U$-avoiding path from $b$ to $w$ (since $b \in H_{\text{int}}$) places $v \in H_{\text{int}}$, so $v \notin P_0 \cup P_1$. Also $v \neq b$, and $v \neq e$ (else $e \rightsquigarrow b \to e$ would be a directed cycle). Thus $H'_{\text{int}} \subseteq H_{\text{int}} \setminus \{e, b\}$, disjoint from $P_0' \cup P_1'$.
   - *(Inv 4):* Take $z \in (P_0 \cup \{e, b\}) \setminus \{b\} = P_0 \cup \{e\}$.
     - If $z = e$: the edge $b \to e$ avoids $P_1$.
     - If $z = w$: concatenate $b \to e$ with a $U$-avoiding path $\sigma$ from $e$ to $w$ in $H$ (which avoids $P_1$ since $H_{\text{int}} \cap P_1 = \emptyset$).
     - If $z \in P_0 \setminus \{w\}$: concatenate $b \to e \rightsquigarrow w$ with a $P_1$-avoiding path from $w$ to $z$ (from (Inv 4) for $C_0$).

4. **Internal split, Type 3 ($a \notin U$, $e$ parity-$0$, $b$ parity-$1$, $a$ parity-$0$): $(w', U', P_0', P_1') = (a, U_a, P_0 \cup \{e, a\}, P_1 \cup \{b\})$.**
   - *Independence:* Same as Type 2.
   - *Clean subgraph (Inv 3):* By the exact same argument as Type 2, $H'_{\text{int}} \subseteq H_{\text{int}} \setminus \{e, a\}$ is disjoint from $P_0 \cup P_1 \cup \{e, a\}$. Moreover, $b \notin H'_{\text{int}}$ because $H'_{\text{int}} \subseteq G \upharpoonright a$ and we swapped $(a, b)$ if necessary so that **$b$ is not an ancestor of $a$ in $G$** (and $b \neq a$). Thus $H'_{\text{int}}$ is disjoint from $P_0' \cup P_1'$.
   - *(Inv 4):* Take $z \in P_0 \cup \{e\}$. As in Type 2, we have a $P_1$-avoiding path $\tau$ from $a$ to $z$ of the form $a \to e$ (if $z = e$), $a \to e \rightsquigarrow w$ (if $z = w$), or $a \to e \rightsquigarrow w \rightsquigarrow z$ (if $z \in P_0 \setminus \{w\}$). Could $\tau$ visit $b$? Since $b \to e$ is an edge, visiting $b$ at or after $e$ would yield a directed cycle $b \to e \rightsquigarrow b$ in $G$ (and $a \neq b$). Hence $\tau$ avoids $P_1 \cup \{b\} = P_1'$. $\square$

---

## 5. Cases (i)–(iii): Memoized `REFUTE`$(w, W)$ with Prefix-Snapshot Learning

When no clause $D \in \mathrm{Peb}_{\alpha\beta}^{k\oplus}(H)$ falls into Case (iv), every non-satisfied clause of $\mathrm{Peb}_{\alpha\beta}^{k\oplus}(H)$ is in Case (i) ($D \in \Delta_{\text{perm}}$), Case (ii) ($\rho(D)$ is assigned in $\tau_L$), or Case (iii) ($\rho(D)$ is unassigned and lies strictly outside $\mathrm{var}(H_{\text{int}})$).

Let $d_0$ be the current decision level upon entering `REFUTE`$(w, W)$, and let $L$ be the set of literals falsified on $\tau_L$ (at levels $\le d_0$). Maintain a local memoization clause set $\Delta_{\text{refute}} \subseteq \Delta$ (initially empty) which is added to $\Delta_{\text{stack}}$'s garbage-collection list at level $d_0$ upon exiting `REFUTE`$(w, W)$ (and thus completely deleted on the very next backtrack at level $d_0$).

### 5.1 The `REFUTE`$(w, W)$ Algorithm

Define the recursive procedure `refute_vertex`$(v)$ for $v \in H_{\text{int}} \cup \{w\}$ (precondition: $v$ is currently assigned parity $0$ on the trail):
- If already in conflict (or UNSAT), return.
- If $v$ is a **source**: $v$'s current parity-$0$ assignment falsifies a clause $V \in x_v^{k\oplus} \subseteq \mathrm{Peb}_{\alpha\beta}^{k\oplus}(H)$, which is in Case (i), (ii), or (iii), so unit propagation is already in conflict! Return.
- If $v$ is **internal** with immediate predecessors $a, b \in H$: order $(p, q) \in \{(a, b), (b, a)\}$ so that **$p > q$ in the fixed topological order of $G$**.
  1. If $p \in U$, skip directly to Step 2. Otherwise traverse a binary branching tree over $p$'s $k$ variables (`refute_branch`$(p)$) that tries **parity $0$ first** at the last bit $x_{p, k}$:
     - At each parity-$0$ leaf of $p$, recursively call `refute_vertex`$(p)$.
     - At each parity-$1$ leaf of $p$, execute Step 2.
  2. (Now $p$ has parity $1$ and $v$ has parity $0$.) If $q \in U$, then the $(\beta)$-clause $(\overline{P}, \overline{Q}, V)$ is completely falsified (Case (i), (ii), or (iii)), so unit propagation is already in conflict! Return. Otherwise run `refute_branch`$(q)$ (again trying **parity $0$ first** at bit $x_{q, k}$):
     - At each parity-$0$ leaf of $q$, recursively call `refute_vertex`$(q)$.
     - At each parity-$1$ leaf of $q$, $(\overline{P}, \overline{Q}, V)$ is completely falsified $\implies$ immediate conflict!

**Critical Mechanism — Prefix-Snapshot Learning for Propagated Parity-$0$ Vertices:**
When `refute_branch`$(z)$ reaches bit $k$ (the parity-$0$ bit $\ell_z$ of $z \in H_{\text{int}}$):
- **Case A ($\ell_z$ is unassigned):** Decide $\ell_z$ at level $d = \text{cur\_level} + 1$, call `refute_vertex`$(z)$, and upon conflict at level $d$, derive the cut clause $M_z$ by Claim 1.1 and add $M_z$ to $\Delta_{\text{refute}}$ (retaining it until `REFUTE`$(w, W)$ exits!).
- **Case B ($\ell_z$ was already unit-propagated to $\mathrm{True}$ at the current level $d$, e.g., by a parent clause $D = (\overline{P}, \overline{Q}, V) \in \Delta_{\text{perm}}$ when $z = q$!):** Record the pair $(|\ell_z|, z)$ in a per-level map `snap[d]`, and proceed directly into `refute_vertex`$(z)$ without making a new decision.
  When the conflict at level $d > d_0$ is later analyzed by Claim 1.1 (walking the trail backwards across level $d$ from the conflict clause to the decision literal of level $d$), **immediately before resolving any propagated variable $x \in \mathrm{snap}[d]$**, take a snapshot of the current intermediate clause $M_z$ and its prefix input-resolution chain $[C_0, \dots, C_r]$, and learn **both** every such snapshot $M_z$ (added to $\Delta_{\text{refute}}$) **and** the final level-$d$ cut clause! (Because *JAIR* 2014 p. 696 permits inferring zero or more clauses by input resolution at each conflict, learning the prefix snapshots together with the level-$d$ cut clause requires **zero extra resolution steps**.)

*(Why Prefix-Snapshot Learning is essential: without snapshotting $M_q$ when $D = (\overline{P}, \overline{Q}, V)$ unit-propagates $x_{q,k}$ to parity $0$, resolving out $x_{q,k}$ with $D$ pollutes the learned clause with literals of $V$ and $P$, preventing reuse of $M_q$ across different parent paths and causing a $4^h$ exponential blowup on Pyramid DAGs of height $h$. Prefix-snapshot learning restores exact $O(n \cdot 2^{3k})$ linear-in-$n$ memoization!)*

### Lemma 5 (Strict Topological Stack & Zero Interference Inside `REFUTE`$(w, W)$)

*Throughout `REFUTE`$(w, W)$:*
1. *(Topological Stack Invariant):* Whenever `refute_vertex`$(v)$ is active on the recursion stack, $v$ is assigned parity $0$, every vertex $z \in H_{\text{int}}$ assigned above level $d_0$ satisfies $z \ge v$ in topological order, and every $z \in H_{\text{int}}$ with $z < v$ is completely unassigned.
2. *(Zero Interference):* Inside `refute_vertex`$(v)$, after subsumption-clean reason substitution (Claim 1.1), every clause participating in unit propagation or conflict analysis after $v$'s parity-$0$ assignment is completed belongs to:
   - $\mathrm{Peb}_{\alpha\beta}^{k\oplus}(H \upharpoonright v)$ (unguarded in $\Delta_{\text{perm}}$, or guarded by $L$ in Case (ii), or guarded by an unassigned variable outside $\mathrm{var}(H_{\text{int}})$ in Case (iii)),
   - previously learned memoization clauses $M_z \in \Delta_{\text{refute}}$ for vertices $z \in (H \upharpoonright v) \setminus \{v\}$ (note every $z \in H_{\text{int}} \setminus (H \upharpoonright v)$ with $z < v$ stays completely unassigned throughout `refute_vertex`$(v)$, so its $M_z$ has all $k \ge 2$ literals of $Z \subseteq M_z$ unassigned), or
   - temporary stack clauses learned strictly inside the current call to `refute_vertex`$(v)$ (whose variables all lie in $\mathrm{var}(H \upharpoonright v) \cup \mathrm{var}(L)$).

*Proof.*
1. By induction on the recursion tree of `refute_vertex`. At $v = w$, $w$ is the unique sink of $H$, so every $z \in H_{\text{int}}$ satisfies $z < w$ and is unassigned by (Inv 3). Inside `refute_vertex`$(v)$ with predecessors $p > q$: while branching on $p$ and executing `refute_vertex`$(p)$, all assigned vertices above $d_0$ are $\ge v > p$; upon backtracking to parity $1$ of $p$, all vertices $< p$ have been unassigned; then while branching on $q$ and executing `refute_vertex`$(q)$, all assigned vertices above $d_0$ are $\ge p > q$.
2. We check every other clause in $\Gamma \cup \Delta$:
   - **Non-$H$ clauses:** Excluded by Lemma 2 (Non-$H$ Quarantine).
   - **Temporary stack clauses from outside `refute_vertex`$(v)$:** Already satisfied on the trail before `refute_vertex`$(v)$ began.
   - **Clauses $D' \in \mathrm{Peb}_{\alpha\beta}^{k\oplus}(H)$ with head vertex $v' > v$:** If $v'$ is unassigned, $D'$ has $k \ge 2$ unassigned literals on $v'$. If $v'$ is assigned parity $1$, $D'$ is satisfied on $v'$. If $v'$ is assigned parity $0$, then $v'$ is an active ancestor of $v$ on the `refute_vertex` recursion stack, so one of $v'$'s immediate predecessors ($p'$ or $q'$) is also on the active recursion stack at parity $0$, which **satisfies** the corresponding $\overline{P}'$ or $\overline{Q}'$ subclause of $D'$!
   - **Memoization clauses $M_{v'} \in \Delta_{\text{refute}}$ with $v' \ge v$:** If $v'$ is unassigned, $M_{v'}$ has $k \ge 2$ unassigned literals (by Lemma 6 below). If $v'$ is parity $1$, $M_{v'}$ is satisfied on $v'$. If $v'$ is parity $0$ on the active stack, $M_{v'}$ for $v'$'s current parity-$0$ assignment cannot yet be in $\Delta_{\text{refute}}$ (otherwise it would have blocked entering `refute_vertex`$(v')$ via unit propagation or conflict!), and every $M_{v'}$ for a *different* parity-$0$ assignment of $v'$ is already satisfied on $v'$.
   - **Case (i) guard variables:** Subsumption-clean substitution (Claim 1.1) replaces any $D \lor \pm y \in \Gamma$ having $D \in \Delta_{\text{perm}}$ by $D$, preventing any guard $y \in \mathrm{var}(H_{\text{int}})$ from ever entering a resolution chain.
   - **Case (iii) guard variables:** For any Case (iii) clause $D$, $y = \rho(D) \notin \mathrm{var}(H_{\text{int}})$ is unassigned and can only be propagated at the current decision level when $D$ is falsified; it is immediately resolved out during Claim 1.1's current-level walk. $\square$

### Lemma 6 (Full-Width Semantic Soundness & Once-Per-Parity-$0$ Memoization)

*Suppose `refute_vertex`$(v)$ ($v \in H_{\text{int}}$, assigned parity-$0$ tuple $\alpha_v \in \{0, 1\}^k$ with corresponding clause $V \in x_v^{k\oplus}$) completes in conflict at level $d > d_0$. Then:*
1. *The learned clause $M_v$ (whether derived as the level-$d$ cut clause in Case A or as the prefix snapshot immediately before resolving $x_{v,k}$ in Case B) satisfies*
   $$V \;\subseteq\; M_v \;\subseteq\; V \cup L.$$
   *(In particular, $M_v$ contains **all $k$ literals of $V$**, zero variables of any vertex $z \in H_{\text{int}} \setminus \{v\}$, and zero pollution!)*
2. *Once $M_v$ is added to $\Delta_{\text{refute}}$, `refute_vertex`$(v)$ is **never entered again** with the same parity-$0$ assignment $\alpha_v$ during the remainder of `REFUTE`$(w, W)$.*

*Proof.*
1. Walk backwards along the trail at level $d$ (Claim 1.1). Note that in Case B, any subsumption-clean restart ($\ell \notin C'$ in Claim 1.1) inside `refute_vertex`$(v)$ cannot jump back before $x_{v, k}$ on the trail: greedy unit propagation had already reached fixpoint without conflict prior to entering `refute_vertex`$(v)$, so no clause $D \in \mathrm{Peb}^{k\oplus}(G)$ (including any Case (iii) clause newly added to $\Delta_{\text{perm}}$ during `refute_vertex`$(v)$, whose guarded copies $D \lor \pm\rho(D)$ were already in $\Gamma$) was falsified before `refute_vertex`$(v)$ began. At the moment the backward walk finishes resolving all propagated literals assigned strictly *after* $v$'s $k$-th bit $x_{v,k}$ (and before resolving $x_{v,k}$ itself in Case B, or at the decision literal $x_{v,k}$ in Case A), every literal assigned after $x_{v,k}$ has been eliminated. By Lemma 5(2) (and induction on the temporary stack clauses derived strictly inside `refute_vertex`$(v)$), every clause resolved in this suffix of the chain is a logical consequence of $\mathcal{F}_v := \mathrm{GPeb}_{\alpha\beta}^{k\oplus}(H \upharpoonright v)$ together with earlier clauses $M_z \in \Delta_{\text{refute}}$ for $z \in (H \upharpoonright v) \setminus \{v\}$, and contains no variable of any vertex $v' \in H_{\text{int}} \setminus (H \upharpoonright v)$. Since all variables of $(H \upharpoonright v) \setminus \{v\}$ were assigned after $x_{v,k}$ and have been resolved out, every remaining literal of $M_v$ belongs to $V \cup L$, so $M_v \subseteq V \cup L$.

   Now prove $V \subseteq M_v$ by semantic soundness! Suppose for contradiction that some literal $\ell_j \in V$ (for $1 \le j \le k$) were missing from $M_v$. Consider the truth assignment $\sigma$ defined by:
   - keep $\tau_L$ fixed on $P_0 \cup P_1$ (note $(P_0 \cup P_1) \cap H_{\text{int}} = \emptyset$);
   - on $v$, start from $\alpha_v$ (parity $0$) and **flip bit $j$**, giving $v$ **parity $1$** while still falsifying every literal of $V \setminus \{\ell_j\}$;
   - on every other vertex $z \in H_{\text{int}} \setminus \{v\}$, assign an arbitrary **parity-$1$** tuple;
   - on remaining vertices outside $H \cup P_0 \cup P_1$, assign arbitrarily.

   Because every vertex of $H \upharpoonright v$ (both $v$ and every ancestor of $v$ in $H_{\text{int}}$, as well as every vertex in $U \subseteq P_1$) has **parity $1$** under $\sigma$, every $(\alpha)$-clause and every $(\beta)$-clause in $\mathrm{Peb}_{\alpha\beta}^{k\oplus}(H \upharpoonright v)$ has its head subclause ($x_u^{k\oplus}$) **satisfied** by $\sigma$! Moreover, $\sigma$ directly satisfies every earlier $M_z \in \Delta_{\text{refute}}$ ($z \in (H \upharpoonright v) \setminus \{v\}$) because $z$ has parity $1$ under $\sigma$ and $Z \subseteq M_z$ inductively (and hence also satisfies every temporary stack clause derived inside `refute_vertex`$(v)$). By soundness of resolution, $\sigma$ must satisfy $M_v$. Yet $\sigma$ falsifies $L$ and falsifies $V \setminus \{\ell_j\} \supseteq M_v \cap V$, so $\sigma$ falsifies $M_v$—contradiction! Hence $V \subseteq M_v$, which also guarantees $\overline{\ell}_{v,k} \in M_v$ in Case B so the snapshot always triggers before resolving $x_{v,k}$.

2. Suppose later in the same `REFUTE`$(w, W)$ call we branch on $v$ and assign its first $k - 1$ bits to $\alpha_v[1..k-1]$. Every literal of $M_v \cap L$ is falsified at levels $\le d_0$, and the first $k - 1$ literals of $V \subseteq M_v$ are falsified, leaving the $k$-th literal of $V$ (which forces $x_{v,k} = 1 - \alpha_{v,k}$, i.e., **parity $1$**) as the unique unassigned literal of $M_v$. Greedy unit propagation therefore immediately sets $v$ to parity $1$ (or conflicts immediately if a parent clause forced parity $0$), so `refute_vertex`$(v)$ is never entered again on $\alpha_v$. (And if `refute_vertex`$(v)$ ever conflicts at level $d = d_0$, the entire `REFUTE`$(w, W)$ call immediately terminates and exits!) $\square$

### Lemma 7 (Exact Conflict Bound for a Single `REFUTE`$(w, W)$ Call)

*A single call to `REFUTE`$(w, W)$ incurs at most*
$$\bigl(|H_{\text{int}}| \cdot 2^{k-1} + 1\bigr)(2^{k-1} + 1)(2^k - 1) \;<\; n \cdot 2^{3k - 1}$$
*conflicts (and equally many decisions).*

*Proof.* Because CDCL without restarts increases decision depth by $+1$ on each decision and decreases it by $-1$ on each conflict backtrack, and `REFUTE`$(w, W)$ enters at decision level $d_0$ and exits in conflict at level $d_0$, the exact number of conflicts handled strictly inside `REFUTE`$(w, W)$ equals the exact number of decisions made inside `REFUTE`$(w, W)$.

Charge each decision made inside `refute_vertex`$(v)$ (excluding decisions inside recursive subcalls `refute_vertex`$(p)$ and `refute_vertex`$(q)$) to the invocation $(v, \alpha_v)$:
- If $v$ is a source: $0$ decisions.
- If $v$ is internal with predecessors $p > q$: `refute_branch`$(p)$ is a binary tree of height $k$ (at most $2^k - 1$ decision nodes), and at each of its at most $2^{k-1}$ parity-$1$ leaves, `refute_branch`$(q)$ is a binary tree of height $k$ (at most $2^k - 1$ decision nodes). Total decisions charged to $(v, \alpha_v)$:
  $$\le (2^k - 1) + 2^{k-1}(2^k - 1) = (2^{k-1} + 1)(2^k - 1).$$

By Lemma 6(2), there is at most $1$ invocation for $w$ and at most $2^{k-1}$ invocations for each $v \in H_{\text{int}}$ (at most $|H_{\text{int}}| \cdot 2^{k-1} + 1$ invocations in total). Therefore:
$$\#\text{conflicts}(\mathrm{REFUTE}(w, W)) \le \bigl(|H_{\text{int}}| \cdot 2^{k-1} + 1\bigr)(2^{k-1} + 1)(2^k - 1).$$
Since $|H_{\text{int}}| \le n - 1$, we have $|H_{\text{int}}| \cdot 2^{k-1} + 1 \le (n - 1)2^{k-1} + 1 \le n \cdot 2^{k-1}$, and $(2^{k-1} + 1)(2^k - 1) = 2^{2k-1} + 2^{k-1} - 1 < 2^{2k}$ for all $k \ge 1$. Multiplying gives $\#\text{conflicts}(\mathrm{REFUTE}(w, W)) < n \cdot 2^{3k-1}$. $\square$

---

## 6. Global Correctness, Exact Complexity Bounds, and Proof of Theorem 1

*Proof of Theorem 1.* The case $k = 1$ is Proposition 2. Fix $k \ge 2$, and recall from Proposition 1 that $n \ge 4$, $M_{\text{peb}} = M / 2$, $M \ge \frac{3}{32} n \cdot 2^{3k}$, and $M > 2^{3k-1}$.

1. **Correctness and Termination.** Every unfinished leaf reached from the root $R_0$ and all subsequent $Q(C_0, D)$ splits satisfies (Inv 1)–(Inv 4) by Lemma 4. Every Case (iv) split permanently adds a new clause $D \in \mathrm{Peb}_{\alpha\beta}^{k\oplus}(G) \setminus \Delta_{\text{perm}}$ to $\Delta_{\text{perm}}$ (Lemma 3), which is never deleted; thus the total number of $Q$-splits is strictly bounded by
   $$\#Q \;\le\; |\mathrm{Peb}_{\alpha\beta}^{k\oplus}(G)| \;=\; M_{\text{peb}} - 2^{k-1}.$$
   Every non-Case-(iv) unfinished leaf terminates in conflict via `REFUTE`$(w, W)$ (Lemmas 5–7). Consequently, every branch of the root binary tree $R_0$ terminates in conflict, backtracking all the way to decision level $0$ and halting with UNSAT at Step 1 of the CDCL loop.

2. **Exact Conflict and Decision Bound.** Count unfinished leaves created across the entire execution:
   - Root $R_0$ creates $2^{k-1}$ unfinished leaves and makes at most $2^k - 1$ local decisions.
   - Each $Q(C_0, D)$ split consumes $1$ unfinished leaf and creates at most
     $$2^{k-1} + 2^{2k-2} + 2^{3k-3} \le \Bigl(\tfrac{1}{4} + \tfrac{1}{2} + 1\Bigr)2^{3k-3} = \tfrac{7}{4}\,2^{3k-3} < 2^{3k-2}$$
     new unfinished leaves (at most $2^{3k-2} - 1$ in integers, giving a net increase of at most $2^{3k-2} - 2$ unfinished leaves per $Q$-split; for $k = 2$, $2 + 4 + 8 = 14 \le 15 = 2^4 - 1$).
   - Therefore the total number of `REFUTE`$(w, W)$ calls is at most:
     $$\#\mathrm{REFUTE} \le 2^{k-1} + \#Q \cdot (2^{3k-2} - 2) \le 2^{k-1} + (M_{\text{peb}} - 2^{k-1})(2^{3k-2} - 2) < M_{\text{peb}} \cdot 2^{3k-2}.$$
   - Each $Q(C_0, D)$ split makes at most $(2^k - 1)(1 + 2^{k-1} + 2^{2k-2}) \le (2^k - 1)(2^{2k-1} - 1) < 2^{3k-1}$ local decisions (outside its recursive `SOLVE_LEAF` calls). Thus total decisions in $R_0$ and all $Q$-splits combined are at most
     $$(2^k - 1) + (M_{\text{peb}} - 2^{k-1})(2^{3k-1} - 1) < M_{\text{peb}} \cdot 2^{3k-1}.$$
   - Combining with Lemma 7, the total number of conflicts (= total decisions!) across the entire refutation satisfies:
     $$\#\text{conflicts} \;<\; M_{\text{peb}} \cdot 2^{3k-1} + \bigl(M_{\text{peb}} \cdot 2^{3k-2}\bigr)\bigl(n \cdot 2^{3k-1}\bigr) \;=\; M_{\text{peb}} \cdot 2^{3k-1}\bigl(1 + n \cdot 2^{3k-2}\bigr).$$
     Substituting $M_{\text{peb}} = M/2$, $2^{3k-1} < M$, and $n \cdot 2^{3k-2} \le \frac{8}{3} M$ (from Proposition 1, together with $1 < \frac{1}{3} M$ since $M > 2^{3k-1} \ge 32$) yields:
     $$\#\text{conflicts} \;<\; \frac{M}{2} \cdot M \cdot 3M \;=\; \frac{3}{2}\, M^3.$$
     (Equivalently, since $M_{\text{peb}} \le n \cdot 2^{3k-3}$, $\#\text{conflicts} < n^2 \cdot 2^{9k}$.)

3. **Active Database Size, Per-Conflict Work, and Polynomial Runtime.**
   - At every step, $\Delta = \Delta_{\text{perm}} \cup \Delta_{\text{stack}} \cup \Delta_{\text{refute}}$, where $|\Delta_{\text{perm}}| \le M_{\text{peb}} = M/2$, $|\Delta_{\text{stack}}| \le nk$ (at most one active stack clause per assigned variable on the trail), and $|\Delta_{\text{refute}}| \le n \cdot 2^{k-1}$. Since $k \ge 2$ implies $k \le 2^{k-1}$ and $2^{-2k} \le \frac{1}{16}$, Proposition 1 gives $nk + n \cdot 2^{k-1} \le n \cdot 2^k = n \cdot 2^{3k} \cdot 2^{-2k} \le \frac{1}{16} \cdot \frac{32}{3} M = \frac{2}{3} M$, so $|\Delta| \le \frac{7}{6} M < 2M$ at every step.
   - At each conflict, we learn at most $1$ clause in $\Delta_{\text{perm}}$, at most $|H_{\text{int}}| < n$ prefix-snapshot clauses in $\Delta_{\text{refute}}$, and $1$ cut clause: at most $n + 2$ clauses per conflict. Because every snapshot is a prefix of the single reverse-trail chain of Claim 1.1, the total number of binary resolution steps per conflict is at most $|\tau| + 1 \le nk + 1$.
   - Each clause in $\Gamma \cup \Delta$ has width at most $nk$, and $|\Gamma \cup \Delta| \le 3M$. Thus each iteration of the CDCL loop performs at most $O(M \cdot nk)$ work with literal occurrence lists (and $O(M \cdot n^2 k^2)$ even under naive linear-scan unit propagation), giving total running time $O(M^3 \cdot M \cdot nk) = O(M^4 nk) = O(M^5)$ with occurrence lists and $O(M^3 \cdot M \cdot n^2 k^2) = O(M^4 n^2 k^2) = O(M^6)$ under naive linear-scan UP—strictly polynomial in $|\mathrm{GPeb}^{k\oplus}(G)|$.

*(Remark on Garbage Collection: Deleting $\Delta_{\text{stack}}$ and $\Delta_{\text{refute}}$ upon backtracking out of their scope is what preserves (Inv 1) and (Inv 3), exactly as in BBJ's Theorem 31 for $\mathrm{GGT}_n$ (*JAIR* 49 (2014), p. 700). Without garbage collection, a temporary clause learned inside an earlier completed sibling branch can later unit-propagate a variable inside $H_{\text{int}}$, breaking (Inv 3).)* $\blacksquare$

---

## 7. Independent Computational Verification

The standalone zero-float script [`verify.py`](./verify.py) implements an independent `StrictCDCL` machine that literally enforces every rule of *JAIR* 49 (2014) §5 p. 696 (full greedy unit propagation over $\Gamma \cup \Delta$ under both `gamma_first` and per-step `random_shuffle` adversarial orderings, zero restarts, explicit step-by-step input-resolution chain verification for every learned clause, and Delta-only garbage collection) and checks Invariants (Inv 1)–(Inv 4), Lemma 3's permanent learning guarantee, Lemma 6's exact full-width $V \subseteq M_v \subseteq V \cup L$ property, Lemma 7's exact `REFUTE` conflict bound, $|\Delta| \le 2M$, and $2 \cdot \#\text{conflicts} < 3 M^3$ across Pyramid DAGs (including linear $O(n)$ unguarded scaling up to $h = 8$, $n = 36$), Fibonacci DAGs, all $n = 4$ pointed DAGs, and random pointed DAGs over $k \in \{1, 2, 3\}$ and $7$ adversarial guard families.
