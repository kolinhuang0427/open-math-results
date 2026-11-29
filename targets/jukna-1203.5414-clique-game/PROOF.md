# Proof: Explicit Polynomial Lower Bound $\mathrm{c}(G_n) = \Omega(n^{1/20}) \gg \log^2 n$ for Jukna's Clique Game

- **Target:** [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/jukna-1203.5414-clique-game/TARGET.md) (`jukna-1203.5414-clique-game`)
- **Primary Source:** Stasys Jukna, *"Clique problem, cutting plane proofs and communication complexity"*, `arXiv:1203.5414v2` (`cliq-archiv.tex`, 15 Apr 2012) / ECCC `TR12-039` / *Information Processing Letters* 112(20):772–777 (2012), doi:`10.1016/j.ipl.2012.07.003`, §1 (`L69–160`) and §5 (`L566–576`); also Jukna, *Boolean Function Complexity: Advances and Frontiers* (Springer, 2012), Ch. 19, Research Problem 19.12.
- **Verdict:** **YES** — explicitly and unconditionally, with a **polynomial** lower bound $\mathrm{c}(G_n) > \frac{1}{3} n^{1/20} \gg \log_2^2 n$ for every integer $n \ge n(2) = 36\,249\,494\,400$ (and $\mathrm{c}(G_{N,k}) = \Omega(n^{1/10} / (\log n)^{1/5})$ via Alon–Boppana 1987).
- **Exact Verification Script:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/jukna-1203.5414-clique-game/verify.py) (exact integer/rational arithmetic, zero floating point, prints `PASS`).

---

## 1. Exact Primary-Source Statement & Definitions

From Jukna (`arXiv:1203.5414v2`, `cliq-archiv.tex` §1 `L106–119` & §5 `L569–575`; identical in `ECCC TR12-039`):

> "To avoid trivialities, we will assume (without mentioning this) that our graphs have no complete stars, that is, vertices adjacent to all remaining vertices---such vertices can be ignored."
>
> "**Clique Game on $G=(V,E)$:** Alice gets a set $a\subseteq V$ on vertices, Bob gets a set $b\subseteq V$ of vertices such that $a\cap b=\emptyset$ and $|a|+|b|>\omega(G)$. The goal is to find a nonedge of $G$ lying within $a\cup b$. Again, this nonedge must be known to both players. Let $\mathrm{c}(G)$ denote the communication complexity of the clique game on $G$."
>
> "However, the case of the Maximum Clique problem remains unclear. Do $n$-vertex graphs $G$ requiring $\mathrm{c}(G)\gg \log^2 n$ bits of communication in the clique game exist? We have only shown that $\mathrm{c}(G)=O(\log n)$ holds for a lot of graphs, and that this number of communicated bits is enough for all graphs in the relaxed clique game (which is no more related to cutting plane proofs)."

**Notation convention:** Jukna's `cliq-archiv.tex` defines `\cc{G}` to render as $\mathrm{c}(G)$ (written $\operatorname{cc}(G)$ in `TARGET.md`). We write $\mathrm{c}(G)$ for the worst-case deterministic two-party communication complexity (in bits) of the Clique Game on $G = (V, E)$, where $\omega(G)$ denotes the maximum clique size of $G$ and $\alpha(H)$ denotes the maximum independent set size of $H$. A graph is *star-free* if it has no universal vertex (no vertex adjacent to all other vertices). For an integer $m \ge 1$, we write $[m] := \{1, 2, \dots, m\}$.

**Main Theorem (Theorem 1).** *For every integer $n \ge n_0 := 36\,249\,494\,400$, there exists an explicit, star-free $n$-vertex graph $G_n$ whose Clique Game deterministic communication complexity satisfies*
$$\mathrm{c}(G_n) > \frac{1}{3}\, n^{1/20}.$$
*In particular, $\mathrm{c}(G_n) / \log_2^2 n \to +\infty$ as $n \to \infty$ (with $\mathrm{c}(G_n) > \log_2^2 n$ for all $n \ge 2^{400}$), answering Jukna's open question affirmatively with a polynomial lower bound. Moreover, the same lower bound $\mathrm{c}_{V_A, V_B}(G_n) > \frac{1}{3} n^{1/20}$ already holds when inputs are restricted to a fixed vertex bipartition $V(G_n) = V_A \sqcup V_B$ and disjoint cliques $a \subseteq V_A$, $b \subseteq V_B$ with $|a| + |b| = \omega(G_n) + 1$.*

**Corollary 1 (Fixed-Graph Maximum Clique Tree-like Cutting Planes Lower Bound).** *For every integer $n \ge n_0$ and every $W \ge 1$, every tree-like Cutting Planes refutation of the fixed-graph Maximum Clique system*
$$\mathrm{Cl}(G_n) \cup \Bigl\{\sum_{v \in V(G_n)} x_v \ge \omega(G_n) + 1\Bigr\}$$
*(where $\mathrm{Cl}(G_n) = \{x_u + x_v \le 1 : \{u, v\} \notin E(G_n)\} \cup \{x_v \ge 0 : v \in V(G_n)\}$, optionally augmented with $x_v \le 1$) whose integer coefficients lie in $[-W, W]$ has at least*
$$S \ge \left(\frac{4}{3}\right)^{\frac{n^{1/20}}{3(\lceil \log_2(2nW + 1) \rceil + 1)} - 1} = 2^{\Omega\!\left(n^{1/20}/\log(nW)\right)}$$
*lines. In particular, every polynomial-weight tree-like Cutting Planes refutation requires subexponential size $2^{\Omega(n^{1/20}/\log n)}$.*

The proofs of Theorem 1 and Corollary 1 below are **100% self-contained from first principles** (requiring no external circuit or proof-complexity black boxes).

---

## 2. Construction of the Pair-Conflict Graph $G_{N, k}$

Fix integers $N \ge k \ge 3$. We first construct an explicit complement graph $H_{N, k} = (V, E_H)$ and then define $G_{N, k} := \overline{H_{N, k}} = (V, \binom{V}{2} \setminus E_H)$.

### 2.1 Vertex Set

Let $V := V_A \sqcup V_B$ be the disjoint union of $M := \binom{k}{2} + \binom{N}{2}$ vertex blocks:

1. **Alice's $\binom{k}{2}$ blocks $A_{i, j}$ ($1 \le i < j \le k$):**
   $$A_{i, j} := \bigl\{(A, i, j, p, q) : 1 \le p < q \le N\bigr\}, \qquad |A_{i, j}| = \binom{N}{2}, \qquad V_A := \bigsqcup_{1 \le i < j \le k} A_{i, j}.$$
   Intuitively, $(A, i, j, p, q) \in A_{i, j}$ represents the partial assignment $i \mapsto p$, $j \mapsto q$ of a strictly increasing function $f : [k] \to [N]$.

2. **Bob's $\binom{N}{2}$ blocks $B_{p, q}$ ($1 \le p < q \le N$):**
   $$B_{p, q} := \bigl\{(B, p, q, c_1, c_2) : c_1, c_2 \in [k - 1]\bigr\}, \qquad |B_{p, q}| = (k - 1)^2, \qquad V_B := \bigsqcup_{1 \le p < q \le N} B_{p, q}.$$
   Intuitively, $(B, p, q, c_1, c_2) \in B_{p, q}$ represents the partial assignment $p \mapsto c_1$, $q \mapsto c_2$ of a coloring $\chi : [N] \to [k - 1]$.

The total number of vertices is
$$n(N, k) := |V| = \binom{k}{2}\binom{N}{2} + \binom{N}{2}(k - 1)^2 = \binom{N}{2}\!\left(\binom{k}{2} + (k - 1)^2\right) = \frac{N(N-1)(k-1)(3k-2)}{4}. \tag{1}$$

### 2.2 Edge Set of $H_{N, k}$ (Nonedges of $G_{N, k}$)

