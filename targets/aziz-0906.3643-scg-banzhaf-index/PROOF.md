# Exact $\mathrm{FP}^{\#\mathrm{P}}$-Completeness of `SCG-BANZHAF-INDEX` on Simple, Bipartite, Planar Graphs (`arXiv:0906.3643v1`)

- **Source paper:** Haris Aziz, Oded Lachish, Mike Paterson, and Rahul Savani, *"Spanning connectivity games"*, `arXiv:0906.3643v1 [cs.GT, cs.CC]` (19 Jun 2009; *AAIM 2009*, LNCS 5564, `doi:10.1007/978-3-642-02158-9_7`, *"Power Indices in Spanning Connectivity Games"*).
- **Age:** **17.5 yr** (from Jun 2009).
- **Exact open problem settled (Section 4 p. 4, Conclusion p. 14, Table 1 p. 15):**
  Table 1 (p. 15) lists:
  - `SCG-BANZHAF-VALUE` | Simple, bipartite, planar graph | `#P-complete`
  - **`SCG-BANZHAF-INDEX` | Simple graph | `?`**
  (On p. 4, the authors remark: *"Since the denominator of the Shapley-Shubik index is fixed, computing the Shapley-Shubik index and Shapley-Shubik value have the same complexity. This is not necessarily true for the Banzhaf index and Banzhaf value."*)
