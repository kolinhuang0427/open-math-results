# Proof: Variable-Ordering Dependence of $\mathrm{NEXP}$-Completeness for OBDD-Encoded Graphs

We settle the open question of Feigenbaum, Kannan, Vardi, and Viswanathan (*Chicago Journal of Theoretical Computer Science* **1999**, Article 5, Section 8, p. 21) in both directions:

1. **Theorem 1 (Unconditional Refutation / Collapse Regime):** Veith's [Vei98] lifting theorem — that every problem complete for $\mathrm{NP}$ via Immerman's quantifier-free reductions becomes $\mathrm{NEXP}$-complete when graphs are encoded by OBDDs with a fixed variable ordering — **fails** for the canonical block ordering $\pi_m^{\mathrm{blk}} = (u_1, \dots, u_m, v_1, \dots, v_m)$ and more generally for every variable-ordering family of asymmetric skew $(a(m), b(m)) = (O(\log m), O(1))$. Under every such ordering, **Independent Set**, **Clique**, **Vertex Cover**, **Dominating Set**, and **$k$-Colorability** ($k \ge 3$) lie in $\mathrm{NP}$ (hence are unconditionally **not** $\mathrm{NEXP}$-complete, since $\mathrm{NP} \subsetneq \mathrm{NEXP}$). Moreover, directed **GAP** collapses from $\mathrm{PSPACE}$-complete to $\mathrm{NL} \subseteq \mathrm{P}$ under $\pi_m^{\mathrm{blk}}$.
2. **Theorem 2 (Positive Regime for Distinct Interleaved Orderings):** For every polynomial-time computable ordering family $\pi = (\pi_m)_{m \ge 1}$ admitting $k(m) \ge \lfloor m^\epsilon \rfloor$ ($\epsilon > 0$ constant) monotonically separated matched variable pairs — including LSB-first alternating, swapped alternating, arbitrarily flipped alternating, $1$-bit-shifted, and half-interleaved orderings — **Independent Set** for OBDD-represented graphs remains $\mathrm{NEXP}$-complete (with at most $3\times$ flip blowup and $O(m)$ guard-chain padding overhead).

---

## Definitions and Conventions

For $m \ge 1$, let $U = \{u_1, \dots, u_m\}$ and $V = \{v_1, \dots, v_m\}$ be disjoint sets of Boolean variables encoding the first and second vertex of a graph on $V_G = \{0, 1\}^m$. A *variable ordering family* is a sequence $\pi = (\pi_m)_{m \ge 1}$ where $\pi_m$ is a total order on $U \cup V$.

An OBDD $O$ over $(U \cup V, \pi_m)$ of size $s$ (number of internal nodes, Definition 4, p. 4) has node set $N(O) = I(O) \sqcup \{\mathbf{0}, \mathbf{1}\}$ with $|N(O)| = s + 2$. For an undirected graph $G = (V_G, E_G)$, $O$ represents a symmetric Boolean function $\mathrm{adj}(u, v) = \mathrm{adj}(v, u)$ on $V_G \times V_G$, where edge $\{u, v\}$ ($u \neq v$) exists iff $\mathrm{adj}(u, v) = 1$. (Our Theorem 1 handles both strictly loopless graphs with $\mathrm{adj}(u, u) = 0$ and the slightly weaker convention where $\mathrm{adj}(u, v) = \mathrm{adj}(v, u)$ holds for all $u \neq v$ while $\mathrm{adj}(u, u)$ is ignored.)

For a total order $\pi_m$ on $U \cup V$, a **cut** is a partition $U \cup V = P \sqcup Q$ where $P$ is a prefix and $Q$ is the complementary suffix under $\pi_m$ (so every variable in $P$ precedes every variable in $Q$). We say $\pi_m$ has **skew at most $(a, b)$** if there exists a cut $(P, Q)$ such that either
$$|Q \cap U| \le a \quad\text{and}\quad |P \cap V| \le b, \qquad\text{or}\qquad |Q \cap V| \le a \quad\text{and}\quad |P \cap U| \le b.$$
(The second case reduces identically to the first by swapping $U$ and $V$, since $\mathrm{adj}$ is symmetric.)

Examples with $a = O(\log m)$ and $b = O(1)$:
- Block ordering $\pi_m^{\mathrm{blk}} = (u_1, \dots, u_m, v_1, \dots, v_m)$: take $P = U, Q = V$, giving $(a, b) = (0, 0)$.
- Reversed block ordering $(v_1, \dots, v_m, u_1, \dots, u_m)$: take $P = V, Q = U$, giving $(a, b) = (0, 0)$.
- Constant-prefix interleaved $(u_1, v_1, \dots, u_c, v_c, u_{c+1}, \dots, u_m, v_{c+1}, \dots, v_m)$ ($c = O(1)$): take $P = \{u_1, \dots, u_m, v_1, \dots, v_c\}$, giving $(a, b) = (0, c)$.
- Ordering with $c \lfloor \log_2 m \rfloor$ misplaced $U$-bits at the end, $(u_1, \dots, u_{m - \ell}, v_1, \dots, v_m, u_{m - \ell + 1}, \dots, u_m)$ ($\ell = O(\log m)$): take $P = \{u_1, \dots, u_{m - \ell}\}$, giving $(a, b) = (\ell, 0)$.