Two distinct vertices $u, v \in V$ are adjacent in $H_{N, k}$ (equivalently, $\{u, v\} \notin E(G_{N, k})$ is a nonedge of $G_{N, k}$) if and only if one of the following three conflict conditions holds:

1. **Alice-internal conflict ($u, v \in V_A$):** Writing $u = (A, i_1, j_1, p_1, q_1)$ and $v = (A, i_2, j_2, p_2, q_2)$ with associated partial maps $\phi_1 : \{i_1, j_1\} \to [N]$ ($\phi_1(i_1) = p_1$, $\phi_1(j_1) = q_1$) and $\phi_2 : \{i_2, j_2\} \to [N]$ ($\phi_2(i_2) = p_2$, $\phi_2(j_2) = q_2$), put $\{u, v\} \in E_H$ iff
   $$(i_1, j_1) = (i_2, j_2) \qquad \text{or} \qquad \exists\, r \in \{i_1, j_1\} \cap \{i_2, j_2\}\text{ with }\phi_1(r) \neq \phi_2(r).$$
   In particular, each block $A_{i, j}$ is a clique in $H_{N, k}$.

2. **Bob-internal conflict ($u, v \in V_B$):** Writing $u = (B, p_1, q_1, c_{1,1}, c_{1,2})$ and $v = (B, p_2, q_2, c_{2,1}, c_{2,2})$ with associated partial maps $\psi_1 : \{p_1, q_1\} \to [k - 1]$ ($\psi_1(p_1) = c_{1,1}$, $\psi_1(q_1) = c_{1,2}$) and $\psi_2 : \{p_2, q_2\} \to [k - 1]$ ($\psi_2(p_2) = c_{2,1}$, $\psi_2(q_2) = c_{2,2}$), put $\{u, v\} \in E_H$ iff
   $$(p_1, q_1) = (p_2, q_2) \qquad \text{or} \qquad \exists\, r \in \{p_1, q_1\} \cap \{p_2, q_2\}\text{ with }\psi_1(r) \neq \psi_2(r).$$
   In particular, each block $B_{p, q}$ is a clique in $H_{N, k}$.

3. **Cross conflict ($u \in V_A$, $v \in V_B$):** Writing $u = (A, i, j, p, q)$ and $v = (B, p', q', c_1, c_2)$, put $\{u, v\} \in E_H$ iff
   $$(p, q) = (p', q') \qquad \text{and} \qquad c_1 = c_2.$$

Finally, let $G_{N, k} := \overline{H_{N, k}}$.

**Star-freeness:** Since $N \ge k \ge 3$, every block $A_{i, j}$ is a clique in $H_{N, k}$ of size $\binom{N}{2} \ge 3$ and every block $B_{p, q}$ is a clique in $H_{N, k}$ of size $(k - 1)^2 \ge 4$. Hence every vertex has degree at least $2$ in $H_{N, k}$ (i.e., at least $2$ non-neighbors in $G_{N, k}$), so **$G_{N, k}$ has no universal vertex (is star-free)**.

---

## 3. Exact Clique Number and Karchmer–Wigderson Reduction

### Lemma 1 (Exact Clique Number of $G_{N, k}$)
*For all integers $N \ge k \ge 3$, with $M = \binom{k}{2} + \binom{N}{2}$, we have*
$$\omega(G_{N, k}) = \alpha(H_{N, k}) = M - 1.$$

**Proof.** Since $G_{N, k} = \overline{H_{N, k}}$, cliques in $G_{N, k}$ are precisely independent sets in $H_{N, k}$, so $\omega(G_{N, k}) = \alpha(H_{N, k})$.

*Upper bound ($\alpha(H_{N, k}) \le M - 1$):* The vertex set $V$ is partitioned into $M$ cliques of $H_{N, k}$ (the $\binom{k}{2}$ blocks $A_{i, j}$ and the $\binom{N}{2}$ blocks $B_{p, q}$), so every independent set $I$ of $H_{N, k}$ contains at most one vertex from each block, hence $|I| \le M$. Suppose for contradiction that $|I| = M$. Then $I$ contains a unique vertex $v_{i, j} = (A, i, j, p_{i, j}, q_{i, j}) \in A_{i, j}$ for every $1 \le i < j \le k$, and a unique vertex $w_{p, q} = (B, p, q, c_{p, q}^{(1)}, c_{p, q}^{(2)}) \in B_{p, q}$ for every $1 \le p < q \le N$.

- For each $r \in [k]$, since $k \ge 3$, there are $k - 1 \ge 2$ blocks $A_{i, j}$ containing index $r$. Any two such blocks share $r$, and because $I$ is independent in $H_{N, k}$, their chosen vertices must assign the same value to $r$ by Rule 1. Thus there is a well-defined function $f : [k] \to [N]$ such that $v_{i, j} = (A, i, j, f(i), f(j))$ for all $1 \le i < j \le k$. Because every tuple in $A_{i, j}$ satisfies $p < q$, we have $f(i) < f(j)$ whenever $1 \le i < j \le k$. In particular, $f(1) < f(2) < \dots < f(k)$, so $f$ is strictly increasing and hence injective.
- Symmetrically, for each $s \in [N]$, since $N \ge 3$, any two blocks $B_{p, q}$ containing $s$ share $s$, so Rule 2 and independence of $I$ yield a well-defined coloring $\chi : [N] \to [k - 1]$ such that $w_{p, q} = (B, p, q, \chi(p), \chi(q))$ for all $1 \le p < q \le N$.
- By the Pigeonhole Principle applied to the composition $\chi \circ f : [k] \to [k - 1]$, there exist indices $1 \le i < j \le k$ with $\chi(f(i)) = \chi(f(j))$. Setting $p := f(i)$ and $q := f(j)$, we have $1 \le p < q \le N$, and both $v_{i, j} = (A, i, j, p, q)$ and $w_{p, q} = (B, p, q, \chi(p), \chi(q))$ lie in $I$ with $\chi(p) = \chi(q)$. By Rule 3, $\{v_{i, j}, w_{p, q}\} \in E_H$, contradicting that $I$ is an independent set.

Thus $\alpha(H_{N, k}) \le M - 1$.

*Lower bound ($\alpha(H_{N, k}) \ge M - 1$):* Define $f(i) := i$ for all $i \in [k]$, and define $\chi : [N] \to [k - 1]$ by $\chi(1) := 1$, $\chi(2) := 1$, $\chi(r) := r - 1$ for $3 \le r \le k$, and $\chi(r) := 1$ for $k < r \le N$ (well-defined since $k \ge 3 \implies 1 \le r - 1 \le k - 1$). Let
$$I_0 := \bigl\{(A, i, j, i, j) : 1 \le i < j \le k,\; (i, j) \neq (1, 2)\bigr\} \;\cup\; \bigl\{(B, p, q, \chi(p), \chi(q)) : 1 \le p < q \le N\bigr\}.$$
Then $|I_0| = \bigl(\binom{k}{2} - 1\bigr) + \binom{N}{2} = M - 1$. No Alice-internal or Bob-internal conflict occurs in $I_0$ because $f$ and $\chi$ are well-defined functions and $I_0$ picks at most one vertex per block. For any cross pair $(A, i, j, i, j) \in I_0$ and $(B, p, q, \chi(p), \chi(q)) \in I_0$ with $(p, q) = (i, j)$, since $(i, j) \neq (1, 2)$ and $1 \le i < j \le k$, we must have $j \ge 3$; hence $\chi(j) = j - 1 \ge 2$, whereas $\chi(i) = 1$ if $i \in \{1, 2\}$ and $\chi(i) = i - 1 < j - 1$ if $i \ge 3$. In every case $\chi(i) \neq \chi(j)$, so no Rule 3 conflict occurs. Thus $I_0$ is an independent set in $H_{N, k}$ of size $M - 1$, proving $\alpha(H_{N, k}) = M - 1$. $\square$

---

