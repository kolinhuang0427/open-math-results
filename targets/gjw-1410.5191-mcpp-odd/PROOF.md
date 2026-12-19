# Unweighted Simple Mixed Chinese Postman Is $\mathsf{NP}$-Complete with $k = 2$ Odd-Degree Vertices

## Target Statement and Primary Source

We resolve the open problem posed by van Bevern, Niedermeier, Sorge, and Weller (2015) and restated by Gutin, Jones, and Wahlström (*Structural Parameterizations of the Mixed Chinese Postman Problem*, `arXiv:1410.5191v3`, Section 6, L1041–1043; *SIAM J. Discrete Math.* 30(4):2177–2205, 2016), and reaffirmed explicitly open at *Rolf Fest* (July 21, 2026, Open Question 6):

> **Verbatim (`arXiv:1410.5191v3`, §6, L1041–1043):**
> *"We call a vertex $v$ of $G$ even if the total number of arcs and edges incident to $v$ is even. Another parameterization of MCPP in [van Bevern et al.] is motivated by the fact that if each vertex of $G$ is even, then MCPP is polynomial-time solvable [Edmonds & Johnson 1973]. van Bevern et al. ask whether MCPP parameterized by the number of non-even vertices is FPT."*
>
> **Verbatim (*Rolf Fest*, July 21, 2026, Open Question 6):**
> *"Question: Is Mixed Chinese Postman in XP or even FPT wrt. the number of odd-degree vertices?"*

By the handshaking lemma on the underlying undirected graph, the number $k = |S|$ of non-even (odd total-degree) vertices in any mixed graph is always even. The boundary case $k = 0$ is polynomial-time solvable (Edmonds and Johnson, *Math. Program.* 5:88–124, 1973). We prove that the very next case $k = 2$ — and indeed every fixed even $k \ge 2$ — is already $\mathsf{NP}$-complete, even for unweighted, simple, strongly connected mixed graphs of maximum total degree $8$.

---

## Main Results

**Theorem 1.** *For every fixed even integer $k \ge 2$, the decision version of the unweighted Mixed Chinese Postman Problem (`MCPP`, all edge and arc weights equal to $1$) is $\mathsf{NP}$-complete even when restricted to simple, strongly connected mixed graphs of maximum total degree $8$ having **exactly $k$ non-even vertices**.*

**Corollary 2 (Complete Parameterized Complexity Dichotomy).** *Unless $\mathsf{P} = \mathsf{NP}$, both unweighted and weighted `MCPP` parameterized by the number $k$ of non-even vertices are neither in $\mathsf{FPT}$ nor in $\mathsf{XP}$ (they are $\mathsf{para\text{-}NP}$-complete). Combined with Edmonds and Johnson (1973), `MCPP` parameterized by $k$ exhibits a sharp dichotomy: in $\mathsf{P}$ for $k = 0$, and $\mathsf{NP}$-complete for every fixed even $k \ge 2$.*

---

## 1. Preliminaries and Circulation Equivalence

Following `arXiv:1410.5191v3` (§1, L94–106), a **mixed graph** is a triple $G = (V, E, A)$, where $E$ is a set of undirected edges and $A$ is a set of directed arcs. We call $G$ **simple** if it has no self-loops and at most one element of $E \cup A$ between any unordered pair $\{u, v\} \subseteq V$. We call $G$ **strongly connected** if for every ordered pair $(x, y) \in V \times V$ there is a directed walk from $x$ to $y$ traversing every arc of $A$ in its forward direction and every edge of $E$ in either direction. The **total degree** of a vertex $v \in V$ is
$$\deg_G(v) \;:=\; \deg_E(v) + \deg_A^+(v) + \deg_A^-(v),$$
and $S(G) := \{v \in V : \deg_G(v) \equiv 1 \pmod 2\}$ is the set of **non-even** (odd-degree) vertices.

In the **Mixed Chinese Postman Problem (`MCPP`)**, given a strongly connected mixed graph $G = (V, E, A)$, a weight function $w : E \cup A \to \mathbb{Z}_{\ge 0}$ ($w \equiv 1$ in the unweighted case), and a budget $W \in \mathbb{Z}_{\ge 0}$, we ask whether $G$ admits a closed walk of total weight at most $W$ that traverses every edge in $E$ and every arc in $A$ at least once.

Fix an arbitrary reference orientation $(u_e, v_e)$ for each undirected edge $e = \{u_e, v_e\} \in E$. For integer vectors $f, g \in \mathbb{Z}_{\ge 0}^E$ and $z \in \mathbb{Z}_{\ge 1}^A$, define the **net flow** on $e \in E$ by $y_e := f_e - g_e \in \mathbb{Z}$, and the **net outflow (divergence)** at each vertex $v \in V$ by
$$(\nabla \cdot (y, z))(v) \;:=\; \sum_{e \in E : u_e = v} y_e - \sum_{e \in E : v_e = v} y_e + \sum_{a = (v, x) \in A} z_a - \sum_{a = (x, v) \in A} z_a.$$

**Lemma 1 (Circulation Equivalence and $\mathsf{NP}$ Membership).** *Let $G = (V, E, A)$ be a strongly connected mixed graph with nonnegative integer weights $w : E \cup A \to \mathbb{Z}_{\ge 0}$.*
1. *$G$ admits a closed walk traversing every edge and arc at least once of total weight at most $W$ if and only if there exist $(f, g, z) \in \mathbb{Z}_{\ge 0}^E \times \mathbb{Z}_{\ge 0}^E \times \mathbb{Z}_{\ge 1}^A$ such that:*
   - *$f_e + g_e \ge 1$ for all $e \in E$,*
   - *$(\nabla \cdot (f - g, z))(v) = 0$ for all $v \in V$, and*
   - *$\sum_{e \in E} w(e)(f_e + g_e) + \sum_{a \in A} w(a) z_a \le W$.*