---

## Proof of Theorem 1 (Collapse / Refutation Regime)

### Lemma 1 (Homogeneous Twin-Class Partition)

Let $\pi_m$ admit a cut $(P, Q)$ with $A := \{j \in [m] \mid u_j \in Q\}$ of size $|A| \le a$ and $B := \{j \in [m] \mid v_j \in P\}$ of size $|B| \le b$. Let $O$ be an OBDD of size $s$ over $(U \cup V, \pi_m)$ representing a symmetric relation $\mathrm{adj}$ on $V_G = \{0, 1\}^m$ (for all $u \neq v$, and optionally also $u = v$).

Then $V_G$ partitions into $r \le 2^a \cdot (s + 2)^{2^b}$ nonempty **homogeneous equivalence classes** $C_1, \dots, C_r$ such that:
1. For all distinct $i, j \in \{1, \dots, r\}$, either $\mathrm{adj}(u, v) = 1$ for all $(u, v) \in C_i \times C_j$ (write $e_{ij} = 1$), or $\mathrm{adj}(u, v) = 0$ for all $(u, v) \in C_i \times C_j$ (write $e_{ij} = 0$).
2. For each $i \in \{1, \dots, r\}$, either $\mathrm{adj}(u, u') = 1$ for all distinct $u, u' \in C_i$ (write $e_{ii} = 1$, a clique), or $\mathrm{adj}(u, u') = 0$ for all distinct $u, u' \in C_i$ (write $e_{ii} = 0$, an independent set; in particular, if $\mathrm{adj}(u, u) = 0$ for all $u$ and $\mathrm{adj}$ is symmetric including the diagonal, then $e_{ii} = 0$ always, and for $|C_i| = 1$ we set $e_{ii} = 0$).

*Proof.* For each assignment $\beta \in \{0, 1\}^B$ to the variables $\{v_j \mid j \in B\} = P \cap V$, and each $u \in V_G$, follow the computation path in $O$ starting from the root by reading the value of $u_j$ whenever a node is labeled by $u_j \in P \cap U$, and reading the value of $\beta_j$ whenever a node is labeled by $v_j \in P \cap V$, **stopping** at the first node $q_\beta(u) \in N(O)$ that is either a terminal ($\mathbf{0}$ or $\mathbf{1}$) or labeled by a variable in $Q$. Since $P$ is a prefix of $\pi_m$ and $O$ is ordered consistently with $\pi_m$, every node encountered strictly before $q_\beta(u)$ has label in $P$, and every internal node reachable from $q_\beta(u)$ has label in $Q = A' \sqcup (Q \cap V)$ (where $A' = \{u_j \mid j \in A\}$).

Define the **signature** of each vertex $u \in V_G$ by:
$$\tau(u) := \Bigl(u|_A,\; \bigl(q_\beta(u)\bigr)_{\beta \in \{0, 1\}^B}\Bigr) \in \{0, 1\}^A \times N(O)^{\{0, 1\}^B}.$$
The number of possible signatures is at most $2^{|A|} \cdot |N(O)|^{2^{|B|}} \le 2^a \cdot (s + 2)^{2^b}$. Let $C_1, \dots, C_r$ ($r \le 2^a (s + 2)^{2^b}$) be the nonempty equivalence classes of the relation $u \equiv v \iff \tau(u) = \tau(v)$.

*Key observation:* If $\tau(u_1) = \tau(u_2)$, then $\mathrm{adj}(u_1, v) = \mathrm{adj}(u_2, v)$ for **every** $v \in V_G$. Indeed, let $\beta := v|_B$. By definition of $q_\beta$, the paths of $(u_1, v)$ and $(u_2, v)$ in $O$ both reach the exact same node $q_\beta(u_1) = q_\beta(u_2)$. From that node onward, every variable queried belongs to $Q$, hence is either some $u_j$ with $j \in A$ (on which $u_1$ and $u_2$ agree since $u_1|_A = u_2|_A$) or some $v_j \in Q \cap V$ (on which both paths query the same $v$). Therefore both paths reach the exact same terminal, so $\mathrm{adj}(u_1, v) = \mathrm{adj}(u_2, v)$.

Now verify properties (1) and (2):
- **(1)** Take distinct $i, j$ and any $u_1, u_2 \in C_i$, $v_1, v_2 \in C_j$. Since $C_i \cap C_j = \emptyset$, all pairs $(u_1, v_1), (u_2, v_1), (u_2, v_2)$ consist of distinct vertices. Applying the key observation and symmetry gives:
  $$\mathrm{adj}(u_1, v_1) = \mathrm{adj}(u_2, v_1) = \mathrm{adj}(v_1, u_2) = \mathrm{adj}(v_2, u_2) = \mathrm{adj}(u_2, v_2).$$
- **(2)** If $|C_i| \le 2$, there is at most one unordered pair of distinct vertices in $C_i$, so homogeneity is immediate. If $|C_i| \ge 3$, consider any two unordered pairs $\{u_1, v_1\}, \{u_2, v_2\} \subseteq C_i$ with $u_1 \neq v_1$ and $u_2 \neq v_2$. If $u_2 \neq v_1$, the exact same 4-step chain applies. If $u_2 = v_1$, then either $u_1 = v_2$ (same unordered pair) or $u_1, u_2, v_2$ are three distinct elements of $C_i$, in which case:
  $$\mathrm{adj}(u_1, u_2) = \mathrm{adj}(u_2, u_1) = \mathrm{adj}(v_2, u_1) = \mathrm{adj}(u_1, v_2) = \mathrm{adj}(u_2, v_2).$$
  (If $\mathrm{adj}$ is also symmetric on the diagonal with $\mathrm{adj}(u, u) = 0$, then for any distinct $u_1, u_2 \in C_i$, $\mathrm{adj}(u_1, u_2) = \mathrm{adj}(u_1, u_1) = 0$, so $e_{ii} = 0$ always.) $\square$

### Lemma 2 (Polynomial-Time Quotient Construction)

Suppose $\pi_m$ admits a cut $(P, Q)$ as in Lemma 1 with $a = O(\log m)$ and $b = O(1)$ (and $P, Q$ computable in polynomial time from $\pi_m$, which is immediate by scanning $\pi_m$ in order). Given an OBDD $O$ of size $s$ over $(U \cup V, \pi_m)$ representing a symmetric graph on $\{0, 1\}^m$, one can compute in deterministic time polynomial in $m + s$:
- the exact list of nonempty classes $C_1, \dots, C_r$ ($r \le 2^a (s + 2)^{2^b}$),
- the exact integer cardinality $|C_i| \in \{1, \dots, 2^m\}$ of each class (in binary), and
- the quotient matrix $(e_{ij})_{1 \le i, j \le r} \in \{0, 1\}^{r \times r}$.

*Proof.* Let $x_1 <_{\pi_m} x_2 <_{\pi_m} \dots <_{\pi_m} x_p$ ($p = m - |A| \le m$) be the variables of $P \cap U$ in their $\pi_m$-order. For any node $q \in N(O)$ and any $\beta \in \{0, 1\}^B$, define $\mathrm{skip}_\beta(q) \in N(O)$ by repeatedly stepping along the $\beta_j$-edge while the current node is labeled by some $v_j \in P \cap V$, stopping at the first node that is labeled by a variable in $(P \cap U) \cup Q$ or is a terminal. (Since $O$ is acyclic and ordered, this terminates in at most $|B| \le b$ steps.)

Build a layer-by-layer dynamic program over $\ell = 0, 1, \dots, p$. Each table `dp[ell]` maps a reachable tuple $\vec{q} = (q_\beta)_{\beta \in \{0, 1\}^B} \in N(O)^{\{0, 1\}^B}$ to a triple `(cnt, rep1, rep2)`, where:
- `cnt` is the exact number of partial assignments to $(x_1, \dots, x_\ell)$ that drive each coordinate from the root to $q_\beta$ (under fixed $v|_B = \beta$),
- `rep1` is the lexicographically smallest such partial assignment, and
- `rep2` is the lexicographically second-smallest such partial assignment (or `None` if `cnt == 1`).

Initialization ($\ell = 0$): `dp[0]` contains the single entry $\vec{q}^{(0)} = (\mathrm{skip}_\beta(\mathrm{root}))_{\beta \in \{0, 1\}^B} \mapsto (1, \varepsilon, \mathrm{None})$.

Transition ($\ell - 1 \to \ell$, processing $x_\ell \in P \cap U$): initialize `dp[ell]` empty. For each $\vec{q} \mapsto (\mathrm{cnt}, r_1, r_2)$ in `dp[ell - 1]` and each bit $c \in \{0, 1\}$, form $\vec{q}' = (q'_\beta)_{\beta \in \{0, 1\}^B}$ by setting:
$$q'_\beta := \begin{cases} \mathrm{skip}_\beta(\mathrm{child}_c(q_\beta)) & \text{if } \mathrm{label}(q_\beta) = x_\ell, \\ q_\beta & \text{otherwise.} \end{cases}$$
Add `cnt` to the count stored at `dp[ell][q']` and merge the candidate representatives $\{r_1 \Vert c\} \cup (\{r_2 \Vert c\} \text{ if } r_2 \neq \mathrm{None})$ keeping the two smallest distinct tuples.

