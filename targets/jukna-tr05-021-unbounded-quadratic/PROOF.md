# Proof: Negative Resolution of Jukna's Unbounded Fan-In Quadratic Complexity Problems (Problem 8.1 & Problem 21)

## Model and Notation

Following Stasys Jukna, *"Disproving the Single Level Conjecture"*, *SIAM J. Comput.* 36(1):83–98 (2006) (`ECCC TR05-021 Revision 2`, Nov 2005), pp. 3–6:

- Let $G = (V, E)$ be a finite simple undirected graph with vertex set $V$, edge set $E$, and maximum degree $d = \Delta(G) = \max_{v \in V} |N_G(v)|$, where $N_G(v) = \{w \in V : vw \in E\}$ is the open neighborhood of $v$.
- The **quadratic Boolean function** of $G$ on variables $X = \{x_v : v \in V\}$ is
  $$f_G(X) = \bigvee_{uv \in E} (x_u \land x_v).$$
- A **monotone unbounded fan-in circuit** over $\{\bigvee, \bigwedge, 0, 1\}$ is a directed acyclic graph whose source nodes are input variables or Boolean constants $0, 1$, whose internal nodes (gates) are unbounded fan-in OR ($\bigvee$) or AND ($\bigwedge$) gates of arbitrary finite in-degree $\ge 0$, with one designated output node. Its **size** is the total number of gates.
- A **monotone unbounded fan-in formula** is a monotone unbounded fan-in circuit in which every gate has out-degree (fan-out) at most $1$ (the output gate has fan-out $0$); by Jukna's explicit definition (`SICOMP` p. 4), *"also in the case of formulas, we now count the number of gates, not the number of leaves."*
- $C_*(f)$ (resp., $L_*(f)$) is the minimum size (gate count) of a monotone unbounded fan-in circuit (resp., formula) computing $f$. Since every formula is a circuit, $L_*(f) \ge C_*(f)$ for all monotone Boolean functions $f$.
- $\tau(G)$ is the minimum cardinality of a vertex cover of $G$ (a set $S \subseteq V$ intersecting every edge $uv \in E$).
- $m(G)$ is the maximum integer $m$ such that $G$ contains a matching of $m$ edges as an induced subgraph (i.e., $M = \{u_1 v_1, \dots, u_m v_m\} \subseteq E$ on $2m$ distinct vertices such that $E \cap \binom{V(M)}{2} = M$).

---

## Lemma 1 (Induced Matching vs. Vertex Cover)

**Lemma 1.** *Let $G = (V, E)$ be any finite simple graph with $|E| \ge 1$ and maximum degree $d = \Delta(G) \ge 1$. Let $M = \{u_1 v_1, \dots, u_m v_m\} \subseteq E$ be any inclusion-maximal induced matching in $G$ (i.e., no edge $xy \in E \setminus M$ satisfies that $M \cup \{xy\}$ is an induced matching). Define*
$$S := \bigcup_{i=1}^m \bigl(N_G(u_i) \cup N_G(v_i)\bigr).$$
*Then $S$ is a vertex cover of $G$ of cardinality $|S| \le 2 d m$. Consequently,*
$$m(G) \ge \left\lceil \frac{\tau(G)}{2d} \right\rceil \ge \frac{\tau(G)}{2d} \ge \frac{|E|}{2d^2}.$$

*Proof.* Set $V(M) = \{u_1, v_1, \dots, u_m, v_m\}$. Since $u_i v_i \in E$ for each $i \in \{1, \dots, m\}$, we have $u_i \in N_G(v_i) \subseteq S$ and $v_i \in N_G(u_i) \subseteq S$, so $V(M) \subseteq S$.

We claim that every edge $xy \in E$ satisfies $\{x, y\} \cap S \neq \emptyset$. Suppose for contradiction that there exists an edge $xy \in E$ with $x \notin S$ and $y \notin S$.
1. Because $V(M) \subseteq S$, we have $x \notin V(M)$ and $y \notin V(M)$ (and $x \neq y$ since $G$ is simple).
2. For every $w \in V(M)$, $N_G(w) \subseteq S$, so $x \notin S$ implies $xw \notin E$ and $y \notin S$ implies $yw \notin E$.
3. Because $M$ is an induced matching, the induced subgraph $G[V(M)]$ has edge set $M$. Combining with (2), the induced subgraph $G[V(M) \cup \{x, y\}]$ has edge set $M \cup \{xy\}$, where $x, y$ are disjoint from $V(M)$.

