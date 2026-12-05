# The Road Coloring Game Is $\mathsf{coNP}$-Hard (for Alice) / $\mathsf{NP}$-Hard (for Bob) for Constant Out-Degree

- **Target:** [`targets/fominykh-1205.2174-road-coloring-game/TARGET.md`](./TARGET.md)
- **Primary Source:** Födor M. Fominykh, Pavel V. Martyugin, and Mikhail V. Volkov, *"P(l)aying for Synchronization"*, `arXiv:1205.2174v2` [cs.FL] (May 2012; *CIAA 2012*, LNCS 7381; *Int. J. Found. Comput. Sci.* 24(6):765–780, 2013), Section 4 (*Open problems — Road Coloring games*, Problem 1, `main.tex` lines 709–739).
- **Main Result:** **NO (unless $\mathsf{P} = \mathsf{NP}$)** — for every fixed constant out-degree $k \ge 9$, deciding whether Alice (first player) has a winning strategy in the Road Coloring game on a digraph $G$ of out-degree $k$ is **$\mathsf{coNP}$-hard** under polynomial-time many-one ($\le_m^{\mathsf{P}}$) reductions (equivalently, deciding whether Bob has a winning strategy is **$\mathsf{NP}$-hard**), and belongs to $\mathsf{PSPACE}$. This holds even when $G$ is restricted to **strongly connected, aperiodic** (Trahtman-admissible) digraphs. Consequently, no polynomial-time algorithm decides the winner of the Road Coloring game on digraphs of constant out-degree unless $\mathsf{P} = \mathsf{NP}$.
- **Exact Zero-Float Verification:** [`verify.py`](./verify.py) (pure `int` arithmetic, AST-audited zero `float` literals, zero `float()` calls, and zero `/` (`ast.Div`) operators, exit code `0`).

---

## 1. Model, Exact Problem Statement, and $\mathsf{PSPACE}$ Upper Bound

Following Fominykh–Martyugin–Volkov (`1205.2174v2` §4, lines 709–725):
- A **digraph of out-degree $k$** is a finite directed multigraph $G = (Q, E)$ (self-loops and parallel edges permitted, as in `Fig. 1` and the Černý series) in which every vertex $q \in Q$ has exactly $k$ outgoing edges.
- Fix an alphabet $\Sigma$ of size $k$. A **coloring** of $G$ assigns to each edge $e \in E$ a letter $\sigma(e) \in \Sigma$ such that the $k$ edges leaving each vertex $q \in Q$ receive distinct letters, turning $G$ into a complete deterministic finite automaton (DFA) $\mathcal{A} = (Q, \Sigma, \delta)$.
- A DFA $\mathcal{A} = (Q, \Sigma, \delta)$ is **synchronizing** if there exists a word $w \in \Sigma^*$ with $|\delta(Q, w)| = 1$ (equivalently, every unordered pair $\{p, q\} \in \binom{Q}{2}$ is **mergeable**, i.e., admits $w \in \Sigma^*$ with $\delta(p, w) = \delta(q, w)$).
- **The Road Coloring Game (`1205.2174v2` lines 718–720):** Alice (first player) and Bob (second player) alternately label one currently unlabeled edge $e \in E$ by a letter $\sigma \in \Sigma$ not already assigned to another edge leaving the same vertex, until all $k|Q|$ edges are labeled. Alice wins if the resulting DFA is synchronizing; Bob wins otherwise.
- **Problem 1 (`1205.2174v2` lines 722–725):** *"Is there an algorithm that, given a digraph $G$ of constant out-degree, decides in polynomial in the size of $G$ time which player has a winning strategy in the Road Coloring game on $G$?"*

**Proposition 1 ($\mathsf{PSPACE}$ Membership).** Deciding whether Alice has a winning strategy in the Road Coloring game on a digraph $G = (Q, E)$ of out-degree $k$ belongs to $\mathsf{PSPACE}$ (even when $k$ is part of the input).

*Proof.* Every play terminates after exactly $k|Q|$ plies. An alternating Turing machine simulates Alice's turns existentially and Bob's turns universally in $O(k|Q|\log(k|Q|))$ space, and at a leaf checks whether the completed DFA is synchronizing via backward BFS on the pair graph $\binom{Q}{2}$ in $O(k|Q|^2)$ time. Since $\mathsf{APTIME} = \mathsf{PSPACE}$, the decision problem lies in $\mathsf{PSPACE}$. $\square$

---

## 2. Two-Side Pigeonhole Collapse and Reachable Matchings

Fix an integer out-degree $k \ge 7$ (we will use $k \ge 9$) and alphabet $\Sigma = \{0, 1, \dots, k - 1\}$.

**Definition 1 (Two-Side Pigeonhole Digraph).** A **two-side Pigeonhole digraph** of out-degree $k$ with signal degrees in $\{2, 3\}$ is a directed multigraph $G = (A \sqcup B, E)$ with distinguished **hubs** $s_0 \in A$ and $s_1 \in B$ such that:
- every vertex $u \in A$ has $s(u) \in \{2, 3\}$ outgoing **signal edges** $\mathrm{sig}_A(u) = (b_1, \dots, b_{s(u)}) \in B^{s(u)}$ (parallel signal edges permitted) and $k - s(u) \ge k - 3$ parallel **sink edges** directed to $s_0$;
- every vertex $v \in B$ has $s(v) \in \{2, 3\}$ outgoing **signal edges** $\mathrm{sig}_B(v) = (a_1, \dots, a_{s(v)}) \in A^{s(v)}$ and $k - s(v) \ge k - 3$ parallel **sink edges** directed to $s_1$.

Given any coloring $\mathcal{A}$ of $G$, for each $x \in A \sqcup B$ let $L(x) \in \binom{\Sigma}{s(x)}$ denote the set of letters assigned to the signal edges leaving $x$.

**Lemma 1 (Pigeonhole Collapse).** Let $G = (A \sqcup B, E)$ be a two-side Pigeonhole digraph of out-degree $k \ge 7$. For **every** coloring $\mathcal{A}$ of $G$:
1. Every pair $\{u, u'\} \subseteq A$ merges to $s_0$ in one step, and every pair $\{v, v'\} \subseteq B$ merges to $s_1$ in one step.
2. Every cross-pair $\{u, v\} \in A \times B$ maps to $\{s_0, s_1\}$ in one step under at least one letter.
3. Consequently, $\mathcal{A}$ is **synchronizing** if and only if the single hub pair $\{s_0, s_1\}$ is mergeable.
4. Moreover, for any cross-pair $\{u, v\} \in A \times B$:
   - if $L(u) \neq L(v)$, then $\{u, v\}$ merges in at most two steps;
   - if $L(u) = L(v)$, then every $\sigma \in \Sigma \setminus L(u)$ maps $\{u, v\} \mapsto \{s_0, s_1\}$, while every $\sigma \in L(u)$ maps $\{u, v\}$ to the cross-pair $\{\delta(v, \sigma), \delta(u, \sigma)\} \in A \times B$.

