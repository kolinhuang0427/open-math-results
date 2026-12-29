# Proof: `coNP`-Hardness of `SNS`-Existence for `$\mathcal{W}$-preferences (no ties)`

**Source:** Dominik Peters and Edith Elkind, *Simple Causes of Complexity in Hedonic Games*, `arXiv:1507.03474v1` (IJCAI 2015), `ResultsTable.tex` L31 (`\open` entry for `$\mathcal{W}$-preferences (no ties)` / `SNS`).

## 1. Definitions

Let $N = \{1, \dots, n\}$ be a finite set of agents. In a `$\mathcal{W}$-preference` game with **strict individual rankings** (no ties), each agent $i \in N$ has a strict total order $\succ_i$ over $N$ and evaluates any coalition $S \subseteq N$ containing $i$ by
$$w_i(S) = \begin{cases} i & \text{if } S = \{i\}, \\ \min_{\succ_i}(S \setminus \{i\}) & \text{if } |S| \ge 2. \end{cases}$$
We write $S \succeq_i T$ iff $w_i(S) \succeq_i w_i(T)$, and $S \succ_i T$ iff $w_i(S) \succ_i w_i(T)$. This covers **both** standard acceptability conventions simultaneously:
- **`W_ALL_ACC`** (all other agents acceptable): $i$ is the unique minimum element of $\succ_i$.
- **`W_UNACC`** (unacceptable agents allowed): $i$ may occupy any position in $\succ_i$; any coalition containing $j \prec_i i$ has $w_i(S) \prec_i i = w_i(\{i\})$. (Defining $w_i(S) = \min_{\succ_i}(S)$ for all $S \ni i$ yields the exact same comparison against $\{i\}$ and among all individually rational coalitions, hence identical `IR`, `CR`, `NS`, and `SNS` stability.)

From `arXiv:1507.03474v1` (`tex/2-Preliminaries.tex` and `HasseDiagram.tex`):
- A nonempty coalition $H \subseteq N$ **can reach** partition $\pi'$ from $\pi$ if for all $i, j \in N \setminus H$, $\pi(i) = \pi(j) \iff \pi'(i) = \pi'(j)$.
- A nonempty coalition $H$ **`SNS`-blocks** $\pi$ if it can reach some partition $\pi'$ with $\pi'(i) \succ_i \pi(i)$ for all $i \in H$.
- $\pi$ is **`SNS`-stable** if no nonempty coalition `SNS`-blocks it.
- In particular, `SNS` implies `CR` (take $H = S$ forming $S$ while keeping all other equivalence classes on $N \setminus S$, i.e., splitting each block $B$ into $B \setminus S$), `IR` (take $H = \{i\}$ forming $\{i\}$), and `NS` (take $H = \{i\}$ joining any $B \in \pi \cup \{\emptyset\}$). Note that `SNS` does **not** imply `SCR`, and indeed size-3 coalitions can be `SNS`-stable (e.g., $n=3$ with $0: 2 \succ 1 \succ 0$, $1: 0 \succ 2 \succ 1$, $2: 1 \succ 0 \succ 2$ has $\pi = \{\{0,1,2\}\}$ `SNS`-stable).

---

## 2. Structure of `CR`-Stable Partitions and Matching Characterization of `SNS`

**Lemma 1 (Size $\le 3$ for `CR`).** In any `$\mathcal{W}$-preference` game with strict individual rankings, every coalition $C$ in any `CR`-stable partition $\mu$ satisfies $|C| \le 3$. Moreover, if $|C| = 3$, say $C = \{a, b, c\}$, then (up to relabeling $b, c$)
$$w_a(C) = b \prec_a c, \qquad w_b(C) = c \prec_b a, \qquad w_c(C) = a \prec_c b.$$

*Proof.* Let $C \in \mu$ with $|C| \ge 3$. For each $x \in C$, let $w_x = \min_{\succ_x}(C \setminus \{x\})$. For any two distinct $x, y \in C$, if $w_x \neq y$ and $w_y \neq x$, then $y \succ_x w_x$ and $x \succ_y w_y$, so $S = \{x, y\}$ satisfies $w_x(S) = y \succ_x w_x(C)$ and $w_y(S) = x \succ_y w_y(C)$; hence $\{x, y\}$ `CR`-blocks $\mu$, a contradiction. Therefore every unordered pair $\{x, y\} \subseteq C$ is covered by a directed arc in $A = \{(x, w_x) : x \in C\}$. Since $|A| = |C|$, we get $|C| \ge \binom{|C|}{2}$, so $|C| = 3$ and the three arcs cover all three pairs of $C$. Because each vertex has out-degree 1 and no two vertices form a 2-cycle (otherwise the third vertex would have no incident edge covered), $A$ must be a directed 3-cycle $a \to b \to c \to a$. Since rankings are strict and $w_x$ is the minimum of $C \setminus \{x\}$, we obtain $b \prec_a c$, $c \prec_b a$, and $a \prec_c b$. $\blacksquare$