Thus $M \cup \{xy\}$ is a strictly larger induced matching in $G$, contradicting the inclusion-maximality of $M$. Therefore $S$ is a vertex cover of $G$.

For the size bound, each vertex $w \in V$ satisfies $|N_G(w)| \le d$, so
$$\tau(G) \le |S| \le \sum_{i=1}^m \bigl(|N_G(u_i)| + |N_G(v_i)|\bigr) \le 2 d m.$$
Taking $M$ to be a maximum-cardinality induced matching gives $m = m(G)$ (which is inclusion-maximal), hence $m(G) \ge \lceil \tau(G)/(2d) \rceil \ge \tau(G)/(2d)$. Finally, since each vertex in a minimum vertex cover is incident to at most $d$ edges, $|E| \le d \cdot \tau(G)$, giving $\tau(G)/(2d) \ge |E|/(2d^2)$. $\square$

*(Remark on tightness: For $G = k K_2$ ($d = 1$), $\tau(G) = k$ and $m(G) = k = \tau(G)/d$; for $G = k K_{d+1}$, $\tau(G) = kd$ and $m(G) = k = \tau(G)/d$; for $C_5$ ($d=2, \tau=3$), $m(C_5) = 1 = \lceil 3/4 \rceil$, attaining equality in the ceiling bound and showing the denominator $2d$ cannot be reduced to $d$ since $m(C_5) = 1 < 3/2 = \tau(C_5)/d$.)*

---

## Lemma 2 (Exact Unbounded Fan-In Circuit Size for Matchings)

Let $M_k$ denote the graph consisting of $k \ge 1$ vertex-disjoint edges $\{u_1 v_1, \dots, u_k v_k\}$, so
$$f_{M_k}(x_1, y_1, \dots, x_k, y_k) = \bigvee_{i=1}^k (x_i \land y_i).$$

**Lemma 2.** *For every integer $k \ge 1$,*
$$C_*(f_{M_k}) = \begin{cases} 1, & k = 1, \\ k + 1, & k \ge 2. \end{cases}$$

*(Note: Theorem 2.3 of `TR05-021 rev 2` / `SICOMP` 2006 writes $C_*(f_G) \ge m(G) + 1$ via Nisan's deterministic two-party communication lower bound $D^{\mathrm{cc}}(f_{M_k}) = k + 1$; at $k = 1$, $f_{M_1} = x_1 \land y_1$ requires only $1$ gate, whereas $D^{\mathrm{cc}}(f_{M_1}) = 2$. For all $k \ge 2$, the bound $C_*(f_{M_k}) = k + 1$ is exact.)*

*Proof.* **Upper bound:** For $k = 1$, the single gate $x_1 \land y_1$ gives $C_*(f_{M_1}) \le 1$. For $k \ge 2$, the $k$ gates $g_i = x_i \land y_i$ ($1 \le i \le k$) followed by the top gate $\bigvee_{i=1}^k g_i$ use $k + 1$ gates, so $C_*(f_{M_k}) \le k + 1$.

**Circuit simplification claim:** Let $C$ be any monotone unbounded fan-in circuit computing a monotone function $f$ that is neither constant nor a single input variable (equivalently, $f$ depends essentially on at least two variables), using $s$ gates. Repeatedly apply the following operations to $C$ until a fixed point is reached:
0. prune all gates with no directed path to the designated output node (since $f$ is not constant or a single variable, in any topological order of the remaining gates the designated output node is a gate and comes last);
1. eliminate any $0$-fan-in gate as constant $0$ (for $\bigvee$) or constant $1$ (for $\bigwedge$), and propagate constants into $\bigvee$-gates (dropping $0$-wires and collapsing the gate to $1$ on a $1$-wire) and into $\bigwedge$-gates (dropping $1$-wires and collapsing the gate to $0$ on a $0$-wire);
2. deduplicate parallel wires entering the same gate, and bypass any fan-in-$1$ gate by wiring its sole input directly to its consumers (and to the output if it was the output gate).

Because each step strictly decreases the total number of gates plus wires without creating new gates or wires, the iteration terminates at a circuit $C'$ computing $f$ with at most $s$ gates. Because $f$ is neither a constant nor a single variable, the designated output node of $C'$ cannot be a constant or an input variable; hence $C'$ retains at least one gate ($1 \le \mathrm{gates}(C') \le s$), contains no constants, every gate has fan-in at least $2$ over distinct wires, and the unique output gate appears last in every topological ordering.

