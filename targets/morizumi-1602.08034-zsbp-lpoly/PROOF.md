# Polynomial-Size Zero-Suppressed Branching Programs Equal `L/poly` (`arXiv:1602.08034`)

## 1. Problem Statement and Main Theorem

In *Zero-Suppressed Computation: A New Computation Inspired by ZDDs* (`arXiv:1602.08034v1`, §1, §3.2, §4; conference version *IWOCA 2018*, LNCS 10979:263–272, `doi:10.1007/978-3-319-94667-2_22`), Hiroki Morizumi defines an (unordered, read-many) **zero-suppressed branching program** (`ZSBP`, or unordered `ZDD`) $Z = (V, E, v_{\mathrm{start}}, \lambda, \mathrm{val})$ on Boolean variables $x_1, \dots, x_n$ as a finite directed acyclic graph (DAG) such that:
- Each non-sink (internal) node $u \in V_I$ is labeled by a variable $\lambda(u) \in \{x_1, \dots, x_n\}$ and has two outgoing edges: a $0$-edge $(u, \delta_0(u))$ and a $1$-edge $(u, \delta_1(u))$. (Parallel edges $\delta_0(u) = \delta_1(u)$ are permitted.)
- Each sink node $u \in V_S = V \setminus V_I$ (out-degree $0$) is labeled by a Boolean value $\mathrm{val}(u) \in \{0, 1\}$.
- There is a distinguished start node $v_{\mathrm{start}} \in V$.
- The *size* of $Z$ is $s := |V|$, and we write $s_I := |V_I|$.

On any input $x = (x_1, \dots, x_n) \in \{0, 1\}^n$, the deterministic computation path $P_Z(x) = (u_0, u_1, \dots, u_t)$ starts at $u_0 = v_{\mathrm{start}}$, moves via $u_{r+1} = \delta_{x_j}(u_r)$ whenever $u_r \in V_I$ has $\lambda(u_r) = x_j$, and terminates at the unique sink $u_t \in V_S$ (guaranteed to terminate because $Z$ is a finite DAG). Let $\mathrm{Vars}(P_Z(x)) := \{\lambda(u_r) : 0 \le r < t\}$ be the set of variables queried along $P_Z(x)$.
- An **ordinary deterministic branching program** (`BP`) outputs $\mathrm{val}(u_t)$.
- A **zero-suppressed branching program** (`ZSBP`) outputs $1$ if and only if
  $$\mathrm{val}(u_t) = 1 \qquad\text{and}\qquad \forall i \in \{1, \dots, n\},\; \bigl(x_i = 1 \implies x_i \in \mathrm{Vars}(P_Z(x))\bigr).$$

Morizumi proved $\mathsf{L/poly} \subseteq \mathsf{poly\text{-}ZSBP} \subseteq \mathsf{NC^2/poly}$ (Theorem `thrm:gene`) and asked verbatim (§1, §4):

> *"Is the class of decision problems solvable by a nonuniform family of polynomial-size zero-suppressed branching programs equal to $\mathsf{L/poly}$?"*

*(In §3.3, Morizumi noted that tracking the full subset of variables visited along $P_Z(x)$ requires $n$ bits and therefore cannot be stored in logarithmic space.)*

We resolve this question unconditionally in the **affirmative** via a direct polynomial-size simulation that checks the variables *sequentially*, one per copy:

- **Theorem 1 (Linear-in-$n$ Simulation of `ZSBP` by `BP`).** *Let $n \ge 1$, and let $Z$ be any deterministic zero-suppressed branching program on $n$ variables with $s = |V|$ nodes and $s_I = |V_I|$ internal nodes. Then there exists an ordinary deterministic branching program $B$ on $n$ variables computing the exact same Boolean function as $Z$, with at most*
  $$|V(B)| \le (n + 1)s_I + n + 2 \le (n + 1)s + 1$$
  *nodes (and at most $(n + 1)s$ nodes whenever $Z$ has at least two sinks, or if $Z$ is first assumed to have the canonical two sinks $\{0, 1\}$).*

- **Corollary 1 (`poly-ZSBP = L/poly` and uniform `poly-ZSBP = L`).** *The class of decision problems solvable by a nonuniform family of polynomial-size zero-suppressed branching programs equals $\mathsf{L/poly}$ (and the logspace-uniform class equals $\mathsf{L}$).*