**Theorem 1 (Characterization for Matchings).** Let $\pi$ be a partition of $N$ in which every coalition has size at most $2$ (a *matching*; write $\pi(i) = i$ if $\{i\} \in \pi$, and $\pi(i) = j$ if $\{i, j\} \in \pi$). Let $M_\pi = \{i \in N : \pi(i) \neq i\}$ be the matched agents. Then $\pi$ is `SNS`-stable **if and only if**:
1. **(`IR` and `SRI`-stability)** For all $i \in N$, $\pi(i) \succeq_i i$; and for all distinct $i, j \in N$ with $\pi(i) \neq j$, we do not have both $j \succ_i \pi(i)$ and $i \succ_j \pi(j)$.
2. **(`NS`-stability)** For all $i \in N$ and every block $B \in \pi$ with $i \notin B$, there exists $x \in B$ with $\pi(i) \succeq_i x$.
3. **(No pair-independent cycle)** The partner-envy digraph
   $$D(\pi) = \bigl(M_\pi,\; \{(i, j) : i, j \in M_\pi,\; i \neq j,\; \pi(j) \succ_i \pi(i)\}\bigr)$$
   contains **no** directed cycle $C$ of length $\ge 2$ such that $|C \cap \{a, \pi(a)\}| \le 1$ for every matched pair $\{a, \pi(a)\} \in \pi$.

*(Note: in condition 3, an arc $(i, \pi(i))$ is already impossible since $\pi(\pi(i)) = i$ and $i \prec_i \pi(i)$ by `IR`.)*

*Proof.*
**($\Rightarrow$)** Assume $\pi$ is `SNS`-stable. Conditions (1) and (2) hold immediately because `SNS` implies `IR`, `CR` (no blocking pair $\{i, j\}$), and `NS`. For (3), suppose $h_0 \to h_1 \to \dots \to h_{r-1} \to h_0$ ($r \ge 2$) is a simple directed cycle in $D(\pi)$ with $H = \{h_0, \dots, h_{r-1}\}$ containing at most one vertex from each matched pair in $\pi$. Then for every $t \in \mathbb{Z}_r$, we have $\pi(h_t) \notin H$ and $\pi(h_{t+1}) \succ_{h_t} \pi(h_t)$. Construct $\pi'$ from $\pi$ by replacing the $r$ pairs $\{h_t, \pi(h_t)\}$ with the $r$ pairs $\{h_t, \pi(h_{t+1})\}$ (leaving all other blocks of $\pi$ unchanged). These new pairs are pairwise disjoint because $h_0, \dots, h_{r-1}$ are distinct and $\pi(h_0), \dots, \pi(h_{r-1})$ are distinct and disjoint from $H$. Every non-deviator $x \in N \setminus H$ is either in an untouched block or is $\pi(h_t)$ whose only blockmate in both $\pi$ and $\pi'$ belongs to $H$; hence for all $x, y \in N \setminus H$, $\pi(x) = \pi(y) \iff \pi'(x) = \pi'(y)$, so $H$ reaches $\pi'$. Finally, $w_{h_t}(\pi') = \pi(h_{t+1}) \succ_{h_t} \pi(h_t) = w_{h_t}(\pi)$ for every $h_t \in H$, contradicting `SNS`-stability.