**Lower bound ($k = 1$):** Since $f_{M_1}(x_1, y_1) = x_1 \land y_1$ satisfies $f_{M_1}(1,0) = f_{M_1}(0,1) = 0$ and $f_{M_1}(1,1) = 1$, $f_{M_1}$ is neither a constant nor a single variable ($0, 1, x_1, y_1$). Hence the simplification claim yields $C_*(f_{M_1}) \ge 1$.

**Lower bound ($k = 2$):** Suppose for contradiction that a monotone circuit computes $f_{M_2} = (x_1 \land y_1) \lor (x_2 \land y_2)$ with $s \le 2$ gates. Since $f_{M_2}$ is neither a constant nor a single variable, the simplification claim yields a circuit $C'$ with $1 \le s' \le 2$ gates, no constants, no unreachable gates, and every gate of fan-in $\ge 2$ over distinct inputs.
- *Case $s' = 1$:* The unique output gate $g$ reads a subset $U \subseteq \{x_1, y_1, x_2, y_2\}$ of size $|U| \ge 2$. If $g$ is $\bigvee_{v \in U} v$, then setting one variable in $U$ to $1$ and all others to $0$ makes $g = 1$ while $f_{M_2} = 0$. If $g$ is $\bigwedge_{v \in U} v$, then since $|U| \ge 2$, $U$ cannot simultaneously be a subset of $\{x_1, y_1\}$ and of $\{x_2, y_2\}$ (which are disjoint), so $g$ outputs $0$ on at least one of the two accepting assignments $\{x_1 = y_1 = 1, x_2 = y_2 = 0\}$ or $\{x_1 = y_1 = 0, x_2 = y_2 = 1\}$. Contradiction.
- *Case $s' = 2$:* Order the gates topologically as $g_1, g_2$; because unreachable gates were pruned, $g_2$ is the designated output gate. If $g_2$ does not depend on $g_1$, then $g_2$ alone computes $f_{M_2}$, impossible by the $s' = 1$ case. Hence $g_1$ is an input to $g_2$. Because $g_2$ has fan-in $\ge 2$ over distinct inputs, $g_2$ also reads a nonempty set $W \subseteq \{x_1, y_1, x_2, y_2\}$ of input variables ($|W| \ge 1$).
  - If $g_2$ is an $\bigvee$-gate, pick any $w \in W$; setting $w = 1$ and all other variables to $0$ yields $g_2 = 1$ while $f_{M_2} = 0$.
  - If $g_2$ is an $\bigwedge$-gate, pick any $w \in W$; then $g_2 = 1$ requires $w = 1$. Since $\{x_1, y_1\} \cap \{x_2, y_2\} = \emptyset$, at least one of the two assignments $(x_1, y_1, x_2, y_2) = (1, 1, 0, 0)$ and $(0, 0, 1, 1)$ sets $w = 0$, forcing $g_2 = 0$ while $f_{M_2} = 1$.
Contradiction in both subcases. Therefore $C_*(f_{M_2}) \ge 3$.