### Definition (Monotone Clique-vs-Coloring Karchmer–Wigderson Game)
For integers $N \ge k \ge 3$, define the two-party search problem $\mathrm{KW}^+_{N, k}$:
- Alice receives a $k$-element subset $S \in \binom{[N]}{k}$ (representing the $N$-vertex graph $K_S$ whose edge set is $\binom{S}{2}$).
- Bob receives a coloring $\chi : [N] \to [k - 1]$ (representing the complete $(k - 1)$-partite graph $T_\chi$ on $[N]$ with edge set $\{\{p, q\} \in \binom{[N]}{2} : \chi(p) \neq \chi(q)\}$).
- The goal is for both players to output a common pair $\{p, q\} \in \binom{[N]}{2}$ such that $\{p, q\} \subseteq S$ and $\chi(p) = \chi(q)$ (i.e., an edge present in $K_S$ and absent from $T_\chi$).

Let $D(\mathrm{KW}^+_{N, k})$ denote the worst-case deterministic communication complexity (in bits) of $\mathrm{KW}^+_{N, k}$.

### Lemma 2 (Exact Zero-Overhead Reduction from $\mathrm{KW}^+_{N, k}$ to the Clique Game on $G_{N, k}$)
*For all integers $N \ge k \ge 3$,*
$$\mathrm{c}(G_{N, k}) \;\ge\; \mathrm{c}_{V_A, V_B}(G_{N, k}) \;\ge\; D(\mathrm{KW}^+_{N, k}),$$
*where $\mathrm{c}_{V_A, V_B}(G_{N, k})$ denotes the deterministic communication complexity of the Clique Game restricted to disjoint cliques $a \subseteq V_A$, $b \subseteq V_B$ with $|a| + |b| = \omega(G_{N, k}) + 1$.*

**Proof.** The first inequality is immediate because restricting valid inputs to cliques inside the fixed bipartition $V_A \sqcup V_B$ with $|a| + |b| = \omega(G_{N, k}) + 1$ can only decrease communication complexity.

For the second inequality, let $\Pi$ be any deterministic protocol of worst-case cost $c$ solving the restricted Clique Game on $G_{N, k}$. Given an input $(S, \chi)$ to $\mathrm{KW}^+_{N, k}$:
1. Alice lists $S$ in strictly increasing order as $f(1) < f(2) < \dots < f(k)$ and forms
   $$a(S) := \bigl\{(A, i, j, f(i), f(j)) : 1 \le i < j \le k\bigr\} \subseteq V_A.$$
   Since $f$ is strictly increasing, $a(S)$ picks exactly one vertex from each of the $\binom{k}{2}$ blocks $A_{i, j}$, and all partial maps agree with $f$. Hence $a(S)$ is an independent set in $H_{N, k}$, i.e., a clique in $G_{N, k}$ of size $|a(S)| = \binom{k}{2}$.
2. Bob forms
   $$b(\chi) := \bigl\{(B, p, q, \chi(p), \chi(q)) : 1 \le p < q \le N\bigr\} \subseteq V_B.$$
   Since $\chi$ is a well-defined function, $b(\chi)$ picks exactly one vertex from each of the $\binom{N}{2}$ blocks $B_{p, q}$ with no Bob-internal conflict, so $b(\chi)$ is a clique in $G_{N, k}$ of size $|b(\chi)| = \binom{N}{2}$.
3. Since $a(S) \subseteq V_A$ and $b(\chi) \subseteq V_B$ are disjoint and $|a(S)| + |b(\chi)| = \binom{k}{2} + \binom{N}{2} = M = \omega(G_{N, k}) + 1$ by Lemma 1, the pair $(a(S), b(\chi))$ is a valid input to $\Pi$.
4. Alice and Bob execute $\Pi$ on $(a(S), b(\chi))$ using at most $c$ bits. At termination, both players know a nonedge $\{u, v\} \notin E(G_{N, k})$ (i.e., an edge $\{u, v\} \in E_H$) lying within $a(S) \cup b(\chi)$.
5. Because $a(S)$ and $b(\chi)$ are both cliques in $G_{N, k}$, neither contains a nonedge of $G_{N, k}$; therefore one endpoint lies in $a(S)$ and the other in $b(\chi)$. Say $u = (A, i, j, p, q) \in a(S)$ and $v = (B, p', q', c_1, c_2) \in b(\chi)$. By Rule 3 of $H_{N, k}$, $(p, q) = (p', q')$ and $c_1 = c_2$. Since $u \in a(S)$, we have $\{p, q\} = \{f(i), f(j)\} \subseteq S$ with $p < q$; since $v \in b(\chi)$, we have $\chi(p) = c_1 = c_2 = \chi(q)$. Both players know $\{u, v\}$, hence both output the valid answer $\{p, q\}$ to $\mathrm{KW}^+_{N, k}$ with zero additional communication.

Thus $D(\mathrm{KW}^+_{N, k}) \le c$, proving $\mathrm{c}_{V_A, V_B}(G_{N, k}) \ge D(\mathrm{KW}^+_{N, k})$. $\square$

---

## 4. Self-Contained Lower Bound for $D(\mathrm{KW}^+_{N, k})$

We now prove an explicit polynomial lower bound on $D(\mathrm{KW}^+_{N, k})$ completely from first principles via three elementary lemmas: Karchmer–Wigderson protocol-to-formula translation (Lemma 3), the non-uniform Erdős–Rado Sunflower Lemma (Lemma 4), and Razborov / Alon–Boppana monotone circuit approximation (Lemma 5).

### Lemma 3 (Protocol-Tree to Monotone Circuit / Formula Translation; Karchmer–Wigderson 1990)
*If $D(\mathrm{KW}^+_{N, k}) \le c$, then there exists a monotone Boolean circuit (in fact, a monotone De Morgan formula) $F$ over the $\binom{N}{2}$ edge variables $\{x_e : e \in \binom{[N]}{2}\}$, using $S \le 2^c - 1$ binary fan-in-2 $\{\vee, \wedge\}$ gates (and no constants), such that $F(K_S) = 1$ for every $S \in \binom{[N]}{k}$ and $F(T_\chi) = 0$ for every $\chi : [N] \to [k - 1]$.*

**Proof.** Let $\Pi$ be a deterministic protocol tree for $\mathrm{KW}^+_{N, k}$ of worst-case depth at most $c$. Each node $v$ of $\Pi$ corresponds to a combinatorial rectangle $\mathcal{S}_v \times \mathcal{X}_v \subseteq \binom{[N]}{k} \times [k - 1]^N$ of inputs reaching $v$. First prune empty branches top-down from the root: whenever an internal node $v$ with $\mathcal{S}_v \times \mathcal{X}_v \neq \emptyset$ has a child $v_b$ ($b \in \{0, 1\}$) with $\mathcal{S}_{v_b} = \emptyset$ or $\mathcal{X}_{v_b} = \emptyset$, bypass $v$ and recurse directly on its nonempty sibling $v_{1-b}$. Since the root starts with $\mathcal{S}_{\text{root}} \times \mathcal{X}_{\text{root}} \neq \emptyset$, pruning preserves correctness on all inputs, never increases tree depth (still $\le c$, hence total leaf count $L(\text{root}) \le 2^c$), and guarantees $\mathcal{S}_v \neq \emptyset$ and $\mathcal{X}_v \neq \emptyset$ at every remaining node $v$.

We construct by structural induction on each node $v$ of the pruned tree a monotone De Morgan formula $F_v$ with $L(v)$ leaves and $L(v) - 1$ binary $\{\vee, \wedge\}$ gates (where $L(v)$ is the number of leaves in the subtree rooted at $v$) such that $F_v(K_S) = 1$ for all $S \in \mathcal{S}_v$ and $F_v(T_\chi) = 0$ for all $\chi \in \mathcal{X}_v$:

- **Base case ($v$ is a leaf):** Since $\mathcal{S}_v \times \mathcal{X}_v \neq \emptyset$, the protocol outputs a valid edge $e = \{p, q\} \in \binom{[N]}{2}$ at $v$. Set $F_v := x_e$ ($1$ leaf, $0$ gates). For every $(S, \chi) \in \mathcal{S}_v \times \mathcal{X}_v$, correctness of $\Pi$ ensures $e \subseteq S$ (hence $x_e(K_S) = 1$) and $\chi(p) = \chi(q)$ (hence $x_e(T_\chi) = 0$).
- **Alice speaks at $v$:** Alice's bit partitions $\mathcal{S}_v = \mathcal{S}_{v_0} \sqcup \mathcal{S}_{v_1}$ while $\mathcal{X}_{v_0} = \mathcal{X}_{v_1} = \mathcal{X}_v$. Set $F_v := F_{v_0} \vee F_{v_1}$. For any $S \in \mathcal{S}_v$, $S \in \mathcal{S}_{v_b}$ for some $b \in \{0, 1\}$, so $F_{v_b}(K_S) = 1 \implies F_v(K_S) = 1$. For any $\chi \in \mathcal{X}_v$, $F_{v_0}(T_\chi) = F_{v_1}(T_\chi) = 0 \implies F_v(T_\chi) = 0$. The gate count is $(L(v_0) - 1) + (L(v_1) - 1) + 1 = L(v) - 1$.
- **Bob speaks at $v$:** Bob's bit partitions $\mathcal{X}_v = \mathcal{X}_{v_0} \sqcup \mathcal{X}_{v_1}$ while $\mathcal{S}_{v_0} = \mathcal{S}_{v_1} = \mathcal{S}_v$. Set $F_v := F_{v_0} \wedge F_{v_1}$. For any $S \in \mathcal{S}_v$, $F_{v_0}(K_S) = F_{v_1}(K_S) = 1 \implies F_v(K_S) = 1$. For any $\chi \in \mathcal{X}_v$, $\chi \in \mathcal{X}_{v_b}$ for some $b \in \{0, 1\}$, so $F_{v_b}(T_\chi) = 0 \implies F_v(T_\chi) = 0$. The gate count is $L(v) - 1$.

Taking $F := F_{\text{root}}$ gives a monotone circuit with $S = L(\text{root}) - 1 \le 2^c - 1$ binary gates separating all $K_S$ from all $T_\chi$. $\square$

---

### Lemma 4 (Non-Uniform Erdős–Rado Sunflower Lemma)
*Let $\ell \ge 0$ and $p \ge 2$ be integers. Let $\mathcal{F}$ be a family of distinct subsets of $[N]$, each of cardinality at most $\ell$. If $|\mathcal{F}| > (p - 1)^\ell \ell!$, then $\mathcal{F}$ contains a **$p$-sunflower**: $p$ distinct sets $X_1, \dots, X_p \in \mathcal{F}$ such that $X_i \cap X_j = C$ for all $1 \le i < j \le p$ (for some common core $C \subseteq [N]$).*

**Proof.** We induct on $\ell \ge 0$.
- **Base case ($\ell = 0$):** Every subset of cardinality at most $0$ equals $\emptyset$, so $|\mathcal{F}| \le 1 = (p - 1)^0 0!$; the hypothesis $|\mathcal{F}| > 1$ holds vacuously.
- **Inductive step ($\ell \ge 1$):** Assume the lemma holds for $\ell - 1$, and let $|\mathcal{F}| > (p - 1)^\ell \ell!$.
  - *Case A ($\emptyset \notin \mathcal{F}$):* Let $\mathcal{M} = \{Y_1, \dots, Y_r\} \subseteq \mathcal{F}$ be a maximal collection of pairwise disjoint sets in $\mathcal{F}$. If $r \ge p$, then any $p$ sets of $\mathcal{M}$ form a $p$-sunflower with core $C = \emptyset$. Otherwise $r \le p - 1$, and every $X \in \mathcal{F}$ intersects $U := \bigcup_{i=1}^r Y_i$. Since $1 \le |U| \le r\ell \le (p - 1)\ell$, by averaging some $u \in U$ belongs to strictly more than
    $$\frac{|\mathcal{F}|}{|U|} > \frac{(p - 1)^\ell \ell!}{(p - 1)\ell} = (p - 1)^{\ell - 1}(\ell - 1)!$$
    sets of $\mathcal{F}$. Removing $u$ from those sets yields a family $\mathcal{F}_u := \{X \setminus \{u\} : X \in \mathcal{F},\; u \in X\}$ of distinct subsets of size at most $\ell - 1$ with $|\mathcal{F}_u| > (p - 1)^{\ell - 1}(\ell - 1)!$. By the induction hypothesis, $\mathcal{F}_u$ contains a $p$-sunflower $Z_1, \dots, Z_p$ with core $C'$; then $Z_1 \cup \{u\}, \dots, Z_p \cup \{u\} \in \mathcal{F}$ is a $p$-sunflower with core $C' \cup \{u\}$.
  - *Case B ($\emptyset \in \mathcal{F}$):* Let $\mathcal{M} = \{Y_1, \dots, Y_r\}$ be a maximal collection of pairwise disjoint **nonempty** sets in $\mathcal{F}$. If $r \ge p - 1$, then $\{\emptyset, Y_1, \dots, Y_{p-1}\}$ is a $p$-sunflower with core $C = \emptyset$ (note this automatically covers $p = 2$, because $|\mathcal{F}| > 1$ implies at least one nonempty set $Y_1 \in \mathcal{F}$ exists). Otherwise $p \ge 3$ and $r \le p - 2$. Since $|\mathcal{F} \setminus \{\emptyset\}| = |\mathcal{F}| - 1 \ge (p - 1)^\ell \ell! \ge 1$, the union $U := \bigcup_{i=1}^r Y_i$ satisfies $1 \le |U| \le r\ell \le (p - 2)\ell < (p - 1)\ell$, and every nonempty set in $\mathcal{F}$ intersects $U$. By averaging, some $u \in U$ belongs to at least
    $$\frac{|\mathcal{F}| - 1}{|U|} \ge \frac{(p - 1)^\ell \ell!}{(p - 2)\ell} > \frac{(p - 1)^\ell \ell!}{(p - 1)\ell} = (p - 1)^{\ell - 1}(\ell - 1)!$$
    nonempty sets of $\mathcal{F}$. Passing to $\mathcal{F}_u$ and applying the induction hypothesis yields a $p$-sunflower in $\mathcal{F}$ just as in Case A. $\square$

---

### Lemma 5 (Self-Contained Monotone Circuit Lower Bound; Razborov 1985 / Alon–Boppana 1987)
*Let $N > k \ge 3$, $2 \le \ell \le k - 1$, and $p \ge 2$ be integers such that $\binom{\ell}{2} \le \frac{k - 1}{2}$, and set $m := (p - 1)^\ell \ell!$. Suppose $F$ is a monotone Boolean circuit with $S$ binary $\{\vee, \wedge\}$ gates (and no constants) over edge variables $\{x_e : e \in \binom{[N]}{2}\}$ such that $F(K_S) = 1$ for all $S \in \binom{[N]}{k}$ and $F(T_\chi) = 0$ for all $\chi : [N] \to [k - 1]$. Then*
$$S \;\ge\; \min\!\left\{\frac{1}{m^2}\left(\frac{N}{k}\right)^{\ell + 1},\;\; \frac{1}{2 m^2}\left(\frac{k - 1}{\binom{\ell}{2}}\right)^p\right\}. \tag{2}$$

**Proof.** Consider the domain $\mathcal{D} := \mathcal{P} \sqcup \mathcal{N}$ of $N$-vertex test graphs, where $\mathcal{P} := \{K_S : S \in \binom{[N]}{k}\}$ and $\mathcal{N} := \{T_\chi : \chi : [N] \to [k - 1]\}$. Note that $\mathcal{P} \cap \mathcal{N} = \emptyset$ because $\omega(K_S) = k > k - 1 \ge \omega(T_\chi)$. Moreover, for $K_S \in \mathcal{P}$ ($k \ge 3$), the subset $S$ is uniquely determined as the set of non-isolated vertices of $K_S$; for $T_\chi \in \mathcal{N}$, two vertices $u \neq v$ satisfy $\chi(u) \neq \chi(v)$ iff $\{u, v\} \in E(T_\chi)$.

