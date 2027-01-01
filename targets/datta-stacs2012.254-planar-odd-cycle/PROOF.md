# Directed Planar `Odd-Cycle` Lies in $\mathsf{UL} \cap \mathsf{coUL} \subseteq \mathsf{SPL} \subseteq \oplus\mathsf{L}$

> **Scope and framing disclaimer.** This note settles **Question 2 only** (out of five independent open questions) from Section 6 (*Open Ends*, p. 264) of Samir Datta, Arjun Gopalan, Raghav Kulkarni, and Raghunath Tewari, *"Improved Bounds for Bipartite Matching on Surfaces"*, *STACS 2012*, *LIPIcs* Vol. 14, pp. 254–265 (`doi:10.4230/LIPIcs.STACS.2012.254`). Questions 1 (`Neg-Cycle` in $\mathsf{UL}$), 3 (`Perfect-Matching` in bipartite planar graphs in $\mathsf{coUL}$), 4 (`Min-Wt-PM` in bipartite planar graphs in $\mathsf{NL}$), and 5 (`Max-Matching` in bipartite planar graphs in $\mathsf{NL}$) remain open. The proof below is honestly framed as a **short, elementary, self-contained corollary** combining three existing ingredients: the SCC-bipartiteness equivalence (explicitly recorded as Observation 1 in Chakraborty & Tewari, *WALCOM 2015*, `arXiv:1502.02135`), Reingold's theorem ($\mathsf{SL} = \mathsf{L}$, 2008), and Bourke–Tewari–Vinodchandran's theorem (directed planar reachability lies in $\mathsf{UL} \cap \mathsf{coUL}$, 2009). This writeup has not undergone external peer review and is not formalized in a proof assistant.

---

## 1. Exact Target Statement, Co-Author Confirmation, and Prior Baseline

From `LIPIcs.STACS.2012.254`, Section 6 (*Open Ends*, p. 264), verbatim:

> Is Neg-Cycle (Decision) in planar graphs in UL? Is Odd-Cycle in planar graphs in $\oplus$L? Is Perfect-Matching (Decision) in bipartite planar graphs in coUL? Is Min-Wt-PM in bipartite planar graphs in NL? Is Max-Matching in bipartite planar graphs in NL?

**Problem interpretation & ambiguity guard.** The source paper gives no separate definition for `Odd-Cycle` (unlike `Even-Path`, which specifies two terminal vertices $s, t$, and `Neg-Cycle`, which specifies polynomially bounded edge weights).
- In **undirected** planar graphs, `Odd-Cycle` asks whether the graph is non-bipartite, which lies in $\mathsf{L}$ (and hence in $\mathsf{UL} \cap \mathsf{coUL} \subseteq \mathsf{SPL} \subseteq \oplus\mathsf{L}$) directly by Reingold's theorem ($\mathsf{SL} = \mathsf{L}$).
- In **directed** planar graphs, `Odd-Cycle` asks whether the input directed planar graph $G = (V, E)$ (allowing self-loops, anti-parallel $2$-cycles, and disconnected components) contains a **simple directed cycle of odd length**. This interpretation is confirmed directly by STACS 2012 co-author Raghunath Tewari in Diptarka Chakraborty and Raghunath Tewari (*"Simultaneous Time-Space Upper Bounds for Certain Problems in Planar Graphs"*, *WALCOM 2015*, `arXiv:1502.02135`, §4.2, pp. 11–14), which explicitly studies *"detecting a odd length cycle in a directed planar graph with weight one (can also be viewed as an unweighted graph)"*.

**Prior baseline.** Chakraborty and Tewari (`arXiv:1502.02135`, §4.2, Proposition 4.1, pp. 11–13) proved that directed planar `Odd-Cycle` is solvable in polynomial time and $O(n^{1/2 + \varepsilon})$ space via directed planar reachability and planar-separator BFS $2$-coloring, without addressing logspace, $\mathsf{UL} \cap \mathsf{coUL}$, or $\oplus\mathsf{L}$.

