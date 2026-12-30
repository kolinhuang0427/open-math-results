# Complete Characterization of Generalized Line Graphs with Competition Number One

## Answer

**Complete exact `IFF` characterization proved** for all finite simple vertex-weighted graphs $(H, f)$ ($f : V(H) \to \mathbb{Z}_{\ge 0}$), both connected and disconnected, resolving the open problem in Section 3 (p. 9) of Boram Park and Yoshio Sano, *"The competition number of a generalized line graph is at most two"*, *DMTCS* Vol. **14:2** (2012), pp. 1–10 (`doi:10.46298/dmtcs.575`, `hal-00990584` v1, VoR PDF `10` pp., `109,251` bytes, SHA-256 `d35608b5aed43aa0e07597aefc41a39da6cffa7f1d81fa42dbb8131b91adbaaa`).

Given a **connected** finite simple graph $H$ with $E(H) \neq \emptyset$ and $(H, f) \neq (K_2, \mathbf{0})$, set
$$S_0 := \{v \in V(H) : f(v) = 0\}, \qquad S_1 := \{v \in V(H) : f(v) = 1\}, \qquad S_{\ge 2} := \{v \in V(H) : f(v) \ge 2\},$$
$$L_0 := \{v \in S_0 : \deg_H(v) = 1\}, \qquad H' := H[S_0 \cup S_1].$$
Then the generalized line graph $G = L(H, f)$ satisfies **$k(G) = 1$ if and only if at least one of the following holds** (otherwise $k(G) = 2$):

- **(C0)** $S_{\ge 2} = \emptyset$, and either $S_1 \neq \emptyset$, or $L_0 \neq \emptyset$, or $H$ contains a triangle $\{u, v, w\}$ with $\deg_H(u) = \deg_H(v) = 2$.
- **(C1)** $H[S_1]$ contains an edge.
- **(C2)** $H$ contains a triangle $\{u, v, w\} \subseteq S_0$ with $\deg_H(u) = \deg_H(v) = 2$.
- **(C3)** Some connected component $C$ of $H' = H[S_0 \cup S_1]$ satisfies $V(C) \cap (S_1 \cup L_0) \neq \emptyset$ and
  $$|E(C)| - |V(C) \setminus (L_0 \cup S_1)| \ge 1.$$

For an **arbitrary** (possibly disconnected) $(H, f)$, decompose $L(H, f) = G_1 \sqcup \dots \sqcup G_t \sqcup I_r$ into non-trivial connected components $G_i$ ($|V(G_i)| \ge 2$, $k(G_i) \in \{1, 2\}$) and $r$ isolated vertices (Corollary 2); then $k(G) = 0$ if $t = 0$, and $k(G) = \max(0, \min_{1 \le i \le t} k(G_i) - r)$ if $t \ge 1$. Moreover, given $(H, f)$ explicitly, $k(L(H, f)) \in \{0, 1, 2\}$ is decidable in deterministic $O(|V(H)| + |E(H)|)$ time (Corollary 3).

---

## Primary Source Statement (Verbatim, Section 3, p. 9)

> *"In this note, we showed that the competition number of a generalized line graph is at most two, which is an extension of a result on the competition number of a line graph. In addition, we tried to characterize generalized line graphs whose competition numbers are one, and then found necessary conditions and sufficient conditions for the competition number of a generalized line graph being one. However, these conditions are not necessary-and-sufficient conditions, so it still remains open to give a complete characterization of generalized line graphs whose competition numbers are one."*

---

## 1. Setup and Statements

All graphs $H$ are finite and simple (no loops or parallel edges), following Park & Sano (2012, p. 2). For a vertex-weighted graph $(H, f)$ with $f : V(H) \to \mathbb{Z}_{\ge 0}$, the generalized line graph $G = L(H, f)$ has vertex set
$$V(G) = E(H) \sqcup \bigsqcup_{v \in V(H) : f(v) > 0} Q_v, \qquad Q_v \cong CP(f(v)),$$
where $Q_v$ has partite pairs $\{x_{v,i}, y_{v,i}\}$ ($1 \le i \le f(v)$), $E(H)$ induces the line graph $L(H)$, each $Q_v$ induces the cocktail party graph $CP(f(v))$ (note $CP(1) = I_2$), and every vertex of $Q_v$ is adjacent to every edge-vertex in $K_H(v) := \{e \in E(H) : v \in e\}$.

Recall the competition graph $C(D)$ of a digraph $D$ has vertex set $V(D)$ and edge $uv$ ($u \neq v$) iff some $x \in V(D)$ has $(u, x), (v, x) \in A(D)$. The competition number $k(G)$ is the least integer $r \ge 0$ such that $G \cup I_r$ is the competition graph of an acyclic digraph. We use three results from Park & Sano (2012):
- **Theorem 1.2 (p. 2):** Every generalized line graph $G$ satisfies $k(G) \le 2$.
- **Lemma 2.2 (p. 3):** If $|V(G)| \ge 2$ and $k \ge k(G)$, then there exists an acyclic digraph $D$ with $C(D) = G \cup I_k$ in which two distinct vertices $v_1, v_2 \in V(G)$ have in-degree $0$ (and the vertices of $I_k$ appear at the end of an acyclic ordering).
- **Proposition 2.3 (p. 5):** For every integer $m \ge 2$, $k(CP(m)) = 2$.
- **Opsut (1982, Theorem 1.1):** For an ordinary line graph $G$, $k(G) \le 2$, and $k(G) = 2$ iff $G$ has no simplicial vertex.