*Proof.* Since $k \ge 7$ and $s(x) \le 3$, every vertex in $A$ has at least $k - 3$ sink edges to $s_0$, and every vertex in $B$ has at least $k - 3$ sink edges to $s_1$, with $(k - 3) + (k - 3) = 2k - 6 > k$.
- (1) For any $u, u' \in A$, the sets $\Sigma \setminus L(u)$ and $\Sigma \setminus L(u')$ each have size $\ge k - 3$, so by the pigeonhole principle their intersection is nonempty; any $\sigma$ in this intersection satisfies $\delta(u, \sigma) = s_0 = \delta(u', \sigma)$. The case $v, v' \in B$ is identical.
- (2) For any $u \in A$ and $v \in B$, $(\Sigma \setminus L(u)) \cap (\Sigma \setminus L(v)) \neq \emptyset$ by pigeonhole; any $\sigma$ in this intersection satisfies $\delta(u, \sigma) = s_0$ and $\delta(v, \sigma) = s_1$.
- (3) If $\{s_0, s_1\}$ is mergeable by a word $w$, then every pair in $A \times A$ or $B \times B$ merges in one step by (1), and every pair in $A \times B$ maps to $\{s_0, s_1\}$ in one step by (2) and then merges via $w$; hence $\mathcal{A}$ is synchronizing. The converse is immediate.
- (4) If $L(u) \neq L(v)$, pick $\sigma \in L(u) \triangle L(v)$. If $\sigma \in L(u) \setminus L(v)$, then $\delta(u, \sigma) \in B$ and $\delta(v, \sigma) = s_1 \in B$, which merge in at most one further step by (1); if $\sigma \in L(v) \setminus L(u)$, both images lie in $A$ and merge in at most one further step by (1). If $L(u) = L(v)$, the transition formula is immediate from Definition 1. $\square$

**Definition 2 (Static Collision Graph $\mathcal{R}_{\mathrm{all}}$ and Reachable Matching).** Let $G = (A \sqcup B, E)$ be a two-side Pigeonhole digraph with hubs $(s_0, s_1)$.
- Define the **static reachability graph** $\mathcal{R}_{\mathrm{all}} \subseteq A \times B$ as the smallest subset of $A \times B$ containing $(s_0, s_1)$ such that whenever $(u, v) \in \mathcal{R}_{\mathrm{all}}$ has $s(u) = s(v)$, for every $b \in \mathrm{sig}_A(u)$ and $a \in \mathrm{sig}_B(v)$ with $s(a) = s(b)$, we have $(a, b) \in \mathcal{R}_{\mathrm{all}}$. Define the **collision degree**
  $$\Delta(G) \;:=\; \max\Big(\max_{u \in A} \big|\{v \in B : (u, v) \in \mathcal{R}_{\mathrm{all}}\}\big|,\;\; \max_{v \in B} \big|\{u \in A : (u, v) \in \mathcal{R}_{\mathrm{all}}\}\big|\Big).$$
- A subset $\mathcal{R} \subseteq A \times B$ is a **Reachable Matching** from $(s_0, s_1)$ if:
  1. $(s_0, s_1) \in \mathcal{R}$;
  2. $\mathcal{R}$ is a **matching** (no $u \in A$ and no $v \in B$ belongs to two distinct pairs in $\mathcal{R}$);
  3. every $(u, v) \in \mathcal{R}$ satisfies $s(u) = s(v)$, and admits a bijection $\mu_{u, v} : \{1, \dots, s(u)\} \to \{1, \dots, s(v)\}$ between the signal edge lists $\mathrm{sig}_A(u) = (b_1, \dots, b_s)$ and $\mathrm{sig}_B(v) = (a_1, \dots, a_s)$ such that $(a_{\mu_{u, v}(t)}, b_t) \in \mathcal{R}$ for every $t \in \{1, \dots, s\}$.

  It is a **full Reachable Matching** if additionally $|\mathcal{R}| = |A| = |B|$ (every vertex of $A \sqcup B$ is matched).

**Theorem 1 (Game-Theoretic Equivalence for Bounded Collision Degree).** Let $G = (A \sqcup B, E)$ be a two-side Pigeonhole digraph of out-degree $k \ge 7$ with $|A| = |B|$ and signal degrees in $\{2, 3\}$ such that
$$\binom{k}{2} \;>\; 2\big(\Delta(G) - 1\big) \qquad \text{and} \qquad \binom{k}{3} \;>\; 2\big(\Delta(G) - 1\big).$$
Then:
1. If $G$ admits a **full** Reachable Matching $\mathcal{R}$ from $(s_0, s_1)$ (or any Reachable Matching, since $|A| = |B|$ makes $|Q \setminus V(\mathcal{R})| = 2(|A| - |\mathcal{R}|)$ even), then **Bob** has a winning strategy in the Road Coloring game on $G$.
2. If $G$ admits **no** Reachable Matching from $(s_0, s_1)$, then **Alice** has a winning strategy in the Road Coloring game on $G$.

*Proof.*
**(1) Bob's Mirroring Strategy.** Suppose $G$ admits a Reachable Matching $\mathcal{R}$ from $(s_0, s_1)$ with bijections $\mu_{u, v}$. Partition all $2k|\mathcal{R}|$ edges leaving vertices in $V(\mathcal{R})$ into $k|\mathcal{R}|$ disjoint 2-element edge pairs $\{e, \bar{e}\}$: for each $(u, v) \in \mathcal{R}$, pair the $t$-th signal edge of $u$ with the $\mu_{u, v}(t)$-th signal edge of $v$ ($1 \le t \le s(u)$), and pair the $k - s(u)$ sink edges of $u$ bijectively with the $k - s(v)$ sink edges of $v$. Partition the remaining $k|Q \setminus V(\mathcal{R})| = 2k(|A| - |\mathcal{R}|)$ edges outside $V(\mathcal{R})$ arbitrarily into disjoint 2-element pairs (noting that the number of outside edges is even; for a full Reachable Matching this set is empty).

Bob plays as follows:
- Whenever Alice labels an edge $e$ leaving a vertex in $V(\mathcal{R})$ with a legal letter $\sigma \in \Sigma$, Bob immediately labels its paired edge $\bar{e}$ with the **same** letter $\sigma$. By induction on turns, immediately before every turn of Alice, the set of letters already used at $u$ equals the set already used at $v$ for every $(u, v) \in \mathcal{R}$, and $e$ is unlabeled iff $\bar{e}$ is unlabeled; hence Bob's reply is always legal.
- Whenever Alice labels an edge outside $V(\mathcal{R})$, Bob labels any remaining unlabeled edge outside $V(\mathcal{R})$ with any legal letter (always possible since the count of unlabeled edges outside $V(\mathcal{R})$ is even before each Alice turn).

At termination, every $(u, v) \in \mathcal{R}$ satisfies $L(u) = L(v)$ and $\delta(\{u, v\}, \sigma) \in \mathcal{R}$ for every $\sigma \in \Sigma$ (landing at $\{s_0, s_1\} \in \mathcal{R}$ for $\sigma \notin L(u)$, and at $\{a_{\mu_{u,v}(t)}, b_t\} \in \mathcal{R}$ for $\sigma$ labeling the $t$-th signal edge of $u$). Hence $\{s_0, s_1\}$ never merges, so by Lemma 1(3) the completed DFA is non-synchronizing and **Bob wins**.

**(2) Alice's Fresh-Subset BFS Strategy.** Suppose $G$ admits no Reachable Matching from $(s_0, s_1)$. Alice maintains a matching $\mathcal{P} \subseteq \mathcal{R}_{\mathrm{all}}$ of processed pairs (initially $\mathcal{P} = \emptyset$) and a FIFO queue $\mathcal{Q} \subseteq A \times B$ of discovered pairs (initially $\mathcal{Q} = [(s_0, s_1)]$). Before each iteration of Alice's main loop, the following invariants hold (with Alice to move):
- **(I1)** Every vertex $w \in V(\mathcal{P})$ has all $s(w)$ of its signal edges labeled (so $L(w)$ is fixed) and **zero** sink edges labeled; every vertex $w \notin V(\mathcal{P})$ has **zero** edges labeled at all.
- **(I2)** Every pair $(u, v) \in \mathcal{P} \cup \mathcal{Q}$ is already reachable from $(s_0, s_1)$ via already-labeled signal edges of $V(\mathcal{P})$ (hence reachable from $(s_0, s_1)$ in *every* completion of the current partial coloring); every $(u, v) \in \mathcal{P}$ has $s(u) = s(v)$ and $L(u) = L(v)$, and all $s(u)$ pairs spawned by $(u, v)$ under the matched letters in $L(u) = L(v)$ have been pushed to $\mathcal{Q}$.
- **(I3)** For any two distinct pairs $(u_1, v_1), (u_2, v_2) \in \mathcal{P}$ such that $(u_1, v_2) \in \mathcal{R}_{\mathrm{all}}$ or $(u_2, v_1) \in \mathcal{R}_{\mathrm{all}}$, we have $L(u_1) \neq L(u_2)$.

All three invariants hold vacuously at the start ($\mathcal{P} = \emptyset$, $\mathcal{Q} = [(s_0, s_1)]$). In each iteration, Alice pops the front pair $(u, v)$ from $\mathcal{Q}$. If $(u, v) \in \mathcal{P}$, Alice skips it and pops the next pair. Otherwise, there are four cases:
- **Case 1 ($s(u) \neq s(v)$):** In every completion of the game, $|L(u)| = s(u) \neq s(v) = |L(v)|$, so $L(u) \neq L(v)$. By (I2) and Lemma 1(3)–(4), $\{s_0, s_1\}$ merges in every completion. Alice plays arbitrarily for the rest of the game and wins.
- **Case 2 ($s(u) = s(v)$ and both $u \in V(\mathcal{P})$ and $v \in V(\mathcal{P})$):** Since $(u, v) \notin \mathcal{P}$, there exist distinct pairs $(u, v_1), (u_2, v) \in \mathcal{P}$. Moreover, $(u, v)$ was spawned from some $(u', v') \in \mathcal{P} \subseteq \mathcal{R}_{\mathrm{all}}$ with $s(u') = s(v')$ and $s(u) = s(v)$, so $(u, v) \in \mathcal{R}_{\mathrm{all}}$. By (I3) and (I2), $L(u) \neq L(u_2) = L(v)$ is already locked in. By (I2) and Lemma 1(3)–(4), $\{s_0, s_1\}$ merges in every completion. Alice plays arbitrarily and wins.
- **Case 3 ($s(u) = s(v)$ and exactly one of $u, v$ lies in $V(\mathcal{P})$):** Without loss of generality, suppose $u \in V(\mathcal{P})$ and $v \notin V(\mathcal{P})$ (the symmetric case $v \in V(\mathcal{P}), u \notin V(\mathcal{P})$ is identical). By (I1), $L(u)$ is already fixed and nonempty ($s(u) \ge 2$); pick any $\sigma \in L(u)$. By (I1), $v$ has zero labeled edges. On her next turn, Alice labels a **sink edge** of $v$ with $\sigma$. Then $\sigma \in L(u) \setminus L(v)$ is permanently locked in; by (I2) and Lemma 1(3)–(4), $\{s_0, s_1\}$ merges in every completion. Alice plays arbitrarily and wins.
- **Case 4 ($s(u) = s(v) =: s \in \{2, 3\}$ and neither $u$ nor $v$ lies in $V(\mathcal{P})$):** Note that $(u, v) \in \mathcal{R}_{\mathrm{all}}$ as in Case 2, and by (I1) both $u$ and $v$ have zero labeled edges. Consider the set of forbidden subsets
  $$\mathcal{F}_{u, v} \;:=\; \big\{L(u') : (u', v') \in \mathcal{P} \text{ and } \big((u, v') \in \mathcal{R}_{\mathrm{all}} \text{ or } (u', v) \in \mathcal{R}_{\mathrm{all}}\big)\big\}.$$
  Since $(u, v) \in \mathcal{R}_{\mathrm{all}}$ itself has $v \notin V(\mathcal{P})$ and $u \notin V(\mathcal{P})$, at most $\Delta(G) - 1$ pairs $(u', v') \in \mathcal{P}$ satisfy $(u, v') \in \mathcal{R}_{\mathrm{all}}$, and at most $\Delta(G) - 1$ satisfy $(u', v) \in \mathcal{R}_{\mathrm{all}}$; hence $|\mathcal{F}_{u, v}| \le 2(\Delta(G) - 1) < \binom{k}{s}$. Alice chooses a fresh subset $S^* = \{\sigma_1, \dots, \sigma_s\} \in \binom{\Sigma}{s} \setminus \mathcal{F}_{u, v}$.

  Alice now executes $s$ rounds ($t = 1, \dots, s$):
  - In round $t$, Alice labels the $t$-th signal edge of $u$ with $\sigma_t$.
  - **Subcase 4a:** Bob replies by labeling an unlabeled **signal edge** of $v$ with $\sigma_t$. Alice proceeds to round $t + 1$.
  - **Subcase 4b:** Bob does **not** label a signal edge of $v$ with $\sigma_t$. Either Bob labeled a sink edge of $v$ with $\sigma_t$ (so $\sigma_t \in L(u) \setminus L(v)$ is already locked in), or $\sigma_t$ is still unused at $v$. In the latter case, since $v$ initially had $k - s \ge 4$ unlabeled sink edges and Bob touched at most one edge of $v$ in round $t$ (and zero sink edges in rounds $1, \dots, t-1$), at least $k - s - 1 \ge 3$ sink edges of $v$ remain unlabeled; on her next turn, Alice labels an unlabeled **sink edge** of $v$ with $\sigma_t$, permanently locking in $\sigma_t \in L(u) \setminus L(v)$. In either event, by (I2) and Lemma 1(3)–(4), $\{s_0, s_1\}$ merges in every completion, so Alice plays arbitrarily and wins.

  If Subcase 4a occurs for all $t = 1, \dots, s$, then all $s$ signal edges of $u$ and all $s$ signal edges of $v$ are labeled with $S^*$, zero sink edges of $u$ or $v$ were labeled, and no vertex outside $V(\mathcal{P}) \cup \{u, v\}$ was touched. Alice updates $\mathcal{P} \leftarrow \mathcal{P} \cup \{(u, v)\}$ and appends the $s$ newly spawned pairs $\{(\delta(v, \sigma_t), \delta(u, \sigma_t)) : 1 \le t \le s\}$ to $\mathcal{Q}$. All three invariants (I1)–(I3) are restored (note (I3) holds because $S^* \notin \mathcal{F}_{u, v}$).

Because every iteration of Case 4 strictly increases $|\mathcal{P}| \le |A|$, the loop must terminate. It cannot terminate by $\mathcal{Q}$ becoming empty, for then $\mathcal{P}$ would be a Reachable Matching from $(s_0, s_1)$ (contradicting the hypothesis). Hence Alice must hit Case 1, Case 2, Case 3, or Subcase 4b, locking in a merge of $\{s_0, s_1\}$ and winning the game. $\square$

---

## 3. The Order-32 Group $\Gamma_{\mathrm{NAE}}$ Realizing Positive `NAE-3-SAT`

We construct an explicit finite 2-group of order $32$ whose involutions on a fixed hyperplane realize the exact $\mathrm{NAE}$-3-SAT relation.

**Definition 3 (The Group $\Gamma_{\mathrm{NAE}}$).** Let $\Gamma_{\mathrm{NAE}} := \mathbb{F}_2^4 \times \mathbb{F}_2$ ($|\Gamma_{\mathrm{NAE}}| = 32$), writing elements as $g = (u, s) = (u_0, u_1, u_2, u_3, s) \in \mathbb{F}_2^5$. Define the bilinear map $B : \mathbb{F}_2^4 \times \mathbb{F}_2^4 \to \mathbb{F}_2$ by
$$B(u, v) \;:=\; u_0 v_0 + u_0 v_1 + u_0 v_2 + u_0 v_3 + u_1 v_2 + u_2 v_3 + u_1 v_3 \pmod 2,$$
and define the binary operation $\star$ on $\Gamma_{\mathrm{NAE}}$ by
$$(u, s) \star (v, t) \;:=\; \big(u \oplus v,\;\; s \oplus t \oplus B(u, v)\big).$$
Let $e_0 := (1,0,0,0,0)$, $e_1 := (0,1,0,0,0)$, $e_2 := (0,0,1,0,0)$, $e_3 := (0,0,0,1,0)$, and $z := (0,0,0,0,1)$, and for $q \in \{0, 1, 2, 3\}$ let $\pi_q : \Gamma_{\mathrm{NAE}} \to \mathbb{F}_2$ denote the projection $\pi_q(u, s) := u_q$.

**Lemma 2 (Algebraic Properties of $\Gamma_{\mathrm{NAE}}$).**
1. $(\Gamma_{\mathrm{NAE}}, \star)$ is a finite group of order $32$ with identity $1_\Gamma = (0,0,0,0,0)$ and central element $z = e_0 \star e_0$.
2. The four elements $\{e_0, e_1, e_2, e_3\}$ generate $\Gamma_{\mathrm{NAE}}$.
3. Each coordinate map $\pi_q : \Gamma_{\mathrm{NAE}} \to (\mathbb{F}_2, \oplus)$ ($q \in \{0, 1, 2, 3\}$) is a group homomorphism: $\pi_q(h \star g) = \pi_q(h) \oplus \pi_q(g)$.
4. For any $h = (1, x_1, x_2, x_3, t) \in \Gamma_{\mathrm{NAE}}$ with $\pi_0(h) = 1$, we have:
   $$h \star h = 1_\Gamma \quad \Longleftrightarrow \quad (x_1, x_2, x_3) \notin \{(0, 0, 0),\; (1, 1, 1)\} \quad \Longleftrightarrow \quad \mathrm{NAE}(x_1, x_2, x_3).$$
5. For every $h = (1, x_1, x_2, x_3, t) \in \Gamma_{\mathrm{NAE}}$, left-multiplication $L_h(g) := h \star g$ swaps the two halves $\Gamma_0 := \{g : \pi_0(g) = 0\}$ and $\Gamma_1 := \{g : \pi_0(g) = 1\}$, and respects the prefix hierarchy of the 4-level complete binary trees on $\Gamma_0$ and $\Gamma_1$ indexed by $(u_1, u_2, u_3, s) \in \mathbb{F}_2^4$: specifically, for every $\ell \in \{0, 1, 2, 3\}$, the prefix $(u_1, \dots, u_\ell)$ of $h \star (u_0, u_1, u_2, u_3, s)$ is $(u_1 \oplus x_1, \dots, u_\ell \oplus x_\ell)$ (depending only on $(u_1, \dots, u_\ell)$), and for fixed $(u_0, u_1, u_2, u_3)$ the two children $s \in \{0, 1\}$ map bijectively to the two children $s \oplus t \oplus B((1, x_1, x_2, x_3), (u_0, u_1, u_2, u_3)) \in \{0, 1\}$.

*Proof.*
(1) Because $B$ is bilinear over $\mathbb{F}_2$, it satisfies the 2-cocycle identity
$$B(u, v) \oplus B(u \oplus v, w) \;=\; B(u, v) \oplus B(u, w) \oplus B(v, w) \;=\; B(v, w) \oplus B(u, v \oplus w),$$
giving associativity of $\star$. Clearly $1_\Gamma = (0, 0)$ is the identity, $(u, s)^{-1} = (u, s \oplus B(u, u))$, and $e_0 \star e_0 = (0, B((1,0,0,0), (1,0,0,0))) = (0, 1) = z$, which commutes with all elements since $B(0, v) = B(u, 0) = 0$.

(2) Since $z = e_0^2 \in \langle e_0, e_1, e_2, e_3 \rangle$, every element $(u_0, u_1, u_2, u_3, s)$ equals $e_0^{u_0} \star e_1^{u_1} \star e_2^{u_2} \star e_3^{u_3} \star z^{s'}$ for a unique $s' \in \{0, 1\}$.

(3) Immediate from the first four coordinates of $(u, s) \star (v, t)$ being $u \oplus v$.

(4) For $h = (1, x_1, x_2, x_3, t)$, we have $h \star h = (0, B(u, u))$ where $u = (1, x_1, x_2, x_3)$ and (since $x_i^2 = x_i$ in $\mathbb{F}_2$)
$$B(u, u) \;=\; 1 + x_1 + x_2 + x_3 + x_1 x_2 + x_2 x_3 + x_1 x_3 \pmod 2.$$
Evaluating by Hamming weight $w = x_1 + x_2 + x_3 \in \{0, 1, 2, 3\}$:
- $w = 0$ ($(0,0,0)$): $B(u, u) = 1 + 0 + 0 = 1 \not\equiv 0$;
- $w = 1$: $B(u, u) = 1 + 1 + 0 = 2 \equiv 0$;
- $w = 2$: $B(u, u) = 1 + 2 + 1 = 4 \equiv 0$;
- $w = 3$ ($(1,1,1)$): $B(u, u) = 1 + 3 + 3 = 7 \equiv 1 \not\equiv 0$.
Thus $h^2 = 1_\Gamma \iff w \in \{1, 2\} \iff \mathrm{NAE}(x_1, x_2, x_3)$.

(5) Immediate from the explicit formula for $(1, x_1, x_2, x_3, t) \star (u_0, u_1, u_2, u_3, s)$. $\square$

---

## 4. Polynomial-Time Reduction from Positive `NAE-3-SAT` ($k \ge 9$)

Recall that **Positive `NAE-3-SAT`** (deciding, given $m \ge 3$ Boolean variables $x_0, \dots, x_{m-1}$ and $r \ge 1$ clauses $C_j = (x_{a_j}, x_{b_j}, x_{c_j})$ with distinct $a_j, b_j, c_j \in \{0, \dots, m-1\}$, whether there exists $x \in \{0, 1\}^m$ such that $(x_{a_j}, x_{b_j}, x_{c_j}) \notin \{(0,0,0), (1,1,1)\}$ for every $j$) is $\mathsf{NP}$-complete (Schaefer 1978, Theorem 2.1).

Fix any constant integer **$k \ge 9$**. Given a Positive `NAE-3-SAT` instance $\Phi = (m, \{C_0, \dots, C_{r-1}\})$, we construct a two-side Pigeonhole digraph $G_\Phi = (A \sqcup B, E)$ of out-degree $k$ with $|A| = |B|$ and signal degrees in $\{2, 3\}$. Every named abstract node $X$ creates a twin pair $(X^A, X^B) \in A \times B$ (so $|A| = |B|$ automatically).

### Primitive Gadget: `TagSplit` (Degree-2 vs. Degree-3 Tagged Binary Split)

We define two 2-step tagged binary splits on a pair $(X^A, X^B)$ targeting $\mathrm{Left} = (Y_L^A, Y_L^B)$ and $\mathrm{Right} = (Y_R^A, Y_R^B)$, using two fresh relay pairs $(L^A, L^B)$ and $(R^A, R^B)$:
- **Standard `TagSplit(X -> Left, Right)`:**
  - $\mathrm{sig}_A(X^A) = (L^B, R^B)$ ($s = 2$), $\mathrm{sig}_B(X^B) = (L^A, R^A)$ ($s = 2$);
  - $\mathrm{sig}_A(L^A) = (Y_L^B, Y_L^B)$ ($s = 2$), $\mathrm{sig}_B(L^B) = (Y_L^A, Y_L^A)$ ($s = 2$);
  - $\mathrm{sig}_A(R^A) = (Y_R^B, Y_R^B, Y_R^B)$ ($s = 3$), $\mathrm{sig}_B(R^B) = (Y_R^A, Y_R^A, Y_R^A)$ ($s = 3$).
  *Effect:* For any $(X_1^A, X_2^B)$ built with standard `TagSplit`, the degree mismatch $s(L) = 2 \neq 3 = s(R)$ uniquely forces $(L(X_2)^A, L(X_1)^B)$ and $(R(X_2)^A, R(X_1)^B)$ at step 1, which (via parallel edges) uniquely spawn **$(Y_L(X_1)^A, Y_L(X_2)^B)$** and **$(Y_R(X_1)^A, Y_R(X_2)^B)$** at step 2 (preserving orientation $X_1 \to A$, $X_2 \to B$!).
- **Forced-Swap `SwapSplit(X -> Left, Right)`:**
  - $\mathrm{sig}_A(X^A) = (L^B, R^B)$ ($s = 2$), $\mathrm{sig}_B(X^B) = (R^A, L^A)$ ($s = 2$);
  - $\mathrm{sig}_A(R^A) = (Y_R^B, Y_R^B)$ ($s = 2$), $\mathrm{sig}_B(L^B) = (Y_L^A, Y_L^A)$ ($s = 2$);
  - $\mathrm{sig}_A(L^A) = (Y_L^B, Y_L^B, Y_L^B)$ ($s = 3$), $\mathrm{sig}_B(R^B) = (Y_R^A, Y_R^A, Y_R^A)$ ($s = 3$).
  *Effect:* From $(X^A, X^B)$, the degree signatures uniquely force $(R^A, L^B)$ ($s = 2$) and $(L^A, R^B)$ ($s = 3$) at step 1, which uniquely spawn **$(Y_L^A, Y_R^B)$** and **$(Y_R^A, Y_L^B)$** at step 2!

### Construction of $G_\Phi$

For each variable $i \in \{0, \dots, m-1\}$, let $d_i := \max(1, \text{\# occurrences of } x_i \text{ in } \Phi)$, and assign each literal occurrence $(j, q)$ ($j \in \{0, \dots, r-1\}$, $q \in \{1, 2, 3\}$) a distinct slot index $p(j, q) \in \{0, \dots, d_{i} - 1\}$ of its variable $i$.

1. **Variable Gadgets ($i = 0, \dots, m - 1$):**
   - Create a variable root $u_i$ and, for each slot $p \in \{0, \dots, d_i - 1\}$ and bit $b \in \{0, 1\}$, a slot node $v_{i, p}^b$ plus two leaf nodes $\mathrm{ID}_{i, p}^b$ and $\mathrm{NX}_{i, p}^b$.
   - Set **untagged** $s = 2$ switch edges at $u_i$: $\mathrm{sig}_A(u_i^A) = (v_{i, 0}^{0, B}, v_{i, 0}^{1, B})$ and $\mathrm{sig}_B(u_i^B) = (v_{i, 0}^{0, A}, v_{i, 0}^{1, A})$.
   - For each $(i, p, b)$, attach standard `TagSplit`($v_{i, p}^b \to \mathrm{ID}_{i, p}^b,\; \mathrm{NX}_{i, p}^b$), and set 1-step $s = 2$ parallel leaf relays:
     $$\mathrm{sig}_A((\mathrm{ID}_{i, p}^b)^A) = (v_{i, p}^{b, B}, v_{i, p}^{b, B}), \qquad \mathrm{sig}_B((\mathrm{ID}_{i, p}^b)^B) = (v_{i, p}^{b, A}, v_{i, p}^{b, A}),$$
     $$\mathrm{sig}_A((\mathrm{NX}_{i, p}^b)^A) = (v_{i, p+1 \bmod d_i}^{b, B}, v_{i, p+1 \bmod d_i}^{b, B}), \qquad \mathrm{sig}_B((\mathrm{NX}_{i, p}^b)^B) = (v_{i, p+1 \bmod d_i}^{b, A}, v_{i, p+1 \bmod d_i}^{b, A}).$$

2. **Clause Gadgets ($j = 0, \dots, r - 1$, where $C_j = (x_{a_j}, x_{b_j}, x_{c_j})$):**
   - Create a clause root $c_j$ and two 4-level complete binary trees $T_{4, j, 0}, T_{4, j, 1}$, with nodes $T_{j, u_0, \ell, w}$ for $u_0 \in \{0, 1\}$, $\ell \in \{0, 1, 2, 3, 4\}$, $w \in \{0, 1\}^\ell$.
   - Attach **forced-swap** `SwapSplit`($c_j \to T_{j, 0, 0, \varepsilon},\; T_{j, 1, 0, \varepsilon}$).
   - For every $u_0 \in \{0, 1\}$, $\ell \in \{0, 1, 2, 3\}$, and $w \in \{0, 1\}^\ell$, attach **untagged** $s = 2$ binary-tree edges:
     $$\mathrm{sig}_A(T_{j, u_0, \ell, w}^A) = (T_{j, u_0, \ell+1, w0}^B,\; T_{j, u_0, \ell+1, w1}^B), \qquad \mathrm{sig}_B(T_{j, u_0, \ell, w}^B) = (T_{j, u_0, \ell+1, w0}^A,\; T_{j, u_0, \ell+1, w1}^A).$$
   - Identify the $32$ level-4 leaves $T_{j, u_0, 4, (u_1, u_2, u_3, s)}$ with the elements $g = (u_0, u_1, u_2, u_3, s) \in \Gamma_{\mathrm{NAE}}$, denoting them by $\gamma_{j, g}$.
   - From each $\gamma_{j, g}$ ($g \in \Gamma_{\mathrm{NAE}}$), attach a depth-3 complete binary tree of standard `TagSplit` gadgets (total path length $3 \times 2 = 6$, even) leading to $8$ leaf nodes $W_{j, g, 0}, \dots, W_{j, g, 7}$, each of signal degree $s = 2$ with two parallel signal edges pointing to target $f_{j, t}(g)$ (total odd path length $7$: $\mathrm{sig}_A(W_{j, g, t}^A) = (f_{j, t}(g)^B, f_{j, t}(g)^B)$ and $\mathrm{sig}_B(W_{j, g, t}^B) = (f_{j, t}(g)^A, f_{j, t}(g)^A)$), where:
     - $f_{j, 0}(g) := \gamma_{j, g}$ (`ID`);
     - $f_{j, q+1}(g) := \gamma_{j, g \star e_q}$ for $q \in \{0, 1, 2, 3\}$ (`GEN_0..3`);
     - $f_{j, 5}(g) := v_{a_j, p(j, 1)}^{\pi_1(g)}$, $f_{j, 6}(g) := v_{b_j, p(j, 2)}^{\pi_2(g)}$, $f_{j, 7}(g) := v_{c_j, p(j, 3)}^{\pi_3(g)}$ (`PROJ_1..3`).

3. **Root `AND`-Tree and Sink Edges:**
   - Combine the $m + r$ pairs $\{u_0, \dots, u_{m-1}, c_0, \dots, c_{r-1}\}$ into a balanced binary tree of standard `TagSplit` gadgets whose root is the hub pair $(s_0, s_1)$.
   - Finally, for every $u \in A$ add $k - s(u)$ parallel sink edges $u \to s_0$, and for every $v \in B$ add $k - s(v)$ parallel sink edges $v \to s_1$.

**Theorem 2 ($\mathsf{coNP}$-Hardness for Alice / $\mathsf{NP}$-Hardness for Bob for Every Fixed $k \ge 9$).**
For every fixed integer $k \ge 9$, the map $\Phi \mapsto G_\Phi$ is computable in polynomial time (with $|Q| = O(m + r)$), always produces a **strongly connected, aperiodic** digraph $G_\Phi$ of out-degree $k$ satisfying $\Delta(G_\Phi) \le 16$, and satisfies:
$$\Phi \in \text{Positive }\mathrm{NAE\text{-}3\text{-}SAT} \quad \Longleftrightarrow \quad \text{Bob has a winning strategy in the Road Coloring game on } G_\Phi.$$
Equivalently, deciding whether Alice has a winning strategy in the Road Coloring game on strongly connected aperiodic digraphs of constant out-degree $k$ is **$\mathsf{coNP}$-hard** under $\le_m^{\mathsf{P}}$ (and Bob-wins is **$\mathsf{NP}$-hard**).

*Proof.*
**Step 1 (Size, Strong Connectivity, Aperiodicity, and $\Delta(G_\Phi) \le 16$).**
The construction adds $3(m + r - 1)$ vertex pairs for the root `AND`-tree, $1 + 10 d_i$ pairs per variable $i$, and $1 + 2 + 62 + 32 \cdot 28 = 961$ pairs per clause $j$, so $|Q| = 2|A| = O(m + r)$ and $G_\Phi$ is constructed in linear time. Every vertex $u \in A$ has $k - s(u) \ge 6$ edges to $s_0$ (including self-loops $s_0 \to s_0$, giving aperiodicity immediately) and every $v \in B$ has $k - s(v) \ge 6$ edges to $s_1$. Conversely, every vertex of $A \sqcup B$ is reachable from $\{s_0, s_1\}$ along signal edges (and $s_0$ reaches $B$ and hence $s_1$, while $s_1$ reaches $A$ and hence $s_0$); thus $G_\Phi$ is strongly connected and aperiodic.

Next we bound $\Delta(G_\Phi)$ by computing $\mathcal{R}_{\mathrm{all}}$ inductively from $(s_0, s_1)$:
- Every standard `TagSplit` node in the root `AND`-tree has degree-2 left relay and degree-3 right relay, so every `AND`-tree node, relay, variable root $u_i$, and clause root $c_j$ has $\Delta = 1$.
- At each variable $i$, $(u_i^A, u_i^B)$ spawns only pairs in $\{v_{i, 0}^{0, A}, v_{i, 0}^{1, A}\} \times \{v_{i, 0}^{0, B}, v_{i, 0}^{1, B}\}$. Inductively through the `TagSplit` relays and `ID`/`NX` leaves, every node belonging to slot $(i, p)$ can pair only with the two bit-variants of the same node in slot $(i, p)$, giving $\Delta = 2$.
- At each clause $j$, `SwapSplit` at $(c_j^A, c_j^B)$ spawns only $(T_{j, 0, 0, \varepsilon}^A, T_{j, 1, 0, \varepsilon}^B)$ and $(T_{j, 1, 0, \varepsilon}^A, T_{j, 0, 0, \varepsilon}^B)$ (opposite $u_0$ bits!). Inductively down the 4 levels of $T_{4, j, 0}$ and $T_{4, j, 1}$, every node $T_{j, u_0, \ell, w}^A$ can pair only with nodes $T_{j, 1 - u_0, \ell, w'}^B$ at the same level $\ell$ and opposite $u_0$-half ($2^\ell \le 16$ partners).
- At level 4 ($\Gamma_j$), every $\gamma_{j, g}^A$ with $\pi_0(g) = u_0$ pairs only with $\gamma_{j, g'}^B$ having $\pi_0(g') = 1 - u_0$ ($16$ partners). Down the depth-3 standard `TagSplit` trees of $\gamma_{j, g}$, every intermediate node/relay/leaf at fixed tag-path inherits the exact same opposite-$u_0$ restriction ($16$ partners).
- Finally, check the $8$ leaf targets leaving $(W_{j, g, t}^A, W_{j, g', t}^B)$ where $\pi_0(g') = 1 - \pi_0(g)$:
  - `ID` ($t = 0$) spawns $(\gamma_{j, g'}^A, \gamma_{j, g}^B)$, still with $\pi_0(g') = 1 - \pi_0(g)$;
  - `GEN_0` ($t = 1$) spawns $(\gamma_{j, g' \star e_0}^A, \gamma_{j, g \star e_0}^B)$, where both $\pi_0$-bits flip, preserving opposite $\pi_0$-halves;
  - `GEN_1..3` ($t \in \{2, 3, 4\}$) preserve both $\pi_0$-bits, preserving opposite $\pi_0$-halves;
  - `PROJ_1..3` ($t \in \{5, 6, 7\}$) spawn pairs in $\{v_{i_q, p(j, q)}^{0, A}, v_{i_q, p(j, q)}^{1, A}\} \times \{v_{i_q, p(j, q)}^{0, B}, v_{i_q, p(j, q)}^{1, B}\}$, already contained in the $\Delta = 2$ variable-slot blocks!

Therefore $\mathcal{R}_{\mathrm{all}}$ closes cleanly with $\Delta(G_\Phi) = 16$. Since $k \ge 9$, we have
$$\binom{k}{2} \;\ge\; \binom{9}{2} \;=\; 36 \;>\; 30 \;=\; 2\big(\Delta(G_\Phi) - 1\big), \qquad \binom{k}{3} \;\ge\; \binom{9}{3} \;=\; 84 \;>\; 30.$$
By Theorem 1, Bob wins the Road Coloring game on $G_\Phi$ if and only if $G_\Phi$ admits a Reachable Matching from $(s_0, s_1)$.

**Step 2 (Completeness: $\Phi$ Satisfiable $\implies$ Full Reachable Matching $\implies$ Bob Wins).**
Let $x = (x_0, \dots, x_{m-1}) \in \{0, 1\}^m$ satisfy Positive `NAE-3-SAT` on $\Phi$. For each clause $C_j = (x_{a_j}, x_{b_j}, x_{c_j})$, by Lemma 2(4) the element $h_j := (1, x_{a_j}, x_{b_j}, x_{c_j}, 0) \in \Gamma_{\mathrm{NAE}}$ is an involution: $h_j \star h_j = 1_\Gamma$. Define the full matching $\mathcal{R} \subseteq A \times B$ (`|\mathcal{R}| = |A| = |B|`) by:
- Identity pairing $(X^A, X^B)$ on all root `AND`-tree nodes, relays, variable roots $u_i$, and clause roots $c_j$.
- On each variable $i$ and slot $p$, pair $(v_{i, p}^{b, A}, v_{i, p}^{b \oplus x_i, B})$ (and identically on its `ID`/`NX` leaves, and swapped on its odd-depth `TagSplit` relays: $(\mathrm{rel}(b \oplus x_i)^A, \mathrm{rel}(b)^B)$, which is the same bijection since $(b \oplus x_i) \oplus x_i = b$). At $(u_i^A, u_i^B)$, match $v_{i, 0}^{b, B}$ with $v_{i, 0}^{b \oplus x_i, A}$; at each `ID`/`NX` leaf, the 1-step parallel relay maps $(b, b \oplus x_i) \mapsto (b \oplus x_i, b)$, which lies in $\mathcal{R}$ since $b = (b \oplus x_i) \oplus x_i$.
- On each clause $j$ (writing $(i_1, i_2, i_3) := (a_j, b_j, c_j)$ and $a := (x_{a_j}, x_{b_j}, x_{c_j})$), pair the `SwapSplit` relays as $(R^A, L^B)$ ($s = 2$) and $(L^A, R^B)$ ($s = 3$). On the 4-level binary trees $T_{4, j, 0}, T_{4, j, 1}$, for $\ell \in \{0, 1, 2, 3\}$ pair $(T_{j, u_0, \ell, w}^A, T_{j, u_0 \oplus 1, \ell, w \oplus a_{1..\ell}}^B)$, and at level 4 pair $(\gamma_{j, g}^A, \gamma_{j, h_j \star g}^B)$ for all $g \in \Gamma_{\mathrm{NAE}}$; by Lemma 2(5), every level $\ell \to \ell + 1$ admits a valid bijection $\mu$ matching children within $\mathcal{R}$ (at $\ell = 3 \to 4$, for fixed $(u_0, u')$ and $g_s := (u_0 \oplus 1, u' \oplus a, s)$, $h_j \star g_s = (u_0, u', s \oplus B((1, a), (u_0 \oplus 1, u' \oplus a)))$ ranges bijectively over the two $B$-children $\gamma_{j, (u_0, u', 0)}^B, \gamma_{j, (u_0, u', 1)}^B$).
- On each depth-3 `TagSplit` tree rooted at $\gamma_{j, g}$, pair even-depth nodes as $(\mathrm{nd}(g)^A, \mathrm{nd}(h_j \star g)^B)$ and odd-depth relays as $(\mathrm{rel}(h_j \star g)^A, \mathrm{rel}(g)^B)$ (a bijection since $h_j^2 = 1_\Gamma$). Each leaf $(W_{j, g, t}^A, W_{j, h_j \star g, t}^B)$ spawns $(f_{j, t}(h_j \star g)^A, f_{j, t}(g)^B)$:
  - for $t = 0$ (`ID`): $(\gamma_{j, h_j \star g}^A, \gamma_{j, g}^B) \in \mathcal{R}$ because $h_j \star (h_j \star g) = g$;
  - for $t = q + 1 \in \{1..4\}$ (`GEN_q`): $(\gamma_{j, h_j \star g \star e_q}^A, \gamma_{j, g \star e_q}^B) \in \mathcal{R}$ because $h_j \star (h_j \star g \star e_q) = g \star e_q$;
  - for $t = q + 4 \in \{5, 6, 7\}$ (`PROJ_q`, $q \in \{1, 2, 3\}$, variable $i_q$, slot $p_q = p(j, q)$): $((v_{i_q, p_q}^{\pi_q(h_j \star g)})^A, (v_{i_q, p_q}^{\pi_q(g)})^B) \in \mathcal{R}$ because by Lemma 2(3), $\pi_q(h_j \star g) = \pi_q(h_j) \oplus \pi_q(g) = x_{i_q} \oplus \pi_q(g)$.

Thus $\mathcal{R}$ is a full Reachable Matching from $(s_0, s_1)$, so by Theorem 1(1) **Bob wins**.

**Step 3 (Soundness: Reachable Matching Exists $\implies$ $\Phi$ Satisfiable).**
Conversely, suppose $G_\Phi$ admits a Reachable Matching $\mathcal{R}$ from $(s_0, s_1)$.
1. Down the root `AND`-tree, the unique degree-2/degree-3 signatures force $(u_i^A, u_i^B) \in \mathcal{R}$ for every $i \in \{0, \dots, m - 1\}$ and $(c_j^A, c_j^B) \in \mathcal{R}$ for every $j \in \{0, \dots, r - 1\}$.
2. For each variable $i$, the untagged $s = 2$ switch $(u_i^A, u_i^B)$ forces a unique bit $x_i \in \{0, 1\}$ such that $(v_{i, 0}^{b, A}, v_{i, 0}^{b \oplus x_i, B}) \in \mathcal{R}$ for both $b \in \{0, 1\}$. By induction on $p = 0, \dots, d_i - 1$, following the `NX` tag (2 `TagSplit` steps + 1 leaf relay) from $(v_{i, p}^{b, A}, v_{i, p}^{b \oplus x_i, B})$ spawns $(v_{i, p+1 \bmod d_i}^{b \oplus x_i, A}, v_{i, p+1 \bmod d_i}^{b, B}) \in \mathcal{R}$, so $(v_{i, p}^{c, A}, v_{i, p}^{c \oplus x_i, B}) \in \mathcal{R}$ for all $p$ and all $c \in \{0, 1\}$. Because $\mathcal{R}$ is a matching, $(v_{i, p}^{c, A}, v_{i, p}^{c', B}) \in \mathcal{R} \implies c' = c \oplus x_i$.
3. Fix any clause $C_j = (x_{a_j}, x_{b_j}, x_{c_j})$ and write $(i_1, i_2, i_3) := (a_j, b_j, c_j)$. From $(c_j^A, c_j^B) \in \mathcal{R}$, `SwapSplit` forces $(T_{j, 0, 0, \varepsilon}^A, T_{j, 1, 0, \varepsilon}^B) \in \mathcal{R}$ and $(T_{j, 1, 0, \varepsilon}^A, T_{j, 0, 0, \varepsilon}^B) \in \mathcal{R}$. Inductively through levels $\ell = 0, 1, 2, 3, 4$, $\mathcal{R}$ restricts at level 4 to the graph of a bijection $\phi_j : \Gamma_{\mathrm{NAE}} \to \Gamma_{\mathrm{NAE}}$ (so $(\gamma_{j, g}^A, \gamma_{j, \phi_j(g)}^B) \in \mathcal{R}$ for all $g \in \Gamma_{\mathrm{NAE}}$) satisfying $\pi_0(\phi_j(g)) = 1 \oplus \pi_0(g)$.
4. For every $g \in \Gamma_{\mathrm{NAE}}$, the depth-3 `TagSplit` tree (even length $6$) followed by the 1-step leaf relay at $W_{j, g, t}$ spawns $(f_{j, t}(\phi_j(g))^A, f_{j, t}(g)^B) \in \mathcal{R}$:
   - From $t = 0$ (`ID`): $(\gamma_{j, \phi_j(g)}^A, \gamma_{j, g}^B) \in \mathcal{R}$, so $\phi_j(\phi_j(g)) = g$ for all $g \in \Gamma_{\mathrm{NAE}}$ ($\phi_j^2 = \mathrm{id}$).
   - From $t = q + 1$ (`GEN_q`, $q \in \{0, 1, 2, 3\}$): $(\gamma_{j, \phi_j(g) \star e_q}^A, \gamma_{j, g \star e_q}^B) \in \mathcal{R}$, so $\phi_j(\phi_j(g) \star e_q) = g \star e_q$. Applying $\phi_j$ to both sides (using $\phi_j^2 = \mathrm{id}$) yields $\phi_j(g \star e_q) = \phi_j(g) \star e_q$ for all $g \in \Gamma_{\mathrm{NAE}}$ and all $q \in \{0, 1, 2, 3\}$.
   - Let $h_j := \phi_j(1_\Gamma) \in \Gamma_{\mathrm{NAE}}$. Since $\{e_0, e_1, e_2, e_3\}$ generates $\Gamma_{\mathrm{NAE}}$ (Lemma 2(2)), induction on word length gives $\phi_j(g) = h_j \star g$ for all $g \in \Gamma_{\mathrm{NAE}}$.
   - Since $\phi_j^2 = \mathrm{id}$, we have $h_j \star h_j = \phi_j(\phi_j(1_\Gamma)) = 1_\Gamma$. Since $\pi_0(\phi_j(1_\Gamma)) = 1 \oplus \pi_0(1_\Gamma) = 1$, we have $\pi_0(h_j) = 1$.
   - From $t = q + 4 \in \{5, 6, 7\}$ (`PROJ_q`, $q \in \{1, 2, 3\}$) evaluated at $g = 1_\Gamma$ (where $\pi_q(1_\Gamma) = 0$): $((v_{i_q, p(j, q)}^{\pi_q(h_j)})^A, (v_{i_q, p(j, q)}^0)^B) \in \mathcal{R}$. By Item 2, $0 = \pi_q(h_j) \oplus x_{i_q}$, i.e., $\pi_q(h_j) = x_{i_q}$ for $q \in \{1, 2, 3\}$.
   - Therefore $h_j = (1, x_{a_j}, x_{b_j}, x_{c_j}, s_j)$ satisfies $h_j \star h_j = 1_\Gamma$, which by Lemma 2(4) implies $\mathrm{NAE}(x_{a_j}, x_{b_j}, x_{c_j})$.

Hence $x = (x_0, \dots, x_{m-1})$ satisfies $\Phi$. Combining Steps 1–3 with Theorem 1 proves that Bob wins on $G_\Phi$ iff $\Phi \in \text{Positive }\mathrm{NAE\text{-}3\text{-}SAT}$ (and Alice wins iff $\Phi \notin \text{Positive }\mathrm{NAE\text{-}3\text{-}SAT}$). $\blacksquare$

---

## 5. Remarks

1. **Genuinely Game-Theoretic Hardness (Not Just Static Existence of Non-Synchronizing Colorings):** For every instance $\Phi$ (even unsatisfiable ones!), $G_\Phi$ admits *both* a synchronizing coloring (since it is strongly connected and aperiodic, by Trahtman's Road Coloring Theorem) *and* a non-synchronizing coloring (assigning the uniform signal-letter sets $L(x) = \{0, 1\}$ for all $s(x) = 2$ and $L(x) = \{0, 1, 2\}$ for all $s(x) = 3$ makes $\mathcal{R}_{\mathrm{all}}$ itself a dead-pair trap!). Thus the $\mathsf{NP}$/$\mathsf{coNP}$-hardness arises strictly from the interactive two-player game dynamics (Alice's fresh-subset attack against non-matching collisions vs. Bob's mirroring defense).
2. **Remaining Complexity Frontier:** Theorem 2 settles Problem 1 of `1205.2174v2` completely (no polynomial-time algorithm for constant out-degree unless $\mathsf{P} = \mathsf{NP}$), placing the Road Coloring game between $\mathsf{coNP}$-hard (for Alice) / $\mathsf{NP}$-hard (for Bob) and $\mathsf{PSPACE}$ for every constant $k \ge 9$. Two natural follow-up questions remain open: (a) sharpening the exact complexity to $\mathsf{PSPACE}$-complete vs. an intermediate level of the polynomial hierarchy, and (b) determining the exact complexity for small constant out-degrees $2 \le k \le 8$ (note `verify.py` also exhibits an explicit 5-vertex strongly connected aperiodic $k = 2$ digraph `[(1,2),(0,2),(3,4),(1,2),(0,2)]` where Bob wins with odd $m = 5$ via pass-move zugzwang and adaptive branching without any static pairing strategy).

---

## 6. Independent Verification Summary

Running `.venv/bin/python targets/fominykh-1205.2174-road-coloring-game/verify.py` executes six exact zero-float, zero-truediv checks (AST-audited `floats=[]`, `float_calls=[]`, `truedivs=[]`):
1. **Lemma 2 Exhaustive Algebraic Check on $\Gamma_{\mathrm{NAE}}$:** Verifies all $32^3 = 32{,}768$ associativity triples, identity/inverse, generation of all $32$ elements by $\{e_0, e_1, e_2, e_3\}$, homomorphism of $\pi_0, \dots, \pi_3$, exact involution set on $\pi_0(h) = 1$ equaling $\mathrm{NAE}$-3-SAT (`6/8` triples), and exact prefix-tree automorphism property (Lemma 2(5)).
2. **Lemma 1 Full Pair-Graph BFS Verification:** Verifies the Pigeonhole Collapse Theorem directly via **unabridged $O(k|Q|^2)$ pair-graph BFS** on $100$ random colorings of concrete $k = 9$ two-side Pigeonhole digraphs (confirming full synchronization matches $\{s_0, s_1\}$-mergeability with $0$ discrepancies!).
3. **End-to-End Reduction Verification on Satisfiable & Unsatisfiable Positive `NAE-3-SAT` Instances:** Builds $G_\Phi$ ($k = 9$) for (a) single-clause SAT `NAE(0,1,2)`, (b) 3-variable odd-cycle UNSAT, (c) the **Fano plane** (7 variables, 7 distinct-variable clauses — classic minimal 3-uniform UNSAT `NAE-3-SAT`), and (d) Fano-minus-1 (7 variables, 6 distinct-variable clauses — SAT). Verifies exact out-degree $k = 9$ at every vertex, strong connectivity, aperiodicity, exact static collision bound $\Delta(G_\Phi) = 16$ (with $\binom{9}{2} = 36 > 30$ and $\binom{9}{3} = 84 > 30$), and exact Reachable Matching existence (`True` on both SAT instances with $|\mathcal{R}| = |A| = |B|$; `False` by exact MRV+DFS exhaustive search on both UNSAT instances).
4. **Full Edge-by-Edge Two-Player Game Simulations:** Plays actual complete edge-by-edge $k = 9$ Road Coloring games on $G_\Phi$:
   - On SAT instances (Fano-minus-1 and `NAE(0,1,2)`): plays Bob's explicit mirroring strategy against random/adversarial Alice moves and verifies every completed DFA is **non-synchronizing**.
   - On UNSAT instances (3-var odd-cycle and Fano plane): plays Alice's explicit Fresh-Subset BFS strategy against both mirroring and deviating/cheating Bob opponents and verifies every completed DFA is **synchronizing**.
5. **Primary-Source & $k = 2$ Benchmarks:** Exact minimax verification of `1205.2174v2` `Fig. 1` (flip-flop, Bob wins), Černý-3/4 (Alice wins), 4-cycle+loops (Bob wins), and our 5-vertex non-static-pairing $k = 2$ digraph `[(1,2),(0,2),(3,4),(1,2),(0,2)]` (Bob wins with odd $m = 5$ and $0$ static pairings).
6. **AST Exactness Self-Audit:** Verifies `verify.py` has zero float literals, zero `float()` calls, and zero `/` (`ast.Div`) operators.