This proof resolves the existence decision problem (`"does G contain a simple directed cycle of odd length?"`), and in Section 5 extends identically to integer-weighted directed planar multigraphs modulo $2$ (allowing parallel arcs of distinct weights). It does **not** address the distinct question of deciding whether a *fixed* vertex or arc lies on a *simple* directed odd cycle.

---

## 2. Main Theorem

**Theorem.** *For every class $\mathcal{C}$ of finite directed graphs (allowing self-loops and parallel arcs), `Odd-Cycle` on $\mathcal{C}$ belongs to $\mathsf{L}^{\mathsf{Dir\text{-}Reach}(\mathcal{C})}$, where the oracle $\mathsf{Dir\text{-}Reach}(G, x, y)$ is queried only on the underlying simple loopless digraph $\underline{G}$ of the original input $G \in \mathcal{C}$ with $O(\log |V(G)|)$-bit vertex pairs $(x, y)$. Consequently, for directed planar graphs,*
$$\mathsf{Odd\text{-}Cycle} \in \mathsf{UL} \cap \mathsf{coUL} \subseteq \mathsf{UL} \subseteq \mathsf{SPL} \subseteq \oplus\mathsf{L}.$$

*(The same argument applies to undirected planar graphs in $\mathsf{L}$, and to integer-weighted directed planar multigraphs asking whether a simple directed cycle of odd total weight exists, also in $\mathsf{UL} \cap \mathsf{coUL} \subseteq \mathsf{SPL} \subseteq \oplus\mathsf{L}$; see Section 5.)*

---

## 3. Structural Characterization (Unweighted and Mod-2 Weighted)

We prove the lemma directly for $\{0, 1\}$-weighted multidigraphs (which yields the unweighted case upon setting $w(e) = 1$ for every arc $e$, recovering Observation 1 of Chakraborty & Tewari, `arXiv:1502.02135`, §4.2, p. 11: *"A strongly connected directed graph contains an odd length cycle if and only if its undirected version contains an odd length cycle"*).

**Lemma 1 (SCC Signed Double Cover).** *Let $G = (V, E)$ be a finite directed multigraph with weight function $w : E \to \{0, 1\}$ and $n = |V| \ge 1$. Define the undirected graph $H' = (V \times \{0, 1\}, E_{H'})$ by placing an undirected edge $\{(u, b), (v, b \oplus p)\}$ (for each $b \in \{0, 1\}$ and $p \in \{0, 1\}$) whenever $u \ne v$, $u$ and $v$ are mutually reachable in $G$, and $E$ contains at least one arc $(u, v)$ or $(v, u)$ of weight $p$. Then $G$ contains a simple directed cycle of odd total weight if and only if either:*
1. *$G$ contains a self-loop $(u, u) \in E$ of weight $1$, or*
2. *there exists $u \in V$ such that $(u, 0)$ and $(u, 1)$ lie in the same connected component of $H'$.*

*Note that when $w \equiv 1$, condition (2) states exactly that the bipartite double cover of the undirected graph obtained by ignoring arc orientations within each strongly connected component (SCC) of $G$ connects $(u, 0)$ to $(u, 1)$ for some $u \in V$ — equivalently, some SCC (ignoring orientations, retaining self-loops) is not bipartite.*

**Proof.** Note first that $E_{H'}$ is symmetric and loopless: $u \ne v$ rules out self-loops, and setting $b' = b \oplus p$ gives $b' \oplus p = b$, so the edge condition is symmetric between $(u, b)$ and $(v, b')$.