*(Correctness of the DP:* By induction on $\ell$, every node $q_\beta$ reached after processing $x_1, \dots, x_\ell$ has label strictly after $x_\ell$ in $\pi_m$ — i.e., in $\{x_{\ell+1}, \dots, x_p\} \cup Q$ — or is a terminal. In particular, after $\ell = p$, every coordinate $q_\beta$ is labeled in $Q$ or is a terminal, so $\vec{q}$ equals precisely $(q_\beta(u))_{\beta \in \{0, 1\}^B}$ for every assignment $u|_{P \cap U}$ counted in `dp[p][q]`!)*

Finally, for each $\alpha \in \{0, 1\}^A$ and each entry $\vec{q} \mapsto (\mathrm{cnt}, r_1, r_2)$ in `dp[p]`, emit one class $C_i$ with:
- $|C_i| = \mathrm{cnt}$,
- representative $u^{(i)} \in \{0, 1\}^m$ combining $r_1$ on $P \cap U$ and $\alpha$ on $A$,
- second distinct representative $\tilde{u}^{(i)}$ combining $r_2$ on $P \cap U$ and $\alpha$ on $A$ (exists whenever $|C_i| \ge 2$).

Compute the quotient matrix by evaluating $O$ directly: for $i \neq j$, $e_{ij} := O(u^{(i)}, u^{(j)})$; for $i = j$, $e_{ii} := O(u^{(i)}, \tilde{u}^{(i)})$ if $|C_i| \ge 2$, and $e_{ii} := 0$ if $|C_i| = 1$.