*(Park & Sano's Theorem 2.5 [p. 5] and Theorem 2.10 [pp. 7–8] are **not** used in our proof; in fact, Theorem 2.5 is false as stated for $f \not\equiv \mathbf{0}$ and disconnected $(H, \mathbf{0})$ [Section 7], while Theorem 2.10(i)–(ii) are reproved self-containedly in Section 3 via **(C2)**–**(C3)** and Lemma 1(b).)*

### Theorem 1 (Connected Generalized Line Graphs)
Let $(H, f)$ be a connected finite simple vertex-weighted graph with $E(H) \neq \emptyset$ and $(H, f) \neq (K_2, \mathbf{0})$, and let $G = L(H, f)$ (so $G$ is connected with $|V(G)| \ge 2$ and $k(G) \in \{1, 2\}$). Then $k(G) = 1$ if and only if at least one of **(C0)**, **(C1)**, **(C2)**, or **(C3)** holds. Otherwise $k(G) = 2$.

*(Note: **(C0)** and **(C1)** are each strictly subsumed by **(C2) $\lor$ (C3)**, as shown in Section 3, and are retained in the statement for direct comparison with Opsut's theorem and Park & Sano Theorem 2.10. The only connected $(H, f)$ excluded by Theorem 1 are: $(K_1, 0)$ giving $G = \emptyset$ [$k = 0$]; $(K_1, 1)$ giving $G = I_2$ [$k = 0$]; $(K_2, \mathbf{0})$ giving $G = K_1$ [$k = 0$]; and $(K_1, m)$ for $m \ge 2$ giving $G = CP(m)$ [$k = 2$ by Proposition 2.3]. Note that $H = K_2$ with $f \not\equiv \mathbf{0}$ is covered directly by Theorem 1: $f = (0, 1), (1, 1)$ satisfy (C0) and (C3), while $f = (0, m), (1, m), (m_1, m_2)$ with $m, m_1, m_2 \ge 2$ fail (C0)–(C3) since $H'$ has no edges, giving $k = 2$.)*

### Corollary 2 (Arbitrary, Possibly Disconnected Generalized Line Graphs)
Let $(H, f)$ be any finite simple vertex-weighted graph, with connected components $(H_1, f_1), \dots, (H_p, f_p)$. Each component $(H_a, f_a)$ contributes:
- $\emptyset$ if $H_a = K_1$ and $f_a \equiv 0$;
- $I_2$ ($2$ isolated vertices) if $H_a = K_1$ and $f_a \equiv 1$;
- $I_1$ ($1$ isolated vertex) if $H_a = K_2$ and $f_a \equiv 0$;
- a connected graph $G_i$ with $|V(G_i)| \ge 2$ and $k(G_i) = 2$ if $H_a = K_1$ and $f_a(v) \ge 2$; or
- a connected graph $G_i$ with $|V(G_i)| \ge 2$ and $k(G_i) \in \{1, 2\}$ determined by Theorem 1 if $E(H_a) \neq \emptyset$ and $(H_a, f_a) \neq (K_2, \mathbf{0})$.

Thus $G = L(H, f) = G_1 \sqcup \dots \sqcup G_t \sqcup I_r$ ($t, r \ge 0$, each $k(G_i) \in \{1, 2\}$), and
$$k(G) = \begin{cases} 0 & \text{if } t = 0, \\ \max\!\bigl(0,\; \min_{1 \le i \le t} k(G_i) - r\bigr) & \text{if } t \ge 1. \end{cases}$$
In particular, $k(G) = 1$ iff $t \ge 1$ and either ($r = 0$ and some $G_i$ satisfies (C0)–(C3)) or ($r = 1$ and no $G_i$ satisfies (C0)–(C3)).

### Corollary 3 (Linear-Time Decision Algorithm)
Given $(H, f)$ explicitly, $k(L(H, f)) \in \{0, 1, 2\}$ is decidable in deterministic $O(|V(H)| + |E(H)|)$ time (Section 6).

---

## 2. Key Structural Lemma (Hereditary GLGs and `2-Ready` Closure)

### Lemma 1 (Hereditary GLGs and `2-Ready` Closure)
**(a)** Every induced subgraph of a generalized line graph is a generalized line graph, and hence has competition number at most $2$ by Park & Sano Theorem 1.2.

**(b)** Let $G$ be a graph such that every induced subgraph of $G$ has competition number at most $2$. Suppose there exist an integer $s \ge 0$, distinct vertices $p_1, \dots, p_s \in V(G)$ (set $p_0 := z \notin V(G)$ and $P := \{p_1, \dots, p_s\}$), and cliques $C_0, C_1, \dots, C_s$ of $G$ such that:
1. for each $j \in \{0, \dots, s\}$, $C_j \subseteq V(G) \setminus \{p_1, \dots, p_j\}$;
2. for each $j \in \{1, \dots, s\}$, $p_j$ is incident to no edge in $E(G) \setminus \bigcup_{i=0}^{j-1} \binom{C_i}{2}$; and
3. setting $E_{\mathrm{cov}} := \bigcup_{j=0}^s \binom{C_j}{2}$, there exist at least two distinct vertices $u_1, u_2 \in V(G) \setminus P$ incident to no edge in $E(G) \setminus E_{\mathrm{cov}}$.

Then $k(G) \le 1$.

**Proof.**  
**(a)** It suffices to show that $G - w$ is a generalized line graph for every $w \in V(G)$, where $G = L(H, f)$.
- If $w = e \in E(H)$, then $G - e = L(H - e, f)$: deleting $e$ removes the vertex $e$ and all incidences involving $e$, leaving all other adjacencies in $L(H)$, within every $Q_u$, and between $Q_u$ and $K_{H-e}(u)$ unchanged.
- If $w = x_{u,i} \in Q_u$ (paired with $y_{u,i}$), form $(H^*, f^*)$ by adding a new vertex $u'$ and a single pendant edge $e' = uu'$ to $H$, and setting $f^*(u) := f(u) - 1$, $f^*(u') := 0$, and $f^*(v) := f(v)$ for all $v \in V(H) \setminus \{u\}$. In $L(H^*, f^*)$, the edge-vertex $e'$ has neighborhood $K_H(u) \cup (Q_u \setminus \{x_{u,i}, y_{u,i}\})$, identical to $N_{G - x_{u,i}}(y_{u,i})$, while all other adjacencies agree with $G - \{x_{u,i}, y_{u,i}\}$. Thus $G - x_{u,i} \cong L(H^*, f^*)$. By symmetry, the same holds for $w = y_{u,i}$.

Induction on $|V(G) \setminus S|$ proves every induced subgraph $G[S]$ is a generalized line graph, hence satisfies $k(G[S]) \le 2$ (with $k(\emptyset) = 0 \le 2$). *(For completeness on the edge cases $|E(H)| \le 1$, where Park & Sano Proposition 2.4's $|V(G)| \ge 2$ hypothesis does not directly apply: if $|E(H)| = 0$, $G$ is a disjoint union of $CP(f(v))$ graphs, each with $k \le 2$ by Proposition 2.3 and $k(I_2) = 0$; if $H$ has a single edge $e = uv$ with $m_1 = f(u) \le m_2 = f(v)$ [plus optional isolated vertices], then $(m_1, m_2) \in \{(0, 0), (0, 1), (1, 1)\}$ give $K_1, P_3, K_{1,4}$ with $k \le 1$ [$K_{1,4}$: $N^-(z) = \{e, x_1\}, N^-(x_1) = \{e, y_1\}, N^-(y_1) = \{e, x_2\}, N^-(x_2) = \{e, y_2\}$], while for $m_2 \ge 2$ we start from an acyclic $D'$ for $CP(m_2) \cup I_2$ [if $m_1 = 0$], $CP(m_2) \cup Q_u$ [if $m_1 = 1$, appending $z_1, z_2$ with $N^-(z_1) = \{e, x_1\}, N^-(z_2) = \{e, y_1\}$], or $(CP(m_1) \sqcup CP(m_2)) \cup I_2$ [if $m_1 \ge 2$, chaining via Lemma 2.2] and place $e$ first with arcs $(e, w)$ to every $w \in V(D')$ with $N^-_{D'}(w) \neq \emptyset$, yielding $k \le 2$; chaining any remaining components via Lemma 2.2 preserves $k \le 2$.)*