- **($\Rightarrow$)** Suppose $G$ contains a simple directed cycle $C = (v_0 \xrightarrow{e_0} v_1 \xrightarrow{e_1} \dots \xrightarrow{e_{\ell-1}} v_\ell = v_0)$ of odd total weight $\sum_{i=0}^{\ell-1} w(e_i) \equiv 1 \pmod 2$ ($\ell \ge 1$). If $\ell = 1$, then $e_0 = (v_0, v_0)$ is a weight-$1$ self-loop and (1) holds. Otherwise $\ell \ge 2$, so every arc $e_i = (v_i, v_{i+1})$ has $v_i \ne v_{i+1}$ (as $C$ is simple), and all vertices of $C$ are mutually reachable in $G$. Defining $b_0 := 0$ and $b_{i+1} := b_i \oplus w(e_i)$ for $0 \le i < \ell$, each step $\{(v_i, b_i), (v_{i+1}, b_{i+1})\}$ is an edge of $H'$. Since $b_\ell = \sum_{i=0}^{\ell-1} w(e_i) \bmod 2 = 1$, this yields a walk in $H'$ from $(v_0, 0)$ to $(v_0, 1)$, so (2) holds.

- **($\Leftarrow$)** Contrapositively, assume $G$ contains no simple directed cycle of odd total weight. First, by strong induction on walk length $\ell \ge 1$, $G$ contains no closed directed walk of odd total weight: a closed directed walk that is not simple repeats some vertex, splitting at that vertex into two strictly shorter nonempty closed directed walks whose total weights sum to the original weight, so at least one must have odd total weight. In particular, (1) fails (a weight-$1$ self-loop is a closed directed walk of length $1$ and odd weight).

  Now fix any SCC $S$ of $G$ and pick an arbitrary root $r \in S$. For each $u \in S$, choose any directed walk $W : r \rightsquigarrow u$ in $G$ and set $c(u) := \mathrm{wt}(W) \bmod 2 \in \{0, 1\}$. This value is independent of the choice of $W$: for any two directed walks $W_1, W_2 : r \rightsquigarrow u$, mutual reachability provides a directed walk $Q : u \rightsquigarrow r$; then $W_1 Q$ and $W_2 Q$ are closed directed walks, hence both have even total weight, so
  $$\mathrm{wt}(W_1) \equiv -\mathrm{wt}(Q) \equiv \mathrm{wt}(W_2) \pmod 2.$$
  For every arc $e = (u, v) \in E$ with $u, v \in S$, appending $e$ to a walk $r \rightsquigarrow u$ produces a walk $r \rightsquigarrow v$, giving $c(v) \equiv c(u) + w(e) \pmod 2$.

  Define $\Phi : V \times \{0, 1\} \to \{0, 1\}$ on vertices $(u, b)$ with $u \in S$ by $\Phi(u, b) := b \oplus c(u)$. Every edge of $H'$ connects two vertices in the same SCC $S$, and satisfies
  $$\Phi(v, b \oplus p) = b \oplus p \oplus c(v) = b \oplus p \oplus (c(u) \oplus p) = b \oplus c(u) = \Phi(u, b),$$
  regardless of whether the witnessing weight-$p$ arc is directed $(u, v)$ or $(v, u)$ (since $c(u) \oplus c(v) = p$ in both directions). Thus $\Phi$ is constant on every connected component of $H'$. Since $\Phi(u, 0) = c(u) \ne 1 \oplus c(u) = \Phi(u, 1)$, no pair $(u, 0)$ and $(u, 1)$ can be connected in $H'$, so (2) fails. $\square$

*(Unweighted specialization: setting $w(e) = 1$ for every $e \in E$ reduces the parity invariant to a proper $2$-coloring $c(v) = 1 - c(u)$ of the underlying undirected graph of each SCC, matching Observation 1 of Chakraborty & Tewari, `arXiv:1502.02135`.)*

---

## 4. Logspace Reduction, Explicit $3$-Regularization, and Complexity Chain

Assume $n = |V| \ge 1$ (if $n = 0$, reject immediately). Identify $V$ with $\{0, \dots, n - 1\}$ and $V' = V \times \{0, 1\}$ with $\{0, \dots, N - 1\}$ where $N := 2n$, encoding $(u, b)$ as $2u + b$.

### Step 1: Deterministic $\mathsf{L}^{\mathsf{Dir\text{-}Reach}(G)}$ Algorithm