*Running time:* Each layer `dp[ell]` has at most $|N(O)|^{2^{|B|}} \le (s + 2)^{2^b}$ entries, counts fit in $m + 1$ bits, and each transition evaluates at most $2^b$ coordinates in $O(b)$ steps (with $O(2^b \log(s + 2))$ bit cost for comparing/hashing length-$2^b$ node-ID tuple keys). Combining with $2^a$ choices of $\alpha$ and $O(r^2 m)$ time for evaluating $e_{ij}$ gives total time
$$O\Bigl(p \cdot (s + 2)^{2^b} \cdot 2^b \cdot (m + b + \log(s + 2)) + 2^a (s + 2)^{2^b} \cdot m + r^2 m\Bigr),$$
which is strictly polynomial in $m + s$ whenever $a = O(\log m)$ and $b = O(1)$. $\square$

### Corollary 1 (Collapse to $\mathrm{NP}$ and Refutation of Veith's Lifting)

Let $\pi = (\pi_m)_{m \ge 1}$ be any variable-ordering family admitting polynomial-time computable cuts of skew $(a(m), b(m)) = (O(\log m), O(1))$ (in particular, the block ordering $\pi_m^{\mathrm{blk}} = (u_1, \dots, u_m, v_1, \dots, v_m)$). Then for OBDD-encoded symmetric graphs over $\pi$:

1. **Independent Set** (given $(O, K)$ with $K$ in binary), **Clique**, **Vertex Cover**, **Dominating Set**, and **$k$-Colorability** (for every fixed $k \ge 3$) all belong to **$\mathrm{NP}$**.
   - *Independent Set:* Compute $(r, |C_i|, e_{ij})$ in polynomial time via Lemma 2. Guess $S \subseteq \{1, \dots, r\}$ such that $e_{ij} = 0$ for all distinct $i, j \in S$, and verify $\sum_{i \in S} w_i \ge K$, where $w_i = |C_i|$ if $e_{ii} = 0$ and $w_i = 1$ if $e_{ii} = 1$. *(Exactness: any independent set $I$ intersects each clique class $C_i$ in at most $1$ vertex, intersects no two adjacent classes, and if $I$ hits an independent-set class $C_i$ we may replace $I \cap C_i$ by all of $C_i$ without creating any edge.)*
   - *Clique:* Dual! Guess $S \subseteq \{1, \dots, r\}$ with $e_{ij} = 1$ for all distinct $i, j \in S$, and verify $\sum_{i \in S} w'_i \ge K$, where $w'_i = |C_i|$ if $e_{ii} = 1$ and $w'_i = 1$ if $e_{ii} = 0$.
   - *Vertex Cover:* $G$ has a vertex cover of size $\le K$ iff $G$ has an independent set of size $\ge 2^m - K$.
   - *Dominating Set:* Guess counts $c_i \in \{0, \min(1, |C_i|), |C_i|\}$ with $\sum_{i=1}^r c_i \le K$; check that for every $j \in \{1, \dots, r\}$, either (a) there exists $i \neq j$ with $e_{ij} = 1$ and $c_i \ge 1$, or (b) $e_{jj} = 1$ and $c_j \ge 1$, or (c) $e_{jj} = 0$ and $c_j = |C_j|$. *(Exactness: for any dominating set $D$, keeping $1$ vertex of $D \cap C_i$ suffices to dominate all other classes adjacent to $C_i$ and to dominate $C_i$ itself if $e_{ii} = 1$; if $e_{ii} = 0$ and no neighbor class has a vertex in $D$, $D$ must contain all of $C_i$.)*
   - *$k$-Colorability ($k \ge 3$ fixed):* Guess for each $i \in \{1, \dots, r\}$ a nonempty color subset $T_i \subseteq \{1, \dots, k\}$ with $|T_i| = 1$ if $e_{ii} = 0$ and $|T_i| = |C_i|$ if $e_{ii} = 1$ (rejecting if $|C_i| > k$ and $e_{ii} = 1$), and verify $T_i \cap T_j = \emptyset$ for all distinct $i, j$ with $e_{ij} = 1$. *(Exactness: any proper $k$-coloring uses at least $|C_i|$ distinct colors on a clique class and at least $1$ color on an independent-set class, and restricting each independent-set class to a single color used on it keeps the coloring proper.)*

2. **Not $\mathrm{NEXP}$-complete:** Independent Set and $3$-Colorability are complete for $\mathrm{NP}$ via Immerman's quantifier-free reductions (explicitly verified in the lemma below). By the Nondeterministic Time Hierarchy Theorem (Cook 1973; Žák 1983), $\mathrm{NP} \subsetneq \mathrm{NEXP}$ unconditionally. Therefore, under $\pi$ (in particular, under the block ordering $\pi^{\mathrm{blk}}$), neither Independent Set nor $3$-Colorability (nor Clique, Vertex Cover, Dominating Set, or $k$-Colorability) is $\mathrm{NEXP}$-complete. This directly refutes the extension of Veith's [Vei98] lifting theorem to arbitrary fixed variable orderings.

