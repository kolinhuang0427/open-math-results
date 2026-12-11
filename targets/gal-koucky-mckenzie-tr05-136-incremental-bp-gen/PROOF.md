# Resolution of the Gál–Koucký–McKenzie (2005/2008) Open Problem on Incremental vs. Unrestricted Branching Programs for GEN

## 1. Exact Problem Statement and Resolution Summary

**Primary source:** Anna Gál, Michal Koucký, and Pierre McKenzie, *"Incremental branching programs"*, ECCC TR05-136 (November 14, 2005), Abstract (p. 1, lines 18–22) and §2.1–§3.3 (pp. 3–6); journal version *Theory of Computing Systems* 43(2):159–184 (2008), `doi:10.1007/s00224-007-9049-y`.

Verbatim from `tools/.arxiv_cache/eccc/tr05-136.txt`, Abstract, lines 18–22:

> *"We show several exponential lower bounds for variants of our model although we are unable to prove any strong lower bounds for the most general variant of incremental branching programs. Some of our techniques also yield exponential lower bounds without the incrementality restriction, under some other conditions. It remains open if incremental branching programs are as powerful as unrestricted branching programs for GEN problems."*

**Resolution (NEGATIVE — unconditional exponential and superpolynomial separations, plus an unconditional exponential lower bound for full $m\text{-}\mathrm{GEN}$ in the most general incremental model):**

Even in the **most general** incremental branching program model defined in Gál–Koucký–McKenzie — namely **nondeterministic semantic-incremental** $m$-way branching programs (Definition 3.4 of TR05-136 / GKM08, even allowing directed cycles and enforcing semantic incrementality only on the restricted input family $F$) — incremental branching programs are **strictly and dramatically weaker** than deterministic unrestricted $m$-way branching programs for $\mathrm{GEN}$ problems:

1. **Main Theorem (Black-Pebbling Lower Bound for Nondeterministic Semantic-Incremental BPs — Theorem 4.2):** For every connected rooted simple DAG $G = (V, E)$ on $n \ge 3$ vertices where every non-leaf has in-degree $2$, with sliding black pebbling number $p = p_{\mathrm{slide}}(G) \ge 2$, and every integer $k \ge 2$, set $m = (n+1) + nk + 2k|V_{\mathrm{int}}| \le 3kn + n + 1$. For both explicit $m\text{-}\mathrm{GEN}$ subproblems $\mathcal{G}_{G,k}$ (*Constant-Table DAG-GEN*) and $\mathcal{A}_{G,k}$ (*$\mathbb{Z}_k$-Affine DAG-GEN*), every nondeterministic semantic-incremental $m$-way branching program $P$ (even allowing cycles and requiring correctness and semantic incrementality only on $F \in \{\mathcal{G}_{G,k}, \mathcal{A}_{G,k}\}$) has size
   $$|V(P)| \ge 1 + \frac{k^p}{\binom{n-1}{p}}.$$
2. **Corollary 5.3 (100% Self-Contained Exponential Separation on $\mathcal{G}_{\Pi_h, 6h}$ and $\mathcal{A}_{\Pi_h, 6h}$):** Instantiating $G$ with Cook's explicit Pyramid DAG $\Pi_h$ ($h \ge 2$, $n = \frac{h(h+1)}{2}$, proved self-containedly to satisfy $p_{\mathrm{slide}}(\Pi_h) = h$) and $k = 6h$ ($m = 9h^3 - \frac{5}{2}h^2 + \frac{1}{2}h + 1 < 9h^3$):
   - **Deterministic unrestricted** $m$-way branching programs solve $\mathcal{G}_{\Pi_h, 6h}$ in size **$3$** (a single query) and solve $\mathcal{A}_{\Pi_h, 6h}$ (whose output depends nontrivially on all $n$ node shifts via $\mathbb{Z}_k$-addition over all paths of $\Pi_h$) in size **$(n-1)k + 3 < m$** (sublinear in $m$).
   - Every **nondeterministic semantic-incremental** $m$-way branching program solving $\mathcal{G}_{\Pi_h, 6h}$ or $\mathcal{A}_{\Pi_h, 6h}$ requires size strictly greater than
     $$1 + 2^h > 1 + 2^{(m/9)^{1/3}}.$$
   - Using Paul–Tarjan–Celoni (1977) in-degree-2 DAGs ($p = \Omega(n/\log n)$, $k = \Theta(\log n)$, $m = \Theta(n\log n)$), the lower bound strengthens to **$2^{\Omega(m/\log^2 m)}$** vs. unrestricted deterministic BP size **$3$** (on $\mathcal{G}_{G,k}$) and **$< m$** (on $\mathcal{A}_{G,k}$).
3. **Corollary 5.4 (Superpolynomial Separation on a Total, Coordinate-Restricted / Zero-Promise $\mathrm{GEN}$ Subproblem $\mathrm{TreeGEN}_{h,k}$):** Just as $\mathrm{GEN}(1\mathrm{row})$ and $\mathrm{GEN}(2\mathrm{rows})$ fix a subset of table cells to constants and let the remaining cells vary independently, $\mathrm{TreeGEN}_{h,k}$ fixes structural cells of the complete binary tree $T^h$ ($n = 2^h - 1$, proved self-containedly to satisfy $p_{\mathrm{slide}}(T^h) = h$) to constants and lets all $2^{h-1}$ leaf cells and all $(2^{h-1}-1)k^2$ internal-node table cells vary **completely independently** over their $k$-element ranges (zero global promise across cells). Setting $k = 2^\ell$ and $h = \lfloor \ell / (2 \lfloor \log_2 \ell \rfloor) \rfloor$ (so $m = (2^{h+1}-3)k + 2^h = k^{1+o(1)}$):
   - By Cook–Mertz (STOC 2024, Theorem 5.2; ECCC TR23-174, Theorem 15) and Goldreich (ECCC TR24-109, Theorem 2 in rev. 0/1 / Theorem 3 in rev. 2), $\mathrm{TreeGEN}_{h,k}$ is in $\mathsf{L}$, hence solved by **deterministic unrestricted** $m$-way branching programs of **polynomial size $m^{O(1)}$**.
   - Because $\mathcal{G}_{T^h, k} \subseteq \mathrm{TreeGEN}_{h,k}$, Theorem 4.2 shows that every **nondeterministic semantic-incremental** $m$-way branching program solving $\mathrm{TreeGEN}_{h,k}$ requires **superpolynomial size**
     $$|V(P)| > 1 + \left(\frac{k}{2^h}\right)^h = m^{\Omega(\log m / \log \log m)}.$$
4. **Corollary 5.6 (Exponential Lower Bound for Full $m\text{-}\mathrm{GEN}$ in the Most General Incremental Model):** By padding any $m \ge 64$ down to the largest $m(h) \le m$, every **nondeterministic semantic-incremental** $m$-way branching program computing **full $m\text{-}\mathrm{GEN}$** has size strictly greater than
   $$1 + \frac{1}{2} \cdot 2^{(m/9)^{1/3}} \quad \text{for every } m \ge 64$$
   (100% self-contained, zero external theorems), and $2^{\Omega(m/\log^2 m)}$ via Paul–Tarjan–Celoni (1977) DAGs. This simultaneously closes the open lower-bound question for the most general incremental model in TR05-136 Abstract and in Wehr (2011, `arXiv:1101.2705v1`, §5).

---

## 2. Exact Model Definitions (Matching TR05-136 §2.1–§3.3)

Write $[m] = \{1, 2, \dots, m\}$. For a set of triples $T \subseteq [m] \times [m] \times [m]$ and $S \subseteq [m]$, the closure $\langle S \rangle_T$ is the smallest subset $S' \subseteq [m]$ containing $S$ such that whenever $x \in S'$, $y \in S'$, and $(x, y, z) \in T$, we have $z \in S'$.

**Definition 2.1 ($m\text{-}\mathrm{GEN}$ and subproblems; TR05-136 §2.1):**
An instance of $m\text{-}\mathrm{GEN}$ is a function $g : [m] \times [m] \to [m]$, identified with its graph $T^g = \{(x, y, g(x, y)) : x, y \in [m]\}$ (written $x * y = z$ when $g(x, y) = z$). The instance $g$ is *positive* (YES) if $m \in \langle \{1\} \rangle_{T^g}$ and *negative* (NO) otherwise. A *subproblem* of $m\text{-}\mathrm{GEN}$ is $m\text{-}\mathrm{GEN}$ restricted to a specified subset $F \subseteq [m]^{[m]\times[m]}$ of instances.

**Definition 2.2 ($m$-way branching programs; TR05-136 Definition 2.1):**
A *nondeterministic $m$-way branching program* $P$ for $m\text{-}\mathrm{GEN}$ (or a subproblem $F$) is a directed rooted multi-graph $P = (V(P), E(P))$ with a distinguished root $v_{\mathrm{root}}$ and a distinguished sink node $\mathrm{ACCEPT}$ (in TR05-136 Definition 2.1, $P$ is required to be acyclic; our lower bound holds even if $P$ contains directed cycles, while all our upper-bound constructions are acyclic). Every edge $e = (u, v) \in E(P)$ leaving a non-sink node $u$ is either *unlabeled* or labeled $x * y = z$ for some $x, y, z \in [m]$. An input $g$ is allowed to follow an unlabeled edge unconditionally, and is allowed to follow a labeled edge $x * y = z$ iff $g(x, y) = z$. An input $g$ is *accepted* by $P$ iff there exists at least one finite directed walk (path, if $P$ is acyclic) from $v_{\mathrm{root}}$ to $\mathrm{ACCEPT}$ whose edges $g$ is allowed to follow. The *size* of $P$ is $|V(P)|$, the number of nodes.

$P$ is *deterministic* if it is acyclic, has no unlabeled edges, has a sink $\mathrm{REJECT}$ (in addition to $\mathrm{ACCEPT}$), and every non-sink node $u$ has a single associated pair $(x, y) \in [m]^2$ and exactly $m$ outgoing edges labeled $x * y = 1, \dots, x * y = m$.