- **Result proved here:** `SCG-BANZHAF-INDEX` is **$\mathrm{FP}^{\#\mathrm{P}}$-complete** under polynomial-time Turing (Cook) reductions — hence **$\#\mathrm{P}$-hard** (and $\mathrm{NP}$-hard) — even when restricted to **simple, bipartite, planar connected graphs** (and likewise for general multigraphs). The proof is a self-contained telescoping self-reduction along a spanning tree that cancels the unknown normalization denominator $D(H_i) = \sum_{e \in E(H_i)} \eta_e(H_i)$ at every step using a single pendant bridge.

---

## 1. Preliminaries

Following `arXiv:0906.3643v1` Section 3 (pp. 3–5):

- Let $G = (V, E, s)$ be a connected undirected unweighted multigraph with $|V| = n$, underlying edge set $E$, multiplicities $s(e) \ge 1$, and total edge count $M = \sum_{e \in E} s(e)$ (for a simple graph, $s \equiv 1$ and $M = m = |E|$). Write $\mathcal{E}(G)$ for the $M$-element set of edges.
- The *spanning connectivity game* (SCG) associated with $G$ is the simple game $(\mathcal{E}(G), v_G)$ where for $S \subseteq \mathcal{E}(G)$,
  $$v_G(S) = 1 \iff (V, S) \text{ is connected (i.e., contains a spanning tree of } G\text{)}.$$
  Let $W(G) := \{S \subseteq \mathcal{E}(G) : v_G(S) = 1\}$ be the set of connected spanning subgraphs of $G$, and write `#CSS(G)` for $|W(G)|$.
- An edge $e \in \mathcal{E}(G)$ is *critical* in $S \subseteq \mathcal{E}(G)$ if $e \in S$, $v_G(S) = 1$, and $v_G(S \setminus \{e\}) = 0$. The *Banzhaf value* of $e$ is $\eta_e(G) := |\{S \subseteq \mathcal{E}(G) : e \text{ is critical in } S\}|$, the total swing count is
  $$D(G) := \sum_{e \in \mathcal{E}(G)} \eta_e(G),$$
  and the *(normalized) Banzhaf index* of $e$ is the exact rational
  $$\beta_e(G) := \frac{\eta_e(G)}{D(G)}.$$
  Whenever $G$ is connected and $n \ge 2$, we have $v_G(\emptyset) = 0$ and $v_G(\mathcal{E}(G)) = 1$, so along any chain $\emptyset = S_0 \subset S_1 \subset \cdots \subset S_M = \mathcal{E}(G)$ at least one edge is critical; hence $D(G) \ge 1$ and every $\beta_e(G)$ is well-defined. (If $n = 1$, $\mathcal{E}(G) = \emptyset$ and the output is empty.)
- The problem **`SCG-BANZHAF-INDEX`** takes a connected graph (resp. multigraph) $G$ and outputs the exact reduced rationals $(\beta_e(G))_{e \in \mathcal{E}(G)}$.
- Let **`#CSS`** be the counting problem: given a simple, bipartite, planar graph $G = (V, E)$, output $|W(G)|$, the total number of connected spanning subgraphs of $G$. As used in `arXiv:0906.3643v1` Proposition 4.2 (citing `[10]`, R. A. Bailey ed., *Surveys in Combinatorics*, CUP 1997, p. 305), `#CSS` is $\#\mathrm{P}$-complete even for simple, bipartite, planar graphs.

*(Convention note:)* As in `0906.3643v1` and `0809.0519v1`, reductions for $\#\mathrm{P}$-hardness are polynomial-time Turing (Cook) reductions. Since `SCG-BANZHAF-INDEX` outputs rational numbers, its exact complexity class is $\mathrm{FP}^{\#\mathrm{P}}$-complete (which implies $\#\mathrm{P}$-hardness and $\mathrm{NP}$-hardness).

---

## 2. Membership in $\mathrm{FP}^{\#\mathrm{P}}$ and Pendant-Bridge Identity

**Lemma 1 ($\mathrm{FP}^{\#\mathrm{P}}$ membership).** `SCG-BANZHAF-INDEX` belongs to $\mathrm{FP}^{\#\mathrm{P}}$ (both on simple graphs and on multigraphs).

*Proof.* Given a connected multigraph $G$ with $n$ vertices and $M$ edges (for $n = 1$ output the empty tuple; otherwise $M \ge n - 1 \ge 1$):
- For any edge $e \in \mathcal{E}(G)$ and subset $S \subseteq \mathcal{E}(G)$, deciding whether $e \in S$, $(V, S)$ is connected, and $(V, S \setminus \{e\})$ is disconnected takes $O(n + M)$ deterministic time via BFS. Hence the counting function $(G, e) \mapsto \eta_e(G)$ lies in $\#\mathrm{P}$.
- Likewise, $(G) \mapsto D(G) = \sum_{e \in \mathcal{E}(G)} \eta_e(G)$ lies in $\#\mathrm{P}$ (nondeterministically guess $(e, S)$ with $e \in S \subseteq \mathcal{E}(G)$ and accept iff $e$ is critical in $S$).

Since $0 \le \eta_e(G) \le 2^{M-1}$ and $1 \le D(G) \le M \cdot 2^{M-1}$, all oracle outputs have $O(M + \log M)$ bits. Querying the $\#\mathrm{P}$ oracle $M + 1$ times and reducing each fraction $\eta_e(G) / D(G)$ via Euclid's algorithm takes polynomial time. $\square$

**Lemma 2 (Pendant-bridge swing identity).** Let $G = (V, E)$ be a connected simple graph with $n = |V| \ge 2$, let $f \in E$ be a non-bridge edge of $G$ (so $G \setminus f := (V, E \setminus \{f\})$ is connected), choose any vertex $v_0 \in V$ and a fresh vertex $u \notin V$, set $e := \{v_0, u\}$, and form
$$H := (V \cup \{u\},\; E \cup \{e\}).$$
Then:
1. $H$ is a connected simple graph; moreover, if $G$ is bipartite (resp. planar), then $H$ is also bipartite (resp. planar).
2. $\eta_e(H) = |W(G)| \ge 1$ and $\eta_f(H) = |W(G)| - 2\,|W(G \setminus f)|$.
3. Consequently, $D(H) \ge 1$, $\beta_e(H) - \beta_f(H) > 0$, and
   $$|W(G)| = |W(G \setminus f)| \cdot \frac{2\,\beta_e(H)}{\beta_e(H) - \beta_f(H)}.$$

*Proof.*
1. Adding a degree-$1$ vertex $u$ attached to $v_0 \in V$ introduces no loops or parallel edges and preserves connectivity. If $(L, R)$ is a bipartition of $G$ with $v_0 \in L$, then $(L, R \cup \{u\})$ is a bipartition of $H$. If $G$ has a planar embedding, placing $u$ inside any face incident to $v_0$ and drawing $\{v_0, u\}$ inside that face yields a planar embedding of $H$.

2. A subset $S \subseteq E \cup \{e\}$ connects $V \cup \{u\}$ if and only if $e \in S$ and $S \setminus \{e\}$ connects $V$ (i.e., $S \setminus \{e\} \in W(G)$), because $e$ is the unique edge incident to $u$.
   - **Edge $e$:** For any $S \subseteq E \cup \{e\}$, $v_H(S \setminus \{e\}) = 0$ (as $u$ is isolated), so $e$ is critical in $S$ iff $e \in S$ and $S \setminus \{e\} \in W(G)$. Hence $\eta_e(H) = |W(G)| \ge 1$ (since $G$ is connected, $E \in W(G)$).
   - **Edge $f$:** By the characterization above, $f$ is critical in $S \subseteq E \cup \{e\}$ iff $e \in S$, $f \in S$, $S' := S \setminus \{e\} \in W(G)$, and $S' \setminus \{f\} \notin W(G)$. Partition $W(G)$ into
     $$W_0 := \{S' \in W(G) : f \notin S'\} = W(G \setminus f), \qquad W_1 := \{S' \in W(G) : f \in S'\}.$$
     Then $|W_1| = |W(G)| - |W_0|$. Further partition $W_1$ into
     $$W_{1,+} := \{S' \in W_1 : S' \setminus \{f\} \in W(G)\}, \qquad W_{1,-} := \{S' \in W_1 : S' \setminus \{f\} \notin W(G)\}.$$
     The map $S' \mapsto S' \setminus \{f\}$ is a bijection from $W_{1,+}$ onto $W_0$ (with inverse $T \mapsto T \cup \{f\}$, since adding $f$ preserves connectivity). Thus $|W_{1,+}| = |W_0|$, and therefore
     $$\eta_f(H) = |W_{1,-}| = |W_1| - |W_{1,+}| = |W(G)| - 2\,|W_0| = |W(G)| - 2\,|W(G \setminus f)|.$$

3. Since $H$ is connected with $n + 1 \ge 3$ vertices, $D(H) \ge \eta_e(H) = |W(G)| \ge 1$. Subtracting the two identities in (2) gives
   $$D(H) \cdot \big(\beta_e(H) - \beta_f(H)\big) = \eta_e(H) - \eta_f(H) = 2\,|W(G \setminus f)| \ge 2 > 0,$$
   because $G \setminus f$ is connected and therefore $|W(G \setminus f)| \ge 1$. Hence $\beta_e(H) - \beta_f(H) > 0$, and
   $$\frac{2\,\beta_e(H)}{\beta_e(H) - \beta_f(H)} = \frac{2\,\eta_e(H)}{\eta_e(H) - \eta_f(H)} = \frac{2\,|W(G)|}{2\,|W(G \setminus f)|} = \frac{|W(G)|}{|W(G \setminus f)|}.$$
   Multiplying both sides by $|W(G \setminus f)|$ gives the claimed identity. $\square$

---

## 3. Main Theorem

**Theorem 1 (`SCG-BANZHAF-INDEX` is $\mathrm{FP}^{\#\mathrm{P}}$-complete).** `SCG-BANZHAF-INDEX` is $\mathrm{FP}^{\#\mathrm{P}}$-complete under polynomial-time Turing reductions (in particular, $\#\mathrm{P}$-hard and $\mathrm{NP}$-hard), even when restricted to simple, bipartite, planar connected graphs (and hence also for general simple graphs and multigraphs).

*Proof.* Membership in $\mathrm{FP}^{\#\mathrm{P}}$ is Lemma 1. Since `#CSS` is $\#\mathrm{P}$-complete even on simple, bipartite, planar graphs (`arXiv:0906.3643v1` Proposition 4.2), it suffices to give a polynomial-time Turing reduction from `#CSS` on simple, bipartite, planar graphs to `SCG-BANZHAF-INDEX` on simple, bipartite, planar connected graphs.

Given a simple, bipartite, planar graph $G = (V, E)$ with $n = |V|$ and $m = |E|$:
1. If $n \le 1$, return $1$.
2. Test connectivity of $G$ via BFS in $O(n + m)$ time. If $G$ is disconnected, return $0$.
3. Otherwise $G$ is connected with $n \ge 2$ and $m \ge n - 1 \ge 1$. Compute a spanning tree $T = (V, E_T)$ of $G$ via BFS in $O(n + m)$ time, and list the $r := m - (n - 1) \ge 0$ non-tree edges $f_1, \dots, f_r \in E \setminus E_T$.
4. For each $i \in \{0, 1, \dots, r\}$, define the spanning subgraph
   $$G_i := \big(V,\; E \setminus \{f_1, \dots, f_i\}\big),$$
   so $G_0 = G$, $G_r = T$, and $G_i = G_{i-1} \setminus f_i$ for every $1 \le i \le r$. Since every $G_i$ contains the spanning tree $T$, every $G_i$ is connected (in particular, $f_i$ is a non-bridge edge of $G_{i-1}$). Since every $G_i$ is a subgraph of $G$, every $G_i$ is simple, bipartite, and planar.
5. Set $W_r := 1$. (Correct, since $G_r = T$ is a tree, so its unique connected spanning subgraph is $E_T$ itself, giving $|W(G_r)| = 1$.)
6. For $i = r, r - 1, \dots, 1$:
   - Fix any $v_0 \in V$ and a fresh vertex $u \notin V$, set $e_i := \{v_0, u\}$, and form $H_i := (V \cup \{u\}, E(G_{i-1}) \cup \{e_i\})$. By Lemma 2(1), $H_i$ is a connected, simple, bipartite, planar graph (with $n + 1$ vertices and $m - i + 2 \le m + 1$ edges).
   - Query the `SCG-BANZHAF-INDEX` oracle on $H_i$ to obtain the exact rationals $\beta_{e_i}(H_i) = p_e / q_e$ and $\beta_{f_i}(H_i) = p_f / q_f$ (with $p_e, q_e, q_f \in \mathbb{Z}_{>0}$ or $p_f = 0$, polynomial bit-length; note only these two entries of the output vector are used).
   - By Lemma 2(3), $p_e q_f - p_f q_e > 0$ and
     $$W_{i-1} := W_i \cdot \frac{2\,p_e q_f}{p_e q_f - p_f q_e} = |W(G_{i-1})|.$$
     (Exact integer division with zero remainder.)
7. Return $W_0 = |W(G_0)| = |W(G)|$.

*Correctness.* By backward induction on $i = r, r - 1, \dots, 0$, using $|W(G_r)| = |W(T)| = 1$ and Lemma 2(3), we have $W_i = |W(G_i)|$ at every step, so $W_0 = |W(G)|$.

*Polynomial time.* The algorithm makes $r = m - n + 1 \le m$ oracle queries, each on a graph of size at most $(n + 1, m + 1)$. At every step, $1 \le W_i = |W(G_i)| \le 2^m$ fits in $m + 1$ bits, and $p_e, q_e, p_f, q_f$ have bit-length polynomial in $m$ (for canonical reduced rationals, $q_e, q_f \le D(H_i) \le (m + 1) 2^{m + 1}$). Therefore each multiplication and exact division runs in polynomial time, and the entire reduction runs in time polynomial in $n + m$.

Since `#CSS` is $\#\mathrm{P}$-complete on simple, bipartite, planar graphs, every function in $\mathrm{FP}^{\#\mathrm{P}}$ can replace each $\#\mathrm{P}$ oracle call with a polynomial-time Turing reduction to `#CSS` and then by the above reduction to `SCG-BANZHAF-INDEX`. Hence `SCG-BANZHAF-INDEX` is $\mathrm{FP}^{\#\mathrm{P}}$-complete (and in particular $\#\mathrm{P}$-hard and $\mathrm{NP}$-hard) even on simple, bipartite, planar connected graphs. $\square$

*(Remarks.)*
1. The same reduction works verbatim for the unnormalized Penrose–Banzhaf index $\beta'_e(H) = \eta_e(H) / 2^{|E(H)| - 1}$, in fact requiring only a single query: $|W(G)| = 2^{|E(G)|} \beta'_{e_1}(H_1)$.
2. Notice the reduction does not need a single-edge oracle to fail either — in fact, `SCG-BANZHAF-INDEX` as defined in `0906.3643v1` outputs $(\beta_e)_{e \in E}$ for all edges, and we only read two entries $(\beta_{e_i}, \beta_{f_i})$ per query.
3. This leaves only `SCG-SS` on multigraphs with bounded treewidth open in `arXiv:0906.3643v1` Table 1 (p. 15).

---

## 4. Updated Table 1 Row (`arXiv:0906.3643v1`, p. 15)

| Problem | Input | Previous (`0906.3643v1`) | New (this proof) |
|---|---|---|---|
| `SCG-BANZHAF-INDEX` | Simple (even bipartite, planar) graph | `?` | **$\mathrm{FP}^{\#\mathrm{P}}$-complete** ($\#\mathrm{P}$-hard, $\mathrm{NP}$-hard) — **Theorem 1** |

---

## 5. Verification Summary

`verify.py` is pure-integer, zero-float, zero-division, zero-mod, zero-bitwise, imports only `{'ast', 'sys'}`, and performs:
1. Self-AST audit (`AST_AUDIT_OK`).
2. Exhaustive verification of Lemma 2 and Theorem 1 (spanning-tree construction, preservation of simplicity/connectivity/bipartiteness, exact identities $\eta_{e_i}(H_i) = |W(G_{i-1})|$ and $\eta_{f_i}(H_i) = |W(G_{i-1})| - 2|W(G_i)|$, positivity $p_e q_f - p_f q_e > 0$, exact cross-multiplied integer recurrence for both unreduced and subtraction-gcd-reduced exact rationals, and exact telescoping recovery of $|W(G)|$) across:
   - **ALL** $1$ labeled connected simple graph on $n = 2$, **ALL** $4$ labeled connected simple graphs on $n = 3$, and **ALL** $38$ labeled connected simple graphs on $n = 4$ ($43$ total, checking every edge-deletion step);
   - $14$ structured graphs on $n = 1..8$ including a single vertex, $2$ disconnected graphs ($0$), trees ($P_3, K_{1,3}$), bipartite planar graphs ($C_4, C_6, K_{2,3}, 2\times 3$ grid, $2\times 4$ grid), non-planar bipartite ($K_{3,3}$), and non-bipartite ($K_3$-barbell, wheel $W_4$, $K_5$).