*(Remark on $\mathrm{NP}$-completeness under $\pi^{\mathrm{blk}}$:* Under $\pi^{\mathrm{blk}}$, any explicit $N$-vertex graph $G$ padded with $2^m - N$ isolated vertices ($m = \lceil \log_2 N \rceil$) has a block-ordering OBDD of size $O(N^2)$ (simply branch on all $N$ vertices $u$ and connect each to a size-$O(N)$ OBDD for its neighborhood $N(u)$), so all five problems above are actually $\mathrm{NP}$-complete under $\pi^{\mathrm{blk}}$, shifting the threshold to $K' = K + (2^m - N)$ for Independent Set and Dominating Set and leaving $K$ unchanged for Clique [$K \ge 2$], Vertex Cover, and $k$-Colorability.)

*(Remark on directed **GAP**, FKVV Theorem 7:* Even for an arbitrary **asymmetric** OBDD $O$ of size $s$ over $\pi_m^{\mathrm{blk}} = (u_1, \dots, u_m, v_1, \dots, v_m)$, all vertices $u \in C_q$ reaching the same cut node $q \in N(O)$ have the exact same out-neighborhood $N^+(u) = \{v \mid O_q(v) = 1\}$, where $O_q$ is the sub-OBDD rooted at $q$. Thus $s_0$ reaches $t_0$ in $G$ iff $t_0 = s_0$, or $O_{q(s_0)}(t_0) = 1$, or there is a directed path in the $(s + 2)$-node graph $H$ (with edge $q \to q'$ iff $\exists v \in C_{q'}$ with $O_q(v) = 1$) from $q(s_0)$ to some $q'$ with $O_{q'}(t_0) = 1$. Each edge $q \to q'$ is decidable in $\mathrm{NL}$ by nondeterministically guessing $v \in \{0, 1\}^m$ bit-by-bit while tracking both $O_q(v)$ and the node reached by $v$ in the $u$-layers of $O$! Hence directed **GAP** collapses from $\mathrm{PSPACE}$-complete to $\mathrm{NL}$-complete $\subseteq \mathrm{P}$ under $\pi_m^{\mathrm{blk}}$.)

*(Note on $V_G = \{0, \dots, N - 1\}$ with $N$ in binary:* Under $\pi_m^{\mathrm{blk}}$, intersecting each $u$-layer count with $u < N$ adds a single `tight` bit to the DP, so Lemma 2 and Corollary 1 hold identically when $N \le 2^m$ is supplied in binary.)

### Explicit Quantifier-Free Reductions (Self-Contained Check)

To eliminate any ambiguity about the hypothesis *"complete for $\mathrm{NP}$ via quantifier-free reductions"*, we recall the standard Immerman quantifier-free reductions from $3$-$\mathrm{SAT}$ (represented as a finite structure over indices $\{0, \dots, M - 1\}$ with predicates $\mathrm{Pos}(c, \ell, v)$ and $\mathrm{Neg}(c, \ell, v)$ indicating that literal slot $\ell \in \{1, 2, 3\}$ of clause $c$ is $+x_v$ or $-x_v$, plus equality $=$ and constants; padding so $M \ge n$):

- **Independent Set** (FKVV Theorem 5, taking $M \ge 2$ so no universal invalid vertex can belong to an independent set of size $M$): vertex set $\{0, \dots, M - 1\} \times \{1, 2, 3\}$, threshold $K = M$; edge between $(c_1, \ell_1)$ and $(c_2, \ell_2)$ iff
  $$(c_1 = c_2 \land \ell_1 \neq \ell_2) \;\lor\; \bigl(\mathrm{Pos}(c_1, \ell_1, v) \land \mathrm{Neg}(c_2, \ell_2, v)\bigr) \;\lor\; \bigl(\mathrm{Neg}(c_1, \ell_1, v) \land \mathrm{Pos}(c_2, \ell_2, v)\bigr).$$
  This is a quantifier-free formula if each vertex carries its clause, slot, variable, and sign $(c, \ell, v, \sigma)$ — matching FKVV's exact $(Cl, Lt)$ labeling in Section 6, p. 15 — with invalid tuples filtered by $\mathrm{Valid}(c, \ell, v, \sigma) \equiv (\sigma = 1 \land \mathrm{Pos}(c, \ell, v)) \lor (\sigma = 0 \land \mathrm{Neg}(c, \ell, v))$ and made universal (or adjacent to all vertices), and valid pairs $(c_1, \ell_1, v_1, \sigma_1) \neq (c_2, \ell_2, v_2, \sigma_2)$ adjacent iff $c_1 = c_2$ or $(v_1 = v_2 \land \sigma_1 \neq \sigma_2)$. This is strictly quantifier-free (no $\exists$ or $\forall$!).