**Definition 2.3 (Syntactic, semantic, and $F$-semantic incremental branching programs; TR05-136 Definition 3.4):**
Given a directed walk $\pi = (e_1, \dots, e_r)$ from $v_{\mathrm{root}}$ to a node $u \in V(P)$, let $T^\pi \subseteq [m]^3$ be the set of triples $(x, y, z)$ appearing as labels of labeled edges along $\pi$ (unlabeled edges contribute nothing to $T^\pi$). A walk $\pi$ is *consistent* if for every $(x, y) \in [m]^2$ and every $z_1 \ne z_2$, the labels $x * y = z_1$ and $x * y = z_2$ do not both appear along $\pi$. Let:
- $\mathrm{paths}(u)$ be all graph-theoretic paths from $v_{\mathrm{root}}$ to $u$;
- $\mathrm{genpaths}(u)$ be all consistent paths from $v_{\mathrm{root}}$ to $u$;
- $\mathrm{paths}_F(u)$ be all simple directed paths from $v_{\mathrm{root}}$ to $u$ that are followed by at least one input $g \in F$.

Define the corresponding available sets (with the empty intersection interpreted as $[m]$ if the path set is empty):
$$A(u) = \bigcap_{\pi \in \mathrm{paths}(u)} \langle \{1\} \rangle_{T^\pi}, \qquad A_{\mathrm{GEN}}(u) = \bigcap_{\pi \in \mathrm{genpaths}(u)} \langle \{1\} \rangle_{T^\pi}, \qquad A_F(u) = \bigcap_{\pi \in \mathrm{paths}_F(u)} \langle \{1\} \rangle_{T^\pi}.$$

Since every path followed by an instance $g \in F$ is consistent, $\mathrm{paths}_F(u) \subseteq \mathrm{genpaths}(u) \subseteq \mathrm{paths}(u)$, and therefore
$$A(u) \subseteq A_{\mathrm{GEN}}(u) \subseteq A_F(u) \quad \text{for every } u \in V(P).$$

A (deterministic or nondeterministic) $m$-way branching program $P$ is:
- *syntactic incremental* if for every labeled edge $(u, v)$ with label $x * y = z$, $\{x, y\} \subseteq A(u)$;
- *(semantic) incremental* (TR05-136 Definition 3.4) if for every labeled edge $(u, v)$ with label $x * y = z$, $\{x, y\} \subseteq A_{\mathrm{GEN}}(u)$;
- *$F$-semantic incremental* if for every labeled edge $(u, v)$ with label $x * y = z$, $\{x, y\} \subseteq A_F(u)$.

Clearly, every syntactic incremental BP is semantic incremental, and every semantic incremental BP is $F$-semantic incremental for every subproblem $F \subseteq [m]^{[m]\times[m]}$. Proving our lower bound for **$F$-semantic incremental nondeterministic** BPs therefore automatically implies the same lower bound for all four GKM05 incremental models (deterministic/nondeterministic $\times$ syntactic/semantic).