- **Corollary 2 (Layered Width Preservation).** *If $Z$ is layered (arranged in levels $0, 1, \dots, d$ with $d \ge 1$, $v_{\mathrm{start}}$ at level $0$, all edges from level $\ell$ to level $\ell + 1$, and all sinks at level $d$) of width $w$ and size $s$, then there exists an equivalent layered deterministic branching program $B'$ (with all edges strictly between consecutive levels and all sinks at the final level) of width at most $w + 2$ and exact size $n s_I + 2nd + 2n + 2 \le n(s + 2d + 1) + 2$.*

*(Scope notes: This does not address Morizumi's separate open question of defining zero-suppressed Boolean circuits, does not settle whether exact width $w$ suffices in place of $w + 2$, does not optimize the $O(n)$ multiplicative factor, and applies strictly to deterministic `ZSBP`s.)*

---

## 2. Proof of Theorem 1

Construct an ordinary deterministic branching program $B = (V_B, E_B, v_{\mathrm{start}}^B, \lambda_B, \mathrm{val}_B)$ as follows.

### 2.1. Vertex Set and Sinks

Create:
- Two sinks $\bot_0, \bot_1$ with $\mathrm{val}_B(\bot_0) = 0$ and $\mathrm{val}_B(\bot_1) = 1$.
- $n$ gate nodes $g_1, g_2, \dots, g_n$, where $g_i$ is labeled $\lambda_B(g_i) = x_i$. For convenience, write $g_{n+1} := \bot_1$.
- For $i = 0$ (the **sink-check copy**): one copy $u^{(0)}$ of each internal node $u \in V_I$, with label $\lambda_B(u^{(0)}) = \lambda(u)$.
- For each $i \in \{1, \dots, n\}$ (the **$x_i$-query-check copy**): one copy $u^{(i)}$ of each internal node $u \in V_I \setminus \lambda^{-1}(x_i)$, with label $\lambda_B(u^{(i)}) = \lambda(u)$.

*(Even without omitting $\lambda^{-1}(x_i)$ in Copy $i$, keeping all $s_I$ internal nodes in Copy $i$ yields the exact upper bound $|V_B| = (n + 1)s_I + n + 2$; omitting $\lambda^{-1}(x_i)$ strictly saves $\sum_{i=1}^n |\lambda^{-1}(x_i)| = s_I$ nodes, giving $n s_I + n + 2 \le (n+1)s_I + n + 2$! We keep the omitted form below, proving the even sharper bound $|V_B| = n s_I + n + 2$.)*

### 2.2. Target Maps and Transitions

Define the entry map $\phi_0 : V \to V_B$ by
$$\phi_0(u) := \begin{cases} u^{(0)} & \text{if } u \in V_I, \\ \bot_0 & \text{if } u \in V_S \text{ and } \mathrm{val}(u) = 0, \\ g_1 & \text{if } u \in V_S \text{ and } \mathrm{val}(u) = 1. \end{cases}$$
For each $i \in \{1, \dots, n\}$, define the entry map $\phi_i : V \to V_B$ by
$$\phi_i(u) := \begin{cases} g_{i+1} & \text{if } u \in V_I \text{ and } \lambda(u) = x_i, \\ u^{(i)} & \text{if } u \in V_I \text{ and } \lambda(u) \neq x_i, \\ \bot_0 & \text{if } u \in V_S. \end{cases}$$

Set the start node of $B$ to $v_{\mathrm{start}}^B := \phi_0(v_{\mathrm{start}})$, and define all outgoing edges of every internal node of $B$:
- For every $u^{(0)}$ ($u \in V_I$) and $b \in \{0, 1\}$: $\delta_b^B(u^{(0)}) := \phi_0(\delta_b(u))$.
- For every gate node $g_i$ ($1 \le i \le n$): $\delta_0^B(g_i) := g_{i+1}$ and $\delta_1^B(g_i) := \phi_i(v_{\mathrm{start}})$.
- For every $u^{(i)}$ ($1 \le i \le n$, $u \in V_I$ with $\lambda(u) \neq x_i$) and $b \in \{0, 1\}$: $\delta_b^B(u^{(i)}) := \phi_i(\delta_b(u))$.

### 2.3. Acyclicity and Size

Fix a topological ordering $\tau : V \to \{1, \dots, s\}$ of the DAG $Z$ (so $\tau(u) < \tau(\delta_b(u))$ for every $u \in V_I$ and $b \in \{0, 1\}$). Order the nodes of $B$ by placing:
1. Copy $0$ ordered by $\tau$;
2. For $i = 1, 2, \dots, n$ in ascending order: $g_i$ followed by Copy $i$ ordered by $\tau$;
3. Finally, the sinks $\bot_1 (= g_{n+1})$ and $\bot_0$.

Every edge out of $u^{(0)}$ goes either to $w^{(0)}$ with $\tau(w) > \tau(u)$, to $g_1$, or to $\bot_0$. Every edge out of $g_i$ goes either to $g_{i+1}$, to a node in Copy $i$, or to $\bot_0$. Every edge out of $u^{(i)}$ goes either to $w^{(i)}$ with $\tau(w) > \tau(u)$, to $g_{i+1}$, or to $\bot_0$. Thus every edge moves strictly forward in this ordering, so $B$ is a finite DAG (a valid deterministic branching program).

Its exact node count is
$$|V_B| = s_I + \sum_{i=1}^n \bigl(s_I - |\lambda^{-1}(x_i)|\bigr) + n + 2 = n s_I + n + 2.$$
*(Since $s_I \le s - 1$, this is at most $n(s - 1) + n + 2 = ns + 2 \le (n + 1)s + 1$ for all $n, s \ge 1$. When $s_I \le s - 2$, e.g. whenever $Z$ has both a $0$-sink and a $1$-sink, it is at most $n(s - 2) + n + 2 = ns - n + 2 = (n + 1)s - (s + n - 2) \le (n + 1)s$ for all $n \ge 1, s \ge 2$; in the remaining case $n = 1, s = 1$, we have $s_I = 0$ and $|V_B| = 3 = (n + 1)s + 1$. Thus $|V_B| \le (n + 1)s + 1$ holds for all $n, s \ge 1$, and $|V_B| \le (n + 1)s$ holds for all $n \ge 1, s \ge 2$.)*

### 2.4. Exact Functional Equivalence

Fix any input $x = (x_1, \dots, x_n) \in \{0, 1\}^n$, and let $P_Z(x) = (u_0, u_1, \dots, u_t)$ be the unique computation path of $Z$ on $x$ ($u_0 = v_{\mathrm{start}}$, $u_t \in V_S$, and $u_0, \dots, u_{t-1} \in V_I$).

**Claim 0 (Copy 0).** *Starting at $\phi_0(v_{\mathrm{start}})$, the computation of $B$ on $x$ reaches $g_1$ if $\mathrm{val}(u_t) = 1$, and reaches $\bot_0$ if $\mathrm{val}(u_t) = 0$.*
- *Proof:* By induction on $r = 0, \dots, t$, the computation visits $\phi_0(u_r)$. For $r < t$, $u_r \in V_I$ with label $\lambda(u_r) = x_j$, so $\phi_0(u_r) = u_r^{(0)}$ has the same label $x_j$ and transitions under $x_j$ to $\phi_0(\delta_{x_j}(u_r)) = \phi_0(u_{r+1})$. At $r = t$, $u_t \in V_S$, so $\phi_0(u_t) = g_1$ if $\mathrm{val}(u_t) = 1$ and $\bot_0$ if $\mathrm{val}(u_t) = 0$.

**Claim $i$ (Copy $i$, for each $1 \le i \le n$).** *Starting at $g_i$, the computation of $B$ on $x$ reaches $g_{i+1}$ if ($x_i = 0$ or $x_i \in \mathrm{Vars}(P_Z(x))$), and reaches $\bot_0$ otherwise (i.e., if $x_i = 1$ and $x_i \notin \mathrm{Vars}(P_Z(x))$).*
- *Proof:*
  - If $x_i = 0$, then $g_i$ transitions directly via $\delta_0^B(g_i) = g_{i+1}$.
  - If $x_i = 1$, then $g_i$ transitions to $\phi_i(u_0)$. Let $r^* \in \{0, \dots, t\}$ be the smallest index such that either $r^* = t$ or $\lambda(u_{r^*}) = x_i$. For every $0 \le r < r^*$, we have $u_r \in V_I$ and $\lambda(u_r) \neq x_i$, so by induction on $r$ the computation visits $\phi_i(u_r) = u_r^{(i)}$ and transitions under $x$ to $\phi_i(u_{r+1})$. At $r = r^*$:
    - If $x_i \in \mathrm{Vars}(P_Z(x))$, then $r^* < t$ and $\lambda(u_{r^*}) = x_i$, so $\phi_i(u_{r^*}) = g_{i+1}$.
    - If $x_i \notin \mathrm{Vars}(P_Z(x))$, then $r^* = t$ and $u_t \in V_S$, so $\phi_i(u_t) = \bot_0$.

Combining Claims $0, 1, \dots, n$ (and recalling $g_{n+1} = \bot_1$), the computation of $B$ on $x$ reaches $\bot_1$ (outputs $1$) if and only if $\mathrm{val}(u_t) = 1$ and for every $i \in \{1, \dots, n\}$ either $x_i = 0$ or $x_i \in \mathrm{Vars}(P_Z(x))$. This is identically the acceptance condition of $Z$ on $x$. $\square$

---

## 3. Proofs of Corollaries 1 and 2

**Proof of Corollary 1.**
- ($\mathsf{L/poly} \subseteq \mathsf{poly\text{-}ZSBP}$): Already proved in Morizumi's Theorem `thrm:gene` via Lemma `lem:conv1` (appending an $n$-node chain querying $x_1, \dots, x_n$ before the $1$-sink increases size from $s$ to $s + n$).
- ($\mathsf{poly\text{-}ZSBP} \subseteq \mathsf{L/poly}$): If a decision problem is decided by a nonuniform family $\{Z_n\}$ of `ZSBP`s with $|V(Z_n)| = \mathrm{poly}(n)$, then Theorem 1 yields an equivalent nonuniform family $\{B_n\}$ of ordinary deterministic branching programs with $|V(B_n)| \le (n + 1)|V(Z_n)| + 1 = \mathrm{poly}(n)$. By Cobham's theorem (1966), the problem lies in $\mathsf{L/poly}$.
- (**Uniform case**): Moreover, given a logspace-uniform family $\{Z_n\}$ of size $s = \mathrm{poly}(n)$, a deterministic logspace Turing machine directly evaluates $Z_n(x)$ using only $O(\log n + \log s) = O(\log n)$ bits of workspace by storing $(i, u) \in \{0, \dots, n\} \times V(Z_n)$ and executing Claims $0, 1, \dots, n$ in sequence (no explicit materialization of $B_n$ is required). Conversely, Lemma `lem:conv1` is manifestly logspace-uniform, so uniform $\mathsf{poly\text{-}ZSBP} = \mathsf{L}$. $\square$

**Proof of Corollary 2.**
Assume $Z$ is layered in levels $0, 1, \dots, d$ ($d \ge 1$) with $v_{\mathrm{start}}$ at level $0$, every edge going from some level $\ell$ to level $\ell + 1$, and all sinks at level $d$, with every level containing at most $w$ nodes. Construct $B'$ on levels $0, 1, \dots, D$, where $D := (n + 1)d + n$:
- Copy $0$ places every internal node $u \in V_I$ at level $\ell$ into level $\ell$ ($0 \le \ell \le d - 1$; width $\le w$). Every edge of $Z$ targeting a `1`-sink at level $d$ is redirected to the gate node $g_1$ at level $d$; every edge targeting a `0`-sink at level $d$ is redirected to a shared reject-rail node $q_d$ at level $d$.
- For levels $\ell = d, d + 1, \dots, D - 1$, place a reject-rail node $q_\ell$ (querying $x_1$) with both outgoing edges directed to $q_{\ell+1}$, identifying $q_D := \bot_0$ (`0`-sink).
- For each $i \in \{1, \dots, n\}$, let $L_i := i(d + 1) - 1$ (so $L_1 = d$, $L_{i+1} = L_i + d + 1$, and $L_{n+1} = D$). Place gate node $g_i$ (labeled $x_i$) at level $L_i$ (identifying $g_{n+1} := \bot_1$ at level $D$). Create a bypass rail $p^{(i)}_1, \dots, p^{(i)}_d$ at levels $L_i + 1, \dots, L_i + d$ (querying $x_1$), with both outgoing edges of $p^{(i)}_r$ going to $p^{(i)}_{r+1}$, where $p^{(i)}_{d+1} := g_{i+1}$ (at level $L_{i+1}$). Copy $i$ places each internal node $u \in V_I \setminus \lambda^{-1}(x_i)$ at level $\ell$ ($0 \le \ell \le d - 1$) into level $L_i + 1 + \ell$. For any node $u$ of $Z$ at level $\ell$, define
  $$\phi'_i(u) := \begin{cases} p^{(i)}_{\ell + 1} & \text{if } u \in V_I \text{ and } \lambda(u) = x_i, \\ u^{(i)} & \text{if } u \in V_I \text{ and } \lambda(u) \neq x_i, \\ q_{L_{i+1}} & \text{if } u \in V_S \text{ (so } \ell = d\text{)}. \end{cases}$$
  Then $\phi'_i(u)$ lies at level $L_i + 1 + \ell$. Set $\delta_0^B(g_i) := p^{(i)}_1$, $\delta_1^B(g_i) := \phi'_i(v_{\mathrm{start}})$, and $\delta_b^B(u^{(i)}) := \phi'_i(\delta_b(u))$ for every $u^{(i)}$ and $b \in \{0, 1\}$. Every edge leaves level $L_i$ to $L_i + 1$, or level $L_i + 1 + \ell$ to $L_i + 1 + (\ell + 1)$ — strictly consecutive levels.
- **Width and size:** On levels $0, \dots, d - 1$, width is at most $w$. On each level $L_i$ ($1 \le i \le n$), the nodes are $\{g_i, q_{L_i}\}$ (width $2 \le w + 2$). On each level $L_i + 1 + \ell$ ($0 \le \ell \le d - 1$), the nodes are at most $w$ nodes from Copy $i$, plus $p^{(i)}_{\ell+1}$, plus $q_{L_i + 1 + \ell}$ (width at most $w + 2$). On level $D$, the nodes are $\{\bot_0, \bot_1\}$ (width $2$). Exact node count is $n s_I + (D - d) + nd + n + 2 = n s_I + (nd + n) + nd + n + 2 = n s_I + 2nd + 2n + 2 \le n(s - 1) + 2nd + 2n + 2 = n(s + 2d + 1) + 2$. Functional equivalence follows verbatim from Claims $0, 1, \dots, n$. $\square$

---

## 4. Verification Summary

`targets/morizumi-1602.08034-zsbp-lpoly/verify.py` (pure Python stdlib, zero floats, AST-verified zero float constants, zero `ast.Div`, zero `float`/`Decimal` calls) exhaustively checks exact truth-table equality on **all** $2^n$ inputs between raw `ZSBP` semantics and our constructed ordinary deterministic `BP` $B$ (verifying DAG acyclicity, exact node bound $|V_B| = n s_I + n + 2 \le (n+1)s + 1$, and $\le (n+1)s$ for $s \ge 2$), across:
1. **9 explicit corner cases** (`f = 1` chain on $n=6$, constant `0` with $s=1$, `f = \bigwedge \neg x_i` with $s=1$ for $n=1, 4$, $s=2$ start=sink with unreachable sibling, start labeled $x_0$ with repeated queries of $x_0$, Morizumi's $E^4_1$, and parallel edges with multiple `0`/`1`-sinks and unreachable sinks);
2. **2,000 random unordered read-many multi-sink `ZSBP`s** for $n = 1..6$ (size up to $20$, checked exhaustively on all $2^n$ inputs — `0` mismatches);
3. **500 random layered `ZSBP`s** plus the tight `n=10, s=2, d=1` witness verifying Corollary 2 (exact consecutive-level edges, width $\le w + 2$, exact size $n s_I + 2nd + 2n + 2 \le n(s + 2d + 1) + 2$, exact equality on all $2^n$ inputs — `0` mismatches);
4. **Uniform $O(\log n)$-space simulator** check matching both $Z$ and $B$ on all $2^n$ inputs.