**($\Leftarrow$)** Assume (1)–(3) hold, and suppose for contradiction that some nonempty $H \subseteq N$ `SNS`-blocks $\pi$ by reaching a partition $\pi'$ with $w_i(\pi') \succ_i \pi(i)$ for all $i \in H$. Fix any $i \in H$. By (1), $\pi(i) \succeq_i i$, so $w_i(\pi') \succ_i i$, which forces $|\pi'(i)| \ge 2$. Moreover, every $x \in \pi'(i) \setminus \{i\}$ satisfies $x \succ_i \pi(i)$.
- We claim $\pi'(i) \cap H = \{i\}$. Indeed, if some $j \in (\pi'(i) \setminus \{i\}) \cap H$ existed, then $j \succ_i \pi(i)$ and symmetrically $i \succ_j \pi(j)$ (and $j \neq \pi(i)$ since $j \succ_i \pi(i)$), contradicting (1).
- Thus $\pi'(i) \setminus \{i\}$ is a nonempty subset of $N \setminus H$. Because $H$ reaches $\pi'$ from $\pi$, any two $x, y \in \pi'(i) \setminus \{i\}$ lie in the same block of $\pi'$, hence in the same block of $\pi$. Therefore $\pi'(i) \setminus \{i\} \subseteq B_i$ for a unique block $B_i \in \pi$.
- We cannot have $B_i \subseteq N \setminus H$: otherwise, because $H$ reaches $\pi'$ from $\pi$, two elements $a, b \in B_i \subseteq N \setminus H$ cannot be separated in $\pi'$, so $\pi'(i) \setminus \{i\} = B_i$. Then every $x \in B_i$ satisfies $x \succ_i \pi(i)$ (with $i \notin B_i$), contradicting (2).
- Therefore $B_i \cap H \neq \emptyset$ and $B_i \setminus H \neq \emptyset$. Since $|B_i| \le 2$, we must have $|B_i| = 2$, say $B_i = \{x_i, h_i\}$ with $x_i \in N \setminus H$ and $h_i \in H$, and $\pi'(i) = \{i, x_i\}$.