**Remark 2.4 (On Wehr 2011 Footnote 14 and why nondeterministic semantic-incremental BPs differ from nondeterministic thrifty BPs):**
In the Tree Evaluation literature (`BCM+09`, `CMW+12`), a *nondeterministic thrifty* BP only requires thriftiness along *accepting* computations. That permits white/fractional pebbling (guessing a node's value before computing it, using it, and verifying it later so that wrong guesses abort rather than accept), achieving size $O(k^{h/2+1})$. In contrast, GKM05/GKM08 Definition 3.4 intersects $\langle \{1\} \rangle_{T^\pi}$ over **all** consistent paths $\pi \in \mathrm{genpaths}(u)$ reaching $u$ — including paths that later abort or reject. Wehr (`arXiv:1101.2705v1`, §5 and Footnote 14) explicitly remarked on this subtlety when noting that nondeterministic semantic-incremental BPs do not readily reduce *from* nondeterministic thrifty BPs, while leaving superpolynomial lower bounds for nondeterministic semantic-incremental BPs open. As we prove below, this exact intersection over all consistent reaching paths completely blocks white pebbling and yields an unconditional black-pebbling lower bound via direct earliest-use path splicing.

---

## 3. Sliding Black Pebbling and Two Explicit DAG Families

**Definition 3.1 (Sliding black pebbling; cf. Wehr 2011 Definition 6):**
Let $G = (V, E)$ be a connected rooted simple DAG on $n \ge 3$ vertices with unique sink (root) $u_{\mathrm{root}} \in V$, where arcs are directed from children to parents, leaves $V_{\mathrm{leaf}}$ have in-degree $0$, and every non-leaf $u \in V_{\mathrm{int}} = V \setminus V_{\mathrm{leaf}}$ has in-degree $2$ with two distinct children $v_1(u) \ne v_2(u)$.

A *sliding black pebbling* of $G$ is a finite sequence of subsets $C_1, C_2, \dots, C_T \subseteq V$ such that:
1. $C_1 = \emptyset$ and $u_{\mathrm{root}} \in C_T$;
2. For each $t \in \{1, \dots, T-1\}$, either $C_{t+1} \subseteq C_t$, or there exists $u \in V$ such that all children of $u$ belong to $C_t$ (vacuously true if $u \in V_{\mathrm{leaf}}$) and $C_{t+1} \subseteq C_t \cup \{u\}$.

The *cost* of the pebbling is $\max_{1 \le t \le T} |C_t|$. The *sliding black pebbling number* $p_{\mathrm{slide}}(G)$ is the minimum cost over all sliding black pebblings of $G$.

**Lemma 3.2 (Relation to standard non-sliding black pebbling and in-degree-$\le 2$ reduction):**
1. If $p_{\mathrm{std}}(G)$ denotes the standard (no-sliding) black pebbling number where placing a pebble on $u$ yields $C_t \cup \{u\}$ and removing pebbles is a separate move, then $p_{\mathrm{slide}}(G) \ge p_{\mathrm{std}}(G) - 1$.
2. Any connected rooted simple DAG $G$ on $n \ge 2$ vertices with maximum in-degree $\le 2$ extends to a connected rooted simple DAG $G'$ on $n' \le n + 1$ vertices in which every non-leaf has in-degree *exactly* $2$, with $p_{\mathrm{slide}}(G') \ge p_{\mathrm{slide}}(G)$.

*Proof.* (1) Each step $C_t \to C_{t+1} \subseteq C_t \cup \{u\}$ can be refined into $C_t \to C_t \cup \{u\}$ (a legal non-sliding placement, using at most $|C_t| + 1$ pebbles) followed by one-by-one removals to reach $C_{t+1}$. Hence $p_{\mathrm{std}}(G) \le p_{\mathrm{slide}}(G) + 1$.
(2) If $G$ has any in-degree-1 vertices, add a single fresh leaf $\ell_0 \notin V(G)$ and add an arc $\ell_0 \to u$ for every in-degree-1 vertex $u$ of $G$. Then $G'$ is a simple connected rooted DAG on $n + 1$ vertices with every non-leaf of in-degree $2$ (since $\ell_0$ is distinct from $u$'s original child). For any sliding black pebbling $C_1, \dots, C_T$ of $G'$, the intersections $C_1 \cap V(G), \dots, C_T \cap V(G)$ form a valid sliding black pebbling of $G$ of cost at most $\max_t |C_t|$. $\square$

### 3.1. Cook's Pyramid DAG $\Pi_h$ (Self-Contained Proof of $p_{\mathrm{slide}}(\Pi_h) = h$)

For $h \ge 2$, the *pyramid DAG* $\Pi_h$ has vertex set
$$V(\Pi_h) = \{(r, c) : 1 \le r \le h,\ 1 \le c \le r\}, \qquad n = |V(\Pi_h)| = \frac{h(h+1)}{2}, \qquad |V_{\mathrm{int}}(\Pi_h)| = \frac{h(h-1)}{2},$$
unique root $u_{\mathrm{root}} = (1, 1)$, leaves $\{(h, 1), \dots, (h, h)\}$, and children $v_1(r, c) = (r+1, c)$ and $v_2(r, c) = (r+1, c+1)$ for every non-leaf $(r, c)$ ($1 \le r \le h-1$).

**Lemma 3.3:** For every integer $h \ge 2$, $p_{\mathrm{slide}}(\Pi_h) = h$.

*Proof.* (Upper bound $p_{\mathrm{slide}}(\Pi_h) \le h$.) By induction on $h$: for $h = 2$, $\emptyset \to \{(2,1)\} \to \{(2,1),(2,2)\} \to \{(1,1)\}$ uses $2$ pebbles. For $h \ge 3$, pebble $(2,1)$ in the left sub-pyramid of height $h-1$ using $h-1$ pebbles, leave $1$ pebble on $(2,1)$, pebble $(2,2)$ in the right sub-pyramid of height $h-1$ using the remaining $h-1$ pebbles (at most $h$ total), and slide to $(1,1)$.

(Lower bound $p_{\mathrm{slide}}(\Pi_h) \ge h$.) Let $C_1, \dots, C_T$ be any sliding black pebbling of $\Pi_h$. For any $C \subseteq V(\Pi_h)$, call a directed path in $\Pi_h$ from a leaf $(h, c)$ to the root $(1, 1)$ *open in $C$* if it contains no vertex of $C$, and let $E(C)$ be the number of leaves $(h, c)$ that have at least one open path to $(1, 1)$ in $C$. Then $E(C_1) = E(\emptyset) = h > 0$ and $E(C_T) = 0$ since $(1, 1) \in C_T$.

Let $t_1 \in \{2, \dots, T\}$ be the *first* index with $E(C_{t_1}) = 0$. Then $E(C_{t_1 - 1}) \ge 1$, so there is a directed path
$$P = \big((h, p_h), (h-1, p_{h-1}), \dots, (1, p_1)\big)$$
in $\Pi_h$ from some leaf $u = (h, c^*)$ (where $c^* = p_h$) to $(1, 1)$ (where $p_1 = 1$, and $p_{r+1} - p_r \in \{0, 1\}$ for $1 \le r \le h-1$) that is open in $C_{t_1 - 1}$, i.e., $P \cap C_{t_1 - 1} = \emptyset$.

Since $P$ is blocked in $C_{t_1}$ and $C_{t_1} \subseteq C_{t_1 - 1} \cup \{w\}$ for some vertex $w$ (with $\mathrm{children}(w) \subseteq C_{t_1 - 1}$ if $w \in C_{t_1} \setminus C_{t_1 - 1}$), we must have $w \in P \cap C_{t_1}$. If $w$ were a non-leaf $(r, p_r)$ ($r < h$), then its child $(r+1, p_{r+1}) \in P$ would belong to $C_{t_1 - 1}$, contradicting $P \cap C_{t_1 - 1} = \emptyset$. Therefore $w = u = (h, c^*)$ is the leaf endpoint of $P$. In particular, $u \in C_{t_1}$ and $(P \setminus \{u\}) \cap C_{t_1} = \emptyset$.

Now define $h - 1$ paths $Q_c$ for $c \in [h] \setminus \{c^*\}$:
- For $1 \le c < c^*$: Since $p_1 = 1 \le c < c^* = p_h$ and $p_{r+1} - p_r \in \{0, 1\}$, let $r_c \in \{1, \dots, h-1\}$ be the largest row index such that $p_{r_c} = c$. Then $p_r > c$ for all $r \in \{r_c + 1, \dots, h\}$. Define $Q_c = ((h, c), (h-1, c), \dots, (r_c + 1, c))$. Every vertex $(r, c) \in Q_c$ satisfies $1 \le c < p_r \le r$, each step $(r+1, c) \to (r, c)$ is a valid arc of $\Pi_h$, and the top vertex $(r_c + 1, c)$ has an arc to $(r_c, c) = (r_c, p_{r_c}) \in P \setminus \{u\}$.
- For $c^* < c \le h$: Set $d_c = h - c \in \{0, \dots, h - c^* - 1\}$. The integer sequence $a_r = r - p_r$ satisfies $a_1 = 0 \le d_c < h - c^* = a_h$ and $a_{r+1} - a_r \in \{0, 1\}$. Let $r_c \in \{1, \dots, h-1\}$ be the largest row index such that $r_c - p_{r_c} = d_c$. Then $r - p_r > d_c$, i.e., $r - d_c > p_r$, for all $r \in \{r_c + 1, \dots, h\}$. Define $Q_c = ((h, h - d_c), (h-1, h - 1 - d_c), \dots, (r_c + 1, r_c + 1 - d_c))$. Every vertex $(r, r - d_c) \in Q_c$ satisfies $p_r < r - d_c \le r$, each step $(r+1, r+1-d_c) \to (r, r-d_c)$ is a valid arc of $\Pi_h$, and the top vertex $(r_c + 1, r_c + 1 - d_c)$ has an arc to $(r_c, r_c - d_c) = (r_c, p_{r_c}) \in P \setminus \{u\}$.

The $h$ vertex sets $\{u\}$ and $\{Q_c : c \in [h] \setminus \{c^*\}\}$ are pairwise disjoint: every vertex of $Q_c$ ($c < c^*$) lies strictly left of $P$ (column $= c < p_r$), every vertex of $Q_c$ ($c > c^*$) lies strictly right of $P$ (column $= r - (h-c) > p_r$), distinct $c < c^*$ occupy distinct columns, distinct $c > c^*$ occupy distinct left-diagonals $r - \mathrm{col} = h - c$, and none intersect $P$.

For each $c \ne c^*$, concatenating $Q_c$ with the suffix of $P$ from $(r_c, p_{r_c})$ to $(1, 1)$ produces a valid directed path in $\Pi_h$ from leaf $(h, c)$ to $(1, 1)$. Since $E(C_{t_1}) = 0$, this path must intersect $C_{t_1}$. Because $(P \setminus \{u\}) \cap C_{t_1} = \emptyset$, $C_{t_1}$ must contain at least one vertex of $Q_c$. Together with $u \in C_{t_1}$, pairwise disjointness yields $|C_{t_1}| \ge 1 + (h - 1) = h$. $\square$

### 3.2. Complete Binary Tree $T^h$ (Self-Contained Proof of $p_{\mathrm{slide}}(T^h) = h$)

For $h \ge 2$, the *complete binary tree* $T^h$ has $n = 2^h - 1$ vertices ($2^{h-1}$ leaves and $|V_{\mathrm{int}}(T^h)| = 2^{h-1} - 1$ internal nodes), where the root $u_{\mathrm{root}}$ has two vertex-disjoint child subtrees $T_L \cong T^{h-1}$ and $T_R \cong T^{h-1}$ (with $T^1$ being a single vertex).

**Lemma 3.4:** For every integer $h \ge 1$, $p_{\mathrm{slide}}(T^h) = h$.

*Proof.* The upper bound $p_{\mathrm{slide}}(T^h) \le h$ is the standard post-order pebbling (pebble $T_L$ with $h-1$ pebbles, hold its root with $1$ pebble, pebble $T_R$ with $h-1$ pebbles, slide to root). For the lower bound, we induct on $h$: for $h = 1$, $u_{\mathrm{root}} \in C_T$ gives $|C_T| \ge 1$. For $h \ge 2$, let $C_1, \dots, C_T$ be any sliding black pebbling of $T^h$, and let $t^* \ge 2$ be the first index with $u_{\mathrm{root}} \in C_{t^*}$. Then both children $v_L \in V(T_L)$ and $v_R \in V(T_R)$ lie in $C_{t^* - 1}$. Let $t_L < t^*$ (resp. $t_R < t^*$) be the last index before $t^*$ such that $C_{t_L} \cap V(T_L) = \emptyset$ (resp. $C_{t_R} \cap V(T_R) = \emptyset$). Since $C_{t+1} \setminus C_t$ contains at most one vertex and $V(T_L) \cap V(T_R) = \emptyset$, we cannot have $t_L = t_R$. Without loss of generality, $t_L < t_R$. Then:
1. For every $t \in \{t_R, \dots, t^* - 1\}$, since $t > t_L$, we have $|C_t \cap V(T_L)| \ge 1$.
2. The restricted sequence $(C_t \cap V(T_R))_{t = t_R}^{t^* - 1}$ starts at $\emptyset$, ends with $v_R \in C_{t^* - 1} \cap V(T_R)$, and obeys the sliding black pebbling rules on $T_R \cong T^{h-1}$. By the induction hypothesis, there exists $t \in \{t_R, \dots, t^* - 1\}$ with $|C_t \cap V(T_R)| \ge h - 1$.

At that index $t$, disjointness of $V(T_L)$ and $V(T_R)$ yields $|C_t| \ge |C_t \cap V(T_L)| + |C_t \cap V(T_R)| \ge 1 + (h - 1) = h$. $\square$

---

## 4. The DAG-GEN Encodings and Main Lower Bound Theorem

Fix any connected rooted simple DAG $G = (V, E)$ on $n \ge 3$ vertices where every non-leaf has in-degree $2$ with distinct children $v_1(u) \ne v_2(u)$, and fix any integer $k \ge 2$. Label $V = \{1, 2, \dots, n\}$ in topological order so that leaves precede non-leaves and $n = u_{\mathrm{root}}$. Let
$$m = (n + 1) + nk + 2k|V_{\mathrm{int}}| \le 3kn + n + 1.$$

Partition the universe $[m]$ into pairwise disjoint named elements:
- *Structural elements:* $1, 2, \dots, n + 1$ ($n+1$ elements).
- *Node-value elements:* $\langle u, a \rangle$ for $u \in [n]$, $a \in [k]$ ($nk$ elements), assigned so that $\langle u_{\mathrm{root}}, 1 \rangle = m$ (the $m\text{-}\mathrm{GEN}$ target).
- *Arc-value elements:* $\langle u, \iota, a \rangle$ for $u \in V_{\mathrm{int}}$, $\iota \in \{1, 2\}$, $a \in [k]$ ($2k|V_{\mathrm{int}}|$ elements).

All named elements lie in $\{n+2, \dots, m\}$ and are pairwise distinct.

### 4.1. Two Explicit $m\text{-}\mathrm{GEN}$ Subproblems: $\mathcal{G}_{G,k}$ and $\mathcal{A}_{G,k}$

For any vector $\vec{c} = (c_1, \dots, c_n) \in [k]^n$, define the **Constant-Table DAG-GEN** instance $T_{\mathrm{const}}^{\vec{c}} : [m] \times [m] \to [m]$ by:
- **Type (i):** $T_{\mathrm{const}}^{\vec{c}}(1, u) = u + 1$ for every $u \in [n]$.
- **Type (ii):** $T_{\mathrm{const}}^{\vec{c}}(2, w + 1) = \langle w, c_w \rangle$ for every leaf $w \in V_{\mathrm{leaf}}$.
- **Type (iii):** $T_{\mathrm{const}}^{\vec{c}}(u + 1, \langle v_\iota(u), a \rangle) = \langle u, \iota, a \rangle$ for every $u \in V_{\mathrm{int}}$, $\iota \in \{1, 2\}$, $a \in [k]$.
- **Type (iv):** $T_{\mathrm{const}}^{\vec{c}}(\langle u, 1, b_1 \rangle, \langle u, 2, b_2 \rangle) = \langle u, c_u \rangle$ for every $u \in V_{\mathrm{int}}$ and $(b_1, b_2) \in [k]^2$.
- **Type (v):** $T_{\mathrm{const}}^{\vec{c}}(x, y) = 1$ for all remaining pairs $(x, y) \in [m]^2$.

Let $\mathcal{G}_{G,k} = \{T_{\mathrm{const}}^{\vec{c}} : \vec{c} \in [k]^n\} \subseteq [m]^{[m]\times[m]}$.

Similarly, for any shift vector $\vec{s} = (s_1, \dots, s_n) \in [k]^n$, define the **$\mathbb{Z}_k$-Affine DAG-GEN** instance $T_{\mathrm{aff}}^{\vec{s}} : [m] \times [m] \to [m]$ using the identical Types (i), (iii), and (v), with:
- **Type (ii):** $T_{\mathrm{aff}}^{\vec{s}}(2, w + 1) = \langle w, s_w \rangle$ for every leaf $w \in V_{\mathrm{leaf}}$.
- **Type (iv):** $T_{\mathrm{aff}}^{\vec{s}}(\langle u, 1, b_1 \rangle, \langle u, 2, b_2 \rangle) = \langle u, \, \big((b_1 - 1) + (b_2 - 1) + (s_u - 1)\big) \bmod k + 1 \rangle$ for every $u \in V_{\mathrm{int}}$ and $(b_1, b_2) \in [k]^2$.

Let $\mathcal{A}_{G,k} = \{T_{\mathrm{aff}}^{\vec{s}} : \vec{s} \in [k]^n\} \subseteq [m]^{[m]\times[m]}$. Define the node-value vector $\vec{c}(\vec{s}) \in [k]^n$ inductively in topological order by $c_w = s_w$ for $w \in V_{\mathrm{leaf}}$, and $c_u = ((c_{v_1(u)} - 1) + (c_{v_2(u)} - 1) + (s_u - 1)) \bmod k + 1$ for $u \in V_{\mathrm{int}}$. Notice that $\vec{s} \mapsto \vec{c}(\vec{s})$ is a bijection $[k]^n \to [k]^n$, with inverse
$$s_w(\vec{c}) = c_w \quad (w \in V_{\mathrm{leaf}}), \qquad s_u(\vec{c}) = \big((c_u - 1) - (c_{v_1(u)} - 1) - (c_{v_2(u)} - 1)\big) \bmod k + 1 \quad (u \in V_{\mathrm{int}}).$$

**Well-definedness (disjointness of Types (i)–(iv)):**
- Type (i) pairs have first coordinate $1$.
- Type (ii) pairs have first coordinate $2$ and second coordinate $w + 1 \in \{2, \dots, n+1\}$.
- Type (iii) pairs have first coordinate $u + 1 \in \{2, \dots, n+1\}$ and second coordinate $\langle v_\iota(u), a \rangle \ge n + 2$; moreover, $u+1$ uniquely determines $u$, and because $G$ is simple ($v_1(u) \ne v_2(u)$), $\langle v_\iota(u), a \rangle$ uniquely determines both $\iota$ and $a$.
- Type (iv) pairs have first coordinate $\langle u, 1, b_1 \rangle \ge n + 2$, which uniquely determines $(u, b_1)$, and second coordinate $\langle u, 2, b_2 \rangle$, which uniquely determines $b_2$.

Thus Types (i)–(iv) partition pairwise disjoint subsets of $[m]^2$, and both $T_{\mathrm{const}}^{\vec{c}}$ and $T_{\mathrm{aff}}^{\vec{s}}$ are well-defined $m\text{-}\mathrm{GEN}$ instances.

**Lemma 4.1 (Exact closure characterization):**
For every $\vec{c} \in [k]^n$, let $T$ be either $T_{\mathrm{const}}^{\vec{c}}$ or $T_{\mathrm{aff}}^{\vec{s}(\vec{c})}$. Then
$$\langle \{1\} \rangle_T = S^*(\vec{c}) := \{1, \dots, n+1\} \cup \{\langle u, c_u \rangle : u \in [n]\} \cup \{\langle u, \iota, c_{v_\iota(u)} \rangle : u \in V_{\mathrm{int}},\, \iota \in \{1, 2\}\}.$$
In particular, $T$ is a YES instance of $m\text{-}\mathrm{GEN}$ ($m = \langle u_{\mathrm{root}}, 1 \rangle \in \langle \{1\} \rangle_T$) if and only if $c_{u_{\mathrm{root}}} = 1$.

*Proof.* First, $S^*(\vec{c}) \subseteq \langle \{1\} \rangle_T$: starting from $1$, Type (i) generates $2, \dots, n+1$ sequentially; by topological induction on $u \in [n]$, Type (ii) generates $\langle w, c_w \rangle$ for leaves $w$, and for $u \in V_{\mathrm{int}}$, Type (iii) generates $\langle u, 1, c_{v_1(u)} \rangle$ and $\langle u, 2, c_{v_2(u)} \rangle$ from $u+1$ and the children's node-value elements, after which Type (iv) generates $\langle u, c_u \rangle$ (since in $T_{\mathrm{aff}}^{\vec{s}(\vec{c})}$, $((c_{v_1(u)}-1) + (c_{v_2(u)}-1) + (s_u(\vec{c})-1)) \bmod k + 1 = c_u$).

Conversely, $S^*(\vec{c})$ is closed under $T$: for any $x, y \in S^*(\vec{c})$, Type (i) outputs an element of $\{2, \dots, n+1\} \subseteq S^*(\vec{c})$; Type (ii) outputs $\langle w, c_w \rangle \in S^*(\vec{c})$; in Type (iii), $y = \langle v_\iota(u), a \rangle \in S^*(\vec{c})$ forces $a = c_{v_\iota(u)}$, so the output is $\langle u, \iota, c_{v_\iota(u)} \rangle \in S^*(\vec{c})$; in Type (iv), $x = \langle u, 1, b_1 \rangle \in S^*(\vec{c})$ and $y = \langle u, 2, b_2 \rangle \in S^*(\vec{c})$ force $b_1 = c_{v_1(u)}$ and $b_2 = c_{v_2(u)}$, so the output is $\langle u, c_u \rangle \in S^*(\vec{c})$ in both $\mathcal{G}_{G,k}$ and $\mathcal{A}_{G,k}$; and Type (v) outputs $1 \in S^*(\vec{c})$. Thus $\langle \{1\} \rangle_T = S^*(\vec{c})$. Since $m = \langle u_{\mathrm{root}}, 1 \rangle$, $m \in S^*(\vec{c}) \iff c_{u_{\mathrm{root}}} = 1$. $\square$

### 4.2. Main Theorem: Black-Pebbling Lower Bound via Earliest-Use Path Splicing

**Theorem 4.2 (Main Theorem):**
Let $G = (V, E)$ be a connected rooted simple DAG on $n \ge 3$ vertices where every non-leaf has in-degree $2$, let $p = p_{\mathrm{slide}}(G) \ge 2$, and let $k \ge 2$. Let $F \in \{\mathcal{G}_{G,k}, \mathcal{A}_{G,k}\}$. If $P$ is any **nondeterministic $F$-semantic incremental** $m$-way branching program (possibly containing cycles) that computes $m\text{-}\mathrm{GEN}$ on $F$, then
$$|V(P)| \ge 1 + \frac{k^p}{\binom{n-1}{p}}.$$

*Proof.* Index the inputs in $F$ by their node-value vectors $\vec{c} \in [k]^n$, writing $T^{\vec{c}}$ for $T_{\mathrm{const}}^{\vec{c}}$ (when $F = \mathcal{G}_{G,k}$) or $T_{\mathrm{aff}}^{\vec{s}(\vec{c})}$ (when $F = \mathcal{A}_{G,k}$). Let
$$Y = \{\vec{c} \in [k]^n : c_{u_{\mathrm{root}}} = 1\}, \qquad |Y| = k^{n-1}.$$
By Lemma 4.1, every $\vec{c} \in Y$ yields a YES instance $T^{\vec{c}} \in F$. For each $\vec{c} \in Y$, fix one finite accepting directed walk $\pi(\vec{c}) = (e_1, e_2, \dots, e_L)$ in $P$ from $v_{\mathrm{root}}$ to $\mathrm{ACCEPT}$ that $T^{\vec{c}}$ is allowed to follow. Say a labeled edge $e$ with label $x * y = z$ *queries node $u \in [n]$* if $(x, y)$ is a Type (ii) pair for leaf $u$ or a Type (iv) pair for non-leaf $u$; write $\mathrm{node}(e) = u$.

**Step 1 (Root must be queried on $\pi(\vec{c})$):**
We claim $\pi(\vec{c})$ contains at least one edge querying $u_{\mathrm{root}}$. Suppose not. Define a negative instance $T' \in F$ as follows:
- If $F = \mathcal{G}_{G,k}$, let $\vec{c}'$ agree with $\vec{c}$ on all $u \ne u_{\mathrm{root}}$ and set $c'_{u_{\mathrm{root}}} = 2$, and let $T' = T_{\mathrm{const}}^{\vec{c}'}$.
- If $F = \mathcal{A}_{G,k}$, let $\vec{s}'$ agree with $\vec{s}(\vec{c})$ on all $u \ne u_{\mathrm{root}}$ and set $s'_{u_{\mathrm{root}}} = (s_{u_{\mathrm{root}}}(\vec{c}) \bmod k) + 1$, and let $T' = T_{\mathrm{aff}}^{\vec{s}'}$. (Since $k \ge 2$ and $u_{\mathrm{root}}$ has no parents, $c_{u_{\mathrm{root}}}(\vec{s}') = (c_{u_{\mathrm{root}}} \bmod k) + 1 = 2 \ne 1$.)

In both cases, $T'$ is a NO instance in $F$ (by Lemma 4.1), and $T'(x, y) = T^{\vec{c}}(x, y)$ for every pair $(x, y)$ other than Type (iv) pairs for $u_{\mathrm{root}}$. Since $\pi(\vec{c})$ contains no edge querying $u_{\mathrm{root}}$, $T'$ is allowed to follow every edge of $\pi(\vec{c})$ (labeled and unlabeled) to $\mathrm{ACCEPT}$, contradicting that $P$ rejects $T'$.

**Step 2 (Thriftiness and bottom-up precedence along $\pi(\vec{c})$):**
Consider any labeled edge $e_j = (q, q')$ on $\pi(\vec{c})$ querying a non-leaf node $u \in V_{\mathrm{int}}$, with label $(\langle u, 1, b_1 \rangle, \langle u, 2, b_2 \rangle) = \langle u, z \rangle$. The prefix $\pi(\vec{c})_{< j} = (e_1, \dots, e_{j-1})$ is a directed walk from $v_{\mathrm{root}}$ to $q$ followed by $T^{\vec{c}} \in F$. Excising any directed cycles from $\pi(\vec{c})_{< j}$ yields a simple directed path $\rho \in \mathrm{paths}_F(q)$ with $T^\rho \subseteq T^{\pi(\vec{c})_{< j}} \subseteq T^{\vec{c}}$. By $F$-semantic incrementality of $P$ at $q$ and Lemma 4.1,
$$\{\langle u, 1, b_1 \rangle, \langle u, 2, b_2 \rangle\} \subseteq A_F(q) \subseteq \langle \{1\} \rangle_{T^\rho} \subseteq \langle \{1\} \rangle_{T^{\pi(\vec{c})_{< j}}} \subseteq \langle \{1\} \rangle_{T^{\vec{c}}} = S^*(\vec{c}).$$
Since the unique elements of the form $\langle u, 1, \cdot \rangle$ and $\langle u, 2, \cdot \rangle$ in $S^*(\vec{c})$ are $\langle u, 1, c_{v_1(u)} \rangle$ and $\langle u, 2, c_{v_2(u)} \rangle$, we must have $b_1 = c_{v_1(u)}$ and $b_2 = c_{v_2(u)}$ (and hence $z = c_u$).

Furthermore, for each $\iota \in \{1, 2\}$, since $\langle u, \iota, c_{v_\iota(u)} \rangle \in \langle \{1\} \rangle_{T^{\pi(\vec{c})_{< j}}} \setminus \{1\}$ and $T^{\pi(\vec{c})_{< j}} \subseteq T^{\vec{c}}$, the set $T^{\pi(\vec{c})_{< j}}$ must contain a triple of $T^{\vec{c}}$ outputting $\langle u, \iota, c_{v_\iota(u)} \rangle$ whose inputs also lie in $\langle \{1\} \rangle_{T^{\pi(\vec{c})_{< j}}}$. Checking Types (i)–(v), the *only* triple in $T^{\vec{c}}$ outputting $\langle u, \iota, c_{v_\iota(u)} \rangle$ is the Type (iii) triple $(u + 1, \langle v_\iota(u), c_{v_\iota(u)} \rangle, \langle u, \iota, c_{v_\iota(u)} \rangle)$. Hence $\langle v_\iota(u), c_{v_\iota(u)} \rangle \in \langle \{1\} \rangle_{T^{\pi(\vec{c})_{< j}}} \setminus \{1\}$. Again checking Types (i)–(v), the only triples in $T^{\vec{c}}$ outputting $\langle v_\iota(u), c_{v_\iota(u)} \rangle$ are Type (ii) (if $v_\iota(u) \in V_{\mathrm{leaf}}$) or Type (iv) (if $v_\iota(u) \in V_{\mathrm{int}}$) triples for node $v_\iota(u)$. Therefore, for each $\iota \in \{1, 2\}$, there is an edge $e_{j'}$ with $j' < j$ on $\pi(\vec{c})$ that queries $v_\iota(u)$.

**Step 3 (Extraction of a sliding black pebbling and bottleneck pair $(r(\vec{c}), C(\vec{c}))$):**
Let $1 \le i_1 < i_2 < \dots < i_M \le L$ be the indices of all edges on $\pi(\vec{c})$ that query some node of $G$, stopping at the *first* edge $e_{i_M}$ querying $u_{\mathrm{root}}$ (which exists by Step 1). For each $t \in \{1, \dots, M\}$, define directly
$$C_t = \Big\{w \in V(G) : (\exists s < t,\ \mathrm{node}(e_{i_s}) = w) \ \land \ (\exists s' \ge t,\ \mathrm{node}(e_{i_{s'}}) \in \mathrm{parents}(w) \text{ and } \forall s'' \in [t, s'),\ \mathrm{node}(e_{i_{s''}}) \ne w)\Big\},$$
and set $C_{M+1} = \{u_{\mathrm{root}}\}$. We verify that $C_1, \dots, C_{M+1}$ is a valid sliding black pebbling of $G$:
- $C_1 = \emptyset$ (there is no $s < 1$) and $u_{\mathrm{root}} \in C_{M+1}$.
- For $t \in \{1, \dots, M-1\}$, let $u = \mathrm{node}(e_{i_t})$.
  - *Inclusion $C_{t+1} \subseteq C_t \cup \{u\}$:* If $w \in C_{t+1}$ and $w \ne u$, then the witness $s < t+1$ with $\mathrm{node}(e_{i_s}) = w$ satisfies $s < t$ (since $\mathrm{node}(e_{i_t}) = u \ne w$), and the witness $s' \ge t+1$ satisfies $s' \ge t$ with $\mathrm{node}(e_{i_{s''}}) \ne w$ for all $s'' \in [t, s')$ (since $\mathrm{node}(e_{i_t}) = u \ne w$). Thus $w \in C_t$.
  - *Children present when placing $u$:* If $u \in C_{t+1}$ and $u \in V_{\mathrm{int}}$, then for each child $v \in \{v_1(u), v_2(u)\}$, Step 2 gives $s < t$ with $\mathrm{node}(e_{i_s}) = v$, and taking $s' = t$ gives $\mathrm{node}(e_{i_t}) = u \in \mathrm{parents}(v)$ with the interval $[t, t)$ empty; hence $v \in C_t$.
- For $t = M$, $u = \mathrm{node}(e_{i_M}) = u_{\mathrm{root}}$: by Step 2 both distinct children $v_1(u_{\mathrm{root}}), v_2(u_{\mathrm{root}})$ were queried at some $s < M$, and taking $s' = M$ places both children in $C_M$, so $C_{M+1} = \{u_{\mathrm{root}}\} \subseteq C_M \cup \{u_{\mathrm{root}}\}$ is legal.

Therefore $\max_{1 \le t \le M+1} |C_t| \ge p_{\mathrm{slide}}(G) = p$. Since $|C_M| \ge 2 > 1 = |C_{M+1}|$ (both children of $u_{\mathrm{root}}$ lie in $C_M$), the maximum is attained at some $t \le M$. Let $t^* \in \{1, \dots, M\}$ be the smallest index with $|C_{t^*}| \ge p$. Note that $u_{\mathrm{root}} \notin C_{t^*}$ because $\mathrm{parents}(u_{\mathrm{root}}) = \emptyset$.

Define:
- $r(\vec{c}) \in V(P) \setminus \{\mathrm{ACCEPT}\}$ to be the start vertex of the edge $e_{i_{t^*}}$ on $\pi(\vec{c})$ (which is a non-sink node because $e_{i_{t^*}}$ leaves $r(\vec{c})$);
- $C(\vec{c}) \in \binom{V(G) \setminus \{u_{\mathrm{root}}\}}{p}$ to be the lexicographically first $p$-element subset of $C_{t^*}$.

Split the walk $\pi(\vec{c}) = \alpha(\vec{c}) \cdot \beta(\vec{c})$ at $r(\vec{c})$, where $\alpha(\vec{c}) = (e_1, \dots, e_{i_{t^*} - 1})$ runs from $v_{\mathrm{root}}$ to $r(\vec{c})$ and $\beta(\vec{c}) = (e_{i_{t^*}}, \dots, e_L)$ runs from $r(\vec{c})$ to $\mathrm{ACCEPT}$.

**Step 4 (Earliest-Use Splicing Lemma):**
Fix any non-sink state $r \in V(P) \setminus \{\mathrm{ACCEPT}\}$ and any $p$-element subset $C \in \binom{V(G) \setminus \{u_{\mathrm{root}}\}}{p}$. Let $Y_{r, C} = \{\vec{c} \in Y : r(\vec{c}) = r \text{ and } C(\vec{c}) = C\}$. We claim that the projection
$$\mathrm{proj}_{\bar{C}} : Y_{r, C} \to [k]^{(V(G) \setminus \{u_{\mathrm{root}}\}) \setminus C}, \qquad \vec{c} \mapsto (c_u)_{u \notin C \cup \{u_{\mathrm{root}}\}},$$
is **injective**.

Suppose for contradiction that two distinct vectors $\vec{c}^I, \vec{c}^J \in Y_{r, C}$ agree on all $u \notin C$ (including $c_{u_{\mathrm{root}}}^I = c_{u_{\mathrm{root}}}^J = 1$). Then the disagreement set
$$D := \{w \in C : c_w^I \ne c_w^J\}$$
is nonempty. Write $\alpha_J = \alpha(\vec{c}^J)$ and $\beta_I = \beta(\vec{c}^I) = (f_1, f_2, \dots, f_K)$ (so $f_1 = e_{i_{t^*}}$ leaves $r$).

For each $w \in D \subseteq C \subseteq C_{t^*}(\vec{c}^I)$, define the *watched element set*
$$W(w) := \{\langle w, c_w^I \rangle\} \cup \{\langle u, \iota, c_w^I \rangle : u \in V_{\mathrm{int}},\ \iota \in \{1, 2\},\ v_\iota(u) = w\}.$$
By definition of $w \in C_{t^*}(\vec{c}^I)$, there exists $s'_w \ge t^*$ such that $e_{i_{s'_w}}$ queries a parent $u$ of $w$ and no $s'' \in [t^*, s'_w)$ has $\mathrm{node}(e_{i_{s''}}) = w$. By Step 2, the label of $e_{i_{s'_w}}$ contains $\langle u, \iota, c_w^I \rangle \in W(w)$ as one of its two input coordinates, and $e_{i_{s'_w}}$ appears on $\beta_I$ (since $s'_w \ge t^*$). Thus the set of indices $a \in \{1, \dots, K\}$ for which $f_a$ is a labeled edge $(x_a, y_a, z_a)$ with $\{x_a, y_a\} \cap W(w) \ne \emptyset$ is nonempty; let $a_w \in \{1, \dots, K\}$ be the smallest such index. Notice that $f_{a_w}$ occurs on $\beta_I$ at or before $e_{i_{s'_w}}$, so **no edge $f_b$ with $1 \le b < a_w$ queries $w$**.

Now choose $w^* \in D$ minimizing $a_w$, and set $a^* := a_{w^*} = \min_{w \in D} a_w$. Let $\sigma = (f_1, \dots, f_{a^* - 1})$ be the prefix of $\beta_I$ strictly before $f_{a^*}$ (possibly empty if $a^* = 1$), and let $s^*$ be the start vertex of $f_{a^*}$ (so $s^* = r$ if $a^* = 1$). Consider the concatenated walk $\gamma := \alpha_J \cdot \sigma$ from $v_{\mathrm{root}}$ to $s^*$.

*Claim:* The instance $T^{\vec{c}^J}$ is allowed to follow every edge of $\gamma$.
- Every edge of $\alpha_J$ is followed by $T^{\vec{c}^J}$ since $\alpha_J$ is a prefix of $\pi(\vec{c}^J)$.
- Let $f_b$ ($1 \le b < a^*$) be any edge of $\sigma$. If $f_b$ is unlabeled, $T^{\vec{c}^J}$ is allowed to follow it. Otherwise $f_b$ is labeled $(x, y) = T^{\vec{c}^I}(x, y)$ (since $f_b$ lies on $\pi(\vec{c}^I)$). We check $T^{\vec{c}^J}(x, y) = T^{\vec{c}^I}(x, y)$ across all five types of $(x, y)$:
  1. **Types (i), (iii), (v):** These entries are independent of the input vector, so $T^{\vec{c}^J}(x, y) = T^{\vec{c}^I}(x, y)$.
  2. **Type (ii) (querying leaf $u$):** Since $b < a^* \le a_w$ for every $w \in D$, and no edge before $f_{a_w}$ queries $w$, we have $u \notin D$. Because $\vec{c}^I$ and $\vec{c}^J$ agree outside $D$, $c_u^J = c_u^I$ (and hence $s_u(\vec{c}^J) = s_u(\vec{c}^I)$), so $T^{\vec{c}^J}(2, u+1) = \langle u, c_u^J \rangle = \langle u, c_u^I \rangle = T^{\vec{c}^I}(2, u+1)$.
  3. **Type (iv) (querying non-leaf $u$):** Again $b < a^* \le a_w$ for all $w \in D$ implies $u \notin D$, so $c_u^J = c_u^I$.
     - If $F = \mathcal{G}_{G,k}$, then $T_{\mathrm{const}}^{\vec{c}^J}(\langle u, 1, b_1 \rangle, \langle u, 2, b_2 \rangle) = \langle u, c_u^J \rangle = \langle u, c_u^I \rangle = T_{\mathrm{const}}^{\vec{c}^I}(\langle u, 1, b_1 \rangle, \langle u, 2, b_2 \rangle)$ immediately!
     - If $F = \mathcal{A}_{G,k}$, check also the two children $v_1(u), v_2(u)$ of $u$: by Step 2, the input pair of $f_b$ is $(\langle u, 1, c_{v_1(u)}^I \rangle, \langle u, 2, c_{v_2(u)}^I \rangle)$. If $v_\iota(u)$ belonged to $D$ for some $\iota \in \{1, 2\}$, then $\langle u, \iota, c_{v_\iota(u)}^I \rangle \in W(v_\iota(u))$, so $a_{v_\iota(u)} \le b < a^*$, contradicting $a^* = \min_{w \in D} a_w$! Hence $v_1(u) \notin D$ and $v_2(u) \notin D$, so $c_{v_1(u)}^J = c_{v_1(u)}^I$, $c_{v_2(u)}^J = c_{v_2(u)}^I$, and $c_u^J = c_u^I$. Therefore $s_u(\vec{c}^J) = s_u(\vec{c}^I)$, whence $T_{\mathrm{aff}}^{\vec{s}(\vec{c}^J)}(x, y) = T_{\mathrm{aff}}^{\vec{s}(\vec{c}^I)}(x, y)$!

This proves the claim: $T^{\vec{c}^J} \in F$ follows the entire walk $\gamma$ from $v_{\mathrm{root}}$ to $s^*$. Excising any directed cycles from $\gamma$ yields a simple directed path $\gamma' \in \mathrm{paths}_F(s^*)$ with $T^{\gamma'} \subseteq T^\gamma \subseteq T^{\vec{c}^J}$.

Now examine the edge $f_{a^*}$ directed out of $s^*$, with label $x^* * y^* = z^*$. By definition of $a^* = a_{w^*}$, $\{x^*, y^*\} \cap W(w^*) \ne \emptyset$. By $F$-semantic incrementality of $P$ at $s^*$ and Lemma 4.1,
$$\{x^*, y^*\} \subseteq A_F(s^*) \subseteq \langle \{1\} \rangle_{T^{\gamma'}} \subseteq \langle \{1\} \rangle_{T^{\vec{c}^J}} = S^*(\vec{c}^J).$$
Therefore $S^*(\vec{c}^J) \cap W(w^*) \ne \emptyset$, which means either $\langle w^*, c_{w^*}^I \rangle \in S^*(\vec{c}^J)$ or $\langle u, \iota, c_{w^*}^I \rangle \in S^*(\vec{c}^J)$ for some parent $u$ with $v_\iota(u) = w^*$. By Lemma 4.1, either membership forces $c_{w^*}^I = c_{w^*}^J$, contradicting $w^* \in D$. Thus $\mathrm{proj}_{\bar{C}}$ is injective!

**Step 5 (Counting):**
By injectivity of $\mathrm{proj}_{\bar{C}}$, $|Y_{r, C}| \le k^{n - 1 - p}$ for every $r \in V(P) \setminus \{\mathrm{ACCEPT}\}$ and $C \in \binom{V(G) \setminus \{u_{\mathrm{root}}\}}{p}$. Summing over all pairs $(r, C)$:
$$k^{n-1} = |Y| = \sum_{r \in V(P) \setminus \{\mathrm{ACCEPT}\}} \sum_{C \in \binom{V(G) \setminus \{u_{\mathrm{root}}\}}{p}} |Y_{r, C}| \le (|V(P)| - 1) \binom{n - 1}{p} k^{n - 1 - p}.$$
Dividing by $k^{n - 1 - p} > 0$ yields $|V(P)| \ge 1 + k^p / \binom{n-1}{p}$. $\square$

---

## 5. Unrestricted Upper Bounds and Main Corollaries

First we record two elementary deterministic unrestricted $m$-way branching program upper bounds and one elementary factorial inequality.

**Proposition 5.1 (Deterministic unrestricted $m$-way BP upper bounds on $\mathcal{G}_{G,k}$ and $\mathcal{A}_{G,k}$):**
Let $G = (V, E)$ be a connected rooted simple in-degree-2 DAG on $n \ge 3$ vertices, $k \ge 2$, and $m = (n+1) + nk + 2k|V_{\mathrm{int}}|$.
1. There is an acyclic deterministic unrestricted $m$-way branching program of size **$3$** that computes $m\text{-}\mathrm{GEN}$ on $\mathcal{G}_{G,k}$.
2. There is an acyclic deterministic unrestricted $m$-way branching program of size **$(n - 1)k + 3 < m$** that computes $m\text{-}\mathrm{GEN}$ on $\mathcal{A}_{G,k}$.

*Proof.*
(1) Take $3$ nodes: the root $q_0$, $\mathrm{ACCEPT}$, and $\mathrm{REJECT}$. At $q_0$, query the single Type (iv) root pair $(\langle u_{\mathrm{root}}, 1, 1 \rangle, \langle u_{\mathrm{root}}, 2, 1 \rangle)$; route the edge labeled $m = \langle u_{\mathrm{root}}, 1 \rangle$ to $\mathrm{ACCEPT}$ and all other $m - 1$ edges to $\mathrm{REJECT}$. For every $T_{\mathrm{const}}^{\vec{c}} \in \mathcal{G}_{G,k}$, this pair evaluates to $\langle u_{\mathrm{root}}, c_{u_{\mathrm{root}}} \rangle$, which equals $m$ iff $c_{u_{\mathrm{root}}} = 1$, matching Lemma 4.1.

(2) For each $u \in [n]$, let $\mu(u) \in \{0, \dots, k-1\}$ be the number of directed paths in $G$ from $u$ to $u_{\mathrm{root}}$ modulo $k$ (computed in reverse topological order: $\mu(u_{\mathrm{root}}) = 1 \bmod k$, and $\mu(v) = \sum_{u : v \in \{v_1(u), v_2(u)\}} \mu(u) \bmod k$). By induction on $G$, for every shift vector $\vec{s} \in [k]^n$,
$$c_{u_{\mathrm{root}}}(\vec{s}) - 1 \equiv \sum_{u = 1}^{n} \mu(u) (s_u - 1) \pmod{k},$$
so $c_{u_{\mathrm{root}}}(\vec{s}) = 1 \iff \sum_{u=1}^n \mu(u)(s_u - 1) \equiv 0 \pmod{k}$. Moreover, for each $u \in [n]$, a single query $q_u$ recovers $\langle u, s_u \rangle$ directly from $T_{\mathrm{aff}}^{\vec{s}}$:
- if $u \in V_{\mathrm{leaf}}$, set $q_u = (2, u + 1)$, which yields $T_{\mathrm{aff}}^{\vec{s}}(2, u+1) = \langle u, s_u \rangle$;
- if $u \in V_{\mathrm{int}}$, set $q_u = (\langle u, 1, 1 \rangle, \langle u, 2, 1 \rangle)$, which yields $T_{\mathrm{aff}}^{\vec{s}}(\langle u, 1, 1 \rangle, \langle u, 2, 1 \rangle) = \langle u, (0 + 0 + s_u - 1) \bmod k + 1 \rangle = \langle u, s_u \rangle$.

Construct an acyclic layered deterministic $m$-way branching program $B_{\mathrm{aff}}$ with node set
$$\{(1, 0)\} \cup \{(u, r) : 2 \le u \le n,\ 0 \le r \le k - 1\} \cup \{\mathrm{ACCEPT}, \mathrm{REJECT}\},$$
of size $1 + (n - 1)k + 2 = (n - 1)k + 3$. (Since $|V_{\mathrm{int}}| \ge 1$ and $k \ge 2$, $m = (n+1) + nk + 2k|V_{\mathrm{int}}| \ge n + 1 + nk + 2k > (n-1)k + 3$.) From each node $(u, r)$ ($1 \le u \le n$), query $q_u$:
- For each $a \in [k]$, let $r' = (r + \mu(u)(a - 1)) \bmod k$; route the edge labeled $q_u = \langle u, a \rangle$ to $(u + 1, r')$ if $u < n$, and to $\mathrm{ACCEPT}$ (if $r' = 0$) or $\mathrm{REJECT}$ (if $r' \ne 0$) if $u = n$.
- Route all remaining $m - k$ outgoing edges to $\mathrm{REJECT}$.

On input $T_{\mathrm{aff}}^{\vec{s}} \in \mathcal{A}_{G,k}$, by induction on $u = 1, \dots, n$, $B_{\mathrm{aff}}$ reaches $(u, \sum_{t=1}^{u-1} \mu(t)(s_t - 1) \bmod k)$ and accepts iff $\sum_{t=1}^n \mu(t)(s_t - 1) \equiv 0 \pmod{k}$, i.e., iff $c_{u_{\mathrm{root}}}(\vec{s}) = 1$. $\square$

**Lemma 5.2 (Elementary factorial bound):** For every integer $h \ge 1$, $3^h \cdot h! \ge h^h$.

*Proof.* By induction on $h \ge 1$: for $h = 1$, $3 \ge 1$. For $h \ge 1$, the binomial theorem and $j! \ge 2^{j-1}$ ($j \ge 1$) give
$$(h + 1)^h = h^h \sum_{j=0}^{h} \binom{h}{j} \frac{1}{h^j} \le h^h \sum_{j=0}^{h} \frac{1}{j!} \le h^h \left(1 + \sum_{j=1}^{h} \frac{1}{2^{j-1}}\right) = h^h \left(3 - \frac{1}{2^{h-1}}\right) < 3 h^h.$$
Multiplying by $h + 1$ and applying the induction hypothesis yields $(h+1)^{h+1} < 3(h+1) h^h \le 3^{h+1} (h+1)!$. $\square$

### 5.1. Corollary 5.3: 100% Self-Contained Exponential Separation ($\mathcal{G}_{\Pi_h, 6h}$ and $\mathcal{A}_{\Pi_h, 6h}$)

**Corollary 5.3:**
1. *(Self-contained via Cook's Pyramid DAG $\Pi_h$.)* For every integer $h \ge 2$, let $n = \frac{h(h+1)}{2}$, $k = 6h$, and $m(h) = (n+1) + nk + 2k\frac{h(h-1)}{2} = 9h^3 - \frac{5}{2}h^2 + \frac{1}{2}h + 1 < 9h^3$. Then:
   - Deterministic unrestricted $m(h)$-way branching programs solve $\mathcal{G}_{\Pi_h, 6h}$ in size **$3$** and $\mathcal{A}_{\Pi_h, 6h}$ in size **$(n-1)k + 3 < m(h)$**.
   - Every nondeterministic semantic-incremental (even $F$-semantic incremental, possibly cyclic) $m(h)$-way branching program solving $F \in \{\mathcal{G}_{\Pi_h, 6h}, \mathcal{A}_{\Pi_h, 6h}\}$ has size strictly greater than
     $$1 + 2^h > 1 + 2^{(m(h)/9)^{1/3}}.$$
2. *(Sharper exponent via Paul–Tarjan–Celoni 1977.)* Using the Paul–Tarjan–Celoni [PTC77] family of rooted in-degree-$\le 2$ DAGs on $n_t$ vertices with $p_{\mathrm{std}}(G_t) \ge c_0 n_t / \log_2 n_t$ (upgraded to exact in-degree $2$ via Lemma 3.2(2), so $p_t = p_{\mathrm{slide}}(G'_t) \ge c_1 n'_t / \log_2 n'_t$ for a constant $c_1 > 0$ and all large $t$) and setting $k_t = \lceil 6 n'_t / p_t \rceil = \Theta(\log n'_t)$ (so $m_t = \Theta(n'_t \log n'_t)$):
   - Deterministic unrestricted $m_t$-way BPs solve $\mathcal{G}_{G'_t, k_t}$ in size **$3$** and $\mathcal{A}_{G'_t, k_t}$ in size **$< m_t$**.
   - Every nondeterministic semantic-incremental $m_t$-way BP solving $\mathcal{G}_{G'_t, k_t}$ or $\mathcal{A}_{G'_t, k_t}$ requires size **$2^{\Omega(m_t / \log^2 m_t)}$**.

*Proof.*
(1) For $\Pi_h$ ($h \ge 2$), $n - 1 = \frac{h^2 + h}{2} - 1 < h^2$ (since $h^2 - h + 2 > 0$). By Lemma 5.2,
$$\binom{n - 1}{h} \le \frac{(n - 1)^h}{h!} < \frac{(h^2)^h}{h^h / 3^h} = (3h)^h.$$
By Lemma 3.3 ($p_{\mathrm{slide}}(\Pi_h) = h$) and Theorem 4.2 with $k = 6h$,
$$|V(P)| \ge 1 + \frac{(6h)^h}{\binom{n - 1}{h}} > 1 + \frac{(6h)^h}{(3h)^h} = 1 + 2^h.$$
Furthermore, $9h^3 - m(h) = \frac{1}{2}(5h^2 - h - 2) > 0$ for all $h \ge 2$, so $h > (m(h)/9)^{1/3}$ and $1 + 2^h > 1 + 2^{(m(h)/9)^{1/3}}$. The unrestricted upper bounds follow directly from Proposition 5.1.

(2) By Lemma 5.2, $\binom{n'_t - 1}{p_t} < \frac{(n'_t)^{p_t}}{p_t^{p_t} / 3^{p_t}} = \left(\frac{3 n'_t}{p_t}\right)^{p_t}$. With $k_t = \lceil 6 n'_t / p_t \rceil \ge 6 n'_t / p_t$, Theorem 4.2 gives $|V(P)| > 1 + 2^{p_t}$. Since $p_t = \Omega(n'_t / \log n'_t)$ and $m_t \le (3 k_t + 1) n'_t + 1 = O(n'_t \log n'_t)$, we have $n'_t = \Omega(m_t / \log m_t)$ and $p_t = \Omega(m_t / \log^2 m_t)$, yielding $|V(P)| = 2^{\Omega(m_t / \log^2 m_t)}$. $\square$

### 5.2. Corollary 5.4: Superpolynomial Separation on a Total, Coordinate-Restricted (Zero-Promise) GEN Subproblem $\mathrm{TreeGEN}_{h,k}$

To show that the separation does not rely on any global correlation or promise across table entries, define the **total, coordinate-restricted** subproblem $\mathrm{TreeGEN}_{h,k} \subseteq [m]^{[m]\times[m]}$ for $G = T^h$ ($h \ge 2$, $n = 2^h - 1$, $|V_{\mathrm{int}}| = 2^{h-1} - 1$, $m = (2^{h+1} - 3)k + 2^h$) as follows:
- Types (i), (iii), and (v) are fixed to the constants $T(1, u) = u + 1$, $T(u+1, \langle v_\iota(u), a \rangle) = \langle u, \iota, a \rangle$, and $T(x, y) = 1$ (unused pairs).
- Every leaf cell $(2, w+1)$ ($w \in V_{\mathrm{leaf}}$) ranges *independently* over $\{\langle w, 1 \rangle, \dots, \langle w, k \rangle\}$.
- Every internal-node cell $(\langle u, 1, b_1 \rangle, \langle u, 2, b_2 \rangle)$ ($u \in V_{\mathrm{int}}$, $(b_1, b_2) \in [k]^2$) ranges *independently* over $\{\langle u, 1 \rangle, \dots, \langle u, k \rangle\}$.

Thus $\mathrm{TreeGEN}_{h,k}$ is a pure Cartesian product of independent cell ranges (the exact structural analogue of $\mathrm{GEN}(1\mathrm{row})$ and $\mathrm{GEN}(2\mathrm{rows})$ in TR05-136 §2.1), in exact bijection with the Boolean Tree Evaluation problem $\mathrm{BT}_2^h(k)$: by the same induction as Lemma 4.1, an instance $T^I \in \mathrm{TreeGEN}_{h,k}$ satisfies $m \in \langle \{1\} \rangle_{T^I}$ iff the root value $u_{\mathrm{root}}^I = 1$ in $\mathrm{BT}_2^h(k)$.

**Corollary 5.4:**
For every integer $\ell \ge 16$, set $k = 2^\ell$ and $h = \lfloor \ell / (2 \lfloor \log_2 \ell \rfloor) \rfloor \ge 2$, with $m = (2^{h+1} - 3)k + 2^h$. Then:
1. *(Polynomial-size unrestricted deterministic BPs via Cook–Mertz 2024 / Goldreich 2024.)* $\mathrm{TreeGEN}_{h,k}$ is solved by acyclic **deterministic unrestricted** $m$-way branching programs of **polynomial size $m^{O(1)}$**.
2. *(Superpolynomial lower bound for nondeterministic semantic-incremental BPs.)* Every **nondeterministic semantic-incremental** (even $\mathrm{TreeGEN}_{h,k}$-semantic incremental, possibly cyclic) $m$-way branching program solving $\mathrm{TreeGEN}_{h,k}$ requires size
   $$|V(P)| > 1 + \left(\frac{k}{2^h}\right)^h \ge 1 + 2^{\frac{7}{8} \ell h} = m^{\Omega(\log m / \log \log m)}.$$

*Proof.*
(1) An instance $T^I \in \mathrm{TreeGEN}_{h,k}$ encodes a $\mathrm{BT}_2^h(k)$ instance $I$ of binary description length $N_{\mathrm{bin}} = O(2^h k^2 \log k) = \mathrm{poly}(m)$ (since $2^h < m$ and $k < m$). By Cook and Mertz (STOC 2024, Theorem 5.2; ECCC TR23-174, Theorem 15; see also Goldreich, ECCC TR24-109, Theorem 2 in rev. 0/1 / Theorem 3 in rev. 2), there is a deterministic Turing machine $M$ deciding $\mathrm{BT}_2^h(k)$ in worktape space $O(\log k + h \log \log k)$ (and total space including input-head position $S = O(\log k + h \log \log k + \log N_{\mathrm{bin}}) = O(\log k + h \log \log k)$). Since $h \le \ell / (2 \lfloor \log_2 \ell \rfloor)$ and $\ell = \log_2 k$, we have $h \log_2 \ell = O(\ell) = O(\log k)$ and $h \le \ell / 8$, so $S = O(\ell) = O(\log m)$.

Standard simulation converts $M$ into an acyclic layered deterministic $m$-way branching program: $M$ has $C = 2^{O(S)} = m^{O(1)}$ configurations and halts within $C$ steps, yielding at most $C^2 + 2 = m^{O(1)}$ layered states. Whenever $M$ queries a bit of $l_w^I$ or $f_u^I(b_1, b_2)$, the branching program queries the single $m\text{-}\mathrm{GEN}$ cell $(2, w+1)$ or $(\langle u, 1, b_1 \rangle, \langle u, 2, b_2 \rangle)$, extracts the bit from the branch outcome $\langle u, a \rangle$ ($a \in [k]$), routes all outcomes outside $\{\langle u, a \rangle : a \in [k]\}$ to $\mathrm{REJECT}$, and advances to the next layered configuration. The resulting acyclic deterministic unrestricted $m$-way BP solves $\mathrm{TreeGEN}_{h,k}$ in size $m^{O(1)}$.

(2) Because $\mathcal{G}_{T^h, k} \subseteq \mathrm{TreeGEN}_{h,k}$, any nondeterministic $\mathrm{TreeGEN}_{h,k}$-semantic incremental $m$-way BP $P$ solving $\mathrm{TreeGEN}_{h,k}$ is also $\mathcal{G}_{T^h, k}$-semantic incremental and solves $\mathcal{G}_{T^h, k}$. By Lemma 3.4 ($p_{\mathrm{slide}}(T^h) = h$) and Theorem 4.2,
$$|V(P)| \ge 1 + \frac{k^h}{\binom{2^h - 2}{h}} > 1 + \frac{k^h}{(2^h)^h} = 1 + \left(\frac{k}{2^h}\right)^h,$$
where the strict inequality holds because $\binom{2^h - 2}{h} < \frac{(2^h)^h}{h!} < (2^h)^h$ for all $h \ge 2$. For $\ell \ge 16$, we have $\lfloor \log_2 \ell \rfloor \ge 4$, so $h \le \ell / 8$, hence $k / 2^h = 2^{\ell - h} \ge 2^{7\ell/8}$, and $m = (2^{h+1} - 3)2^\ell + 2^h < 2^{\ell + h + 1} < 2^{2\ell}$, so $\ell > \frac{1}{2} \log_2 m$ and $h = \Theta(\log m / \log \log m)$. Therefore $|V(P)| > 1 + 2^{\frac{7}{8} \ell h} = m^{\Omega(\log m / \log \log m)}$. $\square$

### 5.3. Corollary 5.6: Exponential Lower Bound for Full $m\text{-}\mathrm{GEN}$

**Lemma 5.5 (Monotonicity under padding):**
For any integers $2 \le m_0 \le m$, if there is a nondeterministic semantic-incremental $m$-way branching program $P$ computing full $m\text{-}\mathrm{GEN}$, then there is a nondeterministic semantic-incremental $m_0$-way branching program $P_0$ of size $|V(P_0)| \le |V(P)|$ computing full $m_0\text{-}\mathrm{GEN}$.

*Proof.* Define the injective embedding $\phi : [m_0] \to [m]$ by $\phi(x) = x$ for $1 \le x < m_0$ and $\phi(m_0) = m$. For each $m_0\text{-}\mathrm{GEN}$ instance $g_0 : [m_0]^2 \to [m_0]$, define the $m\text{-}\mathrm{GEN}$ instance $\widehat{g}_0 : [m]^2 \to [m]$ by $\widehat{g}_0(\phi(x), \phi(y)) = \phi(g_0(x, y))$ for $x, y \in [m_0]$ and $\widehat{g}_0(a, b) = 1$ whenever $a \notin \phi([m_0])$ or $b \notin \phi([m_0])$. Since $\phi(\langle \{1\} \rangle_{T^{g_0}})$ contains $1 = \phi(1)$ and is closed under $\widehat{g}_0$, we have $\langle \{1\} \rangle_{T^{\widehat{g}_0}} = \phi(\langle \{1\} \rangle_{T^{g_0}}) \subseteq \phi([m_0])$, so $\widehat{g}_0$ is positive iff $g_0$ is positive.

Construct $P_0$ from $P$ on the same vertex set $V(P_0) = V(P)$ as follows:
1. Delete every labeled edge $e = (u, v)$ whose label $a * b = c$ satisfies $\{a, b, c\} \not\subseteq \phi([m_0])$.
2. Keep all unlabeled edges, and relabel every remaining labeled edge $\phi(x) * \phi(y) = \phi(z)$ to $x * y = z$.

We verify that no instance $\widehat{g}_0$ can traverse any deleted edge $e = (u, v)$ labeled $a * b = c$ in $P$:
- If $a \notin \phi([m_0])$ or $b \notin \phi([m_0])$, suppose $\widehat{g}_0$ reached $u$ along a walk $\pi$; excising cycles yields a consistent path $\pi' \in \mathrm{genpaths}_P(u)$ followed by $\widehat{g}_0$, so semantic incrementality of $P$ at $u$ would give $\{a, b\} \subseteq A_{\mathrm{GEN}, P}(u) \subseteq \langle \{1\} \rangle_{T^{\pi'}} \subseteq \langle \{1\} \rangle_{T^{\widehat{g}_0}} \subseteq \phi([m_0])$, a contradiction.
- If $a, b \in \phi([m_0])$ and $c \notin \phi([m_0])$, then $\widehat{g}_0(a, b) \in \phi([m_0])$ cannot equal $c$.

Hence $P_0$ accepts $g_0$ iff $P$ accepts $\widehat{g}_0$, so $P_0$ computes full $m_0\text{-}\mathrm{GEN}$ with $|V(P_0)| = |V(P)|$. Finally, $P_0$ is semantic incremental: for any consistent path $\pi_0 \in \mathrm{genpaths}_{P_0}(u)$, applying $\phi$ to its edge labels gives a consistent path $\pi \in \mathrm{genpaths}_P(u)$ with $T^\pi = \{(\phi(x), \phi(y), \phi(z)) : (x, y, z) \in T^{\pi_0}\}$ and $\langle \{1\} \rangle_{T^\pi} = \phi(\langle \{1\} \rangle_{T^{\pi_0}})$. Thus for every edge out of $u$ labeled $x * y = z$ in $P_0$ (originating from $\phi(x) * \phi(y) = \phi(z)$ in $P$), $\{\phi(x), \phi(y)\} \subseteq A_{\mathrm{GEN}, P}(u) \subseteq \langle \{1\} \rangle_{T^\pi} = \phi(\langle \{1\} \rangle_{T^{\pi_0}})$, whence $\{x, y\} \subseteq \langle \{1\} \rangle_{T^{\pi_0}}$ by injectivity of $\phi$. Therefore $\{x, y\} \subseteq A_{\mathrm{GEN}, P_0}(u)$. $\square$

**Corollary 5.6 (Exponential lower bound for full $m\text{-}\mathrm{GEN}$):**
1. *(100% self-contained, all $m \ge 64$.)* Every nondeterministic semantic-incremental $m$-way branching program (possibly cyclic) computing full $m\text{-}\mathrm{GEN}$ has size strictly greater than
   $$1 + \frac{1}{2} \cdot 2^{(m/9)^{1/3}} \quad \text{for every integer } m \ge 64.$$
2. *(Sharper exponent via PTC77.)* Every nondeterministic semantic-incremental $m$-way branching program computing full $m\text{-}\mathrm{GEN}$ has size $2^{\Omega(m / \log^2 m)}$ for all sufficiently large $m$ (using the dyadic PTC77 family with bounded ratio $m_{t+1}/m_t = O(1)$ and Lemma 5.5).

*Proof.*
(1) Recall $m(h) = 9h^3 - \frac{5}{2}h^2 + \frac{1}{2}h + 1$, which satisfies $m(2) = 64$, $m(h) < 9h^3$, and $m(h+1) - m(h) = 27h^2 + 22h + 7 > 0$ for all $h \ge 2$. Given any $m \ge 64$, let $h \ge 2$ be the largest integer such that $m(h) \le m$. Then $m < m(h+1) < 9(h+1)^3$, so $h + 1 > (m/9)^{1/3}$ and $2^h > \frac{1}{2} \cdot 2^{(m/9)^{1/3}}$. By Lemma 5.5, any nondeterministic semantic-incremental $m$-way BP $P$ for full $m\text{-}\mathrm{GEN}$ gives a nondeterministic semantic-incremental $m(h)$-way BP $P_0$ of size $\le |V(P)|$ for full $m(h)\text{-}\mathrm{GEN}$, which in particular computes $\mathcal{G}_{\Pi_h, 6h}$. By Corollary 5.3(1), $|V(P)| \ge |V(P_0)| > 1 + 2^h > 1 + \frac{1}{2} \cdot 2^{(m/9)^{1/3}}$.

(2) Follows identically from Corollary 5.3(2) and Lemma 5.5. $\square$

---

## 6. Scope and What Is Not Established

- **Established unconditionally:**
  - *Full $m\text{-}\mathrm{GEN}$ lower bound (most general incremental model):* Exponential lower bounds ($> 1 + \frac{1}{2} 2^{(m/9)^{1/3}}$ for all $m \ge 64$, 100% self-contained; $2^{\Omega(m/\log^2 m)}$ via PTC77) for **nondeterministic semantic-incremental** $m$-way branching programs solving full $m\text{-}\mathrm{GEN}$ (closing both TR05-136 Abstract and Wehr 2011 §5).
  - *Negative resolution of TR05-136 Abstract ("as powerful as unrestricted BPs for GEN problems"):* Exponential separations between deterministic unrestricted $m$-way BPs and nondeterministic semantic-incremental $m$-way BPs on $\mathcal{G}_{\Pi_h, 6h}$ (size $3$ vs. $> 1 + 2^{(m/9)^{1/3}}$) and $\mathcal{A}_{\Pi_h, 6h}$ (size $< m$ vs. $> 1 + 2^{(m/9)^{1/3}}$), strengthened to $2^{\Omega(m/\log^2 m)}$ via PTC77; and a superpolynomial separation ($m^{O(1)}$ via Cook–Mertz 2024 / Goldreich 2024 vs. $m^{\Omega(\log m / \log \log m)}$) on the total, coordinate-restricted (zero-promise) subproblem $\mathrm{TreeGEN}_{h,k}$.
- **Not established:**
  - Separating incremental from unrestricted BPs on **full** $m\text{-}\mathrm{GEN}$ (unrestricted domain $[m]^{m^2}$) would require an $o(2^{m/\log^2 m})$ unrestricted BP upper bound for full $m\text{-}\mathrm{GEN}$ (and a polynomial upper bound would imply $\mathsf{P} \subseteq \mathsf{L}/\mathrm{poly}$ or $\mathsf{NL}/\mathrm{poly}$), which remains open.
  - Lower bounds for **nondeterministic thrifty** branching programs on Tree Evaluation for general height $h \ge 5$ (where thriftiness is enforced only on accepting computations, permitting white/fractional pebbling) remain open.
  - Separating **semantic** incremental from **syntactic** incremental BPs (TR05-136 §1 Bullet 1) and separating incremental from unrestricted BPs specifically on $\mathrm{GEN}(2\mathrm{rows})$ remain open.

---

## 7. Exact Computational Verification

All core finite-case lemmas, exact pebbling numbers, pyramid cut-path constructions, DAG-GEN closures, unrestricted deterministic BPs (both size-$3$ for $\mathcal{G}_{G,k}$ and explicit layered size-$(n-1)k+3$ for $\mathcal{A}_{G,k}$), padding reduction, exact integer inequalities ($3^h h! \ge h^h$, $m(h) < 9h^3$, $(6h)^h > 2^h \binom{n-1}{h}$, and $\mathrm{TreeGEN}_{h,k}$ parameters), and the Pebbling Extractor + Earliest-Use Splicing Lemma on both valid and adversarial (bottleneck-merging) nondeterministic branching programs are verified in exact integer arithmetic by `verify.py`.