**Inductive step ($k \ge 3$):** Assume $C_*(f_{M_{k-1}}) \ge k$, and let $C$ be a monotone circuit computing $f_{M_k}$ of minimum size $s = C_*(f_{M_k})$. Apply the simplification claim so that $C$ has $\le s$ gates, no constants, no unreachable gates, and all gates have fan-in $\ge 2$ over distinct wires. Let $g_1$ be the first gate in topological order; every input to $g_1$ is a variable in $\{x_1, y_1, \dots, x_k, y_k\}$, and $g_1$ has at least two variable inputs. Choose one variable $v$ feeding into $g_1$, say $v \in \{x_i, y_i\}$ for some $i \in \{1, \dots, k\}$.
- If $g_1$ is an $\bigvee$-gate, define the restriction $\rho$ setting $v := 1$ and setting the partner variable in $\{x_i, y_i\} \setminus \{v\}$ to $0$. Under $\rho$, $x_i \land y_i = 0$ so $f_{M_k}|_\rho \equiv f_{M_{k-1}}$, while $g_1|_\rho \equiv 1$ because $v = 1$ feeds into the $\bigvee$-gate $g_1$.
- If $g_1$ is an $\bigwedge$-gate, define the restriction $\rho$ setting $x_i := 0$ and $y_i := 0$. Under $\rho$, $f_{M_k}|_\rho \equiv f_{M_{k-1}}$, while $g_1|_\rho \equiv 0$ because $v = 0$ feeds into the $\bigwedge$-gate $g_1$.

In either case, $g_1$ cannot be the output gate because $f_{M_{k-1}}$ is non-constant for $k \ge 3$. Substituting the fixed constants $\rho(x_i), \rho(y_i)$ for $x_i, y_i$ and replacing $g_1$ by its constant value $g_1|_\rho \in \{0, 1\}$ eliminates $g_1$ without introducing new gates; applying the simplification claim to the remaining circuit on the $2(k-1)$ unfixed variables (noting $k - 1 \ge 2$, so $f_{M_{k-1}}$ is neither constant nor a single variable) yields a monotone circuit $C|_\rho$ of size at most $s - 1$ computing $f_{M_{k-1}}$. By the induction hypothesis, $s - 1 \ge C_*(f_{M_{k-1}}) \ge k$, so $s \ge k + 1$. $\square$

---

## Main Theorem (Negative Resolution of Problem 8.1 and Problem 21)

**Theorem 3.** *For every finite simple undirected graph $G = (V, E)$ with $|E| \ge 1$ and maximum degree $d = \Delta(G) \ge 1$,*
$$L_*(f_G) \ge C_*(f_G) \ge \max\left(1,\ \frac{\tau(G)}{2d}\right) \ge \max\left(1,\ \frac{|E|}{2d^2}\right).$$
*Moreover, unconditionally,*
$$C_*(f_G) \ge \frac{1}{\sqrt{2}}\sqrt{\frac{\tau(G)}{d}} \ge \frac{1}{\sqrt{2}}\frac{\sqrt{|E|}}{d},$$
*and whenever $\tau(G) > 2d$ (respectively $|E| > 2d^2$), we have the strict stronger bound $C_*(f_G) > \sqrt{\tau(G)/d}$ (respectively $C_*(f_G) > \sqrt{|E|}/d$).*

*In particular, the answer to **both parts of Problem 8.1** (`SIAM J. Comput.` 36(1) §8, p. 17; `ECCC TR05-021 rev 2` §8, p. 17) and **both parts of Problem 21** (`ECCC TR05-021` §7, p. 15) is **NO**: there do not exist graphs $G$ of maximum degree $d$ with $L_*(f_G) = o(\tau(G)/d)$, $C_*(f_G) = o(\sqrt{\tau(G)/d})$, $L_*(f_G) = o(|E|/d^2)$, or $C_*(f_G) = o(\sqrt{|E|}/d)$.*