2. *Whenever such a triple $(f, g, z)$ exists, there exists one of no greater weight satisfying $f_e + g_e \le |E| + |A| + 1$ for all $e \in E$ and $z_a \le |E| + |A| + 1$ for all $a \in A$. In particular, `MCPP` (both unweighted and weighted) belongs to $\mathsf{NP}$.*

*Proof.*
(1) Given a closed walk traversing each edge $e \in E$ $f_e$ times from $u_e$ to $v_e$ and $g_e$ times from $v_e$ to $u_e$ (so $f_e + g_e \ge 1$) and each arc $a \in A$ $z_a \ge 1$ times, every visit to a vertex $v$ enters and leaves $v$ equally often, so $(\nabla \cdot (f - g, z))(v) = 0$, and the walk weight is $\sum_e w(e)(f_e + g_e) + \sum_a w(a) z_a \le W$. Conversely, given $(f, g, z)$ satisfying the three conditions, form the directed multigraph $H$ on vertex set $V$ containing $f_e$ copies of $(u_e, v_e)$ and $g_e$ copies of $(v_e, u_e)$ for each $e \in E$, and $z_a$ copies of $a$ for each $a \in A$. Since $f_e + g_e \ge 1$ and $z_a \ge 1$, every edge and arc of $G$ appears in $H$; since $G$ is strongly connected, $H$ is weakly connected. Because $(\nabla \cdot (f - g, z))(v) = 0$, every vertex of $H$ has equal in-degree and out-degree. By Euler's theorem for directed multigraphs, $H$ has an Eulerian circuit, which is a closed walk in $G$ covering every edge and arc at least once with weight $\sum_e w(e)(f_e + g_e) + \sum_a w(a) z_a \le W$.

(2) Let $(f, g, z)$ be feasible of minimum total weight, and among those minimize $\sum_e (f_e + g_e) + \sum_a z_a$. Build the directed multigraph $H_{\mathrm{ex}}$ of *excess* traversals on $V$: for each $a \in A$, include $z_a - 1$ copies of $a$; for each $e \in E$, choose one mandatory traversal (oriented from $u_e$ to $v_e$ if $f_e \ge 1$, else from $v_e$ to $u_e$) and put the remaining $(f_e + g_e - 1)$ traversals into $H_{\mathrm{ex}}$. Notice $H_{\mathrm{ex}}$ contains no directed cycle: removing any directed cycle from $H_{\mathrm{ex}}$ preserves flow conservation and all lower bounds $f_e + g_e \ge 1, z_a \ge 1$, while strictly decreasing $\sum_e (f_e + g_e) + \sum_a z_a$ without increasing weight (since $w \ge 0$). Hence $H_{\mathrm{ex}}$ is a directed acyclic multigraph whose vertex imbalances $\deg^+_{H_{\mathrm{ex}}}(v) - \deg^-_{H_{\mathrm{ex}}}(v)$ cancel those of the single mandatory traversal of each element of $E \cup A$. The sum of all positive imbalances of the mandatory traversals is at most $|E| + |A|$. Decomposing the DAG $H_{\mathrm{ex}}$ into directed paths from positive-imbalance vertices to negative-imbalance vertices yields at most $|E| + |A|$ simple paths, so each edge or arc of $G$ appears at most $|E| + |A|$ times in $H_{\mathrm{ex}}$, giving $f_e + g_e \le |E| + |A| + 1$ and $z_a \le |E| + |A| + 1$. Thus $(f, g, z)$ has polynomial bit-length and all feasibility conditions in (1) are checkable in polynomial time, proving `MCPP` $\in \mathsf{NP}$. $\blacksquare$

Define the **extra cost** of a feasible circulation $(f, g, z)$ by
$$\Delta(f, g, z) \;:=\; \sum_{e \in E} w(e)(f_e + g_e - 1) + \sum_{a \in A} w(a)(z_a - 1) \;\ge\; 0,$$
so total weight is $W_{\mathrm{base}}(G) + \Delta(f, g, z)$ where $W_{\mathrm{base}}(G) := \sum_{e \in E} w(e) + \sum_{a \in A} w(a)$. For any $f_e, g_e \in \mathbb{Z}_{\ge 0}$ with $f_e + g_e \ge 1$ and $y_e = f_e - g_e$, we have
$$f_e + g_e - 1 \;\ge\; \phi(y_e) \;:=\; \begin{cases} 1 & \text{if } y_e = 0, \\ |y_e| - 1 & \text{if } |y_e| \ge 1, \end{cases}$$
with equality achievable for every $y_e \in \mathbb{Z}$ (take $f_e = g_e = 1$ if $y_e = 0$; $f_e = y_e, g_e = 0$ if $y_e > 0$; $f_e = 0, g_e = -y_e$ if $y_e < 0$).

**Lemma 2 (Subdivision Equivalence).** *Let $G$ be a strongly connected mixed multigraph with positive integer weights $w : E \cup A \to \mathbb{Z}_{\ge 1}$. Let $\widetilde{G}$ be the unweighted mixed multigraph obtained from $G$ by replacing each arc $a = (u, v) \in A$ of weight $w(a) \ge 2$ with a directed path of $w(a)$ weight-$1$ arcs $(u = x_0 \to x_1 \to \dots \to x_{w(a)} = v)$, and replacing each edge $e = \{u, v\} \in E$ of weight $w(e) \ge 2$ with an undirected path of $w(e)$ weight-$1$ edges $(u = x_0 - x_1 - \dots - x_{w(e)} = v)$, using pairwise disjoint fresh internal vertices. Then:*
1. *$\widetilde{G}$ is strongly connected and has the exact same set of non-even vertices as $G$: $S(\widetilde{G}) = S(G)$.*
2. *$W_{\mathrm{base}}(\widetilde{G}) = W_{\mathrm{base}}(G)$ and the minimum extra cost satisfies $\Delta_{\min}(\widetilde{G}) = \Delta_{\min}(G)$.*