- **$3$-Colorability** (no numerical threshold $K$ at all): use a fixed palette triangle $T = (0, 0), F = (0, 1), B = (0, 2)$, literal pairs $x_v^+ = (v, 3), x_v^- = (v, 4)$ for each variable $v$ (triangle $\{x_v^+, x_v^-, B\}$), and for each clause $c = (\ell_1 \lor \ell_2 \lor \ell_3)$ a 5-vertex OR-chain gadget $(w_c, u_{c,1}, u_{c,2}, v_{c,1}, v_{c,2})$ at slots $5..9$ with edges:
  $$\{u_{c,1}, u_{c,2}\},\; \{\ell_1, u_{c,1}\},\; \{\ell_2, u_{c,2}\},\; \{u_{c,1}, w_c\},\; \{u_{c,2}, w_c\},\; \{w_c, B\},$$
  $$\{v_{c,1}, v_{c,2}\},\; \{w_c, v_{c,1}\},\; \{\ell_3, v_{c,2}\},\; \{v_{c,1}, T\},\; \{v_{c,2}, T\}.$$
  *(Check:* When $\ell_1 = \ell_2 = F$, $\{u_{c,1}, u_{c,2}\} = \{T, B\}$, forcing $w_c = F$; if also $\ell_3 = F$, then $v_{c,1}, v_{c,2} \notin \{F, T\}$, forcing $v_{c,1} = v_{c,2} = B$, contradiction. Whenever at least one of $\ell_1, \ell_2, \ell_3$ is $T$, setting $(u_{c,1}, u_{c,2}, w_c, v_{c,1}, v_{c,2})$ appropriately gives a valid $3$-coloring — verified exhaustively on all $8$ truth patterns in `verify.py`.) Encoding each clause slot with its literal variables/signs $(c, v_1, \sigma_1, v_2, \sigma_2, v_3, \sigma_3)$ makes the edge relation strictly quantifier-free!

---

## Proof of Theorem 2 (Positive Regime for Distinct Interleaved Orderings)

Suppose $\pi = (\pi_m)_{m \ge 1}$ is a polynomial-time computable variable-ordering family such that for some constant $\epsilon > 0$, there is a polynomial-time computable sequence of $k = k(m) \ge \lfloor m^\epsilon \rfloor$ distinct indices $i_1, \dots, i_k \in [m]$ satisfying
$$\max_{\pi_m}(u_{i_t}, v_{i_t}) <_{\pi_m} \min_{\pi_m}(u_{i_{t+1}}, v_{i_{t+1}}) \qquad \text{for all } 1 \le t < k.$$
Note that each pair $\{u_{i_t}, v_{i_t}\}$ may appear in **either** order ($u_{i_t} <_{\pi_m} v_{i_t}$ or $v_{i_t} <_{\pi_m} u_{i_t}$) independently, and any unused variables in $D := [m] \setminus \{i_1, \dots, i_k\}$ may appear anywhere in $\pi_m$ (before, between, or after the pairs).

Examples strictly distinct from FKVV/Veith's MSB-first alternating ordering $(u_1, v_1, \dots, u_m, v_m)$:
- LSB-first alternating $(u_m, v_m, \dots, u_1, v_1)$ ($k = m$, $i_t = m + 1 - t$).
- Swapped alternating $(v_1, u_1, \dots, v_m, u_m)$ ($k = m$, all pairs flipped).
- Arbitrary per-bit flipped alternating ($k = m$, arbitrary subset of pairs flipped).
- $1$-bit-shifted $(u_1, v_2, u_2, v_3, \dots, u_m, v_1)$ ($k = \lfloor m / 2 \rfloor$, take even indices $i_t = 2t$, since $v_{2t} < u_{2t} < v_{2t+2} < u_{2t+2}$).
- Half-interleaved $(u_1, v_1, \dots, u_{\lfloor m/2 \rfloor}, v_{\lfloor m/2 \rfloor}, u_{\lfloor m/2 \rfloor + 1}, \dots, u_m, v_{\lfloor m/2 \rfloor + 1}, \dots, v_m)$ ($k = \lfloor m / 2 \rfloor$, $i_t = t$).

**Theorem 2.** Under every such ordering family $\pi$, **Independent Set** (and identically **Clique**, **Vertex Cover**, and **$3$-Colorability**) for OBDD-represented graphs is **$\mathrm{NEXP}$-complete**.

*Proof.* **Membership in $\mathrm{NEXP}$:** Given an OBDD $O$ of size $s$ over $(U \cup V, \pi_m)$ (with $2m \le |O|$ since the input encoding specifies $(U \cup V, \pi_m)$) and $K$ in binary, explicitly construct the $2^m \times 2^m$ adjacency matrix by evaluating $O$ on all $2^{2m}$ pairs in time $O(2^{2m} \cdot m) = 2^{O(|O|)}$, then guess a vertex subset of size $\ge K$ and verify independence in time $2^{O(|O|)}$.

**Hardness for $\mathrm{NEXP}$ (Independent Set):** Given an instance $x$ of $L(U_{\mathrm{NEXP}})$, let $O_0$ be the polynomial-size OBDD (say on $2k_0$ variables $u'_1, v'_1, \dots, u'_{k_0}, v'_{k_0}$ in alternating order) and binary threshold $K$ constructed by FKVV (1999) Theorem 5 (pp. 14–15) such that $G_{O_0} = (\{0, 1\}^{k_0}, E_{O_0})$ has an independent set of size $\ge K$ iff $x \in L(U_{\mathrm{NEXP}})$. (Notice $k_0 = \mathrm{poly}(|x|)$ and $|O_0| = \mathrm{poly}(|x|)$.)