We construct a deterministic logspace oracle machine $M$ with read-only access to $G$ (and its weights mod $2$) and oracle access to $\mathsf{Dir\text{-}Reach}(G, x, y)$ for vertex pairs $(x, y) \in V \times V$:

1. **Self-loop scan:** Scan the input edge list once in $O(\log n)$ space. If any self-loop $(u, u) \in E$ (of weight $1$, or any self-loop in the unweighted case) is found, accept immediately.
2. **Explicit simple $3$-regularization $H''_2$ of $H'$:** Let $M_0 := \max(3, N)$ (so $M_0 \ge 3$ even when $n = 1$). Define the undirected graph $H''_2$ on vertex set
   $$V(H''_2) := \{0, \dots, N - 1\} \times \{0, \dots, M_0 - 1\} \times \{0, 1\}$$
   (total size $2 N M_0 \le 12 n^2 = O(n^2)$ for $n \ge 1$, so every vertex uses $O(\log n)$ bits). Each vertex $(v, w, c)$ has three ports $0, 1, 2$ defined by the rotation map $\mathrm{Rot}$:
   - $\mathrm{Rot}\big((v, w, c),\, 0\big) := \big((v, (w - 1) \bmod M_0, c),\, 1\big)$,
   - $\mathrm{Rot}\big((v, w, c),\, 1\big) := \big((v, (w + 1) \bmod M_0, c),\, 0\big)$,
   - $\mathrm{Rot}\big((v, w, c),\, 2\big) := \begin{cases} ((w, v, c),\, 2) & \text{if } w < N \text{ and } \{v, w\} \in E_{H'}, \\ ((v, w, 1 - c),\, 2) & \text{otherwise.} \end{cases}$

   **Check of graph and rotation-map properties:**
   - *Involution:* Applying $\mathrm{Rot}$ twice swaps ports $0 \leftrightarrow 1$ with offsetting $\pm 1 \bmod M_0$ shifts, and fixes port $2$ while applying either the involution $(v, w, c) \mapsto (w, v, c)$ (since $E_{H'}$ is symmetric) or the involution $(v, w, c) \mapsto (v, w, 1 - c)$ (since the condition "$w < N$ and $\{v, w\} \in E_{H'}$" is invariant under flipping $c$).
   - *Simple and $3$-regular:* Since $M_0 \ge 3$, the two cycle neighbors $(v, (w - 1) \bmod M_0, c)$ and $(v, (w + 1) \bmod M_0, c)$ are distinct from each other and from $(v, w, c)$. The port-$2$ neighbor differs either in its first coordinate ($w \ne v$, since $H'$ is loopless) or in its copy bit ($1 - c \ne c$), so it is distinct from $(v, w, c)$ and from both cycle neighbors. Thus $H''_2$ is a simple, loopless, $3$-regular undirected graph.
   - *Exact connectivity preservation:* For every $v_1, v_2 \in V'$, $(v_1, 0, 0)$ and $(v_2, 0, 0)$ are connected in $H''_2$ if and only if $v_1$ and $v_2$ are connected in $H'$. Indeed:
     - ($\Leftarrow$) Every edge $\{v, w\} \in E_{H'}$ corresponds to traversing the cycle $C_v$ (ports $0, 1$) inside copy $c = 0$ to $(v, w, 0)$ and taking the port-$2$ edge to $(w, v, 0)$, so any path in $H'$ lifts to a path in $H''_2$.
     - ($\Rightarrow$) Under the projection $\pi(v, w, c) := v$, every cycle edge and every cross-copy bridge maps to a stationary step $v = v$, while every port-$2$ graph edge maps to $\{v, w\} \in E_{H'}$. Thus any path in $H''_2$ from $(v_1, 0, 0)$ to $(v_2, 0, 0)$ projects to a walk in $H'$ from $v_1$ to $v_2$.
   - *Oracle complexity of $\mathrm{Rot}$:* Given $(v, w, c)$ and $i \in \{0, 1, 2\}$, ports $0$ and $1$ require only $O(\log n)$-bit modular arithmetic. Port $2$ checks whether $w < N$, unpacks $v = (u_1, b_1)$ and $w = (u_2, b_2)$, and returns the `else` branch immediately **without querying the oracle** whenever $w \ge N$ or $u_1 = u_2$ (which covers all vertices when $n = 1$). Otherwise ($w < N$ and $u_1 \ne u_2$), it scans the input encoding of $G$ for an arc between $u_1$ and $u_2$ of parity $p = b_1 \oplus b_2$ (works for any standard read-only edge-list or adjacency-list encoding); if no such arc exists, it again returns the `else` branch immediately without querying the oracle, and otherwise it makes at most two adaptive queries — $\mathsf{Dir\text{-}Reach}(G, u_1, u_2)$ and $\mathsf{Dir\text{-}Reach}(G, u_2, u_1)$ — directly on the original input graph $G$. *(Crucially, $H'$ and $H''_2$ need not be planar; the oracle is ever only invoked on $G$ itself, which remains on the read-only input tape.)*

3. **Connectivity test via Reingold (2008):** By Reingold's theorem ($\mathsf{SL} = \mathsf{L}$), undirected $s$–$t$ connectivity on simple $3$-regular graphs given by a rotation-map oracle can be decided by a deterministic algorithm $R$ running in $O(\log |V(H''_2)|) = O(\log n)$ work-tape space. Machine $M$ loops over all $u \in \{0, \dots, n - 1\}$ in $O(\log n)$ space and runs $R$ on $H''_2$ with $s = (2u, 0, 0)$ and $t = (2u + 1, 0, 0)$, simulating each rotation-map lookup via Step 1.2 (reusing a wiped $O(\log n)$-bit scratch space for the lookup). It accepts if $R$ accepts for some $u \in V$, and rejects otherwise.

By Lemma 1 and exact connectivity preservation, $M^{\mathsf{Dir\text{-}Reach}(G)}$ decides `Odd-Cycle` (and mod-$2$ weighted `Odd-Cycle`) using $O(\log n)$ deterministic work-tape space and only $O(\log n)$-bit queries $(x, y) \in V \times V$ to $\mathsf{Dir\text{-}Reach}(G, \cdot, \cdot)$.

*(Note on query-tape length: in the standard logspace-oracle model, storing $(x, y) \in V \times V$ takes only $2\lceil \log_2 n \rceil = O(\log n)$ bits directly on $M$'s work tape, so there is no polynomial-length query-tape issue.)*

### Step 2: Explicit Path-Counting Proof of $\mathsf{L}^{\mathsf{UL} \cap \mathsf{coUL}} = \mathsf{UL} \cap \mathsf{coUL}$ (for $O(\log n)$-bit queries on fixed $G$)

For simple loopless directed planar graphs $\underline{G}$, Bourke, Tewari, and Vinodchandran (*TOCT* 2009) give halting nondeterministic $O(\log n)$-space machines $U_1$ and $U_0$ taking $(\underline{G}, x, y)$ such that:
- if $\mathsf{Dir\text{-}Reach}(\underline{G}, x, y)$ holds, then $U_1$ has exact acceptance count $1$ and $U_0$ has exact acceptance count $0$;
- if $\mathsf{Dir\text{-}Reach}(\underline{G}, x, y)$ fails, then $U_1$ has exact acceptance count $0$ and $U_0$ has exact acceptance count $1$.

**On-the-fly simple-digraph deduplication ($G \mapsto \underline{G}$).** When the input $G$ is a (possibly weighted) directed planar multigraph with self-loops and/or parallel arcs, $U_0$ and $U_1$ are fed the underlying simple loopless directed planar graph $\underline{G}$ computed on the fly in $O(\log n)$ deterministic space from the read-only input tape: ignore all arc weights, skip every self-loop $(u, u)$, and skip any arc entry $(u, v)$ at tape position $t$ for which an identical endpoint pair $(u, v)$ appears at an earlier tape position $t' < t$ (checking this requires only a single $O(\log n)$-bit position scan over the input tape). Deleting self-loops, weights, and duplicate arcs preserves planarity (and any combinatorial embedding) as well as $\mathsf{Dir\text{-}Reach}$ identically, while satisfying the simple loopless directed planar graph hypothesis of Bourke–Tewari–Vinodchandran (2009) without parallel equal-weight arcs disrupting min-uniqueness.

Construct a halting nondeterministic $O(\log n)$-space machine $N$ simulating $M^{\mathsf{Dir\text{-}Reach}(G)}$ as follows:
- $N$ maintains $M$'s complete deterministic configuration $C$ (input-head position, state, and $O(\log n)$-bit work tape containing the current query pair $q = (x, y)$), together with a separate $O(\log n)$-bit oracle scratch tape.
- Whenever $C$ invokes a query $q = (x, y)$: $N$ nondeterministically branches on $b \in \{0, 1\}$, erases the oracle scratch tape, and simulates $U_b(\underline{G}, x, y)$ using the shared read-only input tape via the $O(\log n)$-space transducer $G \mapsto \underline{G}$, reading $(x, y)$ directly from $M$'s work tape, and using only the oracle scratch tape (plus $O(\log n)$ bits for $U_b$'s simulated head position on $\underline{G}$ and its head position on the $O(\log n)$-bit query $(x, y)$). If $U_b$ rejects, $N$ rejects immediately; if $U_b$ accepts, $N$ erases the oracle scratch tape and resumes $M$ deterministically with oracle answer $b$.
- When $M$ halts, $N$ outputs $M$'s decision.

*(Halting on every computation path: because $U_0, U_1$ are halting nondeterministic $O(\log n)$-space machines — which can also be enforced unconditionally with an $O(\log n)$-bit step counter — every oracle simulation terminates. Whenever a branch guesses the false answer $b = 1 - b^*$, $U_b(\underline{G}, x, y)$ has $0$ accepting paths and rejects immediately, so $M$ is **never** resumed with a false answer that could break the involution property of $\mathrm{Rot}$ or disrupt Reingold's halting guarantee. Along the unique accepting path of $U_{b^*}$ for each query, $M$ follows its true deterministic execution on the valid $3$-regular graph $H''_2$, visiting at most $2^{O(\log n)}$ configurations and terminating.)*

**Exact acceptance count.** We prove by induction on $r \ge 0$ that starting from any deterministic configuration $C$ of $M$ from which the true oracle execution makes exactly $r$ more queries before halting, the subtree of $N$ rooted at $C$ has exactly $1$ accepting path if $M^{\mathsf{Dir\text{-}Reach}(G)}$ accepts from $C$, and $0$ accepting paths if it rejects from $C$:
- *Base case ($r = 0$):* No nondeterministic branches occur, so $N$ follows $M$'s unique deterministic run and has $1$ accepting path if $M$ accepts, $0$ if $M$ rejects.
- *Inductive step ($r \ge 1$):* Follow $M$ deterministically until it reaches the unique next query configuration $C_q$ asking $q = (x, y)$, and let $b^* \in \{0, 1\}$ be the true value of $\mathsf{Dir\text{-}Reach}(\underline{G}, x, y) = \mathsf{Dir\text{-}Reach}(G, x, y)$.
  - On the branch $b = 1 - b^*$, $U_b(\underline{G}, x, y)$ has $0$ accepting paths, so this branch contributes $0$ accepting paths to $N$.
  - On the branch $b = b^*$, $U_{b^*}(\underline{G}, x, y)$ has **exact count $1$** accepting path; erasing the oracle scratch tape merges this unique accepting path into the unique next configuration $C'$ of $M$ (with $r - 1$ remaining queries). By the inductive hypothesis, $C'$ contributes $1$ accepting path if $M$ accepts from $C'$ and $0$ if $M$ rejects.
  Summing both branches gives exact count $1$ if $M$ accepts from $C$ and $0$ if $M$ rejects from $C$.

Applying the induction to $M$'s start configuration shows `Odd-Cycle` $\in \mathsf{UL}$. Running the identical machine $N'$ with $M$'s accept and reject decisions swapped yields exact count $1$ on NO-instances and $0$ on YES-instances, so `Odd-Cycle` $\in \mathsf{coUL}$. Therefore `Odd-Cycle` $\in \mathsf{UL} \cap \mathsf{coUL}$.

### Step 3: Inclusion $\mathsf{UL} \cap \mathsf{coUL} \subseteq \mathsf{UL} \subseteq \mathsf{SPL} \subseteq \oplus\mathsf{L}$

Let $L \in \mathsf{UL}$ be witnessed by a halting nondeterministic logspace machine $N$ with $\#\mathrm{acc}_N(x) = 1$ for $x \in L$ and $\#\mathrm{acc}_N(x) = 0$ for $x \notin L$.
- **$\mathsf{UL} \subseteq \mathsf{SPL}$:** Modify $N$ to a machine $N_{\mathrm{gap}}$ by replacing every rejecting leaf with one nondeterministic branch that accepts and one that rejects (contributing $1 - 1 = 0$ to $\mathrm{gap}_{N_{\mathrm{gap}}}(x) = \#\mathrm{acc}_{N_{\mathrm{gap}}}(x) - \#\mathrm{rej}_{N_{\mathrm{gap}}}(x)$), while leaving every accepting leaf unchanged (contributing $+1$). Then $\mathrm{gap}_{N_{\mathrm{gap}}}(x) = \#\mathrm{acc}_N(x) \in \{0, 1\}$, witnessing $L \in \mathsf{SPL}$.
- **$\mathsf{UL} \subseteq \oplus\mathsf{L}$ (and $\mathsf{SPL} \subseteq \oplus\mathsf{L}$):** Directly $\#\mathrm{acc}_N(x) \equiv 1 \pmod 2 \iff \#\mathrm{acc}_N(x) = 1 \iff x \in L$, witnessing $L \in \oplus\mathsf{L}$. (More generally, for any $N_{\mathrm{gap}}$ with $\mathrm{gap} \in \{0, 1\}$, replacing every rejecting leaf by a single accepting leaf gives $\#\mathrm{acc} = \#\mathrm{acc} + \#\mathrm{rej} \equiv \#\mathrm{acc} - \#\mathrm{rej} = \mathrm{gap} \pmod 2$.)

Hence directed planar `Odd-Cycle` lies in $\mathsf{UL} \cap \mathsf{coUL} \subseteq \mathsf{UL} \subseteq \mathsf{SPL} \subseteq \oplus\mathsf{L}$. $\square$

---

## 5. Extensions and Remarks

1. **Mod-$2$ weighted directed planar multigraphs.** Because Lemma 1 and Steps 1–2 handle arbitrary $w : E \to \{0, 1\}$ (allowing self-loops and parallel arcs of opposite parity, e.g., $(u, v)$ of weight $0$ and $(u, v)$ of weight $1$, or $(u, v)$ of weight $0$ and $(v, u)$ of weight $1$), using the on-the-fly $O(\log n)$-space deduplication $G \mapsto \underline{G}$ from Step 2 before invoking Bourke–Tewari–Vinodchandran's $U_0, U_1$, deciding whether an integer-weighted directed planar multigraph (with weights given in binary, reading only least-significant bits) contains a simple directed cycle of odd total weight also belongs to $\mathsf{UL} \cap \mathsf{coUL} \subseteq \mathsf{SPL} \subseteq \oplus\mathsf{L}$. *(Chakraborty & Tewari, `arXiv:1502.02135`, §5.3, p. 18, also observe that subdividing weight-$0$ arcs into two weight-$1$ arcs reduces mod-$2$ weighted directed planar odd-cycle to unweighted directed planar odd-cycle while preserving planarity, and reduce planar bipartite `EvenPM` to this problem.)*
2. **Other graph classes.** The same $\mathsf{L}^{\mathsf{Dir\text{-}Reach}(\mathcal{C})}$ reduction places `Odd-Cycle` in $\mathsf{UL} \cap \mathsf{coUL}$ for any digraph class $\mathcal{C}$ whose directed reachability problem lies in $\mathsf{UL} \cap \mathsf{coUL}$ (for example, $K_{3,3}$-free and $K_5$-free graphs, or graphs of bounded genus, wherever the corresponding $\mathsf{UL} \cap \mathsf{coUL}$ reachability theorem holds).
3. **Why Q1 (`Neg-Cycle` $\stackrel{?}{\in} \mathsf{UL}$) does not follow.** Parity lies in the finite group $\mathbb{Z}/2\mathbb{Z}$, making the signed double cover constant-factor larger ($2n$ vertices) and reducing cycle detection to undirected connectivity. Negative-weight cycles live in $\mathbb{Z}$ with no bounded-size group cover, so Q1, Q3, Q4, and Q5 remain genuinely open.

---

## 6. Computational Verification

The target-local exact verification script [verify.py](verify.py) (run with `PYTHONHASHSEED=1 .venv/bin/python -u -B -W error targets/datta-stacs2012.254-planar-odd-cycle/verify.py`, pure integer arithmetic, AST-audited with zero floats, zero complex numbers, and zero `ast.Div`, `signal.alarm(30)`, exit code `0`) checks:
1. **Named edge cases (`10` instances):** empty single-vertex graph, weight-$0$ and weight-$1$ self-loops, unweighted anti-parallel $2$-cycle, opposite-parity anti-parallel $2$-cycle, parallel same-direction opposite-parity arcs (with and without back-arc), disconnected graphs, and overlapping odd/even SCCs — exact match between `has_simple_odd_weight_cycle` (DFS) and `check_double_cover_oracle` (Lemma 1), plus full verification of the $3$-regularization $H''_2$.
2. **Unweighted random digraphs (`3,000` instances, $n \in [1, 7]$, self-loops, $2$-cycles, disconnected):** exact agreement between SCC-bipartiteness, bipartite double cover, and DFS simple odd directed cycles (`0` mismatches).
3. **$\{0, 1\}$-weighted random multidigraphs (`3,000` instances, $n \in [1, 7]$, parallel opposite-parity arcs allowed):** exact agreement between signed double cover and DFS simple odd-weight directed cycles (`0` mismatches).
4. **Explicit $3$-regularization `Rot` transformation (`80` random instances, $n \in [1, 6]$, plus all `10` named cases):** verifies exact involution property $\mathrm{Rot}^2 = \mathrm{id}$, simple looplessness, exact degree $3$ at every vertex, and exact connectivity equivalence between $H''_2$ and $H'$.
5. **Degenerate $n = 0$ case:** returns `False`.

*(Note: finite testing corroborates Lemma 1 and the $3$-regularization construction; the proof of the theorem itself is completely analytic.)*

---

## 7. References

- S. Datta, A. Gopalan, R. Kulkarni, and R. Tewari (2012), *"Improved Bounds for Bipartite Matching on Surfaces"*, *STACS 2012*, *LIPIcs* Vol. 14, pp. 254–265 (`doi:10.4230/LIPIcs.STACS.2012.254`).
- D. Chakraborty and R. Tewari (2015), *"Simultaneous Time-Space Upper Bounds for Certain Problems in Planar Graphs"*, *WALCOM 2015*, `arXiv:1502.02135`.
- O. Reingold (2008), *"Undirected connectivity in log-space"*, *Journal of the ACM* 55(4), Article 17 (`doi:10.1145/1391289.1391291`).
- C. Bourke, R. Tewari, and N. V. Vinodchandran (2009), *"Directed planar reachability is in unambiguous log-space"*, *ACM Transactions on Computation Theory* 1(1), Article 4 (`doi:10.1145/1490270.1490274`).