**(b)** Set $W := V(G) \setminus (P \cup \{u_1, u_2\})$ and $G' := G[W]$. Every edge in $E(G) \setminus E_{\mathrm{cov}}$ has neither endpoint in $P$ (by (2)) nor in $\{u_1, u_2\}$ (by (3)), so $E(G) \setminus E_{\mathrm{cov}} \subseteq E(G')$.
- If $|W| \le 1$, then $E(G') = \emptyset$, so $E(G) = E_{\mathrm{cov}}$. Define $D$ on $V(G) \cup \{z\}$ with arc set $\{(w, p_j) : 0 \le j \le s,\, w \in C_j\}$. Ordering $V(G) \setminus P$ followed by $p_s, p_{s-1}, \dots, p_1, p_0 = z$ is an acyclic ordering by (1), and $E(C(D)) = \bigcup_{j=0}^s \binom{C_j}{2} = E_{\mathrm{cov}} = E(G)$, so $C(D) = G \cup \{z\}$ and $k(G) \le 1$.
- If $|W| \ge 2$, since $k(G') \le 2$, Park & Sano Lemma 2.2 (with $k = 2$) yields an acyclic digraph $D'$ with $V(D') = W \cup \{u_1, u_2\}$, $C(D') = G' \cup \{u_1, u_2\}$, and an acyclic ordering $w_1, \dots, w_{|W|}, u_1, u_2$. Define $D$ on $V(G) \cup \{z\}$ by
  $$A(D) := A(D') \cup \{(w, p_j) : 0 \le j \le s,\; w \in C_j\}.$$
  Then $w_1, \dots, w_{|W|}, u_1, u_2, p_s, p_{s-1}, \dots, p_1, p_0 = z$ is an acyclic ordering by (1). Since $W \cup \{u_1, u_2\}$ and $\{p_0, \dots, p_s\}$ are disjoint, $N^-_D(x) = N^-_{D'}(x)$ for $x \in W \cup \{u_1, u_2\}$ and $N^-_D(p_j) = C_j$ for $0 \le j \le s$. Hence
  $$E(C(D)) = E(C(D')) \cup \bigcup_{j=0}^s \binom{C_j}{2} = E(G') \cup E_{\mathrm{cov}} = E(G),$$
  so $C(D) = G \cup \{z\}$ and $k(G) \le 1$. $\square$

---

## 3. Proof of Sufficiency in Theorem 1

Assume $H$ is connected, simple, $E(H) \neq \emptyset$, and $(H, f) \neq (K_2, \mathbf{0})$. Then $G = L(H, f)$ is connected with $|V(G)| \ge 2$ (as $L(H)$ is connected and nonempty, and every nonempty $Q_v$ joins to the nonempty set $K_H(v)$). A vertex of out-degree $0$ in any acyclic digraph on $V(G)$ is isolated in $C(D)$, so $k(G) \ge 1$. It remains to prove $k(G) \le 1$.

### Case (C2): Triangle $\{u, v, w\} \subseteq S_0$ with $\deg_H(u) = \deg_H(v) = 2$
Apply Lemma 1(b) with $s = 1$, $C_0 := \{uv, vw, wu\}$, $p_1 := uv$, and $C_1 := K_H(w)$. Both are cliques of $G$ and $uv \notin K_H(w)$. Since $u, v \in S_0$ and $\deg_H(u) = \deg_H(v) = 2$, $N_G(uv) = \{uw, vw\} \subseteq C_0$, so $p_1 = uv$ has no uncovered edges after $C_0$. Since $w \in S_0$ as well, $N_G(uw) = \{uv\} \cup (K_H(w) \setminus \{uw\})$ and $N_G(vw) = \{uv\} \cup (K_H(w) \setminus \{vw\})$, so the two distinct vertices $u_1 := uw$ and $u_2 := vw$ in $V(G) \setminus \{p_1\}$ have no uncovered edges outside $\binom{C_0}{2} \cup \binom{C_1}{2}$. By Lemma 1(b), $k(G) \le 1$.

### Case (C3): Component $C$ of $H'$ with $V(C) \cap (S_1 \cup L_0) \neq \emptyset$ and $|E(C)| - |V(C) \setminus (L_0 \cup S_1)| \ge 1$
Set $T := V(C) \setminus L_0$. No vertex $l \in L_0 \cap V(C)$ can have its unique neighbor in $L_0$, for otherwise $\{l, l'\}$ would form a connected component of $H$ with $f(l) = f(l') = 0$, contradicting $(H, f) \neq (K_2, \mathbf{0})$. Hence every $l \in L_0 \cap V(C)$ has its unique neighbor in $T$. Since $C$ is connected and $|E(C)| \ge 1$, $T$ is nonempty and $C[T]$ is connected.

Pick $u_1 \in T$ such that either $u_1 \in S_1$ or $u_1$ has a neighbor in $L_0 \cap V(C)$ (possible since $V(C) \cap (S_1 \cup L_0) \neq \emptyset$). Order $T = \{u_1, u_2, \dots, u_q\}$ (e.g., by BFS from $u_1$ in $C[T]$) so each $u_i$ ($i \ge 2$) has a neighbor in $U_{i-1} := \{u_1, \dots, u_{i-1}\}$. Set $U_i := \{u_1, \dots, u_i\}$ and
$$\widetilde{U_i} := U_i \cup \{l \in L_0 \cap V(C) : N_H(l) \subseteq U_i\}.$$
For $v \in S_0$, put $B(v) := K_H(v)$; for $v \in S_1$ with $Q_v = \{x_v, y_v\}$, put $B_1(v) := K_H(v) \cup \{x_v\}$ and $B_2(v) := K_H(v) \cup \{y_v\}$. Each is a clique of $G$:
- placing $B_1(v)$ covers all edges of $G$ incident to $x_v$ (since $N_G(x_v) = K_H(v) \subseteq B_1(v)$);
- placing both $B_1(v)$ and $B_2(v)$ covers all edges incident to $x_v$, $y_v$, and all edges inside $\binom{K_H(v) \cup Q_v}{2}$;
- once every $v \in U_i$ has had $B(v)$ (if $v \in S_0$) or both $B_1(v), B_2(v)$ (if $v \in S_1$) placed, every edge of $G$ incident to any $e = ab \in E(C[\widetilde{U_i}])$ is covered (since $N_G(e) \subseteq (K_H(a) \cup Q_a) \cup (K_H(b) \cup Q_b)$, and any $l \in L_0$ has $Q_l = \emptyset$ and $K_H(l) = \{e\}$).

We iteratively build $(p_1, \dots, p_s)$ and $(C_0, \dots, C_s)$ for $i = 1, \dots, q$, stopping immediately once at least $2$ distinct vertices of $V(G) \setminus P$ have no uncovered edges (and applying Lemma 1(b)). Maintain an unspent subset $R'_i \subseteq E(C[\widetilde{U_i}]) \cup \bigcup_{v \in U_i \cap S_1} Q_v$ of such ready vertices:

- **Step $i = 1$ ($U_1 = \{u_1\}$):** Let $\ell_1 := |N_C(u_1) \cap L_0|$.
  - If $u_1 \in S_1$: set $C_0 := B_1(u_1)$ (frees $x_{u_1}$), then $p_1 := x_{u_1}$ and $C_1 := B_2(u_1)$ ($x_{u_1} \notin B_2(u_1)$; frees $y_{u_1}$ and all $\ell_1$ edges $\{lu_1 : l \in N_C(u_1) \cap L_0\}$). Set $R'_1 := \{y_{u_1}\} \cup \{lu_1 : l \in N_C(u_1) \cap L_0\}$, so $|R'_1| = 1 + \ell_1 = 1 + |E(C[\widetilde{U_1}])| - |U_1 \setminus S_1| \ge 1$.
  - If $u_1 \in S_0 \setminus L_0$: by choice of $u_1$, $\ell_1 \ge 1$. Set $C_0 := B(u_1)$ and $R'_1 := \{lu_1 : l \in N_C(u_1) \cap L_0\}$, so $|R'_1| = \ell_1 = 1 + |E(C[\widetilde{U_1}])| - |U_1 \setminus S_1| \ge 1$.
  If $|R'_1| \ge 2$, stop and apply Lemma 1(b).

- **Step $i \ge 2$ ($U_i = U_{i-1} \cup \{u_i\}$):** Assume we have not stopped, with current index $j$, placed set $P_j$, and $|R'_{i-1}| = 1 + |E(C[\widetilde{U_{i-1}}])| - |U_{i-1} \setminus S_1| \ge 1$. Let $d_i := |N_C(u_i) \cap U_{i-1}| \ge 1$ and $\ell_i := |N_C(u_i) \cap L_0| \ge 0$. Pick $p_{j+1} \in R'_{i-1}$. Since $P_{j+1} = P_j \cup \{p_{j+1}\} \subseteq E(C[\widetilde{U_{i-1}}]) \cup \bigcup_{v \in U_{i-1} \cap S_1} Q_v$ and $u_i \notin \widetilde{U_{i-1}}$, we have $P_{j+1} \cap (K_H(u_i) \cup Q_{u_i}) = \emptyset$.
  - If $u_i \in S_1$: set $C_{j+1} := B_1(u_i)$, then $p_{j+2} := x_{u_i}$ and $C_{j+2} := B_2(u_i)$ (valid since $P_{j+1} \cap B_1(u_i) = \emptyset$ and $P_{j+2} \cap B_2(u_i) = \emptyset$). The $1 + d_i + \ell_i \ge 2$ vertices in $\{y_{u_i}\} \cup \{u_i w : w \in N_C(u_i) \cap (U_{i-1} \cup L_0)\}$ are pairwise distinct, disjoint from $P_{j+2}$, and incident to no uncovered edges. Stop and apply Lemma 1(b).
  - If $u_i \in S_0 \setminus L_0$: set $C_{j+1} := B(u_i)$ (valid since $P_{j+1} \cap B(u_i) = \emptyset$), freeing all $d_i + \ell_i$ edges $\{u_i w : w \in N_C(u_i) \cap (U_{i-1} \cup L_0)\}$ (all disjoint from $P_{j+1}$ and $R'_{i-1}$). Setting $R'_i := (R'_{i-1} \setminus \{p_{j+1}\}) \cup \{u_i w : w \in N_C(u_i) \cap (U_{i-1} \cup L_0)\}$ gives
    $$|R'_i| = |R'_{i-1}| - 1 + d_i + \ell_i = 1 + |E(C[\widetilde{U_i}])| - |U_i \setminus S_1| \ge d_i + \ell_i \ge 1.$$
    If $|R'_i| \ge 2$, stop and apply Lemma 1(b).

If the loop finishes $i = q$ without stopping, then $U_q = T$, $\widetilde{U_q} = V(C)$, and $U_q \setminus S_1 = V(C) \setminus (L_0 \cup S_1)$, so
$$|R'_q| = 1 + |E(C)| - |V(C) \setminus (L_0 \cup S_1)| \ge 2,$$
and Lemma 1(b) gives $k(G) \le 1$.

### Cases (C1) and (C0) (Direct Reductions to Cases (C2) and (C3))
Both **(C1)** and **(C0)** are strictly subsumed by **(C2) $\lor$ (C3)**, giving completely self-contained proofs without appealing to Park & Sano Theorem 2.5 or Theorem 2.10:

- **Case (C1) ($H[S_1]$ contains an edge $uv$):** Let $C$ be the connected component of $H' = H[S_0 \cup S_1]$ containing $u$ and $v$. Then $\{u, v\} \subseteq V(C) \cap (S_1 \cup L_0)$, so $|V(C) \setminus (L_0 \cup S_1)| \le |V(C)| - 2$. Since $C$ is connected, $|E(C)| \ge |V(C)| - 1$, hence $|E(C)| - |V(C) \setminus (L_0 \cup S_1)| \ge 1$, which is **(C3)**. *(This also provides a self-contained proof of Park & Sano Theorem 2.10(i).)*
- **Case (C0) ($S_{\ge 2} = \emptyset$):** Here $H' = H$ is a single connected component $C = H$.
  - If $S_1 \cup L_0 = \emptyset$, then $V(H) = S_0$, so the triangle clause of **(C0)** is precisely **(C2)** (which also yields $k(G) = 1$ via Opsut 1982, Theorem 1.1).
  - If $|S_1 \cup L_0| \ge 2$, then $|V(H) \setminus (L_0 \cup S_1)| \le |V(H)| - 2$ and $|E(H)| \ge |V(H)| - 1$, so $|E(H)| - |V(H) \setminus (L_0 \cup S_1)| \ge 1$, giving **(C3)**.
  - If $|S_1 \cup L_0| = 1$, then every degree-$1$ vertex of $H$ lies in $L_0 \cup S_1$ (as $S_{\ge 2} = \emptyset$), so $H$ has at most one leaf and therefore cannot be a tree (since $E(H) \neq \emptyset$). Hence $|E(H)| \ge |V(H)|$, so $|E(H)| - |V(H) \setminus (L_0 \cup S_1)| \ge |V(H)| - (|V(H)| - 1) = 1$, giving **(C3)**. *(For $S_1 \neq \emptyset$, this also provides a self-contained proof of Park & Sano Theorem 2.10(ii) without Theorem 2.5.)*

Hence in all cases **(C0)**–**(C3)**, $k(G) = 1$. $\square$

---

## 4. Proof of Necessity in Theorem 1

Assume $H$ is connected, simple, $E(H) \neq \emptyset$, $(H, f) \neq (K_2, \mathbf{0})$, and $k(G) = 1$ ($n := |V(G)| \ge 2$). Suppose for contradiction that **(C0), (C1), (C2), and (C3) all fail**:
- $S_{\ge 2} \neq \emptyset$ (if instead $S_{\ge 2} = \emptyset$, then not (C0) forces $S_1 = L_0 = \emptyset$ and no triangle with two degree-$2$ vertices, so $G = L(H)$ has no simplicial vertex and $k(G) = 2$ immediately by Opsut 1982, Theorem 1.1; Steps N1–N5 also hold verbatim in that case, reaching the contradiction $V(C) \cap (S_1 \cup L_0) \neq \emptyset$ in Step N5);
- no triangle $\{u, v, w\} \subseteq S_0$ has $\deg_H(u) = \deg_H(v) = 2$ (not (C2));
- every connected component $C$ of $H'$ with $V(C) \cap (S_1 \cup L_0) \neq \emptyset$ satisfies $|E(C)| - |V(C) \setminus (L_0 \cup S_1)| \le 0$ (not (C3)).
*(Condition (C1) failing is not even required for the contradiction.)*

### Step N1: Reverse-topological elimination and minimal $r^*$ with $|R_{r^*}| \ge 2$
Choose an acyclic digraph $D$ with $V(D) = V(G) \cup \{z\}$ and $C(D) = G \cup \{z\}$. Deleting any out-arcs of $z$ preserves acyclicity and $C(D)$, giving an acyclic ordering $x_n, x_{n-1}, \dots, x_1, x_0 = z$. For $j \in \{0, \dots, n\}$, define
$$C_j := N^-_D(x_j) \subseteq \{x_{j+1}, \dots, x_n\}, \qquad P_j := \{x_1, \dots, x_j\} \;\;(P_0 := \emptyset),$$
$$E_j := \bigcup_{i=0}^j \binom{C_i}{2}, \qquad R_j := \{w \in V(G) \setminus P_j : w \text{ is incident to no edge in } E(G) \setminus E_j\}.$$
Each $C_j$ is a clique of $G$. For $j \in \{1, \dots, n\}$, every out-neighbor of $x_j$ lies in $\{x_0, \dots, x_{j-1}\}$, so every edge of $G$ incident to $x_j$ lies in $E_{j-1}$; hence $x_j \in R_{j-1}$ and $|R_{j-1}| \ge 1$. Since $C_{n-1} \subseteq \{x_n\}$ and $C_n = \emptyset$, $E_{n-2} = E(G)$ and $R_{n-2} = \{x_{n-1}, x_n\}$, so $|R_{n-2}| = 2$.

Let $r^* \in \{0, \dots, n - 2\}$ be minimal with $|R_{r^*}| \ge 2$. Then:
- for all $0 \le j < r^*$, $|R_j| = 1$, hence $R_j = \{x_{j+1}\}$;
- putting $J := \{0, 1, \dots, r^*\}$ and $W := P_{r^*} \cup R_{r^*} \subseteq V(G)$, we have $|W| - |J| = (r^* + |R_{r^*}|) - (r^* + 1) = |R_{r^*}| - 1 \ge 1$;
- for all $j \in J$, $R_j \subseteq W$, and every $w \in W$ has no incident edge in $E(G) \setminus E_{r^*}$;
- setting $R_{-1} := \emptyset$ and $E_{-1} := \emptyset$, for every $j \in J$ we have $R_j \cap R_{j-1} = \emptyset$ and $|R_j| \ge 1$; since $G$ has no isolated vertices, every $w \in R_j$ is incident to at least one edge in $E_j \setminus E_{j-1} \subseteq \binom{C_j}{2}$, forcing $w \in C_j$ and $|C_j| \ge 2$.

### Step N2: Unique classification of cliques $C_j$ ($j \in J$)
Every clique $K$ of $G$ with $|K| \ge 2$ belongs to **exactly one** of two types:
- **Type $S(v)$** for a unique $v \in V(H)$: $K \subseteq K_H(v) \cup Q_v$ and $K$ is not a triangle of $H$.
- **Type $T(u, v, w)$** for a unique triangle $\{u, v, w\}$ of $H$: $K = \{uv, vw, wu\}$.

Indeed, if $K \cap Q_v \neq \emptyset$, every $q \in K \cap Q_v$ satisfies $N_G(q) \subseteq K_H(v) \cup Q_v$ and avoids $K_H(w) \cup Q_w$ for all $w \neq v$, forcing $K \subseteq K_H(v) \cup Q_v$ with unique $v$. Otherwise $K \subseteq E(H)$ is a clique of $L(H)$ with $|K| \ge 2$; two distinct edges $vu_1, vu_2 \in K$ share a unique vertex $v$ (as $H$ is simple), so either all edges of $K$ contain $v$ (unique Type $S(v)$) or some third edge avoids $v$ and must equal $u_1 u_2$, forcing $K = \{vu_1, vu_2, u_1 u_2\}$ uniquely (no fourth edge meets all three in a simple graph).

### Step N3: Exclusion of $S_{\ge 2}$
**Claim N3.** *For every $j \in J$, $C_j$ is not of Type $S(v)$ for any $v \in S_{\ge 2}$.*

*Proof.* Suppose otherwise, and let $j_1 \in J$ be minimal with $C_{j_1}$ of Type $S(v)$, $v \in S_{\ge 2}$. Any clique covering an edge incident to $Q_v$ must contain a vertex of $Q_v$, hence be of Type $S(v)$; by minimality of $j_1$, no edge incident to $Q_v$ lies in $E_{j_1 - 1}$. Pick $w \in R_{j_1}$; by Step N1, $w \in C_{j_1} \subseteq K_H(v) \cup Q_v$. Since $f(v) \ge 2$, $N_G(w) \cap Q_v$ contains a partite pair $\{x_{v,k}, y_{v,k}\}$ (any $k$ if $w \in K_H(v)$, or any $k \neq i$ if $w \in \{x_{v,i}, y_{v,i}\}$). Because $x_{v,k} y_{v,k} \notin E(G)$, the single clique $C_{j_1}$ cannot contain both, leaving an edge incident to $w$ outside $E_{j_1}$, contradicting $w \in R_{j_1}$. $\square$

Consequently, no edge incident to $\bigcup_{v \in S_{\ge 2}} Q_v$ lies in $E_{r^*}$, so:
1. $W \cap (K_H(v) \cup Q_v) = \emptyset$ for all $v \in S_{\ge 2}$, hence $W \subseteq E(H') \sqcup \bigsqcup_{v \in S_1} Q_v$;
2. every Type $S(v)$ clique in $J$ has $v \in S_0 \cup S_1 = V(H')$;
3. every Type $T(u, v, w)$ clique in $J$ has at most one vertex in $S_{\ge 2}$ (otherwise all three edges lie in $\bigcup_{z \in S_{\ge 2}} K_H(z)$, disjoint from $W$, contradicting $\emptyset \neq R_j \subseteq C_j \cap W$), partitioning triangles in $J$ into **internal** triangles $K_{\mathrm{int}}(C)$ (all three vertices in a component $C$ of $H'$) and **external** triangles $K_{\mathrm{ext}}(C)$ (two adjacent vertices in $C$ and one vertex in $S_{\ge 2}$).

### Step N4: No non-trivial pure-$S_0$ component is active
Say $C_j$ ($j \in J$) **belongs to** a component $C$ of $H'$ if $C_j$ is Type $S(v)$ for some $v \in V(C)$ or $j \in K_{\mathrm{int}}(C) \cup K_{\mathrm{ext}}(C)$. Call $C$ a **bouncing $K_2$-component** if $V(C) = \{u, v\} \subseteq S_0$, $E(C) = \{uv\}$, and there is a single $z \in S_{\ge 2}$ with $N_H(u) = \{v, z\}$ and $N_H(v) = \{u, z\}$.

**Claim N4.** *If a component $C$ of $H'$ satisfies $V(C) \cap (S_1 \cup L_0) = \emptyset$ and is not a bouncing $K_2$-component, then no $C_j$ ($j \in J$) belongs to $C$.*

*Proof.* Otherwise let $j_0 \in J$ be minimal such that $C_{j_0}$ belongs to $C$. Since $V(C) \subseteq S_0 \setminus L_0$, every vertex of $C$ has $f = 0$ and $\deg_H \ge 2$, and every vertex of $C_{j_0}$ lies in $E(C) \cup E(V(C), S_{\ge 2})$. Pick $w \in R_{j_0} \subseteq C_{j_0} \cap W$; since $W$ avoids $E(V(C), S_{\ge 2})$ (Step N3), $w = uv \in E(C)$. Every neighbor of $uv$ in $G$ lies in $(K_H(u) \setminus \{uv\}) \cup (K_H(v) \setminus \{uv\})$. Any clique $C_i$ ($i \in J$) covering an edge $\{uv, ux\}$ (resp. $\{uv, vx\}$) is Type $S(u)$ (resp. Type $S(v)$) or Type $T(u, v, x)$ — all belonging to $C$. By minimality of $j_0$, no $i < j_0$ belongs to $C$, forcing $N_G(uv) \subseteq C_{j_0}$:
1. Type $S(u)$ ($C_{j_0} \subseteq K_H(u)$): since $\deg_H(v) \ge 2$, some $vx \in E(H)$ ($x \neq u$) lies in $N_G(uv) \setminus K_H(u)$, contradiction (symmetrically for Type $S(v)$).
2. Type $T(u, v, y)$ with $y \in V(C)$: $N_G(uv) \subseteq \{uv, uy, vy\}$ forces $\deg_H(u) = \deg_H(v) = 2$ with $\{u, v, y\} \subseteq S_0$, contradicting failure of (C2).
3. Type $T(u, v, z)$ with $z \in S_{\ge 2}$: $N_G(uv) \subseteq \{uv, uz, vz\}$ forces $N_H(u) = \{v, z\}$ and $N_H(v) = \{u, z\}$, so $C$ is a bouncing $K_2$-component, contradiction. $\square$

### Step N5: Pigeonhole over components of $H'$
For each component $C$ of $H'$, let $W_E(C) := W \cap E(C)$, $W_Q(v) := W \cap Q_v$, $s_v := |\{j \in J : C_j \text{ has Type } S(v)\}|$, and
$$\phi(C) := |W_E(C)| + \sum_{v \in V(C) \cap S_1} \bigl(|W_Q(v)| - s_v\bigr) - \sum_{v \in V(C) \cap S_0} s_v - |K_{\mathrm{int}}(C)| - |K_{\mathrm{ext}}(C)|.$$
By Steps N2 and N3, $\sum_C \phi(C) = |W| - |J| \ge 1$, so some component $C$ has $\phi(C) \ge 1$.

For every $v \in V(C) \cap S_1$, pick $e \in K_H(v)$ (nonempty since $H$ is connected and $E(H) \neq \emptyset$). Each $q \in W_Q(v)$ is adjacent to $e$, so $\{q, e\}$ is covered by a Type $S(v)$ clique in $J$. Since $Q_v = \{x_v, y_v\}$ is a non-edge, no Type $S(v)$ clique contains both $x_v$ and $y_v$, so $s_v \ge |W_Q(v)|$. Thus
$$\psi(C) := |W_E(C)| - \sum_{v \in V(C) \cap S_0} s_v - |K_{\mathrm{int}}(C)| - |K_{\mathrm{ext}}(C)| \ge \phi(C) \ge 1.$$
Hence $W_E(C) \neq \emptyset$, so $C$ has at least one active clique in $J$. Moreover, $C$ cannot be a bouncing $K_2$-component $\{u, v\} \subseteq S_0$ ($N_H(u) = \{v, z\}, N_H(v) = \{u, z\}, z \in S_{\ge 2}$): otherwise $W_E(C) = \{uv\}$, and $\{uv, uz\} \in E(G)$ must be covered by a clique of Type $S(u)$ or Type $T(u, v, z) \in K_{\mathrm{ext}}(C)$ (Type $S(z)$ is barred by Claim N3), giving $s_u + |K_{\mathrm{ext}}(C)| \ge 1$ and $\psi(C) \le 1 - 1 = 0$, contradiction. By Claim N4, **$V(C) \cap (S_1 \cup L_0) \neq \emptyset$**.

- **Case $K_{\mathrm{int}}(C) \neq \emptyset$:** Then $C$ is connected and contains a triangle, so $|E(C)| \ge |V(C)|$, while $|V(C) \setminus (L_0 \cup S_1)| \le |V(C)| - 1$; hence $|E(C)| - |V(C) \setminus (L_0 \cup S_1)| \ge 1$.
- **Case $K_{\mathrm{int}}(C) = \emptyset$:** For each $j \in K_{\mathrm{ext}}(C)$ with $C_j = \{uv, uz, vz\}$ ($u, v \in V(C), z \in S_{\ge 2}$), write $e_j := uv \in E(C)$, and set $E' := W_E(C) \setminus \{e_j : j \in K_{\mathrm{ext}}(C)\}$. Then
  $$|E'| - \sum_{v \in V(C) \cap S_0} s_v \ge |W_E(C)| - |K_{\mathrm{ext}}(C)| - \sum_{v \in V(C) \cap S_0} s_v = \psi(C) \ge 1.$$
  Let $V(E')$ be the endpoints of $E'$. For any $v \in V(E') \cap (S_0 \setminus L_0)$, pick $e = vu \in E'$; since $\deg_H(v) \ge 2$, pick another edge $e'' = vw \in E(H)$ ($w \neq u$). Since $e \in W$, $\{e, e''\} \in E(G)$ is covered by some $C_j$ ($j \in J$), which cannot be Type $T(u, v, w)$ with $w \in V(H')$ (as $K_{\mathrm{int}}(C) = \emptyset$) nor with $w \in S_{\ge 2}$ (as then $j \in K_{\mathrm{ext}}(C)$ and $e = e_j \notin E'$), forcing Type $S(v)$ and hence $s_v \ge 1$. Thus the subgraph $D' := (V(E'), E')$ of $C$ satisfies
  $$|E(D')| - |V(D') \setminus (L_0 \cup S_1)| \ge |E'| - \sum_{v \in V(C) \cap S_0} s_v \ge 1.$$
  Some connected component $D'_0$ of $D'$ satisfies $|E(D'_0)| - |V(D'_0) \setminus (L_0 \cup S_1)| \ge 1$. Growing $D'_0$ to $V(C)$ inside the connected graph $C$ one vertex at a time adds at least $1$ edge and at most $1$ vertex to $V \setminus (L_0 \cup S_1)$ per step (and any leftover edges only increase the difference), yielding $|E(C)| - |V(C) \setminus (L_0 \cup S_1)| \ge 1$.

Both cases contradict the failure of (C3), completing the proof of Theorem 1. $\square$

---

## 5. Proof of Corollary 2 (Disconnected Generalized Line Graphs)

Write $G = G_1 \sqcup \dots \sqcup G_t \sqcup I_r$ where each $G_i$ is connected with $|V(G_i)| \ge 2$ and $k(G_i) \in \{1, 2\}$ (by definition of $L(H, f)$, Proposition 2.3, and Theorem 1). If $t = 0$, $G = I_r$ and $k(G) = 0$. Assume $t \ge 1$ and put $m := \min_{1 \le i \le t} k(G_i) \in \{1, 2\}$.

- **Upper bound $k(G) \le s := \max(0, m - r)$:** Relabel so $k(G_1) = m$; then $r + s \ge k(G_1)$. Write $I_{r+s} = I_r \sqcup I_s$. By Lemma 2.2 on $G_1$ (with $k = r + s$), there is an acyclic digraph $D_1$ with $C(D_1) = G_1 \cup I_r \cup I_s$ and two distinct vertices $a_1, b_1 \in V(G_1)$ of in-degree $0$. For $i = 2, \dots, t$, since $k(G_i) \le 2$, apply Lemma 2.2 to obtain an acyclic digraph $D_i$ with $C(D_i) = G_i \cup \{a_{i-1}, b_{i-1}\}$ (deleting any out-arcs of $a_{i-1}, b_{i-1}$ preserves $C(D_i)$ and acyclicity) and two distinct vertices $a_i, b_i \in V(G_i)$ of in-degree $0$. Taking $D := \bigcup_{i=1}^t D_i$ on $V(G) \cup I_s$, concatenating the acyclic orderings of $V(G_t), \dots, V(G_1), I_r \cup I_s$ shows $D$ is acyclic, and every vertex's in-neighborhood comes from a single $D_i$; thus $C(D) = G \cup I_s$ and $k(G) \le s$.

- **Lower bound $k(G) \ge \max(0, m - r)$:** If $r = 0$, the last vertex of any acyclic digraph on $V(G)$ is isolated in $C(D)$, so $k(G) \ge 1$. The only remaining case is $m = 2$ (all $k(G_i) = 2$) and $r + s = 1$, where we must show no acyclic digraph $D$ satisfies $C(D) = G_1 \sqcup \dots \sqcup G_t \cup \{z\}$. Suppose such $D$ exists; delete any out-arcs of $z$, take an acyclic ordering $x_n, \dots, x_1, x_0 = z$ ($n = \sum_i |V(G_i)| \ge 2$), define $C_j, P_j, E_j, R_j$ as in Step N1, and let $j^* \in \{0, \dots, n - 2\}$ be minimal with $|R_{j^*}| \ge 2$. For each $0 \le j \le j^*$, $R_j \cap R_{j-1} = \emptyset$ ($R_{-1} := \emptyset$), so every $w \in R_j$ lies in $C_j$ and $|C_j| \ge 2$; since $C_j$ is a clique of $\bigsqcup_i G_i$, it lies in a unique component $G_{i(j)}$, so $R_j \subseteq V(G_{i(j)})$. Let $i^* := i(j^*)$ and let $j_0 < j_1 < \dots < j_q = j^*$ be all indices in $\{0, \dots, j^*\}$ with $i(j) = i^*$. Write $R_{j_a} = \{y_a\}$ ($0 \le a < q$), set $p_a := y_{a-1}$ ($1 \le a \le q$), $p_0 := z$, and $C'_a := C_{j_a} \setminus \{y_0, \dots, y_{a-1}\} \subseteq V(G_{i^*}) \setminus \{p_1, \dots, p_a\}$. By induction on $a$, $\bigcup_{b=0}^{a-1} \binom{C'_b}{2} = \bigcup_{b=0}^{a-1} \binom{C_{j_b}}{2}$: any edge in $\binom{C_{j_b}}{2} \setminus \binom{C'_b}{2}$ hits some $y_c$ ($c < b$), which already has no uncovered edges in $G_{i^*}$ outside $\bigcup_{d=0}^c \binom{C_{j_d}}{2} \subseteq \bigcup_{d=0}^{b-1} \binom{C_{j_d}}{2}$. Thus $(p_1, \dots, p_q)$, $(C'_0, \dots, C'_q)$, and the $\ge 2$ vertices of $R_{j^*}$ satisfy Lemma 1(b) on $G_{i^*}$ (using Lemma 1(a)), giving $k(G_{i^*}) \le 1$, contradicting $k(G_{i^*}) = 2$. $\square$

---

## 6. Deterministic $O(|V(H)| + |E(H)|)$ Decision Algorithm

Given $(H, f)$ explicitly as vertex set $V(H) = \{0, \dots, N-1\}$, weights $f(v)$, and edge list $E(H)$:
1. Compute $\deg_H(v)$, partition $V(H)$ into $S_0, S_1, S_{\ge 2}$, and mark $L_0 = \{v \in S_0 : \deg_H(v) = 1\}$: $O(|V(H)| + |E(H)|)$.
2. Find all connected components $(H_a, f_a)$ of $H$ via BFS/DFS and record $|V(H_a)| = 1$ and $(K_2, \mathbf{0})$ contributions into `comp_ks` and `iso_r`: $O(|V(H)| + |E(H)|)$.
3. For each component $H_a$ with $E(H_a) \neq \emptyset$ and $(H_a, f_a) \neq (K_2, \mathbf{0})$:
   - **(C2) (and the triangle clause of (C0)):** For each $u \in S_0 \cap V(H_a)$ with $\deg_H(u) = 2$ and neighbors $x < y$, if $x, y \in S_0$ and $\min(\deg_H(x), \deg_H(y)) = 2$, emit a query triple $(x, y, 1)$. For each edge $ab \in E(H_a)$ with $a < b$, emit an edge triple $(a, b, 0)$. Three counting-sort passes (running either one global radix sort over $\{0, \dots, N-1\} \times \{0, \dots, N-1\} \times \{0, 1\}$ across all components, or relabeling each component's vertices to $\{0, \dots, |V(H_a)|-1\}$ during BFS before sorting per component) and one linear scan detect whether any $(x, y, 1)$ matches a preceding $(x, y, 0)$ (tracking `last_edge` for duplicate queries): deterministic $O(|V(H)| + |E(H)|)$ total time.
   - **(C0):** Test $S_{\ge 2} \cap V(H_a) = \emptyset$ and ($S_1 \neq \emptyset$ or $L_0 \neq \emptyset$ or (C2)): $O(|V(H_a)|)$.
   - **(C1):** Scan $E(H_a)$ for an edge with both endpoints in $S_1$: $O(|E(H_a)|)$.
   - **(C3):** Run BFS/DFS on $H_a[S_0 \cup S_1]$; for each component $C$, compute $|E(C)|$ (half the sum of in-$H'$ degrees in $C$), $|V(C) \setminus (L_0 \cup S_1)|$, and whether $V(C) \cap (S_1 \cup L_0) \neq \emptyset$: $O(|V(H_a)| + |E(H_a)|)$.
4. Output $0$ if `comp_ks` is empty, else $\max(0, \min(\text{comp\_ks}) - \text{iso\_r})$.

Total deterministic time: $O(|V(H)| + |E(H)|)$. *(Input is $(H, f)$ explicitly; linear-time root-graph recovery from $G = L(H, f)$ alone is not claimed here.)*

---

## 7. Relation to Park & Sano (2012) and VoR Notes

- **Theorem 2.7 (necessary conditions, pp. 6–7):** Strictly weaker than (C1)–(C3) (e.g., $K_3$ with a pendant leaf and $f = 2$ on the leaf vs. on a degree-$2$ vertex; $P_4$ with $f = (0, 0, 2, 1)$ satisfies Theorem 2.7 yet has $k = 2$).
- **Theorem 2.10 (sufficient conditions, pp. 7–8):** Part (i) is (C1); part (ii) is the $S_1 \neq \emptyset$ subcase of (C0). Conditions (C2) and (C3) capture all remaining $k = 1$ generalized line graphs.
- **Four VoR observations verified against the official PDF (`10` pp.):**
  1. **Example 2.9 (p. 7):** Fig. 3 caption and drawing have $P_4$ with $f = (0, 0, 2, 1)$ (genuinely $k = 2$, matching the pendant-deletion proof on p. 7 and failing (C0)–(C3)), whereas the body text swaps $f(v_3)$ and $f(v_4)$ to $f = (0, 0, 1, 2)$ (which satisfies (C3) and genuinely has $k = 1$).
  2. **Theorem 2.10(ii) proof (p. 8):** leaves $N^-_{D_0}(q_{2t})$ implicit ($K_H(v)$ for any neighbor $v$ of $u_1$ works) and prints the acyclic ordering as $v_1, \dots, v_n, q_{2t}, q_{2t-1}, q_2, q_1, z$ (omitting the intermediate ellipsis $q_{2t-2}, \dots, q_3$); Section 3 above gives a self-contained proof of (C0) without Theorem 2.5.
  3. **Example 2.12 / Fig. 4 (p. 9):** the printed arc list $A(D)$ swaps vertex labels $v_1 v_2$ and $v_1 v_4$ relative to Fig. 4; under (C3), $K_{1,3}$ with $f = (0, 0, 0, 2)$ has $C = K_{1,2}$ with $V(C) \cap L_0 = \{v_2, v_3\}$ and $|E(C)| - |V(C) \setminus L_0| = 2 - 1 = 1$, giving $k = 1$ directly from $C_0 = K_H(v_1)$.
  4. **Theorem 2.5 (pp. 5–6) is false as stated (for $f \not\equiv \mathbf{0}$ and for disconnected $(H, \mathbf{0})$):** Theorem 2.5 asserts that for every vertex-weighted graph $(H, f)$ and edge $e = uv \in E(H)$, there exists an acyclic digraph $D$ with $C(D) = L(H, f) \cup \{z_1, z_2\}$, $N^-_D(z_1) = K_H(u)$, and $N^-_D(z_2) = K_H(v)$. On p. 6, when attaching $Q_{v_1}$ via Proposition 2.4, the original isolated vertices $z_1, z_2$ are absorbed into $Q_{v_1}$ rather than remaining the two isolated vertices of $I_2$; and on p. 5 for $f \equiv \mathbf{0}$, deleting a bridge $e$ disconnects $H - e$. Two explicit counterexamples (also exhaustively verified in `verify.py`) are:
     - *Connected, $f \not\equiv \mathbf{0}$:* $H = P_3$ ($v_0 v_1, v_1 v_2$), $f = (0, 0, 2)$, $e = v_0 v_1$ — literally the $f_0$ passed to Theorem 2.5 in Park & Sano's p. 8 proof of Theorem 2.10(i) on $(P_3, (1, 1, 2))$. Deleting out-arcs of $z_1, z_2$ and setting $S := \{v_1 v_2\} \cup Q_{v_2}$ ($G_0[S] \cong K_1 \vee CP(2)$), the last vertex $w \in S$ in any acyclic ordering has out-neighbors only in $\{v_0 v_1, z_1, z_2\}$; since $N^-_D(z_1) = \{v_0 v_1\}$ and $N^-_D(z_2) = \{v_0 v_1, v_1 v_2\}$ cover no edge of $G_0[S]$, all neighbors of $w$ in $G_0[S]$ must lie in $N^-_D(v_0 v_1)$, forcing $w$ to be simplicial in $K_1 \vee CP(2)$, impossible.
     - *Disconnected, $f \equiv \mathbf{0}$:* $H = K_2 \sqcup C_4$, $f \equiv \mathbf{0}$, $e \in E(K_2)$. Deleting out-arcs of $z_1, z_2$ leaves $N^-_D(z_1) = N^-_D(z_2) = \{e\}$, so only the single vertex $e$ outside $V(C_4)$ can cover edges of $C_4$, contradicting $k(C_4) = 2$.
     Our Section 3 removes all reliance on Theorem 2.5 by proving **(C0)** and **(C1)** directly from **(C2)**–**(C3)** and Lemma 1(b), repairing Theorem 2.10(i) and (ii) completely.

---

## 8. Independent Finite Exact Verification

Command: `.venv/bin/python -B -W error -u verify.py` (exit `0`, strict pure-integer AST whitelist, zero floats/divisions/mods/powers/shifts/bitwise ops, zero augmented assignments):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=6710
CLEAN_PARK12_GLG_COMP1_OK conn_checked=191 k0=3 k1=118 k2=70 k2_simp=51 extra=17 wits=3 disc=9 ex29_typo=verified thm25_cex=2
ALL_CHECKS_PASSED
```

*(AST disclosure: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1` [solely line 14 inside `ast_self_audit`]. Lines matching `float`/`complex`/`open`: L6 docstring `"floats"` (and substring `"pow"` in `"powers"`), L14 `open(path, "r", encoding="utf-8")`, L22/L40/L47/L48/L476 `open_calls`, L31 `(float, complex)` in `isinstance`, L39 string `"open"`, L683 string `" open_calls="`. Checks all `191` connected $(H, f)$ with $|V(G)| \le 10$ across `K1, K2, P3, K3, P4, K13, C4, paw, diam` and $f \in \{0, 1, 2\}^{V(H)}$ against an independent exact reverse-topological solver [`k0=3, k1=118, k2=70`, incl. `51` $k=2$ graphs with simplicial vertices], the Example 2.9 VoR typo, `17` boundary cases, `3` explicit acyclic DAG witnesses for $n > 10$ [`K14_00022`, `K15_000222`, `K3_112`], `9` disconnected GLGs, and `2` exhaustive Park & Sano Theorem 2.5 counterexample checks.)*

---

## Scope and Non-Claims

- Settles the exact `IFF` characterization of generalized line graphs $L(H, f)$ with competition number $k(G) = 1$ (Section 3, p. 9 of Park & Sano 2012), for all finite simple graphs $H$ and $f : V(H) \to \mathbb{Z}_{\ge 0}$, both connected and disconnected, and gives a deterministic $O(|V(H)| + |E(H)|)$ decision algorithm taking $(H, f)$ as input.
- Does **not** claim extensions beyond generalized line graphs (e.g., general quasi-line, claw-free, or $K_4$-free graphs), multigraphs/loops, $m$-step competition numbers, or linear-time root-graph recovery from $G$ alone.
- **Not externally peer reviewed and not formalized in Lean 4.**