Since $k(m) \ge \lfloor m^\epsilon \rfloor$ for constant $\epsilon > 0$, we can choose $m = \mathrm{poly}(|x|)$ (specifically $m := (k_0 + 1)^{\lceil 1/\epsilon \rceil}$) in polynomial time so that $k(m) \ge k_0$. Take the first $k_0$ indices $i_1, \dots, i_{k_0}$ from the promised sequence, and let $D := [m] \setminus \{i_1, \dots, i_{k_0}\}$ ($|D| = m - k_0$).

We transform $O_0$ into an OBDD $O$ over $(U \cup V, \pi_m)$ representing the graph $G$ on $\{0, 1\}^m$ defined by:
$$\mathrm{adj}_G(u, v) = \begin{cases} \mathrm{adj}_{O_0}\bigl((u_{i_1}, \dots, u_{i_{k_0}}),\, (v_{i_1}, \dots, v_{i_{k_0}})\bigr) & \text{if } u_d = v_d = 0 \text{ for all } d \in D, \\ 0 & \text{otherwise.} \end{cases}$$
Every vertex with some $u_d = 1$ ($d \in D$) is isolated in $G$, and the subgraph on $V_{\mathrm{valid}} = \{u \in \{0, 1\}^m \mid u_d = 0\;\forall d \in D\}$ is isomorphic to $G_{O_0}$. Therefore $\alpha(G) = \alpha(G_{O_0}) + (2^m - 2^{k_0})$, so $G$ has an independent set of size at least $K' := K + (2^m - 2^{k_0})$ (computable in $O(m)$ time in binary) iff $G_{O_0}$ has an independent set of size at least $K$ iff $x \in L(U_{\mathrm{NEXP}})$.

Construct $O$ in three polynomial-time stages:

1. **Relabeling and layer-flipping ($O_0 \to O_1$, size $\le 3 |O_0|$):**
   First relabel $(u'_t, v'_t) \mapsto (u_{i_t}, v_{i_t})$ for each $t = 1, \dots, k_0$. By hypothesis, the $k_0$ pairs are strictly ordered in $\pi_m$: $\max(u_{i_t}, v_{i_t}) <_{\pi_m} \min(u_{i_{t+1}}, v_{i_{t+1}})$. Process each $t \in \{1, \dots, k_0\}$ such that $v_{i_t} <_{\pi_m} u_{i_t}$ (a *flipped* pair):
   - Every node $q$ labeled $u_{i_t}$ (with children $q_0 = \mathrm{child}_0(q)$, $q_1 = \mathrm{child}_1(q)$) computes a $2 \times 2$ transition table $(q_{00}, q_{01}, q_{10}, q_{11})$ into nodes strictly below $\{u_{i_t}, v_{i_t}\}$: for $a \in \{0, 1\}$, set $(q_{a0}, q_{a1}) := (\mathrm{child}_0(q_a), \mathrm{child}_1(q_a))$ if $\mathrm{label}(q_a) = v_{i_t}$, and $(q_{a0}, q_{a1}) := (q_a, q_a)$ otherwise.
   - Replace $q$ by a node labeled $v_{i_t}$ whose `0`-edge points to a new node labeled $u_{i_t}$ with outputs $(q_{00}, q_{10})$ and whose `1`-edge points to a new node labeled $u_{i_t}$ with outputs $(q_{01}, q_{11})$.
   - Note that a node labeled $v_{i_t}$ with no parent labeled $u_{i_t}$ (i.e., bypassing $u_{i_t}$) is already consistent with $v_{i_t} <_{\pi_m} u_{i_t}$ and requires no change (and if a $v_{i_t}$-node has both a $u_{i_t}$-parent $q$ and a bypassing parent $p$, it remains unchanged for $p$ while $q$'s $3$-node replacement bypasses directly to its children, still preserving $|I(O_1)| \le 3|I(O_0)|$ since each replaced $u_{i_t}$-node yields $3$ nodes and every kept node yields $1$).
   - Every redirected edge enters the replacement root of $q$ (labeled $v_{i_t}$), and every exit edge lands strictly below $\{u_{i_t}, v_{i_t}\}$. Thus all layers $t' \neq t$ are untouched!
   - Each replaced node $q$ produces at most $3$ nodes (1 at $v_{i_t}$, 2 at $u_{i_t}$), and removing now-unreachable old $v_{i_t}$-nodes leaves $|I(O_1)| \le 3 |I(O_0)|$!
   - *(Correctness:* For every $(a, b) \in \{0, 1\}^2$, setting $v_{i_t} = b$ then $u_{i_t} = a$ lands at $q_{ab}$, identical to setting $u_{i_t} = a$ then $v_{i_t} = b$ in $O_0$.)

2. **Guard-chain padding for $D$-variables ($O_1 \to O_2$, size $\le (2|D| + 1)|O_1| + 2|D|$):**
   Let $y_1 <_{\pi_m} y_2 <_{\pi_m} \dots <_{\pi_m} y_{2|D|}$ be the unused variables $\{u_d, v_d \mid d \in D\}$ in their $\pi_m$-order (assign position index $\mathrm{pos}(x) \in \{1, \dots, 2m\}$ in $\pi_m$, and set $\mathrm{pos}(\mathbf{0}) = \mathrm{pos}(\mathbf{1}) = 2m + 1$).
   For every non-$\mathbf{0}$ node $w \in I(O_1) \cup \{\mathbf{1}\}$, build a guard chain over all unused variables $y_j$ with $\mathrm{pos}(y_j) < \mathrm{pos}(w)$: each guard node $g(w, j)$ is labeled $y_j$, with `1`-edge $\to \mathbf{0}$ and `0`-edge $\to g(w, j + 1)$ (or $\to w$ if $y_j$ is the last unused variable strictly before $w$).
   - Redirect every edge $x \to w$ of $O_1$ (for $w \neq \mathbf{0}$) to $g(w, j_{\mathrm{first}})$, where $j_{\mathrm{first}}$ is the smallest $j$ with $\mathrm{pos}(x) < \mathrm{pos}(y_j) < \mathrm{pos}(w)$ (or leave it pointing to $w$ if no such $y_j$ exists).
   - Redirect the root $r_1$ of $O_1$ (if $r_1 \neq \mathbf{0}$) to $g(r_1, 1)$ if $\mathrm{pos}(y_1) < \mathrm{pos}(r_1)$.
   - *(Ordering:* Along every edge $x \to g(w, j_{\mathrm{first}}) \to \dots \to w$, positions strictly increase with respect to $\pi_m$. *Correctness:* If any $y_j = 1$, the path follows the `1`-edge of the corresponding guard to $\mathbf{0}$; if all $y_j = 0$, every guard forwards along its `0`-edge directly to $w$, evaluating $O_1$ identically. *Size:* At most $2|D| \le 2m$ guard nodes are created per node $w \in I(O_1) \cup \{\mathbf{1}\}$, so $|I(O_2)| \le (2m + 1) \cdot 3|I(O_0)| + 2m = O(m \cdot |O_0|)$, strictly polynomial in $|x|$.)

3. **Canonical reduction ($O_2 \to O$):**
   Run Bryant's standard bottom-up OBDD reduction pass (merging duplicate terminal/isomorphic nodes and eliminating nodes whose `0`- and `1`-children coincide) in polynomial time to obtain the unique reduced OBDD $O$ over $(U \cup V, \pi_m)$ representing $\mathrm{adj}_G$ (Theorem 1, p. 4).

This runs in time polynomial in $|x|$ and outputs $(O, K')$ with $\alpha(G) \ge K' \iff x \in L(U_{\mathrm{NEXP}})$. Hence **Independent Set** is $\mathrm{NEXP}$-complete under $\pi$. (The exact same construction applies to **Vertex Cover** using the same FKVV Theorem 5 base OBDD $O_0$ with threshold $2^{k_0} - K$ and $K' = 2^{k_0} - K$, to **Clique** using $\neg O_0 \land (u \neq v)$ via Bryant's Theorem 2 with $K \ge 2$ and $K' = K$, and to **$3$-Colorability** using Veith [Vei98] applied to the quantifier-free reduction in Corollary 1, since isolated padding vertices leave $\omega(G)$ [$K \ge 2$], $\tau(G)$, and $\chi(G) \le 3$ unchanged.) $\blacksquare$

---

## Scope and Non-Claims

1. **Exact problem settled:** Answers the open question in Section 8 (p. 21) of Feigenbaum, Kannan, Vardi, and Viswanathan (*CJTCS* **1999**, Article 5): Veith's [Vei98] lifting theorem does **not** hold for all fixed variable orderings — it fails unconditionally for the block ordering and all ordering families of skew $(O(\log m), O(1))$ (Theorem 1) — while it does extend to all ordering families containing $\Omega(m^\epsilon)$ monotonically separated matched pairs (Theorem 2).
2. **Intermediate ordering gap not claimed:** We do **not** establish a complete dichotomy for intermediate variable orderings that fall strictly between Theorem 1 and Theorem 2 (for instance, orderings with $a(m) = \Theta(m)$ and $b(m) = 0$ such as $u_1, \dots, u_{m/2}, v_1, \dots, v_m, u_{m/2+1}, \dots, u_m$, or anti-parallel orderings such as $u_1, v_m, u_2, v_{m-1}, \dots, u_m, v_1$).
3. **Asymmetric / directed NP-complete problems:** Theorem 1 applies to symmetric adjacency relations (all undirected graph problems, including FKVV's Theorem 5 Independent Set, Clique, Vertex Cover, Dominating Set, and $k$-Colorability) and to directed **GAP** (which collapses to $\mathrm{NL}$ even for asymmetric OBDDs under $\pi^{\mathrm{blk}}$). We do not claim an $\mathrm{NP}$ upper bound for asymmetric directed problems such as directed Hamiltonian Cycle under $\pi^{\mathrm{blk}}$.
4. **Input graph domain:** Theorem 1 is proved for $V_G = \{0, 1\}^m$ (and noted for $V_G = \{0, \dots, N - 1\}$ with $N$ in binary under $\pi_m^{\mathrm{blk}}$).
5. **General quantifier-free reductions in Theorem 2:** Theorem 2 gives a fully self-contained proof for the concrete problems Independent Set, Clique, Vertex Cover, and $3$-Colorability under FKVV's Theorem 5 convention (rather than assuming arbitrary black-box qf-reductions that might fail to preserve yes/no status under isolated-vertex padding).