Thus $h_i \in H \cap M_\pi$, $\pi(h_i) = x_i \succ_i \pi(i)$, and $h_i \neq i$ (otherwise $x_i = \pi(i)$, impossible). Because $\pi'(i) = \{i, \pi(h_i)\}$ are blocks of a partition $\pi'$, for distinct $i, i' \in H$ we have $\pi(h_i) \neq \pi(h_{i'})$, hence $h_i \neq h_{i'}$. Therefore $f : H \to H \cap M_\pi$, $f(i) = h_i$, is an injection! Since $H$ is finite and nonempty, $H \subseteq M_\pi$ and $f$ is a bijection on $H$ with no fixed points. Any cycle of the permutation $f$ is a directed cycle $C$ of length $\ge 2$ in $D(\pi)$ contained in $H$. Finally, for every $i \in H$, $\pi(i) = \pi(f(f^{-1}(i))) = x_{f^{-1}(i)} \in N \setminus H$, so $H$ (and hence $C$) contains at most one vertex from each matched pair in $\pi$, contradicting (3). $\blacksquare$

*(The reachability argument in the third bullet works symmetrically for both $|B_i| = 1$ and $|B_i| = 2$.)*

---

## 3. `coNP`-Completeness of `SNS`-VERIFICATION and `coNP`-Hardness of `SNS`-EXISTENCE

### 3.1 Membership
- **`SNS`-VERIFICATION $\in \mathsf{coNP}$:** A certificate that $\pi$ is *not* `SNS`-stable is a pair $(H, \pi')$ with $\emptyset \neq H \subseteq N$ and partition $\pi'$ of $N$. Checking that $H$ reaches $\pi'$ from $\pi$ and that $w_i(\pi') \succ_i w_i(\pi)$ for all $i \in H$ takes $O(n^2)$ time.
- **`SNS`-EXISTENCE $\in \Sigma_2^P$:** Existentially guess a partition $\pi$ of $N$ and invoke a $\mathsf{coNP}$ oracle to verify that $\pi$ is `SNS`-stable.

### 3.2 Reduction from `3-UNSAT`
Let $\varphi = C_0 \land C_1 \land \dots \land C_{q-1}$ be a `3-CNF` formula over variables $x_1, \dots, x_p$ with $q \ge 2$ clauses, where each clause $C_j = (\ell_{j,0} \lor \ell_{j,1} \lor \ell_{j,2})$ consists of 3 literals. (We reduce from `3-UNSAT`: $\varphi$ is **unsatisfiable** iff the constructed game admits an `SNS`-stable partition.)

**Step 1 (Raw digraph $G_0 = (V_0, E_0)$ with pairing $\pi_0$).**
1. Create $q$ hub vertices $h_0, \dots, h_{q-1}$ and $q$ isolated dummy vertices $g_0, \dots, g_{q-1}$, paired by $\pi_0(h_j) = g_j$.
2. For each literal occurrence $(j, a)$ ($0 \le j < q$, $0 \le a < 3$), maintain an ordered list $L_{j,a}$ of vertices (initially empty).
3. For every pair of occurrences $(j_1, a_1)$ and $(j_2, a_2)$ with **$j_1 < j_2$** such that $\ell_{j_1, a_1}$ and $\ell_{j_2, a_2}$ are complementary literals ($\{x_t, \neg x_t\}$ for some $t$): create two fresh vertices $u, u'$, set $\pi_0(u) = u'$, append $u$ to $L_{j_1, a_1}$, and append $u'$ to $L_{j_2, a_2}$.
4. For any occurrence $(j, a)$ with $L_{j,a} = \emptyset$, create a fresh vertex $p_{j,a}$ and an isolated dummy $p'_{j,a}$ with $\pi_0(p_{j,a}) = p'_{j,a}$, and set $L_{j,a} = [p_{j,a}]$.
5. For each $j \in \{0, \dots, q-1\}$ and $a \in \{0, 1, 2\}$, let $L_{j,a} = [v_1, \dots, v_s]$ ($s \ge 1$) and add the directed path edges
   $$h_j \to v_1 \to v_2 \to \dots \to v_s \to h_{(j+1) \bmod q}$$
   to $E_0$. (Because $s \ge 1$ and all $L_{j,a}$ are pairwise disjoint, $G_0$ is simple with no self-loops or parallel edges.)

**Step 2 (Edge subdivision into $G = (V, E)$ with pairing $\pi$).**
For each edge $e = (x, y) \in E_0$, create two fresh vertices $w_e, d_e$, set $\pi(w_e) = d_e$, and replace $e$ by the two directed edges $(x, w_e)$ and $(w_e, y)$. Let $N = V$ (note $|N| = |V_0| + 2|E_0|$ is even and $O(q^2)$), and let $W_{\mathrm{node}} = \{w_e : e \in E_0\}$, $D_{\mathrm{node}} = \{d_e : e \in E_0\}$, so $N = V_0 \sqcup W_{\mathrm{node}} \sqcup D_{\mathrm{node}}$.

**Step 3 (Verify structural invariants of $(G, \pi)$).**
Define the **partner-arc set** $\mathrm{above}(i) = \{\pi(v) : (i, v) \in E\}$ for each $i \in N$. Notice:
- For $i \in V_0$: every out-neighbor $v$ is in $W_{\mathrm{node}}$, so $\mathrm{above}(i) \subseteq D_{\mathrm{node}}$.
- For $i = w_e \in W_{\mathrm{node}}$ with $e = (x, y)$: the unique out-neighbor is $y \in V_0$, so $\mathrm{above}(w_e) = \{\pi(y)\} \subseteq V_0$.
- For $i \in D_{\mathrm{node}}$: out-degree is $0$, so $\mathrm{above}(i) = \emptyset$.

In particular:
- **(I1) Pair-disjoint out-neighborhoods:** For every $i \in N$ and every matched pair $\{a, \pi(a)\}$, $i$ has at most one out-neighbor in $\{a, \pi(a)\}$. Indeed, the only vertices with out-degree $> 1$ are the hubs $h_j$, whose out-neighbors are distinct vertices $w_e$ whose partners $d_e$ are pairwise distinct and have no incoming edges.
- **(I2) Anti-symmetry:** For every $(i, v) \in E$, we have $(\pi(v), \pi(i)) \notin E$. Indeed, either $v \in W_{\mathrm{node}}$ (so $\pi(v) \in D_{\mathrm{node}}$ has out-degree $0$) or $i \in W_{\mathrm{node}}$ (so $\pi(i) \in D_{\mathrm{node}}$ has in-degree $0$).
- **(I3) Acyclicity of `above`:** Define the digraph $A_{\mathrm{above}}$ on $N$ with arcs $\{(i, z) : z \in \mathrm{above}(i)\}$. Every arc of $A_{\mathrm{above}}$ goes either from $W_{\mathrm{node}}$ to $V_0$ or from $V_0$ to $D_{\mathrm{node}}$; hence $A_{\mathrm{above}}$ has no directed path of length $\ge 3$ and is therefore acyclic!
- **(I4) Self-avoidance:** For every $i \in N$, $i \notin \mathrm{above}(i)$ and $\pi(i) \notin \mathrm{above}(i)$. (Immediate from the partition $V_0 \sqcup W_{\mathrm{node}} \sqcup D_{\mathrm{node}}$ and the fact that $\pi$ preserves $V_0$, swaps $W_{\mathrm{node}} \leftrightarrow D_{\mathrm{node}}$, and $G$ has no edges between $V_0$ and $D_{\mathrm{node}}$ or inside $V_0$.)

**Step 4 (Strict preference rankings).**
For each $i \in N$, set the strict total order $\succ_i$ (from best to worst) as:
- **`W_ALL_ACC`:** $\mathrm{above}(i) \succ_i \pi(i) \succ_i (N \setminus (\mathrm{above}(i) \cup \{\pi(i), i\})) \succ_i i$.
- **`W_UNACC`:** $\mathrm{above}(i) \succ_i \pi(i) \succ_i i \succ_i (N \setminus (\mathrm{above}(i) \cup \{\pi(i), i\}))$.
(Order within $\mathrm{above}(i)$ and within the tail arbitrarily, e.g., by vertex index.) Let $\pi_{\mathrm{pair}} = \{\{i, \pi(i)\} : i \in N\}$ be the resulting perfect matching.

### 3.3 Proof of Correctness

**Claim A ($\varphi$ satisfiable $\iff$ $G$ has a pair-independent directed cycle).**
*Proof.* Subdividing each edge $e = (x, y)$ by $w_e$ (paired with isolated $d_e$) yields a bijection between simple directed cycles in $G_0$ and simple directed cycles in $G$, preserving pair-independence. Every simple directed cycle in $G_0$ must traverse the hubs in cyclic order $h_0, h_1, \dots, h_{q-1}, h_0$ (since every edge from a vertex in $L_{j,a}$ leads strictly further along $L_{j,a}$ to $h_{(j+1)\bmod q}$, and the only way to leave $h_j$ is along some $L_{j, a_j}$), picking exactly one literal occurrence $(j, a_j)$ per clause $C_j$. Note that no vertex in $L_{j,a}$ is paired with another vertex in $L_{j,a'}$ (conflicts are added only for $j_1 < j_2$), and no vertex in $L_{j,a}$ is paired with any hub or $g_j$. Thus the cycle avoids containing both endpoints of every pair $\{u, u'\}$ iff for all $j_1 < j_2$, $\ell_{j_1, a_{j_1}}$ and $\ell_{j_2, a_{j_2}}$ are not complementary — iff the chosen literals form a consistent partial assignment satisfying every clause $C_j$, i.e., iff $\varphi$ is satisfiable. $\blacksquare$

**Claim B ($\pi_{\mathrm{pair}}$ is `SNS`-stable $\iff$ $\varphi$ is unsatisfiable).**
*Proof.* We check conditions (1)–(3) of Theorem 1 for $\pi_{\mathrm{pair}}$ (under both `W_ALL_ACC` and `W_UNACC`):
1. Every $i$ has $\pi(i) \succ_i i$. If $\{i, j\} \notin \pi_{\mathrm{pair}}$ blocked $\pi_{\mathrm{pair}}$, then $j \succ_i \pi(i)$ and $i \succ_j \pi(j)$, so $j \in \mathrm{above}(i)$ and $i \in \mathrm{above}(j)$, meaning $(i, \pi(j)) \in E$ and $(j, \pi(i)) \in E$. Setting $v = \pi(j)$ gives $(i, v) \in E$ and $(\pi(v), \pi(i)) \in E$, contradicting **(I2)**.
2. Since $\pi_{\mathrm{pair}}$ is a perfect matching, every block $B \neq \{i, \pi(i)\}$ has the form $\{a, \pi(a)\}$. If $i$ preferred both $a$ and $\pi(a)$ to $\pi(i)$, then $a, \pi(a) \in \mathrm{above}(i)$, so $i$ would have out-neighbors $\pi(a)$ and $a$ in the same pair, contradicting **(I1)**.
3. By definition of $\succ_i$ and **(I4)**, $(i, j) \in E(D(\pi_{\mathrm{pair}})) \iff \pi(j) \succ_i \pi(i) \iff \pi(j) \in \mathrm{above}(i) \iff (i, j) \in E(G)$. Thus $D(\pi_{\mathrm{pair}}) = G$.

By Theorem 1 and Claim A, $\pi_{\mathrm{pair}}$ is `SNS`-stable iff $G$ has no pair-independent directed cycle iff $\varphi$ is unsatisfiable. $\blacksquare$

**Claim C (Every `CR`-stable partition $\mu \neq \pi_{\mathrm{pair}}$ is NOT `SNS`-stable).**
*Proof.* Let $\mu$ be any `CR`-stable partition of the game (under either `W_ALL_ACC` or `W_UNACC`) with $\mu \neq \pi_{\mathrm{pair}}$. Define
$$W = \{i \in N : \pi(i) \succ_i w_i(\mu)\}.$$
We prove that $W$ `SNS`-blocks $\mu$ in four short steps:

1. **$W \neq \emptyset$.** Suppose for contradiction that $W = \emptyset$, so $w_i(\mu) \succeq_i \pi(i)$ for every $i \in N$.
   - First, $\mu$ cannot contain any block $C$ of size $3$: otherwise, by Lemma 1, $C = \{a, b, c\}$ with $w_a = b \prec_a c$, $w_b = c \prec_b a$, $w_c = a \prec_c b$. Since $w_x \succeq_x \pi(x)$ for each $x \in C$, we obtain $c \succ_a \pi(a)$, $a \succ_b \pi(b)$, and $b \succ_c \pi(c)$, hence $c \in \mathrm{above}(a)$, $a \in \mathrm{above}(b)$, and $b \in \mathrm{above}(c)$, forming a directed 3-cycle in $A_{\mathrm{above}}$, contradicting **(I3)**.
   - By Lemma 1, every block of $\mu$ has size $\le 2$. Since $\mu \neq \pi_{\mathrm{pair}}$ and $\pi_{\mathrm{pair}}$ is a perfect matching, there exists $i \in N$ with $\mu(i) \neq \pi(i)$ (where $\mu(i) = i$ if unmatched). Because $w_i(\mu) \succeq_i \pi(i)$ and $\pi(i) \succ_i i$, we must have $\mu(i) \in \mathrm{above}(i)$. Let $z = \mu(i)$.
     - $i \notin D_{\mathrm{node}}$ because $\mathrm{above}(i) = \emptyset$.
     - If $i \in V_0$, then $z = d_e \in D_{\mathrm{node}}$ for some $e = (i, y) \in E_0$. Then $w_z(\mu) = i \prec_z w_e = \pi(z)$ (since $\mathrm{above}(z) = \emptyset$), so $z \in W$, contradiction.
     - If $i = w_e \in W_{\mathrm{node}}$ with $e = (x, y) \in E_0$, then $z = \pi(y) \in V_0$. Since $\mathrm{above}(z) \subseteq D_{\mathrm{node}}$ and $i \in W_{\mathrm{node}}$, we have $i \notin \mathrm{above}(z) \cup \{\pi(z)\}$ (by **(I4)** and $z = \pi(y) \implies \pi(z) = y \in V_0$). Hence $w_z(\mu) = i \prec_z \pi(z)$, so $z \in W$, contradiction.
   Thus $W \neq \emptyset$.

2. **For every $i \in W$, $\pi(i) \notin W$.** If both $i \in W$ and $\pi(i) \in W$, then $\pi(i) \succ_i w_i(\mu)$ and $i \succ_{\pi(i)} w_{\pi(i)}(\mu)$, so $\{i, \pi(i)\}$ `CR`-blocks $\mu$, contradicting `CR`-stability of $\mu$.

3. **For every $x \in N \setminus W$ with $\pi(x) \in W$, we have $\mu(x) \setminus \{x\} \subseteq W$.** Since $\pi(x) \in W$, we have $x \succ_{\pi(x)} w_{\pi(x)}(\mu)$. Because $\{x, \pi(x)\}$ cannot `CR`-block $\mu$, we must have $w_x(\mu) \succeq_x \pi(x)$ (in particular $|\mu(x)| \ge 2$ since $\pi(x) \succ_x x$). Consider any $z \in \mu(x) \setminus \{x\}$. Then $z \succeq_x w_x(\mu) \succeq_x \pi(x)$, so either $z = \pi(x)$ (in which case $z \in W$ by assumption) or $z \in \mathrm{above}(x)$. In the latter case:
   - $x \notin D_{\mathrm{node}}$ since $\mathrm{above}(x) = \emptyset$.
   - If $x \in V_0$, then $z = d_e \in D_{\mathrm{node}}$, and since $\mathrm{above}(z) = \emptyset$ and $x \in V_0$ (so $x \neq w_e = \pi(z)$), we have $w_z(\mu) \preceq_z x \prec_z \pi(z)$, hence $z \in W$.
   - If $x = w_e \in W_{\mathrm{node}}$ with $e = (x_0, y_0) \in E_0$, then $z = \pi(y_0) \in V_0$, and since $\mathrm{above}(z) \subseteq D_{\mathrm{node}}$ and $x \in W_{\mathrm{node}}$ (so $x \neq y_0 = \pi(z)$), we have $w_z(\mu) \preceq_z x \prec_z \pi(z)$, hence $z \in W$.
   In all cases, $z \in W$.

4. **$W$ `SNS`-blocks $\mu$.** Define partition $\pi'$ of $N$ consisting of:
   - the pair $\{i, \pi(i)\}$ for each $i \in W$, and
   - the nonempty block $B \setminus W$ for each block $B \in \mu$ such that $B \setminus W \neq \emptyset$ and $B \cap \pi(W) = \emptyset$.
   Check that $\pi'$ partitions $N$: by Step 2, $W$ and $\pi(W)$ are disjoint, so the pairs $\{i, \pi(i)\}$ ($i \in W$) are pairwise disjoint and cover exactly $W \cup \pi(W)$. For any $x \in \pi(W)$, Step 3 says $\mu(x) \setminus \{x\} \subseteq W$, so $\mu(x) \cap (N \setminus (W \cup \pi(W))) = \emptyset$ and $\mu(x) \cap \pi(W) = \{x\}$. Therefore every $y \in N \setminus (W \cup \pi(W))$ lies in a unique block $B = \mu(y)$ with $B \cap \pi(W) = \emptyset$, and appears in the unique block $B \setminus W$ of $\pi'$. Thus $\pi'$ is a valid partition of $N$.

   Check reachability: let $a, b \in N \setminus W$ be distinct. If $a \in \pi(W)$, then by Step 3, $\mu(a) \setminus \{a\} \subseteq W$, so $b \notin \mu(a)$, and in $\pi'$ we have $\pi'(a) = \{a, \pi(a)\}$ with $\pi(a) \in W$, so $b \notin \pi'(a)$. Symmetrically if $b \in \pi(W)$. If $a, b \in N \setminus (W \cup \pi(W))$, then $\pi'(a) = \mu(a) \setminus W$ and $\pi'(b) = \mu(b) \setminus W$, so $\pi'(a) = \pi'(b) \iff \mu(a) = \mu(b)$. Hence $H = W$ reaches $\pi'$ from $\mu$.

   Check strict improvement: for every $i \in W$, $\pi'(i) = \{i, \pi(i)\}$, so $w_i(\pi') = \pi(i) \succ_i w_i(\mu)$ by definition of $W$. Thus $W$ `SNS`-blocks $\mu$. $\blacksquare$

