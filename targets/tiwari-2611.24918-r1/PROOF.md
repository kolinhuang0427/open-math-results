# $\mathsf{NP}$-Hardness and Structural Boundaries of One-Dimensional Geometric Infinite Energy

**Resolves the one-dimensional ($\mathbb{R}^1$) geometric open problem of Utkarsh Tiwari, Utkarsh Thanvi, Armaan Sethi, Aalok Thakkar, and Neeldhara Misra**, *"Hardness of 'Infinite Energy' Puzzles"* (`arXiv:2611.24918v2` [`cs.CC`, SOFSEM 2027], Abstract L88–90, Section 1 Table 1 L236 & L260–261, and Section 6 Definition 19 L728–738 & Theorem 24 `thm:fixeddim` L789–793).

*(Compiled numbering note: `arXiv:2611.24918v2` uses `\documentclass[runningheads,envcountsame]{llncs}`, so all theorem-like environments share one continuous counter across the paper; below we cite both the compiled number and the exact LaTeX label / `main.tex` line.)*

---

## Summary of Results and Honest Scope

In `arXiv:2611.24918v2`, colorless **Infinite Energy** is played on an instance $\mathcal{I} = (P, S, B, M)$ where $P$ is a finite set of sockets partitioned into nonempty boards $B$, $S$ is a finite set of power sources ($P \cap S = \emptyset$), and $M \in \{0,1\}^{(P \cup S)\times(P \cup S)}$ is a symmetric zero-diagonal connectability matrix with $M[s, s'] = 0$ for $s, s' \in S$ (`Definition 1`, `def:instance`, L267–283). In the geometric variant (`Definition 19`, L728–738), $M$ is **$k$-realizable** if there exist $\varphi : P \cup S \to \mathbb{R}^k$ and $d > 0$ such that for all distinct $u, v \in P \cup S$,
$$
M[u, v] = 1 \;\iff\; \|\varphi(u) - \varphi(v)\|_2 \le d.
$$
For $k = 1$, $1$-realizable connectability matrices are precisely adjacency matrices of **unit interval graphs** (equivalently proper interval graphs). While `arXiv:2611.24918v2` proved $\mathsf{NP}$-hardness for every fixed $k \ge 2$ (`Theorem 24`, `thm:fixeddim`, L789–793, via co-located $2$-socket node boards on grid graphs), the one-dimensional case $k = 1$ was left open (Abstract L88–90, Table 1 L236, §1 L260–261).

We completely settle the one-dimensional geometric case and map its exact tractability and certificate boundaries:

1. **Theorem 1 (Unconditional $\mathsf{NP}$-Hardness of $\mathbb{R}^1$ Geometric Infinite Energy — Explicit Distinct Integer Coordinates):** Colorless Geometric Infinite Energy in $\mathbb{R}^1$ is unconditionally **$\mathsf{NP}$-hard** via a deterministic polynomial-time reduction from `3-SAT`. For every $n$-variable, $m$-clause `3-SAT` formula $\Phi$ ($n, m \ge 1$), the reduction outputs explicit strictly distinct integer coordinates $\varphi : P \cup S \hookrightarrow \mathbb{Z}$ inside $[-20,\, 30(n+3m)-9]$ with uniform wire threshold $d = 2$ (equivalently half-integers in $\frac{1}{2}\mathbb{Z} \subset \mathbb{Q}$ with $d = 1$), $|S| = 1$, $|P| = 22n + 48m + 3$, $|B| = 11n + 24m + 1$ (zero slack: $|P| - 1 = 2|B|$), maximum degree $4$, bandwidth $2$, and maximum connected component size $22$ in $M$, using a single size-$4$ anchor board $b^*$, a single size-$1$ sink board, and all remaining boards of size $2$. Hence **both** the promise-matrix variant (`Corollary 21` / `Theorem 24` analogue) and the explicit polynomial-bit rational-coordinate variant (`Remark 31`, L1320–1329) in $\mathbb{R}^1$ are unconditionally $\mathsf{NP}$-hard. Moreover, every YES instance admits an explicit **monotone** (zero-battery, recharge-free) winning play of length $|B| + 2 = 11n + 24m + 3$ moves, placing the $\mathbb{R}^1$ row of Table 1 on exact parity with $\mathbb{R}^k$ for all $k \ge 2$ ($\mathsf{NP}$-hard, in $\mathsf{PSPACE}$, and $\mathsf{NP}$-complete modulo `Conjecture 29`, `conj:rf`, L1047–1050).
2. **Theorem 2 (Sharp Geometric & Combinatorial Boundaries in $\mathbb{R}^1$ — Two Exact Polynomial-Time Subclasses):** To explain *why* both `arXiv:2611.24918v2`'s $\mathbb{R}^2$ co-located grid reduction and simpler $1$-dimensional connectability classes fail to yield hardness:
   - **(2a) Exact 1D Co-Located Size-$2$ Node-Board Analogue of `Theorem 24` $\in \mathsf{P}$ ($O(n \log n)$ time):** When $n$ size-$2$ node boards $b_v = \{x_v - \varepsilon, x_v + \varepsilon\}$ are co-located in $\mathbb{R}^1$ (inducing a unit interval graph $G$ on node boards) with an anchor board $b^* = \{p^*_1, p^*_2, p^*_3\}$ whose unique loop is $\{p^*_1, p^*_2\}$ and whose exit socket $p^*_3$ connects to source $s$ and a subset $R \subseteq V$ of node boards, we prove a self-contained necessary and sufficient $2$-jump characterization of anchored Hamiltonian paths in connected unit interval graphs (Lemma 4.1), yielding an $O(n \log n)$-time decision algorithm ($O(n)$ once sorted). Thus non-co-located boards are strictly necessary for $\mathbb{R}^1$ hardness with size-$2$ node boards.
   - **(2b) Disjoint-Clique Connectability + Size-$\le 2$ Non-Anchor Boards $\in \mathsf{P}$ ($O(|P|)$ time):** When $M[P \setminus \{p^*_1, p^*_2, p^*_3\}] = \bigsqcup_j K_{C_j}$ is a disjoint union of cliques and all non-$b^*$ boards have size $\le 2$, winnability reduces to an exact Eulerian-trail condition in the cluster multigraph $H$ and is decidable in linear time $O(|P|)$. Together with Dvořák's (2004) polynomial-time algorithm for $4$-regular $C_4$-transition Eulerian tours ($P_4^2$ clusters), this explains why larger band-$2$ unit interval clusters ($P_{16}^2$ and $P_{22}^2$) are the natural minimal hardness engines in $\mathbb{R}^1$.
3. **Proposition 3 (Temporary Batteries Are Already Unavoidable in $\mathbb{R}^1$):** Although the $7$-socket battery instance of `Proposition 26` (`prop:battery`, L964–1000) is not $1$-realizable (its connectability graph contains induced claws $K_{1,3}$ and an induced $C_6$), we construct an explicit $7$-socket, $1$-source $\mathbb{R}^1$ instance at distinct integers $\{0, 1, 2, 10, 11, 12, 20, 21\}$ with $d = 1$ ($M = P_3 \sqcup P_3 \sqcup K_2$, maximum degree $2$, bandwidth $1$) that is winnable in $9$ moves yet admits **no monotone winning play**.
4. **Honest Scope:** By Proposition 3, the temporary-battery obstacle to unconditional $\mathsf{NP}$-membership already occurs in $\mathbb{R}^1$; thus full $\mathsf{NP}$-completeness of general $\mathbb{R}^1$ Geometric Infinite Energy (with arbitrary board sizes and arbitrary unit interval graphs) remains conditional on `Conjecture 29` (`conj:rf`) just as for all $k \ge 2$ (`Theorem 24` and Table 1). Likewise, the complexity of the *co-located* $\mathbb{R}^1$ variant with arbitrary mixed board sizes $|b_v| \in \{1, 2, 3, \dots\}$ (governed by bounded-degree spanning trees on unit interval graphs) remains open.

---

## 1. Formal Model & Zero-Slack Path Characterization (Lemma 1.1)

We use the exact formalization of `arXiv:2611.24918v2` (`Definitions 1–6`, L267–418, and Appendix A, L894–963). Given an instance $\mathcal{I} = (P, S, B, M)$, a **configuration** $E \subseteq (P \cup S) \times (P \cup S)$ is a set of directed wires $(u, v)$ with $M[u,v] = 1$, $v \notin S$, and $\deg^+_E(w) + \deg^-_E(w) \le 1$ for every $w \in P \cup S$. Letting $E_B := \{(p, q), (q, p) : p \neq q,\, b(p) = b(q)\}$ denote the implicit intra-board edges and $G'(E) := (P \cup S, E \cup E_B)$ the completion graph, a **play** is a finite sequence of legal single-wire connect/disconnect moves generating configurations $E_0 = \emptyset, E_1, \dots, E_T$. Energization evolves by the exact recurrence of Appendix A (`main.tex` L909–916):
- $\mathrm{en}_0 := S$;
- for $t \ge 1$, $\mathrm{sus}_t$ is the set of sockets lying on some directed cycle of $G'(E_t)$ that contains at least one plug wire (a wire in $E_t \cap (P \times P)$) and all of whose vertices lie in $\mathrm{en}_{t-1}$;
- $\mathrm{en}_t$ is the set of vertices reachable from $S \cup \mathrm{sus}_t$ in $G'(E_t)$.

The play **wins at $T$** if $E_T$ contains no source wire (no wire with tail in $S$) and every board $b \in B$ intersects $\mathrm{en}_T$; it is **monotone** if $\mathrm{sus}_0 \subseteq \mathrm{sus}_1 \subseteq \dots \subseteq \mathrm{sus}_T$ (`main.tex` L961–962). We recall two exact necessary conditions from `arXiv:2611.24918v2`:
- **`Lemma 8` (`lem:three`, L507, L1121–1132):** Every charged loop in a play must meet at least one board of size $\ge 3$.
- **`Lemma 9` (`lem:count`, L517, L1134–1148):** In any winning final configuration $E_T$, contracting each board to a node yields a directed multigraph $\hat{G}(E_T)$ with $|E_T|$ edges in which every board has in-degree at least $1$, forcing $|B| \le |E_T| \le |P|/2$.

Note that `Definition 19` (`main.tex` L728–738) imposes proximity constraints strictly on the connectability matrix $M$ over $P \cup S$, with no requirement that sockets of the same board be spatially close (indeed, `Theorem 24` itself places $p^*_3 = (0,1)$ and $p^*_1 = (-2,1), p^*_2 = (-2,2)$ on the same anchor board $b^*$ at Euclidean distance $2 > d = 1.05$, `main.tex` L1242–1250).

### Lemma 1.1 (Zero-Slack Anchored Path Equivalence for Size-$\le 2$ Non-Anchor Boards)
Let $\mathcal{I} = (P, \{s\}, B, M)$ be an instance with a single source $s$ satisfying:
1. $B$ consists of one size-$4$ anchor board $b^* = \{p^*_1, p^*_2, p^*_3, x_0\}$, one size-$1$ sink board $b_{\mathrm{sink}} = \{y_0\}$, and $q := |B| - 2 \ge 0$ size-$2$ boards forming a perfect matching $B_2$ of $P_{\mathrm{core}} \setminus \{x_0, y_0\}$, where $P_{\mathrm{core}} := P \setminus \{p^*_1, p^*_2, p^*_3\}$ (note $|P_{\mathrm{core}}| = 2q + 2$ and $|P| - 1 = 2|B|$).
2. In $M$: $N_M(s) = \{p^*_3\}$, $N_M(p^*_3) = \{s\}$, $N_M(p^*_1) = \{p^*_2\}$, and $N_M(p^*_2) = \{p^*_1\}$ (so $p^*_1, p^*_2, p^*_3$ have no edges to $P_{\mathrm{core}}$).

Then the following three statements are equivalent:
- **(i)** $\mathcal{I}$ is winnable;
- **(ii)** $\mathcal{I}$ is monotone-winnable in $|B| + 2$ moves (hence recharge-free with zero batteries);
- **(iii)** the induced graph $M[P_{\mathrm{core}}]$ contains a **perfect matching** $W_0$ such that the undirected multigraph $(P_{\mathrm{core}},\, W_0 \sqcup B_2)$ is a **single simple Hamiltonian path** with endpoints $x_0$ and $y_0$.

**Proof.**
**(ii) $\Rightarrow$ (i)** is immediate.

**(iii) $\Rightarrow$ (ii):** Suppose $W_0 \subseteq E(M[P_{\mathrm{core}}])$ is a perfect matching of $P_{\mathrm{core}}$ such that $(P_{\mathrm{core}}, W_0 \sqcup B_2)$ is a single simple path $x_0 = u_1 \xrightarrow{w_1} v_1 \stackrel{b_1}{=} u_2 \xrightarrow{w_2} v_2 \stackrel{b_2}{=} \cdots \stackrel{b_q}{=} u_{q+1} \xrightarrow{w_{q+1}} v_{q+1} = y_0$ alternating edges $w_r = \{u_r, v_r\} \in W_0$ ($1 \le r \le q+1 = |B| - 1$) and size-$2$ boards $b_r = \{v_r, u_{r+1}\} \in B_2$ ($1 \le r \le q$). Execute the $|B| + 2$ moves:
1. Connect $(s, p^*_3)$ (so $\mathrm{en}_1 = \{s\} \cup b^*$, $\mathrm{sus}_1 = \emptyset$).
2. Connect $(p^*_1, p^*_2)$ (forming the directed cycle $p^*_1 \xrightarrow{\text{wire}} p^*_2 \xrightarrow{\text{impl}} p^*_1$ inside $\mathrm{en}_1$, so $\mathrm{sus}_2 = b^*$).
3. Disconnect $(s, p^*_3)$ (since $(p^*_1, p^*_2)$ remains intact inside $\mathrm{en}_2$, $\mathrm{sus}_3 = b^*$ and $\mathrm{en}_3 = \{s\} \cup b^*$).
4. For $r = 1, 2, \dots, q + 1$, connect the directed wire $(u_r, v_r)$.

Since $W_0$ is a matching of $P_{\mathrm{core}}$ and $\{p^*_1, p^*_2\} \cap P_{\mathrm{core}} = \emptyset$, every socket carries at most one wire and every move is legal. Because $u_1 = x_0 \in b^* \subseteq \mathrm{en}_3$ and each wire $(u_r, v_r)$ energizes $v_r$ and hence the entire board $b_r = \{v_r, u_{r+1}\}$ (or $b_{\mathrm{sink}} = \{y_0\}$ at $r = q + 1$), induction on $r$ shows that $\mathrm{sus}_t = b^*$ for all $2 \le t \le |B| + 2$ (monotone, since $\emptyset \subseteq b^* = b^* = \dots = b^*$) and every board in $B$ is energized at $T = |B| + 2$ with no source wire present.

**(i) $\Rightarrow$ (iii):** Let $E_T$ be the final configuration of any winning play. Because $E_T$ has no source wire and $N_M(p^*_3) = \{s\}$, socket $p^*_3$ is incident to no wire in $E_T$. Thus all wires of $E_T$ lie within $P \setminus \{p^*_3\}$, so $2|E_T| \le |P| - 1 = 2|B|$. By `Lemma 9` (`lem:count`, L517), every board in $B$ has in-degree at least $1$ in the contracted board multigraph $\hat{G}(E_T)$, so $|E_T| \ge |B|$. Combining both inequalities forces $|E_T| = |B|$, which implies:
- every socket in $P \setminus \{p^*_3\}$ is incident to **exactly one** wire of $E_T$; and
- every board $b \in B$ has **in-degree exactly $1$** in $\hat{G}(E_T)$.

Since $N_M(p^*_1) = \{p^*_2\}$ and $N_M(p^*_2) = \{p^*_1\}$, the unique wire incident to $p^*_1$ and $p^*_2$ joins them (say $(p^*_1, p^*_2) \in E_T$ up to orientation). Dropping that wire leaves $|B| - 1 = q + 1$ wires $E_{\mathrm{core}} := E_T \setminus \{(p^*_1, p^*_2)\}$ saturating every socket of $P_{\mathrm{core}}$, so their underlying undirected edges form a **perfect matching** $W_0$ of $M[P_{\mathrm{core}}]$. Because the intra-board wire $(p^*_1, p^*_2)$ already supplies in-degree $1$ to $b^*$ in $\hat{G}(E_T)$ and every board has in-degree exactly $1$, the wire of $E_{\mathrm{core}}$ at $x_0 \in b^*$ must be **outgoing** from $x_0$, while the wire of $E_{\mathrm{core}}$ at $y_0 \in b_{\mathrm{sink}}$ must be **incoming** to $y_0$, and every size-$2$ board in $B_2$ has in-degree $1$ and out-degree $1$ in $\hat{G}(E_T)$.

Finally, by `Lemma 8` (`lem:three`, L507), every charged loop in $E_T$ must meet a board of size $\ge 3$; the unique board of size $\ge 3$ is $b^*$, and since $p^*_1, p^*_2, p^*_3$ have no wires into $P_{\mathrm{core}}$ and $x_0$ has only an outgoing wire, $b^*$ has no incoming wire from $P_{\mathrm{core}} \setminus \{x_0\}$. Hence no directed cycle in $G'(E_T)$ can leave $b^*$ via $x_0$ (equivalently, no directed cycle in $G'(E_T)$ meets both $b^*$ and $P_{\mathrm{core}} \setminus \{x_0\}$), so every directed cycle in $G'(E_T)$ meeting $b^*$ lies entirely within $b^*$ (charged via $(p^*_1, p^*_2)$). Because $E_T$ has no source wire and wins (forcing $\mathrm{sus}_T \neq \emptyset$, while $\mathrm{en}_{T-1}$ is a union of boards containing $b^*$), we get $\mathrm{sus}_T = b^*$. Because every board in $B \setminus \{b^*\}$ is energized at $T$, every board in $B \setminus \{b^*\}$ is reachable in $\hat{G}(E_T)$ from $b^*$ via directed paths leaving $x_0$. A directed graph in which $b^*$ has out-degree $1$ into $B \setminus \{b^*\}$, every vertex of $B_2$ has in-degree $1$ and out-degree $1$, $b_{\mathrm{sink}}$ has in-degree $1$ and out-degree $0$, and every vertex is reachable from $b^*$ must be a **single directed Hamiltonian path** from $b^*$ to $b_{\mathrm{sink}}$ visiting every board in $B_2$ exactly once. Expanding each size-$2$ board $b \in B_2$ back into its board edge shows that $(P_{\mathrm{core}}, W_0 \sqcup B_2)$ is a single simple Hamiltonian path from $x_0$ to $y_0$. $\square$