*Proof.* Fix any simple graph $G = (V, E)$ with $|E| \ge 1$ and maximum degree $d \ge 1$, and let $m = m(G) \ge 1$.
1. Let $M \subseteq E$ be an induced matching of size $m$. Setting $x_v := 0$ for all $v \in V \setminus V(M)$ eliminates every monomial $x_u x_v$ outside $M$ (because $M$ is induced, no edge of $G$ joins two vertices of $V(M)$ outside $M$), restricting $f_G$ to $f_M \cong f_{M_m}$. Substituting constants $0$ into a monotone unbounded fan-in circuit for $f_G$ does not increase gate count, so $C_*(f_G) \ge C_*(f_{M_m})$.
2. If $m = 1$, Lemma 1 yields $\tau(G) \le 2d$, so $\tau(G)/(2d) \le 1$ and $|E|/(2d^2) \le 1$, while Lemma 2 gives $L_*(f_G) \ge C_*(f_G) \ge C_*(f_{M_1}) = 1$. Hence $L_*(f_G) \ge C_*(f_G) \ge \max(1, \tau(G)/(2d)) \ge \max(1, |E|/(2d^2))$.
3. If $m \ge 2$, Lemma 2 and Lemma 1 give
   $$L_*(f_G) \ge C_*(f_G) \ge C_*(f_{M_m}) = m + 1 \ge \frac{\tau(G)}{2d} + 1 \ge \frac{|E|}{2d^2} + 1.$$
4. For the square-root comparison, write $u = \tau(G)/d > 0$ (resp., $u = |E|/d^2 > 0$). If $u \le 2$, then $\sqrt{u} \le \sqrt{2}$, so $C_*(f_G) \ge 1 \ge \frac{1}{\sqrt{2}}\sqrt{u}$. If $u > 2$, then $m \ge \lceil u/2 \rceil \ge 2$, so by (3),
   $$C_*(f_G) \ge \frac{u}{2} + 1 > \sqrt{u},$$
   because $\bigl(\frac{u}{2} + 1\bigr)^2 - u = \frac{u^2}{4} + 1 > 0$ for all $u \in \mathbb{R}$. $\square$

---

## Corollary (Unbounded Fan-In Single-Level Conjecture for Bounded-Degree Graphs)

Combining Theorem 3 with Jukna's upper bound $L_*^1(f_G) \le 2\tau(G) + 1$ (`SICOMP` 2006, p. 5, eq. (1.2); `ECCC TR05-021 rev 2`, pp. 2, 5, eq. (2)) yields:

**Corollary 4.** *For every simple graph $G = (V, E)$ with $|E| \ge 1$ and maximum degree $d = \Delta(G) \ge 1$,*
$$\frac{L_*^1(f_G)}{L_*(f_G)} \le \frac{2\tau(G) + 1}{\max(1,\ \tau(G)/(2d))} \le 4d + 1.$$
*Hence, for all bounded-degree graphs ($d = O(1)$), the unbounded fan-in single-level gap is $O(1)$, eliminating the $m(G) = \Omega(n)$ induced-matching hypothesis required after Theorem 2.3 in `SICOMP` 2006 (p. 5) whenever $d = O(1)$.*

*Proof.* If $\tau(G) \le 2d$, then $L_*(f_G) \ge 1$ and $L_*^1(f_G) \le 2\tau(G) + 1 \le 4d + 1$. If $\tau(G) > 2d$, then $L_*(f_G) \ge \frac{\tau(G)}{2d} + 1 > \frac{\tau(G)}{2d}$, so $\frac{2\tau(G) + 1}{L_*(f_G)} < 4d + \frac{2d}{\tau(G)} < 4d + 1$. $\square$

---

## Scope Clarification

- Both **Problem 8.1** (`SIAM J. Comput.` 36(1):83–98, §8, p. 17; `ECCC TR05-021 rev 2` §8, p. 17) and **Problem 21** (`ECCC TR05-021` §7, p. 15) are completely resolved (`NO`) for all $n$ and all $d \ge 1$ (whether $d$ is constant or grows arbitrarily with $n$).
- Separate open questions in `SICOMP` §8 (`Problem 8.2` on fan-in-2 monotone size $C(f_G) \ge n^{1+\epsilon}$, `Problem 8.3` on unbounded fan-in graph representation $C_*^1(G)$ vs $C_*(G)$ where `Comment #1` to `TR05-021` proved an $\Omega((\log n)^{1/2-o(1)})$ separation for saturated Sylvester graphs with $d = \Theta(n)$, and `Problems 8.4–8.5`) remain untouched and outside the scope of Problem 8.1 / Problem 21.