*Proof.*
(1) Every fresh internal vertex has total degree $2$ (either one incoming and one outgoing arc, or two undirected edges), so $S(\widetilde{G}) = S(G)$, and replacing an arc or edge by a path of the same type preserves strong connectivity.

(2) Clearly $W_{\mathrm{base}}(\widetilde{G}) = \sum_e w(e) + \sum_a w(a) = W_{\mathrm{base}}(G)$. Any feasible circulation $(f, g, z)$ on $G$ extends to a feasible circulation on $\widetilde{G}$ of the exact same extra cost $\Delta(f, g, z)$ by assigning every arc along the subdivided path of $a$ multiplicity $z_a$, and every edge along the subdivided path of $e$ multiplicities $(f_e, g_e)$. Conversely, let $(\widetilde{f}, \widetilde{g}, \widetilde{z})$ be a feasible circulation on $\widetilde{G}$.
- On the subdivided path $Q_a = (u = x_0 \to x_1 \to \dots \to x_w = v)$ of an arc $a \in A$, flow conservation at each internal vertex $x_r$ ($1 \le r \le w - 1$) forces $\widetilde{z}(x_{r-1}, x_r) = \widetilde{z}(x_r, x_{r+1})$. Setting $z_a := \widetilde{z}(x_0, x_1) \ge 1$, the path contributes $w(a)(z_a - 1)$ to $\Delta(\widetilde{f}, \widetilde{g}, \widetilde{z})$ and transfers net flow $z_a$ from $u$ to $v$.
- On the subdivided path $Q_e = (u = x_0 - x_1 - \dots - x_w = v)$ of an edge $e \in E$ (oriented from $x_{r-1}$ to $x_r$), flow conservation at each internal vertex $x_r$ ($1 \le r \le w - 1$) forces the net flow $\widetilde{y}_r := \widetilde{f}_r - \widetilde{g}_r$ to be constant along $Q_e$: $\widetilde{y}_1 = \dots = \widetilde{y}_w =: y_e \in \mathbb{Z}$. For each $r \in \{1, \dots, w\}$, $\widetilde{f}_r + \widetilde{g}_r - 1 \ge \phi(y_e)$, so the path contributes at least $w(e)\phi(y_e)$ to $\Delta(\widetilde{f}, \widetilde{g}, \widetilde{z})$. Choosing $(f_e, g_e)$ achieving $f_e - g_e = y_e$ and $f_e + g_e - 1 = \phi(y_e)$ produces a feasible circulation $(f, g, z)$ on $G$ with $\Delta(f, g, z) \le \Delta(\widetilde{f}, \widetilde{g}, \widetilde{z})$. Thus $\Delta_{\min}(\widetilde{G}) = \Delta_{\min}(G)$. $\blacksquare$

---

## 2. Polynomial-Time Reduction from `3-SAT`