*(Note: in `W_UNACC`, Claim C Step 1 doesn't even need **(I3)** because no size-3 block can be IR: any $d_e$ has only 1 acceptable partner $w_e$, any $w_e$ has only 2 acceptable partners $\{d_e, \pi(y)\}$, and no $u \in V_0$ can sit in a size-3 block with any $d_e$.)*

### 3.4 Conclusion of Proof
- If $\varphi$ is **unsatisfiable**, then by Claim B, $\pi_{\mathrm{pair}}$ is an `SNS`-stable partition (YES-instance).
- If $\varphi$ is **satisfiable**, then by Claim B, $\pi_{\mathrm{pair}}$ is NOT `SNS`-stable, and by Claim C (since `SNS` implies `CR`), NO partition $\mu \neq \pi_{\mathrm{pair}}$ is `SNS`-stable (NO-instance).
- The reduction constructs $n = |V_0| + 2|E_0| = O(q^2)$ agents and strict rankings in polynomial time (using a deterministic order on $\mathrm{above}(i)$ and tail elements). Thus `SNS`-EXISTENCE for `$\mathcal{W}$-preferences (no ties)` is **`coNP`-hard** (under both `W_ALL_ACC` and `W_UNACC`).
- Finally, `SNS`-VERIFICATION is **`coNP`-complete**: the same reduction from `3-UNSAT` outputting the instance together with $\pi_{\mathrm{pair}}$ reduces `3-UNSAT` to `SNS`-VERIFICATION (Claim B), while membership in `coNP` was proved in §3.1. $\blacksquare$