Therefore, for every subset $X \subseteq [N]$ (including $|X| \in \{0, 1\}$), the following function $\mathrm{Ind}_X : \mathcal{D} \to \{0, 1\}$ is well-defined on $\mathcal{D}$:
$$\mathrm{Ind}_X(K_S) := \mathbf{1}[X \subseteq S], \qquad \mathrm{Ind}_X(T_\chi) := \mathbf{1}[\chi\text{ is injective on } X].$$
For any family $\mathcal{A}$ of subsets of $[N]$, define $\mathrm{Val}(\mathcal{A}) : \mathcal{D} \to \{0, 1\}$ by $\mathrm{Val}(\mathcal{A})(H) := \bigvee_{X \in \mathcal{A}} \mathrm{Ind}_X(H)$ (with $\mathrm{Val}(\emptyset) \equiv 0$). Three immediate properties hold for all subsets $C, X, Y \subseteq [N]$:
- **(P1) Input exactness:** For any edge $e = \{u, v\} \in \binom{[N]}{2}$, $\mathrm{Ind}_{\{u, v\}}(H) = x_e(H)$ on every $H \in \mathcal{D}$.
- **(P2) Inclusion monotonicity:** If $C \subseteq X$, then $\mathrm{Ind}_X(H) \le \mathrm{Ind}_C(H)$ for every $H \in \mathcal{D}$.
- **(P3) Union bound on conjunctions:** On every $K_S \in \mathcal{P}$, $\mathrm{Ind}_X(K_S) \wedge \mathrm{Ind}_Y(K_S) = \mathrm{Ind}_{X \cup Y}(K_S)$ (exact equality, since $X \subseteq S \text{ and } Y \subseteq S \iff X \cup Y \subseteq S$). On every $T_\chi \in \mathcal{N}$, $\mathrm{Ind}_{X \cup Y}(T_\chi) \le \mathrm{Ind}_X(T_\chi) \wedge \mathrm{Ind}_Y(T_\chi)$ (injectivity on $X \cup Y$ implies injectivity on both $X$ and $Y$).

**Plucking operation:** Given any family $\mathcal{F}$ of subsets of $[N]$ of size at most $\ell$, the operation $\mathrm{Pluck}(\mathcal{F})$ repeatedly checks whether $|\mathcal{F}| > m = (p - 1)^\ell \ell!$; if so, by Lemma 4 it extracts a $p$-sunflower $X_1, \dots, X_p \in \mathcal{F}$ with core $C$ and updates $\mathcal{F} \leftarrow (\mathcal{F} \setminus \{X_1, \dots, X_p\}) \cup \{C\}$. Since $X_1, \dots, X_p$ are $p \ge 2$ distinct elements of $\mathcal{F}$, each step strictly decreases $|\mathcal{F}|$ by at least $p - 1 \ge 1$ and preserves $|X| \le \ell$ for all $X \in \mathcal{F}$, terminating with $|\mathrm{Pluck}(\mathcal{F})| \le m$ after at most $\max(0, |\mathcal{F}| - m)$ steps.