Let $\varphi = C_1 \wedge C_2 \wedge \dots \wedge C_m$ be an arbitrary instance of `3-SAT` over $n \ge 1$ Boolean variables $x_1, \dots, x_n$ and $m \ge 1$ clauses, where each clause $C_j = (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$ is a disjunction of $3$ literals (repeated variables or literals within a clause are permitted). Fix any even integer $k \ge 2$ and set $p := (k - 2) / 2 \in \mathbb{Z}_{\ge 0}$.

For each $i \in \{1, \dots, n\}$, let $L_i^+$ be the number of occurrences of the positive literal $x_i$ across $C_1, \dots, C_m$ (counting multiplicity), let $L_i^-$ be the number of occurrences of $\neg x_i$, and set
$$q_i \;:=\; \max(L_i^+,\; L_i^-,\; 1), \qquad Q \;:=\; \sum_{i=1}^n q_i, \qquad B_0 \;:=\; 3 Q, \qquad B_k \;:=\; B_0 + p, \qquad M_k \;:=\; B_k + 1.$$
Note that $\sum_{i=1}^n (L_i^+ + L_i^-) = 3 m \le 2 Q$ and $M_k = 3 Q + p + 1 \ge 4$.

### 2.1 Weighted Construction $G_{\varphi, k}$

We first construct a weighted strongly connected mixed multigraph $G_{\varphi, k} = (V, E, A)$ using two positive integer weights: **light** ($w = 1$) and **heavy** ($w = M_k$). Whenever we refer to a **double-arc gadget** $\mathrm{DA}(u, v)$ from $u$ to $v$, we mean the parallel pair consisting of **one heavy directed arc $(u, v)$** and **one heavy undirected edge $\{u, v\}$** (oriented from $u$ to $v$ for reference). Observe that $\mathrm{DA}(u, v)$ adds $+2$ to the total degree of both $u$ and $v$.

1. **Variable chain ($A_{\mathrm{light}}$ and heavy slot/return arcs):**
   Create $n + 1$ chain vertices $s = v_0, v_1, \dots, v_n = t$. For each $i \in \{1, \dots, n\}$, connect $v_{i-1}$ to $v_i$ by two internally vertex-disjoint paths $P_i^T$ (representing $x_i = \mathrm{true}$) and $P_i^F$ (representing $x_i = \mathrm{false}$), each composed of $q_i$ consecutive **slots** of $3$ light arcs separated by $q_i - 1$ fresh vertices $w_1, \dots, w_{q_i - 1}$ (writing $w_0 := v_{i-1}$ and $w_{q_i} := v_i$):
   - On $P_i^T$, the first $L_i^+$ slots correspond bijectively to the $L_i^+$ positive occurrences $(j, r)$ of $x_i$; on $P_i^F$, the first $L_i^-$ slots correspond bijectively to the $L_i^-$ negative occurrences $(j, r)$ of $\neg x_i$. Each **clause slot** $(j, r)$ between $w_{s-1}$ and $w_s$ introduces two fresh vertices $a_{j,r}, b_{j,r}$, three **light directed arcs**
     $$(w_{s-1}, a_{j,r}), \qquad (b_{j,r}, a_{j,r}), \qquad (b_{j,r}, w_s),$$
     and **two heavy directed arcs** $(a_{j,r}, b_{j,r})$.
   - Each remaining slot (the $q_i - L_i^+$ unused slots on $P_i^T$ and $q_i - L_i^-$ unused slots on $P_i^F$) is a **dummy slot** between $w_{s-1}$ and $w_s$ introducing two fresh vertices $u_1, u_2$ and three forward **light directed arcs**
     $$(w_{s-1}, u_1), \qquad (u_1, u_2), \qquad (u_2, w_s).$$
   Finally, add **three heavy directed return arcs** $(t, s)$.

2. **Clause gadgets:**
   For each clause $C_j = (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$ ($j \in \{1, \dots, m\}$), introduce two fresh vertices $c_j$ and $c'_j$, add **two heavy directed arcs** $(c'_j, c_j)$, and for each $r \in \{1, 2, 3\}$ (with dedicated clause slot $(a_{j,r}, b_{j,r})$) add three double-arc gadgets:
   $$\mathrm{DA}(a_{j,r}, b_{j,r}), \qquad \mathrm{DA}(c_j, b_{j,r}), \qquad \mathrm{DA}(a_{j,r}, c'_j).$$

3. **Chained leaf-padding for $k > 2$ ($p = (k - 2) / 2 \ge 1$):**
   If $p \ge 1$, introduce $2p$ fresh vertices $u_1^{(1)}, u_2^{(1)}, \dots, u_1^{(p)}, u_2^{(p)}$. Setting $u_1^{(0)} := s$, for each $r \in \{1, \dots, p\}$ add a heavy directed $2$-cycle consisting of one **heavy directed arc** $(u_1^{(r-1)}, u_1^{(r)})$ and one **heavy directed arc** $(u_1^{(r)}, u_1^{(r-1)})$, plus one **light undirected leaf edge** $\{u_1^{(r)}, u_2^{(r)}\}$.

### 2.2 Unweighted Simple Graph $\widetilde{G}_{\varphi, k}$ and Budget

Apply Lemma 2 to $G_{\varphi, k}$: subdivide every heavy arc and every heavy undirected edge (each of weight $M_k$) into a path of length $M_k$ of weight-$1$ arcs or edges, respectively, leaving every light arc and light leaf edge untouched (weight $1$). Denote the resulting unweighted mixed graph by $\widetilde{G}_{\varphi, k} = (\widetilde{V}, \widetilde{E}, \widetilde{A})$, and set the MCPP decision threshold to
$$W_{\varphi, k} \;:=\; |\widetilde{E}| + |\widetilde{A}| + B_k.$$

---

## 3. Correctness Proof

**Lemma 3 (Structural Invariants and Polynomial Size).** *For every `3-SAT` instance $\varphi$ ($n \ge 1, m \ge 1$) and every fixed even $k \ge 2$:*
1. *$\widetilde{G}_{\varphi, k}$ is a **simple** unweighted mixed graph (zero self-loops, at most one edge or arc between any unordered pair of vertices).*
2. *$\widetilde{G}_{\varphi, k}$ is **strongly connected**.*
3. *The set of non-even vertices of $\widetilde{G}_{\varphi, k}$ is exactly $S(\widetilde{G}_{\varphi, k}) = \{s, t\} \cup \{u_1^{(r)}, u_2^{(r)} : 1 \le r \le p\}$, of size exactly $k$, and $\max_{v \in \widetilde{V}} \deg_{\widetilde{G}_{\varphi, k}}(v) = 8$.*
4. *The exact sizes are:*
   - *$|V(G_{\varphi, k})| = 6 Q - n + 2 m + 2 p + 1$, $|A_{\mathrm{light}}| = 6 Q$, $|E_{\mathrm{light}}| = p$, $|A_{\mathrm{heavy}}| = 17 m + 2 p + 3$, $|E_{\mathrm{heavy}}| = 9 m$;*
   - *$|\widetilde{V}| = (6 Q - n + 2 m + 2 p + 1) + (26 m + 2 p + 3) B_k = O((m + k)(n + m + k))$,*
   - *$|\widetilde{A}| = 6 Q + (17 m + 2 p + 3) M_k$ and $|\widetilde{E}| = p + 9 m M_k$,*
   *so $\widetilde{G}_{\varphi, k}$ and $W_{\varphi, k}$ are constructible in polynomial time.*

*Proof.*
(1) Every heavy arc or heavy edge of $G_{\varphi, k}$ is replaced by a path of length $M_k \ge 4$ with pairwise disjoint fresh internal vertices, so no subdivided path creates a self-loop or connects two original vertices directly, and no two subdivided paths share an internal vertex. Among the unsubdivided light elements: every light arc $(w_{s-1}, a_{j,r}), (b_{j,r}, a_{j,r}), (b_{j,r}, w_s)$ in a clause slot and $(w_{s-1}, u_1), (u_1, u_2), (u_2, w_s)$ in a dummy slot has at least one fresh internal endpoint unique to its slot, and its three unordered vertex pairs are pairwise distinct because $w_{s-1} \neq w_s$ ($v_{i-1} \neq v_i$ and all separator vertices are fresh); every light leaf edge $\{u_1^{(r)}, u_2^{(r)}\}$ has a fresh degree-$1$ endpoint $u_2^{(r)}$ incident to no other edge or arc. Hence $\widetilde{G}_{\varphi, k}$ is simple.

(2) By Lemma 2(1), it suffices to check strong connectivity of $G_{\varphi, k}$. For every slot between $w_{s-1}$ and $w_s$, there is a directed path from $w_{s-1}$ to $w_s$: either $w_{s-1} \to u_1 \to u_2 \to w_s$ (dummy slot) or $w_{s-1} \to a_{j,r} \to b_{j,r} \to w_s$ using a heavy arc $(a_{j,r}, b_{j,r})$ (clause slot). Composing slots gives a directed path from $s = v_0$ to $t = v_n$ passing through every chain vertex, separator, and slot vertex; the heavy return arcs $(t, s)$ close these into directed cycles through $s$. For each clause $C_j$, choosing any $r \in \{1, 2, 3\}$ yields the directed path $a_{j,r} \to c'_j \to c_j \to b_{j,r}$ (using the heavy arcs of $\mathrm{DA}(a_{j,r}, c'_j)$, $(c'_j, c_j)$, and $\mathrm{DA}(c_j, b_{j,r})$), placing both $c_j$ and $c'_j$ on a directed cycle through $s$. Finally, the padding vertices $u_1^{(r)}$ lie on heavy directed $2$-cycles chained to $s$, and each leaf $u_2^{(r)}$ is connected to $u_1^{(r)}$ by an undirected edge. Thus $G_{\varphi, k}$ and $\widetilde{G}_{\varphi, k}$ are strongly connected.

(3) Counting total incident edges and arcs at every vertex of $G_{\varphi, k}$ (and noting all subdivision vertices have total degree $2$):

| Vertex | Incident edges and arcs in $G_{\varphi, k}$ | Total degree | Parity |
|---|---|---|---|
| $s = v_0$ | $2$ light out ($P_1^T, P_1^F$), $3$ heavy in ($t \to s$), plus $2$ heavy if $p \ge 1$ | $5$ ($p=0$) or $7$ ($p \ge 1$) | **odd** |
| $t = v_n$ | $2$ light in ($P_n^T, P_n^F$), $3$ heavy out ($t \to s$) | $5$ | **odd** |
| $v_i$ ($1 \le i \le n-1$) | $2$ light in, $2$ light out | $4$ | even |
| Separator $w_s$ | $1$ light in, $1$ light out | $2$ | even |
| Dummy slot $u_1, u_2$ | $1$ light in, $1$ light out | $2$ | even |
| Clause slot $a_{j,r}$ | $2$ light in, $2$ heavy out $(a_{j,r}, b_{j,r})$, $2$ in $\mathrm{DA}(a_{j,r}, b_{j,r})$, $2$ in $\mathrm{DA}(a_{j,r}, c'_j)$ | $8$ | even |
| Clause slot $b_{j,r}$ | $2$ light out, $2$ heavy in $(a_{j,r}, b_{j,r})$, $2$ in $\mathrm{DA}(a_{j,r}, b_{j,r})$, $2$ in $\mathrm{DA}(c_j, b_{j,r})$ | $8$ | even |
| Clause vertex $c_j$ | $2$ heavy in $(c'_j, c_j)$, $3 \times 2$ in $\mathrm{DA}(c_j, b_{j,r})$ ($r=1,2,3$) | $8$ | even |
| Clause vertex $c'_j$ | $2$ heavy out $(c'_j, c_j)$, $3 \times 2$ in $\mathrm{DA}(a_{j,r}, c'_j)$ ($r=1,2,3$) | $8$ | even |
| Padding $u_1^{(r)}$ ($1 \le r < p$) | $4$ heavy ($2$-cycles), $1$ light leaf | $5$ | **odd** |
| Padding $u_1^{(p)}$ ($p \ge 1$) | $2$ heavy ($2$-cycle), $1$ light leaf | $3$ | **odd** |
| Padding $u_2^{(r)}$ ($1 \le r \le p$) | $1$ light leaf | $1$ | **odd** |
| Subdivision vertices | $2$ weight-$1$ arcs or $2$ weight-$1$ edges | $2$ | even |

Thus $|S(\widetilde{G}_{\varphi, k})| = 2 + 2p = k$ and $\max_{v \in \widetilde{V}} \deg_{\widetilde{G}_{\varphi, k}}(v) = 8$.

(4) Direct summation: there are $n + 1$ chain vertices, $2(Q - n)$ separators, $2 \cdot (2 Q) = 4 Q$ slot internal vertices ($6m$ in clause slots and $4Q - 6m$ in dummy slots), $2m$ clause vertices, and $2p$ padding vertices, totaling $6Q - n + 2m + 2p + 1$. Each of the $2Q$ slots has $3$ light arcs ($|A_{\mathrm{light}}| = 6Q$); $|E_{\mathrm{light}}| = p$; heavy arcs consist of $3$ return arcs, $6m$ fixed slot arcs $(a_{j,r}, b_{j,r})$, $2m$ clause arcs $(c'_j, c_j)$, $9m$ double-arc heavy arcs, and $2p$ padding arcs ($|A_{\mathrm{heavy}}| = 17m + 2p + 3$); heavy edges consist of $9m$ double-arc heavy edges. Subdividing each of the $26m + 2p + 3$ heavy elements adds $M_k - 1 = B_k$ vertices and replaces $1$ element by $M_k$ elements. Since $Q \le 3m + n$, we have $B_k \le 9m + 3n + p$, giving polynomial size $O((m + k)(n + m + k))$. $\blacksquare$

---

**Lemma 4 (Completeness).** *If $\varphi$ is satisfiable, then $\widetilde{G}_{\varphi, k}$ admits a closed walk traversing every edge and arc at least once of total weight exactly $W_{\varphi, k} = |\widetilde{E}| + |\widetilde{A}| + B_k$.*

*Proof.*
By Lemmas 1 and 2, it suffices to exhibit a feasible circulation $(f, g, z)$ on the weighted multigraph $G_{\varphi, k}$ with extra cost $\Delta(f, g, z) = B_k$. Let $\tau : \{1, \dots, n\} \to \{\mathrm{true}, \mathrm{false}\}$ be a satisfying assignment of $\varphi$. For each clause $C_j$, fix one index $r^*(j) \in \{1, 2, 3\}$ such that literal $\ell_{j, r^*(j)}$ evaluates to $\mathrm{true}$ under $\tau$. Define $(f, g, z)$ as follows:
1. **Light arcs ($A_{\mathrm{light}}$):** For each variable $i \in \{1, \dots, n\}$, set $z_a := 2$ on every light arc $a$ of $P_i^T$ and $z_a := 1$ on every light arc $a$ of $P_i^F$ if $\tau(i) = \mathrm{true}$; swap the assignments ($z_a := 1$ on $P_i^T$, $z_a := 2$ on $P_i^F$) if $\tau(i) = \mathrm{false}$.
2. **All heavy directed arcs ($A_{\mathrm{heavy}}$):** Set $z_a := 1$.
3. **Heavy undirected edges ($E_{\mathrm{heavy}}$ in double-arc gadgets):** Recall that $\mathrm{DA}(u, v)$ has heavy arc $(u, v)$ with $z = 1$ and heavy edge $e = \{u, v\}$ oriented from $u$ to $v$. Setting $(f_e, g_e) = (1, 0)$ ($y_e = +1$, extra cost $0$) gives net flow $+2$ from $u$ to $v$; setting $(f_e, g_e) = (0, 1)$ ($y_e = -1$, extra cost $0$) gives net flow $0$ from $u$ to $v$. For each clause $C_j$ and each $r \in \{1, 2, 3\}$:
   - If $r = r^*(j)$ (so $\ell_{j, r}$ is true under $\tau$): set net flow $0$ ($y = -1$) on $\mathrm{DA}(a_{j,r}, b_{j,r})$, and net flow $+2$ ($y = +1$) on both $\mathrm{DA}(c_j, b_{j,r})$ and $\mathrm{DA}(a_{j,r}, c'_j)$.
   - If $r \neq r^*(j)$ and $\ell_{j, r}$ is true under $\tau$: set net flow $+2$ ($y = +1$) on $\mathrm{DA}(a_{j,r}, b_{j,r})$, and net flow $0$ ($y = -1$) on both $\mathrm{DA}(c_j, b_{j,r})$ and $\mathrm{DA}(a_{j,r}, c'_j)$.
   - If $r \neq r^*(j)$ and $\ell_{j, r}$ is false under $\tau$: set net flow $0$ ($y = -1$) on all three gadgets $\mathrm{DA}(a_{j,r}, b_{j,r})$, $\mathrm{DA}(c_j, b_{j,r})$, $\mathrm{DA}(a_{j,r}, c'_j)$.
4. **Light leaf edges ($E_{\mathrm{light}}$, for $p \ge 1$):** Set $(f_e, g_e) := (1, 1)$ ($y_e = 0$, extra cost $1$) on each $\{u_1^{(r)}, u_2^{(r)}\}$.

**Extra cost check:** Every heavy arc has $z_a - 1 = 0$ and every heavy edge has $f_e + g_e - 1 = 0$. On $A_{\mathrm{light}}$, exactly $3 q_i$ arcs per variable $i$ have $z_a = 2$ and the remaining $3 q_i$ have $z_a = 1$, contributing $\sum_{i=1}^n 3 q_i = 3 Q = B_0$. Each of the $p$ light leaf edges contributes $1$. Thus $\Delta(f, g, z) = B_0 + p = B_k$.

**Flow conservation check at every vertex of $G_{\varphi, k}$:**
- **$s = v_0$:** inflow $= 3$ (return arcs from $t$) $+ \mathbf{1}[p \ge 1]$ (from $u_1^{(1)}$); outflow $= 2 + 1$ (to $P_1^T, P_1^F$) $+ \mathbf{1}[p \ge 1]$ (to $u_1^{(1)}$). Balanced.
- **$t = v_n$:** inflow $= 2 + 1 = 3$ (from $P_n^T, P_n^F$); outflow $= 3$ (return arcs to $s$). Balanced.
- **$v_i$ ($1 \le i \le n-1$):** inflow $= 2 + 1 = 3$; outflow $= 2 + 1 = 3$. Balanced.
- **Separators $w_s$ and dummy-slot internal vertices $u_1, u_2$:** incoming and outgoing light arcs lie on the same path ($P_i^T$ or $P_i^F$), so both have equal flow ($2$ or $1$). Balanced.
- **Clause vertex $c_j$:** inflow $= 2$ (two heavy arcs from $c'_j$); net outflow across $\mathrm{DA}(c_j, b_{j,r})$ ($r=1,2,3$) $= 2$ (from $r = r^*(j)$) $+ 0 + 0 = 2$. Balanced.
- **Clause vertex $c'_j$:** net inflow across $\mathrm{DA}(a_{j,r}, c'_j)$ ($r=1,2,3$) $= 2$ (from $r = r^*(j)$) $+ 0 + 0 = 2$; outflow $= 2$ (two heavy arcs to $c_j$). Balanced.
- **Clause slot vertex $a_{j,r}$:**
  - If $\ell_{j,r}$ is true under $\tau$: light inflow $= 2 + 2 = 4$; heavy net outflow $= 2$ (two fixed arcs to $b_{j,r}$) $+ 2$ (via $\mathrm{DA}(a_{j,r}, c'_j)$ if $r = r^*(j)$, or via $\mathrm{DA}(a_{j,r}, b_{j,r})$ if $r \neq r^*(j)$) $= 4$. Balanced.
  - If $\ell_{j,r}$ is false under $\tau$: light inflow $= 1 + 1 = 2$; heavy net outflow $= 2$ (two fixed arcs to $b_{j,r}$) $+ 0 + 0 = 2$. Balanced.
- **Clause slot vertex $b_{j,r}$:**
  - If $\ell_{j,r}$ is true under $\tau$: light outflow $= 2 + 2 = 4$; heavy net inflow $= 2$ (two fixed arcs from $a_{j,r}$) $+ 2$ (via $\mathrm{DA}(c_j, b_{j,r})$ if $r = r^*(j)$, or via $\mathrm{DA}(a_{j,r}, b_{j,r})$ if $r \neq r^*(j)$) $= 4$. Balanced.
  - If $\ell_{j,r}$ is false under $\tau$: light outflow $= 1 + 1 = 2$; heavy net inflow $= 2$ (two fixed arcs from $a_{j,r}$) $+ 0 + 0 = 2$. Balanced.
- **Padding vertices ($p \ge 1$):** each $u_2^{(r)}$ has net flow $y = 0$; each $u_1^{(r)}$ has equal heavy inflow and outflow ($1$ from/to $u_1^{(r-1)}$, plus $1$ from/to $u_1^{(r+1)}$ if $r < p$) and net flow $0$ on its leaf edge. Balanced.

Thus $(f, g, z)$ is a valid circulation on $G_{\varphi, k}$ with extra cost $B_k$, completing the proof. $\blacksquare$

---

**Lemma 5 (Soundness).** *If $\widetilde{G}_{\varphi, k}$ admits a closed walk traversing every edge and arc at least once of total weight at most $W_{\varphi, k} = |\widetilde{E}| + |\widetilde{A}| + B_k$, then $\varphi$ is satisfiable.*

*Proof.*
By Lemmas 1 and 2, $G_{\varphi, k}$ admits a feasible circulation $(f, g, z)$ with extra cost $\Delta(f, g, z) \le B_k$. Recall $M_k = B_k + 1$.

**Step 1 (Heavy rigidity).** Every heavy arc $a \in A_{\mathrm{heavy}}$ contributes $M_k (z_a - 1) \le \Delta(f, g, z) \le B_k < M_k$, forcing $z_a = 1$. Every heavy undirected edge $e \in E_{\mathrm{heavy}}$ contributes $M_k (f_e + g_e - 1) \le B_k < M_k$, forcing $f_e + g_e = 1$ and hence $y_e = f_e - g_e \in \{-1, +1\}$. Consequently, every double-arc gadget $\mathrm{DA}(u, v)$ carries net flow $1 + y_e \in \{0, 2\}$ from $u$ to $v$.

**Step 2 (Leaf-padding forcing for $p \ge 1$).** For each $r \in \{1, \dots, p\}$, the leaf vertex $u_2^{(r)}$ is incident only to the single light undirected edge $e_r = \{u_1^{(r)}, u_2^{(r)}\}$. Flow conservation at $u_2^{(r)}$ forces $y_{e_r} = f_{e_r} - g_{e_r} = 0$, so $f_{e_r} + g_{e_r} \ge 1$ implies $f_{e_r} \ge 1, g_{e_r} \ge 1$, hence $f_{e_r} + g_{e_r} - 1 \ge 1$. Thus the $p$ light leaf edges contribute at least $p$ to $\Delta(f, g, z)$, leaving
$$\sum_{a \in A_{\mathrm{light}}} (z_a - 1) \;\le\; \Delta(f, g, z) - p \;\le\; B_k - p \;=\; B_0 \;=\; 3 Q.$$

**Step 3 (Parity $\{s, t\}$-join rigidity on $A_{\mathrm{light}}$).** Let $J := \{a \in A_{\mathrm{light}} : z_a \equiv 0 \pmod 2\}$ be the subset of light arcs carrying even multiplicity, and let $H_{\mathrm{light}}$ be the underlying undirected graph of $(V, A_{\mathrm{light}})$. Reduce flow conservation $(\nabla \cdot (y, z))(v) = 0$ modulo $2$ at every vertex $v \in V$:
- Every heavy arc ($z_a = 1$) and every heavy edge ($y_e = \pm 1$) contributes $1 \pmod 2$ to both its endpoints.
- Every light leaf edge ($y_{e_r} = 0$) contributes $0 \pmod 2$ to its endpoints $u_1^{(r)}, u_2^{(r)}$, which accounts for the odd degrees of $u_1^{(r)}$ and $u_2^{(r)}$ in $G_{\varphi, k}$.
- Every light arc $a \in A_{\mathrm{light}} \setminus J$ ($z_a$ odd) contributes $1 \pmod 2$, while every $a \in J$ ($z_a$ even) contributes $0 \pmod 2$.

Comparing with the total degree parity table in Lemma 3(3), we obtain for every vertex $v \in V$:
$$\deg_J(v) \;\equiv\; \begin{cases} 1 \pmod 2 & \text{if } v \in \{s, t\}, \\ 0 \pmod 2 & \text{if } v \notin \{s, t\}. \end{cases}$$
That is, $J$ is an $\{s, t\}$-join in $H_{\mathrm{light}}$. In particular, $s$ and $t$ lie in the same connected component of $(V, J)$, so $J$ contains a simple $s$–$t$ path $P$ in $H_{\mathrm{light}}$. By construction of the variable chain, $H_{\mathrm{light}}$ is the series connection of $n$ edge-disjoint diamonds $D_i = P_i^T \cup P_i^F$ ($i = 1, \dots, n$) joined at cut-vertices $v_1, \dots, v_{n-1}$, where $P_i^T$ and $P_i^F$ are internally vertex-disjoint paths between $v_{i-1}$ and $v_i$ of length $3 q_i$ each. Any simple $s$–$t$ path $P$ in $H_{\mathrm{light}}$ must traverse each diamond $D_i$ via either all $3 q_i$ arcs of $P_i^T$ or all $3 q_i$ arcs of $P_i^F$. Hence $|J| \ge |P| = \sum_{i=1}^n 3 q_i = 3 Q = B_0$.

On the other hand, every arc $a \in J$ has even integer multiplicity $z_a \ge 2$, contributing $z_a - 1 \ge 1$, while every $a \in A_{\mathrm{light}} \setminus J$ has $z_a - 1 \ge 0$. Combining with Step 2 yields:
$$B_0 \;\le\; |P| \;\le\; |J| \;\le\; \sum_{a \in J} (z_a - 1) \;\le\; \sum_{a \in A_{\mathrm{light}}} (z_a - 1) \;\le\; B_0.$$
Every inequality in this chain is an equality. Therefore $J = P$ consists of **exactly one** path $P_i^* \in \{P_i^T, P_i^F\}$ for each $i \in \{1, \dots, n\}$, with $z_a = 2$ for all $a \in P$ and $z_a = 1$ for all $a \in A_{\mathrm{light}} \setminus P$.

**Step 4 (Clause satisfaction).** Define the truth assignment $\tau : \{1, \dots, n\} \to \{\mathrm{true}, \mathrm{false}\}$ by setting $\tau(i) := \mathrm{true}$ if $P_i^* = P_i^T$ and $\tau(i) := \mathrm{false}$ if $P_i^* = P_i^F$. Consider any clause $C_j = (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$. By Step 1, for each $r \in \{1, 2, 3\}$ we may write the net flows on $\mathrm{DA}(c_j, b_{j,r})$ and $\mathrm{DA}(a_{j,r}, b_{j,r})$ as $2 d_r$ and $2 f_r$ with $d_r, f_r \in \{0, 1\}$.
- At vertex $c_j$, the incoming flow comes solely from the two heavy arcs $(c'_j, c_j)$ (each with $z = 1$, total inflow $2$), and the outgoing net flow goes solely through $\mathrm{DA}(c_j, b_{j,r})$ for $r = 1, 2, 3$ (total net outflow $2(d_1 + d_2 + d_3)$). Flow conservation at $c_j$ gives
  $$2(d_1 + d_2 + d_3) \;=\; 2 \quad \Longrightarrow \quad d_1 + d_2 + d_3 \;=\; 1,$$
  so there exists a unique $r^* \in \{1, 2, 3\}$ with $d_{r^*} = 1$.
- At vertex $b_{j, r^*}$, the incident edges and arcs are:
  - two outgoing light arcs $(b_{j, r^*}, a_{j, r^*})$ and $(b_{j, r^*}, w_s)$, both belonging to the path ($P_i^T$ or $P_i^F$) corresponding to literal $\ell_{j, r^*}$;
  - two incoming heavy arcs $(a_{j, r^*}, b_{j, r^*})$, contributing inflow $2$;
  - $\mathrm{DA}(a_{j, r^*}, b_{j, r^*})$, contributing net inflow $2 f_{r^*} \ge 0$;
  - $\mathrm{DA}(c_j, b_{j, r^*})$, contributing net inflow $2 d_{r^*} = 2$.
  Thus the total heavy net inflow into $b_{j, r^*}$ is $2 + 2 f_{r^*} + 2 \ge 4$. Meanwhile, by Step 3, the two outgoing light arcs at $b_{j, r^*}$ both lie on $P$ (giving light outflow $2 + 2 = 4$) if $\ell_{j, r^*}$ is true under $\tau$, and both lie outside $P$ (giving light outflow $1 + 1 = 2$) if $\ell_{j, r^*}$ is false under $\tau$. Flow conservation at $b_{j, r^*}$ forces light outflow $\ge 4$, so $\ell_{j, r^*}$ must be true under $\tau$.

Hence $\tau$ satisfies every clause $C_j$, so $\varphi$ is satisfiable. $\blacksquare$

---

*Proof of Theorem 1 and Corollary 2.* By Lemma 1(2), unweighted `MCPP` (and weighted `MCPP`) lies in $\mathsf{NP}$. For any fixed even integer $k \ge 2$, Lemmas 3, 4, and 5 give a polynomial-time reduction from `3-SAT` to unweighted `MCPP` on simple, strongly connected mixed graphs of maximum total degree $8$ with exactly $k$ non-even vertices. Since `3-SAT` is $\mathsf{NP}$-complete, Theorem 1 follows. Because unweighted `MCPP` is a special case of weighted `MCPP` ($w \equiv 1$), both problems are $\mathsf{NP}$-hard already at the fixed parameter value $k = 2$, establishing $\mathsf{para\text{-}NP}$-completeness and ruling out both $\mathsf{FPT}$ and $\mathsf{XP}$ algorithms unless $\mathsf{P} = \mathsf{NP}$. $\blacksquare$

---

## 4. Scope and Verification Notes

- **What is proved:** Unconditional $\mathsf{NP}$-completeness of unweighted (and hence weighted) `MCPP` on simple, strongly connected mixed graphs with maximum total degree $8$ and **exactly $k$ non-even vertices**, for every fixed even $k \ge 2$ (completely settling van Bevern et al. 2015 / Gutin–Jones–Wahlström `1410.5191v3` §6 L1043 / *Rolf Fest* July 2026 Open Question 6).
- **What is not claimed:** Our reduction does not preserve planarity and uses vertices of degree $8$ (whereas Papadimitriou 1976 established $\mathsf{NP}$-completeness of arbitrary-$k$ `MCPP` on planar graphs of total degree $3$). Determining the complexity of **planar** `MCPP` (or max-degree-$3$ `MCPP`) parameterized by $k = |S|$ remains open and is outside the scope of the present proof.
- **Computational verification:** `verify.py` (pure Python stdlib, zero floating-point operations) independently constructs both $G_{\varphi, k}$ and the literal subdivided simple unweighted graph $\widetilde{G}_{\varphi, k}$ across adversarial and random `3-SAT` instances (for $k \in \{2, 4, 6\}$), verifies simplicity, strong connectivity, exact $|S(\widetilde{G}_{\varphi, k})| = k$, $\Delta \le 8$, exact closed-form size formulas, constructs explicit **single Eulerian closed walks** on $\widetilde{G}_{\varphi, k}$ of exact length $W_{\varphi, k}$ via Hierholzer's algorithm for every SAT instance, and runs a zero-assumption exact pure-integer soundness check confirming $\Delta_{\min}(G_{\varphi, k}) > B_k$ on every UNSAT instance (and exact correspondence with all SAT assignments).