---

## 2. Band-2 Unit Interval Switch Chains and Two-Port Gadgets

Our reduction uses a single elementary unit-interval building block: the square of a path $P_{6k+4}^2$ on $6k + 4$ consecutive integers with wire threshold $d = 2$, augmented by $k$ internal size-$2$ boards.

### Lemma 2.1 (Band-2 Switch Chain $P_{6k+4}^2$)
For any integer $k \ge 0$, let $V_k := \{0, 1, \dots, 6k + 3\}$ be placed at the consecutive integers $\varphi(i) = x_0 + i \in \mathbb{Z}$ with threshold $d = 2$, inducing the unit interval graph $P_{6k+4}^2$ whose edge set is $\{\{i, j\} : 1 \le |i - j| \le 2\}$. Define the $k$ **internal boards**
$$
b^{\mathrm{int}}_j \;:=\; \{6j + 4,\; 6j + 5\} \qquad (0 \le j \le k - 1),
$$
and partition the remaining $4(k + 1)$ **external ports** into $k + 1$ disjoint $4$-port **switch blocks**
$$
S_j \;:=\; (6j,\; 6j + 1,\; 6j + 2,\; 6j + 3) \qquad (0 \le j \le k).
$$
Let $W \subseteq E(P_{6k+4}^2)$ be any perfect matching of $P_{6k+4}^2$, and consider the multigraph $H_W := (V_k,\, W \sqcup \{b^{\mathrm{int}}_0, \dots, b^{\mathrm{int}}_{k-1}\})$ (in which every internal vertex has degree $2$ and every external port has degree $1$). Then $H_W$ contains **no closed cycle** if and only if:
1. $H_W$ decomposes into $2(k + 1)$ vertex-disjoint paths that pair ports **strictly within each switch block $S_j$** (zero paths ever cross between $S_j$ and $S_{j'}$ for $j \neq j'$), realizing on each $S_j = (v_0, v_1, v_2, v_3)$ one of exactly two states $s_j \in \{0, 1\}$:
   - **State $s_j = 0$:** endpoint pairings $\{(v_0, v_1),\, (v_2, v_3)\}$;
   - **State $s_j = 1$:** endpoint pairings $\{(v_0, v_2),\, (v_1, v_3)\}$;
2. the induced state tuple $(s_0, s_1, \dots, s_k) \in \{0, 1\}^{k+1}$ satisfies the **$\mathsf{NAND}$-chain constraints**
   $$
   s_j + s_{j+1} \;\le\; 1 \qquad \text{for every } j \in \{0, 1, \dots, k - 1\}.
   $$

Moreover, every tuple $(s_0, \dots, s_k) \in \{0, 1\}^{k+1}$ satisfying $s_j + s_{j+1} \le 1$ ($\forall j$) is realized by an explicit cycle-free perfect matching $W$ of $P_{6k+4}^2$.

**Proof.**
Fix any $k \ge 0$ and any perfect matching $W$ of $P_{6k+4}^2$ such that $H_W$ has no closed cycle. For $k = 0$, $P_4^2 = K_4 - \{0, 3\}$ has no internal boards and its only two perfect matchings are $\{(0,1),(2,3)\}$ ($s_0 = 0$) and $\{(0,2),(1,3)\}$ ($s_0 = 1$). Now assume $k \ge 1$.

For each $j \in \{0, \dots, k - 1\}$, write $I_j := \{6j + 4, 6j + 5\}$, $L_j := \{0, \dots, 6j + 3\}$, and $R_j := \{6j + 6, \dots, 6k + 3\}$. Note that $|L_j| = 6j + 4$ is **even**, $|R_j| = 6(k - j) - 2$ is **even**, and $\min_{u \in L_j, v \in R_j} |v - u| = 3 > 2$, so **no edge of $P_{6k+4}^2$ directly connects $L_j$ to $R_j$**.

First, $\{6j + 4, 6j + 5\} \notin W$, since otherwise the wire $\{6j + 4, 6j + 5\} \in W$ and internal board $b^{\mathrm{int}}_j = \{6j + 4, 6j + 5\}$ form a closed $2$-cycle in $H_W$. Thus both vertices of $I_j$ match outside $I_j$. Let $c_L \in \{0, 1, 2\}$ be the number of edges of $W$ between $I_j$ and $L_j$, and $c_R = 2 - c_L$ the number between $I_j$ and $R_j$. Because no edge of $W$ jumps between $L_j$ and $R_j$, the number of vertices of $L_j$ matched inside $L_j$ is $|L_j| - c_L = (6j + 4) - c_L$, which must be even; hence $c_L \in \{0, 2\}$:
- **Left bridge ($(c_L, c_R) = (2, 0)$):** Both $6j + 4$ and $6j + 5$ match into $L_j$. The unique neighbor of $6j + 5$ in $L_j$ is $6j + 3$, forcing $\{6j + 3, 6j + 5\} \in W$, and the only remaining neighbor of $6j + 4$ in $L_j$ is $6j + 2$, forcing $\{6j + 2, 6j + 4\} \in W$. Together with $b^{\mathrm{int}}_j = \{6j + 4, 6j + 5\}$, these form the $3$-edge path $6j + 2 \text{---} (6j + 4) \text{===} (6j + 5) \text{---} 6j + 3$, pairing the right half $\{6j + 2, 6j + 3\}$ of $S_j$ cleanly without touching $R_j$.
- **Right bridge ($(c_L, c_R) = (0, 2)$):** Symmetrically, the unique neighbor of $6j + 4$ in $R_j$ is $6j + 6$, forcing $\{6j + 4, 6j + 6\} \in W$ and $\{6j + 5, 6j + 7\} \in W$. Together with $b^{\mathrm{int}}_j$, these form the $3$-edge path $6j + 6 \text{---} (6j + 4) \text{===} (6j + 5) \text{---} 6j + 7$, pairing the left half $\{6j + 6, 6j + 7\}$ of $S_{j+1}$ cleanly without touching $L_j$.

Consequently, **every** $I_j$ bridges strictly into either $S_j$ or $S_{j+1}$, so no path of $H_W$ ever crosses between distinct switch blocks $S_j$ and $S_{j'}$. Within each switch block $S_j = \{6j, 6j+1, 6j+2, 6j+3\}$:
- its left pair $\{6j, 6j+1\}$ is either consumed by a right bridge from $I_{j-1}$ (pairing $6j \leftrightarrow 6j+1$) or left untouched;
- its right pair $\{6j+2, 6j+3\}$ is either consumed by a left bridge from $I_j$ (pairing $6j+2 \leftrightarrow 6j+3$) or left untouched.

If either or both halves are consumed by bridges, any remaining untouched pair (being adjacent in $P_{6k+4}^2$) must match with itself in $W$, yielding endpoint pairing $\{(6j, 6j+1),\, (6j+2, 6j+3)\}$ (**State $s_j = 0$**). If neither half is consumed, the induced subgraph on $S_j$ is $P_4^2 = K_4 - \{6j, 6j+3\}$, whose only two perfect matchings give **State $s_j = 0$** or **State $s_j = 1$** ($\{(6j, 6j+2),\, (6j+1, 6j+3)\}$). In particular, $s_j = 1$ is possible only if **neither** $I_{j-1}$ nor $I_j$ bridges into $S_j$. Therefore, for every $j \in \{0, \dots, k-1\}$, since $I_j$ must bridge either left into $S_j$ (forcing $s_j = 0$) or right into $S_{j+1}$ (forcing $s_{j+1} = 0$), we necessarily have $s_j + s_{j+1} \le 1$.

Conversely, given any $(s_0, \dots, s_k) \in \{0, 1\}^{k+1}$ with $s_j + s_{j+1} \le 1$ for all $0 \le j < k$: for each $j \in \{0, \dots, k-1\}$, place a left bridge $\{\{6j+2, 6j+4\}, \{6j+3, 6j+5\}\}$ if $s_j = 0$, and otherwise (when $s_j = 1$, forcing $s_{j+1} = 0$) place a right bridge $\{\{6j+4, 6j+6\}, \{6j+5, 6j+7\}\}$. Every switch block $S_j$ with $s_j = 1$ has both halves untouched (we match $\{(6j, 6j+2), (6j+1, 6j+3)\}$), while every $S_j$ with $s_j = 0$ has each untouched half matched internally ($\{6j, 6j+1\}$ and/or $\{6j+2, 6j+3\}$). This explicitly constructs a cycle-free perfect matching $W \subseteq E(P_{6k+4}^2)$ realizing $(s_0, \dots, s_k)$. $\square$

### Lemma 2.2 (Two-Port $\mathsf{NEQ}$ and $\mathsf{1\text{-}IN\text{-}3}$ Gadgets on $4$-Port Switch Blocks)
Let each $4$-port switch block $S_r = (v_{r,0}, v_{r,1}, v_{r,2}, v_{r,3})$ be internally paired according to its state $s_r \in \{0, 1\}$ ($0 \mapsto \{(v_{r,0}, v_{r,1}), (v_{r,2}, v_{r,3})\}$, $1 \mapsto \{(v_{r,0}, v_{r,2}), (v_{r,1}, v_{r,3})\}$).
1. **$\mathsf{NEQ}(S_0, S_1)$ gadget:** Connect $S_0$ and $S_1$ by the $3$ size-$2$ boards $\{v_{0,1}, v_{1,1}\}$, $\{v_{0,2}, v_{1,2}\}$, $\{v_{0,3}, v_{1,3}\}$, leaving $2$ external ports $(\mathrm{in}, \mathrm{out}) := (v_{0,0}, v_{1,0})$. Then the resulting $8$-vertex graph is a single simple Hamiltonian path from $v_{0,0}$ to $v_{1,0}$ (zero cycles) **if and only if** $s_0 \neq s_1$.
2. **$\mathsf{1\text{-}IN\text{-}3}(S_0, S_1, S_2)$ gadget:** Connect $S_0, S_1, S_2$ by the $5$ size-$2$ boards $\{v_{0,1}, v_{1,0}\}$, $\{v_{0,2}, v_{2,1}\}$, $\{v_{0,3}, v_{1,2}\}$, $\{v_{1,1}, v_{2,2}\}$, $\{v_{1,3}, v_{2,0}\}$, leaving $2$ external ports $(\mathrm{in}, \mathrm{out}) := (v_{0,0}, v_{2,3})$. Then the resulting $12$-vertex graph is a single simple Hamiltonian path from $v_{0,0}$ to $v_{2,3}$ (zero cycles) **if and only if** $s_0 + s_1 + s_2 = 1$.

**Proof.**
Write `—` for a switch-pairing path (from Lemma 2.1) and `=` for a size-$2$ gadget board.
1. **All $4$ cases of $\mathsf{NEQ}(S_0, S_1)$:**
   - $(0, 0)$: path $v_{0,0}\text{—}v_{0,1}\text{=}v_{1,1}\text{—}v_{1,0}$ (length $4$) plus isolated $4$-cycle $v_{0,2}\text{—}v_{0,3}\text{=}v_{1,3}\text{—}v_{1,2}\text{=}v_{0,2}$ (**FAIL**).
   - $(0, 1)$: single $8$-vertex path $v_{0,0}\text{—}v_{0,1}\text{=}v_{1,1}\text{—}v_{1,3}\text{=}v_{0,3}\text{—}v_{0,2}\text{=}v_{1,2}\text{—}v_{1,0}$ (**PASS**).
   - $(1, 0)$: single $8$-vertex path $v_{0,0}\text{—}v_{0,2}\text{=}v_{1,2}\text{—}v_{1,3}\text{=}v_{0,3}\text{—}v_{0,1}\text{=}v_{1,1}\text{—}v_{1,0}$ (**PASS**).
   - $(1, 1)$: path $v_{0,0}\text{—}v_{0,2}\text{=}v_{1,2}\text{—}v_{1,0}$ (length $4$) plus isolated $4$-cycle $v_{0,1}\text{—}v_{0,3}\text{=}v_{1,3}\text{—}v_{1,1}\text{=}v_{0,1}$ (**FAIL**).
2. **All $8$ cases of $\mathsf{1\text{-}IN\text{-}3}(S_0, S_1, S_2)$:**

| $(s_0, s_1, s_2)$ | Path from $v_{0,0}$ to $v_{2,3}$ | Isolated cycle(s) | Verdict |
|---|---|---|---|
| $(0, 0, 0)$ | $v_{0,0}\text{—}v_{0,1}\text{=}v_{1,0}\text{—}v_{1,1}\text{=}v_{2,2}\text{—}v_{2,3}$ ($6$ verts) | $v_{0,2}\text{—}v_{0,3}\text{=}v_{1,2}\text{—}v_{1,3}\text{=}v_{2,0}\text{—}v_{2,1}\text{=}v_{0,2}$ | FAIL |
| **$(0, 0, 1)$** | **$v_{0,0}\text{—}v_{0,1}\text{=}v_{1,0}\text{—}v_{1,1}\text{=}v_{2,2}\text{—}v_{2,0}\text{=}v_{1,3}\text{—}v_{1,2}\text{=}v_{0,3}\text{—}v_{0,2}\text{=}v_{2,1}\text{—}v_{2,3}$ ($12$ verts)** | **none** | **PASS** |
| **$(0, 1, 0)$** | **$v_{0,0}\text{—}v_{0,1}\text{=}v_{1,0}\text{—}v_{1,2}\text{=}v_{0,3}\text{—}v_{0,2}\text{=}v_{2,1}\text{—}v_{2,0}\text{=}v_{1,3}\text{—}v_{1,1}\text{=}v_{2,2}\text{—}v_{2,3}$ ($12$ verts)** | **none** | **PASS** |
| $(0, 1, 1)$ | $v_{0,0}\text{—}v_{0,1}\text{=}v_{1,0}\text{—}v_{1,2}\text{=}v_{0,3}\text{—}v_{0,2}\text{=}v_{2,1}\text{—}v_{2,3}$ ($8$ verts) | $v_{1,1}\text{—}v_{1,3}\text{=}v_{2,0}\text{—}v_{2,2}\text{=}v_{1,1}$ | FAIL |
| **$(1, 0, 0)$** | **$v_{0,0}\text{—}v_{0,2}\text{=}v_{2,1}\text{—}v_{2,0}\text{=}v_{1,3}\text{—}v_{1,2}\text{=}v_{0,3}\text{—}v_{0,1}\text{=}v_{1,0}\text{—}v_{1,1}\text{=}v_{2,2}\text{—}v_{2,3}$ ($12$ verts)** | **none** | **PASS** |
| $(1, 0, 1)$ | $v_{0,0}\text{—}v_{0,2}\text{=}v_{2,1}\text{—}v_{2,3}$ ($4$ verts) | $v_{0,1}\text{—}v_{0,3}\text{=}v_{1,2}\text{—}v_{1,3}\text{=}v_{2,0}\text{—}v_{2,2}\text{=}v_{1,1}\text{—}v_{1,0}\text{=}v_{0,1}$ | FAIL |
| $(1, 1, 0)$ | $v_{0,0}\text{—}v_{0,2}\text{=}v_{2,1}\text{—}v_{2,0}\text{=}v_{1,3}\text{—}v_{1,1}\text{=}v_{2,2}\text{—}v_{2,3}$ ($8$ verts) | $v_{0,1}\text{—}v_{0,3}\text{=}v_{1,2}\text{—}v_{1,0}\text{=}v_{0,1}$ | FAIL |
| $(1, 1, 1)$ | $v_{0,0}\text{—}v_{0,2}\text{=}v_{2,1}\text{—}v_{2,3}$ ($4$ verts) | $v_{0,1}\text{—}v_{0,3}\text{=}v_{1,2}\text{—}v_{1,0}\text{=}v_{0,1}$ and $v_{1,1}\text{—}v_{1,3}\text{=}v_{2,0}\text{—}v_{2,2}\text{=}v_{1,1}$ | FAIL |

Thus in every case, a single spanning path from $\mathrm{in}$ to $\mathrm{out}$ exists iff $s_0 \neq s_1$ (for $\mathsf{NEQ}$) or $s_0 + s_1 + s_2 = 1$ (for $\mathsf{1\text{-}IN\text{-}3}$). $\square$

---

## 3. Main Theorem: Unconditional $\mathsf{NP}$-Hardness in $\mathbb{R}^1$ (Theorem 1)

### Theorem 1 ($\mathsf{NP}$-Hardness of One-Dimensional Geometric Infinite Energy)
Colorless Geometric **Infinite Energy** in $\mathbb{R}^1$ is unconditionally **$\mathsf{NP}$-hard** — both in the promise-matrix formulation (`Definition 19`, L728–738) and in the explicit polynomial-bit coordinate formulation (`Remark 31`, L1320–1329) — even when restricted simultaneously to:
- strictly distinct integer coordinates $\varphi : P \cup S \hookrightarrow \mathbb{Z}$ with uniform threshold $d = 2$ (equivalently $\varphi : P \cup S \hookrightarrow \frac{1}{2}\mathbb{Z}$ with $d = 1$);
- a single power source ($|S| = 1$);
- connectability graph $M$ of maximum degree $4$, bandwidth $2$, and maximum connected component size $22$;
- a single size-$4$ anchor board $b^*$, a single size-$1$ sink board $b_{\mathrm{sink}}$, and all remaining boards of size $2$.

Every YES instance in the reduced family admits a monotone (zero-battery, recharge-free) winning play of length $|B| + 2 = O(|P|)$. Consequently, $\mathbb{R}^1$ Geometric Infinite Energy is $\mathsf{NP}$-hard, lies in $\mathsf{PSPACE}$ (`Theorem 17`, `thm:pspace`), and is $\mathsf{NP}$-complete if `Conjecture 29` (`conj:rf`) holds.

**Proof.**
We reduce from `3-SAT`. Let $\Phi = C_1 \land \dots \land C_m$ be any `3-SAT` formula over variables $x_1, \dots, x_n$ ($n, m \ge 1$; each clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ has $3$ literals, with repeated literals allowed; the vacuous case $m = 0$ maps to the constant winnable instance $b^* = \{p^*_1, p^*_2, p^*_3\}$ with $\varphi(s) = -20, \varphi(p^*_3) = -19, \varphi(p^*_1) = -14, \varphi(p^*_2) = -13$). For each variable $v \in \{1, \dots, n\}$, let $d_v^+ \ge 0$ be the number of positive occurrences of $x_v$ across all clauses, and $d_v^- \ge 0$ the number of negative occurrences of $\neg x_v$, so $\sum_{v=1}^n (d_v^+ + d_v^-) = 3m$.

#### Step 1: Clusters and Explicit $\mathbb{R}^1$ Integer Embedding ($d = 2$)
We allocate $N_{\mathrm{cl}} := n + 3m$ pairwise-isolated band-$2$ switch-chain clusters (Lemma 2.1), indexed $c = 0, 1, \dots, N_{\mathrm{cl}} - 1$, placing cluster $c$ at consecutive integers starting at $30c$:
- **Anchor and source:** Place the single source $s$ at $\varphi(s) := -20$, and three anchor sockets at $\varphi(p^*_3) := -19$, $\varphi(p^*_1) := -14$, $\varphi(p^*_2) := -13$.
- **Variable polarity bridges ($n$ copies of $P_{22}^2$, $k = 3$):** For each variable $v \in \{1, \dots, n\}$, allocate one $P_{22}^2$ cluster (occupying $[30c, 30c + 21]$ with $3$ internal size-$2$ boards) supplying four $4$-port switch blocks labeled
  $$
  \bigl(B^+_{v,0},\; C^+_{v,0},\; C^-_{v,0},\; B^-_{v,0}\bigr).
  $$
- **Literal occurrence taps ($3m$ copies of $P_{16}^2$, $k = 2$):**
  - For each positive occurrence $i \in \{1, \dots, d_v^+\}$ of $x_v$, allocate one $P_{16}^2$ cluster (occupying $[30c, 30c + 15]$ with $2$ internal size-$2$ boards) supplying three $4$-port switch blocks labeled $(A^+_{v,i},\, B^+_{v,i},\, C^+_{v,i})$.
  - For each negative occurrence $j \in \{1, \dots, d_v^-\}$ of $\neg x_v$, allocate one $P_{16}^2$ cluster supplying three $4$-port switch blocks labeled $(A^-_{v,j},\, B^-_{v,j},\, C^-_{v,j})$.

With uniform wire threshold $d = 2$, every adjacent pair of clusters is separated by at least $30 - 21 = 9 > 2$; $\{p^*_1, p^*_2\}$ is at distance $\ge 5 > 2$ from $p^*_3$ and $\ge 13 > 2$ from cluster $0$; and $s$ is at distance $1 \le 2$ from $p^*_3$ and $\ge 6 > 2$ from every other point. Hence $\varphi : P \cup S \hookrightarrow \mathbb{Z} \cap [-20,\, 30(n+3m)-9]$ is strictly injective, has polynomial bit-length $O(\log(n + m))$, and induces exact connectability graph
$$
M \;=\; K_2(s, p^*_3) \;\sqcup\; K_2(p^*_1, p^*_2) \;\sqcup\; \bigsqcup_{v=1}^{n} P_{22}^2 \;\sqcup\; \bigsqcup_{r=1}^{3m} P_{16}^2,
$$
which has maximum degree $4$, bandwidth $2$, and maximum connected component size $22$. (Halving all coordinates gives $\varphi' = \varphi / 2 : P \cup S \hookrightarrow \frac{1}{2}\mathbb{Z} \subset \mathbb{Q}$ with threshold $d = 1$ and the identical matrix $M$.)

#### Step 2: Partition of Switch Blocks into $K = 2n + 4m$ Two-Port Gadgets and Boards
Across all $n + 3m$ clusters there are $4n + 9m$ disjoint $4$-port switch blocks. We partition them cleanly into $K := 2n + 4m$ two-port gadgets (Lemma 2.2):
1. **Positive variable rings ($\sum_{v=1}^n (d_v^+ + 1) = n + \sum_v d_v^+$ gadgets of type $\mathsf{NEQ}$):** For each $v \in \{1, \dots, n\}$ and each $i \in \{0, 1, \dots, d_v^+\}$, build the two-port gadget $\mathsf{NEQ}(C^+_{v, i},\; B^+_{v, (i+1) \bmod (d_v^+ + 1)})$ ($3$ size-$2$ boards, $2$ external ports). (Note: when $d_v^+ = 0$, this is a single gadget $\mathsf{NEQ}(C^+_{v,0}, B^+_{v,0})$ on two distinct switch blocks of the same $P_{22}^2$ cluster.)
2. **Negative variable rings ($\sum_{v=1}^n (d_v^- + 1) = n + \sum_v d_v^-$ gadgets of type $\mathsf{NEQ}$):** Symmetrically, for each $v \in \{1, \dots, n\}$ and each $j \in \{0, 1, \dots, d_v^-\}$, build $\mathsf{NEQ}(C^-_{v, j},\; B^-_{v, (j+1) \bmod (d_v^- + 1)})$.
3. **Clause gadgets ($m$ gadgets of type $\mathsf{1\text{-}IN\text{-}3}$):** For each clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ ($1 \le j \le m$), let $U_{j,1}, U_{j,2}, U_{j,3}$ be the three $A$-tap switch blocks ($A^+_{v,i}$ or $A^-_{v,r}$) allocated to the three literal occurrences of $C_j$, and build the two-port gadget $\mathsf{1\text{-}IN\text{-}3}(U_{j,1}, U_{j,2}, U_{j,3})$ ($5$ size-$2$ boards, $2$ external ports).

Every single one of the $4n + 9m$ switch blocks appears in **exactly one** of these $K = 2n + 4m$ two-port gadgets (since $2(2n + 3m) + 3m = 4n + 9m$). Order the $K$ two-port gadgets arbitrarily as $G_1, G_2, \dots, G_K$ with external port pairs $(\mathrm{in}_t, \mathrm{out}_t)$ ($1 \le t \le K$). Complete the board partition $B$ by adding:
- $K - 1 = 2n + 4m - 1$ **connector size-$2$ boards** $\{\mathrm{out}_t,\, \mathrm{in}_{t+1}\}$ for $t = 1, \dots, K - 1$;
- the **anchor board** $b^* := \{p^*_1,\, p^*_2,\, p^*_3,\, \mathrm{in}_1\}$ (size $4$);
- the **sink board** $b_{\mathrm{sink}} := \{\mathrm{out}_K\}$ (size $1$).

**Exact Zero-Slack Count:**
- Total sockets: $|P| = 3 + 22n + 16(3m) = 22n + 48m + 3$.
- Total boards: $|B| = \underbrace{(3n + 6m)}_{\text{cluster internal}} + \underbrace{3(2n + 3m)}_{\mathsf{NEQ}} + \underbrace{5m}_{\mathsf{1\text{-}IN\text{-}3}} + \underbrace{(2n + 4m - 1)}_{\text{connectors}} + \underbrace{2}_{b^*, b_{\mathrm{sink}}} = 11n + 24m + 1$.
- Hence $|P| - 1 = 22n + 48m + 2 = 2|B|$, and every hypothesis of Lemma 1.1 holds with $x_0 = \mathrm{in}_1$ and $y_0 = \mathrm{out}_K$. The coordinate and board-list representation is constructed in deterministic $O(n + m)$ time (and $O((n+m)^2)$ time if written out as an explicit dense connectability matrix $M$).

#### Step 3: Completeness ($\Phi$ satisfiable $\implies$ $\mathcal{I}(\Phi)$ is monotone-winnable in $|B| + 2$ moves)
Let $\alpha : \{1, \dots, n\} \to \{0, 1\}$ be a satisfying truth assignment of $\Phi$. For each clause $C_j$, pick one literal index $r^*(j) \in \{1, 2, 3\}$ such that $\ell_{j, r^*(j)}$ evaluates to $1$ under $\alpha$. Assign binary states to every $4$-port switch block as follows:
- On variable $v$'s $P_{22}^2$ bridge: set $(B^+_{v,0},\, C^+_{v,0},\, C^-_{v,0},\, B^-_{v,0}) := (1 - \alpha(v),\, \alpha(v),\, 1 - \alpha(v),\, \alpha(v))$. Every adjacent pair sums to $1 \le 1$, so by Lemma 2.1 there is an explicit cycle-free perfect matching of this $P_{22}^2$ cluster realizing these switch pairings.
- On each positive-occurrence $P_{16}^2$ cluster $(A^+_{v,i},\, B^+_{v,i},\, C^+_{v,i})$ corresponding to occurrence $(j, r)$ of $x_v$: set $A^+_{v,i} := 1$ if $r = r^*(j)$ and $0$ otherwise, $B^+_{v,i} := 1 - \alpha(v)$, and $C^+_{v,i} := \alpha(v)$. Check the $\mathsf{NAND}$-chain conditions: $B^+_{v,i} + C^+_{v,i} = 1 \le 1$, and whenever $A^+_{v,i} = 1$, literal $x_v$ is the chosen true literal of $C_j$, so $\alpha(v) = 1$, hence $B^+_{v,i} = 0$ and $A^+_{v,i} + B^+_{v,i} = 1 \le 1$. Thus Lemma 2.1 gives a cycle-free perfect matching of this $P_{16}^2$ cluster.
- On each negative-occurrence $P_{16}^2$ cluster $(A^-_{v,i},\, B^-_{v,i},\, C^-_{v,i})$ corresponding to occurrence $(j, r)$ of $\neg x_v$: set $A^-_{v,i} := 1$ if $r = r^*(j)$ and $0$ otherwise, $B^-_{v,i} := \alpha(v)$, and $C^-_{v,i} := 1 - \alpha(v)$. Again $B^-_{v,i} + C^-_{v,i} = 1 \le 1$, and $A^-_{v,i} = 1 \implies \alpha(v) = 0 \implies B^-_{v,i} = 0$, so $A^-_{v,i} + B^-_{v,i} \le 1$, and Lemma 2.1 yields a cycle-free perfect matching.

Take $W_0$ to be the disjoint union of these cluster matchings. By Lemma 2.1, contracting every internal cluster board turns each switch block into its two paired paths with zero internal cycles and zero cross-switch edges. Now verify every two-port gadget $G_t$:
- In every positive ring $\mathsf{NEQ}(C^+_{v,i}, B^+_{v,i+1})$: $C^+_{v,i} = \alpha(v) \neq 1 - \alpha(v) = B^+_{v,i+1}$.
- In every negative ring $\mathsf{NEQ}(C^-_{v,j}, B^-_{v,j+1})$: $C^-_{v,j} = 1 - \alpha(v) \neq \alpha(v) = B^-_{v,j+1}$.
- In every clause $\mathsf{1\text{-}IN\text{-}3}(U_{j,1}, U_{j,2}, U_{j,3})$: exactly one of $U_{j,1}, U_{j,2}, U_{j,3}$ equals $1$ (namely $U_{j, r^*(j)}$).

By Lemma 2.2, every gadget $G_t$ ($1 \le t \le K$) forms a single spanning path from $\mathrm{in}_t$ to $\mathrm{out}_t$ covering all its switch blocks (and all internal cluster boards routed into those switch blocks). Concatenating $G_1, G_2, \dots, G_K$ via the connector boards $\{\mathrm{out}_t, \mathrm{in}_{t+1}\}$ produces a single simple Hamiltonian path in $(P_{\mathrm{core}}, W_0 \sqcup B_2)$ from $x_0 = \mathrm{in}_1$ to $y_0 = \mathrm{out}_K$. By Lemma 1.1, $\mathcal{I}(\Phi)$ is monotone-winnable in $|B| + 2$ moves.

#### Step 4: Soundness ($\mathcal{I}(\Phi)$ winnable $\implies$ $\Phi$ satisfiable)
Suppose $\mathcal{I}(\Phi)$ is winnable. By Lemma 1.1, $M[P_{\mathrm{core}}]$ contains a perfect matching $W_0$ such that $(P_{\mathrm{core}}, W_0 \sqcup B_2)$ is a single simple Hamiltonian path $Q$ from $\mathrm{in}_1$ to $\mathrm{out}_K$. Since $M[P_{\mathrm{core}}]$ is the disjoint union of the $n + 3m$ clusters, $W_0$ restricts to a perfect matching on every cluster $P_{22}^2$ and $P_{16}^2$, and since $Q$ is acyclic, **no** cluster forms an internal cycle with its internal boards. By Lemma 2.1, contracting every internal cluster board replaces every cluster with disjoint switch-block pairings (zero cross-switch paths!) satisfying all $\mathsf{NAND}$-chain inequalities:
- on every $P_{22}^2$: $B^+_{v,0} + C^+_{v,0} \le 1$, **$C^+_{v,0} + C^-_{v,0} \le 1$**, and $C^-_{v,0} + B^-_{v,0} \le 1$;
- on every $P_{16}^2$: $A^+_{v,i} + B^+_{v,i} \le 1$, $B^+_{v,i} + C^+_{v,i} \le 1$ (and symmetrically $A^-_{v,j} + B^-_{v,j} \le 1$, $B^-_{v,j} + C^-_{v,j} \le 1$).

After contracting internal cluster boards, the remaining graph on all $4(4n + 9m)$ external ports is the disjoint union of the $K$ two-port gadgets $G_1, \dots, G_K$, joined **only** by the $K - 1$ bridge edges $\{\mathrm{out}_t, \mathrm{in}_{t+1}\}$ ($1 \le t \le K - 1$). Because each connector board $\{\mathrm{out}_t, \mathrm{in}_{t+1}\}$ is a cut-edge separating $G_1 \cup \dots \cup G_t$ from $G_{t+1} \cup \dots \cup G_K$, the single Hamiltonian path $Q$ from $\mathrm{in}_1$ to $\mathrm{out}_K$ must traverse each $G_t$ completely from $\mathrm{in}_t$ to $\mathrm{out}_t$ (visiting every vertex of $G_t$ with zero isolated cycles) before crossing $\{\mathrm{out}_t, \mathrm{in}_{t+1}\}$. By Lemma 2.2:
1. **Ring synchronization:** In every variable $v$'s positive ring, for all $i \in \{0, \dots, d_v^+\}$ we have $B^+_{v,i} + C^+_{v,i} \le 1$ (from $P_{22}^2$ / $P_{16}^2$) and $C^+_{v,i} \neq B^+_{v, (i+1) \bmod (d_v^+ + 1)}$ (from $\mathsf{NEQ}$). Hence
   $$
   B^+_{v,i} = 1 \;\Longrightarrow\; C^+_{v,i} = 0 \;\Longrightarrow\; B^+_{v, (i+1)\bmod(d_v^+ + 1)} = 1.
   $$
   Traversing the cyclic implication chain shows that either **every** $B^+_{v,i} = 1$ (forcing every $C^+_{v,i} = 0$ and every positive tap $A^+_{v,i} = 0$) or **every** $B^+_{v,i} = 0$ (forcing every $C^+_{v,i} = 1$ via $\mathsf{NEQ}$). Set $x_v^+ := C^+_{v,0} \in \{0, 1\}$; then $A^+_{v,i} \le x_v^+$ for all $1 \le i \le d_v^+$.
   Symmetrically, on variable $v$'s negative ring, setting $x_v^- := C^-_{v,0} \in \{0, 1\}$ gives $A^-_{v,j} \le x_v^-$ for all $1 \le j \le d_v^-$.
2. **Polarity consistency:** On variable $v$'s $P_{22}^2$ bridge, the middle $\mathsf{NAND}$ constraint enforces
   $$
   x_v^+ + x_v^- \;=\; C^+_{v,0} + C^-_{v,0} \;\le\; 1,
   $$
   so $(x_v^+, x_v^-) \neq (1, 1)$ for every $v \in \{1, \dots, n\}$.
3. **Truth assignment satisfying $\Phi$:** Define $\alpha(v) := 1$ if $x_v^+ = 1$, and $\alpha(v) := 0$ otherwise. Because $x_v^+ + x_v^- \le 1$, we have $x_v^+ \le \alpha(v)$ and $x_v^- \le 1 - \alpha(v)$ for every $v \in \{1, \dots, n\}$ (including the case $x_v^+ = x_v^- = 0$, where $\alpha(v) = 0$ still satisfies $0 \le 0$ and $0 \le 1$). For every clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$, Lemma 2.2 on $\mathsf{1\text{-}IN\text{-}3}(U_{j,1}, U_{j,2}, U_{j,3})$ gives $U_{j,1} + U_{j,2} + U_{j,3} = 1$, so some literal index $r \in \{1, 2, 3\}$ has $U_{j,r} = 1$. If $\ell_{j,r} = x_v$, then $1 = U_{j,r} \le x_v^+ \le \alpha(v)$, so $\ell_{j,r}$ is true; if $\ell_{j,r} = \neg x_v$, then $1 = U_{j,r} \le x_v^- \le 1 - \alpha(v)$, so $\alpha(v) = 0$ and $\ell_{j,r}$ is true.

Hence $\alpha$ satisfies every clause of $\Phi$, completing the proof. $\square$

---

## 4. Sharp Geometric & Combinatorial Boundaries in $\mathbb{R}^1$ (Theorem 2)

Theorem 1 uses non-co-located size-$2$ boards and proper non-clique band-$2$ unit interval clusters ($P_{16}^2, P_{22}^2$). We now prove that **both** features are essential for size-$\le 2$ non-anchor boards in $\mathbb{R}^1$: restricting to either co-located size-$2$ node boards (the exact 1D analogue of `Theorem 24`) or disjoint-clique connectability collapses the problem to polynomial time.

### Lemma 4.1 (Exact $2$-Jump Characterization of Anchored Hamiltonian Paths in Unit Interval Graphs)
Let $G = (V, E)$ be a **connected unit interval graph** on $n \ge 2$ vertices labeled $0 < 1 < \dots < n - 1$ in nondecreasing order of their $\mathbb{R}^1$ coordinates $x_0 \le x_1 \le \dots \le x_{n-1}$ (so $\{i, i+1\} \in E$ for every $0 \le i \le n - 2$, and whenever $\{u, v\} \in E$ with $u < v$, every pair $\{u', v'\}$ with $u \le u' < v' \le v$ also belongs to $E$). Then for any vertex $r \in \{0, \dots, n - 1\}$, $G$ has a Hamiltonian path starting at $r$ **if and only if** $r \in \{0, n - 1\}$ or (when $1 \le r \le n - 2$)
$$
\Bigl(\forall\, i \in \{0, \dots, r - 1\},\; \{i, i + 2\} \in E\Bigr) \qquad \text{or} \qquad \Bigl(\forall\, i \in \{r - 1, \dots, n - 3\},\; \{i, i + 2\} \in E\Bigr)
$$
(equivalently, $\forall\, i \in \{0, \dots, r - 1\} \cap \{0, \dots, n - 3\},\; \{i, i + 2\} \in E$ or $\forall\, i \in \{r - 1, \dots, n - 3\} \cap \{0, \dots, n - 3\},\; \{i, i + 2\} \in E$, keeping all edge indices strictly within $\{0, \dots, n - 1\}$).

**Proof.**
**(Sufficiency $\Leftarrow$):** If $r = 0$, the path $0 - 1 - \dots - (n-1)$ works; if $r = n - 1$, $(n-1) - (n-2) - \dots - 0$ works. Assume $0 < r < n - 1$. If $\{i, i+2\} \in E$ for all $0 \le i \le r - 1$, then:
- when $r$ is **even**, the sequence
  $$
  r \to r-2 \to \cdots \to 2 \to 0 \to 1 \to 3 \to \cdots \to r-1 \to r+1 \to r+2 \to \cdots \to n-1
  $$
  uses only consecutive edges ($\{0, 1\}$ and $\{j, j+1\}$ for $j \ge r+1$) and $2$-jump edges $\{i, i+2\}$ with $0 \le i \le r-1$, visiting every vertex of $\{0, \dots, n-1\}$ exactly once;
- when $r$ is **odd**, the sequence
  $$
  r \to r-2 \to \cdots \to 1 \to 0 \to 2 \to 4 \to \cdots \to r-1 \to r+1 \to r+2 \to \cdots \to n-1
  $$
  (which for $r = 1$ reads $1 \to 0 \to 2 \to 3 \to \cdots \to n-1$) likewise uses only consecutive edges and $2$-jump edges $\{i, i+2\}$ with $0 \le i \le r - 1$, visiting every vertex exactly once.

If instead $\{i, i+2\} \in E$ for all $r - 1 \le i \le n - 3$, reversing the vertex ordering $i \mapsto (n - 1) - i$ maps $r \mapsto r' := (n-1) - r$ and reduces identically to the first case.

**(Necessity $\Rightarrow$):** Suppose $P = (v_0, v_1, \dots, v_{n-1})$ is a Hamiltonian path of $G$ with $v_0 = r$ and $0 < r < n - 1$. Let $t_0, t_1 \in \{1, \dots, n-1\}$ be the unique indices with $v_{t_0} = 0$ and $v_{t_1} = n - 1$.
- **Case 1 ($t_0 < t_1$, i.e., $P$ visits $0$ before $n - 1$):** Fix any $i \in \{0, \dots, r - 1\}$ and partition $V$ into $L_i := \{0, \dots, i\}$ and $R_i := \{i + 1, \dots, n - 1\}$ (noting $0 \in L_i$ while both $r, n - 1 \in R_i$). Because $P$ begins at $v_0 = r \in R_i$, visits $v_{t_0} = 0 \in L_i$, and later visits $v_{t_1} = n - 1 \in R_i$, the prefix $(v_0, \dots, v_{t_0})$ contains at least one crossing edge $e_1 = \{a_1, b_1\}$ ($a_1 \in L_i$, $b_1 \in R_i$), and the suffix $(v_{t_0}, \dots, v_{t_1})$ contains at least one crossing edge $e_2 = \{a_2, b_2\}$ ($a_2 \in L_i$, $b_2 \in R_i$). Since $P$ is a simple path and $v_{t_0} = 0 \notin R_i$, the two right endpoints $b_1, b_2 \in R_i = \{i + 1, \dots, n - 1\}$ are **distinct** (if $b_1 = b_2$, then $P$ would visit $b_1$ both strictly before $t_0$ and strictly after $t_0$). Hence $\max(b_1, b_2) \ge i + 2$. Picking $k \in \{1, 2\}$ with $b_k \ge i + 2$, we have $a_k \le i < i + 2 \le b_k$ and $\{a_k, b_k\} \in E$, so the unit interval nesting property forces $\{i, i + 2\} \in E$. As $i \in \{0, \dots, r - 1\}$ was arbitrary, the first condition holds.
- **Case 2 ($t_1 < t_0$):** Reversing the ordering $i \mapsto (n - 1) - i$ reduces identically to Case 1, proving $\{i, i + 2\} \in E$ for all $r - 1 \le i \le n - 3$. $\square$

### Theorem 2 (Exact Polynomial-Time Boundaries in $\mathbb{R}^1$)
1. **(Exact 1D Co-Located Size-$2$ Analogue of `Theorem 24` $\in \mathsf{P}$):** Let $\mathcal{I}$ be a $1$-realizable instance consisting of $n \ge 1$ co-located size-$2$ node boards $b_v = \{x_v - \varepsilon, x_v + \varepsilon\}$ ($x_0 \le \dots \le x_{n-1}$, with $\varepsilon > 0$ small enough that two distinct node boards $b_u, b_v$ have a connectable socket pair iff $|x_u - x_v| \le d$, inducing a unit interval graph $G$ on $V = \{0, \dots, n-1\}$), together with an anchor board $b^* = \{p^*_1, p^*_2, p^*_3\}$ and source $s$ satisfying the exact anchor structure of `Theorem 24` (`thm:fixeddim`, L1240–1259): $N_M(s) = \{p^*_3\}$, $N_M(p^*_1) = \{p^*_2\}$, $N_M(p^*_2) = \{p^*_1\}$, and $p^*_3$ is connectable to a subset $R \subseteq V$ of node boards. Then $\mathcal{I}$ is winnable **if and only if** $R \neq \emptyset$, $G$ is connected, and (when $n \ge 2$) some $r \in R$ satisfies the $2$-jump condition of Lemma 4.1. This is decidable in $O(n \log n)$ time ($O(n)$ once sorted).
2. **(Disjoint-Clique Connectability + Size-$\le 2$ Non-Anchor Boards $\in \mathsf{P}$):** Let $\mathcal{I} = (P, \{s\}, B, M)$ have anchor board $b^* = \{p^*_1, p^*_2, p^*_3, x_0\}$ with $N_M(s) = \{p^*_3\}$, $N_M(p^*_3) = \{s\}$, $N_M(p^*_1) = \{p^*_2\}$, $N_M(p^*_2) = \{p^*_1\}$, every board $b \in B \setminus \{b^*\}$ of size $|b| \in \{1, 2\}$, and $M[P \setminus \{p^*_1, p^*_2, p^*_3\}] = \bigsqcup_{j=1}^r K_{C_j}$ a disjoint union of cliques (trivially $1$-realizable in $\mathbb{R}^1$). Form the cluster multigraph $H$ on vertex set $\{C_1, \dots, C_r\}$ whose edges are the size-$2$ boards $b = \{u, v\} \in B \setminus \{b^*\}$ joining $C(u)$ to $C(v)$, and set $c_{\mathrm{start}} := C(x_0)$. Let $B_1$ be the set of size-$1$ boards in $B$. Then $\mathcal{I}$ is winnable **if and only if**:
   - $|B_1| = 0$, every edge of $H$ lies in the connected component of $c_{\mathrm{start}}$, and $H$ has an Eulerian trail starting at $c_{\mathrm{start}}$ (either $E(H) = \emptyset$, or all vertices of $H$ have even degree, or $H$ has exactly $2$ odd-degree vertices one of which is $c_{\mathrm{start}}$); **or**
   - $|B_1| = 1$, say $B_1 = \{\{y_0\}\}$ with $c_{\mathrm{end}} := C(y_0)$, all edges of $H$ and $c_{\mathrm{end}}$ lie in the connected component of $c_{\mathrm{start}}$, and $H$ has an Eulerian trail from $c_{\mathrm{start}}$ to $c_{\mathrm{end}}$ (all degrees even if $c_{\mathrm{start}} = c_{\mathrm{end}}$, or the set of odd-degree vertices equals $\{c_{\mathrm{start}}, c_{\mathrm{end}}\}$ if $c_{\mathrm{start}} \neq c_{\mathrm{end}}$).
   This is decidable in $O(|P|)$ time.

**Proof.**
(1) **Soundness ($\Rightarrow$):** Just as in `Lemma 16` (`lem:sound`, `main.tex` L1165–1190, L1252–1259), in any winning final configuration $E_T$ (containing no source wire), `Lemma 8` implies $\{p^*_1, p^*_2\}$ is the unique charged loop ($\mathrm{sus}_T = b^*$), while `Lemma 9` gives $|E_T| \ge |B| = n + 1$ and $2|E_T| \le |P| = 2n + 3$ (which by parity implies $2|E_T| \le 2n + 2$), forcing $|E_T| = n + 1$ (leaving exactly one socket of $P$ unwired) and forcing every board in $B$ to have in-degree exactly $1$ in $\hat{G}(E_T)$. Since $p^*_1, p^*_2$ carry the intra-board loop wire $\{p^*_1, p^*_2\}$ (supplying $b^*$'s unique incoming wire) and have no edges outside $\{p^*_1, p^*_2\}$, energy exits $b^*$ solely through a single outgoing wire from $p^*_3$ to some node board $b_r$ ($r \in R$). Each of the $n$ size-$2$ node boards has total degree $\le 2$ in $\hat{G}(E_T)$ and in-degree exactly $1$, hence out-degree at most $1$; because every node board must be reachable from $b^*$ in $\hat{G}(E_T)$, the remaining $n - 1$ wires between node boards must form a single simple directed Hamiltonian path of $G$ starting at $r$ (leaving the second socket of the terminal node board unwired). Hence $R \neq \emptyset$, $G$ is connected, and (when $n \ge 2$) $r$ satisfies Lemma 4.1.

**Completeness ($\Leftarrow$):** Conversely, suppose $r \in R$, $G$ is connected, and (when $n \ge 2$) $r$ satisfies Lemma 4.1, giving a Hamiltonian path $(v_0, v_1, \dots, v_{n-1})$ of $G$ with $v_0 = r$. Activate $b^*$ via $s \to p^*_3$, $p^*_1 \to p^*_2$, $\overline{s \to p^*_3}$, and since $r \in R$, connect $p^*_3$ to a connectable socket $q_0 \in b_r = \{x_r - \varepsilon, x_r + \varepsilon\}$ (this already wins in $4$ moves when $n = 1$), leaving the other socket $q'_0 \in b_r \setminus \{q_0\}$ free. For $k = 0, 1, \dots, n - 2$ inductively, suppose $b_{v_k}$ is energized with free socket $q'_k = x_{v_k} + \sigma \varepsilon$ ($\sigma \in \{-1, +1\}$). Because $\{v_k, v_{k+1}\} \in E(G)$, we have $|x_{v_k} - x_{v_{k+1}}| \le d$. Crucially, even at the tight boundary $|x_{v_k} - x_{v_{k+1}}| = d$ (where one diagonal pair $(x_{v_k} - \varepsilon, x_{v_{k+1}} + \varepsilon)$ has distance $d + 2\varepsilon > d$ and is not connectable), the **parallel** socket pairs $(x_{v_k} - \varepsilon, x_{v_{k+1}} - \varepsilon)$ and $(x_{v_k} + \varepsilon, x_{v_{k+1}} + \varepsilon)$ both have distance $|x_{v_k} - x_{v_{k+1}}| \le d$ and are therefore always connectable. Connecting $(x_{v_k} + \sigma \varepsilon,\, x_{v_{k+1}} + \sigma \varepsilon)$ energizes $b_{v_{k+1}}$ and leaves its opposite socket $q'_{k+1} = x_{v_{k+1}} - \sigma \varepsilon$ free, completing the induction and winning monotonically in $n + 3$ moves.

For the algorithm, after sorting $x_0 \le \dots \le x_{n-1}$ in $O(n \log n)$ time, checking connectivity ($\forall i < n - 1,\, x_{i+1} - x_i \le d$) and precomputing prefix/suffix boolean arrays of $x_{i+2} - x_i \le d$ ($0 \le i \le n - 3$) tests every $r \in R$ in $O(1)$ time each (with $r \in \{0, n - 1\}$ immediate), giving total time $O(n \log n)$.

(2) By `Lemma 8` and the isolation of $\{p^*_1, p^*_2\}$ and $p^*_3$, $\{p^*_1, p^*_2\}$ is the unique charged loop, and energy exits $b^*$ solely through $x_0 \in c_{\mathrm{start}}$ along a single simple directed path covering every board in $B \setminus \{b^*\}$. A size-$1$ board has out-degree $0$ and can only be the unique endpoint of this path, so $|B_1| \ge 2$ is impossible.
- If $B_1 = \{\{y_0\}\}$, a winning directed path starts with a wire from $x_0 \in c_{\mathrm{start}}$, alternates size-$2$ boards (edges of $H$) and intra-clique wires inside vertices of $H$, visits every edge of $H$ once, and finishes with an intra-clique wire in $c_{\mathrm{end}}$ into $y_0$; because every $C_j$ is a clique and successive boards along a trail are distinct (so their sockets in $C_j$ are distinct and hence connectable, even for self-loops of $H$), such a path exists iff $H$ has an Eulerian trail from $c_{\mathrm{start}}$ to $c_{\mathrm{end}}$ covering all edges of $H$.
- If $B_1 = \emptyset$ and $E(H) = \emptyset$, $B = \{b^*\}$ wins directly via $s \to p^*_3$, $p^*_1 \to p^*_2$, disconnect $s$. If $B_1 = \emptyset$ and $|E(H)| = m \ge 1$, the path starts with a wire from $x_0$ into the first board $e_1$, traverses all $m$ edges of $H$ in an Eulerian trail starting at $c_{\mathrm{start}}$, and stops at the second socket of the last board $e_m$ (which is already energized via $e_m$'s first socket and requires no outgoing wire); again, because each $C_j$ is a clique, this exists iff all edges of $H$ lie in the connected component of $c_{\mathrm{start}}$ and $H$ admits an Eulerian trail starting at $c_{\mathrm{start}}$.

Checking connectivity and degree parities of $H$ takes $O(|P|)$ time. $\square$

---

## 5. Temporary Batteries Already Occur in $\mathbb{R}^1$ (Proposition 3)

In `arXiv:2611.24918v2`, `Proposition 26` (`prop:battery`, L964–1000) shows that temporary batteries (charged loops that must later be broken) are unavoidable in general Infinite Energy, presenting a $7$-socket, $1$-source graph $M_{\mathrm{bat}}$ with edges $\{xp, xz, pq, pt, yr, qr, zs, rs\}$. That specific graph is **not** $1$-realizable (not a unit interval graph): it contains induced claws $K_{1,3}$ centered at $p$ (neighbors $\{q, t, x\}$) and $r$ (neighbors $\{q, s, y\}$) as well as the induced $6$-cycle $p - q - r - s - z - x - p$. Nevertheless, temporary batteries are **already unavoidable in $\mathbb{R}^1$**, even at maximum degree $2$ and bandwidth $1$:

### Proposition 3 (Unavoidable Temporary Battery in $\mathbb{R}^1$)
Consider the $7$-socket, $1$-source instance $\mathcal{I}_{\mathrm{bat}}^{\mathbb{R}^1} = (P, \{s\}, B, M)$ with boards $B = \bigl\{\{t\},\, \{p, q, r\},\, \{x, y, z\}\bigr\}$, distinct integer coordinates in $\mathbb{R}^1$
$$
\varphi(t) = 0, \quad \varphi(p) = 1, \quad \varphi(q) = 2, \qquad \varphi(s) = 10, \quad \varphi(r) = 11, \quad \varphi(y) = 12, \qquad \varphi(x) = 20, \quad \varphi(z) = 21,
$$
and uniform wire threshold $d = 1$. Its connectability graph is the disjoint union of three paths $M = P_3(t, p, q) \sqcup P_3(s, r, y) \sqcup K_2(x, z)$ (edges $\{tp, pq, sr, ry, xz\}$). Then:
1. $\mathcal{I}_{\mathrm{bat}}^{\mathbb{R}^1}$ is winnable in $9$ moves (and recharge-free);
2. $\mathcal{I}_{\mathrm{bat}}^{\mathbb{R}^1}$ admits **no monotone winning play**.

**Proof.**
(1) The following $9$-move play wins under the exact Appendix A recurrence (`main.tex` L909–916), where $\overline{u \to v}$ denotes disconnecting $(u, v)$:

| Step $t$ | Move $m_t$ | $\mathrm{sus}_t$ | $\mathrm{en}_t$ |
|---|---|---|---|
| $1$ | $s \to r$ | $\emptyset$ | $\{p, q, r, s\}$ |
| $2$ | $p \to q$ | $\{p, q, r\}$ | $\{p, q, r, s\}$ |
| $3$ | $\overline{s \to r}$ | $\{p, q, r\}$ | $\{p, q, r, s\}$ |
| $4$ | $r \to y$ | $\{p, q, r\}$ | $\{p, q, r, s, x, y, z\}$ |
| $5$ | $x \to z$ | $\{p, q, r, x, y, z\}$ | $\{p, q, r, s, x, y, z\}$ |
| $6$ | $\overline{r \to y}$ | $\{p, q, r, x, y, z\}$ | $\{p, q, r, s, x, y, z\}$ |
| $7$ | $\overline{p \to q}$ | $\{x, y, z\}$ | $\{s, x, y, z\}$ |
| $8$ | $p \to t$ | $\{x, y, z\}$ | $\{s, x, y, z\}$ |
| $9$ | $y \to r$ | $\{x, y, z\}$ | $\{p, q, r, s, t, x, y, z\}$ |

At $t = 9$, the final wiring $E_9 = \{x \to z,\, y \to r,\, p \to t\}$ contains no source wire and energizes all three boards.

(2) Because $M = P_3(t, p, q) \sqcup P_3(s, r, y) \sqcup K_2(x, z)$ has only one plug-wire edge (`r-y`) between $\{p, q, r\}$ and $\{x, y, z\}$ and one (`p-t`) into $\{t\}$, the **only** possible alternating plug-wire loops in the entire instance are the two single-board $2$-cycles $\{p, q\}$ (on $\{p, q, r\}$) and $\{x, z\}$ (on $\{x, y, z\}$). In any winning final configuration $E_T$, the singleton board $\{t\}$ must receive its sole possible wire $(p, t)$, so socket $p$ cannot carry the wire $\{p, q\}$. Therefore, in $E_T$, the loop $\{x, z\}$ must be charged (since no other loop avoids $p$).

Consider the first step $t^*$ at which $\{x, z\}$ becomes charged (entering $\mathrm{sus}_{t^*}$). Because $\{x, z\}$ is the sole plug-wire loop on $\{x, y, z\}$ (and no charged loop crosses between boards), at step $t^*$ a directed cycle on $\{x, y, z\}$ using a wire between $x$ and $z$ has all its vertices in $\mathrm{en}_{t^* - 1}$; in particular, $x, z \in \mathrm{en}_{t^* - 1}$ (so $t^* - 1 \ge 1$). By choice of $t^*$, $\{x, y, z\} \cap \mathrm{sus}_{t^* - 1} = \emptyset$, and $s \notin \{x, y, z\}$. Since $\mathrm{en}_{t^* - 1}$ is the set of vertices reachable from $\{s\} \cup \mathrm{sus}_{t^* - 1}$ in $G'(E_{t^* - 1})$, a directed path from $\{s\} \cup \mathrm{sus}_{t^* - 1}$ must enter board $\{x, y, z\}$ at step $t^* - 1$ through a wire in $E_{t^* - 1}$ from $(P \cup \{s\}) \setminus \{x, y, z\}$. Because $N_M(\{x, y, z\}) \setminus \{x, y, z\} = \{r\}$ and $N_M(r) \cap \{x, y, z\} = \{y\}$, this forces $(r, y) \in E_{t^* - 1}$. Since $r$ carries $(r, y)$ at step $t^* - 1$, $r$ cannot simultaneously carry $(s, r)$, and since $N_M(s) = \{r\}$, $s$ has out-degree $0$ in $G'(E_{t^* - 1})$ and cannot reach $\{p, q, r\}$ or $\{x, y, z\}$ at step $t^* - 1$. Because $\{x, y, z\} \cap \mathrm{sus}_{t^* - 1} = \emptyset$ and the only other possible charged loop is $\{p, q\}$ on $\{p, q, r\}$, $\{p, q, r\}$ must already be charged at step $t^* - 1$, i.e., $\{p, q, r\} = \mathrm{sus}_{t^* - 1}$ (via a wire between $p$ and $q$). Consequently, $\{p, q\} \subseteq \mathrm{sus}_{t^* - 1}$ in **every** winning play. A monotone play ($\mathrm{sus}_0 \subseteq \mathrm{sus}_1 \subseteq \dots \subseteq \mathrm{sus}_T$) can never break $\{p, q\}$, leaving $p$ permanently occupied and preventing $(p, t)$ from ever being connected. Hence no monotone play wins. $\square$

---

## 6. Exact Mechanical Verification (`verify.py`)

`targets/tiwari-2611.24918-r1/verify.py` uses **strictly exact integer and rational arithmetic** (`int` and `fractions.Fraction`, audited via Python `ast` to guarantee zero float literals, zero `float()` calls, and zero `/` divisions, compatible with Python 3.9+ and `.venv/bin/python`) to verify every component across $6$ suites:
1. **Suite 1 (Band-2 Switch Chain Lemma 2.1):** Verifies exact integer embeddings ($d = 2$) and equivalent half-integer embeddings ($d = 1$) of $P_{6k+4}^2$ for $k = 0, 1, 2, 3$ ($n = 4, 10, 16, 22$), exhaustively enumerates all $2, 8, 34, 144$ perfect matchings, and certifies exact zero cross-switch paths and exact bijection with the $2, 3, 5, 8$ $\mathsf{NAND}$-chain states.
2. **Suite 2 (Two-Port Gadgets — Lemma 2.2):** Exhaustively verifies all $4$ states of $\mathsf{NEQ}$ and all $8$ states of $\mathsf{1\text{-}IN\text{-}3}$, checking both the unique spanning path between $(\mathrm{in}, \mathrm{out})$ on passing states and the exact path-length plus isolated-cycle vertex-set witnesses on every failing state.
3. **Suite 3 (End-to-End `3-SAT` $\to$ $\mathbb{R}^1$ Compiler & Exact Appendix A Simulator — Theorem 1):** Compiles $5$ diverse `3-SAT` formulas (including single-polarity $d_v^- = 0$ variables, unique-solution SAT, multi-solution SAT, and $2$ UNSAT formulas) into strictly distinct integer coordinates with $d = 2$ (and checks scaled $d = 1$ equivalence), verifies exact $|P| - 1 = 2|B|$ zero-slack counts and full coordinate-derived matrix $M$, simulates every SAT monotone winning play step-by-step under the exact Appendix A $(\mathrm{en}_t, \mathrm{sus}_t)$ recurrence, and exhaustively certifies $0$ wins on UNSAT (both across all $125{,}000$ valid cluster states of $(x_1 \lor x_1 \lor x_1) \land (\neg x_1 \lor \neg x_1 \lor \neg x_1)$ and via raw backtracking directly on the coordinate-derived adjacency matrix $M$).
4. **Suite 4 (Anchored Hamiltonian Path on Unit Interval Graphs — Lemma 4.1 & Theorem 2(a)):** Exhaustively checks all $4{,}706$ `(graph, start)` pairs across every connected unit interval graph on $n = 2, \dots, 8$ vertices against exact bitmask-DP, and verifies the explicit constructed Hamiltonian path on every YES pair.
5. **Suite 5 (Disjoint-Clique Linear-Time Characterization — Theorem 2(b)):** Checks $400$ deterministic pseudo-random disjoint-clique instances against exact backtracking path search (`0` mismatches), constructs distinct-integer $\mathbb{R}^1$ realizations and simulates monotone winning plays under exact Appendix A dynamics (`simulate_play`) across all Theorem 2(b) regimes (empty $H$, $|B_1|=0$ circuits/open trails with self-loops, $|B_1|=1$ with $c_{\mathrm{end}} = c_{\mathrm{start}}$ and $c_{\mathrm{end}} \neq c_{\mathrm{start}}$, plus $25$ random YES instances), and certifies non-winnability via exhaustive Appendix A BFS on $5$ representative NO instances covering every failure mode.
6. **Suite 6 ($7$-Socket $\mathbb{R}^1$ Temporary Battery — Proposition 3):** Verifies integer realization $\{0, 1, 2, 10, 11, 12, 20, 21\}$ ($d = 1$), simulates both the Section 5 $9$-move play (checking its exact step-by-step $(\mathrm{sus}_t, \mathrm{en}_t)$ table) and the $9$-move pre-wired-$(x, z)$ play under exact Appendix A dynamics, runs exhaustive state-space BFS over all legal plays (certifying exact $9$-move win) and exhaustive monotone state-space BFS (`0` wins across all $100$ reachable monotone states), and certifies both induced claws (centered at $p$ and centered at $r$) and the induced $C_6$ showing `Proposition 26` (`prop:battery`) is not $1$-realizable.

Execution of `python3 -u targets/tiwari-2611.24918-r1/verify.py` (and `.venv/bin/python -u`) exits `0` and prints `PASS`. $\square$