*Plucking error bounds:* For any single plucking step replacing $\{X_1, \dots, X_p\}$ by $\{C\}$:
- On every $K_S \in \mathcal{P}$, by **(P2)**, $\mathrm{Ind}_{X_i}(K_S) \le \mathrm{Ind}_C(K_S)$, so $\mathrm{Val}(\mathcal{F}')(K_S) \ge \mathrm{Val}(\mathcal{F})(K_S)$ (**zero false negatives**).
- On a uniform random coloring $\chi : [N] \to [k - 1]$, the step flips $0 \to 1$ on $T_\chi$ only if $\mathrm{Ind}_C(T_\chi) = 1$ while $\mathrm{Ind}_{X_i}(T_\chi) = 0$ for all $i \in [p]$. If $C = X_i$ for some $i$, this event is empty (probability $0$). Otherwise the petals $P_i := X_i \setminus C$ ($i = 1, \dots, p$) are pairwise disjoint and disjoint from $C$. Condition on any fixed injective assignment $\chi|_C : C \hookrightarrow [k - 1]$ (when $|C| \le 1$, every assignment on $C$ is injective). Because $P_1, \dots, P_p$ are pairwise disjoint and disjoint from $C$, the random restrictions $\chi|_{P_1}, \dots, \chi|_{P_p}$ are mutually independent. For each $i \in [p]$, since $|X_i| \le \ell \le k - 1$,
  $$\Pr_{\chi}\bigl[\chi\text{ injective on } X_i \;\big|\; \chi|_C\bigr] = \prod_{r = |C|}^{|X_i| - 1} \left(1 - \frac{r}{k - 1}\right) \ge 1 - \sum_{r = |C|}^{|X_i| - 1} \frac{r}{k - 1} \ge 1 - \sum_{r = 0}^{\ell - 1} \frac{r}{k - 1} = 1 - \frac{\binom{\ell}{2}}{k - 1}, \tag{3}$$
  using the elementary inequality $\prod_{t=1}^s (1 - u_t) \ge 1 - \sum_{t=1}^s u_t$ for $u_t \in [0, 1]$ (immediate by induction on $s$). Therefore $\Pr_\chi[\chi \text{ not injective on } X_i \mid \chi|_C] \le \frac{\binom{\ell}{2}}{k - 1}$ for every $i \in [p]$, and by mutual independence of the $p$ petals,
  $$\Pr_{\chi}\bigl[\mathrm{Ind}_C(T_\chi) = 1 \text{ and } \forall i \in [p],\; \mathrm{Ind}_{X_i}(T_\chi) = 0\bigr] \le \left(\frac{\binom{\ell}{2}}{k - 1}\right)^p. \tag{4}$$

**Approximating the circuit $F$:** Order the $S$ gates of $F$ topologically as $g_1, \dots, g_S$. Associate to each input leaf $x_e$ the family $\mathcal{A}_{x_e} := \{e\}$ (size $1 \le m$, set size $2 \le \ell$). For each gate $g$ with input families $\mathcal{A}_u, \mathcal{A}_v$ (each of size $\le m$ with sets of size $\le \ell$), define $\mathcal{A}_g$ and $\widetilde{g} := \mathrm{Val}(\mathcal{A}_g) : \mathcal{D} \to \{0, 1\}$ as follows:
- **If $g = u \vee v$:** Set $\mathcal{A}_g := \mathrm{Pluck}(\mathcal{A}_u \cup \mathcal{A}_v)$.
  - Since $|\mathcal{A}_u \cup \mathcal{A}_v| \le 2m$, at most $m \le m^2$ plucking steps occur.
  - On every $K_S \in \mathcal{P}$, $\widetilde{g}(K_S) \ge \widetilde{u}(K_S) \vee \widetilde{v}(K_S)$ (**zero local false negatives**).
  - By (4) and the union bound over $\le m \le m^2$ plucking steps,
    $$\Pr_{\chi}\bigl[\widetilde{u}(T_\chi) \vee \widetilde{v}(T_\chi) = 0 \text{ and } \widetilde{g}(T_\chi) = 1\bigr] \le m^2 \left(\frac{\binom{\ell}{2}}{k - 1}\right)^p.$$
- **If $g = u \wedge v$:** Form $\mathcal{C} := \{X \cup Y : X \in \mathcal{A}_u,\; Y \in \mathcal{A}_v\}$ ($|\mathcal{C}| \le m^2$), discard all sets of cardinality $> \ell$ to obtain $\mathcal{C}_{\le \ell} := \{Z \in \mathcal{C} : |Z| \le \ell\}$, and set $\mathcal{A}_g := \mathrm{Pluck}(\mathcal{C}_{\le \ell})$.
  - *Local false negatives on uniform $S \in \binom{[N]}{k}$:* By **(P3)**, $\widetilde{u}(K_S) \wedge \widetilde{v}(K_S) = \mathrm{Val}(\mathcal{C})(K_S)$, and plucking introduces zero false negatives. Hence $\widetilde{u}(K_S) \wedge \widetilde{v}(K_S) = 1$ while $\widetilde{g}(K_S) = 0$ can occur only if $Z \subseteq S$ for some discarded $Z \in \mathcal{C}$ with $|Z| = t \ge \ell + 1$. If $t > k$, $\Pr_S[Z \subseteq S] = 0$; if $\ell + 1 \le t \le k$, then since $\frac{k - j}{N - j} \le \frac{k}{N}$ for all $0 \le j < k \le N$,
    $$\Pr_{S \in \binom{[N]}{k}}[Z \subseteq S] = \frac{\binom{N - t}{k - t}}{\binom{N}{k}} = \prod_{j = 0}^{t - 1} \frac{k - j}{N - j} \le \left(\frac{k}{N}\right)^t \le \left(\frac{k}{N}\right)^{\ell + 1}.$$
    Since at most $|\mathcal{C}| \le m^2$ sets are discarded,
    $$\Pr_{S \in \binom{[N]}{k}}\bigl[\widetilde{u}(K_S) \wedge \widetilde{v}(K_S) = 1 \text{ and } \widetilde{g}(K_S) = 0\bigr] \le m^2 \left(\frac{k}{N}\right)^{\ell + 1}.$$
  - *Local false positives on uniform $\chi : [N] \to [k - 1]$:* By **(P3)** and dropping terms, $\mathrm{Val}(\mathcal{C}_{\le \ell})(T_\chi) \le \mathrm{Val}(\mathcal{C})(T_\chi) \le \widetilde{u}(T_\chi) \wedge \widetilde{v}(T_\chi)$. Hence a local false positive occurs only during one of the at most $|\mathcal{C}_{\le \ell}| \le m^2$ plucking steps, giving by (4):
    $$\Pr_{\chi}\bigl[\widetilde{u}(T_\chi) \wedge \widetilde{v}(T_\chi) = 0 \text{ and } \widetilde{g}(T_\chi) = 1\bigr] \le m^2 \left(\frac{\binom{\ell}{2}}{k - 1}\right)^p.$$

**Global error accumulation:** Let $\mathcal{A}_{\text{out}}$ and $\widetilde{F} := \mathrm{Val}(\mathcal{A}_{\text{out}})$ be the approximator at the output of $F$.
- If $F(K_S) = 1$ and $\widetilde{F}(K_S) = 0$, let $g$ be the first gate in topological order with $g(K_S) = 1$ and $\widetilde{g}(K_S) = 0$ (by **(P1)**, $g$ cannot be an input leaf). By minimality of $g$ and monotonicity of the Boolean operations $\vee, \wedge$ on $\{0, 1\}$, we must have $\widetilde{u}(K_S) \circ \widetilde{v}(K_S) = 1$ while $\widetilde{g}(K_S) = 0$ (where $\circ \in \{\vee, \wedge\}$ is the operation of $g$). By the union bound over all $S$ gates:
  $$\Pr_{S \in \binom{[N]}{k}}\bigl[\widetilde{F}(K_S) = 0\bigr] \le S\, m^2 \left(\frac{k}{N}\right)^{\ell + 1}. \tag{5}$$
- Symmetrically, if $F(T_\chi) = 0$ and $\widetilde{F}(T_\chi) = 1$, the first gate $g$ in topological order with $g(T_\chi) = 0$ and $\widetilde{g}(T_\chi) = 1$ must satisfy $\widetilde{u}(T_\chi) \circ \widetilde{v}(T_\chi) = 0$ while $\widetilde{g}(T_\chi) = 1$. By the union bound over all $S$ gates:
  $$\Pr_{\chi}\bigl[\widetilde{F}(T_\chi) = 1\bigr] \le S\, m^2 \left(\frac{\binom{\ell}{2}}{k - 1}\right)^p. \tag{6}$$

**Final dichotomy on $\mathcal{A}_{\text{out}}$:**
- **Case 1 ($\mathcal{A}_{\text{out}} = \emptyset$):** Then $\widetilde{F}(K_S) = 0$ for all $S \in \binom{[N]}{k}$, so the LHS of (5) equals $1$, yielding $S \ge m^{-2} (N / k)^{\ell + 1}$.
- **Case 2 ($\mathcal{A}_{\text{out}} \neq \emptyset$):** Pick any $X \in \mathcal{A}_{\text{out}}$. Since $0 \le |X| \le \ell \le k - 1$, applying (3) with $C = \emptyset$ gives
  $$\Pr_{\chi}\bigl[\widetilde{F}(T_\chi) = 1\bigr] \ge \Pr_{\chi}\bigl[\chi \text{ injective on } X\bigr] \ge 1 - \frac{\binom{\ell}{2}}{k - 1} \ge \frac{1}{2},$$
  because $\binom{\ell}{2} \le \frac{k - 1}{2}$. Combining this with (6) yields $S \ge \frac{1}{2 m^2} \left(\frac{k - 1}{\binom{\ell}{2}}\right)^p$.

In both cases (2) holds. $\square$

---

## 5. Proof of Theorem 1 (Explicit Family for Every $n \ge n_0$)

For every integer $\ell \ge 2$, choose the explicit integer parameters:
$$p(\ell) := 5\ell, \qquad k(\ell) := 2\ell^3 + 1, \qquad N(\ell) := 50\ell^4\, k(\ell) = 50\ell^4(2\ell^3 + 1), \tag{7}$$
and let $G^{(\ell)} := G_{N(\ell),\, k(\ell)}$, with exact vertex count $n(\ell) := n(N(\ell), k(\ell))$ given by (1).

### Step 1: Lower bound on $\mathrm{c}(G^{(\ell)})$ for every $\ell \ge 2$

Verify the hypotheses of Lemmas 1–5 for all $\ell \ge 2$:
- $k(\ell) = 2\ell^3 + 1 \ge 17 \ge 3$, $N(\ell) = 50\ell^4 k(\ell) > k(\ell)$, $p(\ell) = 5\ell \ge 10 \ge 2$, and $2 \le \ell < k(\ell) - 1$.
- $\binom{\ell}{2} = \frac{\ell(\ell - 1)}{2} < \frac{\ell^2}{2} \le \ell^3 = \frac{k(\ell) - 1}{2}$, and furthermore
  $$\frac{k(\ell) - 1}{\binom{\ell}{2}} = \frac{4\ell^3}{\ell(\ell - 1)} = \frac{4\ell^2}{\ell - 1} > 4\ell.$$
- Using $5\ell - 1 < 5\ell$ and the trivial bound $\ell! \le \ell^\ell$, we have
  $$m := (5\ell - 1)^\ell \ell! < (5\ell)^\ell \ell^\ell = 5^\ell \ell^{2\ell} \implies m^2 < 25^\ell \ell^{4\ell}.$$

Now evaluate both terms in (2) of Lemma 5:
1. **First term:**
   $$\frac{1}{m^2}\left(\frac{N(\ell)}{k(\ell)}\right)^{\ell + 1} > \frac{(50\ell^4)^{\ell + 1}}{25^\ell \ell^{4\ell}} = 50\ell^4 \cdot 2^\ell > 2^\ell.$$
2. **Second term:**
   $$\frac{1}{2 m^2}\left(\frac{k(\ell) - 1}{\binom{\ell}{2}}\right)^{p(\ell)} > \frac{(4\ell)^{5\ell}}{2 \cdot 25^\ell \ell^{4\ell}} = \frac{1}{2}\left(\frac{1024}{25}\right)^\ell \ell^\ell > \frac{1}{2} \cdot 40^\ell \cdot 2^\ell = 40 \cdot 80^{\ell - 1} > 2^\ell.$$

Let $c := \mathrm{c}_{V_A, V_B}(G^{(\ell)})$. By Lemmas 2, 3, and 5, there exists a monotone circuit separating all $K_S$ from all $T_\chi$ with $S \le 2^c - 1 < 2^c$ binary gates, while $S > 2^\ell$. Thus $2^c > 2^\ell$, and since $c$ and $\ell$ are integers,
$$\mathrm{c}(G^{(\ell)}) \;\ge\; \mathrm{c}_{V_A, V_B}(G^{(\ell)}) \;\ge\; \ell + 1 \;>\; \ell. \tag{8}$$

### Step 2: Explicit upper bound on $n(\ell)$ and isolated-vertex padding for all $n \ge n_0$

For every $\ell \ge 2$, using $N(N-1) < N^2$ and $(k-1)(3k-2) = 3k^2 - 5k + 2 < 3k^2$ in (1):
$$n(\ell) < \frac{3}{4} N(\ell)^2 k(\ell)^2 = \frac{3}{4} \cdot 2500\ell^8 k(\ell)^4 = 1875\ell^8 (2\ell^3 + 1)^4.$$
Since $\ell \ge 2 \implies \ell^3 \ge 8 \implies 2\ell^3 + 1 \le \frac{17}{8}\ell^3$, we have $(2\ell^3 + 1)^4 \le \frac{17^4}{8^4}\ell^{12} = \frac{83521}{4096}\ell^{12} < 21\ell^{12}$ (as $83521 < 86016 = 21 \cdot 4096$). Hence
$$n(\ell) < 1875 \cdot 21\, \ell^{20} = 39375\, \ell^{20} < 2^{16} \ell^{20} \qquad (\text{since } 2^{16} = 65536 > 39375). \tag{9}$$
For $\ell = 2$, $k(2) = 17$, $N(2) = 13600$, and (1) gives the exact starting size
$$n_0 := n(2) = \frac{13600 \cdot 13599 \cdot 16 \cdot 49}{4} = 36\,249\,494\,400.$$
Clearly $n(\ell)$ is strictly increasing in $\ell$ and $n(\ell) \to \infty$ as $\ell \to \infty$.

Now let $n \ge n_0$ be **any** integer, and let $\ell \ge 2$ be the unique integer such that $n(\ell) \le n < n(\ell + 1)$. Define the explicit $n$-vertex graph
$$G_n := G^{(\ell)} \sqcup \overline{K_{n - n(\ell)}}$$
obtained by adding $r := n - n(\ell) \ge 0$ isolated vertices (with no incident edges) to $G^{(\ell)}$, and extend the fixed bipartition to $V(G_n) = V_A \sqcup (V_B \cup V_{\text{iso}})$.

- **Star-freeness:** $G^{(\ell)}$ has no universal vertex, and any added isolated vertex has degree $0$ in $G_n$ (while $n \ge n_0 > 1$), so $G_n$ has no universal vertex.
- **Preservation of clique number and communication complexity:** Because $\omega(G^{(\ell)}) = \binom{k(\ell)}{2} + \binom{N(\ell)}{2} - 1 \ge 2$, no clique of size $\ge 2$ in $G_n$ can contain an isolated vertex; hence $\omega(G_n) = \omega(G^{(\ell)})$. Every valid input $(a, b)$ to the restricted Clique Game on $G^{(\ell)}$ (with $a \subseteq V_A$, $b \subseteq V_B$, $|a| + |b| = \omega(G^{(\ell)}) + 1$) is therefore a valid input to the restricted Clique Game on $G_n$, and any nonedge of $G_n$ inside $a \cup b \subseteq V(G^{(\ell)})$ is a nonedge of $G^{(\ell)}$. Thus
  $$\mathrm{c}(G_n) \;\ge\; \mathrm{c}_{V_A,\, V_B \cup V_{\text{iso}}}(G_n) \;\ge\; \mathrm{c}_{V_A, V_B}(G^{(\ell)}) \;>\; \ell.$$
- **Relating $\ell$ to $n$:** Since $\ell \ge 2$, we have $\ell + 1 \le \frac{3}{2}\ell$, and hence by (9) applied to $\ell + 1$:
  $$n < n(\ell + 1) < 2^{16}(\ell + 1)^{20} \le 2^{16} \frac{3^{20}}{2^{20}}\, \ell^{20} < 2^{16} \cdot 2^{12}\, \ell^{20} = 2^{28}\ell^{20},$$
  using the exact integer inequality $3^{20} = 3\,486\,784\,401 < 4\,294\,967\,296 = 2^{32} \implies \frac{3^{20}}{2^{20}} < 2^{12}$.
  Therefore $3^{20} \ell^{20} > \frac{3^{20}}{2^{28}} n > n$, because $2^7 = 128 < 243 = 3^5 \implies 2^{28} = (2^7)^4 < (3^5)^4 = 3^{20}$. Taking 20th roots gives $\ell > \frac{1}{3} n^{1/20}$, and thus
  $$\mathrm{c}(G_n) \;\ge\; \mathrm{c}_{V_A,\, V_B \cup V_{\text{iso}}}(G_n) \;>\; \frac{1}{3}\, n^{1/20}.$$

Finally, to confirm explicitly that $\frac{1}{3} n^{1/20} > \log_2^2 n$ for all sufficiently large $n$: for any real $m = \log_2 n \ge 400$, write $m = 400 + t + \delta$ with integer $t \ge 0$ and $\delta \in [0, 1)$, so $2^{m/20} \ge 2^{(400 + t)/20}$ and $3 m^2 < 3(401 + t)^2$. At $t = 0$, $2^{400/20} = 2^{20} = 1\,048\,576 > 482\,403 = 3 \cdot 401^2$. For every integer $j \ge 0$,
$$\left(\frac{402 + j}{401 + j}\right)^2 \le \left(\frac{402}{401}\right)^2 = \frac{161604}{160801} < \frac{101}{100} < 2^{1/20},$$
where the final inequality follows from the exact integer check $101^{20} = 12\,201\,900\,399\,479\,668\,244\,827\,490\,915\,525\,641\,902\,001 < 2 \cdot 100^{20}$ (raising both sides to the 20th power). By induction on $t \ge 0$, setting $\rho := 2^{1/20} / (101/100) > 1$, we obtain
$$\frac{\frac{1}{3} n^{1/20}}{\log_2^2 n} = \frac{2^{m/20}}{3 m^2} > \frac{2^{(400 + t)/20}}{3(401 + t)^2} \ge \frac{2^{20}}{3 \cdot 401^2}\, \rho^t > 2\,\rho^t \xrightarrow[n \to \infty]{} +\infty.$$
In particular, $\mathrm{c}(G_n) > \frac{1}{3} n^{1/20} > \log_2^2 n$ for every $n \ge 2^{400}$, and $\mathrm{c}(G_n) / \log_2^2 n \to +\infty$. This completes the proof of Theorem 1. $\square$

---

## 6. Proof of Corollary 1 (Self-Contained Bounded-Weight Tree-like Cutting Planes Lower Bound)

**Proof of Corollary 1.** Fix $n \ge n_0$, $W \ge 1$, and the fixed bipartition $V(G_n) = P_1 \sqcup P_2$ with $P_1 := V_A$, $P_2 := V_B \cup V_{\text{iso}}$ from Theorem 1. Suppose $T$ is a tree-like Cutting Planes refutation (with standard binary nonnegative linear combination and unary division-and-rounding rules, so each proof node has at most two premises) of $\mathrm{Cl}(G_n) \cup \{\sum_{v \in V(G_n)} x_v \ge \omega(G_n) + 1\}$ with $S$ lines (nodes of the rooted binary proof tree $T$, whose root is the contradiction $0 \ge 1$) such that every line $c^T x \ge d$ in $T$ has integer coefficients $c_v \in [-W, W]$ for all $v \in V(G_n)$.

We construct a deterministic communication protocol solving the restricted Clique Game on $G_n$ over the fixed bipartition $P_1 \sqcup P_2$:
Given disjoint cliques $a \subseteq P_1$ and $b \subseteq P_2$ with $|a| + |b| = \omega(G_n) + 1$, define the indicator vector $\alpha \in \{0, 1\}^{V(G_n)}$ by $\alpha_v := 1$ iff $v \in a \cup b$. Notice Alice knows $\alpha|_{P_1}$ and Bob knows $\alpha|_{P_2}$, and $\alpha$ satisfies $0 \le \alpha_v \le 1$ and $\sum_v \alpha_v = \omega(G_n) + 1$ while falsifying the root inequality $0 \ge 1$.

Call a node $u$ of $T$ *false* if $\alpha$ falsifies the inequality $c^{(u)} \cdot x \ge d^{(u)}$ at $u$, and *true* otherwise. Every Cutting Planes inference rule (nonnegative integer linear combination of at most two premises, or dividing an inequality $q \cdot c^T x \ge d$ by $q \in \mathbb{Z}_{>0}$ and rounding up to $c^T x \ge \lceil d/q \rceil$) is sound over $\{0, 1\}^{V(G_n)}$: if a conclusion is false under $\alpha$, at least one of its premises is false under $\alpha$.

Alice and Bob maintain a current rooted binary subtree $T' \subseteq T$ (initially $T' = T$ of size $s := |V(T')| = S$) preserving two invariants:
1. The root of $T'$ is **false** under $\alpha$;
2. Every internal node $u$ of $T'$ that is **false** has at least one child in $T'$ that is **false** (hence any **false** leaf of $T'$ is an original axiom leaf of $T$).

While $s = |V(T')| \ge 2$, both players deterministically select the same node $w \in V(T')$ (without communication) as follows: start at $u := \text{root}(T')$ (which has subtree size $s_u = s > \frac{2}{3} s$); while $s_u > \frac{2}{3} s$, move to a child $u'$ of $u$ maximizing subtree size $s_{u'}$ (breaking ties canonically). Since every leaf has subtree size $1 \le \frac{2}{3} s$ (for $s \ge 2$), this terminates at a non-root node $w \neq \text{root}(T')$ with $s_w \le \frac{2}{3} s$. Moreover, letting $u$ be the parent of $w$ (so $s_u > \frac{2}{3} s$, hence $3 s_u \ge 2s + 1$), $u$ has at most two children whose sizes sum to $s_u - 1$, giving $2 s_w \ge s_u - 1 \ge \frac{2s - 2}{3}$, i.e., $s_w \ge \frac{s - 1}{3}$.

To evaluate the truth value of $w$ ($c^{(w)} \cdot \alpha \ge d^{(w)}$), Alice sends her integer partial sum $\sum_{v \in P_1} c^{(w)}_v \alpha_v \in [-nW, nW]$ to Bob using $\lceil \log_2(2nW + 1) \rceil$ bits, and Bob adds $\sum_{v \in P_2} c^{(w)}_v \alpha_v$ and replies with $1$ bit indicating whether $w$ is false or true:
- If $w$ is **false**: replace $T'$ by the subtree $T'_w$ rooted at $w$. Both invariants clearly hold, and the new size is $s' = s_w \le \frac{2}{3} s < \frac{3}{4} s$.
- If $w$ is **true**: delete the entire subtree $T'_w$ from $T'$, setting $T' \leftarrow T' \setminus T'_w$. Since $w \neq \text{root}(T')$, invariant (1) holds. For invariant (2), the only remaining node whose children changed is $u = \text{parent}(w)$; if $u$ is false, it originally had a false child in $T'$, which cannot be the true node $w$, so that false child still remains in $T' \setminus T'_w$. The new size is $s' = s - s_w \le \frac{2s + 1}{3}$. For $s \ge 4$, $\frac{2s + 1}{3} \le \frac{3}{4} s$ (as $8s + 4 \le 9s$); for $s = 2$, $s_w = 1 \implies s' = 1 < \frac{3}{4} \cdot 2$; for $s = 3$, $s_w \ge 1 \implies s' \le 2 < \frac{3}{4} \cdot 3$.

Thus every round multiplies $s$ by at most $\frac{3}{4}$ using $\lceil \log_2(2nW + 1) \rceil + 1$ bits. After $r \le \lceil \log_{4/3} S \rceil$ rounds, we reach $(3/4)^r S \le 1$, so $s = 1$: the sole remaining node is the root of $T'$, which by invariants (1)–(2) is a **false original axiom leaf** of $T$. Since $\alpha$ satisfies $0 \le \alpha_v \le 1$ and $\sum_v \alpha_v = \omega(G_n) + 1$, that leaf must be a nonedge inequality $x_u + x_v \le 1$ with $\alpha_u = \alpha_v = 1$, i.e., a nonedge $\{u, v\} \notin E(G_n)$ inside $a \cup b$ known to both players!

Hence by Theorem 1,
$$\frac{1}{3}\, n^{1/20} < \mathrm{c}_{P_1, P_2}(G_n) \le \lceil \log_{4/3} S \rceil \bigl(\lceil \log_2(2nW + 1) \rceil + 1\bigr) < (\log_{4/3} S + 1)\bigl(\lceil \log_2(2nW + 1) \rceil + 1\bigr),$$
which rearranges directly to
$$S \ge \left(\frac{4}{3}\right)^{\frac{n^{1/20}}{3(\lceil \log_2(2nW + 1) \rceil + 1)} - 1} = 2^{\Omega\!\left(n^{1/20}/\log(nW)\right)}. \quad \square$$

---

## 7. Remarks on Sharper Exponents and General Semantic Cutting Planes

1. **Remark 1 (Sharper Exponent via Alon–Boppana 1987):** Our self-contained Lemma 5 uses the elementary sunflower parameter choice $k = 2\ell^3 + 1$, $N = 50\ell^4 k$ to avoid all logarithms and asymptotic approximations, giving $\mathrm{c}(G_n) > \frac{1}{3} n^{1/20}$. If one instead plugs Alon–Boppana's tighter monotone circuit lower bound (*Combinatorica* 7(1):1–22, 1987, Theorem 3.1 / Corollary 3.12) — which gives size $\exp\bigl(\Omega((N/\log N)^{1/3})\bigr)$ for separating $k$-Clique from $(k - 1)$-Coloring at $k = \Theta\bigl((N/\log N)^{2/3}\bigr)$ — directly into our exact Lemmas 1–3, then $n = \Theta(N^2 k^2) = \Theta(N^{10/3} / \log^{4/3} N)$ and we obtain
   $$\mathrm{c}(G_{N, k}) = \Omega\!\left(\frac{N^{1/3}}{\log^{1/3} N}\right) = \Omega\!\left(\frac{n^{1/10}}{(\log n)^{1/5}}\right).$$

2. **Remark 2 (General DAG-like Unbounded-Weight Semantic Cutting Planes on $\mathrm{Cl}(G_{N, k})$):** Combining our exact fixed-partition reduction (Lemma 2) with Sokolov (`ECCC TR16-202`, Lemma 4.2: any DAG-like semantic Cutting Planes refutation of size $S$, even with unbounded real coefficients, yields a real communication protocol of size $S$ for the fixed-partition "find a hurt axiom" game), Hrubeš–Pudlák (*Inf. Process. Lett.* 131:15–19, 2018 / `ECCC TR17-048`, Theorem 5: any real communication protocol of size $S$ for $\mathrm{KW}^+_{N, k}$ yields a monotone real circuit of size $S$ separating $k$-Clique from $(k - 1)$-Coloring), and Pudlák (*J. Symbolic Logic* 62(3):981–998, 1997: every monotone real circuit separating $k$-Clique from $(k - 1)$-Coloring at $k = \Theta((N/\log N)^{2/3})$ has size $\exp(\Omega((N/\log N)^{1/3}))$), it follows immediately that **even general DAG-like unbounded-weight semantic Cutting Planes refutations of the fixed-graph Maximum Clique system $\mathrm{Cl}(G_{N, k}) \cup \{\sum_{v \in V} x_v \ge M\}$ require subexponential size $\exp\bigl(\Omega(n^{1/10} / (\log n)^{1/5})\bigr)$**.
